// Chương 5 · Tôm tít, võ sĩ đấm siêu tốc (cơ ép mảnh yên ngựa như lò xo, nhả chốt là bật; bong bóng xẹp làm tiếng "tách" thứ hai). Nguồn: facts/ch05.md
// Ba khu trên một lối đi: a cầu cảng lặn có màn hình máy quay (x -12,5) · b đáy cát có hang chữ U (x 0) · c sân khấu vỏ sò quạt (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A + 3.1, 0.76, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const GAP = 122, S_ = (k, s) => { const c = Math.cos(k), n = Math.sin(k); return s === 'x' ? ([x, y, z]) => [x, y * c - z * n, y * n + z * c] : ([x, y, z]) => [x * c + z * n, y, -x * n + z * c]; };
// tôm khổng lồ: chỗ đứng, độ nghiêng, và điểm (x,y,z) trên mình tôm đổi ra ngoài đời
const T = { at: [C - 0.66, 0.25, -1.78], s: 6, rx: 8, ry: -10 }, rad = Math.PI / 180;
const W3 = (p, d = [0, 0, 0]) => { const q = S_(T.ry * rad, 'y')(S_(T.rx * rad, 'x')(p.map((v) => v * T.s))); return q.map((v, i) => +(v + T.at[i] + d[i]).toFixed(3)); };
const CHAM = W3([0.2465, 0.068, 0.046]);                                   // chỗ chùy chạm vỏ ốc
const HANG = { target: [B - 0.62, 0.40, -1.2], yaw: 0, pitch: 9, dist: 2.75, fov: 40, up: 0.03 };
const TOM = { target: [B + 0.30, 0.24, -1.1], yaw: 0, pitch: 9, dist: 1.45, fov: 40, up: 0.03 };
const TAY = { target: W3([0.130, 0.116, 0.046]), yaw: 0, pitch: 10, dist: 1.75, fov: 40, up: 0.02 };
const DAM = { target: W3([0.185, 0.116, 0.046]), yaw: 0, pitch: 9, dist: 2.45, fov: 40, up: 0.02 };
const MAT = { target: W3([0.118, 0.178, 0.02]), yaw: 0, pitch: 7, dist: 1.9, fov: 40, up: 0.01 };
const song = (k) => [...[1, 2, 3, 4, 5].map((i) => ['flap', `${k}/boi${i}`, 'z', 17, 0.9, i * 0.18]), ['flap', `${k}/rauA`, 'z', 5, 0.42], ['flap', `${k}/rauB`, 'z', 5, 0.33, 0.3], ['flap', `${k}/matA`, 'y', 16, 0.21], ['flap', `${k}/matB`, 'y', 16, 0.16, 0.4]];
const di = (k, a = 14, hz = 2.6) => [1, 2, 3].flatMap((i) => [['flap', `${k}/chan${i}A`, 'z', a, hz, i * 0.33], ['flap', `${k}/chan${i}B`, 'z', a, hz, i * 0.33 + 0.5]]);
const gap = (k, ms = 700) => [['turn', `${k}/tayA`, [0, 0, 0], ms], ['size', `${k}/yenA`, 1, ms], ['move', `${k}/chotA`, [0, 0, 0], ms]];   // gập càng, khóa chốt lại
const CUA = [B - 0.71, 0.03, -1.35], RA = [B + 0.15, 0, -1.10];             // chỗ tôm nằm trong hang · chỗ tôm đứng khi ra ngoài
export const CHAPTER_SCRIPT = {
  n: 5, id: 'dongvatla-ch05', v: 1, icon: '🥊', title: 'Tôm tít, võ sĩ đấm siêu tốc',
  lesson: 'Tôm tít ép mảnh vỏ yên ngựa như lò xo, nhả chốt là càng bật. Bong bóng xẹp kêu thêm một tiếng tách!',
  cast: [['kinhlan', 'Chú Mắt Kính Lặn', 1.15]],
  props: {
    tomm: { zone: 'a', model: 'tomtit', scale: 1.45, at: [A - 1.60, 0.72, -1.26] },
    vocm: { zone: 'a', model: 'voc', scale: 1.0, at: [A - 1.18, 0.72, -1.19] },
    thiep: { zone: 'a', at: [A + 0.2, 0.40, 0.76], rot: [-8, 0, 0], hidden: true, scale: 1.5 },
    dauvay: { zone: 'a', at: [A + 0.29, 0.36, 0.785], rot: [-8, 0, 0], hidden: true, scale: 1.15 },
    tom: { zone: 'b', model: 'tomtit', scale: 1.7, at: CUA, rot: [0, -30, 0] },
    voc: { zone: 'b', scale: 1.6, at: [B + 0.655, 0, -1.02] },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    tol: { zone: 'c', model: 'tomtit', scale: T.s, at: T.at, rot: [T.rx, T.ry, 0], hidden: true },
    dich: { zone: 'c', model: 'voc', scale: 4, at: [CHAM[0] + 0.21, 0.365, CHAM[2]] },
    bong: { zone: 'c', scale: 0.17, at: [CHAM[0] - 0.17, CHAM[1] + 0.05, CHAM[2] + 0.10], hidden: true },
    mau12: { zone: 'c', scale: 0.33, at: W3([0.119, 0.1735, 0.0245], [0, 0, 0.16]), off: ['m1', 'm2', 'm3', 'm4'] },
  },
  moods: { day: { glow: 0.95 }, golden: { glow: 0.95 } },
  flocks: [{ model: 'chim', at: [A + 1, 5.0, -14], r: [9, 0.6, 2], n: 5, v: 0.7, s: 1.4, kind: 'fly' }, { model: 'ca1', at: [B - 1, 2.0, -3.9], r: [3.2, 0.22, 0.6], n: 14, v: 0.5, s: 1.0 }, { model: 'ca2', at: [B + 4.5, 1.6, -4.6], r: [2.6, 0.3, 0.6], n: 9, v: 0.4, s: 1.1, ph: 2 }, { model: 'ca3', at: [C - 3.6, 2.0, -4.0], r: [2.2, 0.25, 0.5], n: 10, v: 0.45, s: 1.0, ph: 1 }, { model: 'ca1', at: [C + 4.4, 1.9, -4.2], r: [2.2, 0.3, 0.5], n: 10, v: 0.45, s: 1.0, ph: 3 }],
  // trang trí quanh sân (shared/dress.js)
  dress: [['chauHoa', -16.29, 1.28, 4, 0.99], ['chauHoa', -9.3, 1.34, -22, 1.0], ['chauHoa', -7.29, -0.49, 19, 0.92], ['haiAu', -7.33, -2.54, 11, 1.05]],
  butterflies: [['Vang', -17.6, 0.95, -0.3, 0.55, 0.9], ['Hong', -7.6, 1.0, -0.6, 0.5, 0.9]],
  scenes: [
    { id: 's1', title: 'Tiếng nổ dưới cầu cảng', zone: 'a', light: 'day',
      camera: { target: [A + 0.15, 1.16, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.2, 0.88, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { kinhlan: { x: A + 0.62, z: -0.75, yaw: -12 }, com: { x: A + 1.15, z: 0.2, yaw: -20 }, doozie: { x: A + 0.05, z: 0.1, yaw: -18 }, vet: { x: A + 1.85, z: 0.15, yaw: 15 }, cunkl: { x: A + 2.55, z: 0.35, yaw: -25 } },
      setup: [...song('tomm')],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Xe Tin Nóng đỗ trên cầu cảng, cạnh một vịnh biển ấm vùng nhiệt đới, gần rạn san hô. Chú Mắt Kính Lặn vẫy cả đội lại.',
          do: [['pose', 'kinhlan', 'wave', [A - 0.2, 3]], ['delay', 1300, ['pose', 'doozie', 'wave', [A + 0.8, 3]]], ['delay', 1900, ['pose', 'cunkl', 'wave', [A + 2.2, 3]]], ['delay', 2300, ['bay', 1300]]] },
        { voice: 'kinhlan', speaker: 'Chú Mắt Kính Lặn', text: 'Chào các cháu! Chú vừa thả máy quay xuống đáy biển đấy. Nhìn màn hình xem hôm nay ai ở nhà nào!',
          focus: { target: [A - 0.40, 0.88, -0.7], yaw: 0, pitch: 5, dist: 3.5, fov: 41, up: 0.04 },
          do: [['pose', 'kinhlan', 'wave', [A + 0.3, 3], true], ['delay', 2000, ['pose', 'kinhlan', 'pointAt', [A - 0.5, 0.6], true]], ['walk', 'com', [A + 1.2, -0.2], [A + 0.2, 2], 1.3], ['walk', 'doozie', [A - 0.42, -0.45], [A - 0.8, 1.6], 1.4]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Tách! Ối! Bạn nhỏ nhiều màu vừa vung tay một cái, vỏ ốc rung bần bật, bong bóng sủi tung lên kìa!',
          focus: { target: [A - 1.22, 0.93, -1.0], yaw: 0, pitch: 4, dist: 2.35, fov: 41, up: 0.05 },
          do: [['walk', 'doozie', [A - 0.42, -0.5], [A - 0.8, 1.4], 2], ['walk', 'kinhlan', [A + 0.78, -0.75], [A - 0.4, 0.8], 1], ['delay', 1500, ['turn', 'tomm/tayA', [0, 0, GAP], 70]], ['delay', 1540, ['sfx', 'click', 1]], ['delay', 1560, ['emit', 'bubbles', { at: 'vocm', d: [-0.08, 0.1, 0.05] }, { n: 12 }]], ['delay', 1560, ['turn', 'vocm', [0, 0, -9], 90]], ['delay', 1680, ['turn', 'vocm', [0, 0, 5], 110]], ['delay', 1800, ['turn', 'vocm', [0, 0, 0], 120]], ['delay', 1900, ['pose', 'doozie', 'gasp', [A - 0.8, 1.6], true]], ['delay', 2500, ['turn', 'tomm/tayA', [0, 0, 0], 700]], ['delay', 2100, ['pose', 'com', 'gasp', [A - 0.2, 2]]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Có người bắn pháo dưới biển! Tớ quay lưng nhưng nghe tiếng nổ rõ mồn một. Lên bảng, phát loa ngay!',
          focus: BANG,
          do: [['walk', 'vet', [A + 2.62, 0.1], [A + 2.9, 3], 2.6], ['walk', 'cunkl', [A + 1.3, 0.35], [A + 2.2, 3], 2.0], ['walk', 'com', [A + 0.3, 0.15], [A + 1.6, 2], 2.0], ['walk', 'kinhlan', [A + 0.45, -0.75], [A + 1.6, 1.5], 1.6], ['delay', 1500, ['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 2.7, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, từ từ nào! Mới nghe một tiếng mà cậu đã đoán là pháo. Cậu quay lưng thì đâu có thấy gì!',
          do: [['walk', 'cunkl', [A + 1.72, 0.45], [A + 2.0, 4], 1.6], ['walk', 'vet', [A + 2.55, 0.42], [A + 2.4, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'pointAt', [A + 2.3, 2.2], true]], ['delay', 2600, ['xu', 1800]], ['delay', 2700, ['sfx', 'oops']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Mà ở dưới nước thì pháo cháy làm sao được nhỉ? Chú ơi, chú dẫn tụi cháu lặn xuống xem tận nơi được không ạ?',
          do: [['walk', 'com', [A + 0.62, 0.35], [A + 0.8, 3], 1.5], ['walk', 'kinhlan', [A + 1.2, -0.5], [A + 1.0, 3], 1.4], ['delay', 900, ['pose', 'com', 'cheer', [A + 0.8, 3], true]], ['delay', 2600, ['pose', 'kinhlan', 'wave', [A + 1.0, 3]]]] },
      ] },
    { id: 's2', title: 'Ngôi nhà hai cửa trong cát', zone: 'b', light: 'bien',
      camera: { target: [B - 0.1, 1.08, -0.5], yaw: 0, pitch: 7, dist: 6.0, fov: 41 }, close: { target: [B - 0.2, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { kinhlan: { x: B - 2.35, z: 0.1, yaw: 25 }, vet: { x: B - 3.1, z: 0.35, yaw: 28 }, com: { x: B + 1.55, z: 0.15, yaw: -25 }, doozie: { x: B + 2.2, z: 0.3, yaw: -30 }, cunkl: { x: B - 1.55, z: 0.4, yaw: 20 } },
      setup: [...song('tom'), ['emit', 'bubbles', [B + 2.2, 0.2, -1.8], { loop: true, rate: 2, area: [2.4, 0.1, 0.5] }], ['emit', 'motes', [B, 1.4, -1], { loop: true, rate: 5, area: [3, 1, 1.5] }]],
      beats: [
        { voice: 'kinhlan', speaker: 'Chú Mắt Kính Lặn', text: 'Có mũ bong bóng rồi, cứ thở đều nhé! Nhà bạn ấy nằm trong cát. Mình đứng sau dây phao, nói khẽ, không thò tay vào hang.',
          do: [['pose', 'kinhlan', 'wave', [B - 2.0, 3], true], ['delay', 2200, ['pose', 'kinhlan', 'pointAt', [B - 1.6, 1.4], true]], ['delay', 1500, ['pose', 'com', 'cheer', [B + 1.4, 3]]], ['delay', 2800, ['pose', 'doozie', 'gasp', [B + 1.9, 2]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Nhìn thật kỹ nào. Bé rê ống kính tìm giúp tớ: ai đang ló đầu, và quanh nhà có dấu vết gì?',
          focus: HANG, do: [['walk', 'cunkl', [B - 2.95, 0.65], [B - 2.4, 3], 1.6], ['walk', 'vet', [B - 3.7, 0.35], [B - 2.9, 3], 1.6]],
          interactive: { type: 'soi', hint: '🔍 Rê ống kính tìm ba chỗ', focus: HANG, from: [B + 0.1, 0.75, -1.0], targets: [{ at: 'tom/matA', label: 'Hai con mắt', size: 48 }, { at: 'vovo', label: 'Vỏ ốc vỡ' }, { at: 'cuasau', label: 'Cửa sau' }], doneText: '🎉 Nhà có hai cửa, có chủ đang ở!', onDone: [['pose', 'cunkl', 'cheer', [B - 2.4, 3]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Bạn ấy ra rồi! Lưng xanh biếc, đuôi viền đỏ, mắt đứng trên hai cái cuống. Đôi càng gập trước ngực như võ sĩ thủ thế!',
          focus: { ...TOM, target: [B + 0.12, 0.34, -1.1], dist: 2.05 },
          do: [...di('tom'), ['path', 'tom', [CUA, [B - 0.42, 0.01, -1.17], [B - 0.12, 0, -1.10], RA], 2600, { pitch: 0 }], ['emit', 'sand', { at: 'tom', d: [0.1, 0.03, 0] }, { ms: 2200, rate: 8, area: [0.25, 0.02, 0.1] }], ['delay', 2650, ['flap', 'tom/chan1A', 'z', 0, 1]], ...[1, 2, 3].flatMap((i) => [['delay', 2650, ['flap', `tom/chan${i}A`, 'z', 0, 1]], ['delay', 2650, ['flap', `tom/chan${i}B`, 'z', 0, 1]]]), ['delay', 3000, ['turn', 'tom/duoi', [0, 0, -16], 600]]] },
        { voice: 'kinhlan', speaker: 'Chú Mắt Kính Lặn', text: 'Bạn ấy là tôm tít công, họ hàng xa của loài tôm thôi. Suỵt! Bạn ấy đang ngắm chiếc vỏ ốc rỗng kìa.',
          focus: TOM,
          do: [['put', 'tom', RA, [0, 0, 0], 300], ...[1, 2, 3].flatMap((i) => [['flap', `tom/chan${i}A`, 'z', 0, 1], ['flap', `tom/chan${i}B`, 'z', 0, 1]]), ['delay', 600, ['turn', 'tom/matA', [0, 30, 0], 500]], ['delay', 3600, ['turn', 'tom/tayA', [0, 0, GAP], 60]], ['delay', 3620, ['sfx', 'click', 1]], ['delay', 3640, ['emit', 'bubbles', { at: 'voc', d: [-0.12, 0.13, 0.04] }, { n: 14 }]], ['delay', 3640, ['emit', 'ring', { at: 'voc', d: [-0.1, 0.12, 0.06] }, { n: 1 }]], ['delay', 3650, ['turn', 'voc', [0, 0, -8], 90]], ['delay', 3780, ['turn', 'voc', [0, 0, 0], 180]], ['delay', 4600, ['turn', 'tom/tayA', [0, 0, 0], 800]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Nhanh quá, thử lại được không? Cả cú đấm chưa tới ba phần nghìn giây! Bé kéo thật chậm để xem lại cùng tớ nhé!',
          focus: TOM, do: [['turn', 'voc', [0, 0, 0], 0], ...gap('tom', 0)],
          interactive: { type: 'slider', hint: '🐢 Kéo thật chậm cú đấm', from: '🥊', to: '💥', focus: TOM, drive: [['turn', 'tom/tayA', [0, 0, GAP], [0, 0, 0]], ['size', 'tom/yenA', [1.05, 0.5, 1], [0.9, 1.6, 1]]],
            steps: [{ at: 0.45, hint: '🫧 Càng vung, bong bóng hiện ra', do: [['emit', 'bubbles', { at: 'tom/chuyA' }, { n: 6 }]] }, { at: 0.93, do: [['sfx', 'click', 1], ['emit', 'bubbles', { at: 'voc', d: [-0.12, 0.13, 0.04] }, { n: 16 }], ['move', 'voc/manh', [-0.02, 0.10, 0.09], 260], ['delay', 280, ['move', 'voc/manh', [-0.01, -0.075, 0.13], 420]], ['turn', 'voc/manh', [60, 40, 90], 650]] }], doneText: '💥 Tách! Vỏ ốc bật một mảnh!', onDone: [['delay', 1100, ['turn', 'tom/tayA', [0, 0, 0], 800]], ['delay', 1100, ['size', 'tom/yenA', 1, 800]]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ơ, chẳng có khẩu pháo nào, chỉ có một cú đấm! Nhưng càng bé tẹo thế kia, sức ở đâu mà nhanh dữ vậy ta?',
          do: [['move', 'voc/manh', [-0.01, -0.075, 0.13], 0], ['turn', 'voc/manh', [60, 40, 90], 0], ['walk', 'vet', [B - 1.35, 0.5], [B - 1.1, 4], 2.2], ['delay', 1500, ['pose', 'vet', 'gasp', [B - 1.1, 4], true]], ['delay', 3300, ['pose', 'vet', 'inspectGlasses', [B - 0.8, 3]]], ['walk', 'cunkl', [B - 2.05, 0.6], [B - 1.4, 4], 1.4], ['walk', 'kinhlan', [B - 2.75, 0.05], [B - 1.6, 3], 1.4]] },
      ] },
    { id: 's3', title: 'Lò xo, chốt và chiếc chùy', zone: 'c', light: 'bien',
      camera: { target: [C + 0.05, 1.18, -0.6], yaw: 0, pitch: 7, dist: 6.2, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.35, z: 0.15, yaw: 15 }, doozie: { x: C - 1.55, z: 0.5, yaw: 18 }, cunkl: { x: C + 1.45, z: 0.55, yaw: -22 }, com: { x: C + 2.1, z: 0.3, yaw: -25 }, kinhlan: { x: C + 2.72, z: -0.1, yaw: -28 } },
      setup: [...song('tol'), ['emit', 'bubbles', [C - 3.4, 0.2, -2.2], { loop: true, rate: 2, area: [0.8, 0.1, 0.5] }], ['emit', 'bubbles', [C + 3.6, 0.2, -2.4], { loop: true, rate: 2, area: [0.8, 0.1, 0.5] }], ['emit', 'motes', [C, 1.5, -1], { loop: true, rate: 5, area: [3, 1, 1.5] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ, tới lượt cậu! Cho tớ xem đôi càng ấy bự bằng chiếc thuyền nào. Quác, to lên, to lên!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.9, 2]], ['delay', 900, ['loa', 2400, [C - 1.7, 3]]], ['delay', 2200, ['size', 'tol', 1, 1500, 0.05]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3200, ['emit', 'bubbles', { at: 'be', d: [0, 0.4, 0.4] }, { n: 26, area: [1.4, 0.3, 0.2] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 1.0, 2]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 1.5, 2]]], ['delay', 3900, ['pose', 'cunkl', 'gasp', [C + 1.1, 2]]]] },
        { voice: 'kinhlan', speaker: 'Chú Mắt Kính Lặn', text: 'Bí mật ở cánh tay gập này. Bé tìm giúp chú ba thứ: mảnh vỏ cong như yên ngựa, cái chốt xanh ở khớp, và chiếc chùy tròn!',
          focus: TAY, do: [['size', 'tol', 1, 0]],
          interactive: { type: 'soi', hint: '🔍 Tìm yên ngựa, chốt và chùy', focus: TAY, from: W3([0.07, 0.15, 0.06]), targets: [{ at: 'tol/yenA', label: 'Yên ngựa', size: 44 }, { at: 'tol/chotA', label: 'Chốt', size: 40 }, { at: 'tol/chuyA', label: 'Chùy tròn' }], doneText: '🎉 Đủ bộ đồ nghề của võ sĩ!' } },
        { voice: 'kinhlan', speaker: 'Chú Mắt Kính Lặn', text: 'Chốt khóa càng lại, bắp cơ hồng gồng lên, ép mảnh yên ngựa cong như lò xo. Bé giữ cho lò xo thật căng, rồi thả tay nhé!',
          focus: DAM, do: [['size', 'tol', 1, 0], ...gap('tol', 0)],
          interactive: { type: 'hold', label: '👇 Giữ để nén', hint: '🌀 Nén thật căng rồi thả', window: [0.6, 0.9], ms: 2800, focus: DAM, drive: [['size', 'tol/yenA', [0.88, 1.6, 1.04], [1, 1, 1]], ['size', 'tol/coA', [1.12, 1.3, 1.35], [1, 1, 1]], ['glow', 'tol/chotA', 0.8, 0], ['turn', 'tol/tayA', [0, 0, -5], [0, 0, 0]]], early: '🙂 Lò xo chưa căng, giữ thêm chút nhé!', late: '😮 Căng quá rồi, thả sớm hơn nhé!', doneText: '💥 Nhả chốt, càng bật ra!',
            onDone: [['move', 'tol/chotA', [-0.012, 0.012, 0], 90], ['delay', 90, ['size', 'tol/yenA', [1.05, 0.45, 1], 60]], ['delay', 90, ['size', 'tol/coA', 1, 300]], ['delay', 100, ['turn', 'tol/tayA', [0, 0, GAP], 80]], ['delay', 170, ['sfx', 'click', 1]], ['delay', 180, ['emit', 'bubbles', CHAM, { n: 26 }]], ['delay', 180, ['turn', 'dich', [0, 0, -7], 90]], ['delay', 300, ['turn', 'dich', [0, 0, 0], 220]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Chùy lao nhanh quá, nước bị kéo giãn, sinh ra bong bóng. Bong bóng xẹp thì nghe thêm một tiếng tách! Bé chạm chùy, rồi chạm bong bóng nhé!',
          focus: DAM, do: [['glow', 'tol/chotA', 0, 0], ['size', 'tol/coA', 1, 0], ...gap('tol', 700)],
          interactive: { type: 'tap', seq: true, hint: '🥊 Chạm chùy, rồi chạm bong bóng', focus: DAM, settleMs: 900, targets: [
            { at: 'tol/chuyA', size: 84, do: [['turn', 'tol/tayA', [0, 0, GAP], 80], ['delay', 70, ['sfx', 'click', 1]], ['delay', 80, ['turn', 'dich', [0, 0, -6], 80]], ['delay', 200, ['turn', 'dich', [0, 0, 0], 200]], ['delay', 160, ['turn', 'tol/tayA', [0, 0, 60], 420]], ['delay', 120, ['show', 'bong']], ['delay', 120, ['size', 'bong', 1, 480, 0.08]]] },
            { at: 'bong', size: 84, do: [['size', 'bong', 0.03, 170], ['delay', 180, ['hide', 'bong']], ['delay', 170, ['sfx', 'pop', 1]], ['delay', 180, ['emit', 'ring', CHAM, { n: 3 }]], ['delay', 180, ['emit', 'bubbles', CHAM, { n: 18 }]], ['delay', 180, ['move', 'dich/manh', [-0.02, 0.10, 0.09], 260]], ['delay', 180, ['turn', 'dich/manh', [50, 40, 80], 700]], ['delay', 450, ['move', 'dich/manh', [0.02, -0.055, 0.135], 460]]] }], doneText: '🫧 Hai tiếng tách sát nhau!' } },
        { voice: 'kinhlan', speaker: 'Chú Mắt Kính Lặn', text: 'Mỗi mắt tự quay một hướng! Mắt mình có ba loại cảm biến màu, mắt bạn ấy có mười hai. Bé xoay ngón tay cho đôi mắt đảo nhé!',
          focus: MAT, do: [['hide', 'bong'], ...gap('tol', 500), ['move', 'dich/manh', [0.02, -0.055, 0.135], 0], ['turn', 'dich/manh', [50, 40, 80], 0], ['flap', 'tol/matA', 'y', 0, 1], ['flap', 'tol/matB', 'y', 0, 1]],
          interactive: { type: 'spin', hint: '👀 Xoay ngón tay cho mắt đảo', at: 'tol/matA', size: 190, turns: 2.6, focus: MAT, steps: [
            { at: 0.05, do: [['turn', 'tol/matA', [0, 38, 0], 450], ['turn', 'tol/matB', [0, -45, 0], 450], ['show', 'mau12/m1'], ['size', 'mau12/m1', 1, 400, 0.1], ['sfx', 'ding', 0.4]] },
            { at: 0.30, hint: '🌈 Ba màu, sáu màu, chín màu', do: [['turn', 'tol/matA', [-22, -30, 0], 450], ['turn', 'tol/matB', [14, 30, 0], 450], ['show', 'mau12/m2'], ['size', 'mau12/m2', 1, 400, 0.1], ['sfx', 'ding', 0.5]] },
            { at: 0.55, do: [['turn', 'tol/matA', [18, 34, 0], 450], ['turn', 'tol/matB', [-16, -40, 0], 450], ['show', 'mau12/m3'], ['size', 'mau12/m3', 1, 400, 0.1], ['sfx', 'ding', 0.6]] },
            { at: 0.82, do: [['turn', 'tol/matA', [0, -24, 0], 450], ['turn', 'tol/matB', [0, 24, 0], 450], ['show', 'mau12/m4'], ['size', 'mau12/m4', 1, 400, 0.1], ['sfx', 'ding', 0.7]] }], doneText: '🌈 Mười hai loại, nhìn khác hẳn mắt mình!' } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Đâu phải pháo! Nén như lò xo, bật ra, rồi bong bóng xẹp kêu tách! Đính chính, đính chính! Tớ bơi về sửa bản tin liền!',
          do: [...[1, 2, 3, 4].map((i) => ['hide', `mau12/m${i}`]), ['turn', 'tol/matA', [0, 0, 0], 500], ['turn', 'tol/matB', [0, 0, 0], 500], ['flap', 'tol/matA', 'y', 16, 0.21], ['flap', 'tol/matB', 'y', 16, 0.16, 0.4], ['walk', 'vet', [C - 2.2, 0.5], [C - 1.9, 4], 1.5], ['delay', 700, ['xu', 1200]], ['delay', 2300, ['loa', 2400, [C - 1.9, 4]]], ['delay', 2600, ['pose', 'cunkl', 'clap', [C + 1.0, 3]]], ['delay', 2800, ['pose', 'doozie', 'clap', [C - 1.2, 3]]]] },
      ] },
    { id: 's4', title: 'Tấm bưu thiếp lạ', zone: 'a', light: 'golden',
      camera: { target: [A + 1.35, 1.38, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 1.6, 0.75, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.55, z: 0.15, yaw: 10 }, doozie: { x: A + 1.55, z: 0.3, yaw: 12 }, cunkl: { x: A + 0.75, z: 0.35, yaw: 20 }, com: { x: A - 0.1, z: 0.1, yaw: 22 }, kinhlan: { x: A + 1.95, z: -0.75, yaw: 5 } },
      setup: [...song('tomm')],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Sáng nay tớ chỉ dùng tai mà quên mất đôi mắt. Bé lau dòng tin nhầm trên bảng giúp tớ nhé, tớ sẽ viết lại cho đúng!',
          do: [['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true], ['delay', 800, ['pose', 'doozie', 'cheer', [A + 1.8, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Bản tin kiểm chứng hiện ra rồi!', onDone: [['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Dòng tít vẫn còn một chỗ chưa đúng. Bé chạm vào chỗ đó rồi chọn điều tụi mình vừa soi được dưới biển nha!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'doozie', 'wave', [A + 1.9, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Tiếng tách dưới biển', 'là do', 'người bắn pháo'], wrongPart: 2, options: ['tôm tít đấm', 'cá voi hắt hơi'], answer: 0, wrong: '🤔 Nhớ lại chiếc chùy tròn nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'com', speaker: 'Cốm', text: 'Có bưu thiếp gửi Vẹt! “Bạn đã nhìn tận mắt chưa?” Ký tên Thính Giả Số Một, kèm hình quả bóng tròn đầy vảy. Ai thế nhỉ?',
          focus: { target: [A + 0.42, 0.74, 0.1], yaw: 0, pitch: 5, dist: 2.5, fov: 41, up: 0.05 },
          do: [['walk', 'com', [A + 0.2, 0.45], [A + 0.35, 4], 1.5], ['walk', 'cunkl', [A + 0.95, 0.2], [A + 0.5, 3], 1.2], ['walk', 'kinhlan', [A + 1.22, -0.75], [A + 0.6, 3], 1.4], ['delay', 800, ['show', 'thiep']], ['delay', 800, ['size', 'thiep', 1, 350, 0.1]], ['delay', 1100, ['show', 'dauvay']], ['delay', 1100, ['size', 'dauvay', 1, 300, 0.1]], ['delay', 760, ['pose', 'com', 'holdShow', [A + 0.35, 4], true]], ['delay', 700, ['sfx', 'ding', 0.6]], ['delay', 900, ['emit', 'sparkle', 'thiep', { n: 8 }]], ['delay', 2600, ['pose', 'cunkl', 'gasp', [A + 0.6, 3]]]] },
        { voice: 'kinhlan', speaker: 'Chú Mắt Kính Lặn', text: 'Cái hang là nhà của bạn ấy, mà cú đấm thì đau tay lắm. Lần sau thấy một cái hang dưới biển, mình nên làm gì hả bé?',
          do: [['hide', 'dauvay'], ['hide', 'thiep'], ['walk', 'kinhlan', [A + 1.0, -0.6], [A + 1.1, 3], 1.4], ['walk', 'cunkl', [A + 1.55, 0.5], [A + 1.4, 4], 1.4], ['walk', 'doozie', [A + 2.0, 0.0], [A + 1.6, 3], 1.4], ['walk', 'com', [A + 0.25, 0.35], [A + 0.5, 3], 1.3], ['delay', 1300, ['pose', 'kinhlan', 'wave', [A + 1.1, 3], true]]],
          interactive: { type: 'pick', hint: '🏠 Thấy hang dưới biển thì sao?', options: ['Đứng xa, chỉ ngắm thôi', 'Thò tay vào xem thử'], answer: 0, wrong: '🤔 Nhà người ta mà, chọn lại nhé!', doneText: '👀 Chỉ ngắm, không chọc, không lật đá!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.5, 4]], ['pose', 'kinhlan', 'clap', [A + 1.1, 3]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Còn hai câu đố nữa thôi là Thẻ Siêu Lạ số năm về tay bé rồi!',
          do: [['pose', 'com', 'cheer', [A + 0.5, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Vì sao tôm tít đấm nhanh đến thế?', options: ['Vì ăn thật nhiều ớt', 'Vì nén như lò xo rồi bật', 'Vì trong càng có thuốc pháo'], answer: 1, praise: 'Đúng rồi! Nén yên ngựa, nhả chốt là bật.', hint: 'Nhớ mảnh vỏ vàng cong cong nhé!' },
            { q: 'Tiếng tách thứ hai từ đâu mà có?', options: ['Cá vỗ tay', 'Sấm trên trời', 'Bong bóng xẹp lại'], answer: 2, praise: 'Chính xác! Bong bóng xẹp kêu tách.', hint: 'Nhớ lúc bé chạm quả bóng nước nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ số năm đây! Lần sau tớ sẽ nhìn tận mắt... Khoan, ai thổi còi toe toe ngoài vịnh như trọng tài thế kia? Lên xe mau!',
          do: [['walk', 'vet', [A + 0.75, 0.62], [A + 0.8, 4], 2.4], ['walk', 'cunkl', [A + 1.6, 0.4], [A + 1.2, 4], 1.4], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1.4, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]], ['delay', 2600, ['sfx', 'whistle', 0.9]], ['delay', 3000, ['pose', 'vet', 'gasp', [A + 0.8, 4], true]], ['delay', 4200, ['sfx', 'whistle2', 0.8]], ['delay', 4400, ['loa', 2200, [A + 0.8, 4]]], ['delay', 3300, ['pose', 'com', 'gasp', [A + 0.6, 3]]]] },
      ] },
  ],
};
