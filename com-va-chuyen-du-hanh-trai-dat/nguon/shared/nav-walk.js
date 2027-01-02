// Puts the way-finder (nav.js) under cast.walkTo, for every chapter: walks, runs, exits and scene journeys all go round walls, tables, trees
// and the big things that stand on the floor just now, in one unbroken run. obstacles() = the chapter's solid things, soft = boxes only the way-finder knows, props() = the chapter's movable things
import { createNav } from './nav.js?v=2';
import { installCrowd } from './crowd.js?v=2';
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
export function installNavWalk({ cast, obstacles, soft = [], props, floors = [], x0, x1 }) {
  let solid = null; const nav = createNav(() => { const o = obstacles() || []; if (!solid || solid.n !== o.length) { solid = [...o, ...soft]; solid.n = o.length; } return solid; }), walk0 = cast.walkTo;
  setTimeout(() => nav.warm(x0, x1), 1500);
  const bulky = () => {
    const out = [], held = new Set(Object.values(cast.actors).map((a) => a.heldProp?.ent)), folk = new Set(Object.values(cast.actors).map((a) => a.wrap)), worn = (e) => { for (let q = e.parent; q; q = q.parent) if (folk.has(q)) return true; return false; };   // goggles on somebody's nose are not in the way
    for (const e of Object.values(props())) { if (!e?.enabled || e.__thoang || held.has(e) || worn(e)) continue;
      for (const r of e.findComponents('render')) { if (!r.enabled || !r.entity.enabled) continue; for (const mi of r.meshInstances) { const c = mi.aabb.center, h = mi.aabb.halfExtents; if (c.y - h.y > .7 || c.y + h.y < .32 || h.x > 3 || h.x * h.z < .003 || floors.some((d) => d[4] > .5 && c.x > d[0] && c.x < d[1] && c.z > d[2] && c.z < d[3] && c.y + h.y < d[4] + .3)) continue; /* a pool the friends run over on purpose (chapter 18) */ if (c.y + h.y > 1 && h.x * h.z > .06) { const f = footprint(mi); if (f) out.push({ id: e.__key || e.name, ...f }); } else out.push({ id: e.__key || e.name, kind: 'obb', x: c.x, z: c.z, hx: h.x * .92, hz: h.z * .92 }); } } }
    return out;
  };
  const around = (from, x) => { const lo = Math.min(from[0], x) - 2.6, hi = Math.max(from[0], x) + 2.6; return bulky().filter((b) => b.x + b.hx > lo && b.x - b.hx < hi); };
  const goalOn = (a) => { const g = a.navGoal, e = a.waypoints?.at(-1); return g && e && e[0] === g.x && e[1] === g.z ? g : null; };
  const reroute = (a, g, extra, folk) => { const from = [a.curX, a.curZ], w = nav.worst(from, a.waypoints, extra), pts = nav.route(from, [g.x, g.z], extra, folk), v = nav.worst(from, pts, extra); if (v > w + .04) a.waypoints = pts.map((q) => [...q]); return w; };
  const walkers = () => Object.values(cast.actors).filter((a) => a.wrap.enabled && !a.spec.hover && a.waypoints?.length && goalOn(a));
  let big = []; const crowd = installCrowd({ cast, nav, obstacles: () => obstacles() || [], things: () => big });   // friends keep out of each other's way (crowd.js)
  // five times a second: has something slid or been put into the way (a press drawing out its bed), or has somebody been pushed off their way?
  setInterval(() => {
    const on = walkers(); big = on.length ? bulky() : [];
    for (const a of on) { const g = goalOn(a), from = [a.curX, a.curZ], extra = around(from, g.x), w = nav.worst(from, a.waypoints, extra); if (w <= Math.min(a.crowdOff > 0 ? .16 : .04, g.worst - .05)) { const v = reroute(a, g, extra); if (!(a.crowdOff > 0)) g.worst = Math.min(g.worst, v); } }
  }, 200);
  cast.walkTo = (id, x, z, o = {}) => {
    const a = cast.actors[id]; if (!a) return; if (a.spec.hover) { walk0(id, x, z, o); return; } a.crowdStep = null; a.crowdWait = 0;
    [x, z] = crowd.settle(a, x, z); walk0(id, x, z, { ...o, ignoreCollisions: true }); const from = [a.curX, a.curZ], extra = around(from, x);
    const folk = Object.values(cast.actors).filter((f) => f !== a && f.wrap.enabled && f.visible !== false && !f.spec.hover && !f.waypoints?.length).map((f) => [f.curX, f.curZ]);
    const pts = nav.route(from, [x, z], extra, folk), tight = nav.worst(from, pts) < .29; a.waypoints = pts.map((p) => [...p]); a.ignoreCollisions = Boolean(o.ignoreCollisions || tight); a.navLen = nav.length(from, pts); a.navGoal = { x, z, worst: nav.worst(from, pts, extra) };
    const done = a.onArrive; a.onArrive = (w) => { a.ignoreCollisions = false; done?.(w); };
  };
  // the free spot nearest to a lane of the path, for the end of a long run
  const openLane = (x, z) => { let best = z, top = -9; for (let k = 0; k < 9; k++) { const t = z + (k % 2 ? -1 : 1) * Math.ceil(k / 2) * 0.13; if (t < -0.1 || t > 1.25) continue; const c = nav.worst([x, t], [[x, t]]); if (c > 0.31) return t; if (c > top) { top = c; best = t; } } return best; };
  return { nav, bulky, openLane, soft };
}
