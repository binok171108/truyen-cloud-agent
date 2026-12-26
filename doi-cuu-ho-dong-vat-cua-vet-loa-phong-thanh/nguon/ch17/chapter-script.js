// Chương 17 · Chú lười ba ngón bơi rất giỏi (bò trên đất rất chậm, bụng đầy hơi nên nổi, tay dài sải như chèo, nhanh gấp chừng ba lần). Nguồn: facts/ch17.md
// Ba khu trên một lối cầu ván: a bến nhà nổi sơn màu (x -12,5) · b rừng ngập có bờ đất và hàng cọc (x 0) · c chiếc xuồng khổng lồ cắt dọc làm bể bơi (x 12,5)
const A = -12.5, B = 0, C = 12.5, S = 2.6, NUOC = -0.14 - 0.10 * S;                // S = cỡ bạn lười; NUOC = độ cao gốc khi nổi ở lạch
const BANG = { target: [A + 2.95, 0.74, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const CAY = { target: [A - 1.08, 0.80, -1.8], yaw: 0, pitch: 6, dist: 3.15, fov: 41, up: 0.04 };
const BO = { target: [B - 1.52, 0.42, -1.35], yaw: 0, pitch: 10, dist: 2.6, fov: 41, up: 0.03 };
const LACH = { target: [B + 0.1, 0.36, -1.35], yaw: 0, pitch: 12, dist: 2.75, fov: 41, up: 0.03 };
const BIG = [C - 0.12, 0.537, -1.80], TO = { target: [C + 0.02, 1.02, -1.75], yaw: 0, pitch: 8, dist: 2.9, fov: 41, up: 0.03 };
const BUNG = { target: [C - 0.04, 0.86, -1.6], yaw: 0, pitch: 6, dist: 1.36, fov: 41, up: 0.02 };
const DUA = { target: [C - 0.06, 1.06, -2.0], yaw: 0, pitch: 9, dist: 3.5, fov: 41, up: 0.03 };
const RONG = { target: [A + 0.95, 0.98, -0.4], yaw: 0, pitch: 6, dist: 5.0, fov: 41 };
const SA = { target: [A + 2.12, 0.80, -0.66], yaw: 20, pitch: 11, dist: 1.6, fov: 41, up: 0.03 };
// sải tay kiểu bơi chó: hai tay lệch nhau nửa nhịp, khuỷu gập theo; chân sau chỉ đẩy nhẹ
const boi = (k, a = 34, hz = 0.5) => [['flap', `${k}/vaiA`, 'z', a, hz], ['flap', `${k}/vaiB`, 'z', a, hz, 0.5], ['flap', `${k}/khuyuA`, 'z', a * 0.5, hz, 0.22], ['flap', `${k}/khuyuB`, 'z', a * 0.5, hz, 0.72], ['flap', `${k}/hongA`, 'z', a * 0.35, hz, 0.5], ['flap', `${k}/hongB`, 'z', a * 0.35, hz], ['flap', `${k}/co`, 'z', 3, hz * 0.5]];
// bò trên đất: bụng lết, tay với tới rồi kéo, chân sau lê theo
const nam = (k) => [['turn', `${k}/vaiA`, [0, 0, 17], 0], ['turn', `${k}/vaiB`, [0, 0, 17], 0], ['turn', `${k}/khuyuA`, [0, 0, -20], 0], ['turn', `${k}/khuyuB`, [0, 0, -20], 0], ['turn', `${k}/hongA`, [0, 0, -14], 0], ['turn', `${k}/hongB`, [0, 0, -14], 0]];
const bo = (k, a = 11, hz = 0.3) => [['flap', `${k}/vaiA`, 'y', a * 1.3, hz], ['flap', `${k}/vaiB`, 'y', a * 1.3, hz, 0], ['flap', `${k}/khuyuA`, 'z', a * 0.6, hz, 0.25], ['flap', `${k}/khuyuB`, 'z', a * 0.6, hz, 0.75], ['flap', `${k}/co`, 'z', 3, hz]];
const chop = (k, t) => [['delay', t, ['size', `${k}/miA`, [1.03, 1, 1.05], 0]], ['delay', t, ['size', `${k}/miB`, [1.03, 1, 1.05], 0]], ['delay', t + 420, ['size', `${k}/miA`, 0.6, 0]], ['delay', t + 420, ['size', `${k}/miB`, 0.6, 0]]];
const MO = (k) => [['size', `${k}/miA`, 0.6, 0], ['size', `${k}/miB`, 0.6, 0]];                 // mí thu nhỏ vào trong mắt = mắt mở
const X = [B - 1.59, B - 1.12, B - 0.69, B + 0.21, B + 1.11];                                    // gốc bạn lười khi mũi tới từng cọc
const coc = (i) => ({ at: `coc${i + 1}`, size: 78, do: [['path', 'lb', [[X[i], NUOC, -1.68], [X[i + 1], NUOC, -1.68]], 1300, { pitch: 0, ease: false }], ['turn', 'dongho/kim', [0, 0, -119.9 * i], 1300, [0, 0, -119.9 * (i - 1)]], ['sfx', 'splash', 0.35], ['delay', 1250, ['size', `so${i}`, 1.25, 300, 0.05]], ['delay', 1250, ['sfx', 'ding', 0.5]], ['delay', 500, ['emit', 'splash', { at: 'lb', d: [0.42, 0.24, 0.1] }, { n: 7 }]]] });
const la = (i) => ({ at: `big/la${i}`, size: 66, do: [['size', `big/la${i}`, 0.86, 500], ['size', `big/hoi${i}`, 1, 700, 0.05], ['sfx', 'bubble', 0.7], ['emit', 'bubbles', { at: `big/hoi${i}`, d: [0, 0.05, 0.25] }, { n: 7 }]] });
export const CHAPTER_SCRIPT = {
  n: 17, id: 'dongvatla-ch17', v: 1, icon: '🦥', title: 'Chú lười ba ngón bơi rất giỏi',
  lesson: 'Lười bò rất chậm, nhưng xuống nước thì nổi như phao và bơi nhanh gấp chừng ba lần. Đừng chê bạn chỉ vì một điểm yếu nhé!',
  cast: [['xuongla', 'Anh Xuồng Lá', 1.14]],
  props: {
    lcay: { zone: 'a', model: 'luoi', scale: 2.4, at: [A - 1.50, 1.45, -2.70], rot: [0, 180, -90] },
    lnuoc: { zone: 'a', model: 'luoi', scale: 2.4, at: [A - 0.6, -0.7, -1.95], hidden: true },
    saban: { zone: 'a', at: 'sa' },
    day1: { zone: 'a', model: 'day', at: [A + 1.72, 0.592, -0.50] }, day2: { zone: 'a', model: 'day', at: [A + 2.02, 0.578, -0.50] }, day3: { zone: 'a', model: 'day', at: [A + 2.32, 0.592, -0.50] },
    lsa: { zone: 'a', model: 'luoi', scale: 0.8, at: [A + 1.60, 0.925, -0.655], rot: [180, 0, 0] },
    lb: { zone: 'b', model: 'luoi', scale: S, at: [B - 2.49, -0.045, -1.72] },
    dongho: { zone: 'b', at: 'dongho', rot: [0, -6, 0], scale: 0.86 },
    so0: { zone: 'b', model: 'so1', at: [B - 1.1, 0.66, -2.16], hidden: true }, so1: { zone: 'b', at: [B - 0.2, 0.66, -2.16], hidden: true }, so2: { zone: 'b', at: [B + 0.7, 0.66, -2.16], hidden: true }, so3: { zone: 'b', at: [B + 1.6, 0.66, -2.16], hidden: true },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    big: { zone: 'c', model: 'luoito', scale: 4.2, at: BIG, rot: [9, -12, 0], hidden: true },
    dat: { zone: 'c', model: 'luoi', scale: 2.0, at: [C - 1.47, 1.16, -2.84], hidden: true },
    boi: { zone: 'c', model: 'luoi', scale: 2.0, at: [C - 1.47, 0.79, -1.80], hidden: true },
  },
  flocks: [{ model: 'chim', at: [A + 1, 5.0, -15], r: [9, 0.6, 2], n: 5, v: 0.6, s: 1.4, kind: 'fly' }, { model: 'chim', at: [C, 5.4, -16], r: [9, 0.5, 2], n: 5, v: 0.6, s: 1.4, kind: 'fly', ph: 2 }, { model: 'ca2', at: [C + 1.3, 0.55, -2.15], r: [0.55, 0.1, 0.06], n: 4, v: 0.25, s: 0.5 }],
  dress: [],
  butterflies: [['Xanh', -7.2, 1.0, -0.5, 0.5, 0.9], ['Vang', 3.0, 0.95, -0.6, 0.5, 0.9], ['Xanh', -4.2, 1.1, -0.9, 0.5, 0.8], ['Hong', 16.3, 1.0, -0.4, 0.5, 0.8]],
  scenes: [
    { id: 's1', title: 'Tõm một cái ở bến nhà nổi', zone: 'a', light: 'day',
      camera: { target: [A + 0.15, 1.12, -0.5], yaw: 0, pitch: 7, dist: 6.2, fov: 41 }, close: { target: [A + 0.2, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cunkl: { x: A - 2.45, z: 0.4, yaw: 25 }, vet: { x: A - 0.55, z: 0.4, yaw: 8 }, com: { x: A + 0.35, z: 0.3, yaw: -5 }, doozie: { x: A + 1.1, z: 0.45, yaw: -12 }, xuongla: { x: A + 1.95, z: 0.05, yaw: -18 } },
      setup: [...MO('lcay'), ...MO('lnuoc'), ...MO('lsa'), ['flap', 'lcay/vaiA', 'z', 13, 0.12], ['flap', 'lcay/vaiB', 'z', 13, 0.12, 0.5], ['flap', 'lcay/dau', 'y', 14, 0.08], ['turn', 'lcay/dau', [0, 50, 0], 0], ['turn', 'lnuoc/dau', [0, 34, 0], 0]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Xe Tin Nóng dập dềnh ghé một bến nhà nổi giữa rừng ngập nước ở Pa-na-ma, Trung Mỹ. Anh Xuồng Lá gác mái chèo, ra đón cả đội.',
          do: [['pose', 'xuongla', 'wave', [A + 1.4, 3]], ['delay', 1200, ['pose', 'com', 'wave', [A + 0.9, 3]]], ['delay', 1800, ['pose', 'doozie', 'wave', [A + 1.4, 3]]], ['delay', 2300, ['bay', 1400]]] },
        { voice: 'xuongla', speaker: 'Anh Xuồng Lá', text: 'Nhìn lên cây kia kìa! Một chú lười ba ngón. Bạn ấy nhón một tay, nghỉ một lát, rồi mới nhón tới tay kia.',
          focus: { ...CAY, target: [A - 1.15, 1.08, -1.9], pitch: 4, dist: 2.7 },
          do: [['walk', 'xuongla', [A - 0.12, 0.05], [A - 0.7, 1.4], 1.7], ['walk', 'vet', [A + 0.75, 0.6], [A + 0.4, 3], 1.8], ['walk', 'com', [A + 1.35, 0.3], [A + 0.2, 1.8], 1.4], ['walk', 'doozie', [A + 2.0, 0.4], [A + 1.2, 2], 1.4], ['delay', 1500, ['pose', 'xuongla', 'pointAt', [A - 0.9, 1.4], true]], ['path', 'lcay', [[A - 1.50, 1.45, -2.70], [A - 1.505, 1.25, -2.70]], 5200, { face: false }]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Chậm ơi là chậm, chờ mà buồn ngủ luôn... Ối, bạn ấy tuột tay rồi! Tõm!',
          focus: CAY,
          do: [['walk', 'vet', [A + 0.75, 0.65], [A + 0.4, 3], 1.6], ['walk', 'xuongla', [A + 1.3, 0.02], [A + 0.2, 1.4], 1.4], ['walk', 'com', [A + 1.95, 0.2], [A + 0.9, 1.6], 1.6], ['walk', 'doozie', [A - 0.25, 0.1], [A - 0.6, 1.2], 2.2], ['delay', 1100, ['pose', 'doozie', 'pointAt', [A - 0.6, 1.1], true]], ['delay', 3300, ['path', 'lcay', [[A - 1.505, 1.25, -2.70], [A - 1.12, 1.02, -2.40], [A - 0.92, 0.35, -2.10], [A - 0.86, -0.75, -1.98]], 620, { face: false, ease: false }]], ['delay', 3300, ['sfx', 'whoosh', 0.5]], ['delay', 3780, ['sfx', 'splash', 0.9]], ['delay', 3760, ['emit', 'splash', [A - 0.86, 0.02, -1.95], { n: 26 }]], ['delay', 3900, ['emit', 'ring', [A - 0.86, -0.08, -1.95], { n: 3 }]], ['delay', 3950, ['hide', 'lcay']], ['delay', 3900, ['pose', 'doozie', 'gasp', [A - 0.4, 1.4], true]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Trên cây đã chậm thế thì rơi xuống nước là chìm nghỉm! Khỏi nhìn thêm, tớ viết Bảng Tin luôn!',
          focus: BANG,
          do: [['hide', 'lcay'], ['walk', 'vet', [A + 2.62, 0.12], [A + 2.8, 3], 2.6], ['walk', 'cunkl', [A - 1.85, 0.25], [A - 1.0, 1.4], 1.6], ['walk', 'com', [A + 0.85, 0.35], [A + 2.0, 2], 1.6], ['delay', 1500, ['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 2.7, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Cậu quay lưng đi viết sớm quá. Ngoái lại mà nhìn cho kỹ: cái gì đang trôi lững lờ kia?',
          focus: { target: [A - 1.15, 0.36, -1.2], yaw: 0, pitch: 9, dist: 3.1, fov: 41, up: 0.05 },
          do: [['put', 'lnuoc', [A - 0.50, -0.62, -1.42], [0, 180, 0], 0], ...boi('lnuoc', 30, 0.45), ['path', 'lnuoc', [[A - 0.50, -0.62, -1.42], [A - 0.62, -0.37, -1.42], [A - 0.95, -0.37, -1.38], [A - 1.40, -0.37, -1.34]], 8000, { pitch: 0, ease: false }], ['delay', 900, ['emit', 'splash', { at: 'lnuoc', d: [-0.3, 0.3, 0.1] }, { n: 8 }]], ['walk', 'doozie', [A + 0.75, 0.3], [A - 0.4, 1.2], 1.5], ['walk', 'com', [A + 1.45, 0.35], [A - 0.2, 1.4], 1.5], ['delay', 500, ['pose', 'cunkl', 'pointAt', [A - 1.2, 1.4], true]], ['walk', 'vet', [A + 0.02, 0.35], [A - 0.8, 1.3], 2.6], ['delay', 3000, ['xu', 1800]], ['delay', 3100, ['sfx', 'oops']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Một cái mũi ngẩng lên khỏi mặt nước! Bạn ấy đang bơi, hay đang cần giúp hả anh Xuồng Lá? Mình ra cầu ván xem cho rõ nhé!',
          focus: { ...RONG, target: [A + 0.5, 0.98, -0.4] },
          do: [['path', 'lnuoc', [[A - 1.40, -0.37, -1.34], [A - 1.95, -0.37, -1.5], [A - 2.25, -0.37, -2.5]], 8000, { pitch: 0, ease: false }], ['walk', 'com', [A + 1.0, 0.4], [A + 1.0, 3], 1.5], ['walk', 'doozie', [A + 0.4, 0.15], [A + 0.9, 2.2], 1.4], ['walk', 'xuongla', [A + 1.72, 0.02], [A + 1.2, 3], 1.4], ['delay', 1000, ['pose', 'com', 'gasp', [A + 1.1, 3], true]], ['delay', 2900, ['pose', 'xuongla', 'cheer', [A + 1.3, 3]]]] },
      ] },
    { id: 's2', title: 'Một phút bò, một phút bơi', zone: 'b', light: 'day',
      camera: { target: [B - 0.15, 1.12, -0.5], yaw: 0, pitch: 7, dist: 6.1, fov: 41 }, close: { target: [B - 0.2, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { xuongla: { x: B - 3.35, z: 0.25, yaw: 25 }, vet: { x: B - 0.4, z: 0.6, yaw: -5 }, com: { x: B + 1.95, z: 0.3, yaw: -25 }, cunkl: { x: B + 2.65, z: 0.55, yaw: -30 }, doozie: { x: B + 0.95, z: 0.4, yaw: -20 } },
      setup: [...MO('lb'), ...nam('lb'), ...bo('lb', 6, 0.16), ['turn', 'lb/dau', [0, -32, 0], 0], ['flap', 'lb/dau', 'y', 10, 0.09]],
      beats: [
        { voice: 'xuongla', speaker: 'Anh Xuồng Lá', text: 'Bạn ấy ổn, vừa bơi về bờ đất quen thuộc đấy. Mình đứng sau dây, cách ít nhất hai mét, nói khẽ và không bật đèn chớp nhé.',
          focus: { target: [B - 2.35, 0.80, -0.7], yaw: 0, pitch: 7, dist: 3.9, fov: 41, up: 0.05 },
          do: [['pose', 'xuongla', 'wave', [B - 2.9, 3], true], ['delay', 1900, ['pose', 'xuongla', 'pointAt', [B - 2.4, 1.4], true]], ['delay', 2400, ['pose', 'com', 'cheer', [B + 1.2, 3]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Chân sau yếu, móng thì dài vướng víu. Lên bờ là bạn ấy phải chống hai tay kéo mình đi, bụng lết trên đất.',
          focus: { target: [B - 2.3, 0.22, -1.6], yaw: 0, pitch: 9, dist: 1.8, fov: 41, up: 0.05 },
          do: [...bo('lb', 13, 0.32), ...chop('lb', 1500), ...chop('lb', 4200)] },
        { voice: 'com', speaker: 'Cốm', text: 'Mình thử bấm giờ nhé! Bé xoay kim đồng hồ đúng một phút, xem bạn ấy bò từ cọc xanh qua được mấy cọc nào!',
          focus: BO, do: [['walk', 'vet', [B + 1.2, 0.85], [B + 0.4, 3], 1.6], ['walk', 'doozie', [B + 3.3, 0.4], [B + 2, 3], 1.8], ['put', 'lb', [B - 2.49, -0.045, -1.72], [0, 0, 0], 0]],
          interactive: { type: 'spin', hint: '⏱️ Xoay cho kim chạy một vòng', at: { at: 'dongho', d: [0, 0.86, 0.05] }, size: 190, turns: 2.5, focus: BO, helpMs: 3800, drive: [['turn', 'dongho/kim', [0, 0, -359.9], [0, 0, 0]], ['path', 'lb', [[B - 2.49, -0.045, -1.72], [B - 2.0, -0.045, -1.72], [X[0], -0.07, -1.72]], null, { pitch: 0 }]], during: [['sfx', 'click', 0.3]], duringMs: 500, steps: [{ at: 0.02, do: bo('lb', 14, 0.5) }, { at: 0.55, hint: '🐢 Sắp tới cọc kế rồi' }],
            doneText: '⏱️ Một phút bò: một cọc!', onDone: [['size', 'so0', 1.25, 300, 0.05], ['sfx', 'ding'], ...bo('lb', 5, 0.16)] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Bạn ấy trườn xuống nước rồi. Cũng một phút như lúc nãy, bé chạm từng cọc để đếm xem bơi qua được mấy cọc nhé!',
          focus: LACH, do: [['hide', 'so0'], ['put', 'dongho', [B - 1.55, -0.12, -2.45], [0, 4, 0], 0], ['turn', 'dongho/kim', [0, 0, 0], 0], ...['vaiA', 'vaiB', 'khuyuA', 'khuyuB', 'hongA', 'hongB'].map((n) => ['turn', `lb/${n}`, [0, 0, 0], 0]), ...boi('lb', 32, 0.75), ['path', 'lb', [[X[0], -0.07, -1.72], [B - 1.35, -0.22, -1.70], [X[1], NUOC, -1.68]], 1300, { pitch: 0 }], ['delay', 900, ['sfx', 'splash', 0.4]], ['delay', 900, ['emit', 'splash', [B - 0.70, -0.02, -1.6], { n: 10 }]]],
          interactive: { type: 'tap', seq: true, settleMs: 2000, hint: '🏊 Chạm từng cọc để đếm', focus: LACH, targets: [coc(1), coc(2), coc(3)], doneText: '🏊 Một phút bơi: ba cọc!', onDone: [...boi('lb', 20, 0.4), ['bob', 'lb', [0, 0.02, 0], 0.4]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Bò được một cọc, bơi được những ba cọc! Mũi vẫn ngẩng, lưng vẫn nổi. Bạn ấy giấu cái phao nào trong bụng à?',
          focus: { target: [B + 1.05, 0.62, -0.75], yaw: 0, pitch: 8, dist: 3.1, fov: 41, up: 0.05 },
          do: [['hide', 'so0'], ...['so1', 'so2', 'so3'].flatMap((k) => [['show', k], ['size', k, 1.25, 0]]), ['put', 'dongho', [B - 1.55, -0.12, -2.45], [0, 4, 0], 0], ['put', 'lb', [X[4], NUOC, -1.68], [0, 0, 0], 0], ...boi('lb', 20, 0.4), ['walk', 'vet', [B + 0.35, 0.35], [B + 0.7, 3], 1.6], ['delay', 1300, ['pose', 'vet', 'pointAt', [B + 1.2, 1.8], true]], ['delay', 3600, ['pose', 'vet', 'inspectGlasses', [B + 1.0, 2.4]]]] },
      ] },
    { id: 's3', title: 'Chiếc phao trong bụng', zone: 'c', light: 'golden',
      camera: { target: [C + 0.0, 1.22, -0.6], yaw: 0, pitch: 7, dist: 6.3, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.6, fov: 41 },
      startActors: { vet: { x: C - 2.35, z: 0.1, yaw: 15 }, cunkl: { x: C - 3.35, z: 0.45, yaw: 25 }, com: { x: C + 2.05, z: 0.3, yaw: -20 }, xuongla: { x: C + 2.85, z: 0.0, yaw: -25 }, doozie: { x: C - 1.6, z: 0.65, yaw: 15 } },
      setup: [...[1, 2, 3].map((i) => ['size', `big/hoi${i}`, 0.004, 0]), ...MO('big'), ...MO('dat'), ...MO('boi'), ['turn', 'big/dau', [0, -26, 0], 0], ['turn', 'dat/dau', [0, -28, 0], 0], ['turn', 'boi/dau', [0, -28, 0], 0]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ ơi, lần này tớ nhìn thật lâu đây! Quác quác, chú lười ơi, to lên nào, to bằng cái xuồng luôn!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.9, 2]], ['delay', 900, ['loa', 2400, [C - 1.5, 3]]], ['delay', 2200, ['size', 'big', 1, 1500, 0.05]], ['delay', 2150, ['sfx', 'whoosh']], ...boi('big', 20, 0.3).map((c) => ['delay', 2300, c]), ['delay', 3300, ['emit', 'splash', [C, 1.05, -1.5], { n: 20, area: [1.2, 0.05, 0.1] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 1.0, 2]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 1.5, 2]]]] },
        { voice: 'xuongla', speaker: 'Anh Xuồng Lá', text: 'Bể này cắt dọc nên nhìn được cả dưới nước. Bé rê ống nhòm tìm ba món đồ bơi của bạn lười: tay dài, móng cong, mũi ngẩng!',
          focus: TO, do: [['size', 'big', 1, 0], ...boi('big', 9, 0.22), ...chop('big', 2500)],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm tìm ba chỗ', focus: TO, from: [C - 1.25, 0.65, -1.3], targets: [{ at: 'big/khuyuA', label: 'Tay dài', size: 46 }, { at: { at: 'big/banA', d: [0.24, 0, 0.05] }, label: 'Móng cong', size: 46 }, { at: { at: 'big/dau', d: [0.24, 0.05, 0.05] }, label: 'Mũi ngẩng', size: 46 }], doneText: '🎉 Đủ bộ đồ bơi rồi!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Tay trước dài hơn chân sau nhiều, y như hai mái chèo. Bé vuốt qua trái, qua phải, giúp bạn ấy sải từng tay một!',
          focus: TO, do: [['size', 'big', 1, 0]],
          interactive: { type: 'swipe', hint: '🛶 Vuốt trái, vuốt phải để sải tay', at: { at: 'big/than', d: [0.25, 0, 0.35] }, size: 230, need: 1500, helpMs: 4200, focus: TO, drive: [['move', 'big', [0.42, 0, 0], [0, 0, 0]]], during: [['emit', 'bubbles', { at: 'big/banA', d: [0, 0, 0.1] }, { n: 4 }], ['sfx', 'splash', 0.22]], duringMs: 700, steps: [{ at: 0.02, do: boi('big', 40, 0.6) }, { at: 0.5, hint: '👍 Tay này rồi tới tay kia' }], doneText: '🛶 Sải tay như chèo xuồng!', onDone: boi('big', 18, 0.3) } },
        { voice: 'xuongla', speaker: 'Anh Xuồng Lá', text: 'Giờ mở cửa nhìn vào bụng. Dạ dày to chứa đầy lá đang ủ men. Bé chạm từng đám lá xem có gì sủi lên nào!',
          focus: BUNG, do: [['size', 'big', 1, 0], ...boi('big', 7, 0.2), ['move', 'big', [0, -0.16, 0], 900, [0.42, 0, 0]], ['turn', 'big/nap', [-150, 0, 0], 800], ['delay', 900, ['size', 'big/nap', 0.02, 400, 1]], ...[1, 2, 3].map((i) => ['size', `big/hoi${i}`, 0.004, 0])],
          interactive: { type: 'tap', hint: '🍃 Chạm từng đám lá trong bụng', focus: BUNG, settleMs: 1100, targets: [la(1), la(2), la(3)], drive: [['move', 'big', [0, -0.06, 0], [0, -0.16, 0]]], doneText: '🫧 Bụng đầy hơi, nổi lên rồi!', onDone: [['bob', 'big', [0, 0.018, 0], 0.4]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Hóa ra phao là hơi trong bụng! Có phao nâng sẵn, bạn ấy chỉ việc ngẩng mũi lên thở và chèo tay thôi.',
          focus: { target: [C - 0.72, 0.84, -1.0], yaw: 0, pitch: 7, dist: 3.5, fov: 41, up: 0.05 },
          do: [['size', 'big', 1, 0], ['turn', 'big/nap', [-150, 0, 0], 0], ['size', 'big/nap', 0.02, 0], ...[1, 2, 3].flatMap((i) => [['size', `big/hoi${i}`, 1, 0], ['size', `big/la${i}`, 0.86, 0]]), ['move', 'big', [0.25, -0.06, 0], 900, [0, -0.06, 0]], ['walk', 'doozie', [C - 1.75, 0.0], [C - 1.3, 3], 1.5], ['delay', 1000, ['pose', 'doozie', 'pointAt', [C - 0.9, 1.8], true]], ['delay', 3600, ['pose', 'doozie', 'cheer', [C - 1.2, 3], true]]] },
        { voice: 'xuongla', speaker: 'Anh Xuồng Lá', text: 'Các nhà nghiên cứu kể: lười bơi nhanh gấp chừng ba lần lúc bò trên đất. Bé kéo thanh cho hai bạn cùng xuất phát, thử xem sao!',
          focus: DUA, do: [['bob', 'big'], ['size', 'big', 0.03, 450, 1], ['delay', 470, ['hide', 'big']], ...nam('dat'), ['delay', 300, ['size', 'dat', 1, 500, 0.05]], ['delay', 300, ['size', 'boi', 1, 500, 0.05]], ['walk', 'doozie', [C - 2.15, 0.5], [C - 1.5, 3], 1.4]],
          interactive: { type: 'slider', hint: '🏁 Kéo cho hai bạn cùng đi', from: '🏁', to: '🚩', focus: DUA, drive: [['path', 'dat', [[C - 1.47, 1.16, -2.84], [C - 1.07, 1.16, -2.84], [C - 0.67, 1.16, -2.84]], null, { pitch: 0 }], ['path', 'boi', [[C - 1.47, 0.79, -1.80], [C - 0.27, 0.79, -1.80], [C + 0.93, 0.79, -1.80]], null, { pitch: 0 }]], steps: [{ at: 0.03, do: [...bo('dat', 14, 0.5), ...boi('boi', 36, 0.8), ['sfx', 'whistle', 0.4]] }, { at: 0.55, hint: '🏊 Bạn dưới nước vượt xa rồi' }], doneText: '🚩 Đất một khúc, nước ba khúc!', onDone: [['fx', { at: 'boi', d: [0.3, 0.4, 0.2] }], ['sfx', 'ding'], ...boi('boi', 16, 0.3), ...bo('dat', 6, 0.2)] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Đính chính, đính chính! Chậm trên bờ đâu có nghĩa là chậm ở mọi nơi. Bạn ấy nổi như phao, sải như chèo xuồng!',
          focus: { target: [C - 0.75, 0.86, -0.7], yaw: 0, pitch: 7, dist: 4.0, fov: 41, up: 0.05 },
          do: [['hide', 'big'], ['path', 'dat', [[C - 0.68, 1.16, -2.84], [C - 0.67, 1.16, -2.84]], 100, { pitch: 0 }], ['path', 'boi', [[C + 0.92, 0.79, -1.80], [C + 0.93, 0.79, -1.80]], 100, { pitch: 0 }], ['walk', 'vet', [C - 1.35, 0.3], [C - 1.1, 4], 1.7], ['delay', 800, ['xu', 1200]], ['delay', 2300, ['loa', 2600, [C - 1.0, 4]]], ['delay', 2600, ['pose', 'doozie', 'clap', [C - 1.6, 3]]], ['delay', 2800, ['pose', 'cunkl', 'clap', [C - 2.4, 3]]]] },
      ] },
    { id: 's4', title: 'Chiếc cầu dây giữa hai ngọn cây', zone: 'a', light: 'morning',
      camera: { target: [A + 1.15, 1.10, -0.5], yaw: 0, pitch: 7, dist: 6.0, fov: 41 }, close: { target: [A + 1.5, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.72, z: 0.28, yaw: 5 }, com: { x: A + 1.55, z: 0.4, yaw: 12 }, cunkl: { x: A + 0.8, z: 0.45, yaw: 18 }, doozie: { x: A - 0.1, z: 0.25, yaw: 20 }, xuongla: { x: A - 0.95, z: 0.2, yaw: 22 } },
      setup: [['hide', 'lcay'], ['hide', 'lnuoc'], ...MO('lsa')],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Lần này tớ viết sai rõ to, lại còn vẽ cả sóng với bong bóng. Bé xóa sạch giúp tớ, xóa cả bong bóng luôn nhé!',
          do: [['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true], ['delay', 900, ['pose', 'com', 'cheer', [A + 1.8, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin đã kiểm chứng đây!', onDone: [['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Còn dòng tít nữa! Bé chạm vào khúc chưa đúng, rồi thay bằng điều tụi mình vừa đếm tận mắt nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A + 1.9, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Chú lười ba ngón', 'rơi xuống nước', 'là chìm nghỉm'], wrongPart: 2, options: ['là bơi rất giỏi', 'là hóa thành cá'], answer: 0, wrong: '🤔 Nhớ lại ba chiếc cọc nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'xuongla', speaker: 'Anh Xuồng Lá', text: 'Rừng bị đường xe cắt ngang thì lười phải bò qua đường, nguy lắm. Bé ráp ba đoạn dây làm cầu, để bạn ấy đi luôn trên cao nhé!',
          focus: SA, do: [['walk', 'xuongla', [A + 1.12, 0.18], [A + 1.6, 1.6], 1.8], ['walk', 'com', [A + 0.25, 0.55], [A + 1.2, 2], 1.6], ['walk', 'cunkl', [A - 0.5, 0.55], [A + 1.2, 2], 1.6], ['walk', 'vet', [A + 3.05, 0.45], [A + 2.6, 2], 1.4], ['delay', 1500, ['pose', 'xuongla', 'pointAt', [A + 1.8, 0.9], true]]],
          interactive: { type: 'drag', hint: '🪢 Kéo dây nối hai ngọn cây', focus: SA, items: [-0.24, 0, 0.24].map((x, i) => ({ prop: `day${i + 1}`, to: [A + 2.02 + x, 0.938, -0.66], rot: [0, 0, 0], size: 76, do: [['sfx', 'click', 0.6]] })), doneText: '🌉 Cầu xong, khỏi phải qua đường!', onDone: [['flap', 'lsa/vaiA', 'z', 20, 0.5], ['flap', 'lsa/vaiB', 'z', 20, 0.5, 0.5], ['path', 'lsa', [[A + 1.60, 0.925, -0.655], [A + 2.02, 0.925, -0.655], [A + 2.40, 0.925, -0.655]], 5000, { face: false }]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Bạn lười chậm trên bờ mà giỏi dưới nước. Vậy khi thấy một người bạn chạy chậm, mình nên nghĩ sao?', focus: null,
          do: [['flap', 'lsa/vaiA', 'z', 0, 1], ['flap', 'lsa/vaiB', 'z', 0, 1], ['walk', 'cunkl', [A + 0.75, 0.6], [A + 0.9, 4], 1.7], ['walk', 'com', [A - 0.78, 0.45], [A - 0.2, 3], 1.6], ['walk', 'xuongla', [A + 1.55, 0.15], [A + 1.2, 3], 1.4], ['delay', 1000, ['pose', 'cunkl', 'wave', [A + 0.9, 4], true]]],
          interactive: { type: 'pick', hint: '🤝 Thấy bạn chạy chậm thì sao?', options: ['Chắc bạn giỏi việc khác', 'Bạn ấy dở lắm'], answer: 0, wrong: '🤔 Nghĩ tới bạn lười dưới nước xem!', doneText: '💛 Ai cũng có chỗ thật giỏi!', onDone: [['pose', 'cunkl', 'cheer', [A + 0.9, 4]], ['pose', 'com', 'cheer', [A - 0.4, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Thẻ Siêu Lạ số mười bảy đang treo lủng lẳng trên cầu dây. Bé giải hai câu đố để gỡ xuống nào!', focus: null,
          do: [['pose', 'doozie', 'cheer', [A + 0.2, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Lười ba ngón di chuyển nhanh hơn ở đâu?', options: ['Dưới nước', 'Trên mặt đất', 'Trên đường nhựa'], answer: 0, praise: 'Đúng rồi! Bơi nhanh gấp chừng ba lần bò.', hint: 'Nhớ xem bạn ấy qua ba cọc ở đâu nhé!' },
            { q: 'Vì sao lười nổi được trên mặt nước?', options: ['Vì đeo phao', 'Vì lông làm bằng xốp', 'Vì bụng to có nhiều hơi'], answer: 2, praise: 'Chính xác! Hơi trong bụng nâng bạn ấy lên.', hint: 'Nhớ mấy đám lá sủi bọt trong bụng nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ số mười bảy đây rồi! Ủa, dưới rạn san hô có bạn cá nhỏ sống ngay trong một ngôi nhà biết chích kìa! Lặn thôi!',
          focus: { ...RONG, target: [A + 0.45, 0.98, -0.4] },
          do: [['walk', 'vet', [A + 0.25, 0.7], [A + 0.4, 4], 2.4], ['walk', 'cunkl', [A + 0.98, 0.5], [A + 0.7, 4], 1.4], ['delay', 1500, ['loa', 3000, [A + 0.4, 4]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1.4, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]], ['delay', 3600, ['pose', 'com', 'gasp', [A - 0.4, 3]]]] },
      ] },
  ],
};
