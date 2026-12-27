// Grown-ups (Ba, Mẹ) have long arms, and the kit's poses are made for the short arms of the little friends. Right after the kit's own step:
//   cheer, gasp   hands go up and out in a wide V, never before the eyes          clap   hands really meet
//   something held in both hands (socket FRONT)   it sits between the two hands and each hand lies on its side
const HAND = [.0335, -.0950, .0660], LON = { ba: [HAND, .056], me: [HAND, .056], covi: [[.0135, -.0950, .0660], .066] }, AWAY = new Set(['reachTouch', 'pointAt', 'bendPull']);      // where the hand is, seen from the shoulder, and how deep the body is
const q = new pc.Quat(), o = new pc.Quat(), pq = new pc.Quat(), Y = new pc.Quat(), r = new pc.Vec3(), d = new pc.Vec3(), c = new pc.Vec3(), up = new pc.Vec3(), rt = new pc.Vec3(), fw = new pc.Vec3(), m = new pc.Vec3();
const turn = (b, x, y, z) => { if (!b) return; q.setFromEulerAngles(x, y, z); o.mul2(q, b.bq); b.e.setLocalRotation(o); };
// size of a thing as it is held: middle (from its own origin) and half sizes, in the holder's axes
function sizeOf(h) {
  if (h.lon) return h.lon; const e = h.ent, was = e.getRotation().clone(), p = e.getPosition(), box = new pc.BoundingBox(); let n = 0; q.setFromEulerAngles(h.euler[0], h.euler[1], h.euler[2]); e.setRotation(q);
  for (const c0 of e.findComponents('render')) for (const mi of c0.meshInstances || []) { if (n++) box.add(mi.aabb); else box.copy(mi.aabb); }
  h.lon = n ? { m: box.center.clone().sub(p), h: box.halfExtents.clone(), k: 0 } : { none: true }; e.setRotation(was); return h.lon;
}
// swing an arm (it has no elbow) so that the hand points at a place in the world
function aim(b, s, at, H) {
  pq.copy(b.e.parent.getRotation()).invert(); d.sub2(at, b.e.getPosition()).normalize(); pq.transformVector(d, d); r.set(s * H[0], H[1], H[2]).normalize(); b.bq.transformVector(r, r);
  c.cross(r, d); q.set(c.x, c.y, c.z, 1 + r.dot(d)).normalize(); o.mul2(q, b.bq); b.e.setLocalRotation(o);
}
function carry(a, dt) {
  const h = a.heldProp, A = a.bones.armA, B = a.bones.armB, z = sizeOf(h); if (z.none || !A || !B) return false;
  Y.copy(a.holder.getRotation()); Y.transformVector(pc.Vec3.RIGHT, rt); Y.transformVector(pc.Vec3.BACK, fw); up.set(0, 1, 0);      // BACK is +z: the way a figure looks
  const pa = A.e.getPosition().clone(), pb = B.e.getPosition().clone(), half = pa.distance(pb) / 2, sc = A.e.getWorldTransform().getScale().x, [H, deep] = LON[a.spec.id], L = Math.hypot(...H) * sc, gx = Math.min(z.h.x * .92, half * 1.3), dx = half - gx, need = deep * sc + z.h.z;
  let dy = L * .52, dz = Math.sqrt(Math.max(0, L * L - dx * dx - dy * dy)); if (dz < need) { dy = Math.sqrt(Math.max(0, L * L - dx * dx - need * need)); dz = Math.max(need, Math.sqrt(Math.max(0, L * L - dx * dx - dy * dy))); }
  m.add2(pa, pb).mulScalar(.5); m.y -= dy; m.x += fw.x * dz; m.z += fw.z * dz;
  const top = (pa.y + pb.y) / 2 + .012 * sc - z.h.y, mid = Math.min(m.y + z.h.y * .35, top); m.y = Math.min(m.y, mid + z.h.y * .3);      // never higher than the chin
  z.k = Math.min(1, z.k + dt * 3.2); const k = z.k * z.k * (3 - 2 * z.k), g = m.clone(), side = (s) => new pc.Vec3(g.x + rt.x * s * gx, g.y, g.z + rt.z * s * gx);
  aim(A, 1, side(1), H); aim(B, -1, side(-1), H);
  Y.transformVector(z.m, d); m.y = mid; m.sub(d); c.copy(h.ent.getPosition()); h.ent.setPosition(c.x + (m.x - c.x) * k, c.y + (m.y - c.y) * k, c.z + (m.z - c.z) * k); q.setFromEulerAngles(h.euler[0], h.euler[1], h.euler[2]); o.mul2(h.socket.getRotation(), q); h.ent.setRotation(o); return true;
}
export function grownUps(all, elapsed, dt) {
  const now = performance.now() * .001;
  for (const a of all) {
    if (!LON[a.spec.id]) continue; const glad = !a._isMoving && (now < a.waveUntil || a.pose === 'cheer'), h = a.heldProp;
    if (h) { if (h.ent && h.socket === a.sockets.FRONT && !AWAY.has(a.pose)) carry(a, dt); continue; }
    if (a._isMoving) continue;
    if (glad) { const w = Math.sin(elapsed * 10.5 + a.phase); turn(a.bones.armA, -14, 0, 118 + w * 9); turn(a.bones.armB, -14, 0, -118 + w * 9); }
    else if (a.pose === 'clap') { const y = 42 - Math.abs(Math.sin(elapsed * 9)) * 24; turn(a.bones.armA, -72, -y, 0); turn(a.bones.armB, -72, y, 0); }
    else if (a.pose === 'gasp') { turn(a.bones.armA, -34, 0, 88); turn(a.bones.armB, -34, 0, -88); }
  }
}
