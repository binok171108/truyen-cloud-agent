// Chương 24 · Dưa muối chua giòn nhờ đâu? (muối, nén chìm và vi khuẩn lành). Nguồn: facts/ch24.md
// Ba khu trên một lối đi: a sân gạch nhà bà Tư Vại (x -12,5) · b ruộng cải bác Chín (x 0) · c cổng vại dưa khổng lồ (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const chong = (x, y, z) => ({ at: 'chong', d: [x, y, z] }), thu = (x, y, z) => ({ at: 'banthu', d: [x, y, z] }), to = (x, y, z) => ({ at: 'vaida', d: [x, y, z] });
const HOFF = ['nuocv', 'nuocd', 'matv', 'matd', 'lao', 'lav', 'lan', 'vi', 'bot', 'moc'], HGL = ['vo', 'mat', 'matv', 'matd'];
// bảy tàu cải trên nong: lúc đầu chụm một đống, vuốt thì dàn đều và ráo bớt nước
const LA = [0, 1, 2, 3, 4, 5, 6].map((k) => { const a = (k * 360 / 7 + 12) * Math.PI / 180, c = Math.cos(a), s = Math.sin(a); return { n: `nong/l${k}`, dong: [-0.10 * c, 0.02 + 0.022 * k, -0.10 * s], dan: [0.155 * c, 0, 0.155 * s] }; });
// vỉ nén ép lá xuống dưới mặt nước (hũ một và hũ ba)
const NEN = (ms) => ['hu1', 'hu3'].flatMap((h) => [['show', `${h}/vi`], ['move', `${h}/vi`, [0, -0.030, 0], ms, [0, 0.10, 0]], ...['la', 'lao', 'lav'].map((n) => ['size', `${h}/${n}`, [1, 0.70, 1], n === 'la' ? ms : 0]), ...['lao', 'lav'].map((n) => ['hide', `${h}/${n}`])]);
const HOM1 = [['hide', 'hu1/la'], ['show', 'hu1/lao'], ['show', 'hu1/bot'], ['hide', 'hu2/la'], ['show', 'hu2/lao'], ['show', 'hu2/bot'], ['hide', 'hu3/nuoc'], ['hide', 'hu3/mat'], ['show', 'hu3/nuocd'], ['show', 'hu3/matd']];
const HOM2 = [['hide', 'hu1/lao'], ['show', 'hu1/lav'], ['hide', 'hu1/nuoc'], ['hide', 'hu1/mat'], ['show', 'hu1/nuocv'], ['show', 'hu1/matv'], ['hide', 'hu3/la'], ['show', 'hu3/lan'], ['show', 'hu2/moc'], ['size', 'hu2/moc', 1, 500, 0.1]];
// mô hình khổng lồ: các trạng thái để cảnh nào cũng đúng
const MUOI = [[-0.50, 0.10, 0.22], [-0.16, 0.10, 0.56], [0.42, 0.10, 0.44]];
const NGAP = (ms) => ['la', 'lao', 'lav'].map((n) => ['move', `vaito/${n}`, [0, -0.33, 0], ms]).concat([['move', 'vaito/vi', [0, -0.33, 0], ms]]);
const LANHX = [-0.42, 0.04, 0.46];
const AN = (k) => [['turn', `lanh/q${k}`, [0, 0, 16], 160], ['delay', 200, ['turn', `lanh/q${k}`, [0, 0, 0], 260, [0, 0, 16]]], ['move', `duong/d${k}`, [0, -0.17, 0.14], 420], ['delay', 380, ['size', `duong/d${k}`, 0.02, 260]], ['delay', 660, ['hide', `duong/d${k}`]], ['delay', 720, ['show', `chua/g${k}`]], ['delay', 720, ['size', `chua/g${k}`, 1, 420, 0.05]], ['delay', 700, ['emit', 'bubbles', to(LANHX[k], 0.62, 0.30), { n: 9, area: [0.08, 0.05, 0.04] }]],
  ['delay', 900, ['show', 'vaito/nenv']], ['delay', 900, ['size', 'vaito/nenv', [1, (k + 1) / 3, 1], 700, [1, Math.max(0.02, k / 3), 1]]]];
export const CHAPTER_SCRIPT = {
  n: 24, id: 'bephoahoc-ch24', v: 2, icon: '🥬', title: 'Dưa muối chua giòn nhờ đâu?',
  lesson: 'Muối và nước ngập giúp vi khuẩn lành làm dưa chua. Chờ chua hẳn, vàng đều, người lớn xem rồi mới gắp bằng đũa sạch nhé!',
  cast: [['batuvai', 'Bà Tư Vại', 1.12], ['bacchin', 'Bác Chín Cải', 1.16]],
  props: {
    vai: { zone: 'a', at: chong(-0.56, 0, 0.02), off: ['nuocv', 'chin', 'bot'] },
    vitre: { zone: 'a', at: chong(-0.05, 0, 0.10), hidden: true }, dia: { zone: 'a', at: chong(0.40, 0, 0.06), hidden: true }, duadua: { zone: 'a', at: chong(0.80, 0, 0.12), rot: [0, 68, 0], hidden: true },
    dua1: { zone: 'a', at: chong(-0.60, 0.440, 0.06), rot: [0, 20, 0], hidden: true }, dua2: { zone: 'a', at: chong(-0.52, 0.452, 0.02), rot: [0, 100, 0], hidden: true }, dua3: { zone: 'a', at: chong(-0.57, 0.466, 0.05), rot: [0, -40, 0], hidden: true },
    mamcom: { zone: 'a', at: chong(0.20, 0, 0.02), hidden: true }, khoai: { zone: 'a', at: [A + 0.90, 0.015, 0.30], scale: 1.3, hidden: true },
    nong: { zone: 'b', at: 'nong', rot: [20, 0, 0] },
    hu1: { zone: 'b', model: 'hu', scale: 1.45, at: thu(-0.66, 0, -0.04), off: HOFF, glass: HGL }, hu2: { zone: 'b', model: 'hu', scale: 1.45, at: thu(0, 0, -0.04), off: HOFF, glass: HGL }, hu3: { zone: 'b', model: 'hu', scale: 1.45, at: thu(0.66, 0, -0.04), off: HOFF, glass: HGL },
    m1: { zone: 'b', model: 'thiadu', scale: 1.2, at: thu(-0.71, 0, 0.23) }, m2: { zone: 'b', model: 'thiadu', scale: 1.2, at: thu(-0.05, 0, 0.23) }, m3: { zone: 'b', model: 'thianhat', scale: 1.2, at: thu(0.61, 0, 0.23) },
    lich: { zone: 'b', at: thu(-0.33, 0, -0.24), scale: 0.95 },
    vaito: { zone: 'c', at: 'vaida', hidden: true, off: ['nenv', 'matv', 'kinhv', 'lao', 'lav', 'khi'], glass: ['mat', 'matv', 'kinhn', 'kinhv'] },
    lanh: { zone: 'c', at: 'vaida', hidden: true, off: ['q3', 'q4', 'q5'] }, xau: { zone: 'c', at: 'vaida', hidden: true }, duong: { zone: 'c', at: 'vaida', hidden: true, off: ['d0', 'd1', 'd2'] }, chua: { zone: 'c', at: 'vaida', hidden: true, off: ['g0', 'g1', 'g2'] },
    muoi1: { zone: 'c', at: to(-0.50, 0, 1.06), rot: [0, -8, 0], hidden: true }, muoi2: { zone: 'c', at: to(0, 0, 1.16), hidden: true }, muoi3: { zone: 'c', at: to(0.50, 0, 1.06), rot: [0, 8, 0], hidden: true },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['duongXi', -15.89, 1.23, -37, 0.92], ['camTuCau', -9.8, 1.25, 29, 0.99], ['duongXi', -3.24, 1.35, 24, 0.95], ['camTuCau', 3.33, 1.2, 7, 0.98], ['chauHoa', -4.04, -1.36, 8, 1], ['meo', 4.66, -2.44, -24, 0.99], ['duongXi', -4.86, -2.32, 8, 1.15], ['camTuCau', -5.23, -0.93, -36, 1.03], ['duongXi', -4.05, -0.36, 7, 1.11], ['camTuCau', 9.34, 1.39, 18, 0.95], ['chauHoa', 15.06, 1.28, 27, 0.96], ['meo', 8.03, -0.52, 21, 1.09], ['camTuCau', 17.51, -2.13, 23, 1.12], ['chauHoa', 16.48, -0.36, 12, 1.09], ['duongXi', 17.59, -0.4, 5, 1.14]],
  butterflies: [['Vang', -13.57, 0.91, -0.16, 0.55, 0.9], ['Hong', -10.74, 1.09, -0.22, 0.55, 0.9], ['Hong', -3.7, 1.1, -0.9, 0.55, 0.7], ['Vang', 3.7, 1.2, -0.5, 0.55, 0.9], ['Vang', 9.6, 1.1, -0.6, 0.55, 0.9], ['Xanh', 15.3, 1.2, -0.7, 0.55, 0.9]],
  scenes: [
    { id: 's1', title: 'Chiếc vại kêu lục bục', zone: 'a', light: 'morning',
      camera: { target: [A + 0.35, 1.08, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 0.1, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.3, fov: 41 },
      startActors: { noi: { x: A - 0.95, z: -0.2, yaw: 25 }, com: { x: A - 1.75, z: 0.05, yaw: 40 }, batuvai: { x: A + 0.95, z: -1.36, yaw: -10 }, doozie: { x: A + 2.05, z: -0.35, yaw: -35 }, cunbo: { x: A + 1.95, z: 0.4, yaw: -30 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Sân nhà bà Tư Vại có cả hàng chum vại bụng tròn vo. Nồi Lốc Cốc vừa ghé chơi đã tưởng gặp toàn anh em họ nhà mình!',
          do: [['delay', 700, ['pose', 'noi', 'wave', [A - 0.4, 3], true]], ['delay', 1500, ['rattle', 1200]], ['delay', 2600, ['pose', 'com', 'wave', [A - 1, 3]]], ['delay', 3200, ['pose', 'batuvai', 'wave', [A + 0.9, 3]]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Suỵt! Anh vại này kêu lục bục, lục bục như đang đói bụng. Bé gõ nhẹ vào vại ba cái, xem bên trong có gì nhé!',
          focus: { target: [A + 0.12, 0.72, -0.6], yaw: 0, pitch: 13, dist: 3.0, fov: 41 }, do: [['pose', 'noi', 'pointAt', [A - 0.3, 0.8], true], ['delay', 1500, ['turn', 'vai', [0, 0, 2.5], 120]], ['delay', 1650, ['turn', 'vai', [0, 0, 0], 160, [0, 0, 2.5]]]],
          interactive: { type: 'tap', hint: '🫙 Gõ vào vại ba cái', settleMs: 1900, doneText: '🫧 Bên trong sủi bọt li ti!',
            targets: [{ at: { at: 'vai', d: [0, 0.27, 0.2] }, times: 3, size: 130, each: [['turn', 'vai', [0, 0, 3], 80], ['delay', 95, ['turn', 'vai', [0, 0, 0], 160, [0, 0, 3]]], ['emit', 'notes', { at: 'vai', d: [0, 0.62, 0.1] }, { n: 2 }]],
              do: [['delay', 250, ['move', 'vai/nap', [0, 0.24, 0], 350]], ['delay', 620, ['move', 'vai/nap', [0.60, -0.50, -0.02], 520, [0, 0.24, 0]]], ['delay', 700, ['show', 'vai/bot']], ['delay', 720, ['size', 'vai/bot', 1, 500, 0.2]], ['delay', 900, ['emit', 'bubbles', { at: 'vai', d: [0, 0.46, 0] }, { ms: 1600, rate: 12, area: [0.13, 0.01, 0.13] }]]] }] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Ối, nước sủi bọt, lại thoảng mùi là lạ! Dưa hỏng mất rồi. Để tớ khiêng đi đổ giúp bà nhé! Hây da... sao mà nặng thế!',
          do: [['move', 'vai/nap', [0.60, -0.50, -0.02], 0], ['show', 'vai/bot'], ['walk', 'noi', [A - 0.62, -0.02], [A - 0.1, 0.9], 1.4], ['delay', 1300, ['pose', 'noi', 'bendPull', [A - 0.1, 0.7], true]], ['delay', 2600, ['turn', 'vai', [0, 0, 2.5], 200]], ['delay', 2900, ['turn', 'vai', [0, 0, 0], 260, [0, 0, 2.5]]], ['delay', 3000, ['rattle', 1200]], ['delay', 3600, ['pose', 'noi', 'gasp', [A - 0.4, 3], true]], ['pose', 'doozie', 'gasp', [A + 1.4, 1.4]], ['pose', 'com', 'gasp', [A - 1.2, 2]]] },
        { voice: 'batuvai', speaker: 'Bà Tư Vại', text: 'Ấy, khoan đổ! Dưa bà mới muối mấy hôm, chưa hỏng đâu. Nhưng cũng chưa ăn được: dưa còn non, bụng mình chưa thích.',
          focus: { target: [A + 0.35, 0.82, -0.8], yaw: 0, pitch: 7, dist: 3.8, fov: 41, up: 0.05 }, do: [['pose', 'batuvai', 'wave', [A + 0.8, 3], true], ['delay', 2600, ['pose', 'batuvai', 'pointAt', [A + 0.5, 0.6], true]], ['walk', 'noi', [A - 0.95, 0.05], [A - 0.2, 1.4], 1.4]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Chưa hỏng mà sao thoảng mùi chua nhỉ? A, tớ biết rồi! Có quả chanh trốn trong vại, lén vắt nước chua ra đấy!',
          do: [['walk', 'com', [A - 0.80, 0.34], [A - 1.4, 2], 1.7], ['walk', 'noi', [A - 1.62, -0.05], [A - 1.8, 2], 1.6], ['delay', 1300, ['pose', 'noi', 'pointAt', [A - 2.2, 0.9], true]], ['delay', 1500, ['kinh', 've']]], focus: { target: [A - 2.35, 0.80, -0.5], yaw: 0, pitch: 5, dist: 3.4, fov: 41, up: 0.04 } },
        { voice: 'com', speaker: 'Cốm', text: 'Bà đâu có bỏ chanh! Đoán thì phải thử mới biết. Mình sang ruộng xin cải của bác Chín, rồi muối ba hũ xem hũ nào ngon nhé!',
          do: [['kinh', 've'], ['walk', 'com', [A - 0.15, 0.30], [A - 0.1, 3], 1.6], ['delay', 900, ['pose', 'com', 'cheer', [A, 3], true]], ['walk', 'noi', [A - 1.25, 0.0], [A - 0.8, 3], 1.4, 'clap'], ['pose', 'doozie', 'cheer', [A + 1.6, 3]], ['pose', 'cunbo', 'cheer', [A + 1.6, 3]]] },
      ] },
    { id: 's2', title: 'Ba hũ cải thử', zone: 'b', light: 'day',
      camera: { target: [B + 0.35, 1.05, -0.5], yaw: 0, pitch: 7, dist: 6.0, fov: 41 }, close: { target: [B + 0.2, 0.86, -0.6], yaw: 0, pitch: 7, dist: 4.4, fov: 41 },
      startActors: { bacchin: { x: B + 0.17, z: -1.66, yaw: 0 }, com: { x: B - 2.36, z: -0.45, yaw: 35 }, noi: { x: B + 0.55, z: 0.05, yaw: 20 }, doozie: { x: B + 2.66, z: -0.9, yaw: -30 }, cunbo: { x: B - 1.55, z: 0.4, yaw: 30 } },
      setup: LA.map((l) => ['move', l.n, l.dong, 0]),
      beats: [
        { voice: 'bacchin', speaker: 'Bác Chín Cải', text: 'Chào các cháu! Cải bẹ bác vừa cắt, rửa sạch rồi đây. Muốn dưa giòn thì trước hết cho cải tắm nắng nhẹ đã.',
          do: [['pose', 'bacchin', 'wave', [B + 0.2, 3], true], ['delay', 2600, ['pose', 'bacchin', 'pointAt', [B + 0.7, 0.4], true]], ['delay', 1500, ['pose', 'com', 'wave', [B - 1.5, 2]]], ['delay', 1900, ['pose', 'noi', 'cheer', [B, 3]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Cải đang chụm một đống. Bé vuốt qua lại để rải đều ra nong nhé. Nắng làm cải ráo bớt nước, lúc muối sẽ giòn hơn.',
          focus: { target: [B + 1.92, 0.62, -0.95], yaw: 0, pitch: 20, dist: 2.6, fov: 41 }, do: [['pose', 'doozie', 'pointAt', [B + 2.2, 0.2], true], ['walk', 'noi', [B + 0.72, -0.35], [B + 1.2, 1.4], 1.4, 'cheer']],
          interactive: { type: 'swipe', hint: '☀️ Vuốt qua lại để rải cải', at: { at: 'nong', d: [0, 0.05, 0] }, size: 240, need: 1100,
            drive: [...LA.map((l) => ['move', l.n, l.dan, l.dong]), ...LA.map((l) => ['size', l.n, [1, 0.62, 1], 1])], steps: [{ at: 0.6, do: [['emit', 'light', { at: 'nong', d: [0, 0.3, 0] }, { n: 10, area: [0.4, 0.05, 0.25] }]] }], doneText: '🌞 Cải trải đều, ráo nước rồi!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Ba hũ cùng cải, cùng nước, để cùng chỗ mát. Hũ một, hũ hai đủ muối, hũ ba chỉ một nhúm. Riêng hũ hai không nén nhé!',
          focus: { target: [B - 1.05, 0.76, -1.15], yaw: 0, pitch: 13, dist: 3.0, fov: 41 },
          do: [...LA.map((l) => ['move', l.n, l.dan, 0]), ...LA.map((l) => ['size', l.n, [1, 0.62, 1], 0]), ['pose', 'bacchin', 'clap', [B, 3]], ['delay', 500, ['pose', 'com', 'pointAt', [B - 1.7, 1.5], true]], ['walk', 'cunbo', [B - 3.1, 0.45], [B - 2, 2], 1.6], ['walk', 'noi', [B + 0.40, 0.1], [B - 0.2, 1.8], 1.4], ['walk', 'doozie', [B + 1.25, 0.25], [B + 0.6, 2], 1.6]],
          interactive: { type: 'drag', hint: '🧂 Kéo từng thìa muối vào hũ', settleMs: 900, doneText: '🎋 Bác Chín đặt vỉ nén vào hũ một, hũ ba!',
            items: [['m1', 'hu1'], ['m2', 'hu2'], ['m3', 'hu3']].map(([m, h], k) => ({ prop: m, to: { at: h, d: [0.02, 0.60, 0.04] }, size: 66, goalSize: 70, do: [['turn', m, [0, 0, 62], 320], ['delay', 180, ['hide', `${m}/hat`]], ['delay', 150, ['emit', 'sparkle', { at: h, d: [-0.02, 0.46, 0.06] }, { n: k === 2 ? 3 : 12, area: [0.05, 0.05, 0.03] }]], ['delay', 850, ['hide', m]]] })),
            onDone: NEN(700) } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Giờ thì chờ thôi. Vài hôm hũ sủi bọt, khoảng một tuần hoặc hơn mới chua vàng. Bé kéo cho ngày trôi qua nhé!',
          focus: { target: [B - 1.05, 0.76, -1.15], yaw: 0, pitch: 9, dist: 2.9, fov: 41 }, do: [['hide', 'm1'], ['hide', 'm2'], ['hide', 'm3'], ...NEN(0), ['face', 'com', [B - 1.2, 1]], ['delay', 700, ['pose', 'com', 'inspectGlasses', [B - 1.7, 1.5]]]],
          interactive: { type: 'slider', from: '🌱', to: '📅', hint: '📅 Kéo cho mấy ngày trôi qua', drive: [['turn', 'lich/kim', [0, 0, -345], [0, 0, 0]]], steps: [{ at: 0.35, do: HOM1, hint: '🫧 Vài hôm: sủi bọt li ti' }, { at: 0.75, do: HOM2, hint: '📅 Hơn một tuần rồi!' }], onDone: [['emit', 'sparkle', { at: 'hu1', d: [0, 0.52, 0] }, { n: 12 }]], doneText: '👀 Ba hũ khác hẳn nhau!' } },
        { voice: 'bacchin', speaker: 'Bác Chín Cải', text: 'Hũ hai lá nhô lên nên mọc mốc, hũ ba nhạt quá nên nhớt: không nếm, bỏ hết! Hũ một vàng ươm, thơm chua. Chẳng có quả chanh nào!',
          focus: { target: [B - 0.95, 0.80, -1.1], yaw: 0, pitch: 7, dist: 2.95, fov: 41 }, do: [...HOM1, ...HOM2, ['pose', 'bacchin', 'pointAt', [B - 0.2, 0.4], true], ['pose', 'com', 'gasp', [B - 1.9, 2]], ['pose', 'noi', 'gasp', [B + 0.2, 3]], ['delay', 3800, ['pose', 'bacchin', 'cheer', [B, 3], true]], ['delay', 1500, ['emit', 'sparkle', { at: 'hu1', d: [0, 0.52, 0] }, { n: 10 }]]] },
      ] },
    { id: 's3', title: 'Bên trong chiếc vại', zone: 'c', light: 'cloudy',
      camera: { target: [C, 1.12, -0.6], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [C, 0.95, -1.0], yaw: 0, pitch: 8, dist: 4.4, fov: 41 },
      startActors: { noi: { x: C - 0.9, z: 0.35, yaw: 0 }, com: { x: C - 1.95, z: -0.2, yaw: 35 }, doozie: { x: C - 2.65, z: 0.15, yaw: 40 }, batuvai: { x: C + 1.8, z: -0.6, yaw: -25 }, cunbo: { x: C + 1.5, z: 0.45, yaw: -25 } },
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Không có chanh thì ai làm chua nhỉ? Để tớ phóng to chiếc vại lên xem. Lốc cốc, lốc cốc, to lên nào!',
          do: [['pose', 'noi', 'cheer', [C - 0.8, 3], true], ['rattle', 1300], ['delay', 1300, ['lid', 1, 350]], ['delay', 1400, ['emit', 'steam', 'noi/top', { ms: 2600, rate: 26 }]], ['delay', 1700, ['emit', 'steam', to(0, 0.4, 0.3), { ms: 1600, rate: 34, area: [0.8, 0.2, 0.4] }]],
            ...['vaito', 'lanh', 'xau'].flatMap((p) => [['size', p, 0.05, 0], ['hide', p], ['delay', 2100, ['show', p]], ['delay', 2150, ['size', p, 1, 1100, 0.05]]]), ...['muoi1', 'muoi2', 'muoi3'].flatMap((p, k) => [['delay', 3400 + k * 160, ['show', p]], ['delay', 3410 + k * 160, ['size', p, 1, 420, 0.05]]]),
            ['delay', 3500, ['fx', to(0, 1.3, 0.5)]], ['delay', 3500, ['pose', 'com', 'gasp', [C - 1.2, 1]]], ['delay', 3500, ['pose', 'doozie', 'gasp', [C - 1.6, 1.2]]], ['delay', 4400, ['lid', 0, 500]]] },
        { voice: 'batuvai', speaker: 'Bà Tư Vại', text: 'Trong vại đông lắm! Que xanh ngọc là vi khuẩn lành. Cục tím gai gai là bọn làm hỏng dưa. Ngoài đời chúng bé tí, mắt không thấy.',
          focus: { target: [C + 0.1, 0.94, -1.1], yaw: 0, pitch: 8, dist: 3.9, fov: 41, up: 0.05 }, do: [['walk', 'noi', [C + 2.62, 0.15], [C + 1.4, 2], 2.4], ['walk', 'cunbo', [C - 3.05, 0.5], [C - 1.6, 2], 2.2], ['pose', 'batuvai', 'pointAt', [C + 1.0, 0.5], true], ...[0, 1, 2].flatMap((k) => [['delay', 1800 + k * 200, ['turn', `lanh/q${k}`, [0, 0, 14], 220]], ['delay', 2100 + k * 200, ['turn', `lanh/q${k}`, [0, 0, 0], 260, [0, 0, 14]]]]), ...[0, 1, 2, 3].flatMap((k) => [['delay', 3800 + k * 160, ['turn', `xau/x${k}`, [0, 0, 20], 200]], ['delay', 4060 + k * 160, ['turn', `xau/x${k}`, [0, 0, 0], 260, [0, 0, 20]]]])] },
        { voice: 'com', speaker: 'Cốm', text: 'Bé chạm ba hạt muối để mời vào vại! Muối kéo nước và chút đường trong lá ra. Bọn tím gặp muối thì mệt lử, xẹp dần.',
          focus: { target: [C, 0.84, -1.0], yaw: 0, pitch: 11, dist: 3.45, fov: 41, up: 0.05 }, do: [['walk', 'com', [C - 1.72, -0.35], [C - 0.9, 1.0], 1.4], ['delay', 900, ['pose', 'com', 'pointAt', [C - 0.9, 0.5], true]]],
          interactive: { type: 'tap', hint: '🧂 Chạm từng hạt muối trắng', settleMs: 1500, doneText: '🍬 Lá nhả nước, nhả viên đường hồng!',
            targets: [0, 1, 2].map((k) => ({ at: { at: `muoi${k + 1}`, d: [0, 0.09, 0.05] }, size: 74, do: [['put', `muoi${k + 1}`, to(...MUOI[k]), [0, 0, 0], 800, 0.55], ['delay', 850, ['emit', 'drops', to(LANHX[k], 0.8, 0.0), { n: 12, area: [0.12, 0.1, 0.03] }]], ['delay', 950, ['show', `duong/d${k}`]], ['delay', 950, ['size', `duong/d${k}`, 1, 450, 0.05]], ...(k === 0 ? [0] : k === 1 ? [1, 2] : [3]).map((x) => ['delay', 1000, ['size', `xau/x${x}`, [0.80, 0.55, 0.80], 700]])] })),
            onDone: [['show', 'duong'], ...[0, 1, 2].flatMap((k) => [['put', `muoi${k + 1}`, to(...MUOI[k]), [0, 0, 0], 0], ['show', `duong/d${k}`]]), ...[0, 1, 2, 3].map((x) => ['size', `xau/x${x}`, [0.80, 0.55, 0.80], 0])] } },
        { voice: 'batuvai', speaker: 'Bà Tư Vại', text: 'Chưa xong đâu! Lá nào nhô khỏi nước thì dễ bị mốc. Bé giữ nút để ấn vỉ tre xuống, cho cải chìm hẳn dưới nước muối nhé!',
          focus: { target: [C + 0.1, 0.98, -1.1], yaw: 0, pitch: 11, dist: 3.45, fov: 41 }, do: [['show', 'duong'], ['pose', 'batuvai', 'pointAt', [C + 1.0, 0.6], true], ['pose', 'com', 'clap', [C - 1.2, 3]]],
          interactive: { type: 'hold', label: '👇 Nén', window: [0.7, 0.93], ms: 3000, hint: '🎋 Giữ tới vạch xanh rồi buông', early: '🥬 Lá còn nhô lên, nén thêm chút nữa nhé!', late: '💦 Mạnh quá, nước tràn ra! Làm lại nhé!', lateDo: [['emit', 'drops', to(0, 1.3, 0.6), { n: 16, area: [0.5, 0.05, 0.1] }]],
            drive: ['la', 'vi'].map((n) => ['move', `vaito/${n}`, [0, -0.35, 0], [0, 0, 0]]), during: [['emit', 'bubbles', to(0, 1.12, 0.2), { n: 3, area: [0.45, 0.02, 0.25] }]], duringMs: 220, onDone: [...NGAP(300), ['hide', 'vaito/lao'], ['hide', 'vaito/lav'], ['emit', 'bubbles', to(0, 1.14, 0.2), { ms: 1200, rate: 14, area: [0.5, 0.02, 0.3] }]], doneText: '💧 Cải chìm hẳn, không khí bay ra!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Giờ mời vi khuẩn lành ăn đường! Bé chạm từng bạn que xanh. Ăn xong, các bạn nhả ra giọt chua vàng và bọt khí.',
          focus: { target: [C, 0.86, -1.0], yaw: 0, pitch: 9, dist: 3.45, fov: 41, up: 0.03 }, do: [['show', 'duong'], ['show', 'chua'], ...NGAP(0), ['walk', 'doozie', [C - 1.72, -0.3], [C - 0.8, 2], 1.7], ['walk', 'com', [C - 2.55, -0.55], [C - 1.4, 1.2], 1.7], ['delay', 1300, ['pose', 'doozie', 'pointAt', [C - 0.9, 0.9], true]]],
          interactive: { type: 'tap', seq: true, hint: '🍬 Chạm từng bạn que xanh', settleMs: 3000, doneText: '🎉 Vại chua dần, cải ngả vàng, bọn tím lùi xa!',
            targets: [{ at: to(LANHX[0], 0.42, 0.38), size: 86, do: AN(0) }, { at: to(LANHX[1], 0.40, 0.58), size: 86, do: [...AN(1), ['delay', 1100, ['hide', 'vaito/la']], ['delay', 1100, ['show', 'vaito/lao']]] },
              { at: to(LANHX[2], 0.44, 0.36), size: 86, do: [...AN(2), ['delay', 1300, ['hide', 'vaito/lao']], ['delay', 1300, ['show', 'vaito/lav']], ['delay', 1300, ['hide', 'vaito/mat']], ['delay', 1300, ['hide', 'vaito/kinhn']], ['delay', 1300, ['show', 'vaito/matv']], ['delay', 1300, ['show', 'vaito/kinhv']], ['delay', 1300, ['show', 'vaito/khi']],
                ...[3, 4, 5].flatMap((k) => [['delay', 1000 + k * 120, ['show', `lanh/q${k}`]], ['delay', 1010 + k * 120, ['size', `lanh/q${k}`, 1, 450, 0.05]]]), ...[0, 1, 2, 3].map((x) => ['delay', 1200, ['size', `xau/x${x}`, 0.38, 700, [0.80, 0.55, 0.80]]]), ['delay', 1500, ['emit', 'bubbles', to(0, 1.15, 0.2), { ms: 1600, rate: 16, area: [0.5, 0.02, 0.3] }]]] }],
            onDone: XONG() } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'À, chẳng có quả chanh nào sất! Vi khuẩn lành làm ra vị chua, muối và vỉ nén giúp các bạn ấy thắng. Về sửa hình thôi!',
          focus: { target: [C + 0.55, 0.92, -0.7], yaw: 0, pitch: 7, dist: 4.3, fov: 41, up: 0.05 }, do: [...NGAP(0), ...XONG(), ['walk', 'noi', [C + 1.75, 0.4], [C + 1.3, 3], 2.0], ['walk', 'batuvai', [C + 2.45, -0.4], [C + 1.9, 2], 1.4, 'clap'], ['delay', 1500, ['pose', 'noi', 'cheer', [C + 1.4, 3], true]], ['delay', 900, ['rattle', 1000]], ['pose', 'doozie', 'cheer', [C - 1.4, 3]], ['pose', 'com', 'clap', [C - 2.2, 3]], ['emit', 'bubbles', to(0, 1.15, 0.2), { ms: 3500, rate: 7, area: [0.5, 0.02, 0.3] }]] },
      ] },
    { id: 's4', title: 'Vại dưa đã chua vàng', zone: 'a', light: 'golden',
      camera: { target: [A - 0.2, 1.02, -0.5], yaw: 0, pitch: 6, dist: 5.6, fov: 41 }, close: { target: [A + 0.3, 0.84, -0.5], yaw: 0, pitch: 7, dist: 4.1, fov: 41 },
      startActors: { noi: { x: A - 1.65, z: -0.1, yaw: -20 }, com: { x: A - 3.55, z: -0.15, yaw: 35 }, batuvai: { x: A + 0.95, z: -1.36, yaw: -10 }, doozie: { x: A + 2.05, z: -0.35, yaw: -35 }, cunbo: { x: A + 1.95, z: 0.4, yaw: -30 } },
      setup: [['hide', 'vai/nap'], ['hide', 'vai/bot'], ['hide', 'vai/non'], ['hide', 'vai/nuoc'], ['show', 'vai/chin'], ['show', 'vai/nuocv'], ['show', 'vitre'], ['show', 'dia'], ['show', 'duadua'], ['show', 'dua1'], ['show', 'dua2'], ['show', 'dua3']],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ về sửa đây! Bé lau lớp hơi nước giúp tớ, xem ai mới là đầu bếp làm dưa chua nhé!',
          focus: { target: [A - 2.6, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 }, do: [['pose', 'noi', 'pointAt', [A - 2.2, 0.8], true]],
          interactive: { type: 'erase', doneText: '🥬 Kính sáng rồi, hình đúng hiện ra!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Rõ rồi nhé: muối và nước ngập giúp vi khuẩn lành. Các bạn ấy ăn đường, làm ra vị chua. Càng chua, bọn làm hỏng dưa càng lùi xa.',
          focus: { target: [A - 2.62, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.75, fov: 40, up: 0.05 }, do: [['kinh', 'ro'], ['pose', 'com', 'pointAt', [A - 3.0, 0.8], true], ['pose', 'noi', 'clap', [A - 1.8, 3]]] },
        { voice: 'batuvai', speaker: 'Bà Tư Vại', text: 'Vại này để hơn một tuần, chua hẳn, vàng đều, bà xem kỹ rồi. Bé dùng đũa sạch gắp dưa ra đĩa, rồi đặt vỉ nén lại nhé!',
          focus: { target: [A + 0.25, 0.70, -0.75], yaw: 0, pitch: 21, dist: 2.45, fov: 41 }, do: [['kinh', 'ro'], ['pose', 'batuvai', 'pointAt', [A + 0.6, 0.2], true], ['walk', 'com', [A - 0.95, 0.0], [A - 0.1, 1.2], 2.0], ['walk', 'noi', [A - 1.75, 0.2], [A - 0.8, 2], 1.4]],
          interactive: { type: 'drag', seq: true, hint: '🥢 Gắp dưa ra đĩa, rồi đặt vỉ lại', settleMs: 900,
            items: [{ prop: 'dua1', to: { at: 'dia', d: [-0.07, 0.022, 0.03] }, rot: [0, 30, 0], size: 78 }, { prop: 'dua2', to: { at: 'dia', d: [0.07, 0.026, 0.03] }, rot: [0, -35, 0], size: 78 }, { prop: 'dua3', to: { at: 'dia', d: [0.0, 0.052, 0.0] }, rot: [0, 95, 0], size: 78 }, { prop: 'vitre', to: { at: 'vai', d: [0, 0.450, 0] }, rot: [0, 0, 0], size: 90 }].map((q, k) => k < 3 ? { ...q, do: [['emit', 'sparkle', 'dia', { n: 5 }]] } : { ...q, do: [['emit', 'bubbles', { at: 'vai', d: [0, 0.47, 0] }, { n: 8, area: [0.13, 0.01, 0.13] }]] }),
            onDone: [['pose', 'com', 'clap', [A - 0.6, 3]]], doneText: '🎋 Dưa ra đĩa, phần còn lại vẫn chìm!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Dưa mặn không dành cho tớ, tớ có khoai lang luộc rồi. Mà lần sau muốn lấy dưa trong vại thì dùng gì nhỉ?',
          focus: { target: [A + 0.75, 0.68, -0.3], yaw: 0, pitch: 11, dist: 3.4, fov: 41, up: 0.09 }, do: [...[[-0.07, 0.022, 0.03, 30], [0.07, 0.026, 0.03, -35], [0, 0.052, 0, 95]].map(([x, y, z, r], k) => ['put', `dua${k + 1}`, { at: 'dia', d: [x, y, z] }, [0, r, 0], 0]), ['put', 'vitre', { at: 'vai', d: [0, 0.450, 0] }, [0, 0, 0], 0], ['show', 'khoai'], ['walk', 'cunbo', [A + 1.38, 0.26], [A + 1.2, 3], 1.6], ['delay', 1100, ['pose', 'cunbo', 'cheer', [A + 1.2, 3], true]]],
          interactive: { type: 'pick', hint: '🥢 Lấy dưa trong vại bằng...', options: ['Tay vừa chơi đất', 'Đôi đũa sạch'], answer: 1, wrong: '🤔 Tay bẩn mang theo bọn làm hỏng dưa đấy. Chọn lại nhé!', doneText: '🥢 Đũa sạch, dưa chìm, vại thơm lâu!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Mâm cơm dọn ra. Dưa mặn nên bà xả nước chín, mỗi bạn chỉ một miếng nhỏ. Bé trả lời hai câu hỏi để nhận Thẻ Bí Kíp Dưa Chua nhé!',
          do: [['hide', 'dia'], ['hide', 'dua1'], ['hide', 'dua2'], ['hide', 'dua3'], ['hide', 'duadua'], ['put', 'vitre', { at: 'vai', d: [0, 0.450, 0] }, [0, 0, 0], 0], ['show', 'mamcom'], ['show', 'khoai'], ['emit', 'steam', { at: 'mamcom', d: [-0.1, 0.1, -0.1] }, { ms: 5000, rate: 5 }], ['pose', 'batuvai', 'cheer', [A + 0.9, 4]], ['pose', 'com', 'cheer', [A - 0.8, 4]], ['pose', 'doozie', 'cheer', [A + 1.8, 4]], ['pose', 'noi', 'cheer', [A - 1.5, 4]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Ai làm cho dưa có vị chua?', options: ['Quả chanh trốn trong vại', 'Vi khuẩn lành', 'Hòn đá cuội'], answer: 1, praise: '🎉 Đúng rồi! Các bạn que xanh ăn đường, nhả vị chua!', hint: 'Nhớ các bạn que xanh ăn viên đường hồng nhé!' },
            { q: 'Vì sao phải nén cải chìm dưới nước muối?', options: ['Để vại nặng hơn', 'Để cải ngủ ngon', 'Vì lá nhô lên dễ bị mốc'], answer: 2, praise: '🎉 Giỏi lắm! Lá chìm hẳn thì khó bị mốc!', hint: 'Nhớ hũ thứ hai có lá nổi lên trên nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Hết sợ bọt lục bục rồi nhé! Mà lạ ghê, cùng là bột mì, sao mì sợi dai còn bánh quy lại bở? Hẹn bé chương sau!',
          do: [['show', 'mamcom'], ['show', 'khoai'], ['walk', 'noi', [A - 0.25, 0.30], [A - 0.2, 3], 1.6], ['walk', 'com', [A - 1.15, 0.0], [A - 0.8, 3], 1.4, 'clap'], ['delay', 1100, ['rattle', 1300]], ['delay', 2400, ['pose', 'noi', 'cheer', [A - 0.2, 3], true]], ['pose', 'doozie', 'clap', [A + 1.6, 3]], ['pose', 'cunbo', 'cheer', [A + 1, 3]], ['delay', 1500, ['fx', [A + 0.2, 1.5, 0.2]]], ['delay', 1600, ['emit', 'confetti', [A + 0.3, 1.9, 0.1], { n: 26, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
// trạng thái cuối của mô hình: chua đủ, cải vàng, vi khuẩn lành đông, bọn tím lùi
function XONG() {
  return [['show', 'duong'], ['show', 'chua'], ...[0, 1, 2].flatMap((k) => [['hide', `duong/d${k}`], ['show', `chua/g${k}`], ['size', `chua/g${k}`, 1, 0], ['show', `lanh/q${k + 3}`], ['size', `lanh/q${k + 3}`, 1, 0]]), ['show', 'vaito/nenv'], ['size', 'vaito/nenv', 1, 0], ['hide', 'vaito/la'], ['hide', 'vaito/lao'], ['show', 'vaito/lav'], ['hide', 'vaito/mat'], ['hide', 'vaito/kinhn'], ['show', 'vaito/matv'], ['show', 'vaito/kinhv'], ['show', 'vaito/khi'], ...[0, 1, 2, 3].map((x) => ['size', `xau/x${x}`, 0.38, 0])];
}
