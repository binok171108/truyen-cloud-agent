// Chương 31 · Hồng hạc nhỏ ở hồ Na-tron (màu hồng đến từ tảo, hiện dần trên lông MỚI; chim con lông xám). Nguồn: facts/ch31.md
// Ba khu trên một lối đi: a chòi đếm chim bên bờ hồ (x -12,5) · b bờ muối, bãi cạn, đảo tổ bùn ở xa (x 0) · c gò bùn và vầng mặt trời (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A - 2.55, 0.74, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const DEM = { target: [B - 2.9, 0.60, -9.4], yaw: 0, pitch: 7, dist: 3.9, fov: 41, up: 0.02 };
const TO_ = { target: [B + 3.25, 0.52, -7.2], yaw: 0, pitch: 7, dist: 2.7, fov: 40, up: 0.03 };
const GAN = { target: [B - 0.42, 0.62, -4.3], yaw: 0, pitch: 4, dist: 2.5, fov: 40, up: 0.03 };
const TO = { target: [C + 0.02, 1.10, -1.75], yaw: 0, pitch: 6, dist: 3.7, fov: 41, up: 0.02 };
const MO = { target: [C - 0.10, 0.86, -1.7], yaw: 0, pitch: 5, dist: 2.55, fov: 41, up: 0.02 };
// ── các dáng của hồng hạc (góc tính bằng động học cổ năm khúc)
const DANG = {
  dung: { than: [0, 0, 0], co1: [0, 0, 0], co2: [0, 0, 0], co3: [0, 0, 0], co4: [0, 0, 0], co5: [0, 0, 0], dau: [0, 0, 0], duiA: [0, 0, 0], duiB: [0, 0, 0] },
  nua: { than: [0, 0, -5], co1: [0, 0, -14], co2: [0, 0, -42], co3: [0, 0, -34], co4: [0, 0, -16], co5: [0, 0, 6], dau: [0, 0, 20], duiA: [0, 0, 5], duiB: [0, 0, 5] },
  an: { than: [0, 0, -14], co1: [0, 0, -17.4], co2: [0, 0, -77.3], co3: [0, 0, -65.1], co4: [0, 0, -31.7], co5: [0, 0, 19], dau: [0, 0, 67.5], duiA: [0, 0, 14], duiB: [0, 0, 14] },
};
const dang = (k, d, ms) => Object.entries(DANG[d]).map(([j, r]) => ['turn', `${k}/${j}`, r, ms]);
const co = (k, ms) => [['turn', `${k}/duiA`, [0, 0, -50], ms], ['turn', `${k}/cangA`, [0, 0, 142], ms], ['turn', `${k}/banA`, [0, 0, -62], ms]];   // co một chân lên bụng
const song = (k, ph = 0) => [['size', `${k}/mi`, 0.004, 0], ['flap', `${k}/dau`, 'y', 7, 0.23, ph], ['flap', `${k}/duoi`, 'y', 8, 0.7, ph], ['bob', `${k}/than`, [0, 0.0012, 0], 0.5, ph]];
const chop = (k, ms) => [['delay', ms, ['size', `${k}/mi`, 1, 80]], ['delay', ms + 200, ['size', `${k}/mi`, 0.004, 110]]];
const mum = (k, ph = 0) => [['flap', `${k}/co1`, 'y', 9, 0.32, ph], ['flap', `${k}/ham`, 'z', 5, 2.4, ph]];   // vừa ăn vừa quét đầu qua lại, mỏ hé khép
const consong = (k, ph = 0) => [['flap', `${k}/dau`, 'y', 16, 0.35, ph], ['flap', `${k}/canhA`, 'x', 9, 0.9, ph], ['flap', `${k}/canhB`, 'x', -9, 0.9, ph]];
// ── lông mới: 19 chiếc trên mình (l0…l18) và 5 vòng cổ (v0…v4)
const LONG = [...Array(19)].map((_, i) => `l${i}`), VONG = [...Array(5)].map((_, i) => `v${i}`), THU = [...LONG].sort((a, b) => (a.slice(1) * 7) % 19 - (b.slice(1) * 7) % 19);
const tatLong = [...LONG, ...VONG].map((n) => ['size', `hacxam/${n}`, 0.004, 0]);
const moc = (i0, i1) => THU.slice(i0, i1).map((n, k) => ['delay', k * 90, ['size', `hacxam/${n}`, 1, 520, 0.004]]);
const NX = C - 0.36, STAGE = 0.176, G = 4.5;
const dongVat = { zone: 'c', scale: 3.6, at: [C + 0.14, 0.26, -1.72], rot: [0, -8, 0], hidden: true };
const dem = (i, so) => ({ at: { at: `dan${i}`, d: [0, 0.65, 0.3] }, size: 110, do: [['size', `so${i}`, 1, 420, 0.05], ['sfx', 'ding', 0.5], ['fx', { at: `so${i}`, d: [0, 0, 0.1] }], ['bob', `dan${i}`, [0, 0.05, 0], 1.6], ['delay', 1300, ['bob', `dan${i}`]]] });
export const CHAPTER_SCRIPT = {
  n: 31, id: 'dongvatla-ch31', v: 1, icon: '🦩', title: 'Hồng hạc ăn gì mà lông hồng?', glassYaw: 12,
  lesson: 'Hồng hạc hồng dần nhờ chất màu trong thức ăn. Chim con thì lông xám. Nhìn cả đàn rồi hãy kể nhé!',
  cast: [['homuoi', 'Bà Hồ Muối', 1.13, { bubble: 0.37, bubbleY: 0.82 }]],
  props: {
    thungson: { zone: 'a', at: 'son', scale: 1.75, rot: [0, 20, 0] },
    ha1: { zone: 'a', model: 'honghac', scale: 2.7, at: [A - 3.4, -0.10, -5.2], rot: [0, 8, 0] },
    ha2: { zone: 'a', model: 'honghac', scale: 2.6, at: [A + 2.7, -0.10, -5.6], rot: [0, 172, 0] },
    dan1: { zone: 'b', model: 'nhom10', scale: 0.57, at: [B - 4.47, 0.02, -9.5] }, dan2: { zone: 'b', model: 'nhom10', scale: 0.57, at: [B - 2.9, 0.02, -9.5], rot: [0, 178, 0] }, dan3x: { zone: 'b', model: 'nhom10', scale: 0.57, at: [B - 1.33, 0.02, -9.5], rot: [0, 4, 0] },
    so1: { zone: 'b', model: 'so', scale: 1.15, at: [B - 4.47, 1.16, -9.2], hidden: true, off: ['s20', 's30'] }, so2: { zone: 'b', model: 'so', scale: 1.15, at: [B - 2.9, 1.16, -9.2], hidden: true, off: ['s10', 's30'] }, so3: { zone: 'b', model: 'so', scale: 1.15, at: [B - 1.33, 1.16, -9.2], hidden: true, off: ['s10', 's20'] },
    hb1: { zone: 'b', model: 'honghac', scale: 2.8, at: [B - 0.55, -0.10, -4.35], rot: [0, -6, 0] },
    hb2: { zone: 'b', model: 'honghac', scale: 2.6, at: [B + 1.75, -0.10, -5.0], rot: [0, 176, 0] },
    me1: { zone: 'b', model: 'honghac', scale: 2.55, at: [B + 2.62, -0.01, -6.80], rot: [0, -4, 0] },
    con1: { zone: 'b', model: 'chimcon', scale: 2.0, at: [B + 3.42, 0.345, -7.18], rot: [0, -150, 0] },
    con2: { zone: 'b', model: 'chimcon', scale: 1.7, at: [B + 4.55, 0.345, -7.30], rot: [0, 200, 0] },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    bigh: { zone: 'c', model: 'honghac', scale: G, at: [NX, STAGE, -1.85], rot: [0, -14, 0], hidden: true },
    hacxam: { zone: 'c', scale: G * 0.996, at: [NX, STAGE, -1.85], rot: [0, -14, 0], hidden: true },
    daumo: dongVat,
    dong: { ...dongVat, off: ['vao', 'ra'] },
    tao: { zone: 'c', scale: 2.0, at: [C - 0.98, 1.60, -1.35], rot: [0, 0, 14], hidden: true },
  },
  flocks: [
    { model: 'dan1', at: [A - 4.4, 0, -8.8], r: [2.6, 0.02, 1.2], n: 15, v: 0.03, gather: 6.28, kind: 'fly' }, { model: 'dan2', at: [A + 2.9, 0, -8.8], r: [2.0, 0.02, 1.1], n: 13, v: 0.03, gather: 6.28, ph: 1, kind: 'fly' }, { model: 'dan1', at: [A - 1.5, 0.02, -14.5], r: [7, 0.03, 2.4], n: 24, v: 0.03, gather: 6.28, ph: 2, kind: 'fly' },
    { model: 'dan2', at: [B + 4.5, 0.02, -15.5], r: [7, 0.03, 2.2], n: 22, v: 0.03, gather: 6.28, ph: 4, kind: 'fly' }, { model: 'dan3', at: [B + 5.6, 0.0, -9.8], r: [1.6, 0.01, 0.6], n: 7, v: 0.0001, gather: 6.28, ph: 3, kind: 'fly' },
    { model: 'dan2', at: [C - 4.2, 0, -8.6], r: [2.2, 0.02, 1.1], n: 12, v: 0.03, gather: 6.28, ph: 2, kind: 'fly' }, { model: 'dan1', at: [C + 4.3, 0, -9.4], r: [2.4, 0.02, 1.2], n: 13, v: 0.03, gather: 6.28, ph: 5, kind: 'fly' },
    { model: 'bay', at: [A + 1, 4.3, -13], r: [9, 0.7, 2.4], n: 7, v: 0.9, s: 1.1, gather: 2.6, kind: 'fly' }, { model: 'bay', at: [C - 4, 4.7, -14], r: [10, 0.7, 2.4], n: 7, v: 0.8, s: 1.1, gather: 2.6, kind: 'fly', ph: 1 },
  ],
  dress: [],
  butterflies: [],
  moods: {
    golden: { sky: ['#4a94d8', '#72b2e4', '#a8cbe6', '#f2d8d4', '#ffdcb0'], fog: '#f2dce0' }, morning: { fog: '#e6e2f0', sky: ['#4a9ede', '#74bae8', '#a4d2ec', '#dfe4f0', '#ffe9dc'] }, day: { fog: '#dfe2f0' },
    dusk: { tint: [0.94, 0.88, 0.99], sky: ['#5a74c4', '#7484d2', '#8c94dc', '#c4b0e0', '#ffc0b0'], fog: '#d8c0e0', cloud: ['#ffdce0', '#b48cc4', 0.95] },
  },
  scenes: [
    { id: 's1', title: 'Cả mặt hồ hồng rực', zone: 'a', light: 'golden',
      camera: { target: [A + 0.25, 1.14, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.3, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A - 1.55, z: 0.35, yaw: 14 }, cunkl: { x: A - 0.75, z: 0.10, yaw: 12 }, com: { x: A + 0.05, z: 0.30, yaw: 0 }, doozie: { x: A + 0.80, z: 0.10, yaw: -12 }, homuoi: { x: A + 1.90, z: -0.40, yaw: -22 } },
      setup: [...song('ha1'), ...song('ha2', 0.4), ...dang('ha2', 'an', 0), ...mum('ha2', 0.3)],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Nắng sớm trải vàng trên hồ Na-tron ở Tan-da-ni-a, Đông Phi. Bà Hồ Muối đang đếm chim, thấy Xe Tin Nóng thì vẫy tay chào.',
          do: [['pose', 'homuoi', 'wave', [A + 1.3, 3]], ['delay', 1300, ['pose', 'com', 'wave', [A + 0.7, 2]]], ['delay', 1900, ['pose', 'doozie', 'wave', [A + 1.2, 2]]], ['delay', 2500, ['bay', 1300]]] },
        { voice: 'homuoi', speaker: 'Bà Hồ Muối', text: 'Chào các cháu! Nước hồ này vừa mặn vừa có xút, chạm vào là rát da, nên mình chỉ đứng trên bờ. Đằng kia là đàn hồng hạc bà đếm mỗi ngày đấy!',
          focus: { target: [A + 1.35, 1.20, -0.6], yaw: 0, pitch: 4, dist: 4.9, fov: 41, up: 0.05 },
          do: [['pose', 'homuoi', 'cheer', [A + 1.5, 3], true], ['delay', 2600, ['pose', 'homuoi', 'pointAt', [A + 2.8, 0.8], true]], ['delay', 1500, ['pose', 'com', 'cheer', [A + 0.6, 3]]], ['delay', 3300, ['face', 'doozie', [A + 1.6, 1.5]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Oa, cả mặt hồ hồng rực lên kìa! Cổ hồng, chân hồng, cánh cũng hồng. Sao mà đều màu thế nhỉ?',
          focus: { target: [A - 1.3, 0.96, -1.2], yaw: 0, pitch: 4, dist: 5.0, fov: 41, up: 0.05 },
          do: [['walk', 'doozie', [A + 0.18, 0.42], [A - 0.6, 3], 1.4], ['walk', 'com', [A + 0.98, 0.35], [A + 0.2, 3], 1.4], ['delay', 1300, ['pose', 'doozie', 'gasp', [A - 0.3, 3], true]], ['delay', 1800, ['pose', 'cunkl', 'cheer', [A - 0.7, 3]]], ...dang('ha1', 'nua', 1500), ...['than', 'co1', 'co2', 'co3', 'co4', 'co5', 'dau', 'duiA', 'duiB'].map((j) => ['delay', 2900, ['turn', `ha1/${j}`, [0, 0, 0], 1400]])] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Để tớ nhìn thật kỹ... A! Bên chòi có hẳn một thùng sơn hồng! Tin nóng đây: có người sơn hồng cả đàn chim!',
          focus: BANG,
          do: [['walk', 'vet', [A - 2.10, 0.12], [A - 1.6, 2.4], 1.8], ['walk', 'cunkl', [A - 0.50, 0.30], [A - 1.6, 1.8], 1.4], ['delay', 900, ['pose', 'vet', 'inspectGlasses', [A - 1.5, 2]]], ['delay', 1900, ['pose', 'vet', 'gasp', [A - 1.5, 2]]], ['delay', 2400, ['kinh', 've']], ['delay', 3700, ['loa', 2600, [A - 2.0, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Cậu nhìn kỹ thùng sơn, nhưng đã nhìn kỹ bạn chim nào chưa? Bà ơi, thùng sơn này để làm gì ạ?',
          focus: { target: [A - 1.0, 0.86, -0.4], yaw: 0, pitch: 5, dist: 3.9, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [A - 1.15, 0.42], [A - 1.4, 4], 1.4], ['walk', 'homuoi', [A - 0.42, -0.46], [A - 0.9, 3], 1.5], ['delay', 900, ['pose', 'cunkl', 'pointAt', [A - 1.6, 1.8], true]], ['delay', 2200, ['xu', 1700]], ['delay', 3000, ['face', 'cunkl', [A - 0.4, 2]]]] },
        { voice: 'homuoi', speaker: 'Bà Hồ Muối', text: 'Ha ha! Bà vừa sơn lan can chòi đấy mà. Muốn biết màu hồng ở đâu ra, các cháu ra bờ hồ ngắm cả chim lớn lẫn chim con nhé!',
          focus: { target: [A + 0.25, 1.06, -0.8], yaw: 0, pitch: 5, dist: 4.4, fov: 41, up: 0.05 },
          do: [['pose', 'homuoi', 'wave', [A - 0.3, 3], true], ['delay', 1800, ['pose', 'homuoi', 'pointAt', [A + 0.3, 0.9], true]], ['delay', 1200, ['pose', 'doozie', 'clap', [A, 3]]], ['delay', 2600, ['pose', 'com', 'cheer', [A + 0.8, 3]]]] },
      ] },
    { id: 's2', title: 'Chim con mà lông xám', zone: 'b', light: 'morning',
      camera: { target: [B - 0.1, 1.10, -0.8], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [B - 0.2, 0.92, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { homuoi: { x: B - 2.05, z: 0.0, yaw: 22 }, vet: { x: B - 1.15, z: 0.42, yaw: 14 }, com: { x: B + 1.05, z: 0.20, yaw: -14 }, doozie: { x: B + 1.85, z: 0.35, yaw: -22 }, cunkl: { x: B - 2.85, z: 0.45, yaw: 28 } },
      setup: [...song('hb1'), ...song('hb2', 0.5), ...song('me1', 0.2), ...dang('hb2', 'an', 0), ...mum('hb2'), ...consong('con1'), ...consong('con2', 0.5)],
      beats: [
        { voice: 'homuoi', speaker: 'Bà Hồ Muối', text: 'Suỵt! Mình đứng sau dây, nói thật khẽ. Ồn ào là cả đàn hoảng lên, chim con xô vào nhau, dễ lạc bố mẹ lắm.',
          do: [['pose', 'homuoi', 'pointAt', [B - 1.5, 2.2], true], ['delay', 2400, ['pose', 'com', 'gasp', [B + 0.7, 3]]], ['delay', 3000, ['pose', 'vet', 'cheer', [B - 0.9, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Đông quá, đếm sao cho xuể? Bà dạy gom từng nhóm mười. Bé chạm từng nhóm, mình đếm mười, hai mươi, ba mươi nhé!',
          focus: DEM, do: [['pose', 'com', 'cheer', [B + 0.7, 3], true]],
          interactive: { type: 'tap', seq: true, hint: '🦩 Chạm từng nhóm mười con', focus: DEM, targets: [{ ...dem(1), at: [B - 4.47, 0.40, -9.1] }, { ...dem(2), at: [B - 2.9, 0.40, -9.1] }, { ...dem(3), at: [B - 1.33, 0.40, -9.1], do: dem(3).do.map((c) => JSON.parse(JSON.stringify(c).replaceAll('"dan3"', '"dan3x"'))) }], doneText: '🔢 Ba nhóm: ba mươi con!' } },
        { voice: 'homuoi', speaker: 'Bà Hồ Muối', text: 'Qua ống nhòm thấy đảo bùn giữa hồ kìa! Mỗi tổ là một ụ bùn như núi lửa tí hon. Bé chạm vào chim con, rồi chim lớn, so màu lông nhé!',
          focus: TO_, do: [['hide', 'so1'], ['hide', 'so2'], ['hide', 'so3']],
          interactive: { type: 'tap', hint: '🐣 Chạm chim con, rồi chim lớn', focus: TO_, targets: [
            { at: { at: 'con1/than', d: [0, 0.06, 0.1] }, size: 80, do: [['bob', 'con1', [0, 0.05, 0], 2.2], ['delay', 1400, ['bob', 'con1']], ['sfx', 'pop', 0.6], ['emit', 'feathers', { at: 'con1', d: [0, 0.35, 0.1] }, { n: 3 }], ['emit', 'star', { at: 'con1', d: [0, 0.4, 0.15] }, { n: 5 }]] },
            { at: { at: 'me1/than', d: [0, 0.05, 0.15] }, size: 92, do: [...dang('me1', 'nua', 700), ...Object.keys(DANG.dung).map((j) => ['delay', 1100, ['turn', `me1/${j}`, [0, 0, 0], 800]]), ['sfx', 'pop', 0.6], ['emit', 'petals', { at: 'me1', d: [0, 0.7, 0.15] }, { n: 7 }], ['emit', 'star', { at: 'me1', d: [0, 0.7, 0.2] }, { n: 5 }]] }], doneText: '🐣 Con thì xám, 🦩 lớn thì hồng!' } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Khoan... chim con lông xám, có hồng tí nào đâu! Nếu có người sơn, sao lại chừa các bạn nhỏ ra nhỉ?',
          focus: { target: [B - 0.75, 0.90, -0.6], yaw: 0, pitch: 5, dist: 4.3, fov: 41, up: 0.05 },
          do: [['walk', 'vet', [B - 0.55, 0.45], [B - 0.4, 4], 1.4], ['walk', 'cunkl', [B - 2.55, 0.42], [B - 1.6, 3], 1.4], ['delay', 900, ['pose', 'vet', 'gasp', [B - 0.4, 4], true]], ['delay', 2800, ['pose', 'vet', 'inspectGlasses', [B - 0.3, 3]]], ['delay', 3200, ['pose', 'homuoi', 'clap', [B - 1.5, 3]]]] },
        { voice: 'homuoi', speaker: 'Bà Hồ Muối', text: 'Bạn đứng gần kia sắp co một chân để đỡ mỏi đấy. Bé giữ nút, đứng thật yên cùng bạn ấy nào!',
          focus: GAN, do: [...dang('hb1', 'dung', 0), ['walk', 'vet', [B + 0.32, 0.45], [B, 3], 1.4]],
          interactive: { type: 'hold', label: '👇 Giữ yên', hint: '🦩 Đứng yên cho bạn ấy co chân', window: [0.6, 0.92], ms: 2600, focus: GAN, drive: [['turn', 'hb1/duiA', [0, 0, -50], [0, 0, 0]], ['turn', 'hb1/cangA', [0, 0, 142], [0, 0, 0]], ['turn', 'hb1/banA', [0, 0, -62], [0, 0, 0]]], early: '🙂 Chưa co hết chân, giữ thêm chút nhé!', late: '😮 Đứng lâu quá rồi, thử lại nhé!', doneText: '🦩 Một chân mà vững ghê!', onDone: [...co('hb1', 300), ['fx', { at: 'hb1', d: [0, 1.0, 0.2] }], ['pose', 'doozie', 'cheer', [B + 1.4, 3]]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Chỗ gập giữa chân là cổ chân đấy, đầu gối giấu trong lông cơ. Ơ, bạn ấy cúi xuống, lộn ngược cả đầu để ăn kìa!',
          focus: { target: [B - 0.75, 0.72, -1.6], yaw: 0, pitch: 4, dist: 4.4, fov: 41, up: 0.06 },
          do: [['walk', 'cunkl', [B - 1.75, 0.40], [B - 1.5, 4], 1.6], ['walk', 'homuoi', [B - 2.75, 0.0], [B - 1.8, 2], 1.3], ['walk', 'vet', [B + 0.35, 0.45], [B, 3], 1.4], ['delay', 1200, ['pose', 'cunkl', 'pointAt', [B - 1.2, 2.2], true]], ['delay', 2500, ['focus', { ...GAN, target: [B - 0.35, 0.58, -4.3], dist: 3.1 }]], ...['duiA', 'cangA', 'banA'].map((j) => ['delay', 1700, ['turn', `hb1/${j}`, [0, 0, 0], 700]]), ...Object.entries(DANG.an).map(([j, r]) => ['delay', 2600, ['turn', `hb1/${j}`, r, 1700]]), ...mum('hb1', 0.2).map((c) => ['delay', 4400, c]), ['delay', 4300, ['pose', 'vet', 'gasp', [B + 0.2, 3]]]] },
      ] },
    { id: 's3', title: 'Chiếc mỏ lọc như cái lược', zone: 'c', light: 'day',
      camera: { target: [C + 0.0, 1.22, -0.6], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.0, z: 0.25, yaw: 16 }, doozie: { x: C - 1.15, z: 0.45, yaw: 12 }, homuoi: { x: C + 2.2, z: -0.30, yaw: -24 }, com: { x: C + 1.30, z: 0.38, yaw: -20 }, cunkl: { x: C + 2.95, z: 0.35, yaw: -34 } },
      setup: [...song('bigh'), ['size', 'daumo/mi', 0.004, 0], ['size', 'hacxam/mi', 0.004, 0], ...tatLong, ...[1, 2, 3, 4].map((i) => ['size', `daumo/hat${i}`, 0.004, 0]), ['emit', 'steam', 'suoi', { loop: true, rate: 3, area: [0.5, 0.05, 0.4] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ ơi, tới lượt cậu! Tớ phải biết bạn ấy ăn gì mà lộn cả đầu thế kia. Quác quác, to lên nào!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.6, 2]], ['delay', 900, ['loa', 2400, [C - 1.4, 3]]], ['delay', 2200, ['size', 'bigh', 1, 1500, 0.05]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3300, ['fx', { at: 'be', d: [0, 1.3, 0.4] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 0.8, 3]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 1.0, 3]]], ...chop('bigh', 4600)] },
        { voice: 'homuoi', speaker: 'Bà Hồ Muối', text: 'Nhìn mô hình nhé: cổ hạ xuống, đầu lật ngược. Thế là nửa mỏ dưới dày cộp nằm lên trên, còn nửa mỏ trên lại nằm dưới!',
          focus: TO, do: [['size', 'bigh', 1, 0], ['flap', 'bigh/dau', 'y', 0], ['pose', 'homuoi', 'pointAt', [C + 1.3, 1.2], true], ...Object.entries(DANG.nua).map(([j, r]) => ['delay', 900, ['turn', `bigh/${j}`, r, 1300]]), ...Object.entries(DANG.an).map(([j, r]) => ['delay', 2300, ['turn', `bigh/${j}`, r, 1700]]), ...mum('bigh').map((c) => ['delay', 4300, c]), ['delay', 3300, ['focus', { target: [C + 0.02, 0.80, -1.75], yaw: 0, pitch: 7, dist: 2.75, fov: 41, up: 0.02 }]]] },
        { voice: 'homuoi', speaker: 'Bà Hồ Muối', text: 'Phóng to cái đầu thêm nữa này! Bên mỏ có cửa sổ để nhìn vào trong. Bé rê ống nhòm tìm ba món đồ nghề nhé!',
          focus: MO, do: [['size', 'bigh', 0.02, 500], ['delay', 500, ['hide', 'bigh']], ['delay', 350, ['size', 'daumo', 1, 1100, 0.05]], ['delay', 300, ['sfx', 'whoosh']], ...chop('daumo', 2600)],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm tìm ba chỗ', focus: MO, from: [C + 0.62, 1.30, -1.4], targets: [{ at: { at: 'daumo/luoi', d: [-0.02, 0.02, 0.1] }, label: 'Lưỡi dày', size: 44 }, { at: { at: 'daumo/hat4', d: [0.0, -0.02, 0.1] }, label: 'Hàng tấm lọc', size: 44 }, { at: { at: 'daumo/mi', d: [0, 0, 0.05] }, label: 'Mắt lộn ngược', size: 46 }], doneText: '🎉 Đủ cả ba rồi!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Lưỡi kéo về, nước xanh ùa vào. Lưỡi đẩy tới, nước chảy ra, còn tảo mắc lại trên tấm lọc. Bé vuốt qua vuốt lại bơm giúp bạn ấy nhé!',
          focus: MO, do: [['hide', 'bigh'], ['show', 'daumo'], ['size', 'daumo', 1, 0], ['show', 'dong']],
          interactive: { type: 'swipe', hint: '👅 Vuốt qua vuốt lại để bơm nước', at: [C - 0.12, 0.76, -1.4], size: 230, need: 1900, focus: MO, duringMs: 1000,
            during: [['turn', 'daumo/ham', [0, 0, -7], 260], ['move', 'daumo/luoi', [0.026, 0.002, 0], 400], ['size', 'dong/vao', 1, 260, 0.05], ['size', 'dong/ra', 0.004, 120], ['sfx', 'sip', 0.35], ['delay', 520, ['turn', 'daumo/ham', [0, 0, 0], 240]], ['delay', 500, ['move', 'daumo/luoi', [-0.008, 0, 0], 380]], ['delay', 500, ['size', 'dong/vao', 0.004, 120]], ['delay', 520, ['size', 'dong/ra', 1, 260, 0.05]], ['delay', 540, ['emit', 'drops', [C - 0.35, 0.50, -1.4], { n: 5, area: [0.25, 0.04, 0.05] }]]],
            steps: [{ at: 0.2, do: [['size', 'daumo/hat4', 1, 400, 0.05]] }, { at: 0.42, hint: '🟢 Tảo mắc lại rồi kìa', do: [['size', 'daumo/hat3', 1, 400, 0.05]] }, { at: 0.64, do: [['size', 'daumo/hat2', 1, 400, 0.05]] }, { at: 0.84, do: [['size', 'daumo/hat1', 1, 400, 0.05]] }],
            doneText: '🟢 Nước ra hết, tảo ở lại!', onDone: [...[1, 2, 3, 4].map((i) => ['size', `daumo/hat${i}`, 1, 200]), ['delay', 700, ['hide', 'dong']], ['turn', 'daumo/ham', [0, 0, 0], 200], ['move', 'daumo/luoi', [0, 0, 0], 300], ['fx', { at: 'be', d: [-0.2, 0.6, 0.6] }]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Trong tảo tí hon có sẵn chất màu này! Ăn vào bụng, cơ thể đưa màu ấy tới bộ lông. Bữa ăn mà cũng biết tô màu cơ đấy!',
          focus: { target: [C - 0.45, 1.12, -1.6], yaw: 0, pitch: 5, dist: 3.5, fov: 41, up: 0.03 },
          do: [['hide', 'dong'], ['hide', 'daumo'], ['flap', 'bigh/co1', 'y', 0], ['flap', 'bigh/ham', 'z', 0], ...dang('bigh', 'dung', 0), ['show', 'bigh'], ['size', 'bigh', 1, 0], ['size', 'tao', 1, 900, 0.05], ['bob', 'tao', [0, 0.05, 0], 0.4], ['turn', 'tao', [25, -14, 14], 5200, [0, 10, 14]], ['delay', 1900, ['size', 'tao/mau', 1.0, 500, 0.6]], ['delay', 2100, ['emit', 'sparkle', [C - 0.85, 1.35, -1.3], { ms: 2600, rate: 9, area: [0.35, 0.2, 0.1] }]], ['delay', 3000, ['fx', { at: 'bigh/than', d: [0, 0.1, 0.3] }]], ...chop('bigh', 3500)] },
        { voice: 'homuoi', speaker: 'Bà Hồ Muối', text: 'Nhưng phải từ từ nhé! Lông cũ không tự đổi màu. Lông mới mọc ra mới hồng dần, mất tới vài năm. Bé kéo cho thời gian trôi thử xem!',
          focus: TO, do: [['hide', 'tao'], ['hide', 'daumo'], ['hide', 'bigh'], ...dang('hacxam', 'dung', 0), ['show', 'hacxam'], ['size', 'hacxam', 1, 700, 0.6], ['pose', 'homuoi', 'cheer', [C + 1.6, 3], true]],
          interactive: { type: 'slider', hint: '🗓️ Kéo cho từng tháng trôi qua', from: '🩶', to: '🩷', focus: TO, drive: [],
            steps: [{ at: 0.12, hint: '🗓️ Vài tháng: lác đác lông mới', do: moc(0, 3) }, { at: 0.28, do: [...moc(3, 7), ['size', 'hacxam/v0', 1, 600, 0.05]] }, { at: 0.44, hint: '🗓️ Một năm: vẫn còn xám nhiều', do: [...moc(7, 11), ['size', 'hacxam/v1', 1, 600, 0.05]] }, { at: 0.60, do: [...moc(11, 15), ['size', 'hacxam/v2', 1, 600, 0.05], ['size', 'hacxam/v3', 1, 600, 0.05]] }, { at: 0.76, hint: '🗓️ Thêm năm nữa: hồng gần hết', do: [...moc(15, 19), ['size', 'hacxam/v4', 1, 600, 0.05]] }],
            doneText: '🩷 Vài năm sau: hồng cả mình!', onDone: [['size', 'bigh', 1, 0], ['fade', 'bigh', 1, 900, 0], ['delay', 950, ['hide', 'hacxam']], ['fx', { at: 'be', d: [0, 1.4, 0.4] }]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thì ra chẳng có ông thợ sơn nào cả! Màu hồng đến từ bữa ăn, theo từng lớp lông mới. Đính chính, đính chính!',
          do: [['hide', 'hacxam'], ['show', 'bigh'], ['fade', 'bigh', 1, 0], ['walk', 'vet', [C - 1.80, 0.48], [C - 1.5, 4], 1.5], ['delay', 700, ['xu', 1200]], ['delay', 2300, ['loa', 2400, [C - 1.5, 4]]], ['delay', 2600, ['pose', 'cunkl', 'clap', [C + 2.4, 3]]], ['delay', 2800, ['pose', 'com', 'clap', [C + 0.9, 3]]], ...chop('bigh', 3200)] },
      ] },
    { id: 's4', title: 'Hồ tím hồng lúc chiều buông', zone: 'a', light: 'dusk',
      camera: { target: [A - 0.55, 1.10, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A - 1.0, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A - 2.05, z: 0.15, yaw: -8 }, com: { x: A - 1.10, z: 0.35, yaw: -8 }, cunkl: { x: A - 0.35, z: 0.42, yaw: -10 }, doozie: { x: A + 0.45, z: 0.28, yaw: -16 }, homuoi: { x: A + 1.25, z: -0.30, yaw: -20 } },
      setup: [...song('ha1'), ...song('ha2', 0.4), ...dang('ha1', 'dung', 0), ...co('ha1', 0), ...dang('ha2', 'an', 0), ...mum('ha2', 0.3), ['emit', 'firefly', [A + 0.5, 0.9, -1.4], { loop: true, rate: 2, area: [3, 0.5, 0.5] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tớ nhìn kỹ thùng sơn mà quên nhìn chim! Bé cầm miếng lau, xóa giúp tớ dòng tin vội vàng này với!',
          do: [['pose', 'vet', 'pointAt', [A - 2.8, 0.9], true], ['delay', 900, ['pose', 'com', 'cheer', [A - 1.2, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin kiểm kỹ lên bảng rồi!', onDone: [['pose', 'vet', 'cheer', [A - 2.0, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít còn một chỗ chưa đúng kìa. Bé chạm vào đó, rồi chọn lời hợp với điều mình vừa soi nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A - 1.3, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chỗ nào trong tin chưa đúng?', words: ['Hồng hạc', 'có màu hồng nhờ', 'thợ sơn'], wrongPart: 2, options: ['cháy nắng', 'thức ăn'], answer: 1, wrong: '🤔 Nhớ hạt màu trong tảo nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'homuoi', speaker: 'Bà Hồ Muối', text: 'Hồng hạc nhỏ đang gặp khó đấy. Nước hồ dâng thì tảo ít đi, chim phải dời chỗ. Nên bà đếm đều, biết chim ở đâu mới giữ hồ cho chim được.',
          focus: { target: [A + 0.55, 1.18, -0.9], yaw: 0, pitch: 4, dist: 4.9, fov: 41, up: 0.05 },
          do: [['walk', 'homuoi', [A + 1.25, 0.05], [A + 1.0, 3], 1.2], ['delay', 1100, ['pose', 'homuoi', 'cheer', [A + 1.0, 3], true]], ['delay', 3600, ['pose', 'homuoi', 'pointAt', [A + 2.2, 1.2], true]], ['delay', 1500, ['face', 'doozie', [A + 1.0, 2]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Đố bé: muốn có tấm ảnh hồng hạc thật đẹp, mình nên làm thế nào?',
          focus: { target: [A - 0.55, 0.92, -0.6], yaw: 0, pitch: 5, dist: 4.0, fov: 41, up: 0.05 },
          do: [['pose', 'homuoi', 'idle', [A + 0.8, 3]], ['walk', 'cunkl', [A - 0.32, 0.55], [A - 0.3, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A - 0.3, 4], true]]],
          interactive: { type: 'pick', hint: '📷 Chụp hồng hạc thì làm sao?', options: ['Đứng xa, nói khẽ', 'Đuổi cho chim bay'], answer: 0, wrong: '🤔 Chim hoảng thì chim con dễ lạc đấy, chọn lại nhé!', doneText: '📷 Đứng xa, nói khẽ!', onDone: [['pose', 'cunkl', 'cheer', [A - 0.3, 4]], ['pose', 'vet', 'cheer', [A - 2.0, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Mặt hồ đã ngả sang tím hồng. Còn hai câu đố nữa thôi là bé có Thẻ Siêu Lạ số ba mươi mốt!',
          do: [['pose', 'com', 'cheer', [A - 1.0, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Vì sao hồng hạc có màu hồng?', options: ['Có người sơn', 'Cháy nắng', 'Nhờ thức ăn'], answer: 2, praise: 'Đúng rồi! Chất màu trong thức ăn đấy.', hint: 'Nhớ hạt màu trong sợi tảo xoắn nhé!' },
            { q: 'Hồng hạc con có bộ lông màu gì?', options: ['Màu xám', 'Hồng rực', 'Xanh lá'], answer: 0, praise: 'Chuẩn luôn! Lông tơ xám, lớn lên mới hồng.', hint: 'Nhớ bạn nhỏ đứng trên tổ bùn nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Có thẻ ba mươi mốt rồi! Ơ, tin mới toanh: dưới trời sao có cầu thủ tí hon đang mải mê đẩy bóng! Lên xe thôi!',
          focus: { target: [A - 0.75, 1.12, -0.6], yaw: 0, pitch: 5, dist: 5.0, fov: 41, up: 0.05 },
          do: [['walk', 'vet', [A - 1.72, 0.55], [A - 1.3, 4], 1.8], ['delay', 1300, ['loa', 3000, [A - 1.3, 4]]], ['delay', 3600, ['pose', 'doozie', 'gasp', [A + 0.3, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [1.3, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
