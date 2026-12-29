// Chương 27 · Hải âu lớn lướt gió ngàn cây số (vai có tấm gân giữ cánh; leo ngược gió, ngoặt, lao xuôi gió, ngoặt: mượn sức gió yếu dưới thấp, gió mạnh trên cao). Nguồn: facts/ch27.md
// Ba khu trên một lối ván: a trạm đo gió nhà vòm (x -12,5) · b sườn cỏ có tổ, nhìn ra biển (x 0) · c sân gió trước con sóng khổng lồ (x 12,5)
const A = -12.5, B = 0, C = 12.5;
// ── LƯỚT: mỗi khung hình đặt chim đúng đường lượn, tự nghiêng mình lúc ngoặt. ['call','luot',tên,kiểu,{…}]
const cl = (v, a, b) => Math.max(a, Math.min(b, v)), em = (t) => { t = cl(t, 0, 1); return t * t * (3 - 2 * t); }, lp = (a, b, t) => a + (b - a) * t, l3 = (a, b, t) => a.map((v, i) => lp(v, b[i], t));
const nrm = (v) => { const l = Math.hypot(...v) || 1; return v.map((x) => x / l); }, crs = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], dt3 = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const DE = 0.95, F0 = Math.PI + DE;   // F0 = chỗ thấp nhất, sát mặt sóng
const vong = (o, f) => [o.c[0] + o.r[0] * Math.cos(f), o.c[1] + o.r[1] * Math.cos(f - DE), o.c[2] + o.r[2] * Math.sin(f)];
function dangVong(o, f) {   // vị trí, hướng mũi, hướng lưng: nghiêng vào phía trong vòng
  const p = vong(o, f), q = vong(o, f + 0.02), d = nrm(q.map((v, i) => v - p[i])), g = o.g ?? 0.85, inn = [-(p[0] - o.c[0]) / o.r[0] * g, 1, -(p[2] - o.c[2]) / o.r[2] * g * 0.55], k = dt3(inn, d); return { p, d, u: nrm(inn.map((v, i) => v - d[i] * k)) };
}
const GO = [B + 0.72, 0.205, -2.60], SPA = 3.55, ST = new Map();
const VA = { c: [A + 0.5, 2.72, -5.0], r: [2.5, 0.42, 0.8], T: 9 }, VB = { c: [B + 0.5, 1.85, -5.0], r: [2.3, 0.62, 0.8], T: 7.5 }, VC = { c: [C, 1.42, -1.75], r: [1.55, 0.66, 0.55], T: 8 };
const MAT = { d: [0, 0, 1], u: [0, 1, 0] };   // quay mặt về phía bé
const KIEU = {
  vong: (t, o) => dangVong(o, F0 + 2 * Math.PI * (t / o.T + (o.dau || 0))),
  keo: (t, o, K) => dangVong(o, F0 + 2 * Math.PI * K),
  yen: (t, o) => ({ p: o.p, d: nrm(o.d), u: nrm(o.u) }),
  dau: (t, o) => { const k = em(t * 1000 / o.ms), e = 1 - k, P = (s) => { const a = 1 - s; return o.a.map((v, i) => a * a * v + 2 * a * s * o.m[i] + s * s * o.b[i]); }, p = P(k), h = P(Math.min(1, k + 0.03)), v = k < 0.97 ? nrm(h.map((x, i) => x - p[i])) : o.d, w = em((k - 0.55) / 0.42), d = nrm(l3(v, o.d, w)), U = nrm(l3([0.35 * e, 1, 0], o.u, w)), z = dt3(U, d); return { p, d, u: nrm(U.map((x, i) => x - d[i] * z)) }; },
};
const LOP = [[0.42, 0.16], [0.95, 0.32], [1.55, 0.62], [2.15, 1.0]];
function dat(e, s, q) { const { p, d, u } = s, r = crs(d, u), m = [d[0], u[0], r[0], d[1], u[1], r[1], d[2], u[2], r[2]], t = m[0] + m[4] + m[8]; let w, x, y, z;
  if (t > 0) { const S = Math.sqrt(t + 1) * 2; w = S / 4; x = (m[7] - m[5]) / S; y = (m[2] - m[6]) / S; z = (m[3] - m[1]) / S; } else if (m[0] > m[4] && m[0] > m[8]) { const S = Math.sqrt(1 + m[0] - m[4] - m[8]) * 2; w = (m[7] - m[5]) / S; x = S / 4; y = (m[1] + m[3]) / S; z = (m[2] + m[6]) / S; } else if (m[4] > m[8]) { const S = Math.sqrt(1 + m[4] - m[0] - m[8]) * 2; w = (m[2] - m[6]) / S; x = (m[1] + m[3]) / S; y = S / 4; z = (m[5] + m[7]) / S; } else { const S = Math.sqrt(1 + m[8] - m[0] - m[4]) * 2; w = (m[3] - m[1]) / S; x = (m[2] + m[6]) / S; y = (m[5] + m[7]) / S; z = S / 4; }
  q.set(x, y, z, w); e.setRotation(q); const g = e.getLocalScale().x * 0.120; e.setPosition(p[0] - u[0] * g, p[1] - u[1] * g, p[2] - u[2] * g); }   // p là giữa thân
function mo(world) {
  if (world.__luot) return; world.__luot = true; const up = world.onUpdate, ra = world.resetAll, rz = world.resetZone; let q = null, qc = 0; const xoa = (z) => { for (const k of [...ST.keys()]) if (!z || CHAPTER_SCRIPT.props[k].zone === z) ST.delete(k); };
  world.resetAll = () => { xoa(); ra(); }; world.resetZone = (z) => { xoa(z); rz(z); };
  world.onUpdate = (el, dt) => { up?.(el, dt); const W = world.props, kk = W.bi?.findOne?.((n) => n.__move)?.__move, K = cl(kk ? kk[0] : 0, 0, 1);
    for (const [k, s] of ST) { const e = W[k]; if (!e?.enabled) continue; q ||= e.getRotation().clone(); s.t += dt * (world.tempo ?? 1); dat(e, KIEU[s.kieu](s.t, s.o, K), q); }
    const G = W.gio; if (G?.enabled) for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) { const n = (G.__n ||= {})[`${i}${j}`] ||= G.findByName(`g${i}${j}`); if (!n) continue; const X = 2.6, u = ((el * LOP[i][1] / (2 * X) * 2.2 + j / 3 + i * 0.13) % 1 + 1) % 1; n.setLocalPosition(X - 2 * X * u, LOP[i][0], 0); const v = Math.max(0.01, Math.min(1, Math.min(u, 1 - u) * 7)); n.setLocalScale(v, v, v); }
    const H = W.chong; if (H?.enabled) { const n = H.__c ||= H.findByName('canh'), y = H.getPosition().y, sp = 25 + 560 * Math.pow(cl((y - 0.5) / 1.75, 0, 1), 1.4); qc = (qc + sp * dt) % 360; n?.setLocalEulerAngles(0, 0, qc); } };
}
const luot = (k, kieu, o = {}) => ['call', 'luot', k, kieu, o];
const bi = (v) => ['move', 'bi/thanh', [v, 0, 0], 0];
// chân co ra sau khi bay, buông xuống khi đậu
const co = (k, ms = 0) => ['A', 'B'].flatMap((s) => [['turn', `${k}/chan${s}`, [0, 0, -86], ms], ['turn', `${k}/ban${s}`, [0, 0, -66], ms]]), buong = (k, ms = 0) => ['A', 'B'].flatMap((s) => [['turn', `${k}/chan${s}`, [0, 0, 0], ms], ['turn', `${k}/ban${s}`, [0, 0, 0], ms]]);
const CANH = [['vaiA', [0, -58, 0]], ['khA', [0, 122, 0]], ['coA', [0, -136, 0]], ['vaiB', [0, 58, 0]], ['khB', [0, -122, 0]], ['coB', [0, 136, 0]]];   // cánh gập ba khúc
const gap = (k) => CANH.map(([j, r]) => ['turn', `${k}/${j}`, r, 0]), dang = (k, ms = 0) => CANH.map(([j]) => ['turn', `${k}/${j}`, [0, 0, 0], ms]);
const rung = (k, a = 1.6, hz = 0.5) => [['flap', `${k}/vaiA`, 'x', -a, hz], ['flap', `${k}/vaiB`, 'x', a, hz]], vo = (k, at) => [['delay', at, ['turn', `${k}/khA`, [-9, 0, 0], 10]], ['delay', at, ['flap', `${k}/vaiA`, 'x', -30, 1.25]], ['delay', at, ['flap', `${k}/vaiB`, 'x', 30, 1.25]], ['delay', at + 780, ['turn', `${k}/khA`, [0, 0, 0], 10]], ['delay', at + 780, ['flap', `${k}/vaiA`, 'x', -1.2, 0.5]], ['delay', at + 780, ['flap', `${k}/vaiB`, 'x', 1.2, 0.5]]];
const ngo = (k, ph = 0) => [['flap', `${k}/dau`, 'y', 20, 0.13, ph], ['flap', `${k}/co2`, 'z', 4, 0.22, ph], ['bob', `${k}/than`, [0, 0.0014, 0], 0.35, ph]];
const gioThoi = [['spin', 'choc', 'y', 420], ['flap', 'tuia', 'y', 14, 0.9], ['flap', 'tuib', 'y', 12, 1.0], ['flap', 'tuic', 'y', 12, 0.8, 0.3], ['bob', 'bong', [0.16, 0.08, 0], 0.16]];
const songVo = [['bob', 'song/r1', [0.16, 0.030, 0], 0.22], ['bob', 'song/r2', [-0.18, 0.026, 0], 0.27, 0.3], ['bob', 'song/r3', [0.15, 0.020, 0], 0.32, 0.6]];
const khan = [['hold', 'com', 'khan1'], ['hold', 'doozie', 'khan2']];
// ── Khung hình
const BANG = { target: [A + 3.28, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const BIEN = { target: [B + 0.5, 1.42, -4.2], yaw: 0, pitch: 3, dist: 6.4, fov: 41, up: 0.03 };
const DO = { target: [B + 0.72, 0.80, -1.1], yaw: 0, pitch: 9, dist: 13.0, fov: 13.4, up: 0.05 };
const TO = { target: [C + 0.15, 1.38, -1.75], yaw: 0, pitch: 8, dist: 5.0, fov: 41, up: 0.02 };
const CANHTO = { target: [C + 0.0, 1.26, -1.75], yaw: 0, pitch: 12, dist: 4.1, fov: 41, up: 0.02 };
const GIUA = { p: [C, 1.38, -1.70], d: [0.42, -0.26, 0.87], u: [0.02, 0.88, 0.47] };   // chim khổng lồ nghiêng về phía bé, thấy cả lưng cánh
const LEN = [...khan, ...songVo, ...gioThoi, ['show', 'bigha'], ...co('bigha')];
const YT = 0.36, ZT = 0.52, XT = [B + 0.03, B + 0.72, B + 1.41];   // ba cây gậy một mét trên tay ba bạn
export const CHAPTER_SCRIPT = {
  n: 27, id: 'dongvatla-ch27', v: 2, icon: '🌬️', title: 'Hải âu lớn lướt gió ngàn cây số',
  lesson: 'Hải âu lớn có gân vai giữ cánh, mượn sức gió mà lướt thật xa. Việc dài thì mình cũng chia sức, nghỉ đúng lúc nhé!',
  cast: [['gionam', 'Cô Gió Nam', 1.14]],
  calls: { luot: ({ world }, k, kieu, o) => { mo(world); const e = world.props[k]; if (e) { ST.set(k, { kieu, o, t: 0 }); } }, thoi: ({ world }, k) => { ST.delete(k); } },
  props: {
    khan1: { zone: 'a', first: true, at: [A - 0.1, 0.4, 0.2], hold: { socket: 'FRONT', offset: [0, 0.066, 0.004], mang: true } },
    khan2: { zone: 'a', first: true, at: [A + 1.0, 0.4, 0.1], hold: { socket: 'FRONT', offset: [0, 0.158, 0.012] } },
    choc: { zone: 'a', at: 'choc', scale: 1.1 }, tuia: { zone: 'a', model: 'tuigio', at: 'tui', scale: 1.1 }, bong: { zone: 'a', at: [A + 4.7, 1.95, -3.6], scale: 1.0 },
    xaa: { zone: 'a', model: 'haiau', scale: 3.0, at: [A, 2, -5.6], hidden: true, first: true },
    thiep: { zone: 'a', at: [A + 1.45, 0.7, 0.80], scale: 1.6, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.03, 0.36] } },
    phao: { zone: 'a', at: [A + 2.05, 0.02, 0.66], rot: [-6, 12, 0], hidden: true },
    hoada: { zone: 'a', at: [A + 2.72, 0.50, -1.60], rot: [0, 10, 0], scale: 1.25, hidden: true },
    ngoi: { zone: 'b', model: 'haiaungoi', scale: SPA, at: 'to', rot: [0, -18, 0], first: true }, non: { zone: 'b', scale: 3.0, at: 'ton', rot: [0, -150, 0] },
    xab: { zone: 'b', model: 'haiau', scale: 3.0, at: [B, 2, -5.6], first: true }, dau: { zone: 'b', model: 'haiau', scale: SPA, at: GO, rot: [0, -90, 0], hidden: true, first: true },
    so1: { zone: 'b', at: [B + 1.75, 1.72, -3.4], hidden: true, scale: 1.3 }, so2: { zone: 'b', at: [B + 1.8, 1.72, -3.4], hidden: true, scale: 1.3 },
    thanh1: { zone: 'b', scale: 0.958, at: [B - 0.9, 0.16, 0.95], rot: [0, 8, 0] }, thanh2: { zone: 'b', scale: 0.958, at: [B - 0.85, 0.09, 1.05], rot: [0, -4, 0] }, thanh3: { zone: 'b', scale: 0.958, at: [B - 0.8, 0.03, 1.15], rot: [0, 5, 0] },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] }, tuib: { zone: 'c', model: 'tuigio', at: 'tuic', scale: 1.1 }, tuic: { zone: 'c', model: 'tuigio', at: 'tuid', scale: 1.1 },
    song: { zone: 'c', at: 'be', first: true }, gio: { zone: 'c', at: [C, 0, -2.75], hidden: true, first: true }, vong: { zone: 'c', at: VC.c, hidden: true, off: ['leo', 'ngoat1', 'lao', 'ngoat2'] },
    bigha: { zone: 'c', model: 'haiau', scale: 3.85, at: [C, 1.0, -1.7], hidden: true, first: true }, gan: { zone: 'c', scale: 3.85, at: [C, 1.0, -1.7], hidden: true, first: true },
    chong: { zone: 'c', at: [C - 1.15, 0.52, -1.45], rot: [0, 14, 0], scale: 1.0, hidden: true }, nghi: { zone: 'c', model: 'haiaungoi', scale: 4.4, at: [C + 0.1, 0.20, -1.62], rot: [0, -20, 0], hidden: true, first: true },
    bi: { zone: 'c', model: 'thanh1', at: [C, -6, -1.7], first: true },
  },
  flocks: [{ model: 'chim', at: [A + 3, 4.6, -16], r: [9, 0.5, 2], n: 4, v: 0.7, s: 1.4, kind: 'fly' }, { model: 'chim', at: [C - 2, 5.0, -17], r: [9, 0.5, 2], n: 4, v: 0.6, s: 1.4, kind: 'fly', ph: 2 }],
  dress: [['duongXi', -16.6, 1.26, 11, 0.8], ['duongXi', -8.3, 1.28, 6, 0.85], ['duongXi', -4.2, 1.3, -22, 0.8], ['duongXi', 4.4, 1.27, -30, 0.8], ['duongXi', 8.8, 1.3, -28, 0.8], ['duongXi', 16.5, 1.27, 20, 0.85]],
  butterflies: [],
  scenes: [
    { id: 's1', title: 'Hòn đảo gió', zone: 'a', light: 'cloudy',
      camera: { target: [A + 0.5, 1.22, -0.5], yaw: 0, pitch: 5, dist: 6.4, fov: 41 }, close: { target: [A + 0.3, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.3, fov: 41 },
      startActors: { cunkl: { x: A - 1.7, z: 0.35, yaw: 25 }, com: { x: A - 0.95, z: 0.05, yaw: 14 }, vet: { x: A - 0.15, z: 0.35, yaw: 8 }, doozie: { x: A + 0.65, z: 0.05, yaw: -10 }, gionam: { x: A + 2.15, z: -0.45, yaw: -20 } },
      setup: [...khan, ...gioThoi, ['show', 'xaa'], ...co('xaa'), ...rung('xaa'), luot('xaa', 'vong', VA)],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Vù... vù! Xe Tin Nóng dừng trên một hòn đảo nhỏ giữa Nam Đại Dương, nơi gió thổi suốt ngày. Cô Gió Nam đo gió ra đón cả đội.',
          do: [['sfx', 'wind'], ['pose', 'gionam', 'wave', [A + 1.6, 3]], ['delay', 1300, ['pose', 'com', 'wave', [A - 0.6, 2]]], ['delay', 1900, ['pose', 'doozie', 'wave', [A + 1.2, 2]]], ['delay', 2600, ['sfx', 'wind']]] },
        { voice: 'gionam', speaker: 'Cô Gió Nam', text: 'Quấn khăn cho ấm, giữ chặt mũ nhé các cháu! Hôm nay chong chóng đo gió của cô quay tít thò lò rồi kìa.',
          focus: { target: [A + 0.35, 1.18, -0.6], yaw: 0, pitch: 4, dist: 5.5, fov: 41, up: 0.05 },
          do: [['walk', 'gionam', [A + 1.55, -0.30], [A + 1.3, 3], 1.3], ['delay', 900, ['pose', 'gionam', 'pointAt', [A + 0.9, 1.4], true]], ['delay', 700, ['sfx', 'wind']], ['delay', 1500, ['bay', 1800]], ['delay', 1500, ['walk', 'vet', [A - 0.42, 0.55], [A - 0.2, 4], 1.2]], ['delay', 2600, ['xu', 1200]], ['delay', 1800, ['pose', 'doozie', 'gasp', [A + 0.6, 3]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ngoài biển kìa! Một bạn chim trắng to ơi là to, cứ dang cánh mà lướt. Tớ chờ hoài chưa thấy vỗ cái nào!',
          focus: { target: [A + 0.45, 1.26, -0.5], yaw: 0, pitch: 3, dist: 5.8, fov: 41, up: 0.05 },
          do: [luot('xaa', 'vong', { ...VA, dau: 0.12 }), ['walk', 'doozie', [A + 0.75, 0.25], [A + 0.6, 3], 1.4], ['walk', 'vet', [A - 0.45, 0.5], [A - 0.1, 3], 1.4], ['walk', 'gionam', [A + 2.3, -0.4], [A + 1.6, 3], 1.4], ['delay', 1000, ['pose', 'doozie', 'pointAt', [A + 0.3, 1.8], true]], ['delay', 1500, ['pose', 'com', 'gasp', [A - 0.6, 2]]], ['sfx', 'wind', 0.7]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Để tớ nhìn kỹ đã... Thôi chết! Tin nóng đây: bay mãi thế kia thì mỏi cánh, sắp rơi tõm rồi! Ai có phao không?',
          focus: BANG,
          do: [['walk', 'vet', [A + 2.82, 0.05], [A + 3.1, 3], 2.8], ['walk', 'gionam', [A + 1.75, -0.60], [A + 2.4, 2], 1.3], ['walk', 'cunkl', [A + 0.75, 0.35], [A + 2.2, 3], 2.2], ['walk', 'com', [A - 0.2, 0.55], [A + 2.2, 3], 2.0], ['delay', 1800, ['pose', 'vet', 'pointAt', [A + 3.5, 0.9], true]], ['delay', 2100, ['kinh', 've']], ['delay', 3700, ['loa', 2600, [A + 2.9, 4]]], ['delay', 4300, ['show', 'phao']], ['delay', 4300, ['size', 'phao', 1.15, 400, 0.1]], ['delay', 4300, ['sfx', 'pop']]] },
        { voice: 'com', speaker: 'Cốm', text: 'Khoan, có bưu thiếp cho cậu này! "Bạn đã đếm xem chim vỗ cánh mấy lần chưa?" Lại ký tên bằng quả bóng tròn phủ đầy vảy!',
          focus: { target: [A + 1.35, 0.98, -0.2], yaw: 0, pitch: 4, dist: 4.0, fov: 41, up: 0.05 },
          do: [['show', 'phao'], ['size', 'phao', 1.15, 0], ['walk', 'com', [A + 1.45, 0.45], [A + 1.5, 4], 2.2], ['walk', 'cunkl', [A + 0.72, 0.35], [A + 1.2, 3], 1.6], ['walk', 'doozie', [A - 0.05, 0.15], [A + 0.8, 3], 1.6], ['walk', 'gionam', [A + 2.45, -0.62], [A + 1.6, 3], 1.4], ['walk', 'vet', [A + 2.72, 0.35], [A + 2.0, 3], 1.4], ['delay', 900, ['hold', 'com', 'thiep']], ['delay', 950, ['pose', 'com', 'holdShow', [A + 1.5, 4], true]], ['delay', 1000, ['sfx', 'ding', 0.6]], ['delay', 1200, ['emit', 'sparkle', 'thiep', { n: 7 }]], ['delay', 4200, ['pose', 'cunkl', 'gasp', [A + 1.0, 3]]], ['delay', 3200, ['xu', 1400]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Hỏi hay quá, đếm xong rồi hãy báo tin. Cô Gió Nam ơi, mình ra sườn đồi ngắm cho rõ được không ạ?',
          do: [['drop', 'com'], ['hide', 'thiep'], ['pose', 'com', 'idle', [A + 1.2, 3]], ['walk', 'cunkl', [A + 0.72, 0.55], [A + 1.0, 4], 1.4], ['walk', 'gionam', [A + 2.1, -0.35], [A + 1.4, 3], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A + 1.0, 4], true]], ['delay', 3000, ['pose', 'gionam', 'cheer', [A + 1.6, 3]]], ['delay', 3300, ['pose', 'com', 'cheer', [A + 1.2, 3]]]] },
      ] },
    { id: 's2', title: 'Sườn đồi có tổ chim', zone: 'b', light: 'day', carry: ['khan1', 'khan2'],
      camera: { target: [B + 0.2, 1.18, -0.7], yaw: 0, pitch: 5, dist: 6.3, fov: 41 }, close: { target: [B - 0.2, 0.92, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cunkl: { x: B - 2.9, z: 0.35, yaw: 35 }, gionam: { x: B - 0.62, z: -0.15, yaw: -15 }, vet: { x: B + 0.35, z: 0.40, yaw: -5 }, com: { x: B + 1.35, z: 0.1, yaw: -20 }, doozie: { x: B + 2.1, z: 0.3, yaw: -28 } },
      setup: [...khan, ...ngo('ngoi'), ['flap', 'non/dau', 'y', 24, 0.2], ['show', 'xab'], ...co('xab'), ...rung('xab'), luot('xab', 'vong', VB)],
      beats: [
        { voice: 'gionam', speaker: 'Cô Gió Nam', text: 'Hải âu lớn đấy các cháu. Bạn trên gò cỏ đang ấp một quả trứng, bố với mẹ thay phiên nhau. Mình đi trên lối ván, nói khẽ thôi nhé.',
          focus: { target: [B - 1.0, 0.92, -1.4], yaw: 0, pitch: 5, dist: 4.4, fov: 41, up: 0.04 },
          do: [['walk', 'vet', [B + 0.35, 0.30], [B - 0.6, 2], 1.2], ['delay', 500, ['pose', 'gionam', 'pointAt', [B - 1.1, 1.2], true]], ['delay', 1800, ['pose', 'vet', 'inspectGlasses', [B - 0.2, 2]]], ['delay', 2400, ['pose', 'com', 'gasp', [B + 0.8, 2]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Một bạn khác đang lướt ngoài khơi kìa. Bé bấm giờ đi, rồi cùng Cún đếm xem bạn ấy vỗ cánh mấy lần!',
          focus: BIEN, do: [['hide', 'so1'], ['hide', 'so2'], ['walk', 'gionam', [B - 3.55, 0.1], [B - 2, 0], 1.6], ['walk', 'cunkl', [B - 4.2, 0.4], [B - 2, 0], 1.6], luot('xab', 'vong', VB)],
          interactive: { type: 'button', label: '⏱️ Bấm giờ rồi đếm', runningText: '👀 Nhìn đôi cánh nhé...', doneText: '✌️ Lâu thế mà chỉ vỗ hai lần!', ms: 10500, focus: BIEN, do: [luot('xab', 'vong', { ...VB, dau: 0.02 }), ['sfx', 'click'], ...vo('xab', 1500), ['delay', 1700, ['show', 'so1']], ['delay', 1700, ['size', 'so1', 1.3, 450, 0.1]], ['delay', 1700, ['sfx', 'pop']], ['delay', 4200, ['sfx', 'click']], ...vo('xab', 8000), ['delay', 8180, ['hide', 'so1']], ['delay', 8200, ['show', 'so2']], ['delay', 8200, ['size', 'so2', 1.3, 450, 0.1]], ['delay', 8200, ['sfx', 'pop']], ['delay', 5200, ['sfx', 'wind', 0.7]]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Vậy là có vỗ, chỉ là hiếm lắm! Ơ, bạn ấy đáp xuống gò rồi. Đôi cánh kia dài cỡ nào nhỉ?',
          focus: { target: [B + 0.75, 0.98, -1.5], yaw: 0, pitch: 5, dist: 5.4, fov: 41, up: 0.03 },
          do: [['hide', 'so1'], ['hide', 'so2'], ['hide', 'xab'], ['show', 'dau'], ...co('dau'), luot('dau', 'dau', { ms: 3000, a: [B + 5.6, 2.4, -6.0], m: [B + 2.4, 0.9, -5.2], b: [GO[0], GO[1] + 0.426, GO[2]], ...MAT }), ...rung('dau', 2.5, 0.8), ['delay', 1900, ['turn', 'dau/chanA', [0, 0, 0], 700]], ['delay', 1900, ['turn', 'dau/chanB', [0, 0, 0], 700]], ['delay', 1900, ['turn', 'dau/banA', [0, 0, 0], 700]], ['delay', 1900, ['turn', 'dau/banB', [0, 0, 0], 700]], ['sfx', 'whoosh'], ['delay', 3000, ['sfx', 'step', 0.5]], ['walk', 'gionam', [B - 1.15, -0.15], [B - 0.2, 3], 1.4], ['walk', 'vet', [B - 0.35, 0.45], [B + 0.3, 3], 1.4], ['delay', 1500, ['pose', 'vet', 'pointAt', [B + 0.5, 1.6], true]], ['delay', 2400, ['pose', 'doozie', 'gasp', [B + 1.6, 2]]]] },
        { voice: 'gionam', speaker: 'Cô Gió Nam', text: 'Mình không lại gần đo bạn ấy đâu. Mỗi cây gậy này dài một mét. Bé kéo từng cây lên trước ngực ba bạn, rồi ngắm thẳng lên gò nhé!',
          focus: DO, do: [['hide', 'xab'], ['show', 'dau'], ...buong('dau'), luot('dau', 'yen', { p: [GO[0], GO[1] + 0.426, GO[2]], ...MAT }), ...rung('dau', 2.5, 0.5), ['walk', 'com', [XT[0], 0.30], [XT[0], 4], 1.8, 'holdShow'], ['walk', 'cunkl', [XT[1], 0.30], [XT[1], 4], 2.6, 'holdShow'], ['walk', 'doozie', [XT[2], 0.30], [XT[2], 4], 1.6, 'holdShow'], ['walk', 'gionam', [B + 2.35, 0.10], [B + 1.8, 3], 1.9], ['walk', 'vet', [B - 1.0, 0.45], [B - 0.5, 3], 1.8]],
          interactive: { type: 'drag', hint: '📏 Kéo ba cây gậy xếp nối nhau', focus: DO, seq: true, items: [{ prop: 'thanh1', to: [XT[0], YT, ZT], rot: [0, 0, 0], size: 84, do: [['sfx', 'pop']] }, { prop: 'thanh2', to: [XT[1], YT, ZT], rot: [0, 0, 0], size: 84, do: [['sfx', 'pop']] }, { prop: 'thanh3', to: [XT[2], YT, ZT], rot: [0, 0, 0], size: 84, do: [['sfx', 'pop']] }], settleMs: 900, doneText: '📏 Ba mét, mà đầu cánh vẫn thò ra!', onDone: [['fx', { at: 'dau', d: [0, 0.7, 0.2] }], ['sfx', 'ding']] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Trời ơi, ba đứa mình đứng thành hàng mới gần bằng đôi cánh của một bạn chim! Cánh dài, mà lại hẹp nữa.',
          focus: { ...DO, fov: 12.4 }, do: [...XT.map((x, i) => ['put', `thanh${i + 1}`, [x, YT, ZT], [0, 0, 0], 0]), ['pose', 'com', 'holdShow', [XT[0], 4]], ['pose', 'cunkl', 'holdShow', [XT[1], 4]], ['pose', 'doozie', 'holdShow', [XT[2], 4], true], ['delay', 1200, ['pose', 'vet', 'gasp', [B - 0.7, 3]]], ['delay', 2500, ['pose', 'gionam', 'clap', [B + 1.9, 3]]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Đôi cánh dài thế, dang suốt ngày suốt đêm mà vai không mỏi sao? Tớ phải soi thật kỹ mới được!',
          focus: { target: [B + 1.2, 0.86, -0.9], yaw: 0, pitch: 5, dist: 4.4, fov: 41, up: 0.05 },
          do: [['hide', 'thanh1'], ['hide', 'thanh2'], ['hide', 'thanh3'], ['pose', 'com', 'idle', [XT[0], 4]], ['pose', 'cunkl', 'idle', [XT[1], 4]], ['walk', 'cunkl', [B + 0.2, 0.35], [B + 1.4, 3], 1.6], ['walk', 'com', [B - 0.5, 0.2], [B + 1.2, 3], 1.6], ['walk', 'gionam', [B + 3.1, -0.1], [B + 1.8, 3], 1.4], ['pose', 'doozie', 'idle', [XT[2], 4]], ['walk', 'doozie', [B + 2.2, 0.3], [B + 1.6, 3], 1.6], ['walk', 'vet', [B + 1.35, 0.50], [B + 1.4, 4], 1.8], ['delay', 1200, ['pose', 'vet', 'inspectGlasses', [B + 1.5, 4], true]], ['delay', 3000, ['bay', 1500]], ['delay', 3200, ['pose', 'com', 'cheer', [B + 0.6, 3]]]] },
      ] },
    { id: 's3', title: 'Sân gió', zone: 'c', light: 'morning', carry: ['khan1', 'khan2'],
      camera: { target: [C + 0.0, 1.32, -0.7], yaw: 0, pitch: 5, dist: 6.7, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.55, z: 0.15, yaw: 18 }, doozie: { x: C - 1.55, z: 0.35, yaw: 15 }, com: { x: C + 1.55, z: 0.35, yaw: -22 }, gionam: { x: C + 2.75, z: -0.35, yaw: -28 }, cunkl: { x: C + 3.45, z: 0.35, yaw: -36 } },
      setup: [...khan, ...songVo, ...gioThoi, ['hide', 'bigha']],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ, tớ xoay đúng đầu rồi nhé! Quác quác, mời một bạn hải âu mô hình, to lên, to lên nào!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 2.1, 2]], ['delay', 900, ['loa', 2400, [C - 1.7, 3]]], ['delay', 2150, luot('bigha', 'yen', GIUA)], ['delay', 2150, ['show', 'bigha']], ...co('bigha'), ['delay', 2200, ['size', 'bigha', 1, 1500, 0.05]], ...rung('bigha', 2.2, 0.35), ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3300, ['fx', { at: 'be', d: [0, 1.2, 0.5] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 1.1, 2]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 1.1, 2]]], ['delay', 3000, ['sfx', 'wind']]] },
        { voice: 'gionam', speaker: 'Cô Gió Nam', text: 'Cánh hải âu gập được làm ba khúc. Dang hết cỡ thì tấm gân ở vai giữ lại, cơ khỏi phải gồng. Bé giữ nút cho cánh dang ra nhé!',
          focus: CANHTO, do: [...LEN, ['size', 'bigha', 1, 0], luot('bigha', 'yen', GIUA), ['flap', 'bigha/vaiA', 'x', 0], ['flap', 'bigha/vaiB', 'x', 0], ...gap('bigha'), ['hide', 'gan'], ['walk', 'doozie', [C + 3.80, 0.40], [C + 1, -1], 3.0], ['walk', 'vet', [C - 4.75, 0.1], [C - 1, -1], 1.8], ['walk', 'cunkl', [C + 5.1, 0.4], [C + 1, -1], 1.8], ['walk', 'gionam', [C + 3.12, -0.80], [C + 2.2, 1.5], 1.5], ['walk', 'com', [C + 4.45, 0.35], [C + 1, -1], 1.8]],
          interactive: { type: 'hold', label: '👇 Giữ để dang cánh', hint: '🔒 Dang tới khi gân giữ', window: [0.62, 0.92], ms: 2800, focus: CANHTO, drive: CANH.map(([j, r]) => ['turn', `bigha/${j}`, [0, 0, 0], r]), early: '🙂 Cánh chưa dang hết, giữ thêm nhé!', late: '😮 Căng quá rồi, thử lại nhé!', doneText: '🔒 Cách! Gân vai giữ cánh rồi!', onDone: [...dang('bigha', 250), luot('gan', 'yen', GIUA), ['show', 'gan'], ['size', 'gan', 1, 500, 0.3], ['glow', 'gan', 0.3, 500, 0], ['sfx', 'click'], ['sfx', 'ding'], ['emit', 'sparkle', { at: 'be', d: [0, 1.4, 0.4] }, { n: 14, area: [0.5, 0.1, 0.1] }]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Vai khỏi mỏi rồi, nhưng lấy sức đâu mà bay xa? Bé kéo chong chóng từ mặt sóng lên cao, xem chỗ nào gió mạnh hơn!',
          focus: TO, do: [['hide', 'gan'], ...LEN, ...dang('bigha'), ...rung('bigha'), ['size', 'bigha', 0.60, 700], luot('bigha', 'yen', { p: [C + 1.15, 1.78, -1.75], d: [0.86, 0.05, 0.5], u: [-0.12, 0.9, 0.42] }), ['show', 'chong'], ['show', 'gio'], ['sfx', 'wind'], ['walk', 'doozie', [C + 3.80, 0.40], [C + 1, -1], 3.0], ['walk', 'vet', [C - 4.75, 0.1], [C - 1, -1], 1.8], ['walk', 'cunkl', [C + 5.1, 0.4], [C + 1, -1], 1.8], ['walk', 'com', [C + 3.12, -0.75], [C + 2.2, 1.5], 1.8], ['walk', 'gionam', [C + 4.3, 0.1], [C + 1, -1], 1.5]],
          interactive: { type: 'slider', hint: '🌬️ Kéo chong chóng lên cao dần', from: '🌊', to: '☁️', focus: TO, drive: [['move', 'chong', [0, 1.62, 0], [0, 0, 0]]], steps: [{ at: 0.05, hint: '🌊 Sát sóng: quay lờ đờ' }, { at: 0.5, hint: '🌬️ Lên nữa: quay nhanh hơn', do: [['sfx', 'wind', 0.7]] }, { at: 0.85, hint: '💨 Trên cao: quay tít!', do: [['sfx', 'whoosh', 0.7]] }], doneText: '💨 Càng lên cao, gió càng mạnh!', onDone: [['sfx', 'wind']] } },
        { voice: 'gionam', speaker: 'Cô Gió Nam', text: 'Bí quyết nằm ở chỗ gió chênh nhau! Bé kéo cho bạn ấy leo lên ngược gió, ngoặt trên cao, lao xuống xuôi gió, rồi ngoặt sát mặt sóng.',
          focus: TO, do: [['hide', 'gan'], ['hide', 'chong'], ...LEN, ...dang('bigha'), ...rung('bigha', 1.2), ['size', 'bigha', 0.60, 0], ['show', 'gio'], ['show', 'vong'], ...['leo', 'ngoat1', 'lao', 'ngoat2'].map((k) => ['hide', `vong/${k}`]), bi(0), luot('bigha', 'keo', VC), ['walk', 'doozie', [C + 3.80, 0.40], [C + 1, -1], 3.0], ['walk', 'vet', [C - 4.75, 0.1], [C - 1, -1], 1.8], ['walk', 'cunkl', [C + 5.1, 0.4], [C + 1, -1], 1.8], ['walk', 'gionam', [C + 3.12, -0.80], [C + 2.2, 1.5], 1.5], ['walk', 'com', [C + 4.45, 0.35], [C + 1, -1], 1.8]],
          interactive: { type: 'slider', hint: '🟠 Leo lên, ngược gió', from: '🌊', to: '🔁', focus: TO, drive: [['move', 'bi/thanh', [1, 0, 0], [0, 0, 0]]], steps: [{ at: 0.05, do: [['sfx', 'wind', 0.7]] }, { at: 0.30, hint: '🟡 Ngoặt trên cao, gió mạnh', do: [['show', 'vong/leo'], ['sfx', 'whoosh', 0.6]] }, { at: 0.54, hint: '🔵 Lao xuống, xuôi gió', do: [['show', 'vong/ngoat1'], ['sfx', 'whoosh']] }, { at: 0.80, hint: '🟡 Ngoặt sát mặt sóng', do: [['show', 'vong/lao'], ['sfx', 'splash', 0.5], ['emit', 'spray', { at: 'be', d: [-1.3, 0.3, -0.2] }, { n: 10, area: [0.3, 0.05, 0.1] }]] }], goal: 0.96, doneText: '🔁 Trọn một vòng, khỏi vỗ cánh!', onDone: [['show', 'vong/ngoat2'], luot('bigha', 'vong', VC), ['fx', { at: 'be', d: [0, 1.6, 0.4] }]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Leo, ngoặt, lao, ngoặt! Vòng nào cũng mượn thêm được sức gió, nên bạn ấy đi cả ngàn cây số mà ít tốn sức ghê!',
          focus: TO, do: [['hide', 'gan'], ['hide', 'chong'], ...LEN, ...dang('bigha'), ...rung('bigha', 1.2), ['size', 'bigha', 0.60, 0], ['show', 'gio'], ['show', 'vong'], ...['leo', 'ngoat1', 'lao', 'ngoat2'].map((k) => ['show', `vong/${k}`]), luot('bigha', 'vong', { ...VC, T: 6.5 }), ['walk', 'gionam', [C + 4.3, 0.1], [C + 1, -1], 1.5], ['walk', 'com', [C + 4.45, 0.40], [C + 1, -1], 1.8], ['walk', 'doozie', [C + 3.12, -0.75], [C + 2.2, 1.5], 1.8], ['delay', 2600, ['pose', 'doozie', 'cheer', [C + 2.2, 1.5], true]], ['sfx', 'wind'], ['delay', 2600, ['sfx', 'whoosh', 0.6]], ['delay', 5000, ['sfx', 'whoosh', 0.6]]] },
        { voice: 'gionam', speaker: 'Cô Gió Nam', text: 'Hôm nào biển lặng gió thì hết chỗ mượn sức. Bạn ấy phải vỗ cánh, hoặc đậu xuống mặt biển nghỉ một lát, chờ gió về.',
          focus: { target: [C + 0.75, 1.02, -1.2], yaw: 0, pitch: 7, dist: 4.4, fov: 41, up: 0.04 },
          do: [['hide', 'vong'], ['hide', 'gio'], ['hide', 'bigha'], ['show', 'nghi'], ['size', 'nghi', 1, 700, 0.3], ...ngo('nghi'), ['bob', 'nghi', [0.04, 0.035, 0], 0.25], ['bob', 'song/r1', [0.05, 0.012, 0], 0.16], ['bob', 'song/r2', [-0.05, 0.010, 0], 0.16, 0.3], ['bob', 'song/r3', [0.05, 0.008, 0], 0.16, 0.6], ['sfx', 'splash', 0.6], ...['tuib', 'tuic'].flatMap((k) => [['flap', k, 'y', 0], ['turn', k, [0, 0, 74], 1200]]), ['walk', 'doozie', [C + 3.75, 0.35], [C, 3], 1.8], ['walk', 'gionam', [C + 2.1, -0.05], [C + 1.8, 3], 1.4], ['delay', 1200, ['pose', 'gionam', 'pointAt', [C + 1.3, 1.4], true]], ['walk', 'com', [C + 2.95, 0.35], [C + 1.6, 2], 1.6]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ra vậy! Vai có gân giữ cánh, đường bay thì mượn sức gió, mệt lại còn biết nghỉ. Ai mà rơi! Đính chính, đính chính!',
          focus: { target: [C - 1.0, 1.06, -0.9], yaw: 0, pitch: 6, dist: 4.9, fov: 41, up: 0.04 },
          do: [...songVo, ['show', 'nghi'], ...ngo('nghi'), ['walk', 'vet', [C - 1.95, 0.5], [C - 1.6, 4], 1.5], ['walk', 'com', [C - 0.35, 0.35], [C - 1.0, 3], 2.4], ['walk', 'doozie', [C + 0.60, 0.35], [C - 0.6, 3], 2.4], ['delay', 700, ['xu', 1200]], ['delay', 2900, ['loa', 2400, [C - 1.6, 4]]], ['delay', 2800, ['pose', 'doozie', 'clap', [C - 1.0, 3]]], ['delay', 3000, ['pose', 'com', 'clap', [C + 0.2, 3]]]] },
      ] },
    { id: 's4', title: 'Bản tin gió chiều', zone: 'a', light: 'golden', carry: ['khan1', 'khan2'],
      camera: { target: [A + 1.35, 1.20, -0.5], yaw: 0, pitch: 5, dist: 6.3, fov: 41 }, close: { target: [A + 1.6, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { doozie: { x: A - 0.1, z: 0.1, yaw: 22 }, cunkl: { x: A + 0.8, z: 0.4, yaw: 20 }, com: { x: A + 1.52, z: 0.25, yaw: 12 }, gionam: { x: A + 2.32, z: -0.70, yaw: 5 }, vet: { x: A + 2.72, z: 0.15, yaw: 10 } },
      setup: [...khan, ...gioThoi, ['hide', 'phao'], ['hide', 'thiep'], ['hide', 'hoada'], ['show', 'xaa'], ...co('xaa'), ...rung('xaa'), luot('xaa', 'vong', { ...VA, dau: 0.3 })],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Bạn thính giả nhắc đúng ghê, chịu khó đếm là ra ngay! Bé vuốt miếng lau, xóa dòng tin hấp tấp giúp tớ với nhé!',
          do: [['pose', 'vet', 'pointAt', [A + 3.5, 0.9], true], ['delay', 800, ['pose', 'com', 'clap', [A + 1.9, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin đã kiểm chứng đây!', onDone: [['pose', 'vet', 'cheer', [A + 2.8, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Còn dòng tít nữa! Bé chạm vào chỗ chưa đúng, rồi thay bằng bí quyết của bạn hải âu nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A + 2.0, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Hải âu lớn', 'bay rất lâu', 'sẽ mỏi mà rơi'], wrongPart: 2, options: ['nhờ mượn sức gió', 'nhờ có động cơ'], answer: 0, wrong: '🤔 Nhớ vòng lượn trên sóng nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'gionam', speaker: 'Cô Gió Nam', text: 'Ngoài khơi, nhiều tàu cá treo dây màu phấp phới để chim tránh xa lưỡi câu. Còn mình thì giữ kỹ rác nhựa, đừng để gió cuốn ra biển!',
          focus: { target: [A + 0.85, 1.10, -0.7], yaw: 0, pitch: 4, dist: 4.7, fov: 41, up: 0.04 },
          do: [['walk', 'gionam', [A + 0.55, -0.42], [A + 0.9, 3], 1.4], ['walk', 'doozie', [A - 0.45, 0.2], [A + 0.2, 3], 1.4], ['walk', 'cunkl', [A + 1.25, 0.35], [A + 0.8, 3], 1.4], ['walk', 'com', [A + 1.95, 0.2], [A + 1.2, 3], 1.4], ['delay', 1500, ['pose', 'gionam', 'pointAt', [A + 1.1, 0.9], true]], ['delay', 3500, ['pose', 'doozie', 'cheer', [A, 3]]], ['sfx', 'wind', 0.6]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Hải âu đi xa mà biết để dành sức. Đố bé: leo một con dốc thật dài, mình nên đi thế nào?',
          focus: { target: [A + 1.2, 0.74, -0.3], yaw: 0, pitch: 5, dist: 3.6, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [A + 1.2, 0.55], [A + 1.3, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A + 1.3, 4], true]]],
          interactive: { type: 'pick', hint: '⛰️ Leo dốc dài, đi thế nào?', options: ['Chạy hết sức từ đầu', 'Đi đều, nghỉ đúng lúc'], answer: 1, wrong: '🤔 Hết sức giữa dốc mất! Chọn lại nhé!', doneText: '🌬️ Đi đều, nghỉ đúng lúc!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.3, 4]], ['pose', 'com', 'cheer', [A + 1.8, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Còn hai câu đố nữa thôi là Thẻ Siêu Lạ số hai mươi bảy bay về tay bé!',
          do: [['pose', 'com', 'cheer', [A + 1.8, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Hải âu lớn bay xa nhờ gì?', options: ['Vỗ cánh thật nhanh', 'Có động cơ', 'Mượn sức gió mà lướt'], answer: 2, praise: 'Đúng rồi! Leo ngược gió, lao xuôi gió.', hint: 'Nhớ vòng lượn trên sân gió nhé!' },
            { q: 'Vì sao cánh dang lâu mà ít mỏi?', options: ['Vai có gân giữ cánh', 'Cánh rất ngắn', 'Có dây buộc'], answer: 0, praise: 'Chính xác! Tấm gân ở vai giữ giúp rồi.', hint: 'Nhớ tấm gân vàng ở vai nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ hai mươi bảy đây rồi! Ủa, ai để cành hoa bằng đá trên bàn, dặn tớ cắm vào lọ? Hoa gì mà mọc dưới biển nhỉ? Lên xe!',
          focus: { target: [A + 2.05, 0.80, -0.8], yaw: 0, pitch: 7, dist: 3.8, fov: 41, up: 0.05 },
          do: [['walk', 'vet', [A + 1.9, 0.42], [A + 2.2, 4], 1.8], ['walk', 'com', [A + 1.15, 0.2], [A + 2, 3], 1.4], ['walk', 'cunkl', [A + 0.4, 0.45], [A + 2, 3], 1.4], ['walk', 'gionam', [A + 0.75, -0.5], [A + 2, 3], 1.4], ['show', 'hoada'], ['size', 'hoada', 1, 500, 0.1], ['delay', 600, ['emit', 'sparkle', 'hoada', { n: 6 }]], ['delay', 1500, ['loa', 3000, [A + 2.5, 4]]], ['delay', 3600, ['pose', 'doozie', 'gasp', [A + 0.3, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
