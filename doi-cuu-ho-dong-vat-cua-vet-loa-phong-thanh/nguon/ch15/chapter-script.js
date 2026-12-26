// Chương 15 · Đàn ngỗng trời bay hình chữ V (sau lưng gió đè xuống, ngoài đầu cánh gió nâng lên, thay nhau bay đầu). Nguồn: facts/ch15.md
// Ba khu trên một lối đi: a chòi đếm chim bên hồ Bà Dương (x -12,5) · b gò gió và bãi cỏ của ngỗng (x 0) · c sân khấu gió (x 12,5)
const A = -12.5, B = 0, C = 12.5, rad = Math.PI / 180;
const BANG = { target: [A + 3.25, 0.84, -0.5], yaw: 0, pitch: 5, dist: 3.0, fov: 40, up: 0.05 };
const TO = { target: [C, 1.60, -1.8], yaw: 0, pitch: 8, dist: 4.7, fov: 41, up: 0.02 };
const TROI = { target: [B + 0.2, 2.75, -4.6], yaw: 0, pitch: 2, dist: 6.0, fov: 41, up: 0.02 };
const NGONG = { target: [B + 0.50, 0.36, -2.1], yaw: 0, pitch: 6, dist: 1.36, fov: 40, up: 0.04 };
// một mặt phẳng bay: quay hướng `phi` quanh trục đứng rồi ngả `th` độ về phía máy quay; pos(lùi, sang bên, cao) là chỗ của một bạn trong đội hình
function khung(P0, s, phi, th) {
  const [cp, sp, ct, st] = [Math.cos(phi * rad), Math.sin(phi * rad), Math.cos(th * rad), Math.sin(th * rad)], M = [[cp, 0, sp], [st * sp, ct, -st * cp], [-ct * sp, st, ct * cp]];
  const rot = [Math.atan2(M[2][1], M[2][2]) / rad, Math.asin(-M[2][0]) / rad, Math.atan2(M[1][0], M[0][0]) / rad];
  return { rot, s, at: P0, pos: (u, v, h = 0) => M.map((r, i) => +(P0[i] + s * (r[0] * -u + r[1] * h + r[2] * v)).toFixed(4)) };
}
// cánh vỗ: vai nâng hạ, bàn cánh đi trễ một chút
const vo = (k, a = 26, hz = 1.3, ph = 0) => [['flap', `${k}/vaiA`, 'x', a, hz, ph], ['flap', `${k}/vaiB`, 'x', -a, hz, ph], ['flap', `${k}/tayA`, 'x', a * 0.75, hz, ph - 0.16], ['flap', `${k}/tayB`, 'x', -a * 0.75, hz, ph - 0.16]];
const tre = (ms, L) => L.map((c) => ['delay', ms, c]);
const V7 = [[0, 0], [0.6, 0.6], [0.6, -0.6], [1.2, 1.2], [1.2, -1.2], [1.8, 1.8], [1.8, -1.8]];
const bayDan = (ten, pts, ms, s) => V7.flatMap(([u, v], i) => {   // cả đàn trôi ngang trời, ngả lưng về phía bé cho thấy rõ chữ V
  const K = khung([0, 0, 0], s, -12, 48), d = K.pos(u * 0.84, v * 0.55); return [['path', `${ten}${i}`, pts.map((p) => p.map((c, j) => c + d[j])), ms, { ease: false, face: false }]];
});
const an = (ten, n) => Array.from({ length: n }, (_, i) => ['hide', `${ten}${i}`]);
// đàn trên trời khu b
const KB = khung([B + 1.55, 2.75, -4.6], 1.7, -14, 46), kb = ([u, v]) => KB.pos(u * 0.84, v * 0.62);
const LON = [[0.25, -0.35], [0.1, 0.95], [1.15, -0.55], [1.05, 0.5], [0.75, -1.45], [2.1, 0.95], [2.15, -0.95]], LECH = [[0, 0], [0.6, 0.6], [0.6, -0.6], [1.2, 1.2], [2.3, 2.1], [1.75, 1.7], [1.2, -1.2]], XIEN = [[0.15, -0.1], [0.65, 0.4], [-0.35, -0.6], [1.15, 0.9], [2.15, 1.9], [1.65, 1.4], [-0.85, -1.1]];
const duong = V7.map((p, i) => [LON[i], p, LECH[i], XIEN[i]].map(kb));
// sân khấu gió khu c
const KC = khung([C, 1.00, -1.15], 1.85, -90, 42), G = 0.49, CHO = [[0, 0], [G, G], [G, -G], [2 * G, 2 * G], [2 * G, -2 * G]].map(([u, v]) => KC.pos(u, v));
const SAU = KC.pos(0.62, 0, -0.03), GIUA = CHO[1], XA = KC.pos(G, 2 * G, 0);
const RAI = { n2: KC.pos(-0.05, -0.98, -0.02), n3: KC.pos(0.0, 1.0, 0), n4: KC.pos(1.04, 0.0, 0) }, LAC = { n2: 14, n3: -16, n4: 10 };
const to = (k, c, hidden = true) => ({ zone: 'c', model: 'ngong', scale: KC.s, at: c, rot: KC.rot, hidden });
const nhip = (k) => [['turn', `${k}/co`, [0, { n0: 16, n1: -16, n2: 16, n3: -16, n4: 16 }[k], 16], 0], ['turn', `${k}/dau`, [0, { n0: 34, n1: -34, n2: 34, n3: -34, n4: 34 }[k], 26], 0], ...vo(k, 20, 1.0, { n0: 0, n1: 0.88, n2: 0.88, n3: 0.76, n4: 0.76 }[k])];
const du = ['n0', 'n1', 'n2', 'n3', 'n4'].flatMap((k, i) => [['show', k], ['put', k, CHO[i], KC.rot, 0], ...nhip(k)]);
const doi = (dau, len, cuoi, dich) => [   // bạn bay đầu dạt ra ngoài, lùi xuống cuối hàng; hai bạn cùng bên tiến lên
  ['sfx', 'honk', 0.8], ['path', dau, [KC.at, KC.pos(-0.18, dich * 0.62, -0.10), KC.pos(0.05, dich * 1.25, -0.12), KC.pos(0.75, dich * 1.50, -0.06), KC.pos(2 * G, dich * 2 * G)], 3000, { face: false }],
  ['delay', 900, ['path', len, [KC.pos(G, dich * G), KC.at], 1600, { face: false }]], ['delay', 1300, ['path', cuoi, [KC.pos(2 * G, dich * 2 * G), KC.pos(G, dich * G)], 1500, { face: false }]], ['delay', 800, ['sfx', 'whoosh', 0.5]]];
const cui = (k, ms = 900) => [['turn', `${k}/co1`, [0, 0, -78], ms], ['turn', `${k}/co2`, [0, 0, -34], ms], ['turn', `${k}/dau`, [0, 0, 14], ms]], ngang = (k, ms = 900) => [['turn', `${k}/co1`, [0, 0, 0], ms], ['turn', `${k}/co2`, [0, 0, 0], ms], ['turn', `${k}/dau`, [0, 0, 0], ms]];
const dung = (at, yaw, s = 1.7) => ({ zone: 'b', model: 'ngongdung', at, rot: [0, yaw, 0], scale: s * 1.22 });
export const CHAPTER_SCRIPT = {
  n: 15, id: 'dongvatla-ch15', v: 1, icon: '🪿', title: 'Đàn ngỗng trời bay hình chữ V',
  lesson: 'Ngỗng trời bay chữ V để nhờ gió bạn trước nâng, rồi thay nhau bay đầu. Việc khó, cả nhóm cùng thay phiên nhé!',
  cast: [['giang', 'Bà Sếu Giang', 1.12]],
  props: {
    ...Object.fromEntries(V7.map((_, i) => [`a${i}`, { zone: 'a', model: 'ngong', scale: 2.2, at: [A - 9, 3.9, -6], rot: khung([0, 0, 0], 1, -12, 48).rot, hidden: true, first: true }])),
    ...Object.fromEntries(V7.map((_, i) => [`b${i}`, { zone: 'b', model: 'ngong', scale: KB.s, at: duong[i][0], rot: KB.rot, hidden: false, first: true }])),
    d1: dung('ng1', -12, 1.75), d2: dung('ng2', 196, 1.6), d3: dung('ng3', 24, 1.6), d4: dung('ng4', 160, 1.5), d5: dung('ng5', 205, 1.5),
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    n0: to('n0', CHO[0]), n1: to('n1', SAU), n2: to('n2', CHO[2]), n3: to('n3', CHO[3]), n4: to('n4', CHO[4]),
    gio: { zone: 'c', scale: KC.s, at: KC.at, rot: KC.rot, hidden: true, off: ['xoay', 'len', 'xuong'] },
    vong: { zone: 'c', scale: KC.s, at: KC.at, rot: KC.rot, hidden: true, off: ['v1', 'v2', 'v3', 'v4'] },
  },
  flocks: [{ model: 'chim', at: [B + 1, 6.4, -30], r: [14, 0.6, 2], n: 9, v: 0.6, s: 1.5, kind: 'fly' }, { model: 'chim', at: [C + 3, 6.2, -28], r: [11, 0.5, 2], n: 7, v: 0.6, s: 1.4, kind: 'fly', ph: 2 }],
  dress: [], butterflies: [],
  scenes: [
    { id: 's1', title: 'Chữ V trên trời', zone: 'a', light: 'dawn',
      camera: { target: [A + 0.35, 1.22, -0.5], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [A + 0.3, 0.72, -0.4], yaw: 0, pitch: 5, dist: 3.7, fov: 41 },
      startActors: { vet: { x: A - 0.75, z: 0.25, yaw: 12 }, com: { x: A + 0.3, z: 0.05, yaw: 8 }, doozie: { x: A + 1.1, z: 0.2, yaw: -10 }, cunkl: { x: A - 1.6, z: 0.35, yaw: 25 }, giang: { x: A + 2.15, z: -0.5, yaw: -22 } },
      setup: [...V7.flatMap((p, i) => vo(`a${i}`, 27, 1.25, 1 - p[0] * 0.16)), ['emit', 'motes', [A, 1.0, -2.2], { loop: true, rate: 4, area: [3.4, 0.5, 1.2] }]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Sương sớm còn vương trên bãi lau. Xe Tin Nóng đỗ bên hồ Bà Dương, Trung Quốc, nơi ngỗng trời về tránh rét. Bà Sếu Giang đếm chim ra đón.',
          do: [['pose', 'giang', 'wave', [A + 1.6, 3]], ['delay', 1300, ['pose', 'com', 'wave', [A + 1.0, 2]]], ['delay', 1900, ['pose', 'doozie', 'wave', [A + 1.4, 2]]], ['delay', 2400, ['bay', 1400]]] },
        { voice: 'giang', speaker: 'Bà Sếu Giang', text: 'Suỵt, khẽ thôi các cháu! Bà đếm chim từ lúc trời còn tối. Chín trăm chín mươi bảy, chín trăm chín mươi tám...',
          focus: { target: [A + 1.6, 0.76, -0.5], yaw: 0, pitch: 5, dist: 3.0, fov: 41, up: 0.05 },
          do: [['walk', 'giang', [A + 1.95, -0.25], [A + 1.5, 3], 1.2], ['delay', 1300, ['pose', 'giang', 'pointAt', [A + 1.0, 1.6], true]], ['walk', 'doozie', [A + 1.15, 0.3], [A + 1.6, 2], 1.2], ['delay', 2000, ['pose', 'com', 'inspectGlasses', [A + 0.4, 3]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Bà ơi, trên trời kìa! Cả đàn vừa bay vừa kêu, xếp thành một chữ V to đùng! Ôi... bà đếm tới đâu rồi ạ?',
          focus: { target: [A + 0.5, 1.72, -1.0], yaw: 0, pitch: 1, dist: 6.6, fov: 42, up: 0.02 },
          do: [['sfx', 'honk', 0.8], ...bayDan('a', [[A + 0.6, 4.15, -6.4], [A + 2.8, 4.2, -6.4], [A + 4.4, 4.25, -6.4], [A + 6.4, 4.3, -6.4], [A + 9.4, 4.6, -6.6], [A + 14, 5.2, -7]], 26000, 2.2), ['delay', 700, ['pose', 'doozie', 'pointAt', [A + 1.5, 2.2], true]], ['delay', 1200, ['pose', 'com', 'gasp', [A + 0.5, 2]]], ['delay', 1500, ['pose', 'vet', 'gasp', [A - 0.5, 3]]], ['delay', 3800, ['pose', 'giang', 'gasp', [A + 1.7, 3]]], ['delay', 2600, ['sfx', 'honk', 0.8]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Để tớ nhìn kỹ đã... V, đúng là V! Tin nóng đây: đàn chim viết tên Vẹt lên trời! Tớ nổi tiếng rồi!',
          focus: BANG,
          do: [['walk', 'vet', [A + 2.72, 0.05], [A + 3.0, 3], 2.6], ['walk', 'giang', [A + 1.6, -0.7], [A + 2.2, 2], 1.3], ['walk', 'cunkl', [A + 0.9, 0.35], [A + 2.2, 3], 2.0], ['delay', 1700, ['pose', 'vet', 'pointAt', [A + 3.4, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 2.8, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, khoan! Voi, Vượn, Vịt cũng bắt đầu bằng chữ V mà. Chuyện này mình hỏi ai biết rõ chưa?',
          focus: { target: [A + 2.0, 0.80, -0.3], yaw: 0, pitch: 5, dist: 3.5, fov: 41, up: 0.05 },
          do: [...an('a', 7), ['walk', 'cunkl', [A + 1.75, 0.45], [A + 2.0, 4], 1.6], ['walk', 'vet', [A + 2.65, 0.42], [A + 2.5, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'pointAt', [A + 2.4, 2.2], true]], ['delay', 3000, ['xu', 1800]], ['delay', 3000, ['sfx', 'oops']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Bà Sếu Giang ơi, ngỗng trời xếp hàng như thế để làm gì ạ? Bà cho tụi cháu ra xem gần hơn chút nhé!',
          do: [['walk', 'com', [A + 0.7, 0.35], [A + 1.0, 3], 1.5], ['delay', 900, ['pose', 'com', 'cheer', [A + 1.0, 3], true]], ['walk', 'giang', [A + 1.45, -0.45], [A + 1.1, 3], 1.2], ['delay', 2200, ['pose', 'giang', 'wave', [A + 1.2, 3]]]] },
      ] },
    { id: 's2', title: 'Bãi cỏ của ngỗng trán trắng', zone: 'b', light: 'day',
      camera: { target: [B + 0.1, 1.45, -0.5], yaw: 0, pitch: 4, dist: 6.4, fov: 41 }, close: { target: [B - 0.2, 0.92, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { giang: { x: B - 1.55, z: 0.0, yaw: 25 }, vet: { x: B - 0.75, z: 0.45, yaw: 18 }, com: { x: B + 1.35, z: 0.1, yaw: -20 }, doozie: { x: B + 2.1, z: 0.3, yaw: -28 }, cunkl: { x: B - 2.4, z: 0.45, yaw: 35 } },
      setup: [...V7.flatMap((p, i) => [['show', `b${i}`], ['path', `b${i}`, [kb(p), kb(p)], 0, { face: false }], ...vo(`b${i}`, 25, 1.2, 1 - p[0] * 0.16)]), ...cui('d2', 0), ...cui('d3', 0), ...cui('d5', 0), ['flap', 'd2/co1', 'z', 7, 0.5], ['flap', 'd3/co1', 'z', 7, 0.42, 0.4], ['flap', 'd5/co1', 'z', 7, 0.46, 0.7], ['flap', 'd1/dau', 'y', 14, 0.16], ['flap', 'd4/co3', 'y', 22, 0.13]],
      beats: [
        { voice: 'giang', speaker: 'Bà Sếu Giang', text: 'Đây là ngỗng trán trắng. Bạn ấy bay từ phương Bắc rất xa về đây ăn cỏ. Mình đứng yên sau dây, đừng làm đàn chim giật mình.',
          do: [['pose', 'giang', 'wave', [B - 1.1, 3], true], ['delay', 1800, ['pose', 'giang', 'pointAt', [B - 0.7, 1.4], true]], ['delay', 1500, ['pose', 'com', 'gasp', [B + 0.8, 2]]], ['delay', 2600, ['sfx', 'honk', 0.8]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Tên là trán trắng, vậy trán bạn ấy trắng thật không nhỉ? Bé rê ống nhòm tìm giúp Cốm ba chỗ nhé!',
          focus: NGONG, do: [['pose', 'com', 'inspectGlasses', [B + 0.9, 2], true], ['flap', 'd1/dau', 'y', 0]],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm tìm ba chỗ', focus: NGONG, from: [B - 0.45, 0.62, -2.0], targets: [{ at: { at: 'd1/dau', d: [0.07, 0.03, 0.02] }, label: 'Trán trắng', size: 46 }, { at: { at: 'd1/than', d: [0.02, 0.03, 0.08] }, label: 'Bụng vằn đen', size: 46 }, { at: { at: 'd1', d: [0.03, 0.03, 0.04] }, label: 'Chân cam', size: 44 }], doneText: '🎉 Đúng ngỗng trán trắng rồi!', onDone: [['flap', 'd1/dau', 'y', 14, 0.16], ['sfx', 'honk', 0.8]] } },
        { voice: 'giang', speaker: 'Bà Sếu Giang', text: 'Đàn đang bay trên trời cũng là ngỗng trán trắng đấy. Bé kéo thanh cho đàn bay một quãng, rồi để ý hình nhé!',
          focus: TROI, do: V7.map((_, i) => ['path', `b${i}`, [duong[i][1], duong[i][0]], 1600, { face: false }]),
          interactive: { type: 'slider', hint: '🪿 Kéo cho đàn bay, nhìn hình đổi', from: '🌬️', to: '〰️', focus: TROI, drive: V7.map((_, i) => ['path', `b${i}`, duong[i], null, { face: false }]), steps: [{ at: 0.3, hint: '✌️ Thành chữ V rồi!', do: [['sfx', 'honk', 0.8]] }, { at: 0.62, hint: '👀 Ơ, một bên dài hơn' }, { at: 0.9, hint: '〰️ Giờ là một hàng xiên', do: [['sfx', 'honk', 0.8]] }], doneText: '〰️ Hình đổi liên tục luôn!' } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Lúc lộn xộn, lúc chữ V, lúc lại thành một vạch xiên. Viết tên mà đổi nét hoài thế thì ai đọc nổi?',
          focus: { target: [B - 0.95, 1.08, -0.3], yaw: 0, pitch: 3, dist: 3.9, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [B - 1.45, 0.45], [B - 1.1, 4], 1.8], ['walk', 'giang', [B - 2.2, -0.05], [B - 1.4, 2], 1.4], ['walk', 'vet', [B - 0.35, 0.5], [B - 0.6, 3], 1.2], ['delay', 1300, ['pose', 'cunkl', 'pointAt', [B - 1.0, 2.2], true]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ừ nhỉ, tên tớ đâu có lúc nào bị méo! Bay lệch nhau thế kia chắc phải có ích gì đó. Tớ đi soi thật kỹ đây!',
          do: [...V7.map((_, i) => ['path', `b${i}`, [duong[i][3], kb(V7[i])], 3200, { face: false }]), ['walk', 'vet', [B - 0.05, 0.55], [B + 0.2, 4], 1.4], ['walk', 'cunkl', [B - 1.75, 0.45], [B - 0.4, 3], 1.5], ['delay', 900, ['pose', 'vet', 'inspectGlasses', [B + 0.3, 4], true]], ['delay', 2900, ['bay', 1500]], ['delay', 3000, ['pose', 'com', 'clap', [B + 0.9, 3]]]] },
      ] },
    { id: 's3', title: 'Sân khấu gió', zone: 'c', light: 'golden',
      camera: { target: [C + 0.0, 1.36, -0.6], yaw: 0, pitch: 6, dist: 6.6, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.0, z: 0.1, yaw: 15 }, giang: { x: C + 2.95, z: -0.2, yaw: -28 }, com: { x: C + 1.5, z: 0.3, yaw: -25 }, doozie: { x: C - 1.2, z: 0.4, yaw: 15 }, cunkl: { x: C + 3.7, z: 0.35, yaw: -38 } },
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ, nhắm lên trời nào! Quác quác, mời một bạn ngỗng mô hình xuống đây, to lên, to lên!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.6, 2]], ['delay', 900, ['loa', 2400, [C - 1.2, 3]]], ['delay', 2200, ['size', 'n0', 1, 1500, 0.05]], ['delay', 2200, ['sfx', 'whoosh']], ...tre(2300, nhip('n0')), ['delay', 3300, ['sfx', 'honk', 0.8]], ['delay', 3400, ['fx', { at: 'be', d: [0, 1.1, 0.3] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 0.6, 2]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 0.8, 2]]]] },
        { voice: 'giang', speaker: 'Bà Sếu Giang', text: 'Cánh quạt xuống thì gió cuộn xoáy ở hai đầu cánh. Bé vuốt qua vuốt lại cho bạn ngỗng vỗ, xem gió chạy thế nào nhé!',
          focus: TO, do: [['size', 'n0', 1, 0], ...nhip('n0'), ...vo('n0', 8, 0.6), ['show', 'gio'], ['pose', 'giang', 'wave', [C + 1.5, 3]]],
          interactive: { type: 'swipe', hint: '🪽 Vuốt qua lại để vỗ cánh', at: { at: 'n0', d: [0, 0.12, 0.05] }, size: 210, need: 1100, focus: TO, drive: [['size', 'gio/xoay', [1, 1, 1], [0.04, 1, 1]]], during: [['sfx', 'whoosh', 0.35]], duringMs: 800, steps: [{ at: 0.02, do: vo('n0', 32, 1.3) }, { at: 0.5, hint: '🌀 Gió cuộn ra sau rồi kìa' }], doneText: '🌀 Hai xoáy gió ở hai đầu cánh!', onDone: [['show', 'gio/xoay'], ...vo('n0', 22, 1.0)] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ngay sau lưng, gió xanh đè xuống. Còn phía ngoài hai đầu cánh, gió cam lại dâng lên, như có ai nâng mình ấy!',
          focus: TO, do: [['size', 'n0', 1, 0], ['show', 'gio'], ['show', 'gio/xoay'], ['delay', 900, ['size', 'gio/xuong', 1, 700, [1, 0.05, 1]]], ['delay', 3600, ['size', 'gio/len', 1, 700, [1, 0.05, 1]]], ['delay', 900, ['sfx', 'wind']], ['delay', 3600, ['sfx', 'wind']]] },
        { voice: 'giang', speaker: 'Bà Sếu Giang', text: 'Bạn thứ hai bay ngay sau lưng nên bị gió đè, vỗ mệt phờ. Bé giữ nút cho bạn dạt sang bên, tới chỗ gió nâng thì thả!',
          focus: TO, do: [['show', 'gio'], ['hide', 'gio/xoay'], ['show', 'gio/xuong'], ['show', 'gio/len'], ['size', 'n1', 1, 700, 0.05], ...nhip('n1'), ...vo('n1', 38, 2.6)],
          interactive: { type: 'hold', label: '👇 Giữ để dạt sang', hint: '🪿 Tìm chỗ gió nâng', window: [0.40, 0.62], ms: 4200, focus: TO, drive: [['path', 'n1', [SAU, GIUA, XA], null, { face: false }]], steps: [{ at: 0.38, do: [...vo('n1', 17, 0.95, 0.88), ['sfx', 'ding', 0.5]] }, { at: 0.68, do: vo('n1', 36, 2.3) }], earlyDo: vo('n1', 38, 2.6), lateDo: vo('n1', 38, 2.6), early: '😮‍💨 Vẫn sau lưng, gió đè. Giữ thêm nhé!', late: '🍃 Xa quá, hết gió nâng rồi. Thử lại nhé!', doneText: '🍃 Gió nâng rồi, vỗ nhẹ tênh!', onDone: [['put', 'n1', GIUA, KC.rot, 350], ...nhip('n1'), ['fx', { at: GIUA, d: [0, 0.3, 0.2] }]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Lệch sang bên thì được gió bạn trước nâng, bay đỡ mệt hơn! Còn ba bạn đang lộn xộn, bé kéo từng bạn vào vòng sáng nhé!',
          focus: TO, do: [['hide', 'gio'], ['show', 'n1'], ['put', 'n1', GIUA, KC.rot, 0], ...nhip('n1'), ...nhip('n0'), ...['n2', 'n3', 'n4'].flatMap((k, i) => [['show', k], ['put', k, RAI[k], [KC.rot[0], KC.rot[1] + LAC[k], KC.rot[2] + LAC[k]], 0], ...nhip(k), ...vo(k, 30, 1.7 + i * 0.23, i * 0.37)]), ['show', 'vong'], ['show', 'vong/v2'], ['delay', 300, ['sfx', 'honk', 0.8]]],
          interactive: { type: 'drag', hint: '✨ Kéo ngỗng vào vòng sáng', focus: TO, seq: true, items: [
            { prop: 'n2', to: CHO[2], rot: KC.rot, size: 104, do: [['hide', 'vong/v2'], ['show', 'vong/v3'], ...nhip('n2'), ['sfx', 'ding']] },
            { prop: 'n3', to: CHO[3], rot: KC.rot, size: 104, do: [['hide', 'vong/v3'], ['show', 'vong/v4'], ...nhip('n3'), ['sfx', 'ding']] },
            { prop: 'n4', to: CHO[4], rot: KC.rot, size: 104, do: [['hide', 'vong/v4'], ...nhip('n4'), ['sfx', 'ding']] }], settleMs: 900, doneText: '✌️ Thành chữ V thật rồi!', onDone: [['hide', 'vong'], ['sfx', 'honk', 0.8], ['fx', { at: 'be', d: [0, 1.5, 0.3] }]] } },
        { voice: 'giang', speaker: 'Bà Sếu Giang', text: 'Bạn bay đầu không có ai nâng nên mệt nhất. Bé chạm vào bạn ấy để bạn khác lên thay. Ai cũng có lúc bay đầu!',
          focus: TO, do: [['hide', 'vong'], ...du],
          interactive: { type: 'tap', hint: '🔄 Chạm bạn bay đầu để đổi', focus: TO, seq: true, targets: [{ at: KC.pos(-0.06, 0, 0.12), size: 104, do: doi('n0', 'n2', 'n4', -1) }, { at: KC.pos(-0.05, 0, 0.12), size: 104, do: tre(2700, doi('n2', 'n1', 'n3', 1)) }], settleMs: 6200, doneText: '🔄 Đổi hai lượt, ai cũng được nghỉ!', onDone: [['sfx', 'honk', 0.8]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thì ra bay chữ V là để nhờ gió của nhau, lại còn thay phiên bay đầu! Đính chính, đính chính! Không phải viết tên tớ rồi.',
          focus: { target: [C + 0.1, 1.30, -1.0], yaw: 0, pitch: 6, dist: 5.9, fov: 41, up: 0.04 },
          do: [['walk', 'doozie', [C - 2.45, 0.15], [C - 1.0, 3], 2.6], ...['n0', 'n1', 'n2', 'n3', 'n4'].flatMap((k) => [['show', k], ...nhip(k)]), ['walk', 'vet', [C - 1.55, 0.45], [C - 1.3, 4], 1.5], ['delay', 700, ['xu', 1200]], ['delay', 2600, ['loa', 2400, [C - 1.5, 4]]], ['delay', 2800, ['pose', 'cunkl', 'clap', [C + 2.2, 3]]], ['delay', 3000, ['pose', 'com', 'clap', [C + 0.9, 3]]]] },
      ] },
    { id: 's4', title: 'Bản tin bên hồ chiều', zone: 'a', light: 'dusk',
      camera: { target: [A + 1.35, 1.16, -0.5], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [A + 1.6, 0.72, -0.4], yaw: 0, pitch: 5, dist: 3.7, fov: 41 },
      startActors: { vet: { x: A + 2.7, z: 0.15, yaw: 10 }, com: { x: A + 1.65, z: 0.3, yaw: 12 }, cunkl: { x: A + 0.8, z: 0.35, yaw: 20 }, doozie: { x: A - 0.05, z: 0.1, yaw: 22 }, giang: { x: A + 2.05, z: -0.6, yaw: 5 } },
      setup: [...an('a', 7), ...V7.flatMap((p, i) => vo(`a${i}`, 27, 1.2, 1 - p[0] * 0.16))],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tiếc ghê, tớ cũng muốn có tên trên trời lắm! Nhưng tin sai thì phải xóa thôi. Bé lau bảng giúp tớ nhé!',
          do: [['pose', 'vet', 'pointAt', [A + 3.45, 0.9], true], ['delay', 800, ['pose', 'com', 'cheer', [A + 1.8, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin đã kiểm chứng đây!', onDone: [['pose', 'vet', 'cheer', [A + 2.75, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Ngỗng trời bay chữ V để làm gì nhỉ? Bé chạm vào chỗ sai trong dòng tít, rồi chọn điều mình vừa thử nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A + 1.95, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Ngỗng trời', 'bay chữ V', 'để viết tên Vẹt'], wrongPart: 2, options: ['để thi viết chữ đẹp', 'để nhờ gió nâng'], answer: 1, wrong: '🤔 Nhớ mấy mũi tên gió màu cam nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'giang', speaker: 'Bà Sếu Giang', text: 'Hồ này là trạm nghỉ của chim. Mình không xả rác, không ném bánh mì, thả diều thì ra chỗ thật xa. Vậy là đàn chim nghỉ ngon!',
          focus: { target: [A + 0.9, 1.58, -0.8], yaw: 0, pitch: 2, dist: 6.2, fov: 41, up: 0.04 },
          do: [['walk', 'giang', [A + 0.65, -0.35], [A + 0.9, 3], 1.4], ['delay', 1500, ['pose', 'giang', 'pointAt', [A + 1.1, 0.9], true]], ['walk', 'doozie', [A - 0.35, 0.2], [A + 0.2, 3], 1.4], ['sfx', 'honk', 0.8], ...bayDan('a', [[A + 0.8, 4.0, -6.4], [A + 3.0, 4.05, -6.4], [A + 4.6, 4.1, -6.4], [A + 6.6, 4.15, -6.4], [A + 9.6, 4.5, -6.6], [A + 14, 5.2, -7]], 26000, 2.2)] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Đàn ngỗng biết thay phiên bay đầu. Còn mình thì sao: bạn đang ôm chồng sách nặng mà mệt rồi, mình làm gì nào?',
          focus: { target: [A + 1.0, 0.74, -0.3], yaw: 0, pitch: 5, dist: 3.6, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [A + 1.0, 0.55], [A + 1.1, 4], 1.4], ['walk', 'giang', [A + 0.3, -0.5], [A + 0.9, 3], 1.2], ['delay', 900, ['pose', 'cunkl', 'wave', [A + 1.1, 4], true]]],
          interactive: { type: 'pick', hint: '📚 Bạn mệt rồi, mình làm gì?', options: ['Mình lên ôm thay', 'Giục bạn đi nhanh'], answer: 0, wrong: '🤔 Nhớ đàn ngỗng đổi bạn bay đầu nhé!', doneText: '🔄 Thay phiên nhau, cả nhóm đỡ mệt!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.1, 4]], ['pose', 'com', 'cheer', [A + 1.7, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Hai câu đố nhỏ này sẽ mở ra Thẻ Siêu Lạ số mười lăm. Bé thử xem!',
          do: [...an('a', 7), ['pose', 'com', 'cheer', [A + 1.6, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Vì sao ngỗng trời bay hình chữ V?', options: ['Để khoe bộ lông mới', 'Để viết tên bạn Vẹt', 'Để nhờ gió bạn trước nâng'], answer: 2, praise: 'Đúng rồi! Lệch sang bên là được gió nâng.', hint: 'Nhớ chỗ có mũi tên gió đi lên nhé!' },
            { q: 'Bạn bay đầu mệt thì đàn làm gì?', options: ['Bạn khác lên thay', 'Cả đàn mắng bạn ấy', 'Bỏ bạn ấy lại'], answer: 0, praise: 'Chính xác! Ai cũng có lúc bay đầu.', hint: 'Nhớ lúc bé chạm vào bạn bay đầu nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ số mười lăm đây rồi! Ơ, trời sắp tối mà có ai đang nhìn tớ... Cái đầu quay hẳn ra sau lưng! Lên xe mau!',
          do: [['walk', 'vet', [A + 0.25, 0.55], [A + 0.45, 4], 2.4], ['walk', 'doozie', [A - 0.7, 0.35], [A, 3], 1.5], ['walk', 'cunkl', [A + 1.05, 0.5], [A + 0.8, 4], 1.4], ['delay', 1500, ['loa', 3000, [A + 0.45, 4]]], ['delay', 3600, ['pose', 'doozie', 'gasp', [A - 0.3, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
