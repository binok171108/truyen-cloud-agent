// Chương 12 · Ăn Quả Nhớ Kẻ Trồng Cây.  a: bếp nhà Én, cửa sổ trông ra cây xoài (x -12) · b: sân gạch dưới giàn mướp, mâm cơm (x 0) · c: vườn xoài chung hai nhà (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, f = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const HAT = { at: 'dinhro', d: [-0.15, 0.14, 0.17] }, BEN = { at: 'roxoai', d: [-0.33, 0.075, 0.12] }, TO = { at: 'dinhro', d: [0.02, 0.115, 0.03] }, TOR = [0, 0, 24];
const EN = { x: A - 1.88, z: -0.98, yaw: 35 }, ME = { x: A - 1.12, z: -1.62, yaw: 22 }, BA = { x: A + 1.14, z: -1.52, yaw: -8 }, COM = { x: A + 1.86, z: -0.95, yaw: -42 }, SAO = { x: A - 1.72, y: 1.3, z: -1.75, yaw: 20 }, BUT = { x: A + 2.25, y: 1.12, z: -2.15, yaw: -22 };
const CHAU = [A + 1.3, 0.056, -0.78], TAY = { at: 'ba', d: [0, -0.19, 0.24] };
export const CHAPTER_SCRIPT = {
  n: 12, id: 'chunghia-ch12', v: 1, icon: '🥭',
  cast: ['me', 'ba', 'en'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    hat: { at: HAT, rot: [0, 0, -14], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    xoaito: { zone: 'a', at: TO, rot: TOR, hold: { socket: 'FRONT', offset: [0, 0.10, 0.2] } },
    xoaixanh: { zone: 'a', at: { at: 'roxoai', d: [-0.47, 0.05, 0.17] }, rot: [0, 0, 70] },
    xoaivang: { zone: 'a', at: { at: 'roxoai', d: [0.40, 0.052, 0.18] }, rot: [0, 0, -65] },
    binh: { zone: 'a', at: [A + 1.45, 0.15, -2.72], rot: [0, -40, 0], hold: { socket: 'FRONT', offset: [0, 0.12, 0.17] } },
    caynho: { zone: 'a', at: CHAU, hidden: true, off: ['mam', 'con', 'lon'] },
    quacay: { zone: 'a', at: [A + 0.1, 0, -5.05] },
    chen: { zone: 'b', at: { at: 'banan', d: [-0.655, 0, 0.04] }, hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'morning', title: 'Rổ xoài bên cửa sổ',
      camera: { target: [A + 0.05, 1.5, -1.2], yaw: 0, pitch: 3, dist: 5.4, fov: 41 }, close: f(A, 0.95, -1.5, 3.2),
      startActors: { en: EN, me: ME, ba: BA, com: COM, sao: SAO, butlong: BUT },
      setup: [['glow', 'quacay', 0.4, 0], ['emit', 'steam', 'noi', { loop: true, rate: 1.4, area: [0.05, 0.02, 0.04] }]],
      cham: [{ goc: 't1.c1', at: 'me', d: [0, 0.62, 0], tu: 1, den: 4 }, { goc: 't1.c2', at: 'ba', d: [0, 0.62, 0], tu: 3 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A + 0.1, 1.5, -3.9], [0, 0, 0], 0, 0], ['delay', 500, ['put', 'hat', HAT, [0, 0, -14], 2300, 0.25]], ['delay', 500, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2850, ['fx', HAT]], ['pose', 'com', 'gasp', [A + 0.6, -0.2]], ['pose', 'en', 'pointAt', [A - 0.4, -0.6]], ['pose', 'me', 'idle', [A - 0.3, -0.4]], ['pose', 'ba', 'idle', [A + 0.4, 0]]] },
        { goc: 't1.l2', focus: f(A, 0.78, -1.42, 2.3, 0, 13), do: [['emit', 'sparkle', { at: 'dinhro', d: [0, 0.16, 0.05] }, { ms: 2800, rate: 9, area: [0.24, 0.05, 0.12] }], ['pose', 'me', 'idle', [A - 0.5, 0.4]], ['pose', 'en', 'clap', [A - 0.8, 0.2]]] },
        { goc: 't1.l3', focus: f(A - 0.5, 1.12, -1.7, 3.0, 4, 4), do: [['pose', 'me', 'pointAt', [A + 0.2, -0.75], true], ['delay', 1900, ['pose', 'me', 'holdShow', [A - 0.6, 0.6], true]], ['pose', 'en', 'idle', [A - 1.0, 0]]] },
        { goc: 't1.l4', focus: f(A + 1.25, 1.0, -1.5, 2.6, -2, 5), do: [['pose', 'ba', 'holdShow', [A + 0.9, 1.4], true], ['delay', 1800, ['pose', 'ba', 'pointAt', [A + 0.2, -1.2], true]], ['pose', 'com', 'idle', [A + 1.35, -0.1]], ['pose', 'me', 'idle', [A + 0.2, -0.6]]] },
        { goc: 't1.l5', focus: f(A + 1.55, 0.86, -1.2, 2.6, -4, 6), do: [['pose', 'com', 'gasp', [A + 1.2, 1.0], true], ['delay', 1500, ['pose', 'com', 'clap', [A + 1.0, 0.6], true]], ['pose', 'ba', 'idle', [A + 1.6, 0.2]]] },
        { goc: 't1.l6', focus: f(A, 1.36, -2.6, 2.0, 0, 2), do: [['fly', 'sao', [A - 0.94, 1.3, -2.25], [A + 0.2, -0.9], 1.6], ['delay', 1300, ['pose', 'sao', 'pointAt', [A + 0.6, -1.9], true]], ['face', 'me', [A - 0.2, -2.0]], ['pose', 'com', 'idle', [A + 0.6, -1.6]], ['emit', 'leaves', [A + 0.1, 2.3, -4.0], { ms: 3000, rate: 3, area: [1.2, 0.2, 0.2] }]] },
      ] },
    { zone: 'a', light: 'day', title: 'Ba tưới cây mỗi ngày',
      camera: { target: [A + 0.55, 1.02, -1.3], yaw: 0, pitch: 5, dist: 4.4, fov: 41 }, close: f(A + 1.0, 0.86, -1.3, 3.0), travelMs: 1800,
      startActors: { en: EN, me: ME, ba: BA, com: COM, sao: SAO, butlong: BUT },
      setup: [['glow', 'quacay', 0.4, 0], ['put', 'hat', HAT, [0, 0, -14], 0, 0], ['hide', 'caynho/mam'], ['hide', 'caynho/con'], ['hide', 'caynho/lon'], ['hide', 'caynho']],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 3 }, { goc: 't2.c2', at: 'dinhro', d: [0.1, 0.32, 0.05], tu: 1 }],
      beats: [
        { goc: 't2.l1', focus: f(A + 1.46, 0.74, -1.15, 2.7, -1, 8), do: [['hold', 'ba', 'binh'], ['show', 'caynho'], ['size', 'caynho', 1, 450, 0.05], ['fx', { at: 'caynho', d: [0, 0.2, 0] }], ['pose', 'ba', 'waterLow', [A + 1.34, 0.2], true], ['pose', 'com', 'idle', [A + 1.2, -0.3]], ['delay', 450, ['show', 'caynho/mam']], ['delay', 450, ['size', 'caynho/mam', 1, 700, 0.05]], ['delay', 500, ['emit', 'pour', { at: 'caynho', d: [-0.07, 0.6, -0.06] }, { ms: 2400, rate: 26, area: [0.03, 0.02, 0.02] }]],
          ['delay', 1700, ['show', 'caynho/con']], ['delay', 1700, ['size', 'caynho/con', 1, 900, 0.15]], ['delay', 1900, ['hide', 'caynho/mam']], ['delay', 3300, ['pose', 'ba', 'idle', [A + 1.14, 1], true]], ['delay', 3300, ['show', 'caynho/lon']], ['delay', 3300, ['size', 'caynho/lon', 0.86, 1000, 0.2]], ['delay', 3600, ['hide', 'caynho/con']], ['delay', 3900, ['emit', 'sparkle', { at: 'caynho', d: [0, 0.65, 0.1] }, { ms: 1400, rate: 12, area: [0.18, 0.12, 0.05] }]]] },
        { goc: 't2.l2', focus: f(A - 0.5, 0.98, -1.55, 2.8, 4, 6), do: [...CAY(), ['pose', 'me', 'holdShow', [A - 0.7, 1.2], true], ['delay', 1500, ['pose', 'me', 'pointAt', [A - 0.1, -0.5], true]], ['pose', 'en', 'idle', 'me']] },
        { goc: 't2.l3', focus: f(A + 1.6, 0.84, -1.2, 2.55, -4, 6), do: [...CAY(), ['pose', 'com', 'gasp', [A + 1.3, 1.0], true], ['delay', 1200, ['pose', 'com', 'pointAt', [A + 1.0, 0.1], true]], ['pose', 'ba', 'idle', [A + 1.6, 0.2]]] },
        { goc: 't2.l4', focus: f(A + 0.66, 1.16, -2.0, 2.2, 0, 4), do: [...CAY(), ['size', 'caynho', 0.02, 500, 1], ['delay', 520, ['hide', 'caynho']], ['fly', 'butlong', [A + 0.42, 1.14, -2.22], [A + 0.6, 1.2], 1.9], ['delay', 1200, ['pose', 'butlong', 'pointAt', [A + 0.9, 0.2], true]], ['delay', 900, ['emit', 'sparkle', 'butlong', { ms: 2400, rate: 9, area: [0.25, 0.25, 0.05] }]], ['pose', 'ba', 'idle', [A + 0.7, 0.4]]] },
        { goc: 't2.l5', focus: f(A - 1.15, 1.08, -1.6, 2.6, 4, 5), do: [['hide', 'caynho'], ['fly', 'butlong', [BUT.x, BUT.y, BUT.z], [A + 1.6, 0.4], 1.7], ['pose', 'sao', 'cheer', [A - 1.0, 1.2], true], ['delay', 1300, ['pose', 'sao', 'pointAt', [A - 0.4, 0], true]], ['pose', 'en', 'cheer', [A - 1.3, 1.0]], ['face', 'me', [A - 0.7, 0.6]]] },
        { goc: 't2.l6', focus: f(A - 0.45, 0.9, -1.5, 2.6, 3, 8), do: [['hide', 'caynho'], ['pose', 'me', 'pointAt', [A - 0.15, -0.7], true], ['delay', 1900, ['pose', 'me', 'wave', [A - 0.7, 0.8], true]], ['glow', 'xoaito', 0.35, 900, 0], ['pose', 'en', 'clap', [A - 1.0, 0.4]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Quả ngon nhất cho Ba',
      camera: { target: [A + 0.25, 1.05, -1.3], yaw: 0, pitch: 5, dist: 4.2, fov: 41 }, close: f(A + 0.75, 0.86, -1.3, 2.9), travelMs: 1600,
      startActors: { en: EN, me: ME, ba: BA, com: COM, sao: SAO, butlong: BUT },
      setup: [['glow', 'quacay', 0.4, 0], ['put', 'hat', HAT, [0, 0, -14], 0, 0], ['hide', 'caynho'], ['drop', 'ba'], ['put', 'binh', [A + 1.45, 0.15, -2.72], [0, -40, 0], 0, 0], ['put', 'xoaito', TO, TOR, 0, 0]],
      cham: [{ goc: 't3.c1', at: 'xoaito', d: [0, 0.22, 0], tu: 0, den: 0 }, { goc: 't3.c2', at: 'ba', d: [0, 0.62, 0], tu: 2 }],
      beats: [
        { goc: 't3.l1', focus: f(A + 0.02, 0.78, -1.42, 2.0, 0, 12), do: [['glow', 'xoaito', 0.45, 900, 0], ['delay', 500, ['put', 'xoaito', { at: 'dinhro', d: [0.02, 0.2, 0.05] }, [0, 0, 8], 700, 0]], ['delay', 1700, ['put', 'xoaito', TO, TOR, 600, 0]], ['emit', 'sparkle', { at: 'dinhro', d: [0, 0.2, 0.1] }, { ms: 2600, rate: 9, area: [0.14, 0.08, 0.05] }]] },
        { goc: 't3.l2', do: [['pose', 'sao', 'pointAt', [A - 0.6, 0], true], ['pose', 'ba', 'holdShow', [A + 0.8, 0.8]], ['pose', 'com', 'idle', [A + 1.0, -0.4]]],
          interactive: { type: 'drag', goc: 't3.v1', focus: f(A + 0.5, 0.82, -1.4, 2.6, 0, 8),
            items: [{ prop: 'xoaito', to: TAY, rot: [0, 0, 0], size: 84, goalSize: 88, snap: 56, do: [['hold', 'ba', 'xoaito']] }, { prop: 'xoaixanh', sai: true, to: TAY, size: 56, snap: 40 }, { prop: 'xoaivang', sai: true, to: TAY, size: 56, snap: 40 }],
            onDone: [['hold', 'ba', 'xoaito'], ['fx', TAY], ['emit', 'hearts', { at: 'ba', d: [0.1, 0.6, 0.1] }, { n: 5 }], ['pose', 'com', 'cheer', [A + 1.5, 1.0]], ['pose', 'me', 'clap', [A - 0.5, 0.4]]] } },
        { goc: 't3.l3', focus: f(A + 1.45, 0.88, -1.25, 2.6, -2, 6), do: [['hold', 'ba', 'xoaito'], ['pose', 'ba', 'holdShow', [A + 1.35, 1.2]], ['pose', 'com', 'reachTouch', [A + 1.3, -0.8]], ['delay', 1500, ['pose', 'com', 'clap', [A + 1.45, 0.6]]], ['delay', 900, ['emit', 'hearts', { at: 'ba', d: [0.15, 0.55, 0.1] }, { n: 5 }]]] },
        { goc: 't3.l4', focus: f(A + 1.25, 1.0, -1.45, 2.3, -2, 5), do: [['hold', 'ba', 'xoaito'], ['pose', 'ba', 'holdShow', [A + 1.3, 1.2], true], ['pose', 'com', 'cheer', [A + 1.4, 0.4]]] },
        { goc: 't3.l5', focus: f(A - 0.95, 0.96, -1.55, 2.3, 2, 6), do: [['pose', 'me', 'clap', [A - 0.6, 1.0], true], ['delay', 1300, ['pose', 'me', 'wave', [A - 0.6, 0.8], true]], ['pose', 'en', 'cheer', [A - 1.3, 1.0]], ['pose', 'com', 'idle', [A + 0.8, 0.2]]] },
        { goc: 't3.l6', focus: f(A, 0.86, -1.45, 2.3, 0, 10), do: [['size', 'xoaixanh', 0.02, 260, 1], ['delay', 270, ['hide', 'xoaixanh']], ['put', 'hat', BEN, [0, 0, 0], 800, 0.12], ['delay', 850, ['glow', 'hat', 0.8, 800, 0]], ['delay', 850, ['fx', 'hat']], ['delay', 900, ['emit', 'light', 'hat', { ms: 1900, rate: 6, area: [0.08, 0.06, 0.04] }]], ['pose', 'me', 'idle', [A - 0.4, 0]]] },
      ] },
    { zone: 'b', light: 'golden', title: 'Mời cả nhà ăn cơm',
      camera: { target: [B, 1.1, -1.7], yaw: 0, pitch: 6, dist: 5.0, fov: 41 }, close: f(B, 0.86, -1.8, 3.2), travelMs: 5400,
      startActors: { me: { x: B - 0.42, z: -2.6, yaw: 0, taban: 0.42 }, ba: { x: B + 0.42, z: -2.6, yaw: 0, taban: 0.42 }, com: { x: B - 1.12, z: -1.82, yaw: 48 }, en: { x: B + 1.12, z: -1.82, yaw: -48 }, sao: { x: B - 1.7, y: 1.06, z: -1.15, yaw: 20 }, butlong: { x: B + 1.76, y: 1.08, z: -1.5, yaw: -20 } },
      setup: [['hide', 'hat'], ['drop', 'ba'], ['hide', 'xoaito']],
      cham: [{ goc: 't4.c1', at: 'butlong', d: [0, 0.42, 0], tu: 4 }, { goc: 't4.c2', at: 'mam', d: [0, 0.26, 0.05], tu: 0, den: 3 }],
      beats: [
        { goc: 't4.l1', focus: f(B - 0.1, 0.92, -1.9, 3.3, 0, 8), do: [['pose', 'me', 'holdShow', [B - 0.3, 0.5], true], ['delay', 1800, ['pose', 'me', 'wave', [B - 0.8, 0], true]], ['pose', 'ba', 'idle', [B + 0.2, 0]], ['pose', 'com', 'idle', [B - 0.5, -0.6]], ['pose', 'en', 'cheer', [B + 0.7, 0]]] },
        { goc: 't4.l2', focus: f(B - 0.35, 0.84, -1.85, 2.8, 2, 7), do: [['hold', 'com', 'chen'], ['pose', 'com', 'holdShow', [B - 0.7, -0.3], true], ['pose', 'ba', 'idle', [B - 0.4, -0.6]], ['pose', 'me', 'idle', [B - 0.7, -0.6]]] },
        { goc: 't4.l3', focus: f(B + 0.08, 0.92, -2.0, 3.0, 0, 6), do: [['hold', 'com', 'chen'], ['pose', 'ba', 'clap', [B + 0.1, 0], true], ['delay', 1400, ['pose', 'ba', 'wave', [B, 0], true]], ['pose', 'me', 'idle', [B - 0.1, 0]]] },
        { goc: 't4.l4', focus: f(B - 0.1, 0.9, -2.0, 2.9, 1, 6), do: [['hold', 'com', 'chen'], ['pose', 'me', 'holdShow', [B - 0.4, 0.4], true], ['delay', 1800, ['pose', 'me', 'clap', [B - 0.6, 0.2], true]], ['pose', 'com', 'idle', [B - 0.5, -0.6]], ['pose', 'ba', 'idle', [B, -0.4]]] },
        { goc: 't4.l5', focus: f(B + 0.75, 0.98, -2.0, 2.9, -1, 5), do: [['drop', 'com'], ['put', 'chen', { at: 'banan', d: [-0.655, 0, 0.04] }, [0, 0, 0], 400, 0.05], ['pose', 'butlong', 'pointAt', [B + 1.0, 0], true], ['delay', 1500, ['pose', 'butlong', 'wave', [B + 1.1, 0.6], true]], ['pose', 'en', 'idle', [B + 0.8, 0]], ['pose', 'ba', 'idle', [B + 0.7, 0]]] },
        { goc: 't4.l6', focus: f(B, 0.98, -1.85, 3.5, 0, 7), do: [['pose', 'sao', 'cheer', [B - 1.2, 0.6], true], ['pose', 'com', 'cheer', [B - 0.7, 0]], ['pose', 'en', 'cheer', [B + 0.7, 0]], ['pose', 'ba', 'clap', [B + 0.3, 0.2]], ['pose', 'me', 'clap', [B - 0.3, 0.2]], ['delay', 500, ['emit', 'hearts', { at: 'mam', d: [0, 0.4, 0] }, { n: 7, area: [0.6, 0.05, 0.1] }]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { en: { x: -1.74, z: -1.2, yaw: 35 } }, sao: { x: -2.05, y: 1.22, z: -1.4 } }),
  ],
};
function CAY() { return [['drop', 'ba'], ['put', 'binh', [A + 1.45, 0.15, -2.72], [0, -40, 0], 0, 0], ['show', 'caynho'], ['size', 'caynho', 1, 0], ['hide', 'caynho/mam'], ['hide', 'caynho/con'], ['show', 'caynho/lon'], ['size', 'caynho/lon', 0.86, 0]]; }
