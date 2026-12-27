// Chương 9 · Lửa thử vàng, gian nan thử sức.  a: dốc cỏ, lò thử vàng trên sườn núi (x -12) · b: bãi nghỉ giữa rừng thông (x 0) · c: mỏm đá nhìn hồ và núi (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, K = A + 0.55, T = K + 1.62;
const HAT = { at: 'dahat', d: [0, 0.065, 0.02] };
const NHA = [-0.38, 0, 0.38], ban = (n) => ({ at: 'banda', d: [NHA[n - 1], 0, 0.02] }), khay = (n) => ({ at: 'khay', d: [NHA[n - 1], 0, 0] });
const F = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
// lửa lay động sau cửa kính
const lua = (n = 7) => Array.from({ length: n }, (_, i) => [1, 2, 3].map((j) => ['delay', i * 420 + j * 70, ['size', `lua/f${j}`, [1 + 0.10 * Math.sin(i * 2 + j), 0.92 + 0.22 * Math.abs(Math.sin(i * 1.7 + j * 2.1)), 1], 380]])).flat();
// hơ một thỏi: bay lên khay trước khe nóng, hồng lên, rồi thỏi giả xỉn đen, thỏi thật vẫn vàng
const xin = (n) => [['hide', `thoi${n}/vang`], ['show', `thoi${n}/den`]];
const ho = (n, that) => [['put', `thoi${n}`, khay(n), [0, 0, 0], 700, 0.24], ...lua(4), ['delay', 720, ['glow', `thoi${n}/vang`, 0.75, 450, 0]], ['delay', 720, ['emit', 'sparks', { at: 'khay', d: [NHA[n - 1], 0.05, 0.05] }, { n: 6 }]],
  ...(that ? [['delay', 1350, ['glow', `thoi${n}/vang`, 0.22, 600]], ['delay', 1350, ['emit', 'sparkle', { at: 'khay', d: [NHA[n - 1], 0.08, 0.08] }, { ms: 1500, rate: 11, area: [0.14, 0.06, 0.03] }]]]
    : [['delay', 1250, ['emit', 'smoke', { at: 'khay', d: [NHA[n - 1], 0.10, 0.04] }, { n: 5 }]], ...xin(n).map((c) => ['delay', 1320, c]), ['delay', 1330, ['glow', `thoi${n}/den`, 0, 500, 0.35]]])];
const xongHo = [1, 2, 3].map((n) => ['put', `thoi${n}`, khay(n), [0, 0, 0], 0, 0]);
const SANG = [1, 2, 3].map((j) => ['glow', `lua/f${j}`, 0.3, 0]).concat([['glow', 'lua/than', 0.5, 0]]);
export const CHAPTER_SCRIPT = {
  n: 9, id: 'chunghia-ch09', v: 1, icon: '🥇',
  cast: ['bap', 'dau'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    lua: { zone: 'a', at: { at: 'cua', d: [0, -0.295, 0.02] } },
    kinh: { zone: 'a', at: { at: 'cua', d: [0, 0, 0.115] }, glass: ['mat'] },
    ...Object.fromEntries([1, 2, 3].map((n) => [`thoi${n}`, { zone: 'a', at: ban(n), off: ['den'] }])),
    hat: { at: HAT, rot: [0, 0, -14], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    bang: { zone: 'b', at: { at: 'banhoc', d: [0.02, 0, 0.02] }, rot: [-6, 0, 0], scale: 1.12, off: ['so8', 'tich'] },
    phan: { zone: 'b', at: { at: 'banhoc', d: [-0.62, 0, 0.18] }, rot: [0, 30, 0] },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'day', title: 'Sườn núi sau trường',
      camera: { target: [A + 0.05, 1.22, -2.2], yaw: 0, pitch: 4, dist: 6.3, fov: 41 }, close: F(A - 1.0, 1.1, -1.3, 3.4),
      startActors: { com: { x: A - 0.35, z: -0.85, yaw: 30 }, dau: { x: A - 1.3, z: -0.78, yaw: 20 }, bap: { x: A - 2.15, z: -0.82, yaw: 30 }, sao: { x: A - 0.95, y: 2.3, z: -2.3, yaw: 15 }, butlong: { x: A + 2.6, y: 1.95, z: -2.4, yaw: -20 } },
      cham: [{ goc: 't1.c1', at: 'kinh', d: [0, 0.05, 0.05] }, { goc: 't1.c2', at: 'bap', d: [0, 0.5, 0], tu: 2 }],
      setup: SANG,
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A - 3.0, 4.6, -3.2], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', HAT, [0, 0, -14], 2300, 0.5]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', HAT]], ['delay', 900, ['pose', 'com', 'gasp', [A - 0.9, 1.6]]], ['delay', 1300, ['pose', 'dau', 'pointAt', [A - 0.4, 1.8]]], ...lua()] },
        { goc: 't1.l2', focus: F(A - 0.95, 1.22, -1.5, 5.0, 0, 5), do: [['walk', 'com', [A - 0.75, -2.3], [A - 0.6, 1], 0.85], ['delay', 350, ['walk', 'dau', [A - 1.05, -1.38], [A - 1.4, 1.2], 0.5]], ['delay', 200, ['walk', 'bap', [A - 2.0, -1.2], [A - 1.6, 1.4], 0.4]], ...lua()] },
        { goc: 't1.l3', focus: F(A - 1.75, 1.0, -1.2, 2.7, 4), do: [['pose', 'bap', 'gasp', [A - 1.6, 1.4], true], ['delay', 1300, ['pose', 'bap', 'bendPull', [A - 1.7, 1.4], true]], ['face', 'dau', [A - 1.8, 0.4]], ['face', 'com', [A - 1.2, 0.5]]] },
        { goc: 't1.l4', focus: F(A - 1.35, 1.02, -1.3, 2.7, -2), do: [['pose', 'dau', 'holdShow', [A - 1.3, 1.4], true], ['delay', 1500, ['pose', 'dau', 'pointAt', [A - 1.1, 0.4], true]], ['pose', 'bap', 'idle', [A - 1.2, 0.8]]] },
        { goc: 't1.l5', focus: F(A - 0.15, 1.7, -2.6, 4.4, 0, 4), do: [['fly', 'sao', [A - 0.55, 2.15, -2.75], [A - 0.2, 2], 1.6], ['delay', 900, ['pose', 'sao', 'pointAt', [A + 0.7, 0], true]], ['pose', 'com', 'gasp', [A + 0.4, 0.6]], ['walk', 'dau', [A + 0.05, -2.0], [A + 0.4, 0.6], 0.8], ['walk', 'bap', [A - 1.6, -2.05], [A - 1.0, 0.8], 0.7], ...lua()] },
        { goc: 't1.l6', focus: F(A - 0.75, 1.36, -2.1, 3.1, -3, 5), do: [['pose', 'com', 'cheer', [A - 0.5, 1.6], true], ['delay', 1200, ['pose', 'com', 'wave', [A - 1.1, 1.0], true]], ['pose', 'dau', 'cheer', [A - 0.9, 1.4]], ['delay', 300, ['pose', 'bap', 'cheer', [A - 1.4, 1.4]]], ...lua()] },
      ] },
    { zone: 'a', light: 'golden', title: 'Lò nung và ba thỏi vàng',
      camera: { target: [A + 0.35, 1.55, -2.8], yaw: 0, pitch: 4, dist: 5.4, fov: 41 }, close: F(A + 0.5, 1.4, -2.8, 3.6), travelMs: 3200,
      startActors: { com: { x: A - 1.30, z: -2.45, yaw: 40 }, bap: { x: A - 2.05, z: -2.62, yaw: 42 }, dau: { x: A + 3.18, z: -2.5, yaw: -40 }, sao: { x: A - 0.62, y: 2.12, z: -2.95, yaw: 15 }, butlong: { x: A + 2.35, y: 1.72, z: -2.42, yaw: -20 } },
      setup: [...SANG, ['put', 'hat', HAT, [0, 0, -14], 0, 0]],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0] }, { goc: 't2.c2', at: 'dau', d: [0, 0.44, 0], tu: 2 }],
      beats: [
        { goc: 't2.l1', do: [...lua(9), ['delay', 2200, ['emit', 'sparkle', { at: 'banda', d: [0, 0.08, 0.05] }, { ms: 1800, rate: 10, area: [0.5, 0.05, 0.05] }]], ['delay', 2300, ['pose', 'dau', 'pointAt', [T + 0.4, -2.0]]]] },
        { goc: 't2.l2', focus: F(A + 2.55, 1.36, -2.9, 2.6, -4, 7), do: [['pose', 'dau', 'holdShow', [A + 2.7, 0.6], true], ['delay', 1300, ['pose', 'dau', 'wave', [A + 2.6, 0.6], true]], ...lua()] },
        { goc: 't2.l3', focus: F(A - 1.62, 1.34, -2.6, 2.6, 4), do: [['pose', 'bap', 'gasp', [A - 1.3, 0.6], true], ['delay', 1400, ['pose', 'bap', 'pointAt', [A - 0.6, -0.8], true]], ['face', 'com', [A - 1.0, 0.4]], ...lua()] },
        { goc: 't2.l4', focus: F(A + 1.35, 1.66, -3.1, 3.2, -4, 5), do: [['pose', 'butlong', 'pointAt', [A + 1.2, -1.2], true], ['delay', 1900, ['pose', 'butlong', 'cheer', [A + 1.9, 1.2], true]], ['pose', 'dau', 'idle', [A + 2.4, -0.6]], ...lua(9), ['delay', 300, ['emit', 'sparks', { at: 'cua', d: [0, 0.05, 0.12] }, { n: 7 }]]] },
        { goc: 't2.l5', focus: F(A - 0.85, 1.36, -2.7, 2.8, 2), do: [['pose', 'com', 'holdShow', [A - 0.8, 0.6], true], ['delay', 1500, ['pose', 'com', 'pointAt', [A - 0.2, -1.8], true]], ['face', 'bap', [A - 1.0, 0.0]], ...lua()] },
        { goc: 't2.l6', focus: F(A - 0.15, 1.72, -2.9, 3.4, 0, 5), do: [['pose', 'sao', 'wave', [A - 0.4, 1.8], true], ['delay', 1700, ['pose', 'sao', 'pointAt', [A + 0.2, -0.5], true]], ['pose', 'com', 'idle', [A - 0.6, 0.6]], ['delay', 1200, ['pose', 'com', 'cheer', [A - 0.8, 1.2]]], ...lua(9)] },
      ] },
    { zone: 'a', light: 'golden', title: 'Hơ thử ba thỏi',
      camera: { target: [A + 0.85, 1.5, -2.9], yaw: 0, pitch: 5, dist: 4.6, fov: 41 }, close: F(A + 1.2, 1.35, -2.9, 3.0), travelMs: 1600,
      startActors: { com: { x: A - 1.30, z: -2.45, yaw: 40 }, bap: { x: A - 2.05, z: -2.62, yaw: 42 }, dau: { x: A + 3.18, z: -2.5, yaw: -40 }, sao: { x: A - 0.62, y: 2.12, z: -2.95, yaw: 15 }, butlong: { x: A + 2.35, y: 1.72, z: -2.42, yaw: -20 } },
      setup: [...SANG, ['put', 'hat', HAT, [0, 0, -14], 0, 0]],
      cham: [{ goc: 't3.c1', at: 'thoi3', d: [0.02, 0.10, 0.05], tu: 2, den: 4 }, { goc: 't3.c2', at: 'thoi1', d: [-0.02, 0.10, 0.05], tu: 2, den: 4 }],
      beats: [
        { goc: 't3.l1', do: [...lua(8), ['delay', 700, ['emit', 'sparkle', { at: 'banda', d: [0, 0.08, 0.05] }, { ms: 1800, rate: 10, area: [0.5, 0.05, 0.05] }]], ['pose', 'dau', 'pointAt', [T + 0.4, -2.0]]] },
        { goc: 't3.l2', do: [['pose', 'sao', 'pointAt', [A + 1.2, -1.5], true], ['pose', 'dau', 'idle', [A + 2.4, -1.0]], ...lua(5)],
          interactive: { type: 'tap', goc: 't3.v1', settleMs: 1500, focus: F(A + 1.32, 1.34, -3.05, 2.7, 0, 9),
            targets: [1, 2, 3].map((n) => ({ at: { at: `thoi${n}`, d: [0, 0.05, 0.05] }, size: 68, thu: ho(n, n === 3), ...(n < 3 ? { sai: true, do: [['turn', `thoi${n}`, [0, 9, 0], 110], ['delay', 120, ['turn', `thoi${n}`, [0, -9, 0], 160]], ['delay', 290, ['turn', `thoi${n}`, [0, 0, 0], 120]]] } : { do: [['fx', { at: 'thoi3', d: [0, 0.1, 0.08] }], ['glow', 'thoi3/vang', 0.4, 400]] }) })),
            onDone: [...[1, 2].flatMap((n) => [['put', `thoi${n}`, khay(n), [0, 0, 0], 600, 0.2], ...xin(n).map((c) => ['delay', 700, c])]), ['pose', 'com', 'cheer', [A - 0.6, 0.8]], ['pose', 'bap', 'cheer', [A - 1.3, 0.8]], ['pose', 'dau', 'clap', [A + 2.4, 0.6]]] } },
        { goc: 't3.l3', focus: F(K, 1.30, -3.1, 2.1, 0, 10), do: [...xongHo, ...xin(1), ...xin(2), ['glow', 'thoi3/vang', 0.45, 700, 0.1], ['delay', 1900, ['emit', 'sparkle', { at: 'thoi3', d: [0, 0.07, 0.08] }, { ms: 2200, rate: 11, area: [0.13, 0.05, 0.03] }]], ...lua(9)] },
        { goc: 't3.l4', focus: F(A + 2.35, 1.4, -2.9, 2.7, -4, 7), do: [['pose', 'dau', 'holdShow', [A + 2.6, 0.6], true], ['delay', 1500, ['pose', 'dau', 'pointAt', [A + 1.6, -1.8], true]], ['glow', 'thoi3/vang', 0.2, 400], ...lua()] },
        { goc: 't3.l5', focus: F(A - 1.62, 1.34, -2.6, 2.6, 4), do: [['pose', 'bap', 'gasp', [A - 1.3, 0.6], true], ['delay', 900, ['pose', 'bap', 'cheer', [A - 1.4, 0.8], true]], ['pose', 'com', 'idle', [A - 1.2, 0.6]], ...lua()] },
        { goc: 't3.l6', focus: F(A - 0.95, 1.36, -2.8, 2.6, 2, 7), do: [['pose', 'bap', 'cheer', [A - 1.2, 0.8]], ['pose', 'com', 'cheer', [A - 0.9, 0.8]], ['delay', 1900, ['glow', 'hat', 0.8, 800, 0]], ['delay', 1900, ['fx', HAT]], ['delay', 1900, ['emit', 'light', 'hat', { ms: 1800, rate: 6, area: [0.08, 0.06, 0.04] }]], ['delay', 2900, ['put', 'hat', { at: 'com', d: [0.06, -0.12, 0.26] }, [0, 0, 0], 900, 0.3]], ['delay', 2800, ['pose', 'com', 'holdShow', [A - 0.9, 0.8]]], ['delay', 3850, ['hold', 'com', 'hat']], ...lua(9)] },
      ] },
    { zone: 'b', light: 'day', title: 'Thử thêm một lần',
      camera: { target: [B + 0.1, 1.22, -1.8], yaw: 0, pitch: 5, dist: 5.4, fov: 41 }, close: F(B + 0.1, 0.92, -1.7, 3.2), travelMs: 5600,
      startActors: { bap: { x: B - 0.72, z: -2.4, yaw: 12 }, com: { x: B - 1.32, z: -1.72, yaw: 42 }, dau: { x: B + 1.38, z: -1.85, yaw: -35 }, sao: { x: B - 1.55, y: 1.45, z: -2.15, yaw: 20 }, butlong: { x: B + 1.72, y: 1.42, z: -2.3, yaw: -20 } },
      setup: [['hide', 'hat']],
      cham: [{ goc: 't4.c1', at: 'butlong', d: [0, 0.42, 0] }, { goc: 't4.c2', at: 'bap', d: [0, 0.5, 0], tu: 3 }],
      beats: [
        { goc: 't4.l1', focus: F(B - 0.05, 0.9, -1.9, 3.4, 0, 6), do: [['hide', 'bang/so8'], ['hide', 'bang/tich'], ['show', 'bang/so7'], ['show', 'bang/gach'], ['size', 'bang/so7', 1, 0], ['size', 'bang/gach', 1, 350, 0.1], ['pose', 'bap', 'gasp', [B - 0.3, 1.2], true], ['delay', 1500, ['pose', 'bap', 'pointAt', [B + 0.2, -0.6], true]]] },
        { goc: 't4.l2', focus: F(B + 1.15, 0.80, -1.75, 2.7, -4, 6), do: [['pose', 'dau', 'holdShow', [B + 0.9, 1.2], true], ['delay', 1300, ['pose', 'dau', 'pointAt', [B + 0.4, -0.4], true]], ['pose', 'bap', 'idle', [B + 0.6, 0.2]]] },
        { goc: 't4.l3', focus: F(B - 0.8, 0.82, -1.8, 2.7, 4, 6), do: [['pose', 'com', 'holdShow', [B - 0.7, 1.2], true], ['delay', 1300, ['pose', 'com', 'cheer', [B - 0.8, 1.2], true]], ['pose', 'bap', 'idle', [B - 0.9, 0.4]], ['delay', 700, ['size', 'bang/gach', 0.02, 350, 1]], ['delay', 900, ['size', 'bang/so7', 0.02, 350, 1]], ['delay', 800, ['emit', 'dust', { at: 'banhoc', d: [0.26, 0.2, 0.06] }, { n: 6 }]]] },
        { goc: 't4.l4', focus: F(B - 0.05, 0.84, -1.95, 2.8, 0, 7), do: [['hide', 'bang/gach'], ['hide', 'bang/so7'], ['show', 'bang/so8'], ['size', 'bang/so8', 1, 500, 0.05], ['delay', 650, ['show', 'bang/tich']], ['delay', 650, ['size', 'bang/tich', 1, 400, 0.05]], ['delay', 900, ['fx', { at: 'banhoc', d: [0.28, 0.22, 0.08] }]], ['pose', 'bap', 'cheer', [B - 0.3, 1.2], true], ['delay', 800, ['pose', 'dau', 'clap', [B + 0.7, 0.8]]], ['delay', 800, ['pose', 'com', 'clap', [B - 0.7, 0.8]]]] },
        { goc: 't4.l5', focus: F(B + 1.2, 1.0, -2.0, 3.0, -4, 5), do: [['pose', 'butlong', 'cheer', [B + 1.3, 1.2], true], ['delay', 1500, ['pose', 'butlong', 'pointAt', [B + 0.6, 0.4], true]], ['pose', 'dau', 'idle', [B + 0.9, 1.0]]] },
        { goc: 't4.l6', focus: F(B - 0.75, 0.98, -2.0, 3.1, 3, 5), do: [['pose', 'sao', 'cheer', [B - 1.2, 1.4], true], ['pose', 'bap', 'cheer', [B - 0.7, 1.0]], ['delay', 400, ['pose', 'com', 'clap', [B - 1.0, 1.0]]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { bap: { x: -1.78, z: -1.5, yaw: 32 }, dau: { x: -2.42, z: -1.05, yaw: 38 } }, sao: { x: -1.75, y: 1.42, z: -1.62 } }),
  ],
};
