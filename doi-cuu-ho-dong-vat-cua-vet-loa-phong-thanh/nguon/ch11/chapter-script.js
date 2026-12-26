// Chương 11 · Cá voi xanh, bạn khổng lồ của đại dương (lớn nhất, ăn tép tí hon bằng tấm sừng lọc, lặn sâu thì tim đập rất chậm). Nguồn: facts/ch11.md
// Ba khu: a boong tàu nghiên cứu giữa biển (x -12,5) · b sàn ngắm treo dưới nước xanh thẫm (x 0) · c ô cửa tròn khổng lồ (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A + 4.0, 0.80, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
// cá voi cỡ thật so với các bạn: dài 16 mét trong truyện. Ở khu a chỉ nhô cái lưng, ở khu b lướt sau lan can
const SA = 26, DAO = [A - 0.2, -2.42, -9.4], PHUN = [DAO[0] - 0.152 * SA, -0.2, DAO[2]];
const SB = 28, ZB = -5.7, YB = 0.35, V = (x, y = YB, z = ZB) => [B + x, y, z];
const LUNG = { target: [A - 1.6, 0.75, -9], yaw: 0, pitch: 4, dist: 8.4, fov: 41, up: 0.03 };
const SUON = { target: [B, 2.0, -4.6], yaw: 0, pitch: 2, dist: 5.0, fov: 41, up: 0.04 };
const DO = { target: [B, 1.45, -4], yaw: 0, pitch: 8, dist: 9.2, fov: 41, up: 0.02 };
const ME = { at: [C - 0.12, 0.38, -1.95], s: 9 }, MIENG = { target: [C + 0.12, 1.36, -1.6], yaw: 0, pitch: 6, dist: 4.5, fov: 40, up: 0.04 };
const TIM = { target: [C - 0.1, 1.10, -1.4], yaw: 0, pitch: 6, dist: 4.7, fov: 41, up: 0.05 };
const SAU = { target: [C + 1.62, 1.36, -1.8], yaw: 0, pitch: 5, dist: 5.2, fov: 41, up: 0.03 };
const boi = (k, a = 1, hz = 0.13) => [...['d1', 'd2', 'd3', 'd4'].map((j, i) => ['flap', `${k}/${j}`, 'z', a * [2.2, 3.4, 5, 9][i], hz, 1 - i * 0.12]), ['flap', `${k}/vayA`, 'x', 5 * a, hz, 0.3], ['flap', `${k}/vayB`, 'x', -5 * a, hz, 0.3]];   // quẫy đuôi lên xuống thật chậm
const tho = (t) => [['delay', t, ['sfx', 'whoosh', 0.9]], ['delay', t, ['show', 'hoi']], ['delay', t, ['size', 'hoi', [1, 1, 1], 700, [0.35, 0.05, 0.35]]], ['delay', t, ['emit', 'spray', [PHUN[0], PHUN[1] + 0.3, PHUN[2]], { n: 16, area: [0.2, 0.2, 0.1] }]], ['delay', t + 1500, ['size', 'hoi', [1.5, 0.9, 1.5], 1100]], ['delay', t + 1500, ['fade', 'hoi', 0, 1100, 1]], ['delay', t + 2650, ['hide', 'hoi']]];
const dap = (t = 0, v = 1) => [['delay', t, ['size', 'tim/nT', 1.12, 130]], ['delay', t, ['size', 'tim/nP', 1.12, 130]], ['delay', t + 150, ['size', 'tim/nT', 1, 260]], ['delay', t + 150, ['size', 'tim/nP', 1, 260]], ['delay', t + 190, ['size', 'tim/tT', 1.09, 130]], ['delay', t + 190, ['size', 'tim/tP', 1.09, 130]], ['delay', t + 190, ['sfx', 'beat', v]], ['delay', t + 340, ['size', 'tim/tT', 1, 420]], ['delay', t + 340, ['size', 'tim/tP', 1, 420]]];   // tâm nhĩ rồi tới tâm thất
const phong = (ms) => [['size', 'mieng/hong', [1.08, 2.2, 1.22], ms]];
export const CHAPTER_SCRIPT = {
  n: 11, id: 'dongvatla-ch11', v: 1, icon: '🐋', title: 'Cá voi xanh, bạn khổng lồ của đại dương',
  lesson: 'Cá voi xanh là loài vật lớn nhất. Bạn ấy lọc tép tí hon bằng tấm sừng, và khi lặn sâu thì tim đập rất chậm.',
  cast: [['daiduong', 'Cô Đại Dương', 1.14]],
  props: {
    dao: { zone: 'a', model: 'cavoi', scale: SA, at: DAO, rot: [0, 180, 0] },
    hoi: { zone: 'a', model: 'cothoi', scale: 3.6, at: [PHUN[0], PHUN[1] - 0.25, PHUN[2]], hidden: true },
    thung: { zone: 'a', scale: 1.15, at: [A + 0.95, 0.03, 0.42], hidden: true },
    chai: { zone: 'a', scale: 1.25, at: [A - 0.55, 0.12, 0.55], rot: [0, 25, 84], hidden: true },
    tui: { zone: 'a', scale: 1.35, at: [A + 0.12, 0.03, 0.85], hidden: true },
    voi: { zone: 'b', model: 'cavoi', scale: SB, at: V(-25, -16, -17), hidden: true },
    heo1: { zone: 'b', model: 'caheo', scale: 4.0, at: [B + 20, 2, -14], hidden: true },
    heo2: { zone: 'b', model: 'caheo', scale: 3.6, at: [B + 20, 2, -14], hidden: true },
    heo3: { zone: 'c', model: 'caheo', scale: 4.0, at: [C + 14, 2, -13], hidden: true },
    buyt1: { zone: 'b', model: 'xebuyt', scale: 0.95, at: [B - 0.85, 0.78, 0.1], hidden: true },
    buyt2: { zone: 'b', model: 'xebuyt', scale: 0.95, at: [B + 0.65, 0.78, 0.1], hidden: true },
    tepb: { zone: 'b', model: 'tepbay', scale: 1.15, at: [B + 0.45, 0.95, -0.1], hidden: true },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    mieng: { zone: 'c', scale: ME.s, at: ME.at, rot: [6, -12, 0], hidden: true },
    tepm: { zone: 'c', model: 'tepbay', scale: 1.25, at: [C + 2.25, 0.85, -1.75], hidden: true },
    nuocphun: { zone: 'c', scale: 1.7, at: [C + 0.12, 1.42, -1.42], rot: [0, -12, 0], hidden: true },
    tim: { zone: 'c', model: 'timvoi', scale: 7.4, at: [C - 0.25, 0.14, -1.95], hidden: true },
    xedung: { zone: 'c', scale: 1.42, at: [C + 1.62, 0.10, -1.50], rot: [0, 160, 0], hidden: true },
    banguoi: { zone: 'c', scale: 1.18, at: [C - 1.78, 0.03, -0.80], rot: [0, 10, 0], off: ['n1', 'n2', 'n3'] },
    nho: { zone: 'c', model: 'cavoi', scale: 2.0, at: 'noi', rot: [6, 0, 0] },
  },
  moods: { biensau: { fs: 6, fe: 30, fog: '#5c98c2', clear: [0.30, 0.54, 0.72], sky: ['#b0dcec', '#84bcd8', '#68a4cc', '#5c98c2', '#5690ba'] }, bien: { fog: '#56a4cc', clear: [0.24, 0.58, 0.80], fs: 8, fe: 34, sky: ['#ccf0f6', '#9cd6ea', '#6cb8da', '#56a4cc', '#509ec8'] } },
  flocks: [{ model: 'chim', at: [A - 3, 4.6, -13], r: [7, 0.6, 2], n: 6, v: 0.7, s: 1.4, kind: 'fly' }, { model: 'tep', at: [B + 3.4, 2.7, -2.8], r: [1.5, 0.35, 0.5], n: 42, v: 0.25, s: 1.5, gather: 6 }, { model: 'tep', at: [C - 4.2, 2.5, -3.0], r: [1.2, 0.35, 0.5], n: 34, v: 0.25, s: 1.5, gather: 6, ph: 1 }],
  // trang trí quanh sân (shared/dress.js)
  dress: [],
  butterflies: [],
  scenes: [
    { id: 's1', title: 'Hòn đảo biết thở', zone: 'a', light: 'day',
      camera: { target: [A + 0.1, 1.22, -0.5], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [A + 0.6, 0.90, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { daiduong: { x: A + 1.45, z: -0.75, yaw: -12 }, com: { x: A - 0.35, z: 0.2, yaw: 8 }, doozie: { x: A - 1.15, z: -0.1, yaw: 15 }, vet: { x: A + 0.6, z: 0.15, yaw: 5 }, cunkl: { x: A + 2.35, z: 0.35, yaw: -20 } },
      setup: [['bob', 'dao', [0, 0.10, 0], 0.12]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Xe Tin Nóng theo tàu Sóng Xanh ra giữa Ấn Độ Dương, ngoài khơi Xri Lan-ca. Bốn bề chỉ có nước. Cô Đại Dương vẫy cả đội!',
          do: [['pose', 'daiduong', 'wave', [A + 0.8, 3]], ['delay', 1300, ['pose', 'com', 'wave', [A, 3]]], ['delay', 1900, ['pose', 'cunkl', 'wave', [A + 1.9, 3]]], ['delay', 2300, ['bay', 1300]]] },
        { voice: 'daiduong', speaker: 'Cô Đại Dương', text: 'Chào các cháu! Biển ở đây sâu hun hút nên nước xanh thẫm. Cô tắt máy tàu rồi, mình đứng yên bên lan can chờ xem nhé!',
          focus: { target: [A + 1.05, 0.96, -0.7], yaw: 0, pitch: 5, dist: 3.4, fov: 41, up: 0.05 },
          do: [['walk', 'com', [A + 0.25, 0.0], [A + 1.0, 2], 1.4], ['walk', 'vet', [A - 0.6, 0.3], [A + 0.4, 3], 1.6], ['pose', 'daiduong', 'wave', [A + 1.0, 3], true], ['delay', 2200, ['pose', 'daiduong', 'pointAt', [A + 0.4, 1.0], true]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ơ kìa! Có cái gò xám xanh vừa nhô lên giữa biển! Trơn bóng, dài ơi là dài, dài hơn cả con tàu mình đứng!',
          focus: LUNG, do: [['move', 'dao', [0, 0, 0], 2600, [0, -0.95, 0]], ['delay', 400, ['sfx', 'splash', 0.6]], ['delay', 600, ['emit', 'splash', [DAO[0] - 3.6, -0.55, DAO[2] + 0.6], { n: 12, area: [0.4, 0.05, 0.2] }]], ['delay', 1200, ['emit', 'splash', [DAO[0] + 1.5, -0.55, DAO[2] + 0.6], { n: 12, area: [2.4, 0.05, 0.2] }]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Đảo mới mọc giữa biển! Đảo tròn, đảo trơn, chưa có cây dừa nào! Lên bảng, phát loa cho cả đại dương nghe!',
          focus: BANG,
          do: [['walk', 'vet', [A + 3.5, 0.1], [A + 3.8, 3], 3.0], ['walk', 'cunkl', [A + 2.1, 0.4], [A + 3.0, 3], 1.6], ['walk', 'com', [A + 1.0, 0.25], [A + 2.4, 2], 2.0], ['walk', 'daiduong', [A + 1.45, -0.75], [A + 2.5, 1.5], 1.6], ['delay', 1500, ['pose', 'vet', 'pointAt', [A + 4.2, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 3.6, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Đảo gì mà thở phù một cái, hơi nước bay cao vút thế kia? Cậu mới liếc có một giây, đã nhìn kỹ chưa?',
          focus: { ...LUNG, target: [A - 2.6, 1.25, -9] }, do: [...tho(500), ...tho(4300), ['delay', 5200, ['xu', 1500]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Đảo thì làm sao biết thở được! Cô ơi, tụi cháu muốn nhìn tận mắt. Dưới nước có chỗ nào đứng xem an toàn không ạ?',
          do: [['walk', 'com', [A + 1.55, 0.35], [A + 1.7, 3], 1.5], ['walk', 'daiduong', [A + 2.3, -0.55], [A + 1.9, 3], 1.4], ['walk', 'cunkl', [A + 2.6, 0.45], [A + 2.2, 4], 1.4], ['delay', 900, ['pose', 'com', 'cheer', [A + 1.7, 3], true]], ['delay', 2600, ['pose', 'daiduong', 'wave', [A + 1.9, 3]]]] },
      ] },
    { id: 's2', title: 'Bức tường xanh biết bơi', zone: 'b', light: 'biensau',
      camera: { target: [B, 1.35, -0.5], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [B - 0.2, 1.0, -0.5], yaw: 0, pitch: 5, dist: 4.5, fov: 41 },
      startActors: { daiduong: { x: B - 2.35, z: 0.05, yaw: 20 }, vet: { x: B - 3.1, z: 0.35, yaw: 22 }, com: { x: B + 1.35, z: 0.15, yaw: -20 }, doozie: { x: B + 2.1, z: 0.3, yaw: -25 }, cunkl: { x: B - 1.5, z: 0.4, yaw: 15 } },
      setup: [['show', 'voi'], ...boi('voi'), ...['heo1', 'heo2'].flatMap((h, i) => [['path', h, [[B + 9, 3.6, -13], [B + 2, 4.1, -14], [B - 7, 3.3, -15], [B - 11, 3.0, -17], [B, 3.4, -19], [B + 11, 3.2, -16]], 38000, { loop: true, start: 0.05 + i * 0.06 }]]), ['path', 'voi', [V(-25, -16, -17), V(-22, -9, -14), V(-18, -2, -11), V(-14.5, YB, -8.2)], 10000, { pitch: 0.5 }], ['emit', 'bubbles', [B - 4.6, 0.0, -2.0], { loop: true, rate: 3, area: [0.5, 0.1, 0.3] }], ['emit', 'motes', [B, 1.8, -1.5], { loop: true, rate: 7, area: [4, 1.6, 1.5] }]],
      beats: [
        { voice: 'daiduong', speaker: 'Cô Đại Dương', text: 'Sàn ngắm này treo dưới tàu, đứng yên một chỗ. Mình không bơi lại gần, không đuổi theo. Bạn ấy muốn qua thì tự bạn ấy qua.',
          do: [['delay', 3900, ['show', 'heo1']], ['delay', 3900, ['show', 'heo2']], ['pose', 'daiduong', 'wave', [B - 2.0, 3], true], ['delay', 2200, ['pose', 'daiduong', 'pointAt', [B - 1.6, 1.4], true]], ['delay', 1500, ['pose', 'com', 'cheer', [B + 1.2, 3]]], ['delay', 2800, ['pose', 'cunkl', 'wave', [B - 1.3, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Có bức tường xanh đang trôi tới! Ơ, tường mà có mắt kìa! Là cá voi xanh, loài vật lớn nhất trên đời!',
          focus: { target: [B + 0.1, 1.42, -1.0], yaw: 0, pitch: 4, dist: 6.0, fov: 41, up: 0.05 },
          do: [['path', 'voi', [V(-14.5, YB, -8.0), V(-11, YB, -6.6), V(-7.2)], 6500, { pitch: 0 }], ['delay', 600, ['sfx', 'hum', 0.8]], ['walk', 'daiduong', [B - 3.0, 0.1], [B - 2.2, 3], 1.5], ['walk', 'cunkl', [B - 2.2, 0.45], [B - 1.6, 3], 1.5], ['walk', 'vet', [B - 3.75, 0.35], [B - 3, 3], 1.5], ['walk', 'com', [B + 1.9, 0.2], [B + 0.9, 1.4], 1.4], ['walk', 'doozie', [B + 2.7, 0.3], [B + 1.8, 1.6], 1.4], ['delay', 2600, ['pose', 'com', 'gasp', [B + 1.0, 1.6], true]], ['delay', 3300, ['pose', 'doozie', 'gasp', [B + 1.9, 1.6]]], ['delay', 3600, ['pose', 'cunkl', 'gasp', [B - 1.6, 2]]], ['delay', 3900, ['bay', 1600]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Bạn ấy lướt chậm thật chậm, nhìn mãi chưa hết! Bé kéo thanh cho bạn ấy trôi qua, từ mõm tới tận chiếc đuôi nhé!',
          focus: SUON, do: [['path', 'voi'], ['put', 'voi', V(-7.2), [0, 0, 0], 700]],
          interactive: { type: 'slider', hint: '🐋 Kéo cho bạn ấy lướt qua', from: '👃', to: '🌊', focus: SUON, drive: [['path', 'voi', [V(-7.2), V(-3.5), V(0), V(3.6), V(7.0)], null, { face: false }]],
            steps: [{ at: 0.14, hint: '👁️ Con mắt kìa!', do: [['sfx', 'ding', 0.5]] }, { at: 0.30, hint: '🤚 Vây ngực ngắn ngắn', do: [['sfx', 'ding', 0.5]] }, { at: 0.48, hint: '😮 Vẫn chưa hết lưng!', do: [['sfx', 'hum', 0.7]] }, { at: 0.72, hint: '🔺 Vây lưng bé tẹo', do: [['sfx', 'ding', 0.5]] }, { at: 0.88, hint: '🌊 Đuôi nằm ngang', do: [['sfx', 'whoosh', 0.6]] }], doneText: '🌊 Hết rồi! Đuôi nằm ngang, quẫy lên quẫy xuống!' } },
        { voice: 'daiduong', speaker: 'Cô Đại Dương', text: 'Loài này có con dài hơn ba mươi mét. Bạn ở đây nhỏ hơn mà vẫn dài bằng hai xe buýt. Bé xếp thử hai xe buýt xem!',
          focus: DO, do: [['path', 'voi', [V(7.0), V(13, 0, -10), V(12, -0.4, -18), V(0, -0.8, -21), V(-12, -1, -17), V(-11, -1, -10.5), V(-5, -0.95, -9), [B, -0.95, -9]], 8000, { pitch: 0 }], ['walk', 'com', [B + 4.1, 0.2], [B + 3.2, 2], 2], ['walk', 'doozie', [B + 4.8, 0.35], [B + 3.8, 2], 2], ['walk', 'cunkl', [B - 3.7, 0.55], [B - 2.6, 3], 1.8], ['walk', 'daiduong', [B - 4.4, 0.0], [B - 3.4, 3], 1.6], ['walk', 'vet', [B - 5.05, 0.4], [B - 4, 3], 1.6], ['show', 'buyt1'], ['show', 'buyt2'], ['size', 'buyt1', 1, 500, 0.1], ['size', 'buyt2', 1, 500, 0.1], ['delay', 500, ['sfx', 'pop']]],
          interactive: { type: 'drag', hint: '🚌 Kéo xe buýt lên đo cá voi', focus: DO, settleMs: 1300, items: [{ prop: 'buyt1', to: [B - 3.95, 2.0, -9], size: 104, do: [['size', 'buyt1', 8.3, 900], ['sfx', 'honk'], ['emit', 'bubbles', [B - 3.9, 2.2, -8], { n: 16, area: [3, 0.3, 0.3] }]] }, { prop: 'buyt2', to: [B + 4.05, 2.0, -9], size: 104, do: [['size', 'buyt2', 8.3, 900], ['sfx', 'honk'], ['emit', 'bubbles', [B + 4, 2.2, -8], { n: 16, area: [3, 0.3, 0.3] }]] }], doneText: '🚌🚌 Vừa đúng hai xe buýt nối đuôi!' } },
        { voice: 'daiduong', speaker: 'Cô Đại Dương', text: 'Đoán xem bạn khổng lồ ăn gì? Ăn tép biển bé xíu, họ hàng của con ruốc làm mắm. Bé xíu vậy mà mỗi ngày ăn tới vài tấn!',
          focus: { target: [B + 0.35, 1.02, -0.4], yaw: 0, pitch: 4, dist: 2.7, fov: 41, up: 0.05 },
          do: [['hide', 'buyt1'], ['hide', 'buyt2'], ['path', 'voi', [[B, -0.95, -9], V(6, -0.4, -10), V(11, -0.6, -13)], 7000, { pitch: 0 }], ['walk', 'daiduong', [B - 0.45, -0.1], [B + 0.3, 2], 2.4], ['walk', 'com', [B + 1.45, 0.0], [B + 0.7, 1.6], 1.8], ['walk', 'doozie', [B + 2.2, 0.3], [B + 1, 2], 1.8], ['show', 'tepb'], ['size', 'tepb', 1, 700, 0.1], ['bob', 'tepb', [0, 0.05, 0], 0.4], ['flap', 'tepb', 'y', 9, 0.25], ['delay', 1200, ['pose', 'daiduong', 'pointAt', [B + 0.4, 0.8], true]], ['delay', 2500, ['pose', 'com', 'gasp', [B + 0.7, 2]]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Dài bằng hai xe buýt mà ăn tép tí hon ư? Tép lọt hết qua kẽ răng mất! Tớ phải soi cái miệng ấy mới được!',
          do: [['hide', 'tepb'], ['path', 'voi', [V(11, -0.6, -13), V(14, -2, -18), V(20, -4, -26)], 9000, { pitch: 0 }], ['walk', 'vet', [B - 1.3, 0.5], [B - 1.1, 4], 2.4], ['walk', 'cunkl', [B - 2.1, 0.55], [B - 1.4, 4], 1.4], ['walk', 'daiduong', [B - 0.4, -0.15], [B - 0.9, 3], 1.2], ['walk', 'com', [B + 0.45, 0.35], [B - 0.4, 3], 1.4], ['delay', 1500, ['pose', 'vet', 'gasp', [B - 1.1, 4], true]], ['delay', 3300, ['pose', 'vet', 'inspectGlasses', [B - 0.8, 3]]]] },
      ] },
    { id: 's3', title: 'Cái rây và trái tim', zone: 'c', light: 'bien',
      camera: { target: [C + 0.25, 1.36, -0.6], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [C + 0.1, 0.98, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.35, z: 0.2, yaw: 15 }, doozie: { x: C - 3.1, z: 0.45, yaw: 20 }, cunkl: { x: C + 2.1, z: 0.5, yaw: -20 }, com: { x: C + 2.8, z: 0.3, yaw: -25 }, daiduong: { x: C + 4.35, z: 0.0, yaw: -28 } },
      setup: [...boi('nho', 1.6, 0.35), ['show', 'heo3'], ['path', 'heo3', [[C + 9, 3.3, -11], [C + 1, 3.9, -12], [C - 9, 3.2, -13], [C, 3.0, -17], [C + 10, 3.2, -14]], 36000, { loop: true }], ['emit', 'bubbles', [C - 2.6, 0.0, -2.6], { loop: true, rate: 2, area: [0.6, 0.1, 0.4] }], ['emit', 'motes', [C, 1.8, -1.2], { loop: true, rate: 6, area: [4, 1.4, 1.5] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ ơi, giúp tớ với! Cho tớ xem cái miệng khổng lồ, há ra càng rõ càng tốt. Quác quác, to lên nào!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.9, 2]], ['delay', 900, ['loa', 2400, [C - 1.7, 3]]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 2200, ['show', 'mieng']], ['delay', 2200, ['size', 'mieng', 1, 1500, 0.05]], ['delay', 3200, ['emit', 'bubbles', { at: 'be', d: [0, 0.5, 0.5] }, { n: 26, area: [1.4, 0.3, 0.2] }]], ['delay', 3900, ['turn', 'mieng/ham', [0, 0, -14], 900]], ['delay', 3700, ['pose', 'doozie', 'gasp', [C - 2.2, 2]]], ['delay', 3800, ['pose', 'com', 'gasp', [C + 2.0, 2]]], ['delay', 3900, ['pose', 'cunkl', 'gasp', [C + 1.6, 2]]]] },
        { voice: 'daiduong', speaker: 'Cô Đại Dương', text: 'Bạn ấy chẳng có chiếc răng nào! Há miệng thật to, ngậm một ngụm nước đầy tép, họng phồng căng lên. Bé giữ nút cho miệng ngậm đầy nhé!',
          focus: MIENG, do: [['show', 'mieng'], ['size', 'mieng', 1, 0], ['turn', 'mieng/ham', [0, 0, -10], 400], ['show', 'tepm'], ['size', 'tepm', 1, 600, 0.1]],
          interactive: { type: 'hold', label: '👇 Giữ để ngậm', hint: '🌊 Ngậm một ngụm đầy tép', window: [0.62, 0.92], ms: 3200, focus: MIENG, drive: [['turn', 'mieng/ham', [0, 0, -27], [0, 0, -10]], ['size', 'mieng/hong', [1.08, 2.2, 1.22], [1, 1, 1]], ['path', 'tepm', [[C + 2.25, 0.85, -1.75], [C + 1.6, 0.98, -1.75], [C + 0.95, 1.02, -1.78], [C + 0.38, 1.02, -1.84]], null, { face: false }], ['size', 'tepm', 0.72, 1]], early: '🙂 Chưa đầy đâu, giữ thêm chút nhé!', late: '😮 Đầy quá rồi, thả sớm hơn nhé!', doneText: '🌊 Ngậm lại! Nước và tép đầy một miệng!',
            onDone: [['delay', 250, ['put', 'tepm', [C + 0.32, 1.20, -1.90], [0, -12, 0], 700]], ['delay', 250, ['turn', 'mieng/ham', [0, 0, -9], 900]], ['delay', 1000, ['sfx', 'splash', 0.7]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Hàng đen này là tấm sừng, cứng dẻo như móng tay mình, mép tua như bàn chải. Bé vuốt cho lưỡi đẩy nước ra, xem tép có lọt không!',
          focus: MIENG, do: [['size', 'mieng', 1, 0], ['show', 'tepm'], ['size', 'tepm', 0.72, 0], ['put', 'tepm', [C + 0.32, 1.20, -1.90], [0, -12, 0], 0], ['turn', 'mieng/ham', [0, 0, -9], 0], ...phong(0)],
          interactive: { type: 'swipe', hint: '👅 Vuốt cho lưỡi đẩy nước ra', at: [C + 0.25, 1.25, -1.4], size: 200, need: 900, focus: MIENG, drive: [['size', 'mieng/hong', [1, 1, 1], [1.08, 2.2, 1.22]], ['move', 'mieng/luoi', [0, 0.014, 0], [0, 0, 0]]], during: [['emit', 'bubbles', [C + 0.2, 1.25, -1.1], { n: 5, area: [0.7, 0.08, 0.1] }]], duringMs: 420,
            steps: [{ at: 0.06, do: [['show', 'nuocphun'], ['size', 'nuocphun', 1, 350, 0.15], ['sfx', 'splash', 0.6]] }, { at: 0.5, hint: '💧 Nước ra, tép ở lại', do: [['sfx', 'splash', 0.6]] }, { at: 0.95, do: [['size', 'nuocphun', 0.05, 400], ['delay', 420, ['hide', 'nuocphun']]] }], doneText: '🦐 Nước chảy ra, tép ở lại hết!',
            onDone: [['delay', 300, ['turn', 'mieng/ham', [0, 0, -20], 700]], ['delay', 2200, ['hide', 'tepm']], ['delay', 1500, ['turn', 'mieng/ham', [0, 0, 0], 700]], ['delay', 2300, ['sfx', 'pop']]] } },
        { voice: 'daiduong', speaker: 'Cô Đại Dương', text: 'Giờ tới trái tim! To bằng chiếc xe đụng ở khu vui chơi, nặng bằng ba người lớn. Bé chạm xe đụng, rồi chạm trái tim để so nhé!',
          focus: TIM, do: [['hide', 'tepm'], ['hide', 'nuocphun'], ['size', 'mieng', 0.05, 600], ['delay', 620, ['hide', 'mieng']], ['walk', 'vet', [C - 3.6, 0.3], [C - 2.6, 3], 1.6], ['walk', 'doozie', [C - 4.3, 0.45], [C - 3.2, 3], 1.6], ['walk', 'cunkl', [C + 2.75, 0.5], [C + 2, 3], 1.4], ['walk', 'com', [C + 3.45, 0.3], [C + 2.6, 3], 1.4], ['delay', 700, ['show', 'tim']], ['delay', 700, ['size', 'tim', 1, 1200, 0.05]], ['delay', 1500, ['show', 'xedung']], ['delay', 1500, ['size', 'xedung', 1, 600, 0.1]], ['delay', 700, ['sfx', 'whoosh']], ...dap(2400), ...dap(4400), ...dap(6400)],
          interactive: { type: 'tap', seq: true, hint: '🚗 Chạm xe đụng, rồi chạm tim', focus: TIM, settleMs: 1700, targets: [
            { at: { at: 'xedung', d: [0, 0.45, 0] }, size: 96, do: [['sfx', 'honk'], ['put', 'xedung', [C + 1.27, 0.14, -1.72], [0, 170, 0], 700], ['delay', 700, ['emit', 'sparkle', { at: 'xedung', d: [0, 0.6, 0.4] }, { n: 10 }]]] },
            { at: { at: 'tim', d: [0, 0.75, 0.3] }, size: 104, do: [...dap(0), ['delay', 500, ['show', 'banguoi/n1']], ['delay', 500, ['size', 'banguoi/n1', 1, 300, 0.1]], ['delay', 500, ['sfx', 'pop']], ['delay', 900, ['show', 'banguoi/n2']], ['delay', 900, ['size', 'banguoi/n2', 1, 300, 0.1]], ['delay', 900, ['sfx', 'pop']], ['delay', 1300, ['show', 'banguoi/n3']], ['delay', 1300, ['size', 'banguoi/n3', 1, 300, 0.1]], ['delay', 1300, ['sfx', 'pop']]] }], doneText: '❤️ To bằng xe đụng, nặng bằng ba người lớn!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Thình thịch! Suỵt, nghe nhé! Bé kéo cho bạn cá voi nhỏ trên bảng lặn xuống sâu, xem tim đập nhanh lên hay chậm lại?',
          focus: SAU, do: [['show', 'tim'], ['size', 'tim', 1, 0], ['hide', 'mieng'], ['show', 'xedung'], ['put', 'xedung', [C + 1.27, 0.14, -1.72], [0, 170, 0], 0], ...['n1', 'n2', 'n3'].map((k) => ['hide', `banguoi/${k}`]), ['walk', 'cunkl', [C + 4.95, 0.55], [C + 4, 3], 2.4], ['walk', 'com', [C + 5.6, 0.3], [C + 4.4, 3], 2.4], ['walk', 'daiduong', [C + 6.2, -0.05], [C + 5, 3], 1.8], ...dap(600), ...dap(2600)],
          interactive: { type: 'slider', hint: '🤿 Kéo cho bạn ấy lặn sâu', from: '🌤️', to: '🌑', focus: SAU, drive: [['path', 'nho', [[C + 3.57, 2.22, -2.11], [C + 3.57, 1.7, -2.11], [C + 3.57, 1.15, -2.11], [C + 3.57, 0.62, -2.11]], null, { face: false }], ['tempo', '', 0.25, 1]], steps: [{ at: 0.06, hint: '💓 Hai giây một nhịp', do: dap(0) }, { at: 0.42, hint: '💗 Chậm lại rồi', do: dap(0, 0.8) }, { at: 0.86, hint: '🤫 Lâu thật lâu mới một nhịp', do: dap(300, 0.7) }], doneText: '🐢 Thình... khoảng mười giây mới một nhịp!', onDone: [...dap(1500, 0.7)] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Vậy là chẳng có đảo nào hết! Tớ thấy lưng cá voi xanh lúc bạn ấy ngoi lên thở. Đính chính, đính chính! Về sửa bản tin thôi!',
          do: [['tempo', 1, 0], ['walk', 'vet', [C - 2.5, 0.5], [C - 2.2, 4], 1.8], ['walk', 'doozie', [C - 3.3, 0.45], [C - 2.6, 4], 1.4], ['delay', 700, ['xu', 1200]], ['delay', 2300, ['loa', 2400, [C - 2.2, 4]]], ['delay', 2800, ['pose', 'doozie', 'clap', [C - 2.6, 3]]], ...dap(1000), ...dap(3000), ...dap(5000)] },
      ] },
    { id: 's4', title: 'Bản tin giữa đại dương', zone: 'a', light: 'golden',
      camera: { target: [A + 2.0, 1.22, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 2.3, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 3.45, z: 0.15, yaw: 10 }, doozie: { x: A + 2.45, z: 0.3, yaw: 12 }, cunkl: { x: A + 1.6, z: 0.4, yaw: 18 }, com: { x: A + 0.6, z: 0.1, yaw: 22 }, daiduong: { x: A + 2.0, z: -0.8, yaw: 5 } },
      setup: [['bob', 'dao', [0, 0.10, 0], 0.12]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Mới thấy có cái lưng mà tớ đã đoán ra cả hòn đảo. Bé lau giúp tớ dòng tin vội vàng này nha!',
          do: [['pose', 'vet', 'pointAt', [A + 4.2, 0.9], true], ['delay', 800, ['pose', 'doozie', 'cheer', [A + 2.7, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin đúng hiện lên rồi!', onDone: [['pose', 'vet', 'cheer', [A + 3.5, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Còn dòng tít nữa! Bé tìm chỗ chưa đúng, rồi đổi thành bạn khổng lồ tụi mình vừa gặp nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['walk', 'com', [A + 2.75, -0.35], [A + 3.0, 3], 2.2], ['walk', 'doozie', [A + 1.85, 0.2], [A + 2.4, 3], 1.4], ['walk', 'cunkl', [A - 0.5, 0.3], [A + 1, 3], 2.4], ['delay', 1600, ['pose', 'com', 'wave', [A + 3.0, 3], true]]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Vừa nhô lên thở', 'giữa biển là', 'hòn đảo mới'], wrongPart: 2, options: ['chiếc tàu ngầm', 'bạn cá voi xanh'], answer: 1, wrong: '🤔 Nhớ con mắt và chiếc đuôi nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'daiduong', speaker: 'Cô Đại Dương', text: 'Tàu ngắm cá voi phải giữ xa hơn một trăm mét, không chặn đường. Rác nhựa trôi dễ lọt vào bụng bạn ấy. Bé nhặt bỏ thùng giúp cô nhé!',
          focus: { target: [A + 0.35, 0.62, 0.0], yaw: 0, pitch: 9, dist: 3.1, fov: 41, up: 0.05 },
          do: [['walk', 'daiduong', [A + 0.25, -0.55], [A + 0.4, 3], 1.8], ['walk', 'com', [A + 2.35, 0.1], [A + 1, 3], 1.4], ['walk', 'cunkl', [A - 1.05, 0.15], [A, 3], 2.2], ['show', 'thung'], ['show', 'chai'], ['show', 'tui'], ['delay', 1500, ['pose', 'daiduong', 'pointAt', [A + 0.6, 1.2], true]]],
          interactive: { type: 'drag', hint: '♻️ Bỏ rác vào thùng', focus: { target: [A + 0.35, 0.62, 0.0], yaw: 0, pitch: 9, dist: 3.1, fov: 41, up: 0.05 }, items: [{ prop: 'chai', to: [A + 0.93, 0.30, 0.42], rot: [0, 0, 14], do: [['sfx', 'pop'], ['emit', 'sparkle', 'thung', { n: 6 }]] }, { prop: 'tui', to: [A + 1.0, 0.28, 0.42], do: [['sfx', 'pop'], ['emit', 'sparkle', 'thung', { n: 6 }]] }], doneText: '💙 Biển sạch thêm một chút rồi!', onDone: [['pose', 'cunkl', 'cheer', [A, 3]], ['pose', 'daiduong', 'clap', [A + 0.4, 3]]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Đố bé: lần sau đi chơi biển mà sợ khát, mình nên mang theo gì để biển bớt rác nhựa?',
          do: [['hide', 'chai'], ['hide', 'tui'], ['walk', 'cunkl', [A + 1.9, 0.5], [A + 1.9, 4], 2.0], ['walk', 'daiduong', [A + 1.2, -0.6], [A + 1.5, 3], 1.4], ['walk', 'doozie', [A + 0.3, 0.1], [A + 1.0, 3], 1.4], ['delay', 1500, ['pose', 'cunkl', 'wave', [A + 1.8, 4], true]]],
          interactive: { type: 'pick', hint: '🚰 Đi biển, mang nước thế nào?', options: ['Bình nước của riêng mình', 'Thật nhiều chai nhựa'], answer: 0, wrong: '🤔 Chai nhựa dùng xong thành rác, chọn lại nhé!', doneText: '🚰 Một chiếc bình, dùng được mãi!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.8, 4]], ['pose', 'daiduong', 'clap', [A + 1.5, 3]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Ngoài xa, bạn khổng lồ thở phù một cái như chào. Trả lời hai câu đố để nhận Thẻ Siêu Lạ số mười một nào!',
          do: [...tho(900), ['pose', 'com', 'cheer', [A + 2.4, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Cá voi xanh bắt mồi bằng gì?', options: ['Hàm răng sắc nhọn', 'Tấm sừng như cái rây', 'Chiếc vòi thật dài'], answer: 1, praise: 'Đúng rồi! Nước chảy ra, tép ở lại.', hint: 'Nhớ hàng tấm đen trong miệng nhé!' },
            { q: 'Khi lặn sâu, tim cá voi xanh đập thế nào?', options: ['Rất chậm', 'Nhanh như trống hội', 'Ngừng hẳn cả ngày'], answer: 0, praise: 'Chính xác! Lâu thật lâu mới một nhịp.', hint: 'Nhớ lúc bé kéo bạn ấy lặn xuống nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ số mười một về tay! Quác, có tin từ đồng cỏ: bạn nào đó có chiếc cổ một trăm đốt! Lên xe, mình tới đếm thử!',
          do: [['walk', 'vet', [A + 2.5, 0.6], [A + 2.5, 4], 2.0], ['walk', 'com', [A + 3.2, 0.1], [A + 2.6, 3], 1.4], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1.6, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]], ['delay', 2600, ['loa', 2600, [A + 2.5, 4]]], ['delay', 3300, ['pose', 'com', 'gasp', [A + 2.6, 3]]]] },
      ] },
  ],
};

// Lặn xuống: mặt biển (tấm nước, phao cờ, tàu xa, lưng cá voi của khu a) hạ dần theo máy quay khi đi từ boong tàu sang sàn ngắm, nên dưới nước không còn thấy mặt biển nằm ngang
if (typeof window !== 'undefined') {
  let off = 0; const wait = setInterval(() => {
    const app = globalThis.pc?.AppBase?.getApplication?.() ?? globalThis.pc?.getApplication?.(), w = app?.root.findByName('Water'), cam = app?.root.findByName('MainCamera'); if (!w || !cam) return; clearInterval(wait);
    const put = w.setPosition.bind(w); w.setPosition = (x, y, z) => put(x, y + off, z); const xa = app.root.find((e) => e.name.startsWith('Z_xa')), y0 = xa.map((e) => e.getLocalPosition().clone());
    app.on('update', () => { const k = Math.max(0, Math.min(1, (cam.getPosition().x + 8.0) / 4.6)), o = -80 * k * k * (3 - 2 * k); if (Math.abs(o - off) < 1e-4 && off !== 0 && k < 1) return; off = o; xa.forEach((e, i) => e.setLocalPosition(y0[i].x, y0[i].y + off, y0[i].z)); const d = app.root.findByName('Prop_dao')?.__wrap; if (d) d.setLocalPosition(0, off, 0); });
  }, 60);
}
