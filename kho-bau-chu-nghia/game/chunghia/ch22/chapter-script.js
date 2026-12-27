// Chương 22 · Chậm Mà Chắc.  a: gian đồ chơi gỗ trong siêu thị (x -12) · b: góc dò bài, mái quyển vở, cột bút chì (x 0) · c: khu vườn dưới vòm kính (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, BX = A + 0.10, BZ = -1.42;
const F = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
// sáu khối: cao, chỗ nằm trên thảm (tâm khối), góc xoay lúc nằm
const CAO = [0.135, 0.125, 0.115, 0.105, 0.100, 0.115], THAM = 0.044;
const NAM = [[A - 0.40, 0.165, -0.72], [A + 0.50, THAM + CAO[1] / 2, -0.66], [A + 0.96, THAM + CAO[2] / 2, -0.84], [A + 0.08, THAM + CAO[3] / 2, -0.62], [A - 0.86, THAM + CAO[4] / 2, -0.90], [A + 1.26, THAM + CAO[5] / 2, -1.22]];
const XOAY = [[0, 0, 14], [0, -16, 0], [0, 14, 0], [0, 24, 0], [0, 20, 0], [0, -22, 0]];
const chong = (order, dx = []) => { let y = 0.144; const o = []; order.forEach((k, i) => { o[k] = [BX + (dx[i] || 0), y + CAO[k] / 2, BZ]; y += CAO[k]; }); return o; };
const DUNG = chong([0, 1, 2, 3, 4, 5]), VOI = chong([2, 4, 0, 3, 1, 5], [0.02, -0.03, 0.03, -0.05, 0.04, 0.0]), DINH = [BX, 0.144 + 0.695 + 0.055, BZ];
const HAT0 = [A - 0.135, 0.094, -0.62], HATR = [0, 20, 74];
const rai = (ms = 0) => NAM.map((p, k) => ['put', `khoi${k}`, p, XOAY[k], ms, 0]), xong = DUNG.map((p, k) => ['put', `khoi${k}`, p, [0, 0, 0], 0, 0]);
const lac = (n, t0 = 0, g = 6) => Array.from({ length: n }, (_, k) => [['delay', t0, ['turn', `khoi${k}/khoi`, [0, g, 0], 110]], ['delay', t0 + 115, ['turn', `khoi${k}/khoi`, [0, -g, 0], 170, [0, g, 0]]], ['delay', t0 + 290, ['turn', `khoi${k}/khoi`, [0, 0, 0], 150, [0, -g, 0]]]]).flat();
const tau = [['spin', 'tau/doan', 'y', 13]];
const SAO1 = { x: A - 1.62, y: 0.92, z: -1.60, yaw: 25 }, BUT1 = { x: A + 2.70, y: 0.86, z: -1.16, yaw: -30 };
// xếp tháp: bé nhấc khối nào cũng được, nhưng chỉ khối to nhất còn lại mới đứng yên; khối sai làm tháp lắc nhẹ rồi nảy về chỗ cũ
function xepThap() {
  let ke = 0, cam = -1; const vong = [], o = DUNG.map((p) => [...p]);
  const items = DUNG.map((p, k) => ({ prop: `khoi${k}`, to: o[k], rot: [0, 0, 0], rot0: XOAY[k], size: k > 3 ? 62 : 76, goalSize: 66, snap: 30,
    pick: { *[Symbol.iterator]() { cam = k; const t = DUNG[k === ke ? k : ke]; o[k][0] = t[0]; o[k][1] = t[1]; o[k][2] = t[2]; } },
    do: { *[Symbol.iterator]() {
      cam = -1;
      if (k === ke) { ke++; vong.forEach((e, i) => { if (e) e.style.visibility = i === ke ? 'visible' : 'hidden'; }); yield ['emit', 'sparkle', { at: `khoi${k}`, d: [0, 0, 0.15] }, { n: 7, area: [0.14, 0.03, 0.02] }]; if (k === 0) yield ['put', 'hat', HAT0, HATR, 200, 0]; } else { o[k][0] = DUNG[k][0]; o[k][1] = DUNG[k][1]; o[k][2] = DUNG[k][2]; yield* lac(ke, 0, 5); yield* [['delay', 430, ['turn', `khoi${k}/khoi`, [0, 9, 0], 110]], ['delay', 545, ['turn', `khoi${k}/khoi`, [0, 0, 0], 160, [0, 9, 0]]]]; }
    } } }));
  const map = items.map.bind(items);
  items.map = (fn) => { const R = map(fn); if (!R[0] || !R[0].ent) return R; ke = 0; cam = -1; vong.length = 0; o.forEach((q, k) => q.splice(0, 3, ...DUNG[k])); R.forEach((r, k) => { Object.defineProperty(r, 'sai', { get: () => cam === k && k !== ke }); Object.defineProperty(r, 'goal', { get: () => vong[k], set: (e) => { vong[k] = e; e.style.visibility = k ? 'hidden' : 'visible'; } }); }); return R; };
  if (typeof window !== 'undefined') window.addEventListener('pointerup', () => setTimeout(() => { cam = -1; }, 0), true);
  return items;
}
const dong = (y) => ({ at: 'giavo', d: [0.10, y * 0.9135, -y * 0.4067 + 0.03] });
const doi = (k) => [['hide', `vo/s${k}`], ['show', `vo/d${k}`], ['glow', `vo/d${k}`, 0, 1200, 0.7]], dau = (k, y) => [['show', `vo/dau${k}`], ['glow', `vo/dau${k}`, 0, 900, 0.8], ['emit', 'sparkle', { at: 'giavo', d: [0.24, y * 0.9135, -y * 0.4067 + 0.05] }, { n: 9, area: [0.08, 0.03, 0.02] }]];
const voSai = [['show', 'vo/s2'], ['show', 'vo/s3'], ...['d2', 'd3', 'dau1', 'dau2', 'dau3'].map((k) => ['hide', `vo/${k}`])], voDung = [['hide', 'vo/s2'], ['hide', 'vo/s3'], ...['d2', 'd3', 'dau1', 'dau2', 'dau3'].map((k) => ['show', `vo/${k}`])];
export const CHAPTER_SCRIPT = {
  n: 22, id: 'chunghia-ch22', v: 1, icon: '🧱',
  cast: ['ti', 'may'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    ...Object.fromEntries(NAM.map((p, k) => [`khoi${k}`, { zone: 'a', at: p, rot: XOAY[k] }])),
    tau: { zone: 'a', at: 'ray' },
    hat: { zone: 'a', at: HAT0, rot: HATR, hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    vo: { zone: 'b', at: 'giavo', off: ['d2', 'd3', 'dau1', 'dau2', 'dau3'] },
    but: { zone: 'b', at: { at: 'bando', d: [-0.30, 0.012, 0.24] }, rot: [90, 64, 0] },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'day', title: 'Kệ đồ chơi gỗ',
      camera: { target: [A + 0.05, 1.14, -1.1], yaw: 0, pitch: 4, dist: 5.7, fov: 41 }, close: { target: [A + 0.4, 0.8, -1.2], yaw: 0, pitch: 7, dist: 3.4, fov: 41 },
      startActors: { com: { x: A - 0.95, z: -1.52, yaw: 45 }, ti: { x: A + 0.78, z: -1.78, yaw: -38 }, may: { x: A + 1.72, z: -1.86, yaw: -12 }, sao: SAO1, butlong: BUT1 },
      setup: [...tau, ...VOI.slice(0, 5).map((p, k) => ['put', `khoi${k}`, p, [0, (k * 37) % 23 - 11, 0], 0, 0]), ['put', 'khoi5', NAM[5], XOAY[5], 0, 0]],
      cham: [{ goc: 't1.c1', at: 'ti', d: [0, 0.42, 0], tu: 2 }, { goc: 't1.c2', at: 'thapmay', d: [0, 0.42, 0], tu: 1 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A - 1.6, 3.6, -2.0], [0, 0, 0], 0, 0], ['delay', 350, ['put', 'hat', [A - 2.62, 1.10, -1.90], [0, 0, -14], 1900, 0.4]], ['delay', 350, ['emit', 'sparkle', 'hat', { ms: 3600, rate: 13, area: [0.05, 0.05, 0.05] }]], ['delay', 2250, ['fx', [A - 2.62, 1.12, -1.8]]], ['delay', 3300, ['put', 'hat', HAT0, HATR, 950, 0.45]], ['pose', 'com', 'gasp', [A - 2.4, -0.6]], ['pose', 'ti', 'reachTouch', [BX, BZ + 0.3]]] },
        { goc: 't1.l2', focus: F(A + 0.25, 0.62, -1.2, 3.1, 0, 11), do: [['put', 'hat', HAT0, HATR, 0, 0], ['pose', 'ti', 'reachTouch', [BX, BZ + 0.3]], ['delay', 200, ['put', 'khoi5', VOI[5], [0, 12, 0], 420, 0.35]], ...[0, 1, 2, 3, 4, 5].flatMap((k) => [['delay', 700, ['turn', `khoi${k}/khoi`, [0, 0, 5], 260]], ['delay', 970, ['turn', `khoi${k}/khoi`, [0, 0, -5], 330, [0, 0, 5]]], ['delay', 1310, ['turn', `khoi${k}/khoi`, [0, 0, 0], 200, [0, 0, -5]]]]),
          ...NAM.map((p, k) => ['delay', 1330 + [0, 60, 130, 90, 30, 0][k], ['put', `khoi${k}`, p, XOAY[k], 620, [0.05, 0.16, 0.30, 0.22, 0.34, 0.26][k]]]), ['delay', 1900, ['emit', 'star', [BX, 0.35, BZ + 0.35], { n: 9 }]], ['delay', 1450, ['pose', 'ti', 'gasp', [BX, BZ + 0.6]]], ['delay', 1500, ['pose', 'com', 'gasp', [BX, BZ + 0.6]]], ['delay', 1600, ['pose', 'may', 'gasp', [BX + 0.6, BZ + 1]]]] },
        { goc: 't1.l3', focus: F(A + 0.72, 0.56, -1.2, 3.05, 0, 12), do: [...rai(), ['pose', 'ti', 'gasp', [A + 0.6, 1.2], true], ['delay', 1500, ['pose', 'ti', 'pointAt', [A + 0.3, 0.2], true]], ['pose', 'may', 'idle', [A + 0.9, 0.4]], ['pose', 'com', 'idle', [A + 0.1, 0.4]]] },
        { goc: 't1.l4', focus: F(A + 1.72, 0.72, -1.4, 2.5, -4, 7), do: [['pose', 'may', 'holdShow', [A + 1.8, 1.2], true], ['delay', 1500, ['pose', 'may', 'pointAt', [A + 2.2, -0.9], true]], ['emit', 'sparkle', { at: 'thapmay', d: [0, 0.25, 0.1] }, { ms: 1800, rate: 6, area: [0.12, 0.15, 0.03] }], ['pose', 'ti', 'idle', [A + 1.3, 0.2]]] },
        { goc: 't1.l5', focus: F(A - 0.34, 0.42, -1.0, 2.25, 0, 14), do: [['fly', 'sao', [A - 1.35, 0.86, -0.82], [A - 0.4, 0.4], 2.0], ['delay', 480, ['fly', 'sao', [A - 0.10, 0.56, -0.98], [A - 0.1, 0.6], 1.8]], ['delay', 1400, ['pose', 'sao', 'pointAt', [A - 0.2, 0.2], true]], ['delay', 500, ['glow', 'hat', 0.7, 700, 0]], ['delay', 700, ['emit', 'sparkle', 'hat', { ms: 2200, rate: 10, area: [0.06, 0.04, 0.03] }]], ['pose', 'com', 'gasp', [A - 0.4, 0]], ['pose', 'ti', 'idle', [A + 0.4, 0.2]], ['pose', 'may', 'idle', [A + 1.0, 0.4]]] },
        { goc: 't1.l6', focus: F(A - 0.55, 0.58, -1.1, 2.6, 0, 12), do: [['fly', 'sao', [A - 1.35, 0.86, -0.82], [A - 0.6, 1], 1.9], ['delay', 780, ['fly', 'sao', [SAO1.x, SAO1.y, SAO1.z], [A - 0.6, 1], 1.8]], ['pose', 'com', 'cheer', [A - 0.5, 1.4], true], ['delay', 1300, ['pose', 'com', 'pointAt', [A - 0.3, 0.2], true]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Tháp đổ rồi',
      camera: { target: [A + 0.2, 0.66, -1.1], yaw: 0, pitch: 10, dist: 3.6, fov: 41 }, close: { target: [A + 0.4, 0.8, -1.2], yaw: 0, pitch: 7, dist: 3.2, fov: 41 }, travelMs: 1500,
      startActors: { com: { x: A - 0.95, z: -1.52, yaw: 45 }, ti: { x: A + 0.78, z: -1.78, yaw: -25 }, may: { x: A + 1.72, z: -1.86, yaw: -12 }, sao: SAO1, butlong: BUT1 },
      setup: [...tau, ...rai(), ['put', 'hat', HAT0, HATR, 0, 0]],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 2 }, { goc: 't2.c2', at: 'ti', d: [0, 0.42, 0], tu: 1 }],
      beats: [
        { goc: 't2.l1', do: [['pose', 'ti', 'idle', [A + 0.4, 0.4]], ['pose', 'com', 'idle', [A, 0.2]], ...[4, 0, 3, 1, 2, 5].map((k, i) => ['delay', 500 + i * 330, ['emit', 'sparkle', { at: `khoi${k}`, d: [0, 0.08, 0.05] }, { n: 6, area: [0.1, 0.03, 0.03] }]])] },
        { goc: 't2.l2', focus: F(A + 0.70, 0.56, -1.2, 3.05, 0, 12), do: [['pose', 'ti', 'gasp', [A + 0.6, 1.2], true], ['delay', 1700, ['pose', 'ti', 'holdShow', [A + 0.9, 1.0], true]], ['pose', 'may', 'idle', [A + 0.9, 0.4]]] },
        { goc: 't2.l3', focus: F(A + 1.78, 0.70, -1.4, 2.4, -4, 7), do: [['pose', 'may', 'pointAt', [A + 2.2, -0.9], true], ['delay', 1500, ['pose', 'may', 'holdShow', [A + 1.8, 1.2], true]], ['pose', 'ti', 'idle', [A + 1.3, 0.2]], ['emit', 'sparkle', { at: 'thapmay', d: [0, 0.2, 0.1] }, { ms: 1800, rate: 6, area: [0.12, 0.15, 0.03] }]] },
        { goc: 't2.l4', focus: F(A + 0.62, 0.66, -1.2, 3.0, 0, 10), do: [['fly', 'butlong', [A + 1.18, 0.86, -0.98], [A + 0.8, 1.2], 1.7], ['delay', 1000, ['pose', 'butlong', 'pointAt', [A + 0.2, 0.4], true]], ['delay', 2400, ['pose', 'butlong', 'wave', [A + 0.9, 1.6], true]], ['pose', 'com', 'idle', [A + 0.6, 0.2]], ['pose', 'ti', 'idle', [A + 0.9, 0.4]]] },
        { goc: 't2.l5', focus: F(A - 0.95, 0.88, -1.4, 2.5, 0, 6), do: [['fly', 'butlong', [BUT1.x, BUT1.y, BUT1.z], [A + 1, 1.4]], ['pose', 'sao', 'wave', [A - 1.0, 1.6], true], ['delay', 1500, ['pose', 'sao', 'cheer', [A - 0.8, 1.6], true]], ['pose', 'com', 'idle', [A - 1.0, 0.6]]] },
        { goc: 't2.l6', focus: F(A - 0.45, 0.58, -1.1, 2.6, 0, 12), do: [['pose', 'com', 'cheer', [A - 0.5, 1.4], true], ['delay', 1200, ['pose', 'com', 'bendPull', [A - 0.5, -0.2], true]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Xếp tháp từ to đến nhỏ',
      camera: { target: [A + 0.2, 0.66, -1.1], yaw: 0, pitch: 10, dist: 3.5, fov: 41 }, close: { target: [A + 0.2, 0.8, -1.2], yaw: 0, pitch: 7, dist: 3.2, fov: 41 }, travelMs: 1500,
      startActors: { com: { x: A - 0.95, z: -1.52, yaw: 55 }, ti: { x: A + 0.78, z: -1.78, yaw: -25 }, may: { x: A + 1.72, z: -1.86, yaw: -25 }, sao: SAO1, butlong: BUT1 },
      setup: [...tau, ...rai(), ['put', 'hat', HAT0, HATR, 0, 0]],
      cham: [{ goc: 't3.c1', at: 'buc', d: [-0.34, 0.40, 0.1], tu: 2, den: 2 }, { goc: 't3.c2', at: 'sao', d: [0, 0.3, 0], tu: 3, pose: 'cheer' }],
      beats: [
        { goc: 't3.l1', do: [['pose', 'com', 'idle', [A, -0.4]], ...[0, 1, 2, 3, 4, 5].map((k, i) => ['delay', 700 + i * 330, ['emit', 'sparkle', { at: `khoi${k}`, d: [0, 0.08, 0.05] }, { n: 6, area: [0.1, 0.03, 0.03] }]])] },
        { goc: 't3.l2', do: [['pose', 'com', 'reachTouch', [BX, BZ + 0.2]], ['pose', 'ti', 'idle', [BX + 0.1, BZ + 0.8]]],
          interactive: { type: 'drag', goc: 't3.v1', strict: false, settleMs: 700, focus: { target: [A + 0.18, 0.53, -1.0], yaw: 0, pitch: 12, dist: 2.85, fov: 40 }, items: xepThap(),
            onDone: [...xong, ['emit', 'star', { at: 'buc', d: [0, 0.8, 0.15] }, { n: 10 }], ['pose', 'com', 'cheer', [A - 0.5, 1.6]], ['pose', 'ti', 'clap', [A + 0.6, 1.4]], ['pose', 'may', 'clap', [A + 1.4, 1.4]]] } },
        { goc: 't3.l3', focus: F(A + 0.12, 0.62, -1.35, 2.4, 0, 9), do: [...xong, ['pose', 'com', 'idle', [BX, BZ + 0.4]], ['pose', 'ti', 'idle', [BX, BZ + 0.6]], ['delay', 350, ['put', 'khoi5', [BX + 0.07, DUNG[5][1] + 0.13, BZ], [0, 0, -14], 380, 0.02]], ...lac(5, 800, 5), ['delay', 1000, ['turn', 'khoi5/khoi', [0, 22, 0], 160]], ['delay', 1170, ['turn', 'khoi5/khoi', [0, -22, 0], 240, [0, 22, 0]]], ['delay', 1420, ['turn', 'khoi5/khoi', [0, 0, 0], 180, [0, -22, 0]]], ['delay', 1750, ['put', 'khoi5', DUNG[5], [0, 0, 0], 420, 0.05]], ...lac(6, 2350, 3)] },
        { goc: 't3.l4', focus: F(A + 0.12, 0.66, -1.35, 2.5, 0, 8), do: [...xong, ['delay', 700, ['put', 'hat', DINH, [0, 0, 0], 1150, 0.35]], ['delay', 700, ['glow', 'hat', 0.8, 1100, 0]], ['delay', 1900, ['fx', DINH]], ['delay', 1850, ['emit', 'light', DINH, { ms: 2200, rate: 7, area: [0.1, 0.08, 0.04] }]], ['pose', 'com', 'gasp', [BX, BZ + 0.5]], ['delay', 1900, ['pose', 'com', 'cheer', [A - 0.5, 1.4]]], ['delay', 1900, ['pose', 'ti', 'cheer', [A + 0.5, 1.2]]]] },
        { goc: 't3.l5', focus: F(A + 0.22, 0.66, -1.45, 2.65, 0, 8), do: [['pose', 'ti', 'cheer', [A + 0.6, 1.4], true], ['delay', 1200, ['pose', 'ti', 'pointAt', [BX + 0.1, BZ + 0.6], true]], ['pose', 'may', 'clap', [A + 1.2, 1]]] },
        { goc: 't3.l6', focus: F(A + 0.96, 0.66, -1.45, 3.0, 0, 8), do: [['pose', 'may', 'pointAt', [A + 0.9, -0.6], true], ['delay', 1300, ['pose', 'may', 'cheer', [A + 1.4, 1.4], true]], ['pose', 'ti', 'idle', [A + 1.4, 0.0]], ['delay', 1500, ['pose', 'ti', 'clap', [A + 1.0, 1.0]]]] },
      ] },
    { zone: 'b', light: 'day', title: 'Làm xong thì dò lại',
      camera: { target: [B + 0.05, 1.16, -1.4], yaw: 0, pitch: 4, dist: 5.4, fov: 41 }, close: { target: [B, 0.9, -1.4], yaw: 0, pitch: 6, dist: 3.4, fov: 41 }, travelMs: 5400,
      startActors: { ti: { x: B - 1.14, z: -1.42, yaw: 32 }, may: { x: B - 1.92, z: -1.72, yaw: 34 }, baccu: { x: B + 1.16, z: -1.62, yaw: -30 }, com: { x: B + 1.90, z: -1.36, yaw: -38 }, sao: { x: B - 1.40, y: 1.10, z: -2.35, yaw: 18 }, butlong: { x: B + 1.40, y: 1.06, z: -2.50, yaw: -18 } },
      setup: [...voSai, ['hide', 'hat'], ['glow', 'vo/bia', 0.16, 0]],
      cham: [{ goc: 't4.c1', at: 'baccu', d: [0, 0.52, 0], tu: 2, den: 3 }, { goc: 't4.c2', at: 'ti', d: [0, 0.42, 0], tu: 5 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'baccu', 'holdShow', [B + 0.7, 1.2], true], ['delay', 2000, ['pose', 'baccu', 'pointAt', [B + 0.2, 0.2], true]], ['face', 'com', [B + 0.8, 0.4]], ['face', 'ti', [B + 0.6, 0.2]]] },
        { goc: 't4.l2', focus: F(B - 0.44, 0.80, -1.4, 2.5, 0, 8), do: [['pose', 'ti', 'gasp', [B - 0.7, 1.2], true], ['delay', 1500, ['pose', 'ti', 'pointAt', [B - 0.2, -0.6], true]], ['delay', 1600, ['glow', 'vo/s2', 0.6, 500, 0]], ['delay', 1600, ['glow', 'vo/s3', 0.6, 500, 0]], ['delay', 2700, ['glow', 'vo/s2', 0, 500, 0.6]], ['delay', 2700, ['glow', 'vo/s3', 0, 500, 0.6]]] },
        { goc: 't4.l3', focus: F(B + 1.18, 0.84, -1.4, 2.45, -3, 6), do: [['pose', 'baccu', 'wave', [B + 0.7, 1.4], true], ['delay', 1500, ['pose', 'baccu', 'pointAt', [B + 0.1, -0.4], true]], ['pose', 'ti', 'idle', [B - 0.3, 0.2]], ['pose', 'com', 'idle', [B + 1.0, 0.6]]] },
        { goc: 't4.l4', focus: F(B + 1.24, 0.80, -1.3, 2.3, 3, 6), do: [['pose', 'com', 'cheer', [B + 1.6, 1.4], true], ['delay', 1300, ['pose', 'com', 'holdShow', [B + 1.4, 1.2], true]], ['pose', 'baccu', 'clap', [B + 1.4, 1.0]]] },
        { goc: 't4.l5', do: [['pose', 'sao', 'pointAt', [B - 0.4, 0.2], true], ['delay', 1500, ['pose', 'sao', 'cheer', [B - 0.8, 1.4], true]], ['pose', 'ti', 'idle', [B - 0.5, 0.6]], ['pose', 'baccu', 'idle', [B + 0.5, 0.6]]],
          interactive: { type: 'tap', hint: '✏️ Chạm từng dòng để dò lại bài', doneText: '✅ Dò xong cả bài!', seq: true, focus: F(B + 0.02, 0.74, -1.45, 2.04, 0, 9),
            targets: [{ at: dong(0.395), size: 72, do: dau(1, 0.395) }, { at: dong(0.255), size: 72, do: [...doi(2), ['delay', 350, dau(2, 0.255)[0]], ...dau(2, 0.255).slice(1)] }, { at: dong(0.115), size: 72, do: [...doi(3), ['delay', 350, dau(3, 0.115)[0]], ...dau(3, 0.115).slice(1)] }],
            onDone: [...voDung, ['pose', 'ti', 'cheer', [B - 0.8, 1.4]], ['pose', 'baccu', 'clap', [B + 0.7, 1.2]], ['pose', 'may', 'clap', [B - 1.4, 1.2]]] } },
        { goc: 't4.l6', focus: F(B - 0.44, 0.78, -1.4, 2.5, 0, 8), do: [...voDung, ['pose', 'ti', 'cheer', [B - 0.8, 1.4], true], ['delay', 1400, ['pose', 'ti', 'holdShow', [B - 0.5, 1.0], true]], ['pose', 'may', 'clap', [B - 1.4, 1.2]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { ti: { x: -1.72, z: -1.22, yaw: 35 }, may: { x: -2.42, z: -1.0, yaw: 40 } }, sao: { x: -2.05, y: 1.06, z: -1.85 } }),
  ],
};
