// Chương 10 · Báo gê-pa (đuôi quất một bên, thân rẽ bên kia; vuốt bám đất, lưng dẻo như lò xo; chạy quãng ngắn rồi nghỉ). Nguồn: facts/ch10.md
// Ba khu trên lối đất: a trạm theo dấu (x -12,5) · b gò đá và bãi chạy (x 0) · c mâm xoay dưới hai cây keo (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A - 2.85, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const CHAY = { target: [B + 0.95, 0.50, -2.9], yaw: 0, pitch: 15, dist: 4.3, fov: 41, up: 0.04 };
const NGHI = { target: [B - 2.85, 0.74, -2.15], yaw: 8, pitch: 7, dist: 2.5, fov: 40, up: 0.05 };
const DAT = { target: [B + 0.30, 0.10, -1.25], yaw: 0, pitch: 32, dist: 2.7, fov: 41, up: 0.05 };
const TO = { target: [C + 0.05, 0.98, -2.05], yaw: 0, pitch: 11, dist: 4.1, fov: 41, up: 0.04 };
const CAO = { target: [C + 0.02, 0.78, -2.10], yaw: 0, pitch: 31, dist: 5.4, fov: 41, up: 0.03 };
// ── báo chuyển động: mỗi chân ba khớp, lưng co duỗi theo nhịp
const JT = ['than', 'nguc', 'co', 'dau', 'd1', 'd2', 'd3', 'd4', 'd5', 'vA', 'kA', 'tA', 'vB', 'kB', 'tB', 'hA', 'gA', 'cA', 'hB', 'gB', 'cB'];
const tu = (k, o, ms = 0, all = true) => (all ? JT : Object.keys(o)).map((j) => ['turn', `${k}/${j}`, o[j] || [0, 0, 0], ms]);
const NEN = { kA: [0, 0, 22], tA: [0, 0, -26], kB: [0, 0, 22], tB: [0, 0, -26], gA: [0, 0, -24], cA: [0, 0, 24], gB: [0, 0, -24], cB: [0, 0, 24], d1: [0, 0, -12], co: [0, 0, -8] };
const phi = (k, hz = 2.3, a = 1) => [...tu(k, NEN),
  ['flap', `${k}/vA`, 'z', 44 * a, hz, 0], ['flap', `${k}/vB`, 'z', 44 * a, hz, 0.93], ['flap', `${k}/kA`, 'z', 24 * a, hz, 0.25], ['flap', `${k}/kB`, 'z', 24 * a, hz, 0.18], ['flap', `${k}/tA`, 'z', -28 * a, hz, 0.25], ['flap', `${k}/tB`, 'z', -28 * a, hz, 0.18],
  ['flap', `${k}/hA`, 'z', 46 * a, hz, 0.52], ['flap', `${k}/hB`, 'z', 46 * a, hz, 0.45], ['flap', `${k}/gA`, 'z', -26 * a, hz, 0.77], ['flap', `${k}/gB`, 'z', -26 * a, hz, 0.70], ['flap', `${k}/cA`, 'z', 26 * a, hz, 0.77], ['flap', `${k}/cB`, 'z', 26 * a, hz, 0.70],
  ['flap', `${k}/nguc`, 'z', 13 * a, hz, 0], ['flap', `${k}/than`, 'z', -6 * a, hz, 0], ['flap', `${k}/dau`, 'z', -7 * a, hz, 0], ['bob', `${k}/root`, [0, 0.010, 0], hz, 0.1]];
const thoi = (k) => [...JT.map((j) => ['flap', `${k}/${j}`, 'z', 0]), ['bob', `${k}/root`]];
const mo = (k) => ['size', `${k}/mi`, 0.01, 0];   // mí mắt mở
const chop = (k, t) => [['delay', t, ['size', `${k}/mi`, 1, 90, 0.01]], ['delay', t + 170, ['size', `${k}/mi`, 0.01, 110, 1]]];
const tho = (k, hz = 0.45) => [['flap', `${k}/co`, 'z', 2.2, hz, 0], ['flap', `${k}/d3`, 'y', 9, 0.4, 0], ['flap', `${k}/d4`, 'y', 11, 0.4, 0.85], ['flap', `${k}/d5`, 'y', 12, 0.4, 0.7]];
const quat = (k, s, ms = 420) => [['turn', `${k}/d1`, [0, 15 * s, -16], ms], ...['d2', 'd3', 'd4', 'd5'].map((j) => ['turn', `${k}/${j}`, [0, 16 * s, 0], ms]), ['turn', `${k}/root`, [-11 * s, 0, 0], ms]];   // đuôi quất sang một bên, thân nghiêng vào khúc cua
const NAM = { vA: [0, 0, 2], kA: [0, 0, 80], vB: [0, 0, 6], kB: [0, 0, 74], hA: [0, 0, 70], gA: [0, 0, -110], cA: [0, 0, 111], hB: [0, 0, 70], gB: [0, 0, -110], cB: [0, 0, 111], d1: [0, 10, 10], d2: [0, 16, 0], d3: [0, 18, 0], d4: [0, 18, -4], d5: [0, 16, -6], co: [0, 0, 4], dau: [0, -34, -4] };
// đường lượn chữ S quanh hai bụi cỏ
const VONG = Array.from({ length: 16 }, (_, i) => { const t = (i / 16) * 2 * Math.PI; return [B + 0.95 + 2.25 * Math.sin(t), 0.03, -2.95 + 0.72 * Math.sin(2 * t)]; });
const LUON = [[-1.55, -3.35], [-1.0, -2.75], [-0.35, -2.25], [0.35, -2.55], [0.95, -3.0], [1.6, -3.5], [2.25, -3.72], [2.95, -3.35], [3.45, -2.85]].map(([x, z]) => [B + x, 0.03, z]);
// mô hình khổng lồ: đuôi thõng yên và đuôi quất
const THONG = { d1: [0, 0, 24], d2: [0, 0, 14], d3: [0, 0, 8], d4: [0, 0, 4], d5: [0, 0, 0] };
const CUA = { root: [13, -28, 0], nguc: [0, -14, 0], co: [0, -12, -8], dau: [-9, -10, 0], d1: [0, -16, -18], d2: [0, -15, -6], d3: [0, -15, 0], d4: [0, -14, 4], d5: [0, -14, 6], vA: [0, 0, 32], kA: [0, 0, 8], vB: [0, 0, 18], hA: [0, 0, -30], gA: [0, 0, 8], hB: [0, 0, -16] };
const dung = (y) => [['reset', 'bigbao'], ['show', 'bigbao'], ['size', 'bigbao', 1, 0], mo('bigbao'), ['turn', 'bigbao/root', [0, y, 0], 0], ['turn', 'mam/dia', [0, y, 0], 0]];
const cuaxong = [...dung(10), ...Object.entries(CUA).map(([j, r]) => ['turn', `bigbao/${j}`, r, 0]), ['move', 'bigbao/root', [0, 0.012, 0], 0], ['turn', 'mam/dia', [0, -28, 0], 0]];
export const CHAPTER_SCRIPT = {
  n: 10, id: 'dongvatla-ch10', v: 1, icon: '🐆', title: 'Báo gê-pa có chiếc đuôi bánh lái', glassYaw: 12,
  lesson: 'Khi rẽ gấp, báo gê-pa quất đuôi sang phía kia để đổi hướng và giữ thăng bằng. Nhìn từ đầu tới đuôi rồi hãy kể nhé!',
  cast: [['dauchan', 'Chú Dấu Chân', 1.15]],
  props: {
    thiep: { zone: 'a', at: [A + 0.2, 0.7, 0.3], scale: 1.9, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.03, 0.36] } },
    baoa: { zone: 'a', model: 'baogepa', scale: 3.5, at: [A - 6.6, 0.02, -4.1], hidden: true },
    baob: { zone: 'b', model: 'baogepa', scale: 2.9, at: [B + 0.95, 0.03, -2.95] },
    ...Object.fromEntries([[-0.95, -1.52, -14], [-0.15, -1.28, -4], [0.68, -1.24, 16], [1.45, -1.55, 44]].map(([x, z, r], i) => [`dau${i + 1}`, { zone: 'b', model: 'dau', scale: 1.3, at: [B + x, 0.018, z], rot: [0, r, 0], off: ['co'] }])),
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    mam: { zone: 'c', at: 'mam', scale: 1.8 },
    mui: { zone: 'c', at: { at: 'mam', d: [0, 0.02, 0] }, scale: 1.8, off: ['than', 'duoi'] },
    bigbao: { zone: 'c', model: 'baogepa', scale: 5.6, at: [C + 0.22, 0.185, -2.05], hidden: true },
  },
  flocks: [{ model: 'chim', at: [A + 2, 5.0, -14], r: [9, 0.6, 2], n: 5, v: 0.6, s: 1.5, kind: 'fly' }, { model: 'chim', at: [C - 2, 5.4, -15], r: [9, 0.5, 2], n: 5, v: 0.5, s: 1.5, kind: 'fly', ph: 2 }],
  scenes: [
    { id: 's1', title: 'Tin nóng trên đồng cỏ vàng', zone: 'a', light: 'morning',
      camera: { target: [A + 0.35, 1.14, -0.5], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [A - 0.2, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cunkl: { x: A - 2.35, z: 0.35, yaw: 25 }, vet: { x: A - 1.55, z: 0.2, yaw: 15 }, com: { x: A - 0.55, z: 0.1, yaw: 10 }, dauchan: { x: A + 0.35, z: -0.6, yaw: 0 }, doozie: { x: A + 1.25, z: 0.05, yaw: -15 } },
      setup: [mo('baoa')],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Bíp bíp! Xe Tin Nóng lăn bánh vào đồng cỏ vàng Xê-ren-ghê-ti, tận Đông Phi. Chú Dấu Chân, người chuyên theo dấu thú, đang chờ bên lều bạt.',
          do: [['delay', 700, ['pose', 'dauchan', 'wave', [A + 0.4, 4]]], ['delay', 1700, ['pose', 'com', 'wave', [A - 0.2, 3]]], ['delay', 2300, ['pose', 'doozie', 'wave', [A + 0.9, 3]]], ['delay', 2800, ['bay', 1400]]] },
        { voice: 'dauchan', speaker: 'Chú Dấu Chân', text: 'Chào cả nhà! Đi thăm thú ở đây dễ thôi, nhớ giúp chú ba việc: xe đậu yên, loa tắt hẳn, còn mình thì đứng thật xa.',
          do: [['pose', 'dauchan', 'wave', [A + 0.4, 4], true], ['delay', 2400, ['pose', 'cunkl', 'cheer', [A - 2.0, 3]]], ['delay', 3300, ['xu', 1300]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ơ, sau đám cỏ kia! Có gì lốm đốm vừa phóng vèo qua, nhanh như gió! Tớ chỉ kịp thấy một cái đuôi dài.',
          focus: { target: [A - 2.0, 1.0, -0.6], yaw: 0, pitch: 5, dist: 5.0, fov: 41, up: 0.03 },
          do: [['walk', 'doozie', [A + 0.05, 0.4], [A - 0.6, 3], 2.2], ['walk', 'dauchan', [A + 0.95, -0.55], [A + 0.6, 3], 1.4], ...phi('baoa', 2.6), ['turn', 'baoa/d1', [0, 0, -38], 0], ['flap', 'baoa/d2', 'y', 16, 1.3, 0], ['flap', 'baoa/d3', 'y', 16, 1.3, 0.9], ['delay', 900, ['path', 'baoa', [[A - 6.4, 0.02, -4.0], [A - 4.4, 0.02, -4.0], [A - 2.2, 0.02, -4.0], [A + 0.6, 0.02, -4.4]], 3400, { ease: false }]], ['delay', 1200, ['sfx', 'whoosh', 0.5]], ['delay', 4350, ['hide', 'baoa']], ['delay', 1000, ['pose', 'doozie', 'pointAt', [A - 1.2, 2.2], true]], ['delay', 1500, ['pose', 'com', 'gasp', [A - 0.8, 2]]], ['delay', 1800, ['pose', 'vet', 'inspectGlasses', [A - 2.0, 2]]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Báo gê-pa khổ sở vì cái đuôi dài vướng víu! Hôm nay tớ cầm ống nhòm đúng đầu hẳn hoi nhé!',
          focus: BANG,
          do: [['walk', 'vet', [A - 2.42, 0.1], [A - 2.7, 3], 2.4], ['walk', 'cunkl', [A - 1.35, 0.45], [A - 2.0, 3], 2.0], ['delay', 1500, ['pose', 'vet', 'pointAt', [A - 3.1, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A - 2.3, 4]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Khoan đã, hộp thư trên xe có bưu thiếp của Thính Giả Số Một này! Bạn ấy hỏi: “Bạn đã nhìn từ đầu tới đuôi chưa?”',
          focus: { target: [A - 0.55, 0.66, 0.3], yaw: 0, pitch: 5, dist: 2.2, fov: 40, up: 0.04 },
          do: [['walk', 'com', [A - 0.55, 0.35], [A - 0.5, 4], 1.4], ['hold', 'com', 'thiep'], ['delay', 500, ['pose', 'com', 'holdShow', [A - 0.5, 4], true]], ['walk', 'doozie', [A + 0.3, 0.2], [A - 0.3, 2.4], 1.4], ['walk', 'cunkl', [A - 1.4, 0.3], [A - 0.7, 2.6], 1.4], ['delay', 900, ['emit', 'sparkle', 'thiep', { n: 6 }]], ['delay', 4200, ['pose', 'doozie', 'gasp', [A - 0.2, 3]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Ký tên bằng hình quả bóng vảy tròn vo, lạ ghê! Mà hỏi trúng thật: mình mới thấy đuôi, đã thấy bạn báo chạy đâu. Đi nhìn cho kỹ nào!',
          focus: { target: [A - 1.0, 0.80, -0.1], yaw: 0, pitch: 5, dist: 3.6, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [A - 1.35, 0.5], [A - 1.1, 4], 1.4], ['walk', 'vet', [A - 2.1, 0.35], [A - 1.6, 4], 1.5], ['delay', 900, ['pose', 'cunkl', 'pointAt', [A - 0.7, 2.4], true]], ['delay', 2600, ['xu', 1700]], ['delay', 5200, ['pose', 'cunkl', 'cheer', [A - 1.1, 4], true]]] },
      ] },
    { id: 's2', title: 'Rẽ vù quanh bụi cỏ', zone: 'b', light: 'day',
      camera: { target: [B + 0.35, 1.12, -0.6], yaw: 0, pitch: 7, dist: 6.4, fov: 41 }, close: { target: [B + 0.3, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cunkl: { x: B - 2.5, z: 0.4, yaw: 30 }, vet: { x: B - 1.75, z: 0.2, yaw: 25 }, dauchan: { x: B - 0.95, z: -0.15, yaw: 15 }, com: { x: B + 2.1, z: 0.1, yaw: -25 }, doozie: { x: B + 2.85, z: 0.3, yaw: -30 } },
      setup: [['drop', 'com'], ['hide', 'thiep'], mo('baob'), ...phi('baob'), ['path', 'baob', VONG, 4400, { loop: true }]],
      beats: [
        { voice: 'dauchan', speaker: 'Chú Dấu Chân', text: 'Suỵt! Bạn báo đang chạy chơi quanh hai bụi cỏ kia kìa. Mình đứng sau dây, nói thật khẽ, không gọi, không đuổi theo nhé.',
          do: [['pose', 'dauchan', 'pointAt', [B - 0.2, 1.6], true], ['delay', 1600, ['pose', 'com', 'gasp', [B + 1.8, 2.4]]], ['delay', 2400, ['pose', 'vet', 'gasp', [B - 1.3, 3]]]] },
        { voice: 'dauchan', speaker: 'Chú Dấu Chân', text: 'Báo gê-pa chạy nhanh nhất trên cạn, gần bằng ô tô trên đường lớn. Muốn thấy rõ đuôi làm gì lúc rẽ, bé kéo thanh quay thật chậm nhé!',
          focus: CHAY, do: [],
          interactive: { type: 'slider', hint: '🐢 Kéo chậm, nhìn cái đuôi', from: '🐆', to: '🏁', focus: CHAY, drive: [['path', 'baob', LUON, null, {}], ['tempo', '', 0.16, 0.30]],
            steps: [{ at: 0.02, do: [['path', 'baob']] }, { at: 0.16, hint: '👀 Rẽ bên này, đuôi quất bên kia', do: quat('baob', 1) }, { at: 0.50, hint: '👀 Đổi hướng, đuôi cũng đổi bên', do: [...quat('baob', -1), ['sfx', 'whoosh', 0.35]] }, { at: 0.90, do: quat('baob', 0) }], doneText: '🐆 Rẽ hai lần, đuôi quất hai lần!', onDone: [['fx', { at: 'baob', d: [0, 0.8, 0.2] }]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Chậm lại mới thấy: hễ thân rẽ một bên là đuôi vung sang bên kia. Đuôi bận việc chứ vướng víu gì đâu!',
          focus: { target: [B - 0.2, 0.86, -0.9], yaw: 0, pitch: 7, dist: 4.4, fov: 41, up: 0.05 },
          do: [['path', 'baob'], ['tempo', 0.3, 0], ['walk', 'cunkl', [B - 1.5, 0.5], [B - 1.1, 4], 1.8], ['walk', 'dauchan', [B - 2.3, -0.05], [B - 1.6, 3], 1.3], ['walk', 'vet', [B - 0.75, 0.45], [B - 0.8, 4], 1.4], ['path', 'baob', LUON, 6200, { slow: false, ease: false }], ['delay', 900, quat('baob', 1, 500)[0]], ...[1, -1, 0].flatMap((s, i) => quat('baob', s, 500).map((c) => ['delay', [900, 3100, 5500][i], c])), ['delay', 1200, ['pose', 'cunkl', 'pointAt', [B - 0.9, 2.2], true]], ['delay', 3200, ['pose', 'vet', 'gasp', [B - 0.6, 3]]]] },
        { voice: 'dauchan', speaker: 'Chú Dấu Chân', text: 'Phóng hết sức thì chỉ được chừng hai mươi giây thôi. Giờ bạn ấy nằm nghỉ lấy hơi, bé giữ nút để cả đội cùng im lặng nhé!',
          focus: NGHI, do: [['walk', 'dauchan', [B - 1.25, 0.0], [B - 1.8, 2], 2.4], ['walk', 'cunkl', [B - 0.85, 0.55], [B - 1.4, 2], 2.4], ['walk', 'vet', [B + 1.45, 0.45], [B + 0.6, 3], 2.2], ...thoi('baob'), ['tempo', 1, 0], ['turn', 'baob/root', [0, 0, 0], 0], ['path', 'baob'], ['put', 'baob', 'bede', [0, -16, 0], 0], ...tu('baob', NAM), ['move', 'baob/than', [0, -0.100, 0], 0], mo('baob'), ['flap', 'baob/co', 'z', 3.5, 1.5, 0], ['flap', 'baob/nguc', 'z', 1.2, 1.5, 0.3], ['flap', 'baob/d4', 'y', 9, 0.5, 0], ...chop('baob', 1500)],
          interactive: { type: 'hold', label: '👇 Giữ im lặng', hint: '🤫 Giữ yên cho bạn báo nghỉ', window: [0.6, 0.92], ms: 3000, focus: NGHI, drive: [['tempo', '', 0.35, 1], ['turn', 'baob/dau', [0, -34, -20], [0, -34, -4]], ['size', 'baob/mi', [1, 0.7, 1], [0.01, 0.01, 0.01]]], early: '🙂 Bạn ấy còn thở gấp, giữ thêm chút nhé!', late: '😮 Lâu quá rồi, mình thử lại nhé!', doneText: '😌 Bạn ấy lim dim rồi!', onDone: [['size', 'baob/mi', 1, 200, 0.7]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Chú ơi, trên đất còn in dấu chân này! Bé cắm cờ vào từng dấu, từ trái sang phải, xem bạn ấy đã rẽ ở đâu nhé!',
          focus: DAT, do: [['pose', 'com', 'pointAt', [B + 1.8, 1.4], true]],
          interactive: { type: 'tap', seq: true, hint: '🐾 Chạm từng dấu chân để cắm cờ', focus: DAT, targets: [1, 2, 3, 4].map((i) => ({ at: { at: `dau${i}`, d: [0.02, 0.04, 0] }, size: 74, do: [['show', `dau${i}/co`], ['size', `dau${i}/co`, 1, 380, 0.05], ['sfx', 'pop', 0.6], ['emit', 'dust', `dau${i}`, { n: 4 }]] })), doneText: '🚩 Hàng cờ cong vòng: chỗ rẽ đây rồi!', onDone: [['sfx', 'ding']] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Rẽ gắt thế này mà bạn ấy chẳng ngã. Cái đuôi phải có bí mật gì đó! Đi, tớ gọi Ống Nhòm Soi Kỹ!',
          focus: { target: [B - 0.2, 0.86, -0.4], yaw: 0, pitch: 7, dist: 4.0, fov: 41, up: 0.05 },
          do: [...[1, 2, 3, 4].map((i) => ['show', `dau${i}/co`]), ['walk', 'vet', [B - 0.45, 0.5], [B - 0.3, 4], 1.5], ['walk', 'com', [B + 1.05, 0.35], [B + 0.6, 3], 1.4], ['walk', 'cunkl', [B - 1.45, 0.45], [B - 1.0, 3], 1.4], ['delay', 900, ['pose', 'vet', 'cheer', [B - 0.3, 4], true]], ['delay', 3000, ['bay', 1500]], ['delay', 2400, ['pose', 'com', 'cheer', [B + 0.8, 3]]]] },
      ] },
    { id: 's3', title: 'Chiếc đuôi bánh lái', zone: 'c', light: 'golden',
      camera: { target: [C + 0.0, 1.20, -0.7], yaw: 0, pitch: 7, dist: 6.6, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 7, dist: 4.6, fov: 41 },
      startActors: { vet: { x: C - 2.2, z: 0.25, yaw: 15 }, doozie: { x: C - 1.35, z: 0.45, yaw: 15 }, com: { x: C + 1.45, z: 0.4, yaw: -20 }, dauchan: { x: C + 2.2, z: 0.05, yaw: -22 }, cunkl: { x: C + 2.95, z: 0.35, yaw: -30 } },
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ ơi, giúp tớ với! Lần này mình soi cả con, từ mũi tới chót đuôi. Quác quác, to lên nào!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.8, 2]], mo('bigbao'), ['turn', 'bigbao/root', [0, -16, 0], 0], ['turn', 'mam/dia', [0, -16, 0], 0], ['turn', 'bigbao/dau', [-4, -20, 0], 0], ...tho('bigbao'), ['delay', 900, ['loa', 2400, [C - 1.4, 3]]], ['delay', 2200, ['size', 'bigbao', 1, 1500, 0.05]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3300, ['fx', { at: 'mam', d: [0, 1.2, 0.3] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 0.8, 2]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 1.0, 2]]], ...chop('bigbao', 4600)] },
        { voice: 'dauchan', speaker: 'Chú Dấu Chân', text: 'Đây là mô hình nên mình ngắm gần thoải mái. Tay đua này có ba món nghề: vuốt bám đất, lưng dẻo và đuôi dài. Bé tìm đủ ba nhé!',
          focus: TO, do: [...dung(-16), ['turn', 'bigbao/dau', [-4, -20, 0], 0], ...tho('bigbao'), ['pose', 'dauchan', 'wave', [C + 1.7, 3]], ...chop('bigbao', 1800)],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm tìm ba món nghề', focus: TO, from: [C + 1.6, 0.6, -0.9], targets: [{ at: { at: 'bigbao/tA', d: [0.10, -0.18, 0.05] }, label: 'Vuốt bám đất' }, { at: { at: 'bigbao/nguc', d: [-0.1, 0.12, 0.1] }, label: 'Lưng dẻo' }, { at: 'bigbao/d5', label: 'Đuôi dài' }], doneText: '🎉 Đủ ba món nghề rồi!', onDone: chop('bigbao', 100) } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Lưng bạn ấy như chiếc lò xo: co lại rồi duỗi ra, mỗi sải dài tới bảy mét! Bé xoa qua xoa lại cho mô hình chạy thử nào!',
          focus: TO, do: [...dung(-16)],
          interactive: { type: 'swipe', hint: '👉 Xoa qua xoa lại cho báo chạy', at: { at: 'mam', d: [0.1, 0.85, 0.2] }, size: 230, need: 1100, focus: TO, during: [['sfx', 'step', 0.4]], duringMs: 420, drive: [['tempo', '', 0.75, 0.12]],
            steps: [{ at: 0.02, do: phi('bigbao', 1.3) }, { at: 0.5, hint: '💨 Co... rồi duỗi, nhanh nữa nào', do: [['emit', 'dust', { at: 'mam', d: [-0.6, 0.08, 0.2] }, { ms: 2600, rate: 7, area: [0.8, 0.05, 0.3] }]] }], doneText: '🐆 Lưng co duỗi, sải chân dài ghê!', onDone: [['fx', { at: 'mam', d: [0, 1.4, 0.4] }]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Khoan! Nhỡ cái đuôi cứ thõng một chỗ, chẳng làm gì cả thì sao? Bé bấm nút cho mô hình rẽ gấp, mình thử xem!',
          focus: CAO, do: [['tempo', 1, 0], ...dung(10), ...tu('bigbao', THONG, 300, false), ['walk', 'dauchan', [C + 2.2, 0.75], [C + 1.6, 3], 1.4]],
          interactive: { type: 'button', label: '🏁 Rẽ gấp, đuôi để yên', runningText: '😮 Ối ối, trượt rồi!', doneText: '😅 Trượt ra ngoài, may mà không đau!', ms: 5200, focus: CAO,
            do: [['sfx', 'whoosh', 0.6], ['turn', 'bigbao/root', [4, -20, 0], 600, [0, 10, 0]], ['turn', 'mam/dia', [0, -20, 0], 600, [0, 10, 0]], ...tu('bigbao', { vA: [0, 0, 24], vB: [0, 0, 10], hA: [0, 0, -22], hB: [0, 0, -8] }, 500, false),
              ['delay', 550, ['move', 'bigbao/root', [0.045, 0, -0.075], 900]], ['delay', 550, ['sfx', 'screech', 0.35]], ['delay', 500, ['emit', 'dust', { at: 'mam', d: [0.2, 0.1, -0.3] }, { ms: 1300, rate: 16, area: [0.9, 0.05, 0.4] }]],
              ['delay', 620, ['turn', 'bigbao/root', [-15, -30, 0], 420, [4, -20, 0]]], ['delay', 1060, ['turn', 'bigbao/root', [9, -36, 0], 380, [-15, -30, 0]]], ['delay', 1460, ['turn', 'bigbao/root', [0, -36, 0], 300, [9, -36, 0]]],
              ['delay', 1460, ['move', 'bigbao/than', [0, -0.088, 0], 360]], ...tu('bigbao', { vA: [-12, 0, 34], kA: [0, 0, 52], vB: [12, 0, 34], kB: [0, 0, 52], hA: [-10, 0, 66], gA: [0, 0, -106], cA: [0, 0, 106], hB: [10, 0, 66], gB: [0, 0, -106], cB: [0, 0, 106] }, 360, false).map((c) => ['delay', 1460, c]), ['delay', 1700, ['sfx', 'oops']], ...chop('bigbao', 2100), ...chop('bigbao', 2600),
              ...tu('bigbao', { vA: [0, 0, 0], kA: [0, 0, 0], vB: [0, 0, 0], kB: [0, 0, 0], hA: [0, 0, 0], gA: [0, 0, 0], cA: [0, 0, 0], hB: [0, 0, 0], gB: [0, 0, 0], cB: [0, 0, 0] }, 700, false).map((c) => ['delay', 3500, c]), ['delay', 3500, ['move', 'bigbao/than', [0, 0, 0], 700, [0, -0.088, 0]]], ['delay', 4200, ['move', 'bigbao/root', [0, 0, 0], 800, [0.045, 0, -0.075]]], ['delay', 4200, ['turn', 'bigbao/root', [0, 10, 0], 800, [0, -36, 0]]], ['delay', 4200, ['turn', 'mam/dia', [0, 10, 0], 800, [0, -20, 0]]]] } },
        { voice: 'dauchan', speaker: 'Chú Dấu Chân', text: 'Giờ cho đuôi làm việc nhé! Đuôi quất sang một bên thì thân xoay về bên kia, vừa rẽ gọn vừa khỏi ngã. Bé kéo để lái chiếc đuôi nào!',
          focus: CAO, do: [...dung(10), ...tu('bigbao', THONG, 0, false), ['pose', 'dauchan', 'pointAt', [C + 1.5, 2.2], true]],
          interactive: { type: 'slider', hint: '🐆 Kéo để quất chiếc đuôi', from: '⬇️', to: '↪️', focus: CAO, drive: [...Object.entries(CUA).map(([j, r]) => ['turn', `bigbao/${j}`, r, j === 'root' ? [0, 10, 0] : THONG[j] || [0, 0, 0]]), ['move', 'bigbao/root', [0, 0.012, 0]], ['turn', 'mam/dia', [0, -28, 0], [0, 10, 0]]],
            steps: [{ at: 0.35, hint: '🟠 Đuôi quất ra phía sau kìa', do: [['show', 'mui/duoi'], ['size', 'mui/duoi', 1, 400, 0.6], ['sfx', 'whoosh', 0.5]] }, { at: 0.7, hint: '🔵 Thân xoay về phía mình', do: [['show', 'mui/than'], ['size', 'mui/than', 1, 400, 0.6]] }], doneText: '↪️ Rẽ gọn ơ, không trượt chút nào!', onDone: [['show', 'mui/duoi'], ['show', 'mui/than'], ['fx', { at: 'mam', d: [0, 1.4, 0.4] }], ...chop('bigbao', 500)] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ra vậy! Chiếc đuôi giúp đổi hướng, giống như bánh lái ấy! Tớ nhìn mỗi cái đuôi mà chẳng nhìn nó làm gì. Đính chính, đính chính!',
          focus: { target: [C - 0.55, 1.06, -0.8], yaw: 0, pitch: 9, dist: 4.9, fov: 41, up: 0.05 },
          do: [...cuaxong, ['show', 'mui/duoi'], ['show', 'mui/than'], ['walk', 'dauchan', [C + 2.25, 0.1], [C + 1.6, 3], 1.4], ['walk', 'vet', [C - 1.85, 0.5], [C - 1.6, 4], 1.5], ['delay', 700, ['xu', 1200]], ['delay', 3000, ['loa', 2400, [C - 1.6, 4]]], ['delay', 2600, ['pose', 'doozie', 'clap', [C - 1.0, 3]]], ['delay', 2800, ['pose', 'com', 'clap', [C + 1.0, 3]]], ...chop('bigbao', 2000)] },
      ] },
    { id: 's4', title: 'Bản tin lúc chiều xuống', zone: 'a', light: 'dusk',
      camera: { target: [A - 1.0, 1.10, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A - 1.0, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A - 2.35, z: 0.15, yaw: -8 }, com: { x: A - 1.45, z: 0.35, yaw: -10 }, cunkl: { x: A - 0.6, z: 0.35, yaw: -14 }, dauchan: { x: A + 0.2, z: -0.55, yaw: -12 }, doozie: { x: A + 0.95, z: 0.15, yaw: -20 } },
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Mới liếc cái đuôi mà đã kể cả con báo thì vội quá! Bé cầm miếng lau, xóa sạch dòng tin này giúp tớ nhé!',
          do: [['pose', 'vet', 'pointAt', [A - 3.0, 0.9], true], ['delay', 900, ['pose', 'com', 'cheer', [A - 1.7, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin đã kiểm chứng lên bảng!', onDone: [['pose', 'vet', 'cheer', [A - 2.3, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Bản tin mới gần xong rồi, còn đúng một chỗ chưa ổn. Bé chạm vào đó rồi chọn lời khác cho đúng nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A - 1.8, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chỗ nào trong tin chưa đúng?', words: ['Báo gê-pa', 'có chiếc đuôi', 'vướng víu'], wrongPart: 2, options: ['chuyên quét bụi', 'giúp rẽ thật gọn'], answer: 1, wrong: '🤔 Nhớ lúc bé lái chiếc đuôi nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'dauchan', speaker: 'Chú Dấu Chân', text: 'Báo gê-pa ngoài hoang dã còn ít lắm. Nơi nào xe đông, ồn ào thì báo mẹ khó nuôi con. Vì thế các chú luôn đậu xa và ngắm lặng lẽ.',
          do: [['walk', 'dauchan', [A + 0.25, 0.0], [A + 0.1, 4], 1.2], ['walk', 'doozie', [A + 1.15, 0.3], [A + 0.6, 3], 1.2], ['delay', 900, ['pose', 'dauchan', 'holdShow', [A + 0.1, 4], true]], ['delay', 3400, ['pose', 'dauchan', 'wave', [A + 0.1, 4], true]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Tụi mình đâu có đuôi dài để lái. Đố bé: đang chạy ở sân rộng mà muốn rẽ thì làm sao cho khỏi ngã?',
          do: [['walk', 'cunkl', [A - 0.65, 0.55], [A - 0.6, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A - 0.6, 4], true]]],
          interactive: { type: 'pick', hint: '👟 Muốn rẽ thì làm gì trước?', options: ['Chạy chậm lại', 'Nhắm mắt chạy vù'], answer: 0, wrong: '🤔 Mình không có đuôi lái đâu, chọn lại nhé!', doneText: '👟 Chậm lại, rồi mới rẽ!', onDone: [['pose', 'cunkl', 'cheer', [A - 0.6, 4]], ['pose', 'vet', 'cheer', [A - 2.3, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Mặt Trời sắp ngủ rồi. Bé giải nốt hai câu đố để nhận Thẻ Siêu Lạ số mười nhé!',
          do: [['pose', 'com', 'cheer', [A - 1.4, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Khi rẽ gấp, chiếc đuôi báo gê-pa giúp gì?', options: ['Đổi hướng và giữ thăng bằng', 'Quét cỏ cho sạch', 'Gọi các bạn tới chơi'], answer: 0, praise: 'Đúng rồi! Đuôi quất bên này, thân rẽ bên kia.', hint: 'Nhớ hai mũi tên cam và xanh trên mâm xoay nhé!' },
            { q: 'Báo gê-pa chạy hết sức được bao lâu?', options: ['Cả ngày không nghỉ', 'Suốt một tuần', 'Một quãng ngắn rồi nghỉ'], answer: 2, praise: 'Chính xác! Chừng hai mươi giây rồi nghỉ lấy hơi.', hint: 'Nhớ lúc bạn báo nằm lim dim trên phiến đá nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Có thẻ số mười rồi! Ơ, ngoài khơi vừa nhắn về: giữa biển có một hòn đảo đang thở phì phì! Lên xe, mình ra biển thôi!',
          do: [['walk', 'vet', [A - 1.35, 0.55], [A - 1.1, 4], 2.2], ['walk', 'com', [A - 2.15, 0.3], [A - 1.6, 3], 1.5], ['delay', 1300, ['loa', 3200, [A - 1.1, 4]]], ['delay', 3600, ['pose', 'com', 'gasp', [A - 1.7, 3]]], ['delay', 3900, ['pose', 'doozie', 'gasp', [A + 0.6, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [1.2, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
