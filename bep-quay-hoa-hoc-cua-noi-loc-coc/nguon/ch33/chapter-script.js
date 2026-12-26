// Chương 33 · Hạt đậu hóa đậu phụ (đạm đậu nành nấu chín thì bung ra, gặp nước chua thì hết đẩy nhau, nắm tay thành lưới giữ nước). Nguồn: facts/ch33.md
// Ba khu trên một lối đi gạch: a xưởng đậu lúc mờ sương (x -12,5) · b chòi giữa ruộng đậu nành (x 0) · c khuôn ép đậu khổng lồ (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const ban = (x, y, z) => ({ at: 'ban', d: [x, y, z] }), thu = (x, y, z) => ({ at: 'banthu', d: [x, y, z] }), kh = (x, y, z) => ({ at: 'khuon', d: [x, y, z] });
const KINH = { target: [A - 3.35, 0.70, -0.6], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 }, COI = { target: [A + 3.72, 0.58, -0.75], yaw: 0, pitch: 16, dist: 3.0, fov: 41, up: 0.05 };
const BAT = { target: [B + 0.17, 0.71, -1.12], yaw: 0, pitch: 21, dist: 2.08, fov: 41 }, TO = { target: [C + 0.03, 1.02, -1.35], yaw: 0, pitch: 4, dist: 3.75, fov: 41 }, TOEP = { target: [C + 0.03, 0.86, -1.35], yaw: 0, pitch: 4, dist: 3.8, fov: 41 }, KHUON = { target: [A - 0.15, 0.74, -1.35], yaw: 0, pitch: 21, dist: 2.35, fov: 41 };
// ── mười hạt đạm: chỗ nghỉ là tấm lưới; TROI = lúc trôi lơ lửng xa nhau; EP = lúc bị ép (khớp với NET, OK trong src/props.py)
const DX = 0.5, DY = 0.33, NET = [[-1, 1], [0, 1], [1, 1], [-1.5, 0], [-0.5, 0], [0.5, 0], [1.5, 0], [-1, -1], [0, -1], [1, -1]].map(([x, y]) => [x * DX, y * DY]), O = [[-1, 0], [1, 0], [-0.5, 1], [0.5, -1], [0, 0], [0.5, 1], [-0.5, -1]].map(([x, y]) => [x * DX, y * DY]);
const G10 = NET.map((_, i) => i), G7 = O.map((_, i) => i), r3 = (v) => v.map((x) => Math.round(x * 1000) / 1000), J = [[0.02, 0], [0, 0.02], [-0.02, -0.01], [0, 0.02], [0.01, -0.02], [-0.01, 0.02], [0, -0.02], [-0.01, 0.01], [0.02, -0.01], [0.02, 0.01]], XOAY = [10, -12, 8, -9, 12, -8, 11, -10, 9, -12];
const TROI = NET.map(([x, y], i) => r3([x * 0.18 + J[i][0], y * 0.42 + J[i][1], 0])), OTROI = O.map(([x, y]) => r3([x * 0.18, y * 0.42, 0])), EP = NET.map(([, y]) => r3([0, -0.35 - y * 0.333, 0])), OEP = O.map(([, y]) => r3([0, -0.35 - y * 0.333, 0]));
const hat = (f) => G10.flatMap(f), TAY0 = 0.02;
const luc = {   // từng trạng thái của mô hình, lệnh nào cũng tới được từ bất cứ đâu
  troi: [...hat((i) => [['move', `dam/c${i}`, TROI[i], 0], ['move', `dam/t${i}`, TROI[i], 0], ['move', `dam/g${i}`, TROI[i], 0], ['turn', `dam/t${i}`, [0, 0, XOAY[i]], 0], ['turn', `dam/g${i}`, [0, 0, XOAY[i]], 0], ['size', `dam/g${i}`, 1, 0], ['size', `dam/t${i}`, TAY0, 0]]), ...G7.flatMap((k) => [['move', `dam/o${k}`, OTROI[k], 0], ['size', `dam/o${k}`, 0.68, 0]])],
  bung: hat((i) => [['size', `dam/t${i}`, 1, 0]]),
  luoi: [...hat((i) => [['size', `dam/g${i}`, 0, 0], ['move', `dam/c${i}`, [0, 0, 0], 0], ['move', `dam/t${i}`, [0, 0, 0], 0], ['turn', `dam/t${i}`, [0, 0, 0], 0]]), ...G7.flatMap((k) => [['move', `dam/o${k}`, [0, 0, 0], 0], ['size', `dam/o${k}`, 1, 0]])],
};
// hai cặp thử lại gần nhau rồi bị đẩy ra
const dun = (a, b, t) => { const p = [NET[a][0] + TROI[a][0], NET[a][1] + TROI[a][1]], q = [NET[b][0] + TROI[b][0], NET[b][1] + TROI[b][1]], d = Math.hypot(q[0] - p[0], q[1] - p[1]), u = [(q[0] - p[0]) / d, (q[1] - p[1]) / d], k = d / 2 - 0.226;
  return [[a, 1], [b, -1]].flatMap(([i, s]) => { const o = TROI[i], gan = r3([o[0] + u[0] * k * s, o[1] + u[1] * k * s, 0]); return ['c', 'g'].flatMap((n) => [['delay', t, ['move', `dam/${n}${i}`, gan, 800, o]], ['delay', t + 850, ['move', `dam/${n}${i}`, o, 260, gan]]]); }); };
const CAP = [[0, 3], [1, 4], [2, 5], [7, 8], [6, 9]], GIUA = CAP.map(([a, b]) => r3([(NET[a][0] + TROI[a][0] + NET[b][0] + TROI[b][0]) / 2, (NET[a][1] + TROI[a][1] + NET[b][1] + TROI[b][1]) / 2, 0]));
// rót: bình nghiêng bên trái bát, tia nước rơi giữa bát
const rot = (n, x) => [['put', `binh${n}`, thu(x - 0.245, 0.27, 0.06), [0, 0, -38], 380, 0.06], ['put', `tia${n}`, thu(x - 0.02, 0.335, 0.06), [0, 0, 0], 0]], cat = (n, x) => [['hide', `tia${n}`], ['put', `binh${n}`, thu(x, 0, -0.18), [0, 0, 0], 480, 0.05]];
const XB = [-0.45, 0.55], XJ = [-0.87, 0.10];
const muc = (x, node, t) => [['put', 'thia', thu(x, 0.13, 0.06), [0, 0, 0], 380, 0.12], ['delay', 450, ['show', `thia/${node}`]], ['delay', 500, ['put', 'thia', thu(x, 0.30, 0.10), [0, 0, 0], 500, 0]], ['delay', t, ['hide', `thia/${node}`]]];
const ep = (d, ms) => [['put', 'vaiphu', ban(0, 0.208 - d, 0), [0, 0, 0], ms, 0], ['put', 'nap', ban(0, 0.229 - d, 0), [0, 0, 0], ms, 0], ['put', 'da', ban(0, 0.280 - d, 0), [0, 0, 0], ms, 0]];
export const CHAPTER_SCRIPT = {
  n: 33, id: 'bephoahoc-ch33', v: 1, icon: '🫘', title: 'Hạt đậu hóa đậu phụ',
  lesson: 'Nấu chín rồi thêm nước chua, đạm đậu nành nắm tay thành lưới giữ nước. Ép bớt nước là ra đậu phụ. Nước đậu sống chưa uống được nhé!',
  cast: [['bahatmo', 'Bà Hạt Mơ', 1.13]],
  props: {
    coi: { zone: 'a', at: 'coi', scale: 1.12, off: ['dong'] }, xo: { zone: 'a', at: 'xo', scale: 1.05 },
    bat0: { zone: 'a', at: ban(0.42, 0, 0.10), scale: 1.15 }, chanh: { zone: 'a', at: ban(0.72, 0, 0.12), scale: 1.2 },
    khay: { zone: 'a', at: ban(0, 0, 0), hidden: true }, khuon: { zone: 'a', at: ban(0, 0.036, 0), hidden: true }, nap: { zone: 'a', at: ban(-0.61, 0, 0.04), hidden: true }, vaiphu: { zone: 'a', at: ban(-0.61, 0.052, 0.04), hidden: true }, da: { zone: 'a', at: ban(0.58, 0, 0.06), hidden: true },
    dauphu: { zone: 'a', at: ban(0.05, 0, 0.02), scale: 1.25, hidden: true }, banhmi: { zone: 'a', at: ban(0.62, 0, 0.10), scale: 1.9, rot: [0, -12, 0], hidden: true },
    bat1: { zone: 'b', at: thu(XB[0], 0, 0.06), scale: 1.2 }, bat2: { zone: 'b', at: thu(XB[1], 0, 0.06), scale: 1.2 },
    binh1: { zone: 'b', at: thu(XJ[0], 0, -0.18), scale: 1.1 }, binh2: { zone: 'b', at: thu(XJ[1], 0, -0.18), scale: 1.1 }, tia1: { zone: 'b', at: thu(XB[0], 0.32, 0.06), hidden: true }, tia2: { zone: 'b', at: thu(XB[1], 0.32, 0.06), hidden: true },
    thia: { zone: 'b', at: thu(0.02, 0.044, 0.20), rot: [0, 20, 0], scale: 0.95, off: ['cuc', 'nuoc'] },
    dam: { zone: 'c', at: 'khuon', hidden: true, off: [0, 1, 2, 3, 4].map((k) => `s${k}`) }, tamep: { zone: 'c', at: kh(0, 1.47, 0) }, suoi: { zone: 'c', at: 'mang', hidden: true }, xoto: { zone: 'c', at: 'xoto', scale: 1.05 },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['camTuCau', -16.12, 1.34, 7, 0.96], ['chauHoa', -8.77, 1.33, 38, 1.14], ['binhTuoi', -17.24, -1.37, 22, 1.09], ['tulip', -17.49, -2.72, 4, 1], ['huongDuong', -17.86, -0.37, 14, 1.08], ['chauHoa', -3, 1.2, 37, 1.05], ['tulip', 3.11, 1.29, -13, 0.96], ['camTuCau', -3.95, -0.4, -13, 1.16], ['tho', -5.21, -0.39, 35, 1.12], ['binhTuoi', 2.28, -1.11, 13, 0.95], ['tulip', 4.75, -0.58, 27, 0.98], ['camTuCau', 9.79, 1.2, 15, 0.97], ['chauHoa', 16.06, 1.25, 30, 1.15], ['huongDuong', 7.98, -0.55, 39, 1.01], ['tho', 17.4, -2.72, -11, 0.95], ['meo', 17.71, -1.35, -9, 1.17], ['chauHoa', 8.06, -2.76, 1, 0.95], ['binhTuoi', 16.99, -0.45, -37, 1.09]],
  butterflies: [['Vang', -17.2, 1.3, -1.2, 0.4, 0.8], ['Hong', -7.3, 1.25, -1.3, 0.4, 1.1], ['Hong', -5.6, 1.2, -1.3, 0.4, 0.7], ['Vang', 5.9, 1.2, -1.2, 0.4, 0.8], ['Vang', 8.5, 1.25, -1.3, 0.4, 0.9], ['Xanh', 16.7, 1.3, -1.5, 0.4, 0.9]],
  scenes: [
    { id: 's1', title: 'Tuyết trong bát nước đậu', zone: 'a', light: 'dawn',
      camera: { target: [A + 0.55, 1.08, -0.5], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [A + 0.5, 0.84, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { bahatmo: { x: A + 3.85, z: -1.62, yaw: 0 }, com: { x: A + 2.95, z: -0.35, yaw: 30 }, doozie: { x: A + 1.6, z: -0.1, yaw: 10 }, noi: { x: A + 0.6, z: -0.05, yaw: 0 }, cunbo: { x: A - 0.7, z: 0.1, yaw: 30 } },
      setup: [['size', 'bat0/oc', 0, 0], ['glow', 'bat0/sua', 0.3, 0], ['glow', 'xo/sua', 0.3, 0]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Trời còn mờ sương, cả làng còn ngủ, mà xưởng đậu của bà Hạt Mơ đã sáng đèn. Cả nhóm dậy thật sớm để sang phụ bà.',
          do: [['emit', 'steam', 'chao', { loop: true, rate: 4, area: [0.3, 0.02, 0.2] }], ['delay', 900, ['pose', 'bahatmo', 'wave', [A + 3.2, 3]]], ['delay', 1500, ['pose', 'com', 'wave', [A + 3.2, 3]]], ['delay', 2300, ['pose', 'noi', 'cheer', [A + 0.6, 3]]], ['delay', 2400, ['rattle', 900]]] },
        { voice: 'bahatmo', speaker: 'Bà Hạt Mơ', text: 'Đậu nành bà ngâm mềm rồi đây. Bé quay cối đá cùng bà nhé! Tay cầm cán thôi, đừng thò vào khe cối.', focus: COI,
          do: [['pose', 'bahatmo', 'pointAt', [A + 3.7, 0.2], true], ['walk', 'com', [A + 2.95, -0.55], [A + 3.7, 0.6], 1.2]],
          interactive: { type: 'spin', hint: '👆 Xoay tròn ngón tay để quay cối', at: { at: 'coi', d: [0, 0.68, 0] }, size: 190, turns: 3, focus: COI, drive: [['turn', 'coi/tren', [0, 1080, 0], [0, 0, 0]], ['move', 'xo/sua', [0, 0.115, 0], [0, 0, 0]]],
            steps: [{ at: 0.1, do: [['show', 'coi/dong'], ['size', 'coi/dong', 1, 350, [1, 0.05, 1]]] }], during: [['emit', 'drops', { at: 'xo', d: [0, 0.2, 0] }, { n: 2, area: [0.03, 0.01, 0.03] }]], duringMs: 300,
            onDone: [['move', 'xo/sua', [0, 0.115, 0], 0], ['delay', 900, ['size', 'coi/dong', [1, 0.03, 1], 300]], ['delay', 1250, ['hide', 'coi/dong']], ['pose', 'com', 'cheer', [A + 3.2, 3]]], doneText: '🥛 Nước đậu trắng ngà chảy đầy xô!' } },
        { voice: 'bahatmo', speaker: 'Bà Hạt Mơ', text: 'Nước vừa xay còn sống, chưa uống được đâu! Bà lọc bã rồi nấu chín kỹ trên bếp. Nóng lắm, các cháu đứng sau vạch vàng nhé.', focus: { target: [A + 1.3, 0.80, -1.0], yaw: 0, pitch: 8, dist: 3.7, fov: 41, up: 0.05 },
          do: [['walk', 'bahatmo', [A + 1.5, -1.82], [A + 1.0, 1.5], 2.6], ['walk', 'noi', [A + 0.62, -0.62], [A + 1.0, 1.2], 1.4], ['walk', 'doozie', [A + 2.05, -0.55], [A + 1.2, 1.0], 1.3], ['walk', 'com', [A + 2.78, -0.45], [A + 1.6, 1.0], 1.2], ['walk', 'cunbo', [A - 0.1, -0.35], [A + 1.0, 1.6], 1.4], ['delay', 2700, ['pose', 'bahatmo', 'pointAt', [A + 1.9, 0.2], true]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Bà múc cho tớ một bát nước đậu chín, ấm và thơm ghê! Vắt thêm tí chanh cho ngon nào... Ơ, sao trong bát nổi lợn cợn trắng thế này?', focus: { target: [A + 0.5, 0.64, -1.1], yaw: 0, pitch: 16, dist: 2.2, fov: 41, up: 0.1 },
          do: [['walk', 'noi', [A + 1.02, -0.85], [A + 0.6, 1.2], 1.8], ['walk', 'cunbo', [A - 1.35, -0.2], [A, 2], 2], ['walk', 'doozie', [A + 2.4, 0.3], [A + 1.2, 1.5], 1.4], ['delay', 1500, ['put', 'chanh', ban(0.42, 0.27, 0.10), [0, 0, 14], 600]], ['delay', 2300, ['turn', 'chanh', [0, 40, 0], 500]], ['delay', 2300, ['emit', 'drops', ban(0.42, 0.24, 0.10), { ms: 1500, rate: 14, area: [0.03, 0.01, 0.03] }]],
            ['delay', 3300, ['size', 'bat0/oc', 1, 2200, 0.02]], ['delay', 3300, ['size', 'bat0/sua', [0.78, 1, 0.78], 2200, 1]], ['delay', 4600, ['put', 'chanh', ban(0.72, 0, 0.12), [0, 0, 0], 600]], ['delay', 4700, ['pose', 'noi', 'gasp', [A + 0.6, 2.4], true]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tớ biết rồi! Trời mờ sương lạnh thế này nên tuyết rơi vào bát tớ đấy. Để tớ vẽ ngay lên Kính Mờ Bếp!', focus: KINH,
          do: [['walk', 'noi', [A - 2.55, -0.42], [A - 2.8, 3], 2.8], ['walk', 'doozie', [A - 1.72, -0.12], [A - 2.4, 2], 2.4], ['delay', 1600, ['pose', 'noi', 'pointAt', [A - 3.2, 0.9], true]], ['delay', 1700, ['kinh', 've']], ['walk', 'com', [A - 0.3, -0.45], [A - 1.4, 2], 2.2], ['walk', 'cunbo', [A - 0.95, 0.2], [A - 1.4, 3], 1.4]] },
        { voice: 'com', speaker: 'Cốm', text: 'Tuyết rơi vào bát ấm thì phải tan mất chứ nhỉ? Mình thử cho công bằng đi! Ra chòi giữa ruộng đậu của bà nhé, trời sáng rồi!', focus: { target: [A - 1.0, 0.76, -0.5], yaw: 0, pitch: 6, dist: 3.6, fov: 41, up: 0.02 },
          do: [['walk', 'com', [A - 0.55, 0.0], [A - 0.6, 3], 1.4], ['delay', 1000, ['pose', 'com', 'pointAt', [A + 0.3, 1.6], true]], ['walk', 'noi', [A - 1.4, -0.3], [A - 1.1, 3], 1.7], ['delay', 1800, ['pose', 'noi', 'cheer', [A - 1.1, 3]]], ['walk', 'cunbo', [A + 0.2, 0.1], [A + 0.1, 3], 1.5], ['walk', 'doozie', [A - 2.12, 0.0], [A - 1.8, 3], 1.2], ['delay', 2000, ['rattle', 800]]] },
      ] },
    { id: 's2', title: 'Hai bát thử giữa ruộng đậu', zone: 'b', light: 'day',
      camera: { target: [B + 0.1, 1.08, -0.6], yaw: 0, pitch: 7, dist: 6.0, fov: 41 }, close: { target: [B + 0.1, 0.86, -0.5], yaw: 0, pitch: 7, dist: 4.3, fov: 41 },
      startActors: { bahatmo: { x: B + 0.12, z: -1.88, yaw: 0 }, com: { x: B - 1.72, z: 0.1, yaw: 30 }, noi: { x: B + 1.32, z: -0.3, yaw: -30 }, doozie: { x: B + 2.2, z: 0.02, yaw: -35 }, cunbo: { x: B - 2.6, z: 0.15, yaw: 40 } },
      setup: [['size', 'bat1/oc', 0, 0], ['size', 'bat2/oc', 0, 0], ['glow', 'bat1/sua', 0.3, 0], ['glow', 'bat2/sua', 0.3, 0]],
      beats: [
        { voice: 'bahatmo', speaker: 'Bà Hạt Mơ', text: 'Đây là ruộng đậu nành. Lá xanh là đậu non, cây ngả vàng thì gặt lấy hạt. Hạt bé tí mà giấu nhiều chất đạm lắm!',
          do: [['emit', 'steam', 'bat1', { ms: 3000, rate: 3, area: [0.08, 0.02, 0.05] }], ['emit', 'steam', 'bat2', { ms: 3000, rate: 3, area: [0.08, 0.02, 0.05] }], ['delay', 600, ['pose', 'bahatmo', 'wave', [B + 0.1, 3], true]], ['delay', 2800, ['pose', 'bahatmo', 'pointAt', [B + 1.6, 0.4], true]], ['delay', 900, ['pose', 'com', 'wave', [B - 0.4, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Hai bát nước đậu đã nấu chín, nóng như nhau, đầy như nhau. Mình chỉ đổi thứ rót vào thôi. Bé chạm bình xanh để bà rót nước ấm nhé!',
          do: [['walk', 'com', [B - 1.27, -1.32], [B - 0.4, 0.6], 2.2], ['delay', 1200, ['pose', 'com', 'pointAt', [B - 0.2, 0.5], true]], ['pose', 'bahatmo', 'clap', [B, 3]]],
          interactive: { type: 'tap', hint: '👆 Chạm bình xanh để bà rót', focus: BAT, settleMs: 3300, targets: [{ at: { at: 'binh1', d: [0, 0.1, 0] }, size: 96, do: [['pose', 'bahatmo', 'reachTouch', [B - 0.3, 0.2]], ...rot(1, XB[0]), ['delay', 420, ['show', 'tia1']], ['delay', 420, ['size', 'tia1', 1, 220, [1, 0.05, 1]]], ['delay', 600, ['emit', 'drops', { at: 'bat1', d: [0, 0.12, 0] }, { ms: 1300, rate: 10, area: [0.03, 0.01, 0.03] }]], ['delay', 2000, ['hide', 'tia1']], ['delay', 2050, ['put', 'binh1', thu(XJ[0], 0, -0.18), [0, 0, 0], 480, 0.05]]] }],
            onDone: [...cat(1, XJ[0])], doneText: '🥛 Vẫn trắng đục như cũ!' } },
        { voice: 'bahatmo', speaker: 'Bà Hạt Mơ', text: 'Bình vàng là nước chua, để dành từ mẻ đậu trước rồi ủ cho chua. Phải rót từ từ! Bé giữ nút, tới vạch xanh thì buông tay nhé.',
          do: [...cat(1, XJ[0]), ['pose', 'bahatmo', 'pointAt', [B + 0.5, 0.4], true]],
          interactive: { type: 'hold', hint: '👇 Giữ, tới vạch xanh thì buông', label: '👇 Rót', window: [0.55, 0.82], ms: 4200, focus: BAT, drive: [['size', 'bat2/oc', 0.7, 0], ['size', 'bat2/sua', [0.86, 1, 0.86], [1, 1, 1]]],
            steps: [{ at: 0.02, do: [...rot(2, XB[1]), ['delay', 420, ['show', 'tia2']], ['delay', 420, ['size', 'tia2', 1, 220, [1, 0.05, 1]]], ['pose', 'bahatmo', 'reachTouch', [B + 0.3, 0.2]]] }], during: [['emit', 'drops', { at: 'bat2', d: [0, 0.12, 0] }, { n: 2, area: [0.03, 0.01, 0.03] }]], duringMs: 340,
            early: '🙂 Còn ít quá, óc đậu non mất. Giữ thêm chút nhé!', late: '😮 Nhiều quá thì đậu cứng. Bà đổi bát khác, thử lại nhé!', earlyDo: cat(2, XJ[1]), lateDo: cat(2, XJ[1]),
            onDone: [...cat(2, XJ[1]), ['size', 'bat2/oc', 1, 1600], ['size', 'bat2/sua', [0.74, 1, 0.74], 1600], ['delay', 700, ['emit', 'sparkle', 'bat2', { n: 10 }]], ['pose', 'bahatmo', 'clap', [B, 3]], ['delay', 500, ['pose', 'com', 'gasp', [B - 0.3, 1.2]]]], doneText: '☁️ Mảng trắng mềm tụ lại rồi!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Nhìn kìa! Bát xanh vẫn lỏng và trắng đục. Bát cam có óc đậu trắng mềm, nước quanh nó vàng trong. Bé chạm từng bát để múc thử nhé!',
          do: [...cat(2, XJ[1]), ['size', 'bat2/oc', 1, 0], ['size', 'bat2/sua', [0.74, 1, 0.74], 0], ['walk', 'doozie', [B + 1.62, -1.36], [B + 0.9, 1.0], 2.0], ['delay', 1200, ['pose', 'doozie', 'pointAt', [B + 0.8, 0.8], true]]],
          interactive: { type: 'tap', seq: true, hint: '🥄 Chạm bát xanh, rồi bát cam', focus: BAT, settleMs: 2300, targets: [
            { at: 'bat1', size: 110, do: [...muc(XB[0], 'nuoc', 1900), ['delay', 1050, ['turn', 'thia', [-24, 0, 0], 500]], ['delay', 1200, ['emit', 'pour', thu(XB[0], 0.27, 0.16), { ms: 700, rate: 26, area: [0.02, 0.01, 0.01] }]]] },
            { at: 'bat2', size: 110, do: [['hide', 'thia/nuoc'], ...muc(XB[1], 'cuc', 2900), ['delay', 1100, ['turn', 'thia', [-14, 0, 0], 300]], ['delay', 1500, ['turn', 'thia', [10, 0, 0], 300]], ['delay', 1900, ['turn', 'thia', [0, 0, 0], 300]], ['delay', 1300, ['emit', 'sparkle', thu(XB[1], 0.36, 0.1), { n: 8 }]]] }],
            onDone: [['hide', 'thia/cuc'], ['hide', 'thia/nuoc'], ['put', 'thia', thu(0.02, 0.044, 0.20), [0, 20, 0], 600, 0.08]], doneText: '🥄 Bát xanh chảy tuột, bát cam múc được cả mảng!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Trời nắng ấm mà bát cam vẫn có tuyết sao? Lạ thật... hắt... hắt-xì-cốc! May tớ kịp che khăn, quay ra ruộng, chỉ có sương rụng lộp bộp!', focus: { target: [B - 2.55, 0.80, -0.7], yaw: 0, pitch: 7, dist: 3.3, fov: 41, up: 0.07 },
          do: [['walk', 'noi', [B - 2.32, 0.15], [B - 2.2, 3], 3.4], ['walk', 'cunbo', [B - 3.12, 0.0], [B - 2.5, 2.5], 1.7], ['walk', 'com', [B - 1.6, 0.1], [B - 2.1, 2.2], 1.8], ['delay', 1800, ['pose', 'noi', 'gasp', [B - 2.1, 3], true]], ['delay', 3300, ['sneeze', [B - 3.4, -0.9]]], ['delay', 4300, ['emit', 'drops', [B - 3.0, 1.05, -0.35], { ms: 1300, rate: 46, area: [0.9, 0.12, 0.5] }]], ['delay', 4500, ['pose', 'cunbo', 'gasp', [B - 2.6, 2.5]]], ['delay', 5700, ['face', 'noi', [B - 2.1, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Cún Bơ ướt nhẹp rồi kìa! Mà này, hai bát chỉ khác nhau nước chua, đâu phải tại tuyết. Nồi ơi, phóng to lên cho tụi mình xem nhé!', focus: { target: [B - 2.42, 0.80, -0.4], yaw: 0, pitch: 6, dist: 3.0, fov: 41, up: 0.07 },
          do: [['walk', 'com', [B - 1.62, 0.16], [B - 1.7, 3], 1.2], ['delay', 700, ['pose', 'com', 'wave', [B - 1.6, 3], true]], ['delay', 2600, ['pose', 'noi', 'cheer', [B - 1.8, 3]]], ['delay', 2700, ['rattle', 900]], ['pose', 'cunbo', 'cheer', [B - 2.6, 3]]] },
      ] },
    { id: 's3', title: 'Những cuộn len biết nắm tay', zone: 'c', light: 'day',
      camera: { target: [C, 1.16, -0.7], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [C, 0.98, -0.7], yaw: 0, pitch: 6, dist: 4.8, fov: 41 },
      startActors: { noi: { x: C - 1.5, z: 0.25, yaw: 0 }, com: { x: C - 2.25, z: -0.2, yaw: 40 }, doozie: { x: C - 2.98, z: 0.1, yaw: 40 }, cunbo: { x: C + 2.95, z: 0.2, yaw: -40 }, bahatmo: { x: C + 1.88, z: -0.28, yaw: -25 } },
      setup: [...luc.troi, ...G10.map((i) => ['glow', `dam/c${i}`, 0.2, 0])],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tớ phóng to nước đậu từ lúc còn sống, để xem bên trong có gì nhé! Lốc cốc, lốc cốc, to lên nào!',
          do: [['pose', 'noi', 'cheer', [C - 1.4, 3], true], ['rattle', 1100], ['delay', 1100, ['lid', 1, 350]], ['delay', 1200, ['emit', 'steam', 'noi/top', { ms: 2600, rate: 26 }]], ['delay', 1500, ['emit', 'steam', kh(0, 0.6, 0.3), { ms: 1500, rate: 28, area: [0.9, 0.3, 0.2] }]],
            ['size', 'dam', 0.05, 0], ['hide', 'dam'], ['delay', 1900, ['show', 'dam']], ['delay', 1950, ['size', 'dam', 1, 1100, 0.05]], ['delay', 3300, ['fx', kh(0, 0.9, 0.5)]], ['delay', 3400, ['pose', 'com', 'gasp', [C - 1.2, 1]]], ['delay', 3400, ['pose', 'bahatmo', 'gasp', [C + 1.4, 1]]], ['delay', 4200, ['lid', 0, 500]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Mấy cuộn len tí hon này là hạt đạm đậu nành. Bạn nào cũng mặc áo gai giống nhau, nên hễ lại gần là đẩy nhau ra.', focus: TO,
          do: [['walk', 'noi', [C - 2.95, 0.42], [C - 1.6, 2], 2.2], ['walk', 'doozie', [C - 2.95, -0.35], [C - 1.6, 1.4], 1.4], ['walk', 'com', [C - 1.86, -0.28], [C - 1.0, 1.2], 1], ['delay', 600, ['pose', 'com', 'pointAt', [C - 1.1, 0.8], true]], ...dun(0, 3, 2600), ...dun(9, 6, 2600), ...dun(0, 3, 4400), ...dun(9, 6, 4400)] },
        { voice: 'bahatmo', speaker: 'Bà Hạt Mơ', text: 'Khi nấu chín, hơi nóng làm cuộn len bung ra, thò tay ra ngoài. Bé vuốt qua lại để thổi hơi nóng vào khuôn nhé!',
          do: [['pose', 'bahatmo', 'pointAt', [C + 1.4, 0.8], true]],
          interactive: { type: 'swipe', hint: '♨️ Vuốt qua lại để thổi hơi nóng', at: kh(0, 0.7, 0.2), size: 250, need: 1300, focus: TO, drive: G10.map((i) => ['size', `dam/t${i}`, 1, TAY0]), during: [['emit', 'steam', kh(0, 0.05, 0.42), { n: 7, area: [1.0, 0.02, 0.03] }]], duringMs: 260,
            onDone: [...luc.bung, ['pose', 'com', 'cheer', [C - 1.2, 2]], ['emit', 'sparkle', kh(0, 0.7, 0.4), { n: 14, area: [0.9, 0.5, 0.05] }]], doneText: '🖐️ Tay thò ra rồi, mà áo gai vẫn còn!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Còn áo gai nên các bạn vẫn đẩy nhau. Năm giọt nước chua tới giúp đây! Bé chạm từng giọt để cởi áo gai cho các bạn nhé!',
          do: [['walk', 'com', [C - 2.95, 0.05], [C - 1.8, 2], 1.4], ['walk', 'doozie', [C - 1.86, -0.28], [C - 1.0, 1.2], 1.3], ['delay', 900, ['pose', 'doozie', 'pointAt', [C - 1.1, 0.8], true]], ...CAP.flatMap((_, k) => [['move', `dam/s${k}`, GIUA[k], 0], ['size', `dam/s${k}`, 0.05, 0], ['show', `dam/s${k}`], ['delay', 500 + k * 160, ['size', `dam/s${k}`, 1, 420, 0.05]], ['delay', 500 + k * 160, ['move', `dam/s${k}`, GIUA[k], 700, [GIUA[k][0], GIUA[k][1] + 0.7, 0.3]]]])],
          interactive: { type: 'tap', hint: '🍋 Chạm từng giọt nước chua', focus: TO, settleMs: 900,
            targets: CAP.map((c, k) => ({ at: `dam/s${k}`, size: 74, do: [['move', `dam/s${k}`, [GIUA[k][0], GIUA[k][1], -0.04], 260, GIUA[k]], ['delay', 240, ['size', `dam/s${k}`, 0, 300]], ['delay', 300, ['emit', 'sparkle', `dam/s${k}`, { n: 7, area: [0.15, 0.15, 0.02] }]], ...c.map((i) => ['delay', 280, ['size', `dam/g${i}`, 0, 520]])] })),
            onDone: [...CAP.map((_, k) => ['hide', `dam/s${k}`]), ...hat((i) => [['size', `dam/g${i}`, 0, 0], ['move', `dam/c${i}`, [0, 0, 0], 1300, TROI[i]], ['move', `dam/t${i}`, [0, 0, 0], 1300, TROI[i]], ['turn', `dam/t${i}`, [0, 0, 0], 1000, [0, 0, XOAY[i]]]]), ...G7.flatMap((k) => [['move', `dam/o${k}`, [0, 0, 0], 1300, OTROI[k]], ['delay', 900, ['size', `dam/o${k}`, 1, 700, 0.68]]]), ['delay', 1350, ['fx', kh(0, 0.8, 0.5)]], ['delay', 1350, ['emit', 'hearts', kh(0, 0.9, 0.4), { n: 8, area: [0.7, 0.3, 0.05] }]], ['delay', 1300, ['pose', 'com', 'clap', [C - 1.6, 2]]]], doneText: '🤝 Hết gai rồi, các bạn nắm tay nhau!' } },
        { voice: 'bahatmo', speaker: 'Bà Hạt Mơ', text: 'Các bạn nắm tay thành tấm lưới, ôm nước ở trong. Bé kéo cho tảng đá ép xuống, nước chảy bớt ra thì lưới khít lại, đậu chắc hơn.',
          do: [...luc.bung, ['pose', 'bahatmo', 'pointAt', [C + 1.4, 0.8], true]],
          interactive: { type: 'slider', hint: '🪨 Kéo cho tảng đá ép xuống', from: '☁️', to: '🧱', focus: TOEP,
            drive: [['move', 'tamep/tam', [0, -0.70, 0], [0, 0, 0]], ...hat((i) => [['move', `dam/c${i}`, EP[i], [0, 0, 0]], ['move', `dam/t${i}`, EP[i], [0, 0, 0]], ['size', `dam/t${i}`, [1, 0.667, 1], [1, 1, 1]]]), ...G7.flatMap((k) => [['move', `dam/o${k}`, OEP[k], [0, 0, 0]], ['size', `dam/o${k}`, 0.62, 1]]), ['move', 'xoto/nuoc', [0, 0.10, 0], [0, 0, 0]]],
            steps: [{ at: 0.08, do: [['show', 'suoi'], ['size', 'suoi', 1, 350, [1, 0.05, 1]], ['emit', 'drops', 'xoto', { ms: 2600, rate: 10, area: [0.06, 0.02, 0.05] }]] }],
            onDone: [['delay', 1500, ['size', 'suoi', [1, 0.03, 1], 400]], ['delay', 1950, ['hide', 'suoi']], ['pose', 'doozie', 'cheer', [C - 1.4, 2]], ['emit', 'sparkle', kh(0, 0.5, 0.4), { n: 14, area: [0.9, 0.3, 0.05] }]], doneText: '🧱 Nước chảy bớt, lưới khít lại rồi!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'À, ra chẳng có hạt tuyết nào! Đạm đậu nấu chín, gặp nước chua thì nắm tay nhau thành óc đậu trắng. Tớ đoán chưa trúng, về sửa hình thôi!', focus: { target: [C - 0.4, 0.98, -0.8], yaw: 0, pitch: 6, dist: 4.4, fov: 41, up: 0.05 },
          do: [['walk', 'noi', [C - 1.45, 0.30], [C - 1.3, 3], 2.0], ['delay', 1100, ['pose', 'noi', 'cheer', [C - 1.0, 3], true]], ['delay', 1200, ['rattle', 1000]], ['pose', 'com', 'clap', [C - 2.4, 3]], ['pose', 'doozie', 'cheer', [C - 1.8, 3]], ['pose', 'bahatmo', 'clap', [C + 1.6, 3]]] },
      ] },
    { id: 's4', title: 'Ép khuôn đậu đầu tiên', zone: 'a', light: 'morning',
      camera: { target: [A - 0.9, 1.04, -0.5], yaw: 0, pitch: 6, dist: 5.8, fov: 41 }, close: { target: [A - 0.3, 0.84, -0.5], yaw: 0, pitch: 6, dist: 4.2, fov: 41 },
      startActors: { noi: { x: A - 2.55, z: -0.42, yaw: -10 }, doozie: { x: A - 4.15, z: -0.15, yaw: 30 }, com: { x: A - 1.42, z: -0.92, yaw: 25 }, cunbo: { x: A - 0.35, z: 0.15, yaw: 10 }, bahatmo: { x: A - 0.74, z: -2.1, yaw: 10 } },
      setup: [['hide', 'bat0'], ['hide', 'chanh'], ['show', 'khay'], ['show', 'khuon'], ['show', 'nap'], ['show', 'vaiphu'], ['show', 'da'], ['put', 'xo', [A + 1.78, 0.015, -0.52], [0, 0, 0], 0], ['move', 'xo/sua', [0, 0.115, 0], 0], ['glow', 'xo/sua', 0.3, 0]],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ về sửa hình đám mây tuyết đây! Bé lau lớp hơi nước giúp tớ nhé!', focus: KINH,
          do: [['pose', 'noi', 'pointAt', [A - 3.2, 0.9], true], ['face', 'doozie', [A - 3.3, 1.5]]], interactive: { type: 'erase', doneText: '🫘 Kính sáng rồi, hình đúng hiện ra!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Rõ rồi nhé: nấu chín cho đạm bung ra, thêm nước chua cho hết đẩy nhau. Đạm nắm tay thành lưới, giữ nước ở bên trong.', focus: { ...KINH, dist: 2.75 },
          do: [['kinh', 'ro'], ['pose', 'doozie', 'pointAt', [A - 3.4, 1.0], true], ['pose', 'noi', 'clap', [A - 2.8, 3]]] },
        { voice: 'bahatmo', speaker: 'Bà Hạt Mơ', text: 'Óc đậu bà vớt vào khuôn, nguội bớt rồi đây. Bé kéo vải phủ lên, đậy nắp gỗ, rồi đặt hòn đá để ép giúp bà nhé!',
          do: [['kinh', 'ro'], ['pose', 'bahatmo', 'pointAt', [A + 0.2, 0.2], true], ['walk', 'noi', [A + 1.12, -0.55], [A + 0.6, 1.2], 2.8], ['walk', 'doozie', [A - 2.35, 0.1], [A - 1.2, 1.6], 1.8]],
          interactive: { type: 'drag', seq: true, hint: '👆 Kéo vải, rồi nắp gỗ, rồi hòn đá', focus: KHUON, settleMs: 500,
            items: [{ prop: 'vaiphu', to: ban(0, 0.208, 0), rot: [0, 0, 0], size: 96, goalSize: 96 }, { prop: 'nap', to: ban(0, 0.229, 0), rot: [0, 0, 0], size: 96, goalSize: 96 }, { prop: 'da', to: ban(0, 0.280, 0), rot: [0, 0, 0], size: 96, goalSize: 96, grab: [0, 0.07, 0] }],
            onDone: [...ep(0.046, 1700), ['size', 'khuon/oc', [1, 0.69, 1], 1700], ['move', 'khay/nuoc', [0, 0.024, 0], 1800, [0, 0.012, 0]], ['emit', 'drops', ban(0, 0.07, 0.19), { ms: 1900, rate: 26, area: [0.22, 0.03, 0.01] }], ['delay', 1700, ['emit', 'sparkle', 'khuon', { n: 12, area: [0.25, 0.1, 0.1] }]], ['pose', 'bahatmo', 'clap', [A, 3]]], doneText: '💧 Nước chảy ra khay, đậu chắc dần!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Còn xô nước đậu mới xay bằng cối đá thì sao nhỉ? Thơm mùi đậu lắm, nhưng vẫn còn sống. Mình làm gì nào?', focus: { target: [A - 0.35, 0.76, -0.7], yaw: 0, pitch: 7, dist: 3.1, fov: 41, up: 0.03 },
          do: [...ep(0.046, 0), ['size', 'khuon/oc', [1, 0.69, 1], 0], ['move', 'khay/nuoc', [0, 0.024, 0], 0], ['walk', 'cunbo', [A - 0.15, 0.1], [A, 3], 1.4], ['delay', 800, ['pose', 'cunbo', 'pointAt', [A + 0.8, 1.0], true]]],
          interactive: { type: 'pick', hint: '🥛 Nước đậu còn sống thì...', options: ['Uống luôn một bát', 'Nhờ người lớn nấu chín'], answer: 1, wrong: '🤔 Nước đậu sống dễ làm mình đau bụng. Chọn lại nhé!', doneText: '♨️ Nấu chín kỹ rồi mới uống!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Mở khuôn ra, đậu phụ trắng tinh, mềm rung rinh! Bạn nào dị ứng đậu nành thì ăn món khác nhé. Trả lời hai câu hỏi để nhận Thẻ Bí Kíp nào!', focus: { target: [A - 0.15, 0.86, -0.8], yaw: 0, pitch: 8, dist: 3.5, fov: 41, up: 0 },
          do: [...['khay', 'khuon', 'nap', 'vaiphu', 'da'].map((p) => ['hide', p]), ['show', 'dauphu'], ['emit', 'sparkle', 'dauphu', { n: 12 }], ['walk', 'cunbo', [A - 0.75, 0.12], [A - 0.4, 3], 1.4], ['pose', 'com', 'cheer', [A - 0.6, 3]], ['pose', 'noi', 'cheer', [A + 0.8, 3]], ['pose', 'bahatmo', 'wave', [A - 0.1, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Vì sao nước đậu chín gặp nước chua thì đông lại?', options: ['Vì có tuyết rơi vào', 'Vì bị bỏ vào tủ lạnh', 'Vì hạt đạm nắm tay nhau'], answer: 2, praise: '🎉 Đúng rồi! Hết áo gai là nắm tay thành lưới!', hint: 'Nhớ những cuộn len cởi áo gai trong khuôn khổng lồ nhé!' },
            { q: 'Muốn đậu phụ chắc hơn thì làm gì?', options: ['Ép cho nước chảy bớt ra', 'Thổi thật mạnh', 'Phơi ngoài nắng'], answer: 0, praise: '🎉 Giỏi lắm! Bớt nước thì lưới khít lại!', hint: 'Nhớ tảng đá và xô nước vàng trong nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Hạt đậu bé xíu mà ra cả khuôn đậu phụ! Ơ, lát bánh mì ai bỏ quên trên bàn mà mọc râu xanh thế kia? Hẹn bé chương sau!', focus: { target: [A + 0.38, 0.70, -1.0], yaw: 0, pitch: 12, dist: 2.7, fov: 41, up: 0.06 },
          do: [['show', 'dauphu'], ['show', 'banhmi'], ['walk', 'cunbo', [A - 0.05, -0.62], [A + 0.2, 3], 1.2], ['walk', 'noi', [A + 1.2, -0.72], [A + 0.9, 3], 1.4], ['delay', 1800, ['pose', 'noi', 'gasp', [A + 0.8, 2.4], true]], ['delay', 2000, ['rattle', 900]], ['delay', 1500, ['pose', 'bahatmo', 'wave', [A, 3]]], ['delay', 3300, ['pose', 'com', 'gasp', [A - 0.3, 2]]], ['delay', 2600, ['emit', 'confetti', [A + 0.1, 1.9, -0.2], { n: 26, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
