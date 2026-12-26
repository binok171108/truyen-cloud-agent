// Chương 6 · Bánh mì thở phì phò (nấm men ăn đường, nhả khí các-bô-níc). Nguồn: facts/ch06.md
// Ba khu trên một lối đá: a tiệm bánh bác Tơ lúc rạng sáng (x -12,5) · b cối xay gió chú Lộng (x 0) · c cục bột khổng lồ cắt đôi (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const ban = (x, y, z) => ({ at: 'ban', d: [x, y, z] }), thu = (x, y, z) => ({ at: 'banthu', d: [x, y, z] });
const K6 = [1, 2, 3, 4, 5, 6], M4 = [1, 2, 3, 4], D3 = [1, 2, 3];
const GIO = [['spin', 'canh/quay', 'z', -26], ['spin', 'thot/quay', 'y', 34]];
// ── cảnh 1: bột nằm trong chậu ở bên phải bàn
const CH = 0.5, PHU = [['hide', 'botnhao'], ['show', 'chau/bot'], ['size', 'chau/bot', 1, 0]];
const tho = (t0, n) => Array.from({ length: n }, (_, k) => [['delay', t0 + k * 900, ['size', 'chau/bot', [1.05, 1.13, 1.05], 380, 1]], ['delay', t0 + 400 + k * 900, ['size', 'chau/bot', 1, 440, [1.05, 1.13, 1.05]]], ['delay', t0 + 420 + k * 900, ['emit', 'smoke', ban(CH + 0.05, 0.36, 0.1), { n: 3 }]]]).flat();
// ── cảnh 2
const BB = [['hide', 'chaicam/xep'], ['show', 'chaicam/bong'], ['show', 'chaicam/bot']];
const SAU45 = [...D3.map((k) => ['hide', `d${k}`]), ...BB, ['size', 'chaicam/bong', 1, 0], ['size', 'chaicam/bot', 1, 0], ['show', 'chaixanh/xep'], ['turn', 'donghob/kimphut', [0, 0, -270], 0], ['turn', 'donghob/kimgio', [0, 0, -22], 0]];
// ── cảnh 3
const thuc = (i) => [['hide', `bigbot/ngu${i}`], ['show', `bigbot/thuc${i}`]], ngu = (i) => [['show', `bigbot/ngu${i}`], ['hide', `bigbot/thuc${i}`]];
const khayS = (i) => ({ at: 'khayduong', d: [[-0.14, 0, 0.1], [0.14, 0, 0.1], [-0.12, 0, -0.14], [0.14, 0, -0.14]][i - 1] });
const TO = [1.0, 1.06, 1.12, 1.18, 1.24];
const an = (i) => [...thuc(i), ['put', `s${i}`, { at: `bigbot/m${i}`, d: [0, 0.03, 0.2] }, [0, 40, 0], 480, 0.18], ['delay', 520, ['size', `s${i}`, 0.05, 260, 1]], ['delay', 800, ['hide', `s${i}`]],
  ['delay', 850, ['emit', 'bubbles', { at: `bigbot/k${i}`, d: [0, 0, 0.1] }, { n: 7 }]], ['delay', 850, ['size', `bigbot/k${i}`, 0.8, 700, 0.35]], ['delay', 950, ['size', 'bigbot', TO[i], 600, TO[i - 1]]]];
const NO = [...M4.flatMap(thuc), ...M4.map((i) => ['hide', `s${i}`])];
const KINH = { target: [A - 1.12, 0.67, -0.5], yaw: 0, pitch: 5, dist: 3.05, fov: 40, up: 0.05 };
const BAN = { target: [A + 0.72, 0.82, -1.3], yaw: 0, pitch: 12, dist: 2.15, fov: 40 };
const CHAI = { target: [B + 1.0, 0.98, -1.2], yaw: 0, pitch: 8, dist: 2.5, fov: 40 };
const BOT = { target: [C - 0.72, 1.06, -1.4], yaw: 0, pitch: 5, dist: 3.85, fov: 41 };

export const CHAPTER_SCRIPT = {
  n: 6, id: 'bephoahoc-ch06', v: 1, icon: '🍞', title: 'Bánh mì thở phì phò',
  lesson: 'Nấm men ăn đường rồi nhả khí, khí làm bột phồng to. Muốn bánh xốp thì kiên nhẫn chờ bột nở đủ giờ nhé!',
  cast: [['bacto', 'Bác Tơ', 1.32], ['chulong', 'Chú Lộng', 1.14]],
  props: {
    botnhao: { zone: 'a', at: ban(-0.2, 0, 0.06) },
    chau: { zone: 'a', at: ban(CH, 0, 0), off: ['bot'] },
    khanu: { zone: 'a', at: ban(CH, 0.185, 0), hidden: true },
    khanroi: { zone: 'a', at: ban(-0.28, 0, 0.08), rot: [0, 14, 0], hidden: true },
    donghoa: { zone: 'a', model: 'dongho', scale: 1.15, at: [A + 0.2, 1.62, -3.0] },
    khay: { zone: 'a', at: ban(0.42, 0, 0.04), off: ['v'], hidden: true },
    v1: { zone: 'a', model: 'vien', at: ban(-0.84, 0, 0.12), hidden: true }, v2: { zone: 'a', model: 'vien', at: ban(-0.57, 0, 0.12), hidden: true }, v3: { zone: 'a', model: 'vien', at: ban(-0.30, 0, 0.12), hidden: true },
    khaychin: { zone: 'a', at: ban(-0.52, 0, -0.06), hidden: true },
    banhcat: { zone: 'a', scale: 1.3, at: ban(0.42, 0, 0.02), rot: [-4, -26, 0], hidden: true },
    banhcun: { zone: 'a', scale: 1.2, at: [A + 2.52, 0.02, 0.5], hidden: true },
    canh: { zone: 'b', at: 'canh' }, thot: { zone: 'b', at: 'thot' },
    chaicam: { zone: 'b', scale: 1.22, at: thu(-0.5, 0, 0), glass: ['vo'], off: ['bot', 'bong', 'xep'] },
    chaixanh: { zone: 'b', scale: 1.22, at: thu(0.26, 0, 0), glass: ['vo'], off: ['bot', 'bong', 'xep'] },
    diaduong: { zone: 'b', scale: 1.2, at: thu(-0.12, 0, 0.18) },
    d1: { zone: 'b', model: 'duong', at: thu(-0.18, 0.018, 0.2), rot: [0, 12, 0] }, d2: { zone: 'b', model: 'duong', at: thu(-0.06, 0.018, 0.2), rot: [0, -18, 0] }, d3: { zone: 'b', model: 'duong', at: thu(-0.12, 0.085, 0.19), rot: [0, 38, 0] },
    gacho: { zone: 'b', at: thu(0.68, 0, 0) }, donghob: { zone: 'b', model: 'dongho', at: thu(0.68, 0.18, 0.01), rot: [-6, -10, 0] },
    bigbot: { zone: 'c', at: 'bot', rot: [-5, 0, 0], hidden: true, off: M4.map((i) => `thuc${i}`) },
    nhietke: { zone: 'c', at: 'nhietke' },
    s1: { zone: 'c', model: 'vienduong', at: khayS(1), hidden: true }, s2: { zone: 'c', model: 'vienduong', at: khayS(2), hidden: true }, s3: { zone: 'c', model: 'vienduong', at: khayS(3), hidden: true }, s4: { zone: 'c', model: 'vienduong', at: khayS(4), hidden: true },
  },
  // trang trí quanh sân (shared/dress.js)
  // trang trí quanh sân (shared/dress.js)
  dress: [['camTuCau', -15.17, 1.4, -25, 1.13], ['chauHoa', -9.48, 1.38, -37, 0.93], ['huongDuong', -15.71, -0.73, -8, 0.93], ['tho', -15.13, -2.72, 35, 0.97], ['binhTuoi', -7.98, -0.51, -7, 0.98], ['meo', -17.86, -0.75, 21, 0.94], ['camTuCau', -17.55, -1.94, 21, 1.16], ['chauHoa', -3.02, 1.31, 20, 0.97], ['tulip', 2.79, 1.31, 9, 1.01], ['camTuCau', -1.67, -0.39, -12, 1.05], ['huongDuong', 3.14, -1.16, -30, 1.01], ['huongDuong', -3.77, -1.21, 29, 1.09], ['tulip', 9.32, 1.33, -5, 0.98], ['camTuCau', 15.6, 1.22, -20, 0.93], ['chauHoa', 17.66, -2.74, -40, 1.01], ['huongDuong', 7.83, -0.47, 27, 0.92], ['binhTuoi', 17.01, -1.46, 6, 1.12], ['meo', 8.6, -2.41, -19, 1.06], ['tulip', 17.02, -0.49, -10, 1.11]],
  butterflies: [['Vang', -13.54, 1.03, -0.31, 0.55, 0.9], ['Hong', -15.9, 1.1, -0.6, 0.55, 1.1], ['Hong', -4.2, 1.05, -0.8, 0.55, 1.1], ['Vang', 5.2, 1.0, -0.8, 0.55, 0.8], ['Vang', 8.6, 1.0, -0.6, 0.55, 0.8], ['Xanh', 16.6, 1.0, -0.6, 0.55, 1]],
  scenes: [
    { id: 's1', title: 'Chiếc khăn tự nhô lên', zone: 'a', light: 'dawn',
      camera: { target: [A + 0.35, 1.12, -0.5], yaw: 0, pitch: 6, dist: 6.1, fov: 41 }, close: { target: [A + 0.5, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { bacto: { x: A + 0.95, z: -1.98, yaw: 0 }, com: { x: A - 0.42, z: -0.4, yaw: 20 }, noi: { x: A + 2.3, z: -0.38, yaw: -10 }, doozie: { x: A + 3.05, z: -0.1, yaw: -30 }, cunbo: { x: A - 2.35, z: 0.25, yaw: 35 } },
      setup: [...GIO],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Trời còn mờ sáng mà tiệm bánh bác Tơ đã sáng đèn. Cả nhóm dậy thật sớm để xem bác làm bánh mì, riêng Nồi Lốc Cốc vẫn còn ngáp.',
          do: [['pose', 'bacto', 'wave', [A + 0.7, 3]], ['delay', 900, ['pose', 'com', 'wave', [A - 0.2, 3]]], ['delay', 2600, ['pose', 'noi', 'gasp', [A + 1.8, 3]]], ['delay', 2700, ['rattle', 700]]] },
        { voice: 'bacto', speaker: 'Bác Tơ', text: 'Bác trộn bột mì, nước ấm, chút muối và một thìa men rồi. Cốm rửa tay sạch chưa? Bé cùng Cốm nhào cho cục bột thật dẻo nhé!',
          do: [['walk', 'com', [A + 0.02, -1.92], [A + 0.4, -0.5], 2.0, 'reachTouch'], ['pose', 'bacto', 'pointAt', [A + 0.6, -0.9], true]],
          interactive: { type: 'swipe', hint: '👆 Vuốt qua lại để nhào bột', at: { at: 'botnhao', d: [0, 0.08, 0] }, size: 190, need: 1100, focus: BAN,
            drive: [['turn', 'botnhao/bot', [0, 330, 0], [0, 0, 0]]], during: [['size', 'botnhao/bot', [1.2, 0.68, 1.12], 150, [0.98, 1.04, 0.98]], ['delay', 165, ['size', 'botnhao/bot', [0.98, 1.04, 0.98], 170, [1.2, 0.68, 1.12]]]], duringMs: 350,
            onDone: [['size', 'botnhao/bot', [0.9, 1.15, 0.92], 300], ['emit', 'sparkle', 'botnhao', { n: 10 }], ['pose', 'bacto', 'clap', [A + 0.7, 3]]], doneText: '💪 Cục bột mịn và dẻo rồi!' } },
        { voice: 'bacto', speaker: 'Bác Tơ', text: 'Bột dẻo rồi! Bột sống không được nếm, nhào xong mình rửa tay lại. Bác phủ khăn ẩm, để chỗ ấm chừng một giờ cho bột nở.',
          focus: { target: [A + 0.95, 0.90, -1.4], yaw: 0, pitch: 10, dist: 2.55, fov: 40 },
          do: [['face', 'com', [A + 0.5, 1.0]], ['pose', 'bacto', 'pointAt', [A + 1.1, -0.8], true], ['delay', 3800, ['pose', 'com', 'gasp', [A + 0.6, 0.6]]], ['put', 'botnhao', ban(CH, 0.12, 0), [0, 0, 0], 700, 0.22], ['delay', 760, ['hide', 'botnhao']], ['delay', 740, ['size', 'chau/bot', [0.95, 0.45, 0.95], 0]], ['delay', 750, ['show', 'chau/bot']],
            ['size', 'khanu', [1, 0.3, 1], 0], ['delay', 1500, ['put', 'khanu', ban(CH, 0.5, 0), [0, 0, 0], 0]], ['delay', 1520, ['show', 'khanu']], ['delay', 1560, ['put', 'khanu', ban(CH, 0.185, 0), [0, 0, 0], 600]],
            ['delay', 2600, ['turn', 'donghoa/kimphut', [0, 0, -360], 4200, [0, 0, 0]]], ['delay', 2600, ['turn', 'donghoa/kimgio', [0, 0, -30], 4200, [0, 0, 0]]], ['delay', 3000, ['size', 'khanu', 1, 3800, [1, 0.3, 1]]], ['delay', 3000, ['size', 'chau/bot', 1, 3800, [0.95, 0.45, 0.95]]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Hắt-xì-cốc! Tớ quay mặt ra cửa rồi mà tay lại vướng khăn. Ơ kìa, cục bột to gấp đôi, lại còn phì phò nữa!',
          focus: { target: [A + 1.65, 0.70, -0.8], yaw: 0, pitch: 8, dist: 3.45, fov: 40 },
          do: [...PHU, ['put', 'khanu', ban(CH, 0.185, 0), [0, 0, 0], 0], ['size', 'khanu', 1, 0], ['show', 'khanu'], ['sneeze', [A + 3.9, 1.0]], ['delay', 1000, ['put', 'khanu', ban(-0.2, 0.12, 0.08), [0, 0, 60], 420, 0.2]], ['delay', 1380, ['hide', 'khanu']], ['delay', 1390, ['show', 'khanroi']],
            ['delay', 1000, ['pose', 'bacto', 'gasp', [A + 0.9, 1]]], ['delay', 1200, ['pose', 'doozie', 'gasp', [A + 1.6, 1]]], ['delay', 2300, ['pose', 'noi', 'pointAt', [A + 1.6, 1.0], true]], ...tho(2300, 5)] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tớ biết rồi! Có chú chuột tí hon trốn trong bột, phồng má thổi phù phù. Tớ vẽ ngay lên Kính Mờ Bếp đây!',
          focus: KINH,
          do: [...PHU, ['hide', 'khanu'], ['show', 'khanroi'], ['walk', 'noi', [A - 0.42, -0.42], [A - 0.6, 3], 2.4], ['walk', 'com', [A + 0.85, -0.38], [A + 0.1, 2], 2.4], ['walk', 'cunbo', [A - 2.2, 0.1], [A - 1.4, 1.4], 1.5], ['delay', 1300, ['pose', 'noi', 'pointAt', [A - 0.95, 0.9], true]], ['delay', 1500, ['kinh', 've']], ['delay', 2600, ['pose', 'cunbo', 'gasp', [A - 1.3, 1.6]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Nhưng bác Tơ có bỏ chuột vào đâu, chỉ có một thìa men thôi. Mình sang cối xay gió, nhờ chú Lộng thử men xem sao nhé!',
          do: [['walk', 'com', [A + 0.45, 0.15], [A + 0.5, 3], 2.2], ['delay', 1100, ['pose', 'com', 'cheer', [A + 0.5, 3], true]], ['walk', 'noi', [A + 1.35, 0.1], [A + 1.1, 3], 1.7], ['delay', 1500, ['pose', 'noi', 'cheer', [A + 1.1, 3]]], ['delay', 1600, ['rattle', 900]], ['walk', 'doozie', [A + 2.3, 0.0], [A + 1.6, 3], 1.4], ['pose', 'bacto', 'wave', [A + 0.6, 3]]] },
      ] },
    { id: 's2', title: 'Hai chai thử men', zone: 'b', light: 'morning',
      camera: { target: [B + 0.25, 1.95, -0.8], yaw: 0, pitch: 2, dist: 7.7, fov: 41 }, close: { target: [B + 0.6, 0.88, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { chulong: { x: B + 0.86, z: -1.8, yaw: 0 }, com: { x: B - 0.62, z: -0.15, yaw: 35 }, noi: { x: B + 2.2, z: -0.3, yaw: -25 }, doozie: { x: B + 2.95, z: 0.0, yaw: -35 }, cunbo: { x: B - 1.45, z: 0.2, yaw: 40 } },
      setup: [...GIO],
      beats: [
        { voice: 'chulong', speaker: 'Chú Lộng', text: 'Chào các con! Gió đẩy cánh quạt, cánh quạt làm quay thớt đá, lúa mì nghiền ra thành bột. Các con đứng ngoài hàng rào cho an toàn nhé!',
          do: [['pose', 'chulong', 'wave', [B + 0.8, 3], true], ['delay', 2600, ['pose', 'chulong', 'pointAt', [B - 0.4, -0.9], true]], ['delay', 900, ['pose', 'com', 'wave', [B + 0.2, 2]]]] },
        { voice: 'chulong', speaker: 'Chú Lộng', text: 'Hai chai bằng nhau, nước ấm bằng nhau, men bằng nhau. Chỉ chai vòng cam là có thêm đường. Con thả ba viên đường vào giúp chú!',
          do: [['pose', 'chulong', 'pointAt', [B + 0.7, -0.6], true]],
          interactive: { type: 'drag', hint: '👆 Kéo đường vào chai vòng cam', focus: { ...CHAI, target: [B + 0.95, 0.90, -1.2], dist: 2.05 }, settleMs: 700,
            items: D3.map((k) => ({ prop: `d${k}`, to: { at: 'chaicam', d: [0, 0.44, 0] }, rot: [0, 45, 0], size: 62, do: [['size', `d${k}`, 0.6, 120, 1], ['put', `d${k}`, { at: 'chaicam', d: [0, 0.18, 0] }, [0, 90, 0], 300, 0], ['delay', 320, ['hide', `d${k}`]], ['delay', 320, ['emit', 'drops', { at: 'chaicam', d: [0, 0.4, 0] }, { n: 3 }]]] })),
            onDone: [['delay', 200, ['show', 'chaicam/xep']], ['delay', 500, ['show', 'chaixanh/xep']], ['pose', 'chulong', 'clap', [B + 0.8, 3]]], doneText: '🍬 Chỉ chai vòng cam có đường!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Chú lồng bong bóng lên miệng chai rồi. Giờ phải chờ lâu ơi là lâu. Bé kéo cho kim phút chạy bốn mươi lăm phút nhé!',
          do: [...D3.map((k) => ['hide', `d${k}`]), ['show', 'chaicam/xep'], ['show', 'chaixanh/xep'], ['walk', 'doozie', [B + 2.3, -1.38], [B + 1.6, 1.4], 2.0], ['face', 'chulong', [B + 0.9, 3]]],
          interactive: { type: 'slider', hint: '👆 Kéo cho thời gian trôi', from: '🕛', to: '🕘', goal: 0.95, focus: CHAI,
            drive: [['turn', 'donghob/kimphut', [0, 0, -270], [0, 0, 0]], ['turn', 'donghob/kimgio', [0, 0, -22], [0, 0, 0]], ['size', 'chaicam/bong', 1, 0.2], ['size', 'chaicam/bot', 1, [0.9, 0.2, 0.9]]],
            steps: [{ at: 0.1, do: BB }, { at: 0.5, do: [['emit', 'bubbles', { at: 'chaicam', d: [0, 0.2, 0.08] }, { n: 8 }]], hint: '🎈 Bong bóng nhúc nhích kìa!' }],
            onDone: [...BB, ['emit', 'sparkle', { at: 'chaicam', d: [0, 0.6, 0] }, { n: 12 }], ['pose', 'chulong', 'clap', [B + 0.8, 3]]], doneText: '🎈 Chai có đường thổi phồng bong bóng!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Chai có đường thổi phồng cả bong bóng, chai không đường vẫn xẹp lép! Hay là chú chuột của tớ thích ăn ngọt nhỉ?',
          focus: { target: [B + 1.35, 0.80, -0.8], yaw: 0, pitch: 6, dist: 3.75, fov: 40 },
          do: [...SAU45, ['walk', 'noi', [B + 1.95, -0.2], [B + 1.6, 3], 1.5], ['walk', 'doozie', [B + 2.85, -0.25], [B + 2.0, 2], 1.8], ['delay', 1000, ['pose', 'noi', 'pointAt', [B + 1.4, 0.9], true]], ['delay', 3600, ['pose', 'noi', 'gasp', [B + 1.7, 3], true]], ['delay', 3700, ['rattle', 800]]] },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Bơ ngửi kỹ rồi, trong chai chẳng có chú chuột nào. Vậy ai ăn đường rồi thổi khí nhỉ? Nồi ơi, phóng to cho bọn tớ xem!',
          focus: { target: [B + 0.6, 1.12, -0.5], yaw: 0, pitch: 5, dist: 5.1, fov: 41 },
          do: [...SAU45, ['walk', 'cunbo', [B + 0.55, 0.05], [B + 0.6, 3], 2.0], ['delay', 1300, ['pose', 'cunbo', 'wave', [B + 0.6, 3], true]], ['walk', 'noi', [B + 1.6, 0.05], [B + 1.3, 3], 1.4], ['delay', 3000, ['pose', 'noi', 'cheer', [B + 1.3, 3]]], ['pose', 'com', 'clap', [B, 2]]] },
      ] },
    { id: 's3', title: 'Những người thợ tí hon', zone: 'c', light: 'day',
      camera: { target: [C, 1.18, -0.6], yaw: 0, pitch: 5, dist: 6.3, fov: 41 }, close: { target: [C, 0.96, -0.6], yaw: 0, pitch: 5, dist: 4.9, fov: 41 },
      startActors: { noi: { x: C, z: 0.2, yaw: 0 }, com: { x: C - 3.2, z: -0.1, yaw: 40 }, doozie: { x: C + 2.85, z: -0.15, yaw: -40 }, cunbo: { x: C - 3.75, z: 0.35, yaw: 40 }, chulong: { x: C - 3.42, z: -1.6, yaw: 25 } },
      setup: [...GIO, ...K6.map((k) => ['size', `bigbot/k${k}`, 0.35, 0]), ['size', 'nhietke/cot', [1, 0.3, 1], 0]],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Để đấy cho tớ! Hơi nước ơi, phóng to cục bột cho cả nhóm xem. Lốc cốc, lốc cốc, to lên nào!',
          do: [['pose', 'noi', 'cheer', [C, 3], true], ['rattle', 1300], ['delay', 1300, ['lid', 1, 350]], ['delay', 1400, ['emit', 'steam', 'noi/top', { ms: 2600, rate: 26 }]], ['delay', 1700, ['emit', 'steam', { at: 'bot', d: [0, 0.6, 0.4] }, { ms: 1700, rate: 30, area: [0.8, 0.2, 0.3] }]],
            ['size', 'bigbot', 0.05, 0], ['delay', 2100, ['show', 'bigbot']], ['delay', 2150, ['size', 'bigbot', TO[0], 1200, 0.05]], ['delay', 3500, ['fx', { at: 'bot', d: [0, 1.5, 0.4] }]], ['delay', 3500, ['pose', 'com', 'gasp', [C - 1.4, 1]]], ['delay', 3500, ['pose', 'doozie', 'gasp', [C + 1.4, 1]]], ['delay', 3600, ['pose', 'chulong', 'clap', [C - 1.2, 2]]], ['delay', 4400, ['lid', 0, 500]]] },
        { voice: 'chulong', speaker: 'Chú Lộng', text: 'Đây là cục bột cắt đôi. Các bạn tròn tròn này là nấm men: sinh vật sống, nhỏ tới mức phải dùng kính hiển vi mới thấy.',
          focus: BOT,
          do: [['show', 'bigbot'], ['size', 'bigbot', TO[0], 0], ['walk', 'noi', [C + 3.3, 0.3], [C + 2.2, 2], 2.4], ['delay', 500, ['pose', 'chulong', 'pointAt', [C - 0.9, -0.6], true]], ...M4.map((i) => ['delay', 1800 + i * 450, ['emit', 'sparkle', { at: `bigbot/m${i}`, d: [0, 0.1, 0.2] }, { n: 5 }]])] },
        { voice: 'com', speaker: 'Cốm', text: 'Trong bột có chất như chiếc kéo tí hon, cắt tinh bột thành từng viên đường. Bé chạm vào các bạn nấm men để mời ăn đường nhé!',
          do: [['show', 'bigbot'], ['size', 'bigbot', TO[0], 0], ['walk', 'com', [C - 2.62, -1.3], [C - 1.4, 1.2], 2.0], ['delay', 800, ['pose', 'com', 'pointAt', [C - 1.4, 0.6], true]], ['pose', 'chulong', 'clap', [C - 1.2, 2]],
            ...[0, 1, 2, 3].flatMap((k) => [['delay', 300 + k * 520, ['turn', 'bigbot/keo1', [0, 0, 16], 160, [0, 0, -14]]], ['delay', 300 + k * 520, ['turn', 'bigbot/keo2', [0, 0, -16], 160, [0, 0, 14]]], ['delay', 480 + k * 520, ['turn', 'bigbot/keo1', [0, 0, -14], 260, [0, 0, 16]]], ['delay', 480 + k * 520, ['turn', 'bigbot/keo2', [0, 0, 14], 260, [0, 0, -16]]],
              ['delay', 470 + k * 520, ['put', `s${k + 1}`, { at: 'bigbot/keo1', d: [0, 0.05, 0.12] }, [0, 0, 0], 0]], ['delay', 490 + k * 520, ['show', `s${k + 1}`]], ['delay', 500 + k * 520, ['put', `s${k + 1}`, khayS(k + 1), [0, 20 * k, 0], 620, 0.25]]])],
          interactive: { type: 'tap', hint: '👆 Chạm nấm men để mời ăn đường', settleMs: 1900, focus: BOT, targets: M4.map((i) => ({ at: { at: `bigbot/m${i}`, d: [0, 0.08, 0.1] }, size: 100, do: an(i) })), onDone: [['pose', 'com', 'cheer', [C - 1.4, 2]]], doneText: '😋 No rồi! Bóng khí phồng lên kìa!' } },
        { voice: 'chulong', speaker: 'Chú Lộng', text: 'Ăn đường xong, nấm men nhả ra khí các-bô-níc. Khí chui vào mấy bọt nhỏ có sẵn, thổi cho to dần, thế là cả cục bột phồng lên!',
          focus: BOT,
          do: [...NO, ['size', 'bigbot', TO[4], 0], ['pose', 'chulong', 'pointAt', [C - 0.9, -0.6], true], ...K6.flatMap((k) => [['size', `bigbot/k${k}`, k < 5 ? 0.8 : 0.35, 0], ['delay', 1300 + k * 420, ['size', `bigbot/k${k}`, 0.95, 700, k < 5 ? 0.8 : 0.35]], ['delay', 1300 + k * 420, ['emit', 'bubbles', { at: `bigbot/k${k}`, d: [0, 0, 0.12] }, { n: 4 }]]]), ['delay', 4300, ['size', 'bigbot', 1.32, 1200, TO[4]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Lạnh thì nấm men ngủ khò, nóng quá thì nấm men chịu không nổi. Bé giữ nút cho ấm vừa như nước tắm, rồi buông tay nhé!',
          do: [['hide', 's1'], ['hide', 's2'], ['hide', 's3'], ['hide', 's4'], ...M4.flatMap(ngu), ...K6.map((k) => ['size', `bigbot/k${k}`, 0.72, 600, 0.95]), ['size', 'bigbot', 1.16, 600, 1.32], ['size', 'nhietke/cot', [1, 0.06, 1], 500, [1, 0.3, 1]], ['walk', 'com', [C - 3.62, -0.2], [C - 1.6, 1], 1.8], ['walk', 'doozie', [C + 2.95, -0.8], [C + 1.6, 1.2], 1.4], ['delay', 700, ['pose', 'doozie', 'pointAt', [C + 1.7, 0.4], true]]],
          interactive: { type: 'hold', label: '🔥 Ấm lên', hint: '👇 Giữ, rồi thả ở vạch xanh', window: [0.55, 0.72], ms: 4200, focus: { target: [C + 0.8, 1.06, -1.4], yaw: 0, pitch: 5, dist: 3.85, fov: 41 },
            drive: [['size', 'nhietke/cot', [1, 1, 1], [1, 0.06, 1]]], early: '😴 Còn lạnh, nấm men vẫn ngủ. Giữ lâu hơn nhé!', late: '🥵 Nóng quá rồi! Nguội bớt rồi thử lại nhé!',
            onDone: [...M4.flatMap(thuc), ...K6.map((k) => ['delay', 200 + k * 180, ['size', `bigbot/k${k}`, 1.08, 900, 0.72]]), ['delay', 300, ['emit', 'bubbles', { at: 'bot', d: [0, 0.8, 0.5] }, { ms: 2600, rate: 12, area: [0.8, 0.4, 0.1] }]], ['delay', 500, ['size', 'bigbot', 1.34, 1500, 1.16]], ['pose', 'doozie', 'cheer', [C + 1.8, 2]]], doneText: '🫧 Ấm vừa rồi, nấm men làm việc thật nhanh!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'À, chẳng có chuột nào cả! Chính nấm men ăn đường rồi nhả khí, phì phò, phì phò. Tớ đoán chưa trúng, về sửa hình thôi!',
          focus: { target: [C + 0.35, 1.12, -0.6], yaw: 0, pitch: 5, dist: 5.6, fov: 41 },
          do: [...NO, ...K6.map((k) => ['size', `bigbot/k${k}`, 1.08, 0]), ['size', 'bigbot', 1.34, 0], ['size', 'nhietke/cot', [1, 0.64, 1], 0], ['walk', 'noi', [C + 1.0, 0.3], [C + 0.7, 3], 2.6], ['delay', 1600, ['pose', 'noi', 'cheer', [C + 0.7, 3], true]], ['delay', 900, ['rattle', 1000]], ['pose', 'com', 'clap', [C - 1.6, 3]], ['pose', 'doozie', 'cheer', [C + 2, 3]], ['pose', 'chulong', 'clap', [C - 1.2, 3]], ['pose', 'cunbo', 'cheer', [C - 2.4, 3]]] },
      ] },
    { id: 's4', title: 'Ổ bánh đầy bong bóng', zone: 'a', light: 'golden',
      camera: { target: [A + 0.35, 1.08, -0.45], yaw: 0, pitch: 6, dist: 5.9, fov: 41 }, close: { target: [A + 0.6, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.3, fov: 41 },
      startActors: { bacto: { x: A + 0.72, z: -1.98, yaw: 0 }, noi: { x: A - 0.42, z: -0.42, yaw: -10 }, doozie: { x: A - 2.25, z: -0.05, yaw: 30 }, com: { x: A + 3.3, z: 0.0, yaw: -30 }, cunbo: { x: A + 4.0, z: 0.4, yaw: -30 } },
      setup: [...GIO, ['hide', 'botnhao'], ['hide', 'chau'], ['hide', 'khanu'], ['hide', 'khanroi'], ['show', 'khay'], ['show', 'v1'], ['show', 'v2'], ['show', 'v3']],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ về sửa đây! Bé lau lớp hơi nước giúp tớ, xem ai mới là người thổi phồng cục bột nhé!',
          focus: KINH, do: [['pose', 'noi', 'pointAt', [A - 0.95, 0.9], true], ['face', 'doozie', [A - 1.6, 2]]], interactive: { type: 'erase', doneText: '🍞 Kính sáng rồi, hình đúng hiện ra!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Nấm men ăn đường rồi nhả khí, khí làm bọt trong bột phồng to. Vỏ bột dai như quả bong bóng nên giữ khí lại được.',
          focus: { ...KINH, target: [A - 1.35, 0.70, -0.5], dist: 2.75 }, do: [['kinh', 'ro'], ['pose', 'doozie', 'pointAt', [A - 1.75, 0.9], true], ['pose', 'noi', 'clap', [A - 0.6, 3]]] },
        { voice: 'bacto', speaker: 'Bác Tơ', text: 'Bột chia ba, vo tròn rồi. Con đặt từng viên lên khay giúp bác. Lò nóng lắm, để bác tự đưa khay vào, các con đứng sau vạch đỏ!',
          do: [['kinh', 'ro'], ['walk', 'noi', [A - 0.85, 0.05], [A - 0.2, 2], 1.6], ['pose', 'bacto', 'pointAt', [A + 0.9, -0.8], true]],
          interactive: { type: 'drag', hint: '👆 Kéo từng viên bột lên khay', focus: BAN, settleMs: 500,
            items: D3.map((k) => ({ prop: `v${k}`, to: { at: 'khay', d: [(k - 2) * 0.215, 0.02, 0] }, rot: [0, 0, 0], size: 92 })),
            onDone: [...D3.map((k) => ['hide', `v${k}`]), ['show', 'khay/v'], ['focus', { target: [A + 1.6, 0.86, -1.4], yaw: 0, pitch: 9, dist: 3.1, fov: 40 }], ['walk', 'bacto', [A + 1.74, -1.92], [A + 2.6, -1.0], 1.6], ['delay', 700, ['put', 'khay', { at: 'lo', d: [0, 0.02, 0.18] }, [0, 90, 0], 1000, 0.25]], ['delay', 1750, ['put', 'khay', { at: 'lo', d: [0, 0.02, -0.3] }, [0, 90, 0], 500, 0]], ['delay', 2250, ['hide', 'khay']], ['delay', 2250, ['emit', 'steam', { at: 'lo', d: [0, 0.3, 0.1] }, { ms: 1600, rate: 10 }]], ['delay', 2700, ['walk', 'bacto', [A + 0.7, -1.98], [A + 0.7, 3], 1.8]]], doneText: '🔥 Bác Tơ đưa khay vào lò rồi!' } },
        { voice: 'bacto', speaker: 'Bác Tơ', text: 'Vào lò, bánh phồng thêm lần cuối rồi vỏ cứng lại. Bánh nguội, bác cắt ra đây: ruột toàn lỗ khí! Muốn bánh xốp thế này thì phải sao nhỉ?',
          focus: { target: [A + 0.9, 0.80, -1.25], yaw: 0, pitch: 9, dist: 2.35, fov: 40 },
          do: [['kinh', 'ro'], ['hide', 'khay'], ['hide', 'v1'], ['hide', 'v2'], ['hide', 'v3'], ['walk', 'bacto', [A + 0.7, -1.98], [A + 0.7, 3], 2.4], ['show', 'khaychin'], ['show', 'banhcat'], ['delay', 200, ['fx', { at: 'banhcat', d: [0, 0.4, 0.1] }]], ['delay', 1200, ['pose', 'bacto', 'pointAt', [A + 0.95, -0.7], true]]],
          interactive: { type: 'pick', hint: '⏳ Muốn bánh xốp thì...', options: ['Nướng ngay cho nhanh', 'Chờ bột nở đủ giờ'], answer: 1, wrong: '🤔 Nướng ngay thì bánh đặc và cứng lắm. Chọn lại nhé!', doneText: '⏳ Kiên nhẫn chờ, bánh mới xốp mềm!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Cả nhóm xuýt xoa bên ổ bánh thơm phức, Cún Bơ cũng có phần riêng. Bé ơi, trả lời hai câu hỏi nhỏ để nhận Thẻ Bí Kíp nấm men nhé!',
          do: [['show', 'khaychin'], ['show', 'banhcat'], ['hide', 'khay'], ['show', 'banhcun'], ['walk', 'noi', [A + 1.35, 0.1], [A + 1.2, 4], 1.8, 'cheer'], ['walk', 'doozie', [A - 0.35, -0.1], [A - 0.1, 4], 1.8, 'cheer'], ['walk', 'com', [A + 2.15, -0.1], [A + 1.8, 4], 1.8, 'cheer'], ['pose', 'bacto', 'wave', [A + 0.6, 4]], ['walk', 'cunbo', [A + 2.95, 0.22], [A + 2.5, 4], 1.8, 'cheer']],
          interactive: { type: 'quiz', questions: [
            { q: 'Ai làm cho cục bột phồng lên?', options: ['Chú chuột tí hon', 'Chiếc khăn ẩm', 'Các bạn nấm men'], answer: 2, praise: '🎉 Đúng rồi! Nấm men tí hon làm bột phồng!', hint: 'Nhớ các bạn tròn tròn trong cục bột khổng lồ nhé!' },
            { q: 'Nấm men ăn đường rồi nhả ra gì?', options: ['Khí làm bột phồng to', 'Nước chanh', 'Thêm bột mì'], answer: 0, praise: '🎉 Giỏi lắm! Đó là khí các-bô-níc!', hint: 'Nhớ cái gì đã thổi phồng quả bong bóng trên miệng chai nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Dưới nắp tớ vẫn còn nhột, lần sau tớ sẽ mang khăn để che! Hẹn bé chương sau, xem một ngọn núi lửa phun ngay trong bếp nhé!',
          do: [['show', 'khaychin'], ['show', 'banhcat'], ['hide', 'khay'], ['show', 'banhcun'], ['walk', 'noi', [A + 1.0, 0.25], [A + 0.95, 3], 1.5], ['delay', 900, ['rattle', 1300]], ['delay', 2400, ['pose', 'noi', 'cheer', [A + 0.95, 3], true]], ['pose', 'doozie', 'clap', [A - 0.1, 3]], ['pose', 'com', 'clap', [A + 1.8, 3]], ['delay', 1500, ['fx', [A + 0.8, 1.4, 0.3]]], ['delay', 1600, ['emit', 'confetti', [A + 0.8, 1.9, 0.1], { n: 26, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
