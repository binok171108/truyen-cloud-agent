// Chương 33 · Thạch sùng đi trên trần nhà (không keo: đầu lông tí hon áp thật sát thì hút nhau; cuộn đầu ngón là bong). Nguồn: facts/ch33.md
// Ba khu trên một lối đi: a phố đèn lồng, tiệm đèn (x -12,5) · b mái hiên sân trời nhìn thẳng tường (x 0) · c bến hoa đăng, bàn chân sau tấm kính và vòng đèn soi kỹ (x 12,5)
import { tones } from '../shared/sfx.js';
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A + 3.4, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const TUONG = { target: [B + 0.06, 1.70, -2.2], yaw: 0, pitch: -11, dist: 2.9, fov: 41, up: 0.02 };
const RINH = { target: [B - 0.28, 1.50, -2.3], yaw: 0, pitch: -4, dist: 1.85, fov: 40, up: 0.02 };
const KINH = { target: [C - 0.75, 1.30, -1.78], yaw: 0, pitch: 4, dist: 2.7, fov: 41, up: 0.01 };
const LUP = { target: [C + 1.80, 1.30, -1.72], yaw: 0, pitch: 3, dist: 2.35, fov: 41, up: 0.01 };
const CHUM = { target: [A - 1.32, 0.62, -1.45], yaw: 0, pitch: 16, dist: 2.7, fov: 41, up: 0.03 };
const ZW = -2.395, tuong = (x, y) => [B + x, y, ZW], huong = (g) => [90, 0, g];          // thạch sùng nằm trên tường, đầu quay theo góc g
const di = (k, a = 24, hz = 3.2) => [['flap', `${k}/cA`, 'y', a, hz], ['flap', `${k}/cD`, 'y', -a, hz], ['flap', `${k}/cB`, 'y', -a, hz, 0.5], ['flap', `${k}/cC`, 'y', a, hz, 0.5], ['flap', `${k}/duoi1`, 'y', a && 9, hz, 0.25], ['flap', `${k}/dau`, 'y', a && -6, hz, 0.25]];
const nghi = (k, h = 0) => [...di(k, 0), ['flap', `${k}/duoi2`, 'y', 10, 0.35, h], ['flap', `${k}/dau`, 'y', 7, 0.22, h]];   // đứng yên: đuôi đung đưa, đầu ngó nghiêng
// bàn chân khổng lồ = lòng bàn chân + năm ngón, tất cả chung một gốc
const F0 = [C - 0.75, 1.32, -1.815], NG = ['n1', 'n2', 'n3', 'n4', 'n5'], GOC = [172, 131, 90, 49, 8], CHAN = ['gan', ...NG];
const CUON = { g1: 14, g2: 32, g3: 42, g4: 48 }, NGHI = { g1: 6, g2: 10, g3: 15, g4: 26 }, XA = [0, 0.05, -0.24], BAM = [0, -0.05, 0];
const doi = (to, ms = 0, from) => CHAN.map((k) => ['move', k, to, ms, from]);
const gap = (g, a, ms = 0, from) => NG.map((k) => ['turn', `${k}/${g}`, [0, a, 0], ms, from === undefined ? undefined : [0, from, 0]]);
const sang = (l, on, ms = 0) => NG.map((k) => ['size', `${k}/${l}`, on ? 1 : 0.01, ms, on ? 0.01 : 1]);
const treo = [...CHAN.flatMap((k) => [['show', k], ['size', k, 1, 0]]), ...doi(XA), ...NG.map((k) => ['glow', k, 0, 0]), ...Object.entries(NGHI).flatMap(([g, a]) => gap(g, a)), ...['l2', 'l3', 'l4'].flatMap((l) => sang(l, false))];
const bam = [...CHAN.flatMap((k) => [['show', k], ['size', k, 1, 0]]), ...doi(BAM), ...NG.map((k) => ['glow', k, 0.2, 0, 0, '#ffc83c']), ...Object.keys(CUON).flatMap((g) => gap(g, 0)), ...['l2', 'l3', 'l4'].flatMap((l) => sang(l, true))];
const nac = (n) => [1, 2, 3, 4].map((k) => ['size', `nac/k${k}`, k === n ? 1 : 0.002, 0]);
const sangNac = (n) => [['size', `nac/k${n - 1}`, 0.002, 260, 1], ['size', `nac/k${n}`, 1, 620, 0.12], ['sfx', 'whoosh', 0.4], ['emit', 'star', { at: 'lup', d: [0, 0, 0.3] }, { n: 5, area: [0.5, 0.5, 0.1] }]];
const SX = [C + 1.44, C + 1.80, C + 2.16], soiCho = (i) => [SX[i], 1.60, -1.67], soiNha = (i) => [SX[i] + [0.05, -0.02, -0.05][i], 1.20, -1.62];
const keoSoi = (i) => ({ prop: `soi${i + 1}`, to: soiCho(i), size: 80, grab: [-0.02, -0.12, 0], do: [['size', `soi${i + 1}/sang`, 1, 320, 0.05], ['sfx', 'pop'], ['emit', 'star', { at: soiCho(i), d: [0, 0, 0.2] }, { n: 5 }]] });
export const CHAPTER_SCRIPT = {
  n: 33, id: 'dongvatla-ch33', v: 1, icon: '🦎', title: 'Thạch sùng đi trên trần nhà',
  lesson: 'Chân thạch sùng không có keo. Lông tí hon áp thật sát tường thì hai bên hút nhau. Muốn đi tiếp, bạn ấy cuộn đầu ngón lên.',
  cast: [['bacden', 'Bác Đèn Lồng', 1.13]],
  calls: { chac: ({ now }) => { if (!now) for (let i = 0; i < 5; i++) tones([[0, 1500], [0.4, 2300], [1, 1200]], { at: i * 0.17, d: 0.06, a: 0.005, v: 0.16, type: 'square' }); } },   // tiếng "chắc, chắc, chắc"
  moods: {
    golden: { glow: 1, tint: [0.88, 0.96, 1.12], ambient: [0.12, 0.145, 0.23], sky: ['#4a94da', '#68b0e6', '#98cbea', '#f0d6c0', '#ffc69a'] }, morning: { glow: 0.95, tint: [0.92, 0.98, 1.08], ambient: [0.12, 0.15, 0.22] },
    dusk: { glow: 1, tint: [0.86, 0.85, 1.02], sky: ['#34509f', '#4c68b8', '#7884cc', '#c49cc4', '#ffb8a0'], fog: '#b0a8d4', stars: 0.6, orb: 1 },
    night: { tint: [0.84, 0.86, 1.0], sun: '#eceeff', k: 1.06, ambient: [0.18, 0.20, 0.32], exposure: 1.04, fog: '#5c78bc', glow: 1, sky: ['#162c74', '#1f3c8c', '#2c50a2', '#456cb4', '#6c8ccc'] },
  },
  props: {
    tsa: { zone: 'a', model: 'thachsung', scale: 2.2, at: [A + 2.6, 1.903, -0.98], rot: [180, 180, 0], hidden: true },
    nap: { zone: 'a', at: 'ghe', rot: [0, 20, 0], scale: 1.12 },
    tsb1: { zone: 'b', model: 'thachsung', scale: 2.0, at: tuong(-0.82, 1.25), rot: huong(24) },
    tsb2: { zone: 'b', model: 'thachsung', scale: 1.8, at: tuong(1.10, 1.28), rot: huong(90) },
    tsb3: { zone: 'b', model: 'thachsung', scale: 1.7, at: [B + 0.30, 2.237, -1.98], rot: [180, 200, 0] },
    tsb4: { zone: 'b', model: 'thachsung', scale: 1.5, at: tuong(-1.0, 1.97), rot: huong(-28) },
    muoi: { zone: 'b', scale: 1.5, at: [B - 0.13, 1.47, ZW + 0.01], rot: [90, 0, 200] },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    gan: { zone: 'c', scale: 2.7, at: F0, hidden: true },
    ...Object.fromEntries(NG.map((k, i) => [k, { zone: 'c', model: 'ngon', scale: [2.45, 2.65, 2.75, 2.65, 2.4][i], at: F0, rot: [0, 0, GOC[i]], hidden: true }])),
    tamkinh: { zone: 'c', at: [C - 0.75, 1.375, -1.765] },
    suong: { zone: 'c', at: [C - 0.75, 1.375, -1.755] },
    nac: { zone: 'c', scale: 4.35, at: [C + 1.80, 0.65, -1.60], hidden: true },
    mattuong: { zone: 'c', at: [C + 1.80, 1.30, -1.72], hidden: true },
    soi1: { zone: 'c', model: 'soi', at: soiNha(0), hidden: true, off: ['sang'] }, soi2: { zone: 'c', model: 'soi', at: soiNha(1), hidden: true, off: ['sang'] }, soi3: { zone: 'c', model: 'soi', at: soiNha(2), hidden: true, off: ['sang'] },
  },
  dress: [], butterflies: [],
  scenes: [
    { id: 's1', title: 'Phố đèn lồng lên đèn', zone: 'a', light: 'golden',
      camera: { target: [A + 0.45, 1.20, -0.5], yaw: 0, pitch: 5, dist: 6.4, fov: 41 }, close: { target: [A + 0.4, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cunkl: { x: A - 1.75, z: 0.25, yaw: 25 }, vet: { x: A - 0.85, z: 0.15, yaw: 14 }, com: { x: A + 0.1, z: 0.05, yaw: -6 }, doozie: { x: A + 1.0, z: 0.15, yaw: -14 }, bacden: { x: A + 2.1, z: -0.25, yaw: -20 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Kính coong! Xe Tin Nóng dừng giữa phố đèn lồng Hội An, trước một ngôi nhà cổ tường vàng. Bác Đèn Lồng bước ra đón cả đội.',
          do: [['pose', 'bacden', 'wave', [A + 1.6, 3]], ['delay', 1200, ['pose', 'doozie', 'wave', [A + 1.6, 2]]], ['delay', 1800, ['pose', 'com', 'cheer', [A + 0.6, 3]]], ['delay', 2400, ['bay', 1400]]] },
        { voice: 'bacden', speaker: 'Bác Đèn Lồng', text: 'Chào các cháu! Tre ngâm nước muối, phơi khô, vót thành nan, rồi căng lụa lên là ra chiếc đèn này. Vào hiên chơi với bác!',
          focus: { target: [A + 1.6, 1.02, -0.6], yaw: 0, pitch: 4, dist: 4.0, fov: 41, up: 0.05 },
          do: [['pose', 'bacden', 'pointAt', [A + 1.2, 1.4], true], ['delay', 2600, ['pose', 'bacden', 'cheer', [A + 1.8, 3], true]], ['delay', 1200, ['pose', 'doozie', 'gasp', [A + 1.4, 2]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Suỵt, nhìn lên kìa! Có bạn nhỏ xíu chạy trên trần hiên, lưng chúc xuống đất mà chẳng rơi!',
          focus: { target: [A + 1.15, 1.15, -0.6], yaw: 0, pitch: -8, dist: 3.35, fov: 42, up: 0.03 },
          do: [['walk', 'bacden', [A + 2.7, -0.35], [A + 1.8, 2], 1.4], ['show', 'tsa'], ...di('tsa', 26, 4), ['path', 'tsa', [[A + 2.75, 1.903, -0.98], [A + 1.75, 1.903, -0.95]], 1700, { face: false, ease: false }], ['delay', 1700, ['path', 'tsa', [[A + 1.75, 1.903, -0.95], [A + 1.25, 1.903, -0.95]], 1500, { face: false }]], ...di('tsa', 0).map((c) => ['delay', 3200, c]), ['delay', 700, ['pose', 'doozie', 'pointAt', [A + 1.4, 1.6], true]], ['delay', 1500, ['pose', 'com', 'gasp', [A + 0.6, 2]]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Thạch sùng bôi keo vào chân! Tớ viết lên Bảng Tin, rồi xin một ít keo để tập đi trên trần!',
          focus: BANG,
          do: [['hide', 'tsa'], ['walk', 'doozie', [A + 0.75, -0.25], [A + 1.6, 2], 1.6], ['walk', 'bacden', [A + 1.75, -0.75], [A + 2.4, 2], 1.4], ['walk', 'vet', [A + 2.85, 0.35], [A + 3.1, 3], 2.6], ['delay', 1900, ['pose', 'vet', 'pointAt', [A + 3.5, 1.2], true]], ['delay', 2100, ['kinh', 've']], ['delay', 3700, ['loa', 2600, [A + 2.95, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, đừng leo trèo nhé! Với lại chân bôi keo thì dính cứng một chỗ, sao bạn ấy chạy nhanh thế được? Cậu nhìn kỹ chưa?',
          do: [['walk', 'cunkl', [A + 1.85, 0.4], [A + 2.1, 4], 2.2], ['walk', 'vet', [A + 2.75, 0.4], [A + 2.5, 4], 1.4], ['delay', 1800, ['pose', 'cunkl', 'pointAt', [A + 2.3, 2.2], true]], ['delay', 2800, ['xu', 1800]], ['delay', 2900, ['sfx', 'oops']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Bác ơi, nhà bác có nhiều bạn thạch sùng không ạ? Bác cho tụi cháu xem tận mắt nhé!',
          focus: { target: [A + 1.15, 0.90, -0.4], yaw: 0, pitch: 5, dist: 4.0, fov: 41, up: 0.05 },
          do: [['walk', 'com', [A + 0.95, 0.45], [A + 1.1, 3], 1.5], ['walk', 'doozie', [A + 0.15, 0.1], [A + 0.7, 3], 1.4], ['delay', 900, ['pose', 'com', 'cheer', [A + 1.1, 3], true]], ['delay', 2400, ['pose', 'bacden', 'wave', [A + 1.7, 3]]]] },
      ] },
    { id: 's2', title: 'Bốn bạn đi săn quanh ngọn đèn', zone: 'b', light: 'dusk',
      camera: { target: [B + 0.1, 1.26, -0.6], yaw: 0, pitch: 4, dist: 6.0, fov: 41 }, close: { target: [B + 0.1, 0.92, -0.5], yaw: 0, pitch: 5, dist: 4.3, fov: 41 },
      startActors: { bacden: { x: B - 1.35, z: -0.05, yaw: 24 }, vet: { x: B - 0.45, z: 0.3, yaw: 10 }, com: { x: B + 1.35, z: 0.1, yaw: -20 }, doozie: { x: B + 2.15, z: 0.2, yaw: -28 }, cunkl: { x: B - 2.25, z: 0.35, yaw: 32 } },
      setup: [...nghi('tsb1'), ...nghi('tsb2', 0.3), ...nghi('tsb3', 0.6), ...nghi('tsb4', 0.8), ['flap', 'muoi/glassycanh', 'x', 16, 9], ['emit', 'motes', { at: 'den', d: [0, 0, 0.1] }, { loop: true, rate: 4, area: [0.4, 0.3, 0.1] }]],
      beats: [
        { voice: 'bacden', speaker: 'Bác Đèn Lồng', text: 'Ở đây nhiều người gọi bạn ấy là thằn lằn. Đèn gọi muỗi tới, bạn ấy ra rình. Mình đứng yên, nói khẽ, không đuổi nhé.',
          do: [['pose', 'bacden', 'pointAt', [B - 0.7, 1.2], true], ['delay', 3000, ['pose', 'bacden', 'wave', [B - 1.0, 3], true]], ['delay', 1300, ['pose', 'com', 'gasp', [B + 0.9, 2]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Tối nay có mấy bạn đi săn nhỉ? Bé rê ống nhòm lên tường rồi lên trần, tìm đủ bốn bạn giúp tớ nhé!',
          focus: TUONG, do: [['pose', 'com', 'inspectGlasses', [B + 1.0, 2]]],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm tìm bốn bạn', focus: TUONG, from: tuong(0.1, 1.0), targets: [{ at: 'tsb1/than', label: 'Một', size: 46 }, { at: 'tsb4/than', label: 'Hai', size: 44 }, { at: 'tsb3/than', label: 'Ba, trên trần', size: 44 }, { at: 'tsb2/than', label: 'Bốn', size: 46 }], doneText: '🦎 Đủ bốn bạn rồi!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Chắc, chắc, chắc! Bạn ấy gọi nhau đấy! Rồi chạy tót từ tường lên trần. Tường sạch bong, đâu có vệt keo nào!',
          focus: { target: [B + 0.85, 1.78, -2.1], yaw: 0, pitch: -18, dist: 2.5, fov: 42, up: 0.02 },
          do: [['call', 'chac'], ...di('tsb2', 26, 4).map((c) => ['delay', 1500, c]), ['delay', 1500, ['path', 'tsb2', [tuong(1.10, 1.28), tuong(1.10, 1.92)], 1300, { face: false }]], ['delay', 2850, ['put', 'tsb2', [B + 1.10, 2.237, -1.98], [180, -90, 0], 520, 0]], ['delay', 3420, ['path', 'tsb2', [[B + 1.10, 2.237, -1.98], [B + 1.10, 2.237, -1.72]], 800, { face: false }]], ...nghi('tsb2', 0.3).map((c) => ['delay', 4500, c]), ['delay', 1200, ['pose', 'doozie', 'gasp', [B + 1.6, 2]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Có muỗi cạnh đèn kìa. Bé giữ nút cho bạn ấy nhích thật khẽ, tới vạch xanh thì thả tay để bạn ấy chụp!',
          focus: RINH, do: [['put', 'tsb2', [B + 1.10, 2.237, -1.72], [180, -90, 0], 0], ['show', 'muoi'], ...nghi('tsb1')],
          interactive: { type: 'hold', label: '👇 Giữ để nhích', hint: '🤫 Nhích khẽ, tới vạch xanh thì thả', window: [0.6, 0.92], ms: 3000, focus: RINH, during: [['turn', 'tsb1/duoi3', [0, 14, 0], 220, [0, -14, 0]]], duringMs: 700, drive: [['path', 'tsb1', [tuong(-0.82, 1.25), tuong(-0.51, 1.39)], null, { face: false }], ['turn', 'tsb1/cA', [0, 20, 0], [0, -14, 0]], ['turn', 'tsb1/cD', [0, -20, 0], [0, 14, 0]], ['turn', 'tsb1/cB', [0, 18, 0], [0, -14, 0]], ['turn', 'tsb1/cC', [0, -18, 0], [0, 14, 0]]], early: '🙂 Còn xa lắm, nhích thêm chút nhé!', late: '😮 Vội quá, muỗi giật mình! Thử lại nhé!', doneText: '😋 Hụp! Bớt một con muỗi!',
            onDone: [['turn', 'tsb1/ham', [0, 0, -26], 120], ['path', 'tsb1', [tuong(-0.51, 1.39), tuong(-0.40, 1.435)], 160, { face: false }], ['delay', 170, ['hide', 'muoi']], ['delay', 200, ['turn', 'tsb1/ham', [0, 0, 0], 130, [0, 0, -26]]], ['delay', 180, ['sfx', 'pop']], ['delay', 260, ['fx', { at: 'tsb1/dau', d: [0, 0, 0.1] }]]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Hụp một cái, gọn ơ! Mà... không có keo thì bạn ấy bám bằng gì nhỉ? Tớ phải soi bàn chân ấy thật gần mới được!',
          focus: { target: [B - 0.1, 0.98, -0.6], yaw: 0, pitch: 4, dist: 4.7, fov: 41, up: 0.05 },
          do: [['hide', 'muoi'], ['put', 'tsb1', tuong(-0.40, 1.435), huong(24), 0], ['walk', 'vet', [B - 0.15, 0.4], [B, 4], 1.3], ['delay', 1100, ['pose', 'vet', 'inspectGlasses', [B + 0.4, 2.5], true]], ['delay', 3600, ['bay', 1500]], ['delay', 1800, ['pose', 'bacden', 'cheer', [B - 0.8, 3]]]] },
      ] },
    { id: 's3', title: 'Bàn chân sau tấm kính', zone: 'c', light: 'night',
      camera: { target: [C + 0.1, 1.26, -0.6], yaw: 0, pitch: 5, dist: 6.3, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.45, z: 0.1, yaw: 15 }, com: { x: C - 1.55, z: 0.45, yaw: 12 }, bacden: { x: C + 0.60, z: -0.65, yaw: -10 }, doozie: { x: C + 2.45, z: 0.3, yaw: -28 }, cunkl: { x: C + 3.2, z: 0.15, yaw: -34 } },
      setup: [['fade', 'tamkinh', 0.55, 0], ...nac(1), ['show', 'nac'], ['size', 'nac', 0.02, 0], ...treo, ...CHAN.map((k) => ['hide', k]), ['emit', 'firefly', [C + 0.5, 0.6, -4.5], { loop: true, rate: 2, area: [4, 0.4, 1] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ ơi, tớ cầm đúng đầu rồi nhé! Phóng to một bàn chân sau tấm kính, quác quác, to lên nào!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.9, 2]], ['delay', 1200, ['loa', 2400, [C - 1.7, 3]]], ...CHAN.map((k) => ['delay', 2400, ['size', k, 1, 1500, 0.04]]), ['delay', 2350, ['sfx', 'whoosh']], ['delay', 3300, ['size', 'nac', 1, 1200, 0.02]], ['delay', 3900, ['fx', { at: 'chan', d: [0, 0.3, 0.3] }]], ['delay', 3700, ['pose', 'com', 'gasp', [C - 1.1, 2]]], ['delay', 3900, ['pose', 'doozie', 'gasp', [C + 1.9, 2]]]] },
        { voice: 'bacden', speaker: 'Bác Đèn Lồng', text: 'Đây là mô hình, mình đang nhìn từ dưới bàn chân. Kính còn đọng sương, ướt thì bạn ấy dễ trượt. Bé lau khô giúp bác!',
          focus: KINH, do: [...treo, ['size', 'nac', 1, 0], ...NG.map((k, i) => ['flap', `${k}/g4`, 'y', 7, 0.45, i * 0.17]), ['pose', 'bacden', 'wave', [C + 0.4, 3], true]],
          interactive: { type: 'swipe', hint: '🧽 Vuốt qua lại cho kính khô', at: 'kinh_to', size: 230, need: 1100, focus: KINH, drive: [['fade', 'suong', 0, 1]], during: [['sfx', 'whoosh', 0.25], ['emit', 'drops', { at: 'kinh_to', d: [0, 0, 0.15] }, { n: 4, area: [0.7, 0.4, 0.02] }]], duringMs: 420, doneText: '✨ Kính khô và sạch bong!', onDone: [['hide', 'suong'], ['emit', 'sparkle', { at: 'kinh_to', d: [0, 0, 0.1] }, { n: 10, area: [0.8, 0.5, 0.02] }]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Bé kéo cho bàn chân đặt xuống rồi ấn vào kính nhé. Kéo nhẹ một chút nữa là bám, chỗ chạm sát sẽ sáng lên!',
          focus: KINH, do: [['hide', 'suong'], ...treo, ...NG.map((k) => ['flap', `${k}/g4`, 'y', 0])],
          interactive: { type: 'slider', hint: '🦎 Kéo cho bàn chân ấn xuống', from: '✋', to: '💛', focus: KINH, drive: [...CHAN.map((k) => ['move', k, [0, 0, 0], XA]), ...Object.entries(NGHI).flatMap(([g, a]) => NG.map((k) => ['turn', `${k}/${g}`, [0, 0, 0], [0, a, 0]]))], steps: [{ at: 0.55, hint: '👇 Ấn thêm chút nữa' }], doneText: '💛 Kéo nhẹ xuống là bám chắc!',
            onDone: [...doi(BAM, 800, [0, 0, 0]), ...NG.map((k) => ['delay', 400, ['glow', k, 0.2, 700, 0, '#ffc83c']]), ...['l2', 'l3', 'l4'].flatMap((l, i) => sang(l, true, 380).map((c) => ['delay', 260 + i * 260, c])), ['delay', 700, ['sfx', 'ding']], ['delay', 900, ['fx', { at: 'chan', d: [0, 0.2, 0.2] }]]] } },
        { voice: 'bacden', speaker: 'Bác Đèn Lồng', text: 'Dưới ngón chân có hàng nếp mềm. Trên nếp là thảm lông bé tí, nhiều không đếm xuể. Bé xoay để soi từng nấc nhé!',
          focus: LUP, do: [...bam, ['show', 'nac'], ['size', 'nac', 1, 0], ...nac(1)],
          interactive: { type: 'spin', hint: '🔍 Nấc một: đầu ngón chân', at: 'lup', size: 220, turns: 3.4, focus: LUP, steps: [{ at: 0.28, hint: '🔍 Nấc hai: hàng nếp có lông', do: sangNac(2) }, { at: 0.56, hint: '🔍 Nấc ba: từng sợi lông cong', do: sangNac(3) }, { at: 0.84, hint: '🔍 Nấc bốn: đầu lông chẻ nhỏ', do: sangNac(4) }], doneText: '🔬 Đầu lông xòe như cái xẻng!', onDone: [['fx', { at: 'lup', d: [0, 0.3, 0.3] }]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Vàng vàng phía trên là mặt tường phóng thật to. Bé kéo ba sợi lông áp sát vào, xem chỗ chạm nhau có gì nào!',
          focus: LUP, do: [...nac(4), ['size', 'nac', 0.002, 300, 1], ['delay', 300, ['hide', 'nac']], ['show', 'mattuong'], ...[1, 2, 3].flatMap((i) => [['show', `soi${i}`], ['size', `soi${i}`, 1, 500, 0.1]])],
          interactive: { type: 'drag', hint: '👆 Kéo lông áp sát mặt tường', focus: LUP, items: [keoSoi(0), keoSoi(1), keoSoi(2)], doneText: '💛 Áp thật sát là hút nhau!', onDone: [['sfx', 'ding'], ['fx', { at: 'lup', d: [0, 0.3, 0.3] }]] } },
        { voice: 'bacden', speaker: 'Bác Đèn Lồng', text: 'Áp sát thì hai bên hút nhau chút xíu. Rất nhiều sợi cùng hút là bám chắc. Muốn đi tiếp? Bé cuộn đầu ngón lên xem!',
          focus: KINH, do: [...bam, ...[0, 1, 2].flatMap((i) => [['show', `soi${i + 1}`], ['put', `soi${i + 1}`, soiCho(i), null, 0], ['show', `soi${i + 1}/sang`]])],
          interactive: { type: 'slider', hint: '🌀 Kéo để cuộn từ đầu ngón', from: '🐾', to: '🌀', focus: KINH, steps: [
            { at: 0.10, hint: '🌀 Đầu ngón cong lên trước', do: [...sang('l4', false, 240), ...NG.map((k) => ['glow', k, 0, 900, 0.2, '#ffc83c']), ...gap('g4', CUON.g4, 420, 0), ['sfx', 'pop', 0.5]] },
            { at: 0.36, hint: '🌀 Rồi tới giữa ngón', do: [...sang('l3', false, 240), ...gap('g3', CUON.g3, 420, 0), ['sfx', 'pop', 0.5]] },
            { at: 0.62, hint: '🌀 Từng hàng bong ra', do: [...sang('l2', false, 240), ...gap('g2', CUON.g2, 420, 0), ['sfx', 'pop', 0.5]] },
            { at: 0.88, do: [...gap('g1', CUON.g1, 420, 0), ...doi(XA, 700, BAM), ['sfx', 'whoosh', 0.4]] }], doneText: '🐾 Bong ra nhẹ tênh!', onDone: [['fx', { at: 'chan', d: [0, 0.3, 0.3] }]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Cong đầu ngón là nhấc chân, nhanh như chớp! Chẳng có giọt keo nào, chỉ có lông tí hon. Đính chính, đính chính! Về sửa tin thôi!',
          focus: { target: [C - 1.15, 1.02, -0.7], yaw: 0, pitch: 4, dist: 4.3, fov: 41, up: 0.05 },
          do: [...treo, ...NG.map((k, i) => ['flap', `${k}/g4`, 'y', 9, 0.5, i * 0.17]), ['walk', 'vet', [C - 2.15, 0.35], [C - 1.9, 4], 1.4], ['delay', 1300, ['xu', 1200]], ['delay', 3000, ['loa', 2400, [C - 1.9, 4]]], ['delay', 2600, ['pose', 'com', 'clap', [C - 1.2, 3]]], ['delay', 2800, ['pose', 'bacden', 'cheer', [C + 0.4, 3]]]] },
      ] },
    { id: 's4', title: 'Sáng sớm ở tiệm đèn lồng', zone: 'a', light: 'morning',
      camera: { target: [A + 1.35, 1.16, -0.5], yaw: 0, pitch: 5, dist: 6.0, fov: 41 }, close: { target: [A + 1.6, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.85, z: 0.2, yaw: 10 }, com: { x: A + 1.85, z: 0.35, yaw: 12 }, cunkl: { x: A + 1.0, z: 0.4, yaw: 18 }, doozie: { x: A + 0.1, z: 0.15, yaw: 22 }, bacden: { x: A + 2.2, z: -0.7, yaw: 5 } },
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Lọ keo trên bảng là do tớ tưởng tượng ra đấy! Bé lau sạch dòng tin nhầm giúp tớ nhé!',
          do: [['pose', 'vet', 'pointAt', [A + 3.5, 1.2], true], ['delay', 800, ['pose', 'com', 'cheer', [A + 2.1, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin đã kiểm chứng đây!', onDone: [['pose', 'vet', 'cheer', [A + 2.9, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít còn một chỗ sai. Bé chạm vào đó, rồi chọn điều mình vừa soi thấy sau tấm kính nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A + 2.2, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Thạch sùng', 'bám trần nhà nhờ', 'bôi keo'], wrongPart: 2, options: ['giác hút', 'lông tí hon'], answer: 1, wrong: '🤔 Nhớ lại bốn nấc trong vòng đèn nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'bacden', speaker: 'Bác Đèn Lồng', text: 'Bạn ấy ăn bớt muỗi cho nhà bác. Còn bác thì đậy chum nước, muỗi khỏi vào đẻ trứng. Bé kéo nắp đậy giúp bác nhé!',
          focus: CHUM, do: [['walk', 'bacden', [A - 0.15, -0.75], [A - 0.6, 2], 1.8], ['walk', 'doozie', [A + 0.35, 0.3], [A - 0.2, 2], 1.4]],
          interactive: { type: 'drag', hint: '🪣 Kéo nắp gỗ đậy chum', focus: CHUM, items: [{ prop: 'nap', to: 'chum', rot: [0, 0, 0], size: 110, goalSize: 90, do: [['sfx', 'step', 0.6], ['fx', { at: 'chum', d: [0, 0.2, 0.2] }]] }], doneText: '🪣 Chum đậy kín rồi!', onDone: [['pose', 'bacden', 'clap', [A - 0.5, 3]]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Đố bé: tối nay thấy thạch sùng bò trên tường nhà mình, bé sẽ làm gì nào?',
          do: [['put', 'nap', 'chum', [0, 0, 0], 0], ['walk', 'bacden', [A + 2.3, -0.7], [A + 2.2, 3], 2.0], ['walk', 'cunkl', [A + 1.1, 0.55], [A + 1.2, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A + 1.2, 4], true]]],
          interactive: { type: 'pick', hint: '🦎 Gặp thạch sùng thì sao?', options: ['Đứng yên ngắm', 'Rượt theo túm đuôi'], answer: 0, wrong: '🤔 Sợ quá bạn ấy bỏ lại đuôi, mọc lại mệt lắm!', doneText: '👀 Đứng yên ngắm là vui nhất!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.2, 4]], ['pose', 'vet', 'cheer', [A + 2.9, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Hai câu đố nữa thôi là Thẻ Siêu Lạ số ba mươi ba về tay bé rồi!',
          do: [['pose', 'com', 'cheer', [A + 1.9, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Nhờ đâu thạch sùng bám được trần nhà?', options: ['Bôi keo vào chân', 'Đi giày nam châm', 'Lông tí hon áp thật sát'], answer: 2, praise: 'Đúng rồi! Áp thật sát thì hai bên hút nhau.', hint: 'Nhớ ba sợi lông bé kéo lên mặt tường nhé!' },
            { q: 'Muốn nhấc chân, thạch sùng làm gì?', options: ['Cuộn đầu ngón lên', 'Xịt nước', 'Nhờ bạn kéo'], answer: 0, praise: 'Chính xác! Đầu ngón cong lên là bong ra.', hint: 'Nhớ lúc các vệt sáng tắt dần nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ số ba mươi ba đây! Ủa, có người vừa kể trong rừng khộp có chiếc vòi khổng lồ biết hút nước? Vòi nhà ai để quên thế nhỉ? Lên xe!',
          do: [['put', 'nap', 'chum', [0, 0, 0], 0], ['walk', 'vet', [A + 1.95, 0.75], [A + 2.0, 4], 1.5], ['walk', 'com', [A + 2.75, -0.05], [A + 2.3, 3], 1.4], ['delay', 1500, ['loa', 3000, [A + 2.0, 4]]], ['delay', 3600, ['pose', 'doozie', 'gasp', [A + 0.6, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1.4, 1.4, 0.4] }, { n: 24, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
