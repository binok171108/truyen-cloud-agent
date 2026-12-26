// Puts the way-finder (nav.js) under cast.walkTo, for every chapter: walks, runs, exits and scene journeys all go round walls, tables, trees
// and the big things that stand on the floor just now, in one unbroken run. obstacles() = the chapter's solid things, soft = boxes only the way-finder knows, props() = the chapter's movable things
import { createNav } from './nav.js';
// What of a tall wide thing (a parasol, a tree in a pot, a balloon on a string) stands in the way of a child: the part between knee and chest, not the crown above. Worked out once for each place it stands at
const LOW = .3, HIGH = .85, foot = new WeakMap();
function footprint(mi) {
  const M = mi.node.getWorldTransform(), key = Array.from(M.data, (v) => v.toFixed(2)).join(), old = foot.get(mi); if (old?.key === key) return old.box;
  const P = [], I = [], m = mi.mesh; m.getPositions(P); m.getIndices(I); const W = P.length / m.vertexBuffer.numVertices; const c = m.aabb.center, h = m.aabb.halfExtents, lo = [9e9, 9e9, 9e9], hi = [-9e9, -9e9, -9e9]; for (let i = 0; i < P.length; i++) { const a = i % W; if (a > 2) continue; if (P[i] < lo[a]) lo[a] = P[i]; if (P[i] > hi[a]) hi[a] = P[i]; }
  const C = [c.x, c.y, c.z], H = [h.x, h.y, h.z], v = new pc.Vec3(), Q = []; for (let i = 0; i < P.length; i += W) { const q = [0, 1, 2].map((a) => C[a] + (hi[a] > lo[a] ? ((P[i + a] - lo[a]) / (hi[a] - lo[a]) * 2 - 1) * H[a] : 0)); M.transformPoint(v.set(q[0], q[1], q[2]), v); Q.push([v.x, v.y, v.z]); }   // stored positions are packed: stretch them back over the true box
  let x0 = 9e9, x1 = -9e9, z0 = 9e9, z1 = -9e9; const n = I.length || Q.length, at = (i) => Q[I.length ? I[i] : i];
  for (let i = 0; i < n; i += 3) for (let e = 0; e < 3; e++) { const a = at(i + e), b = at(i + (e + 1) % 3); if (!a || !b || Math.max(a[1], b[1]) < LOW || Math.min(a[1], b[1]) > HIGH) continue; const d = b[1] - a[1]; for (const k of Math.abs(d) < 1e-4 ? [0, 1] : [(LOW - a[1]) / d, (HIGH - a[1]) / d]) { const t = Math.min(1, Math.max(0, k)), x = a[0] + (b[0] - a[0]) * t, z = a[2] + (b[2] - a[2]) * t; if (x < x0) x0 = x; if (x > x1) x1 = x; if (z < z0) z0 = z; if (z > z1) z1 = z; } }
  const box = x1 < x0 ? null : { kind: 'obb', x: (x0 + x1) / 2, z: (z0 + z1) / 2, hx: (x1 - x0) / 2, hz: (z1 - z0) / 2 }; foot.set(mi, { key, box }); return box;
}
export function installNavWalk({ cast, obstacles, soft = [], props, x0, x1 }) {
  let solid = null; const nav = createNav(() => { const o = obstacles() || []; if (!solid || solid.n !== o.length) { solid = [...o, ...soft]; solid.n = o.length; } return solid; }), walk0 = cast.walkTo;
  setTimeout(() => nav.warm(x0, x1), 1500);
  const bulky = () => {
    const out = [], held = new Set(Object.values(cast.actors).map((a) => a.heldProp?.ent)); for (const e of Object.values(props())) { if (!e?.enabled || held.has(e)) continue;
      for (const r of e.findComponents('render')) { if (!r.enabled || !r.entity.enabled) continue; for (const mi of r.meshInstances) { const c = mi.aabb.center, h = mi.aabb.halfExtents; if (c.y - h.y > .7 || c.y + h.y < .32 || h.x > 3 || h.x * h.z < .003) continue; if (c.y + h.y > 1 && h.x * h.z > .06) { const f = footprint(mi); if (f) out.push({ id: e.__key || e.name, ...f }); } else out.push({ id: e.__key || e.name, kind: 'obb', x: c.x, z: c.z, hx: h.x * .92, hz: h.z * .92 }); } } }
    return out;
  };
  const around = (from, x) => { const lo = Math.min(from[0], x) - 2.6, hi = Math.max(from[0], x) + 2.6; return bulky().filter((b) => b.x + b.hx > lo && b.x - b.hx < hi); };
  const goalOn = (a) => { const g = a.navGoal, e = a.waypoints?.at(-1); return g && e && e[0] === g.x && e[1] === g.z ? g : null; };
  const ahead = (a, d) => { let p = [a.curX, a.curZ]; for (const q of a.waypoints) { const L = Math.hypot(q[0] - p[0], q[1] - p[1]); if (L >= d) return [p[0] + (q[0] - p[0]) * d / L, p[1] + (q[1] - p[1]) * d / L]; d -= L; p = q; } return p; };
  const reroute = (a, g, extra, folk) => { const from = [a.curX, a.curZ], w = nav.worst(from, a.waypoints, extra), pts = nav.route(from, [g.x, g.z], extra, folk), v = nav.worst(from, pts, extra); if (v > w + .04) a.waypoints = pts.map((q) => [...q]); return w; };
  const walkers = () => Object.values(cast.actors).filter((a) => a.wrap.enabled && !a.spec.hover && a.waypoints?.length && goalOn(a));
  // about to run into each other: the one behind, or else the first by name, steps aside; both keep running. first = a sets off only now, so it is a who goes round
  function giveWay(a, g, extra, on, first) {
    const now = performance.now(), from = [a.curX, a.curZ]; for (const b of on) {
      if (b === a || !first && now < (b.navYield || 0) && a.spec.id > b.spec.id) continue; let hit = 0; if (Math.hypot(b.curX - a.curX, b.curZ - a.curZ) < .3) continue;
      for (let t = .15; t < 1 && !hit; t += .15) { const p = ahead(a, a.walkSpeed * t), q = ahead(b, b.walkSpeed * t); if (Math.hypot(p[0] - q[0], p[1] - q[1]) < .38) hit = t; } if (!hit) continue;
      const u = ahead(a, .3), v = ahead(b, .3), same = (u[0] - a.curX) * (v[0] - b.curX) + (u[1] - a.curZ) * (v[1] - b.curZ) > .04, behind = (b.curX - a.curX) * (u[0] - a.curX) + (b.curZ - a.curZ) * (u[1] - a.curZ) > 0; if (!first && (same ? !behind : a.spec.id > b.spec.id)) continue;
      const L = b.walkSpeed * hit + .5, wall = []; for (let d = 0; d <= L; d += .22) { const q = ahead(b, d); if (Math.hypot(q[0] - g.x, q[1] - g.z) > .4) wall.push({ kind: 'circle', x: q[0], z: q[1], r: .16 }); }
      reroute(a, g, [...extra, ...wall]); a.navYield = now + 700; break;
    }
  }
  // people already on their way look a second ahead, five times a second
  setInterval(() => {
    const on = walkers(), now = performance.now();
    for (const a of on) {
      const g = goalOn(a), from = [a.curX, a.curZ], extra = around(from, g.x), w = nav.worst(from, a.waypoints, extra);
      if (w <= Math.min(.04, g.worst - .05)) g.worst = Math.min(g.worst, reroute(a, g, extra));   // something slid or was put into the way (a press drawing out its bed)
      if (a.stuckTime > .25) a.ignoreCollisions = true;                                            // two in a gap for one: rather brush past than tread on the spot
      // too close to somebody running the same way: the one behind takes shorter steps until there is room
      const u0 = ahead(a, .2), slow = on.some((b) => { if (b === a) return false; const dx = b.curX - a.curX, dz = b.curZ - a.curZ; if (Math.hypot(dx, dz) > .44) return false; const v0 = ahead(b, .2), f = dx * (u0[0] - a.curX) + dz * (u0[1] - a.curZ), r = dx * (v0[0] - b.curX) + dz * (v0[1] - b.curZ); return f > 0 && (r > 0 || a.spec.id < b.spec.id) || f <= 0 && r <= 0 && a.spec.id < b.spec.id && f > r; });
      if (slow && !a.navSlow) { a.navSlow = a.walkSpeed; a.walkSpeed *= .5; } else if (!slow && a.navSlow) { if (Math.abs(a.walkSpeed - a.navSlow * .5) < .01) a.walkSpeed = a.navSlow; a.navSlow = 0; }
      if (now < (a.navYield || 0)) continue;
      giveWay(a, g, extra, on, false);
    }
  }, 200);
  cast.walkTo = (id, x, z, o = {}) => {
    const a = cast.actors[id]; if (!a) return; if (a.spec.hover) { walk0(id, x, z, o); return; }
    walk0(id, x, z, { ...o, ignoreCollisions: true }); const from = [a.curX, a.curZ], extra = around(from, x);
    const folk = Object.values(cast.actors).filter((f) => f !== a && f.wrap.enabled && f.visible !== false && !f.spec.hover && !f.waypoints?.length).map((f) => [f.curX, f.curZ]);
    const pts = nav.route(from, [x, z], extra, folk), tight = nav.worst(from, pts) < .29; a.waypoints = pts.map((p) => [...p]); a.ignoreCollisions = Boolean(o.ignoreCollisions || tight); a.navLen = nav.length(from, pts); a.navGoal = { x, z, worst: nav.worst(from, pts, extra) }; a.navSlow = 0; giveWay(a, a.navGoal, extra, walkers(), true);
    const done = a.onArrive; a.onArrive = (w) => { a.ignoreCollisions = false; done?.(w); };
  };
  // the free spot nearest to a lane of the path, for the end of a long run
  const openLane = (x, z) => { let best = z, top = -9; for (let k = 0; k < 9; k++) { const t = z + (k % 2 ? -1 : 1) * Math.ceil(k / 2) * 0.13; if (t < -0.1 || t > 1.25) continue; const c = nav.worst([x, t], [[x, t]]); if (c > 0.31) return t; if (c > top) { top = c; best = t; } } return best; };
  return { nav, bulky, openLane, soft };
}
