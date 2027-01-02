// Chương 4 · Đậu và con dốc lớn.  b: vạch xuất phát, khán đài (x -12) · a: cổng lốp xe, xưởng, bãi tập (x 0) · c: con dốc lớn, vạch đích (x 13)
// Đường đua chạy suốt phía sau lối đi; công thức mặt đường ở src/duong.py, chép lại ở đây (sửa một nơi thì sửa cả hai)
const A = 0, B = -12, C = 13, D2R = Math.PI / 180;
const muot = (x, a, b) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const cao = (x) => 1.8 * muot(x, 5.2, 9.2) * (1 - muot(x, 10.4, 16.2)), tam = (x) => -1.4 - 1.6 * muot(x, 4.6, 9.3) * (1 - muot(x, 10.4, 16.0));
const T = 0.44, S = -0.44;      // làn trước (gần máy quay), làn sau
// gốc xe nằm giữa hai trục bánh: lấy trung bình độ cao dưới bánh trước và bánh sau thì chỗ lồi, chỗ lõm bánh vẫn chạm đường
const mat = (x, o = T) => [x, 0.035 + (cao(x - 0.38) + cao(x + 0.38)) / 2, tam(x) + o];
const duong = (x0, x1, o = T, d = 0.55) => { const n = Math.max(1, Math.round(Math.abs(x1 - x0) / d)); return Array.from({ length: n + 1 }, (_, i) => mat(x0 + (x1 - x0) * i / n, o)); };
const khung = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true];
const im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
// ── bãi tập: chân hai dốc gỗ ở x = R0; dốc cao phía sau, dốc thấp phía trước
const R0 = -2.4, Y0 = 0.02, DOC = { cao: { z: -4.37, H: 0.62, xe: 'xedo', doc: 'doccao', xa: 2.55, co: 'codo' }, thap: { z: -3.58, H: 0.28, xe: 'xexanh', doc: 'docthap', xa: 1.2, co: 'coxanh' } };
for (const d of Object.values(DOC)) { d.a = Math.asin(d.H / 1.25); d.dinh = [R0 - 0.99 * Math.cos(d.a) + 0.036 * Math.sin(d.a), Y0 + 0.99 * Math.sin(d.a) + 0.036 * Math.cos(d.a), d.z]; d.rot = [d.a / D2R, 90, 0]; d.chot = [-0.795 * Math.cos(d.a), 0.795 * Math.sin(d.a) + 0.036, 0]; }
const SAN = { xedo: [-1.85, Y0, -3.02], xexanh: [-1.15, Y0, -3.02] };
const dung = (d, ms) => [['turn', `${d.doc}/van`, [0, 0, -d.a / D2R], ms], ['size', `${d.doc}/ke`, 1, ms, [1, 0.03, 1]], ['move', `${d.doc}/chot`, d.chot, ms, [-0.795, 0.036, 0]], ['turn', `${d.doc}/chot`, [0, 0, -d.a / D2R], ms]];
const lenDinh = [['put', 'xedo', DOC.cao.dinh, DOC.cao.rot, 0, 0], ['put', 'xexanh', DOC.thap.dinh, DOC.thap.rot, 0, 0]];
const HANG = ['h1', 'h2', 'h3'], HANGC = ['k1', 'k2'];
// ── chỗ xe đứng: vạch xuất phát, sau vạch đích
const XP = { xe1: [-10.45, T], xe2: [-10.95, S], xe3: [-12.55, S] }, VE = { xe1: [23.2, -0.5], xe2: [21.8, -0.5], xe3: [20.4, -0.5] };
const dat = (P) => Object.entries(P).flatMap(([k, [x, o]]) => [['show', k], ['put', k, mat(x, o), [0, 90, 0], 0, 0]]);
const DAUXE = [2.1, 0.035, -0.88], NOSE = -76;
const VAO = [[1.25, 0.03, -0.38], [0.2, 0.015, 0.30], [-1.2, 0.015, 0.52], ...Array.from({ length: 6 }, (_, i) => [-3.2 - i * 2, 0.015, 0.54]), [-14.3, 0.015, 0.46], [-14.95, 0.02, 0.05], [-15.05, 0.03, -0.45], [-14.55, 0.035, -0.86], [-13.6, 0.035, -0.96], [-12.8, 0.035, -0.96], [-12.0, 0.035, -0.96]];
const song = ['call', 'song'], bong = ['attach', 'bong', 'xedau', [0, 0.012, 0]];

// bốn bánh bám mặt dốc: đường vừa dốc vừa lượn nên xe phải nghiêng cả hai chiều, shared/xe.js chỉ chúi mũi. Xe nào đặt hướng xong thì chỉnh lại theo độ cao dưới từng bánh
const bam = (e) => {
  if (e.__bam) return; e.__bam = true; const goc = e.setRotation.bind(e), M = new pc.Mat4(), q = new pc.Quat();
  e.setRotation = (...a) => {
    goc(...a); const p = e.getPosition(), x = p.x, z = p.z; if (x < -13.6 || Math.abs(z - tam(x)) > (x < 4.4 ? 0.5 : 1.1)) return e; const f = e.forward, l = Math.hypot(f.x, f.z) || 1, hx = -f.x / l, hz = -f.z / l;
    const h = (n, d) => cao(x + hz * n * 0.33 + hx * d), T1 = (h(-1, 0.36) + h(1, 0.36)) / 2, T2 = (h(-1, -0.42) + h(1, -0.42)) / 2, ng = (h(1, 0.36) + h(1, -0.42) - h(-1, 0.36) - h(-1, -0.42)) / 2 / 0.66;
    const Z = new pc.Vec3(hx, (T1 - T2) / 0.78, hz).normalize(), X = new pc.Vec3(hz, ng, -hx), Y = new pc.Vec3().cross(Z, X).normalize(); X.cross(Y, Z);
    M.set([X.x, X.y, X.z, 0, Y.x, Y.y, Y.z, 0, Z.x, Z.y, Z.z, 0, 0, 0, 0, 1]); goc(q.setFromMat4(M)); e.setPosition(x, 0.035 + T2 + (T1 - T2) * 0.42 / 0.78, z); return e;
  };
};

const calls = {
  // cờ bay, khán giả nhún, bút chì chạy trên quyển sổ
  song({ world }) {
    const bx = () => ['xedau', 'xe1', 'xe2', 'xe3'].forEach((k) => { const e = world.props[k]; if (e) bam(e); }); bx(); const me = world.__song = {}, q = new pc.Quat(), nut = (r) => world.P.node(r), rest = (e) => e.__goc ||= { r: e.getLocalRotation().clone(), p: e.getLocalPosition().clone() };
    const CO = ['cohang/v1', 'cohang/v2', 'cohang/v3', 'cohang2/v1', 'cohang2/v2', 'cohang2/v3', 'cocaro/vai'];
    world.tween(3e6, (k) => { if (world.__song !== me) return; const t = k * 3000; bx();
      CO.forEach((r, i) => { const e = nut(r); if (!e) return; const g = rest(e); q.setFromEulerAngles(Math.sin(t * 3.1 + i) * 5, 6 + Math.sin(t * 2.3 + i * 1.7) * 20, Math.sin(t * 4.3 + i) * 3.5); e.setLocalRotation(q.mul2(g.r, q)); });
      const K = world.__khan ||= {}; [...HANG, ...HANGC].forEach((h, i) => { const d = K[h] || 0, c = (world.__muc ||= {}), m = c[h] = (c[h] || 0) + (d - (c[h] || 0)) * 0.09; ['le', 'chan'].forEach((n, j) => { const e = nut(`${h}/${n}`); if (!e) return; const g = rest(e), w = Math.abs(Math.sin(t * (d ? 6.4 : 2.1) + i * 0.9 + j * 1.6)); e.setLocalPosition(g.p.x, g.p.y + m * 0.15 + w * (d ? 0.085 : 0.018), g.p.z); }); });
      const b = nut('sove/but'); if (b) { const g = rest(b); b.setLocalPosition(g.p.x + Math.sin(t * 7) * 0.05, g.p.y + Math.sin(t * 2.7) * 0.035, g.p.z); } });
  },
  khan({ world }, L, v = 1) { const K = world.__khan ||= {}; for (const h of L === 'c' ? HANGC : L === 'b' ? HANG : [L]) K[h] = v; },
  // nhảy lên xe từ chỗ đang đứng, đáp đúng ghế
  lenxe({ world, cast, now }, id, cho = 'lai', ms = 620, key = 'xedau') {
    const a = cast.actors[id], e = world.P.node(key); if (!a || a.__xe?.ent === e) return; const G = { lai: [0, 0.055, -0.01, 0], sau: [0, 0.045, -0.42, 0] }[cho], m = e.getWorldTransform().clone().invert(), p = m.transformPoint(new pc.Vec3(a.curX, a.curY || 0, a.curZ)), f = e.forward, y = Math.atan2(-f.x, -f.z) / D2R, r = ((a.curYaw - y) % 360 + 540) % 360 - 180;
    a.waypoints = []; a.onArrive = null; a.pose = 'idle'; const d = now ? [...G] : [p.x, p.y, p.z, r]; a.__xe = { ent: e, d }; if (now) return; const o = [...d], g = a.__xe;
    world.tween(ms, (k) => { if (a.__xe !== g) return; const s = k * k * (3 - 2 * k); for (let i = 0; i < 4; i++) d[i] = o[i] + (G[i] - o[i]) * s; d[1] += Math.sin(Math.PI * k) * 0.42; });
  },
  // xoay người trên ghế cho thấy mặt (độ, so với đầu xe)
  ghe({ world, cast, now }, id, deg = 0, ms = 500) { const a = cast.actors[id], g = a?.__xe; if (!g) return; g.d = [...g.d]; g.d[3] ||= 0; const d = g.d, d0 = d[3], me = g.xoay = {}; if (now) { d[3] = deg; return; } world.tween(ms, (k) => { if (a.__xe !== g || g.xoay !== me) return; d[3] = d0 + (deg - d0) * k * k * (3 - 2 * k); }); },
  // hít vào (lượt lẻ) phồng lên, thở ra (lượt chẵn) xẹp xuống; 0 là trở lại
  tho(ctx, kieu) {
    const { world, run, now } = ctx, st = world.__tho ||= { n: 0 }; if (kieu === 0) { st.n = 0; for (const id of ['dau', 'com']) run(['dang', id, null, 400], now); return; } if (now) return; st.n++; const vao = kieu ? kieu === 'vao' : st.n % 2 === 1;
    run(['dang', 'dau', vao ? { s: [1.13, 1.07, 1.17] } : { s: [0.95, 0.95, 0.94] }, 620]); run(['dang', 'com', vao ? { s: [1.03, 1.03, 1.05] } : { s: [0.99, 0.98, 0.99] }, 620]);
  },
  // hai xe đồ chơi lăn thật: tăng tốc trên dốc, chậm dần trên sân. Cùng một độ ma sát, dốc cao hơn nên nhanh hơn, xa hơn
  tha(ctx, lai = 0) {
    const { world, run, now } = ctx, G = 3.2, q = new pc.Quat(), r = new pc.Quat();
    for (const d of Object.values(DOC)) {
      run(['size', `${d.doc}/chot`, [1, 0.12, 1], now ? 0 : 160], now); const e = world.props[d.xe], me = e.__anim = {}, L = 0.99, a1 = G * Math.sin(d.a), v = Math.sqrt(2 * a1 * L), t1 = v / a1, a2 = v * v / 2 / d.xa, t2 = v / a2, h = (x) => (x < 0 ? -x * Math.tan(d.a) + 0.036 / Math.cos(d.a) : 0.041 * Math.max(0, 1 - x / 0.10));
      const datXe = (t) => { const u = Math.min(t, t1 + t2), s = u < t1 ? -L + a1 * u * u / 2 : (u - t1) * v - a2 * (u - t1) ** 2 / 2, x = s < 0 ? s * Math.cos(d.a) : s, yf = h(x + 0.09), yb = h(x - 0.09); e.enabled = true; e.__touched = true; e.setPosition(R0 + x, Y0 + (yf + yb) / 2, d.z); e.setEulerAngles(0, 90, 0); q.setFromEulerAngles(Math.atan2(yb - yf, 0.18) / D2R, 0, 0); e.setRotation(q.mul2(e.getRotation(), q)); for (const n of ['b1', 'b2', 'b3', 'b4']) { const w = e.findByName(n); if (w) { w.__r0 ||= w.getLocalRotation().clone(); w.setLocalRotation(r.mul2(w.__r0, q.setFromEulerAngles((s + L) / 0.04 / D2R % 360, 0, 0))); } } };
      const xong = () => { run(['show', d.co], true); if (!now) { run(['size', d.co, 1, 380, 0.05]); run(['emit', 'star', { at: d.co, d: [0, 0.3, 0] }, { n: 6 }]); } };
      if (e.parent !== world.root) e.reparent(world.root); if (now) { e.__anim = null; datXe(99); xong(); continue; } if (lai) run(['hide', d.co], true);
      const cho = lai ? 0.45 : 0.12, ms = (t1 + t2 + cho) * 1000, p0 = e.getPosition().clone(); let roi = false;
      world.tween(ms, (k) => { if (e.__anim !== me) return; const t = k * ms / 1000 - cho; if (t < 0) { if (lai) { const s = 1 + t / cho; e.setPosition(p0.x + (d.dinh[0] - p0.x) * s, p0.y + (d.dinh[1] - p0.y) * s + Math.sin(Math.PI * s) * 0.35, p0.z + (d.z - p0.z) * s); } return; } datXe(t); if (!roi && t > t1) { roi = true; run(['emit', 'dust', { at: d.xe, d: [-0.1, 0.02, 0.05] }, { n: 2 }]); } if (k >= 1) { e.__anim = null; xong(); } });
    }
  },
  // Đậu đội mũ bảo hiểm ngay trên ghế
  mu({ run, now }) { run(['call', 'doi', 'mubh', 'dau', { co: 1.13, cao: -0.012 }], now); },
};

export const CHAPTER_SCRIPT = {
  n: 4, id: 'com-ch04', v: 1, icon: '🏁', lesson: 'Sợ một chút cũng không sao. Đi chậm mà chắc, cố gắng tới đích là giỏi lắm rồi!',
  cast: ['dau', 'en'], calls,
  props: {
    xedau: { first: true, at: DAUXE, rot: [0, NOSE, 0] }, bong: { first: true, at: [2.1, 0.04, -0.88], rot: [0, NOSE, 0] },
    xe1: { first: true, at: [-7.2, 0.035, -1.84], rot: [0, 90, 0] }, xe2: { at: mat(...XP.xe2), rot: [0, 90, 0] }, xe3: { at: mat(...XP.xe3), rot: [0, 90, 0] },
    doccao: { zone: 'a', at: [R0, Y0, DOC.cao.z] }, docthap: { zone: 'a', at: [R0, Y0, DOC.thap.z] },
    xedo: { zone: 'a', at: SAN.xedo, rot: [0, 40, 0] }, xexanh: { zone: 'a', at: SAN.xexanh, rot: [0, 30, 0] },
    codo: { zone: 'a', model: 'coxe', off: ['xanh'], at: [R0 + 2.55 + 0.2, Y0, -4.76], hidden: true }, coxanh: { zone: 'a', model: 'coxe', off: ['do'], at: [R0 + 1.2 - 0.2, Y0, -3.97], hidden: true },
    denxp: { zone: 'b', at: [-8.68, 0, -2.86] },
    h1: { model: 'hang1', at: 'kd1' }, h2: { model: 'hang2', at: 'kd2' }, h3: { model: 'hang1', at: { at: 'kd3', d: [-0.25, 0, 0] } }, k1: { model: 'hang2', at: 'kc1' }, k2: { model: 'hang1', at: 'kc2' },
    cohang: { at: [-12.3, 2.74, -4.2] }, cohang2: { model: 'cohang', at: [16.9, 2.47, -4.4], scale: 0.9 }, cocaro: { at: [19.75, 0, -2.75] },
    sove: { at: { at: 'kd3', d: [2.78, 0.02, 0.05] }, rot: [0, -6, 0], scale: 1.25 }, longchim: { at: [-9.6, 1.75, -4.3], rot: [-60, 30, 20], hidden: true, scale: 1.1 },
    mubh: { at: [0, -3, 0], hidden: true }, vonghoa: { at: [0, -3, 0], hidden: true }, bando: { at: [0, -3, 0] },
  },
  dress: [],
  scenes: [
    // ═════ trang 1 · cổng Khu Tốc Độ, nhìn thấy con dốc lớn
    { zone: 'a', light: 'morning', title: 'Đường đua mới',
      camera: khung(2.6, 1.18, -1.6, 7.4, -14, 5), close: khung(1.5, 0.72, -0.4, 3.4, -8, 6),
      startActors: { com: { x: -0.35, z: -0.1, yaw: 40 }, dau: { x: 0.95, z: -0.42, yaw: 10 }, sao: { x: -0.95, y: 1.0, z: -0.95, yaw: 20 } },
      setup: [song, bong, ['call', 'khan', 'b', 0], ['call', 'khan', 'c', 0]],
      cham: [{ goc: 't1.c1', at: 'com', d: [0, 0.42, 0], tu: 1 }, { goc: 't1.c2', at: 'dau', d: [0, 0.4, 0], tu: 2 }, { goc: 't1.c3', at: 'sao', d: [0, 0.3, 0], tu: 0 }],
      beats: [
        { goc: 't1.l1', do: [['call', 'xe', 'xe1', duong(-6.6, 4.4, S, 1), 3600, { deu: true }], im('com', [3, 1], 'cheer'), ['delay', 1500, im('com', [4, -1])], ['emit', 'confetti', [2.9, 2.6, -2.6], { ms: 2600, rate: 9, area: [1.6, 0.2, 0.3] }], im('dau', [3.5, 0.5])] },
        { goc: 't1.l2', focus: khung(9.35, 1.02, -2.4, 8.6, -32, 5), do: [['put', 'xe1', mat(4.4, S), [0, 90, 0], 0, 0], ['call', 'xe', 'xe1', duong(4.4, 21, S, 0.8), 5200, { deu: true }], im('com', [8, -2]), im('dau', [8, -2])] },
        { goc: 't1.l3', focus: khung(0.4, 0.55, -0.2, 2.75, 6, 9), do: [['walk', 'com', [0.12, -0.02], [1.2, 0.5], 1.4], ['delay', 500, noi('com', [1.3, 0.6], 'pointAt')], im('dau', [0.2, 0.9])] },
        { goc: 't1.l4', focus: khung(1.8, 0.76, -0.8, 3.9, -20, 4), do: [noi('dau', [-0.2, 2.2]), ['delay', 1300, noi('dau', [2.6, 1.5], 'pointAt')], im('com', [1.2, 0.2])] },
        { goc: 't1.l5', focus: khung(0.95, 0.72, -0.4, 1.9, 6, 4), do: [noi('dau', [0.9, 2], 'gasp'), ['delay', 500, ['call', 'lac', 'dau', { deg: 3.5, hz: 6, ms: 1700 }]], ['emit', 'drops', { at: 'dau', d: [0.16, 0.2, 0.1] }, { n: 3 }]] },
        { goc: 't1.l6', focus: khung(1.35, 0.52, -0.5, 2.5, -8, 15), do: [['walk', 'dau', [1.42, -0.18], [2.0, 0.9], 0.9], ['delay', 900, noi('dau', [2.0, 1.0])], ['delay', 1000, ['dang', 'dau', { r: [9, 0, 0], s: [1.02, 0.94, 1.02] }, 700]], im('com', 'dau')] },
        { goc: 't1.l7', focus: khung(0.8, 0.54, -0.2, 2.5, 9, 11), do: [['fly', 'sao', [-0.3, 0.9, -1.15], [1, 1], 1.4], ['dang', 'dau', null, 500], ['walk', 'com', [0.72, -0.12], [1.5, 0.8], 1.6], ['delay', 700, noi('com', [1.4, 1.0], 'reachTouch')], ['delay', 1500, noi('com', [2.4, 0.4], 'pointAt')], im('dau', [0.7, 1.0])] },
        { goc: 't1.l8', focus: khung(0.34, 0.56, -0.3, 2.7, 5, 10), do: [['fly', 'sao', [-0.42, 0.94, -0.62], [0.5, 1.6], 1.8], ['delay', 500, noi('sao', [0.4, 1.8], 'cheer')], ['delay', 1500, noi('sao', [-1.6, 0.9], 'pointAt')], im('com', [-0.3, 0.55]), im('dau', [0, 0.8])] },
      ] },
    // ═════ trang 2 · bãi tập, hai dốc gỗ
    { zone: 'a', light: 'day', title: 'Bãi tập cạnh đường đua', travelMs: 2600,
      camera: khung(-1.9, 0.9, -4.2, 5.4, 0, 8), close: khung(-1.7, 0.7, -4.1, 3.6, 0, 11),
      startActors: { com: { x: -4.15, z: -4.0, yaw: 60 }, dau: { x: -0.95, z: -5.15, yaw: -12 }, sao: { x: -2.3, y: 1.45, z: -5.0, yaw: 5 } },
      setup: [song, bong, ...dat(XP), ['put', 'xedau', DAUXE, [0, NOSE, 0], 0, 0], bong],
      cham: [{ goc: 't2.c1', at: 'docthap/ke', d: [0, 0.12, 0.2], tu: 1 }, { goc: 't2.c2', at: 'doccao/ke', d: [0, 0.35, 0.1], tu: 1 }, { goc: 't2.c3', at: 'dau', d: [0, 0.4, 0], tu: 2, den: 5 }, { goc: 't2.c4', at: 'sao', d: [0, 0.28, 0], tu: 3, den: 5 }],
      beats: [
        { goc: 't2.l1', do: [im('com', [-3.0, -3.8], 'bendPull'), ...sau(700, ...dung(DOC.thap, 1100)), ...sau(1900, ...dung(DOC.cao, 1300)), ['delay', 1900, ['emit', 'dust', [-3.4, 0.1, -4.2], { n: 5 }]], ['delay', 3300, im('com', [-2.4, 0], 'cheer')], im('dau', [-2.6, -3.4])] },
        { goc: 't2.l2', focus: khung(-2.6, 0.74, -4.0, 4.0, -4, 11), do: [...dung(DOC.thap, 0), ...dung(DOC.cao, 0), noi('com', [-2.6, -1.6], 'pointAt'), im('dau', [-2.4, -2.8])],
          interactive: { type: 'drag', hint: '👆 Xe đỏ lên dốc cao, xe xanh dốc thấp', focus: khung(-2.3, 0.42, -3.8, 3.7, 0, 20),
            items: [{ prop: 'xedo', to: DOC.cao.dinh, rot: DOC.cao.rot, grab: [0, 0.08, 0], size: 84 }, { prop: 'xexanh', to: DOC.thap.dinh, rot: DOC.thap.rot, grab: [0, 0.08, 0], size: 84 }],
            next: { type: 'tap', hint: '👆 Chạm ba cái: một, hai, ba!', focus: khung(-1.75, 0.36, -3.95, 3.9, 0, 20), targets: [{ at: { at: 'doccao/ke', d: [0.25, 0.42, 0.1] }, times: 3, size: 92, each: [['rung', 'xedo', 260], ['rung', 'xexanh', 260], ['emit', 'star', { at: 'doccao/ke', d: [0.2, 0.75, 0.1] }, { n: 4 }]] }], settleMs: 150, onDone: [['call', 'tha'], im('com', [-1.0, -3.6], 'cheer')], doneText: '🏎️ Vèo! Hai xe lăn rồi!' } } },
        { goc: 't2.l3', focus: khung(-1.55, 0.30, -4.0, 3.4, 22, 18), do: [['call', 'tha', 1], im('com', [-1.0, -3.8]), im('dau', [-1.4, -3.4], 'gasp')] },
        { goc: 't2.l4', focus: khung(-0.5, 0.42, -4.3, 3.2, 8, 19), do: [['call', 'ngay', 'tha'], ['fly', 'sao', [0.42, 0.98, -4.25], [-0.2, 0], 2.4], ['delay', 700, noi('sao', [-0.2, 0], 'pointAt')], ['delay', 900, ['emit', 'sparkle', 'xedo', { ms: 1800, rate: 9, area: [0.14, 0.08, 0.06] }]], im('dau', [-0.1, -3.8], 'clap')] },
        { goc: 't2.l5', focus: khung(-3.2, 0.46, -4.1, 3.0, 6, 17), do: [noi('com', [-3.0, -2.6], 'pointAt'), ['delay', 1500, noi('com', [-3.3, 0], 'holdShow')], ['glow', 'doccao/ke', 0.35, 700, 0], ['delay', 1500, ['glow', 'doccao/ke', 0, 700, 0.35]], im('dau', 'com')] },
        { goc: 't2.l6', focus: khung(-0.8, 0.66, -5.05, 2.2, 14, 9), do: [noi('dau', [-0.5, -3.2]), ['delay', 1300, noi('dau', [0.7, -3.9], 'gasp')], ['fly', 'sao', [-1.7, 1.12, -5.2], 'dau']] },
        { goc: 't2.l7', focus: khung(1.75, 0.90, -0.9, 4.4, 4, 6), do: [['walk', 'dau', [1.35, -1.55], [2, -0.4], 2.3], ['walk', 'com', [2.72, -0.12], [1.9, 0.9], 2.9], ['fly', 'sao', [0.05, 1.1, -2.2], [2, 1], 2.6], ['delay', 2900, ['call', 'lenxe', 'dau', 'lai']], ['delay', 2900, noi('com', [2.2, 1.0])]] },
        { goc: 't2.l8', focus: khung(2.3, 0.52, -0.55, 2.3, -4, 14), do: [['call', 'lenxe', 'dau', 'lai'], ['delay', 200, ['call', 'ghe', 'dau', 42]], ['walk', 'com', [2.72, -0.12], [1.9, 0.9], 2.2], ['delay', 150, noi('com', [1.9, 0.6], 'reachTouch')], ['delay', 1700, noi('com', [1.4, 0.8], 'pointAt')], ['delay', 2900, noi('com', [2.0, 0.9], 'holdShow')], ['delay', 900, ['turn', 'xedau/volang', [0, 0, 24], 500]], ['delay', 1700, ['turn', 'xedau/volang', [0, 0, 0], 500, [0, 0, 24]]]] },
        { goc: 't2.l9', focus: khung(2.15, 0.62, -0.75, 1.95, -10, 13), do: [['call', 'lenxe', 'dau', 'lai'], ['call', 'ghe', 'dau', 42], noi('dau', null), ['call', 'mu'], ['delay', 900, ['call', 'lenxe', 'com', 'sau', 760]], ['delay', 1500, ['call', 'lac', 'dau', { deg: 3, hz: 2.4, ms: 900 }]]] },
      ] },
    // ═════ trang 3 · vạch xuất phát, khán đài
    { zone: 'b', light: 'day', title: 'Vạch xuất phát', travelMs: 5600,
      camera: khung(-11.35, 1.2, -2.1, 7.0, 20, 5), close: khung(-11.9, 0.8, -1.2, 3.6, 16, 6),
      startActors: { dau: { x: -12.0, z: -0.96, yaw: 90, xe: 'xedau', duong: VAO }, com: { x: -12.4, z: -0.96, xe: 'xedau' }, sao: { x: -13.6, y: 1.5, z: -0.7, yaw: 30 }, en: { x: -11.75, z: -3.38, yaw: 0 } },
      setup: [song, bong, ...dat(XP), ['call', 'mu'], ['call', 'khan', 'b', 0]],
      cham: [{ goc: 't3.c1', at: 'com', d: [0, 0.42, 0], tu: 4, den: 6 }, { goc: 't3.c2', at: 'longchim', d: [0, 0.1, 0], tu: 1 }, { goc: 't3.c3', at: 'sove', d: [0, 0.3, 0.1], tu: 0 }, { goc: 't3.c4', at: 'en', d: [0, 0.4, 0], tu: 2 }],
      beats: [
        { goc: 't3.l1', do: [['call', 'ghe', 'dau', -30], ['rung', 'xe1', 1600], ['delay', 500, ['rung', 'xe2', 1600]], ['delay', 900, ['rung', 'xe3', 1600]], im('en', [-11, 2], 'wave')] },
        { goc: 't3.l2', focus: khung(-12.0, 2.0, -3.6, 6.3, 8, 2), do: [['call', 'khan', 'b', 1], ['show', 'longchim'], ['put', 'longchim', [-9.35, 0.95, -2.2], [-78, 80, 8], 3600, 0.35], ['delay', 3600, ['put', 'longchim', [-9.15, 0.075, -0.32], [-90, 0, 24], 1700, 0.05]], im('en', [-11, 2], 'cheer'), ['delay', 2400, ['call', 'xuong', 'com', [-12.98, -0.06], [-12.2, 1.4]]]] },
        { goc: 't3.l3', focus: khung(-11.75, 0.98, -3.2, 2.7, 4, 11), do: [['call', 'khan', 'b', 0], noi('en', [-11.4, 0], 'cheer'), ['delay', 1500, noi('en', [-11.6, -0.6], 'pointAt')], ['put', 'longchim', [-9.15, 0.075, -0.32], [-90, 0, 24], 0, 0]] },
        { goc: 't3.l4', focus: khung(-12.15, 0.56, -0.95, 2.2, 30, 7), do: [['call', 'xuong2', 'com', [-12.98, -0.06], [-12.2, 1.4]], ['call', 'ghe', 'dau', -48], noi('dau', null, 'gasp'), ['rung', 'xedau', 2400], im('en', [-12, 0])] },
        { goc: 't3.l5', focus: khung(-12.45, 0.50, -0.55, 2.5, 14, 9), do: [['call', 'ghe', 'dau', -66], noi('com', [-12.5, 1.4], 'holdShow'), ['delay', 1300, ['call', 'tho', 'vao']], ['delay', 2300, ['call', 'tho', 'ra']]],
          interactive: { type: 'swipe', hint: '👆 Vuốt qua lại: hít vào, thở ra', strokes: 6, at: { at: 'dau', d: [0, -0.1, 0.1] }, size: 170, focus: khung(-12.4, 0.50, -0.6, 2.4, 16, 9), each: [['call', 'tho']], doneText: '😌 Phù… nhẹ cả người!', onDone: [['call', 'tho', 0], im('com', [-12.4, 1.4], 'cheer'), ['emit', 'hearts', { at: 'dau', d: [0, 0.35, 0.1] }, { n: 4 }]] } },
        { goc: 't3.l6', focus: khung(-12.2, 0.55, -0.8, 2.15, 22, 6), do: [['call', 'tho', 0], ['call', 'ghe', 'dau', -56], noi('dau', null), ['call', 'tho', 'vao'], ['delay', 1200, ['call', 'tho', 'ra']], ['delay', 2300, ['call', 'tho', 0]], ['delay', 2400, noi('dau', null, 'cheer')], im('com', [-12.2, 0.8], 'clap')] },
        { goc: 't3.l7', focus: khung(-10.3, 1.16, -2.2, 6.0, 6, 5), do: [['call', 'tho', 0], ['call', 'ghe', 'dau', 0], ['dang', 'dau', null, 200], im('com', [-10, -1.2]), im('en', [-10, -1])],
          interactive: { type: 'tap', seq: true, hint: '🚦 Chạm đèn đỏ, đèn vàng, rồi đèn xanh', focus: khung(-10.3, 1.16, -2.2, 6.0, 6, 5), settleMs: 900, doneText: '🏁 Đèn xanh! Xuất phát!',
            targets: [{ at: { at: 'denxp/do', d: [0, 0, 0.06] }, size: 66, do: [['glow', 'denxp/do', 0.8, 160, 0, '#ff3a24'], ['emit', 'star', { at: 'denxp/do', d: [0, 0, 0.1] }, { n: 4 }]] },
              { at: { at: 'denxp/vang', d: [0, 0, 0.06] }, size: 66, do: [['glow', 'denxp/do', 0, 160, 0.8], ['glow', 'denxp/vang', 0.7, 160, 0, '#ffb400'], ['rung', 'xe1', 700], ['rung', 'xe2', 700], ['rung', 'xe3', 700]] },
              { at: { at: 'denxp/xanh', d: [0, 0, 0.06] }, size: 66, do: [['glow', 'denxp/vang', 0, 160, 0.7], ['glow', 'denxp/xanh', 0.7, 160, 0, '#20d060'], ['call', 'khan', 'b', 1]] }] } },
        { goc: 't3.l8', focus: khung(-10.45, 0.95, -1.5, 5.6, 22, 6), do: [['glow', 'denxp/do', 0, 0], ['glow', 'denxp/vang', 0, 0], ['glow', 'denxp/xanh', 0.7, 0, 0.7, '#20d060'], ['call', 'khan', 'b', 1], ['call', 'xe', 'xe1', duong(-10.2, 3.2, T, 1), 2500], ['call', 'xe', 'xe2', duong(-10.7, 1.8, S, 1), 2700], ['call', 'xe', 'xe3', duong(-12.3, 0.2, S, 1), 3000], ['emit', 'smoke', [-10.9, 0.12, -1.0], { n: 6, area: [0.3, 0.05, 0.6] }], ['delay', 500, ['call', 'xe', 'xedau', duong(-11.9, -10.3, T, 0.4), 3000]], im('com', [-10, -0.6], 'cheer'), im('en', [-10, 0], 'cheer')] },
      ] },
    // ═════ trang 4 · đỉnh con dốc lớn
    { zone: 'c', light: 'day', title: 'Đỉnh con dốc lớn', travelMs: 6100,
      camera: khung(10.2, 1.16, -2.2, 8.2, 14, 5), close: khung(12.4, 1.2, -1.8, 4.4, 22, 6),
      startActors: { dau: { x: 4.3, z: -0.96, yaw: 90, xe: 'xedau', duong: duong(-9.4, 4.3, T, 1.2) }, com: { x: 12.35, z: 0.02, yaw: -30 }, sao: { x: 8.4, y: 1.7, z: -1.1, yaw: 20 }, en: { x: 18.55, z: -3.72, yaw: -20 } },
      leave: [], setup: [song, bong, ['call', 'mu'], ['hide', 'xe1'], ['hide', 'xe2'], ['hide', 'xe3'], ['call', 'khan', 'c', 0]],
      cham: [{ goc: 't4.c1', at: 'dau', d: [0, 0.4, 0], tu: 1 }, { goc: 't4.c2', at: 'com', d: [0, 0.42, 0], tu: 2 }, { goc: 't4.c3', at: 'sao', d: [0, 0.28, 0], tu: 4 }],
      beats: [
        { goc: 't4.l1', do: [['call', 'xe', 'xedau', duong(4.5, 9.8), 4200], ['fly', 'sao', [10.75, 2.75, -3.3], [10, 0], 1.0], im('com', [9.5, -1.5]), ['delay', 2600, im('com', [9.8, -1.2], 'wave')]] },
        { goc: 't4.l2', focus: { target: [9.0, 2.34, -2.78], yaw: 63, pitch: 6, dist: 5.5, fov: 23 }, do: [['call', 'xe', 'xedau', [mat(9.8)], 700], ['call', 'ghe', 'dau', -40], noi('dau', null, 'gasp'), ['delay', 1500, noi('dau', null)], ['call', 'khan', 'b', 1]] },
        { goc: 't4.l3', focus: khung(12.0, 0.90, -0.5, 3.0, 6, 3), do: [noi('com', [11.4, 1.6], 'wave'), ['delay', 1500, noi('com', [11.2, 1.0], 'holdShow')], ['call', 'ghe', 'dau', 0]] },
        { goc: 't4.l4', focus: khung(11.9, 1.75, -2.5, 4.2, 26, 7), do: [['call', 'xe', 'xedau', [mat(9.8)], 0], ['call', 'ghe', 'dau', -22], ['fly', 'sao', [12.0, 2.75, -2.9], [11, 0], 1.6], im('dau', null), im('com', [11.4, -1.0])],
          interactive: { type: 'slider', hint: '🛑 Kéo từ từ để giữ phanh xuống dốc', from: '⛰️', to: '🏁', drive: [['xe', 'xedau', duong(9.95, 13.5, T, 0.4)]], goal: 0.97, focus: khung(12.1, 1.62, -2.4, 4.8, 26, 8), steps: [{ at: 0.35, hint: '👏 Đúng rồi, phanh nhẹ thôi!', do: [im('com', [12, -1.4], 'clap')] }, { at: 0.75, hint: '😊 Sắp tới chân dốc rồi!', do: [['fly', 'sao', [14.0, 2.0, -2.6], [13, 0], 1.4]] }], doneText: '🛑 Chậm mà chắc!', onDone: [im('com', [12.8, -1.2], 'cheer')] } },
        { goc: 't4.l5', focus: khung(12.6, 0.93, -2.0, 5.7, 18, 8), do: [['call', 'xe', 'xedau', [mat(13.5)], 0], ['call', 'xe', 'xedau', duong(13.6, 14.4, T, 0.4), 4600], ...Object.keys(VE).flatMap((k, i) => [['put', k, mat(8.2 - i * 1.45, -0.5), [0, 90, 0], 0, 0], ['call', 'xe', k, duong(8.7 - i * 1.45, VE[k][0], -0.5, 0.6), 3300 + i * 160]]), ['emit', 'dust', [13, 0.9, -2.8], { ms: 1800, rate: 8, area: [1.4, 0.3, 0.1] }], im('com', [14, -1.4])] },
        { goc: 't4.l6', focus: khung(15.1, 0.86, -1.35, 2.5, 34, 9), do: [...dat(VE), ['call', 'xe', 'xedau', duong(14.5, 15.3, T, 0.4), 3600], ['call', 'ghe', 'dau', -34], noi('dau', null, 'cheer'), ['fly', 'sao', [15.6, 1.75, -2.2], [15, 0], 1.6]] },
        { goc: 't4.l7', focus: khung(14.95, 0.74, -1.0, 2.6, 8, 11), do: [['call', 'xe', 'xedau', duong(15.4, 15.9, T, 0.25), 1600], ['fly', 'sao', [15.2, 1.16, -1.05], [15.4, 1.6], 1.8], ['delay', 500, noi('sao', [15.8, 1.6], 'cheer')], ['call', 'ghe', 'dau', -62], ['fx', { at: 'dau', d: [0, 0.5, 0] }], ['walk', 'com', [14.35, 0.05], [15.4, 0.6], 1.9], ['delay', 1300, im('com', [15.5, 0.5], 'cheer')]] },
      ] },
    // ═════ trang 5 · vạch đích
    { zone: 'c', light: 'golden', title: 'Vạch đích', travelMs: 2400,
      camera: khung(17.2, 1.12, -1.9, 6.5, 24, 5), close: khung(18.4, 0.78, -0.6, 3.2, 14, 6),
      startActors: { dau: { x: 15.9, z: -0.96, yaw: 90, xe: 'xedau', duong: [mat(15.9), mat(15.95)] }, com: { x: 15.75, z: 0.12, yaw: 60 }, sao: { x: 15.2, y: 1.5, z: -1.0, yaw: 20 }, en: { x: 18.55, z: -3.72, yaw: -20 } },
      setup: [song, bong, ['call', 'mu'], ...dat(VE)],
      cham: [{ goc: 't5.c1', at: 'en', d: [0, 0.4, 0], tu: 2 }, { goc: 't5.c2', at: 'dau', d: [0, 0.4, 0], tu: 3 }, { goc: 't5.c3', at: 'com', d: [0, 0.42, 0], tu: 4, den: 5 }],
      beats: [
        { goc: 't5.l1', do: [['call', 'xe', 'xedau', duong(16.0, 18.3, T, 0.4), 3400], ['call', 'ghe', 'dau', -30], im('com', [17.5, -0.4]), ['delay', 1200, ['walk', 'com', [16.6, 0.16], [17.8, 0.6], 1.5]], im('en', [18.2, 0], 'wave')] },
        { goc: 't5.l2', focus: khung(18.3, 0.62, -0.95, 1.9, 24, 6), do: [['call', 'xe', 'xedau', [mat(18.3)], 0], ['call', 'ghe', 'dau', -62], noi('dau', null), ['delay', 400, ['dang', 'dau', { r: [10, 0, 0], s: [1.02, 0.95, 1.02] }, 700]], im('com', 'dau')] },
        { goc: 't5.l3', focus: khung(17.75, 1.5, -3.2, 4.8, 8, 2), do: [['call', 'khan', 'k1', 1], ['dang', 'dau', null, 500], im('en', [17.6, 0], 'clap'), ['call', 'ghe', 'dau', 100, 800]],
          interactive: { type: 'nhip', hint: '👏 Vỗ tay cùng khán đài nào!', at: { at: 'kc1', d: [0.75, 0.25, 0.4] }, so: 8, nhom: 4, size: 130, focus: khung(17.75, 1.5, -3.2, 4.8, 8, 2), each: [['emit', 'star', [17.0, 1.7, -3.9], { n: 3, area: [2.2, 0.2, 0.1] }]], eachNhom: [[['call', 'khan', 'k1', 1]], [['call', 'khan', 'k2', 1]]], doneText: '👏 Cả khán đài đứng dậy!', onDone: [['call', 'khan', 'c', 1], ['emit', 'confetti', [17.2, 2.6, -2.2], { ms: 3200, rate: 16, area: [2.2, 0.2, 0.6] }]] } },
        { goc: 't5.l4', focus: khung(18.6, 0.56, -0.3, 2.5, 8, 9), do: [['call', 'khan', 'c', 1], ['call', 'xuong', 'dau', [18.35, -0.02], [18.5, 3]], ['call', 'nhay', 'en', [19.05, -0.02], [18.5, 1.8], 1150, 0.95], ['delay', 1300, noi('en', [18.6, 1.2], 'holdShow')], ['delay', 1300, ['call', 'vong', 1]], ['delay', 2600, noi('en', [18.6, 1.6], 'clap')], ['walk', 'com', [17.68, 0.02], [18.4, 1.4], 1.5]] },
        { goc: 't5.l5', focus: khung(18.15, 0.56, -0.1, 2.35, 0, 9), do: [['call', 'vong', 0], noi('com', [18.2, 1.6], 'reachTouch'), ['delay', 1500, noi('com', [18.1, 2.2], 'holdShow')], im('dau', [18.0, 1.4]), im('en', [18.2, 1.4])] },
        { goc: 't5.l6', focus: khung(18.4, 0.52, -0.1, 2.0, 4, 8), do: [['call', 'vong', 0], noi('dau', [18.4, 3], 'cheer'), ['call', 'nhunDau'], ['delay', 1500, noi('dau', [19.2, 2.2], 'pointAt')], im('com', [18.4, 1.6], 'clap')] },
        { goc: 't5.l7', focus: khung(18.04, 0.50, 0.1, 1.46, -4, 4), do: [['call', 'bando', 4], ['delay', 1100, ['call', 've', 4]], im('dau', [18.0, 0.8]), im('en', [18.0, 1.0]), ['fly', 'sao', [17.0, 1.02, -0.55], [17.8, 1], 1.8]] },
        { goc: 't5.l8', focus: khung(18.08, 0.50, 0.05, 1.54, -2, 5), do: [['call', 'bando', 4, 'com', { moi: 1 }], noi('com', [17.8, 3], 'holdShow'), im('dau', [18.1, 1.4], 'clap'), im('en', [18.3, 1.4], 'clap')] },
        { goc: 't5.l9', focus: khung(18.1, 0.70, -0.3, 3.0, 2, 5), do: [['call', 'bando', 4, 'com', { moi: 1 }], ['fly', 'sao', [17.35, 1.42, -0.62], [18.4, 1.6], 1.6], ['delay', 400, noi('sao', [18.3, 2], 'cheer')], im('dau', [18.4, 3], 'cheer'), im('en', [18.8, 2], 'cheer'), ['emit', 'confetti', [18.3, 2.3, -0.2], { ms: 3000, rate: 14, area: [1.4, 0.2, 0.4] }]] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: khung(18.2, 0.66, -0.3, 3.3, 4, 5), do: [im('dau', [18.4, 3]), im('en', [18.8, 3])], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: khung(17.99, 0.52, 0, 1.76, 0, 5), do: [['call', 'bando', 4, 'com', { moi: 1 }], im('dau', [18.4, 3], 'cheer'), im('en', [18.8, 3], 'cheer'), ['fly', 'sao', [17.02, 0.56, -0.05], [17.5, 1.8], 1.4], ['delay', 700, noi('sao', [17.4, 2.2], 'cheer')], ['emit', 'confetti', [18.2, 2.4, -0.4], { ms: 3000, rate: 14, area: [1.6, 0.2, 0.4] }]] },
      ] },
  ],
};
calls.ngay = (ctx, ten, ...a) => { const f = calls[ten], e = ctx.world.props.xedo; if (ten === 'tha' && !ctx.now && e?.__anim) return; f({ ...ctx, now: true, run: (c) => ctx.run(c, true) }, ...a); };      // đặt ngay trạng thái cuối nếu chưa có gì đang lăn
calls.xuong2 = (ctx, id, to, face) => { const a = ctx.cast.actors[id]; if (!a?.__xe) return; a.curX -= 0.07; ctx.run(['call', 'xuong', id, to, face], ctx.now); };      // chỉ nhảy xuống nếu còn trên xe
calls.nhunDau = ({ run, now }) => { if (!now) run(['nhun', 'dau', 0.12, 2, 900]); };
calls.vong = (ctx, bay) => { const { run, now, world } = ctx, deo = () => run(['call', 'gan', 'vonghoa', 'dau', 'spine', [0, 0.215, 0.02], [15, 0, 0], 0.88], now); if (now || !bay) { deo(); return; } run(['put', 'vonghoa', { at: 'en', d: [-0.16, -0.05, 0.22] }, [20, 0, 0], 0, 0]); run(['size', 'vonghoa', 1, 260, 0.1]); run(['put', 'vonghoa', { at: 'dau', d: [0, 0.34, 0] }, [0, 0, 0], 900, 0.15]); run(['delay', 960, ['call', 'vong', 0]]); };
