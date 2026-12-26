// Chương 26 · Mối xây tháp biết thở (ống thông trong tháp giúp tổ dưới đất đổi khí qua lỗ li ti; ngày đêm ấm mát làm khí đi vòng). Nguồn: facts/ch26.md
// Ba khu trên một lối đi: a xưởng gạch đất (x -12,5) · b đồng tháp mối, kính lúp trên giá (x 0) · c sân khấu vòm đất, tháp cắt đôi (x 12,5)
const A = -12.5, B = 0, C = 12.5, S = 4.4;
const BANG = { target: [A + 3.1, 0.78, -0.5], yaw: 0, pitch: 5, dist: 3.0, fov: 40, up: 0.05 };
const THAP = { target: [B + 1.15, 0.98, -2.2], yaw: 0, pitch: 5, dist: 4.3, fov: 41, up: 0.02 };
const KINH = { target: [B - 2.05, 1.03, -1.55], yaw: 0, pitch: 3, dist: 2.15, fov: 40, up: 0.02 };
const TO = { target: [C, 1.20, -1.62], yaw: 0, pitch: 5, dist: 3.9, fov: 41, up: 0.02 };
// ── hình tháp cắt đôi (cùng số với src/animals.py): c trục giữa, w nửa bề ngang
const YW = [0.155, 0.23, 0.31, 0.38, 0.43, 0.458], WW = [0.122, 0.098, 0.074, 0.05, 0.028, 0.01];
const w = (y) => { let i = 0; while (i < 4 && y > YW[i + 1]) i++; const t = (y - YW[i]) / (YW[i + 1] - YW[i]); return WW[i] + (WW[i + 1] - WW[i]) * Math.max(0, Math.min(1, t)); };
const c = (y) => 0.022 * Math.min(1.1, Math.max(0, (y - 0.155) / 0.3)) ** 2, O = (s, y) => c(y) + s * (w(y) - 0.022);
const P = (x, y, z = 0.001) => [C + S * x, 0.12 + S * y, -1.62 + S * z];
// một vòng ban ngày: lên ống sát vỏ, xuống ống giữa, lượn trên vườn nấm; ban đêm đi ngược lại
const VONG = (s) => [...[0.155, 0.20, 0.25, 0.30, 0.345, 0.37].map((y) => P(O(s, y), y)), P(c(0.386) + s * 0.012, 0.387), ...[0.365, 0.32, 0.27, 0.22, 0.17, 0.145].map((y) => P(c(y) + s * 0.0085, y)), P(s * 0.022, 0.125), P(s * 0.050, 0.1185), P(s * 0.076, 0.1125), P(s * 0.0905, 0.1135), P(s * 0.0985, 0.128)];
const khi = (dem) => [[-1, 'T'], [1, 'P']].flatMap(([s, k]) => [0, 1, 2, 3].flatMap((i) => { const v = dem ? VONG(s).reverse() : VONG(s), o = { loop: true, start: i / 4 + (s > 0 ? 0.12 : 0), face: false }, cam = dem ? i < 1 : i < 3; return [['path', `c${k}${i}`, v, 11000, o], ['path', `x${k}${i}`, v, 11000, o], [cam ? 'hide' : 'show', `x${k}${i}`], [cam ? 'show' : 'hide', `c${k}${i}`], ['glow', `c${k}${i}`, dem ? 0.35 : 0.2, 0], ['glow', `x${k}${i}`, dem ? 0.25 : 0.12, 0]]; }));
const LO = [[-1, 0.196], [-1, 0.286], [1, 0.196], [1, 0.286]];   // bốn cụm lỗ li ti; lỗ trên khí cũ ra, lỗ dưới khí mới vào
const ra = (k) => { const [s, y] = LO[k], a = y + 0.01, x = O(s, a); return [P(x, a), P(x + s * 0.03, a + 0.002), P(x + s * 0.06, a + 0.004), P(x + s * 0.095, a + 0.014), P(x + s * 0.13, a + 0.03)]; };
const vao = (k) => { const [s, y] = LO[k], a = y - 0.01, x = O(s, a); return [P(x + s * 0.13, a - 0.006), P(x + s * 0.095, a + 0.004), P(x + s * 0.06, a + 0.004), P(x + s * 0.03, a + 0.002), P(x, a)]; };
const tham = (on) => [0, 1, 2, 3].flatMap((k) => on ? [['path', `ra${k}`, ra(k), 4200, { loop: true, start: k * 0.23, face: false }], ['glow', `ra${k}`, 0.4, 0], ['glow', `vao${k}`, 0.3, 0], ['path', `vao${k}`, vao(k), 4200, { loop: true, start: 0.5 + k * 0.23, face: false }]] : [['path', `ra${k}`], ['path', `vao${k}`], ['hide', `ra${k}`], ['hide', `vao${k}`]]);
const NGAY = [['show', 'am'], ['hide', 'mat'], ...khi(false)], DEM = [['hide', 'am'], ['show', 'mat'], ...khi(true), ...tham(true)];
const HIEN = [['show', 'lo'], ['show', 'lo/lo1'], ['show', 'lo/lo2'], ['show', 'lo/lo3'], ['show', 'lo/lo4']];
// ── kính lúp: mối bám trên vách đứng, tọa độ tính từ tâm kính
const KX = B - 2.05, KY = 1.0, KZ = -1.55, K = (x, y, z = 0) => [KX + x, KY + y, KZ + z];
const TH = [[-0.35, 0.21, -18], [-0.32, -0.20, 14], [0.0, 0.36, -58]], dir = (a) => [Math.cos(a * Math.PI / 180), Math.sin(a * Math.PI / 180)];
const mieng = ([x, y, a], k = 0) => K(x + (0.19 - k) * dir(a)[0], y + (0.19 - k) * dir(a)[1], 0.075), chan = ([x, y, a], k = 0) => K(x - k * dir(a)[0], y - k * dir(a)[1], 0.012);
const buoc = (id, hz = 2.2, g = 13) => [0, 1, 2].flatMap((i) => [['flap', `${id}/c${i}A`, 'y', g, hz, (i % 2) * 0.5], ['flap', `${id}/c${i}B`, 'y', g, hz, (i % 2) * 0.5]]), rau = (id, hz = 0.9) => [['flap', `${id}/rauA`, 'y', 12, hz], ['flap', `${id}/rauB`, 'y', 12, hz * 1.2, 0.3], ['flap', `${id}/dau`, 'y', 6, hz * 0.6]];
const DO2 = [['put', 'nkA', [B + 0.0, 0.03, -1.86], [-8, 0, -6], 0], ['put', 'nkB', [B + 2.12, 0.03, -1.86], [-8, 0, 6], 0], ['size', 'nkA/cot', [1, 2.15, 1], 0], ['size', 'nkB/cot', [1, 1.2, 1], 0]];   // sau khi đo xong
const VA2 = [...[1, 2, 3, 4].map((k) => ['show', `va/v${k}`]), ...[0, 1, 2].map((k) => ['hide', `vien${k}`])];   // tường đã vá kín
const hat = (id, model, n, s) => Object.fromEntries(Array.from({ length: n }, (_, i) => [`${id}${i}`, { zone: 'c', model, scale: s, at: P(0, 0.09, -0.02), hidden: true }]));
const cat = { zone: 'c', at: 'mo', scale: S, hidden: true };
export const CHAPTER_SCRIPT = {
  n: 26, id: 'dongvatla-ch26', v: 1, icon: '🏜️', title: 'Mối xây tháp biết thở',
  lesson: 'Tháp mối có ống thông và lỗ li ti giúp tổ dưới đất đổi khí cũ lấy khí mới. Chưa rõ thì hỏi người biết rõ nhé!',
  cast: [['gachdat', 'Chú Gạch Đất', 1.16]],
  props: {
    thapa: { zone: 'a', model: 'thap', at: 'thapa', scale: 4.2, rot: [0, 20, 0] },
    ...Object.fromEntries([0, 1, 2, 3].map((k) => [`gio${k}`, { zone: 'a', model: 'chong', at: `gio${k + 1}`, scale: k > 1 ? 0.95 : 1.15 }])),
    thapb: { zone: 'b', model: 'thap', at: 'thapb', scale: 5.4 }, thapb2: { zone: 'b', model: 'thap', at: 'thapb2', scale: 4.4, rot: [0, 130, 0] }, thapb3: { zone: 'b', model: 'thap', at: 'thapb3', scale: 4.8, rot: [0, 235, 0] },
    nkA: { zone: 'b', model: 'nhietke', at: [B + 0.79, 0.37, -1.48], scale: 1.4 }, nkB: { zone: 'b', model: 'nhietke', at: [B + 1.21, 0.37, -1.48], scale: 1.4 },
    mieng: { zone: 'b', at: 'kinhlup', scale: 2.5 }, va: { zone: 'b', model: 'mieng_va', at: 'kinhlup', off: ['v1', 'v2', 'v3', 'v4'] },
    ...Object.fromEntries(TH.map((t, i) => [`tho${i}`, { zone: 'b', model: 'moitho', at: chan(t), rot: [90, 0, t[2]], scale: 1.15 }])),
    ...Object.fromEntries(TH.map((t, i) => [`vien${i}`, { zone: 'b', model: 'vien', at: mieng(t), scale: 0.95 }])),
    linhb: { zone: 'b', model: 'moilinh', at: K(0.43, -0.23, 0.012), rot: [90, 0, 148], scale: 1.2 },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    thapc1: { zone: 'c', model: 'thap', at: 'thapc1', scale: 3.6, rot: [0, 75, 0] },
    thapcat: { ...cat }, am: { ...cat }, mat: { ...cat }, lo: { ...cat, off: ['lo1', 'lo2', 'lo3', 'lo4'] },
    troi: { zone: 'c', at: [C, 0.98, -2.86], scale: 0.9 },
    ...hat('cT', 'khicam', 4, 0.33), ...hat('cP', 'khicam', 4, 0.33), ...hat('xT', 'khixanh', 4, 0.33), ...hat('xP', 'khixanh', 4, 0.33), ...hat('ra', 'khicam', 4, 0.19), ...hat('vao', 'khixanh', 4, 0.19),
    mdat: { zone: 'c', model: 'moitho', at: P(-0.235, 0.160, -0.035), scale: 0.95, hidden: true }, linhc: { zone: 'c', model: 'moilinh', at: P(0.205, 0.158, -0.035), rot: [0, 150, 0], scale: 1.0, hidden: true },
  },
  flocks: [{ model: 'chim', at: [A + 1, 5.4, -15], r: [9, 0.6, 2], n: 6, v: 0.6, s: 1.5, kind: 'fly' }, { model: 'chim', at: [B + 3, 5.6, -15], r: [9, 0.5, 2], n: 5, v: 0.6, s: 1.5, kind: 'fly', ph: 2 }],
  dress: [], butterflies: [['Vang', A + 5.3, 1.0, -0.6, 0.5, 0.8]],
  moods: { night: { glow: 0.95 }, day: { tint: [0.95, 0.985, 1.05] }, golden: { tint: [0.92, 0.98, 1.09], sky: ['#3f97dc', '#5cb0ea', '#88ccf0', '#bce2f0', '#ffe9c8'], fog: '#cfe2ee', ambient: [0.11, 0.14, 0.21] } },
  scenes: [
    { id: 's1', title: 'Lâu đài giữa đồng cỏ', zone: 'a', light: 'day',
      camera: { target: [A + 0.45, 1.14, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.3, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A - 1.25, z: 0.25, yaw: 15 }, com: { x: A + 0.55, z: 0.1, yaw: -8 }, doozie: { x: A + 1.45, z: 0.1, yaw: -16 }, cunkl: { x: A - 2.15, z: 0.4, yaw: 25 }, gachdat: { x: A - 0.25, z: -0.75, yaw: 0 } },
      setup: [0, 1, 2, 3].map((k) => ['spin', `gio${k}/banh`, 'z', [-70, -95, -120, -80][k]]),
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Bim bim! Xe Tin Nóng lăn giữa thảo nguyên đất đỏ ở Na-mi-bi-a, châu Phi. Chú Gạch Đất, kiến trúc sư chuyên xây nhà bằng đất, ra đón cả đội.',
          do: [['pose', 'gachdat', 'wave', [A - 0.2, 3]], ['delay', 1300, ['pose', 'com', 'wave', [A + 0.4, 2.4]]], ['delay', 1900, ['pose', 'doozie', 'wave', [A + 1.1, 2.4]]], ['delay', 2600, ['bay', 1400]]] },
        { voice: 'gachdat', speaker: 'Chú Gạch Đất', text: 'Chào cả nhà! Hai ngôi nhà vòm này chú đắp bằng đất đấy. Nhưng thợ đất giỏi nhất vùng thì bé tí xíu, mà xây cao hơn cả đầu chú!',
          focus: { target: [A - 0.2, 1.12, -0.6], yaw: 0, pitch: 4, dist: 4.1, fov: 41, up: 0.04 },
          do: [['pose', 'gachdat', 'pointAt', [A + 0.6, 1.2], true], ['delay', 2600, ['pose', 'gachdat', 'cheer', [A, 3], true]], ['delay', 3200, ['pose', 'com', 'gasp', [A + 0.3, 2.4]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ơ, đằng kia có cái tháp đất nhọn hoắt! Không cửa sổ, không cửa ra vào. Ai xây rồi bỏ đi đâu mất nhỉ?',
          focus: { target: [A + 3.75, 0.98, -0.9], yaw: 0, pitch: 4, dist: 4.5, fov: 41, up: 0.03 },
          do: [['walk', 'doozie', [A + 2.55, 0.05], [A + 3.0, 2.4], 1.7], ['walk', 'vet', [A + 0.2, 0.45], [A + 1.2, 3], 2.0], ['delay', 1300, ['pose', 'doozie', 'pointAt', [A + 3.4, 1.2], true]], ['delay', 3300, ['pose', 'doozie', 'gasp', [A + 2.8, 2.6], true]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Để tớ hỏi hẳn hoi nhé. Ai ở nhà không? Đấy, chẳng ai đáp! Tin nóng đây: có lâu đài cát ai bỏ quên giữa đồng cỏ!',
          focus: BANG,
          do: [['walk', 'vet', [A + 2.62, 0.05], [A + 2.9, 3], 2.6], ['walk', 'doozie', [A + 1.75, 0.0], [A + 2.2, 3], 1.7], ['delay', 1500, ['loa', 1200, [A + 3.4, 2]]], ['delay', 3000, ['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true]], ['delay', 3200, ['kinh', 've']], ['delay', 4700, ['loa', 2600, [A + 2.7, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Cậu hỏi cái tháp thì nó trả lời sao được? Mình hỏi người biết rõ đi. Chú Gạch Đất ơi, chú dẫn tụi cháu ra đó nhé?',
          do: [['walk', 'cunkl', [A + 1.05, 0.5], [A + 1.1, 4], 2.2], ['walk', 'doozie', [A + 1.85, 0.05], [A + 1.6, 3], 1.4], ['walk', 'gachdat', [A + 0.15, -0.55], [A + 0.6, 3], 1.3], ['delay', 1200, ['pose', 'cunkl', 'wave', [A + 1.0, 4], true]], ['delay', 2400, ['xu', 1600]], ['delay', 3600, ['pose', 'gachdat', 'cheer', [A + 0.5, 3]]]] },
      ] },
    { id: 's2', title: 'Có ai ở nhà không?', zone: 'b', light: 'golden',
      camera: { target: [B + 0.35, 1.18, -0.6], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [B + 0.2, 0.94, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { gachdat: { x: B - 1.0, z: 0.0, yaw: 14 }, vet: { x: B + 0.35, z: 0.4, yaw: 5 }, com: { x: B + 2.85, z: 0.05, yaw: -20 }, doozie: { x: B + 3.55, z: 0.2, yaw: -28 }, cunkl: { x: B + 1.75, z: 0.4, yaw: -10 } },
      setup: [...[0, 1, 2].flatMap((i) => rau(`tho${i}`)), ...rau('linhb', 0.6)],
      beats: [
        { voice: 'gachdat', speaker: 'Chú Gạch Đất', text: 'Đây là tháp của đàn mối, cao gấp đôi các cháu. Mình đứng sau dây ngắm thôi, không trèo, không chọc vào nhà người ta nhé.',
          do: [['pose', 'gachdat', 'wave', [B - 0.3, 3], true], ['delay', 1700, ['pose', 'gachdat', 'pointAt', [B + 0.4, 1.0], true]], ['delay', 2400, ['pose', 'com', 'gasp', [B + 2.1, 2.4]]], ['delay', 2700, ['pose', 'doozie', 'gasp', [B + 2.8, 2.6]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Nắng chiếu có một bên tháp thôi. Bé kéo hai nhiệt kế ra, một cái bên nắng, một cái bên râm, xem bên nào ấm hơn nhé!',
          focus: THAP, do: [['pose', 'com', 'pointAt', [B + 2.2, 1.2], true], ['walk', 'vet', [B - 0.8, 0.5], [B, 3], 2.2], ['walk', 'cunkl', [B + 2.8, 0.55], [B + 2.2, 3], 2.2], ['walk', 'gachdat', [B - 1.4, 0.0], [B, 3], 1.8], ['walk', 'com', [B + 3.1, 0.0], [B + 2.5, 3], 1.4]],
          interactive: { type: 'drag', hint: '🌡️ Kéo nhiệt kế ra hai bên tháp', focus: THAP, items: [
            { prop: 'nkA', to: [B + 0.0, 0.03, -1.86], rot: [-8, 0, -6], size: 110, do: [['size', 'nkA/cot', [1, 2.15, 1], 1500, 1], ['sfx', 'ding']] },
            { prop: 'nkB', to: [B + 2.12, 0.03, -1.86], rot: [-8, 0, 6], size: 110, do: [['size', 'nkB/cot', [1, 1.2, 1], 1500, 1], ['sfx', 'ding']] }], settleMs: 1500, doneText: '☀️ Bên nắng ấm hơn hẳn!', onDone: [['fx', { at: 'nkA', d: [0, 0.6, 0.1] }]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, đo mới biết: vỏ tháp chỗ ấm, chỗ mát. Bé nhớ điều này nhé, lát nữa tụi mình sẽ cần tới!',
          focus: { target: [B + 0.95, 0.98, -0.9], yaw: 0, pitch: 4, dist: 3.85, fov: 41, up: 0.04 },
          do: [...DO2, ['walk', 'gachdat', [B - 0.55, -0.1], [B - 0.1, 3], 1.4], ['walk', 'com', [B + 2.3, 0.1], [B + 1.8, 3], 1.4], ['walk', 'vet', [B + 0.3, 0.5], [B + 0.6, 3], 1.4], ['walk', 'cunkl', [B + 1.25, 0.45], [B + 1.2, 4], 1.5], ['delay', 1000, ['pose', 'cunkl', 'cheer', [B + 1.2, 4], true]], ['delay', 2600, ['pose', 'vet', 'gasp', [B + 0.6, 3]]]] },
        { voice: 'gachdat', speaker: 'Chú Gạch Đất', text: 'Mưa đêm qua làm vách sứt một lỗ. Nhìn qua kính lúp này: mối thợ không thấy đường, cứ lần bằng râu mà vẫn ngậm đất tới.',
          focus: KINH,
          do: [['sfx', 'step', 0.3], ...TH.flatMap((t, i) => [...buoc(`tho${i}`), ['path', `tho${i}`, [chan(t, 0.13), chan(t, 0.07), chan(t)], 3600, { face: false }], ['path', `vien${i}`, [mieng(t, 0.13), mieng(t, 0.07), mieng(t)], 3600, { face: false }], ...buoc(`tho${i}`, 1, 0).map((q) => ['delay', 3700, q])])] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Các bạn ấy vá tường kìa! Bé kéo từng viên đất ướt vào lỗ, xem đàn mối trát kín thế nào nhé!',
          focus: KINH, do: [...[0, 1, 2].flatMap((i) => buoc(`tho${i}`, 1, 0))],
          interactive: { type: 'drag', seq: true, hint: '🟤 Kéo viên đất vào chỗ sứt', focus: KINH, items: [
            { prop: 'vien0', to: K(0.17, 0.09, 0.04), size: 84, do: [['show', 'va/v3'], ['size', 'va/v3', 1, 500, 0.1], ['show', 'va/v4'], ['size', 'va/v4', 1, 500, 0.1], ['hide', 'vien0'], ['sfx', 'pop']] },
            { prop: 'vien1', to: K(0.09, -0.05, 0.04), size: 84, do: [['show', 'va/v1'], ['size', 'va/v1', 1, 500, 0.1], ['hide', 'vien1'], ['sfx', 'pop']] },
            { prop: 'vien2', to: K(0.23, -0.04, 0.04), size: 84, do: [['show', 'va/v2'], ['size', 'va/v2', 1, 500, 0.1], ['hide', 'vien2'], ['sfx', 'pop']] }], settleMs: 700, doneText: '🧱 Tường kín rồi!', onDone: [['fx', K(0.16, 0.02, 0.1)]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ra là có chủ nhà, đông ơi là đông! Khoan, để tớ hỏi câu này: tường bít kín thế thì cả đàn thở bằng gì ạ?',
          focus: { target: [B - 0.15, 1.02, -0.7], yaw: 0, pitch: 4, dist: 4.5, fov: 41, up: 0.04 },
          do: [...DO2, ...VA2, ['walk', 'com', [B + 1.95, 0.2], [B + 1.2, 3], 1.4], ['walk', 'vet', [B + 0.1, 0.5], [B + 0.1, 4], 1.4], ['walk', 'gachdat', [B - 0.75, -0.05], [B, 3], 1.2], ['delay', 900, ['pose', 'vet', 'cheer', [B + 0.1, 4], true]], ['delay', 3200, ['pose', 'vet', 'gasp', [B - 0.3, 3], true]], ['delay', 3800, ['pose', 'gachdat', 'clap', [B - 0.2, 3]]]] },
      ] },
    { id: 's3', title: 'Bên trong ngọn tháp', zone: 'c', light: 'day',
      camera: { target: [C + 0.0, 1.26, -0.6], yaw: 0, pitch: 6, dist: 6.5, fov: 41 }, close: { target: [C + 0.1, 0.98, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.1, z: 0.1, yaw: 15 }, gachdat: { x: C + 2.45, z: -0.3, yaw: -24 }, com: { x: C + 1.75, z: 0.4, yaw: -26 }, doozie: { x: C - 1.35, z: 0.45, yaw: 15 }, cunkl: { x: C + 3.05, z: 0.4, yaw: -35 } },
      setup: [['turn', 'troi/vong', [0, 0, 45], 0], ['bob', 'thapcat/chua', [0, 0.0009, 0], 0.4], ['flap', 'thapcat/dauc', 'z', 7, 0.35], ...rau('mdat'), ...rau('linhc', 0.6), ...buoc('mdat')],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ ơi, tớ không gõ cửa nữa đâu, tớ nhìn thẳng vào trong luôn! Quác quác, to lên nào!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.6, 2]], ['delay', 900, ['loa', 2400, [C - 1.4, 3]]], ['delay', 2200, ['show', 'thapcat']], ['delay', 2200, ['size', 'thapcat', 1, 1500, 0.05]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3700, ['show', 'mdat']], ['delay', 3700, ['show', 'linhc']], ['delay', 3300, ['fx', { at: 'be', d: [0, 1.4, 0.5] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 0.8, 2.4]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 0.7, 2.4]]]] },
        { voice: 'gachdat', speaker: 'Chú Gạch Đất', text: 'Chú cắt đôi mô hình cho dễ xem. Đàn mối sống ở tổ dưới mặt đất, còn ngọn tháp bên trên toàn ống là ống. Bé rê ống nhòm tìm nhé!',
          focus: TO, do: [['show', 'thapcat'], ['show', 'mdat'], ['show', 'linhc'], ['size', 'thapcat', 1, 0], ['path', 'mdat', [P(-0.225, 0.160, -0.035), P(-0.205, 0.160, -0.030), P(-0.185, 0.161, -0.038), P(-0.205, 0.160, -0.045)], 9000, { loop: true, pitch: 0 }]],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm tìm bốn chỗ', focus: { ...TO, target: [C, 1.0, -1.62], dist: 3.35 }, from: [C - 1.45, 1.25, -1.4], targets: [{ at: P(-0.012, 0.036), label: 'Mối chúa' }, { at: P(0.070, 0.097), label: 'Vườn nấm' }, { at: P(c(0.27), 0.27), label: 'Ống giữa' }, { at: P(O(-1, 0.25), 0.25), label: 'Ống sát vỏ' }], doneText: '🎉 Vườn nấm là bếp ăn của cả đàn!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Vỏ tháp mỏng, có những lỗ li ti cho khí thấm qua. Lỗ thật bé tí, mô hình phóng to ra đấy. Bé chạm từng chỗ xem nào!',
          focus: TO, do: [['show', 'lo'], ['show', 'mdat'], ['show', 'linhc']],
          interactive: { type: 'tap', hint: '✨ Chạm bốn chỗ có lỗ li ti', focus: TO, targets: LO.map(([s, y], k) => ({ at: P(O(s, y) + s * 0.03, y + 0.003), size: 74, do: [['show', `lo/lo${k + 1}`], ['size', `lo/lo${k + 1}`, 1, 400, 0.2], ['sfx', 'bubble'], ['path', `ra${k}`, ra(k), 1700, { face: false }], ['path', `vao${k}`, vao(k), 1700, { face: false }], ['delay', 1750, ['hide', `ra${k}`]], ['delay', 1750, ['hide', `vao${k}`]]] })), settleMs: 1900, doneText: '🟠 Khí cũ ra, 🔵 khí mới vào!' } },
        { voice: 'gachdat', speaker: 'Chú Gạch Đất', text: 'Ở tháp mối bên Ấn Độ, ban ngày vỏ ấm lên, khí theo ống sát vỏ đi lên, rồi xuống ống giữa. Bé kéo cho trời tối, xem khí đổi hướng nhé!',
          focus: TO, do: [...HIEN, ...tham(false), ...NGAY],
          interactive: { type: 'slider', hint: '🌙 Kéo từ ban ngày sang ban đêm', from: '☀️', to: '🌙', focus: TO, drive: [['turn', 'troi/vong', [0, 0, 225], [0, 0, 45]], ['light', 'night', 'day']], steps: [{ at: 0.55, hint: '🔄 Vỏ nguội, khí đổi hướng kìa', do: [...DEM, ['glow', 'troi/vong', 0.75, 900], ['sfx', 'wind', 0.5]] }], doneText: '🔄 Đêm đến, khí đi vòng ngược lại!', onDone: [['light', 'night', 0]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Đêm xuống, vỏ nguội đi, khí lại xuống sát vỏ và lên ống giữa. Khí cũ màu cam thấm ra ngoài, như cả tòa tháp đang thở!',
          focus: { ...TO, target: [C, 1.10, -1.62], dist: 3.55 }, do: [['light', 'night', 0], ...HIEN, ['turn', 'troi/vong', [0, 0, 225], 0], ...DEM, ['glow', 'troi/vong', 0.75, 0]] },
        { voice: 'gachdat', speaker: 'Chú Gạch Đất', text: 'Tháp không phải máy làm mát đâu, nó giúp đổi khí cũ lấy khí mới. Nắng hay gió góp sức nhiều hơn thì các nhà khoa học còn đang tìm hiểu.',
          focus: { target: [C + 1.0, 1.10, -0.9], yaw: 0, pitch: 4, dist: 4.4, fov: 41, up: 0.03 },
          do: [['light', 'day', 2400], ['turn', 'troi/vong', [0, 0, 405], 2600, [0, 0, 225]], ['glow', 'troi/vong', 0, 1500], ...tham(false), ...NGAY, ['walk', 'com', [C + 0.85, 0.45], [C + 1.0, 3], 1.4], ['walk', 'gachdat', [C + 1.85, 0.05], [C + 1.4, 3], 1.2], ['delay', 800, ['pose', 'gachdat', 'pointAt', [C + 1.2, 1.0], true]], ['delay', 3600, ['pose', 'gachdat', 'cheer', [C + 1.5, 3], true]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Vậy là chủ nhà ở ngay dưới chân tớ, bận quá nên không ra mở cửa thôi! Đính chính, đính chính! Tớ về sửa tin ngay!',
          focus: { target: [C - 1.05, 1.08, -0.8], yaw: 0, pitch: 4, dist: 4.5, fov: 41, up: 0.04 },
          do: [['walk', 'doozie', [C - 1.45, 0.4], [C - 1.3, 3], 1.4], ['walk', 'vet', [C - 2.25, 0.45], [C - 1.5, 4], 1.5], ['delay', 900, ['xu', 1200]], ['delay', 3000, ['loa', 2400, [C - 1.6, 4]]], ['delay', 3300, ['pose', 'doozie', 'clap', [C - 1.0, 3]]], ['delay', 3300, ['pose', 'com', 'clap', [C + 0.8, 3]]]] },
      ] },
    { id: 's4', title: 'Trả lại nhà cho mối', zone: 'a', light: 'dusk',
      camera: { target: [A + 1.35, 1.12, -0.5], yaw: 0, pitch: 6, dist: 6.1, fov: 41 }, close: { target: [A + 1.5, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.6, z: 0.15, yaw: 10 }, com: { x: A + 1.75, z: 0.35, yaw: 12 }, cunkl: { x: A + 0.95, z: 0.45, yaw: 20 }, doozie: { x: A + 0.05, z: 0.3, yaw: 22 }, gachdat: { x: A + 0.45, z: -0.6, yaw: 12 } },
      setup: [0, 1, 2, 3].map((k) => ['spin', `gio${k}/banh`, 'z', [-40, -55, -70, -45][k]]),
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Không ai trả lời đâu có nghĩa là không có ai! Bé cầm miếng lau, xóa dòng tin vội này giúp tớ nhé!',
          do: [['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true], ['delay', 900, ['pose', 'com', 'cheer', [A + 1.9, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin mới đã kiểm kỹ!', onDone: [['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Tít báo còn gọi nhầm nhà của người ta. Bé chạm vào chỗ đó rồi chọn lời đúng thay vào nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['walk', 'com', [A + 1.95, 0.25], [A + 2.2, 3], 1.4], ['delay', 700, ['pose', 'com', 'wave', [A + 2.2, 3], true]]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ gọi nhầm', words: ['Tháp đất đỏ', 'là lâu đài cát bỏ quên', 'giữa đồng cỏ'], wrongPart: 1, options: ['là ống khói nhà máy', 'là nhà của đàn mối'], answer: 1, wrong: '🤔 Nhớ xem ai ngậm đất vá tường nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'gachdat', speaker: 'Chú Gạch Đất', text: 'Gặp ụ mối ngoài đồng, mình chỉ đứng ngắm, đừng trèo hay đạp lên. Chú cũng học đàn mối đấy: nhà vòm nào chú cũng chừa lỗ thông khí.',
          focus: { target: [A - 0.1, 1.05, -0.6], yaw: 0, pitch: 4, dist: 3.8, fov: 41, up: 0.04 },
          do: [['walk', 'gachdat', [A + 0.25, -0.5], [A + 0.2, 3], 1.2], ['walk', 'doozie', [A - 0.55, 0.3], [A, 3], 1.4], ['delay', 1100, ['pose', 'gachdat', 'wave', [A + 0.2, 3], true]], ['delay', 3800, ['pose', 'gachdat', 'pointAt', [A - 0.4, 1.0], true]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Nhà mình cũng cần đổi khí. Đố bé: trong phòng thấy bí bí thì làm gì?',
          do: [['walk', 'cunkl', [A + 1.0, 0.55], [A + 1.1, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A + 1.1, 4], true]]],
          interactive: { type: 'pick', hint: '🪟 Phòng bí thì mình làm gì?', options: ['Nhờ người lớn cùng mở cửa sổ', 'Đóng kín hết các cửa'], answer: 0, wrong: '🤔 Khí cũ biết ra lối nào? Chọn lại nhé!', doneText: '🌬️ Khí mới vào phòng rồi!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.1, 4]], ['pose', 'doozie', 'cheer', [A, 3]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Hoàng hôn phủ hồng ngọn tháp đất. Bé giải nốt hai câu đố để nhận Thẻ Siêu Lạ số hai mươi sáu nhé!',
          do: [['pose', 'com', 'cheer', [A + 1.8, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Tháp đất đỏ giữa đồng cỏ là gì?', options: ['Đồ chơi bỏ quên', 'Hang của thỏ', 'Tháp của đàn mối'], answer: 2, praise: 'Đúng rồi! Cả đàn ở tổ ngay bên dưới.', hint: 'Nhớ ai ngậm đất vá tường nhé!' },
            { q: 'Các ống trong tháp giúp đàn mối làm gì?', options: ['Đổi khí cho tổ', 'Chứa nước mưa', 'Phát nhạc'], answer: 0, praise: 'Giỏi quá! Khí cũ ra, khí mới vào.', hint: 'Nhớ mấy hạt màu cam, màu xanh nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ hai mươi sáu vào sổ! Ơ, gió từ Nam Đại Dương nhắn tin: có bạn chim bay mãi, bay mãi mà không mỏi. Lên xe thôi!',
          do: [['walk', 'vet', [A + 0.35, 0.55], [A + 0.5, 4], 2.4], ['walk', 'cunkl', [A + 1.25, 0.5], [A + 1.0, 3], 1.4], ['delay', 1500, ['loa', 3000, [A + 0.5, 4]]], ['delay', 3600, ['pose', 'doozie', 'gasp', [A - 0.3, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1.4, 1.5, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
