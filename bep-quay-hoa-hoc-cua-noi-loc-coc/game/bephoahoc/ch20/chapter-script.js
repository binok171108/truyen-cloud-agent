// Chương 20 · Chiếc bánh phồng tôm nở gấp ba (giọt nước còn lại hóa hơi, thổi phồng bột dẻo). Nguồn: facts/ch20.md
// Ba khu trên một lối đi: a bếp cô Út Phồng bên sông (x -12,5) · b sân phơi chú Ba Nắng (x 0) · c bè tre và miếng bánh khổng lồ (x 12,5)
const A = -12.5, B = 0, C = 12.5;
// ── miếng bánh khổng lồ: 3 cột x 2 hàng ô bột. Ô đặc cao K0, ô nở cao đủ 1; ô nằm trên được nâng đúng bằng phần ô dưới cao thêm nên không ô nào xuyên ô nào
const K0 = 0.36, CH = 0.6, COT = [0, 1, 2], O = COT.flatMap((i) => [[i, 0], [i, 1]]), NONG = '#ffa060', TRANG = '#ffeadd', S = { no: new Set(), cur: {}, day: 0.01 };
const banh = ({ run, now }, op, i) => {
  const go = (k, ref, to, ms) => { const key = `${k}:${ref}`; run([k, ref, to, now ? 0 : ms, S.cur[key] || to], now); S.cur[key] = to; };
  const xep = (ms) => { for (const [i, r] of O) { const h = S.no.has(`${i}${r}`) ? 1 : K0, y0 = r ? (S.no.has(`${i}0`) ? 1 : K0) * CH : 0, day = y0 - r * CH, giua = y0 + h * CH / 2 - (r + 0.5) * CH, n = `${i}${r}`;
    go('size', `bigbanh/o${n}`, [1, h, 1], ms); go('move', `bigbanh/o${n}`, [0, day, 0], ms); go('move', `bigbanh/m${n}`, [0, day, 0], ms); go('move', `bigbanh/g${n}`, [0, giua, 0], ms); go('move', `bigbanh/b${n}`, [0, giua, 0], ms);
    if (h < 1) go('size', `bigbanh/m${n}`, [1, h, S.day], 0); }
    go('size', 'bigbanh', 1 + 0.02 * S.no.size, ms); };
  const pop = (i, r) => { const n = `${i}${r}`; if (S.no.has(n)) return; S.no.add(n);
    const place = `bigbanh/g${n}`; run(['size', `bigbanh/g${n}`, 0.05, 260, 1], now); run(['delay', 270, ['hide', `bigbanh/g${n}`]], now); run(['emit', 'steam', place, { n: 16, area: [0.1, 0.06, 0.03] }], now);
    run(['size', `bigbanh/m${n}`, [1, 1, 0.01], 420, [1, K0, S.day]], now); run(['delay', 430, ['hide', `bigbanh/m${n}`]], now);
    S.cur[`size:bigbanh/b${n}`] = 1; run(['size', `bigbanh/b${n}`, 1, 900, 0.08], now); xep(900); };
  if (op === 'dau') { S.no.clear(); S.cur = {}; S.day = 0.01; for (const [i, r] of O) { run(['size', `bigbanh/g${i}${r}`, 1, 0]); run(['size', `bigbanh/m${i}${r}`, [1, K0, 0.01], 0]); run(['hide', `bigbanh/b${i}${r}`]); run(['glow', `bigbanh/o${i}${r}`, 0, 0, 0, NONG]); } run(['size', 'bigbanh/cuon', 1, 0]); xep(0); }
  if (op === 'lac') O.forEach(([i, r], k) => [[0, 0.02], [160, -0.02], [320, 0.016], [480, 0]].forEach(([t, d]) => run(['delay', t + k * 90, ['turn', `bigbanh/g${i}${r}`, [0, 0, d * 900], 150]], now)));
  if (op === 'nong') { S.day = 1; for (const [i, r] of O) if (!S.no.has(`${i}${r}`)) run(['size', `bigbanh/m${i}${r}`, [1, K0, 1], 0]); for (const [i, r] of O) run(['glow', `bigbanh/o${i}${r}`, 0.13, 0, 0, NONG]); run(['hide', 'bigbanh/cuon']); }
  if (op === 'trang') for (const [i, r] of O) run(['glow', `bigbanh/o${i}${r}`, 0.26, 0, 0, TRANG]);   // nguội: bánh sáng màu lại
  if (op === 'no') { if (!S.no.has(`${i}0`)) pop(i, 0); else pop(i, 1); }
  if (op === 'het') for (const [i, r] of O) pop(i, r);
};
const BEPNONG = [['glow', 'bep/nong', 0.8, 0, 0, '#ff5a2c'], ['turn', 'bep/kim', [0, 0, -58], 0]], BEPNGUOI = [['glow', 'bep/nong', 0, 0, 0, '#ff5a2c'], ['turn', 'bep/kim', [0, 0, 58], 0]];
// ── vợt và bánh trong chảo: cao = nhấc lên khỏi dầu, thap = chạm mặt dầu
const VOT = (cho, vot, ds, y, ms) => [['put', vot, { at: cho, d: [0, y, 0] }, [0, 0, 0], ms, 0], ...ds.map(([p, x, z]) => ['put', p, { at: cho, d: [x, y + 0.045, z] }, [0, 0, 0], ms, 0])];
const CAO = 0.42, THAP = 0.128, HAI = [['chien1', -0.145, 0.02], ['chien2', 0.145, -0.02]], BA = [['uot', -0.15, 0.15], ['vua', 0.0, -0.1], ['kiet', 0.15, 0.15]];
const NO1 = (ms) => HAI.flatMap(([p]) => [['hide', `${p}/kho`], ['size', `${p}/no`, 1, ms, 0.5]]), NO2 = (ms) => [['hide', 'vua/kho'], ['size', 'vua/no', 1, ms, 0.5], ['hide', 'uot/kho'], ['size', 'uot/no', 1, ms, 0.82], ['hide', 'kiet/kho'], ['size', 'kiet/no', 1, ms, 0.94]];
const DIA = [['dia1', 'uot', -0.603], ['dia2', 'vua', 0], ['dia3', 'kiet', 0.603]], LENDIA = (ms) => DIA.map(([, p, x]) => ['put', p, { at: 'banthu', d: [x, 0.05, -0.1] }, [14, 0, 0], ms]);
const LAT = [0, 1, 2, 3, 4, 5].map((k) => ({ at: `vi/c${k}`, size: 86, do: [['move', `vi/c${k}`, [0, 0.19, 0], 220], ['delay', 160, ['turn', `vi/c${k}`, [180, 0, 0], 380, [0, 0, 0]]], ['delay', 560, ['move', `vi/c${k}`, [0, 0, 0], 220, [0, 0.19, 0]]]] }));
export const CHAPTER_SCRIPT = {
  n: 20, id: 'bephoahoc-ch20', v: 2, icon: '🍤', title: 'Chiếc bánh phồng tôm nở gấp ba',
  lesson: 'Chút nước còn trong bánh gặp nóng thì hóa hơi, thổi bột dẻo phồng to. Dầu nóng là việc của người lớn, bé đứng sau vạch nhé!',
  cast: [['cout', 'Cô Út Phồng', 1.14], ['banang', 'Chú Ba Nắng', 1.16]],
  calls: { banh },
  props: {
    robanh: { zone: 'a', at: { at: 'ban', d: [-0.35, 0, 0] } }, mieng: { zone: 'a', model: 'banhkho', scale: 1.15, at: { at: 'ban', d: [0.35, 0.02, 0.08] } },
    chao1: { zone: 'a', model: 'chao', at: 'bepdau' }, vot1: { zone: 'a', model: 'vot', at: { at: 'bepdau', d: [0, CAO, 0] } },
    chien1: { zone: 'a', model: 'banhvua', at: { at: 'bepdau', d: [-0.145, CAO + 0.045, 0.02] }, off: ['no'] }, chien2: { zone: 'a', model: 'banhvua', at: { at: 'bepdau', d: [0.145, CAO + 0.045, -0.02] }, off: ['no'] },
    mamno: { zone: 'a', at: { at: 'ban', d: [-0.5, 0, -0.03] }, hidden: true }, batcun: { zone: 'a', scale: 1.2, at: [A - 1.35, 0.05, 0.1], hidden: true },
    be1: { zone: 'a', model: 'be', scale: 0.8, at: { at: 'ban', d: [0.02, 0.04, 0.08] }, rot: [12, 0, 0], hidden: true }, be2: { zone: 'a', model: 'be', scale: 0.8, at: { at: 'ban', d: [0.37, 0.04, 0.08] }, rot: [12, 0, 0], hidden: true }, be3: { zone: 'a', model: 'be', scale: 0.8, at: { at: 'ban', d: [0.72, 0.04, 0.08] }, rot: [12, 0, 0], hidden: true },
    vi: { zone: 'b', at: 'gianvi', rot: [18.7, 0, 0] }, mau: { zone: 'b', scale: 1.15, at: { at: 'banthu', d: [0, 0, 0.02] } }, thuoc: { zone: 'b', at: { at: 'banthu', d: [0, 0, 0.29] } },
    dia1: { zone: 'b', model: 'dia', at: { at: 'banthu', d: [-0.603, 0, -0.1] }, hidden: true }, dia2: { zone: 'b', model: 'dia', at: { at: 'banthu', d: [0, 0, -0.1] }, hidden: true }, dia3: { zone: 'b', model: 'dia', at: { at: 'banthu', d: [0.603, 0, -0.1] }, hidden: true },
    kiet: { zone: 'b', model: 'banhkiet', scale: 1.25, at: { at: 'banthu', d: [-0.32, 0.035, 0.22] }, rot: [14, 0, 0], hidden: true, off: ['no'] }, vua: { zone: 'b', model: 'banhvua', scale: 1.25, at: { at: 'banthu', d: [0.02, 0.035, 0.22] }, rot: [14, 0, 0], hidden: true, off: ['no'] }, uot: { zone: 'b', model: 'banhuot', scale: 1.25, at: { at: 'banthu', d: [0.36, 0.035, 0.22] }, rot: [14, 0, 0], hidden: true, off: ['no'] },
    chao2: { zone: 'b', model: 'chao', at: 'bepsan' }, vot2: { zone: 'b', model: 'vot', at: { at: 'bepsan', d: [0, CAO, 0] } },
    bep: { zone: 'c', at: 'be' }, bigbanh: { zone: 'c', at: { at: 'be', d: [0, 0.178, 0] }, hidden: true }, quat: { zone: 'c', at: [C + 1.95, 0.62, -0.3], scale: 0.9, hidden: true },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['duongXi', -15.08, 1.32, -24, 1.11], ['camTuCau', -9.97, 1.28, -16, 1.04], ['chauHoa', -8.23, -2.66, -24, 0.92], ['meo', -17.09, -0.79, -40, 0.93], ['duongXi', -16.98, -2.59, 9, 1.02], ['meo', -7.34, -0.9, 18, 1.01], ['duongXi', -3.61, 1.32, -19, 1.06], ['camTuCau', 3.62, 1.25, 0, 1.11], ['duongXi', 9.86, 1.38, 16, 0.95], ['camTuCau', 15.44, 1.27, 32, 0.98]],
  butterflies: [['Vang', -16.7, 1.35, -0.9, 0.55, 1.1], ['Hong', -8.0, 1.25, -1.0, 0.55, 0.7], ['Hong', -5.0, 1.45, -1.2, 0.55, 1], ['Vang', 4.4, 1.5, -1.4, 0.55, 0.8], ['Vang', 9.0, 1.45, -1.2, 0.55, 0.9], ['Xanh', 16.4, 1.35, -1.0, 0.55, 0.7]],
  scenes: [
    { id: 's1', title: 'Bánh nở tràn vợt', zone: 'a', light: 'morning',
      camera: { target: [A + 0.35, 1.12, -0.5], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [A + 0.3, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cout: { x: A + 0.55, z: -2.58, yaw: 0 }, com: { x: A - 0.75, z: -0.3, yaw: 25 }, noi: { x: A - 1.7, z: -0.35, yaw: 0 }, doozie: { x: A + 1.98, z: 0.32, yaw: -25 }, cunbo: { x: A - 2.65, z: 0.2, yaw: 35 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Sáng sớm, cả nhóm ghé làng bánh bên sông. Xuồng trái cây qua lại rộn ràng, còn cô Út Phồng thì đã đỏ lửa bếp lò.',
          do: [['delay', 700, ['pose', 'cout', 'wave', [A + 0.5, 3]]], ['delay', 1500, ['pose', 'com', 'wave', [A - 0.5, 3]]], ['delay', 2200, ['pose', 'doozie', 'wave', [A + 1.6, 3]]], ['delay', 2600, ['rattle', 900]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Bánh phồng tôm gì mà mỏng dính, cứng đơ, gõ nghe cốc cốc thế này? Chẳng phồng tí nào! Chắc cô Út phơi nhầm miếng gỗ rồi.',
          focus: { target: [A - 1.35, 0.68, -0.5], yaw: 0, pitch: 7, dist: 2.9, fov: 40, up: 0.11 },
          do: [['turn', 'mieng/kho', [78, 0, 0], 0], ['hold', 'noi', 'mieng', { offset: [0.33, 0.03, 0.12] }], ['pose', 'noi', 'holdShow', [A - 1.6, 3], true], ['delay', 1500, ['rattle', 700]], ['delay', 3200, ['pose', 'com', 'gasp', [A - 0.9, 3]]]] },
        { voice: 'cout', speaker: 'Cô Út Phồng', text: 'Cô chiên lên là biết liền! Dầu nóng là việc của người lớn. Bé đưa các bạn ra đứng sau vạch vàng giúp cô nhé!',
          do: [['drop', 'noi'], ['reset', 'mieng'], ['turn', 'mieng/kho', [0, 0, 0], 0], ['pose', 'cout', 'wave', [A + 0.5, 3], true], ['walk', 'noi', [A - 2.05, -0.5], [A - 0.6, 0.2], 1.6]],
          interactive: { type: 'tap', hint: '👆 Chạm chỗ đứng sau vạch vàng', focus: { target: [A + 0.3, 0.74, -1.1], yaw: 0, pitch: 10, dist: 3.65, fov: 40, up: 0.13 }, settleMs: 1100,
            targets: [
              { at: [A - 0.55, 0.3, -0.15], size: 84, do: [['walk', 'com', [A - 0.6, -0.12], [A + 0.1, 1.2], 1.7]] },
              { at: [A + 1.5, 0.3, -0.05], size: 84, do: [['walk', 'doozie', [A + 1.55, -0.08], [A + 0.9, 1.2], 1.7]] },
              { at: [A - 1.35, 0.3, 0.05], size: 84, do: [['walk', 'cunbo', [A - 1.35, 0.1], [A - 0.6, 1.6], 2.0]] },
            ],
            onDone: [...VOT('bepdau', 'vot1', HAI, THAP, 600), ['delay', 600, ['emit', 'bubbles', { at: 'bepdau', d: [0, 0.14, 0.05] }, { ms: 2400, rate: 30, area: [0.24, 0.01, 0.2] }]], ['delay', 700, ['emit', 'steam', { at: 'bepdau', d: [0, 0.2, 0] }, { ms: 2400, rate: 9, area: [0.2, 0.02, 0.15] }]],
              ...NO1(1000).map((c) => ['delay', 1300, c]), ...VOT('bepdau', 'vot1', HAI, CAO, 650).map((c) => ['delay', 2700, c]), ['delay', 2900, ['pose', 'com', 'gasp', [A - 0.2, 2]]], ['delay', 2900, ['pose', 'doozie', 'gasp', [A + 1.2, 2]]], ['delay', 3300, ['fx', { at: 'bepdau', d: [0, 0.6, 0.2] }]]],
            doneText: '🍤 Xèo! Bánh nở tràn cả vợt!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Ối trời! Mới đếm một, hai, ba mà bánh đã to thế này! Khoan, tớ ngứa mũi, quay đi che khăn đã. Hắt-xì-cốc!',
          focus: { target: [A - 0.75, 0.78, -0.9], yaw: 0, pitch: 8, dist: 3.5, fov: 40, up: 0.08 },
          do: [...NO1(0), ...VOT('bepdau', 'vot1', HAI, CAO, 0), ['stop', 'bubbles'], ['walk', 'noi', [A - 2.05, -0.25], [A - 1.4, 3], 1.6], ['delay', 500, ['pose', 'noi', 'gasp', [A - 1.4, 3], true]], ['delay', 3900, ['sneeze', [A - 5.0, 0.6]]], ['delay', 4900, ['pose', 'com', 'gasp', [A - 1.0, 1.6]]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tớ biết rồi nhé! Trong chảo có một bạn gió tí hon, phồng má thổi bánh như thổi bóng bay. Tớ vẽ lên Kính Mờ Bếp đây!',
          focus: { target: [A + 2.7, 0.70, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 },
          do: [['walk', 'noi', [A + 1.0, 0.65], [A + 2.2, 3], 4.4], ['delay', 850, ['walk', 'noi', [A + 2.05, 0.02], [A + 2.2, 3], 3.4]], ['walk', 'doozie', [A + 3.45, -0.1], [A + 2.8, 2], 2.6], ['delay', 1900, ['pose', 'noi', 'pointAt', [A + 2.7, 0.8], true]], ['delay', 1500, ['kinh', 've']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Nếu bạn gió thổi thì miếng nào cũng phồng như nhau chứ nhỉ? Mình sang sân phơi của chú Ba Nắng, thử mấy miếng khác nhau nhé!',
          do: [['walk', 'com', [A - 0.1, 0.25], [A, 3], 1.5], ['delay', 900, ['pose', 'com', 'cheer', [A, 3], true]], ['walk', 'noi', [A + 1.6, 0.25], [A + 1.2, 3], 1.5], ['delay', 1300, ['pose', 'noi', 'cheer', [A + 1.2, 3]]], ['delay', 1400, ['rattle', 900]], ['walk', 'cunbo', [A - 1.1, 0.25], [A - 0.6, 3], 1.7]] },
      ] },
    { id: 's2', title: 'Ba miếng bánh, một chảo dầu', zone: 'b', light: 'day',
      camera: { target: [B + 0.0, 1.12, -0.6], yaw: 0, pitch: 7, dist: 6.4, fov: 41 }, close: { target: [B + 0.2, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { banang: { x: B - 2.05, z: -1.85, yaw: 5 }, cout: { x: B + 2.2, z: -2.58, yaw: 0 }, com: { x: B - 1.35, z: 0.02, yaw: -20 }, noi: { x: B + 2.55, z: 0.12, yaw: -30 }, doozie: { x: B + 1.42, z: 0.0, yaw: -25 }, cunbo: { x: B - 3.25, z: 0.05, yaw: 40 } },
      beats: [
        { voice: 'banang', speaker: 'Chú Ba Nắng', text: 'Chào mấy đứa! Bột năng trộn thịt tôm xay, tráng thật mỏng, hấp cho chín, rồi chú trải lên giàn tre để phơi nắng.',
          do: [['pose', 'banang', 'wave', [B - 1.9, 3], true], ['delay', 2600, ['pose', 'banang', 'pointAt', [B - 2.6, 0.4], true]], ['delay', 700, ['pose', 'com', 'wave', [B - 1.4, 3]]], ['delay', 1300, ['pose', 'cout', 'wave', [B + 2.1, 3]]]] },
        { voice: 'banang', speaker: 'Chú Ba Nắng', text: 'Mặt trên khô rồi mà mặt dưới còn ẩm. Bé chạm từng miếng để lật bánh giúp chú, cho cả hai mặt đều được tắm nắng nhé!',
          do: [['pose', 'banang', 'pointAt', [B - 2.3, 0.4], true]],
          interactive: { type: 'tap', hint: '👆 Chạm từng miếng bánh để lật', focus: { target: [B - 2.1, 0.74, -1.1], yaw: 0, pitch: 24, dist: 2.15, fov: 40 }, settleMs: 1100, targets: LAT, onDone: [['pose', 'banang', 'clap', [B - 2, 3]]], doneText: '☀️ Lật đều rồi, mặt nào cũng có nắng!' } },
        { voice: 'banang', speaker: 'Chú Ba Nắng', text: 'Phơi cũng phải khéo! Ít nắng thì bánh còn ướt, quá nắng thì khô kiệt. Bé giữ nút, thả ra khi mặt trời tới chỗ vừa khô nhé!',
          do: [['walk', 'banang', [B - 0.42, -2.05], [B - 0.1, 3], 1.8], ['walk', 'com', [B - 0.95, -0.95], [B - 0.3, 2.0], 1.5], ['walk', 'doozie', [B + 2.5, 0.05], [B + 1.6, 1.4], 1.5], ['delay', 1300, ['pose', 'banang', 'pointAt', [B + 0.3, 0.6], true]]],
          interactive: { type: 'hold', label: '☀️ Giữ để phơi', window: [0.38, 0.66], ms: 4200, hint: '👇 Giữ, thả ở vạch xanh', focus: { target: [B + 0.35, 0.80, -1.1], yaw: 0, pitch: 11, dist: 2.45, fov: 40 },
            drive: [['move', 'thuoc/kim', [0.7, 0, 0], [-0.7, 0, 0]], ...[0.16, 0.27, 0.38, 0.86, 0.98].map((k, i) => ['size', `mau/g${i}`, 1 - 1 / k, 1])], during: [['emit', 'steam', { at: 'mau', d: [0, 0.38, 0] }, { n: 1, area: [0.12, 0.03, 0.02] }]], duringMs: 420,
            early: '💧 Bánh còn ướt, phơi thêm chút nữa nhé!', late: '🏜️ Khô kiệt mất rồi, thử miếng khác nhé!', onDone: [['pose', 'banang', 'cheer', [B - 0.2, 3]], ['emit', 'sparkle', { at: 'mau', d: [0, 0.3, 0.08] }, { n: 12 }]], doneText: '🌤️ Vừa khô! Bên trong còn chút xíu nước.' } },
        { voice: 'com', speaker: 'Cốm', text: 'Mình thử cho công bằng nha: ba miếng cùng mẻ bột, cùng cỡ, chỉ khác độ khô. Bé xếp mỗi miếng vào đúng đĩa của nó nhé!',
          do: [['hide', 'mau'], ['hide', 'thuoc'], ...DIA.flatMap(([d, p]) => [['show', d], ['show', p]]), ['pose', 'com', 'pointAt', [B - 0.1, 0.8], true], ['face', 'banang', [B - 0.1, 3]]],
          interactive: { type: 'drag', hint: '👆 Có giọt nước: ướt. Màu nhạt: khô kiệt', focus: { target: [B + 0.35, 0.72, -1.05], yaw: 0, pitch: 20, dist: 2.25, fov: 40 }, settleMs: 600,
            items: [['kiet', 0.603], ['vua', 0], ['uot', -0.603]].map(([prop, x]) => ({ prop, to: { at: 'banthu', d: [x, 0.05, -0.1] }, rot: [14, 0, 0], size: 76, goalSize: 80 })), onDone: [['emit', 'sparkle', 'dia2', { n: 10 }], ['pose', 'com', 'clap', [B - 0.2, 2]]], doneText: '🍽️ Ba đĩa, ba độ khô khác nhau!' } },
        { voice: 'cout', speaker: 'Cô Út Phồng', text: 'Cô thả cả ba vào cùng một chảo, cùng một lúc. Dầu nóng để cô lo. Mấy đứa ra sau vạch vàng rồi hãy gọi cô nhé!',
          do: [...LENDIA(0), ['pose', 'cout', 'wave', [B + 2.1, 3], true], ['walk', 'com', [B + 0.75, 0.05], [B + 1.2, 1.4], 1.7], ['walk', 'doozie', [B + 3.15, 0.0], [B + 2.7, 1.4], 1.9], ['walk', 'noi', [B + 1.45, 0.3], [B + 1.7, 2], 1.6], ['walk', 'cunbo', [B + 2.55, 0.45], [B + 2.4, 3], 2.6]],
          interactive: { type: 'button', label: '🙋 Con đứng sau vạch rồi, cô ơi!', runningText: '🍤 Xèo xèo... một, hai, ba...', ms: 5200, focus: { target: [B + 2.4, 0.86, -1.4], yaw: 0, pitch: 15, dist: 2.45, fov: 40, up: 0.04 },
            do: [...BA.map(([p, x, z]) => ['put', p, { at: 'bepsan', d: [x, CAO + 0.045, z] }, [0, 0, 0], 700]), ...VOT('bepsan', 'vot2', BA, THAP, 600).map((c) => ['delay', 1000, c]), ['delay', 1650, ['emit', 'bubbles', { at: 'bepsan', d: [0, 0.14, 0.05] }, { ms: 2200, rate: 32, area: [0.24, 0.01, 0.2] }]], ['delay', 1700, ['emit', 'steam', { at: 'bepsan', d: [0, 0.2, 0] }, { ms: 2200, rate: 9, area: [0.2, 0.02, 0.15] }]],
              ...NO2(1100).map((c) => ['delay', 2300, c]), ...VOT('bepsan', 'vot2', BA, CAO, 650).map((c) => ['delay', 3900, c]), ['delay', 4400, ['pose', 'doozie', 'gasp', [B + 2.7, 2]]], ['delay', 4400, ['pose', 'com', 'gasp', [B + 1.2, 2]]]],
            onDone: [['fx', { at: 'bepsan', d: [0, 0.6, 0.1] }]], doneText: '👀 Miếng vừa khô nở bung!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Lạ ghê! Miếng vừa khô nở to nhất, miếng ướt nở chút xíu, miếng khô kiệt nằm im. Bạn gió này kén chọn quá! Để tớ mở nắp, nhìn vào bên trong!',
          focus: { target: [B + 0.72, 0.74, -0.9], yaw: 0, pitch: 13, dist: 2.7, fov: 40, up: 0.12 },
          do: [...DIA.map(([d]) => ['show', d]), ['pose', 'banang', 'idle', [B - 0.1, 3]], ['hide', 'mau'], ['hide', 'thuoc'], ['show', 'uot'], ['show', 'vua'], ['show', 'kiet'], ...NO2(0), ...LENDIA(900), ['stop', 'bubbles'], ['walk', 'noi', [B + 1.8, -0.45], [B + 1.3, 2.4], 1.5], ['delay', 900, ['pose', 'noi', 'pointAt', [B + 1.1, 1.0], true]], ['delay', 4600, ['pose', 'noi', 'cheer', [B + 1.3, 3], true]], ['delay', 4700, ['rattle', 1300]], ['walk', 'com', [B - 0.95, -0.7], [B - 0.1, 2.0], 1.8], ['walk', 'doozie', [B + 2.6, 0.1], [B + 1.9, 2], 1.6]] },
      ] },
    { id: 's3', title: 'Bên trong miếng bánh', zone: 'c', light: 'day',
      camera: { target: [C, 1.22, -0.6], yaw: 0, pitch: 7, dist: 6.4, fov: 41 }, close: { target: [C, 0.98, -0.8], yaw: 0, pitch: 7, dist: 5.0, fov: 41 },
      startActors: { noi: { x: C, z: 0.2, yaw: 0 }, com: { x: C - 2.0, z: -0.25, yaw: 40 }, doozie: { x: C + 2.0, z: -0.25, yaw: -40 }, cunbo: { x: C - 2.85, z: 0.15, yaw: 40 }, cout: { x: C + 2.85, z: -0.5, yaw: -30 } }, setup: [['call', 'banh', 'dau'], ...BEPNGUOI],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Hơi nước của tớ phóng to được mọi thứ. Mọi người đứng xa ra nào! Lốc cốc, lốc cốc, to lên nào!',
          do: [['pose', 'noi', 'cheer', [C, 3], true], ['rattle', 1100], ['delay', 1100, ['lid', 1, 350]], ['delay', 1200, ['emit', 'steam', 'noi/top', { ms: 2600, rate: 26 }]], ['delay', 1500, ['emit', 'steam', { at: 'bep', d: [0, 0.4, 0.3] }, { ms: 1700, rate: 34, area: [0.9, 0.2, 0.3] }]],
            ['delay', 1900, ['call', 'banh', 'dau']], ['delay', 1950, ['size', 'bigbanh', 1, 1200, 0.05]], ['delay', 1950, ['show', 'bigbanh']],
            ['delay', 3300, ['fx', { at: 'bep', d: [0, 1.1, 0.5] }]], ['delay', 3400, ['pose', 'com', 'gasp', [C - 1.2, 1]]], ['delay', 3400, ['pose', 'doozie', 'gasp', [C + 1.2, 1]]], ['delay', 4200, ['lid', 0, 500]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Đây là miếng bánh khô cắt đôi. Mấy búi dây trắng là tinh bột, cuộn chặt và cứng. Kẹt ở giữa là những giọt nước tí xíu!',
          focus: { target: [C - 0.3, 0.56, -0.85], yaw: 0, pitch: 7, dist: 2.6, fov: 40, up: 0.03 },
          do: [['show', 'bigbanh'], ['walk', 'noi', [C + 2.55, 0.3], [C + 1.4, 2], 2.4], ['walk', 'com', [C - 1.68, -0.35], [C - 0.9, 1.2], 1.6], ['walk', 'doozie', [C + 1.72, -0.4], [C + 0.9, 1.2], 1.6], ['delay', 900, ['pose', 'com', 'pointAt', [C - 0.8, 0.7], true]], ['delay', 4300, ['call', 'banh', 'lac']]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Khi còn nguội, giọt nước chỉ lắc lư thôi. Bé kéo cho bếp nóng dần lên, rồi nhìn mấy búi dây bột đổi ra sao nhé!',
          do: [['show', 'bigbanh'], ['pose', 'doozie', 'pointAt', [C + 0.8, 0.8], true], ['delay', 900, ['call', 'banh', 'lac']]],
          interactive: { type: 'slider', from: '❄️', to: '🔥', hint: '👆 Kéo cho bếp nóng dần lên', goal: 0.95, focus: { target: [C + 0.28, 0.60, -0.85], yaw: 0, pitch: 7, dist: 2.65, fov: 40, up: 0.05 },
            drive: [['glow', 'bep/nong', 0.8, 0, '#ff5a2c'], ['turn', 'bep/kim', [0, 0, -58], [0, 0, 58]], ['size', 'bigbanh/cuon', [1, 1, 0.01], [1, 1, 1]], ...O.flatMap(([i, r]) => [['size', `bigbanh/m${i}${r}`, [1, K0, 1], [1, K0, 0.01]], ['glow', `bigbanh/o${i}${r}`, 0.13, 0, NONG]])],
            onDone: [['call', 'banh', 'nong'], ['call', 'banh', 'lac'], ['emit', 'steam', { at: 'bep', d: [0, 0.75, 0] }, { ms: 1500, rate: 10, area: [0.8, 0.05, 0.2] }]], doneText: '♨️ Dây bột mềm ra, dẻo và bóng!' } },
        { voice: 'cout', speaker: 'Cô Út Phồng', text: 'Nóng lên, nước hóa thành hơi, đòi chui ra mà bột dẻo giữ lại. Bé chạm mỗi cột hai lần, xem hơi nước thổi phồng bánh nhé!',
          do: [['show', 'bigbanh'], ...BEPNONG, ['call', 'banh', 'nong'], ['walk', 'noi', [C + 3.35, 0.25], [C + 2.2, 2], 1.6], ['walk', 'doozie', [C + 2.75, -0.15], [C + 1.6, 1.4], 1.6], ['walk', 'cout', [C + 1.82, -0.45], [C + 1.2, 1.6], 1.6], ['delay', 1100, ['pose', 'cout', 'pointAt', [C + 1.0, 0.9], true]]],
          interactive: { type: 'tap', hint: '👆 Chạm mỗi cột hai lần', settleMs: 1700, focus: { target: [C + 0.28, 0.97, -0.85], yaw: 0, pitch: 7, dist: 3.35, fov: 40, up: 0.05 },
            targets: COT.map((i) => ({ at: `bigbanh/g${i}1`, times: 2, size: 104, each: [['call', 'banh', 'no', i]] })), onDone: [['pose', 'com', 'cheer', [C - 1.2, 2]], ['emit', 'steam', { at: 'bep', d: [0, 1.6, 0] }, { ms: 2000, rate: 14, area: [0.8, 0.05, 0.2] }], ['fx', { at: 'bep', d: [0, 1.5, 0.5] }]], doneText: '🎈 Buồng nối buồng, bánh cao gấp mấy lần!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Giờ mình quạt cho nguội! Hơi nước bay đi, vách bột cứng lại, để lại thật nhiều buồng trống. Vì thế bánh mới giòn rụm đó!',
          do: [['show', 'bigbanh'], ['call', 'banh', 'het'], ...BEPNONG, ['show', 'quat'], ['walk', 'cout', [C + 2.75, -0.5], [C + 1.8, 1.6], 1.6], ['walk', 'doozie', [C + 1.78, -0.2], [C + 1.1, 1.5], 1.6], ['hold', 'doozie', 'quat', { offset: [0.24, 0.06, 0.12] }], ['delay', 1200, ['pose', 'doozie', 'holdShow', [C + 1.0, 1.6], true]]],
          interactive: { type: 'swipe', hint: '👆 Vuốt qua lại để quạt nguội', at: { at: 'bep', d: [0, 0.85, 0.4] }, size: 230, need: 1200, focus: { target: [C + 0.28, 0.97, -0.85], yaw: 0, pitch: 7, dist: 3.35, fov: 40, up: 0.05 },
            drive: [['glow', 'bep/nong', 0, 0.8, '#ff5a2c'], ['turn', 'bep/kim', [0, 0, 58], [0, 0, -58]], ...O.map(([i, r]) => ['glow', `bigbanh/o${i}${r}`, 0.26, 0.08, TRANG])], during: [['turn', 'quat/quat', [0, 0, -26], 150, [0, 0, 26]], ['delay', 160, ['turn', 'quat/quat', [0, 0, 26], 150, [0, 0, -26]]], ['emit', 'steam', { at: 'bep', d: [0, 1.5, 0.2] }, { n: 3, area: [0.8, 0.06, 0.1] }]], duringMs: 330,
            onDone: [['turn', 'quat/quat', [0, 0, 0], 200], ['emit', 'sparkle', { at: 'bep', d: [0, 1.0, 0.5] }, { n: 18, area: [0.9, 0.5, 0.1] }], ['pose', 'com', 'clap', [C - 1.2, 2]]], doneText: '🍤 Nguội rồi, vách bánh cứng và giòn!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'À, chẳng có bạn gió nào trong chảo cả! Chính giọt nước hóa thành hơi, thổi bánh từ bên trong. Hơi nước giống tớ mà tớ không nhận ra!',
          do: [['show', 'bigbanh'], ['call', 'banh', 'het'], ['call', 'banh', 'trang'], ...BEPNGUOI, ['drop', 'doozie'], ['hide', 'quat'], ['walk', 'noi', [C + 0.1, 0.25], [C + 0.1, 3], 3.0], ['delay', 1600, ['pose', 'noi', 'cheer', [C + 0.1, 3], true]], ['delay', 4500, ['lid', 0.7, 300]], ['delay', 4500, ['emit', 'steam', 'noi/top', { n: 14 }]], ['delay', 5600, ['lid', 0, 300]], ['delay', 800, ['rattle', 900]], ['pose', 'com', 'clap', [C - 1.2, 3]], ['walk', 'doozie', [C + 1.75, -0.2], [C + 1.4, 3], 1.5, 'cheer']] },
      ] },
    { id: 's4', title: 'Rắc một cái, giòn tan!', zone: 'a', light: 'dusk',
      camera: { target: [A + 0.45, 1.06, -0.4], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 0.3, 0.84, -0.3], yaw: 0, pitch: 6, dist: 4.3, fov: 41 },
      startActors: { cout: { x: A - 1.5, z: -2.2, yaw: 0 }, com: { x: A + 0.3, z: -0.2, yaw: -10 }, doozie: { x: A + 3.45, z: -0.1, yaw: -35 }, noi: { x: A + 2.05, z: 0.02, yaw: 15 }, cunbo: { x: A - 2.55, z: 0.15, yaw: 40 } },
      setup: [['hide', 'robanh'], ['hide', 'mieng'], ['hide', 'chien1'], ['hide', 'chien2'], ['hide', 'vot1'], ['show', 'mamno'], ['show', 'be1'], ['show', 'be2'], ['show', 'be3'], ['show', 'batcun']],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ về sửa hình đây! Bé lau hơi nước giúp tớ, xem ai đã thổi phồng miếng bánh nhé!',
          focus: { target: [A + 2.7, 0.70, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 }, do: [['pose', 'noi', 'pointAt', [A + 2.7, 0.8], true], ['face', 'doozie', [A + 2.8, 1.5]]],
          interactive: { type: 'erase', doneText: '🍤 Kính sáng rồi, hình đúng hiện ra!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Giọt nước nhỏ gặp nóng thì hóa thành hơi, thổi bột dẻo phồng lên. Có miếng nở to gấp hai, gấp ba. Phải còn vừa đủ nước mới được!',
          focus: { target: [A + 2.75, 0.70, -0.5], yaw: 0, pitch: 5, dist: 2.7, fov: 40, up: 0.05 }, do: [['kinh', 'ro'], ['pose', 'doozie', 'pointAt', [A + 2.7, 1.0], true], ['pose', 'noi', 'clap', [A + 2.2, 3]]] },
        { voice: 'cout', speaker: 'Cô Út Phồng', text: 'Bánh nguội rồi, giờ mới cầm được. Bạn nào dị ứng tôm hay trứng thì nhớ hỏi người lớn trước. Bé chạm để bẻ bánh, nghe tiếng rắc nhé!',
          do: [['kinh', 'ro'], ['pose', 'cout', 'pointAt', [A - 1.3, 0.6], true], ['walk', 'noi', [A + 1.5, 0.15], [A + 0.8, 3], 1.4]],
          interactive: { type: 'tap', hint: '👆 Chạm từng miếng để bẻ đôi', focus: { target: [A - 1.35, 0.76, -1.3], yaw: 0, pitch: 18, dist: 2.2, fov: 40 }, settleMs: 1200,
            targets: [1, 2, 3].map((k) => ({ at: `be${k}`, size: 76, do: [['move', `be${k}/trai`, [-0.04, 0.012, 0], 160], ['turn', `be${k}/trai`, [0, 0, 16], 160], ['move', `be${k}/phai`, [0.04, 0.012, 0], 160], ['turn', `be${k}/phai`, [0, 0, -16], 160], ['emit', 'star', { at: `be${k}`, d: [0, 0.08, 0.03] }, { n: 5 }], ['emit', 'dust', { at: `be${k}`, d: [0, 0.05, 0.03] }, { n: 5, area: [0.03, 0.01, 0.03] }]] })),
            onDone: [['pose', 'cout', 'clap', [A - 1.4, 3]], ['pose', 'com', 'cheer', [A - 0.5, 2]]], doneText: '🍤 Rắc, rắc, rắc! Giòn tan!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Bánh này mặn nên Bơ có bát bánh riêng rồi. Lần sau thấy người lớn chiên bánh, mình nên đứng ở đâu nhỉ?',
          focus: { target: [A - 1.35, 0.66, -0.4], yaw: 0, pitch: 7, dist: 3.0, fov: 40, up: 0.05 },
          do: [['walk', 'cunbo', [A - 1.85, 0.1], [A - 1.7, 3], 1.5], ['delay', 900, ['pose', 'cunbo', 'wave', [A - 1.7, 3], true]]],
          interactive: { type: 'pick', hint: '🔥 Khi người lớn chiên bánh...', options: ['Sát bếp cho dễ nhìn', 'Sau vạch, xa chảo dầu'], answer: 1, wrong: '🤔 Sát bếp dễ bị dầu bắn lắm. Chọn lại nhé!', doneText: '🛟 Đúng rồi, đứng xa là an toàn!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Đèn bên sông đã sáng, cả nhóm ăn bánh giòn rôm rốp. Bé trả lời hai câu hỏi nhỏ để nhận Thẻ Bí Kíp bánh phồng nhé!',
          do: [['walk', 'doozie', [A + 2.1, 0.1], [A + 1.6, 3], 1.6], ['pose', 'com', 'cheer', [A - 0.3, 4]], ['pose', 'noi', 'cheer', [A + 1.2, 4]], ['pose', 'cout', 'wave', [A - 1.2, 4]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Cái gì thổi miếng bánh phồng lên?', options: ['Bạn gió trong chảo', 'Giọt nước hóa thành hơi', 'Cô Út thổi thật mạnh'], answer: 1, praise: '🎉 Đúng rồi! Hơi nước thổi bánh từ bên trong!', hint: 'Nhớ mấy giọt nước xanh trong miếng bánh khổng lồ nhé!' },
            { q: 'Trong ba miếng, miếng nào nở to nhất?', options: ['Miếng còn ướt', 'Miếng khô kiệt', 'Miếng vừa khô'], answer: 2, praise: '🎉 Giỏi lắm! Còn vừa đủ nước thì nở đẹp nhất!', hint: 'Nhớ ba chiếc đĩa ở sân phơi của chú Ba Nắng nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Nghe nói vườn bên kia có món gì nâu nâu, vừa nằm trong lòng bàn tay đã tan chảy. Hẹn bé chương sau nhé, lốc cốc!',
          do: [['walk', 'com', [A - 0.45, -0.1], [A - 0.2, 3], 1.5], ['walk', 'noi', [A + 0.75, 0.25], [A + 0.7, 3], 1.5], ['delay', 900, ['rattle', 1300]], ['delay', 2400, ['pose', 'noi', 'cheer', [A + 0.7, 3], true]], ['delay', 1500, ['pose', 'com', 'clap', [A - 0.2, 3]]], ['pose', 'cunbo', 'cheer', [A - 1.7, 3]], ['delay', 1500, ['fx', [A + 0.5, 1.4, 0.3]]], ['delay', 1600, ['emit', 'confetti', [A + 0.5, 1.9, 0.1], { n: 26, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
