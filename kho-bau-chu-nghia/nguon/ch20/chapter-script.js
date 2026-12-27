// Chương 20 · Khéo Ăn Thì No, Khéo Co Thì Ấm.  a: phòng Cốm ban ngày, nhìn ra cửa hiên có cây lá vàng (x -12) · b: phòng thay đồ có tủ quần áo lớn (x 0) · c: sân ga nhỏ có đồng hồ (x 12)
import { trang5, dov5 } from '../shared/khuon.js';
import { SACH } from './sach.js';
const A = -12, B = 0, C = 12, rad = Math.PI / 180, f = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
// vali nằm nghiêng 35 độ trên bệ: V(x, y, z) đổi toạ độ trong vali ra thế giới; đồ xếp trong ô nằm theo mặt vali
const VA = [A, 0.300, -1.446], S35 = Math.sin(35 * rad), C35 = Math.cos(35 * rad), V = (x, y, z) => [VA[0] + x, VA[1] + y * C35 - z * S35, VA[2] + y * S35 + z * C35], NAM = [-55, 0, 0];
const O = { aogap: V(0.257, 0.040, -0.135), sach: V(0.257, 0.040, 0.135), quan: V(-0.257, 0.040, -0.135), gau: V(-0.257, 0.040, 0.137), banchai: V(0, 0.040, 0.012) };
// gối tựa hình nêm hai bên: G(x, u dọc mặt dốc, n nhô ra)
const S49 = Math.sin(49 * rad), C49 = Math.cos(49 * rad), G = (x, u = 0, n = 0.004) => [A + x, 0.255 + u * S49 + n * C49, -1.115 - u * C49 + n * S49], TUA = [-41, 0, 0];
const XA = 0.905, CHO = { ao: G(XA, -0.01), sach: G(0.555, -0.04), quan: G(-0.64, -0.03), banchai: G(-0.85, 0.0), gau: G(-1.06, -0.05) }, TAYT = G(XA - 0.171, 0.060), TAYP = G(XA + 0.171, 0.060);
const DOI = { ao: [G(0.95, 0.0, 0.004), [-41, 0, 13]], sach: [G(0.86, -0.06, 0.05), [-44, 0, -24]], quan: [G(-0.86, -0.02, 0.004), [-41, 0, 24]], gau: [G(-1.0, 0.0, 0.055), [-34, 12, 10]], banchai: [G(-0.69, -0.02, 0.05), [-41, 0, -38]] };
const NHET = { gau: [V(0.0, 0.215, 0.215), [-12, 0, 5]], sach: [V(-0.125, 0.235, 0.10), [-30, 14, 20]], banchai: [V(0.13, 0.225, 0.20), [-30, 0, -42]] };
const HAT1 = V(-0.24, 0.235, 0.27), TUI = ['attach', 'hat', 'vali/nap', [0, 0.036, 0.345], [90, 0, 0]], MO = [-142, 0, 0], PHONG = [-36, 0, 0];
const EN = { x: A - 0.92, z: -1.85, yaw: 14 }, KH = { x: A + 0.94, z: -1.85, yaw: -14 }, COM = { x: A + 1.66, z: -1.90, yaw: -24 }, SAO = { x: A - 1.56, y: 1.08, z: -1.98, yaw: 20 }, BUT = { x: A + 2.20, y: 0.98, z: -1.12, yaw: -26 };
const doi = (ms = 0, arc = 0) => Object.entries(DOI).map(([p, [at, r]], i) => (ms ? ['delay', i * 260, ['put', p, at, r, ms, arc]] : ['put', p, at, r, 0, 0]));
const gon = (ms = 0) => Object.entries(CHO).map(([p, at], i) => (ms ? ['delay', i * 160, ['put', p, at, TUA, ms, 0.10]] : ['put', p, at, TUA, 0, 0]));
const trongVali = [['hide', 'ao'], ['hide', 'tayT'], ['hide', 'tayP'], ...Object.keys(O).map((p) => ['show', p]), ['size', 'aogap', 1, 0], ...Object.entries(O).map(([p, at]) => ['put', p, at, NAM, 0, 0])];
const sang = [1, 2, 3, 4, 5];
export const CHAPTER_SCRIPT = {
  n: 20, id: 'chunghia-ch20', v: 1, icon: '🧳',
  cast: ['en', 'khoai'],
  props: {
    ...dov5(SACH, { zone: 'c' }),
    hat: { at: HAT1, rot: [0, 0, -16], hold: { socket: 'FRONT', offset: [0, 0.05, 0.2] } },
    vali: { zone: 'a', at: VA, rot: [35, 0, 0] }, valiga: { zone: 'c', model: 'vali', at: [C - 2.02, 0.305, -1.12], rot: [-90, 192, 0] },
    dong: { zone: 'a', at: VA, rot: [35, 0, 0] },
    ao: { zone: 'a', at: DOI.ao[0], rot: DOI.ao[1], scale: 0.9, hidden: true }, tayT: { zone: 'a', at: TAYT, rot: TUA, scale: 0.9, hidden: true }, tayP: { zone: 'a', at: TAYP, rot: TUA, scale: 0.9, hidden: true },
    aogap: { zone: 'a', at: CHO.ao, rot: TUA, hidden: true }, quan: { zone: 'a', at: DOI.quan[0], rot: DOI.quan[1], hidden: true },
    sach: { zone: 'a', at: NHET.sach[0], rot: NHET.sach[1] }, gau: { zone: 'a', at: NHET.gau[0], rot: NHET.gau[1] }, banchai: { zone: 'a', at: NHET.banchai[0], rot: NHET.banchai[1] },
    aohong: { zone: 'b', at: { at: 'bangap', d: [0, 0.008, 0.012] }, rot: [-71, 0, 0] }, aohonggap: { zone: 'b', at: { at: 'bangap', d: [0, 0.008, 0.012] }, rot: [-71, 0, 0], hidden: true },
  },
  dress: [], moods: { dusk: { sky: ['#5078cc', '#6a8cdc', '#90a6e4', '#c8b4de', '#ffc8a6'] } },
  scenes: [
    { zone: 'a', light: 'morning', title: 'Chiếc vali nhỏ',
      camera: { target: [A, 1.50, -1.2], yaw: 0, pitch: 3, dist: 5.9, fov: 41 }, close: f(A, 0.80, -1.4, 3.0),
      startActors: { en: EN, khoai: KH, com: COM, sao: SAO, butlong: BUT },
      setup: [['turn', 'vali/nap', PHONG, 0]],
      cham: [{ goc: 't1.c1', at: 'khoai', d: [0, 0.44, 0], tu: 1, den: 2 }, { goc: 't1.c2', at: 'gau', d: [0.02, 0.05, 0.10], tu: 2, den: 2 }],
      beats: [
        { goc: 't1.l1', do: [['turn', 'vali/nap', PHONG, 0], ['show', 'hat'], ['put', 'hat', [A + 1.42, 1.72, -4.3], [0, 0, 0], 0, 0], ['delay', 500, ['put', 'hat', HAT1, [0, 0, -16], 2400, 0.35]], ['delay', 500, ['emit', 'sparkle', 'hat', { ms: 2400, rate: 14, area: [0.05, 0.05, 0.05] }]], ['delay', 2950, ['fx', HAT1]], ['pose', 'com', 'gasp', [A + 0.6, -0.4]], ['pose', 'en', 'idle', [A - 0.5, 0]], ['pose', 'khoai', 'idle', [A + 0.5, 0]]] },
        { goc: 't1.l2', focus: f(A, 0.74, -1.5, 2.7, 0, 8), do: [['pose', 'en', 'reachTouch', [A - 0.35, -1.2]], ['pose', 'khoai', 'reachTouch', [A + 0.35, -1.2]], ...[0, 1, 2, 3].flatMap((k) => [['delay', 500 + k * 620, ['turn', 'vali/nap', [-27, 0, 0], 240, PHONG]], ['delay', 760 + k * 620, ['turn', 'vali/nap', PHONG, 260, [-27, 0, 0]]], ['delay', 500 + k * 620, ['turn', 'gau', [-12, 0, k % 2 ? 10 : -4], 300]]])] },
        { goc: 't1.l3', focus: f(A - 0.66, 0.74, -1.55, 2.2, 2, 6), do: [['pose', 'en', 'holdShow', [A - 0.5, 0.8], true], ['delay', 1500, ['pose', 'en', 'pointAt', [A - 0.2, -0.4], true]], ['pose', 'khoai', 'idle', [A + 0.4, -0.4]]] },
        { goc: 't1.l4', focus: f(A + 0.5, 0.76, -1.55, 2.4, -3, 6), do: [['pose', 'khoai', 'gasp', [A + 0.6, 1], true], ['delay', 1600, ['pose', 'khoai', 'pointAt', [A + 0.2, -0.5], true]], ['pose', 'en', 'idle', [A - 0.4, -0.2]]],
          interactive: { type: 'tap', hint: '👆 Ấn thử nắp vali xem nào', doneText: '😮 Nắp bật lên hoài!', focus: f(A, 0.72, -1.5, 2.3, 0, 7),
            targets: [{ at: V(0, 0.30, 0.10), times: 3, size: 120, each: [['turn', 'vali/nap', [-22, 0, 0], 130, PHONG], ['delay', 150, ['turn', 'vali/nap', [-46, 0, 0], 180, [-22, 0, 0]]], ['delay', 350, ['turn', 'vali/nap', PHONG, 200, [-46, 0, 0]]], ['delay', 150, ['turn', 'gau', [-12, 0, 16], 160]], ['delay', 340, ['turn', 'gau', [-12, 0, 5], 260]]] }], onDone: [['pose', 'khoai', 'gasp', [A + 0.6, 0.6]], ['pose', 'en', 'gasp', [A - 0.6, 0.6]]] } },
        { goc: 't1.l5', focus: f(A - 0.55, 0.62, -1.35, 1.85, 0, 10), do: [['turn', 'vali/nap', PHONG, 0], ['fly', 'sao', [A - 1.02, 0.66, -0.98], [A - 0.5, 0.2], 1.9], ['delay', 900, ['pose', 'sao', 'pointAt', [A - 0.35, -0.5], true]], ['glow', 'hat', 0.7, 700, 0], ['delay', 300, ['emit', 'sparkle', 'hat', { ms: 2300, rate: 10, area: [0.07, 0.06, 0.04] }]], ['pose', 'en', 'idle', [A - 0.2, -0.6]], ['pose', 'khoai', 'idle', [A + 0.2, -0.6]]] },
        { goc: 't1.l6', focus: f(A + 0.95, 0.80, -1.4, 2.8, -2, 6), do: [['fly', 'sao', [SAO.x, SAO.y, SAO.z], [A - 0.8, 0.8], 1.7], ['pose', 'com', 'cheer', [A + 1.4, 1.2], true], ['delay', 1300, ['pose', 'com', 'pointAt', [A + 0.6, -0.4], true]], ['pose', 'khoai', 'clap', [A + 1.1, 0.4]], ['pose', 'en', 'clap', [A - 0.2, 0.4]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Đồ nhiều, vali nhỏ',
      camera: { target: [A, 0.98, -1.2], yaw: 0, pitch: 6, dist: 4.2, fov: 41 }, close: f(A, 0.76, -1.35, 2.9), travelMs: 1500,
      startActors: { en: EN, khoai: KH, com: COM, sao: SAO, butlong: BUT },
      setup: [['turn', 'vali/nap', MO, 500], ['size', 'dong', 0.02, 420, 1], ['delay', 430, ['hide', 'dong']], ['show', 'ao'], ['show', 'quan'], ...doi(520, 0.35), TUI],
      cham: [{ goc: 't2.c1', at: 'butlong', d: [0, 0.42, 0], tu: 2, den: 3 }, { goc: 't2.c2', at: 'khoai', d: [0, 0.44, 0], tu: 0, den: 2 }],
      beats: [
        { goc: 't2.l1', do: [['turn', 'vali/nap', MO, 0], ['hide', 'dong'], ['pose', 'en', 'gasp', [A - 0.8, 0.4]], ['pose', 'khoai', 'idle', [A + 0.6, 0]], ['pose', 'com', 'idle', [A + 1.1, -0.2]]],
          interactive: { type: 'tap', hint: '👆 Chạm đếm năm ô trong vali', doneText: '🖐️ Đủ năm ô!', focus: f(A, 0.50, -1.4, 2.08, 0, 17),
            targets: [['o3', -0.257, -0.135], ['o1', 0.257, -0.135], ['o4', -0.257, 0.135], ['o2', 0.257, 0.135], ['o5', 0, 0]].map(([o, x, z]) => ({ at: V(x, 0.04, z), size: 58, do: [['glow', `vali/${o}`, 0.55, 300, 0], ['emit', 'sparkle', V(x, 0.10, z), { n: 8, area: [0.08, 0.05, 0.05] }]] })),
            onDone: [...sang.map((k) => ['delay', 900, ['glow', `vali/o${k}`, 0, 900, 0.55]]), ['pose', 'com', 'cheer', [A + 1.1, 0.2]]] } },
        { goc: 't2.l2', focus: f(A + 0.72, 0.76, -1.5, 2.3, -3, 6), do: [...sang.map((k) => ['glow', `vali/o${k}`, 0, 0]), ['pose', 'khoai', 'gasp', [A + 0.6, 1], true], ['delay', 1500, ['pose', 'khoai', 'pointAt', [A + 0.4, -0.5], true]], ['pose', 'com', 'idle', [A + 1.2, -0.6]]] },
        { goc: 't2.l3', focus: f(A + 1.45, 0.84, -1.5, 2.5, -3, 6), do: [['fly', 'butlong', [A + 2.10, 0.84, -1.10], [A + 1.6, 0.8], 1.8], ['delay', 900, ['pose', 'butlong', 'pointAt', [A + 0.7, 0], true]], ['delay', 2900, ['pose', 'butlong', 'cheer', [A + 1.1, 0.8], true]], ['pose', 'com', 'idle', [A + 1.2, 0]], ['pose', 'khoai', 'idle', [A + 1.2, -0.6]]] },
        { goc: 't2.l4', focus: f(A - 0.12, 0.78, -1.5, 2.85, 1, 7), do: [['fly', 'butlong', [BUT.x, BUT.y, BUT.z], [A + 1.0, 0.8], 1.8], ['pose', 'en', 'holdShow', [A - 0.4, 0.8], true], ['delay', 1600, ['pose', 'en', 'pointAt', [A + 0.5, 0.2], true]], ['glow', 'ao', 0.35, 700, 0], ['delay', 1900, ['glow', 'ao', 0, 900, 0.35]]] },
        { goc: 't2.l5', focus: f(A - 0.35, 0.84, -1.5, 2.8, 1, 6), do: [['pose', 'sao', 'pointAt', [A - 0.8, 0.4], true], ['delay', 1600, ['pose', 'sao', 'cheer', [A - 1.1, 1.0], true]], ['pose', 'en', 'idle', [A - 1.3, -0.4]]] },
        { goc: 't2.l6', focus: f(A + 1.1, 0.74, -1.35, 2.6, -3, 7), do: [['pose', 'com', 'cheer', [A + 1.4, 1.2], true], ['delay', 1300, ['pose', 'com', 'reachTouch', [A + 1.2, -0.9], true]], ...gon(520), ['pose', 'khoai', 'clap', [A + 1.1, 0.2]], ['pose', 'en', 'cheer', [A - 0.5, 0.4]]] },
      ] },
    { zone: 'a', light: 'day', title: 'Xếp vừa năm ô',
      camera: { target: [A, 0.86, -1.25], yaw: 0, pitch: 8, dist: 3.5, fov: 41 }, close: f(A, 0.72, -1.35, 2.7), travelMs: 1500,
      startActors: { en: EN, khoai: KH, com: COM, sao: SAO, butlong: BUT },
      setup: [['turn', 'vali/nap', MO, 0], TUI, ['hide', 'dong'], ['show', 'ao'], ['show', 'ao/tayT'], ['show', 'ao/tayP'], ['show', 'quan'], ...gon()],
      cham: [{ goc: 't3.c1', at: 'sao', d: [0, 0.3, 0], tu: 0, den: 0 }, { goc: 't3.c2', at: 'sao', d: [0, 0.3, 0], tu: 3, den: 5, pose: 'cheer' }],
      beats: [
        { goc: 't3.l1', do: [['show', 'ao'], ...['ao', 'quan', 'banchai', 'sach', 'gau'].flatMap((p, i) => { const at = CHO[p], len = [at[0], at[1] + 0.10, at[2] + 0.05]; return [['delay', 700 + i * 560, ['put', p, len, TUA, 220, 0]], ['delay', 930 + i * 560, ['put', p, at, TUA, 260, 0]], ['delay', 700 + i * 560, ['emit', 'sparkle', { at: p, d: [0, 0.05, 0.08] }, { n: 7, area: [0.1, 0.08, 0.02] }]]]; }), ['pose', 'com', 'pointAt', [A + 1.2, -0.4]], ['pose', 'en', 'idle', [A - 0.9, 0]], ['pose', 'khoai', 'idle', [A + 0.9, 0]]] },
        { goc: 't3.l2', do: [['hide', 'ao'], ['show', 'ao/than'], ['show', 'tayT'], ['show', 'tayP'], ['show', 'ao'], ['hide', 'ao/tayT'], ['hide', 'ao/tayP'], ['pose', 'com', 'reachTouch', [A + 1.2, -0.9]]],
          interactive: { type: 'drag', goc: 't3.v1', focus: f(A, 0.60, -1.3, 2.52, 0, 14), items: [
            { prop: 'tayT', g: 0, to: G(XA + 0.045, 0.052, 0.055), rot: [41, 180, 0], size: 54, goalSize: 46, snap: 24 },
            { prop: 'tayP', g: 1, to: G(XA - 0.045, 0.044, 0.070), rot: [41, 180, 0], size: 54, goalSize: 46, snap: 24, do: [['hide', 'ao'], ['hide', 'tayT'], ['hide', 'tayP'], ['emit', 'sparkle', G(XA, 0, 0.08), { n: 14, area: [0.14, 0.1, 0.02] }]] },
            ...[['aogap', 56, 30], ['quan', 54, 30], ['banchai', 50, 26], ['sach', 54, 30], ['gau', 54, 30]].map(([prop, size, snap]) => ({ prop, g: prop === 'banchai' ? 3 : 2, to: O[prop], rot: NAM, size, goalSize: 50, snap, do: [['emit', 'sparkle', { at: prop, d: [0, 0.05, 0.05] }, { n: 9, area: [0.08, 0.06, 0.02] }]] }))],
            onDone: [['turn', 'vali/nap', [0, 0, 0], 1100, MO], ['delay', 1120, ['fx', V(0, 0.13, 0.32)]], ['delay', 1120, ['size', 'vali/khoa', 1, 260, 1.25]], ['pose', 'com', 'cheer', [A + 1.2, 1.0]], ['pose', 'en', 'cheer', [A - 0.7, 0.6]], ['pose', 'khoai', 'clap', [A + 0.7, 0.6]]] } },
        { goc: 't3.l3', focus: f(A, 0.52, -1.4, 2.08, 0, 13), do: [...trongVali, ['turn', 'vali/nap', [-96, 0, 0], 700, [0, 0, 0]], ['delay', 2100, ['turn', 'vali/nap', [0, 0, 0], 1500, [-96, 0, 0]]], ['delay', 3620, ['size', 'vali/khoa', 1, 260, 1.25]], ['delay', 3620, ['emit', 'sparkle', V(0, 0.13, 0.32), { n: 12, area: [0.3, 0.03, 0.03] }]]] },
        { goc: 't3.l4', focus: f(A, 0.70, -1.4, 2.12, 0, 10), do: [...trongVali, ['turn', 'vali/nap', MO, 800, [0, 0, 0]], ['delay', 700, ['glow', 'hat', 0.85, 800, 0]], ['delay', 850, ['fx', 'hat']], ['delay', 900, ['emit', 'light', 'hat', { ms: 2200, rate: 6, area: [0.10, 0.08, 0.04] }]], ['pose', 'en', 'gasp', [A - 0.4, -0.4]], ['pose', 'khoai', 'gasp', [A + 0.4, -0.4]]] },
        { goc: 't3.l5', focus: f(A - 0.12, 0.74, -1.5, 2.45, 1, 8), do: [['pose', 'en', 'cheer', [A - 0.6, 1], true], ['delay', 1500, ['pose', 'en', 'pointAt', [A - 0.2, -0.4], true]], ['pose', 'khoai', 'clap', [A + 0.4, 0.2]]] },
        { goc: 't3.l6', focus: f(A + 0.85, 0.78, -1.4, 2.7, -2, 6), do: [['pose', 'khoai', 'cheer', [A + 0.8, 1], true], ['put', 'hat', { at: 'com', d: [-0.02, -0.12, 0.26] }, [0, 0, 0], 1300, 0.3], ['delay', 200, ['emit', 'sparkle', 'hat', { ms: 1200, rate: 9, area: [0.05, 0.05, 0.05] }]], ['delay', 1350, ['hold', 'com', 'hat']], ['delay', 1360, ['pose', 'com', 'holdShow', [A + 1.5, 1.2]]]] },
      ] },
    { zone: 'b', light: 'day', title: 'Tủ áo gọn gàng',
      camera: { target: [B + 0.05, 1.24, -1.4], yaw: 0, pitch: 4, dist: 5.1, fov: 41 }, close: f(B + 0.2, 0.9, -1.7, 3.0), travelMs: 5400,
      startActors: { baccu: { x: B + 0.12, z: -1.80, yaw: 0 }, com: { x: B + 1.02, z: -1.98, yaw: -12 }, en: { x: B - 0.66, z: -1.55, yaw: 28 }, khoai: { x: B - 1.42, z: -1.72, yaw: 32 }, sao: { x: B - 1.86, y: 1.26, z: -2.05, yaw: 25 }, butlong: { x: B + 1.86, y: 1.16, z: -2.05, yaw: -22 } },
      setup: [['hide', 'hat']], leave: [['hide', 'hat']],
      cham: [{ goc: 't4.c1', at: 'baccu', d: [0, 0.52, 0], tu: 0, den: 2 }, { goc: 't4.c2', at: 'en', d: [0, 0.44, 0], tu: 4, den: 5 }],
      beats: [
        { goc: 't4.l1', focus: f(B - 0.05, 0.92, -1.7, 3.1, 0, 6), do: [['pose', 'baccu', 'holdShow', [B + 0.1, 1], true], ['delay', 2400, ['pose', 'baccu', 'pointAt', [B + 0.9, 0.4], true]], ['delay', 4600, ['pose', 'baccu', 'wave', [B, 1], true]], ['face', 'en', [B - 0.2, -0.6]], ['face', 'com', [B + 0.6, 0]]] },
        { goc: 't4.l2', focus: f(B - 0.40, 0.80, -1.6, 2.4, 3, 6), do: [['pose', 'en', 'pointAt', [B - 0.3, 0.6], true], ['delay', 1400, ['pose', 'en', 'holdShow', [B - 0.2, 0.8], true]], ['pose', 'baccu', 'idle', [B - 0.3, -0.4]]] },
        { goc: 't4.l3', focus: f(B + 0.05, 0.90, -1.8, 2.5, -2, 6), do: [['pose', 'baccu', 'clap', [B + 0.1, 1], true], ['delay', 1300, ['pose', 'baccu', 'pointAt', [B - 0.6, 0], true]], ['delay', 2900, ['pose', 'baccu', 'holdShow', [B + 0.1, 1], true]], ['pose', 'en', 'cheer', [B - 0.2, 0.2]]] },
        { goc: 't4.l4', focus: f(B + 0.92, 0.86, -1.7, 2.4, -2, 7), do: [['show', 'aohong'], ['hide', 'aohonggap'], ['pose', 'com', 'cheer', [B + 0.9, 1], true], ['delay', 1500, ['pose', 'com', 'reachTouch', [B + 1.02, 0], true]]],
          interactive: { type: 'swipe', hint: '👕 Vuốt qua lại để gấp áo', doneText: '✨ Áo gấp gọn rồi!', strokes: 7, at: { at: 'bangap', d: [0, 0.05, 0.02] }, size: 190, focus: f(B + 1.0, 0.70, -1.55, 1.95, -2, 20),
            drive: [['turn', 'aohong/tayT', [0, 172, 0]], ['turn', 'aohong/tayP', [0, -172, 0]]], each: [['emit', 'sparkle', { at: 'bangap', d: [0, 0.06, 0.05] }, { n: 3, area: [0.16, 0.03, 0.08] }]],
            onDone: [['hide', 'aohong'], ['show', 'aohonggap'], ['size', 'aohonggap', 1, 420, 0.6], ['fx', { at: 'bangap', d: [0, 0.1, 0.05] }], ['pose', 'com', 'cheer', [B + 0.9, 1]], ['pose', 'baccu', 'clap', [B + 0.5, 0.6]]] } },
        { goc: 't4.l5', focus: f(B - 0.55, 1.0, -1.8, 3.3, 2, 6), do: [['hide', 'aohong'], ['show', 'aohonggap'], ['size', 'aohonggap', 1, 0], ['put', 'aohonggap', { at: 'ngan', d: [0, 0.052, 0.04] }, [-62, 0, 0], 1500, 0.35], ['delay', 1520, ['fx', { at: 'ngan', d: [0, 0.08, 0.2] }]], ['pose', 'sao', 'pointAt', [B - 1.4, 0.4], true], ['delay', 1500, ['pose', 'sao', 'cheer', [B - 1.7, 0.8], true]], ['pose', 'com', 'pointAt', [B + 0.6, 0]], ['pose', 'baccu', 'idle', [B, 0]]] },
        { goc: 't4.l6', focus: f(B - 0.62, 0.80, -1.6, 2.5, 3, 6), do: [['put', 'aohonggap', { at: 'ngan', d: [0, 0.052, 0.04] }, [-62, 0, 0], 0, 0], ['pose', 'en', 'cheer', [B - 0.6, 1], true], ['delay', 1300, ['pose', 'en', 'holdShow', [B - 0.4, 1], true]], ['pose', 'khoai', 'clap', [B - 0.9, 0.4]], ['pose', 'baccu', 'clap', [B - 0.2, 0.4]]] },
      ] },
    trang5(SACH, { zone: 'c', x: C + 1.05, light: 'dusk', travelMs: 5200, title: 'Sân ga lá vàng', focusChu: { target: [C + 1.12, 0.84, -1.15], pitch: 5, dist: 3.3 }, ban: { en: { x: -1.72, z: -1.24, yaw: 32 }, khoai: { x: -2.36, z: -1.42, yaw: 32 } }, sao: { x: -2.10, y: 1.26, z: -1.62 },
      setup: [['stop', 'leaves']] }),
  ],
};
