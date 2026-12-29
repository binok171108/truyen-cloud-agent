// Chương 29 · Ếch gỗ ngủ đông cứng như viên đá (đường ở TRONG tế bào, băng ở NGOÀI; tan từ trong ra: tim, thở, rồi chân). Nguồn: facts/ch29.md
// Ba khu trong rừng A-la-xca lúc tuyết tan: a trạm gỗ mái tuyết (x -12,5) · b vũng nước xuân (x 0) · c khay vỏ bạch dương khổng lồ (x 12,5).
// Tuyết mỗi khu là một tấm chăn mềm (tuyeta, tuyetb, tuyetc): hạ tấm chăn xuống là tuyết rút từ mép vào, lộ rêu và mầm xanh có sẵn bên dưới.
import { tones } from '../shared/sfx.js';
const A = -12.5, B = 0, C = 12.5, S = 7.6;
const BANG = { target: [A + 3.15, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const DA = { target: [A - 1.55, 0.16, -0.90], yaw: 0, pitch: 15, dist: 1.35, fov: 40, up: 0.03 };
const VUNG = { target: [B + 0.42, 0.12, -1.95], yaw: 0, pitch: 19, dist: 2.75, fov: 41, up: 0.03 };
const KHAY = { target: [B - 2.75, 0.66, -1.15], yaw: 0, pitch: 24, dist: 1.95, fov: 40, up: 0.03 };
const TOF = { target: [C - 0.42, 0.74, -1.6], yaw: 0, pitch: 9, dist: 2.75, fov: 41, up: 0.03 };
const TOT = { target: [C + 0.28, 0.84, -1.6], yaw: 0, pitch: 8, dist: 3.35, fov: 41, up: 0.03 };
const NANG = { target: [C - 0.05, 1.04, -1.7], yaw: 0, pitch: 8, dist: 4.1, fov: 41, up: 0.03 };
const G = [C - 0.55, 0.19, -1.78], RG = [6, -14, 0], TB = [C + 1.42, 1.02, -1.35];
const CHO = [[C + 0.62, 0.29, -1.02], [C + 0.86, 0.29, -1.10], [C + 1.10, 0.29, -1.04]], TRONG = [[0.10, 0.08, 0.10], [0.02, -0.11, 0.10], [0.15, -0.06, 0.10]].map((d) => ({ at: 'tebao', d }));
const MAM = [1, 2, 3, 4, 5, 6, 7, 8, 9], MAMA = [1, 2, 3, 4, 5, 6, 7], TAN = -0.30, BA6 = [1, 2, 3, 4, 5, 6];
const mat = (k, duc = 0.004) => ['A', 'B'].flatMap((s) => [['size', `${k}/mi${s}`, 0.004, 0], ['size', `${k}/duc${s}`, duc, 0]]);
const tui = (k) => [['size', `${k}/tuiA`, 0.004, 0], ['size', `${k}/tuiB`, 0.004, 0]];
const chop = (k, t) => ['A', 'B'].flatMap((m) => [['delay', t, ['size', `${k}/mi${m}`, 1, 90, 0.004]], ['delay', t + 210, ['size', `${k}/mi${m}`, 0.004, 120, 1]]]);
const tho = (k, hz = 1.3) => ['bob', `${k}/hong`, [0, 0.0030, 0], hz];
const keu = (k, t) => [['delay', t, ['call', 'quac']], ...['A', 'B'].flatMap((s) => [['delay', t, ['size', `${k}/tui${s}`, 1, 130, 0.2]], ['delay', t + 420, ['size', `${k}/tui${s}`, 0.004, 200, 1]]])];
const duoi = (k, ms) => ['A', 'B'].flatMap((s) => [['turn', `${k}/dui${s}`, [0, 0, -150], ms], ['turn', `${k}/cang${s}`, [0, 0, 150], ms], ['turn', `${k}/ban${s}`, [0, 0, -140], ms], ['turn', `${k}/tay${s}`, [0, 0, -50], ms]]);
const co = (k, ms) => ['A', 'B'].flatMap((s) => [['turn', `${k}/dui${s}`, [0, 0, 0], ms, [0, 0, -150]], ['turn', `${k}/cang${s}`, [0, 0, 0], ms, [0, 0, 150]], ['turn', `${k}/ban${s}`, [0, 0, 0], ms, [0, 0, -140]], ['turn', `${k}/tay${s}`, [0, 0, 0], ms, [0, 0, -50]]]);
const nhay = (k, t, a, b, h, ms) => { const m = (q, y) => [a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q + y, a[2] + (b[2] - a[2]) * q]; return [['delay', t, ['path', k, [a, m(0.25, h * 0.75), m(0.5, h), m(0.75, h * 0.75), b], ms, { pitch: 0.32, ease: false }]], ...duoi(k, ms * 0.28).map((c) => ['delay', t, c]), ...co(k, ms * 0.36).map((c) => ['delay', t + ms * 0.52, c])]; };
const khan = [['hold', 'com', 'khan1'], ['hold', 'doozie', 'khan2']];
const xanh = (list, p, k, ms = 0) => [...list.map((i) => ['size', `${p}/m${i}`, k, ms]), ['size', `${p}/co`, [1, k, 1], ms]];
const BON = ['echto', 'suongto', 'kinhto'];
const dong = [...BON.flatMap((k) => [['show', k], ['size', k, 1, 0]]), ['fade', 'suongto', 0.80, 0], ['turn', 'echto/dau', [0, 0, -10], 0], ['turn', 'suongto/dau', [0, 0, -10], 0], ...mat('echto', 1), ['size', 'echto/bang', 1, 0], ['hide', 'echxong']];
const dongc = [['move', 'tuyetc/tuyet', [0, 0, 0], 0], ...xanh(MAM, 'mamc', 0.02), ...[1, 2, 3, 4].flatMap((k) => [['show', `mutuyet/c${k}`], ['move', `mutuyet/c${k}`, [0, 0, 0], 0]])];
const tanc = [['light', 'day', 0], ['stop', 'snow'], ['move', 'tuyetc/tuyet', [0, TAN, 0], 0], ...xanh(MAM, 'mamc', 1), ['hide', 'mutuyet'], ['hide', 'suongto'], ['show', 'mattroi'], ['put', 'mattroi', [C + 1.2, 1.72, -3.1], [0, 0, 0], 0]];
const tan = [...tanc, ['show', 'echto'], ['show', 'kinhto'], ['turn', 'echto/dau', [0, 0, 0], 0], ...mat('echto'), ['size', 'echto/bang', 0.004, 0], tho('echto')];
const gonte = [['hide', 'tebao'], ['hide', 'noi'], ['hide', 'd1'], ['hide', 'd2'], ['hide', 'd3']];
const xong = [...gonte, ...tanc, ...BON.map((k) => ['hide', k]), ['show', 'echxong'], ...mat('echxong'), ...tui('echxong'), tho('echxong')];
const roi = (k, t) => [['delay', t, ['move', `mutuyet/c${k}`, [0, -2.6, 0], 620]], ['delay', t + 330, ['emit', 'snow', { at: `mutuyet/c${k}`, d: [0, 0.9, 0.3] }, { n: 18, area: [0.35, 0.3, 0.2] }]], ['delay', t + 420, ['sfx', 'step', 0.5]], ['delay', t + 640, ['hide', `mutuyet/c${k}`]]];
const XUAN = [['move', 'tuyeta/tuyet', [0, TAN, 0], 0], ['hide', 'tuyetmai'], ['hide', 'chuong'], ...xanh(MAMA, 'mama', 1)];   // sân trạm khi tuyết đã tan hết
export const CHAPTER_SCRIPT = {
  n: 29, id: 'dongvatla-ch29', v: 2, icon: '🐸', title: 'Ếch gỗ ngủ đông cứng như viên đá',
  lesson: 'Mùa đông ếch gỗ đông cứng mà vẫn sống: đường ở trong tế bào, băng ở ngoài. Xuân về, tim đập trước, rồi thở, sau cùng chân mới cựa.',
  cast: [['tuyettan', 'Cô Tuyết Tan', 1.13]],
  calls: {
    quac: ({ now }) => { if (!now) for (const t of [0, 0.17, 0.36]) tones([[0, 640], [0.3, 820], [1, 430]], { at: t, d: 0.10, a: 0.008, v: 0.11, type: 'sawtooth', vib: 90, vr: 46 }); },
    leng: ({ now }) => { if (!now) [2093, 2637, 1760, 3136, 2349].forEach((f, i) => tones(f, { at: i * 0.21, d: 0.7, a: 0.004, v: 0.07 })); },
    tim: ({ run, later, now }, k = 1.3) => { if (now) return; run(['sfx', 'beat', 0.9]); run(['size', 'echto/tim', k, 130, 1]); later(190, () => run(['size', 'echto/tim', 1, 260, k])); },
    nhip: ({ run, later, now }, n, g0, g1) => { if (now) return; let t = 0; for (let i = 0; i < n; i++) { later(t, () => run(['call', 'tim', 1.24])); t += g0 + (g1 - g0) * i / Math.max(1, n - 1); } },
  },
  props: {
    khan1: { zone: 'a', first: true, at: [A + 0.9, 0.4, -3.2], hold: { socket: 'FRONT', offset: [0, 0.066, 0.004], mang: true } },
    khan2: { zone: 'a', first: true, at: [A + 1.6, 0.4, -3.2], hold: { socket: 'FRONT', offset: [0, 0.158, 0.012] } },
    tuyeta: { zone: 'a', first: true, at: [A, 0, 0] }, tuyetb: { zone: 'b', at: [B, 0, 0] }, tuyetc: { zone: 'c', at: [C, 0, 0] },
    tuyetmai: { zone: 'a', first: true, at: [A + 1.2, 0, -1.75] },
    chuong: { zone: 'a', at: 'chuong', scale: 1.0 },
    mama: { zone: 'a', at: [A, 0, 0], hidden: true },
    echa: { zone: 'a', first: true, model: 'ech', scale: 1.15, at: [A - 1.62, 0.02, -0.84], rot: [0, -20, 0] },
    echb: { zone: 'b', model: 'ech', scale: 1.35, at: [B + 0.95, 0.168, -1.86], rot: [0, -24, 0] },
    echb2: { zone: 'b', model: 'ech', scale: 1.3, at: [B + 2.05, -0.195, -2.75], rot: [0, 205, 0] },
    trung: { zone: 'b', at: [B + 1.60, -0.105, -2.02], scale: 1.9 },
    khay: { zone: 'b', at: [B - 2.75, 0.525, -1.15], scale: 1.12 },
    echnan: { zone: 'b', model: 'suong', scale: 0.86, at: [B - 2.76, 0.572, -1.14], rot: [0, -16, 0] },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    mamc: { zone: 'c', at: [C, 0, 0] }, mutuyet: { zone: 'c', at: [C, 0, 0] },
    echto: { zone: 'c', model: 'echmo', scale: S, at: G, rot: RG, hidden: true },
    suongto: { zone: 'c', model: 'suong', scale: S, at: G, rot: RG, hidden: true },
    kinhto: { zone: 'c', model: 'okinh', scale: S, at: G, rot: RG, hidden: true },
    echxong: { zone: 'c', model: 'ech', scale: S, at: G, rot: RG, hidden: true },
    tebao: { zone: 'c', at: TB, rot: [0, -6, 0], hidden: true },
    noi: { zone: 'c', at: [C - 0.10, 0.80, -1.28], hidden: true },
    d1: { zone: 'c', model: 'duong', at: CHO[0], hidden: true }, d2: { zone: 'c', model: 'duong', at: CHO[1], rot: [0, 40, 0], hidden: true }, d3: { zone: 'c', model: 'duong', at: CHO[2], rot: [0, 80, 0], hidden: true },
    mattroi: { zone: 'c', at: [C - 2.3, 0.7, -3.1], scale: 0.95, hidden: true },
  },
  flocks: [{ model: 'chim', at: [A + 2, 5.4, -18], r: [9, 0.6, 2], n: 5, v: 0.7, s: 1.5, kind: 'fly' }, { model: 'chim', at: [B + 4, 5.6, -20], r: [9, 0.5, 2], n: 6, v: 0.6, s: 1.5, kind: 'fly', ph: 2 }],
  dress: [], butterflies: [],
  moods: { bang: { glow: 0 }, cloudy: { glow: 0.5, sky: ['#5e9cd0', '#84b8dc', '#aacfe4', '#d2e2ea', '#f0ece4'] }, day: { fs: 34, fe: 120 } },
  scenes: [
    { id: 's1', title: 'Hòn đá bên vũng nước', zone: 'a', light: 'cloudy',
      camera: { target: [A + 0.35, 1.14, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.3, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A - 0.55, z: 0.35, yaw: 10 }, com: { x: A + 0.35, z: 0.1, yaw: -6 }, doozie: { x: A + 1.2, z: 0.0, yaw: -14 }, cunkl: { x: A - 1.5, z: 0.4, yaw: 22 }, tuyettan: { x: A + 2.2, z: -0.55, yaw: -20 } },
      setup: [...khan, ['hide', 'mama'], ['show', 'tuyetmai'], ['show', 'chuong'], ['show', 'echa'], ['move', 'tuyeta/tuyet', [0, 0, 0], 0], ...mat('echa'), ...tui('echa'), tho('echa'), ...[1, 2, 3, 4, 5, 6].map((k) => ['flap', `chuong/b${k}`, 'z', 5 + (k % 3), 0.32 + k * 0.03, k * 0.21]), ['emit', 'smoke', 'khoi', { loop: true, rate: 2, area: [0.03, 0.02, 0.03] }], ['emit', 'drops', [A + 1.2, 1.66, -1.36], { loop: true, rate: 3, area: [1.6, 0.02, 0.02] }]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Kít! Xe Tin Nóng dừng giữa rừng A-la-xca, tận miền bắc châu Mỹ. Tuyết đang tan, nước nhỏ tí tách. Cô Tuyết Tan ra đón cả đội.',
          do: [['pose', 'tuyettan', 'wave', [A + 1.8, 3]], ['delay', 1300, ['pose', 'com', 'wave', [A + 1.0, 2]]], ['delay', 2000, ['pose', 'doozie', 'wave', [A + 1.6, 2]]], ['delay', 2600, ['bay', 1400]]] },
        { voice: 'tuyettan', speaker: 'Cô Tuyết Tan', text: 'Chào các cháu! Nghe dây chuông băng leng keng kìa. Nắng ấm thêm vài hôm nữa là nó tan mất, thế là mùa xuân về!',
          focus: { target: [A + 0.1, 1.02, -0.7], yaw: 0, pitch: 5, dist: 3.9, fov: 41, up: 0.03 },
          do: [['walk', 'tuyettan', [A + 0.42, -0.62], [A + 0.2, 3], 1.3], ['walk', 'com', [A + 1.1, 0.0], [A + 0.6, 2.5], 1.3], ['walk', 'doozie', [A + 1.8, -0.1], [A + 0.8, 2.5], 1.3], ['delay', 1600, ['pose', 'tuyettan', 'pointAt', [A - 0.4, 1.0], true]], ['delay', 900, ['call', 'leng']], ['delay', 3000, ['pose', 'com', 'cheer', [A + 0.7, 3]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ơ, mấy hòn đá bên vũng nước kia... có một hòn vừa chớp mắt! Úi, nó nhảy tót đi rồi!',
          focus: DA, do: [['walk', 'cunkl', [A - 2.75, 0.45], [A - 1.9, 0], 2.2], ['walk', 'vet', [A - 0.4, 0.35], [A - 1.4, -0.4], 1.8], ['show', 'echa'], ['put', 'echa', [A - 1.62, 0.02, -0.84], [0, -20, 0], 0], ...chop('echa', 1900), ...chop('echa', 2700), ...nhay('echa', 5200, [A - 1.62, 0.02, -0.84], [A - 0.85, 0.02, -0.80], 0.42, 620), ['delay', 5200, ['sfx', 'pop']], ...nhay('echa', 6300, [A - 0.85, 0.02, -0.80], [A + 0.35, 0.02, -1.0], 0.5, 700), ['delay', 7100, ['hide', 'echa']]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Trong rừng tuyết có hòn đá biết nhảy! Tớ ghi ngay lên Bảng Tin, rồi báo cho cả khu rừng luôn!',
          focus: BANG, do: [['hide', 'echa'], ['walk', 'vet', [A + 2.62, 0.05], [A + 2.9, 3], 2.6], ['walk', 'tuyettan', [A + 1.6, -0.75], [A + 2.2, 2], 1.4], ['walk', 'cunkl', [A + 0.9, 0.35], [A + 2.2, 3], 2.0], ['walk', 'com', [A + 0.2, 0.1], [A + 1.6, 3], 1.4], ['walk', 'doozie', [A - 0.55, 0.0], [A + 1.6, 3], 1.4], ['delay', 1700, ['pose', 'vet', 'pointAt', [A + 3.35, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 2.7, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Đá mà cũng biết chớp mắt sao? Cậu nhìn kỹ chưa? Mình theo cô Tuyết Tan ra vũng nước xem lại nhé!',
          focus: { target: [A + 1.95, 0.72, -0.2], yaw: 0, pitch: 5, dist: 3.5, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [A + 1.85, 0.48], [A + 2.0, 4], 1.6], ['walk', 'vet', [A + 2.65, 0.42], [A + 2.5, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'pointAt', [A + 2.4, 2.4], true]], ['delay', 2300, ['xu', 1800]], ['delay', 2400, ['sfx', 'oops']], ['delay', 3500, ['pose', 'tuyettan', 'cheer', [A + 1.8, 3]]]] },
      ] },
    { id: 's2', title: 'Tiếng gọi bên vũng nước xuân', zone: 'b', light: 'bang', carry: ['khan1', 'khan2'],
      camera: { target: [B + 0.15, 1.12, -0.5], yaw: 0, pitch: 7, dist: 6.1, fov: 41 }, close: { target: [B - 0.2, 0.92, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { tuyettan: { x: B - 1.95, z: -0.05, yaw: 24 }, vet: { x: B - 1.2, z: 0.45, yaw: 18 }, com: { x: B - 0.4, z: 0.2, yaw: 8 }, doozie: { x: B + 1.75, z: 0.2, yaw: -20 }, cunkl: { x: B + 2.55, z: 0.4, yaw: -28 } },
      setup: [...khan, ['show', 'echb'], ['put', 'echb', [B + 0.95, 0.168, -1.86], [0, -24, 0], 0], ...['echb', 'echb2'].flatMap((k) => [...mat(k), ...tui(k), tho(k)]), ['flap', 'echb2/cangA', 'z', 12, 0.4], ['flap', 'echb2/cangB', 'z', 12, 0.4, 0.5], ['size', 'khay/tuyet', 1, 0], ['move', 'khay/la1', [0, 0, 0], 0], ['move', 'khay/la2', [0, 0, 0], 0]],
      beats: [
        { voice: 'tuyettan', speaker: 'Cô Tuyết Tan', text: 'Rừng đang thức dậy, mình nói khẽ thôi. Các cháu đứng sau hàng gỗ, không bới lá tìm, không chạm vào bạn nào. Ra gần nước thì luôn có người lớn nhé!',
          do: [['pose', 'tuyettan', 'wave', [B - 1.2, 3], true], ['delay', 2400, ['pose', 'tuyettan', 'pointAt', [B - 0.9, 1.4], true]], ['delay', 1800, ['pose', 'com', 'cheer', [B + 0.3, 3]]], ['delay', 1000, ['move', 'tuyetb/tuyet', [0, -0.035, 0], 9000]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Hình như có một "hòn đá" đang ngồi nhìn mình kìa! Bé rê ống nhòm quanh vũng nước, tìm ba thứ thật lạ nhé!',
          focus: VUNG, do: [['move', 'tuyetb/tuyet', [0, -0.035, 0], 0], ['walk', 'com', [B - 0.75, 0.0], [B + 0.3, -1.5], 1.4], ...chop('echb', 1500), ...chop('echb', 4200)],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm quanh vũng nước', focus: VUNG, from: [B + 0.2, 0.05, -2.6], targets: [{ at: { at: 'echb', d: [0, 0.08, 0.05] }, label: 'Ếch gỗ', size: 56, do: chop('echb', 200) }, { at: { at: 'trung', d: [0, 0.04, 0] }, label: 'Ổ trứng', size: 52 }, { at: { at: 'hoc', d: [0.30, 0, 0.1] }, label: 'Chỗ ngủ đông', size: 54 }], doneText: '🐸 Là ếch gỗ, đâu phải đá!' } },
        { voice: 'tuyettan', speaker: 'Cô Tuyết Tan', text: 'Suốt mùa đông, ếch gỗ ngủ dưới lớp lá mục, tuyết đắp bên trên như tấm chăn dày. Cô có khay mô hình đây, bé phủi thử xem!',
          focus: KHAY, do: [['walk', 'tuyettan', [B - 1.5, -0.2], [B - 2.4, 0], 1.4], ['show', 'khay/tuyet'], ['size', 'khay/tuyet', 1, 0], ['move', 'khay/la1', [0, 0, 0], 0], ['move', 'khay/la2', [0, 0, 0], 0]],
          interactive: { type: 'swipe', hint: '🧤 Phủi tuyết, rồi phủi lá', at: { at: 'khay', d: [0, 0.16, 0] }, size: 190, need: 1000, focus: KHAY, drive: [['size', 'khay/tuyet', [0.55, 0.01, 0.5], [1, 1, 1]]], during: [['sfx', 'whoosh', 0.25], ['emit', 'snow', { at: 'khay', d: [0, 0.3, 0.1] }, { n: 7, area: [0.35, 0.05, 0.15] }]], duringMs: 500,
            steps: [{ at: 0.6, hint: '🍂 Hết tuyết rồi, giờ tới lá', do: [['move', 'khay/la1', [-0.15, -0.035, 0], 900], ['move', 'khay/la2', [0.15, -0.035, 0], 900], ['emit', 'leaves', { at: 'khay', d: [0, 0.25, 0.1] }, { n: 10, area: [0.3, 0.05, 0.1] }]] }], doneText: '🧊 Ếch nặn nằm co, cứng đơ!', onDone: [['hide', 'khay/tuyet'], ['fx', { at: 'khay', d: [0, 0.3, 0.1] }]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Suỵt! Muốn nghe rừng kể chuyện thì phải giữ yên. Bé giữ nút, đừng nhúc nhích, xem ai đang gọi nhau bên vũng nước!',
          focus: VUNG, do: [['hide', 'khay/tuyet'], ['move', 'khay/la1', [-0.15, -0.035, 0], 0], ['move', 'khay/la2', [0.15, -0.035, 0], 0], ['pose', 'cunkl', 'wave', [B + 2.2, 3], true]],
          interactive: { type: 'hold', label: '🤫 Giữ thật yên', hint: '🤫 Giữ yên và lắng tai nghe', window: [0.55, 0.92], ms: 5200, focus: { ...VUNG, target: [B + 1.25, 0.12, -2.10], dist: 1.75 }, drive: [['size', 'echb/hong', [1.12, 1.2, 1.12], 1]], during: keu('echb', 0), duringMs: 1500, early: '🙂 Yên thêm chút nữa nhé!', late: '😮 Buông muộn quá, mình thử lại nhé!', doneText: '🎶 Nghe y như vịt gọi nhau!', onDone: [...keu('echb', 200), ...keu('echb2', 900), ['delay', 300, ['emit', 'notes', { at: 'echb', d: [0, 0.3, 0] }, { n: 5 }]]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Quạc quạc, thế mà tớ tưởng vịt! Khoan... mùa đông cứng như đá, sao giờ lại nhảy được? Lần này tớ phải soi cho thật kỹ!',
          focus: { target: [B - 0.25, 0.86, -0.4], yaw: 0, pitch: 5, dist: 3.7, fov: 41, up: 0.05 },
          do: [['size', 'echb/hong', 1, 0], ['walk', 'vet', [B - 0.35, 0.5], [B - 0.2, 4], 1.4], ['walk', 'tuyettan', [B - 1.35, 0.0], [B - 0.5, 3], 1.3], ['walk', 'com', [B + 0.55, 0.2], [B + 0.1, 3], 1.2], ['delay', 900, ['pose', 'vet', 'cheer', [B - 0.2, 4], true]], ['delay', 2700, ['pose', 'vet', 'inspectGlasses', [B + 0.3, 2.6], true]], ...nhay('echb', 3200, [B + 0.95, 0.168, -1.86], [B + 1.5, -0.10, -2.55], 0.38, 620), ['delay', 3800, ['sfx', 'splash', 0.6]], ['delay', 3800, ['emit', 'splash', [B + 1.5, -0.05, -2.5], { n: 14 }]], ['delay', 3850, ['hide', 'echb']]] },
      ] },
    { id: 's3', title: 'Bên trong giấc ngủ đông', zone: 'c', light: 'bang', carry: ['khan1', 'khan2'],
      camera: { target: [C + 0.0, 1.18, -0.6], yaw: 0, pitch: 7, dist: 6.3, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.1, z: 0.1, yaw: 15 }, tuyettan: { x: C + 2.75, z: -0.35, yaw: -28 }, com: { x: C + 1.05, z: 0.4, yaw: -20 }, doozie: { x: C - 1.15, z: 0.45, yaw: 12 }, cunkl: { x: C + 1.95, z: 0.45, yaw: -28 } },
      setup: [...khan, ...dongc, ...gonte, ['hide', 'mattroi'], ...dong, ...BON.map((k) => ['hide', k]), ['emit', 'snow', [C, 2.6, -1.4], { loop: true, rate: 9, area: [3.4, 0.3, 1.2] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ ơi, cho tụi mình xem lại giữa mùa đông nào! Mình soi ếch mô hình thôi nhé. Quác, to lên, to lên!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.7, 2]], ['delay', 900, ['loa', 2400, [C - 1.3, 3]]], ...BON.flatMap((k) => [['delay', 2150, ['show', k]], ['delay', 2200, ['size', k, 1, 1500, 0.05]]]), ['delay', 2160, ['fade', 'suongto', 0.8, 0]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3700, ['fx', { at: 'be', d: [-0.4, 1.1, 0.5] }]], ['delay', 3700, ['pose', 'doozie', 'gasp', [C - 0.8, 2]]], ['delay', 3800, ['pose', 'com', 'gasp', [C + 0.7, 2]]]] },
        { voice: 'tuyettan', speaker: 'Cô Tuyết Tan', text: 'Mùa đông, tim bạn ấy ngừng, không thở, không cựa. Nhưng bạn ấy vẫn sống, mọi thứ chỉ tạm dừng thôi. Bé tìm ba chỗ này nhé!',
          focus: TOF, do: [...dong, ['walk', 'doozie', [C - 2.05, 0.4], [C - 0.8, 1], 1.5], ['walk', 'vet', [C - 2.8, 0.25], [C - 0.8, 1], 1.5], ['walk', 'cunkl', [C + 2.95, 0.45], [C + 1, 1], 1.5]],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm vào ô cửa', focus: { ...TOF, target: [C - 0.50, 0.70, -1.5], dist: 2.05 }, from: [C + 0.55, 0.55, -1.2], targets: [{ at: 'echto/tim', label: 'Trái tim', size: 42 }, { at: { at: 'echto/gan', d: [0.0, -0.04, 0.02] }, label: 'Lá gan', size: 42 }, { at: { at: 'echto/bang', d: [-0.30, 0.10, 0.04] }, label: 'Băng dưới da', size: 42 }], doneText: '🧊 Tim đang nghỉ, băng ở quanh!' } },
        { voice: 'tuyettan', speaker: 'Cô Tuyết Tan', text: 'Bí mật nằm ở lá gan: gan làm ra thật nhiều đường. Bé kéo đường vào trong tế bào, chiếc túi tí hon xếp nên cơ thể nhé!',
          focus: TOT, do: [...dong, ['walk', 'com', [C + 2.15, 0.4], [C + 1, 1], 1.6], ['show', 'tebao'], ['size', 'tebao', 1, 700, 0.05], ...BA6.map((k) => ['size', `tebao/bang${k}`, 0.01, 0]), ['size', 'tebao/tui', 1, 0], ['show', 'noi'], ['size', 'noi', 1, 700, 0.05], ...[1, 2, 3].flatMap((k) => [['show', `d${k}`], ['put', `d${k}`, 'echto/gan', null, 0], ['delay', 300 + k * 250, ['put', `d${k}`, CHO[k - 1], null, 900, 0.35]]]), ['delay', 600, ['sfx', 'bubble']]],
          interactive: { type: 'drag', hint: '🍯 Kéo đường vào trong túi', focus: TOT, items: [1, 2, 3].map((k) => ({ prop: `d${k}`, to: TRONG[k - 1], size: 74, do: [['sfx', 'pop'], ['emit', 'star', TRONG[k - 1], { n: 5 }]] })), doneText: '🍯 Đường ở trong tế bào rồi!', onDone: [['fx', { at: 'tebao', d: [0, 0, 0.2] }]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'A, băng chỉ mọc ở bên ngoài túi thôi! Bên trong có đường ngọt giữ cho khỏi đóng băng. Ếch gỗ ơi, khéo ghê!',
          focus: { ...TOT, target: [C + 0.95, 0.98, -1.4], dist: 2.4 }, do: [...dong, ['show', 'tebao'], ['size', 'tebao', 1, 0], ['show', 'noi'], ['size', 'noi', 1, 0], ...[1, 2, 3].flatMap((k) => [['show', `d${k}`], ['put', `d${k}`, TRONG[k - 1], null, 0]]), ...BA6.map((k) => ['size', `tebao/bang${k}`, 0.01, 0]), ...BA6.map((k) => ['delay', 700 + k * 380, ['size', `tebao/bang${k}`, 1, 900, 0.01]]), ['delay', 1100, ['call', 'leng']], ['delay', 1500, ['size', 'tebao/tui', [0.90, 0.88, 1], 1600, 1]], ['delay', 3000, ['emit', 'sparkle', { at: 'tebao', d: [0, 0, 0.12] }, { ms: 2600, rate: 7, area: [0.4, 0.35, 0.02] }]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Xuân về rồi! Bé kéo mặt trời lên cao, xem tuyết tan và mô hình tan dần từ trong ra ngoài nhé!',
          focus: NANG, do: [...gonte, ...dongc, ...dong, ['light', 'bang', 0], ['put', 'mattroi', [C - 2.15, 0.75, -3.1], [0, 0, 0], 0], ['show', 'mattroi'], ['spin', 'mattroi/tia', 'z', 10]],
          interactive: { type: 'slider', hint: '☀️ Kéo mặt trời xuân lên cao', from: '❄️', to: '🌱', focus: NANG, goal: 0.97,
            drive: [['path', 'mattroi', [[C - 2.15, 0.75, -3.1], [C - 1.75, 1.35, -3.1], [C - 0.5, 1.80, -3.1], [C + 1.2, 1.72, -3.1]], null, { face: false }], ['move', 'tuyetc/tuyet', [0, TAN, 0], [0, 0, 0]], ['fade', 'suongto', 0, 0.8], ['light', 'day', 'bang'], ...MAM.map((k) => ['size', `mamc/m${k}`, 1, 0.02]), ['size', 'mamc/co', 1, [1, 0.02, 1]]],
            steps: [{ at: 0.18, hint: '💧 Băng quanh nội tạng tan trước', do: [['stop', 'snow'], ['size', 'echto/bang', 0.004, 1800, 1], ...roi(1, 0), ...roi(4, 500), ['sfx', 'bubble', 0.5]] }, { at: 0.38, hint: '❤️ Tim đập trước tiên', do: [['call', 'nhip', 5, 1100, 900], ...roi(2, 0), ...roi(3, 600)] }, { at: 0.64, hint: '🌬️ Rồi bạn ấy thở', do: [tho('echto', 1.0), ['size', 'echto/ducA', 0.004, 900, 1], ['size', 'echto/ducB', 0.004, 900, 1]] }, { at: 0.88, hint: '🦵 Sau cùng chân mới cựa', do: [['turn', 'echto/dau', [0, 0, 0], 900, [0, 0, -10]], ['flap', 'echto/banA', 'z', 5, 1.6], ['flap', 'echto/tayA', 'z', 4, 1.2], ['delay', 2600, ['flap', 'echto/banA', 'z', 0]], ['delay', 2600, ['flap', 'echto/tayA', 'z', 0]]] }],
            doneText: '🌱 Tuyết tan, mầm xanh lên rồi!', onDone: [['hide', 'suongto'], ['hide', 'mutuyet'], ...chop('echto', 700), ['emit', 'petals', [C, 2.0, -1.2], { n: 16, area: [2.2, 0.3, 0.6] }], ['sfx', 'whistle', 0.6]] } },
        { voice: 'tuyettan', speaker: 'Cô Tuyết Tan', text: 'Vì sao trái tim tự đập lại thì các nhà khoa học vẫn đang tìm hiểu. Bé giữ nút để nghe: lúc đầu thưa, rồi nhanh dần!',
          focus: TOF, do: [...gonte, ...tan, ['flap', 'echto/banA', 'z', 0], ['flap', 'echto/tayA', 'z', 0], ['delay', 900, ['call', 'nhip', 4, 1700, 1500]]],
          interactive: { type: 'hold', label: '👂 Giữ để nghe', hint: '❤️ Giữ nút nghe tim đập', window: [0.55, 0.92], ms: 5200, focus: { ...TOF, target: [C - 0.36, 0.74, -1.5], dist: 1.9 }, during: [['call', 'tim', 1.34], ['emit', 'ring', { at: 'echto/tim', d: [0, 0, 0.25] }, { n: 1 }]], duringMs: 850, early: '🙂 Nghe thêm chút nữa nhé!', late: '😊 Buông đúng ô xanh nhé, mình nghe lại!', doneText: '❤️ Thình thịch, đập đều rồi!', onDone: [['call', 'nhip', 9, 620, 480], ['emit', 'hearts', { at: 'echto/tim', d: [0, 0.2, 0.2] }, { n: 6 }]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Tim đập trước, rồi tới thở, sau cùng là chân! Tan xong, bạn ấy còn nghỉ thêm, chừng một ngày sau mới nhảy khỏe.',
          focus: { ...NANG, target: [C - 0.15, 0.95, -1.2], dist: 3.7 }, do: [...xong, ['walk', 'com', [C + 1.55, -0.48], [C + 1.0, 3], 1.5], ['walk', 'doozie', [C - 1.85, -0.48], [C - 1.0, 2.5], 1.5], ['walk', 'tuyettan', [C + 2.35, -0.5], [C + 1.2, 3], 1.2], ...chop('echxong', 1200), ...chop('echxong', 3800), ['delay', 1600, ['pose', 'com', 'cheer', [C + 0.9, 3], true]], ['delay', 2400, ['turn', 'echxong/dau', [0, 0, 7], 900]], ['delay', 4200, ['pose', 'tuyettan', 'clap', [C + 1.3, 3]]], ['emit', 'pollen', [C, 1.4, -1.0], { loop: true, rate: 3, area: [2.4, 0.6, 0.8] }]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Quác, nhảy rồi! Thì ra chẳng phải hòn đá, mà là bạn ếch gỗ vừa qua mùa đông dài! Đính chính, đính chính!',
          focus: { target: [C + 0.05, 1.05, -0.9], yaw: 0, pitch: 7, dist: 4.5, fov: 41, up: 0.04 },
          do: [...xong, ['turn', 'echxong/dau', [0, 0, 0], 0], ['put', 'echxong', G, RG, 0], ['walk', 'vet', [C - 1.55, 0.35], [C - 1.3, 4], 1.6], ['walk', 'com', [C + 2.0, -0.35], [C + 1.0, 3], 1.4], ['walk', 'tuyettan', [C + 2.75, -0.5], [C + 1.2, 3], 1.4], ['walk', 'doozie', [C - 2.3, -0.1], [C - 1.0, 3], 1.4], ...nhay('echxong', 700, G, [C + 0.62, 0.19, -1.78], 0.75, 1000), ['delay', 1720, ['put', 'echxong', [C + 0.62, 0.19, -1.78], [4, -10, 0], 260, 0]], ['delay', 700, ['sfx', 'whoosh', 0.6]], ['delay', 1700, ['sfx', 'step']], ['delay', 1700, ['emit', 'leaves', [C + 0.6, 0.4, -1.1], { n: 12, area: [0.7, 0.05, 0.2] }]], ['delay', 2100, ['xu', 1100]], ['delay', 3600, ['loa', 2400, [C - 1.3, 4]]], ['delay', 3900, ['pose', 'tuyettan', 'clap', [C + 1.4, 3]]], ...chop('echxong', 3000)] },
      ] },
    { id: 's4', title: 'Trạm Canh Mùa Xuân xanh rồi', zone: 'a', light: 'golden', carry: ['khan1', 'khan2'],
      camera: { target: [A + 1.25, 1.10, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 1.6, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.55, z: 0.2, yaw: 10 }, com: { x: A + 1.6, z: 0.3, yaw: 12 }, cunkl: { x: A + 0.75, z: 0.4, yaw: 18 }, doozie: { x: A - 0.1, z: 0.15, yaw: 20 }, tuyettan: { x: A + 1.95, z: -0.72, yaw: 5 } },
      setup: [...khan, ['hide', 'echa'], ['stop', 'snow'], ['show', 'mama'], ...xanh(MAMA, 'mama', 0.02), ['show', 'tuyetmai'], ['move', 'tuyetmai/tuyet', [0, 0, 0], 0], ['move', 'tuyetb/tuyet', [0, TAN, 0], 0], ['move', 'tuyetc/tuyet', [0, TAN, 0], 0], ['emit', 'smoke', 'khoi', { loop: true, rate: 2, area: [0.03, 0.02, 0.03] }]],
      beats: [
        { voice: 'tuyettan', speaker: 'Cô Tuyết Tan', text: 'Mấy ngày nắng trôi qua, dây chuông băng tan mất, mầm xanh nhú lên khắp nơi. Các cháu ơi, mùa xuân về thật rồi!',
          do: [['move', 'tuyeta/tuyet', [0, TAN, 0], 5200, [0, 0, 0]], ['move', 'tuyetmai/tuyet', [0, -0.40, 0], 3600, [0, 0, 0]], ['delay', 3650, ['hide', 'tuyetmai']], ['hide', 'chuong'], ...MAMA.map((k) => ['delay', 1600 + k * 330, ['size', `mama/m${k}`, 1, 1500, 0.02]]), ['delay', 2000, ['size', 'mama/co', 1, 3000, [1, 0.02, 1]]], ['delay', 600, ['sfx', 'bubble']], ['delay', 2600, ['sfx', 'whistle', 0.5]], ['pose', 'tuyettan', 'wave', [A + 2.0, 3], true], ['delay', 2200, ['pose', 'com', 'cheer', [A + 1.6, 3]]], ['delay', 3000, ['pose', 'doozie', 'cheer', [A + 0.2, 3]]], ['delay', 3400, ['bay', 1500]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tuyết còn tan được thì tin sai cũng xóa được! Bé vuốt miếng lau, xóa giúp tớ dòng tin hòn đá với!',
          do: [...XUAN, ['pose', 'vet', 'pointAt', [A + 3.35, 0.9], true], ['delay', 900, ['pose', 'com', 'cheer', [A + 1.8, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin đã kiểm chứng đây!', onDone: [['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít còn một chỗ chưa đúng. Bé chạm vào đó, rồi thay bằng tên của người bạn mình vừa gặp nhé!',
          focus: BANG, do: [...XUAN, ['kinh', 'ro'], ['pose', 'com', 'wave', [A + 1.9, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Trong rừng tuyết', 'có hòn đá', 'biết nhảy'], wrongPart: 1, options: ['có quả bóng', 'có bạn ếch gỗ'], answer: 1, wrong: '🤔 Nhớ lại ai chớp mắt bên vũng nước nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'tuyettan', speaker: 'Cô Tuyết Tan', text: 'Đông cứng rồi tan ra là phép lạ chỉ vài loài mới có. Nên các cháu nhớ nhé, đừng bao giờ cho con vật nào vào tủ đá!',
          focus: { target: [A + 0.2, 0.95, -0.6], yaw: 0, pitch: 5, dist: 3.8, fov: 41, up: 0.04 },
          do: [['walk', 'tuyettan', [A + 0.42, -0.62], [A + 0.5, 3], 1.5], ['walk', 'com', [A + 1.55, 0.1], [A + 0.7, 3], 1.4], ['walk', 'cunkl', [A - 1.25, 0.4], [A, 3], 1.6], ['walk', 'vet', [A + 2.85, 0.3], [A + 2.2, 3], 1.4], ['delay', 1500, ['pose', 'tuyettan', 'cheer', [A + 0.5, 3], true]], ['delay', 4000, ['pose', 'tuyettan', 'wave', [A + 0.5, 3], true]], ['walk', 'doozie', [A - 0.45, 0.25], [A + 0.1, 3], 1.4], ['delay', 5200, ['pose', 'doozie', 'cheer', [A, 3]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Ở vườn nhà mình cũng có nhiều bạn nhỏ trú đông dưới lá khô. Bé muốn giúp các bạn ấy thì làm gì nào?',
          do: [['walk', 'cunkl', [A + 1.0, 0.55], [A + 1.1, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A + 1.1, 4], true]]],
          interactive: { type: 'pick', hint: '🍂 Lá khô ở góc vườn thì sao?', options: ['Để yên một góc lá', 'Bới tung lên tìm'], answer: 0, wrong: '🤔 Bới lên là các bạn mất chăn đấy!', doneText: '🍂 Góc lá ấm cho bạn nhỏ!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.1, 4]], ['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Hai câu đố cuối cùng, rồi Thẻ Siêu Lạ số hai mươi chín sẽ nhảy vào sổ tay của bé!',
          do: [['pose', 'com', 'cheer', [A + 1.4, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Mùa xuân, bộ phận nào của ếch gỗ chạy lại trước?', options: ['Trái tim', 'Bàn chân', 'Cái lưỡi'], answer: 0, praise: 'Đúng rồi! Tim đập trước, chân cựa sau cùng.', hint: 'Nhớ lúc bé kéo mặt trời lên, cái gì thình thịch trước nhé!' },
            { q: 'Thứ gì giữ cho tế bào ếch không đóng băng?', options: ['Chiếc áo len', 'Muối', 'Đường do gan làm ra'], answer: 2, praise: 'Chính xác! Đường ở trong, băng ở ngoài.', hint: 'Nhớ ba hạt vàng óng bé kéo vào túi nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ hai mươi chín về tay! Ủa, ai báo có chú gấu nhỏ hơn cả hạt cát, trốn trong đám rêu? Quác, mang kính lúp theo nào!',
          do: [['walk', 'vet', [A + 0.25, 0.6], [A + 0.4, 4], 2.4], ['walk', 'doozie', [A - 0.75, 0.3], [A, 3], 1.5], ['delay', 1500, ['loa', 3000, [A + 0.4, 4]]], ['delay', 3600, ['pose', 'doozie', 'gasp', [A - 0.3, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
