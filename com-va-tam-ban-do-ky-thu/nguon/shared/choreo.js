// Choreography: runs each beat's `do` commands, scene journeys (camera glide + friends running over) and jumps (previous button / QA).
import { ease } from './stage.js';
import { attachInteractive } from './interact.js?v=7';
import { xepXong } from './tro-moi.js?v=1';
import { TAY_NGHE } from './tay-nghe.js?v=2';
import { duongXe, datXe, yawCua, lenXe, thaXe, chayXe } from './xe.js?v=1';
import { attachTouchLines } from './cham.js?v=1';
import { say } from './tts.js';
import { bat, vao, dang, nhun, thoiDeo } from './deo.js';
import { installNavWalk } from './nav-walk.js?v=3';
import { createStepGate } from '../engine/book-steps.js?v=2';

export function createChoreo({ app, world, cast, script }) {
  const P = world.P, holds = {}; for (const [k, d] of Object.entries(world.defs)) holds[k] = d.hold || {};
  // the kit's hand sockets fit the small friends; people sculpted at full size get theirs moved down to the hands
  for (const a of Object.values(cast.actors)) if ((a.spec.height || 0) > 1.0 && !a.spec.hover) for (const k of ['L', 'R']) { const s = a.sockets?.[k], b = s?.parent; if (b) { const w = b.getScale().y || 1; s.setLocalPosition((k === 'L' ? 0.015 : -0.015) / w, -(a.spec.height * 0.19) / w, 0.03 / w); } }
  const audit0 = cast.auditOverlaps; if (audit0) cast.auditOverlaps = (...q) => (audit0(...q) || []).filter((o) => !(o.kind === 'actor-obstacle' && cast.actors[o.a]?.spec.onTop));   // whoever stands on a table is meant to be there
  const timers = [], later = (ms, fn) => timers.push(setTimeout(fn, ms)), clearTimers = () => { while (timers.length) clearTimeout(timers.pop()); };
  // a child who taps on early must not lose what was still to come: the end states of waiting `delay` commands are put in place at once
  const STATE = new Set(['show', 'hide', 'put', 'turn', 'move', 'size', 'fade', 'glow', 'hold', 'drop', 'attach', 'hop', 'reset', 'gian', 'dang', 'bat', 'vao']); let waiting = [];
  const flush = (apply) => { const w = waiting; waiting = []; if (apply) for (const c of w.sort((x, y) => x.at - y.at)) if (STATE.has(c.cmd[0])) run(c.cmd, true); };
  const hidden = {}, setVisible = (id, v) => { hidden[id] = !v; cast.setActorVisible(id, v); };
  const xz = (t) => { if (!t) return null; if (Array.isArray(t)) return t.length === 3 ? [t[0], t[2]] : t; const a = cast.actors[t]; if (a) return [a.curX, a.curZ]; const p = world.pos(t); return p ? [p[0], p[2]] : null; };
  const free = (key) => { const e = world.props[key]; for (const o of Object.values(cast.actors)) if (o.heldProp?.ent === e) cast.releaseProp(o.spec.id); return e; };
  function hold(id, key, over) {
    const a = cast.actors[id], e = world.props[key], h = { ...(holds[key] || {}), ...(over || {}) }; if (!a || !e) { console.error('HOLD?', id, key); return; }
    e.enabled = true; unfade(e); if (a.heldProp?.ent === e) return; free(key); if (a.heldProp) cast.releaseProp(id);
    cast.holdProp(id, e, h.socket || 'FRONT', h.offset || [0, 0.02, 0.2], h.euler || [0, 0, 0], [1, 1, 1]);
  }
  const nodeOf = (ref) => { const n = P.node(ref); if (!n) console.error('NO_NODE', ref); return n; };
  const rest = (n) => (n.__rest ||= { p: n.getLocalPosition().clone(), r: n.getLocalRotation().clone(), s: n.getLocalScale().clone() });
  const qa = new pc.Quat(), qb = new pc.Quat(), va = new pc.Vec3();
  // every walk and run finds its way round walls, tables, trees and the big things that stand on the floor just now
  const zx = Object.values(world.J.zones).filter(Number.isFinite), way = installNavWalk({ cast, obstacles: () => world.J.obstacles, soft: world.J.soft || [], props: () => world.props, x0: Math.min(...zx) - 5, x1: Math.max(...zx) + 5 });
  world.way = way; world.run = (c, now) => run(c, now);
  // moving a part or a whole prop. `k` = 0..1 lets sliders and swipes drive the same moves by hand
  // opacity relative to the piece's own (glass stays glass)
  const solid = (m, o) => { m.__op0 ||= { o: m.opacity, b: m.blendType, d: m.depthWrite }; const B = m.__op0, full = o >= .999; m.opacity = B.o * o; m.blendType = full ? B.b : pc.BLEND_NORMAL; m.depthWrite = full ? B.d : false; m.update(); };
  const unfade = (e) => { if (!e?.__faded) return; e.__faded = false; for (const r of e.findComponents('render')) for (const mi of r.meshInstances) if (mi.material.__op0) solid(mi.material, 1); };
  world.unfade = unfade;
  const DRIVE = {
    xe(ref, pts, from, o) { const e = nodeOf(ref), p = e.getPosition(); duongXe(world, [[0, 0, 0], [0, 0, 1]]); const d = duongXe(world, pts, [p.x, p.y, p.z], o); if (!e.__xeY) e.__xeY = {}; const y0 = yawCua(e); return (k) => { e.__anim = null; e.__touched = true; const q = d(k); datXe(e, q, y0, Math.min(1, k * q.dai / .5), o); }; },
    turn(ref, to, from) { const n = nodeOf(ref); if (!n) return () => {}; const r = rest(n), f = from || [0, 0, 0]; return (k) => { qa.setFromEulerAngles(f[0] + (to[0] - f[0]) * k, f[1] + (to[1] - f[1]) * k, f[2] + (to[2] - f[2]) * k); n.setLocalRotation(qb.mul2(r.r, qa)); }; },
    move(ref, to, from, arc = 0) { const n = nodeOf(ref); if (!n) return () => {}; const r = rest(n), f = from || [0, 0, 0]; return (k) => n.setLocalPosition(r.p.x + f[0] + (to[0] - f[0]) * k, r.p.y + f[1] + (to[1] - f[1]) * k + (arc && k < 1 ? Math.sin(Math.PI * k) * arc : 0), r.p.z + f[2] + (to[2] - f[2]) * k); },
    size(ref, to, from = 1) { const n = nodeOf(ref); if (!n) return () => {}; const r = rest(n), T = Array.isArray(to) ? to : [to, to, to], F = Array.isArray(from) ? from : [from, from, from]; return (k) => { n.enabled = true; n.setLocalScale(r.s.x * Math.max(.001, F[0] + (T[0] - F[0]) * k), r.s.y * Math.max(.001, F[1] + (T[1] - F[1]) * k), r.s.z * Math.max(.001, F[2] + (T[2] - F[2]) * k)); }; },
    glow(ref, to, from = 0, hex = '#ffe9b0') { const n = nodeOf(ref); if (!n) return () => {}; const c = new pc.Color().fromString(hex), mis = n.findComponents('render').flatMap((r) => r.meshInstances); n.__mats0 ||= mis.map((mi) => [mi, mi.material.emissive.clone()]); return (k) => { const g = from + (to - from) * k; for (const mi of mis) { mi.material.emissive = new pc.Color(c.r * g, c.g * g, c.b * g); mi.material.update(); } }; },
    fade(ref, to, from = 1) { const n = nodeOf(ref); if (!n) return () => {}; const mis = n.findComponents('render').flatMap((r) => r.meshInstances); return (k) => { const o = from + (to - from) * k; for (const mi of mis) solid(mi.material, o); n.__faded = o < .999; n.enabled = o > .01; }; },
  };
  // glide a whole prop to a place in the world on a little arc: ['put', prop, place, rot?, ms?, arc?]
  function put(key, place, rot, ms = 650, now = false, arc = 0.16) {
    const e = free(key), to = world.pos(place); if (!e || !to) { console.error('PUT?', key, place); return; } e.enabled = true;
    const p0 = e.getPosition().clone(), q0 = e.getRotation().clone(); if (e.parent !== world.root) { e.reparent(world.root); e.setLocalScale(1, 1, 1); }
    const q1 = rot ? new pc.Quat().setFromEulerAngles(...rot) : new pc.Quat().setFromEulerAngles(...(P.rec[key].home.rot || [0, 0, 0])), step = (k) => { const s = ease(k); va.set(p0.x + (to[0] - p0.x) * s, p0.y + (to[1] - p0.y) * s + Math.sin(Math.PI * k) * arc, p0.z + (to[2] - p0.z) * s); e.setPosition(va); qa.slerp(q0, q1, s); e.setRotation(qa); };
    const id = e.__anim = {}; if (now || ms <= 0) step(1); else { id.den = () => step(1); world.tween(ms, (k) => { if (e.__anim === id) { step(k); if (k >= 1) id.den = null; } }); }
  }
  // a little animal prop jumps over to a place in n hops, squashing where it lands
  function hop(key, to0, n, ms, rot, now, H = 0.32) {
    const e = free(key), to = world.pos(to0); if (!e || !to) { console.error('HOP?', key, to0); return; } e.enabled = true; const p0 = e.getPosition().clone(), q0 = e.getRotation().clone(); if (e.parent !== world.root) e.reparent(world.root);
    const dx = to[0] - p0.x, dz = to[2] - p0.z, q1 = rot ? new pc.Quat().setFromEulerAngles(...rot) : q0, qr = Math.hypot(dx, dz) > 0.05 ? new pc.Quat().setFromEulerAngles(0, Math.atan2(dx, dz) * 180 / Math.PI, 0) : q1, w = e.__wrap, id = e.__anim = {};
    const step = (k) => { const t = Math.min(n - 1e-4, k * n), i = Math.floor(t), u = t - i, x = p0.x + dx * k, z = p0.z + dz * k, g0 = i ? world.heightFn(p0.x + dx * i / n, p0.z + dz * i / n) : p0.y, g1 = i === n - 1 ? to[1] : world.heightFn(p0.x + dx * (i + 1) / n, p0.z + dz * (i + 1) / n);
      e.setPosition(x, g0 + (g1 - g0) * u + Math.sin(Math.PI * u) * H, z); if (k >= 1) { e.setPosition(to[0], to[1], to[2]); e.setRotation(q1); } else { qa.slerp(k < .12 ? q0 : qr, k > .85 ? q1 : qr, k < .12 ? k / .12 : k > .85 ? (k - .85) / .15 : 0); e.setRotation(qa); }
      if (w) { const s0 = w.__s0 ||= w.getLocalScale().x, sq = k >= 1 ? 0 : Math.pow(Math.abs(Math.cos(Math.PI * u)), 6) * .16; w.setLocalScale(s0 * (1 + sq * .6), s0 * (1 - sq), s0 * (1 + sq * .6)); } };
    if (now || ms <= 0) step(1); else { id.den = () => step(1); world.tween(ms, (k) => { if (e.__anim === id) { step(k); if (k >= 1) id.den = null; } }); }
  }
  function place(id, at, face) { const a = cast.actors[id]; if (!a || !at) return; const f = xz(face), yaw = f ? Math.atan2(f[0] - at[0], f[1] - at[1]) * 180 / Math.PI : a.curYaw; if (hidden[id]) setVisible(id, true); cast.setActorImmediate(id, { x: at[0], z: at[1], yaw, pose: 'idle', ignoreCollisions: Boolean(a.spec.onTop) }); }   // onTop: somebody tiny who stands on a table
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
      case 'gian': { const c = cast.actors[a[0]]; if (c) { c.gian = a[1] || null; if (now) c.__gian = { tay: 1, chan: 1, ...(a[1] || {}), lai: 1 }; } break; }      // ['gian', 'deo', { tay: 1.6, chan: 1.4 }]
      case 'bat': { const c = cast.actors[a[0]], tu = world.pos(a[1]); place(a[0], a[2], a[3]); if (c) { thoiDeo(c); if (!now && tu) bat(c, tu, a[4]); } break; }      // các dáng dẻo: xem đầu shared/deo.js
      case 'vao': { const c = cast.actors[a[0]], den = world.pos(a[1]); if (!c) break; if (now || !den) { thoiDeo(c); setVisible(a[0], false); } else vao(c, den, a[2] ?? 1100, () => setVisible(a[0], false)); break; }
      case 'dang': { const c = cast.actors[a[0]]; if (c) dang(c, a[1], a[2], now); break; }
      case 'nhun': { const c = cast.actors[a[0]]; if (c && !now) nhun(c, a[1], a[2], a[3]); break; }
      case 'hold': hold(a[0], a[1], a[2]); break;
      case 'drop': cast.releaseProp(a[0]); break;
      case 'show': { const e = nodeOf(a[0]); if (e) { e.enabled = true; e.__touched = true; unfade(e); } break; }   // whatever is shown again is solid again
      case 'hide': { const e = nodeOf(a[0]); if (e) { if (!a[0].includes('/')) free(a[0]); e.enabled = false; e.__touched = true; } break; }
      case 'reset': free(a[0]); P.reset(a[0]); break;
      case 'put': put(a[0], a[1], a[2], a[3], now, a[4]); break;
      case 'turn': case 'move': case 'size': case 'glow': case 'fade': {               // ['turn','prop/node',[rx,ry,rz],ms, from?]
        const d = DRIVE[op](a[0], a[1], a[3], a[4]), ms = a[2] ?? 600, key = `${op}:${a[0]}`, id = LAST[key] = {}; if (now || !ms) d(1); else world.tween(ms, (k) => { if (LAST[key] === id) d(ease(k)); }); break;   // the newest move of a piece wins
      }
      case 'spin': world.spin(a[0], a[1], a[2]); if (a[3] && !now) later(a[3], () => world.spin(a[0], a[1], 0)); else if (a[3]) world.spin(a[0], a[1], 0); break;
      case 'emit': if (now && !(a[2]?.loop)) break; world.fx.emit(a[0], a[1], { zone: script.scenes[curScene]?.zone, ...(a[2] || {}) }); break;
      case 'stop': world.fx.stop(a[0]); break;
      case 'light': { const k = `${a[0]}@${script.scenes[curScene].zone}`; if (now) { world.camera.stopRelight?.(); world.lighting.apply(k); } else world.camera.relight(k, a[1] ?? 2400); break; }
      case 'appear': setVisible(a[0], true); cast.setActorImmediate(a[0], { x: a[1][0], y: a[1][1], z: a[1][2], yaw: xz(a[2]) ? Math.atan2(xz(a[2])[0] - a[1][0], xz(a[2])[1] - a[1][2]) * 180 / Math.PI : 0, pose: 'idle' }); if (!now) world.starFx(a[1]); break;   // somebody pops up in a burst of stars: ['appear', id, [x,y,z], face?]
      case 'attach': { const e = free(a[0]), n = nodeOf(a[1]); if (!e || !n) break; e.enabled = true; e.__touched = true; e.__anim = null; unfade(e); e.reparent(n); const k = n.getScale().y || 1; e.setLocalPosition(...(a[2] || [0, 0, 0])); e.setLocalEulerAngles(...(a[3] || [0, 0, 0])); e.setLocalScale(1 / k, 1 / k, 1 / k); break; }   // ['attach', prop, 'other/joint', [x,y,z] in the joint's space, rot?]: rides along until put, hop, hold or reset
      case 'hop': hop(a[0], a[1], a[2] || 3, a[3] || 1200, a[4], now, a[5]); break;       // ['hop', prop, place, hops, ms, rot?, height?]
      case 'rung': { const e = nodeOf(a[0]); if (!e || now) break; e.__anim?.den?.(); const r0 = e.getLocalRotation().clone(), p0 = e.getLocalPosition().clone(), id = e.__anim = {}, ms = a[1] || 1400, q = new pc.Quat(); world.tween(ms, (k) => { if (e.__anim !== id) return; const f = Math.sin(Math.PI * k), t = k * ms / 1000; if (k >= 1) { e.setLocalRotation(r0); e.setLocalPosition(p0); return; } e.setLocalRotation(q.setFromEulerAngles(Math.sin(t * 41) * 2.4 * f, Math.sin(t * 33) * 3.2 * f, Math.sin(t * 47) * 2.6 * f).clone().mul2(r0, q)); e.setLocalPosition(p0.x, p0.y + Math.abs(Math.sin(t * 38)) * .022 * f, p0.z); }); break; }      // ['rung', prop, ms]: rung rinh tại chỗ (cuốn vở, đồng hồ, máy móc)
      case 'fx': if (!now) { world.starFx(a[0]); } break;
      case 'delay': if (now) run(a[1], true); else { const w = { at: performance.now() + a[0], cmd: a[1] }; waiting.push(w); later(a[0], () => { const i = waiting.indexOf(w); if (i >= 0) waiting.splice(i, 1); run(a[1]); }); } break;
      case 'focus': world.camera.focus(a[0], now && !onward); break;
      case 'call': { const f = script.calls?.[a[0]] || TAY_NGHE[a[0]]; if (f) f({ run, later, cast, world, now, script }, ...a.slice(1)); else console.error('NO_CALL', a[0]); break; }      // của chương trước, rồi tới hàm dùng chung (shared/tay-nghe.js)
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
      if (dist > 2.5) { const x = p.x - Math.sign(p.x - a.curX) * 0.7; cast.walkTo(id, x, way.openLane(x, LANES[lane % 5]), { speed, poseOnArrive: 'idle', ignoreCollisions: true, onArrive: finish }); pace(); } else finish();
    });
  }
  // whoever stands nearest to where they are going sets off first: nobody has to run through a friend still standing there
  function runAll(list, ms) { const byZ = [...list].sort((u, v) => u[1].z - v[1].z), way1 = Math.sign(list.reduce((s, [id, p]) => s + p.x - (cast.actors[id]?.curX ?? p.x), 0)) || 1, ahead = ([id]) => (cast.actors[id]?.curX ?? 0) * way1; [...list].sort((u, v) => ahead(v) - ahead(u)).forEach(([id, p], k) => runTo(id, p, byZ.findIndex((e) => e[0] === id), k * 140, ms - k * 140)); }
  function tuck(keep = []) {   // things in the arms shrink away before a run, unless the next scene keeps them
    for (const a of Object.values(cast.actors)) { const h = a.heldProp; if (!h || keep.includes(h.ent.__key)) continue; const t0 = performance.now(); const step = () => { if (a.heldProp !== h) return; const k = 1 - Math.min(1, (performance.now() - t0) / 260); h.worldScale = [k, k, k].map((v) => Math.max(0.001, v)); if (k > 0) requestAnimationFrame(step); else { cast.releaseProp(a.spec.id); P.reset(h.ent.__key); h.ent.enabled = !P.rec[h.ent.__key].opts.hidden && P.rec[h.ent.__key].home.zone !== undefined; } }; step(); }
  }
  const stand = (id, p) => { setVisible(id, true); cast.setActorImmediate(id, { x: p.x, y: p.y, z: p.z, yaw: p.yaw ?? 0, pose: 'idle', ignoreCollisions: Boolean(cast.actors[id]?.spec.onTop) }); };
  // startActors with `xe`: they come by car. Riders of one car share it; the first one listed gives the parking place
  function xeTruoc(here, ms) { const L = {}; for (const [id, p] of Object.entries(here)) if (p.xe) (L[p.xe] ||= []).push([id, p]); for (const [key, ai] of Object.entries(L)) { const e = nodeOf(key), p = ai[0][1]; if (!e) continue; ai.forEach(([id, q], i) => { lenXe(e, world.defs[key]?.model || key, cast.actors[id], q.ghe || (i ? 'sau' : 'lai')); }); const c = e.getPosition(); e.enabled = true; if (!ms) { run(['put', key, [p.x, p.y ?? world.heightFn(p.x, p.z), p.z], [0, p.yaw || 0, 0], 0, 0], true); continue; } const g = Math.sign(p.x - c.x) || 1; chayXe({ world, now: false }, key, p.duong || [[c.x + g * .9, .58], [p.x - g * .9, .58], [p.x, p.z]], ms, { yaw: p.yaw }); } }
  let curScene = -1, curZone = null, arriveMs = 0;
  function enterScene(s, jump) {
    const sc = script.scenes[s], prev = script.scenes[curScene], L = `${sc.light}@${sc.zone}`, here = sc.startActors || {}; arriveMs = 0; for (const [id, a] of Object.entries(cast.actors)) { a.taban = here[id]?.taban; if (jump || !here[id]?.xe) thaXe(a); if (jump || a.__bay) thoiDeo(a); else { a.gian = null; if (a.__dang) dang(a, null, 300); } }   // taban: height of the table top somebody sits at; the resting hands lie on it (tay.js)
   
    const dress = (now) => { for (const c of sc.setup || []) run(c, now); };
    if (jump || !prev) {
      world.camera.stopTravel(); world.lighting.apply(L); world.camera.focus(null, true);
      for (const a of Object.values(cast.actors)) if (a.heldProp) cast.releaseProp(a.spec.id);
      world.resetAll(); for (const id of Object.keys(cast.actors)) if (!here[id]) setVisible(id, false); for (const [id, p] of Object.entries(here)) stand(id, p);
      xeTruoc(here, 0); curScene = s; dress(true);
    } else {
      const moved = sc.zone !== curZone, far = moved ? Math.abs((world.J.zones[sc.zone] ?? 0) - (world.J.zones[curZone] ?? 0)) : 0, ms = moved ? sc.travelMs || Math.max(3600, Math.min(5600, 2300 + far * 135)) : 2300;
      world.camera.focus(null); world.camera.travelTo(L, { ms, glide: moved }); arriveMs = ms + 150; tuck(sc.carry); for (const c of sc.leave || []) run(c);
      const runners = []; for (const [id, p] of Object.entries(here)) if (hidden[id]) stand(id, p); else if (!p.xe) runners.push([id, p]); runAll(runners, ms); xeTruoc(here, ms);
      later(ms * 0.55, () => { if (moved) world.resetZone(prev.zone); for (const id of Object.keys(cast.actors)) if (!here[id]) setVisible(id, false); });
      curScene = s; later(moved ? ms * 0.3 : 100, () => dress(true));
    }
    curZone = sc.zone;
  }

  // framing of a beat: its own close-up, else the scene's nearer `close` view (from the second beat on), else the wide view
  const shot = (sc, b, i) => (b.focus !== undefined ? b.focus : i > 0 ? b.__near || sc.close || null : null);
  // a line without its own framing: come nearer to the one who speaks and the friends beside them (positions follow the walks of the scene so far)
  for (const sc of script.scenes) {
    const at = {}; for (const [id, p] of Object.entries(sc.startActors || {})) if (cast.actors[id] && !cast.actors[id].spec.hover) at[id] = [p.x, p.z];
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
      if (natural && last) { const pb = script.scenes[last.s].beats[last.i], it = pb.interactive; if (it && !it.__done) for (let q = it; q; q = q.next) for (const c of [...(q.do || []), ...xepXong(q), ...(q.onDone || [])]) if (!['walk', 'emit', 'fx'].includes(c[0])) run(c, true); } onward = false;
      last = { s, i }; pend = mine;
      if (!natural) {
        enterScene(s, true); for (let j = 0; j < i; j++) { const pb = sc.beats[j]; for (const c of pb.do || []) run(c, true);
          for (let it = pb.interactive; it; it = it.next) for (const c of [...(it.do || []), ...xepXong(it), ...(it.onDone || [])]) run(c, true); }   // what the child laid in its place stays there
        world.camera.focus(shot(sc, b, i), true);
      } else if (i === 0) enterScene(s, false); else { arriveMs = 0; world.camera.focus(shot(sc, b, i)); }
      if (b.interactive) b.interactive.__done = false;
      const go = () => { if (natural && i === 0 && b.focus) world.camera.focus(b.focus); for (const c of b.do || []) run(c); };
      if (natural && i === 0 && arriveMs) later(arriveMs, go); else go();
      if (b.interactive && b.interactive.type !== 'quiz') api.gate.wait(); else api.gate.done();   // the story waits until the child has done the step
      if (!b.silent) say(b, arriveMs);
    };
  }));
  queueMicrotask(() => { const st = window.__story; if (!st) return; const g = st.goToScene, gb = st.goToBeat; st.step = (s, b) => gb(s, b); st.goToScene = (x, o = {}) => { forced = true; return g(x, o); }; st.goToBeat = (x, y, o) => { forced = true; return gb(x, y, o); }; st.replay = () => { forced = true; g(0, { instant: true }); }; });
  attachInteractive(api); api.arrive = () => arriveMs; attachTouchLines(api);
  return actions;
}
