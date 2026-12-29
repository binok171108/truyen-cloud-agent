// Chương 14 · Gấu Bắc Cực: lông không màu, rỗng ruột; da đen; ấm nhờ lông dày và mỡ. Nguồn: facts/ch14.md
// Ba khu bên biển băng Xvan-bát: a trạm băng đỏ (x -12,5) · b mép băng, chòi ngắm (x 0) · c sân khấu băng (x 12,5). Gấu luôn ở tảng băng rất xa, chỉ thấy gần qua ống nhòm.
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A + 3.2, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const XA = { target: [A - 3.85, 0.52, -20], yaw: 0, pitch: 4, dist: 3.6, fov: 40, up: 0.04 };
const ONG = { target: [B + 1.75, 0.35, -19], yaw: 0, pitch: 5, dist: 9.6, fov: 41, up: 0.03 };
const BOI = { target: [B + 1.4, 0.35, -19.7], yaw: 0, pitch: 6, dist: 6.4, fov: 41, up: 0.03 };
const BAN = { target: [B + 2.25, 0.72, -0.98], yaw: 0, pitch: 12, dist: 1.75, fov: 40, up: 0.03 };
const TO = { target: [C + 0.1, 1.0, -1.6], yaw: 0, pitch: 7, dist: 4.1, fov: 41, up: 0.03 };
const SOI = { target: [C + 0.55, 1.16, -1.5], yaw: 0, pitch: 5, dist: 2.95, fov: 41, up: 0.02 };
const LOP = { target: [C + 0.45, 0.94, -1.6], yaw: 0, pitch: 10, dist: 3.5, fov: 41, up: 0.03 };
const X = C + 0.6, Z = -1.65, S = 0.3;                                  // chỗ khối cắt đứng trên bục băng
const CHO = { lopmo: [X, S + 0.21, Z], lopda: [X, S + 0.546, Z], loplot: [X, S + 0.585, Z], lopngoai: [X, S + 0.585, Z] };
const DOI = { loplot: [C + 1.48, S, -2.08], lopmo: [C + 1.96, S, -1.45], lopngoai: [C + 1.99, S, -2.08], lopda: [C + 1.46, S, -1.45] };
const L4 = Object.keys(CHO), nho = L4.flatMap((k) => [['put', k, DOI[k]], ['size', k, 0.36, 0], ['show', k]]);
const xong = L4.flatMap((k) => [['show', k], ['put', k, CHO[k]], ['size', k, 1, 0]]);
const xep = (k) => ({ prop: k, to: CHO[k], size: 84, do: [['size', k, 1, 420, 0.36], ['sfx', 'pop'], ['emit', 'star', { at: CHO[k], d: [0, 0.1, 0.4] }, { n: 5 }]] });
const song = (k, h = 0) => [['size', `${k}/miA`, 0.001, 0], ['size', `${k}/miB`, 0.001, 0], ['flap', `${k}/dau`, 'y', 7, 0.13, h], ['flap', `${k}/co`, 'z', 2.5, 0.22, h], ['flap', `${k}/taiA`, 'z', 9, 0.4, h], ['flap', `${k}/duoi`, 'y', 12, 0.7, h]];
const chop = (k, t) => ['A', 'B'].flatMap((m) => [['delay', t, ['size', `${k}/mi${m}`, 1, 90, 0.001]], ['delay', t + 190, ['size', `${k}/mi${m}`, 0.001, 110, 1]]]);
const bon = (k, a, hz) => [['flap', `${k}/truocA`, 'z', a, hz], ['flap', `${k}/truocB`, 'z', a, hz, 0.5], ['flap', `${k}/sauA`, 'z', a * 0.6, hz, 0.25], ['flap', `${k}/sauB`, 'z', a * 0.6, hz, 0.75]];
const khan = [['hold', 'com', 'khan1'], ['hold', 'doozie', 'khan2']];
const TREN = ['lopda/root', 'loplot/root', 'lopngoai/long'];               // ba lớp nằm trên lớp mỡ
const LEN = [0.30, 0.38, 0.33, 0.39, 0.28];                             // năm đốm hơi ấm bay cao bao nhiêu khi thiếu mỡ
const MB = [[B - 1.0, 0.17, -19.7], [B - 0.5, 0.17, -19.7], [B + 0.3, 0.34, -19.7], [B + 1.0, -0.50, -19.7], [B + 1.3, -0.74, -19.7], [B + 1.6, -0.74, -19.7], [B + 2.1, -0.42, -19.7], [B + 2.8, 0.36, -19.7], [B + 3.6, 0.18, -19.7], [B + 4.35, 0.17, -19.7]];
const CB = [[B - 2.3, 0.17, -19.2], [B - 2.0, 0.17, -19.2], [B - 1.2, 0.17, -19.2], [B - 0.3, 0.20, -19.2], [B + 0.6, 0.25, -19.2], [B + 1.1, -0.40, -19.2], [B + 1.6, -0.50, -19.2], [B + 2.1, -0.30, -19.2], [B + 2.7, 0.28, -19.2], [B + 3.15, 0.17, -19.2]];
export const CHAPTER_SCRIPT = {
  n: 14, id: 'dongvatla-ch14', v: 2, icon: '🐻‍❄️', title: 'Gấu Bắc Cực lông trong suốt, da màu đen',
  lesson: 'Lông gấu Bắc Cực không màu, rỗng ruột, cả bộ nhìn thành trắng. Da thì đen. Gấu ấm nhờ lông dày và lớp mỡ.',
  cast: [['bangtroi', 'Chú Băng Trôi', 1.15]],
  props: {
    khan1: { zone: 'a', first: true, at: [A - 0.1, 0.4, 0.2], hold: { socket: 'FRONT', offset: [0, 0.066, 0.004], mang: true } },
    khan2: { zone: 'a', first: true, at: [A + 1.0, 0.4, 0.1], hold: { socket: 'FRONT', offset: [0, 0.158, 0.012] } },
    cuaso: { zone: 'a', at: 'cuaso', scale: 1.12 },
    xagau: { zone: 'a', model: 'gau', scale: 4.6, at: [A - 4.1, 0.15, -20], rot: [0, -16, 0] },
    xacon: { zone: 'a', model: 'gaucon', scale: 2.9, at: [A - 2.75, 0.15, -19.3], rot: [0, 198, 0] },
    chuV: { zone: 'a', at: [A - 16, 7, -30], scale: 1.5, hidden: true },
    gau: { zone: 'b', scale: 4.6, at: MB[0], hidden: true },
    con: { zone: 'b', model: 'gaucon', scale: 2.9, at: CB[0], hidden: true },
    haicau: { zone: 'b', scale: 3.4, at: 'hai', rot: [0, 200, 0] },
    vienda: { zone: 'b', at: [B + 2.0, 0.515, -0.98], rot: [0, 14, 0] },
    dabao: { zone: 'b', at: [B + 2.52, 0.51, -0.96], hidden: true },
    bao: { zone: 'b', at: [B + 2.0, 0.815, -0.98], rot: [0, 14, 0] },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    toto: { zone: 'c', model: 'gau', scale: 4.6, at: [C - 1.4, S, -1.9], rot: [0, -20, 0], hidden: true },
    tocon: { zone: 'c', model: 'gaucon', scale: 2.9, at: [C - 1.75, S, -1.22], rot: [0, -24, 0], hidden: true },
    soi: { zone: 'c', scale: 1, at: [C + 0.72, S + 0.12, -1.4], hidden: true },
    chum: { zone: 'c', scale: 1.25, at: [X, S + 0.06, Z], hidden: true },
    lopco: { zone: 'c', scale: 2.5, at: [X, S, Z], hidden: true },
    lopmo: { zone: 'c', scale: 2.5, at: CHO.lopmo, hidden: true },
    lopda: { zone: 'c', scale: 2.5, at: CHO.lopda, hidden: true },
    loplot: { zone: 'c', scale: 2.5, at: CHO.loplot, hidden: true },
    lopngoai: { zone: 'c', scale: 2.5, at: CHO.lopngoai, hidden: true },
    dahong: { zone: 'c', scale: 2.5, at: CHO.lopda, hidden: true },
    am: { zone: 'c', scale: 2.5, at: [X, S + 0.11, Z + 0.37], hidden: true },
    nhietke: { zone: 'c', scale: 1.1, at: [C + 1.5, S, -1.5], rot: [0, -8, 0], hidden: true },
  },
  flocks: [{ model: 'chim', at: [A + 2, 5.6, -24], r: [10, 0.7, 2], n: 6, v: 0.6, s: 1.6, kind: 'fly' }, { model: 'chim', at: [B + 3, 4.6, -26], r: [9, 0.6, 2], n: 5, v: 0.6, s: 1.7, kind: 'fly', ph: 2 }],
  dress: [], butterflies: [],
  moods: {
    bang: { glow: 0, fs: 34, fe: 110, sky: ['#3f8fd2', '#64ace2', '#94c8ec', '#cfe4f2', '#fdeed6'] }, day: { fs: 34, fe: 110, sky: ['#3f96d8', '#62b0e4', '#90ccec', '#cbe6f2', '#f2f4ee'] },
    dusk: { glow: 0.03, fs: 30, fe: 100, tint: [0.95, 0.90, 0.99], sky: ['#5880cc', '#7298dc', '#94ace4', '#c4c0ea', '#ffcfa8'] },
    night: { fs: 40, fe: 150, tint: [0.66, 0.78, 1.0], fog: '#5676b4', clear: [0.2, 0.3, 0.55], sky: ['#1c3474', '#26428a', '#2c4c94', '#33589c', '#4c70b0'], cloud: ['#5a78b8', '#33589c', 0.15] },
  },
  scenes: [
    { id: 's1', title: 'Đụn tuyết biết ngồi dậy', zone: 'a', light: 'bang',
      camera: { target: [A + 0.35, 1.14, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.3, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A - 1.0, z: 0.25, yaw: 12 }, com: { x: A - 0.1, z: 0.1, yaw: -4 }, doozie: { x: A + 0.8, z: 0.0, yaw: -14 }, cunkl: { x: A - 1.85, z: 0.35, yaw: 25 }, bangtroi: { x: A + 2.05, z: -0.75, yaw: -20 } },
      setup: [...khan, ['hide', 'gau'], ['hide', 'con'], ['show', 'xagau'], ['show', 'xacon'], ...song('xagau'), ...song('xacon', 0.4), ['put', 'xagau', [A - 4.1, -0.27, -20], [0, -16, 0]], ['turn', 'xagau/co', [0, 0, -22], 0], ['put', 'xacon', [A - 2.75, -0.08, -19.3], [0, 198, 0]], ['emit', 'smoke', 'khoi', { loop: true, rate: 2, area: [0.03, 0.02, 0.03] }]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Xoẹt xoẹt! Xe Tin Nóng thay bánh bằng thanh trượt, trượt tới trạm băng ở Xvan-bát, gần Bắc Cực. Chú Băng Trôi chuyên đo băng ra đón.',
          do: [['pose', 'bangtroi', 'wave', [A + 1.6, 3]], ['delay', 1400, ['pose', 'com', 'wave', [A + 0.4, 3]]], ['delay', 2100, ['pose', 'doozie', 'wave', [A + 1.2, 3]]]] },
        { voice: 'bangtroi', speaker: 'Chú Băng Trôi', text: 'Lại gần lò sưởi nào các cháu! Trời lạnh, mình mặc nhiều lớp áo, rồi quàng khăn cho kín cổ nhé.',
          focus: { target: [A + 0.75, 0.92, -0.6], yaw: 0, pitch: 5, dist: 3.9, fov: 41, up: 0.03 },
          do: [['walk', 'bangtroi', [A + 1.7, -0.45], [A + 1.2, 3], 1.2], ['delay', 1300, ['pose', 'bangtroi', 'wave', [A + 1.2, 3], true]], ['delay', 1800, ['pose', 'com', 'cheer', [A + 0.3, 3]]], ['delay', 2600, ['pose', 'doozie', 'cheer', [A + 0.9, 3]]], ['sfx', 'wind', 0.4]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tớ khỏi cần khăn, tớ mặc sẵn áo lông vũ rồi! Ủa, đụn tuyết đằng xa kia... có mũi đen, lại vừa nhỏm dậy nữa!',
          focus: XA,
          do: [['put', 'xagau', [A - 4.1, -0.27, -20], [0, -16, 0]], ['turn', 'xagau/co', [0, 0, -22], 0], ['delay', 2300, ['turn', 'xagau/co', [0, 0, 6], 1500, [0, 0, -22]]], ['delay', 3300, ['put', 'xagau', [A - 4.1, 0.15, -20], [0, -16, 0], 1500]], ['delay', 4300, ['put', 'xacon', [A - 2.75, 0.15, -19.3], [0, 198, 0], 1100]], ...chop('xagau', 5600), ...chop('xacon', 6300), ['delay', 3300, ['emit', 'snow', [A - 4.0, 0.6, -19.4], { n: 14, area: [0.8, 0.2, 0.2] }]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Có ai đó quét sơn trắng kín người bạn gấu Bắc Cực! Quác, tớ viết ngay kẻo nguội tin!',
          focus: BANG, via: [1.5, 0.4],
          do: [['put', 'xagau', [A - 4.1, 0.15, -20], [0, -16, 0]], ['turn', 'xagau/co', [0, 0, 0], 300], ['put', 'xacon', [A - 2.75, 0.15, -19.3], [0, 198, 0]], ['walk', 'vet', [A + 2.72, 0.05], [A + 3.0, 3], 2.6], ['walk', 'bangtroi', [A + 1.7, -0.6], [A + 2.4, 2], 1.2], ['walk', 'cunkl', [A + 1.0, 0.35], [A + 2.2, 3], 2.2], ['delay', 1700, ['pose', 'vet', 'pointAt', [A + 3.4, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 2.8, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, sơn á? Cậu có thấy xô sơn nào đâu? Đi, mình nhờ chú Băng Trôi dẫn tới chỗ ngắm, nhìn cho kỹ đã!',
          focus: { target: [A + 1.95, 0.72, -0.2], yaw: 0, pitch: 5, dist: 3.5, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [A + 1.72, 0.5], [A + 1.9, 4], 1.6], ['walk', 'vet', [A + 2.6, 0.45], [A + 2.4, 4], 1.4], ['delay', 1000, ['pose', 'cunkl', 'pointAt', [A + 2.2, 2.4], true]], ['delay', 2400, ['xu', 1700]], ['delay', 2500, ['sfx', 'oops']], ['delay', 3600, ['pose', 'bangtroi', 'cheer', [A + 1.8, 3]]]] },
      ] },
    { id: 's2', title: 'Sau hàng cờ cam', zone: 'b', light: 'day', carry: ['khan1', 'khan2'],
      camera: { target: [B + 0.1, 1.14, -0.5], yaw: 0, pitch: 6, dist: 6.1, fov: 41 }, close: { target: [B - 0.2, 0.92, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { bangtroi: { x: B - 1.5, z: -0.35, yaw: 20 }, vet: { x: B - 0.65, z: 0.35, yaw: 14 }, com: { x: B + 0.3, z: 0.1, yaw: -4 }, doozie: { x: B + 1.2, z: 0.2, yaw: -16 }, cunkl: { x: B - 2.4, z: 0.35, yaw: 30 } },
      setup: [...khan, ['hide', 'xagau'], ['hide', 'xacon'], ['show', 'gau'], ['show', 'con'], ...song('gau'), ...song('con', 0.4), ['put', 'gau', MB[0]], ['put', 'con', CB[0]], ['flap', 'haicau/dau', 'y', 14, 0.2], ['flap', 'haicau/duoi', 'y', 14, 0.35], ['size', 'dabao', 0.05, 0]],
      beats: [
        { voice: 'bangtroi', speaker: 'Chú Băng Trôi', text: 'Gấu Bắc Cực rất đẹp mà cũng rất nguy hiểm. Mình đứng sau hàng cờ, cách xa hơn năm trăm mét, và luôn có người gác đi cùng.',
          do: [['pose', 'bangtroi', 'wave', [B - 1.0, 3], true], ['delay', 2600, ['pose', 'bangtroi', 'pointAt', [B - 0.8, 1.6], true]], ['delay', 1500, ['pose', 'vet', 'inspectGlasses', [B - 0.3, 2]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Trắng trên nền trắng, khó tìm ghê! Bé rê ống nhòm qua mặt băng, tìm gấu mẹ, gấu con và bạn hải cẩu nhé!',
          focus: ONG, do: [['put', 'gau', MB[0]], ['put', 'con', CB[0]]],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm tìm ba bạn', focus: ONG, from: [B + 2.6, 0.2, -18], targets: [{ at: { at: 'gau', d: [0.1, 0.6, 0.2] }, label: 'Gấu mẹ', size: 56 }, { at: { at: 'con', d: [0, 0.35, 0.2] }, label: 'Gấu con' }, { at: { at: 'haicau', d: [0, 0.2, 0.2] }, label: 'Hải cẩu' }], doneText: '🐾 Mũi đen giúp mình tìm ra gấu!' } },
        { voice: 'bangtroi', speaker: 'Chú Băng Trôi', text: 'Hai mẹ con sắp bơi kìa! Lớp mỡ dày dưới da giúp gấu nổi và đỡ lạnh. Bé kéo cho hai bạn sang tảng băng bên kia nhé!',
          focus: BOI, do: [['put', 'gau', MB[0]], ['put', 'con', CB[0]], ...bon('gau', 20, 0.9), ...bon('con', 22, 1.2)],
          interactive: { type: 'slider', hint: '🏊 Kéo cho hai mẹ con bơi', from: '🧊', to: '🐾', focus: BOI, drive: [['path', 'gau', MB, null, { pitch: 0 }], ['path', 'con', CB, null, { pitch: 0 }]], steps: [{ at: 0.3, hint: '💦 Xuống nước rồi, bơi tiếp nào', do: [['sfx', 'splash'], ['emit', 'splash', [B + 1.1, -0.1, -19.3], { n: 14 }]] }, { at: 0.62, do: [['sfx', 'splash', 0.6], ['emit', 'splash', [B + 2.3, -0.1, -19.3], { n: 10 }]] }], doneText: '🐻‍❄️ Lên băng rồi, giũ nước nào!', onDone: [...bon('gau', 0, 1), ...bon('con', 0, 1), ['emit', 'drops', { at: 'gau', d: [0, 0.6, 0.2] }, { n: 16 }]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Nước biếc thế mà lông vẫn trắng, chẳng trôi giọt sơn nào! Chú Băng Trôi cho mình viên đá trong veo này. Bé bào nhỏ ra xem thành màu gì nhé!',
          focus: BAN, do: [['put', 'gau', MB[9]], ['put', 'con', CB[9]], ...bon('gau', 0, 1), ...bon('con', 0, 1), ['walk', 'com', [B + 0.8, -0.2], [B + 2, 0.4], 1.6], ['walk', 'doozie', [B + 3.75, -0.2], [B + 2.4, 1], 2.2], ['walk', 'bangtroi', [B - 0.1, -0.7], [B + 1.4, 2], 1.6], ['walk', 'vet', [B - 0.4, 0.4], [B + 0.6, 3], 1.4]],
          interactive: { type: 'swipe', hint: '🧊 Xoa qua xoa lại để bào đá', at: { at: 'vienda', d: [0, 0.3, 0] }, size: 200, need: 1100, focus: BAN, drive: [['size', 'vienda', [1, 0.42, 1], [1, 1, 1]], ['move', 'bao/bao', [0, -0.174, 0], [0, 0, 0]], ['size', 'dabao', 1, 0.05]], during: [['sfx', 'step', 0.4], ['emit', 'snow', { at: 'dabao', d: [-0.1, 0.34, 0.05] }, { n: 5, area: [0.12, 0.03, 0.08] }]], duringMs: 420, steps: [{ at: 0.01, do: [['show', 'dabao'], ['bob', 'bao', [0.05, 0, 0], 1.7]] }, { at: 0.5, hint: '❄️ Đá trong mà vụn thì trắng!' }], doneText: '❄️ Đá trong bào ra trắng tinh!', onDone: [['bob', 'bao'], ['show', 'dabao'], ['size', 'dabao', 1, 0], ['fx', 'dabao']] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ơ, đá trong mà vụn ra thì trắng như tuyết! Hay lông gấu cũng chơi trò này? Quác, phải soi một sợi mới biết!',
          focus: { target: [B + 1.4, 0.80, -0.3], yaw: 0, pitch: 5, dist: 4.1, fov: 41, up: 0.04 },
          do: [['show', 'dabao'], ['size', 'dabao', 1, 0], ['size', 'vienda', [1, 0.42, 1], 0], ['move', 'bao/bao', [0, -0.174, 0], 0], ['bob', 'bao'], ['walk', 'doozie', [B + 2.9, 0.1], [B + 2.2, 3], 1.4], ['walk', 'vet', [B + 1.45, 0.3], [B + 1.5, 4], 1.6], ['walk', 'cunkl', [B + 0.0, 0.3], [B + 0.8, 3], 1.8], ['delay', 1300, ['pose', 'vet', 'gasp', [B + 1.2, 4], true]], ['delay', 3600, ['pose', 'vet', 'cheer', [B + 1.1, 4], true]], ['delay', 2000, ['pose', 'doozie', 'gasp', [B + 2.6, 3]]]] },
      ] },
    { id: 's3', title: 'Bốn lớp áo ấm', zone: 'c', light: 'dusk', carry: ['khan1', 'khan2'],
      camera: { target: [C + 0.0, 1.2, -0.6], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.2, z: 0.05, yaw: 15 }, bangtroi: { x: C + 2.85, z: -0.45, yaw: -28 }, com: { x: C + 0.75, z: 0.3, yaw: -20 }, doozie: { x: C - 1.25, z: 0.4, yaw: 12 }, cunkl: { x: C + 1.95, z: 0.4, yaw: -28 } },
      setup: [...khan, ...song('toto'), ...song('tocon', 0.4), ['bob', 'toto/than', [0, 0.0016, 0], 0.32], ['hide', 'soi'], ...[1, 2, 3, 4].map((k) => ['bob', `soi/khi${k}`, [0.03, 0.014, 0], 0.3 + k * 0.05, k * 0.25]), ...nho, ...TREN.map((k) => ['move', k, [0, 0, 0], 0]), ...L4.map((k) => ['hide', k])],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ ơi, giúp tụi mình soi sợi lông gấu rụng trong hộp kính của trạm! Quác, to lên, to lên nào!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.8, 2]], ['delay', 900, ['loa', 2400, [C - 1.4, 3]]], ['delay', 2200, ['size', 'toto', 1, 1500, 0.05]], ['delay', 2100, ['show', 'toto']], ['delay', 2900, ['size', 'tocon', 1, 1100, 0.05]], ['delay', 2850, ['show', 'tocon']], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3600, ['size', 'soi', 1, 1300, 0.05]], ['delay', 3550, ['show', 'soi']], ['delay', 4700, ['fx', { at: 'be', d: [0.6, 1.2, 0.4] }]], ['delay', 3700, ['pose', 'doozie', 'gasp', [C - 0.8, 2]]], ['delay', 3800, ['pose', 'com', 'gasp', [C + 0.7, 2]]]] },
        { voice: 'bangtroi', speaker: 'Chú Băng Trôi', text: 'Đây là một sợi lông, chú mở một ô cửa cho dễ nhìn. Nó chẳng có màu gì cả! Bé rê ống nhòm xem trong sợi lông có gì nhé!',
          focus: SOI, do: [['walk', 'com', [C - 1.75, -0.42], [C - 0.6, 1], 1.8], ['show', 'toto'], ['show', 'tocon'], ['size', 'toto', 1, 0], ['size', 'tocon', 1, 0], ['show', 'soi'], ['size', 'soi', 1, 0]],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm tìm ba chỗ', focus: SOI, from: [C + 0.6, 0.75, -1.2], targets: [{ at: { at: 'soi', d: [-0.60, 0.55, 0.05] }, label: 'Ruột rỗng', size: 50 }, { at: { at: 'soi', d: [0.33, 1.02, 0] }, label: 'Vỏ trong mờ', size: 50 }, { at: { at: 'soi', d: [0.98, 1.21, -0.05] }, label: 'Ngọn nhọn', size: 46 }], doneText: '🎉 Không màu, rỗng ruột!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Một sợi thì trong mờ, thế cả bộ lông thì sao ạ? Bé xoay ngón tay để gom thật nhiều sợi lại với nhau nhé!',
          focus: TO, do: [['hide', 'soi'], ['show', 'chum'], ['size', 'chum/trang', 0.01, 0], ...tan(0)],
          interactive: { type: 'spin', hint: '🌀 Xoay để gom các sợi lại', at: { at: 'chum', d: [0, 0.6, 0.1] }, size: 210, turns: 3, focus: { ...TO, target: [C + 0.6, 1.02, -1.6], dist: 3.0 }, drive: tan(1), during: [['sfx', 'whoosh', 0.3]], duringMs: 800, steps: [{ at: 0.6, hint: '🤍 Nhiều sợi rồi... trắng dần kìa', do: [['size', 'chum/trang', 1, 1300, 0.05]] }], doneText: '🤍 Cả bó hóa thành màu trắng!', onDone: [...tan(0, true), ['size', 'chum/trang', 1, 0], ['fx', { at: 'chum', d: [0, 1.0, 0.2] }]] } },
        { voice: 'bangtroi', speaker: 'Chú Băng Trôi', text: 'Ánh sáng gặp vô số sợi lông thì dội ra khắp phía, nên mắt mình thấy trắng. Tuyết và đá bào cũng trắng kiểu đó đấy!',
          focus: { target: [C + 1.05, 1.0, -1.0], yaw: 0, pitch: 6, dist: 3.5, fov: 41, up: 0.03 },
          do: [['hide', 'soi'], ['show', 'chum'], ...tan(0, true), ['size', 'chum/trang', 1, 0], ['walk', 'bangtroi', [C + 2.1, -0.5], [C + 1.7, 3], 1], ['walk', 'com', [C - 0.05, -0.35], [C + 0.6, 2], 1.4], ['walk', 'cunkl', [C + 2.95, 0.35], [C + 2.2, 3], 1.5], ['delay', 900, ['pose', 'bangtroi', 'pointAt', [C + 1.7, 1.2], true]], ['delay', 1500, ['emit', 'light', { at: 'chum', d: [0, 0.9, 0.35] }, { ms: 3500, rate: 9, area: [0.4, 0.35, 0.1] }]], ['delay', 1500, ['emit', 'sparkle', { at: 'chum', d: [0, 0.9, 0.35] }, { ms: 3500, rate: 7, area: [0.45, 0.4, 0.1] }]]] },
        { voice: 'bangtroi', speaker: 'Chú Băng Trôi', text: 'Giờ xem gấu mặc mấy lớp áo ấm nào! Trên lớp cơ hồng, bé xếp lần lượt: mỡ dày, da đen, lông lót, rồi lông ngoài.',
          focus: LOP, do: [['walk', 'com', [C - 1.75, -0.42], [C - 0.6, 1], 1.8], ['walk', 'bangtroi', [C + 3.3, -0.5], [C + 2, 1], 1.5], ['walk', 'cunkl', [C + 2.6, 0.45], [C + 2, 3], 1.5], ['hide', 'chum'], ['show', 'lopco'], ['size', 'lopco', 1, 700, 0.05], ...nho],
          interactive: { type: 'drag', seq: true, hint: '🧥 Kéo từng lớp vào đúng chỗ', focus: LOP, items: L4.map(xep), doneText: '🧥 Đủ bốn lớp, ấm ơi là ấm!', onDone: [...xong, ['fx', { at: 'be', d: [0.6, 1.2, 0.5] }]] } },
        { voice: 'bangtroi', speaker: 'Chú Băng Trôi', text: 'Da đen đấy! Vì sao da đen thì các nhà khoa học vẫn đang tìm hiểu. Lúc mới sinh, da gấu con màu hồng, mấy tháng sau mới đen dần.',
          focus: { target: [C + 1.1, 0.96, -1.5], yaw: 0, pitch: 9, dist: 3.5, fov: 41, up: 0.04 },
          do: [['walk', 'bangtroi', [C + 2.25, -0.5], [C + 1.8, 3], 1.2], ['delay', 900, ['pose', 'bangtroi', 'pointAt', [C + 1.5, 1.2], true]], ...xong, ['show', 'lopco'], ['size', 'lopco', 1, 0], ['move', 'lopda/root', [0, 0, 0.09], 900], ['delay', 3000, ['show', 'dahong']], ['delay', 3000, ['put', 'dahong', [CHO.lopda[0], CHO.lopda[1] - 0.002, CHO.lopda[2] + 0.225]]], ['delay', 3000, ['size', 'dahong', [1, 1.12, 1], 0]], ['delay', 3050, ['sfx', 'pop', 0.5]], ['delay', 5600, ['fade', 'dahong', 0, 2400, 1]], ['delay', 8100, ['hide', 'dahong']], ...chop('tocon', 3400), ...chop('toto', 1800)] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ối, thiếu lớp mỡ là hơi ấm bay đi hết! Bé kéo cho lớp mỡ dày lên, giữ hơi ấm lại giúp bạn gấu nhé!',
          focus: LOP, do: [['walk', 'bangtroi', [C + 3.3, -0.5], [C + 2, 1], 1.5], ...xong, ['hide', 'dahong'], ['move', 'lopda/root', [0, 0, 0], 0], ['show', 'am'], ['show', 'nhietke'], ...mong(), ...LEN.map((_, k) => ['bob', `am/b${k + 1}`, [0, 0.012, 0], 0.8 + k * 0.1, k * 0.2]), ['sfx', 'wind']],
          interactive: { type: 'slider', hint: '🧈 Kéo cho lớp mỡ dày lên', from: '🥶', to: '🥰', focus: LOP, drive: day(), steps: [{ at: 0.5, hint: '🌡️ Ấm dần lên rồi kìa', do: [['sfx', 'ding', 0.5]] }], doneText: '🥰 Hơi ấm ở lại, ấm sực!', onDone: [['emit', 'hearts', { at: 'toto', d: [0.3, 0.9, 0.3] }, { n: 8 }]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Không hề có sơn! Lông không màu mà cả bộ trông trắng, da thì đen, ấm nhờ lông dày với mỡ. Đính chính, đính chính!',
          focus: { target: [C - 0.75, 0.90, -0.6], yaw: 0, pitch: 6, dist: 3.8, fov: 41, up: 0.04 },
          do: [['hide', 'am'], ['hide', 'nhietke'], ...xong, ...TREN.map((k) => ['move', k, [0, 0, 0], 0]), ['walk', 'vet', [C - 0.95, 0.05], [C - 0.7, 4], 1.7], ['walk', 'doozie', [C - 0.2, -0.3], [C - 0.7, 3], 1.4], ['delay', 700, ['xu', 1200]], ['delay', 2600, ['loa', 2400, [C - 1.6, 4]]], ['delay', 2800, ['pose', 'doozie', 'clap', [C - 1.1, 3]]], ...chop('toto', 2200)] },
      ] },
    { id: 's4', title: 'Bản tin dưới cực quang', zone: 'a', light: 'night', carry: ['khan1', 'khan2'],
      camera: { target: [A + 1.05, 1.62, -0.5], yaw: 0, pitch: 1, dist: 6.6, fov: 45 }, close: { target: [A + 1.6, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.65, z: 0.15, yaw: 10 }, com: { x: A + 1.65, z: 0.3, yaw: 12 }, cunkl: { x: A + 0.75, z: 0.35, yaw: 20 }, doozie: { x: A - 0.1, z: 0.1, yaw: 22 }, bangtroi: { x: A + 2.05, z: -0.85, yaw: 5 } },
      setup: [...khan, ['hide', 'gau'], ['hide', 'con'], ['show', 'xagau'], ['show', 'xacon'], ...song('xagau'), ...song('xacon', 0.4), ['glow', 'cuaso', 1, 0], ['emit', 'smoke', 'khoi', { loop: true, rate: 2, area: [0.03, 0.02, 0.03] }], ['emit', 'sparks', 'lo', { loop: true, rate: 2, area: [0.05, 0.03, 0.02] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Trời tối rồi, cực quang lung linh quá! Tin sai thì phải sửa ngay. Bé vuốt miếng lau, xóa giúp tớ dòng tin sơn sửa kia nhé!',
          do: [['pose', 'vet', 'pointAt', [A + 3.4, 0.9], true], ['delay', 900, ['pose', 'com', 'cheer', [A + 1.8, 3]]], ['delay', 1600, ['pose', 'doozie', 'gasp', [A + 0.2, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin đã kiểm chứng đây!', onDone: [['pose', 'vet', 'cheer', [A + 2.7, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít còn một chỗ chưa đúng. Bé chạm vào đó, rồi thay bằng điều mình vừa soi được nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['walk', 'com', [A + 2.05, 0.4], [A + 2.2, 3], 1.2], ['walk', 'bangtroi', [A + 1.85, -0.92], [A + 2.2, 2], 1.2], ['delay', 900, ['pose', 'com', 'wave', [A + 2.0, 3], true]]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Gấu Bắc Cực', 'có bộ lông', 'sơn trắng'], wrongPart: 2, options: ['không màu, rỗng ruột', 'giặt bằng tuyết'], answer: 0, wrong: '🤔 Nhớ sợi lông khổng lồ nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'bangtroi', speaker: 'Chú Băng Trôi', text: 'Gấu cần băng biển để đi lại và kiếm ăn. Trái Đất đang ấm lên nên băng tan sớm. Chú đo băng để mọi người cùng biết mà giữ.',
          focus: { target: [A + 0.95, 1.12, -0.7], yaw: 0, pitch: 3, dist: 4.4, fov: 43, up: 0.03 },
          do: [['walk', 'bangtroi', [A + 1.0, -0.6], [A + 1.1, 3], 1.4], ['walk', 'cunkl', [A + 0.3, 0.4], [A + 0.8, 3], 1.4], ['delay', 1500, ['pose', 'bangtroi', 'wave', [A + 1.2, 3], true]], ['walk', 'doozie', [A - 0.45, 0.1], [A + 0.4, 3], 1.4]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Ở nhà mình cũng giúp được, chỉ cần đỡ tốn điện thôi. Đố bé: lúc ra khỏi phòng, mình làm gì?',
          focus: { target: [A + 1.15, 0.92, -0.6], yaw: 0, pitch: 4, dist: 3.7, fov: 42, up: 0.05 },
          do: [['walk', 'cunkl', [A + 0.55, 0.55], [A + 0.8, 4], 1.4], ['walk', 'bangtroi', [A + 2.15, -0.7], [A + 1.6, 3], 1.3], ['walk', 'com', [A + 1.3, 0.35], [A + 1.2, 4], 1.2], ['delay', 900, ['pose', 'cunkl', 'wave', [A + 0.8, 4], true]]],
          interactive: { type: 'pick', hint: '💡 Ra khỏi phòng thì làm gì?', options: ['Tắt đèn đi', 'Bật hết đèn lên'], answer: 0, wrong: '🤔 Phòng không có ai, đèn sáng cho ai nhỉ?', doneText: '💡 Tắt đèn, cực quang càng đẹp!', onDone: [['glow', 'cuaso', 0, 700, 1], ['sfx', 'click'], ['pose', 'cunkl', 'cheer', [A + 0.8, 4]], ['pose', 'com', 'cheer', [A + 1.3, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Thẻ Siêu Lạ số mười bốn nằm sau hai câu đố này. Bé trả lời nhé!',
          do: [['glow', 'cuaso', 0, 0], ['pose', 'com', 'cheer', [A + 1.5, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Dưới bộ lông, da gấu Bắc Cực màu gì?', options: ['Trắng như tuyết', 'Màu đen', 'Hồng suốt đời'], answer: 1, praise: 'Đúng rồi! Da gấu màu đen.', hint: 'Nhớ lớp thứ hai bé vừa xếp nhé!' },
            { q: 'Gấu Bắc Cực ấm nhờ gì?', options: ['Lông dày và lớp mỡ', 'Lớp sơn trắng', 'Ngồi cạnh bếp lửa'], answer: 0, praise: 'Chính xác! Lông dày và mỡ giữ hơi ấm.', hint: 'Nhớ lúc lớp mỡ mỏng đi, hơi ấm bay đâu nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ số mười bốn về tay rồi! Quác, nhìn lên trời kìa! Ai xếp hình chữ V to đùng thế, chữ đầu tên tớ đấy nhé! Đuổi theo thôi!',
          focus: { target: [A + 0.75, 1.62, -0.5], yaw: 0, pitch: 0, dist: 5.6, fov: 46, up: 0.03 },
          do: [['show', 'chuV'], ['path', 'chuV', [[A - 17, 6.6, -30], [A - 4, 7.6, -30], [A + 6, 8.6, -30], [A + 22, 10, -31]], 11000, { ease: false, pitch: 0.2 }], ['walk', 'vet', [A + 0.75, 0.5], [A + 0.8, 4], 2.4], ['walk', 'cunkl', [A - 0.35, 0.5], [A + 0.2, 3], 1.5], ['delay', 1500, ['loa', 3000, [A + 0.9, 4]]], ['delay', 2600, ['pose', 'doozie', 'gasp', [A - 0.2, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1.6, 1.4, 0.4] }, { n: 22, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
// sáu nhúm sợi: k = 0 → lệnh đưa về chỗ tản ra (hoặc về gom, nếu gom = true); k = 1 → phần kéo theo ngón tay
function tan(k, gom = false) {
  const R = [0.62, 0.60, 0.66, 0.60, 0.62, 0.64];
  return R.flatMap((r, i) => {
    const a = Math.PI * 2 * i / 6 + 0.4, d = [+(Math.cos(a) * r).toFixed(3), 0, +(Math.sin(a) * r * 0.35).toFixed(3)], n = `chum/glassyc${i + 1}`;
    return k ? [['move', n, [0, 0, 0], d]] : [['move', n, gom ? [0, 0, 0] : d, 0]];
  });
}
// lớp mỡ mỏng dính: các lớp trên sụt xuống, hơi ấm bay lên cao, cột nhiệt tụt
function mong() { return [['size', 'lopmo', [1, 0.12, 1], 1100, 1], ...TREN.map((k) => ['move', k, [0, -0.1184, 0], 1100, [0, 0, 0]]), ...LEN.map((h, k) => ['move', `am/b${k + 1}`, [0, h, 0], 1500, [0, 0, 0]]), ['size', 'nhietke/cot', [1, 0.22, 1], 1300, 1]]; }
function day() { return [['size', 'lopmo', [1, 1, 1], [1, 0.12, 1]], ...TREN.map((k) => ['move', k, [0, 0, 0], [0, -0.1184, 0]]), ...LEN.map((h, k) => ['move', `am/b${k + 1}`, [0, 0.02 + 0.012 * (k % 3), 0], [0, h, 0]]), ['size', 'nhietke/cot', [1, 1, 1], [1, 0.22, 1]]]; }
