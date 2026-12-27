// Chương 6 · Một Cây Làm Chẳng Nên Non.  a: gốc sồi vàng, thảm dã ngoại, gò kiến (x -12) · b: phòng đồ chơi của Ngô (x 0) · c: hốc cây cổ thụ có đèn nấm (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, HAT = { at: 're', d: [0, 0.09, 0.02] }, F = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const N5 = [1, 2, 3, 4, 5], ZK = -0.93, XB = A + 0.62, DI = 0.95, CO = 1.2;      // hàng kiến, tâm bánh, quãng bánh lăn, cỡ kiến
const KEO = [XB + 0.325, 0.014, ZK], DAY = [XB - 0.325, 0.016, ZK], DON = [A + 2.06, 0.01, ZK + 0.03];      // chỗ chú kiến đội mũ: kéo, đẩy, đứng đón
const cho = (n) => [XB - 0.33 - 0.255 * (n - 1), 0.022, ZK + (n % 2 ? 0 : 0.05)], cua = (n, z = 0) => ({ at: `cua${n}`, d: [0, 0, z] });
// chân kiến bước tại chỗ n nhịp
const buoc = (id, n = 4, ms = 130, t0 = 0) => Array.from({ length: n }, (_, i) => [['delay', t0 + i * ms * 2, ['turn', `${id}/chanL`, [14, 0, 0], ms, [-14, 0, 0]]], ['delay', t0 + i * ms * 2, ['turn', `${id}/chanR`, [-14, 0, 0], ms, [14, 0, 0]]], ['delay', t0 + i * ms * 2 + ms, ['turn', `${id}/chanL`, [i === n - 1 ? 0 : -14, 0, 0], ms, [14, 0, 0]]], ['delay', t0 + i * ms * 2 + ms, ['turn', `${id}/chanR`, [i === n - 1 ? 0 : 14, 0, 0], ms, [-14, 0, 0]]]]).flat();
// ghì bánh: người lắc tới lui, bánh chỉ rung nhẹ
const ghi = (n, ms = 520, t0 = 0, dau = -1) => [...Array.from({ length: n }, (_, i) => [['delay', t0 + i * ms, ['move', 'kien0/root', [0, 0, 0.022 * dau], ms * 0.42, [0, 0, 0]]], ['delay', t0 + i * ms, ['turn', 'banh/cuon', [0, 0, 2.2], ms * 0.42, [0, 0, 0]]], ['delay', t0 + i * ms + ms * 0.5, ['move', 'kien0/root', [0, 0, 0], ms * 0.42, [0, 0, 0.022 * dau]]], ['delay', t0 + i * ms + ms * 0.5, ['turn', 'banh/cuon', [0, 0, 0], ms * 0.42, [0, 0, 2.2]]]]).flat(), ...buoc('kien0', n * 2, ms / 4, t0)];
const vay = (id, n = 3, t0 = 0) => Array.from({ length: n }, (_, i) => [['delay', t0 + i * 320, ['turn', `${id}/dau`, [0, 0, 13], 150, [0, 0, -13]]], ['delay', t0 + i * 320 + 160, ['turn', `${id}/dau`, [0, 0, i === n - 1 ? 0 : -13], 150, [0, 0, 13]]]]).flat();
const nhun = (id, n = 3, t0 = 0) => Array.from({ length: n }, (_, i) => [['delay', t0 + i * 380, ['move', `${id}/root`, [0, 0.05, 0], 180, [0, 0, 0]]], ['delay', t0 + i * 380 + 190, ['move', `${id}/root`, [0, 0, 0], 180, [0, 0.05, 0]]]]).flat();
const LAN = (k) => [['move', 'banh/cuon', [DI * k, 0, 0], 0], ['turn', 'banh/cuon', [0, 0, -279 * k], 0], ...N5.map((n) => ['move', `kien${n}/root`, [0, 0, DI / CO * k], 0])];      // bánh đã lăn được k phần
const rung = (n) => [['turn', `co${n}`, [0, 0, 13], 150, [0, 0, 0]], ['delay', 160, ['turn', `co${n}`, [0, 0, -11], 220, [0, 0, 13]]], ['delay', 390, ['turn', `co${n}`, [0, 0, 0], 260, [0, 0, -11]]], ['emit', 'leaves', { at: `co${n}`, d: [0, 0.2, 0] }, { n: 7, area: [0.1, 0.05, 0.05] }], ['emit', 'notes', { at: `co${n}`, d: [0, 0.25, 0] }, { n: 2 }]];
const xepHang = (yaw = 50, dx = 0) => [['put', 'banh', [XB + dx, 0.012, ZK], [0, 0, 0], 0, 0], ...LAN(0), ...N5.flatMap((n) => [['show', `kien${n}`], ['put', `kien${n}`, [cho(n)[0] + dx, cho(n)[1], cho(n)[2]], [0, yaw, 0], 0, 0]])];      // dx = quãng bánh và cả hàng đã đi
// phòng của Ngô: chỗ vương vãi và chỗ gọn của từng món
const SAN = { trong: [[B + 0.02, 0.17, -1.02], [0, 20, 90]], bong: [[B + 0.42, 0.07, -1.32], [20, 40, 30]], maybay: [[B + 0.72, 0.07, -0.98], [0, 215, 0]], tho: [[B + 1.12, 0.14, -1.18], [-82, 24, 0]], khoi: [[B - 0.66, 0.07, -0.98], [0, 0, 0]] };
const GON = { trong: [{ at: 'ke', d: [-0.41, 0, 0] }, [0, 20, 0]], khoi: [{ at: 'ke', d: [-0.08, 0, 0.03] }, [0, 0, 0]], maybay: [{ at: 'ke', d: [0.34, 0, 0.02] }, [0, -28, 0]], bong: [{ at: 'ruong', d: [-0.24, 0.02, 0] }, [20, 40, 10]], tho: [{ at: 'ruong', d: [0.07, 0.0, 0.0] }, [0, 0, 0]] };
const DO = Object.keys(SAN), XEGON = [{ at: 'ruong', d: [0.30, 0.02, -0.01] }, [-14, -90, 0]];
const daGon = [...DO.map((k) => ['put', k, ...GON[k], 0, 0]), ['hide', 'khoi/vung'], ['show', 'khoi/xep'], ['put', 'xe', ...XEGON, 0, 0]];
let dem = 0;
export const CHAPTER_SCRIPT = {
  n: 6, id: 'chunghia-ch06', v: 1, icon: '🐜',
  cast: ['khoai', 'ngo'],
  calls: {
    khong() { dem = 0; },
    // chạm bạn kiến nào cũng được: bạn thứ n nói câu thứ n và nhảy vào chỗ thứ n trong hàng
    goi({ now, run, later }, k) {
      if (now) return; const n = Math.min(5, ++dem), id = `kien${k}`, l = CHAPTER_SCRIPT.line(`t3.c${n}`), p = document.querySelector('.kb-panel');
      import('../shared/tts.js').then((m) => m.say(l)); if (p) { p.querySelector('.sort-prompt').textContent = l.text; const w = p.querySelector('.kb-who'); if (w) w.textContent = l.speaker; }
      run(['fx', { at: id, d: [0, 0.2, 0.05] }]); run(['hop', id, [A + 2.42 - 0.05 * n, 0.01, -0.70], 1, 480, [0, -90, 0], 0.18]);
      later(520, () => run(['hop', id, [cho(n)[0], 0.02, -0.62], 5, 1250, [0, -90, 0], 0.11])); later(1800, () => run(['hop', id, cho(n), 1, 300, [0, 50, 0], 0.08]));
      for (const c of buoc(id, 6, 130)) run(c); run(['pose', l.voice, 'cheer', [A + 1.6, 1.6], true]);
    },
  },
  props: {
    ...dov5(SACH, { zone: 'c' }),
    hat: { at: HAT, rot: [0, 0, -14], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    banh: { zone: 'a', at: [XB, 0.012, ZK] },
    kien0: { model: 'kien', zone: 'a', at: KEO, rot: [0, -90, 0], scale: 1.1 }, mu: { zone: 'a', at: [A, 0, 0] },
    ...Object.fromEntries(N5.map((n) => [`kien${n}`, { model: 'kien', zone: 'a', at: cua(n, -0.34), rot: [0, 0, 0], scale: CO, hidden: true }])),
    ...Object.fromEntries([1, 2, 3].map((n) => [`co${n}`, { model: 'co', zone: 'a', at: [A + 0.70 + 0.37 * n, 0, -1.42 + 0.05 * (n % 2)], rot: [0, n * 70, 0] }])),
    xe: { zone: 'b', at: [B - 0.42, 0.068, -1.38], rot: [0, 28, 0], hold: { socket: 'FRONT', offset: [0, -0.02, 0.2] } },
    ...Object.fromEntries(DO.map((k) => [k, { zone: 'b', at: SAN[k][0], rot: SAN[k][1], ...(k === 'khoi' ? { off: ['xep'] } : {}) }])),
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'morning', title: 'Gốc cây lớn, chiếc bánh',
      camera: { target: [A + 0.1, 1.12, -1.1], yaw: 0, pitch: 5, dist: 5.6, fov: 41 }, close: F(A - 0.2, 0.66, -1.2, 2.7),
      startActors: { khoai: { x: A - 1.03, z: -2.05, yaw: 8 }, com: { x: A + 0.30, z: -1.86, yaw: 10 }, sao: { x: A + 1.05, y: 1.95, z: -2.0, yaw: -5 }, butlong: { x: A + 1.7, y: 2.0, z: -2.95, yaw: -15 } },
      setup: [['attach', 'mu', 'kien0/dau', [0, 0.060, 0.020], [-6, 0, 0]], ['put', 'kien0', KEO, [0, -90, 0], 0, 0]],
      cham: [{ goc: 't1.c1', at: 'banh', d: [0, 0.58, 0], tu: 0 }, { goc: 't1.c2', at: 'khoai', d: [0, 0.42, 0], tu: 2 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A + 0.6, 3.6, -2.6], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', HAT, [0, 0, -14], 2300, 0.4]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', HAT]], ['emit', 'leaves', [A - 1.6, 2.7, -2.4], { ms: 5200, rate: 3, area: [1.6, 0.2, 0.5] }], ['pose', 'com', 'pointAt', [A - 1.5, -1.3]], ['pose', 'khoai', 'idle', [A - 1.0, 1.0]]] },
        { goc: 't1.l2', focus: F(A - 0.55, 0.50, -1.3, 2.5, 0, 8), do: [['pose', 'khoai', 'holdShow', [A - 0.9, 1.0]], ['delay', 1500, ['pose', 'khoai', 'cheer', [A - 0.7, 1.0]]], ['face', 'com', [A + 0.4, 1.0]], ['emit', 'hearts', { at: 'banh', d: [0, 0.45, 0] }, { ms: 2600, rate: 3, area: [0.12, 0.05, 0.05] }]] },
        { goc: 't1.l3', focus: F(A - 0.20, 0.40, -1.2, 2.45, 0, 9), do: [['pose', 'khoai', 'gasp', [A - 0.3, 0.8], true], ['delay', 1200, ['pose', 'khoai', 'pointAt', [A - 0.1, 0.0], true]], ...ghi(6), ['pose', 'com', 'gasp', [A + 0.55, 0.4]]] },
        { goc: 't1.l4', focus: F(A + 0.76, 0.38, -1.0, 1.65, 0, 9), do: [...ghi(7), ['pose', 'com', 'inspectGlasses', [A + 0.55, 0.4]]] },
        { goc: 't1.l5', focus: F(A + 0.95, 0.36, -1.1, 2.0, 0, 9), do: [['fly', 'sao', [A + 1.44, 0.68, -1.25], [A + 1.0, 0.8], 2.6], ['delay', 900, ['pose', 'sao', 'pointAt', [A + 0.8, 0.4], true]], ...ghi(6), ['pose', 'com', 'idle', [A + 0.6, 0.5]]] },
        { goc: 't1.l6', focus: F(A + 0.66, 0.38, -1.2, 2.2, 0, 9), do: [['pose', 'com', 'cheer', [A + 0.6, 1.4], true], ['delay', 1200, ['pose', 'com', 'pointAt', [A + 0.75, 0.2], true]], ...ghi(4)] },
      ] },
    { zone: 'a', light: 'day', title: 'Một mình khó quá',
      camera: { target: [A + 0.55, 0.92, -1.2], yaw: 0, pitch: 6, dist: 4.1, fov: 41 }, close: F(A + 0.4, 0.62, -1.2, 2.5), travelMs: 1600,
      startActors: { khoai: { x: A - 1.03, z: -2.05, yaw: 8 }, com: { x: A + 0.30, z: -1.86, yaw: 10 }, sao: { x: A + 1.25, y: 1.95, z: -1.9, yaw: -5 }, butlong: { x: A + 1.7, y: 2.0, z: -2.95, yaw: -15 } },
      setup: [['attach', 'mu', 'kien0/dau', [0, 0.060, 0.020], [-6, 0, 0]], ['put', 'hat', HAT, [0, 0, -14], 0, 0], ['put', 'kien0', KEO, [0, -90, 0], 0, 0]],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 2 }, { goc: 't2.c2', at: 'khoai', d: [0, 0.42, 0], tu: 0 }],
      beats: [
        { goc: 't2.l1', focus: F(A + 0.5, 0.42, -1.0, 1.8, 0, 9), do: [['hop', 'kien0', [XB, 0.014, -0.60], 2, 620, [0, -90, 0], 0.08], ['delay', 660, ['hop', 'kien0', DAY, 2, 620, [0, 90, 0], 0.08]], ...ghi(5, 520, 1500, 1), ['pose', 'com', 'inspectGlasses', [A + 0.45, 0.4]]] },
        { goc: 't2.l2', focus: F(A - 0.38, 0.40, -1.25, 2.4, 0, 9), do: [['put', 'kien0', DAY, [0, 90, 0], 0, 0], ['pose', 'khoai', 'holdShow', [A - 0.7, 1.0], true], ['delay', 1500, ['pose', 'khoai', 'pointAt', [A - 0.3, 0.0], true]], ...ghi(5, 520, 0, 1), ['pose', 'com', 'idle', [A + 0.1, 0.8]]] },
        { goc: 't2.l3', focus: F(A + 1.05, 0.50, -1.3, 2.5, 0, 8), do: [['fly', 'butlong', [A + 1.88, 0.72, -1.22], [A + 1.3, 1.2], 2.6], ['delay', 1000, ['pose', 'butlong', 'pointAt', [A + 1.2, 0.8], true]], ['delay', 2400, ['pose', 'butlong', 'cheer', [A + 1.3, 1.4], true]], ['pose', 'com', 'idle', [A + 1.0, 0.4]], ['pose', 'khoai', 'idle', [A + 0.4, 0.6]]] },
        { goc: 't2.l4', focus: F(A - 0.38, 0.40, -1.25, 2.4, 0, 9), do: [['pose', 'khoai', 'cheer', [A - 0.7, 1.0], true], ['delay', 1000, ['pose', 'khoai', 'wave', [A - 0.6, 1.0], true]], ...vay('kien0', 4), ['fly', 'butlong', [A + 1.7, 2.0, -2.95], null, 1.9]] },
        { goc: 't2.l5', focus: F(A + 1.2, 0.50, -1.3, 2.45, 0, 8), do: [['fly', 'sao', [A + 1.74, 0.86, -1.35], [A + 1.4, 1.2], 2.4], ['delay', 500, ['pose', 'sao', 'pointAt', [A + 1.35, 0.4], true]], ...[1, 2, 3].flatMap((n) => [['delay', 900 + n * 350, ['turn', `co${n}`, [0, 0, 7], 200, [0, 0, 0]]], ['delay', 1110 + n * 350, ['turn', `co${n}`, [0, 0, 0], 260, [0, 0, 7]]]])] },
        { goc: 't2.l6', focus: F(A + 1.05, 0.46, -1.3, 2.4, 0, 9), do: [['pose', 'com', 'cheer', [A + 0.7, 1.3], true], ['delay', 1100, ['pose', 'com', 'pointAt', [A + 1.2, 0.0], true]]],
          interactive: { type: 'tap', hint: '🌿 Chạm bụi cỏ gọi bạn kiến!', focus: F(A + 1.15, 0.46, -1.3, 2.4, 0, 9), settleMs: 1000, doneText: '🐜 Các bạn kiến nghe rồi!', targets: [1, 2, 3].map((n) => ({ at: { at: `co${n}`, d: [0, 0.12, 0] }, size: 80, do: rung(n) })),
            onDone: [['pose', 'com', 'clap', [A + 1.0, 1.4]], ...N5.map((n) => ['emit', 'sparkle', cua(n, 0.06), { n: 5, area: [0.1, 0.1, 0.03] }])] } },
      ] },
    { zone: 'a', light: 'day', title: 'Gọi năm bạn kiến',
      camera: { target: [A + 1.55, 0.86, -1.3], yaw: 0, pitch: 6, dist: 4.0, fov: 41 }, close: F(A + 1.5, 0.6, -1.2, 2.6), travelMs: 1900,
      startActors: { khoai: { x: A - 0.12, z: -1.86, yaw: 25 }, com: { x: A + 0.66, z: -1.98, yaw: 25 }, sao: { x: A + 1.36, y: 1.95, z: -1.9, yaw: 5 }, butlong: { x: A + 1.7, y: 2.0, z: -2.95, yaw: -10 } },
      setup: [['attach', 'mu', 'kien0/dau', [0, 0.060, 0.020], [-6, 0, 0]], ['put', 'hat', HAT, [0, 0, -14], 0, 0], ['put', 'kien0', DAY, [0, 90, 0], 0, 0], ['put', 'banh', [XB, 0.012, ZK], [0, 0, 0], 0, 0], ...LAN(0)],
      cham: N5.map((n) => ({ goc: `t3.c${n}`, at: `cua${n}`, d: [0, 0.27, 0.05], tu: 0, den: 1 })),
      beats: [
        { goc: 't3.l1', focus: F(A + 2.55, 0.56, -1.4, 2.35, 0, 7), do: [['call', 'khong'], ['hop', 'kien0', [XB, 0.014, -0.58], 2, 500, [0, 90, 0], 0.08], ['delay', 520, ['hop', 'kien0', DON, 4, 1100, [0, 60, 0], 0.08]], ...N5.flatMap((n) => [['show', `kien${n}`], ['put', `kien${n}`, cua(n, -0.34), [0, 0, 0], 0, 0], ['delay', 150 + n * 300, ['put', `kien${n}`, cua(n, -0.12), [0, 0, 0], 420, 0]]]), ['pose', 'khoai', 'gasp', [A + 0.8, 0.6]], ['pose', 'com', 'pointAt', [A + 1.6, -0.6]]] },
        { goc: 't3.l2', focus: F(A + 2.30, 0.62, -1.3, 2.6, 0, 8), do: [['put', 'kien0', DON, [0, 20, 0], 0, 0], ...N5.flatMap((n) => [['show', `kien${n}`], ['put', `kien${n}`, cua(n, -0.01), [0, (n - 3) * 6, 0], 420, 0]]), ...N5.flatMap((n) => vay(`kien${n}`, 5, 500 + n * 130)), ['fly', 'sao', [A + 2.18, 0.76, -1.45], [A + 2.1, 0.8], 2.4], ['delay', 700, ['pose', 'sao', 'pointAt', [A + 2.3, 0.6], true]], ['pose', 'com', 'idle', [A + 1.4, 0.4]]],
          interactive: { type: 'tap', goc: 't3.v1', settleMs: 2600, focus: F(A + 2.15, 0.52, -1.2, 2.75, 0, 9), targets: [...N5.map((n) => ({ at: { at: `cua${n}`, d: [0, 0.12, 0.04] }, size: 74, do: [['call', 'goi', n]] })), { at: [A + 1.82, 0.16, -1.55], size: 48, sai: true, do: [['emit', 'dust', [A + 1.82, 0.2, -1.5], { n: 5 }]] }],
            onDone: [['pose', 'com', 'cheer', [A + 1.0, 1.4]], ['pose', 'khoai', 'cheer', [A + 0.4, 1.4]]] } },
        { goc: 't3.l3', focus: F(A - 0.02, 0.42, -1.0, 1.85, 0, 10), do: [...xepHang(50), ['fly', 'sao', [A + 1.36, 1.95, -1.9], null, 2.0], ['put', 'kien0', DON, [0, -60, 0], 0, 0], ...LAN(0), ...N5.flatMap((n) => nhun(`kien${n}`, 3, n * 170)), ['pose', 'khoai', 'clap', [A - 0.1, 1.2]], ['pose', 'com', 'clap', [A + 0.3, 1.2]]] },
        { goc: 't3.l4', focus: F(A + 0.7, 0.52, -1.0, 2.5, 0, 9), do: [...xepHang(90), ['put', 'kien0', DON, [0, -80, 0], 0, 0], ...LAN(0), ...vay('kien0', 6), ...N5.flatMap((n) => buoc(`kien${n}`, 5, 130, n * 60)), ['pose', 'com', 'pointAt', [A + 1.1, 0.0]], ['pose', 'khoai', 'cheer', [A + 0.3, 1.2]]],
          interactive: { type: 'swipe', hint: '🍰 Vuốt qua lại cho bánh lăn!', strokes: 8, at: { at: 'banh/cuon', d: [0, 0, 0] }, size: 160, focus: F(A + 0.75, 0.50, -1.0, 2.45, 0, 9), drive: [['move', 'banh/cuon', [DI, 0, 0], [0, 0, 0]], ['turn', 'banh/cuon', [0, 0, -279], [0, 0, 0]], ...N5.map((n) => ['move', `kien${n}/root`, [0, 0, DI / CO], [0, 0, 0]])],
            each: [...N5.flatMap((n) => buoc(`kien${n}`, 1, 110)), ['emit', 'sparkle', 'banh/cuon', { n: 3 }]], doneText: '🐜 Bánh tới gần tổ rồi!', onDone: [...LAN(1), ['fx', { at: 'banh/cuon', d: [0, 0.25, 0] }], ['pose', 'com', 'cheer', [A + 1.1, 1.4]], ['pose', 'khoai', 'cheer', [A + 0.5, 1.4]]] } },
        { goc: 't3.l5', focus: F(A + 0.72, 0.40, -1.15, 2.4, 0, 10), do: [...xepHang(90, DI), ['turn', 'banh/cuon', [0, 0, -279], 0], ['put', 'kien0', DON, [0, -60, 0], 0, 0], ['pose', 'khoai', 'cheer', [A + 0.4, 1.4], true], ['delay', 1200, ['pose', 'khoai', 'clap', [A + 0.4, 1.4], true]], ['pose', 'com', 'clap', [A + 1.0, 1.2]], ...N5.flatMap((n) => vay(`kien${n}`, 5, n * 110)), ...nhun('kien0', 4)] },
        { goc: 't3.l6', focus: F(A + 1.40, 0.46, -1.3, 3.0, 0, 9), do: [['fly', 'sao', [A + 2.0, 0.82, -1.45], [A + 1.5, 1.6], 2.4], ['delay', 600, ['pose', 'sao', 'cheer', [A + 1.3, 1.6], true]], ['delay', 650, ['walk', 'com', [A + 0.56, -0.74], [A + 0.9, 1.4], 1.7, 'holdShow']], ['delay', 1500, ['put', 'hat', [A + 0.60, 0.42, -0.48], [0, 0, 0], 1000, 0.5]], ['emit', 'sparkle', 'hat', { ms: 2400, rate: 10, area: [0.05, 0.05, 0.05] }], ['delay', 2520, ['hold', 'com', 'hat']], ['delay', 500, ['walk', 'khoai', [A - 0.20, -0.80], [A + 0.5, 1.4], 1.7, 'cheer']], ['put', 'banh', [A + 1.62, 0.012, -1.10], [0, 0, 0], 500, 0.05], ['hop', 'kien0', [A + 2.08, 0.01, -1.06], 1, 400, [0, -40, 0], 0.08], ...N5.flatMap((n) => [['delay', (5 - n) * 60, ['hop', `kien${n}`, cua(6 - n, 0.0), 6, 1300, [0, (3 - n) * 6, 0], 0.13]], ...vay(`kien${n}`, 5, 1700 + n * 90)])] },
      ] },
    { zone: 'b', light: 'golden', title: 'Rủ bạn dọn đồ chơi',
      camera: { target: [B + 0.1, 0.94, -1.4], yaw: 0, pitch: 6, dist: 4.9, fov: 41 }, close: F(B + 0.1, 0.78, -1.3, 3.0), travelMs: 5200,
      startActors: { khoai: { x: B - 1.98, z: -1.30, yaw: 25 }, ngo: { x: B - 1.30, z: -1.22, yaw: 12 }, com: { x: B + 1.80, z: -1.28, yaw: -28 }, sao: { x: B - 0.95, y: 1.52, z: -0.75, yaw: 10 }, butlong: { x: B + 1.15, y: 1.50, z: -0.80, yaw: -12 } },
      setup: [['hide', 'hat'], ...DO.flatMap((k) => [['put', k, ...SAN[k], 0, 0]]), ['show', 'khoi/vung'], ['hide', 'khoi/xep'], ['reset', 'xe']],
      cham: [{ goc: 't4.c1', at: 'butlong', d: [0, 0.42, 0], tu: 0 }, { goc: 't4.c2', at: 'ngo', d: [0, 0.34, 0], tu: 3 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'ngo', 'gasp', [B - 0.8, 1.2], true], ['delay', 1700, ['pose', 'ngo', 'pointAt', [B - 0.3, 0.0], true]], ['pose', 'khoai', 'idle', [B - 1.0, 0.6]], ['pose', 'com', 'idle', [B + 0.8, 0.8]]] },
        { goc: 't4.l2', focus: F(B - 1.15, 0.52, -1.2, 2.4, 0, 8), do: [['pose', 'khoai', 'holdShow', [B - 1.5, 1.2], true], ['delay', 1300, ['pose', 'khoai', 'wave', [B - 1.5, 1.2], true]], ['pose', 'ngo', 'idle', [B - 1.7, 0.4]]] },
        { goc: 't4.l3', focus: F(B + 1.0, 0.48, -1.2, 2.5, 0, 9), do: [['pose', 'com', 'cheer', [B + 1.5, 1.2], true], ['delay', 1300, ['pose', 'com', 'pointAt', [B + 0.9, 0.2], true]], ['pose', 'ngo', 'idle', [B + 0.6, 0.0]]] },
        { goc: 't4.l4', focus: F(B - 0.65, 0.42, -1.1, 2.4, 0, 9), do: [['interact', 'ngo', { at: [B - 0.82, -1.42], face: [B - 0.4, -1.38], pose: 'reachTouch', speed: 1.4, wait: 350, then: [['hold', 'ngo', 'xe']], after: 'holdShow', afterFace: [B - 0.6, 1.4], afterMs: 350 }], ['pose', 'khoai', 'clap', [B - 1.2, 1.2]]] },
        { goc: 't4.l5', focus: F(B + 0.10, 0.62, -1.6, 3.3, 0, 10), do: [['hold', 'ngo', 'xe'], ['interact', 'ngo', { at: [B + 0.02, -1.98], face: [B + 0.72, -2.05], pose: 'reachTouch', speed: 1.7, wait: 250, then: [['drop', 'ngo'], ['put', 'xe', ...XEGON, 520, 0.22]], after: 'cheer', afterFace: [B + 0.05, 1.4], afterMs: 700 }], ['fly', 'butlong', [B + 1.32, 0.90, -1.75], [B + 0.7, 0.4], 1.8], ['delay', 700, ['pose', 'butlong', 'pointAt', [B + 0.7, 0.2], true]], ['delay', 1900, ['pose', 'butlong', 'cheer', [B + 0.8, 1.2], true]], ['fly', 'sao', [B - 1.42, 0.98, -1.95], [B - 0.9, 1.2], 1.6]],
          interactive: { type: 'drag', hint: '🧸 Kéo đồ chơi về chỗ gọn!', strict: false, focus: F(B + 0.02, 0.44, -1.6, 3.2, 0, 13), settleMs: 700, doneText: '✨ Phòng gọn rồi!',
            items: DO.map((k) => ({ prop: k, to: GON[k][0], rot: GON[k][1], size: 76, goalSize: 60, snap: 44, grab: [0, k === 'trong' ? 0 : 0.1, 0], do: [['fx', { at: GON[k][0].at, d: [GON[k][0].d[0], 0.2, 0.1] }], ...(k === 'khoi' ? [['hide', 'khoi/vung'], ['show', 'khoi/xep']] : [])] })),
            onDone: [['pose', 'com', 'cheer', [B + 1.2, 1.4]], ['pose', 'khoai', 'cheer', [B - 1.4, 1.4]], ['pose', 'ngo', 'clap', [B + 0.05, 1.4]]] } },
        { goc: 't4.l6', focus: F(B + 0.1, 0.92, -1.5, 3.6, 0, 6), do: [['drop', 'ngo'], ...daGon, ['pose', 'sao', 'cheer', [B - 0.4, 1.6], true], ['pose', 'ngo', 'cheer', [B + 0.05, 1.4]], ['pose', 'khoai', 'cheer', [B - 1.4, 1.4]], ['pose', 'com', 'cheer', [B + 1.2, 1.4]], ['emit', 'confetti', [B + 0.1, 1.8, -1.2], { n: 26, area: [1.2, 0.1, 0.2] }]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { khoai: { x: -1.74, z: -1.30, yaw: 35 }, ngo: { x: -2.36, z: -1.05, yaw: 42 } }, sao: { x: -2.05, y: 1.22, z: -1.42 } }),
  ],
};
