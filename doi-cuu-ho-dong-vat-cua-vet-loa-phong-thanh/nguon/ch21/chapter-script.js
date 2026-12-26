// Chương 21 · Cá ngựa bố mang bầu (mẹ làm trứng, bố mang trong túi rồi sinh con; ra đời là bé tự lo). Nguồn: facts/ch21.md
// Ba khu trên một lối đi: a bãi cát vịnh lặng, trạm lợp thuyền úp (x -12,5) · b thảm cỏ biển dưới nước (x 0) · c sân khấu đồng tiền cát, rèm lá cỏ khổng lồ (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A + 3.1, 0.76, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const BE = { target: [A - 1.02, 0.86, -1.1], yaw: 0, pitch: 5, dist: 2.55, fov: 41, up: 0.05 };
// hai mô hình khổng lồ quấn đuôi vào cùng một cọng cỏ; điểm trên mình đổi ra ngoài đời
const S = 5.2, G0 = [C, 0.17, -1.72], RB = -14, RM = 194, rad = Math.PI / 180, CAO = 0.034;
const Q = (p, r, d = [0, 0, 0], up = 0, s = S, o = G0) => { const c = Math.cos(r * rad), n = Math.sin(r * rad), [x, y, z] = p.map((v) => v * s); return [x * c + z * n + o[0] + d[0], y + up * s + o[1] + d[1], -x * n + z * c + o[2] + d[2]].map((v) => +v.toFixed(3)); };
const TUI = [-0.0885, 0.104, 0], CUA = Q([-0.081, 0.146, 0.004], RB, [0, 0.03, 0.06]), TRONG = Q(TUI, RB);
const HAI = { target: [C - 0.02, 1.16, -1.6], yaw: 0, pitch: 6, dist: 3.45, fov: 41, up: 0.02 };
const GAN = { target: [TRONG[0] + 0.10, TRONG[1] + 0.05, -1.55], yaw: 0, pitch: 6, dist: 0.92, fov: 40, up: 0.03 };
const SINH = { target: [C - 0.26, 1.06, -1.55], yaw: 0, pitch: 6, dist: 2.95, fov: 41, up: 0.02 };
// đôi cá ngựa nhỏ ở khu b
const N0 = [B - 0.10, 0.17, -1.50], s2 = 1.7, NHO = { target: [B - 0.08, 0.43, -1.45], yaw: 0, pitch: 7, dist: 1.5, fov: 40, up: 0.03 };
const ME_O = [N0[0], +(N0[1] + CAO * s2).toFixed(3), N0[2]];
const song = (k, hz = 9) => [['flap', `${k}/lung`, 'y', 17, hz], ['flap', `${k}/vayA`, 'y', 20, hz * 0.9, 0.2], ['flap', `${k}/vayB`, 'y', -20, hz * 0.9, 0.2], ['flap', `${k}/dau`, 'z', 2.6, 0.23], ['flap', `${k}/than`, 'z', 1.6, 0.17, 0.3]];
const nuoc = (x) => [['emit', 'bubbles', [x + 3.4, 0.2, -2.2], { loop: true, rate: 2, area: [0.8, 0.1, 0.5] }], ['emit', 'motes', [x, 1.4, -1], { loop: true, rate: 6, area: [3, 1, 1.5] }]];
const T8 = [1, 2, 3, 4, 5, 6, 7, 8];
// năm tốp bé: chỗ trôi tới sau khi ra khỏi túi
const TOI = [[C - 1.42, 1.42, -1.15], [C + 0.02, 0.86, -1.0], [C - 1.62, 0.78, -1.05], [C + 1.02, 1.50, -1.05], [C + 1.08, 0.82, -1.0]];
const CON = [[1, 2], [3, 4], [5, 6], [7], [8]];
const troi = (p) => [p, [p[0] + 0.12, p[1] + 0.07, p[2]], [p[0] + 0.03, p[1] + 0.13, p[2] + 0.04], [p[0] - 0.10, p[1] + 0.05, p[2]]];
const sinh = (i) => [['turn', 'boto/than', [0, 0, -9], 240], ['size', 'boto/mieng', [2.1, 1.3, 2.1], 240], ['sfx', 'pop', 0.8], ...CON[i].map((k) => ['size', `phoi/b${k}`, 0.004, 260]), ['delay', 160, ['emit', 'bubbles', CUA, { n: 8 }]],
  ['delay', 180, ['size', `p${i + 1}`, 1, 700, 0.15]], ['delay', 180, ['path', `p${i + 1}`, [CUA, [CUA[0] + 0.04, CUA[1] + 0.2, CUA[2] + 0.12], [(CUA[0] + TOI[i][0]) / 2, (CUA[1] + TOI[i][1]) / 2 + 0.18, -1.2], TOI[i]], 1700, { face: false }]], ['delay', 520, ['turn', 'boto/than', [0, 0, 0], 520, [0, 0, -9]]], ['delay', 560, ['size', 'boto/mieng', 1, 500, [2.1, 1.3, 2.1]]], ['delay', 2000, ['path', `p${i + 1}`, troi(TOI[i]), 9000, { loop: true, face: false }]]];
export const CHAPTER_SCRIPT = {
  n: 21, id: 'dongvatla-ch21', v: 1, icon: '🌿', title: 'Cá ngựa bố mang bầu',
  lesson: 'Cá ngựa mẹ làm ra trứng, cá ngựa bố mang trứng trong túi rồi sinh con. Việc lớn, mình cùng chia nhau nhé!',
  cast: [['cobien', 'Cô Cỏ Biển', 1.14]],
  props: {
    cabe: { zone: 'a', model: 'cbo', scale: 1.85, at: 'cong', rot: [0, -10, 0] },
    cbob: { zone: 'b', model: 'cbo', scale: s2, at: N0, rot: [0, -8, 0] },
    cmeb: { zone: 'b', model: 'cme', scale: s2, at: ME_O, rot: [0, 188, 0], hidden: true },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    boto: { zone: 'c', model: 'cbo', scale: S, at: G0, rot: [0, RB, 0], hidden: true },
    meto: { zone: 'c', model: 'cme', scale: S, at: [G0[0], +(G0[1] + CAO * S).toFixed(3), G0[2]], rot: [0, RM, 0], hidden: true },
    trung: { zone: 'c', scale: S, at: G0, rot: [0, RB, 0], hidden: true },
    phoi: { zone: 'c', scale: S, at: G0, rot: [0, RB, 0], hidden: true },
    e1: { zone: 'c', model: 'chum', scale: 1.2, at: [C + 0.30, 1.18, -1.36], hidden: true },
    e2: { zone: 'c', model: 'chum', scale: 1.2, at: [C + 0.24, 0.93, -1.34], hidden: true },
    e3: { zone: 'c', model: 'chum', scale: 1.2, at: [C + 0.33, 0.68, -1.34], hidden: true },
    ...Object.fromEntries([1, 2, 3, 4, 5].map((i) => [`p${i}`, { zone: 'c', model: 'top', scale: 1.6, at: CUA, hidden: true }])),
  },
  moods: { day: { glow: 0.95 }, golden: { glow: 0.9 }, morning: { glow: 0.95 } },
  flocks: [{ model: 'chim', at: [A + 1, 5.0, -14], r: [9, 0.6, 2], n: 5, v: 0.7, s: 1.4, kind: 'fly' }, { model: 'ca1', at: [B - 1.6, 1.75, -3.6], r: [2.8, 0.22, 0.6], n: 14, v: 0.5, s: 0.9 }, { model: 'ca3', at: [B + 3.6, 1.35, -3.9], r: [2.4, 0.25, 0.6], n: 10, v: 0.42, s: 0.9, ph: 2 }, { model: 'ca1', at: [C - 4.2, 1.9, -4.0], r: [2.0, 0.25, 0.5], n: 10, v: 0.45, s: 0.9, ph: 1 }, { model: 'ca3', at: [C + 4.4, 1.6, -4.0], r: [2.0, 0.3, 0.5], n: 9, v: 0.45, s: 0.9, ph: 3 }],
  // trang trí quanh sân (shared/dress.js)
  dress: [['haiAu', A + 5.6, -2.9, 11, 1.05], ['haiAu', A - 6.1, 0.9, -30, 0.95]],
  butterflies: [['Vang', A - 5.0, 0.8, 0.9, 0.5, 0.9], ['Hong', A + 4.9, 0.85, 0.2, 0.5, 0.8]],
  scenes: [
    { id: 's1', title: 'Vị khách trong bể nghỉ', zone: 'a', light: 'morning',
      camera: { target: [A + 0.15, 1.16, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.2, 0.88, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cobien: { x: A + 0.1, z: -0.55, yaw: 5 }, doozie: { x: A - 0.75, z: 0.2, yaw: 12 }, com: { x: A + 0.95, z: 0.15, yaw: -14 }, vet: { x: A + 1.75, z: 0.2, yaw: -10 }, cunkl: { x: A + 2.5, z: 0.35, yaw: -25 } },
      setup: [...song('cabe')],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Xe Tin Nóng dừng bên một vịnh biển lặng. Dưới làn nước trong là thảm cỏ biển xanh rì. Cô Cỏ Biển, người trồng cỏ dưới nước, ra đón cả đội.',
          do: [['pose', 'cobien', 'wave', [A + 0.3, 3]], ['delay', 1300, ['pose', 'com', 'wave', [A + 0.7, 3]]], ['delay', 1900, ['pose', 'doozie', 'cheer', [A - 0.5, 3]]], ['delay', 2400, ['bay', 1300]]] },
        { voice: 'cobien', speaker: 'Cô Cỏ Biển', text: 'Chào các cháu! Hôm qua có bạn cá ngựa đen vướng vào tấm lưới rách. Cô gỡ ra, cho bạn nghỉ một đêm trong bể nước biển này.',
          focus: { target: [A - 0.55, 0.92, -0.8], yaw: 0, pitch: 5, dist: 3.5, fov: 41, up: 0.04 },
          do: [['walk', 'cobien', [A - 0.22, -0.75], [A + 0.0, 3], 1.4], ['walk', 'doozie', [A - 2.25, -0.35], [A - 1.8, 2.4], 1.6], ['delay', 1500, ['pose', 'cobien', 'pointAt', [A - 0.7, 0.8], true]], ['delay', 1900, ['pose', 'doozie', 'gasp', [A - 1.8, 3]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Bạn ấy đứng thẳng luôn! Đầu giống con ngựa, đuôi quấn chặt cọng cỏ. Mà nhìn kìa, dưới bụng tròn vo như quả bóng!',
          focus: BE, do: [['walk', 'doozie', [A - 0.42, -0.72], [A - 0.5, 2], 2], ['walk', 'cobien', [A + 1.0, -0.65], [A + 0.6, 2], 1.6], ['delay', 900, ['pose', 'doozie', 'pointAt', [A - 0.75, 0.6], true]], ['delay', 800, ['turn', 'cabe/dau', [0, 0, -9], 700]], ['delay', 2600, ['turn', 'cabe/dau', [0, 0, 4], 900, [0, 0, -9]]], ['delay', 1500, ['emit', 'bubbles', { at: 'be', d: [-0.35, 0.15, 0.1] }, { n: 6 }]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Để tớ nhìn kỹ đã… Ống nhòm đúng đầu, bụng tròn rõ ràng! Tin nóng đây: cá ngựa mẹ mang bầu, sắp sinh em bé!',
          focus: BANG, do: [['walk', 'vet', [A + 2.62, 0.1], [A + 2.7, 3], 2.6], ['walk', 'cunkl', [A + 1.3, 0.35], [A + 2.2, 3], 2.0], ['walk', 'com', [A + 0.4, 0.2], [A + 1.6, 2], 2.0], ['walk', 'cobien', [A + 0.55, -0.75], [A + 1.6, 1.5], 1.6], ['delay', 1300, ['pose', 'vet', 'inspectGlasses', [A + 2.2, 3], true]], ['delay', 2600, ['kinh', 've']], ['delay', 3900, ['loa', 2600, [A + 2.7, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Cậu cầm đúng đầu ống nhòm rồi, giỏi quá. Bụng tròn thì mình thấy thật, nhưng chữ “mẹ” là cậu đoán, đúng không nào?',
          do: [['walk', 'cunkl', [A + 1.72, 0.45], [A + 2.0, 4], 1.6], ['walk', 'vet', [A + 2.55, 0.42], [A + 2.4, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'pointAt', [A + 2.3, 2.2], true]], ['delay', 3000, ['xu', 1800]], ['delay', 3100, ['sfx', 'oops']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Vậy mình tới hỏi người biết rõ nhất! Cô ơi, hôm nay bạn ấy được về nhà chưa ạ? Tụi cháu xuống thảm cỏ xem với nhé!',
          focus: { target: [A + 0.72, 0.86, -0.3], yaw: 0, pitch: 5, dist: 3.5, fov: 41, up: 0.05 },
          do: [['walk', 'com', [A + 0.42, 0.35], [A + 0.7, 3], 1.5], ['walk', 'cobien', [A + 1.12, -0.5], [A + 0.9, 3], 1.4], ['walk', 'doozie', [A - 0.3, 0.05], [A + 0.3, 3], 1.8], ['delay', 900, ['pose', 'com', 'cheer', [A + 0.7, 3], true]], ['delay', 2700, ['pose', 'cobien', 'wave', [A + 0.9, 3]]]] },
      ] },
    { id: 's2', title: 'Điệu nhảy bên cọng cỏ', zone: 'b', light: 'bien',
      camera: { target: [B - 0.1, 1.08, -0.5], yaw: 0, pitch: 7, dist: 6.0, fov: 41 }, close: { target: [B - 0.2, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cobien: { x: B - 1.6, z: -0.05, yaw: 18 }, vet: { x: B - 3.0, z: 0.35, yaw: 28 }, com: { x: B + 1.2, z: 0.1, yaw: -22 }, doozie: { x: B + 1.95, z: 0.3, yaw: -28 }, cunkl: { x: B - 2.3, z: 0.4, yaw: 22 } },
      setup: [['hide', 'cabe'], ...song('cbob'), ...song('cmeb'), ...nuoc(B)],
      beats: [
        { voice: 'cobien', speaker: 'Cô Cỏ Biển', text: 'Cô vừa thả bạn về đúng bụi cỏ cũ. Cỏ biển là cây thật, có rễ, có hoa đấy. Mình đứng sau dây phao, nói khẽ, đừng giẫm lên cỏ nhé.',
          do: [['pose', 'cobien', 'wave', [B - 1.2, 3], true], ['delay', 2200, ['pose', 'cobien', 'pointAt', [B - 0.7, 1.4], true]], ['delay', 1500, ['pose', 'com', 'gasp', [B + 0.8, 3]]], ['delay', 2600, ['pose', 'doozie', 'wave', [B + 1.6, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Bạn ấy đứng thẳng mà vẫn bơi được nhỉ! Vây lưng bé xíu quạt nhanh tới mức nhìn như rung. Bé kéo chậm lại xem cùng tớ nhé!',
          focus: { ...NHO, target: [B - 0.26, 0.47, -1.45], dist: 1.25 }, do: [['tempo', 1, 0], ['sfx', 'buzz', 0.25]],
          interactive: { type: 'slider', hint: '🐢 Kéo cho vây quạt chậm lại', from: '⚡', to: '🐢', focus: { ...NHO, target: [B - 0.26, 0.47, -1.45], dist: 1.25 }, drive: [['tempo', '', 0.07, 1]], steps: [{ at: 0.5, hint: '👀 Bắt đầu thấy vây xòe rồi' }], doneText: '🌿 Vây lưng quạt từng nhịp!', onDone: [['delay', 1500, ['tempo', 1, 900]]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Có bạn thứ hai ra chào kìa! Cô kể nhiều đôi gặp nhau mỗi ngày, lượn bên nhau chừng sáu phút. Bé xoay ngón tay theo điệu nhảy nha!',
          focus: NHO, do: [['tempo', 1, 0], ['show', 'cmeb'], ['path', 'cmeb', [[B + 1.5, 0.75, -1.6], [B + 0.9, 0.55, -1.55], [B + 0.35, 0.30, -1.5], ME_O], 2600, { face: false }]],
          interactive: { type: 'spin', hint: '💃 Xoay ngón tay cho đôi bạn lượn', at: { at: 'co', d: [0, 0.28, 0.1] }, size: 210, turns: 2.4, focus: NHO, drive: [['turn', 'cbob', [0, 360, 0]], ['turn', 'cmeb', [0, 360, 0]]], during: [['emit', 'bubbles', { at: 'co', d: [0, 0.4, 0.1] }, { n: 2 }]], duringMs: 700, steps: [{ at: 0.35, hint: '🌿 Quanh cọng cỏ, nhẹ nhàng thôi', do: [['sfx', 'ding', 0.4]] }, { at: 0.7, do: [['sfx', 'ding', 0.5]] }], doneText: '💛 Chào buổi sáng, bạn của tớ!', onDone: [['emit', 'hearts', { at: 'co', d: [0, 0.55, 0.1] }, { n: 5 }]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Hai bạn giống nhau ghê, chỉ khác một chỗ thôi. Bé rê ống kính tìm giúp tớ: chiếc túi tròn, chiếc bụng phẳng và cái đuôi quấn cỏ!',
          focus: { ...NHO, dist: 1.4 }, do: [['turn', 'cbob', [0, 0, 0], 0], ['turn', 'cmeb', [0, 0, 0], 0], ['put', 'cmeb', ME_O, [0, 188, 0], 0]],
          interactive: { type: 'soi', hint: '🔍 Rê ống kính tìm ba chỗ', focus: { ...NHO, dist: 1.4 }, from: [B - 0.62, 0.25, -1.3], targets: [{ at: 'cbob/tui', label: 'Túi tròn', size: 46 }, { at: { at: 'co', d: [0.17, 0.34, 0.03] }, label: 'Bụng phẳng', size: 46 }, { at: { at: 'co', d: [0.0, 0.06, 0.03] }, label: 'Đuôi quấn cỏ', size: 46 }], doneText: '🎉 Một túi tròn, một bụng phẳng!' } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Khoan, lần này tớ hỏi trước rồi mới la nhé! Cô Cỏ Biển ơi, chiếc túi tròn kia là túi của ai, và trong đó có gì vậy cô?',
          do: [['walk', 'vet', [B - 0.9, 0.5], [B - 0.75, 4], 2.2], ['walk', 'cobien', [B - 1.75, 0.0], [B - 1.2, 3], 1.2], ['walk', 'cunkl', [B - 2.5, 0.5], [B - 1.8, 4], 1.4], ['delay', 1700, ['pose', 'vet', 'wave', [B - 0.7, 4], true]], ['delay', 3000, ['pose', 'cobien', 'clap', [B - 1.2, 3]]]] },
      ] },
    { id: 's3', title: 'Chiếc túi của bố', zone: 'c', light: 'bien',
      camera: { target: [C + 0.05, 1.20, -0.6], yaw: 0, pitch: 7, dist: 6.2, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.35, z: 0.3, yaw: 15 }, doozie: { x: C - 1.6, z: 0.62, yaw: 18 }, cunkl: { x: C + 1.45, z: 0.62, yaw: -22 }, com: { x: C + 2.1, z: 0.4, yaw: -25 }, cobien: { x: C + 2.75, z: 0.0, yaw: -28 } },
      setup: [...song('boto', 4), ...song('meto', 4), ...nuoc(C), ['emit', 'bubbles', [C - 3.4, 0.2, -2.2], { loop: true, rate: 2, area: [0.8, 0.1, 0.4] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Cô bảo muốn biết thì soi thật kỹ. Ống Nhòm Soi Kỹ ơi, dựng giúp tớ hai mô hình cá ngựa nào. Quác, to lên, to lên!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.9, 2]], ['delay', 900, ['loa', 2400, [C - 1.7, 3]]], ['delay', 2200, ['size', 'boto', 1, 1500, 0.05]], ['delay', 2700, ['size', 'meto', 1, 1500, 0.05]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3400, ['emit', 'bubbles', { at: 'stage', d: [0, 0.3, 0.6] }, { n: 26, area: [1.2, 0.3, 0.2] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 1.0, 3]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 1.5, 3]]]] },
        { voice: 'cobien', speaker: 'Cô Cỏ Biển', text: 'Bên trái là bố, bên phải là mẹ. Mẹ làm ra trứng, rồi áp sát để chuyển sang túi của bố. Bé kéo từng chùm trứng vào cửa túi nhé!',
          focus: HAI, do: [['size', 'boto', 1, 0], ['size', 'meto', 1, 0], ...[1, 2, 3].flatMap((i) => [['delay', 500 + i * 250, ['size', `e${i}`, 1, 400, 0.1]]]), ['size', 'boto/mieng', [1.9, 1.2, 1.9], 500]],
          interactive: { type: 'drag', seq: true, hint: '🟠 Kéo trứng vào cửa túi bố', focus: HAI, items: [1, 2, 3].map((i) => ({ prop: `e${i}`, to: CUA, size: 66, do: [['put', `e${i}`, TRONG, null, 420], ['size', `e${i}`, 0.35, 420], ['sfx', 'pop', 0.6], ['delay', 430, ['hide', `e${i}`]], ['size', 'boto/tui', [1.05, 1.03, 1.05], 260], ['delay', 280, ['size', 'boto/tui', 1, 260, [1.05, 1.03, 1.05]]]] })), settleMs: 900, doneText: '🎉 Trứng đã nằm trong túi của bố!', onDone: [['size', 'boto/mieng', 1, 500, [1.9, 1.2, 1.9]], ['pose', 'cobien', 'clap', [C + 1.9, 3]]] } },
        { voice: 'cobien', speaker: 'Cô Cỏ Biển', text: 'Mình nhìn qua ô cửa vào trong túi nhé. Mỗi trứng nằm một ô mềm, được bố đưa ô-xy và chất nuôi suốt nhiều ngày. Bé giữ nút cùng bố nuôi trứng nào!',
          focus: GAN, do: [...[1, 2, 3].map((i) => ['hide', `e${i}`]), ['size', 'boto/mieng', 0.8, 0], ['size', 'boto/tui', 1, 0], ['show', 'trung'], ['show', 'phoi'], ...T8.map((i) => ['size', `phoi/b${i}`, 0.02, 0]), ...T8.map((i) => ['size', `trung/t${i}`, 1, 0]), ['size', 'boto/nap', 0.004, 700], ['delay', 200, ['sfx', 'whoosh', 0.4]]],
          interactive: { type: 'hold', label: '👇 Giữ để nuôi trứng', hint: '🥚 Giữ cho các bé lớn dần', window: [0.62, 0.95], ms: 4200, focus: GAN, drive: [...T8.map((i) => ['size', `trung/t${i}`, 0.12, 1]), ...T8.map((i) => ['size', `phoi/b${i}`, 1, 0.02])], during: [['emit', 'light', { at: 'boto/tui', d: [0, 0, 0.12] }, { n: 2 }]], early: '🙂 Các bé còn nhỏ, giữ thêm chút nhé!', late: '😮 Đủ ngày rồi, thả tay sớm hơn nhé!', doneText: '💛 Trứng nở thành các bé đuôi cong!', onDone: [...T8.map((i) => ['size', `trung/t${i}`, 0.004, 400, 0.12]), ...T8.map((i) => ['size', `phoi/b${i}`, 1, 300])] } },
        { voice: 'com', speaker: 'Cốm', text: 'Đủ ngày rồi! Bố gập người, cửa túi mở ra, từng tốp bé tí được đẩy ra ngoài. Bé chạm vào túi rồi cùng tớ đếm đủ năm tốp nhé!',
          focus: SINH, do: [['hide', 'trung'], ['size', 'boto/nap', 0.004, 0], ['show', 'phoi'], ...T8.map((i) => ['size', `phoi/b${i}`, 1, 0]), ...[1, 2, 3, 4, 5].map((i) => ['hide', `p${i}`])],
          interactive: { type: 'tap', seq: true, hint: '🐣 Chạm túi, đếm năm tốp bé', focus: SINH, settleMs: 2300, targets: [0, 1, 2, 3, 4].map((i) => ({ at: 'boto/tui', size: 92, do: sinh(i) })), doneText: '🖐️ Đủ năm tốp rồi, chào các bé!', onDone: [['hide', 'phoi'], ['size', 'boto/nap', 1, 500, 0.02], ['size', 'boto/tui', [0.86, 0.94, 0.80], 700], ['sfx', 'ding', 0.6]] } },
        { voice: 'cobien', speaker: 'Cô Cỏ Biển', text: 'Có lứa tới vài trăm bé đấy! Mới sinh ra, các bé đã giống bố mẹ, tự lo cho mình và trôi theo dòng nước. Việc của bố thế là xong.',
          focus: { target: [C + 0.35, 1.22, -1.2], yaw: 0, pitch: 6, dist: 4.3, fov: 41, up: 0.02 },
          do: [['hide', 'phoi'], ['size', 'boto/nap', 1, 0], ['size', 'boto/tui', [0.86, 0.94, 0.80], 0], ['walk', 'cobien', [C + 1.75, -0.1], [C + 1.4, 3], 1.5], ['walk', 'com', [C + 3.35, 0.1], [C + 1.8, 3], 1.7], ['walk', 'cunkl', [C + 4.0, 0.5], [C + 2.2, 3], 1.7], ['walk', 'doozie', [C - 2.75, -0.05], [C - 1.8, 3], 1.7], ['walk', 'vet', [C - 3.45, 0.35], [C - 2.2, 3], 1.7], ['delay', 1500, ['pose', 'cobien', 'pointAt', [C + 1.1, 0.8], true]], ...TOI.flatMap((p, i) => [['delay', 3200 + i * 350, ['path', `p${i + 1}`, [p, [p[0] + 0.3, p[1] + 0.35, p[2] + 0.1], [p[0] + 1.3, p[1] + 0.9, p[2] - 0.4], [p[0] + 3.0, p[1] + 1.7, p[2] - 1.6]], 9000, { face: false }]]])] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Bụng tròn là tớ thấy đúng, còn chữ “mẹ” là tớ đoán sai. Người mang bầu là bố! Đính chính, đính chính! Về sửa bản tin thôi!',
          do: [...[1, 2, 3, 4, 5].map((i) => ['hide', `p${i}`]), ['walk', 'vet', [C - 2.2, 0.5], [C - 1.9, 4], 1.5], ['delay', 900, ['xu', 1200]], ['delay', 2900, ['loa', 2400, [C - 1.9, 4]]], ['delay', 3000, ['pose', 'doozie', 'clap', [C - 1.3, 4]]]] },
      ] },
    { id: 's4', title: 'Bể nghỉ đã trống', zone: 'a', light: 'golden',
      camera: { target: [A + 1.35, 1.16, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 1.6, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.55, z: 0.15, yaw: 10 }, com: { x: A + 1.6, z: 0.3, yaw: 12 }, doozie: { x: A + 0.8, z: 0.35, yaw: 18 }, cunkl: { x: A + 0.05, z: 0.4, yaw: 22 }, cobien: { x: A + 1.95, z: -0.75, yaw: 5 } },
      setup: [['hide', 'cabe']],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Mắt nhìn đúng mà miệng đoán vội thì tin vẫn sai. Bé lau tấm bảng giúp tớ, tớ hứa viết lại từng chữ cho chắc!',
          do: [['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true], ['delay', 800, ['pose', 'com', 'cheer', [A + 1.8, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Bản tin mới sạch sẽ, rõ ràng!', onDone: [['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít chỉ còn sai một chỗ thôi. Bé chạm vào chỗ ấy, rồi chọn người thật sự mang chiếc túi trứng nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A + 1.9, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Mang trứng trong túi', 'chính là', 'cá ngựa mẹ'], wrongPart: 2, options: ['bác cá mập', 'cá ngựa bố'], answer: 1, wrong: '🤔 Nhớ chiếc túi tròn của ai nào!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'cobien', speaker: 'Cô Cỏ Biển', text: 'Bể trống rồi, bạn ấy đã về nhà! Cá ngựa ngoài biển đang ít dần. Cô trồng thêm cỏ, và mong mọi người đừng mua cá ngựa khô nhé.',
          focus: { target: [A - 0.55, 0.92, -0.75], yaw: 0, pitch: 5, dist: 3.5, fov: 41, up: 0.05 },
          do: [['walk', 'cobien', [A - 0.28, -0.72], [A + 0.0, 3], 1.7], ['walk', 'cunkl', [A - 2.3, 0.1], [A - 1.7, 3], 1.7], ['walk', 'doozie', [A + 0.55, 0.1], [A + 0.1, 3], 1.4], ['delay', 1800, ['pose', 'cobien', 'pointAt', [A - 0.7, 0.8], true]], ['delay', 2200, ['emit', 'bubbles', { at: 'be', d: [-0.35, 0.15, 0.1] }, { n: 6 }]], ['delay', 2600, ['pose', 'cunkl', 'cheer', [A - 1.7, 3]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Mẹ làm ra trứng, bố mang trứng, hai bạn chia việc khéo ghê! Còn ở nhà bé, ai sẽ dọn mâm, gấp áo, tưới cây?',
          do: [['walk', 'doozie', [A + 0.75, 0.45], [A + 0.9, 4], 1.4], ['walk', 'cobien', [A + 1.45, -0.7], [A + 1.2, 3], 1.7], ['walk', 'cunkl', [A - 0.05, 0.35], [A + 0.4, 4], 1.8], ['delay', 1300, ['pose', 'doozie', 'wave', [A + 0.9, 4], true]]],
          interactive: { type: 'pick', hint: '🏠 Việc nhà thì ai làm?', options: ['Để một người làm hết', 'Cả nhà cùng góp tay'], answer: 1, wrong: '🤔 Một người làm hết thì mệt lắm, chọn lại nhé!', doneText: '🤝 Người thương nhau thì chia việc!', onDone: [['pose', 'doozie', 'cheer', [A + 0.9, 4]], ['pose', 'cunkl', 'cheer', [A + 0.3, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Thẻ Siêu Lạ số hai mươi mốt đang chờ. Bé trả lời hai câu đố để nhận thẻ nhé!',
          do: [['pose', 'com', 'cheer', [A + 1.6, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Ai mang trứng trong túi?', options: ['Cá ngựa mẹ', 'Bà cá ngựa', 'Cá ngựa bố'], answer: 2, praise: 'Đúng rồi! Bố mang trứng, rồi bố sinh con.', hint: 'Nhớ bạn có chiếc túi tròn vàng nhé!' },
            { q: 'Cá ngựa bám vào cỏ bằng gì?', options: ['Chiếc đuôi quấn chặt', 'Hai bàn tay', 'Cái mõm dài'], answer: 0, praise: 'Chính xác! Quấn đuôi thì khỏi trôi.', hint: 'Nhớ chỗ cuối cùng bé soi dưới thảm cỏ nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ số hai mươi mốt đây! Ơ, vịnh lạnh nhắn tin: hai bạn lông xù nằm ngửa, nắm tay nhau chơi kéo co? Lên xe, đi xem tận nơi!',
          do: [['walk', 'vet', [A + 1.5, 0.62], [A + 1.6, 4], 2.4], ['walk', 'com', [A + 2.3, 0.3], [A + 1.9, 4], 1.4], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1.4, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]], ['delay', 2600, ['sfx', 'ding', 0.7]], ['delay', 3000, ['pose', 'vet', 'gasp', [A + 1.6, 4], true]], ['delay', 4600, ['loa', 2200, [A + 1.6, 4]]]] },
      ] },
  ],
};
