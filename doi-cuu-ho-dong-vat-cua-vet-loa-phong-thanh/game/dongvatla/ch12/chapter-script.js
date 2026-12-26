// Chương 12 · Hươu cao cổ (bảy đốt cổ, mỗi đốt rất dài). Nguồn: facts/ch12.md
// Ba khu trên một lối đi: a hồ nước buổi sớm và trạm mái tranh (x -12,5) · b tháp gỗ, cột vạch mét, ngọn keo (x 0) · c vườn ươm keo, sân cát tròn (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A + 3.1, 0.74, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const HUOU = { target: [B - 0.30, 1.44, -3.3], yaw: 0, pitch: 4, dist: 5.1, fov: 41, up: 0.03 };
const TO = { target: [C + 0.20, 1.16, -1.75], yaw: 0, pitch: 7, dist: 4.55, fov: 41, up: 0.02 };
const CO = { target: [C + 0.15, 1.12, -1.75], yaw: 0, pitch: 6, dist: 4.05, fov: 41, up: 0.02 };
const S6 = 6;   // cỡ bạn hươu ngoài đồng cỏ
// ── dáng của hươu: uống nước (dạng hai chân trước, cúi cổ) · thảnh thơi · vươn lên ngọn cây
const DANG = {
  uong: { than: [0, 0, -11], co1: [0, 0, -72], co2: [0, 0, -38], co3: [0, 0, -12], co4: [0, 0, -2], dau: [0, 0, 40], chanTA: [-27, 0, 11], chanTB: [27, 0, 11], chanSA: [0, 0, 11], chanSB: [0, 0, 11] },
  thong: { than: [0, 0, 0], co1: [0, 0, -26], co2: [0, 0, -6], co3: [0, 0, -4], co4: [0, 0, 0], dau: [0, 0, 8] },
  thang: { than: [0, 0, 0], co1: [0, 0, 0], co2: [0, 0, 0], co3: [0, 0, 0], co4: [0, 0, 0], dau: [0, 0, 0], chanTA: [0, 0, 0], chanTB: [0, 0, 0], chanSA: [0, 0, 0], chanSB: [0, 0, 0] },
  vuon: { co1: [0, 0, 6], co2: [0, 0, 5], co3: [0, 0, 3], co4: [0, 0, 2], dau: [0, 0, 16] },
};
const dang = (k, d, ms) => Object.entries(DANG[d]).map(([j, r]) => ['turn', `${k}/${j}`, r, ms]);
const song = (k) => [['flap', `${k}/taiA`, 'y', 16, 0.55], ['flap', `${k}/taiB`, 'y', -16, 0.55, 0.2], ['flap', `${k}/duoi`, 'x', 13, 0.5]];   // tai và đuôi phe phẩy
const buoc = (k, a, hz = 0.62) => [['flap', `${k}/chanTA`, 'z', a, hz], ['flap', `${k}/chanSA`, 'z', a, hz, 0.04], ['flap', `${k}/chanTB`, 'z', a, hz, 0.5], ['flap', `${k}/chanSB`, 'z', a, hz, 0.54], ['flap', `${k}/goiTA`, 'z', a * 0.5, hz, 0.75], ['flap', `${k}/goiSA`, 'z', a * 0.5, hz, 0.79], ['flap', `${k}/goiTB`, 'z', a * 0.5, hz, 0.25], ['flap', `${k}/goiSB`, 'z', a * 0.5, hz, 0.29], ['bob', `${k}/than`, a ? [0, 0.0025, 0] : null, hz * 2]];   // hai chân cùng bên bước cùng nhau
const vanAn = (k, ph) => [['flap', `${k}/co`, 'z', 7, 0.25, ph], ['flap', `${k}/duoi`, 'x', 18, 0.7, ph], ['turn', `${k}/co`, [0, 0, -52], 0], ['turn', `${k}/dau`, [0, 0, 14], 0]];   // ngựa vằn gặm cỏ
// ── mô hình khổng lồ: bảy đốt từ chân cổ (7) lên đầu (1), dài theo số đo xương thật
const TEN = [7, 6, 5, 4, 3, 2, 1], LK = [0.0346, 0.0448, 0.0491, 0.0491, 0.0505, 0.0476, 0.0245], D = [0.2331, 0.9724], NGAN = 0.42;
const G = 4.6, HX = C - 0.42, NX = C + 1.0;
const tatVang = TEN.flatMap((k) => [['size', `cocao/vang${k}`, 0.001, 0], ['size', `nguoi/vang${k}`, 0.001, 0]]);
const batVang = TEN.flatMap((k) => [['size', `cocao/vang${k}`, 1, 0], ['size', `nguoi/vang${k}`, 1, 0]]);
const duXuong = [7, 6, 5, 4].flatMap((k) => [['size', `cocao/dot${k}`, 1, 0], ['hide', `dot${k}`]]);
const keoCo = TEN.flatMap((k, i) => [
  ['size', `cocao/dot${k}`, [1, 1, 1], [1, NGAN, 1]], ['size', `cocao/vang${k}`, [1, 1, 1], [1, NGAN, 1]],
  ['move', i < 6 ? `cocao/co${k - 1}` : 'cocao/dau', [0, 0, 0], [-(1 - NGAN) * LK[i] * D[0], -(1 - NGAN) * LK[i] * D[1], 0]]]);
const chop = (ms) => [['delay', ms, ['size', 'cocao/miA', 1, 90]], ['delay', ms, ['size', 'cocao/miB', 1, 90]], ['delay', ms + 230, ['size', 'cocao/miA', 0.001, 120]], ['delay', ms + 230, ['size', 'cocao/miB', 0.001, 120]]];   // chớp mắt
const dem = (k) => ({ at: { at: `cocao/dot${k}`, d: [0.03, LK[7 - k] * G / 2, 0.1] }, size: 60, do: [['size', `cocao/vang${k}`, 1, 160, 0.6], ['size', `nguoi/vang${k}`, 1, 160, 0.6], ['sfx', 'ding', 0.5], ['emit', 'star', { at: `cocao/dot${k}`, d: [0, 0.1, 0.12] }, { n: 3 }], ['emit', 'star', { at: `nguoi/dot${k}`, d: [0, 0, 0.1] }, { n: 2 }]] });
const xep = (k) => ({ prop: `dot${k}`, to: `cocao/dot${k}`, rot: [0, -14, 0], size: 76, grab: [0, 0.03, 0], do: [['size', `cocao/dot${k}`, 1, 0], ['hide', `dot${k}`], ['sfx', 'click'], ['emit', 'star', { at: `cocao/dot${k}`, d: [0, 0.1, 0.12] }, { n: 4 }]] });
const dot = (i) => ({ zone: 'c', at: [C + 0.36 + i * 0.36, 0.715, -2.45], rot: [0, 0, -76.5], scale: G });
export const CHAPTER_SCRIPT = {
  n: 12, id: 'dongvatla-ch12', v: 1, icon: '🦒', title: 'Hươu cao cổ chỉ có bảy đốt sống cổ',
  lesson: 'Cổ hươu cao cổ có bảy đốt, bằng cổ bé. Cổ dài vì đốt nào cũng rất dài. Đếm kỹ rồi hãy kể nhé!',
  cast: [['caykeo', 'Bác Cây Keo', 1.16]],
  props: {
    huou: { zone: 'a', scale: S6, at: [A - 1.55, 0, -5.3], rot: [0, -24, 0] },
    van1: { zone: 'a', model: 'nguavan', scale: 3.7, at: [A - 0.55, 0.0, -8.6], rot: [0, 12, 0] },
    van2: { zone: 'a', model: 'nguavan', scale: 3.4, at: [A + 0.75, 0.0, -8.9], rot: [0, 168, 0] },
    huoub: { zone: 'b', model: 'huou', scale: S6, at: [B - 5.2, 0, -4.0], hidden: true },
    cot: { zone: 'b', at: 'cot' },
    nhanh: { zone: 'b', at: [B + 1.58, 2.50, -3.32], scale: 1.0 },
    van3: { zone: 'b', model: 'nguavan', scale: 3.5, at: [B + 1.05, 0.05, -7.0], rot: [0, 14, 0] },
    van4: { zone: 'b', model: 'nguavan', scale: 3.2, at: [B - 0.35, 0.05, -7.6], rot: [0, 190, 0] },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    cocao: { zone: 'c', scale: G, at: [HX, 0.056, -1.95], rot: [0, -14, 0], hidden: true },
    nguoi: { zone: 'c', scale: 4.82, at: [NX, 0.13, -1.75], hidden: true },
    nguoibe: { zone: 'c', model: 'nguoi', scale: 0.69, at: [C + 0.34, 0.665, -2.40], hidden: true },
    thuoc: { zone: 'c', scale: 1.0, at: [C - 0.05, 0.98, -1.55], rot: [0, 0, -13], hidden: true },
    so7: { zone: 'c', at: [C + 0.60, 2.0, -2.3], hidden: true },
    dot7: dot(0), dot6: dot(1), dot5: dot(2), dot4: dot(3),
  },
  flocks: [{ model: 'chim', at: [A + 1, 4.6, -15], r: [9, 0.6, 2], n: 7, v: 0.6, s: 1.5, kind: 'fly' }, { model: 'chim', at: [B + 2, 5.0, -15], r: [9, 0.5, 2], n: 6, v: 0.6, s: 1.5, kind: 'fly', ph: 2 }],
  dress: [],
  butterflies: [['Vang', A - 1.9, 0.9, -0.2, 0.55, 0.8], ['Xanh', B + 2.7, 0.9, -1.2, 0.55, 0.8], ['Hong', C - 3.1, 0.95, -0.9, 0.55, 0.8]],
  moods: { dawn: { tint: [0.98, 0.97, 1.03], sky: ['#4a9ade', '#6fb2e6', '#93c8ec', '#b9d9ee', '#ffdcbc'], fog: '#e4e2e8' } },
  scenes: [
    { id: 's1', title: 'Cái đầu cao hơn mái nhà', zone: 'a', light: 'dawn',
      camera: { target: [A + 0.45, 1.14, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.3, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A - 0.75, z: 0.35, yaw: 14 }, com: { x: A + 1.0, z: 0.05, yaw: -12 }, doozie: { x: A + 1.8, z: 0.2, yaw: -18 }, cunkl: { x: A - 1.6, z: 0.15, yaw: 24 }, caykeo: { x: A + 2.6, z: -0.7, yaw: -22 } },
      setup: [...song('huou'), ['size', 'huou/luoi', [0.6, 1, 1], 0], ...dang('huou', 'uong', 0), ['move', 'huou/than', [0, -0.011, 0], 0], ...vanAn('van1', 0), ...vanAn('van2', 0.4), ['emit', 'motes', [A, 1.0, -3.6], { loop: true, rate: 3, area: [3, 0.6, 0.8] }]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Mặt Trời vừa ló, Xe Tin Nóng dừng bên hồ nước giữa đồng cỏ cây keo ở Tan-da-ni-a, châu Phi. Bác Cây Keo chăm vườn quốc gia đã đứng đợi.',
          do: [['pose', 'caykeo', 'wave', [A + 1.8, 3]], ['delay', 1300, ['pose', 'com', 'wave', [A + 1.4, 2]]], ['delay', 1900, ['pose', 'doozie', 'wave', [A + 2.0, 2]]], ['delay', 2500, ['bay', 1300]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, khẽ thôi! Bên bờ hồ có bạn hươu cao cổ. Bạn ấy phải dạng hai chân trước mới cúi xuống uống nước được.',
          focus: { target: [A - 0.55, 1.0, -0.9], yaw: 0, pitch: 5, dist: 5.0, fov: 41, up: 0.07 },
          do: [['walk', 'cunkl', [A - 2.0, 0.2], [A - 1.4, 3], 1.5], ['walk', 'vet', [A + 0.35, 0.35], [A - 0.2, 2.5], 1.5], ['delay', 900, ['pose', 'cunkl', 'pointAt', [A - 1.3, 1.6], true]], ['delay', 1300, ['sfx', 'sip', 0.5]], ['delay', 2600, ['sfx', 'sip', 0.5]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ơ, bạn ấy ngẩng lên kìa! Lên nữa, lên nữa... Cái đầu còn cao hơn cả mái trạm nữa!',
          focus: { target: [A + 0.05, 1.2, -0.7], yaw: 0, pitch: 4, dist: 5.4, fov: 41, up: 0.05 },
          do: [['walk', 'doozie', [A + 0.95, 0.35], [A + 0.6, 3], 1.5], ['walk', 'com', [A + 1.75, 0.1], [A + 1.0, 3], 1.4], ['delay', 500, ['sfx', 'whistle2', 0.4]], ['move', 'huou/than', [0, 0, 0], 2600, [0, -0.011, 0]], ...dang('huou', 'thang', 2600), ['delay', 1200, ['pose', 'doozie', 'pointAt', [A + 0.2, 1.8], true]], ['delay', 2200, ['pose', 'vet', 'gasp', [A + 0.1, 3]]], ['delay', 2400, ['pose', 'com', 'gasp', [A + 1.1, 3]]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Để tớ nhìn kỹ đã nào... Xong! Tin nóng đây! Cổ dài ngoằng thế kia thì phải có đúng một trăm đốt!',
          focus: BANG,
          do: [['walk', 'vet', [A + 2.62, 0.05], [A + 2.9, 3], 2.6], ['walk', 'caykeo', [A + 1.75, -0.8], [A + 2.3, 2], 1.3], ['walk', 'cunkl', [A + 0.4, 0.3], [A + 2.0, 3], 2.2], ['walk', 'doozie', [A - 0.55, 0.3], [A + 1.6, 3], 1.6], ['walk', 'com', [A + 0.2, 0.0], [A + 1.6, 3], 1.6], ['delay', 1700, ['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 2.7, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, một trăm cơ à? Cậu đếm được mấy đốt rồi mà chắc thế? Chuyện này mình nên hỏi người biết rõ.',
          do: [['walk', 'cunkl', [A + 1.62, 0.5], [A + 1.9, 4], 1.7], ['walk', 'caykeo', [A + 0.75, -0.55], [A + 1.4, 3], 1.4], ['walk', 'vet', [A + 2.5, 0.42], [A + 2.3, 4], 1.4], ['delay', 1000, ['pose', 'cunkl', 'pointAt', [A + 2.2, 2.4], true]], ['delay', 2300, ['xu', 1700]], ['delay', 2400, ['sfx', 'oops']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Bác Cây Keo ơi, bác biết chỗ nào ngắm bạn ấy ăn sáng không ạ? Tụi cháu muốn xem cái cổ làm việc!',
          do: [['walk', 'com', [A + 0.05, 0.4], [A + 0.4, 3], 1.5], ['walk', 'doozie', [A - 0.75, 0.25], [A + 0.2, 3], 1.2], ['delay', 900, ['pose', 'com', 'cheer', [A + 0.4, 3], true]], ['delay', 2400, ['pose', 'caykeo', 'wave', [A + 0.6, 3]]]] },
      ] },
    { id: 's2', title: 'Bữa sáng trên ngọn keo', zone: 'b', light: 'day',
      camera: { target: [B + 0.0, 1.22, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [B - 0.1, 0.92, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { caykeo: { x: B - 2.45, z: 0.0, yaw: 25 }, vet: { x: B - 1.6, z: 0.45, yaw: 18 }, doozie: { x: B + 1.35, z: 0.2, yaw: -20 }, com: { x: B + 2.05, z: 0.1, yaw: -28 }, cunkl: { x: B + 0.65, z: 0.5, yaw: -12 } },
      setup: [['show', 'huoub'], ...song('huoub'), ['size', 'huoub/luoi', [0.6, 1, 1], 0], ...vanAn('van3', 0.2), ...vanAn('van4', 0.7)],
      beats: [
        { voice: 'caykeo', speaker: 'Bác Cây Keo', text: 'Chỗ này này! Mình đứng sau dây, cạnh tháp gỗ. Không lại gần chân bạn ấy, cũng không đưa lá cho ăn, các cháu nhé.',
          do: [['pose', 'caykeo', 'wave', [B - 1.9, 3], true], ...buoc('huoub', 15), ['path', 'huoub', [[B - 5.2, 0, -4.0], [B - 4.0, 0, -4.05], [B - 2.6, 0, -3.95]], 6200, { pitch: 0 }], ['delay', 2400, ['pose', 'com', 'gasp', [B + 0.8, 3]]], ['delay', 3000, ['pose', 'cunkl', 'wave', [B + 0.5, 3]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Nhìn chân bạn ấy kìa! Hai chân bên này bước cùng nhau, rồi mới tới hai chân bên kia. Lắc lư như chèo thuyền!',
          focus: { target: [B - 0.45, 1.15, -1.0], yaw: 0, pitch: 5, dist: 5.5, fov: 41, up: 0.03 },
          do: [['walk', 'vet', [B - 2.35, 0.6], [B - 1.4, 3], 1.4], ['walk', 'caykeo', [B - 3.1, 0.1], [B - 2, 3], 1.2], ...buoc('huoub', 15), ['path', 'huoub', [[B - 2.6, 0, -3.95], [B - 1.6, 0, -3.65], [B - 0.62, 0, -3.35]], 4600, { pitch: 0 }], ...buoc('huoub', 0).map((c) => ['delay', 4600, c]), ['delay', 700, ['pose', 'doozie', 'pointAt', [B + 0.7, 2.0], true]], ['delay', 2400, ['pose', 'com', 'gasp', [B + 1.4, 3]]]] },
        { voice: 'caykeo', speaker: 'Bác Cây Keo', text: 'Cột sơn kia, mỗi vạch vàng là một mét. Bé chạm từng vạch từ dưới lên, xem bạn hươu cao tới đâu nào!',
          focus: HUOU, do: [...buoc('huoub', 0), ['put', 'huoub', [B - 0.62, 0, -3.35], [0, 0, 0], 0], ['pose', 'caykeo', 'wave', [B - 2, 3]]],
          interactive: { type: 'tap', seq: true, hint: '📏 Chạm từng vạch, từ dưới lên', focus: HUOU, targets: [1, 2, 3, 4].map((k) => ({ at: { at: `cot/v${k}`, d: [0.1, 0, 0] }, size: 64, do: [['size', `cot/v${k}`, 1.7, 260], ['sfx', 'ding', 0.5], ['emit', 'star', { at: `cot/v${k}`, d: [0.1, 0, 0.1] }, { n: 4 }]] })), doneText: '📏 Bốn mét mà vẫn chưa tới đỉnh đầu!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Món ngon ở tít trên cao, giữa toàn gai dài. Bé kéo thanh cho bạn ấy vươn cổ, thè lưỡi cuốn lá nhé!',
          focus: { ...HUOU, target: [B + 1.25, 1.92, -3.3], dist: 3.4, up: 0.0 }, do: [...buoc('huoub', 0), ['tempo', 1, 0], ...buoc('huoub', 14, 0.8), ['path', 'huoub', [[B - 0.62, 0, -3.35], [B + 0.0, 0, -3.35], [B + 0.55, 0, -3.35]], 1900, { pitch: 0 }], ...buoc('huoub', 0).map((c) => ['delay', 1900, c]), ...dang('huoub', 'thong', 900)],
          interactive: { type: 'slider', hint: '🌿 Kéo cho hươu vươn cổ lên', from: '🌱', to: '🌿', focus: { ...HUOU, target: [B + 1.25, 1.92, -3.3], dist: 3.4, up: 0.0 },
            drive: [...['co1', 'co2', 'co3', 'co4', 'dau'].map((j) => ['turn', `huoub/${j}`, DANG.vuon[j], DANG.thong[j]]), ['size', 'huoub/luoi', [2.3, 1, 1], [0.6, 1, 1]], ['turn', 'huoub/ham', [0, 0, -13], [0, 0, 0]]],
            steps: [{ at: 0.55, hint: '👅 Sắp tới rồi, thè lưỡi ra nào' }], doneText: '😋 Cuốn được lá non rồi!',
            onDone: [['size', 'nhanh/la1', 0.001, 420], ['emit', 'leaves', { at: 'nhanh', d: [0, 0.02, 0.05] }, { n: 5 }], ['sfx', 'pop'], ['delay', 420, ['size', 'huoub/luoi', [0.6, 1, 1], 300]], ['delay', 500, ['flap', 'huoub/ham', 'z', 6, 1.6]]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Cái lưỡi sẫm màu dài gần nửa mét, lách qua gai khéo ghê! Cổ thì uốn mềm thế kia... Chẳng lẽ không phải một trăm đốt? Phải soi mới được!',
          focus: { target: [B + 0.2, 1.22, -0.7], yaw: 0, pitch: 5, dist: 5.7, fov: 41, up: 0.05 },
          do: [['size', 'nhanh/la1', 0.001, 0], ['size', 'huoub/luoi', [0.6, 1, 1], 0], ['flap', 'huoub/ham', 'z', 6, 1.6], ['walk', 'vet', [B - 0.95, 0.5], [B - 0.6, 4], 1.8], ['walk', 'cunkl', [B + 0.0, 0.55], [B - 0.4, 3], 1.4], ['delay', 1200, ['pose', 'vet', 'cheer', [B - 0.6, 4], true]], ['delay', 3200, ['pose', 'vet', 'inspectGlasses', [B - 0.5, 4], true]], ['delay', 3600, ['pose', 'cunkl', 'cheer', [B, 3]]]] },
      ] },
    { id: 's3', title: 'Bảy đốt bên bảy đốt', zone: 'c', light: 'day',
      camera: { target: [C + 0.0, 1.24, -0.6], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.05, z: 0.35, yaw: 18 }, caykeo: { x: C + 2.3, z: -0.8, yaw: -25 }, com: { x: C + 3.0, z: 0.35, yaw: -28 }, doozie: { x: C - 1.3, z: 0.6, yaw: 15 }, cunkl: { x: C - 2.95, z: 0.45, yaw: 25 } },
      setup: [...tatVang, ...[7, 6, 5, 4].map((k) => ['size', `cocao/dot${k}`, 0.001, 0]), ['size', 'cocao/miA', 0.001, 0], ['size', 'cocao/miB', 0.001, 0], ['size', 'cocao/luoi', [0.55, 1, 1], 0], ['flap', 'cocao/taiA', 'y', 14, 0.5], ['flap', 'cocao/taiB', 'y', -14, 0.5, 0.2], ['flap', 'cocao/ham', 'z', 3.5, 0.9], ['flap', 'cocao/dau', 'z', 3, 0.22], ...TEN.map((k) => ['size', `nguoibe/vang${k}`, 0.001, 0])],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ, vào việc thôi! Quác quác, to lên, to lên nào, để tớ đếm cho đủ một trăm!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.6, 3]], ['delay', 900, ['loa', 2400, [C - 1.3, 4]]], ['delay', 2200, ['size', 'cocao', 1, 1500, 0.05]], ['delay', 2190, ['show', 'cocao']], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3300, ['fx', { at: 'be', d: [0, 1.4, 0.4] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 0.8, 3]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 1.2, 3]]], ...chop(4600)] },
        { voice: 'caykeo', speaker: 'Bác Cây Keo', text: 'Mô hình có cửa sổ để nhìn vào trong cổ. Bé xếp giúp bác bốn đốt xương gỗ còn thiếu, từ chân cổ lên nhé!',
          focus: TO, do: [['show', 'cocao'], ['size', 'cocao', 1, 0], ...chop(1500)],
          interactive: { type: 'drag', seq: true, hint: '🦴 Kéo từng đốt vào cổ hươu', focus: TO, items: [7, 6, 5, 4].map(xep), doneText: '🦴 Khít rồi! Giờ đếm nhé!', onDone: [...chop(300)] } },
        { voice: 'com', speaker: 'Cốm', text: 'Bên cạnh là cổ người, đã phóng to gấp bảy lần. Bé chạm từng đốt cổ hươu từ trên xuống, hai bên cùng sáng nhé!',
          focus: CO, do: [...duXuong, ['show', 'nguoi'], ['size', 'nguoi', 1, 700, 0.05], ['sfx', 'pop']],
          interactive: { type: 'tap', seq: true, settleMs: 900, hint: '☝️ Chạm từng đốt và đếm to', focus: CO, targets: [1, 2, 3, 4, 5, 6, 7].map(dem), doneText: '🦒 Bảy đốt! 🧒 Cũng bảy đốt!', onDone: [['show', 'so7'], ['size', 'so7', 1, 500, 0.1], ['fx', { at: 'be', d: [0.5, 1.9, 0.3] }]] } },
        { voice: 'caykeo', speaker: 'Bác Cây Keo', text: 'Bảy với bảy! Gần như thú nào cũng có bảy đốt cổ. Bé đặt nhẹ tay sau gáy mình xem, bảy đốt của bé nằm trong đó đấy.',
          focus: { target: [C + 0.45, 1.14, -0.8], yaw: 0, pitch: 6, dist: 5.7, fov: 41, up: 0.05 },
          do: [...duXuong, ...batVang, ['show', 'nguoi'], ['show', 'so7'], ['delay', 1000, ['pose', 'caykeo', 'pointAt', [C + 1.7, 2.2], true]], ...chop(2200)] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Thế cổ dài nhờ đâu nhỉ? Bé kéo thanh trên mô hình xem nhé. Hươu thật thì không tự kéo dài cổ ra được đâu!',
          focus: TO, do: [...duXuong, ...batVang, ['show', 'nguoi'], ['show', 'so7'], ['sfx', 'whoosh', 0.4]],
          interactive: { type: 'slider', hint: '🦒 Kéo cho cổ dài ra', from: '🦌', to: '🦒', focus: TO, drive: keoCo, steps: [{ at: 0.3, hint: '🔢 Đếm lại xem, vẫn bảy đốt', do: [['size', 'so7', 1, 400, 1.35], ['sfx', 'ding', 0.4]] }, { at: 0.7, hint: '📏 Mỗi đốt dài ra kìa', do: [['size', 'so7', 1, 400, 1.35], ['sfx', 'ding', 0.4]] }], doneText: '🦒 Vẫn bảy, mà đốt nào cũng dài!', onDone: [...chop(300)] } },
        { voice: 'caykeo', speaker: 'Bác Cây Keo', text: 'Một đốt giữa cổ hươu dài hơn cây thước ba mươi xăng-ti-mét. Còn cổ người mà để đúng cỡ, đứng cạnh chỉ bé xíu thế này thôi!',
          focus: { target: [C + 0.0, 0.84, -1.5], yaw: 0, pitch: 6, dist: 2.7, fov: 41, up: 0.06 },
          do: [...tatVang, ['show', 'cocao'], ['hide', 'so7'], ['size', 'cocao/vang4', 1, 0], ['delay', 500, ['show', 'thuoc']], ['delay', 510, ['size', 'thuoc', 1, 500, 0.1]], ['delay', 900, ['sfx', 'pop']], ['size', 'nguoi', 0.05, 900, 1], ['delay', 900, ['hide', 'nguoi']], ['delay', 1300, ['show', 'nguoibe']], ['delay', 1310, ['size', 'nguoibe', 1, 600, 0.1]], ['delay', 1300, ['fx', { at: 'nguoibe', d: [0, 0.2, 0.1] }]], ...chop(4200)] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Đính chính, đính chính! Tớ đếm lố mất chín mươi ba đốt! Cổ dài là vì đốt nào cũng dài, chứ đâu phải vì nhiều đốt.',
          focus: { target: [C - 0.75, 1.10, -0.7], yaw: 0, pitch: 6, dist: 5.2, fov: 41, up: 0.08 },
          do: [['hide', 'thuoc'], ['show', 'nguoibe'], ['face', 'vet', [C - 1.7, 4]], ['face', 'doozie', [C - 0.9, 4]], ['delay', 700, ['xu', 1200]], ['delay', 2200, ['loa', 2400, [C - 1.4, 4]]], ['delay', 2600, ['pose', 'doozie', 'clap', [C - 0.7, 4]]], ['show', 'so7'], ['delay', 2800, ['pose', 'com', 'clap', [C + 2.2, 4]]], ...chop(3000)] },
      ] },
    { id: 's4', title: 'Bản tin bảy đốt', zone: 'a', light: 'golden',
      camera: { target: [A + 1.35, 1.12, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 1.6, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.55, z: 0.2, yaw: 10 }, com: { x: A + 1.7, z: 0.0, yaw: 12 }, cunkl: { x: A + 0.95, z: 0.45, yaw: 16 }, doozie: { x: A + 0.05, z: 0.25, yaw: 22 }, caykeo: { x: A - 0.75, z: -0.1, yaw: 24 } },
      setup: [['hide', 'huoub'], ...song('huou'), ['size', 'huou/luoi', [0.6, 1, 1], 0], ...dang('huou', 'thong', 0), ...vanAn('van1', 0), ...vanAn('van2', 0.4)],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tớ viết nhanh thì tớ cũng phải sửa cho nhanh! Bé lau giúp tớ dòng tin vội vàng trên bảng với nào!',
          do: [['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true], ['delay', 800, ['pose', 'com', 'cheer', [A + 2.0, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Bản tin đã đếm kỹ đây!', onDone: [['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít cũng cần sửa nữa. Bé tìm chỗ đếm lố, rồi chọn con số đúng thay vào nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A + 2.0, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Hươu cao cổ', 'có cổ gồm', 'một trăm đốt'], wrongPart: 2, options: ['mười hai đốt', 'bảy đốt thật dài'], answer: 1, wrong: '🤔 Nhớ hai cột cổ đứng cạnh nhau nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'caykeo', speaker: 'Bác Cây Keo', text: 'Hươu cao cổ cần đồng cỏ rộng và thật nhiều cây keo. Nên bác ươm cây con, rồi trồng thêm cho cả đàn có lá ăn.',
          do: [['walk', 'caykeo', [A + 0.0, -0.3], [A + 0.3, 3], 1.4], ['walk', 'doozie', [A - 0.85, 0.35], [A, 3], 1.4], ['delay', 1200, ['pose', 'caykeo', 'wave', [A + 0.3, 3], true]], ['delay', 2600, ['pose', 'doozie', 'cheer', [A - 0.4, 3]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Cổ bé cũng có bảy đốt như bạn hươu. Đố bé: ngồi học thế nào thì cổ đỡ mỏi?',
          do: [['walk', 'cunkl', [A + 1.0, 0.6], [A + 1.1, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A + 1.1, 4], true]]],
          interactive: { type: 'pick', hint: '🪑 Ngồi thế nào cho cổ đỡ mỏi?', options: ['Ngồi ngay ngắn', 'Gục sát xuống bàn'], answer: 0, wrong: '🤔 Gục mãi thì cổ mỏi lắm, chọn lại nhé!', doneText: '🪑 Ngồi ngay ngắn, cổ khỏe re!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.1, 4]], ['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Thẻ Siêu Lạ số mười hai đang chờ. Bé trả lời hai câu đố này nhé!',
          do: [['pose', 'com', 'cheer', [A + 1.8, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Cổ hươu cao cổ có mấy đốt?', options: ['Bảy đốt, giống cổ người', 'Một trăm đốt', 'Hai đốt thôi'], answer: 0, praise: 'Đúng rồi! Bảy đốt, bằng cổ bé.', hint: 'Nhớ lúc mình chạm và đếm từng đốt nhé!' },
            { q: 'Vì sao cổ hươu cao cổ dài thế?', options: ['Có thật nhiều đốt', 'Vì hay ngủ treo mình', 'Đốt nào cũng rất dài'], answer: 2, praise: 'Chính xác! Mỗi đốt dài cỡ cây thước.', hint: 'Nhớ lúc kéo thanh cho cổ dài ra nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Có thẻ số mười hai rồi! Nghe đồn bên Úc có bạn ngủ tới hai mươi tiếng một ngày. Ai mà ngủ kỹ thế nhỉ? Lên xe!',
          do: [['walk', 'vet', [A + 0.35, 0.62], [A + 0.5, 4], 2.4], ['walk', 'cunkl', [A + 1.15, 0.45], [A + 0.9, 4], 1.2], ['delay', 1500, ['loa', 3000, [A + 0.5, 4]]], ['delay', 3600, ['pose', 'doozie', 'gasp', [A - 0.4, 3]]], ['delay', 3900, ['emit', 'zzz', { at: 'vet', d: [0.2, 1.1, 0] }, { n: 5 }]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
