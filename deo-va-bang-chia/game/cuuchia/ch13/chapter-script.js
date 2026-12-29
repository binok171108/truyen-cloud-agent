// Chương 13 · Tàu Tích Tắc Ngược Thời Gian.  a: sân ga trên đỉnh tháp (x 0, hiện tại) · b: Ga Thời Gian trên mây (x +12, quá khứ) · c: khu vườn tương lai (x -12)
// Con tàu là nhân vật thật: mũi tàu về bên trái, lùi sang phải là về quá khứ, lao sang trái là tới tương lai. Cả nhà đứng trên sàn tàu đi theo tàu, bé lại rồi lớn lên từng nấc.
import { TAY_NGHE as T } from '../shared/tay-nghe.js?v=1';
let tieng = () => {}; if (typeof document !== 'undefined') import('../shared/tro-moi.js?v=1').then((m) => { tieng = m.tieng; }).catch(() => {});
const A = 0, B = 12, C = -12, V = 'deoem', D2R = Math.PI / 180, AT = A - 0.2, MT = 6.45, BT = B - 0.4, CT = C, ZT = -1.15, SAN = 0.30;
const khung = (x, y, z, dist, pitch = 5, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 41, up: up ?? 0.06 });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const muot = (t) => t * t * (3 - 2 * t), kep = (t, a = 0, b = 1) => Math.max(a, Math.min(b, t)), tron = (a, b, k) => a + (b - a) * k, nay = (t) => (t >= 1 ? 1 : 1 - Math.exp(-6 * t) * Math.cos(11 * t));
const RUNG_TIM = (i) => 0.80 + 0.105 * i, FX = -0.55, FY = 1.10, VX = -0.10, VY = 1.52, VD = 0.215, TX = 1.80, ZB = -0.44;      // số đo của bảng cần, khớp với src/props.py
// tuổi: 0 là bé nhất, 10 là như cũ (4 nấc xanh rồi 6 nấc vàng)
const BE = { com: 0.52, deo: 0.62, bedeo: 0.56, deoem: 0.50 }, NHA = Object.keys(BE), co_ = (id, n) => tron(BE[id], 1, n / 10);
// chỗ đứng trên sàn tàu [dọc, ngang]
const CHO = { deoem: [-0.50, 0.14], com: [0.14, 0.02], bedeo: [0.79, 0.14], deo: [1.43, 0.06] }, GIA = { deoem: [-0.30, 0.16], com: [0.34, 0.10], bedeo: [0.98, 0.12], deo: [1.59, 0.04] };
const cho = (X, L, yaw = {}) => Object.fromEntries(Object.entries(L).map(([id, [x, z]]) => [id, { x: X + x, z: ZT + z, yaw: yaw[id] ?? 0 }]));
let q1_ = null; const qe = (x, y, z) => (q1_ ||= new pc.Quat()).setFromEulerAngles(x, y, z);

function bay(ctx) {
  const { world, cast } = ctx, st = world.__tau ||= { t: 0, x: AT, k: {}, r: {}, den: { x: 0, v: 0, t: 0 }, can: { do: 0, xanh: 0, vang: 0, tim: 0 }, ve: { do: 0, xanh: 0, vang: 0, tim: 0 }, rs: {}, rau: 0, ngu: {}, ngoi: {}, mat: {}, cuc: { tay: 1, chan: 1, mong: 0 }, cucTo: { tay: 1, chan: 1, mong: 0 }, lanA: 0, lanK: 0, mien: { co: 1, y: 0, lech: 0 }, mienTo: { co: 1, y: 0, lech: 0 }, gia: 0, giaTo: 0, bo: 0, kim: 0, kimA: 0, quay: 0, rung: 0, troi: 0, tr: [] };
  if (st.chay) return st; st.chay = true; const app = pc.Application.getApplication();
  for (const m of ['deo', 'deoem', 'bedeo']) app.assets.loadFromUrl(`../shared/models/cast/v2/mat-deo/${m}-cham-mat.webp?v=1`, 'texture', (err, t) => { if (!err && t) { st.mat[m] = t.resource; t.resource.addressU = t.resource.addressV = pc.ADDRESS_CLAMP_TO_EDGE; } });
  let dt_ = 0; app.on('update', (dt) => { dt_ += Math.min(0.1, dt); if (st.di || Object.keys(st.r).length) datCho(ctx, st); });
  app.on('prerender', () => { const dt = dt_; dt_ = 0; st.t += dt; ve(ctx, st, dt); });
  return st;
}
const thoi = () => performance.now();
function noiTau(st) {      // con tàu đang ở đâu
  const d = st.di; if (!d) return st.x; const u = kep((thoi() - d.t0) / d.ms), a = 0.22, V_ = 1 / (1 - a), f = u < a ? V_ * u * u / (2 * a) : u > 1 - a ? 1 - V_ * (1 - u) ** 2 / (2 * a) : V_ * (u - a / 2);
  st.x = d.x0 + (d.x1 - d.x0) * f; if (u >= 1) { st.x = d.x1; st.di = null; } return st.x;
}
function datCho(ctx, st) {      // ai ở trên tàu thì đi theo tàu
  const X = noiTau(st);
  for (const [id, r] of Object.entries(st.r)) {
    const a = ctx.cast.actors[id]; if (!a) continue; const u = r.ms ? kep((thoi() - r.t0) / r.ms) : 1, D = r.off ? [r.x, ctx.world.heightFn(r.x, r.z), r.z] : [X + r.x, SAN, ZT + r.z], O = r.p0 ? (r.p0r ? [X + r.p0r[0], SAN, ZT + r.p0r[1]] : r.p0) : D, f = r.cao > 0.12 ? u : muot(u);
    const x = tron(O[0], D[0], f), z = tron(O[2], D[2], f), y = tron(O[1], D[1], f) + Math.sin(Math.PI * u) * (r.cao || 0); if (!a.__san13) { a.__san13 = a.heightFn; }
    if (st.di || u < 1) a.__put = true; a.waypoints = []; a.onArrive = null; a.ignoreCollisions = true; a.crowdAside = thoi() + 4000; a.curX = x; a.curZ = z; a.__y13 = y; a.heightFn = () => a.__y13; a.curY = y;
    if (u >= 1 && r.off) { delete st.r[id]; a.heightFn = a.__san13; a.__san13 = null; for (const c of r.xong || []) ctx.run(c); }
  }
}
const goc = (n) => (n.__g0 ||= { p: n.getLocalPosition().clone(), s: n.getLocalScale().clone(), r: n.getLocalRotation().clone() });
const xoay = (b, x, y, z) => b && b.e.setLocalRotation(qe(x, y, z).clone().mul(b.bq));
const RAU = ['d1', 'd2', 'd3', 'k1', 'k2', 'k3', 'k4', 'k5', 'k6', 'k7', 'k8'];
function ve(ctx, st, dt) {
  const { world, cast } = ctx, t = st.t, X = noiTau(st), tau = world.props.tau; if (st.di || Object.keys(st.r).length) datCho(ctx, st);
  const lac = st.rung ? [Math.sin(t * 31) * 0.007 * st.rung, Math.abs(Math.sin(t * 23)) * 0.013 * st.rung] : [0, 0];
  if (tau?.__wrap) {
    if (!st.n) { const n = {}; for (const k of ['do', 'xanh', 'vang', 'tim', 'kimdai', 'kimngan', 'banh1', 'banh2', 'banh3', 'banh4', 'banh5', ...[1, 2, 3, 4, 5, 6, 7].map((i) => `x${i}`), ...[1, 2, 3, 4, 5, 6, 7, 8].map((i) => `v${i}`), ...[1, 2, 3, 4, 5, 6, 7, 8, 9].map((i) => `t${i}`)]) { n[k] = tau.findByName(k); if (!n[k]) return; goc(n[k]); } st.n = n; }
    const n = st.n; tau.enabled = true; tau.__touched = true; tau.setPosition(X + lac[0], lac[1], ZT); const dx = X - (st.xc ?? X); st.xc = X; st.quay -= dx / 0.155 / D2R + (st.banh || 0) * dt; st.kimA += (st.kim + Math.sign(st.di ? st.di.x0 - st.di.x1 : 0) * 900) * dt;
    for (let i = 1; i <= 5; i++) n[`banh${i}`].setLocalRotation(qe(0, 0, st.quay).clone().mul(goc(n[`banh${i}`]).r)); n.kimdai.setLocalRotation(qe(0, 0, -st.kimA).clone().mul(goc(n.kimdai).r)); n.kimngan.setLocalRotation(qe(0, 0, -st.kimA / 6).clone().mul(goc(n.kimngan).r));
    for (const k of ['do', 'xanh', 'vang', 'tim']) st.ve[k] += (st.can[k] - st.ve[k]) * Math.min(1, dt * (k === 'vang' ? 9 : 14));
    n.do.setLocalRotation(qe(0, 0, st.ve.do).clone().mul(goc(n.do).r)); n.xanh.setLocalRotation(qe(0, 0, -20 * Math.min(8, st.ve.xanh)).clone().mul(goc(n.xanh).r)); const g = goc(n.vang).p; n.vang.setLocalPosition(g.x + VD * st.ve.vang * (st.kv ||= n.vang.parent.getScale().x ? 1 / (n.vang.parent.getScale().x / tau.getScale().x) : 1), g.y, g.z); n.tim.setLocalRotation(qe(0, 0, st.ve.tim).clone().mul(goc(n.tim).r));
    for (const [k, m] of [['x', 7], ['v', 8], ['t', 9]]) for (let i = 1; i <= m; i++) { const e = n[k + i], on = i <= st.den[k]; if (on && !e.enabled) e.__no = t; e.enabled = on; if (on) { const u = kep((t - (e.__no || 0)) / 0.5), s = 1 + 0.9 * Math.sin(Math.PI * Math.min(1, u * 1.4)) * (1 - u), o = goc(e).s; e.setLocalScale(o.x * s, o.y * s, o.z * s); } }
  }
  // râu quấn quanh tàu
  const rq = world.props.rauquan; if (rq?.__wrap) {
    if (!st.nr) { const n = RAU.map((k) => rq.findByName(k)); if (n.every(Boolean)) { n.forEach(goc); st.nr = n; } }
    if (st.nr) { let co = 0; const lan = Math.max(1, Math.min(60, Math.round(dt / 0.034))); for (let q = 0; q < lan; q++) st.nr.forEach((e, i) => { const den = i < st.rau ? 1 : 0, v0 = e.__v || 0, sp = 3; let v = v0 + Math.sign(den - v0) * dt / lan * sp; v = kep(v); if (st.rauNhanh) v = den; else if (den && i && (st.nr[i - 1].__v || 0) < 0.55) v = v0; e.__v = v; e.enabled = v > 0.02; if (v > 0.02 && q === lan - 1) co++; const o = goc(e).s, s = Math.max(0.02, muot(v)); e.setLocalScale(o.x * s, o.y * s, o.z * s); }); st.rauNhanh = 0; rq.enabled = co > 0; rq.__touched = true; rq.setPosition(X + lac[0], lac[1] + (st.rauRun ? Math.abs(Math.sin(t * 26)) * 0.012 : 0), ZT); }
  }
  // cỡ người
  for (const id of NHA) {
    const a = cast.actors[id], b = a?.bones; if (!b?.root || !a.wrap.enabled) continue; const k = st.k[id] ||= { a: 1, b: 1, y0: 1, y1: 1, t0: -1e9, ms: 1 }, u = kep((thoi() - k.t0) / k.ms), v = tron(k.a, k.b, u >= 1 ? 1 : nay(u)), dai = tron(k.y0, k.y1, u >= 1 ? 1 : nay(u)); a.__co13 = v; a.wrap.setLocalScale(v / Math.sqrt(dai), v * dai, v / Math.sqrt(dai));
    let ha = 0; const p = a.wrap.getLocalPosition(), len = b.legA ? b.legA.bp[1] * a.normScale : 0.1;
    if (st.ngoi[id]) { const l = 6 * Math.sin(t * 3 + a.phase); if (st.ngoi[id] === 'khoanh') { xoay(b.legA, -88, 0, -38); xoay(b.legB, -88, 0, 38); xoay(b.armA, -58, 0, -46); xoay(b.armB, -64, 0, 46); } else { xoay(b.legA, -78 + l, 0, 12); xoay(b.legB, -78 - l, 0, -12); } ha = len * 0.72 * v; }
    if (st.ngu[id]) { const m = a.__mat, k_ = st.mat[id]; if (m && k_ && m.diffuseMap !== k_) { m.diffuseMap = k_; m.opacityMap = k_; m.update(); } xoay(b.head, 16 + 5 * Math.sin(t * 1.3 + a.phase), 0, 12); if (id === 'com' && b.eyes) b.eyes.e.setLocalScale(b.eyes.bs[0], b.eyes.bs[1] * 0.12, b.eyes.bs[2]); }
    if (st.r[id] || ha) a.wrap.setLocalPosition(p.x + lac[0], p.y + lac[1] - ha, p.z);
    if (id === 'deo') cuc(st, a, b, dt, t);
    if (id === V) vua(ctx, st, a, b, dt, t);
  }
  rua(ctx, st, t); ong(ctx, st); troi(ctx, st, dt, X); tay6(ctx, st, t);
  const an = world.props.anh; if (an?.enabled) { const h = an.findByName('tay'); if (h) { const o = goc(h); h.setLocalRotation(qe(0, 0, Math.sin(t * 7) * 20).clone().mul(o.r)); } }
}
// Dẻo thành cục đất nặn: thân, tay, chân rút hết, còn cái đầu tròn lăn qua lăn lại; rồi mọc tay, chân, mông
function cuc(st, a, b, dt, t) {
  const c = st.cuc, d = st.cucTo; for (const k of ['tay', 'chan', 'mong']) { const v = (st.cv ||= {})[k] ||= { v: 0 }; for (let q = Math.min(2, dt); q > 1e-4; q -= 0.02) { const h = Math.min(0.02, q); v.v += ((d[k] - c[k]) * 130 - v.v * 13) * h; c[k] += v.v * h; } if (st.cucNgay) { c[k] = d[k]; v.v = 0; } } st.cucNgay = 0;
  const L = Math.max(0, c.chan), ta = Math.max(0.02, c.tay), sp = tron(0.30, 1, Math.min(1.1, L)); st.lanK += (st.lanA - st.lanK) * Math.min(1, dt * 3); const R = 0.062 * a.normScale, nho = L > 0.995 && c.tay > 0.99 && st.lanK < 0.01;
  if (nho && !a.__cuc13) return; a.__cuc13 = !nho; const H = a.holder;
  b.spine.e.setLocalScale(sp, sp, sp); const hs = (1 + 0.22 * (1 - Math.min(1, L))) / sp; b.head.e.setLocalScale(hs, hs, hs); for (const k of ['armA', 'armB']) b[k].e.setLocalScale(b[k].bs[0] * ta / sp, b[k].bs[1] * ta / sp, b[k].bs[2] * ta / sp); for (const k of ['legA', 'legB']) { const l = Math.max(0.02, L); b[k].e.setLocalScale(b[k].bs[0] * Math.max(0.02, Math.min(1, L * 1.5)), b[k].bs[1] * l, b[k].bs[2] * Math.max(0.02, Math.min(1, L * 1.5))); }
  b.root.e.setLocalPosition(b.root.bp[0], b.root.bp[1] - (0.16 + 0.089 * sp) * (1 - L), b.root.bp[2]); if (nho) { b.root.e.setLocalPosition(...b.root.bp); for (const k of ['spine', 'head', 'armA', 'armB', 'legA', 'legB']) b[k].e.setLocalScale(...b[k].bs); H.setLocalPosition(0, 0, 0); return; }
  if (L < 0.5) { const s = st.lanK, x = Math.sin(t * 2.1) * s, r = R * 1.22, phi = -x / (r * (a.__co13 || 1)) / D2R, q = new pc.Quat().setFromEulerAngles(0, 0, phi + Math.sin(t * 5) * 5 * (1 - kep(s * 6))), v = q.transformVector(new pc.Vec3(0, r, 0)), w = a.wrap.getLocalPosition(), be = 1 + 0.05 * Math.sin(t * 6); xoay(b.head, 0, 0, 0); H.setLocalPosition(-v.x, r - v.y, 0); H.setLocalRotation(q.mul(qe(0, a.curYaw, 0))); H.setLocalScale(1 / be, be, 1 / be); a.wrap.setLocalPosition(w.x + x, w.y, w.z); } else if (a.__deo !== true) { H.setLocalPosition(0, 0, 0); H.setLocalScale(1, 1, 1); }
}
// Vua: vương miện to nhỏ, lưng còng, bò, tã
function vua(ctx, st, a, b, dt, t) {
  const m = st.mien, d = st.mienTo, k = st.mienNgay ? 1 : Math.min(1, dt * 9); for (const q of ['co', 'y', 'lech']) m[q] += (d[q] - m[q]) * k; st.mienNgay = 0; const e = ctx.world.props.vuongmien, n = 1 / a.normScale;
  if (e && e.parent === b.head.e) { const s = n * m.co; e.setLocalScale(s, s, s); e.setLocalPosition(-m.lech * 0.0036 * n, (0.180 + m.y) * n, 0.004 * n); e.setLocalEulerAngles(m.lech ? 4 : 0, 0, m.lech + (d.lac ? Math.sin(t * 5) * 5 : 0)); }
  st.giaV = tron(st.giaV || 0, st.gia, Math.min(1, dt * 4)); const g = st.giaV; if (g > 0.02) { const r = Math.sin(t * 17) * 1.4 * g; xoay(b.spine, 30 * g + r * 0.5, 0, r); xoay(b.head, -22 * g, 0, r * 1.6); xoay(b.legA, 10 * g, 0, 0); xoay(b.legB, -10 * g, 0, 0); xoay(b.armA, -46 * g + r, 0, -12 * g); }
  if (st.bo) { const s = Math.sin(t * 9), H = a.holder; H.setLocalRotation(qe(0, a.curYaw, 0).clone().mul(new pc.Quat().setFromEulerAngles(72, 0, s * 5))); H.setLocalPosition(0, 0.10, 0); xoay(b.head, -62, 0, 0); xoay(b.armA, -72 + s * 24, 0, 0); xoay(b.armB, -72 - s * 24, 0, 0); xoay(b.legA, -62 - s * 24, 0, 8); xoay(b.legB, -62 + s * 24, 0, -8); a.__bo13 = 1; } else if (a.__bo13) { a.__bo13 = 0; a.holder.setLocalPosition(0, 0, 0); }
  if (st.chong) { xoay(b.armA, 0, 0, 62); xoay(b.armB, 0, 0, -62); }
  if (st.om) { xoay(b.armA, -52, 0, -34); xoay(b.armB, -52, 0, 34); }
  if (st.soi) xoay(b.armB, -118, 0, 34);
}
// Ông Rùa: cái gì cũng thật chậm
function rua(ctx, st, t) { const a = ctx.cast.actors.ongrua, b = a?.bones; if (!b?.armB || !a.wrap.enabled) return; const s = Math.sin(t * 0.9); xoay(b.head, 3 + 4 * Math.sin(t * 0.55), 7 * Math.sin(t * 0.38), 0); xoay(b.spine, 3 + 1.5 * Math.sin(t * 0.7), 0, 0); if (st.rua === 'vay') xoay(b.armB, -12, 0, -112 + 24 * s); else if (st.rua === 'dan') xoay(b.armB, -96 + 13 * s, 0, 10); }
// hai ống tay thừa: rủ xuống khỏi bàn tay Cốm
function ong(ctx, st) { const a = ctx.cast.actors.com; for (const [key, ten, s] of [['ongtay1', 'baA', 1], ['ongtay2', 'baB', -1]]) { const e = ctx.world.props[key]; if (!e?.enabled || !st.tayao) continue; const h = a.holder.findByName(ten); if (!h) continue; if (e.parent !== h) { e.reparent(h); const k = 1 / a.normScale; e.setLocalScale(k * 1.15, k * 1.15, k * 1.15); e.setLocalPosition(0, 0, 0); } const d = h.getRotation().transformVector(new pc.Vec3(0.5 * s, -0.86, 0)), w = 0.42; d.x = d.x * (1 - w); d.y = d.y * (1 - w) - w; d.z *= 1 - w; d.normalize(); e.setRotation(huongLen(-d.x, -d.y, -d.z)); } }
// mây và đồng hồ trôi ngược trong đường hầm thời gian
const TROI = [['maybay1', -4.4, 0.55, -2.35, 1.0], ['maybay2', -1.9, 1.75, -2.65, 0.8], ['maybay3', 0.9, 0.95, -2.5, 1.15], ['maybay4', 3.3, 1.6, -2.7, 0.9], ['maybay5', -0.3, -0.02, -0.28, 0.75], ['dhbay1', -3.1, 1.45, -2.45, 1.0], ['dhbay2', 2.1, 1.98, -2.55, 0.8]];
function troi(ctx, st, dt, X) { st.tq = (st.tq || 0) + st.troi * dt; TROI.forEach(([k, x, y, z, s], i) => { const e = ctx.world.props[k]; if (!e) return; e.enabled = st.troi > 0; if (!e.enabled) return; e.__touched = true; const w = 9.6, u = (((x + 4.8 - st.tq * (1 + 0.12 * (i % 3))) % w) + w) % w - 4.8, f = kep((4.8 - Math.abs(u)) / 0.7) * s; e.setPosition(X + u + 0.2, y + Math.sin(st.t * 1.4 + i) * 0.05, z); e.setLocalScale(f || 0.01, f || 0.01, f || 0.01); if (k[0] === 'd') e.setLocalEulerAngles(0, 0, st.t * 160); }); }
// sáu ngón tay sau đám mây: năm ngón và một ngón
function tay6(ctx, st, t) { const e = ctx.world.props.taydu; if (!e) return; const d = st.dq; if (!d) { if (e.enabled && !st.duHien) e.enabled = false; return; } const s = (thoi() - d) / 1000, len = s < 0.5 ? nay(s / 0.5 * 0.6) : s < 4.6 ? 1 : 1 - kep((s - 4.6) / 0.22); e.enabled = len > 0.02; e.__touched = true; e.setPosition(BT - 2.72, 0.60 + 0.62 * len, -2.68); e.setLocalScale(1.35, 1.35, 1.35); e.setLocalEulerAngles(0, 0, Math.sin(t * 5) * 3); if (s > 5) { st.dq = 0; e.enabled = false; } }
function huongLen(x, y, z) { const q = new pc.Quat(); if (y < -0.9999) return q.setFromEulerAngles(180, 0, 0); q.x = z; q.y = 0; q.z = -x; q.w = 1 + y; return q.normalize(); }
const nhan = (s) => { const h = document.querySelector('.kb-panel .sort-prompt'); if (h) h.textContent = s; };

// bé chạm nhanh thì các việc còn hẹn giờ chạy với now = true: chỉ đặt thẳng khi vừa nhảy tới cảnh, còn lại vẫn lướt nhanh cho khỏi giật
const thang = (ctx, st) => ctx.now && thoi() - (st.luc ?? -1e9) < 60;
const calls = {
  // sạch: mọi thứ về thường; o ghi trạng thái của cảnh
  sach(ctx, o = {}) {
    const st = bay(ctx), { cast, world } = ctx; if (ctx.now) st.luc = thoi(); Object.assign(st, { ngu: {}, ngoi: {}, bo: 0, chong: 0, om: 0, soi: 0, gia: 0, kim: 0, banh: 0, rung: 0, troi: 0, rau: 0, rauNhanh: 1, tayao: 0, dq: 0, lanA: 0, rua: 0, thu_: null, rauRun: 0 }); st.den = { x: 0, v: 0, t: 0 }; st.can = { do: 0, xanh: 0, vang: 0, tim: 0 };
    for (const id of Object.keys(st.r)) if (!o.giu) { const a = cast.actors[id]; if (a.__san13) { a.heightFn = a.__san13; a.__san13 = null; } delete st.r[id]; }
    for (const k of ['ta', 'tigia', 'butchi', 'ongtay1', 'ongtay2', 'yem', 'rang', 'mong', 'raucam', 'raucam2', 'soirau', 'taydu', 'anh', 'guong', 'giay', 'gay', 'chot', ...TROI.map((q) => q[0])]) if (world.props[k]) world.props[k].enabled = false;
    ctx.run(['call', 'doi', 'vuongmien', V]); calls.mien(ctx, 1, 0, 0);
  },
  mien(ctx, co = 1, y = 0, lech = 0, lac = 0) { const st = bay(ctx); st.mienTo = { co, y, lech, lac }; if (ctx.now) st.mienNgay = 1; },
  dat(ctx, o) { Object.assign(bay(ctx), o); },
  can(ctx, k, v) { const st = bay(ctx); st.can[k] = v; if (ctx.now) st.ve[k] = v; },
  den(ctx, k, v) { bay(ctx).den[k] = v; },
  // con tàu đứng ở x (bỏ qua nếu nó đang chạy tới đó); chạy tới x
  tai(ctx, x) { const st = bay(ctx); if (st.di?.x1 === x) return; st.di = null; st.x = x; st.xc = x; },
  chay(ctx, x, ms = 4600) { const st = bay(ctx); if (ctx.now && !thang(ctx, st)) ms = Math.min(ms, 900); if (st.di?.x1 === x) return; if (thang(ctx, st)) { st.di = null; st.x = x; st.xc = x; return; } if (Math.abs(st.x - x) < 0.01) return; st.di = { x0: st.x, x1: x, t0: Math.max(thoi(), ...Object.values(st.r).map((r) => (r.ms ? r.t0 + r.ms : 0))), ms }; tieng('vut'); },
  // lên tàu, đổi chỗ trên tàu, xuống tàu
  tren(ctx, L, ms = 0, cao = 0.4) { const st = bay(ctx); let i = 0; for (const [id, [x, z]] of Object.entries(L)) { const a = ctx.cast.actors[id], cu = st.r[id]; if (cu && !cu.off && Math.hypot(cu.x - x, cu.z - z) < 0.02) continue; if (thang(ctx, st)) { st.r[id] = { x, z }; continue; } st.r[id] = { x, z, ms: (ctx.now || !ms ? 420 : ms) + 90 * i, t0: thoi() + 140 * i, cao, p0: [a.curX, a.curY, a.curZ], p0r: cu && !cu.off ? [cu.x, cu.z] : null }; i++; } datCho(ctx, st); },
  xuong(ctx, id, at, face, ms = 560, cao = 0.32, xong = []) { const st = bay(ctx), a = ctx.cast.actors[id]; if (ctx.now && !thang(ctx, st) && st.r[id]?.off) return; if (thang(ctx, st)) { if (a.__san13) { a.heightFn = a.__san13; a.__san13 = null; } delete st.r[id]; ctx.run(['enter', id, at, face], true); for (const c of xong) ctx.run(c, true); return; } if (!st.r[id]) { if (Math.hypot(a.curX - at[0], a.curZ - at[1]) > 0.05) ctx.run(['enter', id, at, face]); return; } st.r[id] = { off: 1, x: at[0], z: at[1], ms, t0: thoi(), cao, p0: [a.curX, a.curY, a.curZ], xong: [['face', id, face], ...xong] }; },
  // cả nhà ở tuổi n (0 bé nhất, 10 như cũ); ai: chỉ một người; dai: kéo dài theo chiều cao
  tuoi(ctx, n, ms = 700, ai = null, dai = 1) { const st = bay(ctx); for (const id of ai ? [].concat(ai) : NHA) { const k = st.k[id] ||= { a: 1, b: 1, y0: 1, y1: 1, t0: -1e9, ms: 1 }, u = kep((thoi() - k.t0) / k.ms), v = co_(id, n); k.a = tron(k.a, k.b, u); k.y0 = tron(k.y0, k.y1, u); k.b = v; k.y1 = dai; k.t0 = thang(ctx, st) ? -1e9 : thoi(); k.ms = ctx.now ? 260 : ms; } },
  cuc(ctx, tay, chan, mong = 0) { const st = bay(ctx); st.cucTo = { tay, chan, mong }; if (ctx.now) st.cucNgay = 1; },
  mong(ctx, on = 1) { const e = ctx.world.props.mong; if (!on) { e.enabled = false; return; } const a = ctx.cast.actors.deo; T.gan(ctx, 'mong', 'deo', 'spine', [0, -0.012, -0.075]); const k = 1 / a.normScale; if (ctx.now) return; const me = e.__anim = {}; ctx.world.tween(700, (q) => { if (e.__anim !== me) return; const s = Math.max(0.05, nay(q)) * k; e.setLocalScale(s, s, s); }); tieng('bop'); },
  ta(ctx, on = 1) { if (!on) { ctx.world.props.ta.enabled = false; return; } T.gan(ctx, 'ta', V, 'spine', [0, 0.004, 0], [0, 0, 0], 1.05); },
  yem(ctx, on = 1) { if (!on) { ctx.world.props.yem.enabled = false; return; } T.gan(ctx, 'yem', 'com', 'spine', [0, 0.110, 0.100], [-6, 0, 0], 0.95); },
  tayao(ctx, on = 1) { const st = bay(ctx); st.tayao = on; const a = ctx.cast.actors.com, k = 1.15 / a.normScale; for (const [key, ten] of [['ongtay1', 'baA'], ['ongtay2', 'baB']]) { const e = ctx.world.props[key], h = a.holder.findByName(ten); e.enabled = Boolean(on); if (!on || !h) continue; e.__touched = true; e.reparent(h); e.setLocalPosition(0, 0, 0); e.setLocalScale(k, k, k); } },
  but(ctx, kieu) { const { world } = ctx, a = ctx.cast.actors.bedeo, m = a.bones.mouth.bp, n = a.normScale; world.props.butchi.enabled = world.props.tigia.enabled = false; if (kieu === 'but') T.gan(ctx, 'butchi', 'bedeo', 'armB', [0, -0.17, 0.03], [20, 0, 24], 1); if (kieu === 'tay') T.gan(ctx, 'tigia', 'bedeo', 'armB', [0, -0.19, 0.05], [0, 0, 0], 1.5); if (kieu === 'mieng') T.gan(ctx, 'tigia', 'bedeo', 'head', [0, m[1] * n + 0.008, m[2] * n + 0.022], [0, 0, 0], 1.25); if (kieu && !ctx.now) world.starFx(world.props[kieu === 'but' ? 'butchi' : 'tigia'].getPosition().toArray?.() || [0, 0, 0]); },
  rang(ctx, on = 1) { if (!on) { ctx.world.props.rang.enabled = false; return; } const a = ctx.cast.actors[V], m = a.bones.mouth.bp, n = a.normScale; T.gan(ctx, 'rang', V, 'head', [0.004, m[1] * n - 0.006, m[2] * n + 0.012], [0, 0, 0], 1.25); if (!ctx.now) { ctx.run(['fx', { at: V, d: [0, 0.25, 0.2] }]); tieng('keng'); } },
  ria(ctx, on = 1, ai = [V, 'bedeo']) { for (const [k, id, c] of [['raucam', V, 1], ['raucam2', 'bedeo', 1.12]]) { if (on && ai.includes(id)) { const n = ctx.cast.actors[id].normScale, m = ctx.cast.actors[id].bones.mouth.bp; T.gan(ctx, k, id, 'head', [0, m[1] * n - 0.066 * c, m[2] * n - 0.112 * c], [0, 0, 0], c); } else ctx.world.props[k].enabled = false; } },
  // râu dài: n khúc còn lại (0…11: ba khúc trên sàn, tám khúc quanh tàu)
  rau(ctx, n) { const st = bay(ctx); st.rau = n; if (ctx.now) st.rauNhanh = 1; if (n) calls.ria(ctx, 1, [V]); },
  gia(ctx, on = 1) { const st = bay(ctx); st.gia = on; if (ctx.now) st.giaV = on; if (on) T.gan(ctx, 'gay', V, 'armB', [0.0, -0.16, 0.02], [0, 0, 0], 0.62); else ctx.world.props.gay.enabled = false; },
  du6(ctx) { if (!ctx.now) bay(ctx).dq = thoi(); },
  soirau(ctx) { const n = ctx.cast.actors[V].normScale, m = ctx.cast.actors[V].bones.mouth.bp; T.gan(ctx, 'soirau', V, 'head', [0, m[1] * n - 0.066, m[2] * n - 0.112], [0, 0, 0], 1.2); },
  // cần xanh: nấc i, cả nhà lớn theo tay bé; quá bốn nấc thì mọc râu
  xanh(ctx, i) { const st = bay(ctx); st.can.xanh = Math.min(i, 8); st.den.x = Math.min(i, 7); calls.tuoi(ctx, Math.min(i, 4) + Math.max(0, Math.min(i, 9) - 4) * 1.3, 420); calls.ria(ctx, i > 4); st.rung = i ? 1 : 0; ctx.later(300, () => { st.rung = 0; }); if (!ctx.now && i) { nhan(i > 9 ? '🔵 Quá đà rồi, kéo lùi lại nào!' : `🔵 ${i} nấc: tiến ${i * 6} tháng`); ctx.run(['emit', 'steam', { at: 'tau', d: [-1.8, 1.45, 0] }, { n: 4 }]); } },
  xanhsai(ctx) { const st = bay(ctx), i = st.den.x; if (i > 4) { ctx.run(['pose', V, 'gasp', [BT, 3]]); ctx.run(['pose', 'bedeo', 'gasp', [BT + 1, 3]]); tieng('phut'); nhan(`🧔 ${i} nấc là thừa, mọc cả râu rồi! Kéo lùi bớt!`); } else { for (const id of ['com', 'bedeo', V]) { ctx.run(['emit', 'drops', { at: id, d: [0, 0.34, 0.12] }, { ms: 1500, rate: 9, area: [0.10, 0.02, 0.02] }]); ctx.run(['call', 'lac', id, { deg: 9, hz: 2.4, ms: 1500 }]); } nhan(i ? `👶 ${i} nấc mới ${i * 6} tháng, còn bé tí! Kéo thêm!` : '👶 Oe oe! Kéo cần xanh sang phải nào!'); } },
  // cần vàng: thử nấc i
  vangthu(ctx, i) {
    const st = bay(ctx); if (ctx.now) return; const me = st.thu_ = {}, con = () => st.thu_ === me; st.can.vang = i; if (i !== 6) ctx.run(['focus', KVANG2]); calls.vuathuong(ctx); for (let j = 1; j <= i; j++) ctx.later(70 * j, () => { if (con()) { st.den.v = j; tieng('tach'); } }); st.den.v = 0; const tre = 70 * i + 180; nhan(`🟡 ${i} nấc: tiến ${i * 7} tháng`);
    ctx.later(tre, () => { if (!con()) return; if (i === 6) return; calls.tuoi(ctx, 4 + Math.min(i, 6), 520, null, i > 6 ? 1.25 + 0.16 * (i - 6) : 1); if (i === 1) calls.rang(ctx, 1); if (i === 2) calls.bo(ctx, 1); if (i === 3 || i === 5 || i === 4) { calls.mien(ctx, 1.9, -0.13, 0, 1); ctx.run(['pose', V, 'cheer', [BT, 3]]); } if (i > 6) { ctx.run(['pose', 'com', 'gasp', [BT, 3]]); ctx.run(['pose', 'deo', 'gasp', [BT + 1, 3]]); calls.ria(ctx, i > 7); } tieng('phut'); nhan(['', '🦷 Mới 7 tháng: Vua có mỗi một cái răng!', '🐾 Mới 14 tháng: Vua còn đang bò!', '👑 21 tháng: vương miện tụt che cả mặt Vua!', '👑 28 tháng: vương miện vẫn rộng thùng thình!', '👑 35 tháng: thiếu một nấc nữa thôi!', '', '🦒 49 tháng: thừa rồi, cả nhà dài như sợi mì!', '🦒 56 tháng: vừa dài vừa mọc râu!'][i]); });
    if (i !== 6) ctx.later(tre + 2900, () => { if (!con()) return; st.can.vang = 0; st.den.v = 0; calls.tuoi(ctx, 4, 420); calls.vuathuong(ctx); ctx.run(['focus', KVANG]); nhan('🟡 Bảy nhân mấy bằng 42? Thử nấc khác nào!'); });
    else { st.rung = 1.6; st.kim = 900; }
  },
  vuathuong(ctx) { calls.rang(ctx, 0); calls.bo(ctx, 0); calls.ria(ctx, 0); calls.mien(ctx, 1.5, 0.02, 9); for (const id of NHA) ctx.run(['pose', id, 'idle', [BT + 0.3, 3]]); },
  bo(ctx, on = 1) { const st = bay(ctx); st.bo = on; if (on) { st.ngoi[V] = 0; if (!ctx.now) st.r[V] && (st.r[V] = { x: CHO[V][0] + 0.30, z: 0.36, ms: 1700, t0: thoi(), cao: 0, p0: [0, 0, 0], p0r: [st.r[V].x, st.r[V].z] }); } else if (!ctx.now && st.r[V] && Math.abs(st.r[V].x - CHO[V][0]) > 0.03) st.r[V] = { x: CHO[V][0], z: CHO[V][1], ms: 420, t0: thoi(), cao: 0.08, p0: [0, 0, 0], p0r: [st.r[V].x, st.r[V].z] }; else if (st.r[V] && ctx.now) st.r[V] = { x: CHO[V][0], z: CHO[V][1] }; },
  // cần tím: chọn chốt sai thì cần tự bơm tới đó
  timthu(ctx, n) {
    const st = bay(ctx); if (ctx.now) return; const me = st.thu_ = {}, con = () => st.thu_ === me; calls.tim0(ctx); st.thu_ = me; calls.chot(ctx, n); ctx.run(['focus', KTIM2]); nhan(`🟣 Thử ${n} nấc: lùi ${n * 9} năm`);
    for (let j = 1; j <= n; j++) ctx.later(170 * j, () => { if (con()) calls.bom1(ctx, j); });
    ctx.later(170 * n + 500, () => { if (!con()) return; tieng('phut'); if (n === 7) { ctx.run(['call', 'lac', V, { deg: 8, hz: 1.6, ms: 2200 }]); nhan('🧔 63 năm: râu vẫn còn quấn vào tàu, thiếu mất một nấc!'); } else { calls.rau(ctx, 0); calls.ria(ctx, 0); calls.gia(ctx, 0); calls.tuoi(ctx, 0, 500, V); calls.ta(ctx, 1); calls.mien(ctx, 2.1, 0.02, 14, 1); ctx.run(['fx', { at: V, d: [0, 0.3, 0.2] }]); nhan('👶 81 năm: thừa một nấc, cụ Vua thành em bé quấn tã!'); } });
    ctx.later(170 * n + 3400, () => { if (con()) { calls.tim0(ctx); ctx.run(['focus', KTIM]); nhan('🟣 Chín nhân mấy bằng 72? Chọn cờ khác nào!'); } });
  },
  tim0(ctx) { const st = bay(ctx); st.thu_ = null; st.den.t = 0; st.bom = 0; st.can.tim = 0; calls.ta(ctx, 0); calls.tuoi(ctx, 10, ctx.now ? 0 : 420, V); calls.mien(ctx, 1, 0, 0); calls.gia(ctx, 1); calls.rau(ctx, 11); ctx.world.props.chot.enabled = false; },
  bom1(ctx, j) { const st = bay(ctx); st.bom = j; st.den.t = Math.min(9, j); st.can.tim = -58; ctx.later(110, () => { st.can.tim = 0; }); st.rau = Math.max(3, 11 - j); tieng('tach'); if (!ctx.now) { ctx.run(['nhun', V, 0.03, 1, 200]); ctx.run(['emit', 'steam', { at: 'tau', d: [-1.8, 1.45, 0] }, { n: 3 }]); } },
  bom(ctx) { const st = bay(ctx); if (ctx.now) return; const j = Math.min(8, (st.bom || 0) + 1); calls.bom1(ctx, j); nhan(`🟣 ${j} nấc: lùi ${j * 9} năm`); },
  bomxong(ctx) { const st = bay(ctx); st.thu_ = null; st.bom = 8; st.den.t = 8; st.can.tim = 0; calls.rau(ctx, 3); calls.chot(ctx, 8); },
  chot(ctx, n) { const e = ctx.world.props.chot; e.enabled = true; e.__touched = true; e.setPosition(CT + TX, RUNG_TIM(n), ZT + ZB + 0.06); if (!ctx.now) ctx.run(['fx', [CT + TX, RUNG_TIM(n), ZT + ZB + 0.1]]); tieng('keng'); },
  tamanh(ctx, k) { const e = ctx.world.props.anh; e.enabled = true; e.__touched = true; ctx.run(['put', 'anh', k, [0, 0, 0], ctx.now ? 0 : 900, 0.2], ctx.now); },
};
const KVANG = khung(BT + 0.76, 1.08, ZT, 2.92, 4), KVANG2 = khung(BT + 0.62, 1.02, ZT, 2.7, 4);
const KTIM = khung(CT + 1.22, 1.24, ZT, 3.3, 4), KTIM2 = khung(CT + 0.75, 0.94, ZT, 3.6, 7);
const TREN = (X, L = CHO) => [['call', 'tai', X], ['call', 'tren', L]];
const CO7 = [[7, -0.0], [8, 0.0], [9, -0.0]];

export const CHAPTER_SCRIPT = {
  n: 13, id: 'cuuchia-ch13', v: 1, icon: '🚂', calls, away: ['sao'],
  cast: ['ongrua', 'tien'],
  props: {
    tau: { at: [AT, 0, ZT], first: true, off: [...[1, 2, 3, 4, 5, 6, 7].map((i) => `x${i}`), ...[1, 2, 3, 4, 5, 6, 7, 8].map((i) => `v${i}`), ...[1, 2, 3, 4, 5, 6, 7, 8, 9].map((i) => `t${i}`)] }, rauquan: { at: [CT, 0, ZT], hidden: true },
    vuongmien: { at: [A - 1.3, 0.5, -0.3], hidden: true, first: true, off: ['to', 'gap'], hold: { socket: 'FRONT', offset: [0, 0, 0.17] } },
    ...Object.fromEntries([['ta'], ['tigia'], ['butchi'], ['ongtay1', 'ongtay'], ['ongtay2', 'ongtay'], ['yem'], ['rang'], ['mong'], ['raucam'], ['raucam2', 'raucam'], ['soirau'], ['gay'], ...TROI.map(([k]) => [k, k.slice(0, -1)])].map(([k, m]) => [k, { ...(m ? { model: m } : {}), at: [MT, 0.4, ZT], hidden: true }])),
    taydu: { zone: 'b', at: [BT - 2.72, 0.5, -2.68], hidden: true }, giay: { zone: 'b', at: [BT + 0.8, 0.5, ZT + 0.2], hidden: true, hold: { socket: 'FRONT', offset: [0, -0.10, 0.20], euler: [-14, 0, 0] } },
    co7: { zone: 'c', rot: [0, 0, 21], at: [CT + TX, RUNG_TIM(7), ZT + ZB + 0.045], hidden: true, scale: 1.4 }, co8: { zone: 'c', at: [CT + TX, RUNG_TIM(8), ZT + ZB + 0.045], hidden: true, scale: 1.4 }, co9: { zone: 'c', at: [CT + TX, RUNG_TIM(9), ZT + ZB + 0.045], hidden: true, scale: 1.4 }, chot: { zone: 'c', model: 'tigia', at: [CT + TX, 1, ZT], hidden: true, scale: 0.8 },
    anh: { zone: 'c', at: [C + 2.7, 0.62, 0.1], hidden: true }, guong: { zone: 'a', at: [A + 2.85, 0.02, 0.42], hidden: true, scale: 0.92 },
  },
  dress: [],
  scenes: [
    // ═════ Trang 1 · sân ga trên đỉnh tháp, rồi đường hầm mây
    { zone: 'a', light: 'morning', title: 'Kéo nhầm cần đỏ',
      camera: { target: [A - 0.5, 1.28, -1.2], yaw: 0, pitch: 5, dist: 5.6, fov: 41 }, close: { target: [A - 0.4, 0.86, -0.9], yaw: 0, pitch: 6, dist: 4.2, fov: 41 },
      startActors: { ongrua: { x: A - 2.95, z: -0.02, yaw: 48 }, deoem: { x: A - 1.62, z: -0.05, yaw: -70 }, com: { x: A - 0.72, z: -0.05, yaw: -60 }, bedeo: { x: A + 0.10, z: 0.0, yaw: -60 }, deo: { x: A + 0.86, z: -0.05, yaw: -55 } },
      setup: [['call', 'sach'], ['call', 'tuoi', 10], ['call', 'cuc', 1, 1], ['call', 'mong', 0], ['call', 'tai', AT], ['call', 'but', 'but'], ['call', 'dat', { rua: 'dan' }]],
      cham: [],
      beats: [
        { goc: 't1.l1', focus: khung(A - 1.05, 0.88, -0.6, 4.3, 5), do: [['call', 'dat', { rua: 'dan' }], noi('ongrua', [A - 1.4, 1.2]), im(V, [A - 3, 0.2]), im('com', [A - 3, 0.4]), im('bedeo', [A - 3, 0.6]), im('deo', [A - 3, 0.6]), ...sau(2600, ['call', 'lac', V, { deg: 7, hz: 3, ms: 1700 }])] },
        { goc: 't1.l2', focus: khung(A - 0.80, 0.90, -0.9, 4.2, 6), do: [noi(V, [A - 1.4, 3], 'cheer'), ...sau(900, ['call', 'tren', { deoem: CHO[V] }, 700, 0.55]), ...sau(1700, ['call', 'tren', CHO, 720, 0.45], ...NHA.map((id) => im(id, [A - 0.2, 3])), noi(V, [A - 0.8, 3], 'cheer'))] },
        { goc: 't1.l3', focus: khung(A - 0.70, 0.90, -0.9, 4.2, 6), do: [['call', 'tren', CHO], im('ongrua', [A - 1.6, 0.6]), im(V, [AT - 1.5, -0.4], 'reachTouch'), ...sau(800, ['call', 'can', 'do', -62], im(V, [AT - 0.6, 3], 'cheer'), ['call', 'dat', { rung: 1, kim: 700, banh: 300 }], ['emit', 'steam', [AT - 1.8, 1.45, ZT], { ms: 2200, rate: 9, area: [0.05, 0.02, 0.05] }]), ...sau(1500, ['call', 'dat', { rung: 2.2, kim: -900, banh: -600 }], im('com', [A, 3], 'gasp'), im('deo', [A + 1, 3], 'gasp'), im('bedeo', [A + 0.6, 3], 'gasp')), ...sau(3000, ['call', 'chay', MT, 1900], ['emit', 'dust', [A - 1.2, 0.1, ZT + 0.5], { n: 16, area: [1.6, 0.03, 0.2] }]), ...sau(4900, ['call', 'dat', { banh: -500, troi: 2.2 }])] },
        { goc: 't1.l4', focus: khung(A - 2.45, 0.58, -0.3, 2.45, 5), do: [['call', 'chay', MT, 900], ['call', 'dat', { rung: 1, kim: -800, banh: -500, troi: 2.2, rua: 'dan' }], noi('ongrua', [A - 1.4, 1.6])] },
        { goc: 't1.l5', focus: khung(A - 0.80, 0.94, -0.9, 4.4, 7), do: [['call', 'chay', MT, 100], ['call', 'dat', { rua: 'vay' }], im('ongrua', [A + 2, 0.8]), ['emit', 'dust', [A + 0.4, 0.1, ZT + 0.2], { ms: 2600, rate: 4, area: [1.2, 0.02, 0.2] }]] },
        { goc: 't1.l6', focus: khung(MT + 0.24, 0.84, ZT, 2.35, 4), do: [['call', 'tai', MT], ['call', 'tuoi', 9, 600], ['call', 'tren', CHO], ['call', 'dat', { rung: 1, kim: -800, banh: -500, troi: 2.2 }], ['call', 'can', 'do', -62], ['call', 'tayao', 1], noi('com', [MT + 0.1, 3], 'holdShow'), ...sau(1500, ['call', 'tuoi', 7.4, 700]), ...sau(3000, ['call', 'tuoi', 6, 700], noi('com', [MT + 0.1, 3], 'gasp')), im('deo', 'com'), im('bedeo', 'com'), im(V, 'com')] },
        { goc: 't1.l7', focus: khung(MT + 0.38, 0.74, ZT, 2.75, 5), do: [['call', 'tayao', 0], ['call', 'tuoi', 6], ['call', 'but', 'but'], ...NHA.map((id) => im(id, [MT + 0.4, 3])), ...sau(700, ['call', 'tuoi', 4.4, 600], ...NHA.map((id) => im(id, [MT + 0.4, 3], 'gasp'))), ...sau(1700, ['call', 'tuoi', 2.6, 600]), ...sau(2700, ['call', 'tuoi', 1, 600], ['call', 'but', 'tay'], ['call', 'yem', 1], im('bedeo', [MT + 0.8, 3]), ['focus', khung(MT + 0.78, 0.60, ZT + 0.1, 1.5, 5)]), ...sau(4000, ['call', 'but', 'mieng'], ['call', 'dat', { ngoi: { bedeo: 1 } }], im('bedeo', [MT + 0.8, 3], 'clap'))] },
        { goc: 't1.l8', focus: khung(MT + 1.12, 0.56, ZT + 0.05, 1.85, 7), do: [['call', 'but', 'mieng'], ['call', 'yem', 1], ['call', 'tuoi', 0], ['call', 'dat', { ngoi: { bedeo: 1 } }], im('bedeo', 'deo', 'clap'), im('com', [MT + 1, 0.4]), im('deo', [MT + 1.2, 3], 'gasp'), ...sau(500, ['call', 'cuc', 0, 1]), ...sau(1200, ['call', 'cuc', 0, 0], ['fx', { at: 'deo', d: [0, 0.2, 0.1] }], im('deo', [MT + 1.3, 3])), ...sau(2100, ['call', 'dat', { lanA: 0.22 }])] },
        { goc: 't1.l9', focus: khung(MT + 1.36, 0.42, ZT + 0.05, 1.15, 6), do: [['call', 'cuc', 0, 0], ['call', 'dat', { lanA: 0 }], noi('deo', [MT + 1.36, 3])] },
        { goc: 't1.l10', focus: khung(MT - 0.38, 0.50, ZT + 0.1, 1.45, 6), do: [['call', 'dat', { lanA: 0.12, ngoi: { bedeo: 1, deoem: 1 } }], ['call', 'cuc', 0, 0], ['call', 'tuoi', 0, 0, V], ['call', 'ta', 1], ['call', 'mien', 3.0, -0.30, 0], im(V, [MT - 0.3, 3]), im('com', V), ...sau(1900, ['call', 'mien', 2.3, 0.0, 12, 1], im(V, [MT - 0.3, 3], 'cheer'), ['fx', [MT - 0.42, 0.72, ZT + 0.2]])] },
        { goc: 't1.l11', focus: khung(MT - 0.40, 0.48, ZT + 0.1, 1.18, 5), do: [['call', 'ta', 1], ['call', 'mien', 2.3, 0.0, 12, 1], ['call', 'dat', { ngoi: { bedeo: 1, deoem: 1 } }], noi(V, [MT - 0.35, 3], 'cheer')] },
        { goc: 't1.l12', focus: khung(MT + 0.36, 0.66, ZT, 2.75, 6), do: [['call', 'mien', 2.3, 0.0, 12, 1], noi(V, [MT, 3], 'cheer'), im('com', V), im('bedeo', V), ['call', 'dat', { lanA: 0.12 }], ...sau(1500, im('com', [MT + 0.2, 3], 'gasp'))] },
      ] },
    // ═════ Trang 2 · Ga Thời Gian, cần xanh bốn nấc
    { zone: 'b', light: 'dawn', title: 'Cả một lớp nhà trẻ', travelMs: 4300, leave: [['call', 'dat', { troi: 0, rung: 0.6, lanA: 0 }], ['call', 'chay', BT, 3900]],
      camera: { target: [B + 0.1, 1.30, -1.3], yaw: 0, pitch: 5, dist: 5.6, fov: 41 }, close: { target: [B + 0.1, 0.76, -1.0], yaw: 0, pitch: 6, dist: 3.4, fov: 41 },
      startActors: { ...cho(BT, CHO), tien: { x: B + 2.45, z: -0.30, yaw: -35 } },
      setup: [['call', 'sach', { giu: 1 }], ...TREN(BT), ['call', 'tuoi', 0], ['call', 'cuc', 0, 0], ['call', 'ta', 1], ['call', 'mien', 2.3, 0, 12, 1], ['call', 'but', 'mieng'], ['call', 'yem', 1], ['call', 'dat', { ngoi: { bedeo: 1, deoem: 1 } }], ['call', 'mong', 0]],
      cham: [],
      beats: [
        { goc: 't2.l1', focus: khung(B + 1.50, 0.80, -0.9, 3.7, 6), do: [noi('tien', [B + 1, 0], 'gasp'), ...sau(1700, noi('tien', [B + 1.2, 1])), ...NHA.map((id) => im(id, 'tien')), ['call', 'dat', { lanA: 0.16 }]] },
        { goc: 't2.l2', focus: khung(BT + 0.22, 0.62, ZT, 1.7, 5), do: [noi('com', [BT + 0.9, 1.4]), im('tien', 'com'), ...sau(2600, noi('com', [BT + 0.5, 3], 'reachTouch'))] },
        { goc: 't2.l3', focus: khung(B + 1.95, 0.68, -0.6, 2.6, 5), do: [noi('tien', [B + 1.6, 1.6]), ...sau(2200, noi('tien', [B + 0.4, -0.6], 'pointAt')), im('com', 'tien'), im('bedeo', 'tien')] },
        { goc: 't2.l4', focus: khung(BT + 0.22, 0.92, ZT, 2.75, 5), do: [['call', 'xanh', 0], ['call', 'dat', { lanA: 0.14 }], im('com', [BT - 0.4, -1.4], 'reachTouch'), im(V, [BT - 0.4, 3], 'cheer'), im('bedeo', [BT + 0.2, 3])],
          interactive: { type: 'quay', at: [BT + FX, FY, ZT + ZB + 0.05], nac: 18, dich: 4, size: 176, hint: '🔵 Xoay cần xanh theo vòng cung, đếm từng nấc!', settleMs: 900, onNac: (i, api) => api.run(['call', 'xanh', i]), saiDo: [['call', 'xanhsai']], onDone: [['call', 'xanh4']] } },
        { goc: 't2.l5', focus: khung(BT + 0.55, 0.86, ZT + 0.1, 3.0, 5), do: [['call', 'xanh4'], ['call', 'dat', { lanA: 0 }], noi('tien', [B + 1, 0], 'cheer'), im('com', [BT + 0.4, 3], 'cheer'), im('bedeo', [BT + 0.8, 3], 'cheer'), ['emit', 'sparkle', [BT + 0.4, 0.8, ZT + 0.2], { ms: 2600, rate: 12, area: [1.2, 0.3, 0.2] }]] },
        { goc: 't2.l6', focus: khung(BT + 1.34, 0.62, ZT, 1.75, 5), do: [['call', 'xanh4'], ['call', 'dat', { lanA: 0 }], ['call', 'mong', 0], ['call', 'cuc', 0, 0], im('deo', [BT + 1.4, 3]), im('com', 'deo'), im('bedeo', 'deo'), ...sau(1000, ['call', 'cuc', 1, 0], im('deo', [BT + 1.4, 3], 'cheer')), ...sau(2500, ['call', 'cuc', 1, 1], im('deo', [BT + 1.4, 3], 'gasp')), ...sau(3700, im('deo', [BT + 0.9, -4])), ...sau(4500, ['call', 'mong', 1], ['fx', [BT + 1.36, 0.62, ZT + 0.3]])] },
        { goc: 't2.l7', focus: khung(BT + 1.34, 0.62, ZT, 1.75, 5), do: [['call', 'cuc', 1, 1], ['call', 'mong', 1], noi('deo', [BT + 0.75, -4]), ['call', 'lac', 'deo', { deg: 13, hz: 2.3, ms: 3000 }], ...sau(3000, noi('deo', [BT + 2.4, 2.2], 'cheer'))] },
        { goc: 't2.l8', focus: khung(BT + 0.82, 0.70, ZT + 0.1, 1.55, 5), do: [['call', 'but', 0], ['show', 'giay'], ['hold', 'bedeo', 'giay'], ['call', 'dat', { ngoi: { deoem: 1 } }], noi('bedeo', [BT + 0.8, 3], 'holdShow'), im('deo', 'bedeo'), im('com', 'bedeo'), ...sau(2600, noi('bedeo', [BT + 0.8, 3], 'holdShow'), ['rung', 'giay', 900])] },
        { goc: 't2.l9', focus: khung(BT - 0.40, 0.56, ZT + 0.1, 1.45, 5), do: [['drop', 'bedeo'], ['hide', 'giay'], ['call', 'dat', { ngoi: {} }], ['call', 'mien', 1.5, 0.02, 9, 1], noi(V, [BT - 0.4, 3], 'cheer'), ['nhun', V, 0.12, 3, 1500]] },
        { goc: 't2.l10', focus: khung(BT - 0.10, 0.62, ZT + 0.1, 1.75, 5), do: [['call', 'dat', { ngoi: { deoem: 1 } }], ['call', 'yem', 0], ['call', 'tren', { com: [0.09, 0.32] }, 700, 0], noi('com', V, 'reachTouch'), im(V, [BT + 0.3, 2]), ...sau(1500, ['call', 'lac', V, { deg: 8, hz: 3, ms: 1500 }])] },
      ] },
    // ═════ Trang 3 · cần vàng sáu nấc, sáu ngón tay sau mây
    { zone: 'b', light: 'dawn', title: 'Sáu ngón tay sau mây', travelMs: 2300, leave: [['call', 'tren', CHO, 700, 0]],
      camera: { target: [B - 0.3, 1.20, -1.3], yaw: 0, pitch: 5, dist: 4.9, fov: 41 }, close: { target: [B, 0.90, -1.0], yaw: 0, pitch: 6, dist: 3.4, fov: 41 },
      startActors: { ...cho(BT, CHO), tien: { x: B + 2.45, z: -0.30, yaw: -35 } },
      setup: [['call', 'sach', { giu: 1 }], ...TREN(BT), ['call', 'tuoi', 4], ['call', 'cuc', 1, 1], ['call', 'mong', 0], ['call', 'ta', 1], ['call', 'mien', 1.5, 0.02, 9], ['hide', 'giay']],
      cham: [],
      beats: [
        { goc: 't3.l1', focus: khung(B + 1.85, 0.84, -0.8, 3.1, 5), do: [noi('tien', [B + 1.8, 1.8]), ...sau(2500, noi('tien', [B + 0.6, -1], 'pointAt')), ...NHA.map((id) => im(id, 'tien'))] },
        { goc: 't3.l2', focus: khung(BT - 2.62, 1.00, -2.4, 2.0, 5), do: [...sau(700, ['call', 'du6'])] },
        { goc: 't3.l3', focus: khung(BT + 0.72, 0.76, ZT + 0.1, 1.9, 5), do: [noi('bedeo', [BT - 1.4, 0.2], 'pointAt'), ...sau(2300, noi('bedeo', [BT + 0.6, 3])), im('com', [BT - 1.5, 0.3]), im('deo', [BT - 1.5, 0.3]), im(V, [BT - 1.5, 0.3])] },
        { goc: 't3.l4', focus: KVANG, do: [['call', 'can', 'vang', 0], ['call', 'den', 'v', 0], ['call', 'tuoi', 4], ['call', 'vuathuong']],
          interactive: { type: 'tap', hint: '🟡 Chạm vào nấc bé muốn kéo tới, đếm từ bên trái!', settleMs: 1300, targets: [1, 2, 3, 4, 5, 6, 7, 8].map((i) => ({ at: [BT + VX + VD * i, VY + 0.02, ZT + ZB], size: 44, ...(i === 6 ? {} : { sai: true }), do: [['call', 'vangthu', i]] })), onDone: [['call', 'vang6']] } },
        { goc: 't3.l5', focus: khung(BT + 0.80, 0.92, ZT, 2.6, 4), do: [['call', 'vang6'], ['call', 'dat', { rung: 0.7, kim: 300 }], noi('bedeo', [BT + 0.7, 3], 'cheer'), im('com', 'bedeo', 'clap'), im('deo', 'bedeo', 'clap')] },
        { goc: 't3.l6', focus: khung(BT - 0.26, 0.62, ZT + 0.15, 1.60, 6), do: [['call', 'dat', { rung: 0, kim: 300 }], ['call', 'vuathuong'], im(V, [BT - 0.3, 3]), ...sau(300, ['call', 'tuoi', 5, 500], ['call', 'rang', 1], im(V, [BT - 0.3, 3], 'cheer')), ...sau(2300, ['call', 'tuoi', 6, 500], im(V, [BT + 1.2, 0.2]), ['call', 'bo', 1]), ...sau(4500, ['call', 'bo', 0], ['call', 'tuoi', 7, 500], im(V, [BT - 0.3, 3]), ['call', 'mien', 1.15, 0, 0], ['call', 'dat', { chong: 1 }], ['nhun', V, 0.10, 2, 800], ['fx', { at: V, d: [0, 0.5, 0.1] }])] },
        { goc: 't3.l7', focus: khung(BT + 0.36, 0.84, ZT + 0.1, 3.0, 5), do: [['call', 'bo', 0], ['call', 'rang', 0], ['call', 'mien', 1, 0, 0], ['call', 'dat', { chong: 0, kim: 600 }], ['call', 'tuoi', 7], im(V, [BT, 3]), ...sau(300, ['call', 'tuoi', 8, 400]), ...sau(800, ['call', 'tuoi', 9, 400]), ...sau(1300, ['call', 'tuoi', 10, 600], ['call', 'dat', { kim: 0 }], ['emit', 'confetti', [BT + 0.4, 1.9, ZT + 0.2], { n: 26, area: [1.3, 0.1, 0.2] }], ...['com', 'bedeo', 'deo'].map((id) => im(id, [BT + 0.5, 3], 'cheer'))), ...sau(3300, im('com', V), im('bedeo', V), im('deo', V), ['focus', khung(BT - 0.98, 0.56, ZT + 0.15, 1.35, 5)], im(V, [BT - 0.4, 3], 'gasp'))] },
        { goc: 't3.l8', focus: khung(BT - 0.02, 0.70, ZT + 0.1, 2.0, 5), do: [['call', 'tuoi', 10], ['call', 'dat', { om: 1 }], noi(V, [BT - 0.4, 3]), ['call', 'lac', V, { deg: 9, hz: 4, ms: 1600 }], ...sau(1300, ...['com', 'bedeo', 'deo'].map((id) => im(id, [BT + 0.6, -5])), im('tien', [B + 4, -3]))] },
        { goc: 't3.l9', focus: khung(B + 2.02, 0.70, -0.6, 2.35, 5), do: [['call', 'dat', { om: 0 }], noi('tien', [B + 1.6, 1.6]), ...sau(2500, noi('tien', [B + 1.2, 1], 'wave')), ...['com', 'bedeo', 'deo'].map((id) => im(id, 'tien'))] },
        { goc: 't3.l10', focus: khung(BT - 1.16, 0.60, ZT + 0.15, 1.50, 5), do: [noi(V, [BT - 0.2, 3]), ...sau(1700, noi(V, [BT - 1.0, 0.4]), ['call', 'tren', { deoem: [-0.62, 0.16] }, 700, 0.05]), im('com', [BT + 1, 3])] },
        { goc: 't3.l11', focus: khung(BT - 0.05, 0.86, ZT + 0.1, 3.0, 5), do: [['call', 'tren', { deoem: [-0.62, 0.16] }], im(V, [BT - 1.4, -0.6], 'reachTouch'), ...sau(900, ['call', 'can', 'do', 62], ['call', 'dat', { rung: 1.6, kim: 1400, banh: 500 }], ['emit', 'steam', [BT - 1.8, 1.45, ZT], { ms: 3200, rate: 12, area: [0.05, 0.02, 0.05] }], im(V, [BT - 0.6, 3], 'gasp'), ...['com', 'bedeo', 'deo'].map((id) => im(id, V, 'gasp')), im('tien', [BT, 0], 'gasp')), ...sau(2400, ['call', 'dat', { rung: 3 }], ['nhun', 'com', 0.05, 3, 900], ['nhun', 'deo', 0.08, 3, 900], ['nhun', 'bedeo', 0.07, 3, 900])] },
      ] },
    // ═════ Trang 4 · khu vườn tương lai, cụ Vua, cần tím tám nấc
    { zone: 'c', light: 'golden', title: 'Cụ Vua và ba vòng râu', travelMs: 6000, leave: [['call', 'ta', 0], ['call', 'dat', { rung: 1.5, banh: 0, kim: 0 }], ['call', 'tren', GIA, 700, 0.1], ['call', 'chay', CT, 5600]],
      camera: { target: [C + 0.0, 1.36, -1.3], yaw: 0, pitch: 4, dist: 6.0, fov: 41 }, close: { target: [C + 0.1, 0.86, -1.0], yaw: 0, pitch: 6, dist: 3.8, fov: 41 },
      startActors: { ...cho(CT, GIA), tien: { x: C + 2.70, z: -0.25, yaw: -35 } },
      setup: [['call', 'sach', { giu: 1 }], ...TREN(CT, GIA), ['call', 'tuoi', 10], ['call', 'cuc', 1, 1], ['call', 'mong', 0], ['hide', 'anh'], ['hide', 'co7'], ['hide', 'co8'], ['hide', 'co9']],
      cham: [],
      beats: [
        { goc: 't4.l1', focus: khung(C + 0.25, 1.55, -1.6, 5.8, 2), do: [['call', 'dat', { rung: 0 }], ...NHA.map((id) => im(id, [C - 1.4, -4], id === 'com' ? 'pointAt' : 'gasp')), im('tien', [C + 0.5, -1]), ...sau(3200, ...NHA.map((id) => im(id, [C + 0.4, 3])))] },
        { goc: 't4.l2', focus: khung(C - 0.05, 0.78, ZT, 3.35, 9), do: [im(V, [C - 0.3, 3], 'gasp'), ...sau(300, ['call', 'gia', 1]), ...sau(800, ['call', 'rau', 11]), im('com', V), im('bedeo', V), im('deo', V), ...sau(2600, im('com', [C, 3], 'gasp'), im('bedeo', [C + 0.4, 3], 'gasp'), im('deo', [C + 0.7, 3], 'gasp'))] },
        { goc: 't4.l3', focus: khung(C - 0.84, 0.56, ZT + 0.2, 1.35, 5), do: [['call', 'gia', 1], ['call', 'rau', 11], noi(V, [C - 0.1, 3])] },
        { goc: 't4.l4', focus: khung(C + 0.42, 0.80, ZT + 0.1, 2.5, 6), do: [['call', 'gia', 1], noi('deo', V, 'pointAt'), ...sau(2100, noi('deo', V)), im('com', V, 'clap'), im('bedeo', V)] },
        { goc: 't4.l5', focus: khung(C + 1.95, 0.82, -0.7, 2.85, 5), do: [noi('tien', [C + 2.2, 1.6]), ...sau(1600, noi('tien', [C + 1.6, -1.2], 'pointAt')), im('com', 'tien'), im('bedeo', 'tien'), im('deo', 'tien')] },
        { goc: 't4.l6', focus: KTIM, do: [['call', 'tim0'], ['show', 'co7'], ['show', 'co8'], ['show', 'co9'], im(V, [C, 3]), im('com', [C + 0.6, 3]), im('bedeo', [C + 1, 3]), im('deo', [C + 1.4, 3])],
          interactive: { type: 'tap', hint: '🟣 Chạm lá cờ để chọn chỗ dừng: cần mấy nấc?', settleMs: 700, targets: [[7, -0.265, -0.10], [8, 0.28, 0], [9, -0.28, 0.01]].map(([n, d, e]) => ({ at: [CT + TX + d, RUNG_TIM(n) + e, ZT + ZB + 0.05], size: 50, ...(n === 8 ? {} : { sai: true }), do: n === 8 ? [['call', 'tim0'], ['call', 'chot', 8]] : [['call', 'timthu', n]] })),
            next: { type: 'swipe', at: [CT + TX + 0.16, 0.66, ZT + ZB + 0.19], size: 120, strokes: 8, hint: '🟣 Bơm cần tím qua lại đủ tám nấc!', settleMs: 900, focus: KTIM2, each: [['call', 'bom']], onDone: [['call', 'bomxong']] } } },
        { goc: 't4.l7', focus: khung(C + 0.50, 1.00, ZT, 2.7, 5), do: [['call', 'bomxong'], noi('com', [C + 0.8, 3], 'cheer'), ...sau(2300, noi('com', [C + 2, -0.8], 'pointAt')), im('deo', 'com', 'clap'), im('bedeo', 'com', 'clap')] },
        { goc: 't4.l8', focus: khung(C - 0.10, 0.76, ZT + 0.2, 2.25, 7), do: [['hide', 'co7'], ['hide', 'co8'], ['hide', 'co9'], ['call', 'gia', 1], ['call', 'rau', 3], im(V, [C - 0.3, 3]), ...sau(2300, ['call', 'rau', 2], ['nhun', V, 0.05, 1, 260]), ...sau(3100, ['call', 'rau', 1], ['nhun', V, 0.05, 1, 260]), ...sau(3900, ['call', 'rau', 0], ['call', 'ria', 0], ['call', 'gia', 0], ['nhun', V, 0.14, 1, 480], ['fx', { at: V, d: [0, 0.4, 0.2] }], im(V, [C - 0.3, 3], 'gasp'))] },
        { goc: 't4.l9', focus: khung(C + 0.72, 0.82, ZT + 0.1, 1.95, 5), do: [['call', 'rau', 0], ['call', 'ria', 0], ['call', 'gia', 0], noi('bedeo', [C + 0.8, 3]), ...sau(2600, noi('bedeo', [C + 1.8, -0.6], 'pointAt')), im('com', 'bedeo'), im('deo', 'bedeo')] },
        { goc: 't4.l10', focus: khung(C + 0.10, 0.62, -0.5, 2.7, 6), do: [['call', 'xuong', V, [C - 0.5, -0.12], [C + 1, 0.4], 520, 0.42], noi(V, [C + 0.4, 2], 'cheer'), ...sau(700, ['walk', V, [C + 1.10, -0.08], [C + 0.4, 3], 2.6]), ...sau(1800, ['walk', V, [C - 0.30, -0.05], [C + 0.2, 3], 2.6]), ...sau(3000, noi(V, [C, 3], 'cheer')), im('com', [C, 1], 'clap'), im('deo', [C, 1], 'clap'), im('bedeo', [C, 1], 'clap')] },
        { goc: 't4.l11', focus: khung(C + 0.05, 0.62, -0.5, 2.6, 6), do: [['enter', V, [C - 0.30, -0.05], [C + 0.4, 0.6]], noi('com', [C - 0.1, 1.2]), im(V, [C + 1.0, 0.5]), im('bedeo', 'com'), im('deo', 'com')] },
        { goc: 't4.l12', focus: khung(C + 2.30, 0.58, -0.3, 2.45, 5), do: [['call', 'tamanh', [C + 2.12, 0.74, 0.12]], noi('tien', [C + 2.4, 3], 'holdShow'), im('com', 'tien'), im('bedeo', 'tien'), im('deo', 'tien'), ...sau(2700, ['focus', khung(C + 2.16, 0.82, 0.12, 1.30, 3)])] },
      ] },
    // ═════ Trang 5 · về đúng sân ga cũ
    { zone: 'a', light: 'dusk', title: 'Nghe hết câu', travelMs: 5400, leave: [['hide', 'anh'], ['call', 'tren', CHO, 600, 0.4], ['call', 'chay', AT, 5000]],
      camera: { target: [A - 0.6, 1.26, -1.2], yaw: 0, pitch: 5, dist: 5.4, fov: 41 }, close: { target: [A - 1.0, 0.80, -0.8], yaw: 0, pitch: 6, dist: 3.6, fov: 41 },
      startActors: { ...cho(AT, CHO), ongrua: { x: A - 2.95, z: -0.02, yaw: 48 } },
      setup: [['call', 'sach', { giu: 1 }], ...TREN(AT), ['call', 'tuoi', 10], ['call', 'cuc', 1, 1], ['call', 'mong', 0], ['call', 'dat', { rua: 'vay' }], ['hide', 'guong']],
      cham: [],
      beats: [
        { goc: 't5.l1', focus: khung(A - 0.7, 0.88, -1.0, 4.4, 5), do: [['call', 'dat', { rua: 'vay' }], ...NHA.map((id) => im(id, [A - 3, 0.6], 'wave')), im('ongrua', [A - 1.6, 0.6]), ['emit', 'steam', [AT - 1.8, 1.45, ZT], { ms: 2600, rate: 5, area: [0.05, 0.02, 0.05] }]] },
        { goc: 't5.l2', focus: khung(A - 2.45, 0.58, -0.3, 2.45, 5), do: [['call', 'dat', { rua: 'dan' }], noi('ongrua', [A - 1.4, 1.6]), im(V, 'ongrua')] },
        { goc: 't5.l3', focus: khung(A - 2.10, 0.54, -0.3, 2.4, 5), do: [['call', 'xuong', V, [A - 1.66, 0.02], [A - 2.6, 0.5], 560, 0.4], noi(V, [A - 2.4, 0.6], 'cheer'), ...sau(1500, noi(V, [A - 2.3, 0.8])), im('ongrua', [A - 1.6, 0.6])] },
        { goc: 't5.l4', focus: khung(A - 2.45, 0.58, -0.3, 2.45, 5), do: [['enter', V, [A - 1.66, 0.02], [A - 2.3, 0.8]], ['call', 'dat', { rua: 'dan' }], noi('ongrua', [A - 1.7, 1.2]), im(V, [A - 2.3, 0.8])] },
        { goc: 't5.l5', focus: khung(A - 2.20, 0.58, -0.3, 2.2, 6), do: [['enter', V, [A - 1.66, 0.02], [A - 2.3, 0.9]], ['call', 'dat', { ngoi: { deoem: 'khoanh' }, rua: 'dan' }], im(V, [A - 2.3, 0.9]), im('ongrua', [A - 1.7, 1.2]), im('com', [A - 2, 0.6]), ...sau(1700, ['light', 'night', 2600], ['focus', khung(A - 0.85, 0.94, -0.8, 4.2, 6)]), ...sau(2600, ['call', 'dat', { ngu: { deo: 1, bedeo: 1 }, ngoi: { deoem: 'khoanh', bedeo: 1, deo: 1 } }], ['emit', 'zzz', { at: 'deo', d: [0.1, 0.8, 0.1] }, { loop: true, rate: 0.8, area: [0.03, 0.02, 0.02] }])] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: khung(A - 0.85, 0.94, -0.8, 4.2, 6), do: [['light', 'night', 600]], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: khung(A + 2.85, 0.40, 0.1, 1.22, 2), do: [['light', 'night', 600], ['stop', 'zzz'], ['call', 'dat', { ngoi: { bedeo: 1, deo: 1 } }], ['enter', V, [A + 2.85, 0.0], [A + 2.85, 3]], ['show', 'guong'], ['call', 'soirau'], noi(V, [A + 2.85, 3], 'gasp'), ...sau(1500, im(V, [A + 2.85, 3]), ['call', 'dat', { soi: 1 }], ['emit', 'sparkle', [A + 2.88, 0.30, 0.2], { ms: 3000, rate: 5, area: [0.05, 0.05, 0.02] }]), ...sau(4200, ['call', 'dat', { soi: 0 }], im(V, [A + 2.85, 3], 'cheer'))] },
      ] },
  ],
};
Object.assign(calls, {
  xanh4(ctx) { const st = bay(ctx); st.can.xanh = 4; st.den.x = 4; if (ctx.now) st.ve.xanh = 4; calls.ria(ctx, 0); calls.tuoi(ctx, 4, 700); },
  vang6(ctx) { const st = bay(ctx); st.thu_ = null; st.can.vang = 6; st.den.v = 6; if (ctx.now) st.ve.vang = 6; calls.vuathuong(ctx); },
});
