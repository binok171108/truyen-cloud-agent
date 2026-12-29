// Choreography: runs each beat's `do` commands, scene journeys (camera glide + friends running over) and jumps (previous button / QA).
import { ease } from './stage.js';
import { attachInteractive } from './interact.js';
import { say } from './tts.js';
import { installNavWalk } from './nav-walk.js?v=3';
import { createStepGate } from '../engine/book-steps.js?v=2';
import { sfx } from './sfx.js';

// the soap-bubble look of an air bubble: clear in the middle, bright rim, two highlights
function bubbleTexture(app) {
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'), r = g.createRadialGradient(128, 128, 40, 128, 128, 124); r.addColorStop(0, 'rgba(214,244,255,.05)'); r.addColorStop(.72, 'rgba(206,242,255,.10)'); r.addColorStop(.90, 'rgba(226,250,255,.34)'); r.addColorStop(.965, 'rgba(255,255,255,.92)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 256, 256);
  g.lineCap = 'round'; g.strokeStyle = 'rgba(255,255,255,.85)'; g.lineWidth = 9; g.beginPath(); g.arc(128, 128, 98, 3.5, 4.35); g.stroke(); g.lineWidth = 7; g.beginPath(); g.arc(128, 128, 98, 4.55, 4.7); g.stroke(); g.strokeStyle = 'rgba(180,232,255,.55)'; g.lineWidth = 6; g.beginPath(); g.arc(128, 128, 102, .45, 1.2); g.stroke();
  const t = new pc.Texture(app.graphicsDevice, { width: 256, height: 256, format: pc.PIXELFORMAT_SRGBA8 ?? pc.PIXELFORMAT_RGBA8, mipmaps: true, addressU: pc.ADDRESS_CLAMP_TO_EDGE, addressV: pc.ADDRESS_CLAMP_TO_EDGE }); t.setSource(c); return t;
}

export function createChoreo({ app, world, cast, script }) {
  const P = world.P, holds = {}; for (const [k, d] of Object.entries(world.defs)) holds[k] = d.hold || {};
  // the kit's hand sockets fit the small friends; people sculpted at full size get theirs moved down to the hands
  for (const a of Object.values(cast.actors)) if ((a.spec.height || 0) > 1.0 && !a.spec.hover) for (const k of ['L', 'R']) { const s = a.sockets?.[k], b = s?.parent; if (b) { const w = b.getScale().y || 1; s.setLocalPosition((k === 'L' ? 0.015 : -0.015) / w, -(a.spec.height * 0.19) / w, 0.03 / w); } }
  const timers = [], later = (ms, fn) => timers.push(setTimeout(fn, ms)), clearTimers = () => { while (timers.length) clearTimeout(timers.pop()); };
  // a child who taps on early must not lose what was still to come: the end states of waiting `delay` commands are put in place at once
  const STATE = new Set(['show', 'hide', 'put', 'turn', 'move', 'size', 'fade', 'glow', 'kinh', 'hold', 'drop', 'reset', 'flap', 'bob', 'path', 'tempo']); let waiting = [];
  const flush = (apply) => { const w = waiting; waiting = []; if (apply) for (const c of w.sort((x, y) => x.at - y.at)) if (STATE.has(c.cmd[0])) run(c.cmd, true); };
  const hidden = {}, setVisible = (id, v) => { hidden[id] = !v; cast.setActorVisible(id, v); };
  const xz = (t) => { if (!t) return null; if (Array.isArray(t)) return t.length === 3 ? [t[0], t[2]] : t; const a = cast.actors[t]; if (a) return [a.curX, a.curZ]; const p = world.pos(t); return p ? [p[0], p[2]] : null; };
  const DEO = {}, deoP = new pc.Vec3(), deoQ = new pc.Quat(), deoR = new pc.Quat();      // what somebody wears (a scarf) while the hands hold something else: it stays on, and is the held thing again once the hands are empty
  function deo() { for (const [id, h] of Object.entries(DEO)) { const a = cast.actors[id]; if (!a.heldProp || a.heldProp.ent === h.ent) { a.heldProp ||= h; delete DEO[id]; continue; } deoR.copy(h.socket.getRotation()); deoR.transformVector(h.offset, deoP); deoP.add(h.socket.getPosition()); h.ent.setPosition(deoP); h.ent.setRotation(deoR.mul(deoQ.setFromEulerAngles(h.euler[0], h.euler[1], h.euler[2]))); } }
  const free = (key) => { const e = world.props[key]; for (const o of Object.values(cast.actors)) if (o.heldProp?.ent === e) cast.releaseProp(o.spec.id); return e; };
  function hold(id, key, over) {
    const a = cast.actors[id], e = world.props[key], h = { ...(holds[key] || {}), ...(over || {}) }; if (!a || !e) { console.error('HOLD?', id, key); return; }
    if (id === 'vet' && (h.socket || 'FRONT') === 'FRONT') h.offset = [h.offset?.[0] ?? 0, (h.offset?.[1] ?? .02), (h.offset?.[2] ?? .2) + .08];   // round body and binoculars
    e.enabled = true; unfade(e); if (a.heldProp?.ent === e) return; free(key); if (a.heldProp?.mang && !h.mang) DEO[id] = a.heldProp; else if (a.heldProp) cast.releaseProp(id);
    cast.holdProp(id, e, h.socket || 'FRONT', h.offset || [0, 0.02, 0.2], h.euler || [0, 0, 0], [1, 1, 1]); if (a.heldProp) { a.heldProp.mang = h.mang; a.heldProp.yen = h.yen; }      // mang = worn (a helmet), yen = ridden, with where the right-hand grip is: tay.js leaves both where the script puts them
  }
  // Vẹt Loa Phóng Thanh flutters instead of walking, lifts the paper megaphone to the beak and fluffs up when embarrassed. All on top of the kit's own poses
  const VET = { lift: 0, loa: 0, loaGoal: 0, flap: 0, xu: 0 }, qv = new pc.Quat(), qw = new pc.Quat(), LOA = new pc.Quat().setFromEulerAngles(-31.6, 36.7, 132.4);
  { const cu = cast.update; cast.update = (el, dt) => {
    cu(el, dt); deo(); bubbles(el, dt); const a = cast.actors.vet, B = a?.bones; if (!B?.armA || !a.wrap.enabled) return; const d = Math.min(dt, .05);
    VET.lift += ((a._isMoving ? .23 : 0) - VET.lift) * Math.min(1, d * (a._isMoving ? 5 : 4)); VET.loa += Math.sign(VET.loaGoal - VET.loa) * Math.min(Math.abs(VET.loaGoal - VET.loa), d * 3.4); VET.flap = Math.max(0, VET.flap - d); VET.xu = Math.max(0, VET.xu - d);
    const L = VET.lift, up = L > .012 ? L + Math.sin(el * 17) * .02 * Math.min(1, L * 6) : 0, k = Math.max(Math.min(1, L * 7), Math.min(1, VET.flap * 4)), w = Math.sin(el * 19);
    a.holder.setLocalPosition(0, up, 0); if (up) { a.holder.rotateLocal(9 * k * (a._isMoving ? 1 : 0), 0, 0); if (a.heldProp?.ent) a.heldProp.ent.translate(0, up, 0); }
    if (k > .02 && !a.heldProp) for (const [b, s] of [[B.armA, 1], [B.armB, -1]]) { qv.setFromEulerAngles(0, s * -8, s * (62 + w * 44)); qw.mul2(qv, b.bq); b.e.setLocalRotation(qv.slerp(b.e.getLocalRotation(), qw, k)); }
    if (k > .02) for (const b of [B.legA, B.legB]) if (b) { qv.setFromEulerAngles(38 * k, 0, 0); qw.mul2(qv, b.bq); b.e.setLocalRotation(qw); }
    if (VET.loa > .01 && !a.heldProp) { qw.mul2(LOA, B.armB.bq); B.armB.e.setLocalRotation(qv.slerp(B.armB.e.getLocalRotation(), qw, ease(VET.loa))); }
    const f = VET.xu > 0 ? Math.min(1, VET.xu * 3) : 0; a.holder.setLocalScale(1 + f * (.10 + Math.sin(el * 38) * .012), 1 - f * .07, 1 + f * .10);
  }; }
  // a round air bubble sits over every head that is under water (world.json `sea` = [[x0, x1], …], made by W.sea in world.py)
  const HEL = {}; let bubTex = null; const inSea = (x) => (world.J.sea || []).some(([p, q]) => x > p && x < q);
  function bubbles(el, dt) {
    if (!world.J.sea) return; const cam = app.root.findByName('MainCamera'); if (!cam) return;
    for (const [id, a] of Object.entries(cast.actors)) {
      const on = a.wrap.enabled && !a.spec.dry && inSea(a.curX), h = (HEL[id] ||= { k: 0, t: Math.random() * 3 }); h.k += Math.sign((on ? 1 : 0) - h.k) * Math.min(Math.abs((on ? 1 : 0) - h.k), dt * 2.4); if (h.k <= 0 && !h.e) continue;
      if (!h.e) { bubTex ||= bubbleTexture(app); const m = new pc.StandardMaterial(); m.useLighting = false; m.useFog = false; m.diffuse = new pc.Color(0, 0, 0); m.emissiveMap = bubTex; m.emissive = new pc.Color(1, 1, 1); m.opacityMap = bubTex; m.opacityMapChannel = 'a'; m.blendType = pc.BLEND_NORMAL; m.depthWrite = false; m.cull = pc.CULLFACE_NONE; m.__unlit = true; m.update(); h.e = new pc.Entity('Bubble_' + id); h.e.addComponent('render', { type: 'plane', material: m, castShadows: false, receiveShadows: false }); world.root.addChild(h.e); }
      const H = a.spec.height || .8, small = H < 1, R = (a.spec.bubble || (small ? H * .43 : .27)) * ease(h.k) * (1 + Math.sin(el * 1.7 + h.t) * .012), y = (a.curY || 0) + H * (a.spec.bubbleY || (small ? .73 : .86)) + (id === 'vet' ? VET.lift : 0); h.e.enabled = h.k > .01; h.e.setPosition(a.curX, y, a.curZ + .05); h.e.setRotation(cam.getRotation()); h.e.rotateLocal(90, 0, 0); h.e.setLocalScale(R * 2.1, 1, R * 2.1);
      if (on) { h.t -= dt; if (h.t < 0) { h.t = 2.2 + Math.random() * 2.6; world.fx.emit('bubbles', [a.curX + R * .5, y + R * .8, a.curZ], { n: 3, area: [.04, .02, .02] }); } }
    }
  }
  // moving nature: ['flap', ref, axis, degrees, beatsPerSecond, phase?]  ['bob', ref, [dx,dy,dz], perSecond, phase?]  ['path', prop, [[x,y,z],…], ms, {loop,yaw,bank,face:false}]; `tempo` slows all of them down
  const FLAP = new Map(), BOB = new Map(), PATH = new Map(); world.tempo = 1; let clock = 0; const AX = { x: [1, 0, 0], y: [0, 1, 0], z: [0, 0, 1] };
  const spline = (pts, loop) => { const n = pts.length, P0 = (i) => pts[loop ? (i + n) % n : Math.max(0, Math.min(n - 1, i))]; return (k) => { const u = k * (loop ? n : n - 1), i = Math.min(loop ? n - 1 : n - 2, Math.floor(u)), t = u - i, [a, b, c, d] = [P0(i - 1), P0(i), P0(i + 1), P0(i + 2)]; return [0, 1, 2].map((j) => .5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t * t * t)); }; };
  function along(ref, pts, o = {}) {
    const e = nodeOf(ref); if (!e) return () => {}; const f = spline(pts.map((p) => world.pos(p)), o.loop); return (k) => {
      if (e.parent !== world.root) { free(ref); e.reparent(world.root); } const p = f(k), e1 = .004, q = f(Math.min(1, k + e1)), r = f(Math.max(0, k - e1)), dx = q[0] - r[0], dy = q[1] - r[1], dz = q[2] - r[2], h = Math.hypot(dx, dz); e.setPosition(p[0], p[1], p[2]);
      if (o.face !== false && h + Math.abs(dy) > 1e-5) e.setEulerAngles(0, 0, 0), e.rotateLocal(0, Math.atan2(-dz, dx) * 57.2958 + (o.yaw || 0), 0), o.pitch !== false && e.rotateLocal(0, 0, Math.atan2(dy, Math.max(h, 1e-4)) * 57.2958 * (o.pitch ?? .8));   // models look along +x
    };
  }
  const onUp = world.onUpdate; world.onUpdate = (el, dt) => {
    onUp?.(el, dt); clock += dt * world.tempo;
    for (const f of FLAP.values()) { const r = rest(f.n), a = Math.sin(clock * 6.2832 * f.hz + f.ph) * f.amp; f.k = Math.min(1, f.k + dt * 3); qa.setFromEulerAngles(f.ax[0] * a * f.k, f.ax[1] * a * f.k, f.ax[2] * a * f.k); f.n.setLocalRotation(qb.mul2(f.n.__turn || r.r, qa)); }
    for (const f of BOB.values()) { const r = rest(f.n), a = Math.sin(clock * 6.2832 * f.hz + f.ph), m = f.n.__move || [0, 0, 0]; f.n.setLocalPosition(r.p.x + m[0] + f.d[0] * a, r.p.y + m[1] + f.d[1] * a, r.p.z + m[2] + f.d[2] * a); }
    for (const [k, p] of PATH) { p.t += dt * 1000 * (p.o.slow === false ? 1 : world.tempo); const u = p.o.loop ? (p.t / p.ms + (p.o.start || 0)) % 1 : Math.min(1, p.t / p.ms); p.f(p.o.loop || p.o.ease === false ? u : ease(u)); if (!p.o.loop && u >= 1) PATH.delete(k); }
  };
  const still = (key) => { for (const M of [FLAP, BOB, PATH]) for (const k of [...M.keys()]) if (!key || k.split('/')[0] === key) M.delete(k); };
  { const ra = world.resetAll, rz = world.resetZone; world.resetAll = () => { still(); world.tempo = 1; for (const h of Object.values(world.props)) h.forEach?.((e) => { e.__turn = e.__move = null; }); ra(); }; world.resetZone = (z) => { for (const [k, r] of Object.entries(P.rec)) if (r.home.zone === z) { still(k); r.ent.forEach?.((e) => { e.__turn = e.__move = null; }); } rz(z); }; }
  // every walk and run finds its way round walls, tables, trees and the big things that stand on the floor just now
  // round everybody else too (shared/crowd.js): nobody runs into or through a friend
  const zx = Object.values(world.J.zones).filter(Number.isFinite), way = installNavWalk({ cast, obstacles: () => world.J.obstacles, soft: world.J.soft || [], props: () => world.props, x0: Math.min(...zx) - 5, x1: Math.max(...zx) + 5 });
  world.way = way; world.nav = way.nav; world.bulky = way.bulky; world.run = (c, now) => run(c, now);
  const nodeOf = (ref) => { const n = P.node(ref); if (!n) console.error('NO_NODE', ref); return n; };
  const rest = (n) => (n.__rest ||= { p: n.getLocalPosition().clone(), r: n.getLocalRotation().clone(), s: n.getLocalScale().clone() });
  const qa = new pc.Quat(), qb = new pc.Quat(), va = new pc.Vec3();
  // moving a part or a whole prop. `k` = 0..1 lets sliders and swipes drive the same moves by hand
  // opacity relative to the piece's own (glass stays glass)
  const solid = (m, o) => { m.__op0 ||= { o: m.opacity, b: m.blendType, d: m.depthWrite }; const B = m.__op0, full = o >= .999; m.opacity = B.o * o; m.blendType = full ? B.b : pc.BLEND_NORMAL; m.depthWrite = full ? B.d : false; m.update(); };
  const unfade = (e) => { if (!e?.__faded) return; e.__faded = false; for (const r of e.findComponents('render')) for (const mi of r.meshInstances) if (mi.material.__op0) solid(mi.material, 1); };
  world.unfade = unfade;
  const DRIVE = {
    turn(ref, to, from) { const n = nodeOf(ref); if (!n) return () => {}; const r = rest(n), f = from || [0, 0, 0]; return (k) => { qa.setFromEulerAngles(f[0] + (to[0] - f[0]) * k, f[1] + (to[1] - f[1]) * k, f[2] + (to[2] - f[2]) * k); (n.__turn ||= new pc.Quat()).mul2(r.r, qa); n.setLocalRotation(n.__turn); }; },
    move(ref, to, from) { const n = nodeOf(ref); if (!n) return () => {}; const r = rest(n), f = from || [0, 0, 0]; return (k) => { const m = (n.__move = [f[0] + (to[0] - f[0]) * k, f[1] + (to[1] - f[1]) * k, f[2] + (to[2] - f[2]) * k]); n.setLocalPosition(r.p.x + m[0], r.p.y + m[1], r.p.z + m[2]); }; },
    size(ref, to, from = 1) { const n = nodeOf(ref); if (!n) return () => {}; const r = rest(n), T = Array.isArray(to) ? to : [to, to, to], F = Array.isArray(from) ? from : [from, from, from]; return (k) => { n.enabled = true; n.setLocalScale(r.s.x * Math.max(.001, F[0] + (T[0] - F[0]) * k), r.s.y * Math.max(.001, F[1] + (T[1] - F[1]) * k), r.s.z * Math.max(.001, F[2] + (T[2] - F[2]) * k)); }; },
    glow(ref, to, from = 0, hex = '#ffe9b0') { const n = nodeOf(ref); if (!n) return () => {}; const c = new pc.Color().fromString(hex), mis = n.findComponents('render').flatMap((r) => r.meshInstances); n.__mats0 ||= mis.map((mi) => [mi, mi.material.emissive.clone()]); return (k) => { const g = from + (to - from) * k; for (const mi of mis) { mi.material.emissive = new pc.Color(c.r * g, c.g * g, c.b * g); mi.material.update(); } }; },
    fade(ref, to, from = 1) { const n = nodeOf(ref); if (!n) return () => {}; const mis = n.findComponents('render').flatMap((r) => r.meshInstances); return (k) => { const o = from + (to - from) * k; for (const mi of mis) solid(mi.material, o); n.__faded = o < .999; n.enabled = o > .01; }; },
    tempo(_, to, from = 1) { return (k) => { world.tempo = from + (to - from) * k; }; },
    path(ref, pts, _, o) { return along(ref, pts, o); },
    light(to, from) { return (k) => { const z = script.scenes[curScene].zone; if (k >= 1) world.lighting.apply(`${to}@${z}`); else world.lighting.mix(`${from}@${z}`, `${to}@${z}`, k); }; },
  };
  // glide a whole prop to a place in the world on a little arc: ['put', prop, place, rot?, ms?, arc?]
  function put(key, place, rot, ms = 650, now = false, arc = 0.16) {
    const e = free(key), to = world.pos(place); if (!e || !to) { console.error('PUT?', key, place); return; } e.enabled = true;
    const p0 = e.getPosition().clone(), q0 = e.getRotation().clone(); if (e.parent !== world.root) e.reparent(world.root);
    const q1 = rot ? new pc.Quat().setFromEulerAngles(...rot) : new pc.Quat().setFromEulerAngles(...(P.rec[key].home.rot || [0, 0, 0])), step = (k) => { const s = ease(k); va.set(p0.x + (to[0] - p0.x) * s, p0.y + (to[1] - p0.y) * s + Math.sin(Math.PI * k) * arc, p0.z + (to[2] - p0.z) * s); e.setPosition(va); qa.slerp(q0, q1, s); e.setRotation(qa); };
    const id = e.__anim = {}; if (now || ms <= 0) step(1); else world.tween(ms, (k) => { if (e.__anim === id) step(k); });
  }
  function place(id, at, face) { const a = cast.actors[id]; if (!a || !at) return; const f = xz(face), yaw = f ? Math.atan2(f[0] - at[0], f[1] - at[1]) * 180 / Math.PI : a.curYaw; if (hidden[id]) setVisible(id, true); cast.setActorImmediate(id, { x: at[0], z: at[1], yaw, pose: 'idle' }); }
  const LAST = {}; let onward = false;   // the story moves on to the next line: things take their end state at once, the camera still glides
  // `now` = jump: end states only
  function run(cmd, now = false) {
    const [op, ...a] = cmd;
    switch (op) {
      case 'pose': cast.setPose(a[0], a[1], { facePos: xz(a[2]), speaking: Boolean(a[3]) }); break;
      case 'walk': if (now) place(a[0], a[1], a[2]); else { if (hidden[a[0]]) setVisible(a[0], true); cast.walkTo(a[0], a[1][0], a[1][1], { facePos: xz(a[2]), speed: a[3] ?? 1.5, poseOnArrive: a[4] || 'idle' }); } break;
      case 'fly': { const t = world.pos(a[1]); if (now) cast.setActorImmediate(a[0], { x: t[0], y: t[1], z: t[2], pose: 'idle' }); else cast.flyTo(a[0], t[0], t[1], t[2], { facePos: xz(a[2]), speed: a[3] ?? 1.5 }); break; }
      case 'face': { const t = xz(a[1]); if (t) cast.faceAt(a[0], t); break; }
      case 'enter': place(a[0], a[1], a[2]); break;                                   // someone appears at a spot off to the side
      case 'leave': if (now) setVisible(a[0], false); else cast.walkTo(a[0], a[1][0], a[1][1], { speed: a[2] ?? 1.7, ignoreCollisions: true, onArrive: () => setVisible(a[0], false) }); break;
      case 'interact': {
        const o = a[1]; if (now) { place(a[0], o.at, o.face); for (const c of o.then || []) run(c, true); break; }
        cast.walkTo(a[0], o.at[0], o.at[1], { facePos: xz(o.face), speed: o.speed ?? 1.8, poseOnArrive: o.pose || 'reachTouch', onArrive: () => later(o.wait ?? 320, () => { for (const c of o.then || []) run(c); if (o.after) later(o.afterMs ?? 700, () => cast.setPose(a[0], o.after, { facePos: xz(o.afterFace || o.face) })); }) }); break;
      }
      case 'hold': hold(a[0], a[1], a[2]); break;
      case 'drop': cast.releaseProp(a[0]); break;
      case 'show': { const e = nodeOf(a[0]); if (e) { e.enabled = true; e.__touched = true; unfade(e); } break; }   // whatever is shown again is solid again
      case 'hide': { const e = nodeOf(a[0]); if (e) { if (!a[0].includes('/')) free(a[0]); e.enabled = false; e.__touched = true; } break; }
      case 'reset': free(a[0]); still(a[0]); world.props[a[0]]?.forEach?.((e) => { e.__turn = e.__move = null; }); P.reset(a[0]); break;
      case 'put': put(a[0], a[1], a[2], a[3], now, a[4]); break;
      case 'turn': case 'move': case 'size': case 'glow': case 'fade': {               // ['turn','prop/node',[rx,ry,rz],ms, from?]
        const d = op === 'glow' ? DRIVE.glow(a[0], a[1], a[3], a[4]) : DRIVE[op](a[0], a[1], a[3]), ms = a[2] ?? 600, key = `${op}:${a[0]}`, id = LAST[key] = {}; if (now || !ms) d(1); else world.tween(ms, (k) => { if (LAST[key] === id) d(ease(k)); }); break;   // the newest move of a piece wins
      }
      case 'spin': world.spin(a[0], a[1], a[2]); if (a[3] && !now) later(a[3], () => world.spin(a[0], a[1], 0)); else if (a[3]) world.spin(a[0], a[1], 0); break;
      case 'emit': if (now && !(a[2]?.loop)) break; world.fx.emit(a[0], a[1], { zone: script.scenes[curScene]?.zone, ...(a[2] || {}) }); break;
      case 'stop': world.fx.stop(a[0]); break;
      case 'light': { const k = `${a[0]}@${script.scenes[curScene].zone}`; if (now) world.lighting.apply(k); else world.camera.relight(k, a[1] ?? 2400); break; }
      case 'flap': { const n = nodeOf(a[0]); if (n) { if (a[2]) FLAP.set(a[0], { n, ax: Array.isArray(a[1]) ? a[1] : AX[a[1]], amp: a[2], hz: a[3] || 1, ph: (a[4] || 0) * 6.2832, k: now ? 1 : 0 }); else { FLAP.delete(a[0]); n.setLocalRotation(n.__turn || rest(n).r); } } break; }
      case 'bob': { const n = nodeOf(a[0]); if (n) { if (a[1]) BOB.set(a[0], { n, d: a[1], hz: a[2] || .5, ph: (a[3] || 0) * 6.2832 }); else BOB.delete(a[0]); } break; }
      case 'path': { const o = a[3] || {}; if (!a[1]) { PATH.delete(a[0]); break; } const e = nodeOf(a[0]); if (!e) break; e.enabled = true; unfade(e); e.__anim = null; const f = along(a[0], a[1], o); if (now && !o.loop) { f(1); PATH.delete(a[0]); } else { f(o.loop ? o.start || 0 : 0); PATH.set(a[0], { t: 0, ms: a[2] || 3000, f, o }); } break; }
      case 'tempo': { const f = world.tempo, id = LAST.tempo = {}; if (now || !a[1]) world.tempo = a[0]; else world.tween(a[1], (k) => { if (LAST.tempo === id) world.tempo = f + (a[0] - f) * ease(k); }); break; }
      case 'sfx': if (!now) sfx(a[0], a[1]); break;                                   // ['sfx', kind, volume?]  small sounds made in code (shared/sfx.js)
      case 'kinh': world.book.setMode(a[0] === 'ro' ? 'dung' : a[0] === 'trang' ? 'trang' : 'sai'); if (a[0] === 've' && !now) { world.fx.emit('chalk', 'kinh', { n: 16, area: [.2, .12, .02] }); sfx('chalk'); } if (a[0] === 'ro') world.props.khan.enabled = false; break;   // the news board: ['kinh','ve'] Vẹt chalks up the wrong headline (before that, in scene 1, the board is empty) · ['kinh','ro'] the checked news
      case 'loa': { VET.loaGoal = 1; if (now) { VET.loaGoal = 0; break; } cast.setPose('vet', 'idle', { facePos: xz(a[1]), speaking: true }); sfx('loa'); const id = VET.id = {}; for (const t of [260, 700, 1150]) later(t, () => world.fx.emit('ring', 'vet/loa', { n: 1 })); later(500, () => world.fx.emit('notes', 'vet/loa', { n: 4, area: [.08, .04, .04] })); later(a[0] ?? 2400, () => { if (VET.id === id) VET.loaGoal = 0; }); break; }   // ['loa', ms?, face?] lifts the megaphone to the beak and calls out
      case 'xu': if (!now) { VET.xu = (a[0] ?? 1300) / 1000; world.fx.emit('feathers', 'vet', { n: 5, area: [.12, .1, .08] }); } break;   // ['xu', ms?] fluffs up, embarrassed
      case 'bay': if (!now) VET.flap = (a[0] ?? 1200) / 1000; break;                     // ['bay', ms?] flaps the wings on the spot
      case 'fx': if (!now) { world.starFx(a[0]); } break;
      case 'delay': if (now) run(a[1], true); else { const w = { at: performance.now() + a[0], cmd: a[1] }; waiting.push(w); later(a[0], () => { const i = waiting.indexOf(w); if (i >= 0) waiting.splice(i, 1); run(a[1]); }); } break;
      case 'focus': world.camera.focus(a[0], now && !onward); break;
      case 'call': script.calls?.[a[0]]?.({ run, later, cast, world, now }, ...a.slice(1)); break;
      default: console.error('UNKNOWN_OP', op);
    }
  }

  // ── a journey: friends run over in loose lanes of the path while the camera glides and the light changes
  const LANES = [0.2, 0.65, 1.1, 0.42, 0.88];
  function runTo(id, p, lane, delay, ms) {
    later(delay, () => {
      const a = cast.actors[id]; if (!a) return; const dist = Math.abs(a.curX - p.x), speed = Math.max(1.7, Math.min(6.2, dist / (ms * 0.00082))), pace = () => { a.walkSpeed = Math.max(1.7, Math.min(7, (a.navLen || dist) / (ms * 0.00082))); };
      if (a.spec.hover) { cast.flyTo(id, p.x, p.y ?? 1.5, p.z, { speed: speed * 1.05 }); return; }
      const face = p.yaw !== undefined ? [p.x + Math.sin(p.yaw * Math.PI / 180), p.z + Math.cos(p.yaw * Math.PI / 180)] : null, finish = () => cast.walkTo(id, p.x, p.z, { speed: Math.min(1.8, speed * 0.6), facePos: face, poseOnArrive: 'idle' });
      if (dist > 2.5) cast.walkTo(id, p.x - Math.sign(p.x - a.curX) * 0.7, way.openLane(p.x - Math.sign(p.x - a.curX) * 0.7, LANES[lane % 5]), { speed, poseOnArrive: 'idle', ignoreCollisions: true, onArrive: finish }), pace(); else finish();
    });
  }
  // whoever stands nearest to where they are going sets off first: nobody has to run through a friend still standing there
  function runAll(list, ms) { const byZ = [...list].sort((u, v) => u[1].z - v[1].z), way1 = Math.sign(list.reduce((s, [id, p]) => s + p.x - (cast.actors[id]?.curX ?? p.x), 0)) || 1, ahead = ([id]) => (cast.actors[id]?.curX ?? 0) * way1; [...list].sort((u, v) => ahead(v) - ahead(u)).forEach(([id, p], k) => runTo(id, p, byZ.findIndex((e) => e[0] === id), k * 140, ms - k * 140)); }
  function tuck(keep = []) {   // things in the arms shrink away before a run, unless the next scene keeps them
    for (const a of Object.values(cast.actors)) { const h = a.heldProp; if (!h || keep.includes(h.ent.__key)) continue; const t0 = performance.now(); const step = () => { if (a.heldProp !== h) return; const k = 1 - Math.min(1, (performance.now() - t0) / 260); h.worldScale = [k, k, k].map((v) => Math.max(0.001, v)); if (k > 0) requestAnimationFrame(step); else { cast.releaseProp(a.spec.id); P.reset(h.ent.__key); h.ent.enabled = !P.rec[h.ent.__key].opts.hidden && P.rec[h.ent.__key].home.zone !== undefined; } }; step(); }
  }
  const stand = (id, p) => { setVisible(id, true); cast.setActorImmediate(id, { x: p.x, y: p.y, z: p.z, yaw: p.yaw ?? 0, pose: 'idle' }); };
  let curScene = -1, curZone = null, arriveMs = 0;
  function enterScene(s, jump) {
    const sc = script.scenes[s], prev = script.scenes[curScene], L = `${sc.light}@${sc.zone}`, here = sc.startActors || {}; arriveMs = 0; if (s === 0) world.book.setMode('trang'); else if (world.book.mode === 'trang') world.book.setMode('sai');
    const dress = (now) => { for (const c of sc.setup || []) run(c, now); };
    if (jump || !prev) {
      world.camera.stopTravel(); world.lighting.apply(L); world.camera.focus(null, true);
      for (const k of Object.keys(DEO)) delete DEO[k];
      for (const a of Object.values(cast.actors)) if (a.heldProp) cast.releaseProp(a.spec.id);
      world.resetAll(); for (const id of Object.keys(cast.actors)) if (!here[id]) setVisible(id, false); for (const [id, p] of Object.entries(here)) stand(id, p);
      curScene = s; dress(true);
    } else {
      const moved = sc.zone !== curZone, far = moved ? Math.abs((world.J.zones[sc.zone] ?? 0) - (world.J.zones[curZone] ?? 0)) : 0, ms = moved ? sc.travelMs || Math.max(3600, Math.min(5600, 2300 + far * 135)) : 2300;
      world.camera.focus(null); world.camera.travelTo(L, { ms, glide: moved }); arriveMs = ms + 150; tuck(sc.carry); for (const c of sc.leave || []) run(c);
      const runners = []; for (const [id, p] of Object.entries(here)) if (hidden[id]) stand(id, p); else runners.push([id, p]); runAll(runners, ms);
      later(ms * 0.55, () => { if (moved) world.resetZone(prev.zone); for (const id of Object.keys(cast.actors)) if (!here[id]) setVisible(id, false); });
      curScene = s; later(moved ? ms * 0.3 : 100, () => dress(true));
    }
    curZone = sc.zone;
  }

  // framing of a beat: its own close-up, else the scene's nearer `close` view (from the second beat on), else the wide view
  const shot = (sc, b, i) => (b.focus !== undefined ? b.focus : i > 0 ? b.__near || sc.close || null : null);
  // a line without its own framing: come nearer to the one who speaks and the friends beside them (positions follow the walks of the scene so far)
  for (const sc of script.scenes) {
    const at = {}; for (const [id, p] of Object.entries(sc.startActors || {})) if (cast.actors[id] ) at[id] = [p.x, p.z];
    const track = (c) => { if (c[0] === 'delay') track(c[2]); else if ((c[0] === 'walk' || c[0] === 'enter') && at[c[1]] !== undefined || c[0] === 'enter') at[c[1]] = c[2]; else if (c[0] === 'interact' && c[2]?.at) at[c[1]] = c[2].at; else if (c[0] === 'leave') delete at[c[1]]; };
    sc.beats.forEach((b, i) => {
      for (const c of b.do || []) track(c);
      const me = at[b.voice], C = sc.close; if (i && me && C && sc.auto !== false && !b.interactive) {
        const near = Object.entries(at).filter(([id, p]) => id !== b.voice && Math.abs(p[0] - me[0]) < 1.75 && Math.abs(p[1] - me[1]) < 1.6).sort((a, c) => Math.abs(a[1][0] - me[0]) - Math.abs(c[1][0] - me[0])).slice(0, 2), xs = [me[0], ...near.map(([, p]) => p[0])], x0 = Math.min(...xs), x1 = Math.max(...xs), h = cast.actors[b.voice].spec.height || 0.9;
        b.__near = { target: [(x0 + x1) / 2 * 0.7 + me[0] * 0.3, Math.max(0.66, h * 0.72), me[1] * 0.7 + near.reduce((a, [, p]) => a + p[1], me[1]) / xs.length * 0.3], yaw: C.yaw || 0, pitch: 6, dist: Math.max(3.05, Math.min(C.dist, 2.75 + (x1 - x0) * 0.75)), fov: 38, up: 0.03 };
      }
    });
  }
  const actions = {}; let last = null, forced = false, pend = null;
  const api = { gate: createStepGate(), run, later, cast, world, app, script, DRIVE, actions, setPending: (p) => { pend = p; }, get pending() { return pend; } };
  script.scenes.forEach((sc, s) => sc.beats.forEach((b, i) => {
    actions[b.action] = () => {
      clearTimers(); const mine = pend && pend.beat === b ? pend : null;
      const plen = last ? script.scenes[last.s].beats.length : 0, natural = !forced && last && ((s === last.s && i === last.i + 1) || (s === last.s + 1 && i === 0 && last.i === plen - 1)); forced = false; onward = natural; flush(natural);
      // moved on without finishing the last activity: put its result in place so the story still makes sense
      if (natural && last) { const pb = script.scenes[last.s].beats[last.i], it = pb.interactive; if (it && !it.__done) for (const c of [...(it.do || []), ...(it.onDone || [])]) if (!['walk', 'emit', 'fx'].includes(c[0])) run(c, true); } onward = false;
      last = { s, i }; pend = mine;
      if (!natural) {
        enterScene(s, true); for (let j = 0; j < i; j++) { const pb = sc.beats[j]; for (const c of [...(pb.do || []), ...(pb.interactive?.do || []), ...(pb.interactive?.onDone || [])]) run(c, true); }
        world.camera.focus(shot(sc, b, i), true);
      } else if (i === 0) enterScene(s, false); else { arriveMs = 0; world.camera.focus(shot(sc, b, i), false, b.via); }
      if (b.interactive) b.interactive.__done = false;
      const go = () => { if (natural && i === 0 && b.focus) world.camera.focus(b.focus); for (const c of b.do || []) run(c); };
      if (natural && i === 0 && arriveMs) later(arriveMs, go); else go();
      if (b.interactive && b.interactive.type !== 'quiz') api.gate.wait(); else api.gate.done();   // the story waits until the child has done the step
      say(b, arriveMs);
    };
  }));
  queueMicrotask(() => { const st = window.__story; if (!st) return; const g = st.goToScene, gb = st.goToBeat; st.step = (s, b) => gb(s, b); st.goToScene = (x, o = {}) => { forced = true; return g(x, o); }; st.goToBeat = (x, y, o) => { forced = true; return gb(x, y, o); }; st.replay = () => { forced = true; g(0, { instant: true }); }; });
  attachInteractive(api);
  return actions;
}
