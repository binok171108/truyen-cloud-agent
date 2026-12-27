// Chương 25 · Mất Bò Mới Lo Làm Chuồng.  a: hàng rào phía đông sát bìa rừng (x -12) · b: sân kho, chuồng bò, cột bóng đèn (x 0) · c: góc sân kho có nhà kính ươm cây (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, HAT = 'dahat', GA = ['ga1', 'ga2', 'ga3', 'ga4'];
const F = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
// ba tấm ván: chỗ nằm chờ (gối lên nhau) và chỗ trên rào
const NAM = [[-0.03, 0.022, 0.0, 90, 84], [0.05, 0.062, -0.01, 90, 97], [-0.01, 0.102, 0.01, 90, 89]];
const namCho = NAM.map(([x, y, z, rx, ry], i) => ['put', `van${i + 1}`, { at: 'dongvan', d: [x, y, z] }, [rx, ry, 0], 0, 0]);
const lapKin = [1, 2, 3].map((k) => ['put', `van${k}`, `ho${k}`, [0, 0, 0], 0, 0]);
const nguGa = GA.map((g, k) => ['turn', `${g}/dau`, [10, 0, k % 2 ? 9 : -8], 0]);      // đầu gục nhẹ
const tho = (n = 3) => Array.from({ length: n }, (_, i) => GA.flatMap((g, k) => [['delay', i * 1700 + k * 160, ['size', g, [1.03, 1.05, 1.03], 800, 1]], ['delay', i * 1700 + 850 + k * 160, ['size', g, 1, 800, [1.03, 1.05, 1.03]]]])).flat();      // gà con thở đều
const chop = (t0 = 0, n = 3) => Array.from({ length: n }, (_, i) => [['delay', t0 + i * 1300, ['glow', 'den/bong', 0.05, 60, 1]], ['delay', t0 + i * 1300 + 150, ['glow', 'den/bong', 0.9, 60, 0.05]], ['delay', t0 + i * 1300 + 320, ['glow', 'den/bong', 0, 60, 0.9]], ['delay', t0 + i * 1300 + 760, ['glow', 'den/bong', 1, 90, 0]]]).flat();      // bóng đèn chập chờn
const HO = [A - 1.25, A + 0.15, A + 1.55];
const lap = (k) => [['pose', 'com', 'pointAt', [HO[k - 1], -1.2 + (k === 2 ? 0.2 : 0)]], ['put', `van${k}`, `ho${k}`, [0, 0, 0], 760, 0.75], ['delay', 780, ['fx', { at: `ho${k}`, d: [0, 0.05, 0.08] }]], ['delay', 780, ['emit', 'sparkle', { at: `ho${k}`, d: [0, 0, 0.06] }, { n: 12, area: [0.16, 0.3, 0.02] }]]];
const NHIN = { com: { x: A + 0.85, z: -1.32 }, na: { x: A + 2.62, z: -1.34 }, ngo: { x: A - 0.55, z: -1.34 } };
export const CHAPTER_SCRIPT = {
  n: 25, id: 'chunghia-ch25', v: 1, icon: '🐄',
  cast: ['na', 'ngo'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    van1: { zone: 'a', at: { at: 'dongvan', d: NAM[0].slice(0, 3) }, rot: [90, 84, 0] }, van2: { zone: 'a', at: { at: 'dongvan', d: NAM[1].slice(0, 3) }, rot: [90, 97, 0] }, van3: { zone: 'a', at: { at: 'dongvan', d: NAM[2].slice(0, 3) }, rot: [90, 89, 0] },
    hat: { at: HAT, rot: [0, 0, -14], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    den: { zone: 'b', at: 'mocden' },
    ...Object.fromEntries(GA.map((g, k) => [g, { model: 'gangu', zone: 'a', at: { at: 'oga', d: [-0.45 + k * 0.3, 0, k % 2 ? -0.08 : 0.06] }, rot: [0, [18, -12, 14, -20][k], 0] }])),
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'golden', title: 'Hàng rào phía đông',
      camera: { target: [A - 0.1, 1.02, -1.3], yaw: 0, pitch: 5, dist: 5.1, fov: 41 }, close: F(A + 0.4, 0.78, -1.5, 3.3),
      startActors: { com: { ...NHIN.com, yaw: -10 }, na: { ...NHIN.na, yaw: -18 }, ngo: { ...NHIN.ngo, yaw: 14 }, sao: { x: A + 0.15, y: 1.04, z: -1.6, yaw: 0 }, butlong: { x: A + 1.78, y: 0.88, z: -1.72, yaw: -12 } },
      setup: [...namCho, ...nguGa],
      cham: [{ goc: 't1.c1', at: 'sao', d: [0, 0.32, 0], tu: 0 }, { goc: 't1.c2', at: 'na', d: [0, 0.5, 0], tu: 2 }],
      beats: [
        { goc: 't1.l1', do: [...nguGa, ['show', 'hat'], ['size', 'hat', 1, 0], ['put', 'hat', [A + 3.4, 3.9, -2.3], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', HAT, [0, 0, -14], 2300, 0.5]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', { at: HAT, d: [0, 0.08, 0.05] }]], ['delay', 600, ['pose', 'com', 'gasp', [A + 1.7, 0.4]]], ['delay', 1500, ['pose', 'na', 'gasp', [A + 1.9, 0.6]]], ['delay', 1200, ['pose', 'ngo', 'gasp', [A + 0.6, 0.6]]]] },
        { goc: 't1.l2', focus: F(A - 1.5, 0.68, -1.5, 3.9, 0, 8), do: [['pose', 'com', 'idle', [A - 0.3, 0.6]], ['pose', 'ngo', 'idle', [A - 1.4, 0.4]], ['pose', 'na', 'idle', [A + 1.6, 1.2]], ...tho(3), ...[1, 2, 3].map((k) => ['delay', 300 + k * 550, ['emit', 'sparkle', { at: `ho${k}`, d: [0, 0, 0.05] }, { n: 9, area: [0.14, 0.3, 0.02] }]])] },
        { goc: 't1.l3', focus: F(A + 2.0, 0.66, -1.5, 2.7, 0, 5), do: [['pose', 'na', 'pointAt', [A + 1.7, 0.2], true], ['delay', 1500, ['pose', 'na', 'gasp', [A + 2.4, 2], true]], ['pose', 'com', 'idle', [A + 1.9, 0.6]]] },
        { goc: 't1.l4', focus: F(A - 1.5, 0.7, -1.4, 3.3, 0, 6), do: [['pose', 'ngo', 'gasp', [A - 0.7, 1.4], true], ['delay', 1300, ['pose', 'ngo', 'pointAt', [A - 1.5, 0.0], true]], ...tho(2)] },
        { goc: 't1.l5', focus: F(A + 0.12, 0.76, -1.6, 2.5, 0, 5), do: [['pose', 'sao', 'gasp', [A + 0.1, 2], true], ['delay', 1400, ['pose', 'sao', 'pointAt', [A - 0.8, 0.8], true]], ['pose', 'ngo', 'idle', [A + 0.1, 0.8]], ['pose', 'com', 'idle', [A + 0.2, 1.0]]] },
        { goc: 't1.l6', focus: F(A + 0.75, 0.68, -1.5, 2.5, 0, 6), do: [['pose', 'com', 'cheer', [A + 0.7, 2], true], ['delay', 1300, ['pose', 'com', 'pointAt', [A + 0.2, 0.2], true]], ['pose', 'na', 'idle', [A + 1.2, 1]], ['pose', 'ngo', 'cheer', [A + 0.2, 1.4]], ['pose', 'sao', 'cheer', [A + 0.3, 2]]] },
      ] },
    { zone: 'a', light: 'dusk', title: 'Ba lỗ hở',
      camera: { target: [A + 0.45, 0.92, -1.4], yaw: 0, pitch: 7, dist: 4.4, fov: 41 }, close: F(A + 0.5, 0.74, -1.5, 3.2), travelMs: 1500,
      startActors: { com: { ...NHIN.com, yaw: -10 }, na: { ...NHIN.na, yaw: -18 }, ngo: { ...NHIN.ngo, yaw: 14 }, sao: { x: A + 0.15, y: 1.04, z: -1.6, yaw: 0 }, butlong: { x: A + 1.78, y: 0.88, z: -1.72, yaw: -12 } },
      setup: [...namCho, ...nguGa, ['put', 'hat', HAT, [0, 0, -14], 0, 0]],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 1 }, { goc: 't2.c2', at: 'ngo', d: [0, 0.36, 0], tu: 0 }],
      beats: [
        { goc: 't2.l1', focus: F(A + 0.4, 0.56, -1.5, 3.1, 0, 12), do: [...nguGa, ['emit', 'sparkle', { at: 'dongvan', d: [0, 0.14, 0.05] }, { ms: 2200, rate: 9, area: [0.36, 0.05, 0.12] }], ['pose', 'com', 'pointAt', [A + 0.35, -0.6]], ['pose', 'ngo', 'idle', [A + 0.0, -0.2]], ['pose', 'na', 'idle', [A + 1.6, 0.6]]] },
        { goc: 't2.l2', focus: F(A + 1.95, 0.68, -1.5, 2.8, 0, 5), do: [['pose', 'na', 'gasp', [A + 2.2, 2], true], ['delay', 1500, ['pose', 'na', 'pointAt', [A + 1.7, 0.0], true]], ['pose', 'com', 'idle', [A + 1.8, 0.8]]] },
        { goc: 't2.l3', focus: F(A + 1.85, 0.72, -1.6, 2.7, 0, 7), do: [['fly', 'butlong', [A + 1.7, 0.72, -1.45], [A + 1.9, 1.2], 1.6], ['delay', 800, ['pose', 'butlong', 'pointAt', [A + 2.2, 0.8], true]], ['glow', 'hat', 0.6, 700, 0], ['delay', 500, ['emit', 'sparkle', 'hat', { ms: 2400, rate: 10, area: [0.07, 0.07, 0.03] }]], ['pose', 'na', 'idle', [A + 1.9, 0.6]]],
          interactive: { type: 'tap', hint: '👆 Chạm vào hạt giống', targets: [{ at: { at: HAT, d: [0, 0.07, 0] }, size: 74, do: [['fx', { at: HAT, d: [0, 0.08, 0.05] }], ['glow', 'hat', 1, 200, 0.6], ['delay', 500, ['glow', 'hat', 0.4, 600, 1]]] }], onDone: [['pose', 'butlong', 'cheer', [A + 1.8, 2]], ['pose', 'na', 'clap', [A + 1.9, 1]]] } },
        { goc: 't2.l4', focus: F(A - 1.5, 0.7, -1.4, 3.3, 0, 6), do: [['fly', 'butlong', [A + 1.78, 0.88, -1.72], [A + 1.2, 1.4], 1.6], ['pose', 'ngo', 'holdShow', [A - 0.7, 1.6], true], ['delay', 1300, ['pose', 'ngo', 'pointAt', [A - 1.2, 0.0], true]], ...tho(2)] },
        { goc: 't2.l5', focus: F(A + 0.15, 0.8, -1.7, 3.0, 0, 5), do: [['pose', 'sao', 'pointAt', [A - 0.7, 0.6], true], ['delay', 1300, ['pose', 'sao', 'cheer', [A + 0.2, 2], true]], ['pose', 'ngo', 'idle', [A - 0.1, 0.8]], ['pose', 'com', 'idle', [A + 0.3, 1.0]], ...[1, 2, 3].map((k) => ['delay', 200 + k * 600, ['emit', 'sparkle', { at: `ho${k}`, d: [0, 0, 0.05] }, { n: 10, area: [0.14, 0.3, 0.02] }]])] },
        { goc: 't2.l6', focus: F(A + 0.75, 0.68, -1.5, 2.5, 0, 6), do: [['pose', 'com', 'cheer', [A + 0.75, 2], true], ['delay', 1300, ['pose', 'com', 'reachTouch', [A + 0.3, 0.2], true]], ['pose', 'na', 'cheer', [A + 1.6, 1.2]], ['pose', 'ngo', 'clap', [A + 0.1, 0.8]]] },
      ] },
    { zone: 'a', light: 'dusk', title: 'Lắp kín hàng rào',
      camera: { target: [A + 0.45, 0.86, -1.5], yaw: 0, pitch: 7, dist: 4.1, fov: 41 }, close: F(A + 0.4, 0.74, -1.5, 3.3), travelMs: 1200,
      startActors: { com: { ...NHIN.com, yaw: -10 }, na: { ...NHIN.na, yaw: -18 }, ngo: { ...NHIN.ngo, yaw: 14 }, sao: { x: A + 0.15, y: 1.04, z: -1.6, yaw: 0 }, butlong: { x: A + 1.78, y: 0.88, z: -1.72, yaw: -12 } },
      setup: [...namCho, ...nguGa, ['put', 'hat', HAT, [0, 0, -14], 0, 0], ['glow', 'hat', 0, 0]],
      cham: [{ goc: 't3.c1', at: { at: 'ho2', d: [0, 0.2, 0.1] }, tu: 2 }, { goc: 't3.c2', at: 'sao', d: [0, 0.32, 0], tu: 3, pose: 'cheer' }],
      beats: [
        { goc: 't3.l1', do: [...nguGa, ['pose', 'com', 'pointAt', [A + 0.35, -0.6]], ['pose', 'na', 'idle', [A + 1.6, 0.8]], ['pose', 'ngo', 'idle', [A + 0.1, 0.6]]] },
        { goc: 't3.l2', do: [['pose', 'com', 'reachTouch', [A + 0.3, -0.4]]],
          interactive: { type: 'tap', goc: 't3.v1', focus: F(A + 0.45, 0.62, -1.7, 3.35, 0, 9),
            targets: [...[1, 2, 3].map((k) => ({ at: { at: `ho${k}`, d: [0, 0.0, 0.03] }, size: 84, do: lap(k) })), { at: [A + 2.02, 0.5, -1.97], size: 62, sai: true }],
            onDone: [['delay', 850, ['pose', 'com', 'cheer', [A + 0.9, 2]]], ['delay', 850, ['pose', 'ngo', 'cheer', [A - 0.4, 2]]], ['delay', 850, ['pose', 'na', 'cheer', [A + 2.3, 2]]], ['delay', 850, ['pose', 'sao', 'cheer', [A + 0.2, 2]]]] } },
        { goc: 't3.l3', focus: F(A - 1.05, 0.66, -1.6, 4.0, 0, 7), do: [...lapKin, ['pose', 'com', 'clap', [A + 0.3, 1.4]], ['pose', 'ngo', 'idle', [A - 1.4, 0.6]], ['pose', 'sao', 'idle', [A - 0.4, 1.4]], ...tho(3), ...[1, 2, 3].map((k) => ['delay', 200 + k * 500, ['emit', 'sparkle', { at: `ho${k}`, d: [0, 0, 0.05] }, { n: 9, area: [0.14, 0.3, 0.02] }]])] },
        { goc: 't3.l4', focus: F(A + 1.95, 0.44, -1.6, 1.9, 0, 10), do: [['fly', 'butlong', [A + 1.78, 1.5, -1.85], [A + 1.9, 1.0]], ['glow', 'hat', 1, 900, 0], ['fx', { at: HAT, d: [0, 0.08, 0.05] }], ['emit', 'light', 'hat', { ms: 2000, rate: 6, area: [0.08, 0.06, 0.04] }], ['delay', 900, ['put', 'hat', { at: HAT, d: [0, 0.16, 0.08] }, [0, 0, 0], 900, 0.03]], ['pose', 'na', 'gasp', [A + 1.9, 0.6]]] },
        { goc: 't3.l5', focus: F(A + 2.0, 0.68, -1.5, 2.6, 0, 5), do: [['fly', 'butlong', [A + 1.78, 0.88, -1.72], [A + 1.9, 1.4], 1.4], ['pose', 'na', 'cheer', [A + 2.2, 2], true], ['delay', 1200, ['pose', 'na', 'wave', [A + 2.0, 2], true]], ['pose', 'com', 'cheer', [A + 1.4, 1.8]], ['put', 'hat', { at: HAT, d: [0, 0.16, 0.08] }, [0, 0, 0], 0, 0]] },
        { goc: 't3.l6', focus: F(A - 1.5, 0.7, -1.4, 3.3, 0, 6), do: [['pose', 'ngo', 'cheer', [A - 0.7, 1.8], true], ['delay', 1300, ['pose', 'ngo', 'clap', [A - 0.9, 1.4], true]], ...tho(2)] },
      ] },
    { zone: 'b', light: 'dusk', title: 'Lo trước khi muộn',
      camera: { target: [B - 0.1, 1.24, -1.7], yaw: 0, pitch: 4, dist: 5.6, fov: 41 }, close: F(B + 0.2, 0.9, -1.8, 3.4), travelMs: 5400,
      startActors: { baccu: { x: B + 0.3, z: -2.0, yaw: -4 }, na: { x: B - 0.75, z: -1.8, yaw: 22 }, ngo: { x: B - 1.55, z: -1.72, yaw: 30 }, com: { x: B + 1.35, z: -1.85, yaw: -20 }, sao: { x: B - 1.2, y: 1.12, z: -2.35, yaw: 15 }, butlong: { x: B + 0.86, y: 1.0, z: -2.95, yaw: -10 } },
      setup: [...lapKin, ['hide', 'hat'], ['glow', 'den/bong', 1, 0]],
      cham: [{ goc: 't4.c1', at: 'baccu', d: [0, 0.62, 0], tu: 1 }, { goc: 't4.c2', at: 'na', d: [0, 0.5, 0], tu: 4 }],
      beats: [
        { goc: 't4.l1', focus: F(B - 0.3, 0.98, -1.9, 3.7, 0, 5), do: [['pose', 'baccu', 'holdShow', [B + 0.2, 2], true], ['delay', 2000, ['pose', 'baccu', 'pointAt', [B - 1.2, 1.0], true]], ['pose', 'com', 'idle', [B + 0.8, 0.6]], ['face', 'na', [B + 0.2, 0.2]], ['face', 'ngo', [B + 0.2, 0.0]]] },
        { goc: 't4.l2', focus: F(B - 0.9, 0.7, -1.8, 2.45, 0, 5), do: [['pose', 'na', 'holdShow', [B - 0.5, 1.6], true], ['delay', 1500, ['pose', 'na', 'gasp', [B - 0.4, 1.6], true]], ['pose', 'baccu', 'idle', [B - 0.4, 0.6]]] },
        { goc: 't4.l3', focus: F(B + 0.42, 0.84, -1.9, 2.95, 0, 5), do: [['pose', 'baccu', 'wave', [B + 0.4, 2], true], ['delay', 1400, ['pose', 'baccu', 'pointAt', [B + 0.8, 1.2], true]], ['pose', 'com', 'idle', [B + 0.8, 0.8]], ['pose', 'na', 'idle', [B - 0.2, 1.0]], ...chop(300, 2)] },
        { goc: 't4.l4', focus: F(B + 1.5, 1.04, -2.0, 3.35, 0, 3), do: [['pose', 'com', 'pointAt', [B + 1.9, -0.9], true], ...chop(200, 5)],
          interactive: { type: 'tap', hint: '👉 Chỉ bóng đèn chập chờn', targets: [{ at: { at: 'mocden', d: [0, -0.26, 0] }, size: 78, do: [['fx', { at: 'mocden', d: [0, -0.26, 0.08] }], ...chop(300, 1)] }], onDone: [['pose', 'com', 'wave', [B + 1.4, 2], true], ['pose', 'baccu', 'clap', [B + 0.8, 1.4]]] } },
        { goc: 't4.l5', focus: F(B - 1.2, 0.84, -2.0, 2.75, 0, 5), do: [['fly', 'sao', [B - 1.15, 1.0, -2.15], [B - 1.0, 1.6], 1.4], ['delay', 500, ['pose', 'sao', 'cheer', [B - 1.0, 1.8], true]], ['pose', 'na', 'idle', [B - 0.8, 1.6]], ['pose', 'ngo', 'clap', [B - 1.2, 1.4]]] },
        { goc: 't4.l6', focus: F(B - 0.9, 0.7, -1.8, 2.45, 0, 5), do: [['pose', 'na', 'cheer', [B - 0.6, 2], true], ['delay', 1300, ['pose', 'na', 'clap', [B - 0.4, 1.6], true]], ['pose', 'baccu', 'clap', [B - 0.2, 1.2]], ['pose', 'ngo', 'cheer', [B - 1.2, 2]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'night', travelMs: 5200, ban: { na: { x: -1.78, z: -1.2, yaw: 35 }, ngo: { x: -2.5, z: -1.05, yaw: 40 } }, sao: { x: -1.63, y: 1.25, z: -1.75 } }),
  ],
};
