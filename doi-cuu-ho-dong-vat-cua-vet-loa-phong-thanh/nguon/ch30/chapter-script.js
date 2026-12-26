// Chương 30 · Gấu nước tí hon ngủ khô chờ mưa (tám chân, đôi cuối chĩa ra sau để bám; khô thì co tròn tạm dừng, có nước thì từ từ duỗi ra). Nguồn: facts/ch30.md
// Ba khu: a hiên sau nhà Doozie (x -12,5) · b tường đá đầy rêu (x 0) · c thế giới rêu TƯỞNG TƯỢNG, ai cũng bé xíu trong bong bóng (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A - 2.95, 0.74, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const MAN = { target: [A - 0.2, 1.0, -1.8], yaw: 0, pitch: 4, dist: 3.9, fov: 41, up: 0.03 };
const KHO = { target: [B - 2.35, 0.60, -1.95], yaw: 0, pitch: 16, dist: 1.6, fov: 40, up: 0.02 };
const BAN = { target: [B + 1.08, 0.74, -1.65], yaw: 0, pitch: 13, dist: 2.15, fov: 40, up: 0.02 };
const NET = { target: [B + 0.56, 1.02, -1.65], yaw: 0, pitch: 5, dist: 2.75, fov: 41, up: 0.02 };
const TO = { target: [C, 0.98, -1.7], yaw: 0, pitch: 9, dist: 3.35, fov: 41, up: 0.02 };
// bước đi: nhấc từng chân, lần lượt; đôi cuối chỉ khẽ nhúc nhích vì để bám
const di = (k, a = 15, hz = 0.7) => [[1, 0], [2, 0.34], [3, 0.67]].flatMap(([n, p]) => [['flap', `${k}/c${n}A`, 'z', a, hz, p], ['flap', `${k}/c${n}B`, 'z', a, hz, (p + 0.5) % 1]]).concat([['flap', `${k}/c4A`, 'z', a * 0.3, hz, 0.1], ['flap', `${k}/c4B`, 'z', a * 0.3, hz, 0.6], ['flap', `${k}/dau`, 'y', a * 0.45, hz * 0.5], ['flap', `${k}/dot1`, 'x', a * 0.18, hz, 0.1], ['flap', `${k}/dot4`, 'x', a * 0.22, hz, 0.5]]);
// co khô và duỗi ra: [lệnh, bộ phận, lúc khô, lúc đủ nước]
const CO = [
  ['size', 'vung', [0.03, 1, 0.03], [1, 1, 1]], ['move', 'big/than', [0, -0.041, 0], [0, 0, 0]], ['move', 'big/tun', [0, -0.013, 0], [0, 0, 0]], ['size', 'big/than', [0.66, 0.66, 0.66], [1, 1, 1]],
  ['move', 'big/dot1', [-0.045, 0, 0], [0, 0, 0]], ['move', 'big/dot2', [-0.012, 0, 0], [0, 0, 0]], ['move', 'big/dot3', [0.022, 0, 0], [0, 0, 0]], ['move', 'big/dot4', [0.058, 0, 0], [0, 0, 0]], ['move', 'big/dau', [-0.050, -0.010, 0], [0, 0, 0]],
  ...[1, 2, 3, 4].map((n) => ['size', `big/dot${n}`, 0.8, 1]), ['size', 'big/dau', 0.5, 1], ...[1, 2, 3, 4].flatMap((n) => [['size', `big/c${n}A`, 0.18, 1], ['size', `big/c${n}B`, 0.18, 1]]), ['size', 'big/tun', 1, 0.05],
];
const khoDi = CO.map(([o, r, k, u]) => [o, r, k, u]), uotLai = CO.map(([o, r, k, u]) => [o, r, u, k]);
const dangKho = CO.map(([o, r, k]) => [o, r, k, 0]), dangUot = CO.map(([o, r, , u]) => [o, r, u, 0]);
const mm = (k, u, q) => (Array.isArray(u) ? u.map((v, i) => v + (k[i] - v) * q) : u + (k - u) * q), noNot = CO.map(([o, r, k, u]) => [o, r, u, 900, mm(k, u, 0.12)]);   // nở nốt sau khi buông nút
const nhac = (n, s) => [['flap', `big/c${n}A`, 'z', 26, 1.1, 0], ['flap', `big/c${n}B`, 'z', 26, 1.1, 0.5], ['size', `so/n${s}`, 1, 420, 0.1], ['sfx', 'ding', 0.6]];
export const CHAPTER_SCRIPT = {
  n: 30, id: 'dongvatla-ch30', v: 1, icon: '💧', title: 'Gấu nước tí hon ngủ khô chờ mưa',
  lesson: 'Gấu nước có tám chân. Rêu khô thì bạn ấy co tròn, có nước lại từ từ duỗi ra. Chỗ bé tí cũng đầy bạn lạ!',
  cast: [['hienvico', 'Cô Kính Hiển Vi', 1.14, { bubble: 0.37, bubbleY: 0.82 }]],
  moods: { bien: { tint: [0.96, 1.0, 0.96], sun: '#fff8dc', fog: '#a4dcc8', fs: 9, fe: 42, rays: 0.5, clear: [0.6, 0.86, 0.78], sky: ['#e6fcea', '#c0eedd', '#9edfd0', '#8cd2c6', '#80c6ba'] } },
  props: {
    hva: { zone: 'a', model: 'hienvi', at: 'hv', rot: [0, 10, 0], scale: 0.95 },
    mana: { zone: 'a', model: 'man', at: 'man', off: ['glassymo1', 'glassymo2', 'glassymo3', 'glassymo4'] },
    gaua: { zone: 'a', model: 'gaunuoc', scale: 1.45, at: { at: 'man', d: [-0.05, -0.17, 0.17] }, rot: [8, -10, 0], hidden: true },
    nhuma: { zone: 'a', model: 'nhum', scale: 1.5, at: [A + 1.2, 0.56, -2.2], hidden: true, hold: { socket: 'FRONT', offset: [0, 0.02, 0.03] } },
    reukho: { zone: 'b', at: 'khohan', scale: 1.7 },
    reutuoi: { zone: 'b', at: 'khohan', scale: 1.7, off: ['m1', 'm2', 'm3'] },
    hvb: { zone: 'b', model: 'hienvi', at: 'hvb' },
    manb: { zone: 'b', model: 'man', at: 'manb' },
    gaub: { zone: 'b', model: 'gaunuoc', scale: 0.86, at: { at: 'manb', d: [-0.22, -0.15, 0.10] }, rot: [8, -10, 0], hidden: true },
    catb: { zone: 'b', model: 'cat', scale: 1.18, at: { at: 'manb', d: [0.21, -0.20, -0.03] }, hidden: true },
    dongb: { zone: 'b', model: 'dongho', scale: 0.8, at: { at: 'dia', d: [0.02, 0, -0.26] } },
    diakinh: { zone: 'b', at: 'dia' },
    nhum: { zone: 'b', at: 'nhum', scale: 1.15 },
    ongnho: { zone: 'b', at: 'ong', scale: 1.05 },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    vung: { zone: 'c', at: { at: 'be', d: [0, 0.035, 0.02] } },
    big: { zone: 'c', model: 'gaunuoc', scale: 6.6, at: { at: 'be', d: [0.02, 0.055, 0] }, rot: [11, -13, 0], hidden: true },
    so: { zone: 'c', at: { at: 'be', d: [0.02, 1.34, 0.2] }, off: ['n2', 'n4', 'n6', 'n8'] },
    dongc: { zone: 'c', model: 'dongho', scale: 1.75, at: { at: 'be', d: [-2.02, 0.10, 0.12] }, rot: [0, 12, 0] },
  },
  flocks: [{ model: 'chim', at: [A + 3, 5.4, -15], r: [9, 0.6, 2], n: 5, v: 0.6, s: 1.4, kind: 'fly' }],
  // trang trí quanh sân (shared/dress.js)
  dress: [['duongXi', A - 3.75, 1.28, 11, 1.0], ['camTuCau', A + 3.6, 1.28, -18, 1.0], ['chauHoa', A - 5.4, -1.9, 37, 1.0], ['binhTuoi', A - 4.6, -0.35, 10, 1.1], ['meo', A + 5.3, -1.9, -15, 1.0], ['duongXi', B - 3.75, 1.3, 1, 1.0], ['camTuCau', B - 4.0, -0.35, -11, 0.95], ['tho', B + 4.8, -0.95, 38, 1.0], ['camTuCau', B + 3.85, -1.75, 20, 1.0], ['duongXi', B + 3.9, 1.29, -20, 1.05]],
  butterflies: [['Vang', A - 1.23, 0.86, -0.54, 0.55, 0.8], ['Hong', A + 3.1, 1.0, -0.4, 0.55, 0.9], ['Xanh', B + 3.6, 1.0, -0.42, 0.55, 0.9]],
  scenes: [
    { id: 's1', title: 'Vườn sau cơn mưa', zone: 'a', light: 'morning',
      camera: { target: [A + 0.1, 1.16, -0.5], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [A + 0.1, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A - 1.75, z: 0.25, yaw: 12 }, com: { x: A - 0.95, z: 0.05, yaw: 8 }, doozie: { x: A + 0.45, z: 0.05, yaw: -10 }, cunkl: { x: A + 1.15, z: 0.4, yaw: -20 }, hienvico: { x: A + 1.65, z: -0.75, yaw: -18 } },
      setup: [...di('gaua', 17, 0.75), ['emit', 'drops', 'mang', { loop: true, rate: 2, area: [0.02, 0.02, 0.02] }]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Mưa vừa tạnh, Xe Tin Nóng rẽ vào góc vườn sau nhà Doozie. Đá phủ rêu xanh mướt, còn cô Kính Hiển Vi đang bày kính ngoài hiên.',
          do: [['pose', 'hienvico', 'wave', [A + 1.2, 3]], ['delay', 1200, ['pose', 'doozie', 'cheer', [A + 0.4, 3]]], ['delay', 2000, ['pose', 'com', 'wave', [A - 0.7, 3]]], ['delay', 2600, ['bay', 1300]]] },
        { voice: 'hienvico', speaker: 'Cô Kính Hiển Vi', text: 'Chào cả đội! Vườn này có những bạn bé tới mức mắt thường không thấy. Cô phóng to hình trong kính, chiếu lên tấm màn tròn kia nhé.',
          focus: { target: [A + 0.4, 0.74, -0.9], yaw: 0, pitch: 4, dist: 4.4, fov: 41, up: 0.06 },
          do: [['walk', 'hienvico', [A + 1.15, -0.75], [A + 0.9, 3], 1.4], ['walk', 'cunkl', [A + 1.95, 0.25], [A + 1.2, 1], 1.5], ['delay', 1200, ['pose', 'hienvico', 'wave', [A + 0.9, 3], true]], ['turn', 'hva/oc', [0, 0, -220], 2600]] },
        { voice: 'com', speaker: 'Cốm', text: 'Ơ, có ai mập mập, lắc lư đi ngang màn kìa! Bạn ấy có cả vuốt nữa. Ôi, vừa thấy đã biến mất rồi!',
          focus: MAN,
          do: [['sfx', 'whoosh', 0.4], ['size', 'gaua', 1, 700, 0.05], ['walk', 'com', [A - 1.45, -0.25], [A - 0.9, 2], 1.6], ['walk', 'doozie', [A + 0.72, -0.15], [A + 0.3, 2], 1.6], ['walk', 'hienvico', [A + 1.5, -0.8], [A + 0.9, 2], 1.6], ['delay', 1500, ['pose', 'com', 'gasp', [A - 0.9, 2], true]], ['delay', 5600, ['size', 'gaua', 0.02, 600, 1]], ['delay', 6250, ['hide', 'gaua']]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Người mập, chân có vuốt, dáng đi lắc lư: đích thị là gấu! Gấu thật đang trốn trong đám rêu nhà Doozie!',
          focus: BANG,
          do: [['hide', 'gaua'], ['walk', 'vet', [A - 2.45, 0.1], [A - 2.7, 3], 2.6], ['walk', 'com', [A - 1.15, -0.15], [A - 2.0, 2], 1.5], ['delay', 1700, ['pose', 'vet', 'pointAt', [A - 3.15, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A - 2.6, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Đám rêu ấy cao chưa tới mắt cá chân tớ, gấu nào chui cho lọt? Cậu mới nhìn có đúng một giây thôi đó!',
          do: [['walk', 'cunkl', [A - 1.55, 0.45], [A - 1.7, 4], 2.2], ['walk', 'vet', [A - 2.4, 0.35], [A - 2.1, 4], 1.4], ['walk', 'com', [A - 0.75, 0.0], [A - 1.2, 3], 1.4], ['walk', 'doozie', [A + 0.25, 0.1], [A - 0.6, 3], 1.4], ['delay', 1500, ['pose', 'cunkl', 'pointAt', [A - 2.0, 2.2], true]], ['delay', 3300, ['xu', 1700]], ['delay', 3400, ['sfx', 'oops']]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Vậy mình hỏi người biết rõ! Cô ơi, tụi cháu ra tường đá tìm bạn ấy được không ạ? Cháu biết chỗ rêu dày nhất vườn!',
          do: [['walk', 'doozie', [A + 0.35, 0.3], [A + 0.6, 3], 1.5], ['walk', 'hienvico', [A + 1.15, -0.45], [A + 0.8, 3], 1.2], ['delay', 900, ['pose', 'doozie', 'cheer', [A + 0.6, 3], true]], ['delay', 2600, ['pose', 'hienvico', 'wave', [A + 0.8, 3]]]] },
      ] },
    { id: 's2', title: 'Khu rừng trên tường đá', zone: 'b', light: 'cloudy',
      camera: { target: [B + 0.05, 1.16, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [B + 0.1, 0.92, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { hienvico: { x: B + 2.45, z: -0.55, yaw: -22 }, com: { x: B - 1.35, z: 0.15, yaw: 15 }, doozie: { x: B - 2.95, z: 0.1, yaw: 22 }, vet: { x: B - 2.15, z: 0.5, yaw: 18 }, cunkl: { x: B + 1.55, z: 0.45, yaw: -20 } },
      setup: [...di('gaub', 17, 0.7)],
      beats: [
        { voice: 'hienvico', speaker: 'Cô Kính Hiển Vi', text: 'Mỗi thảm rêu là một khu rừng bé xíu. Mình chỉ xin một nhúm nhỏ, xong việc thì trả về đúng chỗ, tưới cho ẩm nhé.',
          do: [['pose', 'hienvico', 'wave', [B + 1.9, 3], true], ['delay', 2200, ['pose', 'hienvico', 'pointAt', [B + 1.9, 1.0], true]], ['delay', 1500, ['pose', 'com', 'cheer', [B - 1.2, 3]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Chỗ này có mái che, mưa không tới nên rêu khô quăn hết rồi. Bé chạm từng cụm, nhỏ nước mưa cho rêu xem sao nhé!',
          focus: KHO, do: [['pose', 'doozie', 'pointAt', [B - 2.6, 1.2], true]],
          interactive: { type: 'tap', hint: '💧 Chạm từng cụm rêu khô', focus: KHO, settleMs: 900, targets: [1, 2, 3].map((k) => ({ at: { at: `reukho/m${k}`, d: [0, 0.07, 0.03] }, size: 88, do: [['emit', 'drops', { at: 'khohan', d: [(k - 2) * 0.357, 0.42, 0.08] }, { n: 7, area: [0.05, 0.03, 0.04] }], ['sfx', 'pop', 0.6], ['delay', 350, ['size', `reukho/m${k}`, 0.02, 900, 1]], ['delay', 450, ['size', `reutuoi/m${k}`, 1, 1300, 0.25]]] })), doneText: '🌿 Rêu xòe lá xanh lại rồi!', onDone: [['fx', { at: 'khohan', d: [0, 0.25, 0.1] }]] } },
        { voice: 'hienvico', speaker: 'Cô Kính Hiển Vi', text: 'Rêu tươi lại rồi! Giờ bé thả nhúm rêu vào đĩa nước mưa, ngâm vài tiếng, rồi nhỏ một giọt nước ấy lên kính nhé.',
          focus: BAN, do: [[1, 2, 3].map((k) => ['hide', `reukho/m${k}`]), [1, 2, 3].map((k) => ['size', `reutuoi/m${k}`, 1, 0])].flat().concat([['walk', 'hienvico', [B + 2.55, -0.85], [B + 2.0, 1.5], 1.2]]),
          interactive: { type: 'drag', hint: '🌿 Rêu vào đĩa, giọt nước lên kính', focus: BAN, seq: true, settleMs: 1200, items: [
            { prop: 'nhum', to: { at: 'dia', d: [0, 0.026, 0.0] }, size: 84, do: [['emit', 'splash', { at: 'dia', d: [0, 0.05, 0] }, { n: 8 }], ['sfx', 'splash', 0.4], ['turn', 'dongb/kim', [0, 0, -1080], 1900, [0, 0, 0]], ['turn', 'dongb/kimgio', [0, 0, -90], 1900, [0, 0, 0]]] },
            { prop: 'ongnho', to: { at: 'hvb', d: [0.125, 0.250, 0.02] }, rot: [0, 0, -42], size: 84, do: [['delay', 500, ['emit', 'drops', { at: 'hvb', d: [0.09, 0.25, 0.02] }, { n: 3, area: [0.01, 0.01, 0.01] }]], ['sfx', 'pop', 0.5]] }], doneText: '⏰ Vài tiếng sau, soi được rồi!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Mờ quá, tớ chẳng thấy gì hết! Bé xoay chiếc ốc vàng thật từ từ, cho hình trên màn rõ dần giúp tớ với!',
          focus: NET, do: [['show', 'gaub'], ['show', 'catb'], ['walk', 'com', [B - 1.55, -0.35], [B - 0.9, 2], 1.4], ['delay', 1300, ['pose', 'com', 'inspectGlasses', [B - 0.9, 2], true]]],
          interactive: { type: 'spin', hint: '🔬 Xoay ốc cho hình rõ dần', at: 'hvb/oc', size: 170, turns: 2.6, focus: NET, during: [['sfx', 'click', 0.3]], duringMs: 420, drive: [['turn', 'hvb/oc', [0, 0, -540], [0, 0, 0]], ['fade', 'manb/glassymo1', 0, 3.2], ['fade', 'manb/glassymo2', 0, 2.2], ['fade', 'manb/glassymo3', 0, 1.5], ['fade', 'manb/glassymo4', 0, 1.0]], doneText: '✨ Rõ rồi, có người đang quờ chân!', onDone: [['fx', { at: 'manb', d: [0, 0.3, 0.3] }]] } },
        { voice: 'hienvico', speaker: 'Cô Kính Hiển Vi', text: 'Gấu nước đấy! Bạn ấy không họ hàng gì với gấu, chỉ vì dáng đi lắc lư. Hầu hết gấu nước còn nhỏ hơn hạt cát nằm bên cạnh kia.',
          focus: { target: [B + 0.0, 1.0, -1.4], yaw: 0, pitch: 4, dist: 2.75, fov: 41, up: 0.05 },
          do: [['show', 'gaub'], ['show', 'catb'], ...[1, 2, 3, 4].map((k) => ['hide', `manb/glassymo${k}`]), ['walk', 'hienvico', [B + 0.78, -0.95], [B + 0.4, 2], 1.8], ['walk', 'com', [B - 2.1, 0.1], [B - 1.2, 2], 1.6], ['delay', 1800, ['pose', 'hienvico', 'pointAt', [B + 0.1, 0.4], true]], ['delay', 5600, ['glow', 'catb', 0.35, 700, 0]], ['delay', 7400, ['glow', 'catb', 0, 700, 0.35]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Nhỏ hơn hạt cát! Vậy mà tớ đã đặt cả hũ mật để mời gấu... Khoan, tớ có câu hỏi: bé thế thì bạn ấy bám vào rêu bằng gì?',
          focus: { target: [B + 2.35, 1.02, -0.9], yaw: 0, pitch: 5, dist: 4.0, fov: 41, up: 0.06 },
          do: [['walk', 'vet', [B + 2.4, 0.4], [B + 2.1, 4], 2.8], ['walk', 'cunkl', [B + 1.65, -0.45], [B + 1.8, 3], 1.6], ['walk', 'hienvico', [B + 0.8, -0.75], [B + 1.6, 2], 1.4], ['delay', 2300, ['pose', 'vet', 'pointAt', [B + 2.9, 1.2], true]], ['delay', 3600, ['xu', 1200]], ['delay', 5200, ['pose', 'vet', 'cheer', [B + 2.1, 4], true]]] },
      ] },
    { id: 's3', title: 'Thế giới rêu tưởng tượng', zone: 'c', light: 'bien',
      camera: { target: [C + 0.0, 1.30, -0.6], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [C, 0.98, -0.5], yaw: 0, pitch: 6, dist: 4.6, fov: 41 },
      startActors: { vet: { x: C - 1.95, z: 0.1, yaw: 15 }, doozie: { x: C - 1.1, z: 0.45, yaw: 12 }, com: { x: C + 1.1, z: 0.4, yaw: -15 }, hienvico: { x: C + 1.95, z: -0.2, yaw: -22 }, cunkl: { x: C + 2.75, z: 0.35, yaw: -30 } },
      setup: [...di('big', 7, 0.35), ['bob', 'big/than', [0, 0.0018, 0], 0.3], ['emit', 'motes', [C, 1.6, -1.2], { loop: true, rate: 5, area: [3, 1, 1] }], ['emit', 'pollen', [C, 2.6, -2.2], { loop: true, rate: 2, area: [3, 0.4, 0.6] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Mình cùng tưởng tượng nhé: ai cũng bé xíu trong bong bóng, rêu cao như cây, giọt nước to như nhà! Ống Nhòm Soi Kỹ ơi, mời gấu nước!',
          do: [['pose', 'vet', 'cheer', [C - 1.6, 3], true], ['delay', 1700, ['pose', 'com', 'gasp', [C + 0.8, 2]]], ['delay', 3000, ['loa', 2400, [C - 1.4, 3]]], ['delay', 4300, ['size', 'big', 1, 1600, 0.05]], ['delay', 4250, ['sfx', 'whoosh']], ['delay', 5700, ['fx', { at: 'be', d: [0, 1.2, 0.3] }]], ['delay', 5900, ['pose', 'doozie', 'gasp', [C - 0.6, 2]]]] },
        { voice: 'hienvico', speaker: 'Cô Kính Hiển Vi', text: 'Trong tưởng tượng thì bạn ấy to thế này! Bé rê kính tìm cái miệng tròn, bộ vuốt cong, và đôi chân cuối chĩa ra sau nhé.',
          focus: TO, do: [['size', 'big', 1, 0], ['pose', 'hienvico', 'wave', [C + 1.5, 3]]],
          interactive: { type: 'soi', hint: '🔍 Rê kính tìm ba chỗ', focus: TO, from: [C - 0.3, 1.75, -1.4], targets: [{ at: { at: 'big/mom', d: [0.22, -0.03, 0.12] }, label: 'Miệng tròn', do: [['flap', 'big/mom', 'z', 10, 1.4]] }, { at: { at: 'big/c2A', d: [0.10, -0.32, 0.18] }, label: 'Vuốt cong', do: [['flap', 'big/c2A', 'z', 20, 0.9]] }, { at: { at: 'big/c4A', d: [-0.30, -0.22, 0.16] }, label: 'Chân bám', do: [['flap', 'big/c4A', 'z', 16, 0.9]] }], doneText: '🎉 Tìm đủ cả ba chỗ!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ba đôi trước để bước, đôi cuối chủ yếu để bám cho chắc. Bé chạm từng đôi chân, đếm cùng tớ: hai, bốn, sáu, rồi mấy nhỉ?',
          focus: TO, do: [['size', 'big', 1, 0], ['flap', 'big/mom', 'z', 0], ...di('big', 5, 0.3)],
          interactive: { type: 'tap', hint: '🦶 Chạm từng đôi chân để đếm', focus: TO, seq: true, settleMs: 700, targets: [[1, 2], [2, 4], [3, 6], [4, 8]].map(([n, s]) => ({ at: { at: `big/c${n}A`, d: [n === 4 ? -0.2 : 0.02, -0.16, 0.15] }, size: 70, do: nhac(n, s) })), doneText: '🎉 Tất cả là tám chân!', onDone: [['fx', { at: 'so', d: [0, 0, 0.1] }]] } },
        { voice: 'hienvico', speaker: 'Cô Kính Hiển Vi', text: 'Hết nước thì sao? Bé kéo cho nước rút thật chậm nhé. Ngoài đời phải mất nhiều giờ, khô vội quá thì bạn ấy không kịp co mình.',
          focus: TO, do: [['size', 'big', 1, 0], ...[2, 4, 6, 8].map((s) => ['size', `so/n${s}`, 0.02, 400, 1]), ['delay', 450, ['hide', 'so']], ...di('big', 7, 0.35)],
          interactive: { type: 'slider', hint: '☀️ Kéo thật chậm cho nước rút', from: '💧', to: '☀️', focus: TO, drive: [...khoDi, ['tempo', '', 0.04, 1], ['turn', 'dongc/kim', [0, 0, -1800], [0, 0, 0]], ['turn', 'dongc/kimgio', [0, 0, -150], [0, 0, 0]]], steps: [{ at: 0.3, hint: '🐢 Thân ngắn lại dần' }, { at: 0.65, hint: '🙈 Chân rụt, đầu cũng rụt' }], doneText: '⏸️ Co thành viên tròn, tạm dừng!', onDone: [...dangKho, ['sfx', 'pop', 0.5]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Bạn ấy tự rụt chân rụt đầu, rồi sống chậm tới mức như bấm nút tạm dừng. Bé giữ nút gọi mưa, kiên nhẫn chờ nhé!',
          focus: TO, do: [['hide', 'so'], ['size', 'big', 1, 0], ...dangKho, ['tempo', 0.04, 0], ['turn', 'dongc/kim', [0, 0, 0], 0], ['turn', 'dongc/kimgio', [0, 0, -150], 0]],
          interactive: { type: 'hold', label: '👇 Giữ để gọi mưa', hint: '🌧️ Giữ lâu cho nước thấm dần', window: [0.78, 0.98], ms: 5200, focus: TO, during: [['emit', 'drops', { at: 'be', d: [0, 1.75, 0.25] }, { n: 9, area: [1.2, 0.15, 0.3] }], ['sfx', 'splash', 0.18]], duringMs: 420,
            drive: [...uotLai, ['tempo', '', 1, 0.04], ['turn', 'dongc/kim', [0, 0, -1800], [0, 0, 0]], ['turn', 'dongc/kimgio', [0, 0, -300], [0, 0, -150]]], early: '🙂 Nước chưa thấm đủ, giữ lâu thêm nhé!', late: '😮 Mưa hơi nhiều rồi, thử lại nhé!', doneText: '⏰ Mấy giờ sau, bạn ấy mới cựa mình!', onDone: [...noNot, ['tempo', 1, 0], ...di('big', 14, 0.6), ['fx', { at: 'be', d: [0, 1.4, 0.4] }]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Không lông, không tai, chẳng phải gấu! Bạn ấy khô thì co lại, có nước thì từ từ duỗi ra. Đính chính, đính chính!',
          focus: { target: [C + 0.12, 0.98, -0.8], yaw: 0, pitch: 6, dist: 5.0, fov: 41, up: 0.06 },
          do: [['hide', 'so'], ['size', 'big', 1, 0], ...dangUot, ['tempo', 1, 0], ...di('big', 14, 0.6), ['walk', 'vet', [C - 1.75, 0.35], [C - 1.4, 4], 1.5], ['delay', 700, ['pose', 'vet', 'cheer', [C - 1.4, 4], true]], ['delay', 4300, ['loa', 2400, [C - 1.4, 4]]], ['delay', 4600, ['pose', 'doozie', 'clap', [C - 0.8, 3]]]] },
      ] },
    { id: 's4', title: 'Bản tin tí hon', zone: 'a', light: 'day',
      camera: { target: [A - 0.9, 1.12, -0.5], yaw: 0, pitch: 6, dist: 6.1, fov: 41 }, close: { target: [A - 0.9, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A - 2.45, z: 0.2, yaw: -8 }, com: { x: A - 1.5, z: 0.35, yaw: -10 }, cunkl: { x: A - 0.7, z: 0.4, yaw: -15 }, doozie: { x: A + 0.6, z: 0.1, yaw: -20 }, hienvico: { x: A - 1.95, z: -0.85, yaw: -5 } },
      setup: [...di('gaua', 17, 0.75), ['show', 'gaua'], ['size', 'gaua', 1, 0]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Liếc có một giây mà tớ dám viết cả dòng to tướng! Bé lau giúp tớ tin cũ, nhớ lau sạch cả hai cái tai gấu nhé!',
          do: [['pose', 'vet', 'pointAt', [A - 3.15, 0.9], true], ['delay', 900, ['pose', 'com', 'cheer', [A - 1.6, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin đã kiểm chứng đây!', onDone: [['pose', 'vet', 'cheer', [A - 2.6, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít còn một khúc sai to đùng. Bé chạm vào khúc ấy, rồi chọn điều tụi mình vừa soi thấy nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A - 1.8, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào khúc sai trong tin', words: ['Trốn trong rêu', 'là một bạn', 'gấu thật'], wrongPart: 2, options: ['gấu bông đi lạc', 'tí hon tám chân'], answer: 1, wrong: '🤔 Nhớ lúc mình đếm chân nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'hienvico', speaker: 'Cô Kính Hiển Vi', text: 'Bạn ấy giỏi chờ mưa, nhưng không phải bất tử: có bạn khô rồi không tỉnh lại. Cô trả nhúm rêu về chỗ ẩm, rồi cả đội rửa tay nhé.',
          focus: { target: [A + 0.85, 0.86, -0.7], yaw: 0, pitch: 5, dist: 3.5, fov: 41, up: 0.06 },
          do: [['show', 'nhuma'], ['hold', 'hienvico', 'nhuma'], ['walk', 'hienvico', [A + 0.75, -0.45], [A + 0.5, 3], 2.2], ['walk', 'doozie', [A + 1.55, 0.0], [A + 0.9, 2], 1.6], ['walk', 'cunkl', [A - 1.0, 0.45], [A - 0.4, 3], 1.4], ['delay', 2600, ['pose', 'doozie', 'cheer', [A + 1.2, 3]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Tay sạch rồi, tớ đố bé: gặp một góc vườn trông chẳng có gì, mình nên làm gì nào?',
          do: [['drop', 'hienvico'], ['hide', 'nhuma'], ['walk', 'cunkl', [A - 0.75, 0.5], [A - 0.6, 4], 1.4], ['walk', 'hienvico', [A + 0.45, -0.45], [A, 3], 1.3], ['delay', 1000, ['pose', 'cunkl', 'wave', [A - 0.6, 4], true]]],
          interactive: { type: 'pick', hint: '🌱 Góc vườn trống trơn?', options: ['Cúi xuống nhìn thật kỹ', 'Cạo rêu cho sạch bong'], answer: 0, wrong: '🤔 Cạo hết thì các bạn tí hon ở đâu? Chọn lại nhé!', doneText: '👀 Nhìn kỹ là thấy cả thế giới!', onDone: [['pose', 'cunkl', 'cheer', [A - 0.6, 4]], ['pose', 'vet', 'cheer', [A - 2.3, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Còn hai câu đố tí hon nữa thôi. Bé giải xong là nhận Thẻ Siêu Lạ số ba mươi!',
          do: [['drop', 'hienvico'], ['hide', 'nhuma'], ['pose', 'com', 'cheer', [A - 1.4, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Gấu nước có mấy chân?', options: ['Bốn chân', 'Tám chân', 'Sáu chân'], answer: 1, praise: 'Đúng rồi! Bốn đôi, là tám chân.', hint: 'Nhớ lúc đếm: hai, bốn, sáu, rồi...' },
            { q: 'Rêu khô thì gấu nước làm gì?', options: ['Co tròn lại, chờ nước', 'Bay sang vườn khác', 'Đào một cái giếng'], answer: 0, praise: 'Chính xác! Co tròn lại, chờ nước về.', hint: 'Nhớ viên tròn trên chiếc lá nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ số ba mươi, bạn tí hon mà tin khổng lồ! Ơ, thư từ châu Phi: ở đó có cả một hồ nước màu hồng? Đi xem ngay thôi!',
          do: [['walk', 'vet', [A - 1.55, 0.5], [A - 1.2, 4], 1.8], ['walk', 'com', [A - 2.35, 0.2], [A - 1.6, 3], 1.4], ['delay', 1400, ['loa', 2800, [A - 1.2, 4]]], ['delay', 3800, ['pose', 'doozie', 'gasp', [A + 0.4, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [1.6, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
