// Chương 24 · Axolotl luôn mỉm cười (sáu nhánh mang như lông vũ để thở dưới nước, giữ dáng thơ ấu gần như cả đời; bạn hoang dã màu nâu lấm tấm, bạn hồng là giống nuôi). Nguồn: facts/ch24.md
// Ba khu trên một lối cầu ván: a bến thuyền hoa và trại nuôi (x -12,5) · b vườn đứng trên rễ cây, ô kính nhìn xuống kênh (x 0) · c dưới lòng kênh (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A + 3.1, 0.76, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const BE = { target: [A - 0.55, 0.66, -1.0], yaw: 0, pitch: 8, dist: 2.15, fov: 41, up: 0.05 };
const KINH = { target: [B + 0.0, 0.74, -1.5], yaw: 0, pitch: 7, dist: 3.35, fov: 41, up: 0.02 };
const DAY = { target: [B - 0.10, 0.50, -1.5], yaw: 0, pitch: 5, dist: 1.6, fov: 41, up: 0.03 };
const BIG = [C - 0.08, 0.215, -2.08], S = 7.4, XOAY = [0, -76, 0];   // mặt nhìn chếch ra trước để thấy đủ sáu nhánh mang
const MAT = { target: [C + 0.10, 0.76, -1.4], yaw: 0, pitch: 11, dist: 2.2, fov: 41, up: 0.03 };
const TAY = { target: [C - 0.20, 0.50, -1.2], yaw: 0, pitch: 7, dist: 1.55, fov: 41, up: 0.08 };
const HAI = { target: [C + 0.62, 0.74, -1.7], yaw: 0, pitch: 7, dist: 3.1, fov: 41, up: 0.03 };
const AX = [B - 0.22, 0.18, -1.80];
const M = ['A1', 'A2', 'A3', 'B1', 'B2', 'B3'];
// mang phe phẩy: ba nhánh mỗi bên lệch nhịp nhau, đuôi đưa nhẹ, thân khẽ nhún
const mang = (k, a = 5, hz = 0.35) => M.map((m, i) => ['flap', `${k}/mang${m}`, 'y', (m[0] === 'A' ? a : -a), hz, (i % 3) * 0.16]);
const duoi = (k, a = 5, hz = 0.2) => [['flap', `${k}/duoi1`, 'y', a, hz], ['flap', `${k}/duoi2`, 'y', a * 1.3, hz, 0.15], ['flap', `${k}/duoi3`, 'y', a * 1.6, hz, 0.3]];
const song = (k, a = 5, hz = 0.35) => [...mang(k, a, hz), ...duoi(k, a, hz * 0.55)];
const cong = (k) => [['turn', `${k}/duoi1`, [0, 24, 0], 0], ['turn', `${k}/duoi2`, [0, 28, 0], 0], ['turn', `${k}/duoi3`, [0, 26, 0], 0]];   // đuôi vòng sang bên cho thấy vây
const chan = (k, a = 14, hz = 0.5) => [['flap', `${k}/vaiA`, 'y', a, hz], ['flap', `${k}/vaiB`, 'y', a, hz, 0.5], ['flap', `${k}/hongA`, 'y', a, hz, 0.5], ['flap', `${k}/hongB`, 'y', a, hz]];
// điểm trên mô hình lớn (toạ độ nhỏ của mô hình -> thế giới): xoay x rồi y
const W3 = ([x, y, z]) => { const r = Math.PI / 180, a = XOAY[0] * r, b = XOAY[1] * r; const y1 = y * Math.cos(a) - z * Math.sin(a), z1 = y * Math.sin(a) + z * Math.cos(a); return [BIG[0] + S * (x * Math.cos(b) + z1 * Math.sin(b)), BIG[1] + S * y1, BIG[2] + S * (-x * Math.sin(b) + z1 * Math.cos(b))]; };
// gốc và ngọn sáu nhánh mang
const G0 = { 1: [0.070, 0.058, 0.0235], 2: [0.067, 0.050, 0.029], 3: [0.066, 0.042, 0.0285] }, G1 = { 1: [0.049, 0.108, 0.050], 2: [0.036, 0.079, 0.073], 3: [0.029, 0.048, 0.067] };
const goc = (m, k) => { const g = k[m[1]]; return W3([g[0], g[1], m[0] === 'A' ? g[2] : -g[2]]); };
const giua = (m, t = 0.55) => { const a = goc(m, G0), b = goc(m, G1); return a.map((v, i) => v + (b[i] - v) * t); };
const nhanh = (m) => ({ at: giua(m, 0.62), size: 64, do: [['flap', `big/mang${m}`, 'y', m[0] === 'A' ? 16 : -16, 1.1], ['sfx', 'ding', 0.5], ['emit', 'sparkle', giua(m, 0.7), { n: 6 }], ['delay', 1500, ['flap', `big/mang${m}`, 'y', m[0] === 'A' ? 5 : -5, 0.35]]] });
// hạt ô-xy trôi từ nước vào ngọn mang, rồi hạt máu đỏ ôm ô-xy chạy theo cuống mang vào thân
const XA = { A1: [-0.22, 0.30, 0.25], A2: [-0.50, 0.16, 0.25], A3: [-0.55, -0.10, 0.25], B1: [0.22, 0.30, 0.25], B2: [0.50, 0.16, 0.25], B3: [0.55, -0.10, 0.25] };
const duongO = (m, i) => { const t = giua(m, 0.75), d = XA[m], xa = [t[0] + d[0], t[1] + d[1], t[2] + d[2] + 0.12], q = [t[0] + d[0] * 0.4, t[1] + d[1] * 0.45, t[2] + 0.18], g = [t[0], t[1], t[2] + 0.07]; const p = [xa]; for (let k = 0; k < i % 3; k++) p.push(xa); return [...p, q, g]; };
const duongM = (m) => { const t = giua(m, 0.75), g = goc(m, G0), v = W3([0.055, 0.056, m[0] === 'A' ? 0.018 : -0.010]); return [[t[0], t[1], t[2] + 0.07], [t[0], t[1], t[2] + 0.07], [g[0], g[1], g[2] + 0.07], [v[0], v[1] + 0.02, v[2] + 0.09]]; };
const OX = M.map((m, i) => `ox${i}`), HM = M.map((m, i) => `hm${i}`);
const tatHat = [...OX, ...HM].map((k) => ['hide', k]);
// chân mọc lại: mầm tròn -> mái chèo nhỏ -> bốn ngón
const tayDu = [['size', 'big/tay', 1, 0], ['size', 'big/ngon', 1, 0], ['size', 'big/mam', 0.004, 0]];
// bạn họ hàng: chỉ thu nhỏ mang và vây, không đụng thân
const mangHo = (a, b) => [...M.map((m) => ['size', `ho/mang${m}`, a, b]), ['size', 'ho/vay', [a, a, 1], [b, b, 1]]];
const DOC = [[C + 0.66, 0.25, -1.55], [C + 0.96, 0.25, -1.62], [C + 1.50, 0.52, -1.80], [C + 1.98, 0.76, -1.88]];
export const CHAPTER_SCRIPT = {
  n: 24, id: 'dongvatla-ch24', v: 1, icon: '🌸', title: 'Axolotl luôn mỉm cười',
  lesson: 'Sáu nhánh lông vũ bên má axolotl là mang để thở dưới nước. Lớn lên bạn ấy vẫn giữ dáng thơ ấu. Giữ kênh rạch sạch nhé!',
  cast: [['vuonnoi', 'Cô Vườn Nổi', 1.14]],
  props: {
    bekinh: { zone: 'a', at: 'bean' },
    h1: { zone: 'a', model: 'axohong', scale: 2.5, at: [A - 0.58, 0.535, -1.03], rot: [0, -42, 0] },
    h2: { zone: 'a', model: 'axohong', scale: 1.5, at: [A - 0.98, 0.74, -1.14], rot: [0, 160, 8] },
    ax: { zone: 'b', model: 'axo', scale: 3.6, at: AX, rot: [0, -34, 0] },
    duc: { zone: 'b', at: [B, 0.19, -1.09] },
    tom: { zone: 'b', scale: 1.7, at: [B + 1.28, 0.50, -1.50], rot: [0, 200, 20] },
    cabac: { zone: 'b', scale: 1.8, at: [B - 0.68, 0.76, -1.95] },
    giun: { zone: 'b', scale: 1.7, at: [B + 0.86, 0.66, -1.38], hidden: true },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    big: { zone: 'c', model: 'axoto', scale: S, at: BIG, rot: XOAY, hidden: true },
    ...Object.fromEntries(M.flatMap((m, i) => [[`ox${i}`, { zone: 'c', model: 'oxy', scale: 0.95, at: duongO(m, 0)[0], hidden: true }], [`hm${i}`, { zone: 'c', model: 'mau', scale: 0.95, at: duongM(m)[0], hidden: true }]])),
    thuoc: { zone: 'c', scale: 0.54, at: [C - 0.20, 0.205, -0.90], hidden: true },
    ho: { zone: 'c', model: 'hohang', scale: 5.0, at: DOC[0], rot: [4, -30, 0], hidden: true },
    axl: { zone: 'c', model: 'axo', scale: 5.2, at: [C - 0.52, 0.235, -1.70], rot: [4, -40, 0], hidden: true },
    doc: { zone: 'c', at: [C + 1.81, 0.0, -1.90], hidden: true },
  },
  flocks: [{ model: 'chim', at: [A + 1, 5.0, -15], r: [9, 0.6, 2], n: 5, v: 0.6, s: 1.4, kind: 'fly' }, { model: 'ca2', at: [C - 2.6, 1.5, -2.9], r: [1.3, 0.25, 0.4], n: 6, v: 0.35, s: 0.7 }, { model: 'ca2', at: [C + 3.0, 1.9, -3.0], r: [1.2, 0.25, 0.4], n: 6, v: 0.3, s: 0.7, ph: 2 }],
  dress: [],
  butterflies: [['Vang', A + 5.0, 0.95, -0.6, 0.5, 0.9], ['Hong', A - 1.95, 1.0, -0.5, 0.5, 0.8], ['Vang', 1.9, 1.75, -2.0, 0.5, 0.9], ['Hong', -4.0, 1.75, -2.1, 0.5, 0.8]],
  moods: { day: { glow: 0.95 }, morning: { glow: 0.95 }, golden: { glow: 0.95 }, bien: { tint: [0.92, 0.99, 1.03], sun: '#fafaf0', ambient: [0.12, 0.19, 0.28], clear: [0.36, 0.70, 0.82], fog: '#5cacc8', fs: 8, fe: 38, rays: 0.6, sky: ['#ecfcec', '#b4e8e0', '#80ccd8', '#60b4cc', '#5cb0c8'] } },
  scenes: [
    { id: 's1', title: 'Bạn hồng ở bến thuyền hoa', zone: 'a', light: 'day',
      camera: { target: [A + 0.35, 1.18, -0.5], yaw: 0, pitch: 7, dist: 6.3, fov: 41 }, close: { target: [A + 0.3, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cunkl: { x: A - 2.15, z: 0.4, yaw: 25 }, vet: { x: A - 1.45, z: 0.35, yaw: 14 }, com: { x: A + 0.75, z: 0.25, yaw: -8 }, doozie: { x: A + 1.45, z: 0.35, yaw: -14 }, vuonnoi: { x: A + 2.25, z: -0.2, yaw: -20 } },
      setup: [...song('h1', 6, 0.4), ...song('h2', 6, 0.4), ...chan('h2', 10, 0.35), ['bob', 'h2', [0.05, 0.03, 0], 0.15]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Lách tách! Xe Tin Nóng rẽ nước vào vùng kênh Xô-chi-min-cô, nước Mê-hi-cô. Cô Vườn Nổi trồng hoa trên kênh, vẫy tay đón cả đội.',
          do: [['pose', 'vuonnoi', 'wave', [A + 1.7, 3]], ['delay', 1200, ['pose', 'com', 'wave', [A + 1.2, 3]]], ['delay', 1800, ['pose', 'doozie', 'wave', [A + 1.8, 3]]], ['delay', 2400, ['bay', 1400]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Trại nuôi có bạn gì hồng hồng kìa! Mắt bé tẹo, không có mí. Còn cái miệng thì cong lên như đang cười với mình!',
          focus: BE, do: [['walk', 'com', [A + 0.62, -0.35], [A + 0.0, 0.8], 1.4], ['walk', 'vet', [A + 2.3, 0.62], [A + 1.2, 1.2], 2.6], ['walk', 'vuonnoi', [A + 1.72, -0.55], [A + 1.2, 2], 1.2], ['walk', 'cunkl', [A - 2.45, 0.35], [A - 1.5, 1.6], 1.5], ['delay', 1300, ['pose', 'com', 'pointAt', [A + 0.1, 0.9], true]], ['delay', 1500, ['turn', 'h1/dau', [0, 14, 5], 900]], ['delay', 3600, ['turn', 'h1/dau', [0, -10, 0], 1100, [0, 14, 5]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Nhìn hai bên má nữa kìa! Mấy cọng đỏ mềm mềm, tua tủa như lông vũ, cứ phe phẩy hoài.',
          focus: { ...BE, target: [A - 0.42, 0.64, -1.0], dist: 1.42 }, do: [['walk', 'com', [A + 1.25, 0.1], [A + 0.6, 2], 1.4], ['walk', 'doozie', [A + 0.72, 0.15], [A + 0.1, 1.4], 1.4], ...mang('h1', 13, 0.6), ['delay', 1200, ['pose', 'doozie', 'gasp', [A + 0.1, 1.6], true]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Bạn hồng đeo lông vũ làm điệu, sắp đi dự hội! Khỏi soi kính, tớ viết liền cho kịp giờ phát loa!',
          focus: BANG,
          do: [['walk', 'vet', [A + 2.62, 0.1], [A + 2.8, 3], 2.0], ['walk', 'vuonnoi', [A + 1.62, -0.55], [A + 2.2, 2], 1.3], ['walk', 'com', [A + 0.55, -0.1], [A + 2, 2], 1.4], ['walk', 'doozie', [A + 0.6, 0.55], [A + 2, 2], 1.4], ['walk', 'cunkl', [A + 1.2, 0.8], [A + 2.2, 2.4], 2.6], ['delay', 1700, ['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 2.7, 4]]]] },
        { voice: 'vuonnoi', speaker: 'Cô Vườn Nổi', text: 'Bạn ấy tên axolotl, đọc là ắc-xô-lốt. Miệng sinh ra đã cong như thế rồi, chứ mình không biết được bạn ấy đang vui hay buồn đâu.',
          focus: { target: [A + 1.15, 0.86, -0.4], yaw: 0, pitch: 6, dist: 3.4, fov: 41, up: 0.05 },
          do: [['walk', 'vuonnoi', [A + 1.38, 0.05], [A + 1.2, 3], 1.2], ['walk', 'doozie', [A + 0.62, 0.35], [A + 1.0, 3], 1.2], ['walk', 'com', [A - 0.06, 0.1], [A + 0.8, 2.6], 1.4], ['walk', 'cunkl', [A + 2.05, 0.45], [A + 1.6, 3], 1.3], ['walk', 'vet', [A + 2.72, 0.2], [A + 2.2, 3], 1.2], ['delay', 900, ['pose', 'vuonnoi', 'cheer', [A + 1.2, 3], true]], ['delay', 3300, ['pose', 'doozie', 'gasp', [A + 0.9, 3]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Miệng cười còn chưa chắc là vui, thì lông vũ đã chắc gì là làm điệu? Ra kênh xem bạn sống ngoài thiên nhiên đã!',
          focus: { target: [A + 2.1, 0.72, -0.3], yaw: 0, pitch: 6, dist: 3.0, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [A + 1.98, 0.55], [A + 2.1, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'pointAt', [A + 2.6, 2.6], true]], ['delay', 2300, ['xu', 1800]], ['delay', 2400, ['sfx', 'oops']]] },
      ] },
    { id: 's2', title: 'Ô kính nhìn xuống lòng kênh', zone: 'b', light: 'morning',
      camera: { target: [B + 0.0, 1.22, -0.5], yaw: 0, pitch: 8, dist: 6.2, fov: 41 }, close: { target: [B - 0.2, 0.90, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vuonnoi: { x: B - 1.95, z: 0.05, yaw: 20 }, vet: { x: B - 2.75, z: 0.45, yaw: 25 }, com: { x: B + 1.95, z: 0.1, yaw: -22 }, doozie: { x: B + 2.7, z: 0.3, yaw: -28 }, cunkl: { x: B - 3.5, z: 0.35, yaw: 30 } },
      setup: [...song('ax', 6, 0.35), ['bob', 'cabac', [0.10, 0.03, 0.02], 0.16], ['flap', 'tom', 'z', 2, 0.6]],
      beats: [
        { voice: 'vuonnoi', speaker: 'Cô Vườn Nổi', text: 'Người ta hay gọi đây là vườn nổi. Nhưng vườn có trôi thật không nhỉ? Lọc nước cho trong rồi các cháu tự nhìn nhé!',
          do: [['pose', 'vuonnoi', 'wave', [B - 1.5, 3], true], ['delay', 1900, ['pose', 'vuonnoi', 'pointAt', [B - 1.1, 1.2], true]], ['delay', 2600, ['pose', 'com', 'gasp', [B + 1.4, 2]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Nước đục ngầu, tớ chẳng thấy gì! Bé kéo thanh cho nước chảy qua luống cói nha. Cặn vướng lại, nước sang bên này sẽ trong dần.',
          focus: KINH, do: [['walk', 'vet', [B - 3.0, 0.45], [B - 2, 3], 1.2], ['walk', 'vuonnoi', [B - 2.35, 0.1], [B - 1.6, 1.4], 1.2], ['show', 'duc']],
          interactive: { type: 'slider', hint: '🌾 Cho nước chảy qua luống cói', from: '🟤', to: '💧', focus: KINH, drive: [['fade', 'duc', 0, 1]], steps: [{ at: 0.05, do: [['sfx', 'splash', 0.35], ['emit', 'bubbles', [B - 1.5, 0.35, -1.5], { n: 12, area: [0.3, 0.1, 0.2] }]] }, { at: 0.5, hint: '👀 Bắt đầu nhìn thấy đáy rồi', do: [['emit', 'bubbles', [B - 1.3, 0.35, -1.5], { n: 12, area: [0.3, 0.1, 0.2] }], ['sfx', 'bubble', 0.6]] }], doneText: '💧 Rễ cây cắm tận đáy kìa!', onDone: [['hide', 'duc'], ['sfx', 'ding']] } },
        { voice: 'com', speaker: 'Cốm', text: 'Rễ liễu cắm xuống bùn, giữ vườn đứng yên chứ đâu có nổi! Bé rê ống nhòm tìm ba cư dân nhé, có bạn nằm im thin thít đấy!',
          focus: { ...KINH, target: [B + 0.12, 0.62, -1.5], dist: 2.75 }, do: [['hide', 'duc'], ['pose', 'com', 'wave', [B + 1.5, 3], true]],
          interactive: { type: 'soi', hint: '🔍 Tìm ba cư dân của kênh', focus: { ...KINH, target: [B + 0.12, 0.62, -1.5], dist: 2.75 }, from: [B - 0.45, 0.95, -1.4], targets: [{ at: { at: 'cabac', d: [-0.08, 0, 0] }, label: 'Cá bạc nhỏ', size: 48 }, { at: { at: 'ax/dau', d: [0, 0.03, 0.05] }, label: 'Axolotl nâu', size: 50, do: [['turn', 'ax/dau', [0, 10, 6], 600], ['delay', 1200, ['turn', 'ax/dau', [0, 0, 0], 800, [0, 10, 6]]]] }, { at: { at: 'tom', d: [0, 0.06, 0] }, label: 'Tôm nước ngọt', size: 46 }], doneText: '🎉 Gặp đủ ba cư dân rồi!' } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Ngoài kênh, axolotl màu nâu sẫm, lấm tấm vàng, lẫn vào bùn khó thấy lắm. Còn bạn hồng ở bến là giống người ta nuôi trong bể.',
          focus: DAY, do: [['hide', 'duc'], ...song('ax', 7, 0.4), ['delay', 1400, ['turn', 'ax/dau', [0, 12, 4], 900]], ['delay', 4200, ['turn', 'ax/dau', [0, -6, 0], 1100, [0, 12, 4]]]] },
        { voice: 'vuonnoi', speaker: 'Cô Vườn Nổi', text: 'Bạn ấy ăn bằng cách há miệng thật nhanh, hút cả nước lẫn mồi. Bé giữ nút chờ chú giun nước lại gần, đúng lúc thì thả tay nhé!',
          focus: { ...DAY, target: [B + 0.12, 0.50, -1.5] }, do: [['turn', 'ax/dau', [0, 0, 0], 0], ['show', 'giun'], ['bob', 'giun', [0, 0.012, 0], 0.8], ['hide', 'tom'], ['path', 'giun', [[B + 0.86, 0.66, -1.38], [B + 0.86, 0.66, -1.38]], 10, { face: false }]],
          interactive: { type: 'hold', label: '👇 Giữ để rình mồi', hint: '🪱 Đợi mồi tới sát miệng', window: [0.66, 0.92], ms: 3200, focus: { ...DAY, target: [B + 0.12, 0.50, -1.5] }, drive: [['path', 'giun', [[B + 0.86, 0.66, -1.38], [B + 0.62, 0.53, -1.36], [B + 0.42, 0.42, -1.38], [B + 0.27, 0.345, -1.42]], null, { face: false }]], early: '🙂 Mồi còn xa, chờ thêm chút nhé!', late: '😮 Mồi lượn mất rồi, thử lại nhé!', doneText: '😋 Hụp! Nhanh như chớp!',
            onDone: [['turn', 'ax/ham', [0, 0, -30], 110], ['turn', 'ax/dau', [0, 0, 9], 110], ['sfx', 'sip', 0.9], ['put', 'giun', [B + 0.13, 0.33, -1.55], [0, 34, 0], 150, 0], ['delay', 110, ['size', 'giun', 0.05, 130]], ['delay', 260, ['hide', 'giun']], ['delay', 230, ['turn', 'ax/ham', [0, 0, 0], 180, [0, 0, -30]]], ['delay', 420, ['turn', 'ax/dau', [0, 0, 0], 600, [0, 0, 9]]], ['delay', 150, ['emit', 'bubbles', [B + 0.24, 0.40, -1.42], { n: 8 }]], ['delay', 600, ['sfx', 'pop', 0.5]]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Bạn ấy còn ngoi lên đớp một ngụm khí rồi lặn tiếp. Vậy mấy cọng lông vũ để làm gì hả cô? Tớ hỏi trước, chưa dám viết đâu!',
          focus: { target: [B - 0.86, 0.74, -0.9], yaw: 0, pitch: 7, dist: 3.3, fov: 41, up: 0.05 },
          do: [['hide', 'giun'], ['show', 'tom'], ...chan('ax', 20, 0.7), ...duoi('ax', 13, 0.9), ['path', 'ax', [AX, [AX[0], 0.36, -1.76], [AX[0] + 0.05, 0.54, -1.74], [AX[0] + 0.05, 0.545, -1.74], [AX[0], 0.36, -1.76], AX], 6200, { face: false }], ['turn', 'ax', [0, 0, 30], 1700], ['delay', 2900, ['sfx', 'pop', 0.8]], ['delay', 2900, ['emit', 'splash', [B + 0.18, 1.0, -1.45], { n: 6 }]], ['delay', 2950, ['emit', 'bubbles', [B + 0.2, 0.86, -1.40], { n: 6 }]], ['delay', 3700, ['turn', 'ax', [0, 0, 0], 1700, [0, 0, 30]]], ['delay', 6300, ['flap', 'ax/vaiA', 'y', 0, 1]], ['walk', 'vet', [B - 1.42, 0.25], [B - 0.8, 2.2], 1.8], ['walk', 'vuonnoi', [B - 2.22, 0.0], [B - 1.4, 2], 1.2], ['delay', 1700, ['pose', 'vet', 'inspectGlasses', [B - 0.9, 1.8]]], ['delay', 4300, ['pose', 'vet', 'cheer', [B - 1.1, 3], true]]] },
      ] },
    { id: 's3', title: 'Sáu chiếc lông vũ biết thở', zone: 'c', light: 'bien',
      camera: { target: [C + 0.0, 1.28, -0.6], yaw: 0, pitch: 7, dist: 6.3, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.15, z: 0.1, yaw: 15 }, cunkl: { x: C - 2.95, z: 0.45, yaw: 25 }, com: { x: C + 2.05, z: 0.3, yaw: -22 }, vuonnoi: { x: C + 2.8, z: 0.0, yaw: -28 }, doozie: { x: C - 1.45, z: 0.5, yaw: 15 } },
      setup: [...tayDu, ...cong('big'), ...song('big', 5, 0.35), ['emit', 'bubbles', [C - 3.2, 0.2, -2.0], { loop: true, rate: 2, area: [0.6, 0.1, 0.4] }], ['emit', 'bubbles', [C + 3.4, 0.2, -2.0], { loop: true, rate: 2, area: [0.6, 0.1, 0.4] }], ['emit', 'motes', [C, 1.5, -1], { loop: true, rate: 6, area: [3, 1, 1.5] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ ơi, xuống nước với tớ nào! Bạn axolotl, to lên, to lên, to đến mức đếm được từng sợi lông luôn!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.8, 2]], ['delay', 900, ['loa', 2400, [C - 1.5, 3]]], ['delay', 2200, ['size', 'big', 1, 1500, 0.05]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3200, ['emit', 'bubbles', { at: 'be', d: [0, 0.4, 0.5] }, { n: 26, area: [1.3, 0.3, 0.2] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 0.9, 2]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 1.4, 2]]]] },
        { voice: 'vuonnoi', speaker: 'Cô Vườn Nổi', text: 'Đây là mang, bộ phận để thở dưới nước. Cá giấu mang trong má, axolotl thì để hẳn ra ngoài. Bé chạm đếm xem có mấy nhánh nhé!',
          focus: MAT, do: [['size', 'big', 1, 0], ...tayDu],
          interactive: { type: 'tap', seq: true, settleMs: 700, hint: '🪶 Chạm đếm từng nhánh mang', focus: MAT, targets: ['A3', 'A2', 'A1', 'B1', 'B2', 'B3'].map(nhanh), doneText: '🪶 Mỗi bên ba, hai bên sáu!', onDone: [['pose', 'com', 'clap', [C + 1.5, 3]]] } },
        { voice: 'vuonnoi', speaker: 'Cô Vườn Nổi', text: 'Bé vuốt qua lại cho mang phe phẩy nào! Nước mới tới, hạt ô-xy xanh chui vào sợi mang, máu đỏ đón lấy rồi chở đi khắp người.',
          focus: { ...MAT, dist: 2.45 }, do: [['size', 'big', 1, 0], ...tayDu, ...HM.map((k) => ['hide', k]), ...OX.flatMap((k, i) => [['show', k], ['size', k, 1, 0], ['put', k, duongO(M[i], 0)[0], [0, 0, 0], 0]])],
          interactive: { type: 'swipe', hint: '🌊 Vuốt qua lại cho mang quạt', at: W3([0.09, 0.055, 0.0]), size: 250, need: 1900, helpMs: 5200, focus: { ...MAT, dist: 2.45 },
            drive: [...OX.map((k, i) => ['path', k, duongO(M[i], 0), null, { face: false }])], during: [['sfx', 'whoosh', 0.22], ['emit', 'bubbles', W3([0.05, 0.10, 0.06]), { n: 3 }]], duringMs: 650,
            steps: [{ at: 0.02, do: mang('big', 17, 0.8) }, { at: 0.5, hint: '🔵 Ô-xy tới sát mang rồi' }], doneText: '🔴 Máu đỏ ôm ô-xy chạy đi rồi!',
            onDone: [...mang('big', 8, 0.45), ...OX.map((k) => ['size', k, 0.05, 300]), ['delay', 320, ['sfx', 'bubble', 0.7]], ...OX.map((k) => ['delay', 340, ['hide', k]]), ...HM.flatMap((k, i) => [['delay', 260, ['size', k, 1, 260, 0.05]], ['delay', 560, ['path', k, duongM(M[i]), 1700, { face: false }]], ['delay', 2250, ['size', k, 0.05, 380]], ['delay', 2680, ['hide', k]]])] } },
        { voice: 'com', speaker: 'Cốm', text: 'Giờ mình xem bạn ấy lớn lên cạnh một bạn họ hàng! Bé kéo thanh cho hai bạn cùng lớn, rồi tìm xem ai còn giữ mang nhé!',
          focus: HAI, do: [...tatHat, ['size', 'big', 0.03, 450, 1], ['delay', 470, ['hide', 'big']], ...song('axl', 6, 0.4), ...M.map((m) => ['size', `ho/mang${m}`, 1, 0]), ['size', 'ho/vay', 1, 0], ['put', 'ho', DOC[0], [4, -30, 0], 0], ['turn', 'ho', [0, 0, 0], 0], ['delay', 380, ['show', 'doc']], ['delay', 400, ['size', 'axl', 0.55, 500, 0.05]], ['delay', 400, ['size', 'ho', 0.55, 500, 0.05]], ['delay', 420, ['sfx', 'pop', 0.7]]],
          interactive: { type: 'slider', hint: '🌱 Kéo cho hai bạn cùng lớn', from: '👶', to: '🧑', focus: HAI, drive: [['size', 'axl', 1, 0.55], ['size', 'ho', 0.92, 0.55], ...mangHo(0.02, 1), ['path', 'ho', [DOC[0], DOC[0], DOC[0], DOC[1], DOC[2], DOC[3]], null, { face: false }], ['turn', 'ho', [0, 0, 14], [0, 0, 0]]], steps: [{ at: 0.45, hint: '👀 Mang của một bạn đang nhỏ lại' }, { at: 0.6, do: chan('ho', 16, 0.8) }], goal: 0.95, doneText: '🪶 Axolotl lớn rồi vẫn còn mang!', onDone: [['flap', 'ho/vaiA', 'y', 0, 1], ['flap', 'ho/vaiB', 'y', 0, 1], ['flap', 'ho/hongA', 'y', 0, 1], ['flap', 'ho/hongB', 'y', 0, 1], ['sfx', 'ding']] } },
        { voice: 'vuonnoi', speaker: 'Cô Vườn Nổi', text: 'Bạn họ hàng mất mang, bò lên bờ. Còn axolotl gần như bạn nào cũng ở lại dưới nước, giữ mang, vây và dáng thơ ấu cả đời.',
          focus: { ...HAI, target: [C + 0.95, 0.88, -1.2], dist: 3.9 }, do: [['show', 'doc'], ['hide', 'big'], ['size', 'axl', 1, 0], ['size', 'ho', 0.92, 0], ...M.map((m) => ['size', `ho/mang${m}`, 0.02, 0]), ['size', 'ho/vay', [0.02, 0.02, 1], 0], ['put', 'ho', DOC[3], [4, -30, 0], 0], ['turn', 'ho', [0, 0, 14], 0], ...song('axl', 6, 0.4), ['walk', 'vuonnoi', [C + 2.75, 0.0], [C + 2.2, 3], 1.2], ['walk', 'com', [C + 3.45, 0.3], [C + 2.4, 3], 1.3], ['delay', 1000, ['pose', 'vuonnoi', 'pointAt', [C + 2.0, 1.6], true]], ['delay', 1500, ['turn', 'axl/dau', [0, 12, 5], 900]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Bạn ấy còn mọc lại được chân nữa! Chỗ này lành rồi nè. Bé kéo từng ngày, xem ở bạn axolotl còn nhỏ thì chân mới lớn ra sao!',
          focus: TAY, do: [['size', 'axl', 0.03, 350, 1], ['size', 'ho', 0.03, 350, 0.92], ['delay', 360, ['hide', 'axl']], ['delay', 360, ['hide', 'ho']], ['delay', 360, ['hide', 'doc']], ['size', 'big/tay', 0.004, 0], ['size', 'big/ngon', 0.05, 0], ['size', 'big/mam', 0.45, 0], ['delay', 380, ['size', 'big', 1, 600, 0.05]], ['delay', 500, ['show', 'thuoc']], ['turn', 'big/dau', [0, -10, 0], 700], ['walk', 'doozie', [C - 1.75, 0.45], [C - 1.2, 3], 1.2]],
          interactive: { type: 'slider', hint: '📅 Kéo ốc sên qua từng ngày', from: '0️⃣', to: '📅', focus: TAY, drive: [['move', 'thuoc/oc', [1.67, 0, 0], [0, 0, 0]]], helpMs: 4600,
            steps: [{ at: 0.10, hint: '🌱 Một chiếc mầm tròn nhú ra', do: [['size', 'big/mam', 1, 700, 0.45], ['sfx', 'pop', 0.5]] }, { at: 0.38, hint: '🛶 Dài ra như mái chèo nhỏ', do: [['size', 'big/tay', 0.74, 800, 0.05], ['size', 'big/mam', 0.62, 800, 1], ['sfx', 'pop', 0.6]] }, { at: 0.66, hint: '✋ Ngón tay tách ra kìa', do: [['size', 'big/tay', 0.88, 700, 0.74], ['size', 'big/ngon', 0.6, 700, 0.05], ['size', 'big/mam', 0.4, 700, 0.62], ['sfx', 'pop', 0.7]] }, { at: 0.93, do: [['size', 'big/tay', 1, 600, 0.88], ['size', 'big/ngon', 1, 600, 0.6], ['size', 'big/mam', 0.004, 600, 0.4]] }], goal: 0.95, doneText: '✋ Chừng 45 ngày: đủ bốn ngón!', onDone: [['delay', 700, ['flap', 'big/vaiA', 'y', 14, 0.9]], ['delay', 700, ['sfx', 'ding']], ['delay', 2900, ['flap', 'big/vaiA', 'y', 0, 1]]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Hóa ra không phải đồ trang sức, mà là sáu chiếc mang để thở! Đính chính, đính chính! Nước ơi, đưa tớ về Bảng Tin mau!',
          focus: { target: [C - 0.70, 0.78, -0.7], yaw: 0, pitch: 8, dist: 4.5, fov: 41, up: 0.05 },
          do: [['hide', 'thuoc'], ['size', 'big', 1, 0], ...tayDu, ['turn', 'big/dau', [0, 0, 0], 500], ['walk', 'vet', [C - 1.62, 0.45], [C - 1.3, 4], 1.5], ['walk', 'doozie', [C - 2.35, 0.3], [C - 1.6, 3], 1.4], ['delay', 700, ['xu', 1200]], ['delay', 2300, ['loa', 2400, [C - 1.3, 4]]], ['delay', 2600, ['pose', 'doozie', 'clap', [C - 1.0, 3]]], ['delay', 2800, ['pose', 'cunkl', 'clap', [C - 2.3, 3]]]] },
      ] },
    { id: 's4', title: 'Đính chính bên bến hoa', zone: 'a', light: 'golden',
      camera: { target: [A + 1.35, 1.16, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 1.6, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.55, z: 0.2, yaw: 10 }, doozie: { x: A + 1.75, z: 0.35, yaw: 12 }, com: { x: A + 1.0, z: 0.35, yaw: 20 }, cunkl: { x: A + 0.2, z: 0.45, yaw: 22 }, vuonnoi: { x: A - 0.6, z: 0.1, yaw: 25 } },
      setup: [...song('h1', 6, 0.4), ...song('h2', 6, 0.4), ...chan('h2', 10, 0.35), ['bob', 'h2', [0.05, 0.03, 0], 0.15]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tớ còn lỡ vẽ cả cái gương với cái nơ nữa chứ! Bé cầm khăn chùi sạch bảng giúp tớ nha!',
          do: [['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true], ['delay', 800, ['pose', 'doozie', 'cheer', [A + 2.0, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Bản tin mới đây rồi!', onDone: [['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Đọc tới đâu tớ gật tới đó, tới khúc này thì lắc. Bé chạm vào khúc sai rồi chọn điều mình mới khám phá nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['delay', 400, ['pose', 'doozie', 'wave', [A + 2.1, 3], true]]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Axolotl có', 'sáu nhánh lông vũ', 'để làm điệu'], wrongPart: 2, options: ['để thở dưới nước', 'để bay lên trời'], answer: 0, wrong: '🤔 Nhớ lại lúc hạt ô-xy chui vào nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'vuonnoi', speaker: 'Cô Vườn Nổi', text: 'Bạn axolotl nâu ngoài kênh còn ít lắm. Các cô chú đang giữ luống cói lọc nước và làm rào lưới chắn cá lạ cho bạn ấy.',
          focus: { target: [A + 0.05, 0.88, -0.7], yaw: 0, pitch: 6, dist: 3.2, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [A - 2.0, 0.5], [A - 0.8, 3], 1.7], ['walk', 'vuonnoi', [A + 0.52, -0.2], [A + 0.4, 3], 1.5], ['walk', 'com', [A + 1.2, 0.2], [A + 0.9, 3], 1.4], ['delay', 1500, ['pose', 'vuonnoi', 'pointAt', [A + 0.1, 1.2], true]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Con kênh, con rạch gần nhà mình cũng là nhà của nhiều bạn nhỏ. Rửa bát xong còn dầu mỡ, xà phòng, bé sẽ làm sao?',
          focus: { target: [A + 0.75, 0.86, -0.4], yaw: 0, pitch: 6, dist: 3.9, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [A - 0.18, 0.5], [A + 0.3, 4], 1.6], ['walk', 'com', [A + 1.25, 0.3], [A + 0.9, 3], 1.2], ['delay', 1200, ['pose', 'cunkl', 'wave', [A + 0.4, 4], true]]],
          interactive: { type: 'pick', hint: '🏞️ Dầu mỡ, xà phòng thừa thì sao?', options: ['Nhờ người lớn xử lý đúng chỗ', 'Đổ xuống kênh cho nhanh'], answer: 0, wrong: '🤔 Dưới kênh có bạn đang thở bằng mang đó!', doneText: '💧 Kênh sạch, mang thở khỏe!', onDone: [['pose', 'cunkl', 'cheer', [A + 0.4, 4]], ['pose', 'com', 'cheer', [A + 1.2, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Thẻ Siêu Lạ số hai mươi tư nằm giữa bó hoa vạn thọ. Bé giải hai câu đố để nhận thẻ nhé!',
          focus: { target: [A + 0.9, 1.0, -0.4], yaw: 0, pitch: 6, dist: 4.9, fov: 41 }, do: [['pose', 'doozie', 'cheer', [A + 1.6, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Sáu "chiếc lông vũ" bên má axolotl để làm gì?', options: ['Để làm điệu', 'Để bay', 'Để thở dưới nước'], answer: 2, praise: 'Đúng rồi! Đó là mang, lấy ô-xy từ nước.', hint: 'Nhớ mấy hạt ô-xy màu xanh nhé!' },
            { q: 'Axolotl ngoài thiên nhiên thường màu gì?', options: ['Nâu sẫm, lấm tấm', 'Hồng rực', 'Xanh lá cây'], answer: 0, praise: 'Chính xác! Màu nâu lẫn vào bùn đáy kênh.', hint: 'Bạn hồng là bạn trong bể nuôi đấy!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ hai mươi tư đây rồi! Ủa, bên sông có ai nhảy cầu cắm đầu xuống mà nước chẳng bắn lên tí nào? Lên xe xem liền!',
          do: [['walk', 'vet', [A + 2.42, 0.62], [A + 2.2, 4], 1.6], ['delay', 1300, ['loa', 3000, [A + 2.2, 4]]], ['delay', 3600, ['pose', 'com', 'gasp', [A + 0.9, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
