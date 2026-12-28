// Chương 24 · Đói Cho Sạch, Rách Cho Thơm.  a: phố cổ tường vàng, ghế đá dưới cây lá đỏ (x -12) · b: tiệm bánh góc phố (x 0) · c: ngõ nhỏ giàn hoa sử quân tử (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, VI = [A + 0.60, 0.006, -0.84], TREN = { at: 'ghe', d: [0.12, 0.03, 0.06] }, HAT = [A + 0.98, 0.045, -0.80];
const f = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const bang = (k) => ({ at: 'ghe', d: [(k - 2) * 0.55, 0, 0.03] }), CAM = { at: 'me', d: [0.03, -0.24, 0.27] };
const nghi = (t0 = 0) => [['put', 'nghi', { at: 'ti', d: [0.34, 0.24, -0.12] }, [0, 0, 0], 0, 0], ['size', 'nghi', 0.02, 0], ['show', 'nghi'], ['delay', t0 + 60, ['size', 'nghi', 1, 450, 0.02]], ['delay', t0 + 700, ['turn', 'nghi', [0, 0, 5], 600, [0, 0, 0]]], ['delay', t0 + 1400, ['turn', 'nghi', [0, 0, -4], 900, [0, 0, 5]]]];
const baBang = [1, 2, 3].flatMap((k) => [['show', `cach${k}`], ['size', `cach${k}`, 1, 0]]), catBang = [1, 2, 3].map((k) => ['hide', `cach${k}`]);
const nhun = (k, t0 = 0) => [['delay', t0, ['size', `cach${k}`, 1.1, 220, 1]], ['delay', t0 + 520, ['size', `cach${k}`, 1, 260, 1.1]]];
const lac = (k) => [['turn', `cach${k}`, [-7, 0, 7], 110], ['delay', 120, ['turn', `cach${k}`, [-7, 0, -7], 170, [-7, 0, 7]]], ['delay', 300, ['turn', `cach${k}`, [-7, 0, 0], 130, [-7, 0, -7]]]];
const meCam = [['put', 'vi', VI, [0, -8, 0], 0, 0], ['hold', 'me', 'vi']];
export const CHAPTER_SCRIPT = {
  n: 24, id: 'chunghia-ch24', v: 1, icon: '👛',
  cast: ['ti', 'me', 'covi'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    vi: { zone: 'a', at: VI, rot: [0, -8, 0], hold: { socket: 'FRONT', offset: [0, 0.02, 0.2], euler: [62, 0, 0] } },
    hat: { at: TREN, rot: [0, 0, -14], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    nghi: { zone: 'a', at: [A - 1.3, 0.8, -0.6], hidden: true },
    cach1: { zone: 'a', at: bang(1), rot: [-7, 0, 0], hidden: true },
    cach2: { zone: 'a', at: bang(2), rot: [-7, 0, 0], hidden: true },
    cach3: { zone: 'a', at: bang(3), rot: [-7, 0, 0], hidden: true },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'golden', title: 'Ghế đá dưới cây',
      camera: { target: [A + 0.1, 1.16, -1.1], yaw: 0, pitch: 3, dist: 5.2, fov: 41 }, close: { target: [A, 0.86, -1.0], yaw: 0, pitch: 6, dist: 3.4, fov: 41 },
      startActors: { ti: { x: A - 1.72, z: -0.62, yaw: 18 }, me: { x: A - 1.0, z: -0.78, yaw: 12 }, com: { x: A + 1.62, z: -0.86, yaw: -28 }, sao: { x: A + 1.05, y: 1.32, z: -1.45, yaw: -15 }, butlong: { x: A + 2.55, y: 0.95, z: -1.15, yaw: -20 } },
      cham: [{ goc: 't1.c1', at: 'sao', d: [0, 0.3, 0], tu: 3 }, { goc: 't1.c2', at: 'ghe', d: [-0.35, 0.12, 0.1], tu: 0, den: 3 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A + 2.2, 3.2, -2.0], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', TREN, [0, 0, -14], 2300, 0.5]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', TREN]], ['emit', 'leaves', [A - 0.8, 2.0, -1.6], { ms: 5000, rate: 2, area: [1.4, 0.2, 0.4] }], ['pose', 'com', 'gasp', [A + 0.9, 0.6]]] },
        { goc: 't1.l2', focus: f(A - 1.3, 0.84, -0.8, 2.7, 4), do: [['pose', 'ti', 'gasp', [A - 1.5, 2], true], ['delay', 1700, ['pose', 'ti', 'holdShow', [A - 1.5, 2], true]], ...nghi(200), ['pose', 'me', 'idle', [A - 1.35, 0.8]]] },
        { goc: 't1.l3', focus: f(A - 1.2, 0.96, -0.85, 2.7, 4, 5), do: [['hide', 'nghi'], ['pose', 'me', 'holdShow', [A - 1.35, 1.2], true], ['delay', 1500, ['pose', 'me', 'wave', [A - 1.35, 1.2], true]], ['pose', 'ti', 'idle', [A - 1.2, 1.0]]] },
        { goc: 't1.l4', focus: f(A + 0.70, 0.36, -0.95, 1.85, -3, 13), do: [['put', 'hat', HAT, [0, 0, -30], 900, 0.22], ['delay', 950, ['emit', 'sparkle', 'hat', { ms: 1500, rate: 6, area: [0.05, 0.03, 0.03] }]], ['delay', 700, ['glow', 'vi', 0.4, 700, 0]], ['delay', 1700, ['glow', 'vi', 0, 700, 0.4]], ['pose', 'com', 'idle', [A + 0.9, 0.3]]] },
        { goc: 't1.l5', focus: f(A + 0.95, 0.64, -1.0, 3.1, -4), do: [['put', 'hat', HAT, [0, 0, -30], 0, 0], ['fly', 'sao', [A + 0.72, 1.16, -1.0], [A + 0.7, 1.6]], ['pose', 'sao', 'pointAt', [A + 0.75, 0.6], true], ['delay', 1700, ['pose', 'sao', 'cheer', [A + 0.7, 2], true]], ['pose', 'com', 'gasp', [A + 1.0, 0.5]]] },
        { goc: 't1.l6', focus: f(A + 1.05, 0.60, -0.95, 2.8, -4), do: [['fly', 'sao', [A + 0.5, 1.12, -1.15], [A + 0.9, 1.4]], ['pose', 'com', 'cheer', [A + 1.3, 2], true], ['delay', 1300, ['pose', 'com', 'pointAt', [A + 0.9, 0.7], true]]] },
      ] },
    { zone: 'a', light: 'golden', title: 'Chiếc ví rơi',
      camera: { target: [A + 0.25, 1.0, -1.0], yaw: 0, pitch: 4, dist: 4.7, fov: 41 }, close: { target: [A, 0.86, -1.0], yaw: 0, pitch: 6, dist: 3.4, fov: 41 }, travelMs: 1800,
      startActors: { ti: { x: A - 0.30, z: -0.62, yaw: 40 }, me: { x: A - 1.0, z: -0.78, yaw: 20 }, com: { x: A + 1.62, z: -0.86, yaw: -28 }, sao: { x: A + 0.5, y: 1.25, z: -1.55, yaw: 0 }, butlong: { x: A + 2.55, y: 0.95, z: -1.15, yaw: -20 } },
      setup: [['put', 'hat', HAT, [0, 0, -30], 0, 0], ['hide', 'nghi'], ...catBang],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 3 }, { goc: 't2.c2', at: 'ti', d: [0, 0.42, 0], tu: 0, den: 3 }],
      beats: [
        { goc: 't2.l1', do: [['face', 'ti', [A + 0.5, 0.2]], ['delay', 900, ['pose', 'com', 'pointAt', [A + 0.9, 0.2]]], ['delay', 600, ['glow', 'vi', 0.35, 700, 0]], ['delay', 1700, ['glow', 'vi', 0, 700, 0.35]]] },
        { goc: 't2.l2', focus: f(A + 0.05, 0.62, -0.85, 2.65, 3, 8), do: [['pose', 'ti', 'pointAt', [A + 0.45, 0.2], true], ['delay', 1600, ['pose', 'ti', 'gasp', [A + 0.1, 1.6], true]], ...nghi(900), ['pose', 'com', 'idle', [A + 0.9, 0.8]]] },
        { goc: 't2.l3', focus: f(A - 0.80, 0.90, -0.85, 2.7, 3, 6), do: [['hide', 'nghi'], ['pose', 'me', 'holdShow', [A - 0.55, 1.0], true], ['delay', 1700, ['pose', 'me', 'wave', [A - 0.6, 1.0], true]], ['pose', 'ti', 'idle', [A - 0.7, 0.8]]] },
        { goc: 't2.l4', focus: f(A + 1.5, 0.92, -1.0, 2.9, -5), do: [['fly', 'butlong', [A + 1.68, 1.4, -1.5], [A + 1.1, 1.8], 2], ['delay', 540, ['fly', 'butlong', [A + 1.0, 0.86, -0.98], [A + 1.1, 1.8]]], ['delay', 600, ['pose', 'butlong', 'pointAt', [A + 1.3, 1.6], true]], ['delay', 2300, ['pose', 'butlong', 'cheer', [A + 1.2, 1.8], true]], ['pose', 'com', 'idle', [A + 1.35, 1.6]], ['walk', 'ti', [A - 1.66, -0.62], [A - 1.4, 1.2], 1.4]] },
        { goc: 't2.l5', focus: f(A + 0.18, 0.90, -1.1, 3.5, 0, 5), do: [['fly', 'butlong', [A + 1.55, 1.4, -1.5], [A + 1.6, 1.4], 2], ['delay', 520, ['fly', 'butlong', [A + 2.2, 0.98, -1.15], [A + 1.6, 1.4]]], ['fly', 'sao', [A + 0.28, 1.28, -1.5], [A + 0.3, 2]], ['pose', 'sao', 'cheer', [A + 0.3, 2], true], ...[1, 2, 3].flatMap((k) => [['delay', 60 + k * 300, ['show', `cach${k}`]], ['delay', 60 + k * 300, ['size', `cach${k}`, 1, 380, 0.05]], ['delay', 100 + k * 300, ['emit', 'sparkle', { at: 'ghe', d: [(k - 2) * 0.55, 0.3, 0.1] }, { n: 8, area: [0.15, 0.2, 0.02] }]]]), ['walk', 'ti', [A - 1.66, -0.62], [A - 1.0, 0.8], 1.4]] },
        { goc: 't2.l6', focus: f(A + 1.0, 0.80, -1.05, 2.8, -4), do: [...baBang, ['pose', 'com', 'inspectGlasses', [A + 1.2, 1.2], true], ['delay', 1300, ['pose', 'com', 'cheer', [A + 1.3, 1.8], true]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Chọn cách đúng',
      camera: { target: [A + 0.25, 1.02, -1.1], yaw: 0, pitch: 3, dist: 4.6, fov: 41 }, close: { target: [A - 0.5, 0.86, -0.9], yaw: 0, pitch: 6, dist: 3.4, fov: 41 }, travelMs: 1600,
      startActors: { ti: { x: A - 1.66, z: -0.62, yaw: 25 }, me: { x: A - 1.0, z: -0.78, yaw: 20 }, com: { x: A + 1.62, z: -0.86, yaw: -28 }, sao: { x: A + 0.28, y: 1.34, z: -1.6, yaw: 0 }, butlong: { x: A + 2.2, y: 0.98, z: -1.15, yaw: -20 } },
      setup: [['size', 'hat', 1, 0], ['put', 'hat', HAT, [0, 0, -30], 0, 0], ['put', 'vi', VI, [0, -8, 0], 0, 0], ['hide', 'nghi'], ...baBang],
      cham: [{ goc: 't3.c1', at: 'sao', d: [0, 0.3, 0], tu: 4, pose: 'cheer' }, { goc: 't3.c2', at: 'hat', d: [0, 0.14, 0.02], tu: 3, den: 3 }],
      beats: [
        { goc: 't3.l1', do: [...nhun(1, 1100), ...nhun(2, 2300), ...nhun(3, 3700), ['pose', 'com', 'inspectGlasses', [A + 1.2, 1.0]]],
          interactive: { type: 'tap', goc: 't3.v1', focus: f(A + 0.02, 0.88, -1.2, 3.25, 0, 3),
            targets: [
              { at: { at: 'cach1', d: [0, 0.29, 0.03] }, size: 92, sai: true, thu: nhun(1), do: lac(1) },
              { at: { at: 'cach2', d: [0, 0.29, 0.03] }, size: 92, sai: true, thu: nhun(2), do: lac(2) },
              { at: { at: 'cach3', d: [0, 0.29, 0.03] }, size: 92, thu: nhun(3), do: [['glow', 'cach3', 0.35, 400, 0], ['fx', { at: 'cach3', d: [0, 0.4, 0.05] }]] }],
            onDone: [['pose', 'com', 'cheer', [A + 1.2, 1.8]], ['pose', 'me', 'clap', [A - 0.4, 1.2]], ['delay', 700, ['size', 'cach1', 0.02, 350, 1]], ['delay', 700, ['size', 'cach2', 0.02, 350, 1]], ['delay', 1080, ['hide', 'cach1']], ['delay', 1080, ['hide', 'cach2']]] } },
        { goc: 't3.l2', focus: f(A - 0.25, 0.86, -0.9, 3.1, 0, 7), do: [['hide', 'cach1'], ['hide', 'cach2'], ['glow', 'cach3', 0, 300], ['walk', 'com', [A + 1.34, -0.14], [A, -0.1], 1.6], ['delay', 640, ['walk', 'com', [A - 0.22, -0.40], [A - 0.5, 0.9], 1.6]]],
          interactive: { type: 'drag', hint: '👛 Kéo ví đưa cho Mẹ', focus: f(A - 0.15, 0.62, -0.9, 3.0, 0, 7), items: [{ prop: 'vi', to: CAM, rot: [62, 12, 0], size: 84, goalSize: 80, snap: 48, do: [['hold', 'me', 'vi'], ['pose', 'me', 'holdShow', [A - 0.7, 1.4]]] }], doneText: '💛 Mẹ cùng Cốm đi trả ví!',
            onDone: [['pose', 'com', 'cheer', [A - 0.2, 1.6]], ['pose', 'ti', 'clap', [A - 1.0, 1.2]]] } },
        { goc: 't3.l3', focus: f(A - 0.1, 0.92, -0.85, 3.3, 0, 5), do: [['hide', 'cach3'], ['hide', 'cach1'], ['hide', 'cach2'], ...meCam, ['pose', 'me', 'holdShow', [A - 0.4, 1.0]], ['enter', 'covi', [A + 3.6, -0.35], [A, -0.35]], ['delay', 60, ['walk', 'covi', [A + 0.50, -0.42], [A - 0.1, 0.7], 2.3, 'gasp']], ['delay', 2600, ['pose', 'covi', 'bendPull', [A + 0.3, 0.8]]], ['delay', 3700, ['pose', 'covi', 'gasp', [A - 0.2, 0.5]]], ['face', 'com', [A + 0.7, 0.8]]] },
        { goc: 't3.l4', focus: f(A + 0.92, 0.62, -0.85, 2.45, -4, 8), do: [...meCam, ['glow', 'hat', 0.8, 900, 0], ['fx', 'hat'], ['emit', 'light', 'hat', { ms: 2000, rate: 6, area: [0.08, 0.06, 0.04] }], ['size', 'hat', 1.5, 900, 1], ['fly', 'sao', [A + 1.42, 1.08, -1.25], [A + 1.2, 0.8]], ['delay', 700, ['put', 'hat', [A + 1.12, 0.34, -0.74], [0, 0, 0], 900, 0.03]], ['pose', 'covi', 'idle', [A + 0.9, 0.6]]] },
        { goc: 't3.l5', focus: f(A - 0.72, 0.90, -0.8, 2.9, 0, 6), do: [['fly', 'sao', [A + 0.28, 1.34, -1.6], [A + 0.1, 2]], ['drop', 'me'], ['hold', 'covi', 'vi'], ['pose', 'covi', 'holdShow', [A - 0.1, 1.4]], ['delay', 1500, ['pose', 'covi', 'cheer', [A - 0.1, 1.4]]], ['pose', 'ti', 'cheer', [A - 1.4, 1.8], true], ['delay', 1700, ['pose', 'ti', 'pointAt', [A - 0.9, 1.0], true]], ['pose', 'me', 'clap', [A - 0.6, 1.2]]] },
        { goc: 't3.l6', focus: f(A - 0.6, 0.95, -0.75, 2.8, 3, 5), do: [['hold', 'covi', 'vi'], ['pose', 'covi', 'wave', [A - 0.1, 1.4]], ['pose', 'me', 'holdShow', [A - 0.6, 1.2], true], ['pose', 'ti', 'idle', [A - 1.2, 1.2]], ['pose', 'com', 'idle', [A - 0.5, 1.0]]] },
      ] },
    { zone: 'b', light: 'day', title: 'Nhặt được thì đưa người lớn',
      camera: { target: [B - 0.1, 1.32, -1.3], yaw: 0, pitch: 3, dist: 5.8, fov: 41 }, close: { target: [B, 0.95, -1.1], yaw: 0, pitch: 6, dist: 3.4, fov: 41 }, travelMs: 5400,
      startActors: { baccu: { x: B + 0.98, z: -0.72, yaw: -25 }, com: { x: B + 0.22, z: -0.55, yaw: 25 }, me: { x: B - 0.62, z: -0.72, yaw: 18 }, ti: { x: B - 1.38, z: -0.58, yaw: 25 }, sao: { x: B - 2.25, y: 1.2, z: -0.95, yaw: 25 }, butlong: { x: B + 1.95, y: 1.12, z: -1.0, yaw: -25 } },
      leave: [['drop', 'covi'], ['hide', 'vi'], ['leave', 'covi', [A - 3.8, -0.2]]], setup: [['hide', 'hat'], ['size', 'hat', 1, 0], ['hide', 'vi'], ['hide', 'nghi'], ...catBang],
      cham: [{ goc: 't4.c1', at: 'baccu', d: [0, 0.52, 0], tu: 0 }, { goc: 't4.c2', at: 'me', d: [0, 0.62, 0], tu: 1 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'baccu', 'holdShow', [B + 0.6, 1.8], true], ['delay', 1900, ['pose', 'baccu', 'pointAt', [B + 0.5, 1.4], true]], ['face', 'com', [B + 0.7, 0.6]], ['face', 'ti', [B - 0.4, 0.8]]] },
        { goc: 't4.l2', focus: f(B + 0.15, 0.84, -0.75, 2.7, 0, 6), do: [['pose', 'com', 'holdShow', [B + 0.45, 1.4], true], ['delay', 1700, ['pose', 'com', 'pointAt', [B - 0.2, 1.0], true]], ['pose', 'me', 'idle', [B - 0.2, 0.8]], ['pose', 'baccu', 'idle', [B + 0.5, 0.8]]] },
        { goc: 't4.l3', focus: f(B + 0.65, 0.84, -0.75, 2.8, -3, 6), do: [['pose', 'baccu', 'clap', [B + 0.6, 1.4], true], ['delay', 1500, ['pose', 'baccu', 'wave', [B + 0.6, 1.4], true]], ['pose', 'com', 'cheer', [B + 0.5, 1.4]]] },
        { goc: 't4.l4', focus: f(B - 0.28, 0.92, -0.75, 2.7, 3, 6), do: [['pose', 'me', 'clap', [B - 0.4, 1.4], true], ['delay', 1500, ['pose', 'me', 'holdShow', [B - 0.3, 1.2], true]], ['pose', 'com', 'idle', [B - 0.2, 1.0]], ['pose', 'ti', 'cheer', [B - 1.1, 1.2]], ['delay', 900, ['emit', 'hearts', { at: 'me', d: [0.35, 0.35, 0.1] }, { n: 4, area: [0.15, 0.05, 0.05] }]]] },
        { goc: 't4.l5', focus: f(B - 1.41, 0.96, -0.85, 3.0, 4, 5), do: [['fly', 'sao', [B - 2.08, 1.02, -0.75], [B - 1.8, 1.6]], ['pose', 'sao', 'pointAt', [B - 1.7, 1.4], true], ['delay', 1500, ['pose', 'sao', 'cheer', [B - 1.9, 1.8], true]], ['pose', 'ti', 'idle', [B - 1.8, 0.8]]] },
        { goc: 't4.l6', focus: f(B + 0.2, 0.86, -0.75, 3.0, 0, 6), do: [['pose', 'com', 'cheer', [B + 0.2, 2], true], ['delay', 1400, ['pose', 'com', 'wave', [B + 0.3, 1.8], true]], ['pose', 'baccu', 'clap', [B + 0.7, 1.2]], ['pose', 'me', 'clap', [B - 0.4, 1.4]], ['pose', 'ti', 'cheer', [B - 1.1, 1.6]]] },
      ] },
    trang5(SACH, { troi: 0.22, zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { ti: { x: -1.72, z: -1.02, yaw: 35 }, me: { x: 2.85, z: -1.2, yaw: -35 } }, sao: { x: -2.05, y: 1.22, z: -1.35 } }),
  ],
};
