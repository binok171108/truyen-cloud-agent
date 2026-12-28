// Chương 28 · Lạt Mềm Buộc Chặt.  a: cầu gỗ bắc qua kênh (x -12) · b: bờ cỏ bên kia có guồng nước (x 0) · c: bờ ruộng, ao vịt, cây rơm (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, S = 1.95, HAT = { at: 'cotda', d: [0, 0.075, 0] }, F = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const Z = 0.72, CAU = 0.14, DUNG = [A - 0.8, 0.004, 0.63], CO = (k) => ({ at: 'chongco', d: [(k - 2) * 0.22 + 0.06, 0, 0] }), TREN = (k) => [A + [0, 0.8, 1.7, 2.55][k], CAU, Z];
const NG = (k) => [A + [-0.8, 0.3, 1.2, 2.05][k], k ? CAU : 0.004, k ? Z : 0.63], CUOI = [A + 2.45, CAU, Z], NHA = [A + 3.62, 0.004, -0.45], DAM = [A + 3.98, 0.006, -0.15], NB = [B - 2.35, 0.004, -0.98], TREO = (k) => ({ at: 'gian', d: [k * 0.68, -0.513, 0] });
const DAY = [A - 0.60, 0.345, 0.66];      // chỗ buộc dây ở cổ Nghé
// Nghé bước: n nhịp chân chéo nhau, người nhún nhẹ
const buoc = (n, ms = 190, t0 = 0) => Array.from({ length: n }, (_, i) => { const a = i % 2 ? -20 : 20, z = i === n - 1; return [['TL', a], ['SR', a], ['TR', -a], ['SL', -a]].map(([k, v]) => ['delay', t0 + i * ms, ['turn', `nghe/chan${k}`, [z ? 0 : v, 0, 0], ms, [i ? -v : 0, 0, 0]]]).concat([['delay', t0 + i * ms, ['move', 'nghe/than', [0, 0.006, 0], ms * 0.45, [0, 0, 0]]], ['delay', t0 + i * ms + ms * 0.5, ['move', 'nghe/than', [0, 0, 0], ms * 0.45, [0, 0.006, 0]]]]); }).flat();
const dau = (x, y = 0, z = 0, ms = 400, t0 = 0) => [['delay', t0, ['turn', 'nghe/dau', [x, y, z], ms]]];
const lac = (n = 3, t0 = 0, y0 = 0) => Array.from({ length: n * 2 }, (_, i) => ['delay', t0 + i * 270, ['turn', 'nghe/dau', [-2, y0 + (i === n * 2 - 1 ? 0 : i % 2 ? 24 : -24), 0], 250]]);      // lắc đầu
const nhai = (n = 5, t0 = 0) => Array.from({ length: n }, (_, i) => [['delay', t0 + i * 420, ['size', 'nghe/mieng', [1.05, 1.8, 1], 200, 1]], ['delay', t0 + i * 420 + 210, ['size', 'nghe/mieng', 1, 200, [1.05, 1.8, 1]]]]).flat();
const chop = (t0) => [['delay', t0, ['size', 'nghe/eyes', [1, 0.12, 1], 90, 1]], ['delay', t0 + 110, ['size', 'nghe/eyes', 1, 120, [1, 0.12, 1]]]];
const duoi = (n = 4, t0 = 0) => Array.from({ length: n }, (_, i) => ['delay', t0 + i * 330, ['turn', 'nghe/duoi', [0, 0, i === n - 1 ? 0 : i % 2 ? -22 : 22], 310]]);
const giat = (n, ms = 520, t0 = 0) => Array.from({ length: n }, (_, i) => [['delay', t0 + i * ms, ['size', 'day/cang', [1.05, 1, 1], ms * 0.42, 1]], ['delay', t0 + i * ms, ['turn', 'nghe', [-3, 82, 0], ms * 0.42, [0, 82, 0]]], ['delay', t0 + i * ms + ms * 0.5, ['size', 'day/cang', 1, ms * 0.42, [1.05, 1, 1]]], ['delay', t0 + i * ms + ms * 0.5, ['turn', 'nghe', [0, 82, 0], ms * 0.42, [-3, 82, 0]]]]).flat();
// qua cầu: mỗi bó cỏ đặt xuống là một chặng, chặng nào xong mới tới chặng sau
const chang = (k) => [...(k === 1 ? [['put', 'nghe', [A - 0.16, 0.03, 0.65], [0, 84, 0], 460, 0], ['delay', 460, ['put', 'nghe', NG(1), [0, 88, 0], 440, 0]]] : [['put', 'nghe', NG(k), [0, 88, 0], 900, 0]]), ...buoc(5, 180), ...dau(26, 0, 0, 220, 900), ['delay', 1060, ['emit', 'leaves', TREN(k), { n: 5, area: [0.05, 0.05, 0.03] }]], ['delay', 1040, ['size', `bo${k}`, 0.02, 320, 1]], ['delay', 1380, ['hide', `bo${k}`]], ...dau(0, 12, 0, 220, 1220), ...(k === 3 ? [['delay', 1400, ['put', 'nghe', CUOI, [0, 88, 0], 500, 0]], ...buoc(3, 165, 1400)] : [])];
let xong = 0, muon = 0, ban = false;
const di = (c) => { if (ban || xong >= muon) return; ban = true; xong++; for (const q of chang(xong)) c.run(q); c.later(1450, () => { ban = false; di(c); }); };
const hienLoi = (t = 0) => [-1, 0, 1].map((_, i) => ['delay', t + i * 520, ['show', `loi${[3, 1, 2][i]}`]]).concat([3, 1, 2].map((n, i) => ['delay', t + i * 520, ['size', `loi${n}`, 1, 420, 0.05]]), [-1, 0, 1].map((k, i) => ['delay', t + i * 520 + 120, ['emit', 'sparkle', TREO(k), { n: 8, area: [0.18, 0.1, 0.03] }]]));
const rung = (n) => [['turn', `loi${n}`, [0, 0, 7], 120, [0, 0, 0]], ['delay', 130, ['turn', `loi${n}`, [0, 0, -7], 200, [0, 0, 7]]], ['delay', 340, ['turn', `loi${n}`, [0, 0, 0], 200, [0, 0, -7]]], ...lac(1, 100)];
const DU3 = [1, 2, 3].flatMap((n) => [['show', `loi${n}`], ['size', `loi${n}`, 1, 0]]), CO3 = [1, 2, 3].flatMap((k) => [['show', `bo${k}`], ['size', `bo${k}`, 1, 0], ['put', `bo${k}`, CO(k), [0, k * 40, 0], 0, 0]]), MAT = [1, 2, 3].map((k) => ['hide', `bo${k}`]);
const CUON = [['hide', 'day/cang'], ['hide', 'day/chung'], ['show', 'day/cuon'], ['put', 'day', [A - 1.62, 0.006, -1.0], [0, 30, 0], 0, 0]];
const quay = [['spin', 'guong/banh', 'z', -15]];
export const CHAPTER_SCRIPT = {
  n: 28, id: 'chunghia-ch28', v: 1, icon: '🐃',
  cast: ['bap'],
  calls: { lai() { xong = 0; muon = 0; ban = false; }, them(c) { if (c.now) return; muon++; di(c); } },
  props: {
    ...dov5(SACH, { zone: 'c' }),
    hat: { at: HAT, rot: [0, 0, -14], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    nghe: { zone: 'a', at: DUNG, rot: [0, 82, 0], scale: S },
    day: { zone: 'a', at: DAY, rot: [0, 0, 0], off: ['chung', 'cuon'] },
    ...Object.fromEntries([1, 2, 3].map((k) => [`bo${k}`, { zone: 'a', model: 'bo', at: CO(k), rot: [0, k * 40, 0] }])),
    ...Object.fromEntries([3, 1, 2].map((n, i) => [`loi${n}`, { zone: 'a', at: TREO(i - 1), rot: [0, 0, 0], scale: 1.18, hidden: true }])),
    dam: { zone: 'a', at: DAM, rot: [0, 10, 0] }, dam2: { zone: 'b', model: 'dam', at: [NB[0] + 0.36, 0.006, NB[2] + 0.30], rot: [0, -20, 0] },
    nhai: { zone: 'a', at: [A + 3.9, 0.43, -0.27], rot: [0, 58, 0], scale: 1.7, hidden: true },
    guong: { zone: 'b', at: 'guongnuoc', rot: [0, 0, 0] },
  },
  dress: [], moods: { dusk: { sky: ['#5078cc', '#6a8cdc', '#90a6e4', '#c8b4de', '#ffc8a6'] }, dawn: { sky: ['#4c8cd4', '#74a8e0', '#9cbeea', '#eccad8', '#ffdcbc'] } },
  scenes: [
    { zone: 'a', light: 'dawn', title: 'Bên cầu gỗ',
      camera: { target: [A + 0.2, 1.2, -0.7], yaw: 0, pitch: 2.5, dist: 5.7, fov: 41 }, close: { target: [A - 0.2, 0.72, -0.1], yaw: 0, pitch: 7, dist: 3.2, fov: 41 },
      startActors: { com: { x: A - 1.75, z: -0.25, yaw: 50 }, bap: { x: A + 0.74, z: 0.50, yaw: -62 }, sao: { x: A - 1.02, y: 0.98, z: -1.05, yaw: 25 }, butlong: { x: A - 2.95, y: 0.92, z: -0.95, yaw: 25 } },
      cham: [{ goc: 't1.c1', at: 'nghe', d: [-0.1, 0.62, 0], tu: 1 }, { goc: 't1.c2', at: 'bap', d: [0, 0.5, 0], tu: 1 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A + 1.6, 3.5, -1.6], [0, 0, 0], 0, 0], ['delay', 300, ['put', 'hat', HAT, [0, 0, -14], 2300, 0.4]], ['delay', 300, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2650, ['fx', HAT]], ['pose', 'com', 'gasp', [A - 0.6, 1.2]], ['pose', 'bap', 'idle', [A - 0.6, 1.6]], ...duoi(5, 500)] },
        { goc: 't1.l2', focus: F(A - 0.4, 0.52, 0.2, 2.6, 3, 8), do: [...lac(4, 500), ...chop(300), ...chop(3000), ['pose', 'bap', 'idle', [A - 0.4, 1.4]]] },
        { goc: 't1.l3', focus: F(A + 0.05, 0.60, 0.1, 2.75, -3, 7), do: [['pose', 'bap', 'bendPull', [A - 0.4, 1.0], true], ...giat(5, 520, 300), ['delay', 300, ['emit', 'dust', [A - 0.55, 0.05, 0.6], { n: 3 }]], ['face', 'com', 'bap']] },
        { goc: 't1.l4', focus: F(A - 0.1, 0.58, 0.2, 2.6, 2, 8), do: [['pose', 'bap', 'bendPull', [A - 0.4, 1.0]], ...giat(4, 560, 200), ...dau(-6, 14, 0, 500, 2300), ...chop(2900), ...duoi(4, 1200)] },
        { goc: 't1.l5', focus: F(A - 0.45, 0.74, -0.4, 3.1, 0, 5), do: [['pose', 'sao', 'pointAt', [A - 0.3, 1.2], true], ['delay', 1500, ['pose', 'sao', 'wave', [A - 0.7, 2.2], true]], ['hide', 'day/cang'], ['show', 'day/chung'], ['pose', 'bap', 'idle', [A - 0.1, 1.6]], ['pose', 'com', 'idle', [A - 1.3, 1.6]]] },
        { goc: 't1.l6', focus: F(A - 1.25, 0.60, -0.1, 2.5, 4, 7), do: [['pose', 'com', 'holdShow', [A - 1.1, 2.2], true], ['delay', 1300, ['pose', 'com', 'pointAt', [A - 0.8, 0.8], true]], ['pose', 'sao', 'cheer', [A - 0.9, 2]], ...dau(0, -26, 0, 500, 900)] },
      ] },
    { zone: 'a', light: 'morning', title: 'Chọn lời nói',
      camera: { target: [A - 0.55, 1.0, -0.7], yaw: 0, pitch: 5, dist: 4.9, fov: 41 }, close: { target: [A - 0.6, 0.74, -0.3], yaw: 0, pitch: 7, dist: 3.0, fov: 41 }, travelMs: 2400,
      startActors: { com: { x: A - 1.75, z: -0.25, yaw: 50 }, bap: { x: A + 0.74, z: 0.50, yaw: -45 }, sao: { x: A - 1.02, y: 1.0, z: -1.05, yaw: 10 }, butlong: { x: A - 2.95, y: 0.92, z: -0.95, yaw: 25 } },
      setup: [...CUON, ...CO3, ['put', 'hat', HAT, [0, 0, -14], 0, 0], ['put', 'nghe', DUNG, [0, 82, 0], 0, 0], ['turn', 'nghe/dau', [0, 0, 0], 0]],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 2 }, { goc: 't2.c2', at: 'bo2', d: [0, 0.34, 0], tu: 0, den: 1 }],
      beats: [
        { goc: 't2.l1', focus: F(A - 0.4, 0.48, -0.1, 2.75, 2, 10), do: [...lac(2, 200), ...dau(8, 62, 0, 500, 1500), ...chop(2100), ...duoi(4, 1400), ['delay', 1700, ['emit', 'sparkle', 'bo2', { ms: 1200, rate: 6, area: [0.25, 0.12, 0.05] }]], ['face', 'com', 'nghe']] },
        { goc: 't2.l2', focus: F(A - 0.1, 0.64, 0.1, 3.0, -3, 7), do: [['pose', 'bap', 'gasp', [A + 0.4, 2.2], true], ['delay', 1700, ['pose', 'bap', 'holdShow', [A + 0.4, 2.4], true]], ...dau(0, 0, 0, 500)] },
        { goc: 't2.l3', focus: F(A - 2.45, 0.80, -1.3, 2.9, 0, 4), do: [['walk', 'com', [A - 3.78, -1.12], [A - 2.4, 0.4], 1.5], ['delay', 1500, ['walk', 'bap', [A + 1.62, 0.36], [A + 0.6, 1.8], 1.1]], ['fly', 'butlong', [A - 3.0, 0.98, -1.05], [A - 2.6, 1.5], 1.8], ['delay', 900, ['pose', 'butlong', 'pointAt', [A - 2.6, 1.2], true]], ...hienLoi(1300), ['delay', 1900, ['fly', 'butlong', [A - 1.62, 1.0, -1.02], [A - 2.0, 1.5], 1.1]], ['delay', 3300, ['fly', 'butlong', [A - 3.5, 1.4, -1.74], [A - 2.6, 1.0], 1.9]], ['delay', 4400, ['fly', 'butlong', [A - 4.2, 0.82, -1.58], [A - 2.6, 1.0], 1.7]], ['fly', 'sao', [A - 0.86, 0.92, -1.25], [A - 1.7, 1.2]]] },
        { goc: 't2.l4', focus: F(A - 2.35, 0.78, -1.3, 2.9, 0, 4), do: [...DU3, ['fly', 'sao', [A - 0.86, 0.92, -1.25], [A - 1.7, 1.2]], ['pose', 'sao', 'pointAt', [A - 1.9, 0.6], true], ['delay', 1700, ['pose', 'sao', 'wave', [A - 1.2, 2.2], true]], ...[3, 1, 2].map((n, i) => ['delay', 500 + i * 380, ['glow', `loi${n}`, 0.25, 260, 0]]), ...[3, 1, 2].map((n, i) => ['delay', 800 + i * 380, ['glow', `loi${n}`, 0, 420, 0.25]])],
          interactive: { type: 'tap', goc: 't3.v1', focus: F(A - 2.4, 0.80, -1.35, 2.6, 0, 3), settleMs: 1500, targets: [{ at: TREO(-1), size: 110, sai: true, do: rung(3) }, { at: TREO(0), size: 110, do: [['glow', 'loi1', 0.3, 400, 0], ['emit', 'hearts', TREO(0), { n: 9, area: [0.2, 0.1, 0.03] }], ['pose', 'com', 'cheer', [A - 2.2, 1.0]]] }, { at: TREO(1), size: 110, sai: true, do: rung(2) }],
            onDone: [['size', 'loi2', 0.02, 420, 1], ['size', 'loi3', 0.02, 420, 1], ['delay', 440, ['hide', 'loi2']], ['delay', 440, ['hide', 'loi3']], ['fx', TREO(0)]] } },
        { goc: 't2.l5', focus: F(A - 3.0, 0.68, -1.1, 2.35, 3, 5), do: [['hide', 'loi2'], ['hide', 'loi3'], ['show', 'loi1'], ['size', 'loi1', 1, 0], ['glow', 'loi1', 0.12, 600, 0.3], ['pose', 'com', 'cheer', [A - 2.7, 1.6], true], ['delay', 1200, ['pose', 'com', 'pointAt', [A - 2.4, 0.2], true]], ['pose', 'sao', 'clap', [A - 1.4, 1.6]]] },
        { goc: 't2.l6', focus: F(A - 0.55, 0.60, -0.2, 2.5, -3, 7), do: [['walk', 'com', [A - 1.45, -0.03], [A - 0.6, 1.0], 1.6], ['glow', 'hat', 0.6, 800, 0], ['emit', 'sparkle', 'hat', { ms: 2400, rate: 9, area: [0.06, 0.06, 0.03] }], ['emit', 'hearts', TREO(0), { n: 5, area: [0.15, 0.06, 0.03] }], ['size', 'loi1', 0.02, 450, 1], ['delay', 470, ['hide', 'loi1']], ['delay', 1900, ['pose', 'com', 'reachTouch', [A + 0.1, 0.1]]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Dẫn Nghé qua cầu',
      camera: { target: [A - 0.4, 0.92, -0.5], yaw: 0, pitch: 5, dist: 4.3, fov: 41 }, close: { target: [A + 0.6, 0.74, -0.2], yaw: 0, pitch: 8, dist: 3.1, fov: 41 }, travelMs: 2200,
      startActors: { com: { x: A - 1.45, z: -0.03, yaw: 60 }, bap: { x: A - 2.2, z: -0.35, yaw: 50 }, sao: { x: A - 0.1, y: 1.12, z: -1.05, yaw: 0 }, butlong: { x: A - 3.0, y: 0.95, z: -1.0, yaw: 30 } },
      setup: [...CUON, ...CO3, ['hide', 'loi2'], ['hide', 'loi3'], ['hide', 'loi1'], ['call', 'lai'], ['put', 'hat', HAT, [0, 0, -14], 0, 0], ['put', 'nghe', DUNG, [0, 82, 0], 0, 0], ['hide', 'nhai']],
      cham: [{ goc: 't3.c1', at: 'nghe', d: [0, 0.66, 0], tu: 2, den: 2 }, { goc: 't3.c2', at: 'hat', d: [0, 0.16, 0], tu: 3, den: 3 }],
      beats: [
        { goc: 't3.l1', focus: F(A - 0.95, 0.60, 0, 2.65, 2, 7), do: [['pose', 'com', 'holdShow', [A - 0.9, 1.3], true], ['delay', 1900, ['pose', 'com', 'reachTouch', [A - 0.6, 0.7], true]], ...dau(-4, -34, 4, 700, 700), ...chop(1700), ...duoi(5, 1200), ['delay', 1500, ['emit', 'hearts', { at: 'nghe', d: [0.1, 0.7, 0] }, { n: 4, area: [0.12, 0.04, 0.03] }]]] },
        { goc: 't3.l2', focus: F(A + 0.75, 0.62, -0.1, 3.5, 0, 9), do: [['call', 'lai'], ...CO3, ['put', 'nghe', DUNG, [0, 82, 0], 0, 0], ['walk', 'com', [A + 1.42, 0.03], [A + 1.0, 1.4], 1.7, 'wave'], ['walk', 'bap', [A - 1.42, -0.5], [A + 0.2, 1.0], 1.2], ['fly', 'sao', [A + 3.0, 0.98, -0.6], [A + 1.6, 1.4]], ...dau(0, 0, 0, 500)],
          interactive: { type: 'drag', goc: 't3.v2', focus: F(A + 1.06, 0.52, 0.0, 4.0, 0, 12), settleMs: 1500, items: [1, 2, 3].map((k) => ({ prop: `bo${k}`, g: k - 1, to: TREN(k), rot: [0, k * 40, 0], size: 66, goalSize: 66, snap: 48, grab: [0, 0.14, 0], do: [['call', 'them'], ['pose', 'com', k % 2 ? 'clap' : 'wave', [A + 1.2, 1.6]]] })),
            onDone: [['pose', 'com', 'cheer', [A + 1.6, 1.8]]] } },
        { goc: 't3.l3', focus: F(A + 3.3, 0.56, -0.1, 2.9, 0, 8), do: [['call', 'lai'], ...MAT, ['put', 'nghe', CUOI, [0, 88, 0], 0, 0], ['put', 'nghe', [A + 3.1, 0.05, 0.3], [0, 100, 0], 800, 0], ['delay', 800, ['put', 'nghe', NHA, [0, 58, 0], 900, 0]], ...buoc(8, 210), ...dau(30, 0, 0, 450, 1750), ['delay', 2400, ['show', 'nhai']], ...dau(4, 8, 0, 450, 2500), ['delay', 2400, ['put', 'nhai', [A + 3.895, 0.395, -0.285], [0, 58, 0], 0, 0]], ...nhai(7, 2900), ...duoi(6, 2500), ['delay', 500, ['walk', 'com', [A + 2.62, 0.06], [A + 3.3, 1.0], 0.9]], ['walk', 'bap', [A - 0.55, 0.1], [A + 1.5, 0.6], 1.4], ['fly', 'sao', [A + 2.2, 0.96, -0.6], [A + 3.2, 1.0]]] },
        { goc: 't3.l4', focus: F(A + 0.02, 0.62, -0.3, 1.75, 0, 8), do: [['show', 'nhai'], ['walk', 'bap', [A + 1.55, 0.2], [A + 2.2, 1.6], 1.5], ['glow', 'hat', 0.85, 900, 0], ['fx', 'hat'], ['emit', 'light', 'hat', { ms: 2200, rate: 6, area: [0.08, 0.06, 0.04] }], ['delay', 900, ['put', 'hat', { at: 'cotda', d: [0, 0.14, 0.02] }, [0, 0, 0], 900, 0.02]]] },
        { goc: 't3.l5', focus: F(A + 2.15, 0.78, 0.0, 2.8, -2, 6), do: [['pose', 'bap', 'gasp', [A + 1.8, 2.0], true], ['delay', 1300, ['pose', 'bap', 'holdShow', [A + 2.0, 1.8], true]], ['pose', 'com', 'idle', [A + 2.1, 1.4]], ...nhai(6, 200)] },
        { goc: 't3.l6', focus: F(A + 2.15, 0.74, -0.1, 3.0, 2, 6), do: [['pose', 'sao', 'cheer', [A + 2.0, 2.2], true], ['pose', 'bap', 'cheer', [A + 1.8, 2.0]], ['pose', 'com', 'cheer', [A + 2.4, 2.0]], ['put', 'hat', { at: 'com', d: [-0.02, -0.12, 0.26] }, [0, 0, 0], 1300, 0.45], ['delay', 1350, ['hold', 'com', 'hat']], ['delay', 1360, ['pose', 'com', 'holdShow', [A + 2.4, 2.0]]], ...nhai(5, 300)] },
      ] },
    { zone: 'b', light: 'golden', title: 'Nói nhẹ nhàng',
      camera: { target: [B + 0.05, 1.18, -1.6], yaw: 0, pitch: 5, dist: 5.4, fov: 41 }, close: { target: [B - 0.2, 0.88, -1.4], yaw: 0, pitch: 6, dist: 3.3, fov: 41 }, travelMs: 5400,
      startActors: { baccu: { x: B + 0.55, z: -1.45, yaw: -20 }, com: { x: B - 0.42, z: -1.5, yaw: 18 }, bap: { x: B - 1.28, z: -1.2, yaw: 32 }, sao: { x: B + 1.75, y: 1.05, z: -1.95, yaw: -20 }, butlong: { x: B - 3.15, y: 0.92, z: -1.2, yaw: 20 } },
      setup: [...quay, ['hide', 'hat'], ['hide', 'nhai'], ...MAT, ['turn', 'nghe/dau', [0, 0, 0], 300], ['put', 'nghe', [A + 3.62, 0.004, -0.45], [0, 92, 0], 0, 0], ['put', 'nghe', [B - 3.1, 0.004, -0.55], [0, 92, 0], 4300, 0], ...buoc(20, 215), ['delay', 4350, ['put', 'nghe', NB, [0, 50, 0], 700, 0]]],
      cham: [{ goc: 't4.c1', at: 'baccu', d: [0, 0.62, 0], tu: 0 }, { goc: 't4.c2', at: 'bap', d: [0, 0.5, 0], tu: 1 }],
      beats: [
        { goc: 't4.l1', focus: F(B + 0.1, 0.78, -1.5, 3.25, -2, 5), do: [...quay, ['put', 'nghe', NB, [0, 50, 0], 700, 0], ['pose', 'baccu', 'holdShow', [B + 0.3, 1.4], true], ['delay', 1900, ['pose', 'baccu', 'pointAt', [B - 0.3, 0.6], true]], ['pose', 'com', 'idle', [B + 0.5, 0.1]], ['pose', 'bap', 'idle', [B - 0.2, 0.2]]] },
        { goc: 't4.l2', focus: F(B - 1.4, 0.62, -1.2, 2.8, 3, 7), do: [['pose', 'bap', 'gasp', [B - 1.5, 1.4], true], ['delay', 1700, ['pose', 'bap', 'holdShow', [B - 1.0, 1.6], true]], ...dau(28, 0, 0, 500, 300), ...dau(0, 20, 0, 500, 1900), ...nhai(4, 2300), ...duoi(6, 500)] },
        { goc: 't4.l3', focus: F(B + 0.25, 0.74, -1.5, 2.85, -4, 5), do: [['pose', 'baccu', 'pointAt', [B - 0.2, 0.9], true], ['delay', 1900, ['pose', 'baccu', 'clap', [B + 0.2, 1.4], true]], ['pose', 'com', 'idle', [B + 0.1, 0.8]]] },
        { goc: 't4.l4', focus: F(B - 0.45, 0.66, -1.4, 2.5, 2, 6), do: [['pose', 'com', 'holdShow', [B - 0.4, 1.6], true], ['delay', 1700, ['pose', 'com', 'clap', [B - 0.6, 1.6], true]], ['pose', 'bap', 'idle', [B - 0.7, 0.8]], ['fly', 'sao', [B + 2.45, 1.1, -1.95], [B + 1.0, 1.4]]] },
        { goc: 't4.l5', focus: F(B + 1.3, 0.84, -1.45, 2.85, -4, 5), do: [['fly', 'sao', [B + 1.75, 1.05, -1.95], [B + 1.2, 1.6]], ['delay', 500, ['pose', 'sao', 'cheer', [B + 1.2, 1.6], true]], ['delay', 1200, ['pose', 'sao', 'wave', [B + 1.0, 1.8], true]], ['pose', 'baccu', 'clap', [B + 0.6, 1.4]]] },
        { goc: 't4.l6', focus: F(B - 1.35, 0.64, -1.2, 2.7, 3, 7), do: [['pose', 'bap', 'cheer', [B - 1.2, 1.8], true], ['delay', 1200, ['pose', 'bap', 'holdShow', [B - 1.7, 1.2], true]], ...dau(-4, 30, 0, 500, 700), ...nhai(3, 1300), ['delay', 900, ['emit', 'hearts', { at: 'nghe', d: [0.1, 0.7, 0] }, { n: 5, area: [0.12, 0.05, 0.03] }]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, camera: { target: [C + 0.9, 1.16, -0.9], pitch: 3.5, dist: 5.5 }, ban: { bap: { x: -1.78, z: -1.18, yaw: 35 } }, sao: { x: -2.05, y: 1.0, z: -2.1 } }),
  ],
};
