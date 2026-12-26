// Chương 41 · Triển lãm sáng chế nhí của Cốm (chương cuối). Nguồn: facts/ch41.md; hiện vật và năm lấy theo các chương trước.
// Ba khu trên một lối đi: a cổng Bảo Tàng Đồ Vật (x -12,5) · b gian Quan Sát, gian Thử Nghiệm (x 0) · c gian Ích Lợi, bàn sáng chế của Cốm (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const DOC = globalThis.innerHeight > globalThis.innerWidth;   // màn hình dọc: không hạ máy quay sát đất ở cảnh pháo hoa
const nb = (t) => (globalThis.innerWidth > 640 ? t.replace(/ /g, '\u00a0') : t);
const X = (ch, ten) => `../ch${ch}/models/props/${ten}`;   // hiện vật mượn từ chương khác
const qs = (x, y = 0, z = 0) => ({ at: 'banQS', d: [x, y, z] }), tn = (x, y = 0, z = 0) => ({ at: 'banTN', d: [x, y, z] }), il = (x, y = 0, z = 0) => ({ at: 'banIL', d: [x, y, z] });
const moi = (x, y = 0) => ({ at: 'banMoi', d: [x, y, 0] }), roi = (x, y = 0) => ({ at: 'banRoi', d: [x, y, 0] }), MAY = { at: 'banCom', d: [0, 0, -0.06] }, may = (x, y, z = 0) => ({ at: 'maybi', d: [x, y, z] });

// ── viên bi lăn: máng trên dốc cố định, ống giấy dốc `goc` độ; 'hong' dừng giữa ống, 'duoc' chạm chuông rồi rơi vào khay
const DAU = [-0.585, 0.786], tan = (d) => Math.tan((d * Math.PI) / 180), R = 0.034;
const mang = (x) => 0.752 - (x + 0.66) * tan(9) + R, ong = (x, g) => 0.25 + (x + 0.40) * tan(g) + R;
function diem(kieu, t) {   // t = giây → [x, y] trong máy
  const g = kieu === 'hong' ? 5 : 12, T1 = 1.0, T2 = 1.22, x1 = 0.37, x2 = 0.49;
  if (t < T1) { const k = (t / T1) ** 1.8, x = DAU[0] + (x1 - DAU[0]) * k; return [x, mang(x)]; }
  if (t < T2) { const k = (t - T1) / (T2 - T1), y0 = mang(x1), y1 = ong(x2, g); return [x1 + (x2 - x1) * k, y0 + (y1 - y0) * k * k]; }
  if (kieu === 'hong') { const k = Math.min(1, (t - T2) / 1.5), x = x2 - (x2 - 0.10) * (1 - (1 - k) ** 2.4); return [x, ong(x, g)]; }
  const T3 = T2 + 0.95, T4 = T3 + 0.3; if (t < T3) { const k = ((t - T2) / (T3 - T2)) ** 1.6, x = x2 - (x2 + 0.415) * k; return [x, ong(x, g)]; }
  const k = Math.min(1, (t - T3) / (T4 - T3)), y0 = ong(-0.415, g); return [-0.415 - 0.075 * k, y0 + (0.092 - y0) * k * k + 0.03 * Math.sin(Math.PI * k)];
}
function bi({ world, now, run, later }, kieu) {
  const e = world.props.bi, m = world.pos('maybi'); if (!e || !m) return; const id = (e.__anim = {}), D = kieu === 'hong' ? 2.75 : 2.5; e.enabled = true; let l = null, a = 0;
  const dat = (k) => { if (e.__anim !== id) return; const [x, y] = diem(kieu, k * D); if (l) a += (l[0] - x) / R; l = [x, y]; e.setPosition(m[0] + x, m[1] + y, m[2]); e.setEulerAngles(0, 0, (a * 180) / Math.PI); };
  if (now) { dat(1); return; } dat(0); world.tween(D * 1000, dat);
  if (kieu === 'duoc') later(2180, () => { for (const [t, g] of [[0, 20], [150, -16], [320, 12], [500, -7], [680, 0]]) later(t, () => run(['turn', 'maybi/chuong', [0, 0, g], 150])); run(['emit', 'notes', may(-0.6, 0.35, 0.08), { n: 9 }]); run(['emit', 'sparkle', may(-0.6, 0.25, 0.08), { n: 12 }]); });
}
// ── pháo hoa trên nóc bảo tàng: ba bông nở luân phiên cho tới khi sang câu khác
const TROI = [[-3.0, 4.6, -5.2], [3.1, 4.9, -5.6], [-5.6, 4.9, -6.2], [5.4, 4.4, -5.6], [-2.6, 5.3, -6.0], [2.5, 4.3, -5.0], [0.9, 5.7, -6.4]], MAU = ['#ff6a84', '#5cb8ff', '#ffb83c'];
function phao({ now, run, later }) {
  if (now) return; let i = 0;
  const no = () => {
    const k = i % 3, p = `phao${k + 1}`, q = TROI[i % TROI.length], o = [A + q[0], q[1], q[2]]; i++;
    run(['show', p]); run(['put', p, o, [0, 0, i * 11], 0, 0]); run(['glow', p, 0.55, 0, 0.55, MAU[k]]); run(['size', p, 1.35 + 0.3 * (i % 2), 620, 0.05]); run(['emit', 'star', o, { n: 12, area: [0.35, 0.35, 0.1] }]);
    later(900, () => run(['fade', p, 0, 650])); later(520, no);
  }; no();
}
const TROI_CAO = { target: [A, DOC ? 2.2 : 1.66, -1.2], yaw: 0, pitch: DOC ? 3 : -9, dist: DOC ? 6.2 : 7.7, fov: 41 };
const LAP = [['hide', 'ongroi'], ['hide', 'hopke'], ['hide', 'chuongroi'], ['show', 'maybi/ongB'], ['show', 'maybi/hop'], ['show', 'maybi/chuong'], ['turn', 'maybi/ongB', [0, 0, 5], 0]];
const DOC_XONG = [...LAP, ['turn', 'maybi/ongB', [0, 0, 12], 0], ['move', 'maybi/hop', [-0.5, 0, 0], 0]];
const CAT = (ms) => [['turn', 'bang/trai', [0, 0, -70], ms], ['turn', 'bang/no', [0, 0, -70], ms], ['turn', 'bang/phai', [0, 0, 70], ms], ['size', 'bang/trai', [0.6, 1, 1], ms], ['size', 'bang/no', [0.6, 1, 1], ms], ['size', 'bang/phai', [0.6, 1, 1], ms]];
const VO = (k, ref, them = []) => ({ at: ref.at, size: 92, do: [['show', `vo${k}`], ['size', `vo${k}`, 1, 420, 0.1], ['emit', 'paper', { at: `vo${k}`, d: [0, 0.25, 0.05] }, { n: 9 }], ['emit', 'sparkle', ref.at, { n: 8 }], ...them] });
const KHACH = [['louis', -3.1], ['betty', 1.75], ['ando', 3.0]];   // khách đứng sau bàn trưng bày
export const CHAPTER_SCRIPT = {
  n: 41, id: 'phatminh-ch41', v: 1, icon: '🎀', title: 'Triển lãm sáng chế nhí của Cốm',
  lesson: 'Phát minh lớn bắt đầu từ một điều nhỏ mình để ý thấy. Bé cứ thử, sai thì sửa, và rủ thêm bạn cùng làm nhé!',
  cast: [['louis', 'Louis Braille', 1.0], ['ando', 'Ông Ando', 1.13], ['bagiu', 'Bà giữ lửa', 1.06], ['betty', 'Cô Betty', 1.12]],
  calls: { bi, phao },
  moods: { night: { tint: [0.88, 0.83, 1.0], sun: '#ffdcc8', k: 1.02, ambient: [0.18, 0.16, 0.25], exposure: 1.02, glow: 1, sky: ['#1d2f74', '#2a4490', '#4860b0', '#8a80c8', '#e0a4c0'], cloud: ['#9ca4dc', '#54609c', 0.5] } },
  props: {
    // a · cổng
    bang: { zone: 'a', at: 'bang' }, keo: { zone: 'a', at: { at: 'buc', d: [0.02, 0.02, 0.05] }, rot: [-84, 0, 28] },
    kem: { zone: 'a', at: { at: 'beA', d: [0, -0.02, 0] }, model: X('01', 'quekem'), scale: 1.35 }, kinhco: { zone: 'a', at: { at: 'beB', d: [0, 0.125, 0] }, rot: [0, -12, 0], model: X('10', 'kinhco'), scale: 1.2 },
    bong1: { zone: 'a', at: [A - 1.35, 1.35, -0.3], model: 'bong', hidden: true }, bong2: { zone: 'a', at: [A + 1.35, 1.35, -0.3], model: 'bong', hidden: true },
    sogap: { zone: 'a', at: 'buc', hidden: true, rot: [0, -14, 0], hold: { offset: [0, -0.02, 0.2], euler: [72, 0, 0] } }, phao1: { zone: 'a', at: [A, 4, -5], hidden: true }, phao2: { zone: 'a', at: [A, 4, -5], hidden: true }, phao3: { zone: 'a', at: [A, 4, -5], hidden: true },
    // b · gian Quan Sát và gian Thử Nghiệm
    giay: { zone: 'b', at: qs(-1.2), rot: [0, 62, 0], model: X('02', 'giay_dan'), scale: 1.9, off: ['quaiMo'] }, tau: { zone: 'b', at: qs(0.44, 0.005, -0.12), model: X('27', 'tau500'), scale: 0.15 }, lo: { zone: 'b', at: qs(1.2, 0, -0.08), model: X('13', 'lo'), scale: 0.86, off: ['glassy_sang'] },
    hatke: { zone: 'b', at: moi(1.1), model: X('02', 'hatke'), scale: 3 }, chim: { zone: 'b', at: moi(-0.09), model: X('27', 'chim'), scale: 0.78, off: ['caben'] }, keochay: { zone: 'b', at: moi(-1.14, 0.118), model: X('13', 'keochay'), scale: 0.98 },
    ogiay: { zone: 'b', at: { at: 'beO', d: [0, 0.1, 0.02] }, model: X('11', 'ogiay'), scale: 0.68 }, kinhhv: { zone: 'b', at: 'beHV', model: X('08', 'kinhhv'), scale: 1.05 },
    bongden: { zone: 'b', at: tn(-1.23), model: X('14', 'bongthu'), scale: 0.95, off: ['glassy_quang', 'nut'] }, thap: { zone: 'b', at: tn(-0.09, 0, -0.06), model: X('21', 'thapchac'), scale: 0.78 }, goimi: { zone: 'b', at: tn(1.17, 0.125, -0.04), rot: [-8, 0, 0], model: X('24', 'goimi'), scale: 1.7 },
    maybay: { zone: 'b', at: 'treoMB', rot: [0, -32, 5], model: X('15', 'maybay'), scale: 0.36, off: ['nguoilai'] }, kinhgali: { zone: 'b', at: 'beKT', model: X('18', 'kinhgali'), scale: 0.84 }, maytinh: { zone: 'b', at: { at: 'beMT', d: [0, 0, -0.03] }, model: X('38', 'maytinh'), scale: 0.84 },
    vo1: { zone: 'b', at: tn(-0.86, 0, 0.1), model: 'dongvo', hidden: true }, vo2: { zone: 'b', at: tn(0.27, 0, 0.1), rot: [0, 140, 0], model: 'dongvo', hidden: true }, vo3: { zone: 'b', at: tn(0.78, 0, 0.12), rot: [0, 40, 0], model: 'dongvo', hidden: true }, vo4: { zone: 'b', at: tn(0.45, -0.47, 0.5), rot: [0, 200, 0], model: 'dongvo', scale: 1.15, hidden: true },
    // c · gian Ích Lợi, bảng bí kíp, bàn sáng chế
    sachnoi: { zone: 'c', at: il(-0.97, 0.04, 0.02), rot: [24, 0, 0], model: X('09', 'sachnoi'), scale: 0.92, hold: { offset: [0, -0.03, 0.22], euler: [42, 0, 0] } }, hopbang: { zone: 'c', at: il(-0.07), model: X('17', 'hopbang'), scale: 1.7 }, hopsua: { zone: 'c', at: il(0.63), rot: [0, -14, 0], model: X('23', 'hopsua'), scale: 1.5 }, dtban: { zone: 'c', at: il(1.29), rot: [0, -10, 0], model: X('37', 'dtban'), scale: 1.2 },
    dentoy: { zone: 'c', at: 'beDen', model: X('16', 'dentoy'), scale: 0.76 }, thobong: { zone: 'c', at: 'beTho', model: X('34', 'thobong'), scale: 1.1 }, laban: { zone: 'c', at: { at: 'beLB', d: [0, 0.1, 0.02] }, rot: [48, 0, 0], model: X('32', 'laban'), scale: 1.05 }, pinxoay: { zone: 'c', at: 'sanpin', rot: [0, 18, 0], model: X('29', 'pinxoay'), scale: 1.0 }, xechay: { zone: 'c', at: { at: 'banhxe', d: [0, 0.09, 0] }, model: X('36', 'xechay'), scale: 1.05 },
    bikip: { zone: 'c', at: 'bikip' }, maybi: { zone: 'c', at: MAY, off: ['ongB', 'hop', 'chuong'] }, bi: { zone: 'c', at: { at: 'banCom', d: [DAU[0], DAU[1], -0.06] } },
    ongroi: { zone: 'c', at: roi(-0.02, 0.014) }, hopke: { zone: 'c', at: roi(0.76) }, chuongroi: { zone: 'c', at: roi(-0.76, 0.066) },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['tulip', -16.02, 1.25, 13, 1.09], ['camTuCau', -8.78, 1.31, -38, 1.02], ['tho', -8.42, -0.46, -15, 0.99], ['binhTuoi', -16, -0.42, 24, 1.14], ['meo', -9.52, -0.41, -12, 0.94], ['chauHoa', -7.14, -0.49, 12, 1.04], ['tulip', -3.32, 1.32, -8, 1.11], ['camTuCau', 3.11, 1.4, 5, 1.14], ['tulip', 9.46, 1.29, -1, 1], ['camTuCau', 15.99, 1.39, -9, 1.14], ['chauHoa', 14.66, -2.68, 23, 0.92], ['tho', 13.71, -2.7, 7, 0.95], ['binhTuoi', 16.12, -2.77, 26, 0.96], ['meo', 17.9, -2.76, -28, 0.99]],
  butterflies: [['Vang', -16.2, 1.15, -0.4, 0.5, 0.7], ['Hong', -8.9, 1.2, -0.4, 0.5, 0.8], ['Vang', 7.4, 1.2, -0.4, 0.5, 1], ['Xanh', 18.6, 1.3, -0.5, 0.5, 0.7]],
  scenes: [
    { id: 's1', title: 'Dải băng đỏ trước cổng', zone: 'a', light: 'morning',
      camera: { target: [A, 1.42, -0.8], yaw: 0, pitch: 6, dist: 7.3, fov: 41 }, close: { target: [A, 0.95, -0.4], yaw: 0, pitch: 6, dist: 4.7, fov: 41 },
      startActors: { com: { x: A - 0.5, z: 0.0, yaw: 12 }, doozie: { x: A + 0.38, z: -0.02, yaw: -15 }, gautruc: { x: A + 1.2, z: 0.15, yaw: -25 }, sao: { x: A + 2.3, y: 1.7, z: 0.1, yaw: -30 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Sáng nay, Bảo Tàng Đồ Vật treo đầy bóng bay. Trước cửa căng một dải băng đỏ, còn Cốm thì cứ tủm tỉm giấu một điều bất ngờ.',
          do: [['emit', 'drops', 'voiphun', { loop: true, rate: 9, area: [0.05, 0.02, 0.05] }], ['delay', 900, ['pose', 'com', 'wave', [A - 0.2, 3]]], ['delay', 1500, ['pose', 'doozie', 'gasp', [A + 0.2, 3]]], ['delay', 1900, ['pose', 'gautruc', 'wave', [A + 1.1, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Đây là triển lãm sáng chế nhí của Cốm! Đồ vật trong bốn mươi trang sổ đều được mời tới đây, có cả một món Cốm tự làm nữa!',
          do: [['pose', 'com', 'cheer', [A - 0.3, 3], true], ['pose', 'doozie', 'clap', [A + 0.1, 2.4]], ['delay', 1200, ['emit', 'sparkle', [A - 0.5, 1.1, 0.1], { n: 10 }]]] },
        { voice: 'gautruc', speaker: 'Gấu Trúc Mơ Màng', text: 'Bốn mươi trang sổ tôi đã sửa đúng cả rồi! Còn trang cuối... Oáp... ghi là: mỗi phát minh do một người giỏi nghĩ ra trong đúng một đêm!',
          do: [['walk', 'gautruc', [A + 0.3, 0.12], [A + 0.3, 3], 1.7], ['delay', 900, ['hold', 'gautruc', 'so']], ['delay', 1000, ['pose', 'gautruc', 'holdShow', [A + 0.3, 3], true]], ['walk', 'doozie', [A + 1.2, 0.0], [A + 0.6, 2], 1.4], ['walk', 'com', [A - 0.62, 0.0], [A - 0.1, 2.2], 1.3]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Một người? Một đêm thôi á? Mình nhớ ông Ando thử mì suốt cả năm trời cơ mà! Hay là vào trong xem từng món cho chắc nhé!',
          do: [['hold', 'gautruc', 'so'], ['pose', 'doozie', 'gasp', [A + 0.9, 3], true], ['delay', 1500, ['pose', 'doozie', 'pointAt', [A + 0.75, 2.4], true]], ['pose', 'com', 'idle', [A + 0.2, 2]]] },
        { voice: 'sao', speaker: 'Sao Ước', text: 'Lấp lánh! Sao Ước còn mời những người bạn trong trang sổ tới dự nữa đấy. Bé vuốt lên chiếc kéo to để cắt băng khánh thành nhé!',
          do: [['fly', 'sao', [A - 0.05, 1.5, -0.1], [A, 3]], ['drop', 'gautruc'], ['hide', 'so'], ['walk', 'com', [A - 1.42, 0.05], [A - 0.4, 0.3], 1.8, 'pointAt'], ['walk', 'doozie', [A + 1.42, 0.0], [A + 0.4, 0.3], 1.6, 'clap'], ['walk', 'gautruc', [A + 2.95, 0.3], [A + 0.8, 1.4], 2.4, 'clap'], ['delay', 700, ['put', 'keo', { at: 'bang', d: [0, -0.14, 0.07] }, [0, 0, 0], 900, 0.2]]],
          interactive: { type: 'swipe', at: { at: 'bang', d: [0, -0.02, 0.06] }, size: 176, need: 900, hint: nb('✂️ Vuốt kéo để cắt băng đỏ'), settleMs: 900, focus: { target: [A, 0.72, -0.4], yaw: 0, pitch: 5, dist: 3.0, fov: 40 },
            drive: [['turn', 'keo/lA', [0, 0, 0], [0, 0, -17]], ['turn', 'keo/lB', [0, 0, 0], [0, 0, 17]]], during: [['emit', 'sparkle', { at: 'bang', d: [0, 0, 0.1] }, { n: 3 }]], duringMs: 420,
            onDone: [['put', 'keo', { at: 'bang', d: [0, -0.14, 0.07] }, [0, 0, 0], 0], ...CAT(620), ['delay', 700, ['put', 'keo', { at: 'buc', d: [0.02, 0.02, 0.05] }, [-84, 0, 28], 900, 0.3]], ['emit', 'confetti', [A, 1.5, -0.2], { n: 46, area: [0.9, 0.15, 0.2] }], ['fx', [A, 1.0, -0.2]], ['focus', { target: [A, 1.15, -0.6], yaw: 0, pitch: 6, dist: 5.4, fov: 41 }],
              ...[['bagiu', -0.9], ['louis', -0.3], ['ando', 0.32], ['betty', 0.92]].flatMap(([id, x], k) => [['delay', 700 + k * 260, ['enter', id, [A + x, -1.5], [A + x * 0.6, 3]]], ['delay', 720 + k * 260, ['emit', 'star', [A + x, 0.9, -1.3], { n: 10 }]], ['delay', 1300 + k * 260, ['pose', id, k % 2 ? 'cheer' : 'wave', [A + x * 0.6, 3]]]]),
              ['show', 'bong1'], ['put', 'bong1', [A - 2.6, 6.2, -2.0], [0, 40, 0], 5200, 0], ['show', 'bong2'], ['put', 'bong2', [A + 2.7, 6.0, -2.2], [0, -40, 0], 5600, 0], ['pose', 'com', 'cheer', [A - 0.9, 3]], ['pose', 'doozie', 'cheer', [A + 0.9, 3]], ['walk', 'gautruc', [A + 2.15, 0.2], [A + 1.6, 3], 1.6, 'cheer']],
            doneText: '🎉 Mời cả nhà vào xem!' } },
      ] },
    { id: 's2', title: 'Nhìn thật kỹ, thử thật nhiều', zone: 'b', light: 'day',
      camera: { target: [B, 1.25, -1.0], yaw: 0, pitch: 6, dist: 7.2, fov: 41 }, close: { target: [B, 0.95, -0.9], yaw: 0, pitch: 6, dist: 4.8, fov: 41 },
      startActors: { com: { x: B - 0.62, z: -0.2, yaw: -10 }, doozie: { x: B + 0.5, z: -0.15, yaw: 10 }, gautruc: { x: B + 4.45, z: -0.05, yaw: -25 }, sao: { x: B - 3.4, y: 1.45, z: -0.5, yaw: 20 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Gian đầu tiên tên là Quan Sát. Dưới mỗi món đồ còn thiếu một manh mối: điều nho nhỏ mà ngày xưa có người đã để ý thấy.',
          do: [...KHACH.flatMap(([id, x], k) => [['enter', id, [B + x, -2.1], [B + x, 3]], ['emit', 'star', [B + x, 0.9, -1.9], { n: 9, color: 0 }]]), ['pose', 'com', 'pointAt', [B - 1.8, 1.0]], ['delay', 1300, ['pose', 'doozie', 'gasp', [B + 0.3, 3]]], ['delay', 1700, ['pose', 'gautruc', 'wave', [B + 3.8, 3]]], ['delay', 1900, ['pose', 'ando', 'wave', [B + 2.8, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Hạt ké bám chặt, thanh kẹo chảy mềm, chú chim có cái mỏ dài. Bé đặt mỗi manh mối cạnh món đồ mà nó đã gợi ý ra nhé!',
          do: [['pose', 'com', 'pointAt', [B - 1.6, 0.6], true], ['walk', 'com', [B - 1.12, -0.5], [B - 2.0, 0.8], 1.3, 'pointAt'], ['fly', 'sao', [B - 4.0, 1.5, -0.6], [B - 3, 2]]],
          interactive: { type: 'drag', hint: nb('🔎 Kéo manh mối về đúng món đồ'), settleMs: 900, focus: { target: [B - (DOC ? 2.65 : 2.45), 0.62, -1.35], yaw: 0, pitch: 8, dist: DOC ? 3.5 : 2.75, fov: 40 },
            items: [{ prop: 'hatke', to: qs(-0.83, 0, 0.12), rot: [0, 30, 0], size: 82, goalSize: 72, grab: [0, 0.08, 0], do: [['emit', 'sparkle', 'giay', { n: 12 }]] },
              { prop: 'keochay', to: qs(0.83, 0.118, 0.12), rot: [0, 8, 0], size: 86, goalSize: 76, do: [['show', 'lo/glassy_sang'], ['emit', 'sparkle', 'lo', { n: 12 }]] },
              { prop: 'chim', to: qs(0.2, 0, 0.14), rot: [0, 0, 0], size: 86, goalSize: 76, grab: [0, 0.1, 0], do: [['emit', 'sparkle', { at: 'chim', d: [0.1, 0.2, 0.05] }, { n: 12 }]] }],
            onDone: [['show', 'lo/glassy_sang'], ['put', 'hatke', qs(-0.83, 0, 0.12), [0, 30, 0], 0], ['put', 'keochay', qs(0.83, 0.118, 0.12), [0, 8, 0], 0], ['put', 'chim', qs(0.2, 0, 0.14), [0, 0, 0], 0], ['pose', 'com', 'cheer', [B - 1, 3]], ['pose', 'louis', 'clap', [B - 3, 3]], ['pose', 'gautruc', 'cheer', [B + 4, 3]]], doneText: '👀 Để ý một chút là thấy điều hay!' } },
        { voice: 'ando', speaker: 'Ông Ando', text: 'Còn đây là gian Thử Nghiệm! Mì của ông hỏng nhiều mẻ lắm. Bé chạm vào từng món, xem người ta đã vo bao nhiêu tờ giấy nháp nhé!',
          do: [['show', 'vo3'], ['pose', 'ando', 'pointAt', [B + 3.4, 0.4], true], ['walk', 'doozie', [B - 0.2, -0.1], [B + 1.6, 0.8], 1.3], ['walk', 'com', [B - 1.0, -0.1], [B + 1.0, 1.0], 1.3], ['walk', 'gautruc', [B + 5.0, 0.0], [B + 3.4, 1.0], 1.4], ['fly', 'sao', [B + 4.3, 1.55, -0.7], [B + 3, 2]]],
          interactive: { type: 'tap', hint: nb('👆 Chạm đèn, máy bay, tháp gạch'), settleMs: 1000, focus: { target: [B + 2.45, 1.04, -1.4], yaw: 0, pitch: 6, dist: 3.4, fov: 40 },
            targets: [VO(1, { at: { at: 'bongden', d: [0, 0.22, 0] } }, [['show', 'bongden/glassy_quang'], ['glow', 'bongden/soi', 1, 400]]), VO(4, { at: { at: 'maybay', d: [0, 0.14, 0] } }, [['turn', 'maybay', [0, 0, 9], 300], ['delay', 320, ['turn', 'maybay', [0, 0, -5], 400, [0, 0, 9]]], ['delay', 740, ['turn', 'maybay', [0, 0, 0], 400, [0, 0, -5]]], ['spin', 'maybay/cq0', 'x', 500, 2500], ['spin', 'maybay/cq1', 'x', -500, 2500]]), VO(2, { at: { at: 'thap', d: [0, 0.24, 0] } })],
            onDone: [['show', 'vo1'], ['show', 'vo2'], ['show', 'vo4'], ['show', 'bongden/glassy_quang'], ['pose', 'ando', 'cheer', [B + 2.8, 3]], ['pose', 'betty', 'clap', [B + 1.9, 3]], ['pose', 'doozie', 'cheer', [B + 0.9, 3]], ['pose', 'gautruc', 'gasp', [B + 4, 3]]], doneText: '📄 Phải thử nhiều lần mới được!' } },
        { voice: 'betty', speaker: 'Cô Betty', text: 'Máy tính của tụi cô có sáu người cùng lập trình, sai thì dò lại từng sợi dây. Chiếc kính kia, ông Lipperhey làm rồi, ông Galileo lại làm cho rõ hơn!',
          focus: { target: [B + 2.4, 0.86, -1.5], yaw: 0, pitch: 5, dist: 4.5, fov: 40 },
          do: [['show', 'vo1'], ['show', 'vo2'], ['show', 'vo3'], ['show', 'vo4'], ['pose', 'betty', 'cheer', [B + 1.8, 3], true], ['delay', 2600, ['pose', 'betty', 'pointAt', [B + 3.0, 0.4], true]], ['pose', 'ando', 'clap', [B + 2.6, 3]], ['walk', 'doozie', [B + 0.42, -0.5], [B + 1.2, 2.0], 1.4, 'gasp'], ['walk', 'gautruc', [B + 4.5, -0.5], [B + 3.6, 2.0], 1.4, 'gasp']] },
      ] },
    { id: 's3', title: 'Chiếc máy leng keng', zone: 'c', light: 'golden', leave: [['walk', 'betty', [B - 1.5, -0.35], [B, 1.5], 2.6, 'wave']],   // out from behind the table first, so that Mr Ando gets by
      camera: { target: [C + 0.35, 1.25, -1.0], yaw: 0, pitch: 6, dist: 7.5, fov: 41 }, close: { target: [C, 0.95, -0.9], yaw: 0, pitch: 6, dist: 4.8, fov: 41 },
      startActors: { louis: { x: C - 3.35, z: -0.3, yaw: 5 }, doozie: { x: C - 2.35, z: -0.05, yaw: -25 }, ando: { x: C - 1.25, z: -0.3, yaw: -10 }, com: { x: C + 1.72, z: -0.06, yaw: -20 }, bagiu: { x: C + 5.33, z: -0.06, yaw: -25 }, gautruc: { x: C + 4.55, z: -0.02, yaw: -15 }, sao: { x: C - 0.5, y: 1.75, z: -0.2, yaw: 10 } },
      beats: [
        { voice: 'louis', speaker: 'Louis Braille', text: 'Gian cuối tên là Ích Lợi! Chỉ sáu chấm nhỏ thôi mà bao nhiêu bạn không nhìn thấy cũng đọc được sách. Mình vui lắm!',
          do: [['hold', 'louis', 'sachnoi'], ['pose', 'louis', 'holdShow', [C - 3.1, 3], true], ['pose', 'doozie', 'clap', [C - 2.7, 2.4]], ['delay', 1200, ['pose', 'ando', 'wave', [C - 1.1, 3]]], ['delay', 2000, ['pose', 'bagiu', 'wave', [C + 4.8, 3]]], ['delay', 1800, ['emit', 'hearts', [C - 3.35, 1.15, -0.1], { n: 7 }]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Còn đây là bí kíp ba bước của riêng Cốm: quan sát, thử và sửa lại, làm điều có ích. Mũi tên đỏ nghĩa là chưa được thì quay lại nhé!',
          focus: { target: [C + 0.85, 0.92, -1.0], yaw: 0, pitch: 5, dist: 3.7, fov: 40 },
          do: [['walk', 'com', [C + 1.9, -0.2], [C + 1.4, 1.6], 1.3], ['delay', 500, ['pose', 'com', 'pointAt', [C + 1.1, 1.0], true]], ['walk', 'ando', [C - 0.42, -0.62], [C + 0.4, 1.2], 1.5], ...[1, 2, 3].flatMap((k) => [['delay', 900 + k * 900, ['size', `bikip/b${k}`, 1.16, 260]], ['delay', 1180 + k * 900, ['size', `bikip/b${k}`, 1, 260, 1.16]], ['delay', 900 + k * 900, ['emit', 'sparkle', `bikip/b${k}`, { n: 6 }]]]), ['delay', 4600, ['glow', 'bikip/lai', 0.7, 400, 0, '#ff8a6c']], ['delay', 5300, ['glow', 'bikip/lai', 0, 500, 0.7, '#ff8a6c']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Cốm để ý thấy khách tới gõ cửa mà Gấu Trúc ngủ gật nên chẳng nghe. Bé lắp ống giấy, hộp sữa rỗng và cái chuông cũ giúp Cốm nhé!',
          do: [['walk', 'com', [C + 2.1, -0.14], [C + 3.0, 1.2], 1.5, 'pointAt'], ['walk', 'gautruc', [C + 5.8, 0.05], [C + 5.0, 3], 1.2], ['walk', 'bagiu', [C + 6.0, -0.2], [C + 4.6, 1.6], 1.2]],
          interactive: { type: 'drag', hint: nb('🧩 Kéo từng mảnh lắp vào máy'), settleMs: 900, focus: { target: [C + 3.42, 0.71, -1.2], yaw: 0, pitch: 6, dist: 2.95, fov: 40 },
            items: [{ prop: 'ongroi', to: may(0.098, 0.294), rot: [0, 0, 5], size: 92, goalSize: 82, do: [['hide', 'ongroi'], ['show', 'maybi/ongB'], ['turn', 'maybi/ongB', [0, 0, 5], 0], ['emit', 'sparkle', may(0.1, 0.32, 0.08), { n: 9 }]] },
              { prop: 'hopke', to: may(0.46, 0.034), rot: [0, 0, 0], size: 84, goalSize: 72, grab: [0, 0.14, 0], do: [['hide', 'hopke'], ['show', 'maybi/hop'], ['emit', 'sparkle', may(0.46, 0.2, 0.08), { n: 9 }]] },
              { prop: 'chuongroi', to: may(-0.6, 0.225), rot: [0, 0, 0], size: 84, goalSize: 72, do: [['hide', 'chuongroi'], ['show', 'maybi/chuong'], ['emit', 'sparkle', may(-0.6, 0.25, 0.08), { n: 9 }]] }],
            onDone: [...LAP, ['pose', 'com', 'cheer', [C + 2.6, 3]], ['call', 'bi', 'hong'], ['delay', 2800, ['pose', 'com', 'gasp', [C + 2.8, 2]]], ['delay', 2800, ['pose', 'bagiu', 'gasp', [C + 4.8, 3]]]], doneText: '😮 Ơ, viên bi dừng giữa chừng!' } },
        { voice: 'bagiu', speaker: 'Bà giữ lửa', text: 'Chưa kêu thì mình sửa! Lửa của bà ngày xưa cũng tắt hoài đấy. Bé chỉ đổi một thứ thôi: đẩy hộp sữa vào cho ống dốc hơn nhé!',
          do: [...LAP, ['put', 'bi', may(DAU[0], DAU[1]), [0, 0, 0], 700, 0.25], ['walk', 'bagiu', [C + 4.62, -0.12], [C + 4.2, 1.4], 1.6], ['delay', 700, ['pose', 'bagiu', 'pointAt', [C + 4.0, 0.8], true]], ['walk', 'com', [C + 2.1, -0.14], [C + 3.0, 1.4], 1.2]],
          interactive: { type: 'slider', from: '🥛', to: '🔔', hint: nb('🥛 Kéo hộp sữa cho ống dốc lên'), focus: { target: [C + 3.36, 0.82, -1.2], yaw: 0, pitch: 6, dist: 3.25, fov: 40 },
            drive: [['turn', 'maybi/ongB', [0, 0, 12], [0, 0, 5]], ['move', 'maybi/hop', [-0.5, 0, 0], [0, 0, 0]]], steps: [{ at: 0.5, do: [], hint: nb('📐 Dốc hơn rồi, kéo thêm nữa nhé!') }],
            onDone: [...DOC_XONG, ['call', 'bi', 'duoc'], ['delay', 2250, ['pose', 'gautruc', 'gasp', [C + 5.0, 3]]], ['delay', 2300, ['pose', 'com', 'cheer', [C + 2.6, 3]]], ['delay', 2400, ['pose', 'bagiu', 'clap', [C + 4.6, 3]]], ['delay', 2500, ['emit', 'confetti', [C + 3.4, 1.6, -0.6], { n: 22, area: [0.6, 0.1, 0.2] }]]], doneText: '🔔 Leng keng! Máy chạy rồi!' } },
        { voice: 'gautruc', speaker: 'Gấu Trúc Mơ Màng', text: 'Leng keng một cái là tôi tỉnh như sáo! Từ nay khách kéo sợi dây này, tôi nghe thấy ngay, chạy ra mở cửa liền. Cảm ơn Cốm với bé nhé!',
          focus: { target: [C + 3.15, 0.92, -0.7], yaw: 0, pitch: 6, dist: 4.5, fov: 40 },
          do: [...DOC_XONG, ['drop', 'louis'], ['reset', 'sachnoi'], ['walk', 'gautruc', [C + 4.35, 0.08], [C + 4.0, 3], 1.7, 'cheer'], ['walk', 'bagiu', [C + 5.2, -0.1], [C + 4.6, 3], 1.4, 'clap'], ['walk', 'louis', [C + 2.12, -0.3], [C + 2.7, 1.2], 5.2, 'reachTouch'], ['walk', 'com', [C + 1.38, 0.12], [C + 1.8, 3], 1.5, 'cheer'], ['walk', 'doozie', [C + 0.62, 0.0], [C + 1.0, 3], 3.2, 'cheer'], ['delay', 2100, ['move', 'maybi/day', [0, -0.07, 0], 220]], ['delay', 2400, ['move', 'maybi/day', [0, 0, 0], 260, [0, -0.07, 0]]], ['delay', 2300, ['put', 'bi', may(DAU[0], DAU[1]), [0, 0, 0], 0]], ['delay', 2320, ['call', 'bi', 'duoc']]] },
      ] },
    { id: 's4', title: 'Trang cuối cùng', zone: 'a', light: 'dusk', travelMs: 5800,
      camera: { target: [A, 1.35, -0.7], yaw: 0, pitch: 6, dist: 6.9, fov: 41 }, close: { target: [A, 0.95, -0.4], yaw: 0, pitch: 6, dist: 4.7, fov: 41 },
      startActors: { gautruc: { x: A, z: 0.2, yaw: 0 }, com: { x: A - 1.0, z: 0.0, yaw: 20 }, doozie: { x: A + 1.0, z: 0.0, yaw: -20 }, bagiu: { x: A - 0.62, z: -1.42, yaw: 5 }, louis: { x: A - 2.12, z: -0.05, yaw: 15 }, ando: { x: A + 0.62, z: -1.42, yaw: -5 }, betty: { x: A + 1.64, z: 0.1, yaw: -12 }, sao: { x: A + 2.2, y: 1.7, z: 0.1, yaw: -30 } },
      setup: [['hide', 'bang'], ['hide', 'keo'], ['hide', 'sogap']],
      beats: [
        { voice: 'gautruc', speaker: 'Gấu Trúc Mơ Màng', text: 'Giờ tôi hiểu rồi! Chẳng ai nằm ngủ một đêm mà ra ngay phát minh cả. Bé tẩy giúp tôi hình sai cuối cùng trong cuốn sổ nhé!',
          focus: { target: [A, 0.62, 0.4], yaw: 0, pitch: 6, dist: 2.3, fov: 40, up: 0.07 }, do: [['hold', 'gautruc', 'so'], ['pose', 'gautruc', 'holdShow', [A, 3]]],
          interactive: { type: 'erase', doneText: '✏️ Trang cuối cùng đúng rồi!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Chuẩn luôn! Trang cuối giờ ghi: hầu hết phát minh là nhờ rất nhiều người, người này nối tiếp người kia, thử rồi sửa bao nhiêu lần.', focus: { target: [A, 0.82, -0.3], yaw: 0, pitch: 6, dist: 4.3, fov: 40 },
          do: [['hold', 'gautruc', 'so'], ['so', 'dung'], ['pose', 'gautruc', 'holdShow', [A, 3]], ['walk', 'doozie', [A + 0.78, 0.02], [A + 0.6, 3], 1.3, 'cheer'], ['pose', 'com', 'clap', [A - 0.6, 3]], ['delay', 1400, ['pose', 'ando', 'wave', [A + 0.3, 3]]], ['delay', 1600, ['pose', 'betty', 'wave', [A + 0.8, 3]]], ['delay', 1800, ['pose', 'bagiu', 'wave', [A - 0.8, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Thế nếu một ngày bé nảy ra một ý tưởng của riêng mình, bé sẽ làm gì với nó nào?',
          do: [['hide', 'so'], ['pose', 'gautruc', 'idle', [A - 0.2, 3]], ['walk', 'com', [A - 0.72, 0.08], [A - 0.6, 3], 1.2], ['delay', 500, ['pose', 'com', 'wave', [A - 0.6, 3], true]]],
          interactive: { type: 'pick', hint: '💡 Bé sẽ...', options: ['Giấu đi vì sợ sai', 'Vẽ ra, thử, rồi sửa dần'], answer: 1, wrong: '🌱 Giấu đi thì tiếc lắm! Sai cũng không sao, chọn lại nhé!', doneText: '💛 Ý tưởng nào cũng đáng thử!', doneSay: 'Hay quá! Bé cứ vẽ ra, làm thử, chưa được thì sửa. Cần dao kéo hay đồ nóng thì nhờ người lớn giúp nhé.',
            onDone: [['pose', 'com', 'cheer', [A - 0.6, 3]], ['pose', 'gautruc', 'cheer', [A, 3]], ['pose', 'doozie', 'clap', [A + 0.6, 3]], ['emit', 'hearts', [A - 0.2, 1.1, 0.2], { n: 10, area: [0.6, 0.1, 0.1] }]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Bé ơi, trả lời hai câu hỏi cuối cùng để khép cuốn sổ lại thật đẹp nhé!', do: [['walk', 'gautruc', [A, 0.12], [A, 5], 1.4, 'cheer'], ['walk', 'com', [A - 0.95, 0.02], [A - 0.8, 5], 1.4, 'cheer'], ['walk', 'doozie', [A + 0.95, 0.02], [A + 0.8, 5], 1.4, 'cheer']],
          interactive: { type: 'quiz', questions: [
            { q: 'Khi thử mà chưa được, các nhà sáng chế làm gì?', options: ['Sửa lại rồi thử tiếp', 'Bỏ luôn, đi ngủ', 'Đổ lỗi cho viên bi'], answer: 0, praise: '🎉 Đúng rồi! Viên bi của mình cũng thế mà!', hint: 'Nhớ lúc viên bi dừng giữa ống giấy nhé!' },
            { q: 'Phần lớn phát minh có được là nhờ đâu?', options: ['Nhờ một giấc mơ', 'Nhờ một chiếc máy thần', 'Nhờ nhiều người, nhiều lần thử'], answer: 2, praise: '🎉 Giỏi lắm! Người này nối tiếp người kia!', hint: 'Nhớ lời ông Ando và cô Betty kể nhé!' } ] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Đèn bật sáng, pháo hoa nở đầy trời! Cuốn sổ của Gấu Trúc khép lại, trang nào cũng đúng. Cảm ơn bé đã đi cùng cả nhóm suốt chặng đường dài!',
          focus: { target: [A, 0.72, 0.1], yaw: 0, pitch: 6, dist: 2.7, fov: 40 },
          do: [['hold', 'gautruc', 'so'], ['so', 'dung'], ['pose', 'gautruc', 'holdShow', [A, 3]], ['delay', 1100, ['hide', 'so']], ['delay', 1110, ['hold', 'gautruc', 'sogap']], ['delay', 1150, ['emit', 'star', [A, 0.7, 0.4], { n: 14 }]], ['delay', 2300, ['light', 'night', 1800]], ['delay', 2600, ['focus', TROI_CAO]], ['delay', 3200, ['pose', 'gautruc', 'cheer', [A, 3]]], ['delay', 900, ['pose', 'com', 'gasp', [A - 0.7, 3]]], ['delay', 1300, ['pose', 'doozie', 'cheer', [A + 0.7, 3]]], ...['bagiu', 'louis', 'ando', 'betty'].map((id, k) => ['delay', 1400 + k * 200, ['pose', id, k % 2 ? 'cheer' : 'clap', [A + (k - 1.5) * 0.5, 4]]]), ['delay', 2700, ['call', 'phao']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Bây giờ bé thử nhìn quanh mình xem, có điều gì nho nhỏ đang chờ bé để ý không? Rồi ghé mục lục, chọn trang bé thích đọc lại nhé!',
          focus: { target: [A, DOC ? 2.1 : 1.5, -0.9], yaw: 0, pitch: DOC ? 3 : -9, dist: DOC ? 5.8 : 6.9, fov: 41 },
          do: [['hide', 'so'], ['drop', 'gautruc'], ['light', 'night', 0], ['show', 'sogap'], ['put', 'sogap', 'buc', [0, -14, 0], 0], ['pose', 'com', 'wave', [A - 0.7, 3], true], ['pose', 'doozie', 'wave', [A + 0.7, 3]], ['pose', 'gautruc', 'wave', [A, 3]], ['pose', 'bagiu', 'wave', [A - 0.7, 4]], ['pose', 'louis', 'wave', [A - 0.2, 4]], ['pose', 'ando', 'wave', [A + 0.3, 4]], ['pose', 'betty', 'wave', [A + 0.7, 4]], ['emit', 'confetti', [A, 2.3, 0.2], { loop: true, rate: 14, area: [2.2, 0.1, 0.3] }], ['fx', [A, 1.6, 0.4]], ['call', 'phao']] },
      ] },
  ],
};
