// Chương 8 · Nước bắp cải tím đổi màu (màu an-tô-xi-a-nin gặp chua thì hồng, gặp kiềm thì xanh). Nguồn: facts/ch08.md
// Ba khu trên một lối đất mùa thu: a bếp vườn bác Mận cạnh luống bắp cải tím (x -12,5) · b nhà kính pha màu (x 0) · c bể hoa khổng lồ và bậc thang màu (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const ban = (x, y, z) => ({ at: 'ban', d: [x, y, z] }), thu = (x, y, z) => ({ at: 'banthu', d: [x, y, z] });
const gialo = (x, y) => ({ at: 'gialo', d: [x, y, 0] });
const CX = [null, -0.36, 0, 0.36], CZ = 0.13;   // ba cốc trên khay
// nhỏ ba giọt từ ống `ong` xuống chỗ `tren` (đầu ống), rồi cất ống về `ve`
const nho = (ong, tren, ve, t0 = 0) => [
  ['delay', t0, ['put', ong, tren, [0, 0, 0], 420, 0.1]], ['delay', t0 + 440, ['show', `${ong}/giot`]],
  ...[0, 1, 2].flatMap((i) => [['delay', t0 + 460 + i * 330, ['move', `${ong}/giot`, [0, -0.17, 0], 300, [0, 0, 0]]]]), ['delay', t0 + 1450, ['hide', `${ong}/giot`]], ['delay', t0 + 1600, ['put', ong, ve, [0, 0, 0], 420, 0.1]]];
const nhococ = (k, lop, id) => [...nho(`ong${k}`, thu(CX[k], 0.44, CZ), gialo(CX[k], 0.12)), ...(lop ? [['delay', 800, ['fade', `${id}/${lop}`, 1, 1100, 0]]] : [])];
// hoa khổng lồ: cánh gập (độ), lớp hồng và lớp xanh phủ lên lớp tím
const C7 = [1, 2, 3, 4, 5, 6, 7], LOP = ['tim', 'hong', 'xanh'], GAP = 54, NUA = 16, MO = -6;
const gap = (to, from, ms) => C7.flatMap((k) => LOP.map((l) => ['turn', `hoa/${l}${k}`, [to, 0, 0], ms, [from, 0, 0]]));
const lop = (l, to, from, ms) => [...C7.map((k) => ['fade', `hoa/${l}${k}`, to, ms, from]), ['fade', `chau/n${l}`, to, ms, from]];
const nhanbi = (k, a, b) => [['hide', `bi${k}`], ['show', `hoa/b${k}`], ...gap(b, a, 700), ...lop('hong', k / 3, (k - 1) / 3, 700), ['emit', 'sparkle', `hoa/b${k}`, { n: 6 }]];
const hoaTim = [...gap(NUA, NUA, 0), ...lop('hong', 0, 0, 0), ...lop('xanh', 0, 0, 0)];
const hoaHong = [...[1, 2, 3].flatMap((k) => [['hide', `bi${k}`], ['show', `hoa/b${k}`]]), ...gap(GAP, GAP, 0), ...lop('hong', 1, 1, 0)];
const BI = [null, [1.32, -0.68, 0.10], [1.12, -0.76, 0.10], [0.92, -0.68, 0.10]];   // đường bay từ hoa sang hộp muối nở
const KINH = { target: [A - 2.05, 0.70, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const BAT = { target: [A + 0.72, 0.80, -1.15], yaw: 0, pitch: 20, dist: 1.85, fov: 40 };
const COC = { target: [B + 0.05, 0.92, -1.05], yaw: 0, pitch: 13, dist: 1.68, fov: 40 };
const HOA = { target: [C - 1.72, 0.88, -1.3], yaw: 0, pitch: 6, dist: 3.0, fov: 41 };
const THANG = { target: [C + 2.0, 0.70, -1.5], yaw: 0, pitch: 11, dist: 3.4, fov: 41 };

export const CHAPTER_SCRIPT = {
  n: 8, id: 'bephoahoc-ch08', v: 2, icon: '🥬', title: 'Nước bắp cải tím đổi màu phép thuật',
  lesson: 'Màu của bắp cải tím đổi theo thứ nó gặp: gặp chua thành hồng, gặp muối nở thành xanh. Lọ không nhãn thì đừng nếm, hãy hỏi người lớn nhé!',
  cast: [['bacman', 'Bác Mận', 1.15]],
  // đeo kính bảo hộ: gắn lên đầu nhân vật
  calls: { deo: ({ cast, world }) => { for (const [id, k] of [['com', 'kinhbh1'], ['doozie', 'kinhbh2']]) { const b = cast.actors[id]?.bones?.head?.e, e = world.props[k]; if (!b || !e) continue; e.reparent(b); e.enabled = true; const g = id === 'com' ? .52 : 1; e.setLocalPosition(0, g < 1 ? -.0015 : 0, g < 1 ? -.004 : 0); e.setLocalEulerAngles(0, 0, 0); e.setLocalScale(g, g, g);   /* Cốm mặc hanbok: mặt nhỏ hơn */ } } },
  props: {
    canh: { zone: 'a', scale: 1.15, at: ban(-0.02, 0, 0.08), off: ['hong'] },
    diachanh: { zone: 'a', at: ban(0.44, 0, 0.12) }, chanh: { zone: 'a', scale: 1.15, at: ban(0.44, 0.096, 0.12), rot: [14, 0, 0] },
    lt1: { zone: 'a', model: 'lotrong', scale: 1.15, at: ban(-0.60, 0, 0.08), hidden: true }, lt2: { zone: 'a', model: 'lotrong', scale: 1.15, at: ban(0.36, 0, 0.08), hidden: true },
    ct1: { zone: 'a', model: 'coc2', scale: 1.15, at: ban(-0.36, 0, 0.12), glass: ['vo'], off: ['hong'], hidden: true }, ct2: { zone: 'a', model: 'coc3', scale: 1.15, at: ban(0.60, 0, 0.12), glass: ['vo'], off: ['xanh', 'tim2', 'hong2'], hidden: true },
    ongt: { zone: 'a', model: 'ong1', scale: 1.25, at: ban(-0.60, 0.13, 0.08), off: ['giot'], hidden: true },
    nh1: { zone: 'a', model: 'nhansoda', scale: 1.2, at: ban(-0.12, 0.076, 0.24), rot: [-14, 0, 0], hidden: true }, nh2: { zone: 'a', model: 'nhanchanh', scale: 1.2, at: ban(0.12, 0.076, 0.24), rot: [-14, 0, 0], hidden: true },
    batcun: { zone: 'a', scale: 1.3, at: [A + 2.74, 0.012, 0.06], hidden: true },
    tui: { zone: 'b', scale: 1.25, at: thu(0, 0, 0.12), rot: [-8, 0, 0], glass: ['vo'], off: ['mau'] },
    lo1: { zone: 'b', model: 'lonuoc', scale: 1.08, at: gialo(CX[1], 0) }, lo2: { zone: 'b', model: 'lochanh', scale: 1.08, at: gialo(CX[2], 0) }, lo3: { zone: 'b', model: 'losoda', scale: 1.08, at: gialo(CX[3], 0) },
    ong1: { zone: 'b', scale: 1.25, at: gialo(CX[1], 0.12), off: ['giot'] }, ong2: { zone: 'b', scale: 1.25, at: gialo(CX[2], 0.12), off: ['giot'] }, ong3: { zone: 'b', scale: 1.25, at: gialo(CX[3], 0.12), off: ['giot'] },
    khay: { zone: 'b', at: thu(0, 0, CZ), hidden: true },
    c1: { zone: 'b', model: 'coc1', scale: 1.35, at: thu(CX[1], 0.017, CZ), glass: ['vo'], hidden: true }, c2: { zone: 'b', model: 'coc2', scale: 1.35, at: thu(CX[2], 0.017, CZ), glass: ['vo'], off: ['hong'], hidden: true },
    c3: { zone: 'b', model: 'coc3', scale: 1.35, at: thu(CX[3], 0.017, CZ), glass: ['vo'], off: ['xanh', 'tim2', 'hong2'], hidden: true },
    lychanh: { zone: 'b', scale: 1.15, at: thu(0.86, 0, 0.10) }, dong: { zone: 'b', at: thu(0.42, 0.46, CZ), hidden: true },
    kinhbh1: { zone: 'b', model: 'kinhbh', at: [B - 1.2, 0.6, -3], hidden: true }, kinhbh2: { zone: 'b', model: 'kinhbh', at: [B + 1.2, 0.6, -3], hidden: true },
    chau: { zone: 'c', at: 'chau', off: ['nhong', 'nxanh'], hidden: true }, hoa: { zone: 'c', at: 'chau', off: [...C7.flatMap((k) => [`hong${k}`, `xanh${k}`]), 'b1', 'b2', 'b3'], hidden: true },
    chanhto: { zone: 'c', at: 'chanhto', hidden: true }, sodato: { zone: 'c', at: 'sodato', scale: 1.05, hidden: true },
    bi1: { zone: 'c', model: 'bi', scale: 1.1, at: { at: 'chanhto', d: [-0.20, 0, 0.27] }, hidden: true }, bi2: { zone: 'c', model: 'bi', scale: 1.1, at: { at: 'chanhto', d: [0, 0, 0.31] }, hidden: true }, bi3: { zone: 'c', model: 'bi', scale: 1.1, at: { at: 'chanhto', d: [0.20, 0, 0.27] }, hidden: true },
    hu1: { zone: 'c', scale: 1.12, at: 'bac1', hidden: true }, hu5: { zone: 'c', scale: 1.12, at: 'bac5', hidden: true }, hu6: { zone: 'c', scale: 1.12, at: 'bac6', hidden: true }, hu7: { zone: 'c', scale: 1.12, at: 'bac7', hidden: true },
    hu3: { zone: 'c', scale: 1.12, at: [C + 0.95, 0.012, -1.13], hidden: true }, hu4: { zone: 'c', scale: 1.12, at: [C + 1.55, 0.012, -1.10], hidden: true }, hu2: { zone: 'c', scale: 1.12, at: [C + 2.15, 0.012, -1.13], hidden: true },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['biNgo', -15.53, 1.41, 29, 0.96], ['namDo', -9.87, 1.34, -33, 1.13], ['chauHoa', -8.27, -0.53, -26, 1.04], ['gioTao', -8.61, -1.96, 13, 1.05], ['tho', -7.16, -0.85, 10, 1.12], ['namDo', -14.36, -2.45, -20, 1.03], ['chauHoa', -7.33, -1.93, 16, 1.09], ['gioTao', -3.25, 1.33, 36, 0.97], ['duongXi', 3.76, 1.37, 19, 0.98], ['biNgo', 3.41, -2.07, -19, 1.03], ['chauHoa', 5.37, -0.41, -17, 1.09], ['tho', -3.59, -2.02, -39, 1.03], ['duongXi', -4.62, -0.38, 11, 1.12], ['chauHoa', 3.47, -0.37, 6, 1.11], ['gioTao', 9.44, 1.35, -5, 1.06], ['duongXi', 15.16, 1.36, -2, 1.08], ['namDo', 7.55, -0.58, 29, 1.08], ['chauHoa', 8.31, -1.86, 36, 1.16], ['gioTao', 16.91, -2.54, 10, 0.92], ['tho', 17.55, -0.41, 36, 0.93], ['gioTao', 7.79, -2.77, 19, 1.01]],
  butterflies: [['Vang', -13.54, 0.94, -0.54, 0.55, 1], ['Hong', -10.79, 0.97, -0.2, 0.55, 0.8], ['Hong', -1.05, 0.89, -0.26, 0.55, 0.8], ['Vang', 1.89, 0.89, -0.5, 0.55, 0.9], ['Vang', 11.55, 0.89, -0.46, 0.55, 0.7], ['Xanh', 14.52, 1, -0.43, 0.55, 0.7]],
  scenes: [
    { id: 's1', title: 'Bát canh đỏ mặt', zone: 'a', light: 'morning',
      camera: { target: [A + 0.1, 1.12, -0.5], yaw: 0, pitch: 6, dist: 6.1, fov: 41 }, close: { target: [A + 0.5, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { bacman: { x: A + 1.12, z: -1.95, yaw: -8 }, noi: { x: A - 0.42, z: -0.35, yaw: 20 }, com: { x: A + 1.85, z: -0.42, yaw: -30 }, doozie: { x: A - 1.2, z: 0.05, yaw: 35 }, cunbo: { x: A + 2.62, z: 0.05, yaw: -40 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Mùa thu, vườn bác Mận đầy bắp cải tím tròn xoe. Bác nấu một bát canh tím, để nguội bớt rồi mới gọi cả nhóm vào ăn.',
          do: [['emit', 'steam', ban(0, 0.2, 0.05), { ms: 6000, rate: 4 }], ['delay', 700, ['pose', 'bacman', 'wave', [A + 0.6, 3]]], ['delay', 2400, ['pose', 'noi', 'cheer', [A - 0.1, 3]]], ['delay', 3200, ['rattle', 900]], ['emit', 'leaves', [A - 3, 2.4, -0.6], { ms: 9000, rate: 2, area: [2.4, 0.2, 0.5] }]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Canh màu tím, đẹp như áo mới! Thêm chút chanh cho ngon hơn nhé. Bé chạm quả chanh để vắt giúp tớ, lốc cốc!',
          do: [['pose', 'noi', 'pointAt', [A + 0.3, 0.6], true], ['delay', 500, ['put', 'chanh', ban(-0.02, 0.40, 0.10), [82, 0, 0], 700]]],
          interactive: { type: 'tap', seq: true, hint: '🍋 Chạm quả chanh để vắt', focus: BAT, settleMs: 1500,
            targets: [1, 2, 3].map((k) => ({ at: 'chanh', size: 120, do: [['size', 'chanh', [1.12, 1, 0.8], 140, 1], ['delay', 170, ['size', 'chanh', 1, 260, [1.12, 1, 0.8]]], ['emit', 'light', { at: 'chanh', d: [0, -0.05, 0.02] }, { n: 9, area: [0.03, 0.01, 0.01] }], ['delay', 420, ['fade', 'canh/hong', k / 3, 700, (k - 1) / 3]]] })),
            onDone: [['delay', 500, ['put', 'chanh', ban(0.44, 0.096, 0.12), [14, 0, 0], 600]], ['fade', 'canh/hong', 1, 200, 0.98], ['pose', 'bacman', 'gasp', [A + 0.6, 2]]], doneText: '😲 Ơ, canh tím hóa hồng rực!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Lạ chưa kìa! Quả chanh màu vàng mà, có giọt nào hồng đâu. Thế màu hồng ở đâu chui ra nhỉ?',
          do: [['walk', 'doozie', [A - 0.62, 0.12], [A - 0.3, 3], 1.6], ['walk', 'noi', [A + 0.25, -0.3], [A + 0.3, 3], 1.4], ['delay', 900, ['pose', 'doozie', 'gasp', [A - 0.4, 3], true]], ['delay', 1200, ['pose', 'noi', 'gasp', [A + 0.3, 3]]], ['pose', 'com', 'inspectGlasses', [A + 1.6, 1.2]]] },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Hay là bát canh mắc cỡ nên đỏ mặt? Bác Mận ơi, canh này còn ăn được không ạ?',
          do: [['walk', 'cunbo', [A + 1.35, 0.15], [A + 1.2, 3], 1.7], ['walk', 'com', [A + 2.05, -0.3], [A + 1.6, 3], 1.3], ['delay', 1000, ['pose', 'cunbo', 'wave', [A + 1.2, 3], true]], ['delay', 1500, ['pose', 'com', 'clap', [A + 1.6, 3]]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tớ biết rồi! Có một bạn cầu vồng đi ngang, trượt chân rơi tõm vào bát canh. Tớ vẽ lên Kính Mờ Bếp cho xem!',
          focus: KINH,
          do: [['walk', 'noi', [A - 1.70, -0.12], [A - 1.8, 3], 2.0], ['walk', 'doozie', [A - 3.1, 0.0], [A - 2.4, 2.4], 2.4], ['delay', 1500, ['pose', 'noi', 'pointAt', [A - 2.2, 0.8], true]], ['delay', 1700, ['kinh', 've']]] },
        { voice: 'bacman', speaker: 'Bác Mận', text: 'Canh vẫn ăn được, chanh là đồ ăn mà! Còn muốn biết ai đổi màu thì vào nhà kính với bác, mình thử từng thứ một nhé!',
          focus: { target: [A + 0.75, 0.86, -0.7], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
          do: [['walk', 'noi', [A - 0.5, 0.05], [A - 0.2, 3], 1.6], ['delay', 500, ['pose', 'bacman', 'holdShow', [A + 0.6, 3], true]], ['delay', 1500, ['pose', 'com', 'cheer', [A + 1.6, 3]]], ['delay', 1700, ['pose', 'cunbo', 'cheer', [A + 1.2, 3]]], ['delay', 2000, ['rattle', 900]]] },
      ] },
    { id: 's2', title: 'Ba cốc trong nhà kính', zone: 'b', light: 'day',
      camera: { target: [B + 0.1, 1.16, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [B + 0.1, 0.88, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { bacman: { x: B - 0.92, z: -1.9, yaw: 20 }, com: { x: B - 0.98, z: -0.35, yaw: 30 }, doozie: { x: B + 1.55, z: -0.3, yaw: -35 }, noi: { x: B + 2.45, z: 0.1, yaw: -40 }, cunbo: { x: B - 2.2, z: 0.2, yaw: 45 } },
      setup: [['call', 'deo']],
      beats: [
        { voice: 'bacman', speaker: 'Bác Mận', text: 'Bác cắt bắp cải, Cốm với Doozie xé nhỏ rồi bỏ vào túi nước ấm. Ai thử cũng đeo kính, và đồ thử thì không nếm nhé!',
          do: [['walk', 'bacman', [B + 0.24, -1.86], [B + 0.24, 3], 1.6, 'wave'], ['delay', 1500, ['pose', 'com', 'wave', [B - 0.9, 3]]], ['delay', 1900, ['pose', 'doozie', 'cheer', [B + 1.2, 3]]], ['delay', 3000, ['pose', 'bacman', 'holdShow', [B + 0.2, 3], true]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Túi khóa kín rồi! Bé vò túi nhẹ nhẹ cho màu trong lá ngấm ra nước nhé. Vò, vò, vò nào!',
          do: [['pose', 'com', 'cheer', [B - 0.8, 3], true]],
          interactive: { type: 'swipe', hint: '👆 Vuốt qua lại để vò túi', at: { at: 'tui', d: [0, 0.16, 0.05] }, size: 210, need: 1500, focus: COC,
            drive: [['fade', 'tui/mau', 1, 0]], during: [['size', 'tui', [1.06, 0.93, 1.12], 130, [0.96, 1.05, 0.9]], ['delay', 140, ['size', 'tui', [0.96, 1.05, 0.9], 130, [1.06, 0.93, 1.12]]], ['turn', 'tui/la', [0, 0, 5], 130, [0, 0, -5]], ['delay', 140, ['turn', 'tui/la', [0, 0, -5], 130, [0, 0, 5]]]], duringMs: 290,
            onDone: [['fade', 'tui/mau', 1, 0, 1], ['delay', 200, ['size', 'tui', 1, 250, [0.96, 1.05, 0.9]]], ['delay', 200, ['turn', 'tui/la', [0, 0, 0], 250, [0, 0, -5]]], ['emit', 'sparkle', 'tui', { n: 12, area: [0.12, 0.1, 0.05] }]], doneText: '💜 Lá nhả màu, nước hóa tím xanh!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ba cốc sạch, nước tím bằng nhau, chỉ khác thứ nhỏ vào: nước lọc, nước chanh, nước muối nở. Bé chạm từng cốc nhé!',
          do: [['fade', 'tui/mau', 1, 0, 1], ['put', 'tui', thu(-0.88, 0, -0.02), [-8, 0, 0], 600], ['delay', 350, ['show', 'khay']], ['delay', 350, ['show', 'c1']], ['delay', 350, ['show', 'c2']], ['delay', 350, ['show', 'c3']], ['pose', 'doozie', 'pointAt', [B + 0.9, 0.8], true]],
          interactive: { type: 'tap', seq: true, hint: '💧 Chạm từng cốc để nhỏ giọt', focus: COC, settleMs: 2300,
            targets: [{ at: { at: 'c1', d: [0, 0.1, 0] }, size: 104, do: nhococ(1) }, { at: { at: 'c2', d: [0, 0.1, 0] }, size: 104, do: nhococ(2, 'hong', 'c2') }, { at: { at: 'c3', d: [0, 0.1, 0] }, size: 104, do: nhococ(3, 'xanh', 'c3') }],
            onDone: [['pose', 'com', 'gasp', [B - 0.9, 2]], ['pose', 'bacman', 'clap', [B + 0.2, 3]]], doneText: '💜 Nước lọc giữ tím, 🩷 chanh hồng, 💙 muối nở xanh!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Muối nở làm nước xanh lam, ngả xanh lục! Có đổi ngược lại được không? Bé giữ để rót chanh vào cốc xanh, vừa hồng thì buông tay!',
          do: [['fade', 'c2/hong', 1, 0, 1], ['fade', 'c3/xanh', 1, 0, 1], ['pose', 'com', 'pointAt', [B - 0.8, 0.8], true], ['delay', 500, ['put', 'lychanh', thu(0.575, 0.40, CZ), [0, 0, 0], 700]]],
          interactive: { type: 'hold', label: '🍋 Rót', hint: '👇 Giữ rồi thả ở vạch xanh', window: [0.66, 0.88], ms: 4200, focus: { ...COC, target: [B + 0.22, 0.93, -1.05] },
            drive: [['turn', 'lychanh', [0, 0, 62], [0, 0, 22]], ['fade', 'c3/tim2', 3.38, -0.46], ['fade', 'c3/hong2', 2.42, -1.75]], steps: [{ at: 0.1, do: [['show', 'dong']] }],
            during: [['emit', 'bubbles', { at: 'c3', d: [0, 0.14, 0] }, { n: 3, area: [0.04, 0.005, 0.04] }]], duringMs: 300,
            early: '🙂 Chưa đủ chanh, giữ lâu thêm chút nhé!', late: '😮 Nhiều quá, sắp tràn cốc rồi! Rót lại nhé!', earlyDo: [['hide', 'dong']], lateDo: [['hide', 'dong']],
            onDone: [['hide', 'dong'], ['fade', 'c3/tim2', 1, 0, 1], ['fade', 'c3/hong2', 1, 0, 1], ['turn', 'lychanh', [0, 0, 0], 300, [0, 0, 50]], ['delay', 320, ['put', 'lychanh', thu(0.86, 0, 0.10), [0, 0, 0], 600]], ['emit', 'bubbles', { at: 'c3', d: [0, 0.14, 0] }, { n: 10, area: [0.05, 0.01, 0.05] }], ['pose', 'bacman', 'clap', [B + 0.2, 3]]], doneText: '🩷 Xanh về tím, rồi sang hồng!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Đổi qua đổi lại, mà chẳng thấy cầu vồng nào rơi cả! Hay màu nằm sẵn trong nước bắp cải? Để tớ mở nắp phóng to xem!',
          do: [['hide', 'dong'], ['walk', 'noi', [B + 0.78, 0.12], [B + 0.6, 3], 1.8], ['walk', 'doozie', [B + 1.75, 0.0], [B + 1.3, 3], 1.4], ['walk', 'com', [B - 0.55, 0.08], [B - 0.2, 3], 1.5], ['delay', 1200, ['pose', 'noi', 'cheer', [B + 0.6, 3], true]], ['delay', 1700, ['rattle', 1300]], ['delay', 2300, ['pose', 'com', 'clap', [B, 3]]]] },
      ] },
    { id: 's3', title: 'Bông hoa màu khổng lồ', zone: 'c', light: 'golden',
      camera: { target: [C + 0.2, 1.14, -0.7], yaw: 0, pitch: 7, dist: 6.2, fov: 41 }, close: { target: [C, 0.95, -0.7], yaw: 0, pitch: 7, dist: 4.9, fov: 41 },
      startActors: { noi: { x: C + 0.66, z: 0.25, yaw: 0 }, com: { x: C - 3.45, z: -0.1, yaw: 45 }, doozie: { x: C + 3.1, z: 0.05, yaw: -40 }, cunbo: { x: C + 3.95, z: 0.4, yaw: -40 }, bacman: { x: C - 0.45, z: -2.0, yaw: 0 } },
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Cả nhà lùi lại một chút nào! Lốc cốc, lốc cốc, to lên nào!',
          do: [['pose', 'noi', 'cheer', [C, 3], true], ['rattle', 1100], ['delay', 1100, ['lid', 1, 350]], ['delay', 1200, ['emit', 'steam', 'noi/top', { ms: 2600, rate: 26 }]], ...hoaTim,
            ['delay', 1500, ['emit', 'steam', { at: 'chau', d: [0, 0.5, 0.3] }, { ms: 1500, rate: 26, area: [0.5, 0.2, 0.2] }]], ['delay', 1500, ['emit', 'steam', { at: 'bac4', d: [0, 0.2, 0.3] }, { ms: 1500, rate: 26, area: [1.6, 0.2, 0.2] }]],
            ...['chau', 'hoa', 'chanhto', 'sodato', 'bi1', 'bi2', 'bi3', 'hu1', 'hu2', 'hu3', 'hu4', 'hu5', 'hu6', 'hu7'].flatMap((k, i) => [['hide', k], ['delay', 1900 + i * 60, ['size', k, 1, 1000, 0.05]]]),
            ['delay', 3500, ['fx', { at: 'chau', d: [0, 1.4, 0.4] }]], ['delay', 3700, ['fx', { at: 'bac5', d: [0, 0.6, 0.4] }]], ['delay', 3600, ['pose', 'com', 'gasp', [C - 2.2, 1]]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C + 1.8, 1]]], ['delay', 4300, ['lid', 0, 500]]] },
        { voice: 'bacman', speaker: 'Bác Mận', text: 'Màu tím của bắp cải có cái tên dài ngoằng: an-tô-xi-a-nin. Mình vẽ mỗi hạt màu thành một bông hoa cho dễ nhìn nhé!',
          focus: { ...HOA, target: [C - 1.35, 0.98, -1.4], dist: 3.3 },
          do: [['walk', 'noi', [C + 1.0, 0.25], [C + 0.4, 3], 1.6], ['delay', 500, ['pose', 'bacman', 'pointAt', [C - 1.1, 0.4], true]], ['delay', 1800, ['turn', 'hoa/nhuy', [0, 0, 7], 350]], ['delay', 2200, ['turn', 'hoa/nhuy', [0, 0, -7], 600, [0, 0, 7]]], ['delay', 2850, ['turn', 'hoa/nhuy', [0, 0, 0], 350, [0, 0, -7]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Đồ chua như chanh mang theo rất nhiều hạt tí hon, mình vẽ thành bi trắng. Bé đưa bi cho hoa, xem hoa đổi thế nào nhé!',
          do: [['pose', 'com', 'pointAt', [C - 2.6, 0.8], true]],
          interactive: { type: 'drag', hint: '👆 Kéo từng viên bi trắng lên bông hoa', focus: HOA, settleMs: 1400,
            items: [1, 2, 3].map((k) => ({ prop: `bi${k}`, to: `hoa/b${k}`, size: 62, goalSize: 70, snap: 56, grab: [0, 0.07, 0], do: nhanbi(k, NUA + (GAP - NUA) * (k - 1) / 3, NUA + (GAP - NUA) * k / 3) })), seq: true,
            onDone: [...hoaHong, ['emit', 'hearts', { at: 'chau', d: [0, 1.0, 0.4] }, { n: 6 }], ['pose', 'com', 'clap', [C - 2.6, 2]]], doneText: '🩷 Hoa nhận bi, khép cánh, hóa hồng!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Muối nở thì làm ngược lại: nó lấy bớt bi đi. Bé kéo cho bi bay sang hộp muối nở, xem hoa thành màu gì!',
          do: [...hoaHong, ['pose', 'doozie', 'pointAt', [C + 2.2, 0.8], true]],
          interactive: { type: 'slider', hint: '👆 Kéo để muối nở lấy bi', from: '🩷', to: '💙', focus: HOA,
            drive: [...gap(MO, GAP, 0).map(([o, r, to, , from]) => [o, r, to, from]), ...lop('hong', -2, 1.35, 0).map(([o, r, to, , from]) => [o, r, to, from]), ...lop('xanh', 1.4, -1.45, 0).map(([o, r, to, , from]) => [o, r, to, from]), ...[1, 2, 3].map((k) => ['move', `hoa/b${k}`, BI[k], [0, 0, 0]])],
            steps: [{ at: 0.4, hint: '💜 Bớt bi, hoa về màu tím!' }, { at: 0.7, hint: '💙 Bi đi hết, cánh hoa xòe ra!' }],
            onDone: [...['hide'].flatMap((h) => [1, 2, 3].map((k) => [h, `hoa/b${k}`])), ...gap(MO, MO, 0), ...lop('hong', 0, 0, 0), ...lop('xanh', 1, 1, 0), ['emit', 'sparkle', { at: 'sodato', d: [0, 0.5, 0.1] }, { n: 10 }], ['delay', 200, ['turn', 'sodato', [0, 0, 6], 200]], ['delay', 420, ['turn', 'sodato', [0, 0, -6], 300, [0, 0, 6]]], ['delay', 740, ['turn', 'sodato', [0, 0, 0], 250, [0, 0, -6]]]], doneText: '💙 Vẫn bông hoa ấy, giờ xòe cánh xanh!' } },
        { voice: 'bacman', speaker: 'Bác Mận', text: 'Muối nở là chất kiềm, ngược với chua. Đây là thang màu của bắp cải: đi từ chua sang kiềm. Bé đặt ba hũ còn thiếu vào bậc nhé!',
          do: [['walk', 'noi', [C - 0.35, 0.3], [C, 3], 1.8], ['walk', 'doozie', [C + 4.3, -0.15], [C + 3.4, 2], 1.8], ['walk', 'cunbo', [C - 1.2, 0.45], [C - 0.8, 3], 3.2], ['pose', 'bacman', 'holdShow', [C, 3], true]],
          interactive: { type: 'drag', seq: false, hint: '🌈 Hồng, tím, rồi xanh lam, từ trái sang nhé', focus: THANG, settleMs: 700,
            items: [['hu2', 'bac2'], ['hu3', 'bac3'], ['hu4', 'bac4']].map(([k, b]) => ({ prop: k, to: b, size: 78, goalSize: 66, grab: [0, 0.2, 0], do: [['emit', 'star', { at: k, d: [0, 0.3, 0.2] }, { n: 5 }]] })),
            onDone: [...[2, 3, 4].map((k) => ['put', `hu${k}`, `bac${k}`, null, 0]), ...[1, 2, 3, 4, 5, 6, 7].flatMap((k) => [['delay', k * 130, ['move', `hu${k}/hu`, [0, 0.10, 0], 160, [0, 0, 0]]], ['delay', k * 130 + 170, ['move', `hu${k}/hu`, [0, 0, 0], 200, [0, 0.10, 0]]]]), ['pose', 'doozie', 'cheer', [C + 3.4, 3]]], doneText: '🎨 Đủ thang màu, từ đỏ tới xanh lục!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'À, chẳng có cầu vồng nào rơi cả! Vẫn là màu của bắp cải, gặp chua thì hồng, gặp kiềm thì xanh. Về sửa hình thôi!',
          focus: { target: [C + 0.2, 1.02, -0.8], yaw: 0, pitch: 7, dist: 5.9, fov: 41 }, do: [['walk', 'noi', [C - 0.72, 0.28], [C - 0.7, 3], 2.0], ['delay', 1200, ['pose', 'noi', 'cheer', [C - 0.7, 3], true]], ['delay', 800, ['rattle', 1000]], ['pose', 'com', 'clap', [C - 2.6, 3]], ['walk', 'doozie', [C + 3.75, 0.0], [C + 3.0, 3], 1.6, 'cheer'], ['walk', 'cunbo', [C - 1.75, 0.35], [C - 1.4, 3], 1.5, 'cheer'], ['pose', 'bacman', 'clap', [C - 0.3, 3]]] },
      ] },
    { id: 's4', title: 'Lọ nào là chanh?', zone: 'a', light: 'dusk',
      camera: { target: [A + 0.05, 1.08, -0.4], yaw: 0, pitch: 6, dist: 5.9, fov: 41 }, close: { target: [A + 0.4, 0.86, -0.3], yaw: 0, pitch: 6, dist: 4.3, fov: 41 },
      startActors: { bacman: { x: A + 1.48, z: -1.92, yaw: 0 }, noi: { x: A - 1.70, z: -0.12, yaw: -15 }, doozie: { x: A - 3.1, z: 0.0, yaw: 35 }, com: { x: A + 1.15, z: -0.35, yaw: -25 }, cunbo: { x: A + 2.85, z: 0.15, yaw: -45 } },
      setup: [['hide', 'canh'], ['hide', 'chanh'], ['hide', 'diachanh'], ['show', 'lt1'], ['show', 'lt2'], ['show', 'ct1'], ['show', 'ct2'], ['show', 'nh1'], ['show', 'nh2'], ['show', 'ongt']],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ về sửa hình đây! Bé lau lớp hơi nước giúp tớ, xem ai đổi màu bát canh nào!',
          focus: KINH, do: [['pose', 'noi', 'pointAt', [A - 2.2, 0.8], true], ['face', 'doozie', [A - 2.6, 1.8]], ['walk', 'bacman', [A + 0.66, -1.95], [A + 0.66, 3], 1.5], ['delay', 700, ['walk', 'com', [A + 1.95, -0.4], [A + 1.4, 3], 1.5]]],
          interactive: { type: 'erase', doneText: '🥬 Kính sáng rồi, hóa ra là bắp cải!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Rõ rồi nhé: chanh không nhuộm hồng cho canh đâu. Chính màu của bắp cải đổi: gặp chua thành hồng, gặp muối nở thành xanh.',
          focus: { ...KINH, dist: 2.75 }, do: [['kinh', 'ro'], ['pose', 'doozie', 'pointAt', [A - 2.5, 1.0], true], ['pose', 'noi', 'clap', [A - 1.8, 3]]] },
        { voice: 'bacman', speaker: 'Bác Mận', text: 'Hai lọ này rơi mất nhãn rồi. Bác nhỏ mỗi lọ vào một cốc nước bắp cải: cốc hồng, cốc xanh. Bé dán nhãn đúng lọ giúp bác nhé!',
          do: [['kinh', 'ro'], ['pose', 'bacman', 'holdShow', [A + 0.6, 3], true], ...nho('ongt', ban(-0.36, 0.40, 0.12), ban(0.36, 0.13, 0.08), 300), ['delay', 1200, ['fade', 'ct1/hong', 1, 900, 0]], ...nho('ongt', ban(0.60, 0.40, 0.12), ban(0.36, 0.13, 0.08), 2500), ['delay', 3400, ['fade', 'ct2/xanh', 1, 900, 0]]],
          interactive: { type: 'drag', hint: '🏷️ Kéo từng nhãn về đúng lọ', focus: { target: [A + 0.62, 0.78, -1.1], yaw: 0, pitch: 13, dist: 1.95, fov: 40 }, settleMs: 600,
            items: [{ prop: 'nh2', to: { at: 'lt1', d: [0, 0.086, 0.092] }, rot: [0, 0, 0], size: 70, goalSize: 78, do: [['emit', 'sparkle', 'lt1', { n: 8 }]] }, { prop: 'nh1', to: { at: 'lt2', d: [0, 0.086, 0.092] }, rot: [0, 0, 0], size: 70, goalSize: 78, do: [['emit', 'sparkle', 'lt2', { n: 8 }]] }],
            onDone: [['put', 'nh2', { at: 'lt1', d: [0, 0.086, 0.092] }, [0, 0, 0], 0], ['put', 'nh1', { at: 'lt2', d: [0, 0.086, 0.092] }, [0, 0, 0], 0], ['pose', 'bacman', 'clap', [A + 0.6, 3]], ['pose', 'com', 'cheer', [A + 1.6, 3]]], doneText: '🔍 Đúng rồi! Bắp cải mách cho mình đấy!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Lỡ mình gặp một lọ không có nhãn, chẳng biết bên trong là gì, thì mình làm sao nhỉ?',
          do: [['walk', 'cunbo', [A + 1.2, 0.15], [A + 1.1, 3], 1.7], ['walk', 'noi', [A - 0.55, 0.05], [A - 0.3, 3], 1.6], ['delay', 1000, ['pose', 'cunbo', 'wave', [A + 1.1, 3], true]]],
          interactive: { type: 'pick', hint: '🏷️ Gặp lọ không có nhãn thì...', options: ['Nếm thử một ngụm', 'Để yên, hỏi người lớn'], answer: 1, wrong: '🤔 Không biết là gì thì không nếm đâu. Chọn lại nhé!', doneText: '🙋 Để yên và hỏi, thế là an toàn!' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Dọn đồ thử, rửa tay sạch, bát canh hồng được bưng ra. Bé ơi, trả lời hai câu hỏi nhỏ để nhận Thẻ Bí Kíp nhé!',
          do: [...['lt1', 'lt2', 'ct1', 'ct2', 'nh1', 'nh2', 'ongt'].map((k) => ['hide', k]), ['show', 'canh'], ['show', 'canh/hong'], ['show', 'batcun'], ['emit', 'steam', ban(0, 0.2, 0.05), { ms: 6000, rate: 2.5 }], ['walk', 'doozie', [A - 1.15, -0.05], [A - 0.8, 3], 2.0], ['pose', 'com', 'cheer', [A + 1.6, 4]], ['pose', 'noi', 'cheer', [A - 0.3, 4]], ['walk', 'cunbo', [A + 2.35, 0.12], [A + 2.2, 3], 1.6, 'cheer'], ['pose', 'bacman', 'wave', [A + 0.6, 4]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Nước bắp cải tím gặp chanh thì thành màu gì?', options: ['Màu hồng', 'Màu xanh lục', 'Vẫn màu tím'], answer: 0, praise: '🎉 Đúng rồi! Gặp đồ chua là hóa hồng!', hint: 'Nhớ bát canh lúc Nồi vắt chanh nhé!' },
            { q: 'Màu mới của nước từ đâu ra?', options: ['Cầu vồng rơi vào bát', 'Vỏ quả chanh màu vàng', 'Chính màu bắp cải đổi'], answer: 2, praise: '🎉 Giỏi lắm! Vẫn là màu bắp cải, chỉ đổi thôi!', hint: 'Nhớ bông hoa khổng lồ khép cánh rồi xòe cánh nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Canh hồng ngon quá, lốc cốc! Hẹn bé chương sau nhé: có quả táo vừa cắt xong, quay đi quay lại đã ngả nâu mất rồi!',
          do: [...['lt1', 'lt2', 'ct1', 'ct2', 'nh1', 'nh2', 'ongt'].map((k) => ['hide', k]), ['show', 'canh'], ['show', 'canh/hong'], ['show', 'batcun'], ['walk', 'noi', [A + 0.1, 0.15], [A + 0.1, 3], 1.5], ['delay', 900, ['rattle', 1300]], ['delay', 2400, ['pose', 'noi', 'cheer', [A + 0.1, 3], true]], ['pose', 'com', 'clap', [A + 1.6, 3]], ['pose', 'doozie', 'clap', [A - 0.8, 3]], ['delay', 1500, ['fx', [A + 0.1, 1.4, 0.3]]], ['delay', 1600, ['emit', 'confetti', [A + 0.4, 1.9, 0.1], { n: 26, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
