// Chương 39 · Internet (Charley Kline và Bill Duvall, đêm 29 tháng 10 năm 1969; rất nhiều người cùng làm). Nguồn: facts/ch39.md
// Ba khu trên một lối đi: a bưu cục dưới giàn hoa giấy (x -12,5) · b hai phòng máy ở hai thành phố, ban đêm (x 0) · c trạm Internet ven biển, biển cắt đôi (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const DOC = globalThis.innerHeight > globalThis.innerWidth;   // màn hình dọc: máy quay lùi xa hơn
const nb = (t) => (globalThis.innerWidth > 640 ? t.replace(/ /g, '\u00a0') : t);
const bien = (x, y, z = 0) => ({ at: 'bien', d: [x, y, z] });
// chữ cái chạy theo sợi dây từ phòng máy này sang phòng máy kia
const DUONG = [[B - 1.45, 0.95, -1.0], [B - 0.7, 1.45, -1.0], [B - 0.05, 2.12, -1.2], [B + 0.45, 2.12, -1.2], [B + 1.2, 1.4, -1.0], [B + 2.5, 1.12, -1.0]];
const CHAY = (k) => [['put', `chu${k}`, [B - 2.2, 0.95, -1.0], [0, 0, 0], 0], ['size', `chu${k}`, 1, 200, 0.2], ['emit', 'sparkle', [B - 2.2, 1.0, -0.95], { n: 8 }], ...DUONG.map((p, i) => ['delay', 260 + i * 330, ['put', `chu${k}`, p, [0, 0, 0], 330, 0]]), ['delay', 2280, ['hide', `chu${k}`]], ['delay', 2280, ['show', `maybill/in${k}`]], ['delay', 2280, ['emit', 'sparkle', 'maybill/in' + k, { n: 12 }]], ['delay', 2300, ['pose', 'duvall', 'cheer', [B + 3.0, 3]]]];
// bốn gói thư: chỗ trên giá vẽ, chỗ trên bàn ghép, chỗ trong khung
const O = [null, [-0.112, 0.087], [0.112, 0.087], [-0.112, -0.087], [0.112, -0.087]], BAN = [null, 0.45, -0.46, 0.15, -0.15];
const gia = (k) => ({ at: 'gia', d: [O[k][0], O[k][1], -O[k][1] * 0.12] }), khung = (k) => ({ at: 'khung', d: [O[k][0], 0.335 + O[k][1], 0.036 - O[k][1] * 0.12] }), ban = (k) => ({ at: 'banGhep', d: [BAN[k], 0.035, 0.2] });
const NGUYEN = [1, 2, 3, 4].flatMap((k) => [['show', `goi${k}`], ['put', `goi${k}`, gia(k), [-7, 0, 0], 0], ['hide', `goi${k}/so`], ['size', `goi${k}`, 1, 0]]);
const HANG = [null, -1.93, -1.79, -1.65, -1.51], hang = (k) => bien(HANG[k], 0.795, 0.0);
const CAT = (k) => ({ at: `goi${k}`, size: 66, do: [['show', `goi${k}/so`], ['emit', 'sparkle', `goi${k}`, { n: 8 }], ['put', `goi${k}`, { at: 'gia', d: [O[k][0] * 1.9, O[k][1] * 1.9 + 0.1, 0.14] }, [0, 0, 0], 300, 0.02], ['delay', 420, ['size', `goi${k}`, 0.62, 500]], ['delay', 420, ['put', `goi${k}`, hang(k), [0, 0, 0], 650, 0.12]]] });
const LAN = (k, t) => [['delay', t, ['size', `goi${k}`, 0.9, 400, 0.62]], ['delay', t, ['put', `goi${k}`, bien(-1.1, 0.2, 0.17), [0, 0, 0], 420, 0]], ['delay', t + 430, ['put', `goi${k}`, bien(1.05, 0.14, 0.17), [0, 0, 0], 1100, 0]], ['delay', t + 1540, ['put', `goi${k}`, bien(1.6, 0.95, 0.17), [0, 0, 0], 420, 0]], ['delay', t + 1980, ['put', `goi${k}`, ban(k), [-68, 0, 0], 700, 0.2]], ['delay', t + 1980, ['size', `goi${k}`, 1, 600, 0.9]]];
const DONE_CAT = [1, 2, 3, 4].flatMap((k) => [['show', `goi${k}/so`], ['size', `goi${k}`, 0.62, 0], ['put', `goi${k}`, hang(k), [0, 0, 0], 0]]);
const DA_TOI = [1, 2, 4].flatMap((k) => [['show', `goi${k}/so`], ['size', `goi${k}`, 1, 0], ['put', `goi${k}`, ban(k), [-68, 0, 0], 0]]);
export const CHAPTER_SCRIPT = {
  n: 39, id: 'phatminh-ch39', v: 1, icon: '🌐', title: 'Lá thư chạy trên mạng lưới máy tính',
  lesson: 'Mạng nối bé với cả thế giới. Tên, nhà ở và mật khẩu là bí mật, người lạ hỏi thì đừng trả lời, bé kể ngay với bố mẹ nhé!',
  cast: [['hien', 'Cô Hiền', 1.13], ['kline', 'Anh Kline', 1.13], ['duvall', 'Anh Duvall', 1.14], ['binh', 'Chú Bình', 1.14]],
  moods: { night: { tint: [0.82, 0.8, 0.98], sun: '#ffe4c8', k: 1.07, ambient: [0.21, 0.21, 0.31], exposure: 1.05, glow: 1 } },   // đèn trong phòng máy làm đêm ấm lên
  props: {
    maytinh: { zone: 'a', at: { at: 'quay', d: [0.5, 0, 0.02] }, rot: [0, 4, 0], scale: 1.12, off: ['manNa', 'manLa'] },
    tranh: { zone: 'a', at: [A + 1.9, 0.6, -0.8], hidden: true, hold: { offset: [0, 0.02, 0.2] } },
    may: { zone: 'b', at: { at: 'banKline', d: [0, 0, 0.02] }, scale: 1.1 },
    maybill: { zone: 'b', at: { at: 'banBill', d: [0, 0, 0.02] }, off: ['inL', 'inO', 'tat'], scale: 1.1 },
    ongnghe1: { zone: 'b', at: { at: 'banKline', d: [0.58, 0.07, 0.12] }, model: 'ongnghe', hold: { socket: 'L', offset: [0, 0.02, 0.03], euler: [0, 0, 70] } },
    ongnghe2: { zone: 'b', at: { at: 'banBill', d: [0.62, 0.07, 0.12] }, model: 'ongnghe', hold: { socket: 'L', offset: [0, 0.02, 0.03], euler: [0, 0, 70] } },
    chuL: { zone: 'b', at: [B - 2.2, 0.95, -1.0], hidden: true }, chuO: { zone: 'b', at: [B - 2.2, 0.95, -1.0], hidden: true },
    nhatky: { zone: 'b', at: [B - 1.2, 0.6, -0.8], hidden: true, hold: { offset: [0, 0.0, 0.2] } },
    goi1: { zone: 'c', at: gia(1), rot: [-7, 0, 0], off: ['so'] }, goi2: { zone: 'c', at: gia(2), rot: [-7, 0, 0], off: ['so'] }, goi3: { zone: 'c', at: gia(3), rot: [-7, 0, 0], off: ['so'] }, goi4: { zone: 'c', at: gia(4), rot: [-7, 0, 0], off: ['so'] },
    capA: { zone: 'c', at: 'bien', hidden: true }, capB: { zone: 'c', at: 'bien', hidden: true },
    tautha: { zone: 'c', at: bien(-1.28, 0.69, 0.12) }, neo: { zone: 'c', at: bien(-0.62, 0.03, 0.17), hidden: true },
    khung: { zone: 'c', at: { at: 'banGhep', d: [0, 0, -0.12] } },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['duongXi', -15.45, 1.26, -28, 1.07], ['camTuCau', -8.95, 1.3, 8, 1.05], ['chauHoa', -8.79, -1.12, -11, 1.13], ['meo', -8.04, -2.28, 32, 0.95], ['duongXi', -7.11, -0.78, -5, 1.08], ['camTuCau', -15.11, -2.08, 18, 0.96], ['meo', -17.65, -1.62, -10, 0.99], ['duongXi', -3.03, 1.24, -23, 0.93], ['camTuCau', 3.53, 1.34, -26, 0.99], ['chauHoa', 4.98, -1.21, 32, 1.03], ['duongXi', -4.93, -2.25, -34, 1.01], ['camTuCau', 5.02, -2.78, 0, 1.1], ['duongXi', 9.45, 1.33, -32, 1.15], ['camTuCau', 16.18, 1.32, 24, 0.97], ['chauHoa', 16.09, -1.64, -30, 1.05], ['meo', 18.35, -0.95, -25, 1.01], ['duongXi', 14.46, -2.17, -16, 0.97], ['chauHoa', 7.1, -0.95, -3, 1.06], ['chauHoa', 11.18, -2.25, -11, 0.99]],
  butterflies: [['Vang', -15.6, 1.2, -0.5, 0.45, 0.8], ['Hong', -8.6, 1.2, -0.6, 0.45, 0.7], ['Vang', 8.2, 1.1, -0.4, 0.45, 0.9], ['Xanh', 17.4, 1.15, -0.5, 0.45, 0.9]],
  scenes: [
    { id: 's1', title: 'Lá thư tới nhanh như chớp', zone: 'a', light: 'morning',
      camera: { target: [A + 0.1, 1.12, -0.7], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.5, 0.9, -0.8], yaw: 0, pitch: 6, dist: 4.6, fov: 41 },
      startActors: { com: { x: A + 2.2, z: -1.0, yaw: -45 }, doozie: { x: A - 0.45, z: -0.72, yaw: 40 }, gautruc: { x: A - 1.5, z: 0.2, yaw: 50 }, hien: { x: A + 0.3, z: -2.08, yaw: 15 }, sao: { x: A + 2.9, y: 1.6, z: 0.1, yaw: -30 } },
      setup: [['show', 'maytinh/manThu'], ['hide', 'maytinh/manNa'], ['hide', 'maytinh/manLa']],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Sáng nay ở bưu cục dưới giàn hoa giấy, cô Hiền giúp Cốm gửi một bức tranh cho Na, cô bạn ở hòn đảo rất xa.',
          do: [['hold', 'com', 'tranh'], ['pose', 'com', 'holdShow', [A + 1.6, 3]], ['pose', 'hien', 'reachTouch', 'maytinh'], ['delay', 2600, ['hide', 'maytinh/manThu']], ['delay', 2600, ['show', 'maytinh/manNa']], ['delay', 2650, ['emit', 'hearts', 'maytinh/manNa', { n: 7 }]]] },
        { voice: 'com', speaker: 'Cốm', text: 'A, bạn Na trả lời rồi! Thư giấy đi tàu ra đảo phải mất mấy ngày, sao lá thư này tới nhanh như chớp vậy nhỉ?',
          focus: { target: [A + 1.35, 0.95, -1.2], yaw: 0, pitch: 6, dist: 3.4, fov: 40 },
          do: [['hide', 'tranh'], ['hide', 'maytinh/manThu'], ['show', 'maytinh/manNa'], ['pose', 'com', 'cheer', [A + 1.7, 3], true], ['pose', 'hien', 'clap', [A + 0.9, 2]]] },
        { voice: 'gautruc', speaker: 'Gấu Trúc Mơ Màng', text: 'Oáp... Trang ba mươi chín sổ tôi ghi: thư trên mạng nằm hết trên một đám mây. Mây trôi tới đâu, thư rơi lộp bộp tới đó!',
          do: [['walk', 'gautruc', [A - 0.25, 0.05], [A - 0.05, 3], 1.5], ['delay', 900, ['hold', 'gautruc', 'so']], ['delay', 1000, ['pose', 'gautruc', 'holdShow', [A - 0.05, 3], true]], ['walk', 'doozie', [A + 0.75, -0.45], [A + 0.3, 1.6], 1.4], ['walk', 'com', [A + 1.7, -0.5], [A + 0.9, 1.6], 1.4]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Mây làm sao biết đường tới nhà Na? Sách bách khoa kể thư chạy trong những sợi dây, mà lần đầu tiên chỉ gửi được đúng hai chữ cái!',
          do: [['hold', 'gautruc', 'so'], ['hold', 'doozie', 'bachkhoa'], ['pose', 'doozie', 'holdShow', [A + 0.7, 3], true], ['pose', 'com', 'gasp', [A + 1.2, 2.4]]] },
        { voice: 'sao', speaker: 'Sao Ước', text: 'Lấp lánh! Cả nhóm chạy theo ánh sao nhé. Mình tới nước Mỹ, vào một đêm tháng mười năm 1969!',
          do: [['fly', 'sao', [A + 0.3, 1.62, 0.3], [A + 0.3, 3]], ['delay', 900, ['fx', [A + 0.3, 1.62, 0.35]]], ['delay', 1000, ['pose', 'com', 'cheer', [A + 1.6, 3]]], ['delay', 1100, ['pose', 'doozie', 'cheer', [A + 0.7, 3]]], ['delay', 1200, ['pose', 'gautruc', 'cheer', [A - 0.3, 3]]], ['delay', 1200, ['pose', 'hien', 'wave', [A + 0.4, 3]]]] },
      ] },
    { id: 's2', title: 'Hai chữ cái đầu tiên', zone: 'b', light: 'night',
      camera: { target: [B + 0.1, 1.14, -0.7], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [B + 0.1, 1.0, -0.8], yaw: 0, pitch: 6, dist: 5.2, fov: 41 },
      startActors: { com: { x: B - 3.1, z: -0.2, yaw: 60 }, doozie: { x: B + 1.25, z: -0.15, yaw: 40 }, gautruc: { x: B - 0.35, z: 0.2, yaw: 12 }, kline: { x: B - 1.12, z: -0.95, yaw: -8 }, duvall: { x: B + 3.78, z: -1.05, yaw: -30 }, sao: { x: B + 0.62, y: 1.5, z: 0.1, yaw: -10 } },
      setup: [['hide', 'maybill/inL'], ['hide', 'maybill/inO'], ['hide', 'maybill/tat'], ['show', 'maybill/den']],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Đêm hai mươi chín tháng mười năm 1969, anh sinh viên Charley Kline ở Los Angeles nối máy với anh Bill Duvall, ở một thành phố khác rất xa.',
          do: [['pose', 'kline', 'wave', [B - 0.7, 3]], ['delay', 1300, ['pose', 'duvall', 'wave', [B + 2.8, 3]]], ['delay', 2400, ['hold', 'kline', 'ongnghe1']], ['delay', 2400, ['pose', 'kline', 'wave', [B - 0.4, 3]]], ['delay', 2900, ['hold', 'duvall', 'ongnghe2']]] },
        { voice: 'kline', speaker: 'Anh Kline', text: 'Máy của anh chỉ có bàn phím và giấy in, chưa có màn hình đâu. Bé gõ giúp anh chữ L, rồi tới chữ O, gửi sang cho anh Bill nhé!',
          do: [['hide', 'maybill/inL'], ['hide', 'maybill/inO'], ['hold', 'kline', 'ongnghe1'], ['hold', 'duvall', 'ongnghe2'], ['pose', 'kline', 'pointAt', [B - 1.5, 2.2], true], ['pose', 'duvall', 'wave', [B + 3.0, 3]], ['walk', 'com', [B - 3.45, -0.6], [B - 2.6, 1.2], 1.3], ['pose', 'gautruc', 'wave', [B - 0.2, 3]], ['fly', 'sao', [B + 0.95, 1.9, -0.6], [B, 2]]],
          interactive: { type: 'tap', seq: true, hint: nb('👆 Gõ chữ L, rồi gõ chữ O'), settleMs: 2700, focus: { target: [B + 0.1, 1.12, -1.1], yaw: 0, pitch: 7, dist: DOC ? 6.8 : 4.7, fov: 41 },
            targets: [{ at: 'may/phimL', size: 74, do: [['move', 'may/phimL', [0, -0.022, 0], 120], ['delay', 200, ['move', 'may/phimL', [0, 0, 0], 160, [0, -0.022, 0]]], ...CHAY('L')] }, { at: 'may/phimO', size: 74, do: [['move', 'may/phimO', [0, -0.022, 0], 120], ['delay', 200, ['move', 'may/phimO', [0, 0, 0], 160, [0, -0.022, 0]]], ...CHAY('O')] }],
            onDone: [['hide', 'chuL'], ['hide', 'chuO'], ['show', 'maybill/inL'], ['show', 'maybill/inO'], ['pose', 'kline', 'cheer', [B - 0.6, 3]]], doneText: '📨 Hai chữ L và O tới nơi rồi!' } },
        { voice: 'duvall', speaker: 'Anh Duvall', text: 'Có chữ L rồi! Có chữ O rồi! Ơ kìa, máy bên này tự nhiên đứng im, hỏng mất rồi, anh Kline ơi!',
          focus: { target: [B + 2.75, 1.0, -1.0], yaw: 0, pitch: 6, dist: 3.6, fov: 40 },
          do: [['show', 'maybill/inL'], ['show', 'maybill/inO'], ['hold', 'duvall', 'ongnghe2'], ['pose', 'duvall', 'cheer', [B + 3.1, 3], true], ['walk', 'doozie', [B + 1.55, -0.3], [B + 2.2, 1.2], 1.3], ['delay', 2700, ['hide', 'maybill/den']], ['delay', 2700, ['show', 'maybill/tat']], ['delay', 2700, ['emit', 'smoke', { at: 'maybill', d: [0, 0.5, 0.1] }, { n: 16, area: [0.16, 0.04, 0.05] }]], ['delay', 2800, ['pose', 'duvall', 'gasp', [B + 3.1, 3], true]], ['delay', 2900, ['pose', 'doozie', 'gasp', [B + 1.9, 3]]]] },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Thế là tin nhắn đầu tiên trên mạng chỉ có hai chữ L, O. Một lát sau, máy chạy lại, hai anh gửi lần nữa và lần này thì được!',
          focus: { target: [B - 1.75, 1.0, -0.8], yaw: 0, pitch: 6, dist: 3.9, fov: 41 },
          do: [['hide', 'maybill/tat'], ['show', 'maybill/den'], ['hide', 'ongnghe1'], ['hold', 'kline', 'nhatky'], ['pose', 'kline', 'holdShow', [B - 1.0, 3]], ['walk', 'com', [B - 2.35, -0.45], [B - 2.1, 3], 1.4, 'clap'], ['walk', 'gautruc', [B - 0.35, -0.2], [B - 0.6, 3], 1.4, 'cheer'], ['pose', 'duvall', 'cheer', [B + 3.0, 3]], ['walk', 'doozie', [B + 1.35, -0.2], [B + 1.0, 3], 1.4, 'cheer'], ['delay', 900, ['emit', 'star', { at: 'kline', d: [0, 1.3, 0.2] }, { n: 10 }]]] },
      ] },
    { id: 's3', title: 'Lá thư cắt thành gói nhỏ', zone: 'c', light: 'day',
      camera: { target: [C - 0.1, 1.14, -0.8], yaw: 0, pitch: 7, dist: 6.5, fov: 41 }, close: { target: [C, 0.98, -0.8], yaw: 0, pitch: 6, dist: 5.2, fov: 41 },
      startActors: { com: { x: C - 1.45, z: -0.15, yaw: 40 }, doozie: { x: C + 2.35, z: -0.2, yaw: -35 }, gautruc: { x: C + 3.25, z: 0.1, yaw: -45 }, binh: { x: C - 2.55, z: -0.35, yaw: 25 }, sao: { x: C + 3.5, y: 1.75, z: 0.1, yaw: -30 } },
      setup: [...NGUYEN, ['hide', 'neo'], ['hide', 'capA'], ['hide', 'capB'], ['put', 'tautha', bien(-1.28, 0.69, 0.12), [0, 0, 0], 0]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Rồi nhiều mạng nhỏ nối lại thành một mạng lớn, gọi là Internet. Tháng mười một năm 1997, Việt Nam nối vào, lúc đầu chỉ chừng ba trăm người dùng.',
          do: [['pose', 'binh', 'wave', [C - 1.6, 3]], ['delay', 1600, ['pose', 'com', 'wave', [C - 2.0, 2]]], ['delay', 2600, ['pose', 'doozie', 'cheer', [C + 1.8, 3]]]] },
        { voice: 'binh', speaker: 'Chú Bình', text: 'Thư sang nước khác hầu hết chạy trong dây cáp nằm dưới đáy biển. Bé kéo cho con tàu thả cáp đi từ bờ bên này sang bờ bên kia nhé!',
          do: [['hide', 'capB'], ['hide', 'neo'], ['walk', 'com', [C - 2.35, 0.05], [C - 1, -1], 1.4], ['walk', 'binh', [C - 3.05, -0.1], [C - 2.2, 1.6], 1.4], ['walk', 'doozie', [C + 3.05, -0.3], 'bien', 1.4], ['walk', 'gautruc', [C + 3.75, 0.1], 'bien', 1.4], ['delay', 900, ['pose', 'binh', 'pointAt', [C - 1.2, 0.2], true]]],
          interactive: { type: 'slider', from: '⚓', to: '🏝️', hint: nb('🚢 Kéo cho tàu thả cáp xuống biển'), focus: { target: [C + 0.55, 0.94, -1.4], yaw: 0, pitch: 5, dist: 3.7, fov: 40 },
            drive: [['move', 'tautha', [2.56, 0, 0], [0, 0, 0]], ['size', 'capA', [1, 1, 1], [0.02, 1, 1]], ['move', 'capA', [0, 0, 0], [-1.545, 0, 0]]], steps: [{ at: 0.3, do: [['emit', 'bubbles', bien(-0.6, 0.2, 0.15), { n: 8, area: [0.1, 0.05, 0.02] }]], hint: nb('🐠 Dây cáp nằm êm dưới đáy biển...') }, { at: 0.7, do: [['emit', 'bubbles', bien(0.5, 0.2, 0.15), { n: 8, area: [0.1, 0.05, 0.02] }]] }],
            onDone: [['show', 'capA'], ['size', 'capA', 1, 0], ['move', 'tautha', [2.56, 0, 0], 0], ['emit', 'sparkle', bien(1.5, 0.8, 0.1), { n: 14 }], ['pose', 'doozie', 'clap', [C + 2.4, 3]]], doneText: '🌊 Hai bờ đã nối với nhau!' } },
        { voice: 'binh', speaker: 'Chú Bình', text: 'Thư lớn thì cắt thành gói nhỏ có đánh số. Ba nhà khoa học cùng nghĩ ra mẹo này đấy! Bé chạm vào từng phần bức tranh để cắt nhé!',
          do: [...NGUYEN, ['show', 'capA'], ['size', 'capA', 1, 0], ['move', 'tautha', [2.56, 0, 0], 0], ['hide', 'neo'], ['walk', 'com', [C - 2.75, 0.0], 'gia', 1.3], ['walk', 'binh', [C - 3.4, -0.2], [C - 2.4, 1.2], 1.3], ['delay', 800, ['pose', 'binh', 'pointAt', 'gia', true]]],
          interactive: { type: 'tap', hint: nb('✂️ Chạm bốn phần bức tranh'), settleMs: 1500, focus: { target: [C - 1.35, 1.0, -1.05], yaw: 0, pitch: 6, dist: 2.7, fov: 40 }, targets: [CAT(1), CAT(2), CAT(3), CAT(4)],
            onDone: [...DONE_CAT, ['pose', 'com', 'clap', 'gia'], ...LAN(1, 500), ...LAN(2, 900), ...LAN(4, 1300), ['delay', 600, ['focus', { target: [C + 1.0, 0.94, -1.3], yaw: 0, pitch: 5, dist: 4.4, fov: 41 }]]], doneText: '📦 Bốn gói nhỏ, một, hai, ba, bốn!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ối, dây cáp vướng mỏ neo mất rồi! Không sao, gói số ba đi vòng qua hòn đảo giữa. Bé chạm từng trạm để chuyền gói đi nhé!',
          do: [...DA_TOI, ['show', 'goi3/so'], ['size', 'goi3', 0.62, 0], ['put', 'goi3', hang(3), [0, 0, 0], 0], ['show', 'capB'], ['show', 'neo'], ['emit', 'bubbles', bien(-0.62, 0.3, 0.15), { n: 14, area: [0.08, 0.1, 0.02] }], ['walk', 'doozie', [C + 2.62, -0.35], [C + 1.9, 2], 1.4], ['delay', 700, ['pose', 'doozie', 'gasp', [C + 1.9, 3], true]], ['walk', 'gautruc', [C + 4.35, 0.0], 'bien', 1.4]],
          interactive: { type: 'tap', seq: true, hint: nb('🏝️ Chạm từng trạm để chuyền gói'), settleMs: 1500, focus: { target: [C + 0.75, 0.98, -1.4], yaw: 0, pitch: 5, dist: 3.8, fov: 40 },
            targets: [{ at: bien(-0.72, 0.16, 0.12), size: 70, do: [['size', 'goi3', 0.9, 400, 0.62], ['put', 'goi3', bien(-0.8, 0.19, 0.17), [0, 0, 0], 520, 0]] }, { at: bien(0.02, 0.86, 0.05), size: 74, do: [['put', 'goi3', bien(-0.4, 0.4, 0.17), [0, 0, 0], 320, 0], ['delay', 330, ['put', 'goi3', bien(0.02, 0.98, 0.17), [0, 0, 0], 380, 0]], ['delay', 720, ['emit', 'sparkle', bien(0.02, 0.98, 0.17), { n: 10 }]]] }, { at: bien(0.8, 0.16, 0.12), size: 70, do: [['put', 'goi3', bien(0.42, 0.4, 0.17), [0, 0, 0], 300, 0], ['delay', 310, ['put', 'goi3', bien(0.85, 0.17, 0.17), [0, 0, 0], 340, 0]]] }, { at: bien(1.66, 0.86, 0.05), size: 74, do: [['put', 'goi3', bien(1.6, 0.95, 0.17), [0, 0, 0], 460, 0], ['delay', 480, ['put', 'goi3', ban(3), [-68, 0, 0], 650, 0.2]], ['delay', 480, ['size', 'goi3', 1, 550, 0.9]]] }],
            onDone: [['pose', 'doozie', 'cheer', [C + 1.9, 3]], ['pose', 'com', 'cheer', [C - 1.8, 3]]], doneText: '👏 Đường tắc thì đi vòng!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Tới nơi rồi mà các gói lộn xộn quá! Bé nhìn số trên gói, ghép lại theo thứ tự một, hai, ba, bốn giúp Cốm nhé!',
          do: [...DA_TOI, ['show', 'goi3/so'], ['size', 'goi3', 1, 0], ['put', 'goi3', ban(3), [-68, 0, 0], 0], ['show', 'capA'], ['show', 'capB'], ['walk', 'doozie', [C + 2.55, -0.72], [C + 3.1, 2], 1.8], ['walk', 'gautruc', [C + 5.2, -0.3], [C + 4.4, 2], 1.8], ['walk', 'com', [C + 4.62, -0.78], [C + 4.1, 2], 3.2], ['delay', 2600, ['pose', 'com', 'clap', [C + 4.2, 3], true]]],
          interactive: { type: 'drag', seq: true, hint: nb('🧩 Kéo gói một, hai, ba, bốn vào khung'), settleMs: 700, focus: { target: [C + 3.6, 0.79, -1.0], yaw: 0, pitch: 9, dist: 2.05, fov: 40 },
            items: [1, 2, 3, 4].map((k) => ({ prop: `goi${k}`, to: khung(k), rot: [-7, 0, 0], size: 72, goalSize: 72, do: [['emit', 'sparkle', khung(k), { n: 6 }], ['delay', 260, ['hide', `goi${k}/so`]]] })),
            onDone: [...[1, 2, 3, 4].flatMap((k) => [['put', `goi${k}`, khung(k), [-7, 0, 0], 0], ['hide', `goi${k}/so`]]), ['emit', 'hearts', { at: 'khung', d: [0, 0.6, 0.1] }, { n: 8 }], ['pose', 'com', 'cheer', [C + 4.3, 3]], ['pose', 'doozie', 'clap', [C + 2.9, 3]]], doneText: '🎨 Bức tranh lại nguyên vẹn rồi!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Internet là những con đường nối các máy. Còn trang web giống thư viện, cửa hàng dọc đường, do ông Tim Berners-Lee nghĩ ra sau. Nhiều người cùng góp sức lắm!',
          focus: { target: [C + 1.75, 1.0, -0.8], yaw: 0, pitch: 6, dist: 4.6, fov: 41 },
          do: [...[1, 2, 3, 4].flatMap((k) => [['put', `goi${k}`, khung(k), [-7, 0, 0], 0], ['hide', `goi${k}/so`], ['size', `goi${k}`, 1, 0]]), ['hide', 'neo'], ['walk', 'doozie', [C + 1.65, -0.35], [C + 1.65, 3], 1.9], ['delay', 1000, ['pose', 'doozie', 'cheer', [C + 1.65, 3], true]], ['walk', 'com', [C + 3.45, -0.35], [C + 3.0, 3], 1.7], ['walk', 'gautruc', [C + 2.62, -0.1], [C + 2.4, 3], 2.6], ['walk', 'binh', [C + 0.45, -0.45], [C + 0.7, 3], 3.2, 'clap'], ['fly', 'sao', [C + 3.6, 1.8, -0.2], [C + 2.6, 3]]] },
      ] },
    { id: 's4', title: 'Cánh cửa không mở cho người lạ', zone: 'a', light: 'golden', travelMs: 5800,
      camera: { target: [A + 0.1, 1.1, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 0.35, 0.9, -0.3], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { com: { x: A + 1.55, z: -0.3, yaw: -30 }, doozie: { x: A - 1.0, z: 0.05, yaw: 40 }, gautruc: { x: A + 0.25, z: 0.25, yaw: 0 }, hien: { x: A + 0.45, z: -2.08, yaw: 5 }, sao: { x: A + 2.5, y: 1.6, z: 0.1, yaw: -30 } },
      setup: [['hide', 'tranh'], ['show', 'maytinh/manThu'], ['hide', 'maytinh/manNa'], ['hide', 'maytinh/manLa']],
      beats: [
        { voice: 'gautruc', speaker: 'Gấu Trúc Mơ Màng', text: 'Tôi tỉnh ngủ hẳn rồi! Thư có nằm trên mây đâu, thư chạy dưới đáy biển cơ mà. Bé xóa đám mây rơi thư giúp tôi nhé!',
          focus: { target: [A + 0.25, 0.62, 0.45], yaw: 0, pitch: 6, dist: 2.3, fov: 40, up: 0.07 }, do: [['hold', 'gautruc', 'so'], ['pose', 'gautruc', 'holdShow', [A + 0.25, 3]]],
          interactive: { type: 'erase', doneText: '✏️ Trang ba mươi chín đúng rồi!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Chuẩn luôn! Trang ba mươi chín giờ ghi: thư được cắt thành gói nhỏ, chạy qua nhiều máy, nhiều dây cáp, tới nơi thì ghép lại.',
          do: [['hold', 'gautruc', 'so'], ['so', 'dung'], ['pose', 'gautruc', 'holdShow', [A + 0.25, 3]], ['pose', 'doozie', 'clap', [A - 0.6, 3], true]] },
        { voice: 'com', speaker: 'Cốm', text: 'Ơ, có người lạ nhắn tin hỏi tên, hỏi nhà ở đâu, hỏi cả mật khẩu nữa. Bé ơi, Cốm nên làm gì bây giờ?',
          do: [['hide', 'so'], ['hide', 'maytinh/manThu'], ['show', 'maytinh/manLa'], ['walk', 'com', [A + 2.15, -0.95], [A + 1.6, 2.4], 1.5], ['delay', 1000, ['pose', 'com', 'gasp', [A + 1.7, 3], true]], ['walk', 'gautruc', [A - 0.54, -0.68], [A + 0.4, 1.6], 1.5, 'gasp'], ['walk', 'doozie', [A - 1.18, -0.05], [A + 0.2, 1.8], 1.4], ['pose', 'hien', 'inspectGlasses', 'maytinh']],
          interactive: { type: 'pick', hint: '🔒 Cốm nên...', options: ['Không trả lời, gọi người lớn', 'Kể hết cho người ta'], answer: 0, wrong: '🔒 Mấy điều ấy là bí mật của Cốm mà. Chọn lại nhé!', focus: { target: [A + 1.05, 0.98, -1.2], yaw: 0, pitch: 6, dist: 3.4, fov: 40 },
            doneText: '💛 Đúng rồi, gọi ngay cô Hiền!', doneSay: 'Đúng rồi! Người lạ hỏi thì mình không trả lời, kể ngay với bố mẹ hay thầy cô nhé.', onDone: [['hide', 'maytinh/manLa'], ['show', 'maytinh/manNa'], ['pose', 'hien', 'clap', [A + 1.0, 3]], ['pose', 'com', 'cheer', [A + 1.7, 3]], ['emit', 'hearts', 'maytinh/manNa', { n: 6 }]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Bé ơi, trả lời hai câu hỏi nhỏ để gấp trang sổ thật đẹp nhé!', do: [['hide', 'maytinh/manLa'], ['show', 'maytinh/manNa'], ['walk', 'gautruc', [A + 0.25, 0.15], [A + 0.25, 5], 1.6, 'cheer'], ['walk', 'com', [A + 1.45, 0.0], [A + 1.3, 5], 1.5, 'cheer'], ['walk', 'doozie', [A - 0.95, 0.05], [A - 0.8, 5], 1.5, 'cheer']],
          interactive: { type: 'quiz', questions: [
            { q: 'Tin nhắn đầu tiên trên mạng có mấy chữ cái?', options: ['Một trăm chữ', 'Mười chữ', 'Chỉ hai chữ'], answer: 2, praise: '🎉 Đúng rồi! Chữ L và chữ O!', hint: 'Nhớ hai chữ bé gõ giúp anh Kline nhé!' },
            { q: 'Thư sang nước khác thường đi bằng đường nào?', options: ['Dây cáp dưới đáy biển', 'Một đám mây to', 'Chim bồ câu'], answer: 0, praise: '🎉 Giỏi lắm! Con tàu đã thả cáp xuống đó mà!', hint: 'Nhớ con tàu bé kéo qua biển nhé!' } ] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Trang ba mươi chín đã gấp lại ngay ngắn. Hẹn bé ở trang sau, nơi có món đồ hay nói bỗng muốn rời bức tường để đi dạo phố!',
          do: [['pose', 'gautruc', 'cheer', [A + 0.25, 3]], ['pose', 'com', 'clap', [A + 1.3, 3]], ['pose', 'doozie', 'cheer', [A - 0.8, 3]], ['pose', 'hien', 'wave', [A + 0.5, 3]], ['fx', [A + 0.25, 1.4, 0.4]], ['emit', 'confetti', [A + 0.25, 1.8, 0.3], { n: 24, area: [0.8, 0.1, 0.2] }]] },
      ] },
  ],
};
