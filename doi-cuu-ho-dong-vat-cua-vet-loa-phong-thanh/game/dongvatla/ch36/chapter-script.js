// Chương 36 · Đại hội kiểm lâm nhí ở bán đảo Sơn Trà: Vẹt tự dừng, nhìn kỹ, hỏi, rồi phát bản tin đúng ngay lần phát đầu tiên; thẻ số 36 chính là bé. Nguồn: facts/ch36.md
// Ba khu trên một lối đi: a quảng trường bên biển, sân khấu, loa khổng lồ (x -12,5) · b bìa rừng, đàn voọc trên cành cao (x 0) · c vòm ba mươi sáu thẻ (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const CAY = (dist, x = 0.55, y = 2.42) => ({ target: [B + x, y, -3.9], yaw: 0, pitch: -3, dist, fov: 41, up: 0.02 });
const VOM = { target: [C, 1.26, -1.95], yaw: 0, pitch: 3, dist: 4.5, fov: 41, up: 0.0 };
const GUONG = { target: [C, 1.10, -1.95], yaw: 0, pitch: 3, dist: 2.9, fov: 41, up: 0.05 };
const GIA = { target: [A - 0.77, 1.17, -2.55], yaw: 0, pitch: 4, dist: 2.35, fov: 41, up: 0.02 };
const LOA = { target: [A + 1.32, 1.02, -2.1], yaw: 0, pitch: 4, dist: 3.4, fov: 41, up: 0.04 };
const MIENG = [A + 1.9, 1.10, -1.75];                       // miệng loa khổng lồ
const O = 0.28;                                             // mặt cành trong mô hình voọc nằm ở y = 0,28
const vooc = (cho, s, yaw) => ({ zone: 'b', model: 'vooc', scale: s, at: { at: cho, d: [0, -O * s - 0.01, -0.04] }, rot: [0, yaw, 0] });
const V = ['v1', 'v2', 'v3', 'v4'];
const song = (k, i, an) => [['size', `${k}/miA`, 0.001, 0], ['size', `${k}/miB`, 0.001, 0], ...(an ? [] : [['size', `${k}/la`, 0.004, 0]]),
  ['flap', `${k}/duoi1`, 'x', 5, 0.19 + i * 0.03, i * 0.3], ['flap', `${k}/duoi2`, 'x', 7, 0.19 + i * 0.03, i * 0.3 + 0.2], ['flap', `${k}/dau`, 'y', 9, 0.13 + i * 0.02, i * 0.27],
  ...(an ? [['turn', `${k}/tayA`, [0, 0, 24], 0], ['turn', `${k}/khuyuA`, [0, -18, 34], 0], ['flap', `${k}/khuyuA`, 'z', 9, 0.55]] : [])];   // mắt mở, đuôi đưa, đầu ngó; bạn cầm lá thì đưa lá lên miệng
const the = (i) => { const r = i < 11 ? 0 : 1 + Math.floor((i - 11) / 8), k = i < 11 ? i : (i - 11) % 8, c = i < 11 || k < 4 ? k : k + 3, x = (c - 5) * 0.345; return [C + x, 0.36 + (3 - r) * 0.44 + 0.22 + 0.16 * (1 - (x / 1.9) ** 2), -2.0]; };   // chỗ của thẻ thứ i + 1 trên vòm
const CUM = [['n1', -1.55], ['n2', -0.86], ['n3', 0], ['n4', 0.86], ['n5', 1.55]];
const sang = (k, ms = 500) => ['glow', `the/${k}`, 0.62, ms, 0, '#fff2d8'];
const HUA = [1, 2, 3, 4, 5], MAU = ['#ffd45a', '#ff9c6c', '#8cdcf4', '#ffe08a', '#c8a0f4'], den = (k, ms = 400) => ['glow', `loato/d${k}`, 1, ms, 0, MAU[k - 1]];
const treo = (k) => ({ prop: `hua${k}`, to: `moc${k}`, rot: [0, 0, 0], size: 84, do: [den(k), ['sfx', 'ding', 0.5], ['emit', 'star', { at: `moc${k}`, d: [0, 0, 0.1] }, { n: 6 }]] });
const DOM = (x) => ['emit', 'firefly', [x, 1.0, -1.2], { loop: true, rate: 2, area: [4.2, 0.7, 0.9] }];
const vay = (t, ...ids) => ids.map(([id, x], i) => ['delay', t + i * 260, ['pose', id, 'wave', [x, 4]]]);
export const CHAPTER_SCRIPT = {
  n: 36, id: 'dongvatla-ch36', v: 1, icon: '🏅', title: 'Đại hội kiểm lâm nhí',
  lesson: 'Nghe tin lạ: nhìn lại, hỏi thêm, sai thì sửa ngay. Bé biết đặt câu hỏi, biết sửa sai và kể lại điều đúng cho nhau.',
  cast: [['kiemlamthu', 'Cô Kiểm Lâm Thu', 1.14], ['vuonsan', 'Anh Vườn San Hô', 1.13], ['dongang', 'Chị Đò Ngang', 1.13], ['bacden', 'Bác Đèn Lồng', 1.13]],
  moods: {
    day: { glow: 0.95 }, golden: { glow: 1, tint: [1.0, 0.96, 0.92], sky: ['#4c98d8', '#74b8e4', '#a8d4e6', '#f4dcb4', '#ffcf90'] },
    dusk: { glow: 1, tint: [0.88, 0.86, 1.02], sky: ['#34509f', '#4c68b8', '#7c88cc', '#cca0c4', '#ffbca0'], fog: '#b4acd8', stars: 0.6, orb: 1 },
    night: { tint: [0.84, 0.86, 1.0], sun: '#eceeff', k: 1.06, ambient: [0.18, 0.20, 0.32], exposure: 1.06, fog: '#4c68b0', glow: 1, sky: ['#142a70', '#1c3a88', '#284c9e', '#4068b0', '#6488c8'], cloud: ['#7c94cc', '#34589c', 0.3], stars: 1, orb: 1 },
  },
  props: {
    loato: { zone: 'a', at: 'loa', rot: [0, -38, 0] },
    ...Object.fromEntries(HUA.map((k) => [`hua${k}`, { zone: 'a', model: 'hua', at: `ban${k}`, rot: [-12, 0, 0], off: HUA.filter((j) => j !== k).map((j) => `h${j}`) }])),
    v1: vooc('cho1', 2.0, -58), v2: vooc('cho2', 2.3, -78), v3: vooc('cho3', 1.25, -112), v4: vooc('cho4', 1.9, -118),
    nhom: { zone: 'b', at: 'nhom', rot: [0, 95, 0] },
    nhap: { zone: 'b', at: [B - 0.3, 0.8, 0.3], hidden: true, hold: { socket: 'FRONT', offset: [0, 0.02, 0.24] } },
    the: { zone: 'c', at: 'vom' }, guong: { zone: 'c', at: 'guong', rot: [0, 180, 0] },
  },
  flocks: [{ model: 'chim', at: [A + 1, 4.6, -15], r: [9, 0.6, 2], n: 5, v: 0.7, s: 1.5, kind: 'fly' }, { model: 'chim', at: [B - 1, 4.8, -18], r: [10, 0.5, 2], n: 5, v: 0.6, s: 1.5, kind: 'fly', ph: 2 }],
  // trang trí quanh sân (shared/dress.js)
  dress: [],
  butterflies: [['Vang', -13.41, 1.03, -0.35, 0.55, 1], ['Hong', -10.65, 0.89, -0.48, 0.55, 1], ['Hong', -1.28, 0.88, -0.51, 0.55, 0.8], ['Vang', 1.77, 1.09, -0.48, 0.55, 1.1], ['Vang', 11.36, 0.86, -0.16, 0.55, 0.8], ['Xanh', 14.39, 1.08, -0.27, 0.55, 0.9]],
  scenes: [
    { id: 's1', title: 'Quảng trường bên biển', zone: 'a', light: 'day',
      camera: { target: [A + 0.35, 1.18, -0.5], yaw: 0, pitch: 6, dist: 6.6, fov: 41 }, close: { target: [A + 0.3, 0.9, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cunkl: { x: A - 2.75, z: 0.45, yaw: 25 }, vet: { x: A - 2.0, z: 0.25, yaw: 18 }, com: { x: A - 1.2, z: 0.2, yaw: 12 }, doozie: { x: A - 0.45, z: 0.4, yaw: 8 }, kiemlamthu: { x: A + 0.45, z: -0.55, yaw: -6 }, bacden: { x: A + 1.35, z: -0.7, yaw: -10 }, dongang: { x: A + 2.15, z: -0.4, yaw: -16 }, vuonsan: { x: A + 2.95, z: -0.1, yaw: -22 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Bim bim! Xe Tin Nóng dừng trên bán đảo Sơn Trà, nơi rừng xanh chạm biển biếc. Cờ bay phấp phới: hôm nay là đại hội kiểm lâm nhí!',
          do: [...vay(700, ['kiemlamthu', A + 0.2], ['bacden', A + 1.0], ['dongang', A + 1.7], ['vuonsan', A + 2.3]), ['delay', 2300, ['pose', 'doozie', 'cheer', [A - 0.3, 3]]], ['delay', 2700, ['bay', 1500]], ['delay', 3000, ['pose', 'com', 'wave', [A - 0.7, 3]]]] },
        { voice: 'kiemlamthu', speaker: 'Cô Kiểm Lâm Thu', text: 'Chào mừng cả đội! Cô mời thêm ba người bạn cũ. Các cháu còn nhớ ai đây không nào?',
          focus: { target: [A + 0.75, 0.98, -0.5], yaw: 0, pitch: 5, dist: 3.7, fov: 41, up: 0.04 },
          do: [['walk', 'doozie', [A - 0.5, 0.25], [A + 0.6, 0.5], 1.2], ['pose', 'kiemlamthu', 'wave', [A + 0.3, 3], true], ['delay', 2300, ['pose', 'kiemlamthu', 'pointAt', [A + 1.6, 1.6], true]], ['delay', 2900, ['pose', 'bacden', 'wave', [A + 1.2, 3]]], ['delay', 3300, ['pose', 'dongang', 'wave', [A + 1.6, 3]]]] },
        { voice: 'vuonsan', speaker: 'Anh Vườn San Hô', text: 'Anh Vườn San Hô đây! San hô của anh vừa cao thêm được một tí. Anh mừng quá, kể cho cả chuyến xe cùng nghe!',
          focus: { target: [A + 2.5, 0.92, -0.25], yaw: 0, pitch: 5, dist: 3.1, fov: 41, up: 0.05 },
          do: [['pose', 'vuonsan', 'cheer', [A + 2.6, 4], true], ['delay', 2200, ['pose', 'vuonsan', 'holdShow', [A + 2.6, 4], true]], ['delay', 3000, ['pose', 'dongang', 'clap', [A + 2.5, 2]]]] },
        { voice: 'dongang', speaker: 'Chị Đò Ngang', text: 'Còn chị chèo đò tới đấy! Bác Đèn Lồng thì mang theo cả một xe đèn giấy, để tối nay quảng trường mình sáng thật dịu.',
          focus: { target: [A + 1.75, 0.98, -0.5], yaw: 0, pitch: 5, dist: 3.4, fov: 41, up: 0.04 },
          do: [['pose', 'dongang', 'cheer', [A + 1.9, 4], true], ['delay', 2200, ['pose', 'dongang', 'pointAt', [A + 1.3, 1.2], true]], ['delay', 2800, ['pose', 'bacden', 'cheer', [A + 1.2, 4]]]] },
        { voice: 'kiemlamthu', speaker: 'Cô Kiểm Lâm Thu', text: 'Loa khổng lồ kia chưa sáng đèn đâu. Loa đợi năm lời hứa của kiểm lâm nhí, và một bản tin kiểm tra thật kỹ. Vẹt đi tìm tin nhé!',
          focus: { target: [A + 0.55, 1.06, -1.4], yaw: 0, pitch: 5, dist: 4.5, fov: 41, up: 0.03 },
          do: [['walk', 'bacden', [A + 2.95, -0.95], [A + 1.6, 1], 1.3], ['walk', 'kiemlamthu', [A + 0.15, -0.75], [A + 0.5, 3], 1.3], ['walk', 'vet', [A + 1.1, 0.3], [A + 0.8, 4], 1.9], ['delay', 700, ['face', 'doozie', [A + 0.2, 2.5]]], ['delay', 900, ['pose', 'kiemlamthu', 'pointAt', [A + 1.2, 0.4], true]], ['delay', 1500, ['emit', 'sparkle', MIENG, { n: 7 }]], ['delay', 3800, ['pose', 'vet', 'cheer', [A + 0.8, 4]]], ['delay', 4000, ['bay', 1300]]] },
      ] },
    { id: 's2', title: 'Ai ngồi trên cành cao?', zone: 'b', light: 'golden',
      camera: { target: [B + 0.1, 1.38, -0.5], yaw: 0, pitch: 4, dist: 6.4, fov: 41 }, close: { target: [B + 0.0, 0.95, -0.4], yaw: 0, pitch: 5, dist: 4.4, fov: 41 },
      startActors: { kiemlamthu: { x: B - 1.95, z: -0.2, yaw: 22 }, cunkl: { x: B - 1.15, z: 0.35, yaw: 18 }, vet: { x: B - 0.3, z: 0.1, yaw: 10 }, com: { x: B + 1.5, z: 0.1, yaw: -18 }, doozie: { x: B + 2.25, z: 0.3, yaw: -25 } },
      setup: [...song('v1', 0), ...song('v2', 1, true), ...song('v3', 2), ...song('v4', 3)],
      beats: [
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, tới bìa rừng rồi. Vặn loa nhỏ lại, bước thật nhẹ nhé. Trên cành cao kia có ai đang ngồi ăn lá kìa!',
          do: [['delay', 1300, ['pose', 'cunkl', 'pointAt', [B - 0.7, 1.6], true]], ['delay', 2300, ['pose', 'doozie', 'gasp', [B + 1.7, 2]]], ['delay', 2600, ['pose', 'com', 'gasp', [B + 1.1, 2]]], ['delay', 2000, ['emit', 'leaves', 'cho2', { n: 6 }]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Trên cây có khỉ mặc quần... Khoan! Khoan đã. Tớ mới liếc một cái thôi mà. Phải nhìn kỹ đã chứ!',
          focus: { target: [B - 0.55, 0.88, -0.1], yaw: 0, pitch: 4, dist: 3.0, fov: 41, up: 0.05 },
          do: [['walk', 'vet', [B - 0.35, 0.35], [B - 0.2, 4], 1.4], ['delay', 500, ['loa', 1500, [B - 0.2, 4]]], ['delay', 1500, ['pose', 'cunkl', 'gasp', [B - 0.7, 3]]], ['delay', 2200, ['pose', 'vet', 'gasp', [B - 0.2, 4], true]], ['delay', 3600, ['pose', 'vet', 'cheer', [B - 0.2, 4], true]], ['delay', 3700, ['pose', 'cunkl', 'clap', [B - 0.7, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Vẹt tự dừng lại rồi, giỏi quá! Đầu nhỏ áp vào mắt, đầu to hướng lên cây. Bé xoay vòng ngắm cho hình gần lại nhé!',
          focus: { target: [B + 0.5, 1.28, -0.6], yaw: 0, pitch: 3, dist: 4.2, fov: 41, up: 0.03 },
          do: [['walk', 'vet', [B + 0.0, -0.2], [B + 0.7, -0.6], 1.5, 'inspectGlasses'], ['delay', 600, ['pose', 'com', 'cheer', [B + 1.1, 3], true]]],
          interactive: { type: 'spin', hint: '🔭 Xoay ngón tay cho hình gần lại', at: { at: 'cho2', d: [0.15, 0.15, 0.1] }, size: 200, turns: 3, focus: CAY(6.4, 0.5, 2.45), during: [['sfx', 'click', 0.4]], duringMs: 420,
            steps: [{ at: 0.30, hint: '👀 Gần thêm chút nữa', do: [['focus', CAY(4.4, 0.55, 2.5)]] }, { at: 0.66, hint: '✨ Rõ dần rồi kìa', do: [['focus', CAY(3.1, 0.6, 2.55)]] }], doneText: '🔭 Rõ từng sợi râu!', onDone: [['focus', CAY(2.15, 0.62, 2.74)]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Cả một gia đình luôn! Bé rê ống nhòm giúp Vẹt xem cho rõ ba thứ: bộ râu, cặp chân và chiếc đuôi nhé!',
          focus: CAY(2.15, 0.62, 2.74),
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm tìm ba thứ', focus: CAY(2.15, 0.62, 2.74), from: [B - 0.2, 2.85, -3.8], targets: [{ at: { at: 'v2/dau', d: [0, 0.03, 0.14] }, label: 'Râu trắng', size: 48 }, { at: { at: 'v2/cangA', d: [-0.02, -0.08, 0.05] }, label: 'Chân nâu đỏ', size: 48 }, { at: { at: 'v2/duoi2', d: [0, -0.10, 0.02] }, label: 'Đuôi trắng dài', size: 48 }], doneText: '🎉 Nhìn kỹ đủ ba thứ rồi!' } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Râu trắng, đuôi trắng, chân nâu đỏ từ gối trở xuống... Tớ vẫn chưa chắc. Cô Thu ơi, đó là quần hay là lông ạ?',
          focus: { target: [B - 0.95, 0.92, -0.15], yaw: 0, pitch: 4, dist: 3.0, fov: 41, up: 0.05 },
          do: [['walk', 'vet', [B - 0.6, 0.1], [B - 1.0, 1.4], 1.6], ['walk', 'kiemlamthu', [B - 1.45, -0.3], [B - 0.8, 1.2], 1.3], ['walk', 'cunkl', [B - 2.35, 0.35], [B - 1.2, 1.4], 1.5], ['delay', 1400, ['pose', 'vet', 'cheer', [B - 0.9, 2.5], true]]] },
        { voice: 'kiemlamthu', speaker: 'Cô Kiểm Lâm Thu', text: 'Câu hỏi hay lắm! Đó là lông của bạn ấy đấy. Bạn là voọc chà vá chân nâu, sống tít trên cây, ăn chồi và lá non.',
          focus: CAY(2.4, 0.6, 2.56),
          do: [['pose', 'kiemlamthu', 'pointAt', [B - 1.0, 1.2], true], ['delay', 1500, ['turn', 'v2/dau', [0, 16, 0], 900]], ['delay', 2300, ['emit', 'leaves', 'cho2', { n: 5 }]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Doozie có cái bánh trong túi. Theo bé, mình có nên ném lên mời bạn voọc không?',
          do: [['walk', 'cunkl', [B - 0.55, 0.45], [B - 0.4, 4], 1.7], ['walk', 'vet', [B + 0.2, 0.3], [B + 0.1, 3], 1.5], ['walk', 'kiemlamthu', [B - 1.45, -0.1], [B - 1.0, 3], 1.2], ['walk', 'doozie', [B + 2.05, 0.35], [B + 1.6, 3], 1.2], ['delay', 1200, ['pose', 'cunkl', 'wave', [B - 0.4, 4], true]]],
          interactive: { type: 'pick', hint: '🥖 Có ném bánh cho voọc không?', options: ['Không, bạn có lá rừng', 'Có, cho vui'], answer: 0, wrong: '🤔 Bánh làm thú rừng dễ ốm và quen xin ăn, chọn lại nhé!', doneText: '🌿 Bạn voọc có lá rừng rồi!', onDone: [['pose', 'cunkl', 'cheer', [B - 0.4, 4]], ['pose', 'doozie', 'cheer', [B + 1.6, 3]], ['pose', 'com', 'clap', [B + 1.1, 3]]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Bản nháp của tớ đây, chỗ ngờ ngợ tớ đã khoanh tròn. Bé sửa giúp trước khi tớ phát loa nhé!',
          focus: { target: [B + 0.1, 0.56, 0.2], yaw: 0, pitch: 5, dist: 2.1, fov: 41, up: 0.08 },
          do: [['walk', 'cunkl', [B - 1.05, 0.5], [B - 0.4, 2], 1.4], ['face', 'vet', [B + 0.15, 4]], ['show', 'nhap'], ['hold', 'vet', 'nhap'], ['delay', 400, ['pose', 'vet', 'holdShow', [B + 0.15, 4], true]], ['sfx', 'chalk', 0.5]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ cần sửa', words: ['Voọc trên cây', 'có cặp chân', 'mặc quần đỏ'], wrongPart: 2, options: ['đi tất len', 'lông nâu đỏ'], answer: 1, wrong: '🤔 Nhớ lời cô Thu vừa nói nhé!', onDone: [['fx', 'nhap'], ['sfx', 'ding']] } },
      ] },
    { id: 's3', title: 'Vòm ba mươi sáu thẻ', zone: 'c', light: 'dusk',
      camera: { target: [C, 1.24, -0.6], yaw: 0, pitch: 5, dist: 6.4, fov: 41 }, close: { target: [C, 1.0, -0.6], yaw: 0, pitch: 5, dist: 4.6, fov: 41 },
      startActors: { vet: { x: C - 1.85, z: 0.2, yaw: 18 }, cunkl: { x: C - 2.6, z: 0.4, yaw: 25 }, com: { x: C + 1.85, z: 0.2, yaw: -18 }, doozie: { x: C + 2.6, z: 0.4, yaw: -25 }, kiemlamthu: { x: C + 3.0, z: -0.6, yaw: -25 } },
      setup: [['hide', 'nhap'], DOM(C)],
      beats: [
        { voice: 'doozie', speaker: 'Doozie', text: 'Oa, vòm thẻ! Ba mươi lăm người bạn của chuyến đi đang đợi mình. Bé chạm từng cụm cho thẻ sáng lên nào!',
          do: [['pose', 'doozie', 'cheer', [C + 2.0, 3], true], ['delay', 900, ['pose', 'vet', 'cheer', [C - 1.4, 3]]]],
          interactive: { type: 'tap', hint: '✨ Chạm cho năm cụm thẻ sáng', focus: VOM, targets: CUM.map(([k, x], i) => ({ at: [C + x, i === 2 ? 1.98 : 1.20 + (i % 2 ? 0.25 : -0.1), -1.98], size: 72, do: [sang(k), ['sfx', 'ding', 0.45], ['emit', 'sparkle', [C + x, 1.3, -1.9], { n: 7, area: [0.25, 0.5, 0.05] }]] })), doneText: '🌟 Ba mươi lăm tấm thẻ sáng rực!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Bé còn nhớ các bạn không? Tìm giúp tớ nhé: ai có ba trái tim, ai cổ dài mà chỉ bảy đốt, ai sợ thì cuộn tròn?',
          focus: VOM, do: [...CUM.map(([k]) => sang(k, 0))],
          interactive: { type: 'soi', hint: '🔍 Tìm ba người bạn cũ', focus: VOM, from: [C - 0.2, 1.05, -1.8], lens: 96, targets: [{ at: the(2), label: 'Ba trái tim', size: 50 }, { at: the(11), label: 'Bảy đốt cổ', size: 50 }, { at: the(34), label: 'Quả bóng vảy', size: 50 }], doneText: '🎉 Bé nhớ giỏi quá!' } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Hồi ấy tớ hô cá nóc nuốt bóng bay, gấu Bắc Cực được sơn trắng! May có bé sửa cùng, nên thẻ nào cũng kể điều đúng.',
          focus: { target: [C - 0.85, 0.90, -0.7], yaw: 0, pitch: 4, dist: 3.5, fov: 41, up: 0.05 },
          do: [['walk', 'vet', [C - 1.15, 0.1], [C - 1.0, 4], 1.5], ['walk', 'cunkl', [C - 1.95, 0.1], [C - 1.4, 3], 1.4], ['delay', 900, ['pose', 'vet', 'gasp', [C - 1.0, 4], true]], ['delay', 2200, ['xu', 1500]], ['delay', 3400, ['pose', 'vet', 'cheer', [C - 1.0, 4], true]], ['delay', 3000, ['pose', 'cunkl', 'clap', [C - 1.4, 3]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, đếm lại đi! Còn một tấm đang quay lưng: số ba mươi sáu. Bé kéo để lật thẻ, xem ai ở mặt bên kia nào!',
          focus: GUONG, do: [['walk', 'vet', [C - 1.85, 0.2], [C - 1.2, -1], 1.6], ['walk', 'cunkl', [C - 2.6, 0.4], [C - 1.2, -1], 1.6], ['pose', 'cunkl', 'pointAt', [C - 1.2, -1], true]],
          interactive: { type: 'slider', hint: '🃏 Kéo để lật tấm thẻ', from: '❓', to: '⭐', focus: GUONG, drive: [['turn', 'guong/la', [0, 180, 0]]], steps: [{ at: 0.5, hint: '😮 Ai kia nhỉ?', do: [['sfx', 'whoosh', 0.4]] }], doneText: '⭐ Loài số ba mươi sáu: chính là bé!', onDone: [['glow', 'guong/la', 0.35, 600, 0, '#fff2d8'], ['fx', 'guong'], ['sfx', 'ding']] } },
        { voice: 'kiemlamthu', speaker: 'Cô Kiểm Lâm Thu', text: 'Là bé đấy! Con người không nhanh nhất, không to nhất. Nhưng con người biết đặt câu hỏi, biết sửa sai, rồi kể lại điều đúng cho nhau.',
          focus: { target: [C + 0.42, 1.06, -1.6], yaw: 0, pitch: 4, dist: 3.1, fov: 41, up: 0.05 },
          do: [['turn', 'guong/la', [0, 180, 0], 0], ['glow', 'guong/la', 0.35, 0, 0, '#fff2d8'], ['walk', 'kiemlamthu', [C + 1.12, -0.95], [C + 0.9, 3], 1.7], ['delay', 1700, ['pose', 'kiemlamthu', 'pointAt', [C + 0.6, 0.6], true]], ['delay', 2600, ['emit', 'hearts', 'guong', { ms: 2600, rate: 2.4, area: [0.4, 0.3, 0.1] }]]] },
      ] },
    { id: 's4', title: 'Bản tin đúng dưới ánh đèn giấy', zone: 'a', light: 'night',
      camera: { target: [A + 0.45, 1.18, -0.5], yaw: 0, pitch: 6, dist: 6.6, fov: 41 }, close: { target: [A + 0.6, 0.9, -0.4], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { kiemlamthu: { x: A - 2.95, z: 0.2, yaw: 22 }, vuonsan: { x: A - 2.22, z: -0.35, yaw: 16 }, dongang: { x: A + 0.15, z: -0.55, yaw: 4 }, bacden: { x: A + 0.95, z: -0.4, yaw: -4 }, doozie: { x: A + 1.7, z: 0.15, yaw: -10 }, com: { x: A + 2.4, z: 0.3, yaw: -15 }, vet: { x: A + 3.2, z: 0.15, yaw: -18 }, cunkl: { x: A - 0.25, z: 0.55, yaw: 6 } },
      setup: [DOM(A + 1)],
      beats: [
        { voice: 'bacden', speaker: 'Bác Đèn Lồng', text: 'Trời tối rồi, đèn giấy của bác sáng dịu vậy thôi. Mình không bắn pháo hoa, để các bạn trong rừng còn ngủ ngon.',
          do: [['pose', 'bacden', 'cheer', [A + 0.9, 4], true], ['delay', 2400, ['pose', 'bacden', 'wave', [A + 0.9, 4], true]], ['delay', 1800, ['pose', 'doozie', 'gasp', [A + 1.4, 3]]], ['delay', 2100, ['pose', 'com', 'cheer', [A + 2.0, 3]]]] },
        { voice: 'vuonsan', speaker: 'Anh Vườn San Hô', text: 'Ba lời hứa đầu: rác của mình thì mang về; không bẻ, không hái, không bắt; ngắm từ xa, không cho thú rừng ăn. Bé treo lên nhé!',
          focus: GIA, do: [['pose', 'vuonsan', 'cheer', [A - 1.6, 3], true]],
          interactive: { type: 'drag', seq: true, hint: '📌 Kéo từng lời hứa lên móc treo', focus: GIA, items: [1, 2, 3].map(treo), doneText: '💡 Ba chùm đèn đã sáng!' } },
        { voice: 'dongang', speaker: 'Chị Đò Ngang', text: 'Còn hai lời nữa: nghe tin lạ thì nhìn kỹ, hỏi thêm rồi mới kể; kể điều đúng cho bạn, rủ nhau giữ rừng, giữ biển.',
          focus: GIA, do: [...[1, 2, 3].flatMap((k) => [['put', `hua${k}`, `moc${k}`, [0, 0, 0], 0], den(k, 0)]), ['pose', 'dongang', 'cheer', [A + 0.1, 3], true]],
          interactive: { type: 'drag', seq: true, hint: '📌 Treo nốt hai lời hứa', focus: GIA, items: [4, 5].map(treo), doneText: '💡 Đủ năm lời hứa, loa sáng đèn!', onDone: [['delay', 300, ['emit', 'sparkle', MIENG, { n: 12, area: [0.4, 0.4, 0.1] }]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Bản tin Vẹt dán từ chiều bị sương đêm phủ mờ mất rồi! Bé lau nhẹ cho cả quảng trường cùng đọc nhé!',
          do: [...HUA.flatMap((k) => [['put', `hua${k}`, `moc${k}`, [0, 0, 0], 0], den(k, 0)]), ['walk', 'bacden', [A - 1.5, -0.6], [A - 0.6, 3], 1.3], ['walk', 'dongang', [A - 0.8, -0.45], [A, 3], 1.3], ['walk', 'doozie', [A + 1.55, 0.2], [A + 1.8, 3], 1.4], ['pose', 'com', 'pointAt', [A + 3.2, 0.9], true]],
          interactive: { type: 'erase', hint: '💧 Vuốt ngón tay lau sương trên bảng nhé!', doneText: '📰 Bản tin hiện ra rõ ràng rồi!', onDone: [['pose', 'vet', 'cheer', [A + 2.9, 4]]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Tin đúng rồi thì phát thôi. Bé giữ nút, tới vạch xanh thì thả tay, vừa đủ nghe để rừng còn ngủ nhé!',
          focus: LOA, do: [['kinh', 'ro'], ['walk', 'vet', [A + 0.66, -2.8], [A + 1.6, -2.05], 2.2], ['walk', 'doozie', [A + 3.35, -0.45], [A + 1.9, -2], 1.7], ['walk', 'com', [A + 3.0, 0.3], [A + 1.9, -2], 1.4], ['face', 'cunkl', [A + 1.2, -2]]],
          interactive: { type: 'hold', label: '📣 Giữ để phát tin', hint: '📣 Giữ nút, tới vạch xanh thì thả', window: [0.5, 0.74], ms: 3600, focus: LOA, drive: [['glow', 'loato/loa', 0.5, 0, '#ff9c3c']], during: [['emit', 'ring', MIENG, { n: 1 }], ['sfx', 'hum', 0.3]], duringMs: 650, early: '🙂 Nhỏ quá chưa ai nghe, giữ thêm chút nhé!', late: '🤫 To quá, rừng thức giấc mất! Thử lại nhé!', doneText: '📣 Vừa đủ nghe!', onDone: [['glow', 'loato/loa', 0.3, 400, 0.5, '#ff9c3c'], ['emit', 'notes', MIENG, { n: 6, area: [0.3, 0.2, 0.1] }]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin đã kiểm tra đây: trên cây Sơn Trà có bạn voọc chà vá, chân phủ lông nâu đỏ. Nếu mai có điều mới, mình lại sửa tiếp.',
          focus: { ...LOA, target: [A + 1.4, 1.08, -2.0], dist: 3.8 },
          do: [['pose', 'vet', 'idle', [A + 1.6, -2.05], true], ...[200, 1100, 2000, 2900, 3800].map((t) => ['delay', t, ['emit', 'ring', MIENG, { n: 1 }]]), ['delay', 1500, ['emit', 'notes', MIENG, { ms: 3000, rate: 2.4, area: [0.3, 0.2, 0.1] }]]] },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Cả quảng trường vỗ tay: bản tin đúng ngay lần phát đầu tiên của Vẹt! Còn hai câu đố cuối để nhận Thẻ Siêu Lạ số ba mươi sáu.',
          focus: null, do: [...['kiemlamthu', 'vuonsan', 'bacden', 'dongang', 'doozie', 'com', 'cunkl'].map((id, i) => ['delay', 200 + i * 130, ['pose', id, 'clap', [A + 0.6, 3]]]), ['delay', 600, ['pose', 'vet', 'cheer', [A + 1.2, 1]]], ['delay', 500, ['emit', 'star', MIENG, { n: 10, area: [0.6, 0.5, 0.1] }]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Nghe một tin thật lạ, bé làm gì trước?', options: ['Kể ngay cho cả lớp', 'Nhìn kỹ và hỏi thêm', 'Hét thật to'], answer: 1, praise: 'Đúng rồi! Nhìn kỹ, hỏi thêm rồi mới kể.', hint: 'Nhớ lúc Vẹt tự dừng lại ở bìa rừng nhé!' },
            { q: 'Lỡ nói sai rồi thì sao?', options: ['Vui vẻ sửa lại cho đúng', 'Giấu thật kỹ', 'Đổ cho bạn khác'], answer: 0, praise: 'Chính xác! Sửa sai là giỏi lắm đấy.', hint: 'Vẹt đã đính chính bao nhiêu lần rồi nhỉ?' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Cảm ơn bé! Không có bé, chắc giờ này tớ vẫn đi tìm lọ keo của thạch sùng, với thùng sơn của bác hồng hạc!',
          focus: { target: [A + 0.75, 0.96, -0.3], yaw: 0, pitch: 5, dist: 3.5, fov: 41, up: 0.05 },
          do: [['walk', 'vet', [A + 0.75, 0.3], [A + 0.7, 4], 2.6], ['walk', 'doozie', [A + 1.75, 0.05], [A + 1.2, 3], 1.5], ['delay', 1900, ['pose', 'vet', 'cheer', [A + 0.7, 4], true]], ['delay', 3300, ['xu', 1300]], ['delay', 3000, ['pose', 'doozie', 'clap', [A + 1.2, 3]]], ['delay', 3100, ['pose', 'dongang', 'clap', [A + 0.2, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Sổ tay đủ thẻ rồi, mà rừng và biển vẫn còn bao điều lạ. Nhớ bạn nào, bé mở lại chương ấy nhé. Cả nhà chào bé!',
          focus: null, do: [['walk', 'com', [A + 2.55, 0.35], [A + 2.0, 4], 1.4], ...vay(1300, ['com', A + 2.0], ['doozie', A + 1.5], ['vet', A + 0.7], ['cunkl', A + 0.1], ['dongang', A - 0.2], ['bacden', A - 0.9], ['vuonsan', A - 1.5], ['kiemlamthu', A - 2.2]), ['delay', 2400, ['emit', 'hearts', { at: [A + 0.6, 1.6, 0] }, { ms: 5200, rate: 2.6, area: [2.4, 0.2, 0.2] }]], ['delay', 2600, ['emit', 'star', { at: [A + 0.6, 1.9, -0.4] }, { n: 16, area: [2.6, 0.2, 0.2] }]]] },
      ] },
  ],
};
