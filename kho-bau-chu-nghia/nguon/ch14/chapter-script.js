// Chương 14 · Lời Nói Chẳng Mất Tiền Mua.  a: Đảo Ngon Miệng, quầy hồng của Đậu và quầy xanh của Nếp xoay mặt vào nhau (x -12) · b: giữa quảng trường, tháp đồng hồ bánh tầng (x 0) · c: đài phun nước bánh vòng (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, HAT = { at: 'be', d: [0, 0.07, 0] };
const DAU = { x: A - 2.99, z: -2.25, yaw: 34 }, NEP = { x: A + 2.99, z: -2.25, yaw: -34 };
// chỗ khách đứng: Q hàng trước quầy Nếp, P bên quầy Đậu
const Q = [[A + 1.50, -1.72], [A + 0.86, -1.80], [A + 0.24, -1.66], [A - 0.36, -1.50]], P = [[A - 1.28, -2.62], [A - 0.88, -2.06], [A - 0.42, -1.52]], D1 = [A - 1.28, -2.45];
const nep_ = [A + 2.7, 0.2], dau_ = [A - 2.7, 0.0];      // quay ba phần tư về phía quầy mà vẫn thấy mặt
const at = (q, yaw) => ({ x: q[0], z: q[1], yaw });
const HANG = { na: at(Q[0], 58), khach1: at(Q[1], 58), bap: at(Q[2], 58) };
const lac = (p, a = 7) => [a, -a, a * 0.7, -a * 0.7, 0].map((r, i) => ['delay', i * 80, ['turn', p, [0, 0, r], 75]]);
// một lượt chọn: hai thẻ hiện lên quầy; chạm thẻ dịu thì thẻ sáng, thẻ cộc cất đi
const hienThe = (k) => ['a', 'b'].flatMap((c, i) => [['show', `cau${k}${c}`], ['size', `cau${k}${c}`, 0.05, 0], ['delay', 200 + i * 220, ['size', `cau${k}${c}`, 1, 420, 0.05]]]);
const giauThe = (...ks) => ks.flatMap((k) => [['hide', `cau${k}a`], ['hide', `cau${k}b`]]);
const FQ = { target: [A - 2.62, 0.86, -1.74], yaw: 22, pitch: 7, dist: 2.86, fov: 40 };
const FK = (k) => (k < 2 ? FQ : { ...FQ, target: [A - 2.5, 0.86, -1.74], dist: 3.15 });
const luot = (k, onDone) => ({ type: 'tap', goc: `t3.v${k}`, focus: FK(k), settleMs: 900,
  targets: [{ at: { at: `cau${k}a`, d: [0, 0.235, 0] }, size: 140, do: [['emit', 'sparkle', { at: `cau${k}a`, d: [0, 0.24, 0.05] }, { n: 16, area: [0.25, 0.12, 0.03] }], ['glow', `cau${k}a`, 0.35, 300, 0], ['size', `cau${k}a`, 1.1, 260, 1], ['size', `cau${k}b`, 0.02, 320, 1], ['delay', 340, ['hide', `cau${k}b`]], ['pose', 'dau', 'cheer', [A - 1.4, 1.2], true], ['delay', 1200, ['pose', 'dau', 'wave', [A - 1.4, 0.4], true]]] },
    { at: { at: `cau${k}b`, d: [0, 0.235, 0] }, size: 140, sai: true, do: [...lac(`cau${k}b`), ['pose', 'dau', 'gasp', [A - 1.6, 1.2]], ['delay', 1300, ['pose', 'dau', 'idle', [A - 1.6, 1.2]]]] }],
  onDone });
const toi = (id, p, nhin, v = 1.5) => ['walk', id, p, nhin, v];
const kDau = [A - 2.4, 0.6];
const v1 = [toi('khach2', P[0], kDau), ['delay', 1900, ['pose', 'khach2', 'cheer', kDau]]];
const v2 = [toi('bap', P[1], kDau), ['show', 'xu1'], ['put', 'xu1', { at: 'mayxu', d: [-0.015, 0.016, 0] }, [0, 0, 0], 700, 0.25], ['delay', 1800, ['pose', 'bap', 'cheer', kDau]]];
const v3 = [toi('may', P[2], kDau, 2.0), ['delay', 2600, ['pose', 'may', 'wave', kDau]]];
const chuong = [14, -12, 9, -7, 4, 0].map((r, i) => ['delay', 300 + i * 420, ['turn', 'chuong', [0, 0, r], 400]]);
export const CHAPTER_SCRIPT = {
  n: 14, id: 'chunghia-ch14', v: 1, icon: '🍩',
  cast: ['dau', 'nep', 'khach1', 'khach2', 'na', 'bap', 'may'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    hat: { at: HAT, rot: [0, 0, -14], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    cau1a: { zone: 'a', at: 'theP', rot: [0, 38, 0], hidden: true }, cau1b: { zone: 'a', at: 'theT', rot: [0, 38, 0], hidden: true },
    cau2a: { zone: 'a', at: 'theT', rot: [0, 38, 0], hidden: true }, cau2b: { zone: 'a', at: 'theP', rot: [0, 38, 0], hidden: true },
    cau3a: { zone: 'a', at: 'theP', rot: [0, 38, 0], hidden: true }, cau3b: { zone: 'a', at: 'theT', rot: [0, 38, 0], hidden: true },
    dia: { zone: 'a', at: 'mayxu' }, xu1: { zone: 'a', model: 'xu', at: [A - 1.7, 0.62, -1.5], hidden: true },
    chuong: { zone: 'a', at: [A - 1.36, 1.74, -2.10] },
    goi1: { zone: 'a', model: 'goi', at: [A + 1.9, 0.6, -1.9], hidden: true, hold: { socket: 'FRONT', offset: [0, 0.02, 0.2] } },
    goi2: { zone: 'a', model: 'goi', at: [A - 1.7, 0.6, -1.9], hidden: true, hold: { socket: 'FRONT', offset: [0, 0.02, 0.2] } },
    hopbanh: { zone: 'b', at: 'banb', rot: [0, -14, 0] },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'morning', title: 'Hai quầy bánh Đảo Ngon Miệng',
      camera: { target: [A, 1.22, -1.3], yaw: 0, pitch: 4, dist: 5.75, fov: 41 }, close: { target: [A, 0.95, -1.3], yaw: 0, pitch: 6, dist: 4.6, fov: 41 },
      startActors: { com: { x: A - 0.52, z: -0.58, yaw: 20 }, sao: { x: A - 0.62, y: 1.42, z: -1.05, yaw: 10 }, butlong: { x: A + 0.78, y: 1.32, z: -0.72, yaw: -12 }, dau: DAU, nep: NEP, ...HANG, khach2: at(D1, -60) },
      cham: [{ goc: 't1.c1', at: 'dau', d: [0, 0.42, 0], tu: 3 }, { goc: 't1.c2', at: 'nep', d: [0, 0.46, 0], tu: 0 }],
      beats: [
        { goc: 't1.l1', do: [['show', 'hat'], ['put', 'hat', [A + 1.2, 3.5, -2.4], [0, 0, 0], 0, 0], ['delay', 400, ['put', 'hat', HAT, [0, 0, -14], 2300, 0.4]], ['delay', 400, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2750, ['fx', HAT]], ['delay', 2300, ['pose', 'com', 'gasp', [A, 0.6]]], ...chuong] },
        { goc: 't1.l2', focus: { target: [A, 1.12, -1.6], yaw: 0, pitch: 5, dist: 5.0, fov: 41 }, do: [['pose', 'com', 'pointAt', [A - 0.2, 1.6]], ['delay', 500, ['pose', 'dau', 'wave', [A - 1.6, 1.6]]], ['delay', 1500, ['pose', 'nep', 'wave', [A + 1.6, 1.6]]]] },
        { goc: 't1.l3', focus: { target: [A - 2.42, 0.95, -1.9], yaw: 18, pitch: 6, dist: 2.3, fov: 40 }, do: [['pose', 'dau', 'pointAt', [A - 1.3, 0.4], true], ['delay', 1500, ['pose', 'dau', 'gasp', [A - 1.6, 1.0], true]], ['pose', 'khach2', 'gasp', [A - 2.2, 0.0]]] },
        { goc: 't1.l4', focus: { target: [A + 0.35, 0.98, -1.5], yaw: -3, pitch: 5, dist: 4.6, fov: 41 }, do: [['pose', 'dau', 'idle', [A - 1.6, 1.0]], toi('khach2', Q[3], nep_, 1.3), toi('com', [A - 1.12, -1.0], [A - 0.4, 2.0], 1.2), ['delay', 900, ['pose', 'nep', 'holdShow', [A + 1.9, 0.4]]], ['delay', 1300, ['pose', 'na', 'cheer', nep_]]] },
        { goc: 't1.l5', focus: { target: [A - 1.25, 1.02, -1.3], yaw: 8, pitch: 5, dist: 3.2, fov: 40 }, do: [['fly', 'sao', [A - 0.80, 1.0, -0.75], [A - 1.0, 2.4]], ['delay', 500, ['pose', 'sao', 'pointAt', [A - 1.6, 1.0], true]], ['pose', 'com', 'idle', [A - 1.1, 1.6]], ['pose', 'dau', 'idle', [A - 1.9, 1.0]]] },
        { goc: 't1.l6', focus: { target: [A - 1.35, 0.82, -1.2], yaw: 4, pitch: 10, dist: 2.7, fov: 40 }, do: [['pose', 'com', 'cheer', [A - 1.2, 2.2], true], ['delay', 1300, ['pose', 'com', 'clap', [A - 1.7, 1.6], true]], ['delay', 500, ['pose', 'sao', 'cheer', [A - 1.0, 2.4]]], ['pose', 'dau', 'gasp', [A - 1.8, 1.0]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Lời nói dịu dàng',
      camera: { target: [A - 1.5, 1.02, -1.5], yaw: 10, pitch: 5, dist: 4.2, fov: 41 }, close: { target: [A - 1.6, 0.9, -1.4], yaw: 8, pitch: 6, dist: 3.1, fov: 41 }, travelMs: 1800,
      startActors: { com: { x: A - 1.12, z: -1.0, yaw: 25 }, sao: { x: A - 0.80, y: 1.0, z: -0.75, yaw: -5 }, butlong: { x: A + 0.78, y: 1.32, z: -0.72, yaw: -12 }, dau: DAU, nep: NEP, ...HANG, khach2: at(Q[3], 62) },
      setup: [['put', 'hat', HAT, [0, 0, -14], 0, 0]],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 3 }, { goc: 't2.c2', at: 'nep', d: [0, 0.46, 0], tu: 1, den: 2 }],
      beats: [
        { goc: 't2.l1', focus: { target: [A - 2.6, 0.84, -1.95], yaw: 24, pitch: 6, dist: 2.2, fov: 40 }, do: [['pose', 'dau', 'gasp', [A - 1.6, 1.0], true], ['delay', 1500, ['pose', 'dau', 'pointAt', [A - 1.2, 0.6], true]], ['pose', 'com', 'idle', [A - 1.9, 1.0]]] },
        { goc: 't2.l2', focus: { target: [A + 2.62, 0.98, -1.9], yaw: -18, pitch: 6, dist: 2.35, fov: 40 }, do: [['fly', 'butlong', [A + 0.78, 2.5, -0.72], [A, 2.4]], ['pose', 'nep', 'holdShow', [A + 1.7, 0.9], true], ['delay', 1700, ['pose', 'nep', 'wave', [A + 1.7, 0.9], true]], ['pose', 'na', 'cheer', nep_], ['pose', 'khach1', 'clap', nep_]] },
        { goc: 't2.l3', focus: { target: [A + 1.55, 0.94, -1.7], yaw: -8, pitch: 6, dist: 3.4, fov: 40 }, do: [['pose', 'nep', 'reachTouch', [A + 1.7, 0.2]], ['show', 'goi1'], ['put', 'goi1', { at: 'na', d: [0.03, -0.06, 0.24] }, [0, 40, 0], 900, 0.2], ['delay', 950, ['hold', 'na', 'goi1']], ['delay', 960, ['pose', 'na', 'holdShow', [A + 2.0, 1.4]]], ['delay', 1100, ['pose', 'nep', 'cheer', [A + 1.7, 0.9]]], ['pose', 'khach1', 'clap', [A + 1.8, 1.4]], ['pose', 'bap', 'cheer', [A + 1.2, 1.4]], ['pose', 'khach2', 'clap', [A + 0.6, 1.4]], ['delay', 1200, ['emit', 'hearts', [A + 1.2, 1.35, -1.5], { ms: 2400, rate: 5, area: [0.7, 0.1, 0.1] }]]] },
        { goc: 't2.l4', focus: { target: [A - 0.75, 0.94, -0.95], yaw: 4, pitch: 11, dist: 2.7, fov: 40 }, do: [['fly', 'butlong', [A - 0.28, 0.98, -0.68], [A - 0.4, 2.6], 1.8], ['delay', 900, ['pose', 'butlong', 'cheer', [A - 0.4, 2.6], true]], ['delay', 2100, ['pose', 'butlong', 'wave', [A - 0.4, 2.6], true]], ['pose', 'com', 'idle', [A - 0.6, 1.4]], ['delay', 700, ['glow', 'hat', 0.6, 700, 0]], ['pose', 'dau', 'idle', [A - 1.4, 0.6]]] },
        { goc: 't2.l5', focus: { target: [A - 1.4, 0.80, -1.2], yaw: 6, pitch: 10, dist: 2.5, fov: 40 }, do: [['pose', 'com', 'holdShow', [A - 1.3, 2.4], true], ['delay', 1500, ['pose', 'com', 'cheer', [A - 1.3, 2.4], true]], ['pose', 'dau', 'cheer', [A - 1.6, 0.8]]] },
        { goc: 't2.l6', focus: { target: [A - 1.5, 0.98, -1.15], yaw: 8, pitch: 5, dist: 2.9, fov: 40 }, do: [['pose', 'sao', 'pointAt', [A - 1.9, 0.6], true], ['delay', 1500, ['pose', 'sao', 'cheer', [A - 0.9, 2.4], true]], ['pose', 'com', 'clap', [A - 1.5, 2.0]], ['pose', 'dau', 'idle', [A - 1.6, 0.8]]] },
      ] },
    { zone: 'a', light: 'golden', title: 'Chọn câu dịu dàng',
      camera: { target: [A - 1.7, 1.04, -1.6], yaw: 16, pitch: 5, dist: 4.0, fov: 41 }, close: { ...FQ }, travelMs: 2200,
      startActors: { com: { x: A - 3.95, z: -1.12, yaw: 35 }, sao: { x: A - 1.30, y: 1.24, z: -1.35, yaw: 20 }, butlong: { x: A + 1.2, y: 1.28, z: -0.62, yaw: -14 }, dau: DAU, nep: NEP, na: at(Q[0], 58), khach1: at(Q[1], 58), bap: at(Q[2], 58), khach2: at(Q[3], 62), may: { x: A - 6.6, z: 0.36, yaw: 90 } },
      setup: [['put', 'hat', HAT, [0, 0, -14], 0, 0], ['show', 'goi1'], ['hold', 'na', 'goi1'], ...giauThe(1, 2, 3), ['hide', 'xu1']],
      cham: [{ goc: 't3.c1', at: 'dau', d: [0, 0.42, 0], tu: 5 }, { goc: 't3.c2', at: 'nep', d: [0, 0.46, 0], tu: 4 }, { goc: 't3.c3', at: 'may', d: [0, 0.46, 0], tu: 4, den: 6 }],
      beats: [
        { goc: 't3.l1', do: [['pose', 'dau', 'idle', [A - 1.6, 1.2]], ...hienThe(1), ['delay', 500, ['pose', 'com', 'pointAt', [A - 2.6, 0.2]]]] },
        { goc: 't3.l2', focus: FQ, do: [['show', 'cau1a'], ['show', 'cau1b'], ['size', 'cau1a', 1, 0], ['size', 'cau1b', 1, 0], ['pose', 'com', 'idle', [A - 2.4, 1.6]], ['fly', 'sao', [A - 1.24, 1.30, -2.32], [A - 1.0, 1.6]], ['delay', 700, ['pose', 'sao', 'pointAt', [A - 1.6, 0.6], true]]], interactive: luot(1, v1) },
        { text: 'Chạm thẻ nói dịu dàng nhé!', speaker: 'Sao Ước', focus: FK(2), do: [...giauThe(1), ['pose', 'dau', 'idle', [A - 1.6, 1.2]], ...v1, ...hienThe(2)], interactive: luot(2, v2) },
        { text: 'Chạm thẻ nói dịu dàng nhé!', speaker: 'Sao Ước', focus: FK(3), do: [...giauThe(1, 2), ['pose', 'dau', 'idle', [A - 1.6, 1.2]], ...v2, ...hienThe(3)], interactive: luot(3, v3) },
        { goc: 't3.l3', focus: { target: [A - 1.65, 0.98, -1.65], yaw: 12, pitch: 5, dist: 3.9, fov: 41 }, do: [...giauThe(1, 2, 3), ...v3, ['pose', 'dau', 'wave', [A - 1.4, 0.8]], ['show', 'goi2'], ['put', 'goi2', { at: 'khach2', d: [-0.05, -0.05, 0.22] }, [0, -40, 0], 900, 0.2], ['delay', 950, ['hold', 'khach2', 'goi2']], ['delay', 960, ['pose', 'khach2', 'holdShow', [A - 1.6, 1.4]]], ['delay', 700, ['emit', 'hearts', [A - 1.4, 1.4, -1.8], { ms: 2400, rate: 5, area: [0.7, 0.1, 0.1] }]]] },
        { goc: 't3.l4', focus: { target: [A - 2.72, 0.93, -1.9], yaw: 10, pitch: 6, dist: 2.0, fov: 40 }, do: [['pose', 'dau', 'cheer', [A - 1.4, 1.2], true], ['delay', 1500, ['pose', 'dau', 'holdShow', [A - 1.4, 1.2], true]], ['pose', 'com', 'cheer', [A - 2.4, 1.6]]] },
        { goc: 't3.l5', focus: { target: [A + 0.2, 1.08, -1.6], yaw: 0, pitch: 5, dist: 5.1, fov: 41 }, do: [['pose', 'nep', 'cheer', [A + 1.7, 0.9], true], ['delay', 1300, ['pose', 'nep', 'wave', [A + 1.7, 0.9], true]], ['pose', 'dau', 'wave', [A - 1.4, 1.0]], ['pose', 'khach1', 'cheer', nep_], ['pose', 'bap', 'cheer', [A - 1.2, 1.4]], ['pose', 'may', 'clap', [A - 0.8, 1.4]], ['fly', 'sao', [A - 0.75, 1.5, -1.6], [A, 2.4]], toi('com', [A + 0.46, -0.44], [A + 0.1, 2.2], 2.2), ['emit', 'confetti', [A, 2.3, -1.2], { n: 24, area: [1.6, 0.1, 0.2] }], ...chuong] },
        { goc: 't3.l6', focus: { target: [A + 0.16, 0.76, -0.75], yaw: -6, pitch: 7, dist: 2.4, fov: 40 }, do: [['glow', 'hat', 0.8, 900, 0], ['fx', HAT], ['emit', 'light', HAT, { ms: 1500, rate: 6, area: [0.08, 0.06, 0.04] }], ['pose', 'com', 'gasp', [A, 0.8]], ['delay', 1300, ['put', 'hat', { at: 'com', d: [0.02, -0.12, 0.26] }, [0, 0, 0], 900, 0.25]], ['delay', 1300, ['pose', 'com', 'holdShow', [A + 0.2, 2.2]]], ['delay', 2250, ['hold', 'com', 'hat']]] },
      ] },
    { zone: 'b', light: 'golden', title: 'Thêm ạ, cảm ơn, xin lỗi',
      camera: { target: [B, 1.16, -1.7], yaw: 0, pitch: 4, dist: 4.9, fov: 41 }, close: { target: [B, 0.95, -1.5], yaw: 0, pitch: 6, dist: 3.4, fov: 41 }, travelMs: 5600,
      startActors: { com: { x: B - 1.12, z: -1.22, yaw: 35 }, dau: { x: B - 0.36, z: -1.5, yaw: 5 }, nep: { x: B + 0.46, z: -1.55, yaw: -15 }, sao: { x: B - 1.75, y: 1.18, z: -1.55, yaw: 25 }, butlong: { x: B + 1.72, y: 1.12, z: -1.15, yaw: -22 } },
      setup: [['hide', 'hat'], ['put', 'hopbanh', 'banb', [0, -14, 0], 0, 0]],
      cham: [{ goc: 't4.c1', at: 'butlong', d: [0, 0.42, 0], tu: 0 }, { goc: 't4.c2', at: 'dau', d: [0, 0.42, 0], tu: 1 }],
      beats: [
        { goc: 't4.l1', do: [['pose', 'dau', 'cheer', [B - 0.3, 2.4], true], ['delay', 1600, ['pose', 'dau', 'wave', [B - 0.3, 2.4], true]], ['pose', 'com', 'idle', [B - 0.2, 1.2]], ['pose', 'nep', 'idle', [B - 0.1, 1.6]]] },
        { goc: 't4.l2', focus: { target: [B - 0.72, 0.8, -1.3], yaw: 3, pitch: 6, dist: 2.5, fov: 40 }, do: [['pose', 'com', 'clap', [B - 0.5, 1.4], true], ['delay', 1300, ['pose', 'com', 'pointAt', [B - 0.2, 0.6], true]], ['pose', 'dau', 'cheer', [B - 0.7, 1.8]]] },
        { goc: 't4.l3', focus: { target: [B + 0.72, 0.72, -1.3], yaw: -4, pitch: 8, dist: 2.6, fov: 40 }, do: [['pose', 'nep', 'gasp', [B + 0.9, 1.0], true], ['put', 'hopbanh', [B + 0.96, 0, -1.14], [0, 24, 0], 520, 0.14], ['delay', 1500, ['pose', 'nep', 'holdShow', [B + 0.2, 1.8], true]], ['pose', 'dau', 'gasp', [B + 0.6, 1.0]]],
          interactive: { type: 'drag', hint: '🎁 Nhặt hộp bánh lên bàn giúp Nếp', doneText: '🎁 Hộp bánh lên bàn rồi!', focus: { target: [B + 0.78, 0.62, -1.3], yaw: -3, pitch: 9, dist: 2.6, fov: 40 }, items: [{ prop: 'hopbanh', to: 'banb', rot: [0, -14, 0], size: 96, goalSize: 90, grab: [0, 0.1, 0] }], onDone: [['pose', 'nep', 'cheer', [B + 0.3, 1.8]], ['emit', 'sparkle', { at: 'hopbanh', d: [0, 0.15, 0.1] }, { n: 14, area: [0.15, 0.1, 0.05] }]] } },
        { goc: 't4.l4', focus: { target: [B - 0.1, 0.8, -1.35], yaw: 0, pitch: 6, dist: 2.7, fov: 40 }, do: [['put', 'hopbanh', 'banb', [0, -14, 0], 0, 0], ['pose', 'dau', 'holdShow', [B - 0.2, 2.2], true], ['delay', 1900, ['pose', 'dau', 'cheer', [B - 0.2, 2.2], true]], ['pose', 'nep', 'clap', [B, 1.4]], ['pose', 'com', 'idle', [B - 0.4, 1.2]]] },
        { goc: 't4.l5', focus: { target: [B + 0.85, 1.04, -1.35], yaw: -4, pitch: 5, dist: 3.0, fov: 40 }, do: [['pose', 'butlong', 'pointAt', [B + 1.0, 1.6], true], ['delay', 1500, ['pose', 'butlong', 'cheer', [B + 1.2, 2.4], true]], ['pose', 'nep', 'idle', [B + 0.9, 1.4]], ['pose', 'dau', 'idle', [B + 0.4, 1.4]]] },
        { goc: 't4.l6', focus: { target: [B - 0.6, 0.98, -1.4], yaw: 3, pitch: 5, dist: 3.3, fov: 40 }, do: [['pose', 'sao', 'cheer', [B - 1.4, 2.0], true], ['pose', 'com', 'cheer', [B - 0.9, 2.2]], ['pose', 'dau', 'clap', [B - 0.4, 2.2]], ['pose', 'nep', 'cheer', [B + 0.2, 2.2]], ['delay', 500, ['emit', 'hearts', [B - 0.3, 1.3, -1.3], { ms: 2400, rate: 6, area: [0.9, 0.1, 0.1] }]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5400, ban: { dau: { x: -1.74, z: -1.22, yaw: 35 }, nep: { x: -2.42, z: -1.36, yaw: 38 } }, sao: { x: -2.08, y: 1.36, z: -1.5 },
      extra: { l1: [['emit', 'drops', [C - 1.75, 1.95, -2.95], { loop: true, rate: 9, area: [0.5, 0.05, 0.1] }]] } }),
  ],
};
