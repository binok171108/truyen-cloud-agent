// Chương 21 · Sô-cô-la tan chảy trong lòng bàn tay (bơ ca cao chảy khi ấm gần bằng người mình). Nguồn: facts/ch21.md
// Ba khu trên một lối đất: a tiệm sô-cô-la cô Mai cạnh chiếc võng (x -12,5) · b vườn ca cao, sân phơi hạt chú Năm (x 0) · c sân khấu tường bơ ca cao (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const ban = (x, y, z) => ({ at: 'ban', d: [x, y, z] }), thu = (x, y, z) => ({ at: 'banthu', d: [x, y, z] }), san = (x, y, z) => ({ at: 'san', d: [x, y, z] });
const KINH = { target: [A + 2.0, 0.70, -0.6], yaw: 0, pitch: 5, dist: 3.0, fov: 40, up: 0.05 };
const BAN2 = { target: [B - 0.1, 0.78, -1.05], yaw: 0, pitch: 22, dist: 2.0, fov: 40 };
const THU = { target: [B - 0.32, 0.74, -1.0], yaw: 0, pitch: 12, dist: 2.75, fov: 40 };
const TUONG = { target: [C + 0.05, 0.98, -1.4], yaw: 0, pitch: 14, dist: 4.25, fov: 41 };
const ROT = { target: [A - 1.05, 0.80, -1.4], yaw: 0, pitch: 20, dist: 1.85, fov: 40 };
const kep = (x) => Math.max(0, Math.min(1, x)), em = (k) => k * k * (3 - 2 * k), lerp = (a, b, k) => a + (b - a) * k;

// ── bức tường khổng lồ. Một con số q (kéo hoặc khuấy đổi nó) quyết định mọi thứ: 0 tường đứng yên → 1 chảy hết vào bể → 2 khuấy, để mát, xếp lại
const L = 0.95, R = 0.36, PER = 4 * L + 2 * Math.PI * R;
// thứ tự rời tường: [hàng, cột, chỗ trong vòng bể]; hàng trên đi trước, mỗi bạn có một đường bay riêng
const DI = [[3, 1, 2], [3, 2, 3], [3, 0, 1], [2, 2, 4], [2, 1, 0], [2, 0, 11], [1, 2, 7], [1, 0, 10], [1, 1, 8], [0, 2, 5], [0, 1, 6], [0, 0, 9]];   // đã tính trước: không bạn nào chạm bạn nào trên đường đi
const vongBe = (s) => { s = ((s % PER) + PER) % PER; const c = Math.PI * R; if (s < 2 * L) return [-L + s, R, 0]; s -= 2 * L; if (s < c) return [L + R * Math.sin(s / R), R * Math.cos(s / R), s / R]; s -= c; if (s < 2 * L) return [L - s, -R, Math.PI]; s -= 2 * L; return [-L - R * Math.sin(s / R), -R * Math.cos(s / R), Math.PI + s / R]; };
const W = {};
const calls = {
  tuong: ({ world }) => {
    if (W.on) return; W.on = true; let phi = 0, last = performance.now(); const q1 = new pc.Quat(), q2 = new pc.Quat(), q3 = new pc.Quat(), goc = {}; const N = (n) => world.P.node(`tuong/${n}`), co = (n, x, y) => { const s = (n.__rest ||= { p: n.getLocalPosition().clone(), r: n.getLocalRotation().clone(), s: n.getLocalScale().clone() }).s; n.setLocalScale(s.x * x, s.y * y, s.z); };
    const tick = (now) => {
      requestAnimationFrame(tick); const dt = Math.min(0.05, (now - last) / 1000); last = now; const dem = N('dem'), root = world.props.tuong; if (!dem || !root?.enabled) return;
      goc.dem ??= (dem.__rest?.p || dem.getLocalPosition()).x; const q = Math.max(0, Math.min(2, dem.getLocalPosition().x - goc.dem)), t = now / 1000;
      if (q < 0.98) phi = 0; else if (q < 1.02) phi += dt * 0.045; const khuay = kep((q - 1) / 0.5), vg = lerp(phi, Math.ceil(phi) + 1, em(khuay)), m = q <= 1 ? q : 1 - kep((q - 1.5) / 0.5);
      DI.forEach(([h, c, cho], j) => {
        const e = N(`n${j}`); if (!e) return; const u = kep((m - 0.34 - j * 0.048) / 0.1325), le = h % 2 ? 1 : -1, x0 = (c - 1) * 0.5 + le * 0.045, y0 = 0.535 + h * 0.245, z0 = -0.685, rung = q < 1 ? 0.0065 * kep(m / 0.34) * (u > 0 ? 0 : 1) : 0;
        const [xb, zb, g] = vongBe(cho * PER / 12 + vg * PER), a = em(kep(u / 0.28)), b = em(kep((u - 0.14) / 0.56)), d = em(kep((u - 0.72) / 0.28)), noi = u >= 1 ? 0.008 * Math.sin(t * 1.7 + j) : 0;
        const z1 = z0 + 0.21 * a, yb = 0.262 + noi; e.setLocalPosition(lerp(x0, xb, b) + rung * Math.sin(t * 23 + j * 2), lerp(lerp(y0, 0.56, b), yb, d) + rung * Math.cos(t * 19 + j), lerp(z1, zb, b));
        // nằm ngửa trên mặt bơ: mặt cười hướng lên trời, đầu đi trước
        q2.setFromEulerAngles(0, g * 180 / Math.PI + (le > 0 ? 180 : 0), 0).mul(q1.setFromEulerAngles(-90, 0, 0)); e.setLocalRotation(q3.slerp(pc.Quat.IDENTITY, q2, b));
      });
      const tan = em(kep((m - 0.34) / 0.56)), kh = N('khoi'), su = N('suoi'), th = N('thac'), ca = N('canh');
      if (kh) { kh.enabled = tan < 0.985; kh.setLocalPosition(0, 0.40, -0.80); co(kh, 1, Math.max(0.02, 1 - tan)); }
      if (su) su.setLocalPosition(0, lerp(0.10, 0.232, tan), 0);
      if (th) { const k = kep((m - 0.36) / 0.08) * kep((0.97 - m) / 0.08); th.enabled = k > 0.02; th.setLocalPosition(0, 0.408, 0); co(th, Math.max(0.02, k), 1); }
      if (ca) { ca.setLocalPosition(0, 0.27, 0); ca.setLocalEulerAngles(0, -khuay * 1440, 0); }
      const ty = world.P.node('nhietke/thuy'); if (ty) { const T = lerp(0.12, 0.86, m); co(ty, 1, T); }
    }; requestAnimationFrame(tick);
  },
};
const q = (v) => ['move', 'tuong/dem', [v, 0, 0], 0];
const CAO = 0.044;   // mặt sô-cô-la dâng trong khuôn
const deKhuon = (y) => ['move', 'khuon/muc', [0, y, 0], 0];
export const CHAPTER_SCRIPT = {
  n: 21, id: 'bephoahoc-ch21', v: 1, icon: '🍫', title: 'Sô-cô-la tan chảy trong lòng bàn tay',
  lesson: 'Bơ ca cao gặp ấm gần bằng tay mình thì chảy, gặp mát lại cứng. Gói kín, cất nơi mát và khô, đừng cho chó ăn nhé!',
  cast: [['comai', 'Cô Mai Khuôn', 1.13], ['chunam', 'Chú Năm Vườn', 1.15]],
  calls,
  props: {
    thanh: { zone: 'a', at: [A + 0.2, 0.6, 0], scale: 1.25, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.09, 0.2] } }, thanhchay: { zone: 'a', at: [A + 0.2, 0.6, 0], scale: 1.25, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.09, 0.2] } },
    banhcun: { zone: 'a', at: [A - 2.62, 0.012, 0.28], hidden: true }, vong: { zone: 'a', at: 'vong' }, hopkin: { zone: 'a', at: ban(0.72, 0, -0.1), scale: 1.1 },
    khuon: { zone: 'a', at: ban(0, 0, -0.06), scale: 1.25, hidden: true, off: ['dong', 'tran'] }, binh: { zone: 'a', at: ban(-0.62, 0, -0.1), scale: 1.2, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.2, 0.26] } }, thanhmoi: { zone: 'a', at: ban(0, 0, 0.02), scale: 1.2, hidden: true },
    thotke: { zone: 'b', at: thu(0, 0, 0.06), scale: 1.25 }, traicacao: { zone: 'b', at: thu(0, 0.188, 0.06), scale: 1.25 }, chay: { zone: 'b', at: thu(0.98, 0.06, -0.1), rot: [0, 50, 0], scale: 1.2, hold: { socket: 'FRONT', offset: [0.2, 0.35, 0.57], euler: [0, 60, 0] } },
    diaram: { zone: 'b', at: thu(-0.62, 0, 0.04), hidden: true, scale: 1.1 }, dianang: { zone: 'b', at: thu(0.42, 0, 0.04), hidden: true, scale: 1.1 },
    m1: { zone: 'b', model: 'mieng', at: thu(-0.16, 0.002, 0.24), hidden: true, scale: 1.25, off: ['mem'] }, m2: { zone: 'b', model: 'mieng', at: thu(0.86, 0.002, 0.24), hidden: true, scale: 1.25, off: ['mem'] }, m3: { zone: 'b', model: 'miengtay', at: [B - 1.6, 0.6, -0.9], hidden: true, scale: 1.25, off: ['mem'], hold: { socket: 'FRONT', offset: [0, 0.12, 0.2] } },
    tuong: { zone: 'c', at: 'san', scale: 1.15, hidden: true }, nhietke: { zone: 'c', at: san(1.9, 0.07, -0.35), rot: [0, -10, 0], hidden: true },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['duongXi', -15.26, 1.26, 2, 1.11], ['camTuCau', -9.35, 1.28, 28, 1.07], ['chauHoa', -16.92, -1.32, -3, 1.01], ['meo', -10.31, -1.75, 19, 1.02], ['duongXi', -8.53, -0.35, 38, 1.05], ['camTuCau', -7.27, -2.61, 16, 0.97], ['chauHoa', -16.59, -2.24, -24, 1.15], ['duongXi', -3.52, 1.27, -1, 1.16], ['camTuCau', 2.6, 1.23, -30, 1.04], ['chauHoa', -4.83, -1.15, -28, 1.01], ['meo', -3.68, -2.39, -25, 0.92], ['duongXi', 4.07, -2.31, 16, 1], ['camTuCau', -2.11, -2.63, -36, 1.09], ['meo', 4.95, -1.56, -1, 1.15], ['duongXi', 9.99, 1.26, 7, 1.08], ['camTuCau', 15.9, 1.21, -31, 1.1], ['chauHoa', 8.06, -0.97, 10, 1.04], ['meo', 16.61, -0.69, 13, 1.13], ['duongXi', 7.4, -2.63, 37, 1.17], ['chauHoa', 17.57, -2.15, -15, 1.16], ['meo', 17.78, -0.9, -24, 1.14]],
  butterflies: [['Vang', -17.2, 1.1, -0.57, 0.55, 1], ['Hong', -7.4, 0.95, -0.6, 0.55, 1], ['Hong', -4.6, 1.05, -0.4, 0.55, 0.7], ['Vang', 4.2, 1.0, -0.43, 0.55, 0.8], ['Vang', 8.6, 1.0, -0.5, 0.55, 1], ['Xanh', 16.6, 1.0, -0.5, 0.55, 0.8]],
  scenes: [
    { id: 's1', title: 'Thỏi sô-cô-la dính tay', zone: 'a', light: 'morning',
      camera: { target: [A + 1.1, 1.14, -0.6], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [A + 0.2, 0.88, -0.6], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { comai: { x: A - 1.25, z: -2.05, yaw: 5 }, com: { x: A + 0.15, z: -0.35, yaw: 0 }, doozie: { x: A + 3.05, z: -0.45, yaw: -30 }, noi: { x: A + 1.42, z: -0.12, yaw: -10 }, cunbo: { x: A - 1.6, z: 0.1, yaw: 30 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Trên Đảo Nghỉ Ngơi có chiếc võng mắc giữa hai cây dừa. Cô Mai Khuôn tặng Cốm một thỏi sô-cô-la. Cốm nắm thật chặt để dành.',
          do: [['hold', 'com', 'thanh'], ['turn', 'vong/vai', [9, 0, 0], 1400, [-9, 0, 0]], ['delay', 1400, ['turn', 'vong/vai', [-6, 0, 0], 1400, [9, 0, 0]]], ['delay', 2800, ['turn', 'vong/vai', [0, 0, 0], 1400, [-6, 0, 0]]], ['delay', 600, ['pose', 'comai', 'wave', [A - 0.6, 3]]], ['delay', 1300, ['pose', 'com', 'holdShow', [A + 0.2, 3]]], ['delay', 2400, ['pose', 'noi', 'wave', [A + 1, 3]]], ['delay', 2600, ['rattle', 900]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Ơ kìa, lúc nãy còn cứng mà! Tớ nắm có một lúc, sô-cô-la đã mềm nhũn, chảy dính đầy tay rồi!',
          focus: { target: [A + 0.45, 0.72, -0.35], yaw: 0, pitch: 6, dist: 2.7, fov: 40, up: 0.04 },
          do: [['hide', 'thanh'], ['hold', 'com', 'thanhchay'], ['pose', 'com', 'holdShow', [A + 0.25, 3], true], ['emit', 'drops', { at: 'thanhchay', d: [0, -0.1, 0.05] }, { n: 3 }], ['delay', 1400, ['pose', 'noi', 'gasp', [A + 0.7, 1.4]]], ['delay', 1500, ['rattle', 900]]] },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Thơm quá, nhưng Bơ nhớ rồi: sô-cô-la độc với chó. Bơ không liếm, không ngửi sát đâu. Bơ có đĩa bánh cho cún đây nè!',
          focus: { target: [A - 1.35, 0.66, -0.4], yaw: 0, pitch: 6, dist: 3.2, fov: 40, up: 0.05 },
          do: [['show', 'banhcun'], ['walk', 'cunbo', [A - 1.95, 0.12], [A - 1.6, 3], 1.5], ['delay', 800, ['pose', 'cunbo', 'cheer', [A - 1.6, 3], true]], ['emit', 'hearts', 'banhcun', { n: 5 }], ['delay', 900, ['pose', 'comai', 'clap', [A - 1.2, 2]]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tớ biết rồi! Được nắm tay nên sô-cô-la mắc cỡ, mắc cỡ quá thì chảy ra. Để tớ vẽ lên Kính Mờ Bếp cho cả nhà xem!',
          focus: KINH, do: [['face', 'noi', [A + 1.6, 3]], ['delay', 900, ['pose', 'noi', 'pointAt', [A + 1.95, 0.8], true]], ['delay', 1500, ['kinh', 've']], ['pose', 'doozie', 'inspectGlasses', [A + 2.6, 1]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Mắc cỡ thật không ta? Mình thử cho công bằng đi! Sáng nay trời mát, vườn ca cao của chú Năm ở ngay bên kia kìa!',
          focus: { target: [A + 2.7, 0.92, -0.7], yaw: 0, pitch: 6, dist: 4.1, fov: 41, up: 0.03 },
          do: [['walk', 'doozie', [A + 2.95, 0.05], [A + 2.8, 3], 1.5], ['delay', 700, ['pose', 'doozie', 'cheer', [A + 2.8, 3], true]], ['walk', 'noi', [A + 1.35, 0.2], [A + 1.6, 3], 1.5], ['delay', 1300, ['pose', 'noi', 'cheer', [A + 1.6, 3]]], ['delay', 1500, ['rattle', 900]]] },
      ] },
    { id: 's2', title: 'Ba miếng ở vườn ca cao', zone: 'b', light: 'day',
      camera: { target: [B + 0.05, 1.12, -0.6], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [B + 0.1, 0.88, -0.6], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { chunam: { x: B + 0.0, z: -1.85, yaw: 0 }, com: { x: B - 1.55, z: -0.4, yaw: 30 }, cunbo: { x: B - 2.3, z: 0.2, yaw: 35 }, noi: { x: B + 1.55, z: -0.25, yaw: -25 }, doozie: { x: B + 2.5, z: 0.0, yaw: -35 } },
      beats: [
        { voice: 'chunam', speaker: 'Chú Năm Vườn', text: 'Chào các con! Trái ca cao mọc ngay trên thân cây, lạ chưa? Người ta ủ hạt, phơi thật khô, rồi rang, nghiền rất lâu mới thành sô-cô-la.',
          do: [['pose', 'chunam', 'wave', [B + 0.1, 3], true], ['delay', 2600, ['pose', 'chunam', 'pointAt', [B - 1.2, 0.2], true]], ['delay', 900, ['pose', 'com', 'wave', [B - 0.6, 1]]], ['delay', 3000, ['pose', 'com', 'pointAt', [B - 2.4, 0.6]]]] },
        { voice: 'chunam', speaker: 'Chú Năm Vườn', text: 'Bé đếm nhịp cho chú nhé! Chạm ba lần, chú gõ chày ba cái cho vỏ nứt ra. Hạt tươi bên trong chưa ăn được đâu nha!',
          do: [['hold', 'chunam', 'chay'], ['turn', 'chay/chay', [0, 0, -52], 0], ['pose', 'chunam', 'holdShow', [B + 0.1, 3], true], ['face', 'com', [B - 0.6, 1]]],
          interactive: { type: 'tap', hint: '👆 Chạm trái ca cao ba lần', settleMs: 2600, focus: BAN2,
            targets: [{ at: 'traicacao', times: 3, size: 150, each: [['turn', 'chay/chay', [0, 0, -17], 130, [0, 0, -52]], ['delay', 170, ['turn', 'chay/chay', [0, 0, -52], 260, [0, 0, -17]]], ['delay', 130, ['emit', 'star', { at: 'traicacao', d: [0.1, 0.17, 0.05] }, { n: 4 }]], ['delay', 130, ['turn', 'traicacao/duoi', [0, 2, 0], 60]], ['delay', 220, ['turn', 'traicacao/duoi', [0, 0, 0], 90, [0, 2, 0]]]],
              do: [['delay', 1500, ['drop', 'chunam']], ['delay', 1500, ['turn', 'chay/chay', [0, 0, 0], 300, [0, 0, -52]]], ['delay', 1500, ['put', 'chay', thu(0.98, 0.06, -0.1), [0, 50, 0], 420, 0.1]], ['delay', 650, ['move', 'traicacao/nap', [0, 0.16, 0], 380, [0, 0, 0]]], ['delay', 1050, ['move', 'traicacao/nap', [-0.52, 0.14, -0.06], 460, [0, 0.16, 0]]], ['delay', 1050, ['turn', 'traicacao/nap', [70, 0, 0], 460, [0, 0, 0]]], ['delay', 1530, ['move', 'traicacao/nap', [-0.54, -0.058, -0.06], 320, [-0.52, 0.14, -0.06]]], ['delay', 700, ['emit', 'sparkle', 'traicacao', { n: 12 }]], ['delay', 1900, ['turn', 'traicacao/duoi', [26, 0, 0], 450, [0, 0, 0]]], ['delay', 900, ['pose', 'chunam', 'cheer', [B + 0.1, 3]]]] }],
            onDone: [], doneText: '🌰 Ồ, hạt nằm quanh lõi, bọc cơm trắng!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Giờ thử nè! Ba miếng cùng loại, cùng cỡ. Một miếng tớ đặt trên tay. Bé kéo một miếng vào chỗ râm, một miếng ra chỗ nắng nhé!',
          do: [['hide', 'traicacao'], ['hide', 'thotke'], ['hide', 'chay'], ['show', 'diaram'], ['show', 'dianang'], ['show', 'm1'], ['show', 'm2'], ['walk', 'com', [B - 1.62, -1.0], [B - 1.3, 3], 1.7], ['walk', 'cunbo', [B - 2.3, 0.2], [B - 1.7, 3], 1.2], ['delay', 700, ['hold', 'com', 'm3']], ['delay', 800, ['pose', 'com', 'holdShow', [B - 1.35, 3], true]], ['pose', 'chunam', 'clap', [B + 0.1, 3]]],
          interactive: { type: 'drag', hint: '👆 Kéo hai miếng lên hai chiếc đĩa', focus: THU, settleMs: 700, items: [{ prop: 'm1', to: thu(-0.62, 0.012, 0.04), size: 74, goalSize: 96 }, { prop: 'm2', to: thu(0.42, 0.012, 0.04), size: 74, goalSize: 96 }],
            onDone: [['emit', 'sparkle', thu(0.05, 0.1, 0.05), { n: 8 }], ['pose', 'chunam', 'cheer', [B + 0.1, 3]]], doneText: '⚖️ Công bằng rồi: chỉ khác chỗ để!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Mình chờ một lúc xem sao. Bé kéo cho thời gian trôi, nhìn kỹ cả ba miếng nha: miếng nào mềm, miếng nào còn vuông?',
          do: [['put', 'm1', thu(-0.62, 0.012, 0.04), null, 0], ['put', 'm2', thu(0.42, 0.012, 0.04), null, 0], ['hold', 'com', 'm3'], ['pose', 'com', 'holdShow', [B - 1.35, 3]], ['walk', 'doozie', [B + 1.55, -0.95], [B + 1.2, 3], 1.7], ['walk', 'noi', [B + 2.4, -0.2], [B + 1.8, 3], 1.7], ['delay', 900, ['pose', 'doozie', 'wave', [B + 0.9, 3], true]]],
          interactive: { type: 'slider', from: '⏱️', to: '⌛', hint: '👆 Kéo cho thời gian trôi', focus: THU,
            drive: [['size', 'm2/cung', [1.16, 0.34, 1.16], [1, 1, 1]], ['size', 'm2/mem', [1.12, 1, 1.12], [0.55, 0.12, 0.55]], ['size', 'm3/cung', [1.03, 0.62, 1.03], [1, 1, 1]], ['size', 'm3/mem', [1, 1, 1], [0.7, 0.1, 0.7]]],
            steps: [{ at: 0.45, do: [['emit', 'drops', { at: 'm3', d: [0, -0.06, 0.08] }, { n: 3 }], ['pose', 'noi', 'gasp', [B + 1.6, 3]]], hint: '👀 Miếng nào đang xẹp xuống nhỉ?' }],
            onDone: [['emit', 'sparkle', thu(-0.62, 0.12, 0.05), { n: 8 }], ['pose', 'com', 'gasp', [B - 0.9, 3]]], doneText: '😮 Chỗ râm còn vuông, chỗ nắng xẹp lép!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Khoan! Ngoài nắng có ai nắm tay đâu mà miếng đó vẫn chảy? Vậy đâu phải mắc cỡ! Để tớ phóng to xem bên trong có gì nhé!',
          focus: { target: [B - 0.05, 0.90, -0.7], yaw: 0, pitch: 6, dist: 4.7, fov: 41, up: 0.02 },
          do: [['size', 'm2/cung', [1.16, 0.34, 1.16], 0], ['size', 'm2/mem', [1.12, 1, 1.12], 0], ['size', 'm3/cung', [1.03, 0.62, 1.03], 0], ['size', 'm3/mem', 1, 0], ['walk', 'noi', [B + 1.12, 0.08], [B + 1.0, 3], 1.9], ['walk', 'doozie', [B + 2.1, -0.5], [B + 1.6, 3], 1.6], ['delay', 1000, ['pose', 'noi', 'cheer', [B + 1.0, 3], true]], ['delay', 1100, ['rattle', 1200]], ['pose', 'com', 'holdShow', [B - 1.35, 3]], ['pose', 'chunam', 'clap', [B + 0.1, 3]]] },
      ] },
    { id: 's3', title: 'Bức tường bơ ca cao', zone: 'c', light: 'day',
      camera: { target: [C, 1.18, -0.8], yaw: 0, pitch: 7, dist: 6.2, fov: 41 }, close: { target: [C, 1.0, -0.8], yaw: 0, pitch: 7, dist: 4.8, fov: 41 },
      startActors: { noi: { x: C + 0.95, z: 0.42, yaw: 0 }, comai: { x: C + 2.5, z: -0.75, yaw: -25 }, com: { x: C - 2.2, z: -0.55, yaw: 35 }, doozie: { x: C - 3.05, z: -0.2, yaw: 40 }, cunbo: { x: C - 1.55, z: 0.5, yaw: 25 } },
      setup: [['call', 'tuong']],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Hơi nước ơi, phóng to một mẩu sô-cô-la giúp tớ nào. Lốc cốc, lốc cốc, to lên nào!',
          do: [q(0), ['pose', 'noi', 'cheer', [C + 0.9, 3], true], ['rattle', 1100], ['delay', 1100, ['lid', 1, 350]], ['delay', 1200, ['emit', 'steam', 'noi/top', { ms: 2600, rate: 26 }]], ['delay', 1500, ['emit', 'steam', san(0, 0.5, -0.1), { ms: 1700, rate: 30, area: [0.9, 0.3, 0.3] }]],
            ['size', 'tuong', 0.05, 0], ['size', 'nhietke', 0.05, 0], ['hide', 'tuong'], ['hide', 'nhietke'], ['delay', 1900, ['show', 'tuong']], ['delay', 1950, ['size', 'tuong', 1, 1200, 0.05]], ['delay', 2300, ['show', 'nhietke']], ['delay', 2350, ['size', 'nhietke', 1, 900, 0.05]],
            ['delay', 3300, ['fx', san(0, 1.4, 0.2)]], ['delay', 3400, ['pose', 'com', 'gasp', [C - 1.4, 1.5]]], ['delay', 3500, ['pose', 'doozie', 'gasp', [C - 2, 1.8]]], ['delay', 3500, ['pose', 'comai', 'clap', [C + 2, 2]]], ['delay', 4200, ['lid', 0, 500]]] },
        { voice: 'comai', speaker: 'Cô Mai Khuôn', text: 'Đây là bơ ca cao, phần béo trong sô-cô-la. Lúc mát, các bạn nĩa ba răng tí hon này xếp khít hàng, nên thanh sô-cô-la cứng và giòn.',
          focus: TUONG, do: [['walk', 'noi', [C + 3.1, 0.1], [C + 2.4, 3], 2.4], ['walk', 'cunbo', [C - 3.6, 0.35], [C - 2.6, 3], 2.0], ['walk', 'comai', [C + 2.35, -0.6], [C + 1.8, 2.4], 1.6], ['delay', 900, ['pose', 'comai', 'pointAt', [C + 1.4, 1.0], true]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Bé kéo cho ấm dần lên nhé! Nhìn nhiệt kế kìa: hình bàn tay là ấm gần bằng người mình. Xem các bạn nĩa còn đứng yên nổi không!',
          do: [q(0), ['face', 'com', [C - 1.4, 1]], ['delay', 600, ['pose', 'com', 'pointAt', [C - 1.3, 1.2], true]]],
          interactive: { type: 'slider', from: '❄️', to: '✋', hint: '👆 Kéo cho ấm lên từ từ', focus: TUONG, drive: [['move', 'tuong/dem', [1, 0, 0], [0, 0, 0]]],
            steps: [{ at: 0.3, do: [['pose', 'doozie', 'gasp', [C - 1.8, 2]]], hint: '👀 Các bạn nĩa rung rinh rồi!' }, { at: 0.6, do: [['pose', 'comai', 'gasp', [C + 1.6, 2]]], hint: '🌊 Tuột hàng, trượt xuống kìa!' }],
            onDone: [q(1), ['emit', 'sparkle', san(0, 0.5, 0.3), { n: 16, area: [1, 0.1, 0.2] }], ['pose', 'comai', 'clap', [C + 1.8, 3]]], doneText: '🌊 Cả bức tường chảy thành hồ sô-cô-la!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ra vậy! Ấm lên, các bạn nĩa tuột khỏi hàng, trượt qua nhau nên sô-cô-la chảy. Chảy rồi vẫn là sô-cô-la, chỉ đổi từ cứng sang lỏng.',
          focus: { target: [C - 0.85, 0.76, -1.2], yaw: 0, pitch: 15, dist: 4.1, fov: 41, up: 0.02 }, do: [q(1), ['pose', 'com', 'clap', [C - 1.4, 2]], ['delay', 300, ['pose', 'doozie', 'pointAt', [C - 2.2, 1.6], true]]] },
        { voice: 'comai', speaker: 'Cô Mai Khuôn', text: 'Muốn cứng lại đẹp thì cô vừa làm mát từ từ, vừa khuấy đều, để các bạn nĩa xếp lại ngay hàng. Bé xoay tay khuấy giúp cô nhé!',
          do: [q(1), ['pose', 'comai', 'pointAt', [C + 1.4, 1.0], true], ['face', 'com', [C - 1.4, 2]]],
          interactive: { type: 'spin', hint: '👆 Xoay tròn ngón tay để khuấy', at: san(0, 0.45, 0.1), size: 190, turns: 4, focus: TUONG, drive: [['move', 'tuong/dem', [2, 0, 0], [1, 0, 0]]], steps: [{ at: 0.52, hint: '❄️ Mát dần, xếp hàng nào!', do: [['pose', 'comai', 'cheer', [C + 1.8, 3]]] }], helpMs: 4200,
            onDone: [q(2), ['emit', 'sparkle', san(0, 1.0, -0.4), { n: 22, area: [0.8, 0.5, 0.1] }], ['fx', san(0, 1.2, 0)], ['pose', 'com', 'cheer', [C - 1.4, 3]]], doneText: '✨ Xếp khít lại rồi, cứng và bóng!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Hóa ra chẳng ai mắc cỡ cả! Bơ ca cao gặp ấm thì chảy, gặp mát thì đứng lại. Tớ đoán trật lất rồi, về sửa hình thôi!',
          focus: { target: [C - 0.1, 1.0, -0.8], yaw: 0, pitch: 7, dist: 4.7, fov: 41, up: 0.02 }, do: [q(2), ['walk', 'noi', [C + 1.0, 0.45], [C + 0.9, 3], 2.4], ['delay', 1300, ['pose', 'noi', 'cheer', [C + 0.9, 3], true]], ['delay', 900, ['rattle', 1000]], ['pose', 'com', 'clap', [C - 1.6, 3]], ['pose', 'comai', 'clap', [C + 1.8, 3]], ['pose', 'cunbo', 'cheer', [C - 3, 3]]] },
      ] },
    { id: 's4', title: 'Rót một thỏi mới', zone: 'a', light: 'golden',
      camera: { target: [A + 0.55, 1.08, -0.6], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 0.1, 0.86, -0.6], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { comai: { x: A - 1.05, z: -2.05, yaw: 5 }, com: { x: A - 0.2, z: -0.3, yaw: 0 }, doozie: { x: A + 2.85, z: -0.2, yaw: -25 }, noi: { x: A + 1.42, z: -0.12, yaw: 15 }, cunbo: { x: A - 2.7, z: 0.2, yaw: 30 } },
      setup: [['show', 'khuon'], ['show', 'binh']],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ về sửa đây! Bé lau lớp hơi nước giúp tớ, xem trong sô-cô-la thật ra có gì nhé!',
          focus: KINH, do: [['pose', 'noi', 'pointAt', [A + 1.95, 0.8], true], ['face', 'doozie', [A + 2.4, 1.5]]],
          interactive: { type: 'erase', doneText: '🍫 Kính sáng rồi, thấy các bạn nĩa rồi!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Bơ ca cao chảy khi ấm gần bằng người mình. Vậy nên trong chỗ mát sô-cô-la cứng, còn trên tay thì mềm rồi chảy dần.',
          focus: { ...KINH, dist: 2.8 }, do: [['kinh', 'ro'], ['pose', 'doozie', 'pointAt', [A + 2.25, 1.0], true], ['pose', 'noi', 'clap', [A + 1.3, 3]]] },
        { voice: 'comai', speaker: 'Cô Mai Khuôn', text: 'Cô đã làm chảy sô-cô-la bằng nồi nước ấm, giờ chỉ còn âm ấm thôi. Cô nghiêng bình, bé giữ nút. Tới vạch trắng thì buông nhé!',
          do: [['kinh', 'ro'], deKhuon(0.006), ['hide', 'khuon/muc'], ['hold', 'comai', 'binh', { offset: [0, 0.19, 0.5] }], ['pose', 'comai', 'holdShow', [A - 1.05, 3], true], ['walk', 'com', [A - 2.35, -0.55], [A - 1.7, 0.6], 1.6]],
          interactive: { type: 'hold', label: '🍫 Rót', hint: '👇 Giữ để rót, tới vạch trắng thì buông', window: [0.6, 0.82], ms: 4200, focus: ROT,
            drive: [['move', 'khuon/muc', [0, 0.066, 0], [0, 0.006, 0]], ['turn', 'binh/than', [64, 0, 0], [44, 0, 0]]],
            steps: [{ at: 0.02, do: [['hide', 'khuon/tran'], ['show', 'khuon/muc'], ['show', 'khuon/dong']] }, { at: 0.93, do: [['show', 'khuon/tran']] }],
            early: '🙂 Chưa tới vạch trắng. Giữ lâu thêm chút nhé!', earlyDo: [['hide', 'khuon/dong']], late: '😮 Ối, tràn ra ngoài rồi. Cô lau đi, mình rót lại nhé!', lateDo: [['hide', 'khuon/dong'], ['delay', 1800, ['hide', 'khuon/tran']]],
            onDone: [['hide', 'khuon/dong'], ['hide', 'khuon/tran'], ['show', 'khuon/muc'], deKhuon(CAO), ['turn', 'binh/than', [0, 0, 0], 500, [50, 0, 0]], ['emit', 'sparkle', 'khuon', { n: 12 }], ['delay', 900, ['drop', 'comai']], ['delay', 900, ['put', 'binh', ban(-0.62, 0, -0.1), null, 500]], ['delay', 1300, ['pose', 'comai', 'cheer', [A - 1, 3]]]], doneText: '👌 Vừa đúng vạch, phẳng lì!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Chờ cho mát là cứng lại rồi nè! Cô Mai hỏi kỹ rồi, tụi mình không ai dị ứng. Bé chạm hai lần để bẻ thử, nghe tiếng tách nha!',
          do: [['kinh', 'ro'], ['drop', 'comai'], ['hide', 'khuon'], ['hide', 'binh'], ['show', 'thanhmoi'], ['pose', 'comai', 'wave', [A - 1, 3]], ['walk', 'com', [A - 2.35, -0.55], [A - 2.0, 3], 1.6], ['delay', 300, ['pose', 'com', 'pointAt', [A - 1.8, 0.6], true]]],
          interactive: { type: 'tap', hint: '👆 Chạm hai lần để bẻ', settleMs: 1800, focus: ROT, targets: [{ at: { at: 'thanhmoi', d: [0.08, 0.03, 0] }, times: 2, size: 140,
            each: [['turn', 'thanhmoi/phai', [0, 0, 5], 90, [0, 0, 0]], ['delay', 110, ['turn', 'thanhmoi/phai', [0, 0, 0], 120, [0, 0, 5]]]],
            do: [['delay', 260, ['move', 'thanhmoi/phai', [0.055, 0, 0.012], 160, [0, 0, 0]]], ['delay', 260, ['turn', 'thanhmoi/phai', [0, -9, 0], 160, [0, 0, 0]]], ['delay', 260, ['move', 'thanhmoi/trai', [-0.03, 0, 0], 160, [0, 0, 0]]], ['delay', 270, ['emit', 'star', { at: 'thanhmoi', d: [0.08, 0.06, 0.02] }, { n: 8 }]], ['delay', 300, ['pose', 'comai', 'clap', [A - 1, 3]]]] }],
            onDone: [], doneText: '🍫 Tách! Giòn tan, bóng loáng!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Bơ dặn nè: sô-cô-la phải để thật cao, xa tầm chó. Nếu lỡ có bạn cún nào ăn mất, mình làm gì ngay?',
          focus: { target: [A - 1.75, 0.72, -0.6], yaw: 0, pitch: 6, dist: 3.6, fov: 40, up: 0.03 }, do: [['walk', 'noi', [A + 3.7, 0.15], [A + 3.4, 3], 2.4], ['walk', 'cunbo', [A - 1.35, 0.2], [A - 1.4, 3], 1.5], ['delay', 900, ['pose', 'cunbo', 'wave', [A - 1.4, 3], true]], ['pose', 'com', 'inspectGlasses', [A - 1.9, 2]]],
          interactive: { type: 'pick', hint: '🐶 Cún lỡ ăn sô-cô-la thì...', options: ['Báo người lớn gọi bác sĩ thú y', 'Chờ tới mai xem sao'], answer: 0, wrong: '🤔 Chờ lâu là cún mệt đó. Chọn lại nhé!', doneText: '🏥 Đúng rồi, báo người lớn ngay!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Phần còn lại, cô Mai gói kín, cất nơi mát và khô. Bé ơi, trả lời hai câu hỏi nhỏ để nhận Thẻ Bí Kíp sô-cô-la nhé!',
          focus: null, do: [['pose', 'com', 'cheer', [A - 1.6, 4]], ['pose', 'doozie', 'cheer', [A + 2.4, 4]], ['pose', 'noi', 'cheer', [A + 3.4, 4]], ['pose', 'comai', 'wave', [A - 1, 4]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Vì sao sô-cô-la mềm ra trong lòng bàn tay?', options: ['Vì nó mắc cỡ', 'Vì tay có nước', 'Vì tay ấm làm bơ ca cao chảy'], answer: 2, praise: '🎉 Đúng rồi! Gặp ấm là các bạn nĩa trượt đi!', hint: 'Nhớ bức tường chảy ra khi nhiệt kế ấm lên nhé!' },
            { q: 'Cất sô-cô-la ở đâu thì tốt?', options: ['Trên bàn ngoài nắng', 'Nơi mát, khô, gói kín', 'Trong túi quần'], answer: 1, praise: '🎉 Giỏi lắm! Mát thì các bạn nĩa đứng yên!', hint: 'Nhớ miếng trong bóng râm vẫn còn vuông nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Hắt-xì-cốc! Tớ quay đi, che khăn rồi mà chiếc võng vẫn đung đưa như nôi. Hẹn bé chương sau, mình làm đám mây ăn được nhé!',
          focus: { target: [A + 2.6, 0.95, -0.9], yaw: 0, pitch: 6, dist: 4.6, fov: 41, up: 0.02 },
          do: [['walk', 'doozie', [A + 2.8, 0.05], [A + 2.8, 3], 1.5], ['delay', 300, ['sneeze', [A + 4.6, -0.6]]], ['delay', 1300, ['turn', 'vong/vai', [-24, 0, 0], 420, [0, 0, 0]]], ['delay', 2320, ['turn', 'vong/vai', [18, 0, 0], 900, [-24, 0, 0]]], ['delay', 3220, ['turn', 'vong/vai', [-10, 0, 0], 900, [18, 0, 0]]], ['delay', 4120, ['turn', 'vong/vai', [0, 0, 0], 900, [-10, 0, 0]]],
            ['delay', 2000, ['pose', 'doozie', 'gasp', [A + 3, 2]]], ['delay', 3300, ['pose', 'noi', 'cheer', [A + 3.1, 3], true]], ['delay', 3600, ['pose', 'doozie', 'cheer', [A + 2.5, 3]]], ['delay', 3700, ['emit', 'confetti', [A + 2.8, 1.9, 0.1], { n: 26, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
