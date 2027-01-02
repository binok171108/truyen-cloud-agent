// Chương 5 · Cơn mưa dài và đại dương đầu tiên.  a: đồng đá xám nứt vỡ, hơi nước (x -12) · b: sườn đá bậc thang, máng nước, lòng chảo (x 0) · c: mỏm muối trắng nhìn ra biển (x 12)
// Bé làm: chạm ba khe đất cho hơi nước bay lên thành mây · gõ vào mây cho mưa rơi mau dần · dắt giọt nước xuống bậc đá, lòng chảo đầy lên · kéo hạt muối từ đá xuống biển, biển đổi màu.
import { doChung, bongDat, bongMo, bongThu, congMo, congDong, kimQuay, ghiVo, catVo, banDo, khungChan as chan } from '../shared/traidat.js?v=3';
const A = -12, B = 0, C = 12;
const khung = (x, y, z, dist, pitch = 5, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 41, up: up ?? 0.06 });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const CO = [1.72, 1.30, 1.12], BA1 = [A + 0.75, -0.45], BA2 = [A - 0.15, -0.45], BB = [B + 1.5, -0.45], BC1 = [C - 1.35, -0.45], BC2 = [C + 1.3, -0.45];
// ── hơi nước và mây
const KHE = [[A - 3.65, -2.50], [A - 2.05, -3.35], [A - 0.50, -2.65]], MAY = [[A - 3.65, 3.0, -3.3], [A - 1.95, 3.35, -4.1], [A - 0.40, 3.05, -3.4]];
const mayHien = (i, ms = 0) => [['show', `may${i}`], ms ? ['size', `may${i}`, 1, ms, 0.05] : ['size', `may${i}`, 1, 0]];
// mây mưa: [x, y, z, cỡ] quanh tâm khu, bay vào từ hai bên
const MD = [[-0.7, 3.25, -4.0, 0.85], [-4.3, 3.9, -6.4, 1.15], [3.3, 3.75, -5.8, 1.1], [-2.0, 4.75, -8.6, 1.3], [1.5, 4.9, -8.9, 1.35], [6.6, 4.6, -8.8, 1.3], [-7.2, 4.9, -8.9, 1.35]];
const MB = [[-4.6, 4.5, -7.2, 1.1], [3.6, 4.3, -6.2, 1.1], [-0.4, 5.6, -10.5, 1.4], [6.6, 5.5, -10.0, 1.4], [-7.8, 5.6, -10.2, 1.4]];
const MC = [[-4.4, 4.4, -7.6, 1.15], [3.9, 4.2, -7.0, 1.1], [0.0, 5.2, -11.5, 1.5], [7.6, 5.2, -11.5, 1.4], [-8.4, 5.4, -11.5, 1.4]];
const khaiMay = (ten, L, X, zone) => Object.fromEntries(L.map(([x, y, z, s], i) => [`${ten}${i + 1}`, { model: 'mayd', zone, at: [X + x, y, z], rot: [0, (i * 37) % 24 - 12, 0], scale: s, hidden: true }]));
const mayDat = (ten, L, X) => L.flatMap(([x, y, z], i) => [['show', `${ten}${i + 1}`], ['size', `${ten}${i + 1}`, 1, 0], ['put', `${ten}${i + 1}`, [X + x, y, z], [0, (i * 37) % 24 - 12, 0], 0, 0]]);
const mayKeo = (ten, L, X, ms = 2600) => L.flatMap(([x, y, z], i) => { const k = `${ten}${i + 1}`, r = [0, (i * 37) % 24 - 12, 0], dx = i ? (x < 0 ? -5 : 5) : 0; return [['put', k, [X + x + dx, y + 0.3, z], r, 0, 0], ['size', k, 0.3, 0], ['show', k], ['delay', 30 + i * 180, ['put', k, [X + x, y, z], r, ms, 0]], ['delay', 30 + i * 180, ['size', k, 1, ms, 0.3]]]; });
const mayTan = (ten, L, X, ms = 3600) => L.flatMap(([x, y, z], i) => { const k = `${ten}${i + 1}`, r = [0, (i * 37) % 24 - 12, 0]; return [['put', k, [X + x + (x < 0 ? -7 : 8), y + 0.9, z - 2], r, ms, 0], ['size', k, 0.3, ms, 1], ['delay', ms + 60, ['hide', k]]]; });
const mayMat = (ten, L) => L.flatMap((_, i) => [['size', `${ten}${i + 1}`, 1, 0], ['hide', `${ten}${i + 1}`]]);
// ── mưa: sau lưng, hai bên bong bóng, giọt nảy trên đất; k = độ mau
const mua = (x, k = 1) => [['stop', 'rain'], ['stop', 'drops'],
  ['emit', 'rain', [x, 4.3, -4.6], { loop: true, rate: 150 * k, area: [5.6, 0.7, 2.8], co: 3.4 }], ['emit', 'rain', [x - 3.35, 3.9, -0.7], { loop: true, rate: 38 * k, area: [1.3, 0.6, 0.9], co: 2.6 }], ['emit', 'rain', [x + 3.35, 3.9, -0.7], { loop: true, rate: 38 * k, area: [1.3, 0.6, 0.9], co: 2.6 }],
  ['emit', 'drops', [x, 0.06, -2.0], { loop: true, rate: 40 * k, area: [4.6, 0, 0.6], co: 0.9 }]];
const tanh = () => [['stop', 'rain'], ['stop', 'drops'], ['stop', 'splash']];
// ── suối trên bậc thang: 14 khúc; W = điểm giọt nước đi qua
const SUOI = Array.from({ length: 14 }, (_, i) => `suoi/s${i + 1}`), suoiAn = () => SUOI.map((s) => ['hide', s]), suoiHien = () => SUOI.flatMap((s) => [['show', s], ['size', s, 1, 0]]);
const DI = [[1.5, 3.26, -10.6], [0.57, 3.26, -10.14], [0.3, 3.26, -9.4], [1.13, 3.26, -8.78], [0.66, 3.27, -8.11], [-0.01, 2.82, -7.85], [-0.49, 2.61, -7.31], [0.09, 2.09, -6.89], [0.42, 1.93, -6.26], [-0.23, 1.3, -5.97], [-1.16, 1.25, -5.62], [-1.4, 0.54, -5.28], [-1.24, 0.5, -4.5], [-1.72, 0.03, -4.04], [-1.85, -0.46, -3.2]].map(([x, y, z]) => [B + x, y + 0.02, z]).slice(2);
const suoiBan = () => [['emit', 'splash', [B - 1.75, 0.0, -3.8], { loop: true, rate: 12, area: [0.25, 0.02, 0.1], co: 0.7 }], ['call', 'gon', B - 1.95, 0, -2.75, 1.5, 0.75]];
// ── thác và lòng biển
const THAC = ['trai1', 'trai2', 'trai3', 'phai1', 'phai2', 'phai3'].map((s) => `thac/${s}`), thacDat = () => THAC.flatMap((s) => [['show', s], ['size', s, 1, 0]]);
const thacChay = (t0 = 0) => THAC.flatMap((s, i) => { const t = t0 + (i % 3) * 620 + (i > 2 ? 260 : 0); return [['delay', t, ['show', s]], ['delay', t, ['size', s, [1, 1, 1], 720, [0.7, 0.03, 0.7]]]]; });
const DAY = [-2.45, -1.55, -0.95, -0.28];      // mặt nước: vũng, hồ, biển, đại dương
const MUOI = [[-0.64, 0.25, 0.26], [-0.12, 0.25, 0.28], [0.42, 0.25, 0.26], [-0.40, 0.62, -0.10], [0.14, 0.62, -0.06]], DM = [C - 2.0, 0, -1.42], TAN = [[-3.5, -3.7], [-2.6, -4.5], [-1.55, -4.0], [-0.55, -4.6], [0.3, -3.8]];
const muoiDat = () => MUOI.flatMap(([x, y, z], i) => [['put', `hm${i + 1}`, [DM[0] + x, y, DM[2] + z], [0, i * 50, 0], 0, 0], ['size', `hm${i + 1}`, 1.25, 0], ['show', `hm${i + 1}`]]), muoiAn = () => MUOI.flatMap((_, i) => [['size', `hm${i + 1}`, 1.25, 0], ['hide', `hm${i + 1}`]]);
const raiDat = () => [1, 2, 3].flatMap((k) => [['show', `rai/r${k}`], ['size', `rai/r${k}`, 1, 0]]);

// ── mọi thứ sống động (hơi, giọt trượt vỏ bong bóng, sóng, mặt nước) chạy trong một vòng
const SO_GIOT = 18;
function may_(ctx) {
  const { world } = ctx; if (world.__c5) return world.__c5;
  const nuoc = world.root.find((e) => e.name === 'Water'), st = world.__c5 = { hoi: [0, 0, 0], ho: -0.62, bien: -3.4, man: 0, song: 0, giot: null, t0: performance.now() };
  nuoc.forEach((e, i) => { const dat = e.setPosition.bind(e); e.setPosition = (x) => dat(x, (i ? st.bien : st.ho) + (i ? 0.018 : 0.006) * Math.sin(performance.now() / 1100 + i), 0); });
  const mw = nuoc[1]?.render?.meshInstances[0].material;
  pc.Application.getApplication().on('update', () => {
    const t = performance.now() / 1000, P = world.props;
    for (let i = 0; i < 3; i++) for (let k = 0; k < 6; k++) { const e = P[`hoi${i * 6 + k + 1}`]; if (!e) continue; const m = st.hoi[i]; if (m < 0.02) { if (e.enabled) e.enabled = false; continue; } e.enabled = true; const u = (t * 0.13 + k / 6 + i * 0.13) % 1, cao = 0.55 + 2.2 * m, s = (0.46 + 1.0 * u) * (0.55 + 0.5 * m) * (u < 0.12 ? u / 0.12 : u > 0.78 ? (1 - u) / 0.22 : 1); e.setPosition(KHE[i][0] + 0.13 * Math.sin(t * 0.9 + k * 1.9 + i) * (0.4 + u), 0.14 + cao * u, KHE[i][1] - 0.45 * u); e.setLocalScale(Math.max(0.02, s), Math.max(0.02, s), Math.max(0.02, s)); e.setLocalEulerAngles(0, k * 80 + i * 40, t * 9 * (k % 2 ? 1 : -1)); }
    for (let i = 0; i < SO_GIOT; i++) { const e = P[`giot${i + 1}`]; if (!e) continue; if (!st.giot) { if (e.enabled) e.enabled = false; continue; } e.enabled = true; const q = t * (0.30 + 0.03 * (i % 3)) + i * 0.377, v = Math.floor(q), u = q - v, ho = Math.sin((v * 12.9898 + i * 78.233)) * 43758.5453, rn = ho - Math.floor(ho), ben = (i % 5 === 4 ? 0 : i % 2 ? 1 : -1), a = ben ? ben * (0.62 + 0.85 * rn) : (rn - 0.5) * 1.1, th = 0.12 + (ben ? 1.55 : 0.62) * (0.35 * u + 0.65 * u * u), S = Math.sin(th), [cx, cz] = st.giot; const mo = Math.min(1, u * 7) * Math.min(1, (1 - u) * 6), s = Math.max(0.02, mo * (0.72 + 0.3 * rn)); e.setPosition(cx + CO[0] * 1.015 * S * Math.sin(a), CO[1] * (0.93 + 1.0 * Math.cos(th)), cz + CO[2] * 1.02 * S * Math.cos(a)); e.setLocalScale(s, s * (1 + 0.5 * u), s); e.setLocalEulerAngles(0, a * 57.3, -Math.sin(a) * th * 34); }
    for (let i = 0; i < 5; i++) { const e = P[`song${i + 1}`]; if (!e) continue; if (!st.song) { if (e.enabled) e.enabled = false; continue; } e.enabled = true; const u = (t * 0.075 + i / 5) % 1, s = Math.max(0.02, Math.min(1, u * 3.2) * Math.min(1, (1 - u) * 7)) * st.song; e.setPosition(C + [-2.4, 2.6, 0.2, 5.2, -4.6][i] + 0.4 * Math.sin(t * 0.4 + i), st.bien - 0.06, -15 + 11.2 * u); e.setLocalScale(0.8 + 0.35 * s, Math.max(0.02, s * 1.05), Math.max(0.05, s)); }
    for (let i = 0; i < 4; i++) { const e = P[`gon${i + 1}`]; if (!e) continue; const g = st.gon; if (!g) { if (e.enabled) e.enabled = false; continue; } e.enabled = true; const q = t * 0.55 + i / 4, v = Math.floor(q), u = q - v, rn = (Math.sin(v * 91.7 + i * 47.3) + 1) / 2, rm = (Math.sin(v * 37.1 + i * 71.9) + 1) / 2, s = Math.max(0.03, (0.15 + 1.25 * u) * (u > 0.75 ? (1 - u) / 0.25 : 1)); e.setPosition(g[0] + (rn * 2 - 1) * g[3], (g[1] === null ? st.bien : st.ho) + 0.015, g[2] + (rm * 2 - 1) * g[4]); e.setLocalScale(s, 0.6, s); }
    const vb = P.vienbot; if (vb) { vb.enabled = st.bien > -0.5; vb.setPosition(C, st.bien + 0.02 + 0.02 * Math.sin(t * 1.5), 0.05 * Math.sin(t * 0.9)); }
    if (mw) { const m = st.man, n = [[0.94, 1.02, 1.03], [0.62, 0.86, 1.0]]; mw.diffuse = new pc.Color(...[0, 1, 2].map((j) => n[0][j] + (n[1][j] - n[0][j]) * m)); }
  });
  return st;
}
const dan = (ctx, o, k, v, ms) => { const a = o[k]; if (ctx.now || !ms) { o[k] = v; return; } const ma = (o[`#${k}`] = {}); ctx.world.tween(ms, (u) => { if (o[`#${k}`] === ma) o[k] = a + (v - a) * (u * u * (3 - 2 * u)); }); };
const calls = {
  hoi(ctx, i, v, ms = 700) { const st = may_(ctx); (i < 0 ? [0, 1, 2] : [i]).forEach((j) => dan(ctx, st.hoi, j, v, ms)); },
  giot(ctx, x, z) { may_(ctx).giot = x === undefined ? null : [x, z]; },
  ho(ctx, v, ms = 0) { dan(ctx, may_(ctx), 'ho', v, ms); },
  bien(ctx, v, ms = 0) { dan(ctx, may_(ctx), 'bien', v, ms); },
  man(ctx, v, ms = 0) { dan(ctx, may_(ctx), 'man', v, ms); },
  song(ctx, v, ms = 0) { dan(ctx, may_(ctx), 'song', v, ms); },
  // hạt muối tan: nhỏ dần trong nước, vòng trắng loang, biển đậm màu thêm một nấc
  tanmuoi(ctx, i, n) { const { world, run, now } = ctx, e = world.props[`hm${i}`]; if (now) { e.enabled = false; return; } const p = e.getPosition(), q = [p.x, -0.22, p.z]; run(['emit', 'splash', q, { n: 14, co: 0.9 }]); calls.gon(ctx, q[0], null, q[2], 0.05, 0.05); run(['emit', 'sparkle', [q[0], 0, q[2]], { n: 6 }]); world.tween(900, (u) => { const s = Math.max(0.02, 1.25 * (1 - u)); e.setLocalScale(s, s, s); e.setPosition(q[0], q[1] + 0.03 - 0.12 * u, q[2]); if (u >= 1) e.enabled = false; }); const st = may_(ctx); dan(ctx, st, 'man', Math.min(1, (st.dem = (st.dem || 0) + 1) / 5), 900); },
  gon(ctx, ...g) { may_(ctx).gon = g.length ? g : null; },
  demlai(ctx) { may_(ctx).dem = 0; },
};
// giọt nước đi tới đâu, khúc suối mọc ra tới đó
const suoiMoc = (u, api) => SUOI.forEach((s, k) => { const e = (suoiMoc.w ||= {})[s] ||= window.__story.world.P.node(s), q = Math.max(0, Math.min(1, u * 12 + 2 - k + 0.15)); if (!e) return; e.__anim = null; e.enabled = q > 0.02; const v = Math.max(0.03, q); e.setLocalScale(0.7 + 0.3 * v, v, 0.7 + 0.3 * v); });

export const CHAPTER_SCRIPT = {
  n: 5, id: 'traidat-ch05', v: 1, icon: '🌊',
  cast: [], calls, dress: [],
  moods: {
    som: { tint: [1.0, 0.985, 0.975], sun: '#ffe8cf', k: 1.12, dir: [6, 6.2, 8.4], ambient: [0.13, 0.15, 0.21], clear: [0.6, 0.76, 0.92], exposure: 0.96, fog: '#dfe4ea', glow: 0.7, sky: ['#3f8cdc', '#5ca6ea', '#8cc4f2', '#f0d8cc', '#ffcf9c'], cloud: ['#fff6ee', '#c8c4dc', 0.9], stars: 0, orb: 0 },
    mua: { tint: [0.975, 0.99, 1.0], sun: '#fff0dc', k: 1.08, dir: [-4.5, 7, 9], ambient: [0.15, 0.18, 0.24], clear: [0.54, 0.7, 0.86], exposure: 0.97, fog: '#bed2e2', fs: 20, fe: 80, glow: 0.6, sky: ['#4a86cc', '#5e9cdc', '#84b6e8', '#b0d2ee', '#e4e4e4'], cloud: ['#e6eef6', '#8ea4c6', 1], stars: 0, orb: 0 },
    troi: { tint: [1.0, 1.0, 0.985], sun: '#fff2d6', k: 1.13, dir: [-5, 6.8, 9], ambient: [0.11, 0.14, 0.19], clear: [0.46, 0.79, 0.94], exposure: 0.95, fog: '#cfe8f2', fs: 26, fe: 96, glow: 0.2, sky: ['#3d97dc', '#5cb0e8', '#88ccf0', '#c8e8f4', '#f2f4e6'], cloud: ['#ffffff', '#b8d2ea', 0.95], stars: 0, orb: 0 },
    nang: { tint: [1.0, 0.99, 0.965], sun: '#ffeaca', k: 1.14, dir: [5.5, 6.4, 9], ambient: [0.12, 0.14, 0.18], clear: [0.5, 0.79, 0.92], exposure: 0.95, fog: '#dcecf0', fs: 26, fe: 96, glow: 0.2, sky: ['#449fe0', '#68bbea', '#9ad6ef', '#e2eee0', '#ffeccb'], cloud: ['#fffdf6', '#c6d8ea', 0.95], stars: 0, orb: 0 },
  },
  props: {
    ...doChung({ mtg: [A + 3.15, 0, -2.15], zone: 'a', yaw: -16 }),
    ...Object.fromEntries(Array.from({ length: 18 }, (_, i) => [`hoi${i + 1}`, { model: 'hoi', zone: 'a', at: [KHE[Math.floor(i / 6)][0], 0.3, KHE[Math.floor(i / 6)][1]], hidden: true, thoang: true }])),
    ...Object.fromEntries(MAY.map((p, i) => [`may${i + 1}`, { model: 'may', zone: 'a', at: p, rot: [0, i * 40 - 30, 0], scale: [1.0, 1.15, 1.05][i], hidden: true }])),
    may4: { model: 'may', zone: 'c', at: [DM[0], 1.95, DM[2] - 0.15], scale: 0.8, hidden: true },
    ...khaiMay('md', MD, A, 'a'), ...khaiMay('mb', MB, B, 'b'), ...khaiMay('mc', MC, C, 'c'),
    ...Object.fromEntries(Array.from({ length: SO_GIOT }, (_, i) => [`giot${i + 1}`, { model: 'giot', at: [0, 2.5, 0], hidden: true, thoang: true }])),
    suoi: { zone: 'b', at: [B, 0, 0], off: SUOI.map((s) => s.slice(5)) }, dau: { zone: 'b', at: DI[0], hidden: true },
    thac: { zone: 'c', at: [C, 0, 0], off: THAC.map((s) => s.slice(5)) }, vienbot: { zone: 'c', at: [C, -3, 0], hidden: true },
    ...Object.fromEntries([1, 2, 3, 4, 5].map((k) => [`song${k}`, { model: 'song', zone: 'c', at: [C, -3, -12], hidden: true }])),
    ...Object.fromEntries([1, 2, 3, 4].map((k) => [`gon${k}`, { model: 'gon', at: [0, -3, 0], hidden: true, thoang: true }])),
    damuoi: { zone: 'c', at: DM, hidden: true }, rai: { zone: 'c', at: DM, off: ['r1', 'r2', 'r3'] },
    ...Object.fromEntries(MUOI.map(([x, y, z], i) => [`hm${i + 1}`, { model: 'hmuoi', zone: 'c', at: [DM[0] + x, y, DM[2] + z], rot: [0, i * 50, 0], scale: 1.25, hidden: true }])),
    tem: { zone: 'c', at: [C, 1.4, 0], hidden: true },
  },
  scenes: [
    // ═════ trang 1 · đồng đá nguội, hơi nước
    { zone: 'a', light: 'som', title: 'Cách đây khoảng 4 tỉ năm',
      camera: chan(A - 0.25, 7.0, { pitch: 3, zt: -1.6 }), close: chan(A + 0.6, 3.6),
      startActors: { com: { x: A + 0.70, z: -0.66, yaw: -6 }, ti: { x: A - 0.06, z: -0.30, yaw: 10 }, lichnho: { x: A + 1.44, z: -0.34, yaw: -16 }, sao: { x: A + 0.22, y: 1.42, z: -0.75, yaw: 10 } },
      setup: [['hide', 'bong'], ['call', 'giot'], ...tanh(), ['call', 'hoi', -1, 0.34, 0], ['call', 'bien', -3.4], ['call', 'ho', -0.62], ['call', 'song', 0], ...[1, 2, 3].map((i) => ['hide', `may${i}`])],
      cham: [{ goc: 't1.c1', at: [A - 2.3, 0.3, -2.9], tu: 3, den: 6 }, { goc: 't1.c2', at: [A - 1.85, 1.0, -3.5], tu: 1, den: 6 }, { goc: 't1.c3', at: 'sao', d: [0, 0.3, 0], tu: 4, den: 6 }],
      beats: [
        { goc: 't1.l1', do: [['hide', 'mtg'], ...congMo(A + 0.55, -2.25, -6, 800), ...[['lichnho', 0.98, -1.68], ['com', 0.5, -1.98], ['ti', 0.05, -1.66]].map(([id, x, z]) => ['enter', id, [A + x, z], [A, 2]]), ['enter', 'sao', [A + 0.55, -2.1], [A, 2]],
          ['delay', 700, ['put', 'mtg', [A + 1.5, 0.35, -2.75], [0, -16, 0], 0, 0]], ['delay', 700, ['show', 'mtg']], ['delay', 710, ['size', 'mtg', 1, 1100, 0.15]], ['delay', 710, ['put', 'mtg', [A + 3.15, 0, -2.15], [0, -16, 0], 1200, 0.5]], ['delay', 1900, ['emit', 'dust', [A + 3.15, 0.05, -1.35], { n: 12, area: [0.8, 0.02, 0.2], co: 2 }]],
          ...sau(1300, ['walk', 'lichnho', [A + 1.44, -0.34], [A + 0.9, 2], 1.6]), ...sau(1900, ['walk', 'ti', [A - 0.06, -0.30], [A + 0.2, 2], 1.5]), ...sau(2500, ['walk', 'com', [A + 0.70, -0.66], [A + 0.5, 2], 1.5]), ...sau(1500, ['fly', 'sao', [A + 0.22, 1.42, -0.75], [A + 0.4, 2], 1.5]), ...sau(4000, ...congDong(600))] },
        { goc: 't1.l2', focus: khung(A + 2.15, 0.98, -1.1, 3.9, 5, -6), do: [['hide', 'cong'], ...bongMo(...BA1, CO), ...kimQuay(3, 2400), noi('lichnho', [A + 2.4, -0.9], 'pointAt'), ...sau(2300, noi('lichnho', [A + 1.5, 2.2])), im('com', [A + 2.2, -0.2]), im('ti', [A + 1.6, 0.6])] },
        { goc: 't1.l3', focus: chan(A + 0.1, 4.2, { yaw: 4, pitch: 6, zt: -1.1 }), do: [...bongDat(...BA1, CO), noi('com', [A + 0.3, 2.2], 'gasp'), ...sau(1700, noi('com', [A - 1.4, 0.6], 'pointAt')), im('ti', [A - 1.4, 0.8]), im('lichnho', 'com')] },
        { goc: 't1.l4', focus: chan(A - 0.75, 4.9, { yaw: -2, pitch: 3, zt: -1.3 }), do: [noi('ti', [A - 1.5, 0.9], 'pointAt'), ...sau(1900, noi('ti', [A + 0.1, 2.2], 'gasp')), im('com', [A - 1.2, 0.6]), im('lichnho', [A - 1, 1.2]), ['call', 'hoi', -1, 0.5, 1200]] },
        { goc: 't1.l5', focus: chan(A + 0.75, 3.4, { yaw: 3 }), do: [['call', 'hoi', -1, 0.5, 0], noi('lichnho', [A + 0.9, 2.2], 'wave'), ...sau(2100, noi('lichnho', [A - 0.6, 1.5], 'pointAt')), ...sau(4200, noi('lichnho', [A + 0.9, 2.2])), im('com', 'lichnho'), im('ti', [A + 1.6, 0.7])] },
        { goc: 't1.l6', focus: chan(A + 0.45, 2.9, { yaw: 2, za: -0.35 }), do: [noi('sao', [A + 0.7, 2.2]), ['fly', 'sao', [A + 0.30, 1.28, -0.55], [A + 0.8, 1.8], 0.7], im('com', [A + 0.3, 1.2]), im('ti', [A + 0.5, 1.2]), im('lichnho', [A + 0.6, 1.4])] },
        { goc: 't1.l7', focus: chan(A - 0.1, 5.2, { yaw: 2, pitch: 1, zt: -1.3 }), do: [['fly', 'sao', [A + 0.22, 1.42, -0.75], [A - 0.4, 2], 0.8], noi('lichnho', [A + 0.6, 2.2], 'holdShow'), ...sau(1900, noi('lichnho', [A - 0.6, 1.2], 'pointAt')), im('com', [A - 1, 1]), im('ti', [A - 1.4, 0.9])],
          interactive: { type: 'tap', hint: '♨️ Chạm vào khe đất cho hơi nước bay lên', focus: chan(A - 1.2, 7.0, { pitch: 0, zt: -1.6 }), targets: KHE.map(([x, z], i) => ({ at: [x, 0.3, z], times: 2, size: 92, each: [['emit', 'steam', [x, 0.3, z], { n: 16, area: [0.2, 0.05, 0.12], co: 1.7 }], ['call', 'hoi', i, 0.8, 500]], do: [['call', 'hoi', i, 1, 500], ...mayHien(i + 1, 1500), ['delay', 1300, ['emit', 'sparkle', [MAY[i][0], MAY[i][1], MAY[i][2] + 0.5], { n: 8, area: [0.5, 0.2, 0.1] }]]] })), settleMs: 1700,
            onDone: [...[1, 2, 3].flatMap((i) => mayHien(i)), ['call', 'hoi', -1, 1, 300], im('com', [A + 0.2, 2.2], 'cheer'), im('ti', [A, 2.2], 'clap'), im('sao', [A + 0.4, 2], 'cheer')] } },
      ] },
    // ═════ trang 2 · mây dày, những giọt mưa đầu tiên
    { zone: 'a', light: 'som', title: 'Mây dày che trời', travelMs: 1600,
      camera: chan(A - 0.1, 7.0, { pitch: 0, zt: -1.8 }), close: chan(A - 0.1, 3.7),
      leave: bongThu(CO),
      startActors: { com: { x: A - 0.85, z: -0.34, yaw: 12 }, ti: { x: A + 0.62, z: -0.34, yaw: -12 }, lichnho: { x: A - 0.10, z: -0.66, yaw: 4 }, sao: { x: A + 0.92, y: 1.44, z: -0.75, yaw: -14 } },
      setup: [['hide', 'cong'], ['show', 'mtg'], ['size', 'mtg', 1, 0], ['put', 'mtg', [A + 3.15, 0, -2.15], [0, -16, 0], 0, 0], ...bongDat(...BA2, CO), ['call', 'giot'], ['call', 'hoi', -1, 1, 0], ...[1, 2, 3].flatMap((i) => mayHien(i)), ...tanh(), ...mayMat('md', MD)],
      cham: [{ goc: 't2.c1', at: 'md2', d: [0, 0, 0.3], tu: 3 }, { goc: 't2.c2', at: 'com', d: [0, 0.42, 0], tu: 5 }, { goc: 't2.c3', at: 'ti', d: [0, 0.42, 0], tu: 4, den: 6 }],
      beats: [
        { goc: 't2.l1', do: [im('com', [A - 0.4, 1.8]), im('ti', [A + 0.2, 1.8], 'gasp'), im('lichnho', [A, 2]), im('sao', [A + 0.4, 1.8]), ...sau(500, ...mayKeo('md', MD, A, 3000)), ...sau(900, ['light', 'mua', 3200]), ...sau(2400, ...[1, 2, 3].map((i) => ['size', `may${i}`, 0.03, 1100, 1])), ...sau(3600, ...[1, 2, 3].map((i) => ['hide', `may${i}`]))] },
        { goc: 't2.l2', focus: chan(A - 0.2, 5.4, { pitch: -1, zt: -1.6, yaw: -2 }), do: [['light', 'mua', 0], ...mayDat('md', MD, A), ...[1, 2, 3].flatMap((i) => [['size', `may${i}`, 1, 0], ['hide', `may${i}`]]), noi('lichnho', [A + 0.2, 2.2], 'holdShow'), ...sau(2200, noi('lichnho', [A - 0.5, 1.9], 'pointAt')), im('com', [A - 0.5, 1.9]), im('ti', [A + 0.1, 1.7])] },
        { goc: 't2.l3', focus: chan(A + 0.2, 3.1, { yaw: -3 }), do: [['call', 'hoi', -1, 0.6, 900], noi('ti', [A + 0.3, 2.2], 'gasp'), ...sau(1700, noi('ti', [A - 0.1, 1.2])), im('lichnho', 'ti'), im('com', 'ti')] },
        { goc: 't2.l4', focus: chan(A - 0.1, 3.8, { yaw: 2 }), do: [noi('lichnho', [A + 0.1, 2.2], 'wave'), ...sau(1900, noi('lichnho', [A + 0.1, 2.2], 'holdShow')), im('ti', [A, 1.4]), im('com', [A, 1.5]), ['glow', 'bong', 0.45, 700, 0, '#9fe6ff'], ...sau(1700, ['glow', 'bong', 0, 900, 0.45, '#9fe6ff']), ['emit', 'bubbles', [BA2[0], 0.4, 0.3], { n: 8, area: [1.3, 0.3, 0.1], co: 1.2 }]] },
        { goc: 't2.l5', focus: chan(A - 0.55, 2.9, { yaw: 4 }), do: [['walk', 'com', [A - 0.72, -0.20], [A - 0.5, 2.2], 1.1], ...sau(600, noi('com', [A - 0.5, 2.2], 'cheer')), ...sau(2100, noi('com', [A - 0.3, 2.2], 'clap')), im('lichnho', 'com'), im('ti', [A - 0.4, 1.0])] },
        { goc: 't2.l6', focus: chan(A + 0.25, 3.2, { yaw: -2 }), do: [noi('sao', [A + 0.5, 2.2], 'cheer'), ['fly', 'sao', [A + 0.72, 1.36, -0.55], [A + 0.4, 2.2], 0.7], im('ti', [A + 0.9, 1.6]), im('com', [A + 0.5, 1.2]), im('lichnho', [A + 0.5, 1.2]), ...[300, 1200, 2000].map((t, i) => ['delay', t, ['emit', 'drops', [A + [-2.2, 2.0, -2.6][i], 2.5, -2.2], { n: 2, co: 1.7 }]])] },
        { goc: 't2.l7', focus: chan(A - 0.25, 6.8, { pitch: -2, zt: -1.8 }), do: [im('com', [A - 0.5, 1.9]), im('ti', [A + 0.1, 1.8], 'gasp'), im('lichnho', [A, 2]), im('sao', [A + 0.5, 1.8])],
          interactive: { type: 'nhip', hint: '☁️ Gõ vào mây cho mưa rơi', at: { at: 'md1', d: [0, -0.1, 0.5] }, vat: 'md1', so: 8, nhom: 2, size: 150, each: [['emit', 'pour', [A - 0.7, 2.9, -3.5], { n: 7, area: [0.9, 0.05, 0.3], co: 2.0 }], ['emit', 'rain', [A - 0.7, 2.6, -3.5], { n: 6, area: [1.1, 0.2, 0.4], co: 1.8 }]],
            eachNhom: [mua(A, 0.18), mua(A, 0.42), [...mua(A, 0.7), ['call', 'giot', ...BA2]], mua(A, 1)],
            onDone: [...mua(A, 1), ['call', 'giot', ...BA2], ['call', 'hoi', -1, 0.3, 500], im('com', [A - 0.2, 2.2], 'cheer'), im('ti', [A + 0.1, 2.2], 'clap'), im('sao', [A + 0.3, 2.2], 'cheer')] } },
      ] },
    // ═════ trang 3 · mưa trên sườn đá bậc thang
    { zone: 'b', light: 'mua', title: 'Cơn mưa rơi mãi', travelMs: 5200,
      camera: chan(B + 0.1, 7.4, { pitch: 3, zt: -2.0 }), close: chan(B + 1.35, 3.6),
      leave: [...bongThu(CO), ['call', 'giot']],
      startActors: { com: { x: B + 1.38, z: -0.64, yaw: -8 }, ti: { x: B + 2.24, z: -0.34, yaw: -14 }, lichnho: { x: B + 0.66, z: -0.34, yaw: 10 }, sao: { x: B + 1.95, y: 1.46, z: -0.78, yaw: -12 } },
      setup: [...bongDat(...BB, CO), ['call', 'giot', ...BB], ['call', 'hoi', -1, 0, 0], ...mayDat('mb', MB, B), ...mua(B + 0.6, 1), ['call', 'ho', -0.62], ['call', 'bien', -3.4], ...suoiAn(), ['hide', 'dau'], ['call', 'gon']],
      cham: [{ goc: 't3.c1', at: 'sao', d: [0, 0.3, 0], tu: 1, den: 4 }, { goc: 't3.c2', at: [B - 1.95, 0.1, -2.8], tu: 6 }, { goc: 't3.c3', at: 'com', d: [0, 0.42, 0], tu: 3 }],
      beats: [
        { goc: 't3.l1', do: [im('com', [B + 0.6, 1.8]), im('ti', [B + 1, 1.8], 'gasp'), im('lichnho', [B + 0.6, 2]), im('sao', [B + 1, 1.8])] },
        { goc: 't3.l2', focus: chan(B + 0.95, 3.5, { yaw: 3 }), do: [noi('lichnho', [B + 0.9, 2.2], 'holdShow'), ...sau(2400, noi('lichnho', [B + 0.2, 1.5], 'pointAt')), ...sau(4300, noi('lichnho', [B + 0.9, 2.2])), im('com', 'lichnho'), im('ti', [B + 0.8, 0.8])] },
        { goc: 't3.l3', focus: chan(B + 1.4, 3.2, { yaw: -2 }), do: [['walk', 'com', [B + 1.42, -0.26], [B + 1.2, 2.2], 1.1], ...sau(700, noi('com', [B + 1.2, 2.2], 'cheer')), ...sau(2300, noi('com', [B + 1.2, 2.2], 'holdShow')), im('ti', 'com'), im('lichnho', 'com')] },
        { goc: 't3.l4', focus: chan(B + 1.5, 3.3, { yaw: 2, pitch: 2 }), do: [noi('sao', [B + 1.7, 2.2], 'cheer'), ...sau(1900, noi('sao', [B + 1.5, 2.2], 'clap')), im('com', [B + 1.8, 1.4]), im('ti', [B + 1.6, 1.4]), im('lichnho', [B + 1.2, 1.8]), ['emit', 'sparkle', [B + 0.8, 2.0, -2.0], { ms: 3800, rate: 16, area: [3.2, 1.0, 0.3], co: 0.9 }]] },
        { goc: 't3.l5', focus: chan(B + 1.65, 3.3, { yaw: -5 }), do: [['walk', 'com', [B + 1.38, -0.64], 'ti', 1.1], noi('ti', [B + 1.8, 2.2]), ...sau(1600, noi('ti', [B + 1.2, 1.2])), im('lichnho', [B + 1.6, 0.9]), im('sao', [B + 1.9, 2])] },
        { goc: 't3.l6', focus: chan(B + 0.1, 6.2, { yaw: 2, pitch: 6, zt: -1.9 }), do: [noi('lichnho', [B - 0.4, 0.9], 'pointAt'), ...sau(2100, noi('lichnho', [B + 0.5, 2.2])), im('com', [B + 0.2, 1.0]), im('ti', [B + 0.6, 1.0]), ['put', 'dau', DI[0], [0, 0, 0], 0, 0], ['show', 'dau'], ['size', 'dau', 1.35, 500, 0.1]],
          interactive: { type: 'path', hint: '💧 Dắt giọt nước chảy xuống lòng chảo', prop: 'dau', path: DI, focus: khung(B + 0.1, 1.32, -5.6, 12.6, 6, 0, 0.03), size: 96, tol: 84, grab: [0, 0.2, 0], onK: suoiMoc, during: [['emit', 'drops', 'dau', { n: 4, co: 1.3 }]], duringMs: 240, settleMs: 1900,
            onDone: [['emit', 'splash', [B - 1.85, -0.2, -3.2], { n: 26, area: [0.2, 0.02, 0.1], co: 1.3 }], ['hide', 'dau'], ...suoiHien(), ['call', 'ho', -0.34, 1500], ...suoiBan(), im('com', [B + 0.7, 2.2], 'cheer'), im('ti', [B + 1.3, 2.2], 'clap'), im('sao', [B + 1.2, 2], 'cheer')] } },
        { goc: 't3.l7', focus: chan(B - 0.1, 4.9, { yaw: -5, pitch: 9, zt: -1.3 }), do: [['hide', 'dau'], ...suoiHien(), ...suoiBan(), ['call', 'ho', -0.34, 0], ['call', 'ho', -0.02, 3600], noi('com', [B + 0.9, 2.2], 'gasp'), ...sau(1800, noi('com', [B - 0.1, 1.0], 'pointAt')), im('ti', [B + 0.5, 1.1], 'clap'), im('lichnho', [B + 0.1, 1.3])] },
      ] },
    // ═════ trang 4 · đại dương đầu tiên
    { zone: 'c', light: 'mua', title: 'Đại dương đầu tiên', travelMs: 5200,
      camera: chan(C + 0.1, 8.0, { pitch: 8, zt: -2.6 }), close: chan(C - 1.1, 3.8),
      leave: [...bongThu(CO), ['call', 'giot']],
      startActors: { com: { x: C - 1.45, z: -0.64, yaw: 10 }, ti: { x: C - 2.22, z: -0.34, yaw: 16 }, lichnho: { x: C - 0.66, z: -0.34, yaw: -8 }, sao: { x: C - 0.95, y: 1.46, z: -0.8, yaw: -6 } },
      setup: [...bongDat(...BC1, CO), ['call', 'giot', ...BC1], ...mayDat('mc', MC, C), ...mua(C, 1), ['call', 'ho', -0.02], ...suoiHien(), ['call', 'gon'], ['call', 'bien', -2.75], ['call', 'man', 0], ['call', 'song', 0], ...THAC.map((s) => ['hide', s]), ['hide', 'damuoi'], ...muoiAn()],
      cham: [{ goc: 't4.c1', at: [C + 1.6, 0.2, -6], tu: 3 }, { goc: 't4.c2', at: 'ti', d: [0, 0.42, 0], tu: 6 }, { goc: 't4.c3', at: 'lichnho', d: [0, 0.42, 0], tu: 4 }],
      beats: [
        { goc: 't4.l1', do: [im('com', [C - 0.6, 1.6]), im('ti', [C - 1.2, 1.6], 'gasp'), im('lichnho', [C - 0.4, 1.8]), im('sao', [C, 1.6]), ...thacChay(500), ['call', 'bien', DAY[0], 4200]] },
        { goc: 't4.l2', focus: chan(C + 0.4, 9.4, { pitch: 13, zt: -3.6 }), do: [...thacDat(), ['call', 'bien', DAY[0], 0], ['call', 'bien', DAY[1], 1500], ...sau(1700, ['call', 'bien', DAY[2], 1400]), ...sau(3300, ['call', 'bien', DAY[3], 1900]), ...sau(2600, ['light', 'troi', 3200], ...tanh(), ['call', 'giot'], ...mayTan('mc', MC, C)), ...sau(4800, ['call', 'song', 0.8, 900]), ...sau(5200, im('com', [C - 0.9, 2.2], 'cheer'), im('ti', [C - 1.6, 2.2], 'cheer'), im('sao', [C - 0.5, 2.2], 'cheer'))] },
        { goc: 't4.l3', focus: chan(C - 0.35, 4.6, { yaw: 3, pitch: 5, zt: -1.1 }), do: [['light', 'troi', 0], ...tanh(), ['call', 'giot'], ...mayMat('mc', MC), ['call', 'bien', DAY[3], 0], ['call', 'song', 0.8, 0], noi('lichnho', [C - 0.5, 2.2], 'holdShow'), ...sau(2100, noi('lichnho', [C + 0.3, 1.2], 'pointAt')), im('com', 'lichnho'), im('ti', 'lichnho'), im('sao', [C - 0.5, 1.9])] },
        { goc: 't4.l4', focus: chan(C - 0.6, 5.0, { yaw: -3, pitch: 4, zt: -1.2 }), do: [['walk', 'com', [C - 1.15, -0.72], [C - 0.9, 2.2], 1.1], ...sau(500, noi('com', [C - 0.9, 2.2], 'gasp')), ...sau(2400, noi('com', 'lichnho', 'cheer')), im('lichnho', 'com'), im('ti', [C - 1.1, 1.2]), ['emit', 'sparkle', [C + 1.2, 0.1, -5.5], { ms: 3600, rate: 10, area: [4, 0.1, 2], co: 1.1 }]] },
        { goc: 't4.l5', focus: chan(C - 1.5, 3.3, { yaw: 6 }), do: [noi('ti', [C - 1.7, 2.2], 'wave'), ...sau(1700, noi('ti', [C - 1.1, 0.9])), ['walk', 'com', [C - 1.47, -0.66], 'ti', 1.1], im('lichnho', [C - 1.7, 0.9]), im('sao', [C - 1.1, 2])] },
        { goc: 't4.l6', focus: chan(C - 1.25, 3.7, { yaw: 2 }), do: [noi('lichnho', [C - 0.9, 2.2], 'wave'), ...sau(1700, noi('lichnho', [C - 1.5, 1.3], 'holdShow')), im('ti', [C - 1.3, 1.1]), im('com', 'lichnho'), ['glow', 'bong', 0.35, 700, 0, '#9fe6ff'], ...sau(1700, ['glow', 'bong', 0, 900, 0.35, '#9fe6ff'])] },
        { goc: 't4.l7', focus: chan(C + 0.25, 5.6, { yaw: 2, pitch: 5, zt: -1.6 }), do: [['call', 'song', 1.35, 900], noi('sao', [C - 0.6, 2.2], 'cheer'), ['fly', 'sao', [C - 0.35, 1.5, -0.7], [C - 0.1, 2.2], 0.8], im('com', [C - 0.5, 1.9], 'clap'), im('ti', [C - 1.2, 1.9]), im('lichnho', [C - 0.3, 1.9]), ['emit', 'splash', [C + 1.0, -0.15, -3.2], { ms: 3800, rate: 30, area: [3.4, 0.05, 0.1], co: 1.1 }]] },
      ] },
    // ═════ trang 5 · muối từ đá theo nước về biển
    { zone: 'c', light: 'nang', title: 'Biển mặn dần', travelMs: 1700,
      camera: chan(C - 0.1, 6.6, { pitch: 7, zt: -1.7 }), close: chan(C + 1.2, 3.7),
      leave: bongThu(CO),
      startActors: { com: { x: C + 1.18, z: -0.66, yaw: -8 }, ti: { x: C + 2.02, z: -0.34, yaw: -14 }, lichnho: { x: C + 0.44, z: -0.36, yaw: 8 }, sao: { x: C + 1.72, y: 1.44, z: -0.78, yaw: -10 } },
      setup: [...bongDat(...BC2, CO), ['call', 'giot'], ...tanh(), ...mayMat('mc', MC), ...thacDat(), ['call', 'bien', DAY[3]], ['call', 'song', 0.8], ['call', 'man', 0], ['call', 'demlai'], ['call', 'gon'], ['show', 'damuoi'], ['size', 'damuoi', 1, 0], ...muoiDat(), ['hide', 'rai/r1'], ['hide', 'rai/r2'], ['hide', 'rai/r3'], ['hide', 'may4'], ...catVo(), ['hide', 'bando'], ['hide', 'tem']],
      cham: [{ goc: 't5.c1', at: 'damuoi', d: [0, 0.45, 0.2], tu: 1, den: 6 }, { goc: 't5.c2', at: [C + 0.2, 0.0, -5.5], tu: 3, den: 6 }, { goc: 't5.c3', at: 'com', d: [0, 0.42, 0], tu: 3, den: 6 }],
      beats: [
        { goc: 't5.l1', do: [noi('lichnho', [C - 0.3, 1.2], 'pointAt'), ...sau(2400, noi('lichnho', [C + 0.3, 2.2], 'holdShow')), im('com', [C + 0.1, 1.2]), im('ti', [C + 0.6, 1.2]), im('sao', [C + 0.6, 1.6]), ['show', 'may4'], ['size', 'may4', 1, 800, 0.05], ...sau(700, ['emit', 'rain', [DM[0], 1.55, DM[2] + 0.05], { ms: 3600, rate: 46, area: [0.5, 0.1, 0.25], co: 0.85 }], ['emit', 'drops', [DM[0], 0.62, DM[2] + 0.1], { ms: 3600, rate: 18, area: [0.45, 0.02, 0.2], co: 0.8 }]),
          ...[1, 2, 3].flatMap((k) => sau(1300 + (k - 1) * 700, ['show', `rai/r${k}`], ['size', `rai/r${k}`, [1, 1, 1], 700, [0.6, 0.05, 0.6]])), ...sau(2700, ['emit', 'motes', [DM[0] + 0.9, 0.12, DM[2] + 0.1], { ms: 3000, rate: 16, area: [0.6, 0.03, 0.3], co: 2.4 }])] },
        { goc: 't5.l2', focus: chan(C - 0.35, 5.0, { yaw: 3, pitch: 7, zt: -1.3 }), do: [...raiDat(), ['size', 'may4', 1, 0], ['hide', 'may4'], noi('lichnho', [C - 0.3, 1.0], 'pointAt'), ...sau(2400, noi('lichnho', [C + 0.3, 2.2])), im('com', [C, 1.0]), im('ti', [C + 0.5, 1.0])],
          interactive: { type: 'drag', hint: '🧂 Kéo hạt muối trên đá xuống biển', focus: khung(C - 1.45, 0.16, -2.3, 4.5, 15, 2, 0.05), settleMs: 1500,
            items: MUOI.map((_, i) => ({ prop: `hm${i + 1}`, to: [C + TAN[i][0], -0.2, TAN[i][1]], size: 66, goalSize: 56, grab: [0, 0.07, 0], do: [['call', 'tanmuoi', i + 1]] })),
            onDone: [...MUOI.map((_, i) => ['hide', `hm${i + 1}`]), ['call', 'man', 1, 600], ['emit', 'sparkle', [C, 0.1, -4.5], { n: 24, area: [3, 0.1, 1.2], co: 1.2 }], im('com', [C + 0.8, 2.2], 'cheer'), im('ti', [C + 1.4, 2.2], 'clap'), im('sao', [C + 1.2, 2], 'cheer')] } },
        { goc: 't5.l3', focus: chan(C + 1.05, 3.1, { yaw: -3 }), do: [...muoiAn(), ['call', 'gon'], ['call', 'man', 1, 0], ['walk', 'com', [C + 1.20, -0.26], [C + 1.0, 2.2], 1.1], ...sau(600, noi('com', [C + 1.0, 2.2], 'cheer')), ...sau(2300, noi('com', [C + 1.5, 1.6], 'holdShow')), im('ti', 'com'), im('lichnho', 'com')] },
        { goc: 't5.l4', focus: chan(C + 1.5, 3.3, { yaw: -5 }), do: [noi('ti', [C + 1.6, 2.2], 'gasp'), ...sau(1700, noi('ti', [C + 1.5, 2.2], 'clap')), im('lichnho', [C + 1.5, 1.0]), im('com', [C + 1.8, 0.8])] },
        { goc: 't5.l5', focus: chan(C + 0.5, 5.0, { yaw: 3, pitch: 4, zt: -1.3 }), do: [['walk', 'com', [C + 1.18, -0.66], [C + 1.0, 2], 1.1], ['call', 'song', 1.2, 700], noi('sao', [C + 1.3, 2.2], 'cheer'), ['fly', 'sao', [C + 0.82, 1.5, -0.72], [C + 0.6, 2.2], 0.7], im('ti', [C + 0.8, 1.8]), im('lichnho', [C + 0.4, 2]), ['emit', 'sparkle', [C - 0.6, 0.2, -5], { ms: 3600, rate: 14, area: [3.6, 0.2, 1.6], co: 1.1 }]] },
        { goc: 't5.l6', focus: chan(C + 1.0, 3.4, { yaw: 1, pitch: 2 }), do: [noi('sao', [C + 0.9, 2.2], 'wave'), ...sau(1900, noi('sao', [C + 0.9, 2.2], 'cheer')), im('com', [C + 1.5, 1.3]), im('ti', [C + 1.5, 1.2]), im('lichnho', [C + 1.1, 1.3])] },
        { goc: 't5.l7', focus: chan(C + 0.75, 3.7, { yaw: 3 }), do: [['fly', 'sao', [C + 1.72, 1.44, -0.78], [C + 1.2, 2], 0.8], noi('lichnho', [C + 0.6, 2.2], 'holdShow'), ...sau(2100, noi('lichnho', [C - 0.3, 1.2], 'pointAt')), im('com', 'lichnho'), im('ti', [C + 0.9, 1.1])] },
        { goc: 't5.l8', focus: khung(C + 1.95, 0.76, -0.3, 2.15, 11, -5), do: [...ghiVo([C + 1.9, 2.2], 0), im('com', [C + 1.7, 1.0]), im('lichnho', [C + 1.4, 1.0]), im('sao', [C + 1.8, 2])] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: chan(C + 1.1, 4.2, { zt: -0.8 }), do: [...catVo(), im('com', [C + 1.1, 2.2], 'clap'), im('ti', [C + 1.7, 2.2]), im('lichnho', [C + 0.7, 2.2])], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: chan(C + 0.45, 4.2, { pitch: 3, zt: -0.4 }), do: [...banDo(5, [C - 0.78, 0.36, 0.30], { k: 0.95, yaw: 7 }), ...sau(900, im('com', [C + 0.6, 1.9], 'cheer')), im('ti', [C + 1.3, 2.2], 'clap'), im('lichnho', [C - 0.1, 1.6]), ['fly', 'sao', [C + 1.35, 1.5, -0.75], [C + 0.6, 2.2], 1.2]] },
      ] },
  ],
};
