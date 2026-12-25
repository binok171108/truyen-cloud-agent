// Chương 35 · Đoàn tàu phun khói xình xịch (Trevithick 1804, Hedley 1813, Robert và George Stephenson, Rainhill 1829; các đoàn tàu bây giờ). Nguồn: facts/ch35.md
// Ba khu trên một lối đá: a bảo tàng tàu ngoài trời (x -13) · b cuộc thi Rainhill (x 0) · c nhà ga xưa và nay (x 13)
// Lửa lò chỉ người lớn trông. Đứng sau vạch vàng, không chơi gần đường ray.
const A = -13, B = 0, C = 13;
const nb = (t) => (globalThis.innerWidth > 640 ? t.replace(/ /g, '\u00a0') : t);
const RK = [B - 0.95, 0.17, -2.75], RS = 1.28;                                    // tàu Rocket trên ray
const ONG = (dx = 0) => [RK[0] + 0.52 * RS + dx, RK[1] + 1.55 * RS, RK[2]];      // miệng ống khói
const THUNG = (k) => ({ at: 'thungthan', d: [-0.09 + k * 0.09, 0.05 + (k === 1 ? 0.03 : 0), (k - 1) * 0.03] });
const LAN = (deg, ms) => [['turn', 'rocket/banhT', [0, 0, -deg], ms], ['turn', 'rocket/banhN', [0, 0, -deg * 2], ms]];
const PHI = (n, dx) => [['emit', 'steam', ONG(dx), { n, area: [0.04, 0.02, 0.04] }]];
// nhà ga: mỗi đoàn tàu một chỗ, trên ba tầng đường ray
const GA = { dauhoi: [C - 2.3, 0.17, -2.5], taudau: [C + 2.5, 0.17, -2.5], taudien: [C - 2.65, 1.32, -4.3], metro: [C + 2.75, 1.32, -4.3], caotoc: [C - 2.3, 2.47, -6.2], demtu: [C + 2.75, 2.58, -6.2] };
const XA = { taudau: 7.5, taudien: -8, metro: 8, caotoc: -9.5, demtu: 9.5 };
const VAO = (k, ms = 1500) => [['show', k], ['move', k, [0, 0, 0], ms, [XA[k], 0, 0]]];
const GOI = (k, x, y, ms) => ({ at: [C + x, y, -1.86], size: 80, do: [...VAO(k, ms), ['delay', ms, ['emit', 'sparkle', [GA[k][0], GA[k][1] + 0.5, GA[k][2] + 0.4], { n: 10, area: [0.9, 0.2, 0.05] }]]] });
const DUNG = (...l) => l.flatMap((k) => [['show', k], ['move', k, [0, 0, 0], 0]]);
export const CHAPTER_SCRIPT = {
  n: 35, id: 'phatminh-ch35', v: 1, icon: '🚂', title: 'Đoàn tàu phun khói xình xịch',
  lesson: 'Phát minh cũ mở đường cho phát minh mới. Bé đi tàu nhớ đứng sau vạch vàng, nắm tay người lớn và đừng chơi gần đường ray nhé!',
  cast: [['george', 'Ông George', 1.13], ['robert', 'Chú Robert', 1.15], ['truongtau', 'Cô trưởng tàu', 1.13]],
  props: {
    maygia: { model: 'dauhoi', zone: 'a', at: [A + 0.75, 0.17, -2.75] },
    rocket: { zone: 'b', at: RK, scale: RS },
    thungthan: { zone: 'b', at: { at: 'banThan', d: [0.38, 0, -0.02] }, scale: 1.05 },
    than1: { model: 'than', zone: 'b', at: { at: 'banThan', d: [-0.52, 0, 0.0] }, scale: 1.25 },
    than2: { model: 'than', zone: 'b', at: { at: 'banThan', d: [-0.31, 0, 0.06] }, rot: [0, 70, 0], scale: 1.25 },
    than3: { model: 'than', zone: 'b', at: { at: 'banThan', d: [-0.1, 0, 0.02] }, rot: [0, 150, 0], scale: 1.25 },
    mohinh: { zone: 'b', at: 'banMau', scale: 1.12 },
    dauhoi: { zone: 'c', at: GA.dauhoi },
    ...Object.fromEntries(['taudau', 'taudien', 'metro', 'caotoc', 'demtu'].map((k) => [k, { zone: 'c', at: GA[k], hidden: true, scale: { taudien: 1.1, metro: 1.1, caotoc: 1.32, demtu: 1.32 }[k] || 1, ...(k === 'taudau' || k === 'metro' || k === 'demtu' ? { rot: [0, 180, 0] } : {}) }])),
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['tulip', -15.68, 1.4, 3, 1.09], ['camTuCau', -10.34, 1.4, -22, 1.11], ['chauHoa', -8.73, -0.79, -17, 0.95], ['huongDuong', -18.18, -1.06, 19, 1.16], ['tho', -18.03, -2.06, -7, 0.95], ['meo', -8.95, -1.86, 31, 0.93], ['tulip', -3.36, 1.2, -1, 1.02], ['camTuCau', 3.04, 1.28, -15, 0.96], ['chauHoa', -3.78, -1.68, -28, 0.96], ['huongDuong', -4.25, -0.65, -33, 0.96], ['tho', 5.33, -0.54, 33, 1.07], ['tulip', 10.42, 1.27, -30, 0.94], ['camTuCau', 15.85, 1.22, 6, 0.97], ['huongDuong', 17.97, -0.84, -25, 1.02], ['meo', 8.02, -0.44, -28, 1.15], ['huongDuong', 8.32, -1.77, 23, 1.09]],
  butterflies: [['Hong', -14.1, 0.9, -0.18, 0.55, 0.9], ['Xanh', -10.89, 0.86, -0.36, 0.55, 0.8], ['Hong', -0.9, 1.07, -0.1, 0.55, 1], ['Vang', 2.04, 0.92, -0.6, 0.55, 0.9], ['Vang', 11.84, 1.02, -0.12, 0.55, 1], ['Xanh', 15.04, 0.91, -0.16, 0.55, 0.9]],
  scenes: [
    { id: 's1', title: 'Ông tàu già ngủ giữa vườn hoa', zone: 'a', light: 'morning',
      camera: { target: [A + 0.1, 1.12, -0.8], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [A, 0.95, -0.6], yaw: 0, pitch: 6, dist: 4.7, fov: 41 },
      startActors: { com: { x: A - 0.55, z: -0.85, yaw: 15 }, doozie: { x: A + 1.65, z: -0.55, yaw: -35 }, gautruc: { x: A - 2.0, z: 0.2, yaw: 40 }, sao: { x: A + 2.7, y: 1.7, z: 0.05, yaw: -30 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Ga Nhỏ hôm nay mở bảo tàng ngoài trời. Một đầu máy hơi nước thật to nằm nghỉ trên đường ray, quanh mình nở đầy hoa.',
          do: [['pose', 'com', 'wave', [A + 0.1, 0.6]], ['pose', 'doozie', 'clap', [A + 1.1, 2]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Ôi, to quá! Ống khói cao ơi là cao. Mà sao ông tàu này chẳng nhả khói, cũng chẳng chạy đi đâu thế nhỉ?',
          do: [['pose', 'com', 'cheer', [A - 0.3, 3], true], ['walk', 'doozie', [A + 0.75, -0.6], [A + 0.3, 1.6], 1.4]] },
        { voice: 'gautruc', speaker: 'Gấu Trúc Mơ Màng', text: 'Oáp... Trang ba mươi lăm sổ tôi ghi: trong bụng tàu có chú voi tắm nước nóng, hơi phì ra từ vòi, thế là tàu chạy!',
          do: [['walk', 'gautruc', [A - 1.3, 0.05], [A - 1.1, 3], 1.5], ['delay', 800, ['hold', 'gautruc', 'so']], ['delay', 900, ['pose', 'gautruc', 'holdShow', [A - 1.1, 3], true]], ['walk', 'com', [A - 0.35, -0.5], [A - 0.8, 1.4], 1.3]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Nước nóng thì đúng được một nửa đấy! Nhưng làm gì có voi. Sách bách khoa kể nước sôi hóa thành hơi, và hơi nước đẩy được cả đoàn tàu.',
          do: [['hold', 'gautruc', 'so'], ['walk', 'doozie', [A + 0.65, -0.25], [A + 0.5, 3], 1.4], ['delay', 600, ['hold', 'doozie', 'bachkhoa']], ['delay', 650, ['pose', 'doozie', 'holdShow', [A + 0.5, 3], true]], ['face', 'com', [A + 0.2, 1.4]]] },
        { voice: 'sao', speaker: 'Sao Ước', text: 'Lấp lánh! Cả nhóm chạy theo ánh sao nhé. Mình tới Rainhill nước Anh, năm 1829, ở đó đang có một cuộc thi tàu hỏa!',
          do: [['fly', 'sao', [A + 0.1, 1.65, 0.35], [A + 0.1, 3]], ['delay', 900, ['fx', [A + 0.1, 1.65, 0.4]]], ['delay', 1000, ['pose', 'com', 'cheer', [A - 0.3, 3]]], ['delay', 1100, ['pose', 'doozie', 'cheer', [A + 0.6, 3]]], ['delay', 1200, ['pose', 'gautruc', 'cheer', [A - 1.2, 3]]]] },
      ] },
    { id: 's2', title: 'Cuộc thi ở Rainhill', zone: 'b', light: 'day',
      camera: { target: [B, 1.16, -0.9], yaw: 0, pitch: 6, dist: 6.6, fov: 41 }, close: { target: [B, 0.98, -0.8], yaw: 0, pitch: 6, dist: 4.9, fov: 41 },
      startActors: { com: { x: B + 0.35, z: -0.1, yaw: -10 }, doozie: { x: B - 2.75, z: -0.1, yaw: 35 }, gautruc: { x: B + 2.95, z: 0.2, yaw: -45 }, george: { x: B + 1.2, z: -0.75, yaw: -15 }, robert: { x: B - 0.55, z: -1.3, yaw: 5 }, sao: { x: B + 2.9, y: 1.8, z: 0.0, yaw: -30 } },
      setup: [['fade', 'mohinh/glassy_hoi', 0, 0], ['turn', 'mohinh/banh', [0, 0, 0], 0]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Cuộc thi tàu đông nghịt người xem! Có chiếc xe còn dùng ngựa bước ở bên trên để kéo đi. Chiếc sơn vàng kia tên là Rocket.',
          do: [['pose', 'robert', 'wave', [B - 0.6, 3]], ['pose', 'george', 'wave', [B + 1.0, 3]], ['delay', 1500, ['pose', 'com', 'wave', [B + 0.2, 2]]]] },
        { voice: 'george', speaker: 'Ông George', text: 'Hai mươi lăm năm trước, ông Trevithick đã cho đầu máy hơi nước chạy trên ray rồi. Còn chiếc Rocket này do con trai ông, Robert, vẽ kiểu và đóng.',
          do: [['pose', 'george', 'cheer', [B + 1.15, 3], true], ['walk', 'com', [B + 0.35, -0.15], [B + 0.7, 1.6], 1.3], ['walk', 'robert', [B + 0.2, -1.15], [B + 0.5, 2], 1.4]] },
        { voice: 'robert', speaker: 'Chú Robert', text: 'Muốn có hơi nước thì phải đun nước thật sôi. Lửa lò rất nóng, để chú trông. Bé bỏ giúp chú ba cục than vào thùng nhé!',
          do: [['walk', 'robert', [B - 0.75, -1.45], [B - 1.0, 1.2], 1.7], ['delay', 1100, ['pose', 'robert', 'pointAt', [B - 1.1, 0.7], true]], ['walk', 'doozie', [B - 2.75, -0.95], [B - 2.1, 0.6], 1.4], ['walk', 'com', [B - 0.15, -0.55], [B - 0.6, 0.8], 1.5]],
          interactive: { type: 'drag', hint: nb('👆 Bỏ than vào thùng gỗ'), settleMs: 900, focus: { target: [B - 1.4, 0.74, -1.2], yaw: 0, pitch: 12, dist: 2.55, fov: 40 },
            items: [0, 1, 2].map((k) => ({ prop: `than${k + 1}`, to: THUNG(k), rot: [0, k * 80, 10], size: 78, do: [['emit', 'dust', THUNG(k), { n: 5, area: [0.05, 0.02, 0.04] }]] })),
            onDone: [['pose', 'robert', 'bendPull', 'thungthan'], ['glow', 'rocket/lua', 1, 900, 0, '#ff9a40'], ['delay', 500, ['emit', 'smoke', ONG(), { n: 12, area: [0.03, 0.02, 0.03] }]], ['delay', 1000, ['emit', 'steam', ONG(), { n: 10, area: [0.03, 0.02, 0.03] }]], ['pose', 'com', 'clap', [B - 0.4, 2]]], doneText: '🔥 Lửa hồng rồi, nước sắp sôi!' } },
        { voice: 'robert', speaker: 'Chú Robert', text: 'Trong nồi có hai mươi lăm ống đồng dẫn khí nóng, nên nước sôi rất nhanh. Hơi nước đẩy pít-tông, pít-tông quay bánh xe. Bé kéo thử mô hình nhé!',
          do: [['walk', 'robert', [B + 1.3, -1.25], [B + 1.7, 1.2], 1.9], ['delay', 1500, ['pose', 'robert', 'pointAt', [B + 1.8, 0.8], true]], ['walk', 'george', [B - 0.75, -0.45], [B + 0.6, 1.0], 1.6], ['walk', 'com', [B + 3.42, -0.95], [B + 2.8, 0.9], 2.4], ['walk', 'gautruc', [B + 4.6, 0.15], 'mohinh', 1.4]],
          interactive: { type: 'slider', from: '💧', to: '🎡', hint: nb('💨 Kéo cho hơi nước đẩy'), focus: { target: [B + 2.3, 0.84, -1.3], yaw: 0, pitch: 9, dist: 2.15, fov: 40 },
            drive: [['fade', 'mohinh/glassy_hoi', 1, 0.05], ['size', 'mohinh/glassy_hoi', [1.75, 1, 1], [0.35, 0.6, 0.6]], ['move', 'mohinh/pit', [0.11, 0, 0], [0, 0, 0]], ['turn', 'mohinh/banh', [0, 0, 180], [0, 0, 0]]],
            steps: [{ at: 0.25, do: [['emit', 'steam', { at: 'mohinh', d: [-0.34, 0.52, 0] }, { n: 5, area: [0.03, 0.02, 0.02] }]], hint: nb('💨 Hơi nước phì ra rồi...') }, { at: 0.65, do: [['emit', 'steam', { at: 'mohinh', d: [-0.34, 0.52, 0] }, { n: 6, area: [0.03, 0.02, 0.02] }]], hint: nb('🎡 Bánh xe quay này!') }],
            onDone: [['emit', 'sparkle', { at: 'mohinh', d: [0.5, 0.3, 0.05] }, { n: 12, area: [0.15, 0.15, 0.02] }], ['pose', 'com', 'cheer', [B + 3.0, 3]], ['pose', 'robert', 'clap', [B + 1.6, 3]]], doneText: '🎡 Hơi đẩy, bánh xe quay tít!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Xình xịch, xình xịch! Chỉ có Rocket chạy trọn cả chặng đua. Lúc nhanh nhất, nó đạt gần năm mươi cây số một giờ, ai cũng reo hò!',
          focus: null,
          do: [['walk', 'robert', [B - 1.35, -0.55], [B - 0.8, 3], 2.2, 'cheer'], ['walk', 'george', [B - 0.5, -0.65], [B - 0.1, 3], 1.6, 'clap'], ['walk', 'com', [B + 0.35, -0.1], [B + 0.3, 3], 1.8, 'cheer'], ['pose', 'doozie', 'cheer', [B - 2.4, 3]], ['walk', 'gautruc', [B + 2.9, 0.1], [B + 2.4, 3], 1.4, 'cheer'],
            ...LAN(1400, 4200), ['move', 'rocket', [4.4, 0, 0], 4200], ...[0, 1, 2, 3, 4, 5, 6, 7].flatMap((k) => PHI(6, 4.4 * (k / 8) ** 1.3).map((c) => ['delay', 200 + k * 480, c]))] },
      ] },
    { id: 's3', title: 'Nhà ga xưa và nay', zone: 'c', light: 'golden',
      camera: { target: [C + 0.05, 1.5, -1.6], yaw: 0, pitch: 6, dist: 7.1, fov: 41 }, close: { target: [C, 1.45, -1.6], yaw: 0, pitch: 6, dist: 6.4, fov: 41 },
      startActors: { com: { x: C - 1.55, z: -0.35, yaw: 20 }, doozie: { x: C - 2.6, z: 0.05, yaw: 35 }, gautruc: { x: C + 2.85, z: 0.2, yaw: -40 }, truongtau: { x: C + 0.75, z: -0.75, yaw: -8 }, sao: { x: C + 3.1, y: 1.9, z: 0.1, yaw: -30 } },
      setup: [...Object.entries(XA).map(([k, x]) => ['move', k, [x, 0, 0], 0])],
      beats: [
        { voice: 'truongtau', speaker: 'Cô trưởng tàu', text: 'Chào các cháu! Bây giờ tàu hơi nước gần như đã nghỉ hưu cả rồi. Mình chỉ còn gặp ở bảo tàng, nhà ga cũ, hay vài chuyến tàu du lịch.',
          do: [['pose', 'truongtau', 'wave', [C + 0.3, 3], true], ['delay', 1600, ['pose', 'com', 'wave', 'truongtau']]] },
        { voice: 'truongtau', speaker: 'Cô trưởng tàu', text: 'Đốt than thì nhiều khói lắm. Ở Việt Nam, đầu máy hơi nước ngừng hẳn từ năm 2003. Bé kéo còi chào ông tàu già nhé!',
          do: [['pose', 'truongtau', 'pointAt', [C - 0.6, 0.6], true], ['walk', 'com', [C - 3.35, -0.75], [C - 2.6, 1.2], 1.5], ['walk', 'doozie', [C - 3.7, 0.1], [C - 2.2, 1.0], 1.5]],
          interactive: { type: 'action_btn', label: '🚂 Kéo còi: tu tu!', runningText: '💨 Tu tu tu...', doneText: '👋 Chào ông tàu già!', ms: 2600, focus: { target: [C - 1.55, 1.0, -1.7], yaw: 0, pitch: 6, dist: 4.1, fov: 40 },
            do: [['turn', 'dauhoi/coi', [0, 0, 10], 200], ['emit', 'steam', { at: 'dauhoi', d: [-0.12, 1.24, 0] }, { ms: 1500, rate: 22, area: [0.02, 0.02, 0.02] }], ['emit', 'notes', { at: 'dauhoi', d: [-0.12, 1.35, 0.1] }, { n: 7, area: [0.2, 0.05, 0.02] }], ['delay', 500, ['emit', 'steam', { at: 'dauhoi', d: [1.08, 1.38, 0] }, { ms: 1300, rate: 14, area: [0.04, 0.02, 0.04] }]], ['delay', 1500, ['turn', 'dauhoi/coi', [0, 0, 0], 200, [0, 0, 10]]], ['delay', 300, ['pose', 'com', 'cheer', [C - 2.8, 3]]]],
            onDone: [['pose', 'doozie', 'wave', [C - 2.8, 3]]] } },
        { voice: 'truongtau', speaker: 'Cô trưởng tàu', text: 'Rồi có tàu chạy dầu đi-ê-den, khỏe mà gọn hơn. Có tàu chạy điện, lấy điện từ sợi dây trên nóc. Bé chạm biển để gọi tàu vào ga nhé!',
          do: [['pose', 'truongtau', 'cheer', [C + 0.6, 3], true], ['walk', 'com', [C - 2.75, -0.35], [C - 1.6, 1.2], 1.4], ['walk', 'doozie', [C - 3.5, 0.1], [C - 2.4, 1.2], 1.4]],
          interactive: { type: 'tap', hint: nb('🔔 Chạm từng biển để gọi tàu'), settleMs: 1900, focus: { target: [C + 0.05, 1.5, -2.2], yaw: 0, pitch: 5, dist: 6.3, fov: 41 },
            targets: [GOI('taudau', 0.45, 1.4, 1500), GOI('taudien', -0.45, 1.78, 1500)], onDone: [...DUNG('taudau', 'taudien')], doneText: '🚆 Tàu dầu và tàu điện vào ga!' } },
        { voice: 'truongtau', speaker: 'Cô trưởng tàu', text: 'Đây là tàu điện metro! Nó chui dưới lòng đất hoặc chạy trên cầu cao, chẳng lo kẹt xe. Hà Nội và Thành phố Hồ Chí Minh đều có rồi đấy!',
          focus: { target: [C + 1.45, 1.4, -2.2], yaw: 0, pitch: 5, dist: 5.2, fov: 41 },
          do: [...DUNG('taudau', 'taudien'), ['delay', 300, ['show', 'metro']], ['delay', 300, ['move', 'metro', [0, 0, 0], 2200, [8, 0, 0]]], ['pose', 'truongtau', 'cheer', [C + 0.3, 3], true], ['walk', 'gautruc', [C + 3.3, -0.3], [C + 2.6, 3], 1.4], ['delay', 1900, ['pose', 'gautruc', 'cheer', [C + 2.7, 3]]]] },
        { voice: 'truongtau', speaker: 'Cô trưởng tàu', text: 'Còn đây là tàu cao tốc, mũi dài như ở trang hai mươi bảy. Và tàu đệm từ: nam châm nâng tàu lên, tàu lướt đi mà không chạm đường ray!',
          do: [...DUNG('taudau', 'taudien', 'metro'), ['pose', 'truongtau', 'waterHigh', [C + 0.6, 3], true], ['walk', 'gautruc', [C + 3.4, -0.2], [C + 2.6, 2], 1.4]],
          interactive: { type: 'tap', hint: nb('🔔 Gọi hai đoàn tàu nhanh nhất'), settleMs: 1700, focus: { target: [C + 0.05, 1.62, -2.4], yaw: 0, pitch: 5, dist: 6.5, fov: 41 },
            targets: [GOI('caotoc', -0.45, 2.16, 1300), GOI('demtu', 0.45, 2.16, 1300)], onDone: [...DUNG('caotoc', 'demtu'), ['pose', 'com', 'cheer', [C - 2.3, 3]], ['pose', 'doozie', 'cheer', [C - 3.0, 3]], ['pose', 'gautruc', 'cheer', [C + 2.9, 3]]], doneText: '🚄 Vút! Cả sáu đoàn tàu về ga rồi!' } },
      ] },
    { id: 's4', title: 'Đứng sau vạch vàng', zone: 'a', light: 'day', travelMs: 6000,
      camera: { target: [A + 0.1, 1.12, -0.7], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [A + 0.1, 0.9, -0.4], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { com: { x: A - 1.15, z: -0.25, yaw: 25 }, doozie: { x: A + 1.3, z: -0.1, yaw: -30 }, gautruc: { x: A + 0.1, z: 0.25, yaw: 0 }, sao: { x: A + 2.6, y: 1.7, z: 0.1, yaw: -30 } },
      beats: [
        { voice: 'gautruc', speaker: 'Gấu Trúc Mơ Màng', text: 'Tôi tỉnh ngủ hẳn rồi! Trong bụng tàu chỉ có nước sôi và hơi nước, làm gì có chú voi nào. Bé xóa hình sai giúp tôi nhé!',
          focus: { target: [A + 0.1, 0.62, 0.45], yaw: 0, pitch: 6, dist: 2.3, fov: 40, up: 0.07 }, do: [['hold', 'gautruc', 'so'], ['pose', 'gautruc', 'holdShow', [A + 0.1, 3]]],
          interactive: { type: 'erase', doneText: '✏️ Trang ba mươi lăm đúng rồi!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Chuẩn luôn! Hơi nước đẩy pít-tông, pít-tông quay bánh xe. Nhiều người cùng làm nên tàu hỏa, rồi tàu mới lại thay cho tàu cũ.',
          do: [['hold', 'gautruc', 'so'], ['so', 'dung'], ['pose', 'gautruc', 'holdShow', [A + 0.1, 3]], ['pose', 'doozie', 'clap', [A + 0.9, 3], true]] },
        { voice: 'com', speaker: 'Cốm', text: 'Chủ nhật này nhà Cốm đi tàu về thăm bà. Cốm muốn ngắm tàu vào ga lắm! Mà đứng chờ ở đâu mới an toàn, bé nhỉ?',
          do: [['hide', 'so'], ['pose', 'com', 'cheer', [A - 0.9, 3], true], ['walk', 'gautruc', [A + 0.15, 0.1], [A - 0.3, 2], 1.4], ['face', 'doozie', [A + 0.4, 2]]],
          interactive: { type: 'pick', hint: '🚉 Khi chờ tàu, mình...', options: ['Ngồi sát đường ray', 'Đứng sau vạch vàng'], answer: 1, wrong: '🛑 Sát đường ray nguy hiểm lắm. Chọn lại nhé!', doneText: '💛 Đúng rồi, nắm tay người lớn nữa!', onDone: [['pose', 'com', 'clap', [A - 0.9, 3]], ['pose', 'gautruc', 'cheer', [A, 3]], ['emit', 'hearts', [A - 1.0, 1.0, -0.1], { n: 5, area: [0.2, 0.05, 0.05] }]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Bé ơi, trả lời hai câu hỏi nhỏ để gấp trang sổ thật đẹp nhé!', do: [['walk', 'gautruc', [A + 0.2, 0.2], [A + 0.2, 5], 1.7, 'cheer'], ['walk', 'com', [A - 1.05, 0.0], [A - 0.9, 5], 1.6, 'cheer'], ['walk', 'doozie', [A + 1.35, 0.1], [A + 1.2, 5], 1.6, 'cheer']],
          interactive: { type: 'quiz', questions: [
            { q: 'Cái gì đẩy bánh xe tàu hơi nước quay?', options: ['Hơi nước đẩy pít-tông', 'Chú voi thổi vòi', 'Gió thổi vào ống khói'], answer: 0, praise: '🎉 Đúng rồi! Nước sôi hóa hơi, hơi đẩy pít-tông!', hint: 'Nhớ mô hình của chú Robert nhé!' },
            { q: 'Bây giờ muốn gặp tàu hơi nước thì tới đâu?', options: ['Dưới đáy biển', 'Trên Mặt Trăng', 'Bảo tàng hay tàu du lịch'], answer: 2, praise: '🎉 Giỏi lắm! Tàu hơi nước nghỉ hưu gần hết rồi!', hint: 'Nhớ lời cô trưởng tàu nhé!' } ] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Trang ba mươi lăm đã gấp lại ngay ngắn. Hẹn bé ở trang sau, nơi có một cỗ xe chẳng cần than, chỉ cần đôi chân của bé!',
          do: [['pose', 'gautruc', 'cheer', [A + 0.2, 3]], ['pose', 'com', 'clap', [A - 0.9, 3]], ['pose', 'doozie', 'cheer', [A + 1.2, 3]], ['fx', [A + 0.1, 1.4, 0.4]], ['emit', 'confetti', [A + 0.1, 1.8, 0.3], { n: 24, area: [0.8, 0.1, 0.2] }]] },
      ] },
  ],
};
