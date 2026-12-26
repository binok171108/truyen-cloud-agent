// Chương 10 · Bơ lắc tay từ kem tươi (giọt béo rách áo, dính vào nhau thành bơ). Nguồn: facts/ch10.md
// Ba khu trên một lối đất: a nhà sữa của cô Mây trên núi (x -12,5) · b kho rơm nhảy múa (x 0) · c thùng đánh bơ khổng lồ bên hồ (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const ban = (x, y, z) => ({ at: 'ban', d: [x, y, z] }), thg = (x, y, z) => ({ at: 'thung', d: [x, y, z] });
const all = (ids, f) => ids.flatMap(f), sau = (ms, list) => list.map((c) => ['delay', ms, c]);
// ── cảnh 2: một nhịp bập bênh, lắc hai hũ y như nhau
const NHIP = [['turn', 'bapbenh/don', [0, 0, 13], 200, [0, 0, -13]], ['delay', 215, ['turn', 'bapbenh/don', [0, 0, -13], 200, [0, 0, 13]]]];
const YEN = ['delay', 460, ['turn', 'bapbenh/don', [0, 0, 0], 350, [0, 0, -13]]];
const XONG2 = [['hide', 'bapbenh/kem1A'], ['hide', 'bapbenh/kem2A'], ['show', 'bapbenh/boA'], ['show', 'bapbenh/botB']];
// ── cảnh 3: chín giọt béo. TAM = tâm ba chùm, GOC = hướng của từng giọt quanh tâm (khớp với src/props.py)
const S0 = [[-.60, .46], [-.16, .42], [-.62, 1.02], [.60, .50], [.22, .60], [.60, 1.08], [-.22, 1.02], [.20, 1.20], [-.18, 1.45]];
const TAM = [[-.40, .66], [.40, .70], [0, 1.20]], GOC = [210, 330, 90, 330, 210, 90, 270, 30, 150], NINE = [0, 1, 2, 3, 4, 5, 6, 7, 8];
const quanh = (i, r) => { const [x, y] = TAM[Math.floor(i / 3)], a = GOC[i] / 57.2958; return [x + r * Math.cos(a) - S0[i][0], y + r * Math.sin(a) - S0[i][1], 0]; };
const NAY = [[.07, .06], [-.08, .05], [.06, -.06], [-.07, .07], [.08, .04], [-.06, -.07], [.07, -.05], [-.08, .05], [.05, -.07]];
const GIA = [['move', 'thung/can', [0, -0.6, 0], 150], ['delay', 160, ['move', 'thung/can', [0, 0, 0], 240, [0, -0.6, 0]]], ['delay', 130, ['emit', 'drops', thg(0, 1.68, 0), { n: 8, area: [0.4, 0.03, 0.2] }]], ['rattle', 260]];
const nay = (k) => all(NINE, (i) => [['move', `kem/b${i + 1}`, [NAY[i][0] * k, NAY[i][1] * k, 0], 200], ['delay', 215, ['move', `kem/b${i + 1}`, [0, 0, 0], 260, [NAY[i][0] * k, NAY[i][1] * k, 0]]]]);
const KHI = ['khi1', 'khi2', 'khi3'], CUM = ['cum1', 'cum2', 'cum3'];
const DINH = [['hide', 'kem'], ...CUM.map((c) => ['show', c])];                       // hết giã: ba chùm béo
const CUC = [['hide', 'kem'], ...CUM.map((c) => ['hide', c]), ['show', 'cucbo'], ['size', 'cucbo', 1, 0]];   // gom xong: một cục bơ
const KINH = { target: [A - 2.35, 0.64, -0.6], yaw: 0, pitch: 5, dist: 3.1, fov: 40, up: 0.05 };
const LAC = { target: [B - 0.55, 0.87, -1.4], yaw: 0, pitch: 9, dist: 2.4, fov: 40 };
const THG = { target: [C - 0.8, 1.2, -1.2], yaw: 0, pitch: 5, dist: 3.6, fov: 41 };

export const CHAPTER_SCRIPT = {
  n: 10, id: 'bephoahoc-ch10', v: 1, icon: '🧈', title: 'Bơ lắc tay từ kem tươi',
  lesson: 'Lắc mạnh kem tươi, giọt béo rách áo, dính vào nhau thành bơ. Bơ ăn chưa hết nhớ cất vào tủ lạnh nhé!',
  cast: [['comay', 'Cô Mây', 1.14]],
  props: {
    tosua: { zone: 'a', scale: 1.2, at: ban(-0.6, 0, 0.02) },
    hukem: { zone: 'a', scale: 1.3, at: ban(0.12, 0, 0.12), off: ['kem2', 'bo'] },
    banhmi: { zone: 'a', scale: 1.25, at: ban(-0.05, 0, 0.09), hidden: true, off: ['bo'] },
    daobo: { zone: 'a', scale: 1.25, at: ban(-0.27, 0.118, 0.1), hidden: true },
    diabo: { zone: 'a', scale: 1.15, at: ban(0.72, 0, 0.0), hidden: true },
    binhsua: { zone: 'a', scale: 1.15, at: ban(-0.82, 0, -0.06), hidden: true },
    banhcun: { zone: 'a', scale: 1.2, at: [A + 0.12, 0.03, 0.05], hidden: true },
    bapbenh: { zone: 'b', scale: 1.3, at: { at: 'banlac', d: [0, 0, 0.04] }, off: ['kem2A', 'boA', 'botB'] },
    thung: { zone: 'c', at: 'thung' },
    kem: { zone: 'c', at: 'thung', hidden: true, off: KHI },
    ...Object.fromEntries(CUM.map((c, k) => [c, { zone: 'c', at: thg(TAM[k][0], TAM[k][1], 0.04), hidden: true }])),
    cucbo: { zone: 'c', at: thg(0, 0.84, 0.12), hidden: true },
    hatsua: { zone: 'c', at: 'hop', hidden: true },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['namDo', -15.89, 1.25, 14, 0.94], ['camTuCau', -8.9, 1.28, 13, 1.01], ['tulip', -15.51, -1.42, 27, 1.03], ['duongXi', -8.25, -0.5, -22, 1.11], ['tho', -8.75, -1.7, 11, 0.94], ['namDo', -16.62, -0.83, 37, 0.92], ['camTuCau', -17.74, -0.43, 31, 0.95], ['tulip', -2.55, 1.3, 6, 1.07], ['duongXi', 2.77, 1.24, -4, 1.13], ['tho', 3.75, -2.28, 17, 1.15], ['namDo', 5.26, -0.97, 12, 1], ['camTuCau', -4.28, -1.35, -36, 1.08], ['tho', -4.17, -2.72, -37, 0.92], ['namDo', -4.94, -0.43, -38, 1.04], ['camTuCau', 8.86, 1.35, -38, 0.98], ['tulip', 15.34, 1.36, 15, 0.95], ['duongXi', 7.36, -2.33, 23, 1.02], ['tho', 7.3, -1.02, 33, 0.96], ['namDo', 17.78, -0.37, -30, 1.12], ['tulip', 8.47, -1.88, 28, 0.95], ['tho', 17.25, -1.21, -3, 0.95]],
  butterflies: [['Vang', -17.0, 0.95, -0.5, 0.45, 0.9], ['Hong', -8.6, 0.95, -0.6, 0.45, 0.8], ['Hong', -4.4, 0.95, -0.6, 0.45, 1], ['Vang', 4.4, 0.95, -0.5, 0.45, 0.8], ['Vang', 7.9, 0.95, -0.5, 0.45, 0.8], ['Xanh', 17.0, 0.95, -0.5, 0.45, 0.9]],
  scenes: [
    { id: 's1', title: 'Hũ kem của cô Mây', zone: 'a', light: 'morning',
      camera: { target: [A - 0.15, 1.1, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.3, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { comay: { x: A + 0.62, z: -1.98, yaw: 5 }, com: { x: A - 0.68, z: -0.3, yaw: 35 }, noi: { x: A + 1.75, z: -0.4, yaw: -20 }, doozie: { x: A + 2.75, z: -0.05, yaw: -35 }, cunbo: { x: A - 1.7, z: 0.2, yaw: 40 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Trên trại bò lưng chừng núi, cô Mây để yên tô sữa. Lớp kem béo nhẹ hơn nên nổi lên trên. Cô hớt kem, đổ vào hũ rồi vặn nắp thật kín.',
          do: [['pose', 'comay', 'wave', [A + 0.6, 3]], ['delay', 900, ['pose', 'com', 'wave', [A - 0.6, 3]]], ['delay', 1500, ['pose', 'noi', 'cheer', [A + 1.6, 3]]], ['delay', 1700, ['rattle', 900]], ['delay', 3000, ['pose', 'comay', 'pointAt', [A + 0.4, -0.9]]]] },
        { voice: 'comay', speaker: 'Cô Mây', text: 'Đây là kem tươi làm từ sữa bò, không phải kem lạnh đâu nhé! Nồi giữ hũ giúp cô, lát nữa cả nhà quết lên bánh mì.',
          focus: { target: [A + 0.85, 0.8, -0.9], yaw: 0, pitch: 7, dist: 3.35, fov: 41 },
          do: [['pose', 'comay', 'pointAt', [A + 1.0, -0.6], true], ['walk', 'noi', [A + 1.2, -0.38], [A + 0.9, 3], 1.5], ['delay', 3400, ['hold', 'noi', 'hukem', { offset: [0.34, -0.06, 0.12] }]], ['delay', 3500, ['pose', 'noi', 'holdShow', [A + 1.0, 3]]], ['delay', 3800, ['rattle', 900]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Được ôm hũ kem, tớ vui quá! Tớ nhảy ra sân, tớ nhảy vào nhà, tớ nhảy thêm một vòng. Lốc cốc, lốc cốc, lốc cốc!',
          focus: { target: [A + 0.65, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.3, fov: 41 },
          do: [['hold', 'noi', 'hukem', { offset: [0.34, -0.06, 0.12] }], ['walk', 'noi', [A + 0.15, 0.3], [A + 0.4, 3], 2.0, 'holdShow'], ['delay', 1500, ['walk', 'noi', [A + 1.75, 0.35], [A + 1.4, 3], 2.0, 'holdShow']], ['delay', 3300, ['walk', 'noi', [A + 0.75, 0.3], [A + 0.8, 3], 2.0, 'holdShow']],
            ['rattle', 1400], ['delay', 1700, ['rattle', 1400]], ['delay', 3500, ['rattle', 1600]], ['emit', 'notes', 'noi/top', { ms: 5000, rate: 4, area: [0.3, 0.1, 0.1] }], ['delay', 800, ['pose', 'com', 'clap', [A - 0.3, 2]]], ['delay', 1200, ['pose', 'doozie', 'clap', [A + 1.6, 2]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Nồi ơi, cậu ôm hũ nhảy gần hai mươi phút rồi đó! Đưa đây, mình quết bánh mì nào. Bé vặn nắp hũ giúp tớ nhé!',
          do: [['drop', 'noi'], ['put', 'hukem', ban(0.12, 0, 0.12), [0, 0, 0], 700], ['hide', 'hukem/kem1'], ['show', 'hukem/bo'], ['walk', 'noi', [A - 0.05, -0.2], [A + 0.5, 0.6], 1.6], ['walk', 'doozie', [A + 2.15, -0.45], [A + 1.4, 1.2], 1.6], ['delay', 1100, ['pose', 'doozie', 'pointAt', [A + 1.4, 0.4], true]], ['face', 'comay', [A + 1.0, 0.5]]],
          interactive: { type: 'spin', hint: '👆 Xoay ngón tay để mở nắp hũ', at: ban(0.12, 0.33, 0.12), size: 170, turns: 2.5, focus: { target: [A + 1.05, 0.78, -1.2], yaw: 0, pitch: 14, dist: 1.9, fov: 40 },
            drive: [['turn', 'hukem/nap', [0, 1080, 0], [0, 0, 0]], ['move', 'hukem/nap', [0, 0.09, 0], [0, 0, 0]]],
            onDone: [['move', 'hukem/nap', [0.26, 0.1, 0.03], 350, [0, 0.09, 0]], ['delay', 370, ['move', 'hukem/nap', [0.27, -0.25, 0.03], 350, [0.26, 0.1, 0.03]]], ['delay', 300, ['emit', 'sparkle', ban(0.12, 0.35, 0.14), { n: 12 }]], ['delay', 500, ['pose', 'comay', 'gasp', [A + 1.0, 2]]], ['delay', 500, ['pose', 'doozie', 'gasp', [A + 1.6, 2]]]], doneText: '😲 Ơ, kem đâu mất rồi? Có cục vàng!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kem đâu mất, chỉ còn cục bơ vàng trong nước trắng đục! Chắc có cô bò tí hon trong hũ làm ra. Tớ vẽ lên Kính Mờ Bếp đây!',
          focus: KINH, do: [['move', 'hukem/nap', [0.27, -0.25, 0.03], 0], ['walk', 'com', [A - 3.15, -0.1], [A - 2.6, 2], 2.6], ['walk', 'noi', [A - 1.5, -0.05], [A - 1.8, 3], 2.0], ['walk', 'cunbo', [A - 0.35, 0.5], [A - 0.6, 3], 1.6], ['delay', 1200, ['pose', 'noi', 'pointAt', [A - 2.2, 0.8], true]], ['delay', 1500, ['kinh', 've']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Lắc lắc mà thành bơ, lạ ghê! Có phải hũ nào lắc cũng ra bơ không? Mình sang kho rơm lắc thử hai hũ cho biết nhé!',
          focus: { target: [A - 1.35, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.2, fov: 41 },
          do: [['walk', 'com', [A - 2.3, 0.3], [A - 1.9, 3], 1.6], ['delay', 1000, ['pose', 'com', 'cheer', [A - 1.9, 3], true]], ['walk', 'noi', [A - 1.35, 0.3], [A - 1.2, 3], 1.5], ['delay', 1300, ['pose', 'noi', 'cheer', [A - 1.2, 3]]], ['delay', 1400, ['rattle', 900]], ['walk', 'cunbo', [A - 0.5, 0.4], [A - 0.6, 3], 1.8, 'cheer'], ['pose', 'comay', 'wave', [A + 0.6, 3]]] },
      ] },
    { id: 's2', title: 'Kho rơm nhảy múa', zone: 'b', light: 'day',
      camera: { target: [B, 1.12, -0.5], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [B + 0.0, 0.88, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { comay: { x: B + 0.92, z: -2.12, yaw: -20 }, com: { x: B - 1.85, z: -0.5, yaw: 35 }, doozie: { x: B + 1.72, z: -0.75, yaw: -30 }, noi: { x: B + 2.3, z: -0.05, yaw: -25 }, cunbo: { x: B - 2.6, z: 0.1, yaw: 40 } },
      beats: [
        { voice: 'comay', speaker: 'Cô Mây', text: 'Mời cả nhà vào kho rơm nhảy múa! Thùng gỗ đánh bơ này của bà cô để lại. Hôm nay mình lắc hũ, vừa lắc vừa nhảy cho vui!',
          do: [['walk', 'comay', [B - 0.55, -2.12], [B - 0.5, 3], 1.5, 'wave'], ['delay', 3400, ['pose', 'comay', 'pointAt', [B + 1.4, 0.2], true]], ['delay', 800, ['pose', 'com', 'wave', [B - 1.4, 3]]], ['delay', 1800, ['pose', 'noi', 'cheer', [B + 2, 3]]], ['delay', 2000, ['rattle', 900]], ['emit', 'notes', [B + 1.75, 1.2, -1.5], { ms: 5000, rate: 2, area: [0.15, 0.05, 0.05] }]] },
        { voice: 'com', speaker: 'Cốm', text: 'Hai hũ to bằng nhau, đựng nhiều bằng nhau, lắc cùng một nhịp. Hũ nắp vàng là kem tươi, hũ nắp xanh là sữa hộp thường.',
          focus: { ...LAC, target: [B - 0.75, 0.86, -1.2], dist: 2.75 },
          do: [['walk', 'com', [B - 1.75, -0.85], [B - 1.1, 1.0], 1.4], ['delay', 900, ['pose', 'com', 'pointAt', [B - 1.0, 0.4], true]], ['delay', 2600, ['glow', 'bapbenh/napA', 0.6, 400]], ['delay', 4200, ['glow', 'bapbenh/napA', 0, 400, 0.6]], ['delay', 4600, ['glow', 'bapbenh/napB', 0.6, 400]], ['delay', 6200, ['glow', 'bapbenh/napB', 0, 400, 0.6]]] },
        { voice: 'comay', speaker: 'Cô Mây', text: 'Kem mát vừa, không nóng. Nắp cô đã vặn chặt và kiểm tra lại rồi. Bé vuốt cho bập bênh lắc cả hai hũ nhé!',
          do: [['pose', 'comay', 'pointAt', [B - 0.4, -0.4], true], ['face', 'com', [B - 1.0, 0.6]]],
          interactive: { type: 'swipe', hint: '👆 Vuốt qua lại để lắc hai hũ', at: { at: 'banlac', d: [0, 0.42, 0.1] }, size: 260, need: 1700, helpMs: 3400, focus: LAC, during: NHIP, duringMs: 440,
            steps: [{ at: 0.3, do: [['show', 'bapbenh/botB'], ['size', 'bapbenh/botB', 1, 500, 0.5]], hint: '🥛 Kem còn sóng sánh, lắc tiếp nào!' }, { at: 0.55, do: [['hide', 'bapbenh/kem1A'], ['show', 'bapbenh/kem2A'], ['size', 'bapbenh/kem2A', [1, 1, 1], 700, [0.97, 0.78, 0.97]]], hint: '☁️ Hũ kem đang phồng lên kìa!' }],
            onDone: [YEN, ['hide', 'bapbenh/kem1A'], ['show', 'bapbenh/kem2A'], ['show', 'bapbenh/botB'], ['pose', 'com', 'gasp', [B - 1.0, 1]], ['emit', 'sparkle', { at: 'banlac', d: [-0.39, 0.62, 0.1] }, { n: 10 }]], doneText: '☁️ Hũ kem đặc im, hũ sữa chỉ nổi bọt!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Kem đặc quánh, lắc không thấy sóng sánh nữa. Đó là kem bông, chưa phải bơ đâu! Nhảy tiếp nào, nghe tiếng bộp thì dừng nhé!',
          do: [['turn', 'bapbenh/don', [0, 0, 0], 0], ['hide', 'bapbenh/kem1A'], ['show', 'bapbenh/kem2A'], ['show', 'bapbenh/botB'], ['walk', 'doozie', [B + 0.72, -0.25], [B + 0.6, 3], 1.4], ['walk', 'com', [B - 1.75, -0.3], [B - 1.5, 3], 1.4], ['walk', 'noi', [B + 1.5, 0.05], [B + 1.3, 3], 1.4], ['walk', 'cunbo', [B - 2.45, 0.1], [B - 2.0, 3], 1.4]],
          interactive: { type: 'hold', label: '🎵 Nhảy', hint: '👇 Giữ để nhảy, bộp thì thả tay', window: [0.55, 0.85], ms: 5600, focus: { target: [B - 0.35, 0.92, -0.9], yaw: 0, pitch: 7, dist: 3.75, fov: 41 }, during: NHIP, duringMs: 440,
            steps: [{ at: 0.02, do: [['pose', 'com', 'cheer', [B - 1.5, 3]], ['pose', 'doozie', 'clap', [B + 0.6, 3]], ['pose', 'noi', 'cheer', [B + 1.3, 3]], ['pose', 'cunbo', 'cheer', [B - 2.0, 3]], ['pose', 'comay', 'clap', [B - 0.5, 3]], ['rattle', 5000], ['emit', 'notes', [B + 1.7, 1.2, -1.4], { ms: 5000, rate: 5, area: [0.3, 0.1, 0.1] }]] },
              { at: 0.2, do: [['pose', 'com', 'clap', [B - 1.5, 3]], ['pose', 'doozie', 'cheer', [B + 0.6, 3]]] }, { at: 0.36, do: [['pose', 'com', 'cheer', [B - 1.5, 3]], ['pose', 'doozie', 'clap', [B + 0.6, 3]]] },
              { at: 0.55, do: [...XONG2, ['fx', { at: 'banlac', d: [-0.39, 0.62, 0.2] }], ['emit', 'star', { at: 'banlac', d: [-0.39, 0.6, 0.2] }, { n: 8 }]] }],
            early: '🙂 Kem vẫn còn đặc im, nhảy thêm chút nữa nhé!', late: '😄 Bộp là dừng nhé! Mình nhảy lại từ đầu nào!', lateDo: [['hide', 'bapbenh/boA'], ['show', 'bapbenh/kem2A']],
            onDone: [...XONG2, YEN, ['pose', 'comay', 'gasp', [B - 0.5, 3]], ['pose', 'doozie', 'cheer', [B + 0.6, 3]], ['delay', 700, ['focus', { ...LAC, dist: 2.2 }]]], doneText: '🧈 Bộp! Một cục bơ vàng kìa!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Hũ kem ra cục vàng trùng tên Bơ này! Còn hũ sữa hộp lắc y như thế mà vẫn là sữa, chẳng thấy cục bơ nào.',
          focus: { target: [B - 0.75, 0.86, -0.85], yaw: 0, pitch: 7, dist: 3.1, fov: 41 },
          do: [['turn', 'bapbenh/don', [0, 0, 0], 0], ...XONG2, ['walk', 'com', [B - 2.35, -0.55], [B - 1.4, 1.2], 1.6], ['walk', 'cunbo', [B - 1.5, -0.15], [B - 1.2, 3], 1.8], ['delay', 900, ['pose', 'cunbo', 'cheer', [B - 1.2, 3], true]], ['delay', 3600, ['pose', 'cunbo', 'pointAt', [B - 0.7, 0.8], true]], ['walk', 'noi', [B + 0.45, -0.2], [B + 0.1, 2.4], 1.6], ['walk', 'doozie', [B + 1.4, -0.25], [B + 0.5, 1.4], 1.6]] },
        { voice: 'comay', speaker: 'Cô Mây', text: 'Ngoài đời phải lắc năm tới hai mươi phút, mỏi tay lắm! Còn vì sao kem ra bơ thì phải nhìn tận bên trong. Nồi ơi, nhờ con!',
          focus: { target: [B - 0.15, 0.88, -0.9], yaw: 0, pitch: 7, dist: 4.0, fov: 41 },
          do: [['turn', 'bapbenh/don', [0, 0, 0], 0], ...XONG2, ['pose', 'comay', 'pointAt', [B + 0.2, -0.4], true], ['walk', 'noi', [B + 0.6, -0.05], [B + 0.5, 3], 1.5], ['walk', 'doozie', [B + 1.55, 0.0], [B + 1.0, 2.4], 1.5], ['delay', 2600, ['pose', 'noi', 'cheer', [B + 0.5, 3]]], ['delay', 2700, ['rattle', 1200]], ['walk', 'cunbo', [B - 1.35, 0.0], [B - 0.8, 3], 1.4], ['pose', 'com', 'clap', [B - 1.4, 2]]] },
      ] },
    { id: 's3', title: 'Bên trong hạt bơ', zone: 'c', light: 'golden',
      camera: { target: [C + 0.1, 1.22, -0.6], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [C + 0.1, 1.0, -0.7], yaw: 0, pitch: 6, dist: 4.9, fov: 41 },
      startActors: { noi: { x: C + 0.55, z: 0.12, yaw: 0 }, com: { x: C - 2.7, z: -0.55, yaw: 40 }, doozie: { x: C + 2.9, z: -0.5, yaw: -40 }, cunbo: { x: C - 3.5, z: 0.35, yaw: 40 }, comay: { x: C + 0.6, z: -1.55, yaw: 0 } },
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Có ngay! Để xem cô bò tí hon trốn ở đâu nào. Lốc cốc, lốc cốc, to lên nào!',
          do: [['pose', 'noi', 'cheer', [C + 0.5, 3], true], ['rattle', 1100], ['delay', 1100, ['lid', 1, 350]], ['delay', 1200, ['emit', 'steam', 'noi/top', { ms: 2600, rate: 26 }]], ['delay', 1500, ['emit', 'steam', thg(0, 1.0, 0.3), { ms: 1500, rate: 26, area: [0.6, 0.4, 0.2] }]], ['delay', 1500, ['emit', 'steam', { at: 'hop', d: [0, 0, 0.2] }, { ms: 1500, rate: 16, area: [0.3, 0.3, 0.1] }]],
            ['size', 'kem', 0.05, 0], ['size', 'hatsua', 0.05, 0], ['delay', 1900, ['show', 'kem']], ['delay', 1900, ['show', 'hatsua']], ['delay', 1950, ['size', 'kem', 1, 1100, 0.05]], ['delay', 1950, ['size', 'hatsua', 1, 1100, 0.05]], ['delay', 3200, ['fx', thg(0, 1.2, 0.5)]], ['delay', 3300, ['spin', 'hatsua', 'z', 14]],
            ['delay', 3400, ['pose', 'com', 'gasp', [C - 1.8, 1.4]]], ['delay', 3400, ['pose', 'doozie', 'gasp', [C + 2, 1.4]]], ['delay', 3500, ['pose', 'comay', 'gasp', [C + 0.4, 2]]], ['delay', 4200, ['lid', 0, 500]]] },
        { voice: 'comay', speaker: 'Cô Mây', text: 'Mấy quả bóng vàng là giọt béo trong kem. Giọt nào cũng mặc một chiếc áo mỏng, nên chạm nhau là nảy ra, chẳng dính được.',
          focus: THG,
          do: [['walk', 'noi', [C + 1.35, 0.35], [C + 0.8, 3], 1.8], ['walk', 'com', [C - 2.45, -1.0], [C - 1.8, 0.6], 1.4], ['walk', 'comay', [C + 0.62, -1.3], [C + 0.3, 1.6], 1.2], ['delay', 700, ['pose', 'comay', 'pointAt', [C + 0.1, 0.2], true]], ...sau(2600, nay(1)), ...sau(4000, nay(1.1)), ...sau(5400, nay(1.1))] },
        { voice: 'com', speaker: 'Cốm', text: 'Bé giã nhé! Mấy nhịp đầu, bóng khí chui vào, giọt béo bám quanh: đó là kem bông. Giã nữa thì áo rách, béo dính vào béo!',
          do: [['pose', 'com', 'pointAt', [C - 1.7, 0.2], true], ['face', 'comay', [C + 0.1, 0.6]]],
          interactive: { type: 'tap', seq: true, hint: '👆 Chạm sáu lần để giã kem', focus: THG, settleMs: 1700,
            targets: [
              nay(1.2),
              [...KHI.flatMap((k) => [['show', `kem/${k}`], ['size', `kem/${k}`, 1, 420, 0.1]]), ['emit', 'bubbles', thg(0, 0.7, 0.2), { n: 14, area: [0.6, 0.4, 0.1] }], ...nay(0.6)],
              NINE.map((i) => ['move', `kem/b${i + 1}`, quanh(i, 0.285), 420]),
              NINE.flatMap((i) => [['turn', `kem/ao${i + 1}`, [0, 0, 16], 150], ['delay', 160, ['turn', `kem/ao${i + 1}`, [0, 0, -8], 200, [0, 0, 16]]], ['size', `kem/ao${i + 1}`, 1.1, 300]]),
              [...sau(160, NINE.map((i) => ['hide', `kem/ao${i + 1}`])), ['delay', 160, ['emit', 'petals', thg(0, 0.95, 0.25), { n: 26, area: [0.6, 0.5, 0.05] }]], ['delay', 160, ['emit', 'paper', thg(0, 0.95, 0.25), { n: 10, area: [0.6, 0.5, 0.05] }]]],
              [...KHI.map((k) => ['hide', `kem/${k}`]), ['emit', 'bubbles', thg(0, 0.95, 0.25), { n: 16, area: [0.5, 0.4, 0.05] }], ...NINE.map((i) => ['move', `kem/b${i + 1}`, quanh(i, 0.118), 380, quanh(i, 0.285)])],
            ].map((d) => ({ at: thg(0, 0.95, 0.25), size: 160, do: [...GIA, ...d] })),
            onDone: [['delay', 200, ['pose', 'com', 'cheer', [C - 1.8, 2]]], ['delay', 420, ['hide', 'kem']], ...CUM.map((c) => ['delay', 420, ['show', c]]), ['delay', 420, ['emit', 'sparkle', thg(0, 0.95, 0.3), { n: 16, area: [0.5, 0.4, 0.05] }]]], doneText: '🧵 Áo rách, giọt béo dính nhau từng chùm!' } },
        { voice: 'comay', speaker: 'Cô Mây', text: 'Giờ chùm này gặp chùm kia, dính thành cục to dần. Bé gom ba chùm vàng lại giúp cô nào!',
          do: [...DINH, ['pose', 'comay', 'pointAt', [C - 0.1, -0.2], true]],
          interactive: { type: 'drag', seq: true, hint: '👆 Kéo từng chùm vàng vào giữa', focus: THG, settleMs: 1500,
            items: CUM.map((c, k) => ({ prop: c, to: thg(0, 0.84, 0.16), size: 92, goalSize: 104, snap: 70, do: [['hide', c], ['show', 'cucbo'], ['size', 'cucbo', [0.55, 0.78, 1][k], 320, [0.4, 0.55, 0.78][k]], ['emit', 'sparkle', thg(0, 0.9, 0.35), { n: 8 }]] })),
            onDone: [...CUC, ['emit', 'star', thg(0, 1.1, 0.35), { n: 10 }], ['pose', 'comay', 'clap', [C + 0.4, 3]], ['pose', 'com', 'cheer', [C - 1.8, 3]]], doneText: '🧈 Thành cục bơ! Nước còn lại là nước sữa bơ.' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Còn sữa hộp thường thì giọt béo ít lắm, lại bé tí xíu, áo thì dày. Lắc mãi chúng vẫn chạy vòng quanh, khó gặp nhau để dính.',
          focus: { target: [C + 1.55, 0.92, -1.0], yaw: 0, pitch: 5, dist: 3.85, fov: 41 },
          do: [...CUC, ['walk', 'noi', [C + 0.2, 0.4], [C + 0.6, 3], 1.6], ['delay', 900, ['pose', 'doozie', 'pointAt', [C + 2.1, 0.4], true]], ['delay', 1800, ['spin', 'hatsua', 'z', 130, 3200]], ['delay', 5100, ['spin', 'hatsua', 'z', 14]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'À! Chẳng có cô bò tí hon nào cả, chỉ có giọt béo va nhau, rách áo rồi ôm chặt nhau thôi. Về sửa hình nào!',
          do: [...CUC, ['walk', 'noi', [C + 0.45, 0.2], [C + 0.45, 3], 1.6], ['delay', 800, ['pose', 'noi', 'cheer', [C + 0.45, 3], true]], ['delay', 900, ['rattle', 1000]], ['pose', 'com', 'clap', [C - 1.8, 3]], ['pose', 'doozie', 'cheer', [C + 2.6, 3]], ['walk', 'comay', [C + 0.6, -1.5], [C + 0.6, 3], 1.4], ['walk', 'cunbo', [C - 1.65, 0.35], [C - 1.2, 3], 1.7, 'cheer']] },
      ] },
    { id: 's4', title: 'Lát bánh mì quết bơ', zone: 'a', light: 'day',
      camera: { target: [A - 0.05, 1.06, -0.4], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 0.4, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.3, fov: 41 },
      startActors: { comay: { x: A + 0.95, z: -1.98, yaw: 5 }, com: { x: A + 2.75, z: -0.2, yaw: -35 }, noi: { x: A - 1.52, z: -0.12, yaw: -15 }, doozie: { x: A - 3.2, z: -0.15, yaw: 35 }, cunbo: { x: A + 0.6, z: 0.15, yaw: 0 } },
      setup: [['hide', 'tosua'], ['hide', 'hukem'], ['show', 'banhmi'], ['show', 'daobo'], ['show', 'diabo'], ['show', 'binhsua'], ['show', 'banhcun']],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ sửa hình đây! Bé lau lớp hơi nước giúp tớ, xem trong hũ kem thật sự có ai nhé!',
          focus: KINH, do: [['pose', 'noi', 'pointAt', [A - 2.1, 0.8], true], ['face', 'doozie', [A - 2.4, 1.5]]],
          interactive: { type: 'erase', doneText: '🧈 Kính sáng rồi, toàn là giọt béo!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Lắc mạnh thì áo rách, giọt béo dính vào nhau thành bơ. Bơ không đông vì lạnh đâu nhé! Phần nước còn lại là nước sữa bơ.',
          focus: { ...KINH, dist: 2.95 }, do: [['kinh', 'ro'], ['pose', 'doozie', 'pointAt', [A - 2.5, 1.0], true], ['pose', 'noi', 'clap', [A - 1.6, 3]]] },
        { voice: 'comay', speaker: 'Cô Mây', text: 'Cô gạn nước sữa bơ và nhào bơ cho mịn rồi. Ai dị ứng sữa thì đừng chạm, đừng nếm nhé! Bé quết bơ lên bánh mì giúp cô nào!',
          do: [['kinh', 'ro'], ['pose', 'comay', 'pointAt', [A + 0.9, -0.5], true], ['walk', 'noi', [A - 0.35, 0.2], [A + 0.4, 3], 1.5], ['walk', 'doozie', [A - 1.35, 0.1], [A - 0.6, 3], 1.6], ['show', 'banhmi/bo'], ['size', 'banhmi/bo', [0.12, 1, 0.5], 0]],
          interactive: { type: 'swipe', hint: '👆 Vuốt qua lại để quết bơ', at: ban(-0.05, 0.1, 0.09), size: 230, need: 1300, helpMs: 2800, focus: { target: [A + 0.95, 0.72, -1.22], yaw: 0, pitch: 24, dist: 1.85, fov: 40 },
            drive: [['size', 'banhmi/bo', [1, 1, 1], [0.12, 1, 0.5]], ['move', 'daobo', [0.36, 0, 0], [0, 0, 0]]], during: [['turn', 'daobo', [0, 26, 0], 190, [0, -14, 0]], ['delay', 200, ['turn', 'daobo', [0, -14, 0], 190, [0, 26, 0]]]], duringMs: 410,
            onDone: [['delay', 420, ['put', 'daobo', ban(0.36, 0.02, 0.2), [0, 38, 0], 450]], ['emit', 'sparkle', ban(-0.05, 0.16, 0.1), { n: 14, area: [0.2, 0.02, 0.1] }], ['pose', 'comay', 'clap', [A + 0.9, 3]], ['pose', 'com', 'cheer', [A + 2.0, 3]]], doneText: '🍞 Bánh mì vàng óng, thơm quá!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Bơ có bánh riêng rồi, bơ này để phần các bạn. Mà bơ làm xong ăn chưa hết thì mình để ở đâu nhỉ?',
          do: [['walk', 'com', [A + 2.3, 0.0], [A + 1.8, 3], 1.4], ['walk', 'cunbo', [A + 0.6, 0.12], [A + 0.6, 3], 1.7], ['delay', 1100, ['pose', 'cunbo', 'wave', [A + 0.6, 3], true]], ['show', 'banhmi/bo'], ['size', 'banhmi/bo', 1, 0], ['put', 'daobo', ban(0.36, 0.02, 0.2), [0, 38, 0], 0]],
          interactive: { type: 'pick', hint: '🧈 Bơ ăn chưa hết thì...', options: ['Để ngoài nắng cho ấm', 'Cất vào tủ lạnh'], answer: 1, wrong: '🤔 Ngoài nắng bơ chảy mềm và mau hỏng đấy. Chọn lại nhé!', doneText: '❄️ Đậy lại, cất tủ lạnh, ăn sớm nhé!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Cả nhóm ngồi hóng gió núi bên lát bánh mì quết bơ. Bé ơi, trả lời hai câu hỏi nhỏ để nhận Thẻ Bí Kíp bơ lắc nhé!',
          do: [['show', 'banhmi/bo'], ['size', 'banhmi/bo', 1, 0], ['pose', 'com', 'cheer', [A + 2, 4]], ['pose', 'doozie', 'cheer', [A - 1, 4]], ['pose', 'noi', 'cheer', [A - 0.2, 4]], ['pose', 'comay', 'wave', [A + 0.9, 4]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Lắc kem tươi thật lâu thì được gì?', options: ['Kem que mát lạnh', 'Một ly sữa to hơn', 'Bơ và nước sữa bơ'], answer: 2, praise: '🎉 Đúng rồi! Bộp một cái là có cục bơ!', hint: 'Nhớ chiếc hũ nắp vàng trên bập bênh nhé!' },
            { q: 'Vì sao các giọt béo dính được vào nhau?', options: ['Vì áo mỏng của chúng bị rách', 'Vì có bò tí hon', 'Vì trời lạnh quá'], answer: 0, praise: '🎉 Giỏi lắm! Rách áo là béo dính vào béo!', hint: 'Nhớ những chiếc áo trong thùng khổng lồ nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Ơ, dưới nắp tớ lại nhột nhột, chắc tại nhảy nhiều quá! Hẹn bé chương sau: có một thứ củ làm cả nhà khóc nhè!',
          do: [['show', 'banhmi/bo'], ['size', 'banhmi/bo', 1, 0], ['walk', 'noi', [A - 0.2, 0.25], [A - 0.1, 3], 1.5], ['delay', 900, ['rattle', 1300]], ['delay', 2400, ['pose', 'noi', 'cheer', [A - 0.1, 3], true]], ['pose', 'com', 'clap', [A + 1.8, 3]], ['pose', 'doozie', 'clap', [A - 1, 3]], ['pose', 'cunbo', 'cheer', [A + 0.6, 3]], ['delay', 1500, ['fx', [A + 0.3, 1.4, 0.3]]], ['delay', 1600, ['emit', 'confetti', [A + 0.3, 1.9, 0.1], { n: 26, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
