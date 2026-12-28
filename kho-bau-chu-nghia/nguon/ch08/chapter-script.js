// Chương 8 · Học Thầy Không Tày Học Bạn.  a: nhà sách nhỏ (x -12) · b: góc quảng trường, hồ thả thuyền giấy (x 0) · c: sân sau nhà sách, giàn nho (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, K = -55.4, NEO = [0, -0.07, 0.17];
const HAT = { at: 'bandoc', d: [0.70, 0.075, 0.12] }, HG = [0, 0, -14];
const GIA = (x, h = 0) => ({ at: 'gia', d: [x, 0.018 + h, 0.012] });      // nằm trên giá sách nghiêng
const O1 = { at: 'khung', d: [-0.80, 0.075, 0.066] }, O2 = { at: 'khung', d: [-0.10, 0.075, 0.066] }, KQ = { at: 'khung', d: [0.72, 0.055, 0.1] };
const VO2 = [{ at: 'bandoc', d: [-0.62, 0.012, 0.02] }, [-90, 0, 12]];      // vở nằm ngoài giá khi hai mảnh lên giá
const tao3 = (k0 = 0) => [1, 2, 3].map((k) => ['size', `manhtao/tao${k}`, k0, 0]);
const BUOC = ['to', 'doi', 'mu', 'thuyen'], G = { at: 'bangap', d: [0, 0.022, 0.08] };
const gap = (k, hieu = true) => [...BUOC.map((n, i) => [i === k ? 'show' : 'hide', `gap/${n}`]), ...(hieu ? [['size', `gap/${BUOC[k]}`, 1, 380, 0.55], ['emit', 'sparkle', { at: 'gap', d: [0, 0.12, 0.04] }, { n: 10, area: [0.14, 0.08, 0.06] }]] : [['size', `gap/${BUOC[k]}`, 1, 0]])];
const bay7 = (hien) => [[hien ? 'hide' : 'show', 'khung/hoi'], [hien ? 'show' : 'hide', 'khung/bay']];
const nho = (id, n, ms = 900, t0 = 0) => Array.from({ length: n }, (_, i) => [['delay', t0 + i * ms, ['turn', id, [0, 0, 6], ms * 0.48]], ['delay', t0 + i * ms + ms * 0.5, ['turn', id, [0, 0, -5], ms * 0.48]]]).flat();
const daGhep = [['put', 'manhtao', O1, [0, 0, 0], 0, 0], ['put', 'manhbon', O2, [0, 0, 0], 0, 0]];
export const CHAPTER_SCRIPT = {
  n: 8, id: 'chunghia-ch08', v: 1, icon: '🧩',
  cast: ['ti', 'may', 'en'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    khung: { zone: 'a', at: 'khung', off: ['bay', 't1', 't2', 't3', 't4', 't5', 't6', 't7'] },
    votoan: { zone: 'a', at: GIA(-0.1), rot: [K, 0, 0] },
    butchi: { zone: 'a', at: { at: 'bandoc', d: [0.36, 0.03, 0.24] }, rot: [0, 12, 0] },
    manhtao: { zone: 'a', at: { at: 'may', d: [0, -0.1, 0.2] }, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.03, 0.2] } },
    manhbon: { zone: 'a', at: { at: 'ti', d: [0, -0.1, 0.2] }, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.03, 0.2] } },
    hat: { at: HAT, rot: HG, hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    gap: { zone: 'b', at: G, off: ['doi', 'mu', 'thuyen'] },
    giaynhau: { zone: 'b', at: { at: 'com', d: NEO }, hold: { socket: 'FRONT', offset: [0, 0.07, 0.24] } },
    thuyencom: { zone: 'b', at: { at: 'com', d: NEO }, hidden: true, hold: { socket: 'FRONT', offset: [0, -0.06, 0.2] } },
    thuyenvang: { zone: 'b', at: { at: 'ho', d: [-0.55, -0.012, 0.42] }, rot: [0, 18, 0], scale: 1.1 },
    thuyencam: { zone: 'b', at: { at: 'ho', d: [0.52, -0.012, 0.34] }, rot: [0, -24, 0], scale: 1.1 },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'day', title: 'Bàn đọc nhà sách nhỏ',
      camera: { target: [A + 0.12, 1.36, -1.1], yaw: 0, pitch: 3, dist: 5.9, fov: 41 }, close: { target: [A, 1.0, -1.4], yaw: 0, pitch: 6, dist: 3.4, fov: 41 },
      startActors: { com: { x: A - 1.72, z: -1.6, yaw: 38 }, ti: { x: A - 0.98, z: -1.42, yaw: 40 }, may: { x: A + 1.22, z: -1.5, yaw: -35 }, sao: { x: A - 1.62, y: 1.38, z: -1.75, yaw: 20 }, butlong: { x: A + 1.95, y: 1.18, z: -1.6, yaw: -20 } },
      setup: [...bay7(false)],
      cham: [{ goc: 't1.c1', at: 'khung', d: [0.35, 0.3, 0.1], tu: 0 }, { goc: 't1.c2', at: 'ti', d: [0, 0.42, 0], tu: 1 }],
      beats: [
        { goc: 't1.l1', do: [['put', 'hat', [A + 2.9, 3.6, 1.0], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', HAT, HG, 2300, 0.4]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', HAT]], ['pose', 'com', 'gasp', [A + 0.3, 0.6]], ['delay', 2700, ['pose', 'may', 'gasp', [A + 0.6, 0.4]]]] },
        { goc: 't1.l2', focus: { target: [A - 0.55, 0.76, -1.35], yaw: 3, pitch: 7, dist: 2.35, fov: 40 }, do: [['put', 'butchi', { at: 'ti', d: [0.07, -0.05, 0.27] }, [0, 24, 8], 500, 0.1], ['pose', 'ti', 'idle', [A - 0.3, 0.2]], ['face', 'com', 'ti']] },
        { goc: 't1.l3', focus: { target: [A - 0.35, 0.72, -1.3], yaw: 2, pitch: 10, dist: 2.1, fov: 40 }, do: [['put', 'butchi', { at: 'bandoc', d: [0.36, 0.03, 0.24] }, [0, 12, 0], 300, 0.1], ['pose', 'ti', 'pointAt', [A + 0.0, 0.1], true], ['delay', 2100, ['pose', 'ti', 'gasp', [A - 0.5, 1.2], true]]] },
        { goc: 't1.l4', focus: { target: [A + 0.6, 0.78, -1.35], yaw: -4, pitch: 6, dist: 2.5, fov: 40 }, do: [['pose', 'may', 'wave', [A + 0.5, 1.0], true], ['delay', 1300, ['pose', 'may', 'pointAt', [A + 0.3, 0.2], true]], ['pose', 'ti', 'idle', [A + 0.4, 0.2]]] },
        { goc: 't1.l5', focus: { target: [A - 0.2, 1.08, -1.9], yaw: 0, pitch: 3, dist: 3.4, fov: 40 }, do: [['fly', 'sao', [A - 1.42, 1.32, -2.05], [A - 0.4, 0.6], 1.6], ['delay', 900, ['pose', 'sao', 'pointAt', [A - 0.4, 0.6], true]], ['delay', 700, ['glow', 'khung/hoi', 0.6, 700, 0]], ['delay', 1500, ['glow', 'khung/hoi', 0, 900, 0.6]], ['delay', 700, ['emit', 'sparkle', KQ, { ms: 1800, rate: 8, area: [0.18, 0.18, 0.02] }]], ['pose', 'ti', 'idle', [A - 0.4, -0.6]]] },
        { goc: 't1.l6', focus: { target: [A - 1.35, 0.78, -1.5], yaw: 4, pitch: 6, dist: 2.4, fov: 40 }, do: [['fly', 'sao', [A - 2.15, 1.3, -1.7], [A - 1.4, 1.2], 1.6], ['pose', 'com', 'cheer', [A - 1.2, 1.6], true], ['delay', 1300, ['pose', 'com', 'pointAt', [A - 0.7, 0.2], true]], ['pose', 'ti', 'cheer', [A - 0.7, 0.9]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Hai mảnh ghép',
      camera: { target: [A + 0.1, 1.05, -1.4], yaw: 0, pitch: 5, dist: 4.5, fov: 41 }, close: { target: [A, 0.92, -1.4], yaw: 0, pitch: 6, dist: 3.2, fov: 41 }, travelMs: 2000,
      startActors: { com: { x: A - 1.72, z: -1.6, yaw: 38 }, ti: { x: A - 0.98, z: -1.42, yaw: 40 }, may: { x: A + 1.22, z: -1.5, yaw: -35 }, sao: { x: A - 2.15, y: 1.3, z: -1.7, yaw: 20 }, butlong: { x: A + 1.95, y: 1.18, z: -1.6, yaw: -20 } },
      setup: [...bay7(false), ['put', 'hat', HAT, HG, 0, 0]],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 3 }, { goc: 't2.c2', at: 'may', d: [0, 0.42, 0], tu: 1 }],
      beats: [
        { goc: 't2.l1', focus: { target: [A + 0.85, 0.60, -1.3], yaw: -3, pitch: 7, dist: 2.3, fov: 40 }, do: [['show', 'manhtao'], ...tao3(0), ['hold', 'may', 'manhtao'], ['pose', 'may', 'holdShow', [A + 0.9, 1.4], true], ...[1, 2, 3].flatMap((k) => [['delay', 300 + k * 520, ['size', `manhtao/tao${k}`, 1, 380, 0.05]], ['delay', 420 + k * 520, ['emit', 'sparkle', 'manhtao', { n: 5, area: [0.08, 0.08, 0.02] }]]])] },
        { goc: 't2.l2', focus: { target: [A - 0.75, 0.60, -1.3], yaw: 3, pitch: 7, dist: 2.3, fov: 40 }, do: [...tao3(1), ['show', 'manhbon'], ['size', 'manhbon', 1, 420, 0.05], ['hold', 'ti', 'manhbon'], ['pose', 'ti', 'holdShow', [A - 0.7, 1.4], true]] },
        { goc: 't2.l3', focus: { target: [A - 0.0, 0.86, -1.5], yaw: 0, pitch: 6, dist: 3.5, fov: 40 }, do: [['pose', 'ti', 'holdShow', [A - 0.4, 1.6]], ['pose', 'may', 'holdShow', [A + 0.6, 1.6]], ['delay', 500, ['glow', 'manhtao', 0.35, 600, 0]], ['delay', 1300, ['glow', 'manhtao', 0, 600, 0.35]], ['delay', 1100, ['glow', 'manhbon', 0.35, 600, 0]], ['delay', 1900, ['glow', 'manhbon', 0, 600, 0.35]]] },
        { goc: 't2.l4', focus: { target: [A + 0.75, 0.84, -1.4], yaw: -3, pitch: 5, dist: 2.8, fov: 40 }, do: [['fly', 'butlong', [A + 0.38, 0.86, -1.72], [A + 0.4, 1.2], 1.9], ['delay', 1000, ['pose', 'butlong', 'cheer', [A + 0.5, 1.2], true]], ['face', 'may', [A + 0.6, 0.8]]] },
        { goc: 't2.l5', focus: { target: [A - 1.3, 0.72, -1.5], yaw: 4, pitch: 6, dist: 2.4, fov: 40 }, do: [['fly', 'butlong', [A + 1.95, 1.18, -1.6], [A + 1.2, 1.4]], ['pose', 'com', 'cheer', [A - 1.2, 1.6], true], ['delay', 1300, ['pose', 'com', 'pointAt', [A - 0.6, 0.0], true]], ['pose', 'ti', 'holdShow', [A - 1.3, 1.0]]] },
        { goc: 't2.l6', focus: { target: [A + 0.0, 0.80, -1.5], yaw: 0, pitch: 6, dist: 3.1, fov: 40 }, do: [['fly', 'sao', [A - 0.05, 0.86, -1.6], [A, 1.6], 1.8], ['delay', 900, ['pose', 'sao', 'cheer', [A, 1.8], true]], ['pose', 'ti', 'holdShow', [A - 0.5, 1.6]], ['pose', 'may', 'holdShow', [A + 0.7, 1.6]]] },
      ] },
    { zone: 'a', light: 'golden', title: 'Ghép mảnh vào khung',
      camera: { target: [A + 0.0, 1.1, -1.5], yaw: 0, pitch: 4, dist: 4.1, fov: 41 }, close: { target: [A, 1.0, -1.5], yaw: 0, pitch: 5, dist: 3.1, fov: 41 }, travelMs: 1800,
      startActors: { com: { x: A - 1.78, z: -1.6, yaw: 38 }, ti: { x: A - 0.98, z: -1.42, yaw: 40 }, may: { x: A + 1.22, z: -1.5, yaw: -35 }, sao: { x: A - 2.0, y: 1.3, z: -1.75, yaw: 25 }, butlong: { x: A + 1.95, y: 1.18, z: -1.6, yaw: -20 } },
      setup: [...bay7(false), ['drop', 'may'], ['drop', 'ti'], ['show', 'manhtao'], ['show', 'manhbon'], ...tao3(1), ['size', 'manhbon', 1, 0], ['put', 'votoan', VO2[0], VO2[1], 0, 0], ['put', 'manhtao', GIA(-0.29), [K, 0, 0], 500, 0.12], ['put', 'manhbon', GIA(0.27), [K, 0, 0], 500, 0.12], ['put', 'hat', HAT, HG, 0, 0]],
      cham: [{ goc: 't3.c1', at: 'may', d: [0, 0.42, 0], tu: 0 }, { goc: 't3.c2', at: 'ti', d: [0, 0.42, 0], tu: 0 }],
      beats: [
        { goc: 't3.l1', focus: { target: [A - 0.05, 0.92, -1.5], yaw: 0, pitch: 9, dist: 2.8, fov: 40 }, do: [['delay', 700, ['emit', 'sparkle', GIA(-0.29, 0.1), { n: 8, area: [0.12, 0.08, 0.05] }]], ['delay', 1100, ['emit', 'sparkle', GIA(0.27, 0.1), { n: 8, area: [0.12, 0.08, 0.05] }]], ['pose', 'ti', 'idle', [A - 0.4, 0.6]], ['pose', 'may', 'idle', [A + 0.6, 0.6]]] },
        { goc: 't3.l2', do: [['pose', 'com', 'pointAt', [A - 0.9, 0.4]], ['put', 'manhtao', GIA(-0.29), [K, 0, 0], 0, 0], ['put', 'manhbon', GIA(0.27), [K, 0, 0], 0, 0]],
          interactive: { type: 'drag', goc: 't3.v1', focus: { target: [A - 0.1, 1.06, -1.7], yaw: 0, pitch: 6, dist: 2.85, fov: 40 },
            items: [['manhtao', O1], ['manhbon', O2]].map(([prop, to]) => ({ prop, to, rot: [0, 0, 0], size: 92, goalSize: 82, get snap() { return Math.round(Math.min(innerHeight * 0.13, innerWidth * 0.07)); }, do: [['emit', 'sparkle', to, { n: 12, area: [0.16, 0.16, 0.02] }]] })),
            onDone: [['pose', 'com', 'cheer', [A - 1.2, 1.4]], ['pose', 'ti', 'cheer', [A - 0.6, 0.8]], ['pose', 'may', 'clap', [A + 0.8, 0.8]]] } },
        { goc: 't3.l3', focus: { target: [A - 0.1, 1.4, -2.2], yaw: 0, pitch: 3, dist: 2.35, fov: 40 }, do: [...daGhep, ['delay', 300, ['glow', 'manhtao', 0.3, 500, 0]], ['delay', 300, ['glow', 'manhbon', 0.3, 500, 0]], ['delay', 1100, ['glow', 'manhtao', 0, 600, 0.3]], ['delay', 1100, ['glow', 'manhbon', 0, 600, 0.3]], ['delay', 1300, ['hide', 'khung/hoi']], ['delay', 1300, ['show', 'khung/bay']], ['delay', 1300, ['size', 'khung/bay', 1, 520, 0.05]], ['delay', 1450, ['fx', KQ]]] },
        { goc: 't3.l4', focus: { target: [A - 0.45, 1.02, -1.8], yaw: 0, pitch: 4, dist: 3.3, fov: 40 }, do: [...bay7(true), ['size', 'khung/bay', 1, 0], ['put', 'votoan', GIA(-0.1), [K, 0, 0], 700, 0.15], ...[1, 2, 3, 4, 5, 6, 7].flatMap((k) => { const t = 200 + k * 270 + (k > 3 ? 300 : 0); return [['delay', t, ['show', `khung/t${k}`]], ['delay', t, ['size', `khung/t${k}`, 1, 260, 0.05]]]; }), ['pose', 'ti', 'cheer', [A - 0.7, 1.0], true], ['delay', 1500, ['pose', 'ti', 'pointAt', [A - 0.2, -0.4], true]]] },
        { goc: 't3.l5', focus: { target: [A + 0.65, 0.94, -1.5], yaw: -3, pitch: 5, dist: 2.6, fov: 40 }, do: [['pose', 'may', 'cheer', [A + 0.9, 1.4], true], ['delay', 1300, ['pose', 'may', 'clap', [A + 0.7, 1.4], true]], ['pose', 'ti', 'clap', [A, 0.6]]] },
        { goc: 't3.l6', focus: { target: [A + 0.45, 0.82, -1.25], yaw: -2, pitch: 7, dist: 2.3, fov: 40 }, do: [['fly', 'sao', [A + 0.1, 0.92, -1.72], [A + 0.4, 1.0], 2.2], ['delay', 1000, ['pose', 'sao', 'pointAt', [A + 0.7, 0.4], true]], ['glow', 'hat', 0.8, 900, 0], ['delay', 500, ['fx', 'hat']], ['emit', 'light', 'hat', { ms: 2200, rate: 6, area: [0.08, 0.06, 0.04] }], ['delay', 900, ['put', 'hat', { at: 'bandoc', d: [0.70, 0.2, 0.14] }, [0, 0, 0], 900, 0.03]], ['pose', 'may', 'gasp', [A + 0.7, 1.0]]] },
      ] },
    { zone: 'b', light: 'day', title: 'Hỏi bạn, chỉ bạn',
      camera: { target: [B + 0.45, 1.14, -1.4], yaw: 0, pitch: 4, dist: 5.3, fov: 41 }, close: { target: [B - 0.4, 0.86, -1.3], yaw: 0, pitch: 7, dist: 3.2, fov: 41 }, travelMs: 5400,
      startActors: { com: { x: B - 1.5, z: -1.2, yaw: 42 }, en: { x: B + 0.4, z: -1.3, yaw: -35 }, ti: { x: B + 1.28, z: -0.92, yaw: 15 }, may: { x: B + 3.55, z: -0.75, yaw: -40 }, sao: { x: B - 1.95, y: 1.4, z: -1.75, yaw: 20 }, butlong: { x: B + 1.25, y: 1.3, z: -1.95, yaw: -10 } },
      setup: [['hide', 'hat'], ...gap(0, false), ['show', 'giaynhau'], ['hold', 'com', 'giaynhau'], ['hide', 'thuyencom'], ...nho('thuyenvang', 12, 1500), ...nho('thuyencam', 12, 1700, 400)],
      cham: [{ goc: 't4.c1', at: 'butlong', d: [0, 0.42, 0], tu: 2 }, { goc: 't4.c2', at: 'en', d: [0, 0.42, 0], tu: 1, den: 3 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'com', 'holdShow', [B - 0.9, 1.2], true], ['face', 'en', 'com']] },
        { goc: 't4.l2', focus: { target: [B - 0.35, 0.72, -1.25], yaw: 0, pitch: 12, dist: 2.5, fov: 40 }, do: [['pose', 'com', 'holdShow', [B - 0.9, -0.98]], ['delay', 480, ['drop', 'com']], ['delay', 480, ['put', 'giaynhau', { at: 'bangap', d: [-0.42, 0.024, 0.16] }, [-90, 0, 20], 600, 0.12]], ['pose', 'en', 'pointAt', [B - 0.4, 0.2], true], ['delay', 1300, ['pose', 'en', 'reachTouch', [B - 0.4, 0.0], true]], ['delay', 1150, ['pose', 'com', 'idle', [B - 0.6, 0.4]]]],
          interactive: { type: 'swipe', strokes: 6, at: { at: 'bangap', d: [0, 0.06, 0.08] }, size: 200, hint: '👆 Vuốt trên giấy để gấp thuyền', doneText: '⛵ Thuyền giấy xong rồi!', focus: { target: [B - 0.5, 0.66, -1.25], yaw: 0, pitch: 15, dist: 2.0, fov: 40 }, steps: [{ at: 0.32, do: gap(1) }, { at: 0.65, do: gap(2) }], onDone: [...gap(3), ['fx', { at: 'gap', d: [0, 0.12, 0.05] }], ['pose', 'en', 'cheer', [B - 0.1, 1.2]], ['pose', 'com', 'clap', [B - 0.9, 1.2]]] } },
        { goc: 't4.l3', focus: { target: [B - 0.95, 0.76, -1.15], yaw: 4, pitch: 7, dist: 2.35, fov: 40 }, do: [...gap(3, false), ['hide', 'giaynhau'], ['show', 'thuyencom'], ['size', 'thuyencom', 1, 420, 0.05], ['hold', 'com', 'thuyencom'], ['pose', 'com', 'holdShow', [B - 0.8, 1.4], true], ['emit', 'sparkle', 'thuyencom', { ms: 1400, rate: 8, area: [0.12, 0.08, 0.05] }], ['pose', 'en', 'clap', [B - 0.4, 0.8]]] },
        { goc: 't4.l4', focus: { target: [B + 1.2, 0.8, -1.1], yaw: -3, pitch: 6, dist: 2.5, fov: 40 }, do: [['pose', 'com', 'holdShow', [B - 0.9, -0.98]], ['delay', 480, ['drop', 'com']], ['delay', 480, ['put', 'thuyencom', { at: 'bangap', d: [-0.36, 0.022, 0.12] }, [0, 16, 0], 700, 0.12]], ['delay', 1150, ['pose', 'com', 'idle', [B - 0.6, 0.6]]], ['pose', 'ti', 'holdShow', [B + 1.3, 1.6], true], ['delay', 1600, ['pose', 'ti', 'cheer', [B + 1.2, 1.6], true]], ['face', 'en', 'ti']] },
        { goc: 't4.l5', focus: { target: [B + 0.80, 0.86, -1.5], yaw: -2, pitch: 6, dist: 2.8, fov: 40 }, do: [['fly', 'butlong', [B + 0.84, 1.14, -1.6], [B + 0.8, 1.2], 1.6], ['delay', 900, ['pose', 'butlong', 'pointAt', [B + 1.2, 0.8], true]], ['delay', 2300, ['pose', 'butlong', 'cheer', [B + 0.7, 1.2], true]], ['pose', 'en', 'idle', [B + 0.7, 1.2]], ['pose', 'ti', 'idle', [B + 1.0, 1.4]]] },
        { goc: 't4.l6', focus: { target: [B + 1.75, 0.80, -1.5], yaw: 0, pitch: 9, dist: 3.7, fov: 40 }, do: [['fly', 'butlong', [B + 2.98, 1.26, -1.75], [B + 2.6, 1], 2.2], ['delay', 500, ['fly', 'sao', [B + 1.62, 1.34, -1.5], [B + 1.6, 2.2], 3.2]], ['delay', 1700, ['pose', 'sao', 'wave', [B + 1.6, 2.4], true]], ['walk', 'com', [B - 0.12, -0.7], [B + 1.3, 0.3], 1.9], ['put', 'thuyencom', { at: 'ho', d: [-0.18, -0.012, 0.55] }, [0, 10, 0], 1500, 0.45], ['put', 'gap', { at: 'ho', d: [0.18, -0.012, 0.18] }, [0, -14, 0], 1500, 0.6], ...nho('thuyencom', 6, 1400, 1600), ...nho('gap', 6, 1500, 1700), ['pose', 'ti', 'clap', [B + 1.8, 0.6]], ['pose', 'may', 'cheer', [B + 2.9, 0.8]], ['pose', 'en', 'cheer', [B + 1.0, 0.8]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { ti: { x: -1.72, z: -1.22, yaw: 35 }, may: { x: -2.42, z: -1.0, yaw: 40 } }, sao: { x: -2.15, y: 1.32, z: -1.5 } }),
  ],
};
