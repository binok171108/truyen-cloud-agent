// Chương 28 · San hô (tập đoàn pô-líp tí hon, 12 tua, cốc đá vôi, tảo ở nhờ, đêm giơ tua) và hải sâm ăn vụn trong cát. Nguồn: facts/ch28.md
// Ba khu: a bến đảo Cù Lao Chàm, giàn hoa giấy, bể dưỡng (x -12,5) · b vườn ươm dưới biển, giàn tập, bãi cát hải sâm (x 0) · c tập đoàn san hô phóng to (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A + 3.1, 0.67, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const BE = { target: [A + 1.35, 0.98, -1.5], yaw: 0, pitch: 8, dist: 2.25, fov: 40, up: 0.03 };
const GIAN = { target: [B - 0.47, 0.72, -1.15], yaw: 0, pitch: 7, dist: 2.75, fov: 40, up: 0.03 };
const CAT = { target: [B + 2.30, 0.30, -1.35], yaw: 0, pitch: 17, dist: 2.45, fov: 40, up: 0.02 };
const TO = { target: [C, 1.18, -1.7], yaw: 0, pitch: 11, dist: 3.9, fov: 41, up: 0.02 };
const DOI = { target: [C, 1.24, -1.7], yaw: 0, pitch: 6, dist: 3.75, fov: 41, up: 0.03 };
const DEM = { target: [C, 1.18, -1.9], yaw: 0, pitch: 9, dist: 5.0, fov: 41, up: 0.03 };
// cành san hô thật: mười đầu nhánh, mỗi đầu một cụm hoa nhỏ biết thụt
const HOA = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], hoa = (v, ms, from, gap = 0) => HOA.map((i) => gap ? ['delay', i * gap, ['size', `canh/h${i}`, v, ms, from]] : ['size', `canh/h${i}`, v, ms, from]);
const boi = (k, hz = 1.4) => [['flap', `${k}/duoi`, 'y', 20, hz], ['flap', `${k}/vayA`, 'y', 24, hz * 1.4], ['flap', `${k}/vayB`, 'y', -24, hz * 1.4]];
// pô-líp: 12 tua xếp vòng. mo = nở, thu = thụt vào cốc
const TUA = Array.from({ length: 12 }, (_, i) => i + 1), goc = (i) => Math.PI * 2 * (i - 0.5) / 12, huong = (i, g) => [+(-Math.sin(goc(i)) * g).toFixed(2), 0, +(Math.cos(goc(i)) * g).toFixed(2)];
const THAN = [1, 0.25, 1], NHO = 0.4, GAP = 48;
const thu = (k, ms = 320) => [['size', `${k}/than`, THAN, ms], ...TUA.flatMap((i) => [['size', `${k}/t${i}`, NHO, ms], ['turn', `${k}/t${i}`, huong(i, GAP), ms]])];
const mo = (k, ms = 1300) => [['size', `${k}/than`, 1, ms], ...TUA.flatMap((i) => [['size', `${k}/t${i}`, 1, ms], ['turn', `${k}/t${i}`, [0, 0, 0], ms]])];
const keo = (k) => [['size', `${k}/than`, 1, THAN], ...TUA.flatMap((i) => [['size', `${k}/t${i}`, 1, NHO], ['turn', `${k}/t${i}`, [0, 0, 0], huong(i, GAP)]])];
const dua = (k, L = TUA, a = 6, hz = 0.22) => L.flatMap((i) => [['flap', `${k}/t${i}`, huong(i, 1), a, hz, i * 0.13], ['flap', `${k}/t${i}x`, huong(i, 1), a * 1.8, hz, i * 0.13 - 0.15]]);
const SAU = TUA.filter((i) => Math.sin(goc(i)) * 0.046 <= 0.004);   // mô hình cắt đôi chỉ còn các tua phía sau
const O = [1, 2, 3, 4, 5, 6], ch = (c, t) => ['delay', t, c];
const RAC = [['put', 'chai', [A + 0.17, 0.24, -0.96], [0, 0, 14], 0], ['put', 'tui', [A + 0.36, 0.27, -0.98], [0, 0, -8], 0], ['put', 'coc', [A + 0.27, 0.27, -0.81], [0, 0, -12], 0]];   // rác nằm trong giỏ
const DEMO = [['show', 'big'], ['size', 'big', 1, 0], ...mo('big', 0), ...O.flatMap((i) => mo(`p${i}`, 0)), ['show', 'danA'], ['show', 'danB'], ['size', 'danA/dan', 1, 0], ['size', 'danB/dan', 1, 0]];   // cả xóm đã nở
const BO = [B + 1.02, 0.010, -1.35], TOI = [B + 3.05, 0.010, -1.35];   // hải sâm bò từ đầu tới cuối dải cát
const SC = { zone: 'c', scale: 5.2, at: 'be', rot: [10, 0, 0], hidden: true };
export const CHAPTER_SCRIPT = {
  n: 28, id: 'dongvatla-ch28', v: 1, icon: '🪸', title: 'San hô, rừng hoa biết sống dưới biển',
  lesson: 'Một cành san hô là hàng trăm, hàng nghìn con vật tí hon ở chung. Mình ngắm bằng mắt, không bẻ, không mua nhé!',
  cast: [['vuonsan', 'Anh Vườn San Hô', 1.13]],
  props: {
    canh: { zone: 'a', model: 'canhsan', scale: 2.7, at: 'be_a', rot: [6, 0, 0] },
    ca: { zone: 'a', model: 'cathia', scale: 0.85, at: [A + 0.98, 0.80, -1.42] },
    chai: { zone: 'a', scale: 1.45, at: [A - 0.36, 0.11, -0.42], rot: [0, 20, 78], hidden: true },
    coc: { zone: 'a', scale: 1.55, at: [A + 1.02, 0.03, -0.45], rot: [0, 0, 0], hidden: true },
    tui: { zone: 'a', scale: 1.4, at: [A + 0.42, 0.03, -0.22], rot: [0, -15, 0], hidden: true },
    dat1: { zone: 'b', scale: 1.12, at: [B - 0.92, 0.355, -0.88] }, dat2: { zone: 'b', scale: 1.12, at: [B - 0.47, 0.36, -0.86] }, dat3: { zone: 'b', scale: 1.12, at: [B - 0.02, 0.355, -0.88] },
    nut1: { zone: 'b', model: 'nut', scale: 1.1, at: [B - 0.96, 0.888, -1.30], hidden: true }, nut2: { zone: 'b', model: 'nut', scale: 1.1, at: [B - 0.47, 0.877, -1.30], hidden: true }, nut3: { zone: 'b', model: 'nut', scale: 1.1, at: [B + 0.02, 0.888, -1.30], hidden: true },
    cat: { zone: 'b', at: 'cat' }, xucxich: { zone: 'b', at: 'cat', off: ['x1', 'x2', 'x3', 'x4'] },
    haisam: { zone: 'b', scale: 2.5, at: BO },
    cab: { zone: 'b', model: 'cathia', scale: 1.25, at: [B - 2.6, 1.6, -1.9] },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    big: { ...SC, model: 'polip' }, bigcat: { ...SC, model: 'polipcat', rot: [4, 0, 0] },
    p1: { zone: 'c', model: 'polipnho', scale: 2.3, at: 'o1', rot: [12, 0, 10] }, p2: { zone: 'c', model: 'polipnho', scale: 2.3, at: 'o2', rot: [12, 40, -10] },
    p3: { zone: 'c', model: 'polipnho', scale: 1.6, at: 'o3', rot: [18, 20, 8] }, p4: { zone: 'c', model: 'polipnho', scale: 1.6, at: 'o4', rot: [18, 70, -8] },
    p5: { zone: 'c', model: 'polipnho', scale: 1.7, at: 'o5', rot: [10, 50, 16] }, p6: { zone: 'c', model: 'polipnho', scale: 1.7, at: 'o6', rot: [10, 10, -16] },
    danA: { zone: 'c', at: [C, 0, 0], hidden: true }, danB: { zone: 'c', at: [C, 0, 0], hidden: true },
  },
  flocks: [{ model: 'chim', at: [A + 2, 5.0, -16], r: [8, 0.6, 2], n: 5, v: 0.6, s: 1.4, kind: 'fly' }, { model: 'ca3', at: [B - 1.2, 2.5, -4.0], r: [3.2, 0.3, 0.6], n: 14, v: 0.5, s: 1.0 }, { model: 'ca1', at: [B + 4.2, 2.2, -3.9], r: [2.4, 0.25, 0.5], n: 10, v: 0.45, s: 1.0, ph: 2 }, { model: 'ca2', at: [C, 3.0, -5.6], r: [3.8, 0.25, 0.6], n: 14, v: 0.4, s: 1.1, ph: 3 }],
  dress: [], butterflies: [['Vang', -12.0, 2.25, -1.15, 0.45, 0.8], ['Xanh', -16.0, 1.2, -1.1, 0.4, 0.7]],
  moods: { golden: { tint: [0.945, 0.98, 1.0], ambient: [0.10, 0.145, 0.265] }, biensau: { tint: [0.84, 0.92, 1.0], sun: '#fff0dc', k: 1.06, ambient: [0.17, 0.21, 0.31], exposure: 1.03 }, biendem: { tint: [0.74, 0.80, 1.0], sun: '#ffe8d8', k: 1.0, ambient: [0.18, 0.21, 0.34], clear: [0.10, 0.20, 0.46], fog: '#24478c', sky: ['#5c84cc', '#3a62ac', '#2c5098', '#24478c', '#20407e'] } },
  scenes: [
    { id: 's1', title: 'Cành hoa trong bể tròn', zone: 'a', light: 'golden',
      camera: { target: [A - 0.1, 1.14, -0.5], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [A + 0.2, 0.88, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vuonsan: { x: A + 0.15, z: -0.35, yaw: 5 }, com: { x: A - 0.75, z: 0.1, yaw: 15 }, doozie: { x: A - 1.5, z: 0.0, yaw: 20 }, vet: { x: A + 2.25, z: 0.2, yaw: -15 }, cunkl: { x: A + 2.95, z: 0.4, yaw: -22 } },
      setup: [...hoa(1, 0), ...boi('ca'), ['path', 'ca', [[A + 0.98, 0.80, -1.42], [A + 1.20, 0.76, -1.10], [A + 1.62, 0.78, -1.12], [A + 1.74, 0.84, -1.40], [A + 1.35, 0.86, -1.86]], 9000, { loop: true, pitch: 0.2 }], ['emit', 'petals', [A + 1.3, 2.0, -1.2], { loop: true, rate: 0.8, area: [1.3, 0.1, 0.3] }]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Sóng vỗ rì rào! Xe Tin Nóng cập bến đảo Cù Lao Chàm của miền Trung nước mình. Dưới giàn hoa giấy, Anh Vườn San Hô đang đợi cả đội.',
          do: [['pose', 'vuonsan', 'wave', [A + 0.1, 3]], ch(['pose', 'com', 'wave', [A - 0.4, 3]], 1300), ch(['pose', 'doozie', 'cheer', [A - 1.1, 3]], 1900), ch(['bay', 1300], 2300)] },
        { voice: 'vuonsan', speaker: 'Anh Vườn San Hô', text: 'Chào các em! Trên bờ anh trồng hoa giấy, dưới biển anh trồng san hô. Bể tròn kia đang dưỡng một cành bị sóng đánh gãy. Mình ngắm bằng mắt thôi nhé!',
          focus: { target: [A + 0.72, 0.98, -0.7], yaw: 0, pitch: 6, dist: 4.0, fov: 41, up: 0.05 },
          do: [['walk', 'vuonsan', [A + 0.30, -0.45], [A + 0.6, 3], 1.4], ch(['pose', 'vuonsan', 'pointAt', [A + 1.1, 0.8], true], 1900), ['walk', 'com', [A - 0.55, -0.1], [A + 0.2, 3], 1.4], ['walk', 'vet', [A + 2.25, -0.05], [A + 1.6, 3], 1.4], ch(['pose', 'vet', 'cheer', [A + 1.8, 3]], 2700)] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Oa, đầu cành nở đầy hoa li ti như sao! Ơ... bạn cá xanh vừa bơi quẹt qua, hoa thụt đi đâu mất tiêu rồi?',
          focus: BE, do: [['walk', 'doozie', [A + 0.02, 0.05], [A + 0.6, 2], 2.4], ['walk', 'com', [A - 0.85, 0.1], [A, 3], 1.4], ['walk', 'vuonsan', [A - 0.42, -0.5], [A + 0.4, 2], 1.4], ch(['path', 'ca', [[A + 1.0, 0.84, -1.18], [A + 1.12, 1.02, -1.10], [A + 1.36, 1.14, -1.12], [A + 1.62, 1.06, -1.16], [A + 1.78, 0.88, -1.44]], 1900, { ease: false, pitch: 0.4 }], 2700),
            ...HOA.map((i) => ch(['size', `canh/h${i}`, 0.08, 260, 1], 3000 + i * 130)), ch(['sfx', 'pop', 0.5], 3300), ch(['emit', 'bubbles', { at: 'canh', d: [0, 0.55, 0.2] }, { n: 8 }], 3500), ch(['path', 'ca', [[A + 1.74, 0.84, -1.42], [A + 1.35, 0.80, -1.86], [A + 0.98, 0.80, -1.44], [A + 1.35, 0.76, -1.12]], 9000, { loop: true, pitch: 0.2 }], 4700)] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Có cành, có nhánh, có hoa, vậy là hoa chứ gì nữa! Tin nóng đây: đảo có hoa đá, hái một cành cắm lọ là đẹp mê!',
          focus: BANG, do: [...hoa(1, 0), ['walk', 'vet', [A + 2.62, 0.1], [A + 2.6, 3], 2.6], ['walk', 'cunkl', [A + 1.15, 0.35], [A + 2.2, 3], 2.0], ch(['pose', 'vet', 'inspectGlasses', [A + 2.2, 2.6], true], 900), ch(['kinh', 've'], 2600), ch(['loa', 2600, [A + 2.7, 4]], 3500)] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, khoan hái! Hoa nào mà cá vừa quẹt trúng là biết rụt vào như giật mình? Cậu đã hỏi người biết rõ chưa?',
          focus: { target: [A + 1.72, 0.90, -0.4], yaw: 0, pitch: 5, dist: 4.0, fov: 41, up: 0.05 },
          do: [['walk', 'com', [A - 1.7, 0.1], [A, 3], 2.6], ['walk', 'vuonsan', [A + 0.72, -0.42], [A + 1.2, 3], 1.6], ['walk', 'cunkl', [A + 1.55, 0.40], [A + 1.9, 4], 1.6], ['walk', 'vet', [A + 2.45, 0.42], [A + 2.2, 4], 1.4], ch(['pose', 'cunkl', 'pointAt', [A + 1.2, 2.4], true], 1000), ch(['xu', 1700], 3600), ch(['sfx', 'oops'], 3700)] },
        { voice: 'com', speaker: 'Cốm', text: 'Hoa giấy bị gió lay có biết rụt đâu nhỉ? Anh ơi, anh dẫn tụi em xuống vườn dưới biển xem tận mắt được không ạ?',
          focus: { target: [A - 0.25, 0.98, -0.4], yaw: 0, pitch: 5, dist: 4.0, fov: 41, up: 0.05 },
          do: [['walk', 'com', [A - 0.35, 0.32], [A - 0.1, 3], 1.5], ['walk', 'vuonsan', [A + 0.45, -0.3], [A, 3], 1.4], ['walk', 'doozie', [A - 1.15, 0.1], [A - 0.6, 3], 1.4], ch(['pose', 'com', 'cheer', [A - 0.1, 3], true], 2300), ch(['pose', 'vuonsan', 'wave', [A + 0.3, 3]], 3400)] },
      ] },
    { id: 's2', title: 'Vườn ươm trên những sợi dây', zone: 'b', light: 'bien',
      camera: { target: [B + 0.1, 1.12, -0.6], yaw: 0, pitch: 7, dist: 6.3, fov: 41 }, close: { target: [B, 0.9, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vuonsan: { x: B - 1.95, z: 0.05, yaw: 15 }, doozie: { x: B - 2.7, z: 0.3, yaw: 22 }, com: { x: B - 3.4, z: 0.15, yaw: 25 }, vet: { x: B + 2.25, z: 0.3, yaw: -18 }, cunkl: { x: B + 2.95, z: 0.45, yaw: -24 } },
      setup: [...boi('cab'), ['path', 'cab', [[B - 2.6, 1.6, -1.9], [B - 0.6, 1.75, -2.1], [B + 1.6, 1.6, -2.4], [B + 0.2, 1.9, -3.6], [B - 2.4, 1.85, -3.4]], 16000, { loop: true, pitch: 0.3 }], ['flap', 'haisam/mieng', 'z', 9, 0.5], ['flap', 'haisam/k3', 'y', 4, 0.25], ['flap', 'haisam/k0', 'y', 4, 0.25, 0.4], ['emit', 'bubbles', [B - 3.6, 0.4, -2.6], { loop: true, rate: 2, area: [1.2, 0.1, 0.4] }], ['emit', 'motes', [B, 1.4, -1], { loop: true, rate: 5, area: [3, 1, 1.5] }]],
      beats: [
        { voice: 'vuonsan', speaker: 'Anh Vườn San Hô', text: 'Đây là vườn ươm! Mẩu san hô gãy được buộc lên dây, khỏe rồi thì chuyển sang chỗ rạn bị hỏng. Mình đứng sau vạch vỏ ốc, không giẫm lên rạn nhé.',
          do: [['pose', 'vuonsan', 'wave', [B - 1.6, 3], true], ch(['pose', 'vuonsan', 'pointAt', [B - 1.3, 1.4], true], 2000), ch(['pose', 'doozie', 'gasp', [B - 2.2, 3]], 1500), ch(['pose', 'com', 'cheer', [B - 2.8, 3]], 2800)] },
        { voice: 'vuonsan', speaker: 'Anh Vườn San Hô', text: 'Buộc san hô thật là việc của người có nghề. Còn đây là giàn tập với ba mẩu đất nặn. Bé kéo từng mẩu lên dây giúp anh nào!',
          focus: GIAN, do: [['walk', 'vuonsan', [B - 2.05, -0.05], [B - 1.4, 3], 1.4], ch(['pose', 'vuonsan', 'pointAt', [B - 1.2, 1.2], true], 900)],
          interactive: { type: 'drag', hint: '🪢 Kéo mẩu đất nặn lên dây', focus: GIAN, settleMs: 900, items: [1, 2, 3].map((i) => ({ prop: `dat${i}`, to: [B - 0.96 + (i - 1) * 0.49, i === 2 ? 0.877 : 0.888, -1.29], rot: [0, 0, 0], size: 84, do: [['show', `nut${i}`], ['size', `nut${i}`, 1, 300, 0.2], ['sfx', 'click', 0.7], ['emit', 'bubbles', `nut${i}`, { n: 5 }]] })), doneText: '🪢 Buộc chắc cả ba, nước chảy vẫn không rơi!', onDone: [['pose', 'vuonsan', 'cheer', [B - 1.6, 3]], ['sfx', 'ding', 0.6]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, nhìn kìa! Một cái xúc xích đen phủ đầy cát đang tự bò. Tớ tìm mãi chẳng thấy mắt, chỉ thấy hàng chân tí xíu dưới bụng!',
          focus: { target: [B + 1.50, 0.60, -0.8], yaw: 0, pitch: 11, dist: 3.4, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [B + 2.5, 0.0], [B + 2.2, 3], 1.7], ['walk', 'vet', [B + 0.32, 0.05], [B + 0.9, 3], 1.4], ch(['pose', 'cunkl', 'pointAt', [B + 1.7, 1.6], true], 1100), ch(['pose', 'vet', 'gasp', [B + 1.1, 2.6]], 1900), ['path', 'haisam', [[B + 0.92, 0.01, -1.35], [B + 0.97, 0.01, -1.35], BO], 5200, { pitch: 0 }]] },
        { voice: 'vuonsan', speaker: 'Anh Vườn San Hô', text: 'Hải sâm đấy! Bạn ấy vơ cát vào miệng, ăn vụn thức ăn li ti, rồi thả cát sạch ra sau. Bạn ấy bò chậm lắm, bé vuốt để tua nhanh nhé!',
          focus: CAT, do: [['path', 'haisam'], ['put', 'haisam', BO, [0, 0, 0], 0], ['walk', 'cunkl', [B + 3.95, 0.25], [B + 3.2, 3], 1.8], ['walk', 'vet', [B + 0.62, 0.25], [B + 1.0, 3], 1.4], ['tempo', 1, 0]],
          interactive: { type: 'swipe', hint: '👉 Vuốt qua lại để tua nhanh', at: [B + 2.3, 0.35, -1.2], size: 230, need: 1900, focus: CAT, drive: [['path', 'haisam', [BO, [B + 1.7, 0.010, -1.33], [B + 2.4, 0.010, -1.37], TOI], null, { pitch: 0 }]], during: [['emit', 'sand', { at: 'haisam', d: [0.42, 0.03, 0.05] }, { n: 3 }]], duringMs: 420,
            steps: [{ at: 0.15, do: [['size', 'cat/m1', 0.02, 500]] }, { at: 0.34, do: [['size', 'cat/m2', 0.02, 500]] }, { at: 0.50, hint: '✨ Cát sáng dần sau lưng kìa', do: [['show', 'xucxich/x1'], ['size', 'xucxich/x1', 1, 500, 0.1], ['sfx', 'pop', 0.4]] }, { at: 0.53, do: [['size', 'cat/m3', 0.02, 500]] }, { at: 0.67, do: [['show', 'xucxich/x2'], ['size', 'xucxich/x2', 1, 500, 0.1], ['sfx', 'pop', 0.4]] }, { at: 0.72, do: [['size', 'cat/m4', 0.02, 500]] }, { at: 0.85, do: [['show', 'xucxich/x3'], ['size', 'xucxich/x3', 1, 500, 0.1], ['sfx', 'pop', 0.4]] }, { at: 0.90, do: [['size', 'cat/m5', 0.02, 500]] }],
            doneText: '✨ Cát sạch tinh, còn để lại xúc xích cát!', onDone: [...[1, 2, 3, 4, 5].map((i) => ['size', `cat/m${i}`, 0.02, 0]), ...[1, 2, 3].map((i) => ['show', `xucxich/x${i}`]), ['emit', 'sparkle', [B + 1.9, 0.2, -1.2], { n: 12, area: [0.6, 0.05, 0.15] }], ['sfx', 'ding', 0.6]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Hay quá! Như giun đất xới vườn vậy. Nhưng khoan, cây nào cũng có rễ, mà cành san hô treo lơ lửng thì rễ đâu? Tớ phải soi thật kỹ!',
          focus: { target: [B + 0.35, 0.96, -0.7], yaw: 0, pitch: 6, dist: 4.2, fov: 41, up: 0.05 },
          do: [['walk', 'vet', [B + 0.72, 0.15], [B + 0.6, 4], 1.8], ['walk', 'cunkl', [B + 1.55, 0.25], [B + 1.1, 4], 1.8], ['walk', 'doozie', [B - 0.9, 0.1], [B - 0.4, 3], 2.6], ['walk', 'com', [B - 0.15, 0.2], [B + 0.1, 3], 3.2], ['walk', 'vuonsan', [B - 3.0, 0.0], [B - 1.2, 3], 1.4], ch(['pose', 'vet', 'cheer', [B + 0.6, 4], true], 900), ch(['pose', 'vet', 'inspectGlasses', [B + 0.4, 3], true], 3300), ch(['pose', 'com', 'gasp', [B, 3]], 3900)] },
      ] },
    { id: 's3', title: 'Bông hoa có cái miệng', zone: 'c', light: 'biensau',
      camera: { target: [C, 1.22, -0.8], yaw: 0, pitch: 7, dist: 6.4, fov: 41 }, close: { target: [C, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.45, z: 0.3, yaw: 15 }, com: { x: C - 3.15, z: 0.45, yaw: 22 }, cunkl: { x: C + 2.4, z: 0.4, yaw: -20 }, doozie: { x: C + 3.05, z: 0.25, yaw: -25 }, vuonsan: { x: C + 3.7, z: -0.1, yaw: -28 } },
      setup: [...dua('big'), ...dua('bigcat', SAU), ...O.flatMap((i) => dua(`p${i}`, TUA, 7, 0.26)), ...O.flatMap((i) => thu(`p${i}`, 0)), ['emit', 'bubbles', [C - 4.2, 0.6, -2.2], { loop: true, rate: 2, area: [0.6, 0.1, 0.4] }], ['emit', 'motes', [C, 1.6, -1], { loop: true, rate: 6, area: [3, 1, 1.5] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ ơi, phóng to một bông hoa đá giúp tớ! San hô thật cứ ở yên trên dây, đây là mô hình thôi. Quác, to lên nào!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.9, 2.6]], ch(['loa', 2400, [C - 1.8, 3]], 900), ch(['size', 'big', 1, 1500, 0.05], 2200), ch(['sfx', 'whoosh'], 2150), ch(['emit', 'bubbles', { at: 'be', d: [0, 0.5, 0.6] }, { n: 24, area: [1.1, 0.3, 0.2] }], 3200), ch(['pose', 'com', 'gasp', [C - 1.8, 2.6]], 3600), ch(['pose', 'doozie', 'gasp', [C + 1.9, 2.6]], 3700), ch(['pose', 'cunkl', 'gasp', [C + 1.6, 2.6]], 3900)] },
        { voice: 'vuonsan', speaker: 'Anh Vườn San Hô', text: 'Bông hoa này là một con vật, tên là pô-líp! Miệng ở giữa, mười hai tua vòng quanh. Bị quẹt trúng là bạn ấy thụt ngay. Bé chạm nhẹ mô hình thử xem!',
          focus: TO, do: [['size', 'big', 1, 0], ...mo('p1', 900), ...mo('p2', 900)],
          interactive: { type: 'tap', hint: '👆 Chạm nhẹ ba bạn pô-líp', focus: TO, settleMs: 2900, targets: ['big', 'p1', 'p2'].map((k, i) => ({ at: i ? { at: k, d: [0, 0.44, 0.1] } : { at: 'be', d: [0, 1.02, 0.35] }, size: i ? 80 : 130, do: [...thu(k), ['sfx', 'pop', 0.8], ['emit', 'bubbles', { at: k, d: [0, i ? 0.4 : 0.8, 0.2] }, { n: 9 }], ...mo(k, 1300).map((c) => ch(c, 1300))] })), doneText: '🌼 Yên rồi thì tua lại nở ra!', onDone: [ch(['sfx', 'ding', 0.6], 300)] } },
        { voice: 'vuonsan', speaker: 'Anh Vườn San Hô', text: 'Giờ mình mở đôi mô hình ra! Bé rê ống kính tìm cái miệng, túi bụng màu hồng, và chiếc cốc đá vôi bạn ấy tự xây làm nhà nhé.',
          focus: DOI, do: [['size', 'big', 0.05, 350], ch(['hide', 'big'], 360), ch(['size', 'bigcat', 1, 700, 0.05], 300), ch(['sfx', 'whoosh', 0.6], 300)],
          interactive: { type: 'soi', hint: '🔍 Tìm miệng, bụng và nhà', focus: DOI, from: [C - 1.1, 0.75, -1.1], targets: [{ at: { at: 'be', d: [0, 0.97, 0.12] }, label: 'Miệng', size: 48 }, { at: { at: 'be', d: [0, 0.42, 0.08] }, label: 'Túi bụng', size: 52 }, { at: { at: 'be', d: [0.60, 0.15, 0.06] }, label: 'Cốc đá vôi', size: 48 }], doneText: '🏠 Có miệng, có bụng, có nhà riêng!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Thịt bạn ấy trong suốt, còn mấy đốm nâu vàng là tảo tí hon ở nhờ! Có nắng, tảo nấu ra đồ ăn rồi chia cho chủ nhà. Sướng ghê!',
          focus: { target: [C + 0.95, 1.12, -1.2], yaw: 0, pitch: 7, dist: 4.1, fov: 41, up: 0.04 },
          do: [['hide', 'big'], ['size', 'bigcat', 1, 0], ['walk', 'doozie', [C + 1.95, -0.45], [C + 1.4, 3], 2.0], ['walk', 'cunkl', [C + 3.3, 0.35], [C + 2.0, 3], 1.6], ch(['pose', 'doozie', 'pointAt', [C + 1.2, 1.0], true], 1500), ch(['emit', 'light', { at: 'be', d: [0, 1.5, 0.3] }, { ms: 3600, rate: 9, area: [0.5, 0.2, 0.1] }], 2400), ch(['emit', 'sparkle', { at: 'be', d: [0, 0.6, 0.3] }, { ms: 3000, rate: 6, area: [0.25, 0.3, 0.05] }], 3300), ch(['pose', 'doozie', 'cheer', [C + 1.4, 3], true], 5200)] },
        { voice: 'com', speaker: 'Cốm', text: 'Ban ngày nhiều bạn rụt tua vào nên cành san hô trông như đá. Vậy ban đêm thì sao? Bé kéo cho biển tối dần xem nhé!',
          focus: DEM, do: [['walk', 'doozie', [C + 3.05, 0.25], [C + 2, 3], 2.0], ['size', 'bigcat', 0.05, 350], ch(['hide', 'bigcat'], 360), ...thu('big', 0), ch(['size', 'big', 1, 600, 0.05], 300), ...thu('p1', 400), ...thu('p2', 400), ['show', 'danA'], ['show', 'danB'], ['size', 'danA/dan', 0.8, 0], ['size', 'danB/dan', 0.8, 0]],
          interactive: { type: 'slider', hint: '🌙 Kéo cho biển tối dần', from: '☀️', to: '🌙', focus: DEM, drive: [['light', 'biendem', 'biensau'], ...keo('big'), ['size', 'danA/dan', 1, 0.8], ['size', 'danB/dan', 1, 0.8]], steps: [{ at: 0.3, do: [...mo('p1', 900), ...mo('p5', 900), ['sfx', 'bubble', 0.5]] }, { at: 0.5, hint: '🌼 Mấy bạn nhỏ cũng thức kìa', do: [...mo('p2', 900), ...mo('p6', 900), ['sfx', 'bubble', 0.5]] }, { at: 0.72, do: [...mo('p3', 900), ...mo('p4', 900), ['sfx', 'bubble', 0.5]] }], doneText: '🌙 Đêm xuống, cả xóm giơ tua ra!', onDone: [['light', 'biendem', 0], ...O.flatMap((i) => mo(`p${i}`, 500)), ['emit', 'motes', [C, 1.5, -1.3], { loop: true, rate: 14, area: [2.6, 0.9, 0.6] }]] } },
        { voice: 'vuonsan', speaker: 'Anh Vườn San Hô', text: 'Đêm đến, phần lớn pô-líp vươn tua bắt mồi bé xíu trôi qua. Một cành san hô là hàng trăm, hàng nghìn bạn ở sát bên nhau, mỗi bạn một chiếc cốc!',
          focus: { target: [C + 1.05, 1.05, -1.1], yaw: 0, pitch: 7, dist: 4.5, fov: 41, up: 0.05 },
          do: [['light', 'biendem', 600], ...DEMO, ['walk', 'vuonsan', [C + 2.45, -0.35], [C + 1.8, 3], 1.6], ['walk', 'cunkl', [C + 4.5, 0.6], [C + 2.4, 3], 2.4], ['walk', 'doozie', [C + 4.1, 0.1], [C + 2.6, 3], 1.5], ch(['pose', 'vuonsan', 'pointAt', [C + 1.7, 1.2], true], 1500), ch(['pose', 'vuonsan', 'wave', [C + 1.9, 3], true], 5200)] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Trời ơi, suýt nữa tớ hái nguyên một xóm đông vui về cắm lọ! San hô là con vật, đâu phải hoa! Đính chính, đính chính!',
          focus: { target: [C - 1.45, 0.98, -0.8], yaw: 0, pitch: 6, dist: 4.3, fov: 41, up: 0.05 },
          do: [['light', 'biendem', 0], ...DEMO, ['walk', 'vet', [C - 1.95, 0.1], [C - 1.5, 4], 1.5], ['walk', 'com', [C - 2.75, 0.4], [C - 2.0, 4], 1.5], ch(['pose', 'vet', 'gasp', [C - 1.5, 4], true], 500), ch(['xu', 1300], 2100), ch(['loa', 2300, [C - 1.5, 4]], 3900), ch(['pose', 'com', 'clap', [C - 2.0, 4]], 4100)] },
      ] },
    { id: 's4', title: 'Đính chính bên giàn hoa giấy', zone: 'a', light: 'day',
      camera: { target: [A + 0.9, 1.16, -0.5], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [A + 1.6, 0.80, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.55, z: 0.15, yaw: 10 }, doozie: { x: A + 1.6, z: 0.35, yaw: 12 }, cunkl: { x: A + 0.8, z: 0.3, yaw: 18 }, com: { x: A - 0.1, z: 0.2, yaw: 22 }, vuonsan: { x: A - 0.95, z: -0.2, yaw: 20 } },
      setup: [...hoa(1, 0), ...boi('ca'), ['path', 'ca', [[A + 0.98, 0.80, -1.42], [A + 1.20, 0.76, -1.10], [A + 1.62, 0.78, -1.12], [A + 1.74, 0.84, -1.40], [A + 1.35, 0.86, -1.86]], 9000, { loop: true, pitch: 0.2 }], ['emit', 'petals', [A + 1.3, 2.0, -1.2], { loop: true, rate: 0.8, area: [1.3, 0.1, 0.3] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Lọ hoa trên bảng làm tớ ngượng chín mỏ rồi! Bé cầm miếng lau, xóa sạch dòng tin hái san hô giúp tớ nhé!',
          do: [['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true], ch(['pose', 'doozie', 'cheer', [A + 1.8, 3]], 900)],
          interactive: { type: 'erase', doneText: '📰 Bản tin đã hỏi người biết rõ!', onDone: [['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít mới còn một chỗ chưa đúng. Bé chạm vào đó, rồi nhớ lại bông hoa có cái miệng để chọn cho chuẩn nha!',
          focus: { ...BANG, target: [A + 2.80, 0.70, -0.5], dist: 3.0 }, do: [['kinh', 'ro'], ['walk', 'doozie', [A + 0.2, 0.35], [A + 1.6, 3], 1.6], ['walk', 'com', [A + 1.80, 0.15], [A + 2.2, 4], 1.9], ch(['pose', 'com', 'wave', [A + 2.2, 4], true], 1700)],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['San hô là', 'một cành hoa', 'dưới đáy biển'], wrongPart: 1, options: ['cả đàn con vật nhỏ', 'hòn đá mọc rễ'], answer: 0, wrong: '🤔 Nhớ cái miệng giữa vòng tua nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'vuonsan', speaker: 'Anh Vườn San Hô', text: 'Có loài san hô cả năm lớn thêm chưa tới hai xăng-ti-mét, nên đừng bẻ, đừng mua. Hải sâm cũng không ăn được ni lông đâu, bé nhặt rác vào giỏ giúp anh!',
          focus: { target: [A + 0.24, 0.46, -0.6], yaw: 0, pitch: 12, dist: 2.8, fov: 41, up: 0.03 },
          do: [['walk', 'vuonsan', [A - 1.05, -0.45], [A - 0.4, 3], 1.4], ['walk', 'cunkl', [A - 2.35, 0.1], [A - 0.8, 3], 2.8], ['walk', 'doozie', [A - 3.05, 0.2], [A - 1.2, 3], 2.8], ['walk', 'com', [A + 2.15, 0.35], [A + 1.0, 3], 1.4], ch(['pose', 'vuonsan', 'pointAt', [A - 0.3, 1.0], true], 1500), ...['chai', 'tui', 'coc'].flatMap((k, i) => [['show', k], ['size', k, 1, 350, 0.2]])],
          interactive: { type: 'drag', hint: '🧺 Kéo rác vào giỏ', focus: { target: [A + 0.24, 0.46, -0.6], yaw: 0, pitch: 12, dist: 2.8, fov: 41, up: 0.03 }, settleMs: 800, items: [{ prop: 'chai', to: [A + 0.17, 0.24, -0.96], rot: [0, 0, 14], size: 84, do: [['sfx', 'click', 0.6]] }, { prop: 'tui', to: [A + 0.36, 0.27, -0.98], rot: [0, 0, -8], size: 84, do: [['sfx', 'pop', 0.4]] }, { prop: 'coc', to: [A + 0.27, 0.27, -0.81], rot: [0, 0, -12], size: 84, do: [['sfx', 'click', 0.6]] }], doneText: '🧺 Bờ cát sạch, rạn san hô cũng mừng!', onDone: [['pose', 'vuonsan', 'cheer', [A - 0.4, 3]], ['emit', 'sparkle', { at: 'gio', d: [0, 0.3, 0.2] }, { n: 8 }]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Vẹt vẫn mê có một lọ hoa thật đẹp trên bàn. Bé mách bạn ấy nên cắm gì vào lọ đây?',
          focus: { target: [A + 0.75, 1.06, -0.5], yaw: 0, pitch: 6, dist: 4.8, fov: 41, up: 0.04 },
          do: [...RAC, ['walk', 'com', [A + 1.75, 0.3], [A + 1.6, 3], 1.4], ['walk', 'cunkl', [A + 0.15, 0.35], [A + 0.4, 4], 2.2], ['walk', 'vuonsan', [A - 0.75, -0.2], [A - 0.2, 3], 1.4], ['walk', 'doozie', [A - 1.6, 0.2], [A - 0.6, 3], 1.4], ch(['pose', 'cunkl', 'pointAt', [A + 0.9, 2.4], true], 1300), ch(['pose', 'vet', 'cheer', [A + 2.2, 4]], 1700)],
          interactive: { type: 'pick', hint: '🏺 Cắm gì vào lọ?', options: ['Một cành san hô', 'Mấy bông hoa giấy'], answer: 1, wrong: '🤔 Đó là nhà của nghìn bạn nhỏ mà, chọn lại nhé!', doneText: '🌸 Hoa giấy vừa đẹp vừa đúng!', onDone: [['pose', 'cunkl', 'cheer', [A + 0.4, 4]], ['emit', 'petals', { at: 'gia', d: [-1.4, 1.6, 0.4] }, { n: 18, area: [1.2, 0.1, 0.2] }]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Thẻ Siêu Lạ số hai mươi tám đã sẵn sàng! Bé trả lời hai câu đố nhỏ để đón thẻ về sổ tay nào.',
          focus: { target: [A + 1.0, 1.24, -0.5], yaw: 0, pitch: 6, dist: 5.7, fov: 41, up: 0.03 },
          do: [ch(['pose', 'com', 'cheer', [A + 1.6, 3]], 500)],
          interactive: { type: 'quiz', questions: [
            { q: 'San hô là gì?', options: ['Một loài cây dưới nước', 'Một hòn đá đẹp', 'Rất nhiều con vật tí hon'], answer: 2, praise: 'Đúng rồi! Cả một xóm pô-líp ở chung.', hint: 'Nhớ bông hoa khổng lồ có cái miệng nhé!' },
            { q: 'Hải sâm giúp đáy biển thế nào?', options: ['Ăn vụn trong cát, xới cát', 'Ăn hết túi ni lông', 'Thổi thật nhiều bong bóng'], answer: 0, praise: 'Chính xác! Cát sau lưng bạn ấy sạch tinh.', hint: 'Nhớ lúc bé vuốt cho hải sâm bò nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ số hai mươi tám đây! Ơ, đài báo trong rừng tuyết xa tít có một hòn đá... biết nhảy? Quác! Mặc áo ấm vào, lên xe thôi!',
          focus: { target: [A + 0.62, 0.96, -0.4], yaw: 0, pitch: 5, dist: 4.2, fov: 41, up: 0.05 },
          do: [['walk', 'vet', [A + 0.95, 0.42], [A + 0.9, 4], 2.4], ['walk', 'com', [A + 1.8, 0.2], [A + 1.2, 3], 1.4], ch(['emit', 'confetti', { at: 'gia', d: [-1.8, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }], 1000), ch(['pose', 'vet', 'gasp', [A + 0.9, 4], true], 2900), ch(['loa', 2000, [A + 0.9, 4]], 5000), ch(['pose', 'com', 'gasp', [A + 1.3, 3]], 3400)] },
      ] },
  ],
};
