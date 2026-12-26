// Chương 14 · Phô mai kéo sợi dài như dây thừng (nóng vừa thì sợi đạm lỏng ra, trượt cạnh nhau). Nguồn: facts/ch14.md
// Ba khu trên một lối đá: a tiệm pizza phố ô liu (x -12,5) · b xưởng phô mai cô Sợi (x 0) · c quảng trường tháp chuông, sân khấu dây đạm (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const ban = (x, y, z) => ({ at: 'ban', d: [x, y, z] }), thu = (x, y, z) => ({ at: 'banthu', d: [x, y, z] }), san = (x, y, z) => ({ at: 'san', d: [x, y, z] });
const PX = -0.25, S = 1.1;   // tâm bánh trên bàn, cỡ bánh
const BANH = { target: [A + 0.74, 0.74, -1.2], yaw: 0, pitch: 19, dist: 1.72, fov: 40 };
const XEP = { target: [A + 0.70, 0.74, -1.25], yaw: 0, pitch: 24, dist: 1.9, fov: 40 };
const KINH = { target: [A + 2.35, 0.68, -0.6], yaw: 0, pitch: 5, dist: 3.0, fov: 40, up: 0.05 };
const BAN2 = { target: [B + 0.62, 0.80, -1.05], yaw: 0, pitch: 15, dist: 1.95, fov: 40 };
const BAN3 = { target: [B + 1.0, 0.88, -0.6], yaw: 0, pitch: 6, dist: 4.1, fov: 41 };
const DAY = { target: [C, 1.23, -1.3], yaw: 0, pitch: 5, dist: 4.4, fov: 41 };
const G = (32 * Math.PI) / 180, KEO = [Math.cos(G) * 0.36, 0.13, Math.sin(G) * 0.36];   // đường kéo miếng bánh, khớp src/props.py
const SOI = [1, 2, 3, 4, 5, 6].map((k) => `pizza/soi${k}`);
const keoXong = [...SOI.flatMap((s) => [['show', s], ['size', s, 1, 0]]), ['move', 'pizza/mieng', KEO, 0]];
const lienLai = [...SOI.map((s) => ['hide', s]), ['move', 'pizza/mieng', [0, 0, 0], 0]];
// ba đĩa thử: hai nửa khối phô mai bị nĩa kéo ra
const tach = (p, d, y, g, ms) => [['move', `${p}/trai`, [-d, y, 0], ms, [0, 0, 0]], ['move', `${p}/phai`, [d, y, 0], ms, [0, 0, 0]], ['turn', `${p}/trai`, [0, 0, g], ms, [0, 0, 0]], ['turn', `${p}/phai`, [0, 0, -g], ms, [0, 0, 0]]];
const xongBaDia = [...tach('maulanh', 0.075, 0, 9, 0), ...tach('maunguoi', 0.06, 0, 7, 0), ['hide', 'maunguoi/soi'], ...tach('maunong', 0.1, 0.05, 0, 0), ['show', 'maunong/soi'], ['size', 'maunong/soi', 1, 0], ['move', 'maunong/soi', [0, 0.05, 0], 0]];
// mô hình khổng lồ: kim nhiệt và hai xe trượt
const W0 = 0.5, W1 = 0.78, kim = (k) => [0, 0, 115 - 230 * k];
const hat = (k, dx = 0) => [1, 2, 3, 4].flatMap((g) => [['size', `daydam/keo${g}`, [1, 1 - 0.6 * k, 1], 0], ['move', `daydam/keo${g}`, [(g % 2 ? -1 : 1) * dx, -0.022 * k, 0], 0]]);
const amVua = [['turn', 'dongho/kim', kim(0.64), 0], ['glow', 'bepnong/day', 0.7, 0], ['hide', 'daydam/chay'], ...hat(0.66)];
const D = 0.42, dangKeo = [['turn', 'dongho/kim', kim(0.64), 0], ['glow', 'bepnong/day', 0.7, 0], ...hat(0.66, D), ['move', 'daydam/trai', [-D, 0, 0], 0], ['move', 'daydam/phai', [D, 0, 0], 0]];
const NHAN = ['lat1', 'lat2', 'lat3', 'la1', 'oliu1', 'oliu2'];
const tren = (r, g, y = 0.055) => ban(PX + r * Math.cos((g * Math.PI) / 180), y, 0.02 + r * Math.sin((g * Math.PI) / 180));
const raLo = [['hide', 'banhsong'], ['drop', 'bacvanh'], ['hide', 'banhxeng'], ...NHAN.map((n) => ['hide', n]), ['show', 'pizza'], ...lienLai];
export const CHAPTER_SCRIPT = {
  n: 14, id: 'bephoahoc-ch14', v: 1, icon: '🧀', title: 'Phô mai kéo sợi dài như dây thừng',
  lesson: 'Phô mai nóng vừa thì sợi đạm mềm ra, trượt cạnh nhau nên kéo thành sợi. Bánh mới ra lò phải chờ bớt nóng rồi mới cắn nhé!',
  cast: [['bacvanh', 'Bác Vành', 1.15], ['cosoi', 'Cô Sợi', 1.13]],
  props: {
    thot: { zone: 'a', at: ban(PX, 0, 0.02), scale: S }, pizza: { zone: 'a', at: ban(PX, 0.02, 0.02), scale: S, off: ['soi1', 'soi2', 'soi3', 'soi4', 'soi5', 'soi6'] },
    daynoi: { zone: 'a', at: ban(PX, 0, 0), hidden: true }, nemcun: { zone: 'a', at: [A - 1.72, 0.012, 0.05], hidden: true },
    banhsong: { zone: 'a', at: ban(PX, 0.02, 0.02), scale: S, hidden: true }, banhxeng: { zone: 'a', at: ban(PX, 0.03, 0.02 - 0.62 * S), scale: S, hidden: true },
    lat1: { zone: 'a', model: 'latpm', at: ban(-0.86, 0, 0.23), scale: 1.25, hidden: true }, lat2: { zone: 'a', model: 'latpm', at: ban(-0.665, 0, 0.23), scale: 1.25, hidden: true }, lat3: { zone: 'a', model: 'latpm', at: ban(0.2, 0, 0.23), scale: 1.25, hidden: true },
    la1: { zone: 'a', model: 'lahung', at: ban(0.4, 0, 0.23), scale: 1.25, hidden: true }, oliu1: { zone: 'a', model: 'oliu', at: ban(0.6, 0, 0.23), scale: 1.25, hidden: true }, oliu2: { zone: 'a', model: 'oliu', at: ban(0.8, 0, 0.23), scale: 1.25, hidden: true },
    gaykeo: { zone: 'b', at: 'thung' },
    maulanh: { zone: 'b', at: thu(-0.62, 0, 0.02), scale: 1.12 }, maunong: { zone: 'b', at: thu(0, 0, 0.02), scale: 1.12, off: ['soi'] }, maunguoi: { zone: 'b', at: thu(0.62, 0, 0.02), scale: 1.12, off: ['soi'] },
    batkeo: { zone: 'b', at: thu(-0.34, 0, 0.04), scale: 1.2, hidden: true, off: ['soi'] }, batroi: { zone: 'b', at: thu(0.34, 0, 0.04), scale: 1.2, hidden: true, off: ['cuc'] },
    daydam: { zone: 'c', at: 'san', hidden: true, off: ['chay'] }, bepnong: { zone: 'c', at: 'san' }, dongho: { zone: 'c', at: san(0, 1.70, -0.56) },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['chauOaiHuong', -15.51, 1.37, 21, 1.04], ['chauHoa', -9.83, 1.21, -3, 1.17], ['xuongRong', -16.8, -1.35, 12, 0.93], ['meo', -17.09, -2.73, -31, 0.98], ['binhTuoi', -7.4, -2.56, -16, 1.1], ['chauOaiHuong', -7.11, -0.9, 20, 1.03], ['xuongRong', -17.73, -0.66, 37, 1.13], ['chauOaiHuong', -3.6, 1.2, -23, 1.03], ['chauHoa', 3.71, 1.25, -4, 1.09], ['xuongRong', -4.96, -1.51, 11, 0.96], ['meo', 5.14, -0.59, -39, 1.14], ['binhTuoi', 3.68, -1.47, 14, 1.08], ['chauOaiHuong', -3.64, -0.71, 32, 1.15], ['xuongRong', -3.94, -2.61, -38, 1.11], ['chauOaiHuong', 9.67, 1.35, -6, 1.04], ['chauHoa', 16.05, 1.27, 32, 1.13], ['xuongRong', 17.27, -0.59, -32, 1.01], ['meo', 16.72, -2.4, 40, 1.04], ['chauOaiHuong', 7.2, -1.86, -8, 1.05], ['chauHoa', 8.2, -1.44, 30, 0.97], ['xuongRong', 7.5, -2.77, -18, 1.1]],
  butterflies: [['Vang', -14.9, 1.15, -0.5, 0.55, 1.1], ['Hong', -8.6, 1.0, -0.3, 0.55, 1.1], ['Hong', -3.6, 1.0, -0.3, 0.55, 1], ['Vang', 3.9, 1.0, -0.35, 0.55, 0.7], ['Vang', 8.7, 1.0, -0.3, 0.55, 0.9], ['Xanh', 16.7, 1.1, -0.3, 0.55, 1.1]],
  scenes: [
    { id: 's1', title: 'Sợi phô mai không chịu đứt', zone: 'a', light: 'day',
      camera: { target: [A + 0.2, 1.12, -0.6], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [A + 0.4, 0.86, -0.6], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { bacvanh: { x: A + 1.12, z: -2.02, yaw: -8 }, com: { x: A - 1.45, z: -0.42, yaw: 35 }, doozie: { x: A - 0.72, z: -0.42, yaw: 30 }, noi: { x: A + 1.55, z: -0.3, yaw: -15 }, cunbo: { x: A - 2.2, z: 0.05, yaw: 40 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Trưa nay cả phố ô liu thơm lừng. Bác Vành vừa lấy từ lò vòm ra một chiếc pizza tròn xoe, phô mai trắng phủ kín mặt bánh.',
          do: [['pose', 'bacvanh', 'wave', [A + 0.6, 3]], ['emit', 'steam', { at: 'pizza', d: [0, 0.08, 0] }, { ms: 9000, rate: 3, area: [0.18, 0.02, 0.1] }], ['delay', 900, ['pose', 'com', 'cheer', [A - 0.6, 3]]], ['delay', 1800, ['pose', 'noi', 'wave', [A + 1.4, 3]]], ['delay', 2000, ['rattle', 900]]] },
        { voice: 'bacvanh', speaker: 'Bác Vành', text: 'Lò nóng, bánh mới ra cũng nóng lắm, các con đứng sau vạch xanh nhé. Bánh nguội bớt rồi, bác mới cho kéo thử một miếng!',
          focus: { target: [A - 0.1, 0.92, -1.0], yaw: 0, pitch: 7, dist: 3.9, fov: 41, up: 0.03 }, do: [['pose', 'bacvanh', 'pointAt', [A - 0.6, 0.4], true], ['face', 'com', [A + 0.2, 1]], ['face', 'doozie', [A + 0.6, 1]], ['delay', 2600, ['pose', 'bacvanh', 'wave', [A + 0.5, 3], true]], ['emit', 'steam', { at: 'pizza', d: [0, 0.08, 0] }, { ms: 5000, rate: 2, area: [0.18, 0.02, 0.1] }]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Nguội bớt rồi, bác Vành gật đầu rồi! Bé vuốt sang ngang kéo miếng bánh ra giúp tớ, xem phô mai làm trò gì nào!',
          do: [...lienLai, ['pose', 'bacvanh', 'clap', [A + 0.5, 3]], ['pose', 'doozie', 'pointAt', [A + 0.4, 0.6], true]],
          interactive: { type: 'swipe', hint: '👆 Vuốt sang ngang để kéo miếng bánh', at: ban(PX + 0.25, 0.08, 0.15), size: 210, need: 1100, focus: BANH,
            drive: [['move', 'pizza/mieng', KEO, [0, 0, 0]], ...SOI.map((s) => ['size', s, 1, 0.02])], steps: [{ at: 0.01, do: SOI.map((s) => ['show', s]) }],
            onDone: [['emit', 'sparkle', ban(0.1, 0.18, 0.2), { n: 12 }], ['pose', 'bacvanh', 'cheer', [A + 0.5, 3]], ['pose', 'com', 'gasp', [A - 0.3, 2]]], doneText: '🧀 Ôi, phô mai ra sợi dài ngoằng!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Ối ối, một sợi vắt lên quai tớ rồi! Tớ lùi một bước, sợi dài thêm một khúc. Cứu tớ với, tớ sắp thành cái giá phơi mì rồi!',
          focus: { target: [A + 1.1, 0.70, -0.8], yaw: 0, pitch: 8, dist: 3.0, fov: 40, up: 0.04 },
          do: [...keoXong, ['walk', 'noi', [A + 1.77, -0.3], [A + 1.3, 3], 1.4], ['delay', 500, ['show', 'daynoi']], ['delay', 600, ['pose', 'noi', 'gasp', [A + 1.4, 3], true]], ['delay', 900, ['rattle', 1600]], ['pose', 'bacvanh', 'clap', [A + 0.8, 3]], ['pose', 'doozie', 'gasp', [A + 0.6, 1.4]], ['delay', 3200, ['rattle', 1200]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Khoan, tớ hiểu rồi! Trong phô mai có cô nhện tí hon ngồi dệt tơ. Tớ vẽ ngay lên Kính Mờ Bếp cho cả nhà xem!',
          focus: KINH, do: [['hide', 'daynoi'], ...lienLai, ['walk', 'noi', [A + 1.72, -0.25], [A + 2.0, 3], 1.5], ['delay', 1200, ['pose', 'noi', 'pointAt', [A + 2.4, 0.8], true]], ['delay', 1500, ['kinh', 've']], ['face', 'com', [A, 2]], ['face', 'doozie', [A + 0.6, 2]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Có nhện thì phải thấy mạng nhện chứ nhỉ? Cô Sợi ở cuối phố làm ra phô mai này. Mình sang xưởng của cô thử cho rõ đi!',
          focus: { target: [A - 0.35, 1.12, -0.6], yaw: 0, pitch: 6, dist: 5.3, fov: 41 }, do: [['walk', 'com', [A - 1.3, 0.12], [A - 1.1, 3], 1.5], ['delay', 700, ['pose', 'com', 'pointAt', [A - 0.7, 2.2], true]], ['pose', 'doozie', 'clap', [A - 0.5, 3]], ['walk', 'noi', [A + 0.35, 0.2], [A + 0.2, 3], 1.9], ['delay', 1900, ['pose', 'noi', 'cheer', [A + 0.2, 3]]], ['delay', 1800, ['rattle', 900]]] },
      ] },
    { id: 's2', title: 'Kéo thử ở xưởng phô mai', zone: 'b', light: 'day',
      camera: { target: [B + 0.1, 1.14, -0.6], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [B + 0.1, 0.88, -0.6], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cosoi: { x: B - 1.7, z: -2.2, yaw: 0 }, com: { x: B - 0.86, z: -0.42, yaw: 10 }, cunbo: { x: B - 2.55, z: 0.1, yaw: 40 }, noi: { x: B + 2.28, z: -0.15, yaw: -30 }, doozie: { x: B + 2.95, z: 0.25, yaw: -35 } },
      setup: [['hide', 'daynoi']],
      beats: [
        { voice: 'cosoi', speaker: 'Cô Sợi', text: 'Chào các con! Sữa đông thành khối, cô cắt lát, chan nước nóng rồi kéo và nhào cho dẻo. Nước nóng lắm, nên việc này để người lớn làm nhé!',
          focus: { target: [B - 0.75, 0.86, -1.0], yaw: 0, pitch: 8, dist: 4.1, fov: 41, up: 0.05 },
          do: [['pose', 'cosoi', 'wave', [B - 1.2, 3], true], ['emit', 'steam', { at: 'thung', d: [-0.3, 0, 0.1] }, { ms: 12000, rate: 3, area: [0.1, 0.02, 0.2] }], ['size', 'gaykeo/dai', [1, 0.62, 1], 0], ['move', 'gaykeo/gay', [0, -0.165, 0], 0],
            ...[0, 1, 2].flatMap((i) => [['delay', 1600 + i * 2400, ['size', 'gaykeo/dai', [1, 1.05, 1], 1100, [1, 0.62, 1]]], ['delay', 1600 + i * 2400, ['move', 'gaykeo/gay', [0, 0.022, 0], 1100, [0, -0.165, 0]]], ...(i < 2 ? [['delay', 2900 + i * 2400, ['size', 'gaykeo/dai', [1, 0.62, 1], 900, [1, 1.05, 1]]], ['delay', 2900 + i * 2400, ['move', 'gaykeo/gay', [0, -0.165, 0], 900, [0, 0.022, 0]]]] : [])]),
            ['delay', 1500, ['pose', 'cosoi', 'bendPull', [B - 1.7, 0], true]], ['delay', 1000, ['pose', 'com', 'gasp', [B - 1.3, 1]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Mình thử cho công bằng nhé! Ba miếng mô-da-rê-la bằng nhau, chỉ khác độ nóng: đĩa xanh lạnh, đĩa cam nóng vừa, đĩa tím nóng rồi để nguội.',
          do: [['size', 'gaykeo/dai', [1, 1.05, 1], 0], ['move', 'gaykeo/gay', [0, 0.022, 0], 0], ['walk', 'cosoi', [B + 0.93, -1.85], [B + 0.8, 3], 2.2], ['pose', 'com', 'pointAt', [B - 0.2, 0.8], true], ['emit', 'steam', { at: 'maunong', d: [0, 0.08, 0] }, { ms: 3500, rate: 2, area: [0.06, 0.01, 0.03] }]],
          interactive: { type: 'tap', seq: true, hint: '👆 Chạm đĩa xanh, đĩa cam, rồi đĩa tím', settleMs: 2200, focus: BAN2,
            targets: [
              { at: thu(-0.62, 0.08, 0.02), size: 112, do: [...tach('maulanh', 0.075, 0, 9, 160), ['emit', 'star', thu(-0.62, 0.12, 0.05), { n: 5 }]] },
              { at: thu(0, 0.08, 0.02), size: 112, do: [['show', 'maunong/soi'], ['size', 'maunong/soi', 1, 1300, [0.02, 1, 1]], ['move', 'maunong/soi', [0, 0.05, 0], 1300, [0, 0, 0]], ...tach('maunong', 0.1, 0.05, 0, 1300), ['delay', 1300, ['emit', 'sparkle', thu(0, 0.16, 0.05), { n: 10 }]]] },
              { at: thu(0.62, 0.08, 0.02), size: 112, do: [['show', 'maunguoi/soi'], ['size', 'maunguoi/soi', [0.22, 1, 1], 450, [0.02, 1, 1]], ...tach('maunguoi', 0.022, 0, 2, 450), ['delay', 480, ['hide', 'maunguoi/soi']], ...tach('maunguoi', 0.06, 0, 7, 140).map((c) => ['delay', 490, [...c.slice(0, 4), c[0] === 'move' ? [c[2][0] * 0.36, 0, 0] : [0, 0, c[2][2] * 0.28]]]), ['delay', 520, ['emit', 'star', thu(0.62, 0.12, 0.05), { n: 5 }]]] },
            ], onDone: [['pose', 'cosoi', 'clap', [B + 0.6, 3]]], doneText: '🧀 Chỉ miếng nóng vừa mới ra sợi dài!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Miếng lạnh gãy cái rụp, miếng để nguội vừa kéo đã đứt. Chắc cô nhện mê chỗ ấm nên chỉ dệt tơ ở đĩa cam thôi!',
          focus: BAN3, do: [...xongBaDia, ['walk', 'noi', [B + 1.75, 0.05], [B + 1.3, 3], 1.4], ['delay', 700, ['pose', 'noi', 'pointAt', [B + 1.0, 1.4], true]], ['delay', 900, ['rattle', 1200]], ['walk', 'cosoi', [B + 0.93, -1.85], [B + 0.8, 3], 2.2, 'clap']] },
        { voice: 'cosoi', speaker: 'Cô Sợi', text: 'Giờ hai bát nóng như nhau, chỉ đổi loại phô mai. Bát xanh là mô-da-rê-la, bát hồng là ri-cốt-ta. Bé nhấc hai chiếc nĩa lên giúp cô nhé!',
          do: [['hide', 'maulanh'], ['hide', 'maunong'], ['hide', 'maunguoi'], ['show', 'batkeo'], ['show', 'batroi'], ['walk', 'cosoi', [B + 0.62, -1.85], [B + 0.6, 3], 2.2], ['delay', 500, ['pose', 'cosoi', 'pointAt', [B + 0.5, 0], true]], ...['batkeo', 'batroi'].map((b) => ['emit', 'steam', { at: b, d: [0, 0.12, 0] }, { ms: 3500, rate: 1.3, area: [0.08, 0.01, 0.05] }])],
          interactive: { type: 'slider', hint: '👆 Kéo để nhấc hai chiếc nĩa', from: '🥣', to: '🍴', focus: BAN2,
            drive: [['move', 'batkeo/nia', [0, 0.2, 0], [0, 0, 0]], ['size', 'batkeo/soi', [1, 1, 1], [1, 0.04, 1]], ['move', 'batroi/nia', [0, 0.2, 0], [0, 0, 0]]],
            steps: [{ at: 0.02, do: [['show', 'batkeo/soi']] }, { at: 0.45, do: [['show', 'batroi/cuc'], ['move', 'batroi/cuc', [0, -0.012, 0], 420, [0, 0.09, 0]]], hint: '👀 Bên nào kéo ra sợi nhỉ?' }],
            onDone: [['emit', 'sparkle', thu(-0.34, 0.3, 0.05), { n: 10 }], ['pose', 'com', 'gasp', [B - 0.4, 1.4]]], doneText: '🍴 Bát xanh ra sợi, bát hồng rời từng cục!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Nóng như nhau mà bát hồng chẳng có sợi nào. Vậy bí mật nằm bên trong phô mai rồi! Nồi ơi, phóng to lên cho tụi mình xem với!',
          focus: BAN3, do: [['move', 'batkeo/nia', [0, 0.2, 0], 0], ['show', 'batkeo/soi'], ['size', 'batkeo/soi', 1, 0], ['move', 'batroi/nia', [0, 0.2, 0], 0], ['show', 'batroi/cuc'], ['move', 'batroi/cuc', [0, -0.012, 0], 0], ['walk', 'doozie', [B + 2.55, 0.2], [B + 2.2, 3], 1.5], ['delay', 800, ['pose', 'doozie', 'wave', [B + 2.0, 2.6], true]], ['delay', 2600, ['pose', 'noi', 'cheer', [B + 1.4, 3]]], ['delay', 2700, ['rattle', 1000]], ['pose', 'com', 'clap', [B - 0.6, 3]]] },
      ] },
    { id: 's3', title: 'Dây đạm khổng lồ', zone: 'c', light: 'golden',
      camera: { target: [C, 1.22, -0.7], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [C, 1.0, -0.6], yaw: 0, pitch: 6, dist: 4.8, fov: 41 },
      startActors: { noi: { x: C + 1.35, z: 0.12, yaw: -8 }, com: { x: C - 2.3, z: -0.92, yaw: 40 }, doozie: { x: C - 3.02, z: -1.42, yaw: 40 }, cunbo: { x: C - 1.75, z: 0.35, yaw: 30 }, cosoi: { x: C + 2.35, z: -1.0, yaw: -25 } },
      setup: [['turn', 'dongho/kim', kim(0), 0], ['glow', 'bepnong/day', 0, 0]],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Có ngay! Cô nhện ơi, tớ phóng to phô mai lên, cô hết chỗ trốn rồi nhé. Lốc cốc, lốc cốc, to lên nào!',
          do: [['pose', 'noi', 'cheer', [C + 1.1, 3], true], ['rattle', 1100], ['delay', 1100, ['lid', 1, 350]], ['delay', 1200, ['emit', 'steam', 'noi/top', { ms: 2600, rate: 26 }]], ['delay', 1500, ['emit', 'steam', san(0, 0.5, 0.2), { ms: 1700, rate: 30, area: [0.9, 0.3, 0.2] }]],
            ['size', 'daydam', 0.05, 0], ['delay', 1900, ['show', 'daydam']], ['delay', 1950, ['size', 'daydam', 1, 1200, 0.05]], ['delay', 3300, ['fx', san(0, 1.2, 0.4)]], ['delay', 3400, ['pose', 'com', 'gasp', [C - 1.6, 1.6]]], ['delay', 3500, ['pose', 'doozie', 'gasp', [C - 2.2, 2]]], ['delay', 3500, ['pose', 'cosoi', 'clap', [C + 1.8, 2]]], ['delay', 4200, ['lid', 0, 500]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Oa, sợi đạm trong phô mai to như dây thừng! Các sợi nằm cạnh nhau, xen giữa là viên mỡ vàng, giọt nước và mấy hạt keo xanh dính chúng lại.',
          focus: DAY, do: [['size', 'daydam', 1, 0], ['walk', 'noi', [C + 2.95, 0.1], [C + 2.2, 2], 2.4], ['walk', 'cunbo', [C - 3.45, 0.42], [C - 2.6, 2], 2.2], ['delay', 600, ['pose', 'com', 'pointAt', [C - 1.7, 0.9], true]], ...[1, 2, 3, 4].flatMap((g) => [['delay', 2800 + g * 260, ['glow', `daydam/keo${g}`, 0.6, 260]], ['delay', 3500 + g * 260, ['glow', `daydam/keo${g}`, 0, 400]]])] },
        { voice: 'cosoi', speaker: 'Cô Sợi', text: 'Cô đã kéo và nhào trong nước nóng nên sợi mới thẳng hàng như vậy. Lúc lạnh, hạt keo xanh giữ sợi thật chặt, giật mạnh là gãy đó!',
          focus: DAY, do: [['turn', 'dongho/kim', kim(0.04), 0], ['pose', 'cosoi', 'pointAt', [C + 1.8, 0.8], true], ['face', 'com', [C - 1.4, 1.4]], ...[2600, 3300, 4000].flatMap((t) => [['trai', -1], ['phai', 1], ['keo1', -1], ['keo2', 1], ['keo3', -1], ['keo4', 1]].flatMap(([n, s]) => [['delay', t, ['move', `daydam/${n}`, [s * 0.014, 0, 0], 120, [0, 0, 0]]], ['delay', t + 260, ['move', `daydam/${n}`, [0, 0, 0], 160, [s * 0.014, 0, 0]]]]))] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Vậy mình làm ấm cho vừa nhé! Lạnh thì sợi cứng, nóng quá thì mỡ chảy, sợi nhão. Bé giữ nút, kim tới vùng xanh lá thì buông tay!',
          do: [['turn', 'dongho/kim', kim(0), 0], ...hat(0), ['hide', 'daydam/chay'], ['face', 'com', [C - 1.6, 2]], ['delay', 500, ['pose', 'doozie', 'pointAt', [C - 2.0, 0.9], true]]],
          interactive: { type: 'hold', label: '🔥 Ấm lên', hint: '👇 Giữ, buông khi kim ở vùng xanh lá', window: [W0, W1], ms: 4200, focus: DAY,
            drive: [['turn', 'dongho/kim', kim(1), kim(0)], ['glow', 'bepnong/day', 1, 0], ...[1, 2, 3, 4].flatMap((g) => [['size', `daydam/keo${g}`, [1, 0.4, 1], [1, 1, 1]], ['move', `daydam/keo${g}`, [0, -0.022, 0], [0, 0, 0]]])],
            steps: [{ at: 0.01, do: [['hide', 'daydam/chay']] }, { at: 0.86, do: [['show', 'daydam/chay']] }], during: [['emit', 'steam', san(0, 0.12, 0.1), { n: 3, area: [0.6, 0.02, 0.1] }]], duringMs: 300,
            early: '🥶 Còn lạnh, sợi vẫn cứng. Giữ lâu thêm chút nhé!', late: '🥵 Nóng quá, mỡ chảy, sợi nhão rồi. Thử lại nhé!', lateDo: [['show', 'daydam/chay'], ['delay', 2200, ['hide', 'daydam/chay']]],
            onDone: [...amVua, ['emit', 'sparkle', san(0, 0.9, 0.3), { n: 16 }], ['pose', 'cosoi', 'clap', [C + 1.8, 2]]], doneText: '👌 Ấm vừa đẹp, hạt keo lỏng ra rồi!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Giờ mới kéo được nè! Bé vuốt sang ngang để kéo hai chiếc xe. Nhìn kỹ nhé: từng sợi không tự dài ra, chúng trượt bên nhau!',
          do: [...amVua, ['move', 'daydam/trai', [0, 0, 0], 0], ['move', 'daydam/phai', [0, 0, 0], 0], ['face', 'doozie', [C - 2, 2]], ['pose', 'com', 'pointAt', [C - 1.6, 1.2], true]],
          interactive: { type: 'swipe', hint: '👆 Vuốt sang ngang để kéo hai xe', at: san(0, 0.85, 0.1), size: 250, need: 1300, focus: DAY,
            drive: [['move', 'daydam/trai', [-D, 0, 0], [0, 0, 0]], ['move', 'daydam/phai', [D, 0, 0], [0, 0, 0]], ...[1, 2, 3, 4].map((g) => ['move', `daydam/keo${g}`, [(g % 2 ? -1 : 1) * D, -0.0145, 0], [0, -0.0145, 0]])],
            onDone: [...dangKeo, ['fx', san(0, 1.0, 0.4)], ['pose', 'doozie', 'cheer', [C - 1.8, 3]], ['pose', 'cosoi', 'cheer', [C + 2, 3]]], doneText: '🤝 Trượt dài ra mà vẫn níu nhau!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'À, chẳng có cô nhện nào cả! Sợi đạm ấm lên thì trượt dài mà vẫn níu nhau. Tớ đoán chưa trúng rồi, về sửa hình thôi!',
          focus: { target: [C + 0.1, 1.12, -0.7], yaw: 0, pitch: 5, dist: 5.0, fov: 41 }, do: [...dangKeo, ['walk', 'noi', [C + 1.45, 0.1], [C + 1.2, 3], 2.6], ['delay', 1400, ['pose', 'noi', 'cheer', [C + 0.9, 3], true]], ['delay', 800, ['rattle', 1000]], ['pose', 'com', 'clap', [C - 2.4, 3]], ['pose', 'doozie', 'cheer', [C - 1.8, 3]], ['delay', 1000, ['pose', 'cosoi', 'clap', [C + 2, 3]]], ['pose', 'cunbo', 'cheer', [C - 3, 3]]] },
      ] },
    { id: 's4', title: 'Chiếc bánh của cả nhóm', zone: 'a', light: 'dusk',
      camera: { target: [A + 0.3, 1.08, -0.6], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 0.4, 0.86, -0.6], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { bacvanh: { x: A + 1.12, z: -2.02, yaw: -8 }, com: { x: A - 0.95, z: -0.4, yaw: 35 }, doozie: { x: A + 3.35, z: -0.15, yaw: -35 }, noi: { x: A + 1.72, z: -0.25, yaw: 10 }, cunbo: { x: A - 1.75, z: 0.12, yaw: 40 } },
      setup: [['hide', 'daynoi'], ['hide', 'pizza'], ['show', 'banhsong'], ...NHAN.map((n) => ['show', n])],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ về sửa đây! Bé lau lớp hơi nước giúp tớ, xem trong phô mai thật ra có những ai nhé!',
          focus: KINH, do: [['pose', 'noi', 'pointAt', [A + 2.4, 0.8], true], ['face', 'doozie', [A + 2.6, 1.5]]],
          interactive: { type: 'erase', doneText: '🧀 Kính sáng rồi, toàn là sợi đạm!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Nóng vừa thì sợi đạm lỏng ra, trượt cạnh nhau nên mình kéo được. Nguội đi thì chúng ngừng trượt. Nóng quá thì lại nhão mất!',
          focus: { ...KINH, dist: 2.8 }, do: [['kinh', 'ro'], ['pose', 'doozie', 'pointAt', [A + 2.6, 1.0], true], ['pose', 'noi', 'clap', [A + 1.9, 3]]] },
        { voice: 'bacvanh', speaker: 'Bác Vành', text: 'Bác hỏi rồi, hôm nay không ai dị ứng sữa. Các con rửa tay sạch chưa? Xếp phô mai, lá húng và ô liu lên bánh giúp bác nào!',
          do: [['kinh', 'ro'], ['show', 'banhsong'], ['reset', 'banhxeng'], ['hide', 'banhxeng'], ['pose', 'bacvanh', 'wave', [A + 0.6, 3], true], ['walk', 'com', [A - 0.62, -0.42], [A + 0.2, 0.9], 1.5]],
          interactive: { type: 'drag', hint: '👆 Kéo từng món lên mặt bánh', focus: XEP, settleMs: 5800,
            items: [{ prop: 'lat1', to: tren(0.14, 200), size: 58, goalSize: 60 }, { prop: 'lat2', to: tren(0.14, 320), size: 58, goalSize: 60 }, { prop: 'lat3', to: tren(0.14, 80), size: 58, goalSize: 60 }, { prop: 'la1', to: tren(0.02, 0, 0.07), size: 58, goalSize: 60 }, { prop: 'oliu1', to: tren(0.17, 25), size: 58, goalSize: 60 }, { prop: 'oliu2', to: tren(0.17, 262), size: 58, goalSize: 60 }],
            onDone: [['pose', 'bacvanh', 'cheer', [A + 0.6, 3]], ['emit', 'sparkle', ban(PX, 0.12, 0.05), { n: 14 }], ['delay', 900, ['hide', 'banhsong']], ...NHAN.map((n) => ['delay', 900, ['hide', n]]), ['delay', 900, ['show', 'banhxeng']], ['walk', 'bacvanh', [A + 0.72 + PX, -2.0], [A + 0.72 + PX, 0], 1.6], ['delay', 1500, ['hold', 'bacvanh', 'banhxeng', { offset: [0, 0.14, 0.04] }]],
              ['delay', 1700, ['focus', { target: [A - 0.6, 0.86, -1.2], yaw: 0, pitch: 9, dist: 3.8, fov: 41, up: 0.05 }]], ['delay', 1800, ['walk', 'bacvanh', [A - 1.35, -0.62], [A - 2.05, -1.5], 1.9]], ['delay', 4300, ['hold', 'bacvanh', 'banhxeng', { offset: [0, 0.4, 0.04] }]], ['delay', 4400, ['walk', 'bacvanh', [A - 1.55, -0.87], [A - 2.05, -1.5], 0.6]],
              ['delay', 5000, ['emit', 'sparks', { at: 'lo', d: [0, 0.1, 0.25] }, { n: 10 }]], ['delay', 5050, ['hide', 'banhxeng']], ['delay', 5100, ['drop', 'bacvanh']], ['delay', 5250, ['pose', 'bacvanh', 'wave', [A - 1.0, 3]]]], doneText: '🍕 Đẹp quá! Bác Vành đưa bánh vào lò!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Bơ có bánh riêng cho cún, không ăn pizza đâu. Bánh vừa ra lò, phô mai còn nóng bỏng. Mình làm gì trước nhỉ?',
          do: [...raLo, ['show', 'nemcun'], ['emit', 'steam', { at: 'pizza', d: [0, 0.08, 0] }, { ms: 12000, rate: 3, area: [0.18, 0.02, 0.1] }], ['walk', 'cunbo', [A - 1.3, 0.3], [A - 1.1, 3], 1.4], ['delay', 700, ['pose', 'cunbo', 'wave', [A - 1.1, 3], true]], ['walk', 'com', [A - 0.45, -0.4], [A - 0.2, 3], 1.4], ['walk', 'bacvanh', [A + 1.12, -2.02], [A + 0.9, 3], 1.9, 'wave']],
          interactive: { type: 'pick', hint: '🍕 Bánh vừa ra lò thì...', options: ['Chờ bớt nóng, ngồi ngay ngắn', 'Cắn liền một miếng to'], answer: 0, wrong: '🤔 Phô mai nóng dính vào miệng là bỏng đó. Chọn lại nhé!', doneText: '🪑 Chờ bớt nóng, ngồi yên, cắn miếng nhỏ!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Bánh bớt nóng rồi. Cả nhóm kéo sợi trên đĩa, cắn miếng nhỏ, nhai thật kỹ. Bé ơi, trả lời hai câu hỏi để nhận Thẻ Bí Kíp phô mai nhé!',
          focus: { target: [A + 0.5, 0.98, -0.8], yaw: 0, pitch: 8, dist: 4.5, fov: 41, up: 0.05 }, do: [...raLo, ['show', 'nemcun'], ...keoXong, ['pose', 'com', 'cheer', [A - 0.2, 4]], ['pose', 'doozie', 'cheer', [A + 2.6, 4]], ['pose', 'noi', 'cheer', [A + 1.5, 4]], ['pose', 'bacvanh', 'clap', [A + 0.6, 4]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Vì sao phô mai nóng vừa kéo ra được sợi?', options: ['Vì có cô nhện dệt tơ', 'Vì sợi đạm trượt cạnh nhau', 'Vì phô mai có dây thun'], answer: 1, praise: '🎉 Đúng rồi! Sợi đạm trượt mà vẫn níu nhau!', hint: 'Nhớ hai chiếc xe kéo mấy sợi dây khổng lồ nhé!' },
            { q: 'Miếng phô mai nào kéo ra sợi dài?', options: ['Miếng lạnh ở đĩa xanh', 'Miếng để nguội ở đĩa tím', 'Miếng nóng vừa ở đĩa cam'], answer: 2, praise: '🎉 Giỏi lắm! Nóng vừa thì sợi mới trượt!', hint: 'Nhớ ba chiếc đĩa trên bàn cô Sợi nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tạm biệt cô nhện tưởng tượng nhé! Chương sau còn lạ hơn nữa: có mấy hạt nho khô biết nhảy múa. Hẹn gặp bé, lốc cốc!',
          do: [...raLo, ['show', 'nemcun'], ...keoXong, ['walk', 'noi', [A + 1.3, 0.2], [A + 1.1, 3], 1.5], ['delay', 900, ['rattle', 1300]], ['delay', 2200, ['pose', 'noi', 'cheer', [A + 1.1, 3], true]], ['pose', 'com', 'clap', [A - 0.2, 3]], ['pose', 'cunbo', 'cheer', [A - 1.1, 3]], ['delay', 1500, ['fx', [A + 0.6, 1.4, 0.3]]], ['delay', 1600, ['emit', 'confetti', [A + 0.6, 1.9, 0.1], { n: 26, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
