// Chương 29 · Học Ăn, Học Nói, Học Gói, Học Mở.  a: sân đá đỉnh núi, năm bức tranh (x -12) · b: mép sân nhìn ra mây (x 0) · c: mỏm sân cây thông thế (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, CX = [-0.58, 0.16, 0.90, 1.64, 2.38].map((x) => A + x), ZT = -1.29;
const F = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
// tranh thứ k có thẻ thứ k; thẻ nằm trên bệ thấp, lệch một cột (thẻ ếch nằm ngay dưới tranh) để đường kéo không lướt qua ô khác
const COT = [1, 0, 2, 4, 3], K5 = [0, 1, 2, 3, 4], NG = [-10, 0, 0], be = (k) => ({ at: `be${COT[k]}`, d: [0, -0.177, -0.031] }), o = (k) => ({ at: `o${k}`, d: [0, -0.18, 0.012] });
const HAT = { at: 'o4', d: [0, -0.412, 0.10] }, MOT = { x: A - 1.82, z: -1.92 };
const DOC = () => typeof innerWidth !== 'undefined' && innerWidth < innerHeight, CO = () => (DOC() ? 46 : Math.round(Math.min(54, Math.max(46, innerHeight * 0.12))));
const oBe = K5.map((k) => ['put', `cau${k}`, be(k), NG, 0, 0]), oO = K5.map((k) => ['put', `cau${k}`, o(k), [0, 0, 0], 0, 0]), hien = K5.map((k) => ['show', `cau${k}`]);
const nhun = (k, t) => [['delay', t, ['move', `buc${k}`, [0, 0.03, 0.02], 170]], ['delay', t + 190, ['move', `buc${k}`, [0, 0, 0], 230, [0, 0.03, 0.02]]]];
const TRB = { at: 'bantron', d: [0, 0.36, -0.055] }, THB = { at: 'bantron', d: [0, 0.032, 0.363] };
export const CHAPTER_SCRIPT = {
  n: 29, id: 'chunghia-ch29', v: 1, icon: '🖼️',
  cast: ['mot', 'ti', 'en'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    ...Object.fromEntries(K5.map((k) => [`buc${k}`, { zone: 'a', at: `tranh${k}` }])),
    ...Object.fromEntries(K5.map((k) => [`cau${k}`, { zone: 'a', at: be(k), rot: NG, hidden: true }])),
    hat: { at: HAT, rot: [0, 0, -14], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    tranhnho: { zone: 'b', model: 'buc0', at: TRB, rot: [-13, 0, 0] },
    thesai: { zone: 'b', model: 'cau1', at: THB, rot: [-24, 0, 0], scale: 0.72, hidden: true, hold: { socket: 'FRONT', offset: [0, -0.03, 0.2] } },
    thedung: { zone: 'b', model: 'cau0', at: THB, rot: [-24, 0, 0], scale: 0.72, hidden: true, hold: { socket: 'FRONT', offset: [0, -0.03, 0.2] } },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'dawn', title: 'Sân đá trên đỉnh núi',
      camera: { target: [A - 0.35, 1.22, -1.6], yaw: 0, pitch: 4, dist: 5.4, fov: 41 }, close: { target: [A - 1.6, 0.86, -1.3], yaw: 0, pitch: 6, dist: 3.2, fov: 41 },
      startActors: { com: { x: A - 3.12, z: -1.2, yaw: 38 }, mot: { ...MOT, yaw: -10 }, ti: { x: A - 3.78, z: -1.3, yaw: 45 }, en: { x: A - 2.48, z: -1.2, yaw: 25 }, sao: { x: A + 3.2, y: 1.2, z: -1.5, yaw: -25 }, butlong: { x: A - 4.45, y: 0.95, z: -1.55, yaw: 25 } },
      setup: [['put', 'hat', HAT, [0, 0, -14], 0, 0]],
      cham: [{ goc: 't1.c1', at: 'mot', d: [0, 0.24, 0], tu: 1, den: 3 }, { goc: 't1.c2', at: 'buc2', d: [0, 0.42, 0], tu: 0, den: 0 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A + 0.2, 3.6, -1.2], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', HAT, [0, 0, -14], 2300, 0.4]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', HAT]], ['delay', 1200, ['pose', 'com', 'gasp', [A - 0.6, 0.4]]], ['delay', 1500, ['pose', 'ti', 'gasp', [A - 1.2, 0.6]]]] },
        { goc: 't1.l2', focus: F(A - 2.0, 0.74, -1.5, 2.0, 0, 5), do: [['pose', 'mot', 'cheer', [A - 1.75, 1.2], true], ['delay', 1700, ['pose', 'mot', 'pointAt', [A - 2.1, 0.6], true]], ['pose', 'com', 'idle', [A - 1.5, 0.2]]] },
        { goc: 't1.l3', focus: F(A - 3.1, 0.74, -1.3, 2.6, 0), do: [['pose', 'ti', 'gasp', [A - 2.9, 0.9], true], ['delay', 1500, ['pose', 'ti', 'cheer', [A - 3.0, 1.2], true]], ['face', 'en', [A - 2.7, 0.6]], ['pose', 'mot', 'idle', [A - 2.4, 0.2]]] },
        { goc: 't1.l4', focus: F(A - 2.9, 0.74, -1.3, 2.5, 0), do: [['pose', 'en', 'clap', [A - 2.8, 0.9], true], ['delay', 1200, ['pose', 'en', 'pointAt', [A - 2.0, 0.4], true]], ['face', 'com', [A - 2.7, 0.6]], ['face', 'ti', [A - 2.9, 0.4]]] },
        { goc: 't1.l5', focus: F(A + 2.25, 0.72, -1.7, 2.6, 0, 8), do: [['fly', 'sao', [A + 3.12, 0.98, -1.35], [A + 2.9, 1.2], 1.8], ['delay', 900, ['pose', 'sao', 'pointAt', [A + 2.3, 0.2], true]], ['glow', 'hat', 0.7, 700, 0], ['emit', 'sparkle', HAT, { ms: 2600, rate: 9, area: [0.08, 0.05, 0.03] }], ...K5.flatMap((k) => nhun(k, 500 + k * 260))] },
        { goc: 't1.l6', focus: F(A - 2.7, 0.72, -1.2, 2.4, 0), do: [['pose', 'com', 'cheer', [A - 2.9, 2.0], true], ['delay', 1400, ['pose', 'com', 'holdShow', [A - 2.6, 1.6], true]], ['pose', 'mot', 'clap', [A - 1.9, 0.8]], ['face', 'en', [A - 2.0, 0.6]], ['fly', 'sao', [A + 3.2, 1.25, -1.6], [A + 1, 1.4]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Năm bức tranh',
      camera: { target: [A + 0.75, 0.92, -1.7], yaw: 0, pitch: 5, dist: 4.1, fov: 41 }, close: { target: [A + 0.6, 0.8, -1.6], yaw: 0, pitch: 7, dist: 3.4, fov: 41 }, travelMs: 2600,
      startActors: { com: { x: A - 2.5, z: -1.15, yaw: 40 }, mot: { ...MOT, yaw: 10 }, ti: { x: A - 3.2, z: -1.25, yaw: 35 }, en: { x: A - 1.22, z: -0.95, yaw: 50 }, sao: { x: A + 3.25, y: 1.2, z: -1.5, yaw: -25 }, butlong: { x: A - 4.45, y: 0.95, z: -1.55, yaw: 25 } },
      setup: [['put', 'hat', HAT, [0, 0, -14], 0, 0], ...oBe, ...K5.map((k) => ['hide', `cau${k}`])],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 3, den: 3 }, { goc: 't2.c2', at: 'ti', d: [0, 0.42, 0], tu: 1, den: 1 }],
      beats: [
        { goc: 't2.l1', focus: F(A + 0.90, 0.84, -1.8, 3.15, 0, 5), do: [...K5.flatMap((k) => nhun(k, 700 + k * 420)), ...K5.map((k) => ['delay', 700 + k * 420, ['emit', 'sparkle', `buc${k}`, { n: 6, area: [0.24, 0.18, 0.02] }]])] },
        { goc: 't2.l2', focus: F(A - 1.45, 0.72, -1.4, 2.7, 0, 6), do: [['pose', 'mot', 'pointAt', [A - 0.9, 0.4], true], ['delay', 1900, ['pose', 'mot', 'cheer', [A - 1.6, 1.2], true]], ...hien, ...K5.flatMap((k) => [['size', `cau${k}`, 0.05, 0], ['delay', 300 + COT[k] * 220, ['size', `cau${k}`, 1, 380, 0.05]]]), ['face', 'en', [A - 1.3, 1.2]]] },
        { goc: 't2.l3', focus: F(A - 0.62, 0.70, -1.5, 2.6, 0, 6), do: [...hien, ['pose', 'en', 'pointAt', [A - 0.4, -0.1], true], ['delay', 2000, ['pose', 'en', 'holdShow', [A - 0.7, 1.2], true]], ['glow', 'buc0', 0.35, 700, 0], ['delay', 2400, ['glow', 'buc0', 0, 700, 0.35]]] },
        { goc: 't2.l4', focus: F(A - 3.3, 0.74, -1.4, 2.6, 0, 6), do: [['face', 'en', [A - 1.6, 1.0]], ['fly', 'butlong', [A - 4.02, 0.72, -1.25], [A - 3.5, 1.0], 1.6], ['delay', 700, ['pose', 'butlong', 'pointAt', [A - 2.6, 0.8], true]], ['delay', 2300, ['pose', 'butlong', 'holdShow', [A - 3.2, 1.4], true]], ['face', 'com', [A - 2.9, 0.6]], ['face', 'ti', [A - 3.4, 0.4]]] },
        { goc: 't2.l5', focus: F(A + 2.3, 0.76, -1.6, 2.6, 0, 6), do: [['fly', 'sao', [A + 3.12, 1.0, -1.35], [A + 2.6, 1.4], 1.6], ['delay', 700, ['pose', 'sao', 'pointAt', [A + 2.0, 0.0], true]], ...K5.flatMap((k) => nhun(k, 900 + (4 - k) * 380))] },
        { goc: 't2.l6', focus: F(A - 2.2, 0.74, -1.2, 2.45, 0, 6), do: [['pose', 'com', 'cheer', [A - 2.1, 1.8], true], ['delay', 1400, ['pose', 'com', 'pointAt', [A - 1.5, 0.2], true]], ['pose', 'mot', 'clap', [A - 1.6, 1.2]], ['fly', 'sao', [A + 3.6, 1.3, -1.75], [A + 2, 1.4]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Nối tranh với thành ngữ',
      camera: { target: [A + 0.85, 0.80, -1.7], yaw: 0, pitch: 7, dist: 3.6, fov: 41 }, close: { target: [A + 0.85, 0.72, -1.6], yaw: 0, pitch: 7, dist: 3.2, fov: 41 }, travelMs: 2800,
      startActors: { com: { x: A + 3.13, z: -2.12, yaw: -30 }, mot: { ...MOT, yaw: 10 }, ti: { x: A - 3.35, z: -1.2, yaw: 40 }, en: { x: A - 4.0, z: -1.35, yaw: 40 }, sao: { x: A + 3.95, y: 1.35, z: -1.9, yaw: -25 }, butlong: { x: A - 4.45, y: 0.95, z: -1.55, yaw: 25 } },
      setup: [['put', 'hat', HAT, [0, 0, -14], 0, 0], ...hien, ...K5.map((k) => ['size', `cau${k}`, 1, 0]), ...oBe],
      cham: [{ goc: 't3.c1', at: 'buc2', d: [0, 0.40, 0], tu: 2, den: 2 }, { goc: 't3.c2', at: 'hat', d: [-0.32, 0.12, 0.05], tu: 3, den: 3 }],
      beats: [
        { goc: 't3.l1', do: [['pose', 'com', 'pointAt', [A + 2.2, 0.0]], ...K5.flatMap((k) => [['delay', 700 + COT[k] * 260, ['move', `cau${k}`, [0, 0.05, 0], 170]], ['delay', 890 + COT[k] * 260, ['move', `cau${k}`, [0, 0, 0], 210, [0, 0.05, 0]]]])] },
        { goc: 't3.l2', do: [['pose', 'com', 'reachTouch', [A + 2.2, 0.0]]],
          interactive: { type: 'drag', goc: 't3.v1', settleMs: 600, focus: { ...F(A + 0.92, 0.72, -1.7, 3.0, 0, 7), get dist() { return DOC() ? 4.2 : 3.0; } },
            items: K5.map((k) => ({ prop: `cau${k}`, to: o(k), rot: [0, 0, 0], get size() { return CO(); }, get goalSize() { return CO() - 6; }, get snap() { return DOC() ? 20 : Math.round(Math.min(32, innerHeight * 0.075)); }, do: [['emit', 'sparkle', { at: `o${k}`, d: [0, 0, 0.03] }, { n: 9, area: [0.28, 0.08, 0.03] }], ['glow', `buc${k}`, 0.28, 400, 0]] })),
            onDone: [['pose', 'com', 'cheer', [A + 2.6, 1.4]], ['pose', 'mot', 'cheer', [A - 1.2, 1.2]], ['pose', 'ti', 'clap', [A - 1.6, 1.0]], ['pose', 'en', 'clap', [A - 1.4, 1.2]]] } },
        { goc: 't3.l3', focus: F(A + 0.85, 0.82, -1.7, 3.1, 0, 6), do: [...oO, ...K5.map((k) => ['delay', 300 + k * 320, ['glow', `buc${k}`, 0.55, 500, 0.1]]), ...K5.map((k) => ['delay', 300 + k * 320, ['emit', 'light', `buc${k}`, { n: 5, area: [0.26, 0.2, 0.03] }]]), ...K5.map((k) => ['delay', 3300, ['glow', `buc${k}`, 0.2, 900, 0.55]]), ['pose', 'com', 'clap', [A + 2.4, 1.2]]] },
        { goc: 't3.l4', focus: F(A + 2.25, 0.62, -1.6, 2.35, 0, 9), do: [['glow', 'hat', 0.85, 900, 0], ['delay', 500, ['fx', 'hat']], ['emit', 'light', HAT, { ms: 2200, rate: 6, area: [0.08, 0.06, 0.04] }], ['pose', 'com', 'bendPull', [A + 2.5, 0.2]], ['delay', 1300, ['put', 'hat', { at: 'o4', d: [0, -0.33, 0.26] }, [0, 0, 0], 900, 0.03]]] },
        { goc: 't3.l5', focus: F(A - 1.66, 0.76, -1.5, 1.55, 0, 5), do: [['pose', 'mot', 'gasp', [A - 1.3, 1.2], true], ['delay', 1300, ['pose', 'mot', 'cheer', [A - 1.6, 1.4], true]], ['put', 'hat', { at: 'com', d: [-0.02, -0.12, 0.26] }, [0, 0, 0], 900, 0.3], ['delay', 950, ['hold', 'com', 'hat']], ['delay', 960, ['pose', 'com', 'holdShow', [A + 2.7, 1.4]]]] },
        { goc: 't3.l6', focus: F(A - 3.2, 0.74, -1.1, 2.5, 0, 6), do: [['hold', 'com', 'hat'], ['pose', 'com', 'holdShow', [A + 2.7, 1.4]], ['pose', 'ti', 'cheer', [A - 3.0, 1.4], true], ['delay', 1300, ['pose', 'ti', 'clap', [A - 2.7, 1.2], true]], ['pose', 'en', 'clap', [A - 3.3, 1.4]]] },
      ] },
    { zone: 'b', light: 'golden', title: 'Nói đúng chỗ, đúng lúc',
      camera: { target: [B - 0.1, 1.2, -1.6], yaw: 0, pitch: 4, dist: 5.1, fov: 41 }, close: { target: [B - 0.1, 0.92, -1.5], yaw: 0, pitch: 6, dist: 3.4, fov: 41 }, travelMs: 5400,
      startActors: { ti: { x: B - 1.35, z: -1.2, yaw: 40 }, en: { x: B - 2.1, z: -1.15, yaw: 40 }, baccu: { x: B + 0.55, z: -1.52, yaw: -10 }, com: { x: B + 1.28, z: -1.1, yaw: -40 }, sao: { x: B + 2.15, y: 0.98, z: -1.3, yaw: -28 }, butlong: { x: B - 2.75, y: 1.15, z: -1.5, yaw: 28 } },
      setup: [['hide', 'hat'], ['hide', 'thesai'], ['hide', 'thedung']],
      cham: [{ goc: 't4.c1', at: 'baccu', d: [0, 0.52, 0], tu: 2, den: 2 }, { goc: 't4.c2', at: 'ti', d: [0, 0.42, 0], tu: 5, den: 5 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'baccu', 'holdShow', [B + 0.5, 1.6], true], ['delay', 2300, ['pose', 'baccu', 'pointAt', [B - 0.2, 0.8], true]], ['face', 'com', [B + 0.7, 0.2]], ['face', 'ti', [B - 0.4, 0.2]]] },
        { goc: 't4.l2', focus: F(B - 0.9, 0.72, -1.4, 2.6, 0, 7), do: [['show', 'thesai'], ['hold', 'ti', 'thesai'], ['pose', 'ti', 'holdShow', [B - 0.9, 1.4], true], ['delay', 1500, ['drop', 'ti']], ['delay', 1520, ['put', 'thesai', THB, [-24, 0, 0], 700, 0.12]], ['delay', 1560, ['pose', 'ti', 'gasp', [B - 1.0, 1.2], true]], ...lac(2350)] },
        { goc: 't4.l3', focus: F(B + 0.15, 0.92, -1.5, 2.6, 0, 6), do: [['drop', 'ti'], ['show', 'thesai'], ['put', 'thesai', THB, [-24, 0, 0], 0, 0], ['pose', 'baccu', 'clap', [B + 0.3, 1.4], true], ['delay', 1300, ['pose', 'baccu', 'pointAt', [B - 0.2, 0.4], true]], ['pose', 'ti', 'idle', [B - 0.4, 0.6]]] },
        { goc: 't4.l4', focus: F(B + 0.75, 0.80, -1.3, 2.6, 0, 7), do: [['put', 'thesai', { at: 'ti', d: [0.1, -0.1, 0.24] }, [0, 0, 0], 500, 0.15], ['delay', 520, ['size', 'thesai', 0.02, 260, 1]], ['delay', 800, ['hide', 'thesai']], ['show', 'thedung'], ['hold', 'com', 'thedung'], ['pose', 'com', 'holdShow', [B + 0.9, 1.6], true], ['delay', 1620, ['pose', 'com', 'holdShow', [B - 0.3, -0.6], true]], ['delay', 2100, ['drop', 'com']], ['delay', 2120, ['put', 'thedung', THB, [-24, 0, 0], 900, 0.18]], ['delay', 3050, ['emit', 'sparkle', { at: 'bantron', d: [0, 0.16, 0.36] }, { n: 10, area: [0.2, 0.06, 0.03] }]], ['delay', 2560, ['pose', 'com', 'reachTouch', [B - 0.3, -0.6], true]]] },
        { goc: 't4.l5', focus: F(B + 0.95, 0.96, -1.4, 2.9, 0, 6), do: [['drop', 'com'], ['hide', 'thesai'], ['show', 'thedung'], ['put', 'thedung', THB, [-24, 0, 0], 0, 0], ['pose', 'sao', 'cheer', [B + 1.6, 1.4], true], ['delay', 1300, ['pose', 'sao', 'pointAt', [B + 0.2, 0.4], true]], ['pose', 'com', 'cheer', [B + 1.0, 1.6]], ['glow', 'tranhnho', 0.35, 700, 0]] },
        { goc: 't4.l6', focus: F(B - 0.95, 0.80, -1.35, 2.4, 0, 7), do: [['pose', 'ti', 'cheer', [B - 1.0, 1.6], true], ['delay', 1200, ['pose', 'ti', 'holdShow', [B - 0.9, 1.4], true]], ['pose', 'en', 'clap', [B - 1.5, 1.4]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { ti: { x: -1.72, z: -1.22, yaw: 35 } }, sao: { x: 2.75, y: 1.3, z: -1.5 } }),
  ],
};
function lac(t0) { return [['delay', t0, ['put', 'thesai', THB, [-24, 0, -7], 130, 0]], ['delay', t0 + 150, ['put', 'thesai', THB, [-24, 0, 6], 160, 0]], ['delay', t0 + 330, ['put', 'thesai', THB, [-24, 0, -4], 150, 0]], ['delay', t0 + 500, ['put', 'thesai', THB, [-24, 0, 0], 150, 0]]]; }
