// Chương 13 · Tốt Gỗ Hơn Tốt Nước Sơn.  a: gian lớn nhà sách hai tầng, quầy dài (x -12) · b: lối đi giữa hai dãy kệ (x 0) · c: góc đọc trong nhà kính vòm (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12;
const q = (x, y = 0, z = 0) => ({ at: 'quay', d: [x, y, z] });      // điểm trên mặt quầy
const XD = -0.82, XG = -0.10, HAT = q(-0.46, 0.075, 0.2), HOPD = q(XD, 0, 0.03), HOPG = q(XG, 0, 0.03);
const DB = q(-1.0, 0.44, 0.1), GB = q(0.1, 0.45, 0.1);      // chỗ hiện bong bóng tiếng gõ
const ROI = [0.075, -0.168, 0.105], NGA = [20, 35, -70];      // miếng góc đỏ rơi xuống mặt quầy
const F = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const rung = (p, a, n, ms = 70, t0 = 0) => Array.from({ length: n }, (_, i) => ['delay', t0 + i * ms, ['turn', p, [0, 0, i === n - 1 ? 0 : (i % 2 ? -a : a)], ms * 0.9]]);
const hien = (p, t0 = 0, giu = 1500) => [['delay', t0, ['show', p]], ['delay', t0, ['size', p, 1, 260, 0.08]], ['delay', t0 + giu, ['size', p, 0.02, 200, 1]], ['delay', t0 + giu + 220, ['hide', p]]];
const bup = (t0 = 0) => [['delay', t0 + 150, ['show', 'hopdo/nut']], ...rung('hopdo', 2.6, 6, 70, t0), ...hien('bup', t0 + 60), ['delay', t0 + 120, ['turn', 'hopdo/no', [0, 0, 9], 160]], ['delay', t0 + 300, ['turn', 'hopdo/no', [0, 0, 0], 260, [0, 0, 9]]], ['delay', t0 + 160, ['move', 'hopdo/goc', ROI, 330]], ['delay', t0 + 160, ['turn', 'hopdo/goc', NGA, 330]]];
const coc = (t0 = 0) => [...rung('hopgo', 0.7, 4, 90, t0), ...rung('hopgo', 0.7, 4, 90, t0 + 520), ...hien('coc', t0 + 60, 1700)];
const me = [['show', 'hopdo/nut'], ['move', 'hopdo/goc', ROI, 0], ['turn', 'hopdo/goc', NGA, 0]];      // hộp đỏ đã mẻ góc
const xongGo = [['hide', 'bup'], ['hide', 'coc']];
const go = (x) => ['pose', 'com', 'reachTouch', [A + x, -1.0]];
const O = { com: { x: A - 0.46, z: -1.74, yaw: 0 }, may: { x: A + 0.60, z: -1.72, yaw: -18 }, nhim: { x: A - 1.72, z: -1.02, yaw: 48 }, sao: { x: A + 0.08, y: 1.36, z: -1.95, yaw: 0 }, butlong: { x: A + 1.12, y: 1.08, z: -1.72, yaw: -15 } };
export const CHAPTER_SCRIPT = {
  n: 13, id: 'chunghia-ch13', v: 1, icon: '📦',
  cast: ['nhim', 'may'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    hopdo: { zone: 'a', at: HOPD, rot: [0, 6, 0], off: ['nut'] },
    hopgo: { zone: 'a', at: HOPG, rot: [0, -5, 0] },
    bup: { zone: 'a', at: DB, hidden: true },
    coc: { zone: 'a', at: GB, hidden: true },
    hat: { at: HAT, rot: [0, 0, -18], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    butmay: { zone: 'b', at: { at: 'may', d: [0, 0.02, 0.22] }, hidden: true, hold: { socket: 'FRONT', offset: [0.03, 0.16, 0.22], euler: [0, 0, -34] }, scale: 1.5 },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'day', title: 'Quầy nhà sách lớn',
      camera: { target: [A, 1.20, -1.1], yaw: 0, pitch: 4, dist: 5.55, fov: 41 }, close: { target: [A - 0.5, 0.84, -1.2], yaw: 0, pitch: 6, dist: 3.1, fov: 41 },
      startActors: { ...O, nhim: { x: A - 2.15, z: -0.42, yaw: 60 } },
      cham: [{ goc: 't1.c1', at: 'nhim', d: [0, 0.42, 0], tu: 1 }, { goc: 't1.c2', at: 'may', d: [0, 0.42, 0], tu: 2 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A - 1.6, 3.5, -1.6], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', HAT, [0, 0, -18], 2300, 0.4]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', HAT]], ['pose', 'com', 'gasp', [A - 0.4, 1.0]], ['delay', 900, ['walk', 'nhim', [A - 1.72, -1.02], [A - 0.8, -0.2], 1.3]]] },
        { goc: 't1.l2', focus: F(A - 1.08, 0.74, -1.1, 2.45, 3, 7), do: [['put', 'hat', HAT, [0, 0, -18], 0, 0], ['walk', 'nhim', [A - 1.72, -1.02], [A - 0.8, 0.2], 1.6], ['delay', 300, ['pose', 'nhim', 'pointAt', [A - 0.7, -0.2], true]], ['delay', 1700, ['pose', 'nhim', 'cheer', [A - 0.9, 1.0], true]], ['delay', 500, ['emit', 'sparkle', q(XD, 0.2, 0.15), { ms: 1600, rate: 8, area: [0.16, 0.08, 0.03] }]], ['face', 'com', [A - 0.9, 0.2]]] },
        { goc: 't1.l3', focus: F(A + 0.22, 0.88, -1.4, 2.5, -4, 6), do: [['pose', 'may', 'holdShow', [A + 0.1, 0.9], true], ['delay', 1300, ['pose', 'may', 'pointAt', [A - 0.1, 0.4], true]], ['face', 'com', [A + 0.4, 0.4]]] },
        { goc: 't1.l4', focus: F(A - 0.62, 0.72, -1.1, 2.35, 0, 9), do: [['pose', 'may', 'idle', [A + 0.2, 0.9]], ['pose', 'com', 'idle', [A - 0.46, 1.5]], ['delay', 1100, ['size', 'hopdo', [1.07, 1.07, 1.07], 260]], ['delay', 1450, ['size', 'hopdo', 1, 260]], ['delay', 1150, ['emit', 'sparkle', q(XD, 0.2, 0.16), { n: 12, area: [0.16, 0.08, 0.03] }]], ['delay', 2500, ['size', 'hopgo', [1.07, 1.07, 1.07], 260]], ['delay', 2850, ['size', 'hopgo', 1, 260]]] },
        { goc: 't1.l5', focus: F(A - 0.28, 1.08, -1.4, 3.05, 0, 4), do: [['size', 'hopdo', 1, 0], ['size', 'hopgo', 1, 0], ['pose', 'sao', 'pointAt', [A - 0.3, 1.2], true], ['delay', 1300, ['pose', 'sao', 'wave', [A, 2.4], true]], ['face', 'com', [A - 0.1, 1.0]], ['face', 'may', [A + 0.2, 1.0]]] },
        { goc: 't1.l6', focus: F(A - 0.50, 0.80, -1.3, 2.3, 2, 7), do: [['pose', 'com', 'cheer', [A - 0.4, 2.0], true], ['delay', 1200, ['pose', 'com', 'pointAt', [A - 0.1, 0.4], true]], ['pose', 'nhim', 'idle', [A - 0.7, 0.2]], ['pose', 'sao', 'idle', [A, 2]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Gõ thử để biết',
      camera: { target: [A + 0.1, 1.0, -1.2], yaw: 0, pitch: 5, dist: 4.4, fov: 41 }, close: { target: [A - 0.4, 0.84, -1.2], yaw: 0, pitch: 6, dist: 3.0, fov: 41 }, travelMs: 1600,
      startActors: O, setup: [['put', 'hat', HAT, [0, 0, -18], 0, 0]],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 3 }, { goc: 't2.c2', at: 'sao', d: [0, 0.3, 0], tu: 4 }],
      beats: [
        { goc: 't2.l1', focus: F(A - 1.05, 0.78, -1.1, 2.6, 6, 6), do: [['pose', 'nhim', 'holdShow', [A - 0.8, 0.5], true], ['delay', 1300, ['pose', 'nhim', 'cheer', [A - 0.9, 1.0], true]], ['delay', 200, ['emit', 'sparkle', q(XD, 0.2, 0.15), { ms: 2000, rate: 9, area: [0.17, 0.08, 0.03] }]]] },
        { goc: 't2.l2', focus: F(A + 0.32, 0.92, -1.4, 2.25, -5, 5), do: [['pose', 'may', 'pointAt', [A - 0.1, 0.5], true], ['delay', 1500, ['pose', 'may', 'wave', [A + 0.3, 1.2], true]], ['pose', 'nhim', 'idle', [A - 0.7, 0.2]]] },
        { goc: 't2.l3', focus: F(A - 0.06, 0.64, -1.05, 1.62, -3, 10), do: [['pose', 'may', 'idle', [A, 0.6]], ['delay', 500, ['turn', 'hopgo', [0, 16, 0], 900]], ['delay', 1700, ['turn', 'hopgo', [0, 0, 0], 900, [0, 16, 0]]]] },
        { goc: 't2.l4', focus: F(A + 0.46, 1.02, -1.45, 2.65, -2, 5), do: [['turn', 'hopgo', [0, 0, 0], 0], ['pose', 'butlong', 'pointAt', [A + 0.4, 1.0], true], ['delay', 1400, ['pose', 'butlong', 'cheer', [A + 0.9, 2.0], true]], ['face', 'may', [A + 0.9, 0.8]], ['face', 'com', [A + 0.6, 0.6]]] },
        { goc: 't2.l5', focus: F(A - 0.62, 0.80, -1.25, 2.45, -2, 7), do: [['pose', 'com', 'clap', [A - 0.46, 2.0], true], ['delay', 1200, go(-0.85)], ['pose', 'nhim', 'idle', [A - 0.6, 0.2]]] },
        { goc: 't2.l6', focus: F(A - 0.28, 1.05, -1.35, 3.05, 0, 5), do: [['pose', 'com', 'idle', [A - 0.3, 1.4]], ['pose', 'sao', 'wave', [A, 2.2], true], ['delay', 1200, ['pose', 'sao', 'pointAt', [A - 0.3, 1.0], true]], ['face', 'may', [A + 0.2, 1.0]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Gõ hai hộp',
      camera: { target: [A - 0.3, 0.94, -1.2], yaw: 0, pitch: 6, dist: 3.7, fov: 41 }, close: { target: [A - 0.45, 0.78, -1.2], yaw: 0, pitch: 7, dist: 2.7, fov: 41 }, travelMs: 1400,
      startActors: O, setup: [['put', 'hat', HAT, [0, 0, -18], 0, 0]],
      cham: [{ goc: 't3.c1', at: 'nhim', d: [0, 0.42, 0], tu: 2 }, { goc: 't3.c2', at: 'may', d: [0, 0.42, 0], tu: 3 }],
      beats: [
        { goc: 't3.l1', do: [go(-0.85), ['delay', 1500, go(-0.1)], ['pose', 'nhim', 'gasp', [A - 0.7, 0.2]]] },
        { goc: 't3.l2', do: [['pose', 'sao', 'pointAt', [A - 0.4, 0.8], true], ['pose', 'com', 'idle', [A - 0.46, 1.4]]],
          interactive: { type: 'tap', goc: 't3.v1', focus: F(A - 0.44, 0.76, -1.15, 2.35, 0, 8),
            targets: [{ at: q(XD, 0.12, 0.14), size: 104, sai: true, thu: [go(-0.85), ...bup(120), ['delay', 300, ['pose', 'nhim', 'gasp', [A - 0.7, 0.2]]]], do: [...rung('hopdo', 2.2, 5), ['emit', 'dust', q(XD + 0.15, 0.2, 0.12), { n: 3 }]] },
              { at: q(XG, 0.12, 0.14), size: 104, thu: [go(-0.1), ...coc(120)], do: [['fx', q(XG, 0.24, 0.1)], ['glow', 'hopgo', 0.35, 500, 0]] }],
            onDone: [['emit', 'sparkle', q(XG, 0.22, 0.12), { n: 22, area: [0.2, 0.1, 0.05] }], ['pose', 'com', 'cheer', [A - 0.46, 2]], ['pose', 'may', 'clap', [A + 0.3, 1]], ['delay', 1300, ['glow', 'hopgo', 0, 600, 0.35]]] } },
        { goc: 't3.l3', focus: F(A - 0.70, 0.70, -1.05, 2.0, 3, 9), do: [['hide', 'coc'], ['glow', 'hopgo', 0, 0], go(-0.85), ...bup(700), ['pose', 'nhim', 'gasp', [A - 0.7, 0.2]]] },
        { goc: 't3.l4', focus: F(A - 0.04, 0.72, -1.05, 1.95, -3, 9), do: [...me, ['hide', 'bup'], go(-0.1), ...coc(900), ['pose', 'may', 'clap', [A + 0.3, 0.8]]] },
        { goc: 't3.l5', focus: F(A - 1.02, 0.76, -1.1, 2.5, 5, 7), do: [...xongGo, ['pose', 'nhim', 'cheer', [A - 0.9, 1.0], true], ['delay', 1500, ['pose', 'nhim', 'pointAt', [A - 0.4, 0.2], true]], ['pose', 'com', 'clap', [A - 0.7, 1.2]]] },
        { goc: 't3.l6', focus: F(A - 0.55, 0.78, -1.15, 2.3, 0, 7), do: [['pose', 'com', 'gasp', [A - 0.44, 1.6]], ['glow', 'hat', 0.8, 900, 0], ['fx', 'hat'], ['emit', 'light', 'hat', { ms: 2200, rate: 6, area: [0.08, 0.06, 0.04] }], ['delay', 800, ['put', 'hat', q(-0.46, 0.21, 0.24), [0, 0, 0], 900, 0.03]], ['delay', 1800, ['pose', 'com', 'cheer', [A - 0.44, 1.8]]]] },
      ] },
    { zone: 'b', light: 'golden', title: 'Khen việc tốt',
      camera: { target: [B, 1.20, -1.6], yaw: 0, pitch: 4, dist: 5.1, fov: 41 }, close: { target: [B, 0.86, -1.5], yaw: 0, pitch: 6, dist: 3.1, fov: 41 }, travelMs: 5200,
      startActors: { may: { x: B - 0.72, z: -1.42, yaw: 22 }, nhim: { x: B + 0.12, z: -1.52, yaw: -12 }, com: { x: B + 0.98, z: -1.36, yaw: -30 }, sao: { x: B - 1.08, y: 1.06, z: -1.62, yaw: 20 }, butlong: { x: B + 1.52, y: 1.06, z: -1.05, yaw: -25 } },
      setup: [['hide', 'hat'], ...xongGo, ...me],
      cham: [{ goc: 't4.c1', at: 'butlong', d: [0, 0.42, 0], tu: 4 }, { goc: 't4.c2', at: 'nhim', d: [0, 0.42, 0], tu: 3 }],
      beats: [
        { goc: 't4.l1', do: [['show', 'butmay'], ['hold', 'may', 'butmay'], ['pose', 'may', 'holdShow', [B - 0.4, 1.4], true], ['delay', 1700, ['focus', F(B - 0.42, 0.80, -1.45, 2.5, 3, 6)]], ['delay', 1500, ['emit', 'sparkle', 'butmay', { ms: 1200, rate: 8, area: [0.05, 0.1, 0.03] }]], ['face', 'nhim', [B - 0.5, 0.2]], ['face', 'com', [B, 0.2]]] },
        { goc: 't4.l2', focus: F(B - 0.12, 0.78, -1.45, 2.35, 4, 6), do: [['pose', 'nhim', 'gasp', [B - 0.1, 1.4], true], ['delay', 1300, ['pose', 'nhim', 'wave', [B + 0.1, 1.4], true]], ['pose', 'may', 'holdShow', [B - 0.2, 1.2]]] },
        { goc: 't4.l3', focus: F(B + 0.62, 0.82, -1.4, 2.45, -5, 6), do: [['pose', 'com', 'pointAt', [B + 0.4, 0.6], true], ['delay', 1500, ['pose', 'com', 'clap', [B + 0.6, 1.0], true]], ['pose', 'nhim', 'idle', [B + 0.7, 0.4]]],
          interactive: { type: 'tap', hint: '👏 Chạm Nhím ba lần để khen bạn', focus: F(B + 0.42, 0.80, -1.45, 2.5, 0, 6), targets: [{ at: { at: 'nhim', d: [0, 0.12, 0.1] }, times: 3, size: 120, each: [['emit', 'hearts', { at: 'nhim', d: [0, 0.35, 0.1] }, { n: 5 }], ['pose', 'com', 'clap', [B + 0.6, 1.0]]] }], doneText: '💛 Nhím vui lắm!',
            onDone: [['pose', 'nhim', 'cheer', [B + 0.2, 1.6]], ['fx', { at: 'nhim', d: [0, 0.45, 0.1] }]] } },
        { goc: 't4.l4', focus: F(B + 0.12, 0.78, -1.5, 2.2, 0, 6), do: [['pose', 'nhim', 'cheer', [B + 0.14, 1.6], true], ['delay', 1700, ['pose', 'nhim', 'clap', [B + 0.3, 1.4], true]], ['pose', 'com', 'idle', [B + 0.4, 0.8]], ['emit', 'hearts', { at: 'nhim', d: [0, 0.4, 0.05] }, { ms: 1800, rate: 3, area: [0.15, 0.05, 0.05] }]] },
        { goc: 't4.l5', focus: F(B + 0.92, 0.98, -1.2, 2.7, -5, 5), do: [['pose', 'butlong', 'pointAt', [B + 0.6, 1.0], true], ['delay', 1600, ['pose', 'butlong', 'wave', [B + 1.1, 2.0], true]], ['face', 'nhim', [B + 0.9, 0.6]], ['face', 'com', [B + 1.3, 0.8]]] },
        { goc: 't4.l6', focus: F(B - 0.42, 1.0, -1.4, 3.0, 4, 5), do: [['pose', 'sao', 'cheer', [B - 0.8, 1.8], true], ['pose', 'may', 'holdShow', [B - 0.4, 1.4]], ['pose', 'nhim', 'cheer', [B - 0.1, 1.4]], ['pose', 'com', 'clap', [B + 0.4, 1.4]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { nhim: { x: -1.69, z: -1.24, yaw: 35 }, may: { x: -2.42, z: -0.98, yaw: 40 } }, setup: [['hide', 'butmay']] }),
  ],
};
