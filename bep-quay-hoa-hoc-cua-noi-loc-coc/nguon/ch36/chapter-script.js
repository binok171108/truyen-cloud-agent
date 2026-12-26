// Chương 36 · Đại Tiệc Khoa Học Nhà Bếp (chương cuối: vì sao Nồi hắt hơi, và ôn năm món). Nguồn: facts/ch36.md
// Ba khu: a quảng trường biển, sân khấu và bàn tiệc (x -12,5) · b bếp chung mái vòm hình nắp nồi (x 0) · c Hẻm Vành Nắp khổng lồ (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const tiec = (x, y = 0.012, z = 0) => ({ at: 'tiec', d: [x, y, z] });
const X5 = [-1.58, -0.79, 0, 0.79, 1.58];                       // chỗ của năm món trên bàn tiệc
const THE = [[-2.462, 1.445], [-1.503, 2.094], [0.0, 2.34], [1.503, 2.094], [2.462, 1.445]].map(([x, y]) => [A + x, 0.145 + y, -2.8]);   // tâm năm thẻ lớn
const NHO = ['🍦 Cô Sương: Đá gặp muối hút hơi ấm, sữa thành kem!', '🍞 Bác Tơ: Men nở thở phì phò, bánh phồng to!', '🌸 Bà Nếp: Trà lam gặp chanh, ngả tím hồng!', '🦐 Cô Út Phồng: Chút nước hóa hơi, bánh nở bung!', '🍪 Cô Hai Muôi: Đậy hộp thật kín, bánh quy giòn lâu!'];
const NGUOI = ['cosuong', 'bacto', 'banep', 'cout', 'haimuoi'], MON = ['kem', 'banhmi', 'tra', 'phong', 'quy'];
const thap = (k, ms = 500) => [['glow', `vomthe/t${k}`, 0.16, ms, 0, '#ffd8a0'], ['glow', `vomthe/d${k}`, 1.0, ms, 0, '#ffd884'], ['glow', `denban/b${k}`, 0.75, ms, 0, '#ffd890'], ['glow', MON[k], 0.13, ms, 0, '#ffd8a0']];
// "đèn sáng hết" khi bé nhảy thẳng tới câu sau
function sang({ run, world, now }) {
  if (now || !world.__sang) for (let k = 0; k < 5; k++) for (const c of thap(k, 0)) run(c, true);
  if (!String(world.lighting.current).startsWith('dem@')) run(['light', 'dem', 1400], now); world.__sang = true;
}
function toi({ run, world }) { world.__sang = false; for (let k = 0; k < 5; k++) for (const [op, ref, , , , hex] of thap(k, 0)) run([op, ref, 0, 0, 0, hex], true); }
function nho({ now }, k) { const h = document.querySelector('.kb-panel .sort-prompt'); if (h && !now) h.textContent = NHO[k]; }
// pháo hoa trên vịnh: từng chùm nở ra, mờ đi, rồi nở lại; cuối cùng cả ba chùm cùng sáng
const phao = (t0 = 0) => [['show', 'phao'], ...['#ff9a50', '#ff6ca4', '#4cc0f0'].flatMap((c, k) => [['size', `phao/p${k}`, 0.03, 0], ['glow', `phao/p${k}`, 0.45, 0, 0, c]]),
  ...[[0, 0], [2, 700], [1, 1500], [0, 4200], [2, 5000], [1, 5800]].flatMap(([k, t]) => [['delay', t0 + t, ['size', `phao/p${k}`, 1, 1100, 0.03]], ['delay', t0 + t, ['spin', `phao/p${k}`, 'z', 5]]])];
const vayKhan = [0, 1, 2].flatMap((k) => [['delay', 1000 + k * 90, ['turn', `khanban/v${k}`, [-62, 0, 0], 240]], ['delay', 1300 + k * 90, ['turn', `khanban/v${k}`, [-18, 0, 0], 260, [-62, 0, 0]]], ['delay', 1600 + k * 90, ['turn', `khanban/v${k}`, [-46, 0, 0], 260, [-18, 0, 0]]], ['delay', 1900 + k * 90, ['turn', `khanban/v${k}`, [-8, 0, 0], 300, [-46, 0, 0]]], ['delay', 2250 + k * 90, ['turn', `khanban/v${k}`, [0, 0, 0], 500, [-8, 0, 0]]]]);
const tre = (t, L) => L.map((c) => (c[0] === 'delay' ? ['delay', t + c[1], c[2]] : ['delay', t, c]));   // dời cả chuỗi lệnh (không lồng hai lần delay)
const yen = [['turn', 'chuong/chuong', [0, 0, 0], 0], ...[0, 1, 2].map((k) => ['turn', `sotcu/s${k}`, [0, 0, 0], 0])];   // sợi cù và chuông đứng yên
const lac = (k, a) => [['turn', `sotcu/s${k}`, [0, 0, a], 200], ['delay', 220, ['turn', `sotcu/s${k}`, [0, 0, -a], 260, [0, 0, a]]], ['delay', 500, ['turn', `sotcu/s${k}`, [0, 0, a * 0.7], 260, [0, 0, -a]]], ['delay', 780, ['turn', `sotcu/s${k}`, [0, 0, 0], 320, [0, 0, a * 0.7]]]];
const reng = [['turn', 'chuong/chuong', [0, 0, 26], 220], ['delay', 240, ['turn', 'chuong/chuong', [0, 0, -26], 340, [0, 0, 26]]], ['delay', 600, ['turn', 'chuong/chuong', [0, 0, 20], 340, [0, 0, -26]]], ['delay', 960, ['turn', 'chuong/chuong', [0, 0, -10], 320, [0, 0, 20]]], ['delay', 1300, ['turn', 'chuong/chuong', [0, 0, 0], 360, [0, 0, -10]]]];
const lo = (p, x, color) => ({ at: p, size: 82, do: [['put', p, { at: 'noi/top', d: [0.02, 0.34, 0.02] }, [0, 0, 128], 380, 0.12], ['delay', 420, ['emit', 'confetti', { at: 'noi/top', d: [0, 0.12, 0] }, { n: 12, color, area: [0.09, 0.02, 0.05] }]], ['delay', 1000, ['put', p, { at: 'banbot', d: [x, 0, 0.1] }, [0, 0, 0], 380, 0.12]]] });
const HAT = [C + 0.72, 0.755, -1.36];
export const CHAPTER_SCRIPT = {
  n: 36, id: 'bephoahoc-ch36', v: 1, icon: '🎉', title: 'Đại tiệc khoa học nhà bếp',
  lesson: 'Muốn hắt hơi thì quay đi, che bằng khăn giấy, bỏ khăn vào thùng rồi rửa tay xà phòng hai mươi giây. Đừng nín, đừng bịt mũi nhé!',
  cast: [['haimuoi', 'Cô Hai Muôi', 1.15], ['cosuong', 'Cô Sương', 1.14], ['bacto', 'Bác Tơ', 1.32], ['banep', 'Bà Nếp', 1.12], ['cout', 'Cô Út Phồng', 1.14]],
  calls: { sang, toi, nho },
  moods: {
    golden: { glow: 0, sky: ['#3f96da', '#5cb0e6', '#88c8ea', '#c4dede', '#ffe0b0'] },
    night: { tint: [0.80, 0.82, 1.0], sun: '#f4ecff', ambient: [0.18, 0.20, 0.32], glow: 1 },
    toi: { tint: [0.76, 0.80, 1.0], sun: '#c8d4ff', k: 0.98, dir: [-4, 7.4, 8.6], ambient: [0.17, 0.19, 0.31], clear: [0.36, 0.42, 0.72], exposure: 1.02, fog: '#8c9ccc', glow: 0, sky: ['#2c4690', '#3c5cac', '#5676c2', '#8094d2', '#a4b0de'], cloud: ['#aebce6', '#5a70b0', 0.6], stars: 1, orb: 1 },
    dem: { tint: [0.87, 0.81, 0.96], sun: '#ffe2bc', k: 1.05, dir: [-4, 6.6, 9], ambient: [0.21, 0.18, 0.26], clear: [0.30, 0.36, 0.68], exposure: 1.04, fog: '#8c9ccc', glow: 1, sky: ['#263e8c', '#3452a4', '#5470c0', '#8c90d4', '#d4acd0'], cloud: ['#c4c0ea', '#5a68b0', 0.6], stars: 1, orb: 1 },
  },
  props: {
    vomthe: { zone: 'a', at: [A, 0.145, -2.9] }, phao: { zone: 'a', at: [A, 4.35, -11], scale: 1.75, hidden: true },
    khanban: { zone: 'a', at: tiec(0, -0.012, 0.425) }, denban: { zone: 'a', at: tiec(0, 0, -0.33) }, dunggap: { zone: 'a', at: tiec(0, 0, 0) },
    xe: { zone: 'a', at: [A, 0.012, 0.30] },
    thungkem: { zone: 'a', at: [A - 1.12, 0.405, 0.30] }, banhmi: { zone: 'a', at: [A - 0.56, 0.405, 0.30], scale: 0.88 }, tra: { zone: 'a', at: [A, 0.405, 0.30], scale: 0.95, glass: ['vo'] }, phong: { zone: 'a', model: 'mamno', at: [A + 0.56, 0.405, 0.30], scale: 0.82 }, hopquy: { zone: 'a', at: [A + 1.12, 0.405, 0.30] },
    kem: { zone: 'a', at: tiec(X5[0]), scale: 1.08, hidden: true }, quy: { zone: 'a', at: tiec(X5[4]), scale: 1.15, hidden: true },
    hopkhan: { zone: 'a', at: [A + 2.45, 0.4, -0.05], hidden: true }, thunga: { zone: 'a', model: 'thung', at: 'thung' }, khana: { zone: 'a', model: 'khangiay', at: [A - 3.1, 0.62, -0.4], hidden: true, off: ['mau'] }, voa: { zone: 'a', model: 'khanvo', at: [A - 3.1, 0.6, -0.4], hidden: true },
    diacun: { zone: 'a', at: [A - 0.95, 0.012, 0.32], scale: 1.25, hidden: true },
    bang1: { zone: 'b', model: 'bang', at: 'bang1', rot: [0, 38, 0], off: ['cham', 'it', 'den', 'vong'] }, bang2: { zone: 'b', model: 'bang', at: 'bang2', rot: [0, -38, 0], off: ['cham', 'it', 'den', 'vong'] },
    lodo: { zone: 'b', at: { at: 'banbot', d: [-0.86, 0, 0.1] } }, lovang: { zone: 'b', at: { at: 'banbot', d: [-0.30, 0, 0.1] } }, loxanh: { zone: 'b', at: { at: 'banbot', d: [0.26, 0, 0.1] } },
    hopkhanb: { zone: 'b', model: 'hopkhan', at: { at: 'banbot', d: [0.84, 0, 0.06] } }, khangiay: { zone: 'b', at: { at: 'banbot', d: [0.84, 0.25, 0.08] }, off: ['mau'], hidden: true },
    chum: { zone: 'b', at: [B - 0.2, 0.72, -0.25], hidden: true }, khanvo: { zone: 'b', at: [B + 0.5, 0.62, -0.1], hidden: true }, thungb: { zone: 'b', model: 'thung', at: 'thungb' },
    sotcu: { zone: 'c', at: { at: 'go', d: [0, -0.01, 0.0] }, hidden: true }, chuong: { zone: 'c', at: [C - 1.72, 1.36, -1.22], hidden: true, scale: 1.0 }, vetbui: { zone: 'c', at: { at: 'go', d: [0, 0, 0.0] }, hidden: true },
    hattieu: { zone: 'c', at: [C + 0.72, 0.72, -1.44], hidden: true }, thiago: { zone: 'c', at: [C + 1.62, 0.62, -0.42], rot: [0, -8, 0], hidden: true }, dehat: { zone: 'c', at: [C + 1.25, 0.012, -0.22], hidden: true },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['duongXi', -15.36, 1.25, 31, 1.09], ['duongXi', -2.71, 1.36, 19, 1.06], ['camTuCau', 2.96, 1.3, 35, 1.02], ['duongXi', 9.36, 1.4, -12, 1.02], ['camTuCau', 15.62, 1.23, -10, 0.94]],
  butterflies: [['Hong', -1.18, 0.93, -0.15, 0.55, 0.8], ['Vang', 1.86, 0.86, -0.16, 0.55, 0.8], ['Vang', 11.58, 0.93, -0.27, 0.55, 1], ['Xanh', 14.49, 0.95, -0.32, 0.55, 0.9]],
  scenes: [
    { id: 's1', title: 'Bàn tiệc bên vịnh', zone: 'a', light: 'golden',
      camera: { target: [A, 1.36, -0.8], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A, 0.92, -0.7], yaw: 0, pitch: 7, dist: 4.9, fov: 41 },
      startActors: { haimuoi: { x: A, z: -1.95, yaw: 0 }, com: { x: A - 2.35, z: -0.45, yaw: 35 }, doozie: { x: A + 4.15, z: -0.2, yaw: -40 }, noi: { x: A + 2.45, z: -0.3, yaw: -20 }, cunbo: { x: A + 3.25, z: 0.3, yaw: -30 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Chiều vàng ươm trên Đảo Ngon Miệng. Ba mươi lăm Thẻ Bí Kíp đã gom đủ, cả đảo cùng dọn Đại Tiệc Khoa Học Nhà Bếp!',
          do: [['pose', 'haimuoi', 'wave', [A, 3]], ['delay', 900, ['pose', 'com', 'cheer', [A - 1.6, 3]]], ['delay', 1500, ['pose', 'doozie', 'wave', [A + 3.4, 3]]], ['delay', 2300, ['pose', 'noi', 'cheer', [A + 1.8, 3]]], ['delay', 2300, ['rattle', 1300]]] },
        { voice: 'haimuoi', speaker: 'Cô Hai Muôi', text: 'Cô là Hai Muôi, bếp trưởng ở đây. Món nào cũng có kẹp riêng và nhãn dị ứng, ai dị ứng thì hỏi cô trước. Bé xếp năm món lên bàn nhé!',
          do: [['pose', 'haimuoi', 'pointAt', [A - 0.2, 0.5], true], ['pose', 'com', 'clap', [A - 1.4, 2]]],
          interactive: { type: 'drag', hint: '👆 Kéo từng món từ xe lên bàn', settleMs: 700, focus: { target: [A, 0.72, -0.45], yaw: 0, pitch: 19, dist: 3.75, fov: 41 },
            items: [['thungkem', 0], ['banhmi', 1], ['tra', 2], ['phong', 3], ['hopquy', 4]].map(([prop, k]) => ({ prop, to: tiec(X5[k]), grab: [0, 0.1, 0], size: 74, do: [['emit', 'sparkle', tiec(X5[k], 0.2), { n: 7 }]] })),
            onDone: [['pose', 'haimuoi', 'clap', [A, 3]]], doneText: '🍽️ Món nào cũng đúng chỗ rồi!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Đẹp quá đi! Để tớ bưng thêm hộp khăn giấy ra... hắt... hắt... quay đi mau... hắt-xì-cốc!',
          focus: { target: [A + 0.95, 0.84, -0.6], yaw: 0, pitch: 7, dist: 4.3, fov: 41 },
          do: [...['thungkem', 'banhmi', 'tra', 'phong', 'hopquy'].map((p, k) => ['put', p, tiec(X5[k]), undefined, 0]), ['put', 'xe', [A - 6.4, 0.012, 0.30], [0, 0, 0], 2300, 0], ['hold', 'noi', 'hopkhan', { offset: [0, -0.02, 0.18] }], ['delay', 900, ['pose', 'noi', 'gasp', [A + 2.6, 3], true]], ['delay', 1700, ['sneeze', [A + 5, 0.9]]], ...vayKhan.map(([, t, c]) => ['delay', t + 1700, c]), ['delay', 2750, ['emit', 'paper', { at: 'noi/top', d: [0.25, 0, 0.1] }, { n: 12, area: [0.12, 0.06, 0.06] }]], ['delay', 2850, ['pose', 'haimuoi', 'gasp', [A + 1.4, 1]]], ['delay', 2850, ['pose', 'com', 'gasp', [A - 1, 1.5]]]] },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! May mà Nồi quay đi, món ăn không sao, chỉ có khăn trải bàn bay phần phật. Mà sao cậu cứ hắt hơi hoài vậy?',
          do: [['hide', 'xe'], ['drop', 'noi'], ['put', 'hopkhan', [A + 1.85, 0.53, -0.72], [0, -20, 0], 500], ['walk', 'cunbo', [A + 1.35, 0.35], [A + 1.6, 3], 1.4], ['delay', 800, ['pose', 'cunbo', 'pointAt', [A + 1.9, 1.6], true]], ['face', 'noi', [A + 1.8, 2]], ['pose', 'haimuoi', 'idle', [A + 1, 3]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tớ biết rồi! Tại tớ vui quá đó. Hễ vui là hơi trong bụng nhảy tưng tưng, bật ra thành hắt-xì. Tớ vẽ lên Kính Mờ Bếp nhé!',
          focus: { target: [A + 3.15, 0.72, -0.7], yaw: 0, pitch: 5, dist: 2.95, fov: 40, up: 0.05 },
          do: [['walk', 'noi', [A + 2.55, -0.25], [A + 2.8, 3], 1.5], ['walk', 'cunbo', [A + 1.7, 0.2], [A + 2.8, 2], 1.4], ['face', 'doozie', [A + 3.4, 2]], ['delay', 900, ['pose', 'noi', 'pointAt', [A + 3.3, 0.9], true]], ['delay', 1500, ['kinh', 've']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Mình thử cho chắc nhé! Món dễ hỏng cô Hai cất tủ lạnh, tối mới dọn ra. Bọn mình sang bếp chung, ở đó có bảng đen!',
          do: [['walk', 'com', [A - 2.3, -0.1], [A - 1.8, 3], 1.4], ['delay', 700, ['pose', 'com', 'cheer', [A - 1.8, 3], true]], ['pose', 'haimuoi', 'clap', [A - 0.6, 3]], ['delay', 900, ['pose', 'noi', 'cheer', [A + 2.2, 3]]]] },
      ] },
    { id: 's2', title: 'Hắt-xì lên bảng đen', zone: 'b', light: 'day',
      camera: { target: [B, 1.36, -0.7], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [B, 0.84, -0.6], yaw: 0, pitch: 7, dist: 4.4, fov: 41 },
      startActors: { haimuoi: { x: B, z: -2.15, yaw: 0 }, noi: { x: B, z: -0.2, yaw: 0 }, com: { x: B - 2.75, z: 0.15, yaw: 45 }, doozie: { x: B + 2.75, z: 0.15, yaw: -45 }, cunbo: { x: B - 0.66, z: 0.58, yaw: 15 } },
      beats: [
        { voice: 'haimuoi', speaker: 'Cô Hai Muôi', text: 'Đây là bếp chung. Mình rắc bột màu để thấy hơi bay tới đâu, không dùng đồ ăn. Nồi đứng giữa, cách hai tấm bảng bằng nhau nhé!',
          do: [['pose', 'haimuoi', 'wave', [B, 3], true], ['delay', 2400, ['pose', 'haimuoi', 'pointAt', [B - 0.7, 0.6], true]], ['delay', 1200, ['pose', 'com', 'inspectGlasses', [B - 1.9, 1.4]]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Lần này tớ làm mặt thật nghiêm, không vui chút nào hết! Bé rắc ba lọ bột màu quanh vành nắp giúp tớ nhé.',
          do: [['pose', 'noi', 'idle', [B, 3], true], ['pose', 'doozie', 'clap', [B + 2, 2]]],
          interactive: { type: 'tap', hint: '👆 Chạm từng lọ để rắc bột màu', settleMs: 1500, focus: { target: [B, 0.80, -0.7], yaw: 0, pitch: 12, dist: 3.8, fov: 41 }, targets: [lo('lodo', -0.86, 0), lo('lovang', -0.30, 1), lo('loxanh', 0.26, 2)],
            onDone: [['sneeze', [B - 1.72, -0.62]], ['delay', 960, ['show', 'chum']], ['delay', 960, ['size', 'chum', 1, 420, 0.25]], ['delay', 960, ['put', 'chum', [B - 1.62, 0.90, -0.50], [0, 0, 40], 420, 0.05]], ['delay', 1390, ['hide', 'chum']], ['delay', 1380, ['show', 'bang1/cham']], ['delay', 1380, ['size', 'bang1/cham', 1, 260, 0.25]], ['delay', 1500, ['show', 'bang1/den']], ['delay', 1500, ['pose', 'com', 'gasp', [B - 1.6, 1.2]]], ['delay', 1500, ['pose', 'cunbo', 'gasp', [B - 1.4, 1.6]]]], doneText: '😲 Hắt-xì-cốc! Xem tấm bảng kìa!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Chấm màu bắn khắp bảng, xa ơi là xa! Ơ, có một chấm đen thui. Mình có rắc màu đen đâu nhỉ?',
          focus: { target: [B - 1.45, 0.72, -0.5], yaw: 0, pitch: 6, dist: 2.75, fov: 40, up: 0.05 },
          do: [['hide', 'chum'], ['show', 'bang1/cham'], ['size', 'bang1/cham', 1, 0], ['show', 'bang1/den'], ['delay', 1900, ['show', 'bang1/vong']], ['walk', 'cunbo', [B - 0.95, 0.12], [B - 0.9, 2], 1.5], ['delay', 1200, ['pose', 'cunbo', 'pointAt', [B - 1.5, 1.1], true]], ['delay', 2000, ['emit', 'sparkle', [B - 1.5, 0.70, -0.55], { n: 5 }]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Lần hai chỉ đổi một điều thôi: che khăn giấy. Vẫn bột màu ấy, vẫn đứng chỗ ấy. Bé kéo tờ khăn cho Nồi nhé!',
          do: [['show', 'khangiay'], ['put', 'khangiay', { at: 'banbot', d: [0.84, 0.25, 0.08] }, [0, 0, 0], 0], ['walk', 'cunbo', [B - 0.66, 0.58], [B, 2], 1.5], ['face', 'noi', [B + 0.8, 1.2]], ['pose', 'doozie', 'pointAt', [B + 1.8, 0.9], true]],
          interactive: { type: 'drag', hint: '👆 Kéo tờ khăn giấy tới cho Nồi', settleMs: 300, focus: { target: [B + 0.35, 0.80, -0.6], yaw: 0, pitch: 11, dist: 3.8, fov: 41 }, items: [{ prop: 'khangiay', to: [B + 0.52, 0.66, -0.16], rot: [0, 38, 0], size: 84 }],
            onDone: [['sneeze', [B + 1.72, -0.62]], ['delay', 960, ['show', 'chum']], ['delay', 940, ['put', 'chum', [B + 0.12, 0.70, -0.22], [0, 0, 0], 0]], ['delay', 960, ['size', 'chum', 0.6, 260, 0.2]], ['delay', 980, ['put', 'chum', [B + 0.40, 0.68, -0.18], [0, 0, 30], 260, 0]], ['delay', 1250, ['hide', 'chum']], ['delay', 1200, ['show', 'khangiay/mau']], ['delay', 1380, ['show', 'bang2/it']], ['delay', 1900, ['pose', 'doozie', 'cheer', [B + 1.9, 3]]], ['delay', 2100, ['put', 'khangiay', [B + 0.52, 0.66, 0.02], [0, 6, 0], 500, 0.03]]], doneText: '🤧 Màu nằm hết trên khăn rồi!' } },
        { voice: 'haimuoi', speaker: 'Cô Hai Muôi', text: 'Bảng bên này gần như sạch, bột màu dính trên khăn. Khăn dùng rồi còn bẩn lắm, bé vo lại, bỏ vào thùng có nắp nhé!',
          do: [['hide', 'chum'], ['show', 'bang2/it'], ['hide', 'khangiay'], ['put', 'khanvo', [B + 0.62, 0.66, 0.02], [0, 0, 0], 0], ['show', 'khanvo'], ['delay', 400, ['turn', 'thungb/nap', [-78, 0, 0], 400]], ['face', 'doozie', [B + 1.6, 1.4]], ['face', 'noi', [B + 0.3, 3]], ['pose', 'haimuoi', 'pointAt', [B + 0.8, 0.8], true]],
          interactive: { type: 'drag', hint: '👆 Bỏ khăn giấy vào thùng', settleMs: 900, focus: { target: [B + 0.95, 0.74, -0.7], yaw: 0, pitch: 12, dist: 3.5, fov: 41 }, items: [{ prop: 'khanvo', to: { at: 'thungb', d: [0, 0.50, 0.02] }, size: 80, do: [['put', 'khanvo', { at: 'thungb', d: [0, 0.14, 0.0] }, [0, 60, 0], 320, 0], ['delay', 420, ['turn', 'thungb/nap', [0, 0, 0], 380, [-78, 0, 0]]], ['delay', 800, ['hide', 'khanvo']]] }],
            onDone: [['pose', 'noi', 'cheer', [B + 0.5, 3]]], doneText: '🗑️ Gọn gàng! Xong rồi thì đi rửa tay!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tớ nghiêm mặt mà vẫn hắt hơi, vậy đâu phải tại vui! Còn cái chấm đen... À, dưới nắp tớ cứ lạo xạo, lại nhột hoài một chỗ!',
          focus: { target: [B, 1.10, -0.7], yaw: 0, pitch: 6, dist: 5.7, fov: 41 },
          do: [['hide', 'khanvo'], ['turn', 'thungb/nap', [0, 0, 0], 0], ['hide', 'khangiay'], ['walk', 'noi', [B, 0.2], [B, 3], 1.4], ['delay', 700, ['pose', 'noi', 'gasp', [B, 3], true]], ['delay', 2600, ['rattle', 1700]], ['delay', 1500, ['pose', 'com', 'inspectGlasses', [B - 1.8, 1.6]]]] },
      ] },
    { id: 's3', title: 'Hẻm Vành Nắp', zone: 'c', light: 'night',
      camera: { target: [C, 1.25, -0.9], yaw: 0, pitch: 7, dist: 6.2, fov: 41 }, close: { target: [C, 0.98, -0.8], yaw: 0, pitch: 8, dist: 4.6, fov: 41 },
      startActors: { noi: { x: C, z: 0.35, yaw: 0 }, com: { x: C - 2.25, z: 0.2, yaw: 40 }, cunbo: { x: C - 1.45, z: 0.7, yaw: 25 }, doozie: { x: C + 2.3, z: 0.25, yaw: -40 }, haimuoi: { x: C + 3.05, z: 0.0, yaw: -35 } },
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Đêm xuống rồi. Hẻm Vành Nắp này cong y như vành nắp tớ. Hơi nước ơi, phóng to chỗ nhột lên! Lốc cốc, lốc cốc, to lên nào!',
          do: [['pose', 'noi', 'cheer', [C, 3], true], ['rattle', 1300], ['delay', 1500, ['lid', 1, 350]], ['delay', 1600, ['emit', 'steam', 'noi/top', { ms: 2400, rate: 26 }]], ['delay', 1800, ['emit', 'steam', [C - 0.3, 0.8, -0.9], { ms: 1700, rate: 26, area: [1.0, 0.2, 0.2] }]], ...['sotcu', 'chuong', 'vetbui'].flatMap((p, k) => [['size', p, 0.05, 0], ['hide', p], ['delay', 2100 + k * 250, ['show', p]], ['delay', 2120 + k * 250, ['size', p, 1, 1000, 0.05]]]), ['delay', 3500, ['fx', [C - 0.4, 1.2, -0.7]]], ['delay', 3600, ['pose', 'com', 'gasp', [C - 1.4, 1.4]]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C + 1.4, 1.4]]], ['delay', 4300, ['lid', 0, 500]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Nhìn nè! Bụi bay lên chạm mấy sợi cù hồng. Sợi cù báo tin, chuông reng reng, rồi một luồng hơi thật mạnh tống bụi ra. Đó là hắt hơi!',
          focus: { target: [C - 0.1, 0.98, -0.9], yaw: 0, pitch: 8, dist: 3.9, fov: 41 },
          do: [['walk', 'noi', [C + 1.55, 0.55], [C + 1.2, 3], 1.8], ['walk', 'doozie', [C + 2.05, -0.02], [C + 1.0, 1.6], 1.6], ['delay', 900, ['pose', 'doozie', 'pointAt', [C + 0.9, 0.9], true]], ['delay', 1200, ['emit', 'dust', [C - 0.5, 0.62, -1.05], { ms: 1300, rate: 14, area: [0.5, 0.05, 0.05] }]], ...[0, 1, 2].flatMap((k) => tre(2200 + k * 160, lac(k, 13))), ...tre(3100, reng), ['delay', 3300, ['emit', 'notes', [C - 0.5, 1.7, -1.1], { n: 5 }]], ['delay', 4300, ['emit', 'steam', [C - 0.5, 0.8, -0.8], { n: 26, area: [0.6, 0.1, 0.1] }]], ['delay', 4300, ['emit', 'dust', [C - 0.5, 0.9, -0.6], { n: 24, area: [0.6, 0.1, 0.1] }]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Vậy bụi ở đâu ra? Có vệt bụi chạy dọc vành nắp này! Bé chạm từng đám bụi, lần theo xem nó dẫn tới đâu nhé!',
          do: [...yen, ['pose', 'com', 'pointAt', [C - 1.5, 0.9], true], ['pose', 'doozie', 'inspectGlasses', [C + 1.0, 1.2]]],
          interactive: { type: 'tap', seq: true, hint: '👆 Chạm lần theo vệt bụi', settleMs: 1600, focus: { target: [C - 0.3, 0.80, -0.9], yaw: 0, pitch: 13, dist: 3.35, fov: 41 },
            targets: [...[-1.55, -0.70, 0.12].map((x, k) => ({ at: [C + x, 0.50, -0.97], size: 86, do: [['emit', 'sparkle', [C + x, 0.55, -0.95], { n: 8 }], ['size', `vetbui/v${k}`, 1.35, 260], ['delay', 280, ['size', `vetbui/v${k}`, 1, 260, 1.35]]] })), { at: [C + 0.72, 0.74, -1.2], size: 110, do: [['emit', 'dust', [C + 0.72, 0.72, -1.05], { n: 18, area: [0.2, 0.1, 0.05] }], ['delay', 200, ['show', 'hattieu']], ['delay', 210, ['size', 'hattieu', 1, 600, 0.25]], ['delay', 210, ['put', 'hattieu', HAT, [0, 0, 0], 600, 0.05]], ['delay', 800, ['fx', [C + 0.72, 1.0, -1.0]]], ['delay', 600, ['pose', 'com', 'gasp', [C - 1.2, 1.5]]], ['delay', 600, ['pose', 'noi', 'gasp', [C + 1.2, 2.5]]]] }],
            doneText: '🫢 Có hạt gì nằm kẹt trong khe kìa!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Đúng cái hạt đen hôm nọ rồi! Một hạt tiêu nứt, chắc kẹt dưới vành nắp từ ngày đầu. Bé kéo thìa gỗ tới, múc nó ra nào!',
          do: [...yen, ['show', 'hattieu'], ['size', 'hattieu', 1, 0], ['put', 'hattieu', HAT, [0, 0, 0], 0], ['show', 'thiago'], ['show', 'dehat'], ['walk', 'cunbo', [C - 0.35, 0.12], [C + 0.1, 2.4], 1.6], ['walk', 'noi', [C + 2.15, 0.62], [C + 1.4, 3], 1.5], ['walk', 'doozie', [C + 2.75, 0.05], [C + 1.6, 1.8], 1.5], ['delay', 1100, ['pose', 'cunbo', 'pointAt', [C + 0.4, 0.9], true]]],
          interactive: { type: 'drag', hint: '🥄 Kéo thìa gỗ tới hạt tiêu', settleMs: 2300, focus: { target: [C + 0.75, 0.74, -0.8], yaw: 0, pitch: 13, dist: 3.1, fov: 41 }, items: [{ prop: 'thiago', to: [C + 0.72, 0.58, -0.86], rot: [0, -8, 0], rot0: [0, -8, 0], size: 96, do: [
            ['put', 'hattieu', [C + 0.72, 0.84, -0.86], [20, 0, 0], 520, 0.10], ['delay', 560, ['put', 'thiago', [C + 0.95, 0.90, -0.40], [0, -8, 0], 650, 0.10]], ['delay', 560, ['put', 'hattieu', [C + 0.95, 1.16, -0.40], [30, 0, -10], 650, 0.10]], ['delay', 1300, ['put', 'hattieu', [C + 1.25, 0.60, -0.22], [40, 0, -30], 520, 0.16]], ['delay', 1500, ['put', 'thiago', [C + 1.62, 1.02, -0.52], [0, -8, 0], 500, 0.05]], ['delay', 1850, ['emit', 'star', [C + 1.25, 1.0, -0.1], { n: 8 }]]] }],
            onDone: [['hide', 'thiago'], ['pose', 'noi', 'cheer', [C + 1.6, 3]], ['pose', 'cunbo', 'cheer', [C, 3]]], doneText: '🎉 Hạt tiêu ra rồi!' } },
        { voice: 'haimuoi', speaker: 'Cô Hai Muôi', text: 'Tiêu có chất cay, bụi tiêu lại mịn, nên chạm vào mũi là nhột ngay. Mũi các con cũng vậy đó! Giờ thổi hơi lần nữa xem sao?',
          focus: { target: [C + 0.55, 0.96, -0.8], yaw: 0, pitch: 9, dist: 4.1, fov: 41 },
          do: [...yen, ['hide', 'thiago'], ['show', 'dehat'], ['put', 'hattieu', [C + 1.25, 0.60, -0.22], [40, 0, -30], 0], ['size', 'vetbui', 0.01, 700], ['walk', 'haimuoi', [C + 2.15, -0.05], [C + 1.6, 3], 1.5], ['walk', 'doozie', [C + 2.95, 0.2], [C + 1.6, 2.4], 1.5], ['walk', 'noi', [C + 2.55, 0.85], [C + 1.4, 3], 1.4], ['walk', 'cunbo', [C - 1.45, 0.6], [C - 0.6, 3], 1.5], ['delay', 900, ['pose', 'haimuoi', 'pointAt', [C + 1.5, 1.4], true]]],
          interactive: { type: 'button', label: '💨 Thổi hơi qua khe', runningText: '💨 Phùuuu...', ms: 2900, do: [['emit', 'steam', [C - 0.5, 0.62, -1.0], { ms: 2000, rate: 26, area: [0.7, 0.08, 0.1] }], ...[0, 1, 2].map((k) => ['turn', `sotcu/s${k}`, [0, 0, 3], 600]), ['delay', 1500, ['turn', 'sotcu/s0', [0, 0, 0], 700, [0, 0, 3]]], ['delay', 1500, ['turn', 'sotcu/s1', [0, 0, 0], 700, [0, 0, 3]]], ['delay', 1500, ['turn', 'sotcu/s2', [0, 0, 0], 700, [0, 0, 3]]]],
            onDone: [['emit', 'hearts', [C - 0.5, 1.1, -0.9], { n: 8, area: [0.5, 0.1, 0.1] }], ['pose', 'com', 'cheer', [C - 1.4, 3]]], doneText: '😌 Sợi cù nằm yên, chuông im ru!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Vậy là bụi tiêu cù tớ, chứ đâu phải tại vui! Tớ đoán chưa trúng, về sửa hình thôi. Đại Tiệc sắp bắt đầu rồi!',
          focus: { target: [C, 1.16, -0.9], yaw: 0, pitch: 7, dist: 5.9, fov: 41 },
          do: [...yen, ['hide', 'thiago'], ['hide', 'vetbui'], ['walk', 'noi', [C - 0.1, 0.45], [C, 3], 2.6], ['delay', 1500, ['pose', 'noi', 'cheer', [C, 3], true]], ['delay', 900, ['rattle', 1000]], ['pose', 'com', 'clap', [C - 1.6, 3]], ['pose', 'doozie', 'cheer', [C + 2.0, 3]], ['pose', 'haimuoi', 'clap', [C + 1.6, 3]], ['pose', 'cunbo', 'cheer', [C - 1.0, 3]]] },
      ] },
    { id: 's4', title: 'Giàn đèn ba mươi lăm thẻ', zone: 'a', light: 'toi',
      camera: { target: [A, 1.30, -0.9], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A, 0.95, -0.8], yaw: 0, pitch: 7, dist: 4.9, fov: 41 },
      startActors: { cosuong: { x: A + X5[0], z: -1.98, yaw: 0 }, bacto: { x: A + X5[1], z: -2.0, yaw: 0 }, banep: { x: A + X5[2], z: -1.98, yaw: 0 }, cout: { x: A + X5[3], z: -1.98, yaw: 0 }, haimuoi: { x: A + X5[4], z: -1.98, yaw: 0 }, com: { x: A - 2.5, z: -0.65, yaw: 25 }, doozie: { x: A + 4.15, z: -0.2, yaw: -35 }, noi: { x: A + 2.55, z: -0.25, yaw: 15 }, cunbo: { x: A - 0.45, z: 0.2, yaw: 0 } },
      setup: [['call', 'toi'], ['hide', 'xe'], ['hide', 'thungkem'], ['hide', 'hopquy'], ['show', 'kem'], ['show', 'quy'], ...[['banhmi', 1], ['tra', 2], ['phong', 3]].map(([p, k]) => ['put', p, tiec(X5[k]), undefined, 0]), ['hide', 'phao']],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ về sửa đây! Bé lau lớp hơi nước giúp tớ, xem cái gì đã làm tớ hắt hơi nhé!',
          focus: { target: [A + 3.15, 0.72, -0.7], yaw: 0, pitch: 5, dist: 2.95, fov: 40, up: 0.05 }, do: [['pose', 'noi', 'pointAt', [A + 3.3, 0.9], true], ['face', 'doozie', [A + 3.3, 1.6]]],
          interactive: { type: 'erase', doneText: '💡 Kính sáng rồi, hình đúng hiện ra!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Rõ rồi nhé: bụi cay chạm mũi, mũi nhột, thân mình đẩy hơi thật mạnh để tống bụi ra. Đừng nín, đừng bịt mũi, cứ che cho khéo!',
          focus: { target: [A + 3.35, 0.72, -0.7], yaw: 0, pitch: 5, dist: 2.75, fov: 40, up: 0.05 }, do: [['kinh', 'ro'], ['pose', 'doozie', 'pointAt', [A + 3.4, 1.0], true], ['delay', 3200, ['walk', 'noi', [A - 2.85, -0.45], [A - 3.4, 2], 3.4]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Ơ, phấn hoa bay qua, lại nhột! Quay đi, che khăn giấy... hắt-xì-cốc! Khăn vào thùng rồi. Bé xoa xà phòng rửa hai quai giúp tớ!',
          focus: { target: [A - 3.0, 0.70, -0.75], yaw: 0, pitch: 8, dist: 3.0, fov: 41 },
          do: [['kinh', 'ro'], ['walk', 'noi', [A - 2.85, -0.45], [A - 3.4, 2], 3.4], ['walk', 'com', [A - 1.95, -0.2], [A - 2.6, 1.6], 1.5], ['emit', 'petals', [A - 3.0, 1.5, -0.3], { ms: 1500, rate: 8, area: [0.6, 0.1, 0.2] }], ['delay', 1500, ['put', 'khana', [A - 3.22, 0.66, -0.22], [0, -40, 0], 0]], ['delay', 1500, ['show', 'khana']], ['delay', 1600, ['sneeze', [A - 5.2, 0.5]]], ['delay', 2100, ['turn', 'thunga/nap', [-78, 0, 0], 350]], ['delay', 3500, ['hide', 'khana']], ['delay', 3500, ['show', 'voa']], ['delay', 3500, ['put', 'voa', [A - 3.22, 0.66, -0.22], [0, 0, 0], 0]], ['delay', 3560, ['put', 'voa', { at: 'thunga', d: [0, 0.50, 0.02] }, [0, 90, 0], 600, 0.35]], ['delay', 4200, ['put', 'voa', { at: 'thunga', d: [0, 0.14, 0] }, [0, 120, 0], 280, 0]], ['delay', 4550, ['turn', 'thunga/nap', [0, 0, 0], 350, [-78, 0, 0]]], ['delay', 4900, ['hide', 'voa']], ['delay', 4300, ['face', 'noi', [A - 3.2, 0.6]]]],
          interactive: { type: 'spin', at: { at: 'noi', d: [0, -0.1, 0] }, size: 190, turns: 3, helpMs: 2600, hint: '🧼 Xoay tròn xoa xà phòng cho Nồi', during: [['emit', 'bubbles', { at: 'noi', d: [-0.30, 0.02, 0.15] }, { n: 5, area: [0.08, 0.06, 0.05] }], ['emit', 'bubbles', { at: 'noi', d: [0.30, 0.02, 0.15] }, { n: 5, area: [0.08, 0.06, 0.05] }], ['emit', 'bubbles', 'voi', { n: 3, area: [0.15, 0.02, 0.1] }]], duringMs: 200,
            steps: [{ at: 0.33, hint: '🫧 Đếm nào: một, hai, ba...' }, { at: 0.66, hint: '🫧 Mười lăm, mười sáu...' }], onDone: [['emit', 'drops', { at: 'noi', d: [0, 0.3, 0.1] }, { n: 16, area: [0.3, 0.02, 0.1] }], ['pose', 'noi', 'cheer', [A - 2.6, 3]], ['emit', 'sparkle', 'noi', { n: 14, area: [0.3, 0.1, 0.1] }]], doneText: '✨ Đủ hai mươi giây, sạch bong!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Ai cũng sẵn sàng bên món của mình rồi, chỉ còn thiếu ánh đèn! Bé chạm năm tấm thẻ lớn, mỗi thẻ thắp sáng một món nhé!',
          focus: { target: [A, 1.34, -1.6], yaw: 0, pitch: 4, dist: 5.1, fov: 41 },
          do: [['kinh', 'ro'], ['hide', 'khana'], ['hide', 'voa'], ['turn', 'thunga/nap', [0, 0, 0], 0], ['walk', 'noi', [A + 0.42, 0.2], [A + 0.3, 3], 3.2], ['walk', 'com', [A - 2.5, -0.65], [A - 1.8, 3], 1.5], ['walk', 'doozie', [A + 2.5, -0.65], [A + 1.8, 3], 2.0], ['delay', 900, ['pose', 'com', 'pointAt', [A - 1.6, 1.4], true]]],
          interactive: { type: 'tap', hint: '👆 Chạm năm tấm thẻ lớn trên giàn', settleMs: 1500, focus: { target: [A, 1.38, -1.6], yaw: 0, pitch: 4, dist: 4.9, fov: 41 },
            targets: THE.map((p, k) => ({ at: p, size: 78, do: [...thap(k), ['fx', { at: p, d: [0, 0, 0.1] }], ['emit', 'sparkle', tiec(X5[k], 0.3), { n: 10, area: [0.2, 0.08, 0.1] }], ['pose', NGUOI[k], 'cheer', [A + X5[k], 3], true], ['call', 'nho', k]] })),
            onDone: [['light', 'dem', 1600], ...phao(500), ['emit', 'confetti', [A, 2.6, -1.4], { n: 40, area: [2.2, 0.1, 0.3] }], ['pose', 'com', 'cheer', [A - 1.8, 3]], ['pose', 'doozie', 'cheer', [A + 1.8, 3]], ['pose', 'noi', 'cheer', [A + 0.4, 3]], ['pose', 'cunbo', 'cheer', [A - 0.4, 3]]], doneText: '🎆 Đủ ba mươi lăm thẻ, cả vòm sáng bừng!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Tớ có đĩa bánh riêng này. Nhưng khoan, lỡ đang bưng món mà mũi nhột nhột, sắp hắt hơi, thì mình làm gì nhỉ?',
          do: [['call', 'sang'], ...phao(), ['show', 'diacun'], ['face', 'cunbo', [A - 0.4, 3]], ['delay', 800, ['pose', 'cunbo', 'wave', [A - 0.9, 3], true]], ['pose', 'noi', 'idle', [A + 0.4, 3]]],
          interactive: { type: 'pick', hint: '🤧 Sắp hắt hơi thì...', options: ['Quay đi, che khăn giấy hay khuỷu tay', 'Hắt luôn rồi lau món ăn'], answer: 0, wrong: '🤔 Món bị hắt vào thì phải bỏ, tiếc lắm! Chọn lại nhé!', doneText: '👏 Đúng rồi! Che xong nhớ rửa tay nữa!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Mỗi món trên bàn là một bí kíp bé đã học. Bé ơi, trả lời hai câu hỏi cuối cùng để nhận Thẻ Bí Kíp thứ ba mươi sáu nhé!',
          do: [['call', 'sang'], ...phao(), ['show', 'diacun'], ['pose', 'cunbo', 'idle', [A - 0.9, 3]], ...NGUOI.map((q, k) => ['pose', q, k % 2 ? 'clap' : 'idle', [A + X5[k], 4]]), ['pose', 'com', 'cheer', [A - 1.8, 4]], ['pose', 'doozie', 'clap', [A + 1.8, 4]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Cái gì làm Nồi hắt hơi hoài?', options: ['Bụi tiêu kẹt dưới vành nắp', 'Tại Nồi vui quá', 'Tại trời tối'], answer: 0, praise: '🎉 Đúng rồi! Bụi tiêu cay chạm vào là nhột!', hint: 'Nhớ cái hạt nứt trong Hẻm Vành Nắp nhé!' },
            { q: 'Hắt hơi vào khăn giấy xong thì làm gì?', options: ['Cất khăn vào túi áo', 'Lấy khăn lau bàn', 'Bỏ khăn vào thùng, rửa tay'], answer: 2, praise: '🎉 Giỏi quá! Rửa đủ hai mươi giây nhé!', hint: 'Nhớ chiếc thùng có nắp và bồn rửa của Nồi nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Cảm ơn bé đã quậy bếp cùng tớ suốt ba mươi sáu chương! Nhớ món nào, bé cứ mở lại chương đó nhé. Vào tiệc thôi, lốc cốc!',
          focus: { target: [A, 1.05, -0.9], yaw: 0, pitch: 6, dist: 5.1, fov: 41 },
          do: [['call', 'sang'], ['show', 'diacun'], ...phao(), ['delay', 300, ['pose', 'noi', 'cheer', [A + 0.4, 3], true]], ['delay', 900, ['rattle', 1400]], ...NGUOI.map((q, k) => ['delay', 300 * k, ['pose', q, k % 2 ? 'wave' : 'cheer', [A + X5[k], 4]]]), ['pose', 'com', 'wave', [A - 1.8, 4]], ['pose', 'doozie', 'cheer', [A + 1.8, 4]], ['pose', 'cunbo', 'cheer', [A - 0.4, 3]], ['emit', 'confetti', [A, 2.7, -1.0], { loop: true, rate: 9, area: [2.6, 0.1, 0.4] }], ['emit', 'light', [A, 3.0, -2.6], { loop: true, rate: 7, area: [2.8, 0.2, 0.1] }], ['delay', 1600, ['fx', [A, 1.7, -0.4]]]] },
      ] },
  ],
};
