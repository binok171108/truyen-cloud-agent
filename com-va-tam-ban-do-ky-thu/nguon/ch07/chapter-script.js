// Chương 7 · Bay lên trang trại.  a: vườn khinh khí cầu (x -13) · trên trời giữa a và b · b: trang trại của Na (x 0) · c: ba hàng ruộng bậc (x 12.5)
// Trò: kéo cho bóng phồng (s1b4) · kéo hạ bóng xuống (s2b9) · vuốt tung khăn (s3b4) · chạm lật lá hàng Bắc, hàng giữa (s4b4, s4b5) · vuốt tán lá cuối (s4b7) · chạm từng đôi ủng (s6b2) · nhảy vũng bùn (s6b3) · đố vui
import { lenXe, thaXe } from '../shared/xe.js?v=1';
import { TAY_NGHE as T } from '../shared/tay-nghe.js?v=1';
const A = -13, B = 0, C = 12.5, D2R = Math.PI / 180;
const khung = (x, y, z, dist, pitch = 6, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40, ...(up ? { up } : {}) });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face], sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const kep = (t) => Math.min(1, Math.max(0, t)), em = (t) => { t = kep(t); return t * t * (3 - 2 * t); }, lerp = (a, b, t) => a + (b - a) * t, ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2);
// ── các chặng của quả bóng (gốc ở đáy giỏ)
const K0 = [-14, 0, -1.6], K1 = [-14, 0.95, -1.6], K2 = [-13.7, 2.7, -1.6], S1 = [-7, 6.4, -1.6], S2 = [-5.2, 5.2, -1.7], S3 = [-3.7, 2.75, -1.75], LAND = [-3.5, 0, -1.75];
// chỗ đứng trong giỏ: [x, y, z, xoay] tính từ gốc giỏ
const GHE = { ba: [-0.16, 0.05, -0.34, 0], com: [-0.50, 0.05, 0.25, 6], en: [0.07, 0.05, 0.20, 0], ot: [0.56, 0.05, 0.05, 0] }, TAYCAM = [0.248, 1.03, 0.03];
const trongGio = (P, ...ids) => Object.fromEntries(ids.map((id) => [id, { x: P[0], y: P[1], z: P[2], xe: 'gio', ghe: GHE[id] }]));
// ── ruộng: [z, mặt luống, mặt đất đứng] từng hàng
const HB = [-4.60, 0.52, 0.42], HG = [-3.05, 0.30, 0.20], HN = [-1.45, 0.10, 0], CX = [-1.35, 0, 1.35];
const MO = 74, moLa = (k, ms = 620) => [['turn', `${k}/trai`, [0, 0, MO], ms], ['turn', `${k}/phai`, [0, 0, -MO], ms]];
const bap = (k, ms = 520) => [...moLa(k), ['move', `${k}/qua`, [0, 0.03, 0], ms, [0, -0.05, 0]], ['size', `${k}/qua`, 1.06, ms, 0.7]], cu = (k, ms = 620) => [...moLa(k), ['move', `${k}/qua`, [0, 0.10, 0.02], ms, [0, -0.17, 0]]];
const lop = (ks, f) => ks.flatMap((k) => f(k).map((c) => (['turn', 'move', 'size'].includes(c[0]) ? [c[0], c[1], c[2], 0] : c)));
const KB = ['kb1', 'kb2', 'kb3'], KG = ['kg1', 'kg2', 'kg3'], KN = ['kn1', 'kn2', 'kn3'];
const giauCu = KG.flatMap((k) => [['move', `${k}/qua`, [0, -0.17, 0], 0]]), giauBap = KB.map((k) => ['size', `${k}/qua`, 0.7, 0]);
const DINO = [C + 1.37, 0.145, -1.30];
// ── vũng bùn và ủng
const MX = 1.75, MZ = -1.30, CHO = { ngo: [0.62, -1.12], com: [1.32, -1.34], ot: [2.06, -1.10], na: [2.94, -1.30] }, UNG = { com: 'vang', na: 'hong', ot: 'lam', ngo: 'do' }, MAU = ['vang', 'hong', 'lam', 'do'];
const UX = { ngo: -1.58, com: -1.18, ot: -0.78, na: -0.38 };
const ungGhe = Object.keys(UNG).flatMap((id) => [0, 1].map((i) => ['put', `u_${id}${i}`, [UX[id] + (i ? 0.066 : -0.066), 0.39, -2.02], [0, 0, 0], 0, 0]));
const diUng = (id) => [['call', 'ung', id], ['emit', 'star', { at: id, d: [0, -0.3, 0.15] }, { n: 5 }]];

const G = { k: 0, kt: 0, lua: 0, hoi: 0, p: [...K0] };      // trạng thái quả bóng: k độ phồng, lua lửa, hoi khí nóng, p chỗ đứng
// ───────── vải bóng: lưới dựng bằng mã, 14 múi đủ bảy màu; k = 0 nằm bẹp trên cỏ … 1 căng tròn, dựng đứng
const MUI = ['#ee6a58', '#f6964a', '#ffd24e', '#7ac267', '#56b2e2', '#5a7ac6', '#a67cd0'], NG = 14, NC = 4, NR = 22, LB = 2.75, RB = 1.45;
const ban = (t) => (t < 0.6 ? 0.34 + (RB - 0.34) * Math.sin(Math.PI / 2 * (t / 0.6) ** 0.92) ** 1.08 : RB * Math.sqrt(Math.max(0, 1 - ((t - 0.6) / 0.4) ** 2)));
const V = {};
function taoVai(world) {
  const gio = world.props.gio, dev = pc.Application.getApplication().graphicsDevice, m = gio.findByName('than').render.meshInstances[0].material.clone(); m.cull = pc.CULLFACE_NONE; m.twoSidedLighting = true; m.update();
  const n = NG * NC * (NR + 1), C4 = new Float32Array((n + 48) * 4), I = [], lin = (h) => { const c = new pc.Color().fromString(h); return [c.r ** 2.2, c.g ** 2.2, c.b ** 2.2]; };
  for (let j = 0; j <= NR; j++) for (let g = 0; g < NG; g++) for (let c = 0; c < NC; c++) { const i = (j * NG + g) * NC + c, h = j < 1 ? lin('#fff2d8') : lin(MUI[g % 7]), mep = c === 0 || c === NC - 1 ? 0.90 : 1.04; C4.set([h[0] * mep, h[1] * mep, h[2] * mep, 1], i * 4); }
  for (let j = 0; j < NR; j++) for (let g = 0; g < NG; g++) for (let c = 0; c < NC - 1; c++) { const a = (j * NG + g) * NC + c, b = a + NG * NC; I.push(a, b, a + 1, a + 1, b, b + 1); }
  const day = lin('#e6c49a'); for (let i = 0; i < 48; i++) C4.set([...day, 1], (n + i) * 4); for (let q = 0; q < 8; q++) { const o = n + q * 6; for (let s = 0; s < 3; s++) { const a = o + s, b = o + (s + 1) % 3; I.push(a, a + 3, b, b, a + 3, b + 3); } }
  const mesh = new pc.Mesh(dev); mesh.clear(true, false); V.P = new Float32Array((n + 48) * 3); V.I = I; V.C = C4; V.n = n; V.mesh = mesh; V.m = m; nan(0.0001); const mi = new pc.MeshInstance(mesh, m), e = new pc.Entity('Vai'); e.addComponent('render', { meshInstances: [mi], castShadows: true, receiveShadows: true }); gio.addChild(e); V.e = e; V.world = world;
}
function nan(k, t = 0) {
  const day = em(k / 0.62), dung = em((k - 0.40) / 0.60), goc = (1 - dung) * 87 * D2R, dx = Math.sin(goc), dy = Math.cos(goc), U = lerp(0.045, 1, day), Z = lerp(0.78, 1, day), nh = 1 - day, mx = lerp(1.06, 0, em(dung * 1.15)), my = lerp(0.20, 1.90, em(dung * 1.25)), P = V.P;
  for (let j = 0; j <= NR; j++) {
    const s = j / NR, r = ban(s), L = s * LB * lerp(1.08, 1, day), yc = Math.max(my + dy * L, r * U * dx + 0.035 + 0.05 * nh);
    for (let g = 0; g < NG; g++) for (let c = 0; c < NC; c++) {
      const u = c / (NC - 1), a = (g + u - 0.5) / NG * 2 * Math.PI + Math.PI / 2, ph = 1 + 0.045 * Math.sin(Math.PI * u) - 0.03, x = Math.cos(a) * r * ph, z = Math.sin(a) * r * ph, nhan = nh * (0.075 * Math.sin(s * 23 + a * 3) + 0.05 * Math.sin(s * 11 - a * 5 + 1)) * (0.4 + s), gion = k > 0.02 && k < 0.99 ? 0.030 * Math.sin(t * 5 + s * 9 + a * 2) * (1 - dung * 0.7) * r : 0;
      const q = x * U + nhan * 0.55 + gion, i = ((j * NG + g) * NC + c) * 3; P[i] = mx + dx * L + dy * q; P[i + 1] = Math.max(0.03, yc - dx * q + (nh > 0.02 ? Math.max(0, nhan) * 0.9 : 0)); P[i + 2] = z * Z + nhan * 0.5;
    }
  }
  for (let q = 0; q < 8; q++) { const g = (q * NG / 8) | 0, i = ((0 * NG + g) * NC) * 3, sx = [1, -1][(q >> 1) & 1], w = dung > 0.55 ? 0.009 : 0, b = [P[i], P[i + 1], P[i + 2]], a = [(Math.abs(b[0]) > 0.05 ? Math.sign(b[0]) : sx) * 0.32, 1.60, (b[2] > 0 ? 1 : -1) * 0.26]; for (let e = 0; e < 2; e++) for (let s = 0; s < 3; s++) { const o = (V.n + q * 6 + e * 3 + s) * 3, f = e && w ? b : a; P[o] = f[0] + w * Math.cos(s * 2.1); P[o + 1] = f[1]; P[o + 2] = f[2] + w * Math.sin(s * 2.1); } }
  const M = V.mesh; M.setPositions(P); M.setNormals(pc.calculateNormals(P, V.I)); if (!V.da) { M.setColors(V.C); M.setIndices(V.I); V.da = true; } M.update(); V.k = k;
}
// ───────── mây mềm và khí nóng: tấm vẽ tay mờ dần ra rìa, luôn quay về máy quay
const M_ = {};
function tamMem(tex, mau, dt = true) { const m = new pc.StandardMaterial(); m.useLighting = false; m.useFog = false; m.diffuse = new pc.Color(0, 0, 0); m.emissive = mau || new pc.Color(1, 1, 1); if (!mau) m.emissiveMap = tex; m.opacityMap = tex; m.opacityMapChannel = 'a'; m.blendType = pc.BLEND_NORMAL; m.depthWrite = false; m.depthTest = dt; m.cull = pc.CULLFACE_NONE; m.update(); return m; }
function vuong() { if (M_.g) return M_.g; const g = M_.g = new pc.Mesh(pc.Application.getApplication().graphicsDevice); g.setPositions([-1, -0.5, 0, 1, -0.5, 0, 1, 0.5, 0, -1, 0.5, 0]); g.setNormals([0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1]); g.setUvs(0, [0, 0, 1, 0, 1, 1, 0, 1]); g.setIndices([0, 1, 2, 0, 2, 3]); g.update(); return g; }
function veMay(kieu) {
  const c = document.createElement('canvas'); c.width = 512; c.height = 256; const g = c.getContext('2d');
  const cum = [[[106, 182, 40], [158, 152, 56], [226, 112, 78], [304, 128, 70], [368, 158, 54], [420, 188, 38], [200, 184, 48], [276, 184, 52], [340, 192, 42]], [[94, 190, 34], [140, 166, 50], [196, 142, 60], [262, 138, 62], [324, 104, 74], [390, 152, 56], [432, 186, 36], [236, 190, 44], [318, 186, 50]], [[88, 184, 38], [150, 140, 64], [214, 118, 68], [286, 146, 58], [346, 138, 62], [410, 172, 46], [180, 188, 46], [256, 190, 46], [330, 192, 44]]][kieu];
  const nhat = (x, y, q, mau, a, loi = 0.58) => { const t = g.createRadialGradient(x, y, 0, x, y, q); t.addColorStop(0, `rgba(${mau},${a})`); t.addColorStop(loi, `rgba(${mau},${a * 0.94})`); t.addColorStop(0.82, `rgba(${mau},${a * 0.36})`); t.addColorStop(1, `rgba(${mau},0)`); g.fillStyle = t; g.beginPath(); g.arc(x, y, q, 0, 7); g.fill(); };
  for (const [x, y, q] of cum) nhat(x, y, q, '206,221,242', 1); g.globalCompositeOperation = 'source-atop'; for (const [x, y, q] of cum) nhat(x - q * 0.14, y - q * 0.20, q * 0.94, '255,255,255', 0.96, 0.40); const t = g.createLinearGradient(0, 142, 0, 228); t.addColorStop(0, 'rgba(196,214,240,0)'); t.addColorStop(1, 'rgba(184,206,238,.72)'); g.fillStyle = t; g.fillRect(0, 0, 512, 256);
  const x = new pc.Texture(pc.Application.getApplication().graphicsDevice, { width: 512, height: 256, format: pc.PIXELFORMAT_SRGBA8 ?? pc.PIXELFORMAT_RGBA8, mipmaps: true }); x.addressU = x.addressV = pc.ADDRESS_CLAMP_TO_EDGE; x.setSource(c); return x;
}
function vetMo() { const c = document.createElement('canvas'); c.width = 64; c.height = 64; const g = c.getContext('2d'), r = g.createRadialGradient(32, 32, 0, 32, 32, 32); [[0, 1], [0.3, 0.72], [0.62, 0.26], [1, 0]].forEach(([k, a]) => r.addColorStop(k, `rgba(255,255,255,${a})`)); g.fillStyle = r; g.fillRect(0, 0, 64, 64); const t = new pc.Texture(pc.Application.getApplication().graphicsDevice, { width: 64, height: 64, format: pc.PIXELFORMAT_RGBA8, mipmaps: false }); t.addressU = t.addressV = pc.ADDRESS_CLAMP_TO_EDGE; t.setSource(c); return t; }
// [x, y, z, nửa bề ngang, kiểu, trôi khi gió thổi]
const MAY = [[-4.75, 5.85, -0.55, 1.25, 0, -5.5], [-9.75, 5.55, -0.9, 1.25, 1, -3.5], [-11.0, 8.1, -5.2, 2.5, 2, -1.6], [-2.4, 8.0, -7.2, 2.9, 1, -0.8], [-14.2, 5.0, -7.5, 2.6, 0, -1.4], [0.6, 5.9, -9.5, 2.7, 2, -0.6], [-7.4, 9.9, -9, 3.0, 0, -0.9]];
function taoMay(world) {
  const tx = [0, 1, 2].map(veMay), mo = vetMo(), them = (n, m, o = 0) => { const mi = new pc.MeshInstance(vuong(), m), e = new pc.Entity(n); mi.drawOrder = o; e.addComponent('render', { meshInstances: [mi], castShadows: false, receiveShadows: false }); world.root.addChild(e); return e; };
  const mat = tx.map((t) => tamMem(t)); M_.may = MAY.map((q, i) => { const e = them('May' + i, mat[q[4]]); e.setLocalScale(q[3], q[3], 1); return e; }); M_.nong = Array.from({ length: 7 }, (_, i) => { const m = tamMem(mo, new pc.Color(1, 0.62, 0.30), false); return { m, e: them('Nong' + i, m, 20) }; }); M_.dx = 0; M_.dt = 0; M_.cam = pc.Application.getApplication().root.findByName('MainCamera'); M_.w = world;
}
const cau = () => `${window.__story?.getSceneIdx?.()}_${window.__story?.getBeatIdx?.()}`;
let q1, v1; const khoi = () => { q1 ||= new pc.Quat(); v1 ||= new pc.Vec3(); };
const nhayLen = (ctx, a, ms, cao, den, xong) => {      // đưa một bạn theo đường cong từ chỗ đang đứng tới den() (toạ độ thật, có cả độ cao)
  const { world, cast } = ctx, w = a.wrap.getPosition(), x0 = w.x, y0 = w.y, z0 = w.z, me = a.__hop = {}, id = a.spec.id; world.tween(ms, (k) => { if (a.__hop !== me) return; const d = den(), x = lerp(x0, d[0], k), z = lerp(z0, d[2], k); cast.setActorImmediate(id, { x, z, yaw: d[3], pose: 'idle', ignoreCollisions: true }); a.holder.setLocalPosition(0, k >= 1 ? 0 : lerp(y0, d[1], k) + Math.sin(Math.PI * k) * cao - world.heightFn(x, z), 0); if (k >= 1) { a.__hop = null; xong(); } });
};

const calls = {
  // vòng chạy chung: bóng lơ lửng đung đưa, vải phập phồng, lửa, mây trôi, cánh cối xay, hai bóng phía sau
  song({ world }) {
    khoi(); if (V.world !== world) { V.da = false; taoVai(world); taoMay(world); } const me = world.__song = {}, e = world.props.gio, lua = world.P.node('gio/lua'), nut = (k) => world.props[k], an = {}; let f = 0, bun = 0;
    world.tween(3e6, () => {
      if (world.__song !== me) return; const t = performance.now() / 1000, dt = Math.min(0.05, t - (me.t || t)); me.t = t; f++;
      if (e.parent !== world.root) e.reparent(world.root); if (e.__anim !== an) e.__anim = an; e.enabled = true; const P = G.p, c = kep(P[1] / 1.2), keo = G.keo || 0;
      e.setPosition(P[0] + Math.sin(t * 0.62) * 0.05 * c, P[1] + Math.sin(t * 1.05) * 0.035 * c + keo * (0.05 + 0.035 * Math.abs(Math.sin(t * 2.3))), P[2]); e.setEulerAngles(Math.sin(t * 0.8 + 1) * 0.7 * c, 0, Math.sin(t * 0.7) * (1.1 * c + 0.5 * keo));
      if (Math.abs(G.k - G.kt) > 0.0005) G.k = G.ngay ? G.kt : G.k + (G.kt - G.k) * Math.min(1, dt * 5); G.ngay = 0; if (V.k !== G.k || (G.k > 0.02 && G.k < 0.985 && f % 2 === 0)) nan(G.k, t); const g = V.e; if (G.k > 0.98) g.setLocalEulerAngles(Math.sin(t * 0.9) * 0.5, 0, Math.sin(t * 0.75 + 0.6) * 0.9); else g.setLocalEulerAngles(0, 0, 0);
      if (lua) { lua.enabled = G.lua > 0.01; if (G.lua) { const s = (lua.__s0 ||= lua.getLocalScale().clone()), h = G.lua * (1 + Math.sin(t * 23) * 0.10 + Math.sin(t * 37) * 0.07); lua.setLocalScale(s.x * lerp(0.7, 1, G.lua) * (1 + Math.sin(t * 29) * 0.05), s.y * h, s.z * lerp(0.7, 1, G.lua)); } } const u = G.hoi * (0.10 + 0.03 * Math.sin(t * 5)); if (Math.abs((V.u || 0) - u) > 0.004) { V.u = u; V.m.emissive = new pc.Color(u, u * 0.55, u * 0.18); V.m.update(); }
      const ba = world.__ba; if (ba?.__xe?.ent === e && G.cam !== 0) { const p = e.getWorldTransform().transformPoint(v1.set(TAYCAM[0] - 0.035, TAYCAM[1] + 0.01, TAYCAM[2] - 0.05), v1); ba.__vin = { A: [p.x, p.y, p.z], D: [-0.1, 0.9, 0.5], N: [-0.8, 0, -0.5], K: [0.8, -0.6, -0.1], ng: 62, cu: 70, cau: cau() }; } else if (ba) ba.__vin = null;
      M_.dx += (M_.dt - M_.dx) * Math.min(1, dt * 0.9); const R = M_.cam.getRotation(); M_.may.forEach((h, i) => { const q = MAY[i]; h.enabled = !M_.tat; h.setPosition(q[0] + q[5] * M_.dx + Math.sin(t * 0.22 + i * 1.7) * (i ? 0.12 : 0.02), q[1] + Math.sin(t * 0.5 + i) * 0.03, q[2]); h.setRotation(R); });
      M_.nong.forEach((h, i) => { h.e.enabled = G.hoi > 0.02; if (!h.e.enabled) return; const k = (t * 0.30 + i / 7) % 1, w = e.getPosition(), r = 0.10 + 0.52 * Math.sin(k * 2.4); h.e.setPosition(w.x + Math.cos(i * 2.4 + k * 2.2) * r, w.y + 2.02 + k * 2.2, w.z + Math.sin(i * 2.4 + k * 2.2) * r * 0.5); h.e.setRotation(R); const s = 0.20 + 0.30 * k; h.e.setLocalScale(s, s * 2, 1); h.m.opacity = G.hoi * 0.62 * Math.sin(Math.PI * k); h.m.update(); });
      const co = nut('canhcoi'); if (co) co.setLocalEulerAngles(0, 0, -t * 20); for (const [k, a] of [['kkc1', 0], ['kkc2', 2]]) { const h = nut(k); if (!h) continue; const y = (h.__y0 ??= h.getPosition().y), q = h.getPosition(); h.setPosition(q.x, y + Math.sin(t * 0.8 + a) * 0.05, q.z); h.setLocalEulerAngles(0, a * 20, Math.sin(t * 0.6 + a) * 1.6); }
      const d = nut('duoi'); if (d?.enabled && !d.__run) d.setLocalEulerAngles(0, Math.sin(t * 2.1) * 7, Math.sin(t * 1.5) * 6); const bd = nut('bongdat'); if (bd) { const h = P[1]; bd.enabled = h < 5; const s = 1 - 0.10 * Math.min(5, h); bd.setPosition(P[0], world.heightFn(P[0], P[2]) + 0.004, P[2]); bd.setLocalScale(s, 1, s); }
      if (bun < 3 && f % 12 === 0) [0, 1, 2].forEach((i) => { const h = pc.Application.getApplication().root.findByName('Fx_splash' + i); if (!h || h.__bun) return; h.__bun = 1; bun++; const m = h.render.meshInstances[0].material; m.emissive = new pc.Color().fromString(['#96704f', '#7c563e', '#b48c68'][i]); m.update(); });
    });
  },
  // đặt bóng: p chỗ đứng, k độ phồng, lua lửa, hoi khí nóng, keo đang giằng dây, neo còn buộc dây
  dat({ world, run, cast }, o = {}) { world.__ba = cast.actors.ba; if (o.p) { if (o.di && world.camera.traveling) calls.bay({ world, now: false }, o.p, o.di, true); else { G.p = [...o.p]; G.bay = null; } } if (o.k !== undefined) { G.kt = G.k = o.k; G.ngay = 1; nan(o.k); } for (const n of ['lua', 'hoi', 'keo', 'cam']) if (o[n] !== undefined) G[n] = o[n]; if (o.neo !== undefined) run([o.neo ? 'show' : 'hide', 'gio/neo'], true); if (o.may !== undefined) M_.tat = !o.may; if (o.troi !== undefined) { M_.dt = o.troi; if (!world.camera.traveling) M_.dx = o.troi; } },
  bom({ now }, k) { G.kt = k; if (now) { G.k = k; G.ngay = 1; nan(k); } },
  lua({ world, now }, v, ms = 400) { const a = G.lua, me = G.__l = {}; if (now) { G.lua = v; return; } world.tween(ms, (k) => { if (G.__l === me) G.lua = lerp(a, v, k); }); },
  hoi({ world, now }, v, ms = 900) { const a = G.hoi, me = G.__h = {}; if (now) { G.hoi = v; return; } world.tween(ms, (k) => { if (G.__h === me) G.hoi = lerp(a, v, k); }); },
  bay({ world, now }, den, ms = 2600, cam) { const a = [...G.p], me = G.bay = {}; if (now || !ms) { G.p = [...den]; return; } world.tween(ms, (k) => { if (G.bay !== me) return; const q = cam ? ease(k) : em(k); G.p = a.map((v, i) => lerp(v, den[i], q)); }); },
  ha({ world }, k) { const a = [...G.p], q = em(k), d = [lerp(S3[0], LAND[0], k), lerp(S3[1], 0, lerp(k, q, 0.5)), S3[2]], me = G.bay = {}; world.tween(260, (u) => { if (G.bay === me) G.p = a.map((v, i) => lerp(v, d[i], u)); }); },
  gio({ now }, v) { M_.dt = v; if (now) M_.dx = v; },
  // nhảy vào giỏ, nhảy ra khỏi giỏ
  vao({ world, cast, now }, id, ms = 760) { const a = cast.actors[id], e = world.props.gio, g = GHE[id], len = () => lenXe(e, 'gio', a, g); if (a.__xe?.ent === e) return; if (now) { len(); return; } nhayLen({ world, cast }, a, ms, 0.62, () => { const p = e.getPosition(); return [p.x + g[0], p.y + g[1], p.z + g[2], g[3] || 0]; }, () => { a.holder.setLocalPosition(0, 0, 0); len(); }); },
  ra({ world, cast, now, run }, id, to, face, ms = 820) { const a = cast.actors[id], yaw = face ? Math.atan2(face[0] - to[0], face[1] - to[1]) / D2R : 0; if (!a.__xe) { if (now) run(['enter', id, to, face], true); return; } const w = a.wrap.getPosition().clone(); thaXe(a); if (now) { a.__hop = null; cast.setActorImmediate(id, { x: to[0], z: to[1], yaw, pose: 'idle' }); return; } a.wrap.setPosition(w); nhayLen({ world, cast }, a, ms, 0.60, () => [to[0], world.heightFn(to[0], to[1]), to[1], yaw], () => { a.holder.setLocalPosition(0, 0, 0); a.goalYaw = yaw; run(['emit', 'dust', [to[0], 0.06, to[1] + 0.05], { n: 3 }]); }); },
  // Ớt bật dậy trong giỏ
  ot({ world, cast, run, now }) { run(['enter', 'ot', [LAND[0] + 0.56, LAND[2]], [LAND[0] + 0.56, 3]], true); const a = cast.actors.ot, g = [...GHE.ot]; lenXe(world.props.gio, 'gio', a, g); if (now) return; const y = g[1]; world.tween(620, (k) => { g[1] = y - 0.62 * (1 - em(k)) + Math.sin(Math.PI * k) * 0.10; }); },
  // khăn bay vèo lên rồi rơi xuống cỏ
  khanbay({ world, run, now }) { const e = world.props.khan; run(['hide', 'duoi'], true); const den = [LAND[0] + 1.25, 0.0, -2.35]; if (e.parent !== world.root) { const q = e.getPosition().clone(); e.reparent(world.root); e.setPosition(q); } const p = e.getPosition().clone(), me = e.__anim = {}, dat = (k) => { const s = em(k); e.setPosition(lerp(p.x, den[0], s), lerp(p.y, den[1], s * s) + Math.sin(Math.PI * k) * 1.15, lerp(p.z, den[2], s)); e.setLocalEulerAngles(-70 * Math.sin(Math.PI * k), 26 * s, 50 * Math.sin(Math.PI * k)); e.setLocalScale(1, lerp(1, 0.20, em((k - 0.55) / 0.45)), 1); }; e.enabled = true; if (now) { dat(1); return; } world.tween(1250, (k) => { if (e.__anim === me) dat(k); }); },
  hatxi({ run, now }) { if (now) return; const at = { at: [LAND[0] + 0.56, 0.72, LAND[2] + 0.25] }; run(['emit', 'drops', at.at, { n: 8, area: [0.1, 0.03, 0.05] }]); run(['emit', 'star', at.at, { n: 5 }]); },
  // bóng chim đeo kính bay vèo qua sau giỏ
  cubay({ world, now }) { const e = world.props.chimcu, me = e.__anim = {}; if (now) { e.enabled = false; return; } e.enabled = true; e.__touched = true; const L = e.findByName('canhT'), P = e.findByName('canhP'); world.tween(4400, (k) => { if (e.__anim !== me) return; const f = k + 0.10 * Math.sin(k * 2 * Math.PI), s = 2.2 - 0.6 * k; e.setPosition(S1[0] + 0.50 + 2.75 * f, 7.45 + 0.75 * f * f + Math.sin(k * 20) * 0.04, -2.75 - 0.9 * f * f); e.setLocalScale(s, s, s); e.setLocalEulerAngles(0, lerp(-66, -12, em((k - 0.55) / 0.4)), 6); const v = Math.sin(k * 4.4 * 8) * 34; L?.setLocalEulerAngles(v, 0, 0); P?.setLocalEulerAngles(-v, 0, 0); if (k >= 1) e.enabled = false; }); },
  // nước mắt của Ngô
  khoc(ctx, v = 1) { const { world, run, now } = ctx, e = world.props.lemat; if (!v) { e.__anim = null; e.enabled = false; return; } run(['call', 'gan', 'lemat', 'ngo', 'head', LE[0], LE[1], LE[2]], now); e.__anim = {}; if (e.__chay) return; e.__chay = true; world.tween(3e6, (k) => { if (!e.__anim || !e.enabled) return; const t = k * 3000; ['t', 'p'].forEach((n, i) => { const o = world.P.node(`lemat/${n}`); if (!o) return; const g = o.__g ||= o.getLocalPosition().clone(), g0 = o.__s0 ||= o.getLocalScale().clone(), u = (t * 0.42 + i * 0.47) % 1, f = Math.max(0, (u - 0.45) / 0.55), s = u < 0.45 ? u / 0.45 : 1 - Math.max(0, (u - 0.9) * 8); o.setLocalPosition(g.x * (1 + f * 0.16), g.y - f * f * 0.085, g.z + f * 0.004); o.setLocalScale(g0.x * s, g0.y * s, g0.z * s); }); }); },
  // kim la bàn đung đưa rồi chỉ về phía Bắc (sau lưng Cốm)
  kim({ world, now }, den = 0, ms = 2600, bien = 130) { khoi(); const n = world.P.node('laban/kim'), me = n.__kim = {}, r = (n.__r0 ||= n.getLocalRotation().clone()), d = (g) => { q1.setFromEulerAngles(0, den + g, 0); n.setLocalRotation(new pc.Quat().mul2(r, q1)); }; if (now) { d(0); return; } world.tween(ms, (k) => { if (n.__kim === me) d(k >= 1 ? 0 : bien * Math.cos(k * 15) * Math.exp(-k * 4)); }); },
  // xỏ ủng vào hai chân, ống ủng ôm cổ chân
  ung(ctx, id, v = 1) { const a = ctx.cast.actors[id], [co, dz, dx] = CHAN[id]; [0, 1].forEach((i) => { const k = `u_${id}${i}`, kh = i ? 'legB' : 'legA', h = a.bones[kh].e; if (!v) { ctx.run(['hide', k], true); return; } const y = h.getPosition().y - (a.holder.getPosition().y); T.gan(ctx, k, id, kh, [(i ? -1 : 1) * dx, 0.112 * co - Math.max(0.08, y), dz], [0, 0, 0], co); }); },
  // cả nhóm nhảy bõm: bùn bắn tung toé
  bom2() {},
  nhayun({ world, cast, run, now }, n = 1) { if (now) return; Object.entries(CHO).forEach(([id, p], i) => { const a = cast.actors[id]; if (!a || a._isMoving) return; const ms = 430 + i * 25, me = a.__hop = {}; setTimeout(() => world.tween(ms, (k) => { if (a.__hop !== me) return; a.holder.setLocalPosition(0, k >= 1 ? 0 : Math.sin(Math.PI * k) * (0.26 + (i + n) % 3 * 0.05), 0); if (k >= 1) { a.__hop = null; run(['emit', 'splash', [p[0], 0.05, p[1] + 0.10], { n: 16, area: [0.18, 0.01, 0.12], co: 1.9 }]); } }), i * 55); }); },
  lem(ctx, v = 1) { for (const [k, id, kh, d, r, co] of LEM) if (v) T.gan(ctx, k, id, kh, d, r, co); else ctx.run(['hide', k], true); },
  // từng hàng lóe sáng lần lượt: Bắc, giữa, Nam
  quethang({ run, now }) { if (now) return; [HB, HG, HN].forEach((h, i) => { for (let x = -2; x <= 2; x++) run(['delay', 500 + i * 900 + (x + 2) * 130, ['emit', 'sparkle', [C + x, h[1] + 0.34, h[0] + 0.15], { n: 5, area: [0.16, 0.05, 0.05] }]]); }); },
};
const LE = [[0, 0.085, 0.235], [0, 0, 0], 1], CHAN = { com: [1.0, 0.0, 0.0], na: [1.1, 0.0, 0.0], ot: [1.15, 0.0, 0.0], ngo: [0.95, 0.0, 0.0] };
const LEM = [['lem1', 'ot', 'head', [-0.14, 0.10, 0.25], [0, -24, 0], 1.1], ['lem2', 'ot', 'spine', [0.05, 0.08, 0.21], [0, 8, 0], 1.3], ['lem3', 'na', 'head', [0.16, 0.08, 0.22], [0, 26, 0], 0.9]];
const nenBay = [['call', 'song'], ['attach', 'khan', 'gio', [0, 0, 0], [0, 0, 0]], ['attach', 'duoi', 'gio', [0.44, 0.47, 0.66], [0, 0, 0]]], nenDat = [['call', 'song'], ['hide', 'duoi'], ['call', 'khanbay']];
const nhaXa = ['call', 'dat', { p: LAND, k: 1, lua: 0, hoi: 0, keo: 0, cam: 0, neo: 0, may: 0, troi: 1 }];
const ROW = [...lop(KB, bap), ...lop(KG, cu)], UB = Object.fromEntries(Object.entries(UNG).flatMap(([id, c]) => [0, 1].map((i) => [`u_${id}${i}`, { zone: 'b', model: 'ung', off: MAU.filter((m) => m !== c), at: [UX[id] + (i ? 0.066 : -0.066), 0.39, -2.02] }])));
const xinchao = (id, p) => im(id, p);

export const CHAPTER_SCRIPT = {
  n: 7, id: 'com-ch07', v: 1, icon: '🎈', lesson: 'Khí nóng nhẹ hơn nên khinh khí cầu bay lên. Tìm đồ thì tìm từng hàng một, chẳng sót chỗ nào.',
  cast: ['ba', 'en', 'ngo', 'na', 'ot'], calls,
  props: {
    gio: { first: true, at: K0, off: ['lua'] }, khan: { first: true, at: [0, -3, 0] }, duoi: { first: true, at: [0, -3, 0] }, bongdat: { first: true, at: K0 },
    kkc1: { first: true, model: 'kkc', off: ['xanh'], at: [A + 2.55, 0.62, -8.3] }, kkc2: { first: true, model: 'kkc', off: ['do'], at: [A - 4.6, 2.1, -8.6] },
    chimcu: { at: [0, -3, 0] }, longchim: { at: [MAY[0][0] + 0.10, 6.30, -0.42], rot: [-62, 20, 16], scale: 1.9 },
    lemat: { at: [0, -3, 0], hidden: true }, canhcoi: { at: 'truccoi' },
    ...Object.fromEntries(KB.map((k, i) => [k, { zone: 'c', model: 'khomb', at: [C + CX[i], HB[1], HB[0]] }])), ...Object.fromEntries(KG.map((k, i) => [k, { zone: 'c', model: 'khomc', at: [C + CX[i], HG[1], HG[0]] }])), ...Object.fromEntries(KN.map((k, i) => [k, { zone: 'c', model: 'khomn', at: [C + CX[i], HN[1], HN[0]], scale: i === 2 ? 1.25 : 1 }])),
    khunglong: { zone: 'c', at: DINO, rot: [0, 12, 0], scale: 1.35, hold: { socket: 'FRONT', offset: [0, -0.07, 0.18], euler: [0, 0, 0] } }, laban: { at: [0, -3, 0], hidden: true, scale: 1.35, hold: { socket: 'FRONT', offset: [0, 0.02, 0.24], euler: [52, 0, 0] } },
    thechu: { at: [0, -3, 0], hidden: true, hold: { socket: 'FRONT', offset: [0, 0.02, 0.23], euler: [-8, 0, 0] } }, ...UB, lem1: { model: 'lem', off: ['nho'], at: [0, -3, 0], hidden: true }, lem2: { model: 'lem', off: ['nho'], at: [0, -3, 0], hidden: true }, lem3: { model: 'lem', off: ['to'], at: [0, -3, 0], hidden: true }, bando: { at: [0, -3, 0] },
  },
  dress: [],
  scenes: [
    // ═════ trang 1 · vườn khinh khí cầu
    { zone: 'a', light: 'morning', title: 'Vườn khinh khí cầu',
      camera: khung(-12.95, 1.05, -1.4, 6.1, 6), close: khung(-13.7, 0.85, -1.0, 3.6, 6),
      startActors: { com: { x: -13.55, z: 0.0, yaw: 20 }, en: { x: -12.75, z: -0.02, yaw: -20 }, ba: { x: -15.1, z: -0.35, yaw: 20 }, sao: { x: -15.95, y: 1.35, z: -1.0, yaw: 20 } },
      setup: [...nenBay, ['call', 'dat', { p: K0, k: 0, lua: 0, hoi: 0, keo: 0, cam: 0, neo: 1, may: 1, troi: 0 }]],
      cham: [{ goc: 't1.c1', at: 'gio/lua', d: [0, 0.3, 0.1], tu: 3, den: 5 }, { goc: 't1.c2', at: 'gio', d: [0.5, 2.9, 1.2], tu: 5, den: 6 }, { goc: 't1.c3', at: 'ba', d: [0, 0.5, 0], tu: 6, den: 7 }, { goc: 't1.c4', at: 'duoi', d: [0.05, 0, 0.1], tu: 0 }],
      beats: [
        { goc: 't1.l1', do: [noi('en', 'com', 'wave'), ['delay', 1300, noi('en', [-12.9, 3], 'pointAt')], ['delay', 2400, noi('en', [-13.2, 2.4], 'cheer')], im('com', [-12.9, 1.3]), im('ba', [-13.5, 1])] },
        { goc: 't1.l2', focus: khung(-14.15, 0.72, -0.25, 2.75, 6), do: [noi('com', [-13.4, 3], 'cheer'), ['delay', 1500, noi('com', [-14.4, 0.9], 'pointAt')], im('ba', [-14.1, 0.9]), im('en', [-13.6, 2.2], 'clap')] },
        { goc: 't1.l3', focus: khung(-14.0, 0.80, -1.2, 3.35, 7), do: [noi('ba', [-14.5, 1.5], 'holdShow'), ['call', 'dat', { cam: 1 }], ['delay', 700, ['call', 'vao', 'ba', 900]], ['delay', 1500, ['call', 'vao', 'com', 820]], ['delay', 2300, ['call', 'vao', 'en', 820]], ['delay', 2700, noi('ba', null)], ['fly', 'sao', [-15.45, 1.35, -1.5], [-14, 0], 1.2]] },
        { goc: 't1.l4', focus: khung(-13.15, 1.82, -1.6, 7.7, 2), do: [['call', 'dat', { cam: 1 }], ['call', 'vao', 'ba'], ['call', 'vao', 'com'], ['call', 'vao', 'en'], ['call', 'lua', 0.55], ['emit', 'smoke', [-14, 2.1, -1.6], { n: 2 }], im('com', null), im('en', null)],
          interactive: { type: 'slider', hint: '🔥 Kéo cho quả bóng phồng to dần', from: '🔥', to: '🎈', goal: 0.97, focus: khung(-13.15, 1.82, -1.6, 7.7, 2), steps: [...Array.from({ length: 24 }, (_, i) => ({ at: (i + 1) / 25, do: [['call', 'bom', (i + 1) / 25]] })), { at: 0.2, hint: '🌬️ Phù… phù… vải phồng rồi!', do: [['call', 'bom', 0.2], ['call', 'lua', 1]] }, { at: 0.62, hint: '🎈 Sắp đứng thẳng lên rồi!', do: [['call', 'bom', 0.62], im('com', null, 'cheer')] }].sort((a, b) => a.at - b.at), doneText: '🎈 Căng tròn bảy màu!', onDone: [['call', 'bom', 1], im('com', null, 'cheer'), im('en', null, 'clap'), ['emit', 'confetti', [-14, 4.2, -0.6], { n: 24, area: [1.0, 0.3, 0.2] }], ['delay', 500, ['focus', khung(-13.7, 2.30, -1.6, 9.4, 1)]]] } },
        { goc: 't1.l5', focus: khung(-14.15, 1.34, -1.4, 3.5, -11, 34, 0.09), do: [['call', 'bom', 1], ['call', 'lua', 1], ['call', 'hoi', 1], noi('en', null, 'pointAt'), ['delay', 1700, noi('en', null)], im('com', null)] },
        { goc: 't1.l6', focus: khung(-13.9, 1.62, -1.6, 6.3, 1), do: [['call', 'bom', 1], ['call', 'lua', 1], ['call', 'hoi', 1], ['call', 'dat', { keo: 1 }], noi('en', null, 'cheer'), ['rung', 'duoi', 900], im('com', null)] },
        { goc: 't1.l7', focus: khung(-13.9, 1.72, -1.5, 5.6, 2), do: [['call', 'dat', { keo: 0 }], ['call', 'bom', 1], ['call', 'lua', 1], ['call', 'hoi', 0], ['hide', 'gio/neo'], ['call', 'bay', K1, 2800], im('com', null, 'wave'), im('en', null), ['fly', 'sao', [-15.45, 1.9, -1.4], [-14, 1], 0.6], ['delay', 200, ['emit', 'dust', [-14, 0.06, -0.9], { n: 4, area: [0.8, 0.02, 0.1] }]]] },
        { goc: 't1.l8', focus: khung(-14.0, 3.42, -1.3, 2.85, 4, 24), do: [['hide', 'gio/neo'], ['call', 'bay', K2, 2300], ['call', 'lua', 0.8], noi('com', null, 'cheer'), ['delay', 1600, noi('com', null, 'pointAt')], im('en', null, 'cheer'), ['fly', 'sao', [-15.35, 3.95, -1.3], [-14, 1], 1.4]] },
      ] },
    // ═════ trang 2 · giữa trời xanh, làng bé xíu phía dưới
    { zone: 'b', light: 'day', title: 'Trên mây', travelMs: 5200,
      camera: khung(S1[0] + 0.1, 7.0, -1.9, 6.5, 15), close: khung(S1[0], 7.15, -1.6, 3.2, 12),
      startActors: { ...trongGio(S1, 'ba', 'com', 'en'), sao: { x: S1[0] - 1.45, y: 7.75, z: -1.1, yaw: 20 }, ngo: { x: -1.0, z: -0.42, yaw: -20 }, na: { x: -0.28, z: -0.55, yaw: -30 } },
      setup: [...nenBay, ['call', 'dat', { p: S1, di: 5150, k: 1, lua: 0.45, hoi: 0, keo: 0, cam: 1, neo: 0, may: 1, troi: 0 }]],
      cham: [{ goc: 't2.c1', at: [MAY[1][0] + 0.5, 5.8, -0.8], tu: 0, den: 1 }, { goc: 't2.c2', at: 'longchim', tu: 0, den: 4 }, { goc: 't2.c3', at: [S1[0] + 2.0, 8.35, -3], tu: 2, den: 3 }, { goc: 't2.c4', at: [1.95, 2.3, -2.9], tu: 5, den: 5 }],
      beats: [
        { goc: 't2.l1', do: [im('com', null), im('en', null)] },
        { goc: 't2.l2', focus: khung(S1[0] + 0.45, 6.95, -1.6, 3.9, 27, 4), do: [noi('com', null, 'pointAt'), ['delay', 1700, noi('com', null, 'cheer')], im('en', null), ['fly', 'sao', [S1[0] - 1.35, 7.55, -1.2], [-7, 1], 1.2]] },
        { goc: 't2.l3', focus: khung(S1[0] + 0.05, 7.42, -1.9, 3.5, 4, 3), do: [['call', 'cubay'], im('en', null, 'gasp'), ['delay', 700, noi('en', null, 'pointAt')], im('com', null)] },
        { goc: 't2.l4', focus: khung(S1[0] - 0.30, 7.28, -1.5, 2.5, 7, 9), do: [noi('com', null), ['delay', 900, ['call', 'nhin', 'com', 16]], ['delay', 1900, ['call', 'nhin', 'com', -14]], ['delay', 2800, ['call', 'nhin', 'com', 0]], ['delay', 1500, noi('com', null)], im('en', null)] },
        { goc: 't2.l5', focus: khung(S1[0] - 0.95, 7.38, -1.3, 2.5, 7, 4), do: [['fly', 'sao', [S1[0] - 1.38, 7.36, -0.85], [S1[0] - 0.8, 3], 1.4], ['delay', 300, noi('sao', [S1[0] - 0.8, 3], 'cheer')], im('com', null, 'clap'), im('en', null)] },
        { goc: 't2.l6', focus: khung(-3.5, 5.15, -2.1, 7.7, 17, -24), do: [['call', 'bay', S2, 3600], ['call', 'gio', 1], ['emit', 'petals', [-8.6, 6.6, -0.6], { ms: 2600, rate: 10, area: [0.6, 0.7, 0.4] }], ['fly', 'sao', [-6.85, 6.3, -0.45], [-5, 0], 1.0], im('com', null), im('en', null, 'pointAt')] },
        { goc: 't2.l7', focus: khung(-0.72, 0.40, -0.5, 2.75, 30, -14), do: [['call', 'gio', 1], ['call', 'bay', S3, 3000], ['call', 'lua', 0.2], ['call', 'khoc'], im('ngo', [-0.9, 2], 'gasp'), ['call', 'lac', 'ngo', { deg: 4, hz: 1.6, ms: 4200 }], im('na', 'ngo', 'reachTouch'), ['fly', 'sao', [-5.15, 4.0, -0.55], [-3, 0], 1.0]] },
        { goc: 't2.l8', focus: khung(-3.55, 3.48, -1.5, 2.7, 20, 2), do: [['call', 'gio', 1], ['call', 'khoc'], ['call', 'bay', S3, 600], noi('en', null, 'gasp'), ['delay', 800, ['call', 'nhin', 'en', 24]], ['delay', 800, noi('en', null, 'pointAt')], im('com', null), im('ngo', [-0.9, 2]), im('na', 'ngo')] },
        { goc: 't2.l9', focus: khung(-2.5, 3.05, -1.7, 6.7, 7, -12), do: [['call', 'nhin', 'en', 0], ['call', 'bay', S3, 500], ['call', 'khoc'], ['call', 'lua', 0, 700], noi('ba', null), im('com', null), im('en', null), im('na', [-3.2, 0], 'wave'), im('ngo', [-3, 1.2])],
          interactive: { type: 'slider', hint: '👇 Kéo từ từ cho bóng hạ xuống', from: '☁️', to: '🌱', goal: 0.97, focus: khung(-2.5, 3.05, -1.7, 6.7, 7, -12), steps: [...Array.from({ length: 24 }, (_, i) => ({ at: (i + 1) / 25, do: [['call', 'ha', (i + 1) / 25]] })), { at: 0.34, do: [['focus', khung(-2.3, 1.55, -1.7, 7.2, 7, -12)]] }, { at: 0.5, hint: '😊 Nhẹ nhàng thôi, gần tới đất rồi!', do: [['call', 'ha', 0.5], im('com', null, 'wave')] }].sort((a, b) => a.at - b.at), doneText: '🌱 Hạ cánh êm ru!', onDone: [['call', 'bay', LAND, 380], ['delay', 380, ['emit', 'dust', [-3.5, 0.06, -1.05], { n: 5, area: [0.8, 0.02, 0.1] }]], im('com', null, 'cheer')] } },
      ] },
    // ═════ trang 3 · trang trại của Na
    { zone: 'b', light: 'day', title: 'Trang trại của Na',
      camera: khung(-1.15, 1.02, -1.6, 5.6, 6), close: khung(-1.6, 0.72, -0.8, 3.2, 6),
      startActors: { ...trongGio(LAND, 'ba', 'com', 'en'), ngo: { x: -1.0, z: -0.42, yaw: -20 }, na: { x: -0.28, z: -0.55, yaw: -30 }, sao: { x: -4.75, y: 1.45, z: -1.1, yaw: 30 } },
      setup: [...nenBay, ['call', 'dat', { p: LAND, k: 1, lua: 0, hoi: 0, keo: 0, cam: 0, neo: 0, may: 0, troi: 1 }]],
      cham: [{ goc: 't3.c1', at: 'ngo', d: [0, 0.35, 0], tu: 1, den: 2 }, { goc: 't3.c2', at: 'ot', d: [0, 0.4, 0], tu: 7 }, { goc: 't3.c3', at: 'na', d: [0, 0.4, 0], tu: 0, den: 1 }, { goc: 't3.c4', at: [1.95, 1.05, -2.75], tu: 0, den: 1 }],
      beats: [
        { goc: 't3.l1', do: [['call', 'khoc'], noi('ngo', [-1.2, 2.5], 'gasp'), ['call', 'lac', 'ngo', { deg: 4, hz: 1.6, ms: 3600 }], im('na', 'ngo', 'reachTouch'), ['delay', 900, ['call', 'ra', 'en', [-4.05, -0.25], [-1.4, 0.8]]], ['delay', 1800, ['call', 'ra', 'com', [-2.0, -0.42], [-1.2, 0.3]]], ['delay', 2700, ['call', 'ra', 'ba', [-4.85, -0.62], [-3, 1]]]] },
        { goc: 't3.l2', focus: khung(-0.95, 0.60, -0.5, 2.55, 7, 0), do: [['call', 'ra', 'en', [-4.05, -0.25], [-1.4, 0.8]], ['delay', 900, ['call', 'ra', 'com', [-2.0, -0.42], [-1.2, 0.3]]], ['delay', 1900, ['call', 'ra', 'ba', [-4.85, -0.62], [-3, 1]]], ['call', 'khoc'], noi('na', [-1.0, 1.0]), ['delay', 1200, noi('na', [1.5, 1.2], 'pointAt')], im('ngo', [-1.1, 2.4]), im('com', 'ngo')] },
        { goc: 't3.l3', focus: khung(-2.95, 0.62, -1.5, 2.9, 9, 4), do: [['call', 'ra', 'en', [-4.05, -0.25], [-1.4, 0.8]], ['call', 'ra', 'com', [-2.0, -0.42], [-1.2, 0.3]], ['call', 'ra', 'ba', [-4.85, -0.62], [-3, 1]], ['rung', 'khan', 700], ['delay', 800, ['rung', 'khan', 1500]], ['delay', 1300, ['call', 'hatxi']], ['delay', 1500, im('com', [-2.8, 0.1], 'gasp')], ['delay', 1500, im('en', [-3.0, 0.4], 'gasp')], im('ba', 'khan')] },
        { goc: 't3.l4', focus: khung(-3.0, 0.86, -1.5, 3.0, 7, 4), do: [im('com', [-2.6, 0.8]), ['call', 'khoc', 0], ['rung', 'khan', 900]],
          interactive: { type: 'swipe', hint: '👆 Vuốt tung tấm khăn ra nào!', at: { at: [LAND[0] + 0.56, 0.62, LAND[2] + 0.4] }, size: 176, need: 620, focus: khung(-3.0, 0.86, -1.5, 3.0, 7, 4), during: [['rung', 'khan', 300]], duringMs: 320, settleMs: 300, doneText: '🦎 A! Ớt trốn trong giỏ!', onDone: [['call', 'khanbay'], ['delay', 120, ['call', 'ot']], ['delay', 500, im('ot', null, 'gasp')], ['delay', 300, ['fx', [LAND[0] + 0.56, 1.0, LAND[2] + 0.2]]], im('en', [-3.0, 0.6], 'gasp'), ['delay', 600, im('com', [-2.6, 0.8], 'gasp')]] } },
        { goc: 't3.l5', focus: khung(-3.0, 0.74, -1.5, 2.15, 6, 2), do: [['call', 'khoc', 0], ['call', 'khanbay'], ['call', 'ot'], noi('ot', null, 'gasp'), ['delay', 1100, ['call', 'lac', 'ot', { deg: 5, hz: 2, ms: 900 }]], ['delay', 2100, noi('ot', null)], im('ngo', [-2.4, 0.8]), im('com', [-2.4, 0.9])] },
        { goc: 't3.l6', focus: khung(-2.40, 0.66, -0.5, 2.4, 7, 7), do: [im('en', [-2.6, 0.9]), ['delay', 300, ['call', 'ra', 'ot', [-2.72, -0.42], [-2.2, 0.9], 760]], ['delay', 1200, noi('ot', [-2.1, 1.0])], ['delay', 1900, ['dang', 'ot', { r: [16, 0, 0], s: [1, 0.98, 1], y: 0 }, 500]], ['delay', 3300, ['dang', 'ot', null, 500]], ['walk', 'com', [-1.72, -0.40], [-2.4, 0.9], 1.4]] },
        { goc: 't3.l7', focus: khung(-2.2, 0.68, -0.45, 2.2, 6, 8), do: [['dang', 'ot', null, 200], ['call', 'ra', 'ot', [-2.72, -0.42], [-2.2, 0.9]], noi('com', [-2.2, 1.0], 'holdShow'), ['delay', 1600, noi('com', [-2.3, 0.9])], im('ot', [-1.9, 0.8])] },
        { goc: 't3.l8', focus: khung(-2.2, 0.68, -0.45, 2.5, 7, 8), do: [['call', 'ra', 'ot', [-2.72, -0.42], [-2.2, 0.9]], noi('ot', [-2.3, 2], 'cheer'), ['delay', 1500, noi('ot', [-1.6, 1.2], 'pointAt')], ['delay', 2300, ['emit', 'sparkle', { at: 'ot', d: [0, 0.10, 0.28] }, { n: 6 }]], im('com', [-2.2, 1.0], 'clap'), im('ngo', [-2.0, 0.6], 'clap'), im('na', [-2.0, 0.6])] },
      ] },
    // ═════ trang 4 · ba hàng ruộng
    { zone: 'c', light: 'day', title: 'Ba hàng ruộng', travelMs: 5400,
      camera: khung(C - 0.05, 0.92, -1.6, 5.3, 10), close: khung(C, 0.8, -1.2, 3.6, 8),
      startActors: { en: { x: C - 0.55, z: -0.42, yaw: 0 }, com: { x: C + 0.35, z: -0.42, yaw: 10 }, ot: { x: C + 1.35, z: -0.42, yaw: -15 }, na: { x: C - 1.45, z: -0.45, yaw: 15 }, ngo: { x: C - 2.15, z: -0.30, yaw: 20 }, sao: { x: C + 2.55, y: 1.6, z: -2.0, yaw: -20 } },
      setup: [['call', 'song'], nhaXa, ...nenDat.slice(1), ...giauCu, ...giauBap, ['hide', 'lemat']],
      cham: [{ goc: 't4.c1', at: 'laban', d: [0, 0.05, 0.05], tu: 2, den: 2 }, { goc: 't4.c2', at: 'ot', d: [0, 0.4, 0], tu: 5, den: 6 }, { goc: 't4.c3', at: 'kb1', d: [0, 0.34, 0.1], tu: 4, den: 5 }, { goc: 't4.c4', at: 'kg1', d: [0, 0.34, 0.1], tu: 5, den: 6 }],
      beats: [
        { goc: 't4.l1', do: [noi('en', [C - 0.4, 2], 'gasp'), ['delay', 1300, noi('en', [C + 0.6, 1.2], 'pointAt')], im('com', [C, 1.6]), im('na', [C, 1.5]), im('ngo', [C - 1, 1.5]), im('ot', [C + 0.8, 1.4])] },
        { goc: 't4.l2', focus: khung(C + 0.05, 0.86, -1.5, 4.2, 12), do: [noi('com', [C + 0.3, 2], 'holdShow'), ['delay', 1500, noi('com', [C - 0.9, 0.9], 'pointAt')], ['call', 'quethang'], im('en', 'com'), im('na', 'com')] },
        { goc: 't4.l3', focus: khung(C + 0.38, 0.62, -0.25, 1.75, 19, -10), do: [['show', 'laban'], ['hold', 'com', 'laban'], noi('com', [C + 0.3, 3], 'holdShow'), ['call', 'kim', 180], im('en', 'com'), im('na', 'com'), ['delay', 1800, ['emit', 'sparkle', [C - 2.98, 1.0, -4.3], { n: 10 }]]] },
        { goc: 't4.l4', focus: khung(C - 0.16, 1.04, -4.3, 4.1, 12), do: [['drop', 'com'], ['hide', 'laban'], ['walk', 'com', [C + 0.68, -3.80], [C + 0.3, -2], 4.6], ['delay', 2400, im('com', [C + 0.2, -2.2], 'pointAt')], ['fly', 'sao', [C + 2.25, 1.75, -4.3], [C, -2], 2.0]],
          interactive: { type: 'tap', hint: '👆 Chạm ba khóm lá ở hàng Bắc', focus: khung(C - 0.16, 1.04, -4.3, 4.1, 12), settleMs: 900, targets: KB.map((k) => ({ at: { at: k, d: [0, 0.2, 0.1] }, size: 84, do: [...bap(k), ['emit', 'leaves', { at: k, d: [0, 0.25, 0.1] }, { n: 3, color: 0 }], ['emit', 'star', { at: k, d: [0, 0.3, 0.15] }, { n: 5 }]] })), doneText: '🥬 Toàn bắp cải tròn xoe!', onDone: [im('com', [C + 0.3, -2], 'holdShow')] } },
        { goc: 't4.l5', focus: khung(C + 0.05, 0.78, -2.75, 3.7, 14), do: [...lop(KB, bap), ['walk', 'en', [C - 0.68, -2.34], [C - 0.4, -0.5], 3.4], ['walk', 'com', [C + 0.68, -2.34], [C + 0.3, -0.5], 3.4], ['walk', 'na', [C - 2.3, -2.36], [C - 1.3, -0.8], 3.2], ['fly', 'sao', [C + 2.2, 1.45, -2.9], [C, -1], 2.0]],
          interactive: { type: 'tap', hint: '👆 Chạm ba khóm lá ở hàng giữa', focus: khung(C + 0.05, 0.78, -2.75, 3.7, 14), settleMs: 1000, targets: KG.map((k) => ({ at: { at: k, d: [0, 0.2, 0.1] }, size: 84, do: [...cu(k), ['emit', 'sand', { at: k, d: [0, 0.1, 0.1] }, { n: 7, co: 1.6 }], ['emit', 'star', { at: k, d: [0, 0.3, 0.15] }, { n: 5 }]] })), doneText: '🥕 Toàn cà rốt cam!', onDone: [im('en', [C - 0.4, -0.5], 'holdShow'), ['delay', 500, im('ngo', [C - 1.5, 1.5], 'cheer')]] } },
        { goc: 't4.l6', focus: khung(C + 0.75, 0.56, -0.9, 2.6, 9, -14), do: [...ROW, ['walk', 'ot', [C + 0.10, -0.66], [C + 0.9, -0.2], 1.6], ['delay', 1100, ['walk', 'ot', [C + 0.55, -0.66], [C + 1.2, -0.15], 0.7]], ['delay', 1700, noi('ot', [C + 0.95, 1.2], 'pointAt')], ['delay', 1900, ['dang', 'ot', { r: [14, 0, 0], s: [1, 0.98, 1], y: 0 }, 500]], ['delay', 2600, ['emit', 'sparkle', { at: 'kn3', d: [0, 0.35, 0.1] }, { ms: 1800, rate: 10, area: [0.2, 0.08, 0.1] }]], ['delay', 2200, ['rung', 'kn3', 1200]], ['walk', 'com', [C + 2.1, -0.62], [C + 1.3, -0.1], 2.6], ['walk', 'ngo', [C - 1.15, -0.35], [C + 0.5, 0.2], 1.8]] },
        { goc: 't4.l7', focus: khung(C + 1.40, 0.50, -1.0, 2.35, 13, -14), do: [...ROW, ['dang', 'ot', { r: [8, 0, 0], s: [1, 1, 1], y: 0 }, 300], im('com', [C + 1.35, -0.1], 'bendPull'), im('ot', [C + 1.3, 0.1])],
          interactive: { type: 'swipe', hint: '👆 Vuốt cho tán lá mở ra!', at: { at: 'kn3', d: [0, 0.24, 0.15] }, size: 170, need: 760, focus: khung(C + 1.40, 0.50, -1.0, 2.35, 13, -14), drive: [['turn', 'kn3/trai', [0, 0, 66], [0, 0, 0]], ['turn', 'kn3/phai', [0, 0, -66], [0, 0, 0]]], doneText: '🦕 Thấy khủng long rồi!', onDone: [['emit', 'star', DINO, { n: 12 }], im('com', [C + 1.35, 0.4], 'cheer'), im('ot', [C + 1.2, 0.6], 'cheer')] } },
      ] },
    // ═════ trang 5 · hàng ruộng phía Nam
    { zone: 'c', light: 'day', title: 'Hàng ruộng phía Nam',
      camera: khung(C + 1.05, 0.80, -1.4, 3.9, 11, -10), close: khung(C + 0.6, 0.7, -0.7, 3.0, 7),
      startActors: { com: { x: C + 2.1, z: -0.62, yaw: -30 }, ot: { x: C + 0.55, z: -0.66, yaw: 30 }, en: { x: C + 1.35, z: -2.34, yaw: 0 }, na: { x: C - 0.75, z: -2.36, yaw: 20 }, ngo: { x: C - 1.15, z: -0.35, yaw: 60 }, sao: { x: C + 2.75, y: 1.35, z: -1.9, yaw: -25 } },
      setup: [['call', 'song'], nhaXa, ...nenDat.slice(1), ...ROW, ['turn', 'kn3/trai', [0, 0, 66], 0], ['turn', 'kn3/phai', [0, 0, -66], 0], ['hide', 'laban']],
      cham: [{ goc: 't5.c1', at: 'ngo', d: [0, 0.35, 0], tu: 3, den: 5 }, { goc: 't5.c2', at: 'na', d: [0, 0.4, 0], tu: 2, den: 4 }, { goc: 't5.c3', at: 'ot', d: [0, 0.4, 0], tu: 6, den: 7 }],
      beats: [
        { goc: 't5.l1', focus: khung(C + 1.50, 0.50, -1.25, 2.05, 15, -8), do: [im('com', [C + 1.35, 0.3], 'reachTouch'), im('ot', [C + 1.2, 0.3], 'gasp'), ['emit', 'sparkle', DINO, { ms: 2400, rate: 12, area: [0.22, 0.12, 0.1] }], ['delay', 600, ['rung', 'khunglong', 700]], ['delay', 1700, ['focus', khung(C + 1.42, 0.46, -1.25, 1.78, 17, -10)]]] },
        { goc: 't5.l2', focus: khung(C + 0.98, 0.52, -0.45, 2.3, 8, -16), do: [['walk', 'ot', [C - 0.1, -0.62], [C + 0.9, 0.4], 2.0], ['delay', 350, ['walk', 'ngo', [C + 1.22, -0.38], [C + 1.2, 2.5], 2.6]], ['delay', 1900, ['hold', 'ngo', 'khunglong']], ['delay', 2000, noi('ngo', [C + 1.2, 3], 'holdShow')], ['delay', 2600, ['call', 'lac', 'ngo', { deg: 6, hz: 2, ms: 1600 }]], ['delay', 2100, ['emit', 'hearts', { at: 'ngo', d: [0, 0.3, 0.1] }, { n: 5 }]], ['delay', 2000, im('com', [C + 1.7, 1], 'clap')]] },
        { goc: 't5.l3', focus: khung(C + 0.55, 0.60, -0.35, 2.3, 7, -16), do: [['hold', 'ngo', 'khunglong'], im('ngo', [C + 0.9, 2.4]), ['walk', 'na', [C + 0.45, -0.40], [C + 0.5, 2.5], 3.0], ['walk', 'ot', [C - 0.75, -0.55], [C + 0.3, 0.8], 2.0], ['delay', 2100, ['show', 'thechu']], ['delay', 2100, ['hold', 'na', 'thechu']], ['delay', 2200, noi('na', [C + 0.55, 3], 'holdShow')], im('com', [C + 1.3, 1])] },
        { goc: 't5.l4', focus: khung(C + 1.30, 0.55, -0.45, 2.45, 7, -16), do: [['show', 'thechu'], ['hold', 'na', 'thechu'], im('na', [C + 1.0, 1.4], 'holdShow'), noi('com', [C + 1.5, 2], 'cheer'), ['delay', 1500, noi('com', [C + 0.9, 0.9])], im('ngo', [C + 1.3, 2.4])] },
        { goc: 't5.l5', focus: khung(C + 0.78, 0.54, -0.40, 2.3, 7, -16), do: [['hold', 'na', 'thechu'], noi('na', [C + 1.2, 1.6], 'holdShow'), ['delay', 300, ['call', 'lac', 'na', { deg: 5, hz: 2, ms: 1300 }]], ['emit', 'star', { at: 'na', d: [0, 0.4, 0.1] }, { n: 7 }], im('com', [C + 1.3, 1.4], 'clap')] },
        { goc: 't5.l6', focus: khung(C + 1.22, 0.42, -0.35, 1.65, 7, -16), do: [['drop', 'na'], ['hide', 'thechu'], ['hold', 'ngo', 'khunglong'], noi('ngo', [C + 1.2, 3], 'holdShow'), ['delay', 700, ['call', 'lac', 'ngo', { deg: 9, hz: 3, ms: 1700 }]], ['delay', 800, ['emit', 'star', { at: 'khunglong', d: [0, 0.15, 0.05] }, { n: 6 }]], im('na', [C + 1, 1.4], 'clap'), im('com', [C + 1.4, 1.4], 'clap')] },
        { goc: 't5.l7', focus: khung(C + 1.15, 0.98, -2.5, 3.15, 12), do: [noi('en', [C + 1.3, 2], 'pointAt'), ['call', 'quethang'], ['delay', 1700, noi('en', [C + 1.2, 2], 'cheer')], im('ngo', [C + 1.1, 2.5]), im('na', [C + 0.8, 2])] },
        { goc: 't5.l8', focus: khung(C - 0.30, 0.62, -0.5, 2.2, 7, -30), do: [noi('ot', [C - 0.4, 2], 'pointAt'), ['delay', 1200, noi('ot', [C - 0.5, 2.5], 'cheer')], ['emit', 'sparkle', { at: 'ot', d: [0, 0.10, 0.28] }, { ms: 1600, rate: 9, area: [0.08, 0.05, 0.03] }], im('na', [C - 0.1, 1.2], 'clap')] },
      ] },
    // ═════ trang 6 · vũng bùn
    { zone: 'b', light: 'golden', title: 'Vũng bùn', travelMs: 5600,
      camera: khung(0.95, 0.98, -1.7, 5.7, 7), close: khung(1.4, 0.72, -1.0, 3.4, 8),
      startActors: { na: { x: 2.35, z: -0.18, yaw: -10 }, com: { x: 0.92, z: -0.14, yaw: 10 }, ngo: { x: 0.18, z: -0.28, yaw: 20 }, ot: { x: 1.52, z: -0.02, yaw: 0 }, en: { x: 3.55, z: -0.42, yaw: -25 }, ba: { x: -1.15, z: -0.75, yaw: 20 }, sao: { x: 3.35, y: 1.65, z: -1.9, yaw: -20 } },
      setup: [['call', 'song'], nhaXa, ...nenDat.slice(1), ...ungGhe],
      cham: [{ goc: 't6.c1', at: 'na', d: [0, 0.4, 0], tu: 2, den: 3 }, { goc: 't6.c2', at: 'ba', d: [0, 0.5, 0], tu: 0, den: 1 }, { goc: 't6.c3', at: 'ngo', d: [0, 0.3, 0], tu: 3, den: 4 }, { goc: 't6.c4', at: 'sao', d: [0, 0.28, 0], tu: 2, den: 3 }],
      beats: [
        { goc: 't6.l1', do: [noi('na', [2.2, 2], 'cheer'), ['delay', 1300, noi('na', [1.9, 0.4], 'pointAt')], im('com', [1.5, 2]), im('ngo', [1.4, 1.5], 'cheer'), im('ot', [1.9, 1.6]), im('en', [2, 1])] },
        { goc: 't6.l2', focus: khung(-1.38, 0.74, -1.35, 2.95, 9, -26), do: [['walk', 'ba', [-2.12, -1.35], [-1.0, 0.3], 1.8], ['delay', 1100, noi('ba', [-1.2, 0.2], 'pointAt')], im('com', [0.2, 0.8]), im('ngo', [-0.2, 1.2])],
          interactive: { type: 'tap', hint: '👢 Chạm từng đôi ủng cho các bạn', focus: khung(-1.38, 0.74, -1.35, 2.95, 9, -26), settleMs: 900, targets: ['ngo', 'com', 'ot', 'na'].map((id) => ({ at: [UX[id], 0.40, -1.95], size: 62, do: diUng(id) })), doneText: '👢 Ai cũng có ủng rồi!', onDone: [im('com', [0.9, 3], 'cheer'), im('ngo', [0.3, 3], 'cheer'), im('ot', [1.5, 3], 'cheer'), im('na', [2.2, 3], 'cheer')] } },
        { goc: 't6.l3', focus: khung(1.78, 0.62, -1.15, 3.5, 11), do: [...Object.keys(UNG).map((id) => ['call', 'ung', id]), ...Object.entries(CHO).map(([id, p], i) => ['walk', id, p, [p[0], 3], 2.0 + i * 0.1]), ['walk', 'ba', [-0.95, -0.75], [1.2, 0.6], 1.8], ['walk', 'en', [4.35, -0.30], [2.6, 0.2], 1.2], ['fly', 'sao', [3.5, 1.55, -1.95], [2, 1], 1.2]],
          interactive: { type: 'nhip', hint: '💦 Chạm cho cả nhóm nhảy bõm!', at: { at: [MX, 0.34, MZ + 0.15] }, so: 8, nhom: 4, size: 150, focus: khung(1.78, 0.62, -1.15, 3.5, 11), each: [['call', 'nhayun', 1]], eachNhom: [[['call', 'lem', 1]], [['emit', 'splash', [MX, 0.1, MZ], { n: 24, area: [0.9, 0.02, 0.3], co: 2.2 }]]], doneText: '💦 Bõm! Bõm! Vui quá!', onDone: [['call', 'lem', 1], ...['com', 'ngo', 'na', 'ot'].map((id) => im(id, [CHO[id][0], 3], 'cheer'))] } },
        { goc: 't6.l4', focus: khung(1.25, 0.60, -1.15, 2.45, 8), do: [...Object.keys(UNG).map((id) => ['call', 'ung', id]), ['call', 'lem', 1], noi('com', [1.35, 3], 'cheer'), ['call', 'nhayun', 1], ['delay', 1100, ['call', 'nhayun', 2]], ['delay', 2200, noi('com', [1.1, 2.6])], im('ngo', [0.8, 3], 'cheer'), im('ot', [1.9, 3], 'cheer')] },
        { goc: 't6.l5', focus: khung(2.05, 0.66, -0.95, 2.35, 8), do: [...Object.keys(UNG).map((id) => ['call', 'ung', id]), ['call', 'lem', 1], noi('ot', [2.05, 3], 'holdShow'), ['delay', 1300, noi('ot', [2.1, 3], 'cheer')], ['call', 'lac', 'ot', { deg: 5, hz: 2.4, ms: 1900 }], im('com', [1.7, 1.5], 'clap'), im('na', [2.4, 1.5], 'clap')] },
        { goc: 't6.l6', focus: khung(1.34, 0.53, -0.15, 1.66, 4), do: [...Object.keys(UNG).map((id) => ['call', 'ung', id]), ['call', 'lem', 1], ['walk', 'com', [1.30, -0.16], [1.3, 3], 1.5], ['delay', 1300, ['call', 'bando', 7]], ['delay', 2300, ['call', 've', 7]], ['delay', 1900, ['emit', 'sparkle', { at: 'com', d: [0, 0.1, 0.35] }, { ms: 2600, rate: 12, area: [0.3, 0.2, 0.05] }]], im('ngo', [0.9, 2]), im('ot', [1.6, 2]), im('na', [2.2, 2]), ['walk', 'en', [2.25, -0.42], [1.6, 1.4], 1.5], ['fly', 'sao', [0.62, 1.10, -0.40], [1.2, 1.2], 1.9]] },
        { goc: 't6.l7', focus: khung(1.72, 0.55, -0.10, 1.95, 4), do: [['call', 'bando', 7, 'com', { moi: 1 }], noi('en', [1.9, 2.4], 'cheer'), ['delay', 1300, noi('en', [1.3, 1.2], 'pointAt')], im('com', [1.4, 3], 'holdShow')] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: khung(1.55, 0.72, -0.7, 3.5, 7), do: [['call', 'bando', 7, 'com', { moi: 1 }], im('en', [1.9, 3]), ['fly', 'sao', [0.45, 1.25, -0.5], [1.4, 2], 1.4]], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: khung(1.05, 0.72, -0.2, 3.05, 5), do: [['call', 'bando', 7, 'com', { moi: 1 }], im('com', [1.4, 3], 'holdShow'), im('en', [1.9, 3], 'cheer'), im('na', [2.4, 3], 'cheer'), im('ngo', [0.8, 3], 'cheer'), im('ot', [1.9, 3], 'cheer'), ['emit', 'confetti', [1.5, 2.2, -0.2], { ms: 3000, rate: 14, area: [1.3, 0.2, 0.4] }]] },
      ] },
  ],
};
calls.nhin = ({ world, cast, now }, id, deg = 0, ms = 500) => { const g = cast.actors[id]?.__xe; if (!g) return; const goc = GHE[id]?.[3] || 0; g.d = [...g.d]; g.d[3] ||= 0; const d = g.d, d0 = d[3], me = g.xoay = {}; if (now) { d[3] = goc + deg; return; } world.tween(ms, (k) => { if (g.xoay === me) d[3] = lerp(d0, goc + deg, em(k)); }); };
delete calls.bom2;
