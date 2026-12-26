// Chương 11 · Hành tây gây khóc nhè (hành vỡ ra thì các chất mới gặp nhau, sinh khí cay; nước mắt chảy ra để rửa). Nguồn: facts/ch11.md
// Ba khu trên một lối đá: a chợ hành thím Sáu (x -12,5) · b ruộng hành ven biển (x 0) · c vườn hoa hành, tòa nhà củ hành và con mắt to (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const ban = (x, y, z) => ({ at: 'ban', d: [x, y, z] }), thu = (x, y, z) => ({ at: 'banthu', d: [x, y, z] });
const at = (ms, ...c) => c.map((q) => ['delay', ms, q]);
const KINH = { target: [A + 2.5, 0.68, -0.6], yaw: 0, pitch: 5, dist: 3.0, fov: 40, up: 0.05 };
const THOT = { target: [A - 0.55, 0.78, -1.3], yaw: 0, pitch: 14, dist: 1.85, fov: 40 };
const BAN2 = { target: [B - 1.75, 0.76, -1.05], yaw: 0, pitch: 13, dist: 2.3, fov: 40 };
const PHONG = { target: [C - 0.55, 1.12, -1.2], yaw: 0, pitch: 5, dist: 2.45, fov: 41 };
const CA = { target: [C + 0.5, 1.0, -1.2], yaw: 0, pitch: 5, dist: 4.05, fov: 41 };
// nhát cắt của người lớn: củ nguyên đổi thành củ đã bổ, đám khí tím bay lên
const cat = (cu, bo, dao, may, t) => [...at(t, ['hide', cu], ['show', bo], ['show', dao], ['emit', 'sparkle', { at: bo, d: [0, 0.15, 0.1] }, { n: 6 }]), ...at(t + 500, ['show', may]),
  ...['m1', 'm2', 'm3'].flatMap((m, i) => at(t + 500 + i * 160, ['size', `${may}/${m}`, 1, 700, 0.1], ['move', `${may}/${m}`, [[-0.12, 0.16, 0], [0.14, 0.24, 0], [0.0, 0.36, 0]][i], 1500, [0, 0, 0]]))];
const khoc = (x, y, z, ms = 2600) => ['emit', 'drops', [x, y, z], { ms, rate: 7, area: [0.12, 0.02, 0.02] }];
// cảnh 3: cửa bật mở, các bạn bước ra (dời tính từ chỗ đứng trong phòng)
const DEO = [['hide', 'maya'], ['put', 'kinhboi', [A - 0.55, 0.93, -1.74], [0, 0, 0], 0], ['put', 'quata', ban(0.62, 0, 0), [0, -58, 0], 0]];   // cảnh 4: thím đã đeo kính, quạt đã đúng chỗ
const RA = 0.27, mo = (k) => ['turn', `tohanh/cua${k}`, [0, k > 2 ? 97 : -97, 0], 600, [0, 0, 0]];
const MANH = [['hide', 'tohanh/hat'], ['show', 'tohanh/manh1'], ['show', 'tohanh/manh2'], ['move', 'tohanh/manh1', [0.14, 0, RA], 0], ['move', 'tohanh/manh2', [0.135, 0, RA], 0]];
const rung = (t) => [0, 1, 2, 3, 4].flatMap((i) => at(t + i * 170, ['turn', 'tohanh/manh1', [0, 0, i % 2 ? 9 : -9], 150], ['turn', 'tohanh/manh2', [0, 0, i % 2 ? -9 : 9], 150])).concat(at(t + 900, ['turn', 'tohanh/manh1', [0, 0, 0], 150], ['turn', 'tohanh/manh2', [0, 0, 0], 150]));
const cua12 = [['turn', 'tohanh/cua1', [0, -97, 0], 0], ['turn', 'tohanh/cua2', [0, -97, 0], 0], ['move', 'tohanh/tho1', [0.17, 0, RA], 0], ['move', 'tohanh/keo1', [0.17, 0, RA], 0], ['move', 'tohanh/keo2', [0.17, 0, RA], 0], ...MANH];
const M0 = [0, 0, 0], M1 = [-0.02, 0.3, 0.02], M2 = [1.78, 0.2, 0.22];   // đường bay của mây: miệng ống thổi → trên ban công → trước con mắt
export const CHAPTER_SCRIPT = {
  n: 11, id: 'bephoahoc-ch11', v: 1, icon: '🧅', title: 'Hành tây gây khóc nhè',
  lesson: 'Hành vỡ ra thì các chất mới gặp nhau, sinh khí cay. Nước mắt chảy ra để rửa mắt. Cầm hành xong nhớ rửa tay, đừng dụi mắt nhé!',
  cast: [['sauhanh', 'Thím Sáu Hành', 1.14]],
  props: {
    hanhkho: { zone: 'a', at: ban(0, 0.024, 0.1), rot: [0, 20, 0], scale: 1.4 },
    cata: { zone: 'a', model: 'hanhcat', at: ban(0, 0.024, 0.1), scale: 1.1, hidden: true }, daoa: { zone: 'a', model: 'dao', at: ban(0.02, 0.024, -0.12), rot: [0, 12, 0], scale: 1.3, hidden: true },
    maya: { zone: 'a', model: 'maynho', at: ban(0, 0.3, 0.05), hidden: true },
    chum1: { zone: 'a', model: 'chum', at: [A - 1.95, 2.07, -0.56] }, chum2: { zone: 'a', model: 'chum', at: [A - 0.2, 2.07, -0.56], scale: 0.9 }, chum3: { zone: 'a', model: 'chum', at: [A + 0.55, 2.07, -0.56] },
    banhcun: { zone: 'a', at: [A - 1.95, 0.02, 0.18], hidden: true }, tosup: { zone: 'a', at: ban(0, 0.024, 0.1), scale: 1.05, hidden: true },
    kinhboi: { zone: 'a', at: ban(-0.5, 0.09, 0.2), rot: [-30, 14, 0], hidden: true }, quata: { zone: 'a', model: 'quat', at: ban(-0.86, 0, -0.1), rot: [0, 25, 0], scale: 1.1, hidden: true },
    cu1: { zone: 'b', model: 'hanhcu', at: thu(-0.15, 0, 0.14), rot: [0, 10, 0], scale: 1.25 }, cu2: { zone: 'b', model: 'hanhcu', at: thu(0.17, 0, 0.14), rot: [0, -40, 0], scale: 1.25 },
    catb: { zone: 'b', model: 'hanhcat', at: thu(0.63, 0.024, 0.06), scale: 1.12, hidden: true }, daob: { zone: 'b', model: 'dao', at: thu(0.62, 0.024, -0.13), rot: [0, 12, 0], scale: 1.3, hidden: true },
    mayb: { zone: 'b', model: 'maynho', at: thu(0.63, 0.3, 0.05), hidden: true }, quatb: { zone: 'b', model: 'quat', at: thu(0.2, 0, 0.02), rot: [0, 58, 0], scale: 1.3, hidden: true },
    tohanh: { zone: 'c', at: 'mohanh', hidden: true, off: ['manh1', 'manh2'] }, conmat: { zone: 'c', at: 'momat', rot: [0, -12, 0], hidden: true, off: ['le1', 'le2'] },
    mayto: { zone: 'c', at: [C - 0.14, 1.08, -1.0], hidden: true },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['duongXi', -16.07, 1.38, -14, 1.05], ['chauHoa', -9.38, 1.31, 11, 0.93], ['duongXi', -2.89, 1.35, 32, 1.12], ['chauHoa', 3.25, 1.33, -11, 1.09], ['duongXi', 8.85, 1.37, 1, 1.16], ['chauHoa', 16.03, 1.41, -1, 0.95], ['haiAu', 9.79, -0.73, -33, 0.98], ['haiAu', 9.06, -2.06, -25, 1]],
  butterflies: [['Vang', -15.6, 1.1, -0.1, 0.55, 0.8], ['Hong', -8.2, 1.1, -0.4, 0.55, 0.7], ['Hong', 3.2, 1.05, -0.5, 0.55, 0.9], ['Vang', 1.61, 0.99, -0.12, 0.55, 0.8], ['Vang', 9.2, 1.06, -0.41, 0.55, 0.8], ['Xanh', 16.3, 1.15, -0.4, 0.55, 0.8]],
  scenes: [
    { id: 's1', title: 'Củ hành làm ai cũng khóc', zone: 'a', light: 'morning', glassYaw: -6,
      camera: { target: [A + 0.1, 1.1, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { sauhanh: { x: A - 0.55, z: -1.98, yaw: 0 }, com: { x: A - 1.75, z: -0.55, yaw: 35 }, doozie: { x: A + 0.8, z: -0.5, yaw: -30 }, noi: { x: A + 1.55, z: -0.1, yaw: -10 }, cunbo: { x: A - 2.5, z: 0.12, yaw: 40 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Chợ hành ven biển họp từ sáng sớm. Thím Sáu Hành sắp nấu nồi súp hành tây đãi cả chợ, và bốn bạn nhỏ tới phụ một tay.',
          do: [['pose', 'sauhanh', 'wave', [A - 0.5, 3]], ['delay', 600, ['emit', 'steam', [A - 1.62, 1.2, -2.55], { ms: 6000, rate: 6 }]], ['delay', 1400, ['pose', 'com', 'wave', [A - 1.2, 3]]], ['delay', 2200, ['pose', 'noi', 'cheer', [A + 1.4, 3]]], ['delay', 2300, ['rattle', 900]]] },
        { voice: 'sauhanh', speaker: 'Thím Sáu Hành', text: 'Dao bén thì để người lớn cầm nghe con. Bé giúp thím bóc lớp vỏ khô bên ngoài, vuốt nhẹ là vỏ rơi ra liền!',
          do: [['pose', 'sauhanh', 'pointAt', [A - 0.4, 0.5], true]],
          interactive: { type: 'swipe', hint: '👆 Vuốt qua lại để bóc vỏ khô', at: ban(0, 0.17, 0.1), size: 200, need: 1500, helpMs: 3000, focus: THOT,
            drive: [['turn', 'hanhkho/cu', [0, 200, 0], [0, 0, 0]]], during: [['turn', 'hanhkho', [0, 28, 0], 140, [0, 12, 0]]], duringMs: 320,
            steps: [[0.2, 1, [0.2, -0.004, 0.02], [0, 0, -84]], [0.42, 2, [-0.2, -0.004, 0.0], [0, 0, 84]], [0.65, 4, [0.13, -0.004, 0.10], [40, 0, -70]], [0.88, 3, [-0.13, -0.004, 0.10], [40, 0, 70]]].map(([k, n, d, r]) => ({ at: k, do: [['move', `hanhkho/vo${n}`, d, 520, [0, 0, 0]], ['turn', `hanhkho/vo${n}`, r, 520, [0, 0, 0]], ['emit', 'leaves', ban(0, 0.2, 0.15), { n: 3 }]] })),
            onDone: [['emit', 'sparkle', ban(0, 0.2, 0.15), { n: 12 }], ['pose', 'sauhanh', 'clap', [A - 0.5, 3]]], doneText: '🧅 Vỏ khô ra hết, củ hành trắng bóc!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ơ, thím mới bổ có một củ mà mắt tớ cay xè! Tớ đang vui lắm mà, sao nước mắt cứ chảy hoài vậy nhỉ?',
          focus: { target: [A + 0.1, 0.84, -0.9], yaw: 0, pitch: 8, dist: 3.0, fov: 40 },
          do: [['pose', 'sauhanh', 'bendPull', [A - 0.5, 0]], ...cat('hanhkho', 'cata', 'daoa', 'maya', 700), ['delay', 1500, ['pose', 'sauhanh', 'gasp', [A - 0.5, 3]]], ['delay', 1300, ['pose', 'doozie', 'gasp', [A + 0.5, 3], true]], ['delay', 1500, khoc(A + 0.78, 0.72, -0.24, 5200)], ['delay', 1900, khoc(A - 0.5, 0.95, -1.72, 4200)]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Hắt-xì-cốc! Tớ đã quay đi, che khăn đàng hoàng, mà hơi vẫn mạnh ghê. Mấy chùm hành đung đưa như chuông gió kìa!',
          do: [['sneeze', [A + 3.2, 0.9]], ...[1, 2, 3].flatMap((k) => [[17, 420], [-14, 480], [10, 480], [-7, 480], [4, 460], [0, 420]].map(([g, ms], i, l) => ['delay', 1000 + (3 - k) * 160 + l.slice(0, i).reduce((s, q) => s + q[1], 0), ['turn', `chum${k}`, [0, 0, -g], ms, [0, 0, i ? -l[i - 1][0] : 0]]])), ['delay', 1200, ['pose', 'com', 'gasp', [A - 1.2, 3]]], ['delay', 1400, ['pose', 'sauhanh', 'clap', [A - 0.5, 3]]], ['delay', 2400, ['pose', 'noi', 'pointAt', [A + 1.0, 1.2], true]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tớ hiểu rồi! Củ hành nhớ ruộng nên buồn, nó khóc rồi lây nước mắt cho mọi người. Tớ vẽ ngay lên Kính Mờ Bếp đây!',
          focus: KINH, do: [['walk', 'noi', [A + 1.68, -0.25], [A + 2.0, 3], 1.6], ['face', 'doozie', [A + 1.8, 1.6]], ['delay', 1200, ['pose', 'noi', 'pointAt', [A + 2.4, 0.8], true]], ['delay', 1500, ['kinh', 've']], ['face', 'com', [A, 2]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Hay mình thử xem sao? Một củ để nguyên, một củ cắt ra, coi củ nào làm cay mắt. Cún Bơ ngồi xa nha, chó không ăn hành được đâu!',
          do: [['walk', 'com', [A - 1.3, 0.2], [A - 1.2, 3], 1.5], ['delay', 700, ['pose', 'com', 'pointAt', [A - 1.6, 2.4], true]], ['walk', 'noi', [A + 1.25, 0.2], [A + 0.9, 3], 1.5], ['show', 'banhcun'], ['delay', 1600, ['pose', 'cunbo', 'cheer', [A - 2.2, 3]]], ['delay', 2400, ['pose', 'noi', 'cheer', [A + 0.9, 3]]], ['delay', 2500, ['rattle', 800]]] },
      ] },
    { id: 's2', title: 'Hai củ hành, một nhát cắt', zone: 'b', light: 'day',
      camera: { target: [B - 0.5, 1.12, -0.6], yaw: 0, pitch: 7, dist: 6.2, fov: 41 }, close: { target: [B - 1.2, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { sauhanh: { x: B + 0.12, z: -1.78, yaw: -40 }, com: { x: B - 2.95, z: -0.4, yaw: 35 }, noi: { x: B + 0.95, z: -0.2, yaw: -25 }, doozie: { x: B - 3.62, z: -0.25, yaw: 35 }, cunbo: { x: B - 4.2, z: 0.35, yaw: 40 } },
      beats: [
        { voice: 'sauhanh', speaker: 'Thím Sáu Hành', text: 'Đây là ruộng hành tím, họ hàng nhỏ xíu của hành tây. Nhổ lên phơi cho khô lá, cột thành chùm rồi treo lên để dành.',
          do: [['walk', 'sauhanh', [B - 1.5, -1.78], [B - 0.8, 3], 1.7, 'wave'], ['delay', 3200, ['pose', 'sauhanh', 'pointAt', [B - 0.2, 0.8], true]], ['delay', 900, ['pose', 'doozie', 'wave', [B - 3.0, 3]]], ['delay', 1600, ['pose', 'com', 'cheer', [B - 2.4, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Mình thử cho công bằng nhé! Hai củ hành tây to bằng nhau, đều bóc vỏ rồi. Bé đặt mỗi củ lên một cái thớt giúp mình!',
          do: [['face', 'sauhanh', [B - 1.4, 3]], ['walk', 'com', [B - 2.92, -0.7], [B - 2.5, 1], 1.7], ['delay', 700, ['pose', 'com', 'pointAt', [B - 2.4, 0.6], true]]],
          interactive: { type: 'drag', hint: '👆 Kéo mỗi củ lên một cái thớt', focus: BAN2, settleMs: 900,
            items: [{ prop: 'cu1', to: thu(-0.65, 0.024, 0.07), rot: [0, 10, 0], size: 86, goalSize: 90, grab: [0, 0.1, 0] }, { prop: 'cu2', to: thu(0.63, 0.024, 0.07), rot: [0, -40, 0], size: 86, goalSize: 90, grab: [0, 0.1, 0] }],
            onDone: [['emit', 'sparkle', thu(-0.65, 0.2, 0.1), { n: 8 }], ['emit', 'sparkle', thu(0.63, 0.2, 0.1), { n: 8 }], ['pose', 'sauhanh', 'clap', [B - 1.4, 3]]], doneText: '🧅 Hai củ giống nhau, sẵn sàng!' } },
        { voice: 'sauhanh', speaker: 'Thím Sáu Hành', text: 'Củ trên thớt xanh để nguyên. Củ trên thớt cam, thím dùng dao sắc cắt chậm rãi. Bé chạm từng củ, cho Nồi tới thử coi mắt có cay không!',
          do: [['put', 'cu1', thu(-0.65, 0.024, 0.07), [0, 10, 0], 0], ['put', 'cu2', thu(0.63, 0.024, 0.07), [0, -40, 0], 0], ['walk', 'sauhanh', [B - 1.02, -1.78], [B - 0.95, 0.5], 1.4, 'bendPull'], ...cat('cu2', 'catb', 'daob', 'mayb', 1700), ['delay', 2700, ['walk', 'sauhanh', [B - 1.52, -1.78], [B - 1.5, 3], 1.6]]],
          interactive: { type: 'tap', seq: true, hint: '👆 Chạm củ nguyên, rồi chạm củ cắt', settleMs: 3000, focus: { target: [B - 1.65, 0.74, -1.0], yaw: 0, pitch: 11, dist: 2.75, fov: 41 },
            targets: [
              { at: thu(-0.65, 0.14, 0.07), size: 120, do: [['walk', 'noi', [B - 2.25, -0.2], [B - 2.2, 3], 2.8, 'cheer'], ['delay', 1900, ['emit', 'sparkle', thu(-0.65, 0.2, 0.12), { n: 10 }]], ['delay', 2100, ['rattle', 600]]] },
              { at: thu(0.63, 0.16, 0.07), size: 130, do: [['walk', 'noi', [B - 0.5, -0.2], [B - 0.6, 3], 2.6, 'gasp'], ['delay', 1900, khoc(B - 0.5, 0.52, 0.14, 4200)], ['delay', 1900, ['rattle', 1200]]] },
            ], onDone: [['pose', 'com', 'gasp', [B - 2.2, 1.6]]], doneText: '😭 Củ nguyên thì yên, củ cắt làm cay mắt!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Ui da, cay xè! Củ nguyên thì hiền khô, củ cắt ra mới chọc mắt tớ. Hình như có cái gì đang bay lên thì phải?',
          focus: { target: [B - 0.75, 0.74, -0.8], yaw: 0, pitch: 7, dist: 2.9, fov: 40 },
          do: [['walk', 'com', [B - 3.68, -0.75], [B - 3, 2], 1.8], ['delay', 500, ['walk', 'doozie', [B - 2.92, -0.62], [B - 2.4, 1.6], 1.5]], ['walk', 'noi', [B + 0.0, -0.35], [B - 0.1, 3], 2], ['delay', 600, ['pose', 'noi', 'gasp', [B - 0.1, 3], true]], ['delay', 700, khoc(B, 0.52, 0.0, 3400)], ['delay', 2800, ['pose', 'noi', 'pointAt', [B - 0.4, 1.2], true]], ...['m1', 'm2', 'm3'].flatMap((m, i) => [['size', `mayb/${m}`, 1.25, 1200, 1]]), ['walk', 'sauhanh', [B - 1.52, -1.78], [B - 1.4, 3], 1.6, 'gasp']] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Nếu nó bay thì phải sợ gió chứ! Bé xoay cho quạt quay, thổi nó từ chỗ tụi mình bay ra ruộng, nhớ đừng thổi vào ai nhé!',
          do: [['show', 'quatb'], ['walk', 'doozie', [B - 2.92, -0.62], [B - 2.4, 1.6], 2], ['walk', 'noi', [B - 2.2, -0.12], [B - 2.0, 3], 2.6], ['delay', 700, ['pose', 'doozie', 'pointAt', [B - 2.3, 1.2], true]], ['walk', 'sauhanh', [B - 1.8, -1.78], [B - 1.7, 3], 1.6]],
          interactive: { type: 'spin', hint: '👆 Xoay ngón tay cho quạt quay', at: thu(0.2, 0.27, 0.02), size: 180, turns: 4, helpMs: 3200, focus: { target: [B - 1.35, 0.86, -1.05], yaw: 0, pitch: 11, dist: 2.6, fov: 41 },
            drive: [['turn', 'quatb/canh', [0, 0, -2880], [0, 0, 0]], ['turn', 'quatb/tay', [0, 0, -1440], [0, 0, 0]], ['move', 'mayb/m1', [1.9, 0.35, -0.5], [-0.12, 0.16, 0]], ['move', 'mayb/m2', [2.3, 0.6, -0.7], [0.14, 0.24, 0]], ['move', 'mayb/m3', [2.0, 0.85, -0.6], [0, 0.36, 0]], ...['m1', 'm2', 'm3'].map((m) => ['size', `mayb/${m}`, 0.35, 1.25])],
            onDone: [['hide', 'mayb'], ['spin', 'quatb/canh', 'z', -700, 5000], ['pose', 'noi', 'cheer', [B - 2.4, 3]], ['pose', 'com', 'clap', [B - 2, 3]], ['pose', 'sauhanh', 'cheer', [B - 1.6, 3]]], doneText: '🌬️ Bay ra ruộng rồi, mắt thấy đỡ cay hơn!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Gió thổi bay được thì đúng là một thứ khí rồi! Nhưng khí ấy từ đâu ra? Muốn biết thì phải nhìn tận bên trong củ hành thôi!',
          do: [['walk', 'noi', [B - 0.95, 0.12], [B - 0.9, 3], 2.4], ['delay', 900, ['pose', 'noi', 'cheer', [B - 0.9, 3], true]], ['delay', 1500, ['rattle', 1200]], ['walk', 'doozie', [B - 2.35, -0.05], [B - 2.0, 3], 1.8, 'clap']] },
      ] },
    { id: 's3', title: 'Tòa nhà củ hành', zone: 'c', light: 'day',
      camera: { target: [C + 0.25, 1.2, -0.7], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [C + 0.3, 1.0, -0.6], yaw: 0, pitch: 6, dist: 4.8, fov: 41 },
      startActors: { noi: { x: C + 0.95, z: 0.1, yaw: 0 }, com: { x: C - 2.08, z: -0.3, yaw: 35 }, doozie: { x: C - 2.85, z: 0.1, yaw: 35 }, cunbo: { x: C - 3.5, z: 0.42, yaw: 40 }, sauhanh: { x: C + 3.05, z: -0.75, yaw: -25 } },
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Chỗ này để tớ lo! Hơi nước của tớ phóng to được mọi thứ mà. Lốc cốc, lốc cốc, to lên nào!',
          do: [['pose', 'noi', 'cheer', [C + 0.9, 3], true], ['rattle', 1100], ['delay', 1100, ['lid', 1, 350]], ['delay', 1200, ['emit', 'steam', 'noi/top', { ms: 2600, rate: 26 }]],
            ['delay', 1500, ['emit', 'steam', { at: 'mohanh', d: [0, 0.5, 0.3] }, { ms: 1600, rate: 26, area: [0.6, 0.2, 0.2] }]], ['delay', 1500, ['emit', 'steam', { at: 'momat', d: [0, 0.6, 0.3] }, { ms: 1500, rate: 18, area: [0.3, 0.2, 0.2] }]],
            ['size', 'tohanh', 0.05, 0], ['size', 'conmat', 0.05, 0], ['delay', 1900, ['show', 'tohanh']], ['delay', 1950, ['size', 'tohanh', 1, 1200, 0.05]], ['delay', 2300, ['show', 'conmat']], ['delay', 2350, ['size', 'conmat', 1, 1000, 0.05]],
            ['delay', 3500, ['fx', { at: 'mohanh', d: [0, 1.5, 0.5] }]], ['delay', 3400, ['pose', 'com', 'gasp', [C - 1.4, 2]]], ['delay', 3500, ['pose', 'doozie', 'gasp', [C - 2.2, 2]]], ['delay', 3600, ['pose', 'sauhanh', 'clap', [C + 2.4, 2]]], ['delay', 4200, ['lid', 0, 500]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Oa, củ hành to như tòa nhà nhiều lớp! Bên trong có vô số ngăn tí xíu, mỗi ngăn cất một thứ. Cửa đóng kín nên chưa hề có khí cay.',
          focus: { target: [C + 0.2, 1.06, -1.2], yaw: 0, pitch: 5, dist: 4.3, fov: 41 }, do: [['walk', 'noi', [C + 3.85, 0.05], [C + 2.8, 2], 2.4], ['delay', 700, ['pose', 'com', 'pointAt', [C - 1.4, 0.8], true]], ['delay', 900, ['glow', 'tohanh/cua1', 0.5, 300]], ['delay', 1500, ['glow', 'tohanh/cua1', 0, 300]], ['delay', 1500, ['glow', 'tohanh/cua2', 0.5, 300]], ['delay', 2100, ['glow', 'tohanh/cua2', 0, 300]], ['delay', 2100, ['glow', 'tohanh/cua3', 0.5, 300]], ['delay', 2700, ['glow', 'tohanh/cua3', 0, 300]]] },
        { voice: 'sauhanh', speaker: 'Thím Sáu Hành', text: 'Nhát cắt làm vách ngăn vỡ ra, y như cửa bật mở. Bé mở cửa vàng, rồi cửa xanh, coi hai bên gặp nhau thì sao nghen!',
          do: [['pose', 'sauhanh', 'pointAt', [C + 2.2, 0.6], true], ['pose', 'com', 'inspectGlasses', [C - 1.4, 1.6]]],
          interactive: { type: 'tap', seq: true, hint: '👆 Chạm cửa vàng, rồi chạm cửa xanh', settleMs: 4200, focus: PHONG,
            targets: [
              { at: { at: 'mohanh', d: [-0.6, 0.92, 0.35] }, size: 116, do: [mo(1), ['delay', 450, ['move', 'tohanh/hat', [0, 0, RA], 500, [0, 0, 0]]]] },
              { at: { at: 'mohanh', d: [0, 0.92, 0.35] }, size: 116, do: [mo(2), ...['tho1', 'keo1', 'keo2'].map((q) => ['delay', 450, ['move', `tohanh/${q}`, [0.17, 0, RA], 500, [0, 0, 0]]]), ['delay', 950, ['move', 'tohanh/hat', [0.47, 0, RA], 700, [0, 0, RA]]],
                ...[1700, 2050, 2400].flatMap((t) => [...at(t, ['turn', 'tohanh/keo1', [0, 0, 20], 150, [0, 0, 0]], ['turn', 'tohanh/keo2', [0, 0, -20], 150, [0, 0, 0]]), ...at(t + 170, ['turn', 'tohanh/keo1', [0, 0, 0], 150, [0, 0, 20]], ['turn', 'tohanh/keo2', [0, 0, 0], 150, [0, 0, -20]])]),
                ...at(2600, ...MANH, ['emit', 'star', { at: 'mohanh', d: [-0.08, 0.85, 0.6] }, { n: 8 }]), ...rung(2700)] },
            ], onDone: [...cua12], doneText: '✂️ Hạt vàng bị cắt thành mảnh rung rinh!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Mới có mảnh rung rinh thì vẫn chưa cay đâu. Còn thiếu bạn thợ tím nữa! Bé giữ nút cho bạn ấy thổi, tới vạch xanh thì thả ra nhé!',
          do: [...cua12, mo(3), ['delay', 450, ['move', 'tohanh/tho2', [0.02, 0, RA], 500, [0, 0, 0]]], ...rung(300), ['delay', 1200, ['move', 'tohanh/manh1', [0.4, 0, 0.44], 450, [0.14, 0, RA]]], ['delay', 1200, ['move', 'tohanh/manh2', [0.4, 0, 0.44], 450, [0.135, 0, RA]]], ['delay', 1660, ['move', 'tohanh/manh1', [0.60, 0, 0.42], 400, [0.4, 0, 0.44]]], ['delay', 1660, ['move', 'tohanh/manh2', [0.545, 0, 0.42], 400, [0.4, 0, 0.44]]], ['pose', 'doozie', 'pointAt', [C - 2.2, 1.4], true]],
          interactive: { type: 'hold', label: '💨 Thổi', hint: '👇 Giữ rồi thả ở vạch xanh', window: [0.58, 0.86], ms: 3200, focus: PHONG,
            drive: [['size', 'mayto/may', 1.3, 0.04], ['move', 'mayto/may', [-0.03, 0.4, 0.02], M0], ['size', 'tohanh/manh1', 0.3, 1], ['size', 'tohanh/manh2', 0.3, 1]], steps: [{ at: 0.01, do: [['show', 'mayto']] }], during: [['turn', 'tohanh/tho2', [0, 0, 5], 120, [0, 0, -3]], ['emit', 'bubbles', { at: 'mohanh', d: [0.4, 0.86, 0.56] }, { n: 2 }]], duringMs: 260,
            early: '🙂 Mây còn bé xíu, giữ lâu thêm chút nhé!', late: '😮 To quá rồi, thổi lại nhẹ hơn nhé!',
            onDone: [['show', 'mayto'], ['size', 'mayto/may', 1, 300], ['move', 'mayto/may', M1, 300], ['hide', 'tohanh/manh1'], ['hide', 'tohanh/manh2'], ['turn', 'tohanh/tho2', [0, 0, 0], 200], ['fx', { at: 'mayto', d: [0, 0.3, 0.1] }], ['pose', 'com', 'gasp', [C - 1.4, 2]]], doneText: '☁️ Thành khí cay rồi, bay ra ngoài kìa!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Khí cay nhẹ hều, bay theo không khí ra ngoài. Bé kéo cho đám mây tới gần con mắt, xem mắt làm gì để tự cứu mình nào!',
          do: [['show', 'mayto'], ['size', 'mayto/may', 1, 0], ['move', 'mayto/may', M1, 0], ['hide', 'tohanh/manh1'], ['hide', 'tohanh/manh2'], ['turn', 'tohanh/cua3', [0, 97, 0], 0], ['move', 'tohanh/tho2', [0.02, 0, RA], 0], ['pose', 'com', 'pointAt', [C - 1.4, 1.2], true]],
          interactive: { type: 'slider', hint: '👆 Kéo mây tới con mắt', from: '🧅', to: '👁️', focus: CA, drive: [['move', 'mayto/may', M2, M1], ['turn', 'conmat/mitren', [16, 0, 0], [0, 0, 0]]],
            steps: [{ at: 0.6, do: [[22, 0], [-22, 160], [18, 320], [-16, 480], [10, 640], [0, 800]].map(([g, t], i, l) => ['delay', t, ['turn', 'conmat/chuong', [0, 0, g], 150, [0, 0, i ? l[i - 1][0] : 0]]]).concat([['emit', 'notes', { at: 'momat', d: [0.14, 1.5, 0.1] }, { n: 5 }]]), hint: '🔔 Reng reng! Mắt báo động rồi!' }],
            onDone: [['move', 'mayto/may', M2, 0], ['turn', 'conmat/mitren', [30, 0, 0], 300, [16, 0, 0]], ...[1, 2].flatMap((k) => at(200 + k * 250, ['show', `conmat/le${k}`], ['size', `conmat/le${k}`, 1.25, 420, 0.1], ['delay', 500, ['move', `conmat/le${k}`, [0, -0.34, 0.03], 1300, [0, 0, 0]]])), ['delay', 900, ['emit', 'drops', { at: 'momat', d: [0, 0.8, 0.42] }, { ms: 2600, rate: 14, area: [0.22, 0.04, 0.04] }]],
              ['delay', 900, ['move', 'mayto/may', [1.9, -0.32, 0.26], 1700, M2]], ['delay', 900, ['size', 'mayto/may', 0.12, 1700, 1]], ['delay', 2650, ['hide', 'mayto']], ['delay', 2400, ['turn', 'conmat/mitren', [-6, 0, 0], 500, [30, 0, 0]]], ['delay', 2700, ['emit', 'sparkle', { at: 'momat', d: [0, 0.95, 0.45] }, { n: 14 }]], ['delay', 2700, ['pose', 'com', 'cheer', [C - 1.5, 3]]], ['delay', 2700, ['pose', 'sauhanh', 'clap', [C + 2.6, 3]]]], doneText: '💧 Mắt gọi nước mắt ra, rửa trôi khí cay!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'À, hành có buồn đâu! Vỡ ra thì các chất mới gặp nhau, thành khí cay để củ hành tự vệ. Tớ đoán chưa trúng rồi, về sửa hình thôi!',
          do: [['hide', 'mayto'], ['turn', 'conmat/mitren', [-6, 0, 0], 0], ['show', 'conmat/le1'], ['show', 'conmat/le2'], ['move', 'conmat/le1', [0, -0.34, 0.03], 0], ['move', 'conmat/le2', [0, -0.34, 0.03], 0], ['walk', 'com', [C - 2.05, -0.1], [C - 1.4, 3], 2], ['walk', 'noi', [C + 0.95, 0.15], [C + 0.9, 3], 2.6], ['delay', 1500, ['pose', 'noi', 'cheer', [C + 0.9, 3], true]], ['delay', 800, ['rattle', 1000]], ['pose', 'doozie', 'cheer', [C - 2.2, 3]], ['delay', 1200, ['pose', 'sauhanh', 'clap', [C + 2.4, 3]]], ['pose', 'cunbo', 'cheer', [C - 3, 3]]] },
      ] },
    { id: 's4', title: 'Nồi súp không nước mắt', zone: 'a', light: 'golden', glassYaw: -6,
      camera: { target: [A + 0.4, 1.06, -0.5], yaw: 0, pitch: 6, dist: 5.9, fov: 41 }, close: { target: [A + 0.3, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { sauhanh: { x: A + 0.85, z: -1.98, yaw: -40 }, com: { x: A - 1.7, z: -0.5, yaw: 30 }, doozie: { x: A + 3.4, z: -0.2, yaw: -30 }, noi: { x: A + 1.68, z: -0.25, yaw: 10 }, cunbo: { x: A - 2.4, z: 0.25, yaw: 35 } },
      setup: [['hide', 'hanhkho'], ['show', 'cata'], ['show', 'daoa'], ['hide', 'maya'], ['show', 'kinhboi'], ['show', 'quata'], ['show', 'banhcun']],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ về sửa đây! Bé lau hơi nước giúp tớ, xem cái gì mới thật sự làm mình chảy nước mắt nhé!',
          focus: KINH, do: [['walk', 'sauhanh', [A - 0.55, -1.98], [A - 0.5, 3], 1.7], ['pose', 'noi', 'pointAt', [A + 2.4, 0.8], true], ['face', 'doozie', [A + 2.6, 1.5]]],
          interactive: { type: 'erase', doneText: '🧅 Kính sáng rồi, là khí cay của hành!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Hành còn nguyên thì yên. Cắt ra, các chất gặp nhau, sinh khí cay bay tới mắt. Nước mắt chảy ra để rửa chất cay đi đó!',
          focus: { ...KINH, dist: 2.8 }, do: [['kinh', 'ro'], ['pose', 'doozie', 'pointAt', [A + 2.6, 1.0], true], ['pose', 'noi', 'clap', [A + 1.9, 3]]] },
        { voice: 'sauhanh', speaker: 'Thím Sáu Hành', text: 'Muốn đỡ cay thì dao phải sắc, cắt thật chậm, mặt đừng kề sát thớt. Bé đeo kính bơi rồi đặt cây quạt giúp thím nghen!',
          do: [['kinh', 'ro'], ['walk', 'sauhanh', [A - 0.55, -1.98], [A - 0.55, 3], 1.7], ['show', 'maya'], ['move', 'maya/m1', [-0.12, 0.10, 0], 0], ['move', 'maya/m2', [0.14, 0.16, 0], 0], ['move', 'maya/m3', [0, 0.26, 0], 0], ['walk', 'cunbo', [A + 1.7, 0.5], [A + 1.2, 3], 2.6], ['walk', 'com', [A + 0.85, -0.6], [A + 0.4, 2], 2.6]],
          interactive: { type: 'drag', hint: '👆 Kính lên mắt, quạt vào vòng xanh', focus: { target: [A - 0.55, 0.86, -1.4], yaw: 0, pitch: 9, dist: 2.25, fov: 41 }, settleMs: 2800,
            items: [{ prop: 'kinhboi', to: [A - 0.55, 0.93, -1.74], rot: [0, 0, 0], size: 84, goalSize: 90 }, { prop: 'quata', to: ban(0.62, 0, 0.0), rot: [0, -58, 0], size: 92, goalSize: 90, grab: [0, 0.2, 0], do: [['spin', 'quata/canh', 'z', -700, 6000], ...['m1', 'm2', 'm3'].flatMap((m, i) => [['move', `maya/${m}`, [-1.9, 0.3 + i * 0.2, 0.3], 1900], ['size', `maya/${m}`, 0.3, 1900, 1]]), ['delay', 1950, ['hide', 'maya']]] }],
            onDone: [['hide', 'maya'], ['pose', 'com', 'clap', [A + 0.4, 3]], ['emit', 'sparkle', [A - 0.55, 1.0, -1.6], { n: 12 }]], doneText: '🥽 Khí cay bay ra ngoài, thím cười tít!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Bơ có đĩa bánh riêng, chẳng đụng tới hành đâu. Còn bạn, vừa cầm hành xong mà ngứa mắt thì làm gì trước nhỉ?',
          do: [...DEO, ['walk', 'cunbo', [A - 1.35, 0.3], [A - 1.3, 3], 2.4], ['delay', 1500, ['pose', 'cunbo', 'wave', [A - 1.3, 3], true]], ['walk', 'com', [A + 0.75, -0.2], [A + 0.4, 3], 1.4]],
          interactive: { type: 'pick', hint: '🧼 Ngứa mắt thì...', options: ['Lấy tay dụi mắt', 'Rửa tay bằng xà phòng'], answer: 1, wrong: '🤔 Tay còn dính hành, dụi vào là mắt cay thêm. Chọn lại nhé!', doneText: '🫧 Rửa tay thật sạch, mắt mới dễ chịu!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Thím Sáu bưng ra tô súp hành vàng ươm, bánh mì nổi bên trên. Bé ơi, trả lời hai câu hỏi nhỏ để nhận Thẻ Bí Kíp củ hành nhé!',
          do: [...DEO, ['hide', 'cata'], ['hide', 'daoa'], ['show', 'tosup'], ['emit', 'steam', { at: 'tosup', d: [0, 0.2, 0] }, { ms: 6000, rate: 6 }], ['pose', 'com', 'cheer', [A + 0.4, 4]], ['pose', 'doozie', 'cheer', [A + 2.6, 4]], ['pose', 'noi', 'cheer', [A + 1.4, 4]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Củ hành nào làm mình cay mắt?', options: ['Củ còn nguyên', 'Củ treo trên giàn', 'Củ vừa bị cắt'], answer: 2, praise: '🎉 Đúng rồi! Cắt ra thì các chất mới gặp nhau!', hint: 'Nhớ củ hành trên thớt cam ở ruộng thím Sáu nhé!' },
            { q: 'Nước mắt chảy ra để làm gì?', options: ['Để rửa chất cay đi', 'Để tưới cho hành', 'Vì củ hành buồn'], answer: 0, praise: '🎉 Giỏi lắm! Nước mắt rửa sạch cho mắt đó!', hint: 'Nhớ con mắt to và đám mây khí cay nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Củ hành không buồn, tớ cũng hết buồn luôn! Mà khoan, mùi gì thơm phức thế nhỉ? Hẹn bé chương sau, mình lần theo mùi thơm buổi sáng nhé!',
          do: [...DEO, ['hide', 'cata'], ['hide', 'daoa'], ['show', 'tosup'], ['walk', 'noi', [A + 1.35, 0.15], [A + 1.1, 3], 1.5], ['delay', 900, ['rattle', 1300]], ['delay', 2400, ['pose', 'noi', 'cheer', [A + 1.1, 3], true]], ['pose', 'com', 'clap', [A + 0.4, 3]], ['pose', 'cunbo', 'cheer', [A - 1.3, 3]], ['delay', 1500, ['fx', [A + 0.9, 1.4, 0.3]]], ['delay', 1600, ['emit', 'confetti', [A + 0.6, 1.9, 0.1], { n: 26, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
