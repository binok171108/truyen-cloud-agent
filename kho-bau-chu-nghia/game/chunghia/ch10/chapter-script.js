// Chương 10 · Cái Khó Ló Cái Khôn.  a: trang trại nhà Na, giếng và hố nông (x -12) · b: sân sau nhà Na, bàn hộp bánh (x 0) · c: kho rơm và xe bò (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, HX = A - 0.375, HZ = -0.875;      // tâm hố nông
const F = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const QUAI = [HX, 0.095, HZ];      // tay cầm của quai gàu khi gàu nằm dưới hố
const QD = ['turn', 'gau/quai', [0, 0, 0], 0];
const G0 = ['put', 'gau', 'ho', [0, 50, 0], 0, 0];
const MOC0 = [HX - 0.036, QUAI[1] + 0.02, HZ], NHAC = 0.40, RD = [0, 0, -72];      // chỗ móc gậy vào quai · độ cao nhấc gàu
const NAMGHE = { at: 'ghe', d: [-0.42, 0.022, 0.02] }, DAYGHE = { at: 'ghe', d: [0.28, 0.02, 0.17] };
const LEN = (ms) => [['put', 'gau', [HX, -0.335 + NHAC, HZ], [0, 50, 0], ms, 0], ['put', 'gaymoc', [HX - 0.024, QUAI[1] + NHAC + 0.034, HZ], [0, 0, -98], ms, 0]];
const lac = (t0, n = 3) => Array.from({ length: n }, (_, i) => [['delay', t0 + i * 700, ['turn', 'gau', [0, 50, 5 - i], 340]], ['delay', t0 + 350 + i * 700, ['turn', 'gau', [0, 50, i - 4], 340]]]).flat();
export const CHAPTER_SCRIPT = {
  n: 10, id: 'chunghia-ch10', v: 1, icon: '🪣',
  cast: ['ngo', 'na'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    gau: { zone: 'a', at: 'mienggieng', rot: [0, 50, 0], hold: { socket: 'FRONT', offset: [0, -0.16, 0.24], euler: [0, 0, 0] } },
    hat: { at: { at: 'mienggieng', d: [0, 0.18, 0] }, rot: [0, 0, 0], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    canh: { zone: 'a', at: { at: 'rao', d: [0.02, 0.98, 0.02] }, rot: [-9, 0, 176], hold: { socket: 'FRONT', offset: [0.45, 0.05, 0.2], euler: [0, 0, 90] } },
    day: { zone: 'a', at: { at: 'coc', d: [0, 0.01, 0.06] }, rot: [0, 0, 0], hold: { socket: 'FRONT', offset: [0, 0.13, 0.2], euler: [0, 0, 0] } },
    gaymoc: { zone: 'a', at: NAMGHE, rot: [0, 0, -90], hidden: true },
    hop: { zone: 'b', at: { at: 'bb', d: [0.08, 0, 0.05] }, rot: [0, 0, 0] },
    banh1: { model: 'banhle', zone: 'b', at: { at: 'bb', d: [-0.2, 0.2, 0.1] }, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.09, 0.2] } },
    banh2: { model: 'banhle', zone: 'b', at: { at: 'bb', d: [0.3, 0.2, 0.1] }, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.09, 0.2] } },
    ga1: { model: 'gacon', zone: 'a', at: [A - 2.35, 0, -0.72], rot: [0, 30, 0] }, ga2: { model: 'gacon', zone: 'a', at: [A - 2.62, 0, -0.5], rot: [0, -20, 0] },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'morning', title: 'Giếng làng trang trại',
      camera: { target: [A + 0.0, 0.98, -1.5], yaw: 0, pitch: 6, dist: 5.3, fov: 41 }, close: F(A - 0.4, 0.72, -1.1, 3.1),
      startActors: { com: { x: A - 0.2, z: -1.64, yaw: -20 }, na: { x: A + 0.52, z: -1.66, yaw: -20 }, ngo: { x: A - 0.92, z: -1.62, yaw: -30 }, sao: { x: A + 0.15, y: 1.5, z: -2.0, yaw: -10 }, butlong: { x: A + 1.45, y: 1.2, z: -1.9, yaw: -20 } },
      setup: [['put', 'gau', 'mienggieng', [0, 50, 0], 0, 0], QD],
      cham: [{ goc: 't1.c1', at: 'gau', d: [0.05, 0.5, 0.1], tu: 2, den: 4 }, { goc: 't1.c2', at: 'na', d: [0, 0.5, 0], tu: 3 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['size', 'hat', 1, 0], ['put', 'hat', [A + 2.4, 4.2, -2.4], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', { at: 'mienggieng', d: [0, 0.17, 0] }, [0, 0, -12], 2300, 0.5]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', { at: 'mienggieng', d: [0, 0.3, 0] }]], ['pose', 'com', 'gasp', [A - 0.7, 0.6]], ['delay', 900, ['pose', 'na', 'pointAt', [A - 0.7, 0.2]]], ['delay', 2500, ['pose', 'ngo', 'gasp', [A - 1.2, 0.4]]]] },
        { goc: 't1.l2', focus: F(A - 0.7, 0.42, -1.2, 2.9, 0, 13), do: [['hide', 'hat'], ['pose', 'ngo', 'reachTouch', [A - 1.42, -1.45]], ['delay', 700, ['put', 'gau', [A - 1.0, 0.72, -1.12], [0, 50, -70], 420, 0.15]], ['delay', 1130, ['put', 'gau', 'ho', [0, 50, 0], 620, 0.22]], ['delay', 1200, ['pose', 'ngo', 'gasp', [A - 0.5, 0.2]]], ['delay', 1800, ['turn', 'gau', [0, 50, 7], 160]], ['delay', 1970, ['turn', 'gau', [0, 50, -4], 200]], ['delay', 2180, ['turn', 'gau', [0, 50, 0], 200]], ['delay', 900, ['pose', 'na', 'gasp', [A - 0.2, 0.4]]]] },
        { goc: 't1.l3', focus: F(A - 0.65, 0.34, -1.25, 2.5, 4, 11), do: [G0, ['pose', 'ngo', 'gasp', [A - 0.75, 1.2], true], ['delay', 1300, ['pose', 'ngo', 'pointAt', [A - 0.5, 0.2], true]]] },
        { goc: 't1.l4', focus: F(A + 0.2, 0.66, -1.5, 2.3, -3, 6), do: [['pose', 'na', 'wave', [A + 0.15, 1.4], true], ['delay', 1400, ['pose', 'na', 'holdShow', [A + 0.1, 1.4], true]], ['pose', 'com', 'idle', [A + 0.1, 0.8]]] },
        { goc: 't1.l5', focus: F(A - 0.25, 0.36, -1.0, 2.5, 0, 13), do: [['fly', 'sao', [A - 1.22, 0.52, -0.95], [A - 1.0, 1.2], 1.6], ['delay', 900, ['pose', 'sao', 'pointAt', [A - 0.3, 0.3], true]], ['delay', 1100, ['emit', 'sparkle', QUAI, { ms: 1800, rate: 10, area: [0.12, 0.04, 0.03] }]], ['delay', 1100, ['glow', 'gau/quai', 0.6, 500, 0]], ['delay', 2600, ['glow', 'gau/quai', 0, 600, 0.6]], ['face', 'ngo', [A - 0.5, 0.2]], ['pose', 'com', 'idle', [A - 0.3, 0.6]]] },
        { goc: 't1.l6', focus: F(A - 0.2, 0.32, -1.2, 2.45, 0, 12), do: [['fly', 'sao', [A + 0.95, 1.2, -1.12], [A + 0.4, 1]], ['pose', 'com', 'bendPull', [A - 0.3, 0.2], true], ['delay', 1700, ['pose', 'com', 'gasp', [A - 0.2, 1.6], true]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Cành cây và sợi dây',
      camera: { target: [A + 0.5, 0.98, -1.5], yaw: 0, pitch: 6, dist: 4.7, fov: 41 }, close: F(A + 1.2, 0.8, -1.6, 3.0), travelMs: 1800,
      startActors: { com: { x: A - 0.2, z: -1.64, yaw: 5 }, na: { x: A + 0.52, z: -1.66, yaw: -20 }, ngo: { x: A - 0.92, z: -1.62, yaw: 20 }, sao: { x: A + 0.95, y: 1.2, z: -1.12, yaw: -10 }, butlong: { x: A + 1.75, y: 1.2, z: -1.9, yaw: -15 } },
      setup: [G0, QD, ['hide', 'hat'], ['reset', 'canh'], ['reset', 'day'], ['hide', 'gaymoc'], ['show', 'canh'], ['show', 'day']],
      cham: [{ goc: 't2.c1', at: 'canh', d: [0, -0.05, 0.05], tu: 2 }, { goc: 't2.c2', at: 'day', d: [0.05, 0.1, 0.05], tu: 2 }],
      beats: [
        { goc: 't2.l1', focus: F(A + 0.1, 0.36, -1.2, 2.6, 0, 12), do: [['pose', 'na', 'bendPull', [A + 0.1, 0.0], true], ['delay', 1500, ['pose', 'na', 'holdShow', [A + 0.3, 1.4], true]], ['face', 'com', [A + 0.2, 0.2]], ['face', 'ngo', [A - 0.3, 0.2]]] },
        { goc: 't2.l2', focus: F(A - 0.55, 0.44, -1.35, 2.4, 3, 9), do: [['pose', 'ngo', 'cheer', [A - 0.6, 1.2], true], ['delay', 1200, ['pose', 'ngo', 'pointAt', [A + 0.6, 0.0], true]]] },
        { goc: 't2.l3', focus: F(A + 1.75, 0.68, -1.9, 3.1, 0, 7), do: [['walk', 'na', [A + 2.2, -1.72], [A + 2.2, 0.8], 1.7], ['delay', 150, ['walk', 'com', [A + 1.2, -1.76], [A + 1.5, 0.6], 1.5]], ['delay', 350, ['walk', 'ngo', [A + 0.42, -1.72], [A + 1.0, 0.4], 1.5]]],
          interactive: { type: 'tap', hint: '👆 Chạm cành cây và sợi dây', doneText: '🌿 Có cành và dây rồi!', focus: F(A + 1.75, 0.68, -1.9, 3.1, 0, 7), targets: [
            { at: { at: 'rao', d: [0.02, 0.72, 0.06] }, size: 92, do: [['pose', 'com', 'holdShow', [A + 1.35, 1.4]], ['put', 'canh', { at: 'com', d: [0.45, -0.12, 0.28] }, [0, 0, 90], 700, 0.15], ['delay', 720, ['hold', 'com', 'canh']]] },
            { at: { at: 'coc', d: [0, -0.1, 0.08] }, size: 84, do: [['pose', 'na', 'holdShow', [A + 2.1, 1.4]], ['put', 'day', { at: 'na', d: [0, 0.05, 0.26] }, [0, 0, 0], 700, 0.15], ['delay', 720, ['hold', 'na', 'day']]] }], settleMs: 1000 } },
        { goc: 't2.l4', focus: F(A + 1.6, 0.68, -1.7, 2.8, 2, 7), do: [['hold', 'com', 'canh'], ['hold', 'na', 'day'], ['pose', 'com', 'holdShow', [A + 1.35, 1.4]], ['pose', 'na', 'holdShow', [A + 2.0, 1.4]], ['fly', 'butlong', [A + 1.7, 0.98, -1.95], [A + 1.6, 1.4], 1.6], ['delay', 700, ['pose', 'butlong', 'wave', [A + 1.6, 1.4], true]]] },
        { goc: 't2.l5', focus: F(A + 1.25, 0.52, -1.65, 2.5, 3, 8), do: [['pose', 'com', 'holdShow', [A + 1.3, 1.4], true], ['fly', 'butlong', [A + 1.75, 1.3, -1.95], [A + 1.2, 1]], ['pose', 'ngo', 'cheer', [A + 0.8, 1.2]]] },
        { goc: 't2.l6', focus: F(A + 1.1, 0.64, -1.7, 2.8, 0, 7), do: [['fly', 'sao', [A + 0.82, 0.98, -1.85], [A + 0.9, 1.4], 1.6], ['delay', 800, ['pose', 'sao', 'cheer', [A + 0.9, 1.4], true]], ['pose', 'ngo', 'clap', [A + 0.7, 1.2]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Ghép gậy, móc gàu',
      camera: { target: [A + 0.2, 0.7, -1.3], yaw: 0, pitch: 9, dist: 4.1, fov: 41 }, close: F(A + 0.1, 0.62, -1.1, 3.0, 0, 9), travelMs: 2400,
      startActors: { com: { x: HX + 0.80, z: HZ - 0.24, yaw: -40 }, ngo: { x: A - 0.95, z: -1.58, yaw: 20 }, na: { x: A + 1.5, z: -1.58, yaw: -10 }, sao: { x: A + 0.72, y: 1.12, z: -1.95, yaw: 0 }, butlong: { x: A + 2.2, y: 1.1, z: -1.9, yaw: -20 } },
      setup: [G0, QD, ['hide', 'hat'], ['hide', 'gaymoc'], ['show', 'canh'], ['show', 'day']],
      cham: [{ goc: 't3.c1', at: 'gaymoc', d: [0.4, 0.1, 0.05], tu: 2 }, { goc: 't3.c2', at: 'ngo', d: [0, 0.42, 0], tu: 4 }],
      beats: [
        { goc: 't3.l1', do: [['drop', 'com'], ['drop', 'na'], ['put', 'canh', NAMGHE, [0, 0, -90], 900, 0.12], ['put', 'day', DAYGHE, [-78, 0, 0], 900, 0.12], ['pose', 'ngo', 'idle', [A - 0.3, 0.8]], ['pose', 'na', 'idle', [A + 1.4, 0.8]], ['delay', 1300, ['emit', 'sparkle', { at: 'ghe', d: [0, 0.08, 0.05] }, { ms: 1200, rate: 9, area: [0.45, 0.05, 0.05] }]], ['delay', 2300, ['emit', 'sparkle', QUAI, { ms: 1200, rate: 9, area: [0.1, 0.05, 0.03] }]]] },
        { goc: 't3.l2', do: [['put', 'canh', NAMGHE, [0, 0, -90], 0, 0], ['put', 'day', DAYGHE, [-78, 0, 0], 0, 0], G0, ['pose', 'com', 'idle', [HX + 0.4, 0.8]]],
          interactive: { type: 'drag', goc: 't3.v1', focus: F(A + 0.64, 0.40, -0.95, 2.9, 0, 14), settleMs: 500, items: [
            { prop: 'day', g: 0, to: { at: 'ghe', d: [-0.18, 0.11, 0.05] }, rot: [-60, 0, 0], size: 84, goalSize: 76, snap: 50, grab: [0, 0.0, 0.08], do: [['size', 'day', 0.02, 300, 1], ['delay', 310, ['hide', 'day']], ['fx', { at: 'ghe', d: [-0.2, 0.08, 0.06] }], ['delay', 200, ['hide', 'canh']]] },
            { prop: 'gaymoc', g: 1, to: MOC0, rot: RD, size: 88, goalSize: 80, snap: 50, grab: [0, 0.02, 0], do: [['pose', 'com', 'reachTouch', [HX + 0.1, HZ + 0.6]], ['fx', QUAI]] }],
            onDone: [['hide', 'canh'], ['hide', 'day'], ...LEN(1300), ['delay', 1300, ['emit', 'sparkle', [HX, 0.35, HZ], { ms: 900, rate: 12, area: [0.12, 0.1, 0.05] }]], ['pose', 'com', 'holdShow', [HX + 0.2, HZ + 0.6]], ['pose', 'ngo', 'cheer', [A - 0.3, 0.8]], ['pose', 'na', 'clap', [A + 1.2, 0.8]]] } },
        { goc: 't3.l3', focus: F(A - 0.12, 0.42, -1.0, 2.3, 0, 10), do: [['hide', 'canh'], ['hide', 'day'], ['show', 'gaymoc'], ['size', 'gaymoc', 1, 0], QD, ...LEN(0), ['pose', 'com', 'holdShow', [HX + 0.2, HZ + 0.6]], ...lac(200), ['delay', 500, ['glow', 'gaymoc', 0.4, 700, 0]], ['delay', 1900, ['glow', 'gaymoc', 0, 700, 0.4]]] },
        { goc: 't3.l4', focus: F(A - 0.2, 0.52, -1.0, 2.3, 0, 8), do: [QD, ...LEN(0), ['show', 'hat'], ['size', 'hat', 1.25, 700, 0.05], ['put', 'hat', [HX, 0.25, HZ], [0, 0, 0], 0, 0], ['delay', 60, ['put', 'hat', [HX, 0.74, HZ + 0.02], [0, 0, 0], 1500, 0.05]], ['delay', 300, ['glow', 'hat', 0.8, 900, 0]], ['delay', 1500, ['fx', [HX, 0.76, HZ]]], ['delay', 300, ['emit', 'light', [HX, 0.6, HZ], { ms: 2200, rate: 7, area: [0.12, 0.14, 0.04] }]], ['pose', 'com', 'holdShow', [HX + 0.2, HZ + 0.6]], ['pose', 'ngo', 'gasp', [HX, 0.8]]] },
        { goc: 't3.l5', focus: F(A - 0.4, 0.46, -1.35, 2.4, 0, 8), do: [['show', 'hat'], ['size', 'hat', 1, 400], ['put', 'hat', [A - 0.02, 1.0, -1.45], [0, 0, 0], 900, 0.1], ['put', 'gau', { at: 'ngo', d: [0, -0.18, 0.28] }, [0, 90, 0], 900, 0.12], ['delay', 500, ['turn', 'gau/quai', [78, 0, 0], 420]], ['delay', 920, ['hold', 'ngo', 'gau']], ['delay', 920, ['pose', 'ngo', 'holdShow', [A - 0.7, 1.4], true]], ['pose', 'com', 'idle', [HX + 0.2, HZ + 0.9]], ['delay', 460, ['put', 'gaymoc', NAMGHE, [0, 0, -90], 900, 0.25]], ['delay', 1000, ['pose', 'com', 'clap', [A + 0.1, 1.2]]]] },
        { goc: 't3.l6', focus: F(A + 0.5, 0.66, -1.35, 3.0, 0, 6), do: [['drop', 'ngo'], ['turn', 'gau/quai', [78, 0, 0], 0], ['put', 'gau', 'mienggieng', [0, 50, 0], 900, 0.2], ['pose', 'ngo', 'cheer', [A - 0.5, 1.4]], ['put', 'gaymoc', NAMGHE, [0, 0, -90], 0, 0], ['pose', 'na', 'cheer', [A + 1.35, 1.6], true], ['delay', 1300, ['pose', 'na', 'clap', [A + 1.3, 1.6], true]], ['pose', 'com', 'holdShow', [A + 0.6, 1.6]], ['put', 'hat', { at: 'com', d: [0, -0.1, 0.26] }, [0, 0, 0], 1100, 0.1], ['delay', 1150, ['hold', 'com', 'hat']]] },
      ] },
    { zone: 'b', light: 'golden', title: 'Nghĩ ba cách',
      camera: { target: [B + 0.25, 1.15, -2.0], yaw: 0, pitch: 5, dist: 5.3, fov: 41 }, close: F(B + 0.0, 0.8, -1.7, 3.0), travelMs: 5400,
      startActors: { ngo: { x: B - 0.23, z: -2.1, yaw: 5 }, na: { x: B - 1.05, z: -1.55, yaw: 30 }, com: { x: B + 1.1, z: -1.38, yaw: -25 }, baccu: { x: B + 2.45, z: -1.15, yaw: -35 }, sao: { x: B - 0.75, y: 1.5, z: -2.1, yaw: 10 }, butlong: { x: B + 1.3, y: 1.45, z: -2.35, yaw: -15 } },
      setup: [['drop', 'ngo'], ['hide', 'hat'], ['hide', 'banh1'], ['hide', 'banh2'], ['put', 'gau', [B - 2.35, 0, -2.45], [0, 40, 0], 0, 0], ['turn', 'gau/quai', [68, 0, 0], 0], ['reset', 'hop'], ['move', 'hop/nap', [0, 0, 0], 0], ['turn', 'hop/nap', [0, 0, 0], 0]],
      cham: [{ goc: 't4.c1', at: 'butlong', d: [0, 0.42, 0], tu: 1 }, { goc: 't4.c2', at: 'ngo', d: [0, 0.42, 0], tu: 4 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'ngo', 'bendPull', [B - 0.1, -0.5], true], ...[0, 1, 2].flatMap((i) => [['delay', 500 + i * 500, ['turn', 'hop', [0, 9, 0], 230]], ['delay', 740 + i * 500, ['turn', 'hop', [0, -7, 0], 230]]]), ['delay', 2100, ['pose', 'ngo', 'gasp', [B, 1.2], true]], ['delay', 2100, ['turn', 'hop', [0, 0, 0], 200]]] },
        { goc: 't4.l2', focus: F(B - 0.25, 0.78, -1.7, 2.8, 0, 6), do: [['turn', 'hop', [0, 0, 0], 0], ['pose', 'na', 'holdShow', [B - 0.7, 1.4], true], ['delay', 1300, ['pose', 'na', 'wave', [B - 0.7, 1.4], true]], ['pose', 'ngo', 'idle', [B - 0.3, 1.0]]] },
        { goc: 't4.l3', focus: F(B + 0.75, 0.82, -1.6, 2.7, -3, 6), do: [['pose', 'com', 'pointAt', [B + 0.5, 0.2], true], ['delay', 1600, ['pose', 'com', 'holdShow', [B + 0.9, 1.4], true]], ['pose', 'ngo', 'idle', [B + 0.2, 0.8]]],
          interactive: { type: 'swipe', hint: '👆 Vuốt qua lại để xoay nắp', doneText: '🤔 Nắp vẫn chặt, thử cách khác nhé!', strokes: 8, at: { at: 'hop', d: [0, 0.2, 0.05] }, size: 180, focus: F(B + 0.05, 0.72, -1.6, 2.3, 0, 11),
            each: [['turn', 'hop/nap', [0, 16, 0], 130, [0, -10, 0]], ['delay', 140, ['turn', 'hop/nap', [0, -10, 0], 130, [0, 16, 0]]]], steps: [{ at: 0.55, hint: '👆 Kéo nhẹ nắp lên nào', do: [['move', 'hop/nap', [0, 0.016, 0], 260], ['delay', 280, ['move', 'hop/nap', [0, 0, 0], 220]]] }],
            onDone: [['turn', 'hop/nap', [0, 0, 0], 200], ['move', 'hop/nap', [0, 0.016, 0], 220], ['delay', 240, ['move', 'hop/nap', [0, 0, 0], 200]], ['pose', 'ngo', 'gasp', [B, 1.2]], ['pose', 'com', 'idle', [B + 0.7, 1.2]]] } },
        { goc: 't4.l4', focus: F(B - 0.55, 0.86, -1.7, 2.7, 3, 5), do: [['turn', 'hop/nap', [0, 0, 0], 0], ['move', 'hop/nap', [0, 0, 0], 0], ['pose', 'na', 'pointAt', [B + 0.2, 0.4], true], ['delay', 1300, ['pose', 'na', 'cheer', [B - 0.6, 1.4], true]], ['pose', 'baccu', 'wave', [B + 1.4, 0.6]]],
          interactive: { type: 'tap', hint: '👆 Chạm Bác Cú để nhờ giúp', doneText: '🦉 Bác Cú tới giúp đây!', focus: F(B + 1.05, 0.86, -1.6, 3.6, 0, 6), targets: [{ at: { at: 'baccu', d: [0, 0.05, 0.15] }, size: 120, do: [['delay', 50, ['walk', 'baccu', [B + 0.5, -2.22], [B + 0.3, 0.4], 1.6, 'reachTouch']], ['pose', 'ngo', 'cheer', [B + 0.2, 0.8]]] }], settleMs: 2100 } },
        { goc: 't4.l5', focus: F(B + 0.12, 0.72, -1.75, 2.5, 0, 8), do: [['walk', 'baccu', [B + 0.5, -2.22], [B + 0.3, 0.4], 1.6, 'reachTouch'], ['pose', 'ngo', 'reachTouch', [B + 0.05, -0.6], true], ['turn', 'hop/nap', [0, 70, 0], 500, [0, 0, 0]], ['delay', 520, ['move', 'hop/nap', [0.0, 0.22, 0], 420]], ['delay', 960, ['move', 'hop/nap', [0.37, -0.122, 0.06], 520, [0.0, 0.22, 0]]], ['delay', 700, ['fx', { at: 'hop', d: [0, 0.22, 0] }]], ['delay', 900, ['emit', 'sparkle', { at: 'hop', d: [0, 0.2, 0.05] }, { n: 10, area: [0.12, 0.05, 0.05] }]], ['delay', 1500, ['pose', 'ngo', 'cheer', [B - 0.1, 1.2], true]], ['delay', 1500, ['pose', 'baccu', 'clap', [B + 0.3, 1.0]]]] },
        { goc: 't4.l6', focus: F(B + 0.35, 0.96, -1.7, 3.3, 0, 5), do: [['turn', 'hop/nap', [0, 70, 0], 0], ['move', 'hop/nap', [0.37, -0.122, 0.06], 0], ['fly', 'butlong', [B + 1.15, 1.18, -1.72], [B + 0.9, 1.4], 1.4], ['delay', 700, ['pose', 'butlong', 'wave', [B + 0.9, 1.4], true]], ['show', 'banh1'], ['show', 'banh2'], ['put', 'banh1', { at: 'hop', d: [0, 0.17, 0] }, [0, 0, 0], 0, 0], ['put', 'banh2', { at: 'hop', d: [0, 0.17, 0] }, [0, 0, 0], 0, 0], ['put', 'banh1', { at: 'ngo', d: [0, -0.1, 0.24] }, [0, 0, 0], 800, 0.15], ['put', 'banh2', { at: 'com', d: [0, -0.1, 0.24] }, [0, 0, 0], 900, 0.25], ['delay', 820, ['hold', 'ngo', 'banh1']], ['delay', 920, ['hold', 'com', 'banh2']], ['pose', 'ngo', 'holdShow', [B - 0.1, 1.2]], ['pose', 'com', 'holdShow', [B + 0.9, 1.4]]] },
      ] },
    { ...trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { na: { x: -1.74, z: -1.32, yaw: 35 }, ngo: { x: -2.38, z: -1.0, yaw: 40 } }, sao: { x: -2.1, y: 1.28, z: -1.5 }, setup: [['hide', 'banh1'], ['hide', 'banh2']] }), leave: [['hide', 'banh1'], ['hide', 'banh2']] },
  ],
};
