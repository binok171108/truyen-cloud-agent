// Choreography: runs each beat's `do` commands, scene journeys (camera glide + friends running over) and jumps (previous button / QA).
import { ease } from './stage.js';
import { attachInteractive } from './interact.js';
import { say } from './tts.js';
import { createNav } from './nav.js';
import { createStepGate } from '../engine/book-steps.js?v=2';

export function createChoreo({ app, world, cast, script }) {
  const P = world.P, holds = {}; for (const [k, d] of Object.entries(world.defs)) holds[k] = d.hold || {};
  // the kit's hand sockets fit the small friends; people sculpted at full size get theirs moved down to the hands
  for (const a of Object.values(cast.actors)) if ((a.spec.height || 0) > 1.0 && !a.spec.hover) for (const k of ['L', 'R']) { const s = a.sockets?.[k], b = s?.parent; if (b) { const w = b.getScale().y || 1; s.setLocalPosition((k === 'L' ? 0.015 : -0.015) / w, -(a.spec.height * 0.19) / w, 0.03 / w); } }
  const timers = [], later = (ms, fn) => timers.push(setTimeout(fn, ms)), clearTimers = () => { while (timers.length) clearTimeout(timers.pop()); };
  // a child who taps on early must not lose what was still to come: the end states of waiting `delay` commands are put in place at once
  const STATE = new Set(['show', 'hide', 'put', 'turn', 'move', 'size', 'fade', 'glow', 'kinh', 'hold', 'drop', 'lid', 'reset']); let waiting = [];
  const flush = (apply) => { const w = waiting; waiting = []; if (apply) for (const c of w.sort((x, y) => x.at - y.at)) if (STATE.has(c.cmd[0])) run(c.cmd, true); };
  const hidden = {}, setVisible = (id, v) => { hidden[id] = !v; cast.setActorVisible(id, v); };
  const xz = (t) => { if (!t) return null; if (Array.isArray(t)) return t.length === 3 ? [t[0], t[2]] : t; const a = cast.actors[t]; if (a) return [a.curX, a.curZ]; const p = world.pos(t); return p ? [p[0], p[2]] : null; };
  const free = (key) => { const e = world.props[key]; for (const o of Object.values(cast.actors)) if (o.heldProp?.ent === e) cast.releaseProp(o.spec.id); return e; };
  function hold(id, key, over) {
    const a = cast.actors[id], e = world.props[key], h = { ...(holds[key] || {}), ...(over || {}) }; if (!a || !e) { console.error('HOLD?', id, key); return; }
    if (id === 'noi' && (h.socket || 'FRONT') === 'FRONT') h.offset = [h.offset?.[0] ?? 0, (h.offset?.[1] ?? .02), (h.offset?.[2] ?? .2) + .17];   // his belly is round
    e.enabled = true; unfade(e); if (a.heldProp?.ent === e) return; free(key); if (a.heldProp) cast.releaseProp(id);
    cast.holdProp(id, e, h.socket || 'FRONT', h.offset || [0, 0.02, 0.2], h.euler || [0, 0, 0], [1, 1, 1]);
  }
  // Nồi Lốc Cốc's lid is the `head` joint: it lifts, hops and rattles on top of whatever pose the kit plays
  const LID = { open: 0, goal: 0, ms: 500, hop: 0, vel: 0, shake: 0, sq: 0 };
  { const cu = cast.update; cast.update = (el, dt) => {
    cu(el, dt); const a = cast.actors.noi, h = a?.bones?.head; if (!h || !a.wrap.enabled) return; const d = Math.min(dt, .05);
    LID.open += Math.sign(LID.goal - LID.open) * Math.min(Math.abs(LID.goal - LID.open), d * 1000 / LID.ms);
    LID.vel -= 1.9 * d; LID.hop += LID.vel * d; if (LID.hop < 0) { LID.hop = 0; LID.vel = LID.vel < -.12 ? -LID.vel * .38 : 0; }
    LID.shake = Math.max(0, LID.shake - d); LID.sq += (0 - LID.sq) * Math.min(1, d * 7);
    // the lid rests level on the rim: the kit's head nods are left out for him, and whatever tips the lid also lifts it by as much as its low edge would sink
    const talk = a.speaking ? Math.abs(Math.sin(el * 11)) * .0045 : 0, r = LID.shake > 0 ? Math.abs(Math.sin(el * 31)) * .008 : 0, o = LID.open, tx = -o * 24, tz = (r ? Math.sin(el * 27) * 7 : 0) + LID.hop * 160 * Math.sin(el * 9), S = h.unit ||= a.bones.head.bp[1] / .167;
    h.e.setLocalPosition(h.bp[0], h.bp[1] + (LID.hop + talk + r + o * .030) + S * .1123 * (Math.sin(Math.abs(tx) * Math.PI / 180) + Math.sin(Math.abs(tz) * Math.PI / 180)), h.bp[2] - o * .012);
    h.e.setLocalRotation(new pc.Quat().setFromEulerAngles(tx, 0, tz).mul(new pc.Quat().copy(h.bq)));
    a.holder.setLocalScale(1 + LID.sq * .5, 1 - LID.sq, 1 + LID.sq * .5);
  }; }
  function sneeze(face) {
    const t = xz(face); if (t) cast.faceAt('noi', t); const top = 'noi/top';
    LID.shake = .9; cast.setPose('noi', 'gasp', { speaking: true }); LID.sq = -.05; world.fx.emit('steam', top, { n: 3 });
    later(620, () => { LID.sq = -.12; world.fx.emit('steam', top, { n: 4 }); });
    later(980, () => { LID.sq = .26; LID.vel = .86; LID.shake = .6; cast.setPose('noi', 'bendPull'); world.fx.emit('steam', top, { n: 22, area: [.12, .05, .08] }); world.fx.emit('dust', 'noi', { n: 12, area: [.2, .1, .1] }); });
    later(1900, () => cast.setPose('noi', 'idle'));
  }
  // every walk and run finds its way round walls, tables, trees and the big things that stand on the floor just now
  let solid0 = null; const nav = createNav(() => { const o = world.J.obstacles || []; if (!solid0 || solid0.n !== o.length) { solid0 = [...o, ...(world.J.soft || [])]; solid0.n = o.length; } return solid0; }), walk0 = cast.walkTo; setTimeout(() => { const b = world.J.zones, xs = Object.values(b).filter(Number.isFinite); nav.warm(Math.min(...xs) - 5, Math.max(...xs) + 5); }, 1500);
  const bulky = () => { const out = [], held = new Set(Object.values(cast.actors).map((a) => a.heldProp?.ent)); for (const e of Object.values(world.props)) { if (!e?.enabled || held.has(e)) continue; for (const r of e.findComponents('render')) { if (!r.enabled || !r.entity.enabled) continue; for (const mi of r.meshInstances) { const c = mi.aabb.center, h = mi.aabb.halfExtents; if (c.y - h.y > .7 || c.y + h.y < .32 || h.x > 3 || h.x * h.z < .003) continue; out.push({ kind: 'obb', x: c.x, z: c.z, hx: h.x * .92, hz: h.z * .92 }); } } } return out; };
  cast.walkTo = (id, x, z, o = {}) => {
    const a = cast.actors[id]; if (!a) return; if (a.spec.hover) { walk0(id, x, z, o); return; }
    walk0(id, x, z, { ...o, ignoreCollisions: true }); const from = [a.curX, a.curZ], extra = bulky().filter((b) => b.x + b.hx > Math.min(from[0], x) - 2.6 && b.x - b.hx < Math.max(from[0], x) + 2.6), folk = Object.values(cast.actors).filter((f) => f !== a && f.wrap.enabled && f.visible !== false && !f.spec.hover && !f.waypoints?.length).map((f) => [f.curX, f.curZ]);
    const pts = nav.route(from, [x, z], extra, folk), tight = nav.worst(from, pts) < .29; a.waypoints = pts.map((p) => [...p]); a.ignoreCollisions = Boolean(o.ignoreCollisions || tight); a.navLen = nav.length(from, pts);
    const done = a.onArrive; a.onArrive = (w) => { a.ignoreCollisions = false; done?.(w); };
  };
  world.nav = nav; world.bulky = bulky; world.run = (c, now) => run(c, now);
  const nodeOf = (ref) => { const n = P.node(ref); if (!n) console.error('NO_NODE', ref); return n; };
  const rest = (n) => (n.__rest ||= { p: n.getLocalPosition().clone(), r: n.getLocalRotation().clone(), s: n.getLocalScale().clone() });
  const qa = new pc.Quat(), qb = new pc.Quat(), va = new pc.Vec3();
  // moving a part or a whole prop. `k` = 0..1 lets sliders and swipes drive the same moves by hand
  // opacity relative to the piece's own (glass stays glass)
  const solid = (m, o) => { m.__op0 ||= { o: m.opacity, b: m.blendType, d: m.depthWrite }; const B = m.__op0, full = o >= .999; m.opacity = B.o * o; m.blendType = full ? B.b : pc.BLEND_NORMAL; m.depthWrite = full ? B.d : false; m.update(); };
  const unfade = (e) => { if (!e?.__faded) return; e.__faded = false; for (const r of e.findComponents('render')) for (const mi of r.meshInstances) if (mi.material.__op0) solid(mi.material, 1); };
  world.unfade = unfade;
  const DRIVE = {
    turn(ref, to, from) { const n = nodeOf(ref); if (!n) return () => {}; const r = rest(n), f = from || [0, 0, 0]; return (k) => { qa.setFromEulerAngles(f[0] + (to[0] - f[0]) * k, f[1] + (to[1] - f[1]) * k, f[2] + (to[2] - f[2]) * k); n.setLocalRotation(qb.mul2(r.r, qa)); }; },
    move(ref, to, from) { const n = nodeOf(ref); if (!n) return () => {}; const r = rest(n), f = from || [0, 0, 0]; return (k) => n.setLocalPosition(r.p.x + f[0] + (to[0] - f[0]) * k, r.p.y + f[1] + (to[1] - f[1]) * k, r.p.z + f[2] + (to[2] - f[2]) * k); },
    size(ref, to, from = 1) { const n = nodeOf(ref); if (!n) return () => {}; const r = rest(n), T = Array.isArray(to) ? to : [to, to, to], F = Array.isArray(from) ? from : [from, from, from]; return (k) => { n.enabled = true; n.setLocalScale(r.s.x * Math.max(.001, F[0] + (T[0] - F[0]) * k), r.s.y * Math.max(.001, F[1] + (T[1] - F[1]) * k), r.s.z * Math.max(.001, F[2] + (T[2] - F[2]) * k)); }; },
    glow(ref, to, from = 0, hex = '#ffe9b0') { const n = nodeOf(ref); if (!n) return () => {}; const c = new pc.Color().fromString(hex), mis = n.findComponents('render').flatMap((r) => r.meshInstances); n.__mats0 ||= mis.map((mi) => [mi, mi.material.emissive.clone()]); return (k) => { const g = from + (to - from) * k; for (const mi of mis) { mi.material.emissive = new pc.Color(c.r * g, c.g * g, c.b * g); mi.material.update(); } }; },
    fade(ref, to, from = 1) { const n = nodeOf(ref); if (!n) return () => {}; const mis = n.findComponents('render').flatMap((r) => r.meshInstances); return (k) => { const o = from + (to - from) * k; for (const mi of mis) solid(mi.material, o); n.__faded = o < .999; n.enabled = o > .01; }; },
  };
  // glide a whole prop to a place in the world on a little arc: ['put', prop, place, rot?, ms?, arc?]
  function put(key, place, rot, ms = 650, now = false, arc = 0.16) {
    const e = free(key), to = world.pos(place); if (!e || !to) { console.error('PUT?', key, place); return; } e.enabled = true;
    const p0 = e.getPosition().clone(), q0 = e.getRotation().clone(); if (e.parent !== world.root) e.reparent(world.root);
    const q1 = rot ? new pc.Quat().setFromEulerAngles(...rot) : new pc.Quat().setFromEulerAngles(...(P.rec[key].home.rot || [0, 0, 0])), step = (k) => { const s = ease(k); va.set(p0.x + (to[0] - p0.x) * s, p0.y + (to[1] - p0.y) * s + Math.sin(Math.PI * k) * arc, p0.z + (to[2] - p0.z) * s); e.setPosition(va); qa.slerp(q0, q1, s); e.setRotation(qa); };
    const id = e.__anim = {}; if (now || ms <= 0) step(1); else world.tween(ms, (k) => { if (e.__anim === id) step(k); });
  }
  function place(id, at, face) { const a = cast.actors[id]; if (!a || !at) return; const f = xz(face), yaw = f ? Math.atan2(f[0] - at[0], f[1] - at[1]) * 180 / Math.PI : a.curYaw; if (hidden[id]) setVisible(id, true); cast.setActorImmediate(id, { x: at[0], z: at[1], yaw, pose: 'idle' }); }
  const LAST = {};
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
      case 'reset': free(a[0]); P.reset(a[0]); break;
      case 'put': put(a[0], a[1], a[2], a[3], now, a[4]); break;
      case 'turn': case 'move': case 'size': case 'glow': case 'fade': {               // ['turn','prop/node',[rx,ry,rz],ms, from?]
        const d = op === 'glow' ? DRIVE.glow(a[0], a[1], a[3], a[4]) : DRIVE[op](a[0], a[1], a[3]), ms = a[2] ?? 600, key = `${op}:${a[0]}`, id = LAST[key] = {}; if (now || !ms) d(1); else world.tween(ms, (k) => { if (LAST[key] === id) d(ease(k)); }); break;   // the newest move of a piece wins
      }
      case 'spin': world.spin(a[0], a[1], a[2]); if (a[3] && !now) later(a[3], () => world.spin(a[0], a[1], 0)); else if (a[3]) world.spin(a[0], a[1], 0); break;
      case 'emit': if (now && !(a[2]?.loop)) break; world.fx.emit(a[0], a[1], { zone: script.scenes[curScene]?.zone, ...(a[2] || {}) }); break;
      case 'stop': world.fx.stop(a[0]); break;
      case 'light': { const k = `${a[0]}@${script.scenes[curScene].zone}`; if (now) world.lighting.apply(k); else world.camera.relight(k, a[1] ?? 2400); break; }
      case 'kinh': world.book.setMode(a[0] === 'ro' ? 'dung' : a[0] === 'trang' ? 'trang' : 'sai'); if (a[0] === 've' && !now) world.fx.emit('drops', 'kinh', { n: 10, area: [.2, .12, .02] }); if (a[0] === 'ro') world.props.khan.enabled = false; break;   // ['kinh','ro'] clear glass · ['kinh','mo'] fogged with the wrong drawing · ['kinh','ve'] Nồi draws it (before that, in scene 1, the steam is plain)
      case 'sneeze': if (!now) sneeze(a[0]); break;                                   // ['sneeze', face?]  "Hắt-xì-cốc!" (~2 s): turn away from the food first
      case 'lid': LID.goal = a[0]; LID.ms = now ? 1 : a[1] ?? 500; if (now) LID.open = a[0]; break;   // ['lid', 0..1, ms?] lifts the lid
      case 'rattle': if (!now) LID.shake = (a[0] ?? 900) / 1000; break;                // lốc cốc, lốc cốc
      case 'fx': if (!now) { world.starFx(a[0]); } break;
      case 'delay': if (now) run(a[1], true); else { const w = { at: performance.now() + a[0], cmd: a[1] }; waiting.push(w); later(a[0], () => { const i = waiting.indexOf(w); if (i >= 0) waiting.splice(i, 1); run(a[1]); }); } break;
      case 'focus': world.camera.focus(a[0], now); break;
      case 'call': script.calls?.[a[0]]?.({ run, later, cast, world, now }, ...a.slice(1)); break;
      default: console.error('UNKNOWN_OP', op);
    }
  }

  // ── a journey: friends run over in loose lanes of the path while the camera glides and the light changes
  const LANES = [0.2, 0.65, 1.1, 0.42];
  const openLane = (x, z) => { let best = z, top = -9; for (let k = 0; k < 9; k++) { const t = z + (k % 2 ? -1 : 1) * Math.ceil(k / 2) * 0.13; if (t < -0.1 || t > 1.25) continue; const c = nav.worst([x, t], [[x, t]]); if (c > 0.31) return t; if (c > top) { top = c; best = t; } } return best; };
  function runTo(id, p, lane, delay, ms) {
    later(delay, () => {
      const a = cast.actors[id]; if (!a) return; const dist = Math.abs(a.curX - p.x), speed = Math.max(1.7, Math.min(6.2, dist / (ms * 0.00082))), pace = () => { a.walkSpeed = Math.max(1.7, Math.min(7, (a.navLen || dist) / (ms * 0.00082))); };
      if (a.spec.hover) { cast.flyTo(id, p.x, p.y ?? 1.5, p.z, { speed: speed * 1.05 }); return; }
      const face = p.yaw !== undefined ? [p.x + Math.sin(p.yaw * Math.PI / 180), p.z + Math.cos(p.yaw * Math.PI / 180)] : null, finish = () => cast.walkTo(id, p.x, p.z, { speed: Math.min(1.8, speed * 0.6), facePos: face, poseOnArrive: 'idle' });
      if (dist > 2.5) cast.walkTo(id, p.x - Math.sign(p.x - a.curX) * 0.7, openLane(p.x - Math.sign(p.x - a.curX) * 0.7, LANES[lane % 4]), { speed, poseOnArrive: 'idle', ignoreCollisions: true, onArrive: finish }), pace(); else finish();
    });
  }
  function runAll(list, ms) { const byZ = [...list].sort((u, v) => u[1].z - v[1].z), dx = ([id, p]) => Math.abs((cast.actors[id]?.curX ?? 0) - p.x); [...list].sort((u, v) => dx(v) - dx(u)).forEach(([id, p], k) => runTo(id, p, byZ.findIndex((e) => e[0] === id), k * 140, ms - k * 140)); }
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
      const plen = last ? script.scenes[last.s].beats.length : 0, natural = !forced && last && ((s === last.s && i === last.i + 1) || (s === last.s + 1 && i === 0 && last.i === plen - 1)); forced = false; flush(natural);
      // moved on without finishing the last activity: put its result in place so the story still makes sense
      if (natural && last) { const pb = script.scenes[last.s].beats[last.i], it = pb.interactive; if (it && !it.__done) for (const c of [...(it.do || []), ...(it.onDone || [])]) if (!['walk', 'emit', 'fx'].includes(c[0])) run(c, true); }
      last = { s, i }; pend = mine;
      if (!natural) {
        enterScene(s, true); for (let j = 0; j < i; j++) { const pb = sc.beats[j]; for (const c of [...(pb.do || []), ...(pb.interactive?.do || []), ...(pb.interactive?.onDone || [])]) run(c, true); }
        world.camera.focus(shot(sc, b, i), true);
      } else if (i === 0) enterScene(s, false); else { arriveMs = 0; world.camera.focus(shot(sc, b, i)); }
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
