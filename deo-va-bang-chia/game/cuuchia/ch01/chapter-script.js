// Chương 1 · Vua Tí Hon chia cho một.  a: nhà hai gian, phòng Cốm và phòng tiệc (x -12) · b: ga tàu hoàng gia (x 0) · c: cửa hàng hộp quà của Khoai và sân cát (x 12)
// Bánh nảy đầy phòng, toa tàu kêu "Còn trống!", túi bi rách, trốn tìm một mình; viên bi thứ mười là manh mối đầu tiên của Bé Dư.
const A = -12, B = 0, C = 12, RAY = [-2.42, 0.082];      // đường ray: z, y mặt ray
const khung = (x, y, z, dist, pitch = 6, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40, ...(up ? { up } : {}) });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true];
const im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const V = 'deoem', DOI = ['call', 'doi'], THU = { tay: 1.002 };      // THU: tay trở lại dài như thường (bỏ trống thì khớp tay còn kẹt ở cỡ dài khi bé bấm lùi)
// ── phòng tiệc: bốn chiếc bánh nở phồng; ba chỗ nảy trong trò chơi (bàn trái, dưới sàn rồi đầu Dẻo, bàn phải)
const MB = 0.452, BANH = ['b1', 'b2', 'b3', 'b4'], KH = [[0.24, 0.03], [-0.07, 0.04], [0.09, -0.06], [-0.24, -0.02]];
const NAY = { b2: [[A + 1.74, MB, -1.66], [A + 2.14, MB, -1.80], [A + 1.94, MB, -1.58]], b3: [[A + 1.25, 0.86, -0.70], [A + 1.66, 0.07, -0.56], [A + 1.92, 0.07, -0.80], [A + 1.64, 0.07, -0.92]], b4: [[A + 3.02, MB, -1.66], [A + 3.40, 0.07, -0.98], [A + 3.12, 0.07, -0.66], [A + 3.24, MB, -1.74]] };
const NO = [0, 0.42, 0.56, 0.70, 0.84, 1];      // bụng vua to dần sau mỗi chiếc bánh
// ── ga: bảy toa, thứ tự toa kêu
const TOA = (k) => B + 1.99 - 0.9 * (k - 1), TAU = { ga: [B + 3.05, RAY[1], RAY[0]], shop: [C - 5.90, RAY[1], RAY[0]] }, KEU = [4, 7, 2, 6, 3, 5, 1], SAN = [B - 0.25, -1.30];
// ── cửa hàng: vệt sáng ngoằn ngoèo (giống VET trong props.py), chỗ mười viên bi nằm; sân cát: chín viên nằm lộn xộn
const DUONG = [[-3.90, -1.72], [-3.26, -0.52], [-2.66, -1.66], [-2.04, -0.50], [-1.52, -1.50]].map(([x, z]) => [C + x, z < -1 ? 0.075 : 0.035, z]);
const BI4 = [[-3.80, -1.30], [-3.44, -1.02], [-3.38, -0.46], [-3.02, -0.86], [-2.86, -1.52], [-2.42, -1.54], [-2.46, -1.04], [-2.02, -0.76], [-1.86, -0.42], [-1.62, -1.10]].map(([x, z]) => [C + x, z]);
const BI5 = [[2.36, -0.94], [2.50, -0.52], [2.80, -0.78], [2.74, -0.34], [3.10, -0.98], [3.20, -0.50], [3.46, -0.76], [3.62, -0.40], [3.82, -0.96]].map(([x, z]) => [C + x, z]);
const RBI = 0.068, HANG = [C + 4.76, 0.045, -2.42], DONG = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((i) => `d${i}`);
const cr = (a, b, c, d, t) => 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t), tren = (u, j) => { const n = DUONG.length - 1, x = u * n, i = Math.min(n - 1, Math.floor(x)), g = (k) => DUONG[Math.max(0, Math.min(n, k))][j]; return cr(g(i - 1), g(i), g(i + 1), g(i + 2), x - i); };
const GOM = BI4.map(([x, z]) => { let b = 9, u = 0; for (let k = 0; k <= 80; k++) { const d = Math.hypot(tren(k / 80, 0) - x, tren(k / 80, 2) - z); if (d < b) { b = d; u = k / 80; } } return Math.min(0.95, u); });      // túi đi tới đâu thì viên bi nào nhảy vào

const smooth = (t) => t * t * (3 - 2 * t), D2R = Math.PI / 180;
const xoay = (a, face) => Math.atan2(face[0] - a.curX, face[1] - a.curZ) * 180 / Math.PI;
const dangCung = (a, c) => { a.__dang = a.__lacD = { from: c, to: c, t0: -1e9, ms: 1 }; };
const gan = ({ world, cast }, key, id, khop, d, r = [0, 0, 0], k0 = 1) => {      // gắn một món vào khớp của người, đi theo mọi cử động
  const e = world.props[key], a = cast.actors[id], h = a?.bones?.[khop]?.e; if (!e || !h) return null; for (const o of Object.values(cast.actors)) if (o.heldProp?.ent === e) cast.releaseProp(o.spec.id); const k = 1 / a.normScale; e.enabled = true; e.__touched = true; e.__anim = null;
  if (e.parent !== h) e.reparent(h); e.setLocalScale(k * k0, k * k0, k * k0); e.setLocalPosition(d[0] * k, d[1] * k, d[2] * k); e.setLocalEulerAngles(...r); return e;
};
const mieng = (cast) => { const q = cast.actors.deoem.bones.mouth.e.getPosition(); return [q.x, q.y, q.z]; };
const nutBi = (world, i) => world.P.node(`bi/b${i}`), Q = {};      // pc chỉ có trong trình duyệt
const lanBi = (e, x, y, z, x0, z0) => { Q.a ||= new pc.Quat(); Q.b ||= new pc.Quat(); Q.v ||= new pc.Vec3(); const dx = x - x0, dz = z - z0, d = Math.hypot(dx, dz); e.setPosition(x, y, z); if (d > 1e-5) { Q.v.set(dz / d, 0, -dx / d); Q.b.setFromAxisAngle(Q.v, d / RBI / D2R); e.setRotation(Q.a.mul2(Q.b, e.getRotation())); } };
const calls = {
  // vương miện giấy đội lên đầu Dẻo em: gắn vào khớp đầu nên lắc lư, bẹp, nhún theo người. lech = độ lệch sang bên
  doi(ctx, lech = 0) { const e = gan(ctx, 'vuongmien', V, 'head', [lech ? -0.052 : 0, lech ? 0.176 : 0.190, 0.004], [lech ? 4 : 0, 0, lech]); if (e) for (const n of ['to', 'gap', 'mu']) { const q = e.findByName(n); if (q) q.enabled = n === 'mu'; } },
  kepmui(ctx, on) { if (!on) { ctx.world.props.kep.enabled = false; return; } const e = gan(ctx, 'kep', 'deo', 'head', [0, 0.100, 0.128], [6, 0, 0], 1.35); if (!e || ctx.now) return; const k = e.getLocalScale().x; ctx.world.tween(380, (t) => e.setLocalScale(k, k, k * (0.4 + 0.6 * t + Math.sin(t * Math.PI) * 0.5))); },
  // bụng no: k 0 (xẹp) tới 1 (tròn như quả bóng)
  phong(ctx, k, ms = 420) {
    const { world, cast, now } = ctx, a = cast.actors[V], e = gan(ctx, 'bung', V, 'spine', [0, 0.035, 0.022]); if (!e) return; const s0 = now ? k : (a.__no || 0), S = 1 / a.normScale; a.__no = k; const me = a.__noT = {};
    const dat = (v, w = 0) => { const s = S * (0.62 + 0.74 * v); e.enabled = v > 0.02; e.setLocalScale(s * (1 + w), s * (1 - w), s * (1 + w)); e.setLocalPosition(0, (0.030 - 0.026 * v) * S, (0.012 + 0.038 * v) * S); };
    if (now || !ms) { dat(k); return; } world.tween(ms, (t) => { if (a.__noT !== me) return; const o = 1 + Math.sin(t * Math.PI * 3) * (1 - t) * 0.10; dat((s0 + (k - s0) * smooth(t)) * o, Math.sin(t * Math.PI * 4) * (1 - t) * 0.10); });
  },
  // bánh nảy tưng tưng trên khay Nếp đang bưng
  tungkhay({ world, now }, i) {
    const e = world.props[`b${i}`], t = world.props.khaylon, o = KH[i - 1]; if (!e) return; e.enabled = true; e.__touched = true; const me = e.__anim = {}, w = 430 + i * 57, cao = 0.12 + 0.05 * (i % 3);
    const dat = (y, q) => { const p = t.getPosition(); e.setPosition(p.x + o[0], p.y + 0.024 + y, p.z + o[1]); e.setLocalScale(1.05 * (1 + q), 1.05 * (1 - q), 1.05 * (1 + q)); }; dat(0, 0); if (now) { world.tween(90000, (k) => { if (e.__anim === me) { const u = (k * 90000 / w) % 1; dat(Math.sin(Math.PI * u) * cao, Math.pow(Math.abs(Math.cos(Math.PI * u)), 5) * 0.16); } }); return; }
    world.tween(90000, (k) => { if (e.__anim !== me) return; const u = (k * 90000 / w) % 1; dat(Math.sin(Math.PI * u) * cao, Math.pow(Math.abs(Math.cos(Math.PI * u)), 5) * 0.16); });
  },
  // bánh nhảy khỏi khay, nảy lung tung quanh phòng cho tới khi bé chạm
  tung({ world }, b, ms = 760, cao = 0.42) {
    const e = world.props[b], S = NAY[b]; if (!e) return; e.enabled = true; e.__touched = true; const me = e.__anim = {}, p = e.getPosition(), P0 = [p.x, p.y, p.z];
    world.tween(120000, (k) => { if (e.__anim !== me) return; const t = k * 120000 / ms, i = Math.floor(t), u = t - i, f = i ? S[(i - 1) % S.length] : P0, g = S[i % S.length], q = Math.pow(Math.abs(Math.cos(Math.PI * u)), 6) * 0.20, h = Math.max(cao, cao + (g[1] - f[1]) * 0.5); e.setPosition(f[0] + (g[0] - f[0]) * u, f[1] + (g[1] - f[1]) * u + Math.sin(Math.PI * u) * h, f[2] + (g[2] - f[2]) * u); e.setLocalScale(1.35 * (1 + q), 1.35 * (1 - q), 1.35 * (1 + q)); e.setLocalEulerAngles(0, t * 70, Math.sin(Math.PI * 2 * u) * 13); });
  },
  // bánh bay cong vào miệng vua, bụng phình thêm một nấc
  an(ctx, b, no, ms = 620) {
    const { world, cast, now, later, run } = ctx, e = world.props[b]; if (!e) return; if (now) { e.__anim = null; e.enabled = false; e.setLocalScale(1, 1, 1); calls.phong(ctx, no); return; }
    const me = e.__anim = {}, p = e.getPosition(), x0 = p.x, y0 = p.y, z0 = p.z, s0 = Math.max(1.15, e.getLocalScale().x); run(['pose', V, 'gasp', [A + 2.72, 1.2]]);
    world.tween(ms, (k) => { if (e.__anim !== me) return; const m = mieng(cast), f = k * k * (2 - k), s = s0 * (k < 0.72 ? 1 : 1 - (k - 0.72) * 2.2); e.setPosition(x0 + (m[0] + 0.02 - x0) * f, y0 + (m[1] - 0.05 - y0) * f + Math.sin(Math.PI * Math.min(1, k)) * 0.42, z0 + (m[2] + 0.05 - z0) * f); e.setLocalScale(s, s, s); e.setLocalEulerAngles(0, 0, -300 * k);
      if (k >= 1) { e.enabled = false; e.__anim = null; e.setLocalScale(1, 1, 1); run(['emit', 'star', { at: V, d: [0, 0.02, 0.12] }, { n: 5 }]); run(['nhun', V, 0.07, 1, 380]); run(['pose', V, 'idle', [A + 2.72, 1.2], true]); calls.phong({ ...ctx, now: false }, no); } });
  },
  // nghiêng ngả tại chỗ quanh một dáng: o = { deg, hz, ms, s, r, y, tho (thở phập phồng), giu (giữ dáng khi hết) }
  lac({ world, cast, now }, id, o = {}) {
    const a = cast.actors[id]; if (!a) return; const { deg = 8, hz = 2, ms = 1500, tho = 0 } = o, s = o.s || [1, 1, 1], r = o.r || [0, 0, 0], y = o.y || 0; if (now) { if (o.s) dangCung(a, { s, r, y }); return; } const me = a.__lac = {}; let mine = null;
    world.tween(ms, (k) => { if (a.__lac !== me || a.__bay || (mine && a.__dang !== mine)) return; const t = k * ms / 1000, f = Math.min(1, t * 5, (1 - k) * 5), w = Math.sin(t * hz * 2 * Math.PI) * f, h = Math.sin(t * hz * 2 * Math.PI) * tho * f; dangCung(a, { s: [s[0] * (1 - h * 0.5), s[1] * (1 + h), s[2] * (1 - h * 0.5)], r: [r[0], r[1], r[2] + (r[0] ? 0 : w * deg)], y: y + (r[0] ? Math.abs(w) * deg * 0.0016 : 0) }); mine = a.__dang; });
  },
  // tròn quá nên lăn: người vẫn được lệnh đi, thân lộn vòng theo bước. vong = số vòng
  lan({ world, cast, now }, id, ms = 1500, vong = 2) {
    const a = cast.actors[id]; if (!a || now) return; const me = a.__lac = {}, h = 0.21; let mine = null; world.tween(ms, (k) => { if (a.__lac !== me || (mine && a.__dang !== mine)) return; const t = vong * 360 * (k < 0.5 ? 2 * k * k * 0.5 + k * 0.5 : 1 - (2 * (1 - k) * (1 - k) * 0.5 + (1 - k) * 0.5)), c = Math.cos(t * D2R), b = k >= 1 ? 0 : 1; dangCung(a, { s: [1 + 0.1 * b, 1 - 0.14 * b, 1 + 0.1 * b], r: [k >= 1 ? 0 : t % 360, 0, 0], y: h * (1 - c) * b }); mine = a.__dang; });
  },
  // nhảy phốc một cái tới chỗ khác theo đường cong (lên toa tàu, xuống sân ga)
  nhay({ world, cast, now }, id, to, face, ms = 620, cao = 0.42, xong = null) {
    const a = cast.actors[id]; if (!a) return; a.__lac = null; a.__dang = a.__dangNow = null; const put = (x, z, yaw) => cast.setActorImmediate(id, { x, z, yaw, pose: 'idle', ignoreCollisions: true });
    if (now) { put(to[0], to[1], 0); a.goalYaw = a.curYaw = xoay(a, face); return; }
    const x0 = a.curX, z0 = a.curZ, y0 = world.heightFn(x0, z0), y1 = world.heightFn(to[0], to[1]), yaw = Math.atan2(to[0] - x0, to[1] - z0) * 180 / Math.PI, me = a.__hop = {};
    world.tween(ms, (k) => { if (a.__hop !== me) return; const x = x0 + (to[0] - x0) * k, z = z0 + (to[1] - z0) * k; put(x, z, yaw); a.holder.setLocalPosition(0, k >= 1 ? 0 : y0 + (y1 - y0) * k + Math.sin(Math.PI * k) * cao - world.heightFn(x, z), 0); if (k >= 1) { a.goalYaw = xoay(a, face); a.__hop = null; xong?.(); } });
  },
  // toa thứ k kêu "Còn trống!": biển bật lên, toa nhún nhảy. k = 0 là im hết
  keu({ world, run, now, cast }, k) {
    if (k === KEU[0]) { cast.actors[V].__cho = null; world.__voi = 0; }
    const me = world.__keu = {}; for (let i = 1; i <= 7; i++) { const e = world.props[`bien${i}`]; if (i !== k && e?.enabled) { e.__anim = null; e.enabled = false; e.setLocalScale(1, 1, 1); } const n = world.P.node(`tau/toa${i}`); if (n?.__rest) n.setLocalPosition(n.__rest.p); }
    if (!k || now) return; const e = world.props[`bien${k}`], n = world.P.node(`tau/toa${k}`), r = n.__rest.p, h = [TOA(k), 0.42, RAY[0]]; e.enabled = true; e.__touched = true; run(['emit', 'notes', { at: `tau/toa${k}`, d: [0, 0.95, 0.1] }, { ms: 1400, rate: 5, area: [0.2, 0.04, 0.03] }]);
    world.tween(120000, (t) => { if (world.__keu !== me) return; const s = t * 120, y = Math.abs(Math.sin(s * 7.2)) * 0.065, g = Math.min(1, s / 0.26), b = g < 1 ? g * (1.9 - 0.9 * g) : 1; n.setLocalPosition(r.x, r.y + y, r.z); e.setPosition(h[0], h[1] + y * 1.5, h[2]); e.setLocalScale(b, b, b); e.setLocalEulerAngles(0, 0, Math.sin(s * 7.2) * 9); });
  },
  // vua nhảy vào toa k, đáp xuống lảo đảo hơn lần trước; rồi tới lượt toa kế tiếp kêu
  phoc(ctx, i) {
    const { world, cast, later, run, now } = ctx, k = KEU[i], a = cast.actors[V]; if (!now && (a.__hop || a.__cho?.length)) { a.__cho ||= []; if (!a.__cho.includes(i)) a.__cho.push(i); return; } const x = TOA(k), xa = Math.abs(a.curX - x), ms = 430 + xa * (world.__voi ? 40 : 95); calls.keu(ctx, 0); calls.nhay(ctx, V, [x, RAY[0]], [x + (i % 2 ? 0.5 : -0.5), 2], ms, 0.38 + xa * 0.10); if (now) return;
    later(ms + 30, () => { const n = world.P.node(`tau/toa${k}`), r = n.__rest.p; world.tween(420, (t) => n.setLocalPosition(r.x, r.y - Math.sin(t * Math.PI) * (1 - t) * 0.07, r.z)); run(['emit', 'dust', [x, 0.52, RAY[0] + 0.28], { n: 4 }]); run(['fx', [x, 1.0, RAY[0]]]); calls.lac(ctx, V, { deg: 4 + i * 4, hz: 2.4, ms: 1300 + i * 120 }); });
    calls.tiep(ctx);
    if (i < KEU.length - 1) later(ms * 0.75, () => { if (!a.__cho?.length) calls.keu(ctx, KEU[i + 1]); });
  },
  tiep(ctx) { const a = ctx.cast.actors[V]; ctx.later(60, () => { if (a.__hop) { calls.tiep(ctx); return; } const c = a.__cho; if (!c?.length) return; ctx.world.__voi = 1; const j = c.shift(); a.__cho = null; calls.phoc(ctx, j); if (c.length) a.__cho = c; }); },      // chạm nhanh quá thì vua nhảy lần lượt, không bỏ toa nào
  trong6({ world, run, now }, on = 1) { world.__keu = {}; for (let k = 2; k <= 7; k++) { const e = world.props[`bien${k}`]; if (!on) { e.enabled = false; continue; } e.setPosition(TOA(k), 0.42, RAY[0]); e.setLocalEulerAngles(0, 0, 0); if (now) { e.enabled = true; e.setLocalScale(1, 1, 1); } else run(['delay', 500 + (k - 2) * 170, ['call', 'bat1', k]]); } },
  bat1({ world }, k) { const e = world.props[`bien${k}`], me = e.__anim = {}; e.enabled = true; e.__touched = true; world.tween(5200, (t) => { if (e.__anim !== me) return; const s = t * 5.2, g = Math.min(1, s / 0.3), b = g < 1 ? g * (1.9 - 0.9 * g) : 1; e.setLocalScale(b, b, b); e.setLocalEulerAngles(0, 0, Math.sin(s * 9 + k) * 8 * (1 - t)); }); },
  // tàu ì ạch sang cửa hàng, vua đứng ở toa một; cả nhà tới trước. tauvao = bé chạm sang câu mới thì tàu vào ga nhanh
  tauchay({ world, cast, later }, ms, xuong, cho, face) {
    const e = world.props.tau, a = cast.actors.deoem, x1 = TAU.shop[0], dx = a.curX - TAU.ga[0], riding = Math.abs(a.curZ - RAY[0]) < 0.3 && dx < 0 && dx > -7; e.setPosition(...TAU.ga); const me = world.__tau = { x: TAU.ga[0], v: (x1 - TAU.ga[0]) / ms * 1000 * 1.08 }; let t0 = 0;
    world.tween(40000, (k) => {
      if (world.__tau !== me) return; const h = (k - t0) * 40; t0 = k; const left = x1 - me.x; me.x += Math.min(left, Math.min(me.v, left * 2.6 + 0.25) * h); const now_ = me.x >= x1 - 0.004; if (now_) me.x = x1; e.setPosition(me.x, TAU.ga[1] + Math.abs(Math.sin(k * 40 * 6)) * 0.006, TAU.ga[2]);
      if (riding && !now_) { cast.setActorImmediate(V, { x: me.x + dx, z: RAY[0], yaw: 50, pose: 'idle', ignoreCollisions: true }); a.holder.setLocalPosition(0, 0.42 - world.heightFn(me.x + dx, RAY[0]), 0); }
      if (now_) { world.__tau = null; if (riding) { a.holder.setLocalPosition(0, 0, 0); calls.nhay({ world, cast, now: false }, V, xuong, cho, 560, 0.4, () => later(30, () => cast.walkTo(V, cho[0], cho[1], { speed: 3.8, facePos: face }))); } }
    });
  },
  tauvao({ world, now }) { if (!world.__tau) { world.props.tau.setPosition(...TAU.shop); return; } if (now) return; world.__tau.v = Math.max(world.__tau.v, (TAU.shop[0] - world.__tau.x) / 0.7); },
  // túi toạc: mười viên bi bắn ra, rơi, lăn về chỗ của mình
  tan({ world, now }, cho = 'shop') {
    const S = cho === 'shop' ? BI4 : BI5, p = world.props.tui.getPosition(), o = cho === 'shop' ? [p.x, p.y + 0.12, p.z + 0.16] : [p.x + 0.26, p.y + 0.06, p.z + 0.04];
    for (let i = 1; i <= 10; i++) { const e = nutBi(world, i); if (!e) continue; const g = S[i - 1]; if (!g) { e.enabled = false; continue; } const [x, z] = g, y = world.heightFn(x, z) + RBI, me = e.__lan = {}; e.__gom = false; e.__touched = true; if (now) { e.enabled = true; e.setPosition(x, y, z); continue; }
      const nem = cho === 'shop' ? 0.42 : 0.10, bay = cho === 'shop' ? 0.55 : 0.12, ms = 1500 + (i * 137) % 500, tre = (i - 1) * (cho === 'shop' ? 45 : 170) / ms; let lx = o[0], lz = o[2]; e.enabled = false;
      world.tween(ms * (1 + tre), (q) => { if (e.__lan !== me) return; const k = q * (1 + tre) - tre; if (k <= 0) return; e.enabled = true; const f = 1 - (1 - k) ** 2.2, X = o[0] + (x - o[0]) * f, Z = o[2] + (z - o[2]) * f, Y1 = world.heightFn(X, Z) + RBI; let Y = Y1; if (k < nem) { const u = k / nem; Y = o[1] + (Y1 - o[1]) * u * u + Math.sin(Math.PI * u) * bay * (0.6 + (i % 4) * 0.18); } else if (k < nem + 0.22) Y = Y1 + Math.sin(Math.PI * (k - nem) / 0.22) * bay * 0.22; lanBi(e, X, Math.max(Y1, Y), Z, lx, lz); lx = X; lz = Z; }); }
  },
  gom({ world, run, now }, i) { const e = nutBi(world, i); if (!e || !e.enabled || e.__gom) return; if (now) { e.enabled = false; e.__lan = null; return; } e.__gom = true; const me = e.__lan = {}, p = e.getPosition(), x = p.x, y = p.y, z = p.z, t = world.props.tui; world.tween(360, (k) => { if (e.__lan !== me) return; const q = t.getPosition(); e.setPosition(x + (q.x - x) * k, y + (q.y + 0.24 - y) * k + Math.sin(Math.PI * k) * 0.30, z + (q.z - z) * k); if (k >= 1) { e.enabled = false; e.__lan = null; run(['emit', 'sparkle', { at: 'tui', d: [0, 0.28, 0] }, { n: 5 }]); } }); },
  gomhet({ world }) { for (let i = 1; i <= 10; i++) { const e = nutBi(world, i); if (e) { e.enabled = false; e.__lan = null; e.__gom = false; } } },
  // viên thứ mười lăn ra khỏi chỗ tối, ngập ngừng, rồi bị kéo tọt vào
  muoi(ctx) {
    const { world, now } = ctx, e = nutBi(world, 10); if (!e) return; if (now) { e.enabled = false; calls.chop(ctx, 1); return; } let mo = false; const o = [HANG[0] - 0.02, HANG[2] + 0.12], r = [C + 4.42, -1.88], me = e.__lan = {}; let lx = o[0], lz = o[1]; e.__touched = true; e.enabled = true;
    world.tween(4300, (k) => { if (e.__lan !== me) return; const t = k * 4.3, f = t < 1.5 ? 1 - (1 - t / 1.5) ** 2 : t < 2.5 ? 1 + Math.sin((t - 1.5) * 9) * 0.02 : t < 3.0 ? 1 - ((t - 2.5) / 0.5) ** 2 * 1.0 : 0, x = o[0] + (r[0] - o[0]) * f, z = o[1] + (r[1] - o[1]) * f; lanBi(e, x, world.heightFn(x, z) + RBI + 0.012, z, lx, lz); lx = x; lz = z; if (t >= 3.0) e.enabled = false; if (t >= 3.4 && !mo) { mo = true; calls.chop(ctx, 1); } });
  },
  chop({ world, run, now }, on = 1) {      // hai con mắt chớp chớp trong hốc tối
    const m = world.P.node('hang/mat'), n = world.P.node('hang/nham'); if (!m || !n) return; const me = world.__chop = {}; m.enabled = Boolean(on); n.enabled = false; if (!on || now) return; run(['size', 'hang/mat', 1, 260, 0.2]);
    world.tween(90000, (k) => { if (world.__chop !== me) return; const t = (k * 90) % 2.3, nh = (t > 1.05 && t < 1.17) || (t > 1.33 && t < 1.45); m.enabled = !nh; n.enabled = nh; });
  },
};
const theoBanh = (b) => { const p = window.__story.world.props[b].getPosition(), S = NAY[b], g = (j) => S.reduce((t, v) => t + v[j], 0) / S.length; return [g(0) * 0.45 + p.x * 0.55, g(1) * 0.45 + p.y * 0.55 + 0.10, g(2) * 0.45 + p.z * 0.55]; };
const phim = (x, z, d = 1.55) => khung(x, 0.60, z, d, 3);      // khung cận mặt Cốm mỗi khi "Khoan, chị hỏi một câu"

export const CHAPTER_SCRIPT = {
  n: 1, id: 'cuuchia-ch01', v: 2, icon: '👑', calls,
  cast: ['nep', 'khoai'],
  props: {
    vo: { zone: 'a', at: [A - 2.45, 0.08, -1.05], rot: [0, 8, 0] },
    vuongmien: { at: [A - 2.9, 0.5, -1.2], hidden: true, first: true, off: ['gap', 'mu'], hold: { socket: 'FRONT', offset: [0, 0.0, 0.2] } },
    sotay: { at: [A - 1.7, 0.4, -1.2], hidden: true, first: true, hold: { socket: 'FRONT', offset: [0, -0.02, 0.20], euler: [-14, 0, 0] } },
    khaylon: { zone: 'a', at: [A + 2.2, MB, -1.75], hidden: true, hold: { socket: 'FRONT', offset: [0, 0.0, 0.29] } },
    ...Object.fromEntries(BANH.map((b, i) => [b, { model: 'banh', zone: 'a', hidden: true, at: [A + 2.2 + KH[i][0], MB + 0.02, -1.75 + KH[i][1]] }])),
    bung: { at: [A + 3.5, 0.2, -1], hidden: true }, kep: { at: [A + 3, 0.5, -1], hidden: true },
    tau: { at: TAU.ga },
    ...Object.fromEntries([1, 2, 3, 4, 5, 6, 7].map((k) => [`bien${k}`, { model: 'bien', zone: 'b', hidden: true, at: [TOA(k), 0.42, RAY[0]] }])),
    tui: { zone: 'c', at: [C - 2.05, 0.4, -1.9], off: ['rach', 'va'], hold: { socket: 'FRONT', offset: [0, -0.10, 0.22] } },
    bi: { zone: 'c', at: [C, 0, 0], scale: 1.236, off: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((i) => `b${i}`) },
    vet: { zone: 'c', at: [C, 0, 0], hidden: true },
    dia: { zone: 'c', at: [C - 5.4, 0.3, 0.3], hidden: true, hold: { socket: 'FRONT', offset: [0, -0.09, 0.25] } },
    xo: { zone: 'c', at: [C + 1.76, 0.05, -1.08], rot: [0, 6, 0] },
    khan: { zone: 'c', at: [C + 1, 0.4, -0.5], hidden: true, hold: { socket: 'FRONT', offset: [0, 0.12, 0.22] } },
    bangcat: { zone: 'c', at: [C + 2.95, 0.05, -1.62], off: DONG },
    hang: { zone: 'c', at: HANG, rot: [0, -5, 0], off: ['mat', 'nham'] },
  },
  dress: [],
  scenes: [
    // ═════ Trang 1 · phòng Cốm
    { zone: 'a', light: 'morning', title: 'Phòng của Cốm',
      camera: { target: [A - 2.0, 1.16, -1.0], yaw: 0, pitch: 5, dist: 5.5, fov: 41 }, close: { target: [A - 2.2, 0.80, -1.0], yaw: 0, pitch: 7, dist: 3.6, fov: 41 },
      startActors: { com: { x: A - 3.45, z: -0.62, yaw: 50 }, sao: { x: A - 0.75, y: 1.36, z: -1.35, yaw: -25 } },
      setup: [['call', 'om', 0], ['gian', 'deo', THU], ['gian', V, THU]],
      cham: [],
      beats: [
        { goc: 't1.l1', do: [['rung', 'vo', 1300], ...sau(1700, ['rung', 'vo', 2600]), ...sau(500, im('com', [A - 2.4, -0.2])), ...sau(3900, ['emit', 'paper', { at: 'vo', d: [0, 0.10, 0] }, { n: 10 }], ['emit', 'dust', { at: 'vo', d: [0, 0.06, 0.1] }, { n: 7 }], im('com', [A - 2.4, -0.2], 'gasp'))] },
        { goc: 't1.l2', focus: khung(A - 2.35, 0.78, -1.0, 3.7, 8), do: [['rung', 'vo', 500], ...sau(300, ['bat', 'deo', 'vo', [A - 1.06, -1.46], [A - 1.6, 3]], ['emit', 'star', 'vo', { n: 8 }]), ...sau(1180, ['dang', 'deo', { s: [1.6, 0.28, 1.6], y: 0 }, 130], ['emit', 'dust', { at: 'deo', d: [0, -0.5, 0.1] }, { n: 6 }]), ...sau(1700, ['dang', 'deo', null, 260], ['nhun', 'deo', 0.18, 2, 800]), ...sau(1300, ['bat', 'bedeo', 'vo', [A - 2.95, -1.55], [A - 2.6, 3]], ['emit', 'star', 'vo', { n: 6 }]), ...sau(2300, ['bat', 'deoem', 'vo', [A - 1.92, -0.62], [A - 2.0, 3], { ms: 1100, cao: 1.0 }], ['emit', 'star', 'vo', { n: 6 }]), ...sau(3450, ['nhun', 'deoem', 0.30, 3, 1500], im('com', [A - 2.6, 1], 'cheer'))] },
        { goc: 't1.l3', focus: khung(A - 2.92, 0.50, -0.55, 2.15, 6, 0), do: [['walk', 'deoem', [A - 2.74, -0.46], [A - 3.2, 0.1], 2.2, 'reachTouch'], ...sau(900, noi(V, [A - 3.1, 0.6], 'reachTouch')), ...sau(3000, noi(V, [A - 2.8, 1.2], 'cheer')), im('deo', V), im('com', V), ['face', 'bedeo', V]] },
        { goc: 't1.l4', focus: khung(A - 2.72, 0.56, -0.95, 2.9, 7, 0), do: [['show', 'vuongmien'], ['hold', 'bedeo', 'vuongmien'], ['walk', 'deoem', [A - 1.95, -0.62], [A - 2.4, 0.6], 2.0], ['walk', 'bedeo', [A - 2.72, -1.62], [A - 2.45, 1.5], 1.5, 'holdShow'], noi('com', [A - 2.6, 0.8])],
          interactive: { type: 'tap', seq: true, hint: '👑 Chạm tờ giấy để gấp vương miện!', focus: khung(A - 2.4, 0.50, -1.1, 2.6, 7, 0), settleMs: 1300,
            targets: [
              { at: 'vuongmien', size: 92, do: [['hide', 'vuongmien/to'], ['show', 'vuongmien/gap'], ['size', 'vuongmien/gap', 1, 280, 0.6], ['emit', 'paper', 'vuongmien', { n: 5 }]] },
              { at: 'vuongmien', size: 92, do: [['hide', 'vuongmien/gap'], ['show', 'vuongmien/mu'], ['size', 'vuongmien/mu', 1, 320, 0.5], ['fx', 'vuongmien']] },
              { at: 'vuongmien', size: 92, do: [['put', 'vuongmien', { at: 'deoem', d: [0, 0.10, 0] }, [0, 0, 0], 800, 0.35], ...sau(820, DOI, im(V, [A - 2.0, 1.6], 'cheer'), ['fx', { at: 'deoem', d: [0, 0.2, 0] }])] }],
            onDone: [DOI, im('bedeo', [A - 2.4, 1.4], 'clap')] } },
        { goc: 't1.l5', focus: khung(A - 1.84, 0.46, -0.82, 1.95, 1, 0), do: [DOI, ['call', 'nhay', V, [A - 1.84, -0.86], [A - 1.9, 2], 560, 0.42], ...sau(640, noi(V, [A - 1.9, 2], 'cheer'), ['dang', V, { s: [0.92, 1.28, 0.92], y: 0 }, 260]), ...sau(2400, noi(V, [A - 1.0, 1.2], 'pointAt')), ...sau(3600, noi(V, [A - 1.9, 2], 'holdShow')), ['walk', 'bedeo', [A - 3.0, -1.62], [A - 2.6, 1.0], 1.4]] },
        { goc: 't1.l6', focus: phim(A - 3.36, -0.62), do: [DOI, noi('com', [A - 3.15, 2.4], 'pointAt'), ...sau(1700, noi('com', [A - 3.0, 2.0])), ['dang', V, { s: [0.92, 1.28, 0.92], y: 0 }, 0], im(V, 'com'), im('bedeo', 'com'), im('deo', 'com')] },
        { goc: 't1.l7', focus: khung(A - 1.90, 0.44, -0.86, 1.65, 2, 0), do: [['dang', V, null, 200], noi(V, [A - 1.9, 2], 'holdShow'), ['nhun', V, 0.16, 3, 1300], ...sau(1400, noi(V, [A - 1.8, 2], 'cheer')), ['walk', 'bedeo', [A - 2.50, -1.56], [A - 2.4, 2], 1.8]] },
        { goc: 't1.l8', focus: khung(A - 2.44, 0.52, -1.5, 1.6, 4, 0), do: [['show', 'sotay'], ['hold', 'bedeo', 'sotay'], ['walk', 'bedeo', [A - 2.50, -1.56], [A - 2.4, 2], 1.8, 'holdShow'], noi('bedeo', [A - 2.4, 2], 'holdShow'), ['size', 'sotay', 1, 300, 0.2], im('deo', 'bedeo')] },
        { goc: 't1.l9', focus: khung(A - 1.35, 0.46, -1.0, 2.35, 13, 0), do: [['walk', 'bedeo', [A - 2.95, -1.60], [A - 1.8, 0.2], 2.4], noi('deo', [A - 1.3, 1.4], 'wave'), ...sau(1900, ['call', 'nhay', 'deo', [A - 1.26, -1.02], [A - 4, -1.02], 520, 0.55]), ...sau(2460, ['dang', 'deo', { s: [1.75, 1.25, 0.13], r: [-90, 0, 0], y: 0.045 }, 240], ['emit', 'dust', [A - 0.9, 0.10, -0.85], { n: 6 }]), ...sau(2700, im(V, [A - 0.8, -0.4], 'clap'))] },
        { goc: 't1.l10', focus: khung(A - 0.98, 0.32, -1.0, 2.0, 21, 0), do: [['enter', 'deo', [A - 1.26, -1.02], [A - 4, -1.02]], ['dang', 'deo', { s: [1.75, 1.25, 0.13], r: [-90, 0, 0], y: 0.045 }, 0], ...sau(500, ['walk', V, [A - 0.88, -1.02], [A + 1, -0.4], 0.75]), ...sau(200, ['call', 'lac', 'deo', { s: [1.75, 1.25, 0.13], r: [-90, 0, 0], y: 0.045, deg: 26, hz: 6, ms: 7000 }]), ...sau(1500, ['call', 'lac', V, { deg: 24, hz: 1.7, ms: 5600, s: [1, 1, 1], y: 0.05 }]), ...sau(2300, noi(V, [A - 0.5, 1.2], 'gasp')), im('com', [A - 1.6, 0.2], 'clap'), im('bedeo', [A - 1.4, 0.2])] },
      ] },
    // ═════ Trang 2 · phòng tiệc
    { zone: 'a', light: 'day', title: 'Phòng tiệc của vua', travelMs: 3300,
      camera: { target: [A + 2.05, 1.08, -1.3], yaw: 0, pitch: 5, dist: 5.0, fov: 41 }, close: { target: [A + 2.2, 0.82, -1.6], yaw: 0, pitch: 9, dist: 3.6, fov: 41 },
      startActors: { com: { x: A + 0.52, z: -0.74, yaw: 35 }, nep: { x: A + 1.95, z: -2.44, yaw: 0 }, deo: { x: A + 1.25, z: -0.70, yaw: 60 }, deoem: { x: A + 2.62, z: -1.0, yaw: -10 }, bedeo: { x: A + 3.10, z: -2.44, yaw: 0 }, sao: { x: A + 0.95, y: 1.42, z: -1.9, yaw: 15 } },
      setup: [DOI, ['hide', 'sotay'], ['show', 'khaylon'], ['hold', 'nep', 'khaylon'], ...[1, 2, 3, 4].map((i) => ['call', 'tungkhay', i])],
      cham: [],
      beats: [
        { goc: 't2.l1', focus: khung(A + 2.10, 0.74, -1.6, 3.7, 6, 0), do: [DOI, noi('nep', [A + 2.3, 1], 'holdShow'), ...[1, 2, 3, 4].map((i) => ['call', 'tungkhay', i]), im(V, [A + 2.5, 0.6], 'cheer'), ...sau(1500, im(V, [A + 2.5, 0.6], 'gasp')), im('com', [A + 1.6, 1.2], 'cheer'), im('deo', [A + 2.2, 0.5])] },
        { goc: 't2.l2', focus: khung(A + 2.42, 0.50, -1.35, 2.15, 7, 0), do: [im(V, [A + 2.6, 0.8], 'gasp'), ...sau(350, ['call', 'an', 'b1', NO[1], 820]), ...sau(500, im('nep', [A + 2.4, 0.6], 'holdShow')), ['fly', 'sao', [A + 3.16, 0.80, -1.15], [A + 2.9, 2.4], 1.8], ...sau(1700, noi('sao', [A + 2.9, 2.4], 'cheer'))] },
        { goc: 't2.l3', focus: khung(A + 2.12, 0.58, -1.15, 2.95, 10, 0), do: [['call', 'an1', 'b1'], ['fly', 'sao', [A + 0.95, 1.42, -1.9], [A + 2, 1]], ...['b2', 'b3', 'b4'].flatMap((b, i) => sau(250 + i * 330, ['call', 'tung', b, 760 + i * 70, 0.40 + i * 0.05])), im('nep', [A + 2.3, 1], 'gasp'), im('deo', [A + 1.9, 0.6], 'gasp'), im('com', [A + 1.6, 0.4], 'gasp'), im(V, [A + 2.6, 1.0], 'gasp')],
          interactive: { type: 'tap', hint: '🧁 Chạm vào bánh đang nảy!', focus: khung(A + 2.12, 0.58, -1.15, 2.95, 10, 0), settleMs: 1500,
            targets: ['b2', 'b3', 'b4'].map((b) => ({ at: () => theoBanh(b), size: 118, do: [['call', 'anke', b]] })),
            onDone: [['call', 'an3'], im(V, [A + 2.7, 1.2], 'cheer'), im('nep', [A + 2.5, 0.6], 'clap')] } },
        { goc: 't2.l4', focus: khung(A + 2.62, 0.52, -1.2, 2.1, 6, 0), do: [['call', 'an3'], ['fly', 'sao', [A + 3.20, 0.74, -1.10], [A + 2.9, 2.4], 1.9], ...sau(700, noi('sao', [A + 2.9, 2.4], 'cheer')), noi('sao', [A + 2.9, 2.4], 'pointAt'), im(V, [A + 2.8, 1.2], 'clap'), ['nhun', V, 0.08, 3, 1300]] },
        { goc: 't2.l5', focus: khung(A + 2.54, 0.36, -1.0, 1.6, 4, 0), do: [['fly', 'sao', [A + 0.95, 1.42, -1.9], [A + 2, 1]], noi(V, [A + 2.55, 1.4]), ['call', 'lac', V, { deg: 7, hz: 1.3, ms: 5200 }], ...sau(1300, noi(V, [A + 2.5, 1.4], 'clap'))] },
        { goc: 't2.l6', focus: khung(A + 2.26, 0.48, -0.85, 1.9, 5, 0), do: [['walk', 'deo', [A + 1.94, -0.86], [A + 2.7, -0.2], 1.6, 'bendPull'], ...sau(700, noi('deo', [A + 2.5, 0.4], 'bendPull')), ...sau(2100, noi('deo', [A + 2.3, 0.9], 'clap')), im(V, [A + 2.2, 0.8])] },
        { goc: 't2.l7', focus: khung(A + 2.78, 0.58, -1.5, 2.3, 5, 0), do: [['show', 'sotay'], ['hold', 'bedeo', 'sotay'], noi('bedeo', [A + 2.8, 0.6], 'holdShow'), ...sau(3000, noi('bedeo', [A + 2.3, 0.2], 'holdShow')), im('deo', [A + 2.9, -1.4], 'gasp'), im('nep', [A + 2.9, 0], 'holdShow')] },
        { goc: 't2.l8', focus: khung(A + 2.28, 0.44, -0.92, 1.8, 4, 0), do: [im('deo', [A + 2.1, 1.6]), ...sau(500, ['call', 'kepmui', 1], ['fx', { at: 'deo', d: [0.02, -0.02, 0.2] }], ['nhun', 'deo', 0.06, 1, 400]), im(V, [A + 2.4, 1.4]), ...sau(2100, ['call', 'phong', NO[5], 1500], im(V, [A + 2.4, 1.4], 'gasp')), ...sau(3700, ['call', 'lac', V, { deg: 14, hz: 1.1, ms: 3000 }])] },
        { goc: 't2.l9', focus: khung(A + 1.42, 0.40, -0.6, 2.6, 9, 0), do: [['call', 'kepmui', 1], ['call', 'phong', NO[5], 0], noi('com', [A + 1.2, 1.0]), ...sau(700, ['walk', V, [A + 1.26, -0.32], [A + 1.3, 2], 1.4], ['call', 'lan', V, 1700, 2]), ...sau(1100, im('com', [A + 1.6, 0.4], 'gasp')), ...sau(2500, ['call', 'lac', V, { deg: 16, hz: 1.2, ms: 2600 }]), ...sau(2700, noi('com', [A + 1.3, 1.2], 'cheer')), ['hide', 'sotay']] },
      ] },
    // ═════ Trang 3 · ga tàu hoàng gia
    { zone: 'b', light: 'day', title: 'Ga tàu hoàng gia', travelMs: 5300,
      camera: { target: [B - 0.45, 1.14, -1.3], yaw: 0, pitch: 7, dist: 6.0, fov: 41 }, close: { target: [B, 0.74, -1.0], yaw: 0, pitch: 9, dist: 4.0, fov: 41 },
      leave: [['call', 'lan', V, 5000, 7]],
      startActors: { com: { x: B - 3.35, z: -0.36, yaw: 30 }, deo: { x: B - 4.05, z: -0.78, yaw: 40 }, bedeo: { x: B + 2.92, z: -0.86, yaw: -25 }, deoem: { x: SAN[0], z: SAN[1], yaw: 0 }, sao: { x: B - 1.75, y: 1.36, z: -1.3, yaw: 20 } },
      setup: [DOI, ['emit', 'steam', { at: 'tau', d: [0.33, 0.98, 0] }, { loop: true, rate: 3, area: [0.03, 0.02, 0.03] }]],
      cham: [],
      beats: [
        { goc: 't3.l1', do: [DOI, ['show', 'sotay'], ['hold', 'bedeo', 'sotay'], noi('bedeo', [B + 2.2, 1.2], 'holdShow'), ['emit', 'steam', { at: V, d: [0, -0.05, 0.1] }, { ms: 900, rate: 18, area: [0.05, 0.03, 0.03] }], ['call', 'phong', 0, 1100], ['call', 'lac', V, { deg: 12, hz: 4, ms: 1100 }], ['call', 'kepmui', 0], ...[1, 2, 3, 4, 5, 6, 7].flatMap((k) => sau(1300 + k * 260, ['glow', `tau/toa${k}`, 0, 600, 0.45])), ...sau(1400, im(V, [B + 0.4, 1.6], 'cheer')), im('com', [B - 1.6, 1])] },
        { goc: 't3.l2', focus: phim(B - 3.26, -0.36), do: [DOI, noi('com', [B - 3.05, 2.6], 'pointAt'), ...sau(1700, noi('com', [B - 2.9, 2.2])), im(V, 'com'), im('bedeo', 'com', 'holdShow'), im('deo', 'com')] },
        { goc: 't3.l3', focus: khung(SAN[0], 0.50, SAN[1], 2.1, 5, 0), do: [noi(V, [SAN[0] + 0.2, 1.6], 'cheer'), ['nhun', V, 0.34, 5, 2600], ...sau(2700, noi(V, [SAN[0] - 0.5, 1.6], 'pointAt'))] },
        { goc: 't3.l4', focus: khung(B - 0.72, 0.66, -2.2, 4.35, 10, 0), do: [im(V, [SAN[0] - 0.8, 1], 'gasp'), ['fly', 'sao', [B - 0.7, 1.62, -1.9], [B - 0.7, 3]], ...sau(500, ['call', 'keu', KEU[0]])],
          interactive: { type: 'tap', seq: true, hint: '🚃 Toa nào kêu, chạm vào toa ấy!', focus: khung(B - 0.72, 0.66, -2.2, 4.35, 10, 0), settleMs: 2700,
            targets: KEU.map((k, i) => ({ at: [TOA(k), 0.62, RAY[0]], size: 92, do: [['call', 'phoc', i]] })),
            onDone: [['call', 'keu', 0], ['call', 'toa1'], im('com', [B - 2, 0], 'cheer')] } },
        { goc: 't3.l5', focus: khung(B - 0.72, 0.72, -2.0, 4.45, 8, 0), do: [['call', 'keu', 0], ['call', 'toa1'], ['fly', 'sao', [B - 0.7, 1.25, -1.35], [B - 0.6, 3], 1.4], noi('sao', [B - 0.6, 3], 'cheer'), im(V, [TOA(1) - 0.3, 2]), ['call', 'lac', V, { deg: 20, hz: 1.2, ms: 6000 }], ...[1, 2, 3, 4, 5, 6, 7].flatMap((k) => sau(700 + k * 330, ['glow', `tau/toa${k}`, 0, 620, 0.55]))] },
        { goc: 't3.l6', focus: khung(TOA(1) - 0.02, 0.74, RAY[0], 1.5, 6, 0), do: [['fly', 'sao', [B - 1.75, 1.36, -1.3], [B, 2]], noi(V, [TOA(1) - 0.1, 2], 'holdShow'), ['call', 'lac', V, { s: [1.06, 0.94, 1.06], deg: 9, hz: 1.2, ms: 9000, tho: 0.10 }], ['emit', 'drops', { at: V, d: [0, 0.16, 0.1] }, { ms: 2600, rate: 4, area: [0.1, 0.02, 0.02] }]] },
        { goc: 't3.l7', focus: khung(B - 1.42, 0.72, -1.5, 4.5, 8, 0), do: [['dang', V, { s: [1.08, 0.86, 1.08], y: 0 }, 200], ['walk', 'deo', [B - 2.56, -0.98], [B - 1.6, 1.2], 1.5, 'pointAt'], ...sau(1000, noi('deo', [B - 1.6, 1.0], 'pointAt')), ...sau(3000, noi('deo', [B - 1.9, 1.4], 'cheer')), ['call', 'trong6'], im('com', [B - 2.2, 0], 'cheer')] },
        { goc: 't3.l8', focus: khung(B + 2.80, 0.54, -0.85, 1.85, 5, 0), do: [['show', 'sotay'], ['hold', 'bedeo', 'sotay'], noi('bedeo', [B + 2.7, 1.6], 'holdShow'), ['size', 'sotay', 1, 300, 0.6], ...sau(2600, noi('bedeo', [B + 2.2, 0.6], 'holdShow')), im('deo', [B - 1.6, 1.2], 'gasp'), im('com', [B - 2.0, 1.2], 'gasp')] },
      ] },
    // ═════ Trang 4 · cửa hàng đồ chơi của Khoai
    { zone: 'c', light: 'day', title: 'Cửa hàng đồ chơi của Khoai', travelMs: 5400,
      camera: { target: [C - 3.0, 1.18, -1.0], yaw: 0, pitch: 6, dist: 5.8, fov: 41 }, close: { target: [C - 2.6, 0.66, -0.9], yaw: 0, pitch: 10, dist: 3.8, fov: 41 },
      leave: [['call', 'trong6', 0], ['call', 'tauchay', 8800, [C - 6.15, -1.25], [C - 2.72, -1.95], [C - 2.5, 1]]],
      startActors: { khoai: { x: C - 2.02, z: -2.10, yaw: -10 }, com: { x: C - 4.72, z: -0.36, yaw: 55 }, deoem: { x: C - 2.72, z: -1.95, yaw: 15 }, deo: { x: C - 0.72, z: -0.40, yaw: -35 }, bedeo: { x: C - 0.02, z: -0.85, yaw: -35 }, sao: { x: C - 0.75, y: 1.42, z: -0.95, yaw: -15 } },
      setup: [DOI, ['gian', V, THU], ['call', 'tauvao'], ['hide', 'sotay'], ['hold', 'khoai', 'tui']],
      cham: [],
      beats: [
        { goc: 't4.l1', do: [DOI, ['hold', 'khoai', 'tui'], im('khoai', [C - 2.4, 2], 'holdShow'), im('com', [C - 5.6, -1.6]), im('deo', [C - 5, -1]), im('bedeo', [C - 5, -1]), ['emit', 'steam', { at: 'tau', d: [0.33, 0.98, 0] }, { ms: 5000, rate: 6, area: [0.04, 0.02, 0.04] }], ...sau(3400, im('com', [C - 4.4, 1.2], 'wave'))] },
        { goc: 't4.l2', focus: khung(C - 2.38, 0.52, -1.95, 2.0, 6, 0), do: [['call', 'tauvao'], noi('khoai', [C - 2.3, 0.6], 'holdShow'), ...sau(1500, ['walk', V, [C - 2.72, -1.95], [C - 2.4, 0.2], 3.8, 'cheer'])] },
        { goc: 't4.l3', focus: khung(C - 2.62, 0.34, -1.30, 2.95, 21, 0), do: [['walk', V, [C - 2.72, -1.95], [C - 2.3, -1.2], 4.2, 'reachTouch'], ...sau(500, ['hold', V, 'tui', { offset: [0, -0.15, 0.21] }], im(V, [C - 2.6, 1], 'holdShow'), im('khoai', [C - 2.5, 0.4], 'gasp')), ...sau(900, ['call', 'lac', V, { deg: 9, hz: 5, ms: 600 }]), ...sau(1500, ['show', 'tui/rach'], ['hide', 'tui/day'], ['emit', 'paper', 'tui', { n: 7 }], ['call', 'tan', 'shop'], im(V, [C - 2.6, 1], 'gasp')), ...sau(1700, im('com', [C - 3.6, -0.6], 'gasp'), im('deo', [C - 2, -0.8], 'gasp'), im('bedeo', [C - 2, -0.8], 'gasp'))] },
        { goc: 't4.l4', focus: khung(C - 3.95, 0.50, -0.4, 2.35, 9, 0), do: [['show', 'tui/rach'], ['hide', 'tui/day'], ['call', 'tan0'], ['walk', 'com', [C - 4.28, -0.20], [C - 3.7, 0.5], 1.4, 'bendPull'], ...sau(700, noi('com', [C - 3.6, 0.7], 'bendPull')), ...sau(2100, noi('com', [C - 3.9, 1.4], 'holdShow')), im(V, [C - 2.6, 1])] },
        { goc: 't4.l5', focus: khung(C - 1.40, 0.46, -0.35, 2.1, 9, 0), do: [['call', 'tan0'], ['show', 'sotay'], ['hold', 'bedeo', 'sotay'], ['walk', 'bedeo', [C - 1.30, -0.22], [C - 1.35, 1.6], 2.2, 'holdShow'], ...sau(800, noi('bedeo', [C - 1.35, 1.6], 'holdShow')), im('deo', [C - 1.3, 0.4], 'gasp'), im('com', [C - 3.4, 0.4])] },
        { goc: 't4.l6', focus: khung(C - 2.70, 0.22, -1.08, 2.85, 29, 0), do: [['call', 'tan0'], ['show', 'tui/rach'], ['hide', 'tui/day'], ['show', 'tui/va'], ['size', 'tui/va', 1, 400, 0.3], ['walk', 'bedeo', [C - 0.10, -0.95], [C - 1.6, 0], 2.4], ['walk', 'khoai', [C - 2.02, -2.16], [C - 2.4, 1], 1.5], ['walk', V, [DUONG[0][0], DUONG[0][2] - 0.27], [DUONG[0][0], 2], 3.0, 'holdShow'], ...sau(900, ['put', 'tui', DUONG[0], [0, 0, 0], 500, 0.1]), ['show', 'vet'], ['walk', 'com', [C - 5.2, 0.05], [C - 3.6, -0.8], 1.6]],
          interactive: { type: 'path', hint: '✨ Dẫn cái túi theo vệt sáng, gom bi!', prop: 'tui', path: DUONG, beads: Array.from({ length: 22 }, (_, i) => `vet/v${i + 1}`), rest: [0, 0.25, 0.5, 0.75], grab: [0, 0.12, 0], size: 104, tol: 70, reach: 0.13, helpMs: 5200, focus: khung(C - 2.70, 0.22, -1.08, 2.85, 29, 0),
            onK: (u, api) => { for (let i = 0; i < 10; i++) if (GOM[i] <= u && u > 0.02) calls.gom({ world: api.world, run: api.run, now: false }, i + 1); if (u > 0) calls.theo(api); },
            onDone: [['hide', 'vet'], ['show', 'tui/day'], ...sau(420, ['call', 'gomhet']), ['fx', { at: 'tui', d: [0, 0.3, 0] }], im('khoai', [C - 1.9, 1], 'clap'), im('com', [C - 3.2, 0], 'cheer')] } },
        { goc: 't4.l7', focus: khung(C - 2.10, 0.46, -1.45, 2.25, 8, 0), do: [['hide', 'vet'], ['call', 'gomhet'], ['show', 'tui/va'], ['show', 'tui/day'], ['hold', V, 'tui', { offset: [0, -0.06, 0.18] }], noi(V, [C - 1.4, 1], 'bendPull'), ...sau(700, ['call', 'doitui']), ...sau(900, ['walk', V, [C - 2.62, -1.36], [C - 2.5, 1], 0.9, 'cheer']), im('khoai', [C - 2.2, 1], 'clap')] },
        { goc: 't4.l8', focus: khung(C - 2.55, 0.42, -1.35, 1.95, 11, 0), do: [['enter', V, [C - 2.62, -1.36], [C - 2.5, 1]], ['call', 'doitui'], noi(V, [C - 2.5, 1], 'cheer'), ['call', 'lac', V, { s: [1.12, 0.86, 1.12], deg: 7, hz: 6, ms: 2900, tho: 0.05 }], ['emit', 'drops', { at: V, d: [0, 0.16, 0.1] }, { ms: 2300, rate: 5, area: [0.1, 0.02, 0.02] }], ...sau(2950, ['put', 'vuongmien', [C - 2.62, 0.372, -1.36], [0, 0, 9], 900, 0.75], ['call', 'tuiroi'], ['gian', V, THU], ['dang', V, { s: [2.0, 0.11, 2.0], r: [0, 0, 0], y: 0.01 }, 170], ['emit', 'dust', [C - 2.62, 0.12, -1.10], { n: 12 }]), ...sau(3150, im('khoai', V, 'gasp')), ...sau(3500, ['focus', khung(C - 2.55, 0.24, -1.32, 1.75, 21, 0)])] },
        { goc: 't4.l9', focus: khung(C - 2.12, 0.24, -1.15, 2.15, 27, 0), do: [['walk', 'com', [C - 4.62, -0.5], [C - 3.4, -0.6], 1.8], ['call', 'bep0'], ['call', 'nhay', 'deo', [C - 1.98, -1.02], [C - 4, -1.02], 620, 0.5], ...sau(660, ['dang', 'deo', { s: [1.55, 1.0, 0.14], r: [-90, 0, 0], y: 0.045 }, 240], ['emit', 'dust', [C - 1.95, 0.08, -0.85], { n: 4 }]), noi('deo', null), ...sau(1500, ['call', 'lac', 'deo', { s: [1.55, 1.0, 0.14], r: [-90, 0, 0], y: 0.045, deg: 16, hz: 3, ms: 4500 }])] },
        { goc: 't4.l10', focus: khung(C - 3.2, 0.50, -0.95, 2.95, 12, 0), do: [['call', 'bep0'], ['enter', 'nep', [C - 6.1, 0.30], [C, 0.3]], ['show', 'dia'], ['hold', 'nep', 'dia'], ['walk', 'nep', [C - 3.52, -0.62], [C - 3.2, 1.2], 2.9, 'holdShow'], ...sau(1500, noi('nep', [C - 3.2, 1.2], 'holdShow')), ...sau(3000, ['call', 'lac', V, { s: [2.0, 0.11, 2.0], y: 0.01, deg: 3, hz: 8, ms: 1400, tho: 0.25 }])] },
        { goc: 't4.l11', focus: khung(C - 2.34, 0.46, -0.85, 2.5, 9, 0), do: [['call', 'bep0'], ['dang', 'deo', null, 260], ['walk', 'deo', [C - 1.32, -0.62], [C - 1.8, 0.8], 1.6], im('nep', [C - 2.8, 0.6], 'holdShow'), ['dang', V, null, 200], ['nhun', V, 0.34, 2, 900], DOI, ['put', 'tui', [C - 3.02, 0.07, -1.66], [0, 0, 0], 420, 0.35], noi(V, [C - 2.4, 1.2], 'gasp'), ...sau(1100, noi(V, [C - 2.4, 1.2], 'wave')), ...sau(2300, ['walk', V, [C - 1.62, -0.18], [C + 0.4, 0.4], 2.6, 'pointAt']), ...sau(3300, noi(V, [C - 0.6, 0.9], 'pointAt'))] },
      ] },
    // ═════ Trang 5 · sân cát
    { zone: 'c', light: 'golden', title: 'Sân cát', travelMs: 3000, carry: ['tui'],
      camera: { target: [C + 2.75, 1.14, -1.4], yaw: 0, pitch: 4.5, dist: 5.5, fov: 41 }, close: { target: [C + 2.5, 0.66, -1.1], yaw: 0, pitch: 9, dist: 3.8, fov: 41 },
      leave: [['put', 'tui', { at: 'deo', d: [0, -0.2, 0.2] }, [0, 0, 0], 350, 0.4], ...sau(380, ['hold', 'deo', 'tui'])],
      startActors: { deoem: { x: C + 1.16, z: -0.56, yaw: 15 }, bedeo: { x: C + 0.50, z: -0.44, yaw: 40 }, deo: { x: C + 2.36, z: -0.92, yaw: -25 }, com: { x: C + 4.42, z: -0.82, yaw: -30 }, sao: { x: C + 2.72, y: 1.36, z: -1.7, yaw: 0 }, khoai: { x: C - 1.68, z: -1.18, yaw: 30 } },
      setup: [DOI, ['call', 'om', 0], ['gian', V, THU], ['gian', 'deo', THU], ['call', 'tauvao'], ['show', 'tui/va'], ['show', 'tui/rach'], ['show', 'tui/day'], ['hide', 'sotay']],
      cham: [],
      beats: [
        { goc: 't5.l1', focus: khung(C + 2.12, 0.72, -1.0, 3.75, 7, 0), do: [DOI, ['show', 'sotay'], ['hold', 'bedeo', 'sotay'], noi('bedeo', [C + 1.3, 1.4], 'holdShow'), im(V, [C + 1.0, 1.0]), im('com', [C + 3.4, 0.8]), ...sau(1900, ['put', 'tui', [C + 2.14, 0.055, -0.38], [0, 0, 0], 600, 0.2]), im('deo', [C + 1.4, 0.4])] },
        { goc: 't5.l2', focus: khung(C + 1.48, 0.50, -0.95, 2.35, 8, 0), do: [DOI, ['put', 'tui', [C + 2.14, 0.055, -0.38], [0, 0, 0], 300, 0.1], ['call', 'nhay', V, [C + 1.74, -1.40], [C + 1.8, 2], 720, 0.52], ...sau(1150, ['dang', V, { s: [1.05, 0.84, 1.05], y: 0 }, 220]), ...sau(2300, ['call', 'nhay', V, [C + 1.16, -0.56], [C + 0.6, 0.6], 720, 0.52]), ...sau(3080, noi(V, [C + 0.4, 0.6], 'inspectGlasses')), ...sau(3900, noi(V, [C + 2.4, 0.6], 'inspectGlasses')), ...sau(4800, noi(V, [C + 1.3, 2], 'gasp'), ['nhun', V, 0.20, 1, 450], ['emit', 'star', { at: V, d: [0, 0.2, 0] }, { n: 6 }]), ...sau(5500, noi(V, [C + 1.3, 2], 'holdShow')), im('bedeo', [C + 1.5, -0.6], 'holdShow')] },
        { goc: 't5.l3', focus: khung(C + 1.14, 0.42, -0.58, 1.75, 5, 0), do: [['call', 've'], noi(V, [C + 1.3, 2], 'cheer'), ['nhun', V, 0.22, 2, 1000], ...sau(2000, noi(V, [C + 1.1, 1.2]), ['dang', V, { s: [1.04, 0.88, 1.04], y: 0 }, 700], ['call', 'doi', 14])] },
        { goc: 't5.l4', focus: phim(C + 4.34, -0.82), do: [noi('com', [C + 4.0, 2.4], 'pointAt'), ...sau(1700, noi('com', [C + 3.8, 2.0])), im(V, 'com'), im('deo', 'com'), im('bedeo', 'com')] },
        { goc: 't5.l5', focus: khung(C + 1.12, 0.32, -0.58, 1.65, 6, 0), do: [['call', 'doi', 24], ['dang', V, { s: [1.14, 0.70, 1.14], y: 0 }, 420], ['emit', 'dust', { at: V, d: [0, -0.3, 0.05] }, { n: 5 }], noi(V, [C + 1.5, 1.8]), ...sau(3000, noi(V, [C + 1.1, 1.2])), im('deo', V), ['hide', 'sotay'], im('bedeo', V)] },
        { goc: 't5.l6', focus: khung(C + 1.66, 0.44, -0.72, 2.3, 12, 0), do: [['call', 'doi', 24], ['walk', 'deo', [C + 2.16, -0.74], [C + 2.16, 3], 1.6], ...sau(450, ['dang', 'deo', { s: [1.06, 0.80, 1.06], y: 0 }, 400], ['gian', 'deo', { tay: 3.7 }], ['call', 'om', 2650], noi('deo', [C + 2.16, 3])), ...sau(900, ['dang', V, null, 500], DOI, im(V, [C + 1.6, 1.2])), ...sau(3300, ['dang', 'deo', null, 300], ['gian', 'deo', THU], noi('deo', [C + 2.3, 0.6], 'reachTouch'), ['put', 'tui', [C + 2.16, 0.17, -0.42], [0, 0, -104], 420, 0.16]), ...sau(3700, ['hide', 'tui/day'], ['call', 'tan', 'cat'], im(V, [C + 2.4, 0.4], 'cheer'))] },
        { goc: 't5.l7', focus: khung(C + 2.86, 0.62, -1.4, 2.9, 14, 0), do: [['dang', V, null, 300], DOI, ['gian', 'deo', THU], im('deo', [C + 2.4, 0]), ['call', 'cat0'], ['hide', 'tui/day'], ['put', 'tui', [C + 2.06, 0.055, -0.36], [0, 0, 0], 500, 0.1], ['fly', 'sao', [C + 2.72, 1.22, -1.35], [C + 2.8, 2.4]], im(V, [C + 2.4, 0.4])],
          interactive: { type: 'swipe', strokes: 10, minStroke: 22, hint: '👆 Vuốt lớp cát qua lại!', at: { at: 'bangcat', d: [0, 0.34, -0.3] }, size: 230, focus: khung(C + 2.84, 0.44, -1.6, 2.35, 20, 0),
            steps: DONG.map((d, i) => ({ at: (i + 0.9) / 10, do: [['show', `bangcat/${d}`], ['size', `bangcat/${d}`, 1, 260, [0.2, 1, 1]], ['emit', 'dust', { at: 'bangcat', d: [i < 5 ? -0.5 : 0.5, 0.52 - 0.105 * (i % 5), -0.42 + 0.095 * (i % 5)] }, { n: 2 }]] })),
            onDone: [...DONG.map((d) => ['show', `bangcat/${d}`]), im(V, [C + 2, 1], 'cheer'), ['fx', { at: 'bangcat', d: [0, 0.7, -0.4] }]] } },
        { goc: 't5.l8', focus: khung(C + 3.0, 0.62, -1.4, 3.0, 13, 0), do: [...DONG.map((d) => ['show', `bangcat/${d}`]), ['call', 'cat0'], noi('sao', [C + 2.8, 2.4], 'cheer'), ...DONG.map((d, i) => ['delay', 500 + i * 230, ['glow', `bangcat/${d}`, 0, 520, 0.35]]), ...sau(3600, ['glow', 'bangcat/d10', 0.35, 400, 0], noi('sao', [C + 2.9, -1], 'pointAt')), ...sau(6200, ['glow', 'bangcat/d10', 0, 500, 0.35])] },
        { goc: 't5.l9', focus: khung(C + 3.45, 0.34, -0.75, 2.45, 21, 0), do: [['call', 'cat0'], ['fly', 'sao', [C + 2.4, 1.42, -1.75], [C + 3, 1]], noi('com', [C + 3.6, 0.2], 'pointAt'), ...Array.from({ length: 9 }, (_, i) => ['delay', 500 + i * 300, ['glow', `bi/b${i + 1}`, 0, 520, 0.75]]), ...sau(3600, noi('com', [C + 3.9, 1.2], 'gasp'))] },
        { goc: 't5.l10', focus: khung(C + 0.96, 0.50, -0.52, 1.9, 6, 0), do: [['call', 'cat0'], im(V, [C + 1.4, 1.6], 'gasp'), noi('bedeo', [C + 1.4, 0.2], 'reachTouch'), ...sau(600, ['hold', 'bedeo', 'vuongmien', { offset: [0, 0.10, 0.24], euler: [118, 0, 0] }], noi('bedeo', [C + 1.0, 1.6], 'holdShow')), ...sau(2700, DOI, ['show', 'khan'], ['hold', 'bedeo', 'khan'], noi('bedeo', [C + 1.0, 1.6], 'holdShow')), ...sau(2900, ['call', 'ru', 2000], ['emit', 'dust', { at: 'khan', d: [0, -0.1, 0.05] }, { n: 6 }]), ...sau(2700, ['call', 'lac', V, { deg: 9, hz: 5, ms: 1800 }])] },
        { goc: 't5.l11', focus: khung(C + 1.10, 0.40, -0.58, 1.75, 5, 0), do: [['hide', 'khan'], ['gian', 'bedeo'], DOI, ['walk', 'com', [C + 4.42, -0.12], [C + 3.9, 1.6], 1.4], noi(V, [C + 1.3, 2], 'cheer'), ['call', 'lac', V, { deg: 15, hz: 3.2, ms: 3600 }], im('bedeo', V, 'reachTouch'), im('deo', V, 'cheer')] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: khung(C + 2.75, 1.0, -1.2, 4.4, 7, 0), do: [DOI, ['hide', 'khan'], ['call', 'cat0'], im('bedeo', [C + 1.4, 1.6]), im('deo', [C + 2.2, 1.6]), im(V, [C + 1.6, 2]), ['walk', 'com', [C + 4.42, -0.12], [C + 3.9, 1.6], 1.4]], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: khung(C + 4.52, 0.30, -2.25, 1.5, 9, 0), do: [['light', 'dusk', 1600], ['call', 'cat0'], ...sau(700, ['call', 'muoi']),  im(V, [C + 3.6, -1.6], 'gasp'), im('com', [C + 4.4, -2.0]), im('deo', [C + 3, -1]), im('bedeo', [C + 3, -1])] },
      ] },
  ],
};
// các lệnh nhỏ đặt lại trạng thái cuối (bé có thể nhảy tới bất kỳ câu nào)
Object.assign(calls, {
  toa1(ctx) { const a = ctx.cast.actors[V]; if (Math.abs(a.curX - TOA(1)) > 0.05 || Math.abs(a.curZ - RAY[0]) > 0.05) calls.nhay({ ...ctx, now: ctx.now || Math.abs(a.curZ - RAY[0]) > 0.5 }, V, [TOA(1), RAY[0]], [TOA(1) - 0.3, 2], 500, 0.5); },
  // túi rơi phịch xuống người vua, nảy nhẹ, lắc lư rồi yên (một nhịp liền, máy chậm cũng không lỡ)
  tuiroi({ world, run, now, cast }) { const P0 = [C - 2.62, 0.122, -1.36], e = world.props.tui; run(['put', 'tui', P0, [0, 0, 0], 0, 0]); e.reparent(cast.actors[V].wrap); e.setPosition(...P0); if (now) return; const y0 = 0.50, me = e.__anim = {}; world.tween(1100, (k) => { if (e.__anim !== me) return; const t = k * 1100, y = t < 170 ? (y0 - P0[1]) * (1 - (t / 170) ** 2) : Math.abs(Math.sin((t - 170) / 310 * Math.PI)) * 0.07 * Math.max(0, 1 - (t - 170) / 640); e.setPosition(P0[0], P0[1] + y, P0[2]); e.setLocalEulerAngles(0, 0, t < 170 ? 0 : Math.sin((t - 170) / 105) * 9 * (1 - k)); if (k >= 1) e.setLocalEulerAngles(0, 0, 0); }); },
  // Dẻo duỗi một tay thật dài vòng sau đầu vua, vỗ vỗ vai
  om({ world, cast, now }, ms) { const a = cast.actors.deo, b = a?.bones?.armB; if (!b) return; const g = b.__bq0 ||= b.bq.clone(), me = a.__om = {}, q = new pc.Quat(); b.bq = g.clone(); if (now || !ms) return; world.tween(ms, (k) => { if (a.__om !== me) return; if (k >= 1) { b.bq = g.clone(); return; } const t = k * ms / 1000, f = Math.min(1, t * 3, (1 - k) * 6); q.setFromEulerAngles(4 * f, 0, (-66 + Math.max(0, Math.sin(t * 7)) * 6) * f); b.bq = q.clone().mul(g); }); },
  // nhấc cả túi bi lên khỏi đầu, vương miện nằm chót vót trên túi
  doitui(ctx) { const { run, cast } = ctx; if (cast.actors[V].heldProp) cast.releaseProp(V); if (!gan(ctx, 'tui', V, 'spine', [0, 0.338, 0])) return; run(['gian', V, { tay: 1.35 }]); run(['attach', 'vuongmien', 'tui', [0, 0.268, 0], [0, 0, 6]]); run(['pose', V, 'cheer', null, true]); },
  an1({ world }, b) { const e = world.props[b]; if (!e.__anim) e.enabled = false; },
  anke(ctx, b) { const w = ctx.world; w.__daAn = (w.__daAn || 0) + 1; const dem = ['b2', 'b3', 'b4'].filter((x) => x !== b && !w.props[x].enabled).length; w.props[b].__bay = 1; calls.an(ctx, b, NO[Math.min(4, 2 + dem)]); },
  an3(ctx) { for (const b of BANH) { const e = ctx.world.props[b]; e.__anim = null; e.enabled = false; e.setLocalScale(1, 1, 1); } calls.phong({ ...ctx, now: true }, NO[4]); },
  ve(ctx) { const a = ctx.cast.actors[V]; if (ctx.now || Math.hypot(a.curX - C - 1.16, a.curZ + 0.56) > 0.05) calls.nhay(ctx, V, [C + 1.16, -0.56], [C + 1.3, 2], 620, 0.5); },
  tan0(ctx) { for (let i = 1; i <= 10; i++) if (nutBi(ctx.world, i)?.__lan && nutBi(ctx.world, i).enabled) return; if (nutBi(ctx.world, 1)?.enabled && !ctx.now) return; calls.tan({ ...ctx, now: true }, 'shop'); },
  cat0(ctx) { const e = nutBi(ctx.world, 1); if (e?.enabled && !ctx.now) { nutBi(ctx.world, 10).enabled = false; return; } calls.tan({ ...ctx, now: true }, 'cat'); },
  bep0(ctx) { const { cast, run } = ctx, a = cast.actors[V]; if (Math.hypot(a.curX - C + 2.62, a.curZ + 1.36) > 0.05) run(['enter', V, [C - 2.62, -1.36], [C - 2.5, 1]]); run(['dang', V, { s: [2.0, 0.11, 2.0], r: [0, 0, 0], y: 0.01 }, 0]); calls.tuiroi({ ...ctx, now: true }); run(['attach', 'vuongmien', 'tui', [0, 0.25, 0], [0, 0, 9]]); },
  theo({ world, cast }) { const p = world.props.tui.getPosition(), a = cast.actors[V], dx = p.x - (a.__tx ?? p.x); a.__tx = p.x; cast.setActorImmediate(V, { x: p.x, z: p.z - 0.27, yaw: Math.max(-28, Math.min(28, dx * 900)), pose: 'holdShow', ignoreCollisions: true }); },
  ru({ world, now }, ms) { const e = world.props.khan; if (now) return; const w = e.__wrap; world.tween(ms, (k) => { const s = k * ms / 1000, f = Math.min(1, (1 - k) * 5); w.setLocalEulerAngles(Math.sin(s * 17) * 24 * f, 0, Math.sin(s * 8.5) * 12 * f); w.setLocalPosition(0, Math.abs(Math.sin(s * 8.5)) * 0.03 * f, 0); }); },
});
