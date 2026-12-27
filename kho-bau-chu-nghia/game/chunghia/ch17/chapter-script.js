// Chương 17 · Thất Bại Là Mẹ Thành Công.  a: bãi cỏ cuối sân bóng chày (x -12) · b: băng ghế của Bác Cú (x 0) · c: đồi thả diều (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, K = [A + 0.55, 0.03, -0.85], NAM = [-38, 0, 0], F = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const HAT0 = [K[0] + 0.24, 0.06, K[2] + 0.2], DUOI = [-36.3, 40.2, 41.3], DUOIGHE = [-20, 72.9, 69.1], TROI = [A + 0.7, 2.5, -2.4];
const cam = { socket: 'FRONT', offset: [0.27, -0.19, 0.16], euler: [-6, 0, -10] };
const nam = (hat = true) => [['call', 'troi', 0], ['put', 'dieu', K, NAM, 0, 0], ['turn', 'dieu/duoingan', DUOI, 0], ...(hat ? [['put', 'hat', HAT0, [0, 0, -14], 0, 0]] : [])];
const sua = [['hide', 'dieu/duoingan'], ['show', 'dieu/duoidai'], ['size', 'dieu/duoidai', 1, 0], ['hide', 'dieu/daylech'], ['show', 'dieu/daythang'], ['turn', 'dieu/daythang', [0, 0, 0], 0]];
const lac = [['turn', 'dieu/than', [0, 0, 3], 110], ['delay', 120, ['turn', 'dieu/than', [0, 0, -3], 160, [0, 0, 3]]], ['delay', 290, ['turn', 'dieu/than', [0, 0, 0], 120, [0, 0, -3]]]];
// sợi dây diều nối cuộn dây với nút buộc; 2 = diều đang bay: đuôi và thân lượn nhẹ
function troi({ cast, world, now }, on) {
  const S = cast.__troi ||= { on: 0, k: 0 }; S.on = on; if (now) S.k = on === 2 ? 1 : 0; if (S.gan) return; S.gan = true;
  const pc = window.pc, u = cast.update, q = new pc.Quat(), o = new pc.Quat(), v = new pc.Vec3(), up = pc.Vec3.UP, ax = new pc.Vec3();
  cast.update = (t, dt) => {
    u(t, dt); const D = world.props.dieu, L = world.props.soi, G = world.props.cuon, w = D?.__wrap; if (!w) return; const d = (dt || 0.016) / 0.7; S.k = S.on === 2 ? Math.min(1, S.k + d) : Math.max(0, S.k - d);
    if (S.k > 0 || !S.yen) { S.yen = S.k <= 0; w.setLocalPosition(Math.sin(t * 0.9) * 0.10 * S.k, Math.sin(t * 1.7) * 0.055 * S.k, 0); w.setLocalEulerAngles(0, 0, Math.sin(t * 1.25) * 5 * S.k); for (const n of ['duoingan', 'duoidai']) { const e = world.P.node(`dieu/${n}`); if (e?.__rest && S.k > 0) { q.setFromEulerAngles(Math.sin(t * 1.4) * 8 * S.k, 0, Math.sin(t * 2.3) * 13 * S.k); e.setLocalRotation(o.mul2(e.__rest.r, q)); } } }
    const co = S.on > 0 && D.enabled && G.enabled; if (L.enabled !== co) L.enabled = co; if (!co) return;
    const a = G.getPosition(); w.getWorldTransform().transformPoint(v.set(0, 0.345, 0.125), v); const dx = v.x - a.x, dy = v.y - a.y, dz = v.z - a.z, n = Math.hypot(dx, dy, dz) || 1;
    ax.set(dz / n, 0, -dx / n); const s = ax.length() || 1e-5; ax.scale(1 / s); q.setFromAxisAngle(ax, Math.acos(Math.max(-1, Math.min(1, dy / n))) * 180 / Math.PI); L.setPosition(a.x, a.y, a.z); L.setRotation(q); L.setLocalScale(1, n, 1);
  };
}
export const CHAPTER_SCRIPT = {
  n: 17, id: 'chunghia-ch17', v: 1, icon: '🪁',
  cast: ['ti', 'may'],
  calls: { troi },
  props: {
    ...dov5(SACH, { zone: 'c' }),
    dieu: { zone: 'b', first: true, scale: 1.2, at: { at: 'bangghe', d: [0, 0.012, 0.05] }, rot: [-16, 0, 0], off: ['duoidai', 'daythang'], hold: cam },
    cuon: { zone: 'a', at: [A + 3.1, 0.08, -2.1], hidden: true, hold: { socket: 'FRONT', offset: [0, 0.0, 0.17], euler: [0, 0, 0] } },
    cuon2: { zone: 'b', model: 'cuon', at: { at: 'bangghe', d: [-0.47, 0.078, 0.02] }, rot: [0, 18, 0] },
    soi: { zone: 'a', first: true, at: [A, 0, 0], hidden: true },
    hat: { at: HAT0, rot: [0, 0, -14], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'morning', title: 'Bãi cỏ cuối sân bóng chày',
      camera: { target: [A + 0.45, 1.16, -1.3], yaw: 0, pitch: 5, dist: 5.6, fov: 41 }, close: { target: [A + 0.8, 0.8, -1.0], yaw: 0, pitch: 6, dist: 3.3, fov: 41 },
      startActors: { com: { x: A - 0.75, z: -1.0, yaw: 38 }, ti: { x: A + 1.9, z: -1.2, yaw: -28 }, may: { x: A + 2.65, z: -1.5, yaw: -35 }, sao: { x: A - 1.35, y: 1.42, z: -1.75, yaw: 25 }, butlong: { x: A + 3.25, y: 1.15, z: -1.75, yaw: -25 } },
      setup: [['call', 'troi', 0], ['hold', 'ti', 'dieu', { offset: [-0.27, -0.19, 0.16], euler: [-6, 0, 10] }], ['turn', 'dieu/duoingan', [0, 0, 0], 0]],
      cham: [{ goc: 't1.c1', at: 'ti', d: [0, 0.42, 0], tu: 2 }, { goc: 't1.c2', at: 'cuon', d: [0, 0.03, 0.05], tu: 2, den: 5 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A + 2.4, 3.6, -2.2], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', HAT0, [0, 0, -14], 2300, 0.5]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', HAT0]], ['delay', 2700, ['pose', 'com', 'gasp', [A + 0.4, 0.2]]]] },
        { goc: 't1.l2', focus: { target: [A + 0.75, 1.12, -1.3], yaw: 0, pitch: 3, dist: 4.4, fov: 41 }, do: [['drop', 'ti'], ['put', 'dieu', [A + 1.05, 1.35, -1.35], [-6, -8, -12], 1300, 0.1], ['delay', 60, ['hold', 'ti', 'cuon']], ['call', 'troi', 2], ['pose', 'ti', 'holdShow', [A + 0.9, 0.9]], ['delay', 1350, ['put', 'dieu', [A + 0.62, 1.52, -1.3], [-6, 6, 24], 900, 0.05]], ['delay', 2300, ['put', 'dieu', [A + 0.85, 1.42, -1.25], [-6, -6, -26], 600, 0]], ['delay', 2950, ['call', 'troi', 1]], ['delay', 2950, ['put', 'dieu', K, NAM, 900, 0.18]], ['delay', 3300, ['turn', 'dieu/duoingan', DUOI, 500]], ['delay', 3800, ['emit', 'leaves', { at: K, d: [0, 0.15, 0] }, { n: 7, area: [0.3, 0.05, 0.1] }]], ['delay', 3300, ['pose', 'com', 'gasp', [A + 0.5, 0.2]]], ['delay', 3300, ['pose', 'may', 'gasp', [A + 0.9, 0.2]]]] },
        { goc: 't1.l3', focus: F(A + 1.88, 0.72, -1.1, 2.5, 0), do: [['pose', 'ti', 'gasp', [A + 1.0, 1.4], true], ['delay', 1700, ['pose', 'ti', 'holdShow', [A + 1.3, 1.2], true]], ['pose', 'may', 'idle', 'ti']] },
        { goc: 't1.l4', focus: F(A + 2.4, 0.74, -1.3, 2.5, -2), do: [['pose', 'may', 'pointAt', [A + 1.6, 0.9], true], ['delay', 1500, ['pose', 'may', 'wave', [A + 1.8, 1.4], true]], ['pose', 'ti', 'idle', [A + 2.3, 0.9]]] },
        { goc: 't1.l5', focus: F(A + 0.8, 0.56, -0.95, 3.1, 0, 10), do: [['fly', 'sao', [A - 0.12, 1.02, -1.15], [A + 0.5, 0.6], 2.2], ['delay', 900, ['pose', 'sao', 'pointAt', [A + 0.7, 0.2], true]], ['delay', 600, ['glow', 'hat', 0.6, 700, 0]], ['delay', 700, ['emit', 'sparkle', 'hat', { ms: 2200, rate: 9, area: [0.07, 0.05, 0.04] }]], ['pose', 'com', 'idle', [A + 0.3, 0.4]]] },
        { goc: 't1.l6', focus: F(A - 0.6, 0.64, -0.95, 2.3, 0), do: [['pose', 'com', 'cheer', [A - 0.2, 1.8], true], ['delay', 1200, ['pose', 'com', 'pointAt', [A + 0.6, 0.4], true]], ['fly', 'sao', [A - 1.35, 1.02, -1.6], [A - 0.4, 1]], ['pose', 'ti', 'idle', [A + 0.6, 0.8]]] },
      ] },
    { zone: 'a', light: 'cloudy', title: 'Nhìn kỹ con diều',
      camera: { target: [A + 0.45, 1.06, -1.2], yaw: 0, pitch: 5, dist: 4.7, fov: 41 }, close: { target: [A + 0.5, 0.8, -1.0], yaw: 0, pitch: 6, dist: 3.2, fov: 41 }, travelMs: 2200, carry: ['cuon'],
      startActors: { com: { x: A - 0.2, z: -0.62, yaw: 55 }, ti: { x: A + 1.9, z: -1.2, yaw: -28 }, may: { x: A + 2.65, z: -1.5, yaw: -35 }, sao: { x: A - 1.35, y: 1.05, z: -1.6, yaw: 25 }, butlong: { x: A + 1.0, y: 0.78, z: -1.95, yaw: -10 } },
      setup: [...nam(), ['hold', 'ti', 'cuon']],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 3 }, { goc: 't2.c2', at: 'ti', d: [0, 0.42, 0], tu: 1, den: 2 }],
      beats: [
        { goc: 't2.l1', do: [['pose', 'com', 'bendPull', [A + 0.25, 0.9]], ['delay', 900, ['attach', 'hat', 'dieu/than', [0.02, -0.19, 0.02], [0, 0, -14]]], ['delay', 900, ['turn', 'dieu/duoingan', [0, 0, 0], 400, DUOI]], ['delay', 900, ['put', 'dieu', { at: 'com', d: [0.27, -0.36, 0.26] }, [0, 10, 0], 600, 0.05]], ['delay', 1550, ['hold', 'com', 'dieu']], ['delay', 1500, ['pose', 'com', 'holdShow', [A + 0.1, 1.6]]]] },
        { goc: 't2.l2', focus: F(A + 2.12, 0.7, -1.15, 2.3, 0), do: [['pose', 'ti', 'gasp', [A + 1.4, 1.6], true], ['delay', 1500, ['pose', 'ti', 'idle', [A + 1.3, 1.4], true]], ['face', 'may', 'ti']] },
        { goc: 't2.l3', focus: F(A + 2.2, 0.74, -1.3, 2.5, -2), do: [['pose', 'may', 'wave', [A + 1.9, 1.3], true], ['delay', 1500, ['pose', 'may', 'pointAt', [A + 1.2, 0.6], true]], ['pose', 'ti', 'idle', [A + 2.3, 0.9]]] },
        { goc: 't2.l4', focus: F(A + 0.78, 0.66, -0.85, 3.1, 0), do: [['fly', 'butlong', [A + 0.78, 0.92, -0.75], [A + 0.5, 1.6], 2.4], ['delay', 1300, ['pose', 'butlong', 'wave', [A + 0.6, 1.6], true]], ['delay', 2700, ['pose', 'butlong', 'pointAt', [A + 0.1, 0.2], true]], ['pose', 'com', 'holdShow', [A + 0.25, 1.2]]] },
        { goc: 't2.l5', focus: F(A - 0.38, 0.42, -0.7, 2.0, 0), do: [['fly', 'sao', [A - 0.92, 0.6, -0.95], [A - 0.3, 0.9], 2.2], ['fly', 'butlong', [A + 0.98, 0.5, -0.8], [A + 0.6, 1.4], 1.6], ['delay', 900, ['pose', 'sao', 'pointAt', [A - 0.1, 0.2], true]], ['delay', 1000, ['turn', 'dieu/duoingan', [0, 0, 16], 260]], ['delay', 1300, ['turn', 'dieu/duoingan', [0, 0, 0], 400, [0, 0, 16]]], ['delay', 1900, ['glow', 'dieu/daylech', 0.5, 400, 0]], ['delay', 2700, ['glow', 'dieu/daylech', 0, 500, 0.5]], ['pose', 'com', 'holdShow', [A - 0.1, 1.6]]] },
        { goc: 't2.l6', focus: F(A + 0.8, 0.62, -0.85, 3.1, 0), do: [['pose', 'com', 'holdShow', [A + 0.1, 1.6], true], ['pose', 'sao', 'cheer', [A - 0.5, 1.6]], ['pose', 'ti', 'idle', [A + 0.6, 0.6]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Tìm chỗ sai trên diều',
      camera: { target: [A + 0.45, 1.06, -1.2], yaw: 0, pitch: 5, dist: 4.5, fov: 41 }, close: { target: [A + 0.6, 0.78, -1.0], yaw: 0, pitch: 7, dist: 3.1, fov: 41 }, travelMs: 2200, carry: ['cuon', 'dieu'],
      startActors: { com: { x: A - 0.2, z: -0.62, yaw: 60 }, ti: { x: A + 1.9, z: -1.2, yaw: -28 }, may: { x: A + 2.65, z: -1.5, yaw: -35 }, sao: { x: A - 1.15, y: 1.25, z: -1.5, yaw: 25 }, butlong: { x: A + 1.42, y: 1.0, z: -2.25, yaw: -15 } },
      setup: [...nam(), ['hold', 'ti', 'cuon']],
      cham: [{ goc: 't3.c1', at: 'dieu', d: [0.42, 0.45, 0], tu: 2, den: 4 }, { goc: 't3.c2', at: 'hat', d: [0, 0.05, 0.05], tu: 3, den: 4 }],
      beats: [
        { goc: 't3.l1', do: [['pose', 'com', 'pointAt', [A + 0.5, 0.1]], ['face', 'ti', [A + 0.8, 0]]] },
        { goc: 't3.l2', focus: F(A + 0.42, 0.42, -0.85, 2.05, 0, 13), do: [['pose', 'com', 'reachTouch', [A + 0.6, -0.5]]],
          interactive: { type: 'tap', goc: 't3.v1', focus: F(K[0] + 0.1, 0.32, -0.9, 1.75, 0, 13), targets: [
            { at: { at: K, d: [0.10, 0.02, 0.07] }, size: 62, do: [['hide', 'dieu/duoingan'], ['show', 'dieu/duoidai'], ['turn', 'dieu/duoidai', DUOI, 0], ['size', 'dieu/duoidai', 1, 900, [0.7, 0.15, 0.7]], ['emit', 'sparkle', { at: K, d: [0.3, 0.05, 0.25] }, { ms: 900, rate: 14, area: [0.25, 0.03, 0.15] }]] },
            { at: { at: K, d: [-0.18, 0.31, -0.06] }, size: 62, do: [['hide', 'dieu/daylech'], ['show', 'dieu/daythang'], ['turn', 'dieu/daythang', [0, 0, 0], 700, [0, 0, -48]], ['fx', { at: K, d: [0, 0.35, -0.05] }]] },
            { at: { at: K, d: [0.19, 0.35, -0.27] }, size: 58, sai: true, do: lac }, { at: { at: K, d: [0.0, 0.52, -0.41] }, size: 58, sai: true, do: lac }],
            onDone: [...sua, ['turn', 'dieu/duoidai', DUOI, 0], ['pose', 'com', 'cheer', [A + 0.2, 1.8]], ['pose', 'ti', 'gasp', [A + 1, 1]]] } },
        { goc: 't3.l3', focus: { target: [A + 0.85, 1.36, -1.2], yaw: 0, pitch: 0, dist: 5.7, fov: 42 }, do: [...sua, ['put', 'hat', { at: K, d: [0.45, 0.05, 0.3] }, [0, 0, -14], 0, 0], ['attach', 'hat', 'dieu/duoidai', [0.03, -0.62, 0.05], [0, 0, -14]], ['turn', 'dieu/duoidai', [0, 0, 0], 900, DUOI], ['call', 'troi', 2], ['put', 'dieu', TROI, [-4, 0, 8], 2600, 0.15], ['pose', 'ti', 'holdShow', [A + 1.1, 0.6]], ['delay', 1500, ['pose', 'com', 'cheer', [A + 0.2, 1.5]]], ['delay', 1500, ['pose', 'may', 'clap', [A + 2.0, 1]]]] },
        { goc: 't3.l4', focus: F(A + 0.78, 0.6, -0.8, 3.0, 0, 8), do: [['put', 'hat', [A + 0.42, 0.06, -0.35], [0, 0, -14], 1300, 0.1], ['delay', 1350, ['fx', [A + 0.42, 0.1, -0.35]]], ['delay', 1300, ['glow', 'hat', 0.8, 700, 0]], ['delay', 1400, ['emit', 'light', 'hat', { ms: 2000, rate: 6, area: [0.08, 0.06, 0.04] }]], ['delay', 1100, ['pose', 'com', 'gasp', [A + 0.35, 0.6]]]] },
        { goc: 't3.l5', focus: { target: [A + 1.2, 1.36, -1.2], yaw: 0, pitch: -1, dist: 5.3, fov: 42 }, do: [['pose', 'ti', 'cheer', [A + 1.4, 1.8], true], ['pose', 'may', 'cheer', [A + 2.1, 1.6]]] },
        { goc: 't3.l6', focus: F(A + 2.2, 0.76, -1.3, 2.5, -2), do: [['pose', 'may', 'clap', [A + 2.0, 1.6], true], ['delay', 1300, ['pose', 'may', 'pointAt', [A + 1.6, 1.0], true]], ['pose', 'ti', 'holdShow', [A + 2.2, 1.0]], ['put', 'hat', { at: 'com', d: [0.02, -0.12, 0.26] }, [0, 0, 0], 900, 0.25], ['delay', 950, ['hold', 'com', 'hat']], ['delay', 960, ['pose', 'com', 'holdShow', [A + 0.1, 1.8]]]] },
      ] },
    { zone: 'b', light: 'golden', title: 'Băng ghế của Bác Cú',
      camera: { target: [B + 0.35, 1.14, -1.6], yaw: 0, pitch: 5, dist: 5.2, fov: 41 }, close: { target: [B + 0.3, 0.8, -1.4], yaw: 0, pitch: 6, dist: 3.4, fov: 41 }, travelMs: 5600,
      startActors: { baccu: { x: B + 1.95, z: -1.45, yaw: -30 }, com: { x: B - 1.2, z: -1.2, yaw: 30 }, ti: { x: B - 0.5, z: -1.4, yaw: 25 }, may: { x: B + 2.75, z: -1.2, yaw: -40 }, sao: { x: B - 2.15, y: 1.12, z: -1.3, yaw: 25 }, butlong: { x: B + 3.5, y: 1.15, z: -1.5, yaw: -25 } },
      setup: [['hide', 'hat'], ...sua],
      leave: [['call', 'troi', 0], ['hide', 'cuon'], ['put', 'dieu', { at: 'bangghe', d: [0, 0.012, 0.05] }, [-16, 0, 0], 5300, 0.9]],
      cham: [{ goc: 't4.c1', at: 'dieu', d: [-0.4, 0.6, 0], tu: 1 }, { goc: 't4.c2', at: 'ti', d: [0, 0.42, 0], tu: 2 }],
      beats: [
        { goc: 't4.l1', do: [['turn', 'dieu/duoidai', DUOIGHE, 500], ['pose', 'baccu', 'holdShow', [B + 0.9, 1.4], true], ['delay', 2100, ['pose', 'baccu', 'pointAt', [B + 0.7, 0.4], true]], ['face', 'com', [B + 0.4, 0.6]], ['face', 'ti', [B + 0.9, 0.4]]] },
        { goc: 't4.l2', focus: F(B - 0.2, 0.74, -1.5, 2.4, 3), do: [['pose', 'ti', 'pointAt', [B + 0.5, 0], true], ['delay', 1500, ['pose', 'ti', 'holdShow', [B - 0.1, 1.4], true]]] },
        { goc: 't4.l3', focus: F(B + 1.92, 0.78, -1.5, 2.5, 0), do: [['pose', 'baccu', 'clap', [B + 1.2, 1.4], true], ['delay', 1500, ['pose', 'baccu', 'wave', [B + 1.2, 1.4], true]]] },
        { goc: 't4.l4', focus: F(B - 1.15, 0.8, -1.4, 2.7, 3), do: [['pose', 'com', 'pointAt', [B - 2.0, 0], true], ['delay', 1700, ['pose', 'com', 'holdShow', [B - 0.9, 1.6], true]], ['pose', 'ti', 'idle', [B - 0.8, 0.8]]] },
        { goc: 't4.l5', focus: F(B - 1.45, 0.8, -1.3, 2.8, 2), do: [['pose', 'sao', 'pointAt', [B - 1.4, 0.8], true], ['delay', 1200, ['pose', 'sao', 'cheer', [B - 1.5, 1.6], true]], ['pose', 'com', 'idle', [B - 1.4, 0.8]]] },
        { goc: 't4.l6', focus: F(B - 0.8, 0.72, -1.25, 2.5, 0), do: [['pose', 'com', 'cheer', [B - 0.8, 1.8], true], ['delay', 1600, ['pose', 'com', 'holdShow', [B + 0.2, 1.4], true]], ['pose', 'ti', 'cheer', [B - 0.2, 1.4]], ['delay', 600, ['pose', 'baccu', 'clap', [B + 0.8, 1.2]]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, ban: { ti: { x: -1.92, z: -1.22, yaw: 35 }, may: { x: 2.68, z: -1.25, yaw: -35 } }, sao: { x: -2.1, y: 1.28, z: -1.5 } }),
  ],
};
