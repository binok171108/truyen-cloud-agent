// Chương 22 · Rái cá biển nắm tay nhau khi ngủ (thật ra hiếm khi nắm tay; thường quấn mình trong tảo bẹ để khỏi trôi. Không có lớp mỡ dày: bộ lông dày nhất loài thú giữ không khí nên ấm). Nguồn: facts/ch22.md
// Ba khu trên một lối đi: a cầu gỗ và nhà thuyền ở vịnh nước lạnh (x -12,5) · b thuyền thả neo cạnh thảm tảo nổi (x 0) · c rừng tảo bẹ dưới nước (x 12,5)
const A = -12.5, B = 0, C = 12.5, rad = Math.PI / 180, WY = -0.20;
// ── rái cá: mẫu nằm ngửa, đầu +x, mặt nước ngang y = .052. ngua(x, z, s, yaw) đặt đúng mặt nước; yaw 90 = chân về phía máy quay
const ngua = (x, z, s, yaw) => ({ at: [x, +(WY - 0.050 * s).toFixed(3), z], rot: [0, yaw, 0], scale: s });
const TAY = 98, nam = (l, r, ms = 0, k = TAY) => [['turn', `${l}/tayA`, [k, 0, 0], ms], ['turn', `${r}/tayB`, [-k, 0, 0], ms]];   // bạn trái đưa tay phải, bạn phải đưa tay trái: hai bàn tay gặp nhau
const boTao = (k) => [1, 2, 3].map((i) => ['size', `${k}/tao${i}`, 0.004, 0]);
const ngu = (k, ph = 0) => [['flap', `${k}/dau`, 'z', 3, 0.16, ph], ['flap', `${k}/chanA`, 'x', 6, 0.21, ph], ['flap', `${k}/chanB`, 'x', -6, 0.19, ph + 0.3], ['flap', `${k}/duoi`, 'y', 9, 0.17, ph], ['bob', k, [0, 0.028, 0], 0.17, ph]];
// ── bạn khổng lồ: ngả người như ngồi ghế dài, bụng và mặt quay về phía bé
const E = (yaw, tilt) => { const c = Math.cos(yaw * rad), s = Math.sin(yaw * rad), a = Math.cos(tilt * rad), b = Math.sin(tilt * rad); const M = [[c * a, -c * b, s], [b, a, 0], [-s * a, s * b, c]]; const y = Math.asin(-M[2][0]); return { M, rot: [Math.atan2(M[2][1], M[2][2]), y, Math.atan2(M[1][0], M[0][0])].map((v) => +(v / rad).toFixed(3)) }; };
const TS = 5.6, { M: TM, rot: TROT } = E(68, 21), nhan = (p) => TM.map((r) => TS * (r[0] * p[0] + r[1] * p[1] + r[2] * p[2])), TG = [C - 0.06, 0.92, -1.62], TAT = nhan([0, 0.054, 0]).map((v, i) => +(TG[i] - v).toFixed(3));
const W3 = (p, d = [0, 0, 0]) => nhan(p).map((v, i) => +(v + TAT[i] + d[i]).toFixed(3));
const LS = 5, LAT = [C, 0.235, -1.55], LROT = [4, -6, 0], SAU = [1, 2, 3, 4, 5, 6];   // mảnh lông khổng lồ
const longBet = () => [['size', 'longda/nen', [1, 0.28, 0.8], 0]].concat(SAU.flatMap((i) => [['size', `longda/s${i}`, 0.004, 0], ['size', `longban/k${i}`, 1, 0], ['size', `khi/b${i}`, 0.004, 0], ['move', `khi/g${i}`, [0, 0, 0], 0]]));
const longToi = () => [['size', 'longda/nen', 1, 0]].concat(SAU.flatMap((i) => [['size', `longda/s${i}`, 1, 0], ['size', `longban/k${i}`, 0.004, 0], ['size', `khi/b${i}`, 1, 0], ['move', `khi/g${i}`, [0, 0.172, 0], 0]]));
const chai = (i) => [['size', `longban/k${i}`, 0.004, 320], ['size', `longda/s${i}`, 1, 420, [0.7, 0.25, 0.7]], ['size', `khi/b${i}`, 1, 600, 0.05], ['move', `khi/g${i}`, [0, 0.172, 0], 620, [0, 0, 0]], ['sfx', 'bubble', 0.5]];
const DOT = [1, 2, 3, 4, 5, 6], cayLon = (k, ms = 0) => DOT.map((i) => ['size', `caytao/d${i}`, k, ms]);
// ── khung hình
const BANG = { target: [A + 3.45, 0.80, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const XA = { target: [A - 2.15, 0.0, -5.65], yaw: 0, pitch: 19, dist: 2.3, fov: 40, up: 0.05 };
const DX = B - 0.55, DZ = -4.65, DOI = { target: [DX, 0.02, DZ + 0.02], yaw: 0, pitch: 20, dist: 1.85, fov: 40, up: 0.03 };
const BE_ = { target: [B - 1.05, 0.0, -5.05], yaw: 0, pitch: 19, dist: 3.0, fov: 40, up: 0.03 };
const LX = B + 1.75, LZ = -5.0, LAN = { target: [LX - 0.02, 0.0, LZ + 0.1], yaw: 0, pitch: 21, dist: 2.0, fov: 40, up: 0.03 };
const TO = { target: [C + 0.02, 1.16, -1.6], yaw: 0, pitch: 11, dist: 3.35, fov: 41, up: 0.03 };
const LONG = { target: [C + 0.0, 0.90, -1.5], yaw: 0, pitch: 8, dist: 2.95, fov: 41, up: 0.03 };
const CAY = { target: [C + 0.0, 1.12, -1.6], yaw: 0, pitch: 6, dist: 4.0, fov: 41, up: 0.02 };
export const CHAPTER_SCRIPT = {
  n: 22, id: 'dongvatla-ch22', v: 1, icon: '🦦', title: 'Rái cá biển nắm tay nhau khi ngủ',
  lesson: 'Rái cá biển hay quấn mình trong tảo bẹ để ngủ khỏi trôi, đôi khi mới nắm tay. Lông dày giữ không khí nên thật ấm!',
  cast: [['taobe', 'Chú Tảo Bẹ', 1.15]],
  props: {
    xa1: { zone: 'a', model: 'raica', ...ngua(A - 2.40, -5.70, 3, 78), first: true },
    xa2: { zone: 'a', model: 'raica', ...ngua(A - 1.90, -5.70, 3, 102) },
    thiep: { zone: 'a', at: [A + 0.2, 0.7, 0.3], scale: 1.9, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.03, 0.36] } },
    d1: { zone: 'b', model: 'raica', ...ngua(DX - 0.262, DZ, 3, 78) },
    d2: { zone: 'b', model: 'raica', ...ngua(DX + 0.262, DZ, 3, 102) },
    qa: { zone: 'b', model: 'raica', ...ngua(B - 2.65, -5.0, 3, 55) },
    qb: { zone: 'b', model: 'raica', ...ngua(B + 0.55, -6.45, 3, 118) },
    con: { zone: 'b', model: 'raicon', ...ngua(B - 1.72, -5.65, 2.0, 70) },
    lan: { zone: 'b', model: 'raica', ...ngua(LX, LZ, 3, 38) },
    go: { zone: 'b', at: [LX - 0.75, WY - 0.07, LZ + 0.66], rot: [0, 14, 0], scale: 2.1 },
    dong: { zone: 'b', at: [LX - 0.55, WY + 0.02, LZ + 1.05], scale: 2.2, hidden: true },
    song: { zone: 'b', at: [DX, WY - 0.12, DZ - 1.5], scale: 4, hidden: true },
    nhom: { zone: 'c', at: [C - 3.35, 0, -0.55], rot: [0, 150, 0] },
    to: { zone: 'c', model: 'raica', scale: TS, at: TAT, rot: TROT, hidden: true },
    dasoi: { zone: 'c', scale: 2.3, at: W3([-0.012, 0.112, 0.0], [-0.09, 0, 0]), rot: [48, 0, 0], hidden: true },
    longda: { zone: 'c', scale: LS, at: LAT, rot: LROT, hidden: true },
    longban: { zone: 'c', scale: LS, at: LAT, rot: LROT, hidden: true },
    khi: { zone: 'c', scale: LS, at: LAT, rot: LROT, hidden: true },
    taychai: { zone: 'c', scale: 4, at: [C - 0.95, 1.36, -1.36], rot: [0, 0, 0], hidden: true },
    caytao: { zone: 'c', scale: 4, at: [C, 0.18, -1.6], hidden: true },
  },
  flocks: [{ model: 'chim', at: [A + 1, 4.6, -13], r: [9, 0.6, 2], n: 6, v: 0.7, s: 1.5, kind: 'fly' }, { model: 'chim', at: [B + 1, 4.4, -13], r: [8, 0.6, 2], n: 5, v: 0.6, s: 1.4, kind: 'fly', ph: 2 }, { model: 'cacam', at: [C - 3.3, 1.7, -2.9], r: [1.2, 0.3, 0.4], n: 6, v: 0.35, s: 1.9 }, { model: 'cacam', at: [C + 3.6, 2.0, -3.0], r: [1.3, 0.35, 0.4], n: 6, v: 0.32, s: 1.8, ph: 2 }],
  // trang trí quanh sân (shared/dress.js)
  dress: [],
  butterflies: [],
  scenes: [
    { id: 's1', title: 'Hai chiếc thuyền lông ngoài vịnh', zone: 'a', light: 'morning',
      camera: { target: [A + 0.35, 1.18, -0.5], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [A + 0.3, 1.12, -0.4], yaw: 0, pitch: 6, dist: 5.1, fov: 41 },
      startActors: { taobe: { x: A + 0.05, z: -0.7, yaw: -8 }, vet: { x: A - 1.0, z: 0.25, yaw: 15 }, com: { x: A + 0.85, z: 0.15, yaw: -15 }, doozie: { x: A - 0.3, z: 0.4, yaw: 10 }, cunkl: { x: A + 1.65, z: 0.35, yaw: -25 } },
      setup: [...boTao('xa1'), ...boTao('xa2'), ...nam('xa1', 'xa2'), ...ngu('xa1'), ...ngu('xa2', 0.12)],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Xe Tin Nóng lăn bánh ra chiếc cầu gỗ bên một vịnh nước lạnh ở Ca-li-phoóc-ni-a, bờ Tây nước Mỹ. Chú Tảo Bẹ trông vịnh vẫy cả đội.',
          do: [['pose', 'taobe', 'wave', [A + 0.2, 3]], ['delay', 1300, ['pose', 'com', 'wave', [A + 0.6, 3]]], ['delay', 1900, ['pose', 'doozie', 'wave', [A + 0.0, 3]]], ['delay', 2300, ['bay', 1300]]] },
        { voice: 'taobe', speaker: 'Chú Tảo Bẹ', text: 'Chào các cháu! Mấy mảng vàng nâu bồng bềnh ngoài kia là ngọn rừng tảo bẹ đấy. Nhìn khẽ thôi, có ai đang ngủ nướng trên đó!',
          focus: { target: [A + 0.12, 0.78, -0.4], yaw: 0, pitch: 5, dist: 3.35, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [A + 1.45, 0.3], [A + 1.0, 3], 1.4], ['pose', 'taobe', 'wave', [A + 0.3, 3], true], ['delay', 2300, ['pose', 'taobe', 'pointAt', [A - 0.9, 1.2], true]], ['delay', 3200, ['pose', 'cunkl', 'gasp', [A + 1.2, 3]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ôi, hai bạn mặt tròn xoe nằm ngửa, bồng bềnh như hai chiếc thuyền lông! Mà nhìn kìa, tay bạn này nắm tay bạn kia!',
          focus: XA, do: [['pose', 'doozie', 'gasp', [A - 0.5, 3]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Lần này tớ cầm đúng đầu ống nhòm hẳn hoi! Hai bên nắm chặt, chẳng ai chịu buông. Tin nóng đây: rái cá biển thi kéo co!',
          focus: BANG, via: [-1.0, 0.4],
          do: [['walk', 'vet', [A + 2.95, 0.05], [A + 3.2, 3], 2.6], ['walk', 'cunkl', [A + 1.35, 0.3], [A + 2.4, 3], 2.0], ['walk', 'taobe', [A + 1.35, -0.75], [A + 2.2, 2], 1.5], ['delay', 1700, ['pose', 'vet', 'pointAt', [A + 3.7, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 3.0, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Kéo co gì mà mắt nhắm tít, bụng phập phồng thế kia? Hay mình lên thuyền, nhờ chú Tảo Bẹ chỉ cho rõ?',
          do: [['walk', 'cunkl', [A + 2.05, 0.45], [A + 2.2, 4], 1.6], ['walk', 'vet', [A + 2.85, 0.42], [A + 2.6, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'pointAt', [A + 2.6, 2.2], true]], ['walk', 'com', [A + 0.6, 0.35], [A + 1.2, 3], 1.4], ['delay', 2600, ['xu', 1600]], ['delay', 3000, ['pose', 'taobe', 'wave', [A + 1.6, 3]]]] },
      ] },
    { id: 's2', title: 'Chiếc bè đang ngủ', zone: 'b', light: 'cloudy',
      camera: { target: [B - 0.1, 1.02, -0.8], yaw: 0, pitch: 9, dist: 6.0, fov: 41 }, close: { target: [B - 0.2, 0.90, -0.5], yaw: 0, pitch: 7, dist: 4.4, fov: 41 },
      startActors: { taobe: { x: B - 2.0, z: -0.1, yaw: 22 }, cunkl: { x: B - 2.75, z: 0.45, yaw: 28 }, vet: { x: B - 1.25, z: 0.4, yaw: 15 }, com: { x: B + 0.45, z: 0.35, yaw: -18 }, doozie: { x: B + 1.15, z: 0.15, yaw: -25 } },
      setup: [['drop', 'doozie'], ['hide', 'thiep'], ...boTao('d1'), ...boTao('d2'), ...boTao('lan'), ...nam('d1', 'd2'), ...ngu('d1'), ...ngu('d2', 0.12), ...ngu('qa', 0.4), ...ngu('qb', 0.7), ...ngu('con', 0.55), ...ngu('lan', 0.25), ['bob', 'go', [0, 0.02, 0], 0.22]],
      beats: [
        { voice: 'taobe', speaker: 'Chú Tảo Bẹ', text: 'Thuyền chú thả neo ở đây thôi, xa bằng năm chiếc xuồng nối đuôi nhau. Bạn ấy mà để ý tới mình là phải lùi ngay. Dùng ống nhòm nhé!',
          do: [['pose', 'taobe', 'wave', [B - 1.7, 3], true], ['delay', 2300, ['pose', 'taobe', 'pointAt', [B - 1.2, 1.2], true]], ['delay', 3200, ['pose', 'com', 'inspectGlasses', [B + 0.6, 2.5]]], ['delay', 3600, ['pose', 'vet', 'inspectGlasses', [B - 1.0, 2.5]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Cả nhóm nằm nghỉ chung như thế gọi là một bè. Bé rê ống nhòm tìm nhé: ai quấn tảo, ai nắm tay, ai là em bé?',
          focus: BE_, do: [['pose', 'cunkl', 'pointAt', [B - 2.2, 2]]],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm tìm ba bạn', focus: BE_, from: [B + 0.9, 0.2, -5.0], targets: [{ at: { at: 'qa/tao2', d: [0, 0.08, 0] }, label: 'Quấn tảo' }, { at: [DX, WY + 0.08, DZ - 0.15], label: 'Nắm tay' }, { at: 'con/dau', label: 'Em bé', size: 44 }], doneText: '🎉 Mấy bạn quấn tảo, chỉ một đôi nắm tay!', onDone: [['size', 'con/miA', 0.004, 200], ['size', 'con/miB', 0.004, 200], ['delay', 2200, ['size', 'con/miA', 1, 250]], ['delay', 2200, ['size', 'con/miB', 1, 250]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Có đôi nắm tay thật nè, thương quá! Ơ, sóng tới kìa. Bé giữ nút cho hai bạn nắm chắc, sóng qua thì thả nhé!',
          focus: DOI, do: [['show', 'song'], ['move', 'song/song', [0, 0, 0], 0], ...nam('d1', 'd2', 900, 70)],
          interactive: { type: 'hold', label: '👇 Giữ để nắm tay', hint: '🌊 Nắm chắc cho sóng qua', window: [0.6, 0.92], ms: 3000, focus: DOI, drive: [['move', 'song/song', [0, 0, 0.72], [0, 0, 0]], ['turn', 'd1/tayA', [TAY, 0, 0], [70, 0, 0]], ['turn', 'd2/tayB', [-TAY, 0, 0], [-70, 0, 0]]],
            steps: [{ at: 0.18, do: [['move', 'd1/than', [0, 0.045, 0], 700], ['move', 'd2/than', [0, 0.045, 0], 700], ['sfx', 'splash', 0.4]] }, { at: 0.62, do: [['move', 'd1/than', [0, 0, 0], 800], ['move', 'd2/than', [0, 0, 0], 800]] }], early: '🙂 Sóng chưa qua, giữ thêm chút nhé!', late: '😴 Sóng qua lâu rồi, thử lại nhé!', doneText: '🤝 Hai bạn vẫn ở bên nhau!',
            onDone: [...nam('d1', 'd2', 200), ['move', 'd1/than', [0, 0, 0], 500], ['move', 'd2/than', [0, 0, 0], 500], ['emit', 'hearts', [DX, -0.02, DZ - 0.3], { n: 4 }], ['size', 'song/song', [1, 0.05, 1], 500], ['delay', 520, ['hide', 'song']]] } },
        { voice: 'taobe', speaker: 'Chú Tảo Bẹ', text: 'Nhưng nắm tay thế này hiếm lắm! Thường thì các bạn lăn mình cho tảo bẹ quấn quanh bụng. Bé xoay ngón tay cho bạn ấy lăn xem!',
          focus: LAN, do: [['hide', 'song'], ...nam('d1', 'd2'), ...boTao('lan'), ['move', 'd1/than', [0, 0, 0], 0], ['move', 'd2/than', [0, 0, 0], 0], ['turn', 'lan/than', [0, 0, 0], 0]],
          interactive: { type: 'spin', hint: '🌿 Xoay ngón tay để quấn tảo', at: [LX, 0.0, LZ], size: 200, turns: 2.6, focus: LAN, drive: [['turn', 'lan/than', [1080, 0, 0], [0, 0, 0]]], during: [['emit', 'splash', [LX, WY + 0.05, LZ + 0.1], { n: 5, area: [0.4, 0.02, 0.1] }], ['sfx', 'splash', 0.3]], duringMs: 900,
            steps: [{ at: 0.28, do: [['size', 'lan/tao1', 1, 500, 0.3]] }, { at: 0.55, hint: '🌀 Thêm một vòng nữa', do: [['size', 'lan/tao2', 1, 500, 0.3]] }, { at: 0.82, do: [['size', 'lan/tao3', 1, 500, 0.3]] }], doneText: '🌿 Quấn xong, có dây neo rồi!', onDone: [...[1, 2, 3].map((i) => ['size', `lan/tao${i}`, 1, 200]), ['turn', 'lan/than', [0, 0, 0], 0], ['fx', { at: 'lan', d: [0, 0.4, 0] }]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Bên cạnh có khúc gỗ chẳng ai giữ. Thử một chút nào! Bé kéo cho nước chảy mạnh dần, xem khúc gỗ hay bạn rái cá trôi mất?',
          focus: { ...LAN, target: [LX + 0.15, 0.0, LZ + 0.2], dist: 2.75 }, do: [...[1, 2, 3].map((i) => ['size', `lan/tao${i}`, 1, 0]), ['show', 'dong'], ['move', 'go/go', [0, 0, 0], 0]],
          interactive: { type: 'slider', hint: '🌊 Kéo cho nước chảy mạnh dần', from: '😴', to: '🌊', focus: { ...LAN, target: [LX + 0.15, 0.0, LZ + 0.2], dist: 2.75 }, drive: [['move', 'go/go', [1.32, 0, 0.0], [0, 0, 0]], ['turn', 'go/go', [40, 18, 0], [0, 0, 0]], ['move', 'dong/m1', [0.40, 0, 0], [0, 0, 0]], ['move', 'dong/m2', [0.40, 0, 0], [0, 0, 0]], ['move', 'dong/m3', [0.40, 0, 0], [0, 0, 0]], ['move', 'lan/than', [0.028, 0, -0.012], [0, 0, 0]]], steps: [{ at: 0.3, do: [['sfx', 'splash', 0.4]] }, { at: 0.6, hint: '👀 Khúc gỗ trôi xa rồi kìa', do: [['sfx', 'splash', 0.5]] }], doneText: '🌿 Gỗ trôi mất, bạn ấy vẫn ở đây!', onDone: [['hide', 'dong'], ['move', 'lan/than', [0, 0, 0], 1500]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'À há! Tảo bẹ là dây neo, còn nắm tay thì chỉ thỉnh thoảng. Nhưng nước lạnh cóng thế này, sao các bạn ngủ ngon lành được nhỉ?',
          do: [['hide', 'dong'], ['move', 'lan/than', [0, 0, 0], 0], ['walk', 'vet', [B - 0.75, 0.5], [B - 0.5, 4], 1.5], ['delay', 1000, ['pose', 'vet', 'cheer', [B - 0.5, 4], true]], ['delay', 3000, ['pose', 'vet', 'inspectGlasses', [B - 0.3, 3]]], ['walk', 'com', [B + 0.15, 0.35], [B - 0.1, 3], 1.4]] },
      ] },
    { id: 's3', title: 'Chiếc áo ấm làm bằng không khí', zone: 'c', light: 'bien',
      camera: { target: [C + 0.05, 1.24, -0.6], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.4, z: 0.25, yaw: 18 }, com: { x: C - 1.7, z: 0.5, yaw: 18 }, doozie: { x: C + 1.7, z: 0.5, yaw: -22 }, cunkl: { x: C + 2.4, z: 0.5, yaw: -25 }, taobe: { x: C + 2.7, z: -0.25, yaw: -28 } },
      setup: [['size', 'to/miA', 0.004, 0], ['size', 'to/miB', 0.004, 0], ...boTao('to'), ['turn', 'to/dau', [0, 0, 8], 0], ['flap', 'to/chanA', 'x', 7, 0.3], ['flap', 'to/chanB', 'x', -7, 0.3, 0.2], ['flap', 'to/duoi', 'y', 12, 0.25], ['bob', 'to', [0, 0.03, 0], 0.22], ['emit', 'bubbles', [C - 3.4, 0.2, -2.0], { loop: true, rate: 2, area: [0.8, 0.1, 0.5] }], ['emit', 'bubbles', [C + 3.6, 0.2, -2.2], { loop: true, rate: 2, area: [0.8, 0.1, 0.5] }], ['emit', 'motes', [C, 1.5, -1], { loop: true, rate: 5, area: [3, 1, 1.5] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tớ đoán các bạn ấy mặc áo len giấu dưới bụng! Ống Nhòm Soi Kỹ ơi, soi giúp tớ với. Quác quác, to lên, to lên nào!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.6, 2]], ['delay', 900, ['loa', 2400, [C - 1.4, 3]]], ['delay', 2200, ['size', 'to', 1, 1500, 0.05]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3200, ['emit', 'bubbles', { at: 'be', d: [0, 0.5, 0.4] }, { n: 26, area: [1.2, 0.3, 0.2] }]], ['delay', 3600, ['pose', 'com', 'gasp', [C - 0.9, 2]]], ['delay', 3700, ['pose', 'doozie', 'gasp', [C + 1.0, 2]]]] },
        { voice: 'taobe', speaker: 'Chú Tảo Bẹ', text: 'Không có áo len, cũng chẳng có lớp mỡ dày. Đây là mô hình nên mình chạm được: bé thử bàn chân, túi dưới nách, rồi hai má xem!',
          focus: TO, do: [['size', 'to', 1, 0]],
          interactive: { type: 'tap', hint: '🦦 Chạm chân, túi nách, đôi má', focus: TO, settleMs: 1300, targets: [
            { at: W3([-0.140, 0.095, 0.045]), size: 80, do: [['flap', 'to/chanA', 'x', 24, 1.3], ['flap', 'to/chanB', 'x', -24, 1.3, 0.5], ['emit', 'bubbles', W3([-0.15, 0.09, 0]), { n: 14 }], ['sfx', 'whoosh', 0.4], ['delay', 2600, ['flap', 'to/chanA', 'x', 7, 0.3]], ['delay', 2600, ['flap', 'to/chanB', 'x', -7, 0.3, 0.2]]] },
            { at: W3([0.050, 0.080, -0.045]), size: 76, do: [['show', 'dasoi'], ['size', 'dasoi', 1, 500, 0.1], ['put', 'dasoi', W3([-0.012, 0.112, 0.0], [-0.09, 0, 0]), [48, 0, 0], 700, 0.15], ['sfx', 'pop']] },
            { at: W3([0.150, 0.125, 0.0]), size: 80, do: [['turn', 'to/tayA', [-8, 0, -26], 300], ['turn', 'to/tayB', [8, 0, -26], 300], ['delay', 320, ['flap', 'to/tayA', 'z', 7, 2.4]], ['delay', 320, ['flap', 'to/tayB', 'z', 7, 2.4, 0.5]], ['turn', 'to/miA', [0, 0, 0], 0], ['size', 'to/miA', 1, 200], ['size', 'to/miB', 1, 200], ['delay', 2400, ['flap', 'to/tayA', 'z', 0, 1]], ['delay', 2400, ['flap', 'to/tayB', 'z', 0, 1]], ['delay', 2450, ['turn', 'to/tayA', [0, 0, 0], 400]], ['delay', 2450, ['turn', 'to/tayB', [0, 0, 0], 400]], ['delay', 2500, ['size', 'to/miA', 0.004, 200]], ['delay', 2500, ['size', 'to/miB', 0.004, 200]]] }], doneText: '🪨 Túi nách cất cả đá để đập vỏ sò!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Ô, một mảnh lông phóng to! Lông tơ mọc dày như rừng. Chú bảo chỉ một ô nhỏ cỡ con tem mà có gần một triệu sợi!',
          focus: LONG, do: [['size', 'dasoi', 0.05, 400], ['delay', 420, ['hide', 'dasoi']], ['size', 'to', 0.03, 700], ['delay', 720, ['hide', 'to']], ...longToi(), ...['longda', 'khi'].flatMap((k) => [['delay', 800, ['show', k]], ['delay', 800, ['size', k, 1, 1000, 0.05]]]), ['delay', 800, ['sfx', 'whoosh']], ['delay', 1500, ['emit', 'sparkle', [C, 1.2, -1.2], { n: 8 }]], ['delay', 2000, ['pose', 'com', 'gasp', [C - 0.9, 2.4]]]] },
        { voice: 'taobe', speaker: 'Chú Tảo Bẹ', text: 'Sợi lông có gai li ti móc vào nhau, giữ không khí ở giữa. Lông mà dính bẩn thì nước lọt vào, lạnh lắm! Bé vuốt chải giúp nhé!',
          focus: LONG, do: [['hide', 'to'], ['hide', 'dasoi'], ['show', 'longda'], ['show', 'khi'], ['size', 'longda', 1, 0], ['size', 'khi', 1, 0], ...longBet(), ['show', 'longban'], ['show', 'taychai'], ['move', 'taychai/tay', [0, 0, 0], 0]],
          interactive: { type: 'swipe', hint: '🖐️ Vuốt qua lại để chải lông', at: [C, 0.95, -1.4], size: 200, need: 1100, focus: LONG, drive: [['move', 'taychai/tay', [0.475, 0, 0], [0, 0, 0]]], during: [['turn', 'taychai/tay', [0, 0, 7], 180], ['delay', 190, ['turn', 'taychai/tay', [0, 0, -4], 180]]], duringMs: 420,
            steps: [{ at: 0.105, do: chai(1) }, { at: 0.263, do: chai(2) }, { at: 0.42, hint: '🫧 Bọt khí đầy lên kìa', do: chai(3) }, { at: 0.58, do: chai(4) }, { at: 0.737, do: chai(5) }, { at: 0.895, do: chai(6) }], doneText: '🫧 Khí đầy, nước bị đẩy ra ngoài!', onDone: [['size', 'longda/nen', 1, 900], ['delay', 700, ['hide', 'longban']], ['delay', 500, ['size', 'taychai', 0.05, 400]], ['delay', 920, ['hide', 'taychai']], ['fx', [C, 1.3, -1.2]]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ấm rồi! Thế còn sợi dây neo kia mọc từ đâu? Bé kéo cho cây tảo lớn lên nhé: chân bám đá, mỗi lá có một quả phao tròn!',
          focus: CAY, do: [...longToi(), ['hide', 'longban'], ['hide', 'taychai'], ['size', 'longda', 0.03, 500], ['size', 'khi', 0.03, 500], ['delay', 520, ['hide', 'longda']], ['delay', 520, ['hide', 'khi']], ...cayLon(0.004), ['delay', 560, ['show', 'caytao']], ['delay', 560, ['size', 'caytao', 1, 500, 0.1]]],
          interactive: { type: 'slider', hint: '🌿 Kéo cho tảo bẹ lớn lên', from: '🪨', to: '🌿', focus: CAY, drive: [], steps: DOT.map((i) => ({ at: 0.06 + 0.165 * (i - 1), ...(i === 4 ? { hint: '🎈 Phao tròn kéo lá nổi lên' } : {}), do: [['size', `caytao/d${i}`, 1, 420, [0.4, 0.05, 0.4]], ['sfx', 'pop', 0.5]] })), doneText: '🌿 Có loại mỗi ngày dài hơn nửa mét!', onDone: [...cayLon(1, 300), ['flap', 'caytao', 'z', 2.2, 0.3], ['fx', [C, 2.0, -1.4]]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Vậy là chẳng ai thi kéo co cả! Tảo bẹ giữ cho khỏi trôi, không khí trong lông giữ cho ấm. Đính chính, đính chính!',
          do: [['hide', 'longda'], ['hide', 'khi'], ['show', 'caytao'], ...cayLon(1), ['show', 'to'], ['size', 'caytao', 0.03, 500], ['delay', 520, ['hide', 'caytao']], ['delay', 500, ['size', 'to', 1, 900, 0.05]], ['walk', 'vet', [C - 2.45, 0.5], [C - 2.1, 4], 1.5], ['delay', 700, ['xu', 1200]], ['delay', 2400, ['loa', 2400, [C - 2.1, 4]]], ['delay', 2600, ['pose', 'com', 'clap', [C - 0.9, 3]]], ['delay', 2900, ['pose', 'doozie', 'clap', [C + 1.0, 3]]]] },
      ] },
    { id: 's4', title: 'Câu hỏi của Thính Giả Số Một', zone: 'a', light: 'dusk',
      camera: { target: [A + 1.5, 1.14, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 1.7, 1.12, -0.4], yaw: 0, pitch: 6, dist: 5.1, fov: 41 },
      startActors: { vet: { x: A + 2.9, z: 0.15, yaw: 10 }, com: { x: A + 2.2, z: 0.3, yaw: 10 }, cunkl: { x: A + 1.1, z: 0.4, yaw: 18 }, doozie: { x: A + 0.3, z: 0.15, yaw: 20 }, taobe: { x: A + 1.45, z: -0.7, yaw: 5 } },
      setup: [...boTao('xa1'), ...boTao('xa2'), ...nam('xa1', 'xa2'), ...ngu('xa1'), ...ngu('xa2', 0.12)],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Người ta ngủ mà tớ tưởng đang thi đấu, ngượng ghê! Bé lau dòng tin cũ giúp tớ, nhè nhẹ thôi cho các bạn ấy ngủ.',
          do: [['pose', 'vet', 'pointAt', [A + 3.7, 0.9], true], ['delay', 800, ['pose', 'com', 'cheer', [A + 2.1, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin đã hỏi kỹ đây rồi!', onDone: [['pose', 'vet', 'cheer', [A + 2.9, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít còn một chỗ sai nè. Muốn ngủ mà khỏi trôi thì các bạn ấy thường làm gì nhỉ? Bé chọn lại cho đúng nha!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A + 2.2, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Rái cá biển', 'nằm ngửa', 'thi kéo co'], wrongPart: 2, options: ['quấn tảo bẹ mà ngủ', 'thả neo sắt mà ngủ'], answer: 0, wrong: '🤔 Nhớ lúc bạn ấy lăn mình nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Vẹt ơi, có bưu thiếp! “Bạn có đếm xem mấy bạn quấn tảo, mấy bạn nắm tay không?” Thính Giả Số Một, lại vẽ quả bóng đầy vảy!',
          focus: { target: [A + 0.45, 0.70, 0.0], yaw: 0, pitch: 4, dist: 2.6, fov: 41, up: 0.05 },
          do: [['walk', 'doozie', [A + 0.25, 0.45], [A + 0.35, 4], 1.4], ['hold', 'doozie', 'thiep'], ['delay', 450, ['pose', 'doozie', 'holdShow', [A + 0.35, 4], true]], ['walk', 'cunkl', [A + 1.0, 0.3], [A + 0.5, 3], 1.4], ['delay', 900, ['emit', 'sparkle', 'thiep', { n: 6 }]], ['delay', 600, ['sfx', 'ding', 0.6]], ['delay', 3600, ['pose', 'cunkl', 'gasp', [A + 0.6, 3]]]] },
        { voice: 'taobe', speaker: 'Chú Tảo Bẹ', text: 'Bốn bạn quấn tảo, chỉ một đôi nắm tay! Rái cá ăn cầu gai, nhờ thế rừng tảo khỏi bị gặm trụi. Ngày xưa còn rất ít, nay được bảo vệ.',
          focus: { target: [A + 1.45, 0.72, -0.1], yaw: 0, pitch: 5, dist: 3.1, fov: 41, up: 0.05 },
          do: [['drop', 'doozie'], ['hide', 'thiep'], ['pose', 'doozie', 'idle', [A + 0.6, 3]], ['walk', 'taobe', [A + 1.55, -0.35], [A + 1.6, 3], 1.4], ['walk', 'cunkl', [A + 0.95, 0.5], [A + 1.3, 3], 1.4], ['walk', 'com', [A + 2.2, 0.35], [A + 1.8, 3], 1.4], ['delay', 1000, ['pose', 'taobe', 'wave', [A + 1.6, 3], true]], ['delay', 3600, ['pose', 'com', 'cheer', [A + 2.0, 3]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Bạn rái cá có tảo bẹ giữ cho khỏi trôi. Còn bé, lúc qua con đường đông xe thì mình làm gì nào?',
          do: [['walk', 'cunkl', [A + 1.1, 0.6], [A + 1.2, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A + 1.2, 4], true]]],
          interactive: { type: 'pick', hint: '🤝 Qua đường đông xe thì sao?', options: ['Chạy thật nhanh qua', 'Nắm tay người lớn'], answer: 1, wrong: '🤔 Tìm một bàn tay thật chắc nhé!', doneText: '🤝 Nắm tay người lớn, qua thật chậm!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.2, 4]], ['pose', 'taobe', 'clap', [A + 1.6, 3]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Hai câu đố cuối đang bồng bềnh chờ bé. Trả lời để nhận Thẻ Siêu Lạ số hai mươi hai nào!',
          do: [['pose', 'com', 'cheer', [A + 2.0, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Rái cá biển thường làm gì để ngủ khỏi trôi?', options: ['Quấn mình trong tảo bẹ', 'Thả mỏ neo sắt', 'Trèo lên cây ngủ'], answer: 0, praise: 'Đúng rồi! Tảo bẹ là dây neo.', hint: 'Nhớ lúc bạn ấy lăn tròn nhé!' },
            { q: 'Cái gì giữ ấm cho rái cá biển?', options: ['Chiếc áo len', 'Nước nóng', 'Lông dày giữ không khí'], answer: 2, praise: 'Chính xác! Áo ấm bằng không khí.', hint: 'Nhớ mấy bọt khí trong lông nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ hai mươi hai đây! Khoan, gió đưa tin gì thế? Có chiếc máy bay bốn cánh, bé bằng ngón tay, đang lượn trên ao sen! Lên xe thôi!',
          do: [['walk', 'vet', [A + 0.95, 0.62], [A + 1.0, 4], 2.4], ['walk', 'cunkl', [A + 1.85, 0.55], [A + 1.4, 4], 1.4], ['walk', 'com', [A + 2.6, 0.25], [A + 1.8, 3], 1.4], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1.6, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]], ['delay', 2400, ['sfx', 'buzz', 0.5]], ['delay', 2700, ['pose', 'vet', 'gasp', [A + 1.0, 4], true]], ['delay', 4300, ['loa', 2200, [A + 1.0, 4]]], ['delay', 3300, ['pose', 'doozie', 'gasp', [A + 0.6, 3]]]] },
      ] },
  ],
};
