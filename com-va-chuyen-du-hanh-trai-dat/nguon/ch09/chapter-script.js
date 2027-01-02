// Chương 9 · Trái Đất quả cầu tuyết.  a: bờ đá đen trong mưa, vây đá chĩa ra biển, rồi phủ tuyết với quả địa cầu lớn (x -12) · b: khe băng xanh ngọc, ô cửa sổ băng nhìn xuống biển (x 0) · d: đồng băng, núi lửa khói đen, vịnh đóng băng (x 12) · c: biển sâu có lá Charnia (x 25), thềm cát nông của Dickinsonia (x 33,5)
// Bé làm: vuốt cho siêu lục địa tách ra, biển tràn vào · xoay quả địa cầu cho băng lan từ hai cực tới xích đạo · rọi đèn xuống đáy biển tối tìm ba đám vi khuẩn · kéo cho chăn khí dày lên, băng tan, biển xanh hiện ra.
import { doChung, bongDat, bongThu, congMo, congDong, kimQuay, ghiVo, catVo, banDo, khungChan } from '../shared/traidat.js?v=3';
const A = -12, B = 0, D = 12, C = 25, E = 33.5;
const khung = (x, y, z, dist, pitch = 5, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 41, up: up ?? 0.06 });
const chan = (x, d, o = {}) => khungChan(x, d, { za: -0.18, zt: -0.6, ...o });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const CO = [1.72, 1.30, 1.12], BA1 = [A - 0.35, -0.42], BA2 = [A - 0.55, -0.45], BB = [B - 1.5, -0.45], BD = [D - 1.55, -0.42], BC = [C - 1.05, -0.45], BE = [E - 1.35, -0.42], MAY = [A - 3.35, 0, -2.0];
// ── trang 1: bản đồ bầu dục, sáu mảnh đất
const BD1 = [A + 2.1, 0, -1.45], MANH = [['m1', 0.02, 0.01, 4], ['m2', 0.20, 0.16, -9], ['m3', -0.19, 0.17, 10], ['m4', -0.27, -0.07, -8], ['m5', 0.03, -0.17, 7], ['m6', 0.28, -0.08, 9]];
const datLien = () => MANH.flatMap(([m]) => [['move', `rodinia/${m}`, [0, 0, 0], 0], ['turn', `rodinia/${m}`, [0, 0, 0], 0]]), datTach = (k = 1) => MANH.flatMap(([m, x, y, r]) => [['move', `rodinia/${m}`, [x * k, y * k, 0], 0], ['turn', `rodinia/${m}`, [0, 0, r * k], 0]]);
const KHI6 = [1, 2, 3, 4, 5, 6, 7, 8].map((i) => `khi${i}`);
// ── quả địa cầu: băng lan tới vành thứ n (1 = hai cực … 6 = xích đạo)
const LAN = 0.93, bang = (k, n, ms = 0) => [1, 2, 3, 4, 5, 6].map((i) => ['size', `${k}/b${i}`, i <= n ? 1 : LAN, ms]), CAU = [A + 2.35, 0, -2.5], TAM = [CAU[0], 1.42, CAU[2]];
const TIA = [1, 2, 3], tiaAn = () => TIA.flatMap((i) => [['size', `tianang/x${i}`, 1, 0], ['size', `tianang/l${i}`, 1, 0]]).concat([['hide', 'tianang']]);
const tiaChay = () => [['show', 'tianang'], ...TIA.flatMap((i) => [['hide', `tianang/x${i}`], ['hide', `tianang/l${i}`], ...sau(300 + i * 260, ['show', `tianang/x${i}`], ['size', `tianang/x${i}`, 1, 520, 0.05]), ...sau(900 + i * 260, ['show', `tianang/l${i}`], ['size', `tianang/l${i}`, 1, 620, 0.05], ['emit', 'sparkle', [TAM[0] - 0.7 + 0.45 * i, 2.15, TAM[2] + 0.75], { n: 5, area: [0.1, 0.1, 0.05] }])])];
// ── áo ấm
const AO = [['aocom', 'com', 'spine'], ['mucom', 'com', 'head'], ['aoti', 'ti', 'spine'], ['muti', 'ti', 'head'], ['khanlich', 'lichnho', 'head'], ['mulich', 'lichnho', 'head'], ['musao', 'sao', 'head']];
const aoMac = () => AO.map(([k, id, khop]) => ['call', 'gan', k, id, khop, [0, 0, 0], [0, 0, 0], 1]), aoCat = () => AO.map(([k]) => ['hide', k]);
// ── trang 3: ô cửa sổ băng
const O = [B + 1.85, 0, -2.4], o = (x, y, z = 0.3) => [O[0] + x, y, O[2] + z], VK = [1, 2, 3].map((i) => `cuaso/vk${i}`), HOI = [1, 2, 3, 4, 5].map((i) => `hoi${i}`), MPH = o(0.73, 1.16);
const phunDat = () => [['show', 'cuaso/mieng'], ['size', 'cuaso/mieng', 1, 0], ['glow', 'cuaso/mieng', 0.30, 0, 0, '#ffa060'], ['call', 'hoi', 1]], phunAn = () => [['size', 'cuaso/mieng', 1, 0], ['hide', 'cuaso/mieng'], ['call', 'hoi', 0]];
const vkDat = () => VK.flatMap((v) => [['show', v], ['size', v, 1, 0], ['glow', v, 0.25, 0, 0, '#ffd0a0']]), vkAn = () => VK.flatMap((v) => [['size', v, 1, 0], ['hide', v]]);
const oDat = () => [['show', 'cuaso'], ['size', 'cuaso', 1, 0], ['glow', 'cuaso/nen', 0.16, 0, 0, '#bfeeff'], ['show', 'vung'], ['size', 'vung', 1, 0], ['fade', 'cuaso/glassyTia', 0.36, 0, 0.36]];
// ── trang 4: quả địa cầu nhỏ, chăn khí, vịnh băng mười lăm tấm
const CD = [D + 1.45, 0, -1.55], SD = 0.56, TD = [CD[0], 1.42 * SD, CD[2]], TAMB = Array.from({ length: 15 }, (_, i) => `vinh/p${i + 1}`), NHOM = [[7, 8, 3, 12], [2, 6, 9, 13], [4, 11, 1, 14], [5, 10, 15]].map((L) => L.map((i) => `vinh/p${i}`));
const vinhDat = () => [['show', 'vinh'], ...TAMB.flatMap((p) => [['show', p], ['size', p, 1, 0]])], vinhTan = () => TAMB.flatMap((p) => [['size', p, 0.05, 0], ['hide', p]]), tamTan = (g, ms = 1300) => NHOM[g].flatMap((p, i) => [['delay', i * 130, ['size', p, 0.05, ms, 1]], ['delay', i * 130 + ms, ['hide', p]]]), tamDong = (ms = 1100) => [['show', 'vinh'], ...TAMB.flatMap((p, i) => [['show', p], ['size', p, 1, ms, 0.05]])];
const LK = [1, 2, 3].map((i) => `chankhi/glassyK${i}`), chanMong = () => [['show', 'chankhi'], ['show', LK[0]], ['size', LK[0], 0.94, 0], ['fade', LK[0], 0.16, 0, 0.16], ...LK.slice(1).flatMap((k) => [['size', k, 0.66, 0], ['fade', k, 0.02, 0, 0.02]])], chanDay = () => [['show', 'chankhi'], ...LK.flatMap((k, i) => [['size', k, 1, 0], ['fade', k, [0.34, 0.26, 0.20][i], 0, 0.3]])];
const cauD = (n) => [['show', 'cau2'], ['size', 'cau2', 1, 0], ...bang('cau2', n)], BOT = ['d1', 'd2', 'k1', 'k2', 'k3'].map((k) => `botda/${k}`), NO = [1, 2, 3, 4, 5, 6].map((i) => `taono/t${i}`);
const botDat = () => [['show', 'botda'], ...BOT.flatMap((k) => [['show', k], ['size', k, 1, 0]])], botAn = () => [...BOT.map((k) => ['size', k, 1, 0]), ['hide', 'botda']], noDat = () => [['show', 'taono'], ...NO.flatMap((k) => [['show', k], ['size', k, 1, 0]])], noAn = () => [...NO.map((k) => ['size', k, 1, 0]), ['hide', 'taono']];
const MIENG = [D + 1.9, 3.8, -12.2];
// ── trang 5
const LA = [[1.75, -2.35, 2.05, 1, -5], [2.75, -2.75, 1.75, 2, 7], [0.75, -3.15, 2.0, 2, 4], [3.75, -2.2, 1.35, 1, 9], [-0.45, -3.5, 1.7, 1, -6]];
const DK = { dk1: [[E + 2.3, 0.15, -1.62], [17, 14, 0], 1], dk2: [[E + 3.9, 0.17, -2.0], [16, -24, 0], 0.62], dk3: [[E + 0.75, 0.24, -2.35], [18, 30, 0], 0.5] }, THAM = [E + 0.85, 0, -0.88], KB = [E + 1.05, 0.042, -0.86], VC = [E - 3.65, 0, -1.45], PD = [E + 0.95, 0, -0.95];
const dkDat = () => Object.entries(DK).flatMap(([k, [p, r]]) => [['show', k], ['size', k, 1, 0], ['put', k, p, r, 0, 0]]);
const botNuoc = (...L) => [['stop', 'bubbles'], ...L.map(([p, rate, co, area]) => ['emit', 'bubbles', p, { loop: true, rate, co, area }])];

const nhan = (e, x, y, z) => { const s = e?.__rest?.s; if (s) e.setLocalScale(s.x * x, s.y * y, s.z * z); };
function song(ctx) {   // một vòng chạy cho mọi thứ sống động của chương
  const { world } = ctx; if (world.__c9) return world.__c9; const N = (k, n) => world.P.node(`${k}/${n}`), loc = (re) => world.root.find((e) => re.test(e.name));
  const st = world.__c9 = { bien: null, goc: 0, v: 8, da: 0, khoi: 0, hoi: 0, khi: null, nKhi: 0, kb: 0, kx: 0 }, tran = loc(/^Z_c__glow/), can = loc(/__distant__/);
  const KH = { b: loc(/^Z_b__/), c: loc(/^Z_c__(?!glow)/), d: loc(/^Z_d__/) };
  st.khu = (s) => { for (const k of ['b', 'd', 'c']) KH[k].forEach((e) => { e.enabled = s.includes(k); }); }; const NG = new pc.Quat().setFromEulerAngles(24, 0, -10), Q1 = new pc.Quat(), Q2 = new pc.Quat();
  st.doiBien = (on) => { if (st.bien === on) return; st.bien = on; tran.forEach((e) => { e.enabled = Boolean(on); }); can.forEach((e) => { e.enabled = !on; }); };
  pc.Application.getApplication().on('update', (dt) => {
    const t = performance.now() / 1000, P = world.props, d = Math.min(dt, 0.1);
    // quả địa cầu tự quay chậm; bé xoay thì có đà quay nhanh
    st.da *= Math.exp(-1.6 * d); st.goc = (st.goc + (st.v + st.da) * d) % 360;
    for (const k of ['diacau', 'cau2']) if (P[k].enabled) for (const n of ['qua', 'b1', 'b2', 'b3', 'b4', 'b5', 'b6']) N(k, n)?.setLocalRotation(Q2.mul2(NG, Q1.setFromEulerAngles(0, st.goc, 0)));
    // khói đen hai miệng núi
    for (let i = 0; i < 9; i++) { const e = P[`khoi${i + 1}`]; e.enabled = Boolean(st.khoi); if (!st.khoi) continue; const nho = i > 5, n = nho ? 3 : 6, u = (t * (nho ? 0.13 : 0.085) + (i % 6) / n) % 1, s = (nho ? 0.28 + 0.9 * u : 0.75 + 2.3 * u) * (u < 0.1 ? u / 0.1 : u > 0.82 ? (1 - u) / 0.18 : 1), g = nho ? [MIENG[0] - 3.1, 1.75, MIENG[2] + 1.4] : MIENG; e.setPosition(g[0] + 0.3 * Math.sin(i * 2.3) + (nho ? 0.9 : 2.3) * u * u, g[1] + (nho ? 2.0 : 4.6) * u, g[2] - 0.3 * (i % 2)); e.setLocalScale(Math.max(0.02, s), Math.max(0.02, s * 0.9), Math.max(0.02, s)); e.setLocalEulerAngles(0, i * 60, t * 7 * (i % 2 ? 1 : -1)); }
    // nước nóng phun lên trong ô cửa sổ
    HOI.forEach((k, i) => { const e = P[k]; e.enabled = Boolean(st.hoi && P.cuaso.enabled); if (!e.enabled) return; const u = (t * 0.26 + i / HOI.length) % 1, s = (0.35 + 1.0 * u) * (u < 0.12 ? u / 0.12 : u > 0.7 ? (1 - u) / 0.3 : 1); e.setPosition(MPH[0] + 0.07 * Math.sin(t * 1.6 + i * 2) * u * 2, MPH[1] + 0.72 * u, MPH[2] - 0.10); e.setLocalScale(Math.max(0.02, s), Math.max(0.02, s), Math.max(0.02, s * 0.5)); e.setLocalEulerAngles(0, 0, 20 * Math.sin(t + i)); });
    if (P.cuaso.enabled) { for (let i = 1; i <= 3; i++) { N('cuaso', `tao${i}`)?.setLocalEulerAngles(0, 0, 5 * Math.sin(t * 1.3 + i * 1.7)); const v = N('cuaso', `vk${i}`); if (v?.enabled && !v.__anim) v.setLocalEulerAngles(0, 0, 8 * Math.sin(t * 1.8 + i * 2)); } }
    if (P.vung.enabled) for (const i of [1, 2]) { const e = N('vung', `dan${i}`), r = e?.__rest?.p; if (r) { e.setLocalPosition(r.x + 0.035 * Math.sin(t * 1.5 + i * 2.1), r.y + 0.006 * Math.sin(t * 3 + i * 3), r.z + 0.020 * Math.cos(t * 1.3 + i * 1.7)); } }
    // cụm khí giữ ấm: 'hut' = theo mưa chui vào đá · 'quanh' = bay vòng quanh quả địa cầu nhỏ
    KHI6.forEach((k, i) => { const e = P[k]; e.enabled = Boolean(st.khi && i < st.nKhi); if (!e.enabled) return; if (st.khi === 'hut') { const u = (t * 0.17 + i * 0.618) % 1, x = A - 1.9 + 4.4 * ((i * 0.618 + 0.1) % 1), s = 0.85 * (u < 0.1 ? u / 0.1 : u > 0.72 ? Math.max(0, (1 - u) / 0.28) : 1); e.setPosition(x + 0.10 * Math.sin(t * 1.3 + i), 2.25 - 2.15 * u * u, -2.55 - 0.45 * (i % 3)); e.setLocalScale(Math.max(0.02, s), Math.max(0.02, s), Math.max(0.02, s)); e.setLocalEulerAngles(0, 0, 8 * Math.sin(t * 1.7 + i)); } else { const a = t * 0.42 + i * 2 * Math.PI / 8, s = 0.62; e.setPosition(TD[0] + 1.18 * Math.cos(a), TD[1] + 0.30 + 0.34 * Math.sin(a * 2 + i), TD[2] + 0.95 * Math.sin(a)); e.setLocalScale(s, s, s); e.setLocalEulerAngles(0, 0, 8 * Math.sin(t * 1.7 + i)); } });
    LK.forEach((k, i) => { if (P.chankhi.enabled) world.P.node(k)?.setLocalEulerAngles(0, t * (6 + 3 * i) * (i % 2 ? -1 : 1), 8 * Math.sin(t * 0.5 + i)); });
    NO.forEach((k, i) => { const e = P.taono.enabled && world.P.node(k), r = e?.__rest?.p; if (r) e.setLocalPosition(r.x + 0.05 * Math.sin(t * 0.6 + i), r.y + 0.008 * Math.sin(t * 1.4 + i * 2), r.z); });
    if (!st.bien) return;
    for (const [k, x, i] of [['la', C, 1], ['lb', C, 2], ['lc', E, 1], ['ld', E, 2]]) { const e = P[k]; if (!e.enabled) continue; const s = i === 1 ? 1 : -1, w = 1.3 + 0.05 * Math.sin(t * 0.8 + i * 1.9); e.setPosition(x + s * 0.16 * Math.sin(t * 0.55 + i), 0.030 + 0.008 * i, -1.25 + s * 0.13 * Math.cos(t * 0.47)); e.setLocalScale(w, 1, w * (1 + 0.05 * Math.sin(t * 1.1 + i))); }
    LA.forEach(([, , , , ng], i) => { const e = P[`lac${i + 1}`]; if (e.enabled) e.setLocalEulerAngles(3 * Math.sin(t * 0.7 + i * 1.3), ng * 2, -ng * 0.5 + 5 * Math.sin(t * 0.85 + i * 1.1)); });
    Object.keys(DK).forEach((k, i) => { if (P[k].enabled) nhan(N(k, 'than'), 1 + 0.018 * Math.sin(t * 1.1 + i * 2), 1 + 0.16 * Math.sin(t * 1.1 + i * 2 + 1), 1 - 0.018 * Math.sin(t * 1.1 + i * 2)); });
    const kb = P.kimber; if (kb.enabled) { st.kx += (st.kb - st.kx) * d * 0.5; const c = Math.sin(t * 2.4); kb.setPosition(KB[0] - st.kx, KB[1], KB[2] + 0.02 * Math.sin(t * 0.6)); N('kimber', 'voi')?.setLocalEulerAngles(0, 16 * Math.sin(t * 1.2), 7 + 8 * c); nhan(N('kimber', 'vo'), 1 + 0.03 * c, 1 - 0.03 * c, 1); nhan(N('kimber', 'diem'), 1 + 0.035 * Math.sin(t * 2.4 + 0.8), 1, 1 + 0.02 * c); }
  });
  return st;
}
const calls = {
  bien(ctx, on) { song(ctx).doiBien(on); },
  khu(ctx, s) { song(ctx).khu(s); },
  da(ctx) { const st = song(ctx); st.da = Math.min(150, st.da + 55); },
  khoi(ctx, on) { song(ctx).khoi = on; }, hoi(ctx, on) { song(ctx).hoi = on; },
  khi(ctx, kieu, n = 0) { const st = song(ctx); st.khi = kieu; st.nKhi = n; },
  bo(ctx, x) { const st = song(ctx); st.kb = x; if (ctx.now) st.kx = x; },
};
const troi = (on) => [['call', 'bien', on]], yenHet = () => [['call', 'khoi', 0], ['call', 'hoi', 0], ['call', 'khi', null, 0]];
const mua = () => [['emit', 'rain', [A - 0.2, 4.2, -1.6], { loop: true, rate: 90, area: [6.5, 0.4, 2.6] }], ['emit', 'rain', [A + 0.5, 4.6, -5.5], { loop: true, rate: 70, area: [9, 0.4, 2.4], co: 1.3 }]], tuyetRoi = (x) => ['emit', 'snow', [x, 3.6, -1.4], { loop: true, rate: 22, area: [5.5, 0.4, 2.2], co: 1.3 }];

export const CHAPTER_SCRIPT = {
  n: 9, id: 'traidat-ch09', v: 1, icon: '❄️',
  cast: [], calls, dress: [],
  moods: {
    cloudy: { tint: [0.97, 0.985, 1.0], k: 1.12, exposure: 1.0, sky: ['#5a9cd6', '#7cb2e2', '#a4cbe8', '#d4e0ea', '#f4e6dc'], cloud: ['#f6f8fc', '#94a8c8', 1], fog: '#c8d6e6' },
    bang: { k: 1.08, exposure: 0.95, sky: ['#4a92dc', '#74b2ea', '#a8d2f2', '#e4e4f0', '#ffe8d4'] },
    khe: { tint: [0.95, 0.99, 1.0], sun: '#fffaf0', k: 1.12, dir: [-3.5, 7.4, 8.0], ambient: [0.15, 0.21, 0.28], clear: [0.55, 0.82, 0.94], exposure: 0.97, fog: '#b4e2f2', fs: 18, fe: 60, glow: 0.35, rays: 0.42, sky: ['#4ca4e0', '#74c0ec', '#a4dcf2', '#d4f2f6', '#f4fcf4'], cloud: ['#ffffff', '#b4dcee', 0.8], stars: 0, orb: 0 },
    am: { tint: [1.0, 0.985, 0.965], sun: '#ffeccc', k: 1.14, dir: [6, 5.6, 8.4], ambient: [0.15, 0.17, 0.23], clear: [0.58, 0.80, 0.93], exposure: 0.95, fog: '#f0e4e0', fs: 24, fe: 84, glow: 0.3, sky: ['#469ae0', '#6cb8ec', '#9cd4f2', '#f0e6dc', '#ffe0b4'], cloud: ['#fffaf2', '#e0c8cc', 0.95], stars: 0, orb: 0 },
    biensau: { tint: [0.82, 0.90, 1.0], k: 1.10, ambient: [0.18, 0.22, 0.33], rays: 0.6 }, bien: { rays: 0.8 },
  },
  props: {
    ...doChung({ mtg: MAY, zone: 'a', yaw: 18 }),
    rodinia: { zone: 'a', at: BD1, rot: [-9, -7, 0], hidden: true }, tuyet: { zone: 'a', at: [A, 0, 0], hidden: true, thoang: true }, diacau: { zone: 'a', at: CAU, hidden: true }, tianang: { zone: 'a', at: TAM, hidden: true, thoang: true },
    ...Object.fromEntries(KHI6.map((k) => [k, { model: 'khi', at: [A, 2, -3], hidden: true, thoang: true }])),
    ...Object.fromEntries(AO.map(([k]) => [k, { at: [A, 0, 0], hidden: true }])),
    cuaso: { zone: 'b', at: O, off: ['mieng', 'vk1', 'vk2', 'vk3'] }, vung: { zone: 'b', at: [B + 1.25, 0, -0.98] }, ...Object.fromEntries(HOI.map((k) => [k, { model: 'hoi', zone: 'b', at: MPH, hidden: true }])),
    ...Object.fromEntries([1, 2, 3, 4, 5, 6, 7, 8, 9].map((k) => [`khoi${k}`, { model: 'khoiden', zone: 'd', at: MIENG, hidden: true }])),
    vinh: { zone: 'd', at: [D, 0, 0] }, botda: { zone: 'd', at: [D, 0, 0], hidden: true }, taono: { zone: 'd', at: [D, 0, 0], hidden: true }, cau2: { model: 'diacau', zone: 'd', at: CD, scale: SD }, chankhi: { zone: 'd', at: TD, scale: SD, hidden: true, thoang: true },
    ...Object.fromEntries(LA.map(([x, z, s, m, ng], i) => [`lac${i + 1}`, { model: `charnia${m}`, zone: 'c', at: [C + x, 0, z], scale: s, rot: [0, ng * 2, 0] }])),
    ...Object.fromEntries(Object.entries(DK).map(([k, [p, r, s]]) => [k, { model: 'dickin', zone: 'c', at: p, rot: r, scale: s }])), thamvk: { zone: 'c', at: THAM, off: ['v1', 'v2', 'v3', 'v4'] }, kimber: { zone: 'c', at: KB }, vococ: { zone: 'c', at: VC, scale: 1.25, rot: [0, 8, 0] }, phienda: { zone: 'c', at: PD, rot: [0, -12, 0], hidden: true },
    ...Object.fromEntries([['la', C], ['lb', C], ['lc', E], ['ld', E]].map(([k, x], i) => [k, { model: 'luoi', zone: 'c', at: [x, 0.035, -1.25], rot: [0, i % 2 ? 180 : 0, 0], thoang: true }])),
    tem: { zone: 'c', at: [C, 1.4, 0], hidden: true },
  },
  scenes: [
    // ═════ trang 1 · bờ đá đen trong mưa
    { zone: 'a', light: 'cloudy', title: 'Rô-đi-ni-a, cách đây khoảng 1 tỉ năm',
      camera: chan(A - 0.2, 6.3, { za: 0.06, zt: -1.5, pitch: 4 }), close: chan(A - 0.3, 3.6),
      startActors: { com: { x: A - 0.42, z: -0.62, yaw: 4 }, ti: { x: A - 1.18, z: -0.30, yaw: 14 }, lichnho: { x: A + 0.34, z: -0.26, yaw: -10 }, sao: { x: A - 0.02, y: 1.40, z: -0.82, yaw: -4 } },
      setup: [['call', 'khu', []], ...troi(false), ...yenHet(), ['hide', 'tuyet'], ['hide', 'diacau'], ...tiaAn(), ...aoCat(), ['show', 'rodinia'], ['size', 'rodinia', 1, 0], ...datLien(), ['hide', 'cong'], ...bongDat(...BA1, CO)],
      cham: [{ goc: 't1.c1', at: 'lichnho', d: [0, 0.42, 0], tu: 2, den: 6 }, { goc: 't1.c2', at: [BD1[0], 1.2, BD1[2] + 0.1], tu: 8 }, { goc: 't1.c3', at: 'sao', d: [0, 0.3, 0], tu: 8 }],
      beats: [
        { goc: 't1.l1', do: [['hide', 'rodinia'], ['hide', 'bong'], ['put', 'mtg', [A - 2.3, 3.9, -3.6], [0, 18, -8], 0, 0], ['delay', 200, ['show', 'mtg']], ['delay', 220, ['put', 'mtg', MAY, [0, 18, 0], 2100, 0]], ['delay', 2350, ['emit', 'dust', [MAY[0], 0.05, -1.2], { n: 16, area: [1.0, 0.03, 0.3], co: 2 }]], ...congMo(A - 0.3, -2.0, 4, 800), ...[['ti', -0.75, -1.45], ['com', -0.3, -1.72], ['lichnho', 0.15, -1.45]].map(([id, x, z]) => ['enter', id, [A + x, z], [A, 2]]), ['enter', 'sao', [A - 0.3, -1.9], [A, 2]],
          ...sau(1300, ['walk', 'lichnho', [A + 0.34, -0.26], [A, 2], 1.6]), ...sau(1700, ['walk', 'ti', [A - 1.18, -0.30], [A - 0.6, 2], 1.5]), ...sau(2100, ['walk', 'com', [A - 0.42, -0.62], [A, 2], 1.4]), ...sau(1500, ['fly', 'sao', [A - 0.02, 1.40, -0.82], [A, 2], 1.4]), ...sau(3000, ...kimQuay(3, 1900)), ...sau(3600, ...congDong(600))] },
        { goc: 't1.l2', focus: chan(A - 0.7, 3.0, { yaw: 5 }), do: [['hide', 'cong'], ['show', 'mtg'], ['put', 'mtg', MAY, [0, 18, 0], 0, 0], ...bongDat(...BA1, CO), noi('ti', [A - 1.0, 2.2], 'cheer'), ...sau(1700, noi('ti', [A + 0.1, 1.6])), im('com', [A - 0.9, 1.4]), im('lichnho', [A - 0.5, 1.6])] },
        { goc: 't1.l3', focus: chan(A + 0.55, 4.3, { yaw: -3, zt: -0.9 }), do: [['show', 'rodinia'], ['size', 'rodinia', 1, 900, 0.05], ['emit', 'sparkle', [BD1[0], 1.2, BD1[2] + 0.3], { n: 16, area: [0.9, 0.6, 0.05] }], noi('lichnho', [A + 0.2, 2.2], 'wave'), ...sau(1800, noi('lichnho', [A + 1.5, 0.4], 'pointAt')), im('com', [A + 1.6, 0.1]), im('ti', [A + 1.4, 0.3])] },
        { goc: 't1.l4', focus: chan(BD1[0] - 0.75, 4.4, { yaw: -4 }), do: [['size', 'rodinia', 1, 0], noi('lichnho', [A + 1.5, 0.3], 'holdShow'), ...MANH.flatMap(([m], i) => sau(500 + i * 240, ['glow', `rodinia/${m}`, 0.35, 260, 0, '#ffe0a0'], ['delay', 420, ['glow', `rodinia/${m}`, 0, 500, 0.35, '#ffe0a0']])), im('com', [A + 1.6, 0.1]), im('sao', [A + 1.6, 0.4])] },
        { goc: 't1.l5', focus: chan(A - 0.1, 2.9, { yaw: 3 }), do: [noi('com', [A - 0.1, 2.2], 'wave'), ...sau(1500, noi('com', 'lichnho')), im('lichnho', [A - 0.3, 1.6]), im('ti', [A, 1.8])] },
        { goc: 't1.l6', focus: chan(A - 0.25, 3.2, { yaw: -3 }), do: [['walk', 'ti', [A - 1.14, -0.44], [A, 1.6], 0.8], noi('lichnho', [A - 0.1, 2.2], 'holdShow'), ...sau(1500, noi('lichnho', 'com')), im('com', 'lichnho', 'clap'), ['emit', 'hearts', [A + 0.3, 1.0, 0], { n: 5, area: [0.3, 0.1, 0.05] }]] },
        { goc: 't1.l7', focus: chan(A + 0.55, 4.6, { zt: -1.0 }), do: [...datLien(), im('com', [A + 1.6, 0.1]), im('ti', [A + 1.4, 0.3]), im('lichnho', [A + 1.5, 0.4], 'pointAt'), im('sao', [A + 1.4, 0.4])],
          interactive: { type: 'swipe', hint: '🌊 Vuốt cho các mảnh đất tách ra', at: [BD1[0], 1.18, BD1[2] + 0.1], size: 230, need: 1100, focus: khung(BD1[0], 1.16, -1.4, 3.3, 3, -5), drive: MANH.flatMap(([m, x, y, r]) => [['move', `rodinia/${m}`, [x, y, 0], [0, 0, 0]], ['turn', `rodinia/${m}`, [0, 0, r], [0, 0, 0]]]),
            during: [['emit', 'drops', [BD1[0], 1.2, BD1[2] + 0.2], { n: 5, area: [0.4, 0.25, 0.03], co: 1.2 }]], duringMs: 300, steps: [{ at: 0.5, do: [['emit', 'sparkle', [BD1[0], 1.2, BD1[2] + 0.2], { n: 8, area: [0.5, 0.3, 0.03] }]] }], onDone: [...datTach(), ['fx', [BD1[0], 1.3, BD1[2] + 0.3]], im('com', [A + 0.6, 1.8], 'gasp'), im('ti', [A + 0.2, 2], 'gasp'), im('sao', [A + 0.4, 2], 'cheer')] } },
        { goc: 't1.l8', focus: chan(A + 0.7, 4.9, { zt: -1.2, yaw: -4 }), do: [...datTach(), ...mua(), noi('lichnho', [A + 0.3, 2.2], 'holdShow'), ...sau(2100, noi('lichnho', [A + 1.5, 0.4], 'pointAt')), im('com', [A + 1.2, 0.8], 'gasp'), im('ti', [A + 1.2, 0.8]), ['fly', 'sao', [A - 0.10, 1.34, -0.7], [A + 1, 1.4], 0.9]] },
        { goc: 't1.l9', focus: chan(A - 0.1, 5.2, { zt: -1.4, pitch: 2, yaw: 3 }), do: [...datTach(), ...mua(), ['call', 'khi', 'hut', 8], noi('lichnho', [A - 0.4, 2.2], 'holdShow'), ...sau(2600, noi('lichnho', [A + 1.1, -0.9], 'pointAt')), ...sau(5200, noi('lichnho', [A + 0.1, 2.2])), im('com', [A + 1.2, -1.2]), im('ti', [A - 1.9, -1.4])] },
        { goc: 't1.l10', focus: chan(A - 0.05, 3.1, { yaw: -4 }), do: [...datTach(), ...mua(), ['call', 'khi', 'hut', 3], ['fly', 'sao', [A - 0.04, 1.20, -0.55], [A + 0.2, 2.2], 0.8], noi('sao', [A + 0.2, 2.2], 'gasp'), ...sau(1500, noi('sao', [A + 0.3, 1.2])), im('com', [A + 0.1, 1.6]), im('lichnho', [A + 0.1, 1.4]), im('ti', [A + 0.2, 1.4], 'gasp')] },
      ] },
    // ═════ trang 2 · quả cầu tuyết
    { zone: 'a', light: 'bang', title: 'Quả cầu tuyết',
      camera: chan(A + 0.55, 6.6, { za: 0.06, zt: -1.6, pitch: 3 }), close: chan(A - 0.5, 3.6),
      leave: [['size', 'rodinia', 0.03, 400, 1], ['delay', 420, ['hide', 'rodinia']]],
      startActors: { com: { x: A - 1.28, z: -0.62, yaw: 26 }, ti: { x: A - 0.50, z: -0.30, yaw: 20 }, lichnho: { x: A + 0.42, z: -0.52, yaw: 6 }, sao: { x: A - 0.88, y: 1.44, z: -0.85, yaw: 16 } },
      setup: [['call', 'khu', []], ...troi(false), ...yenHet(), ['size', 'rodinia', 1, 0], ['hide', 'rodinia'], ['show', 'tuyet'], ['size', 'tuyet', 1, 0], ['show', 'mtg'], ['put', 'mtg', MAY, [0, 18, 0], 0, 0], ['show', 'diacau'], ['size', 'diacau', 1, 0], ...bang('diacau', 2), ...tiaAn(), ...bongDat(...BA2, CO), ...aoCat(), tuyetRoi(A)],
      cham: [{ goc: 't2.c1', at: [TAM[0], 1.5, TAM[2] + 1.1], tu: 6, den: 8 }, { goc: 't2.c2', at: 'ti', d: [0, 0.42, 0], tu: 1 }, { goc: 't2.c3', at: 'sao', d: [0, 0.3, 0], tu: 4 }],
      beats: [
        { goc: 't2.l1', do: [im('com', [A - 0.9, 2.2], 'gasp'), im('ti', [A - 0.4, 2.2], 'gasp'), im('lichnho', [A, 2.2]), ...sau(1900, ...aoMac(), ['fx', [A - 1.28, 0.8, -0.3]], ['fx', [A - 0.5, 0.6, 0]], ['fx', [A + 0.42, 0.5, -0.2]], im('com', [A - 0.7, 2.2], 'cheer'), im('ti', [A - 0.3, 2.2], 'cheer'), im('lichnho', [A, 2.2], 'wave'))] },
        { goc: 't2.l2', focus: chan(A + 1.05, 5.0, { zt: -1.6, pitch: 2, yaw: -3 }), do: [...aoMac(), noi('lichnho', [A + 1.6, 0.2], 'pointAt'), ...sau(2000, noi('lichnho', [A + 0.5, 2.2])), im('com', [A + 1.2, 0.2]), im('ti', [A + 1.2, 0.2]), ...sau(2300, ['size', 'diacau/b3', 1, 900, LAN], ['emit', 'snow', [TAM[0], 2.6, TAM[2] + 0.8], { n: 12, area: [0.7, 0.1, 0.1] }])] },
        { goc: 't2.l3', focus: chan(A - 0.55, 2.9, { yaw: 4 }), do: [...aoMac(), ...bang('diacau', 3), noi('ti', [A - 0.4, 2.2], 'gasp'), ...sau(1500, noi('ti', [A + 0.3, 1.2])), im('lichnho', [A - 0.5, 1.4]), im('com', [A - 0.5, 1.4])] },
        { goc: 't2.l4', focus: khung(A + 0.85, 1.42, -1.6, 6.2, 1, -3), do: [...aoMac(), ...bang('diacau', 3), ...tiaChay(), noi('lichnho', [A + 1.6, 0.2], 'pointAt'), im('com', [A + 1.2, 0.2]), im('ti', [A + 1.2, 0.2])],
          interactive: { type: 'quay', hint: '🌍 Xoay địa cầu cho băng lan rộng', at: { at: 'diacau', d: [0, 1.42, 1.1] }, size: 250, vong: 2, nac: 12, settleMs: 900, focus: khung(TAM[0] - 0.1, 1.62, TAM[2], 5.4, 3, -4), eachNac: [['call', 'da']],
            eachVong: [[['size', 'diacau/b4', 1, 900, LAN], ['emit', 'snow', [TAM[0], 2.7, TAM[2] + 0.9], { n: 22, area: [0.9, 0.1, 0.1] }]], [['size', 'diacau/b4', 1, 100], ['size', 'diacau/b5', 1, 700, LAN], ['emit', 'snow', [TAM[0], 2.7, TAM[2] + 0.9], { n: 26, area: [0.9, 0.1, 0.1] }]]], onDone: [...bang('diacau', 5), ['fx', [TAM[0], 1.9, TAM[2] + 1.1]], im('com', [A - 0.4, 2], 'gasp'), im('ti', [A + 0.3, 2], 'gasp'), im('sao', [A, 2], 'cheer')] } },
        { goc: 't2.l5', focus: chan(A - 0.85, 3.0, { yaw: 3 }), do: [...aoMac(), ...bang('diacau', 5), ...tiaAn(), ['walk', 'com', [A - 1.20, -0.34], [A - 0.9, 2.2], 0.8], noi('com', [A - 0.9, 2.2], 'holdShow'), ...sau(2100, noi('com', [A + 0.3, 1.2])), im('ti', [A - 1.2, 1.2]), im('lichnho', [A - 0.9, 1.2])] },
        { goc: 't2.l6', focus: khung(A + 0.85, 1.42, -1.7, 6.3, 1, 2), do: [...aoMac(), ...bang('diacau', 5), ...tiaChay(), noi('lichnho', [A + 0.2, 2.2], 'cheer'), ...sau(1700, noi('lichnho', [A + 1.6, 0.1], 'pointAt')), im('com', [A + 1.2, 0.3], 'clap'), im('ti', [A + 1.2, 0.3])] },
        { goc: 't2.l7', focus: khung(A + 0.95, 1.22, -1.9, 6.0, 2, 4), do: [...aoMac(), ...tiaAn(), ...bang('diacau', 5), ...sau(700, ['size', 'diacau/b6', 1, 1500, LAN], ['emit', 'snow', [TAM[0], 2.8, TAM[2] + 0.9], { ms: 2200, rate: 30, area: [1.1, 0.1, 0.2] }]), ...sau(2300, ['fx', [TAM[0], 1.8, TAM[2] + 1.2]]), im('com', [A + 1.2, 0.2], 'gasp'), im('ti', [A + 1.2, 0.2], 'gasp'), im('lichnho', [A + 1.5, 0.1])] },
        { goc: 't2.l8', focus: chan(A + 0.7, 4.4, { zt: -1.3, pitch: 2, yaw: -2 }), do: [...aoMac(), ...bang('diacau', 6), ['walk', 'lichnho', [A + 0.56, -0.30], [A + 0.5, 2.2], 0.8], noi('lichnho', [A + 0.5, 2.2], 'holdShow'), ['glow', 'diacau/b6', 0.3, 700, 0, '#9fe0ff'], ...sau(1700, ['glow', 'diacau/b6', 0, 900, 0.3, '#9fe0ff']), im('ti', [A + 0.5, 1.2]), im('com', [A + 0.5, 1.2])] },
        { goc: 't2.l9', focus: chan(A - 0.55, 3.2, { yaw: -3 }), do: [...aoMac(), ...bang('diacau', 6), ['fly', 'sao', [A - 0.84, 1.24, -0.55], [A - 0.5, 2.2], 0.8], noi('sao', [A - 0.5, 2.2]), ...sau(1700, noi('sao', [A + 0.3, 1.2], 'gasp')), im('com', [A - 0.6, 1.6]), im('ti', [A - 0.9, 1.4]), im('lichnho', [A - 0.6, 1.4])] },
      ] },
    // ═════ trang 3 · khe băng xanh ngọc
    { zone: 'b', light: 'khe', title: 'Sự sống đi trốn', travelMs: 5000,
      camera: chan(B + 0.25, 6.6, { za: 0.06, zt: -1.6, pitch: 3 }), close: chan(B - 1.4, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: B - 1.50, z: -0.62, yaw: 22 }, ti: { x: B - 2.26, z: -0.34, yaw: 28 }, lichnho: { x: B - 0.68, z: -0.42, yaw: 8 }, sao: { x: B - 1.08, y: 1.46, z: -0.85, yaw: 14 } },
      setup: [['call', 'khu', ['b', 'd']], ...troi(false), ...yenHet(), ...aoMac(), ...oDat(), ...phunAn(), ...vkAn(), ['hide', 'cong'], ...bongDat(...BB, CO)],
      cham: [{ goc: 't3.c1', at: o(-0.25, 2.5), tu: 1, den: 2 }, { goc: 't3.c2', at: 'ti', d: [0, 0.42, 0], tu: 1, den: 7 }, { goc: 't3.c3', at: 'sao', d: [0, 0.3, 0], tu: 1, den: 5 }],
      beats: [
        { goc: 't3.l1', do: [['emit', 'light', o(-0.25, 2.2, 0.5), { ms: 4200, rate: 12, area: [0.5, 0.2, 0.05] }], im('com', [B + 0.9, 0.4], 'gasp'), im('ti', [B + 0.6, 0.6]), ...sau(1400, ['walk', 'ti', [B - 2.20, -0.30], [B - 0.6, 1.6], 0.8]), im('lichnho', [B + 0.6, 1.0])] },
        { goc: 't3.l2', focus: khung(O[0] - 0.45, 1.85, -2.0, 4.4, 1, -3), do: [noi('lichnho', [B + 0.9, 0.2], 'pointAt'), im('com', [B + 1.0, 0.2]), ['glow', 'cuaso/glassyTia', 0.5, 900, 0, '#fff4b0'], ...[1, 2, 3].flatMap((i) => sau(700 + i * 350, ['size', `cuaso/tao${i}`, 1, 700, 0.35], ['emit', 'sparkle', o(-1.3 + 0.53 * i, 2.25, 0.5), { n: 6, area: [0.15, 0.1, 0.03] }]))] },
        { goc: 't3.l3', focus: chan(B - 1.1, 3.1, { yaw: -3 }), do: [noi('com', [B - 1.1, 2.2], 'cheer'), ...sau(1500, noi('com', [B - 0.68, 1.1])), im('lichnho', [B - 1.3, 1.4]), im('ti', [B - 1.2, 1.4])] },
        { goc: 't3.l4', focus: khung(B + 0.55, 0.42, -0.75, 3.5, 20, -4, 0.10), do: [['walk', 'lichnho', [B - 0.34, -0.66], [B + 0.9, 0.0], 0.9], noi('lichnho', [B + 0.9, 0.0], 'pointAt'), im('com', [B + 0.9, 0.1]), im('ti', [B + 0.6, 0.6]), ['size', 'vung/dan1', 1, 900, 0.5], ...sau(500, ['size', 'vung/dan2', 1, 900, 0.3]), ['emit', 'bubbles', [B + 1.25, 0.1, -0.95], { ms: 3800, rate: 9, area: [0.4, 0.02, 0.2], co: 0.8 }]] },
        { goc: 't3.l5', focus: chan(B - 0.75, 4.1, { yaw: -3, pitch: 9 }), do: [['walk', 'ti', [B - 2.02, -0.16], [B - 1.3, 2.2], 0.8], noi('ti', [B - 1.3, 2.2], 'cheer'), ...sau(1700, noi('ti', [B + 0.6, 0.8], 'pointAt')), im('com', [B - 1.9, 1.0]), im('lichnho', [B - 1.2, 1.6], 'clap')] },
        { goc: 't3.l6', focus: chan(B - 0.85, 3.3, { yaw: -4, pitch: 3 }), do: [['fly', 'sao', [B - 0.98, 1.22, -0.55], [B - 0.7, 2.2], 0.9], noi('sao', [B - 0.7, 2.2]), ...sau(1700, noi('sao', [B + 0.8, -0.1], 'pointAt')), im('com', [B - 1.0, 1.6]), im('ti', [B - 1.0, 1.4]), im('lichnho', [B - 0.8, 1.4])] },
        { goc: 't3.l7', focus: khung(O[0] + 0.15, 1.12, -2.1, 3.3, 2, 3), do: [['show', 'cuaso/mieng'], ['size', 'cuaso/mieng', 1, 900, 0.1], ['glow', 'cuaso/mieng', 0.30, 1100, 0, '#ffa060'], ...sau(900, ['call', 'hoi', 1], ['emit', 'bubbles', [MPH[0], MPH[1], MPH[2]], { ms: 3000, rate: 10, area: [0.06, 0.04, 0.02], co: 0.9 }]), im('com', [B + 1.0, 0.2], 'gasp'), im('ti', [B + 0.8, 0.6], 'gasp'), im('lichnho', [B + 1.0, 0.2])] },
        { goc: 't3.l8', focus: chan(B + 0.6, 4.7, { zt: -1.5, pitch: 1, yaw: -2 }), do: [...phunDat(), noi('lichnho', [B + 1.0, 0.2], 'pointAt'), ...sau(1800, noi('lichnho', [B - 0.2, 2.2])), im('com', [B + 1.0, 0.2]), im('ti', [B + 0.8, 0.6])],
          interactive: { type: 'denpin', hint: '🔦 Rọi đèn tìm ba đám vi khuẩn', toi: 0.6, r: 80, focus: khung(O[0] + 0.35, 0.98, -2.1, 2.7, 1), dich: [[3, -0.28, 0.44], [1, 0.24, 0.50], [2, 1.20, 0.66]].map(([i, x, y]) => ({ at: o(x, y, 0.3), do: [['show', `cuaso/vk${i}`], ['size', `cuaso/vk${i}`, 1, 700, 0.1], ['glow', `cuaso/vk${i}`, 0.25, 900, 1, '#ffd0a0'], ['fx', o(x, y, 0.5)]] })), onDone: [...vkDat(), im('com', [B - 0.8, 2], 'cheer'), im('ti', [B - 1.4, 2], 'cheer'), im('lichnho', [B - 0.4, 2], 'clap')] } },
        { goc: 't3.l9', focus: khung(O[0] - 0.05, 1.10, -2.1, 3.3, 2, -3), do: [...phunDat(), ...vkDat(), noi('lichnho', [B - 0.2, 2.2], 'holdShow'), ...VK.flatMap((v, i) => sau(400 + i * 420, ['size', v, 1.35, 380, 1], ['delay', 400, ['size', v, 1, 420, 1.35]])), im('com', [B + 1.0, 0.3])] },
        { goc: 't3.l10', focus: chan(B - 0.8, 4.0, { yaw: 2, zt: -0.9, pitch: 3 }), do: [...phunDat(), ...vkDat(), ['walk', 'com', [B - 1.42, -0.36], [B - 1.0, 2.2], 0.8], noi('com', [B - 1.0, 2.2], 'cheer'), ...sau(1700, noi('com', [B + 0.6, 1.0], 'clap')), im('ti', [B - 1.0, 1.8], 'cheer'), im('lichnho', [B - 1.0, 1.8], 'cheer'), ['fly', 'sao', [B - 0.98, 1.44, -0.85], [B - 0.4, 2], 0.8]] },
      ] },
    // ═════ trang 4 · đồng băng, núi lửa khói đen
    { zone: 'd', light: 'bang', title: 'Núi lửa sưởi ấm', travelMs: 5000,
      camera: chan(D + 0.25, 6.8, { za: 0.06, zt: -1.7, pitch: 3 }), close: chan(D - 1.4, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: D - 2.02, z: -0.58, yaw: 20 }, ti: { x: D - 1.22, z: -0.34, yaw: 24 }, lichnho: { x: D - 0.50, z: -0.66, yaw: 6 }, sao: { x: D - 1.62, y: 1.44, z: -0.85, yaw: 14 } },
      setup: [['call', 'khu', ['b', 'd']], ...troi(false), ...yenHet(), ...aoMac(), ['call', 'khoi', 1], ...vinhDat(), ...cauD(6), ['size', 'chankhi', 1, 0], ...chanMong(), ...botAn(), ...noAn(), ['hide', 'cong'], ...bongDat(...BD, CO), tuyetRoi(D)],
      cham: [{ goc: 't4.c1', at: [MIENG[0] - 0.4, 3.9, MIENG[2] + 2.5], tu: 1, den: 3 }, { goc: 't4.c2', at: [D + 0.6, 0.0, -3.6], tu: 8, den: 9 }, { goc: 't4.c3', at: 'sao', d: [0, 0.3, 0], tu: 8 }],
      beats: [
        { goc: 't4.l1', do: [im('com', [D + 0.4, 0.4], 'gasp'), ...sau(1700, im('com', [D + 0.2, 0.8], 'pointAt')), im('ti', [D + 0.6, 0.4], 'gasp'), im('lichnho', [D + 0.6, 0.6]), ...sau(900, ['walk', 'ti', [D - 1.26, -0.20], [D + 0.2, 1.0], 0.8])] },
        { goc: 't4.l2', focus: chan(D - 0.1, 5.2, { zt: -1.5, pitch: 0, yaw: -4 }), do: [['call', 'khi', 'quanh', 3], noi('lichnho', [D + 0.4, 1.0], 'pointAt'), ...sau(2100, noi('lichnho', [D - 0.4, 2.2])), im('com', [D + 0.6, 0.4]), im('ti', [D + 0.6, 0.6])] },
        { goc: 't4.l3', focus: chan(D - 1.15, 3.0, { yaw: 3 }), do: [['call', 'khi', 'quanh', 3], noi('ti', [D - 1.1, 2.2], 'wave'), ...sau(1500, noi('ti', [D - 0.4, 1.2])), im('lichnho', [D - 1.0, 1.4]), im('com', [D - 1.0, 1.4])] },
        { goc: 't4.l4', focus: chan(D + 0.45, 4.7, { zt: -1.5, pitch: 8, yaw: -2 }), do: [['call', 'khi', 'quanh', 4], noi('lichnho', [D - 0.4, 2.2], 'holdShow'), ...sau(2600, noi('lichnho', [D + 0.9, -0.2], 'pointAt')), ...sau(3000, ...TAMB.slice(5, 10).flatMap((p, i) => [['delay', i * 140, ['glow', p, 0.35, 260, 0, '#9fe0ff']], ['delay', i * 140 + 420, ['glow', p, 0, 600, 0.35, '#9fe0ff']]])), im('com', [D + 0.6, 0.2]), im('ti', [D + 0.6, 0.2])] },
        { goc: 't4.l5', focus: chan(D + 0.55, 4.5, { zt: -1.3, pitch: 4, yaw: -3 }), do: [['call', 'khi', 'quanh', 6], ['size', LK[0], 1, 1600, 0.94], ['fade', LK[0], 0.28, 1600, 0.16], noi('lichnho', [D - 0.1, 2.2], 'holdShow'), ...sau(2800, noi('lichnho', [D + 0.5, 0.6], 'pointAt')), im('com', [D + 0.6, 0.2])] },
        { goc: 't4.l6', focus: chan(D - 1.05, 3.5, { yaw: -2 }), do: [['call', 'khi', 'quanh', 6], ['size', LK[0], 1, 0], ['fade', LK[0], 0.28, 0, 0.28], ['walk', 'com', [D - 1.94, -0.32], [D - 1.4, 2.2], 0.8], noi('com', [D - 1.4, 2.2], 'cheer'), ...sau(1600, noi('com', [D - 0.3, 1.1])), im('ti', [D - 1.9, 1.2]), im('lichnho', [D - 1.4, 1.2], 'clap')] },
        { goc: 't4.l7', focus: chan(D + 0.4, 5.2, { zt: -1.6, pitch: 6 }), do: [...vinhDat(), ...cauD(6), im('com', [D + 0.6, 0.2]), im('ti', [D + 0.6, 0.2]), im('lichnho', [D + 0.6, 0.0], 'pointAt')],
          interactive: { type: 'slider', hint: '🧣 Kéo cho chăn khí dày lên', from: '💨', to: '🧣', goal: 0.95, settleMs: 2300, xem: '🌊 Băng tan rồi kìa!', focus: chan(D + 0.35, 5.7, { zt: -1.9, pitch: 9 }),
            drive: [['size', LK[1], 1, 0.66], ['fade', LK[1], 0.26, 0.02], ['size', LK[2], 1, 0.62], ['fade', LK[2], 0.20, 0.02]],
            steps: [{ at: 0.12, do: [['call', 'khi', 'quanh', 7]] }, { at: 0.28, do: [['call', 'khi', 'quanh', 8], ['size', 'cau2/b6', LAN, 800, 1], ...tamTan(0)] }, { at: 0.5, do: [['light', 'am', 2200], ['size', 'cau2/b5', LAN, 800, 1], ...tamTan(1), ['emit', 'drops', [D, 0.2, -3.6], { n: 24, area: [2, 0.1, 0.8], co: 1.6 }]] }, { at: 0.72, do: [['size', 'cau2/b4', LAN, 800, 1], ...tamTan(2)] }, { at: 0.94, do: [['size', 'cau2/b3', LAN, 800, 1], ['delay', 300, ['size', 'cau2/b2', LAN, 900, 1]], ...tamTan(3), im('com', [D - 0.6, 2], 'cheer'), im('ti', [D, 2], 'cheer'), im('sao', [D - 0.6, 2], 'cheer')] }],
            onDone: [...chanDay(), ...bang('cau2', 1), ...vinhTan(), ['call', 'khi', 'quanh', 8], ['fx', [D + 0.4, 0.5, -3.2]], im('com', [D - 0.6, 2], 'cheer'), im('ti', [D, 2], 'cheer')] } },
        { goc: 't4.l8', focus: chan(D - 0.35, 5.8, { zt: -1.9, pitch: 10, yaw: 5 }), do: [['light', 'am', 0], ['stop', 'snow'], ...chanDay(), ...bang('cau2', 1), ...vinhTan(), ['call', 'khi', 'quanh', 8], noi('lichnho', [D - 0.9, 2.2], 'holdShow'), ...sau(2200, noi('lichnho', [D - 2.6, -0.5], 'pointAt')), im('com', [D - 0.6, 0.2]), im('ti', [D + 0.2, 0.3]), ['show', 'botda'], ...BOT.flatMap((k, i) => [['hide', k], ...sau(500 + i * 620, ['show', k], ['size', k, [1, 1, 1], 900, [i < 2 ? 0.7 : 0.04, 1, i < 2 ? 0.04 : 0.6]])])] },
        { goc: 't4.l9', focus: chan(D - 0.35, 5.0, { zt: -1.7, pitch: 9, yaw: -3 }), do: [['light', 'am', 0], ['stop', 'snow'], ...chanDay(), ...bang('cau2', 1), ...vinhTan(), ...botDat(), ['call', 'khi', 'quanh', 8], ['show', 'taono'], ...NO.flatMap((k, i) => [['hide', k], ...sau(400 + i * 380, ['show', k], ['size', k, 1, 900, 0.05])]), ['fly', 'sao', [D - 1.30, 1.34, -0.75], [D - 0.6, 2.2], 0.9], noi('sao', [D - 0.6, 2.2], 'cheer'), ...sau(2200, noi('sao', [D + 0.6, -0.6], 'pointAt')), im('com', [D - 0.4, 0.6], 'clap'), im('ti', [D + 0.4, 0.2]), im('lichnho', [D - 1.0, 1.8])] },
        { goc: 't4.l10', focus: chan(D + 0.15, 4.9, { zt: -1.5, pitch: 7, yaw: 2 }), do: [['light', 'am', 0], ['stop', 'snow'], ...chanDay(), ['call', 'khi', 'quanh', 8], ...botDat(), ...noDat(), ...bang('cau2', 1), ...vinhTan(), ...sau(500, ...noAn(), ['hide', 'botda'], ...bang('cau2', 6, 900), ...tamDong(1000)), ...sau(3400, ...[0, 1, 2, 3].flatMap((g) => tamTan(g, 1200)), ...[6, 5, 4, 3, 2].map((i) => ['size', `cau2/b${i}`, LAN, 1200, 1])), ...sau(5000, ['size', 'cau2/b1', LAN, 900, 1]), noi('lichnho', [D - 0.3, 2.2], 'holdShow'), ...sau(3300, noi('lichnho', [D - 0.3, 2.2], 'cheer')), im('com', [D + 0.5, 0.4], 'gasp'), ...sau(3600, im('com', [D - 0.9, 2.2], 'cheer'), im('ti', [D - 0.4, 2.2], 'cheer')), im('ti', [D + 0.5, 0.4], 'gasp')] },
      ] },
    // ═════ trang 5 · biển sâu, lá Charnia
    { zone: 'c', light: 'biensau', title: 'Những sinh vật lớn đầu tiên', travelMs: 5600,
      camera: chan(C + 0.15, 6.5, { za: 0.06, zt: -1.6, pitch: 3 }), close: chan(C - 1.0, 3.6),
      leave: [...bongThu(CO), ...sau(600, ...aoCat())],
      startActors: { com: { x: C - 0.40, z: -0.50, yaw: 22 }, ti: { x: C - 1.86, z: -0.44, yaw: 24 }, lichnho: { x: C - 1.10, z: -0.34, yaw: 26 }, sao: { x: C - 0.20, y: 1.42, z: -0.82, yaw: 4 } },
      setup: [['call', 'khu', ['b', 'd', 'c']], ...troi(true), ...yenHet(), ...aoCat(), ['hide', 'cong'], ['show', 'mtg'], ['size', 'mtg', 1, 0], ['put', 'mtg', [C - 3.95, 0, -2.1], [0, 20, 0], 0, 0], ...bongDat(...BC, CO), ...dkDat(), ['hide', 'phienda'], ...botNuoc([[C - 4.6, 0.7, -2.9], 6, 2.4, [0.5, 0.2, 0.3]], [[C + 4.0, 1.0, -2.8], 5, 2.4, [0.8, 0.3, 0.3]], [[C + 1.0, 1.8, -4.6], 6, 2.8, [3.4, 1.0, 0.8]])],
      cham: [{ goc: 't5.c3', at: 'sao', d: [0, 0.3, 0], tu: 1 }],
      beats: [
        { goc: 't5.l1', do: [['put', 'mtg', [C - 3.0, 4.2, -3.2], [0, 20, -9], 0, 0], ['put', 'mtg', [C - 3.95, 0, -2.1], [0, 20, 0], 2500, 0], ...[300, 800, 1300, 1900].map((t, i) => ['delay', t, ['emit', 'bubbles', [C - 3.2 - i * 0.2, 3.7 - i * 0.9, -2.6], { n: 14, area: [0.9, 0.2, 0.4], co: 2.8 }]]), ['delay', 2600, ['emit', 'sand', [C - 3.95, 0.05, -1.3], { n: 22, area: [1.0, 0.03, 0.2], co: 1.6 }]], im('com', [C + 1.2, 0.4]), im('ti', [C + 1.0, 0.6], 'gasp'), im('lichnho', [C - 0.6, 2]), im('sao', [C + 1.2, 0.6])] },
        { goc: 't5.l2', focus: chan(C + 0.45, 4.7, { zt: -1.4, pitch: 0, yaw: -3 }), do: [['put', 'mtg', [C - 3.95, 0, -2.1], [0, 20, 0], 0, 0], noi('com', [C - 0.3, 2.2], 'gasp'), ...sau(1800, noi('com', [C + 1.0, 0.5], 'pointAt')), im('ti', [C + 1.2, 0.3]), im('lichnho', [C + 0.2, 1.4])] },
        { goc: 't5.l3', focus: chan(C + 0.95, 4.4, { yaw: 4, pitch: 2 }), do: [['walk', 'lichnho', [C + 0.06, -0.20], [C + 0.9, 1.2], 0.9], noi('lichnho', [C + 0.9, 1.2], 'pointAt'), ...sau(2200, noi('lichnho', [C + 0.2, 2.2])), ...[1, 3, 2].flatMap((i, j) => sau(900 + j * 500, ['glow', `lac${i}/la`, 0.35, 500, 0, '#ffd0c0'], ['delay', 900, ['glow', `lac${i}/la`, 0, 800, 0.35, '#ffd0c0']])), im('com', [C + 1.0, 0.5])] },
      ] },
    // ═════ trang 5 (tiếp) · thềm cát nông
    { zone: 'c', light: 'bien', title: 'Những sinh vật lớn đầu tiên', travelMs: 3600,
      camera: chan(E + 0.15, 6.3, { za: 0.06, zt: -1.5, pitch: 7 }), close: chan(E - 1.2, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: E - 2.10, z: -0.52, yaw: 18 }, ti: { x: E - 0.62, z: -0.40, yaw: 22 }, lichnho: { x: E - 1.36, z: -0.30, yaw: 20 }, sao: { x: E - 1.30, y: 1.42, z: -0.85, yaw: 10 } },
      setup: [['call', 'khu', ['b', 'd', 'c']], ...troi(true), ...yenHet(), ...aoCat(), ['hide', 'cong'], ...bongDat(...BE, CO), ...dkDat(), ['show', 'thamvk'], ['show', 'kimber'], ['call', 'bo', 0], ...[1, 2, 3, 4].flatMap((i) => [['size', `thamvk/v${i}`, 1, 0], ['hide', `thamvk/v${i}`]]), ['show', 'vococ'], ['size', 'vococ', 1, 0], ['size', 'phienda', 1, 0], ['hide', 'phienda'], ['show', 'mtg'], ['put', 'mtg', [C - 3.95, 0, -2.1], [0, 20, 0], 0, 0], ...catVo(), ['hide', 'bando'], ['hide', 'tem'], ...botNuoc([[E - 3.0, 0.8, -3.6], 6, 2.2, [0.6, 0.2, 0.3]], [[E + 4.6, 1.0, -3.2], 5, 2.4, [0.8, 0.3, 0.3]], [[E + 1.0, 1.9, -4.8], 6, 2.6, [3.4, 1.0, 0.8]])],
      cham: [{ goc: 't5.c1', at: 'dk1', d: [0, 0.15, 0.2], tu: 1, den: 3 }, { goc: 't5.c2', at: 'ti', d: [0, 0.42, 0], tu: 2 }],
      beats: [
        { goc: 't5.l4', do: [noi('lichnho', [E - 0.9, 2.2], 'holdShow'), ...sau(2300, noi('lichnho', [E + 0.8, 0.6], 'pointAt')), im('com', [E + 0.8, 0.2]), im('ti', [E + 1.0, 0.2], 'gasp'), ['glow', 'dk1/than', 0.25, 900, 0, '#ffd0a0'], ...sau(2600, ['glow', 'dk1/than', 0, 900, 0.25, '#ffd0a0'])] },
        { goc: 't5.l5', focus: khung(E + 1.0, 0.62, -1.0, 4.0, 15, -4, 0.10), do: [['walk', 'ti', [E - 0.26, -0.40], [E + 0.4, 1.8], 0.9], noi('ti', [E + 0.4, 1.8], 'cheer'), ...sau(1900, noi('ti', [E + 1.3, 0.2], 'pointAt')), im('com', [E + 0.6, 0.6]), im('lichnho', [E + 0.2, 1.0])] },
        { goc: 't5.l6', focus: chan(E - 0.55, 3.9, { yaw: -4, pitch: 6, zt: -0.8 }), do: [noi('lichnho', [E - 0.9, 2.2], 'holdShow'), ...sau(2400, noi('lichnho', [E - 0.2, 1.6])), im('ti', [E - 1.2, 1.2]), im('com', [E - 1.0, 1.2])] },
        { goc: 't5.l7', focus: chan(E - 0.15, 4.3, { yaw: -4, pitch: 9, zt: -0.9 }), do: [['fly', 'sao', [E - 0.90, 1.20, -0.60], [E - 0.4, 2.2], 0.9], noi('sao', [E - 0.4, 2.2]), ...sau(1500, noi('sao', [E + 0.8, 0.0], 'pointAt')), im('com', [E + 0.5, 0.2]), im('ti', [E + 0.8, 0.2]), im('lichnho', [E + 0.3, 0.9]), ['call', 'bo', 0.16]] },
        { goc: 't5.l8', focus: khung(E + 0.98, 0.20, -0.85, 1.75, 24, 5, 0.06), do: [['call', 'bo', 0.38], noi('lichnho', [E + 0.3, 0.9], 'pointAt'), ...[4, 3, 2, 1].flatMap((i, j) => sau(700 + j * 900, ['show', `thamvk/v${i}`], ['size', `thamvk/v${i}`, 1, 700, [0.1, 1, 0.3]], ['emit', 'sand', [E + 1.45 - j * 0.1, 0.06, -0.86], { n: 4, area: [0.06, 0.01, 0.08], co: 0.6 }]))] },
        { goc: 't5.l9', focus: khung(VC[0] + 0.70, 0.66, -1.1, 4.0, 4, 6), do: [...[1, 2, 3, 4].map((i) => ['show', `thamvk/v${i}`]), ['call', 'bo', 0.38], ['size', 'vococ', 1, 900, 0.5], ['fx', [VC[0], 1.3, VC[2] + 0.3]], ['walk', 'com', [E - 2.32, -0.46], [E - 3.2, 0.2], 0.9], im('ti', [E - 2.2, 0.6]), im('lichnho', [E - 2.4, 0.9]), ['fly', 'sao', [E - 2.86, 1.42, -0.95], [E - 2.8, 2.2], 1.0]] },
        { goc: 't5.l10', focus: khung(VC[0] + 0.66, 0.70, -1.0, 3.2, 4, 5), do: [['size', 'vococ', 1, 0], noi('com', [E - 2.3, 2.2], 'gasp'), ...sau(1500, noi('com', [E - 3.3, 0.4], 'pointAt')), ['glow', 'vococ/lo', 0.8, 500, 0, '#ff8060'], ...sau(1800, ['glow', 'vococ/lo', 0.3, 900, 0.8, '#ff8060'])] },
        { goc: 't5.l11', focus: chan(E - 1.95, 4.2, { yaw: 4, pitch: 4, zt: -0.9 }), do: [['glow', 'vococ/lo', 0, 0], ['walk', 'lichnho', [E - 1.50, -0.26], [E - 1.6, 2.2], 0.8], noi('lichnho', [E - 1.6, 2.2], 'holdShow'), ...sau(2100, noi('lichnho', [E - 2.5, 0.9])), im('com', [E - 1.6, 1.0], 'gasp'), im('ti', [E - 1.6, 1.4], 'gasp'), im('sao', [E - 2.4, 2.2])] },
        { goc: 't5.l12', focus: khung(PD[0] - 1.25, 0.84, -0.8, 4.7, 4, -4), do: [['hide', 'thamvk'], ['hide', 'kimber'], ['show', 'phienda'], ['size', 'phienda', 1, 800, 0.05], ['emit', 'sparkle', [PD[0], 0.7, PD[2] + 0.3], { n: 16, area: [0.6, 0.5, 0.05] }], ...sau(900, ['glow', 'phienda/dau', 0.3, 700, 0, '#ffd0a0'], ['delay', 1500, ['glow', 'phienda/dau', 0, 900, 0.3, '#ffd0a0']]), noi('lichnho', [E - 1.1, 2.2], 'holdShow'), ...sau(3000, noi('lichnho', [E + 0.2, 1.2], 'pointAt')), ['fly', 'sao', [E - 1.20, 1.44, -0.85], [E - 0.4, 2.0], 1.0], im('ti', [E + 0.5, 0.9]), im('com', [E - 0.6, 1.0])] },
        { goc: 't5.l13', focus: chan(E - 0.95, 4.3, { yaw: 2, pitch: 5 }), do: [['size', 'phienda', 1, 0], ['hide', 'thamvk'], ['hide', 'kimber'], noi('lichnho', [E - 1.2, 2.2], 'wave'), ...sau(2000, noi('lichnho', [E - 1.0, 2.2], 'cheer')), im('com', [E - 1.8, 2.2], 'cheer'), im('ti', [E - 0.7, 2.2], 'cheer'), ['fly', 'sao', [E - 1.04, 1.40, -0.85], [E - 0.6, 2.2], 0.9]] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: chan(E - 0.85, 4.6, { pitch: 4 }), do: [['hide', 'thamvk'], ['hide', 'kimber'], im('com', [E - 1.7, 2.2], 'clap'), im('ti', [E - 0.6, 2.2]), im('lichnho', [E - 1.2, 2.2]), im('sao', [E - 0.8, 2.2])], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: chan(E - 0.45, 4.9, { pitch: 3, zt: -0.3 }), do: [['hide', 'phienda'], ['hide', 'thamvk'], ['hide', 'kimber'], ...banDo(9, [E + 1.20, 0.36, 0.36], { k: 0.95, yaw: -6 }), ...sau(900, im('com', [E - 1.0, 1.9], 'cheer')), im('ti', [E - 0.1, 2.0], 'clap'), im('lichnho', [E - 0.8, 2.2], 'cheer'), ['fly', 'sao', [E - 1.10, 1.42, -0.75], [E - 0.2, 2.2], 1.0]] },
      ] },
  ],
};
