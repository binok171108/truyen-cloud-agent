// Chương 23 · Chuồn chuồn bốn cánh, bốn cần lái (mỗi cánh có cơ riêng; đứng yên thì cánh trước, cánh sau lệch nhịp; vọt đi thì gần cùng nhịp). Nguồn: facts/ch23.md
// Ba khu trên một lối đi: a hiên nhà Doozie (x -12,5) · b cầu tre giữa ao sen, ô kính nhìn xuyên nước (x 0) · c sân lá sen, quạt giấy và chuồn chuồn khổng lồ (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A + 3.45, 0.74, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const COC = { target: [B - 0.10, 1.0, -1.35], yaw: 0, pitch: 9, dist: 1.8, fov: 40, up: 0.02 };
const KINH = { target: [B + 2.72, 0.70, -0.85], yaw: 0, pitch: 8, dist: 2.2, fov: 40, up: 0.06 };
const TO = { target: [C + 0.05, 1.12, -1.55], yaw: 0, pitch: 8, dist: 4.0, fov: 41, up: 0.03 };
const KE = { target: [A - 1.98, 0.34, -0.72], yaw: 0, pitch: 16, dist: 2.15, fov: 40, up: 0.04 };
// vỗ bốn cánh: t = độ rộng cánh trước, s = cánh sau, lech = cánh sau chậm hơn mấy phần của một nhịp (.5 = trước lên thì sau xuống), hz = nhịp
const vo = (k, t = 34, s = 34, lech = 0.5, hz = 9) => [['flap', `${k}/tA`, 'x', -t, hz], ['flap', `${k}/tB`, 'x', t, hz], ['flap', `${k}/sA`, 'x', -s, hz, lech], ['flap', `${k}/sB`, 'x', s, hz, lech]];
const nghi = (k) => vo(k, 0, 0);
const bay = (k) => [['turn', `${k}/chan`, [0, 0, 62], 300], ...vo(k)], dau = (k) => [['turn', `${k}/chan`, [0, 0, 0], 250, [0, 0, 62]], ...nghi(k)];
const re = (k) => [['flap', `${k}/tA`, 'x', -13, 5], ['flap', `${k}/sA`, 'x', -13, 5, 0.5], ['flap', `${k}/tB`, 'x', 44, 5], ['flap', `${k}/sB`, 'x', 44, 5, 0.5]];   // một bên quạt hẹp, một bên quạt rộng
const D0 = [B - 0.619, 0.862, -1.345], LO = [B - 0.12, 1.14, -0.88];   // chỗ đậu trên đầu cọc · chỗ đứng yên giữa trời
const VONG = [D0, [B - 0.1, 1.05, -1.30], [B + 0.62, 1.22, -1.32], [B + 0.50, 1.46, -1.45], [B - 0.45, 1.42, -1.50], [B - 0.95, 1.14, -1.42], D0];
const dem = (n, di) => ({ at: `c${n}`, size: 74, do: [['show', `so${n}`], ['sfx', 'ding', 0.6], ['fx', `c${n}`], ...(di ? [...bay('chuonb'), ['sfx', 'buzz', 0.3], ['path', 'chuonb', VONG, 2100, { face: false }], ...dau('chuonb').map((c) => ['delay', 2100, c])] : [])] });
const MAU = { tA: '#ffd86a', tB: '#8cc8ff', sA: '#8ff0a4', sB: '#d8a8ff' };
const can = (k) => ({ at: `bang/g${k}`, size: 54, do: [['tempo', 0.16, 0], ...nghi('to'), ...Object.keys(MAU).flatMap((q) => [['glow', `to/co${q}`, q === k ? 0.55 : 0, 200, 0, MAU[q]], ['turn', `bang/g${q}`, [q === k ? 34 : 0, 0, 0], 260]]), ['flap', `to/${k}`, 'x', k[1] === 'A' ? -36 : 36, 8], ['sfx', 'click', 0.5]] });
const tatCo = Object.keys(MAU).flatMap((q) => [['glow', `to/co${q}`, 0, 0], ['turn', `bang/g${q}`, [0, 0, 0], 0]]);
const PTO = [C + 0.30, 0.94, -2.05], RTO = [40, -14, 0];
const up = (p, k, h) => ({ prop: p, to: { at: k, d: [0, h, 0] }, rot: [180, 0, 0], size: 88, do: [['hide', `${p}/nuoc`], ['sfx', 'splash', 0.6], ['emit', 'splash', { at: k, d: [0, 0.05, 0.15] }, { n: 12 }]] });
export const CHAPTER_SCRIPT = {
  n: 23, id: 'dongvatla-ch23', v: 1, icon: '🌸', title: 'Chuồn chuồn bốn cánh, bốn cần lái',
  lesson: 'Mỗi cánh chuồn chuồn có cơ riêng, vỗ một kiểu riêng. Mình úp hết đồ đọng nước, còn ao sen thì giữ cho chuồn chuồn con!',
  cast: [['ngoaisen', 'Ông Ngoại Sen', 1.13]],
  props: {
    chuon: { zone: 'a', scale: 1.35, at: [A - 4.2, 2.6, -1.4], rot: [30, -12, 0], hidden: true },
    lon: { zone: 'a', at: [A - 2.44, 0.0, -0.44], scale: 1.0 }, chau: { zone: 'a', at: [A - 1.96, 0.0, -0.34], scale: 1.0 }, gao: { zone: 'a', at: [A - 1.47, 0.0, -0.44], scale: 1.0 },
    chuonb: { zone: 'b', model: 'chuon', scale: 1.25, at: D0, rot: [30, -18, 0] },
    so1: { zone: 'b', at: 'c1', hidden: true, scale: 0.95 }, so2: { zone: 'b', at: 'c2', hidden: true, scale: 0.95 }, so3: { zone: 'b', at: 'c3', hidden: true, scale: 0.95 },
    aut: { zone: 'b', at: [B + 2.20, 0.165, -0.72], scale: 1.15 }, vo: { zone: 'b', at: [B + 2.812, 0.93, -0.88], rot: [0, 0, 90], scale: 1.15, hidden: true },
    lq: { zone: 'b', at: [B + 2.98, 0.60, -0.72], scale: 0.8 },
    moi: { zone: 'b', model: 'chuonnon', scale: 1.25, at: [B + 2.84, 0.97, -0.845], rot: [66, 0, 90], hidden: true },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    to: { zone: 'c', model: 'chuonto', scale: 5.4, at: PTO, rot: RTO, hidden: true },
    bang: { zone: 'c', at: 'bang', rot: [-8, 0, 0], scale: 1.5, hidden: true },
  },
  flocks: [{ model: 'chim', at: [A + 2, 5.4, -15], r: [9, 0.6, 2], n: 5, v: 0.6, s: 1.5, kind: 'fly' }, { model: 'chim', at: [C - 3, 5.6, -15], r: [9, 0.5, 2], n: 4, v: 0.5, s: 1.5, kind: 'fly', ph: 2 }],
  // trang trí quanh sân (shared/dress.js)
  dress: [['duongXi', -15.4, 1.37, -38, 1.02], ['camTuCau', -9.64, 1.23, 34, 1.08], ['chauHoa', -16.57, -2.15, 37, 1.07], ['meo', -7.4, -0.74, -28, 1.1], ['duongXi', -8.39, -2.15, 25, 1.14], ['meo', -17.57, -2.19, 36, 1.06], ['duongXi', -3.7, 1.35, -7, 0.99], ['duongXi', 8.77, 1.3, -22, 1.14], ['camTuCau', 15.02, 1.23, -14, 1.07], ['chauHoa', 7.71, -0.47, -29, 1.03], ['meo', 7.39, -1.87, -4, 0.99], ['duongXi', 17.73, -0.58, -35, 1.06], ['camTuCau', 15.37, -0.36, -7, 1.1], ['chauHoa', 16.56, -2.56, 13, 1.12]],
  butterflies: [['Vang', -13.51, 1.08, -0.55, 0.55, 0.8], ['Hong', -10.34, 1.08, -0.53, 0.55, 0.9], ['Xanh', -3.9, 1.0, -1.1, 0.55, 0.9], ['Vang', 4.7, 1.0, -0.9, 0.55, 1], ['Vang', 9.0, 1.0, -0.7, 0.55, 1], ['Xanh', 17.2, 0.96, -0.7, 0.55, 0.9]],
  scenes: [
    { id: 's1', title: 'Tin nóng bên ao sen', zone: 'a', light: 'morning',
      camera: { target: [A + 0.2, 1.14, -0.5], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [A + 0.3, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cunkl: { x: A - 1.0, z: 0.35, yaw: 20 }, vet: { x: A - 0.2, z: 0.15, yaw: 10 }, com: { x: A + 0.75, z: 0.05, yaw: -8 }, doozie: { x: A + 1.55, z: 0.1, yaw: -15 }, ngoaisen: { x: A + 2.35, z: -0.75, yaw: -20 } },
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Hôm nay Xe Tin Nóng chẳng phải đi đâu xa. Sau nhà Doozie có một ao sen đang mùa hoa, và Ông Ngoại Sen đứng trên hiên vẫy cả đội vào.',
          do: [['pose', 'ngoaisen', 'wave', [A + 1.9, 3]], ['delay', 1300, ['pose', 'doozie', 'wave', [A + 1.3, 3]]], ['delay', 2000, ['pose', 'com', 'cheer', [A + 0.6, 3]]], ['delay', 2600, ['bay', 1400]]] },
        { voice: 'ngoaisen', speaker: 'Ông Ngoại Sen', text: 'Vào đây các cháu, sen nở thơm lừng! Muốn ra ao hay lên cầu tre thì đi cùng ông, nắm tay nhau, không chạy nhé.',
          focus: { target: [A + 1.85, 0.74, -0.4], yaw: 0, pitch: 4, dist: 2.7, fov: 41, up: 0.05 },
          do: [['walk', 'ngoaisen', [A + 2.1, -0.4], [A + 1.7, 3], 1.2], ['delay', 1300, ['pose', 'ngoaisen', 'wave', [A + 1.7, 3], true]], ['delay', 2600, ['pose', 'doozie', 'cheer', [A + 1.3, 3]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ơ, nhìn kìa! Cái gì đỏ chót bay ngang, khựng lại giữa trời, rồi lùi tuốt ra sau? Nó chẳng thèm quay đầu luôn!',
          focus: { target: [A + 0.70, 0.71, -0.2], yaw: 0, pitch: 3, dist: 2.55, fov: 41, up: 0.03 },
          do: [['walk', 'doozie', [A + 1.55, 0.2], [A + 0.8, 2], 1.4], ['walk', 'vet', [A - 0.25, 0.2], [A + 0.4, 2], 1.4], ...bay('chuon'), ['sfx', 'buzz', 0.4], ['path', 'chuon', [[A - 2.6, 2.1, -0.8], [A - 1.0, 1.5, -0.4], [A + 0.35, 1.08, 0.0], [A + 0.85, 1.04, 0.05]], 1900, { face: false }], ['delay', 3300, ['path', 'chuon', [[A + 0.85, 1.04, 0.05], [A + 0.5, 1.06, 0.05], [A + 0.08, 1.09, 0.05]], 2000, { face: false }]], ['delay', 1200, ['pose', 'doozie', 'pointAt', [A + 1.0, 1.8], true]], ['delay', 1500, ['pose', 'com', 'gasp', [A + 0.7, 3]]], ['delay', 3400, ['pose', 'vet', 'gasp', [A + 0.1, 3]]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Quác! Máy bay điều khiển từ xa! Bốn cánh, sơn đỏ, chạy êm ru! Chắc có ai nấp trong bụi chuối bấm nút. Tớ phát loa đây!',
          focus: BANG,
          do: [['path', 'chuon', [[A + 0.08, 1.09, 0.05], [A - 1.4, 2.3, -0.8], [A - 4.4, 3.4, -2.8]], 1700, { face: false }], ['delay', 1700, ['hide', 'chuon']], ['walk', 'vet', [A + 3.02, 0.05], [A + 3.3, 3], 2.6], ['walk', 'cunkl', [A + 0.9, 0.35], [A + 2.2, 3], 2.0], ['walk', 'ngoaisen', [A + 1.9, -0.75], [A + 2.6, 2], 1.3], ['delay', 1700, ['pose', 'vet', 'pointAt', [A + 3.7, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 3.1, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Tớ ngửi quanh bụi chuối rồi. Không có ai, không có nút bấm, chỉ có một quả chuối chín. Cậu đã nhìn kỹ chưa?',
          focus: { target: [A + 2.45, 0.70, -0.3], yaw: 0, pitch: 4, dist: 2.7, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [A + 2.15, 0.42], [A + 2.4, 4], 1.7], ['walk', 'vet', [A + 2.98, 0.35], [A + 2.8, 4], 1.4], ['delay', 1300, ['pose', 'cunkl', 'pointAt', [A + 2.8, 2.2], true]], ['delay', 3400, ['xu', 1800]], ['delay', 3500, ['sfx', 'oops']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Tớ thấy nó có cả mắt, cả chân nữa cơ. Ông ơi, cho tụi cháu ra cầu tre nhìn gần hơn được không ạ?',
          focus: { target: [A + 1.55, 0.74, -0.4], yaw: 0, pitch: 4, dist: 2.7, fov: 41, up: 0.05 },
          do: [['walk', 'com', [A + 1.0, 0.25], [A + 1.2, 3], 1.5], ['walk', 'cunkl', [A + 2.3, 0.4], [A + 1.8, 3], 1.4], ['delay', 900, ['pose', 'com', 'cheer', [A + 1.3, 3], true]], ['delay', 2400, ['pose', 'ngoaisen', 'wave', [A + 1.6, 3]]]] },
      ] },
    { id: 's2', title: 'Trên cầu tre giữa ao', zone: 'b', light: 'day',
      camera: { target: [B + 0.1, 1.12, -0.6], yaw: 0, pitch: 7, dist: 6.2, fov: 41 }, close: { target: [B - 0.2, 0.92, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { ngoaisen: { x: B - 2.5, z: 0.2, yaw: 28 }, cunkl: { x: B - 1.85, z: 0.4, yaw: 26 }, vet: { x: B - 1.18, z: 0.4, yaw: 20 }, com: { x: B + 0.85, z: 0.15, yaw: -22 }, doozie: { x: B + 1.6, z: 0.3, yaw: -28 } },
      setup: [['bob', 'lq/l1', [0, 0.02, 0], 0.9], ['bob', 'lq/l2', [0.01, 0.025, 0], 0.7, 0.3], ['bob', 'lq/l3', [0, 0.02, 0], 1.1, 0.6], ['bob', 'lq/l4', [0.01, 0.02, 0], 0.8, 0.1], ['bob', 'lq/l5', [0, 0.025, 0], 0.6, 0.8], ['flap', 'chuonb/b1', 'z', 2.5, 0.35], ['flap', 'chuonb/dau', 'x', 7, 0.22]],
      beats: [
        { voice: 'ngoaisen', speaker: 'Ông Ngoại Sen', text: 'Đậu trên đầu cọc là chuồn chuồn ớt đấy, con đực đỏ từ đầu tới đuôi. Mình đứng sau tay vịn, nói khẽ, không bắt, không cầm cánh nhé.',
          do: [['pose', 'ngoaisen', 'wave', [B - 2.3, 3], true], ['delay', 1800, ['pose', 'ngoaisen', 'pointAt', [B - 2.1, 1.6], true]], ['delay', 1500, ['pose', 'com', 'gasp', [B + 0.7, 2]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Bạn ấy bay một vòng rồi lại về đúng đầu cọc! Tình cờ thôi hay sao nhỉ? Mỗi lần bạn ấy đậu, bé chạm một cọc để đếm nhé!',
          focus: COC,
          interactive: { type: 'tap', seq: true, settleMs: 900, hint: '🎋 Bạn ấy đậu thì chạm cọc đếm', focus: COC, targets: [dem(1, true), dem(2, true), dem(3, false)], doneText: '🎋 Ba lần đậu, vẫn một đầu cọc!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Chỗ ấy để canh vùng của mình đó! Nhưng cánh rung tít như khói, tớ nhìn không kịp. Bé kéo thanh quay chậm giúp tớ nhé!',
          focus: COC, do: [...bay('chuonb'), ['path', 'chuonb', [D0, [B - 0.4, 1.05, -1.15], LO], 900, { face: false }], ['sfx', 'buzz', 0.4], ['delay', 950, ['bob', 'chuonb', [0, 0.012, 0], 0.5]]],
          interactive: { type: 'slider', hint: '🐢 Kéo cho cánh vỗ chậm lại', from: '⚡', to: '🐢', focus: { ...COC, target: [B - 0.12, 1.17, -0.88], dist: 1.45 }, drive: [['tempo', '', 0.05, 1]], steps: [{ at: 0.5, hint: '👀 Bắt đầu thấy từng cánh rồi' }], doneText: '👀 Hai cánh trước, hai cánh sau!' } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Cánh trước nhấc lên thì cánh sau hạ xuống. Hai đôi vỗ lệch nhau, thế mà bạn ấy đứng yên được giữa trời!',
          focus: { target: [B - 0.55, 0.76, -0.4], yaw: 0, pitch: 4, dist: 2.7, fov: 41, up: 0.06 },
          do: [['tempo', 0.05, 0], ['walk', 'cunkl', [B - 1.25, 0.35], [B - 0.8, 3], 1.8], ['walk', 'vet', [B - 2.1, 0.45], [B - 1.4, 3], 1.4], ['delay', 1500, ['pose', 'cunkl', 'pointAt', [B - 0.7, 1.8], true]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Lạ chưa! Tớ vẫy sau lưng thì bạn ấy chẳng thấy. Vừa bước sang bên, vút, bay mất! Mắt to thế, nhìn gần khắp vòng, chỉ trừ sau lưng thôi.',
          focus: { target: [B - 0.75, 0.74, -0.4], yaw: 0, pitch: 4, dist: 2.75, fov: 41, up: 0.06 },
          do: [['tempo', 1, 0], ['bob', 'chuonb'], ['path', 'chuonb', [LO, [B - 0.45, 1.02, -1.2], D0], 700, { face: false }], ...dau('chuonb').map((c) => ['delay', 700, c]), ['walk', 'cunkl', [B + 0.35, 0.45], [B - 0.2, 3], 2.0], ['walk', 'vet', [B - 1.75, 0.35], [B - 1.2, 2], 1.3], ['delay', 900, ['pose', 'vet', 'wave', [B - 1.3, 2.4], true]], ['delay', 3600, ['walk', 'vet', [B - 0.55, 0.4], [B - 0.4, 3], 1.9]], ...bay('chuonb').map((c) => ['delay', 4500, c]), ['delay', 4500, ['sfx', 'whoosh', 0.6]], ['delay', 4500, ['path', 'chuonb', [D0, [B - 0.1, 1.2, -1.5], [B + 1.4, 2.0, -2.6], [B + 3.4, 3.2, -4.4]], 1500, { face: false }]], ['delay', 6000, ['hide', 'chuonb']], ['delay', 5200, ['pose', 'vet', 'gasp', [B - 0.4, 3], true]]] },
        { voice: 'ngoaisen', speaker: 'Ông Ngoại Sen', text: 'Nhìn qua ô kính này nè: chuồn chuồn con sống dưới nước, ăn cả lăng quăng. Bé kéo cho bạn nhỏ lớn lên rồi leo cọng sen nhé!',
          focus: KINH, do: [['hide', 'chuonb'], ['walk', 'ngoaisen', [B + 0.95, 0.85], [B + 1.9, 0], 1.6], ['sfx', 'bubble', 0.5], ['emit', 'bubbles', [B + 2.4, 0.2, -0.75], { ms: 4000, rate: 3, area: [0.3, 0.05, 0.05] }]],
          interactive: { type: 'slider', hint: '🌱 Kéo cho bạn nhỏ leo lên', from: '💧', to: '🌤️', focus: KINH, drive: [['path', 'aut', [[B + 2.20, 0.165, -0.72], [B + 2.42, 0.165, -0.74], [B + 2.66, 0.17, -0.82], [B + 2.795, 0.29, -0.88], [B + 2.812, 0.48, -0.88], [B + 2.812, 0.72, -0.88], [B + 2.812, 0.93, -0.88]], null, { pitch: 1 }]], steps: [{ at: 0.3, hint: '🍽️ Ăn lăng quăng no rồi leo', do: [['hide', 'lq/l4'], ['hide', 'lq/l1'], ['sfx', 'pop', 0.5]] }, { at: 0.7, hint: '🌤️ Ra khỏi nước rồi!', do: [['sfx', 'splash', 0.3], ['emit', 'drops', [B + 2.78, 0.80, -0.8], { n: 6 }]] }], goal: 0.96, doneText: '✨ Lột vỏ! Vài giờ nữa mới bay',
            onDone: [['focus', { ...KINH, target: [B + 2.80, 1.0, -0.85], pitch: 5, dist: 1.35, up: 0.02 }], ['hide', 'aut'], ['show', 'vo'], ['show', 'moi'], ['size', 'moi', 1, 800, 0.5], ['size', 'moi/tA', 1, 1500, 0.12], ['size', 'moi/tB', 1, 1500, 0.12], ['size', 'moi/sA', 1, 1500, 0.12], ['size', 'moi/sB', 1, 1500, 0.12], ['sfx', 'ding', 0.6], ['fx', { at: 'cong', d: [0, 1.0, 0.2] }]] } },
      ] },
    { id: 's3', title: 'Bốn cần lái', zone: 'c', light: 'golden',
      camera: { target: [C + 0.0, 1.22, -0.6], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.15, z: 0.1, yaw: 15 }, doozie: { x: C - 1.45, z: 0.45, yaw: 15 }, com: { x: C + 1.4, z: 0.35, yaw: -20 }, ngoaisen: { x: C + 2.25, z: -0.2, yaw: -25 }, cunkl: { x: C + 2.95, z: 0.4, yaw: -30 } },
      setup: [['flap', 'to/b1', 'z', 3, 0.35], ['flap', 'to/dau', 'x', 6, 0.25]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Khoan, tớ có câu hỏi! Nếu là máy bay thật, cần lái nằm ở đâu? Ống Nhòm Soi Kỹ ơi, cho bạn đỏ to lên, to bằng chiếc xuồng!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.7, 2]], ['delay', 1800, ['loa', 2400, [C - 1.3, 3]]], ['delay', 3000, ['size', 'to', 1, 1500, 0.05]], ['delay', 2950, ['sfx', 'whoosh']], ['delay', 3600, ['show', 'bang']], ['delay', 3600, ['size', 'bang', 1, 700, 0.05]], ['delay', 4300, ['fx', { at: 'be2', d: [0, 1.2, 0.4] }]], ['delay', 4400, ['pose', 'doozie', 'gasp', [C - 0.9, 2]]], ['delay', 4500, ['pose', 'com', 'gasp', [C + 0.9, 2]]]] },
        { voice: 'ngoaisen', speaker: 'Ông Ngoại Sen', text: 'Cần lái ở trong ngực: mỗi cánh có cơ riêng của nó. Ông làm bốn cần gạt cùng màu cho dễ hiểu. Bé chạm từng cần xem cánh nào vỗ!',
          focus: TO, do: [['size', 'to', 1, 0], ['show', 'bang'], ['size', 'bang', 1, 0]],
          interactive: { type: 'tap', hint: '🕹️ Chạm từng cần gạt màu', focus: TO, settleMs: 1800, targets: [can('tA'), can('tB'), can('sA'), can('sB')], doneText: '🕹️ Cần nào, cánh ấy!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Bên này quạt hẹp, bên kia quạt rộng, thế là bạn ấy rẽ! Giống hệt lúc tớ chèo xuồng: chèo mạnh một bên là xuồng quay.',
          focus: { ...TO, target: [C + 0.25, 1.06, -1.2], dist: 4.5 }, do: [...tatCo, ['hide', 'bang'], ['tempo', 0.16, 0], ...re('to'), ['walk', 'com', [C + 1.55, 0.05], [C + 1.0, 3], 1.4], ['delay', 1100, ['pose', 'com', 'pointAt', [C + 0.8, 1.6], true]], ['delay', 700, ['turn', 'to', [0, -34, 0], 3200]], ['delay', 4400, ['turn', 'to', [0, 0, 0], 2400, [0, -34, 0]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Muốn vọt đi thì bốn cánh quạt gần như cùng một nhịp cho thật khỏe. Bé vuốt lên, vuốt xuống, giúp bạn ấy cất cánh nào!',
          focus: TO, do: [...tatCo, ['hide', 'bang'], ['turn', 'to', [0, 0, 0], 0], ['tempo', 0.16, 0], ...nghi('to')],
          interactive: { type: 'swipe', hint: '🚀 Vuốt lên xuống để cất cánh', at: { at: 'be2', d: [0.1, 1.1, 0.3] }, size: 230, need: 1500, helpMs: 4200, focus: { ...TO, target: [C + 0.05, 1.32, -1.55], dist: 4.4 }, drive: [['move', 'to', [0, 0.34, 0], [0, 0, 0]]], during: [['sfx', 'whoosh', 0.3], ['emit', 'dust', { at: 'be2', d: [0, 0.12, 0.6] }, { n: 5 }]], duringMs: 800, steps: [{ at: 0.02, do: [['turn', 'to/chan', [0, 0, 62], 500], ...vo('to', 36, 36, 0.04, 6)] }, { at: 0.55, hint: '💪 Cả bốn cánh cùng nhịp' }], doneText: '🚀 Bốn cánh cùng nhịp, bay lên!' } },
        { voice: 'ngoaisen', speaker: 'Ông Ngoại Sen', text: 'Bay lùi còn tài hơn: bạn ấy dựng đứng người lên trước, rồi mới quạt cho mình lùi lại. Bé kéo thanh thật từ từ nhé!',
          focus: { ...TO, target: [C - 0.1, 1.32, -1.55], dist: 4.4 }, do: [['move', 'to', [0, 0.34, 0], 0], ['turn', 'to/chan', [0, 0, 62], 0], ['tempo', 0.16, 0], ...vo('to', 34, 34, 0.25, 6)],
          interactive: { type: 'slider', hint: '↩️ Kéo để dựng người rồi lùi', from: '🧍', to: '↩️', focus: { ...TO, target: [C - 0.1, 1.32, -1.55], dist: 4.4 }, drive: [['turn', 'to/than', [0, 0, 62]], ['path', 'to', [[PTO[0], PTO[1] + 0.34, PTO[2]], [PTO[0], PTO[1] + 0.36, PTO[2]], [PTO[0] - 0.05, PTO[1] + 0.36, PTO[2]], [PTO[0] - 0.32, PTO[1] + 0.34, PTO[2]], [PTO[0] - 0.72, PTO[1] + 0.32, PTO[2]]], null, { face: false }]], steps: [{ at: 0.45, hint: '👍 Dựng người rồi, lùi thôi', do: [['sfx', 'wind', 0.6]] }], doneText: '↩️ Lùi mà không cần quay đầu!' } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Vậy là chẳng ai nấp bụi chuối hết! Người lái chính là bạn ấy. Đính chính, đính chính! Về sửa bản tin thôi, tin này hay hơn nhiều!',
          focus: { target: [C - 0.55, 1.12, -0.7], yaw: 0, pitch: 6, dist: 4.5, fov: 41, up: 0.05 },
          do: [['hide', 'bang'], ['path', 'to', [[PTO[0] - 0.72, PTO[1] + 0.32, PTO[2]], [PTO[0] - 0.2, PTO[1] + 0.2, PTO[2]], PTO], 1800, { face: false }], ['turn', 'to/chan', [0, 0, 62], 0], ['turn', 'to/than', [0, 0, 0], 1400, [0, 0, 62]], ['tempo', 0.3, 0], ...vo('to', 30, 30, 0.5, 5), ['walk', 'vet', [C - 1.95, 0.45], [C - 1.7, 4], 1.5], ['walk', 'doozie', [C - 1.1, 0.4], [C - 1.2, 3], 1.4], ['delay', 700, ['xu', 1200]], ['delay', 3300, ['loa', 2400, [C - 1.7, 4]]], ['delay', 3600, ['pose', 'cunkl', 'clap', [C + 2.4, 3]]], ['delay', 3800, ['pose', 'doozie', 'clap', [C - 1.1, 3]]]] },
      ] },
    { id: 's4', title: 'Giữ ao, úp đồ đọng nước', zone: 'a', light: 'day',
      camera: { target: [A + 1.35, 1.10, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A + 1.6, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.95, z: 0.15, yaw: 10 }, com: { x: A + 2.0, z: 0.3, yaw: 12 }, cunkl: { x: A + 1.15, z: 0.35, yaw: 20 }, doozie: { x: A + 0.3, z: 0.1, yaw: 22 }, ngoaisen: { x: A - 0.75, z: -0.05, yaw: 15 } },
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Bốn cánh này đâu cần ăng-ten! Bé lau giúp tớ chiếc điều khiển vẽ nhầm trên bảng, lau cho sạch bong nhé!',
          do: [['pose', 'vet', 'pointAt', [A + 3.7, 0.9], true], ['delay', 1200, ['pose', 'com', 'cheer', [A + 2.2, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Bảng sạch, tin đúng lên rồi!', onDone: [['pose', 'vet', 'cheer', [A + 3.0, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít còn một khúc chưa đúng. Bé chạm vào đó, rồi chọn điều mình vừa thử trên bốn cần gạt nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A + 2.3, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Chuồn chuồn bay', 'nhờ bốn cánh', 'điều khiển từ xa'], wrongPart: 2, options: ['có chong chóng', 'lái riêng từng cánh'], answer: 1, wrong: '🤔 Nhớ lại lúc gạt từng cần nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'ngoaisen', speaker: 'Ông Ngoại Sen', text: 'Muỗi hay đẻ trứng vào đồ bỏ không đọng nước. Mỗi tuần mười phút, cùng người lớn úp hết lại. Bé kéo ba món này lên kệ giúp ông!',
          focus: KE, do: [['walk', 'ngoaisen', [A - 0.55, 0.1], [A - 0.8, 3], 1.2], ['walk', 'doozie', [A + 0.45, 0.2], [A - 0.2, 3], 1.2]],
          interactive: { type: 'drag', hint: '🪣 Kéo từng món lên kệ mà úp', focus: KE, items: [up('lon', 'ke0', 0.16), up('chau', 'ke1', 0.09), up('gao', 'ke2', 0.108)], doneText: '🦟 Hết chỗ cho muỗi đẻ trứng!' } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Thế còn ao sen? Dưới ấy có chuồn chuồn con đang ăn lăng quăng đó. Đố bé, mình làm gì với cái ao?',
          focus: { target: [A + 0.75, 0.86, -0.4], yaw: 0, pitch: 5, dist: 3.7, fov: 41, up: 0.05 },
          do: [...[['lon', 'ke0', 0.16], ['chau', 'ke1', 0.09], ['gao', 'ke2', 0.108]].flatMap(([p, k, h]) => [['put', p, { at: k, d: [0, h, 0] }, [180, 0, 0], 0], ['hide', `${p}/nuoc`]]), ['walk', 'cunkl', [A + 1.1, 0.5], [A + 1.0, 4], 1.4], ['walk', 'doozie', [A + 0.15, 0.25], [A + 0.5, 3], 1.2], ['delay', 900, ['pose', 'cunkl', 'wave', [A + 1.0, 4], true]]],
          interactive: { type: 'pick', hint: '🌸 Ao sen thì làm sao?', options: ['Giữ ao, giữ cả cây sen', 'Tát cạn, vớt hết cây'], answer: 0, wrong: '🤔 Thế thì chuồn chuồn con ở đâu? Chọn lại nhé!', doneText: '🌸 Ao còn, chuồn chuồn còn!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.0, 4]], ['pose', 'doozie', 'cheer', [A + 0.4, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Thẻ Siêu Lạ số hai mươi ba vừa đậu xuống mái hiên. Bé giải hai câu đố để đón thẻ nhé!',
          do: [['pose', 'com', 'cheer', [A + 1.9, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Bốn cánh chuồn chuồn vỗ thế nào?', options: ['Quay tròn như quạt máy', 'Chỉ hai cánh vỗ được', 'Mỗi cánh điều khiển riêng'], answer: 2, praise: 'Đúng rồi! Mỗi cánh có cơ riêng.', hint: 'Nhớ bốn cần gạt bốn màu nhé!' },
            { q: 'Nước ở đâu nên đổ đi để bớt muỗi?', options: ['Trong lon, chậu bỏ không', 'Trong ao sen có chuồn chuồn', 'Trong ly nước đang uống'], answer: 0, praise: 'Chính xác! Ao sen thì mình giữ lại.', hint: 'Nhớ ba món mình vừa úp lên kệ nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Có thẻ rồi! Ủa, tin từ Mê-hi-cô: dưới kênh có bạn đeo cổ áo lông vũ màu hồng, lại cười tủm tỉm suốt ngày. Lên xe mau!',
          focus: { target: [A + 0.75, 0.74, -0.3], yaw: 0, pitch: 4, dist: 2.9, fov: 41, up: 0.05 },
          do: [['walk', 'vet', [A + 0.6, 0.6], [A + 0.7, 4], 2.4], ['walk', 'cunkl', [A + 1.45, 0.5], [A + 1.2, 4], 1.4], ['walk', 'doozie', [A - 0.25, 0.3], [A + 0.2, 3], 1.4], ['delay', 1700, ['loa', 3000, [A + 0.7, 4]]], ['delay', 3800, ['pose', 'doozie', 'gasp', [A + 0.1, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-2.6, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
