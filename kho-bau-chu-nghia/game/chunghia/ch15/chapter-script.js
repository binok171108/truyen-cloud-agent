// Chương 15 · Đứng Núi Này Trông Núi Nọ.  a: cây cổ thụ công viên (x -12) · b: góc đồ chơi trong sân chơi (x 0) · c: sân khấu ngoài trời nhỏ (x 12)
import { trang5, dov5, noi } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12;
const F = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
// ——— chú khỉ: K = chỗ trên gốc chuối, T = trên gốc táo; nải chuối ôm trước bụng hoặc nằm trên gốc cây
const K = [A - 1.15, 0.34, -1.52], T = [A + 2.16, 0.34, -1.76], TAO = [A + 2.43, 0.995, -1.74], RAC = [A - 0.12, 0, -1.95], HAT = [A + 0.15, 0.075, -1.72];
const om = (p, yaw = 0, d = 0.15, y = 0.24) => [p[0] + Math.sin(yaw * Math.PI / 180) * d, p[1] + y, p[2] + Math.cos(yaw * Math.PI / 180) * d];
const NAM = [A - 0.74, 0.375, -1.56], NAMR = [-82, 0, 8];
const nam = (ms = 0, t = 0) => ['delay', t, ['put', 'chuoi', NAM, NAMR, ms, 0.05]];
const dung = (p, yaw = 0, ms = 0) => ['put', 'khi1', p, [0, yaw, 0], ms, 0];
const nhay = (pts, t0 = 0, ms = 300, mang) => pts.flatMap((p, i) => { const q = i ? pts[i - 1] : null, yaw = p[3] ?? 0, t = t0 + i * (ms + 40), arc = 0.13; return [['delay', t, ['put', 'khi1', p.slice(0, 3), [0, yaw, 0], ms, arc]], ...(mang ? [['delay', t, ['put', mang, om(p, yaw), [0, yaw, 0], ms, arc]]] : [])]; });
const S = (x, z = -1.58, yaw = 0, y = 0) => [A + x, y, z, yaw];
const tay = (l, r, ms = 220, t = 0) => [['delay', t, ['turn', 'khi1/tayL', l, ms]], ['delay', t, ['turn', 'khi1/tayR', r, ms]]];
const BUONG = tay([0, 0, 0], [0, 0, 0], 0), chop = (t = 700) => [['delay', t, ['size', 'khi1/eyes', [1, 0.12, 1], 90, 1]], ['delay', t + 130, ['size', 'khi1/eyes', 1, 110, [1, 0.12, 1]]]];
const nhin = (gs, ms = 420, t0 = 0) => gs.map((g, i) => ['delay', t0 + i * ms, ['turn', 'khi1/dau', [0, g, 0], ms * 0.6]]);
const dua = (t = 0) => [['delay', t, ['turn', 'tao', [0, 0, 14], 220]], ['delay', t + 240, ['turn', 'tao', [0, 0, -11], 340, [0, 0, 14]]], ['delay', t + 600, ['turn', 'tao', [0, 0, 6], 300, [0, 0, -11]]], ['delay', t + 920, ['turn', 'tao', [0, 0, 0], 260, [0, 0, 6]]]];
// ——— bảng ba bước
const BX = A + 0.82, BZ = -2.25, oO = (k) => [BX - 0.41 + 0.41 * k, 1.0, BZ + 0.056], oKe = (k) => [BX - 0.41 + 0.41 * k, 0.659, BZ + 0.09], KE = { buoc2: 0, buoc1: 1, buoc3: 2 };
const xepXong = [1, 2, 3].flatMap((n) => [['show', `buoc${n}`], ['size', `buoc${n}`, 1, 0], ['put', `buoc${n}`, oO(n - 1), [0, 0, 0], 0, 0]]);
const hetChuoi = [1, 2, 3, 4].map((n) => ['hide', `chuoi/q${n}`]).concat([['hide', 'chuoi']]);
const TRONGHOP = { at: 'hop', d: [0.195, 0.24, -0.02] }, BONG = { at: 'hop', d: [-0.27, 0.37, 0.06] };
const lan = (n, t0 = 0) => Array.from({ length: n }, (_, i) => [['delay', t0 + i * 760, ['put', 'xe', [B + 0.10, 0.022, -1.02], [0, 0, 0], 340, 0]], ['delay', t0 + i * 760 + 370, ['put', 'xe', [B - 0.06, 0.022, -1.02], [0, 0, 0], 340, 0]], ...['banhT', 'banhS'].flatMap((b) => [['delay', t0 + i * 760, ['turn', `xe/${b}`, [0, 0, -190], 340, [0, 0, 0]]], ['delay', t0 + i * 760 + 370, ['turn', `xe/${b}`, [0, 0, 0], 340, [0, 0, -190]]]])]).flat();
export const CHAPTER_SCRIPT = {
  n: 15, id: 'chunghia-ch15', v: 1, icon: '🐒',
  cast: ['ngo', 'mot', 'na'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    khi1: { model: 'khi', zone: 'a', at: K, scale: 1.55 },
    chuoi: { zone: 'a', at: om(K), scale: 1.3 },
    vo: { zone: 'a', at: om(K), hidden: true, scale: 1.15 },
    tao: { zone: 'a', at: TAO },
    thung: { zone: 'a', at: RAC },
    ...Object.fromEntries(Object.entries(KE).map(([n, k]) => [n, { zone: 'a', at: oKe(k), rot: [-5, 0, 0], hidden: true }])),
    hat: { at: HAT, rot: [0, 0, -14], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    hop: { zone: 'b', at: 'hop' },
    xe: { zone: 'b', at: [B - 0.06, 0.022, -1.02], scale: 1.2 },
    bong: { zone: 'b', at: BONG, rot: [20, 30, 0], hold: { socket: 'FRONT', offset: [0, 0.02, 0.24] } },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'day', title: 'Cây to, chú khỉ và chuối',
      camera: { target: [A + 0.1, 1.14, -1.1], yaw: 0, pitch: 4, dist: 5.1, fov: 41 }, close: { target: [A - 1.0, 0.72, -1.3], yaw: 0, pitch: 6, dist: 2.9, fov: 41 },
      startActors: { com: { x: A - 2.52, z: -1.22, yaw: 35 }, ngo: { x: A - 1.83, z: -1.32, yaw: 50 }, mot: { x: A - 0.06, z: -1.12, yaw: -20 }, sao: { x: A + 0.45, y: 1.4, z: -1.45, yaw: -15 }, butlong: { x: A + 1.45, y: 1.12, z: -1.35, yaw: -20 } },
      cham: [{ goc: 't1.c1', at: 'ngo', d: [0, 0.42, 0], tu: 1 }, { goc: 't1.c2', at: 'mot', d: [0, 0.26, 0], tu: 1 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A - 1.3, 3.5, -1.9], [0, 0, 0], 0, 0], ['delay', 350, ['put', 'hat', [A - 0.7, 2.25, -1.85], [0, 0, 60], 900, 0.05]], ['delay', 1250, ['emit', 'leaves', [A - 0.7, 2.2, -1.9], { n: 7 }]], ['delay', 1260, ['put', 'hat', HAT, [0, 0, -14], 1300, 0.45]], ['delay', 350, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 13, area: [0.05, 0.05, 0.05] }]], ['delay', 2600, ['fx', HAT]], ['pose', 'com', 'gasp', [A - 1.2, 0.2]], ['pose', 'ngo', 'pointAt', [A - 0.6, 0.2]], ...nhin([0, 25, 0], 1000, 900), ...chop(500)] },
        { goc: 't1.l2', focus: F(A - 1.0, 0.55, -1.45, 2.15, 0, 7), do: [dung(K), ['put', 'chuoi', om(K), [0, 0, 0], 0, 0], ...[0, 1, 2].flatMap((i) => [['delay', 300 + i * 620, ['put', 'chuoi', om(K, 0, 0.16, 0.28), [0, 0, 7], 280, 0]], ['delay', 600 + i * 620, ['put', 'chuoi', om(K), [0, 0, -4], 280, 0]]]), ['delay', 2200, ['put', 'chuoi', om(K), [0, 0, 0], 200, 0]], ...nhin([12, -12, 0], 600, 300), ...chop(900), ['pose', 'ngo', 'idle', [A - 1.0, 0.3]]] },
        { goc: 't1.l3', focus: F(A - 1.42, 0.56, -1.3, 2.15, 3, 6), do: [['pose', 'ngo', 'cheer', [A - 1.0, 1.0], true], ['delay', 1300, ['pose', 'ngo', 'pointAt', [A - 0.9, 0.2], true]], ...noi('khi1', 3, 220), ...nhin([-22], 300)] },
        { goc: 't1.l4', focus: F(A - 0.42, 0.52, -1.3, 2.05, 0, 6), do: [['pose', 'mot', 'idle', [A - 0.6, 0.2]], ['delay', 900, ['pose', 'mot', 'pointAt', [A + 1.1, 0.0]]], ...nhin([20, 42], 700, 500), ['pose', 'ngo', 'idle', [A - 1.0, 0.3]]] },
        { goc: 't1.l5', focus: F(A - 0.40, 0.44, -1.25, 1.85, 0, 7), do: [['pose', 'mot', 'gasp', [A - 0.35, 1.2], true], ['delay', 1300, ['pose', 'mot', 'pointAt', [A + 1.1, 0.4], true]], ...nhin([26, -8, 34], 700, 200), ...chop(1500)] },
        { goc: 't1.l6', focus: F(A - 1.85, 0.72, -1.35, 2.4, 3, 6), do: [['pose', 'com', 'holdShow', [A - 1.6, 1.4], true], ['delay', 1300, ['pose', 'com', 'pointAt', [A - 1.0, 0.0], true]], ...nhin([-28], 350), ['pose', 'ngo', 'idle', [A - 0.9, 1.0]], ['pose', 'mot', 'idle', [A - 0.6, 0.6]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Chuối rồi lại táo',
      camera: { target: [A + 0.75, 0.98, -1.3], yaw: 0, pitch: 5, dist: 4.4, fov: 41 }, close: { target: [A + 0.75, 0.74, -1.3], yaw: 0, pitch: 7, dist: 3.4, fov: 41 }, travelMs: 2000,
      startActors: { com: { x: A - 1.85, z: -1.05, yaw: 40 }, ngo: { x: A - 0.22, z: -0.86, yaw: 25 }, mot: { x: A + 0.95, z: -0.90, yaw: 10 }, sao: { x: A - 1.62, y: 1.16, z: -1.95, yaw: 12 }, butlong: { x: A + 3.45, y: 1.0, z: -1.05, yaw: -30 } },
      setup: [['put', 'hat', HAT, [0, 0, -14], 0, 0], dung(K), ['put', 'chuoi', om(K), [0, 0, 0], 0, 0], ['turn', 'khi1/dau', [0, 0, 0], 0], ...BUONG, ['turn', 'tao', [0, 0, 0], 0]],
      cham: [{ goc: 't2.c1', at: 'tao', d: [0, -0.09, 0.05], tu: 1 }, { goc: 't2.c2', at: 'butlong', d: [0, 0.42, 0], tu: 1 }],
      beats: [
        { goc: 't2.l1', do: [nam(320, 250), ['turn', 'khi1/dau', [0, 0, 0], 200], ...nhay([S(-0.42, -1.56, 70), S(0.08, -1.56, 70), S(0.60, -1.56, 70), S(1.10, -1.58, 70), S(1.62, -1.66, 70), [...T, 12]], 650, 300), ...tay([0, 0, 150], [0, 0, -25], 260, 2750), ['face', 'ngo', [A + 1.4, 0.2]], ['delay', 1500, ['pose', 'ngo', 'gasp', [A + 1.4, 0.6]]], ['face', 'mot', [A + 1.6, 0.4]]] },
        { goc: 't2.l2', focus: F(A + 1.60, 0.56, -1.4, 2.5, 0, 7), do: [dung(T, 12), nam(), ...tay([0, 0, 158], [0, 0, -25], 0), ...dua(150), ['delay', 1700, ['pose', 'mot', 'pointAt', [A - 0.2, 0.3]]], ...tay([0, 0, 20], [0, 0, 0], 260, 2300), ['delay', 2300, dung(T, -60, 260)], ...nhay([S(1.72, -1.62, -70)], 2700, 320)] },
        { goc: 't2.l3', focus: F(A + 0.92, 0.42, -1.15, 1.85, 0, 8), do: [dung(S(1.72).slice(0, 3), -70), ...BUONG, ['pose', 'mot', 'pointAt', [A + 0.1, 0.6], true], ['delay', 1500, ['pose', 'mot', 'pointAt', [A + 1.9, 0.4], true]], ...nhay([S(1.25, -1.6, -70), S(0.72, -1.6, -70)], 200, 320), ['delay', 1650, dung(S(0.72, -1.6).slice(0, 3), 70, 200)], ...nhay([S(1.25, -1.6, 70)], 1900, 320)] },
        { goc: 't2.l4', focus: F(A + 0.14, 0.56, -1.15, 2.3, 0, 7), do: [...nhay([S(0.72, -1.6, -70), S(0.25, -1.6, -70), S(-0.25, -1.6, -70), S(0.05, -1.6, 70), S(0.52, -1.6, 70), S(0.98, -1.6, 70), S(0.72, -1.55, -70), S(0.36, -1.45, 0)], 0, 270), ['delay', 2600, ['emit', 'drops', { at: 'khi1', d: [0, 0.5, 0.08] }, { n: 4 }]], ...[0, 1, 2].flatMap((i) => [['delay', 2550 + i * 420, ['size', 'khi1/than', [1.04, 0.95, 1.04], 200, 1]], ['delay', 2760 + i * 420, ['size', 'khi1/than', 1, 200, [1.04, 0.95, 1.04]]]]), ['pose', 'ngo', 'pointAt', [A + 0.7, 0.0], true], ['delay', 1500, ['pose', 'ngo', 'gasp', [A + 0.05, 1.4], true]], ['pose', 'mot', 'idle', [A + 0.7, 0.5]]] },
        { goc: 't2.l5', focus: F(A + 0.95, 0.66, -1.2, 2.45, 0, 7), do: [['fly', 'butlong', [A + 1.55, 0.72, -1.15], [A + 1.1, 1.4], 2.4], dung(S(0.36, -1.45).slice(0, 3), 20), ['delay', 900, ['pose', 'butlong', 'pointAt', [A + 0.9, 0.6], true]], ['delay', 1900, ['pose', 'butlong', 'wave', [A + 1.1, 1.4], true]], ...nhin([20, -20, 25], 600, 200), ['pose', 'mot', 'gasp', [A + 1.2, 0.6]], ['face', 'ngo', [A + 0.6, 0.8]]] },
        { goc: 't2.l6', focus: F(A - 1.28, 0.74, -1.3, 2.5, 0, 6), do: [['turn', 'khi1/dau', [0, 0, 0], 200], ['pose', 'com', 'holdShow', [A - 1.3, 1.2], true], ['delay', 1500, ['pose', 'com', 'wave', [A - 1.2, 1.2], true]], ...nhay([S(-0.10, -1.56, -70), S(-0.48, -1.56, -70), [...K, 0]], 350, 320), ['delay', 1500, ['put', 'chuoi', om(K), [0, 0, 0], 380, 0.1]], ['face', 'ngo', [A - 0.9, 0.6]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Ba bước cho khỉ',
      camera: { target: [A + 0.62, 1.02, -1.4], yaw: 0, pitch: 4, dist: 4.5, fov: 41 }, close: { target: [A + 0.5, 0.74, -1.5], yaw: 0, pitch: 7, dist: 3.4, fov: 41 }, travelMs: 2200,
      startActors: { com: { x: A - 2.42, z: -1.15, yaw: 50 }, ngo: { x: A + 2.90, z: -1.10, yaw: -30 }, mot: { x: A + 3.55, z: -0.95, yaw: -30 }, sao: { x: A + 1.95, y: 1.0, z: -2.0, yaw: -22 }, butlong: { x: A + 4.32, y: 0.95, z: -1.75, yaw: -30 } },
      setup: [['put', 'hat', HAT, [0, 0, -14], 0, 0], dung(K), ['put', 'chuoi', om(K), [0, 0, 0], 0, 0], ...BUONG, ['turn', 'khi1/dau', [0, 0, 0], 0], ...Object.entries(KE).flatMap(([n, k]) => [['show', n], ['size', n, 1, 0], ['put', n, oKe(k), [-5, 0, 0], 0, 0]])],
      cham: [{ goc: 't3.c1', at: 'thung', d: [0, 0.2, 0.16], tu: 2, den: 4 }, { goc: 't3.c2', at: 'sao', d: [0, 0.3, 0], tu: 0, den: 3, pose: 'cheer' }],
      beats: [
        { goc: 't3.l1', do: [...Object.keys(KE).flatMap((n, i) => [['size', n, 0.05, 0], ['delay', 350 + i * 350, ['size', n, 1, 320, 0.05]], ['delay', 420 + i * 350, ['fx', { at: n, d: [0, 0, 0.05] }]]]), ...nhin([0, 38], 500, 200), ...chop(1600), ['pose', 'com', 'idle', [A + 0.2, 0.2]]] },
        { goc: 't3.l2', focus: F(A + 1.12, 0.92, -2.1, 2.3, 0, 5), do: [...Object.keys(KE).map((n) => ['size', n, 1, 0]), ['pose', 'sao', 'pointAt', [A + 1.1, -0.6], true], ['delay', 1300, ['pose', 'sao', 'wave', [A + 1.6, 1], true]]],
          interactive: { type: 'drag', goc: 't3.v1', focus: F(BX + 0.1, 0.89, -2.2, 2.15, 0, 5), items: [1, 2, 3].map((n) => ({ prop: `buoc${n}`, to: oO(n - 1), rot: [0, 0, 0], size: 70, goalSize: 66, snap: 40, do: [['emit', 'sparkle', { at: `buoc${n}`, d: [0, 0, 0.05] }, { n: 9, area: [0.1, 0.1, 0.02] }]] })),
            onDone: [...[1, 2, 3].map((n) => ['delay', n * 260, ['fx', { at: `buoc${n}`, d: [0, 0, 0.06] }]]), ['pose', 'sao', 'cheer', [A + 1.6, 1]]] } },
        { goc: 't3.l3', focus: F(A - 0.58, 0.60, -1.55, 2.1, 0, 7), do: [...xepXong, dung(K), ['turn', 'khi1/dau', [0, 0, 0], 0], ['show', 'chuoi'], ...[1, 2, 3, 4].map((n) => ['show', `chuoi/q${n}`]), ['put', 'chuoi', om(K, 0, 0.16, 0.30), [0, 0, 0], 250, 0], ...noi('khi1', 5, 190), ...[4, 1, 3, 2].map((n, i) => ['delay', 450 + i * 430, ['hide', `chuoi/q${n}`]]), ['delay', 1800, ['hide', 'chuoi']], ['delay', 1800, ['put', 'vo', om(K, 0, 0.16, 0.19), [0, 0, 0], 0, 0]], ['delay', 1810, ['show', 'vo']],
          ...nhay([S(-0.45, -1.42, 28)], 2150, 380, 'vo'), ['delay', 2250, ['turn', 'thung/nap', [-82, 0, 0], 300]], ['delay', 2750, ['put', 'vo', [RAC[0], 0.44, RAC[2] + 0.02], [0, 40, 25], 420, 0.22]], ['delay', 3180, ['put', 'vo', [RAC[0], 0.12, RAC[2]], [0, 60, 0], 220, 0]], ['delay', 3420, ['hide', 'vo']], ['delay', 3550, ['turn', 'thung/nap', [0, 0, 0], 260, [-82, 0, 0]]], ...tay([0, 0, 120], [0, 0, -120], 220, 3700), ...tay([0, 0, 0], [0, 0, 0], 260, 4500), ['pose', 'com', 'clap', [A - 0.7, 0.2]]] },
        { goc: 't3.l4', focus: F(A + 1.95, 0.70, -1.6, 2.5, 0, 6), do: [...hetChuoi, ['hide', 'vo'], ['turn', 'thung/nap', [0, 0, 0], 0], ...BUONG, ...nhay([S(0.5, -1.6, 70), S(1.05, -1.6, 70), S(1.62, -1.68, 70), [...T, 10]], 0, 300), ...tay([0, 0, 155], [0, 0, -25], 240, 1420), ...dua(1700).slice(0, 2), ['delay', 2250, ['put', 'tao', [A + 2.16, 0.70, -1.56], [0, 0, 0], 380, 0.05]], ...tay([-20, 0, 0], [-20, 0, 0], 300, 2300), ['delay', 2650, ['fx', [A + 2.16, 0.62, -1.50]]], ['pose', 'ngo', 'gasp', [A + 2.35, 0.2]]] },
        { goc: 't3.l5', focus: F(A + 2.36, 0.54, -1.4, 2.1, 0, 7), do: [dung(T, 10), ...tay([-20, 0, 0], [-20, 0, 0], 0), ['put', 'tao', [A + 2.16, 0.70, -1.56], [0, 0, 0], 0, 0], ['walk', 'com', [A + 0.60, -1.30], [A + 0.2, -0.4], 1.9], ['pose', 'ngo', 'cheer', [A + 2.5, 1.2], true], ['delay', 1400, ['pose', 'ngo', 'clap', [A + 2.4, 1.0], true]], ...noi('khi1', 4, 230), ...chop(1200)] },
        { goc: 't3.l6', focus: F(A + 0.14, 0.52, -1.6, 2.0, 0, 9), do: [['pose', 'com', 'gasp', [A + 0.25, -0.6]], ['delay', 250, ['glow', 'hat', 0.85, 800, 0]], ['delay', 300, ['fx', 'hat']], ['delay', 300, ['emit', 'light', 'hat', { ms: 2200, rate: 6, area: [0.08, 0.06, 0.04] }]], ['delay', 1000, ['put', 'hat', [HAT[0], 0.24, HAT[2] + 0.05], [0, 0, 0], 900, 0.03]], ['delay', 2400, ['pose', 'com', 'cheer', [A + 0.5, 1.4]]], ['pose', 'ngo', 'idle', [A + 2.0, 1.0]]] },
      ] },
    { zone: 'b', light: 'golden', title: 'Cất rồi mới lấy món khác',
      camera: { target: [B + 0.2, 1.08, -1.4], yaw: 0, pitch: 5, dist: 5.0, fov: 41 }, close: { target: [B + 0.35, 0.72, -1.3], yaw: 0, pitch: 6, dist: 3.0, fov: 41 }, travelMs: 5200,
      startActors: { com: { x: B - 1.22, z: -1.18, yaw: 35 }, ngo: { x: B - 0.42, z: -1.42, yaw: 22 }, na: { x: B + 1.55, z: -1.52, yaw: -35 }, sao: { x: B - 1.88, y: 0.96, z: -1.42, yaw: 22 }, butlong: { x: B + 2.30, y: 0.80, z: -0.74, yaw: -25 } },
      setup: [['hide', 'hat'], ['show', 'bong'], ['put', 'xe', [B - 0.06, 0.022, -1.02], [0, 0, 0], 0, 0], ['put', 'bong', BONG, [20, 30, 0], 0, 0]],
      cham: [{ goc: 't4.c1', at: 'butlong', d: [0, 0.42, 0], tu: 0, den: 1 }, { goc: 't4.c2', at: 'ngo', d: [0, 0.42, 0], tu: 3 }],
      beats: [
        { goc: 't4.l1', do: [...lan(3), ['pose', 'ngo', 'bendPull', [B - 0.1, 0.2], true], ['delay', 2300, ['pose', 'ngo', 'pointAt', [B + 0.35, -0.9], true]], ['pose', 'com', 'idle', [B - 0.7, 0.6]], ['pose', 'na', 'idle', [B + 0.6, 0.4]]] },
        { goc: 't4.l2', focus: F(B + 0.92, 0.70, -1.35, 2.4, 0, 6), do: [['pose', 'na', 'pointAt', [B + 0.7, -0.4], true], ['delay', 1700, ['pose', 'na', 'holdShow', [B + 1.0, 1.2], true]], ['pose', 'ngo', 'idle', 'na']] },
        { goc: 't4.l3', focus: F(B - 0.30, 0.70, -1.3, 2.6, 0, 6), do: [['pose', 'com', 'holdShow', [B - 0.4, 1.4], true], ['delay', 1200, ['pose', 'com', 'pointAt', [B + 0.2, -0.4], true]], ['pose', 'ngo', 'clap', [B - 0.1, 1.0]]],
          interactive: { type: 'drag', hint: '🚚 Kéo xe vào hộp đồ chơi!', focus: F(B + 0.25, 0.50, -1.35, 2.5, 0, 9), items: [{ prop: 'xe', to: TRONGHOP, rot: [0, 0, 6], size: 96, goalSize: 92, snap: 60, grab: [0, 0.09, 0] }], doneText: '🧸 Xe đã vào hộp!', onDone: [['fx', { at: 'hop', d: [0.2, 0.5, 0.1] }], ['pose', 'ngo', 'cheer', [B + 0.0, 1.4]], ['pose', 'na', 'clap', [B + 1.1, 1.2]]] } },
        { goc: 't4.l4', focus: F(B + 0.12, 0.62, -1.35, 2.2, 0, 6), do: [['put', 'xe', TRONGHOP, [0, 0, 6], 0, 0], ['pose', 'ngo', 'cheer', [B - 0.1, 1.4], true], ['delay', 1100, ['pose', 'ngo', 'reachTouch', [B + 0.3, -1.2], true]], ['delay', 1300, ['put', 'bong', { at: 'ngo', d: [0.09, -0.03, 0.22] }, [20, 30, 0], 650, 0.3]], ['delay', 1960, ['hold', 'ngo', 'bong']], ['delay', 1960, ['pose', 'ngo', 'holdShow', [B + 0.0, 1.4], true]]] },
        { goc: 't4.l5', focus: F(B + 1.95, 0.84, -1.2, 2.2, 0, 11), do: [['hold', 'ngo', 'bong'], ['pose', 'butlong', 'pointAt', [B + 1.4, 0.4], true], ['delay', 1900, ['pose', 'butlong', 'wave', [B + 1.9, 1.4], true]], ['pose', 'na', 'idle', [B + 1.9, 0.6]]] },
        { goc: 't4.l6', focus: F(B - 1.28, 0.74, -1.3, 2.3, 0, 10), do: [['pose', 'sao', 'cheer', [B - 1.5, 1.4], true], ['delay', 1300, ['pose', 'sao', 'wave', [B - 1.4, 1.4], true]], ['pose', 'com', 'cheer', [B - 1.0, 1.4]], ['pose', 'ngo', 'holdShow', [B - 0.3, 1.4]], ['delay', 2000, ['drop', 'ngo']], ['delay', 2020, ['put', 'bong', BONG, [20, 30, 0], 700, 0.35]], ['delay', 2750, ['pose', 'ngo', 'clap', [B - 0.3, 1.4]]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { ngo: { x: -1.78, z: -1.12, yaw: 35 } }, sao: { x: -2.15, y: 1.2, z: -1.4 }, setup: [['drop', 'ngo'], ['hide', 'bong']] }),
  ],
};
