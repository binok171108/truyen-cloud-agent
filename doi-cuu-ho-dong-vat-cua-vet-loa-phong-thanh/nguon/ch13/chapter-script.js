// Chương 13 · Koala (ngủ và nghỉ gần hai mươi tiếng vì lá bạch đàn cho ít sức). Nguồn: facts/ch13.md
// Ba khu trên một lối đi: a Trạm Bạch Đàn, võng, koala ngủ trong chạc cây (x -12,5) · b cầu treo qua khe suối ngang tầm tán lá (x 0) · c sàn gỗ, hàng ván ngày sang đêm (x 12,5)
const A = -12.5, B = 0, C = 12.5;
const BANG = { target: [A - 3.25, 0.74, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const NGU = { target: [A + 1.50, 1.62, -1.95], yaw: 0, pitch: 3, dist: 2.9, fov: 40, up: 0.05 };
const MAT = { target: [B + 0.62, 1.72, -2.0], yaw: 0, pitch: 3, dist: 2.35, fov: 40, up: 0.05 };
const CANH = { target: [B - 0.05, 1.27, -1.4], yaw: 0, pitch: 2, dist: 4.1, fov: 41, up: 0.03 };
const LA = { target: [B + 1.02, 1.86, -1.95], yaw: 0, pitch: 2, dist: 2.75, fov: 40, up: 0.03 };
const TO = { target: [C + 0.0, 1.20, -1.95], yaw: 0, pitch: 5, dist: 4.5, fov: 41, up: 0.02 };
const GIOF = { target: [C + 0.14, 1.14, -2.1], yaw: 0, pitch: 3, dist: 3.6, fov: 41, up: 0.03 };
const BUNG = { target: [C - 0.95, 1.26, -1.8], yaw: 0, pitch: 3, dist: 2.5, fov: 40, up: 0.03 };
// ── dáng koala: mí khép là ngủ (gốc), .001 là mở; đầu quay về phía bé
const mat = (k, m, ms = 0) => ['miA', 'miB'].map((j) => ['size', `${k}/${j}`, m === 'mo' ? 0.001 : m === 'he' ? [1, 0.5, 1] : 1, ms]);
const DAU = { ngu: [8, -46, -10], ngu2: [16, -54, -14], nghi: [2, -52, -4], thuc: [0, -56, 5] };
const gd = (d) => (Array.isArray(d) ? d : DAU[d]);
const dau = (k, d, ms = 0, tu = null) => ['turn', `${k}/dau`, gd(d), ms, ...(tu ? [gd(tu)] : [])];   // tu = dáng trước đó
const tho = (k) => [['bob', `${k}/than`, [0, 0.0016, 0], 0.26], ['flap', `${k}/taiA`, 'z', 4, 0.3], ['flap', `${k}/taiB`, 'z', 4, 0.3, 0.3]];
const vayTai = (k) => [['flap', `${k}/taiA`, 'z', 13, 2.2], ['delay', 900, ['flap', `${k}/taiA`, 'z', 4, 0.3]]];
const chop = (k, t) => [['delay', t, ...[['size', `${k}/miA`, 1, 90]]], ['delay', t, ['size', `${k}/miB`, 1, 90]], ['delay', t + 230, ['size', `${k}/miA`, 0.001, 120]], ['delay', t + 230, ['size', `${k}/miB`, 0.001, 120]]];
const khoKho = (k) => ['emit', 'zzz', { at: `${k}/dau`, d: [0.18, 0.42, 0.25] }, { loop: true, rate: 0.7 }];
// ── ba chùm lá trước mặt koala
const LP = [B + 1.58, 2.44, -1.70], LS = 1.3, MUI = [B + 0.70, 1.67, -1.54];   // chỗ treo cành · trước mũi koala
const LO = [[-0.42, -0.02, 0.02], [0, 0, 0.03], [0.42, -0.02, 0.02]];
const toiMui = (i, dy = 0.16) => MUI.map((v, a) => (v + (a === 1 ? dy : 0) - LP[a]) / LS - LO[i][a]);
// ── đồng hồ 24 giờ: từng khúc màu hiện ra khi kim đi qua
const CUNG = [['an1', 1.2], ['ngu1', 4.6], ['an2', 6.1], ['nghi1', 7.5], ['ngu2', 12.9], ['nghi2', 13.9], ['ngu3', 17], ['nghi3', 18], ['an3', 20], ['nghi4', 21.4], ['ngu4', 23.6]];
const TH = ['ngu', 'nghi', 'an'];
const tatGio = [...CUNG.map(([k]) => ['size', `dongho/${k}`, 0.001, 0]), ['size', 'dongho/leo', 0.001, 0], ['size', 'dongho/moc', 0.001, 0], ...TH.map((k) => ['size', `dongho/t_${k}`, [0.001, 1, 1], 0])];
const batGio = [...CUNG.map(([k]) => ['size', `dongho/${k}`, 1, 0]), ['size', 'dongho/leo', 1, 0]];
const batThanh = TH.map((k) => ['size', `dongho/t_${k}`, 1, 0]);
// ── koala khổng lồ và cửa sổ trên bụng: đổi điểm trong mô hình (u sang phải, w lên trên) ra tọa độ thật
const S = 5, KC = [C - 1.10, 0.47, -2.06], YAW = -82, cy = Math.cos(YAW / 57.2958), sy = Math.sin(YAW / 57.2958);
const N1 = 0.012, KB = [KC[0] + S * N1 * cy, KC[1], KC[2] - S * N1 * sy];   // cửa sổ nhô ra trước lớp lông ngực
const G = (u, w, x = 0.0725 + N1) => [KC[0] + S * (x * cy - u * sy), KC[1] + S * (0.094 + w), KC[2] + S * (-x * sy - u * cy)];
const XO = (t) => { const r = 0.0285 - 0.0215 * t ** 0.9, a = (142 - 470 * t) / 57.2958; return [r * Math.cos(a), -0.022 + r * Math.sin(a)]; };
const RUOT = [[0.001, 0.056], [0.012, 0.043], [0.023, 0.031], [0.004, 0.021], [-0.005, 0.041], [-0.0145, 0.040], [-0.015, 0.019], [-0.0245, 0.031], [-0.0325, 0.022], [-0.0235, -0.003]];
const TUI = [0.06, 0.14, 0.22, 0.30, 0.38, 0.46, 0.54, 0.62, 0.70, 0.78, 0.84, 0.78, 0.66, 0.50, 0.34, 0.18, 0.05].map(XO);   // đi vào túi ruột rồi quay ra: nhiều điểm sát nhau nên rất chậm
const RA = [[-0.036, -0.004], [-0.0400, -0.022], [-0.031, -0.043], [-0.019, -0.0575]];
const DUONG = [...RUOT, ...TUI, ...RA].map(([u, w], i) => G(u, w, (i >= 10 && i < 27 ? 0.0745 : 0.0725) + N1));
export const CHAPTER_SCRIPT = {
  n: 13, id: 'dongvatla-ch13', v: 1, icon: '🐨', title: 'Koala ngủ nghỉ gần hai mươi tiếng', glassYaw: 10,
  lesson: 'Koala không lười. Lá bạch đàn cho ít sức và khó tiêu, nên bạn ấy ngủ và nghỉ nhiều để dành sức.',
  cast: [['bachdan', 'Cô Bạch Đàn', 1.14]],
  props: {
    koala: { zone: 'a', at: 'ka', rot: [0, -30, 0], scale: 2.5 },
    koalab: { zone: 'b', model: 'koala', at: 'kb', rot: [0, -28, 0], scale: 2.75 },
    sotay: { zone: 'b', at: [B - 0.92, 0.04, -0.46], rot: [0, 6, 0], scale: 2.9 },
    canhla: { zone: 'b', at: LP, scale: LS },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    bigkoala: { zone: 'c', model: 'koala', at: KC, rot: [0, YAW, 0], scale: S, hidden: true },
    bung: { zone: 'c', at: KB, rot: [0, YAW, 0], scale: S, hidden: true },
    vien: { zone: 'c', at: DUONG[0], rot: [0, 8, 0], scale: S * 1.15, hidden: true },
    con: { zone: 'c', model: 'koala', at: [KC[0] - 0.50, KC[1] + 0.34, KC[2] - 0.29], rot: [0, -30, 0], scale: 2.1, hidden: true },
    dongho: { zone: 'c', at: [C + 1.02, 0.13, -2.15], scale: 4.7, hidden: true },
  },
  flocks: [{ model: 'chim', at: [A + 1, 4.8, -14], r: [9, 0.6, 2], n: 6, v: 0.7, s: 1.5, kind: 'fly' }, { model: 'chim', at: [B + 1, 5.0, -14], r: [9, 0.5, 2], n: 6, v: 0.6, s: 1.5, kind: 'fly', ph: 2 }],
  dress: [],
  butterflies: [['Vang', A - 2.2, 0.95, -0.4, 0.55, 0.8], ['Xanh', B + 3.4, 1.0, -1.2, 0.55, 0.8], ['Hong', C + 3.2, 0.95, -0.9, 0.55, 0.8]],
  scenes: [
    { id: 's1', title: 'Cục bông xám trên chạc cây', zone: 'a', light: 'day',
      camera: { target: [A + 0.35, 1.20, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.1, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { bachdan: { x: A - 0.95, z: -0.75, yaw: 15 }, vet: { x: A + 2.65, z: 0.2, yaw: -20 }, com: { x: A + 0.2, z: 0.05, yaw: -10 }, doozie: { x: A + 1.0, z: 0.25, yaw: -14 }, cunkl: { x: A + 1.85, z: 0.35, yaw: -20 } },
      setup: [...tho('koala'), dau('koala', 'ngu'), khoKho('koala')],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Giữa trưa nắng, Xe Tin Nóng dừng trong khu rừng bạch đàn miền đông nước Úc. Cô Bạch Đàn, bác sĩ thú y của trạm, vẫy tay chào.',
          do: [['pose', 'bachdan', 'wave', [A - 0.6, 3]], ['delay', 1300, ['pose', 'com', 'wave', [A, 2]]], ['delay', 1900, ['pose', 'doozie', 'wave', [A + 0.6, 2]]], ['delay', 2500, ['bay', 1300]]] },
        { voice: 'bachdan', speaker: 'Cô Bạch Đàn', text: 'Suỵt! Cục bông xám trên chạc cây kia là bạn koala. Bạn ấy đang ngủ, mình đứng ngoài dây và nói khẽ nhé.',
          focus: { ...NGU, target: [A + 0.45, 1.08, -1.0], dist: 5.0 },
          do: [['walk', 'bachdan', [A + 0.15, -0.9], [A + 0.6, 2], 1.3, 'pointAt'], ['walk', 'com', [A - 0.75, 0.2], [A + 0.3, 2], 1.4], ['walk', 'doozie', [A + 2.35, -0.05], [A + 1.8, 2], 1.4], ['walk', 'cunkl', [A - 1.4, 0.35], [A, 2], 2.8], ['walk', 'vet', [A - 2.2, 0.35], [A - 1.6, 2], 3.8], ...vayTai('koala')] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ôi, hai cái tai xù như hai cục bông! Ngồi kẹp trong chạc cây mà ngủ ngon lành, chẳng rớt xuống chút nào!',
          focus: NGU, do: [['delay', 600, ['sfx', 'snore', 0.35]], ['delay', 1500, dau('koala', 'ngu2', 1200, 'ngu')], ['delay', 3300, dau('koala', 'ngu', 1200, 'ngu2')], ['delay', 2400, ['flap', 'koala/taiB', 'z', 12, 2.2]], ['delay', 3300, ['flap', 'koala/taiB', 'z', 4, 0.3]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Trưa rồi mà gấu koala vẫn còn ngủ khò! Bạn ấy đúng là lười nhất khu rừng này!',
          focus: BANG,
          do: [['walk', 'vet', [A - 2.75, 0.05], [A - 3.0, 3], 3.2], ['walk', 'bachdan', [A - 1.95, -0.80], [A - 2.6, 2], 1.7], ['walk', 'cunkl', [A - 1.15, 0.4], [A - 2.3, 3], 1.8], ['delay', 1900, ['pose', 'vet', 'pointAt', [A - 3.6, 0.9], true]], ['delay', 2100, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A - 2.8, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Cậu mới ghé nhìn có một lần, lại đúng giữa trưa. Nhìn một lần như thế đã đủ chưa nhỉ?',
          do: [['walk', 'cunkl', [A - 1.85, 0.45], [A - 2.0, 4], 1.6], ['walk', 'vet', [A - 2.7, 0.42], [A - 2.4, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'pointAt', [A - 2.4, 2.2], true]], ['delay', 2400, ['xu', 1700]], ['delay', 2500, ['sfx', 'oops']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Hay mình canh từ sáng tới tối, chốc chốc lại ghi vào sổ một lần? Cô ơi, cho tụi cháu lên cầu treo với ạ!',
          do: [['walk', 'com', [A - 0.55, 0.35], [A - 0.4, 3], 1.4], ['walk', 'doozie', [A + 0.25, 0.25], [A - 0.1, 3], 1.6], ['delay', 900, ['pose', 'com', 'cheer', [A - 0.4, 3], true]], ['walk', 'bachdan', [A - 1.15, -0.72], [A - 0.8, 3], 1.2], ['delay', 2200, ['pose', 'bachdan', 'wave', [A - 0.8, 3]]]] },
      ] },
    { id: 's2', title: 'Một ngày trên cầu treo', zone: 'b', light: 'morning',
      camera: { target: [B + 0.1, 1.28, -0.5], yaw: 0, pitch: 5, dist: 6.1, fov: 41 }, close: { target: [B + 0.1, 0.92, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { bachdan: { x: B - 2.2, z: 0.0, yaw: 25 }, vet: { x: B - 1.55, z: 0.5, yaw: 18 }, com: { x: B + 0.95, z: 0.15, yaw: -18 }, cunkl: { x: B + 1.7, z: 0.4, yaw: -22 }, doozie: { x: B + 2.45, z: 0.15, yaw: -28 } },
      setup: [...tho('koalab'), dau('koalab', 'ngu'), khoKho('koalab'), ...[1, 2, 3, 4].map((i) => ['size', `sotay/d${i}`, 0.001, 0]), ['flap', 'canhla/la1', 'z', 3, 0.4], ['flap', 'canhla/la2', 'z', 3, 0.4, 0.3], ['flap', 'canhla/la3', 'z', 3, 0.4, 0.6], ['emit', 'motes', [B, 1.6, -2.5], { loop: true, rate: 4, area: [3, 0.9, 0.8] }]],
      beats: [
        { voice: 'bachdan', speaker: 'Cô Bạch Đàn', text: 'Cầu treo cao ngang tán lá, các cháu nhớ vịn dây. Mình chỉ đứng ngắm, không gọi và cũng không chạm vào bạn ấy nhé.',
          do: [['pose', 'bachdan', 'wave', [B - 1.8, 3], true], ['delay', 1800, ['pose', 'bachdan', 'pointAt', [B - 1.2, 1.6], true]], ['delay', 1400, ['pose', 'com', 'gasp', [B + 0.7, 2]]], ['delay', 2400, ['pose', 'doozie', 'cheer', [B + 1.9, 2]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Bạn ấy ở ngay trước mặt mình! Mũi đen to như cái thìa, tai khẽ động mà mắt vẫn nhắm tịt.',
          focus: MAT, do: [...vayTai('koalab'), ['delay', 1900, dau('koalab', 'ngu2', 1300, 'ngu')], ['delay', 3900, dau('koalab', 'ngu', 1300, 'ngu2')], ['delay', 2600, ['sfx', 'snore', 0.25]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Bốn lần nhìn, bốn lần ghi sổ, gâu! Bé kéo Mặt Trời đi từ sáng tới chập tối xem koala làm gì nhé!',
          focus: CANH, do: [['walk', 'bachdan', [B - 2.95, 0.0], [B - 1.8, 2], 1.2], ['walk', 'vet', [B - 2.3, 0.4], [B - 1.2, 2], 1.3], ['walk', 'doozie', [B + 3.7, 0.15], [B + 2, 2], 1.4], ['walk', 'cunkl', [B + 3.05, 0.4], [B + 1.6, 2], 1.4], ['walk', 'com', [B + 2.4, 0.15], [B + 1.0, 2], 1.4]],
          interactive: { type: 'slider', hint: '☀️ Kéo cho một ngày trôi qua', from: '🌅', to: '🌙', focus: CANH, drive: [['light', 'dusk', 'morning']], goal: 0.96,
            steps: [{ at: 0.1, hint: '😴 Sáng: bạn ấy đang ngủ', do: [['size', 'sotay/d1', 1, 260, 0.1], ['sfx', 'ding', 0.5], dau('koalab', 'ngu2', 900, 'ngu')] }, { at: 0.38, hint: '😴 Trưa: vẫn đang ngủ', do: [['size', 'sotay/d2', 1, 260, 0.1], ['sfx', 'ding', 0.5], dau('koalab', 'ngu', 900, 'ngu2')] }, { at: 0.66, hint: '😌 Chiều: ngồi nghỉ, mắt lim dim', do: [['size', 'sotay/d3', 1, 260, 0.1], ['sfx', 'ding', 0.5], ['stop', 'zzz'], dau('koalab', 'nghi', 900, 'ngu'), ...mat('koalab', 'he', 500)] }, { at: 0.92, do: [['size', 'sotay/d4', 1, 260, 0.1], ['sfx', 'ding', 0.5], dau('koalab', 'thuc', 900, 'nghi'), ...['miA', 'miB'].map((j) => ['size', `koalab/${j}`, 0.001, 350, [1, 0.5, 1]])] }],
            doneText: '🌿 Chập tối: dậy đi ăn!', onDone: [['stop', 'zzz'], ...[1, 2, 3, 4].map((i) => ['size', `sotay/d${i}`, 1, 0]), ['light', 'dusk', 0], dau('koalab', 'thuc'), ...mat('koalab', 'mo'), ['fx', 'sotay/d4'], ...chop('koalab', 1200)] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Dậy rồi kìa! Bạn ấy kén ăn lắm, chùm nào cũng ngửi trước đã. Bé chạm từng chùm lá xem bạn ấy chọn chùm nào!',
          focus: LA, do: [['stop', 'zzz'], ['light', 'dusk', 0], ...[1, 2, 3, 4].map((i) => ['size', `sotay/d${i}`, 1, 0]), ...mat('koalab', 'mo'), dau('koalab', 'thuc')],
          interactive: { type: 'tap', hint: '🍃 Chạm từng chùm lá', focus: LA, seq: true, settleMs: 2900, targets: [
            { at: { at: LP, d: [-0.55, -0.18, 0.05] }, size: 64, do: [['flap', 'canhla/la1', 'z', 0, 0.4], ['move', 'canhla/la1', toiMui(0), 600], ['sfx', 'whoosh', 0.25], ['delay', 1100, dau('koalab', [0, -20, 4], 420, 'thuc')], ['delay', 1150, ['move', 'canhla/la1', [0, 0, 0], 600, toiMui(0)]], ['delay', 1900, dau('koalab', 'thuc', 400, [0, -20, 4])]] },
            { at: { at: LP, d: [0, -0.20, 0.05] }, size: 64, do: [['flap', 'canhla/la2', 'z', 0, 0.4], ['move', 'canhla/la2', toiMui(1), 600], ['sfx', 'whoosh', 0.25], ['delay', 1100, dau('koalab', [0, -20, 4], 420, 'thuc')], ['delay', 1150, ['move', 'canhla/la2', [0, 0, 0], 600, toiMui(1)]], ['delay', 1900, dau('koalab', 'thuc', 400, [0, -20, 4])]] },
            { at: { at: LP, d: [0.55, -0.20, 0.05] }, size: 64, do: [['flap', 'canhla/la3', 'z', 0, 0.4], ['move', 'canhla/la3', toiMui(2), 700], ['sfx', 'whoosh', 0.25], ['delay', 900, ['flap', 'koalab/ham', 'z', 7, 2.4]], ['delay', 1100, ['size', 'canhla/la3', 0.5, 1500, 1]], ['delay', 1300, ['sfx', 'pop', 0.3]], ['delay', 2000, ['sfx', 'pop', 0.3]], ['delay', 1500, ['emit', 'leaves', { at: MUI, d: [0, 0, 0.1] }, { n: 4 }]]] }],
            doneText: '😋 Chùm mọng nước, thơm vừa ý!', onDone: [['flap', 'canhla/la3', 'z', 0, 0.4], ['move', 'canhla/la3', toiMui(2), 0], ['size', 'canhla/la3', 0.5, 0], ['flap', 'koalab/ham', 'z', 7, 2.0], ...chop('koalab', 2200)] } },
        { voice: 'bachdan', speaker: 'Cô Bạch Đàn', text: 'Koala sống nhờ lá bạch đàn. Lá này có chất độc với nhiều con vật khác, nhưng gan koala lọc được. Có điều... lá cho ít sức lắm!',
          do: [['flap', 'koalab/ham', 'z', 7, 2.0], ['walk', 'bachdan', [B - 1.9, 0.0], [B - 1.5, 3], 1.2], ['walk', 'vet', [B - 2.75, 0.4], [B - 2.0, 3], 1.4], ['delay', 1100, ['pose', 'bachdan', 'holdShow', [B - 1.5, 3], true]], ['delay', 2600, ['pose', 'com', 'gasp', [B + 0.6, 3]]], ['delay', 3300, ['pose', 'vet', 'gasp', [B - 2.2, 3]]]] },
      ] },
    { id: 's3', title: 'Chiếc đồng hồ và chiếc bụng', zone: 'c', light: 'day',
      camera: { target: [C + 0.0, 1.22, -0.6], yaw: 0, pitch: 5, dist: 6.3, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.3, z: 0.1, yaw: 15 }, doozie: { x: C - 1.5, z: 0.45, yaw: 12 }, com: { x: C + 1.55, z: 0.4, yaw: -18 }, bachdan: { x: C + 2.35, z: 0.0, yaw: -25 }, cunkl: { x: C + 3.05, z: 0.4, yaw: -32 } },
      setup: [...tatGio, ...tho('bigkoala'), ...mat('bigkoala', 'mo'), dau('bigkoala', [0, 0, 0]), ['size', 'bung/xo', 0.001, 0],
        ['turn', 'bigkoala/tayA', [0, -26, 0], 0], ['turn', 'bigkoala/tayB', [0, 26, 0], 0], ['turn', 'bigkoala/duiA', [0, -16, 0], 0], ['turn', 'bigkoala/duiB', [0, 16, 0], 0],
        ['flap', 'bung/vk1', 'x', 16, 0.9], ['flap', 'bung/vk2', 'x', 16, 0.9, 0.35], ['flap', 'bung/vk3', 'x', 16, 0.9, 0.7]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ ơi, vào việc! Quác quác! Koala này, đồng hồ này, to lên, to lên nào!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.9, 2]], ['delay', 900, ['loa', 2400, [C - 1.6, 3]]], ['delay', 2100, ['size', 'bigkoala', 1, 1400, 0.05]], ['delay', 2100, ['sfx', 'whoosh']], ['delay', 2900, ['size', 'dongho', 1, 1100, 0.05]], ['delay', 2900, ['sfx', 'whoosh', 0.6]], ['delay', 3900, ['fx', { at: 'be', d: [0, 1.2, 0.3] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 1.0, 2]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 1.0, 2]]], ...chop('bigkoala', 4400)] },
        { voice: 'bachdan', speaker: 'Cô Bạch Đàn', text: 'Các nhà khoa học đã theo dõi koala suốt ngày đêm. Bé xoay kim đi trọn hai mươi bốn giờ, xem bạn ấy làm những gì nhé!',
          focus: GIOF, do: [['size', 'bigkoala', 1, 0], ['size', 'dongho', 1, 0]],
          interactive: { type: 'spin', hint: '🕛 Xoay ngón tay cho kim chạy', at: { at: 'dongho', d: [0, 1.34, 0.1] }, size: 190, turns: 2.4, focus: GIOF, drive: [['turn', 'dongho/kim', [0, 0, -360], [0, 0, 0]]], during: [['sfx', 'click', 0.25]], duringMs: 700,
            steps: [...CUNG.map(([k, e]) => ({ at: Math.min(0.97, e / 24), do: [['size', `dongho/${k}`, 1, 220, 0.6], ['sfx', k.startsWith('an') ? 'pop' : 'ding', 0.3]], ...(k === 'ngu2' ? { hint: '😴 Tím là ngủ, dài ghê!' } : k === 'an3' ? { hint: '🌿 Xanh lá là đi ăn' } : {}) })), { at: 0.752, do: [['size', 'dongho/leo', 1, 200, 0.6]] }].sort((a, b) => a.at - b.at),
            doneText: '🕛 Trọn một ngày đêm!', onDone: [...batGio, ['fx', { at: 'dongho', d: [0, 1.34, 0.2] }]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Tím là ngủ, khoảng mười bốn tiếng rưỡi. Xanh lam là ngồi nghỉ. Cộng lại gần hai mươi tiếng! Còn leo trèo chỉ có vài phút thôi.',
          focus: GIOF, do: [['size', 'bigkoala', 1, 0], ['size', 'dongho', 1, 0], ...batGio, ['delay', 500, ['size', 'dongho/t_ngu', 1, 1300, [0.001, 1, 1]]], ['delay', 2300, ['size', 'dongho/t_nghi', 1, 800, [0.001, 1, 1]]], ['delay', 3500, ['size', 'dongho/t_an', 1, 800, [0.001, 1, 1]]], ['delay', 500, ['sfx', 'whoosh', 0.3]], ['delay', 4600, ['fx', { at: 'dongho', d: [0, 0.4, 0.2] }]]] },
        { voice: 'bachdan', speaker: 'Cô Bạch Đàn', text: 'Vì sao phải nghỉ nhiều thế? Lá bạch đàn dai mà ít chất. Bé kéo miếng lá qua bụng xem, tới túi ruột là nó đi thật chậm!',
          focus: BUNG, do: [['size', 'bigkoala', 1, 0], ['size', 'dongho', 1, 0], ...batGio, ...batThanh, ['show', 'bung'], ['size', 'bung/oval', 1, 900, 0.05], ['sfx', 'pop', 0.6], ['delay', 800, ['show', 'vien']], ...chop('bigkoala', 2400)],
          interactive: { type: 'slider', hint: '🍃 Kéo miếng lá đi qua bụng', from: '🍃', to: '🐌', focus: BUNG, drive: [['path', 'vien', DUONG, null, { face: false }]], goal: 0.96, steps: [{ at: 0.05, do: [['show', 'vien'], ['sfx', 'sip', 0.4]] }, { at: 0.33, hint: '🐌 Túi ruột đây, chậm hẳn lại', do: [['sfx', 'step', 0.4]] }, { at: 0.62, hint: '🐌 Vẫn còn đi trong túi ruột...' }, { at: 0.88, hint: '👋 Sắp ra ngoài rồi' }], doneText: '🐌 Đi chậm thật là chậm!', onDone: [['size', 'vien', 0.35, 500], ['delay', 520, ['hide', 'vien']], ['sfx', 'pop', 0.5]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Túi ruột dài chừng hai mét, phải cuộn tròn mới vừa bụng! Trong đó đầy vi khuẩn tí hon. Bé vuốt cho các bạn ấy nghiền lá nhé!',
          focus: BUNG, do: [['size', 'bigkoala', 1, 0], ['show', 'bung'], ['size', 'bung/oval', 1, 0], ['hide', 'vien'], ['size', 'bung/xo', 1, 500, 0.05]],
          interactive: { type: 'swipe', hint: '🦠 Vuốt qua lại để nghiền lá', at: { at: 'bung/oval', d: [0.03, -0.10, 0.25] }, size: 180, need: 1100, focus: BUNG, drive: [['size', 'bung/xo', 0.05, 1]], during: [['sfx', 'bubble', 0.35]], duringMs: 600,
            steps: [{ at: 0.03, do: [1, 2, 3].map((i) => ['flap', `bung/vk${i}`, 'x', 42, 2.4, i * 0.3]) }, { at: 0.5, hint: '✨ Có một đốm sức bay ra!', do: [['emit', 'star', { at: 'bung/oval', d: [0.1, 0.1, 0.3] }, { n: 1 }], ['sfx', 'ding', 0.4]] }], doneText: '✨ Nghiền mãi mới được vài đốm sức!', onDone: [['size', 'bung/xo', 0.001, 0], ['emit', 'star', { at: 'bung/oval', d: [0.1, 0.1, 0.3] }, { n: 3 }], ['sfx', 'ding', 0.5], ['delay', 900, ['flap', 'bung/vk1', 'x', 16, 0.9]], ['delay', 900, ['flap', 'bung/vk2', 'x', 16, 0.9, 0.35]], ['delay', 900, ['flap', 'bung/vk3', 'x', 16, 0.9, 0.7]]] } },
        { voice: 'bachdan', speaker: 'Cô Bạch Đàn', text: 'À, còn chữ gấu nữa nhé. Koala không phải gấu, mà là thú có túi: con non lớn lên trong túi của mẹ, rồi leo ra cưỡi lưng mẹ.',
          focus: { target: [C - 0.35, 1.12, -1.3], yaw: 0, pitch: 4, dist: 4.5, fov: 41, up: 0.05 },
          do: [['size', 'bigkoala', 1, 0], ['hide', 'vien'], ['size', 'bung/oval', 0.001, 300, 1], ['delay', 310, ['hide', 'bung']], ['walk', 'doozie', [C - 2.95, 0.35], [C - 2.0, 3], 1.6], ['walk', 'vet', [C - 2.3, -0.1], [C - 1.8, 3], 1.4], ['walk', 'bachdan', [C + 2.0, -0.45], [C + 1.0, 3], 1.4], ['walk', 'com', [C + 2.75, 0.15], [C + 1.6, 2], 1.4], ['delay', 350, ['put', 'bigkoala', KC, [0, -30, 0], 900]], ['turn', 'bigkoala/dau', DAU.thuc, 1000], ['turn', 'bigkoala/tayA', [0, 0, 0], 800, [0, -26, 0]], ['turn', 'bigkoala/tayB', [0, 0, 0], 800, [0, 26, 0]], ['turn', 'bigkoala/duiA', [0, 0, 0], 800, [0, -16, 0]], ['turn', 'bigkoala/duiB', [0, 0, 0], 800, [0, 16, 0]],
            ...tho('con'), ...mat('con', 'mo'), dau('con', [0, -58, 4]), ['delay', 1500, ['size', 'con', 1, 700, 0.05]], ['delay', 1500, ['sfx', 'pop', 0.5]], ['delay', 2000, ['pose', 'bachdan', 'pointAt', [C + 1.0, 1.4], true]], ...chop('con', 3000), ...chop('bigkoala', 3500)] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Đính chính, đính chính! Tớ ghé đúng khúc màu tím nên cứ tưởng bạn ấy lười. Bạn ấy ngủ và nghỉ để dành sức đấy!',
          focus: { target: [C + 0.55, 0.98, -0.8], yaw: 0, pitch: 4, dist: 4.6, fov: 41, up: 0.05 },
          do: [['size', 'bigkoala', 1, 0], ['show', 'con'], ['size', 'con', 1, 0], ...batGio, ...batThanh, ['walk', 'vet', [C - 0.25, 0.35], [C + 0.1, 3], 2.4], ['walk', 'bachdan', [C + 2.55, -0.35], [C + 1.6, 3], 1.4], ['walk', 'com', [C + 1.95, 0.35], [C + 1.0, 3], 1.5], ['delay', 900, ['size', 'dongho/moc', 1, 500, 0.05]], ['delay', 900, ['sfx', 'pop', 0.5]], ['delay', 1500, ['xu', 1300]], ['delay', 3000, ['loa', 2200, [C + 0.1, 4]]], ['delay', 3200, ['pose', 'com', 'clap', [C + 1.4, 3]]], ['delay', 3300, ['pose', 'bachdan', 'clap', [C + 1.9, 3]]]] },
      ] },
    { id: 's4', title: 'Bản tin lúc chập tối', zone: 'a', light: 'dusk',
      camera: { target: [A - 1.35, 1.12, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 }, close: { target: [A - 1.6, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A - 2.75, z: 0.15, yaw: -8 }, com: { x: A - 1.75, z: 0.3, yaw: -14 }, cunkl: { x: A - 0.95, z: 0.35, yaw: -20 }, doozie: { x: A - 0.1, z: 0.1, yaw: -22 }, bachdan: { x: A - 2.05, z: -0.72, yaw: -5 } },
      setup: [['stop', 'zzz'], ...tho('koala'), ...mat('koala', 'mo'), dau('koala', 'thuc'), ['emit', 'firefly', [A, 1.2, -1.6], { loop: true, rate: 2, area: [3.4, 0.7, 0.6] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Mới nhìn một lần mà tớ đã chê người ta lười, ngượng ghê! Bé lau giúp tớ dòng tin vội vàng kia nhé!',
          do: [['pose', 'vet', 'pointAt', [A - 3.55, 0.9], true], ['delay', 800, ['pose', 'com', 'cheer', [A - 2.0, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin đã kiểm chứng đây!', onDone: [['pose', 'vet', 'cheer', [A - 2.7, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Còn dòng tít nữa! Bé tìm chỗ viết oan cho koala, rồi thay bằng lý do thật nhé.',
          focus: { ...BANG, target: [A - 2.95, 0.78, -0.5], dist: 3.2 }, do: [['walk', 'cunkl', [A - 0.72, 0.4], [A - 1.6, 3], 1.2], ['kinh', 'ro'], ['pose', 'com', 'wave', [A - 2.1, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Koala ngủ nhiều', 'vì bạn ấy', 'lười nhất rừng'], wrongPart: 2, options: ['xem phim khuya', 'ăn lá ít sức'], answer: 1, wrong: '🤔 Nhớ lại miếng lá đi qua bụng nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'bachdan', speaker: 'Cô Bạch Đàn', text: 'Ở miền đông nước Úc, koala đang gặp nguy hiểm. Thấy bạn ấy ngồi lâu dưới đất, mình đừng bế, hãy gọi ngay đội cứu hộ nhé.',
          focus: { target: [A + 0.75, 1.04, -1.0], yaw: 0, pitch: 4, dist: 4.8, fov: 41, up: 0.05 },
          do: [['walk', 'bachdan', [A + 0.25, -0.72], [A + 0.4, 3], 1.7], ['walk', 'doozie', [A - 0.5, 0.05], [A + 0.4, 2], 1.4], ['walk', 'com', [A - 2.05, 0.45], [A - 1, 2], 1.3], ['delay', 1700, ['pose', 'bachdan', 'pointAt', [A + 1.0, 1.2], true]], ...chop('koala', 700), ...vayTai('koala'), ...chop('koala', 5200)] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Bé không cần ngủ nhiều như koala, nhưng ngủ đủ giấc thì sáng dậy mới khỏe. Tối nay mình làm gì nào?',
          do: [['walk', 'cunkl', [A - 1.05, 0.55], [A - 1.1, 4], 1.4], ['walk', 'bachdan', [A + 0.55, -0.72], [A, 3], 1.2], ['delay', 900, ['pose', 'cunkl', 'wave', [A - 1.1, 4], true]]],
          interactive: { type: 'pick', hint: '🌙 Tối nay mình làm gì?', options: ['Đi ngủ đúng giờ', 'Xem phim tới khuya'], answer: 0, wrong: '🤔 Khuya quá sáng dậy mệt lắm, chọn lại nhé!', doneText: '🌙 Ngủ ngon, mai khỏe!', onDone: [['pose', 'cunkl', 'cheer', [A - 1.1, 4]], ['pose', 'vet', 'cheer', [A - 2.7, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Hai câu đố nhỏ đang chờ. Trả lời xong, bé sẽ nhận Thẻ Siêu Lạ số mười ba!',
          do: [['pose', 'com', 'cheer', [A - 1.7, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Vì sao koala ngủ và nghỉ nhiều?', options: ['Vì bạn ấy lười học', 'Vì mải xem phim khuya', 'Vì lá cho ít sức, khó tiêu'], answer: 2, praise: 'Đúng rồi! Nghỉ nhiều để dành sức.', hint: 'Nhớ miếng lá đi chậm trong túi ruột nhé!' },
            { q: 'Koala là loài gì?', options: ['Một loài gấu nhỏ', 'Thú có túi', 'Một loài khỉ leo cây'], answer: 1, praise: 'Chính xác! Con non lớn lên trong túi mẹ.', hint: 'Nhớ bạn koala con cưỡi lưng mẹ nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ số mười ba đây! Mà nghe đồn trên Bắc Cực có ai lấy sơn trắng quét kín cả một bạn gấu! Lên xe, đi xem cho rõ nào!',
          do: [['walk', 'vet', [A - 1.75, 0.6], [A - 1.6, 4], 1.8], ['walk', 'com', [A - 2.5, 0.25], [A - 1.8, 3], 1.4], ['delay', 1500, ['loa', 3000, [A - 1.6, 4]]], ['delay', 3600, ['pose', 'doozie', 'gasp', [A - 0.6, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [1, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
