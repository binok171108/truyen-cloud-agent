// Chương 7 · Những người thợ làm ra ôxy.  a: vịnh nước nông cắt ngang, nửa trên trời nửa dưới nước, đá phủ thảm xanh, máy đậu trên bệ đá (x -12) · b: đồng băng trắng, địa cầu lớn của Lịch Nhỏ, núi lửa xa (x 0) · c: bờ biển Úc ngày nay, đá nấm trong nước trong (x 12)
// Bé làm: gạt mây cho nắng rọi xuống, chuỗi hạt xanh sáng từng hạt · chạm thảm xanh cho bọt ôxy bay lên vỡ trên mặt nước · kéo cho núi lửa phun khí, địa cầu trắng tan dần thành xanh · xếp từng lớp mỏng thành đá nấm.
import { doChung, bongDat, bongThu, congMo, congDong, kimQuay, ghiVo, catVo, banDo, khungChan } from '../shared/traidat.js?v=3';
const A = -12, B = 0, C = 12, SURF = 1.42;
const khung = (x, y, z, dist, pitch = 5, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 41, up: up ?? 0.06 });
const chan = (x, d, o = {}) => khungChan(x, d, { za: -0.18, zt: -0.6, ...o });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const CO = [1.72, 1.30, 1.12], BA1 = [A - 0.2, -0.42], BA2 = [A - 1.0, -0.42], BA3 = [A + 2.35, -0.42], BB = [B - 1.5, -0.45];
const MAYA = [A - 3.35, 1.69, -3.15], MAYB = [B - 3.95, 0.02, -2.7], MAYC = [C - 3.65, 0.33, -2.5];
// ── khu a: màn tròn, chuỗi hạt, mây, nắng, hòn đá phủ thảm
const S = [A + 1.95, 1.24, -1.22], HAT = [1, 2].flatMap((c) => [1, 2, 3, 4, 5, 6, 7, 8].map((i) => `ch${c}/h${i}`)), THU = [0, 8, 1, 9, 2, 10, 3, 11, 4, 12, 5, 13, 6, 14, 7, 15].map((i) => HAT[i]);   // thứ tự sáng
const XH = '#8cff9c', sangHat = (h, ms = 260) => [['glow', h, 0.42, ms, 0, XH], ['size', h, 1.08, ms, 0.9]], hatDat = (sang) => HAT.flatMap((h) => [['glow', h, sang ? 0.42 : 0, 0, 0, XH], ['size', h, sang ? 1.08 : 0.9, 0]]);
const MANH = ['ch1', 'ch2', 'chp'], manDat = (ch = 1) => [['show', 'man'], ['size', 'man', 1, 0], ...MANH.flatMap((k) => ch ? [['show', k], ['size', k, 1, 0]] : [['hide', k]])], manAn = () => ['man', ...MANH].flatMap((k) => [['size', k, 1, 0], ['hide', k]]);
const manGap = () => [...MANH.map((k) => ['hide', k]), ['hide', 'nang'], ['size', 'man', 0.03, 260, 1], ['delay', 280, ['hide', 'man']]];
const MAY = [[-0.80, 2.95, -2.7, -1.9], [0.06, 3.14, -2.9, 2.5], [0.86, 2.93, -2.6, 1.7]], mayDat = (mo) => MAY.flatMap(([, , , dx], i) => [['show', `may${i + 1}`], ['move', `may${i + 1}/may`, mo ? [dx, 0.22, -0.3] : [0, 0, 0], 0]]);
const TH = [[A - 1.75, -2.3, 'dt1', 20], [A - 0.62, -2.75, 'dt2', -15], [A + 0.42, -2.25, 'dt1', 160], [A + 2.15, -2.3, 'dt1', -10], [A + 3.35, -2.55, 'dt2', 40]];
const phong = (i) => [['size', `th${i}/tham`, [1.06, 1.16, 1.06], 170, 1], ['delay', 190, ['size', `th${i}/tham`, 1, 320, [1.06, 1.16, 1.06]]]];
const lapLanh = () => [4, 5].map((i) => ['emit', 'sparkle', { at: `th${i}`, d: [0, 0.62, 0.2] }, { ms: 2600, rate: 9, area: [0.42, 0.12, 0.1], co: 0.9 }]);
const nuocA = () => [['call', 'song', 1], ['fade', 'be/glassyBe', 0.34, 0, 0.34], ['stop', 'bubbles'], ['emit', 'bubbles', [A + 0.6, 0.5, -3.6], { loop: true, rate: 4, area: [5, 0.3, 0.8], co: 1.5 }]];
// ── khu b: địa cầu, băng, khí, hộp bùn
const DC = [B + 2.15, 0, -1.45], HB = [B + 0.74, 0, -0.5], BANG = 'diacau/bang', TAN = 0.868, VK = [[-0.30, 0.60], [-0.10, 0.66], [0.10, 0.58], [0.31, 0.64], [0.0, 0.54]], VKD = [[-0.27, 0.205], [-0.045, 0.155], [0.085, 0.15], [0.29, 0.215], [-0.13, 0.30]], VUNG = [[B + 2.75, -0.55, 0.62, 8], [B + 0.55, -1.75, 0.72, -14], [B - 3.3, -0.95, 0.55, 20], [B + 3.9, -1.55, 0.7, 30]];
const bangDat = (k) => k > TAN ? [['show', BANG], ['size', BANG, k, 0]] : [['size', BANG, TAN, 0], ['hide', BANG]];
const vungDat = (on) => VUNG.flatMap(([, , k], i) => on ? [['show', `vung${i + 1}`], ['size', `vung${i + 1}`, k, 0], ['show', `tg${i + 1}`], ['size', `tg${i + 1}`, 0.8, 0]] : [['hide', `vung${i + 1}`], ['hide', `tg${i + 1}`]]);
const chanDat = (on, mo = 0.3) => on ? [['show', 'chan'], ['fade', 'chan/glassyChan', mo, 0, mo], ['size', 'chan/cum', 1, 0]] : [['hide', 'chan']];
const hopAn = () => [['size', 'hopbun', 1, 0], ['hide', 'hopbun'], ...VK.map((_, i) => ['hide', `vk${i + 1}`])], vkO = (L, ms = 0, dt = 0) => L.map(([x, y], i) => ['delay', i * dt, ['put', `vk${i + 1}`, [HB[0] + x, y, HB[2] + 0.19], [0, 0, 0], ms, 0]]);
const tuyetRoi = (r) => [['stop', 'snow'], ['emit', 'snow', [B + 0.2, 3.6, -2.6], { loop: true, rate: r, area: [5.2, 0.4, 1.6], co: 1.7 }]];
// ── khu c: đá nấm xếp lớp
const GO = [C + 1.42, 0.0, -1.22], LOP = [1, 2, 3, 4, 5].map((k) => [GO[0], 0.150 + 0.100 * (k - 1), GO[2]]), LD = [[C + 0.25, 0.05, -0.75], [C + 0.72, 0.05, -0.12], [C + 2.12, 0.05, -0.12], [C + 2.60, 0.05, -0.72], [C + 3.0, 0.05, -1.35]];
const lopXong = () => [...[1, 2, 3, 4, 5].flatMap((k) => [['show', `lop${k}`], ['put', `lop${k}`, LOP[k - 1], [0, k * 40, 0], 0, 0], ['size', `lop${k}`, 1, 0]]), ['show', 'mu'], ['put', 'mu', [GO[0], 0.690, GO[2]], [0, 0, 0], 0, 0], ['size', 'mu', 1, 0]], lopAn = () => [...[1, 2, 3, 4, 5].map((k) => ['hide', `lop${k}`]), ['hide', 'mu']];
const bayToi = (k, tu, den, yaw, t0 = 200, ms = 2100) => [['put', k, tu, [0, yaw, -8], 0, 0], ['delay', t0, ['show', k]], ['delay', t0 + 20, ['put', k, den, [0, yaw, 0], ms, 0]], ['delay', t0 + ms, ['emit', 'dust', [den[0], den[1] + 0.05, den[2] + 1.1], { n: 16, area: [0.9, 0.03, 0.2], co: 2 }]], ['delay', t0 + ms, ['turn', `${k}/kim`, [0, 0, 1120], 2200, [0, 0, 0]]], ['delay', t0 + ms, ['glow', `${k}/vanh`, 0.6, 500, 0]]];

const gocQ = (n) => n?.__rest?.p, MIENG = [B + 0.95, 4.5, -15.0];
const calls = {
  // mọi thứ sống động chạy trong một vòng: lưới nắng, thảm phập phồng, chuỗi hạt uốn, bọt ôxy, địa cầu quay, khói núi lửa, khí bay tới địa cầu. khu = 1 a, 2 b, 3 c
  song(ctx, khu = 1) {
    const { world, run } = ctx, W = world.props, N = (k, n) => world.P.node(`${k}/${n}`), st = world.__c7 ||= { m: [0, 0, 0], u: {}, khi: 0, kt: {}, khoi: 0 }; st.khu = khu; if (st.chay) return; st.chay = true;
    const co = (e, x, y, z) => { const s = e?.__rest?.s; if (s) e.setLocalScale(s.x * x, s.y * y, s.z * z); };
    const luoi = (e, x, y, z, s, i, t) => { if (!e?.enabled) return; e.setPosition(x + s * 0.16 * Math.sin(t * 0.55 + i), y, z + s * 0.13 * Math.cos(t * 0.47)); const k = 1.30 + 0.05 * Math.sin(t * 0.8 + i * 1.9); e.setLocalScale(k, 1, k * (1 + 0.05 * Math.sin(t * 1.1 + i))); };
    pc.Application.getApplication().on('update', () => {
      const t = performance.now() / 1000;
      if (st.khu === 1) {
        luoi(W.la1, A, 0.030, -1.9, 1, 1, t); luoi(W.la2, A, 0.040, -1.9, -1, 2, t);
        for (const [c, ph] of [['ch1', 0], ['ch2', 2]]) if (W[c].enabled) for (let i = 1; i <= 8; i++) { const n = N(c, `h${i}`), p = gocQ(n); if (p) n.setLocalPosition(p.x + 0.010 * Math.sin(t * 0.9 + i * 0.5 + ph), p.y + 0.030 * Math.sin(t * 1.5 + i * 0.75 + ph), p.z); }
        for (let i = 0; i < 12; i++) {   // bọt ôxy: lớn dần khi lên, chạm mặt nước thì vỡ thành vành sóng
          const e = W[`o${i + 1}`], m = i % 3, [hx, hz] = TH[m]; if (!st.m[m]) { e.enabled = false; st.u[i] = undefined; continue; } const r = 0.20 + 0.035 * (i % 4), u = (t * r + i * 0.29) % 1, cu = st.u[i]; st.u[i] = u; if (cu === undefined || (!e.enabled && u > 0.25)) { if (u > 0.25) continue; }
          const x = hx + [-0.20, 0.10, 0.28, -0.02][i >> 2] + 0.05 * Math.sin(t * 2.1 + i), y = 0.66 + (SURF - 0.70) * u, z = hz + 0.16 + 0.06 * (i % 2); if (cu !== undefined && u < cu && e.enabled) { run(['emit', 'ring', [x, SURF + 0.02, z], { n: 2, co: 1.5 }]); run(['emit', 'splash', [x, SURF, z], { n: 5, area: [0.04, 0.01, 0.02], co: 0.55 }]); }
          e.enabled = true; e.setPosition(x, y, z); const s = (0.55 + 0.75 * u) * Math.min(1, u * 9); e.setLocalScale(Math.max(0.02, s * (1 + 0.05 * Math.sin(t * 6 + i))), Math.max(0.02, s), Math.max(0.02, s));
        }
      } else if (st.khu === 2) {
        for (const n of ['qua', 'bang']) N('diacau', n)?.setLocalEulerAngles(0, t * 9, -23); if (W.chan.enabled) W.chan.setLocalEulerAngles(0, -t * 7, 0);
        for (let i = 0; i < 5; i++) { const e = W[`kh${i + 1}`], k = st.khoi; e.enabled = k > 0; if (!k) continue; const u = (t * 0.10 + i / 5) % 1, s = (0.8 + 2.9 * u) * k * (u < 0.1 ? u / 0.1 : u > 0.78 ? (1 - u) / 0.22 : 1); e.setPosition(MIENG[0] + 0.3 * Math.sin(i * 2.3) - 1.6 * u * u, MIENG[1] + 4.4 * u * (0.6 + 0.4 * k), MIENG[2] - 0.5); e.setLocalScale(Math.max(0.02, s), Math.max(0.02, s * 0.9), Math.max(0.02, s)); }
        for (let i = 0; i < 8; i++) { const e = W[`kt${i + 1}`], g = st.kt[i]; if (i >= st.khi) { e.enabled = false; st.kt[i] = undefined; continue; } if (g === undefined) st.kt[i] = st.ngay ? t - 9 : t; const q = Math.min(1, (t - st.kt[i]) / 2.4), k = q * q * (3 - 2 * q), a = i * 0.785 + t * 0.22, o = [DC[0] + 0.98 * Math.cos(a), 1.12 + 0.44 * Math.sin(i * 2.1), DC[2] + 0.92 * Math.sin(a)]; e.enabled = true; e.setPosition(MIENG[0] + (o[0] - MIENG[0]) * k, MIENG[1] + (o[1] - MIENG[1]) * k + 1.5 * Math.sin(Math.PI * k), MIENG[2] + (o[2] - MIENG[2]) * k); const s = (1.5 + (0.50 - 1.5) * k) * Math.min(1, q * 6 + 0.05); e.setLocalScale(s, s, s); e.setLocalEulerAngles(0, i * 50, 5 * Math.sin(t + i)); }
        for (let i = 0; i < 5; i++) { const e = W[`vk${i + 1}`]; if (e.enabled) { N(`vk${i + 1}`, 'duoi')?.setLocalEulerAngles(0, 0, 24 * Math.sin(t * 8 + i * 2)); e.setLocalEulerAngles(0, 0, 9 * Math.sin(t * (st.so ? 9 : 2) + i * 1.7)); } }
      } else { luoi(W.lc1, C + 2.0, -0.055, -3.9, 1, 1, t); luoi(W.lc2, C + 2.0, -0.048, -3.9, -1, 2, t); const n = W.nuoc; if (n?.enabled) n.setPosition(C, -0.10 + 0.010 * Math.sin(t * 0.8), 0); const m = W.mu; if (m?.enabled) co(N('mu', 'mu'), 1 + 0.02 * Math.sin(t * 2), 1 + 0.06 * Math.sin(t * 2), 1); }
    });
  },
  oxi(ctx, a, b, c) { const st = ctx.world.__c7; st.m = [a, b, c]; },
  tha(ctx, m) { const st = ctx.world.__c7; st.m[m] = 1; },
  khi(ctx, n, khoi = 1) { const st = ctx.world.__c7; st.ngay = ctx.now; if (ctx.now) st.kt = {}; st.khi = n; st.khoi = khoi; },
  so(ctx, on) { ctx.world.__c7.so = on; },
};

export const CHAPTER_SCRIPT = {
  n: 7, id: 'traidat-ch07', v: 1, icon: '🫧',
  cast: [], calls, dress: [],
  moods: {
    vinh: { tint: [1.0, 0.99, 0.965], sun: '#fff0cc', k: 1.13, dir: [-5.6, 6.8, 8.2], ambient: [0.13, 0.17, 0.22], clear: [0.5, 0.78, 0.92], exposure: 0.97, fog: '#c4e6f0', fs: 24, fe: 84, glow: 0.1, sky: ['#3c94e0', '#5cb0ec', '#8cccf2', '#d0ecf2', '#fff0d0'], cloud: ['#ffffff', '#cfdcf0', 0.8], stars: 0, orb: 0 },
    vinhmay: { tint: [0.90, 0.95, 1.0], sun: '#eef2fa', k: 1.02, dir: [-5.6, 6.8, 8.2], ambient: [0.15, 0.19, 0.25], clear: [0.5, 0.7, 0.86], exposure: 0.95, fog: '#b8d8ea', fs: 24, fe: 84, glow: 0.1, sky: ['#4a8ccc', '#6ca6d8', '#96c2e2', '#c4dcea', '#e6ecee'], cloud: ['#eef2f8', '#a8bcd8', 1], stars: 0, orb: 0 },
    dong: { tint: [1.0, 0.985, 0.985], sun: '#ffe8cc', k: 1.06, dir: [5.5, 5.6, 8.4], ambient: [0.14, 0.17, 0.25], clear: [0.58, 0.76, 0.94], exposure: 0.86, fog: '#e0e6f6', fs: 24, fe: 80, glow: 0.3, sky: ['#2c78d8', '#4c92e6', '#80b4f0', '#d4c4ee', '#ffc8b4'], cloud: ['#ffffff', '#c8c8ec', 0.9], stars: 0, orb: 0 },
    dongsau: { tint: [0.90, 0.95, 1.0], sun: '#e8eeff', k: 1.0, dir: [5.5, 5.8, 8.4], ambient: [0.15, 0.20, 0.31], clear: [0.46, 0.64, 0.90], exposure: 0.92, fog: '#c4d8f2', fs: 22, fe: 74, glow: 0.3, sky: ['#3470c4', '#5088d6', '#7ca8e6', '#acc8f0', '#d4dcf6'], cloud: ['#f0f4ff', '#a4b8e0', 1], stars: 0.15, orb: 0 },
    dongam: { tint: [1.0, 0.975, 0.945], sun: '#ffdca8', k: 1.10, dir: [5.5, 5.4, 8.4], ambient: [0.14, 0.15, 0.20], clear: [0.5, 0.76, 0.94], exposure: 0.93, fog: '#f2e0dc', fs: 24, fe: 84, glow: 0.3, sky: ['#3c90e0', '#64b0ee', '#9cd0f4', '#ffdcc4', '#ffc898'], cloud: ['#fff6ea', '#e8c4c4', 0.9], stars: 0, orb: 0 },
    uc: { tint: [1.0, 0.985, 0.95], sun: '#fff0cc', k: 1.15, dir: [-6, 6.6, 8.4], ambient: [0.12, 0.14, 0.19], clear: [0.46, 0.76, 0.94], exposure: 0.96, fog: '#d4ecf2', fs: 28, fe: 90, glow: 0, sky: ['#2c8ce0', '#4caaec', '#84ccf4', '#c8ecf4', '#fff2d4'], cloud: ['#ffffff', '#d4dff0', 0.6], stars: 0, orb: 0 },
  },
  props: {
    ...doChung({ mtg: MAYA, zone: 'a', yaw: 20 }), mtgb: { model: 'mtg', zone: 'b', at: MAYB, rot: [0, 20, 0], hidden: true }, mtgc: { model: 'mtg', zone: 'c', at: MAYC, rot: [0, 20, 0], hidden: true },
    be: { zone: 'a', at: [A, 0, -1.535], thoang: true },
    ...Object.fromEntries([['la', 'a', A, 0.03, -1.9], ['lc', 'c', C + 2, -0.05, -3.9]].flatMap(([k, z, x, y, zz]) => [1, 2].map((i) => [k + i, { model: 'luoi', zone: z, at: [x, y + 0.008 * i, zz], rot: [0, i === 2 ? 180 : 0, 0], thoang: true }]))),
    ...Object.fromEntries(TH.map(([x, z, m, yaw], i) => [`th${i + 1}`, { model: m, zone: 'a', at: [x, -0.03, z], rot: [0, yaw, 0] }])),
    man: { zone: 'a', at: [S[0], 0, S[2]], rot: [0, 0, 0], hidden: true }, ...Object.fromEntries(MANH.map((k, i) => [k, { zone: 'a', at: [S[0], S[1], S[2] + [0.11, 0.11, 0.035][i]], hidden: true }])),
    matroi: { zone: 'a', at: [S[0] + 0.10, 3.30, -4.2], scale: 0.95 }, nang: { zone: 'a', at: [S[0] + 0.05, 2.95, -0.98], hidden: true, thoang: true },
    ...Object.fromEntries(MAY.map(([x, y, z], i) => [`may${i + 1}`, { model: 'may', zone: 'a', at: [S[0] + x, y, z], rot: [0, [6, 180, -8][i], 0], scale: [0.98, 1.12, 0.92][i], hidden: true }])),
    ...Object.fromEntries(Array.from({ length: 12 }, (_, i) => [`o${i + 1}`, { model: 'bot', zone: 'a', at: [TH[i % 3][0], 0.7, TH[i % 3][1] + 0.16], hidden: true, thoang: true }])),
    diacau: { zone: 'b', at: DC }, chan: { zone: 'b', at: [DC[0], 1.10, DC[2]], thoang: true }, hopbun: { zone: 'b', at: HB, hidden: true },
    ...Object.fromEntries(VK.map(([x, y], i) => [`vk${i + 1}`, { model: 'vkb', zone: 'b', at: [HB[0] + x, y, HB[2] + 0.19], scale: 0.86, hidden: true }])),
    ...Object.fromEntries([1, 2, 3, 4, 5].map((k) => [`kh${k}`, { model: 'khi', zone: 'b', at: MIENG, hidden: true }])), ...Object.fromEntries([1, 2, 3, 4, 5, 6, 7, 8].map((k) => [`kt${k}`, { model: 'khi', zone: 'b', at: MIENG, hidden: true, thoang: true }])),
    ...Object.fromEntries(VUNG.flatMap(([x, z, k, yaw], i) => [[`vung${i + 1}`, { model: 'vung', zone: 'b', at: [x, 0.012, z], rot: [0, yaw, 0], scale: k, hidden: true, thoang: true }], [`tg${i + 1}`, { model: 'tang', zone: 'b', at: [x + 0.08, 0.0, z - 0.04], rot: [0, yaw * 3, 0], scale: 0.8, hidden: true, thoang: true }]])),
    nuoc: { zone: 'c', at: [C, -0.10, 0], thoang: true }, vungc: { model: 'vung', zone: 'c', at: [GO[0], 0.006, GO[2]], scale: 0.78, thoang: true }, goc: { zone: 'c', at: GO },
    ...Object.fromEntries(LD.map((p, i) => [`lop${i + 1}`, { zone: 'c', at: p, hidden: true }])), mu: { zone: 'c', at: [GO[0], 0.690, GO[2]], hidden: true },
    tem: { zone: 'c', at: [C, 1.4, 0], hidden: true },
  },
  scenes: [
    // ═════ trang 1 · vịnh nước nông
    { zone: 'a', light: 'vinh', title: 'Cách đây khoảng 2,5 tỉ năm',
      camera: chan(A - 0.15, 6.5, { zt: -1.5, pitch: 1 }), close: chan(A - 0.2, 3.6),
      startActors: { com: { x: A - 0.2, z: -0.64, yaw: 4 }, ti: { x: A + 0.56, z: -0.32, yaw: -10 }, lichnho: { x: A - 0.98, z: -0.32, yaw: 14 }, sao: { x: A + 0.95, y: 1.36, z: -0.75, yaw: -14 } },
      setup: [...nuocA(), ['call', 'oxi', 0, 0, 0], ...manAn(), ['hide', 'nang'], ...MAY.map((_, i) => ['hide', `may${i + 1}`]), ['hide', 'cong'], ...bongDat(...BA1, CO)],
      cham: [{ goc: 't1.c1', at: 'lichnho', d: [0, 0.42, 0], tu: 3, den: 5 }, { goc: 't1.c2', at: 'th4', d: [0, 0.5, 0.2], tu: 2 }, { goc: 't1.c3', at: [A + 3.7, 1.40, -1.5], tu: 1 }],
      beats: [
        { goc: 't1.l1', do: [['hide', 'mtg'], ...congMo(A - 0.15, -1.2, 0, 800), ...[['ti', 0.28, -0.95], ['com', -0.18, -1.05], ['lichnho', -0.64, -0.95]].map(([id, x, z]) => ['enter', id, [A + x, z], [A + x, 2]]), ['enter', 'sao', [A - 0.1, -1.0], [A, 2]],
          ...bayToi('mtg', [A - 7.5, 4.7, -7.5], MAYA, 20, 300, 2300), ...sau(2600, ['emit', 'splash', [MAYA[0], SURF, -1.9], { n: 40, area: [1.4, 0.03, 0.2], co: 1.5 }]),
          ...sau(1300, ['walk', 'lichnho', [A - 0.98, -0.32], [A - 0.4, 2], 1.4]), ...sau(1700, ['walk', 'com', [A - 0.2, -0.64], [A, 2], 1.2]), ...sau(1500, ['walk', 'ti', [A + 0.56, -0.32], [A, 2], 1.4]), ...sau(1400, ['fly', 'sao', [A + 0.95, 1.36, -0.75], [A, 2], 1.3]), ...sau(3800, ...congDong(600)), ...sau(4200, im('com', [A - 2.6, 0.2]), im('ti', [A - 2, 0.9]), im('lichnho', [A - 1.6, 1.2], 'pointAt'))] },
        { goc: 't1.l2', focus: khung(A + 1.55, 0.98, -1.6, 4.9, 1, -7), do: [['hide', 'cong'], ['show', 'mtg'], ...bongDat(...BA1, CO), im('com', [A + 1.6, 0.4], 'gasp'), im('ti', [A + 2, 0.6], 'pointAt'), im('lichnho', [A + 0.5, 1.6]), im('sao', [A + 2, 1]), ...lapLanh(), ...sau(900, ...phong(4)), ...sau(1700, ...phong(5))] },
        { goc: 't1.l3', focus: chan(A + 0.35, 3.3, { yaw: -5, pitch: 3 }), do: [noi('ti', [A + 1.7, 0.6], 'pointAt'), ...sau(1700, noi('ti', [A + 0.2, 2.0])), im('lichnho', [A + 0.4, 1.2]), im('com', [A + 1.2, 1.0])] },
        { goc: 't1.l4', focus: chan(A + 0.65, 4.4, { yaw: -5, pitch: 2, zt: -1.1 }), do: [noi('lichnho', [A - 0.4, 2.2], 'holdShow'), ...sau(1900, noi('lichnho', [A + 0.6, 1.3], 'pointAt')), im('ti', [A - 0.5, 1.2]), im('com', [A - 0.9, 1.0]), ...sau(2100, ...lapLanh(), ...phong(4), im('ti', [A + 2, 0.5]), im('com', [A + 2, 0.5])), ['fly', 'sao', [A + 0.20, 1.44, -0.85], [A + 1.4, 1.6], 1]] },
        { goc: 't1.l5', focus: chan(A - 0.3, 3.0, { yaw: 3 }), do: [['walk', 'com', [A - 0.22, -0.46], [A - 0.3, 2.2], 0.8], noi('com', [A - 0.3, 2.2], 'wave'), ...sau(1500, noi('com', [A - 0.98, 1.0])), im('lichnho', [A - 0.1, 1.4]), im('ti', [A - 0.3, 1.4])] },
        { goc: 't1.l6', focus: chan(A + 0.5, 4.5, { yaw: -3, pitch: 2, zt: -1.0 }), do: [noi('lichnho', [A - 0.5, 2.2], 'wave'), ...sau(700, ['show', 'man'], ['size', 'man', 1, 800, 0.04], ['emit', 'sparkle', [S[0], S[1], S[2] + 0.3], { n: 22, area: [0.8, 0.8, 0.1] }]), ...sau(1500, noi('lichnho', [A + 0.9, 1.1], 'pointAt')), ...sau(900, im('com', [A + 1.6, 0.6], 'gasp'), im('ti', [A + 1.8, 0.4], 'cheer'), im('sao', [A + 1.4, 1.2]))] },
        { goc: 't1.l7', focus: chan(A + 0.15, 3.2, { yaw: 2 }), do: [['show', 'man'], ['size', 'man', 1, 0], ['fly', 'sao', [A + 0.16, 1.20, -0.5], [A + 0.1, 2.2], 0.8], noi('sao', [A + 0.1, 2.2], 'cheer'), im('com', [A + 0.3, 1.2]), im('ti', [A - 0.1, 1.4], 'clap'), im('lichnho', [A + 0.3, 1.4])] },
      ] },
    // ═════ trang 2 · màn tròn của Lịch Nhỏ, gạt mây cho nắng rọi
    { zone: 'a', light: 'vinhmay', title: 'Vi khuẩn lam', travelMs: 1600,
      camera: chan(A + 0.45, 5.6, { zt: -1.5, pitch: 1 }), close: chan(A - 1.0, 3.6),
      startActors: { com: { x: A - 1.02, z: -0.64, yaw: 30 }, ti: { x: A - 1.76, z: -0.34, yaw: 30 }, lichnho: { x: A - 0.26, z: -0.32, yaw: 10 }, sao: { x: A - 1.38, y: 1.40, z: -0.85, yaw: 20 } },
      setup: [...nuocA(), ['call', 'oxi', 0, 0, 0], ['show', 'mtg'], ['put', 'mtg', MAYA, [0, 20, 0], 0, 0], ...manDat(0), ...hatDat(0), ['hide', 'nang'], ...mayDat(0), ...bongDat(...BA2, CO)],
      cham: [{ goc: 't2.c1', at: [S[0] - 0.2, S[1] + 0.3, S[2] + 0.2], tu: 2 }, { goc: 't2.c2', at: 'ti', d: [0, 0.42, 0], tu: 7 }, { goc: 't2.c3', at: 'sao', d: [0, 0.3, 0], tu: 5, den: 7 }],
      beats: [
        { goc: 't2.l1', do: [im('lichnho', [A + 0.9, 0.8], 'pointAt'), im('com', [A + 0.8, 0.5]), im('ti', [A + 0.4, 0.8], 'gasp'), im('sao', [A + 1, 0.8]), ...['ch1', 'ch2', 'chp'].flatMap((k, i) => sau(500 + i * 650, ['show', k], ['size', k, 1, 900, 0.05])), ...sau(1500, ['emit', 'sparkle', [S[0], S[1], S[2] + 0.3], { n: 14, area: [0.7, 0.6, 0.05] }])] },
        { goc: 't2.l2', focus: chan(A + 0.95, 4.0, { yaw: -3, pitch: 2, zt: -0.9 }), do: [...manDat(1), noi('lichnho', [A - 0.1, 2.2], 'holdShow'), ...sau(1700, noi('lichnho', [A + 0.9, 0.8], 'pointAt')), im('com', [A + 1, 0.4]), im('ti', [A + 1, 0.4]), im('sao', [A + 1, 0.8])] },
        { goc: 't2.l3', focus: chan(A - 0.9, 3.1, { yaw: 3 }), do: [['fly', 'sao', [A - 0.64, 1.22, -0.5], [A - 0.7, 2.2], 0.9], noi('sao', [A - 0.7, 2.2]), ...sau(1400, noi('sao', [A - 0.2, 1.2])), im('com', [A - 0.5, 1.2]), im('ti', [A - 0.6, 1.2]), im('lichnho', [A - 0.9, 1.1])] },
        { goc: 't2.l4', focus: chan(A + 0.2, 4.2, { yaw: -2, pitch: 1, zt: -1.0 }), do: [...hatDat(0), ...mayDat(0), noi('lichnho', [A - 0.3, 2.2], 'pointAt'), im('com', [A + 0.8, 0.8]), im('ti', [A + 0.6, 1.0]), ['fly', 'sao', [A - 1.38, 1.40, -0.85], [A + 1, 1.6], 0.9]],
          interactive: { type: 'swipe', hint: '☁️ Gạt mây cho nắng rọi', strokes: 8, at: [S[0], 2.78, -2.6], size: 180, focus: khung(A + 1.0, 1.95, -1.5, 8.2, -1, -2), drive: MAY.map(([, , , dx], i) => ['move', `may${i + 1}/may`, [dx, 0.22, -0.3], [0, 0, 0]]),
            steps: [{ at: 0.28, do: [['light', 'vinh', 1600], ['show', 'nang'], ['fade', 'nang/glassyNang', 0.26, 900, 0.02], ...THU.slice(0, 3).flatMap((h, i) => sau(i * 160, ...sangHat(h)))] }, ...[0.45, 0.62, 0.8].map((at, k) => ({ at, do: THU.slice(3 + k * 3, 6 + k * 3).flatMap((h, i) => sau(i * 160, ...sangHat(h))) })), { at: 0.95, do: THU.slice(12).flatMap((h, i) => sau(i * 160, ...sangHat(h))) }],
            onDone: [...hatDat(1), ...mayDat(1), ['light', 'vinh', 600], ['show', 'nang'], ['fade', 'nang/glassyNang', 0.26, 0, 0.26], ['fx', [S[0], S[1] + 0.3, S[2] + 0.4]], ['emit', 'light', [S[0], 2.3, -0.95], { ms: 2400, rate: 26, area: [0.6, 0.1, 0.1], co: 1.5 }], im('com', [A + 0.2, 1.8], 'cheer'), im('ti', [A - 0.4, 2], 'clap'), im('sao', [A, 2], 'cheer')] } },
        { goc: 't2.l5', focus: chan(A - 0.75, 3.1, { yaw: 3 }), do: [...hatDat(1), ...mayDat(1), ['light', 'vinh', 0], ['show', 'nang'], ['fade', 'nang/glassyNang', 0.26, 0, 0.26], noi('com', [A - 0.9, 2.2], 'cheer'), ...sau(1600, noi('com', [A - 0.26, 1.1], 'clap')), im('lichnho', [A - 1.0, 1.1]), im('ti', [A - 1.0, 1.2])] },
        { goc: 't2.l6', focus: chan(A + 0.75, 4.2, { yaw: -3, pitch: 1.5, zt: -0.9 }), do: [noi('lichnho', [A - 0.5, 2.2], 'clap'), ...sau(1700, noi('lichnho', [A + 0.9, 0.9], 'pointAt')), im('com', [A + 1, 0.5], 'clap'), im('ti', [A + 1, 0.5]), ...sau(1300, ['emit', 'bubbles', [S[0], S[1] + 0.15, S[2] + 0.28], { ms: 4200, rate: 20, area: [0.6, 0.35, 0.03], co: 1.7 }])] },
        { goc: 't2.l7', focus: chan(A - 1.25, 2.9, { yaw: 5, pitch: 3 }), do: [['walk', 'ti', [A - 1.50, -0.16], [A - 1.3, 2.2], 1.3], noi('ti', [A - 1.3, 2.2], 'gasp'), ...sau(1300, noi('ti', [A - 0.3, 1.0], 'wave')), im('com', [A - 1.5, 1.4]), im('lichnho', [A - 1.5, 1.0])] },
        { goc: 't2.l8', focus: chan(A - 0.85, 4.1, { yaw: 2, pitch: -1, zt: -1.2 }), do: [['call', 'oxi', 1, 1, 1], noi('lichnho', [A - 0.5, 2.2], 'wave'), ...sau(1900, noi('lichnho', [A - 0.9, 0.9], 'pointAt')), ['walk', 'ti', [A - 1.76, -0.34], [A - 0.9, 1.5], 0.9], ...sau(2200, im('com', [A - 0.7, 1.6], 'waterHigh'), im('ti', [A - 0.8, 1.4], 'gasp')), im('sao', [A - 0.5, 2])] },
      ] },
    // ═════ trang 3 · thảm xanh thở ra ôxy
    { zone: 'a', light: 'vinh', title: 'Bong bóng ôxy', travelMs: 3200,
      camera: khung(A - 0.35, 0.96, -1.9, 4.7, 1, 2), close: chan(A + 2.3, 3.6),
      leave: [...bongThu(CO), ...manGap()],
      startActors: { com: { x: A + 1.66, z: -0.36, yaw: -30 }, ti: { x: A + 2.42, z: -0.62, yaw: -20 }, lichnho: { x: A + 3.12, z: -0.34, yaw: -16 }, sao: { x: A + 2.02, y: 1.42, z: -0.85, yaw: -14 } },
      setup: [...nuocA(), ['call', 'oxi', 0, 0, 0], ...manAn(), ['hide', 'nang'], ...mayDat(1), ['hide', 'mtgb'], ...bongDat(...BA3, CO)],
      cham: [{ goc: 't3.c1', at: [A - 0.4, 1.12, -2.3], tu: 2 }, { goc: 't3.c2', at: 'th3', d: [0, 0.45, 0.2], tu: 2 }, { goc: 't3.c3', at: 'sao', d: [0, 0.3, 0], tu: 3, den: 9 }],
      beats: [
        { goc: 't3.l1', do: [im('com', [A + 0.4, 0.4]), im('ti', [A + 1, 0.6]), im('lichnho', [A + 1.6, 0.8]), im('sao', [A + 1, 0.8])],
          interactive: { type: 'tap', hint: '👆 Chạm tấm thảm xanh cho bọt khí bay lên', focus: khung(A - 0.60, 0.86, -2.0, 4.3, 1, 2), targets: [1, 2, 3].map((i) => ({ at: { at: `th${i}`, d: [0, 0.42, 0.2] }, times: 2, size: 92, each: [...phong(i), ['call', 'tha', i - 1], ['emit', 'bubbles', { at: `th${i}`, d: [0, 0.66, 0.2] }, { n: 18, area: [0.3, 0.05, 0.08], co: 2.1 }]] })),
            onDone: [['call', 'oxi', 1, 1, 1], ...[1, 2, 3].flatMap((i) => phong(i)), ['emit', 'splash', [A - 0.6, SURF, -2.1], { n: 26, area: [1.2, 0.02, 0.1], co: 0.8 }], im('com', [A + 0.9, 1.2], 'cheer'), im('ti', [A + 1.6, 1.6], 'clap'), im('sao', [A + 1, 1.6], 'cheer')] } },
        { goc: 't3.l2', focus: chan(A + 1.05, 3.9, { yaw: 5, pitch: 1, zt: -1.0 }), do: [['call', 'oxi', 1, 1, 1], noi('com', [A + 0.9, 1.4], 'gasp'), ...sau(1500, noi('com', [A + 2.6, 1.3])), im('lichnho', [A + 1.7, 1.0]), im('ti', [A + 0.6, 0.8], 'pointAt')] },
        { goc: 't3.l3', focus: chan(A + 2.5, 3.1, { yaw: -3 }), do: [noi('lichnho', [A + 2.7, 2.2], 'holdShow'), ...sau(1900, noi('lichnho', [A + 1.9, 1.3])), im('com', [A + 2.9, 1.1]), im('ti', [A + 2.9, 1.0])] },
        { goc: 't3.l4', focus: chan(A + 2.35, 3.0, { yaw: 3 }), do: [['walk', 'ti', [A + 2.40, -0.42], [A + 2.3, 2.2], 0.8], noi('ti', [A + 2.3, 2.2], 'blowWind'), ...sau(1700, noi('ti', [A + 3.0, 1.2])), im('lichnho', [A + 2.3, 1.2]), im('com', [A + 2.3, 1.2])] },
        { goc: 't3.l5', focus: chan(A + 2.35, 4.1, { yaw: -2, pitch: 3 }), do: [noi('lichnho', [A + 2.7, 2.2], 'wave'), ['glow', 'bong', 0.5, 700, 0, '#9fe6ff'], ...sau(2000, ['glow', 'bong', 0, 900, 0.5, '#9fe6ff']), ['emit', 'motes', [BA3[0], 1.1, 0.1], { ms: 3200, rate: 26, area: [1.3, 0.8, 0.3], co: 1.6 }], im('com', [A + 2.0, 2.2], 'cheer'), im('ti', [A + 2.4, 2.2])] },
        { goc: 't3.l6', focus: chan(A + 2.95, 4.2, { yaw: -5, pitch: 1, zt: -1.1 }), do: [noi('lichnho', [A + 4.2, 1.2], 'pointAt'), ...sau(1900, noi('lichnho', [A + 2.6, 2.2])), im('com', [A + 4, 1.0]), im('ti', [A + 4, 0.8], 'gasp')] },
        { goc: 't3.l7', focus: chan(A + 2.1, 3.1, { yaw: 3 }), do: [['fly', 'sao', [A + 2.04, 1.20, -0.5], [A + 2.1, 2.2], 0.9], noi('sao', [A + 2.1, 2.2]), ...sau(1500, noi('sao', [A + 3.0, 1.4])), im('com', [A + 2.6, 1.3]), im('ti', [A + 2.6, 1.3]), im('lichnho', [A + 2.1, 1.2])] },
        { goc: 't3.l8', focus: chan(A + 0.95, 6.0, { yaw: 3, pitch: 0, zt: -1.6 }), do: [['fly', 'sao', [A + 2.02, 1.42, -0.85], [A + 1, 1.6], 0.9], noi('lichnho', [A + 2.3, 2.2], 'pointAt'), ...sau(2600, noi('lichnho', [A + 1.6, 1.4], 'waterHigh')), im('com', [A + 0.4, 1.0]), im('ti', [A + 0.6, 1.2]), ...[0, 1, 2].flatMap((k) => sau(300 + k * 1300, ['emit', 'ring', [A - 1.4 + k * 1.2, SURF + 0.03, -2.0], { n: 4, co: 3 }], ['emit', 'light', [A - 0.4 + k * 0.7, SURF + 0.3 + 0.35 * k, -2.0], { ms: 2600, rate: 26, area: [2.6, 0.25, 0.3], co: 1.3 }], ['emit', 'motes', [A, SURF + 0.5 + 0.4 * k, -2.0], { ms: 3600, rate: 40, area: [3.4, 0.3, 0.4], co: 3 }]))] },
        { goc: 't3.l9', focus: chan(A + 1.7, 4.2, { yaw: 4, pitch: 2, zt: -0.9 }), do: [noi('lichnho', [A + 2.3, 2.2], 'holdShow'), ...sau(1900, noi('lichnho', [A + 1.2, 1.2], 'pointAt')), im('com', [A + 0.6, 1.0]), im('ti', [A + 0.9, 1.1]), ...[1, 2, 3].flatMap((i) => sau(400 + i * 300, ...phong(i)))] },
        { goc: 't3.l10', focus: chan(A + 1.95, 3.1, { yaw: 3 }), do: [noi('com', [A + 1.5, 2.2], 'wave'), ...sau(1700, noi('com', [A + 1.8, 2.2], 'waterHigh')), ...sau(3100, noi('com', [A + 1.8, 2.2], 'cheer')), im('ti', [A + 1.9, 2.0], 'clap'), im('lichnho', [A + 2.3, 1.8], 'clap'), im('sao', [A + 1.7, 2.2], 'cheer')] },
      ] },
    // ═════ trang 4 · đồng băng, địa cầu lớn
    { zone: 'b', light: 'dong', title: 'Cách đây khoảng 2,4 tỉ năm', travelMs: 6200,
      camera: chan(B + 0.05, 6.7, { zt: -1.7, pitch: 1.5 }), close: chan(B - 1.45, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: B - 1.52, z: -0.64, yaw: 20 }, ti: { x: B - 2.28, z: -0.36, yaw: 24 }, lichnho: { x: B - 0.78, z: -0.34, yaw: 6 }, sao: { x: B - 1.14, y: 1.40, z: -0.85, yaw: 10 } },
      setup: [['stop', 'bubbles'], ['call', 'song', 2], ['call', 'khi', 0, 0], ['call', 'so', 0], ...bangDat(0), ...chanDat(1), ...hopAn(), ...vungDat(0), ['stop', 'snow'], ...bongDat(...BB, CO)],
      cham: [{ goc: 't4.c1', at: 'diacau', d: [0, 1.15, 0.5], tu: 4, den: 7 }, { goc: 't4.c2', at: 'ti', d: [0, 0.42, 0], tu: 3, den: 7 }, { goc: 't4.c3', at: [B + 4.5, 1.3, -4.2], tu: 4 }],
      beats: [
        { goc: 't4.l1', do: [...bayToi('mtgb', [B - 8, 4.6, -7], MAYB, 20, 300, 2200), im('com', [B - 2.6, 0.6]), im('ti', [B - 3, 0.6], 'gasp'), im('lichnho', [B - 1.6, 1.4]), ...sau(3300, im('com', [B + 1, 0.8]), im('ti', [B + 0.6, 1.0]), im('lichnho', [B + 0.8, 1.0], 'pointAt')), ['emit', 'motes', [B + 0.5, 1.6, -1.2], { ms: 5200, rate: 34, area: [4, 1.0, 0.5], co: 2.6 }]] },
        { goc: 't4.l2', focus: chan(B + 0.75, 4.9, { yaw: -2, pitch: 2, zt: -1.1 }), do: [['show', 'mtgb'], ['put', 'mtgb', MAYB, [0, 20, 0], 0, 0], noi('lichnho', [B - 0.5, 2.2], 'holdShow'), ...sau(2600, noi('lichnho', [B + 0.8, 0.8], 'pointAt')), im('com', [B + 1, 0.4]), im('ti', [B + 1, 0.5]), im('sao', [B + 1, 0.8]), ...sau(2800, ['fade', 'chan/glassyChan', 0.02, 2800, 0.3], ['size', 'chan/cum', 0.03, 2800, 1]), ...sau(5700, ['hide', 'chan'])] },
        { goc: 't4.l3', focus: chan(B - 1.7, 3.0, { yaw: 5, pitch: 3 }), do: [...chanDat(0), noi('ti', [B - 1.9, 2.2], 'gasp'), ...sau(1500, noi('ti', [B - 1.0, 1.2])), ['call', 'lac', 'ti', { deg: 3, hz: 7, ms: 1900 }], im('com', [B - 1.9, 1.4]), im('lichnho', [B - 1.9, 1.2])] },
        { goc: 't4.l4', focus: chan(B + 0.45, 6.0, { pitch: 1.5, zt: -1.6 }), do: [...chanDat(0), ['show', BANG], ['size', BANG, 1, 4200, TAN], ['light', 'dongsau', 2600], ...tuyetRoi(46), im('com', [B + 1, 0.6], 'gasp'), im('ti', [B + 0.8, 0.8]), im('lichnho', [B + 0.8, 0.8]), im('sao', [B + 1, 0.8]), ...sau(2200, ['emit', 'sparkle', [DC[0], 1.2, DC[2] + 0.7], { n: 24, area: [0.6, 0.6, 0.1] }])] },
        { goc: 't4.l5', focus: chan(B + 0.3, 4.4, { yaw: -2, pitch: 2, zt: -0.9 }), do: [...bangDat(1), ['light', 'dongsau', 0], ...tuyetRoi(34), noi('lichnho', [B - 0.5, 2.2], 'holdShow'), ...sau(2300, noi('lichnho', [B - 1.2, 1.3], 'wave')), ['walk', 'com', [B - 1.5, -0.46], [B - 0.6, 1.4], 0.8], im('ti', [B - 0.8, 1.2])] },
        { goc: 't4.l6', focus: chan(B - 0.35, 3.9, { yaw: -2 }), do: [['fly', 'sao', [B - 0.42, 1.24, -0.55], [B - 0.3, 2.2], 1], noi('sao', [B - 0.3, 2.2]), ...sau(1700, noi('sao', [B + 0.5, 1.0])), ['show', 'hopbun'], ['size', 'hopbun', 1, 700, 0.05], ...vkO(VK), ...VK.flatMap((_, i) => sau(600 + i * 120, ['show', `vk${i + 1}`])), ['call', 'so', 1], im('com', [B + 0.5, 0.8]), im('ti', [B + 0.4, 0.8]), im('lichnho', [B + 0.3, 1.0])] },
        { goc: 't4.l7', focus: chan(B + 0.02, 3.0, { yaw: -3, pitch: 4 }), do: [['show', 'hopbun'], ['size', 'hopbun', 1, 0], ...VK.map((_, i) => ['show', `vk${i + 1}`]), ...vkO(VK), noi('lichnho', [B - 0.5, 2.2], 'holdShow'), ...sau(2500, noi('lichnho', [B + 0.5, 0.6], 'pointAt')), ...sau(2900, ...vkO(VKD, 1500, 260)), ...sau(5200, ['call', 'so', 0]), ['emit', 'bubbles', [HB[0], 0.70, HB[2] + 0.2], { ms: 3600, rate: 9, area: [0.38, 0.12, 0.02], co: 0.9 }], im('com', [B + 0.5, 0.8]), im('ti', [B + 0.4, 0.8])] },
        { goc: 't4.l8', focus: chan(B + 0.35, 5.2, { pitch: 1, zt: -1.3 }), do: [...hopAn(), ['fly', 'sao', [B - 1.14, 1.40, -0.85], [B + 0.6, 1.4], 0.8], ...bangDat(1), noi('lichnho', [B - 0.4, 2.2], 'holdShow'), im('com', [B + 0.8, 0.5]), im('ti', [B + 0.8, 0.6])],
          interactive: { type: 'slider', hint: '🌋 Kéo cho núi lửa phun khí', from: '❄️', to: '🌋', goal: 0.95, settleMs: 2600, xem: '💧 Băng tan rồi kìa!', focus: chan(B + 0.75, 6.4, { pitch: -1, zt: -1.7 }), drive: [['size', BANG, TAN, 1]],
            steps: [{ at: 0.05, do: [['call', 'khi', 1, 0.6]] }, { at: 0.22, do: [['call', 'khi', 3, 0.8]] }, { at: 0.42, do: [['call', 'khi', 5, 1], ['light', 'dong', 2000], ['stop', 'snow']] }, { at: 0.64, do: [['call', 'khi', 7, 1], ...VUNG.flatMap(([, , k], i) => sau(i * 260, ['show', `vung${i + 1}`], ['size', `vung${i + 1}`, k, 1500, 0.05]))] }, { at: 0.94, do: [['call', 'khi', 8, 1], ['light', 'dongam', 1800], ...VUNG.flatMap((_, i) => sau(i * 200, ['show', `tg${i + 1}`], ['size', `tg${i + 1}`, 0.8, 600, 0.1])), im('com', [B - 0.6, 2], 'cheer'), im('ti', [B - 1.2, 2], 'cheer'), im('sao', [B, 2], 'cheer')] }],
            onDone: [...bangDat(0), ['call', 'khi', 8, 1], ...vungDat(1), ['light', 'dongam', 300], ['stop', 'snow'], ['fx', [DC[0], 1.5, DC[2] + 0.7]]] } },
        { goc: 't4.l9', focus: chan(B + 0.35, 5.0, { pitch: 1.5, zt: -1.2 }), do: [...bangDat(0), ...vungDat(1), ['call', 'khi', 8, 1], ['light', 'dongam', 0], ['stop', 'snow'], ['walk', 'com', [B - 1.5, -0.60], [B - 0.7, 1.8], 0.8], im('com', [B - 0.7, 1.8], 'cheer'), im('ti', [B - 1.3, 2.0], 'clap'), im('lichnho', [B - 0.3, 2.0], 'cheer'), im('sao', [B - 0.6, 2], 'cheer'), ['emit', 'motes', [B + 0.4, 1.5, -0.9], { ms: 5000, rate: 40, area: [3.4, 0.9, 0.5], co: 2.8 }]] },
      ] },
    // ═════ trang 5 · bờ biển nước Úc ngày nay
    { zone: 'c', light: 'uc', title: 'Bờ biển nước Úc, ngày nay', travelMs: 5200,
      camera: chan(C - 0.05, 6.5, { zt: -1.7, pitch: 6 }), close: chan(C - 1.3, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: C - 1.34, z: -0.66, yaw: 10 }, ti: { x: C - 2.08, z: -0.34, yaw: 16 }, lichnho: { x: C - 0.58, z: -0.38, yaw: -8 }, sao: { x: C - 0.96, y: 1.38, z: -0.85, yaw: 0 } },
      setup: [['call', 'song', 3], ['call', 'khi', 0, 0], ['stop', 'bubbles'], ['hide', 'bong'], ['fade', 'nuoc/glassyNuoc', 0.5, 0, 0.5], ...lopAn(), ...catVo(), ['hide', 'bando'], ['hide', 'tem']],
      cham: [{ goc: 't5.c1', at: 'goc', d: [0, 0.45, 0.2], tu: 6, den: 10 }, { goc: 't5.c2', at: 'ti', d: [0, 0.42, 0], tu: 6, den: 9 }, { goc: 't5.c3', at: 'sao', d: [0, 0.3, 0], tu: 7, den: 10 }],
      beats: [
        { goc: 't5.l1', do: [...bayToi('mtgc', [C - 9, 4.6, -6], MAYC, 20, 200, 1700), im('com', [C - 2.6, 0.6], 'gasp'), im('ti', [C - 3, 0.6]), im('lichnho', [C - 1.6, 1.2]), ...sau(2500, im('com', [C - 0.2, 1.8], 'cheer'), im('ti', [C - 1.2, 2]), im('lichnho', [C - 0.2, 2], 'wave'))] },
        { goc: 't5.l2', focus: chan(C + 0.35, 4.7, { yaw: -3, pitch: 7, zt: -1.3 }), do: [['show', 'mtgc'], ['put', 'mtgc', MAYC, [0, 20, 0], 0, 0], noi('lichnho', [C - 0.3, 2.2], 'wave'), ...sau(1300, noi('lichnho', [C + 0.8, 0.5], 'pointAt')), im('com', [C + 0.2, 0.6]), im('ti', [C, 0.8], 'gasp'), im('sao', [C + 0.4, 0.8])] },
        { goc: 't5.l3', focus: chan(C - 1.45, 3.1, { yaw: 4 }), do: [noi('ti', [C - 1.7, 2.2], 'holdShow'), ...sau(1600, noi('ti', [C - 0.9, 1.3])), im('com', [C - 1.7, 1.4]), im('lichnho', [C - 1.6, 1.2])] },
        { goc: 't5.l4', focus: chan(C + 0.05, 4.1, { yaw: -4, pitch: 5, zt: -1.0 }), do: [noi('lichnho', [C - 0.3, 2.2], 'holdShow'), ...sau(1900, noi('lichnho', [C + 0.6, 0.9], 'pointAt')), im('com', [C + 0.2, 1.0]), im('ti', [C - 0.3, 1.2])] },
        { goc: 't5.l5', focus: chan(C + 0.35, 4.4, { pitch: 7, zt: -0.9 }), do: [...[1, 2, 3, 4, 5].flatMap((k) => [['put', `lop${k}`, LD[k - 1], [0, k * 40, 0], 0, 0], ['delay', 200 + k * 130, ['show', `lop${k}`]], ['delay', 200 + k * 130, ['size', `lop${k}`, 1, 420, 0.1]]]), ['hide', 'mu'], noi('lichnho', [C + 0.2, 1.8], 'holdShow'), im('com', [C + 0.4, 0.8]), im('ti', [C, 1.0]), im('sao', [C + 0.4, 1])],
          interactive: { type: 'drag', hint: '🥞 Kéo từng lớp mỏng xếp lên nhau', focus: khung(C + 1.55, 0.44, -0.75, 3.75, 13, -2), items: [1, 2, 3, 4, 5].map((k) => ({ g: k - 1, prop: `lop${k}`, to: LOP[k - 1], rot: [0, k * 40, 0], do: [['put', `lop${k}`, LOP[k - 1], [0, k * 40, 0], 0, 0], ['emit', 'bubbles', [GO[0], 0.2 + 0.1 * k, GO[2] + 0.35], { n: 8, area: [0.3, 0.03, 0.04], co: 1.3 }]] })),
            onDone: [...lopXong(), ['size', 'mu', 1, 700, 0.1], ['fx', [GO[0], 0.9, GO[2] + 0.3]], ['emit', 'sparkle', [GO[0], 0.7, GO[2] + 0.3], { n: 16, area: [0.4, 0.3, 0.05] }], im('com', [C - 0.6, 2], 'cheer'), im('ti', [C - 1.2, 2], 'clap'), im('sao', [C - 0.4, 2], 'cheer')] } },
        { goc: 't5.l6', focus: chan(C + 0.35, 4.3, { yaw: -3, pitch: 5, zt: -0.9 }), do: [...lopXong(), noi('lichnho', [C - 0.2, 2.2], 'holdShow'), ...sau(1700, noi('lichnho', [C + 0.7, 0.7], 'pointAt')), im('com', [C + 0.7, 0.5]), im('ti', [C + 0.5, 0.7])] },
        { goc: 't5.l7', focus: chan(C - 0.95, 3.1, { yaw: 3 }), do: [['walk', 'com', [C - 1.32, -0.46], [C - 1.1, 2.2], 0.8], noi('com', [C - 1.1, 2.2], 'cheer'), ...sau(1700, noi('com', [C - 0.5, 1.2])), im('lichnho', [C - 1.3, 1.2]), im('ti', [C - 1.2, 1.3]), ...[0, 1].flatMap((i) => sau(500 + i * 900, ['emit', 'bubbles', [GO[0], 0.78, GO[2] + 0.2], { n: 10, area: [0.25, 0.03, 0.05], co: 1.4 }]))] },
        { goc: 't5.l8', focus: chan(C - 0.6, 3.5, { yaw: -2, pitch: 5 }), do: [noi('lichnho', [C - 0.9, 2.2], 'wave'), ...sau(1900, noi('lichnho', [C - 0.5, 2.2])), im('com', [C - 0.7, 1.5], 'clap'), im('ti', [C - 0.9, 1.4]), im('sao', [C - 0.4, 2])] },
        { goc: 't5.l9', focus: chan(C - 1.5, 2.9, { yaw: 4, pitch: 5 }), do: [...lopXong(), ...ghiVo([C - 1.7, 2.2], 200), im('com', [C - 1.9, 1.2]), im('lichnho', [C - 1.5, 1.2]), im('sao', [C - 1.6, 1.0])] },
        { goc: 't5.l10', focus: chan(C - 0.3, 3.9, { yaw: -2, pitch: 4 }), do: [...catVo(), ['fly', 'sao', [C + 0.34, 1.16, -0.6], [C + 0.3, 2.2], 1], noi('sao', [C + 0.3, 2.2], 'wave'), ...sau(1700, noi('sao', [C + 0.9, 1.0], 'cheer')), im('com', [C + 0.2, 1.6], 'wave'), im('ti', [C - 0.6, 1.8], 'clap'), im('lichnho', [C + 0.2, 1.6], 'clap')] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: chan(C - 0.95, 3.9, { pitch: 4 }), do: [...catVo(), ...lopXong(), ['fly', 'sao', [C - 0.96, 1.30, -0.85], [C - 0.8, 2.2], 1], im('com', [C - 1.1, 2.2], 'clap'), im('ti', [C - 1.5, 2.2]), im('lichnho', [C - 0.8, 2.2])], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: chan(C - 0.3, 4.3, { pitch: 3, zt: -0.3 }), do: [...lopXong(), ...banDo(7, [C + 1.02, 0.36, 0.36], { k: 0.95, yaw: -6 }), ...sau(900, im('com', [C - 0.4, 1.8], 'cheer')), im('ti', [C - 1.2, 2.2], 'clap'), im('lichnho', [C - 0.3, 2.0], 'cheer'), ['fly', 'sao', [C - 0.98, 1.44, -0.75], [C - 0.4, 2.2], 1.2]] },
      ] },
  ],
};
