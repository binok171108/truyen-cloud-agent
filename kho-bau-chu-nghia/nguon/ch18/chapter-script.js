// Chương 18 · Kiến Tha Lâu Cũng Đầy Tổ.  a: Đảo Nghỉ Ngơi, bàn đá và chum gạo (x -12) · b: nhà học bên biển, ban đêm (x 0) · c: bãi cát hoàng hôn (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, F = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const N5 = [1, 2, 3, 4, 5], G0 = 1.12, CHUM = (x, y, z) => ({ at: 'chumgao', d: [x, y, z] }), DAY = CHUM(0, 0.185, 0.29), MIENG = CHUM(0, 0.70, 0.03);
const LA = [A + 0.80, 0.014, -0.60], TO = [A + 0.22, 0.014, -0.70], CHOKHO = { at: 'to', d: [0.17, 0.0, 0.13] }, LUNG = ['attach', 'tha', 'kien1/dau', [0, 0.062, 0.026], [0, 0, 0]];
const dia = (n) => ({ at: 'mat', d: [(n - 3) * 0.245, 0.062, 0.25] }), RAIG = [0, 0, 0];
const buoc = (n, ms, t0) => Array.from({ length: n }, (_, i) => [['delay', t0 + i * ms * 2, ['turn', 'kien1/chanL', [16, 0, 0], ms, [-16, 0, 0]]], ['delay', t0 + i * ms * 2, ['turn', 'kien1/chanR', [-16, 0, 0], ms, [16, 0, 0]]], ['delay', t0 + i * ms * 2 + ms, ['turn', 'kien1/chanL', [i === n - 1 ? 0 : -16, 0, 0], ms, [16, 0, 0]]], ['delay', t0 + i * ms * 2 + ms, ['turn', 'kien1/chanR', [i === n - 1 ? 0 : 16, 0, 0], ms, [-16, 0, 0]]]]).flat();
// kiến đi từ p tới q: xoay người rồi bước
const di = (p, q, t0 = 0, ms = 1500) => { const y = Math.atan2(q[0] - p[0], q[2] - p[2]) * 180 / Math.PI; return [['delay', t0, ['put', 'kien1', p, [0, y, 0], 160, 0]], ['delay', t0 + 170, ['put', 'kien1', q, [0, y, 0], ms, 0]], ...buoc(Math.round(ms / 240), 120, t0 + 170)]; };
const quay = (t, y = -10, p = TO) => ['delay', t, ['put', 'kien1', p, [0, y, 0], 220, 0]];
const nhun = (n = 3, t0 = 0) => Array.from({ length: n }, (_, i) => [['delay', t0 + i * 380, ['move', 'kien1/root', [0, 0.05, 0], 180, [0, 0, 0]]], ['delay', t0 + i * 380 + 190, ['move', 'kien1/root', [0, 0, 0], 180, [0, 0.05, 0]]]]).flat();
// thẻ từ: chỗ nằm bừa trên bàn, và một lượt tung lên rồi rơi xuống
const THE = [[0.30, -0.13, 18], [0.47, -0.02, -24], [0.62, -0.15, 40], [-0.62, 0.02, -14], [0.24, -0.24, -50]], NAM = (i, s = 0) => [{ at: 'mat', d: [THE[(i + s) % 5][0], 0.010 + 0.004 * i, THE[(i + s) % 5][1]] }, [-90, THE[(i + s) % 5][2], 0]];
const tung = (t0 = 0, s = 0, cao = 0.62) => N5.flatMap((n, i) => [['delay', t0 + i * 170, ['put', `tu${n}`, { at: 'mat', d: [THE[i][0] * 0.8 - 0.05, cao + 0.10 * (i % 2), -0.22 + 0.03 * i] }, [0, (i - 2) * 16, (i - 2) * 14], 520, 0.1]], ['delay', t0 + i * 170 + 1050, ['put', `tu${n}`, ...NAM(i, s), 620, 0.06]]]);
const mucGao = (k, ms = 700, tu = null) => [['show', 'chumgao/gao'], ['size', 'chumgao/gao', [1, k, 1], ms, ...(tu === null ? [] : [[1, tu, 1]])]];
const tatGao = [['hide', 'chumgao/gao'], ['hide', 'chumgao/ngon'], ['hide', 'chumgao/sang']], hatDay = [['show', 'hat'], ['put', 'hat', DAY, [0, 0, -16], 0, 0], ['size', 'hat', 0.62, 0]];
const doozie = { x: A + 0.27, z: -2.04, yaw: 0 }, com = { x: A + 2.14, z: -1.42, yaw: -42 };
export const CHAPTER_SCRIPT = {
  n: 18, id: 'chunghia-ch18', v: 1, icon: '🐜',
  cast: ['doozie'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    chumgao: { zone: 'a', at: 'chumdat', rot: [0, -4, 0], off: ['gao', 'ngon', 'sang'] },
    hat: { at: DAY, rot: [0, 0, -16], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    kien1: { model: 'kien', zone: 'a', at: LA, rot: [0, -80, 0], scale: G0 }, tha: { model: 'gaot', zone: 'a', at: 'lagao', scale: 1.05 },
    dongao: { zone: 'a', at: 'lagao' }, kho: { zone: 'a', at: CHOKHO, rot: [0, 20, 0], hidden: true },
    lich: { zone: 'a', at: { at: 'mat', d: [0, 0, 0.22] }, hidden: true },
    ...Object.fromEntries(N5.map((n) => [`g${n}`, { model: 'gaot', zone: 'a', at: dia(n), hidden: true }])),
    chongthe: { zone: 'a', at: { at: 'mat', d: [-0.40, 0, -0.12] } }, votu: { zone: 'a', at: { at: 'mat', d: [0.0, 0, -0.10] }, rot: [0, 4, 0] },
    ...Object.fromEntries(N5.map((n, i) => [`tu${n}`, { model: `tu${'abcde'[i]}`, zone: 'a', at: NAM(i)[0], rot: NAM(i)[1] }])),
    bang: { zone: 'b', at: 'bangdat', off: ['sao1', 'r1', 'r2', 'r3', 'r4', 'r5'] },
    thekt: { zone: 'b', at: { at: 'banhoc', d: [0.02, 0.014, 0.13] }, rot: [-84, 0, 0], hold: { socket: 'FRONT', offset: [0, 0.0, 0.2] } },
  },
  dress: [],
  moods: { night: { tint: [0.88, 0.84, 0.97], sun: '#ffe8cc', k: 1.0, ambient: [0.24, 0.21, 0.28] }, dusk: { sky: ['#4a72cc', '#6488d8', '#8aa2e2', '#c4b4de', '#ffc4a8'] } },
  scenes: [
    { zone: 'a', light: 'morning', title: 'Đảo Nghỉ Ngơi',
      camera: { target: [A + 0.15, 1.10, -1.2], yaw: 0, pitch: 5, dist: 5.6, fov: 41 }, close: F(A + 0.3, 0.8, -1.4, 2.8),
      startActors: { doozie, com, sao: { x: A - 0.86, y: 1.06, z: -1.42, yaw: 22 }, butlong: { x: A + 1.42, y: 0.98, z: -1.95, yaw: -10 } },
      setup: [...tatGao, LUNG, ['put', 'kien1', LA, [0, -80, 0], 0, 0]],
      cham: [{ goc: 't1.c1', at: 'kien1', d: [0.02, 0.26, 0], tu: 1 }, { goc: 't1.c2', at: 'chumgao', d: [0, 0.76, 0.05], tu: 0 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['size', 'hat', 1.2, 0], ['put', 'hat', [A + 0.2, 3.6, -2.4], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', CHUM(0, 0.78, 0), [0, 0, -14], 2200, 0.5]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2200, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2620, ['fx', CHUM(0, 0.72, 0.05)]], ['delay', 2620, ['size', 'hat', 0.5, 340]], ['delay', 2650, ['put', 'hat', CHUM(0, 0.42, 0), [0, 0, -14], 320, 0]], ['delay', 3000, ['put', 'hat', DAY, [0, 0, -16], 0, 0]], ['delay', 3010, ['size', 'hat', 0.62, 300, 0.2]], ['pose', 'com', 'gasp', [A + 1.5, 0.2]], ['pose', 'doozie', 'idle', [A + 0.8, 1.6]]] },
        { goc: 't1.l2', focus: F(A + 0.36, 0.32, -1.0, 2.12, 0, 12), do: [...hatDay, LUNG, ...di(LA, TO, 100, 2700), ['delay', 3050, ['put', 'tha', CHOKHO, [0, 20, 0], 420, 0.06]], quay(3500, 10), ['delay', 3300, ['emit', 'sparkle', CHOKHO, { n: 6, area: [0.05, 0.03, 0.03] }]]] },
        { goc: 't1.l3', focus: F(A + 0.34, 0.94, -1.6, 2.5, 0, 6), do: [['put', 'tha', CHOKHO, [0, 20, 0], 0, 0], ['put', 'kien1', TO, [0, 10, 0], 0, 0], ['pose', 'doozie', 'gasp', [A + 0.7, 1.4], true], ...tung(500, 1), ['delay', 2400, ['pose', 'doozie', 'holdShow', [A + 0.6, 1.4], true]]] },
        { goc: 't1.l4', focus: F(A - 0.42, 1.02, -1.5, 2.5, 4, 6), do: [['pose', 'sao', 'gasp', [A - 0.3, 1.6], true], ['delay', 1300, ['pose', 'sao', 'pointAt', [A + 0.0, 0.2], true]], ['pose', 'doozie', 'idle', [A - 0.5, 0.4]]] },
        { goc: 't1.l5', focus: F(A + 0.32, 0.92, -1.6, 2.3, 0, 7), do: [['pose', 'doozie', 'bendPull', [A + 0.4, 1.2], true], ...tung(300, 3, 0.70), ['delay', 1500, ['pose', 'doozie', 'gasp', [A + 0.1, 1.4], true]]] },
        { goc: 't1.l6', focus: F(A + 1.25, 0.50, -1.1, 2.8, 3, 8), do: [['pose', 'com', 'pointAt', [A + 1.2, 0.6], true], ['delay', 1500, ['pose', 'com', 'cheer', [A + 1.6, 1.4], true]], ...di(TO, LA, 200, 1700), ['delay', 2300, ['put', 'tha', 'lagao', [0, 0, 0], 0, 0]], quay(2150, 30, LA), ['show', 'kho'], ['pose', 'doozie', 'idle', [A + 0.9, 0.8]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Chum gạo còn trống',
      camera: { target: [A + 0.55, 0.92, -1.2], yaw: 0, pitch: 6, dist: 4.4, fov: 41 }, close: F(A + 0.9, 0.8, -1.4, 2.8), travelMs: 1800,
      startActors: { doozie, com, sao: { x: A - 0.80, y: 0.52, z: -1.26, yaw: 24 }, butlong: { x: A + 2.50, y: 0.80, z: -1.85, yaw: -20 } },
      setup: [...tatGao, ...hatDay, ['show', 'kho'], LUNG, ['put', 'kien1', LA, [0, 30, 0], 0, 0]],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 2 }, { goc: 't2.c2', at: 'kien1', d: [0.02, 0.26, 0], tu: 0 }],
      beats: [
        { goc: 't2.l1', focus: F(A + 0.42, 0.32, -1.0, 2.15, 0, 12), do: [LUNG, ...di(LA, TO, 0, 1500), ['delay', 1700, ['put', 'tha', CHOKHO, [0, 20, 0], 300, 0.05]], quay(1950, 15), ['delay', 2100, ['turn', 'kien1/dau', [14, 0, 0], 400, [0, 0, 0]]], ['delay', 2200, ['emit', 'bubbles', { at: 'kien1', d: [0.03, 0.18, 0.03] }, { n: 4 }]], ['delay', 2900, ['turn', 'kien1/dau', [0, 0, 0], 300, [14, 0, 0]]], ...di(TO, LA, 3200, 1100), ['delay', 4500, LUNG], ...di(LA, TO, 4600, 1500)] },
        { goc: 't2.l2', focus: F(A + 0.72, 0.84, -1.5, 2.7, -3, 7), do: [['put', 'kien1', TO, [0, 15, 0], 0, 0], LUNG, ['pose', 'doozie', 'pointAt', [A + 0.8, 0.8], true], ['delay', 1900, ['pose', 'doozie', 'gasp', [A + 0.9, 1.0], true]], ['pose', 'com', 'idle', [A + 1.2, 0.2]]] },
        { goc: 't2.l3', focus: F(A + 1.42, 0.56, -1.3, 2.4, 0, 8), do: [['fly', 'butlong', [A + 1.42, 0.80, -1.92], [A + 1.3, 1.0], 1.9], ['delay', 900, ['pose', 'butlong', 'pointAt', [A + 1.4, 0.2], true]], ...hatDay, ['glow', 'hat', 0.8, 600, 0], ['emit', 'sparkle', CHUM(0, 0.2, 0.32), { ms: 2600, rate: 9, area: [0.07, 0.06, 0.02] }], ['delay', 2600, ['glow', 'hat', 0.2, 700, 0.8]], ['walk', 'com', [A + 2.06, -1.18], [A + 1.6, -0.2], 1.2]] },
        { goc: 't2.l4', focus: F(A + 1.74, 0.50, -1.1, 2.15, 2, 8), do: [['put', 'hat', DAY, [0, 0, -16], 0, 0], ['pose', 'com', 'pointAt', [A + 1.6, 0.0], true], ['delay', 1500, ['pose', 'com', 'holdShow', [A + 2.0, 1.4], true]]] },
        { goc: 't2.l5', focus: F(A - 0.22, 0.46, -1.2, 2.45, 2, 10), do: [['pose', 'sao', 'cheer', [A - 0.5, 1.4], true], ['delay', 1400, ['pose', 'sao', 'pointAt', [A + 0.1, 0.2], true]], quay(0, 25), ...nhun(3, 700), ['fly', 'butlong', [A + 2.50, 0.68, -1.85], [A + 2.2, 1.2], 1.6]] },
        { goc: 't2.l6', focus: F(A + 0.32, 0.17, -0.85, 1.35, 0, 11), do: [LUNG, ['put', 'kien1', [A + 0.40, 0.014, -0.62], [0, 0, 0], 300, 0], ['glow', 'tha', 0.7, 900, 0], ['emit', 'sparkle', { at: 'kien1', d: [0, 0.2, 0.05] }, { ms: 2600, rate: 8, area: [0.08, 0.04, 0.03] }], ...nhun(2, 900), ['delay', 1500, ['light', 'golden', 900]], ['delay', 3000, ['light', 'day', 900]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Mỗi ngày một hạt gạo',
      camera: { target: [A + 0.72, 0.68, -1.2], yaw: 0, pitch: 8, dist: 3.4, fov: 41 }, close: F(A + 0.9, 0.7, -1.3, 2.8), travelMs: 1600,
      startActors: { doozie, com: { x: A + 2.06, z: -1.18, yaw: -60 }, sao: { x: A - 0.80, y: 0.76, z: -1.26, yaw: 24 }, butlong: { x: A + 2.50, y: 0.66, z: -1.85, yaw: -20 } },
      setup: [...hatDay, ['glow', 'tha', 0, 0], ['show', 'kho'], LUNG, ['put', 'kien1', [A + 0.40, 0.014, -0.84], [0, 0, 0], 0, 0], ['show', 'lich'], ['size', 'lich', 1, 0]],
      cham: [{ goc: 't3.c1', at: 'lich', d: [-0.62, 0.30, -0.03], tu: 0, den: 1 }, { goc: 't3.c2', at: 'sao', d: [0, 0.3, 0], tu: 3, pose: 'cheer' }],
      beats: [
        { goc: 't3.l1', do: [['show', 'lich'], ['size', 'lich', 1, 500, 0.05], ...N5.flatMap((n) => [['delay', 420 + n * 330, ['show', `g${n}`]], ['delay', 425 + n * 330, ['put', `g${n}`, dia(n), RAIG, 0, 0]], ['delay', 430 + n * 330, ['size', `g${n}`, 1, 300, 0.05]], ['delay', 480 + n * 330, ['emit', 'sparkle', dia(n), { n: 5, area: [0.04, 0.02, 0.02] }]]]), ['pose', 'doozie', 'pointAt', [A + 0.3, 0.2]], ['delay', 2600, ['pose', 'com', 'pointAt', [A + 1.5, 0.0]]]] },
        { goc: 't3.l2', do: [...N5.flatMap((n) => [['show', `g${n}`], ['size', `g${n}`, 1, 0], ['put', `g${n}`, dia(n), RAIG, 0, 0]]), ['pose', 'com', 'reachTouch', [A + 1.5, -0.8]], ['pose', 'doozie', 'idle', [A + 0.8, 0.8]]],
          interactive: { type: 'drag', goc: 't3.v1', focus: F(A + 0.74, 0.52, -1.15, 2.75, 0, 10), settleMs: 800,
            items: N5.map((n) => ({ prop: `g${n}`, g: n - 1, to: MIENG, rot: [0, 0, -35], size: 66, goalSize: 84, snap: 48, do: [['put', `g${n}`, CHUM(0, 0.46, 0), [0, 0, -80], 260, 0], ['delay', 180, ['size', `g${n}`, 0.02, 160, 1]], ['delay', 350, ['hide', `g${n}`]], ['delay', 200, ['show', 'chumgao/gao']], ['delay', 210, ['size', 'chumgao/gao', [1, n / 5, 1], 600, [1, Math.max(0.03, (n - 1) / 5), 1]]], ...(n === 1 ? [['delay', 500, ['hide', 'hat']]] : []), ['emit', 'sparkle', MIENG, { n: 8, area: [0.12, 0.05, 0.05] }], ...nhun(1)] })),
            onDone: [...mucGao(1, 200), ['hide', 'hat'], ['fx', MIENG], ['pose', 'com', 'cheer', [A + 1.7, 1.2]], ['pose', 'doozie', 'clap', [A + 0.9, 0.8]]] } },
        { goc: 't3.l3', focus: F(A + 1.02, 0.48, -1.15, 2.4, 0, 9), do: [...N5.map((n) => ['hide', `g${n}`]), ['hide', 'hat'], ...mucGao(1, 0), ['show', 'chumgao/ngon'], ['size', 'chumgao/ngon', [1, 0.35, 1], 700, [0.9, 0.05, 0.9]], ['delay', 1500, ['size', 'chumgao/ngon', [1, 0.65, 1], 700, [1, 0.35, 1]]], ['delay', 3000, ['size', 'chumgao/ngon', [1, 1, 1], 700, [1, 0.65, 1]]], ...[0, 1500, 3000].flatMap((t) => [['delay', t, ['emit', 'sparkle', MIENG, { n: 9, area: [0.14, 0.04, 0.05] }]], ['delay', t + 750, ['light', 'golden', 420]], ['delay', t + 1300, ['light', 'day', 420]]]), ...di([A + 0.40, 0.014, -0.84], [A + 0.84, 0.014, -0.84], 100, 3000), ['pose', 'com', 'idle', [A + 1.5, 0.0]], ['pose', 'doozie', 'idle', [A + 0.9, 0.8]]] },
        { goc: 't3.l4', focus: F(A + 1.42, 0.42, -1.1, 2.15, 0, 9), do: [['light', 'day', 200], ['show', 'chumgao/sang'], ['size', 'chumgao/sang', 1, 700, 0.1], ['glow', 'chumgao/sang', 1, 700, 0], ['emit', 'light', CHUM(0, 0.2, 0.33), { ms: 2400, rate: 8, area: [0.09, 0.07, 0.03] }], ['delay', 700, ['show', 'hat']], ['delay', 705, ['put', 'hat', CHUM(0, 0.185, 0.30), [0, 0, -16], 0, 0]], ['delay', 710, ['size', 'hat', 0.8, 600, 0.05]], ['delay', 700, ['glow', 'hat', 0.8, 700, 0]], ['delay', 1500, ['put', 'hat', CHUM(0, 0.44, 0.42), [0, 0, 0], 1300, 0.04]], ['delay', 1500, ['size', 'hat', 1.15, 1200]], ['delay', 2800, ['fx', CHUM(0, 0.44, 0.44)]], ['pose', 'com', 'gasp', [A + 1.6, 0.0]]] },
        { goc: 't3.l5', focus: F(A + 0.80, 0.84, -1.5, 2.75, -3, 7), do: [['size', 'chumgao/sang', 0.02, 500, 1], ['delay', 520, ['hide', 'chumgao/sang']], ['size', 'hat', 1, 500], ['put', 'hat', { at: 'com', d: [-0.02, -0.12, 0.26] }, [0, 0, 0], 1000, 0.15], ['delay', 1050, ['hold', 'com', 'hat']], ['delay', 1060, ['pose', 'com', 'holdShow', [A + 1.6, 1.2]]], ['pose', 'doozie', 'gasp', [A + 0.9, 0.4], true], ['delay', 1300, ['pose', 'doozie', 'cheer', [A + 0.7, 1.0], true]]] },
        { goc: 't3.l6', focus: F(A - 0.10, 0.46, -1.0, 2.3, 2, 10), do: [['hold', 'com', 'hat'], ['fly', 'sao', [A - 0.78, 0.78, -0.95], [A - 0.1, 1.0], 1.8], ['delay', 900, ['pose', 'sao', 'cheer', [A - 0.2, 1.2], true]], ['put', 'kien1', [A + 0.26, 0.014, -0.62], [0, 0, 0], 700, 0], ...buoc(3, 120, 0), ...nhun(5, 900), ['delay', 900, ['emit', 'hearts', { at: 'kien1', d: [0, 0.24, 0] }, { ms: 1800, rate: 3, area: [0.08, 0.03, 0.03] }]]] },
      ] },
    { zone: 'b', light: 'night', title: 'Mỗi ngày học một từ',
      camera: { target: [B + 0.15, 1.14, -1.5], yaw: 0, pitch: 4, dist: 5.2, fov: 41 }, close: F(B + 0.1, 0.95, -1.7, 3.0), travelMs: 5400,
      startActors: { doozie: { x: B - 1.12, z: -2.32, yaw: 6 }, com: { x: B - 0.05, z: -1.72, yaw: 14 }, baccu: { x: B + 2.14, z: -1.62, yaw: -28 }, sao: { x: B - 2.12, y: 1.36, z: -1.35, yaw: 22 }, butlong: { x: B + 0.42, y: 0.98, z: -2.5, yaw: 0 } },
      setup: [['hide', 'hat'], ...N5.map((n) => ['hide', `tu${n}`]), ['put', 'chongthe', { at: 'banhoc', d: [-0.27, 0, 0.12] }, [0, 10, 0], 0, 0], ['put', 'votu', { at: 'banhoc', d: [0.10, 0, 0.12] }, [0, -4, 0], 0, 0], ['hide', 'thekt']],
      cham: [{ goc: 't4.c1', at: 'baccu', d: [0, 0.62, 0], tu: 0 }, { goc: 't4.c2', at: 'doozie', d: [0, 0.42, 0], tu: 1, den: 5 }],
      beats: [
        { goc: 't4.l1', focus: null, do: [['delay', 1500, ['fly', 'sao', [B - 2.05, 1.0, -1.35], [B - 1.4, 1.0], 1.2]], ['pose', 'baccu', 'holdShow', [B + 1.2, 1.4], true], ['delay', 2400, ['pose', 'baccu', 'pointAt', [B + 1.3, 0.2], true]], ['face', 'com', [B + 0.7, 0.4]], ['delay', 2500, ['focus', F(B + 1.35, 1.0, -1.8, 3.0, -4, 5)]]] },
        { goc: 't4.l2', focus: F(B - 0.90, 0.94, -1.9, 2.6, 3, 7), do: [['fly', 'sao', [B - 2.05, 1.0, -1.35], [B - 1.4, 1.0], 2], ['pose', 'doozie', 'pointAt', [B - 0.7, 1.2], true], ['delay', 1700, ['pose', 'doozie', 'holdShow', [B - 0.4, 1.2], true]], ['face', 'com', [B - 0.7, 0.2]]] },
        { goc: 't4.l3', focus: F(B + 1.45, 0.98, -1.9, 2.6, -4, 5), do: [['pose', 'baccu', 'clap', [B + 1.6, 1.2], true], ['delay', 1500, ['pose', 'baccu', 'pointAt', [B + 1.4, 0.0], true]], ['delay', 900, ['show', 'bang/sao1']], ['delay', 910, ['size', 'bang/sao1', 1, 350, 0.05]], ...N5.flatMap((j) => [['delay', 1300 + j * 420, ['show', `bang/r${j}`]], ['delay', 1310 + j * 420, ['size', `bang/r${j}`, [1, 1, 1], 380, [1, 0.05, 1]]]]), ['delay', 1600, ['emit', 'sparkle', { at: 'bang', d: [0, 0.65, 0.06] }, { ms: 2300, rate: 12, area: [0.45, 0.25, 0.02] }]], ['face', 'com', [B + 1.0, -0.6]]] },
        { goc: 't4.l4', focus: F(B - 0.24, 0.72, -1.7, 2.4, 0, 6), do: [...N5.flatMap((j) => [['size', `bang/r${j}`, [1, 0.05, 1], 420, [1, 1, 1]], ['delay', 430, ['hide', `bang/r${j}`]]]), ['size', 'bang/sao1', 0.05, 420, 1], ['delay', 430, ['hide', 'bang/sao1']], ['show', 'thekt'], ['size', 'thekt', 1, 500, 0.1], ['hold', 'com', 'thekt'], ['pose', 'com', 'holdShow', [B + 0.15, 1.4], true], ['delay', 600, ['emit', 'sparkle', 'thekt', { ms: 1500, rate: 8, area: [0.15, 0.06, 0.03] }]], ['face', 'doozie', [B - 0.3, 0.2]]] },
        { goc: 't4.l5', focus: F(B - 1.45, 0.90, -1.7, 2.8, 4, 6), do: [['show', 'thekt'], ['hold', 'com', 'thekt'], ['pose', 'sao', 'cheer', [B - 1.6, 1.4], true], ['delay', 1300, ['pose', 'sao', 'pointAt', [B - 1.2, 0.4], true]], ['pose', 'doozie', 'cheer', [B - 1.4, 1.0]]] },
        { goc: 't4.l6', focus: F(B - 0.72, 0.84, -1.8, 2.7, 3, 6), do: [['show', 'thekt'], ['size', 'thekt', 1, 0], ['hold', 'com', 'thekt'], ['pose', 'com', 'holdShow', [B + 0.3, 1.4]], ['pose', 'doozie', 'cheer', [B - 0.7, 1.2], true]],
          interactive: { type: 'drag', hint: '📌 Kéo thẻ từ lên bảng nhé!', doneText: '⭐ Ngày một, một từ!', focus: F(B + 0.62, 0.84, -1.8, 2.85, 0, 6), items: [{ prop: 'thekt', to: { at: 'bang', d: [0, 1.065, 0.05] }, rot: [0, 0, 0], size: 92, goalSize: 88, snap: 56, pick: [['drop', 'com']], do: [['fx', { at: 'bang', d: [0, 1.065, 0.08] }]] }],
            onDone: [['put', 'thekt', { at: 'bang', d: [0, 1.065, 0.05] }, [0, 0, 0], 0, 0], ['show', 'bang/sao1'], ['size', 'bang/sao1', 1, 450, 0.05], ['emit', 'sparkle', { at: 'bang', d: [-0.37, 0.86, 0.06] }, { n: 10, area: [0.06, 0.06, 0.02] }], ['pose', 'com', 'clap', [B + 0.4, 1.2]], ['pose', 'baccu', 'cheer', [B + 1.4, 1.2]]] } },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { doozie: { x: -1.74, z: -1.24, yaw: 35 } } }),
  ],
};
