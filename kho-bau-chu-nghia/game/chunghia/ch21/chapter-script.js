// Chương 21 · Lá Lành Đùm Lá Rách.  a: sân trường mái xanh sau mưa (x -12) · b: cổng trường (x 0) · c: hành lang phơi thiệp (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, XA = A + 0.72, XB = B - 0.35, ZX = -1.05, TX = A - 1.4, TZ = -1.5;
const F = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
// chỗ của từng món trong xe (gốc món ở giữa) và trên bàn
const O = { ao: [-0.42, 0.448, -0.10], vo: [-0.14, 0.440, -0.11], but: [0.09, 0.436, -0.08], chan: [0.36, 0.404, -0.09], aomay: [-0.30, 0.448, 0.10], vocom: [0.14, 0.440, 0.12] };
const LEAN = { ao: [-9, 4, 0], vo: [-9, 0, 3], but: [0, 0, 0], chan: [0, 0, 0], aomay: [-9, 8, 4], vocom: [-10, -8, -4] };
const BAN = { chan: [-0.29, 0.529, 0.02], ao: [0.06, 0.560, 0.0], vo: [0.38, 0.556, 0.0], but: [0.68, 0.562, 0.02] }, XE = [TX - 0.645, 0.436, TZ + 0.0];
const trong = (X, k) => [X + O[k][0], O[k][1], ZX + O[k][2]], tren = (k) => [TX + BAN[k][0], BAN[k][1], TZ + BAN[k][2]], M4 = ['chan', 'ao', 'vo', 'but'];
const HAT = [XA + 0.0, 0.375, ZX + 0.13], GX = [XA, -0.8];
const san = (daXep) => [['put', 'xequa', [XA, 0, ZX], [0, 0, 0], 0, 0], ...M4.map((k) => (daXep ? ['put', k, trong(XA, k), LEAN[k], 0, 0] : ['put', k, tren(k), k === 'but' || k === 'chan' ? [0, 0, 0] : [-9, 0, 0], 0, 0])), ['put', 'hat', HAT, [0, 0, -14], 0, 0]];
// xe quà lăn từ sân trường ra cổng, bốn món nằm yên trên xe
const lan = (ms, t0) => [['delay', t0, ['put', 'xequa', [XB, 0, ZX], [0, 0, 0], ms, 0]], ...M4.map((k) => ['delay', t0, ['put', k, trong(XB, k), LEAN[k], ms, 0]]), ...['banhT', 'banhP'].map((b) => ['delay', t0, ['spin', `xequa/${b}`, 'z', -820, ms - 250]])];
// màn dọc hẹp: lùi máy ra và thu vòng chạm để các món không đè vòng lên nhau
const DOC = () => typeof innerWidth !== 'undefined' && innerWidth < innerHeight, CO = () => (DOC() ? 46 : Math.round(Math.min(66, innerHeight * 0.155)));
const mon = (k) => ({ prop: k, to: trong(XA, k), rot: LEAN[k], get size() { return CO(); }, get goalSize() { return CO() - 6; }, get snap() { return Math.round(Math.min(innerHeight * 0.13, innerWidth * 0.075)); }, do: [['emit', 'sparkle', trong(XA, k), { n: 9, area: [0.12, 0.1, 0.03] }], ['turn', 'xequa', [0, 0, 1.6], 110], ['delay', 120, ['turn', 'xequa', [0, 0, 0], 200, [0, 0, 1.6]]]] });
export const CHAPTER_SCRIPT = {
  n: 21, id: 'chunghia-ch21', v: 1, icon: '🎁',
  cast: ['ti', 'may', 'en', 'na'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    xequa: { zone: 'b', first: true, at: [XB, 0, ZX] },
    ...Object.fromEntries(M4.map((k) => [k, { zone: 'b', first: true, at: trong(XB, k), rot: LEAN[k] }])),
    aomay: { zone: 'b', at: trong(XB, 'aomay'), rot: LEAN.aomay, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.03, 0.19] } },
    vocom: { zone: 'b', at: trong(XB, 'vocom'), rot: LEAN.vocom, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.03, 0.19] } },
    xedochoi: { zone: 'a', at: XE, rot: [0, -8, 0], scale: 1.25 },
    hat: { at: HAT, rot: [0, 0, -14], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'cloudy', title: 'Sân trường sau cơn mưa',
      camera: { target: [A + 0.3, 1.14, -1.2], yaw: 0, pitch: 4, dist: 5.0, fov: 41 }, close: { target: [A + 0.5, 0.8, -1.2], yaw: 0, pitch: 6, dist: 3.4, fov: 41 },
      startActors: { com: { x: A - 0.74, z: -0.78, yaw: 55 }, ti: { x: A - 0.22, z: -2.05, yaw: 28 }, en: { x: A + 0.5, z: -1.95, yaw: 4 }, na: { x: A + 1.2, z: -1.95, yaw: -14 }, may: { x: A + 1.95, z: -1.25, yaw: -48 }, sao: { x: A - 1.15, y: 1.4, z: -1.9, yaw: 25 }, butlong: { x: A + 2.7, y: 1.12, z: -1.95, yaw: -25 } },
      setup: san(false),
      cham: [{ goc: 't1.c1', at: 'may', d: [0, 0.42, 0], tu: 1, den: 4 }, { goc: 't1.c2', at: 'sao', d: [0, 0.3, 0], tu: 1 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A + 3.2, 3.5, -2.2], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', HAT, [0, 0, -14], 2300, 0.6]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', HAT]], ['delay', 2700, ['pose', 'com', 'gasp', [A + 0.3, 0.6]]]] },
        { goc: 't1.l2', focus: F(XA + 0.05, 0.72, -1.3, 3.1, 0, 9), do: [['pose', 'en', 'pointAt', [XA - 0.1, 0.4]], ['pose', 'na', 'idle', [XA, 0.6]], ['pose', 'ti', 'idle', [XA - 0.2, 0.6]], ['pose', 'may', 'idle', [XA + 0.2, 0.6]], ['delay', 1500, ['pose', 'na', 'gasp', [XA, 0.8]]]] },
        { goc: 't1.l3', focus: F(A + 1.5, 0.80, -1.35, 2.5, 7), do: [['pose', 'may', 'pointAt', [A + 3.4, 1.0], true], ['delay', 1900, ['pose', 'may', 'holdShow', [A + 1.1, 1.8], true]], ['face', 'na', 'may'], ['face', 'en', 'may']] },
        { goc: 't1.l4', focus: F(A + 0.02, 0.78, -1.6, 2.5, 3), do: [['pose', 'ti', 'cheer', [A + 0.15, 1.2], true], ['delay', 1300, ['pose', 'ti', 'holdShow', [A + 0.4, 1.0], true]], ['pose', 'en', 'clap', [A + 0.3, 1.2]]] },
        { goc: 't1.l5', focus: F(XA - 0.25, 0.66, -1.05, 2.3, 0, 12), do: [['fly', 'sao', [A + 0.05, 0.98, -1.1], [A + 0.6, 0.6], 2.2], ['delay', 900, ['pose', 'sao', 'pointAt', [XA + 0.1, 0.4], true]], ['glow', 'hat', 0.7, 700, 0], ['emit', 'sparkle', HAT, { ms: 2600, rate: 10, area: [0.07, 0.06, 0.03] }]] },
        { goc: 't1.l6', focus: F(A - 0.35, 0.76, -1.0, 2.5, -3), do: [['pose', 'com', 'cheer', [A + 0.15, 1.8], true], ['delay', 1300, ['pose', 'com', 'holdShow', [A + 0.3, 1.4], true]], ['fly', 'sao', [A - 1.15, 1.3, -1.7], [A - 0.4, 1.4]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Chọn quà cho bạn',
      camera: { target: [A - 1.1, 1.0, -1.4], yaw: 0, pitch: 5, dist: 4.6, fov: 41 }, close: { target: [A - 1.3, 0.8, -1.5], yaw: 0, pitch: 7, dist: 3.1, fov: 41 }, travelMs: 2800,
      startActors: { com: { x: A - 0.25, z: -2.05, yaw: -8 }, ti: { x: A - 2.75, z: -1.35, yaw: 42 }, may: { x: A - 1.22, z: -2.18, yaw: 0 }, en: { x: A + 0.5, z: -1.95, yaw: -20 }, na: { x: A + 1.2, z: -1.95, yaw: -26 }, sao: { x: A - 2.15, y: 1.36, z: -2.2, yaw: 15 }, butlong: { x: A + 1.25, y: 1.16, z: -0.4, yaw: -35 } },
      setup: san(false),
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 0 }, { goc: 't2.c2', at: 'may', d: [0, 0.42, 0], tu: 2 }],
      beats: [
        { goc: 't2.l1', focus: F(TX + 0.02, 0.60, -1.5, 2.55, 0, 12), do: [...['ao', 'vo', 'but', 'chan'].map((k, i) => ['delay', 1100 + i * 480, ['put', k, [tren(k)[0], tren(k)[1] + 0.07, tren(k)[2]], k === 'but' || k === 'chan' ? [0, 0, 0] : [-9, 0, 0], 190, 0]]), ...['ao', 'vo', 'but', 'chan'].map((k, i) => ['delay', 1330 + i * 480, ['put', k, tren(k), k === 'but' || k === 'chan' ? [0, 0, 0] : [-9, 0, 0], 210, 0]]), ['delay', 3100, ['put', 'xedochoi', [XE[0], XE[1] + 0.05, XE[2]], [0, -8, 0], 190, 0]], ['delay', 3320, ['put', 'xedochoi', XE, [0, -8, 0], 210, 0]], ['face', 'may', [TX, 1.0]]] },
        { goc: 't2.l2', focus: F(A - 2.35, 0.66, -1.35, 2.3, 2, 10), do: [['pose', 'ti', 'pointAt', [A - 1.95, -0.7], true], ...lac(500), ['delay', 1500, ['move', 'xedochoi/banh', [0.02, 0.10, 0.03], 380]], ['delay', 1900, ['turn', 'xedochoi/banh', [70, 0, 0], 300]], ['delay', 2700, ['turn', 'xedochoi/banh', [0, 0, 0], 300, [70, 0, 0]]], ['delay', 2950, ['move', 'xedochoi/banh', [0, 0, 0], 320, [0.02, 0.10, 0.03]]]] },
        { goc: 't2.l3', focus: F(A - 1.25, 0.84, -1.8, 2.5, 0, 8), do: [['pose', 'may', 'holdShow', [A - 1.35, 1.2], true], ['delay', 1900, ['pose', 'may', 'clap', [A - 1.2, 1.2], true]], ['pose', 'ti', 'idle', [A - 1.9, 0.4]], ['face', 'com', [A - 0.9, 0.6]]] },
        { goc: 't2.l4', focus: F(A - 0.55, 0.86, -1.5, 3.0, 0, 7), do: [['fly', 'butlong', [A - 0.72, 0.93, -1.28], [A - 0.6, 1.8], 2.2], ['delay', 700, ['pose', 'butlong', 'holdShow', [A - 0.4, 1.8], true]], ['delay', 2500, ['pose', 'butlong', 'pointAt', [A - 1.3, 0.4], true]], ...M4.map((k, i) => ['delay', 2700 + i * 260, ['emit', 'sparkle', tren(k), { n: 6, area: [0.1, 0.1, 0.03] }]]), ['face', 'com', [A - 0.05, 0.6]]] },
        { goc: 't2.l5', focus: F(A - 1.55, 0.92, -1.8, 2.8, 2, 7), do: [['fly', 'sao', [A - 2.0, 1.12, -1.95], [A - 1.6, 1.4], 1.8], ['delay', 700, ['pose', 'sao', 'pointAt', [A - 1.1, 0.4], true]], ['fly', 'butlong', [A + 1.25, 1.16, -0.4], [A + 0.4, 1.4], 2.2]] },
        { goc: 't2.l6', focus: F(A - 0.42, 0.8, -1.8, 2.5, 0, 7), do: [['pose', 'com', 'cheer', [A - 0.3, 1.4], true], ['delay', 1300, ['pose', 'com', 'pointAt', [A - 1.0, 0.2], true]], ['pose', 'may', 'clap', [A - 0.9, 1.0]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Xếp quà lên xe',
      camera: { target: [A - 0.35, 1.06, -1.3], yaw: 0, pitch: 5, dist: 4.9, fov: 41 }, close: { target: [A + 0.3, 0.76, -1.3], yaw: 0, pitch: 8, dist: 3.1, fov: 41 }, travelMs: 1800,
      startActors: { com: { x: A - 0.25, z: -2.05, yaw: -8 }, ti: { x: A - 2.75, z: -1.35, yaw: 42 }, may: { x: A + 1.95, z: -1.25, yaw: -48 }, en: { x: A + 0.5, z: -1.95, yaw: -4 }, na: { x: A + 1.2, z: -1.95, yaw: -14 }, sao: { x: A - 1.25, y: 1.32, z: -2.35, yaw: 8 }, butlong: { x: A + 2.6, y: 1.14, z: -2.1, yaw: -25 } },
      setup: san(false),
      cham: [{ goc: 't3.c1', at: 'xequa', d: [0.45, 0.62, 0.0], tu: 2, den: 2 }, { goc: 't3.c2', at: HAT, d: [0.2, 0.22, 0], tu: 3, den: 3 }],
      beats: [
        { goc: 't3.l1', do: [['pose', 'com', 'pointAt', [A - 1.2, 0.2]], ...M4.map((k, i) => ['delay', 700 + i * 380, ['emit', 'sparkle', tren(k), { n: 7, area: [0.1, 0.1, 0.03] }]]), ...lac(2500)] },
        { goc: 't3.l2', do: [['pose', 'com', 'reachTouch', [A - 0.6, 0.2]]],
          interactive: { type: 'drag', goc: 't3.v1', strict: false, focus: { ...F(A - 0.45, 0.70, -1.3, 3.15, 0, 9), get dist() { return DOC() ? 3.75 : 3.15; } },
            items: [...M4.map(mon), { prop: 'xedochoi', sai: true, to: [XA, 0.44, ZX], get size() { return CO(); }, rot0: [0, -8, 0], grab: [0, 0.09, 0], get snap() { return Math.round(Math.min(innerHeight * 0.14, innerWidth * 0.08)); } }],
            onDone: [['pose', 'com', 'cheer', [A - 0.2, 1.4]], ['pose', 'may', 'clap', [A + 1.4, 1.2]], ['pose', 'na', 'cheer', [A + 1.0, 1.2]], ['pose', 'en', 'clap', [A + 0.6, 1.2]]] } },
        { goc: 't3.l3', focus: F(A - 0.35, 0.68, -1.3, 3.0, 0, 9), do: [...M4.map((k) => ['put', k, trong(XA, k), LEAN[k], 0, 0]), ['put', 'xedochoi', XE, [0, -8, 0], 0, 0], ...['ao', 'vo', 'but', 'chan'].map((k, i) => ['delay', 500 + i * 420, ['emit', 'sparkle', trong(XA, k), { n: 7, area: [0.1, 0.1, 0.03] }]]), ['pose', 'com', 'idle', [A + 0.2, 1.0]], ...lac(3300)] },
        { goc: 't3.l4', focus: F(XA, 0.62, -1.05, 2.0, 0, 11), do: [['glow', 'hat', 0.8, 900, 0], ['delay', 500, ['fx', 'hat']], ['emit', 'light', HAT, { ms: 2200, rate: 6, area: [0.08, 0.06, 0.04] }], ['delay', 900, ['put', 'hat', [HAT[0], 0.52, HAT[2] + 0.08], [0, 0, 0], 1000, 0.03]]] },
        { goc: 't3.l5', focus: F(A + 1.62, 0.80, -1.35, 2.5, -4), do: [['pose', 'may', 'cheer', [A + 1.6, 1.4], true], ['delay', 1500, ['pose', 'may', 'clap', [A + 1.4, 1.2], true]], ['put', 'hat', { at: 'com', d: [-0.02, -0.12, 0.26] }, [0, 0, 0], 900, 0.3], ['delay', 950, ['hold', 'com', 'hat']], ['delay', 960, ['pose', 'com', 'holdShow', [A - 0.1, 1.2]]], ['pose', 'na', 'cheer', [A + 1.3, 1.2]]] },
        { goc: 't3.l6', focus: F(A - 2.2, 0.64, -1.4, 2.4, 2, 12), do: [['hold', 'com', 'hat'], ['pose', 'com', 'holdShow', [A - 0.5, 1.4]], ['pose', 'ti', 'holdShow', [A - 2.3, 0.8], true], ['delay', 1500, ['pose', 'ti', 'pointAt', [A - 1.95, -0.7], true]], ['delay', 1500, ['turn', 'xedochoi/banh', [0, 220, 0], 1500]]] },
      ] },
    { zone: 'b', light: 'golden', title: 'Góp món đồ còn tốt',
      camera: { target: [B + 0.05, 1.16, -1.5], yaw: 0, pitch: 4, dist: 5.1, fov: 41 }, close: { target: [B + 0.05, 0.84, -1.3], yaw: 0, pitch: 6, dist: 3.4, fov: 41 }, travelMs: 5600,
      startActors: { may: { x: B - 1.72, z: -1.1, yaw: 42 }, en: { x: B - 0.98, z: -2.0, yaw: 16 }, ti: { x: B - 0.32, z: -2.02, yaw: 4 }, na: { x: B + 0.34, z: -2.0, yaw: -4 }, com: { x: B + 0.78, z: -1.12, yaw: -32 }, baccu: { x: B + 1.5, z: -1.4, yaw: -28 }, sao: { x: B - 2.35, y: 1.4, z: -1.35, yaw: 25 }, butlong: { x: B + 3.1, y: 1.15, z: -0.95, yaw: -25 } },
      leave: lan(4700, 250), setup: [['hide', 'hat']],
      cham: [{ goc: 't4.c1', at: 'baccu', d: [0, 0.52, 0], tu: 0 }, { goc: 't4.c2', at: 'may', d: [0, 0.42, 0], tu: 0 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'baccu', 'holdShow', [B + 0.7, 1.6], true], ['delay', 2100, ['pose', 'baccu', 'pointAt', [B - 0.3, 0.6], true]], ['face', 'com', [B + 1.3, 0.2]], ['face', 'may', [B + 0.4, 0.2]], ['face', 'ti', [B + 0.6, 0]], ['face', 'na', 'baccu']] },
        { goc: 't4.l2', focus: F(B - 1.3, 0.78, -1.2, 2.5, 4), do: [['show', 'aomay'], ['hold', 'may', 'aomay'], ['pose', 'may', 'holdShow', [B - 1.2, 1.2], true], ['face', 'en', 'may']] },
        { goc: 't4.l3', focus: F(B + 0.78, 0.84, -1.35, 2.7, -2, 7), do: [['drop', 'may'], ['put', 'aomay', trong(XB, 'aomay'), LEAN.aomay, 900, 0.22], ['delay', 920, ['emit', 'sparkle', trong(XB, 'aomay'), { n: 9, area: [0.12, 0.1, 0.03] }]], ['pose', 'may', 'reachTouch', [XB, -0.7]], ['face', 'com', [B + 0.9, 0.6]], ['pose', 'baccu', 'clap', [B + 0.8, 1.4], true], ['delay', 1500, ['pose', 'baccu', 'holdShow', [B + 0.6, 1.4], true]]] },
        { goc: 't4.l4', focus: F(B + 0.72, 0.76, -1.2, 2.5, -3), do: [['put', 'aomay', trong(XB, 'aomay'), LEAN.aomay, 0, 0], ['show', 'vocom'], ['hold', 'com', 'vocom'], ['pose', 'com', 'holdShow', [B + 0.7, 1.4], true], ['pose', 'may', 'idle', [B - 0.8, 0.8]]] },
        { goc: 't4.l5', focus: F(B - 0.84, 0.92, -1.3, 3.35, 0, 7), do: [['pose', 'com', 'holdShow', [XB + 0.3, -0.6]], ['delay', 480, ['drop', 'com']], ['delay', 480, ['put', 'vocom', trong(XB, 'vocom'), LEAN.vocom, 900, 0.22]], ['delay', 900, ['pose', 'com', 'reachTouch', [XB + 0.3, -0.6]]], ['fly', 'sao', [B - 1.05, 1.16, -1.35], [B - 0.5, 1.4], 2.2], ['delay', 1000, ['pose', 'sao', 'cheer', [B - 0.8, 1.4], true]], ['delay', 1400, ['emit', 'confetti', [XB, 1.35, ZX + 0.1], { n: 16, area: [0.5, 0.1, 0.15] }]], ['pose', 'ti', 'cheer', [B - 0.3, 1.2]], ['pose', 'en', 'clap', [B - 0.6, 1.2]], ['pose', 'na', 'clap', [B + 0.1, 1.2]]] },
        { goc: 't4.l6', focus: F(B - 0.84, 0.92, -1.3, 3.35, 3, 7), do: [['put', 'vocom', trong(XB, 'vocom'), LEAN.vocom, 0, 0], ['fly', 'sao', [B - 2.35, 1.4, -1.5], [B - 1.4, 1.4]], ['pose', 'may', 'wave', [B - 0.9, 1.2], true], ['delay', 1400, ['pose', 'may', 'clap', [B - 0.9, 1.0], true]], ['pose', 'com', 'cheer', [B + 0.2, 1.2]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { ti: { x: -1.72, z: -1.22, yaw: 35 }, may: { x: 2.62, z: -1.3, yaw: -40 } }, sao: { x: -2.05, y: 1.22, z: -1.35 } }),
  ],
};
function lac(t0) { return [['delay', t0, ['put', 'xedochoi', XE, [0, -8, -6], 130, 0]], ['delay', t0 + 150, ['put', 'xedochoi', XE, [0, -8, 4], 150, 0]], ['delay', t0 + 320, ['put', 'xedochoi', XE, [0, -8, 0], 150, 0]]]; }
