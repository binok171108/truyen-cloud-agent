// Chương 15 · Mười hai giây bay đầu tiên (Wilbur và Orville Wright, 17 tháng 12 năm 1903). Nguồn: facts/ch15.md
// Ba khu trên một lối đi cát: a vườn khinh khí cầu (x -12.5) · b tiệm xe đạp ở Dayton (x 0) · c bãi cát Kitty Hawk (x 13)
const A = -12.5, B = 0, C = 13;
const RAY = [C - 1.75, 0.115, -1.35], DAP = [C + 2.55, 0.0, -1.35];   // trên đường ray · chỗ hạ xuống cát
const DEM = ['một', 'hai', 'ba', 'bốn', 'năm', 'sáu', 'bảy', 'tám', 'chín', 'mười', 'mười một', 'mười hai'];
// chuyến bay mười hai giây thật: chạy đà trên ray, nhấc lên, nhấp nhô rồi chạm cát
function bay({ world, later, now }) {
  const e = world.props.maybay; if (!e) return; const id = (e.__anim = {});
  const step = (k) => {
    if (e.__anim !== id) return; const u = Math.max(0, (k - 0.22) / 0.78), x = k < 0.22 ? RAY[0] + 1.35 * (k / 0.22) ** 2 : RAY[0] + 1.35 + (DAP[0] - RAY[0] - 1.35) * u, hop = Math.sin(Math.PI * u) ** 0.7;
    const y = k < 0.22 ? RAY[1] : RAY[1] * (1 - u) + 0.62 * hop + 0.15 * Math.sin(u * 12.6) * hop, doc = k < 0.22 ? 0 : (0.9 * Math.cos(Math.PI * u) + 0.7 * Math.cos(u * 12.6)) * 6 * hop;
    e.setPosition(x, y, RAY[2]); e.setEulerAngles(Math.sin(u * 9) * 4 * hop, 0, doc);
  };
  if (now) { step(1); return; }
  world.tween(12000, step); DEM.forEach((t, i) => later(i * 1000, () => { const b = document.querySelector('.action-pill'); if (b) b.textContent = `✈️ ${i + 1} giây...`; }));
}
const QUAY = (v) => [['spin', 'maybay/cq0', 'x', v], ['spin', 'maybay/cq1', 'x', -v]];
const MAYCANH = { target: [C + 0.25, 1.0, -0.8], yaw: 15, pitch: 8, dist: 6.2, fov: 41 };
const TAY = [A - 1.12, 0.5, 0.45];   // chỗ Cốm phóng máy bay giấy
const PHONG = (x, n) => [['put', 'mbgiay', TAY, [0, 0, 12], 0], ['pose', 'com', 'cheer', [A, 0.8]], ['put', 'mbgiay', [A + x, 0.06, 0.62], [0, 0, -4], 700 + n * 260, 0.28 + n * 0.16], ['delay', 720 + n * 260, ['show', `co${n}`]], ['delay', 720 + n * 260, ['emit', 'dust', [A + x, 0.05, 0.62], { n: 5 }]]];
export const CHAPTER_SCRIPT = {
  n: 15, id: 'phatminh-ch15', v: 1, icon: '✈️', title: 'Mười hai giây bay đầu tiên',
  lesson: 'Việc lớn nào cũng bắt đầu từ một bước nhỏ. Hôm nay được một chút, mai mình thử xa hơn một chút nữa!',
  calls: { bay, dap: (c) => bay({ ...c, now: true }) },
  cast: [['wilbur', 'Chú Wilbur', 1.16], ['orville', 'Chú Orville', 1.14], ['johnny', 'Cậu bé Johnny', 0.98]],
  props: {
    mbgiay: { zone: 'a', at: TAY, hidden: true, scale: 1.35, hold: { offset: [0.02, 0.06, 0.2], euler: [0, 0, 8] } },
    co1: { zone: 'a', model: 'covach', at: [A - 0.15, 0.03, 0.42], hidden: true },
    co2: { zone: 'a', model: 'covach', at: [A + 0.85, 0.03, 0.42], hidden: true },
    co3: { zone: 'a', model: 'covach', at: [A + 2.0, 0.03, 0.42], hidden: true },
    khungmay: { zone: 'b', at: { at: 'banTho', d: [0, 0, -0.04] }, scale: 1.0 },
    cq1: { zone: 'b', model: 'canhquat', at: [B - 0.32, 0.36, -1.1], rot: [-12, 0, 18] },
    cq2: { zone: 'b', model: 'canhquat', at: [B + 0.32, 0.36, -1.1], rot: [-12, 0, -18] },
    motcanh: { zone: 'b', at: [B, 0.6, 0], hidden: true, scale: 1.0, hold: { offset: [0, -0.1, 0.24] } },
    maybay: { zone: 'c', at: RAY, off: ['nguoilai'] },
    dongxu: { zone: 'c', at: [C + 0.1, 0.8, 0.4], hidden: true, scale: 1.5, hold: { offset: [0, 0.1, 0.22] } },
    dientin: { zone: 'c', at: [C + 0.1, 0.8, 0.4], hidden: true, scale: 1.1, hold: { offset: [0, 0.03, 0.2] } },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['tho', A - 5.0, -1.0, 30, 1.05], ['camTuCau', A + 5.3, -1.7, 0, 1.0], ['haiAu', C - 5.6, -0.7, 30, 1.15], ['haiAu', C + 5.4, -1.35, -35, 1.1], ['haiAu', C + 0.6, -3.2, 20, 1.05], ['haiAu', C - 5.15, -2.5, 25, 1.0, 0.43], ['meo', B + 4.9, -1.1, -25, 1.05], ['duongXi', -9.14, 1.23, 7, 0.93], ['chauHoa', -7.32, -2.62, 7, 1.04], ['haiAu', -7.92, -1.68, -9, 1.08], ['duongXi', -8.52, -0.58, 34, 1.01], ['chauHoa', -17, -1.02, 17, 1.06], ['duongXi', 3.13, 1.36, -24, 1], ['chauHoa', -3.47, -1.79, 29, 0.98], ['haiAu', -4.93, -1.41, -14, 1.1], ['duongXi', 3.42, -2.26, 24, 1.1], ['chauHoa', -3.47, -2.78, 39, 0.94]],
  butterflies: [['Vang', A - 3.6, 1.0, -0.6, 0.55, 1], ['Hong', A + 3.8, 1.15, -0.5, 0.55, 0.9], ['Hong', B - 3.6, 1.2, -0.4, 0.55, 0.8], ['Vang', B + 3.7, 1.2, -0.4, 0.55, 0.9]],
  scenes: [
    { id: 's1', title: 'Chiếc máy bay giấy', zone: 'a', light: 'morning',
      camera: { target: [A - 0.15, 1.16, -0.7], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A, 0.92, -0.4], yaw: 0, pitch: 6, dist: 4.6, fov: 41 },
      startActors: { com: { x: A - 1.6, z: 0.15, yaw: 45 }, doozie: { x: A + 0.6, z: -0.1, yaw: -40 }, gautruc: { x: A - 2.5, z: 0.0, yaw: 45 }, sao: { x: A + 2.6, y: 1.6, z: 0.2, yaw: -30 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Sáng nay ở vườn khinh khí cầu, Cốm gấp một chiếc máy bay giấy thật đẹp rồi phóng vút đi. Ôi, nó chúi đầu xuống cát!',
          do: [['hold', 'com', 'mbgiay'], ['pose', 'com', 'holdShow', [A - 0.8, 2]], ['delay', 1900, ['put', 'mbgiay', [A - 0.2, 0.07, 0.6], [0, 0, -38], 1000, 0.35]], ['delay', 1950, ['pose', 'com', 'cheer', [A - 0.6, 1.4]]], ['delay', 2950, ['emit', 'dust', [A - 0.15, 0.05, 0.6], { n: 8 }]], ['delay', 3000, ['pose', 'com', 'gasp', [A - 0.6, 2]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Hu hu, bay có mấy giây thôi à! Cốm muốn nó bay thật xa cơ. Máy bay đầu tiên trên thế giới chắc là bay giỏi lắm nhỉ?',
          do: [['put', 'mbgiay', [A - 0.2, 0.07, 0.6], [0, 0, -38], 0], ['walk', 'com', [A - 1.05, 0.2], [A - 0.6, 3], 1.4], ['delay', 700, ['pose', 'com', 'gasp', [A - 0.7, 3], true]], ['face', 'doozie', [A - 0.4, 1.4]]] },
        { voice: 'gautruc', speaker: 'Gấu Trúc Mơ Màng', text: 'Oáp... Quá giỏi luôn! Trang mười lăm cuốn sổ của tôi ghi: chuyến bay đầu tiên bay một vòng quanh thế giới rồi về nhà ăn trưa!',
          do: [['walk', 'gautruc', [A - 1.9, 0.25], [A - 1.6, 3], 1.5], ['delay', 600, ['hold', 'gautruc', 'so']], ['delay', 700, ['pose', 'gautruc', 'holdShow', [A - 1.6, 3], true]], ['face', 'com', [A - 1.7, 1.4]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Bay một vòng thế giới á? Sách bách khoa ghi chuyến bay ấy ngắn lắm, ngắn tới mức bé đếm chưa tới mười lăm là máy bay đã hạ xuống rồi!',
          do: [['hold', 'gautruc', 'so'], ['hold', 'doozie', 'bachkhoa'], ['pose', 'doozie', 'holdShow', [A + 0.4, 3], true], ['face', 'com', [A + 0.4, 1.2]]] },
        { voice: 'sao', speaker: 'Sao Ước', text: 'Lấp lánh! Cả nhóm chạy theo ánh sao nhé. Mình ghé một tiệm xe đạp ở nước Mỹ, năm 1903!',
          do: [['fly', 'sao', [A + 0.3, 1.6, 0.35], [A + 0.3, 3]], ['delay', 900, ['fx', [A + 0.3, 1.6, 0.4]]], ['delay', 1000, ['pose', 'com', 'cheer', [A - 0.9, 3]]], ['delay', 1100, ['pose', 'doozie', 'cheer', [A + 0.6, 3]]], ['delay', 1200, ['pose', 'gautruc', 'cheer', [A - 1.8, 3]]]] },
      ] },
    { id: 's2', title: 'Tiệm xe đạp mê bay', zone: 'b', light: 'day',
      camera: { target: [B - 0.05, 1.16, -0.7], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [B, 0.98, -0.6], yaw: 0, pitch: 6, dist: 4.6, fov: 41 },
      startActors: { com: { x: B - 1.75, z: 0.15, yaw: 45 }, doozie: { x: B + 1.85, z: 0.1, yaw: -45 }, gautruc: { x: B - 2.5, z: 0.25, yaw: 45 }, wilbur: { x: B - 1.35, z: -1.0, yaw: 40 }, orville: { x: B + 1.35, z: -1.0, yaw: -40 }, sao: { x: B + 2.6, y: 1.65, z: 0.2, yaw: -30 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Hai anh em Wilbur và Orville Wright có tiệm xe đạp ở thành phố Dayton. Sửa xe xong, hai chú lại mày mò một chiếc máy biết bay!',
          do: [['pose', 'wilbur', 'wave', [B - 0.8, 3]], ['delay', 700, ['pose', 'orville', 'wave', [B + 0.8, 3]]], ['delay', 2800, ['pose', 'wilbur', 'pointAt', [B - 0.3, 0.2]]]] },
        { voice: 'wilbur', speaker: 'Chú Wilbur', text: 'Khinh khí cầu và tàu lượn thì có từ trước rồi. Bọn chú muốn máy bay có động cơ và lái được theo ý mình. Bé lắp hai cánh quạt giúp chú nhé!',
          do: [['walk', 'wilbur', [B - 1.42, -0.95], [B - 0.4, 0.4], 1.3, 'pointAt'], ['walk', 'com', [B - 2.05, -0.1], [B - 0.6, 0.6], 1.4]],
          interactive: { type: 'drag', hint: '🛠️ Kéo hai cánh quạt lên khung máy', settleMs: 900, focus: { target: [B, 0.86, -1.1], yaw: 0, pitch: 7, dist: 3.0, fov: 40 },
            items: [{ prop: 'cq1', to: { at: 'khungmay', d: [-0.5, 0.44, 0.16] }, rot: [0, 0, 24], size: 100, do: [['emit', 'sparkle', 'cq1', { n: 8 }]] }, { prop: 'cq2', to: { at: 'khungmay', d: [0.5, 0.44, 0.16] }, rot: [0, 0, -24], size: 100, do: [['emit', 'sparkle', 'cq2', { n: 8 }]] }],
            onDone: [['pose', 'orville', 'clap', [B + 0.7, 1]]], doneText: '🛠️ Hai cánh quạt vào chỗ rồi!' } },
        { voice: 'orville', speaker: 'Chú Orville', text: 'Cánh quạt được kéo bằng dây xích, y như xe đạp vậy! Khi bay thật thì có động cơ kéo. Giờ bé quay tay thử xem xích có chạy không nào!',
          do: [['walk', 'orville', [B + 1.42, -0.95], [B + 0.4, 0.4], 1.3, 'pointAt'], ['walk', 'doozie', [B + 2.15, -0.1], [B + 0.6, 0.6], 1.4]],
          interactive: { type: 'swipe', hint: '🚲 Vuốt vòng để quay dây xích', at: { at: 'khungmay', d: [0, 0.2, 0.15] }, size: 180, need: 1000, focus: { target: [B, 0.9, -1.2], yaw: 0, pitch: 7, dist: 2.7, fov: 40 },
            drive: [['turn', 'khungmay/tayquay', [0, 0, -1080], [0, 0, 0]], ['turn', 'khungmay/bx0', [0, 0, -900], [0, 0, 0]], ['turn', 'khungmay/bx1', [0, 0, 900], [0, 0, 0]], ['turn', 'khungmay/bx2', [0, 0, -1080], [0, 0, 0]], ['turn', 'khungmay/bx3', [0, 0, 1080], [0, 0, 0]], ['turn', 'cq1/canh', [0, 0, -1440], [0, 0, 0]], ['turn', 'cq2/canh', [0, 0, 1440], [0, 0, 0]]],
            during: [['emit', 'dust', { at: 'khungmay', d: [0.5, 0.45, 0.3] }, { n: 2 }]], duringMs: 420,
            onDone: [['spin', 'cq1/canh', 'z', -700, 5000], ['spin', 'cq2/canh', 'z', 700, 5000], ['spin', 'khungmay/bx0', 'z', -500, 5000], ['spin', 'khungmay/bx1', 'z', 500, 5000], ['pose', 'orville', 'cheer', [B + 0.8, 3]], ['pose', 'com', 'cheer', [B - 1.6, 3]]], doneText: '🌀 Vù vù! Gió mát cả tiệm!' } },
        { voice: 'wilbur', speaker: 'Chú Wilbur', text: 'Người lái nằm sấp trên cánh. Muốn nghiêng bên nào thì lắc hông sang bên ấy, cánh sẽ uốn theo. Bé kéo thanh để uốn cánh thử nhé!',
          do: [['walk', 'wilbur', [B - 0.35, -0.6], [B - 0.3, 3], 1.5], ['delay', 1300, ['hold', 'wilbur', 'motcanh']], ['delay', 1350, ['pose', 'wilbur', 'holdShow', [B - 0.3, 3], true]], ['walk', 'orville', [B + 1.2, -0.85], [B + 0.1, 0.8], 1.3]],
          interactive: { type: 'slider', from: '↙️', to: '↘️', hint: '✈️ Kéo để uốn hai cánh', focus: { target: [B - 0.35, 0.82, -0.4], yaw: 0, pitch: 7, dist: 2.7, fov: 40 },
            drive: [['turn', 'motcanh/trai', [17, 0, 4], [-17, 0, -4]], ['turn', 'motcanh/phai', [-17, 0, 4], [17, 0, -4]]], steps: [{ at: 0.45, do: [['pose', 'orville', 'clap', [B + 0.1, 0.8]]], hint: '✈️ Cánh đang uốn này!' }], goal: 0.96,
            onDone: [['hold', 'wilbur', 'motcanh'], ['pose', 'com', 'clap', [B - 0.8, 0.8]], ['delay', 500, ['turn', 'motcanh/trai', [0, 0, 0], 900, [17, 0, 4]]], ['delay', 500, ['turn', 'motcanh/phai', [0, 0, 0], 900, [-17, 0, 4]]]], doneText: '✈️ Máy bay biết nghe lời rồi!' } },
      ] },
    { id: 's3', title: 'Bãi cát lộng gió', zone: 'c', light: 'cloudy',
      camera: { target: [C - 0.1, 1.12, -0.8], yaw: 0, pitch: 7, dist: 6.5, fov: 41 }, close: { target: [C, 0.98, -0.5], yaw: 0, pitch: 6, dist: 4.8, fov: 41 },
      startActors: { com: { x: C + 1.6, z: 0.15, yaw: -40 }, doozie: { x: C + 2.35, z: 0.0, yaw: -40 }, gautruc: { x: C - 3.0, z: 0.35, yaw: 40 }, johnny: { x: C + 3.1, z: 0.1, yaw: -40 }, wilbur: { x: C - 0.3, z: 0.1, yaw: 25 }, orville: { x: C + 0.55, z: 0.1, yaw: -25 }, sao: { x: C - 3.2, y: 1.8, z: 0.2, yaw: 30 } },
      setup: [['emit', 'dust', [C + 1.5, 0.15, -2.2], { loop: true, rate: 2.5, area: [4.5, 0.05, 0.8] }]],
      beats: [
        { voice: 'orville', speaker: 'Chú Orville', text: 'Bãi cát Kitty Hawk tháng mười hai lạnh quá, vũng nước đóng băng cả rồi! Ai được bay trước nhỉ? Bé tung đồng xu giúp hai chú nhé!',
          do: [['hold', 'orville', 'dongxu'], ['pose', 'orville', 'holdShow', [C + 0.4, 3], true], ['pose', 'wilbur', 'clap', [C + 0.1, 1.6]]],
          interactive: { type: 'tap', hint: '🪙 Chạm đồng xu để tung lên', focus: { target: [C + 0.15, 0.98, -0.1], yaw: 0, pitch: 6, dist: 3.4, fov: 40 }, settleMs: 1900,
            targets: [{ at: 'dongxu', size: 92, do: [['put', 'dongxu', [C + 0.3, 1.62, 0.35], [900, 0, 0], 520, 0], ['delay', 540, ['put', 'dongxu', [C + 0.45, 0.72, 0.42], [1800, 0, 0], 480, 0]], ['delay', 1060, ['hold', 'orville', 'dongxu']], ['delay', 1100, ['emit', 'star', [C + 0.4, 0.95, 0.4], { n: 8 }]], ['delay', 1150, ['pose', 'wilbur', 'cheer', [C - 0.2, 3]]]] }],
            onDone: [['hold', 'orville', 'dongxu'], ['pose', 'orville', 'holdShow', [C + 0.4, 3]], ['pose', 'wilbur', 'cheer', [C - 0.2, 3]]], doneText: '🪙 Chú Wilbur được bay trước!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Chú Wilbur vừa nhấc máy bay lên thì, ối, mũi máy chúi xuống cát! Không ai nản cả. Hai anh em sửa máy mấy hôm, rồi thử lại.',
          focus: MAYCANH,
          do: [['hide', 'dongxu'], ['walk', 'orville', [C - 3.05, -0.35], [C - 1.5, -0.6], 1.9], ['walk', 'com', [C + 0.55, -3.2], [C + 0.4, 0], 1.9], ['walk', 'doozie', [C + 1.35, -3.25], [C + 0.7, 0], 1.9], ['walk', 'johnny', [C + 2.15, -3.2], [C + 1, 0], 1.9], ['walk', 'gautruc', [C - 3.75, 0.25], [C - 1, 0], 1.5], ['walk', 'wilbur', [C - 1.6, 0.3], RAY, 1.7], ['delay', 1300, ['leave', 'wilbur', [C - 1.65, 0.1]]], ['delay', 1650, ['show', 'maybay/nguoilai']], ...QUAY(900).map((c) => ['delay', 1700, c]), ['delay', 2300, ['put', 'maybay', [C - 0.4, 0.16, -1.35], [0, 0, 4], 1200, 0]], ['delay', 3500, ['put', 'maybay', [C + 0.35, 0.5, -1.35], [0, 0, 15], 700, 0]], ['delay', 4200, ['put', 'maybay', [C + 0.95, 0.12, -1.35], [0, 0, -13], 650, 0]], ['delay', 4850, ['emit', 'dust', [C + 1.8, 0.1, -1.1], { n: 26, area: [0.3, 0.05, 0.5] }]], ...QUAY(0).map((c) => ['delay', 5000, c]), ['delay', 4900, ['pose', 'com', 'gasp', [C + 0.8, 0.5]]], ['delay', 4950, ['pose', 'johnny', 'gasp', [C + 1.6, 0.5]]]] },
        { voice: 'orville', speaker: 'Chú Orville', text: 'Sáng mười bảy tháng mười hai, sửa xong rồi, tới lượt chú bay! Anh Wilbur chạy theo đỡ đầu cánh. Bé đếm cùng mọi người xem chú bay được mấy giây nhé!',
          focus: MAYCANH,
          do: [['hide', 'maybay/nguoilai'], ['put', 'maybay', RAY, [0, 0, 0], 1100, 0.1], ['enter', 'wilbur', [C - 2.35, 0.62], [C - 1, 1]], ['walk', 'orville', [C - 1.45, 0.32], [C - 1.2, 3], 1.7, 'cheer'], ['walk', 'com', [C + 0.55, -3.2], [C + 0.2, 0.5], 1.4], ['walk', 'doozie', [C + 1.35, -3.25], [C + 0.7, 0.5], 1.4], ['walk', 'johnny', [C + 2.15, -3.2], [C + 1.2, 0.5], 1.4]],
          interactive: { type: 'action_btn', label: '✈️ Cất cánh nào!', runningText: '✈️ Chạy đà...', doneText: '✈️ Mười hai giây, bay rồi!', ms: 12900,
            do: [['leave', 'orville', [C - 1.55, 0.12]], ['show', 'maybay/nguoilai'], ...QUAY(1100), ['delay', 500, ['call', 'bay']], ['delay', 900, ['walk', 'wilbur', [C + 0.75, 0.2], [C + 2, 0], 0.62, 'cheer']], ['delay', 3500, ['pose', 'com', 'cheer', [C + 0.6, 1.2]]], ['delay', 4200, ['pose', 'johnny', 'cheer', [C + 1.8, 1.2]]], ['delay', 5200, ['pose', 'doozie', 'cheer', [C + 1.2, 1.3]]], ['delay', 6000, ['pose', 'gautruc', 'cheer', [C - 1, 1]]], ['delay', 12500, ['emit', 'dust', { at: 'maybay', d: [0, 0.05, 0.3] }, { n: 18, area: [0.6, 0.03, 0.5] }]]],
            onDone: [...QUAY(0), ['call', 'dap']] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Mười hai giây, ngắn thật ngắn! Nhưng đó là lần đầu tiên một chiếc máy có động cơ, có người lái, điều khiển được, tự bay lên khỏi mặt đất.',
          focus: { target: [C + 1.1, 1.0, -0.8], yaw: 4, pitch: 7, dist: 5.0, fov: 41 },
          do: [['hide', 'maybay/nguoilai'], ['delay', 420, ['enter', 'orville', [C + 1.0, 0.0], [C + 0.9, 3]]], ['walk', 'doozie', [C - 1.2, 0.05], [C, 1.6], 2.2, 'cheer'], ['walk', 'johnny', [C + 1.85, 0.1], [C + 1.6, 2], 2.2, 'cheer'], ['walk', 'wilbur', [C + 0.3, 0.05], [C + 0.6, 2], 1.3, 'clap'], ['delay', 500, ['pose', 'orville', 'cheer', [C + 0.9, 3]]], ['walk', 'com', [C - 0.5, 0.25], [C + 0.1, 2], 2.2, 'cheer'], ['delay', 900, ['emit', 'confetti', [C + 0.9, 1.8, 0.2], { n: 26, area: [0.8, 0.1, 0.2] }]]] },
        { voice: 'wilbur', speaker: 'Chú Wilbur', text: 'Hôm ấy bọn chú thay nhau bay bốn lần, lần cuối chú bay được năm mươi chín giây! Rồi gió giật lật máy bay, nhưng ai cũng vui lắm.',
          focus: { target: [C + 1.2, 1.0, -0.8], yaw: 4, pitch: 7, dist: 4.9, fov: 41 },
          do: [['hold', 'orville', 'dientin'], ['pose', 'orville', 'holdShow', [C + 0.9, 3]], ['pose', 'wilbur', 'cheer', [C + 0.4, 3], true], ['delay', 3200, ['put', 'maybay', [C + 2.7, 0.12, -1.6], [-24, -8, 5], 700, 0.2]], ['delay', 3300, ['emit', 'dust', [C + 2.6, 0.2, -1.0], { n: 26, area: [0.9, 0.1, 0.4] }]], ['delay', 3400, ['pose', 'johnny', 'gasp', [C + 2.6, 1]]]] },
      ] },
    { id: 's4', title: 'Sửa trang mười lăm cuốn sổ', zone: 'a', light: 'golden', leave: [['stop', 'dust']],
      camera: { target: [A - 0.1, 1.12, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A, 0.92, 0.0], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { com: { x: A - 1.2, z: 0.28, yaw: 35 }, doozie: { x: A + 1.05, z: 0.28, yaw: -35 }, gautruc: { x: A - 0.05, z: 0.32, yaw: 0 }, sao: { x: A + 2.3, y: 1.65, z: 0.1, yaw: -30 } },
      beats: [
        { voice: 'gautruc', speaker: 'Gấu Trúc Mơ Màng', text: 'Tôi tỉnh ngủ hẳn rồi! Chuyến bay đầu tiên đâu có vòng quanh thế giới. Bé giúp tôi xóa hình sai ở trang mười lăm nhé!',
          focus: { target: [A - 0.05, 0.62, 0.52], yaw: 0, pitch: 6, dist: 2.3, fov: 40, up: 0.07 }, do: [['hold', 'gautruc', 'so'], ['pose', 'gautruc', 'holdShow', [A - 0.05, 3]]],
          interactive: { type: 'erase', doneText: '✏️ Trang mười lăm đúng rồi!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Chuẩn luôn! Trang mười lăm giờ ghi: năm 1903, hai anh em chủ tiệm xe đạp bay được mười hai giây, mở đường cho máy bay ngày nay.',
          do: [['hold', 'gautruc', 'so'], ['so', 'dung'], ['pose', 'gautruc', 'holdShow', [A - 0.05, 3]], ['pose', 'doozie', 'clap', [A + 0.7, 3], true]] },
        { voice: 'com', speaker: 'Cốm', text: 'Vậy Cốm cũng bắt đầu bằng một bước nhỏ! Mỗi lần phóng, mình cắm một lá cờ xem bay tới đâu. Bé phóng giúp Cốm ba lần nhé!',
          do: [['hide', 'so'], ['show', 'mbgiay'], ['put', 'mbgiay', TAY, [0, 0, 12], 0], ['walk', 'com', [A - 1.6, 0.2], [A, 0.9], 1.4], ['walk', 'gautruc', [A - 0.55, -0.6], [A, 1.4], 1.7], ['walk', 'doozie', [A + 0.55, -0.6], [A - 0.4, 1.4], 1.7], ['delay', 900, ['pose', 'com', 'pointAt', [A, 0.9], true]]],
          interactive: { type: 'tap', seq: true, hint: '✈️ Chạm máy bay giấy để phóng', focus: { target: [A + 0.2, 0.82, -0.1], yaw: 0, pitch: 9, dist: 4.4, fov: 41 }, settleMs: 1800,
            targets: [{ at: 'mbgiay', size: 96, do: PHONG(-0.15, 1) }, { at: 'mbgiay', size: 96, do: PHONG(0.85, 2) }, { at: 'mbgiay', size: 96, do: PHONG(2.0, 3) }],
            onDone: [['show', 'co1'], ['show', 'co2'], ['show', 'co3'], ['put', 'mbgiay', [A + 2.0, 0.06, 0.62], [0, 0, -4], 0], ['pose', 'com', 'cheer', [A - 1.2, 3]], ['pose', 'gautruc', 'clap', [A, 2]], ['pose', 'doozie', 'cheer', [A + 0.5, 3]]], doneText: '🚩 Mỗi lần xa hơn một chút!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Bé ơi, trả lời hai câu hỏi nhỏ để gấp trang sổ thật đẹp nhé!', do: [['walk', 'gautruc', [A - 0.5, 0.0], [A - 0.4, 5], 1.6, 'cheer'], ['walk', 'doozie', [A + 0.55, 0.0], [A + 0.5, 5], 1.6, 'cheer'], ['pose', 'com', 'cheer', [A - 1.4, 5]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Chuyến bay đầu tiên của anh em Wright kéo dài bao lâu?', options: ['Mười hai giây', 'Mười hai giờ', 'Mười hai ngày'], answer: 0, praise: '🎉 Đúng rồi! Ngắn mà quý lắm!', hint: 'Nhớ lúc cả nhóm đếm to trên bãi cát nhé!' },
            { q: 'Hai cánh quạt máy bay quay được nhờ thứ gì giống xe đạp?', options: ['Cái chuông', 'Dây xích', 'Yên xe'], answer: 1, praise: '🎉 Giỏi lắm! Động cơ kéo dây xích!', hint: 'Nhớ lúc bé quay tay trong tiệm xe đạp nhé!' } ] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Trang mười lăm đã gấp lại ngay ngắn. Hẹn bé ở trang sau, nơi xe cộ chen nhau và có một màu bí mật giữa đỏ với xanh!',
          do: [['pose', 'gautruc', 'cheer', [A - 0.4, 3]], ['pose', 'com', 'clap', [A - 1.4, 3]], ['pose', 'doozie', 'cheer', [A + 0.5, 3]], ['fx', [A - 0.1, 1.4, 0.5]], ['emit', 'confetti', [A - 0.1, 1.8, 0.5], { n: 24, area: [0.8, 0.1, 0.2] }]] },
      ] },
  ],
};
