// Chương 35 · Tê tê Gia-va: thú duy nhất có vảy; sợ thì cuộn tròn TẠI CHỖ, đuôi quấn ngoài che mặt và bụng; yên lặng thì mở ra. Thính Giả Số Một là cô Kiểm Lâm Thu. Nguồn: facts/ch35.md
// Ba khu trong rừng đêm: a trạm cứu hộ, bàn radio, hốc lá (x -12,5) · b bờ đất cao có ụ mối bên suối sáng trăng (x 0) · c rạp lá, màn vải màu trăng (x 12,5)
import { tones, hisses } from '../shared/sfx.js';
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A + 3.24, 0.66, -0.5], yaw: 0, pitch: 7, dist: 2.7, fov: 40, up: 0.05 };
const BO = { target: [B - 0.72, 0.78, -1.82], yaw: 0, pitch: 6, dist: 1.95, fov: 40, up: 0.03 };
const AN = { target: [B + 0.52, 0.76, -1.82], yaw: 0, pitch: 6, dist: 2.0, fov: 40, up: 0.03 };
const TO = { target: [C - 0.3, 0.88, -1.95], yaw: 0, pitch: 6, dist: 3.6, fov: 41, up: 0.03 };
const TAM = { target: [C + 2.22, 0.78, -1.25], yaw: 0, pitch: 5, dist: 2.6, fov: 41, up: 0.03 };
// ── cuộn và mở: k = 0 đứng thẳng, k = 1 quả bóng. Mỗi khớp sống lưng gập một góc; CAO là độ nâng để điểm thấp nhất luôn chạm đất
const GOC = { than: -62, b1: -32, b2: -35, co: -44, dau: -47, h1: 30, h2: 29, d1: 27, d2: 27, d3: 28, d4: 31, d5: 31 };
const CAO = [0, 0.016, 0.042, 0.06, 0.068, 0.065, 0.055, 0.055, 0.051, 0.044, 0.034];
const cao = (k) => { const u = k * 10, i = Math.min(9, Math.floor(u)); return CAO[i] + (CAO[i + 1] - CAO[i]) * (u - i); };
const nac = (t) => Math.max(0.001, t);
const KHOP = (p, a, b) => [...Object.entries(GOC).map(([j, g]) => ['turn', `${p}/${j}`, [0, 0, g * b], [0, 0, g * a]]),
  ...['A', 'B'].flatMap((q) => [['turn', `${p}/truoc${q}`, [0, 0, -75 * b], [0, 0, -75 * a]], ['turn', `${p}/sau${q}`, [0, 0, 70 * b], [0, 0, 70 * a]], ['size', `${p}/truoc${q}`, 1 - 0.35 * b, 1 - 0.35 * a], ['size', `${p}/sau${q}`, 1 - 0.35 * b, 1 - 0.35 * a], ['size', `${p}/mi${q}`, nac(b), nac(a)]]), ['size', `${p}/root`, [1, 1, 1 + 0.45 * b], [1, 1, 1 + 0.45 * a]]];
const duong = ([x, y, z], s, a, b) => Array.from({ length: 11 }, (_, i) => [x, y + cao(a + (b - a) * i / 10) * s, z]);
const keo = (p, o, s, a, b) => [...KHOP(p, a, b), ['path', p, duong(o, s, a, b), null, { face: false }]];                          // cho thanh kéo, nút giữ
const cuon = (p, o, s, a, b, ms) => [...KHOP(p, a, b).map(([op, r, t, f]) => [op, r, t, ms, f]), ['path', p, duong(o, s, a, b), ms, { face: false }]];   // tự chạy theo thời gian
const dat = (p, o, s, k, yaw) => [['path', p], ['turn', `${p}/root`, [0, 0, 0], 0], ...KHOP(p, k, k).map(([op, r, t, f]) => [op, r, t, 0, f]), ['put', p, [o[0], o[1] + cao(k) * s, o[2]], [0, yaw, 0]]];
const tho = (p, a = 2.2) => [['flap', `${p}/dau`, 'y', a * 2, 0.23], ['flap', `${p}/co`, 'z', a, 0.41, 0.3], ['flap', `${p}/d2`, 'y', a * 1.6, 0.17, 0.5], ['flap', `${p}/d4`, 'y', a * 2.4, 0.17, 0.2]];   // đánh hơi, đuôi đưa nhẹ
const im = (p) => [['dau', 'y'], ['co', 'z'], ['d2', 'y'], ['d4', 'y']].map(([j, x]) => ['flap', `${p}/${j}`, x, 0, 0]);
const buoc = (p, a, hz = 1.1) => [['truocA', 0], ['truocB', 0.5], ['sauA', 0.5], ['sauB', 0]].map(([j, h]) => ['flap', `${p}/${j}`, 'z', a, hz, h]);
const SA = 3.0, OA = [A + 5.70, 0.19, -1.00];                      // hốc lá cạnh trạm
const SB = 3.0, OB = [B - 0.85, 0.505, -1.80], AB = [B + 0.16, 0.505, -1.80];   // chỗ nằm · chỗ ăn mối
const SC = 8, OC = [C - 0.40, 0.20, -1.95];                        // ổ lá khổng lồ
const DEN = [A + 1.30, 0.62, -1.45];
const luoi = (p) => ['size', `${p}/luoi`, [0.05, 0.6, 0.6], 0];
const HANG = { hang1: [C + 2.62, 0.725, -1.292], hang2: [C + 2.62, 0.89, -1.292], hang3: [C + 2.62, 1.055, -1.292] };
const KE = { hang1: [C + 1.62, 0.322, -1.29], hang2: [C + 1.62, 0.592, -1.29], hang3: [C + 1.62, 0.862, -1.29] };
const DOMDOM = (x) => ['emit', 'firefly', [x, 0.9, -1.0], { loop: true, rate: 2.4, area: [4.4, 0.7, 1.1] }];
const suyt = (s = 0.5) => ['call', 'suyt', s];
export const CHAPTER_SCRIPT = {
  n: 35, id: 'dongvatla-ch35', v: 1, icon: '🌰', title: 'Tê tê cuộn tròn như quả bóng vảy',
  lesson: 'Tê tê là loài thú duy nhất có vảy. Sợ thì bạn ấy cuộn tròn tại chỗ, giấu mặt và bụng. Yên lặng rồi bạn mới mở ra.',
  cast: [['kiemlamthu', 'Cô Kiểm Lâm Thu', 1.14]],
  calls: {
    de: ({ now }) => { if (!now) for (let i = 0; i < 8; i++) tones([[0, 4300], [1, 4250]], { at: i * 0.17 + (i > 3 ? 0.25 : 0), d: 0.07, a: 0.01, v: 0.018 }); },
    suyt: ({ now }, k) => { if (!now) hisses({ d: 0.75 * k + 0.2, a: 0.08, v: 0.06, f: 4200, q: 1.2 }); },
    rac: ({ now }) => { if (!now) { hisses({ d: 0.05, a: 0.002, v: 0.4, f: 1700, q: 1.5 }); hisses({ at: 0.07, d: 0.09, a: 0.002, v: 0.26, f: 900, q: 1 }); } },
    sotsoat: ({ now }) => { if (!now) [0, 0.22, 0.38, 0.75, 0.92].forEach((at, i) => hisses({ at, d: 0.13, a: 0.03, v: 0.10, f: 2300 + (i % 2) * 900, q: 0.8 })); },
  },
  moods: {
    dusk: { exposure: 1.10, tint: [0.82, 0.82, 1.02], fog: '#8c9cd4', sky: ['#24428e', '#3c5cac', '#6c7cc8', '#b094c8', '#f2b0a0'], glow: 1, stars: 0.55, orb: 1 },
    night: { fs: 34, fe: 130, tint: [0.70, 0.80, 1.06], sun: '#dfe8ff', k: 1.14, ambient: [0.20, 0.23, 0.34], exposure: 1.18, fog: '#4c6cb0', clear: [0.2, 0.3, 0.55], sky: ['#142c6c', '#1f3c84', '#2c5098', '#4068ac', '#6088c0'], cloud: ['#6c88c4', '#33589c', 0.25], glow: 1, stars: 1, orb: 1 },
    morning: { glow: 0.15, exposure: 1.06 },
  },
  props: {
    tea: { zone: 'a', model: 'tete', scale: SA, at: OA, rot: [0, 38, 0] },
    teb: { zone: 'b', model: 'tete', scale: SB, at: OB, rot: [0, 30, 0] },
    moi: { zone: 'b', at: 'lo', rot: [0, -34, 0], scale: 1.25 },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    to: { zone: 'c', model: 'tete', scale: SC, at: OC, rot: [0, 34, 0], hidden: true },
    tam: { zone: 'c', at: 'tam' },
    hang1: { zone: 'c', scale: 1, at: KE.hang1 }, hang2: { zone: 'c', scale: 1, at: KE.hang2 }, hang3: { zone: 'c', scale: 1, at: KE.hang3 },
    thiep: { zone: 'a', at: 'thiepban', rot: [-12, 0, 0], scale: 1.75, hold: { socket: 'FRONT', offset: [0, 0.03, 0.34] } },
  },
  flocks: [],
  dress: [], butterflies: [],
  scenes: [
    { id: 's1', title: 'Quả thông lạ bên trạm cứu hộ', zone: 'a', light: 'dusk',
      camera: { target: [A + 0.45, 1.14, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.3, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cunkl: { x: A - 1.35, z: 0.4, yaw: 22 }, vet: { x: A - 0.55, z: 0.2, yaw: 12 }, com: { x: A + 0.35, z: 0.1, yaw: -8 }, doozie: { x: A + 1.2, z: -0.05, yaw: -16 }, kiemlamthu: { x: A + 2.15, z: -0.75, yaw: -20 } },
      setup: [['glow', 'tea', 0.15, 0, 0, '#ff8c3c'], luoi('tea'), ...dat('tea', OA, SA, 1, 62), DOMDOM(A + 1)],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Trời sẩm tối. Xe Tin Nóng tắt còi, lăn thật khẽ vào trạm cứu hộ giữa một khu rừng Việt Nam. Cô Kiểm Lâm Thu xách đèn ra đón.',
          do: [['call', 'de'], ['pose', 'kiemlamthu', 'wave', [A + 1.6, 3]], ['delay', 1300, ['pose', 'com', 'wave', [A + 1.0, 2]]], ['delay', 1900, ['pose', 'doozie', 'wave', [A + 1.6, 2]]], ['delay', 2600, ['call', 'de']]] },
        { voice: 'kiemlamthu', speaker: 'Cô Kiểm Lâm Thu', text: 'Chào các cháu! Cô đang vừa nghe radio vừa trông rừng đây. Ban đêm ở trạm, mình đi nhẹ, nói khẽ nhé.',
          focus: { target: [A + 0.45, 0.82, -1.4], yaw: 0, pitch: 5, dist: 2.55, fov: 41, up: 0.05 },
          do: [['walk', 'kiemlamthu', [A + 1.05, -1.0], [A + 0.8, 3], 1.3], ['walk', 'doozie', [A + 2.05, 0.1], [A + 1.2, 1.5], 1.4], ['walk', 'com', [A - 0.85, 0.15], [A + 0.4, 0.8], 1.5], ['walk', 'vet', [A - 1.6, 0.35], [A + 0.2, 1], 1.6], ['walk', 'cunkl', [A - 2.35, 0.45], [A, 1.5], 1.6], ['delay', 900, ['pose', 'kiemlamthu', 'wave', [A + 0.8, 3], true]], ['delay', 700, ['emit', 'notes', 'radio', { ms: 5200, rate: 1.6, area: [0.1, 0.05, 0.05] }]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Suỵt, có tiếng sột soạt! Trên ổ lá kia có cái gì tròn vo, vảy xếp kín mít, y như quả thông khổng lồ!',
          focus: { target: [A + 5.30, 0.52, -0.95], yaw: 0, pitch: 7, dist: 2.1, fov: 41, up: 0.06 },
          do: [['walk', 'doozie', [A + 4.55, -0.25], [A + 5.0, 1.6], 2.8], ['call', 'sotsoat'], ['emit', 'leaves', { at: OA, d: [0, 0.35, 0.1] }, { n: 5 }], ['flap', 'tea/than', 'z', 5, 0.8], ['delay', 2600, ['flap', 'tea/than', 'z', 0, 0]], ['delay', 2300, ['pose', 'doozie', 'gasp', [A + 5.0, 1.6], true]], ['delay', 2300, ['call', 'sotsoat']]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Quả thông khổng lồ biết lăn trong rừng! Quác quác, tớ viết lên bảng rồi phát loa thật to!',
          focus: BANG,
          do: [['walk', 'vet', [A + 2.62, 0.05], [A + 2.9, 3], 2.8], ['walk', 'cunkl', [A + 1.0, 0.45], [A + 2.2, 3], 2.0], ['walk', 'kiemlamthu', [A + 1.7, -0.95], [A + 2.6, 0], 1.3], ['delay', 1900, ['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true]], ['delay', 2100, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 2.7, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, khẽ thôi! Nó nằm im một chỗ mà, có lăn đâu. Mình nhìn kỹ chưa? Hay nhờ cô Thu dẫn đi xem nhé!',
          focus: { target: [A + 1.75, 1.0, -0.4], yaw: 0, pitch: 5, dist: 4.2, fov: 41, up: 0.04 },
          do: [['walk', 'cunkl', [A + 1.75, 0.42], [A + 2.0, 4], 1.6], ['delay', 900, ['pose', 'cunkl', 'pointAt', [A + 2.3, 2.2], true]], ['delay', 2100, ['xu', 1600]], ['delay', 2200, ['sfx', 'oops', 0.5]], ['delay', 3600, ['pose', 'kiemlamthu', 'cheer', [A + 1.8, 3]]]] },
      ] },
    { id: 's2', title: 'Giữ yên lặng ở lối mòn', zone: 'b', light: 'night',
      camera: { target: [B + 0.0, 1.16, -0.5], yaw: 0, pitch: 6, dist: 6.1, fov: 41 }, close: { target: [B - 0.2, 0.92, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { kiemlamthu: { x: B - 2.25, z: 0.05, yaw: 25 }, vet: { x: B - 1.55, z: 0.45, yaw: 18 }, com: { x: B + 1.45, z: 0.15, yaw: -25 }, doozie: { x: B + 2.2, z: 0.3, yaw: -30 }, cunkl: { x: B - 3.05, z: 0.5, yaw: 35 } },
      setup: [['glow', 'teb', 0.18, 0, 0, '#ff8c3c'], luoi('teb'), ...dat('teb', OB, SB, 1, 62), DOMDOM(B), ['show', 'moi']],
      beats: [
        { voice: 'kiemlamthu', speaker: 'Cô Kiểm Lâm Thu', text: 'Mình đứng sau dây, dùng đèn mờ thôi. Kia không phải quả thông đâu. Đó là bạn tê tê, loài thú duy nhất có vảy!',
          do: [['call', 'de'], ['pose', 'kiemlamthu', 'wave', [B - 1.8, 3], true], ['delay', 1700, ['pose', 'kiemlamthu', 'pointAt', [B - 1.3, 1.6], true]], ['delay', 2600, ['pose', 'com', 'gasp', [B + 0.7, 2]]], ['delay', 2900, ['pose', 'doozie', 'gasp', [B + 1.4, 2]]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Bạn ấy cuộn tròn vì... vì tiếng loa của tớ ư? Tớ xin lỗi. Từ giờ tớ tắt loa, nói thầm thôi. Như thế này này...',
          focus: { target: [B - 1.62, 0.84, -0.1], yaw: 0, pitch: 4, dist: 2.7, fov: 41, up: 0.05 },
          do: [['xu', 2200], ['face', 'vet', [B - 1.3, 3]], suyt(0.6), ['delay', 2600, ['pose', 'vet', 'reachTouch', [B - 1.3, 3], true]], ['delay', 3400, ['pose', 'kiemlamthu', 'cheer', [B - 1.8, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Yên lặng một lúc, bạn ấy sẽ biết là không có gì đáng sợ. Bé giữ nút, cả nhóm cùng im thật im nhé!',
          focus: BO, do: [...im('teb'), ...dat('teb', OB, SB, 1, 62)],
          interactive: { type: 'hold', label: '🤫 Giữ yên lặng', hint: '🤫 Giữ nút, nín thở mà nhìn', window: [0.68, 0.87], ms: 5000, focus: BO, drive: keo('teb', OB, SB, 1, 0.35), steps: [{ at: 0.4, hint: '👃 Chiếc mũi thò ra kìa' }], early: '🙂 Bạn ấy còn ngại, im thêm chút nữa nhé!', late: '🍃 Lâu quá có người hắt hơi rồi, thử lại nhé!', doneText: '🌿 Bạn ấy mở ra rồi!',
            onDone: [...cuon('teb', OB, SB, 0.5, 0, 1700), ['turn', 'teb/root', [0, -46, 0], 1700, [0, 0, 0]], ['delay', 1600, ['flap', 'teb/dau', 'y', 5, 0.23]], ['delay', 1600, ['flap', 'teb/d2', 'y', 4, 0.17]]] } },
        { voice: 'kiemlamthu', speaker: 'Cô Kiểm Lâm Thu', text: 'Mũi ló ra trước, rồi tới cái đầu. Bạn ấy đi ăn đêm, đánh hơi tìm mối. Bé rê ống nhòm tìm ba thứ bạn mang theo nhé!',
          focus: BO, do: [...dat('teb', OB, SB, 0, 16), ...tho('teb')],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm tìm ba chỗ', focus: { ...BO, target: [B - 0.86, 0.80, -1.8], dist: 1.6 }, from: [B - 0.75, 1.25, -1.6], targets: [{ at: { at: 'teb/dau', d: [0.13, -0.03, 0.06] }, label: 'Mũi thính' }, { at: { at: 'teb/truocA', d: [0.07, -0.10, 0.05] }, label: 'Vuốt đào' }, { at: { at: 'teb/d2', d: [-0.06, 0, 0.05] }, label: 'Đuôi khỏe' }], doneText: '🎉 Thấy đủ cả ba rồi!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Bạn ấy tới ụ mối rồi! Không có chiếc răng nào, vậy ăn bằng gì? Bé kéo để xem cái lưỡi dài ơi là dài nhé!',
          focus: AN, do: [...im('teb'), luoi('teb'), ...buoc('teb', 17), ['path', 'teb', [OB, [B - 0.4, 0.505, -1.80], AB], 2600, { face: false }], ['delay', 2600, ...buoc('teb', 0).slice(0, 1)], ...buoc('teb', 0).slice(1).map((c) => ['delay', 2600, c]), ['delay', 400, ['call', 'sotsoat']], ['turn', 'teb/luoi', [0, 0, 11], 0]],
          interactive: { type: 'slider', hint: '👅 Kéo cho lưỡi thò ra', from: '👃', to: '👅', focus: { ...AN, target: [B + 0.68, 0.72, -1.8], dist: 1.55 }, drive: [['size', 'teb/luoi', [1, 1, 1], [0.05, 0.6, 0.6]]], steps: [{ at: 0.6, hint: '🐜 Lưỡi dính, chạm là dính ngay', do: [['sfx', 'sip', 0.6]] }], doneText: '😋 Lưỡi dính đầy mối!',
            onDone: [['size', 'moi', 0.12, 700, 1], ['delay', 700, ['hide', 'moi']], ['delay', 500, ['size', 'teb/luoi', [0.05, 0.6, 0.6], 700, [1, 1, 1]]], ['delay', 600, ['sfx', 'sip', 0.5]]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Một đêm ăn cả trăm nghìn con! Ối, cành khô gãy cái “rắc”... Bạn ấy lại cuộn tròn rồi. Áo vảy kia làm bằng gì thế nhỉ?',
          focus: { target: [B - 0.2, 0.86, -1.1], yaw: 0, pitch: 5, dist: 3.4, fov: 41, up: 0.04 },
          do: [['hide', 'moi'], luoi('teb'), ...dat('teb', AB, SB, 0, 16), ['walk', 'vet', [B - 0.95, 0.35], [B - 0.6, 3], 1.4], ['walk', 'com', [B + 0.95, 0.1], [B + 0.5, 2], 1.2], ['delay', 1700, ['call', 'rac']], ...cuon('teb', AB, SB, 0, 1, 1000).map((c) => ['delay', 1900, c]), ['delay', 1900, ['turn', 'teb/root', [0, 46, 0], 1000, [0, 0, 0]]], ['delay', 2900, ['pose', 'vet', 'gasp', [B - 0.6, 3], true]], ['delay', 3000, ['pose', 'doozie', 'gasp', [B + 1.4, 2]]], ['delay', 3900, suyt(0.8)]] },
      ] },
    { id: 's3', title: 'Chiếc áo vảy khổng lồ', zone: 'c', light: 'night',
      camera: { target: [C + 0.2, 1.18, -0.6], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [C + 0.0, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.6, fov: 41 },
      startActors: { vet: { x: C - 2.5, z: 0.3, yaw: 18 }, cunkl: { x: C - 3.25, z: 0.5, yaw: 28 }, doozie: { x: C - 1.75, z: 0.45, yaw: 10 }, com: { x: C + 1.1, z: 0.4, yaw: -20 }, kiemlamthu: { x: C + 1.9, z: -0.25, yaw: -25 } },
      setup: [['glow', 'to', 0.18, 0, 0, '#ff8c3c'], luoi('to'), DOMDOM(C), ...Object.keys(KE).flatMap((k) => [['put', k, KE[k]], ['size', k, 0.5, 0]])],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ ơi, to lên nào... Suỵt, to khe khẽ thôi nhé! Bạn khổng lồ cũng cần yên lặng mới chịu mở ra.',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.6, 2]], suyt(0.6), ...dat('to', OC, SC, 1, 62), ['hide', 'to'], ['delay', 1500, ['show', 'to']], ['delay', 1500, ['size', 'to', 1, 1700, 0.05]], ['delay', 1500, ['sfx', 'whoosh', 0.35]], ['delay', 2600, ['pose', 'com', 'gasp', [C + 0.8, 2]]], ['delay', 2500, ['pose', 'doozie', 'gasp', [C - 1.0, 2]]], ...cuon('to', OC, SC, 1, 0, 3200).map((c) => ['delay', 4200, c]), ['delay', 4200, ['turn', 'to/root', [0, -72, 0], 3200, [0, 0, 0]]], ['delay', 3600, ['pose', 'vet', 'idle', [C - 1.7, 3]]]] },
        { voice: 'kiemlamthu', speaker: 'Cô Kiểm Lâm Thu', text: 'Lưng và đuôi được vảy che kín, còn mặt với bụng thì mềm, không có chiếc vảy nào. Bé rê ống nhòm tìm thử nhé!',
          focus: TO, do: [['size', 'to', 1, 0], ['turn', 'to/root', [0, 0, 0], 0], ...dat('to', OC, SC, 0, -10), ...tho('to', 1.4)],
          interactive: { type: 'soi', hint: '🔍 Tìm chỗ mềm và chỗ cứng', focus: TO, from: [C - 1.6, 1.55, -1.6], targets: [{ at: { at: 'to/dau', d: [0.10, -0.02, 0.15] }, label: 'Mặt mềm', size: 50 }, { at: { at: 'to/than', d: [0.12, -0.27, 0.3] }, label: 'Bụng mềm', size: 50 }, { at: { at: 'to/h2', d: [0, 0.16, 0.25] }, label: 'Vảy cứng', size: 50 }], doneText: '🎉 Tìm đủ rồi, giỏi quá!' } },
        { voice: 'kiemlamthu', speaker: 'Cô Kiểm Lâm Thu', text: 'Vảy bằng chất sừng, giống móng tay của bé. Bé xếp từ phía đuôi lên: hàng sau đè lên hàng trước, như lợp mái ngói!',
          focus: TAM, do: [['walk', 'kiemlamthu', [C + 0.35, -0.3], [C + 0.7, 3], 1.4], ...Object.keys(KE).flatMap((k) => [['put', k, KE[k]], ['size', k, 0.5, 0]])],
          interactive: { type: 'drag', seq: true, hint: '🧩 Kéo từng hàng vảy lên giá', focus: TAM, items: ['hang1', 'hang2', 'hang3'].map((k) => ({ prop: k, to: HANG[k], size: 96, do: [['size', k, 1, 420, 0.5], ['sfx', 'pop', 0.5], ['emit', 'star', { at: HANG[k], d: [0, -0.1, 0.4] }, { n: 5 }]] })), doneText: '🏠 Khít như mái ngói!' } },
        { voice: 'kiemlamthu', speaker: 'Cô Kiểm Lâm Thu', text: 'Mũi vảy nào cũng chĩa về phía đuôi. Giờ bé kéo cho bạn ấy cuộn lại, xem chiếc đuôi quấn ra ngoài che mặt, che bụng nhé!',
          focus: TO, do: [...Object.keys(KE).flatMap((k) => [['put', k, HANG[k]], ['size', k, 1, 0]]), ['walk', 'kiemlamthu', [C + 1.85, -0.25], [C + 1.4, 3], 1.4], ['size', 'to', 1, 0], ['turn', 'to/root', [0, 0, 0], 0], ...im('to'), ...dat('to', OC, SC, 0, -10)],
          interactive: { type: 'slider', hint: '🌰 Kéo cho bạn ấy cuộn lại', from: '🌿', to: '🌰', focus: TO, drive: [...keo('to', OC, SC, 0, 1), ['turn', 'to/root', [0, 72, 0], [0, 0, 0]]], steps: [{ at: 0.5, hint: '🫣 Giấu mặt, giấu bụng', do: [['call', 'sotsoat']] }], doneText: '🌰 Cuộn tại chỗ, nằm im!', onDone: [['emit', 'dust', { at: OC, d: [0.2, 0.05, 0.6] }, { n: 6 }]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Chẳng có quả thông nào, cũng chẳng ai lăn đi đâu! Bạn ấy sợ nên cuộn tròn, nằm im. Đính chính... đính chính khe khẽ...',
          focus: { target: [C - 0.62, 0.92, -0.9], yaw: 0, pitch: 5, dist: 3.4, fov: 41, up: 0.04 },
          do: [['size', 'to', 1, 0], ...dat('to', OC, SC, 1, 54), ['walk', 'vet', [C - 1.12, 0.1], [C - 0.9, 4], 1.4], ['walk', 'com', [C + 0.62, 0.2], [C + 0.2, 3], 1.3], ['delay', 800, ['xu', 1200]], ['delay', 2400, ['pose', 'vet', 'reachTouch', [C - 0.9, 4], true]], ['delay', 2800, suyt(0.6)], ['delay', 3400, ['pose', 'com', 'cheer', [C + 0.2, 3]]]] },
      ] },
    { id: 's4', title: 'Thính Giả Số Một', zone: 'a', light: 'morning',
      camera: { target: [A + 1.35, 1.10, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 1.6, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { com: { x: A + 4.62, z: -0.2, yaw: 12 }, vet: { x: A + 2.75, z: 0.35, yaw: 40 }, cunkl: { x: A + 1.9, z: 0.45, yaw: 30 }, doozie: { x: A - 1.3, z: 0.35, yaw: 22 }, kiemlamthu: { x: A + 1.55, z: -0.95, yaw: 20 } },
      setup: [['glow', 'tea', 0, 0], luoi('tea'), ...dat('tea', OA, SA, 1, 62), ['flap', 'tea/than', 'z', 1.1, 0.22], ['hold', 'com', 'thiep']],
      beats: [
        { voice: 'com', speaker: 'Cốm', text: 'Trời sáng, bạn tê tê về ổ ngủ rồi. Mà nhìn này! Tấm bưu thiếp cháu thấy trên bàn cô Thu có vẽ quả bóng đầy vảy. Giống hệt nhau!',
          focus: { target: [A + 5.15, 0.56, -0.75], yaw: 0, pitch: 6, dist: 2.25, fov: 41, up: 0.09 },
          do: [['pose', 'com', 'holdShow', [A + 4.8, 4], true], ['delay', 1800, ['emit', 'sparkle', 'thiep', { n: 6 }]], ['delay', 1800, ['sfx', 'ding', 0.4]]] },
        { voice: 'kiemlamthu', speaker: 'Cô Kiểm Lâm Thu', text: 'Thính Giả Số Một là cô đây. Bao đêm ngồi trông bạn tê tê khỏe lại, cô mở radio thật nhỏ, nghe Vẹt đưa tin cho đỡ buồn ngủ.',
          focus: { target: [A + 0.52, 0.80, -1.4], yaw: 0, pitch: 6, dist: 2.45, fov: 41, up: 0.06 },
          do: [['walk', 'kiemlamthu', [A + 1.15, -1.0], [A + 0.9, 3], 1.2], ['emit', 'notes', 'radio', { ms: 6000, rate: 1.4, area: [0.1, 0.05, 0.05] }], ['delay', 1100, ['pose', 'kiemlamthu', 'idle', [A + 0.9, 3], true]], ['walk', 'vet', [A + 2.0, 0.0], [A + 1.3, -0.8], 1.3], ['delay', 500, ['walk', 'cunkl', [A + 2.75, 0.45], [A + 1.6, 0], 1.4]], ['delay', 900, ['drop', 'com']], ['delay', 900, ['put', 'thiep', 'thiepban', [-12, 0, 0]]], ['delay', 1000, ['walk', 'com', [A + 2.95, 0.15], [A + 2.0, 1], 1.8]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Là cô ạ... Sáu tấm thiếp, câu nào cháu cũng nhớ. Nhìn tận mắt chưa? Hỏi người biết rõ chưa? Nhờ cô, cháu mới biết nhìn kỹ.',
          focus: { target: [A + 0.72, 0.70, -0.8], yaw: 0, pitch: 8, dist: 2.4, fov: 41, up: 0.07 },
          do: [['drop', 'com'], ['put', 'thiep', 'thiepban', [-12, 0, 0]], ['walk', 'vet', [A + 0.35, -0.55], [A + 0.8, 3], 1.6], ['delay', 1200, ['xu', 2000]], ['delay', 2200, ['pose', 'vet', 'cheer', [A + 0.9, 3], true]], ['delay', 2400, ['emit', 'hearts', { at: [A + 0.75, 1.25, -0.7] }, { ms: 3600, rate: 2, area: [0.35, 0.1, 0.1] }]], ['delay', 1800, ['face', 'kiemlamthu', [A + 0.7, 2]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Vẹt ơi, tin quả thông biết lăn vẫn còn trên bảng kìa! Bé vuốt miếng lau, xóa giúp bạn ấy nhé!',
          do: [['walk', 'vet', [A + 2.78, 0.12], [A + 2.8, 4], 2.4], ['walk', 'kiemlamthu', [A + 0.80, -0.85], [A + 1.2, 3], 1.2], ['walk', 'doozie', [A + 0.0, 0.25], [A + 1.0, 2.5], 1.8], ['walk', 'cunkl', [A + 0.85, 0.42], [A + 1.6, 3], 1.8], ['walk', 'com', [A + 2.08, 0.25], [A + 2.2, 3], 1.6], ['delay', 1700, ['pose', 'doozie', 'pointAt', [A + 1.2, 1.6], true]]],
          interactive: { type: 'erase', doneText: '📰 Tin đã kiểm chứng đây!', onDone: [['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít còn một chỗ sai. Bé nhớ lại bạn tê tê khổng lồ rồi sửa giúp Vẹt nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A + 1.9, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Tê tê có vảy', 'khi sợ thì', 'lăn khắp rừng'], wrongPart: 2, options: ['bay lên cây', 'cuộn tròn, nằm im'], answer: 1, wrong: '🤔 Nhớ lúc bé kéo cho bạn ấy cuộn lại nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'kiemlamthu', speaker: 'Cô Kiểm Lâm Thu', text: 'Trong rừng giờ còn rất ít tê tê. Nếu gặp một bạn đi lạc, bé đứng xa, giữ yên lặng, rồi nhờ người lớn gọi kiểm lâm nhé.',
          focus: { target: [A + 1.25, 0.96, -0.6], yaw: 0, pitch: 5, dist: 3.8, fov: 41, up: 0.04 },
          do: [['face', 'kiemlamthu', [A + 1.2, 3]], ['delay', 500, ['pose', 'kiemlamthu', 'wave', [A + 1.2, 3], true]], ['delay', 2600, ['pose', 'com', 'cheer', [A + 1.8, 3]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Đố bé: thấy ai bán món đồ làm từ thú rừng, mình làm thế nào?',
          do: [['pose', 'cunkl', 'wave', [A + 1.1, 4], true]],
          interactive: { type: 'pick', hint: '🌳 Đồ làm từ thú rừng thì...', options: ['Không mua, không dùng', 'Mua về chơi'], answer: 0, wrong: '🤔 Mình muốn các bạn thú ở lại rừng mà, chọn lại nhé!', doneText: '🌳 Để các bạn thú ở lại rừng!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.1, 4]], ['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Hai câu đố nhỏ thôi, để nhận Thẻ Siêu Lạ số ba mươi lăm nào!',
          do: [['pose', 'com', 'cheer', [A + 1.8, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Khi sợ, tê tê làm gì?', options: ['Phun lửa', 'Cuộn tròn, giấu mặt và bụng', 'Bay lên cây'], answer: 1, praise: 'Đúng rồi! Cuộn tròn tại chỗ, vảy ở ngoài.', hint: 'Nhớ quả bóng vảy khổng lồ nhé!' },
            { q: 'Gặp tê tê đi lạc, bé nên làm gì?', options: ['Bế về nuôi', 'Cho ăn bánh', 'Đứng xa, báo người lớn'], answer: 2, praise: 'Chính xác! Người lớn sẽ gọi kiểm lâm.', hint: 'Nhớ lời cô Kiểm Lâm Thu dặn nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Cô Thu rủ cả nhà tới đại hội kiểm lâm nhí ở Sơn Trà! Ở đó tớ sẽ phát một bản tin thật đúng. Bé đi cùng tớ nhé!',
          focus: { target: [A + 1.45, 0.95, -0.5], yaw: 0, pitch: 5, dist: 4.3, fov: 41, up: 0.04 },
          do: [['walk', 'vet', [A + 2.80, 0.45], [A + 2.3, 4], 1.6], ['delay', 1500, ['pose', 'vet', 'cheer', [A + 2.3, 4], true]], ['delay', 2200, ['pose', 'doozie', 'cheer', [A + 0.3, 3]]], ['delay', 2500, ['pose', 'com', 'cheer', [A + 1.8, 3]]], ['delay', 2800, ['pose', 'kiemlamthu', 'wave', [A + 1.2, 3]]], ['delay', 1300, ['emit', 'confetti', { at: [A + 1.4, 1.9, 0] }, { n: 22, area: [1.2, 0.1, 0.2] }]]] },
      ] },
  ],
};
