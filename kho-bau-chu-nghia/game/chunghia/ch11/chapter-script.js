// Chương 11 · Gần Mực Thì Đen, Gần Đèn Thì Sáng.  a: phòng thủ công nhà Én (x -12) · b: sân chơi trong xóm (x 0) · c: vườn oải hương (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, T = A + 0.1, HAT = { at: 'ban', d: [0.62, 0.035, 0.10] };
const K = [1, 2, 3, 4, 5], X = (k) => T + (k - 3) * 0.68, khung = (k, y = -0.33, z = 0.04) => ({ at: `moc${k}`, d: [0, y, z] });
const F = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const dua = (k, a = 7, t = 0) => [['delay', t, ['turn', `khung${k}`, [0, 0, a], 200]], ['delay', t + 220, ['turn', `khung${k}`, [0, 0, -a], 320, [0, 0, a]]], ['delay', t + 560, ['turn', `khung${k}`, [0, 0, a * 0.4], 260, [0, 0, -a]]], ['delay', t + 840, ['turn', `khung${k}`, [0, 0, 0], 240, [0, 0, a * 0.4]]]];   // khung đung đưa trên móc
const sang = (k) => [['show', `khung${k}/sang`], ['size', `khung${k}/sang`, 1, 320, 0.9], ['glow', `khung${k}/sang`, 0.55, 500, 0], ['fx', khung(k, -0.33, 0.1)], ...dua(k, 4)];
const daSang = [1, 3, 5].flatMap((k) => [['show', `khung${k}/sang`], ['size', `khung${k}/sang`, 1, 0], ['glow', `khung${k}/sang`, 0.4, 0]]);
const lua = (g, ms = 700) => [['glow', 'den/lua', g * 0.45, ms]];
const tia = (n = 5) => [['show', 'den/tia'], ['glow', 'den/tia', 0.5, 0], ...Array.from({ length: n }, (_, i) => [['delay', i * 700, ['size', 'den/tia', 1.1, 340, 0.92]], ['delay', i * 700 + 350, ['size', 'den/tia', 0.92, 340, 1.1]]]).flat()], tat = [['hide', 'den/tia']];
const lapLanh = (n = 6) => Array.from({ length: n }, (_, i) => [['delay', i * 520, ['size', 'den/lua', [0.94, 1.16, 0.94], 240, [1, 1, 1]]], ['delay', i * 520 + 250, ['size', 'den/lua', [1, 1, 1], 240, [0.94, 1.16, 0.94]]]]).flat();
const vut = (p, k, t = 0) => [['delay', t, ['put', p, { at: `thung${k}`, d: [0, 0.16, 0] }, [20, 40, 30], 520, 0.4]], ['delay', t + 530, ['put', p, { at: `thung${k}`, d: [0, -0.24, 0] }, [40, 60, 40], 260, 0]], ['delay', t + 800, ['hide', p]]];
const TRANG_THAI_NEN = [['put', 'hat', HAT, [0, 0, -18], 0, 0], ...lua(0.9, 0), ...tat];
const RAC = { racgiay: [[B - 1.02, 0.02, -0.78], [0, 20, 0]], chai: [[B + 0.02, 0.075, -0.72], [0, 30, 82]], lon: [[B + 1.02, 0.07, -0.80], [0, -30, 80]], racgiay2: [[B - 2.32, 0.02, -1.42], [0, 80, 0]], hop: [[B + 1.62, 0.065, -1.55], [84, 40, 0]] };
export const CHAPTER_SCRIPT = {
  n: 11, id: 'chunghia-ch11', v: 1, icon: '🪔',
  cast: ['en', 'nep', 'khoai'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    den: { zone: 'a', at: { at: 'ban', d: [0.26, 0, -0.02] }, rot: [0, 0, 0], glass: ['kinh'], off: ['tia'] },
    muc: { zone: 'a', at: { at: 'ban', d: [-0.04, 0.008, 0.0] }, rot: [0, -8, 0] },
    giay: { zone: 'a', at: { at: 'ban', d: [-0.46, 0.008, 0.12] }, rot: [0, 8, 0], off: ['tay'] },
    ...Object.fromEntries(K.map((k) => [`khung${k}`, { zone: 'a', at: `moc${k}`, off: ['sang'] }])),
    hat: { at: HAT, rot: [0, 0, -18], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    ...Object.fromEntries(Object.entries(RAC).map(([k, [at, rot]]) => [k, { zone: 'b', at, rot, ...(k === 'racgiay2' ? { model: 'racgiay' } : {}) }])),
  },
  moods: { night: { tint: [0.74, 0.76, 1.0], ambient: [0.24, 0.23, 0.33], k: 1.0 } },
  dress: [],
  scenes: [
    { zone: 'a', light: 'dusk', title: 'Phòng thủ công nhà Én',
      camera: { target: [T, 1.42, -1.4], yaw: 0, pitch: 4, dist: 6.0, fov: 41 }, close: { target: [T, 1.02, -1.5], yaw: 0, pitch: 5, dist: 3.9, fov: 41 },
      startActors: { com: { x: T - 2.0, z: -1.02, yaw: 55 }, en: { x: T - 1.26, z: -1.42, yaw: 40 }, nep: { x: T + 1.34, z: -1.38, yaw: -40 }, baccu: { x: T + 2.45, z: -2.3, yaw: -30 }, sao: { x: T + 1.98, y: 1.42, z: -1.95, yaw: -20 }, butlong: { x: T + 2.42, y: 1.26, z: -1.0, yaw: -25 } },
      cham: [{ goc: 't1.c1', at: 'den', d: [0.16, 0.36, 0.05], tu: 1 }, { goc: 't1.c2', at: 'muc', d: [-0.14, 0.2, 0.05], tu: 1 }],
      beats: [
        { goc: 't1.l1', do: [['put', 'hat', [T + 2.0, 3.3, -0.4], [0, 0, 0], 0, 0], ['delay', 500, ['put', 'hat', HAT, [0, 0, -18], 2300, 0.5]], ['delay', 500, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2850, ['fx', HAT]], ['delay', 1400, ['pose', 'en', 'gasp', [T + 0.6, 0.4]]], ['delay', 1500, ['pose', 'com', 'gasp', [T - 0.2, 1.4]]], ...lua(0.9), ...lapLanh(6)] },
        { goc: 't1.l2', focus: F(T, 1.20, -2.1, 4.1, 0, 3), do: [['put', 'hat', HAT, [0, 0, -18], 0, 0], ...K.flatMap((k) => dua(k, 6, 300 + k * 330)), ['pose', 'com', 'idle', [T - 0.6, 0.6]], ['pose', 'nep', 'idle', [T + 0.4, 0.8]]] },
        { goc: 't1.l3', focus: F(T - 0.95, 0.94, -1.5, 2.8, 4, 5), do: [['pose', 'en', 'pointAt', [T - 0.9, 1.4], true], ['delay', 1500, ['pose', 'en', 'cheer', [T - 0.9, 1.4], true]], ['face', 'com', [T - 0.8, 0.6]]] },
        { goc: 't1.l4', focus: F(T + 0.95, 0.96, -1.5, 2.8, -4, 5), do: [['pose', 'nep', 'wave', [T + 0.9, 1.6], true], ['delay', 1600, ['pose', 'nep', 'holdShow', [T + 0.8, 1.6], true]]] },
        { goc: 't1.l5', focus: F(T + 0.78, 1.02, -1.3, 2.95, -2, 5), do: [['fly', 'sao', [T + 0.86, 1.06, -2.0], [T + 0.7, 2.4], 1.4], ['pose', 'nep', 'idle', [T + 0.7, 0.8]], ['delay', 900, ['pose', 'sao', 'cheer', [T + 0.7, 2.4], true]], ...lua(1.5, 900), ...lapLanh(7), ...tia(5)] },
        { goc: 't1.l6', focus: F(T - 1.15, 0.98, -1.4, 3.0, 5, 4), do: [['pose', 'com', 'cheer', [T - 1.6, 2.0], true], ['delay', 1300, ['pose', 'com', 'pointAt', [T - 0.8, 0.4], true]], ['fly', 'sao', [T + 1.98, 1.42, -1.95], [T + 1.4, 2]], ...lua(0.9), ...tat, ['pose', 'en', 'idle', [T - 1.1, 0.8]], ...dua(1, 5, 900), ...dua(2, 5, 1200)] },
      ] },
    { zone: 'a', light: 'night', title: 'Đèn sáng, mực đen',
      camera: { target: [T, 1.2, -1.4], yaw: 0, pitch: 4, dist: 5.2, fov: 41 }, close: { target: [T, 0.92, -1.4], yaw: 0, pitch: 7, dist: 3.4, fov: 41 }, travelMs: 1800,
      startActors: { com: { x: T - 2.0, z: -1.02, yaw: 55 }, en: { x: T - 1.26, z: -1.42, yaw: 40 }, nep: { x: T + 1.34, z: -1.38, yaw: -40 }, baccu: { x: T + 2.45, z: -2.3, yaw: -30 }, sao: { x: T + 1.98, y: 1.42, z: -1.95, yaw: -20 }, butlong: { x: T + 2.42, y: 1.26, z: -1.0, yaw: -25 } },
      setup: [...TRANG_THAI_NEN, ['hide', 'giay/tay']],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 3, den: 4 }, { goc: 't2.c2', at: 'den', d: [0.16, 0.36, 0.05], tu: 0 }],
      beats: [
        { goc: 't2.l1', focus: F(T + 0.1, 0.70, -1.25, 1.85, 0, 17), do: [...lua(1.6, 1200), ...lapLanh(7), ...tia(5), ['delay', 1000, ['turn', 'muc', [0, 10, 0], 500]], ['delay', 1550, ['turn', 'muc', [0, -8, 0], 500, [0, 10, 0]]]] },
        { goc: 't2.l2', focus: F(T - 0.55, 0.86, -1.3, 2.5, 2, 7), do: [['walk', 'en', [T - 1.12, -1.42], [T - 0.5, 0.2]], ['delay', 300, ['pose', 'en', 'reachTouch', [T - 0.4, -0.6], true]], ['delay', 1000, ['show', 'giay/tay']], ['delay', 1000, ['size', 'giay/tay', 1, 300, 0.3]], ['delay', 1900, ['pose', 'en', 'gasp', [T - 0.7, 1.4], true]], ['delay', 2600, ['glow', 'den/lua', 0.95, 600, 0.6]], ...tia(6), ['delay', 2700, ['pose', 'en', 'pointAt', [T + 0.2, 0.2], true]], ...lapLanh(9)] },
        { goc: 't2.l3', focus: F(T + 0.92, 0.94, -1.45, 2.6, -4, 5), do: [['show', 'giay/tay'], ['size', 'giay/tay', 1, 0], ...lua(1.4), ...tia(5), ['pose', 'nep', 'holdShow', [T + 0.8, 1.6], true], ['delay', 1700, ['pose', 'nep', 'cheer', [T + 0.8, 1.6], true]], ...lapLanh(8)] },
        { goc: 't2.l4', focus: F(T + 0.55, 1.02, -1.35, 2.85, 0, 5), do: [['fly', 'butlong', [T + 0.80, 0.98, -0.84], [T + 0.6, 2.4], 1.6], ['delay', 1100, ['pose', 'butlong', 'pointAt', [T + 0.3, 1.0], true]], ['delay', 2400, ['pose', 'butlong', 'cheer', [T + 0.6, 2.4], true]], ...tia(5), ...lua(1.8, 1600), ...lapLanh(9), ['pose', 'nep', 'clap', [T + 0.8, 0.8]]] },
        { goc: 't2.l5', focus: F(T - 1.2, 1.0, -1.4, 3.0, 5, 4), do: [...tat, ['pose', 'com', 'pointAt', [T - 1.2, 1.2], true], ['delay', 1500, ['pose', 'com', 'cheer', [T - 1.6, 2.0], true]], ['pose', 'en', 'idle', [T - 1.1, 0.8]], ...lua(1.1), ...tat, ...dua(1, 5, 600), ...dua(2, 5, 900), ['delay', 500, ['fly', 'butlong', [T + 2.42, 1.26, -1.0], [T + 1.6, 2]]]] },
        { goc: 't2.l6', focus: F(T + 1.25, 1.14, -1.8, 3.3, -4, 4), do: [['pose', 'sao', 'pointAt', [T + 1.2, 1.8], true], ['delay', 1300, ['pose', 'sao', 'cheer', [T + 1.4, 2.0], true]], ...dua(4, 5, 300), ...dua(5, 5, 600), ...dua(3, 5, 0), ['pose', 'nep', 'clap', [T + 1.0, 1.4]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Chọn ba việc tốt',
      camera: { target: [T, 1.34, -1.6], yaw: 0, pitch: 3, dist: 4.9, fov: 41 }, close: { target: [T, 1.24, -1.8], yaw: 0, pitch: 3, dist: 4.2, fov: 41 }, travelMs: 1800,
      startActors: { com: { x: T - 1.94, z: -1.64, yaw: 40 }, en: { x: T - 1.26, z: -1.42, yaw: 40 }, nep: { x: T + 1.34, z: -1.38, yaw: -40 }, baccu: { x: T + 2.45, z: -2.3, yaw: -30 }, sao: { x: T + 1.98, y: 1.42, z: -1.95, yaw: -20 }, butlong: { x: T + 2.42, y: 1.26, z: -1.0, yaw: -25 } },
      setup: [...TRANG_THAI_NEN, ...K.map((k) => ['hide', `khung${k}/sang`]), ['show', 'giay/tay']],
      cham: [{ goc: 't3.c1', at: 'en', d: [0, 0.42, 0], tu: 2, den: 3 }, { goc: 't3.c2', at: 'nep', d: [0, 0.48, 0], tu: 2, den: 3 }, { goc: 't3.c3', at: khung(5, -0.62, 0.06), tu: 3, den: 4 }, { goc: 't3.c4', at: khung(2, -0.62, 0.06), tu: 3, den: 4 }],
      beats: [
        { goc: 't3.l1', focus: F(T, 1.20, -2.2, 4.0, 0, 2), do: [...[1, 3, 5, 2, 4].flatMap((k, i) => [['delay', 900 + i * 900, ['size', `khung${k}`, 1.13, 260, 1]], ['delay', 900 + i * 900 + 620, ['size', `khung${k}`, 1, 260, 1.13]]])] },
        { goc: 't3.l2', focus: F(T, 1.20, -2.2, 4.0, 0, 2), do: [...K.map((k) => ['size', `khung${k}`, 1, 0]), ['pose', 'com', 'pointAt', [T - 1.0, 0.4]]],
          interactive: { type: 'tap', goc: 't3.v1', settleMs: 1300, focus: F(T, 1.22, -2.2, 3.9, 0, 2),
            targets: K.map((k) => ({ at: khung(k), size: 78, ...(k % 2 ? { do: sang(k) } : { sai: true, do: dua(k, 9) }) })),
            onDone: [['pose', 'com', 'cheer', [T - 1.4, 2]], ['pose', 'en', 'cheer', [T - 0.9, 2]], ['pose', 'nep', 'clap', [T + 0.9, 2]]] } },
        { goc: 't3.l3', focus: F(T, 1.22, -1.9, 3.7, 0, 3), do: [...daSang, ...[1, 3, 5].flatMap((k, i) => [['delay', 300 + i * 420, ['glow', `khung${k}/sang`, 1.0, 420, 0.4]], ['delay', 300 + i * 420, ['emit', 'light', khung(k, -0.3, 0.12), { n: 8, area: [0.2, 0.16, 0.03] }]]]), ...lua(1.6, 900), ...tia(6), ...lapLanh(7)] },
        { goc: 't3.l4', focus: F(T - 0.95, 1.06, -1.6, 2.9, 4, 4), do: [...tat, ['pose', 'en', 'pointAt', [T - 0.9, 1.4], true], ['delay', 2100, ['pose', 'en', 'cheer', [T - 0.9, 1.6], true]], ['pose', 'com', 'clap', [T - 1.4, 1.6]], ...dua(1, 4, 200), ...dua(3, 4, 900)] },
        { goc: 't3.l5', focus: F(T + 0.98, 1.06, -1.6, 2.9, -4, 4), do: [['pose', 'nep', 'cheer', [T + 0.9, 1.6], true], ['delay', 1300, ['pose', 'nep', 'holdShow', [T + 0.8, 1.6], true]], ['pose', 'sao', 'cheer', [T + 1.4, 2]], ...dua(5, 4, 400)] },
        { goc: 't3.l6', focus: F(T + 0.2, 0.70, -1.3, 1.7, 0, 18), do: [['glow', 'hat', 0.9, 800, 0], ['fx', HAT], ['emit', 'light', 'hat', { ms: 2000, rate: 6, area: [0.08, 0.06, 0.04] }], ['delay', 700, ['put', 'hat', { at: 'ban', d: [0.62, 0.20, 0.10] }, [0, 0, 0], 900, 0.03]]] },
      ] },
    { zone: 'b', light: 'morning', title: 'Sân chơi trong xóm',
      camera: { target: [B - 0.1, 1.24, -1.6], yaw: 0, pitch: 4, dist: 5.9, fov: 41 }, close: { target: [B + 0.1, 0.86, -1.3], yaw: 0, pitch: 7, dist: 4.1, fov: 41 }, travelMs: 5400,
      startActors: { com: { x: B - 1.42, z: -1.12, yaw: 35 }, khoai: { x: B + 1.60, z: -1.05, yaw: -35 }, nep: { x: B - 3.2, z: -1.78, yaw: 25 }, sao: { x: B - 0.62, y: 1.32, z: -2.1, yaw: 8 }, butlong: { x: B + 0.46, y: 1.24, z: -1.22, yaw: -8 } },
      setup: [['hide', 'hat'], ...Object.entries(RAC).flatMap(([k, [at, rot]]) => [['show', k], ['put', k, at, rot, 0, 0]])],
      cham: [{ goc: 't4.c1', at: 'butlong', d: [0, 0.42, 0], tu: 4 }, { goc: 't4.c2', at: 'khoai', d: [0, 0.42, 0], tu: 1 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'com', 'wave', [B - 0.4, 1.0], true], ['delay', 1500, ['pose', 'com', 'pointAt', [B - 0.4, 0.6], true]], ['delay', 700, ['pose', 'khoai', 'idle', [B + 0.4, 0.8]]]] },
        { goc: 't4.l2', focus: F(B + 1.0, 0.82, -1.2, 2.9, -4, 6), do: [['pose', 'khoai', 'cheer', [B + 1.2, 1.6], true], ['delay', 1100, ['pose', 'khoai', 'wave', [B + 0.4, 1.0], true]], ...vut('hop', 3, 500)] },
        { goc: 't4.l3', focus: F(B - 1.5, 0.88, -1.2, 3.2, 4, 6), do: [['hide', 'hop'], ['walk', 'nep', [B - 2.12, -1.02], [B - 1.5, 1.4], 1.7], ['delay', 1250, ['pose', 'nep', 'cheer', [B - 1.6, 1.6], true]], ['delay', 2300, ['pose', 'nep', 'holdShow', [B - 1.5, 1.4], true]], ['face', 'com', [B - 1.9, 0.6]]] },
        { goc: 't4.l4', focus: F(B + 0.0, 0.84, -1.3, 3.9, 0, 7), do: [['pose', 'khoai', 'clap', [B + 1.0, 1.6], true], ...vut('racgiay2', 1, 200)],
          interactive: { type: 'drag', hint: '🧺 Kéo rác vào đúng thùng', doneText: '✨ Sạch rồi!', strict: false, focus: F(B + 0.1, 0.62, -1.15, 3.1, 0, 13),
            items: [['racgiay', 1], ['chai', 2], ['lon', 3]].map(([p, k]) => ({ prop: p, to: { at: `thung${k}`, d: [0, 0.06, 0] }, rot: [20, 30, 20], size: 84, goalSize: 80, snap: 52, grab: [0, 0.05, 0], do: [['put', p, { at: `thung${k}`, d: [0, -0.26, 0] }, [40, 60, 40], 260, 0], ['delay', 280, ['hide', p]], ['emit', 'sparkle', { at: `thung${k}`, d: [0, 0.1, 0.1] }, { n: 10, area: [0.15, 0.08, 0.05] }]] })), settleMs: 700,
            onDone: [['pose', 'com', 'cheer', [B - 1.0, 2]], ['pose', 'khoai', 'cheer', [B + 1.2, 2]], ['pose', 'nep', 'clap', [B - 1.6, 2]]] } },
        { goc: 't4.l5', focus: F(B + 1.05, 0.96, -1.5, 3.1, 0, 5), do: [...Object.keys(RAC).map((k) => ['hide', k]), ['fly', 'butlong', [B + 0.72, 1.02, -1.25], [B + 0.7, 3]], ['delay', 500, ['pose', 'butlong', 'pointAt', [B + 0.4, 2.0], true]], ['delay', 1700, ['pose', 'butlong', 'cheer', [B + 0.7, 3], true]], ['pose', 'khoai', 'idle', [B + 1.1, 1.2]]] },
        { goc: 't4.l6', focus: F(B + 0.0, 1.0, -1.5, 4.3, 0, 6), do: [['fly', 'sao', [B - 0.42, 1.12, -1.3], [B - 0.2, 3]], ['delay', 500, ['pose', 'sao', 'cheer', [B - 0.2, 3], true]], ['pose', 'com', 'cheer', [B - 1.0, 2]], ['pose', 'khoai', 'clap', [B + 1.1, 2]], ['pose', 'nep', 'cheer', [B - 1.7, 2]], ['emit', 'sparkle', [B + 0.1, 0.25, -0.9], { ms: 2400, rate: 12, area: [1.6, 0.15, 0.3] }]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { nep: { x: -1.78, z: -1.25, yaw: 35 }, khoai: { x: -2.46, z: -1.02, yaw: 38 } }, sao: { x: -2.3, y: 1.3, z: -1.5 } }),
  ],
};
