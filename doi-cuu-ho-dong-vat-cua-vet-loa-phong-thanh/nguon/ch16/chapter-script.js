// Chương 16 · Chim cú xoay đầu ra sau lưng (mắt gắn chặt nên cả đầu phải quay, tới khoảng ba phần tư vòng rồi quay ngược về). Nguồn: facts/ch16.md
// Ba khu trên một lối gạch: a sân nhà cổ dưới cây đa (x -12,5) · b bờ tường gạch bên bìa rừng (x 0) · c sân đình có mâm tre và phông vải chàm tròn (x 12,5)
let SF = null; if (typeof window !== 'undefined') import('../shared/sfx.js').then((m) => { SF = m; });   // chỉ có trong trình duyệt; các công cụ kiểm bằng Node bỏ qua
const tones = (...a) => SF?.tones(...a), hisses = (...a) => SF?.hisses(...a);
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A + 3.62, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const CANH = { target: [B + 0.05, 1.32, -1.5], yaw: 0, pitch: 4, dist: 2.7, fov: 40, up: 0.03 };
const MAT = { target: [C - 0.88, 0.68, -1.0], yaw: 0, pitch: 7, dist: 2.05, fov: 40, up: 0.02 };
const CO = { target: [C - 0.06, 1.19, -1.7], yaw: 0, pitch: 4, dist: 2.0, fov: 40, up: 0.0 };
const TO = { target: [C + 0.36, 1.19, -1.55], yaw: 0, pitch: 6, dist: 3.75, fov: 41, up: 0.0 };
const DOT = { d8: 10, d9: 20, d10: 30, d11: 40, d12: 45, d13: 50, d14: 45, dau: 30 };   // phần trên của cổ xoay nhiều, phần giữa khá cứng: cộng lại là 270 độ
const xoay = (to, from, ms) => [...Object.entries(DOT).map(([k, a]) => ['turn', `cuto/${k}`, [0, a * to, 0], ms, [0, a * from, 0]]), ['turn', 'dongho/kim', [0, 0, 270 * to], ms, [0, 0, 270 * from]]];
const chop = (t) => [['delay', t, ['move', 'cuto/mi', [0.0165, 0, 0], 90, [0, 0, 0]]], ['delay', t + 170, ['move', 'cuto/mi', [0, 0, 0], 110, [0.0165, 0, 0]]]];
const the = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => [['delay', i * 210, ['size', `so14/k${a + i}`, 1, 260, 0.05]], ['delay', i * 210, ['sfx', 'pop', 0.5]]]).flat();
const MACH = [[-0.316, 1.002, -1.778], [-0.249, 1.0, -1.756], [-0.185, 1.021, -1.735], [-0.141, 1.069, -1.721], [-0.128, 1.135, -1.716], [-0.136, 1.204, -1.72], [-0.143, 1.271, -1.723], [-0.127, 1.342, -1.732], [-0.12, 1.413, -1.766], [-0.149, 1.483, -1.791], [-0.173, 1.589, -1.782]];
const MACH2 = [[-0.295, 1.002, -1.843], [-0.228, 1.0, -1.821], [-0.164, 1.021, -1.8], [-0.119, 1.069, -1.786], [-0.107, 1.135, -1.782], [-0.123, 1.204, -1.787], [-0.157, 1.271, -1.79], [-0.174, 1.342, -1.782], [-0.181, 1.413, -1.747], [-0.152, 1.483, -1.723], [-0.127, 1.589, -1.731]];
const mau = (L) => L.map(([x, y, z]) => [C + x, y, z + 0.012]);
const GIOT = [1, 2, 3, 4, 5, 6];
const TOI = { zone: 'c', at: [C - 0.12, 0.30, -1.75], rot: [0, -18, 0], scale: 3.9, hidden: true };
export const CHAPTER_SCRIPT = {
  n: 16, id: 'dongvatla-ch16', v: 1, icon: '🦉', title: 'Chim cú xoay đầu ra sau lưng',
  lesson: 'Mắt cú gắn chặt nên cả đầu phải quay, tới khoảng ba phần tư vòng rồi quay ngược về. Tin lạ thì hỏi người biết rõ nhé!',
  cast: [['cuda', 'Cụ Đa', 1.12]],
  calls: {
    rit: ({ now }) => { if (!now) hisses({ d: 0.8, a: 0.2, v: 0.055, f: 2100, to: 2900, q: 3 }); },
    de: ({ now }) => { if (!now) for (let i = 0; i < 10; i++) tones([[0, 4300], [1, 4250]], { at: i * 0.16 + (i % 5 === 4 ? 0.1 : 0), d: 0.07, a: 0.01, v: 0.018 }); },
    laxao: ({ now }) => { if (!now) for (let i = 0; i < 5; i++) hisses({ at: i * 0.11, d: 0.09, a: 0.01, v: 0.13, f: 3000 + (i % 2) * 1300, q: 1.2 }); },
  },
  moods: {
    dusk: { tint: [0.80, 0.80, 1.03], fog: '#9ca8dc', sky: ['#2c489c', '#4460b4', '#6c7ccc', '#b096cc', '#f4b0a8'], glow: 1, stars: 0.6, orb: 1 },
    night: { tint: [0.68, 0.78, 1.06], sun: '#e8ecff', k: 1.06, ambient: [0.18, 0.205, 0.33], exposure: 1.04, fog: '#6c88c4', glow: 1, sky: ['#1c3680', '#264698', '#345cae', '#5278c0', '#7c98d4'] },
    dawn: { tint: [0.95, 0.96, 1.07], exposure: 1.05, ambient: [0.18, 0.17, 0.22], glow: 0.7 },
  },
  props: {
    cu: { zone: 'a', at: 'canh', rot: [0, 74, 0], scale: 2.6, hidden: true },
    cubay: { zone: 'a', at: [A - 5.5, 3.2, -2.2], scale: 2.2, hidden: true },
    cub: { zone: 'b', model: 'cu', at: 'canhb', rot: [0, -84, 0], scale: 2.0 },
    cubayb: { zone: 'b', model: 'cubay', at: [B - 0.12, 1.4, -1.5], scale: 1.9, hidden: true },
    dlT: { zone: 'b', model: 'dongla', at: 'laT', scale: 2.5 }, dlP: { zone: 'b', model: 'dongla', at: 'laP', rot: [0, 40, 0], scale: 2.5 },
    denlong: { zone: 'a', at: [A + 1.9, 0.9, -0.6], scale: 1.35, hidden: true, hold: { socket: 'R', offset: [0, 0.02, 0.03] } },
    thiep: { zone: 'a', at: [A + 0.2, 0.7, 0.3], scale: 1.9, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.03, 0.36] } },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    cuto: { ...TOI }, so14: { ...TOI },
    dongho: { zone: 'c', at: [C + 1.0, 0.19, -1.30], rot: [0, -8, 0], scale: 2.7, hidden: true },
    haimat: { zone: 'c', at: [C - 0.98, 0.19, -1.05], scale: 2.7, hidden: true },
    domdom: { zone: 'c', at: [C - 1.6, 1.05, -0.45], scale: 1.5, hidden: true },
    ...Object.fromEntries(GIOT.map((i) => [`giot${i}`, { zone: 'c', model: 'giot', at: [C - 0.3, 1.0, -1.75], scale: 0.85, hidden: true }])),
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['camTuCau', -8.73, 1.37, 13, 1.06], ['meo', -7.24, -0.94, 36, 1.14], ['camTuCau', -15.86, -2.41, -30, 1.07], ['chauHoa', -3.23, 1.29, -3, 1.01], ['camTuCau', -5.33, -1.09, -29, 1.04], ['chauHoa', -1.58, -2.66, -35, 0.99], ['camTuCau', 15.32, 1.3, -24, 0.99], ['chauHoa', 9.89, -1.88, 37, 0.95]],   // đêm làng: chậu hoa, cẩm tú cầu, một chú mèo; không bướm, không hoa ban ngày
  butterflies: [],
  scenes: [
    { id: 's1', title: 'Đêm trăng dưới gốc đa', zone: 'a', light: 'dusk',
      camera: { target: [A + 0.75, 1.20, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.5, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cunkl: { x: A - 1.35, z: 0.4, yaw: 22 }, vet: { x: A - 0.55, z: 0.15, yaw: 12 }, com: { x: A + 0.4, z: 0.1, yaw: -8 }, doozie: { x: A + 1.25, z: -0.1, yaw: -16 }, cuda: { x: A + 2.3, z: -0.55, yaw: -20 } },
      setup: [['hold', 'cuda', 'denlong'], ['show', 'denlong'], ['emit', 'firefly', [A + 0.5, 0.9, -0.6], { loop: true, rate: 2, area: [4, 0.6, 1] }]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Trăng vừa lên. Xe Tin Nóng đỗ dưới gốc đa, trong sân nhà cổ ở một ngôi làng ven rừng Việt Nam mình. Cụ Đa xách đèn ra đón.',
          do: [['call', 'de'], ['pose', 'cuda', 'wave', [A + 1.7, 3]], ['delay', 1300, ['pose', 'com', 'wave', [A + 1.0, 2]]], ['delay', 1900, ['pose', 'doozie', 'wave', [A + 1.6, 2]]], ['delay', 2400, ['bay', 1300]]] },
        { voice: 'cuda', speaker: 'Cụ Đa', text: 'Các cháu vào sân nào! Trăng sáng, gió mát thế này, cụ kể chuyện làng cho nghe nhé.',
          do: [['walk', 'cuda', [A + 2.0, -0.35], [A + 1.6, 3], 1.2], ['delay', 900, ['pose', 'cuda', 'wave', [A + 1.7, 3], true]], ['delay', 2000, ['pose', 'com', 'cheer', [A + 0.6, 3]]], ['delay', 1800, ['path', 'cubay', [[A - 5.5, 3.2, -2.4], [A - 3.6, 2.5, -1.7], [A - 2.1, 2.05, -1.75], [A - 1.42, 1.62, -1.92]], 2300, { ease: false }]], ['delay', 4100, ['hide', 'cubay']], ['delay', 4080, ['show', 'cu']], ['delay', 4300, ['call', 'rit']]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Suỵt! Có bạn chim đậu trên cành đa kìa. Bạn ấy quay lưng lại mà... ơ, sao cái mặt nhìn thẳng tụi mình?',
          focus: { target: [A - 0.55, 1.08, -0.8], yaw: 0, pitch: 3, dist: 4.5, fov: 41, up: 0.05 },
          do: [['hide', 'cubay'], ['show', 'cu'], ['glow', 'cu', 0.42, 0], ['turn', 'cu/dau', [0, 0, 0], 0], ['walk', 'doozie', [A + 0.15, 0.3], [A - 0.3, 2.6], 1.5], ['walk', 'com', [A + 1.0, 0.0], [A + 0.2, 2.4], 1.4], ['walk', 'vet', [A - 1.0, 0.45], [A - 0.8, 3], 1.4], ['walk', 'cunkl', [A - 1.95, 0.4], [A - 1.4, 3], 1.4], ['delay', 1000, ['pose', 'doozie', 'pointAt', [A - 0.3, 2.0], true]], ['delay', 2600, ['turn', 'cu/dau', [0, -168, 0], 1100, [0, 0, 0]]], ['delay', 3900, ['pose', 'com', 'gasp', [A + 0.2, 3]]], ['delay', 3700, ['pose', 'vet', 'gasp', [A - 0.8, 3]]], ['delay', 3600, ['sfx', 'pop', 0.5]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Cú vặn ngược cả đầu ra sau, chắc cái cổ hỏng mất rồi! Tớ viết lên Bảng Tin ngay!',
          focus: BANG,
          do: [['turn', 'cu/dau', [0, 0, 0], 900], ['walk', 'vet', [A + 3.12, 0.05], [A + 3.4, 3], 2.8], ['walk', 'cuda', [A + 2.05, -0.75], [A + 2.8, 2], 1.3], ['walk', 'cunkl', [A + 1.45, 0.35], [A + 2.7, 3], 2.2], ['delay', 1800, ['pose', 'vet', 'pointAt', [A + 3.8, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 3.2, 4]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Ơ, có bưu thiếp của Thính Giả Số Một gửi tới này! Trong thiếp hỏi: Bạn đã hỏi người biết rõ chưa?',
          focus: { target: [A + 0.75, 0.74, 0.0], yaw: 0, pitch: 4, dist: 2.9, fov: 41, up: 0.06 },
          do: [['turn', 'cu/dau', [0, 0, 0], 0], ['walk', 'com', [A + 0.75, 0.4], [A + 0.75, 4], 1.4], ['hold', 'com', 'thiep'], ['delay', 400, ['pose', 'com', 'holdShow', [A + 0.75, 4], true]], ['walk', 'doozie', [A + 0.0, 0.15], [A + 0.6, 2.4], 1.4], ['walk', 'cunkl', [A + 1.55, 0.2], [A + 0.9, 2.6], 1.8], ['walk', 'vet', [A + 2.75, 0.35], [A + 2.0, 3], 1.4], ['delay', 900, ['emit', 'sparkle', 'thiep', { n: 6 }]], ['delay', 4200, ['pose', 'doozie', 'gasp', [A + 0.5, 3]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Người biết rõ đứng ngay đây chứ đâu. Cụ Đa ơi, cổ bạn cú có làm sao không ạ?',
          focus: { target: [A + 1.15, 0.80, -0.1], yaw: 0, pitch: 4, dist: 3.4, fov: 41, up: 0.05 },
          do: [['drop', 'com'], ['hide', 'thiep'], ['walk', 'cunkl', [A + 0.9, 0.5], [A + 1.2, 4], 1.8], ['walk', 'cuda', [A + 1.75, -0.2], [A + 1.3, 3], 1.4], ['walk', 'doozie', [A - 0.75, 0.15], [A + 0.4, 3], 1.4], ['walk', 'com', [A + 0.0, 0.3], [A + 0.8, 3], 1.4], ['walk', 'vet', [A + 2.55, 0.45], [A + 2.0, 4], 1.4], ['delay', 1100, ['pose', 'cunkl', 'pointAt', [A + 1.7, 2.0], true]], ['delay', 2600, ['xu', 1500]], ['delay', 3000, ['pose', 'cuda', 'wave', [A + 1.4, 3]]]] },
      ] },
    { id: 's2', title: 'Ngồi yên sau bờ tường', zone: 'b', light: 'night', carry: ['denlong'],
      camera: { target: [B - 0.2, 1.18, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [B - 0.1, 0.92, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cuda: { x: B - 2.05, z: 0.1, yaw: 25 }, vet: { x: B + 1.35, z: 0.3, yaw: -14 }, com: { x: B - 1.2, z: 0.3, yaw: 14 }, doozie: { x: B + 2.15, z: 0.15, yaw: -25 }, cunkl: { x: B - 2.85, z: 0.35, yaw: 28 } },
      setup: [['drop', 'com'], ['hide', 'thiep'], ['hide', 'cu'], ['hold', 'cuda', 'denlong'], ['show', 'denlong'], ['show', 'cub'], ['hide', 'cubayb'], ['emit', 'firefly', [B, 0.9, -1.6], { loop: true, rate: 2.5, area: [4.2, 0.7, 1.2] }]],
      beats: [
        { voice: 'cuda', speaker: 'Cụ Đa', text: 'Cú lợn lưng xám đấy các cháu. Mình đứng sau bờ tường, tắt loa, nói khẽ. Đừng soi đèn thẳng vào mắt, bạn ấy sẽ bị lóa.',
          do: [['call', 'de'], ['pose', 'cuda', 'wave', [B - 1.6, 3], true], ['delay', 2600, ['pose', 'cuda', 'pointAt', [B - 1.2, 1.6], true]], ['delay', 2400, ['turn', 'cub/dau', [0, -30, 0], 700]], ['delay', 4400, ['turn', 'cub/dau', [0, 20, 0], 700]], ['delay', 1500, ['pose', 'com', 'gasp', [B - 0.8, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Tai bạn ấy giấu dưới lông mà nghe thính lắm! Bé chạm vào đống lá cho sột soạt, xem bạn ấy quay cái gì nhé!',
          focus: { target: [B - 0.20, 1.10, -1.0], yaw: 0, pitch: 5, dist: 4.3, fov: 41, up: 0.01 },
          do: [['walk', 'com', [B - 2.0, 0.55], [B - 1.4, 3], 1.4], ['walk', 'cuda', [B - 3.5, 0.1], [B - 2.0, 2.4], 1.5], ['walk', 'cunkl', [B - 4.2, 0.5], [B - 2.4, 3], 1.6], ['walk', 'vet', [B + 3.0, 0.5], [B + 2.0, 2.4], 1.4], ['walk', 'doozie', [B + 3.8, 0.3], [B + 2.6, 2.4], 1.4], ['turn', 'cub/dau', [0, 0, 0], 600]],
          interactive: { type: 'tap', hint: '🍂 Chạm hai đống lá', seq: true, settleMs: 1300, focus: { target: [B - 0.20, 1.10, -1.0], yaw: 0, pitch: 5, dist: 4.3, fov: 41, up: 0.01 }, targets: [
            { at: { at: 'laT', d: [0, 0.10, 0] }, size: 84, do: [['call', 'laxao'], ['move', 'dlT/tren', [0, 0.10, 0], 160, [0, 0, 0]], ['delay', 190, ['move', 'dlT/tren', [0, 0, 0], 420, [0, 0.10, 0]]], ['emit', 'leaves', 'laT', { n: 6 }], ['delay', 260, ['turn', 'cub/dau', [0, -118, 0], 540, [0, 0, 0]]]] },
            { at: { at: 'laP', d: [0, 0.10, 0] }, size: 84, do: [['call', 'laxao'], ['move', 'dlP/tren', [0, 0.10, 0], 160, [0, 0, 0]], ['delay', 190, ['move', 'dlP/tren', [0, 0, 0], 420, [0, 0.10, 0]]], ['emit', 'leaves', 'laP', { n: 6 }], ['delay', 260, ['turn', 'cub/dau', [0, 62, 0], 700, [0, -118, 0]]]] }],
            doneText: '🦉 Chỉ cái đầu quay thôi!' } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ồ, thân với chân đứng im re! Mà cái đầu quay nhanh quá, chắc nó xoay tít nhiều vòng như chong chóng!',
          focus: { target: [B + 0.35, 1.02, -0.7], yaw: 0, pitch: 4, dist: 4.4, fov: 41, up: 0.05 },
          do: [['turn', 'cub/dau', [0, -135, 0], 420, [0, 62, 0]], ['walk', 'vet', [B + 1.2, 0.4], [B + 1.0, 4], 1.8], ['walk', 'doozie', [B + 2.05, 0.25], [B + 1.4, 3], 1.8], ['walk', 'com', [B - 1.45, 0.3], [B - 0.6, 3], 1.4], ['walk', 'cuda', [B - 2.35, -0.0], [B - 1.4, 3], 1.4], ['walk', 'cunkl', [B - 0.55, 0.5], [B + 0.3, 3], 1.8], ['delay', 1500, ['turn', 'cub/dau', [0, 135, 0], 420, [0, -135, 0]]], ['delay', 3000, ['turn', 'cub/dau', [0, -135, 0], 420, [0, 135, 0]]], ['delay', 900, ['pose', 'vet', 'gasp', [B + 1.0, 4], true]], ['delay', 3200, ['bay', 1500]]] },
        { voice: 'cuda', speaker: 'Cụ Đa', text: 'Nhanh quá nên cháu tưởng thế thôi. Bé kéo thanh quay chậm, để ý xem cái đầu đi đường nào nhé!',
          focus: CANH, do: [['turn', 'cub/dau', [0, -135, 0], 300]],
          interactive: { type: 'slider', hint: '🐢 Kéo chậm, nhìn cái đầu', from: '👈', to: '👉', focus: { ...CANH, target: [B - 0.02, 1.68, -1.5], dist: 1.85, up: 0 }, drive: [['turn', 'cub/dau', [0, 135, 0], [0, -135, 0]]], steps: [{ at: 0.42, hint: '👀 Mặt quay ngang phía trước mình', do: [['sfx', 'click', 0.4]] }, { at: 0.75, hint: '👉 Rồi mới sang bên kia' }], doneText: '↩️ Không hề quay trọn vòng!', onDone: [['delay', 900, ['turn', 'cub/dau', [0, 0, 0], 900, [0, 135, 0]]]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Nó quay ngược lại lối cũ, đi ngang phía trước. Giờ bé giữ nút, cả nhóm im thật im, xem bạn ấy bay nhé!',
          focus: { target: [B - 0.1, 1.10, -0.9], yaw: 0, pitch: 4, dist: 3.8, fov: 41, up: 0.04 },
          do: [['turn', 'cub/dau', [0, 0, 0], 300], ['show', 'cub'], ['pose', 'cunkl', 'wave', [B - 0.3, 4], true], ['walk', 'vet', [B + 1.7, 0.5], [B + 1.0, 4], 1.4], ['walk', 'doozie', [B + 2.45, 0.2], [B + 1.4, 3], 1.4]],
          interactive: { type: 'hold', label: '🤫 Giữ im lặng', hint: '🤫 Giữ nút, nín thở nhìn', window: [0.6, 0.92], ms: 2600, focus: { target: [B - 0.1, 1.42, -1.2], yaw: 0, pitch: 3, dist: 3.4, fov: 41, up: 0.02 }, drive: [['turn', 'cub/than', [0, 0, -16]], ['move', 'cub', [0, -0.03, 0]]], early: '🙂 Bạn ấy còn ngó quanh, im thêm chút nhé!', late: '😮 Giữ lâu quá rồi, thử lại nhé!', doneText: '🌙 Bay êm ru, chẳng nghe tiếng!',
            onDone: [['hide', 'cub'], ['flap', 'cubayb/vaiA', 'x', 15, 1.1], ['flap', 'cubayb/vaiB', 'x', -15, 1.1], ['flap', 'cubayb/coA', 'x', 14, 1.1, 0.2], ['flap', 'cubayb/coB', 'x', -14, 1.1, 0.2], ['path', 'cubayb', [[B - 0.12, 1.5, -1.5], [B - 0.75, 1.55, -1.0], [B - 1.4, 1.75, -1.1], [B - 2.6, 2.3, -2.2], [B - 4.6, 3.6, -4.4]], 4200, { ease: false, pitch: 0.5 }], ['delay', 4300, ['hide', 'cubayb']]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Bay sát bên mà êm như ru! Nhưng sao bạn ấy không liếc mắt cho nhanh, lại quay cả cái đầu? Phải soi kỹ mới được!',
          do: [['hide', 'cub'], ['walk', 'vet', [B + 0.45, 0.5], [B + 0.6, 4], 1.4], ['walk', 'cunkl', [B - 0.45, 0.5], [B + 0.2, 3], 1.4], ['walk', 'doozie', [B + 1.35, 0.25], [B + 0.8, 3], 1.4], ['delay', 1000, ['pose', 'vet', 'cheer', [B + 0.5, 4], true]], ['delay', 3400, ['pose', 'vet', 'inspectGlasses', [B + 0.8, 3], true]], ['delay', 2400, ['pose', 'com', 'clap', [B - 1.0, 3]]]] },
      ] },
    { id: 's3', title: 'Chiếc cổ mười bốn đốt', zone: 'c', light: 'night', carry: ['denlong'],
      camera: { target: [C + 0.0, 1.24, -0.6], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 1.75, z: 0.25, yaw: 15 }, doozie: { x: C - 1.0, z: 0.45, yaw: 15 }, cunkl: { x: C - 2.6, z: 0.35, yaw: 25 }, com: { x: C + 1.45, z: 0.4, yaw: -20 }, cuda: { x: C + 2.3, z: 0.0, yaw: -25 } },
      setup: [['hide', 'cub'], ['hide', 'cubayb'], ['hold', 'cuda', 'denlong'], ['show', 'denlong'], ['emit', 'firefly', [C, 0.9, -0.8], { loop: true, rate: 2, area: [4.2, 0.6, 1] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ ơi, tớ nhìn đúng đầu rồi nhé! To lên, to lên nào, cho tớ xem cái cổ bạn cú!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.4, 2]], ['delay', 1000, ['loa', 2300, [C - 1.0, 3]]], ['delay', 2200, ['size', 'cuto', 1, 1500, 0.05]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3300, ['fx', { at: 'be', d: [0, 1.2, 0.3] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 0.6, 3]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 1.0, 3]]], ...chop(4300), ...chop(5600)] },
        { voice: 'cuda', speaker: 'Cụ Đa', text: 'Mắt cú to và dài như cái ống, cài chặt trong đầu. Bé kéo chiếc đèn qua lại, xem mắt ai đảo theo được nhé!',
          focus: MAT, do: [['size', 'cuto', 1, 0], ['show', 'haimat'], ['size', 'haimat', 1, 500, 0.1], ['show', 'domdom'], ['walk', 'vet', [C - 2.75, 0.45], [C - 2.0, 3], 1.4], ['walk', 'cunkl', [C - 3.5, 0.4], [C - 2.4, 3], 1.4], ['walk', 'doozie', [C + 0.75, 0.55], [C + 0.3, 3], 1.6]],
          interactive: { type: 'slider', hint: '🏮 Kéo đèn sang phải', from: '👁️', to: '🦉', focus: MAT, drive: [['path', 'domdom', [[C - 1.58, 0.90, -0.62], [C - 0.98, 0.98, -0.45], [C - 0.38, 0.90, -0.62]], null, { face: false }], ['turn', 'haimat/nguoi', [0, 30, 0], [0, -30, 0]], ['turn', 'haimat/cu', [0, 44, 0], [0, -44, 0]]], steps: [{ at: 0.5, hint: '👀 Mắt bé liếc, mặt cú quay' }], doneText: '🦉 Mắt cú đứng yên, cả mặt quay!', onDone: [['fx', { at: 'haimat', d: [0.2, 0.6, 0.1] }]] } },
        { voice: 'com', speaker: 'Cốm', text: 'À, nên muốn nhìn sang bên là phải quay cả đầu! Dưới lớp lông là chiếc cổ cong hình chữ S. Bé chạm từng khúc để đếm đốt nhé!',
          focus: CO, do: [['hide', 'haimat'], ['hide', 'domdom'], ['size', 'cuto', 1, 0], ['show', 'so14'], ...Array.from({ length: 14 }, (_, i) => ['size', `so14/k${i + 1}`, 0.05, 0])],
          interactive: { type: 'tap', hint: '🦴 Chạm từng khúc, từ dưới lên', seq: true, settleMs: 1700, focus: CO, targets: [{ at: 'cuto/d3', size: 74, do: the(1, 5) }, { at: 'cuto/d8', size: 74, do: the(6, 9) }, { at: 'cuto/d13', size: 74, do: the(10, 14) }], doneText: '🎉 Mười bốn đốt, gấp đôi cổ bé!', onDone: [...chop(300)] } },
        { voice: 'cuda', speaker: 'Cụ Đa', text: 'Hươu cao cổ có bảy đốt dài, còn cú có mười bốn đốt ngắn, xoay khéo lắm. Bé vẽ vòng tròn cho đầu quay tới lúc kịch nhé!',
          focus: TO, do: [['hide', 'so14'], ['walk', 'doozie', [C + 1.75, 0.55], [C + 1.2, 3], 1.5], ['walk', 'com', [C + 2.8, 0.5], [C + 1.8, 3], 1.5], ['size', 'cuto', 1, 0], ['show', 'dongho'], ['size', 'dongho', 1, 400, 0.1], ['size', 'dongho/q1', 0.02, 0], ['size', 'dongho/q2', 0.02, 0], ['size', 'dongho/q3', 0.02, 0], ...xoay(0, 0, 0)],
          interactive: { type: 'spin', hint: '🔄 Vẽ vòng tròn, đầu quay theo', at: { at: 'be', d: [0, 1.25, 0.2] }, size: 200, turns: 2.5, focus: TO, drive: xoay(1, 0, null), during: [['sfx', 'click', 0.25]], duringMs: 700,
            steps: [{ at: 0.32, hint: '👉 Một phần tư vòng', do: [['size', 'dongho/q1', 1, 260, 0.05], ['sfx', 'pop', 0.5]] }, { at: 0.64, hint: '🔙 Nửa vòng: nhìn ra sau lưng', do: [['size', 'dongho/q2', 1, 260, 0.05], ['sfx', 'pop', 0.5]] }, { at: 0.95, hint: '🛑 Ba phần tư vòng', do: [['size', 'dongho/q3', 1, 260, 0.05], ['sfx', 'pop', 0.5]] }], doneText: '🛑 Kịch rồi: ba phần tư vòng!', onDone: [['size', 'dongho/q1', 1, 0], ['size', 'dongho/q2', 1, 0], ['size', 'dongho/q3', 1, 0], ['sfx', 'ding'], ...chop(500)] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Kịch rồi! Ba phần tư vòng thôi, chứ không quay trọn vòng. Muốn nhìn tiếp thì phải quay ngược trở về.',
          focus: { target: [C - 0.30, 1.10, -1.0], yaw: 0, pitch: 5, dist: 4.2, fov: 41, up: 0.0 },
          do: [['show', 'dongho'], ['size', 'dongho/q1', 1, 0], ['size', 'dongho/q2', 1, 0], ['size', 'dongho/q3', 1, 0], ...xoay(1, 1, 0), ['walk', 'doozie', [C - 1.6, 0.0], [C - 1.1, 4], 1.8], ['walk', 'com', [C + 2.5, 0.35], [C + 1.8, 3], 1.5], ['walk', 'cuda', [C + 3.3, 0.05], [C + 2.2, 3], 1.3], ['delay', 1100, ['pose', 'doozie', 'gasp', [C - 1.2, 4], true]], ...xoay(0, 1, 2200).map((c) => ['delay', 3300, c]), ['delay', 3300, ['sfx', 'whoosh', 0.4]], ...chop(6000)] },
        { voice: 'cuda', speaker: 'Cụ Đa', text: 'Xoay thế mà không hại cổ đâu. Lỗ trong xương rất rộng, mạch máu luồn thong thả, nên máu vẫn lên đầu đều đều.',
          focus: { ...CO, target: [C + 0.02, 1.34, -1.7], dist: 2.25, up: 0.03 },
          do: [['hide', 'so14'], ...xoay(1, 0, 1500), ...GIOT.map((i) => ['delay', 1500, ['path', `giot${i}`, mau(i % 2 ? MACH : MACH2), 3000, { loop: true, start: Math.floor((i - 1) / 2) / 3 + (i % 2 ? 0 : 0.17), ease: false, face: false }]]), ['delay', 1700, ['sfx', 'beat', 0.6]], ['delay', 3000, ['sfx', 'beat', 0.6]], ['delay', 4300, ['sfx', 'beat', 0.6]], ...chop(3600)] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Cổ có hỏng gì đâu, khéo quá đi chứ! Đính chính, đính chính! Tớ chạy về sửa bản tin đây!',
          do: [...GIOT.flatMap((i) => [['path', `giot${i}`], ['hide', `giot${i}`]]), ...xoay(0, 1, 1400), ['walk', 'vet', [C - 1.45, 0.5], [C - 1.2, 4], 1.7], ['walk', 'cunkl', [C - 2.3, 0.45], [C - 1.5, 3], 1.6], ['walk', 'com', [C + 1.5, 0.2], [C + 0.2, 3], 1.6], ['walk', 'cuda', [C + 2.35, 0.0], [C + 1.2, 3], 1.3], ['walk', 'doozie', [C + 0.8, 0.45], [C - 0.4, 3], 1.8], ['delay', 900, ['xu', 1200]], ['delay', 2400, ['loa', 2400, [C - 1.2, 4]]], ['delay', 2700, ['pose', 'cunkl', 'clap', [C - 1.8, 3]]], ['delay', 2900, ['pose', 'com', 'clap', [C + 0.7, 3]]]] },
      ] },
    { id: 's4', title: 'Bản tin lúc rạng đông', zone: 'a', light: 'dawn',
      camera: { target: [A + 1.7, 1.12, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 1.9, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 3.05, z: 0.15, yaw: 10 }, com: { x: A + 2.05, z: 0.3, yaw: 12 }, cunkl: { x: A + 1.2, z: 0.35, yaw: 20 }, doozie: { x: A + 0.35, z: 0.1, yaw: 22 }, cuda: { x: A + 2.4, z: -0.75, yaw: 5 } },
      setup: [['hide', 'cu'], ['hide', 'cubay'], ['drop', 'cuda'], ['hide', 'denlong']],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Cổ bạn cú chẳng hỏng, chỉ có bản tin của tớ hỏng thôi! Bé vuốt miếng lau, xóa giúp tớ với nào!',
          do: [['pose', 'vet', 'pointAt', [A + 3.8, 0.9], true], ['delay', 800, ['pose', 'com', 'cheer', [A + 2.3, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Bản tin mới tinh đây!', onDone: [['pose', 'vet', 'cheer', [A + 3.1, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít còn một chỗ sai. Bé tìm ra rồi thay bằng điều cụ Đa vừa chỉ nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A + 2.4, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Cú nhìn sau lưng', 'nhờ cái cổ', 'vặn hỏng'], wrongPart: 2, options: ['gắn lò xo', 'mười bốn đốt'], answer: 1, wrong: '🤔 Nhớ mấy thẻ số cạnh cổ cú nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'cuda', speaker: 'Cụ Đa', text: 'Ngày xưa nghe cú kêu đêm, người ta sợ xui. Đó là lời đồn thôi! Cú bắt chuột giữ lúa, là bạn của nhà nông đấy các cháu.',
          do: [['walk', 'cuda', [A + 1.6, -0.55], [A + 1.5, 3], 1.4], ['walk', 'cunkl', [A + 0.75, 0.4], [A + 1.2, 3], 1.4], ['walk', 'doozie', [A - 0.1, 0.2], [A + 0.7, 3], 1.4], ['walk', 'com', [A + 2.35, 0.25], [A + 1.9, 3], 1.4], ['delay', 1500, ['pose', 'cuda', 'wave', [A + 1.6, 3], true]], ['delay', 4200, ['emit', 'hearts', { at: 'cuda', d: [0, 1.2, 0.1] }, { n: 4 }]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Gặp cú bị rơi, mình gọi kiểm lâm, đừng tự bắt. Còn đố bé: muốn nhìn sau lưng, bé làm thế nào?',
          do: [['walk', 'cunkl', [A + 1.0, 0.55], [A + 1.1, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A + 1.1, 4], true]]],
          interactive: { type: 'pick', hint: '🙂 Muốn nhìn sau lưng thì...', options: ['Xoay cả người lại', 'Bẻ cổ giống bạn cú'], answer: 0, wrong: '🤔 Cổ mình chỉ có bảy đốt, chọn lại nhé!', doneText: '🙂 Xoay cả người, cổ thật êm!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.1, 4]], ['pose', 'vet', 'cheer', [A + 3.1, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Gà gáy rồi! Bé trả lời hai câu đố để nhận Thẻ Siêu Lạ số mười sáu nhé.',
          do: [['pose', 'com', 'cheer', [A + 2.1, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Vì sao cú phải quay cả cái đầu?', options: ['Vì mắt không đảo được', 'Vì muốn làm xiếc', 'Vì cổ bị vặn hỏng'], answer: 0, praise: 'Đúng rồi! Mắt cú cài chặt trong đầu.', hint: 'Nhớ lúc bé kéo chiếc đèn qua lại nhé!' },
            { q: 'Đầu cú xoay được tới đâu?', options: ['Quay tròn mãi không dừng', 'Chỉ nhúc nhích một chút', 'Khoảng ba phần tư vòng'], answer: 2, praise: 'Chính xác! Rồi phải quay ngược về.', hint: 'Nhớ chiếc đồng hồ có vạch đỏ nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ số mười sáu đây rồi! Mà này, nghe đồn có bạn leo cây chậm rì, rơi xuống nước là chìm nghỉm! Đi xem ngay thôi!',
          do: [['walk', 'vet', [A + 0.3, 0.55], [A + 0.5, 4], 2.6], ['walk', 'doozie', [A - 0.6, 0.35], [A + 0.1, 3], 1.5], ['delay', 1700, ['loa', 3000, [A + 0.5, 4]]], ['delay', 3800, ['pose', 'doozie', 'gasp', [A - 0.2, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1.3, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
