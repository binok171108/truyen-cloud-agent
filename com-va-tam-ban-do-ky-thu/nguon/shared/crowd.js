// Nobody runs into or through somebody else: in every step each walking friend looks a good second ahead, sees where the others stand and go, and picks the nearest free direction and pace
// (never towards a wall or a table). Everything stays one unbroken run: directions and paces only, no jumps. Sits round cast.update, so all chapters have it
import { clearance } from './nav.js?v=2';
import { resolveCollisions } from '../engine/nav-avoid.js';
import { grownUps } from './nguoilon.js?v=3'; import { giaDinhDeo } from './deo.js'; import { theoXe } from './xe.js?v=1';
const R = .62, AHEAD = 1.1, ANG = [0, .22, -.22, .45, -.45, .75, -.75, 1.1, -1.1, 1.5, -1.5, 2.1, -2.1], PACE = [1, .72, .42, .12];   // R = room two bodies need, middle to middle
export function installCrowd({ cast, nav, obstacles, things }) {
  const step0 = cast.update, was = {}, on = (a) => a.waypoints?.length > 0, seen = (a) => a.wrap.enabled && a.visible !== false && !a.spec.hover;
  // the spot the kit would push somebody to who stands too close to a wall: walk there at once
  const settle = (a, x, z) => { const f = { spec: a.spec, curX: x, curZ: z, waypoints: [] }; for (let i = 0; i < 8; i++) resolveCollisions([f], obstacles()); return [f.curX, f.curZ]; };
  const line = (x, z, u, w) => { const L = Math.hypot(u - x, w - z), n = Math.max(1, Math.ceil(L / .1)); let m = 9; for (let i = 0; i <= n; i++) m = Math.min(m, nav.clear(x + (u - x) * i / n, z + (w - z) * i / n)); return m; };
  function beside(a, all, h) {
    const g = a.waypoints.at(-1), still = all.filter((b) => b !== a && !on(b)), D = Math.hypot(g[0] - a.curX, g[1] - a.curZ), free = (x, z) => Math.min(9, ...still.map((b) => Math.hypot(b.curX - x, b.curZ - z))); a.crowdNear = D < .35 ? (a.crowdNear || 0) + h : 0; if (D > 1.4) return; let to = null;
    if (free(g[0], g[1]) < .6) { let low = 1e9; for (const b of still) { if (Math.hypot(b.curX - g[0], b.curZ - g[1]) >= .6) continue; for (const r of [.63, .74, .9]) for (let k = 0; k < 24; k++) { const x = b.curX + Math.sin(k * Math.PI / 12) * r, z = b.curZ + Math.cos(k * Math.PI / 12) * r, m = nav.clear(x, z), f = free(x, z), c = Math.hypot(x - g[0], z - g[1]) + Math.hypot(x - a.curX, z - a.curZ) * .35 + Math.max(0, .3 - m) * 20 + Math.max(0, .62 - f) * 20 + Math.max(0, .25 - line(a.curX, a.curZ, x, z)) * 4 + (z > 1.7 ? 2 : 0); if (c < low) { low = c; to = [x, z]; } } } if (to && low > 3) to = null; }
    if (!to && (a.crowdNear > (D < .16 && a.crowdOff > 0 ? .1 : .4) || a.crowdWait > 1.6 && D < 1 || a.crowdStall > 1.8 && D < 1.4)) to = [a.curX, a.curZ];   // no way in: here will do
    if (to) { if (a.navGoal?.x === g[0] && a.navGoal.z === g[1]) { a.navGoal.x = to[0]; a.navGoal.z = to[1]; } g[0] = to[0]; g[1] = to[1]; if (a.waypoints.length > 1 && line(a.curX, a.curZ, g[0], g[1]) > .16) a.waypoints.splice(0, a.waypoints.length - 1); }
  }
  // held up by somebody who only stands there: they step out of the way for a moment and go back to their place, looking as before
  function makeWay(a, all) {
    const w = a.waypoints, now = performance.now(); let b = null, m = .95; for (const o of all) { if (o === a || on(o) || now < (o.crowdAside || 0)) continue; const D = Math.hypot(o.curX - a.curX, o.curZ - a.curZ); if (D < m) { let p = [a.curX, a.curZ], L = 0, hit = false; for (const q of w) { const n = Math.max(1, Math.ceil(Math.hypot(q[0] - p[0], q[1] - p[1]) / .1)); for (let i = 1; i <= n && L < 1.6; i++) { L += Math.hypot(q[0] - p[0], q[1] - p[1]) / n; if (Math.hypot(p[0] + (q[0] - p[0]) * i / n - o.curX, p[1] + (q[1] - p[1]) * i / n - o.curZ) < .56) hit = true; } p = q; } if (hit) { m = D; b = o; } } }
    if (!b) return; const track = []; { let p = [a.curX, a.curZ], L = 0; for (const q of w) { const l = Math.hypot(q[0] - p[0], q[1] - p[1]), n = Math.max(1, Math.ceil(l / .15)); for (let i = 0; i <= n && L < 2.6; i++) { track.push([p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n]); L += l / n; } p = q; } }
    let to = null, low = 1e9; for (const r of [.3, .45, .6, .8, 1, 1.3]) for (let k = 0; k < 16; k++) { const x = b.curX + Math.sin(k * Math.PI / 8) * r, z = b.curZ + Math.cos(k * Math.PI / 8) * r, c = nav.clear(x, z); if (c < .24 || z > 1.7) continue; const t = Math.min(...track.map((q) => Math.hypot(q[0] - x, q[1] - z))), f = Math.min(9, ...all.filter((o) => o !== b && o !== a).map((o) => Math.hypot(o.curX - x, o.curZ - z))); if (t < .6 || f < .6 || line(b.curX, b.curZ, x, z) < .18) continue; if (r < low) { low = r; to = [x, z]; } }
    b.crowdAside = now + 3500; if (!to) return; const home = [b.curX, b.curZ], yaw = b.goalYaw * Math.PI / 180, face = [home[0] + Math.sin(yaw) * 2, home[1] + Math.cos(yaw) * 2], pose = b.pose; a.crowdWait = 0;
    const id = b.spec.id, mine = {}; b.crowdStep = mine; cast.walkTo(id, to[0], to[1], { speed: 1.6, facePos: face, poseOnArrive: pose, keepFacing: false, onArrive: () => { const back = () => { if (b.crowdStep !== mine || on(b) || !seen(b) || Math.hypot(b.curX - to[0], b.curZ - to[1]) > .1) return; if (on(a) && Math.hypot(a.curX - home[0], a.curZ - home[1]) < 1 || all.some((o) => o !== b && Math.hypot(o.curX - home[0], o.curZ - home[1]) < .6)) { if (performance.now() < b.crowdAside + 3000) setTimeout(back, 250); return; } cast.walkTo(id, home[0], home[1], { speed: 1.5, facePos: face, poseOnArrive: b.pose }); b.crowdStep = mine; }; setTimeout(back, 500); } }); b.crowdStep = mine;
  }
  const roomOf = (a) => R - Math.min(a.crowdWait > 3 ? .32 : .15, Math.max(0, (a.crowdWait || 0) - .5) * .3);   // stuck in a gap for one: squeeze past rather than tread on the spot
  function choose(a, others, dt) {
    const big = things().filter((e) => Math.abs(e.x - a.curX) < e.hx + 3 && Math.abs(e.z - a.curZ) < e.hz + 3), s = a.walkSpeed, w = a.waypoints, last = w.length === 1; let q = w[0], dx = q[0] - a.curX, dz = q[1] - a.curZ, d = Math.hypot(dx, dz); if (d < .02) return null;
    // pushed off the way and already level with the next corner: go on to the one after
    if (!last && a.crowdOff > 0 && (d < .3 || (q[0] - a.curX) * (w[1][0] - q[0]) + (q[1] - a.curZ) * (w[1][1] - q[1]) < 0) && line(a.curX, a.curZ, w[1][0], w[1][1]) > .16) { w.shift(); q = w[0]; dx = q[0] - a.curX; dz = q[1] - a.curZ; d = Math.hypot(dx, dz) || 1e-3; }
    const room = roomOf(a), hx = dx / d, hz = dz / d, T = last ? Math.min(AHEAD, d / s + .12) : AHEAD, near = others.filter((b) => b !== a && Math.hypot(b.curX - a.curX, b.curZ - a.curZ) < (s + 3) * AHEAD * .75 + R); if (!near.length) return null;
    let hits = 0; const here = nav.clear(a.curX, a.curZ), price = (vx, vz, pace, ang) => {
      hits = 0; let c = (1 - pace) * .9 + Math.abs(ang) * .55 + (ang < 0 ? .03 : 0); const o = a.crowdV; if (o) c += Math.hypot(vx - o[0], vz - o[1]) / s * .35;
      if (ang) for (const t of [.12, .3, .5]) { const k = nav.clear(a.curX + vx * t, a.curZ + vz * t), e = big.length ? clearance(a.curX + vx * t, a.curZ + vz * t, big) : 9, m = Math.min(k, e); if (m < .24 && m < here - .01) c += (.26 - m) * 14 / (t + .3) * .5; }
      for (const b of near) { const rx = b.curX - a.curX, rz = b.curZ - a.curZ, bv = b.crowdNow || [0, 0], go = on(b), ux = bv[0] - vx, uz = bv[1] - vz, uu = ux * ux + uz * uz, D = Math.hypot(rx, rz), t = uu > 1e-6 ? Math.min(T, Math.max(0, -(rx * ux + rz * uz) / uu)) : 0, m = Math.hypot(rx + ux * t, rz + uz * t);
        if (m < room) { hits++; const deep = (room - m) / R, soon = 1 / (.25 + t); c += deep * soon * (go && a.crowdRank > b.crowdRank ? 1.6 : 2.6); if (D < room && m < D - .01) c += (D - m) * 6; } }
      return c; };
    let best = null, low = 1e9; for (const p of PACE) for (const g of ANG) { if (!hits && best) break; const cs = Math.cos(g), sn = Math.sin(g), vx = (hx * cs - hz * sn) * s * p, vz = (hx * sn + hz * cs) * s * p, c = price(vx, vz, p, g); if (c < low - 1e-9) { low = c; best = [vx, vz, p, g]; } if (p < 1 || g) hits = 1; }   // free ahead: no need to look at the other directions
    const calm = best[3] === 0 && best[2] === 1; if (calm && (d < .35 || !(a.crowdOff > 0))) return null; const o = a.crowdV, k = Math.min(1, dt * 9); let vx = best[0], vz = best[1];
    if (o && d > .25 && Math.hypot(o[0], o[1]) > .3) { vx = o[0] + (vx - o[0]) * k; vz = o[1] + (vz - o[1]) * k; if (nav.clear(a.curX + vx * .12, a.curZ + vz * .12) < Math.min(.2, here - .01)) { vx = best[0]; vz = best[1]; } }   // turn like somebody running, not like a compass needle
    { const c = line(a.curX, a.curZ, a.curX + vx * .14, a.curZ + vz * .14); if (c < .15 && c < here - .01) { const f = Math.min(1, .5 / s); return line(a.curX, a.curZ, a.curX + hx * s * .14, a.curZ + hz * s * .14) > c ? [hx * s * f, hz * s * f, f, 0, calm] : [vx * .3, vz * .3, .3, best[3], calm]; } }   // rather slow down than brush a corner
    return [vx, vz, best[2], best[3], calm];
  }
  cast.update = (elapsed, dt) => {
    const h = Math.min(dt, .05), all = Object.values(cast.actors).filter(seen), go = all.filter(on), turned = []; all.forEach((a, i) => { a.crowdRank = i; });
    for (const a of go) {
      // somebody stands where this one wants to go: stop beside them
{ // no nearer to the goal for a while (going to and fro before somebody who will not move): stop here if it is near, else squeeze past
        let p = [a.curX, a.curZ], L = 0; for (const q of a.waypoints) { L += Math.hypot(q[0] - p[0], q[1] - p[1]); p = q; } if (a.crowdFor !== a.navGoal || L < a.crowdBest - .05) { a.crowdFor = a.navGoal; a.crowdBest = L; a.crowdStall = 0; } else a.crowdStall += h; if (a.crowdStall > 1.8) a.crowdWait = Math.max(a.crowdWait || 0, 4); if (L < 1.5) beside(a, all, h); }
      a.ignoreCollisions = true; const v = choose(a, all, h); a.crowdOff = v && !v[4] ? .45 : Math.max(0, (a.crowdOff || 0) - h);
      a.crowdWait = v && v[2] < .5 ? (a.crowdWait || 0) + h : Math.max(0, (a.crowdWait || 0) - h * .5);
      if (a.crowdWait > .35) makeWay(a, all);
      if (v) { const e = a.waypoints[0], L0 = Math.hypot(v[0], v[1]) || 1e-3, f = Math.min(1, Math.max(.5, Math.hypot(e[0] - a.curX, e[1] - a.curZ) * 7) / L0), L = L0 * f, tmp = [a.curX + v[0] / L0 * .8, a.curZ + v[1] / L0 * .8]; turned.push([a, a.walkSpeed, tmp, a.waypoints]); a.waypoints.unshift(tmp); a.walkSpeed = L; a.lastDist = Infinity; }
    }
    const from = all.map((a) => [a.curX, a.curZ]); step0(elapsed, dt); theoXe(all); grownUps(all, elapsed, h); giaDinhDeo(all, elapsed, h);
    for (const [a, s, tmp, w] of turned) { if (w[0] === tmp) w.shift(); if (a.waypoints === w) a.walkSpeed = s; a.stuckTime = 0; a.lastDist = Infinity; }
    // still too close: slide apart gently, never into a wall; whoever stands stays where they are
    for (let i = 0; i < all.length; i++) for (let j = i + 1; j < all.length; j++) { const a = all[i], b = all[j], ma = on(a), mb = on(b); if (!ma && !mb) continue; const dx = b.curX - a.curX, dz = b.curZ - a.curZ, D = Math.hypot(dx, dz), top = Math.min(.56, roomOf(a), roomOf(b)); if (D >= top) continue;
      const nx = D > .01 ? dx / D : 1, nz = D > .01 ? dz / D : 0, k = Math.min(top - D, 1.3 * h); for (const [c, sg, sh] of [[a, -1, mb ? .5 : 1], [b, 1, ma ? .5 : 1]]) { if (!on(c)) continue; const x = c.curX + nx * k * sg * sh, z = c.curZ + nz * k * sg * sh, m = nav.clear(x, z); if (m > .2 || m >= nav.clear(c.curX, c.curZ)) { c.curX = x; c.curZ = z; c.lastDist = Infinity; } } }
    all.forEach((a, i) => { const vx = (a.curX - from[i][0]) / (h || 1), vz = (a.curZ - from[i][1]) / (h || 1); a.crowdNow = on(a) ? [vx, vz] : [0, 0]; a.crowdV = on(a) ? [vx, vz] : null; });
  };
  return { settle };
}
