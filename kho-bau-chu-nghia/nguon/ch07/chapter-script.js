// Chương 7 · Uống Nước Nhớ Nguồn.  a: giếng đá cuội trắng trên đảo (x -12) · b: nhà Cốm, bữa cơm rồi sáng hôm sau Ba chở đi học (x 0) · c: bến thuyền thúng, hải đăng (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, HAT = { at: 'hondahat', d: [0, 0.075, 0] };
const BIN = { x: A - 1.06, z: -1.24, yaw: 22 }, COM = { x: A + 1.04, z: -1.38, yaw: -28 }, MAY = { x: A + 1.78, z: -1.5, yaw: -22 }, SAO = { x: A - 1.95, y: 1.22, z: -1.95, yaw: 18 }, BUT = { x: A + 2.95, y: 1.1, z: -2.2, yaw: -20 };
const f = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const VET = { b1: [-0.69, 0.34, 0.37], b2: [-0.47, 0.17, 0.61], b5: [0.53, 0.31, 0.58], b3: [-0.18, 0.32, 0.75], b4: [0.18, 0.16, 0.75] };   // vết bụi nhìn từ tâm giếng
const lau = (k, t0, an = 6) => [...Array.from({ length: an }, (_, i) => ['delay', t0 + i * 230, ['put', 'khanlau', { at: 'gieng', d: [VET[k][0] + (i % 2 ? 0.05 : -0.05), VET[k][1] + (i % 3) * 0.015, VET[k][2] + 0.03] }, [0, 0, i % 2 ? 10 : -10], 220, 0]]), ['delay', t0 + 260, ['size', `bui/${k}`, 0.02, an * 230 - 300, 1]], ['delay', t0 + an * 230, ['hide', `bui/${k}`]], ['delay', t0 + an * 230, ['emit', 'sparkle', { at: 'gieng', d: VET[k] }, { n: 7, area: [0.08, 0.06, 0.02] }]]];
const ROT = { at: 'bin', d: [-0.27, -0.07, 0.30] };   // bình nghiêng rót vào ly
const het = (...k) => k.map((x) => ['hide', `bui/${x}`]);
const TAY = { ly: { at: 'bin', d: [-0.125, -0.30, 0.25] }, hoa: { at: 'bin', d: [0.11, -0.27, 0.26] } };
const quaTay = [['put', 'ly', TAY.ly, [0, 0, 0], 0, 0], ['put', 'hoa', TAY.hoa, [0, 0, 0], 0, 0]];
export const CHAPTER_SCRIPT = {
  n: 7, id: 'chunghia-ch07', v: 1, icon: '💧',
  cast: ['may', 'bin', 'me', 'ba'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    hat: { at: HAT, rot: [0, 0, -14], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    bui: { zone: 'a', at: 'gieng' },
    ly: { zone: 'a', at: 'oly', glass: ['coc'], hold: { socket: 'FRONT', offset: [0.10, -0.06, 0.20] } },
    hoa: { zone: 'a', at: 'ohoa', hold: { socket: 'FRONT', offset: [-0.12, -0.03, 0.20] } },
    khan: { zone: 'a', at: 'okhan', rot: [0, -30, 0] },
    khanlau: { zone: 'a', at: { at: 'gieng', d: [VET.b1[0], VET.b1[1], VET.b1[2] + 0.03] }, hold: { socket: 'R', offset: [0, -0.03, 0.03] } },
    gao: { zone: 'a', at: [MAY.x, 0.4, MAY.z + 0.3], hold: { socket: 'FRONT', offset: [0, 0.0, 0.2] } },
    binh: { zone: 'a', at: { at: 'chobinh', d: [0, 0.075, 0] }, rot: [0, 180, 0], hold: { socket: 'FRONT', offset: [0.02, 0.06, 0.2], euler: [0, 180, 0] } },
    bat: { zone: 'b', at: 'chobat', hold: { socket: 'FRONT', offset: [0, 0.02, 0.2] } },
    mu: { zone: 'b', at: [B + 2.5, 0.8, -1.4], hidden: true, hold: { socket: 'FRONT', offset: [0, 0.10, 0.2] } },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'morning', title: 'Giếng đá Đảo Khởi Đầu',
      camera: { target: [A + 0.12, 1.06, -1.3], yaw: 0, pitch: 5, dist: 4.7, fov: 41 }, close: f(A, 0.85, -1.3, 3.2),
      startActors: { bin: BIN, com: COM, may: MAY, sao: SAO, butlong: BUT },
      setup: [['hold', 'may', 'gao'], ['hold', 'bin', 'khanlau']],
      cham: [{ goc: 't1.c1', at: 'gieng', d: [-0.35, 0.36, 0.72], tu: 1 }, { goc: 't1.c2', at: 'bin', d: [0, 0.5, 0], tu: 0 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A + 3.2, 3.6, -2.4], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', HAT, [0, 0, -14], 2300, 0.5]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', HAT]], ['pose', 'com', 'gasp', [A + 1.35, 0.4]], ['pose', 'may', 'pointAt', [A + 1.4, 0.4]], ['pose', 'bin', 'idle', [A - 0.5, 1.4]]] },
        { goc: 't1.l2', focus: f(A - 0.45, 0.74, -1.35, 2.55, 2, 12), do: [['pose', 'bin', 'bendPull', [A - 0.55, -0.7]], ['emit', 'sparkle', { at: 'gieng', d: [0, 0.5, 0.05] }, { ms: 2600, rate: 7, area: [0.3, 0.02, 0.25] }], ['pose', 'com', 'idle', 'bin'], ['pose', 'may', 'idle', [A + 1.2, 1.0]]] },
        { goc: 't1.l3', focus: f(A + 1.3, 0.8, -1.3, 2.45, -3), do: [['pose', 'may', 'holdShow', [A + 1.5, 1.2], true], ['pose', 'com', 'clap', [A + 1.35, 0.6]]] },
        { goc: 't1.l4', focus: f(A - 0.6, 0.82, -1.3, 2.5, 3), do: [['pose', 'bin', 'pointAt', [A - 0.5, 0.6], true], ['delay', 1700, ['pose', 'bin', 'idle', [A - 0.8, 1.2], true]], ['face', 'com', 'bin']] },
        { goc: 't1.l5', focus: f(A - 1.4, 0.98, -1.5, 2.75, 3, 5), do: [['pose', 'sao', 'cheer', [A - 1.5, 1.6], true], ['delay', 1500, ['pose', 'sao', 'pointAt', [A - 0.6, 0.6], true]], ['pose', 'bin', 'idle', [A - 1.0, 1.2]]] },
        { goc: 't1.l6', focus: f(A + 0.45, 0.84, -1.3, 2.8, -2), do: [['pose', 'com', 'wave', [A + 0.4, 0.6], true], ['delay', 1500, ['pose', 'com', 'cheer', [A + 0.7, 1.4], true]], ['pose', 'may', 'idle', [A + 1.3, 1.0]], ['pose', 'bin', 'wave', [A - 0.5, 0.6]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Bin lau giếng',
      camera: { target: [A - 0.3, 1.04, -1.3], yaw: 3, pitch: 6, dist: 4.3, fov: 41 }, close: f(A - 0.3, 0.82, -1.3, 2.9), travelMs: 1800,
      startActors: { bin: BIN, com: COM, may: MAY, sao: SAO, butlong: BUT },
      setup: [['put', 'hat', HAT, [0, 0, -14], 0, 0], ['hold', 'may', 'gao'], ['drop', 'bin'], ['put', 'khanlau', { at: 'gieng', d: [VET.b1[0], VET.b1[1], VET.b1[2] + 0.03] }, [0, 0, 0], 0, 0]],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0] }, { goc: 't2.c2', at: 'may', d: [0, 0.42, 0], tu: 0 }],
      beats: [
        { goc: 't2.l1', focus: f(A - 0.5, 0.52, -1.2, 2.3, 4, 10), do: [['pose', 'bin', 'reachTouch', [A - 0.62, -0.75]], ...lau('b1', 500), ...lau('b2', 2300)] },
        { goc: 't2.l2', focus: f(A - 1.0, 0.8, -1.3, 2.15, 3), do: [...het('b1', 'b2'), ['put', 'khanlau', { at: 'gieng', d: VET.b1 }, [0, 0, 0], 0, 0], ['hold', 'bin', 'khanlau'], ['pose', 'bin', 'cheer', [A - 0.8, 1.2], true], ['delay', 1300, ['pose', 'bin', 'idle', [A - 0.7, 1.2], true]]] },
        { goc: 't2.l3', focus: f(A + 1.3, 0.82, -1.3, 2.45, -3), do: [['pose', 'may', 'gasp', [A + 0.8, 0.8], true], ['pose', 'com', 'idle', [A + 0.5, 0.6]]] },
        { goc: 't2.l4', focus: f(A + 1.2, 0.82, -1.3, 2.4, -4), do: [['pose', 'com', 'pointAt', [A + 0.3, 0.2], true], ['delay', 1900, ['pose', 'com', 'holdShow', [A + 0.6, 1.2], true]], ['pose', 'may', 'idle', [A + 1.3, 1.0]], ['pose', 'bin', 'idle', [A - 0.4, 0.8]]] },
        { goc: 't2.l5', focus: f(A + 2.05, 0.87, -1.6, 2.9, -4, 5), do: [['pose', 'butlong', 'pointAt', [A + 1.9, 0.8], true], ['delay', 1900, ['pose', 'butlong', 'wave', [A + 1.9, 1.4], true]], ['pose', 'may', 'idle', [A + 1.9, 0.8]], ['pose', 'com', 'idle', [A + 1.6, 1.0]]] },
        { goc: 't2.l6', focus: f(A - 1.4, 0.98, -1.5, 2.75, 3, 5), do: [['pose', 'sao', 'pointAt', [A - 1.3, 1.4], true], ['delay', 1400, ['pose', 'sao', 'wave', [A - 1.3, 1.6], true]], ['pose', 'bin', 'idle', [A - 1.0, 1.2]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Cảm ơn Bin',
      camera: { target: [A - 0.1, 0.62, -1.1], yaw: 0, pitch: 13, dist: 2.35, fov: 41 }, close: f(A - 0.3, 0.8, -1.3, 2.9), travelMs: 1800,
      startActors: { bin: BIN, com: COM, may: MAY, sao: SAO, butlong: BUT },
      setup: [['put', 'hat', HAT, [0, 0, -14], 0, 0], ['hold', 'may', 'gao'], ...het('b1', 'b2'), ['drop', 'bin'], ['hide', 'khanlau']],
      cham: [{ goc: 't3.c1', at: 'ly', d: [0, 0.22, 0], tu: 0, den: 0 }, { goc: 't3.c2', at: 'hoa', d: [0.05, 0.2, 0], tu: 0, den: 0 }, { goc: 't3.c3', at: 'khan', d: [-0.04, 0.15, 0], tu: 0, den: 0 }],
      beats: [
        { goc: 't3.l1', do: [['pose', 'com', 'pointAt', [A + 0.5, -0.4]], ['delay', 500, ['emit', 'sparkle', 'ly', { n: 6, area: [0.05, 0.08, 0.03] }]], ['delay', 1200, ['emit', 'sparkle', 'hoa', { n: 6, area: [0.06, 0.05, 0.03] }]], ['delay', 1900, ['emit', 'sparkle', 'khan', { n: 6, area: [0.07, 0.04, 0.03] }]], ['pose', 'bin', 'idle', [A - 0.7, 1.0]]] },
        { goc: 't3.l2', do: [['pose', 'bin', 'holdShow', [A - 0.75, 1.2]]],
          interactive: { type: 'drag', goc: 't3.v1', focus: f(A - 0.3, 0.68, -1.1, 2.4, 0, 10), items: [
            { prop: 'ly', to: TAY.ly, rot: [0, 0, 0], size: 76, goalSize: 62, snap: 46, grab: [0, 0.07, 0], do: [['emit', 'sparkle', 'ly', { n: 8, area: [0.05, 0.05, 0.03] }]] },
            { prop: 'hoa', to: TAY.hoa, rot: [0, 0, 0], size: 76, goalSize: 62, snap: 46, grab: [0.03, 0.05, 0], do: [['emit', 'hearts', 'hoa', { n: 3 }]] },
            { prop: 'khan', to: { at: 'gieng', d: VET.b5 }, rot: [70, 45, 0], size: 76, goalSize: 68, snap: 48, grab: [0, 0.03, 0], do: [['hide', 'khan'], ['show', 'khanlau'], ...lau('b4', 40, 3), ...lau('b3', 740, 3), ['delay', 1440, ['put', 'khanlau', { at: 'gieng', d: [0.40, 0.55, 0.47] }, [0, 0, 0], 300, 0.05]]] }],
            settleMs: 1500, onDone: [...quaTay, ['pose', 'bin', 'holdShow', [A - 0.75, 1.2]], ['delay', 500, ['walk', 'com', [A - 1.8, -0.98], [A - 1.2, -0.4], 2.3]]] } },
        { goc: 't3.l3', focus: f(A - 1.35, 0.7, -1.1, 2.4, 0, 7), do: [...het('b3', 'b4'), ['hide', 'khan'], ['show', 'khanlau'], ['put', 'khanlau', { at: 'gieng', d: [0.40, 0.55, 0.47] }, [0, 0, 0], 0, 0], ...quaTay, ['pose', 'bin', 'holdShow', [A - 1.3, 0.8]], ['walk', 'com', [A - 1.8, -0.98], [A - 1.2, -0.4], 2.3], ['delay', 700, ['hold', 'com', 'binh']], ['delay', 720, ['pose', 'com', 'holdShow', [A - 1.25, -0.5]]], ['delay', 1500, ['drop', 'com']], ['delay', 1520, ['pose', 'com', 'reachTouch', [A - 1.25, -0.5]]], ['delay', 1500, ['put', 'binh', ROT, [0, 180, -52], 500, 0.05]], ['delay', 2000, ['emit', 'pour', { at: 'bin', d: [-0.155, -0.09, 0.28] }, { ms: 1100, rate: 26 }]], ['delay', 3300, ['put', 'binh', ROT, [0, 180, 0], 400, 0]], ['delay', 3750, ['hold', 'com', 'binh']], ['delay', 3770, ['pose', 'com', 'holdShow', [A - 1.2, -0.2]]], ['delay', 3800, ['emit', 'hearts', { at: 'bin', d: [0, 0.35, 0] }, { n: 3 }]]] },
        { goc: 't3.l4', focus: f(A + 1.2, 0.66, -1.1, 2.4, -3, 8), do: [['drop', 'com'], ['put', 'binh', { at: 'chobinh', d: [0, 0.075, 0] }, [0, 180, 0], 0, 0], ['walk', 'com', [COM.x, COM.z], [A + 0.55, -0.6], 2.6], ['delay', 1700, ['pose', 'com', 'reachTouch', [A + 0.6, -0.7]]], ...lauNot(1700), ['delay', 3000, ['glow', 'hat', 0.8, 900, 0]], ['delay', 3000, ['fx', HAT]], ['delay', 3100, ['emit', 'light', 'hat', { ms: 2000, rate: 6, area: [0.08, 0.06, 0.04] }]]] },
        { goc: 't3.l5', focus: f(A - 1.0, 0.78, -1.2, 2.1, 2), do: [...het('b5'), ['glow', 'hat', 0.6, 0, 0], ...quaTay, ['pose', 'bin', 'holdShow', [A - 0.85, 1.2], true]] },
        { goc: 't3.l6', focus: f(A - 0.2, 0.95, -1.5, 3.3, 0, 5), do: [['pose', 'sao', 'cheer', [A - 1.4, 1.6], true], ['face', 'com', [A + 0.7, 1.4]], ['put', 'hat', { at: 'com', d: [-0.05, -0.12, 0.26] }, [0, 0, 0], 900, 0.25], ['delay', 1050, ['hold', 'com', 'hat']], ['delay', 1060, ['pose', 'com', 'holdShow', [A + 0.7, 1.4]]], ['pose', 'may', 'cheer', [A + 1.2, 1.4]], ['emit', 'hearts', { at: 'bin', d: [0, 0.95, 0] }, { n: 4 }]] },
      ] },
    { zone: 'b', light: 'golden', title: 'Con cảm ơn ạ',
      camera: { target: [B - 0.15, 1.12, -1.3], yaw: 0, pitch: 5, dist: 5.1, fov: 41 }, close: f(B - 0.8, 0.95, -1.6, 3.1), travelMs: 5400,
      startActors: { me: { x: B - 1.93, z: -1.45, yaw: 40 }, com: { x: B - 0.87, z: -2.17, yaw: -8 }, ba: { x: B + 0.22, z: -1.72, yaw: -30 }, sao: { x: B + 1.6, y: 1.42, z: -0.15, yaw: -15 }, butlong: { x: B + 3.98, y: 1.12, z: 0.25, yaw: -25 } },
      setup: [['hide', 'hat'], ['hold', 'me', 'bat'], ['hide', 'mu'], ['drop', 'ba'], ['emit', 'steam', 'noi', { loop: true, rate: 1.6, area: [0.05, 0.02, 0.04] }]],
      cham: [{ goc: 't4.c1', at: 'butlong', d: [0, 0.42, 0], tu: 2 }, { goc: 't4.c2', at: 'banan', d: [0.36, 0.28, 0], tu: 0, den: 1 }],
      beats: [
        { goc: 't4.l1', focus: f(B - 1.05, 0.98, -1.5, 3.3, 3, 6), do: [['pose', 'me', 'holdShow', [B - 1.5, 0.6], true], ['pose', 'com', 'idle', [B - 1.3, 0.2]], ['pose', 'ba', 'idle', [B - 0.4, 1.0]], ['fly', 'sao', [B + 1.6, 1.42, -1.9], [B + 1.0, 1.0], 0.9], ['fly', 'butlong', [B + 3.98, 1.12, -1.7], [B + 3.2, 1.0], 0.9]] },
        { goc: 't4.l2', focus: f(B - 0.87, 0.80, -1.9, 2.6, 0, 8), do: [['drop', 'me'], ['put', 'bat', 'chobat', [0, 0, 0], 700, 0.15], ['pose', 'com', 'cheer', [B - 1.0, 1.4], true], ['delay', 1100, ['pose', 'com', 'clap', [B - 1.2, 0.6], true]], ['delay', 700, ['pose', 'me', 'idle', [B - 1.4, 0.2]]]] },
        { goc: 't4.l3', focus: f(B + 2.25, 0.98, -1.2, 3.4, -3, 6), do: [['light', 'morning', 1200], ['put', 'bat', 'chobat', [0, 0, 0], 0, 0], ['walk', 'ba', [B + 2.95, -1.66], [B + 2.6, 1.0], 2.4], ['walk', 'com', [B + 1.62, -0.95], [B + 1.9, 0.6], 2.6], ['delay', 1200, ['walk', 'me', [B + 1.2, -1.72], [B + 1.7, 0.6], 2.0]], ['fly', 'sao', [B + 2.05, 1.28, -2.25], [B + 1.9, 1.2], 1.2], ['delay', 2500, ['show', 'mu']], ['delay', 2500, ['hold', 'ba', 'mu']], ['delay', 2550, ['pose', 'ba', 'holdShow', [B + 2.6, 0.8], true]]] },
        { goc: 't4.l4', focus: f(B + 2.1, 0.88, -1.1, 2.9, -3, 6), do: [['show', 'mu'], ['hold', 'ba', 'mu'], ['pose', 'ba', 'holdShow', [B + 2.5, 0.8]], ['pose', 'com', 'cheer', [B + 1.75, 0.9], true], ['delay', 1200, ['pose', 'com', 'clap', [B + 1.9, 0.6], true]]] },
        { goc: 't4.l5', focus: f(B + 2.75, 0.94, -1.3, 3.3, -4, 5), do: [['pose', 'butlong', 'pointAt', [B + 2.8, 0.8], true], ['delay', 1500, ['pose', 'butlong', 'wave', [B + 3.0, 1.4], true]], ['pose', 'ba', 'idle', [B + 2.9, 0.8]]] },
        { goc: 't4.l6', focus: f(B + 1.85, 0.94, -1.2, 3.0, 1, 5), do: [['pose', 'me', 'clap', [B + 1.1, 1.0], true], ['delay', 1200, ['pose', 'me', 'wave', [B + 1.1, 1.0], true]], ['pose', 'com', 'wave', [B + 1.1, 0.8]], ['emit', 'hearts', { at: 'me', d: [0.1, 1.25, 0] }, { n: 4 }]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200 }),
  ],
};
function lauNot(t0) { return [['delay', t0 - 400, ['put', 'khanlau', { at: 'gieng', d: [0.55, 0.40, 0.56] }, [0, 0, 0], 300, 0.05]], ...[0, 1, 2, 3].map((i) => ['delay', t0 + i * 260, ['put', 'khanlau', { at: 'gieng', d: [0.50 + (i % 2 ? 0.07 : -0.05), 0.36, 0.60 + (i % 2 ? -0.05 : 0.03)] }, [0, 0, i % 2 ? 10 : -10], 240, 0]]), ['delay', t0, ['size', 'bui/b5', 0.02, 900, 1]], ['delay', t0 + 920, ['hide', 'bui/b5']], ['delay', t0 + 900, ['emit', 'sparkle', { at: 'gieng', d: [0, 0.4, 0.72] }, { n: 18, area: [0.5, 0.15, 0.05] }]]]; }
