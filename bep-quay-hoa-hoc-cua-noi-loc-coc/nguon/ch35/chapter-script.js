// Chương 35 · Quả ớt đánh lừa cái lưỡi (chất cay bấm nhầm chuông báo nóng; sữa gỡ chất cay tốt hơn nước). Nguồn: facts/ch35.md
// Ba khu trên một lối đi: a phố đèn lồng, xe mì chú Sáu Chuông (x -12,5) · b ruộng ớt có dù che (x 0) · c cổng miệng cười, lưỡi khổng lồ, đầu chim (x 12,5)
const A = -12.5, B = 0, C = 12.5;
// ── chuông trên lưỡi: tên nào nằm trong danh sách thì chuông ấy lắc và có vạch âm thanh; "ch7~" là reo khe khẽ
let REO = new Map(), CO = false; const TEN = ['ch1', 'ch2', 'ch3', 'ch4', 'ch5', 'ch6', 'ch7', 'cchim'], NUT = {};
const calls = {
  reo({ cast, world }, ...ten) {
    REO = new Map(ten.map((t) => [t.replace('~', ''), t.endsWith('~') ? 0.45 : 1])); if (CO) return; CO = true; let gio = 0; const cu = cast.update;
    cast.update = (el, dt) => {
      cu(el, dt); gio += Math.min(0.05, dt || 0);
      TEN.forEach((t, i) => {
        const p = world.props[t]; if (!p?.enabled) return; const n = NUT[t] ||= (() => { const b = p.findByName('bell'), s = p.findByName('song'); return b && { b, s, q: b.getLocalRotation().clone(), a: 0, t: new pc.Quat(), k: s?.getLocalScale().clone() }; })(); if (!n) return;
        const k = REO.get(t) || 0; n.a += (k - n.a) * Math.min(1, 0.12); const g = n.a < 0.02 ? 0 : Math.sin(gio * 15 + i * 1.3) * 12 * n.a; n.t.setFromEulerAngles(0, 0, g); n.b.setLocalRotation(new pc.Quat().mul2(n.q, n.t));
        if (n.s) { n.s.enabled = k > 0; const f = 1 + 0.10 * Math.sin(gio * 15 + i); n.s.setLocalScale(n.k.x * (k < 1 ? 0.8 : f), n.k.y * f, n.k.z); }
      });
    };
  },
};
const xe = (x, y, z) => ({ at: 'xe', d: [x, y, z] }), bt = (x, y, z) => ({ at: 'banthu', d: [x, y, z] }), ke = (x, y = 0, z = 0) => ({ at: 'ke', d: [x, y, z] });
const L = C - 0.75, CH = [[-0.5, 0.409, -0.256], [0.5, 0.409, -0.256], [-0.02, 0.667, -0.648], [-0.68, 0.817, -0.826], [0.68, 0.817, -0.826], [-0.4, 1.222, -1.36], [0.42, 1.221, -1.36]];
const ch = (k, x = 0, y = 0, z = 0) => [L + CH[k - 1][0] + x, 0.1 + CH[k - 1][1] + y, -0.52 + CH[k - 1][2] + z], CC = [C + 2.22, 0.645, -1.06], G7 = [1, 2, 3, 4, 5, 6, 7];
const KINH = { target: [A + 2.42, 0.70, -0.6], yaw: 0, pitch: 5, dist: 2.95, fov: 40, up: 0.05 }, THU = { target: [B, 0.72, -1.0], yaw: 0, pitch: 13, dist: 2.75, fov: 41 };
const TO = { target: [C - 0.96, 0.84, -1.2], yaw: 0, pitch: 9, dist: 4.15, fov: 41 }, CHIM = { target: [C + 1.95, 0.80, -1.0], yaw: 0, pitch: 7, dist: 2.9, fov: 41, up: 0.07 };
const tat = (k, ds) => ds.map((c, i) => ['delay', 1300 + i * 380, ['size', `dem${k}/c${c}`, 0.001, 260]]);   // chuông trên thành bàn tắt dần
const uong = (coc, k, x, ds) => ({ prop: coc, to: bt(0, 0.21, -0.38), size: 104, goalSize: 90, do: [['pose', 'chusauchuong', 'holdShow', [B, 3]], ['delay', 350, ['size', `${coc}/nuoc`, [1, 0.35, 1], 700]], ['delay', 1250, ['put', coc, bt(x, 0, 0.12), [0, 0, 0], 600, 0.1]], ...tat(k, ds), ['delay', 1500, ['pose', 'chusauchuong', 'idle', [B, 3]]]] });
export const CHAPTER_SCRIPT = {
  n: 35, id: 'bephoahoc-ch35', v: 1, icon: '🌶️', title: 'Quả ớt đánh lừa cái lưỡi',
  lesson: 'Ớt không nóng, chất cay chỉ bấm nhầm chuông báo nóng trên lưỡi. Lỡ cay thì nhấp sữa hoặc nước rồi chờ. Đừng thi ăn cay nhé!',
  cast: [['chusauchuong', 'Chú Sáu Chuông', 1.15]], calls,
  props: {
    chuongxe: { zone: 'a', at: 'mocchuong', scale: 1.7 },
    hu: { zone: 'a', at: xe(0.22, 0, 0.12), scale: 1.35 },
    thia: { zone: 'a', at: xe(0.42, 0.012, 0.18), scale: 1.25, rot: [0, 20, 0] },
    bancay: { zone: 'a', at: xe(-0.30, 0, 0.10), scale: 1.2, hidden: true },
    ...Object.fromEntries([1, 2, 3].map((k) => [`to${k}`, { zone: 'a', model: 'tomi', at: k < 3 ? xe(-0.02 + 0.40 * k - 0.12, 0, 0.12) : { at: 'banthap', d: [0.02, 0, 0.10] }, scale: 1.15, hidden: true }])),
    batcun: { zone: 'a', at: [A - 0.55, 0.014, 0.02], scale: 1.1, hidden: true },
    battuong: { zone: 'b', at: bt(-0.52, 0, 0.04), scale: 1.45 }, batnuoc: { zone: 'b', at: bt(0.52, 0, 0.04), scale: 1.45 },
    nk1: { zone: 'b', model: 'nhietke', at: bt(-1.02, 0.03, 0.20), rot: [-90, 0, 0], scale: 1.7 }, nk2: { zone: 'b', model: 'nhietke', at: bt(1.02, 0.03, 0.20), rot: [-90, 0, 0], scale: 1.7 },
    cocnuoc: { zone: 'b', at: bt(-0.82, 0, 0.12), scale: 1.5, hidden: true, glass: ['vo'] }, cocga: { zone: 'b', at: bt(0, 0, 0.12), scale: 1.5, hidden: true, glass: ['vo'] }, cocsua: { zone: 'b', at: bt(0.82, 0, 0.12), scale: 1.5, hidden: true, glass: ['vo'] },
    ...Object.fromEntries([1, 2, 3].map((k) => [`dem${k}`, { zone: 'b', model: 'dem', at: [B - 1.64 + 0.82 * k, 0.265, -0.655], scale: 1.1, hidden: true }])),
    khantrai: { zone: 'b', at: [B, 0.17, -0.655], scale: 0.96 },
    chim: { zone: 'b', at: { at: 'dauchim', d: [0.20, 0, 0] }, rot: [0, 180, 0], scale: 1.6 }, chumot: { zone: 'b', at: 'mocot', scale: 1.5 },
    luoi: { zone: 'c', at: 'luoi', hidden: true },
    ...Object.fromEntries(G7.map((k) => [`ch${k}`, { zone: 'c', model: 'chuong', at: ch(k), scale: 1.2, hidden: true, off: ['hat', 'song'] }])),
    nhietketo: { zone: 'c', at: 'nhietketo' },
    lua: { zone: 'c', at: ke(-0.30), scale: 1.25, hidden: true }, hatcay: { zone: 'c', at: ke(0.20), scale: 1.5, hidden: true },
    giotnuoc: { zone: 'c', at: ke(-0.44), scale: 0.95, hidden: true, off: ['o1'] }, sua1: { zone: 'c', model: 'giotsua', at: ke(-0.02), scale: 0.95, hidden: true, off: ['o1', 'o2', 'o3'] }, sua2: { zone: 'c', model: 'giotsua', at: ke(0.42), scale: 0.95, hidden: true, off: ['o1', 'o2', 'o3'] },
    luoichim: { zone: 'c', at: 'luoichim' }, cchim: { zone: 'c', model: 'chuongchim', at: CC, scale: 0.95, off: ['song'] },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['chauHoa', -15.18, 1.4, 3, 1.09], ['tulip', -9.84, 1.4, -22, 1.11], ['camTuCau', -2.56, 1.41, 15, 0.99], ['chauHoa', 3.52, 1.38, 24, 0.94], ['tulip', 1.35, -2.77, -20, 1.12], ['camTuCau', -1.3, -2.69, -24, 1.14], ['binhTuoi', 4.61, -0.45, -1, 0.92], ['tulip', 2.84, -2.08, -30, 1.13], ['meo', 5.35, -2.64, 5, 1], ['chauHoa', 9.46, 1.26, -23, 0.94], ['tulip', 15.86, 1.33, 30, 0.99], ['camTuCau', 17.58, -2.76, 32, 1.05], ['meo', 7.65, -2.35, -18, 1.03], ['chauHoa', 17.13, -0.56, -39, 1.06], ['tulip', 7.65, -0.59, -6, 0.97]],
  butterflies: [['Vang', -13.41, 0.98, -0.44, 0.55, 1], ['Hong', -10.59, 0.92, -0.47, 0.55, 0.9], ['Hong', -1.35, 1.01, -0.47, 0.55, 1.1], ['Vang', 1.95, 1.04, -0.42, 0.55, 1], ['Vang', 8.4, 1.2, -1.3, 0.55, 0.8], ['Xanh', 16.7, 1.35, -1.1, 0.55, 1]],
  moods: { night: { tint: [0.88, 0.84, 1.0], sun: '#ffdcb0', k: 1.1, ambient: [0.21, 0.19, 0.29], exposure: 1.06, fog: '#9c9ccc', glow: 1 } },
  scenes: [
    { id: 's1', title: 'Hũ đỏ trên xe mì', zone: 'a', light: 'dusk',
      camera: { target: [A + 0.1, 1.24, -0.6], yaw: 0, pitch: 4, dist: 6.3, fov: 41 }, close: { target: [A + 0.1, 0.88, -0.6], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { chusauchuong: { x: A - 0.1, z: -2.15, yaw: 0 }, com: { x: A - 1.85, z: -0.80, yaw: 30 }, doozie: { x: A + 1.6, z: -0.35, yaw: -25 }, noi: { x: A + 0.62, z: -0.30, yaw: 0 }, cunbo: { x: A - 0.95, z: 0.1, yaw: 20 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Tối nay phố đèn lồng mở hội món ngon. Nồi Lốc Cốc dẫn cả nhóm tới xe mì của chú Sáu Chuông, nơi có chiếc chuông đồng kêu kính coong.',
          do: [['emit', 'steam', { at: 'noinuoc', d: [0, 0.05, 0] }, { ms: 9000, rate: 6, area: [0.12, 0.02, 0.1] }], ['delay', 700, ['pose', 'noi', 'wave', [A + 0.6, 3]]], ['delay', 1500, ['pose', 'com', 'cheer', [A - 1.4, 3]]], ['delay', 2300, ['pose', 'doozie', 'wave', [A + 1.4, 3]]], ['delay', 2600, ['rattle', 900]]] },
        { voice: 'chusauchuong', speaker: 'Chú Sáu Chuông', text: 'Nghe chuông reo kính coong là chú biết có khách! Bé rung thử đi. Món nào chú cũng hỏi trước: cay mức mấy?',
          focus: { target: [A - 0.45, 0.94, -1.2], yaw: 0, pitch: 6, dist: 2.7, fov: 41 }, do: [['pose', 'chusauchuong', 'wave', [A - 0.3, 3], true], ['walk', 'cunbo', [A - 2.6, 0.2], [A - 1.4, 1.5], 1.8], ['delay', 2600, ['pose', 'chusauchuong', 'pointAt', [A - 0.8, 0.2], true]]],
          interactive: { type: 'tap', hint: '🔔 Chạm vào chuông đồng ba lần', targets: [{ at: { at: 'mocchuong', d: [0, -0.2, 0] }, times: 3, size: 118, each: [['turn', 'chuongxe/bell', [0, 0, 24], 110], ['delay', 120, ['turn', 'chuongxe/bell', [0, 0, -20], 180, [0, 0, 24]]], ['delay', 310, ['turn', 'chuongxe/bell', [0, 0, 10], 170, [0, 0, -20]]], ['delay', 490, ['turn', 'chuongxe/bell', [0, 0, 0], 200, [0, 0, 10]]], ['emit', 'notes', { at: 'mocchuong', d: [0, -0.05, 0.1] }, { n: 4 }]] }],
            settleMs: 700, onDone: [['pose', 'chusauchuong', 'cheer', [A, 3]]], doneText: '🔔 Kính coong! Chú Sáu ra ngay!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Hũ đỏ này chắc là mứt dâu! Tớ nếm một thìa nhé... Ối! Nóng, nóng quá! Miệng tớ đang cháy!',
          focus: { target: [A + 0.45, 0.80, -0.8], yaw: 0, pitch: 7, dist: 3.1, fov: 41, up: 0.05 },
          do: [['walk', 'noi', [A + 0.42, -0.32], [A + 0.4, 3], 1.5], ['turn', 'hu/nap', [0, 0, 0], 0], ['delay', 300, ['put', 'thia', [A + 0.62, 0.40, 0.02], [0, 148, 8], 900, 0.35]], ['delay', 1900, ['hide', 'thia/sate']], ['delay', 2600, ['put', 'thia', xe(0.42, 0.012, 0.18), [0, 20, 0], 500]],
            ['delay', 2700, ['pose', 'noi', 'gasp', [A + 0.4, 3], true]], ['delay', 2700, ['rattle', 2600]], ['delay', 3000, ['lid', 1, 250]], ['delay', 3050, ['emit', 'steam', 'noi/top', { ms: 3200, rate: 40 }]], ['delay', 3100, ['pose', 'com', 'gasp', [A - 1.2, 1]]], ['delay', 3100, ['pose', 'doozie', 'gasp', [A + 1.2, 1]]], ['delay', 3200, ['pose', 'chusauchuong', 'gasp', [A + 0.2, 2]]], ['delay', 6300, ['lid', 0, 400]]] },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Tớ nhảy chơi, đụng nhầm chuông thôi, chẳng có khách đâu! Mà lạ ghê, hũ sa tế mát rượi, có nóng tí nào đâu nhỉ?',
          focus: { target: [A - 0.55, 0.78, -0.8], yaw: 0, pitch: 6, dist: 3.0, fov: 41, up: 0.05 }, do: [['hide', 'thia/sate'], ['lid', 0, 300], ['walk', 'cunbo', [A - 1.0, -0.42], [A - 0.8, 3], 2.0], ['delay', 900, ['pose', 'cunbo', 'cheer', [A - 0.8, 3], true]], ...[1000, 1500, 2000].flatMap((t, i) => [['delay', t, ['turn', 'chuongxe/bell', [0, 0, 22 - i * 6], 130]], ['delay', t + 140, ['turn', 'chuongxe/bell', [0, 0, -20 + i * 6], 200, [0, 0, 22 - i * 6]]]]), ['delay', 2600, ['turn', 'chuongxe/bell', [0, 0, 0], 250, [0, 0, -8]]], ['delay', 1050, ['emit', 'notes', { at: 'mocchuong', d: [0, -0.05, 0.1] }, { n: 8 }]], ['delay', 3600, ['pose', 'cunbo', 'pointAt', [A - 0.2, 0.6], true]], ['pose', 'noi', 'gasp', [A, 3]], ['pose', 'chusauchuong', 'pointAt', [A + 0.4, 0.4]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Vậy thì đúng rồi: trong quả ớt có lửa thật, lửa núp kỹ nên không ai thấy! Để tớ vẽ lên Kính Mờ Bếp!', focus: KINH,
          do: [['hide', 'thia/sate'], ['turn', 'chuongxe/bell', [0, 0, 0], 0], ['walk', 'noi', [A + 1.72, -0.34], [A + 2.0, 3], 1.9], ['walk', 'doozie', [A + 3.18, -0.12], [A + 2.6, 2], 1.9], ['delay', 1300, ['pose', 'noi', 'pointAt', [A + 2.4, 0.8], true]], ['delay', 1500, ['kinh', 've']], ['walk', 'com', [A - 0.45, -0.35], [A + 0.8, 2], 1.4]] },
        { voice: 'com', speaker: 'Cốm', text: 'Nồi nhấp ngụm nước rồi chờ cho đỡ nhé! Có lửa thật thì nhiệt kế phải đo được. Sáng mai mình ra ruộng ớt của chú Sáu thử xem!', focus: { target: [A + 0.45, 1.06, -0.6], yaw: 0, pitch: 5, dist: 5.0, fov: 41 },
          do: [['walk', 'com', [A + 0.30, 0.15], [A + 0.4, 3], 1.5], ['delay', 1000, ['pose', 'com', 'cheer', [A + 0.4, 3], true]], ['walk', 'noi', [A + 1.30, 0.05], [A + 1.0, 3], 1.5], ['delay', 2200, ['pose', 'noi', 'cheer', [A + 1.0, 3]]], ['delay', 2300, ['rattle', 900]], ['pose', 'chusauchuong', 'clap', [A, 3]]] },
      ] },
    { id: 's2', title: 'Ruộng ớt buổi sáng', zone: 'b', light: 'day',
      camera: { target: [B, 1.10, -0.6], yaw: 0, pitch: 6, dist: 6.1, fov: 41 }, close: { target: [B + 0.2, 0.86, -0.6], yaw: 0, pitch: 7, dist: 4.3, fov: 41 },
      startActors: { chusauchuong: { x: B, z: -1.72, yaw: 0 }, com: { x: B - 1.72, z: -0.45, yaw: 20 }, doozie: { x: B + 1.72, z: -0.40, yaw: -40 }, noi: { x: B + 0.75, z: -0.15, yaw: -10 }, cunbo: { x: B - 0.85, z: 0.05, yaw: 15 } },
      setup: [['size', 'nk1/cot', [1, 0.80, 1], 0], ['size', 'nk2/cot', [1, 0.80, 1], 0]],
      beats: [
        { voice: 'chusauchuong', speaker: 'Chú Sáu Chuông', text: 'Chào các cháu! Ớt xanh chín dần thành đỏ. Người lớn đeo găng mới hái và cắt ớt, các cháu chỉ ngắm thôi. Lỡ chạm thì rửa tay, đừng dụi mắt!',
          do: [['pose', 'chusauchuong', 'wave', [B, 3], true], ['delay', 2600, ['pose', 'chusauchuong', 'pointAt', [B + 1.0, 0.4], true]], ['delay', 700, ['pose', 'com', 'wave', [B - 0.9, 2.5]]], ['delay', 1200, ['pose', 'noi', 'gasp', [B + 0.7, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Một bát tương ớt, một bát nước, đặt cạnh nhau từ sáng. Bé cắm hai nhiệt kế giống nhau vào, xem bát nào nóng hơn nhé!', focus: THU,
          do: [['walk', 'noi', [B + 2.35, 0.1], [B + 1.2, 1.5], 1.8], ['walk', 'cunbo', [B - 2.5, 0.1], [B - 1.2, 1.5], 1.8], ['walk', 'com', [B - 1.62, -0.92], [B - 0.6, 0.6], 1.4], ['delay', 900, ['pose', 'com', 'pointAt', [B - 0.6, 0.4], true]], ['walk', 'doozie', [B + 1.62, -0.92], [B + 0.6, 0.6], 1.4]],
          interactive: { type: 'drag', hint: '🌡️ Kéo từng nhiệt kế vào bát', focus: THU, settleMs: 2400, items: [
            { prop: 'nk1', to: bt(-0.52, 0.05, 0.02), rot: [-8, 0, 0], size: 104, goalSize: 96, do: [['delay', 400, ['size', 'nk1/cot', [1, 0.42, 1], 1500, [1, 0.8, 1]]]] },
            { prop: 'nk2', to: bt(0.52, 0.05, 0.02), rot: [-8, 0, 0], size: 104, goalSize: 96, do: [['delay', 400, ['size', 'nk2/cot', [1, 0.42, 1], 1500, [1, 0.8, 1]]]] }],
            onDone: [['pose', 'com', 'gasp', [B - 0.6, 1.0]], ['emit', 'sparkle', bt(-0.52, 0.45, 0.1), { n: 8 }], ['emit', 'sparkle', bt(0.52, 0.45, 0.1), { n: 8 }]], doneText: '🌡️ Hai cột bằng nhau, tương ớt không hề nóng!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Nhìn bạn chim kìa! Bạn ấy mổ ớt đỏ ngon lành, chẳng xuýt xoa gì cả. Miệng chim có gì khác miệng Nồi nhỉ?',
          focus: { target: [B + 2.10, 0.90, -1.2], yaw: 0, pitch: 5, dist: 3.65, fov: 41, up: 0.08 },
          do: [['walk', 'com', [B - 2.3, -0.3], [B - 1.0, 1.0], 1.8], ['walk', 'doozie', [B - 1.45, -0.30], [B - 0.6, 0.9], 3.0], ['walk', 'noi', [B + 2.72, -0.62], [B + 2.2, 2.0], 1.6], ['walk', 'cunbo', [B + 1.72, -0.72], [B + 1.9, 3], 3.4], ['delay', 1900, ['pose', 'cunbo', 'pointAt', [B + 2.0, 1.0], true]],
            ...[600, 1300, 2000, 3100, 3700, 4900, 5500].flatMap((t) => [['delay', t, ['turn', 'chim/dau', [0, 0, -26], 150]], ['delay', t + 170, ['turn', 'chim/dau', [0, 0, 0], 220, [0, 0, -26]]]]), ['delay', 4300, ['pose', 'noi', 'gasp', [B + 2.4, 3]]],
            ['delay', 1500, ['hide', 'khantrai']], ...[1, 2, 3].map((k) => ['delay', 1500, ['show', `dem${k}`]]), ['delay', 1500, ['hide', 'nk1']], ['delay', 1500, ['hide', 'nk2']], ['delay', 1500, ['hide', 'batnuoc']], ['delay', 1500, ['put', 'battuong', bt(0.41, 0, -0.16), [0, 0, 0], 0]], ['delay', 1500, ['show', 'cocnuoc']], ['delay', 1500, ['show', 'cocga']], ['delay', 1500, ['show', 'cocsua']]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Uống gì thì đỡ cay? Chú Sáu nếm ba lần giọt tương bằng nhau, lần nào cũng cay năm chuông. Bé đưa từng cốc mát cho chú uống nhé!', focus: THU,
          do: [['turn', 'chim/dau', [0, 0, 0], 0], ['hide', 'khantrai'], ...[1, 2, 3].map((k) => ['show', `dem${k}`]), ['hide', 'nk1'], ['hide', 'nk2'], ['hide', 'batnuoc'], ['put', 'battuong', bt(0.41, 0, -0.16), [0, 0, 0], 0], ['show', 'cocnuoc'], ['show', 'cocga'], ['show', 'cocsua'], ['walk', 'com', [B - 2.3, -0.3], [B - 1.0, 1.0], 1.6], ['walk', 'doozie', [B - 1.62, -0.92], [B - 0.6, 0.6], 1.6], ['delay', 1300, ['pose', 'doozie', 'pointAt', [B - 0.7, 0.4], true]]],
          interactive: { type: 'drag', seq: true, hint: '🥛 Kéo từng cốc cho chú Sáu uống', focus: THU, settleMs: 3300, items: [uong('cocnuoc', 1, -0.82, [5]), uong('cocga', 2, 0, [5]), uong('cocsua', 3, 0.82, [5, 4, 3, 2])],
            onDone: [['pose', 'chusauchuong', 'cheer', [B, 3]], ['emit', 'sparkle', bt(0.82, 0.3, 0.12), { n: 12 }]], doneText: '🥛 Nước đỡ chút ít, sữa đỡ nhiều nhất!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Sữa làm tắt bốn chuông, nước chỉ tắt một! Mà không có lửa thì cái gì reo ầm ĩ trong miệng tớ? Phải phóng to cái lưỡi xem mới được!',
          focus: { target: [B + 0.62, 0.70, -0.8], yaw: 0, pitch: 7, dist: 3.3, fov: 41, up: 0.05 },
          do: [['size', 'dem1/c5', 0.001, 0], ['size', 'dem2/c5', 0.001, 0], ...[2, 3, 4, 5].map((c) => ['size', `dem3/c${c}`, 0.001, 0]), ['walk', 'noi', [B + 1.72, -0.30], [B + 1.6, 3], 1.7], ['delay', 1200, ['pose', 'noi', 'pointAt', [B + 1.2, 0.8], true]], ['delay', 3600, ['rattle', 1100]], ['delay', 4300, ['pose', 'noi', 'cheer', [B + 1.6, 3], true]], ['pose', 'doozie', 'clap', [B - 0.8, 2]], ['walk', 'cunbo', [B + 2.55, 0.05], [B + 2.2, 3], 1.6]] },
      ] },
    { id: 's3', title: 'Chiếc lưỡi đầy chuông', zone: 'c', light: 'golden',
      camera: { target: [C, 1.20, -0.8], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [C - 0.2, 0.95, -0.9], yaw: 0, pitch: 7, dist: 4.6, fov: 41 },
      startActors: { noi: { x: C - 0.75, z: 0.34, yaw: 0 }, com: { x: C - 2.98, z: -0.92, yaw: 40 }, chusauchuong: { x: C + 1.05, z: -1.72, yaw: -5 }, doozie: { x: C + 3.0, z: -0.95, yaw: -40 }, cunbo: { x: C + 1.45, z: 0.12, yaw: -20 } },
      setup: [['size', 'nhietketo/cot', [1, 0.38, 1], 0], ['call', 'reo']],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Hơi nước ơi, phóng to cái lưỡi giúp tớ! Lốc cốc, lốc cốc, to lên nào!',
          do: [['pose', 'noi', 'cheer', [C - 0.75, 3], true], ['rattle', 1100], ['delay', 1100, ['lid', 1, 350]], ['delay', 1200, ['emit', 'steam', 'noi/top', { ms: 2600, rate: 26 }]], ['delay', 1500, ['emit', 'steam', { at: 'luoi', d: [0, 0.7, -0.6] }, { ms: 1600, rate: 34, area: [0.8, 0.3, 0.4] }]],
            ['size', 'luoi', 0.05, 0], ['delay', 1900, ['show', 'luoi']], ['delay', 1950, ['size', 'luoi', 1, 1100, 0.05]], ...G7.flatMap((k) => [['size', `ch${k}`, 0.05, 0], ['delay', 3000 + k * 130, ['show', `ch${k}`]], ['delay', 3010 + k * 130, ['size', `ch${k}`, 1, 420, 0.05]]]),
            ['delay', 3300, ['fx', { at: 'luoi', d: [0, 1.4, 0] }]], ['delay', 3400, ['pose', 'com', 'gasp', [C - 1.6, 0.6]]], ['delay', 3400, ['pose', 'doozie', 'gasp', [C + 1.6, 1]]], ['delay', 4300, ['lid', 0, 500]]] },
        { voice: 'chusauchuong', speaker: 'Chú Sáu Chuông', text: 'Đây là cái lưỡi. Nụ nhiều màu nếm vị ngọt, mặn, chua, đắng và vị ngon đậm. Còn chuông đỏ không nếm gì cả, nó báo nóng, báo đau.', focus: TO,
          do: [['walk', 'noi', [C + 2.95, 0.15], [C + 1.6, 2], 2.6], ['walk', 'cunbo', [C + 2.2, 0.25], [C + 1.2, 1.8], 1.8], ['pose', 'chusauchuong', 'pointAt', [C - 0.2, 0.4], true], ['delay', 4200, ['call', 'reo', 'ch3']], ['delay', 5600, ['call', 'reo']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Bé kéo đốm lửa vào chuông trước, rồi kéo hạt cay của ớt vào đúng chiếc chuông ấy. Nhớ nhìn cả nhiệt kế nhé!', focus: TO,
          do: [['call', 'reo'], ['show', 'lua'], ['show', 'hatcay'], ['put', 'lua', ke(-0.30), [0, 0, 0], 0], ['put', 'hatcay', ke(0.20), [0, 0, 0], 0], ['pose', 'com', 'pointAt', [C - 2.0, 0.6], true]],
          interactive: { type: 'drag', seq: true, hint: '👆 Kéo đốm lửa, rồi kéo hạt cay', focus: TO, settleMs: 3400, items: [
            { prop: 'lua', to: ch(3, 0.36, 0.04, 0.12), size: 92, goalSize: 92, do: [['put', 'hatcay', ke(-0.30), [0, 0, 0], 0], ['call', 'reo', 'ch3'], ['emit', 'notes', ch(3, 0, 0.4, 0.1), { n: 8 }], ['size', 'nhietketo/cot', [1, 0.95, 1], 900, [1, 0.38, 1]], ['delay', 1700, ['put', 'lua', ke(0.24), [0, 0, 0], 600, 0.15]], ['delay', 1800, ['call', 'reo']], ['delay', 1800, ['size', 'nhietketo/cot', [1, 0.38, 1], 700, [1, 0.95, 1]]]] },
            { prop: 'hatcay', to: ch(3, -0.03, 0.12, 0.25), size: 92, goalSize: 92, do: [['call', 'reo', 'ch3'], ['delay', 1900, ['call', 'reo', 'ch3']], ['emit', 'notes', ch(3, 0, 0.4, 0.1), { n: 8 }], ['delay', 1900, ['emit', 'notes', ch(3, 0, 0.4, 0.1), { n: 8 }]], ['pose', 'com', 'gasp', [C - 2.0, 0.6]]] }],
            doneText: '🔔 Hạt cay cũng làm reo, mà nhiệt kế vẫn mát!' } },
        { voice: 'com', speaker: 'Cốm', text: 'À, tớ hiểu rồi! Hạt cay cầm chiếc chìa khoá giống hơi nóng nên chuông reo nhầm. Lưỡi không bị bỏng, mà vẫn rát thật là rát!', focus: TO,
          do: [['size', 'nhietketo/cot', [1, 0.38, 1], 300], ['hide', 'lua'], ['hide', 'hatcay'], ['show', 'ch3/hat'], ['call', 'reo', 'ch3'], ['pose', 'com', 'cheer', [C - 2.4, 3], true], ...G7.filter((k) => k !== 3).flatMap((k, i) => [['delay', 900 + i * 330, ['show', `ch${k}/hat`]], ['delay', 905 + i * 330, ['move', `ch${k}/hat`, [0, 0, 0], 330, [0, 1.1, 0.1]]]]), ['delay', 1900, ['call', 'reo', 'ch1', 'ch2', 'ch3', 'ch4']], ['delay', 3300, ['call', 'reo', 'ch1', 'ch2', 'ch3', 'ch4', 'ch5', 'ch6', 'ch7']], ['delay', 3300, ['emit', 'notes', { at: 'luoi', d: [0, 1.2, -0.4] }, { ms: 3000, rate: 6, area: [0.9, 0.3, 0.3] }]], ['delay', 3200, ['pose', 'chusauchuong', 'gasp', [C + 0.8, 2]]]] },
        { voice: 'chusauchuong', speaker: 'Chú Sáu Chuông', text: 'Chuông reo khắp lưỡi rồi! Bé kéo giọt nước vào, rồi kéo hai giọt sữa. Đạm trong sữa như những cánh tay, giúp gỡ hạt cay ra đấy!', focus: TO,
          do: [['hide', 'lua'], ['hide', 'hatcay'], ...G7.map((k) => ['show', `ch${k}/hat`]), ['call', 'reo', 'ch1', 'ch2', 'ch3', 'ch4', 'ch5', 'ch6', 'ch7'], ['show', 'giotnuoc'], ['show', 'sua1'], ['show', 'sua2'], ['pose', 'chusauchuong', 'pointAt', [C + 0.8, 0.8], true], ['pose', 'com', 'idle', [C - 2.0, 1]]],
          interactive: { type: 'drag', seq: true, hint: '💧 Kéo giọt nước, rồi hai giọt sữa', focus: TO, settleMs: 3400, items: [
            { prop: 'giotnuoc', to: ch(1, -0.02, -0.12, 0.34), size: 88, goalSize: 88, do: [['put', 'sua1', ke(-0.44), [0, 0, 0], 0], ['delay', 350, ['hide', 'ch1/hat']], ['delay', 350, ['show', 'giotnuoc/o1']], ['delay', 500, ['call', 'reo', 'ch2', 'ch3', 'ch4', 'ch5', 'ch6', 'ch7']], ['delay', 900, ['put', 'giotnuoc', [L - 1.10, 0.10, -0.52], [0, 10, 0], 800, 0.12]]] },
            { prop: 'sua1', to: ch(3, -0.02, 0.10, 0.36), size: 88, goalSize: 88, do: [['put', 'sua2', ke(-0.44), [0, 0, 0], 0], ...[3, 4, 6].flatMap((k, i) => [['delay', 350 + i * 380, ['hide', `ch${k}/hat`]], ['delay', 350 + i * 380, ['show', `sua1/o${i + 1}`]]]), ['delay', 1300, ['call', 'reo', 'ch2', 'ch5', 'ch7']], ['delay', 1700, ['put', 'sua1', ke(0.38), [0, 0, 0], 800, 0.2]]] },
            { prop: 'sua2', to: ch(2, 0.10, 0.12, 0.34), size: 88, goalSize: 88, do: [...[2, 5].flatMap((k, i) => [['delay', 350 + i * 380, ['hide', `ch${k}/hat`]], ['delay', 350 + i * 380, ['show', `sua2/o${i + 1}`]]]), ['delay', 1500, ['call', 'reo', 'ch7~']], ['delay', 1700, ['put', 'sua2', ke(-0.24), [0, 0, 0], 800, 0.2]]] }],
            onDone: [['pose', 'chusauchuong', 'cheer', [C + 0.8, 3]], ['pose', 'com', 'clap', [C - 2.4, 3]]], doneText: '🥛 Sữa gỡ gần hết, còn một chuông reo khẽ!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Còn đây là lưỡi chim. Bé chạm hạt cay, rồi chạm đốm lửa, xem chuông của bạn chim có reo không nhé!', focus: CHIM,
          do: [...G7.slice(0, 6).map((k) => ['hide', `ch${k}/hat`]), ['call', 'reo', 'ch7~'], ['hide', 'giotnuoc'], ['hide', 'sua1'], ['hide', 'sua2'], ['put', 'hatcay', ke(0.10), [0, 0, 0], 0], ['put', 'lua', ke(0.46), [0, 0, 0], 0], ['show', 'hatcay'], ['show', 'lua'], ['walk', 'noi', [C - 0.75, 0.34], [C + 1.0, 2], 2.4], ['walk', 'doozie', [C - 1.60, 0.22], [C + 0.5, 2], 2.6], ['walk', 'cunbo', [C + 2.90, -0.22], [C + 2.4, 3], 1.5], ['delay', 1100, ['pose', 'cunbo', 'pointAt', [C + 2.2, 0.8], true]]],
          interactive: { type: 'tap', seq: true, hint: '👆 Chạm hạt cay, rồi chạm đốm lửa', focus: CHIM, settleMs: 2600, targets: [
            { at: { at: 'ke', d: [0.13, 0.12, 0] }, size: 92, do: [['put', 'hatcay', [CC[0] - 0.05, CC[1] + 0.10, CC[2] + 0.25], [0, 0, 0], 600, 0.25], ['delay', 720, ['put', 'hatcay', [CC[0] - 0.18, CC[1] + 0.16, CC[2] + 0.42], [0, 0, -30], 220, 0.05]], ['delay', 980, ['put', 'hatcay', [CC[0] - 0.05, CC[1] + 0.10, CC[2] + 0.25], [0, 0, 0], 220, 0.05]], ['delay', 1250, ['put', 'hatcay', ke(0.10), [0, 0, 0], 700, 0.3]], ['delay', 1300, ['pose', 'cunbo', 'gasp', [C + 1.8, 2.0]]]] },
            { at: { at: 'ke', d: [0.46, 0.14, 0] }, size: 92, do: [['delay', 900, ['put', 'lua', [CC[0] - 0.30, CC[1] + 0.02, CC[2] + 0.12], [0, 0, 0], 700, 0.25]], ['delay', 1600, ['call', 'reo', 'cchim', 'ch7~']], ['delay', 1600, ['emit', 'notes', [CC[0], CC[1] + 0.4, CC[2] + 0.1], { n: 10 }]]] }],
            doneText: '🐦 Hạt cay không vừa ổ khoá, còn lửa vẫn làm reo!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'À, ớt chẳng giấu lửa nào cả! Hạt cay chỉ bấm nhầm chuông báo nóng của tớ thôi. Tớ đoán chưa trúng rồi, về sửa hình nào!',
          focus: { target: [C - 0.05, 0.94, -0.9], yaw: 0, pitch: 7, dist: 4.8, fov: 41, up: 0.05 },
          do: [['hide', 'ch7/hat'], ['hide', 'lua'], ['hide', 'hatcay'], ['call', 'reo'], ['walk', 'noi', [C + 0.55, 0.16], [C + 0.5, 3], 1.8], ['delay', 1500, ['pose', 'noi', 'cheer', [C + 0.6, 3], true]], ['delay', 900, ['rattle', 1000]], ['pose', 'com', 'clap', [C - 2.2, 3]], ['pose', 'chusauchuong', 'clap', [C + 1, 3]], ['pose', 'cunbo', 'cheer', [C + 2.4, 3]]] },
      ] },
    { id: 's4', title: 'Cay mức mấy?', zone: 'a', light: 'night',
      camera: { target: [A + 0.3, 1.12, -0.6], yaw: 0, pitch: 5, dist: 6.0, fov: 41 }, close: { target: [A + 0.2, 0.86, -0.6], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { chusauchuong: { x: A + 0.32, z: -2.15, yaw: 0 }, com: { x: A - 1.75, z: -0.40, yaw: 35 }, doozie: { x: A + 3.18, z: -0.12, yaw: -35 }, noi: { x: A + 1.72, z: -0.34, yaw: 15 }, cunbo: { x: A - 0.9, z: 0.1, yaw: 30 } },
      setup: [['hide', 'thia'], ['put', 'hu', xe(-0.98, 0, 0.14), [0, 0, 0], 0], ['show', 'bancay'], ['turn', 'bancay/kim', [0, 0, -67], 0]],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ về dập đám lửa tớ vẽ đây! Bé lau lớp hơi nước giúp tớ nhé!', focus: KINH,
          do: [['pose', 'noi', 'pointAt', [A + 2.4, 0.8], true], ['face', 'doozie', [A + 2.4, 1.5]]], interactive: { type: 'erase', doneText: '🔔 Kính sáng rồi, chẳng có lửa nào cả!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Rõ rồi nhé: cay không phải là vị, cũng chẳng phải lửa. Đó là chất cay bấm nhầm chuông báo nóng, nên mát rượi mà vẫn rát.', focus: { ...KINH, dist: 2.75 },
          do: [['kinh', 'ro'], ['pose', 'doozie', 'pointAt', [A + 2.4, 1.0], true], ['pose', 'noi', 'clap', [A + 1.9, 3]]] },
        { voice: 'chusauchuong', speaker: 'Chú Sáu Chuông', text: 'Giờ gọi món cho đúng nào! Cay mức mấy đây? Bé kéo kim về mức không, chú nấu mì cho trẻ con nhé!',
          focus: { target: [A - 0.02, 0.92, -1.35], yaw: 0, pitch: 7, dist: 2.45, fov: 41 }, do: [['kinh', 'ro'], ['pose', 'chusauchuong', 'pointAt', [A - 0.1, 0.2], true], ['walk', 'noi', [A + 1.55, 0.05], [A + 1.0, 3], 1.4]],
          interactive: { type: 'slider', hint: '🌶️ Kéo kim về mức không cay', from: '🌶️', to: '🍜', focus: { target: [A - 0.02, 0.92, -1.35], yaw: 0, pitch: 7, dist: 2.45, fov: 41 }, drive: [['turn', 'bancay/kim', [0, 0, 67], [0, 0, -67]]],
            steps: [{ at: 0.3, do: [['size', 'bancay/o3', 0.001, 260]] }, { at: 0.6, do: [['size', 'bancay/o2', 0.001, 260]] }, { at: 0.92, do: [['size', 'bancay/o1', 0.001, 260]] }],
            onDone: [1, 2, 3].flatMap((k) => [['delay', 350 * k, ['show', `to${k}`]], ['delay', 350 * k, ['size', `to${k}`, 1, 360, 0.2]], ['delay', 350 * k + 200, ['emit', 'steam', { at: `to${k}`, d: [0, 0.2, 0] }, { ms: 2200, rate: 3 }]]]).concat([['pose', 'chusauchuong', 'cheer', [A, 3]]]), doneText: '🍜 Mức không! Mì thơm phức, không cay!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Bát của tớ để riêng, không ớt, không hành. Nếu lỡ cay miệng thì mình làm gì nhỉ?',
          do: [...[1, 2, 3].map((k) => ['show', `to${k}`]), ['show', 'batcun'], ['turn', 'bancay/kim', [0, 0, 67], 0], ...[1, 2, 3].map((k) => ['size', `bancay/o${k}`, 0.001, 0]), ['walk', 'cunbo', [A - 0.12, 0.1], [A, 3], 1.5], ['delay', 900, ['pose', 'cunbo', 'wave', [A, 3], true]]],
          interactive: { type: 'pick', hint: '🥛 Lỡ cay miệng thì...', options: ['Rủ nhau thi ăn cay', 'Nhấp ngụm sữa hoặc nước'], answer: 1, wrong: '🤔 Thi ăn cay thì càng rát thêm. Chọn lại nhé!', doneText: '🥛 Nhấp ngụm nhỏ rồi chờ, cay sẽ dịu dần!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Bạn nào không uống được sữa thì nhấp nước và chờ một lát. Bé ơi, trả lời hai câu hỏi nhỏ để nhận Thẻ Bí Kíp nhé!',
          do: [...[1, 2, 3].map((k) => ['show', `to${k}`]), ['show', 'batcun'], ['pose', 'com', 'cheer', [A - 1.4, 4]], ['pose', 'doozie', 'cheer', [A + 2, 4]], ['pose', 'noi', 'cheer', [A + 1.4, 4]], ['pose', 'chusauchuong', 'wave', [A, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Vì sao ăn ớt lại thấy nóng rát?', options: ['Vì trong ớt có lửa', 'Vì ớt mới nấu xong', 'Vì chất cay bấm nhầm chuông báo nóng'], answer: 2, praise: '🎉 Đúng rồi! Ớt mát mà chuông vẫn reo!', hint: 'Nhớ hạt cay cầm chiếc chìa khoá hình lửa nhé!' },
            { q: 'Lỡ cay miệng, uống gì đỡ nhiều nhất?', options: ['Nước có ga', 'Sữa', 'Nước lọc'], answer: 1, praise: '🎉 Giỏi lắm! Sữa giúp gỡ chất cay ra!', hint: 'Nhớ cốc nào làm tắt bốn chiếc chuông nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Cay mức không mà ngon số một! Ơ, dưới nắp tớ lại nhột nhột... Cả đảo đang chuẩn bị đại tiệc kìa, hẹn bé chương cuối nhé!',
          do: [...[1, 2, 3].map((k) => ['show', `to${k}`]), ['show', 'batcun'], ['walk', 'noi', [A + 0.62, 0.12], [A + 0.6, 3], 1.5], ['delay', 1700, ['rattle', 1500]], ['delay', 3400, ['pose', 'noi', 'cheer', [A + 0.6, 3], true]], ['pose', 'com', 'clap', [A - 1.5, 3]], ['pose', 'cunbo', 'cheer', [A - 0.1, 3]], ['delay', 1500, ['fx', [A + 0.3, 1.4, 0.3]]], ['delay', 3600, ['emit', 'confetti', [A + 0.3, 1.9, 0.1], { n: 26, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
