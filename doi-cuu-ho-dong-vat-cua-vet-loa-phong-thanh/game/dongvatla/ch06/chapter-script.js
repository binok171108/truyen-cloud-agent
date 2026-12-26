// Chương 6 · Cá heo gọi tên nhau bằng tiếng huýt sáo (mỗi bạn một tiếng huýt riêng, "giống như tên gọi"; tiếng sinh ra trong đầu, dưới lỗ thở). Nguồn: facts/ch06.md
// Ba khu trên một lối đi: a cầu trắng giữa vịnh, tháp nghe biển (x -12,5) · b cuối cầu có cần thả ống nghe (x 0) · c nhà hát sóng âm dưới biển (x 12,5)
const A = -12.5, B = 0, C = 12.5, rad = Math.PI / 180;
// ── ba tiếng huýt: hình đường cong trùng khít với hình trên máy, dải lụa và bảng tên (src/props.py: hinh). Tạo tiếng bằng WebAudio theo đúng cách của shared/sfx.js, theo nút tắt tiếng của truyện
const sm = (t) => { t = Math.max(0, Math.min(1, t)); return t * t * (3 - 2 * t); };
const HINH = { 1: (t) => Math.sin(Math.PI * t) ** 0.9, 2: (t) => 0.5 - 0.5 * Math.cos(6 * Math.PI * t), 3: (t) => (t < 0.7 ? sm(t / 0.7) : 1 - 0.88 * sm((t - 0.7) / 0.3)) };
const HZ = { 1: [1900, 3300], 2: [2500, 4200], 3: [1500, 4000] }, hz = (k, t) => HZ[k][0] + (HZ[k][1] - HZ[k][0]) * HINH[k](Math.max(0, Math.min(1, t)));
let ac = null;
if (typeof window !== 'undefined') { window.addEventListener('pointerdown', () => { try { ac ||= new (window.AudioContext || window.webkitAudioContext)(); if (ac.state === 'suspended') ac.resume(); } catch (e) { ac = null; } }, { capture: true }); window.addEventListener('pagehide', () => ac?.suspend?.()); }
function keu(k, t0, t1, d, vol) {   // phát đoạn t0..t1 của tiếng huýt k trong d giây
  if (!ac || ac.state !== 'running' || window.dongvatlaVoice?.isMuted?.()) return;
  try {
    const t = ac.currentTime + 0.02, n = 96, g = ac.createGain(), v = 0.085 * vol; g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(v, t + 0.05); g.gain.setValueAtTime(v, t + d - 0.09); g.gain.exponentialRampToValueAtTime(0.0001, t + d); g.connect(ac.destination);
    for (const [m, q] of [[1, 1], [2, 0.12]]) { const o = ac.createOscillator(), h = ac.createGain(); h.gain.value = q; o.frequency.setValueCurveAtTime(Float32Array.from({ length: n }, (_, i) => m * hz(k, t0 + (t1 - t0) * i / (n - 1))), t, d); o.connect(h); h.connect(g); o.start(t); o.stop(t + d + 0.02); }
  } catch (e) { /* không có tiếng cũng không sao */ }
}
const huyt = (k, vol = 1) => ['call', 'huyt', k, vol], sau = (ms, c) => ['delay', ms, c];
// ── điểm trên mình cá heo mô hình đổi ra ngoài đời
const R3 = (at, s, rx, ry) => (p, d = [0, 0, 0]) => { const [x, y, z] = p.map((v) => v * s), c = Math.cos(rx * rad), n = Math.sin(rx * rad), y1 = y * c - z * n, z1 = y * n + z * c, C_ = Math.cos(ry * rad), N_ = Math.sin(ry * rad); return [x * C_ + z1 * N_, y1, -x * N_ + z1 * C_].map((v, i) => +(v + at[i] + d[i]).toFixed(3)); };
const T = { at: [C - 0.82, 0.44, -1.72], s: 5.4, rx: 16, ry: -10 }, W3 = R3(T.at, T.s, T.rx, T.ry), BAN = { at: [C + 2.05, 0.78, -1.66], s: 2.7, rx: -8, ry: 186 }, B3 = R3(BAN.at, BAN.s, BAN.rx, BAN.ry);
const TRAN = W3([0.212, 0.128, 0]), HAM = B3([0.212, 0.094, 0]);
// ── khung hình
const BANG = { target: [A + 3.0, 0.80, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const ONG = { target: [B - 0.05, 0.50, -1.9], yaw: 0, pitch: 9, dist: 2.7, fov: 40, up: 0.03 };
const MAY = { target: [B - 2.15, 0.90, -0.95], yaw: 0, pitch: 5, dist: 2.2, fov: 40, up: 0.03 };
const DO = { target: [B - 1.45, 0.80, -0.8], yaw: 0, pitch: 5, dist: 3.5, fov: 40, up: 0.03 };
const NUOC = { target: [B + 0.80, 0.42, -2.4], yaw: 0, pitch: 9, dist: 4.1, fov: 40, up: 0.03 };
const DAU = { target: W3([0.178, 0.126, 0]), yaw: 0, pitch: 9, dist: 2.1, fov: 40, up: 0.02 };
const SONG = { target: [C + 0.55, 1.06, -1.7], yaw: 0, pitch: 7, dist: 3.9, fov: 40, up: 0.03 };
const HANG = { target: [C + 0.03, 1.17, -1.6], yaw: 0, pitch: 6, dist: 4.7, fov: 40, up: 0.02 };
// ── cá heo bơi: đuôi quẫy lên xuống (không quẫy ngang như cá)
const boi = (k, hzz = 0.5, ph = 0, a = 1) => [['flap', `${k}/duoi1`, 'z', 4 * a, hzz, ph], ['flap', `${k}/duoi2`, 'z', 7 * a, hzz, ph - 0.12], ['flap', `${k}/quat`, 'z', 15 * a, hzz, ph - 0.25], ['flap', `${k}/dau`, 'z', 2 * a, hzz, ph + 0.4], ['flap', `${k}/nguc`, 'x', 5, hzz * 0.6, ph], ['flap', `${k}/nguc2`, 'x', -5, hzz * 0.6, ph]];
const tron = (k) => ['size', `${k}/vayB`, 0.001, 0], khuyet = (k) => ['size', `${k}/vayA`, 0.001, 0];   // vây trơn · vây có vết khuyết
const nhay = (x0, x1, z, y) => { const d = x1 - x0; return [[x0, -1.25, z], [x0 + d * 0.22, y - 0.42, z], [x0 + d * 0.5, y, z], [x0 + d * 0.78, y - 0.42, z], [x1, -1.25, z]]; };
const vong = (x0, x1, z, y) => [...nhay(x0, x1, z, y), [(x0 + x1) / 2, -1.7, z - 0.3]];
const toe = (x, z, ms, n = 16) => sau(ms, ['emit', 'splash', [x, -0.12, z], { n, area: [0.16, 0.02, 0.08] }]);
const MX = B - 2.15, MY = 0.06, MZ = -1.02, SX = { 1: -0.66, 2: 0, 3: 0.66 }, net = (k, n = 25) => Array.from({ length: n }, (_, i) => [+(MX + SX[k] + (i / (n - 1) - 0.5) * 0.48).toFixed(3), +(MY + 0.90 + (HINH[k](i / (n - 1)) - 0.5) * 0.34).toFixed(3), MZ + 0.115]);
const KHE = { 3: [C - 2.05, 1.80, -1.55], 1: [C - 0.1, 1.80, -1.55], 2: [C + 2.05, 1.80, -1.55] }, CHU = { 1: 'cto', 2: 'cban', 3: 'ccon' }, trenKhe = (k) => [KHE[k][0], KHE[k][1], KHE[k][2] + 0.035];
const gat = (k) => { const c = CHU[k]; return [['turn', `${c}/than`, [0, 0, 9], 260], sau(300, ['turn', `${c}/than`, [0, 0, -5], 300]), sau(640, ['turn', `${c}/than`, [0, 0, 0], 320])]; };
const xepHang = (ms) => [['put', 'cto', [C - 0.12, 0.57, -1.66], [10, -8, 0], ms], ['size', 'cto', 0.63, ms, ms ? 1 : 0.63], ['show', 'cban'], ['size', 'cban', 1, 0], ['put', 'cban', [BAN.at[0], 0.70, BAN.at[2]], [BAN.rx, BAN.ry, 0], ms]];
export const CHAPTER_SCRIPT = {
  n: 6, id: 'dongvatla-ch06', v: 1, icon: '🐬', title: 'Cá heo gọi tên nhau bằng tiếng huýt sáo',
  lesson: 'Mỗi bạn cá heo có một tiếng huýt riêng, giống như tên gọi. Mình cũng gọi đúng tên bạn mình nhé!',
  calls: { huyt: ({ now }, k, vol = 1) => { if (!now) keu(k, 0, 1, k === 2 ? 1.35 : 1.1, vol); }, not: ({ now }, k, t) => { if (!now) keu(k, t, t + 0.13, 0.24, 0.9); } },
  cast: [['songam', 'Cô Sóng Âm', 1.14]],
  props: {
    ame: { zone: 'a', model: 'caheo', scale: 3.4, at: [A - 1.0, -1.7, -4.3], first: true },
    aban: { zone: 'a', model: 'caheo', scale: 2.4, at: [A - 1.0, -1.7, -5.0] },
    may: { zone: 'b', at: 'may', off: ['net1', 'net2', 'net3'] },
    cham: { zone: 'b', at: net(1)[0], hidden: true },
    ongnghe: { zone: 'b', at: 'rong' },
    bme: { zone: 'b', model: 'caheo', scale: 4.0, at: [B, -1.8, -3.2] },
    bcon: { zone: 'b', model: 'caheo', scale: 2.2, at: [B, -1.8, -2.7] },
    bban: { zone: 'b', model: 'caheo', scale: 3.6, at: [B + 2, -1.8, -4.4] },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    cto: { zone: 'c', model: 'caheo', scale: T.s, at: T.at, rot: [T.rx, T.ry, 0], hidden: true },
    cban: { zone: 'c', model: 'caheo', scale: BAN.s, at: BAN.at, rot: [BAN.rx, BAN.ry, 0], hidden: true },
    ccon: { zone: 'c', model: 'caheo', scale: 1.95, at: [C - 2.05, 0.80, -1.62], rot: [10, -8, 0], hidden: true },
    song: { zone: 'c', at: TRAN, rot: [0, 0, -4], off: ['s1', 's2', 's3', 's4', 's5'] },
    sang: { zone: 'c', at: [HAM[0], HAM[1] - 0.05, HAM[2] + 0.06], hidden: true },
    khe1: { zone: 'c', at: KHE[1], hidden: true }, khe2: { zone: 'c', at: KHE[2], hidden: true }, khe3: { zone: 'c', at: KHE[3], hidden: true },
    dai1: { zone: 'c', at: [C + 1.22, 0.55, -0.92], hidden: true }, dai2: { zone: 'c', at: [C - 1.22, 0.55, -0.92], hidden: true }, dai3: { zone: 'c', at: [C, 0.55, -0.92], hidden: true },
  },
  moods: { morning: { sky: ['#3f9edb', '#62b6e6', '#93d0ec', '#c8e8ec', '#f4f2de'] }, golden: { sky: ['#5a90d0', '#78aade', '#a4c0e0', '#e8ccc8', '#ffbe94'], fog: '#f6d8c0', cloud: ['#fff0dc', '#e8a8a8', 0.95] } },
  flocks: [{ model: 'chim', at: [A + 1, 5.0, -14], r: [9, 0.6, 2], n: 6, v: 0.7, s: 1.4, kind: 'fly' }, { model: 'chim', at: [B + 1, 4.6, -13], r: [8, 0.5, 2], n: 5, v: 0.6, s: 1.4, kind: 'fly', ph: 2 }, { model: 'ca1', at: [C - 4.2, 1.7, -3.9], r: [1.6, 0.3, 0.5], n: 11, v: 0.45, s: 1.0 }, { model: 'ca3', at: [C + 4.4, 2.0, -4.0], r: [1.8, 0.3, 0.5], n: 11, v: 0.45, s: 1.0, ph: 2 }],
  dress: [], butterflies: [],
  scenes: [
    { id: 's1', title: 'Tiếng còi ngoài vịnh', zone: 'a', light: 'morning',
      camera: { target: [A + 0.55, 1.26, -0.5], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [A + 0.3, 0.90, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { songam: { x: A - 0.25, z: -0.75, yaw: 10 }, doozie: { x: A - 1.35, z: 0.2, yaw: 15 }, com: { x: A + 0.75, z: 0.25, yaw: -18 }, vet: { x: A + 1.6, z: 0.15, yaw: -15 }, cunkl: { x: A + 2.4, z: 0.35, yaw: -25 } },
      setup: [tron('ame'), khuyet('aban'), ...boi('ame', 0.6), ...boi('aban', 0.6, 0.3), ['path', 'aban', vong(A - 2.2, A + 0.3, -5.2, -0.42), 7000, { loop: true, start: 0.1, pitch: 1 }]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Xe Tin Nóng bon bon ra chiếc cầu trắng giữa một vịnh biển ấm. Dưới chân tháp, cô Sóng Âm vẫy cả đội lại gần.',
          do: [['pose', 'songam', 'wave', [A + 0.2, 3]], sau(1300, ['pose', 'com', 'wave', [A + 0.4, 2]]), sau(1900, ['pose', 'doozie', 'wave', [A - 0.8, 2]]), sau(2400, ['bay', 1400])] },
        { voice: 'songam', speaker: 'Cô Sóng Âm', text: 'Chào các cháu! Nghề của cô là nghe tiếng biển. Cô thả ống nghe xuống nước, nối lên chiếc loa xanh này. Suỵt, có tiếng gì kìa!',
          focus: { target: [A + 0.35, 0.95, -0.9], yaw: 0, pitch: 5, dist: 3.4, fov: 41, up: 0.04 },
          do: [['walk', 'com', [A + 1.55, -0.1], [A + 0.8, 2], 1.4], ['walk', 'vet', [A + 2.9, 0.2], [A + 1.9, 3], 1.6], ['walk', 'cunkl', [A + 3.6, 0.4], [A + 2.6, 3], 1.6], ['walk', 'doozie', [A - 2.1, 0.15], [A - 1.2, 3], 1.6], ['pose', 'songam', 'wave', [A + 0.3, 3], true], sau(2000, ['pose', 'songam', 'pointAt', [A + 0.5, 0.6], true]), sau(3600, huyt(1)), sau(3600, ['emit', 'ring', 'loanghe', { n: 2 }]), sau(4000, ['emit', 'notes', 'loanghe', { n: 5, area: [0.1, 0.05, 0.02] }]), sau(4000, ['pose', 'com', 'gasp', [A + 0.9, 2]]), sau(5000, huyt(3, 0.8)), sau(5000, ['emit', 'ring', 'loanghe', { n: 2 }])] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Huýt... huýt! Nghe y như ai đang thổi còi! Ơ, có cái lưng xám bóng loáng vừa vồng lên khỏi mặt nước kìa!',
          focus: { target: [A - 1.2, 0.60, -2.6], yaw: 0, pitch: 7, dist: 3.9, fov: 41, up: 0.04 },
          do: [['walk', 'doozie', [A - 2.0, -0.62], [A - 1.3, 2], 1.6], ['walk', 'songam', [A + 1.0, -0.6], [A - 0.4, 1.4], 1.4], huyt(2, 0.7), ['path', 'ame', nhay(A - 2.3, A + 0.2, -3.9, -0.24), 3400, { pitch: 1, ease: false }], toe(A - 1.9, -3.9, 550), toe(A - 0.2, -3.9, 2700), sau(1300, ['pose', 'doozie', 'gasp', [A - 1.5, 2], true]), sau(3300, ['path', 'ame', vong(A - 2.3, A + 0.2, -3.9, -0.42), 5200, { loop: true, pitch: 1 }])] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Lần này tớ cầm ống nhòm đúng đầu rồi nhé. Cá heo đang thổi còi, chắc chắn là đi làm trọng tài!',
          focus: BANG,
          do: [['walk', 'vet', [A + 2.55, 0.1], [A + 2.8, 3], 2.6], ['walk', 'cunkl', [A + 1.25, 0.4], [A + 2.2, 3], 2.0], ['walk', 'com', [A + 0.55, 0.1], [A + 1.6, 2], 1.8], sau(1500, ['pose', 'vet', 'pointAt', [A + 3.2, 0.9], true]), sau(2000, ['kinh', 've']), sau(3600, ['loa', 2600, [A + 2.7, 4]])] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, cầm đúng đầu rồi, giỏi! Nhưng cậu có thấy chiếc còi nào đâu? Mình theo cô Sóng Âm ra cuối cầu nghe lại cho kỹ nhé!',
          do: [['walk', 'cunkl', [A + 1.62, 0.45], [A + 2.0, 4], 1.6], ['walk', 'vet', [A + 2.45, 0.42], [A + 2.3, 4], 1.4], ['walk', 'songam', [A + 0.55, -0.55], [A + 1.0, 3], 1.4], ['walk', 'com', [A - 0.15, 0.2], [A + 0.8, 3], 1.4], sau(900, ['pose', 'cunkl', 'pointAt', [A + 2.2, 2.2], true]), sau(2600, ['xu', 1800]), sau(2700, ['sfx', 'oops']), sau(3300, ['pose', 'songam', 'wave', [A + 1.0, 3]])] },
      ] },
    { id: 's2', title: 'Nghe thật kỹ ở cuối cầu', zone: 'b', light: 'day',
      camera: { target: [B - 0.05, 1.05, -0.5], yaw: 0, pitch: 7, dist: 6.2, fov: 41 }, close: { target: [B - 0.1, 0.90, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { songam: { x: B - 3.5, z: -0.15, yaw: 25 }, com: { x: B + 1.75, z: 0.1, yaw: -22 }, doozie: { x: B + 2.45, z: 0.2, yaw: -26 }, cunkl: { x: B + 3.1, z: 0.45, yaw: -30 }, vet: { x: B + 3.8, z: 0.2, yaw: -30 } },
      setup: [tron('bme'), tron('bcon'), khuyet('bban'), ...boi('bme', 0.55), ...boi('bcon', 0.8, 0.2), ...boi('bban', 0.55, 0.5), ['path', 'bme', vong(B - 0.1, B + 2.6, -3.4, -0.42), 6400, { loop: true, start: 0.12, pitch: 1 }], ['path', 'bcon', vong(B - 0.1, B + 1.9, -2.75, -0.24), 6400, { loop: true, start: 0.06, pitch: 1 }], ['path', 'bban', vong(B + 4.2, B + 1.2, -5.2, -0.42), 8200, { loop: true, start: 0.5, pitch: 1 }]],
      beats: [
        { voice: 'songam', speaker: 'Cô Sóng Âm', text: 'Tới nơi rồi! Mình đứng yên sau dây, không gọi, không cho ăn, không đuổi theo. Các bạn ấy thích thì tự bơi lại gần thôi.',
          focus: { target: [B - 0.05, 1.05, -0.5], yaw: 0, pitch: 7, dist: 6.2, fov: 41 },
          do: [['pose', 'songam', 'wave', [B - 2.9, 3], true], sau(2200, ['pose', 'songam', 'pointAt', [B - 2.6, 1.4], true]), sau(1600, ['pose', 'com', 'gasp', [B + 1.2, 2]]), sau(2600, ['pose', 'doozie', 'cheer', [B + 1.9, 3]])] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Khi nước đục hay bơi xa nhau, cá heo khó thấy nhau nhưng vẫn nghe được nhau. Bé thả ống nghe xuống nước giúp cô nhé!',
          focus: ONG, do: [['pose', 'cunkl', 'cheer', [B + 2.6, 3], true]],
          interactive: { type: 'slider', hint: '🎧 Kéo để thả ống nghe', from: '⬆️', to: '🌊', focus: ONG, drive: [['size', 'ongnghe/day', [1, 4.6, 1], [1, 1, 1]], ['move', 'ongnghe/dau', [0, -1.08, 0], [0, 0, 0]]], steps: [{ at: 0.72, hint: '💦 Chạm nước rồi, thả thêm chút nữa', do: [['sfx', 'splash', 0.5], ['emit', 'splash', [B - 0.20, -0.12, -2.05], { n: 16, area: [0.08, 0.02, 0.05] }]] }], doneText: '🌊 Ống nghe xuống nước rồi!', onDone: [sau(500, huyt(1, 0.8)), sau(500, ['emit', 'ring', [B - 0.20, -0.05, -2.05], { n: 2 }])] } },
        { voice: 'com', speaker: 'Cốm', text: 'Máy vẽ tiếng huýt thành đường cong! Tiếng lên cao thì nét đi lên, tiếng xuống thấp thì nét đi xuống. Bé kéo chấm sáng để nghe nhé!',
          focus: MAY, do: [['size', 'ongnghe/day', [1, 4.6, 1], 0], ['move', 'ongnghe/dau', [0, -1.08, 0], 0], ['show', 'may/net1'], ['size', 'may/net1', 1, 1100, [0.02, 1, 1]], huyt(1), sau(1100, ['show', 'cham'])],
          interactive: { type: 'slider', hint: '🎵 Kéo chấm sáng theo nét cong', from: '🔈', to: '🎵', focus: MAY, drive: [['path', 'cham', net(1), null, { face: false }]], steps: [0.03, 0.16, 0.30, 0.44, 0.58, 0.72, 0.86].map((t, i) => ({ at: t, ...(i === 3 ? { hint: '⬇️ Giờ tiếng đi xuống' } : {}), do: [['call', 'not', 1, t]] })), doneText: '🎵 Lên cao rồi xuống thấp!', onDone: [['show', 'cham'], sau(450, huyt(1))] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Lại có thêm hai bạn nữa huýt! Mỗi bạn một nét khác hẳn. Bé chạm từng nét, vừa nghe vừa nhìn xem khác nhau chỗ nào!',
          focus: MAY, do: [['hide', 'cham'], ['show', 'may/net1'], sau(500, ['show', 'may/net2']), sau(500, ['size', 'may/net2', 1, 700, [0.02, 1, 1]]), sau(1200, ['show', 'may/net3']), sau(1200, ['size', 'may/net3', 1, 700, [0.02, 1, 1]])],
          interactive: { type: 'tap', hint: '👂 Chạm từng nét để nghe', focus: MAY, settleMs: 1500, targets: [1, 2, 3].map((k) => ({ at: `m${k}`, size: 92, do: [huyt(k), ['show', `may/net${k}`], ['size', `may/net${k}`, 1, 1050, [0.02, 1, 1]]] })), doneText: '🎶 Ba bạn, ba tiếng khác nhau!' } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Để tớ đố bé! Nghe này: huýt lên huýt xuống, rồi lại lên xuống, ba lần liền một mạch. Vừa rồi là nét nào ta?',
          focus: DO, do: [['show', 'may/net1'], ['show', 'may/net2'], ['show', 'may/net3'], sau(1500, huyt(2)), sau(4600, huyt(2)), ['walk', 'com', [B + 2.55, 0.1], [B + 1.8, 3], 1.6], ['walk', 'doozie', [B + 3.25, 0.25], [B + 2.4, 3], 1.6], ['walk', 'cunkl', [B + 3.95, 0.5], [B + 3.0, 3], 1.6], ['walk', 'vet', [B - 0.32, -0.45], [B - 0.8, 3], 3], ['walk', 'songam', [B - 4.4, -0.1], [B - 3.4, 3], 1.6], sau(2600, ['pose', 'vet', 'wave', [B - 0.8, 3], true])],
          interactive: { type: 'pick', hint: '🎧 Tiếng vừa nghe là nét nào?', focus: DO, options: ['🟡 Một vòng', '🔴 Ba vòng', '🟢 Lên dốc, rồi rơi'], answer: 1, wrong: '🤔 Lên xuống tới ba lần cơ, tìm lại nhé!', doneText: '🔴 Đúng rồi, ba vòng liền nhau!', onDone: [huyt(2), ['size', 'may/net2', 1, 1300, [0.02, 1, 1]], ['fx', 'm2']] } },
        { voice: 'songam', speaker: 'Cô Sóng Âm', text: 'Các bạn ấy là cá heo mũi chai. Không phải cá đâu, mà là thú, nên phải ngoi lên để thở. Bé con bơi sát bên mẹ kìa!',
          focus: NUOC, do: [['walk', 'vet', [B - 1.75, 0.35], [B - 0.8, 3], 2.4], ['walk', 'songam', [B - 0.42, -0.35], [B - 0.1, 2], 3.2], sau(1500, ['pose', 'songam', 'pointAt', [B + 0.1, 1.0], true]), ...[0, 4300].flatMap((q) => [sau(q + 300, ['path', 'bme', nhay(B - 0.1, B + 2.6, -3.35, -0.30), 3000, { pitch: 1, ease: false }]), sau(q + 450, ['path', 'bcon', nhay(B - 0.1, B + 1.95, -2.7, -0.13), 2700, { pitch: 1, ease: false }]), toe(B + 0.35, -3.3, q + 750), toe(B + 0.25, -2.65, q + 900, 10), toe(B + 2.1, -3.3, q + 2600), toe(B + 1.6, -2.65, q + 2550, 10), sau(q + 1500, ['emit', 'spray', [B + 1.65, 0.55, -3.35], { n: 10, area: [0.04, 0.03, 0.03] }])]), sau(8200, ['path', 'bme', vong(B - 0.1, B + 2.6, -3.35, -0.40), 5600, { loop: true, pitch: 1 }]), sau(8200, ['path', 'bcon', vong(B - 0.1, B + 1.95, -2.7, -0.22), 5600, { loop: true, pitch: 1 }])] },
      ] },
    { id: 's3', title: 'Nhà hát sóng âm', zone: 'c', light: 'bienchieu',
      camera: { target: [C + 0.0, 1.24, -0.6], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.35, z: 0.1, yaw: 15 }, com: { x: C - 1.6, z: 0.45, yaw: 18 }, doozie: { x: C + 1.45, z: 0.5, yaw: -20 }, cunkl: { x: C + 2.15, z: 0.4, yaw: -25 }, songam: { x: C + 2.85, z: -0.05, yaw: -28 } },
      setup: [tron('cto'), khuyet('cban'), tron('ccon'), ...boi('cto', 0.34, 0, 0.8), ...boi('cban', 0.42, 0.3), ...boi('ccon', 0.6, 0.6), ['emit', 'bubbles', [C - 4.0, 0.2, -2.4], { loop: true, rate: 2, area: [0.6, 0.1, 0.4] }], ['emit', 'bubbles', [C + 4.0, 0.2, -2.4], { loop: true, rate: 2, area: [0.6, 0.1, 0.4] }], ['emit', 'motes', [C, 1.5, -1], { loop: true, rate: 5, area: [3, 1, 1.5] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ủa, miệng ngậm kín mà vẫn huýt được? Ống Nhòm Soi Kỹ ơi, cho tớ xem tiếng huýt chui ra từ đâu. Quác, to lên nào!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.9, 2]], sau(900, ['loa', 2400, [C - 1.7, 3]]), sau(2200, ['size', 'cto', 1, 1500, 0.05]), sau(2150, ['sfx', 'whoosh']), sau(3200, ['emit', 'bubbles', { at: 'be', d: [0, 0.4, 0.5] }, { n: 26, area: [1.5, 0.3, 0.2] }]), sau(3500, ['pose', 'com', 'gasp', [C - 1.1, 2]]), sau(3700, ['pose', 'doozie', 'gasp', [C + 0.9, 2]]), sau(4000, ['pose', 'cunkl', 'cheer', [C + 1.7, 3]])] },
        { voice: 'songam', speaker: 'Cô Sóng Âm', text: 'Bạn ấy đâu có huýt bằng miệng! Bé tìm giúp cô ba chỗ: lỗ thở trên đỉnh đầu, chiếc trán tròn, và cái hàm dưới.',
          focus: DAU, do: [['size', 'cto', 1, 0], ['bob', 'cto'], ['pose', 'songam', 'wave', [C + 2.2, 3]]],
          interactive: { type: 'soi', hint: '🔍 Tìm lỗ thở, trán và hàm', focus: DAU, from: W3([0.05, 0.12, 0.05]), targets: [{ at: W3([0.158, 0.160, 0]), label: 'Lỗ thở', size: 44 }, { at: W3([0.203, 0.131, 0.012]), label: 'Trán tròn', size: 44 }, { at: W3([0.212, 0.097, 0.008]), label: 'Hàm dưới', size: 44 }], doneText: '🎉 Đủ cả ba chỗ rồi!' } },
        { voice: 'songam', speaker: 'Cô Sóng Âm', text: 'Tiếng huýt sinh ra trong đầu, ngay dưới lỗ thở, rồi đi ra từ trán tròn. Bé vuốt cho sóng âm chạy tới bạn bên kia nhé!',
          focus: SONG, do: [['size', 'cto', 1, 0], ['show', 'cban'], ['size', 'cban', 1, 900, 0.05], ['walk', 'doozie', [C + 3.0, 0.55], [C + 2.2, 3], 1.6], ['walk', 'cunkl', [C + 3.7, 0.4], [C + 2.8, 3], 1.6], ['walk', 'songam', [C + 3.55, -0.3], [C + 2.6, 2], 1.4], ['walk', 'com', [C - 2.35, 0.55], [C - 1.6, 3], 1.4], ['walk', 'vet', [C - 3.1, 0.35], [C - 2.2, 3], 1.4]],
          interactive: { type: 'swipe', hint: '〰️ Vuốt cho sóng âm chạy', at: [C + 0.98, 1.1, -1.6], size: 210, need: 1100, focus: SONG, during: [huyt(2, 0.7), ['emit', 'ring', W3([0.158, 0.165, 0]), { n: 1 }]], duringMs: 1500, steps: [0.06, 0.26, 0.46, 0.66, 0.86].map((t, i) => ({ at: t, ...(i === 3 ? { hint: '👂 Sắp tới bạn kia rồi' } : {}), do: [['show', `song/s${i + 1}`], ['size', `song/s${i + 1}`, 1, 420, i ? (0.035 + 0.165 * i) / (0.20 + 0.165 * i) : 0.1]] })), doneText: '👂 Hàm dưới bạn kia đón được tiếng!', onDone: [['show', 'sang'], ['size', 'sang', 1, 400, 0.1], ['sfx', 'ding', 0.7], ['turn', 'cban/dau', [0, 0, 8], 400]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ồ, hàm dưới sáng lên rồi! Thì ra tiếng huýt đi vào hàm dưới trước, rồi mới tới tai. Nghe bằng cằm, ngộ ghê!',
          focus: { target: [C + 1.35, 0.96, -1.1], yaw: 0, pitch: 6, dist: 3.8, fov: 41, up: 0.06 },
          do: [...[1, 2, 3, 4, 5].map((i) => ['show', `song/s${i}`]), ['show', 'sang'], ['glow', 'sang', 0.5, 300], ['walk', 'doozie', [C + 0.75, -0.35], [C + 1.1, 3], 2.0], ['walk', 'songam', [C + 3.95, -0.2], [C + 2.8, 2], 1.4], sau(1300, ['pose', 'doozie', 'gasp', [C + 1.2, 3], true]), sau(1600, ['emit', 'sparkle', 'sang', { n: 10 }]), sau(2000, huyt(2, 0.7)), sau(3400, ['pose', 'doozie', 'cheer', [C + 1.2, 3], true]), ['turn', 'cban/dau', [0, 0, 0], 500]] },
        { voice: 'com', speaker: 'Cốm', text: 'Mỗi bạn tự tạo một tiếng huýt từ hồi còn bé, giống như tên gọi riêng! Bé xem hình, trả mỗi dải lụa về đúng bảng tên nhé!',
          focus: HANG, do: [...[1, 2, 3, 4, 5].map((i) => ['hide', `song/s${i}`]), ['hide', 'sang'], ...xepHang(900), ['walk', 'doozie', [C + 3.35, 0.55], [C + 2.4, 3], 2.2], ['walk', 'com', [C - 2.95, 0.5], [C - 2.0, 3], 1.4], ['walk', 'vet', [C - 3.75, 0.3], [C - 2.6, 3], 1.4], ['show', 'ccon'], ['size', 'ccon', 1, 800, 0.05], ...[3, 1, 2].flatMap((k, i) => [sau(500 + i * 250, ['show', `khe${k}`]), sau(500 + i * 250, ['size', `khe${k}`, 1, 400, 0.1]), ['glow', `khe${k}`, 0.55, 0], sau(900 + i * 250, ['show', `dai${k}`]), sau(900 + i * 250, ['size', `dai${k}`, 1, 400, 0.1])])],
          interactive: { type: 'drag', hint: '🎀 Kéo dải lụa về đúng hình', focus: HANG, settleMs: 1300, items: [2, 3, 1].map((k) => ({ prop: `dai${k}`, to: trenKhe(k), rot: [0, 0, 0], size: 96, goalSize: 76, pick: [huyt(k, 0.6)], do: [huyt(k), ...gat(k), ['fx', { at: `khe${k}`, d: [0, 0.1, 0.1] }]] })), doneText: '🎀 Bạn nào có dải của bạn nấy!' } },
        { voice: 'songam', speaker: 'Cô Sóng Âm', text: 'Cá heo còn bắt chước được tiếng huýt của bạn để gọi bạn. Đây là mô hình nên mình gọi thử được: bé chạm từng dải lụa nhé!',
          focus: HANG, do: [...xepHang(0), ['show', 'ccon'], ['size', 'ccon', 1, 0], ...[1, 2, 3].flatMap((k) => [['show', `khe${k}`], ['size', `khe${k}`, 1, 0], ['glow', `khe${k}`, 0.55, 0], ['show', `dai${k}`], ['size', `dai${k}`, 1, 0], ['put', `dai${k}`, trenKhe(k), [0, 0, 0], 0]])],
          interactive: { type: 'tap', hint: '📣 Chạm dải lụa, xem ai đáp', focus: HANG, settleMs: 2600, targets: [3, 1, 2].map((k) => ({ at: `khe${k}`, size: 100, do: [huyt(k), ['size', `dai${k}`, 1, 700, [0.3, 1, 1]], sau(1250, huyt(k, 0.7)), ...gat(k).map((c) => sau(1200, c)), sau(1300, ['emit', 'ring', { at: `${CHU[k]}/dau`, d: [k === 2 ? -0.16 : 0.2, 0.05, 0.12] }, { n: 2 }]), sau(1300, ['emit', 'notes', { at: `${CHU[k]}/dau`, d: [k === 2 ? -0.16 : 0.2, 0.15, 0.12] }, { n: 4, area: [0.08, 0.04, 0.02] }])] })), doneText: '🐬 Nghe đúng tiếng mình là hay đáp lại!' } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Vậy là chẳng có chiếc còi nào, mà là tiếng huýt giống như tên gọi! Đính chính, đính chính! Tớ bơi về sửa bản tin ngay!',
          do: [...[1, 2, 3].flatMap((k) => [['hide', `khe${k}`], ['hide', `dai${k}`]]), ['walk', 'vet', [C - 2.15, 0.45], [C - 1.9, 4], 1.8], ['walk', 'com', [C - 1.35, 0.35], [C - 1.3, 3], 1.6], sau(900, ['xu', 1200]), sau(2300, ['loa', 2400, [C - 1.9, 4]]), sau(2600, ['pose', 'com', 'clap', [C - 1.4, 3]]), sau(2800, ['pose', 'cunkl', 'clap', [C + 2.8, 3]])] },
      ] },
    { id: 's4', title: 'Gọi đúng tên nhau', zone: 'a', light: 'golden',
      camera: { target: [A + 1.35, 1.22, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 1.5, 0.90, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.5, z: 0.15, yaw: 10 }, doozie: { x: A + 1.5, z: 0.3, yaw: 12 }, cunkl: { x: A + 0.7, z: 0.4, yaw: 20 }, com: { x: A - 0.15, z: 0.15, yaw: 22 }, songam: { x: A + 1.9, z: -0.6, yaw: 5 } },
      setup: [tron('ame'), khuyet('aban'), ...boi('ame', 0.6), ...boi('aban', 0.6, 0.3), ['path', 'ame', vong(A - 2.3, A + 0.2, -4.0, -0.42), 6400, { loop: true, start: 0.2, pitch: 1 }], ['path', 'aban', vong(A - 2.4, A - 0.1, -5.0, -0.38), 6400, { loop: true, start: 0.1, pitch: 1 }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Nghe giống còi chưa chắc đã là còi, tớ nhớ rồi! Bé lau giúp tớ dòng tin vội vàng này với nhé!',
          do: [['pose', 'vet', 'pointAt', [A + 3.2, 0.9], true], sau(800, ['pose', 'doozie', 'cheer', [A + 1.7, 3]])],
          interactive: { type: 'erase', doneText: '📰 Bản tin nghe kỹ đây rồi!', onDone: [['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Còn dòng tít nữa nè! Bé tìm chỗ sai, rồi đổi thành điều tụi mình vừa nghe được dưới biển nha!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'doozie', 'wave', [A + 1.9, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Cá heo gọi nhau', 'bằng', 'còi trọng tài'], wrongPart: 2, options: ['chuông điện thoại', 'tiếng huýt riêng'], answer: 1, wrong: '🤔 Nhớ lại ba dải lụa nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'songam', speaker: 'Cô Sóng Âm', text: 'Dưới biển ồn quá thì các bạn ấy khó nghe thấy nhau. Nên đi nghe cá heo, cô luôn tắt máy thuyền, đứng từ xa và giữ yên lặng.',
          focus: { target: [A - 0.05, 0.92, -1.0], yaw: 0, pitch: 6, dist: 4.0, fov: 41, up: 0.05 },
          do: [['walk', 'songam', [A - 0.05, -0.55], [A + 0.2, 3], 1.6], ['walk', 'com', [A - 1.15, 0.0], [A - 0.6, 3], 1.4], ['walk', 'cunkl', [A + 0.72, 0.2], [A + 0.5, 3], 1.4], ['walk', 'doozie', [A + 1.40, -0.1], [A + 0.8, 3], 1.4], sau(1500, ['pose', 'songam', 'pointAt', [A - 0.5, 1.4], true]), sau(2600, huyt(1, 0.5)), sau(3600, ['pose', 'com', 'cheer', [A - 0.7, 3]])] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Cá heo có tiếng gọi riêng, bạn mình cũng có tên riêng. Vậy mình nên gọi bạn thế nào để bạn vui, hả bé?',
          do: [['walk', 'cunkl', [A + 1.0, 0.55], [A + 1.1, 4], 1.4], ['walk', 'com', [A - 0.7, 0.2], [A - 0.1, 3], 1.4], sau(900, ['pose', 'cunkl', 'wave', [A + 1.1, 4], true])],
          interactive: { type: 'pick', hint: '💛 Gọi bạn thế nào cho vui?', options: ['Gọi đúng tên bạn', 'Đặt biệt danh để trêu'], answer: 0, wrong: '🤔 Bị trêu thì buồn lắm, chọn lại nhé!', doneText: '💛 Gọi đúng tên, bạn vui liền!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.1, 4]], ['pose', 'com', 'cheer', [A - 0.4, 3]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Thẻ Siêu Lạ số sáu đang vẫy gọi! Bé trả lời hai câu đố là có ngay.',
          do: [['pose', 'com', 'cheer', [A - 0.3, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Mỗi bạn cá heo có điều gì rất riêng?', options: ['Một chiếc còi sắt', 'Một chiếc vây xanh', 'Một tiếng huýt của mình'], answer: 2, praise: 'Đúng rồi! Tiếng huýt giống như tên gọi riêng.', hint: 'Nhớ ba dải lụa ba hình khác nhau nhé!' },
            { q: 'Cá heo tạo ra tiếng huýt ở đâu?', options: ['Ở chiếc đuôi', 'Trong đầu, dưới lỗ thở', 'Giữa hai hàm răng'], answer: 1, praise: 'Chính xác! Miệng ngậm kín vẫn huýt được.', hint: 'Nhớ chỗ sóng âm bắt đầu chạy ra nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ số sáu về tay rồi! Khoan... ngoài khơi kia, có con cá vừa mọc cánh bay vút lên trời! Đội ơi, lên xe mau!',
          do: [['walk', 'vet', [A + 0.25, 0.62], [A + 0.4, 4], 2.4], sau(1200, ['emit', 'confetti', { at: 'gia', d: [-1.4, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]), sau(2400, ['pose', 'vet', 'gasp', [A + 0.4, 4], true]), sau(3300, ['pose', 'com', 'gasp', [A - 0.4, 3]]), sau(4400, ['loa', 2400, [A + 0.4, 4]])] },
      ] },
  ],
};
