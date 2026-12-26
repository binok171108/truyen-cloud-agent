// Chương 18 · Cá hề và hải quỳ (lớp nhầy trên da cá không bấm trúng nút chích; cá làm quen với tua từ từ; hai bạn giúp nhau). Nguồn: facts/ch18.md
// Cả ba khu đều dưới biển: a quảng trường san hô, trạm vườn rạn (x -12,5) · b vườn hải quỳ (x 0) · c nhà hát san hô (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A + 3.1, 0.67, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const HQA = { target: [A - 1.25, 0.84, -1.2], yaw: 0, pitch: 7, dist: 2.75, fov: 41, up: 0.03 };
const VUON = { target: [B + 0.05, 0.88, -1.5], yaw: 0, pitch: 8, dist: 2.75, fov: 40, up: 0.03 };
const GAN = { target: [B - 0.18, 0.97, -1.4], yaw: 0, pitch: 9, dist: 2.4, fov: 40, up: 0.03 };
const TO = { target: [C, 0.92, -1.7], yaw: 0, pitch: 10, dist: 3.3, fov: 41, up: 0.03 };
const TUA = { target: [C - 0.02, 0.80, -1.3], yaw: 0, pitch: 4, dist: 2.3, fov: 41, up: 0.03 };
const CA = { target: [C - 0.40, 0.92, -1.2], yaw: 0, pitch: 4, dist: 2.35, fov: 41, up: 0.02 };
const GHEP = { target: [C, 0.80, -0.9], yaw: 0, pitch: 7, dist: 3.9, fov: 41, up: 0.08 };
// tua hải quỳ đung đưa theo nước: 16 cụm, mỗi cụm gốc và ngọn lệch nhịp
const CUM = [...[1, 2, 3, 4, 5, 6, 7].map((i) => `n${i}`), ...[1, 2, 3, 4, 5].map((i) => `m${i}`), ...[1, 2, 3, 4].map((i) => `t${i}`)];
const dua = (k, a = 7, hz = 0.28) => CUM.flatMap((t, i) => [['flap', `${k}/${t}`, [0.45, 0, 1], a, hz, i * 0.085], ['flap', `${k}/${t}x`, [0.6, 0, 1], a * 2.0, hz, i * 0.085 - 0.16]]);
const boi = (k, a = 9, hz = 0.9) => [['flap', `${k}/duoi1`, 'y', a * 0.6, hz], ['flap', `${k}/duoi2`, 'y', a * 1.7, hz, -0.18], ['flap', `${k}/vayA`, 'y', 22, hz * 1.4], ['flap', `${k}/vayB`, 'y', -22, hz * 1.4, 0.3], ['flap', `${k}/bungA`, 'x', 7, hz * 0.6], ['flap', `${k}/bungB`, 'x', -7, hz * 0.6]];
const boib = (k, hz = 1.0) => [['flap', `${k}/duoi`, 'y', 16, hz], ['flap', `${k}/vayA`, 'y', 24, hz * 1.5], ['flap', `${k}/vayB`, 'y', -24, hz * 1.5]];
const ne = (k, t, g, ms = 500) => [['turn', `${k}/${t}`, g, ms], ['delay', ms + 250, ['turn', `${k}/${t}`, [0, 0, 0], ms + 300]]];   // tua bị cá quệt: ngả ra rồi bật lại
const SOI = [1, 2, 3, 4], soi = (k, ms, from = 1, ds = SOI) => ds.map((i) => ['size', `tual/soi${i}`, [k, 1, 1], ms, [from, 1, 1]]);
// cá mẹ ở nhà: lượn quanh trong đám tua
const NHA_ME = [B + 0.26, 1.02, -1.08], NHA_NHO = [B - 0.98, 0.98, -1.12];
const LUON = [[B + 0.36, 1.03, -1.04], [B + 0.14, 1.05, -1.04], [B, 1.08, -1.14], [B + 0.16, 1.11, -1.24], [B + 0.42, 1.10, -1.24], [B + 0.58, 1.06, -1.14]];
const QUEN = [NHA_NHO, [B - 0.76, 1.02, -1.10], [B - 0.62, 0.96, -1.10], [B - 0.78, 0.98, -1.10], [B - 0.60, 0.92, -1.10], [B - 0.68, 1.04, -1.12], [B - 0.42, 1.06, -1.12], [B - 0.24, 0.92, -1.12]];
const TRONG = QUEN[QUEN.length - 1];
// cảnh 3: cá mô hình và chiếc tua phóng to
const CATO = [C - 0.72, 0.42, -1.2], CHAM = [C - 0.235, 0.42, -1.27], TUAL = [C + 0.46, 0.15, -1.36], SC = 3.0, ST = 4.5;
const NHIN = { zone: 'c', hidden: true };
export const CHAPTER_SCRIPT = {
  n: 18, id: 'dongvatla-ch18', v: 1, icon: '🐠', title: 'Cá hề và hải quỳ, đôi bạn chung nhà',
  lesson: 'Lớp nhầy che chở cá hề giữa đám tua biết chích. Cá đuổi kẻ gặm tua, hải quỳ cho cá chỗ ở: hai bạn giúp nhau.',
  cast: [['sanhomem', 'Cô San Hô Mềm', 1.14]],
  props: {
    hqa: { zone: 'a', model: 'haiquyv', scale: 2.7, at: 'hqa', rot: [8, 30, 0] },
    caa: { zone: 'a', model: 'cahe', scale: 1.15, at: [A - 1.05, 1.24, -1.25], rot: [0, 180, 0] },
    hqb: { zone: 'b', model: 'haiquy', scale: 3.7, at: 'hqb', rot: [12, 0, 0] },
    hqt: { zone: 'b', model: 'haiquyv', scale: 2.9, at: 'hqb2', rot: [10, 60, 0] },
    hqp: { zone: 'b', model: 'haiquyv', scale: 3.1, at: 'hqb3', rot: [10, 200, 0] },
    came: { zone: 'b', model: 'cahe', scale: 1.42, at: NHA_ME, rot: [0, 0, 0] },
    canho: { zone: 'b', model: 'cahe', scale: 0.98, at: NHA_NHO, rot: [0, 0, 0] },
    buom: { zone: 'b', model: 'cabuom', scale: 1.75, at: [B + 2.5, 1.35, -1.25], rot: [0, 180, 0], hidden: true },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    hql: { zone: 'c', model: 'haiquy', scale: 6.4, at: 'be', rot: [14, 0, 0], hidden: true },
    tual: { ...NHIN, model: 'tualon', scale: ST, at: TUAL, rot: [0, 0, 0] },
    ke: { ...NHIN, scale: 1.0, at: [C - 0.72, 0.15, -1.05] },
    bithu: { ...NHIN, scale: 1.0, at: [C - 0.72, 0.79, -1.05] },
    cato: { ...NHIN, model: 'cahe', scale: SC, at: CATO, rot: [0, 0, 0] },
    nhay: { ...NHIN, scale: SC, at: CATO, rot: [0, 0, 0] },
    cag: { ...NHIN, model: 'cahe', scale: 2.3, at: [C - 0.20, 1.10, -0.95], rot: [0, 0, 0] },
    tkduoi: { ...NHIN, scale: 1.0, at: [C - 0.56, 0.33, -0.42], rot: [-10, 0, 0] },
    tknha: { ...NHIN, scale: 1.0, at: [C, 0.33, -0.30], rot: [-10, 0, 0] },
    tkquat: { ...NHIN, scale: 1.0, at: [C + 0.56, 0.33, -0.42], rot: [-10, 0, 0] },
  },
  flocks: [{ model: 'ca2', at: [A + 1, 2.7, -4.6], r: [3.4, 0.3, 0.6], n: 12, v: 0.45, s: 1.1 }, { model: 'ca1', at: [B - 3.2, 2.2, -4.2], r: [2.6, 0.25, 0.5], n: 12, v: 0.5, s: 1.0, ph: 1 }, { model: 'ca2', at: [B + 3.6, 2.5, -4.8], r: [2.6, 0.3, 0.6], n: 10, v: 0.4, s: 1.1, ph: 2 }, { model: 'ca1', at: [C + 0.5, 2.7, -5.2], r: [3.6, 0.25, 0.5], n: 13, v: 0.45, s: 1.0, ph: 3 }],
  dress: [], butterflies: [],
  moods: { biensau: { tint: [0.93, 0.96, 1.0], sun: '#fff2e2', k: 1.08, ambient: [0.17, 0.21, 0.30], exposure: 1.04 }, bienchieu: { tint: [0.95, 0.96, 1.0], sun: '#ffeadc' } },
  scenes: [
    { id: 's1', title: 'Quảng trường san hô', zone: 'a', light: 'bien',
      camera: { target: [A + 0.1, 1.14, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.2, 0.88, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { sanhomem: { x: A + 0.45, z: -0.35, yaw: -8 }, com: { x: A + 1.25, z: 0.15, yaw: -20 }, doozie: { x: A - 0.45, z: 0.15, yaw: 15 }, vet: { x: A + 1.98, z: 0.2, yaw: -15 }, cunkl: { x: A + 2.65, z: 0.4, yaw: -25 } },
      setup: [...dua('hqa'), ...boi('caa'), ['emit', 'bubbles', [A - 5.0, 0.4, -2.6], { loop: true, rate: 3, area: [0.8, 0.1, 0.4] }], ['emit', 'motes', [A, 1.5, -1], { loop: true, rate: 5, area: [3, 1, 1.5] }]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Ùng ục, ùng ục! Xe Tin Nóng lặn xuống một rạn san hô vùng biển ấm. Cô San Hô Mềm, người chăm vườn rạn, ra tận sân đón cả đội.',
          do: [['pose', 'sanhomem', 'wave', [A + 0.3, 3]], ['delay', 1300, ['pose', 'doozie', 'wave', [A - 0.1, 3]]], ['delay', 1900, ['pose', 'com', 'wave', [A + 0.9, 3]]], ['delay', 2300, ['bay', 1300]]] },
        { voice: 'sanhomem', speaker: 'Cô San Hô Mềm', text: 'Chào các cháu! Kia là hải quỳ. Nhìn như bông hoa, nhưng hải quỳ là con vật, họ hàng với sứa. Mấy chiếc tua mềm kia biết chích đấy!',
          focus: { target: [A - 0.85, 0.90, -0.9], yaw: 0, pitch: 6, dist: 3.6, fov: 41, up: 0.05 },
          do: [['walk', 'doozie', [A + 0.40, -0.30], [A - 0.2, 3], 1.4], ['walk', 'com', [A + 1.95, 0.45], [A + 0.9, 3], 1.4], ['walk', 'vet', [A + 2.75, 0.2], [A + 1.6, 3], 1.4], ['walk', 'cunkl', [A + 3.45, 0.55], [A + 2.2, 3], 1.4], ['walk', 'sanhomem', [A - 0.42, -0.45], [A - 0.3, 3], 1.4], ['delay', 1500, ['pose', 'sanhomem', 'pointAt', [A - 1.1, 0.6], true]], ['delay', 3300, ['pose', 'doozie', 'gasp', [A - 0.2, 2.6]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ối, coi chừng! Một bạn cá màu cam, ba vạch trắng, vừa chui tọt vào đám tua biết chích kia kìa!',
          focus: HQA, do: [['walk', 'doozie', [A - 0.28, -0.62], [A - 1.0, 1.6], 1.5], ['walk', 'sanhomem', [A + 0.75, -0.3], [A - 0.4, 2], 1.4], ['path', 'caa', [[A - 1.05, 1.24, -1.25], [A - 0.88, 1.18, -1.05], [A - 1.28, 1.00, -1.08], [A - 1.62, 0.70, -1.14]], 2600, {}], ['delay', 1900, ['turn', 'hqa/n2', [0, 0, 16], 400]], ['delay', 2500, ['pose', 'doozie', 'gasp', [A - 1.0, 1.6], true]], ['delay', 2600, ['emit', 'bubbles', { at: 'hqa', d: [0.2, 0.6, 0.3] }, { n: 8 }]], ['delay', 2700, ['turn', 'hqa/n2', [0, 0, 0], 600]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Để tớ nhìn kỹ đã! Ống nhòm đúng đầu rồi nhé. Ơ, cá nằm im re trong đám tua... Tin nóng đây! Cá hề bị chích rồi!',
          focus: BANG, do: [['put', 'caa', [A - 1.62, 0.70, -1.14], [0, 180, 0], 0], ['walk', 'vet', [A + 2.62, 0.1], [A + 2.6, 3], 2.6], ['walk', 'cunkl', [A + 1.35, 0.35], [A + 2.2, 3], 2.0], ['walk', 'com', [A + 0.45, 0.25], [A + 1.6, 2], 1.8], ['delay', 1200, ['pose', 'vet', 'inspectGlasses', [A + 2.2, 2.6], true]], ['delay', 3300, ['kinh', 've']], ['delay', 4000, ['loa', 2600, [A + 2.7, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Cầm đúng đầu ống nhòm là giỏi hơn hôm trước rồi. Nhưng cậu mới nhìn có một tí. Mình chờ thêm xem bạn ấy có chui ra không?',
          focus: { target: [A + 1.55, 0.98, -0.4], yaw: 0, pitch: 5, dist: 4.3, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [A + 1.72, 0.45], [A + 2.0, 4], 1.6], ['walk', 'vet', [A + 2.55, 0.42], [A + 2.4, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'clap', [A + 2.0, 4], true]], ['delay', 2900, ['pose', 'cunkl', 'pointAt', [A + 1.3, 2.4], true]], ['delay', 3300, ['xu', 1700]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Mà nếu bị chích đau thì bạn ấy phải chạy ra ngay chứ nhỉ? Cô ơi, cô dẫn tụi cháu tới vườn hải quỳ xem kỹ hơn nhé!',
          focus: { target: [A + 0.70, 0.94, -0.4], yaw: 0, pitch: 5, dist: 4.0, fov: 41, up: 0.05 },
          do: [['walk', 'com', [A + 0.55, 0.38], [A + 0.8, 3], 1.5], ['walk', 'sanhomem', [A + 1.2, -0.4], [A + 1.0, 3], 1.4], ['delay', 900, ['pose', 'com', 'cheer', [A + 0.8, 3], true]], ['delay', 2800, ['pose', 'sanhomem', 'wave', [A + 1.0, 3]]]] },
      ] },
    { id: 's2', title: 'Vườn hải quỳ trăm tua', zone: 'b', light: 'bien',
      camera: { target: [B, 1.08, -0.6], yaw: 0, pitch: 7, dist: 6.1, fov: 41 }, close: { target: [B, 0.9, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { sanhomem: { x: B - 1.72, z: 0.1, yaw: 18 }, vet: { x: B - 2.45, z: 0.4, yaw: 28 }, com: { x: B + 1.5, z: 0.2, yaw: -22 }, doozie: { x: B + 2.18, z: 0.35, yaw: -28 }, cunkl: { x: B - 3.12, z: 0.5, yaw: 28 } },
      setup: [...dua('hqb', 6.5), ...dua('hqt', 7, 0.24), ...dua('hqp', 7, 0.26), ...boi('came', 8, 0.8), ...boi('canho', 10, 1.2), ['path', 'came', LUON, 9000, { loop: true, pitch: 0.3 }], ['emit', 'bubbles', [B + 3.4, 0.5, -2.4], { loop: true, rate: 2, area: [1.6, 0.1, 0.4] }], ['emit', 'motes', [B, 1.4, -1], { loop: true, rate: 5, area: [3, 1, 1.5] }]],
      beats: [
        { voice: 'sanhomem', speaker: 'Cô San Hô Mềm', text: 'Tới vườn rồi! Hải quỳ chích được cả tay người, nên mình đứng sau dây phao, nói khẽ, không chạm vào và không giẫm lên san hô nhé.',
          do: [['pose', 'sanhomem', 'wave', [B - 1.4, 3], true], ['delay', 2200, ['pose', 'sanhomem', 'pointAt', [B - 1.1, 1.6], true]], ['delay', 1500, ['pose', 'com', 'cheer', [B + 1.3, 3]]], ['delay', 2900, ['pose', 'doozie', 'gasp', [B + 1.9, 2.4]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Suỵt! Bạn to nhất là cá mẹ, bạn nhỏ kia mới dọn tới. Cả hai quanh một con hải quỳ. Bé rê ống kính tìm giúp tớ nhé!',
          focus: VUON, do: [['walk', 'com', [B + 2.9, 0.35], [B + 2.2, 3], 1.5], ['walk', 'sanhomem', [B - 2.3, 0.0], [B - 1.4, 3], 1.4]],
          interactive: { type: 'soi', hint: '🔍 Rê ống kính tìm ba chỗ', focus: VUON, from: [B + 1.0, 0.62, -1.1], targets: [{ at: 'came/than', label: 'Cá mẹ', size: 54 }, { at: 'canho/than', label: 'Cá nhỏ', size: 50 }, { at: [B, 0.50, -1.15], label: 'Chân bám đá', size: 50 }], doneText: '🎉 Hai bạn cá và một ngôi nhà nhiều tua!', onDone: [['pose', 'com', 'cheer', [B + 2.2, 3]]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Bạn nhỏ đâu có lao vào ngay! Quẹt vây một cái, quẹt bụng một cái, làm quen từ từ thôi. Bé kéo thật chậm để xem cùng tớ nhé!',
          focus: GAN, do: [['put', 'canho', NHA_NHO, [0, 0, 0], 0]],
          interactive: { type: 'slider', hint: '🐢 Kéo thật chậm cho cá làm quen', from: '🐠', to: '🏠', focus: GAN, drive: [['path', 'canho', QUEN, null, { pitch: 0.35 }]],
            steps: [{ at: 0.26, hint: '👋 Quẹt vây một cái', do: ne('hqb', 'n4', [0, 0, 14]) }, { at: 0.54, hint: '😊 Quẹt bụng một cái', do: [...ne('hqb', 'n4', [0, 0, 16]), ...ne('hqb', 'm3', [0, 0, 10])] }, { at: 0.82, hint: '🏠 Quen rồi, chui vào thôi', do: [...ne('hqb', 'n4', [0, 0, 12]), ...ne('hqb', 'n3', [-12, 0, 0]), ['emit', 'bubbles', { at: 'canho', d: [0, 0.2, 0.05] }, { n: 6 }]] }], doneText: '🏠 Quen nhau rồi, vào nhà được rồi!', onDone: [['pose', 'doozie', 'cheer', [B + 1.9, 3]], ['sfx', 'ding', 0.6]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Có bạn cá bướm vàng mon men tới, định gặm tua kìa. Ồ, cá mẹ lao ra đuổi đi liền! Bé hơn mà gan ghê!',
          focus: { target: [B + 0.62, 0.92, -1.35], yaw: 0, pitch: 7, dist: 2.75, fov: 40, up: 0.03 },
          do: [['put', 'canho', TRONG, [0, 0, 0], 0], ...boib('buom'), ['path', 'came'], ['put', 'came', NHA_ME, [0, 0, 0], 300], ['path', 'buom', [[B + 2.5, 1.35, -1.25], [B + 1.9, 1.24, -1.15], [B + 1.42, 1.08, -1.12], [B + 1.24, 1.02, -1.12]], 2600, { pitch: 0.4 }],
            ['delay', 2900, ['path', 'came', [NHA_ME, [B + 0.44, 1.05, -1.04], [B + 0.74, 1.04, -1.02]], 420, { pitch: 0.4 }]], ['delay', 2900, ['sfx', 'whoosh', 0.6]], ['delay', 3150, ['path', 'buom', [[B + 1.24, 1.02, -1.12], [B + 1.36, 1.10, -0.92], [B + 1.9, 1.30, -0.98], [B + 2.7, 1.6, -1.4], [B + 3.6, 1.9, -2.4]], 1900, { pitch: 0.5 }]], ['delay', 5150, ['hide', 'buom']],
            ['delay', 4300, ['path', 'came', [[B + 0.74, 1.02, -1.02], [B + 0.90, 1.04, -1.10], [B + 0.72, 1.06, -1.16], [B + 0.44, 1.05, -1.14], [B + 0.20, 1.02, -1.10]], 1900, { pitch: 0.4 }]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ra ra vào vào mấy lượt mà vẫn tươi rói, bơi nhanh vèo vèo! Vậy là đâu có bị chích. Nhưng sao tua chừa bạn ấy ra nhỉ?',
          focus: { target: [B - 0.75, 0.82, -0.7], yaw: 0, pitch: 6, dist: 3.95, fov: 41, up: 0.05 },
          do: [['hide', 'buom'], ['put', 'came', [B + 0.20, 1.02, -1.10], [0, 180, 0], 0], ['delay', 200, ['path', 'came', LUON, 9000, { loop: true, pitch: 0.3 }]], ['walk', 'vet', [B - 0.95, 0.0], [B - 0.6, 4], 2.2], ['walk', 'cunkl', [B - 1.75, 0.1], [B - 1.2, 4], 1.4], ['walk', 'sanhomem', [B - 2.75, 0.1], [B - 1.6, 3], 1.4], ['delay', 1500, ['pose', 'vet', 'gasp', [B - 0.6, 4], true]], ['delay', 3600, ['pose', 'vet', 'inspectGlasses', [B - 0.3, 3]]]] },
      ] },
    { id: 's3', title: 'Chiếc hũ tí hon trong tua', zone: 'c', light: 'biensau',
      camera: { target: [C, 1.20, -0.8], yaw: 0, pitch: 7, dist: 6.3, fov: 41 }, close: { target: [C, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.42, z: 0.35, yaw: 15 }, doozie: { x: C - 3.12, z: 0.45, yaw: 22 }, cunkl: { x: C + 2.35, z: 0.45, yaw: -22 }, com: { x: C + 3.0, z: 0.25, yaw: -25 }, sanhomem: { x: C + 3.62, z: -0.1, yaw: -28 } },
      setup: [...dua('hql', 6, 0.2), ...boi('cag', 8, 0.8), ['emit', 'bubbles', [C - 3.6, 0.6, -2.6], { loop: true, rate: 2, area: [0.8, 0.1, 0.5] }], ['emit', 'bubbles', [C + 3.6, 0.6, -2.6], { loop: true, rate: 2, area: [0.8, 0.1, 0.5] }], ['emit', 'motes', [C, 1.5, -1], { loop: true, rate: 6, area: [3, 1, 1.5] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Nhờ cậu nhé, Ống Nhòm Soi Kỹ! Hải quỳ thật vẫn ở yên ngoài vườn, đây chỉ là mô hình thôi. Quác, to lên, to lên nào!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.9, 2.6]], ['delay', 900, ['loa', 2400, [C - 1.8, 3]]], ['delay', 2200, ['size', 'hql', 1, 1500, 0.05]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3200, ['emit', 'bubbles', { at: 'be', d: [0, 0.6, 0.6] }, { n: 26, area: [1.3, 0.3, 0.2] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 1.4, 2.6]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 1.9, 2.6]]], ['delay', 3900, ['pose', 'cunkl', 'gasp', [C + 1.5, 2.6]]]] },
        { voice: 'sanhomem', speaker: 'Cô San Hô Mềm', text: 'Miệng hải quỳ ở chính giữa, tua xếp vòng quanh, dưới cùng là chân bám đá. Tua không có xương nên mềm oặt. Bé chạm mô hình cho tua đung đưa nhé!',
          focus: TO, do: [['size', 'hql', 1, 0]],
          interactive: { type: 'tap', hint: '👆 Chạm ba cụm tua', focus: TO, settleMs: 1100, targets: [
            { at: 'hql/n4x', size: 84, do: [['turn', 'hql/n4', [0, 0, 24], 420], ['turn', 'hql/n4x', [0, 0, 34], 520], ['sfx', 'bubble'], ['delay', 640, ['turn', 'hql/n4', [0, 0, 0], 900]], ['delay', 640, ['turn', 'hql/n4x', [0, 0, 0], 1000]]] },
            { at: 'hql/n2x', size: 84, do: [['turn', 'hql/n2', [24, 0, 0], 420], ['turn', 'hql/n2x', [34, 0, 0], 520], ['sfx', 'bubble'], ['delay', 640, ['turn', 'hql/n2', [0, 0, 0], 900]], ['delay', 640, ['turn', 'hql/n2x', [0, 0, 0], 1000]]] },
            { at: 'hql/n7x', size: 84, do: [['turn', 'hql/n7', [0, 0, -24], 420], ['turn', 'hql/n7x', [0, 0, -34], 520], ['sfx', 'bubble'], ['delay', 640, ['turn', 'hql/n7', [0, 0, 0], 900]], ['delay', 640, ['turn', 'hql/n7x', [0, 0, 0], 1000]]] }], doneText: '🌊 Mềm oặt, nước đẩy là đung đưa!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Phóng to một chiếc tua nào! Trong da có những chiếc hũ tí hon, mỗi hũ cuộn một sợi chích. Bé kéo viên bi lạ chạm vào nút xem sao!',
          focus: TUA, do: [['size', 'hql', 0.05, 500], ['delay', 520, ['hide', 'hql']], ['delay', 350, ['size', 'tual', 1, 900, 0.05]], ['delay', 350, ['sfx', 'whoosh', 0.7]], ['show', 'ke'], ['show', 'bithu'], ...soi(1, 0)],
          interactive: { type: 'drag', hint: '🟠 Kéo viên bi chạm vào tua', focus: TUA, settleMs: 1500, items: [{ prop: 'bithu', to: [C + 0.06, 0.83, -1.22], size: 92, do: [['move', 'tual/nut', [0.0035, 0, 0], 100], ['sfx', 'click', 0.7], ['delay', 90, ['put', 'bithu', [C - 0.24, 0.80, -1.16], [0, 0, -50], 420, 0.03]], ...soi(3.1, 200).map((c, i) => ['delay', 90 + i * 60, c]), ['delay', 120, ['sfx', 'pop', 0.9]], ['delay', 200, ['emit', 'bubbles', [C + 0.02, 0.8, -1.2], { n: 10 }]]] }], doneText: '🌀 Bấm trúng nút, sợi cuộn bật ra ngay!' } },
        { voice: 'sanhomem', speaker: 'Cô San Hô Mềm', text: 'Còn da cá hề thì có một lớp nhầy mỏng, trong veo, trơn tuột. Bé vuốt qua vuốt lại để phủ lớp nhầy lên bạn cá mô hình giúp cô!',
          focus: CA, do: [['hide', 'bithu'], ['hide', 'ke'], ...soi(1, 700, 3.1), ['move', 'tual/nut', [0, 0, 0], 300], ['show', 'cato'], ['size', 'cato', 1, 600, 0.1], ['put', 'cato', CATO, [0, 0, 0], 0], ['flap', 'cato/duoi2', 'y', 9, 0.8], ['flap', 'cato/vayA', 'y', 20, 1.1], ['flap', 'cato/vayB', 'y', -20, 1.1, 0.3]],
          interactive: { type: 'swipe', hint: '💧 Vuốt qua lại phủ lớp nhầy', focus: CA, at: [C - 0.66, 0.74, -1.1], size: 230, need: 1500, drive: [['fade', 'nhay', 0.75, 0]], during: [['emit', 'sparkle', [C - 0.66, 0.76, -1.0], { n: 3, area: [0.34, 0.12, 0.05] }]], duringMs: 300, steps: [{ at: 0.5, hint: '✨ Bóng lên rồi, vuốt tiếp nào' }], doneText: '✨ Lớp nhầy mỏng ôm khắp mình cá!', onDone: [['sfx', 'ding', 0.6]] } },
        { voice: 'sanhomem', speaker: 'Cô San Hô Mềm', text: 'Các nhà khoa học nghĩ lớp nhầy ấy rất ít chất đường làm tua chích, nên không bấm trúng nút. Bé đẩy bạn cá lại chạm tua thử xem!',
          focus: TUA, do: [['size', 'cato', 1, 0], ['fade', 'nhay', 0.75, 0], ['put', 'cato', CATO, [0, 0, 0], 0], ['put', 'nhay', CATO, [0, 0, 0], 0], ...soi(1, 0)],
          interactive: { type: 'slider', hint: '🐠 Đẩy cá lại gần tua', from: '🐠', to: '🌿', focus: TUA, drive: [['path', 'cato', [CATO, [C - 0.5, 0.45, -1.23], CHAM], null, { face: false }], ['path', 'nhay', [CATO, [C - 0.5, 0.45, -1.23], CHAM], null, { face: false }]], goal: 0.97, steps: [{ at: 0.6, hint: '🤫 Gần tới rồi, nhìn mấy chiếc hũ nhé' }], doneText: '😴 Chạm rồi mà hũ vẫn nằm yên!', onDone: [['sfx', 'ding', 0.7], ['emit', 'sparkle', [C + 0.05, 0.80, -1.0], { n: 10, area: [0.1, 0.3, 0.05] }], ['emit', 'zzz', [C + 0.62, 1.2, -1.0], { n: 3 }]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Vậy là hai bạn giúp nhau! Cá đuổi kẻ gặm tua, đêm đêm quạt nước mới. Hải quỳ cho cá chỗ trốn. Bé đặt từng thẻ về đúng bạn nha!',
          focus: GHEP, do: [['hide', 'cato'], ['hide', 'nhay'], ['size', 'tual', 0.05, 400], ['delay', 420, ['hide', 'tual']], ['delay', 300, ['size', 'hql', 1, 900, 0.05]], ['delay', 700, ['show', 'cag']], ['delay', 700, ['size', 'cag', 1, 500, 0.1]], ...['tkduoi', 'tknha', 'tkquat'].flatMap((t, i) => [['delay', 900 + i * 150, ['show', t]], ['delay', 900 + i * 150, ['size', t, 1, 350, 0.1]]])],
          interactive: { type: 'drag', hint: '🤝 Ai giúp việc nào?', focus: GHEP, settleMs: 900, items: [{ prop: 'tkduoi', to: [C - 1.82, 0.41, -0.60], rot: [-10, 0, 0], size: 76, do: [['sfx', 'ding', 0.5], ['emit', 'sparkle', 'tkduoi', { n: 6 }]] }, { prop: 'tknha', to: [C + 1.62, 0.41, -0.60], rot: [-10, 0, 0], size: 76, do: [['sfx', 'ding', 0.6], ['emit', 'sparkle', 'tknha', { n: 6 }]] }, { prop: 'tkquat', to: [C - 1.42, 0.41, -0.60], rot: [-10, 0, 0], size: 76, do: [['sfx', 'ding', 0.7], ['emit', 'sparkle', 'tkquat', { n: 6 }]] }], doneText: '🤝 Mỗi bạn một việc, cùng chung một nhà!', onDone: [['emit', 'hearts', { at: 'cag', d: [0.1, 0.5, 0.1] }, { n: 6 }]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Cá nằm im đâu phải vì bị chích, mà vì đang ở nhà! Có lớp nhầy che chở nữa chứ. Đính chính, đính chính! Về sửa bảng thôi cả nhà ơi!',
          focus: { target: [C - 1.10, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.45, fov: 41, up: 0.05 },
          do: [['size', 'hql', 1, 0], ['put', 'tkduoi', [C - 1.82, 0.41, -0.60], [-10, 0, 0], 0], ['put', 'tkquat', [C - 1.42, 0.41, -0.60], [-10, 0, 0], 0], ['put', 'tknha', [C + 1.62, 0.41, -0.60], [-10, 0, 0], 0], ['walk', 'vet', [C - 2.5, 0.3], [C - 2.0, 4], 1.5], ['walk', 'doozie', [C - 3.2, 0.2], [C - 2.4, 4], 1.5], ['delay', 700, ['xu', 1200]], ['delay', 2900, ['loa', 2400, [C - 2.0, 4]]], ['delay', 3000, ['pose', 'cunkl', 'clap', [C + 1.6, 3]]], ['delay', 3200, ['pose', 'doozie', 'clap', [C - 2.4, 4]]]] },
      ] },
    { id: 's4', title: 'Đôi bạn trên bảng tin', zone: 'a', light: 'bienchieu',
      camera: { target: [A + 1.2, 1.20, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 1.6, 0.75, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.55, z: 0.15, yaw: 10 }, doozie: { x: A + 1.55, z: 0.3, yaw: 12 }, cunkl: { x: A + 0.75, z: 0.35, yaw: 20 }, com: { x: A - 0.1, z: 0.2, yaw: 22 }, sanhomem: { x: A + 1.95, z: -0.4, yaw: 5 } },
      setup: [...dua('hqa'), ...boi('caa'), ['path', 'caa', [[A - 1.50, 0.76, -1.10], [A - 1.36, 0.82, -1.18], [A - 1.60, 0.90, -1.32], [A - 1.95, 0.84, -1.26], [A - 1.92, 0.76, -1.12]], 9000, { loop: true, pitch: 0.3 }], ['emit', 'motes', [A, 1.5, -1], { loop: true, rate: 5, area: [3, 1, 1.5] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Lần này tớ có nhìn, mà nhìn chưa đủ lâu. Bé lấy miếng bọt biển lau dòng tin nhầm giúp tớ, tớ đứng đây cổ vũ!',
          do: [['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true], ['delay', 800, ['pose', 'doozie', 'cheer', [A + 1.8, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Bản tin kiểm chứng hiện ra rồi!', onDone: [['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Còn sót một chỗ sai trong dòng tít này! Bé chạm vào đó, rồi chọn điều mình vừa thử với bạn cá mô hình nhé!',
          focus: { ...BANG, target: [A + 2.80, 0.70, -0.5], dist: 3.0 }, do: [['kinh', 'ro'], ['walk', 'sanhomem', [A + 0.35, -0.4], [A + 1.6, 3], 1.6], ['walk', 'com', [A + 1.85, 0.12], [A + 2.2, 4], 1.8], ['walk', 'doozie', [A + 0.1, 0.35], [A + 1.6, 3], 1.6], ['delay', 1700, ['pose', 'com', 'wave', [A + 2.2, 4], true]]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Cá hề nằm giữa tua', 'vì', 'bị chích đau'], wrongPart: 2, options: ['có nhầy che chở', 'thích trốn học'], answer: 0, wrong: '🤔 Nhớ lúc bé vuốt mình cá nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'sanhomem', speaker: 'Cô San Hô Mềm', text: 'Nhiều người thích quá nên bắt cá hề đi bán, rạn vắng dần. Ở Nha Trang, các nhà khoa học đã nuôi cho cá hề đẻ được, khỏi phải bắt ngoài biển.',
          focus: { target: [A + 0.60, 0.94, -0.4], yaw: 0, pitch: 5, dist: 4.1, fov: 41, up: 0.05 },
          do: [['walk', 'sanhomem', [A + 0.62, -0.35], [A + 0.8, 3], 1.6], ['walk', 'com', [A + 1.45, 0.05], [A + 1.0, 3], 1.5], ['walk', 'cunkl', [A - 0.15, 0.25], [A + 0.3, 3], 1.5], ['walk', 'doozie', [A + 2.15, 0.25], [A + 1.6, 3], 1.4], ['delay', 1500, ['pose', 'sanhomem', 'wave', [A + 1.1, 3], true]], ['delay', 4300, ['pose', 'com', 'cheer', [A + 0.6, 3]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Nhà của bạn ấy là hải quỳ và rạn san hô, không phải cái bình thủy tinh. Vậy thích cá hề quá thì mình làm gì hả bé?',
          focus: { target: [A + 0.70, 1.04, -0.5], yaw: 0, pitch: 6, dist: 4.8, fov: 41, up: 0.04 },
          do: [['walk', 'cunkl', [A - 0.1, 0.35], [A + 0.2, 4], 1.5], ['delay', 1200, ['pose', 'cunkl', 'pointAt', [A - 0.6, 2.2], true]]],
          interactive: { type: 'pick', hint: '💛 Thích cá hề thì làm gì?', options: ['Bắt về nuôi trong bình', 'Ngắm bạn ấy ở rạn'], answer: 1, wrong: '🤔 Bạn ấy nhớ nhà đó, chọn lại nhé!', doneText: '🐠 Ngắm thôi, để hai bạn ở bên nhau!', onDone: [['pose', 'cunkl', 'cheer', [A + 0.2, 4]], ['pose', 'sanhomem', 'clap', [A + 1.1, 3]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Thẻ Siêu Lạ số mười tám đang lấp lánh chờ bé. Trả lời đúng hai câu đố là thẻ về tay ngay!',
          focus: { target: [A + 1.1, 1.24, -0.5], yaw: 0, pitch: 6, dist: 5.6, fov: 41, up: 0.03 },
          do: [['pose', 'com', 'cheer', [A + 0.6, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Cái gì che chở cá hề giữa đám tua?', options: ['Lớp nhầy trên da', 'Áo giáp cứng', 'Ba vạch trắng'], answer: 0, praise: 'Đúng rồi! Lớp nhầy mỏng mà lợi hại ghê.', hint: 'Nhớ lúc bé vuốt mình cá mô hình nhé!' },
            { q: 'Cá hề giúp hải quỳ việc gì?', options: ['Hát ru hải quỳ ngủ', 'Cõng hải quỳ đi chơi', 'Đuổi cá hay gặm tua'], answer: 2, praise: 'Chính xác! Cá mẹ đuổi liền cho bạn.', hint: 'Nhớ bạn cá bướm vàng bơi tới nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ số mười tám đây! Khoan, có người nhắn tớ: bên nước Úc có bạn nhảy tưng tưng, mà không bước lùi được? Lên xe, đi xem tận nơi!',
          focus: { target: [A + 0.62, 0.94, -0.4], yaw: 0, pitch: 5, dist: 4.2, fov: 41, up: 0.05 },
          do: [['walk', 'vet', [A + 0.62, 0.42], [A + 0.7, 4], 2.4], ['walk', 'sanhomem', [A + 0.95, -0.45], [A + 0.9, 3], 1.4], ['delay', 1000, ['emit', 'confetti', { at: 'gia', d: [-1.4, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]], ['delay', 2400, ['pose', 'vet', 'gasp', [A + 0.8, 4], true]], ['delay', 4300, ['loa', 2200, [A + 0.8, 4]]], ['delay', 4600, ['pose', 'com', 'cheer', [A + 0.6, 3]]]] },
      ] },
  ],
};
