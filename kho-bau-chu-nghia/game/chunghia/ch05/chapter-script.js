// Chương 5 · Đi Một Ngày Đàng, Học Một Sàng Khôn.  a: làng đá chân núi (x -12) · b: hiên nhà nhìn ra biển (x 0) · c: sân đình (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, HAT = { at: 'bansang', d: [0.40, 0.075, 0.10] }, SANG = { at: 'bansang', d: [-0.10, 0, 0] }, F = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const VAT = { rua: { at: 'cho_rua', d: [0.02, 0.24, 0.05] }, binh: { at: 'cho_binh', d: [0, 0.25, 0] }, ro: { at: 'cho_ro', d: [0, 0.13, 0] }, quat: { at: 'cho_quat', d: [0, 0.27, 0] }, denlong: { at: 'cho_den', d: [0, -0.36, 0] } };
const cho = (k, ban = 'bansang') => { const a = k * 1.2566 + 0.4; return { at: ban, d: [(ban === 'bansang' ? -0.10 : -0.24) + Math.cos(a) * 0.17, 0.075, Math.sin(a) * 0.15] }; };      // chỗ của hạt khôn thứ k trong sàng
const lapLanh = (ms = 2400, rate = 5) => Object.values(VAT).map((at) => ['emit', 'sparkle', at, { ms, rate, area: [0.2, 0.2, 0.05] }]);
const dayTay = [...[1, 2, 3, 4, 5].flatMap((k) => [['show', `hk${k}`], ['size', `hk${k}`, 1, 0], ['put', `hk${k}`, cho(k), [0, k * 50, 0], 0, 0]]), ['show', 'sang/day'], ['size', 'sang/day', [1, 1, 1], 0], ['size', 'quat/xoe', [1, 1, 1], 0]];
// chạm một vật: vật làm một việc nhỏ, Sao Ước kể về nó, một hạt khôn bay vào sàng
const cham = (k, vat, ma, lam) => ({ at: VAT[vat], size: 88, do: [['call', 'ke', ma], ...lam, ['fx', VAT[vat]], ['show', `hk${k}`], ['put', `hk${k}`, VAT[vat], [0, 0, 0], 0, 0], ['size', `hk${k}`, 1.5, 350, 0.1], ['delay', 420, ['put', `hk${k}`, cho(k), [0, k * 50, 0], 900, 0.45]], ['delay', 1300, ['call', 'day']], ['delay', 900, ['size', `hk${k}`, 1, 400, 1.5]], ['delay', 420, ['emit', 'sparkle', `hk${k}`, { ms: 900, rate: 16, area: [0.04, 0.04, 0.04] }]], ['delay', 1350, ['emit', 'light', { at: 'bansang', d: [-0.1, 0.1, 0] }, { n: 5, area: [0.2, 0.05, 0.15] }]]] });
const hk = Object.fromEntries([1, 2, 3, 4, 5].map((k) => [`hk${k}`, { model: 'hk', zone: 'a', at: cho(k), rot: [0, k * 50, 0], hidden: true }]));
let dem = 0; const veDu = [1, 2, 3, 4, 5].map((k) => ['show', `sove/ve${k}`]), khepQuat = ['size', 'quat/xoe', [0.6, 1, 1], 0];
export const CHAPTER_SCRIPT = {
  n: 5, id: 'chunghia-ch05', v: 1, icon: '🧺',
  cast: ['ba', 'may', 'me'],
  calls: { khong() { dem = 0; }, day({ now, run }) { if (now) return; const a = dem / 5, b = ++dem / 5, c = (t) => [0.3 + 0.7 * t, t || 0.02, 0.3 + 0.7 * t]; run(['show', 'sang/day']); run(['size', 'sang/day', c(Math.min(1, b)), 450, c(Math.min(1, a))]); },
    ke({ now }, ma) { if (now) return; const l = CHAPTER_SCRIPT.line(ma), p = document.querySelector('.kb-panel'); import('../shared/tts.js').then((m) => m.say(l)); if (p) { p.querySelector('.sort-prompt').textContent = l.text; const w = p.querySelector('.kb-who'); if (w) w.textContent = l.speaker; } } },
  props: {
    ...dov5(SACH, { zone: 'c' }),
    hat: { at: HAT, rot: [0, 0, -14], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    rua: { zone: 'a', at: 'cho_rua', rot: [0, 8, 0] }, binh: { zone: 'a', at: 'cho_binh' }, ro: { zone: 'a', at: 'cho_ro' }, quat: { zone: 'a', at: 'cho_quat' }, denlong: { zone: 'a', at: 'cho_den' },
    sang: { zone: 'a', at: SANG, off: ['day'] }, ...hk,
    dathuong: { zone: 'a', at: [A - 0.93, 0.0, -0.88], rot: [0, 30, 0] },
    sove: { zone: 'a', at: [A - 2.2, 0.3, -1.3], hidden: true, off: ['ve1', 've2', 've3', 've4', 've5'], hold: { socket: 'FRONT', offset: [0, 0.035, 0.2] } },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'morning', title: 'Làng đá chân núi',
      camera: { target: [A + 0.1, 1.28, -1.3], yaw: 0, pitch: 3, dist: 5.9, fov: 41 }, close: { target: [A - 0.6, 0.86, -1.1], yaw: 0, pitch: 6, dist: 3.4, fov: 41 },
      startActors: { ba: { x: A - 4.18, z: -1.38, yaw: 45 }, may: { x: A - 3.5, z: -1.55, yaw: 35 }, com: { x: A - 2.2, z: -1.4, yaw: 35 }, sao: { x: A - 0.35, y: 1.5, z: -1.35, yaw: 10 }, butlong: { x: A + 3.05, y: 1.25, z: -1.05, yaw: -20 } },
      setup: [khepQuat],
      cham: [{ goc: 't1.c1', at: 'cho_rua', d: [-0.3, 0.45, 0.1], tu: 0 }, { goc: 't1.c2', at: 'may', d: [0, 0.42, 0], tu: 2 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A + 2.4, 3.7, -2.4], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', HAT, [0, 0, -14], 2300, 0.5]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', HAT]], ['delay', 2800, ['pose', 'com', 'gasp', [A + 0.3, -0.4]]]] },
        { goc: 't1.l2', focus: { target: [A - 1.0, 1.0, -1.3], yaw: 3, pitch: 5, dist: 4.4, fov: 41 }, do: [['walk', 'com', [A + 0.95, -1.4], [A + 0.6, 1.6], 1.7], ['delay', 200, ['walk', 'ba', [A - 0.75, -1.65], [A - 0.6, 2], 1.45, 'wave']], ['delay', 100, ['walk', 'may', [A - 2.3, -1.4], [A - 1.6, 1.4], 1.0]]] },
        { goc: 't1.l3', focus: F(A - 1.0, 0.98, -1.35, 3.0, 0), do: [['pose', 'ba', 'pointAt', [A + 0.6, 0.6], true], ['delay', 1900, ['pose', 'ba', 'holdShow', [A - 0.5, 1.8], true]], ['face', 'may', [A - 1.2, 0.4]], ['face', 'com', [A + 0.2, 0.2]]] },
        { goc: 't1.l4', focus: F(A - 2.15, 0.70, -1.1, 2.3, 3, 7), do: [['hold', 'may', 'sove'], ['show', 'sove'], ['pose', 'may', 'holdShow', [A - 2.05, 2.0], true], ['delay', 200, ['emit', 'sparkle', 'sove', { ms: 900, rate: 8, area: [0.15, 0.1, 0.05] }]]] },
        { goc: 't1.l5', focus: { target: [A + 0.55, 0.92, -1.0], yaw: -2, pitch: 6, dist: 4.5, fov: 41 }, do: [['pose', 'sao', 'pointAt', [A + 1.6, 0.8], true], ...lapLanh(2800, 7), ...Object.keys(VAT).map((v, i) => ['delay', 300 + i * 380, ['fx', VAT[v]]]), ['pose', 'com', 'gasp', [A + 1.6, 0.8]]] },
        { goc: 't1.l6', focus: F(A + 0.75, 0.86, -1.2, 2.6, -3), do: [['pose', 'com', 'cheer', [A + 0.7, 2.0], true], ['delay', 1300, ['pose', 'com', 'pointAt', [A + 1.7, 0.7], true]], ['pose', 'ba', 'clap', [A + 0.3, 1.2]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Vườn gốm, rổ đan',
      camera: { target: [A + 0.45, 1.3, -1.6], yaw: 0, pitch: 3, dist: 5.4, fov: 41 }, close: { target: [A - 0.6, 0.82, -1.1], yaw: 0, pitch: 6, dist: 3.0, fov: 41 }, travelMs: 2200,
      startActors: { ba: { x: A - 0.75, z: -1.65, yaw: 10 }, may: { x: A - 2.3, z: -1.4, yaw: 35 }, com: { x: A + 0.95, z: -1.4, yaw: -10 }, sao: { x: A + 0.2, y: 1.42, z: -1.5, yaw: 0 }, butlong: { x: A + 3.05, y: 1.25, z: -1.05, yaw: -20 } },
      setup: [['put', 'hat', HAT, [0, 0, -14], 0, 0], ['hold', 'may', 'sove'], ['show', 'sove'], khepQuat],
      cham: [{ goc: 't2.c1', at: 'cho_binh', d: [0, 0.40, 0.1], tu: 0 }, { goc: 't2.c2', at: 'cho_ro', d: [0, 0.28, 0.1], tu: 0 }],
      beats: [
        { goc: 't2.l1', do: [['pose', 'may', 'holdShow', [A - 1.6, 1.4]], ['pose', 'com', 'wave', [A + 0.8, 2]], ...lapLanh(2600, 3), ['emit', 'smoke', [A + 1.35, 2.45, -4.45], { ms: 6000, rate: 4, area: [0.05, 0.02, 0.05] }]] },
        { goc: 't2.l2', focus: F(A - 1.85, 0.74, -1.0, 2.15, 2, 7), do: [['pose', 'may', 'holdShow', [A - 1.75, 1.6], true], ['turn', 'binh', [0, 120, 0], 3200, [0, 0, 0]], ['delay', 500, ['fx', VAT.binh]], ['delay', 1500, ['show', 'sove/ve1']], ['delay', 1500, ['size', 'sove/ve1', 1, 500, 0.05]]] },
        { goc: 't2.l3', focus: { target: [A - 0.35, 1.02, -1.5], yaw: -5, pitch: 5, dist: 3.1, fov: 41 }, do: [['show', 'sove/ve1'], ['pose', 'ba', 'holdShow', [A - 0.7, 1.9], true], ['delay', 1700, ['pose', 'ba', 'pointAt', [A + 0.35, 0.2], true]], ['emit', 'smoke', [A + 1.35, 2.45, -4.45], { ms: 4000, rate: 5, area: [0.05, 0.02, 0.05] }], ['face', 'com', [A + 0.1, 1.0]]] },
        { goc: 't2.l4', focus: F(A + 1.2, 0.76, -1.0, 2.25, -2, 7), do: [['pose', 'com', 'pointAt', [A + 1.35, 0.5], true], ['delay', 400, ['turn', 'ro', [0, 80, 0], 2600, [0, 0, 0]]], ['delay', 300, ['fx', VAT.ro]], ['walk', 'ba', [A + 2.1, -1.65], [A + 1.6, 0.6], 1.6]] },
        { goc: 't2.l5', focus: F(A + 1.6, 0.98, -1.4, 2.8, 2), do: [['pose', 'ba', 'clap', [A + 1.7, 1.6], true], ['delay', 1500, ['pose', 'ba', 'holdShow', [A + 1.6, 1.6], true]], ['pose', 'com', 'idle', [A + 1.3, 1.2]]] },
        { goc: 't2.l6', focus: F(A + 0.08, 0.86, -0.95, 2.4, 0, 8), do: [['fly', 'sao', [A - 1.05, 1.4, -1.5], [A - 0.8, 2]], ['fly', 'butlong', [A + 0.14, 0.8, -0.98], [A + 0.1, 2], 2.6], ['delay', 1500, ['pose', 'butlong', 'pointAt', [A - 0.1, 0.4], true]], ['delay', 1200, ['emit', 'sparkle', { at: 'bansang', d: [-0.1, 0.1, 0] }, { ms: 2600, rate: 10, area: [0.25, 0.03, 0.2] }]], ['pose', 'com', 'idle', [A + 0.4, 1.0]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Năm hạt khôn', leave: [['hide', 'sove']],
      camera: { target: [A + 0.38, 1.14, -1.1], yaw: 0, pitch: 5, dist: 5.3, fov: 41 }, close: { target: [A + 0.35, 0.86, -1.1], yaw: 0, pitch: 6, dist: 4.6, fov: 41 }, travelMs: 2000,
      startActors: { may: { x: A - 0.98, z: -1.4, yaw: 5 }, com: { x: A + 0.88, z: -1.4, yaw: -8 }, ba: { x: A + 2.06, z: -1.7, yaw: -10 }, sao: { x: A - 2.15, y: 1.35, z: -1.5, yaw: 20 }, butlong: { x: A + 3.05, y: 1.25, z: -1.05, yaw: -20 } },
      setup: [['put', 'hat', HAT, [0, 0, -14], 0, 0], ['hide', 'sove'], ['show', 'sove/ve1'], khepQuat, ['call', 'khong']],
      cham: [['t3.c1', 'cho_binh', 0.55], ['t3.c2', 'cho_ro', 0.33], ['t3.c3', 'cho_rua', 0.45], ['t3.c4', 'cho_quat', 0.5], ['t3.c5', 'cho_den', -0.1]].map(([goc, at, y]) => ({ goc, at, d: [0, y, 0.05], tu: 0, pose: 'pointAt' })),
      beats: [
        { goc: 't3.l1', do: [['delay', 1500, ['hold', 'may', 'sove']], ['delay', 1520, ['show', 'sove']], ['pose', 'may', 'holdShow', [A - 0.8, 2]], ...lapLanh(3000, 6), ...Object.keys(VAT).map((v, i) => ['delay', 300 + i * 450, ['fx', VAT[v]]])] },
        { goc: 't3.l2', get focus() { return { target: [A + 0.38, 0.98, -1.0], yaw: 0, pitch: 7, dist: globalThis.innerHeight > globalThis.innerWidth ? 7.8 : 4.75, fov: 41 }; }, /* máy cầm dọc: lùi ra cho thấy đủ năm vật */ do: [['hold', 'may', 'sove'], ['show', 'sove'], ['pose', 'sao', 'pointAt', [A - 1.4, 0.8], true], ['pose', 'may', 'holdShow', [A - 0.8, 2]]],
          interactive: { type: 'tap', goc: 't3.v1', settleMs: 2300, targets: [
            cham(1, 'binh', 't3.c1', [['turn', 'binh', [0, 360, 0], 1500, [0, 0, 0]], ['show', 'sove/ve1']]),
            cham(2, 'ro', 't3.c2', [['turn', 'ro', [0, 360, 0], 1500, [0, 0, 0]], ['show', 'sove/ve3']]),
            cham(3, 'rua', 't3.c3', [['turn', 'rua/dau', [0, 0, 16], 420, [0, 0, 0]], ['delay', 520, ['turn', 'rua/dau', [0, 0, 0], 420, [0, 0, 16]]], ['delay', 1000, ['turn', 'rua/dau', [0, 0, 16], 420, [0, 0, 0]]], ['delay', 1520, ['turn', 'rua/dau', [0, 0, 0], 420, [0, 0, 16]]], ['show', 'sove/ve2']]),
            cham(4, 'quat', 't3.c4', [['size', 'quat/xoe', [1, 1, 1], 700, [0.6, 1, 1]], ['show', 'sove/ve4']]),
            cham(5, 'denlong', 't3.c5', [['glow', 'denlong', 0.32, 700, 0], ['turn', 'denlong', [0, 0, 9], 500, [0, 0, 0]], ['delay', 520, ['turn', 'denlong', [0, 0, -7], 700, [0, 0, 9]]], ['delay', 1250, ['turn', 'denlong', [0, 0, 0], 600, [0, 0, -7]]], ['show', 'sove/ve5']]),
            { at: 'dathuong', size: 54, sai: true, do: [['turn', 'dathuong', [0, 50, 0], 300]] }],
            onDone: [['pose', 'com', 'cheer', [A + 0.7, 2]], ['pose', 'ba', 'clap', [A + 1.6, 2]], ['fx', { at: 'bansang', d: [-0.1, 0.2, 0] }]] } },
        { goc: 't3.l3', focus: F(A + 0.02, 0.6, -0.85, 1.95, 0, 15), do: [...dayTay, ['emit', 'light', { at: 'bansang', d: [-0.1, 0.12, 0] }, { ms: 2600, rate: 7, area: [0.25, 0.05, 0.15] }], ['pose', 'may', 'cheer', [A - 0.5, 1.6]], ['pose', 'com', 'cheer', [A + 0.4, 1.6]]],
          interactive: { type: 'swipe', hint: '🧺 Lắc nhẹ cho hạt khôn sáng lên!', strokes: 8, at: { at: 'bansang', d: [-0.1, 0.06, 0] }, size: 230, doneText: '✨ Cả sàng sáng rồi!', drive: [['glow', 'sang/day', 0.55, 0]],
            each: [['turn', 'sang', [0, 0, 4], 90], ['delay', 100, ['turn', 'sang', [0, 0, -4], 130, [0, 0, 4]]], ['delay', 240, ['turn', 'sang', [0, 0, 0], 90, [0, 0, -4]]], ...[1, 2, 3, 4, 5].flatMap((k) => { const g = cho(k), h = { at: g.at, d: [g.d[0], g.d[1] + 0.07, g.d[2]] }; return [['delay', k * 14, ['put', `hk${k}`, h, [0, k * 50, 0], 110, 0]], ['delay', 130 + k * 14, ['put', `hk${k}`, g, [0, k * 50, 0], 110, 0]]]; }), ['emit', 'sparkle', { at: 'bansang', d: [-0.1, 0.12, 0] }, { n: 7, area: [0.24, 0.04, 0.16] }]],
            onDone: [...dayTay, ['fx', { at: 'bansang', d: [-0.1, 0.15, 0] }], ['pose', 'may', 'cheer', [A - 0.5, 1.6]], ['pose', 'com', 'clap', [A + 0.4, 1.6]]] } },
        { goc: 't3.l4', focus: F(A + 1.5, 1.0, -1.4, 2.75, -3), do: [...veDu, ['pose', 'ba', 'holdShow', [A + 1.6, 1.8], true], ['delay', 1700, ['pose', 'ba', 'pointAt', [A + 0.6, 0.6], true]], ['pose', 'com', 'idle', [A + 1.3, 1.0]]] },
        { goc: 't3.l5', focus: F(A - 0.92, 0.66, -1.15, 1.95, 2, 7), do: [...veDu, ['show', 'sove'], ['hold', 'may', 'sove'], ['pose', 'may', 'holdShow', [A - 0.85, 2.2], true], ...[1, 2, 3, 4, 5].map((k) => ['delay', 200 + k * 260, ['size', `sove/ve${k}`, 1, 350, 0.3]])] },
        { goc: 't3.l6', focus: F(A - 0.3, 0.95, -1.2, 3.0), do: [['fly', 'sao', [A - 0.05, 1.36, -1.6], [A, 2.4], 2.2], ['delay', 900, ['pose', 'sao', 'cheer', [A, 2.4], true]], ['pose', 'com', 'holdShow', [A + 0.6, 2]], ['put', 'hat', { at: 'com', d: [-0.02, -0.12, 0.26] }, [0, 0, 0], 900, 0.25], ['delay', 950, ['hold', 'com', 'hat']]] },
      ] },
    { zone: 'b', light: 'golden', title: 'Kể cho Mẹ nghe', leave: [['hide', 'sove']],
      camera: { target: [B - 0.1, 1.2, -1.5], yaw: 0, pitch: 4, dist: 5.3, fov: 41 }, close: { target: [B, 0.95, -1.5], yaw: 0, pitch: 6, dist: 3.4, fov: 41 }, travelMs: 5400,
      startActors: { me: { x: B + 0.45, z: -1.95, yaw: -15 }, com: { x: B - 0.38, z: -1.62, yaw: 20 }, ba: { x: B + 1.3, z: -1.75, yaw: -22 }, may: { x: B - 2.12, z: -1.95, yaw: 28 }, sao: { x: B - 2.85, y: 1.45, z: -1.35, yaw: 25 }, butlong: { x: B + 1.95, y: 0.95, z: -1.0, yaw: -25 } },
      setup: [['hide', 'hat'], ['drop', 'may'], ...dayTay, ['show', 'sove'], ...veDu, ['put', 'sang', { at: 'banhien', d: [-0.24, 0, 0] }, [0, 0, 0], 0, 0], ...[1, 2, 3, 4, 5].map((k) => ['put', `hk${k}`, cho(k, 'banhien'), [0, k * 50, 0], 0, 0]), ['put', 'sove', { at: 'banhien', d: [0.33, 0.150, -0.02] }, [-16, 8, 0], 0, 0]],
      cham: [{ goc: 't4.c1', at: 'butlong', d: [0, 0.42, 0], tu: 0 }, { goc: 't4.c2', at: 'banhien', d: [0.33, 0.36, 0], tu: 1 }],
      beats: [
        { goc: 't4.l1', focus: { target: [B - 0.05, 1.05, -1.6], yaw: -2, pitch: 5, dist: 3.6, fov: 41 }, do: [['pose', 'me', 'holdShow', [B + 0.1, 1.5], true], ['delay', 1700, ['pose', 'me', 'wave', [B + 0.1, 1.5], true]], ['pose', 'com', 'idle', [B + 0.5, 0.6]], ['pose', 'may', 'wave', [B - 1.4, 1.4]]] },
        { goc: 't4.l2', focus: F(B - 0.72, 0.8, -1.5, 2.2, 3, 7), do: [['pose', 'com', 'pointAt', [B - 0.75, 0.2], true], ['delay', 600, ['size', 'sove/ve1', 1.7, 600, 1]], ['delay', 700, ['emit', 'sparkle', 'sove/ve1', { ms: 2200, rate: 8, area: [0.05, 0.05, 0.02] }]], ['delay', 2900, ['pose', 'com', 'cheer', [B - 0.2, 1.6], true]], ['delay', 2900, ['size', 'sove/ve1', 1, 500, 1.7]]] },
        { goc: 't4.l3', focus: F(B + 0.95, 1.05, -1.6, 2.8, -4), do: [['size', 'sove/ve1', 1, 0], ['pose', 'ba', 'pointAt', [B + 0.3, 0.8], true], ['delay', 1600, ['pose', 'ba', 'clap', [B + 0.7, 1.6], true]], ['face', 'me', [B + 1.6, -0.9]]] },
        { goc: 't4.l4', focus: F(B + 0.2, 1.0, -1.7, 2.6, 0), do: [['pose', 'me', 'clap', [B + 0.15, 1.6], true], ['pose', 'com', 'cheer', [B + 0.1, 1.5]]] },
        { goc: 't4.l5', focus: F(B + 1.55, 1.02, -1.4, 2.7, -4), do: [['pose', 'butlong', 'pointAt', [B + 1.4, 1.4], true], ['delay', 1500, ['pose', 'butlong', 'cheer', [B + 1.4, 1.8], true]], ['face', 'ba', [B + 1.7, 0.8]]] },
        { goc: 't4.l6', focus: F(B - 0.85, 1.0, -1.5, 3.0, 2), do: [['fly', 'sao', [B - 1.1, 1.42, -1.75], [B - 0.7, 1.8], 2.2], ['delay', 1100, ['pose', 'sao', 'cheer', [B - 0.7, 1.8], true]], ['pose', 'com', 'cheer', [B - 0.5, 1.8]], ['pose', 'may', 'clap', [B - 1.2, 1.5]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { may: { x: -1.72, z: -1.25, yaw: 35 }, ba: { x: -2.35, z: -2.05, yaw: 28 } }, sao: { x: -1.55, y: 1.32, z: -1.55 } }),
  ],
};
