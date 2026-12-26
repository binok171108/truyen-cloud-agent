// Chương 18 · Bột bắp kỳ lạ vừa rắn vừa lỏng (hạt bột chen nhau trong nước). Nguồn: facts/ch18.md
// Ba khu trên một lối đi đất: a xưởng Đảo Thủ Công của cô Hồ (x -12,5) · b ruộng và kho bắp của bác Râu Bắp (x 0) · c hồ bột khổng lồ giữa sân rơm (x 12,5)
const A = -12.5, B = 0, C = 12.5, MAT = 0.76;
const L7 = [0, 1, 2, 3].map((j) => `ho/b10_${j}`), R8 = [0, 1, 2, 3].map((j) => `ho/b11_${j}`);
// ấn chậm: các cột hạt dạt sang hai bên, khe giữa mở ra cho thìa (khe giữa các cột hẹp lại nhưng hạt không chạm vào nhau)
const COT = [...L7.map((n) => [n, -0.17]), ...R8.map((n) => [n, 0.17]), ...[9, 8, 7, 6, 5, 4, 3, 2, 1, 0].flatMap((i, q) => { const d = 0.1545 - 0.0155 * q; return [[`ho/k${i}`, -d], [`ho/k${21 - i}`, d]]; })];
const DAT = COT.map(([n, d]) => ['move', n, [d, 0, 0], [d / 2, 0, 0]]), HE = COT.map(([n, d]) => ['move', n, [d / 2, 0, 0], 900]);
const VE = (ms) => DAT.map(([op, n]) => [op, n, [0, 0, 0], ms]);
// gõ nhanh: hạt dưới thìa dồn lại, chỗ cứng sáng lên lan xuống rồi rã ra ngay
const KET = [3, 2, 1, 0].flatMap((j, q) => { const dy = [-0.002, -0.008, -0.014, -0.020][j], t = 110 + q * 90; return [[`ho/b10_${j}`, 0.016], [`ho/b11_${j}`, -0.016]].flatMap(([n, dx]) => [
  ['delay', t, ['move', n, [dx, dy, 0], 90]], ['delay', t, ['glow', n, 0.75, 90, 0, '#ffb429']], ['delay', 1150, ['move', n, [0, 0, 0], 420]], ['delay', 1150, ['glow', n, 0, 420, 0.75, '#ffb429']]]); });
const GO = [['move', 'thiato/t', [0, -0.315, 0], 110], ...KET, ['delay', 110, ['emit', 'star', { at: 'homau', d: [0, 0.72, 0.45] }, { n: 5 }]], ['delay', 1000, ['move', 'thiato/t', [0, 0, 0], 420]]];
const SANG = (ns) => ns.flatMap((n) => [['delay', 240, ['glow', n, 0.75, 120, 0, '#ffb429']], ['delay', 240, ['move', n, [0, -0.004, 0], 100]], ['delay', 1200, ['glow', n, 0, 450, 0.75, '#ffb429']], ['delay', 1200, ['move', n, [0, 0, 0], 300]]]);
const CHAY = [[-1.2, ['ho/k2', 'ho/k3']], [-0.6, ['ho/k6', 'ho/k7']], [0, [...L7, ...R8]], [0.6, ['ho/k14', 'ho/k15']], [1.2, ['ho/k18', 'ho/k19']]].map(([x, ns]) => ({ at: [C + x, MAT + 0.02, -1.05], size: 84,
  do: [['call', 'buoc', 'com', 0.05], ['walk', 'com', [C + x, -1.3], [C + x + 0.8, 0.6], 3.2], ['delay', 200, ['emit', 'star', [C + x, MAT + 0.05, -1.0], { n: 3 }]], ...SANG(ns)] }));
const DACO = [['hide', 'chau/dongbot'], ['hide', 'chau/nuoc'], ['show', 'chau/dich'], ['show', 'thia'], ['hide', 'cocbot1/ruot'], ['hide', 'cocbot2/ruot'], ['hide', 'cocnuoc/ruot']];   // chậu đã khuấy xong
export const CHAPTER_SCRIPT = {
  n: 18, id: 'bephoahoc-ch18', v: 1, icon: '🥣', title: 'Bột bắp kỳ lạ vừa rắn vừa lỏng',
  lesson: 'Gõ nhanh, hạt bột chen nhau nên cứng. Ấn chậm, hạt kịp nhường đường nên mềm. Chơi xong gói lại bỏ thùng rác, nhớ rửa tay nhé!',
  cast: [['coho', 'Cô Hồ', 1.14], ['raubap', 'Bác Râu Bắp', 1.16]],
  calls: {
    // chân lên xuống bậc êm hơn; đứng yên trên mặt bột thì lún dần (không quá mắt cá)
    chan: ({ cast, world }) => { for (const id of ['com', 'noi']) { const a = cast.actors[id]; if (!a || a.__chan) continue; a.__chan = true; let p = null;
      a.heightFn = (x, z) => { let h = world.heightFn(x, z); const t = performance.now(); if (Math.abs(h - MAT) < 0.01 && Math.abs(x - C) < 1.7) h -= Math.min(a.__lun || 0, Math.max(0, (t - (a.__t0 || t) - 600) / 1000 * 0.028));
        const d = p ? Math.min(0.05, (t - p.t) / 1000) * 3.2 : 0, y = !p || Math.hypot(x - p.x, z - p.z) > 0.9 ? h : p.y + Math.max(-d, Math.min(d, h - p.y)); p = { x, z, t, y }; return y; }; } },
    buoc: ({ cast }, id, lun) => { const a = cast.actors[id]; if (a) { a.__t0 = performance.now(); a.__lun = lun; } },
  },
  props: {
    chau: { zone: 'a', scale: 1.15, at: { at: 'ban', d: [0, 0.018, 0.04] }, off: ['nuoc', 'dongbot', 'dich'] },
    thia: { zone: 'a', scale: 1.15, at: { at: 'ban', d: [0, 0.018, 0.04] }, hidden: true },
    cocbot1: { zone: 'a', scale: 1.35, at: { at: 'ban', d: [-0.86, 0.01, 0.12] } }, cocbot2: { zone: 'a', scale: 1.35, at: { at: 'ban', d: [-0.54, 0.018, 0.12] } }, cocnuoc: { zone: 'a', scale: 1.35, at: { at: 'ban', d: [0.62, 0.018, 0.12] } },
    goi: { zone: 'a', scale: 1.4, at: { at: 'ban', d: [0.55, 0.018, 0.1] }, hidden: true }, thungrac: { zone: 'a', at: [A + 2.75, 0.05, -0.95], rot: [0, -12, 0] },
    coi: { zone: 'b', at: 'gocxay', off: ['dong'] }, thau: { zone: 'b', at: [B - 1.55, 0.02, -0.55], off: ['sua'] },
    chaunuoc: { zone: 'b', scale: 1.1, at: { at: 'banthu', d: [-0.42, 0, 0.04] } }, chaubot: { zone: 'b', scale: 1.1, at: { at: 'banthu', d: [0.42, 0, 0.04] }, off: ['cuc'] },
    thia1: { zone: 'b', model: 'thiago', scale: 1.1, at: { at: 'banthu', d: [-0.42, 0.33, 0.04] }, hidden: true }, thia2: { zone: 'b', model: 'thiago', scale: 1.1, at: { at: 'banthu', d: [0.42, 0.33, 0.04] }, hidden: true },
    nambot: { zone: 'b', scale: 1.1, at: [B + 0.2, 0.5, 0.3], hidden: true, off: ['chay', 'bet'], hold: { socket: 'FRONT', offset: [0, 0.03, 0.2] } }, khayhung: { zone: 'b', at: [B + 0.1, 0.01, 0.42], hidden: true, off: ['vung'] },
    ho: { zone: 'c', at: 'homau', hidden: true, glass: ['vach'] }, thiato: { zone: 'c', at: { at: 'homau', d: [0, 0.98, 0.4] }, hidden: true },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['chauHoa', -16.02, 1.23, -14, 1.14], ['gioTao', -9.72, 1.36, -37, 0.95], ['tho', -15.85, -2.16, 26, 0.98], ['duongXi', -17.8, -1.82, 1, 1.05], ['namDo', -16.75, -1.74, 12, 0.94], ['chauHoa', -15.68, -0.77, 4, 1.01], ['gioTao', -15.01, -2.63, 3, 1], ['duongXi', -3, 1.39, -35, 1.06], ['biNgo', 2.68, 1.23, -2, 1.06], ['duongXi', 9.03, 1.3, -14, 1.1], ['biNgo', 15.41, 1.28, 0, 1.12], ['namDo', 17.43, -0.45, 0, 1.06], ['namDo', 16.44, -1.4, -14, 1.14], ['gioTao', 16.3, -2.8, 9, 1.08]],
  butterflies: [['Vang', -13.61, 0.99, -0.6, 0.55, 1.1], ['Hong', -10.54, 1.09, -0.58, 0.55, 0.8], ['Hong', -4.2, 1.35, -1.5, 0.45, 0.7], ['Vang', 4.6, 1.3, -1.4, 0.45, 1], ['Vang', 9.3, 1.3, -1.6, 0.4, 0.8], ['Xanh', 16.6, 1.35, -1.6, 0.4, 0.8]],
  scenes: [
    { id: 's1', title: 'Chậu bột biết giữ thìa', zone: 'a', light: 'morning',
      camera: { target: [A + 0.1, 1.1, -0.5], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [A + 0.5, 0.84, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { coho: { x: A + 1.2, z: -1.9, yaw: -8 }, com: { x: A - 0.55, z: -0.45, yaw: 35 }, noi: { x: A + 1.75, z: -0.3, yaw: -20 }, doozie: { x: A + 2.55, z: -0.1, yaw: -35 }, cunbo: { x: A - 1.3, z: 0.05, yaw: 45 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Trên Đảo Thủ Công có xưởng của cô Hồ, lúc nào cũng đầy diều và chong chóng. Hôm nay, cô bày ra một thứ bột trắng tinh, mịn như phấn.',
          do: [['pose', 'coho', 'wave', [A + 0.9, 3]], ['delay', 1200, ['pose', 'com', 'wave', [A - 0.3, 3]]], ['delay', 2600, ['rattle', 1000]], ['delay', 4000, ['pose', 'coho', 'pointAt', [A + 0.2, 0.5]]]] },
        { voice: 'coho', speaker: 'Cô Hồ', text: 'Đây là bột bắp. Bột này để chơi, mình không nếm nhé! Bé đổ giúp cô hai cốc bột vào chậu, rồi tới một cốc nước.',
          do: [['pose', 'coho', 'holdShow', [A + 0.9, 3], true], ['walk', 'com', [A - 0.75, -0.3], [A + 0.2, 1.2], 1.4]],
          interactive: { type: 'drag', seq: true, hint: '👆 Kéo hai cốc bột, rồi cốc nước vào chậu', focus: { target: [A + 0.65, 0.88, -1.2], yaw: 0, pitch: 17, dist: 2.3, fov: 40 }, settleMs: 1100,
            items: [
              { prop: 'cocbot1', to: { at: 'chau', d: [-0.27, 0.25, 0.02] }, rot: [0, 0, -72], size: 84, do: [['hide', 'cocbot1/ruot'], ['size', 'chau/dongbot', 0.72, 350, 0.1], ['emit', 'dust', { at: 'chau', d: [0, 0.12, 0] }, { n: 4 }], ['delay', 500, ['put', 'cocbot1', { at: 'ban', d: [-0.86, 0.01, 0.12] }, [0, 0, 0], 450]]] },
              { prop: 'cocbot2', to: { at: 'chau', d: [-0.27, 0.25, 0.02] }, rot: [0, 0, -72], size: 84, do: [['hide', 'cocbot2/ruot'], ['size', 'chau/dongbot', 1, 350, 0.72], ['emit', 'dust', { at: 'chau', d: [0, 0.14, 0] }, { n: 4 }], ['delay', 500, ['put', 'cocbot2', { at: 'ban', d: [-0.54, 0.018, 0.12] }, [0, 0, 0], 450]]] },
              { prop: 'cocnuoc', to: { at: 'chau', d: [0.27, 0.25, 0.02] }, rot: [0, 0, 72], size: 84, do: [['hide', 'cocnuoc/ruot'], ['emit', 'pour', { at: 'chau', d: [0.1, 0.24, 0.02] }, { ms: 700, rate: 40 }], ['delay', 300, ['show', 'chau/nuoc']], ['delay', 300, ['size', 'chau/nuoc', 1, 500, [0.6, 1, 0.6]]], ['delay', 800, ['put', 'cocnuoc', { at: 'ban', d: [0.62, 0.018, 0.12] }, [0, 0, 0], 450]]] },
            ], doneText: '🥣 Hai cốc bột, một cốc nước, vừa đúng!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Giờ mình khuấy thật chậm, cho nước len vào khắp nơi. Bé xoay ngón tay theo cái thìa nhé!',
          do: [['hide', 'cocbot1/ruot'], ['hide', 'cocbot2/ruot'], ['hide', 'cocnuoc/ruot'], ['show', 'chau/dongbot'], ['show', 'chau/nuoc'], ['show', 'thia'], ['size', 'thia', 1, 300, 0.3], ['pose', 'com', 'pointAt', [A + 0.3, 0.6], true], ['pose', 'coho', 'clap', [A + 0.9, 3]]],
          interactive: { type: 'spin', hint: '👆 Xoay tròn ngón tay để khuấy chậm', at: { at: 'chau', d: [0, 0.12, 0] }, size: 180, turns: 2.5, focus: { target: [A + 0.75, 0.82, -1.2], yaw: 0, pitch: 24, dist: 1.8, fov: 40 },
            drive: [['turn', 'thia/q', [0, -900, 0], [0, 0, 0]], ['size', 'chau/dongbot', [1, 0.05, 1], [1, 1, 1]], ['move', 'chau/dich', [0, 0, 0], [0, -0.022, 0]]], steps: [{ at: 0.02, do: [['show', 'chau/dich']] }, { at: 0.93, do: [['hide', 'chau/dongbot'], ['hide', 'chau/nuoc']] }],
            onDone: [...DACO, ['emit', 'sparkle', { at: 'chau', d: [0, 0.15, 0] }, { n: 8 }]], doneText: '🥛 Bột sánh mịn, chảy êm như kem lỏng!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Chậm quá, để tớ khuấy vèo một cái cho xong! Ơ... ơ kìa! Bột cứng đơ, giữ chặt cái thìa của tớ rồi!',
          focus: { target: [A + 1.1, 0.72, -0.8], yaw: 0, pitch: 9, dist: 2.9, fov: 40, up: 0.03 },
          do: [...DACO, ['walk', 'noi', [A + 1.62, -0.42], [A + 0.9, 0.8], 1.8, 'reachTouch'], ['delay', 1100, ['spin', 'thia/q', 'y', -900, 650]], ['delay', 1900, ['spin', 'thia/q', 'y', 0]], ['delay', 1950, ['turn', 'thia/q', [0, 0, 0], 120]],
            ['delay', 2050, ['turn', 'chau', [0, 0, -7], 140]], ['delay', 2050, ['turn', 'thia', [0, 0, -7], 140]], ['delay', 2250, ['turn', 'chau', [0, 0, 5], 200, [0, 0, -7]]], ['delay', 2250, ['turn', 'thia', [0, 0, 5], 200, [0, 0, -7]]], ['delay', 2500, ['turn', 'chau', [0, 0, 0], 220, [0, 0, 5]]], ['delay', 2500, ['turn', 'thia', [0, 0, 0], 220, [0, 0, 5]]],
            ['delay', 2100, ['rattle', 1600]], ['delay', 2700, ['pose', 'noi', 'gasp', [A + 1.3, 3], true]], ['delay', 2300, ['pose', 'coho', 'gasp', [A + 0.9, 3]]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tớ hiểu rồi! Có ông phù thủy nào làm phép, biến bột thành đá để trêu tớ. Tớ vẽ ngay lên Kính Mờ Bếp đây!',
          focus: { target: [A - 2.4, 0.72, -0.5], yaw: 0, pitch: 5, dist: 3.0, fov: 40, up: 0.05 },
          do: [...DACO, ['walk', 'cunbo', [A - 3.55, 0.0], [A - 2.9, 2], 2.2], ['walk', 'noi', [A - 1.95, -0.3], [A - 2.4, 3], 3.0], ['delay', 1700, ['pose', 'noi', 'pointAt', [A - 2.7, 0.8], true]], ['delay', 1500, ['kinh', 've']], ['walk', 'com', [A - 1.05, -0.05], [A - 1.7, 1.5], 1.4], ['delay', 2600, ['pose', 'cunbo', 'gasp', [A - 3.3, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Phép thuật hay không thì mình thử mới biết! Bác Râu Bắp trồng bắp làm ra bột này. Cả nhóm sang ruộng hỏi bác đi!',
          do: [['walk', 'com', [A - 0.55, 0.2], [A - 0.6, 3], 1.5], ['delay', 900, ['pose', 'com', 'cheer', [A - 0.6, 3], true]], ['walk', 'noi', [A - 1.55, 0.2], [A - 1.2, 3], 1.5], ['delay', 1200, ['pose', 'noi', 'cheer', [A - 1.2, 3]]], ['walk', 'doozie', [A + 0.2, 0.05], [A + 0.0, 3], 1.7], ['delay', 1500, ['rattle', 900]]] },
      ] },
    { id: 's2', title: 'Gõ nhanh, ấn chậm', zone: 'b', light: 'day',
      camera: { target: [B - 0.1, 1.12, -0.5], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [B + 0.2, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { raubap: { x: B - 1.45, z: -1.72, yaw: 0 }, com: { x: B + 0.15, z: -0.3, yaw: -25 }, noi: { x: B + 2.75, z: -0.2, yaw: -35 }, doozie: { x: B + 0.95, z: 0.1, yaw: -25 }, cunbo: { x: B - 3.35, z: -0.15, yaw: 45 } },
      beats: [
        { voice: 'raubap', speaker: 'Bác Râu Bắp', text: 'Chào các cháu! Bột trắng nằm ngay trong ruột hạt bắp này đây. Bác ngâm hạt hơn một ngày cho mềm, rồi mới đem xay.',
          do: [['pose', 'raubap', 'wave', [B - 1.4, 3], true], ['delay', 2600, ['pose', 'raubap', 'pointAt', [B - 1.2, 0.4], true]], ['delay', 700, ['pose', 'com', 'wave', [B - 0.6, 3]]]] },
        { voice: 'raubap', speaker: 'Bác Râu Bắp', text: 'Bé quay cối giúp bác nhé! Nước trắng như sữa chảy ra. Bác lọc bỏ vỏ, rửa sạch rồi phơi khô, thế là có bột bắp.',
          do: [['pose', 'raubap', 'pointAt', [B - 1.2, 0.4], true]],
          interactive: { type: 'spin', hint: '👆 Xoay tròn ngón tay để quay cối đá', at: { at: 'coi', d: [0, 0.22, 0] }, size: 190, turns: 3, focus: { target: [B - 1.65, 0.66, -1.0], yaw: 0, pitch: 15, dist: 2.75, fov: 40, up: 0.07 },
            drive: [['turn', 'coi/tren', [0, -1080, 0], [0, 0, 0]], ['size', 'coi/dong', [1, 1, 1], [0.7, 0.03, 0.7]], ['size', 'thau/sua', [1, 1, 1], [0.72, 1, 0.72]], ['move', 'thau/sua', [0, 0, 0], [0, -0.05, 0]]],
            onDone: [['pose', 'com', 'clap', [B - 0.8, 2]], ['emit', 'sparkle', 'thau', { n: 8 }], ['delay', 1500, ['hide', 'coi/dong']]], doneText: '🌽 Nước bột trắng chảy ra rồi kìa!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Mình thử cho công bằng: hai chậu bằng nhau, hai cái thìa giống nhau. Một chậu nước, một chậu bột pha nước. Bé gõ thật nhanh vào từng chậu nhé!',
          do: [['hide', 'coi/dong'], ['show', 'thau/sua'], ['show', 'thia1'], ['show', 'thia2'], ['walk', 'raubap', [B + 1.15, -1.78], [B + 1.15, 3], 2.4], ['walk', 'com', [B - 0.8, -0.2], [B + 0.4, 1.4], 1.5], ['walk', 'doozie', [B - 0.05, 0.25], [B + 0.6, 1.8], 1.5], ['delay', 900, ['pose', 'com', 'pointAt', [B + 0.6, 0.4], true]]],
          interactive: { type: 'tap', seq: true, hint: '👆 Gõ nhanh: chậu nước, rồi chậu bột', focus: { target: [B + 1.1, 0.98, -1.15], yaw: 0, pitch: 15, dist: 2.35, fov: 40 }, settleMs: 1700,
            targets: [
              { at: { at: 'chaunuoc', d: [0, 0.2, 0] }, size: 120, do: [['move', 'thia1/t', [0, -0.21, 0], 120], ['delay', 110, ['emit', 'drops', { at: 'chaunuoc', d: [0, 0.2, 0.03] }, { n: 34, area: [0.09, 0.02, 0.06] }]], ['delay', 420, ['move', 'thia1/t', [0, 0, 0], 420, [0, -0.21, 0]]]] },
              { at: { at: 'chaubot', d: [0, 0.2, 0] }, size: 120, do: [['move', 'thia2/t', [0, -0.142, 0], 120], ['delay', 110, ['show', 'chaubot/cuc']], ['delay', 110, ['glow', 'chaubot/cuc', 0.5, 80]], ['delay', 110, ['emit', 'star', { at: 'chaubot', d: [0, 0.2, 0.05] }, { n: 7 }]], ['delay', 1100, ['hide', 'chaubot/cuc']], ['delay', 1100, ['move', 'thia2/t', [0, 0, 0], 420, [0, -0.142, 0]]], ['delay', 250, ['pose', 'raubap', 'clap', [B + 1.15, 3]]]] },
            ], doneText: '💥 Nước bắn tung, còn bột chặn thìa lại!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Vẫn hai chậu ấy, chỉ đổi một điều thôi: lần này mình ấn thật chậm. Bé giữ nút cho hai cái thìa đi xuống từ từ nhé!',
          do: [['hide', 'chaubot/cuc'], ['show', 'thia1'], ['show', 'thia2'], ['move', 'thia1/t', [0, 0, 0], 0], ['move', 'thia2/t', [0, 0, 0], 0], ['pose', 'doozie', 'pointAt', [B + 0.4, 0.9], true], ['face', 'raubap', [B + 1.15, 3]]],
          interactive: { type: 'hold', label: '👇 Giữ để ấn chậm', window: [0.78, 1.01], ms: 3400, hint: '👇 Giữ nút, thả ở vạch xanh', focus: { target: [B + 1.1, 0.98, -1.15], yaw: 0, pitch: 15, dist: 2.35, fov: 40 },
            drive: [['move', 'thia1/t', [0, -0.268, 0], [0, 0, 0]], ['move', 'thia2/t', [0, -0.268, 0], [0, 0, 0]]], early: '🙂 Thìa chưa chìm hẳn, giữ lâu thêm chút nhé!',
            onDone: [['pose', 'com', 'gasp', [B + 0.4, 1.5]], ['move', 'thia1/t', [0, -0.268, 0], 300, [0, -0.25, 0]], ['move', 'thia2/t', [0, -0.268, 0], 300, [0, -0.25, 0]]], doneText: '🥄 Ấn chậm thì thìa chìm ở cả hai chậu!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Xem này! Tớ vo một nắm bột, xoay tay mãi thì nó tròn như viên bi. Tớ vừa dừng tay là nó chảy tong tong!',
          focus: { target: [B + 0.1, 0.62, 0.1], yaw: 0, pitch: 8, dist: 2.7, fov: 40, up: 0.05 },
          do: [['walk', 'doozie', [B + 0.1, 0.12], [B + 0.1, 4], 1.8], ['walk', 'com', [B - 0.95, -0.1], [B - 0.4, 2], 1.6], ['walk', 'noi', [B + 1.2, 0.0], [B + 0.8, 2.4], 1.8], ['delay', 700, ['show', 'khayhung']], ['delay', 700, ['hold', 'doozie', 'nambot']], ['delay', 750, ['pose', 'doozie', 'holdShow', [B + 0.1, 4], true]], ['delay', 800, ['spin', 'nambot/tron', 'x', 500]], ['move', 'thia1/t', [0, -0.268, 0], 0], ['move', 'thia2/t', [0, -0.268, 0], 0], ['show', 'thia1'], ['show', 'thia2'],
            ['delay', 4300, ['hide', 'nambot/tron']], ['delay', 4300, ['show', 'nambot/bet']], ['delay', 4300, ['size', 'nambot/chay', [1, 1, 1], 1300, [0.9, 0.04, 0.9]]], ['delay', 4600, ['pose', 'noi', 'gasp', [B + 0.8, 2.4]]], ['delay', 5400, ['show', 'khayhung/vung']]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Gõ nhanh thì cứng, làm chậm thì mềm. Ông phù thủy này kỳ ghê! Để tớ mở nắp, phóng to chậu bột lên xem cho rõ!',
          do: [['drop', 'doozie'], ['hide', 'nambot'], ['hide', 'khayhung'], ['walk', 'noi', [B + 0.95, 0.3], [B + 0.9, 3], 1.4], ['delay', 900, ['pose', 'noi', 'cheer', [B + 0.9, 3], true]], ['delay', 1000, ['rattle', 1300]], ['pose', 'doozie', 'clap', [B + 0.4, 3]], ['face', 'com', [B, 2.5]]] },
      ] },
    { id: 's3', title: 'Bên trong hồ bột', zone: 'c', light: 'golden',
      camera: { target: [C, 1.18, -0.6], yaw: 0, pitch: 7, dist: 6.4, fov: 41 }, close: { target: [C, 0.98, -0.8], yaw: 0, pitch: 7, dist: 5.0, fov: 41 },
      startActors: { noi: { x: C, z: 0.12, yaw: 0 }, com: { x: C - 2.2, z: -0.2, yaw: 40 }, doozie: { x: C + 2.2, z: -0.2, yaw: -40 }, cunbo: { x: C - 3.05, z: 0.1, yaw: 40 }, raubap: { x: C + 3.05, z: -0.45, yaw: -30 } }, setup: [['call', 'chan']],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Hơi nước của tớ phóng to được mọi thứ. Mọi người lùi lại nào! Lốc cốc, lốc cốc, to lên nào!',
          do: [['pose', 'noi', 'cheer', [C, 3], true], ['rattle', 1100], ['delay', 1100, ['lid', 1, 350]], ['delay', 1200, ['emit', 'steam', 'noi/top', { ms: 2600, rate: 26 }]], ['delay', 1500, ['emit', 'steam', { at: 'homau', d: [0, 0.4, 0.3] }, { ms: 1700, rate: 34, area: [1.3, 0.2, 0.3] }]],
            ['size', 'ho', 0.05, 0], ['delay', 1900, ['show', 'ho']], ['delay', 1950, ['size', 'ho', 1, 1200, 0.05]], ['delay', 3300, ['fx', { at: 'homau', d: [0, 1.0, 0.6] }]], ['delay', 3300, ['show', 'thiato']], ['delay', 3300, ['size', 'thiato', 1, 500, 0.1]],
            ['delay', 3400, ['pose', 'com', 'gasp', [C - 1.2, 1]]], ['delay', 3400, ['pose', 'doozie', 'gasp', [C + 1.2, 1]]], ['delay', 4200, ['lid', 0, 500]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Ồ, hóa ra bột bắp là vô số hạt rắn tí hon lơ lửng trong nước! Hạt không tan đâu. Giữa các hạt có khe nước mỏng, xanh xanh kìa.',
          focus: { target: [C - 0.55, 0.66, -0.75], yaw: 0, pitch: 7, dist: 3.1, fov: 40, up: 0.03 },
          do: [['show', 'ho'], ['show', 'thiato'], ['walk', 'noi', [C - 3.0, 0.45], [C - 1.6, 2], 2.4], ['walk', 'com', [C - 2.0, -0.35], [C - 1.0, 1.2], 1.6], ['delay', 900, ['pose', 'com', 'pointAt', [C - 0.9, 0.7], true]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Mình cho thìa xuống thật chậm nhé! Bé kéo từ từ, rồi nhìn xem mấy hạt bột làm gì.',
          do: [['show', 'ho'], ['show', 'thiato'], ['move', 'thiato/t', [0, -0.315, 0], 900], ...HE, ['pose', 'doozie', 'pointAt', [C + 1.4, 0.7], true]],
          interactive: { type: 'slider', from: '🥄', to: '⬇️', hint: '👆 Kéo thật chậm cho thìa chìm', goal: 0.95, focus: { target: [C + 0.45, 0.84, -0.85], yaw: 0, pitch: 7, dist: 3.0, fov: 40, up: 0.07 },
            drive: [['move', 'thiato/t', [0, -0.70, 0], [0, -0.315, 0]], ...DAT], doneText: '🤍 Hạt kịp nhường đường, thìa chìm êm ru!' } },
        { voice: 'raubap', speaker: 'Bác Râu Bắp', text: 'Bây giờ gõ thật nhanh! Hạt không kịp tránh, chen nhau kẹt cứng ngay dưới thìa. Cháu gõ ba cái, tìm chỗ sáng lên nhé!',
          do: [['show', 'ho'], ['show', 'thiato'], ['move', 'thiato/t', [0, 0, 0], 700], ['delay', 250, ['size', 'thiato', 1, 10]], ...VE(900), ['walk', 'raubap', [C + 2.62, -0.3], [C + 1.8, 1.5], 1.4], ['delay', 500, ['pose', 'raubap', 'pointAt', [C + 1.8, 0.8], true]]],
          interactive: { type: 'tap', hint: '👆 Gõ ba cái lên đầu thìa', focus: { target: [C + 0.45, 0.84, -0.85], yaw: 0, pitch: 7, dist: 3.0, fov: 40, up: 0.07 }, settleMs: 1900,
            targets: [{ at: { at: 'homau', d: [0, 1.0, 0.45] }, times: 3, size: 130, each: GO }], doneText: '💛 Cộc! Kẹt cứng, thôi gõ là rã ra ngay!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Vậy thì chạy thật nhanh trên bột cũng được! Có bác đứng canh, hồ lại nông. Bé chạm từng dấu chân cho tớ chạy qua nhé!',
          do: [['show', 'ho'], ['hide', 'thiato'], ['call', 'buoc', 'com', 0], ['walk', 'com', [C - 2.75, -0.55], [C - 2.2, -1.3], 2.4], ['delay', 900, ['walk', 'com', [C - 1.9, -1.3], [C, 0.8], 2.0]], ['delay', 900, ['walk', 'noi', [C - 2.95, -0.2], [C - 1.4, 1.2], 1.6]], ['face', 'doozie', [C + 1.0, 0.6]]],
          interactive: { type: 'tap', seq: true, hint: '👣 Chạm thật nhanh từng dấu chân', focus: { target: [C, 1.02, -0.95], yaw: 0, pitch: 8, dist: 3.95, fov: 40 }, settleMs: 1600, targets: CHAY,
            onDone: [['call', 'buoc', 'com', 0], ['walk', 'com', [C + 1.9, -1.3], [C + 1.4, 1.5], 2.4, 'cheer'], ['fx', [C + 1.6, 1.7, -0.9]], ['pose', 'raubap', 'clap', [C + 2.2, 2]], ['pose', 'doozie', 'cheer', [C + 1.6, 2]]], doneText: '🏃 Bước nhanh không lún! Ở nhà mình chỉ chơi trong chậu thôi nhé!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'À, chẳng có phù thủy nào cả! Hạt chen nhau thì cứng, hạt nhường nhau thì mềm. Tớ đoán chưa trúng... Ơ, đứng yên là chân tớ lún này!',
          focus: { target: [C + 0.55, 1.06, -1.0], yaw: 0, pitch: 7, dist: 2.75, fov: 40 },
          do: [['show', 'ho'], ['hide', 'thiato'], ['enter', 'com', [C + 1.9, -1.3], [C + 1.2, 2]], ['walk', 'noi', [C - 2.55, -1.2], [C - 1.0, -1.2], 2.6], ['delay', 1000, ['walk', 'noi', [C - 0.25, -1.3], [C - 0.1, 3], 2.4]], ['delay', 2300, ['call', 'buoc', 'noi', 0.07]], ['delay', 2400, ['pose', 'noi', 'cheer', [C - 0.1, 3], true]], ['delay', 5600, ['pose', 'noi', 'gasp', [C - 0.1, 3], true]], ['delay', 5600, ['rattle', 1500]], ['delay', 2600, ['pose', 'com', 'clap', [C + 1.0, 2]]]] },
      ] },
    { id: 's4', title: 'Kéo chậm thôi!', zone: 'a', light: 'day', leave: [['call', 'buoc', 'noi', 0], ['call', 'buoc', 'com', 0]],
      camera: { target: [A + 0.1, 1.04, -0.4], yaw: 0, pitch: 6, dist: 5.9, fov: 41 }, close: { target: [A + 0.5, 0.82, -0.3], yaw: 0, pitch: 6, dist: 4.2, fov: 41 },
      startActors: { coho: { x: A + 0.15, z: -1.9, yaw: 8 }, com: { x: A - 0.35, z: -0.2, yaw: 20 }, doozie: { x: A - 3.45, z: -0.15, yaw: 35 }, noi: { x: A - 1.95, z: -0.3, yaw: -10 }, cunbo: { x: A + 2.2, z: 0.1, yaw: -35 } },
      setup: [['reset', 'thia'], ...DACO, ['hide', 'cocnuoc']],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ về sửa hình đây! Bé lau hơi nước giúp tớ, xem trong chậu bột thật sự có gì nhé!',
          focus: { target: [A - 2.7, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 }, do: [['pose', 'noi', 'pointAt', [A - 2.6, 0.8], true], ['face', 'doozie', [A - 2.9, 1.5]]],
          interactive: { type: 'erase', doneText: '🥣 Kính sáng rồi, hình đúng hiện ra!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Đập nhanh, các hạt chen nhau kẹt cứng. Chạm chậm, các hạt kịp nhường đường. Các nhà khoa học vẫn đang tìm hiểu thêm về chuyện này đấy!',
          focus: { target: [A - 2.75, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.7, fov: 40, up: 0.05 }, do: [['kinh', 'ro'], ['pose', 'doozie', 'pointAt', [A - 2.9, 1.0], true], ['pose', 'noi', 'clap', [A - 2.2, 3]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Thìa của tớ vẫn cắm trong chậu kìa! Kéo mạnh thì bột giữ chặt lắm. Bé giữ nút để tớ kéo lên thật chậm nhé!',
          do: [['kinh', 'ro'], ...DACO, ['walk', 'noi', [A + 1.62, -0.42], [A + 0.9, 0.8], 3.2, 'reachTouch'], ['walk', 'cunbo', [A + 2.65, 0.05], [A + 1.8, 2], 1.4], ['delay', 1900, ['turn', 'chau', [0, 0, -6], 110]], ['delay', 1900, ['turn', 'thia', [0, 0, -6], 110]], ['delay', 2100, ['turn', 'chau', [0, 0, 0], 180, [0, 0, -6]]], ['delay', 2100, ['turn', 'thia', [0, 0, 0], 180, [0, 0, -6]]], ['delay', 2000, ['rattle', 700]]],
          interactive: { type: 'hold', label: '👇 Giữ để kéo chậm', window: [0.78, 1.01], ms: 3400, hint: '👇 Giữ nút, thả ở vạch xanh', focus: { target: [A + 0.95, 0.86, -1.15], yaw: 0, pitch: 15, dist: 2.2, fov: 40 },
            drive: [['move', 'thia/q', [0.09, 0.235, 0], [0, 0, 0]]], early: '🙂 Từ từ thôi, giữ lâu thêm chút nhé!',
            onDone: [['emit', 'sparkle', { at: 'chau', d: [0.1, 0.25, 0] }, { n: 10 }], ['delay', 700, ['move', 'thia/q', [0, 0, 0], 600, [0.09, 0.235, 0]]], ['delay', 700, ['put', 'thia', { at: 'ban', d: [0.34, 0.078, 0.24] }, [0, 0, -69], 600]], ['pose', 'coho', 'clap', [A + 0.9, 3]], ['pose', 'noi', 'cheer', [A + 1.3, 3]]], doneText: '🥄 Ra rồi! Kéo chậm là bột buông thìa!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Bơ chỉ đứng xem, không liếm bột đâu nhé. Chơi xong rồi, chỗ bột đặc này mình bỏ vào đâu nhỉ?',
          focus: { target: [A + 1.75, 0.74, -0.7], yaw: 0, pitch: 8, dist: 3.0, fov: 40, up: 0.06 },
          do: [['put', 'thia', { at: 'ban', d: [0.34, 0.078, 0.24] }, [0, 0, -69], 0], ['move', 'thia/q', [0, 0, 0], 0], ['hide', 'chau/dich'], ['show', 'goi'], ['size', 'goi', 1, 400, 0.2], ['walk', 'cunbo', [A + 2.1, -0.1], [A + 2.0, 3], 1.4], ['walk', 'noi', [A + 0.85, -0.3], [A + 1.2, 3], 1.4], ['delay', 700, ['pose', 'cunbo', 'wave', [A + 2.2, 3], true]]],
          interactive: { type: 'pick', hint: '🧹 Bột đặc chơi xong thì...', options: ['Đổ xuống bồn rửa', 'Gói lại, bỏ thùng rác'], answer: 1, wrong: '🤔 Bột đặc dễ làm tắc ống nước lắm. Chọn lại nhé!', doneText: '🗑️ Gói kín, bỏ thùng rác, rồi rửa tay!',
            onDone: [['turn', 'thungrac/nap', [-75, 0, 0], 350], ['delay', 350, ['put', 'goi', { at: 'thungrac', d: [0, 0.12, 0] }, [0, 0, 0], 800, 0.45]], ['delay', 1300, ['turn', 'thungrac/nap', [0, 0, 0], 350, [-75, 0, 0]]], ['delay', 1500, ['emit', 'sparkle', { at: 'thungrac', d: [0, 0.5, 0] }, { n: 10 }]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Cô Hồ lau khô chỗ bột rơi để không ai trượt chân, rồi cả nhóm rửa tay. Bé trả lời hai câu hỏi nhỏ để nhận Thẻ Bí Kíp bột kỳ lạ nhé!',
          do: [['hide', 'goi'], ['turn', 'thungrac/nap', [0, 0, 0], 0], ['hide', 'chau/dich'], ['pose', 'com', 'cheer', [A - 0.3, 4]], ['walk', 'doozie', [A - 1.15, 0.0], [A - 0.8, 4], 2.2, 'cheer'], ['pose', 'noi', 'cheer', [A + 1.4, 4]], ['pose', 'coho', 'wave', [A + 0.9, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Muốn thìa chìm xuống bột, mình làm sao?', options: ['Gõ thật nhanh', 'Ấn thật chậm', 'Đọc thần chú'], answer: 1, praise: '🎉 Đúng rồi! Chậm thì hạt kịp nhường đường!', hint: 'Nhớ lúc bé giữ nút cho thìa xuống từ từ nhé!' },
            { q: 'Vì sao gõ nhanh thì bột cứng lại?', options: ['Vì bột hóa thành đá', 'Vì nước đông lạnh', 'Vì các hạt chen nhau kẹt cứng'], answer: 2, praise: '🎉 Giỏi lắm! Hạt chen nhau nên kẹt cứng!', hint: 'Nhớ chỗ sáng lên dưới chiếc thìa khổng lồ nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tớ có bí kíp mới rồi: gặp bột kỳ lạ thì cứ từ từ! Ơ, ai đang đắp chăn cho hũ sữa kia? Hẹn bé chương sau nhé!',
          do: [['hide', 'goi'], ['hide', 'chau/dich'], ['walk', 'noi', [A + 0.75, 0.2], [A + 0.7, 3], 1.5], ['delay', 900, ['rattle', 1300]], ['delay', 2400, ['pose', 'noi', 'cheer', [A + 0.7, 3], true]], ['pose', 'com', 'clap', [A - 0.3, 3]], ['walk', 'cunbo', [A + 1.75, 0.2], [A + 1.6, 3], 1.4, 'cheer'], ['delay', 1500, ['fx', [A + 0.5, 1.4, 0.3]]], ['delay', 1600, ['emit', 'confetti', [A + 0.5, 1.9, 0.1], { n: 26, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
