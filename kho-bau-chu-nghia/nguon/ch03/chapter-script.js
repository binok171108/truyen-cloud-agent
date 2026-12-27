// Chương 3 · Nước Đến Chân Mới Nhảy.  a: bờ đá hồ sao ước (x -12) · b: góc học buổi tối (x 0) · c: bến thuyền giấy, đèn hoa đăng (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, HAT = { at: 'dahat', d: [0, 0.075, 0] }, CAT = [A + 1.5, 0.203, -2.08], SAO5 = { x: -2.05, y: 1.22, z: -1.35 };
const nuoc = (k, ms = 0, tu) => ['size', 'nuoc', [1, 1, k], ms, tu === undefined ? undefined : [1, 1, tu]];      // nước tràn tới đâu trên bờ đá (1 = khắp bờ, 0.02 = về hồ)
const O = (k) => ({ at: 'ghethe', d: [(k - 1) * 0.54, 0, 0] }), TRONG = (x, y = 0.034) => ({ at: 'bansoan', d: [x, y, 0] }), TREN = (x) => ({ at: 'bansoan', d: [x, 0.40, 0] });
const bo = (p, x, t0 = 0, rot = [0, 0, 0], y) => [['delay', t0, ['put', p, TREN(x), rot, 620, 0.1]], ['delay', t0 + 660, ['put', p, TRONG(x, y), rot, 420, 0]], ['delay', t0 + 1080, ['emit', 'sparkle', TREN(x), { n: 6, area: [0.1, 0.04, 0.03] }]]];      // bỏ đồ vào cặp: đưa lên miệng cặp rồi thả xuống
const cuonNam = (ctx) => {      // Tí nằm sấp đọc truyện: nghiêng cả người, ngẩng đầu, chống tay, hai chân đung đưa
  const { cast, pc = window.pc } = ctx, a = cast.actors.ti; if (!a || cast.__nam) return a; const inst = a.holder.children[0], p0 = inst.getLocalPosition().clone(), r0 = inst.getLocalRotation().clone(), Q = r0.constructor, q = new Q(), o = new Q(), u = cast.update; cast.__nam = { k: 0, to: 0 };
  const xoay = (b, x, y, z, k) => { if (!b) return; q.setFromEulerAngles(x, y, z); o.mul2(q, b.bq); const c = b.e.getLocalRotation().clone(); c.slerp(c, o, k); b.e.setLocalRotation(c); };
  cast.update = (t, dt) => { u(t, dt); const s = cast.__nam; if (s.k !== s.to) { const d = (dt || 0.016) / 0.45; s.k = s.to > s.k ? Math.min(s.to, s.k + d) : Math.max(s.to, s.k - d); } const k = s.k; if (k <= 0 && s.z) return; s.z = k <= 0;
    q.setFromEulerAngles(77 * k, 0, 0); o.mul2(q, r0); inst.setLocalRotation(o); inst.setLocalPosition(p0.x, p0.y + 0.035 * k, p0.z);
    if (k > 0) { const b = a.bones, n = a.speaking ? Math.sin(t * 5.2) * 5 : 0; xoay(b.head, -58 + n + Math.sin(t * 1.1) * 3, Math.sin(t * 0.7) * 6, 0, k); xoay(b.armA, -112, 0, 16, k); xoay(b.armB, -112, 0, -16, k); xoay(b.legA, 26 + Math.sin(t * 2.6) * 20, 0, 0, k); xoay(b.legB, 26 - Math.sin(t * 2.6) * 20, 0, 0, k); } };
  return a;
};
export const CHAPTER_SCRIPT = {
  n: 3, id: 'chunghia-ch03', v: 1, icon: '🌊',
  cast: ['lichnho', 'ti'],
  calls: {
    nam: (ctx) => { cuonNam(ctx); const s = ctx.cast.__nam; if (s) { s.to = 1; if (ctx.now) s.k = 1; } },
    day: (ctx) => { const s = ctx.cast.__nam; if (s) { s.to = 0; if (ctx.now) s.k = 0; } },
    rut: ({ world, run, now }) => {      // mỗi việc vào đúng ngày thì nước lùi thêm một chút
      const n = [1, 2, 3].filter((i) => { const p = world.props[`viec${i}`].getPosition(), m = world.pos(`ngay${i}`); return Math.hypot(p.x - m[0], p.y - m[1]) < 0.06; }).length, tu = world.props.nuoc.getLocalScale().z, k = [1, 0.8, 0.6, 0.4][n];
      if (k < tu - 0.01) run(nuoc(k, 900, tu), now);
    },
  },
  props: {
    ...dov5(SACH, { zone: 'c' }),
    truyen: { zone: 'a', at: [A + 1.2, 0.212, -1.44], rot: [2, 122, 0] },
    hat: { at: HAT, rot: [0, 0, -14], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    nuoc: { zone: 'a', at: [A, 0, -2.66], hidden: true },
    viec1: { zone: 'a', at: O(1), rot: [-7, 0, 0], hidden: true }, viec2: { zone: 'a', at: O(0), rot: [-7, 0, 0], hidden: true }, viec3: { zone: 'a', at: O(2), rot: [-7, 0, 0], hidden: true },
    capcom: { zone: 'b', at: { at: 'bansoan', d: [-0.45, 0, 0] }, rot: [0, 8, 0] }, capti: { zone: 'b', at: { at: 'bansoan', d: [0.45, 0, 0] }, rot: [0, -8, 0] },
    sach1: { zone: 'b', at: { at: 'bansoan', d: [-0.06, 0.022, 0.12] }, rot: [-90, 0, 6] }, sach2: { zone: 'b', at: { at: 'bansoan', d: [-0.05, 0.066, 0.12] }, rot: [-90, 0, -8] }, sach3: { zone: 'b', at: { at: 'bansoan', d: [0.13, 0.022, 0.12] }, rot: [-90, 0, -5] },
    hopbut: { zone: 'b', at: { at: 'bansoan', d: [0.05, 0, 0.18] }, rot: [0, 6, 0] },
  },
  moods: { night: { tint: [0.90, 0.84, 0.96], sun: '#ffe6c4', k: 1.0, ambient: [0.25, 0.21, 0.27] } },
  dress: [],
  scenes: [
    { zone: 'a', light: 'morning', title: 'Hồ sao ước',
      camera: { target: [A + 0.25, 1.06, -1.3], yaw: 0, pitch: 5, dist: 5.2, fov: 41 }, close: { target: [A + 0.6, 0.78, -1.3], yaw: 0, pitch: 7, dist: 3.4, fov: 41 },
      startActors: { com: { x: A - 0.55, z: -0.98, yaw: 50 }, lichnho: { x: A + 0.12, z: -1.4, yaw: 40 }, ti: { x: A + 2.12, z: -1.98, yaw: -58 }, sao: { x: A - 0.95, y: 1.5, z: -1.75, yaw: 20 }, butlong: { x: A + 3.0, y: 1.2, z: -1.75, yaw: -25 } },
      setup: [['call', 'nam']],
      cham: [{ goc: 't1.c1', at: 'truyen', d: [0.42, 0.62, -0.2], tu: 1 }, { goc: 't1.c2', at: 'sao', d: [0, 0.3, 0] }, { goc: 't1.c3', at: 'lichnho', d: [0, 0.42, 0], tu: 2 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A - 2.4, 3.4, -2.4], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', HAT, [0, 0, -14], 2300, 0.5]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', HAT]], ['pose', 'com', 'gasp', [A + 0.6, 0.6]], ['delay', 2900, ['pose', 'com', 'cheer', [A + 0.4, 1.4]]]] },
        { goc: 't1.l2', focus: { target: [A + 1.45, 0.62, -1.7], yaw: -3, pitch: 9, dist: 2.7, fov: 40 }, do: [['call', 'nam'], ['delay', 1500, ['turn', 'truyen', [0, 5, 0], 300]], ['delay', 1900, ['turn', 'truyen', [0, 0, 0], 400, [0, 5, 0]]]] },
        { goc: 't1.l3', focus: { target: [A + 0.75, 0.72, -1.5], yaw: 0, pitch: 7, dist: 2.7, fov: 40 }, do: [['pose', 'lichnho', 'pointAt', [A + 0.95, 0.2], true], ['delay', 1500, ['pose', 'lichnho', 'holdShow', [A + 0.55, 1.2], true]], ['pose', 'com', 'idle', [A + 0.35, 0.3]]] },
        { goc: 't1.l4', focus: { target: [A + 1.35, 0.66, -1.7], yaw: -2, pitch: 8, dist: 2.35, fov: 40 }, do: [['pose', 'ti', 'idle', null, true], ['pose', 'lichnho', 'gasp', [A + 0.9, 0.2]]] },
        { goc: 't1.l5', focus: { target: [A + 0.1, 0.80, -1.8], yaw: 0, pitch: 9, dist: 3.9, fov: 40 }, do: [['fly', 'sao', [A - 0.7, 1.2, -1.5], [A - 0.2, 1.6], 1.6], ['delay', 700, ['pose', 'sao', 'pointAt', [A - 0.1, 0.8], true]], nuoc(0.3, 2800, 0.02), ['emit', 'sparkle', [A + 0.2, 0.06, -2.7], { ms: 3000, rate: 12, area: [2.4, 0.05, 0.5] }], ['pose', 'com', 'gasp', [A + 0.4, 0.8]]] },
        { goc: 't1.l6', focus: { target: [A - 0.2, 0.76, -1.15], yaw: 3, pitch: 6, dist: 2.6, fov: 40 }, do: [['pose', 'com', 'cheer', [A - 0.05, 1.6], true], ['delay', 1200, ['pose', 'com', 'pointAt', [A + 0.6, 0.6], true]], ['pose', 'lichnho', 'clap', [A + 0.05, 1.2]]] },
      ] },
    { zone: 'a', light: 'cloudy', title: 'Nước dâng bờ đá',
      camera: { target: [A + 0.45, 1.04, -1.3], yaw: 0, pitch: 5, dist: 4.9, fov: 41 }, close: { target: [A + 0.6, 0.76, -1.2], yaw: 0, pitch: 8, dist: 3.1, fov: 41 }, travelMs: 2400,
      startActors: { com: { x: A - 0.35, z: -1.12, yaw: 40 }, lichnho: { x: A + 0.42, z: -1.62, yaw: 20 }, ti: { x: A + 1.32, z: -0.92, yaw: -22 }, sao: { x: A - 1.15, y: 1.42, z: -1.45, yaw: 25 }, butlong: { x: A + 2.35, y: 1.24, z: -1.5, yaw: -28 } },
      leave: [['call', 'day'], ['put', 'truyen', CAT, [2, 100, 0], 700, 0.2]], setup: [['call', 'day'], ['put', 'truyen', CAT, [2, 100, 0], 0, 0], ['put', 'hat', HAT, [0, 0, -14], 0, 0]],
      cham: [{ goc: 't2.c1', at: 'sao', d: [0, 0.3, 0] }, { goc: 't2.c2', at: 'butlong', d: [0, 0.42, 0], tu: 2 }, { goc: 't2.c3', at: 'ti', d: [0, 0.42, 0], tu: 1, den: 3 }],
      beats: [
        { goc: 't2.l1', do: [nuoc(1, 3000, 0.3), ['delay', 1500, ['pose', 'ti', 'gasp', [A + 0.9, 0.8]]], ['emit', 'sparkle', [A + 0.4, 0.08, -1.4], { ms: 3000, rate: 9, area: [2.2, 0.03, 0.7] }], ['delay', 1900, ['pose', 'com', 'gasp', [A, 0.8]]]] },
        { goc: 't2.l2', focus: { target: [A + 1.1, 0.62, -1.0], yaw: 2, pitch: 9, dist: 2.2, fov: 40 }, do: [['pose', 'ti', 'gasp', [A + 0.9, 1.2], true], ['delay', 900, ['pose', 'ti', 'cheer', [A + 0.9, 1.2], true]], ...[950, 1550, 2150].map((t) => ['delay', t, ['emit', 'drops', { at: 'ti', d: [0, -0.5, 0.1] }, { n: 7, area: [0.16, 0.02, 0.1] }]]), ['delay', 2700, ['pose', 'ti', 'gasp', [A + 0.9, 1.2], true]]] },
        { goc: 't2.l3', focus: { target: [A + 0.55, 0.72, -1.4], yaw: 0, pitch: 7, dist: 2.5, fov: 40 }, do: [['pose', 'lichnho', 'holdShow', [A + 0.6, 1.0], true], ['delay', 1700, ['pose', 'lichnho', 'pointAt', [A + 1.0, 0.6], true]], ['pose', 'ti', 'idle', [A + 0.5, 0.9]], ['pose', 'com', 'idle', [A + 0.25, 0.4]]] },
        { goc: 't2.l4', focus: { target: [A + 0.75, 0.7, -1.3], yaw: -4, pitch: 7, dist: 2.35, fov: 40 }, do: [['pose', 'lichnho', 'cheer', [A + 0.7, 1.0], true], ['delay', 1500, ['pose', 'lichnho', 'wave', [A + 0.7, 1.0], true]], ['pose', 'ti', 'idle', [A + 0.6, 0.4]]] },
        { goc: 't2.l5', focus: { target: [A + 0.62, 0.74, -1.0], yaw: 0, pitch: 9, dist: 2.9, fov: 40 }, do: [['fly', 'butlong', [A + 0.72, 1.06, -1.0], [A + 0.6, 1.4], 2.0], ['pose', 'ti', 'idle', [A + 0.9, 0.2]], ['delay', 1300, ['pose', 'butlong', 'pointAt', [A + 0.3, 0.6], true]], ['delay', 700, ['glow', 'hat', 0.6, 700, 0]], ['delay', 900, ['emit', 'sparkle', 'hat', { ms: 2200, rate: 9, area: [0.06, 0.06, 0.03] }]], ['pose', 'com', 'idle', [A + 0.4, 0.2]]] },
        { goc: 't2.l6', focus: { target: [A + 0.05, 0.74, -1.2], yaw: 3, pitch: 6, dist: 2.6, fov: 40 }, do: [['fly', 'butlong', [A + 2.1, 1.24, -1.75], [A + 0.6, 1.5]], ['pose', 'com', 'cheer', [A + 0.05, 1.6], true], ['delay', 1300, ['pose', 'com', 'holdShow', [A + 0.3, 1.2], true]], ['pose', 'lichnho', 'clap', [A + 0.3, 1.0]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Xếp việc theo ngày',
      camera: { target: [A - 1.25, 1.06, -1.4], yaw: 0, pitch: 5, dist: 4.7, fov: 41 }, close: { target: [A - 1.3, 0.8, -1.5], yaw: 0, pitch: 7, dist: 3.1, fov: 41 }, travelMs: 2600,
      startActors: { com: { x: A - 0.6, z: -1.28, yaw: 250 }, lichnho: { x: A - 3.02, z: -1.35, yaw: 35 }, ti: { x: A + 0.18, z: -1.6, yaw: -50 }, sao: { x: A - 2.98, y: 1.32, z: -1.95, yaw: 25 }, butlong: { x: A - 0.3, y: 1.2, z: -2.2, yaw: -20 } },
      setup: [['call', 'day'], ['put', 'truyen', CAT, [2, 100, 0], 0, 0], ['put', 'hat', HAT, [0, 0, -14], 0, 0], nuoc(1)],
      cham: [{ goc: 't3.c1', at: 'ghethe', d: [0.62, 0.42, 0.1], tu: 0, den: 0 }, { goc: 't3.c2', at: 'sao', d: [0, 0.3, 0], tu: 2, den: 3 }, { goc: 't3.c3', at: 'hat', d: [0.2, 0.2, 0], tu: 3, den: 4 }],
      beats: [
        { goc: 't3.l1', focus: { target: [A - 1.75, 0.72, -1.6], yaw: 0, pitch: 7, dist: 3.1, fov: 40 }, do: [...[1, 2, 3].flatMap((k) => [['delay', 500 + k * 750, ['size', `viec${k}`, 1, 420, 0.05]], ['delay', 640 + k * 750, ['fx', { at: O([1, 0, 2][k - 1]), d: [0, 0.2, 0.05] }]]]), ['pose', 'com', 'pointAt', [A - 1.9, -0.6]]] },
        { goc: 't3.l2', do: [...[1, 2, 3].flatMap((k) => [['show', `viec${k}`], ['size', `viec${k}`, 1, 0]]), ['pose', 'com', 'reachTouch', [A - 1.8, -0.6]]],
          interactive: { type: 'drag', goc: 't3.v1', focus: { target: [A - 1.8, 0.70, -1.6], yaw: 0, pitch: 8, dist: 3.0, fov: 40 },
            items: [1, 2, 3].map((k) => ({ prop: `viec${k}`, to: { at: `ngay${k}`, d: [0, 0, 0] }, rot: [0, 0, 0], size: 84, goalSize: 76, get snap() { return Math.round(Math.min(innerHeight * 0.09, innerWidth * 0.055)); }, grab: [0, 0.155, 0], do: [['call', 'rut'], ['emit', 'sparkle', { at: `ngay${k}`, d: [0, 0.15, 0.06] }, { n: 8, area: [0.15, 0.12, 0.02] }]] })),
            onDone: [['pose', 'com', 'cheer', [A - 0.9, 1.6]], ['pose', 'ti', 'clap', [A - 0.4, 0.8]], ['pose', 'lichnho', 'clap', [A - 2.4, 1.4]]] } },
        { goc: 't3.l3', focus: { target: [A - 0.9, 0.7, -1.4], yaw: 0, pitch: 9, dist: 3.4, fov: 40 }, do: [...[1, 2, 3].map((k) => ['put', `viec${k}`, { at: `ngay${k}` }, [0, 0, 0], 0, 0]), nuoc(0.12, 3200, 0.4), ['pose', 'com', 'idle', [A - 0.4, 0.8]], ['pose', 'ti', 'idle', [A - 0.1, 0.8]]] },
        { goc: 't3.l4', focus: { target: [A + 0.5, 0.42, -0.95], yaw: 0, pitch: 12, dist: 2.0, fov: 40 }, do: [nuoc(0.02, 1300, 0.12), ['delay', 1350, ['hide', 'nuoc']], ['glow', 'hat', 0.8, 900, 0], ['delay', 500, ['fx', 'hat']], ['emit', 'light', 'hat', { ms: 2200, rate: 6, area: [0.08, 0.06, 0.04] }], ['delay', 900, ['put', 'hat', { at: 'dahat', d: [0, 0.2, 0] }, [0, 0, 0], 900, 0.03]]] },
        { goc: 't3.l5', focus: { target: [A + 0.0, 0.76, -1.4], yaw: -3, pitch: 7, dist: 2.5, fov: 40 }, do: [['pose', 'ti', 'cheer', [A - 0.05, 1.2], true], ['delay', 1500, ['pose', 'ti', 'pointAt', [A - 0.9, 0.6], true]], ['pose', 'com', 'clap', [A - 0.1, 0.9]]] },
        { goc: 't3.l6', focus: { target: [A - 0.75, 0.94, -1.4], yaw: 3, pitch: 5, dist: 2.7, fov: 40 }, do: [['fly', 'sao', [A - 0.74, 1.12, -1.3], [A - 0.6, 1.8], 2.4], ['delay', 900, ['pose', 'sao', 'cheer', [A - 0.95, 1.8], true]], ['pose', 'com', 'cheer', [A - 0.5, 1.8]], ['put', 'hat', { at: 'com', d: [0.02, -0.12, 0.26] }, [0, 0, 0], 1000, 0.3], ['delay', 1050, ['hold', 'com', 'hat']], ['delay', 1060, ['pose', 'com', 'holdShow', [A - 0.5, 1.8]]]] },
      ] },
    { zone: 'b', light: 'night', title: 'Soạn cặp từ tối trước',
      camera: { target: [B, 1.16, -1.5], yaw: 0, pitch: 4, dist: 5.6, fov: 41 }, close: { target: [B, 0.86, -1.4], yaw: 0, pitch: 7, dist: 3.3, fov: 41 }, travelMs: 5400,
      startActors: { lichnho: { x: B, z: -2.0, yaw: 0 }, com: { x: B - 1.14, z: -1.12, yaw: 38 }, ti: { x: B + 1.16, z: -1.12, yaw: -38 }, sao: { x: B - 1.35, y: 1.42, z: -1.6, yaw: 22 }, butlong: { x: B + 1.5, y: 1.25, z: -1.75, yaw: -22 } },
      setup: [['call', 'day'], ['hide', 'hat'], ['turn', 'capcom/nap', [-112, 0, 0], 0], ['turn', 'capti/nap', [-112, 0, 0], 0]],
      cham: [{ goc: 't4.c1', at: 'butlong', d: [0, 0.42, 0], tu: 0, den: 2 }, { goc: 't4.c2', at: 'capcom', d: [0, 0.42, 0], tu: 2, den: 4 }, { goc: 't4.c3', at: 'ti', d: [0, 0.42, 0], tu: 3 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'lichnho', 'holdShow', [B, 1.4], true], ['delay', 1900, ['pose', 'lichnho', 'wave', [B, 1.4], true]], ['pose', 'com', 'idle', [B - 0.5, 0.9]], ['pose', 'ti', 'idle', [B + 0.5, 0.9]]] },
        { goc: 't4.l2', focus: { target: [B - 0.5, 0.74, -1.25], yaw: 3, pitch: 8, dist: 2.4, fov: 40 }, do: [['pose', 'com', 'reachTouch', [B - 0.5, 0.0], true], ...bo('sach2', -0.5, 500), ['delay', 1900, ['pose', 'com', 'holdShow', [B - 0.6, 1.0], true]]] },
        { goc: 't4.l3', focus: { target: [B - 0.15, 0.8, -1.45], yaw: 2, pitch: 8, dist: 2.5, fov: 40 }, do: [['pose', 'lichnho', 'clap', [B - 0.1, 1.2], true], ['delay', 1500, ['pose', 'lichnho', 'pointAt', [B - 0.4, 0.4], true]], ...bo('sach1', -0.40, 300), ['delay', 2000, ['turn', 'capcom/nap', [0, 0, 0], 600, [-112, 0, 0]]], ['delay', 2650, ['fx', { at: 'capcom', d: [0, 0.24, 0.13] }]], ['pose', 'com', 'idle', [B - 0.5, 0.9]]] },
        { goc: 't4.l4', focus: { target: [B + 0.5, 0.74, -1.25], yaw: -3, pitch: 8, dist: 2.4, fov: 40 }, do: [['pose', 'ti', 'reachTouch', [B + 0.5, 0.0], true], ...bo('sach3', 0.40, 400), ['delay', 1800, ['pose', 'ti', 'cheer', [B + 0.6, 1.0], true]]] },
        { goc: 't4.l5', focus: { target: [B - 0.15, 0.96, -1.45], yaw: 0, pitch: 6, dist: 3.0, fov: 40 }, do: [['fly', 'sao', [B - 0.72, 1.12, -1.75], [B - 0.4, 1.4], 1.6], ['delay', 800, ['pose', 'sao', 'cheer', [B - 0.4, 1.4], true]], ...bo('hopbut', 0.53, 600, [0, 0, 90], 0.125), ['pose', 'ti', 'reachTouch', [B + 0.5, 0.0]], ['pose', 'com', 'clap', [B - 0.5, 0.9]]] },
        { goc: 't4.l6', focus: { target: [B - 0.3, 0.8, -1.3], yaw: 2, pitch: 7, dist: 2.8, fov: 40 }, do: [['pose', 'com', 'cheer', [B - 0.6, 1.2], true], ['delay', 1300, ['pose', 'com', 'holdShow', [B - 0.6, 1.2], true]], ['delay', 300, ['turn', 'capti/nap', [0, 0, 0], 600, [-112, 0, 0]]], ['delay', 950, ['fx', { at: 'capti', d: [0, 0.24, 0.13] }]], ['pose', 'lichnho', 'clap', [B, 1.2]], ['pose', 'ti', 'cheer', [B + 0.5, 1.0]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { ti: { x: -1.72, z: -1.22, yaw: 35 } }, sao: SAO5, setup: [['call', 'day']] }),
  ],
};
