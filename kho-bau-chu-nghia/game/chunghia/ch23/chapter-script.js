// Chương 23 · Trăm Nghe Không Bằng Một Thấy.  a: đường đi có lan can cạnh thác ba tầng (x -13) · b: chòi nghỉ mái nón (x 0) · c: đỉnh dốc có tháp chuông (x 13)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -13, B = 0, C = 13, HAT = { at: 'truda', d: [0, 0.005, 0.02] }, F = (x, y, z, dist, c = {}) => ({ target: [x, y, z], yaw: 0, pitch: 5, dist, fov: 40, ...c });
// nước chảy: ba trống nước quay đều, bọt trắng phồng xẹp, bụi nước bay
const nuoc = () => [['spin', 'thac/t1', 'x', 74], ['spin', 'thac/t2', 'x', 82], ['spin', 'thac/t3', 'x', 90], ['emit', 'steam', { at: 'chandat', d: [0, 0.25, 2.2] }, { loop: true, rate: 7, area: [1.0, 0.05, 0.25] }], ['glow', 'thac/t1', 0.22, 0], ['glow', 'thac/t2', 0.22, 0], ['glow', 'thac/t3', 0.22, 0]];
const hienThat = [['show', 'cauvong'], ['size', 'cauvong', 1, 0], ['size', 'dareu/reu', 1, 0]], THAY = { cv: { at: 'cvong', d: [1.35, 1.35, 0.4] }, reu: { at: 'dareu', d: [0.05, 1.10, 0.35] } };
export const CHAPTER_SCRIPT = {
  n: 23, id: 'chunghia-ch23', v: 1, icon: '🌈',
  cast: ['en', 'ba'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    thac: { zone: 'a', at: 'chandat' }, bong: { zone: 'a', at: { at: 'chandat', d: [0, -0.1, 2.02] } }, dareu: { zone: 'a', at: 'dareu', rot: [0, -8, 0], scale: 1.1 },
    cauvong: { zone: 'a', at: 'cvong', hidden: true },
    chucauvong: { zone: 'a', at: THAY.cv, hidden: true }, chureu: { zone: 'a', at: THAY.reu, hidden: true },
    gia: { zone: 'a', at: [A + 0.5, 0.014, -1.5], rot: [0, 4, 0], off: ['cv', 'reu'] },
    hat: { at: HAT, rot: [0, 0, 0], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'morning', title: 'Đường đi gần thác',
      camera: { target: [A - 1.9, 1.32, -1.2], yaw: 0, pitch: 4, dist: 6.5, fov: 41 }, close: { target: [A - 4.0, 0.88, -1.0], yaw: 0, pitch: 6, dist: 3.3, fov: 41 },
      startActors: { ba: { x: A - 4.75, z: -1.0, yaw: 25 }, com: { x: A - 4.0, z: -0.72, yaw: 40 }, en: { x: A - 3.1, z: -0.95, yaw: -20 }, sao: { x: A - 2.2, y: 1.3, z: -1.3, yaw: -20 }, butlong: { x: A - 5.6, y: 1.1, z: -1.3, yaw: 25 } },
      setup: nuoc(), leave: [],
      cham: [{ goc: 't1.c1', at: 'en', d: [0, 0.42, 0], tu: 1 }, { goc: 't1.c2', at: 'ba', d: [0, 0.62, 0], tu: 3 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A + 1.6, 3.9, -2.4], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', HAT, [0, 0, 0], 2300, 0.4]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', HAT]], ['pose', 'com', 'gasp', [A - 1.2, 0.8]], ['pose', 'en', 'wave', [A - 2.6, 1.6]]] },
        { goc: 't1.l2', focus: F(A - 3.45, 0.86, -0.95, 2.7), do: [['pose', 'en', 'pointAt', [A - 2.2, 0.2], true], ['delay', 1500, ['pose', 'en', 'cheer', [A - 3.3, 1.6], true]], ['pose', 'com', 'idle', [A - 3.2, 1.2]]] },
        { goc: 't1.l3', focus: F(A - 3.7, 0.84, -0.9, 2.6, { yaw: 3 }), do: [['pose', 'com', 'holdShow', [A - 3.3, 1.8], true], ['delay', 1500, ['pose', 'com', 'gasp', [A - 3.3, 1.8], true]], ['pose', 'en', 'idle', [A - 3.6, 0.8]]] },
        { goc: 't1.l4', focus: F(A - 4.3, 0.98, -0.95, 3.0, { yaw: 3 }), do: [['pose', 'ba', 'holdShow', [A - 4.0, 1.0], true], ['delay', 1900, ['pose', 'ba', 'pointAt', [A - 3.4, 0.6], true]], ['pose', 'com', 'idle', [A - 4.3, 1.0]]] },
        { goc: 't1.l5', focus: F(A + 2.2, 1.35, -2.4, 4.3, { pitch: 4 }), do: [['fly', 'sao', [A + 1.85, 1.2, -1.75], [A + 2.1, 2.0], 3.6], ['delay', 1250, ['pose', 'sao', 'pointAt', [A + 2.7, 1.4], true]], ['glow', 'hat', 0.7, 800, 0], ['emit', 'sparkle', 'hat', { ms: 2400, rate: 9, area: [0.07, 0.07, 0.03] }]] },
        { goc: 't1.l6', focus: F(A - 3.95, 0.92, -0.9, 2.9), do: [['pose', 'com', 'cheer', [A - 3.7, 1.8], true], ['delay', 1300, ['pose', 'com', 'wave', [A - 3.9, 1.8], true]], ['pose', 'ba', 'clap', [A - 4.2, 1.0]], ['pose', 'en', 'cheer', [A - 3.3, 1.0]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Đứng xem sau lan can',
      camera: { target: [A + 0.9, 1.45, -1.8], yaw: 0, pitch: 4, dist: 6.0, fov: 41 }, close: { target: [A + 0.2, 0.9, -1.2], yaw: 0, pitch: 6, dist: 3.1, fov: 41 }, travelMs: 4200,
      startActors: { ba: { x: A - 0.96, z: -1.14, yaw: 30 }, com: { x: A - 0.32, z: -1.02, yaw: 25 }, en: { x: A + 1.32, z: -1.4, yaw: -22 }, sao: { x: A + 2.05, y: 0.95, z: -1.45, yaw: -15 }, butlong: { x: A - 2.42, y: 1.8, z: -0.95, yaw: 25 } },
      setup: [...nuoc(), ['put', 'hat', HAT, [0, 0, 0], 0, 0]],
      cham: [{ goc: 't2.c1', at: 'gia', d: [0, 1.0, 0], tu: 1 }, { goc: 't2.c2', at: 'butlong', d: [0, 0.42, 0], tu: 3 }],
      beats: [
        { goc: 't2.l1', do: [['delay', 700, ['fly', 'butlong', [A - 2.42, 1.0, -0.95], [A - 1.2, 1.4], 1.2]], ['pose', 'ba', 'idle', [A - 0.5, 1.4]], ['pose', 'com', 'idle', [A + 0.4, 1.4]], ['delay', 1400, ['pose', 'com', 'gasp', [A + 1.2, 0.2]]], ['delay', 1500, ['pose', 'ba', 'idle', [A + 0.6, 0.6]]]] },
        { goc: 't2.l2', focus: F(A + 1.3, 0.74, -1.4, 1.95, { pitch: 7 }), do: [['pose', 'en', 'pointAt', [A + 0.5, 0.1], true], ['delay', 1900, ['pose', 'en', 'holdShow', [A + 0.9, 1.0], true]], ['emit', 'sparkle', { at: 'gia', d: [0, 0.62, 0.08] }, { ms: 1500, rate: 8, area: [0.3, 0.2, 0.02] }], ['pose', 'com', 'idle', [A + 0.4, 0.4]]] },
        { goc: 't2.l3', focus: F(A - 0.6, 0.98, -1.2, 2.9, { yaw: 2 }), do: [['pose', 'ba', 'holdShow', [A - 0.3, 1.2], true], ['delay', 1800, ['pose', 'ba', 'clap', [A - 0.5, 1.4], true]], ['pose', 'com', 'idle', [A - 0.6, 1.4]]] },
        { goc: 't2.l4', focus: F(A + 0.1, 0.98, -1.2, 2.9), do: [['fly', 'butlong', [A - 1.5, 1.85, -1.3], [A - 0.6, 1.2], 2.8], ['delay', 620, ['fly', 'butlong', [A - 0.02, 1.06, -1.75], [A + 0.3, 1.6], 2.4]], ['delay', 1500, ['pose', 'butlong', 'pointAt', [A + 0.5, 0.4], true]], ['delay', 1200, ['emit', 'sparkle', 'butlong', { ms: 2200, rate: 8, area: [0.12, 0.2, 0.05] }]], ['pose', 'com', 'idle', [A - 0.1, 1.2]], ['pose', 'en', 'idle', [A + 0.9, 1.2]]] },
        { goc: 't2.l5', focus: F(A + 1.98, 0.9, -1.4, 2.8), do: [['fly', 'butlong', [A - 1.0, 1.9, -1.8], [A - 1.2, 1.4], 2.4], ['delay', 700, ['fly', 'butlong', [A - 2.42, 1.0, -0.95], [A - 1.2, 1.4], 2.4]], ['pose', 'sao', 'pointAt', [A + 1.3, 0.8], true], ['delay', 1400, ['pose', 'sao', 'cheer', [A + 1.8, 1.8], true]], ['pose', 'en', 'gasp', [A + 1.5, 1.2]]] },
        { goc: 't2.l6', focus: F(A - 0.2, 0.86, -1.1, 2.6, { yaw: -3 }), do: [['pose', 'com', 'inspectGlasses', [A + 0.1, 1.6], true], ['delay', 1300, ['pose', 'com', 'pointAt', [A + 0.7, 0.6], true]], ['pose', 'ba', 'clap', [A - 0.4, 1.4]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Xem tận mắt',
      camera: { target: [A + 1.75, 1.5, -4.0], yaw: 0, pitch: 5, dist: 7.0, fov: 41 }, close: { target: [A + 2.6, 1.35, -4.2], yaw: 0, pitch: 5, dist: 5.6, fov: 41 }, travelMs: 2000,
      startActors: { ba: { x: A - 0.96, z: -1.14, yaw: 50 }, com: { x: A - 0.32, z: -1.02, yaw: 70 }, en: { x: A + 1.32, z: -1.4, yaw: -22 }, sao: { x: A + 0.45, y: 1.75, z: -2.0, yaw: 20 }, butlong: { x: A - 2.42, y: 1.0, z: -0.95, yaw: 25 } },
      setup: [...nuoc(), ['put', 'hat', HAT, [0, 0, 0], 0, 0], ['show', 'cauvong']],
      cham: [{ goc: 't3.c1', at: 'cvong', d: [0, 1.45, 0.1], tu: 2, den: 4 }, { goc: 't3.c2', at: 'truda', d: [0, 0.35, 0], tu: 3 }],
      beats: [
        { goc: 't3.l1', do: [['show', 'cauvong'], ['size', 'cauvong', 1, 1500, 0.55], ['pose', 'com', 'gasp', [A + 1.0, -0.4]], ['pose', 'ba', 'idle', [A + 0.8, 0.2]], ['pose', 'en', 'idle', [A + 1.8, 0.6]]] },
        { goc: 't3.l2', do: [['show', 'cauvong'], ['size', 'cauvong', 1, 0], ['pose', 'com', 'pointAt', [A + 1.0, -0.6]]],
          interactive: { type: 'tap', goc: 't3.v1', focus: F(A + 3.1, 1.95, -4.4, 6.4, { pitch: 3, fov: 41 }), targets: [
            { at: { at: 'cvong', d: [0, 1.22, 0.05] }, size: 78, do: [['glow', 'cauvong', 0.5, 500, 0], ['size', 'cauvong', 1.1, 350, 1], ['delay', 400, ['size', 'cauvong', 1, 350, 1.1]], ['show', 'chucauvong'], ['size', 'chucauvong', 1, 500, 0.05], ['fx', THAY.cv], ['emit', 'sparkle', { at: 'cvong', d: [0, 1.0, 0.1] }, { n: 18, area: [1.0, 0.4, 0.05] }]] },
            { at: { at: 'dareu', d: [0, 0.78, 0.4] }, size: 78, do: [['glow', 'dareu/reu', 0.5, 500, 0], ['show', 'chureu'], ['size', 'chureu', 1, 500, 0.05], ['fx', THAY.reu], ['emit', 'sparkle', { at: 'dareu', d: [0, 0.7, 0.3] }, { n: 14, area: [0.4, 0.1, 0.1] }]] },
            { at: { at: 'chandat', d: [0, 2.3, 0.7] }, size: 78, sai: true }, { at: { at: 'chandat', d: [-1.35, 0.0, 2.55] }, size: 72, sai: true }],
            onDone: [['pose', 'com', 'cheer', [A + 0.4, 1.2]], ['pose', 'en', 'gasp', [A + 1.8, 0.8]]] } },
        { goc: 't3.l3', focus: F(A + 4.0, 1.05, -4.4, 4.0, { pitch: 5 }), do: [...hienThat, ['show', 'chucauvong'], ['show', 'chureu'], ['size', 'chucauvong', 1, 0], ['size', 'chureu', 1, 0], ['glow', 'cauvong', 0.35, 900, 0], ['delay', 1900, ['glow', 'dareu/reu', 0.35, 900, 0]], ['delay', 1900, ['emit', 'sparkle', { at: 'dareu', d: [0, 0.7, 0.3] }, { ms: 1600, rate: 9, area: [0.4, 0.1, 0.1] }]]] },
        { goc: 't3.l4', focus: F(A + 2.9, 0.82, -2.0, 2.0, { pitch: 7 }), do: [...hienThat, ['glow', 'hat', 0.8, 900, 0], ['fx', 'hat'], ['emit', 'light', 'hat', { ms: 2000, rate: 6, area: [0.08, 0.06, 0.04] }], ['delay', 900, ['put', 'hat', { at: 'truda', d: [0, 0.12, 0.05] }, [0, 0, 0], 900, 0.03]]] },
        { goc: 't3.l5', focus: F(A + 1.95, 0.86, -1.8, 2.7, { pitch: 4 }), do: [...hienThat, ['pose', 'en', 'gasp', [A + 1.7, 1.2], true], ['delay', 1900, ['pose', 'en', 'holdShow', [A + 1.6, 1.4], true]]] },
        { goc: 't3.l6', focus: F(A - 0.5, 0.98, -1.2, 3.0), do: [...hienThat, ['pose', 'ba', 'holdShow', [A - 0.5, 1.4], true], ['delay', 1500, ['pose', 'ba', 'clap', [A - 0.4, 1.4], true]], ['put', 'hat', { at: 'com', d: [0.02, -0.12, 0.26] }, [0, 0, 0], 1100, 0.4], ['delay', 1150, ['hold', 'com', 'hat']], ['delay', 1160, ['pose', 'com', 'holdShow', [A - 0.1, 1.8]]]] },
      ] },
    { zone: 'b', light: 'golden', title: 'Muốn biết thì đi xem',
      camera: { target: [B + 0.1, 1.35, -1.6], yaw: 0, pitch: 4, dist: 5.6, fov: 41 }, close: { target: [B + 0.1, 1.0, -1.7], yaw: 0, pitch: 5, dist: 3.4, fov: 41 }, travelMs: 5400,
      startActors: { ba: { x: B - 1.08, z: -2.15, yaw: 22 }, com: { x: B - 0.42, z: -1.72, yaw: 25 }, baccu: { x: B + 0.95, z: -2.05, yaw: -18 }, en: { x: B + 2.15, z: -0.85, yaw: -30 }, sao: { x: B - 2.0, y: 1.3, z: -0.5, yaw: 25 }, butlong: { x: B - 2.9, y: 1.1, z: -0.9, yaw: 25 } },
      setup: [['hide', 'hat'], ['put', 'gia', 'giave', [0, 0, 0], 0, 0], ['hide', 'gia/cv'], ['hide', 'gia/reu']],
      cham: [{ goc: 't4.c1', at: 'baccu', d: [0, 0.52, 0], tu: 0 }, { goc: 't4.c2', at: 'ba', d: [0, 0.62, 0], tu: 3 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'baccu', 'holdShow', [B + 0.7, 1.4], true], ['delay', 2100, ['pose', 'baccu', 'pointAt', [B + 0.5, 0.6], true]], ['pose', 'com', 'idle', [B + 0.3, 0.9]]] },
        { goc: 't4.l2', focus: F(B - 0.05, 0.92, -1.9, 2.5, { pitch: 6 }), do: [['pose', 'com', 'cheer', [B - 0.2, 1.4], true], ['delay', 500, ['show', 'gia/cv']], ['delay', 510, ['size', 'gia/cv', 1, 900, 0.05]], ['delay', 1100, ['show', 'gia/reu']], ['delay', 1110, ['size', 'gia/reu', 1, 600, [1, 0.05, 1]]], ['delay', 700, ['emit', 'sparkle', { at: 'gia', d: [0, 0.6, 0.1] }, { ms: 1600, rate: 9, area: [0.25, 0.2, 0.02] }]], ['delay', 1900, ['pose', 'com', 'pointAt', [B + 0.1, -0.6], true]]] },
        { goc: 't4.l3', focus: F(B + 0.62, 1.02, -1.9, 2.8, { yaw: -3 }), do: [['show', 'gia/cv'], ['show', 'gia/reu'], ['size', 'gia/cv', 1, 0], ['size', 'gia/reu', 1, 0], ['pose', 'baccu', 'pointAt', [B + 0.2, 0.8], true], ['delay', 1700, ['pose', 'baccu', 'wave', [B + 0.6, 1.2], true]], ['pose', 'com', 'idle', [B + 0.3, 0.6]]] },
        { goc: 't4.l4', focus: F(B - 0.62, 1.08, -1.9, 2.9, { yaw: 3 }), do: [['pose', 'ba', 'holdShow', [B - 0.6, 1.2], true], ['delay', 1600, ['pose', 'ba', 'wave', [B - 0.6, 1.2], true]], ['pose', 'com', 'cheer', [B - 0.6, 1.4]]] },
        { goc: 't4.l5', focus: F(B - 1.35, 1.12, -1.4, 3.2, { yaw: 3 }), do: [['pose', 'sao', 'pointAt', [B - 1.2, 0.4], true], ['delay', 1300, ['pose', 'sao', 'cheer', [B - 1.7, 1.8], true]], ['pose', 'ba', 'idle', [B - 1.1, 1.2]], ['pose', 'com', 'idle', [B - 0.8, 1.2]]] },
        { goc: 't4.l6', focus: F(B - 0.3, 0.96, -1.8, 2.7), do: [['pose', 'com', 'cheer', [B - 0.2, 1.6], true], ['delay', 1200, ['pose', 'com', 'holdShow', [B - 0.2, 1.6], true]], ['pose', 'ba', 'clap', [B - 0.6, 1.2]], ['pose', 'baccu', 'clap', [B + 0.6, 1.2]], ['fly', 'sao', [B - 2.0, 2.0, -0.5], [B - 0.6, 1.4]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { en: { x: -1.74, z: -1.2, yaw: 35 }, ba: { x: -1.58, z: -2.0, yaw: 28 } }, extra: { l1: [['delay', 900, ['fly', 'butlong', [C + 1.05 - 0.9, 1.08, -1.7], [C + 0.9, 0.6]]], ['fly', 'sao', [C + 1.05 - 2.35, 1.15, -2.5], [C + 0.6, 1.5]]] }, sao: { x: -2.35, y: 2.0, z: -2.5 }, butlong: { x: -0.92, y: 1.4, z: -1.7 } }),
  ],
};
