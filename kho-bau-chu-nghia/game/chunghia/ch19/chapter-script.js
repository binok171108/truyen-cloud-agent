// Chương 19 · Tay Làm Hàm Nhai.  a: vườn rau nhà Én, luống đất trống (x -12) · b: bếp nhà Cốm, bàn nhặt rau (x 0) · c: nhà kính nhỏ ươm cây con (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, BX = A + 0.75, PIT = 0.285;
const F = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const NOI = { at: 'bansan', d: [-0.25, 0.012, 0] };
const HAT = { at: 'luong', d: [0.62, 0.045, 0.27] }, HATS = { at: 'luong', d: [0.62, 0.13, 0.30] }, NGOI = { x: A - 1.12, z: -1.98, yaw: 12 };
const VT = [2, 1, 5, 3, 4], CHO = (n) => ({ at: 'go', d: [(VT.indexOf(n) - 2) * PIT, 0.131, 0.0] }), O = (n) => ({ at: 'bang', d: [(n - 3) * PIT, 0, 0] }), V = [1, 2, 3, 4, 5];
const xepXong = V.flatMap((n) => [['show', `viec${n}`], ['size', `viec${n}`, 1, 0], ['put', `viec${n}`, O(n), [0, 0, 0], 0, 0]]);
const rauLon = [['hide', 'mam'], ['show', 'rau'], ...V.map((i) => ['size', `rau/r${i}`, 1, 0])];
const noiYen = [['show', 'noi'], ['drop', 'me'], ['put', 'noi', NOI, [0, 0, 0], 0, 0]];
const KHOI = ['emit', 'steam', { at: 'noi', d: [0, 0.2, 0] }, { loop: true, rate: 1.2, area: [0.06, 0.02, 0.04] }];
const UA = { 1: [[0.17, 0.045, 0.06], [16, 25, -16]], 2: [[-0.18, 0.045, 0.09], [22, 160, 12]], 3: [[0.0, 0.055, 0.17], [26, 80, 0]] };
export const CHAPTER_SCRIPT = {
  n: 19, id: 'chunghia-ch19', v: 1, icon: '🥬',
  cast: ['na', 'me'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    hat: { zone: 'a', at: HAT, rot: [0, 0, -14], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    binh: { zone: 'a', at: { at: 'thung', d: [-0.17, 0, 0.02] }, rot: [0, 158, 0], hold: { socket: 'FRONT', offset: [-0.04, 0.0, 0.30], euler: [0, 0, -24] } },
    mam: { zone: 'a', at: 'luong', hidden: true }, rau: { zone: 'a', at: 'luong', hidden: true, scale: 0.92 },
    sothe: { zone: 'a', at: { at: 'bang', d: [0, 0, 0] } },
    noi: { zone: 'a', at: NOI, hidden: true, hold: { socket: 'FRONT', offset: [0, -0.10, 0.27] } },
    bat: { zone: 'a', at: 'bansan', hidden: true, hold: { socket: 'FRONT', offset: [0, 0.05, 0.22] } },
    ...Object.fromEntries(V.map((n) => [`viec${n}`, { zone: 'a', at: CHO(n), rot: [-6, 0, 0], hidden: true }])),
    ...Object.fromEntries([1, 2, 3].map((k) => [`ua${k}`, { zone: 'b', at: { at: 'ro', d: UA[k][0] }, rot: UA[k][1] }])),
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'dawn', title: 'Luống rau còn trống',
      camera: { target: [A + 0.1, 1.12, -1.4], yaw: 0, pitch: 4, dist: 5.4, fov: 41 }, close: { target: [A - 0.5, 0.78, -1.5], yaw: 0, pitch: 7, dist: 3.1, fov: 41 },
      startActors: { com: { x: A - 0.18, z: -2.02, yaw: 10 }, na: NGOI, sao: { x: A - 0.36, y: 1.0, z: -2.64, yaw: 5 }, butlong: { x: A + 1.85, y: 0.84, z: -1.95, yaw: -20 } },
      cham: [{ goc: 't1.c1', at: 'luong', d: [0.35, 0.3, -0.1], tu: 2 }, { goc: 't1.c2', at: 'na', d: [0, 0.42, 0], tu: 1 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A + 3.0, 3.6, -2.2], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', HAT, [0, 0, -14], 2300, 0.5]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', HAT]], ['pose', 'com', 'gasp', [A + 0.8, 0.4]], ['pose', 'na', 'idle', [A - 0.7, 1]]] },
        { goc: 't1.l2', focus: F(A - 0.85, 0.62, -1.6, 2.4, 3, 9), do: [['pose', 'na', 'bendPull', [A - 0.75, 0.6]], ['pose', 'com', 'idle', [A - 0.9, 0.0]]] },
        { goc: 't1.l3', focus: F(A - 0.95, 0.66, -1.8, 2.0, 5, 7), do: [['pose', 'na', 'gasp', [A - 0.7, 1.2], true], ['delay', 1300, ['pose', 'na', 'bendPull', [A - 0.7, 1.2], true]], ['pose', 'com', 'idle', [A - 0.7, 0.2]]] },
        { goc: 't1.l4', focus: F(A - 0.35, 0.68, -1.6, 2.4, -3, 9), do: [['pose', 'com', 'pointAt', [A - 0.2, 0.2], true], ['delay', 1900, ['pose', 'com', 'idle', [A - 0.5, 1.0], true]], ['pose', 'na', 'idle', [A - 0.5, 0.8]]] },
        { goc: 't1.l5', focus: F(A - 0.4, 0.92, -2.0, 2.3, 2, 5), do: [['pose', 'sao', 'pointAt', [A - 0.6, 1.4], true], ['delay', 1400, ['pose', 'sao', 'idle', [A - 0.3, 2], true]], ['pose', 'com', 'idle', [A - 0.4, 0.4]], ['pose', 'na', 'idle', [A - 0.8, 0.8]]] },
        { goc: 't1.l6', focus: F(A - 0.75, 0.68, -1.75, 2.2, 4, 7), do: [['pose', 'na', 'inspectGlasses', [A - 0.7, 1.2], true], ['delay', 1700, ['pose', 'na', 'idle', [A - 0.6, 0.8], true]], ['pose', 'com', 'idle', [A - 0.6, 0.5]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Bình tưới, hạt rau, năm việc',
      camera: { target: [A - 0.55, 0.98, -1.5], yaw: 0, pitch: 6, dist: 4.3, fov: 41 }, close: { target: [A - 0.5, 0.8, -1.6], yaw: 0, pitch: 7, dist: 3.0, fov: 41 }, travelMs: 1800,
      startActors: { com: { x: A - 0.18, z: -2.02, yaw: -10 }, na: { ...NGOI, yaw: -35 }, sao: { x: A - 0.36, y: 1.0, z: -2.64, yaw: 5 }, butlong: { x: A + 1.85, y: 0.84, z: -1.95, yaw: -20 } },
      setup: [['put', 'hat', HAT, [0, 0, -14], 0, 0]],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 2 }, { goc: 't2.c2', at: 'na', d: [0, 0.42, 0], tu: 1, den: 3 }],
      beats: [
        { goc: 't2.l1', focus: F(A - 1.5, 0.66, -1.6, 2.3, 3, 9), do: [['pose', 'na', 'idle', [A - 1.95, -0.9]], ['delay', 400, ['emit', 'sparkle', { at: 'thung', d: [0, 0.15, 0.1] }, { ms: 1300, rate: 8, area: [0.3, 0.1, 0.05] }]], ['delay', 1700, ['pose', 'na', 'inspectGlasses', [A - 1.4, 0.6]]]] },
        { goc: 't2.l2', focus: F(A - 1.2, 0.68, -1.8, 2.0, 4, 7), do: [['pose', 'na', 'holdShow', [A - 0.9, 1.0], true], ['delay', 1700, ['pose', 'na', 'inspectGlasses', [A - 0.9, 1.0], true]], ['pose', 'com', 'idle', [A - 0.8, 0.0]]] },
        { goc: 't2.l3', focus: F(A + 0.36, 0.60, -1.35, 2.35, 0, 11), do: [['fly', 'butlong', [A + 0.92, 0.46, -1.52], [A + 0.6, 0.4], 1.8], ['delay', 1000, ['pose', 'butlong', 'pointAt', [A + 0.4, 0.2], true]], ['delay', 500, ['glow', 'hat', 0.7, 700, 0]], ['delay', 800, ['emit', 'sparkle', 'hat', { ms: 2200, rate: 9, area: [0.06, 0.06, 0.03] }]], ['pose', 'com', 'gasp', [A + 0.3, -0.6]]] },
        { goc: 't2.l4', focus: F(BX, 0.88, -2.2, 2.45, 0, 6), do: [['fly', 'butlong', [A + 2.0, 0.86, -2.2], [A + 1.6, 1.5], 1.8], ['pose', 'sao', 'pointAt', [A + 0.7, 0.5], true], ['walk', 'com', [A - 0.32, -2.04], [A + 0.4, -0.6], 1.2], ...VT.flatMap((n, i) => [['put', `viec${n}`, CHO(n), [-6, 0, 0], 0, 0], ['size', `viec${n}`, 0.03, 0], ['delay', 900 + i * 330, ['show', `viec${n}`]], ['delay', 900 + i * 330, ['size', `viec${n}`, 1, 380, 0.03]], ['delay', 1150 + i * 330, ['emit', 'star', { at: `viec${n}`, d: [0, 0, 0.05] }, { n: 4, area: [0.08, 0.08, 0.02] }]]]), ['pose', 'na', 'idle', [A + 0.2, -0.8]]] },
        { goc: 't2.l5', focus: F(A - 0.35, 0.74, -1.9, 2.1, -4, 6), do: [...V.flatMap((n) => [['show', `viec${n}`], ['size', `viec${n}`, 1, 0]]), ['pose', 'com', 'cheer', [A - 0.35, 1.4], true], ['delay', 1300, ['pose', 'com', 'pointAt', [A + 0.3, -0.6], true]], ['pose', 'na', 'clap', [A - 0.6, 0.6]]] },
        { goc: 't2.l6', focus: F(A - 0.85, 0.7, -1.8, 2.2, 4, 6), do: [['pose', 'na', 'cheer', [A - 0.7, 1.4], true], ['delay', 1300, ['pose', 'na', 'wave', [A - 0.7, 1.2], true]], ['pose', 'com', 'clap', [A - 0.5, 0.8]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Từ hạt rau tới nồi canh',
      camera: { target: [BX - 0.1, 0.98, -2.1], yaw: 0, pitch: 5, dist: 3.7, fov: 41 }, close: { target: [A + 0.2, 0.78, -1.6], yaw: 0, pitch: 7, dist: 3.0, fov: 41 }, travelMs: 2000,
      startActors: { com: { x: A - 0.44, z: -2.48, yaw: 30 }, na: { x: A + 1.96, z: -2.46, yaw: -25 }, sao: { x: A - 0.68, y: 0.98, z: -2.95, yaw: 20 }, butlong: { x: A + 2.7, y: 0.95, z: -2.1, yaw: -25 } },
      setup: [['put', 'hat', HAT, [0, 0, -14], 0, 0], ...V.flatMap((n) => [['show', `viec${n}`], ['size', `viec${n}`, 1, 0]]), ['hide', 'rau'], ['hide', 'mam'], ['hide', 'noi'], ['hide', 'bat']],
      cham: [{ goc: 't3.c1', at: 'na', d: [0, 0.42, 0], tu: 3 }, { goc: 't3.c2', at: 'sao', d: [0, 0.3, 0], tu: 3, pose: 'cheer' }],
      beats: [
        { goc: 't3.l1', do: [['pose', 'com', 'pointAt', [A + 0.3, -1.2]], ['pose', 'na', 'idle', [A + 1.2, -0.4]], ...VT.map((n, i) => ['delay', 500 + i * 330, ['size', `viec${n}`, 1, 260, 1.16]])] },
        { goc: 't3.l2', do: [['pose', 'com', 'reachTouch', [A + 0.4, -1.4]], ['pose', 'na', 'idle', [A + 1.2, -0.4]]],
          interactive: { type: 'drag', goc: 't3.v1', focus: F(BX, 0.86, -2.55, 2.06, 0, 5), items: V.map((n) => ({ prop: `viec${n}`, to: O(n), rot: [0, 0, 0], size: 62, goalSize: 56, snap: 28, do: [['emit', 'sparkle', { at: `viec${n}`, d: [0, 0, 0.05] }, { n: 9, area: [0.1, 0.1, 0.02] }]] })),
            onDone: [...V.map((n) => ['delay', n * 240, ['fx', { at: `viec${n}`, d: [0, 0, 0.06] }]]), ['delay', 900, ['emit', 'steam', { at: 'bang', d: [2 * PIT, 0.13, 0.05] }, { ms: 2600, rate: 7, area: [0.05, 0.02, 0.01] }]], ['pose', 'com', 'cheer', [A + 0.2, 1]], ['pose', 'na', 'cheer', [A + 1.6, 1]], ['pose', 'sao', 'cheer', [A + 0.2, 1]]] } },
        { goc: 't3.l3', focus: F(A - 0.2, 0.62, -1.4, 2.75, 0, 13), do: [...xepXong, ['walk', 'com', [A - 0.55, -2.0], [A - 0.4, 0.2], 1.6], ['walk', 'na', [A + 0.32, -2.0], [A + 0.1, 0.4], 2.0], ['fly', 'sao', [A - 1.35, 1.0, -1.95], [A - 0.4, 0.8], 1.2], ['fly', 'butlong', [A + 2.72, 0.76, -2.3], [A + 1.4, 1.0], 1.2],
          ['delay', 250, ['hold', 'com', 'binh']], ['delay', 900, ['pose', 'com', 'waterLow', [A - 0.4, 0.2]]], ['delay', 950, ['emit', 'drops', { at: 'luong', d: [0.04, 0.26, -0.24] }, { ms: 1700, rate: 22, area: [0.05, 0.02, 0.06] }]],
          ['delay', 1000, ['light', 'golden', 500]], ['delay', 1800, ['light', 'morning', 600]], ['size', 'mam', [1, 0.03, 1], 0], ['delay', 1100, ['show', 'mam']], ['delay', 1100, ['size', 'mam', 1, 900, [1, 0.03, 1]]], ['delay', 2700, ['light', 'golden', 450]], ['delay', 3350, ['light', 'day', 600]],
          ...V.map((i) => ['size', `rau/r${i}`, 0.05, 0]), ['delay', 2600, ['show', 'rau']], ...V.map((i) => ['delay', 2600 + i * 200, ['size', `rau/r${i}`, 1, 900, 0.05]]), ['delay', 3300, ['hide', 'mam']], ['delay', 3700, ['emit', 'sparkle', { at: 'luong', d: [0, 0.3, 0.2] }, { ms: 1500, rate: 12, area: [1.0, 0.1, 0.2] }]], ['delay', 3700, ['pose', 'na', 'cheer', [A + 0.2, 1]]]] },
        { goc: 't3.l4', focus: F(A + 0.95, 0.68, -1.45, 2.35, -2, 10), do: [['stop', 'drops'], ['light', 'day', 300], ...rauLon, ['drop', 'com'], ['put', 'binh', { at: 'thung', d: [-0.17, 0, 0.02] }, [0, 158, 0], 0, 0], ['pose', 'com', 'idle', [A + 0.4, 0]], ['pose', 'na', 'gasp', [A + 0.9, 0]], ['show', 'noi'], ['hold', 'me', 'noi'], ['enter', 'me', [A + 1.9, -1.98], [A + 1.35, 0.6]], ['pose', 'me', 'holdShow', [A + 1.35, 0.6]], ['delay', 1500, ['drop', 'me']], ['delay', 1510, ['put', 'noi', NOI, [0, 0, 0], 500, 0.05]], ['delay', 2050, ['pose', 'me', 'idle', [A + 1.2, 0.8]]], ['delay', 2100, KHOI], ['delay', 2300, ['glow', 'hat', 0.85, 800, 0]], ['delay', 2300, ['put', 'hat', HATS, [0, 0, 0], 800, 0.03]], ['delay', 2500, ['fx', HATS]], ['delay', 2500, ['emit', 'light', 'hat', { ms: 2000, rate: 6, area: [0.08, 0.06, 0.04] }]]] },
        { goc: 't3.l5', focus: F(A + 0.92, 0.74, -1.75, 2.25, 0, 7), do: [...rauLon, ...noiYen, KHOI, ['put', 'hat', HATS, [0, 0, 0], 0, 0], ['show', 'bat'], ['hold', 'na', 'bat'], ['pose', 'na', 'holdShow', [A + 0.6, 1.0], true], ['emit', 'steam', { at: 'bat', d: [0, 0.1, 0] }, { n: 2, area: [0.02, 0.01, 0.02] }], ['pose', 'me', 'clap', [A + 0.9, 0.6]], ['pose', 'com', 'clap', [A - 0.1, 0.6]]] },
        { goc: 't3.l6', focus: F(A - 0.38, 0.8, -1.8, 2.35, 2, 6), do: [['pose', 'sao', 'cheer', [A - 0.8, 2], true], ['pose', 'com', 'cheer', [A - 0.4, 1.6]], ['put', 'hat', { at: 'com', d: [-0.02, -0.12, 0.26] }, [0, 0, 0], 900, 0.25], ['delay', 950, ['hold', 'com', 'hat']], ['delay', 960, ['pose', 'com', 'holdShow', [A - 0.4, 1.8]]], ['pose', 'na', 'holdShow', [A + 0.2, 1.4]]] },
      ] },
    { zone: 'b', light: 'golden', title: 'Giúp mẹ nhặt rau',
      camera: { target: [B + 0.25, 1.26, -1.4], yaw: 0, pitch: 3, dist: 5.0, fov: 41 }, close: { target: [B, 0.92, -1.5], yaw: 0, pitch: 6, dist: 3.2, fov: 41 }, travelMs: 5400,
      startActors: { com: { x: B + 0.38, z: -2.12, yaw: 0 }, me: { x: B - 0.62, z: -2.14, yaw: 10 }, baccu: { x: B + 1.52, z: -1.40, yaw: -25 }, sao: { x: B - 1.93, y: 1.18, z: -2.36, yaw: 20 }, butlong: { x: B + 2.72, y: 1.05, z: -0.1, yaw: -25 } },
      setup: [['stop', 'steam'], ['hide', 'hat'], ['hide', 'noi'], ['hide', 'bat'], ...rauLon, ...[1, 2, 3].flatMap((k) => [['put', `ua${k}`, { at: 'ro', d: UA[k][0] }, UA[k][1], 0, 0]]), ['emit', 'steam', 'noibep', { loop: true, rate: 1.4, area: [0.05, 0.02, 0.04] }]],
      cham: [{ goc: 't4.c1', at: 'me', d: [0, 0.62, 0], tu: 2 }, { goc: 't4.c2', at: 'baccu', d: [0, 0.52, 0], tu: 0 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'baccu', 'holdShow', [B + 1.1, 1.2], true], ['delay', 2200, ['pose', 'baccu', 'pointAt', [B + 0.7, 0.4], true]], ['face', 'com', [B + 1.0, -0.9]], ['face', 'me', [B + 0.6, 0]]] },
        { goc: 't4.l2', focus: F(B + 0.66, 0.92, -1.8, 2.4, -3, 6), do: [['pose', 'com', 'cheer', [B + 0.6, 0.8], true], ['delay', 1400, ['pose', 'com', 'holdShow', [B + 0.6, 0.8], true]], ['pose', 'baccu', 'idle', [B + 0.9, 0.4]]] },
        { goc: 't4.l3', focus: F(B - 0.3, 0.98, -1.8, 2.6, 3, 7), do: [['pose', 'me', 'pointAt', [B - 0.3, -0.4], true], ['delay', 1500, ['pose', 'me', 'idle', [B - 0.2, 0.4], true]], ['pose', 'com', 'idle', [B - 0.2, 0]]] },
        { goc: 't4.l4', focus: F(B + 0.15, 0.82, -1.8, 2.3, 0, 10), do: [['pose', 'com', 'reachTouch', [B, -0.6], true], ['pose', 'me', 'idle', [B + 0.1, 0]]],
          interactive: { type: 'drag', hint: '🍂 Kéo lá úa vào bát xanh', doneText: '🥬 Rổ rau sạch rồi!', strict: false, focus: F(B + 0.14, 0.84, -1.6, 1.8, 0, 14), items: [1, 2, 3].map((k) => ({ prop: `ua${k}`, to: { at: 'batua', d: [(k - 2) * 0.05, 0.02 * k, (k % 2) * 0.03 - 0.01] }, rot: [0, k * 65, k % 2 ? 10 : -10], size: 66, goalSize: 96, snap: 60 })), onDone: [['pose', 'com', 'cheer', [B + 0.2, 0.8]], ['pose', 'me', 'clap', [B, 0.6]], ['fx', { at: 'ro', d: [0, 0.08, 0.1] }]] } },
        { goc: 't4.l5', focus: F(B - 0.2, 0.98, -1.8, 2.5, 3, 6), do: [...uaXong(), ['fly', 'sao', [B - 1.42, 1.14, -1.34], [B - 0.6, 1], 0.9], ['pose', 'me', 'clap', [B, 0.8], true], ['delay', 1700, ['pose', 'me', 'holdShow', [B, 0.8], true]], ['pose', 'com', 'clap', [B - 0.2, 0.6]], ['emit', 'hearts', { at: 'me', d: [0.15, 1.2, 0.05] }, { n: 4 }]] },
        { goc: 't4.l6', focus: F(B - 1.1, 1.0, -1.8, 2.7, 4, 5), do: [['fly', 'sao', [B - 1.42, 1.14, -1.34], [B - 1.2, 2], 0.9], ['delay', 900, ['pose', 'sao', 'cheer', [B - 1.2, 2], true]], ['delay', 2200, ['pose', 'sao', 'pointAt', [B - 0.8, 0.8], true]], ['pose', 'me', 'idle', [B - 0.9, 0.4]], ['pose', 'com', 'wave', [B, 0.8]]] },
      ] },
    trang5(SACH, { troi: 0.22, zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { na: { x: -1.78, z: -1.22, yaw: 35 } }, sao: { x: -2.1, y: 1.2, z: -1.5 }, setup: [['stop', 'steam']] }),
  ],
};
function uaXong() { return [1, 2, 3].map((k) => ['put', `ua${k}`, { at: 'batua', d: [(k - 2) * 0.05, 0.02 * k, (k % 2) * 0.03 - 0.01] }, [0, k * 65, k % 2 ? 10 : -10], 0, 0]); }
