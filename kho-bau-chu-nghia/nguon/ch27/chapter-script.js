// Chương 27 · Vẽ Đường Cho Hươu Chạy.  a: quầy bánh mái kem xoắn bên biển (x -12) · b: bàn tiệc nhỏ dưới mái vải (x 0) · c: cầu gỗ cong nối đảo, đèn dây (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, q = (x, y, z) => ({ at: 'quay', d: [x, y, z] }), t = (x, y, z) => ({ at: 'bantiec', d: [x, y, z] });
const HOP = q(-0.42, 0, -0.03), TRONG = q(-0.42, 0.093, -0.03), NGOAI = q(0.15, 0, 0.0), DAY = q(0.52, 0, 0.21), HAT = q(-0.36, 0.04, 0.235), CANH = q(-0.02, 0.09, 0.2);
const THOP = t(-0.66, 0, -0.13), TTRONG = t(-0.66, 0.093, -0.13), TNGOAI = [0.02, 0, -0.14];
const f = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const the = (k) => ({ at: 'ke', d: [(k - 2) * 0.58, 0, 0.02] });
const baBang = [1, 2, 3].flatMap((k) => [['show', `cach${k}`], ['size', `cach${k}`, 1, 0], ['turn', `cach${k}`, [-7, 0, 0], 0]]), catBang = [1, 2, 3].map((k) => ['hide', `cach${k}`]);
const nhun = (k, t0 = 0) => [['delay', t0, ['size', `cach${k}`, 1.1, 220, 1]], ['delay', t0 + 520, ['size', `cach${k}`, 1, 260, 1.1]]];
const lac = (k) => [['turn', `cach${k}`, [-7, 0, 7], 110], ['delay', 120, ['turn', `cach${k}`, [-7, 0, -7], 170, [-7, 0, 7]]], ['delay', 300, ['turn', `cach${k}`, [-7, 0, 0], 130, [-7, 0, -7]]]];
const MO = [-104, 0, 0], dong = [['turn', 'hop/nap', [0, 0, 0], 0], ['show', 'hop/no'], ['size', 'hop/no', 1, 0], ['hide', 'ruybang']], mo = [['hide', 'hop/no'], ['turn', 'hop/nap', MO, 0], ['show', 'ruybang'], ['put', 'ruybang', DAY, [0, 8, 0], 0, 0]];
const moDan = (t0, day) => [['delay', t0, ['size', 'hop/no', 0.05, 420, 1]], ['delay', t0 + 430, ['hide', 'hop/no']], ...(day ? [['delay', t0 + 300, ['put', 'ruybang', day, [0, 8, 0], 0, 0]], ['delay', t0 + 300, ['show', 'ruybang']], ['delay', t0 + 300, ['size', 'ruybang', 1, 420, 0.05]]] : []), ['delay', t0 + 700, ['turn', 'hop/nap', MO, 800, [0, 0, 0]]]];
const L3 = [1, 2, 3], goc3 = (k) => { const a = (150 + 60 * k) * Math.PI / 180; return t(TNGOAI[0] + 0.085 * Math.cos(a), 0.015, TNGOAI[2] - 0.085 * Math.sin(a)); };
const catLat = [['hide', 'khay/truoc'], ...L3.flatMap((k) => [['put', `mieng${k}`, goc3(k), [0, 0, 0], 0, 0], ['show', `mieng${k}`]])];
const tiec = [['hide', 'hop/no'], ['turn', 'hop/nap', MO, 0], ['put', 'khay', t(...TNGOAI), [0, 0, 0], 0, 0]];
export const CHAPTER_SCRIPT = {
  n: 27, id: 'chunghia-ch27', v: 1, icon: '🎀',
  cast: ['puggie', 'nep'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    hop: { zone: 'a', at: HOP, glass: ['kinh'] },
    khay: { zone: 'a', at: TRONG },
    ruybang: { zone: 'a', at: DAY, rot: [0, 8, 0], hidden: true },
    hat: { at: HAT, rot: [0, 0, -24], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    ...Object.fromEntries(L3.map((k) => [`cach${k}`, { zone: 'a', at: the(k), rot: [-7, 0, 0], hidden: true }])),
    ...Object.fromEntries(L3.map((k) => [`mieng${k}`, { zone: 'b', at: goc3(k), hidden: true }])),
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'day', title: 'Quầy bánh Ngon Miệng',
      camera: { target: [A + 0.05, 1.50, -1.3], yaw: 0, pitch: 3, dist: 6.1, fov: 41 }, close: { target: [A, 0.86, -1.0], yaw: 0, pitch: 6, dist: 3.4, fov: 41 },
      startActors: { puggie: { x: A - 1.74, z: -0.62, yaw: 35 }, nep: { x: A + 0.42, z: -1.7, yaw: -8 }, com: { x: A + 1.62, z: -0.62, yaw: -30 }, sao: { x: A - 1.62, y: 1.2, z: -0.98, yaw: 20 }, butlong: { x: A + 3.45, y: 0.9, z: -1.75, yaw: -20 } },
      cham: [{ goc: 't1.c1', at: 'puggie', d: [0, 0.36, 0], tu: 0 }, { goc: 't1.c2', at: 'nep', d: [0, 0.42, 0], tu: 1 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A + 2.6, 3.6, -0.4], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', HAT, [0, 0, -24], 2300, 0.4]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', HAT]], ['pose', 'com', 'gasp', [A + 0.4, 0.8]], ['pose', 'puggie', 'gasp', [A - 0.6, 0.4]]] },
        { goc: 't1.l2', focus: f(A - 0.02, 0.86, -1.05, 1.95, 0, 8), do: [['delay', 900, ['glow', 'hop/no', 0.35, 600, 0]], ['delay', 1900, ['glow', 'hop/no', 0, 700, 0.35]]] },
        { goc: 't1.l3', focus: f(A - 0.95, 0.84, -0.95, 2.8, 3), do: [['walk', 'puggie', [A - 1.16, -0.56], [A - 0.7, 1.0], 1.0], ['delay', 700, ['pose', 'puggie', 'reachTouch', [A - 0.35, 0.35], true]], ...moDan(700, DAY), ['delay', 2200, ['pose', 'puggie', 'cheer', [A - 0.7, 1.4], true]]] },
        { goc: 't1.l4', focus: f(A + 0.30, 0.86, -1.15, 2.85, 0), do: [...mo, ['fly', 'sao', [A - 1.06, 0.98, -0.95], [A - 0.6, 1.6]], ['pose', 'nep', 'holdShow', [A - 0.1, 0.6], true], ['delay', 1500, ['pose', 'nep', 'gasp', [A + 0.1, 0.8], true]], ['pose', 'puggie', 'idle', [A - 0.4, 0.4]]] },
        { goc: 't1.l5', focus: f(A - 0.45, 0.80, -1.0, 2.4, 0, 8), do: [['fly', 'sao', [A - 1.06, 0.98, -0.95], [A - 0.6, 1.6]], ['delay', 700, ['pose', 'sao', 'pointAt', [A - 0.3, 0.4], true]], ['glow', 'hat', 0.7, 800, 0], ['delay', 900, ['emit', 'sparkle', 'hat', { ms: 1800, rate: 8, area: [0.06, 0.05, 0.03] }]]] },
        { goc: 't1.l6', focus: f(A + 1.15, 0.80, -0.95, 2.7, -4), do: [['pose', 'com', 'cheer', [A + 1.2, 2], true], ['delay', 1300, ['pose', 'com', 'inspectGlasses', [A + 0.9, 1.2], true]]] },
      ] },
    { zone: 'a', light: 'golden', title: 'Puggie nhờ giúp',
      camera: { target: [A - 1.0, 1.22, -1.2], yaw: 0, pitch: 4, dist: 4.9, fov: 41 }, close: { target: [A, 0.86, -1.0], yaw: 0, pitch: 6, dist: 3.4, fov: 41 }, travelMs: 1800,
      startActors: { puggie: { x: A - 1.16, z: -0.56, yaw: 20 }, nep: { x: A + 0.42, z: -1.7, yaw: -8 }, com: { x: A + 1.62, z: -0.62, yaw: -30 }, sao: { x: A - 1.06, y: 1.0, z: -0.98, yaw: 15 }, butlong: { x: A + 3.45, y: 0.9, z: -1.75, yaw: -20 } },
      setup: [['put', 'hat', HAT, [0, 0, -24], 0, 0], ['glow', 'hat', 0.2, 0], ...mo, ...catBang],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 3 }, { goc: 't2.c2', at: 'puggie', d: [0, 0.36, 0], tu: 0 }],
      beats: [
        { goc: 't2.l1', do: [['put', 'khay', NGOAI, [0, 0, 0], 900, 0.42], ['walk', 'puggie', [A - 2.45, -0.62], [A - 3.0, 0.3], 1.5], ['delay', 1500, ['pose', 'puggie', 'pointAt', [A - 2.9, 0.2]]], ['delay', 2700, ['pose', 'puggie', 'inspectGlasses', [A - 2.0, 1.0]]]] },
        { goc: 't2.l2', focus: f(A + 0.05, 0.80, -0.95, 3.0, 0, 6), do: [['put', 'khay', NGOAI, [0, 0, 0], 0, 0], ['walk', 'puggie', [A - 1.16, -0.52], [A - 0.4, 1.0], 2.2], ['delay', 900, ['pose', 'puggie', 'clap', [A - 0.5, 1.1], true]], ['delay', 2100, ['pose', 'puggie', 'pointAt', [A - 0.5, 0.6], true]], ['pose', 'com', 'gasp', [A + 0.6, 0.8]]] },
        { goc: 't2.l3', focus: f(A + 0.25, 0.86, -1.15, 2.85, 0), do: [['pose', 'nep', 'holdShow', [A - 0.1, 0.6], true], ['delay', 1700, ['pose', 'nep', 'wave', [A + 0.1, 0.8], true]], ['pose', 'puggie', 'idle', [A - 0.2, 0.2]]] },
        { goc: 't2.l4', focus: f(A + 1.35, 0.88, -0.95, 2.8, -4), do: [['fly', 'butlong', [A + 2.12, 0.72, -0.68], [A + 1.7, 1.8]], ['delay', 700, ['pose', 'butlong', 'pointAt', [A + 1.9, 1.6], true]], ['delay', 2400, ['pose', 'butlong', 'cheer', [A + 1.9, 1.8], true]], ['fly', 'sao', [A + 0.98, 1.22, -0.8], [A + 1.3, 1.6]], ['pose', 'com', 'idle', [A + 1.6, 1.4]]] },
        { goc: 't2.l5', focus: f(A + 2.05, 0.86, -1.15, 3.2, 0, 5), do: [['fly', 'butlong', [A + 4.85, 0.95, -1.7], [A + 3.4, 1.4]], ['fly', 'sao', [A + 1.76, 1.24, -1.05], [A + 1.9, 2]], ['pose', 'sao', 'gasp', [A + 1.9, 2], true], ['delay', 1700, ['pose', 'sao', 'wave', [A + 1.9, 2], true]], ...L3.flatMap((k) => [['delay', 60 + k * 300, ['show', `cach${k}`]], ['delay', 60 + k * 300, ['size', `cach${k}`, 1, 380, 0.05]], ['delay', 100 + k * 300, ['emit', 'sparkle', { at: 'ke', d: [(k - 2) * 0.58, 0.3, 0.1] }, { n: 8, area: [0.15, 0.2, 0.02] }]]]), ['face', 'com', [A + 2.2, 1.2]]] },
        { goc: 't2.l6', focus: f(A + 1.75, 0.78, -1.0, 2.7, -3), do: [...baBang, ['pose', 'com', 'cheer', [A + 1.6, 1.8], true], ['delay', 1300, ['pose', 'com', 'pointAt', [A + 2.2, 0.8], true]]] },
      ] },
    { zone: 'a', light: 'golden', title: 'Cất bánh, hẹn ăn chung',
      camera: { target: [A + 1.15, 1.08, -1.15], yaw: 0, pitch: 4, dist: 4.5, fov: 41 }, close: { target: [A, 0.86, -0.9], yaw: 0, pitch: 6, dist: 3.4, fov: 41 }, travelMs: 1600,
      startActors: { puggie: { x: A - 1.3, z: -0.52, yaw: 35 }, nep: { x: A + 0.42, z: -1.7, yaw: 0 }, com: { x: A + 1.45, z: -0.62, yaw: 20 }, sao: { x: A + 1.76, y: 1.36, z: -1.3, yaw: 0 }, butlong: { x: A + 4.85, y: 0.95, z: -1.7, yaw: -20 } },
      setup: [['size', 'hat', 1, 0], ['put', 'hat', HAT, [0, 0, -24], 0, 0], ['glow', 'hat', 0.1, 0], ...mo, ['put', 'khay', NGOAI, [0, 0, 0], 0, 0], ...baBang],
      cham: [{ goc: 't3.c1', at: 'hop', d: [0, 0.42, 0.05], tu: 2, den: 2 }, { goc: 't3.c2', at: 'hat', d: [0, 0.16, 0.02], tu: 3, den: 3 }],
      beats: [
        { goc: 't3.l1', do: [...nhun(1, 1100), ...nhun(2, 2100), ...nhun(3, 3700), ['pose', 'com', 'inspectGlasses', [A + 1.9, 0.9]]],
          interactive: { type: 'tap', goc: 't3.v1', focus: f(A + 2.15, 0.80, -1.2, 2.8, 0, 3),
            targets: L3.map((k) => ({ at: { at: `cach${k}`, d: [0, 0.43, 0.03] }, size: 78, thu: nhun(k), ...(k < 3 ? { sai: true, do: lac(k) } : { do: [['glow', 'cach3', 0.35, 400, 0], ['fx', { at: 'cach3', d: [0, 0.42, 0.05] }]] }) })),
            onDone: [['pose', 'com', 'cheer', [A + 1.6, 1.8]], ['delay', 700, ['size', 'cach1', 0.02, 350, 1]], ['delay', 700, ['size', 'cach2', 0.02, 350, 1]], ['delay', 1080, ['hide', 'cach1']], ['delay', 1080, ['hide', 'cach2']]] } },
        { goc: 't3.l2', focus: f(A + 0.1, 0.86, -1.0, 2.7, 0, 8), do: [['hide', 'cach1'], ['hide', 'cach2'], ['glow', 'cach3', 0, 300], ['pose', 'com', 'pointAt', [A + 0.8, 0.4]], ['pose', 'puggie', 'idle', [A - 0.3, 0.6]]],
          interactive: { type: 'drag', hint: '🎂 Kéo khay bánh vào hộp', focus: f(A - 0.12, 0.76, -1.0, 2.6, 0, 9), items: [{ prop: 'khay', to: TRONG, rot: [0, 0, 0], size: 96, goalSize: 96, snap: 50, grab: [0, 0.07, 0] }], settleMs: 500, doneText: '🎀 Bánh nằm gọn trong hộp!',
            onDone: [['delay', 200, ['turn', 'hop/nap', [0, 0, 0], 800, MO]], ['pose', 'com', 'clap', [A + 0.9, 1.2]], ['pose', 'puggie', 'clap', [A - 0.5, 1.0]]] } },
        { goc: 't3.l3', focus: f(A + 0.1, 0.84, -1.05, 1.85, 0, 9), do: [['walk', 'com', [A + 1.70, -0.62], [A + 0.8, 0.8]], ['put', 'khay', TRONG, [0, 0, 0], 0, 0], ['turn', 'hop/nap', [0, 0, 0], 0], ['size', 'ruybang', 0.05, 450, 1], ['delay', 460, ['hide', 'ruybang']], ['delay', 420, ['show', 'hop/no']], ['delay', 420, ['size', 'hop/no', 1, 900, 0.05]], ['delay', 1350, ['fx', q(-0.42, 0.42, 0.05)]], ['delay', 1300, ['emit', 'sparkle', q(-0.42, 0.40, 0.1), { ms: 1600, rate: 9, area: [0.2, 0.08, 0.03] }]]] },
        { goc: 't3.l4', focus: f(A + 0.1, 0.84, -1.0, 1.8, 0, 9), do: [...dong, ['glow', 'hat', 0.8, 900, 0.1], ['put', 'hat', CANH, [0, 0, 0], 1100, 0.05], ['delay', 1100, ['fx', CANH]], ['size', 'hat', 1.3, 900, 1], ['emit', 'light', 'hat', { ms: 2000, rate: 6, area: [0.08, 0.06, 0.04] }]] },
        { goc: 't3.l5', focus: f(A - 0.85, 0.74, -0.9, 2.5, 4), do: [['pose', 'puggie', 'cheer', [A - 0.8, 1.6], true], ['delay', 1700, ['pose', 'puggie', 'clap', [A - 0.7, 1.4], true]]] },
        { goc: 't3.l6', focus: f(A + 0.45, 0.92, -1.2, 2.7, -2), do: [['hide', 'cach3'], ['pose', 'nep', 'cheer', [A + 0.4, 1.2], true], ['delay', 1500, ['pose', 'nep', 'holdShow', [A + 0.2, 1.2], true]], ['pose', 'com', 'cheer', [A + 1.0, 1.6]]] },
      ] },
    { zone: 'b', light: 'golden', title: 'Bàn tiệc nhỏ',
      camera: { target: [B + 0.05, 1.30, -1.4], yaw: 0, pitch: 3, dist: 5.6, fov: 41 }, close: { target: [B, 0.95, -1.2], yaw: 0, pitch: 6, dist: 3.4, fov: 41 }, travelMs: 5400,
      startActors: { baccu: { x: B + 1.42, z: -1.0, yaw: -28 }, com: { x: B - 1.48, z: -0.72, yaw: 30 }, puggie: { x: B + 0.02, z: -2.06, yaw: 0 }, nep: { x: B + 0.76, z: -2.1, yaw: -8 }, sao: { x: B - 1.55, y: 1.45, z: -1.7, yaw: 20 }, butlong: { x: B + 1.62, y: 1.32, z: -1.85, yaw: -15 } },
      setup: [['hide', 'hat'], ['size', 'hat', 1, 0], ...catBang, ...dong, ['put', 'hop', THOP, [0, 0, 0], 0, 0], ['put', 'khay', TTRONG, [0, 0, 0], 0, 0], ['show', 'khay/truoc'], ...L3.map((k) => ['hide', `mieng${k}`])],
      cham: [{ goc: 't4.c1', at: 'baccu', d: [0, 0.52, 0], tu: 0, den: 4 }, { goc: 't4.c2', at: 'puggie', d: [0, 0.36, 0], tu: 1, den: 4 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'baccu', 'holdShow', [B + 0.7, 1.4], true], ['delay', 2300, ['pose', 'baccu', 'pointAt', [B + 0.8, 1.0], true]], ['face', 'com', [B + 0.4, 0.4]]] },
        { goc: 't4.l2', focus: f(B + 0.02, 0.90, -1.4, 3.1, 0, 7), do: [['pose', 'puggie', 'gasp', [B + 0.1, 1.2], true], ['delay', 1800, ['pose', 'puggie', 'bendPull', [B + 0.2, 1.0], true]], ['pose', 'nep', 'idle', [B + 0.2, 0]]] },
        { goc: 't4.l3', focus: f(B + 1.05, 0.96, -1.15, 2.8, -4), do: [['pose', 'baccu', 'clap', [B + 0.8, 1.2], true], ['delay', 1700, ['pose', 'baccu', 'wave', [B + 0.8, 1.2], true]], ['pose', 'puggie', 'idle', [B + 0.8, 0.4]], ['pose', 'nep', 'clap', [B + 0.9, 0.6]]] },
        { goc: 't4.l4', focus: f(B - 0.85, 0.86, -1.15, 2.8, 4), do: [['pose', 'com', 'holdShow', [B - 0.9, 1.4], true], ['delay', 1700, ['pose', 'com', 'cheer', [B - 0.9, 1.6], true]]] },
        { goc: 't4.l5', focus: f(B - 0.05, 0.98, -1.3, 3.3, 0, 7), do: [['fly', 'sao', [B - 0.98, 1.30, -1.92], [B - 0.6, 1.6]], ['pose', 'sao', 'cheer', [B - 0.6, 1.6], true], ...moDan(300), ['delay', 1900, ['put', 'khay', t(...TNGOAI), [0, 0, 0], 900, 0.42]], ['pose', 'puggie', 'gasp', [B - 0.2, 0.8]], ['pose', 'com', 'idle', [B - 0.8, 0.6]]] },
        { goc: 't4.l6', focus: f(B + 0.02, 0.88, -1.3, 3.0, 0, 9), do: [...tiec, ...catLat, ['pose', 'puggie', 'cheer', [B + 0.05, 1.2], true], ['delay', 1300, ['pose', 'puggie', 'holdShow', [B + 0.05, 1.2], true]], ['pose', 'nep', 'clap', [B + 0.4, 0.8]]],
          interactive: { type: 'tap', hint: '🍰 Chạm từng đĩa để chia bánh', focus: f(B + 0.02, 0.82, -1.25, 2.85, 0, 11), targets: L3.map((k) => ({ at: `dia${k}`, size: 84, do: [['put', `mieng${k}`, `dia${k}`, [0, 0, 0], 650, 0.22], ['delay', 640, ['fx', { at: `dia${k}`, d: [0, 0.1, 0.02] }]]] })), doneText: '💛 Ai cũng có bánh rồi!',
            onDone: [['pose', 'puggie', 'cheer', [B, 1.4]], ['pose', 'nep', 'cheer', [B + 0.4, 1.2]], ['pose', 'com', 'cheer', [B - 1.0, 1.4]], ['pose', 'baccu', 'clap', [B + 1.0, 1.4]], ['emit', 'hearts', t(0, 0.35, 0.1), { n: 8, area: [0.6, 0.1, 0.05] }]] } },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { puggie: { x: -1.86, z: -0.95, yaw: 35 }, nep: { x: -2.52, z: -1.25, yaw: 32 } }, sao: { x: -2.0, y: 1.42, z: -1.75 } }),
  ],
};
