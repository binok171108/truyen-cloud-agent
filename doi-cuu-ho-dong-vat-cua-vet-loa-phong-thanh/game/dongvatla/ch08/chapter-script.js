// Chương 8 · Cá nóc phồng tròn như quả bóng (ngậm từng ngụm nước đẩy xuống dạ dày co giãn, không có xương sườn cản, vẫn thở bằng mang). Nguồn: facts/ch08.md
// Ba khu trên một lối đi: a nhà chồi trên phá nước lợ, có ô nước trong (x -12,5) · b dưới tán rễ đước (x 0) · c chiếc nong tre xanh khổng lồ (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A + 3.25, 0.76, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const AO = { target: [A - 0.92, -0.10, -0.80], yaw: 0, pitch: 40, dist: 2.25, fov: 40, up: 0.03 };                 // nhìn xuống ô nước trong
// cá khổng lồ: chỗ đứng, độ nghiêng, và điểm (x,y,z) trên mình cá đổi ra ngoài đời
const T = { at: [C - 0.08, 0.08, -1.75], s: 8.2, rx: 8, ry: -14 }, rad = Math.PI / 180;
const W3 = ([x, y, z], d = [0, 0, 0]) => { const s = T.s, a = T.rx * rad, b = T.ry * rad, X = x * s, Y = y * s * Math.cos(a) - z * s * Math.sin(a), Z = y * s * Math.sin(a) + z * s * Math.cos(a); return [X * Math.cos(b) + Z * Math.sin(b), Y, -X * Math.sin(b) + Z * Math.cos(b)].map((v, i) => +(v + T.at[i] + d[i]).toFixed(3)); };
const TO = { target: [C + 0.02, 1.13, -1.6], yaw: 0, pitch: 7, dist: 3.0, fov: 41, up: 0.02 };
const CAT = { target: [C + 0.12, 1.12, -1.55], yaw: 0, pitch: 6, dist: 2.6, fov: 41, up: 0.02 };
const RE = { target: [B + 0.1, 0.56, -1.15], yaw: 0, pitch: 7, dist: 3.0, fov: 40, up: 0.03 };
const GAN = { target: [B + 0.27, 0.50, -1.1], yaw: 0, pitch: 7, dist: 1.95, fov: 40, up: 0.03 };
// cá phồng: khớp bụng nở ra, hai vây bên và nắp mang dạt theo; dạ dày (chỉ ở mô hình có ô cửa) đầy nước
const NO = [['size', 'bung', [1.3, 2, 2], 1], ...[['A', 1], ['B', -1]].flatMap(([k, s]) => [['move', 'vay' + k, [0.010, -0.0126, s * 0.042], [0, 0, 0]], ['move', 'mang' + k, [0.0096, -0.0064, s * 0.0256], [0, 0, 0]], ['move', `mang${k}0`, [0.0096, -0.0064, s * 0.0256], [0, 0, 0]]])];
const DAY = [['size', 'daday', [1.3, 1.96, 1.95], [0.6, 0.5, 0.5]], ['move', 'daday', [0, -0.0265, 0.006], [0, 0, 0]]];
const mix = (a, b, t) => Array.isArray(a) ? a.map((v, i) => v + ((Array.isArray(b) ? b[i] : b) - v) * t) : Array.isArray(b) ? b.map((v) => a + (v - a) * t) : a + (b - a) * t;
const phong = (k, t, ms = 0, cat = false, tu = 1 - t) => [...NO, ...(cat ? DAY : [])].map(([c, n, to, from]) => [c, `${k}/${n}`, mix(from, to, t), ms, mix(from, to, tu)]);       // đưa cá tới mức phồng t (0 xẹp, 1 tròn)
const keo = (k, cat = false, nguoc = false) => [...NO, ...(cat ? DAY : [])].map(([c, n, to, from]) => nguoc ? [c, `${k}/${n}`, from, to] : [c, `${k}/${n}`, to, from]);
const ngam = (k, t0, g = -20, ms = 150) => [['delay', t0, ['turn', `${k}/ham`, [0, 0, g], ms]], ['delay', t0 + ms + 60, ['turn', `${k}/ham`, [0, 0, 0], ms, [0, 0, g]]]];   // một ngụm
const song = (k) => [['flap', `${k}/vayA`, 'y', 20, 2.1], ['flap', `${k}/vayB`, 'y', -20, 2.1, 0.1], ['flap', `${k}/duoi1`, 'y', 8, 0.55], ['flap', `${k}/duoi2`, 'y', 13, 0.55, 0.8], ['flap', `${k}/lung`, 'x', 13, 1.5], ['flap', `${k}/hamon`, 'x', 13, 1.5, 0.5], ['flap', `${k}/matA`, 'y', 15, 0.19], ['flap', `${k}/matB`, 'y', 15, 0.14, 0.4]];
const tho = (k, a = 11, hz = 0.8) => [['flap', `${k}/mangA`, 'y', a, hz], ['flap', `${k}/mangB`, 'y', -a, hz]];
const NAP = [B + 0.55, 0.40, -2.0], GIUA = [B + 0.22, 0.24, -1.42];                 // chỗ cá nấp · chỗ cá bơi ra
const VO = [-0.28, 0.10, 0.48, 0.86].map((x) => [B + x, 0.225, -0.75]);
const dem = (i) => ({ at: { at: `vo${i + 1}`, d: [0, 0.05, 0] }, size: 74, do: [['size', `vo${i + 1}`, 1.65, 160], ['delay', 200, ['size', `vo${i + 1}`, 1.35, 260, 1.65]], ['glow', `vo${i + 1}`, 0.5, 200], ['sfx', 'ding', 0.4], ['turn', 'ca/mangA', [0, 34, 0], 260], ['delay', 340, ['turn', 'ca/mangA', [0, 0, 0], 320, [0, 34, 0]]], ['emit', 'bubbles', { at: 'ca/mangA', d: [-0.05, 0.05, 0.1] }, { n: 4 }], ...ngam('ca', 0, -9, 200)] });
export const CHAPTER_SCRIPT = {
  n: 8, id: 'dongvatla-ch08', v: 2, icon: '🐡', title: 'Cá nóc phồng tròn như quả bóng',
  lesson: 'Cá nóc sợ thì ngậm từng ngụm nước vào dạ dày, phồng to gấp ba, bốn lần. Thấy bạn đang sợ, mình lùi lại và chờ nhé!',
  cast: [['dichoi', 'Dì Chồi Phá', 1.14]],
  props: {
    cao: { zone: 'a', model: 'canoc', scale: 2.1, at: [A - 1.42, -0.49, -1.02], rot: [0, -20, 0] },
    canha: { zone: 'a', model: 'canhkho', scale: 1.5, at: [A - 0.85, 3.2, -1.2], hidden: true },
    ca: { zone: 'b', model: 'canoc', scale: 2.7, at: NAP, rot: [0, -12, 0] },
    canhb: { zone: 'b', model: 'canhkho', scale: 1.9, at: [B + 1.2, 3.6, -1.9], hidden: true },
    cua: { zone: 'b', scale: 1.7, at: [B - 1.35, 0, -0.98], rot: [0, 14, 0] },
    tom: { zone: 'b', scale: 1.7, at: [B + 1.66, 0.24, -1.35], rot: [0, 200, 0] },
    ...Object.fromEntries(VO.map((p, i) => [`vo${i + 1}`, { zone: 'b', at: p, scale: 1.35, rot: [-12, 0, 0] }])),
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    big: { zone: 'c', model: 'canoc', scale: T.s, at: T.at, rot: [T.rx, T.ry, 0], hidden: true },
    cat: { zone: 'c', model: 'canoccat', scale: T.s, at: T.at, rot: [T.rx, T.ry, 0], hidden: true },
    vongmieng: { zone: 'c', scale: T.s, at: T.at, rot: [T.rx, T.ry, 0], hidden: true },
    giot: { zone: 'c', scale: 4.6, at: W3([0.168, 0.138, 0.012]), hidden: true },
  },
  // nước lợ: xanh rêu, nắng lọt xuống ấm hơn biển rạn
  moods: { morning: { glow: 0.95 }, golden: { glow: 0.95 }, bien: { tint: [0.96, 1.0, 0.96], sun: '#fff8dc', ambient: [0.14, 0.20, 0.22], clear: [0.46, 0.76, 0.80], fog: '#80bccc', fs: 9, fe: 46, rays: 0.62, sky: ['#f8fce4', '#c8eee0', '#94d4d8', '#78bccc', '#74b8c8'] } },
  flocks: [{ model: 'chim', at: [A + 1, 5.0, -14], r: [9, 0.6, 2], n: 5, v: 0.7, s: 1.4, kind: 'fly' }, { model: 'ca2', at: [B - 1.4, 1.75, -3.4], r: [2.6, 0.2, 0.4], n: 12, v: 0.4, s: 0.9 }, { model: 'ca1', at: [B + 4.6, 1.5, -3.9], r: [2.4, 0.3, 0.4], n: 8, v: 0.4, s: 0.9, ph: 2 }, { model: 'ca2', at: [C - 3.9, 1.7, -3.7], r: [1.6, 0.25, 0.3], n: 9, v: 0.4, s: 0.9, ph: 1 }, { model: 'ca1', at: [C + 4.4, 2.0, -3.7], r: [1.8, 0.3, 0.3], n: 9, v: 0.4, s: 0.9, ph: 3 }],
  dress: [],
  butterflies: [['Vang', -17.2, 0.95, -0.3, 0.55, 0.9], ['Hong', -7.4, 1.0, -0.4, 0.5, 0.9]],
  scenes: [
    { id: 's1', title: 'Ô nước dưới sàn nhà chồi', zone: 'a', light: 'morning',
      camera: { target: [A + 0.25, 1.10, -0.5], yaw: 0, pitch: 7, dist: 6.3, fov: 41 }, close: { target: [A + 0.6, 0.88, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { dichoi: { x: A + 0.05, z: -0.72, yaw: 5 }, com: { x: A + 0.75, z: 0.1, yaw: -10 }, doozie: { x: A + 1.45, z: 0.25, yaw: -18 }, vet: { x: A + 2.15, z: 0.15, yaw: -10 }, cunkl: { x: A + 2.85, z: 0.5, yaw: -22 } },
      setup: [...song('cao'), ...tho('cao'), ['bob', 'cao', [0.05, 0.015, 0.02], 0.25]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Xe Tin Nóng bập bềnh trên một phá nước lợ, nơi nước sông gặp nước biển, cạnh rừng đước xanh rì. Dì Chồi Phá giữ rừng ra đón.',
          do: [['pose', 'dichoi', 'wave', [A + 0.3, 3]], ['delay', 1300, ['pose', 'com', 'wave', [A + 0.6, 3]]], ['delay', 1900, ['pose', 'cunkl', 'wave', [A + 2.4, 3]]], ['delay', 2400, ['bay', 1400]]] },
        { voice: 'dichoi', speaker: 'Dì Chồi Phá', text: 'Chào mấy đứa! Nhà chồi của dì đứng trên cọc, giữa sàn có ô nước trong veo. Nhìn xuống xem ai đang bơi lững lờ nào!',
          focus: { target: [A - 0.55, 0.62, -0.7], yaw: 0, pitch: 13, dist: 3.3, fov: 41, up: 0.04 },
          do: [['pose', 'dichoi', 'wave', [A + 0.3, 3], true], ['delay', 2000, ['pose', 'dichoi', 'pointAt', [A - 0.5, 0.6], true]], ['walk', 'doozie', [A + 1.6, -0.15], [A + 0.8, 1.6], 1.2], ['walk', 'com', [A + 0.72, -0.35], [A - 0.1, 1.4], 1.4]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Bõm! Cành khô rơi xuống nước! Ơ kìa, bạn cá thon thon ban nãy bỗng tròn vo như quả bóng rồi!',
          focus: AO,
          do: [['walk', 'doozie', [A + 0.0, -0.15], [A - 0.7, 1.1], 1.9], ['walk', 'dichoi', [A + 0.72, -0.95], [A - 0.2, 0.9], 1.4], ['walk', 'com', [A + 1.35, -0.15], [A + 0.2, 1.4], 1.5], ['delay', 250, ['path', 'canha', [[A - 0.70, 2.6, -0.95], [A - 0.72, 1.2, -0.92], [A - 0.68, -0.06, -0.70]], 700, { face: false }]], ['delay', 940, ['sfx', 'splash', 0.8]], ['delay', 940, ['emit', 'splash', [A - 0.82, 0.0, -0.75], { n: 18 }]], ...[1300, 1700, 2100, 2500].flatMap((t, i) => [...ngam('cao', t), ['delay', t + 120, ['sfx', 'bubble', 0.5]], ...phong('cao', (i + 1) / 4, 380, false, i / 4).map((c) => ['delay', t + 100, c])]), ['delay', 1500, ['turn', 'cao', [-34, 0, 0], 1300]], ['delay', 1500, ['emit', 'bubbles', { at: 'cao', d: [0.2, 0.3, 0.1] }, { n: 8 }]], ['delay', 1900, ['pose', 'doozie', 'gasp', [A - 0.6, 1.2], true]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Cá nuốt nhầm bóng bay! Lần này tớ xoay ống nhòm đúng đầu rồi nhé, thấy tròn xoe là viết liền!',
          focus: BANG,
          do: [...phong('cao', 1), ['turn', 'cao', [-34, 0, 0], 0], ['walk', 'vet', [A + 2.76, 0.1], [A + 3.0, 3], 2.6], ['walk', 'com', [A + 0.75, 0.15], [A + 1.8, 2], 1.6], ['walk', 'cunkl', [A + 1.6, 0.45], [A + 2.2, 3], 1.8], ['delay', 1500, ['pose', 'vet', 'pointAt', [A + 3.45, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 2.85, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, xoay đúng đầu là giỏi! Nhưng cậu mới ngó có một giây. Quả bóng bay ấy màu gì, dây của nó đâu nào?',
          focus: { target: [A + 2.2, 0.72, -0.2], yaw: 0, pitch: 5, dist: 3.1, fov: 41, up: 0.05 },
          do: [...phong('cao', 0, 2500), ['turn', 'cao', [0, 0, 0], 2500, [-34, 0, 0]], ['walk', 'doozie', [A - 0.7, 0.3], [A + 0.6, 2], 1.6], ['walk', 'cunkl', [A + 1.78, 0.45], [A + 2.0, 4], 1.8], ['walk', 'vet', [A + 2.68, 0.42], [A + 2.5, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'pointAt', [A + 2.4, 2.2], true]], ['delay', 3000, ['xu', 1800]], ['delay', 3100, ['sfx', 'oops']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Dì Chồi Phá biết rõ nhất, mình hỏi dì nha! Dì ơi, tụi cháu lặn xuống dưới gốc đước xem bạn ấy được không ạ?',
          do: [...phong('cao', 0), ['turn', 'cao', [0, 0, 0], 0], ['walk', 'com', [A + 0.85, 0.35], [A + 1.0, 3], 1.5], ['walk', 'dichoi', [A + 1.42, -0.5], [A + 1.2, 3], 1.4], ['walk', 'doozie', [A + 0.05, 0.3], [A + 0.6, 3], 1.4], ['delay', 900, ['pose', 'com', 'cheer', [A + 1.0, 3], true]], ['delay', 2600, ['pose', 'dichoi', 'wave', [A + 1.2, 3]]]] },
      ] },
    { id: 's2', title: 'Xóm nhỏ trong rễ đước', zone: 'b', light: 'bien',
      camera: { target: [B - 0.1, 1.14, -0.5], yaw: 0, pitch: 7, dist: 6.0, fov: 41 }, close: { target: [B - 0.2, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { dichoi: { x: B - 2.4, z: 0.1, yaw: 22 }, vet: { x: B - 3.15, z: 0.35, yaw: 28 }, cunkl: { x: B - 1.6, z: 0.4, yaw: 20 }, com: { x: B + 1.75, z: 0.15, yaw: -25 }, doozie: { x: B + 2.45, z: 0.3, yaw: -30 } },
      setup: [...song('ca'), ...tho('ca'), ['bob', 'ca', [0.02, 0.03, 0], 0.35], ['flap', 'cua/cang', 'z', 16, 0.45], ['flap', 'tom/rauA', 'y', 12, 0.4], ['flap', 'tom/rauB', 'y', 12, 0.33, 0.3], ['flap', 'tom/chan', 'z', 10, 1.4], ['emit', 'bubbles', [B + 2.6, 0.2, -1.8], { loop: true, rate: 2, area: [1.8, 0.1, 0.5] }], ['emit', 'motes', [B, 1.4, -1], { loop: true, rate: 6, area: [3, 1, 1.5] }]],
      beats: [
        { voice: 'dichoi', speaker: 'Dì Chồi Phá', text: 'Rễ đước chống xuống bùn như những đôi cà kheo, cá tôm nhỏ rủ nhau trốn trong này. Mình đứng sau dây, nói khẽ thôi nhé!',
          do: [['pose', 'dichoi', 'wave', [B - 2.0, 3], true], ['delay', 2200, ['pose', 'dichoi', 'pointAt', [B - 1.6, 1.4], true]], ['delay', 1500, ['pose', 'com', 'cheer', [B + 1.5, 3]]], ['delay', 2800, ['pose', 'doozie', 'gasp', [B + 2.0, 2]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Khu này đông hàng xóm lắm. Bé rê ống kính tìm giúp tớ ba bạn: cá nóc, còng gió và tôm!',
          focus: RE, do: [['walk', 'cunkl', [B - 2.95, 0.65], [B - 2.4, 3], 1.6], ['walk', 'vet', [B - 3.7, 0.35], [B - 2.9, 3], 1.6]],
          interactive: { type: 'soi', hint: '🔍 Rê ống kính tìm ba bạn', focus: RE, from: [B - 0.4, 0.95, -1.0], targets: [{ at: { at: 'ca', d: [0.1, 0.39, 0.05] }, label: 'Cá nóc', size: 56 }, { at: { at: 'cua', d: [0.03, 0.14, 0.05] }, label: 'Còng gió' }, { at: { at: 'tom', d: [0, 0.1, 0.05] }, label: 'Tôm' }], doneText: '🎉 Đủ cả ba bạn hàng xóm!', onDone: [['pose', 'cunkl', 'cheer', [B - 2.4, 3]]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Bạn cá nóc bơi ra kìa! Lưng xanh đốm đen, bụng trắng tinh. Vây bên quạt phe phẩy, đuôi bẻ lái, hai mắt tròn xoe đảo qua đảo lại!',
          focus: { ...GAN, target: [B + 0.12, 0.60, -1.3], dist: 1.75 },
          do: [['bob', 'ca'], ['path', 'ca', [NAP, [B + 0.2, 0.36, -1.75], [B - 0.25, 0.27, -1.5], GIUA], 3600, { face: false }], ['delay', 3700, ['bob', 'ca', [0.02, 0.02, 0], 0.35]]] },
        { voice: 'dichoi', speaker: 'Dì Chồi Phá', text: 'Suỵt! Cành cây rơi làm bạn ấy giật mình, ngậm nước lia lịa mà phồng lên. Cả đội lùi lại, đứng im nào.',
          focus: { target: [B - 0.35, 0.76, -0.9], yaw: 0, pitch: 7, dist: 3.0, fov: 41, up: 0.03 },
          do: [['bob', 'ca'], ['put', 'ca', GIUA, [0, -12, 0], 200], ['delay', 200, ['path', 'canhb', [[B + 1.1, 2.6, -1.9], [B + 0.8, 1.7, -1.9], [B + 1.3, 0.9, -2.0], [B + 1.05, 0.10, -2.05]], 2000, { face: false }]], ['delay', 700, ['sfx', 'whoosh', 0.35]], ...[1100, 1550, 2000, 2450, 2900].flatMap((t, i) => [...ngam('ca', t), ['delay', t + 100, ['sfx', 'bubble', 0.5]], ...phong('ca', (i + 1) / 5, 420, false, i / 5).map((c) => ['delay', t + 100, c])]), ['delay', 1000, ['turn', 'ca', [0, -12, 0], 500]], ['walk', 'dichoi', [B - 1.75, 0.0], [B - 1.2, 3], 1.4], ['delay', 1900, ['pose', 'dichoi', 'wave', [B - 1.2, 3], true]], ['walk', 'cunkl', [B - 2.6, 0.75], [B - 1.6, 3], 1.4], ['delay', 900, ['walk', 'com', [B + 1.95, 0.6], [B + 1.2, 3], 1.1]], ['delay', 900, ['walk', 'doozie', [B + 2.7, 0.75], [B + 1.8, 3], 1.1]], ['delay', 2300, ['pose', 'com', 'gasp', [B + 1.3, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Tròn căng thế kia, bạn ấy có thở được không? Bé nhìn nắp mang bên má nhé! Mỗi lần mang hé mở, mình chạm một vỏ sò để đếm.',
          focus: GAN, do: [['put', 'canhb', [B + 1.05, 0.10, -2.05], [0, 0, 0], 0], ['put', 'ca', GIUA, [0, -24, 0], 0], ...phong('ca', 1), ['flap', 'ca/mangA', 'y', 0, 1]],
          interactive: { type: 'tap', hint: '🐚 Mang mở, chạm vỏ sò', focus: GAN, settleMs: 900, targets: [0, 1, 2, 3].map(dem), doneText: '🐡 Phồng mà vẫn thở bằng mang!', onDone: [...tho('ca')] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Vẫn thở đều, mà chẳng thấy sợi dây bóng bay nào! Ơ, cả đội im lặng một lúc lâu là bạn ấy xẹp dần. Vậy trong bụng có gì nhỉ?',
          focus: { target: [B - 0.40, 0.64, -0.6], yaw: 0, pitch: 6, dist: 2.9, fov: 41, up: 0.04 },
          do: [['put', 'ca', GIUA, [0, -24, 0], 0], ...tho('ca'), ...phong('ca', 0, 4200), ['delay', 300, ['turn', 'ca/ham', [0, 0, -16], 300]], ['delay', 400, ['emit', 'bubbles', { at: 'ca/ham', d: [0.1, 0, 0.05] }, { ms: 3200, rate: 7 }]], ['delay', 4000, ['turn', 'ca/ham', [0, 0, 0], 300, [0, 0, -16]]], ['walk', 'vet', [B - 1.35, 0.5], [B - 1.1, 4], 2.4], ['walk', 'cunkl', [B - 2.15, 0.65], [B - 1.4, 4], 1.4], ['delay', 900, ['walk', 'dichoi', [B - 2.75, 0.02], [B - 1.6, 3], 1.4]], ['delay', 1700, ['pose', 'vet', 'gasp', [B - 1.0, 4], true]], ['delay', 3600, ['pose', 'vet', 'inspectGlasses', [B - 0.8, 3]]]] },
      ] },
    { id: 's3', title: 'Ô cửa nhìn vào bụng cá', zone: 'c', light: 'bien',
      camera: { target: [C + 0.0, 1.30, -0.6], yaw: 0, pitch: 7, dist: 6.3, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.2, z: 0.1, yaw: 15 }, doozie: { x: C - 1.4, z: 0.5, yaw: 18 }, cunkl: { x: C + 1.35, z: 0.55, yaw: -22 }, com: { x: C + 2.05, z: 0.3, yaw: -25 }, dichoi: { x: C + 2.75, z: -0.05, yaw: -28 } },
      setup: [...song('big'), ...tho('big'), ...song('cat'), ...tho('cat'), ...['big', 'cat', 'vongmieng'].map((k) => ['bob', k, [0, 0.025, 0], 0.22]), ['emit', 'bubbles', [C - 3.4, 0.2, -2.0], { loop: true, rate: 2, area: [0.6, 0.1, 0.4] }], ['emit', 'bubbles', [C + 3.6, 0.2, -2.0], { loop: true, rate: 2, area: [0.6, 0.1, 0.4] }], ['emit', 'motes', [C, 1.5, -1], { loop: true, rate: 6, area: [3, 1, 1.5] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ ơi, soi giúp tớ cái bụng bí mật ấy! To lên nào, to hơn cả chiếc thuyền thúng luôn!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.8, 2]], ['delay', 900, ['loa', 2400, [C - 1.6, 3]]], ['delay', 2200, ['size', 'big', 1, 1500, 0.05]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3200, ['emit', 'bubbles', { at: 'be', d: [0, 0.4, 0.5] }, { n: 26, area: [1.3, 0.3, 0.2] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 0.9, 2]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 1.4, 2]]], ['delay', 3900, ['pose', 'cunkl', 'gasp', [C + 1.0, 2]]]] },
        { voice: 'dichoi', speaker: 'Dì Chồi Phá', text: 'Đây là mô hình, có ô cửa nhìn vào bụng. Bé chạm theo đường nước đi: vào miệng, qua họng, xuống dạ dày gấp nếp như đàn xếp!',
          focus: CAT, do: [['hide', 'big'], ['show', 'cat'], ['size', 'cat', 1, 0], ...phong('cat', 0, 0, true), ['sfx', 'ding', 0.5], ['emit', 'sparkle', W3([0, 0.13, 0.06]), { n: 14 }], ['show', 'giot'], ['bob', 'giot', [0, 0.03, 0], 0.7]],
          interactive: { type: 'tap', seq: true, hint: '💧 Miệng, họng, rồi dạ dày', focus: CAT, settleMs: 700, targets: [
            { at: W3([0.128, 0.139, 0.01]), size: 74, do: [['bob', 'giot'], ...ngam('cat', 0, -24, 220), ['sfx', 'sip', 0.8], ['path', 'giot', [W3([0.168, 0.138, 0.012]), W3([0.132, 0.139, 0.022]), W3([0.098, 0.138, 0.046])], 620, { face: false }], ['size', 'giot', 0.62, 500]] },
            { at: W3([0.066, 0.138, 0.045]), size: 74, do: [['path', 'giot', [W3([0.098, 0.138, 0.046]), W3([0.066, 0.1365, 0.048]), W3([0.036, 0.133, 0.044])], 620, { face: false }], ['sfx', 'bubble', 0.7]] },
            { at: W3([-0.004, 0.126, 0.045]), size: 84, do: [['path', 'giot', [W3([0.036, 0.133, 0.044]), W3([0.012, 0.128, 0.042]), W3([-0.002, 0.126, 0.036])], 520, { face: false }], ['delay', 380, ['size', 'giot', 0.05, 300, 0.62]], ['delay', 700, ['hide', 'giot']], ['delay', 420, ['sfx', 'pop', 0.7]], ['delay', 450, ['size', 'cat/daday', [0.96, 0.74, 0.78], 400, [0.6, 0.5, 0.5]]]] }], doneText: '💧 Ngụm nước đầu tiên tới nơi!' } },
        { voice: 'dichoi', speaker: 'Dì Chồi Phá', text: 'Giờ mình làm cái bơm! Bé vuốt lên xuống, mỗi lần một ngụm. Bạn thật ngậm chừng ba mươi lăm ngụm chỉ trong mười bốn giây đấy!',
          focus: CAT, do: [['hide', 'giot'], ['show', 'cat'], ...phong('cat', 0, 0, true)],
          interactive: { type: 'swipe', hint: '💦 Vuốt lên xuống để bơm nước', at: W3([0.02, 0.125, 0.05]), size: 230, need: 1500, focus: CAT, drive: keo('cat', true), during: [...ngam('cat', 0, -24, 130), ['sfx', 'sip', 0.6], ['emit', 'bubbles', W3([0.14, 0.139, 0.01]), { n: 3 }]], duringMs: 420, steps: [{ at: 0.4, hint: '🫧 Nếp gấp mở ra rồi kìa' }, { at: 0.75, hint: '🐡 Sắp tròn rồi, bơm nữa nào' }], doneText: '🐡 Đầy một bụng nước, tròn vo!', onDone: [...phong('cat', 1, 0, true), ['sfx', 'pop', 0.8]] } },
        { voice: 'com', speaker: 'Cốm', text: 'To gấp ba, bốn lần luôn! Chiếc vòng này là miệng của kẻ săn mồi. Bé kéo lại gần xem có nuốt nổi bạn cá không nhé!',
          focus: { ...TO, target: [C + 0.20, 1.12, -1.8], dist: 3.65 }, do: [['hide', 'cat'], ['show', 'big'], ['size', 'big', 1, 0], ...phong('big', 1), ['show', 'vongmieng'], ['turn', 'big', [8, 30, 0], 700], ['turn', 'vongmieng', [8, 30, 0], 0], ['move', 'vongmieng/vong', [0.185, 0, 0], 0], ['delay', 200, ['sfx', 'whoosh', 0.4]]],
          interactive: { type: 'slider', hint: '😮 Kéo cái miệng lại gần', from: '😋', to: '🐡', focus: { ...TO, target: [C + 0.20, 1.12, -1.8], dist: 3.65 }, drive: [['move', 'vongmieng/vong', [0.090, 0, 0], [0.185, 0, 0]]], goal: 0.95, doneText: '🙅 Vướng rồi, không nuốt nổi!', onDone: [['sfx', 'oops'], ['delay', 200, ['turn', 'vongmieng/vong', [10, 0, 0], 160]], ['delay', 380, ['turn', 'vongmieng/vong', [-8, 0, 0], 180, [10, 0, 0]]], ['delay', 580, ['turn', 'vongmieng/vong', [0, 0, 0], 180, [-8, 0, 0]]], ['delay', 1000, ['move', 'vongmieng/vong', [0.19, 0, 0], 900, [0.09, 0, 0]]]] } },
        { voice: 'dichoi', speaker: 'Dì Chồi Phá', text: 'Bụng nở được thế vì bên trong không có xương sườn cản. Nhưng phồng một lần mệt lắm! Bé giữ yên ngón tay, chờ bạn ấy nhả nước ra.',
          focus: CAT, do: [['hide', 'vongmieng'], ['hide', 'big'], ['show', 'cat'], ['size', 'cat', 1, 0], ...phong('cat', 1, 0, true)],
          interactive: { type: 'hold', label: '🤫 Giữ thật yên', hint: '🤫 Giữ yên cho bạn ấy hết sợ', window: [0.62, 0.95], ms: 4200, focus: CAT, drive: [...keo('cat', true, true), ['turn', 'cat/ham', [0, 0, -18], [0, 0, -14]]], during: [['emit', 'bubbles', W3([0.145, 0.137, 0.01]), { n: 4 }], ['sfx', 'bubble', 0.35]], duringMs: 380, early: '🙂 Bạn ấy vẫn còn sợ, chờ thêm chút nhé!', late: '😌 Được rồi, thả tay sớm hơn nhé!', doneText: '😌 Hết sợ rồi, bụng xẹp lại!', onDone: [...phong('cat', 0, 700, true, 0.2), ['delay', 600, ['turn', 'cat/ham', [0, 0, 0], 400, [0, 0, -17]]]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Không phải bóng bay, mà là một bụng nước! Đính chính, đính chính! Tớ nhìn đúng đầu nhưng đoán vội quá, về sửa tin thôi!',
          do: [['hide', 'cat'], ['show', 'big'], ['size', 'big', 1, 0], ['turn', 'big', [0, 0, 0], 0], ...phong('big', 0), ['walk', 'vet', [C - 2.05, 0.5], [C - 1.8, 4], 1.5], ['delay', 700, ['xu', 1200]], ['delay', 2300, ['loa', 2400, [C - 1.8, 4]]], ['delay', 2600, ['pose', 'cunkl', 'clap', [C + 1.0, 3]]], ['delay', 2800, ['pose', 'doozie', 'clap', [C - 1.1, 3]]]] },
      ] },
    { id: 's4', title: 'Bản tin dưới hiên nhà chồi', zone: 'a', light: 'golden',
      camera: { target: [A + 1.5, 1.22, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 1.8, 0.80, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.7, z: 0.15, yaw: 10 }, doozie: { x: A + 1.7, z: 0.3, yaw: 12 }, cunkl: { x: A + 0.95, z: 0.4, yaw: 20 }, com: { x: A + 0.1, z: 0.25, yaw: 22 }, dichoi: { x: A + 2.05, z: -0.75, yaw: 5 } },
      setup: [...song('cao'), ...tho('cao'), ...phong('cao', 0), ['turn', 'cao', [0, 0, 0], 0], ['bob', 'cao', [0.05, 0.015, 0.02], 0.25]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Liếc qua thì giống bóng bay, nhìn lâu mới biết là nước. Bé lau dòng tin nhầm giúp tớ nha!',
          do: [['pose', 'vet', 'pointAt', [A + 3.45, 0.9], true], ['delay', 800, ['pose', 'doozie', 'cheer', [A + 1.9, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin thật hiện ra rồi!', onDone: [['pose', 'vet', 'cheer', [A + 2.75, 4]]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Để tớ đọc lại dòng tít nè. Có một chỗ chưa đúng, bé chạm vào rồi chọn thứ mình thấy trong bụng bạn cá nha!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'doozie', 'wave', [A + 2.0, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Cá nóc phồng to', 'nhờ nuốt', 'bóng bay'], wrongPart: 2, options: ['một quả dưa hấu', 'thật nhiều nước'], answer: 1, wrong: '🤔 Nhớ lại lúc bé làm cái bơm nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'dichoi', speaker: 'Dì Chồi Phá', text: 'Nhớ nhé: cá nóc có độc, nấu chín cũng không hết, nên mình chỉ ngắm, không bắt, không ăn. Còn dì thì ươm thêm đước cho bạn ấy trốn.',
          focus: { target: [A + 0.85, 0.80, -0.6], yaw: 0, pitch: 6, dist: 3.1, fov: 41, up: 0.04 },
          do: [['walk', 'dichoi', [A + 0.98, -0.72], [A + 1.0, 3], 1.4], ['walk', 'cunkl', [A + 1.75, 0.15], [A + 1.2, 3], 1.3], ['walk', 'doozie', [A + 2.35, -0.35], [A + 1.6, 3], 1.4], ['walk', 'com', [A - 0.15, 0.1], [A + 0.5, 3], 1.3], ['walk', 'vet', [A + 3.0, 0.15], [A + 2, 3], 1.3], ['delay', 1300, ['pose', 'dichoi', 'wave', [A + 1.0, 3], true]], ['delay', 3600, ['pose', 'dichoi', 'pointAt', [A + 0.5, 0.6], true]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Bạn cá phồng lên vì sợ đấy. Vậy khi gặp một bạn đang sợ, mình nên làm gì hả bé?',
          do: [['walk', 'cunkl', [A + 1.7, 0.5], [A + 1.6, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A + 1.6, 4], true]]],
          interactive: { type: 'pick', hint: '🤫 Gặp bạn đang sợ thì sao?', options: ['Chạy ùa tới xem', 'Lùi lại, nói khẽ và chờ'], answer: 1, wrong: '🤔 Ùa tới thì bạn ấy càng sợ, chọn lại nhé!', doneText: '🤗 Cho bạn thời gian, bạn sẽ hết sợ!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.6, 4]], ['pose', 'dichoi', 'clap', [A + 1.1, 3]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Mời bé giải hai câu đố, Thẻ Siêu Lạ số tám đang chờ!',
          do: [['pose', 'com', 'cheer', [A + 0.3, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Cá nóc phồng to nhờ đâu?', options: ['Bơm nước vào dạ dày', 'Nuốt bóng bay', 'Ăn thật nhiều cơm'], answer: 0, praise: 'Đúng rồi! Từng ngụm nước, đầy cả dạ dày.', hint: 'Nhớ lúc bé vuốt cho nếp gấp mở ra nhé!' },
            { q: 'Gặp cá nóc đang phồng, mình làm gì?', options: ['Chọc thử một cái', 'Vớt lên cho khô', 'Lùi lại, chờ bạn bình tĩnh'], answer: 2, praise: 'Giỏi quá! Yên lặng thì bạn ấy hết sợ.', hint: 'Nhớ lúc cả đội đứng im sau dây nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ số tám đây! Khoan, ngoài bãi đá có ngôi sao mẻ mất một cánh kìa! Ai làm rơi vậy ta? Lên xe, đi xem ngay!',
          do: [['walk', 'vet', [A + 0.75, 0.62], [A + 0.8, 4], 2.4], ['walk', 'cunkl', [A + 1.6, 0.4], [A + 1.2, 4], 1.4], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1.6, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]], ['delay', 2500, ['pose', 'vet', 'gasp', [A + 0.8, 4], true]], ['delay', 4200, ['loa', 2400, [A + 0.8, 4]]], ['delay', 3300, ['pose', 'com', 'gasp', [A + 0.4, 3]]]] },
      ] },
  ],
};
