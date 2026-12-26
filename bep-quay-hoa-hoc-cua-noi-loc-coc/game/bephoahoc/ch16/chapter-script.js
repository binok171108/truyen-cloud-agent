// Chương 16 · Rau héo sống dậy trong nước mát (túi nước trong tế bào đầy thì lá căng). Nguồn: facts/ch16.md
// Ba khu trên một lối gạch: a sân tiệc rạp vải trong vườn (x -12,5) · b vườn rau bà Mướt: giếng, giàn mướp (x 0) · c bức tường tế bào giữa lá xà lách khổng lồ (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const ban = (x, y, z) => ({ at: 'ban', d: [x, y + 0.014, z] }), thu = (x, y, z) => ({ at: 'banthu', d: [x, y, z] });
const at = (ms, ...c) => c.map((q) => ['delay', ms, q]);
const KINH = { target: [A - 2.45, 0.68, -0.6], yaw: 0, pitch: 5, dist: 3.0, fov: 40, up: 0.05 };
const BAN2 = { target: [B + 1.05, 0.76, -1.15], yaw: 0, pitch: 15, dist: 2.08, fov: 40, up: 0.02 };
const TUONG = { target: [C + 0.05, 0.84, -1.2], yaw: 0, pitch: 6, dist: 3.35, fov: 41 };
// lá xà lách có năm mức: f0 rũ bẹp … f4 căng đứng
const la = (p, k) => [0, 1, 2, 3, 4].map((i) => [i === k ? 'show' : 'hide', `${p}/f${i}`]);
const OFFLA = (k) => [0, 1, 2, 3, 4].filter((i) => i !== k).map((i) => `f${i}`);
// ── tường tế bào: k = 0 đứng thẳng, k = 1 ngả mềm (xoay + đổi cỡ cả prop cho ra hình bình hành, đáy vẫn nằm yên)
const goc = (k) => [0, 0, -11.07 * k], co = (k) => [1 + 0.1344 * k, 1 - 0.2595 * k, 1];
const nga = (k, ms = 0, k0 = k) => [['turn', 'tuong', goc(k), ms, goc(k0)], ['size', 'tuong', co(k), ms, co(k0)]];
const HANG = [[0, 1, 2], [3, 4, 5, 6], [7, 8, 9]], OX = [[-0.46, 0, 0.46], [-0.575, -0.23, 0.23, 0.575], [-0.46, 0, 0.46]];
const cua = (r, i, k) => { const y = (r + 0.5) * 0.36 - 0.05; return [OX[r][i] + 0.36 * k * y, 0.05 + y * (1 - 0.16 * k), 0.24]; };
const cang = (r) => [['hide', `tuong/nhan${r}`], ...HANG[r].flatMap((t) => [['show', `tuong/t${t}`], ['size', `tuong/t${t}`, 1, 0]])];
const xep = (r) => [['show', `tuong/nhan${r}`], ...HANG[r].map((t) => ['hide', `tuong/t${t}`])];
// giọt nước đi vào (từ khay lên cửa màng) hoặc đi ra
const giotVao = (r, k, t = 0) => OX[r].flatMap((x, i) => { const p = cua(r, i, k), a = [x, 0.17, 0.36]; return [...at(t, ['show', `giot/d${i}`], ['size', `giot/d${i}`, 1, 0], ['move', `giot/d${i}`, p, 480, a]), ...at(t + 480, ['size', `giot/d${i}`, 0.15, 260, 1], ['move', `giot/d${i}`, [p[0], p[1], 0.15], 260, p]), ...at(t + 760, ['hide', `giot/d${i}`])]; });
const giotRa = (r, k, t = 0) => OX[r].flatMap((x, i) => { const p = cua(r, i, k), a = [x, 0.17, 0.36]; return [...at(t, ['show', `giot/d${i}`], ['move', `giot/d${i}`, p, 200, [p[0], p[1], 0.15]], ['size', `giot/d${i}`, 1, 260, 0.15]), ...at(t + 280, ['move', `giot/d${i}`, a, 480, p]), ...at(t + 780, ['hide', `giot/d${i}`])]; });
const vao = (r, k, t = 0) => [...giotVao(r, k, t), ...at(t + 700, ['hide', `tuong/nhan${r}`], ...HANG[r].flatMap((q) => [['show', `tuong/t${q}`], ['size', `tuong/t${q}`, 1, 480, 0.72]]))];
const ra = (r, k, t = 0) => [...giotRa(r, k, t), ...at(t, ...HANG[r].map((q) => ['size', `tuong/t${q}`, 0.74, 620, 1])), ...at(t + 640, ...xep(r))];
const HEO = [...nga(1), ...xep(0), ...xep(1), ...xep(2), ...la('lato', 0)], TUOI = [...nga(0), ...cang(0), ...cang(1), ...cang(2), ...la('lato', 4)];
const LOMUOI = [C - 1.66, 0.98, -1.14], GIOTAN = [0, 1, 2, 3].map((i) => ['hide', `giot/d${i}`]);
const rac = [['turn', 'lomuoi', [0, 0, -128], 220, [0, 0, -35]], ...at(230, ['emit', 'snow', [C - 1.13, 0.54, -1.12], { ms: 520, rate: 46, area: [0.06, 0.02, 0.05] }], ['turn', 'lomuoi', [0, 0, -112], 130, [0, 0, -128]]), ...at(370, ['turn', 'lomuoi', [0, 0, -128], 130, [0, 0, -112]]), ...at(700, ['turn', 'lomuoi', [0, 0, -35], 300, [0, 0, -128]])];
const muoi = (i) => [...rac, ...at(420, ['show', 'khaynuoc/muoi'], ['show', 'khaynuoc/man'], ['size', 'khaynuoc/muoi', [1, 1, 1], 300, [i ? 1 : 0.2, 1, 1]]), ...ra(2 - i, i / 3, 760), ...at(860, ...nga((i + 1) / 3, 760, i / 3)), ...at(1250, ...la('lato', [3, 1, 0][i]))];
const TRONGBAT = [['v1', [-0.10, 0.01, -0.02], -42], ['v2', [0.10, 0.01, -0.02], 42], ['v3', [0, 0.01, -0.12], 0]];
const TUOIBAT = TRONGBAT.flatMap(([p, d, y]) => [['put', p, ban(0.28 + d[0], d[1], 0.05 + d[2]), [0, y, 0], 0], ...la(p, 4)]);
export const CHAPTER_SCRIPT = {
  n: 16, id: 'bephoahoc-ch16', v: 1, icon: '🥬', title: 'Rau héo sống dậy trong nước mát',
  lesson: 'Lá rau héo vì túi nước tí hon bên trong bị cạn. Rửa sạch, ngâm nước mát, túi căng là lá đứng thẳng. Lá nhớt thì bỏ nhé!',
  cast: [['bamuot', 'Bà Mướt', 1.13]],
  props: {
    khayrau: { zone: 'a', at: ban(0, 0, 0.04), scale: 1.12, off: ['tuoi'] },
    khan: { zone: 'a', at: ban(-0.5, 0, 0.14), hidden: true }, batda: { zone: 'a', at: ban(0.28, 0, 0.05), hidden: true },
    v1: { zone: 'a', scale: 1.22, model: 'laheo', at: ban(-0.74, 0, 0.04), rot: [0, -8, 0], hidden: true, off: OFFLA(1) }, v2: { zone: 'a', scale: 1.22, model: 'laheo', at: ban(-0.5, 0, 0.04), hidden: true, off: OFFLA(1) }, v3: { zone: 'a', scale: 1.22, model: 'laheo', at: ban(-0.26, 0, 0.04), rot: [0, 8, 0], hidden: true, off: OFFLA(1) },
    salad: { zone: 'a', scale: 1.12, at: ban(0.1, 0, 0.05), hidden: true },
    gieng: { zone: 'b', at: 'gieng' },
    dia: { zone: 'b', scale: 1.22, at: thu(-0.78, 0, 0.0) }, bat1: { zone: 'b', scale: 1.22, model: 'bat', at: thu(0, 0, 0.0), off: ['muoi'], glass: ['vo'] }, bat2: { zone: 'b', scale: 1.22, model: 'bat', at: thu(0.78, 0, 0.0), glass: ['vo'] },
    la1: { zone: 'b', scale: 1.32, model: 'laheo', at: thu(-1.12, 0, -0.02), off: OFFLA(1) }, la2: { zone: 'b', scale: 1.32, model: 'laheo', at: thu(-0.39, 0, -0.02), off: OFFLA(1) }, la3: { zone: 'b', scale: 1.32, model: 'laheo', at: thu(0.39, 0, -0.02), off: OFFLA(1) },
    dongho: { zone: 'b', at: thu(1.11, 0, -0.22), rot: [0, -8, 0] },
    khaynuoc: { zone: 'c', at: 'motuong', hidden: true, off: ['man', 'muoi'] }, tuong: { zone: 'c', at: { at: 'motuong', d: [0, 0.05, 0] }, rot: [0, 0, 38.55], hidden: true, off: HANG.flat().map((t) => `t${t}`) },
    giot: { zone: 'c', at: 'motuong', hidden: true, off: ['d0', 'd1', 'd2', 'd3'] }, lato: { zone: 'c', model: 'laheo', at: { at: 'mola', d: [0, -0.06, -0.05] }, rot: [0, 16, 0], scale: 3.9, hidden: true, off: OFFLA(0) },
    lomuoi: { zone: 'c', at: 'momuoi', hidden: true },
  },
  dress: [], butterflies: [],
  scenes: [
    { id: 's1', title: 'Cây xà lách nằm bẹp', zone: 'a', light: 'day', glassYaw: 8,
      camera: { target: [A + 0.1, 1.12, -0.5], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [A + 0.3, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { doozie: { x: A + 1.5, z: -1.95, yaw: -8 }, com: { x: A - 0.85, z: -0.5, yaw: 30 }, noi: { x: A - 1.72, z: 0.05, yaw: 15 }, cunbo: { x: A + 2.35, z: -0.05, yaw: -30 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Giữa trưa, sân vườn nhà Doozie sắp có tiệc. Bánh mì, nước chanh đủ cả, chỉ có cây xà lách bị quên trên bàn từ sáng, giữa nắng và gió.',
          do: [['delay', 700, ['pose', 'com', 'wave', [A - 0.4, 3]]], ['delay', 1300, ['pose', 'doozie', 'wave', [A + 1.2, 3]]], ['delay', 2100, ['pose', 'noi', 'cheer', [A - 1.4, 3]]], ['delay', 2200, ['rattle', 900]], ['delay', 1800, ['pose', 'cunbo', 'cheer', [A + 2, 3]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ôi, sáng nay rau còn xòe đẹp như chiếc váy. Giờ lá nào lá nấy mềm oặt, nằm bẹp dí trên khay rồi!',
          focus: { target: [A + 0.98, 0.78, -1.15], yaw: 0, pitch: 13, dist: 2.2, fov: 40 }, do: [['delay', 600, ['pose', 'doozie', 'gasp', [A + 1.2, 3], true]], ['delay', 800, ['turn', 'khayrau/heo', [0, 0, 3], 200, [0, 0, 0]]], ['delay', 1000, ['turn', 'khayrau/heo', [0, 0, 0], 300, [0, 0, 3]]], ['delay', 1200, ['pose', 'com', 'gasp', [A - 0.2, 2]]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Suỵt, rau đang ngủ trưa đó! Để tớ làm đồng hồ báo thức. Bé chạm vào tớ ba lần, nắp tớ kêu thật to cho rau dậy nhé!',
          do: [['walk', 'com', [A - 0.95, -0.9], [A - 0.2, 1], 1.4], ['walk', 'noi', [A - 0.12, -0.45], [A + 0.1, 3], 2.2], ['delay', 1100, ['pose', 'noi', 'cheer', [A + 0.1, 3], true]]],
          interactive: { type: 'tap', hint: '🔔 Chạm Nồi ba lần để gọi rau', settleMs: 1800, focus: { target: [A + 0.42, 0.66, -0.9], yaw: 0, pitch: 9, dist: 2.75, fov: 41 },
            targets: [{ at: [A - 0.12, 0.42, -0.3], times: 3, size: 150, each: [['rattle', 700], ['emit', 'notes', 'noi/top', { n: 6 }], ['turn', 'khayrau/heo', [0, 5, 2], 90, [0, 0, 0]], ['delay', 90, ['turn', 'khayrau/heo', [0, -4, -2], 120, [0, 5, 2]]], ['delay', 210, ['turn', 'khayrau/heo', [0, 0, 0], 120, [0, -4, -2]]], ['pose', 'doozie', 'gasp', [A + 1.2, 3]]], do: [['delay', 900, ['pose', 'noi', 'gasp', [A + 0.3, 3]]]] }],
            onDone: [], doneText: '😴 Kêu to thế mà rau vẫn nằm im!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Rau có ngáy đâu. Bơ ngửi kỹ rồi: không nhớt, không có mùi hôi, chỉ mềm oặt thôi. Vậy là vẫn còn cứu được!',
          do: [['walk', 'cunbo', [A + 1.5, -0.35], [A + 1.2, 3], 1.8], ['delay', 900, ['pose', 'cunbo', 'pointAt', [A + 1.0, 1.0], true]], ['walk', 'noi', [A - 0.02, -0.15], [A + 0.1, 3], 1.6], ['delay', 1500, ['pose', 'doozie', 'clap', [A + 0.8, 3]]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Thế thì rau buồn ngủ ghê lắm, gọi mãi không dậy! Tớ vẽ luôn lên Kính Mờ Bếp đây: xà lách nhắm mắt, ngáy khò khò!',
          focus: KINH, do: [['walk', 'noi', [A - 1.92, 0.02], [A - 2.1, 3], 2.6], ['delay', 1300, ['pose', 'noi', 'pointAt', [A - 2.5, 0.8], true]], ['delay', 1500, ['kinh', 've']], ['walk', 'com', [A - 3.55, -0.15], [A - 2.8, 2], 2.6]] },
        { voice: 'com', speaker: 'Cốm', text: 'Đoán thì phải thử mới biết đúng không. Bà Mướt trồng xà lách ngay vườn bên, mình mang mấy lá héo sang hỏi bà nhé!',
          do: [['walk', 'com', [A - 0.55, 0.15], [A - 0.4, 3], 2.4], ['delay', 1300, ['pose', 'com', 'cheer', [A - 0.4, 3], true]], ['walk', 'noi', [A - 1.5, 0.05], [A - 1.2, 3], 1.5], ['walk', 'doozie', [A + 2.75, -0.1], [A + 1.8, 3], 2.2], ['walk', 'cunbo', [A + 0.6, 0.1], [A + 0.5, 3], 1.4], ['delay', 1600, ['pose', 'noi', 'cheer', [A - 1.2, 3]]], ['delay', 1700, ['rattle', 800]]] },
      ] },
    { id: 's2', title: 'Ba chiếc lá, một khắc chờ', zone: 'b', light: 'day',
      camera: { target: [B - 0.55, 1.12, -0.6], yaw: 0, pitch: 7, dist: 6.3, fov: 41 }, close: { target: [B - 0.4, 0.88, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { bamuot: { x: B - 1.72, z: -0.92, yaw: 0 }, com: { x: B - 0.62, z: -0.05, yaw: -20 }, doozie: { x: B - 4.15, z: -0.55, yaw: 35 }, noi: { x: B + 0.2, z: 0.02, yaw: -20 }, cunbo: { x: B - 4.85, z: 0.05, yaw: 30 } },
      beats: [
        { voice: 'bamuot', speaker: 'Bà Mướt', text: 'Chào các cháu! Giếng này chỉ để lấy nước tưới rau, thành cao, có nắp đậy hẳn hoi. Múc nước là việc của bà, các cháu đứng xa ra nhé.',
          do: [['pose', 'bamuot', 'wave', [B - 1.6, 3], true], ['delay', 2600, ['pose', 'bamuot', 'pointAt', [B - 2.2, 0.4], true]], ['delay', 900, ['pose', 'com', 'wave', [B - 1.0, 2]]], ['delay', 1300, ['pose', 'noi', 'cheer', [B, 3]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Bà quay tay quay, gàu nước lên từ từ. Bé xoay ngón tay theo nhịp để giúp bà nhé: một, hai, một, hai!',
          do: [['pose', 'bamuot', 'reachTouch', [B - 2.4, -0.4]], ['pose', 'doozie', 'pointAt', [B - 3.2, 0.9], true]],
          interactive: { type: 'spin', hint: '👆 Xoay tròn để kéo gàu nước lên', at: [B - 2.75, 1.36, -0.95], size: 170, turns: 3.5, helpMs: 3000, focus: { target: [B - 2.75, 0.95, -1.0], yaw: 0, pitch: 9, dist: 2.9, fov: 41, up: 0.03 },
            drive: [['turn', 'gieng/truc', [0, 0, -1440], [0, 0, 0]], ['size', 'gieng/day', [1, 0.205, 1], [1, 1, 1]], ['move', 'gieng/gau', [0, 0.62, 0], [0, 0, 0]]],
            onDone: [['emit', 'drops', { at: 'gieng', d: [0, 0.95, 0.1] }, { ms: 1200, rate: 14, area: [0.12, 0.02, 0.08] }], ['delay', 500, ['emit', 'rain', [B - 0.4, 1.3, -3.4], { ms: 2200, rate: 40, area: [1.2, 0.1, 0.4] }]], ['pose', 'bamuot', 'cheer', [B - 1.6, 3]], ['pose', 'doozie', 'clap', [B - 3, 3]]], doneText: '🪣 Gàu đầy nước, bà tưới mát luống rau!' } },
        { voice: 'bamuot', speaker: 'Bà Mướt', text: 'Ba lá này cùng một cây, héo như nhau. Bé đặt một lá lên đĩa khô, một lá vào nước mát, một lá vào nước muối giúp bà nào!',
          do: [['turn', 'gieng/truc', [0, 0, 0], 0], ['size', 'gieng/day', [1, 0.205, 1], 0], ['move', 'gieng/gau', [0, 0.62, 0], 0], ['walk', 'bamuot', [B + 0.66, -1.92], [B + 0.7, 3], 2.2], ['walk', 'com', [B - 0.62, -0.55], [B + 0.2, 1], 1.4], ['walk', 'noi', [B + 2.95, -0.1], [B + 2.2, 3], 2.6], ['walk', 'doozie', [B - 1.75, -0.35], [B - 0.6, 2], 2.0]],
          interactive: { type: 'drag', hint: '👆 Kéo mỗi lá vào một vòng xanh', focus: BAN2, settleMs: 900,
            items: [{ prop: 'la1', to: thu(-0.78, -0.012, -0.07), rot: [0, 0, 0], size: 84, goalSize: 96, grab: [0, 0.07, 0.08] }, { prop: 'la2', to: thu(0, 0.006, -0.07), rot: [0, 0, 0], size: 84, goalSize: 96, grab: [0, 0.07, 0.08] }, { prop: 'la3', to: thu(0.78, 0.006, -0.07), rot: [0, 0, 0], size: 84, goalSize: 96, grab: [0, 0.07, 0.08] }],
            onDone: [['pose', 'bamuot', 'clap', [B + 0.7, 3]], ['emit', 'sparkle', thu(0, 0.2, 0.1), { n: 10 }]], doneText: '🥬 Ba lá héo như nhau, mỗi lá một chỗ!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Ba lá cùng nằm chỗ râm, cùng chờ một khắc, tức là mười lăm phút. Bé kéo thời gian, xem lá nào đứng dậy nhé!',
          do: [['put', 'la1', thu(-0.78, -0.012, -0.07), [0, 0, 0], 0], ['put', 'la2', thu(0, 0.006, -0.07), [0, 0, 0], 0], ['put', 'la3', thu(0.78, 0.006, -0.07), [0, 0, 0], 0], ['pose', 'com', 'pointAt', [B + 0.1, 0.6], true]],
          interactive: { type: 'slider', hint: '⏰ Kéo cho kim đồng hồ chạy', from: '🥀', to: '⏰', focus: BAN2, drive: [['turn', 'dongho/kim', [0, 0, -90], [0, 0, 0]]],
            steps: [{ at: 0.3, do: la('la2', 2), hint: '👀 Năm phút, lá ở giữa nhúc nhích!' }, { at: 0.45, do: la('la1', 0) }, { at: 0.6, do: la('la2', 3), hint: '👀 Mười phút, lá ở giữa nhổm dậy!' }, { at: 0.75, do: la('la3', 1) }, { at: 0.9, do: la('la2', 4) }],
            onDone: [...la('la1', 0), ...la('la2', 4), ...la('la3', 1), ['emit', 'sparkle', thu(0, 0.3, 0), { n: 16 }], ['pose', 'bamuot', 'clap', [B + 0.7, 3]], ['pose', 'com', 'gasp', [B + 0.1, 0.8]]], doneText: '🥬 Chỉ lá trong nước mát đứng thẳng!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Ơ kìa! Lá ở nước mát đứng thẳng, giòn tan. Lá trên đĩa khô càng rũ, lá trong nước muối vẫn mềm oặt. Buồn ngủ gì mà lạ vậy?',
          focus: { target: [B + 1.15, 0.76, -0.9], yaw: 0, pitch: 10, dist: 3.0, fov: 41 },
          do: [['turn', 'dongho/kim', [0, 0, -90], 0], ...la('la1', 0), ...la('la2', 4), ...la('la3', 1), ['walk', 'noi', [B + 2.42, -0.3], [B + 1.9, 3], 1.6], ['delay', 900, ['pose', 'noi', 'gasp', [B + 1.8, 3], true]], ['delay', 2800, ['pose', 'noi', 'pointAt', [B + 1.6, 0.9], true]], ['delay', 1000, ['rattle', 900]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Nước mát cứu được lá, nước muối thì không. Vậy bên trong lá có gì nhỉ? Nồi ơi, phóng thật to cho bọn tớ xem với!',
          do: [['walk', 'doozie', [B + 0.05, 0.1], [B + 0.5, 3], 2.0], ['delay', 1200, ['pose', 'doozie', 'wave', [B + 0.7, 3], true]], ['walk', 'noi', [B + 1.55, 0.08], [B + 1.2, 3], 1.6], ['delay', 2300, ['pose', 'noi', 'cheer', [B + 1.1, 3]]], ['delay', 2400, ['rattle', 900]]] },
      ] },
    { id: 's3', title: 'Bức tường gối nước', zone: 'c', light: 'morning',
      camera: { target: [C + 0.0, 1.2, -0.7], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [C, 0.96, -0.6], yaw: 0, pitch: 6, dist: 4.8, fov: 41 },
      startActors: { noi: { x: C + 1.95, z: 0.12, yaw: -15 }, com: { x: C - 2.0, z: -0.1, yaw: 35 }, doozie: { x: C - 2.85, z: -0.25, yaw: 35 }, cunbo: { x: C - 3.45, z: 0.35, yaw: 40 }, bamuot: { x: C + 1.12, z: -2.1, yaw: 0 } },
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Có tớ đây! Hơi nước của tớ sẽ phóng to bên trong chiếc lá. Lốc cốc, lốc cốc, to lên nào!',
          do: [['pose', 'noi', 'cheer', [C + 1.4, 3], true], ['rattle', 1100], ['delay', 1100, ['lid', 1, 350]], ['delay', 1200, ['emit', 'steam', 'noi/top', { ms: 2600, rate: 26 }]],
            ['delay', 1500, ['emit', 'steam', { at: 'motuong', d: [0, 0.5, 0.3] }, { ms: 1600, rate: 26, area: [0.6, 0.2, 0.2] }]], ['delay', 1500, ['emit', 'steam', { at: 'mola', d: [0, 0.4, 0.3] }, { ms: 1500, rate: 16, area: [0.3, 0.2, 0.2] }]],
            ...HEO, ['hide', 'tuong'], ['size', 'khaynuoc', 0.05, 0], ['hide', 'khaynuoc'], ['size', 'lato', 0.05, 0], ['hide', 'lato'],
            ...at(1900, ['show', 'khaynuoc'], ['show', 'tuong'], ['size', 'khaynuoc', 1, 1100, 0.05], ['size', 'tuong', co(1), 1200, co(1).map((v) => v * 0.05)]), ...at(2300, ['show', 'lato'], ['size', 'lato', 1, 1000, 0.05]),
            ['delay', 3400, ['fx', { at: 'motuong', d: [0, 1.2, 0.5] }]], ['delay', 3300, ['pose', 'com', 'gasp', [C - 1.4, 2]]], ['delay', 3400, ['pose', 'doozie', 'gasp', [C - 2.2, 2]]], ['delay', 3500, ['pose', 'bamuot', 'clap', [C + 1.0, 3]]], ['delay', 4200, ['lid', 0, 500]]] },
        { voice: 'bamuot', speaker: 'Bà Mướt', text: 'Lá rau được xây từ vô số ngăn tí xíu, gọi là tế bào. Khung xanh lá là vách, gối xanh lam là túi nước. Lá héo thì túi xẹp lép.',
          focus: { target: [C + 0.45, 0.86, -1.1], yaw: 0, pitch: 6, dist: 3.9, fov: 41 }, do: [...HEO, ['show', 'lato'], ['walk', 'noi', [C - 2.6, 0.35], [C - 1.6, 2.4], 2.6], ['walk', 'com', [C - 1.85, -0.3], [C - 1.0, 1.4], 1.6], ['delay', 600, ['pose', 'bamuot', 'pointAt', [C + 0.7, 0.6], true]], ['delay', 2800, ['glow', 'tuong/vach', 0.4, 350]], ['delay', 3700, ['glow', 'tuong/vach', 0, 350, 0.4]], ...[0, 1, 2].flatMap((r) => [['delay', 4100, ['glow', `tuong/nhan${r}`, 0.55, 350]], ['delay', 5300, ['glow', `tuong/nhan${r}`, 0, 350, 0.55]]])] },
        { voice: 'com', speaker: 'Cốm', text: 'Dưới chân tường là nước mát. Bé kéo cho nước tự chui qua lớp màng mỏng vào từng túi, xem bức tường và chiếc lá thế nào nhé!',
          do: [...HEO, ['pose', 'com', 'pointAt', [C - 1.4, 0.9], true], ['pose', 'bamuot', 'idle', [C + 1.0, 3]]],
          interactive: { type: 'slider', hint: '👆 Kéo cho nước chui vào túi', from: '💧', to: '🥬', focus: TUONG, goal: 0.97, drive: [['turn', 'tuong', goc(0), goc(1)], ['size', 'tuong', co(0), co(1)]],
            steps: [{ at: 0.1, do: vao(0, 0.9), hint: '💧 Hàng dưới uống nước trước!' }, { at: 0.3, do: la('lato', 1) }, { at: 0.42, do: vao(1, 0.58), hint: '💧 Tới hàng giữa rồi!' }, { at: 0.6, do: la('lato', 2) }, { at: 0.72, do: vao(2, 0.28), hint: '💧 Cố lên, còn hàng trên cùng!' }, { at: 0.85, do: la('lato', 3) }],
            onDone: [...at(900, ['hide', 'giot/d3'], ...cang(0), ...cang(1), ...cang(2)), ...la('lato', 4), ...at(950, ['size', 'tuong', [1.02, 1.05, 1], 130, 1], ['emit', 'star', { at: 'motuong', d: [0, 1.3, 0.3] }, { n: 10 }], ['emit', 'notes', { at: 'motuong', d: [0.7, 1.1, 0.3] }, { n: 5 }]), ...at(1090, ['size', 'tuong', 1, 240, [1.02, 1.05, 1]]), ...at(1000, ['pose', 'com', 'cheer', [C - 1.4, 3]], ['pose', 'bamuot', 'clap', [C + 1.0, 3]])], doneText: '💪 Tưng! Túi căng ép vào vách, lá đứng thẳng!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Giờ thử nước muối xem! Bé chạm lọ muối ba lần nhé. Bên ngoài mặn quá, nước trong túi lại đi ngược ra ngoài.',
          do: [...GIOTAN, ...TUOI, ['put', 'lomuoi', LOMUOI, [0, 0, 0], 900], ['delay', 950, ['turn', 'lomuoi', [0, 0, -35], 300, [0, 0, 0]]], ['walk', 'com', [C - 2.95, 0.25], [C - 1.6, 2], 2], ['walk', 'doozie', [C - 2.35, -0.25], [C - 1.2, 1.4], 2], ['delay', 1100, ['pose', 'doozie', 'pointAt', [C - 1.6, 1.2], true]]],
          interactive: { type: 'tap', seq: true, hint: '🧂 Chạm lọ muối ba lần', settleMs: 2300, focus: { ...TUONG, target: [C - 0.1, 0.86, -1.2] }, targets: [0, 1, 2].map((i) => ({ at: [C - 1.42, 1.18, -1.14], size: 120, do: muoi(i) })), onDone: [['pose', 'doozie', 'gasp', [C - 1.4, 2]]], doneText: '🧂 Nước đi ra, túi xẹp, lá lại rũ!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'À, lá có ngủ đâu, lá thiếu nước đó! Thay nước mát vào là túi căng lại ngay. Tớ đoán chưa trúng rồi, về sửa hình thôi!',
          focus: { target: [C + 0.35, 0.96, -0.8], yaw: 0, pitch: 6, dist: 4.5, fov: 41 }, do: [...GIOTAN, ...HEO, ['put', 'lomuoi', 'momuoi', [0, 0, 0], 700], ['hide', 'khaynuoc/man'], ['hide', 'khaynuoc/muoi'], ...vao(0, 1, 900), ...vao(1, 0.6, 1900), ...vao(2, 0.3, 2900), ...at(1500, ...nga(0, 2100, 1)), ...[1, 2, 3, 4].flatMap((k) => at(1500 + k * 480, ...la('lato', k))),
            ['walk', 'doozie', [C - 2.2, -0.2], [C - 1.4, 3], 1.6], ['walk', 'noi', [C + 1.15, 0.12], [C + 1.0, 3], 3.0], ['delay', 1900, ['pose', 'noi', 'cheer', [C + 1.0, 3], true]], ['delay', 1200, ['rattle', 1000]], ['delay', 1500, ['pose', 'doozie', 'cheer', [C - 1.8, 3]]], ['delay', 2000, ['pose', 'bamuot', 'clap', [C + 1.0, 3]]], ['pose', 'cunbo', 'cheer', [C - 3, 3]]] },
      ] },
    { id: 's4', title: 'Bữa tiệc giòn tan', zone: 'a', light: 'golden', glassYaw: 8,
      camera: { target: [A + 0.1, 1.1, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 0.2, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { bamuot: { x: A + 1.55, z: -1.98, yaw: -10 }, com: { x: A - 0.88, z: -0.75, yaw: 30 }, doozie: { x: A - 3.55, z: -0.15, yaw: 30 }, noi: { x: A - 1.92, z: 0.02, yaw: -10 }, cunbo: { x: A + 2.35, z: 0.0, yaw: -30 } },
      setup: [['hide', 'khayrau'], ['show', 'khan'], ['show', 'batda'], ['show', 'v1'], ['show', 'v2'], ['show', 'v3']],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ về sửa đây! Bé lau lớp hơi nước giúp tớ, xem trong lá xà lách thật sự có gì nhé!',
          focus: KINH, do: [['pose', 'noi', 'pointAt', [A - 2.5, 0.8], true], ['face', 'doozie', [A - 2.6, 1.5]]],
          interactive: { type: 'erase', doneText: '🥬 Kính sáng rồi, thấy túi nước rồi!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Túi nước đầy thì lá căng, đứng thẳng. Túi nước cạn thì lá rũ xuống. Mình nói rau sống dậy cho vui thôi, thật ra là lá được uống nước!',
          focus: { ...KINH, dist: 2.8 }, do: [['kinh', 'ro'], ['pose', 'doozie', 'pointAt', [A - 2.8, 1.0], true], ['pose', 'noi', 'clap', [A - 2.0, 3]]] },
        { voice: 'bamuot', speaker: 'Bà Mướt', text: 'Lá đã rửa sạch dưới vòi nước chảy, đá thì bà thả rồi. Bé cho ba lá vào bát nước uống được này, ngâm chừng một khắc thôi nhé!',
          do: [['kinh', 'ro'], ['walk', 'bamuot', [A + 0.72, -1.98], [A + 0.75, 3], 1.5], ['delay', 900, ['pose', 'bamuot', 'pointAt', [A + 0.9, 0.5], true]], ['walk', 'noi', [A - 1.6, 0.1], [A - 1, 3], 1.4]],
          interactive: { type: 'drag', hint: '👆 Thả từng lá vào bát nước mát', focus: { target: [A + 0.70, 0.80, -1.15], yaw: 0, pitch: 14, dist: 2.2, fov: 40 }, settleMs: 600,
            items: TRONGBAT.map(([p, d, y]) => ({ prop: p, to: ban(0.28 + d[0], d[1], 0.05 + d[2]), rot: [0, y, 0], size: 76, goalSize: 80, grab: [0, 0.07, 0.08], do: [['emit', 'drops', ban(0.28, 0.14, 0.05), { n: 6 }]] })),
            onDone: [...[2, 3, 4].flatMap((k, i) => TRONGBAT.flatMap(([p], j) => at(150 + i * 480 + j * 110, ...la(p, k)))), ...at(1500, ['emit', 'sparkle', ban(0.28, 0.3, 0.05), { n: 16 }], ['pose', 'bamuot', 'clap', [A + 0.75, 3]], ['pose', 'com', 'cheer', [A - 0.4, 3]])], doneText: '🥬 Lá uống no nước, giòn trở lại!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Trong rổ vẫn còn rau chưa ăn tới. Muốn rau tươi lâu, không bị héo nữa, thì mình cất ở đâu nhỉ?',
          do: [...TUOIBAT, ['walk', 'cunbo', [A + 0.05, 0.22], [A + 0.1, 3], 2.0], ['delay', 1300, ['pose', 'cunbo', 'wave', [A + 0.1, 3], true]]],
          interactive: { type: 'pick', hint: '🥬 Cất rau ở đâu?', options: ['Cạnh nải chuối ngoài nắng', 'Ngăn rau tủ lạnh, bọc giấy ẩm'], answer: 1, wrong: '🤔 Nắng làm rau mất nước, chuối chín làm rau mau hỏng. Chọn lại nhé!', doneText: '🧊 Bọc giấy hơi ẩm, để ngăn rau, ăn sớm nhé!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Bát rau trộn giòn rụm được bưng ra, không có hành nên Cún Bơ cũng được một lá. Bé trả lời hai câu hỏi để nhận Thẻ Bí Kíp rau tươi nhé!',
          do: [['hide', 'batda'], ['hide', 'khan'], ['hide', 'v1'], ['hide', 'v2'], ['hide', 'v3'], ['show', 'salad'], ['pose', 'com', 'cheer', [A - 0.4, 4]], ['pose', 'doozie', 'cheer', [A - 2.6, 4]], ['pose', 'noi', 'cheer', [A - 1.3, 4]], ['pose', 'cunbo', 'cheer', [A + 0.1, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Vì sao lá xà lách bị héo?', options: ['Vì lá buồn ngủ', 'Vì túi nước trong lá cạn', 'Vì lá bị lạnh'], answer: 1, praise: '🎉 Đúng rồi! Túi nước xẹp nên lá rũ xuống!', hint: 'Nhớ bức tường khổng lồ có những túi nước xẹp nhé!' },
            { q: 'Ngâm vào đâu thì lá đứng thẳng lên?', options: ['Nước muối', 'Đĩa khô', 'Nước mát sạch'], answer: 2, praise: '🎉 Giỏi lắm! Nước chui vào túi, lá căng trở lại!', hint: 'Nhớ chiếc lá ở giữa trên bàn của bà Mướt nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Rau tỉnh táo, tớ cũng tỉnh như sáo! Mà khoan, trong bếp có tiếng gì rì rì, rì rì thế nhỉ? Hẹn bé chương sau, mình cùng đi rình xem nhé!',
          do: [['hide', 'batda'], ['hide', 'khan'], ['hide', 'v1'], ['hide', 'v2'], ['hide', 'v3'], ['show', 'salad'], ['walk', 'noi', [A - 1.55, 0.2], [A - 1.3, 3], 1.5], ['delay', 900, ['rattle', 1300]], ['delay', 2400, ['pose', 'noi', 'cheer', [A - 1.3, 3], true]], ['pose', 'com', 'clap', [A - 0.4, 3]], ['walk', 'cunbo', [A - 0.05, 0.25], [A, 3], 1.4, 'cheer'], ['delay', 1500, ['fx', [A + 0.3, 1.4, 0.3]]], ['delay', 1600, ['emit', 'confetti', [A + 0.2, 1.9, 0.1], { n: 26, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
