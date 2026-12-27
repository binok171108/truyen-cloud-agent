// Chương 26 · Ngựa Quen Đường Cũ.  a: Vườn Cún, cổng gỗ tròn (x -12) · b: hiên nhà Doozie, giỏ dép trên kệ cao (x 0) · c: bãi cỏ có bảng vẽ chân cún (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, r = Math.PI / 180;
const F = (x, y, z, dist, yaw = 0, pitch = 7) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const PX = [A + 1.34, -1.22], SAN = -0.085;                       // ổ nằm tròn của Pixie
const TRENGIO = { at: 'ghegio', d: [0.0, 0.255, 0.03] }, XTRONG = { at: 'ghegio', d: [0.10, 0.27, 0.09] }, XR = [0, 14, 62];
const HAT = { at: 'gam', d: [0, 0.02, 0] }, HR = [0, 0, -24];
const NGAMDEP = { socket: 'FRONT', offset: [0, 0.122, 0.205], euler: [80, 0, 0] }, NGAM = { socket: 'FRONT', offset: [0, 0.185, 0.225], euler: [0, 0, 0] }, OM = { socket: 'FRONT', offset: [0, -0.02, 0.215], euler: [38, 0, 0] };
const mom = (p, y, yaw) => [p[0] + 0.225 * Math.sin(yaw * r), y + 0.40, p[1] + 0.225 * Math.cos(yaw * r)];
const nhin = (p, yaw) => [p[0] + 2 * Math.sin(yaw * r), p[1] + 2 * Math.cos(yaw * r)];
// Pixie quay ngang, đuôi vẫy tít
const vay = (p, y, yaw, n = 9, t0 = 550) => [['pose', 'pixie', 'idle', nhin(p, yaw), true], ['delay', t0, ['put', 'duoi', [p[0] - 0.088 * Math.sin(yaw * r), y + 0.165, p[1] - 0.088 * Math.cos(yaw * r)], [0, yaw, 0], 0, 0]], ['delay', t0, ['show', 'duoi']],
  ...Array.from({ length: n }, (_, i) => ['delay', t0 + 20 + i * 230, ['turn', 'duoi/v', [0, i % 2 ? -30 : 30, i % 2 ? 16 : -16], 215]]), ['delay', t0 + 20 + n * 230, ['turn', 'duoi/v', [0, 0, 0], 260]]];
const gam = (n = 5, t0 = 200) => Array.from({ length: n }, (_, i) => [['delay', t0 + i * 420, ['turn', 'xuong/x', [0, 0, 7], 190]], ['delay', t0 + i * 420 + 210, ['turn', 'xuong/x', [0, 0, -7], 190]]]).flat();
const gamDep = (n = 4, t0 = 300) => Array.from({ length: n }, (_, i) => [['delay', t0 + i * 480, ['turn', 'dep/doi', [0, 0, 5], 210]], ['delay', t0 + i * 480, ['turn', 'dep/xo', [0, 0, 5], 210]], ['delay', t0 + i * 480 + 240, ['turn', 'dep/doi', [0, 0, i === n - 1 ? 0 : -5], 210]], ['delay', t0 + i * 480 + 240, ['turn', 'dep/xo', [0, 0, i === n - 1 ? 0 : -5], 210]]]).flat();
const yen = [['hide', 'duoi'], ['turn', 'xuong/x', [0, 0, 0], 0]];
const xongDep = [['drop', 'pixie'], ['hold', 'pixie', 'xuong', NGAM], ['put', 'dep', TRENGIO, [-6, 8, 0], 0, 0], ['hide', 'dep/xo']];
export const CHAPTER_SCRIPT = {
  n: 26, id: 'chunghia-ch26', v: 1, icon: '🐾',
  cast: ['doozie', 'pixie'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    gio: { zone: 'a', at: 'ghegio' },
    dep: { zone: 'a', at: 'ghedep', hold: NGAMDEP },
    xuong: { zone: 'a', at: XTRONG, rot: XR, hold: NGAM },
    hat: { at: HAT, rot: HR, hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    duoi: { zone: 'a', at: [PX[0], 0.1, PX[1]], hidden: true },
    giocao: { zone: 'b', at: 'kecao' },
    bong: { zone: 'b', at: 'dondo', hold: { socket: 'FRONT', offset: [0, -0.03, 0.2] } },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'morning', title: 'Cổng Vườn Cún',
      camera: { target: [A + 0.1, 1.1, -1.2], yaw: 0, pitch: 5, dist: 5.6, fov: 41 }, close: F(A + 0.6, 0.76, -1.2, 3.1),
      startActors: { com: { x: A - 1.36, z: -1.12, yaw: 55 }, pixie: { x: PX[0], z: PX[1], yaw: -8 }, doozie: { x: A + 2.12, z: -1.55, yaw: -28 }, sao: { x: A - 0.92, y: 1.08, z: -1.42, yaw: 12 }, butlong: { x: A - 2.05, y: 0.88, z: -2.1, yaw: 25 } },
      setup: [...yen, ['put', 'xuong', XTRONG, XR, 0, 0], ['show', 'dep/xo'], ['hold', 'pixie', 'dep', NGAMDEP]],
      cham: [{ goc: 't1.c1', at: 'doozie', d: [0, 0.42, 0], tu: 1 }, { goc: 't1.c2', at: 'pixie', d: [0, 0.36, 0], tu: 0 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A - 1.7, 3.5, -2.0], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', { at: 'gam', d: [-0.05, 0.03, 0.42] }, [0, 0, 20], 2000, 0.4]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2450, ['put', 'hat', HAT, HR, 500, 0.05]], ['delay', 2900, ['fx', HAT]], ['pose', 'com', 'gasp', [A - 0.7, 0.4]]] },
        { goc: 't1.l2', focus: F(A + 1.2, 0.46, -1.15, 1.9, 0, 8), do: [['pose', 'pixie', 'idle', [A + 1.2, 1.2], true], ...gamDep(5), ['face', 'doozie', 'pixie']] },
        { goc: 't1.l3', focus: F(A + 1.72, 0.72, -1.35, 2.35, -3, 6), do: [['pose', 'doozie', 'gasp', [A + 1.7, 1.2], true], ['delay', 1500, ['pose', 'doozie', 'pointAt', [A + 1.35, -0.2], true]], ['pose', 'pixie', 'idle', [A + 1.2, 1.2]], ...gamDep(3)] },
        { goc: 't1.l4', focus: F(A + 1.36, 0.50, -1.2, 1.9, 2, 7), do: [['pose', 'pixie', 'idle', [A + 1.3, 1.4], true], ['pose', 'doozie', 'idle', [A + 1.4, 0.4]]] },
        { goc: 't1.l5', focus: F(A + 0.1, 0.70, -1.3, 2.95, 0, 8), do: [['pose', 'sao', 'pointAt', [A - 0.4, 0.4], true], ['glow', 'hat', 0.6, 700, 0], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2200, rate: 9, area: [0.08, 0.06, 0.05] }]], ['pose', 'com', 'bendPull', [A - 0.4, -0.6]]] },
        { goc: 't1.l6', focus: F(A - 1.05, 0.72, -1.15, 2.35, -3, 6), do: [['pose', 'com', 'cheer', [A - 0.7, 1.6], true], ['delay', 1300, ['pose', 'com', 'pointAt', [A + 0.4, 0.2], true]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Thói quen gặm dép',
      camera: { target: [A + 0.35, 0.98, -1.2], yaw: 0, pitch: 5, dist: 4.6, fov: 41 }, close: F(A + 0.7, 0.72, -1.2, 2.9), travelMs: 1800,
      startActors: { com: { x: A - 1.36, z: -1.12, yaw: 55 }, pixie: { x: PX[0], z: PX[1], yaw: -35 }, doozie: { x: A + 2.12, z: -1.55, yaw: -28 }, sao: { x: A - 0.92, y: 1.08, z: -1.42, yaw: 12 }, butlong: { x: A - 2.05, y: 0.88, z: -2.1, yaw: 25 } },
      setup: [...yen, ['drop', 'pixie'], ['show', 'dep/xo'], ['put', 'dep', 'ghedep', [0, 6, 0], 600, 0.12], ['put', 'xuong', XTRONG, XR, 0, 0], ['show', 'hat'], ['put', 'hat', HAT, HR, 0, 0]],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 0, den: 3 }, { goc: 't2.c2', at: 'sao', d: [0, 0.3, 0], tu: 3 }],
      beats: [
        { goc: 't2.l1', do: [['pose', 'pixie', 'idle', [A - 0.1, -0.3]]] },
        { goc: 't2.l2', focus: F(A + 1.72, 0.74, -1.35, 2.35, -3, 6), do: [['pose', 'doozie', 'holdShow', [A + 1.8, 1.4], true], ['delay', 1900, ['pose', 'doozie', 'pointAt', [A + 1.35, -0.1], true]], ['pose', 'pixie', 'idle', [A + 0.4, 0.4]]] },
        { goc: 't2.l3', focus: F(A + 1.02, 0.46, -1.2, 2.0, 2, 8), do: [['pose', 'pixie', 'bendPull', [A + 0.6, 0.6], true], ['delay', 1500, ['pose', 'pixie', 'idle', [A + 0.7, 1.0], true]], ['pose', 'doozie', 'idle', [A + 1.4, 0.4]]] },
        { goc: 't2.l4', focus: F(A + 0.22, 0.78, -1.35, 2.9, 0, 7), do: [['fly', 'butlong', [A + 0.22, 0.72, -1.95], [A - 0.1, 0.8], 2.0], ['delay', 700, ['pose', 'butlong', 'pointAt', [A - 0.3, 0.6], true]], ['delay', 1500, ['put', 'xuong', { at: 'ghegio', d: [0.10, 0.42, 0.12] }, [0, 10, 40], 700, 0.02]], ['delay', 1500, ['glow', 'xuong', 0.35, 600, 0]], ['delay', 1700, ['emit', 'sparkle', 'xuong', { ms: 1800, rate: 9, area: [0.12, 0.08, 0.04] }]], ['pose', 'com', 'gasp', [A - 0.6, 0.4]]] },
        { goc: 't2.l5', focus: F(A - 0.88, 0.84, -1.35, 2.4, 0, 6), do: [['pose', 'sao', 'pointAt', [A - 0.6, 0.6], true], ['delay', 1300, ['pose', 'sao', 'cheer', [A - 0.7, 1.8], true]], ['fly', 'butlong', [A - 2.05, 0.88, -2.1], [A - 1.0, 1.5], 2.0], ['put', 'xuong', { at: 'ghegio', d: [0.10, 0.42, 0.12] }, [0, 10, 40], 0, 0], ['pose', 'com', 'idle', [A - 0.5, 0.6]]] },
        { goc: 't2.l6', focus: F(A - 1.0, 0.70, -1.15, 2.3, 0, 6), do: [['glow', 'xuong', 0.0, 300, 0.35], ['pose', 'com', 'reachTouch', [A - 0.4, -0.7]], ['put', 'xuong', { at: 'com', d: [0.10, -0.16, 0.20] }, [0, 0, 0], 800, 0.25], ['delay', 850, ['hold', 'com', 'xuong', { offset: [0, 0.03, 0.2] }]], ['delay', 860, ['pose', 'com', 'holdShow', [A - 0.7, 1.4], true]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Đưa khúc gặm',
      camera: { target: [A + 0.45, 0.98, -1.2], yaw: 0, pitch: 5, dist: 4.4, fov: 41 }, close: F(A + 0.8, 0.66, -1.2, 2.6), travelMs: 1800,
      startActors: { com: { x: A + 0.62, z: -1.98, yaw: 25 }, pixie: { x: PX[0], z: PX[1], yaw: -12 }, doozie: { x: A + 2.12, z: -1.55, yaw: -28 }, sao: { x: A - 2.75, y: 1.08, z: -1.36, yaw: 18 }, butlong: { x: A - 2.36, y: 0.85, z: -2.08, yaw: 25 } },
      setup: [...yen, ['drop', 'pixie'], ['drop', 'com'], ['drop', 'doozie'], ['glow', 'xuong', 0, 0], ['show', 'dep/xo'], ['put', 'dep', 'ghedep', [0, 6, 0], 0, 0], ['put', 'xuong', { at: 'ghexuong', d: [0, 0.045, 0] }, [0, -12, 0], 500, 0.1], ['show', 'hat'], ['put', 'hat', HAT, HR, 0, 0]],
      cham: [{ goc: 't3.c1', at: 'pixie', d: [0, 0.36, 0], tu: 2 }, { goc: 't3.c2', at: 'gam', d: [-0.34, 0.12, 0.2], tu: 3 }],
      beats: [
        { goc: 't3.l1', do: [['delay', 700, ['pose', 'com', 'pointAt', [A + 0.5, 0.4]]], ['pose', 'pixie', 'idle', nhin(PX, -12)], ['delay', 900, ['emit', 'sparkle', { at: 'ghexuong', d: [0, 0.1, 0.05] }, { n: 6, area: [0.15, 0.05, 0.03] }]]],
          interactive: { type: 'drag', goc: 't3.v1', focus: F(A + 0.62, 0.56, -1.2, 2.35, 0, 9), settleMs: 500, items: [
            { prop: 'xuong', to: mom(PX, SAN, -12), rot: [0, -12, 0], size: 88, goalSize: 84, snap: 48 },
            { prop: 'dep', sai: true, to: mom(PX, SAN, -12), rot: [0, 6, 0], size: 84, snap: 48, grab: [0, 0.05, 0] }],
            onDone: [['hold', 'pixie', 'xuong', NGAM], ['pose', 'pixie', 'idle', nhin(PX, -12), true], ['pose', 'com', 'cheer', [A + 0.7, 1.6]], ['pose', 'doozie', 'clap', [A + 1.8, 1.4]], ['fx', { at: 'pixie', d: [0, 0.2, 0.2] }]] } },
        { goc: 't3.l2', focus: F(A + 0.42, 0.62, -1.25, 2.55, 0, 8), do: [['drop', 'com'], ['hold', 'pixie', 'xuong', NGAM], ['pose', 'pixie', 'idle', nhin(PX, -12), true], ...gam(5), ['pose', 'com', 'reachTouch', [A + 0.0, -0.9]], ['delay', 1500, ['put', 'dep', TRENGIO, [-6, 8, 0], 1000, 0.3]], ['delay', 2550, ['hide', 'dep/xo']], ['delay', 2550, ['emit', 'sparkle', TRENGIO, { n: 14, area: [0.15, 0.06, 0.08] }]], ['delay', 2700, ['pose', 'com', 'idle', [A + 0.5, 1.0]]]] },
        { goc: 't3.l3', focus: F(A + 0.78, 0.54, -1.25, 2.45, 0, 8), do: [...xongDep, ...vay(PX, SAN, -62, 11), ...gam(6), ['emit', 'hearts', { at: 'pixie', d: [0, 0.25, 0] }, { ms: 2400, rate: 2, area: [0.15, 0.05, 0.05] }], ['pose', 'com', 'clap', [A + 0.9, 0.6]], ['pose', 'doozie', 'idle', [A + 1.5, 0.4]]] },
        { goc: 't3.l4', focus: F(A - 0.38, 0.31, -1.15, 1.65, 0, 9), do: [...yen, ...xongDep, ['pose', 'pixie', 'idle', nhin(PX, -20)], ['glow', 'hat', 0.8, 900, 0], ['fx', 'hat'], ['emit', 'light', 'hat', { ms: 2200, rate: 6, area: [0.08, 0.06, 0.04] }], ['delay', 800, ['put', 'hat', { at: 'gam', d: [0.02, 0.10, 0.34] }, [0, 0, 0], 1000, 0.04]]] },
        { goc: 't3.l5', focus: F(A + 1.3, 0.50, -1.2, 1.9, 2, 7), do: [...yen, ['pose', 'pixie', 'idle', [A + 1.25, 1.4], true], ...gam(5), ['pose', 'doozie', 'clap', [A + 1.5, 1.0]], ['pose', 'com', 'idle', [A + 0.9, 0.8]]] },
        { goc: 't3.l6', focus: F(A + 1.5, 0.74, -1.4, 2.65, -2, 6), do: [...yen, ['put', 'dep', { at: 'doozie', d: [-0.08, -0.22, 0.24] }, [30, -20, 0], 900, 0.45], ['delay', 950, ['hold', 'doozie', 'dep', OM]], ['pose', 'doozie', 'cheer', [A + 1.6, 1.4], true], ['delay', 960, ['pose', 'doozie', 'holdShow', [A + 1.6, 1.4], true]], ['put', 'hat', { at: 'com', d: [0.06, -0.10, 0.24] }, [0, 0, 0], 1100, 0.3], ['delay', 1150, ['hold', 'com', 'hat']], ['delay', 1160, ['pose', 'com', 'holdShow', [A + 0.9, 1.4]]]] },
      ] },
    { zone: 'b', light: 'golden', title: 'Thói quen mới tốt hơn',
      camera: { target: [B + 0.35, 1.32, -1.7], yaw: 0, pitch: 4, dist: 5.6, fov: 41 }, close: F(B + 0.3, 0.98, -1.7, 3.4), travelMs: 5400,
      startActors: { baccu: { x: B + 0.60, z: -2.02, yaw: -5 }, doozie: { x: B - 0.32, z: -1.92, yaw: 18 }, com: { x: B + 1.34, z: -1.76, yaw: -12 }, pixie: { x: B + 2.05, z: -1.72, yaw: -25 }, sao: { x: B - 1.62, y: 1.04, z: -1.55, yaw: 20 }, butlong: { x: B + 3.0, y: 1.25, z: -0.42, yaw: -25 } },
      setup: [...yen, ['drop', 'com'], ['hide', 'hat'], ['hide', 'dep/xo'], ['hold', 'pixie', 'xuong', NGAM], ['hold', 'doozie', 'dep', OM], ['put', 'bong', 'dondo', [0, 0, 0], 0, 0]],
      cham: [{ goc: 't4.c1', at: 'baccu', d: [0, 0.52, 0], tu: 0 }, { goc: 't4.c2', at: 'doozie', d: [0, 0.42, 0], tu: 1 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'baccu', 'holdShow', [B + 0.5, 1.4], true], ['delay', 2000, ['pose', 'baccu', 'wave', [B + 0.5, 1.4], true]], ['pose', 'doozie', 'holdShow', [B + 0.3, 0.6]], ['pose', 'com', 'idle', [B + 0.9, 0.6]]] },
        { goc: 't4.l2', focus: F(B - 0.18, 0.94, -1.85, 2.5, 3, 6), do: [['pose', 'doozie', 'holdShow', [B + 0.1, 1.2], true]] },
        { goc: 't4.l3', focus: F(B + 0.55, 1.0, -1.85, 2.6, -2, 5), do: [['pose', 'baccu', 'pointAt', [B + 0.4, 1.4], true], ['delay', 1700, ['pose', 'baccu', 'clap', [B + 0.5, 1.4], true]], ['pose', 'doozie', 'holdShow', [B + 0.3, 0.8]]] },
        { goc: 't4.l4', focus: F(B + 1.38, 0.86, -1.6, 2.45, -2, 6), do: [['pose', 'com', 'gasp', [B + 1.2, 1.6], true], ['delay', 600, ['put', 'bong', { at: 'com', d: [0.0, -0.22, 0.24] }, [0, 0, 0], 800, 0.35]], ['delay', 1430, ['hold', 'com', 'bong']], ['delay', 1440, ['pose', 'com', 'holdShow', [B + 1.2, 1.6], true]]] },
        { goc: 't4.l5', focus: F(B - 1.05, 1.02, -1.7, 2.6, 0, 6), do: [['hold', 'com', 'bong'], ['pose', 'sao', 'pointAt', [B - 1.0, 0.6], true], ['delay', 1200, ['pose', 'sao', 'cheer', [B - 1.0, 1.6], true]], ['pose', 'com', 'holdShow', [B + 0.9, 1.4]], ['pose', 'doozie', 'holdShow', [B - 0.4, 1.2]]] },
        { goc: 't4.l6', focus: F(B - 0.72, 0.92, -1.9, 2.3, 0, 8), do: [['hold', 'com', 'bong'], ['pose', 'doozie', 'holdShow', [B - 0.4, 1.2], true]],
          interactive: { type: 'drag', hint: '🧺 Kéo đôi dép lên giỏ cao!', doneText: '✨ Dép gọn trên giỏ rồi!', focus: F(B - 0.72, 0.92, -1.9, 2.3, 0, 8), settleMs: 600, items: [{ prop: 'dep', to: { at: 'kecao', d: [0.05, 0.205, 0.05] }, rot: [-4, 6, 0], size: 92, goalSize: 90, snap: 56, grab: [0, 0.05, 0], pick: [['drop', 'doozie']] }],
            onDone: [['drop', 'doozie'], ['put', 'dep', { at: 'kecao', d: [0.05, 0.205, 0.05] }, [-4, 6, 0], 0, 0], ['fx', { at: 'kecao', d: [0, 0.35, 0.1] }], ['pose', 'doozie', 'cheer', [B - 0.4, 1.4], true], ['pose', 'baccu', 'clap', [B + 0.4, 1.4]]] } },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { doozie: { x: -2.52, z: -1.85, yaw: 30 }, pixie: { x: -1.66, z: -1.25, yaw: 30 } }, sao: { x: -2.05, y: 1.26, z: -1.65 },
      setup: [...yen, ['drop', 'com'], ['drop', 'doozie'], ['put', 'bong', 'dondo', [0, 0, 0], 0, 0], ['put', 'dep', { at: 'kecao', d: [0.05, 0.205, 0.05] }, [-4, 6, 0], 0, 0], ['hold', 'pixie', 'xuong', NGAM]] }),
  ],
};
