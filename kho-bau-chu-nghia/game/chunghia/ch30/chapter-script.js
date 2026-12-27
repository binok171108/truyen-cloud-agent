// Chương 30 · Có Chí Thì Nên (chương kết).  a: Phòng Cốm đêm cuối, chỗ treo bảng vàng (x -12) · b: hiên đọc sách với Ba (x 0) · c: Hội Thơ ở sân đình (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, X = C + 1.05, f = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
// sách nằm trên bàn: gốc ở mép sau, góc âm = mép trước (gáy) nhấc lên
const BK = [A + 1.05, 0.470, -1.70], nhac = (g, ms = 0, tu) => ['turn', 'sachnam', [g, 0, 0], ms, ...(tu !== undefined ? [[tu, 0, 0]] : [])], DUOI = [A + 1.17, 0.505, -1.155], RHAT = [0, 0, -82];
const TREO = 'chotreo', O = [-0.52, 0, 0.52], G = ['d1', 'd2', 'd3'], DUNG = ['d11', 'd20', 'd32'], VAO = (g) => ({ at: 'bang', d: [O[g], 0, 0.034] });
const SAO1 = { x: A + 0.62, y: 0.98, z: -2.25, yaw: 12 }, BUT1 = { x: A + 2.52, y: 0.78, z: -2.05, yaw: -22 }, MOT = { x: A + 1.86, z: -1.46, yaw: -8 };
const TI2 = { x: A - 1.85, z: -1.28, yaw: 26 }, EN2 = { x: A - 2.54, z: -1.14, yaw: 34 }, COM2 = { x: A + 0.50, z: -2.16, yaw: -12 }, SAO2 = { x: A - 1.72, y: 1.42, z: -2.45, yaw: 18 }, BUT2 = { x: A + 1.42, y: 1.12, z: -2.42, yaw: -18 };
const bangDaTreo = [['hide', 'bangke'], ['show', 'bang'], ['size', 'bang', 1, 0], ['put', 'bang', TREO, [0, 0, 0], 0, 0]];
const chuDaVao = [...bangDaTreo, ...G.flatMap((g) => [0, 1, 2].map((k) => ['hide', `${g}${k}`])), ...DUNG.flatMap((d, g) => [['show', d], ['size', d, 1, 0], ['put', d, VAO(g), [0, 0, 0], 0, 0]])];
const danhHieu = [...bangDaTreo, ...G.flatMap((g) => [0, 1, 2].map((k) => ['hide', `${g}${k}`])), ['hide', 'bang/o1'], ['hide', 'bang/o2'], ['hide', 'bang/o3'], ['show', 'bang/vang'], ['size', 'bang/vang', 1, 0], ['glow', 'bang/nen', 0.32, 0]];
const HATTREN = [A + 1.05, 0.93, -1.22];
const DEM = { tint: [0.92, 0.85, 0.98], sun: '#ffe6c8', k: 1.04, ambient: [0.25, 0.22, 0.29], sky: ['#2b4098', '#3d57b2', '#5a72c8', '#8a8cd6', '#c4a6d6'] };
const DU = { ...DEM, clear: [0.36, 0.42, 0.72], exposure: 1.02, dir: [-4, 7.4, 8.6], fog: '#8c9ccc', glow: 1, cloud: ['#aebce6', '#5a70b0', 0.6], stars: 1, orb: 1 };
const base = trang5(SACH, {
  zone: 'c', x: X, light: 'hoitho', title: 'Hội Thơ', travelMs: 5400,
  sao: { x: -1.38, y: 1.46, z: -1.95 }, com: { x: -1.07, z: -0.86, yaw: 40 },
  ban: { mot: { x: 0.95, z: -1.12, yaw: 4 }, ba: { x: -1.80, z: -1.88, yaw: 18 }, me: { x: -2.48, z: -1.76, yaw: 24 }, ti: { x: 3.02, z: -1.46, yaw: -26 }, en: { x: 3.62, z: -1.12, yaw: -32 }, may: { x: -3.16, z: -1.02, yaw: 32 }, na: { x: 4.28, z: -1.46, yaw: -34 } },
  camera: { target: [X - 0.05, 1.30, -1.1], pitch: 3, dist: 6.2 },
  extra: { l1: [['pose', 'ti', 'cheer', [X + 1.6, 2]], ['pose', 'may', 'clap', [X - 1.8, 2]], ['emit', 'petals', [X - 3.4, 2.7, -2.4], { ms: 9000, rate: 3, area: [1.2, 0.2, 0.3] }]], l2: [['pose', 'mot', 'cheer', [X + 0.4, 1.5]]] },
});
const L4 = base.beats[3], laSang = (t0) => [1, 2].flatMap((k) => [['delay', t0 + k * 260, ['glow', `lasang/la${k}`, 0.85, 700, 0]], ['delay', t0 + k * 260, ['emit', 'sparkle', { at: 'lasang', d: [0, 0, 0.05] }, { n: 22, area: [k === 1 ? 3.4 : 1.1, 0.12, 0.05] }]]]);
L4.interactive.onDone.push(['delay', 1700, ['glow', 'la/lacu', 0.55, 1000, 0]], ['delay', 1700, ['glow', 'la/lamoi', 0.55, 1000, 0]], ['delay', 1900, ['emit', 'light', { at: 'chau', d: [0, 0.95, 0.1] }, { n: 30, area: [0.4, 0.35, 0.2] }]], ['delay', 3100, ['focus', { target: [X + 0.05, 1.42, -1.1], yaw: 0, pitch: 3, dist: 6.0, fov: 41 }]], ...laSang(3500));
const cayLa = [['size', 'la/lamoi', 1, 0], ['glow', 'la/lacu', 0.5, 0], ['glow', 'la/lamoi', 0.5, 0], ['glow', 'lasang/la1', 0.85, 0], ['glow', 'lasang/la2', 0.85, 0], ['hide', 'hat']];
const DUNGSACH = { at: 'giasach', d: [0.03, -0.392, 0.215] }, RDUNG = [-15, 20, 0];
const gap = [['hide', 'sachbia'], ['hide', 'trang'], ['show', 'sachdung'], ['size', 'sachdung', 1, 0], ['put', 'sachdung', DUNGSACH, RDUNG, 0, 0]], BAY = { at: 'giasach', d: [-0.05, -0.36, 0.50] }, RBAY = [0, 50, 0], lanh = [...gap, ['hide', 'sachdung/rach'], ['show', 'sachdung/lanh'], ['size', 'sachdung/lanh', 1, 0]];
const denSang = [1, 2, 3].map((k) => ['glow', `long${k}`, 0.30, 0]);
base.beats.splice(4, 3,
  { goc: 't5.l5', focus: f(X + 0.56, 0.72, -1.2, 2.12, 0, 7), do: [...cayLa, ['walk', 'com', [X - 1.50, -0.74], [X - 0.6, 0.6], 1.6], ['walk', 'baccu', [X + 2.42, -0.98], [X + 1.4, 0.4], 1.6],
    // sách khép lại: thấy gáy rách, ánh vàng chạy qua, gáy lành
    ['size', 'sachbia', [0.45, 1, 1], 420, 1], ['size', 'trang', [0.45, 1, 1], 420, 1], ['delay', 430, ['hide', 'sachbia']], ['delay', 430, ['hide', 'trang']], ['put', 'sachdung', BAY, RBAY, 0, 0], ['hide', 'sachdung/lanh'], ['show', 'sachdung/rach'], ['delay', 400, ['show', 'sachdung']], ['delay', 400, ['size', 'sachdung', 1, 380, 0.6]],
    ['delay', 1000, ['emit', 'light', { at: 'sachdung', d: [-0.20, 0.4, 0.26] }, { ms: 1100, rate: 26, area: [0.05, 0.3, 0.05] }]], ['delay', 1200, ['glow', 'sachdung/rach', 0.8, 700, 0]], ['delay', 1950, ['hide', 'sachdung/rach']], ['delay', 1950, ['show', 'sachdung/lanh']], ['delay', 1950, ['size', 'sachdung/lanh', 1, 350, 1.12]], ['delay', 1960, ['glow', 'sachdung/lanh', 0, 1100, 0.8]], ['delay', 1960, ['fx', { at: 'sachdung', d: [-0.20, 0.42, 0.30] }]],
    ['pose', 'mot', 'gasp', [X + 0.5, 1], true], ['delay', 1900, ['pose', 'mot', 'cheer', [X + 0.9, 2], true]], ['delay', 3300, ['put', 'sachdung', DUNGSACH, RDUNG, 1000, 0.08]], ['delay', 3600, ['pose', 'mot', 'wave', [X + 0.9, 2], true]]] },
  { goc: 't5.l6', focus: f(X + 1.95, 0.78, -1.15, 2.7, 3, 5), do: [...cayLa, ...lanh, ['walk', 'com', [X - 1.07, -0.86], [X - 0.4, 1.4], 1.4], ['fly', 'sao', [X - 3.0, 1.50, -1.85], [X - 1.5, 1]], ['pose', 'baccu', 'cheer', [X + 1.4, 2.0], true], ['delay', 1900, ['pose', 'baccu', 'clap', [X + 1.2, 2.0], true]], ['pose', 'ti', 'cheer', [X + 1.8, 2]], ['pose', 'en', 'clap', [X + 2, 2]], ['pose', 'mot', 'idle', [X + 1.2, 1.5]]],
    interactive: { type: 'tap', hint: '🏮 Chạm thắp ba chiếc đèn lồng', doneText: '✨ Hội Thơ sáng rực!', focus: { target: [X + 0.05, 1.30, -1.2], yaw: 0, pitch: 3, dist: 4.9, fov: 41 },
      targets: [1, 2, 3].map((k) => ({ at: { at: `long${k}`, d: [0, -0.33, 0.1] }, size: 74, do: [['glow', `long${k}`, 0.30, 500, 0], ['turn', `long${k}`, [0, 0, 6], 260], ['delay', 280, ['turn', `long${k}`, [0, 0, 0], 700, [0, 0, 6]]], ['emit', 'sparkle', { at: `long${k}`, d: [0, -0.33, 0.2] }, { n: 16, area: [0.2, 0.2, 0.05] }], ['fx', { at: `long${k}`, d: [0, -0.33, 0.2] }]] })),
      onDone: [['pose', 'com', 'cheer', [X - 0.5, 2]], ['pose', 'may', 'cheer', [X - 2.4, 2]], ['pose', 'na', 'cheer', [X + 3, 2]], ['emit', 'confetti', [X, 2.7, -1.6], { n: 40, area: [2.4, 0.2, 0.3] }]] } },
  { goc: 't5.l7', focus: f(X - 1.66, 0.74, -1.2, 2.75, 3, 5), do: [...cayLa, ...lanh, ...denSang, ['walk', 'baccu', [X + 1.95, -0.98], [X + 1.2, 1.2], 1.4], ['pose', 'ba', 'holdShow', [X - 1.3, 1.6], true], ['delay', 2200, ['pose', 'ba', 'wave', [X - 1.2, 1.6], true]], ['pose', 'me', 'clap', [X - 1.7, 1.6]], ['pose', 'com', 'idle', [X - 1.5, 1.4]], ['delay', 700, ['emit', 'hearts', { at: 'com', d: [-0.2, 0.55, 0] }, { ms: 2200, rate: 4, area: [0.4, 0.1, 0.1] }]]] },
  { goc: 't5.l8', focus: f(X - 1.30, 0.64, -1.0, 2.25, 0, 5), do: [...cayLa, ...lanh, ...denSang, ['pose', 'com', 'holdShow', [X - 0.9, 2.4], true], ['delay', 1700, ['pose', 'com', 'cheer', [X - 0.9, 2.4], true]], ['pose', 'ba', 'clap', [X - 1.3, 1.6]], ['pose', 'me', 'cheer', [X - 1.7, 1.8]]] });
const toanCanh = { target: [X + 0.05, 1.42, -1.1], yaw: 0, pitch: 3, dist: 6.0, fov: 41 }, reo = ['ti', 'en', 'may', 'na', 'me'].map((id, i) => ['pose', id, i % 2 ? 'clap' : 'cheer', [X + (i < 2 || i === 3 ? 1.8 : -1.8), 3]]);
const phao = (n) => Array.from({ length: n }, (_, i) => ['delay', 300 + i * 620, ['emit', 'confetti', [X + [-2.6, 2.3, -0.6, 3.4, -3.6, 0.9][i % 6], 3.0 + (i % 3) * 0.35, -3.0], { n: 22, area: [0.35, 0.3, 0.1] }]]);
const quiz = base.beats[8], ket = base.beats[9];
quiz.focus = { ...toanCanh, target: [X + 0.05, 1.24, -1.1], dist: 5.6 }; quiz.do = [...cayLa, ...lanh, ...denSang, ['pose', 'com', 'cheer', [X - 0.65, 3]], ['pose', 'baccu', 'wave', [X + 0.75, 3]], ['pose', 'ba', 'idle', [X - 1.4, 3]], ...reo.slice(0, 3)];
ket.focus = toanCanh; ket.do = [['hide', 'cay/nu'], ...cayLa, ...lanh, ...denSang, ['pose', 'com', 'cheer', [X - 0.45, 3]], ['pose', 'baccu', 'cheer', [X + 0.85, 3]], ['pose', 'ba', 'clap', [X - 1.4, 3]], ['pose', 'mot', 'cheer', [X + 0.9, 3]], ...reo, ['pose', 'sao', 'cheer', [X - 1.6, 3]], ['pose', 'butlong', 'cheer', [X - 0.6, 3]], ['emit', 'confetti', [X, 2.9, -1.4], { n: 60, area: [2.8, 0.2, 0.4] }], ['delay', 1800, ['emit', 'confetti', [X, 2.9, -1.4], { n: 50, area: [2.8, 0.2, 0.4] }]], ...phao(6)];
base.cham = [{ goc: 't5.c1', at: 'butlong', d: [0, 0.42, 0], tu: 4 }, { goc: 't5.c2', at: 'mot', d: [0, 0.28, 0], tu: 5 }, { goc: 't5.c3', at: 'me', d: [0, 0.62, 0], tu: 6 }];
export const CHAPTER_SCRIPT = {
  n: 30, id: 'chunghia-ch30', v: 1, icon: '🏮',
  cast: ['ti', 'en', 'mot', 'ba', 'me', 'may', 'na'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    hat: { at: DUOI, rot: RHAT, hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    sachnam: { zone: 'a', at: BK, rot: [0, 0, 0], off: ['lanh'] },
    bang: { zone: 'a', at: TREO, off: ['vang'], hidden: true }, bangke: { zone: 'a', at: { at: TREO, d: [0, 0.04, -0.02] } },
    ...Object.fromEntries(G.flatMap((g) => [0, 1, 2].map((k) => [`${g}${k}`, { zone: 'a', at: { at: 'kebang', d: [(k - 1) * 0.56, 0.112, 0] }, rot: [-8, 0, 0], hidden: true }]))),
    sachmo: { zone: 'b', at: { at: 'banb', d: [-0.04, 0, 0.05] }, rot: [0, 3, 0] }, dauten: { zone: 'b', at: { at: 'banb', d: [-0.47, 0.002, 0.12] }, rot: [0, 24, 0] },
    lasang: { zone: 'c', at: 'daylA' }, ...Object.fromEntries([1, 2, 3].map((k) => [`long${k}`, { zone: 'c', model: 'long', at: { at: 'dayden', d: [(k - 2) * 1.12 + 0.1, 0, 0] } }])),
    sachdung: { zone: 'c', at: DUNGSACH, rot: RDUNG, hidden: true, off: ['lanh'] },
  },
  dress: [], moods: { night: DEM, hoitho: { ...DU, tint: [0.84, 0.77, 0.97], k: 1.0, ambient: [0.22, 0.19, 0.29], sky: ['#1f3288', '#30499f', '#4c62ba', '#787ccd', '#b698d6'] }, sangdem: { ...DU, tint: [1.0, 0.92, 0.94], k: 1.12, ambient: [0.30, 0.25, 0.27] } },
  scenes: [
    { zone: 'a', light: 'dusk', title: 'Phòng Cốm, đêm cuối',
      camera: { target: [A, 1.16, -1.2], yaw: 0, pitch: 3, dist: 5.9, fov: 41 }, close: f(A + 0.5, 0.86, -1.4, 3.4),
      startActors: { com: { x: A + 0.24, z: -1.16, yaw: 50 }, mot: MOT, sao: SAO1, butlong: BUT1, ti: { x: A - 1.98, z: -0.78, yaw: 70 }, en: { x: A - 2.72, z: -0.92, yaw: 80 } },
      setup: [['hide', 'bang'], ['size', 'hat', 1, 0], ['show', 'bangke'], ['size', 'bangke', 1, 0], ['put', 'hat', DUOI, RHAT, 0, 0], nhac(-8)],
      cham: [{ goc: 't1.c1', at: 'mot', d: [0, 0.28, 0], tu: 3 }, { goc: 't1.c2', at: 'sao', d: [0, 0.3, 0], tu: 2 }],
      beats: [
        { goc: 't1.l1', do: [nhac(0), ['show', 'hat'], ['put', 'hat', [A + 1.75, 2.15, -0.9], [0, 0, 0], 0, 0], ['size', 'hat', 2.4, 0], ['delay', 900, ['size', 'hat', 1, 1300, 2.4]], ['delay', 300, ['put', 'hat', [A + 1.17, 0.56, -1.05], [0, 0, -40], 2000, 0.3]], ['delay', 300, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2150, nhac(-20, 260, 0)], ['delay', 2380, ['put', 'hat', DUOI, RHAT, 340, 0]], ['delay', 2720, nhac(-8, 300, -20)], ['delay', 2750, ['fx', DUOI]], ['pose', 'com', 'gasp', [A + 1.1, -0.6]], ['delay', 2300, ['pose', 'mot', 'gasp', [A + 1.2, -0.6]]], ['delay', 900, ['walk', 'ti', [A - 0.62, -1.34], [A + 0.1, 0.4], 2.6, 'cheer']], ['delay', 1000, ['walk', 'en', [A - 1.32, -0.98], [A - 0.5, 0.6], 2.6, 'cheer']]] },
        { goc: 't1.l2', focus: f(A - 0.45, 0.70, -1.25, 2.6, 3, 5), do: [['size', 'hat', 1, 0], ['walk', 'ti', [A - 0.62, -1.34], [A - 0.2, 0.6], 2.6], ['walk', 'en', [A - 1.32, -0.98], [A - 0.5, 0.6], 2.6], ['delay', 350, ['pose', 'ti', 'cheer', [A - 0.2, 0.8], true]], ['delay', 1700, ['pose', 'ti', 'wave', [A - 0.1, 0.8], true]], ['delay', 200, ['pose', 'com', 'idle', [A - 0.4, 0.4]]], ['delay', 600, ['emit', 'confetti', [A - 0.7, 1.55, -0.9], { n: 22, area: [0.7, 0.1, 0.2] }]]] },
        { goc: 't1.l3', focus: f(A - 0.72, 0.88, -1.25, 3.0, 2, 4), do: [['pose', 'en', 'holdShow', [A - 0.8, 1.0], true], ['delay', 1600, ['pose', 'en', 'cheer', [A - 0.8, 1.0], true]], ['pose', 'ti', 'clap', [A - 0.5, 0.9]], ['pose', 'com', 'idle', [A - 0.3, 0.6]]] },
        { goc: 't1.l4', focus: f(A + 1.20, 0.72, -1.4, 2.05, -3, 8), do: [['pose', 'mot', 'reachTouch', [A + 1.0, -0.2], true], ['delay', 1500, ['pose', 'mot', 'holdShow', [A + 1.0, 0.2], true]], ['glow', 'sachnam/rach', 0.25, 900, 0], ['delay', 1800, ['glow', 'sachnam/rach', 0, 900, 0.25]], ['pose', 'com', 'idle', [A + 1.2, -0.7]]] },
        { goc: 't1.l5', focus: f(A + 0.95, 0.88, -1.5, 2.5, 0, 7), do: [['fly', 'sao', [A + 0.80, 0.74, -1.98], [A + 1.0, 0.6]], ['delay', 500, ['pose', 'sao', 'pointAt', [A + 1.1, -0.6], true]], ['glow', 'hat', 0.8, 800, 0], ['delay', 500, ['emit', 'sparkle', 'hat', { ms: 1800, rate: 9, area: [0.08, 0.03, 0.03] }]], ['pose', 'mot', 'gasp', [A + 1.2, 0]]],
          interactive: { type: 'tap', hint: '👆 Chạm sách, xem hạt nằm đâu', doneText: '🌟 Hạt cuối cùng đây rồi!', focus: f(A + 1.12, 0.62, -1.35, 1.9, 0, 11),
            targets: [{ at: { at: 'ban', d: [-0.30, 0.13, 0.20] }, times: 2, size: 120, each: [nhac(-24, 260, -8), ['delay', 620, nhac(-8, 360, -24)], ['emit', 'light', DUOI, { n: 8, area: [0.12, 0.03, 0.03] }]] }], onDone: [['pose', 'com', 'cheer', [A + 0.6, 1.2]]] } },
        { goc: 't1.l6', focus: f(A + 1.02, 0.76, -1.35, 2.3, 0, 6), do: [nhac(-8), ['fly', 'sao', [SAO1.x, SAO1.y, SAO1.z], [A + 0.9, 1]], ['pose', 'com', 'holdShow', [A + 1.2, 0.2], true], ['delay', 1300, ['pose', 'com', 'cheer', [A + 0.9, 0.9], true]], ['pose', 'mot', 'cheer', [A + 1.1, 0.2]], ['delay', 500, ['emit', 'hearts', [A + 1.1, 1.0, -1.1], { ms: 1800, rate: 5, area: [0.5, 0.1, 0.1] }]]] },
      ] },
    { zone: 'a', light: 'night', title: 'Bảng vàng',
      camera: { target: [A - 0.45, 0.85, -1.5], yaw: 0, pitch: 3, dist: 3.95, fov: 41 }, close: f(A - 0.5, 1.12, -1.9, 3.3, 0, 4), travelMs: 1800,
      startActors: { ti: TI2, en: EN2, com: COM2, mot: MOT, sao: SAO2, butlong: BUT2 },
      setup: [['size', 'bangke', 0.02, 420, 1], ['delay', 430, ['hide', 'bangke']], ['put', 'hat', DUOI, RHAT, 0, 0], nhac(-8)],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 3 }, { goc: 't2.c2', at: 'ti', d: [0, 0.42, 0], tu: 1, den: 2 }],
      beats: [
        { goc: 't2.l1', do: [['hide', 'bangke'], ['show', 'bang'], ['put', 'bang', { at: TREO, d: [0, -0.46, 0.12] }, [0, 0, 0], 0, 0], ['size', 'bang', 1, 600, 0.05], ['delay', 650, ['put', 'bang', TREO, [0, 0, 0], 1100, 0]], ['delay', 1800, ['turn', 'bang', [0, 0, 2.2], 260]], ['delay', 2080, ['turn', 'bang', [0, 0, -1.5], 380, [0, 0, 2.2]]], ['delay', 2480, ['turn', 'bang', [0, 0, 0], 380, [0, 0, -1.5]]], ['delay', 700, ['emit', 'sparkle', { at: TREO, d: [0, 0, 0.1] }, { ms: 2200, rate: 14, area: [0.9, 0.3, 0.03] }]], ['pose', 'com', 'gasp', [A + 0.2, -0.6]], ['pose', 'ti', 'gasp', [A - 1.2, -0.4]], ['delay', 1800, ['pose', 'en', 'clap', [A - 1.6, -0.2]]]] },
        { goc: 't2.l2', focus: f(A - 1.24, 0.86, -2.0, 2.9, 4, 4), do: [...bangDaTreo, ['pose', 'ti', 'pointAt', [A - 0.9, -0.5], true], ['delay', 1700, ['pose', 'ti', 'cheer', [A - 1.3, 0.4], true]], ['pose', 'en', 'idle', [A - 1.8, 0]]] },
        { goc: 't2.l3', focus: f(A - 1.46, 0.82, -1.8, 2.8, 4, 4), do: [['pose', 'en', 'pointAt', [A - 1.1, -0.6], true], ['delay', 1600, ['pose', 'en', 'holdShow', [A - 1.8, 0.4], true]], ...[1, 2, 3].flatMap((k) => [['delay', k * 420, ['glow', `bang/o${k}`, 0.5, 220, 0]], ['delay', k * 420 + 300, ['glow', `bang/o${k}`, 0, 380, 0.5]]]), ['pose', 'ti', 'idle', [A - 1.4, 0]]] },
        { goc: 't2.l4', focus: f(A + 0.36, 1.00, -2.1, 2.9, -3, 4), do: [['fly', 'butlong', [A + 0.62, 1.18, -2.72], [A + 0.4, -0.6], 1.8], ['delay', 900, ['pose', 'butlong', 'pointAt', [A - 0.2, -1.2], true]], ['delay', 2900, ['pose', 'butlong', 'cheer', [A + 0.6, 0.4], true]], ['delay', 1200, ['emit', 'sparkle', { at: TREO, d: [0.3, 0, 0.12] }, { ms: 1800, rate: 8, area: [0.4, 0.15, 0.02] }]], ['pose', 'com', 'idle', [A + 0.6, -0.4]]] },
        { goc: 't2.l5', focus: f(A - 1.28, 0.90, -2.1, 2.95, 3, 3), do: [['fly', 'butlong', [BUT2.x, BUT2.y, BUT2.z], [A + 1.0, 0]], ['pose', 'sao', 'cheer', [A - 1.4, 0], true], ['delay', 1600, ['pose', 'sao', 'pointAt', [A - 0.6, -0.6], true]], ['pose', 'ti', 'cheer', [A - 1.3, 0.2]], ['pose', 'en', 'clap', [A - 1.8, 0.2]]] },
        { goc: 't2.l6', focus: f(A + 0.42, 0.88, -2.1, 2.5, -4, 4), do: [['pose', 'com', 'cheer', [A + 0.6, 0.2], true], ['delay', 1300, ['pose', 'com', 'pointAt', [A - 0.1, -1.0], true]]] },
      ] },
    { zone: 'a', light: 'night', title: 'Ghép danh hiệu',
      camera: { target: [A - 0.42, 0.84, -1.5], yaw: 0, pitch: 3, dist: 3.8, fov: 41 }, close: f(A - 0.4, 1.08, -1.9, 3.3, 0, 4), travelMs: 1500,
      startActors: { ti: TI2, en: EN2, com: COM2, mot: MOT, sao: SAO2, butlong: BUT2 },
      setup: [['hide', 'bangke'], ...bangDaTreo, ['put', 'hat', DUOI, RHAT, 0, 0], nhac(-8)],
      cham: [{ goc: 't3.c1', at: 'sao', d: [0, 0.3, 0], tu: 2, pose: 'cheer' }, { goc: 't3.c2', at: 'hat', d: [0, 0.14, 0], tu: 3 }],
      beats: [
        { goc: 't3.l1', do: [...[0, 1, 2].flatMap((k) => [['delay', 900 + k * 260, ['show', `d1${k}`]], ['delay', 900 + k * 260, ['size', `d1${k}`, 1, 380, 0.05]]]), ...[1, 2, 3].flatMap((k) => [['delay', k * 380, ['glow', `bang/o${k}`, 0.5, 220, 0]], ['delay', k * 380 + 300, ['glow', `bang/o${k}`, 0, 380, 0.5]]]), ['pose', 'com', 'pointAt', [A - 0.1, -1.0]]],
          interactive: { type: 'drag', goc: 't3.v1', focus: f(A - 0.28, 1.01, -2.6, 2.75, 0, 3), items: G.flatMap((g, i) => [0, 1, 2].map((k) => ({ prop: `${g}${k}`, g: i, sai: `${g}${k}` !== DUNG[i] || undefined, to: VAO(i), rot: [0, 0, 0], size: 78, goalSize: 74, snap: 38, do: `${g}${k}` === DUNG[i] ? [['emit', 'sparkle', VAO(i), { n: 12, area: [0.2, 0.1, 0.02] }]] : undefined }))),
            onDone: [['pose', 'com', 'cheer', [A + 0.5, 0]], ['pose', 'ti', 'cheer', [A - 1.3, 0]], ['pose', 'en', 'clap', [A - 1.8, 0]]] } },
        { goc: 't3.l2', focus: f(A - 0.05, 1.03, -2.4, 2.7, -3, 3), do: [...chuDaVao, ['pose', 'com', 'pointAt', [A + 0.0, -1.0]], ...DUNG.flatMap((d, g) => [['delay', 700 + g * 620, ['size', d, 1.12, 200, 1]], ['delay', 920 + g * 620, ['size', d, 1, 260, 1.12]]])] },
        { goc: 't3.l3', focus: f(A - 0.95, 0.94, -2.2, 3.7, 0, 3), do: [...bangDaTreo, ...G.flatMap((g) => [0, 1, 2].filter((k) => !DUNG.includes(`${g}${k}`)).map((k) => ['hide', `${g}${k}`])), ...DUNG.map((d) => ['size', d, 0.02, 420, 1]), ...DUNG.map((d) => ['delay', 440, ['hide', d]]), ...[1, 2, 3].map((k) => ['delay', 380, ['hide', `bang/o${k}`]]), ['delay', 380, ['show', 'bang/vang']], ['delay', 380, ['size', 'bang/vang', 1, 620, 0.25]], ['delay', 500, ['glow', 'bang/nen', 0.32, 900, 0]], ['light', 'sangdem', 1500], ['delay', 520, ['fx', { at: TREO, d: [0, 0, 0.15] }]], ['delay', 520, ['emit', 'light', { at: TREO, d: [0, 0.2, 0.2] }, { ms: 2600, rate: 22, area: [1.0, 0.25, 0.1] }]], ['delay', 520, ['emit', 'sparkle', { at: TREO, d: [0, 0, 0.12] }, { ms: 2400, rate: 14, area: [0.95, 0.35, 0.03] }]]] },
        { goc: 't3.l4', focus: f(A + 1.22, 0.70, -1.35, 1.9, 0, 9), do: [...danhHieu, ['light', 'sangdem', 0], nhac(-24, 500, -8), ['delay', 520, ['put', 'hat', [A + 1.17, 0.55, -0.98], [0, 0, -40], 500, 0.02]], ['delay', 1050, ['put', 'hat', HATTREN, [0, 0, 0], 1200, 0.08]], ['delay', 1100, nhac(0, 520, -24)], ['delay', 1000, ['size', 'hat', 1.6, 1200, 1]], ['glow', 'hat', 0.8, 900, 0], ['delay', 900, ['emit', 'sparkle', 'hat', { ms: 2600, rate: 11, area: [0.10, 0.08, 0.05] }]], ['delay', 2250, ['fx', HATTREN]], ['pose', 'mot', 'gasp', [A + 1.1, 0]]] },
        { goc: 't3.l5', focus: f(A - 1.24, 0.86, -2.0, 2.9, 4, 4), do: [...danhHieu, nhac(0), ['pose', 'ti', 'cheer', [A - 1.4, 0.4], true], ['pose', 'en', 'clap', [A - 1.8, 0.2]], ['pose', 'com', 'cheer', [A + 0.5, 0.4]], ['emit', 'confetti', [A - 1.0, 2.1, -1.7], { n: 34, area: [1.2, 0.1, 0.2] }]] },
        { goc: 't3.l6', focus: f(A - 1.50, 0.82, -1.75, 2.8, 4, 4), do: [...danhHieu, ['pose', 'en', 'cheer', [A - 1.9, 0.6], true], ['delay', 1400, ['pose', 'en', 'pointAt', [A - 0.6, -0.8], true]], ['pose', 'ti', 'clap', [A - 1.4, 0.2]], ['pose', 'com', 'clap', [A + 0.4, 0.4]]] },
      ] },
    { zone: 'b', light: 'night', title: 'Góc đọc sách với Ba',
      camera: { target: [B, 1.30, -1.6], yaw: 0, pitch: 3, dist: 5.5, fov: 41 }, close: f(B, 0.94, -1.7, 3.2), travelMs: 5400,
      startActors: { com: { x: B - 0.36, z: -1.98, yaw: 12 }, ba: { x: B + 0.50, z: -2.04, yaw: -14 }, baccu: { x: B - 2.12, z: -2.05, yaw: 34 }, sao: { x: B - 1.06, y: 1.40, z: -2.15, yaw: 14 }, butlong: { x: B + 1.66, y: 1.06, z: -1.05, yaw: -24 } },
      setup: [['hide', 'hat']],
      cham: [{ goc: 't4.c1', at: 'baccu', d: [0, 0.52, 0], tu: 0, den: 2 }, { goc: 't4.c2', at: 'ba', d: [0, 0.62, 0], tu: 1 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'baccu', 'holdShow', [B - 1.0, 0.6], true], ['delay', 2100, ['pose', 'baccu', 'wave', [B - 0.9, 0.8], true]], ['face', 'com', [B - 0.9, -0.6]], ['face', 'ba', [B - 0.5, 0.2]]] },
        { goc: 't4.l2', focus: f(B + 0.16, 0.84, -1.9, 2.5, -2, 6), do: [['pose', 'ba', 'holdShow', [B - 0.1, 0.4], true], ['delay', 1900, ['pose', 'ba', 'clap', [B + 0.1, 0.6], true]], ['pose', 'com', 'idle', [B + 0.1, 0.4]], ['delay', 900, ['emit', 'light', [B + 0.05, 1.35, -1.6], { ms: 1800, rate: 14, area: [0.7, 0.1, 0.1] }]]] },
        { goc: 't4.l3', focus: f(B - 1.40, 0.84, -1.7, 2.7, 3, 5), do: [['pose', 'baccu', 'pointAt', [B - 0.8, 0.2], true], ['delay', 1900, ['pose', 'baccu', 'clap', [B - 1.2, 0.8], true]], ['pose', 'com', 'idle', [B - 0.9, 0.0]], ['pose', 'ba', 'idle', [B - 0.4, 0.4]]] },
        { goc: 't4.l4', focus: f(B - 0.16, 0.76, -1.75, 2.2, 0, 9), do: [['pose', 'com', 'holdShow', [B - 0.2, 0.4], true], ['delay', 1500, ['pose', 'com', 'pointAt', [B + 0.1, -0.6], true]], ['delay', 900, ['glow', 'sachmo/trangmai', 0.45, 700, 0]], ['delay', 2300, ['glow', 'sachmo/trangmai', 0.12, 700, 0.45]], ['pose', 'ba', 'idle', [B + 0.1, 0]]],
          interactive: { type: 'drag', hint: '🔖 Đặt dây đánh dấu vào trang sách', doneText: '📖 Mai mình đọc trang này nhé!', focus: f(B - 0.10, 0.60, -1.45, 1.9, 0, 20), items: [{ prop: 'dauten', to: { at: 'banb', d: [0.106, 0.054, 0.045] }, rot: [0, 3, 0], size: 84, goalSize: 80, snap: 46, do: [['emit', 'sparkle', { at: 'banb', d: [0.1, 0.1, 0.05] }, { n: 14, area: [0.1, 0.03, 0.1] }]] }], onDone: [['pose', 'com', 'cheer', [B - 0.2, 0.6]], ['pose', 'ba', 'clap', [B + 0.2, 0.4]]] } },
        { goc: 't4.l5', focus: f(B - 0.80, 0.94, -1.95, 2.8, 2, 4), do: [['put', 'dauten', { at: 'banb', d: [0.106, 0.054, 0.045] }, [0, 3, 0], 0, 0], ['pose', 'sao', 'cheer', [B - 0.8, 0.4], true], ['delay', 1500, ['pose', 'sao', 'wave', [B - 0.8, 0.6], true]], ['pose', 'com', 'cheer', [B - 0.5, 0.4]]] },
        { goc: 't4.l6', focus: f(B + 0.12, 0.76, -1.85, 2.35, -2, 8), do: [['put', 'dauten', { at: 'banb', d: [0.106, 0.054, 0.045] }, [0, 3, 0], 0, 0], ['pose', 'ba', 'wave', [B + 0.0, 0.4], true], ['delay', 1300, ['pose', 'ba', 'reachTouch', [B + 0.1, -0.8], true]], ['pose', 'com', 'clap', [B + 0.3, 0.2]], ['delay', 600, ['emit', 'hearts', [B + 0.1, 1.25, -1.7], { ms: 1800, rate: 4, area: [0.4, 0.1, 0.1] }]]] },
      ] },
    base,
  ],
};
