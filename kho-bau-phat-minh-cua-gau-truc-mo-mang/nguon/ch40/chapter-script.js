// Chương 40 · Điện thoại di động (Martin Cooper và cả đội, ngày 3 tháng 4 năm 1973; ô sóng: đội của Joel Engel). Nguồn: facts/ch40.md
// Ba khu trên một lối đi: a bữa cơm ngoài vườn (x -12,5) · b vỉa hè New York năm 1973 (x 0) · c đồi cột sóng, những ô sáu cạnh (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const DOC = globalThis.innerHeight > globalThis.innerWidth;   // màn hình dọc: máy quay lùi xa hơn
const nb = (t) => (globalThis.innerWidth > 640 ? t.replace(/ /g, '\u00a0') : t);
const O = (k) => [1, 2, 3].flatMap((i) => [[i === k ? 'show' : 'hide', `song${i}`], [i === k ? 'show' : 'hide', `vien${i}`]]);   // ô nào đang giữ cuộc gọi
const NHAY = (k) => [...O(k), ['size', `song${k}`, 1, 420, 0.3], ['emit', 'sparkle', { at: `cot${k}`, d: [0, 0, 0.2] }, { n: 10, area: [0.3, 0.2, 0.05] }]];
const DAT = [[C - 3.0, 0.14, -2.28], [C - 0.85, 0.14, -2.28], [C + 0.5, 0.14, -2.28], [C + 2.6, 0.14, -2.4]];
const TIA = (t) => [['delay', t, ['put', 'tia', [C - 3.48, 0.14, -2.4], [0, 0, 0], 0]], ...DAT.map((p, i) => ['delay', t + 60 + i * 420, ['put', 'tia', p, [0, 0, 0], 420, 0]]), ['delay', t + 1800, ['emit', 'sparkle', 'cot3', { n: 8 }]], ['delay', t + 1800, ['hide', 'tia']]];
const ke = (k) => ({ at: 'banMay', d: [-0.72 + 0.48 * k, 0.06, -0.02] }), tam = (x) => ({ at: 'banTam', d: [x, 0, 0] });
const MAY = ['mayxe', 'mayday', 'mayman', 'maymong'], TAM = [0.26, -0.72, 0.72, -0.22];
const BAM = (k) => ({ at: `maygach/p${k}`, size: 74, do: [['move', `maygach/p${k}`, [0, 0, -0.012], 110], ['glow', `maygach/p${k}`, 0.9, 120], ['emit', 'notes', { at: 'maygach', d: [0, 0.45, 0.1] }, { n: 3 }], ['delay', 170, ['move', `maygach/p${k}`, [0, 0, 0], 150, [0, 0, -0.012]]], ['delay', 420, ['glow', `maygach/p${k}`, 0, 300, 0.9]]] });
export const CHAPTER_SCRIPT = {
  n: 40, id: 'phatminh-ch40', v: 2, icon: '📱', title: 'Chiếc điện thoại rời khỏi sợi dây',
  lesson: 'Điện thoại giúp ta gọi cho người ở xa. Còn người ngồi ngay bên cạnh thì mình cất máy đi, nhìn nhau và trò chuyện nhé!',
  cast: [['bo', 'Bố của Cốm', 1.28], ['cooper', 'Chú Cooper', 1.15], ['engel', 'Chú Engel', 1.13], ['co', 'Cô qua đường', 1.1]],
  calls: { tayBo: ({ cast }) => tayNguoiLon(cast) },   // Bố tay dài hơn các bạn nhỏ, xem cuối file
  props: {
    dtbo: { zone: 'a', at: { at: 'banAn', d: [0.62, 0.03, -0.2] }, rot: [-80, 0, 0], model: 'maymong', scale: 0.8, hold: { offset: [0, 0.03, 0.17], euler: [-28, 180, 0] } },
    ro: { zone: 'a', at: { at: 'banAn', d: [0.98, 0, 0.13] } },
    maygach: { zone: 'b', at: { at: 'banPho', d: [0.06, 0, 0] }, rot: [0, 172, 0], off: ['pingan'], hold: { socket: 'L', offset: [0, -0.06, 0.06], euler: [0, 0, 8] } },
    pin: { zone: 'b', at: { at: 'banPho', d: [-0.36, 0.1, 0.1] }, rot: [0, 12, 0] },
    ongnghe: { zone: 'b', at: { at: 'banJoel', d: [-0.2, 0.105, 0.03] }, hold: { socket: 'L', offset: [0, 0.02, 0.03], euler: [0, 0, 70] } },
    xebuyt: { zone: 'c', at: [C - 4.75, 0.06, -1.78] },
    song1: { zone: 'c', at: 'cot1', hidden: true, scale: 0.8 }, song2: { zone: 'c', at: 'cot2', hidden: true, scale: 0.8, model: 'song1' }, song3: { zone: 'c', at: 'cot3', hidden: true, scale: 0.8, model: 'song1' },
    vien1: { zone: 'c', at: [C - 3.9, 0.03, -1.78], hidden: true }, vien2: { zone: 'c', at: [C - 0.85, 0.03, -1.78], hidden: true, model: 'vien1' }, vien3: { zone: 'c', at: [C + 2.2, 0.03, -1.78], hidden: true, model: 'vien1' },
    tia: { zone: 'c', at: [C - 3.48, 0.14, -2.4], hidden: true },
    mayxe: { zone: 'c', at: tam(TAM[0]) }, mayday: { zone: 'c', at: tam(TAM[1]), model: 'maygach', scale: 0.62, off: ['pingan'] }, mayman: { zone: 'c', at: tam(TAM[2]) }, maymong: { zone: 'c', at: tam(TAM[3]) },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['tulip', -16.01, 1.34, 22, 1.15], ['camTuCau', -9.98, 1.34, -17, 0.99], ['chauHoa', -8.72, -1.98, 21, 0.99], ['huongDuong', -7.55, -0.35, 8, 1.05], ['tho', -7.7, -2.73, 10, 0.94], ['binhTuoi', -16, -1.19, -23, 1.08], ['meo', -17.68, -1.05, 31, 0.98], ['tulip', -2.95, 1.21, 24, 0.93], ['camTuCau', 3.68, 1.25, 27, 1.16], ['tulip', 8.94, 1.39, -3, 1.09], ['camTuCau', 16.09, 1.35, -6, 0.93], ['chauHoa', 17.27, -2.62, 14, 1.01]],
  butterflies: [['Vang', -16.2, 1.2, -0.5, 0.45, 0.8], ['Hong', -8.3, 1.25, -0.6, 0.45, 0.8], ['Xanh', 18.4, 1.2, -0.5, 0.45, 0.9]],
  scenes: [
    { id: 's1', title: 'Bữa cơm và chiếc điện thoại', zone: 'a', light: 'golden',
      camera: { target: [A + 0.1, 1.1, -0.8], yaw: 0, pitch: 7, dist: 6.3, fov: 41 }, close: { target: [A + 0.35, 0.92, -0.8], yaw: 0, pitch: 7, dist: 4.5, fov: 41 },
      startActors: { bo: { x: A + 0.72, z: -1.62, yaw: 0 }, com: { x: A + 1.92, z: -0.5, yaw: -40 }, doozie: { x: A - 1.22, z: -0.48, yaw: 40 }, gautruc: { x: A - 2.0, z: 0.2, yaw: 50 }, sao: { x: A + 2.6, y: 1.65, z: 0.1, yaw: -30 } },
      setup: [['call', 'tayBo']],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Chiều nay, nhà Cốm dọn cơm ngoài vườn. Canh còn bốc khói, ai cũng có mặt đủ rồi, chỉ có bố cứ mải nhìn điện thoại.',
          do: [['hold', 'bo', 'dtbo'], ['pose', 'bo', 'holdShow', [A + 0.6, 3]], ['emit', 'steam', 'canh', { ms: 6000, rate: 3, area: [0.08, 0.01, 0.06] }], ['delay', 1500, ['pose', 'com', 'wave', [A + 1.2, 2]]], ['delay', 2600, ['pose', 'doozie', 'inspectGlasses', [A - 0.4, 2]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Bố ơi, canh nguội mất! Mà lạ ghê, điện thoại của bố chẳng có sợi dây nào, sao cầm đi khắp vườn vẫn gọi được nhỉ?',
          focus: { target: [A + 0.72, 0.98, -1.0], yaw: 0, pitch: 7, dist: 3.5, fov: 40 },
          do: [['hold', 'bo', 'dtbo'], ['pose', 'com', 'pointAt', [A + 1.2, 2.2], true], ['pose', 'bo', 'holdShow', [A + 0.7, 3]], ['pose', 'doozie', 'idle', [A - 0.3, 2]]] },
        { voice: 'gautruc', speaker: 'Gấu Trúc Mơ Màng', text: 'Oáp... Trang bốn mươi sổ tôi ghi: điện thoại di động là điện thoại để bàn mọc ra hai cái chân, nên ta đi đâu nó cũng chạy theo!',
          do: [['walk', 'gautruc', [A - 0.25, 0.1], [A - 0.05, 3], 1.7], ['delay', 1000, ['hold', 'gautruc', 'so']], ['delay', 1100, ['pose', 'gautruc', 'holdShow', [A - 0.05, 3], true]], ['walk', 'doozie', [A - 1.15, -0.45], [A - 0.4, 2], 1.3], ['walk', 'com', [A + 1.55, -0.35], [A + 0.8, 1.8], 1.3]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Làm gì có chân! Sách bách khoa kể chiếc máy cầm tay đầu tiên to gần bằng cái hộp giày, và luôn có những cột thật cao đứng ra giúp nó.',
          do: [['hold', 'gautruc', 'so'], ['walk', 'doozie', [A + 0.75, -0.12], [A + 0.7, 3], 1.7], ['delay', 1100, ['hold', 'doozie', 'bachkhoa']], ['delay', 1150, ['pose', 'doozie', 'holdShow', [A + 0.7, 3], true]], ['walk', 'com', [A + 1.65, -0.35], [A + 1.2, 2.4], 1.3]] },
        { voice: 'sao', speaker: 'Sao Ước', text: 'Lấp lánh! Cả nhóm chạy theo ánh sao nhé. Mình tới thành phố New York, một ngày đầu tháng tư năm 1973!',
          do: [['fly', 'sao', [A + 0.25, 1.75, 0.3], [A + 0.25, 3]], ['delay', 900, ['fx', [A + 0.25, 1.75, 0.35]]], ['delay', 1000, ['pose', 'com', 'cheer', [A + 1.6, 3]]], ['delay', 1100, ['pose', 'doozie', 'cheer', [A + 0.7, 3]]], ['delay', 1200, ['pose', 'gautruc', 'cheer', [A - 0.3, 3]]], ['delay', 1200, ['pose', 'bo', 'wave', [A + 0.4, 3]]]] },
      ] },
    { id: 's2', title: 'Cuộc gọi giữa phố đông', zone: 'b', light: 'day',
      camera: { target: [B - 0.1, 1.22, -0.9], yaw: 0, pitch: 7, dist: 6.6, fov: 41 }, close: { target: [B + 0.3, 1.0, -0.8], yaw: 0, pitch: 6, dist: 4.7, fov: 41 },
      startActors: { com: { x: B - 1.0, z: 0.0, yaw: 30 }, doozie: { x: B + 1.4, z: -0.05, yaw: -35 }, gautruc: { x: B - 1.85, z: 0.22, yaw: -25 }, cooper: { x: B - 0.38, z: -0.8, yaw: 20 }, engel: { x: B + 4.4, z: -0.72, yaw: -20 }, co: { x: B - 2.6, z: -0.8, yaw: 25 }, sao: { x: B + 2.3, y: 1.7, z: 0.2, yaw: -30 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Hồi ấy đã có điện thoại gắn trên xe hơi. Nhưng bộ máy nặng tới ba mươi sáu ký, chiếm gần hết cốp xe, chẳng ai xách đi dạo được!',
          do: [['pose', 'gautruc', 'pointAt', [B - 3.2, 1.6]], ['emit', 'sparkle', 'copxe', { n: 14, area: [0.15, 0.1, 0.1] }], ['delay', 1600, ['pose', 'co', 'gasp', [B - 2.6, 3]]], ['delay', 2200, ['pose', 'cooper', 'wave', [B - 0.2, 3]]], ['delay', 2400, ['focus', { target: [B - 3.1, 0.86, -0.9], yaw: 0, pitch: 8, dist: 3.3, fov: 41 }]]] },
        { voice: 'cooper', speaker: 'Chú Cooper', text: 'Chào các cháu, chú là Martin Cooper! Cả đội chú làm ra chiếc máy cầm tay này, nặng hơn một ký. Bé lắp cục pin vào lưng máy giúp chú nhé!',
          do: [['put', 'maygach', { at: 'banPho', d: [0.06, 0, 0] }, [0, 172, 0], 0], ['hide', 'maygach/pingan'], ['show', 'pin'], ['pose', 'cooper', 'pointAt', [B + 0.2, 1.4], true], ['walk', 'doozie', [B + 1.42, -0.75], [B + 0.95, 1.4], 1.3], ['walk', 'com', [B - 1.02, -0.62], [B - 0.4, 1.4], 1.3]],
          interactive: { type: 'drag', hint: nb('🔋 Kéo cục pin vào lưng máy'), settleMs: 900, focus: { target: [B + 0.35, 0.86, -0.85], yaw: 0, pitch: 7, dist: 2.35, fov: 40 },
            items: [{ prop: 'pin', to: { at: 'banPho', d: [0.05, 0.2, 0.1] }, rot: [0, -8, 0], size: 88, goalSize: 84, do: [['hide', 'pin'], ['show', 'maygach/pingan'], ['emit', 'sparkle', { at: 'banPho', d: [0.05, 0.22, 0.14] }, { n: 12 }]] }],
            onDone: [['hide', 'pin'], ['show', 'maygach/pingan'], ['put', 'maygach', { at: 'banPho', d: [0.06, 0, 0] }, [0, -6, 0], 800, 0.05], ['pose', 'cooper', 'cheer', [B, 3]], ['pose', 'com', 'clap', [B - 0.4, 3]]], doneText: '🔋 Cạch! Máy có điện rồi!' } },
        { voice: 'cooper', speaker: 'Chú Cooper', text: 'Giờ chú gọi cho anh Joel Engel, người đang thi tài với đội chú. Bé bấm ba phím sáng màu giúp chú nào!',
          do: [['hide', 'pin'], ['show', 'maygach/pingan'], ['put', 'maygach', { at: 'banPho', d: [0.06, 0, 0] }, [0, -6, 0], 0], ['pose', 'cooper', 'pointAt', [B + 0.2, 1.4], true]],
          interactive: { type: 'tap', seq: true, hint: nb('👆 Bấm ba phím sáng màu'), settleMs: 1100, focus: { target: [B + 0.38, 0.84, -0.85], yaw: 0, pitch: 6, dist: 2.15, fov: 40 }, targets: [BAM(1), BAM(2), BAM(3)],
            onDone: [['emit', 'notes', 'ongnghe', { n: 8 }], ['turn', 'ongnghe', [0, 0, 7], 120], ['delay', 130, ['turn', 'ongnghe', [0, 0, -7], 140, [0, 0, 7]]], ['delay', 280, ['turn', 'ongnghe', [0, 0, 0], 120, [0, 0, -7]]], ['pose', 'cooper', 'cheer', [B, 3]]], doneText: '📞 Reng reng! Máy bên kia đổ chuông!' } },
        { voice: 'cooper', speaker: 'Chú Cooper', text: 'A lô, anh Joel phải không? Tôi đang gọi cho anh bằng điện thoại cầm tay đấy, đứng ngay giữa vỉa hè đây này!',
          focus: { target: [B + 1.95, 1.08, -0.7], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
          do: [['hold', 'cooper', 'maygach'], ['pose', 'cooper', 'wave', [B + 0.2, 3], true], ['hold', 'engel', 'ongnghe'], ['pose', 'engel', 'wave', [B + 4.0, 3]], ['delay', 2600, ['pose', 'engel', 'gasp', [B + 4.0, 3]]], ['walk', 'doozie', [B + 1.5, -0.35], [B + 1.2, 3], 1.4, 'gasp'], ['walk', 'com', [B + 0.62, -0.05], [B + 0.4, 2.4], 1.5, 'clap']] },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Người qua đường ngoái nhìn mãi! Máy nói chừng ba mươi lăm phút là hết pin, rồi phải sạc tới mười giờ. Khoảng mười năm sau, máy mới được bán ra.',
          focus: { target: [B - 0.75, 1.02, -0.8], yaw: 0, pitch: 6, dist: 4.2, fov: 41 },
          do: [['hold', 'cooper', 'maygach'], ['pose', 'cooper', 'holdShow', [B - 0.3, 3]], ['walk', 'co', [B - 1.15, -0.42], [B - 0.8, 2.4], 1.7, 'gasp'], ['walk', 'gautruc', [B - 2.55, -0.05], [B - 1.8, 2.6], 1.2, 'cheer'], ['walk', 'com', [B + 0.5, -0.3], [B + 0.1, 3], 1.3, 'cheer']] },
      ] },
    { id: 's3', title: 'Những ô sóng chuyền tay nhau', zone: 'c', light: 'golden',
      camera: { target: [C + 0.2, 1.3, -1.2], yaw: 0, pitch: 9, dist: 6.8, fov: 41 }, close: { target: [C, 1.0, -1.0], yaw: 0, pitch: 7, dist: 5.0, fov: 41 },
      startActors: { engel: { x: C - 1.0, z: -0.3, yaw: 10 }, cooper: { x: C + 0.35, z: -0.35, yaw: -10 }, com: { x: C - 2.2, z: 0.05, yaw: 35 }, doozie: { x: C + 1.7, z: 0.0, yaw: -30 }, gautruc: { x: C + 2.75, z: 0.2, yaw: -35 }, sao: { x: C + 3.0, y: 1.8, z: 0.2, yaw: -30 } },
      setup: [...O(0), ['move', 'xebuyt', [0, 0, 0], 0], ['hide', 'tia']],
      beats: [
        { voice: 'engel', speaker: 'Chú Engel', text: 'Đội chú cũng góp một ý hay! Tụi chú vẽ thành phố thành nhiều ô sáu cạnh như tổ ong, mỗi ô có một cột sóng riêng.',
          do: [['pose', 'engel', 'cheer', [C - 0.8, 3], true], ['pose', 'cooper', 'clap', [C + 0.1, 3]], ['delay', 1400, ['show', 'vien1']], ['delay', 1900, ['show', 'vien2']], ['delay', 2400, ['show', 'vien3']], ['delay', 2500, ['pose', 'com', 'gasp', [C - 1.8, 3]]]] },
        { voice: 'engel', speaker: 'Chú Engel', text: 'Cô trên xe buýt đang gọi điện. Xe sắp ra khỏi ô này thì cột ở ô bên kia đón lấy cuộc gọi. Bé kéo cho xe chạy xem nhé!',
          do: [...O(1), ['move', 'xebuyt', [0, 0, 0], 0], ['walk', 'engel', [C + 2.95, -0.25], [C + 2.4, 2.6], 2.4], ['delay', 2000, ['pose', 'engel', 'pointAt', [C + 1.6, 0.6], true]], ['walk', 'cooper', [C + 3.7, -0.05], [C + 2.4, 1.2], 2.2], ['walk', 'com', [C - 5.2, 0.0], [C - 4.4, 2.6], 2.4], ['walk', 'doozie', [C - 4.4, 0.4], [C - 4.0, 3], 3.4], ['walk', 'gautruc', [C + 4.6, 0.25], [C + 2.4, 0.6], 1.6]],
          interactive: { type: 'slider', from: '🚌', to: '📡', hint: nb('🚌 Kéo cho xe buýt chạy qua các ô'), focus: { target: [C - 0.75, 1.5, -1.9], yaw: 0, pitch: 10, dist: DOC ? 9.2 : 6.0, fov: 41 },
            drive: [['move', 'xebuyt', [7.6, 0, 0], [0, 0, 0]]], steps: [{ at: 0.3, do: NHAY(2), hint: nb('📡 Cột thứ hai đón cuộc gọi rồi!') }, { at: 0.7, do: NHAY(3), hint: nb('📡 Tới lượt cột thứ ba!') }],
            onDone: [...O(3), ['move', 'xebuyt', [7.6, 0, 0], 0], ['pose', 'engel', 'cheer', [C + 2.4, 3]], ['pose', 'com', 'cheer', [C - 4.4, 3]]], doneText: '💛 Cuộc gọi không hề bị ngắt!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'À, hiểu rồi! Điện thoại chỉ gửi sóng tới cột gần nhất thôi. Từ đó, tiếng nói chạy tiếp trong dây cáp dưới đất, sang cột ở gần người nghe!',
          focus: { target: [C - 1.1, 1.15, -1.5], yaw: 0, pitch: 9, dist: 5.0, fov: 41 },
          do: [['move', 'xebuyt', [7.6, 0, 0], 0], ...O(1), ['delay', 1900, ['show', 'song3']], ['delay', 1900, ['show', 'vien3']], ['walk', 'doozie', [C - 2.4, 0.0], [C - 2.1, 3], 2.2], ['delay', 1000, ['pose', 'doozie', 'cheer', [C - 2.1, 3], true]], ['walk', 'com', [C - 3.75, -0.05], [C - 3.2, 3], 2.0], ['walk', 'engel', [C + 0.6, -0.15], [C + 0.2, 3], 2.0, 'clap'], ...TIA(1300), ...TIA(4200)] },
        { voice: 'com', speaker: 'Cốm', text: 'Thế rồi máy cứ nhỏ dần, nhỏ dần! Bé xếp bốn chiếc theo thứ tự từ xưa tới nay nhé, bộ máy trên xe hơi to nhất đứng đầu tiên!',
          do: [...O(0), ['hide', 'tia'], ['walk', 'com', [C + 3.55, 0.0], [C + 4.0, 3], 4.4], ['delay', 1900, ['pose', 'com', 'pointAt', [C + 4.3, 1.6], true]], ['walk', 'doozie', [C + 1.9, 0.0], [C + 3.0, 1.6], 3.4], ['walk', 'cooper', [C + 2.9, -0.3], [C + 4.0, 1.5], 1.4], ['walk', 'engel', [C + 1.3, -0.2], [C + 3.0, 1.6], 1.7], ['walk', 'gautruc', [C + 6.45, 0.05], [C + 5.4, 2.2], 1.8]],
          interactive: { type: 'drag', seq: true, hint: nb('👆 Xếp máy từ xưa tới nay'), settleMs: 900, focus: { target: [C + 4.8, 0.76, -1.0], yaw: 0, pitch: 9, dist: 2.45, fov: 40 },
            items: MAY.map((m, k) => ({ prop: m, to: ke(k), rot: [0, 0, 0], size: 84, goalSize: 76, grab: [0, 0.12, 0], do: [['emit', 'sparkle', { at: 'banMay', d: [-0.72 + 0.48 * k, 0.2, 0.1] }, { n: 8 }]] })),
            onDone: [...MAY.map((m, k) => ['put', m, ke(k), [0, 0, 0], 0]), ['pose', 'com', 'cheer', [C + 4.0, 3]], ['pose', 'cooper', 'clap', [C + 3.6, 3]]], doneText: '📱 To như cái hộp rồi mỏng như lát bánh!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Máy đầu tiên chỉ biết gọi, máy bây giờ còn chụp ảnh, chỉ đường. Hai đội ngày ấy thi nhau, và cả hai đều góp phần làm nên chiếc điện thoại này!',
          focus: { target: [C + 3.35, 1.05, -0.7], yaw: 0, pitch: 6, dist: 4.6, fov: 41 },
          do: [...MAY.map((m, k) => ['put', m, ke(k), [0, 0, 0], 0]), ['walk', 'cooper', [C + 3.08, 0.02], [C + 2.9, 3], 1.3, 'cheer'], ['walk', 'engel', [C + 2.35, -0.15], [C + 2.7, 3], 1.4, 'cheer'], ['walk', 'com', [C + 4.35, -0.05], [C + 3.8, 3], 1.5, 'clap'], ['walk', 'doozie', [C + 1.45, 0.0], [C + 2.0, 3], 1.4, 'clap'], ['walk', 'gautruc', [C + 5.35, 0.0], [C + 4.8, 3], 1.5, 'cheer'], ['delay', 1500, ['emit', 'star', [C + 2.8, 1.5, 0.1], { n: 12 }]]] },
      ] },
    { id: 's4', title: 'Chiếc điện thoại đi ngủ', zone: 'a', light: 'dusk', travelMs: 5800,
      camera: { target: [A + 0.2, 1.1, -0.6], yaw: 0, pitch: 7, dist: 6.0, fov: 41 }, close: { target: [A + 0.35, 0.94, -0.5], yaw: 0, pitch: 7, dist: 4.5, fov: 41 },
      startActors: { bo: { x: A + 0.6, z: -1.62, yaw: 0 }, com: { x: A + 1.75, z: -0.4, yaw: -30 }, doozie: { x: A - 1.05, z: -0.3, yaw: 40 }, gautruc: { x: A + 0.3, z: 0.25, yaw: 0 }, sao: { x: A + 2.6, y: 1.65, z: 0.1, yaw: -30 } },
      setup: [['call', 'tayBo'], ['reset', 'dtbo']],
      beats: [
        { voice: 'gautruc', speaker: 'Gấu Trúc Mơ Màng', text: 'Tôi tỉnh ngủ hẳn rồi! Điện thoại đâu có chân, nó nhờ sóng và những cột cao cơ mà. Bé xóa hai cái chân kỳ cục ấy giúp tôi nhé!',
          focus: { target: [A + 0.3, 0.62, 0.45], yaw: 0, pitch: 6, dist: 2.3, fov: 40, up: 0.07 }, do: [['hold', 'gautruc', 'so'], ['pose', 'gautruc', 'holdShow', [A + 0.3, 3]]],
          interactive: { type: 'erase', doneText: '✏️ Trang bốn mươi đúng rồi!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Chuẩn luôn! Trang bốn mươi giờ ghi: điện thoại gửi sóng tới cột gần nhất, các cột chuyền cuộc gọi cho nhau, nên vừa đi vừa nói được.',
          do: [['hold', 'gautruc', 'so'], ['so', 'dung'], ['pose', 'gautruc', 'holdShow', [A + 0.3, 3]], ['pose', 'doozie', 'clap', [A - 0.7, 3], true]] },
        { voice: 'bo', speaker: 'Bố của Cốm', text: 'Bố xin lỗi cả nhà nhé, bố mải xem quá! Bé ơi, tới giờ ăn cơm rồi, bố nên để chiếc điện thoại này ở đâu?',
          do: [['hide', 'so'], ['hold', 'bo', 'dtbo'], ['pose', 'bo', 'holdShow', [A + 0.7, 3], true], ['walk', 'gautruc', [A - 1.0, -0.12], [A + 0.2, 2.2], 1.6], ['walk', 'doozie', [A - 1.55, -0.5], [A - 0.2, 2], 1.4], ['walk', 'com', [A + 1.95, -0.5], [A + 1.2, 1.8], 1.4]],
          interactive: { type: 'pick', hint: '🍚 Bố nên...', options: ['Cất vào rổ, cùng trò chuyện', 'Cầm xem suốt bữa ăn'], answer: 0, wrong: '🍚 Thế thì ai nghe Cốm kể chuyện? Chọn lại nhé!', focus: { target: [A + 1.02, 0.98, -1.25], yaw: 0, pitch: 7, dist: 2.75, fov: 40 },
            doneText: '💛 Cất máy đi, nhìn nhau cười!', doneSay: 'Đúng rồi! Tới bữa ăn, cả người lớn cũng cất điện thoại đi, nhìn nhau và trò chuyện nhé.',
            onDone: [['put', 'dtbo', { at: 'banAn', d: [0.98, 0.075, 0.13] }, [-64, 0, 14], 800, 0.2], ['delay', 500, ['pose', 'bo', 'cheer', [A + 0.8, 3]]], ['delay', 700, ['emit', 'hearts', { at: 'banAn', d: [0.5, 0.5, 0.2] }, { n: 9 }]], ['pose', 'com', 'cheer', [A + 1.6, 3]], ['emit', 'steam', 'canh', { ms: 5000, rate: 4, area: [0.08, 0.01, 0.06] }]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Bé ơi, trả lời hai câu hỏi nhỏ để gấp trang sổ thật đẹp nhé!', do: [['put', 'dtbo', { at: 'banAn', d: [0.98, 0.075, 0.13] }, [-64, 0, 14], 0], ['walk', 'gautruc', [A + 0.3, 0.12], [A + 0.3, 5], 1.5, 'cheer'], ['walk', 'com', [A + 1.6, 0.0], [A + 1.4, 5], 1.4, 'cheer'], ['walk', 'doozie', [A - 0.95, 0.0], [A - 0.8, 5], 1.4, 'cheer'], ['pose', 'bo', 'clap', [A + 0.7, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Khi mình gọi, điện thoại di động gửi sóng tới đâu?', options: ['Tới Mặt Trăng', 'Tới cột sóng gần nhất', 'Tới tổ chim'], answer: 1, praise: '🎉 Đúng rồi! Rồi cột chuyền tiếp đi!', hint: 'Nhớ chiếc xe buýt chạy qua các ô nhé!' },
            { q: 'Chiếc máy cầm tay đầu tiên to cỡ nào?', options: ['Bằng hạt đậu', 'Bằng ngôi nhà', 'Gần bằng hộp giày'], answer: 2, praise: '🎉 Giỏi lắm! Nặng hơn một ký lận!', hint: 'Nhớ chiếc máy bé lắp pin cho chú Cooper nhé!' } ] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Trang bốn mươi đã gấp lại ngay ngắn. Hẹn bé ở trang cuối cùng, nơi Cốm giấu một điều bất ngờ thật lớn muốn khoe với bé!',
          do: [['pose', 'gautruc', 'cheer', [A + 0.3, 3]], ['pose', 'com', 'wave', [A + 1.4, 3]], ['pose', 'doozie', 'cheer', [A - 0.8, 3]], ['pose', 'bo', 'wave', [A + 0.7, 3]], ['fx', [A + 0.3, 1.45, 0.4]], ['emit', 'confetti', [A + 0.3, 1.8, 0.3], { n: 24, area: [0.8, 0.1, 0.2] }]] },
      ] },
  ],
};

// Tay Bố khi cầm đồ, reo, vỗ tay: lấy nguyên từ shared/nguoilon.js của truyện Kho Báu Chữ Nghĩa. Để trong chương này vì chỉ chương này có Bố và trang xem thử đã đủ 512 file.
function tayNguoiLon(cast) {
  if (cast.__tayNguoiLon) return; cast.__tayNguoiLon = true;
  const HAND = [.0335, -.0950, .0660], LON = { bo: [HAND, .056] }, AWAY = new Set(['reachTouch', 'pointAt', 'bendPull']);      // where the hand is, seen from the shoulder, and how deep the body is
  const q = new pc.Quat(), o = new pc.Quat(), pq = new pc.Quat(), Y = new pc.Quat(), r = new pc.Vec3(), d = new pc.Vec3(), c = new pc.Vec3(), up = new pc.Vec3(), rt = new pc.Vec3(), fw = new pc.Vec3(), m = new pc.Vec3();
  const turn = (b, x, y, z) => { if (!b) return; q.setFromEulerAngles(x, y, z); o.mul2(q, b.bq); b.e.setLocalRotation(o); };
  // size of a thing as it is held: middle (from its own origin) and half sizes, in the holder's axes
  function sizeOf(h) {
    if (h.lon) return h.lon; const e = h.ent, was = e.getRotation().clone(), p = e.getPosition(), box = new pc.BoundingBox(); let n = 0; q.setFromEulerAngles(h.euler[0], h.euler[1], h.euler[2]); e.setRotation(q);
    for (const c0 of e.findComponents('render')) for (const mi of c0.meshInstances || []) { if (n++) box.add(mi.aabb); else box.copy(mi.aabb); }
    h.lon = n ? { m: box.center.clone().sub(p), h: box.halfExtents.clone(), k: 0 } : { none: true }; e.setRotation(was); return h.lon;
  }
  // swing an arm (it has no elbow) so that the hand points at a place in the world
  function aim(b, s, at, H) {
    pq.copy(b.e.parent.getRotation()).invert(); d.sub2(at, b.e.getPosition()).normalize(); pq.transformVector(d, d); r.set(s * H[0], H[1], H[2]).normalize(); b.bq.transformVector(r, r);
    c.cross(r, d); q.set(c.x, c.y, c.z, 1 + r.dot(d)).normalize(); o.mul2(q, b.bq); b.e.setLocalRotation(o);
  }
  function carry(a, dt) {
    const h = a.heldProp, A = a.bones.armA, B = a.bones.armB, z = sizeOf(h); if (z.none || !A || !B) return false;
    Y.copy(a.holder.getRotation()); Y.transformVector(pc.Vec3.RIGHT, rt); Y.transformVector(pc.Vec3.BACK, fw); up.set(0, 1, 0);      // BACK is +z: the way a figure looks
    const pa = A.e.getPosition().clone(), pb = B.e.getPosition().clone(), half = pa.distance(pb) / 2, sc = A.e.getWorldTransform().getScale().x, [H, deep] = LON[a.spec.id], L = Math.hypot(...H) * sc, gx = Math.min(z.h.x * .92, half * 1.3), dx = half - gx, need = deep * sc + z.h.z;
    let dy = L * .52, dz = Math.sqrt(Math.max(0, L * L - dx * dx - dy * dy)); if (dz < need) { dy = Math.sqrt(Math.max(0, L * L - dx * dx - need * need)); dz = Math.max(need, Math.sqrt(Math.max(0, L * L - dx * dx - dy * dy))); }
    m.add2(pa, pb).mulScalar(.5); m.y -= dy; m.x += fw.x * dz; m.z += fw.z * dz;
    const top = (pa.y + pb.y) / 2 + .012 * sc - z.h.y, mid = Math.min(m.y + z.h.y * .35, top); m.y = Math.min(m.y, mid + z.h.y * .3);      // never higher than the chin
    z.k = Math.min(1, z.k + dt * 3.2); const k = z.k * z.k * (3 - 2 * z.k), g = m.clone(), side = (s) => new pc.Vec3(g.x + rt.x * s * gx, g.y, g.z + rt.z * s * gx);
    aim(A, 1, side(1), H); aim(B, -1, side(-1), H);
    Y.transformVector(z.m, d); m.y = mid; m.sub(d); c.copy(h.ent.getPosition()); h.ent.setPosition(c.x + (m.x - c.x) * k, c.y + (m.y - c.y) * k, c.z + (m.z - c.z) * k); q.setFromEulerAngles(h.euler[0], h.euler[1], h.euler[2]); o.mul2(h.socket.getRotation(), q); h.ent.setRotation(o); return true;
  }
  function grownUps(all, elapsed, dt) {
    const now = performance.now() * .001;
    for (const a of all) {
      if (!LON[a.spec.id]) continue; const glad = !a._isMoving && (now < a.waveUntil || a.pose === 'cheer'), h = a.heldProp;
      if (h) { if (h.ent && h.socket === a.sockets.FRONT && !AWAY.has(a.pose)) carry(a, dt); continue; }
      if (a._isMoving) continue;
      if (glad) { const w = Math.sin(elapsed * 10.5 + a.phase); turn(a.bones.armA, -14, 0, 118 + w * 9); turn(a.bones.armB, -14, 0, -118 + w * 9); }
      else if (a.pose === 'clap') { const y = 42 - Math.abs(Math.sin(elapsed * 9)) * 24; turn(a.bones.armA, -72, -y, 0); turn(a.bones.armB, -72, y, 0); }
      else if (a.pose === 'gasp') { turn(a.bones.armA, -34, 0, 88); turn(a.bones.armB, -34, 0, -88); }
    }
  }
  const step = cast.update;   // ngay sau bước của kit
  cast.update = (elapsed, dt) => { step(elapsed, dt); grownUps(Object.values(cast.actors).filter((a) => a.wrap.enabled && a.visible !== false), elapsed, Math.min(dt, .05)); };
}
