// Chương 12 · Tiệc Ghế Âm Nhạc.  a: nhà kính tiệc bóng bay, bục trống (x -12) · b: sân nhảy ba vòng đèn, thềm khán giả, góc rèm (x 0) · c: bếp bánh vòng, hai bàn tròn (x 12)
// Mười hai cái ghế là nhân vật thật: chạy bằng bốn chân, khựng, ngồi phịch, thở, nắm tay nhau thành vòng theo nhịp trống, kéo áo Vua, cuối cùng ngồi lên lưng cả bọn. Mơ ngủ suốt trên ghế số 0.
import { TAY_NGHE as T } from '../shared/tay-nghe.js?v=1';
let tieng = () => {}; if (typeof document !== 'undefined') import('../shared/tro-moi.js?v=1').then((m) => { tieng = m.tieng; }).catch(() => {});      // tiếng trống dùng chung; công cụ chạy ngoài trình duyệt thì thôi
const A = -12, B = 0, C = 12, V = 'deoem', D2R = Math.PI / 180, N = 12;
const khung = (x, y, z, dist, pitch = 5, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 41, up: up ?? 0.06 });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true];
const im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const DOI = ['call', 'doi', 'vuongmien', V], muot = (t) => t * t * (3 - 2 * t), kep = (t, a = 0, b = 1) => Math.max(a, Math.min(b, t));
const zzz = (at, d = [0.12, 0.35, 0.1], rate = 1.1) => ['emit', 'zzz', { at, d }, { loop: true, rate, area: [0.03, 0.02, 0.02] }];

// ═════════════ ĐỘI HÌNH: mỗi đội hình là mười hai chỗ đứng [x, z, hướng], tính sẵn ghế nào vào chỗ nào sao cho đường chạy không cắt nhau
const RV = { 2: 0, 3: 0.38, 4: 0.44, 5: 0.52, 6: 0.62 };
const vong = (cx, cz, n, k, a0 = 0, trong = false, r = RV[n]) => Array.from({ length: n }, (_, i) => { const a = (a0 + 360 * i / n) * D2R; return { x: cx + r * Math.sin(a), z: cz + r * Math.cos(a), yaw: a / D2R + (trong ? 180 : 0), vt: n, k, c: [cx, cz], r, a }; });
const cho = (x, z, yaw = 0, k = 0) => ({ x, z, yaw, vt: 0, k });
const xep = (truoc, moi, buoc = {}) => {   // buoc: { ghế: chỗ }: ghế nào bắt buộc vào chỗ nào
  const O = moi.map((_, i) => i), co = new Set(Object.values(buoc)), con = O.filter((s) => !co.has(s)), P = O.map((i) => (buoc[i] !== undefined ? buoc[i] : con.shift())), d = (i, s) => (truoc[i].x - moi[s].x) ** 2 + (truoc[i].z - moi[s].z) ** 2;
  for (let doi = true, v = 0; doi && v < 60; v++) { doi = false; for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) if (buoc[i] === undefined && buoc[j] === undefined && d(i, P[j]) + d(j, P[i]) < d(i, P[i]) + d(j, P[j]) - 1e-9) { [P[i], P[j]] = [P[j], P[i]]; doi = true; } }
  return P.map((s) => ({ ...moi[s], o: s }));
};
const ZB = -0.92, DEN = [B - 1.90, B - 0.45, B + 1.00], TOI = [B - 3.42, -1.02], H = {};
H.t0 = [cho(A - 4.35, -0.80, 90), ...[-2.35, -1.75, -1.15, -0.55, 0.05, 0.65].map((x, i) => cho(A + x, -1.42, 8 - i * 3)), ...[-2.05, -1.45, -0.85, -0.25, 0.35].map((x, i) => cho(A + x, -2.05, 8 - i * 3))];
H.t0b = H.t0.map((s, i) => (i ? s : cho(A - 0.30, -0.78, 12)));
H.t1 = xep(H.t0b, [cho(A + 3.9, -0.2, 90), cho(A - 1.55, -0.40, -30), cho(A - 3.5, -1.3, -60), cho(A - 2.6, -1.6, 30), cho(A - 1.4, -2.3, 140), cho(A - 0.5, -1.5, -80), cho(A + 0.35, -2.3, 60), cho(A + 0.9, -1.3, 100), cho(A - 0.2, -0.75, 80), cho(A + 1.35, -2.3, 20), cho(A - 1.15, -1.25, 200), cho(A - 3.6, -0.55, 60)], { 0: 0, 1: 1 });
H.t2 = xep(H.t1, Array.from({ length: N }, (_, i) => cho(A + 5.0 + (i % 6) * 0.72, 0.05 + 0.62 * Math.floor(i / 6), 90)));
H.s2 = xep(H.t2, [[-0.02, -0.35], [-4.0, -0.4], [-4.0, -1.0], [-3.4, -0.7], [-3.4, -1.3], [-1.75, -0.35], [-1.75, -0.9], [-1.75, -1.45], [-0.02, -0.9], [-0.02, -1.45], [1.6, -0.95], [1.6, -1.5]].map(([x, z], i) => cho(B + x, z, (i * 37) % 50 - 25)), { 0: 0 });      // chừa ba lối cho Dẻo, Cốm, Bé Dẻo chạy lên thềm
H.r3 = xep(H.s2, [...DEN.flatMap((x, k) => vong(x, ZB, 3, k, 0)), ...vong(TOI[0], TOI[1], 3, 3, 0)], { 0: 6 });
H.r3b = H.r3.map((s) => (s.k === 3 ? { ...cho([B - 5.1, B - 4.55, B - 4.75][s.o % 3], [-0.95, -0.35, -1.5][s.o % 3], [40, 60, 30][s.o % 3]), k: 3, o: s.o } : s));
H.r5 = xep(H.r3b, [...vong(DEN[0], ZB, 5, 0, 0), ...vong(DEN[2], ZB, 5, 1, 0), cho(B - 0.68, -0.62, -18, 2), cho(B - 0.22, -0.62, 18, 2)], { 0: 0 });
H.r4 = xep(H.r5, DEN.flatMap((x, k) => vong(x, ZB, 4, k, 0)), { 0: 4 });
const DOIX = [0, 1, 2, 3, 4, 5].map((k) => B - 3.45 + k);
H.r2 = xep(H.r4, DOIX.flatMap((x, k) => [-0.185, 0.185].map((d) => ({ ...cho(x + d, ZB, 0, k), vt: 2 }))), { 0: 6 });
const BAN = [C - 1.60, C + 0.65], ZC = -0.78;
H.s4 = xep(H.r2, [...[-3.3, -2.5, -1.7, -0.5, 0.5, 1.3].map((x, i) => cho(C + x, -0.02 - 0.1 * (i % 2), 10 - i * 5)), ...[-3.6, -2.7, -1.75, -0.35, 0.65, 1.7].map((x, i) => cho(C + x, -1.55, 10 - i * 5))].map((s, i) => (i === 3 ? cho(C - 0.45, -0.85, 0) : i === 2 ? cho(C - 1.75, -0.10, 5) : s)));
H.c3 = xep(H.s4, [...vong(BAN[0], ZC, 3, 0, 60, true, 0.56).map((s) => ({ ...s, vt: 0 })), ...vong(BAN[1], ZC, 3, 1, 60, true, 0.56).map((s) => ({ ...s, vt: 0 })), ...vong(C - 3.30, -1.10, 3, 2, 0), ...vong(C + 2.74, -1.25, 3, 3, 0)]);
H.c4 = xep(H.s4, [...vong(BAN[0], ZC, 4, 0, 45, true, 0.56).map((s) => ({ ...s, vt: 0 })), ...vong(BAN[1], ZC, 4, 1, 45, true, 0.56).map((s) => ({ ...s, vt: 0 })), ...vong(C - 3.30, -1.10, 4, 2, 0)]);
H.c6 = xep(H.s4, BAN.flatMap((x, k) => vong(x, ZC, 6, k, 0, true)));
// ghế kéo áo Vua: ghế bên phải bàn hai; mười hai cái ghế trên sáu cái lưng
const KEO = H.c6.findIndex((s) => s.o === 7), VUA4 = [C + 1.86, -0.22], HANG = { com: C - 2.72, deo: C - 1.90, mo: C - 1.10, bedeo: C - 0.20, [V]: C + 0.68, op: C + 1.56 }, ZH = 0.24;
const LUNG = { com: [0.36, 0.245], deo: [0.34, 0.215], mo: [0.36, 0.255], bedeo: [0.30, 0.20], deoem: [0.21, 0.155], op: [0.36, 0.26] };   // [từ gót tới giữa lưng, cao]
H.lung = xep(H.c6, Object.entries(HANG).flatMap(([id, x]) => [-1, 1].map((s) => ({ ...cho(x + 0.195 * s, ZH + LUNG[id][0], 13 * s), id, s }))));
const VUNG = { a: [A - 4.0, A + 1.35, -2.45, 0.15], b: [B - 4.4, B + 1.75, -1.62, -0.12], c: [C - 3.95, C + 1.75, -1.72, 0.1] };   // ghế chạy loanh quanh trong khoảng này
const CHAN = [[A - 3.2, -2.42, 0.62], [A + 2.72, -1.55, 1.22], [A - 1.95, -2.78, 0.36], [B + 2.78, -0.5, 0.44], ...BAN.map((x) => [x, ZC, 0.50]), [C + 2.4, -0.35, 0.38], [C + 3.0, -0.35, 0.39], [C + 3.64, -0.35, 0.42], [C - 3.62, -2.05, 0.45], [C - 0.9, -2.6, 0.5], [C + 0.4, -2.6, 0.5]];

const goc = (n) => (n.__g0 ||= { p: n.getLocalPosition().clone(), s: n.getLocalScale().clone(), r: n.getLocalRotation().clone() });
let q1_ = null; const qe = (x, y, z) => (q1_ ||= new pc.Quat()).setFromEulerAngles(x, y, z), nga_ = (d) => ((d % 360) + 540) % 360 - 180;
const CHANG = ['l0', 'l1', 'l2', 'lm1', 'lm2', 'lj', 's0', 's1', 's2', 'd2', 'd3', 'd4', 'd5', 'd6'], NUT = ['than', ...CHANG, 'vt4', 'tayA', 'tayB', 'nham', 'ngac'];

// ═════════════ BỘ NÃO CỦA ĐÀN GHẾ
function bay(ctx) {
  const { world, cast } = ctx, st = world.__bay ||= { G: [], t: 0, goc: 0, xoay: 0, dong: 0, ngu: {}, ngoc: {}, ngoi: {}, danh: {}, gat: {}, mat: {}, mo: 0, rs: 7 }; if (st.chay) return st; st.chay = true; const app = pc.Application.getApplication();
  for (let i = 0; i < N; i++) { const s = H.t0[i]; st.G.push({ i, x: s.x, z: s.z, y: 0, yaw: s.yaw, v: 0, ph: i * 1.7, s, sp: 1.4, t: 0, xong: true, mat: '', tay: 0 }); }
  for (const m of ['deo', 'deoem', 'bedeo']) app.assets.loadFromUrl(`../shared/models/cast/v2/mat-deo/${m}-cham-mat.webp?v=1`, 'texture', (err, t) => { if (!err && t) { st.mat[m] = t.resource; t.resource.addressU = t.resource.addressV = pc.ADDRESS_CLAMP_TO_EDGE; } });
  app.on('update', (dt) => { let d = Math.min(0.3, dt); while (d > 1e-4) { const h = Math.min(0.034, d); buoc(ctx, st, h); d -= h; } ve(ctx, st); });
  const xoay = (b, x, y, z) => b && b.e.setLocalRotation(qe(x, y, z).clone().mul(b.bq));
  app.on('prerender', () => {
    veMo(ctx, st); const t = st.t;
    for (const [id, a] of Object.entries(cast.actors)) {
      const b = a.bones; if (!b || !a.wrap.enabled) continue;
      if (st.ngu[id]) { const m = a.__mat, k = st.mat[id]; if (m && k && m.diffuseMap !== k) { m.diffuseMap = k; m.opacityMap = k; m.update(); } if (!k && b.eyes) b.eyes.e.setLocalScale(b.eyes.bs[0], b.eyes.bs[1] * 0.12, b.eyes.bs[2]); }
      if (st.ngoi[id] || (id === 'mo' && st.mo === 'ghe')) { const l = 7 * Math.sin(t * 3.1); xoay(b.legA, -80 + l, 0, 0); xoay(b.legB, -80 - l, 0, 0); }
      const c = st.danh[id]; if (c) { const w = c.f ? t * c.f * Math.PI : 0, e = c.kieu === 'loan' ? 1 : c.kieu === 'em' ? 0.35 : 0.7, u = Math.max(0, Math.sin(w)), v = Math.max(0, -Math.sin(w)); const g = c.giu ? 0.4 : 1; xoay(b.armA, -62 - 70 * e * u * g, 0, 10 + (c.kieu === 'loan' ? 24 * u : 0)); xoay(b.armB, -62 - 70 * e * v * g, 0, -10 - (c.kieu === 'loan' ? 24 * v : 0)); }
      const g = st.gat[id]; let x = st.ngoc[id] || 0, z = 0; if (g) { const u = ((t + a.phase) % 3.4) / 3.4; x += g * (u < 0.78 ? muot(u / 0.78) : 1 - muot((u - 0.78) / 0.22)); z = Math.sin(t * 0.9) * 7; } if (x || z) xoay(b.head, x, 0, z);
    }
  });
  return st;
}
const nn = (st) => { st.rs = (st.rs * 16807) % 2147483647; return (st.rs % 10007) / 10007; };
function buoc(ctx, st, dt) {
  st.t += dt; const G = st.G, { cast } = ctx, im_ = st.t < st.dong; if (st.xoay && !im_) st.goc += st.xoay * dt; const day = [];
  for (const g of G) {
    g.v0 = [g.x, g.z]; if (g.nhay) { const n = g.nhay; n.t += dt; const u = kep(n.t / n.ms), p = n.den(); g.x = n.x + (p[0] - n.x) * u; g.z = n.z + (p[2] - n.z) * u; g.y = n.y + (p[1] - n.y) * u + Math.sin(Math.PI * u) * n.cao; g.yaw += nga_(p[3] - g.yaw) * Math.min(1, dt * 9); g.v = 0; if (n.t < 0) { g.x = n.x; g.z = n.z; g.y = n.y; } if (u >= 1) { g.nhay = null; g.bep = st.t; n.xong?.(); } continue; }
    if (g.gan) { const p = g.gan(); [g.x, g.y, g.z] = p; g.yaw = p[3]; g.v = 0; continue; }
    g.y = 0; if (im_) { g.v = 0; continue; } const s = g.s; let X = s.x, Z = s.z, W = s.yaw;
    if (g.lang) { const L = g.lang; L.t -= dt; if (!L.x || Math.hypot(L.x - g.x, L.z - g.z) < 0.15 || L.t < 0) { const b = VUNG[L.o]; for (let k = 0; k < 8; k++) { L.x = b[0] + (b[1] - b[0]) * nn(st); L.z = b[2] + (b[3] - b[2]) * nn(st); if (!CHAN.some((c) => Math.hypot(c[0] - L.x, c[1] - L.z) < c[2] + 0.1) && Math.hypot(L.x - g.x, L.z - g.z) > 0.9) break; } L.t = 3; } X = L.x; Z = L.z; }
    else if (s.c && g.xong && st.xoay) { const a = s.a + st.goc; X = s.c[0] + s.r * Math.sin(a); Z = s.c[1] + s.r * Math.cos(a); W = s.yaw + st.goc / D2R; g.x = X; g.z = Z; g.yaw = W; g.v = 0.45; continue; }
    const dx = X - g.x, dz = Z - g.z, d = Math.hypot(dx, dz); g.t += dt;
    if (d < 0.012 && !g.lang) { g.x = X; g.z = Z; g.v = 0; g.xong = true; let w = W; if (g.nhin) w += Math.sin(st.t * 2.4 + g.i * 1.9) * 46; g.yaw += nga_(w - g.yaw) * Math.min(1, dt * 9); continue; }
    g.xong = false; if (!g.lang && g.t > g.han && !Object.values(cast.actors).some((a) => a.wrap.enabled && a.visible !== false && !(a.spec.id === 'mo' && st.mo) && gan_(a.curX, a.curZ, g.x, g.z, X, Z) < (a.waypoints?.length ? 1.0 : 0.42))) { nhay(st, g, [X, 0, Z, W], 0.42, 0.45); continue; }
    const sp = Math.min(g.sp, d * 7 + 0.05), k = Math.min(1, sp * dt / d); g.x += dx * k; g.z += dz * k; day.push(g); g.dx = dx / d; g.dz = dz / d; g.v = sp; if (d > 0.12) g.yaw += nga_(Math.atan2(dx, dz) / D2R - g.yaw) * Math.min(1, dt * 10); else g.yaw += nga_(W - g.yaw) * Math.min(1, dt * 9);
  }
  // không ghế nào lồng vào ghế nào, vào người hay vào bàn
  const Ng = Object.values(cast.actors).filter((a) => a.wrap.enabled && a.visible !== false && !a.spec.hover && !(a.spec.id === 'mo' && st.mo));
  if (day.length) for (let l = 0; l < 3; l++) {
    for (const g of day) {
      for (const h of G) { if (h === g || h.gan || h.nhay) continue; const x = g.x - h.x, z = g.z - h.z, D = Math.hypot(x, z) || 1e-4, m = ((g.i === 0 || h.i === 0) && st.mo === 'ghe' ? 0.45 : 0.375) - D; if (m <= 0) continue; const di = !h.xong || h.lang, w = di ? 0.5 : 1, nx = x / D, nz = z / D, s = (nx * g.dz - nz * g.dx) >= 0 ? 1 : -1; g.x += nx * m * w - nz * m * 0.35 * -s; g.z += nz * m * w + nx * m * 0.35 * -s; if (di) { h.x -= nx * m * 0.5; h.z -= nz * m * 0.5; } }
      for (const c of CHAN) day_(g, c[0], c[1], c[2]);
    }
  }
  for (const g of G) { if (g.gan || g.nhay) continue; for (const a of Ng) { const M = (g.i === 0 && st.mo === 'ghe' ? 0.53 : 0.46) + (a.waypoints?.length ? 0.26 : g.xong ? 0 : 0.27), R = Math.min(M, Math.max(0.28, Math.hypot(g.s.x - a.curX, g.s.z - a.curZ) - 0.01)); if (day_(g, a.curX, a.curZ, g.lang || a.waypoints?.length ? M : R) && g.xong) { g.xong = false; g.t = 0; } const n = a.__dang?.to; if (n && n.r[0] > 60) for (const k of [0.35, 0.68]) { const X = a.curX + Math.sin(a.curYaw * D2R) * k, Z = a.curZ + Math.cos(a.curYaw * D2R) * k; day_(g, X, Z, g.lang ? 0.42 : Math.min(0.42, Math.hypot(g.s.x - X, g.s.z - Z) - 0.01)); } } }
}
function day_(g, x, z, R) { const dx = g.x - x, dz = g.z - z, D = Math.hypot(dx, dz) || 1e-4; if (D >= R) return false; const m = R - D, s = (dx * (g.dz || 0) - dz * (g.dx || 0)) >= 0 ? 1 : -1; g.x += dx / D * m + dz / D * m * 0.4 * s; g.z += dz / D * m - dx / D * m * 0.4 * s; return true; }
const gan_ = (x, z, ax, az, bx, bz) => { const dx = bx - ax, dz = bz - az, u = kep(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz || 1e-6)); return Math.hypot(ax + dx * u - x, az + dz * u - z); };
function nhay(st, g, den, ms = 0.5, cao = 0.4, tre = 0, xong = null) { g.gan = null; g.lang = null; g.nhay = { x: g.x, z: g.z, y: g.y, t: -tre, ms, cao, den: typeof den === 'function' ? den : () => den, xong: () => { g.x = g.nhay?.x ?? g.x; const p = typeof den === 'function' ? den() : den; g.x = p[0]; g.y = p[1]; g.z = p[2]; g.xong = true; xong?.(); } }; }
// vẽ mười hai cái ghế theo trạng thái
function ve(ctx, st) {
  const { world, cast } = ctx, t = st.t, im_ = t < st.dong, dem = {}, BO = [];
  for (const g of st.G) if (g.s.vt) dem[g.s.k] = (dem[g.s.k] || 0) + (g.xong && !g.nhay && !g.gan && !g.lang ? 1 : 0);
  for (const g of st.G) {
    const e = world.props[`g${g.i + 1}`]; if (!e?.__wrap) continue; if (!g.n) { const n = {}; for (const k of NUT) { n[k] = e.findByName(k); if (!n[k]) return; goc(n[k]); } g.n = n; }
    const chu = g.chu ? cast.actors[g.chu]?.wrap : g.i === 0 && st.mo === 'ghe' ? cast.actors.mo.wrap : world.root; if (e.parent !== chu) e.reparent(chu); e.enabled = true; e.__touched = true; e.setLocalScale(1, 1, 1);
    const v = im_ ? 0 : Math.min(1, g.v / 1.1), nh = st.nhon ? 0.55 : 1; if (!im_) g.ph += (0.35 + Math.min(1.6, g.v)) * 0.18 * (g.v > 0.02 ? 1 : 0) * (st.dtk || 1); const S = Math.sin(g.ph);
    let y = Math.abs(S) * 0.035 * v, rz = S * 7 * v * nh, rx = 0, sx = 1, sy = 1; const A_ = 40 * v * nh; const ngoi = g.ngoi;
    if (st.nhip && !g.nhay && !ngoi) { const u = Math.abs(Math.sin(t * st.nhip.f * Math.PI)); y += u * st.nhip.a; sy *= 1 + 0.10 * (u - 0.5) * st.nhip.a / 0.05; sx = 2 - sy; rz += Math.sin(t * st.nhip.f * Math.PI) * 3; }
    if (st.tho && !im_) { const u = Math.sin(t * 8.5 + g.i * 0.8); sy *= 1 + 0.075 * u; sx *= 1 - 0.045 * u; rx += 7 + 3 * u; }
    if (g.run) { rz += Math.sin(t * 47 + g.i) * 2.6; }
    if (g.nga) rz += g.nga;
    if (g.bep) { const u = (t - g.bep) / 0.6; if (u < 1) { const w = Math.exp(-u * 4) * Math.cos(u * 14) * 0.32; sy *= 1 - w; sx *= 1 + w * 0.6; } else g.bep = 0; }
    if (g.nhay && g.nhay.t > 0) { const u = kep(g.nhay.t / g.nhay.ms); sy *= 1 + 0.12 * Math.sin(Math.PI * u); }
    if (g.gu) { sy *= 1 + 0.03 * Math.sin(t * 2 + g.i); rx += 6; rz += Math.sin(t * 1.1 + g.i) * 3; }
    e.setPosition(g.x, g.y + y + 0.022 + (g.nen || 0), g.z); e.setRotation(qe(0, g.yaw, 0).clone().mul(new pc.Quat().setFromEulerAngles(rx, 0, rz))); e.setLocalScale(sx, sy, sx);
    const du = g.s.vt && dem[g.s.k] >= g.s.vt && !st.buong && g.xong && !g.nhay && !g.gan && !g.lang, q = S * A_ / 20;
    const the = ngoi ? `s${Math.round(1 + Math.sin(t * 3.6 + g.i * 1.3))}` : g.nhay && g.nhay.t > 0 ? 'lj' : im_ ? 'l1' : v > 0.05 ? (q > 1.4 ? 'l2' : q > 0.5 ? 'l1' : q > -0.5 ? 'l0' : q > -1.4 ? 'lm1' : 'lm2') : du ? `d${g.s.vt}` : 'l0'; for (const k of CHANG) g.n[k].enabled = k === the; g.n.vt4.enabled = Boolean(du && g.s.vt === 4 && the[0] === 'l');
    const ta = g.tay; g.n.tayA.enabled = Boolean(ta && ta !== 'keo' && ta !== 'chi'); g.n.tayB.enabled = Boolean(ta); if (ta) { const w = Math.sin(t * 7); const [a, b, k] = ta === 'keo' ? [0, 8 + w * 9, 1.0 + 0.10 * w] : ta === 'chi' ? [0, -58 + Math.abs(w) * 16, 1] : ta === 'gio' ? [-58 + w * 14, 58 + w * 14, 1] : [-28 - w * 8, 28 - w * 8, 1]; for (const [n, r] of [['tayA', a], ['tayB', b]]) { const m = g.n[n], o = goc(m); m.setLocalRotation(qe(ta === 'keo' ? 0 : 0, 0, r).clone().mul(o.r)); m.setLocalScale(o.s.x * k, o.s.y, o.s.z); } }
    const chop = (t + g.i * 0.71) % 3.7 > 3.58; const mat = im_ ? 'ngac' : g.mat || (st.tho && !g.tay ? (Math.sin(t * 8.5 + g.i * 0.8) > 0.2 ? 'nham' : '') : chop ? 'nham' : ''); g.n.nham.enabled = mat === 'nham'; g.n.ngac.enabled = mat === 'ngac';
    { const f = world.heightFn(g.x, g.z), c = kep(1 - (g.y + y - f) * 1.4, 0, 1); BO.push([g.x, f + 0.026, g.z, c > 0.3 && !g.chu ? 0.27 * c : 0]); }
  }
  veMo(ctx, st); veDia(ctx, st); veBong(ctx, st, BO);
}
// bóng của cả đàn là một mảnh lưới duy nhất, xếp lại mỗi khung hình (một lệnh vẽ thay cho mười hai)
function veBong(ctx, st, BO) {
  const { world, cast } = ctx, m0 = cast.actors.com?.shadow?.render?.meshInstances?.[0]?.material; if (!m0 || BO.length < N) return; let b = st.bong_;
  if (!b) { const mesh = new pc.Mesh(pc.Application.getApplication().graphicsDevice), uv = [], id = [], nm = []; for (let i = 0; i < N; i++) { uv.push(0, 0, 1, 0, 1, 1, 0, 1); id.push(i * 4, i * 4 + 2, i * 4 + 1, i * 4, i * 4 + 3, i * 4 + 2); for (let k = 0; k < 4; k++) nm.push(0, 1, 0); } const p = new Float32Array(N * 12); mesh.clear(true, false); mesh.setPositions(p); mesh.setNormals(nm); mesh.setUvs(0, uv); mesh.setIndices(id); mesh.update(pc.PRIMITIVE_TRIANGLES, false); const e = new pc.Entity('BongGhe'), mi = new pc.MeshInstance(mesh, m0); mi.cull = false; e.addComponent('render', { meshInstances: [mi], castShadows: false, receiveShadows: false }); world.root.addChild(e); b = st.bong_ = { mesh, p }; }
  let doi = 0; BO.forEach(([x, y, z, r], i) => { const q = [x - r, y, z - r, x + r, y, z - r, x + r, y, z + r, x - r, y, z + r]; doi = Math.max(doi, Math.abs(b.p[i * 12] - q[0]), Math.abs(b.p[i * 12 + 6] - q[6]), Math.abs(b.p[i * 12 + 2] - q[2]), Math.abs(b.p[i * 12 + 8] - q[8])); b.p.set(q, i * 12); }); if (doi > 1e-5) b.doi = 1; if (!b.doi) return; b.doi = 0;      // ghế đứng yên thì bóng khỏi nạp lại
  b.mesh.setPositions(b.p); b.mesh.update(pc.PRIMITIVE_TRIANGLES, false);
}
const BONG = (cast) => cast.actors.com.shadow.getLocalScale().x;
// Mơ ngủ: ngồi trên ghế 0, bay trên tay Dẻo, hay nằm vắt trên tay Dẻo
function veMo(ctx, st) {
  const a = ctx.cast.actors.mo; if (!st.mo || !a?.wrap.enabled) return; let p, yaw = 0, rz = 0;
  if (st.mo === 'ghe') { const g = st.G[0], S = Math.sin(g.ph), v = Math.min(1, g.v / 1.1), f = 0.015; p = [g.x + Math.sin(g.yaw * D2R) * f, g.y + 0.155 + Math.abs(S) * 0.035 * v + (st.nhip ? Math.abs(Math.sin(st.t * st.nhip.f * Math.PI)) * st.nhip.a : 0), g.z + Math.cos(g.yaw * D2R) * f]; yaw = g.yaw; rz = S * 9 * v + Math.sin(st.t * 1.3) * 5; }
  if (st.mo === 'bay') { p = st.mop.p; yaw = 0; rz = st.mop.rz; }
  if (st.mo === 'be') { const d = ctx.cast.actors.deo, n = (st.nghieng || 0) * D2R, X = -0.44, Y = 0.25 + 0.015 * Math.sin(st.t * 2); p = [d.curX + X * Math.cos(n) - Y * Math.sin(n), X * Math.sin(n) + Y * Math.cos(n) + d.groundY, d.curZ + 0.27]; rz = -88 + (st.nghieng || 0); }
  a.ignoreCollisions = true; if (st.mo !== 'ghe') { const d = ctx.cast.actors.deo; d.ignoreCollisions = true; d.crowdAside = performance.now() + 4000; } a.__put = true; a.waypoints = []; a.curX = p[0]; a.curZ = p[2]; a.curY = a.__cao = p[1]; if (!a.__san) { a.__san = a.heightFn; a.heightFn = () => a.__cao; } a.curYaw = a.goalYaw = yaw; a.wrap.setLocalPosition(...p); a.holder.setLocalPosition(0, 0, 0); a.holder.setLocalScale(1, 1, 1); a.holder.setLocalEulerAngles(0, 0, rz); a.holder.rotate(0, 0, 0); a.holder.setLocalRotation(new pc.Quat().setFromEulerAngles(0, yaw, 0).mul(new pc.Quat().setFromEulerAngles(0, 0, rz))); if (a.shadow) a.shadow.enabled = false;
}
// cái chũm chọe úp lên đầu Vua, lắc lư
function veDia(ctx, st) { const e = ctx.world.props.chumchoe, d = e?.__wrap && e.findByName('dia'); if (!d || !st.dia) return; const h = ctx.cast.actors[V].bones?.head?.e; if (!h) return; const p = h.getPosition(); d.setPosition(p.x, p.y + 0.332, p.z + 0.01); d.setEulerAngles(Math.sin(st.t * 9) * 7, st.t * 40, Math.cos(st.t * 9) * 7); }

const den = (a, dx, y, dz, yaw) => () => { const c = Math.cos(a.curYaw * D2R), s = Math.sin(a.curYaw * D2R); return [a.curX + dx * c + dz * s, y, a.curZ - dx * s + dz * c, yaw + a.curYaw * 0.35]; };
const calls = {
  // đội hình `ten`; o: { sp, vong: k (chỉ nhóm k), lang: true (chưa vào chỗ, còn chạy loanh quanh) }
  hinh(ctx, ten, o = {}) {
    const st = bay(ctx), F = H[ten]; if (ctx.now && st.sang?.ten === ten && performance.now() - st.sang.t < 9000) { st.sang = null; return; } if (!ctx.now && st.xoay) { for (const g of st.G) g.xong = false; } if (o.k === undefined) { st.xoay = 0; st.goc = 0; st.buong = 0; }
    for (const g of st.G) { if (o.k !== undefined && F[g.i].k !== o.k) continue; if (o.tru?.includes(g.i)) continue; const s = F[g.i], cu = g.chu; Object.assign(g, { s, lang: o.lang ? { o: o.lang, t: 0 } : null, sp: (o.sp || 1.7) * (1 + 0.05 * (g.i % 3)), t: 0, nhin: 0, run: 0, ngoi: 0, tay: 0, mat: '', gu: 0, nga: 0, xoac: 0, chu: null, nen: 0 }); g.han = Math.hypot(s.x - g.x, s.z - g.z) / g.sp * 1.25 + 1.3;
      if (ctx.now) { Object.assign(g, { x: s.x, z: s.z, y: 0, yaw: s.yaw, gan: null, nhay: null, v: 0, xong: true, bep: 0 }); if (g.lang) { g.lang.x = s.x; g.lang.z = s.z; g.lang.t = 0.6 + g.i * 0.1; } } else { if (g.gan || g.y > 0.05 || cu) { g.gan = null; nhay(st, g, [g.x + (s.x - g.x) * 0.25, 0, g.z + 0.35, s.yaw], 0.4, 0.2, 0, () => { g.xong = false; g.t = 0; }); } g.xong = false; } }
  },
  didoi(ctx, ten, sp, lang) { calls.hinh(ctx, ten, { sp }); bay(ctx).sang = { ten, t: performance.now() }; },
  nhac(ctx, f = 0, a = 0.05) { bay(ctx).nhip = f ? { f, a } : null; },
  xoayv(ctx, w = 0, dau) { const st = bay(ctx); if (dau !== undefined) st.goc = dau * D2R; st.xoay = w; },
  nhon(ctx, on = 1) { bay(ctx).nhon = on; },
  thog(ctx, on = 1) { bay(ctx).tho = on; },
  buong(ctx, on = 1) { bay(ctx).buong = on; },
  dat(ctx, i, o) { Object.assign(bay(ctx).G[i], o); },
  datk(ctx, k, o) { for (const g of bay(ctx).G) if (g.s.k === k) Object.assign(g, o); },
  toi(ctx, i, x, z, yaw = 0, sp = 1.5) { const st = bay(ctx), g = st.G[i]; g.lang = null; g.gan = null; g.s = { ...cho(x, z, yaw), k: 99 }; g.sp = sp; g.t = 0; g.han = Math.hypot(x - g.x, z - g.z) / sp * 1.3 + 1.2; g.xong = false; if (ctx.now) Object.assign(g, { x, z, y: 0, yaw, xong: true, v: 0, nhay: null }); },
  // nhảy phịch lên người: `f` cho biết chỗ ngồi [x,y,z,yaw] theo người ấy
  len(ctx, i, id, o = {}) {
    const st = bay(ctx), g = st.G[i], a = ctx.cast.actors[id], p = o.dau ? () => { const h = a.bones.head.e.getPosition(); return [h.x, h.y + (o.y ?? 0.30) - 0.224, h.z, o.yaw || 0]; } : den(a, o.dx || 0, (o.y || 0.2) - 0.224, o.dz || 0.3, o.yaw || 0), xong = () => { g.gan = p; g.ngoi = 1; g.chu = id; if (!ctx.now) { ctx.run(['emit', 'dust', { at: id, d: [o.dx || 0, 0.05, (o.dz || 0.3) + 0.1] }, { n: 3 }]); for (const c of o.then || []) ctx.run(c); } };
    g.lang = null; g.tay = 0; if (ctx.now) { g.nhay = null; const q = p(); Object.assign(g, { x: q[0], y: q[1], z: q[2], yaw: q[3], v: 0 }); xong(); return; } nhay(st, g, p, o.ms || 0.62, o.cao || 0.55, o.tre || 0, xong);
  },
  // khựng: cả đàn đứng tim, mắt tròn, rồi cùng ngoảnh về phía Vua
  khung(ctx, ms = 1100) { const st = bay(ctx); st.nhip = null; if (ctx.now) { st.dong = 0; return; } st.dong = st.t + ms / 1000; },
  ngoanh(ctx, x, z) { if (ctx.now) return; const st = bay(ctx); for (const g of st.G) { g.lang = null; g.s = { ...cho(g.x, g.z, Math.atan2(x - g.x, z - g.z) / D2R), k: 98 }; g.xong = false; g.t = 0; g.han = 9; g.mat = 'ngac'; } },
  loan(ctx, o, sp = 2.2, tru = []) { const st = bay(ctx); for (const g of st.G) { if (tru.includes(g.i)) continue; g.lang = { o, t: 0 }; g.sp = sp * (0.85 + 0.05 * (g.i % 6)); g.mat = g.i % 2 ? 'ngac' : ''; g.xong = false; g.v = sp; } },
  // người: ngủ, ngóc đầu, ngồi, nằm sấp, gõ trống
  ngu(ctx, id, on = 1) { bay(ctx).ngu[id] = on; },
  gat(ctx, id, deg = 26) { bay(ctx).gat[id] = deg; },
  ngoi(ctx, id, on = 1) { bay(ctx).ngoi[id] = on; },
  nam(ctx, id, on = 1, ms = 420, dau) { const st = bay(ctx); st.ngoc[id] = on ? dau ?? { com: -72, mo: -80, op: -54, deo: -62, bedeo: -62, deoem: -62 }[id] : 0; ctx.run(['dang', id, on ? { s: [1, 1, 1], r: [84, 0, 0], y: { com: 0.12, mo: 0.13, op: 0.14, deo: 0.08, bedeo: 0.08, deoem: 0.06 }[id] } : null, ms], ctx.now); },
  mo(ctx, k = 0) { const st = bay(ctx); st.mo = k; st.nghieng = 0; { const a = ctx.cast.actors.mo; if (!k && a.__san) { a.heightFn = a.__san; a.__san = null; } } if (!k) { const a = ctx.cast.actors.mo; a.holder.setLocalPosition(0, 0, 0); if (a.shadow) a.shadow.enabled = true; } },
  danh(ctx, id, f = 0, kieu = 'deu', o = {}) { const st = bay(ctx), k = f ? { f, kieu, ...o } : o.cam ? { f: 0, kieu: 'deu' } : null; for (const i of Object.keys(st.danh)) if (i !== id) st.danh[i] = null; st.danh[id] = k; const L = { op: 0.20, [V]: 0.105 }[id] || 0.15; for (const [d, b] of [['dui1', 'armA'], ['dui2', 'armB']]) { if (k) T.gan(ctx, d, id, b, [0, -L, 0.015], [150, 0, 0], id === V ? 0.85 : 1); else ctx.world.props[d].enabled = false; } if (ctx.now || !f) { st.nhun_ = 0; return; } const me = st.nhun_ = {}, key = o.trong || 'trong'; let n0 = -1; ctx.world.tween(o.ms || 60000, (q) => { if (st.nhun_ !== me) return; const w = Math.floor(st.t * f); if (w !== n0) { n0 = w; const M = o.nhip || 3, manh = w % M === 0; calls.trongnay(ctx, key, manh ? 0.16 : 0.07); if (!o.cam_) tieng(manh ? 'tung' : 'cac'); } if (q >= 1) { calls.trongnay(ctx, key, 0); } }); },
  trongnay(ctx, key, k) { const w = ctx.world.props[key]?.__wrap; if (!w || ctx.now) return; const s0 = w.__s0 ||= w.getLocalScale().x, me = w.__nay = {}; ctx.world.tween(230, (u) => { if (w.__nay !== me) return; const f = Math.sin(Math.PI * u) * k; w.setLocalScale(s0 * (1 + f * 0.6), s0 * (1 - f), s0 * (1 + f * 0.6)); }); },
  chu(ctx, key, p, ms = 1100, co = 1, xoay = 0) { const e = ctx.world.props[key]; if (ctx.now) { e.enabled = false; return; } e.enabled = true; e.__touched = true; const me = e.__anim = {}; ctx.world.tween(ms, (k) => { if (e.__anim !== me) return; const u = k * ms / 1000, s = co * (u < 0.35 ? 1.25 * Math.sin(Math.min(1, u / 0.22) * Math.PI / 2) * (u < 0.22 ? 1 : 1 - (u - 0.22) * 1.5) : 1 + 0.03 * Math.sin(u * 30)) * (k > 0.86 ? (1 - k) / 0.14 : 1); e.setPosition(p[0], p[1] + 0.10 * k, p[2]); e.setLocalEulerAngles(-6, 0, xoay + Math.sin(u * 22) * 4 * (1 - k)); e.setLocalScale(Math.max(0.01, s), Math.max(0.01, s), Math.max(0.01, s)); if (k >= 1) e.enabled = false; }); },
  // chũm chọe bật khỏi giá, úp lên đầu Vua
  dia(ctx, on = 1) { const st = bay(ctx), e = ctx.world.props.chumchoe, d = e.findByName('dia'); if (!d) return; const o = goc(d); d.__anim = null; if (!on) { const bay_ = st.dia && !ctx.now, p1 = d.getPosition().clone(); st.dia = 0; d.setLocalPosition(o.p); d.setLocalRotation(o.r); if (bay_) { const p2 = d.getPosition().clone(), me = d.__anim = {}; ctx.world.tween(620, (k) => { if (d.__anim !== me) return; if (k >= 1) { d.setLocalPosition(o.p); d.setLocalRotation(o.r); tieng('keng'); return; } d.setPosition(p1.x + (p2.x - p1.x) * k, p1.y + (p2.y - p1.y) * k + Math.sin(Math.PI * k) * 0.35, p1.z + (p2.z - p1.z) * k); d.setEulerAngles(0, 0, -360 * k); }); } return; } if (ctx.now || st.dia) { st.dia = 1; return; } st.dia = 0; d.setLocalPosition(o.p); d.setLocalRotation(o.r); const p0 = d.getPosition().clone(), me = d.__anim = {}; ctx.world.tween(1150, (k) => { if (d.__anim !== me) return; const h = ctx.cast.actors[V].bones.head.e.getPosition(), u = kep((k - 0.12) / 0.88); d.setPosition(p0.x + (h.x - p0.x) * u, p0.y + (h.y + 0.332 - p0.y) * u + Math.sin(Math.PI * u) * 0.55, p0.z + (h.z - p0.z) * u); d.setEulerAngles(u * 720, 0, Math.sin(k * 60) * 20 * (k < 0.12 ? 1 : 0)); if (k >= 1) { st.dia = 1; ctx.run(['nhun', V, 0.04, 1, 260]); ctx.run(['fx', { at: V, d: [0, 0.45, 0.1] }]); tieng('keng'); } }); },
  // mảng tối ở góc trái sân: một cái bóng to
  goctoi(ctx, on = 1) { const { world, cast } = ctx, st = bay(ctx); let b = st.toi_; if (!b) { b = st.toi_ = new pc.Entity('GocToi'); world.root.addChild(b); const cv = document.createElement('canvas'); cv.width = cv.height = 128; const g = cv.getContext('2d'), r = g.createRadialGradient(64, 64, 6, 64, 64, 63); r.addColorStop(0, 'rgba(255,255,255,.86)'); r.addColorStop(0.62, 'rgba(255,255,255,.76)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 128, 128); const tx = new pc.Texture(pc.Application.getApplication().graphicsDevice, { width: 128, height: 128, format: pc.PIXELFORMAT_RGBA8, mipmaps: false }); tx.setSource(cv); const m = cast.actors.com.shadow.render.meshInstances[0].material.clone(); m.opacityMap = tx; m.opacityMapChannel = 'a'; m.emissive = new pc.Color(0.10, 0.10, 0.27); m.update(); const c = cast.actors.com.shadow.clone(); b.addChild(c); c.enabled = true; c.setLocalPosition(0, 0, 0); c.setLocalScale(2.5, 1, 1.9); c.render.meshInstances[0].material = m; } b.enabled = Boolean(on); b.setPosition(TOI[0], 0.030, TOI[1]); },
  // ═════ Dẻo vươn tay qua ba đôi ghế, bế Mơ về
  vuon(ctx, on = 1) {
    const { world, cast, run, now } = ctx, st = bay(ctx), a = cast.actors.deo, P = ['ong1', 'ong2', 'gang1', 'gang2'].map((k) => world.props[k]), tat = () => P.forEach((e) => { e.enabled = false; e.reparent(world.root); }), me = st.vuon_ = {}; if (!on) { tat(); return; } if (now) { tat(); st.mo = 'be'; st.nghieng = 0; calls.goighe(ctx); return; }
    P.forEach((e) => { e.enabled = true; e.__touched = true; e.reparent(a.wrap); }); const g = st.G[0], x0 = g.x, z0 = g.z, S = (i) => [a.curX + 0.15, 0.47, a.curZ + (i ? 0.13 : -0.06)], E = [x0, 0.60, z0 + 0.02]; let k1 = 0;
    world.tween(5200, (k) => {
      if (st.vuon_ !== me) return; const t = k * 5.2, u = t < 0.5 ? 0.05 + 0.05 * Math.sin(t * 12) : t < 1.9 ? 0.05 + 0.95 * muot((t - 0.5) / 1.4) : t < 2.35 ? 1 : 1 - 0.93 * muot(kep((t - 2.35) / 2.5)), w = kep((t - 2.35) / 2.5), nang = muot(kep((t - 1.95) / 0.5));
      const hx = S(0)[0] + (E[0] - S(0)[0]) * u, hy = S(0)[1] + 0.05 + (E[1] - 0.52) * u + 0.42 * nang * Math.sin(Math.PI * kep(u)) + 0.30 * nang * u + (t < 1.9 ? 0.34 * Math.sin(Math.PI * u) : 0);
      for (const i of [0, 1]) { const s = S(i), h = [hx, hy, (z0 - 0.07) * u + s[2] * (1 - u) + (i ? 0.16 : -0.02) * u], dx = h[0] - s[0], dy = h[1] - s[1], dz = h[2] - s[2], L = Math.max(0.03, Math.hypot(dx, dy, dz)), q = huongLen(dx / L, dy / L, dz / L); P[i].setPosition(...s); P[i].setRotation(q); P[i].setLocalScale(1, L, 1); P[i + 2].setPosition(...h); P[i + 2].setRotation(q); }
      if (t > 1.95) { if (!k1) { k1 = 1; run(['fx', [x0, 0.7, z0 + 0.2]]); calls.goighe(ctx); } st.mo = 'bay'; const f = muot(w), rz = -88 * muot(kep((t - 2.1) / 1.2)), P1 = [a.curX - 0.44, 0.25, a.curZ + 0.27], p = [hx - 0.43 * Math.sin(-rz * D2R), hy - 0.45 * Math.cos(rz * D2R) - 0.08, h_(z0, P1[2], f)]; st.mop = { p: [p[0] + (P1[0] - p[0]) * f ** 6, p[1] + (P1[1] - p[1]) * f ** 6, p[2]], rz: rz + Math.sin(t * 5) * 4 * (1 - w) }; }
      if (k >= 1) { tat(); st.mo = 'be'; }
    });
  },
  goighe(ctx) { const g = bay(ctx).G[0], e = ctx.world.props.goi; ctx.run(['drop', 'mo'], true); e.enabled = true; e.__touched = true; e.__anim = null; if (e.parent !== ctx.world.root) e.reparent(ctx.world.root); e.setPosition(g.x, 0.33, g.z + 0.03); e.setLocalEulerAngles(-60, 0, 0); e.setLocalScale(0.85, 0.85, 0.85); },
  // buồn ngủ quá: Dẻo gật gù rồi đổ người, Cốm chạy lại đỡ
  donga(ctx) { const { world, cast, run, now } = ctx, st = bay(ctx), a = cast.actors.deo, me = st.nga_ = {}; if (now) { st.nghieng = 0; run(['dang', 'deo', null, 0], true); return; } world.tween(7600, (k) => { if (st.nga_ !== me || st.mo !== 'be') return; const t = k * 7.6; let r = Math.sin(t * 1.7) * 7 * Math.min(1, t / 1.2); if (t > 4.3) { const u = kep((t - 4.3) / 0.75); r = r * (1 - u) + 23 * u * u; } if (t > 5.05) r = 23 + 3 * Math.exp(-(t - 5.05) * 3) * Math.cos((t - 5.05) * 13); st.nghieng = r; const d = { s: [1, 1, 1], r: [0, 0, r], y: 0 }; a.__dang = { from: d, to: d, t0: -1e9, ms: 1 }; if (t > 1.5 && t < 4.6) st.ngu.deo = 1; else st.ngu.deo = 0; }); },
  // rèm: nhip 1 = có chân nhịp sau rèm; run = run run; ngón chân cái thò ra, vẫy, thụt vào
  rem(ctx, viec = 0, key = 'rem') {
    const { world, now } = ctx, e = world.props[key], va = e.findByName('vaiA'), vb = e.findByName('vaiB'), ng = e.findByName('ngon'); if (!va) return; const L = [va, vb, ng], O = L.map(goc), me = e.__rem = {}, ve0 = () => { L.forEach((n, i) => { n.setLocalPosition(O[i].p); n.setLocalRotation(O[i].r); n.setLocalScale(O[i].s); }); ng.enabled = false; }; ve0(); if (!viec || now) return;
    const x = (n, o, a, z = 0) => n.setLocalRotation(qe(a, 0, z).clone().mul(o.r));
    if (viec === 'nhip') world.tween(9000, (k) => { if (e.__rem !== me) return; const t = k * 9, w = t < 5.4 || t > 7.6 ? t * 1.6 : 0, i = Math.floor(w) % 2, u = Math.max(0, Math.sin((w % 1) * Math.PI * 1.6)); x(va, O[0], i ? 0 : -9 * u, 0); x(vb, O[1], i ? -9 * u : 0, 0); if (k >= 1) ve0(); });
    if (viec === 'run') world.tween(2600, (k) => { if (e.__rem !== me) return; const f = Math.sin(Math.PI * k), t = k * 2.6; x(va, O[0], Math.sin(t * 31) * 3 * f); x(vb, O[1], Math.sin(t * 29 + 1) * 3 * f); if (k >= 1) ve0(); });
    if (viec === 'ngon') world.tween(7200, (k) => {
      if (e.__rem !== me) return; const t = k * 7.2; if (t < 1.7) { const f = Math.min(1, t * 2); x(va, O[0], Math.sin(t * 34) * 3 * f); x(vb, O[1], Math.sin(t * 30 + 1) * 3 * f); return; }
      const ra = t < 2.7 ? 1 - Math.exp(-(t - 1.7) * 5) * Math.cos((t - 1.7) * 9) : t < 5.2 ? 1 : 1 - muot(kep((t - 5.2) / 0.28)), m = kep(ra), n = 1 - 0.24 * m; ng.enabled = ra > 0.02; va.setLocalScale(O[0].s.x * n, O[0].s.y, O[0].s.z); vb.setLocalScale(O[1].s.x * n, O[1].s.y, O[1].s.z); x(va, O[0], 0, -2 * m); x(vb, O[1], 0, 2 * m); ng.setLocalScale(O[2].s.x * 1.3, O[2].s.y * 1.3, O[2].s.z * 1.3); ng.setLocalPosition(O[2].p.x, O[2].p.y, O[2].p.z - 0.10 + 0.20 * ra); const vay = t > 2.6 && t < 5.2 ? Math.sin((t - 2.6) * 8.5) : 0; ng.setLocalRotation(qe(6 + 9 * Math.abs(vay), 0, 24 * vay).clone().mul(O[2].r)); if (k >= 1) ve0();
    });
  },
  // chọn nhịp sai: đàn ghế tụ theo nhịp ấy, vòng nào không có bàn thì ngơ ngác
  thu(ctx, n) {
    const { run, now, world } = ctx, st = bay(ctx); if (now) return; calls.hinh(ctx, n === 3 ? 'c3' : 'c4', { sp: 2.3 }); const key = `trong${n}`, luot = st.thu_ = {}; let i = 0; const go = () => { if (st.thu_ !== luot || i >= 12) return; calls.trongnay(ctx, key, i % n ? 0.08 : 0.18); tieng(i % n ? 'cac' : 'tung'); i++; ctx.later(190, go); }; go();
    ctx.later(1500, () => { if (st.thu_ !== luot) return; for (const g of st.G) if (g.s.k >= 2) { g.mat = 'ngac'; g.run = 1; } run(['pose', 'op', 'gasp', [C + 2, 1]]); const h = document.querySelector('.kb-panel .sort-prompt'); if (h) h.textContent = n === 3 ? '🥁 Bốn vòng, mà chỉ có hai bàn! Thử trống khác nhé!' : '🥁 Ba vòng, thừa một vòng không có bàn! Thử trống khác nhé!'; });
  },
  thu0(ctx) { bay(ctx).thu_ = null; for (const g of bay(ctx).G) { g.run = 0; g.mat = ''; } },
  // sáu cái lưng, mỗi lưng hai cái ghế
  lung(ctx) { for (const g of bay(ctx).G) { const s = H.lung[g.i], L = LUNG[s.id]; calls.len(ctx, g.i, s.id, { dx: 0.195 * s.s, dz: L[0], y: L[1], yaw: 13 * s.s, tre: 0.15 * s.o, ms: 0.7, cao: 0.62 }); } },
  ve_hang(ctx) { for (const [id, x] of Object.entries(HANG)) if (id !== 'mo') { const a = ctx.cast.actors[id]; if (a.waypoints?.length || Math.hypot(a.curX - x, a.curZ - ZH) > 0.05) ctx.run(['enter', id, [x, ZH], [x, 3]], ctx.now); calls.nam(ctx, id, 1, 460); } },
  // Mơ nằm sấp ngủ, gối kê dưới má
  monam(ctx) { const { run, cast, now } = ctx, x = HANG.mo, a = cast.actors.mo; calls.mo(ctx, 0); if (a.waypoints?.length || Math.hypot(a.curX - x, a.curZ - ZH) > 0.05) run(['enter', 'mo', [x, ZH], [x, 3]], now); run(['drop', 'mo'], true); const e = ctx.world.props.goi; e.enabled = true; e.__touched = true; if (e.parent !== ctx.world.root) e.reparent(ctx.world.root); e.setLocalScale(1, 1, 1); run(['put', 'goi', [x, 0.05, ZH + 0.76], [0, 0, 0], 0], true); calls.nam(ctx, 'mo', 1, 420, -80); },
  xuong(ctx, id, ds) { const st = bay(ctx); let i = 0; for (const g of st.G) if (g.chu === id) { const s = H.lung[g.i], [x, z, yaw] = ds[i++]; g.gan = null; g.ngoi = 0; g.chu = null; g.s = { ...cho(x, z, yaw), k: 97 }; if (ctx.now) Object.assign(g, { x, z, y: 0, yaw, xong: true, nhay: null }); else nhay(st, g, [x, 0, z, yaw], 0.55, 0.4, 0.1 * i); } },
  guhet(ctx, on = 1) { for (const g of bay(ctx).G) { g.gu = on; g.mat = on ? 'nham' : ''; } },
  phan(ctx, het = 0) { const e = ctx.world.props.phan; e.enabled = true; e.__touched = true; const b = e.findByName('banh'), v = e.findByName('vun'); if (b) b.enabled = !het; if (v) v.enabled = Boolean(het); },
  sach(ctx) { const st = bay(ctx); for (const k of ['ngu', 'ngoc', 'ngoi', 'danh', 'gat']) st[k] = {}; st.nhip = null; st.tho = 0; st.nhon = 0; st.dong = 0; st.dia = 0; calls.mo(ctx, 0); st.nghieng = 0; st.buong = 0; st.thu_ = null; st.nhun_ = 0; st.vuon_ = null; for (const k of ['dui1', 'dui2', 'ong1', 'ong2', 'gang1', 'gang2']) ctx.world.props[k].enabled = false; for (const g of st.G) { g.gan = null; g.chu = null; } if (st.toi_) st.toi_.enabled = false; st.ngu.mo = 1; st.gat.mo = 26; },
};
const h_ = (a, b, k) => a + (b - a) * k;
function huongLen(x, y, z) { const q = new pc.Quat(); const c = y; if (c < -0.9999) return q.setFromEulerAngles(180, 0, 0); q.x = z; q.y = 0; q.z = -x; q.w = 1 + c; return q.normalize(); }

const HAT = ['hide', 'goi'];
const nhieu = (ten, n, o) => Object.fromEntries(Array.from({ length: n }, (_, i) => [`${ten}${i + 1}`, { model: ten, hidden: true, ...o }]));
const GHE = Object.fromEntries(H.t0.map((s, i) => [`g${i + 1}`, { model: `ghe${[1, 2, 3][(i * 2 + Math.floor(i / 3)) % 3]}`, at: [s.x, 0, s.z], first: true, off: ['l1', 'l2', 'lm1', 'lm2', 'lj', 's0', 's1', 's2', 'd2', 'd3', 'd4', 'd5', 'd6', 'vt4', 'tayA', 'tayB', 'nham', 'ngac'] }]));
const OM = [['show', 'goi'], ['hold', 'mo', 'goi', { offset: [0, -0.125, 0.20] }]];      // Mơ ngồi cao hơn sàn một mặt ghế, nên gối hạ xuống bấy nhiêu
const TB = { at: 'trongb', d: [0, 0.30, 0] };

export const CHAPTER_SCRIPT = {
  n: 12, id: 'cuuchia-ch12', v: 1, icon: '🪑', calls, away: ['sao'],
  cast: ['mo', 'op'],
  props: {
    ...GHE, vuongmien: { at: [A + 1.9, 0.5, -0.3], hidden: true, first: true, off: ['to', 'gap'], hold: { socket: 'FRONT', offset: [0, 0, 0.17] } }, goi: { at: [A - 4.3, 0.3, -0.8], hidden: true, first: true, hold: { socket: 'FRONT', offset: [0, 0.03, 0.20] } },
    trong: { zone: 'a', at: [A + 2.72, 0.115, -1.32] }, chumchoe: { zone: 'a', at: [A + 2.02, 0.115, -2.02] }, trongb: { model: 'trong', zone: 'b', at: [B + 2.75, 0.02, -0.46] },
    ...nhieu('dui', 2, { at: [A + 2.7, 0.5, -1.2], first: true }), ...nhieu('ong', 2, { model: 'taydeo', at: [B - 4, 0.5, -0.9] }), ...nhieu('gang', 2, { at: [B - 4, 0.5, -0.9] }),
    tung: { at: [A + 2.2, 1.5, -1], hidden: true, first: true }, cac: { at: [A + 2.2, 1.5, -1], hidden: true, first: true }, beng: { at: [A + 2.2, 1.5, -1], hidden: true, first: true }, xoang: { at: [A + 2.2, 1.5, -1], hidden: true, first: true },
    rem: { zone: 'b', at: [B + 4.32, 0.02, -1.42], off: ['ngon'] }, rem2: { model: 'rem', zone: 'c', at: [C + 4.95, 0.02, -1.42], off: ['ngon'] },
    trong3: { zone: 'c', at: [C + 2.40, 0.02, -0.35] }, trong4: { zone: 'c', at: [C + 3.00, 0.02, -0.35] }, trong6: { zone: 'c', at: [C + 3.64, 0.02, -0.35] }, phan: { zone: 'c', at: [C + 5.22, 0.02, -0.86], hidden: true, off: ['vun'] },
  },
  dress: [],
  scenes: [
    // ═════ Trang 1 · nhà kính tiệc bóng bay
    { zone: 'a', light: 'day', title: 'Cái ghế biết chạy',
      camera: { target: [A + 0.1, 1.16, -1.3], yaw: 0, pitch: 5, dist: 6.0, fov: 41 }, close: { target: [A + 0.4, 0.80, -1.1], yaw: 0, pitch: 6, dist: 4.2, fov: 41 },
      startActors: { deo: { x: A - 2.35, z: -0.10, yaw: 25 }, mo: { x: A - 4.35, z: -0.8, yaw: 90 }, com: { x: A + 0.95, z: -0.12, yaw: -30 }, bedeo: { x: A + 4.22, z: -0.72, yaw: -35 }, deoem: { x: A + 2.12, z: -0.18, yaw: -20 }, op: { x: A + 2.72, z: -1.95, yaw: 0 } },
      setup: [['call', 'sach'], DOI, ...OM, ['call', 'hinh', 't0'], ['call', 'mo', 'ghe'], ['call', 'dia', 0], ['call', 'phan', 0], ['hide', 'phan']],
      cham: [],
      beats: [
        { goc: 't1.l1', focus: khung(A - 0.9, 0.86, -1.1, 4.3, 5), do: [DOI, ['call', 'mo', 'ghe'], ['call', 'toi', 0, A - 0.30, -0.78, 60, 1.15], zzz('mo', [0.1, 0.55, 0.1]), im('com', [A - 1.5, 0.2]), im('deo', [A - 1.2, 0.8]), ...sau(2600, im('com', [A - 0.4, 0.6], 'gasp'), im('bedeo', [A - 0.2, 0.6], 'gasp'))] },
        { goc: 't1.l2', focus: khung(A + 0.20, 0.62, -0.6, 2.5, 4), do: [['call', 'hinh', 't0b', { sp: 1.2 }], noi('com', [A + 0.2, 0.6], 'wave'), ...sau(900, ['call', 'toi', 0, A - 1.25, -0.78, -60, 1.0]), ...sau(2100, ['call', 'toi', 0, A - 0.30, -0.78, 12, 1.0], noi('com', [A - 0.2, 0.2], 'pointAt'))] },
        { goc: 't1.l3', focus: khung(A - 0.30, 0.62, -0.75, 1.55, 4), do: [['call', 'hinh', 't0b', { sp: 1.2 }], noi('mo', [A - 0.3, 3]), im('com', [A - 0.3, 0]), ...sau(300, ['call', 'dat', 0, { bep: 1e-3 }]), ...sau(3000, ['call', 'dat', 0, { nga: 9 }], im('mo', [A - 0.3, 3])), ...sau(3700, ['call', 'dat', 0, { nga: 0 }])] },
        { goc: 't1.l4', focus: khung(A + 0.75, 0.86, -1.3, 4.35, 6), do: [['call', 'hinh', 't0b'], ['call', 'danh', 'op', 3, 'deu', { nhip: 3 }], noi('op', [A + 2.0, 2]), ['call', 'nhac', 1.5, 0.07], ['emit', 'notes', [A + 2.7, 0.75, -1.1], { ms: 5200, rate: 2.6, area: [0.3, 0.1, 0.1] }], im(V, [A + 0.6, 0]), im('com', [A - 0.2, 0], 'clap'), im('bedeo', [A - 0.2, 0], 'clap')] },
        { goc: 't1.l5', focus: khung(A + 2.42, 0.72, -1.1, 2.25, 5), do: [['call', 'nhac', 0], ['call', 'danh', 'op', 0], im('op', [A + 2.2, 0]), noi(V, [A + 2.0, 2], 'cheer'), ['nhun', V, 0.12, 2, 800], ...sau(1300, ['call', 'nhay', V, [A + 2.12, -1.20], [A + 2.6, 0.4], 640, 0.5, [['pose', V, 'cheer', [A + 2.6, 0.6], true], ['call', 'danh', V, 0, 'deu', { cam: 1 }]]]), ...sau(2700, im('op', [A + 2.2, 0], 'gasp'))] },
        { goc: 't1.l6', focus: khung(A + 2.50, 0.84, -1.2, 2.25, 5), do: [['enter', V, [A + 2.12, -1.20], [A + 2.7, -0.6]], DOI, ['call', 'danh', V, 6.5, 'loan', { nhip: 2 }], ['call', 'lac', V, { deg: 13, hz: 2.6, ms: 5600 }], im('op', [A + 2.2, 0.4], 'gasp'), im('com', [A + 1.6, -0.2], 'gasp'),
          ['call', 'chu', 'tung', [A + 1.92, 1.08, -0.80], 1000, 1.35, 9], ...sau(800, ['call', 'chu', 'cac', [A + 3.10, 1.12, -0.80], 900, 1.35, -8]), ...sau(1600, ['call', 'chu', 'beng', [A + 2.05, 1.20, -0.75], 1000, 1.35, 6]), ...sau(2500, ['call', 'chu', 'tung', [A + 3.05, 1.06, -0.75], 1100, 1.45, -10]), ...sau(3500, ['call', 'dia', 1], ['call', 'chu', 'xoang', [A + 2.62, 1.20, -0.70], 1900, 1.3, 3], ['call', 'nhac', 5, 0.03])] },
        { goc: 't1.l7', focus: khung(A + 0.05, 0.84, -1.2, 4.6, 8), do: [['call', 'hinh', 't0b', { sp: 3 }], ['call', 'dia', 1], ['call', 'danh', V, 0, 'deu', { cam: 1 }], im(V, [A + 0.6, 0.6]), ['call', 'khung', 1300], im('com', [A - 0.4, -1]), im('bedeo', [A - 0.4, -1]), im('deo', [A - 1.0, -1.4]), ...sau(1350, ['call', 'ngoanh', A + 2.12, -1.2]), ...sau(2400, ['call', 'loan', 'a', 2.5], ['emit', 'dust', [A - 0.8, 0.08, -1.2], { n: 14, area: [1.8, 0.02, 0.6] }], im('com', [A + 0.9, 2], 'gasp'), im('bedeo', [A + 1.4, 2], 'gasp'), im('deo', [A - 2.3, 2], 'gasp')), ...sau(4300, ['call', 'nam', 'deo', 1, 260], im('deo', [A - 1.65, 1.6])), ...sau(5200, ['call', 'dat', 1, { sp: 1.6 }])] },
        { goc: 't1.l8', focus: khung(A - 1.95, 0.46, -0.1, 2.15, 9), do: [['call', 'dia', 1], ['call', 'nam', 'deo', 1, 0], im('deo', [A - 1.65, 1.6]), ['call', 'loan', 'a', 1.9, [1]], ['call', 'toi', 1, A - 1.62, 0.06, -20, 1.7], ...sau(1300, ['call', 'dat', 1, { run: 1, mat: 'nham' }], ['emit', 'drops', [A - 1.62, 0.62, 0.1], { ms: 1300, rate: 8, area: [0.14, 0.03, 0.03] }]), ...sau(2500, ['call', 'dat', 1, { run: 0, mat: '' }], ['call', 'len', 1, 'deo', { dz: 0.36, y: 0.215, ms: 0.66, cao: 0.62, then: [['call', 'ngoc', 'deo', -46], ['call', 'dat', 1, { mat: 'nham' }], ['pose', 'deo', 'gasp', [A - 1.65, 1.6]]] }]), ...sau(4300, ['call', 'dat', 1, { mat: '' }])] },
        { goc: 't1.l9', focus: khung(A - 2.30, 0.36, 0.1, 1.50, 8), do: [['call', 'nam', 'deo', 1, 0], ['call', 'len', 1, 'deo', { dz: 0.36, y: 0.215, ms: 0.2, cao: 0.02 }], ['call', 'ngoc', 'deo', -62], noi('deo', [A - 1.65, 1.6])] },
        { goc: 't1.l10', focus: khung(A + 2.05, 0.66, -1.1, 1.75, 5), do: [['call', 'dia', 1], noi(V, [A + 1.7, 2]), ['call', 'danh', V, 0], ['call', 'lac', V, { deg: 5, hz: 1.2, ms: 2600 }], ...sau(2600, noi(V, [A + 1.9, 2], 'cheer'), ['call', 'dia', 0]), im('com', V)] },
        { goc: 't1.l11', focus: khung(A + 3.05, 0.86, -0.7, 4.3, 5), do: [['call', 'dia', 0], ['call', 'danh', V, 0], noi('op', [A + 4.2, 0.5], 'pointAt'), ['call', 'hinh', 't2', { sp: 2.7 }], ...sau(700, ['call', 'nam', 'deo', 0, 400], im('deo', [A + 3, 0.4])), im('com', [A + 4, 0.4], 'gasp'), im('bedeo', [A + 4, 0.4], 'gasp'), ['call', 'nhay', V, [A + 2.05, -0.28], [A + 4, 0.4], 560, 0.35]] },
      ] },
    // ═════ Trang 2 · sân nhảy ba vòng đèn
    { zone: 'b', light: 'golden', title: 'Ba vòng đèn, bốn vòng ghế', travelMs: 5400, leave: [['stop', 'zzz'], ['call', 'dia', 0], ['call', 'nam', 'deo', 0, 0], ['call', 'didoi', 's2', 3.4]],
      camera: { target: [B - 0.2, 1.22, -1.2], yaw: 0, pitch: 6, dist: 6.1, fov: 41 }, close: { target: [B - 0.4, 0.80, -1.0], yaw: 0, pitch: 9, dist: 4.9, fov: 41 },
      startActors: { deo: { x: B - 2.60, z: -2.42, yaw: 15 }, com: { x: B - 0.90, z: -2.42, yaw: 5 }, bedeo: { x: B + 0.90, z: -2.42, yaw: -5 }, deoem: { x: B + 2.20, z: -0.72, yaw: 10 }, op: { x: B + 3.48, z: -0.76, yaw: -20 }, mo: { x: B - 0.35, z: -0.35, yaw: 0 } },
      setup: [['call', 'sach'], DOI, ...OM, ['call', 'hinh', 's2'], ['call', 'mo', 'ghe'], ['call', 'rem', 0], ['call', 'goctoi', 1]],
      cham: [],
      beats: [
        { goc: 't2.l1', focus: khung(B + 2.62, 0.74, -0.7, 2.6, 6), do: [DOI, ['call', 'hinh', 's2', { lang: 'b', sp: 1.25 }], ['call', 'danh', 'op', 3, 'deu', { nhip: 3, trong: 'trongb', ms: 9000 }], noi('op', [B + 2.4, 2]), im(V, [B + 2.8, 0.2]), zzz('mo', [0.1, 0.55, 0.1]), ['emit', 'notes', [B + 2.8, 0.62, -0.4], { ms: 4200, rate: 2.4, area: [0.25, 0.08, 0.1] }]] },
        { goc: 't2.l2', focus: { ...khung(B - 0.25, 0.66, -0.9, 5.0, 14), doc: { target: [B + 0.28, 0.66, -0.9], dist: 4.1 } }, do: [['call', 'hinh', 's2', { lang: 'b', sp: 1.6 }], ['call', 'danh', 'op', 0, 'deu', { cam: 1 }], im('op', [B + 2.4, 1.5]), im(V, [B + 1.6, 0.8]), im('com', [B - 0.9, 0]), im('bedeo', [B + 0.8, 0])],
          interactive: { type: 'nhip', at: TB, vat: 'trongb', so: 12, nhom: 3, hint: '🥁 Gõ trống nhịp ba: một mạnh, hai nhẹ!', settleMs: 2600, eachNhom: [0, 1, 2, 3].map((k) => [['call', 'hinh', 'r3', { k, sp: 2.4 }]]), onDone: [['call', 'hinh', 'r3']] } },
        { goc: 't2.l3', focus: khung(B - 0.85, 0.70, -1.2, 4.6, 14), do: [['call', 'hinh', 'r3'], noi('bedeo', [B + 0.6, 1], 'cheer'), ...sau(600, ['call', 'nhac', 1.6, 0.06]), im('com', [B - 0.9, 0], 'clap')] },
        { goc: 't2.l4', focus: khung(B - 2.6, 0.52, -1.0, 2.75, 11), do: [['call', 'nhac', 0], ['call', 'hinh', 'r3'], noi('op', [B - 1, 0], 'pointAt'), ['call', 'datk', 3, { run: 1, mat: 'ngac' }], ...sau(4000, ['call', 'hinh', 'r3b', { k: 3, sp: 2.6 }], ['call', 'datk', 3, { mat: 'ngac' }], ['emit', 'dust', [TOI[0], 0.06, TOI[1]], { n: 8, area: [0.4, 0.02, 0.3] }], im('deo', [B - 4.5, -0.6], 'gasp'))] },
        { goc: 't2.l5', focus: khung(B - 0.80, 0.86, -1.9, 2.9, 7), do: [['call', 'hinh', 'r3b'], noi('com', [B - 0.6, 1]), ...sau(2200, noi('com', [B - 0.4, 0], 'pointAt')), im('deo', 'com'), im('bedeo', 'com')] },
        { goc: 't2.l6', focus: khung(B + 2.34, 0.56, -0.7, 1.75, 5), do: [['call', 'hinh', 'r3b'], noi(V, [B + 2.2, 3], 'wave'), ['nhun', V, 0.12, 2, 800], ...sau(1300, ['call', 'danh', V, 5, 'loan', { nhip: 5, trong: 'trongb', ms: 30000 }], noi(V, [B + 2.6, 2])), im('op', V, 'gasp')] },
        { goc: 't2.l7', focus: khung(B - 0.45, 0.60, -0.9, 3.9, 14), do: [['call', 'hinh', 'r5', { sp: 2.4 }], ['call', 'danh', V, 5, 'loan', { nhip: 5, trong: 'trongb', ms: 2500 }], ...sau(2700, ['call', 'danh', V, 0], ['call', 'datk', 2, { nhin: 1, tay: 'xoe' }], ['focus', khung(B - 0.45, 0.42, -0.75, 2.3, 11)]), im('com', [B - 0.5, 0]), im('bedeo', [B - 0.3, 0])] },
        { goc: 't2.l8', focus: khung(B + 1.95, 0.70, -0.6, 2.3, 6), do: [['call', 'hinh', 'r5'], noi('bedeo', [B + 1.8, 0.2], 'pointAt'), im(V, [B + 1.6, 1]), ['call', 'gian2', 1], im('op', V, 'gasp')] },
        { goc: 't2.l9', focus: { ...khung(B - 0.25, 0.66, -0.9, 5.0, 14), doc: { target: [B + 0.28, 0.66, -0.9], dist: 4.1 } }, do: [['call', 'gian2', 0], ['call', 'hinh', 'r5', { sp: 2.4 }], ['dang', V, null, 200], DOI, im(V, [B + 1.6, 0.8]), im('op', [B + 2.4, 1.5]), im('com', [B - 0.9, 0]), im('bedeo', [B + 0.8, 0])],
          interactive: { type: 'nhip', at: TB, vat: 'trongb', so: 12, nhom: 4, hint: '🥁 Gõ nhịp bốn: một mạnh, ba nhẹ!', settleMs: 2600, eachNhom: [0, 1, 2].map((k) => [['call', 'hinh', 'r4', { k, sp: 2.4 }]]), onDone: [['call', 'hinh', 'r4']] } },
        { goc: 't2.l10', focus: khung(B - 0.05, 0.70, -1.0, 4.35, 13), do: [['call', 'hinh', 'r4'], ['call', 'goctoi', 0], ['call', 'nhac', 1.6, 0.08], noi('op', [B + 2, 1], 'cheer'), ['nhun', 'op', 0.06, 3, 1100], ['emit', 'confetti', [B - 0.45, 1.9, -0.9], { n: 30, area: [1.9, 0.1, 0.3] }], im('com', [B - 0.8, 0], 'clap'), im('deo', [B - 2.2, 0], 'cheer'), im('bedeo', [B + 0.8, 0], 'clap'), im(V, [B + 1.4, 0.6], 'cheer')] },
      ] },
    // ═════ Trang 3 · nhịp hai dịu dàng, Dẻo bế Mơ, tấm rèm
    { zone: 'b', light: 'golden', title: 'Ru cho Mơ ngủ', travelMs: 2400, leave: [['call', 'nhac', 0], ['stop', 'confetti']],
      camera: { target: [B - 0.45, 1.06, -1.1], yaw: 0, pitch: 10, dist: 5.2, fov: 41 }, close: { target: [B - 0.4, 0.74, -1.0], yaw: 0, pitch: 11, dist: 4.4, fov: 41 },
      startActors: { deo: { x: B - 2.60, z: -2.42, yaw: 15 }, com: { x: B - 0.90, z: -2.42, yaw: 5 }, bedeo: { x: B + 0.90, z: -2.42, yaw: -5 }, deoem: { x: B + 2.20, z: -0.72, yaw: 10 }, op: { x: B + 3.48, z: -0.76, yaw: -20 }, mo: { x: B - 0.45, z: -0.5, yaw: 0 } },
      setup: [['call', 'sach'], DOI, ...OM, ['call', 'hinh', 'r4'], ['call', 'mo', 'ghe'], ['call', 'vuon', 0], ['dang', 'deo', null, 0], ['call', 'rem', 0]],
      cham: [],
      beats: [
        { goc: 't3.l1', focus: khung(B - 0.45, 0.66, -0.95, 3.9, 15), do: [['call', 'hinh', 'r4'], ['call', 'nhon', 1], ['call', 'xoayv', 0.55], ['call', 'nhac', 0.8, 0.035], zzz('mo', [0.1, 0.55, 0.1]), ['emit', 'sparkle', [B - 0.45, 0.5, -0.9], { ms: 6000, rate: 5, area: [1.9, 0.3, 0.5] }], im('com', [B - 0.7, 0], 'clap'), im('bedeo', [B + 0.7, 0], 'clap'), im('deo', [B - 2, 0])] },
        { goc: 't3.l2', focus: khung(B - 0.45, 0.60, -0.60, 1.85, 8), do: [['call', 'nhon', 1], ['call', 'xoayv', 0.42, -52], noi('mo', [B - 0.45, 3])] },
        { goc: 't3.l3', focus: khung(B - 0.75, 0.84, -1.7, 2.85, 9), do: [['call', 'xoayv', 0.42], im('mo', [B, 3]), noi('com', [B - 0.5, -0.4], 'pointAt'), ...sau(3000, noi('com', [B - 0.6, 1])), ['walk', 'deo', [B - 4.56, -0.92], [B - 3, 0.4], 1.7], im('bedeo', 'com')] },
        { goc: 't3.l4', focus: khung(B + 2.42, 0.56, -0.7, 1.85, 5), do: [['call', 'xoayv', 0.42], noi(V, [B + 2.0, 2], 'cheer'), ...sau(1900, noi(V, [B + 2.4, 2]), ['call', 'danh', V, 0, 'deu', { cam: 1 }]), im('op', V)] },
        { goc: 't3.l5', focus: khung(B + 0.75, 0.62, -0.85, 3.7, 11), do: [['call', 'danh', V, 1.6, 'em', { nhip: 2, trong: 'trongb', ms: 60000 }], ['call', 'ngu', V, 1], ['emit', 'notes', [B + 2.7, 0.6, -0.4], { ms: 6500, rate: 1.4, area: [0.2, 0.08, 0.1] }], ['emit', 'hearts', [B + 2.3, 0.7, -0.6], { ms: 5000, rate: 0.8, area: [0.2, 0.05, 0.05] }], ...sau(500, ['call', 'hinh', 'r2', { sp: 0.95 }], ['walk', 'com', [B - 5.40, -1.02], [B - 4.4, 0.4], 1.75]), im('op', V, 'clap'), im('deo', [B - 3, 0.6])] },
        { goc: 't3.l6', focus: khung(B - 0.80, 0.66, -1.1, 4.0, 12), do: [['call', 'ngu', V, 0], ['call', 'hinh', 'r2'], ['call', 'nhac', 0.8, 0.045], ['call', 'danh', V, 1.6, 'em', { nhip: 2, trong: 'trongb', ms: 60000 }], ['enter', 'deo', [B - 4.56, -0.92], [B - 3, 0.4]], noi('bedeo', [B + 0.6, 1], 'cheer'), ...sau(2600, noi('bedeo', [B + 0.8, 0], 'pointAt'))] },
        { goc: 't3.l7', focus: khung(B - 2.55, 0.66, -0.9, 3.35, 9), do: [['call', 'nhac', 0], ['call', 'hinh', 'r2'], ['call', 'mo', 'ghe'], ['call', 'danh', V, 1.6, 'em', { nhip: 2, trong: 'trongb', ms: 60000 }], im('deo', [B - 3, -0.4], 'holdShow'), ['call', 'vuon', 1], ['enter', 'com', [B - 5.40, -1.02], [B - 4.4, 0.4]]] },
        { goc: 't3.l8', focus: khung(B - 4.70, 0.56, -0.8, 2.1, 6), do: [['call', 'vuon', 0], ['call', 'mo', 'be'], ['stop', 'zzz'], zzz('mo', [0.65, 0.2, 0.1]), noi('deo', [B - 4.56, 3], 'holdShow'), ['call', 'donga'], ['enter', 'com', [B - 5.40, -1.02], [B - 4.4, 0.4]], ...sau(4300, im('com', 'deo', 'gasp')), ...sau(4900, im('com', 'deo', 'reachTouch')), ['call', 'nhac', 0.8, 0.03]] },
        { goc: 't3.l9', focus: khung(B + 3.42, 0.72, -1.0, 2.75, 5), do: [['call', 'donga0'], im('com', 'deo'), im('deo', [B - 4, 3], 'holdShow'), ['stop', 'zzz'], ['call', 'nhac', 0], ['call', 'danh', V, 1.6, 'em', { nhip: 2, trong: 'trongb', ms: 5400 }], im(V, [B + 2.8, 0.2]), ['call', 'rem', 'nhip'], ...sau(5400, ['call', 'danh', V, 0, 'deu', { cam: 1 }], im(V, [B + 4, -1]), im('op', [B + 4.3, -1.2]))] },
        { goc: 't3.l10', focus: khung(B + 3.92, 0.62, -1.1, 2.2, 5), do: [['call', 'rem', 0], ['call', 'danh', V, 0], ['walk', 'op', [B + 2.90, -1.30], [B + 4.2, -1.0], 1.6], ['walk', V, [B + 2.80, 0.12], [B + 4.6, 0.0], 2.4], ...sau(620, ['walk', V, [B + 3.46, -0.62], [B + 4.6, 0.0], 2.0]), ...sau(1700, noi(V, [B + 4.5, 0.1], 'wave'), ['call', 'rem', 'run'])] },
        { goc: 't3.l11', focus: khung(B + 4.12, 0.36, -1.2, 1.75, 9), do: [['enter', V, [B + 3.46, -0.62], [B + 4.6, -0.2]], ['enter', 'op', [B + 2.90, -1.30], [B + 4.2, -1.0]], ['call', 'rem', 'ngon'], ...sau(1500, ['focus', khung(B + 4.20, 0.24, -1.2, 1.22, 11)]), ...sau(2000, im(V, [B + 4.6, -0.3], 'gasp'))] },
      ] },
    // ═════ Trang 4 · bếp bánh vòng, hai bàn tròn
    { zone: 'c', light: 'dusk', title: 'Đến lượt ghế được ngồi', travelMs: 5400, leave: [['stop', 'zzz'], ['call', 'rem', 0], ['call', 'mo', 0], ['call', 'didoi', 's4', 3.4]],
      camera: { target: [C + 0.2, 1.20, -1.2], yaw: 0, pitch: 6, dist: 6.1, fov: 41 }, close: { target: [C - 0.2, 0.70, -0.9], yaw: 0, pitch: 9, dist: 4.4, fov: 41 },
      startActors: { com: { x: C - 4.72, z: -0.52, yaw: 30 }, deo: { x: C - 4.08, z: -0.20, yaw: 25 }, mo: { x: HANG.mo, z: ZH, yaw: 0 }, bedeo: { x: C - 2.50, z: -1.52, yaw: 20 }, deoem: { x: VUA4[0], z: VUA4[1], yaw: -10 }, op: { x: C + 4.28, z: -0.62, yaw: -25 } },
      setup: [['call', 'sach'], DOI, ['call', 'hinh', 's4'], ['dang', 'deo', null, 0], ['call', 'rem', 0, 'rem2'], ['hide', 'phan']],
      cham: [],
      beats: [
        { goc: 't4.l1', focus: khung(C + 1.2, 0.80, -1.0, 4.7, 7), do: [DOI, ['call', 'monam'], ['call', 'hinh', 's4', { lang: 'c', sp: 1.1 }], zzz('goi', [0.12, 0.3, 0]), noi('op', [C + 2.5, 1.5], 'cheer'), ...sau(2300, noi('op', [C + 1, 0], 'pointAt')), im(V, [C + 1.2, 1], 'cheer'), im('bedeo', [C - 0.5, 0])] },
        { goc: 't4.l2', focus: khung(C - 3.75, 0.74, -0.6, 3.0, 6), do: [['call', 'monam'], noi('com', [C - 3.2, 1]), ...sau(2000, noi('com', [C - 2, -0.4], 'pointAt')), im('deo', [C - 3.3, 1.6])] },
        { goc: 't4.l3', focus: { ...khung(C + 0.30, 0.62, -0.85, 5.35, 14), doc: { target: [C + 0.75, 0.62, -0.85], dist: 3.9 } }, do: [['call', 'monam'], ['call', 'thu0'], ['call', 'hinh', 's4', { lang: 'c', sp: 1.4 }], im('op', [C + 2.4, 1.4]), im(V, [C + 1.2, 1]), im('com', [C - 2, 0]), im('deo', [C - 2, 0]), im('bedeo', [C - 0.5, 0])],
          interactive: { type: 'tap', hint: '🥁 Chọn trống: mỗi vòng mấy ghế thì vừa hai bàn?', settleMs: 500,
            targets: [{ at: { at: 'trong3', d: [0, 0.2, 0.1] }, sai: true, size: 74, do: [['call', 'thu', 3]] }, { at: { at: 'trong4', d: [0, 0.2, 0.1] }, sai: true, size: 74, do: [['call', 'thu', 4]] }, { at: { at: 'trong6', d: [0, 0.2, 0.1] }, size: 74, do: [['call', 'thu0'], ['call', 'trongnay', 'trong6', 0.2], ['call', 'loan', 'c', 1.7]] }],
            next: { type: 'nhip', at: { at: 'trong6', d: [0, 0.36, 0] }, vat: 'trong6', so: 12, nhom: 6, hint: '🥁 Gõ nhịp sáu: một mạnh, năm nhẹ!', settleMs: 2900, eachNhom: [0, 1].map((k) => [['call', 'hinh', 'c6', { k, sp: 2.5 }]]), onDone: [['call', 'hinh', 'c6']] } } },
        { goc: 't4.l4', focus: khung(C + 1.1, 0.72, -0.9, 4.7, 11), do: [['walk', 'bedeo', [C - 2.86, -1.02], [C - 1.8, 2], 1.3], ['call', 'monam'], ['call', 'thu0'], ['call', 'hinh', 'c6'], ['call', 'nhac', 1.6, 0.06], noi('op', [C + 2.6, 1.4], 'cheer'), ['nhun', 'op', 0.06, 3, 1100], ['emit', 'confetti', [C - 0.4, 1.8, -0.7], { n: 28, area: [1.8, 0.1, 0.3] }], im(V, [C + 1, 1], 'cheer'), im('com', [C - 2, 0], 'clap')] },
        { goc: 't4.l5', focus: khung(C - 0.47, 0.60, -1.0, 3.7, 14), do: [['call', 'nhac', 0], ['call', 'hinh', 'c6'], ['enter', 'bedeo', [C - 2.86, -1.02], [C - 1.8, 2]], noi('bedeo', [C - 1.8, 2]), ...sau(2300, noi('bedeo', [C - 0.6, -0.6], 'pointAt')), ['walk', 'deo', [C - 2.90, -0.05], [C - 2, -0.6], 1.3], ['walk', 'com', [C - 3.56, -0.20], [C - 2, -0.6], 1.3]] },
        { goc: 't4.l6', focus: khung(C - 0.80, 0.56, -0.7, 3.7, 11), do: [['call', 'hinh', 'c6'], ['enter', 'deo', [C - 2.90, -0.05], [C - 2.4, 2]], ['enter', 'com', [C - 3.56, -0.20], [C - 3, 2]], ['dang', 'deo', { s: [1.03, 0.90, 1.03], r: [-8, 0, 0], y: 0 }, 900], im(V, [C + 1.4, -0.8], 'cheer'), ...sau(1700, ['call', 'thog', 1], ['call', 'buong', 1], ['dang', 'deo', null, 200], im('deo', [C - 1.6, 0], 'gasp'), im('com', [C - 1.6, 0], 'gasp'), im('bedeo', [C - 0.6, 0], 'gasp'), im(V, [C + 1, 0.2], 'gasp'), ['emit', 'drops', [BAN[0], 0.66, -0.5], { ms: 5200, rate: 16, area: [0.7, 0.05, 0.4] }], ['emit', 'drops', [BAN[1], 0.66, -0.5], { ms: 5200, rate: 16, area: [0.7, 0.05, 0.4] }]), ...sau(3600, ['focus', khung(BAN[1] + 0.34, 0.44, -0.5, 1.9, 9)])] },
        { goc: 't4.l7', focus: khung(VUA4[0] - 0.20, 0.42, 0.0, 1.52, 7), do: [['call', 'thog', 1], ['call', 'buong', 1], im(V, [C + 1.5, 2]), ['call', 'toi', KEO, VUA4[0] - 0.43, VUA4[1] + 0.12, 14, 1.0], ...sau(900, ['call', 'dat', KEO, { tay: 'keo' }], ['call', 'lac', V, { deg: 7, hz: 1.1, ms: 1900 }]), ...sau(2700, im(V, [C + 1.2, 0.6]), ['call', 'dat', KEO, { tay: 'chi' }])] },
        { goc: 't4.l8', focus: khung(VUA4[0] - 0.16, 0.44, 0.0, 1.5, 6), do: [['call', 'toi', KEO, VUA4[0] - 0.43, VUA4[1] + 0.12, 14, 1.0], ['call', 'dat', KEO, { tay: 'chi' }], noi(V, [C + 1.3, 1.6], 'gasp'), ...sau(1100, noi(V, [C + 1.5, 2])), ...sau(3000, noi(V, [C + 1.8, 3], 'gasp'), ['call', 'lac', V, { deg: 4, hz: 7, ms: 1300 }], ['call', 'dat', KEO, { tay: 'gio' }])] },
        { goc: 't4.l9', focus: khung(C - 2.80, 0.62, -0.2, 2.35, 6), do: [['call', 'dat', KEO, { tay: 0 }], noi('deo', [C - 2.4, 2], 'cheer'), im('com', 'deo'), ...sau(2300, noi('deo', [C - 2.2, 2]), ['call', 'thog', 0]), ...sau(2600, ['walk', 'com', [HANG.com, ZH], [HANG.com, 3], 1.4], ['walk', 'deo', [HANG.deo, ZH], [HANG.deo, 3], 1.4], ['walk', 'bedeo', [HANG.bedeo, ZH], [HANG.bedeo, 3], 1.5], ['walk', V, [HANG.deoem, ZH], [HANG.deoem, 3], 1.4], ['walk', 'op', [HANG.op, ZH], [HANG.op, 3], 1.6])] },
        { goc: 't4.l10', focus: khung(C - 0.58, 0.44, 0.3, 3.60, 8, 0, -0.03), do: [['call', 'thog', 0], ['call', 'monam'], ['call', 've_hang'], ...sau(900, ['call', 'lung']), ['call', 'nhac', 0], ...sau(4200, ['emit', 'hearts', [C - 0.4, 0.8, 0.3], { ms: 3500, rate: 2, area: [2.2, 0.05, 0.1] }])] },
        { goc: 't4.l11', focus: khung(HANG.deoem - 0.40, 0.34, 0.42, 1.52, 9), do: [['call', 'monam'], ['call', 've_hang'], ['call', 'lung0'], noi(V, [HANG.deoem, 3]), ...sau(5200, noi(V, [HANG.deoem, 3], 'gasp'), ['call', 'datid', V, { bep: 1 }])] },
        { goc: 't4.l12', focus: khung(C + 4.98, 0.56, -1.0, 2.1, 6), do: [['call', 'lung0'], ['call', 'xuong', 'bedeo', [[C - 0.42, 0.45, -14], [C + 0.05, 0.50, 14]]], ['call', 'nam', 'bedeo', 0, 0], ['enter', 'bedeo', [C + 4.56, -0.86], [C + 5.2, 0.4]], noi('bedeo', [C + 4.8, 1.5]), ['call', 'phan', 0], ['size', 'phan', 1.25, 420, 0.2], ...sau(2300, noi('bedeo', [C + 5.2, -0.2], 'pointAt')), ...sau(4300, ['call', 'rem', 'run', 'rem2'])] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: khung(C - 0.58, 0.50, 0.2, 4.0, 9, 0, -0.06), do: [['call', 'monam'], ['call', 've_hang'], ['call', 'lung0']], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: khung(HANG.mo + 0.05, 0.46, 0.42, 2.0, 8), do: [['light', 'night', 1200], ['call', 'monam'], ['call', 've_hang'], ['call', 'lung0'], ...['com', 'deo', 'bedeo', V, 'op'].flatMap((id) => [['call', 'ngu', id, 1], ['call', 'ngoc', id, -12]]), ['call', 'guhet', 1], ['stop', 'zzz'], zzz('deo', [0.1, 0.3, 0.8], 0.8), ...sau(3300, ['call', 'day']), ...sau(5200, noi('mo', [HANG.mo, 3]))] },
      ] },
  ],
};
Object.assign(calls, {
  ngoc(ctx, id, d) { bay(ctx).ngoc[id] = d; },
  donga0(ctx) { calls.donga({ ...ctx, now: true }); const st = bay(ctx); st.mo = 'be'; st.ngu.deo = 0; calls.vuon(ctx, 0); },
  lung0(ctx) { const st = bay(ctx); if (st.G.some((g) => !g.chu && !g.nhay)) calls.lung({ ...ctx, now: true }); },
  datid(ctx, id, o) { const st = bay(ctx); for (const g of st.G) if (g.chu === id) Object.assign(g, o.bep ? { bep: st.t } : o); },
  // hai cái ghế lẻ giận dỗi: một cái nhảy phốc lên đầu Vua, cái kia đứng dưới giậm chân chờ lượt
  gian2(ctx, on = 1) { const st = bay(ctx), L = st.G.filter((g) => H.r5[g.i].k === 2).sort((a, b) => b.x - a.x); if (!on || ctx.now) { for (const g of L) { g.chu = null; g.gan = null; g.ngoi = 0; } ctx.run(['dang', V, null, 0], ctx.now); return; } calls.toi(ctx, L[0].i, B + 1.98, -0.10, 150, 2.2); calls.toi(ctx, L[1].i, B + 1.90, -1.22, 28, 2.0); ctx.run(['delay', 1500, ['call', 'datl', L.map((g) => g.i), { tay: 'gio' }]]); ctx.run(['delay', 2900, ['call', 'len', L[0].i, V, { dau: 1, y: 0.33, yaw: 10, ms: 0.7, cao: 0.5, then: [['pose', V, 'gasp', [B + 2.0, 3]], ['dang', V, { s: [1.16, 0.80, 1.16], y: 0 }, 160], ['call', 'dat', L[0].i, { tay: 'xoe' }]] }]]); },
  datl(ctx, L, o) { for (const i of L) Object.assign(bay(ctx).G[i], o); },
  // Mơ ngồi bật dậy, hai cái ghế trên lưng lăn sang hai bên
  day(ctx) { const { run, now } = ctx, st = bay(ctx), x = HANG.mo; run(['stop', 'zzz'], now); calls.xuong(ctx, 'mo', [[x - 0.38, ZH + 0.68, 22], [x + 0.44, ZH + 0.68, -22]]); st.ngu.mo = 0; st.gat.mo = 0; st.ngoc.mo = 0; st.ngoi.mo = 1; run(['put', 'goi', [x + 0.02, 0.05, ZH + 0.95], [0, 0, 0], 300], now); run(['dang', 'mo', { s: [1, 1, 1], r: [0, 0, 0], y: -0.13 }, 240], now); run(['pose', 'mo', 'gasp', [x, 3], true], now); if (!now) { run(['nhun', 'mo', 0.10, 1, 420]); run(['fx', [x, 0.9, ZH + 0.2]]); } },
});
