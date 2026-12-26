// Chương 20 · Thú mỏ vịt, loài thú lạ đẻ trứng (có lông, nuôi con bằng sữa nên là thú; lặn thì nhắm mắt, mỏ bắt tín hiệu điện rất yếu). Nguồn: facts/ch20.md
// Ba khu trên một lối đi: a Nhà Dương Xỉ bên vũng suối (x -12,5) · b suối cắt đứng có hang trên bờ (x 0) · c đáy suối khổng lồ và ổ lá trong hang (x 12,5)
const A = -12.5, B = 0, C = 12.5, S = 2.5;                                          // S = cỡ bạn thú mỏ vịt ở suối (phóng to cho bé dễ thấy)
const BANG = { target: [A - 3.0, 0.74, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const BAN = { target: [A - 1.35, 1.10, -1.75], yaw: 0, pitch: 7, dist: 2.2, fov: 41, up: 0.03 };
const VUNG = { target: [A + 1.12, 0.34, -1.8], yaw: 0, pitch: 17, dist: 2.35, fov: 41, up: 0.05 };
const SUOI = { target: [B - 0.85, 0.80, -1.5], yaw: 0, pitch: 13, dist: 3.05, fov: 41, up: 0.03 };
const HANG = { target: [B + 1.55, 1.18, -1.4], yaw: 0, pitch: 7, dist: 2.7, fov: 41, up: 0.05 };
const BE = [C - 1.02, 0.60, -1.70], K = 7.6;                                        // chỗ và cỡ bạn khổng lồ
const TO = { target: [C - 0.88, 0.98, -1.7], yaw: 0, pitch: 12, dist: 3.4, fov: 41, up: 0.03 };
const DAU = { target: [C - 0.42, 0.98, -1.5], yaw: 0, pitch: 16, dist: 2.1, fov: 41, up: 0.03 };
const LAI = { target: [C - 0.22, 0.80, -1.4], yaw: 0, pitch: 19, dist: 2.35, fov: 41, up: 0.05 };
const O = { target: [C + 2.42, 0.94, -1.5], yaw: 0, pitch: 13, dist: 2.35, fov: 41, up: 0.03 };
// quạt chân trước xen kẽ, chân sau lái nhẹ, đuôi đung đưa
const boi = (k, a = 38, hz = 0.9) => [['flap', `${k}/vaiA`, 'y', a, hz], ['flap', `${k}/vaiB`, 'y', a, hz, 0.0], ['flap', `${k}/banA`, 'z', a * 0.6, hz, 0.25], ['flap', `${k}/banB`, 'z', a * 0.6, hz, 0.75], ['flap', `${k}/hongA`, 'y', a * 0.25, hz * 0.5], ['flap', `${k}/hongB`, 'y', a * 0.25, hz * 0.5], ['flap', `${k}/duoi1`, 'y', a * 0.18, hz * 0.5], ['flap', `${k}/duoi2`, 'z', a * 0.2, hz * 0.5, 0.25]];
const lac = (k, a = 20, hz = 0.6) => [['flap', `${k}/dau`, 'y', a, hz], ['flap', `${k}/nguc`, 'y', a * 0.3, hz, 0.1]];
const MO = (k, t = 0) => [['size', `${k}/miA`, 0.6, t], ['size', `${k}/miB`, 0.6, t]];      // mí lùi vào trong mắt = mắt mở
const NHAM = (k, t = 200) => [['size', `${k}/miA`, 1, t], ['size', `${k}/miB`, 1, t]];
const NOI = 0.985, G = [[B - 1.75, NOI, -1.60], [B - 0.85, NOI, -1.60], [B + 0.05, NOI, -1.60]];   // ba chỗ ngoi lên
const day = 0.52;
// chạm vòng gợn thứ i: bạn ấy ngoi lên ở đó, rồi lặn sang chỗ kế
const gon = (i) => ({ at: `gon${i}`, size: 84, do: [['sfx', 'bubble', 0.6], ...(i ? NHAM('mb', 150) : []),
  ['path', 'mb', i ? [G[i - 1], [G[i - 1][0] + 0.25, 0.70, -1.60], [G[i][0] - 0.40, day + 0.04, -1.60], [G[i][0] - 0.22, 0.80, -1.60], [G[i][0] - 0.10, NOI - 0.01, -1.60], G[i]] : [[B - 2.10, 0.62, -1.60], [G[0][0] - 0.22, 0.82, -1.60], [G[0][0] - 0.10, NOI - 0.01, -1.60], G[0]], i ? 2100 : 1100, { pitch: 0.7 }],
  ['delay', i ? 1900 : 950, ['emit', 'splash', { at: G[i], d: [0.3, 0.16, 0.1] }, { n: 7 }]], ['delay', i ? 1900 : 950, ['sfx', 'splash', 0.35]], ...MO('mb', 0).map((c) => ['delay', i ? 2000 : 1000, c]), ['delay', 300, ['size', `gon${i}`, 0.05, 500]], ['delay', 850, ['hide', `gon${i}`]],
  ...(i < 2 ? [['delay', i ? 1500 : 700, ['size', `gon${i + 1}`, 1, 700, 0.05]], ['delay', i ? 1500 : 700, ['sfx', 'pop', 0.4]]] : [])] });
const DEN = (a, b, t = 500) => [['size', 'big/dA', a, t], ['size', 'big/dB', b, t]];    // hàng chấm sáng: bên gần bé (dA) · bên xa (dB)
const LAT = [['turn', 'vien1', [0, 0, 62], 500], ['size', 'tom1', 1, 500, 0.05], ['sfx', 'pop', 0.6], ['flap', 'tom1/duoi', 'z', 30, 2.4]];
export const CHAPTER_SCRIPT = {
  n: 20, id: 'dongvatla-ch20', v: 1, icon: '🥚', title: 'Thú mỏ vịt, loài thú lạ đẻ trứng',
  lesson: 'Thú mỏ vịt đẻ trứng nhưng có lông và nuôi con bằng sữa. Lặn thì nhắm mắt, tìm mồi bằng chiếc mỏ bắt điện rất yếu. Khác lạ là điều quý!',
  cast: [['duongxi', 'Bà Dương Xỉ', 1.12]],
  props: {
    ma: { zone: 'a', model: 'mv', scale: 2.2, at: [A + 0.75, -0.5, -2.1], hidden: true },
    themo: { zone: 'a', scale: 1.3, at: [A - 1.68, 0.69, -1.70], rot: [-6, 0, 0] }, thelong: { zone: 'a', scale: 1.3, at: [A - 1.35, 0.69, -1.70], rot: [-6, 0, 0] }, thetrung: { zone: 'a', scale: 1.3, at: [A - 1.02, 0.69, -1.70], rot: [-6, 0, 0] },
    thesua: { zone: 'a', scale: 1.3, at: [A - 1.35, 0.69, -1.70], rot: [-6, 0, 0], hidden: true },
    mb: { zone: 'b', model: 'mv', scale: S, at: [B - 2.10, 0.62, -1.60] },
    gon0: { zone: 'b', model: 'gon', at: [G[0][0], 1.12, -1.60] }, gon1: { zone: 'b', model: 'gon', at: [G[1][0], 1.12, -1.60], hidden: true }, gon2: { zone: 'b', model: 'gon', at: [G[2][0], 1.12, -1.60], hidden: true },
    tomb: { zone: 'b', model: 'tom', scale: 1.0, at: [B + 0.45, 0.37, -1.46], rot: [0, 160, 0] },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    big: { zone: 'c', model: 'mvto', scale: K, at: BE, rot: [16, -22, -4], hidden: true },
    vien1: { zone: 'c', model: 'vien', scale: 1.9, at: [C + 0.44, 0.24, -1.22], rot: [0, 10, 0] }, tom1: { zone: 'c', model: 'tom', scale: 1.7, at: [C + 0.50, 0.27, -1.16], rot: [0, 215, 0], hidden: true },
    me: { zone: 'c', model: 'mv', scale: 4.6, at: [C + 2.40, 0.60, -1.86], rot: [16, 0, 0] },
    trung: { zone: 'c', scale: 1.0, at: [C + 2.42, 0.61, -1.50] },
    con1: { zone: 'c', model: 'con', scale: 1.3, at: [C + 2.27, 0.62, -1.42], rot: [0, 150, 0], hidden: true }, con2: { zone: 'c', model: 'con', scale: 1.2, at: [C + 2.60, 0.62, -1.44], rot: [0, 40, 0], hidden: true },
    sua: { zone: 'c', scale: 1.2, at: [C + 2.42, 0.77, -1.60], hidden: true },
  },
  flocks: [{ model: 'chim', at: [A + 1, 5.0, -15], r: [9, 0.6, 2], n: 5, v: 0.6, s: 1.4, kind: 'fly' }, { model: 'chim', at: [C, 5.4, -16], r: [9, 0.5, 2], n: 5, v: 0.6, s: 1.4, kind: 'fly', ph: 2 }, { model: 'ca2', at: [B - 1.6, 0.72, -2.15], r: [0.8, 0.1, 0.06], n: 5, v: 0.25, s: 0.45 }],
  moods: { morning: { glow: 1 }, dawn: { glow: 1 } },
  dress: [],
  butterflies: [['Xanh', -14.9, 1.0, -0.6, 0.5, 0.8], ['Vang', 3.9, 0.9, -0.4, 0.5, 0.8]],
  scenes: [
    { id: 's1', title: 'Mỏ dẹt trong sương sớm', zone: 'a', light: 'dawn',
      camera: { target: [A + 0.1, 1.14, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.1, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { duongxi: { x: A - 0.15, z: -0.55, yaw: 5 }, com: { x: A + 0.95, z: 0.05, yaw: -12 }, doozie: { x: A + 1.75, z: 0.15, yaw: -18 }, vet: { x: A - 1.25, z: 0.25, yaw: 14 }, cunkl: { x: A - 2.15, z: 0.35, yaw: 22 } },
      setup: [...boi('ma', 30, 0.9), ...MO('ma')],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Trời vừa rạng, sương còn vương trên con suối rừng miền đông nước Úc. Xe Tin Nóng đỗ cạnh Nhà Dương Xỉ của bà Dương Xỉ, nhà tự nhiên học.',
          do: [['pose', 'duongxi', 'wave', [A + 0.2, 3]], ['delay', 1400, ['pose', 'com', 'wave', [A + 0.4, 2]]], ['delay', 2200, ['bay', 1300]]] },
        { voice: 'duongxi', speaker: 'Bà Dương Xỉ', text: 'Chào các cháu! Đi khẽ thôi nhé. Giờ này có một bạn nhút nhát hay ra vũng suối tìm bữa sáng đấy.',
          focus: { target: [A + 0.1, 0.72, -0.5], yaw: 0, pitch: 6, dist: 3.4, fov: 41, up: 0.04 },
          do: [['walk', 'duongxi', [A + 0.05, -0.25], [A + 0.2, 3], 1.2], ['delay', 900, ['pose', 'duongxi', 'pointAt', [A + 0.9, 0.6], true]], ['walk', 'vet', [A - 0.85, 0.3], [A - 0.4, 3], 1.4]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Suỵt! Nước gợn vòng tròn kìa! Mỏ dẹt, lưng đầy lông, đuôi bẹt như cái bơi chèo... Ơ, lặn mất rồi!',
          focus: VUNG,
          do: [['walk', 'doozie', [A + 2.25, 0.15], [A + 1.5, 0.5], 1.6], ['walk', 'com', [A + 0.0, 0.35], [A + 0.8, 0.5], 1.6], ['walk', 'duongxi', [A - 0.75, -0.2], [A + 0.4, 1], 1.4], ['path', 'ma', [[A + 0.55, -0.42, -2.3], [A + 0.72, -0.225, -2.15], [A + 1.0, -0.215, -1.95], [A + 1.35, -0.215, -1.85]], 3000, { pitch: 0.4 }], ['delay', 900, ['emit', 'splash', [A + 0.9, 0, -1.95], { n: 7 }]], ['delay', 800, ['sfx', 'splash', 0.4]], ['delay', 5200, ['path', 'ma', [[A + 1.35, -0.215, -1.85], [A + 1.5, -0.32, -1.85], [A + 1.6, -0.6, -1.9]], 900, { pitch: 1 }]], ['delay', 5500, ['emit', 'splash', [A + 1.5, 0, -1.8], { n: 9 }]], ['delay', 6100, ['hide', 'ma']], ['delay', 5600, ['pose', 'doozie', 'gasp', [A + 1.7, 3]]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Vịt giả làm hải ly! Nó đội tóc giả, buộc thêm cái đuôi bẹt nữa. Tớ viết ngay kẻo nguội!',
          focus: BANG,
          do: [['walk', 'vet', [A - 2.72, 0.05], [A - 3.0, 3], 2.6], ['walk', 'cunkl', [A - 0.7, 0.5], [A - 2.0, 2], 1.8], ['walk', 'duongxi', [A - 1.75, -0.75], [A - 2.4, 2], 1.3], ['delay', 1700, ['pose', 'vet', 'pointAt', [A - 3.5, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A - 2.8, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, từ từ nào! Cậu mới thấy cái lưng với cái mỏ thôi. Ở đây có bà biết rõ, sao mình không hỏi bà?',
          focus: { target: [A - 2.05, 0.68, -0.2], yaw: 0, pitch: 5, dist: 3.4, fov: 41, up: 0.05 },
          do: [['walk', 'com', [A + 0.95, 0.35], [A - 0.6, 2], 1.6], ['walk', 'cunkl', [A - 1.85, 0.5], [A - 1.7, 4], 1.8], ['walk', 'vet', [A - 2.6, 0.42], [A - 2.2, 4], 1.4], ['walk', 'duongxi', [A - 1.05, -0.05], [A - 1.4, 3], 1.4], ['delay', 1000, ['pose', 'cunkl', 'pointAt', [A - 1.2, 1.6], true]], ['delay', 2600, ['xu', 1700]]] },
        { voice: 'duongxi', speaker: 'Bà Dương Xỉ', text: 'Bà có ba tấm thẻ về bạn ấy: mỏ dẹt, lông dày và trứng. Bé kéo từng thẻ vào bên hợp nhất nhé, chim hay thú?',
          focus: BAN, do: [['walk', 'duongxi', [A + 0.0, -0.75], [A - 0.4, 2], 1.5], ['walk', 'cunkl', [A - 2.95, 0.5], [A - 1.6, 0], 1.6], ['walk', 'vet', [A - 3.55, 0.55], [A - 1.6, 0], 1.6], ['walk', 'com', [A + 0.55, 0.35], [A - 0.6, 0], 1.4]],
          interactive: { type: 'drag', hint: '🗂️ Kéo thẻ vào bên hợp nhất', focus: BAN, items: [{ prop: 'themo', to: [A - 1.875, 0.81, -1.93], rot: [-6, 0, 0], size: 92, do: [['sfx', 'click', 0.6]] }, { prop: 'thelong', to: [A - 1.12, 0.81, -1.93], rot: [-6, 0, 0], size: 92, do: [['sfx', 'click', 0.6]] }, { prop: 'thetrung', to: [A - 1.595, 0.81, -1.93], rot: [-6, 0, 0], size: 92, do: [['sfx', 'click', 0.6]] }], doneText: '🤔 Hai thẻ chim, một thẻ thú?', onDone: [['fx', { at: 'thelong', d: [0, 0.2, 0.1] }]] } },
      ] },
    { id: 's2', title: 'Theo vòng gợn nước', zone: 'b', light: 'morning',
      camera: { target: [B + 0.1, 1.16, -0.5], yaw: 0, pitch: 7, dist: 6.2, fov: 41 }, close: { target: [B - 0.2, 0.92, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { duongxi: { x: B - 2.95, z: 0.05, yaw: 25 }, vet: { x: B - 2.2, z: 0.45, yaw: 18 }, cunkl: { x: B - 3.7, z: 0.4, yaw: 35 }, com: { x: B + 2.45, z: 0.15, yaw: -25 }, doozie: { x: B + 3.2, z: 0.25, yaw: -30 } },
      setup: [...boi('mb', 26, 0.8), ['flap', 'tomb/duoi', 'z', 24, 1.1]],
      beats: [
        { voice: 'com', speaker: 'Cốm', text: 'Vừa giống chim vừa giống thú, rối quá! Bà ơi, tấm kính ven suối này nhìn được cả trên lẫn dưới mặt nước luôn ạ?',
          do: [['pose', 'com', 'gasp', [B + 1.6, 3], true], ['delay', 1800, ['pose', 'com', 'pointAt', [B + 1.0, 1.2], true]], ['delay', 2600, ['pose', 'duongxi', 'wave', [B - 2.2, 3]]]] },
        { voice: 'duongxi', speaker: 'Bà Dương Xỉ', text: 'Ừ, mình đứng sau dây, ngồi im mà ngắm. Dấu hiệu đầu tiên là vòng gợn tròn. Bé chạm vào vòng gợn, xem ai ngoi lên nhé!',
          focus: SUOI, do: [['size', 'gon0', 1, 700, 0.2], ['walk', 'vet', [B - 3.0, 0.5], [B - 1.8, 0], 1.4], ['walk', 'duongxi', [B - 3.6, 0.0], [B - 2, 0], 1.2], ['walk', 'cunkl', [B - 4.3, 0.45], [B - 2, 0], 1.2]],
          interactive: { type: 'tap', hint: '💧 Chạm vào vòng gợn nước', focus: SUOI, seq: true, settleMs: 2900, targets: [gon(0), gon(1), gon(2)], doneText: '🦫 Bạn ấy đây rồi, cả mỏ lẫn lông!', onDone: [...MO('mb'), ['fx', { at: 'mb', d: [0.2, 0.3, 0.1] }]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Chân trước có màng rộng như hai mái chèo! Bé vuốt qua vuốt lại giúp bạn ấy quạt nước lặn xuống đáy nhé!',
          focus: SUOI, do: [['hide', 'gon0'], ['hide', 'gon1'], ['hide', 'gon2'], ['put', 'mb', G[2], [0, 0, 0], 0], ...boi('mb', 8, 0.4)],
          interactive: { type: 'swipe', hint: '🛶 Vuốt trái phải để quạt chân', at: [B - 0.75, 0.80, -1.5], size: 200, need: 900, focus: SUOI, during: [['sfx', 'splash', 0.25], ['emit', 'bubbles', { at: 'mb/dau', d: [0.05, 0.1, 0.1] }, { n: 3 }]], duringMs: 700,
            drive: [['path', 'mb', [[B - 2.05, NOI, -1.60], [B - 1.7, 0.86, -1.60], [B - 1.25, 0.62, -1.58], [B - 0.75, day, -1.56], [B - 0.25, 0.46, -1.54]], null, { pitch: 0.7 }]], steps: [{ at: 0.02, do: [...boi('mb', 40, 1.5)] }, { at: 0.25, hint: '😌 Mắt nhắm lại rồi kìa', do: [...NHAM('mb')] }, { at: 0.7, do: [...lac('mb', 22, 0.7)] }], doneText: '🫧 Xuống tới đáy sỏi!', onDone: [...NHAM('mb', 0), ...boi('mb', 14, 0.6), ...lac('mb', 24, 0.6), ['emit', 'motes', { at: 'mb/dau', d: [0.2, -0.05, 0.1] }, { n: 6 }]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Khoan, để tớ hỏi đã! Bạn ấy nhắm tịt mắt, bịt cả tai lẫn mũi, đầu cứ lắc qua lắc lại. Thế thì tìm mồi bằng gì nhỉ?',
          focus: { target: [B - 0.95, 0.68, -0.9], yaw: 0, pitch: 7, dist: 3.5, fov: 41, up: 0.04 },
          do: [...NHAM('mb', 0), ...boi('mb', 14, 0.6), ...lac('mb', 24, 0.6), ['path', 'mb', [[B - 0.26, 0.46, -1.54], [B - 0.25, 0.46, -1.54]], 100, { pitch: 0 }], ['walk', 'vet', [B - 1.75, 0.35], [B - 1.4, 4], 1.8], ['delay', 900, ['pose', 'vet', 'pointAt', [B - 1.0, 0.8], true]], ['delay', 3600, ['pose', 'vet', 'gasp', [B - 1.4, 3]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, câu hỏi hay! No bụng rồi, bạn ấy về hang trên bờ kìa. Đây là hang cắt ngang bà nặn, hang thật thì không ai đào đâu nhé.',
          focus: HANG, do: [['flap', 'mb/dau', 'y', 0, 1], ['flap', 'mb/nguc', 'y', 0, 1], ['walk', 'vet', [B - 2.4, 0.45], [B - 1.4, 0], 1.6], ['walk', 'cunkl', [B + 0.15, 0.45], [B + 1.0, 1], 2.4], ['walk', 'com', [B + 3.35, 0.2], [B + 2.2, 0], 1.5], ['walk', 'doozie', [B + 4.05, 0.3], [B + 2.2, 0], 1.5], ...MO('mb').map((c) => ['delay', 1500, c]), ...boi('mb', 24, 1.1),
            ['path', 'mb', [[B - 0.25, 0.50, -1.54], [B + 0.2, 0.80, -1.56], [B + 0.62, 1.02, -1.50], [B + 1.0, 1.10, -1.44], [B + 1.45, 1.15, -1.44], [B + 1.95, 1.16, -1.44], [B + 2.36, 1.16, -1.44]], 5200, { pitch: 0.5 }], ['delay', 1500, ['sfx', 'splash', 0.4]], ['delay', 1600, ['emit', 'drops', [B + 0.8, 1.2, -1.4], { n: 8 }]], ['delay', 5300, ['pose', 'cunkl', 'cheer', [B + 0.8, 3]]], ...['vaiA', 'vaiB', 'banA', 'banB', 'hongA', 'hongB'].map((j) => ['delay', 5300, ['flap', `mb/${j}`, 'y', 0, 1]])] },
      ] },
    { id: 's3', title: 'Chiếc mỏ nghe được điện', zone: 'c', light: 'dusk',
      camera: { target: [C + 0.15, 1.18, -0.6], yaw: 0, pitch: 7, dist: 6.4, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.95, z: 0.1, yaw: 18 }, cunkl: { x: C - 2.2, z: 0.45, yaw: 14 }, duongxi: { x: C + 0.75, z: -0.35, yaw: -14 }, com: { x: C + 3.1, z: 0.3, yaw: -30 }, doozie: { x: C + 3.85, z: 0.2, yaw: -35 } },
      setup: [...DEN(0.03, 0.03, 0), ...['A', 'B'].flatMap((q) => [['size', `big/mi${q}`, 0.6, 0], ['size', `big/tai${q}`, 0.05, 0], ['size', `big/mui${q}`, 0.05, 0]]), ...boi('big', 16, 0.35), ['bob', 'big', [0, 0.03, 0], 0.25], ...NHAM('me', 0), ['turn', 'me/nguc', [0, -34, 0], 0], ['turn', 'me/dau', [0, -44, -10], 0], ['turn', 'me/mong', [0, 34, 0], 0], ['turn', 'me/duoi1', [0, 26, 0], 0], ['turn', 'me/duoi2', [0, 16, 0], 0], ['turn', 'me/vaiA', [0, 0, -14], 0], ['emit', 'motes', [C - 0.9, 1.3, -1.6], { loop: true, rate: 4, area: [1.5, 0.8, 0.4] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Trời chạng vạng rồi, đúng giờ bạn ấy đi kiếm mồi! Ống Nhòm Soi Kỹ ơi, quác quác, cho chiếc mỏ to lên nào!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 2.4, 2]], ['delay', 900, ['loa', 2400, [C - 2.2, 3]]], ['delay', 2200, ['size', 'big', 1, 1500, 0.05]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3300, ['fx', { at: 'be', d: [0, 1.1, 0.4] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C + 2.6, 2]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 1.2, 2]]]] },
        { voice: 'duongxi', speaker: 'Bà Dương Xỉ', text: 'Mỏ này mềm và trơn, chứ không cứng như mỏ vịt đâu. Lúc lặn, bạn ấy đóng kín ba nơi. Bé rê ống nhòm tìm giúp bà nhé!',
          focus: DAU, do: [['size', 'big', 1, 0], ['walk', 'duongxi', [C + 1.75, -0.4], [C + 0.6, 2], 1.4], ['walk', 'cunkl', [C - 3.1, 0.75], [C - 2, 0], 1.4]],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm tìm ba nơi', focus: DAU, from: [C - 1.5, 0.75, -1.0], targets: [{ at: 'big/miA', label: 'Mắt', size: 44, do: [['size', 'big/miA', 1, 400], ['size', 'big/miB', 1, 400], ['sfx', 'click', 0.5]] }, { at: 'big/taiA', label: 'Tai', size: 40, do: [['size', 'big/taiA', 1, 400], ['size', 'big/taiB', 1, 400], ['sfx', 'click', 0.5]] }, { at: 'big/muiA', label: 'Lỗ mũi', size: 44, do: [['size', 'big/muiA', 1, 400], ['size', 'big/muiB', 1, 400], ['sfx', 'click', 0.5]] }], doneText: '🤿 Mắt, tai, mũi đóng hết rồi!' } },
        { voice: 'duongxi', speaker: 'Bà Dương Xỉ', text: 'Giờ thì chiếc mỏ làm việc! Trên mỏ có chừng bốn mươi nghìn chấm tí hon. Con tôm búng đuôi thì tỏa ra chút điện rất rất yếu, mấy chấm ấy bắt được.',
          focus: DAU, do: [['size', 'big', 1, 0], ['size', 'big/miA', 1, 0], ['size', 'big/miB', 1, 0], ['size', 'big/taiA', 1, 0], ['size', 'big/taiB', 1, 0], ['size', 'big/muiA', 1, 0], ['size', 'big/muiB', 1, 0], ['delay', 2600, ['size', 'big/dA', 1, 900, 0.03]], ['delay', 2600, ['size', 'big/dB', 1, 900, 0.03]], ['delay', 2600, ['sfx', 'hum', 0.4]], ['delay', 5200, ['emit', 'ring', { at: 'vien1', d: [0, 0.15, 0.05] }, { n: 3 }]], ['delay', 7000, ['emit', 'ring', { at: 'vien1', d: [0, 0.15, 0.05] }, { n: 3 }]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Bên nào sáng hơn thì tôm ở bên đó! Bé kéo để lái chiếc mỏ quét qua quét lại, tìm con tôm trốn dưới viên sỏi nhé!',
          focus: LAI, do: [...DEN(1, 0.78, 400), ['turn', 'big/dau', [0, 24, 0], 500], ['turn', 'big/nguc', [0, 8, 0], 500], ['emit', 'ring', { at: 'vien1', d: [0, 0.15, 0.05] }, { loop: true, rate: 1.2, area: [0.02, 0.02, 0.02] }]],
          interactive: { type: 'slider', hint: '⚡ Kéo để lái chiếc mỏ', from: '↖️', to: '↘️', focus: LAI, drive: [['turn', 'big/dau', [0, -11, -13], [0, 24, 0]], ['turn', 'big/nguc', [0, -5, -3], [0, 8, 0]], ['size', 'big/dA', 1.12, 1], ['size', 'big/dB', 1.12, 0.78]], steps: [{ at: 0.5, hint: '✨ Hai bên cùng sáng dần rồi!', do: [['sfx', 'hum', 0.4]] }], goal: 0.95, doneText: '🦐 Tôm đây rồi! Mỏ giỏi quá!', onDone: [['stop', 'ring'], ['show', 'tom1'], ...LAT, ['fx', { at: 'vien1', d: [0.1, 0.3, 0.1] }]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Điện của tôm yếu xíu, khác hẳn điện trong nhà. Bé nhớ đừng chạm ổ cắm, cũng đừng thả pin xuống nước nhé!',
          focus: { target: [C - 1.55, 0.78, -0.4], yaw: 0, pitch: 6, dist: 3.6, fov: 41, up: 0.05 },
          do: [['stop', 'ring'], ['show', 'tom1'], ['turn', 'vien1', [0, 0, 62], 0], ['turn', 'big/dau', [0, 0, 0], 800], ['turn', 'big/nguc', [0, 0, 0], 800], ...DEN(0.03, 0.03), ['walk', 'duongxi', [C + 1.75, -0.45], [C + 0.6, 2], 1.4], ['walk', 'cunkl', [C - 1.95, 0.45], [C - 1.6, 4], 1.8], ['walk', 'vet', [C - 2.75, 0.35], [C - 2.2, 4], 1.4], ['delay', 1000, ['pose', 'cunkl', 'wave', [C - 1.7, 4], true]], ['delay', 3600, ['pose', 'vet', 'cheer', [C - 2.3, 4]]]] },
        { voice: 'duongxi', speaker: 'Bà Dương Xỉ', text: 'Còn đây là mô hình ổ lá trong hang. Mẹ đẻ chừng hai quả trứng vỏ mềm, cuộn đuôi ủ khoảng mười ngày. Bé giữ nút để ủ ấm nhé!',
          focus: O, do: [['walk', 'doozie', [C + 4.1, 0.35], [C + 3, 0], 1.6], ['walk', 'com', [C + 0.55, 0.45], [C + 1.5, 0], 1.6], ['walk', 'duongxi', [C + 1.05, -0.45], [C + 1.6, 1], 1.4]],
          interactive: { type: 'hold', label: '👇 Giữ để ủ ấm', hint: '🥚 Giữ tới vạch xanh', window: [0.6, 0.92], ms: 3000, focus: O, drive: [['turn', 'me/duoi1', [0, 58, 0], [0, 26, 0]], ['turn', 'me/duoi2', [0, 44, 0], [0, 16, 0]], ['turn', 'me/dau', [0, -62, -14], [0, -44, -10]], ['glow', 'trung', 0.5, 0]], during: [['emit', 'hearts', { at: 'trung', d: [0, 0.25, 0] }, { n: 1 }]], early: '🙂 Trứng còn hơi lạnh, ủ thêm nhé!', late: '😮 Nóng quá rồi, thử lại nhé!', doneText: '🐣 Mười ngày trôi qua... nở rồi!', onDone: [['glow', 'trung', 0, 300], ['delay', 500, ['size', 'trung', 0.05, 400]], ['delay', 900, ['hide', 'trung']], ['turn', 'me/duoi1', [0, 40, 0], 700], ['turn', 'me/duoi2', [0, 26, 0], 700], ['delay', 600, ['show', 'con1']], ['delay', 600, ['size', 'con1', 1, 600, 0.05]], ['delay', 800, ['show', 'con2']], ['delay', 800, ['size', 'con2', 1, 600, 0.05]], ['delay', 700, ['sfx', 'pop']], ['delay', 1000, ['fx', { at: 'con1', d: [0.1, 0.2, 0.1] }]]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ôi, hai em bé hồng hồng! Em bú sữa mẹ, mà mẹ không có núm vú. Sữa cứ rịn ra trên lông bụng cho em liếm!',
          focus: { ...O, target: [C + 2.42, 0.80, -1.5], dist: 1.55 }, do: [['hide', 'trung'], ['show', 'con1'], ['show', 'con2'], ['turn', 'me/duoi1', [0, 40, 0], 500], ['turn', 'me/duoi2', [0, 26, 0], 500], ['delay', 1800, ['size', 'sua', 1, 800, 0.05]], ['bob', 'con1', [0, 0.008, 0], 1.2], ['bob', 'con2', [0, 0.008, 0], 1.2, 0.5], ['delay', 2600, ['emit', 'hearts', { at: 'con1', d: [0.1, 0.3, 0.1] }, { n: 4 }]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Có lông, cho con bú sữa... thế thì bạn ấy là thú, dù đẻ trứng! Đính chính, đính chính! Chẳng có con vịt nào đội tóc giả cả!',
          focus: { target: [C - 1.55, 0.80, -0.6], yaw: 0, pitch: 7, dist: 3.8, fov: 41, up: 0.05 },
          do: [['walk', 'duongxi', [C + 1.75, -0.4], [C + 0.6, 2], 1.4], ['walk', 'vet', [C - 1.7, 0.4], [C - 1.4, 4], 1.7], ['walk', 'cunkl', [C - 2.45, 0.35], [C - 1.8, 3], 1.4], ['walk', 'com', [C - 0.3, 0.42], [C - 0.8, 3], 1.6], ['delay', 800, ['xu', 1200]], ['delay', 2600, ['loa', 2600, [C - 1.3, 4]]], ['delay', 2900, ['pose', 'cunkl', 'clap', [C - 1.9, 3]]], ['delay', 3100, ['pose', 'com', 'clap', [C - 0.6, 3]]]] },
      ] },
    { id: 's4', title: 'Tấm thẻ quyết định', zone: 'a', light: 'day',
      camera: { target: [A - 0.55, 1.12, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A - 0.8, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A - 2.75, z: 0.25, yaw: 0 }, com: { x: A - 1.85, z: 0.35, yaw: -8 }, cunkl: { x: A - 0.95, z: 0.45, yaw: -14 }, doozie: { x: A + 0.95, z: 0.2, yaw: -20 }, duongxi: { x: A + 0.05, z: -0.35, yaw: -10 } },
      setup: [['put', 'themo', [A - 1.875, 0.81, -1.93], [-6, 0, 0], 0], ['put', 'thelong', [A - 1.12, 0.81, -1.93], [-6, 0, 0], 0], ['put', 'thetrung', [A - 1.595, 0.81, -1.93], [-6, 0, 0], 0], ['show', 'thesua']],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Hơn hai trăm năm trước, các nhà bác học còn ngờ ai khâu mỏ vào tấm da của bạn ấy. Tớ đỡ ngượng rồi! Bé lau tin nhầm giúp tớ nha!',
          do: [['pose', 'vet', 'pointAt', [A - 3.5, 0.9], true], ['delay', 1800, ['pose', 'cunkl', 'cheer', [A - 1.2, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin đã kiểm chứng đây!', onDone: [['pose', 'vet', 'cheer', [A - 2.6, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít vẫn còn một khúc sai. Bé chạm vào khúc ấy, rồi thay bằng điều tụi mình vừa khám phá nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A - 2.2, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Bạn mỏ dẹt', 'ở dưới suối', 'là vịt cải trang'], wrongPart: 2, options: ['là hải ly thật', 'là thú đẻ trứng'], answer: 1, wrong: '🤔 Nhớ hai em bé bú sữa trong hang nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'duongxi', speaker: 'Bà Dương Xỉ', text: 'Còn tấm thẻ quyết định đây: giọt sữa! Loài nào có lông, nuôi con bằng sữa thì là thú. Bé kéo thẻ về đúng bên nào!',
          focus: BAN, do: [['show', 'thesua'], ['walk', 'com', [A - 3.0, 0.75], [A - 1.6, 0], 1.6], ['walk', 'cunkl', [A - 3.55, 0.5], [A - 1.6, 0], 1.8], ['walk', 'vet', [A - 4.1, 0.6], [A - 1.6, 0], 1.6], ['walk', 'duongxi', [A + 0.05, -0.75], [A - 0.5, 1.5], 1.3]],
          interactive: { type: 'drag', hint: '🥛 Kéo thẻ sữa về đúng bên', focus: BAN, items: [{ prop: 'thesua', to: [A - 0.84, 0.81, -1.93], rot: [-6, 0, 0], size: 96, do: [['sfx', 'ding', 0.6]] }], doneText: '💛 Có lông, có sữa: là thú!', onDone: [['fx', { at: 'thesua', d: [0, 0.2, 0.1] }]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Ngoài suối, mình không bắt, không bế bạn ấy, chân sau con đực có cựa độc đấy. Thấy dây câu rơi bên bờ thì làm sao hả bé?', focus: null,
          do: [['walk', 'cunkl', [A - 0.85, 0.5], [A - 0.7, 4], 2.0], ['walk', 'com', [A - 1.75, 0.4], [A - 1.3, 3], 1.6], ['walk', 'vet', [A - 2.6, 0.4], [A - 2.0, 3], 1.6], ['delay', 1200, ['pose', 'cunkl', 'wave', [A - 0.7, 4], true]]],
          interactive: { type: 'pick', hint: '🎣 Thấy dây câu rơi thì sao?', options: ['Nhờ người lớn nhặt', 'Bỏ mặc cho nước cuốn'], answer: 0, wrong: '🤔 Dây câu quấn vào bạn ấy thì nguy lắm!', doneText: '💚 Suối sạch, bạn ấy an toàn!', onDone: [['pose', 'cunkl', 'cheer', [A - 0.7, 4]], ['pose', 'duongxi', 'cheer', [A - 0.2, 3]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Bà Dương Xỉ ép Thẻ Siêu Lạ số hai mươi giữa hai lá dương xỉ. Bé giải hai câu đố để mở ra nào!', focus: null,
          do: [['walk', 'vet', [A + 0.0, 0.68], [A + 0.0, 4], 2.4], ['walk', 'duongxi', [A + 0.45, -0.5], [A + 0.2, 3], 1.2], ['pose', 'doozie', 'cheer', [A + 0.6, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Dưới nước, thú mỏ vịt tìm mồi bằng gì?', options: ['Đôi mắt mở to', 'Chiếc mỏ bắt tín hiệu điện', 'Cái đuôi phát sáng'], answer: 1, praise: 'Đúng rồi! Mắt nhắm mà mỏ vẫn biết tôm ở đâu.', hint: 'Nhớ mấy hàng chấm sáng trên mỏ nhé!' },
            { q: 'Vì sao thú mỏ vịt thuộc nhóm thú?', options: ['Vì có lông, nuôi con bằng sữa', 'Vì có mỏ', 'Vì biết bơi'], answer: 0, praise: 'Chính xác! Đẻ trứng mà vẫn là thú.', hint: 'Nhớ tấm thẻ quyết định nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ số hai mươi đây rồi! Khác lạ thì có sao, càng quý chứ! Ủa, ngoài biển có tin... một ông bố đang mang bầu? Lên xe thôi!',
          focus: { target: [A - 0.55, 0.92, -0.4], yaw: 0, pitch: 6, dist: 5.2, fov: 41 },
          do: [['walk', 'vet', [A + 0.0, 0.68], [A + 0.1, 4], 2.4], ['walk', 'duongxi', [A + 0.45, -0.5], [A + 0.2, 3], 1.2], ['delay', 1500, ['loa', 3000, [A + 0.1, 4]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [1.4, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]], ['delay', 3800, ['pose', 'com', 'gasp', [A - 1.3, 3]]]] },
      ] },
  ],
};
