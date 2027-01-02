// Xe cộ của cả truyện: xe đua của Đậu, thuyền, giỏ khinh khí cầu, tàu… chở bạn đi. Lệnh (từ kịch bản):
//   ['call','ngoi','xedau',{ dau:'lai', com:'sau' }]            lên ngồi. Chỗ: tên ghế ở bảng GHE, hoặc [x,y,z, xoay] mét tính từ gốc xe (y = chỗ bàn chân)
//   ['call','xe','xedau',[[x,z] | [x,y,z], …], ms, { yaw, deu, lui }]   xe chạy êm qua các điểm, đầu xe quay theo đường, dốc thì chúi mũi; bánh (nút b1…b4) lăn theo
//   ['call','xuong','dau',[x,z],mặt]                            nhảy xuống đất
//   trong drive của slider, swipe, quay:  ['xe','xedau',[[x,y,z],…]]   ngón tay kéo tới đâu xe chạy tới đó
//   startActors: { dau: { x, z, yaw, xe: 'xedau' } }              sang khu mới bằng xe: xe chạy theo lối đi, bạn ngồi yên trên xe; khi nhảy trang thì xe đã đứng sẵn ở x, z
// Ai có lệnh `walk` thì tự xuống xe. Xe là prop thường nên put, turn, size vẫn dùng được.
export const GHE = { xedau: { lai: [0, .055, -.01], sau: [0, -.12, -.42] } };
const D = Math.PI / 180; let V, Q, E;
const init = () => { V ||= new pc.Vec3(); Q ||= new pc.Quat(); E ||= new pc.Quat(); };
export function theoXe(all) {      // gọi mỗi khung hình sau khi nhân vật đã cập nhật (crowd.js)
  for (const a of all) {
    const g = a.__xe; if (!g) continue; if (a.waypoints?.length || !g.ent.enabled) { thaXe(a); continue; } init();
    const m = g.ent.getWorldTransform(), r = g.ent.getRotation(); m.transformPoint(V.set(g.d[0], g.d[1], g.d[2]), V); Q.setFromEulerAngles(0, g.d[3] || 0, 0); E.mul2(r, Q);
    const f = E.transformVector(new pc.Vec3(0, 0, 1)); a.curX = V.x; a.curZ = V.z; a.curYaw = a.goalYaw = Math.atan2(f.x, f.z) / D; a.ignoreCollisions = true;
    const nhun = a.pose === 'cheer' ? Math.abs(Math.sin(performance.now() * .0052)) * .035 : 0; a.wrap.setPosition(V.x, V.y + nhun, V.z); a.curY = V.y; a.holder.setRotation(E); a.shadow.enabled = false;
  }
}
export function thaXe(a) { if (!a.__xe) return; a.__xe = null; a.shadow.enabled = true; a.ignoreCollisions = false; a.holder.setLocalEulerAngles(0, a.curYaw, 0); }
export function lenXe(ent, model, a, cho) { const d = Array.isArray(cho) ? cho : GHE[model]?.[cho] || GHE[model]?.lai || [0, .1, 0]; a.waypoints = []; a.onArrive = null; a.pose = 'idle'; a.__xe = { ent, d }; }
// đường cong êm qua các điểm, trả về hàm k (0..1) -> { p:[x,y,z], yaw, pitch, s: mét đã đi }
export function duongXe(world, pts, dau, o = {}) {
  const P = pts.map((p) => (p.length === 3 ? p : [p[0], world.heightFn(p[0], p[1]), p[1]])); if (dau && Math.hypot(P[0][0] - dau[0], P[0][2] - dau[2]) > .04) P.unshift(dau); if (P.length < 2) P.push(P[0].map((v, i) => v + (i === 2 ? .001 : 0)));
  const at = (i) => P[Math.max(0, Math.min(P.length - 1, i))], cr = (a, b, c, d, t) => .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t), L = [], n = 24; let s = 0;
  for (let i = 0; i < P.length - 1; i++) for (let j = i ? 1 : 0; j <= n; j++) { const t = j / n, p = [0, 1, 2].map((d) => cr(at(i - 1)[d], at(i)[d], at(i + 1)[d], at(i + 2)[d], t)), l = L.at(-1); if (l) s += Math.hypot(p[0] - l[0], p[1] - l[1], p[2] - l[2]); L.push([...p, s]); }
  return (k) => {
    const w = Math.max(0, Math.min(1, k)) * s; let i = 1; while (i < L.length - 1 && L[i][3] < w) i++; const a = L[i - 1], b = L[i], t = b[3] > a[3] ? (w - a[3]) / (b[3] - a[3]) : 0, u = L[Math.max(0, i - 4)], v = L[Math.min(L.length - 1, i + 3)], dx = v[0] - u[0], dy = v[1] - u[1], dz = v[2] - u[2], h = Math.hypot(dx, dz), sg = o.lui ? -1 : 1;
    return { p: [0, 1, 2].map((d) => a[d] + (b[d] - a[d]) * t), yaw: h > .004 ? Math.atan2(dx * sg, dz * sg) / D : null, pitch: -Math.atan2(dy * sg, Math.max(h, .001)) / D, s: w * sg, dai: s };
  };
}
const gan = (a, b) => ((b - a) % 360 + 540) % 360 - 180;
export function datXe(ent, q, yaw0, vao, o = {}) {      // vao: 0..1 phần đã quay từ hướng lúc đầu sang hướng của đường
  const y = q.yaw === null ? yaw0 : yaw0 + gan(yaw0, q.yaw) * vao; ent.setPosition(...q.p); ent.setEulerAngles(0, y, 0); Q.setFromEulerAngles(o.bang ? 0 : q.pitch, 0, 0); ent.setRotation(E.mul2(ent.getRotation(), Q)); banh(ent, q.s, o.r); return y;
}
function banh(ent, s, r = .115) { for (const n of ['b1', 'b2', 'b3', 'b4']) { const w = ent.findByName(n); if (!w) continue; w.__r0 ||= w.getLocalRotation().clone(); w.setLocalRotation(new pc.Quat().mul2(w.__r0, new pc.Quat().setFromEulerAngles(s / r / D % 360, 0, 0))); } }
export const yawCua = (ent) => { const f = ent.forward; return Math.atan2(-f.x, -f.z) / D; };
export function chayXe(ctx, key, pts, ms = 2000, o = {}) {
  const { world, now } = ctx, e = world.P.node(key); if (!e) { console.error('XE?', key); return; } init(); if (e.parent !== world.root) { const q = e.getPosition().clone(), r = e.getRotation().clone(); e.reparent(world.root); e.setPosition(q); e.setRotation(r); } e.enabled = true; e.__touched = true;
  const p = e.getPosition(), d = duongXe(world, pts, now ? null : [p.x, p.y, p.z], o), y0 = yawCua(e), me = e.__anim = {}, cuoi = () => { const q = d(1); datXe(e, q, y0, 1, o); if (o.yaw !== undefined) { e.setEulerAngles(0, o.yaw, 0); } };
  if (now || !ms) { cuoi(); return; } me.den = cuoi; let yc = y0;
  world.tween(ms, (k) => { if (e.__anim !== me) return; const f = o.deu ? k : k * k * (3 - 2 * k), q = d(f), v = Math.min(1, f * q.dai / .5); let yaw = datXe(e, q, y0, v, o); if (o.yaw !== undefined && k > .8) { const u = (k - .8) / .2; yaw = yaw + gan(yaw, o.yaw) * u * u * (3 - 2 * u); e.setEulerAngles(0, yaw, 0); } yc = yaw; if (k >= 1) { me.den = null; o.then?.(); } });
}
