// Chương 16 · Há miệng chờ sung.  a: đồng hoa hướng dương, cây sung (x -12) · b: phòng ngủ của Cốm (x 0) · c: bờ mương có cối nước (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, C = 12, T = [A - 0.5, -2.0];
const HAT = { at: 'goc', d: [0, 0.045, 0.01] }, NAM = { x: A - 2.16, z: -1.36, yaw: -78 };
const XE = [A + 1.50, 0, -2.72], CAY = [A + 0.33, 0, -2.0];      // thang dựa vào xe rơm, rồi dựa vào thân cây
const CHAN = { x: A + 0.86, z: -1.72 }, GIO = [A + 0.02, 0, -1.50], TRONG = (k) => ({ at: GIO, d: [[-0.05, 0.04, 0][k], 0.075, [0.03, 0.03, -0.05][k]] });
const Q = [[0, 0, 0.03], [0.085, 0.03, 0], [0.02, -0.095, 0.02], [0.03, 0.09, 0.02]], qua = (k) => ({ at: 'chumhai', d: Q[k] });
const May = [A + 0.02, 1.46, -1.10];
// hai dáng riêng: Bắp nằm ngửa há miệng trên ổ rơm, và bước lên bậc thang thấp (nhấc cả người theo bậc)
const rieng = (ctx) => {
  const { cast } = ctx; if (cast.__r) return cast.__r; const S = (cast.__r = { nam: { k: 0, to: 0 }, leo: {} }), u = cast.update, O = {};
  for (const id of ['bap', 'com']) { const i = cast.actors[id].holder.children[0]; O[id] = { i, p: i.getLocalPosition().clone(), r: i.getLocalRotation().clone() }; S.leo[id] = { k: 0, to: 0, d: [0, 0, 0] }; }
  const Qt = O.bap.r.constructor, q = new Qt(), o = new Qt(), di = (s, dt, t) => { if (s.k !== s.to) { const d = (dt || 0.016) / t; s.k = s.to > s.k ? Math.min(s.to, s.k + d) : Math.max(s.to, s.k - d); } return s.k * s.k * (3 - 2 * s.k); };
  const xoay = (b, x, y, z, k) => { if (!b) return; q.setFromEulerAngles(x, y, z); o.mul2(q, b.bq); const c = b.e.getLocalRotation().clone(); c.slerp(c, o, k); b.e.setLocalRotation(c); };
  cast.update = (t, dt) => {
    u(t, dt); const n = di(S.nam, dt, 0.6);
    for (const id of ['bap', 'com']) {
      const a = cast.actors[id], L = S.leo[id], g = di(L, dt, 0.7), h = O[id], y = a.curYaw * Math.PI / 180, [dx, dy, dz] = L.d, nn = id === 'bap' ? n : 0, sc = a.holder.getScale().x || 1;
      h.i.setLocalPosition(h.p.x + (dx * Math.cos(y) - dz * Math.sin(y)) * g / sc, h.p.y + (dy * Math.min(1, g * 1.25) + 0.155 * nn) / sc, h.p.z + (dx * Math.sin(y) + dz * Math.cos(y)) * g / sc);
      q.setFromEulerAngles(-74 * nn, 0, 0); o.mul2(q, h.r); h.i.setLocalRotation(o);
    }
    if (n > 0.01) { const b = cast.actors.bap.bones, k = n, sp = cast.actors.bap.speaking; xoay(b.head, 14 + Math.sin(t * 1.1) * 3, 34 + Math.sin(t * 0.6) * 5, 0, k); xoay(b.armA, -18, 0, 26, k); xoay(b.armB, -18, 0, -26, k); xoay(b.legA, -8 + Math.sin(t * 1.7) * 7, 0, 0, k); xoay(b.legB, -8 - Math.sin(t * 1.7) * 7, 0, 0, k); if (b.mouth && !sp) b.mouth.e.setLocalScale(b.mouth.e.getLocalScale().x, b.mouth.e.getLocalScale().y * (1 + 1.15 * k), b.mouth.e.getLocalScale().z); }
  };
  return S;
};
const dat = (s, to, now) => { s.to = to; if (now) s.k = to; };
const len = (id) => ['call', 'len', id], xuong = (id) => ['call', 'xuong', id];
const hai = (id, k, t0) => [['delay', t0, ['pose', id, 'reachTouch', [A - 0.1, -1.2]]], ['delay', t0 + 500, ['emit', 'sparkle', qua(k), { n: 5, area: [0.05, 0.05, 0.03] }]], ['delay', t0 + 520, ['put', `q${k + 1}`, TRONG(k), [0, 0, 30], 1050, 0.24]], ['delay', t0 + 1600, ['emit', 'sparkle', { at: GIO, d: [0, 0.16, 0] }, { n: 8, area: [0.08, 0.04, 0.06] }]]];
const daHai = (n) => [0, 1, 2].slice(0, n).map((k) => ['put', `q${k + 1}`, TRONG(k), [0, 0, 30], 0, 0]);
export const CHAPTER_SCRIPT = {
  n: 16, id: 'chunghia-ch16', v: 1, icon: '🌳',
  cast: ['bap', 'ba', 'me'],
  calls: {
    nam: (c) => dat(rieng(c).nam, 1, c.now), day: (c) => dat(rieng(c).nam, 0, c.now),
    len: (c, id) => { const s = rieng(c).leo[id]; s.d = [A + (id === 'bap' ? 0.40 : 0.31) - CHAN.x, 0.222, -2.0 - CHAN.z]; dat(s, 1, c.now); }, xuong: (c, id) => dat(rieng(c).leo[id], 0, c.now),
  },
  props: {
    ...dov5(SACH, { zone: 'c' }),
    hat: { at: HAT, rot: [0, 0, -14], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    thang: { zone: 'a', at: XE, rot: [0, 180, 0] },
    q1: { zone: 'a', at: qua(0) }, q2: { zone: 'a', at: qua(1) }, q3: { zone: 'a', at: qua(2) }, q4: { zone: 'a', at: qua(3) },
    gio: { zone: 'a', at: GIO, rot: [0, 24, 0] },
    dammay: { zone: 'a', at: May, hidden: true },
    chan: { zone: 'b', at: 'giuong', off: ['gap'] },
    cap: { zone: 'b', at: 'ghecap', rot: [0, 14, 0], hold: { socket: 'FRONT', offset: [0, 0.07, 0.28] } },
    guong: { zone: 'c', at: 'truc' },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'day', title: 'Đồng hoa, cây sung',
      camera: { target: [A + 0.1, 1.16, -1.3], yaw: 0, pitch: 4, dist: 5.7, fov: 41 }, close: { target: [A - 0.4, 0.86, -1.4], yaw: 0, pitch: 6, dist: 3.6, fov: 41 },
      startActors: { com: { x: A + 0.58, z: -1.12, yaw: -50 }, ba: { x: A + 1.24, z: -1.55, yaw: -45 }, bap: { ...NAM }, sao: { x: A - 2.3, y: 1.35, z: -1.9, yaw: 25 }, butlong: { x: A + 2.1, y: 0.9, z: -1.05, yaw: -20 } },
      setup: [['call', 'nam'], ['spin', 'guong', 'z', -26]],
      cham: [{ goc: 't1.c1', at: 'ba', d: [0, 0.55, 0], tu: 1 }, { goc: 't1.c2', at: 'bap', d: [0.7, 0.3, 0.1], tu: 0 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A - 2.0, 3.5, -1.2], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', HAT, [0, 0, -14], 2300, 0.4]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', HAT]], ['pose', 'com', 'gasp', [A - 0.4, -0.6]], ['pose', 'ba', 'idle', [A - 0.2, 0.2]]] },
        { goc: 't1.l2', focus: { target: [A - 0.5, 1.34, -1.7], yaw: 0, pitch: 2, dist: 3.6, fov: 40 }, do: [['call', 'nam'], ['delay', 500, ['emit', 'sparkle', [T[0], 1.1, -1.55], { ms: 1800, rate: 7, area: [0.25, 0.4, 0.05] }]], ['face', 'com', [A + 0.0, 0.6]]] },
        { goc: 't1.l3', focus: { target: [A - 1.5, 0.62, -1.4], yaw: 0, pitch: 10, dist: 2.35, fov: 40 }, do: [['call', 'nam'], ['pose', 'bap', 'idle', [A - 3.2, -1.14], true]] },
        { goc: 't1.l4', focus: { target: [A + 0.9, 0.90, -1.4], yaw: -4, pitch: 5, dist: 2.8, fov: 40 }, do: [['pose', 'ba', 'wave', [A + 0.2, 0.4], true], ['delay', 1500, ['pose', 'ba', 'pointAt', [A - 0.6, -0.4], true]], ['pose', 'com', 'idle', [A + 0.5, 1.0]]] },
        { goc: 't1.l5', focus: { target: [A - 1.55, 0.82, -1.4], yaw: 0, pitch: 7, dist: 2.7, fov: 40 }, do: [['fly', 'sao', [A - 1.95, 1.02, -1.62], [A - 1.3, 0.4], 1.6], ['delay', 900, ['pose', 'sao', 'pointAt', [A - 1.0, 0.2], true]]] },
        { goc: 't1.l6', focus: { target: [A + 0.85, 0.80, -1.2], yaw: -4, pitch: 6, dist: 2.6, fov: 40 }, do: [['pose', 'com', 'cheer', [A + 0.6, 1.8], true], ['delay', 1300, ['pose', 'com', 'pointAt', [A + 0.2, 0.8], true]], ['pose', 'ba', 'idle', 'com']] },
      ] },
    { zone: 'a', light: 'day', title: 'Chờ mãi chẳng được',
      camera: { target: [A - 0.5, 1.12, -1.6], yaw: 0, pitch: 4, dist: 4.4, fov: 41 }, close: { target: [A - 0.4, 0.86, -1.4], yaw: 0, pitch: 6, dist: 3.4, fov: 41 }, travelMs: 2000,
      startActors: { com: { x: A + 0.58, z: -1.12, yaw: -20 }, ba: { x: A + 1.24, z: -1.55, yaw: -45 }, bap: { ...NAM }, sao: { x: A - 1.95, y: 1.15, z: -1.9, yaw: 25 }, butlong: { x: A - 0.05, y: 1.08, z: -0.78, yaw: -10 } },
      setup: [['call', 'nam'], ['put', 'hat', HAT, [0, 0, -14], 0, 0]],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 3 }, { goc: 't2.c2', at: 'thang', d: [0.2, 0.75, 0.1], tu: 5 }],
      beats: [
        { goc: 't2.l1', do: [['call', 'nam'], ['delay', 900, ['emit', 'sparkle', [T[0], 1.1, -1.55], { ms: 1500, rate: 5, area: [0.25, 0.4, 0.05] }]]] },
        { goc: 't2.l2', focus: { target: [A - 1.5, 0.64, -1.4], yaw: 4, pitch: 10, dist: 2.3, fov: 40 }, do: [['call', 'nam'], ['pose', 'bap', 'idle', [A - 3.2, -1.14], true]] },
        { goc: 't2.l3', focus: { target: [A + 0.85, 0.90, -1.4], yaw: -4, pitch: 5, dist: 2.8, fov: 40 }, do: [['fly', 'butlong', [A - 0.12, 0.72, -1.0], [A + 0.4, 1]], ['pose', 'ba', 'holdShow', [A + 0.6, 0.6], true], ['delay', 1500, ['pose', 'ba', 'wave', [A + 0.5, 0.6], true]], ['pose', 'com', 'idle', [A + 0.6, 1.4]]] },
        { goc: 't2.l4', focus: { target: [A - 0.9, 0.80, -1.4], yaw: 0, pitch: 8, dist: 2.8, fov: 40 }, do: [['fly', 'butlong', [A - 0.42, 0.86, -0.95], [A - 0.8, 0.6], 1.6], ['delay', 900, ['pose', 'butlong', 'pointAt', [A - 1.0, 0.1], true]]] },
        { goc: 't2.l5', focus: { target: [A + 0.85, 0.84, -1.2], yaw: -3, pitch: 6, dist: 2.6, fov: 40 }, do: [['fly', 'butlong', [A + 0.6, 1.3, -0.6], [A + 1.4, 1.2], 2.2], ['delay', 540, ['fly', 'butlong', [A + 2.15, 0.90, -1.05], [A + 1.4, 1.2], 2.2]], ['fly', 'sao', [A - 0.95, 1.3, -1.0], [A, 0.6]], ['pose', 'com', 'holdShow', [A + 0.95, 0.5], true], ['delay', 1500, ['pose', 'com', 'pointAt', [A + 1.3, 0.2], true]], ['pose', 'ba', 'idle', [A + 0.7, 0.3]]] },
        { goc: 't2.l6', focus: { target: [A + 1.35, 0.78, -2.1], yaw: 0, pitch: 7, dist: 3.5, fov: 40 }, do: [['walk', 'ba', [A + 0.88, -2.15], [A + 1.1, 0.2], 1.4], ['fly', 'sao', [A + 1.50, 1.36, -1.8], [A + 1.6, 1], 2.4], ['delay', 1300, ['pose', 'sao', 'pointAt', [A + 1.7, -0.4], true]], ['delay', 1200, ['glow', 'thang', 0.35, 600, 0]], ['delay', 2400, ['glow', 'thang', 0, 700, 0.35]], ['face', 'com', [A + 1.3, 0.2]]] },
      ] },
    { zone: 'a', light: 'golden', title: 'Chọn cách đúng',
      camera: { target: [A - 0.1, 1.06, -1.5], yaw: 0, pitch: 4, dist: 4.6, fov: 41 }, close: { target: [A - 0.1, 0.9, -1.6], yaw: 0, pitch: 6, dist: 3.4, fov: 41 }, travelMs: 1800,
      startActors: { com: { x: A + 0.58, z: -1.12, yaw: -10 }, ba: { x: A + 0.88, z: -2.15, yaw: 30 }, bap: { ...NAM }, sao: { x: A - 1.15, y: 1.25, z: -1.05, yaw: 20 }, butlong: { x: A + 2.35, y: 1.3, z: -1.6, yaw: -20 } },
      setup: [['call', 'nam'], ['put', 'hat', HAT, [0, 0, -14], 0, 0], ['put', 'thang', XE, [0, 180, 0], 0, 0], ['hide', 'dammay'], xuong('com'), xuong('bap')],
      cham: [{ goc: 't3.c1', at: 'bap', d: [0.7, 0.3, 0.1], tu: 0, den: 1 }, { goc: 't3.c2', at: 'ba', d: [0, 0.55, 0], tu: 2 }],
      beats: [
        { goc: 't3.l1', do: [['call', 'nam'], ['delay', 500, ['emit', 'sparkle', [A - 1.5, 0.5, -1.2], { n: 14, area: [0.4, 0.1, 0.1] }]], ['delay', 1100, ['show', 'dammay']], ['delay', 1100, ['size', 'dammay', 1, 700, 0.05]], ['delay', 1900, ['glow', 'thang', 0.35, 500, 0]], ['delay', 2600, ['glow', 'thang', 0, 600, 0.35]]] },
        { goc: 't3.l2', do: [['show', 'dammay'], ['size', 'dammay', 1, 0], ['pose', 'sao', 'pointAt', [A - 0.8, 0.8], true], ['pose', 'ba', 'idle', [A + 0.9, 1]]],
          interactive: { type: 'tap', goc: 't3.v1', focus: { target: [A + 0.02, 0.96, -1.5], yaw: 0, pitch: 5, dist: 4.1, fov: 40 },
            targets: [
              { at: [A - 1.62, 0.36, -1.2], size: 92, sai: true, do: [['pose', 'bap', 'idle', [A - 3.2, -1.14], true], ['delay', 1200, ['pose', 'bap', 'idle', [A - 3.2, -1.14]]]] },
              { at: 'dammay', size: 88, sai: true, do: [['emit', 'rain', { at: 'dammay', d: [0, -0.12, 0] }, { ms: 1600, rate: 34, area: [0.24, 0.02, 0.06] }], ['move', 'dammay', [0, -0.05, 0], 300], ['delay', 1400, ['move', 'dammay', [0, 0, 0], 500, [0, -0.05, 0]]]] },
              { at: [A + 1.62, 0.55, -2.5], size: 92, do: [['pose', 'ba', 'cheer', [A + 0.9, 1]], ['glow', 'thang', 0, 300, 0.4]] },
            ],
            onDone: [['size', 'dammay', 0, 500, 1], ['put', 'thang', CAY, [0, 0, 0], 1300, 0.35], ['delay', 200, ['walk', 'ba', [A + 0.86, -2.40], [A + 0.0, -1.5], 1.6, 'bendPull']], ['pose', 'com', 'cheer', [A + 0.3, 1]]] } },
        { goc: 't3.l3', focus: { target: [A + 0.52, 0.86, -1.8], yaw: -5, pitch: 5, dist: 2.5, fov: 40 }, do: [['size', 'dammay', 0, 0], ['put', 'thang', CAY, [0, 0, 0], 0, 0], ['walk', 'ba', [A + 0.86, -2.40], [A + 0.0, -1.5], 1.8, 'bendPull'], ['walk', 'com', [CHAN.x, CHAN.z], [A - 0.1, -1.2], 1.8], ['delay', 1700, len('com')], ...hai('com', 0, 2600), ...hai('com', 1, 4300)] },
        { goc: 't3.l4', focus: { target: [A + 0.1, 0.88, -1.4], yaw: 4, pitch: 6, dist: 3.0, fov: 40 }, do: [...daHai(2), xuong('com'), ['delay', 750, ['walk', 'com', [A + 1.55, -1.80], [A + 1.0, 0.0], 1.5]], ['call', 'day'], ['delay', 550, ['walk', 'bap', [A - 0.32, -0.62], [A + 0.2, 0.8], 2.0]], ['delay', 1900, ['pose', 'bap', 'cheer', [A + 0.2, 0.9], true]], ['pose', 'ba', 'idle', [A + 0.2, -0.8]]] },
        { goc: 't3.l5', focus: { target: [A + 0.3, 0.90, -1.8], yaw: -5, pitch: 5, dist: 2.8, fov: 40 }, do: [['walk', 'bap', [CHAN.x, CHAN.z], [A - 0.2, -1.55], 1.8], ['pose', 'ba', 'bendPull', [A + 0.0, -1.5], true], ['delay', 2000, len('bap')], ...hai('bap', 2, 2900)] },
        { goc: 't3.l6', focus: { target: [A - 0.30, 0.56, -1.15], yaw: 0, pitch: 9, dist: 2.3, fov: 40 }, do: [...daHai(3), xuong('bap'), ['fly', 'sao', [A - 1.25, 0.92, -1.45], [A - 0.4, 0.2], 1.6], ['delay', 720, ['walk', 'bap', [A + 0.30, -0.98], [A - 0.3, -0.3], 1.8, 'gasp']], ['walk', 'com', [A + 1.0, -0.95], [A - 0.1, -0.2], 1.6], ['glow', 'hat', 0.8, 900, 0], ['fx', 'hat'], ['emit', 'light', 'hat', { ms: 2200, rate: 6, area: [0.08, 0.06, 0.04] }], ['delay', 900, ['put', 'hat', { at: 'goc', d: [0, 0.17, 0.03] }, [0, 0, 0], 900, 0.03]]] },
      ] },
    { zone: 'b', light: 'morning', title: 'Tự cất cặp, tự gấp chăn',
      camera: { target: [0, 1.30, -1.7], yaw: 0, pitch: 3, dist: 5.8, fov: 41 }, close: { target: [0, 0.92, -1.8], yaw: 0, pitch: 6, dist: 3.4, fov: 41 }, travelMs: 5400,
      startActors: { com: { x: -0.18, z: -2.2, yaw: 20 }, me: { x: 0.5, z: -1.95, yaw: -25 }, ba: { x: -2.3, z: -1.05, yaw: 40 }, sao: { x: -1.05, y: 1.45, z: -1.5, yaw: 15 }, butlong: { x: 2.48, y: 1.0, z: -1.28, yaw: -25 } },
      leave: [], setup: [xuong('com'), xuong('bap'), ['call', 'day'], ['hide', 'hat'], ['put', 'cap', 'ghecap', [0, 14, 0], 0, 0], ['show', 'chan/nen'], ['show', 'chan/lat'], ['hide', 'chan/gap'], ['turn', 'chan/lat', [0, 0, 0], 0]],
      cham: [{ goc: 't4.c1', at: 'butlong', d: [0, 0.42, 0], tu: 1 }, { goc: 't4.c2', at: 'me', d: [0, 0.6, 0], tu: 1 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'me', 'holdShow', [0, 0.4], true], ['delay', 1500, ['pose', 'me', 'pointAt', [-0.4, -0.2], true]], ['delay', 200, ['pose', 'com', 'cheer', [0.1, 0.6]]]] },
        { goc: 't4.l2', focus: { target: [-0.65, 0.72, -2.2], yaw: 3, pitch: 11, dist: 2.6, fov: 40 }, do: [['pose', 'com', 'bendPull', [-0.9, -1.5], true], ['delay', 900, ['turn', 'chan/lat', [0, 0, 178], 1200]], ['delay', 2200, ['hide', 'chan/nen']], ['delay', 2200, ['hide', 'chan/lat']], ['delay', 2200, ['show', 'chan/gap']], ['delay', 2210, ['size', 'chan/gap', 1, 350, 0.9]], ['delay', 2300, ['emit', 'sparkle', { at: 'giuong', d: [-0.2, 0.15, 0.1] }, { n: 12, area: [0.2, 0.06, 0.15] }]], ['delay', 2500, ['pose', 'com', 'cheer', [-0.1, 0.8]]]] },
        { goc: 't4.l3', focus: { target: [-1.6, 0.86, -1.5], yaw: 2, pitch: 6, dist: 2.8, fov: 40 }, do: [['fly', 'sao', [-0.45, 1.5, -1.6], [-0.6, 1]], ['pose', 'ba', 'holdShow', [-1.6, 0.4], true], ['delay', 1300, ['pose', 'ba', 'pointAt', [-1.2, -0.4], true]], ['walk', 'com', [-1.0, -1.35], [-1.3, 0.2], 1.6]] },
        { goc: 't4.l4', focus: { target: [0.75, 0.86, -1.9], yaw: 0, pitch: 6, dist: 3.6, fov: 40 }, do: [['pose', 'com', 'reachTouch', [-1.6, -1.35], true], ['delay', 350, ['hold', 'com', 'cap']], ['delay', 600, ['walk', 'com', [1.36, -2.18], [1.36, -3], 1.7]], ['delay', 3100, ['put', 'cap', { at: 'gia', d: [0, 0, 0.02] }, [0, 0, 0], 600, 0.06]], ['delay', 3750, ['emit', 'sparkle', { at: 'gia', d: [0, 0.2, 0.2] }, { n: 12, area: [0.15, 0.1, 0.03] }]], ['delay', 4000, ['walk', 'com', [2.0, -1.98], [1.5, 0.4], 1.6, 'cheer']]] },
        { goc: 't4.l5', focus: { target: [1.25, 0.92, -1.9], yaw: 0, pitch: 5, dist: 2.9, fov: 40 }, do: [['face', 'me', [0.9, 0.2]], ['put', 'cap', { at: 'gia', d: [0, 0, 0.02] }, [0, 0, 0], 0, 0], ['pose', 'butlong', 'cheer', [1.5, 1], true], ['delay', 1400, ['pose', 'butlong', 'pointAt', [1.3, 0], true]], ['walk', 'com', [2.0, -1.98], [1.5, 0.4], 1.6]] },
        { goc: 't4.l6', focus: { target: [1.25, 0.92, -1.9], yaw: 0, pitch: 5, dist: 2.8, fov: 40 }, do: [['pose', 'me', 'clap', [0.8, 0.6], true], ['delay', 1300, ['pose', 'me', 'holdShow', [0.9, 0.4], true]], ['pose', 'com', 'cheer', [1.5, 0.4]], ['emit', 'hearts', { at: 'com', d: [0, 0.35, 0] }, { n: 5, area: [0.2, 0.1, 0.05] }]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, setup: [xuong('com'), xuong('bap'), ['call', 'day'], ['spin', 'guong', 'z', -26]] }),
  ],
};
