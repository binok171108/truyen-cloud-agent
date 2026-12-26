// Chương 31 · Nải chuối xanh chín nhanh (trái chín tỏa khí ê-ti-len báo cho bạn bên cạnh; túi giấy giữ khí lại). Nguồn: facts/ch31.md
// Ba khu trên một lối đi: a vườn chuối bác Bảy Bẹo (x -12,5) · b bến ván giữa chợ nổi (x 0) · c chiếc nia khổng lồ: túi giấy và ruột chuối (x 12,5)
const A = -12.5, B = 0, C = 12.5;
// ── màu vỏ chuối: mẫu tô sẵn màu vàng; k = 0 phủ sắc lục kín (còn xanh), k = 1 bỏ hết (chín vàng). Mỗi vật có vật liệu riêng nên không lan sang vật khác
const SAC = [[0, [0.42, 0.86, 1]], [0.5, [0.76, 0.99, 1]], [1, [1, 1, 1]]], sac = (k) => { const i = k < 0.5 ? 0 : 1, [k0, a] = SAC[i], [k1, b] = SAC[i + 1], t = (k - k0) / (k1 - k0); return a.map((v, j) => v + (b[j] - v) * t); };
function mau({ world, now }, ref, k, ms = 0) {
  const n = world.P.node(ref); if (!n) { console.error('NO_NODE', ref); return; } const ms_ = n.findComponents('render').flatMap((r) => r.meshInstances.map((q) => q.material));
  const dat = (v) => { n.__chin = v; const c = sac(v); for (const m of ms_) { const d = m.diffuse, g = m.__d0 || new pc.Color(1, 1, 1), t = [d.r / g.r, d.g / g.g, d.b / g.b]; m.__d0 = new pc.Color(c[0], c[1], c[2]); m.diffuse = new pc.Color(c[0] * t[0], c[1] * t[1], c[2] * t[2]); m.update(); } };
  const tu = n.__chin ?? 0, id = n.__chinId = {}; if (now || !ms) dat(k); else world.tween(ms, (q) => { if (n.__chinId === id) dat(tu + (k - tu) * q); });
}
// ── khí báo chín: 14 đốm có cánh bay trong túi khổng lồ. Mỗi đốm có đích riêng, lượn nhẹ quanh đích; túi mở thì đốm 3..8 bay lên miệng túi rồi đi mất
const N = 14, KHI = { chay: false, mo: false, gui: 0, d: Array.from({ length: N }, () => ({ p: [0.6, 1, 0.1], g: [0.6, 1, 0.1], s: 0, gs: 0, cho: 0 })) };
const TREN = [0.62, 1.0, 0.12], CHO = [[0.36, 1.04, 0.2], [0.66, 1.1, 0.16], [0.86, 0.98, 0.22]], NHAN = [[-0.78, 0.9, 0.3], [-0.36, 1.03, 0.28], [0.04, 0.92, 0.3]];
const NHA = [[-0.84, 1.08, 0.12], [-0.6, 1.0, 0.3], [-0.5, 1.12, 0.05], [-0.14, 1.1, 0.18], [0.16, 1.1, 0.05], [0.24, 0.88, 0.33]];
const DAY = [...NHAN, ...NHA, [-0.9, 0.74, 0.34], [0.36, 1.02, 0.24], [0.88, 1.08, 0.12], [0.9, 0.8, 0.3], [0.34, 0.66, 0.36]];
function khi({ world, cast, now }, op, i = 0) {
  const D = KHI.d, di = (k, g, s = 1, cho = 0) => { Object.assign(D[k], { g, gs: s, cho: now ? 0 : cho }); if (now) { D[k].p = [...g]; D[k].s = s; } }, tai = (k, p) => { if (!now) { D[k].p = [...p]; D[k].s = 0; } };
  if (!KHI.chay) {
    KHI.chay = true; const cu = cast.update; cast.update = (el, dt) => {
      cu(el, dt); const h = world.props.khi; if (!h?.enabled) return; const t = Math.min(dt, 0.05);
      D.forEach((q, k) => {
        const e = q.e ||= h.findByName(`k${k}`); if (!e) return; if (q.cho > 0) { q.cho -= t * 1000; e.enabled = q.s > 0.02; return; }
        if (KHI.mo && k >= 3 && k <= 8) { const v = (el * 0.17 + (k - 3) / 6) % 1, x = NHA[k - 3][0] * (1 - 0.35 * Math.min(1, v * 2)), y = 0.95 + v * 1.55; q.p = [x + Math.sin(el * 2 + k) * 0.03, y, NHA[k - 3][2] * (1 - Math.min(1, v * 3))]; q.s = Math.min(1, v * 8, (1 - v) * 5); }
        else { const a = Math.min(1, t * 2.2); for (let j = 0; j < 3; j++) q.p[j] += (q.g[j] - q.p[j]) * a; q.s += (q.gs - q.s) * Math.min(1, t * 4); }
        const R0 = e.__rest, s = Math.max(0.001, q.s); e.enabled = q.s > 0.02; e.setLocalPosition(R0.p.x + q.p[0] + Math.sin(el * 1.3 + k * 2.1) * 0.018, R0.p.y + q.p[1] + Math.sin(el * 1.7 + k * 1.3) * 0.022, R0.p.z + q.p[2]); e.setLocalScale(R0.s.x * s, R0.s.y * s, R0.s.z * s); e.setLocalEulerAngles(0, Math.sin(el * 0.9 + k) * 12, Math.sin(el * 2.1 + k) * 8);
      });
    };
  }
  if (op === 'dau') { KHI.mo = false; KHI.gui = 0; D.forEach((q) => Object.assign(q, { p: [...TREN], g: [...TREN], s: 0, gs: 0, cho: 0 })); }
  if (op === 'toa') { KHI.mo = false; CHO.forEach((g, k) => { tai(k, TREN); di(k, g, 1, k * 500); }); for (let k = 3; k < N; k++) di(k, TREN, 0); }   // trái chín tỏa ba đốm
  if (op === 'gui') { const k = KHI.gui++ % 3; di(k, NHAN[k]); for (const j of [0, 1]) { const m = 3 + k * 2 + j; tai(m, NHAN[k]); di(m, NHA[k * 2 + j], 1, 1000 + j * 260); } }   // một lời nhắn tới nơi, chuối xanh cũng tỏa hai đốm
  if (op === 'nhan') { NHAN.forEach((g, k) => di(k, g)); NHA.forEach((g, k) => di(k + 3, g)); for (let k = 9; k < N; k++) di(k, TREN, 0); KHI.mo = false; }
  if (op === 'bay') { khi({ world, cast, now }, 'nhan'); KHI.mo = true; }
  if (op === 'giu') { KHI.mo = false; for (let k = 3; k < 9; k++) di(k, DAY[k]); for (const k of [9, 10]) { tai(k, NHAN[1]); di(k, DAY[k]); } }
  if (op === 'day') { KHI.mo = false; DAY.forEach((g, k) => { if (k > 10) tai(k, TREN); di(k, g); }); }
}
const calls = { mau, khi };
const ban = (x, y, z) => ({ at: 'ban', d: [x, y, z] }), thu = (x, y, z) => ({ at: 'banthu', d: [x, y, z] }), S2 = 0.75;
const QUET = [[-0.13, 0.17], [0.13, 0.15], [-0.06, 0.12], [0.16, 0.19], [-0.16, 0.12], [0.05, 0.2]]; let lan = 0;   // chổi chạy trước mặt nải chuối, không chạm vào trong
calls.quet = ({ run, now }) => { if (now) return; const [x, y] = QUET[lan++ % 6]; run(['put', 'co', ban(0.05 + x * 1.25, y * 1.25 + 0.02, 0.30), [0, 0, x * 60], 210, 0]); };
// chuối dày hơn túi nên thu nhỏ ngay trên miệng túi rồi mới thả xuống: không chỗ nào chọc qua giấy
const NHO = 0.56, VAOTUI = (p, x, k = NHO) => [['size', p, k, 200], ['delay', 220, ['put', p, thu(x, 0.03, k < 1 ? -0.158 : -0.12), [0, 0, 0], 380, 0]], ['delay', 640, ['hide', p]]];
const DONG = (t, ms) => [['size', `${t}/mieng`, [1, 0.04, 1], ms, 1], ['delay', ms * 0.7, ['hide', `${t}/mieng`]], ['delay', ms * 0.7, ['show', `${t}/gap`]]], MO = (t) => [['hide', `${t}/gap`], ['show', `${t}/mieng`], ['size', `${t}/mieng`, 1, 260, [1, 0.04, 1]]];
const RA = (t, p, x, k) => [...MO(t), ['call', 'mau', p, k], ['put', p, thu(x === 0 ? 0 : S2, 0.03, -0.158), [0, 0, 0], 0], ['size', p, NHO, 0], ['delay', 200, ['put', p, thu(x === 0 ? 0 : S2, 0.44, -0.158), [0, 0, 0], 480, 0]], ['delay', 700, ['size', p, 1, 420, NHO]], ['delay', 760, ['put', p, thu(x, 0, 0.2), [0, 0, 0], 460, 0.1]], ['delay', 1200, ['emit', 'sparkle', thu(x, 0.2, 0.3), { n: 10 }]]];
const KINH = { target: [A + 3.3, 0.62, -0.5], yaw: 0, pitch: 7, dist: 2.95, fov: 40, up: 0.05 }, THU = { target: [B - 0.02, 0.80, -1.0], yaw: 0, pitch: 16, dist: 2.6, fov: 41 };
const TUI = { target: [C - 0.55, 1.02, -1.3], yaw: 0, pitch: 6, dist: 4.15, fov: 41, up: 0.05 }, CAT = { target: [C + 1.7, 0.95, -1.4], yaw: 0, pitch: 5, dist: 2.95, fov: 41, up: 0.02 };
const MOTUI = (ms) => [['turn', 'tuito/mepT', [72, 0, 0], ms], ['turn', 'tuito/mepS', [-14, 0, 0], ms]], KHEP = [['turn', 'tuito/mepT', [-50, 0, 0], 0], ['turn', 'tuito/mepS', [50, 0, 0], 0]];
const XEP = [['xoai', -0.75, 'ro1', [-0.07, 0.05, 0.05]], ['cam', -0.45, 'ro2', [-0.08, 0.05, 0.05]], ['cachua', -0.15, 'ro1', [0.075, 0.05, 0.04]], ['nho', 0.15, 'ro2', [0.075, 0.05, 0.03]], ['bo', 0.45, 'ro1', [0.0, 0.06, -0.075]], ['dau', 0.75, 'ro2', [0.0, 0.06, -0.075]]];
const TRAICAY = XEP.map(([p]) => p), an = (l) => l.map((p) => ['hide', p]), hien = (l) => l.map((p) => ['show', p]);
export const CHAPTER_SCRIPT = {
  n: 31, id: 'bephoahoc-ch31', v: 1, icon: '🍌', title: 'Nải chuối xanh chín nhanh',
  lesson: 'Trái chín tỏa khí báo chín cho bạn bên cạnh. Cho chuối già còn xanh vào túi giấy cùng một trái chín, chuối sẽ mau vàng hơn.',
  cast: [['bacbay', 'Bác Bảy Bẹo', 1.15]], calls,
  props: {
    nai: { zone: 'a', at: ban(0.05, 0, 0), scale: 1.3 }, chen: { zone: 'a', at: ban(-0.55, 0, 0.1), scale: 1.2 }, co: { zone: 'a', at: ban(-0.53, 0.10, 0.12), rot: [0, 0, 0], scale: 1.15 },
    tuiban: { zone: 'a', model: 'tuigiay', at: ban(0.62, 0, -0.06), scale: 1.35, hidden: true, off: ['gap'] }, chinban: { zone: 'a', model: 'chin', at: ban(-0.42, 0, 0.12), scale: 1.25, hidden: true },
    buc: { zone: 'a', at: ban(0, 0, -0.17), hidden: true }, ro1: { zone: 'a', at: ban(-0.42, 0.2, -0.16), scale: 1.25, hidden: true }, ro2: { zone: 'a', at: ban(0.42, 0.2, -0.16), scale: 1.25, hidden: true }, dia: { zone: 'a', at: ban(-0.45, 0, 0.06), scale: 1.15, hidden: true },
    ...Object.fromEntries(XEP.map(([p, x]) => [p, { zone: 'a', at: ban(x * 1.06, 0, 0.215), scale: 1.15, hidden: true }])),
    x1: { zone: 'b', model: 'phan', at: thu(-S2, 0, 0.02), scale: 1.2 }, x2: { zone: 'b', model: 'phan', at: thu(-0.27, 0, 0.2), scale: 1.2 }, x3: { zone: 'b', model: 'phan', at: thu(0.27, 0, 0.2), scale: 1.2 }, ban3: { zone: 'b', model: 'chin', at: thu(1.02, 0, 0.2), scale: 1.2 },
    t2: { zone: 'b', model: 'tuigiay', at: thu(0, 0, -0.12), scale: 1.05, off: ['gap'] }, t3: { zone: 'b', model: 'tuigiay', at: thu(S2, 0, -0.12), scale: 1.05, off: ['gap'] }, dongho: { zone: 'b', at: thu(-0.375, 0, -0.17), scale: 1.3, hidden: true },
    tuito: { zone: 'c', at: 'santui', hidden: true }, naito: { zone: 'c', at: { at: 'santui', d: [-0.36, 0, -0.02] }, hidden: true }, chinto: { zone: 'c', at: { at: 'santui', d: [0.62, 0, 0.0] }, hidden: true }, khi: { zone: 'c', at: 'santui', hidden: true },
    catdoc: { zone: 'c', at: 'sancat', hidden: true, off: ['n0', 'n1', 'n2'] },
  },
  // trang trí quanh sân (shared/dress.js)
  // trang trí quanh sân (shared/dress.js)
  dress: [['camTuCau', -15.76, 1.41, -32, 1.1], ['chauHoa', -9.02, 1.31, -31, 0.94], ['meo', -7.3, -1.46, -8, 0.93], ['duongXi', -17.52, -0.75, -23, 1.02], ['chauHoa', -17.5, -2.78, -14, 1.05], ['meo', -7.52, -2.71, -30, 0.95], ['chauHoa', -7.44, -0.51, -18, 1.01], ['duongXi', -3.76, 1.28, -15, 0.94], ['camTuCau', 3.49, 1.24, 40, 0.96], ['chauHoa', -5.27, -1.6, -25, 1.14], ['camTuCau', 5.29, -1.5, 9, 0.95], ['chauHoa', 9.17, 1.41, 38, 0.96], ['duongXi', 15.51, 1.33, -34, 1.01], ['camTuCau', 7.93, -2.52, -13, 0.94], ['chauHoa', 7.38, -0.72, 34, 0.99], ['meo', 17.55, -0.41, 36, 0.93], ['duongXi', 17.67, -2.68, 22, 1.15], ['meo', 16.56, -2.56, 13, 1.12]],
  butterflies: [['Vang', -17.0, 1.3, -1.0, 0.55, 0.8], ['Hong', -7.6, 1.4, -1.2, 0.55, 0.8], ['Hong', -3.6, 1.5, -1.0, 0.55, 0.7], ['Vang', 4.0, 1.5, -1.0, 0.55, 1], ['Vang', 7.9, 1.5, -1.0, 0.55, 1], ['Xanh', 17.6, 1.5, -1.0, 0.55, 0.9]],
  scenes: [
    { id: 's1', title: 'Nải chuối quét nghệ', zone: 'a', light: 'morning',
      camera: { target: [A + 0.45, 1.14, -0.5], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [A + 0.7, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { com: { x: A - 1.0, z: -0.2, yaw: 30 }, noi: { x: A - 0.1, z: 0.0, yaw: 10 }, doozie: { x: A + 2.25, z: -0.3, yaw: -30 }, cunbo: { x: A + 1.55, z: 0.12, yaw: -15 } },
      setup: [['call', 'mau', 'nai', 0]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Sáng sớm, cả nhóm xách nải chuối xanh tới vườn của bác Bảy Bẹo. Quanh vườn, buồng nào buồng nấy treo lủng lẳng, xanh mướt!',
          do: [['delay', 700, ['pose', 'com', 'wave', [A - 0.6, 3]]], ['delay', 1500, ['pose', 'doozie', 'wave', [A + 1.8, 3]]], ['delay', 2400, ['rattle', 900]], ['delay', 3000, ['pose', 'cunbo', 'cheer', [A + 1.2, 3]]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Tớ thèm bánh chuối lắm rồi mà nải này cứ xanh lè! Khỏi chờ, tớ có chén nước nghệ vàng rực. Quét lên là chín ngay!',
          focus: { target: [A + 0.45, 0.76, -0.7], yaw: 0, pitch: 8, dist: 2.9, fov: 40, up: 0.08 },
          do: [['walk', 'noi', [A + 0.0, -0.42], [A + 0.4, 3], 1.4], ['delay', 900, ['pose', 'noi', 'pointAt', [A + 0.9, 0.9], true]], ['delay', 3400, ['pose', 'noi', 'cheer', [A + 0.3, 3], true]], ['delay', 3500, ['rattle', 900]], ['walk', 'cunbo', [A + 1.62, -0.1], [A + 1.1, 2], 1.4]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Quét thử xem sao! Bé vuốt qua vuốt lại cho chổi chạy khắp nải chuối giúp Nồi nhé!',
          do: [['walk', 'doozie', [A + 2.22, -0.92], [A + 1.3, 1.0], 1.4], ['delay', 800, ['pose', 'doozie', 'pointAt', [A + 1.3, 0.6], true]], ['walk', 'cunbo', [A + 2.6, 0.0], [A + 1.9, 2], 1.8], ['walk', 'noi', [A - 0.56, -0.85], [A + 0.2, 1.6], 1]],
          interactive: { type: 'swipe', hint: '🖌️ Vuốt qua lại để quét nghệ', at: ban(0.05, 0.16, 0.15), size: 190, need: 1000, focus: { target: [A + 0.9, 0.72, -1.1], yaw: 0, pitch: 10, dist: 2.4, fov: 40 }, during: [['call', 'quet']], duringMs: 230,
            steps: [0.12, 0.25, 0.38, 0.5, 0.63, 0.76, 0.9].map((at, i) => ({ at, do: [['call', 'mau', 'nai', (i + 1) / 7, 260]] })), onDone: [['call', 'mau', 'nai', 1, 200], ['delay', 350, ['put', 'co', ban(-0.53, 0.10, 0.12), [0, 0, 0], 600]], ['pose', 'noi', 'cheer', [A + 0.3, 3]], ['emit', 'sparkle', ban(0.05, 0.2, 0.2), { n: 10 }]], doneText: '💛 Vàng rực rồi! Nhưng đã chín chưa nhỉ?' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Vỏ thì vàng mà gõ vẫn kêu cốc cốc, cứng ngắc, ngửi chẳng thơm chút nào. Nồi ơi, chuối này chưa chín đâu!',
          focus: { target: [A + 1.0, 0.74, -0.7], yaw: 0, pitch: 8, dist: 2.8, fov: 40, up: 0.08 },
          do: [['call', 'mau', 'nai', 1], ['put', 'co', ban(-0.53, 0.10, 0.12), [0, 0, 0], 0], ['walk', 'cunbo', [A + 1.45, -0.42], [A + 1.1, 2], 1.8], ['walk', 'doozie', [A + 2.35, -0.4], [A + 1.5, 2], 1.4], ['delay', 1300, ['pose', 'cunbo', 'pointAt', [A + 1.05, 0.9], true]], ...[1500, 1850, 2200].flatMap((t) => [['delay', t, ['move', 'nai/qua', [0, 0.03, 0], 90]], ['delay', t + 110, ['move', 'nai/qua', [0, 0, 0], 90, [0, 0.03, 0]]]]), ['delay', 2400, ['pose', 'noi', 'gasp', [A + 0.4, 3]]], ['delay', 2500, ['rattle', 900]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Chắc tớ quét chưa khéo bằng thợ! Tớ đoán ban đêm có chú thợ sơn tí hon leo lên sơn vàng từng trái. Vẽ lên Kính Mờ Bếp nào!', focus: KINH,
          do: [['walk', 'noi', [A + 2.55, -0.15], [A + 2.9, 3], 3.6], ['walk', 'doozie', [A + 4.25, -0.05], [A + 3.6, 2.2], 2.6], ['walk', 'cunbo', [A + 1.35, 0.15], [A + 2.4, 2], 1.6], ['delay', 2300, ['pose', 'noi', 'pointAt', [A + 3.1, 1.4], true]], ['delay', 2500, ['kinh', 've']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Mình vừa sơn vàng mà chuối có chín đâu nhỉ? Bác Bảy đang bán chuối ngoài chợ nổi. Cả nhóm ra đó hỏi bác rồi thử cho biết!',
          focus: { target: [A + 1.3, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.0, fov: 41, up: 0.04 },
          do: [['walk', 'com', [A + 0.35, 0.1], [A + 0.8, 3], 1.7], ['delay', 1100, ['pose', 'com', 'cheer', [A + 0.8, 3], true]], ['walk', 'noi', [A + 2.1, 0.12], [A + 1.8, 3], 1.4], ['delay', 1600, ['pose', 'noi', 'cheer', [A + 1.8, 3]]], ['delay', 1700, ['rattle', 900]], ['walk', 'doozie', [A + 2.9, 0.0], [A + 2.2, 3], 1.7]] },
      ] },
    { id: 's2', title: 'Ba phần chuối trên chợ nổi', zone: 'b', light: 'morning',
      camera: { target: [B + 0.1, 1.16, -0.7], yaw: 0, pitch: 7, dist: 6.4, fov: 41 }, close: { target: [B + 0.1, 0.88, -0.5], yaw: 0, pitch: 7, dist: 4.4, fov: 41 },
      startActors: { bacbay: { x: B - 1.66, z: -0.86, yaw: 25 }, com: { x: B + 1.7, z: -0.45, yaw: -30 }, cunbo: { x: B - 2.5, z: 0.0, yaw: 40 }, noi: { x: B + 2.45, z: -0.05, yaw: -30 }, doozie: { x: B + 3.2, z: 0.15, yaw: -35 } },
      setup: [...['x1', 'x2', 'x3'].map((p) => ['call', 'mau', p, 0])],
      beats: [
        { voice: 'bacbay', speaker: 'Bác Bảy Bẹo', text: 'Chào mấy đứa! Nhìn cây bẹo treo chuối là biết ghe này bán chuối. Vỏ xanh vậy mà ruột già rồi, chờ lời nhắn là vàng thôi!',
          do: [['pose', 'bacbay', 'wave', [B - 1.0, 3], true], ['delay', 2200, ['pose', 'bacbay', 'pointAt', [B - 0.6, 0.6], true]], ['delay', 800, ['pose', 'com', 'wave', [B + 1.0, 2]]], ['delay', 4600, ['pose', 'noi', 'gasp', [B + 1.6, 3]]], ['delay', 4700, ['rattle', 700]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Lời nhắn gì vậy bác? Mình thử nhé! Một nải chia ba phần. Phần đầu để ngoài, phần hai vào túi giấy, phần ba vào túi cùng một trái chín.',
          do: [['walk', 'com', [B + 1.58, -0.95], [B + 0.7, 1.0], 1.4], ['delay', 800, ['pose', 'com', 'pointAt', [B + 0.8, 0.4], true]], ['face', 'bacbay', [B - 0.8, 2]]],
          interactive: { type: 'drag', hint: '👆 Kéo từng món vào túi có vòng', seq: true, focus: THU, settleMs: 1200,
            items: [{ prop: 'x2', to: thu(0, 0.42, -0.12), size: 92, goalSize: 92, do: VAOTUI('x2', 0) }, { prop: 'x3', to: thu(S2, 0.42, -0.12), size: 92, goalSize: 92, do: VAOTUI('x3', S2) }, { prop: 'ban3', to: thu(S2, 0.44, -0.12), rot: [0, 0, 0], size: 86, goalSize: 92, do: VAOTUI('ban3', S2, 1) }],
            onDone: [...DONG('t2', 420), ...DONG('t3', 420), ['pose', 'bacbay', 'clap', [B - 0.8, 2.4]]], doneText: '🛍️ Xong! Bác gấp miệng túi lại rồi đó.' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Cả ba phần nằm cùng một bàn, cùng chỗ mát, để cùng số ngày. Giờ bé kéo cho mấy ngày mấy đêm trôi qua nha!',
          do: [['show', 'dongho'], ...an(['x2', 'x3', 'ban3']), ...DONG('t2', 0), ...DONG('t3', 0), ['walk', 'com', [B + 2.4, -0.75], [B + 1.4, 1.6], 1.8], ['walk', 'noi', [B + 2.95, 0.2], [B + 1.8, 2.4], 1.6], ['delay', 500, ['walk', 'doozie', [B + 1.56, -0.92], [B + 0.7, 1.0], 2.2]], ['delay', 2000, ['pose', 'doozie', 'pointAt', [B + 0.7, 0.8], true]]],
          interactive: { type: 'slider', from: '☀️', to: '🌙', hint: '📅 Kéo cho mấy ngày trôi qua', focus: THU, drive: [['turn', 'dongho/dia', [0, 0, -1080]]], steps: [0.25, 0.5, 0.75, 0.9].map((at, i) => ({ at, do: [['call', 'mau', 'x1', 0.05 * (i + 1), 260], ['turn', ['t3', 't2'][i % 2], [0, i % 4 < 2 ? 3 : -3, 0], 140], ['delay', 150, ['turn', ['t3', 't2'][i % 2], [0, 0, 0], 160]]] })),
            onDone: [['call', 'mau', 'x1', 0.2, 300]], doneText: '⏰ Mấy ngày đã trôi qua!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Hồi hộp quá, lốc cốc, lốc cốc! Bé chạm vào từng túi để mở ra, xem phần nào vàng trước nào!',
          do: [['show', 'dongho'], ...an(['x2', 'x3', 'ban3']), ...DONG('t2', 0), ...DONG('t3', 0), ['call', 'mau', 'x1', 0.2], ['rattle', 1600], ['walk', 'doozie', [B + 2.35, -0.1], [B + 1.6, 2], 1.8], ['delay', 500, ['walk', 'noi', [B + 1.58, -0.9], [B + 0.9, 1.4], 2.2]], ['delay', 2000, ['pose', 'noi', 'pointAt', [B + 0.9, 0.8], true]]],
          interactive: { type: 'tap', hint: '👆 Chạm từng túi để mở', focus: THU, settleMs: 1900, targets: [{ at: thu(0, 0.17, 0), size: 118, do: RA('t2', 'x2', 0, 0.55) }, { at: thu(S2, 0.17, 0), size: 118, do: [...RA('t3', 'x3', S2 - 0.09, 1), ['delay', 1500, ['put', 'ban3', thu(S2, 0.03, -0.12), [0, 0, 0], 0]], ['delay', 1520, ['put', 'ban3', thu(S2, 0.46, -0.12), [0, 0, 0], 400, 0]], ['delay', 1950, ['put', 'ban3', thu(S2 + 0.32, 0, 0.2), [0, 0, 0], 420, 0.1]]] }],
            onDone: [['pose', 'bacbay', 'cheer', [B - 0.8, 2.4]], ['pose', 'noi', 'gasp', [B + 1.0, 2.4]], ['rattle', 900]], doneText: '😲 Phần có trái chín làm bạn vàng nhất!' } },
        { voice: 'bacbay', speaker: 'Bác Bảy Bẹo', text: 'Đó, phần có trái chín làm bạn vàng nhanh nhất, rồi tới phần chỉ có túi giấy. Nhanh hay chậm còn tùy trời nóng lạnh nữa nha.', focus: { ...THU, target: [B - 0.02, 0.84, -1.0], pitch: 13, dist: 2.75 },
          do: [['show', 'dongho'], ...MO('t2').slice(0, 2), ...MO('t3').slice(0, 2), ['size', 't2/mieng', 1, 0], ['size', 't3/mieng', 1, 0], ['call', 'mau', 'x1', 0.2], ['call', 'mau', 'x2', 0.55], ['call', 'mau', 'x3', 1], ['size', 'x2', 1, 0], ['size', 'x3', 1, 0], ['put', 'x2', thu(0, 0, 0.2), [0, 0, 0], 0], ['put', 'x3', thu(S2 - 0.09, 0, 0.2), [0, 0, 0], 0], ['put', 'ban3', thu(S2 + 0.32, 0, 0.2), [0, 0, 0], 0], ['delay', 300, ['pose', 'bacbay', 'pointAt', [B - 0.5, 0.5], true]], ['delay', 3800, ['pose', 'bacbay', 'wave', [B - 1.0, 3], true]], ['walk', 'noi', [B + 1.72, -0.4], [B + 1.0, 2.2], 1]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Túi gấp miệng rồi, thợ sơn nào chui lọt? Vậy là có ai gửi lời nhắn thật! Để tớ mở nắp, mình nhìn vào trong túi nhé!',
          focus: { target: [B + 0.35, 0.68, -0.6], yaw: 0, pitch: 10, dist: 3.6, fov: 41, up: 0.06 },
          do: [['show', 'dongho'], ['walk', 'noi', [B + 1.45, 0.0], [B + 1.1, 3], 1.6], ['delay', 900, ['pose', 'noi', 'gasp', [B + 1.1, 3], true]], ['delay', 3600, ['pose', 'noi', 'cheer', [B + 1.1, 3], true]], ['delay', 3700, ['rattle', 1300]], ['walk', 'com', [B + 2.35, -0.7], [B + 1.6, 2], 1.2], ['walk', 'doozie', [B + 2.6, 0.05], [B + 1.8, 2.6], 1.2], ['delay', 2800, ['pose', 'com', 'clap', [B + 1.6, 2.4]]]] },
      ] },
    { id: 's3', title: 'Lời nhắn trong túi giấy', zone: 'c', light: 'day',
      camera: { target: [C, 1.24, -0.7], yaw: 0, pitch: 7, dist: 6.4, fov: 41 }, close: { target: [C, 1.0, -0.8], yaw: 0, pitch: 7, dist: 4.9, fov: 41 },
      startActors: { noi: { x: C + 0.55, z: 0.05, yaw: 0 }, com: { x: C - 2.65, z: -0.3, yaw: 40 }, cunbo: { x: C - 3.3, z: 0.2, yaw: 40 }, doozie: { x: C - 1.75, z: 0.25, yaw: 30 }, bacbay: { x: C + 2.95, z: -0.45, yaw: -35 } },
      setup: [['call', 'khi', 'dau'], ['call', 'mau', 'naito/qua', 0], ['call', 'mau', 'catdoc/vo', 0], ['call', 'mau', 'chinto/qua', 1], ...MOTUI(0)],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Hơi nước ơi, phóng to túi giấy lên nào! Lốc cốc, lốc cốc, to lên, to lên!',
          do: [['pose', 'noi', 'cheer', [C + 0.5, 3], true], ['rattle', 1100], ['delay', 1100, ['lid', 1, 350]], ['delay', 1200, ['emit', 'steam', 'noi/top', { ms: 2600, rate: 26 }]], ['delay', 1500, ['emit', 'steam', { at: 'santui', d: [0, 0.5, 0.4] }, { ms: 1700, rate: 30, area: [0.9, 0.3, 0.3] }]], ['delay', 1500, ['emit', 'steam', { at: 'sancat', d: [0, 0, 0.3] }, { ms: 1700, rate: 20, area: [0.6, 0.2, 0.2] }]],
            ...['tuito', 'naito', 'chinto', 'catdoc'].flatMap((p) => [['size', p, 0.05, 0], ['hide', p], ['delay', 1900, ['show', p]], ['delay', 1950, ['size', p, 1, 1150, 0.05]]]), ['delay', 3200, ['show', 'khi']],
            ['delay', 3300, ['fx', { at: 'santui', d: [0, 1.3, 0.6] }]], ['delay', 3300, ['fx', { at: 'sancat', d: [0, 0.3, 0.4] }]], ['delay', 3400, ['pose', 'com', 'gasp', [C - 1.4, 1]]], ['delay', 3400, ['pose', 'doozie', 'gasp', [C - 0.9, 1.2]]], ['delay', 4200, ['lid', 0, 500]]] },
        { voice: 'bacbay', speaker: 'Bác Bảy Bẹo', text: 'Trái chuối chín tỏa ra một thứ khí, tên là ê-ti-len. Mắt mình không thấy được, nên tụi mình vẽ thành đốm vàng có cánh cho dễ hiểu.', focus: TUI,
          do: [...hien(['tuito', 'naito', 'chinto', 'catdoc', 'khi']), ['walk', 'noi', [C + 2.2, 0.3], [C + 1.2, 2.4], 2.2], ['walk', 'doozie', [C - 2.45, -0.25], [C - 1.6, 1.4], 1.7], ['walk', 'com', [C - 3.15, -0.1], [C - 2.2, 1.4], 1.6], ['walk', 'cunbo', [C - 3.7, 0.35], [C - 2.4, 2], 1.6], ['walk', 'bacbay', [C + 0.35, -0.28], [C - 0.1, 2.2], 2.2], ['delay', 1900, ['pose', 'bacbay', 'pointAt', [C - 0.1, 0.8], true]], ['delay', 1300, ['call', 'khi', 'toa']]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Mỗi đốm là một lời nhắn: chín đi thôi! Bé chạm vào trái chuối chín để gửi lời nhắn cho mấy trái còn xanh nhé!',
          do: [['call', 'khi', 'toa'], ['pose', 'doozie', 'pointAt', [C - 1.7, 0.8], true], ['pose', 'bacbay', 'idle', [C + 0.2, 2.4]]],
          interactive: { type: 'tap', hint: '💌 Chạm trái chín ba lần', focus: TUI, settleMs: 2000, targets: [{ at: { at: 'santui', d: [0.66, 0.5, 0.15] }, times: 3, size: 126, each: [['call', 'khi', 'gui'], ['turn', 'chinto', [0, 0, 5], 110], ['delay', 120, ['turn', 'chinto', [0, 0, 0], 160, [0, 0, 5]]], ['emit', 'sparkle', { at: 'santui', d: [0.62, 1.0, 0.2] }, { n: 5 }]] }],
            onDone: [['pose', 'doozie', 'cheer', [C - 1.6, 2]], ['pose', 'bacbay', 'clap', [C + 0.2, 2.4]]], doneText: '✨ Chuối xanh nhận tin, cũng tỏa khí rồi!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Chuối xanh nhận tin rồi cũng tỏa khí của mình. Nhưng túi mở thì khí bay đi mất! Bé kéo cho miệng túi gập lại nhé!',
          do: [['call', 'khi', 'bay'], ['walk', 'doozie', [C - 3.05, 0.15], [C - 2.0, 1.8], 1.6], ['walk', 'com', [C - 2.45, -0.3], [C - 1.6, 1.4], 1.6], ['walk', 'bacbay', [C + 0.4, -0.25], [C, 2.2], 1.3], ['delay', 1200, ['pose', 'com', 'pointAt', [C - 1.6, 0.8], true]]],
          interactive: { type: 'slider', from: '💨', to: '🛍️', hint: '👆 Kéo cho miệng túi gập lại', focus: { ...TUI, target: [C - 0.6, 1.26, -1.3], dist: 4.95 }, drive: [['turn', 'tuito/mepT', [-50, 0, 0], [72, 0, 0]], ['turn', 'tuito/mepS', [50, 0, 0], [-14, 0, 0]]],
            steps: [{ at: 0.45, do: [['call', 'khi', 'giu']] }, { at: 0.75, do: [['call', 'mau', 'naito/qua', 0.3, 700]] }, { at: 0.9, do: [['call', 'khi', 'day']] }], onDone: [['call', 'khi', 'day'], ['delay', 700, ['call', 'mau', 'naito/qua', 1, 2600]], ['delay', 3300, ['fx', { at: 'santui', d: [-0.4, 0.8, 0.6] }]], ['pose', 'com', 'cheer', [C - 1.7, 2]]], doneText: '💛 Khí ở lại nhiều, chuối vàng dần kìa!' } },
        { voice: 'bacbay', speaker: 'Bác Bảy Bẹo', text: 'Còn trong ruột, tinh bột là những chuỗi hạt dính nhau, chưa ngọt. Bé chạm từng chuỗi cho rời ra thành hạt đường, vậy là chuối ngọt!',
          do: [...KHEP, ['call', 'khi', 'day'], ['call', 'mau', 'naito/qua', 1], ['walk', 'noi', [C + 0.42, 0.1], [C + 0.6, 3], 2.2], ['walk', 'bacbay', [C + 2.85, -0.6], [C + 2.1, 1.4], 2.6], ['delay', 1900, ['pose', 'bacbay', 'pointAt', [C + 2.2, 0.7], true]]],
          interactive: { type: 'tap', hint: '👆 Chạm từng chuỗi hạt trắng', focus: CAT, settleMs: 1700, targets: [0, 1, 2].map((i) => ({ at: `catdoc/b${i}`, size: 112, do: [['turn', `catdoc/b${i}`, [0, 0, 10], 90], ['delay', 100, ['turn', `catdoc/b${i}`, [0, 0, -10], 120, [0, 0, 10]]], ['delay', 240, ['hide', `catdoc/b${i}`]], ['delay', 240, ['size', `catdoc/n${i}`, 1, 480, 0.7]], ['delay', 260, ['emit', 'sparkle', `catdoc/n${i}`, { n: 14, area: [0.2, 0.08, 0.02] }]], ['call', 'mau', 'catdoc/vo', (i + 1) / 3, 700]] })),
            onDone: [['call', 'mau', 'catdoc/vo', 1, 500], ['pose', 'bacbay', 'clap', [C + 2.2, 2]], ['pose', 'noi', 'gasp', [C + 0.6, 3]]], doneText: '🍯 Chuỗi hạt rời ra, thành hạt đường ngọt!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'À, ra vậy! Màu xanh phai đi thì màu vàng mới hiện ra, ruột cũng mềm và ngọt hơn. Làm gì có thợ sơn! Về sửa hình thôi!',
          focus: { target: [C + 0.1, 1.05, -0.9], yaw: 0, pitch: 6, dist: 4.6, fov: 41, up: 0.05 },
          do: [...KHEP, ['call', 'khi', 'day'], ['call', 'mau', 'naito/qua', 1], ['call', 'mau', 'catdoc/vo', 1], ...[0, 1, 2].flatMap((i) => [['hide', `catdoc/b${i}`], ['show', `catdoc/n${i}`]]), ['walk', 'noi', [C + 0.5, 0.15], [C + 0.4, 3], 1.4], ['delay', 700, ['pose', 'noi', 'gasp', [C + 0.4, 3], true]], ['delay', 3600, ['pose', 'noi', 'cheer', [C + 0.4, 3], true]], ['delay', 3700, ['rattle', 1000]], ['pose', 'com', 'clap', [C - 1.8, 3]], ['pose', 'bacbay', 'clap', [C + 2.4, 3]], ['pose', 'doozie', 'cheer', [C - 2.4, 3]]] },
      ] },
    { id: 's4', title: 'Trái nào chín tiếp?', zone: 'a', light: 'golden',
      camera: { target: [A + 0.8, 1.06, -0.4], yaw: 0, pitch: 6, dist: 5.8, fov: 41 }, close: { target: [A + 0.8, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.2, fov: 41 },
      startActors: { bacbay: { x: A + 0.85, z: -1.95, yaw: 0 }, com: { x: A - 0.65, z: -0.4, yaw: 35 }, noi: { x: A + 2.5, z: -0.15, yaw: 15 }, doozie: { x: A + 4.2, z: -0.05, yaw: -30 }, cunbo: { x: A - 1.35, z: 0.15, yaw: 40 } },
      setup: [...an(['nai', 'chen', 'co']), ...hien(TRAICAY), ['call', 'mau', 'nai', 0]],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ về sửa hình chú thợ sơn đây! Bé lau lớp hơi nước giúp tớ nhé!', focus: KINH,
          do: [['pose', 'noi', 'pointAt', [A + 3.1, 1.4], true], ['face', 'doozie', [A + 3.4, 2.2]]], interactive: { type: 'erase', doneText: '🍌 Kính sáng rồi, hình đúng hiện ra!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Rõ rồi nhé: trái chín tỏa khí ê-ti-len, như gửi lời nhắn cho bạn bên cạnh cùng chín. Túi giấy giữ khí lại nên chuối mau chín hơn.', focus: { ...KINH, dist: 2.75 },
          do: [['kinh', 'ro'], ['pose', 'doozie', 'pointAt', [A + 3.5, 1.4], true], ['pose', 'noi', 'clap', [A + 2.9, 3]]] },
        { voice: 'bacbay', speaker: 'Bác Bảy Bẹo', text: 'Nhưng không phải trái nào hái rồi cũng chín tiếp! Xoài, bơ, cà chua thì có. Cam, nho, dâu tây phải chín sẵn mới hái. Bé xếp vào rổ nhé!',
          do: [['kinh', 'ro'], ...hien(['buc', 'ro1', 'ro2']), ['pose', 'bacbay', 'pointAt', [A + 0.6, 0.6], true], ['walk', 'noi', [A + 2.55, -0.05], [A + 1.8, 2.4], 1], ['walk', 'com', [A - 0.62, -0.95], [A + 0.2, 1.0], 1.3]],
          interactive: { type: 'drag', hint: '🧺 Rổ xanh: chín tiếp. Rổ cam: chín sẵn', focus: { target: [A + 0.85, 0.82, -1.15], yaw: 0, pitch: 15, dist: 2.5, fov: 41 }, settleMs: 700, items: XEP.map(([prop, , r, d]) => ({ prop, to: { at: r, d }, size: 66, goalSize: 54, grab: [0, 0.06, 0] })),
            onDone: [['emit', 'sparkle', { at: 'ro1', d: [0, 0.2, 0.1] }, { n: 10 }], ['emit', 'sparkle', { at: 'ro2', d: [0, 0.2, 0.1] }, { n: 10 }], ['pose', 'bacbay', 'clap', [A + 0.8, 3]]], doneText: '🥭 Đúng rổ hết rồi, giỏi quá!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Bác mới cắt cho nải chuối già còn xanh. Muốn mau chín thì cất vào đâu nhỉ? À, túi chỉ để đựng trái cây, đừng trùm lên đầu nha!',
          focus: { target: [A + 0.75, 0.69, -0.9], yaw: 0, pitch: 11, dist: 3.1, fov: 41, up: 0.03 },
          do: [...an(['buc', 'ro1', 'ro2', ...TRAICAY]), ...hien(['nai', 'tuiban', 'chinban']), ['call', 'mau', 'nai', 0], ['reset', 'nai'], ['reset', 'chinban'], ['show', 'chinban'], ['walk', 'com', [A - 0.55, -0.55], [A + 0.2, 1.6], 1.2], ['delay', 800, ['pose', 'com', 'pointAt', [A + 0.4, 0.8], true]], ['walk', 'cunbo', [A - 1.3, 0.0], [A + 0.2, 2], 1.3]],
          interactive: { type: 'pick', hint: '🍌 Chuối xanh cất vào...', options: ['Tủ lạnh thật lạnh', 'Túi giấy, kèm trái chín'], answer: 1, wrong: '🥶 Lạnh quá thì vỏ thâm mà không ngọt thêm. Chọn lại nhé!',
            onDone: [['put', 'nai', ban(0.62, 0.56, -0.115), [0, 0, 0], 600, 0.05], ['size', 'nai', 0.52, 600], ['delay', 640, ['put', 'nai', ban(0.62, 0.04, -0.115), [0, 0, 0], 420, 0]], ['delay', 1100, ['hide', 'nai']], ['delay', 1100, ['put', 'chinban', ban(0.62, 0.56, -0.06), [0, 0, 0], 560, 0.05]], ['delay', 1700, ['put', 'chinban', ban(0.62, 0.05, -0.06), [0, 0, 0], 380, 0]], ['delay', 2100, ['hide', 'chinban']], ...DONG('tuiban', 420).map((c) => ['delay', 2150, c]), ['delay', 2700, ['emit', 'sparkle', ban(0.62, 0.4, 0.1), { n: 12 }]]], doneText: '🛍️ Đúng rồi! Gấp miệng túi, để chỗ mát.' } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Mấy hôm sau, nải chuối vàng ươm, thơm lừng. Rửa tay xong, cả nhóm ngồi ăn chuối bác Bảy cắt lát. Bé trả lời hai câu để nhận Thẻ Bí Kíp nhé!',
          do: [...an(['tuiban', 'chinban', 'buc', 'ro1', 'ro2', ...TRAICAY]), ['reset', 'nai'], ['size', 'nai', 1, 0], ['show', 'nai'], ['call', 'mau', 'nai', 1], ['show', 'dia'], ['emit', 'sparkle', ban(0.05, 0.3, 0.1), { n: 12 }], ['pose', 'com', 'cheer', [A - 0.2, 4]], ['pose', 'doozie', 'cheer', [A + 3.6, 4]], ['pose', 'noi', 'cheer', [A + 2.4, 4]], ['pose', 'cunbo', 'cheer', [A - 0.8, 4]], ['pose', 'bacbay', 'wave', [A + 0.8, 4]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Trái chuối chín gửi gì cho bạn bên cạnh?', options: ['Một lớp sơn vàng', 'Khí báo chín ê-ti-len', 'Một thìa đường'], answer: 1, praise: '🎉 Đúng rồi! Khí ấy như lời nhắn: chín đi thôi!', hint: 'Nhớ những đốm vàng có cánh trong túi khổng lồ nhé!' },
            { q: 'Vì sao chuối chín lại ngọt?', options: ['Vì có ai rắc đường', 'Vì vỏ có màu vàng', 'Vì tinh bột thành đường'], answer: 2, praise: '🎉 Giỏi lắm! Chuỗi tinh bột rời ra thành hạt đường!', hint: 'Nhớ những chuỗi hạt trắng trong ruột chuối nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Chuối ngọt quá, khỏi cần sơn! Ơ, nghe nói có tô thạch dứa chờ hoài mà chẳng chịu đông. Hẹn bé chương sau, lốc cốc!',
          focus: { target: [A + 1.15, 0.86, -0.5], yaw: 0, pitch: 7, dist: 3.7, fov: 41, up: 0.05 },
          do: [['show', 'nai'], ['call', 'mau', 'nai', 1], ['show', 'dia'], ['walk', 'noi', [A + 1.55, -0.1], [A + 1.4, 3], 1.7], ['delay', 1000, ['pose', 'noi', 'cheer', [A + 1.4, 3], true]], ['delay', 3000, ['pose', 'noi', 'gasp', [A + 1.4, 3], true]], ['delay', 3100, ['rattle', 1300]], ['walk', 'doozie', [A + 2.65, -0.1], [A + 2.0, 2.8], 2.2], ['pose', 'com', 'clap', [A, 3]], ['pose', 'cunbo', 'cheer', [A - 0.6, 3]], ['delay', 1500, ['fx', [A + 1.2, 1.5, 0.2]]], ['delay', 1600, ['emit', 'confetti', [A + 1.2, 2.0, 0.1], { n: 26, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
