// Chương 7 · Cá chuồn biết lướt trên sóng (quẫy đuôi lấy đà, rời mặt nước mới xòe vây, lướt chứ không vỗ; thùy đuôi dưới nhúng xuống quẫy tiếp). Nguồn: facts/ch07.md
// Ba khu trên một lối đi: a bãi thuyền thúng (x -12,5) · b boong tàu gỗ giữa biển (x 0) · c đường băng trên cầu nổi (x 12,5). Mặt nước y = -0,24, boong và cầu nổi y = 0,14
const A = -12.5, B = 0, C = 12.5, WY = -0.24;
const BANG = { target: [A + 3.1, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const BIEN = { target: [B + 0.15, 0.22, -3.55], yaw: 0, pitch: 11, dist: 2.35, fov: 52, up: 0.03 };
const TO = { target: [C + 0.0, 0.94, -2.3], yaw: 0, pitch: 10, dist: 3.7, fov: 41, up: 0.03 };
const THAP = { target: [C - 0.1, 0.42, -2.3], yaw: 0, pitch: 11, dist: 3.5, fov: 41, up: 0.03 };
const DUOI = { target: [C - 0.55, 0.40, -2.4], yaw: 0, pitch: 11, dist: 3.1, fov: 41, up: 0.03 };
// vây: xòe ngang như cánh tàu lượn · cụp sát hai bên mình (gập ra sau rồi lật đứng)
const xoe = (k, ms = 500) => [['turn', `${k}/vaiA`, [0, 0, 0], ms], ['turn', `${k}/vaiB`, [0, 0, 0], ms], ['turn', `${k}/canhA`, [0, 0, 0], ms], ['turn', `${k}/canhB`, [0, 0, 0], ms], ['size', `${k}/canhA`, 1, ms], ['size', `${k}/canhB`, 1, ms], ['turn', `${k}/bungA`, [0, 0, 0], ms], ['turn', `${k}/bungB`, [0, 0, 0], ms]];
const xep = (k, ms = 400) => [['turn', `${k}/vaiA`, [0, -82, 0], ms], ['turn', `${k}/vaiB`, [0, 82, 0], ms], ['turn', `${k}/canhA`, [0, 0, 90], ms], ['turn', `${k}/canhB`, [0, 0, 90], ms], ['size', `${k}/canhA`, [0.42, 1, 1], ms], ['size', `${k}/canhB`, [0.42, 1, 1], ms], ['turn', `${k}/bungA`, [0, -70, 0], ms], ['turn', `${k}/bungB`, [0, 70, 0], ms]];
const quay = (k, a = 24, hz = 5) => [['flap', `${k}/cuong`, 'y', a * 0.45, hz], ['flap', `${k}/duoi`, 'y', a, hz, 0.15]];
const tre = (ms, L) => L.map((c) => ['delay', ms, c]);
const toe = (at, n = 14) => [['emit', 'splash', at, { n }], ['sfx', 'splash', 0.5]];
// một lượt lướt: vọt lên, xòe vây, là là mặt sóng, cụp vây rồi chui xuống
const LUOT = (x0, x1, z, h = 0.42) => [-0.75, -0.28, h * 0.62, h, h * 0.95, h * 0.62, -0.16, -0.8].map((y, i) => [x0 + (x1 - x0) * i / 7, y, z]);
const bay = (k, P, ms) => [['show', k], ...xep(k, 0), ['turn', `${k}/than`, [22, 0, 0], 0], ['path', k, P, ms, { pitch: 0.7, ease: false }], ...tre(ms * 0.145, toe([P[1][0], WY, P[1][2]])), ...tre(ms * 0.18, xoe(k, 320)), ...tre(ms * 0.80, xep(k, 260)), ...tre(ms * 0.86, toe([P[6][0], WY, P[6][2]])), ['delay', ms, ['hide', k]]];
const DEM = LUOT(B - 2.0, B + 2.8, -3.55, 0.42); DEM[0][1] = -0.53;   // lưng cá vừa nhô khỏi mặt nước
const MONG = [B + 0.10, 0.72, -2.75];
const vo = [['turn', 'mong/vaiA', [34, 0, 0], 190, [-22, 0, 0]], ['turn', 'mong/vaiB', [-34, 0, 0], 190, [22, 0, 0]], ['turn', 'mong/coA', [16, 0, 0], 190], ['turn', 'mong/coB', [-16, 0, 0], 190], ['delay', 210, ['turn', 'mong/vaiA', [-22, 0, 0], 300]], ['delay', 210, ['turn', 'mong/vaiB', [22, 0, 0], 300]], ['delay', 210, ['turn', 'mong/coA', [-10, 0, 0], 300]], ['delay', 210, ['turn', 'mong/coB', [10, 0, 0], 300]], ['sfx', 'beat', 0.7]];
const voMai = [['flap', 'mong/vaiA', 'x', 30, 1.5], ['flap', 'mong/vaiB', 'x', -30, 1.5], ['flap', 'mong/coA', 'x', 16, 1.5, 0.2], ['flap', 'mong/coB', 'x', -16, 1.5, 0.2]];
// cá khổng lồ: chỗ lướt trên không, chỗ lấy đà sát mặt nước, chỗ nhúng đuôi
const S = 6.5, CA = [C + 0.0, 0.42, -2.45], RY = -8;
const DA0 = [-0.65, -0.90, 0], DA1 = [0.05, -0.76, 0], VOT = [0.12, 0.02, 0], NHUNG = [0.05, -0.64, 0];
const daCa = [['turn', 'bigca/than', [0, 0, 10], 0], ...xep('bigca', 0)];
const luotCa = [['turn', 'bigca/than', [0, 0, 0], 0], ['move', 'bigca', [0, 0, 0], 0], ...xoe('bigca', 0)];
const DUOIN = [C - 1.30, WY + 0.02, -2.68];
const trot = (ms) => [['move', 'phao/day', [-2, 0, 0], ms, [0, 0, 0]]];
export const CHAPTER_SCRIPT = {
  n: 7, id: 'dongvatla-ch07', v: 1, icon: '🐟', title: 'Cá chuồn biết lướt trên sóng',
  lesson: 'Cá chuồn quẫy đuôi lấy đà, rời mặt nước mới xòe vây mà lướt. Cá vẫn là cá, không vỗ cánh như chim!',
  cast: [['thung', 'Bác Thuyền Thúng', 1.14]],
  props: {
    caa: { zone: 'a', model: 'cachuon', scale: 3.0, at: [A - 3, -0.8, -4], hidden: true },
    cab: { zone: 'b', model: 'cachuon', scale: 2.6, at: DEM[0], hidden: true },
    cac: { zone: 'b', model: 'cachuon', scale: 2.4, at: DEM[0], hidden: true },
    mong: { zone: 'b', model: 'mongbien', scale: 2.6, at: MONG, rot: [18, -14, 0], hidden: true },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    phao: { zone: 'c', at: [C, WY - 0.01, -1.42], first: true },
    bigca: { zone: 'c', model: 'cachuon', scale: S, at: CA, rot: [24, RY, 0], hidden: true, first: true },
    gio: { zone: 'c', scale: S, at: CA, rot: [24, RY, 0], hidden: true },
    vetnuoc: { zone: 'c', scale: 1.15, at: DUOIN, rot: [0, RY, 0], hidden: true },
  },
  moods: { dawn: { tint: [0.95, 0.93, 1.03] }, golden: { tint: [0.97, 0.98, 1.0] } },
  flocks: [{ model: 'chim', at: [A + 2, 5.0, -14], r: [9, 0.6, 2], n: 5, v: 0.7, s: 1.4, kind: 'fly' }, { model: 'chim', at: [B + 3, 5.4, -16], r: [10, 0.5, 2], n: 4, v: 0.6, s: 1.4, kind: 'fly', ph: 2 }, { model: 'chim', at: [C + 4, 5.2, -15], r: [9, 0.5, 2], n: 4, v: 0.6, s: 1.4, kind: 'fly', ph: 4 }],
  dress: [],
  butterflies: [],
  scenes: [
    { id: 's1', title: 'Rạng sáng ở bến thuyền thúng', zone: 'a', light: 'dawn',
      camera: { target: [A + 0.45, 1.10, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.3, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { thung: { x: A - 0.2, z: -0.85, yaw: 8 }, com: { x: A + 1.35, z: 0.1, yaw: -18 }, doozie: { x: A + 0.65, z: 0.25, yaw: -14 }, vet: { x: A - 0.95, z: 0.35, yaw: 14 }, cunkl: { x: A - 1.75, z: 0.2, yaw: 24 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Trời vừa hửng sáng. Xe Tin Nóng đỗ trên bãi cát một làng chài ở Đà Nẵng, giữa những chiếc thuyền thúng tròn xoe.',
          do: [['pose', 'thung', 'wave', [A + 0.2, 3]], ['delay', 1300, ['pose', 'com', 'wave', [A + 1.0, 3]]], ['delay', 1800, ['pose', 'doozie', 'cheer', [A + 0.5, 3]]], ['delay', 2400, ['bay', 1300]]] },
        { voice: 'thung', speaker: 'Bác Thuyền Thúng', text: 'Bác Thuyền Thúng đây! Thúng đan bằng tre, tròn như cái rổ mà nổi như phao. Hôm nay bác ra biển chỉ để ngắm, không thả lưới.',
          focus: { target: [A - 0.45, 0.92, -1.0], yaw: 0, pitch: 5, dist: 3.5, fov: 41, up: 0.05 },
          do: [['walk', 'vet', [A + 1.75, 0.5], [A + 0.6, 2], 2.2], ['walk', 'doozie', [A + 0.62, -0.35], [A + 0.0, 2], 1.4], ['walk', 'com', [A + 2.4, 0.0], [A + 0.8, 2], 1.8], ['walk', 'cunkl', [A - 2.75, 0.45], [A - 1, 2], 1.6], ['pose', 'thung', 'wave', [A - 0.1, 3], true], ['delay', 1900, ['pose', 'thung', 'pointAt', [A - 0.95, 0.5], true]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ơ kìa! Một con cá phóng khỏi mặt nước, xòe hai cái vây rộng, lướt một đường dài rồi chui tõm xuống!',
          focus: { target: [A + 0.75, 0.80, -2.6], yaw: 0, pitch: 7, dist: 3.9, fov: 41, up: 0.03 },
          do: [['walk', 'thung', [A - 0.75, -1.05], [A + 0.4, 1], 1.2], ['walk', 'doozie', [A + 1.7, -1.35], [A + 1.2, 1.4], 1.8], ['walk', 'com', [A + 2.9, 0.4], [A + 1.6, 2], 1.6], ['walk', 'vet', [A - 1.9, 0.5], [A - 0.5, 2], 2.4], ['delay', 500, ['pose', 'doozie', 'pointAt', [A + 0.9, 1.0], true]], ...tre(500, bay('caa', LUOT(A - 1.5, A + 2.1, -3.8, 1.0), 3800)), ...tre(5200, bay('caa', LUOT(A - 1.5, A + 2.1, -3.8, 1.0), 3800)), ['delay', 1900, ['pose', 'com', 'gasp', [A + 1.8, 2]]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Có con cá vừa biến thành chim! Lần này tớ cầm ống nhòm đúng chiều hẳn hoi, nhìn được hẳn một giây!',
          focus: BANG,
          do: [['walk', 'vet', [A + 2.62, 0.05], [A + 2.9, 3], 2.6], ['walk', 'cunkl', [A + 1.1, 0.4], [A + 2.2, 3], 2.0], ['walk', 'com', [A + 0.35, 0.1], [A + 1.6, 2], 2.0], ['walk', 'doozie', [A - 0.4, 0.3], [A + 1.6, 2], 2.0], ['delay', 1700, ['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 2.7, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, một giây thôi á? Thế cậu có kịp thấy nó vỗ cánh cái nào không? Tớ thì chưa thấy đâu nhé!',
          do: [['walk', 'cunkl', [A + 1.72, 0.45], [A + 2.0, 4], 1.6], ['walk', 'vet', [A + 2.55, 0.42], [A + 2.4, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'pointAt', [A + 2.3, 2.2], true]], ['delay', 2600, ['xu', 1800]], ['delay', 2700, ['sfx', 'oops']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Hay mình xem lại lần nữa cho chắc? Bác ơi, bác cho tụi cháu theo tàu ra khơi với ạ!',
          focus: { target: [A + 0.0, 0.82, -0.4], yaw: 0, pitch: 6, dist: 3.55, fov: 41, up: 0.05 },
          do: [['walk', 'com', [A + 0.55, 0.3], [A + 0.7, 3], 1.5], ['walk', 'doozie', [A - 0.75, 0.2], [A + 0.2, 3], 1.4], ['walk', 'vet', [A + 1.72, 0.2], [A + 1.0, 3], 1.4], ['walk', 'cunkl', [A + 1.1, 0.45], [A + 0.8, 3], 1.4], ['walk', 'thung', [A - 0.1, -0.5], [A + 0.4, 3], 1.4], ['delay', 900, ['pose', 'com', 'cheer', [A + 0.9, 3], true]], ['delay', 2300, ['pose', 'thung', 'wave', [A + 0.4, 3]]]] },
      ] },
    { id: 's2', title: 'Đếm một, hai, ba giữa biển', zone: 'b', light: 'day',
      camera: { target: [B - 0.1, 1.02, -0.6], yaw: 0, pitch: 7, dist: 6.1, fov: 41 }, close: { target: [B - 0.2, 0.96, -0.5], yaw: 0, pitch: 7, dist: 4.4, fov: 41 },
      startActors: { thung: { x: B - 2.45, z: -0.2, yaw: 20 }, vet: { x: B - 1.65, z: 0.35, yaw: 18 }, com: { x: B + 1.75, z: 0.2, yaw: -22 }, doozie: { x: B + 2.45, z: 0.35, yaw: -28 }, cunkl: { x: B - 0.95, z: 0.55, yaw: 12 } },
      beats: [
        { voice: 'thung', speaker: 'Bác Thuyền Thúng', text: 'Bác tắt máy rồi. Các cháu ngồi yên trong mạn tàu, đừng thò người ra ngoài nhé. Suỵt, có bạn sắp vọt lên kìa!',
          do: [['pose', 'thung', 'wave', [B - 2.0, 3], true], ['delay', 2300, ['pose', 'thung', 'pointAt', [B - 1.6, 1.2], true]], ...tre(2600, bay('cac', LUOT(B - 1.9, B + 3.0, -3.6, 1.05), 3200)), ...tre(3500, bay('cab', LUOT(B - 2.6, B + 2.2, -2.7, 0.82), 3200)), ['delay', 3300, ['pose', 'com', 'gasp', [B + 1.2, 2]]], ['delay', 3600, ['pose', 'doozie', 'cheer', [B + 2.0, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Quay chậm lại mình mới đếm kịp! Bé kéo cho bạn ấy vọt lên, lướt qua ba lá cờ, rồi chui xuống nhé!',
          focus: BIEN, do: [['walk', 'com', [B + 2.6, 0.75], [B + 1.5, 2], 1.6], ['walk', 'doozie', [B + 3.3, 0.5], [B + 2, 2], 1.6], ['walk', 'cunkl', [B - 2.2, 0.75], [B - 1, 3], 1.6], ['walk', 'vet', [B - 2.9, 0.75], [B - 1, 3], 1.6], ['walk', 'thung', [B - 3.0, -0.05], [B - 1, 2], 1.4], ['show', 'cab'], ...xep('cab', 0), ['turn', 'cab/than', [22, 0, 0], 0], ['put', 'cab', DEM[0]], ['emit', 'bubbles', [DEM[0][0] + 0.55, WY + 0.03, -3.4], { loop: true, rate: 4, area: [0.25, 0.02, 0.1] }]],
          interactive: { type: 'slider', hint: '🏁 Kéo cá lướt qua ba lá cờ', from: '🌊', to: '🚩', focus: BIEN, drive: [['path', 'cab', DEM, null, { pitch: 0.7 }]],
            steps: [{ at: 0.145, do: toe([DEM[1][0], WY, DEM[1][2]]) }, { at: 0.18, do: xoe('cab', 300), hint: '🐟 Lên rồi, xòe vây ra!' }, { at: 0.27, do: [['sfx', 'ding', 0.4]], hint: '1️⃣ Một!' }, { at: 0.5, do: [['sfx', 'ding', 0.4]], hint: '2️⃣ Hai! Vây có đập không nhỉ?' }, { at: 0.72, do: [['sfx', 'ding', 0.4]], hint: '3️⃣ Ba! Vẫn xòe yên kìa' }, { at: 0.80, do: xep('cab', 260) }, { at: 0.86, do: toe([DEM[6][0], WY, DEM[6][2]]) }], goal: 0.95, doneText: '🐟 Một, hai, ba, tõm!', onDone: [['hide', 'cab'], ['stop', 'bubbles']] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Có bạn mòng biển bay ngang này! Bé chạm vào bạn ấy ba lần, đếm giúp tớ xem cánh vỗ mấy nhịp nhé!',
          focus: { target: [B + 0.1, 0.80, -2.75], yaw: 0, dist: 2.3, pitch: 8, fov: 42, up: 0.03 }, do: [['hide', 'cab'], ['stop', 'bubbles'], ['show', 'mong'], ['turn', 'mong/vaiA', [-22, 0, 0], 0], ['turn', 'mong/vaiB', [22, 0, 0], 0], ['bob', 'mong', [0, 0.03, 0], 0.4], ['sfx', 'screech', 0.25]],
          interactive: { type: 'tap', hint: '🐦 Chạm để đếm nhịp vỗ', focus: { target: [B + 0.1, 0.80, -2.75], yaw: 0, dist: 2.3, pitch: 8, fov: 42, up: 0.03 }, targets: [{ at: { at: 'mong', d: [0.05, 0.28, 0] }, times: 3, size: 130, each: vo }], settleMs: 700, doneText: '🐦 Vỗ, vỗ, vỗ: ba nhịp!', onDone: voMai } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Mòng biển phải vỗ cánh, còn cá chuồn chẳng vỗ nhịp nào. Hai vây cứ xòe yên mà lướt, chạm nước mới cụp lại.',
          focus: { target: [B - 0.15, 0.80, -1.3], yaw: 0, pitch: 7, dist: 3.9, fov: 41, up: 0.05 },
          do: [['show', 'mong'], ...voMai, ['put', 'mong', [B + 0.45, 1.62, -2.55], [18, -14, 0], 900], ['walk', 'cunkl', [B - 1.45, -0.45], [B - 1.0, 3], 1.8], ['delay', 900, ['pose', 'cunkl', 'pointAt', [B - 0.9, 1.4], true]], ...tre(900, bay('cab', LUOT(B - 1.5, B + 3.0, -3.1, 0.80), 3800)), ...tre(5200, bay('cab', LUOT(B - 1.5, B + 3.0, -3.1, 0.80), 3800))] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Không vỗ cánh mà sao chưa rơi tõm ngay? Chắc có bí mật ở đôi vây hay cái đuôi! Ra đường băng soi cho kỹ nào!',
          do: [['path', 'mong', [[B + 0.45, 1.62, -2.55], [B + 2.4, 1.7, -4], [B + 5.5, 3.2, -6]], 2600, { pitch: 0.3 }], ['delay', 2600, ['hide', 'mong']], ['walk', 'cunkl', [B - 2.2, 0.35], [B - 1.2, 3], 1.5], ['walk', 'vet', [B - 0.35, 0.4], [B - 0.1, 4], 1.8], ['delay', 1000, ['pose', 'vet', 'inspectGlasses', [B - 0.1, 3], true]], ['delay', 3000, ['bay', 1500]]] },
      ] },
    { id: 's3', title: 'Đường băng cá chuồn', zone: 'c', light: 'day',
      camera: { target: [C + 0.0, 1.14, -0.7], yaw: 0, pitch: 7, dist: 6.3, fov: 41 }, close: { target: [C + 0.1, 0.98, -0.5], yaw: 0, pitch: 7, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.1, z: 0.15, yaw: 15 }, thung: { x: C + 2.2, z: -0.2, yaw: -22 }, com: { x: C + 1.45, z: 0.4, yaw: -22 }, doozie: { x: C - 1.35, z: 0.45, yaw: 15 }, cunkl: { x: C + 2.85, z: 0.5, yaw: -32 } },
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ, chuẩn bị! Mời bạn cá chuồn mô hình ra đường băng. Quác, to lên, to bằng chiếc thuyền luôn!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.7, 2]], ['delay', 900, ['loa', 2400, [C - 1.3, 3]]], ['delay', 2200, ['size', 'bigca', 1, 1500, 0.05]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3300, ['fx', { at: 'be', d: [0, 1.2, 0.3] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 0.9, 2]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 1.2, 2]]]] },
        { voice: 'thung', speaker: 'Bác Thuyền Thúng', text: 'Cá chuồn cánh vàng đấy! Mắt to, vây ngực thật dài, đuôi chẻ đôi mà nửa dưới dài hơn nửa trên. Bé rê ống nhòm tìm nhé!',
          focus: TO, do: [['size', 'bigca', 1, 0], ...luotCa, ['bob', 'bigca/than', [0, 0.004, 0], 0.3]],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm tìm ba chỗ', focus: TO, from: [C + 1.7, 0.35, -1.8], targets: [{ at: { at: 'bigca/canhB', d: [-0.19, 0.36, -0.51] }, label: 'Vây ngực dài', size: 50 }, { at: { at: 'bigca/ham', d: [-0.1, 0.04, 0.14] }, label: 'Mắt to', size: 44 }, { at: { at: 'bigca/thuy', d: [-0.27, -0.24, -0.15] }, label: 'Nửa đuôi dưới', size: 46 }], doneText: '🎉 Đủ mắt, đủ vây, đủ đuôi!' } },
        { voice: 'thung', speaker: 'Bác Thuyền Thúng', text: 'Muốn lướt thì phải lấy đà. Vây cụp sát mình, đuôi quẫy thật nhanh. Bé vuốt qua vuốt lại cho đuôi quẫy nào!',
          focus: THAP, do: [['size', 'bigca', 1, 0], ['bob', 'bigca/than'], ...xep('bigca', 600), ['turn', 'bigca/than', [0, 0, 10], 700], ['move', 'bigca', DA0, 900, [0, 0, 0]], ['delay', 850, ['sfx', 'splash', 0.4]]],
          interactive: { type: 'swipe', hint: '👋 Vuốt qua lại cho đuôi quẫy', at: { at: 'be', d: [-0.55, 0.55, 0.2] }, size: 220, need: 1100, focus: THAP, during: [['emit', 'splash', DUOIN, { n: 5 }], ['sfx', 'splash', 0.18]], duringMs: 420, drive: [['move', 'bigca', DA1, DA0], ['move', 'phao/day', [-2, 0, 0], [0, 0, 0]]],
            steps: [{ at: 0.02, do: quay('bigca', 24, 3) }, { at: 0.5, do: quay('bigca', 26, 5), hint: '💨 Nhanh hơn nữa nào!' }], doneText: '💨 Đủ đà rồi!', onDone: [...quay('bigca', 26, 5)] } },
        { voice: 'com', speaker: 'Cốm', text: 'Còn ở dưới nước mà xòe vây thì bị nước cản lại. Bé giữ nút cho bạn ấy vọt lên, rời hẳn mặt nước rồi hãy thả!',
          focus: { ...TO, target: [C + 0.0, 0.66, -2.3], dist: 3.9 }, do: [...daCa, ['move', 'bigca', DA1, 0], ...quay('bigca', 26, 5), ['hide', 'gio']],
          interactive: { type: 'hold', label: '👇 Giữ để vọt lên', hint: '🚀 Lên khỏi mặt nước hãy thả', window: [0.6, 0.9], ms: 2800, focus: { ...TO, target: [C + 0.0, 0.66, -2.3], dist: 3.9 }, during: [['emit', 'splash', DUOIN, { n: 4 }]], duringMs: 380, drive: [['move', 'bigca', VOT, DA1], ['move', 'phao/day', [-2, 0, 0], [0, 0, 0]]], early: '🌊 Vây còn dính nước, giữ thêm chút nhé!', late: '😮 Hết đà mất rồi, thử lại nhé!', doneText: '🪁 Vây xòe đúng lúc!',
            onDone: [...xoe('bigca', 420), ['flap', 'bigca/cuong', 'y', 0, 1], ['flap', 'bigca/duoi', 'y', 0, 1], ['sfx', 'whoosh'], ['turn', 'bigca/than', [0, 0, 0], 900], ['delay', 500, ['move', 'bigca', [0, 0, 0], 1100, VOT]]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Vây căng như cánh tàu lượn, gió lướt qua đỡ bên dưới! Có lượt đi xa hơn cả một sân bóng đá, mà chẳng vỗ cái nào!',
          focus: TO, do: [...luotCa, ['flap', 'bigca/cuong', 'y', 0, 1], ['flap', 'bigca/duoi', 'y', 0, 1], ['size', 'gio/nang', [1, 0.05, 1], 0], ['show', 'gio'], ['fade', 'gio/dai', 0.9, 900, 0], ['delay', 1500, ['size', 'gio/nang', 1, 700, [1, 0.05, 1]]], ['sfx', 'wind'], ...trot(5000)] },
        { voice: 'thung', speaker: 'Bác Thuyền Thúng', text: 'Sắp hết đà mà chưa muốn xuống ư? Bạn ấy chỉ nhúng nửa đuôi dưới, quẫy tít mù rồi lướt tiếp. Bé chạm vào đuôi ba lần nhé!',
          focus: DUOI, do: [['hide', 'gio'], ...xoe('bigca', 0), ['turn', 'bigca/than', [0, 0, 12], 800], ['move', 'bigca', NHUNG, 1000, [0, 0, 0]], ['size', 'vetnuoc/zic', [0.02, 1, 1], 0], ['show', 'vetnuoc']],
          interactive: { type: 'tap', hint: '🐟 Chạm cho nửa đuôi dưới quẫy', focus: DUOI, targets: [{ at: { at: 'bigca/thuy', d: [-0.24, -0.26, -0.1] }, times: 3, size: 92, each: [...quay('bigca', 26, 6), ['delay', 750, ['flap', 'bigca/cuong', 'y', 0, 1]], ['delay', 750, ['flap', 'bigca/duoi', 'y', 0, 1]], ['emit', 'splash', DUOIN, { n: 14 }], ['sfx', 'splash', 0.5], ['size', 'vetnuoc/zic', 1, 900], ['move', 'phao/day', [-2, 0, 0], 800, [0, 0, 0]]] }], settleMs: 900, doneText: '〰️ Đuôi vẽ một vệt ngoằn ngoèo!', onDone: [['delay', 900, ['turn', 'bigca/than', [0, 0, 0], 900]], ['delay', 900, ['move', 'bigca', [0, 0.05, 0], 1200, NHUNG]], ['delay', 900, ['sfx', 'whoosh', 0.6]]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Đính chính, đính chính! Cá vẫn là cá! Quẫy đuôi lấy đà, xòe vây mà lướt. Nhìn một giây đúng là chưa đủ!',
          do: [...luotCa, ['hide', 'vetnuoc'], ['bob', 'bigca/than', [0, 0.004, 0], 0.3], ['walk', 'vet', [C - 1.95, 0.5], [C - 1.7, 4], 1.5], ['delay', 700, ['xu', 1200]], ['delay', 2300, ['loa', 2400, [C - 1.7, 4]]], ['delay', 2600, ['pose', 'cunkl', 'clap', [C + 2.4, 3]]], ['delay', 2800, ['pose', 'doozie', 'clap', [C - 1.1, 3]]]] },
      ] },
    { id: 's4', title: 'Bản tin sửa lại lúc nắng vàng', zone: 'a', light: 'golden',
      camera: { target: [A + 1.35, 1.08, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 1.5, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.55, z: 0.15, yaw: 10 }, doozie: { x: A + 1.6, z: 0.3, yaw: 12 }, cunkl: { x: A + 0.8, z: 0.4, yaw: 18 }, com: { x: A - 0.1, z: 0.2, yaw: 22 }, thung: { x: A + 1.75, z: -0.85, yaw: 5 } },
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Cá mà hóa chim thì nhà cá biết tính sao đây! Bé vuốt miếng lau xóa dòng này hộ tớ nhé!',
          do: [['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true], ['delay', 800, ['pose', 'doozie', 'cheer', [A + 1.8, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin mới tinh, đã xem kỹ!', onDone: [['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Dòng tít còn một chỗ chưa đúng. Bé chạm vào đó rồi chọn điều bạn cá khổng lồ vừa chỉ cho mình nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'doozie', 'wave', [A + 1.9, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Cá chuồn', 'lướt xa nhờ', 'biến thành chim'], wrongPart: 2, options: ['vỗ vây liên hồi', 'quẫy đuôi, xòe vây'], answer: 1, wrong: '🤔 Nhớ lúc đếm nhịp vỗ trên tàu nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'thung', speaker: 'Bác Thuyền Thúng', text: 'Ban đêm cá chuồn hay tìm tới chỗ sáng, nên bác không rọi đèn xuống biển. Bạn nào lỡ rơi vào thuyền, bác nhẹ tay thả về ngay.',
          do: [['walk', 'thung', [A + 0.45, -0.75], [A + 0.7, 3], 1.4], ['delay', 1500, ['pose', 'thung', 'pointAt', [A + 0.9, 0.8], true]], ['walk', 'com', [A - 0.3, 0.25], [A + 0.2, 3], 1.4]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Bị cá lớn đuổi, cá chuồn đổi sang đường trên không. Còn bé, gặp chuyện khó thì mình làm gì?',
          do: [['walk', 'cunkl', [A + 0.95, 0.55], [A + 1.05, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A + 1.05, 4], true]]],
          interactive: { type: 'pick', hint: '🧭 Gặp chuyện khó thì sao nhỉ?', options: ['Bình tĩnh tìm lối khác', 'Giận dỗi bỏ cuộc'], answer: 0, wrong: '🤔 Cá chuồn đâu có bỏ cuộc, chọn lại nhé!', doneText: '🧭 Bình tĩnh, tìm lối khác!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.05, 4]], ['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Hai câu đố nhỏ đang chờ. Trả lời xong là Thẻ Siêu Lạ số bảy lướt về tay bé!',
          do: [['pose', 'com', 'cheer', [A + 0.2, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Ở trên không, cá chuồn làm gì với đôi vây?', options: ['Vỗ liên tục như chim', 'Xếp lại như ô', 'Xòe ra và lướt'], answer: 2, praise: 'Đúng rồi! Vây xòe yên như cánh tàu lượn.', hint: 'Nhớ lúc cá lướt qua ba lá cờ nhé!' },
            { q: 'Bộ phận nào giúp cá chuồn lấy đà?', options: ['Chiếc đuôi quẫy thật nhanh', 'Đôi mắt to tròn', 'Chiếc vây lưng nhỏ'], answer: 0, praise: 'Chính xác! Quẫy đuôi nhanh mới vọt lên được.', hint: 'Nhớ chỗ nước bắn tung trên đường băng nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Có thẻ số bảy rồi, lần sau tớ sẽ nhìn hẳn... năm giây! Ơ, ngoài phá kia có ai vừa nuốt nhầm quả bóng bay thế? Lên xe!',
          do: [['walk', 'vet', [A + 1.75, 0.55], [A + 1.8, 4], 2.0], ['walk', 'doozie', [A + 2.6, 0.2], [A + 2.0, 3], 1.5], ['delay', 1500, ['loa', 3000, [A + 1.8, 4]]], ['delay', 3600, ['pose', 'com', 'gasp', [A + 0.2, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
