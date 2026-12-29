// Chương 16 · Siêu Đố Chia.  a: trường quay nhà kính vòm trên trạm vũ trụ, bên đỏ ngôi sao, bên xanh chiếc lá (x -12) · b: đài ngắm hành tinh vành khuyên (x 0) · c: tiểu hành tinh, hố của Bé Dư, cầu vồng sao, bục cúp (x 12)
// Vua đúng cả năm câu mà năm lần đều nhảy lên chuông đội xanh, mỗi lần một kiểu; thẻ phép chia bay thật, bé kéo vệt sáng nối thành đôi; Dẻo túm nhầm đuôi sao chổi, đánh rơi tấm thẻ 7 : 7, Bé Dư nhặt được.
import { TAY_NGHE as T } from '../shared/tay-nghe.js?v=1';
let tieng = () => {}; if (typeof document !== 'undefined') import('../shared/tro-moi.js?v=1').then((m) => { tieng = m.tieng; }).catch(() => {});      // tiếng dùng chung; công cụ chạy ngoài trình duyệt thì thôi
const A = -12, B = 0, C = 12, V = 'deoem', D2R = Math.PI / 180;
const khung = (x, y, z, dist, pitch = 5, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 41, up: up ?? 0.06 });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true];
const im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const DOI = ['call', 'doi', 'vuongmien', V], muot = (t) => t * t * (3 - 2 * t), kep = (t, a = 0, b = 1) => Math.max(a, Math.min(b, t)), nay = (k) => { const x = kep(k); return 1 + 2.4 * (x - 1) ** 3 + 1.4 * (x - 1) ** 2; }, tron = (a, b, k) => a + (b - a) * k;

// ═════════════ chỗ đặt đồ
const CH = { cdo: { p: [A - 1.50, -0.62], k: 0.92 }, cxanh: { p: [A + 1.26, -0.62], k: 1.12 }, cxanh2: { p: [B - 1.42, -0.62], k: 1.12 }, cdo3: { p: [C - 2.72, -0.72], k: 1.0 }, cxanh3: { p: [C + 2.62, -1.50], k: 1.12 } };      // chuông: đỏ có ngôi sao, xanh có chiếc lá và to hơn một tí
const CHAN = [A + 0.52, -0.36], BANG = { bang: [A, 1.86, -2.62, 1], bang2: [B - 2.62, 1.50, -2.15, 0.62], bang3: [C - 2.75, 1.60, -2.30, 0.80] };
const HT = [B + 0.10, 1.92, -3.45], HO = [C + 1.35, -1.20], CUP = [C - 0.50, 0.29, -1.02];
// mười bốn tấm thẻ: a* quanh hành tinh, k* ở tiểu hành tinh. ben 0 viền vàng, ben 1 viền lam
const CHU = { a1: '40 : 8', a2: '14 : 7', a3: '21 : 3', a4: '50 : 10', a5: '18 : 9', a6: '70 : 10', k1: '27 : 9', k2: '24 : 4', k3: '36 : 9', k4: '6 : 2', k5: '48 : 8', k6: '28 : 7', k7: '1', k8: '7 : 7' };
const DOI_ = { 1: ['a1', 'a4', '= 5'], 2: ['a2', 'a5', '= 2'], 3: ['a3', 'a6', '= 7'], 4: ['k1', 'k4', '= 3'], 5: ['k2', 'k5', '= 6'], 6: ['k3', 'k6', '= 4'], 7: ['k7', 'k8', '= 1'] };
const O = { a1: [B - 1.72, 2.62, -1.85], a2: [B - 2.42, 1.86, -1.75], a3: [B - 1.74, 1.08, -1.65], a5: [B + 1.90, 2.62, -1.85], a6: [B + 2.60, 1.86, -1.75], a4: [B + 1.92, 1.08, -1.65],
  k1: [C - 2.42, 2.42, -1.75], k6: [C - 1.10, 2.62, -1.80], k2: [C + 0.22, 2.42, -1.75], k5: [C - 2.42, 1.50, -1.60], k3: [C - 1.10, 1.66, -1.65], k4: [C + 0.22, 1.50, -1.60], k7: [C + 1.52, 2.05, -1.70] };
const NGHI = { 1: [B - 1.30, 2.98, -2.4], 2: [B + 0.10, 3.20, -2.4], 3: [B + 1.50, 2.98, -2.4], 4: [C - 1.80, 2.72, -2.7], 5: [C - 0.35, 3.00, -2.7], 6: [C + 1.10, 2.72, -2.7], 7: [C - 0.35, 2.25, -2.4] };

// ═════════════ vẽ chữ, vẽ bảng
const KHO = {};
function anh(w, h, ve, ma) { if (ma && KHO[ma]) return KHO[ma]; const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); ve(g, w, h); const t = new pc.Texture(pc.Application.getApplication().graphicsDevice, { width: w, height: h, format: pc.PIXELFORMAT_SRGBA8 ?? pc.PIXELFORMAT_RGBA8, mipmaps: true }); t.addressU = t.addressV = pc.ADDRESS_CLAMP_TO_EDGE; t.setSource(c); const o = { t, g, c, w, h }; if (ma) KHO[ma] = o; return o; }
function son(t, trong) { const m = new pc.StandardMaterial(); m.useLighting = false; m.useFog = false; m.diffuse = new pc.Color(0, 0, 0); m.emissive = new pc.Color(1, 1, 1); m.emissiveMap = t; if (trong) { m.opacityMap = t; m.opacityMapChannel = 'a'; m.blendType = pc.BLEND_NORMAL; m.depthWrite = false; m.cull = pc.CULLFACE_NONE; } m.__unlit = true; m.update(); return m; }
let luoi = null; function tam(m, w, h) { const d = pc.Application.getApplication().graphicsDevice; if (!luoi) { luoi = new pc.Mesh(d); luoi.setPositions([-0.5, -0.5, 0, 0.5, -0.5, 0, 0.5, 0.5, 0, -0.5, 0.5, 0]); luoi.setNormals([0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1]); luoi.setUvs(0, [0, 1, 1, 1, 1, 0, 0, 0]); luoi.setIndices([0, 1, 2, 0, 2, 3]); luoi.update(); } const e = new pc.Entity('Tam'); e.addComponent('render', { meshInstances: [new pc.MeshInstance(luoi, m)], castShadows: false, receiveShadows: false }); e.setLocalScale(w, h, 1); return e; }
const FONT = (px) => `900 ${px}px "Baloo 2","Nunito","Be Vietnam Pro",system-ui,sans-serif`;
const saoVe = (g, x, y, r, c) => { g.fillStyle = c; g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * 0.48 : r; g.lineTo(x + q * Math.cos(a), y + q * Math.sin(a)); } g.fill(); };
const laVe = (g, x, y, r, c, gan = '#3f9c70') => { g.save(); g.translate(x, y); g.rotate(0.5); g.fillStyle = c; g.beginPath(); g.moveTo(0, -r); g.bezierCurveTo(r * 0.95, -r * 0.45, r * 0.75, r * 0.7, 0, r); g.bezierCurveTo(-r * 0.75, r * 0.7, -r * 0.95, -r * 0.45, 0, -r); g.fill(); g.strokeStyle = gan; g.lineWidth = r * 0.12; g.lineCap = 'round'; g.beginPath(); g.moveTo(0, -r * 0.6); g.lineTo(0, r * 0.75); g.moveTo(0, r * 0.05); g.lineTo(r * 0.36, -r * 0.25); g.moveTo(0, r * 0.35); g.lineTo(-r * 0.36, r * 0.05); g.stroke(); g.restore(); };
const hop = (g, x, y, w, h, r, c) => { g.fillStyle = c; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); };
function meoVe(g, x, y, r) { g.fillStyle = '#f6b46c'; g.beginPath(); g.moveTo(x - r, y - r * 0.2); g.lineTo(x - r * 0.86, y - r * 1.2); g.lineTo(x - r * 0.2, y - r * 0.8); g.lineTo(x + r * 0.2, y - r * 0.8); g.lineTo(x + r * 0.86, y - r * 1.2); g.lineTo(x + r, y - r * 0.2); g.fill(); g.beginPath(); g.ellipse(x, y, r * 1.05, r * 0.88, 0, 0, 7); g.fill(); g.fillStyle = '#fff2dc'; g.beginPath(); g.ellipse(x, y + r * 0.34, r * 0.5, r * 0.36, 0, 0, 7); g.fill(); g.fillStyle = '#3c3450'; for (const s of [-1, 1]) { g.beginPath(); g.ellipse(x + s * r * 0.42, y - r * 0.08, r * 0.13, r * 0.2, 0, 0, 7); g.fill(); } g.fillStyle = '#e8708c'; g.beginPath(); g.ellipse(x, y + r * 0.17, r * 0.11, r * 0.08, 0, 0, 7); g.fill(); g.strokeStyle = '#3c3450'; g.lineWidth = r * 0.06; g.lineCap = 'round'; g.beginPath(); g.arc(x - r * 0.13, y + r * 0.28, r * 0.13, 0, 3.1); g.moveTo(x + r * 0.26, y + r * 0.28); g.arc(x + r * 0.13, y + r * 0.28, r * 0.13, 0, 3.1); for (const s of [-1, 1]) for (const d of [0.12, 0.34]) { g.moveTo(x + s * r * 0.62, y + r * d); g.lineTo(x + s * r * 1.32, y + r * (d * 1.5 - 0.08)); } g.stroke(); }
function caVe(g, x, y, r) { g.fillStyle = '#8ccce4'; g.beginPath(); g.ellipse(x, y, r, r * 0.55, 0, 0, 7); g.moveTo(x + r * 0.8, y); g.lineTo(x + r * 1.5, y - r * 0.5); g.lineTo(x + r * 1.5, y + r * 0.5); g.fill(); g.fillStyle = '#3c3450'; g.beginPath(); g.arc(x - r * 0.5, y - r * 0.1, r * 0.1, 0, 7); g.fill(); }
const chuVe = (g, s, x, y, px, c, canh = 'center') => { g.font = FONT(px); g.textAlign = canh; g.textBaseline = 'middle'; g.fillStyle = c; g.fillText(s, x, y + px * 0.05); };
function veBang(g, W, H, b, t) {
  const n = 1 - 0.80 * b.toi, nh = b.nhay ? kep((t - b.nhay) / 0.55) : 1, sang = t - (b.nhay || -9) < 3.2 && b.nhay; g.globalAlpha = 1; g.fillStyle = '#26305e'; g.fillRect(0, 0, W, H); g.globalAlpha = n;
  // màn đáp án
  hop(g, 16, 14, W - 32, 176, 22, '#fff8ea'); const m = b.man;
  if (m === 'meo') { chuVe(g, 'Đáp án:', 190, 102, 62, '#5c4a8c'); meoVe(g, 452, 106, 62); } else if (m === 'ca') { meoVe(g, 210, 106, 58); chuVe(g, '+', 318, 100, 60, '#5c4a8c'); caVe(g, 424, 104, 50); }
  else if (m === 'banh') { for (let i = 0; i < 10; i++) { const x = 84 + (i % 5) * 76, y = 62 + Math.floor(i / 5) * 78; g.fillStyle = '#e2a060'; g.beginPath(); g.arc(x, y, 31, 0, 7); g.fill(); g.fillStyle = '#fbd898'; g.beginPath(); g.arc(x, y - 4, 24, 0, 7); g.fill(); saoVe(g, x, y - 4, 11, '#f0826c'); } chuVe(g, '→', 474, 98, 60, '#5c4a8c'); g.fillStyle = '#f2b83c'; g.beginPath(); g.moveTo(518, 134); g.lineTo(510, 66); g.lineTo(536, 96); g.lineTo(556, 54); g.lineTo(576, 96); g.lineTo(602, 66); g.lineTo(594, 134); g.fill(); }
  else if (m === 'sao') { saoVe(g, 190, 104, 52, '#ffc84a'); saoVe(g, 320, 98, 66, '#f0826c'); saoVe(g, 450, 104, 52, '#ffc84a'); } else if (m) { chuVe(g, 'Đáp án', 178, 102, 58, '#5c4a8c'); chuVe(g, String(m), 448, 98, 150, '#e8604c'); }
  // điểm hai đội: đỏ ngôi sao, xanh chiếc lá
  const cao = b.dong3 ? 78 : 126; for (const [i, c, so] of [[0, '#e8604c', b.do], [1, '#3f9c70', b.xanh]]) { const x = 16 + i * (W / 2 - 10), w = W / 2 - 22; hop(g, x, 204, w, cao, 22, c); if (i && sang && Math.floor(t * 7) % 2) { g.strokeStyle = '#fff2a0'; g.lineWidth = 12; g.beginPath(); g.roundRect(x + 5, 209, w - 10, cao - 10, 18); g.stroke(); } const k = b.dong3 ? 0.62 : 1, y = 204 + cao / 2; if (i) laVe(g, x + 82, y, 44 * k, '#d4f4c4'); else saoVe(g, x + 82, y + 3, 48 * k, '#ffe08a'); chuVe(g, String(so), x + 208, y, (i ? tron(190, 112, nh) : 112) * k, '#fffdf4'); }
  if (b.dong3) { const o = b.toi < 0.5 ? 1 : 0.45 + 0.55 * Math.abs(Math.sin(t * 2.6)); g.globalAlpha = o; hop(g, 16, 292, W - 32, 62, 20, '#a98ad6'); chuVe(g, 'Đội thứ ba · Dư', 44, 323, 40, '#fffdf4', 'left'); chuVe(g, '1', W - 70, 323, 54, '#ffe99a'); }
  g.globalAlpha = 1;
}

// ═════════════ BỘ NÃO: người bay (K), khớp (X), chuông (B), thẻ (T), bảng (bg), sao chổi (sc)
const goc = (n) => (n.__g0 ||= { p: n.getLocalPosition().clone(), s: n.getLocalScale().clone() }), QE = (x, y, z) => new pc.Quat().setFromEulerAngles(x, y, z);
function bay(ctx) {
  const { world, cast } = ctx, st = world.__bay ||= { t: 0, K: {}, X: {}, B: {}, T: {}, L: [], bg: { man: null, do: 0, xanh: 0, toi: 0, dong3: 0, nhay: 0 }, sc: null, ve: 1 }; st.cast = cast; if (st.chay) return st; st.chay = true; const app = pc.Application.getApplication();
  for (const k of Object.keys(CH)) st.B[k] = { q: 1, v: 0, lift: 0, vl: 0, dich: 0, de: 0 };
  // chữ trên thẻ: to, đậm, nền kem
  for (const [k, s] of Object.entries(CHU)) { const e = world.props[k]; const a = anh(420, 232, (g, w, h) => { g.fillStyle = '#fffaf0'; g.fillRect(0, 0, w, h); if (k === 'k7') { chuVe(g, 'Đáp án là', w / 2, 50, 58, '#5c4a8c'); chuVe(g, '1', w / 2, 154, 170, '#e8604c'); } else { g.font = FONT(148); const r = g.measureText(s).width; chuVe(g, s, w / 2, h / 2, Math.min(148, 148 * 396 / r), '#3c3450'); } }, 'the' + k); const q = tam(son(a.t), 0.815, 0.45); e.addChild(q); q.setLocalPosition(0, 0, 0.030); st.T[k] = { m: 'an', p: [0, 0, 0], s: 0.01, yaw: 0, roll: 0 }; }
  const man = anh(640, 366, (g, w, h) => veBang(g, w, h, st.bg, 0)); st.man = man; const mm = son(man.t); st.mm = mm; for (const k of Object.keys(BANG)) { const q = tam(mm, 2.36, 1.17); world.props[k].addChild(q); q.setLocalPosition(0, 0, 0.066); }
  app.on('update', (dt) => { let d = Math.min(0.25, dt); st.t += d; capNhat(ctx, st, d); });
  const xoay = (b, x, y, z) => b && b.e.setLocalRotation(QE(x, y, z).mul(b.bq));
  // bàn tay với tới đúng một chỗ: quay cánh tay về phía ấy, kéo dài vừa đủ (tay Dẻo dài .31 m)
  const nam = (a, o) => { a.__namOn = 1; for (const [k, p] of Object.entries(o)) { const b = a.bones[k], w = b.e.getPosition(), d = new pc.Vec3(p[0] - w.x, p[1] - w.y, p[2] - w.z), L = d.length(), u = b.bq.transformVector(new pc.Vec3(0, -1, 0)); b.e.parent.getRotation().clone().invert().transformVector(d.normalize(), d); const c = new pc.Vec3().cross(u, d), q = new pc.Quat(c.x, c.y, c.z, 1 + u.dot(d)).normalize(); b.e.setLocalRotation(q.mul(b.bq)); b.e.setLocalScale(b.bs[0], b.bs[1] * L / 0.31, b.bs[2]); } };
  app.on('prerender', () => {
    for (const [id, K] of Object.entries(st.K)) { const a = cast.actors[id], o = K.o; if (!o || !a?.wrap.enabled) continue; const yq = QE(0, o.yaw || 0, 0), r = o.r || [0, 0, 0], rq = QE(...r), h = o.piv || 0, c = new pc.Vec3(0, h, 0), v = rq.transformVector(c.clone()), d = yq.transformVector(new pc.Vec3(-v.x, h - v.y, -v.z)); a.wrap.setLocalPosition(...o.p); a.holder.setLocalPosition(d.x, d.y, d.z); a.holder.setLocalRotation(yq.clone().mul(rq)); a.holder.setLocalScale(...(o.s || [1, 1, 1])); if (a.shadow) { a.shadow.enabled = !o.bong0; } }
    for (const [id, x] of Object.entries(st.X)) { const a = cast.actors[id], b = a?.bones; if (!b || !x || !a.wrap.enabled) continue; if (x.chan !== undefined) { const l = (x.dap || 0) * Math.sin(st.t * 5); xoay(b.legA, x.chan + l, 0, x.doang || 0); xoay(b.legB, x.chan - l, 0, -(x.doang || 0)); } if (x.dau || x.dauy) xoay(b.head, x.dau || 0, x.dauy || 0, 0); if (x.tayA) xoay(b.armA, ...x.tayA); if (x.tayB) xoay(b.armB, ...x.tayB); if (x.nam) nam(a, x.nam); }
    { const a = cast.actors.deo; if (a?.__namOn && !st.X.deo?.nam) { a.__namOn = 0; for (const k of ['armA', 'armB']) a.bones[k].e.setLocalScale(...a.bones[k].bs); } }
  });
  return st;
}
const dinh = (st, k) => { const b = st.B[k], c = CH[k]; return (k[0] === 'c' && k.length < 7 && k !== 'cdo3' ? 0.045 : 0) + c.k * (0.232 + 0.238 * b.q) + b.lift; };      // mặt trên của chuông, lên xuống theo lò xo
function capNhat(ctx, st, dt) {
  const { world, cast } = ctx, t = st.t;
  // chuông: vòm lún rồi bật
  for (const [k, b] of Object.entries(st.B)) { for (let i = 0, h = dt / 4; i < 4; i++) { b.v += (-520 * (b.q - (1 - b.de)) - 13 * b.v) * h; b.q = kep(b.q + b.v * h, 0.30, 1.5); b.vl += (-160 * (b.lift - b.dich) - 5.5 * b.vl) * h; b.lift = Math.max(0, b.lift + b.vl * h); } const e = world.props[k], c = CH[k]; if (!e) continue; const n = e.__nap ||= e.findByName('nap'), l = e.__lx ||= e.findByName('loxo'); if (!n || !l) continue; const g = b.q, N = goc(n), M = goc(l), r = 1 + (1 - g) * 0.45; n.setLocalPosition(N.p.x, N.p.y + b.lift / c.k, N.p.z); n.setLocalScale(N.s.x * r, N.s.y * g, N.s.z * r); n.setLocalEulerAngles(0, 0, b.rung ? Math.sin(t * 31) * 7 : b.moi ? Math.sin(t * 9) * 5 : 0); l.setLocalScale(M.s.x, M.s.y * Math.max(0.12, b.lift / c.k / 0.2 * 1.06), M.s.z); }
  // người do chương tự lái
  for (const [id, K] of Object.entries(st.K)) { const a = cast.actors[id]; if (!a || !a.wrap.enabled) continue; const o = K.f(t - K.t0, K); if (!o) continue; K.o = o; a.waypoints = []; a.__put = true; a.ignoreCollisions = true; a.crowdAside = performance.now() + 2000; a.curX = o.p[0]; a.curZ = o.p[2]; if (!a.__san) { a.__san = a.heightFn; a.heightFn = () => a.__cao; } a.curY = a.groundY = a.__cao = o.chanY ?? o.p[1]; a.curYaw = a.goalYaw = o.yaw || 0; a.__dang = a.__dangNow = a.__nhun = null; }
  // sao chổi
  const s = world.props.saochoi; if (s) { const p = st.sc?.f(t - st.sc.t0); if (p) { s.enabled = true; s.__touched = true; s.setPosition(p[0], p[1], p[2]); s.setEulerAngles(0, 0, p[3] + Math.sin(t * 7) * 2.5); const k = p[4] ?? 1; s.setLocalScale(k, k, k); } else s.enabled = false; }
  { const e = world.props.taydu; if (e) { const k = st.tay; e.enabled = Boolean(k); if (k) { e.__touched = true; const u = nay((t - k.t0) / 0.7), q = k.xuong ? 1 - muot(kep((t - k.xuong) / 0.45)) : 1; st.tayY = -0.62 + 0.68 * u * q; e.setPosition(HO[0], st.tayY, HO[1] + 0.05); e.setEulerAngles(0, 0, Math.sin(t * 3.4) * 9); e.setLocalScale(1.42, 1.42, 1.42); } } }
  // thẻ
  for (const [k, c] of Object.entries(st.T)) theoThe(ctx, st, k, c, dt);
  // bảng: bay lơ lửng, cánh quạt quay
  for (const [k, p] of Object.entries(BANG)) { const e = world.props[k]; if (!e) continue; const co = p[3], an = st.an || {}, y = p[1] + (st['y' + k] = (st['y' + k] ?? (an[k] || 0)) + ((an[k] || 0) - (st['y' + k] ?? 0)) * (st.anNgay ? 1 : 1 - Math.exp(-dt * 2.6))) + Math.sin(t * 1.6) * 0.03; e.setPosition(p[0], y, p[2]); e.setLocalScale(co, co, co); e.setLocalEulerAngles(3, 0, Math.sin(t * 1.1) * 0.9 + (st.bg.nhay && t - st.bg.nhay < 0.6 ? Math.sin(t * 40) * 1.6 : 0)); for (const n of ['quatA', 'quatB']) (e['__' + n] ||= e.findByName(n))?.setLocalEulerAngles(0, t * 900, 0); }
  st.anNgay = 0; { const b = st.bg, nh = b.nhay && t - b.nhay < 3.6; if (b.toiD !== undefined && b.toi !== b.toiD) { b.toi = Math.abs(b.toiD - b.toi) < 0.02 ? b.toiD : b.toi + Math.sign(b.toiD - b.toi) * dt * 0.45; st.ve = 1; } if (st.ve || ((nh || b.dong3) && t - (st.tv || 0) > 0.07)) { st.ve = 0; st.tv = t; veBang(st.man.g, 640, 366, b, t); st.man.t.setSource(st.man.c); } }
  // chữ bật: KENG!, dấu hỏi, +1
  for (const q of st.L) { if (!q.e.enabled) continue; const u = t - q.t0; if (u < 0) { q.e.setLocalScale(0.001, 0.001, 0.001); continue; } if (u >= q.ms) { q.e.enabled = false; continue; } const p = q.p(u), z = q.co * (u < 0.3 ? nay(u / 0.3) : 1) * (u > q.ms - 0.22 ? (q.ms - u) / 0.22 : 1); q.e.setPosition(...p); q.e.setEulerAngles(0, 0, q.xoay + Math.sin(u * q.lac) * 7); q.e.setLocalScale(Math.max(0.001, z * q.w), Math.max(0.001, z * q.h), 1); }
}
function theoThe(ctx, st, k, c, dt) {
  const { world, cast } = ctx, e = world.props[k], t = st.t, i = k.charCodeAt(1) + (k[0] === 'k' ? 3 : 0); if (!e) return; if (c.m === 'an') { e.enabled = false; c.hien = 0; return; } const u = t - c.t0; let p, yaw = 0, roll = 0, s = c.co || 1, kf = 6;
  if (c.m === 'quanh') { const a = (c.i / 6) * Math.PI * 2 + t * 0.75; p = [HT[0] + 2.55 * Math.cos(a), 1.95 + 0.42 * Math.sin(a * 2 + c.i), HT[2] + 1.95 * Math.sin(a)]; roll = -9 * Math.sin(a); s = 0.86; }
  if (c.m === 'o') { let q = c.p || O[k]; const g = c.g || 1; if (!c.p && innerHeight > innerWidth) { const x0 = k[0] === 'a' ? HT[0] : C - 0.45; q = [x0 + (q[0] - x0) * (k[0] === 'a' ? 0.76 : 0.88), 2.0 + (q[1] - 1.7) * 1.35, q[2]]; }      // cầm dọc: thẻ xích vào giữa, giãn theo chiều cao
    p = [q[0] + 0.07 * g * Math.sin(t * 0.9 + i * 1.9), q[1] + 0.055 * g * Math.sin(t * 1.7 + i * 1.3), q[2]]; roll = 4 * Math.sin(t * 1.3 + i); yaw = 7 * Math.sin(t * 0.8 + i); }
  if (c.m === 'doi') { const D = DOI_[c.n], gap = u < 1.25 && c.giua, q = gap ? c.giua : c.c, f = (gap ? 10 : c.vo ?? 28) * (0.5 + 0.5 * Math.sin(t * (gap ? 16 : 6) + c.n)), W = 0.475 * s; s = c.co; p = [q[0] + c.ben * W * Math.cos(f * D2R), q[1] + 0.05 * Math.sin(t * 2.1 + c.n), q[2] + W * Math.sin(f * D2R)]; yaw = -c.ben * f; void D; kf = 8; }
  if (c.m === 'dat') { p = [c.p[0], c.p[1], c.p[2]]; roll = c.roll || 0; roll += (c.run || 0) * Math.sin(t * 5); }
  if (c.m === 'deo') { const K = st.K.deo?.o; if (!K) return; p = [K.p[0] + (st.the_ ? st.the_[0] : -0.52), K.p[1] + (st.the_ ? st.the_[1] : 0.62), K.p[2] + 0.12]; roll = 12 * Math.sin(t * 9); kf = 26; }
  if (c.m === 'taydu') { p = [HO[0] + Math.sin(t * 3.4) * -0.06, (st.tayY ?? 0.1) + 0.80, HO[1] - 0.04]; roll = Math.sin(t * 3.4) * 9; kf = 24; }
  if (c.m === 'du') { const K = st.K.du?.o; p = [HO[0] + 0.02, (K ? K.p[1] : 0) + 0.92, HO[1] + 0.02]; roll = 5 * Math.sin(t * 2.4); kf = 16; }
  if (c.m === 'roi') { c.v ||= { p: [...c.p0], y: 0.9 }; p = [c.v.p[0] - 1.3 * u, c.v.p[1] + 0.5 * u - 2.1 * u * u, c.v.p[2] + 0.1 * u]; roll = 400 * u; kf = 60; if (u > 1.5) { c.m = 'an'; return; } }
  if (!c.hien) { c.p = c.m === 'dat' ? c.p : c.p; c.at = [...p]; c.s = 0.05; c.r = roll; c.w = yaw; c.hien = 1; } if (c.snap) { c.at = [...p]; c.s = s; c.r = roll; c.w = yaw; c.snap = 0; }
  const f = 1 - Math.exp(-dt * kf); c.at = c.at.map((v, j) => v + (p[j] - v) * f); c.s += (s - c.s) * (1 - Math.exp(-dt * 7)); c.r += (roll - c.r) * f; c.w += (yaw - c.w) * Math.min(1, f * 1.6); e.enabled = true; e.__touched = true; e.setPosition(...c.at); e.setEulerAngles(0, c.w, c.r); e.setLocalScale(c.s, c.s, c.s); const vo = 30 * Math.sin(t * 13 + i); (c.cA ||= e.findByName('canhA'))?.setLocalEulerAngles(0, vo, 0); (c.cB ||= e.findByName('canhB'))?.setLocalEulerAngles(0, -vo, 0); void cast;
}
const lai = (st, id, f, now, tre = 0) => { const K = st.K[id] = { t0: now ? st.t - 99 : st.t + tre, f }, a = now && st.cast.actors[id]; if (!a) return; const o = K.o = f(99, K); if (!a.__san) { a.__san = a.heightFn; a.heightFn = () => a.__cao; } a.curX = o.p[0]; a.curY = a.groundY = a.__cao = o.p[1]; a.curZ = o.p[2]; a.curYaw = a.goalYaw = o.yaw || 0; };      // nhảy tới câu thì đặt ngay chỗ cuối
const cr = (P, u) => { const n = P.length - 1, x = kep(u) * n, i = Math.min(n - 1, Math.floor(x)), t = x - i, g = (k) => P[Math.max(0, Math.min(n, k))]; return [0, 1, 2].map((j) => { const [a, b, c, d] = [g(i - 1)[j], g(i)[j], g(i + 1)[j], g(i + 2)[j]]; return 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t); }); };
// Dẻo bị kéo theo đuôi sao chổi: một tay nắm đuôi, người căng dài theo hướng bay
const theoDuoi = (p, s = 1.12) => { const g = (p[3] || 0) * D2R, ax = [Math.cos(g), Math.sin(g)], tay = [p[0] - 1.02 * ax[0], p[1] - 1.02 * ax[1]], L = 0.98 * s; return { p: [tay[0] - L * ax[0], tay[1] - L * ax[1], p[2] + 0.06], yaw: 0, r: [0, 0, -90 + p[3]], s: [0.94, s, 0.94], bong0: 1 }; };
const BAY8 = [[B - 5.6, 0.75, -1.2], [B - 2.2, 0.92, -1.2], [B + 0.30, 1.05, -1.2], [B + 2.7, 1.85, -1.5], [B + 4.0, 3.2, -2.6], [B + 3.0, 4.3, -4.6], [B - 0.6, 4.0, -5.8]];

const calls = {
  // dọn sạch mọi thứ tự lái: đầu mỗi cảnh
  sach(ctx) {
    const st = bay(ctx), giu = ctx.cast.actors[V]?.wrap.enabled && st.giu && st.t - st.giu < 0.5 ? V : null; st.giu = 0; for (const id of Object.keys(st.K)) if (id !== giu) calls.tha(ctx, id); st.X = {}; st.sc = null; st.tay = null; st.the_ = null; for (const b of Object.values(st.B)) Object.assign(b, { q: 1, v: 0, lift: 0, vl: 0, dich: 0, de: 0, rung: 0, moi: 0 }); for (const c of Object.values(st.T)) { c.m = 'an'; c.hien = 0; } for (const q of st.L) q.e.enabled = false;
  },
  tha(ctx, id) { const st = bay(ctx), a = ctx.cast.actors[id]; delete st.K[id]; delete st.X[id]; if (!a) return; if (a.__san) { a.heightFn = a.__san; a.__san = null; } a.ignoreCollisions = false; a.holder.setLocalPosition(0, 0, 0); a.holder.setLocalScale(1, 1, 1); if (a.shadow) a.shadow.enabled = true; },
  giu(ctx) { const st = bay(ctx); st.giu = ctx.now ? 0 : st.t; },      // sang trang mà Vua đang nhảy xuống thì cứ để nhảy cho xong
  // Dẻo và Cốm mỗi bạn nắm một quai cúp; tay đi theo cúp lúc cúp được nhấc lên
  nangcup(ctx, on = 1) {
    const st = bay(ctx), { cast, world } = ctx, c = cast.actors.com, S = window.__story, cau = `${S?.getSceneIdx?.()}_${S?.getBeatIdx?.()}`; if (!on) { delete st.X.deo; c.__vin = null; return; }
    const P = (s, dx, dy, dz) => ({ get 0() { return world.props.cup.getPosition().x + s * (0.375 + dx); }, get 1() { return world.props.cup.getPosition().y + 0.425 + dy; }, get 2() { return world.props.cup.getPosition().z + dz; } });
    st.X.deo = { nam: { armA: P(-1, -0.02, 0.02, 0.02), armB: P(-1, -0.02, -0.08, 0.04) } }; c.__vin = { cau, A: P(1, 0.02, -0.03, 0.05), B: P(1, 0.02, -0.09, -0.05), D: [-0.55, 0.1, 0.8], N: [-1, 0, 0.1], K: [0.5, -0.9, 0], ng: 40, cu: 55, cui: 6 };
  },
  x(ctx, id, o) { const st = bay(ctx); if (!o) delete st.X[id]; else st.X[id] = { ...(st.X[id] || {}), ...o }; },
  bang(ctx, o = {}) { const st = bay(ctx), b = st.bg; const len = o.xanh !== undefined && o.xanh !== b.xanh; Object.assign(b, o); if (o.toi !== undefined) b.toiD = undefined; if (o.tat !== undefined) { b.toiD = o.tat; if (ctx.now) b.toi = o.tat; } if (len) b.nhay = ctx.now ? 0 : st.t; if (o.nhap) b.nhay = ctx.now ? 0 : st.t; st.ve = 1; },
  // chữ bật lên: s, chỗ (điểm hoặc id người), ms, cỡ, nghiêng, màu
  chu(ctx, s, at, ms = 1100, co = 1, xoay = 0, mau = '#e8604c', tre = 0, bayLen = 0.12) {
    const st = bay(ctx); if (ctx.now) return; const a = anh(s.length > 2 ? 420 : 200, 170, (g, w, h) => { g.lineJoin = 'round'; g.font = FONT(112); g.textAlign = 'center'; g.textBaseline = 'middle'; if (s.endsWith('lá')) { g.lineWidth = 24; g.strokeStyle = '#fffaf0'; g.strokeText('+1', w * 0.36, h / 2 + 6); g.fillStyle = mau; g.fillText('+1', w * 0.36, h / 2 + 6); laVe(g, w * 0.70, h / 2, 60, '#fffaf0', '#fffaf0'); laVe(g, w * 0.70, h / 2, 48, '#5cc48c'); return; } const m = Math.min(1, (w - 34) / g.measureText(s).width); g.font = FONT(112 * m); g.lineWidth = 24; g.strokeStyle = '#fffaf0'; g.strokeText(s, w / 2, h / 2 + 6); g.fillStyle = mau; g.fillText(s, w / 2, h / 2 + 6); }, 'chu' + s + mau);
    let q = st.L.find((o) => !o.e.enabled && o.ma === s + mau); if (!q) { const e = tam(son(a.t, true), 1, 1); ctx.world.root.addChild(e); q = { e, ma: s + mau, w: a.w / 420, h: a.h / 420 }; st.L.push(q); } const P = typeof at === 'string' ? (u) => { const n = ctx.cast.actors[at], y = (n.curY || 0) + (n.spec.height || 0.9); return [n.curX, y + 0.26 + bayLen * Math.min(1, u), n.curZ + 0.1]; } : (u) => [at[0], at[1] + bayLen * Math.min(1, u * 1.4), at[2]]; Object.assign(q, { p: P, t0: st.t + tre / 1000, ms: ms / 1000, co, xoay, lac: 14 }); q.e.enabled = true;
  },
  hoi(ctx, ...ids) { ids.forEach((id, i) => calls.chu(ctx, '?', id, 1900, 0.92, i % 2 ? 9 : -9, ['#f0a03c', '#4a88c8', '#a878d8'][i % 3], i * 170)); },
  // KENG!
  keng(ctx, k, o = {}) {
    const st = bay(ctx), b = st.B[k], c = CH[k], cb = ctx; if (o.diem !== undefined) { if (ctx.now) calls.bang(ctx, { xanh: o.diem }); else { ctx.run(['delay', 520, ['call', 'bang', { xanh: o.diem }]]); calls.chu(cb, '+1 lá', [c.p[0] + 0.42, dinh(st, k) + 0.62, c.p[1] - 0.1], 1500, 0.95, 5, '#3f9c70', 620, 0.55); } }
    if (ctx.now) return; b.v = -13; tieng('keng'); calls.chu(ctx, 'KENG!', [c.p[0] + (o.lech ?? -0.62), dinh(st, k) + 0.62, c.p[1] + 0.12], 1150, 1.15, o.lech > 0 ? -9 : 9, k.startsWith('cdo') ? '#e8604c' : '#2f9c68'); ctx.run(['emit', 'star', [c.p[0], 0.45, c.p[1] + 0.1], { n: 12 }]); ctx.run(['emit', 'ring', [c.p[0], 0.30, c.p[1]], { n: 2 }]);
  },
  // Vua lên chuông k, mỗi lần một kiểu: nhay (nhảy phốc), lon (lộn hai vòng), phich (ngồi phịch), truot (trượt bằng bụng rồi xoay như đĩa), dau (chổng ngược bằng đầu)
  len(ctx, k, kieu = 'nhay', o = {}) {
    const st = bay(ctx), a = ctx.cast.actors[V], c = CH[k], p0 = [a.curX, a.curY || 0, a.curZ], tre = o.tre ?? 0.16, Td = { nhay: 0.70, lon: 0.86, phich: 0.80, truot: 1.05, dau: 0.86 }[kieu], cao = { nhay: 0.95, lon: 1.15, phich: 1.25, truot: 0.30, dau: 0.85 }[kieu], y0 = a.curYaw || 0; let dap = ctx.now; st.B[k].moi = 0;
    st.X[V] = {}; const X = st.X[V], ngoi = () => { X.chan = -80; X.dap = 9; }, nam = () => { X.dau = -58; X.chan = 0; X.dap = 26; X.tayA = [-14, 0, 118]; X.tayB = [-14, 0, -118]; }, nguoc = () => { X.chan = 0; X.doang = 26; X.dap = 22; X.tayA = [0, 0, 78]; X.tayB = [0, 0, -78]; }; if (ctx.now) ({ phich: ngoi, truot: nam, dau: nguoc }[kieu] || (() => {}))(); if (kieu === 'truot' && !ctx.now) nam();
    if (ctx.now && o.diem !== undefined) calls.keng(ctx, k, o);
    lai(st, V, (t) => {
      const y = dinh(st, k), n = c.p; if (t < 0) { const q = 1 + t / tre; return { p: p0, yaw: y0, s: [1 + 0.16 * q, 1 - 0.30 * q, 1 + 0.16 * q], r: [0, 0, 0] }; }
      const u = kep(t / Td); if (u >= 1 && !dap) { dap = true; ({ phich: ngoi, dau: nguoc }[kieu] || (() => {}))(); calls.keng({ ...ctx, now: false }, k, o); } const e = t - Td, w = tron(p0[0], n[0], u), z = tron(p0[2], n[1], u), h = tron(p0[1], y, u) + Math.sin(Math.PI * u) * cao, nun = u < 1 ? 0 : Math.max(0, 0.34 * Math.exp(-e * 6) * Math.cos(e * 20)), s = [1 + nun * 0.5, 1 - nun, 1 + nun * 0.5];
      if (kieu === 'truot') { const L = 0.22; if (u < 1) { const g = kep(u / 0.55), v = kep((u - 0.55) / 0.45), x = tron(p0[0], n[0], u); return { p: [x - L, v ? tron(0.08, y + 0.05, muot(v)) + Math.sin(Math.PI * v) * 0.26 : tron(p0[1], 0.08, kep(g * 4)), z], yaw: 90, r: [84 * kep(g * 4), 0, 0], s: [1, 1.12, 1], bong0: 1 }; } const W = 90 + 670 * (1 - Math.exp(-Math.min(e, 6) * 1.9)) + Math.sin(e * 1.4) * 5 * kep(e - 2), f = [Math.sin(W * D2R), Math.cos(W * D2R)]; return { p: [n[0] - f[0] * L, y + 0.05, n[1] - f[1] * L], yaw: W, r: [80 + Math.sin(e * 3) * 3, 0, 0], s: [1, 1.05, 1], bong0: 1 }; }
      if (kieu === 'dau') return u < 1 ? { p: [w, h, z], yaw: 0, r: [0, 0, -540 * muot(u)], piv: 0.25, bong0: 1 } : { p: [n[0], y + 0.075, n[1]], yaw: Math.sin(e * 1.5) * 20, r: [0, 0, 180 + Math.sin(e * 3.2) * 5], piv: 0.25, s, bong0: 1 };
      if (kieu === 'phich') return { p: [w, u < 1 ? h : y - 0.105, z], chanY: u < 1 ? undefined : y, yaw: u < 1 ? 360 * u : Math.sin(e * 1.6) * 8, r: [0, 0, 0], s, bong0: 1 };
      return { p: [w, u < 1 ? h : y, z], yaw: u < 1 ? (kieu === 'lon' ? 60 * (1 - u) : tron(y0, 0, u)) : (o.yaw || 0), r: [kieu === 'lon' && u < 1 ? 720 * muot(u) : 0, 0, kieu === 'nhay' && u < 1 ? -14 * Math.sin(Math.PI * u) : 0], piv: kieu === 'lon' && u < 1 ? 0.25 : 0, s: u < 1 && kieu === 'nhay' ? [0.92, 1.14, 0.92] : s };
    }, ctx.now, tre);
  },
  // Vua nhảy xuống đất rồi đứng như thường
  xuong(ctx, p, face, ms = 0.5) {
    const st = bay(ctx), a = ctx.cast.actors[V], p0 = [a.curX, a.curY || 0, a.curZ], yw = Math.atan2(face[0] - p[0], face[1] - p[1]) / D2R, het = () => { calls.tha(ctx, V); ctx.cast.setActorImmediate(V, { x: p[0], z: p[1], yaw: yw, pose: 'idle' }); }; st.X[V] = {}; if (ctx.now) { het(); return; }
    if (Math.hypot(p0[0] - p[0], p0[2] - p[1]) < 0.04 && p0[1] < 0.05) return; let xong = false;
    lai(st, V, (t) => { const u = kep(t / ms); if (u >= 1 && !xong) { xong = true; setTimeout(het, 0); } return { p: [tron(p0[0], p[0], u), p0[1] * (1 - u) + Math.sin(Math.PI * u) * 0.35, tron(p0[2], p[1], u)], yaw: tron(0, yw, u), r: [0, 0, 0] }; });
  },
  // Vua ngồi phịch xuống đất, buồn thiu
  bet(ctx, on = 1) { const st = bay(ctx), a = ctx.cast.actors[V]; if (!on) { calls.tha(ctx, V); return; } const p = [a.curX, 0, a.curZ], y = a.curYaw; let d = ctx.now; st.X[V] = { chan: -78, dap: 0, dau: 14 }; lai(st, V, (t) => { const u = kep(t / 0.34), n = Math.max(0, 0.4 * Math.exp(-(t - 0.34) * 6) * Math.cos((t - 0.34) * 19)); if (u >= 1 && !d) { d = true; ctx.run(['emit', 'dust', [p[0], 0.05, p[2] + 0.1], { n: 9 }]); tieng('phut'); } return { p: [p[0], u < 1 ? 0.22 * Math.sin(Math.PI * u) - 0.112 * u : -0.112, p[2]], yaw: tron(y, 14, u), r: [0, 0, 0], s: u < 1 ? [1, 1, 1] : [1 + n * 0.5, 1 - n, 1 + n * 0.5] }; }, ctx.now); },
  // Dẻo tung Vua lên trời ba lần
  tungvua(ctx) {
    const st = bay(ctx), a = ctx.cast.actors[V], p0 = [a.curX, a.curY || 0, a.curZ], X0 = A - 0.10, Z0 = -0.12, D = [A + 0.12, -0.16]; if (ctx.now) { calls.xuong(ctx, D, [A + 0.1, 3]); return; } st.X[V] = { tayA: [-14, 0, 130], tayB: [-14, 0, -130] }; let n0 = -1, xong = false; const P = 0.92, BD = 0.95;
    lai(st, V, (t) => { if (t < BD) { const u = t / BD; return { p: [tron(p0[0], X0, u), tron(p0[1], 0.92, u) + Math.sin(Math.PI * u) * 0.75, tron(p0[2], Z0, u)], yaw: 0, r: [0, 0, 720 * u], piv: 0.25, bong0: 1 }; } const n = Math.floor((t - BD) / P), u = (t - BD) / P - n; if (n < 3) { if (n !== n0) { n0 = n; ctx.run(['nhun', 'deo', 0.05, 1, 360]); ctx.run(['emit', 'star', [X0, 1.0, Z0], { n: 5 }]); tieng('tung'); } return { p: [X0, 0.92 + 4 * u * (1 - u) * (0.72 + 0.10 * n), Z0], yaw: 0, r: n % 2 ? [360 * u, 0, 0] : [0, 0, -360 * u], piv: 0.25, bong0: 1 }; } const w = kep((t - BD - 3 * P) / 0.42); if (w >= 1 && !xong) { xong = true; setTimeout(() => { calls.xuong({ ...ctx, now: true }, D, [A + 0.1, 3]); ctx.run(['pose', V, 'cheer', [A + 0.1, 3]]); }, 0); } return { p: [tron(X0, D[0], w), 0.92 * (1 - w * w), tron(Z0, D[1], w)], yaw: 0, r: [0, 0, 0] }; });
  },
  // súng pháo giấy: ngoảnh về đội đỏ, rồi quay ngoắt sang đội xanh mà bắn
  phao(ctx, k = 0) {
    const { world, run, now } = ctx, n = world.P.node('phao/nong'); if (!n) return; const dat = (y, z = 0) => n.setLocalEulerAngles(0, y, z); if (!k) { dat(180); return; } if (now) { dat(0); return; } const me = n.__anim = {};
    world.tween(2100, (q) => { if (n.__anim !== me) return; const t = q * 2.1, u = kep(t / 0.55); dat(t < 0.7 ? 180 + Math.sin(t * 26) * 9 : tron(180, 0, nay((t - 0.7) / 0.5)), t > 1.35 ? Math.max(0, 26 * Math.exp(-(t - 1.35) * 6)) : 0); void u; if (t > 1.35 && !me.b) { me.b = 1; tieng('tung'); run(['emit', 'smoke', [A - 0.38, 0.62, -1.42], { n: 8 }]); [[-0.34, 0.72], [0.10, 1.16], [0.62, 1.50], [1.18, 1.72], [1.80, 1.78], [2.40, 1.66], [2.90, 1.40]].forEach(([x, y], i) => run(['delay', i * 75, ['emit', 'confetti', [A + x, y, -1.05 + 0.10 * i], { n: 20, co: 1.8, area: [0.16, 0.10, 0.10] }]])); run(['delay', 420, ['emit', 'confetti', [A + 2.35, 1.72, -0.45], { ms: 3000, rate: 42, co: 1.7, area: [0.85, 0.2, 0.35] }]]); run(['delay', 300, ['emit', 'star', [A + 2.3, 1.5, -0.4], { n: 14, area: [0.6, 0.1, 0.1] }]]); } });
  },
  // thẻ: đặt cách bay cho một hay nhiều tấm
  the(ctx, keys, m, o = {}) { const st = bay(ctx); [].concat(keys).forEach((k, j) => { const c = st.T[k]; for (const z of ['giua', 'v', 'g', 'roll', 'run', 'vo', 'co', 'c', 'n', 'ben']) delete c[z]; const cu = c.p; Object.assign(c, { p: undefined, ...o }, { m, t0: st.t, i: o.i ?? j }); void cu; if (ctx.now) c.snap = 1; if (m === 'roi') c.p0 = [...c.at]; }); },
  // hai tấm thành một đôi, vỗ như cánh bướm. c = chỗ đậu
  ghep(ctx, n, c, co = 0.62, vo = 26) { const st = bay(ctx), [a, b, kq] = DOI_[n], dang = st.T[a].m !== 'doi', P = [st.T[a].at || O[a] || NGHI[n], st.T[b].at || O[b] || NGHI[n]], G = P[0].map((v, j) => (v + P[1][j]) / 2); G[2] = Math.max(G[2], -1.5); [a, b].forEach((k, j) => calls.the(ctx, k, 'doi', { n, ben: j ? 1 : -1, c: c || NGHI[n], co, vo, giua: dang && !ctx.now && !c ? G : null })); if (dang && !ctx.now) { tieng('tach'); ctx.run(['emit', 'star', [G[0], G[1], G[2] + 0.15], { n: 12 }]); calls.chu(ctx, kq, [G[0], G[1] + 0.44, G[2] + 0.2], 1500, 1.0, 0, '#e8604c', 250); } },
  kq(ctx, n, at, ms = 5200) { calls.chu(ctx, DOI_[n][2], at, ms, 0.86, 0, '#e8604c', 500, 0.02); },
  // Dẻo và sao chổi: 'tum' giơ tay túm rồi bị kéo đi · 'troi' bay giữa trời · 've' được thả xuống tiểu hành tinh
  chosao(ctx, k) {
    const st = bay(ctx), { run, now } = ctx, a = ctx.cast.actors.deo, p0 = [B - 1.05, 0, -0.62];
    if (k === 'tum') {
      if (now) { st.sc = null; calls.tha(ctx, 'deo'); return; } const T0 = 1.55, ph = (t) => (t < T0 ? 0.348 * (t / T0) : 0.348 + (1 - 0.348) * ((t - T0) / 2.9) ** 1.15), at = (t) => { const u = ph(t); if (u > 1) return null; const q = cr(BAY8, u), w = cr(BAY8, Math.min(1, u + 0.02)); return [...q, kep(Math.atan2(w[1] - q[1], Math.abs(w[0] - q[0]) + 0.05) / D2R, -20, 62), u > 0.7 ? 1 - (u - 0.7) * 1.6 : 1]; };
      st.sc = { t0: st.t, f: at }; calls.the(ctx, 'k8', 'deo', { co: 0.62 }); st.the_ = [-0.60, 0.72]; st.X.deo = { tayA: [0, 0, 104], tayB: [0, 0, -104] }; let keo = false;
      lai(st, 'deo', (t) => { const q = at(t); if (t < T0) return { p: p0, yaw: 10, r: [0, 0, 6 * Math.sin(t * 3)], s: [1, 1 + 0.08 * kep(t / T0), 1] }; if (!q) { setTimeout(() => { if (st.K.deo && st.sc?.f === at) { st.sc = null; calls.tha(ctx, 'deo'); run(['leave', 'deo', [B, 0]], true); calls.the(ctx, 'k8', 'an'); } }, 0); return { p: [B - 0.6, -6, -6], yaw: 0, bong0: 1 }; } if (!keo) { keo = true; st.X.deo = { tayA: [0, 0, 172], tayB: [0, 0, -88], chan: 0, dap: 24 }; st.the_ = [-0.10, -0.55]; run(['emit', 'star', [p0[0] + 0.4, 0.9, -0.7], { n: 14 }]); calls.chu(ctx, 'VÈO!', [B + 0.15, 1.55, -0.7], 1500, 1.35, 10, '#4a88c8'); tieng('phut'); } const e = kep((t - T0) / 0.35), z = q[4] ?? 1, g = theoDuoi(q, 1.12 + 0.55 * Math.sin(Math.PI * kep((t - T0) / 0.8))); g.p = g.p.map((v, j) => tron(p0[j], v, e)); g.r[2] = tron(0, g.r[2], e); g.s = g.s.map((v) => v * Math.max(0.3, z)); st.the_ = [-0.10 * z, -0.55 * z]; return g; });
    }
    if (k === 'troi') {
      if (now) { st.sc = null; calls.tha(ctx, 'deo'); run(['leave', 'deo', [B, 0]], true); calls.the(ctx, 'k8', 'an'); return; } run(['enter', 'deo', [B - 0.9, -0.6], [B, 3]]); run(['pose', 'deo', 'gasp', [B, 3], true]);
      const at = (t) => { const d = Math.max(0, t - 6.6), v = nay(t / 0.8); return d > 2.6 ? null : [B - 3.4 + 4.75 * v + 0.10 * Math.sin(t * 2) + d * d * 1.5, 2.78 + 0.09 * Math.sin(t * 3.1) + d * d * 0.55, -1.12 - d * d * 2.2, 7 + 4 * Math.sin(t * 2.2), 1]; };
      st.sc = { t0: st.t, f: at }; st.X.deo = { tayA: [0, 0, 172], tayB: [0, 0, -84], chan: 0, dap: 30, dau: 0 }; st.the_ = [0.08, -0.56]; calls.the(ctx, 'k8', 'deo', { co: 0.62 }); st.T.k8.hien = 0; run(['delay', 1900, ['call', 'the', 'k8', 'roi', { co: 0.62 }]]); run(['emit', 'star', [B - 1.2, 2.7, -0.95], { ms: 6400, rate: 6, area: [0.7, 0.2, 0.1] }]);
      lai(st, 'deo', (t) => { const q = at(t); if (!q) { setTimeout(() => { if (st.sc?.f === at) { st.sc = null; calls.tha(ctx, 'deo'); run(['leave', 'deo', [B, 0]], true); } }, 0); return { p: [B, -6, -6], yaw: 0, bong0: 1 }; } return theoDuoi(q, 1.10 + 0.05 * Math.sin(t * 6)); });
    }
    if (k === 've') {
      const D = [C - 1.46, -0.52]; run(['enter', 'deo', D, [C - 1, 2]], now); if (now) { calls.tha(ctx, 'deo'); ctx.cast.setActorImmediate('deo', { x: D[0], z: D[1], yaw: 15, pose: 'idle' }); return; } const at = (t) => { const q = cr([[C - 8.5, 3.9, -2.2], [C - 4.2, 2.7, -1.35], [C + 0.45, 2.15, -1.25], [C + 4.6, 3.3, -2.0], [C + 9, 5.6, -5]], kep(t / 2.9)); return t > 2.9 ? null : [...q, t < 1.35 ? -10 : 18, 1]; }, T1 = 1.38;
      st.sc = { t0: st.t, f: at }; st.X.deo = { tayA: [0, 0, 172], tayB: [0, 0, -120], chan: 0, dap: 30 }; let roi = null, dap = false;
      lai(st, 'deo', (t) => { if (t < T1) { const g = theoDuoi(at(t)); roi = g.p; return g; } const u = kep((t - T1) / 0.62), e = t - T1 - 0.62; if (u >= 1 && !dap) { dap = true; st.X.deo = {}; run(['emit', 'dust', [D[0], 0.06, D[1]], { n: 14 }]); tieng('tung'); } if (e > 1.35) setTimeout(() => { if (st.K.deo && dap) { calls.tha(ctx, 'deo'); ctx.cast.setActorImmediate('deo', { x: D[0], z: D[1], yaw: 15, pose: 'idle' }); } }, 0); roi ||= [D[0], 1.4, D[1]]; const n = e < 0 ? 1 : e < 0.55 ? 0.14 : 1 + 0.32 * Math.exp(-(e - 0.55) * 4) * Math.cos((e - 0.55) * 16) - 0.86 * Math.exp(-(e - 0.55) * 14); return { p: [tron(roi[0], D[0], u), roi[1] * (1 - u * u), tron(roi[2], D[1], u)], yaw: 15 * u, r: [0, 0, -80 * (1 - u)], s: [1 + (1 - n) * 0.65, n, 1 + (1 - n) * 0.65], bong0: u < 1 }; });
    }
    void a;
  },
  // Bé Dư trong hố: 'tay' chỉ thò một cánh tay giơ thẻ · 'len' ló cả đầu · 'xuong' chui tọt
  du(ctx, k) {
    const st = bay(ctx), { run, now } = ctx;
    if (k === 'tay') { st.tay = { t0: now ? st.t - 9 : st.t + 0.7 }; calls.the(ctx, 'k8', 'taydu', { co: 0.72 }); if (!now) { run(['emit', 'dust', [HO[0], 0.2, HO[1]], { n: 5 }]); } return; }
    if (k === 'len') { st.tay = null; run(['enter', 'du', [HO[0], HO[1] + 0.02], [HO[0], 3]], now); ctx.cast.setActorImmediate('du', { x: HO[0], z: HO[1] + 0.02, yaw: 0, pose: 'idle', ignoreCollisions: true }); st.X.du = { tayA: [0, 0, 150], tayB: [0, 0, -150] }; calls.the(ctx, 'k8', 'du', { co: 0.74 }); lai(st, 'du', (t) => { const u = nay(t / 0.7); return { p: [HO[0], -0.50 + 0.56 * u, HO[1] + 0.02], yaw: Math.sin(t * 1.1) * 9, r: [0, 0, Math.sin(t * 2.3) * 3], bong0: 1 }; }, now); return; }
    const an = () => { calls.tha(ctx, 'du'); run(['leave', 'du', [HO[0], HO[1]]], true); }; st.tay = null; if (now || !st.K.du) { an(); return; } const y0 = st.K.du.o?.p[1] ?? 0.06; let xong = false; lai(st, 'du', (t) => { const u = kep(t / 0.42); if (t > 0.6 && !xong) { xong = true; setTimeout(an, 0); run(['emit', 'dust', [HO[0], 0.2, HO[1]], { n: 10 }]); } return { p: [HO[0], y0 + 0.16 * Math.sin(Math.PI * kep(u * 1.6)) - 0.75 * u * u, HO[1] + 0.02], yaw: 0, s: [1 - 0.15 * u, 1 + 0.2 * u, 1 - 0.15 * u], bong0: 1 }; });
  },
  // chuông đỏ bật lò xo, Vua rung như thạch
  thach(ctx) {
    const st = bay(ctx), k = 'cdo3', b = st.B[k], c = CH[k], a = ctx.cast.actors[V], p0 = [a.curX, 0, a.curZ], Td = 0.62; let d = ctx.now; st.X[V] = {}; const bat = () => { b.dich = 0.34; b.rung = 1; }; if (ctx.now) { b.lift = 0.34; bat(); }
    lai(st, V, (t) => { const u = kep(t / Td), e = t - Td; if (u >= 1 && !d) { d = true; bat(); b.vl = 5.2; calls.keng(ctx, k, { lech: 0.72 }); ctx.run(['emit', 'confetti', [c.p[0], 1.6, c.p[1]], { ms: 2600, rate: 14, co: 1.8, area: [0.9, 0.3, 0.3] }]); } if (u < 1) return { p: [tron(p0[0], c.p[0], u), tron(0, dinh(st, k), u) + Math.sin(Math.PI * u) * 0.9, tron(p0[2], c.p[1], u)], yaw: 0, r: [0, 0, 0], s: [0.94, 1.12, 0.94] }; const m = 0.45 + 0.55 * Math.exp(-e * 0.35), w = Math.sin(e * 23), v = Math.sin(e * 17 + 1); return { p: [c.p[0] + 0.035 * w * m, dinh(st, k), c.p[1]], yaw: 9 * Math.sin(e * 11) * m, r: [0, 0, 9 * w * m], s: [1 + 0.20 * v * m, 1 - 0.16 * v * m, 1 - 0.14 * v * m] }; }, ctx.now);
  },
  cat(ctx, k, y = 4) { const st = bay(ctx); (st.an ||= {})[k] = y; if (ctx.now) st.anNgay = 1; },      // bảng bay vút lên cao cho khỏi vướng thẻ, y = 0 là hạ xuống
  moi(ctx, k, on = 1) { bay(ctx).B[k].moi = on; },
  mayquay(ctx, x, z, yaw, ms = 1500) { const { run, now } = ctx; run(['put', 'mayquay', [x, 0.02, z], [0, yaw, 0], ms, 0], now); },
};

// ═════════════ ánh sáng: đêm vũ trụ mà sáng sủa, mặt rõ
const DEM = { dir: [-4, 6.8, 9], stars: 1, orb: 1, glow: 1 };
const moods = {
  tram: { ...DEM, tint: [0.98, 0.95, 1.0], sun: '#fff0e2', k: 1.13, ambient: [0.20, 0.19, 0.27], exposure: 1.02, clear: [0.36, 0.36, 0.72], fog: '#a89cd8', sky: ['#28367c', '#3c4a9c', '#5e64ba', '#9484d0', '#cbb0e4'], cloud: ['#b8a0e8', '#6a68c0', 0.5] },
  hoang: { ...DEM, tint: [1.0, 0.95, 0.99], sun: '#ffe8d4', k: 1.13, ambient: [0.20, 0.18, 0.25], exposure: 1.02, clear: [0.4, 0.38, 0.72], fog: '#c0a4dc', sky: ['#343c88', '#5458ac', '#8474c4', '#c494d0', '#f4bcc8'], cloud: ['#e4b4dc', '#8c78c8', 0.5], stars: 0.9 },
  rang: { ...DEM, tint: [1.0, 0.96, 0.98], sun: '#ffe8d0', k: 1.08, dir: [5, 6.4, 9], ambient: [0.18, 0.165, 0.23], exposure: 0.99, clear: [0.5, 0.54, 0.86], fog: '#dcc4e4', sky: ['#4058a8', '#6480c8', '#98a0d8', '#dcaccc', '#fac8b4'], cloud: ['#fbe0ec', '#b49cd4', 0.7], stars: 0.75, orb: 0 },
  khuya: { ...DEM, tint: [0.80, 0.82, 1.0], sun: '#dce4ff', k: 1.06, dir: [5, 6.4, 9], ambient: [0.19, 0.20, 0.31], exposure: 1.02, clear: [0.36, 0.38, 0.72], fog: '#948cd0', sky: ['#28367c', '#3c4a9c', '#5e64ba', '#8c80cc', '#b8a4e0'], cloud: ['#b8a0e8', '#6a68c0', 0.5] },
};
const CO_ = typeof innerWidth !== 'undefined' && innerHeight > innerWidth ? 84 : 102;      // vòng chạm quanh thẻ
const NEN = khung(A + 1.02, 1.00, -0.9, 3.15, 4);      // bên đội xanh: chuông xanh, Cốm, Bé Dẻo
const VH = [B - 1.98, -0.42], XB = B + 1.45;

export const CHAPTER_SCRIPT = {
  n: 16, id: 'cuuchia-ch16', v: 1, icon: '🔔', calls, moods, away: ['sao'], cast: ['bin', 'besao', 'du'],
  props: {
    vuongmien: { at: [A - 2, 0.5, -1.2], hidden: true, first: true, off: ['gap', 'mu'] },
    cdo: { model: 'chuongdo', zone: 'a', at: [CH.cdo.p[0], 0.045, CH.cdo.p[1]], scale: CH.cdo.k }, cxanh: { model: 'chuongxanh', zone: 'a', at: [CH.cxanh.p[0], 0.045, CH.cxanh.p[1]], scale: CH.cxanh.k },
    cxanh2: { model: 'chuongxanh', zone: 'b', at: [CH.cxanh2.p[0], 0.02, CH.cxanh2.p[1]], scale: CH.cxanh2.k },
    cdo3: { model: 'chuongdo', zone: 'c', at: [CH.cdo3.p[0], 0.0, CH.cdo3.p[1]], scale: CH.cdo3.k }, cxanh3: { model: 'chuongxanh', zone: 'c', at: [CH.cxanh3.p[0], 0.0, CH.cxanh3.p[1]], scale: CH.cxanh3.k },
    bang: { zone: 'a', at: BANG.bang.slice(0, 3) }, bang2: { model: 'bang', zone: 'b', at: BANG.bang2.slice(0, 3) }, bang3: { model: 'bang', zone: 'c', at: BANG.bang3.slice(0, 3) },
    mayquay: { zone: 'a', at: [A - 3.35, 0.02, 0.10], rot: [0, 125, 0] }, phao: { zone: 'a', at: [A - 0.86, 0.02, -1.62] },
    hanhtinh: { zone: 'b', at: HT, rot: [14, 0, -13] }, saochoi: { at: [B - 6, 1, -1.2], hidden: true }, cup: { zone: 'c', at: CUP, scale: 1.2 }, taydu: { zone: 'c', at: [HO[0], -0.4, HO[1]], hidden: true },
    ...Object.fromEntries(Object.keys(CHU).map((k) => [k, { model: ['a4', 'a5', 'a6', 'k4', 'k5', 'k6', 'k8'].includes(k) ? 'theb' : 'thea', at: O[k] || [C + 1.35, 1, -1.2], hidden: true }])),
  },
  dress: [],
  scenes: [
    // ═════ Trang 1 · trò chơi ngược nhất vũ trụ
    { zone: 'a', light: 'tram', title: 'Siêu Đố Chia',
      camera: { target: [A, 1.30, -1.3], yaw: 0, pitch: 4, dist: 6.0, fov: 41 }, close: { target: [A, 0.95, -1.1], yaw: 0, pitch: 5, dist: 4.6, fov: 41 },
      startActors: { bin: { x: A, z: -1.74, yaw: 0 }, besao: { x: A + 0.74, z: -1.42, yaw: -5 }, deo: { x: A - 2.35, z: -0.72, yaw: 25 }, deoem: { x: A - 0.76, z: -0.40, yaw: 10 }, com: { x: A + 2.05, z: -0.86, yaw: -20 }, bedeo: { x: A + 2.80, z: -0.56, yaw: -25 } },
      setup: [['call', 'sach'], DOI, ['call', 'phao', 0], ['call', 'bang', { man: 'meo', do: 0, xanh: 0, toi: 0, dong3: 0, nhay: 0 }]],
      cham: [],
      beats: [
        { goc: 't1.l1', do: [['call', 'bang', { man: 'meo' }], noi('bin', [A, 3], 'cheer'), ['emit', 'notes', [A, 1.5, -1.6], { ms: 2600, rate: 3, area: [0.4, 0.1, 0.1] }], im('com', [A + 1, 0.6]), im('bedeo', [A + 1, 0.6]), im('deo', [A - 1, 0.6]), im(V, [A - 0.4, 1])] },
        { goc: 't1.l2', focus: khung(A - 0.35, 0.95, -1.1, 4.7, 5), do: [im('bin', [A, 3]), ['call', 'mayquay', A - 2.95, 0.16, 128, 1300], ['light', 'khuya', 180], ...sau(280, ['light', 'tram', 160]), ...sau(620, ['light', 'khuya', 160]), ...sau(900, ['light', 'tram', 220]), ...sau(700, ['call', 'hoi', 'deo', V, 'com', 'bedeo']), ...sau(600, im('com', [A + 1.6, 2], 'gasp'), im('bedeo', [A + 2.4, 2], 'gasp'), im('deo', [A - 2.2, 2], 'gasp'), im(V, [A - 0.7, 2], 'gasp'))] },
        { goc: 't1.l3', focus: khung(A - 1.55, 0.96, -1.1, 3.25, 4), do: [im('com', 'deo'), im('bedeo', 'deo'), im(V, [A - 1.4, 0.4]), noi('deo', [A - 1.9, 2.4], 'cheer'), ['nhun', 'deo', 0.10, 2, 700], ...sau(1500, noi('deo', [A - 1.9, 2.4], 'pointAt'), ['call', 'bang', { man: 'ca' }])] },
        { goc: 't1.l4', focus: khung(A + 0.1, 1.14, -1.7, 3.75, 4), do: [['call', 'bang', { man: 'sao' }], noi('bin', [A, 3], 'cheer'), im('deo', [A - 1, 0.6], 'clap'), im(V, [A - 0.3, -1], 'idle'), ['emit', 'confetti', [A, 2.3, -1.6], { n: 30, co: 1.8, area: [1.6, 0.1, 0.3] }], ...sau(2600, noi('bin', [A, 3], 'wave'))] },
        { goc: 't1.l5', focus: khung(A + 0.42, 0.74, -1.4, 2.5, 4), do: [...sau(1700, ['focus', khung(A + 0.1, 0.92, -1.0, 4.7, 5)]), im('bin', [A, 3]), noi('besao', [A + 0.6, 3]), ['call', 'bang', { man: 'sao', nhap: 1 }], im('deo', [A - 1.8, 3]), im(V, [A - 0.7, 3]), im('com', [A + 1.9, 3]), im('bedeo', [A + 2.6, 3]), ...sau(2600, im('deo', [A - 1.8, 3], 'cheer'), im(V, [A - 0.7, 3], 'cheer'), ['emit', 'star', [A - 1.6, 0.7, -0.5], { n: 9 }]), ...sau(4200, im('com', [A + 1.9, 3], 'wave'), im('bedeo', [A + 2.6, 3], 'cheer'), ['emit', 'leaves', [A + 2.1, 1.3, -0.5], { n: 10, area: [0.6, 0.1, 0.1] }])] },
        { goc: 't1.l6', focus: khung(A - 0.86, 0.46, -0.45, 1.65, 5), do: [im('com', [A + 0.6, 0.6]), im('bedeo', [A + 0.6, 0.6]), im('deo', V), noi(V, [A - 0.7, 3], 'cheer'), ['nhun', V, 0.16, 3, 1200]] },
        { goc: 't1.l7', focus: khung(A + 2.35, 0.64, -0.7, 2.05, 5), do: [noi('bedeo', [A + 2.1, 2.2]), ...sau(2200, noi('bedeo', [A + 0.9, 1.4], 'pointAt')), im('com', 'bedeo'), im(V, [A + 1.2, -0.5])] },
        { goc: 't1.l8', focus: khung(A + 0.35, 0.58, -0.5, 2.65, 5), do: [im('bedeo', [A + 0.6, 0.6]), im('com', [A + 0.6, 0.6]), ['call', 'moi', 'cxanh', 1], ['emit', 'sparkle', [A + 1.26, 0.55, -0.55], { ms: 4600, rate: 7, area: [0.3, 0.15, 0.15] }], im(V, [A + 1.26, -0.5]), ...sau(500, ['walk', V, [A - 0.42, -0.34], [A + 0.7, 0.5], 0.7, 'clap']), ['emit', 'hearts', [A - 0.36, 0.60, -0.30], { ms: 4200, rate: 2.4, area: [0.12, 0.04, 0.05] }], im('deo', [A - 1.5, 0.2])] },
        { goc: 't1.l9', focus: khung(A + 0.05, 1.14, -1.7, 3.75, 4), do: [['call', 'bang', { man: 5 }], ['call', 'moi', 'cxanh', 1], noi('bin', [A, 3], 'wave'), im(V, [A + 1.26, -0.5])] },
        { goc: 't1.l10', focus: khung(A + 0.62, 1.02, -0.9, 3.55, 4), do: [im('bin', [A + 0.6, 0]), ['call', 'len', 'cxanh', 'nhay', { tre: 0.35 }], im('deo', [A + 1, -0.3], 'cheer'), ...sau(1150, im('com', [A + 1.3, -0.2], 'gasp'), im('bedeo', [A + 1.3, 0], 'gasp'), ['call', 'hoi', 'com', 'bedeo'])] },
        { goc: 't1.l11', focus: khung(A + 1.48, 0.74, -0.62, 1.95, 4), do: [noi(V, [A + 1.3, 3], 'cheer'), im('com', [A + 1.3, -0.2]), im('bedeo', [A + 1.3, 0]), im('deo', [A + 1, -0.3])], },
        { goc: 't1.l12', focus: khung(A + 0.45, 1.22, -1.5, 3.95, 4), do: [noi('bin', [A + 0.4, 3], 'pointAt'), ...sau(1500, ['call', 'bang', { xanh: 1 }], ['emit', 'star', [A + 0.6, 1.7, -2.3], { n: 14 }]), ...sau(2300, im('com', [A + 1.2, 1], 'gasp'), im('bedeo', [A + 1.4, 1], 'gasp'), ['call', 'hoi', 'com', 'bedeo']), im(V, [A + 1.3, 3], 'cheer'), im('deo', [A - 1, 0.6], 'cheer')] },
      ] },
    // ═════ Trang 2 · bốn lần nữa, chuông xanh
    { zone: 'a', light: 'tram', title: 'Năm câu, đúng cả năm', travelMs: 1800, leave: [['call', 'xuong', CHAN, [A + 0.8, 3]], ['call', 'giu', V]],
      camera: { target: [A + 0.1, 1.14, -1.2], yaw: 0, pitch: 4, dist: 5.2, fov: 41 }, close: { target: [A + 0.3, 0.95, -1.1], yaw: 0, pitch: 5, dist: 4.4, fov: 41 },
      startActors: { bin: { x: A, z: -1.74, yaw: 0 }, besao: { x: A + 0.74, z: -1.42, yaw: -5 }, deo: { x: A - 0.72, z: -0.34, yaw: 25 }, com: { x: A + 2.05, z: -0.86, yaw: -20 }, bedeo: { x: A + 2.80, z: -0.56, yaw: -25 }, deoem: { x: CHAN[0], z: CHAN[1], yaw: 10 } },
      setup: [['call', 'sach'], DOI, ['call', 'phao', 0], ['call', 'bang', { man: 5, do: 0, xanh: 1, toi: 0, dong3: 0 }]],
      cham: [],
      beats: [
        { goc: 't2.l1', focus: khung(A - 0.10, 1.12, -1.2, 3.55, 3), do: [['call', 'bang', { nhap: 1 }], noi('deo', [A - 0.2, 2.4], 'clap'), ...sau(1900, noi('deo', [A - 0.1, 1.6], 'pointAt')), im(V, [A + 0.2, 1.4], 'cheer')] },
        { goc: 't2.l2', focus: khung(A + 0.15, 0.56, -0.35, 2.0, 5), do: [im('deo', [A + 0.2, 0.6]), noi(V, [A + 0.4, 3], 'wave'), ...sau(1700, noi(V, [A + 0.5, 3], 'cheer'))] },
        { goc: 't2.l3', focus: khung(A + 0.05, 1.14, -1.7, 3.75, 4), do: [['call', 'bang', { man: 3 }], noi('bin', [A, 3], 'cheer'), im(V, [A + 1.26, -0.5]), ['call', 'moi', 'cxanh', 1]] },
        { goc: 't2.l4', focus: NEN, do: [im('bin', [A + 0.6, 0]), noi(V, [A + 1.3, 3]), ['call', 'len', 'cxanh', 'lon', { diem: 2 }], ...sau(1300, im('com', [A + 1.6, 1.4], 'gasp'), im('bedeo', [A + 1.8, 0.6], 'gasp'), ['call', 'hoi', 'com', 'bedeo'])] },
        { goc: 't2.l5', focus: khung(A + 0.35, 1.10, -1.6, 3.8, 4), do: [['call', 'bang', { man: 6 }], noi('bin', [A, 3], 'wave'), ['call', 'xuong', CHAN, [A + 1.2, 0.2]], im('com', 'bedeo'), im('bedeo', 'com')] },
        { goc: 't2.l6', focus: NEN, do: [im('bin', [A + 0.6, 0]), noi(V, [A + 1.3, 3], 'cheer'), ['call', 'len', 'cxanh', 'phich', { diem: 3 }], ...sau(1250, im('com', [A + 1.2, 1.2], 'gasp'), im('bedeo', [A + 1.4, 1.2], 'clap'), ['call', 'hoi', 'com'])] },
        { goc: 't2.l7', focus: khung(A + 1.72, 0.80, -0.75, 1.95, 4), do: [noi('com', [A + 1.35, 0.2], 'pointAt'), im(V, [A + 1.2, 3])] },
        { goc: 't2.l8', focus: khung(A + 0.95, 0.98, -0.9, 3.10, 5), do: [im('com', [A + 1.35, 0.4], 'gasp'), ['call', 'xuong', [A + 0.10, -0.40], [A + 1.2, -0.4], 0.42], noi(V, [A + 1.2, -0.4], 'wave'), ...sau(1500, ['call', 'len', 'cxanh', 'truot', { diem: 4, tre: 0.12 }], noi(V, [A + 1.2, 3])), ...sau(2900, im('bedeo', [A + 1.6, 1], 'cheer'))] },
        { goc: 't2.l9', focus: khung(A + 0.40, 1.10, -1.6, 3.8, 4), do: [['call', 'bang', { man: '?' }], noi('bin', [A + 1, 0.2], 'gasp'), ['call', 'chu', '?', 'bin', 1700, 1, 8, '#4a88c8'], ...sau(2300, ['call', 'bang', { man: 4 }], noi('bin', [A, 3])), ...sau(3700, ['call', 'bang', { man: 10 }], noi('bin', [A, 3], 'cheer'), ['call', 'xuong', CHAN, [A + 1.2, 0.2]]), im('com', [A + 1, 0.8]), im('bedeo', [A + 1, 0.8])] },
        { goc: 't2.l10', focus: khung(A + 0.78, 1.10, -1.3, 3.55, 4), do: [im('bin', [A + 0.6, 0]), ['call', 'bang', { man: 'banh' }], noi(V, [A + 1.3, 3]), ['call', 'len', 'cxanh', 'dau', { diem: 5, lech: 0.66 }], ...sau(1400, im('com', [A + 1.6, 1.4]), im('bedeo', [A + 1.8, 0.8], 'cheer'), ['call', 'hoi', 'com'])] },
        { goc: 't2.l11', focus: khung(A + 0.05, 1.28, -1.9, 3.35, 3), do: [['call', 'bang', { man: 'sao', nhap: 1 }], noi('bin', [A, 3], 'cheer'), ['emit', 'star', [A + 0.6, 1.7, -2.3], { n: 14 }]] },
        { goc: 't2.l12', focus: khung(A + 0.05, 1.06, -0.6, 3.75, 3), do: [['call', 'bang', { man: null }], im('bin', [A, 1], 'clap'), ['enter', 'deo', [A - 0.62, -0.20], [A - 0.3, 3]], im('deo', [A - 0.2, 3], 'cheer'), ['call', 'tungvua'], ...sau(3100, ['call', 'phao', 1]), ...sau(4500, im('com', [A + 1.6, 1.6], 'gasp'), im('bedeo', [A + 2.4, 1.6], 'cheer')), ...sau(3300, ['focus', khung(A + 0.90, 0.98, -0.9, 3.7, 4)])] },
        { goc: 't2.l13', focus: khung(A + 2.42, 0.68, -0.7, 2.05, 4), do: [noi('bedeo', [A + 2.0, 2], 'wave'), im('com', [A + 2.4, 1.6]), ['emit', 'confetti', [A + 2.4, 1.05, -0.5], { ms: 5200, rate: 26, co: 1.4, area: [0.8, 0.1, 0.25] }]] },
      ] },
    // ═════ Trang 3 · thẻ bay quanh hành tinh vành khuyên
    { zone: 'b', light: 'hoang', title: 'Thẻ bay quanh hành tinh', travelMs: 5300, leave: [['call', 'sach'], ['stop', 'confetti']],
      camera: { target: [B + 0.05, 1.42, -1.6], yaw: 0, pitch: 3, dist: 5.9, fov: 41 }, close: { target: [B, 1.1, -1.2], yaw: 0, pitch: 4, dist: 4.6, fov: 41 },
      startActors: { deo: { x: B - 2.72, z: -0.72, yaw: 30 }, deoem: { x: VH[0], z: VH[1], yaw: 30 }, com: { x: XB, z: -0.62, yaw: -15 }, bedeo: { x: B + 2.22, z: -0.46, yaw: -20 }, bin: { x: B + 3.05, z: -1.10, yaw: -25 }, besao: { x: B + 0.36, z: -0.62, yaw: 0 } },
      setup: [['call', 'sach'], DOI, ['spin', 'hanhtinh/cau', 'y', 14], ['call', 'bang', { man: 'sao', do: 0, xanh: 5, toi: 0, dong3: 0, nhay: 0 }], ['call', 'cat', 'bang2', 0], ['call', 'the', ['a1', 'a5', 'a3', 'a4', 'a2', 'a6'], 'quanh']],
      cham: [],
      beats: [
        { goc: 't3.l1', focus: khung(B - 2.02, 0.74, -0.9, 2.85, 4), do: [im(V, [B - 1.42, -0.45]), ['call', 'x', V, { dau: 16 }], im('deo', V), ...sau(1500, im(V, [B - 1.9, 3]), ['call', 'x', V, { dau: 20, tayA: [-96, 0, 10], dauy: 10 }]), ...sau(2900, ['call', 'x', V, { dau: -20, tayA: undefined, dauy: 0 }], im(V, [B - 2.9, -2.3])), ...sau(4300, ['call', 'bet', 1])] },
        { goc: 't3.l2', focus: khung(B - 2.15, 0.50, -0.6, 2.05, 5), do: [['call', 'bet', 1], ['walk', 'deo', [B - 2.58, -0.50], [B - 2.1, 1.4], 1.2], ...sau(500, noi('deo', [B - 2.0, 1.4])), ['call', 'om', 'deo', 5200, { tay: 'armA' }], ['gian', 'deo', { tay: 1.5 }], ...sau(3600, noi('deo', [B - 2.2, 3], 'cheer'), ['gian', 'deo'], ['call', 'x', V, { dau: 0 }])] },
        { goc: 't3.l3', focus: khung(B + 0.36, 1.12, -1.3, 4.0, 3), do: [['call', 'cat', 'bang2', 4], ['gian', 'deo'], im('deo', [B, 0.4]), ['call', 'bet', 0], im(V, [B - 0.6, 0.4], 'cheer'), noi('besao', [B + 0.3, 3]), im('com', [B + 0.8, 0.6]), im('bedeo', [B + 0.8, 0.6])] },
        { goc: 't3.l4', focus: khung(B + 0.10, 1.86, -1.7, 5.15, 2), do: [['call', 'the', ['a1', 'a2', 'a3', 'a4', 'a5', 'a6'], 'o'], im('com', [B + 1.0, 1], 'pointAt'), im('besao', [B + 0.3, 3])],
          interactive: { type: 'noi', hint: '✨ Nối hai thẻ cùng đáp án!', settleMs: 1700, cap: [{ tu: { prop: 'a1', size: CO_ }, den: { prop: 'a4', size: CO_ }, do: [['call', 'ghep', 1]] }, { tu: { prop: 'a2', size: CO_ }, den: { prop: 'a5', size: CO_ }, do: [['call', 'ghep', 2]] }, { tu: { prop: 'a3', size: CO_ }, den: { prop: 'a6', size: CO_ }, do: [['call', 'ghep', 3]] }], onDone: [['call', 'ghep', 1], ['call', 'ghep', 2], ['call', 'ghep', 3]] } },
        { goc: 't3.l5', focus: khung(B + 1.02, 0.98, -0.75, 2.55, 3), do: [['call', 'ghep', 1, [B + 0.60, 1.28, -0.72], 0.70, 16], ['call', 'kq', 1, [B + 0.60, 0.86, -0.55]], noi('com', [B + 1.0, 2.2], 'pointAt'), im('besao', [B + 0.3, 3])] },
        { goc: 't3.l6', focus: khung(B + 2.32, 0.92, -0.6, 2.45, 3), do: [['call', 'ghep', 1], ['call', 'ghep', 2, [B + 2.62, 1.26, -0.62], 0.66, 16], ['call', 'kq', 2, [B + 2.86, 0.86, -0.42]], noi('bedeo', [B + 2.4, 2.2], 'cheer'), im('com', 'bedeo')] },
        { goc: 't3.l7', focus: khung(B - 1.86, 0.80, -0.5, 2.25, 3), do: [['call', 'ghep', 2], ['call', 'ghep', 3, [B - 1.92, 1.16, -0.62], 0.66, 16], ['call', 'kq', 3, [B - 1.02, 1.16, -0.45]], noi(V, [B - 1.9, 3], 'cheer'), ['nhun', V, 0.10, 3, 1500], ...sau(3600, noi(V, [B - 1.8, 3], 'wave')), im('deo', V)] },
        { goc: 't3.l8', focus: khung(B - 0.15, 1.35, -1.1, 4.7, 3), do: [['call', 'ghep', 3], ['enter', 'deo', [B - 1.05, -0.62], [B - 0.8, 3]], im('deo', [B - 0.8, 3]), ['call', 'chosao', 'tum'], ...sau(1800, im('com', [B + 1.2, 1], 'gasp'), im('bedeo', [B + 1.9, 1], 'gasp'), im(V, [B - 1.4, 1], 'gasp'))] },
        { goc: 't3.l9', focus: khung(B - 0.25, 2.62, -0.85, 2.95, 1), do: [['call', 'chosao', 'troi'], im('com', [B, 2], 'wave'), im('bedeo', [B, 2], 'wave'), im(V, [B - 0.6, 2], 'gasp')] },
      ] },
    // ═════ Trang 4 · tiểu hành tinh, tấm thẻ bị lạc
    { zone: 'c', light: 'rang', title: 'Tấm thẻ bị lạc', travelMs: 5300, leave: [['call', 'sach'], ['stop', 'star']],
      camera: { target: [C - 0.35, 1.42, -1.4], yaw: 0, pitch: 3, dist: 6.0, fov: 41 }, close: { target: [C - 0.2, 0.95, -1.1], yaw: 0, pitch: 5, dist: 4.6, fov: 41 },
      startActors: { bin: { x: C + 0.88, z: -2.05, yaw: 0 }, deoem: { x: C - 2.10, z: -0.40, yaw: 25 }, com: { x: C + 0.46, z: -0.86, yaw: 0 }, bedeo: { x: C + 2.55, z: -0.62, yaw: -25 }, besao: { x: C + 1.95, z: -2.0, yaw: -5 } },
      setup: [['call', 'sach'], DOI, ['call', 'bang', { man: 'sao', do: 0, xanh: 5, toi: 0, dong3: 0, nhay: 0 }], ['call', 'cat', 'bang3', 4], ['call', 'the', ['k1', 'k2', 'k3', 'k4', 'k5', 'k6', 'k7'], 'o', { g: 1.7 }]],
      cham: [],
      beats: [
        { goc: 't4.l1', do: [noi('bin', [C, 3], 'cheer'), ['call', 'chosao', 've'], ...sau(1300, im(V, [C - 1.6, 0.4], 'gasp'), im('com', [C - 1.4, 0.4], 'gasp')), im('bedeo', [C + 1, 1])] },
        { goc: 't4.l2', focus: khung(C - 0.45, 1.88, -1.6, 5.1, 2), do: [['call', 'the', ['k1', 'k2', 'k3', 'k4', 'k5', 'k6'], 'o', { g: 1.5 }], ['call', 'the', 'k7', 'o', { g: 1 }], im('bin', [C, 3]), im('com', [C - 0.2, 1.4], 'pointAt'), im(V, [C - 1.4, 1.4])],
          interactive: { type: 'noi', hint: '✨ Nối thẻ cùng đáp án, nhìn kỹ nhé!', settleMs: 1700, cap: [{ tu: { prop: 'k1', size: CO_ }, den: { prop: 'k4', size: CO_ }, do: [['call', 'ghep', 4]] }, { tu: { prop: 'k2', size: CO_ }, den: { prop: 'k5', size: CO_ }, do: [['call', 'ghep', 5]] }, { tu: { prop: 'k3', size: CO_ }, den: { prop: 'k6', size: CO_ }, do: [['call', 'ghep', 6]] }], onDone: [['call', 'ghep', 4], ['call', 'ghep', 5], ['call', 'ghep', 6]] } },
        { goc: 't4.l3', focus: khung(C + 2.25, 0.94, -0.75, 2.55, 3), do: [['call', 'ghep', 4, [C + 1.62, 1.38, -0.80], 0.70, 16], ['call', 'kq', 4, [C + 1.62, 0.96, -0.60]], noi('bedeo', [C + 2.1, 2.2], 'cheer'), im('com', [C + 1.6, 1])] },
        { goc: 't4.l4', focus: khung(C + 1.42, 0.60, -0.45, 2.45, 5), do: [['call', 'ghep', 4], ['call', 'the', 'k7', 'dat', { p: [C + 1.62, 0.40, -0.26], roll: -7, run: 2, co: 0.98 }], im('com', [C + 1.18, -0.2]), im('bedeo', [C + 1.18, -0.2]), ['emit', 'dust', [C + 1.62, 0.08, -0.2], { n: 5 }]] },
        { goc: 't4.l5', focus: khung(C + 0.60, 0.86, -1.6, 2.9, 4), do: [['call', 'the', 'k7', 'dat', { p: [C + 1.98, 0.32, -0.55], roll: -7, run: 2, co: 0.78 }], noi('bin', [C + 0.3, 3], 'gasp'), ...sau(2400, noi('bin', [C - 0.5, 0], 'pointAt'), ['rung', 'cup', 1200])] },
        { goc: 't4.l6', focus: khung(C + 1.35, 0.66, -1.0, 2.1, 7), do: [['call', 'the', 'k7', 'o', { p: [C + 0.42, 1.52, -1.30], g: 0.5, co: 0.6 }], ['call', 'du', 'tay'], im('bin', [C + 1.35, -1]), ...sau(1500, im('bedeo', [C + 1.35, -1.1], 'gasp'), im('com', [C + 1.1, 0.4], 'gasp'))] },
        { goc: 't4.l7', focus: khung(C + 1.35, 0.62, -1.1, 1.75, 6), do: [['call', 'du', 'len'], ['pose', 'du', 'idle', [C + 1.35, 3], true], im('com', [C + 1.1, 0.2]), im('bedeo', [C + 1.4, -0.2])] },
        { goc: 't4.l8', focus: khung(C + 0.80, 1.02, -1.1, 3.45, 4), do: [['call', 'the', 'k8', 'o', { p: [C + 1.72, 1.24, -1.05], g: 0.6 }], ['call', 'the', 'k7', 'o', { p: [C - 0.22, 1.24, -0.75], g: 0.6 }], im('com', [C + 0.9, 1], 'pointAt'), ...sau(1700, ['call', 'du', 'xuong'])],
          interactive: { type: 'noi', hint: '✨ Nối hai tấm thẻ cuối cùng nào!', settleMs: 1900, thuTu: [0], cap: [{ tu: { prop: 'k7', size: CO_ }, den: { prop: 'k8', size: CO_ }, do: [['call', 'ghep', 7]] }], onDone: [['call', 'ghep', 7], ['call', 'du', 'xuong']] } },
        { goc: 't4.l9', focus: khung(C - 0.15, 1.42, -1.4, 5.2, 3), do: [['call', 'du', 'xuong'], ...[4, 5, 6, 7].map((n, i) => ['call', 'ghep', n, [C - 2.35 + 1.45 * i, 2.35 + 0.28 * (i % 3 ? 1 : 0), -1.9], 0.66, 30]), noi('besao', [C + 0.8, 3], 'cheer'), im('com', [C + 0.3, 3], 'cheer'), im('bedeo', [C + 2, 3], 'cheer'), im('deo', [C - 1.3, 3], 'cheer'), im(V, [C - 1.8, 3], 'cheer'), im('bin', [C, 3], 'clap'), ['emit', 'confetti', [C - 0.2, 2.6, -1.0], { ms: 3000, rate: 22, co: 1.9, area: [2.4, 0.2, 0.4] }]] },
        { goc: 't4.l10', focus: khung(C - 0.42, 0.90, -1.0, 2.75, 4), do: [...[4, 5, 6, 7].map((n) => ['call', 'ghep', n]), noi('bin', [C - 0.2, 3]), ['walk', 'deo', [C - 1.17, -0.98], [C - 0.5, -0.9], 1.4], ['walk', 'com', [C + 0.13, -0.96], [C - 0.5, -0.9], 1.2], ...sau(1300, im('deo', [C - 0.5, -0.85]), ['call', 'nangcup', 1], im('com', [C - 0.5, -0.92])), ...sau(2300, ['put', 'cup', [CUP[0], CUP[1] + 0.05, CUP[2]], [0, 0, 0], 420], ['emit', 'sparkle', [CUP[0], 0.95, -0.8], { ms: 2500, rate: 9, area: [0.3, 0.2, 0.1] }])] },
        { goc: 't4.l11', focus: khung(C - 2.32, 0.50, -0.5, 2.05, 5), do: [['gian', 'deo'], ['call', 'nangcup', 0], ['put', 'cup', CUP, [0, 0, 0], 300], im('deo', [C - 1.9, 0.4]), im('com', [C - 1.6, 0.6]), noi(V, [C - 2.1, 3], 'clap'), ['call', 'moi', 'cdo3', 1], ...sau(2600, noi(V, [C - 2.72, -0.5], 'pointAt'))] },
        { goc: 't4.l12', focus: khung(C - 2.42, 0.84, -0.6, 2.5, 4), do: [['call', 'moi', 'cdo3', 0], im(V, [C - 2.7, 3], 'cheer'), ['call', 'thach'], ...sau(900, im('deo', [C - 2.4, 0.2], 'cheer'), im('com', [C - 2, 0.4], 'clap'), im('bedeo', [C - 1, 0.6], 'cheer'))] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: khung(C - 0.2, 1.05, -1.1, 4.8, 4), do: [], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: khung(BANG.bang3[0] + 0.1, 1.60, -2.4, 2.35, 2), do: [['light', 'khuya', 2600], ['call', 'cat', 'bang3', 0], ['call', 'bang', { man: null, dong3: 1, toi: 0, tat: 0 }], ...sau(1700, ['call', 'bang', { tat: 1 }]), im(V, [C - 2.9, -2.4])] },
      ] },
  ],
};
