// Chương 2 · Chiếc thìa biến mất.  a: cổng Nhà Én mái cong hai tai mèo (x -12) · b: bếp bánh, bàn tiệc (x 0) · c: sảnh cầu thang cong, hốc sau rèm nhung (x 12)
// Trò: kéo ngăn tủ (slider) · đưa kính lúp soi năm dấu chân (path) · vuốt mở rèm (swipe) · xoay bàn bánh phết kem (quay) · chia tám miếng vào bốn đĩa, hai lượt (drag)
const A = -12, B = 0, C = 12, F = 0.05, D2R = Math.PI / 180;      // F: mặt sàn trong nhà
const khung = (x, y, z, dist, pitch = 6, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40, ...(up ? { up } : {}) });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true];
const im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const day = (n, f) => Array.from({ length: n }, (_, i) => f(i + 1));
// ── a: cửa và cổng
const CUA = [A + 0.85, 0, -2.25], CONG = [A + 0.85, 0, -0.92], CHUONG = [A + 0.85, 1.48, -0.92];
const reng = (n = 3, t0 = 0) => day(n, (i) => [['delay', t0 + (i - 1) * 420, ['turn', 'chuong/chuong', [0, 0, i % 2 ? 24 : -24], 200, [0, 0, 0]]], ['delay', t0 + (i - 1) * 420 + 210, ['turn', 'chuong/chuong', [0, 0, 0], 200, [0, 0, i % 2 ? 24 : -24]]]]).flat().concat([['delay', t0, ['emit', 'notes', { at: 'chuong', d: [0, -0.1, 0.12] }, { n: 5 }]]]);
// ── b: tủ bếp có ngăn kéo, bánh trên bàn xoay
const TU = [B - 1.65, F, -1.30], MT = F + 0.606, BANH = [TU[0] - 0.24, MT + 0.030, TU[2]], NGAN = [TU[0], F + 0.42, TU[2] + 0.42], CUASO = [B + 1.42, 1.70, -3.10];
const keoNgan = (ms = 0) => ['move', 'tu/ngan', [0, 0, 0.33], ms, ms ? [0, 0, 0] : undefined];
const phetXong = [['show', 'banh/kemtren'], ['size', 'banh/kemtren', 1, 0], ['show', 'banh/kemsuon'], ['size', 'banh/kemsuon', 1, 0], ['show', 'banh/hoa'], ['size', 'banh/hoa', 1, 0], ['show', 'banh/dau'], ['size', 'banh/dau', 1, 0]];
const loe = (t0 = 0) => [['delay', t0, ['put', 'kinhcu', CUASO, [0, 0, 0], 0, 0]], ['delay', t0 + 10, ['size', 'kinhcu', 1, 320, 0.15]], ['delay', t0 + 20, ['glow', 'kinhcu', 0.55, 420, 0]], ['delay', t0 + 250, ['emit', 'star', 'cuaso', { n: 8 }]], ['delay', t0 + 1500, ['size', 'kinhcu', 0.05, 260, 1]], ['delay', t0 + 1780, ['hide', 'kinhcu']]];
// ── c: năm dấu chân từ giữa sảnh tới tấm rèm; kính lúp đi giữa mắt máy quay và dấu chân nên dấu nằm gọn trong mặt kính
const DAU = [[-1.45, -0.62], [-0.62, -0.98], [0.20, -0.72], [0.98, -1.16], [1.62, -1.82]], SOI = khung(C + 0.12, 0.22, -1.18, 3.8, 31), REM = [C + 1.92, F, -2.30];
const MAT = [SOI.target[0], SOI.target[1] + SOI.dist * Math.sin(SOI.pitch * D2R), SOI.target[2] + SOI.dist * Math.cos(SOI.pitch * D2R)];
const truocMat = (x, z, k = 0.50) => { const p = [C + x, F + 0.01, z], d = MAT.map((v, i) => v - p[i]), l = Math.hypot(...d); return p.map((v, i) => v + d[i] / l * k); };
const DUONG = [truocMat(-2.02, -0.86), ...DAU.map((p) => truocMat(...p)), truocMat(1.86, -2.10)], BE = 0.24, VUA = 0.70, TO = 1.30;
const cacDau = (k, ms = 0) => day(5, (i) => ['size', `dauchan/c${i}`, k, ms]);
const so = (on) => (on ? [] : day(5, (i) => ['hide', `so5/n${i}`]));
const moRem = [['size', 'rem/remT', [0.27, 1, 1.5], 0], ['size', 'rem/remP', [0.27, 1, 1.5], 0]];
const rungRem = (n = 3, t0 = 0) => day(n, (i) => [['delay', t0 + (i - 1) * 560, ['size', `rem/${i % 2 ? 'remP' : 'remT'}`, [0.955, 1, 1.35], 240, [1, 1, 1]]], ['delay', t0 + (i - 1) * 560 + 260, ['size', `rem/${i % 2 ? 'remP' : 'remT'}`, [1, 1, 1], 260, [0.955, 1, 1.35]]]]).flat();
const OM = ['hold', 'ot', 'thiavang', { offset: [0.03, 0.06, 0.24], euler: [-8, 0, -26] }], cam = ['hold', 'khoai', 'kinhlup'];
// ── bàn tiệc: tám miếng, bốn đĩa, mỗi đĩa hai miếng
const T = [B + 1.35, 0.384, -1.26], TAMB = [T[0], T[1] + 0.043, T[2] + 0.02], goc = (i) => 22.5 + 45 * (i - 1), quat = (i, r) => [TAMB[0] + r * Math.sin(goc(i) * D2R), TAMB[1], TAMB[2] + r * Math.cos(goc(i) * D2R)];
const DIA = { com: [T[0] - 0.80, T[1], T[2] + 0.13], en: [T[0] - 0.505, T[1], T[2] - 0.215], khoai: [T[0] + 0.505, T[1], T[2] - 0.215], ot: [T[0] + 0.80, T[1], T[2] + 0.13] }, AN = ['com', 'en', 'khoai', 'ot'];
const PHAN = { com: [7, 8], en: [6, 5], khoai: [4, 3], ot: [1, 2] };      // miếng của từng bạn: lượt một, lượt hai
const cho = (id, l) => { const s = l ? 1 : -1, y = s * 22, d = DIA[id]; return { to: [d[0] + 0.130 * Math.sin(y * D2R) + s * 0.022, d[1] + 0.012, d[2] - 0.105 + 0.130 * Math.cos(y * D2R)], rot: [0, y, 0] }; };
const lienBanh = [['hide', 'banh'], ['put', 'diabanh', [TAMB[0], T[1], TAMB[2]], [0, 0, 0], 0, 0], ...day(8, (i) => ['put', `m${i}`, quat(i, 0.132), [0, goc(i), 0], 0, 0])];
const tachBanh = (ms = 0, t0 = 0) => day(8, (i) => { const c = ['put', `m${i}`, quat(i, 0.178), [0, goc(i), 0], ms, ms ? 0.03 : 0]; return ms ? [['delay', t0 + i * 330, c], ['delay', t0 + i * 330 + 120, ['emit', 'star', { at: quat(i, 0.178), d: [0, 0.16, 0] }, { n: 2 }]]] : [c]; }).flat();
const bayDia = (ms = 0) => AN.flatMap((id, k) => { const c = [['put', `dia${k + 1}`, DIA[id], [0, 0, 0], 0, 0], ['size', `dia${k + 1}`, 1, ms ? 380 : 0, ms ? 0.1 : undefined]]; return ms ? c.map((q) => ['delay', 300 + k * 420, q]) : c; });
const chiaXong = AN.flatMap((id) => [0, 1].map((l) => ['put', `m${PHAN[id][l]}`, cho(id, l).to, cho(id, l).rot, 0, 0]));
const mat = { com: [B + 1.0, 0.4], en: [B + 0.95, 1.2], khoai: [B + 1.8, 1.2], ot: [B + 1.75, 0.4], nep: [B + 1.35, 1.6] };      // hướng nhìn khi ngồi quanh bàn
const THU = [0, 1].flatMap((l) => AN.map((id) => `m${PHAN[id][l]}`));      // mỗi miếng một nhóm: lần nào cũng chỉ một miếng chờ kéo, miếng kế tiếp nhún lên mời
const keo = [0, 1].flatMap((l) => AN.map((id, k) => ({ prop: `m${PHAN[id][l]}`, g: l * 4 + k, ...cho(id, l), rot0: [0, goc(PHAN[id][l]), 0], grab: [0, 0.10, 0.02], size: 88, goalSize: 70, snap: 40, do: [['emit', 'star', { at: DIA[id], d: [0, 0.2, 0.05] }, { n: 5 }], ['pose', id, l ? 'cheer' : 'clap', mat[id]], ...(THU[l * 4 + k + 1] ? [['delay', 1, ['size', THU[l * 4 + k + 1], 1, 360, 0.84]]] : [])] })));
const LONG = [T[0] + 0.40, T[1] + 0.012, T[2] + 0.30];

const calls = {
  // từng dấu chân lớn lên khi mặt kính tới, rồi ở lại vừa đủ thấy
  soi({ run, world }, u) {
    const N = DUONG.length - 1, S = world.__soi ||= {}; for (let i = 1; i <= 5; i++) { const a = u * N - i, t = Math.max(0, Math.min(1, (a + 0.45) / 0.45)), n = BE + (VUA - BE) * t * t * (3 - 2 * t), k = n + (TO - n) * Math.exp(-((a / 0.40) ** 2)); run(['size', `dauchan/c${i}`, k, 0]); if (a > -0.08 && !S[i] && u > 0.02) { S[i] = 1; run(['emit', 'sparkle', [C + DAU[i - 1][0], 0.14, DAU[i - 1][1]], { n: 9 }]); } if (u < 0.02) S[i] = 0; }
  },
};

export const CHAPTER_SCRIPT = {
  n: 2, id: 'com-ch02', v: 1, icon: '🥄', calls,
  moods: { day: { k: 1.08, tint: [0.945, 0.94, 0.935] }, golden: { k: 1.1, tint: [0.945, 0.925, 0.90] } },
  cast: ['en', 'nep', 'khoai', 'ot'],
  props: {
    laban: { at: [0, -3, 0], hidden: true, scale: 1.25 }, cua: { zone: 'a', at: CUA }, cong: { zone: 'a', at: CONG }, chuong: { zone: 'a', at: CHUONG },
    tu: { zone: 'b', at: TU }, banh: { zone: 'b', at: BANH, off: ['kemtren', 'kemsuon', 'hoa', 'dau'] }, batkem: { zone: 'b', at: [TU[0] + 0.385, MT, TU[2] + 0.06] }, diadau: { zone: 'b', at: [B + 0.62, 0.384, -1.34] },
    kinhcu: { zone: 'b', at: CUASO, hidden: true }, thiavang: { at: [0, -3, 0], hidden: true, scale: 1.3 }, xeng: { at: [0, -3, 0], hidden: true, hold: { socket: 'R', offset: [0, 0.04, 0.06], euler: [70, 0, 0] } },
    diabanh: { zone: 'b', at: [TAMB[0], T[1], TAMB[2]], hidden: true }, ...Object.fromEntries(AN.map((id, k) => [`dia${k + 1}`, { model: 'dia', zone: 'b', at: DIA[id], hidden: true }])), ...Object.fromEntries(day(8, (i) => [`m${i}`, { model: 'mieng', zone: 'b', at: quat(i, 0.132), rot: [0, goc(i), 0], hidden: true }])),
    vun: { zone: 'b', at: [T[0] + 0.10, T[1], T[2] + 0.33], hidden: true }, longchim: { zone: 'b', at: LONG, rot: [-90, 0, 24], hidden: true }, bando: { at: [0, -3, 0], hidden: true },
    dauchan: { zone: 'c', at: [C, F + 0.006, 0], hidden: true }, so5: { zone: 'c', at: [C, F, 0], hidden: true, off: day(5, (i) => `n${i}`) }, kinhlup: { at: [0, -3, 0], hidden: true, glass: ['kinh'], hold: { socket: 'FRONT', offset: [-0.17, 0.17, 0.15], euler: [-4, 0, 14] } }, luplon: { model: 'kinhlup', zone: 'c', at: DUONG[0], rot: [-13.7, 28.1, 62.6], scale: 2.5, hidden: true, glass: ['kinh'] },
    rem: { zone: 'c', at: REM }, hukem: { zone: 'c', at: [C + 1.42, F, -2.86], rot: [0, 18, 0] }, kemmep: { at: [0, -3, 0], hidden: true },
  },
  dress: [],
  scenes: [
    { zone: 'a', light: 'morning', title: 'Cổng Nhà Én',
      camera: khung(A + 0.15, 1.86, -1.0, 7.4, 2), close: khung(A + 0.2, 0.95, -0.7, 4.0, 5),
      startActors: { com: { x: A - 3.5, z: 0.32, yaw: 90 }, sao: { x: A - 4.1, y: 1.30, z: 0.1, yaw: 60 } },
      cham: [{ goc: 't1.c1', at: 'com', d: [0, 0.62, 0], tu: 1 }, { goc: 't1.c2', at: 'en', d: [0, 0.62, 0], tu: 4 }, { goc: 't1.c3', at: 'chuong', d: [0, -0.1, 0.05], tu: 4 }, { goc: 't1.c4', at: [A + 0.55, 0.5, -0.92], tu: 5 }],
      beats: [
        { goc: 't1.l1', do: [['hold', 'com', 'laban'], ['walk', 'com', [A - 1.55, 0.18], [A + 0.4, 0.5], 1.05], ['fly', 'sao', [A - 2.25, 1.28, -0.1], [A + 1, 1]]] },
        { goc: 't1.l2', focus: khung(A - 1.55, 0.62, 0.25, 1.75, 24), do: [['hold', 'com', 'laban'], im('com', [A - 1.5, 3], 'holdShow'), ['turn', 'laban/kim', [0, 0, 0], 1500, [0, -520, 0]], ...sau(1500, ['emit', 'sparkle', 'laban', { n: 8 }]), ...sau(1900, ['pose', 'sao', 'pointAt', [A + 1, 0.4]], noi('com', [A - 0.2, 1.6], 'holdShow'))] },
        { goc: 't1.l3', focus: khung(A + 0.75, 2.05, -1.8, 6.1, 1), do: [['drop', 'com'], ['hide', 'laban'], ['walk', 'com', [A - 0.75, -0.05], [A + 0.6, -1.6], 1.6, 'gasp'], ['fly', 'sao', [A - 1.25, 1.42, -0.35], [A + 0.8, -1.5]], ...[-1, 1].map((s) => ['delay', 700 + 300 * s, ['emit', 'sparkle', [A + 0.85 + s * 1.45, 4.0, -2.6], { ms: 1400, rate: 10, area: [0.3, 0.3, 0.1] }]])] },
        { goc: 't1.l4', focus: khung(A + 0.7, 0.86, -1.1, 3.4, 6), do: [['turn', 'cua/canh', [0, -108, 0], 800], ...sau(380, ['enter', 'en', [A + 1.0, -1.92], [A + 0.8, 1]], ['pose', 'en', 'wave', [A + 0.2, 1], true]), ...sau(1100, ['turn', 'cong/canhT', [0, 98, 0], 700], ['turn', 'cong/canhP', [0, -98, 0], 700]), ...sau(1500, ['walk', 'en', [A + 0.88, -0.38], [A + 0.1, 1.0], 1.5, 'wave']), im('com', [A + 0.6, 0.3])] },
        { goc: 't1.l5', focus: khung(A + 0.5, 0.76, -0.4, 2.95, 5), do: [['walk', 'com', [A + 0.02, 0.0], [A + 0.6, 0.55], 1.5], ...sau(500, noi('com', [A + 0.7, 0.9], 'wave')), ['fly', 'sao', [A + 1.46, 1.05, -0.62], [A + 1.2, 2]], ...reng(4, 900), ['face', 'en', 'com']] },
        { goc: 't1.l6', focus: khung(A + 0.72, 0.84, -0.4, 2.35, 5, -3), do: [noi('en', [A + 0.55, 1.4], 'holdShow'), im('sao', [A + 1.2, 2]), ...sau(1500, noi('en', [A + 0.3, 1.2], 'clap')), ['emit', 'steam', [A + 2.83, 4.2, -4.25], { ms: 3000, rate: 5 }], ['face', 'com', 'en']] },
        { goc: 't1.l7', focus: khung(A + 0.92, 0.80, -0.5, 2.5, 5, 2), do: [noi('sao', [A + 1.2, 2], 'cheer'), ['emit', 'star', 'sao', { n: 9 }], ...sau(900, ['fly', 'sao', [A + 1.46, 1.22, -0.55], [A + 1.2, 2], 1.6]), ...sau(1600, ['fly', 'sao', [A + 1.46, 1.02, -0.55], [A + 1.2, 2], 1.6], noi('sao', [A + 1.2, 2], 'clap'))] },
        { goc: 't1.l8', focus: khung(A + 0.5, 0.74, -0.2, 2.9, 5), do: [noi('com', [A + 0.4, 2], 'cheer'), im('sao', [A + 1.2, 2]), ...sau(1100, noi('com', [A + 1.6, 1.2], 'pointAt')), im('en', [A + 0.6, 1.6], 'cheer')] },
      ] },
    { zone: 'b', light: 'day', title: 'Bếp bánh của Nếp', travelMs: 5300,
      camera: khung(B + 0.0, 1.60, -1.2, 6.8, 4), close: khung(B - 1.2, 0.98, -1.3, 3.6, 7),
      startActors: { com: { x: B - 0.24, z: -0.50, yaw: -50 }, en: { x: B + 0.12, z: -1.05, yaw: -50 }, nep: { x: B - 1.44, z: -1.98, yaw: 0 }, sao: { x: B - 0.62, y: 1.38, z: -1.75, yaw: -20 } },
      cham: [{ goc: 't2.c1', at: 'nep', d: [0, 0.62, 0], tu: 1 }, { goc: 't2.c2', at: [B - 0.12, 0.62, -2.5], tu: 0 }, { goc: 't2.c3', at: { at: NGAN, d: [0.36, 0.06, 0.05] }, tu: 5, den: 6 }, { goc: 't2.c4', at: 'cuaso', tu: 7 }],
      beats: [
        { goc: 't2.l1', do: [['emit', 'steam', { at: 'banh', d: [0, 0.22, 0] }, { ms: 5000, rate: 5, area: [0.12, 0.02, 0.12] }], ['emit', 'steam', [B - 0.38, 1.12, -2.7], { ms: 5000, rate: 4 }], im('nep', [B - 1.7, 0.2], 'bendPull'), ...sau(1200, im('com', [B - 1.3, -0.9], 'gasp'))] },
        { goc: 't2.l2', focus: khung(B - 1.52, 0.90, -1.7, 2.1, 9), do: [['fly', 'sao', [B + 0.15, 1.30, -2.05], [B - 1.2, -1.2]], noi('nep', [B - 1.5, 1], 'gasp'), ...sau(1300, noi('nep', [B - 2.8, -0.2], 'gasp')), ...sau(2100, noi('nep', [B - 0.9, 0.4], 'gasp')), im('com', 'nep')] },
        { goc: 't2.l3', focus: khung(B - 1.72, 0.80, -1.5, 2.1, 13), do: [noi('nep', [B - 1.75, 0.6], 'pointAt'), ...sau(1500, noi('nep', [B - 1.4, 1], 'holdShow')), ['delay', 300, ['rung', 'batkem', 500]]] },
        { goc: 't2.l4', focus: khung(B - 0.95, 0.84, -1.1, 2.5, 7, -4), do: [['walk', 'com', [B - 0.70, -0.98], [B - 0.8, 1.0], 1.4], ...sau(500, noi('com', [B - 1.1, 0.6], 'cheer')), ...sau(1700, noi('com', [B - 1.3, 0.2], 'holdShow')), im('nep', 'com')] },
        { goc: 't2.l5', focus: khung(B - 1.0, 0.86, -1.1, 2.7, 9), do: [['walk', 'en', [B - 0.70, -1.72], [B - 1.0, 0.6], 1.5], ['walk', 'com', [B - 0.28, -1.00], [B - 1.2, -0.3], 1.4], ...sau(700, noi('en', [B - 1.3, -0.6], 'pointAt')), im('nep', [B - 1.5, 0.4])],
          interactive: { type: 'slider', hint: '👆 Kéo ngăn tủ ra xem nào!', from: '🗄️', to: '👀', doneText: '😮 Trống trơn rồi!', focus: khung(B - 1.54, 0.62, -1.0, 2.2, 24), drive: [['move', 'tu/ngan', [0, 0, 0.33], [0, 0, 0]]], steps: [{ at: 0.3, do: [['emit', 'dust', NGAN, { n: 4 }]] }],
            onDone: [keoNgan(), im('nep', [B - 1.6, 0.3], 'gasp'), im('com', [B - 1.4, -0.3], 'gasp'), ['emit', 'sparkle', { at: NGAN, d: [0.1, 0.08, 0.05] }, { n: 7 }]] } },
        { goc: 't2.l6', focus: khung(B - 1.56, 0.66, -0.86, 1.70, 27), do: [keoNgan(), ['walk', 'com', [B + 0.22, -0.62], [B - 1.4, -0.3], 1.2], im('com', [B - 1.4, -0.3]), ...sau(1500, ['emit', 'sparkle', { at: NGAN, d: [0.1, 0.06, 0.03] }, { ms: 1600, rate: 9, area: [0.12, 0.02, 0.04] }])] },
        { goc: 't2.l7', focus: khung(B - 1.25, 0.86, -1.2, 2.35, 16), do: [['walk', 'com', [B - 0.28, -1.00], [B - 1.4, -0.4], 1.2], ['fly', 'sao', [B - 1.12, 0.98, -0.88], [B - 1.3, 1.4], 1.8], ...sau(700, noi('sao', [B - 1.5, 0.6], 'pointAt')), im('nep', [B - 1.4, 0], 'gasp'), im('en', [B - 1.3, -0.4]), im('com', [B - 1.4, -0.4])] },
        { goc: 't2.l8', focus: khung(B - 0.05, 1.16, -1.6, 3.4, 5), do: [['fly', 'sao', [B - 1.35, 1.42, -1.7], [B - 0.8, 1]], noi('com', [B - 0.2, 1.4], 'cheer'), ...sau(1500, noi('com', [B + 0.8, 0.6], 'pointAt')), ['walk', 'com', [B - 0.10, -0.95], [B + 0.2, 1.0], 1.5], im('en', [B - 0.4, 0.4]), im('nep', [B - 0.8, 0.2]), ...loe(900)] },
      ] },
    { zone: 'c', light: 'day', title: 'Sảnh Nhà Én', travelMs: 5300, leave: [['hide', 'kinhcu']],
      camera: khung(C + 0.0, 1.78, -1.4, 7.3, 3), close: khung(C - 0.6, 0.92, -1.3, 3.5, 6),
      startActors: { com: { x: C - 0.45, z: -1.72, yaw: -30 }, en: { x: C + 0.35, z: -1.95, yaw: -30 }, khoai: { x: C - 2.15, z: -1.42, yaw: 40 }, sao: { x: C + 1.0, y: 1.42, z: -1.95, yaw: -20 } },
      setup: [['show', 'dauchan'], ...cacDau(BE), cam],
      cham: [{ goc: 't3.c1', at: [C + 0.98, 0.35, -1.16], tu: 7 }, { goc: 't3.c2', at: 'khoai', d: [0, 0.62, 0], tu: 1, den: 3, pose: 'holdShow' }, { goc: 't3.c3', at: 'khoai', d: [0, 0.62, 0], tu: 5 }, { goc: 't3.c4', at: [C + 0.5, 1.0, -2.9], tu: 0 }],
      beats: [
        { goc: 't3.l1', do: [cam, ['delay', 200, ['walk', 'khoai', [C - 1.35, -1.38], [C - 1.0, 1.0], 0.8]], im('com', 'khoai'), im('en', 'khoai')] },
        { goc: 't3.l2', focus: khung(C - 1.32, 0.84, -1.3, 2.1, 5, 4), do: [cam, noi('khoai', [C - 1.15, 1.6], 'holdShow'), ['emit', 'star', { at: 'khoai', d: [0, 0.6, 0.1] }, { n: 6 }]] },
        { goc: 't3.l3', focus: khung(C - 0.72, 0.84, -1.6, 2.5, 5, -5), do: [noi('com', [C - 0.75, 0.9], 'holdShow'), ...sau(1200, noi('com', [C - 0.9, 0.6], 'gasp')), im('khoai', [C - 0.8, -0.4], 'holdShow'), im('en', [C - 0.2, 0.6])] },
        { goc: 't3.l4', focus: khung(C - 1.25, 0.56, -1.0, 2.3, 17, 3), do: [['walk', 'khoai', [C - 1.42, -1.28], [C - 1.42, 0.6], 1.2], ...sau(400, ['call', 'cui', 'khoai', 1]), im('com', [C - 1.2, -0.4]), ...sau(900, ['emit', 'sparkle', [C - 1.45, 0.12, -0.62], { n: 6 }])] },
        { goc: 't3.l5', focus: SOI, do: [['call', 'cui', 'khoai', 0], ['walk', 'khoai', [C - 1.75, -1.55], [C - 1.0, -0.4], 1.4], im('com', [C - 0.3, 0.2]), im('en', [C + 0.3, 0.2]), ['hide', 'kinhlup'], ['show', 'luplon'], ['size', 'luplon', 1, 420, 0.3]],
          interactive: { type: 'path', prop: 'luplon', hint: '🔍 Kéo kính lúp đi tìm dấu chân!', doneText: '🐾 Đủ năm dấu chân!', focus: SOI, path: DUONG, grab: [0, 0, 0], size: 150, tol: 100, reach: 0.13, helpMs: 5200, onK: (u, api) => calls.soi({ run: api.run, world: api.world }, u),
            onDone: [...cacDau(VUA), ['size', 'luplon', 0.05, 360, 1], ['delay', 380, ['hide', 'luplon']], ['show', 'kinhlup'], cam, im('khoai', [C - 0.6, 0.2], 'holdShow'), im('com', [C - 0.2, 0.6], 'cheer'), im('en', [C + 0.4, 0.4], 'clap')] } },
        { goc: 't3.l6', focus: khung(C + 1.12, 0.86, -1.7, 3.3, 14), do: [['hide', 'luplon'], cam, ...cacDau(VUA), ['walk', 'en', [C + 0.62, -1.72], [C + 1.0, 0.4], 1.4], ...sau(600, noi('en', [C + 1.7, -1.1], 'pointAt')), im('com', [C + 0.6, -0.6]), ...rungRem(3, 1100)] },
        { goc: 't3.l7', focus: khung(C + 0.14, 0.42, -0.86, 2.2, 15), do: [cam, ['walk', 'khoai', [C - 0.02, -1.36], [C + 0.14, 0.4], 2.2], ['walk', 'com', [C - 0.88, -1.42], [C - 0.2, -0.6], 1.6], im('en', [C + 0.4, 0.2]), ...sau(500, noi('khoai', [C + 0.16, 0.4], 'holdShow'), ['size', 'dauchan/c3', 1.0, 500, VUA]), ...sau(1600, ['emit', 'sparkle', [C + 0.36, 0.1, -0.70], { n: 7 }]), ...sau(2700, ['emit', 'sparkle', [C + 0.02, 0.1, -0.66], { ms: 900, rate: 12, area: [0.12, 0.02, 0.05] }])] },
        { goc: 't3.l8', focus: khung(C + 0.12, 0.30, -1.22, 3.45, 30), do: [...cacDau(VUA), im('khoai', [C + 0.2, 0.3]), ['walk', 'com', [C - 1.28, -1.42], [C - 0.7, 0.6], 1.8], ...sau(900, noi('com', [C - 0.4, 0.2], 'pointAt')), ['show', 'so5'], ...day(5, (i) => [['delay', 1250 + i * 560, ['show', `so5/n${i}`]], ['delay', 1255 + i * 560, ['size', `so5/n${i}`, 1, 320, 0.1]], ['delay', 1255 + i * 560, ['size', `dauchan/c${i}`, VUA, 420, 1.05]], ['delay', 1255 + i * 560, ['emit', 'star', [C + DAU[i - 1][0], 0.2, DAU[i - 1][1]], { n: 4 }]]]).flat()] },
        { goc: 't3.l9', focus: khung(C + 0.7, 0.74, -1.5, 3.5, 13), do: [['hide', 'so5'], ...cacDau(VUA), cam, ['walk', 'en', [C + 1.0, -1.98], [C + 1.5, -1.6], 0.55], ['walk', 'khoai', [C + 0.42, -1.62], [C + 1.4, -1.5], 0.55], ['walk', 'com', [C - 0.25, -1.72], [C + 1.2, -1.4], 0.75], ['call', 'ron', 'khoai'], ['call', 'ron', 'com'], ['call', 'ron', 'en'], ...rungRem(3, 1500)] },
      ] },
    { zone: 'c', light: 'day', title: 'Sau tấm rèm', travelMs: 1900, carry: ['kinhlup'],
      camera: khung(C + 1.0, 1.70, -1.8, 7.0, -2, -10), close: khung(C + 1.6, 0.86, -2.0, 3.0, 6),
      startActors: { com: { x: C + 1.0, z: -1.45, yaw: 130 }, khoai: { x: C + 0.35, z: -1.75, yaw: 110 }, en: { x: C + 2.98, z: -1.42, yaw: 215 }, ot: { x: C + 1.88, z: -3.0, yaw: 0 }, sao: { x: C + 0.75, y: 1.45, z: -2.05, yaw: 40 } },
      setup: [['show', 'dauchan'], ...cacDau(VUA), cam, OM, ['call', 'dinhkem', 1]],
      cham: [{ goc: 't4.c1', at: 'ot', d: [0, 0.62, 0], tu: 3, den: 5 }, { goc: 't4.c2', at: 'thiavang', d: [0.05, 0.1, 0.05], tu: 6, den: 8 }, { goc: 't4.c3', at: 'hukem', d: [0, 0.2, 0.05], tu: 2, pose: 'gasp' }],
      beats: [
        { goc: 't4.l1', do: [...rungRem(6, 200), ['emit', 'dust', [C + 1.9, 0.3, -2.3], { ms: 2600, rate: 3 }], im('com', [C + 1.7, -1.6]), ...sau(900, im('khoai', [C + 1.6, -1.4], 'gasp'))] },
        { goc: 't4.l2', focus: khung(C + 1.22, 0.86, -1.6, 2.7, 6, 5), do: [noi('com', [C + 1.45, -0.6], 'gasp'), ...sau(1500, noi('com', [C + 1.9, -1.0], 'pointAt')), ...rungRem(3, 800), im('en', [C + 2.0, -0.8])] },
        { goc: 't4.l3', focus: khung(C + 1.75, 1.04, -2.2, 3.3, 5), do: [['walk', 'com', [C + 0.72, -1.42], [C + 1.6, -1.8], 1.4], ['walk', 'khoai', [C + 0.12, -1.72], [C + 1.6, -1.8], 1.4], im('en', [C + 2.0, -2.0]), OM],
          interactive: { type: 'swipe', hint: '👋 Vuốt qua vuốt lại mở rèm!', doneText: '😲 A, Ớt đây rồi!', at: [C + 1.92, 0.95, -2.4], size: 230, need: 1050, focus: khung(C + 1.80, 1.00, -2.3, 3.6, 4), drive: [['size', 'rem/remT', [0.27, 1, 1.5], [1, 1, 1]], ['size', 'rem/remP', [0.27, 1, 1.5], [1, 1, 1]]], during: [['emit', 'dust', [C + 1.92, 1.2, -2.3], { n: 2, area: [0.7, 0.5, 0.05] }]], steps: [{ at: 0.45, do: [im('ot', [C + 1.9, 0], 'gasp')] }],
            onDone: [...moRem, im('ot', [C + 1.85, 0.4], 'holdShow'), ['emit', 'star', 'thiavang', { n: 10 }], ['call', 'giat', 'ot'], im('en', [C + 2.1, -0.6], 'gasp'), im('com', [C + 1.2, -0.4], 'gasp')] } },
        { goc: 't4.l4', focus: khung(C + 1.88, 0.68, -2.8, 2.15, 5), do: [...moRem, noi('ot', [C + 1.7, 0], 'holdShow'), ['call', 'lac', 'ot', { deg: 7, hz: 2.4, ms: 1800 }], ['emit', 'drops', { at: 'ot', d: [0.12, 0.6, 0.1] }, { n: 3 }]] },
        { goc: 't4.l5', focus: khung(C + 1.35, 0.82, -2.25, 2.35, 6), do: [...moRem, ['walk', 'khoai', [C + 1.12, -2.02], [C + 1.7, -1.7], 1.6], ['delay', 500, ['walk', 'com', [C + 0.42, -2.20], [C + 1.3, -2.1], 1.2]], ...sau(500, noi('khoai', [C + 1.75, -1.55], 'holdShow')), ...sau(1000, ['emit', 'sparkle', { at: 'ot', d: [0, 0.42, 0.24] }, { n: 7 }])] },
        { goc: 't4.l6', focus: khung(C + 1.88, 0.66, -2.8, 2.0, 6, -4), do: [...moRem, ['walk', 'khoai', [C + 0.42, -1.50], [C + 1.6, -1.8], 1.6], noi('ot', [C + 2.3, -1.4], 'holdShow'), ['delay', 1500, noi('ot', [C + 1.6, -1.2], 'holdShow')], ['delay', 1400, ['rung', 'hukem', 500]]] },
        { goc: 't4.l7', focus: khung(C + 2.42, 0.72, -1.95, 2.35, 5, -8), do: [...moRem, noi('en', [C + 2.4, -0.2], 'holdShow'), ...sau(1500, noi('en', [C + 2.0, -1.2], 'pointAt')), im('ot', 'en', 'holdShow')] },
        { goc: 't4.l8', focus: khung(C + 1.08, 0.80, -2.1, 2.5, 6), do: [...moRem, ['walk', 'khoai', [C + 0.20, -1.90], [C + 1.4, -1.6], 1.4], ['walk', 'com', [C + 1.18, -1.86], [C + 1.55, -1.2], 1.4], ...sau(700, noi('com', [C + 1.62, -1.15], 'reachTouch')), im('ot', 'com', 'holdShow')] },
        { goc: 't4.l9', focus: khung(C + 1.68, 0.74, -2.6, 2.1, 7), do: [...moRem, im('com', [C + 1.7, -1.5], 'holdShow'), noi('ot', [C + 1.75, -1.0], 'holdShow'), ['dang', 'ot', { s: [1, 0.97, 1], r: [13, 0, 0], y: 0 }, 700], ['delay', 900, ['turn', 'thiavang', [0, 0, 0], 10]]].slice(0, -1) },
        { goc: 't4.l10', focus: khung(C + 1.74, 0.80, -1.85, 2.5, 6), do: [...moRem, ['dang', 'ot', null, 400], ['walk', 'ot', [C + 1.92, -1.85], [C + 1.7, 0.6], 1.3, 'holdShow'], ['walk', 'com', [C + 1.22, -1.62], [C + 1.7, -0.4], 1.4], ...sau(1000, noi('com', [C + 1.65, -0.2], 'holdShow')), ...sau(2200, noi('com', [C + 1.6, 0.4], 'cheer')), im('en', [C + 2.2, -0.6], 'clap')] },
      ] },
    { zone: 'b', light: 'day', title: 'Lời xin lỗi', travelMs: 5400, carry: ['thiavang'],
      camera: khung(B - 0.3, 1.82, -1.2, 7.2, 3, 6), close: khung(B - 1.2, 0.88, -1.0, 3.1, 7),
      startActors: { khoai: { x: B - 0.02, z: -1.98, yaw: -40 }, com: { x: B - 0.64, z: -1.62, yaw: -30 }, ot: { x: B - 1.16, z: -0.34, yaw: -80 }, nep: { x: B - 1.98, z: -0.52, yaw: 75 }, en: { x: B - 0.40, z: -0.88, yaw: -50 }, sao: { x: B - 0.62, y: 1.44, z: -1.65, yaw: -20 } },
      setup: [OM], leave: [['call', 'dinhkem', 0], ['hide', 'kinhlup']],
      cham: [{ goc: 't5.c1', at: 'banh', d: [0, 0.32, 0], tu: 5, pose: 'cheer' }, { goc: 't5.c2', at: 'nep', d: [0, 0.62, 0], tu: 6 }, { goc: 't5.c3', at: 'ot', d: [0, 0.62, 0], tu: 4 }],
      beats: [
        { goc: 't5.l1', do: [OM, ['walk', 'ot', [B - 1.22, -0.36], [B - 1.8, -0.25], 1.0], ...sau(600, im('ot', [B - 1.85, -0.3], 'holdShow'), ['dang', 'ot', { s: [1, 1, 1], r: [15, 0, 0], y: 0 }, 700]), im('nep', 'ot', 'gasp')] },
        { goc: 't5.l2', focus: khung(B - 1.42, 0.76, -0.55, 2.15, 6, 8), do: [OM, ['dang', 'ot', { s: [1, 1, 1], r: [8, 0, 0], y: 0 }, 500], noi('ot', [B - 1.7, 0.1], 'holdShow'), im('nep', 'ot')] },
        { goc: 't5.l3', focus: khung(B - 1.68, 0.82, -0.6, 2.1, 6, -8), do: [['dang', 'ot', null, 400], ['hold', 'nep', 'thiavang'], noi('nep', [B - 1.5, 0.3], 'holdShow'), ['emit', 'sparkle', 'thiavang', { n: 9 }], im('ot', [B - 1.7, 0.0])] },
        { goc: 't5.l4', focus: khung(B - 1.80, 0.86, -0.6, 1.95, 5, -6), do: [['hold', 'nep', 'thiavang'], noi('nep', [B - 1.55, 0.4], 'holdShow'), ['emit', 'hearts', { at: 'nep', d: [0.1, 0.5, 0.1] }, { n: 3 }]] },
        { goc: 't5.l5', focus: khung(B - 1.1, 0.80, -0.7, 2.2, 5, 5), do: [noi('ot', [B - 1.2, 1.0], 'wave'), ...sau(1500, noi('ot', [B - 1.3, 0.8], 'cheer')), im('com', [B - 0.9, 0.4], 'clap')] },
        { goc: 't5.l6', focus: khung(B - 1.7, 0.94, -1.4, 2.5, 15), do: [['hold', 'nep', 'thiavang'], ['walk', 'nep', [B - 1.42, -1.96], [B - 1.6, -0.8], 2.4], ['walk', 'ot', [B + 0.66, -0.40], [B - 1.2, -0.7], 1.8], ['walk', 'en', [B + 0.06, -1.02], [B - 1.4, -0.9], 1.4], im('com', [B - 1.2, -0.4])],
          interactive: { type: 'quay', prop: 'banh', vong: 3, vongMs: 1000, size: 190, hint: '🔄 Xoay bánh để Nếp phết kem!', doneText: '🍓 Phết kem đều đẹp quá!', focus: khung(B - 1.62, 0.84, -1.45, 2.05, 17), drive: [['size', 'banh/kemtren', [1, 1, 1], [0.12, 0.7, 0.12]], ['size', 'banh/kemsuon', [1, 1, 1], [1, -0.85, 1]]],
            eachVong: [[['emit', 'sparkle', { at: 'banh', d: [0, 0.2, 0] }, { n: 6 }], ['rung', 'batkem', 260], ['pose', 'nep', 'reachTouch', [B - 1.62, -0.9]]]],
            onDone: [...phetXong, ['size', 'banh/hoa', 1, 420, 0.1], ['size', 'banh/dau', 1, 620, 0.05], ['emit', 'star', { at: 'banh', d: [0, 0.26, 0] }, { n: 12 }], im('nep', [B - 1.7, 0.6], 'holdShow')] } },
        { goc: 't5.l7', focus: khung(B - 1.22, 0.84, -1.3, 2.6, 9), do: [...phetXong, ['walk', 'en', [B - 0.82, -0.98], [B - 1.0, 0.6], 2.2], ...sau(900, ['walk', 'com', [B - 0.22, -1.22], [B - 0.8, 0.4], 1.3, 'clap']), ...sau(800, noi('en', [B - 1.05, 0.6], 'cheer')), ...sau(2200, noi('en', [B + 0.4, 0.6], 'pointAt')), ['fx', { at: 'banh', d: [0, 0.35, 0.1] }], im('nep', [B - 1.6, 0.5], 'holdShow')] },
        { goc: 't5.l8', focus: khung(B - 0.12, 0.64, -0.7, 2.35, 5, 4), do: [...phetXong, ['walk', 'khoai', [B + 0.50, -2.04], [B + 0.2, -0.6], 1.0], ['delay', 500, ['walk', 'nep', [B - 0.55, -2.03], [B - 0.5, -0.4], 1.0]], ['walk', 'com', [B - 0.42, -0.70], [B - 0.3, 1.2], 1.4], ['walk', 'ot', [B + 0.24, -0.50], [B + 0.0, 0.9], 1.4], ...sau(500, noi('com', [B - 0.4, 1.2], 'holdShow')), ...sau(1800, noi('com', [B - 0.4, 1.0], 'cheer')), im('ot', [B - 0.0, 0.8], 'cheer'), ['emit', 'hearts', { at: 'com', d: [-0.25, 0.7, 0] }, { n: 4 }]] },
      ] },
    { zone: 'b', light: 'golden', title: 'Bàn tiệc bánh dâu', travelMs: 3000,
      camera: khung(B + 1.25, 1.16, -1.5, 4.5, 9), close: khung(B + 1.35, 0.86, -1.5, 3.2, 12),
      startActors: { com: { x: B + 0.0, z: -1.22, yaw: 60 }, en: { x: B + 0.70, z: -2.02, yaw: 15 }, nep: { x: B + 1.35, z: -2.08, yaw: 0 }, khoai: { x: B + 2.0, z: -2.02, yaw: -15 }, ot: { x: B + 2.72, z: -1.20, yaw: -60 }, sao: { x: B + 1.35, y: 1.42, z: -2.35, yaw: 0 } },
      setup: [['hide', 'diadau'], ...phetXong, ...lienBanh, ['hold', 'nep', 'xeng'], ['hide', 'thiavang'], ['move', 'tu/ngan', [0, 0, 0], 0]],
      cham: [{ goc: 't6.c1', at: { at: TAMB, d: [0, 0.28, 0] }, tu: 0, den: 1 }, { goc: 't6.c2', at: LONG, d: [0, 0.10, 0], tu: 7, pose: 'gasp' }, { goc: 't6.c3', at: 'cuaso', tu: 7, den: 7 }, { goc: 't6.c4', at: 'nep', d: [0, 0.62, 0], tu: 3, den: 7 }],
      beats: [
        { goc: 't6.l1', focus: khung(B + 1.25, 0.98, -1.5, 3.7, 11), do: [...lienBanh, ['hold', 'nep', 'xeng'], im('nep', [B + 1.35, -0.8], 'reachTouch'), ...tachBanh(300, 500)] },
        { goc: 't6.l2', focus: khung(B + 1.35, 0.86, -1.6, 2.75, 14), do: [...tachBanh(), ['drop', 'nep'], ['hide', 'xeng'], noi('nep', [B + 1.35, 1.2], 'holdShow'), ...bayDia(1), ...AN.map((id, k) => ['delay', 300 + k * 420, ['pose', id, 'wave', mat[id]]])] },
        { goc: 't6.l3', focus: khung(B + 1.1, 0.80, -1.4, 2.7, 17), do: [...tachBanh(), ...bayDia(), noi('com', [B + 0.7, 0.2], 'pointAt')],
          interactive: { type: 'drag', strict: false, hint: '🍰 Mỗi bạn một miếng, rồi thêm lượt nữa!', doneText: '🎉 Mỗi đĩa hai miếng!', focus: khung(B + 1.35, 0.50, -1.36, 2.4, 25), items: keo, settleMs: 700,
            onDone: [...chiaXong, ...AN.map((id) => ['pose', id, 'cheer', mat[id]]), ['emit', 'confetti', { at: TAMB, d: [0, 0.9, 0] }, { n: 22 }]] } },
        { goc: 't6.l4', focus: khung(B + 1.88, 0.68, -1.75, 2.0, 16, 2), do: [...bayDia(), ...chiaXong, noi('khoai', [B + 1.85, 0.4], 'pointAt'), ...sau(300, ['glow', 'm4', 0.35, 500, 0]), ...sau(800, ['glow', 'm3', 0.35, 500, 0]), ...sau(2400, ['glow', 'm4', 0, 400, 0.35], ['glow', 'm3', 0, 400, 0.35])] },
        { goc: 't6.l5', focus: khung(B + 1.35, 0.50, -1.40, 2.45, 24), do: [...bayDia(), ...chiaXong, noi('en', [B + 1.0, 0.6], 'holdShow'), ...AN.flatMap((id, k) => sau(500 + k * 650, ...PHAN[id].map((m) => ['size', `m${m}`, 1, 420, 1.14]), ['emit', 'star', { at: DIA[id], d: [0, 0.25, 0] }, { n: 4 }]))] },
        { goc: 't6.l6', focus: khung(B + 2.42, 0.78, -1.3, 2.0, 11, 4), do: [['fly', 'sao', [B + 0.80, 1.34, -1.15], [T[0], 1.5]], ...bayDia(), ...chiaXong, noi('ot', [B + 2.2, 0.6], 'cheer'), ...sau(1500, noi('ot', [B + 2.1, 0.4], 'clap'))] },
        { goc: 't6.l7', focus: khung(B + 1.28, 0.66, -1.1, 1.8, 13), do: [...bayDia(), ...chiaXong, ['fly', 'sao', [T[0] - 0.30, T[1] + 0.10, T[2] + 0.22], [T[0], 1.5], 1.6], ['show', 'vun'], ['size', 'vun', 1, 300, 0.1], ...sau(900, noi('sao', [T[0], 1.6], 'pointAt')), ...sau(2100, ['call', 'an', 'vun', 'sao']), ...sau(2900, noi('sao', [T[0], 1.6], 'cheer'))] },
        { goc: 't6.l8', focus: khung(B + 1.38, 1.08, -1.6, 3.7, 8), do: [...bayDia(), ['hide', 'vun'], ['fly', 'sao', [T[0] - 0.55, 1.42, -1.9], [T[0], 1.5]], ...AN.map((id, k) => ['delay', 300 + k * 260, ['call', 'an', `m${PHAN[id][1]}`, id]]), ...sau(1700, ...AN.map((id) => im(id, mat[id], 'cheer')), im('nep', [B + 1.35, 1], 'clap')), ...loe(1900), ...sau(2600, ['put', 'longchim', [CUASO[0] + 0.1, 1.62, -2.9], [-60, 0, 0], 0, 0], ['put', 'longchim', LONG, [-90, 0, 24], 2600, 0.12])] },
        { goc: 't6.l9', focus: khung(B - 0.32, 0.62, -0.55, 2.2, 6), do: [...PHANAN(), ['hide', 'kinhcu'], ['put', 'longchim', LONG, [-90, 0, 24], 0, 0], ['walk', 'com', [B - 0.34, -0.58], [B - 0.3, 3], 1.6], ['delay', 900, ['call', 'bando', 2, 'com', { mat: [B - 0.3, 3] }]], ['delay', 1300, ['emit', 'sparkle', { at: 'com', d: [0, 0.35, 0.3] }, { ms: 2600, rate: 12, area: [0.3, 0.2, 0.05] }]], ['fly', 'sao', [B - 1.16, 1.02, -0.86], [B - 0.4, 1.6]]] },
        { goc: 't6.l10', focus: khung(B - 0.34, 0.60, -0.45, 1.95, 5), do: [['call', 'bando', 2, 'com', { mat: [B - 0.3, 3] }], ['delay', 500, ['call', 've', 2]]] },
        { goc: 't6.l11', focus: khung(B - 0.28, 0.62, -0.65, 2.55, 6), do: [['call', 'bando', 2, 'com', { moi: 1, mat: [B - 0.3, 3] }], noi('com', [B - 0.3, 3], 'holdShow'), ['walk', 'en', [B + 0.42, -0.42], [B + 0.1, 1.2], 2.4, 'cheer'], im('sao', [B - 0.6, 2], 'cheer'), ['emit', 'star', { at: 'com', d: [0, 0.9, 0.1] }, { n: 10 }]] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: khung(B - 0.28, 0.70, -0.65, 2.75, 6), do: [['call', 'bando', 2, 'com', { moi: 1, mat: [B - 0.3, 3] }]], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: khung(B + 0.6, 0.90, -1.2, 4.2, 6), do: [['call', 'bando', 2, 'com', { moi: 1, mat: [B - 0.3, 3] }], ...['en', 'khoai', 'ot', 'nep', 'sao'].map((id) => im(id, [B + 0.6, 3], 'cheer')), ['emit', 'confetti', [B + 0.6, 2.0, -1.0], { n: 30, area: [1.6, 0.2, 0.4] }]] },
      ] },
  ],
};
function PHANAN() { return [...bayDia(), ...AN.flatMap((id) => [['put', `m${PHAN[id][0]}`, cho(id, 0).to, cho(id, 0).rot, 0, 0], ['hide', `m${PHAN[id][1]}`]])]; }      // sau khi ăn: mỗi đĩa còn một miếng
Object.assign(calls, {
  // cúi xuống nhìn sàn qua kính lúp; 0 = đứng lên
  cui({ run, now }, id, on = 1) { run(['dang', id, on ? { s: [1, 0.96, 1], r: [20, 0, 0], y: 0 } : null, 420], now); if (on) run(['pose', id, 'holdShow'], now); },
  // đi rón rén: người nhấp nhô, nghiêng nhẹ theo từng bước
  ron(ctx, id) { ctx.run(['call', 'lac', id, { deg: 4, hz: 1.3, ms: 3000, tho: 0.10, s: [1, 0.95, 1], r: [0, 0, 0] }], ctx.now); if (!ctx.now) ctx.later(3100, () => ctx.run(['dang', id, null, 260])); else ctx.run(['dang', id, null, 0], true); },
  giat({ run, now }, id) { if (!now) run(['nhun', id, 0.10, 1, 420]); },
  // vệt kem dính quanh mép Ớt
  dinhkem(ctx, on = 1) { const e = ctx.world.props.kemmep; if (!e) return; if (!on) { e.enabled = false; return; } ctx.run(['call', 'gan', 'kemmep', 'ot', 'head', [-0.004, 0.088, 0.236], [0, 0, 0], 1.7], ctx.now); },
});
