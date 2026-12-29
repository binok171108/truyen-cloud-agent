// Chương 9 · Chìa Khóa Tí Hon.  a: chân tháp đồng hồ (x -12) · b: hành lang cửa số, ba tủ chổi, cửa mười tám (x 0) · c: phòng máy đồng hồ, cổng ra sân nắng (x 12)
// Số chín lộn ngược thành số sáu, cái chổi ba lần thò ra, Vua bị dốc ngược rồi đi bằng tay, ba ổ khóa xoay số, con mắt sau lỗ khóa, chìa tí hon, Dẻo rung chín hình theo chín tiếng chuông.
import { TAY_NGHE as T } from '../shared/tay-nghe.js?v=1';
let tieng = () => {}; if (typeof document !== 'undefined') import('../shared/tro-moi.js?v=1').then((m) => { tieng = m.tieng; });      // file tiếng chỉ chạy trong trình duyệt, công cụ dựng thì bỏ qua
const A = -12, B = 0, C = 12, V = 'deoem';
const khung = (x, y, z, dist, pitch = 6, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 41, up: up ?? 0.06 });
const sat = (...a) => khung(...a);      // khung giữ nguyên độ cao; `khung` thường tự hạ cho thấy chân người trên phụ đề
const kh = (x, y, z, dist, ...r) => khung(x, Math.min(y, 0.272 * dist), z, dist, ...r);
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true];
const im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const DOI = ['call', 'doi', 'vuongmien', V], D2R = Math.PI / 180, muot = (t) => t * t * (3 - 2 * t), kep = (t) => Math.max(0, Math.min(1, t));
const node = (ctx, r) => ctx.world.P.node(r);
const goc = (n) => (n.__g0 ||= { p: n.getLocalPosition().clone(), s: n.getLocalScale().clone(), r: n.getLocalRotation().clone() });
const cung = (a, c) => { a.__lac = null; a.__dang = { from: c, to: c, t0: -1e9, ms: 1 }; };
const lo = (k) => { const x = Math.min(1, k); return 1 + 2.4 * (x - 1) ** 3 + 1.4 * (x - 1) ** 2; };      // bật quá đà rồi về
// ── chỗ đặt đồ
const DIA = [A + 2.42, 1.13, -1.86], CUA = [B - 4.10, B - 2.95, B - 1.80], CT = [B + 3.595, 0.012, -1.685], KHOA = [[2.475, 1.20], [3.215, 1.20], [2.61, 0.70], [3.08, 0.70]], LO = [B + 2.845, 0.345, -1.62], TI = [B + 3.04, 0.016, -2.015], DH = [C - 1.35, 0.012, -2.16], CONG = [C + 2.55, 0.0, -2.45];
const O = [null, ['cs1', [-1.08, 1.20, 0.102], 1], ['cs2', [-0.34, 1.20, 0.102], 1], ['cs3', [-0.985, 0.70, 0.102], 1.12], ['cs4', [-0.515, 0.70, 0.102], 1.12]];

// ── thế đứng của Vua: 'treo' bị dốc ngược · 'tay' trồng chuối, đi bằng tay · 'bo' nằm sấp chui đầu vào cửa, hai chân thò ra
const THE = { treo: { r: 180, h: 0.84 }, tay: { r: 180, h: 0.60 }, bo: { r: 90, h: 0.17 } };
let gai = false;
// hai tay Dẻo vươn tới đúng hai cổ chân Vua, dài ra vừa đủ; dich = null là buông
const _q = {};
function nam(d, dich) {
  if (!d) return; if (!dich) { if (d.__namTay) { d.__namTay = 0; for (const n of ['armA', 'armB']) { const b = d.bones[n]; b.e.setLocalScale(...b.bs); b.e.setLocalRotation(b.bq); } } return; }
  _q.a ||= new pc.Vec3(); _q.b ||= new pc.Vec3(); _q.q ||= new pc.Quat(); d.__namTay = 1; const u = Math.min(1, (performance.now() - d.__giu) / 420);
  for (const [n, i] of [['armA', 1], ['armB', -1]]) {
    const b = d.bones[n]; b.e.setLocalScale(...b.bs); b.e.setLocalRotation(b.bq); const p = b.e.getPosition(), R = b.e.getRotation().clone(), P = b.e.parent.getRotation(), v = _q.a.set(dich.x + i * 0.035 - p.x, dich.y - 0.03 - p.y, dich.z + 0.02 - p.z), L = v.length(); v.normalize(); const h = P.transformVector(new pc.Vec3(0, -1, 0)), t = _q.b.cross(h, v), c = h.dot(v), g = Math.atan2(t.length(), c) * 180 / Math.PI * muot(u); if (t.length() < 1e-4) continue; t.normalize(); _q.q.setFromAxisAngle(t, g); b.e.setRotation(_q.q.clone().mul(R)); const k = 1 + (Math.max(1, Math.min(3, L / 0.36)) - 1) * muot(u); b.e.setLocalScale(b.bs[0], b.bs[1] * k, b.bs[2]);
  }
}
function gaiMoc(ctx) {
  if (gai) return; gai = true; const q = new pc.Quat(), qb = new pc.Quat();
  pc.Application.getApplication().on('prerender', () => {
    const tat = (window.__story?.cast || ctx.cast).actors, a = tat[V]; const s = a?.__the; if (!s) { nam(tat.deo, null); return; } const t = performance.now() / 1000, u = s.ms ? muot(kep((performance.now() - s.t0) / s.ms)) : 1, k = s.f + (s.g - s.f) * u, H = a.holder;
    if (s.het && u >= 1) { a.__the = null; H.setLocalPosition(0, 0, 0); return; }
    const o = THE[s.kieu], th = o.r * k * D2R, di = a._isMoving ? 1 : 0, yaw = a.curYaw * D2R, tam = 0.25, c = tam + (o.h - tam) * k, xuoi = Math.sin(th) * tam, dung = c - Math.cos(th) * tam + (di ? Math.abs(Math.sin(t * 7)) * 0.02 : 0) + (s.kieu === 'treo' ? Math.sin(t * 2.4) * 0.012 : 0), lac = s.kieu === 'treo' ? Math.sin(t * 2.4) * 3 : s.kieu === 'tay' ? Math.sin(t * (di ? 7 : 2)) * (di ? 5 : 2.5) : 0;
    if (s.kieu === 'bo') { H.setLocalPosition(0, o.h * k, 0); q.setFromEulerAngles(o.r * k, 0, 0); } else { H.setLocalPosition(xuoi * Math.cos(yaw), dung, -xuoi * Math.sin(yaw)); q.setFromEulerAngles(0, 0, o.r * k + lac * k); }
    H.setLocalRotation(H.getLocalRotation().clone().mul(q)); a.shadow.enabled = true;
    const b = a.bones, dat = (n, x, y, z) => { if (b[n]) b[n].e.setLocalRotation(qb.setFromEulerAngles(x, y, z).clone().mul(b[n].bq)); };
    if (s.kieu === 'tay' && k > 0.5) { const w = Math.sin(t * 7) * 24 * di; dat('armA', w, 0, 141); dat('armB', -w, 0, -141); dat('legA', -8 + Math.sin(t * (di ? 7 : 2.2)) * (di ? 26 : 9), 0, 12); dat('legB', -8 - Math.sin(t * (di ? 7 : 2.2)) * (di ? 26 : 9), 0, -12); }
    if (s.kieu === 'treo') { const w = Math.sin(t * 9) * 12; dat('armA', w, 0, 118 * k); dat('armB', -w, 0, -118 * k); }
    nam(tat.deo, tat.deo?.__giu && s.kieu !== 'tay' ? H.getPosition() : null);
    if (s.kieu === 'bo') { const w = s.dap ? 58 : 7, f = s.dap ? 15 : 2.2; dat('legA', -8 + Math.sin(t * f) * w, 0, 14); dat('legB', -8 - Math.sin(t * f) * w, 0, -14); }
  });
}
const calls = {
  // ['call','ghe', ai, { A | B: chỗ cổ tay chạm vào, cui: độ gập lưng, dau, D, N }]   cúi ghé nhìn, một tay vịn (shared/tay.js); hết câu tự thôi
  ghe(ctx, id, o) { const a = ctx.cast.actors[id], S = window.__story; if (a) a.__vin = o ? { ...o, cau: `${S?.getSceneIdx?.()}_${S?.getBeatIdx?.()}` } : null; },
  // ['call','the', 'treo' | 'tay' | 'bo' | 0, ms, { dap }]
  the(ctx, kieu, ms = 0, o = {}) {
    gaiMoc(ctx); const a = ctx.cast.actors[V], cu = a.__the; if (ctx.now) ms = 0; a.__dang = a.__dangNow = null;
    if (!kieu) { if (cu && ms) a.__the = { ...cu, f: 1, g: 0, t0: performance.now(), ms, het: 1 }; else { a.__the = null; if (cu) { a.holder.setLocalPosition(0, 0, 0); } } return; }
    const dang = cu && !cu.het && !cu.dau; a.__the = { kieu, f: dang ? 1 : 0, g: o.dau ? 0 : 1, t0: performance.now(), ms: dang || o.dau ? 0 : ms, dap: o.dap, dau: o.dau };      // dau: còn đứng xuôi, Dẻo vừa với tới chân
  },
  // vương miện đội ở chân: nguoc = Vua đang chổng ngược (chóp hướng lên trời)
  chan(ctx, nguoc = 1) { T.gan(ctx, 'vuongmien', V, 'legA', nguoc ? [0.01, -0.105, 0.03] : [0.004, -0.095, 0.02], nguoc ? [180, 0, 0] : [0, 0, 6], nguoc ? 0.78 : 0.72); for (const n of ['to', 'gap', 'mu']) { const q = node(ctx, `vuongmien/${n}`); if (q) q.enabled = n === 'mu'; } },
  roimu(ctx) {      // vương miện tuột khỏi đầu, nảy lóc cóc trên thảm
    const { world, now, run } = ctx, e = world.props.vuongmien, D = [B - 0.70, 0.03, -0.60]; if (now) { run(['put', 'vuongmien', D, [0, 0, 0], 0, 0], true); return; } const p = e.getPosition().clone(); run(['put', 'vuongmien', [p.x, p.y, p.z], [0, 0, 0], 0, 0]); const me = e.__anim = {};
    world.tween(1250, (k) => { if (e.__anim !== me) return; const n = k < 0.4 ? k / 0.4 : k < 0.75 ? (k - 0.4) / 0.35 : (k - 0.75) / 0.25, i = k < 0.4 ? 0 : k < 0.75 ? 1 : 2, y = i === 0 ? p.y + (0.03 - p.y) * n * n : 0.03 + Math.sin(Math.PI * n) * [0, 0.24, 0.08][i], f = 1 - (1 - k) ** 1.5; e.setPosition(p.x + (D[0] - p.x) * f, y, p.z + (D[2] - p.z) * f); e.setLocalEulerAngles(0, k * 300, (1 - k) * 180 * (i < 2 ? 1 : 0)); if (k >= 1) e.setLocalEulerAngles(0, 0, 0); });
  },
  giu(ctx, on = 1) { gaiMoc(ctx); ctx.cast.actors.deo.__giu = on ? (ctx.now ? 1 : performance.now()) : 0; },
  keu1(ctx, ten) { if (!ctx.now) tieng(ten); },
  // ═════ tấm số 9 treo lỏng: xoay tít rồi khựng lại lộn ngược
  xoaybien(ctx, ms = 4200) {
    const { world, now } = ctx, e = world.props.so9; if (now) { e.setLocalEulerAngles(0, 0, 180); return; } const me = e.__anim = {}; let l = 0;
    world.tween(ms, (k) => { if (e.__anim !== me) return; const u = kep(k / 0.72), f = 1 - (1 - u) ** 2.6, d = 180 + 360 * 6 * (1 - f), s = k > 0.72 ? Math.sin((k - 0.72) * 46) * 26 * (1 - (k - 0.72) / 0.28) ** 1.6 : 0; e.setLocalEulerAngles(0, 0, d + s); const n = Math.floor(d / 180); if (n !== l) { l = n; tieng('tach'); } if (k >= 1) e.setLocalEulerAngles(0, 0, 180); });
  },
  tamso(ctx, xuoi = 0) { const { world, run } = ctx, e = world.props.so9; run(['hold', 'com', 'so9', { offset: [0, -0.02, 0.235], euler: [0, 0, xuoi ? 0 : 180] }]); e.enabled = true; const h = ctx.cast.actors.com.heldProp; if (h?.ent === e) h.co = { m: new pc.Vec3(0, xuoi ? 0.024 : -0.024, -0.055), h: new pc.Vec3(0.205, 0.229, 0.036) }; },      // đưa tấm số ra trước một chút cho khỏi lút vào váy
  // đèn Robot Bin nháy chín cái: chín ngôi sao hiện dần thành cung trên đầu
  nhay9(ctx, id = 'bin') {
    const { world, cast, now, run } = ctx, e = world.props.chin, a = cast.actors[id], D = Array.from({ length: 9 }, (_, i) => node(ctx, `chin/c${i + 1}`)); run(['put', 'chin', [a.curX, 0.84, a.curZ + 0.10], [0, 0, 0], 0, 0], true); D.forEach((n) => { goc(n); n.enabled = Boolean(now); if (now) n.setLocalScale(goc(n).s); }); if (now) return; const me = e.__anim = {}; let c = -1;
    world.tween(5200, (k) => { if (e.__anim !== me) return; const t = k * 5.2 / 0.46, i = Math.min(8, Math.floor(t)); if (i !== c) { for (let j = c + 1; j <= i; j++) { D[j].enabled = true; } c = i; tieng('bop'); run(['emit', 'light', { at: id, d: [0, 0.34, 0.1] }, { n: 3 }]); run(['nhun', id, 0.02, 1, 300]); } D.forEach((n, j) => { const g = goc(n).s, u = t - j, b = u < 0 ? 0 : u < 1 ? 1 + 1.1 * Math.exp(-u * 4) * Math.cos(u * 8) : 1 + 0.07 * Math.sin(k * 60 + j); n.setLocalScale(g.x * b, g.y * b, g.z * b); }); });
  },
  // ═════ cửa: bản lề là gốc của món đồ
  mocua(ctx, key, deg, ms = 420, nay = 1) {
    const { world, now } = ctx, e = world.props[key]; if (!e) return; const y0 = e.__gocmo ?? 0, me = e.__mo = {}; e.enabled = true; e.__gocmo = deg; const n0 = key === 'cong2' ? 180 : 0; if (now || !ms) { e.setLocalEulerAngles(0, n0 + deg, 0); return; }
    world.tween(ms, (k) => { if (e.__mo !== me) return; const f = nay ? (deg ? lo(k) : k * k) : muot(k); e.setLocalEulerAngles(0, n0 + y0 + (deg - y0) * f, 0); });
  },
  dongcua(ctx) { for (const k of ['c12', 'c24', 'c30']) calls.mocua(ctx, k, 0, 0); ctx.world.props.choi.enabled = false; },
  sam(ctx, i) { const { run, now } = ctx, k = ['c12', 'c24', 'c30'][i], x = CUA[i]; calls.mocua(ctx, k, 0, 170); if (now) return; run(['delay', 175, ['call', 'keu1', 'tung']]); run(['delay', 180, ['emit', 'dust', [x, 0.1, -1.5], { n: 9, area: [0.4, 0.03, 0.05] }]]); },
  // ═════ cái chổi. mat = { noi, nham, cuoi }
  mat(ctx, m) { for (const n of ['mo', 'nham', 'noi', 'cuoi']) node(ctx, `choi/${n}`).enabled = n === 'mo' ? !m.nham : n === 'nham' ? Boolean(m.nham) : n === 'noi' ? Boolean(m.noi) : !m.noi; },
  // thò ra ở cửa thứ i: nấp trong tối, bật vọt ra nghiêng người, nói, rồi giữ nguyên
  tho(ctx, i, o = {}) {
    const { world, now, run } = ctx, e = world.props.choi, x = CUA[i], { cho = 420, noi = 1700, tre = 350, tach = 0 } = o, L = [[0.10, -17], [-0.06, 15], [0.0, -7]][i], den = [x + L[0], 0.03, -1.50], S = 1.22, w = e.__wrap, may = goc(node(ctx, 'choi/may')), tp = node(ctx, 'choi/tp'), ta = node(ctx, 'choi/ta'); node(ctx, 'choi/tach').enabled = Boolean(tach); goc(tp); goc(ta);
    const tay = (p, a) => { const q = new pc.Quat(); tp.setLocalRotation(new pc.Quat().mul2(goc(tp).r, q.setFromEulerAngles(0, 0, p))); ta.setLocalRotation(new pc.Quat().mul2(goc(ta).r, new pc.Quat().setFromEulerAngles(0, 0, a))); }, me = e.__anim = {}; if (e.parent !== world.root) e.reparent(world.root); e.enabled = true; e.__touched = true; const s0 = w.__s0 ||= w.getLocalScale().x;
    const dat = (k, rz, sy = 1) => { e.setPosition(x + (den[0] - x) * k, den[1], -2.25 + (den[2] + 2.25) * k); e.setLocalEulerAngles(0, 0, rz * k); w.setLocalScale(s0 * (2 - sy), s0 * sy, s0 * (2 - sy)); }; if (now) { dat(1, L[1]); tay(tach ? 0 : -20, 0); calls.mat(ctx, {}); node(ctx, 'choi/may').setLocalPosition(may.p); return; }
    dat(0, 0); calls.mat(ctx, {}); let ra = false; const ms = cho + tre + noi + 900;
    world.tween(ms, (k) => {
      if (e.__anim !== me) return; const t = k * ms; if (t < cho) { e.enabled = i === 2; dat(0, 0); return; } e.enabled = true; const u = kep((t - cho) / (i === 2 ? 900 : 380)), f = i === 2 ? muot(u) : lo(u); if (!ra) { ra = true; if (i < 2) tieng('bop'); } const n = t - cho - tre, dang = n > 0 && n < noi, q = Math.abs(Math.sin(n * 0.0165)); let sy = 1 + (u < 1 ? 0.22 * Math.sin(Math.PI * u) : 0) + (dang ? 0.045 * q : 0);
      if (i === 2) { const h = kep((t - cho - 500) / 700) * (1 - kep((t - cho - 1700) / 500)); sy = 1 - 0.17 * h; calls.mat(ctx, { nham: h > 0.3 || (n > 1900 && n % 900 < 130), noi: h > 0.6 || (dang && n > 1500 && q > 0.45) }); } else calls.mat(ctx, { noi: dang && q > 0.4, nham: n % 1700 > 1590 });
      dat(f, L[1] + (dang ? Math.sin(n * 0.008) * 3 : 0), sy); node(ctx, 'choi/may').setLocalPosition(may.p.x, may.p.y + (i === 1 && n > 0 ? 0.022 / (goc(node(ctx, 'choi/may')).s.y ? 1 : 1) * Math.min(1, n / 200) * 0 : 0), may.p.z);
      if (i === 0) tay(n > 0 ? -118 + Math.sin(n * 0.014) * 26 : -20, 0); else if (i === 1) tay(-20, n > 0 ? 95 + Math.sin(n * 0.012) * 10 : 0); else tay(0, n > 1500 ? 70 + Math.sin(n * 0.007) * 26 : 0);
      if (i === 2 && t > cho + 700 && !me.th) { me.th = 1;  }
    });
  },
  // chổi quét sân ngoài cổng; ngang = 1: ngẩng lên, quay lại nhìn, nói
  quet(ctx, noi = 0) {
    const { world, now } = ctx, e = world.props.choi, w = e.__wrap, s0 = w.__s0 ||= w.getLocalScale().x, X = C + 2.52, Z = noi ? -2.62 : -3.45, tp = node(ctx, 'choi/tp'), ta = node(ctx, 'choi/ta'); goc(tp); goc(ta); node(ctx, 'choi/tach').enabled = false; if (e.parent !== world.root) e.reparent(world.root); e.enabled = true; e.__touched = true; w.setLocalScale(s0, s0, s0); const me = e.__anim = {};
    const xoay = (n, z) => n.setLocalRotation(new pc.Quat().mul2(goc(n).r, new pc.Quat().setFromEulerAngles(0, 0, z))); if (now) { e.setPosition(X, 0.03, Z); e.setLocalEulerAngles(0, noi ? 0 : 180, 0); calls.mat(ctx, {}); return; } let nh = -1;
    world.tween(3e5, (k) => {
      if (e.__anim !== me) return; if (!e.enabled) { e.__anim = null; return; } const t = k * 300, q = noi ? kep((t - 1.3) / 0.6) : 0, s = Math.sin(t * 5.2), bo = 1 - q; e.setPosition(X + s * 0.17 * bo, 0.03 + Math.abs(Math.cos(t * 5.2)) * 0.02 * bo, Z); e.setLocalEulerAngles(0, 180 * (1 - muot(q)), s * 15 * bo); if (bo > 0.5) { const n = Math.floor(t * 1.65); if (n !== nh) { nh = n; ctx.run(['emit', 'leaves', [X + s * 0.3, 0.08, Z + 0.1], { n: 2 }]); } }
      const n = t - 2.0, o = noi && ((n > 0 && n < 1.0) || (n > 1.3 && n < 3.3) || (n > 3.9 && n < 6.2)); calls.mat(ctx, { noi: o && Math.abs(Math.sin(n * 16)) > 0.4, nham: q >= 1 && (n % 2.3) > 2.18 }); xoay(tp, n > 3.7 && n < 6.6 ? -70 + Math.sin(n * 5) * 8 : 0); xoay(ta, n > 3.7 && n < 6.6 ? 70 - Math.sin(n * 5) * 8 : 0); const sy = 1 + (o ? Math.abs(Math.sin(n * 16)) * 0.035 : 0); w.setLocalScale(s0, s0 * sy, s0);
    });
  },
  // ═════ ô nhìn của Vua: hiện ra như bong bóng, cảnh bên trong đang xuôi thì xoay lộn đầu, chữ số đổi theo
  onhin(ctx, kieu, at, duoi = 't', cho = 900) {
    const { world, now, run } = ctx, e = world.props.onhin; if (!kieu) { e.enabled = false; return; } run(['put', 'onhin', at, [0, 0, 0], 0, 0], true); for (const n of ['b18', 'b9']) node(ctx, `onhin/${n}`).enabled = n === kieu; for (const n of ['dt', 'dp']) node(ctx, `onhin/${n}`).enabled = n === `d${duoi}`; const n = node(ctx, `onhin/${kieu}`); if (now) { run(['turn', `onhin/${kieu}`, [0, 0, 180], 0], true); e.setLocalScale(1, 1, 1); return; }
    run(['turn', `onhin/${kieu}`, [0, 0, 0], 0], true); const g = goc(n), me = e.__anim = {}, q = new pc.Quat(), qq = new pc.Quat(); let keng = false;
    world.tween(cho + 1500, (k) => { if (e.__anim !== me) return; const t = k * (cho + 1500), s = lo(kep(t / 360)); e.setLocalScale(Math.max(0.01, s), Math.max(0.01, s), 1); const u = kep((t - cho) / 1050), f = u < 0.8 ? muot(u / 0.8) * 1.05 : 1.05 - 0.05 * muot((u - 0.8) / 0.2); n.setLocalRotation(qq.mul2(g.r, q.setFromEulerAngles(0, 0, 180 * f))); if (u >= 0.8 && !keng) { keng = true; tieng('keng'); run(['emit', 'star', { at: 'onhin', d: [0, 0, 0.1] }, { n: 8, area: [0.3, 0.3, 0] }]); } });
  },
  meo(ctx, at) { const { world, run, now } = ctx, e = world.props.meo; if (!at) { e.enabled = false; return; } run(['put', 'meo', at, [0, 0, 0], 0, 0], true); if (now) return; run(['size', 'meo', 1, 380, 0.2]); [['o1', 1900], ['o2', 2600], ['chin', 3700]].forEach(([n, t]) => { run(['delay', t, ['size', `meo/${n}`, 1, 420, 1.5]]); run(['delay', t, ['call', 'keu1', n === 'chin' ? 'keng' : 'bop']]); }); },
  // ═════ cửa mười tám. st = [số giữa vòng 1..4, null = dấu hỏi]; sang = số ổ đã mở
  khoa(ctx, st = [], sang = 0) {
    const { world, run } = ctx, cua = world.props.cuathat; O.forEach((o, i) => { if (!o) return; const e = world.props[o[0]]; if (e.parent !== cua) e.reparent(cua); e.enabled = true; e.__touched = true; e.setLocalPosition(...o[1]); e.setLocalEulerAngles(0, 0, 0); e.setLocalScale(o[2], o[2], o[2]); const n = st[i - 1]; calls.so(ctx, i, n ?? null); run(['turn', `cuathat/v${i}`, [0, 0, -36 * (n || 0)], 0], true); }); for (const k of [1, 2, 3]) node(ctx, `cuathat/sang${k}`).enabled = k <= sang;
    const m = world.props.conmat; if (m.parent !== cua) m.reparent(cua); m.setLocalPosition(-0.75, 0.342, 0.060); m.setLocalEulerAngles(0, 0, 0); m.setLocalScale(1, 1, 1); m.enabled = false; m.__nhin = null;
  },
  so(ctx, k, n) { for (let d = 0; d < 10; d++) node(ctx, `${O[k][0]}/s${d}`).enabled = d === n; node(ctx, `${O[k][0]}/hoi`).enabled = n === null || n === undefined; },
  tach(ctx, k) { const { run, now } = ctx, n = `cuathat/sang${k}`; node(ctx, n).enabled = true; if (now) return; run(['size', n, 1, 460, 2.4]); run(['fx', { at: n, d: [0, 0, 0.1] }]); run(['emit', 'sparkle', { at: n, d: [0, 0.05, 0.1] }, { n: 14, area: [0.25, 0.2, 0.02] }]); for (const v of k === 3 ? [3, 4] : [k]) run(['glow', `cuathat/v${v}`, 0, 1600, 0.5]); },
  // con mắt tròn xoe trồi lên sau lỗ khóa, liếc sang Vua, chớp hai cái. on = 0: tụt mất
  mattrom(ctx, on = 1) {
    const { world, now } = ctx, e = world.props.conmat, c = node(ctx, 'conmat/con'), m = node(ctx, 'conmat/mi'), g = goc(c), S = e.__wrap ? 1 : 1; e.enabled = Boolean(on); m.enabled = false; if (!on) { e.__nhin = null; return; } if (now) { e.setLocalScale(1, 1, 1); return; } const me = e.__nhin = {}; e.__touched = true;
    world.tween(3e5, (k) => { if (e.__nhin !== me) return; const t = k * 300, s = lo(kep(t / 0.32)); e.setLocalScale(Math.max(0.02, s), Math.max(0.02, s), 1); const l = t < 0.9 ? 0 : t < 1.5 ? -(t - 0.9) / 0.6 : t % 4.6 > 3.4 ? 0.7 : -1; c.setLocalPosition(g.p.x + l * 0.017 * S, g.p.y - 0.006 * Math.abs(l), g.p.z); const n = t % 1.9; m.enabled = t > 1.5 && (n < 0.13 || (n > 0.26 && n < 0.38)); });
  },
  // Vua chui vào cửa tí hon: người trườn tới, đầu vào trong, hai chân thò ra
  chui(ctx, dap = 0, ms = 900) {
    const { world, cast, now, run } = ctx, a = cast.actors[V], D = [B + 2.85, -1.60], x0 = a.curX, z0 = a.curZ; calls.the(ctx, 'bo', ms, { dap }); if (dap) a.__the.dap = dap; run(['gian', V, { chan: 1.65 }], now); const dat = (x, z) => { cast.setActorImmediate(V, { x, z, yaw: 180, pose: 'idle', ignoreCollisions: true }); a.goalYaw = a.curYaw = 180; }; if (now || (Math.hypot(x0 - D[0], z0 - D[1]) < 0.05)) { dat(...D); return; }
    world.tween(ms, (k) => { if (a.__the?.kieu !== 'bo') return; const u = muot(k); dat(x0 + (D[0] - x0) * Math.min(1, u * 1.5), z0 + (D[1] - z0) * u); });
  },
  // ═════ đồng hồ: chín tiếng boong, chín đèn, Dẻo chín hình
  dh(ctx, n = 0, gio = 9) { for (let k = 1; k <= 9; k++) { node(ctx, `dongho/d${k}`).enabled = k <= n; ctx.run(['glow', `dongho/d${k}`, k <= n ? 0.55 : 0, 0], true); } ctx.run(['turn', 'dongho/kimg', [0, 0, -30 * gio], 0], true); ctx.run(['turn', 'dongho/kimp', [0, 0, gio === 9 ? 0 : -240], 0], true); },
  boong(ctx) {
    const { world, cast, now, run } = ctx, a = cast.actors.deo, T0 = 500, N = 760, H = [{ s: [1.75, 0.50, 1.2], r: [0, 0, 0], y: 0 }, { s: [0.50, 1.55, 0.50], r: [0, 0, 0], y: 0 }, { s: [1.55, 1.12, 0.12], r: [0, 0, 0], y: 0 }, { s: [1, 1, 1], r: [0, 0, 180], y: 0.86 }, { s: [1.8, 0.13, 1.8], r: [0, 0, 0], y: 0.01 }, { s: [0.8, 1.25, 0.8], r: [0, 0, 32], y: 0.05 }, { s: [1.35, 0.72, 1.35], r: [0, 0, 0], y: 0.22 }, { s: [1, 1.1, 1], r: [0, 0, -88], y: 0.17 }, { s: [1.42, 1.42, 1.42], r: [0, 0, 0], y: 0 }];
    if (now) { calls.dh(ctx, 9); run(['dang', 'deo'], true); return; } calls.dh(ctx, 0); const me = world.__boong = {}, ch = node(ctx, 'dongho/chuong'), g = goc(ch), q = new pc.Quat(), qq = new pc.Quat(); let c = -1;
    world.tween(T0 + N * 9 + 900, (k) => {
      if (world.__boong !== me) return; const t = k * (T0 + N * 9 + 900) - T0; if (t < 0) return; const i = Math.min(8, Math.floor(t / N)), u = (t - i * N) / 1000; if (i !== c) { c = i; node(ctx, `dongho/d${i + 1}`).enabled = true; run(['size', `dongho/d${i + 1}`, 1, 420, 1.9]); run(['glow', `dongho/d${i + 1}`, 0.55, 300, 1]); tieng('keng'); tieng('tung'); run(['emit', 'notes', { at: 'dongho', d: [0.1, 2.25, 0.2] }, { n: 2 }]); run(['rung', 'dongho', 420]); }
      ch.setLocalRotation(qq.mul2(g.r, q.setFromEulerAngles(0, 0, Math.sin(u * 13) * 34 * Math.exp(-u * 2.6)))); if (k >= 1) { ch.setLocalRotation(g.r); run(['dang', 'deo', null, 420]); return; } const h = H[i], b = Math.exp(-u * 4.2) * Math.sin(u * 62) * 0.17, f = Math.min(1, u / 0.07); cung(a, { s: [h.s[0] * (1 + b) * f + (1 - f), h.s[1] * (1 - b) * f + (1 - f), h.s[2] * (h.s[2] < 0.3 ? 1 : 1 + b) * f + (1 - f)], r: h.r.map((v) => v * f + b * 20), y: h.y * f });
    });
  },
  nangra(ctx, on = 1, ms = 1500) { const { run, now } = ctx, e = ctx.world.props.nang; e.enabled = Boolean(on); if (!on) return; run(['put', 'nang', [CONG[0], 0.026, CONG[2] + 0.05], [0, 0, 0], 0, 0], true); if (!now) run(['size', 'nang', [1, 1, 1], ms, [0.5, 1, 0.04]]); },
  quaylac(ctx) { const { world, now } = ctx, n = node(ctx, 'dongho/lac'), g = goc(n), me = world.__lacdh = {}, q = new pc.Quat(), qq = new pc.Quat(); if (now && window.__noAnim) return; world.tween(3e5, (k) => { if (world.__lacdh !== me) return; n.setLocalRotation(qq.mul2(g.r, q.setFromEulerAngles(0, 0, Math.sin(k * 300 * 2.6) * 11))); }); for (const [r, v] of [['rang1', 26], ['rang2', -37], ['rang3', 30]]) world.spin(r, 'z', v); },
};
const cs = (i) => ({ model: 'chuso', at: [0, 1, 0], hidden: true, off: ['s0', 's1', 's2', 's3', 's4', 's5', 's6', 's7', 's8', 's9'] });
const cuaSo = (x, n) => ({ model: 'cuaso', zone: 'b', at: [x - 0.39, 0.014, -1.69], off: ['n12', 'n24', 'n30'].filter((k) => k !== n) });
const OK1 = khung(B + 2.72, 1.13, -1.6, 1.62, 3), OK3 = khung(B + 2.845, 0.80, -1.6, 1.52, 3);
const S1 = [null, null, null, null];
export const CHAPTER_SCRIPT = {
  n: 9, id: 'cuuchia-ch09', v: 1, icon: '🗝️', calls, away: ['sao'],
  // trong tháp ban đêm: trời vẫn xanh đêm, đèn lồng làm tường và mặt người ấm lên
  moods: { night: { tint: [0.89, 0.85, 0.99], sun: '#ffdcc0', k: 1.04, ambient: [0.19, 0.17, 0.24], exposure: 1.0, glow: 1 } },
  cast: ['bin', 'besao'],
  props: {
    vuongmien: { at: [A - 1.4, 0.5, -1], hidden: true, first: true, off: ['to', 'gap'] },
    cuato: { zone: 'a', at: [A - 1.45, 0.012, -2.88], first: true }, taynam: { zone: 'a', at: [A - 1.17, 0.93, -2.8], hidden: true, first: true, scale: 0.66, hold: { socket: 'FRONT', offset: [0.155, 0.10, 0.16], euler: [0, 28, -8] } }, so9: { zone: 'a', at: DIA, first: true, hold: { socket: 'FRONT', offset: [0, 0, 0.23] } }, chin: { zone: 'a', at: [A + 1, 1, -1], scale: 0.8, hidden: true },
    densao: { at: [A + 1.5, 0.4, -0.5], hidden: true, first: true, hold: { socket: 'R', offset: [0, -0.02, 0.03] } },
    c12: cuaSo(CUA[0], 'n12'), c24: cuaSo(CUA[1], 'n24'), c30: cuaSo(CUA[2], 'n30'), choi: { at: [B - 4.1, 0.03, -2.2], scale: 1.22, hidden: true, off: ['nham', 'noi', 'tach'] },
    onhin: { zone: 'b', at: [B, 1.3, -1.2], hidden: true, off: ['b9', 'dp'] }, meo: { zone: 'b', at: [B, 1, -1], hidden: true },
    cuathat: { zone: 'b', at: CT, off: ['sang1', 'sang2', 'sang3'] }, cs1: cs(1), cs2: cs(2), cs3: cs(3), cs4: cs(4), conmat: { at: LO, hidden: true, off: ['mi'] }, giay: { zone: 'b', at: [B + 2.845, 1.22, -1.60], scale: 0.86, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.02, 0.21] } },
    cuati: { zone: 'b', at: TI }, chia: { zone: 'b', at: [B + 2.85, 0.2, -2.3], hidden: true, scale: 1.15, hold: { socket: 'FRONT', offset: [0.18, 0.20, 0.10] } },
    dongho: { zone: 'c', at: DH, off: ['d1', 'd2', 'd3', 'd4', 'd5', 'd6', 'd7', 'd8', 'd9'] }, rang1: { model: 'rang', zone: 'c', at: [C - 3.35, 1.72, -2.36] }, rang2: { model: 'rang', zone: 'c', at: [C - 2.80, 1.36, -2.36], scale: 0.68 }, rang3: { model: 'rang', zone: 'c', at: [C + 0.42, 1.80, -2.36], scale: 0.82 },
    cong1: { model: 'canhcong', zone: 'c', at: [C + 1.515, 0.012, -2.45] }, cong2: { model: 'canhcong', zone: 'c', at: [C + 3.585, 0.012, -2.45], rot: [0, 180, 0] }, nang: { zone: 'c', at: CONG, hidden: true },
  },
  dress: [],
  scenes: [
    // ═════ Trang 1 · chân tháp, chạng vạng
    { zone: 'a', light: 'dusk', title: 'Cửa vừa sập',
      camera: { target: [A - 0.1, 1.24, -1.6], yaw: 0, pitch: 4, dist: 5.7, fov: 41 }, close: { target: [A + 0.2, 0.88, -1.3], yaw: 0, pitch: 6, dist: 4.0, fov: 41 },
      startActors: { deo: { x: A - 2.45, z: -1.15, yaw: 35 }, deoem: { x: A - 1.45, z: -0.98, yaw: 0 }, bedeo: { x: A - 0.68, z: -1.15, yaw: -20 }, com: { x: A + 0.08, z: -0.98, yaw: -15 }, bin: { x: A + 0.86, z: -0.95, yaw: -10 }, besao: { x: A + 1.52, z: -0.62, yaw: -20 } },
      setup: [['call', 'giu', 0], ['call', 'the', 0], DOI, ['hide', 'chin'], ['show', 'densao'], ['hold', 'besao', 'densao']],
      cham: [],
      beats: [
        { goc: 't1.l1', do: [DOI, ['rung', 'cuato', 900], ['call', 'keu1', 'tung'], ['emit', 'dust', [A - 1.45, 0.15, -2.6], { n: 14, area: [0.8, 0.05, 0.05] }], im('deo', [A - 1.45, -2.6], 'gasp'), im('bedeo', [A - 1.2, 1], 'gasp'), im('com', [A - 0.6, 1], 'gasp'), ...sau(500, noi('bin', [A + 0.6, 2], 'cheer')), ...sau(2900, noi('bin', [A + 0.6, 2]), ['dang', 'bin', { s: [1.08, 0.82, 1.08], y: 0 }, 700]), im(V, [A - 1.4, -2.6])] },
        { goc: 't1.l2', focus: kh(A - 1.42, 0.72, -1.2, 2.7, 5), do: [['dang', 'bin'], ['show', 'taynam'], ['hold', V, 'taynam'], im(V, [A - 1.4, 2], 'holdShow'), im('bin', V), im('deo', V), im('bedeo', V), im('com', V), im('besao', V), ...sau(1700, ['focus', kh(A - 1.43, 0.46, -0.98, 1.45, 4)]), ...sau(3300, im(V, [A - 1.2, 2], 'holdShow'), ['nhun', V, 0.03, 1, 400])] },
        { goc: 't1.l3', focus: kh(A - 1.43, 0.50, -0.98, 1.6, 4), do: [['show', 'taynam'], ['hold', V, 'taynam'], noi(V, [A - 1.1, 2], 'holdShow'), ['call', 'lac', V, { deg: 5, hz: 2.4, ms: 1400 }], ...sau(2500, ['dang', V, { s: [1.10, 0.80, 1.10], y: 0 }, 500]), ...sau(3400, ['dang', V, { s: [0.94, 1.16, 0.94], y: 0 }, 240])] },
        { goc: 't1.l4', focus: kh(A + 1.32, 0.56, -0.8, 1.9, 5), do: [['dang', V, null, 200], ['drop', V], ['hide', 'taynam'], ['show', 'densao'], ['hold', 'besao', 'densao'], noi('besao', [A + 1.3, 2], 'wave'), ['emit', 'light', { at: 'besao', d: [0, 0.2, 0.1] }, { n: 10 }], ['nhun', 'besao', 0.10, 2, 900], im('bin', 'besao'), ...sau(2600, noi('besao', [A + 1.7, 1.6]))] },
        { goc: 't1.l5', focus: kh(A + 1.50, 1.00, -1.4, 2.7, 4), do: [['walk', 'bin', [A + 1.02, -1.25], [A + 1.5, 0.4], 1.5], ...sau(700, noi('bin', [A + 1.6, 0.4], 'pointAt')), im('besao', [A + 1.5, -1.8]), ['walk', V, [A + 0.55, 0.12], [A + 1.6, -1.6], 2.6], ['rung', 'so9', 1400], im('com', [A + 1.2, -1.8])] },
        { goc: 't1.l6', focus: kh(A + 1.92, 0.94, -1.3, 2.5, 4), do: [['walk', V, [A + 2.22, -0.72], [A + 2.0, 2], 3.2], ...sau(900, noi(V, [A + 2.1, 2], 'cheer'), ['nhun', V, 0.10, 3, 1200]), im('bin', V), im('besao', V)] },
        { goc: 't1.l7', focus: kh(A + 1.95, 1.02, -1.4, 2.6, 4), do: [['enter', V, [A + 2.22, -0.72], [A + 2.95, -1.25]], im(V, [A + 2.95, -1.25]), ['call', 'xoaybien', 4600], im('bin', [A + 2.3, -1.4]), im('besao', [A + 2.3, -1.8], 'gasp')] },
        { goc: 't1.l8', focus: kh(A + 2.0, 0.92, -1.4, 2.45, 4), do: [['put', 'so9', DIA, [0, 0, 180], 0, 0], noi(V, [A + 2.0, 2], 'cheer'), ['nhun', V, 0.16, 3, 1300], ['glow', 'so9', 0, 1500, 0.35], im('bin', [A + 1.9, 0.6])] },
        { goc: 't1.l9', focus: kh(A + 1.5, 0.76, -1.1, 2.3, 4), do: [['put', 'so9', DIA, [0, 0, 180], 0, 0], noi('bin', [A + 1.3, 1.4], 'pointAt'), im(V, 'bin'), ...sau(900, ['walk', V, [A + 1.72, -0.98], 'bin', 2.6])] },
        { goc: 't1.l10', focus: kh(A + 1.45, 0.68, -1.1, 2.0, 4), do: [['enter', V, [A + 1.72, -0.98], 'bin'], noi(V, [A + 1.2, 0.2], 'cheer'), ['dang', V, { s: [1.18, 1.62, 1.18], y: 0 }, 150], im('bin', V, 'gasp'), ['dang', 'bin', { s: [0.92, 0.86, 0.92], r: [0, 0, 7], y: 0 }, 180], ['call', 'keu1', 'tung']] },
        { goc: 't1.l11', focus: kh(A + 0.85, 0.98, -0.7, 2.3, 3), do: [['walk', 'com', [A - 0.05, -1.08], [A + 0.6, 0], 1.6], ['walk', 'bin', [A + 0.72, -0.62], [A + 0.7, 3], 2.2], ['dang', V, null, 260], ['dang', 'bin', null, 260], ['walk', V, [A + 2.22, -0.80], [A + 1.9, 2], 1.6], ...sau(1350, ['call', 'nhay9'], im('bin', [A + 0.72, 3])), ...sau(1400, im(V, [A + 2.0, 2], 'cheer'))] },
      ] },
    // ═════ Trang 2 · hành lang cửa số
    { zone: 'b', light: 'night', title: 'Toàn cửa là cửa', travelMs: 5400, carry: ['so9'], leave: [['hide', 'chin'], ['call', 'tamso']],
      camera: { target: [B - 2.0, 1.20, -1.4], yaw: 0, pitch: 4, dist: 5.6, fov: 41 }, close: { target: [B - 2.6, 0.92, -1.3], yaw: 0, pitch: 5, dist: 3.4, fov: 41 },
      startActors: { bedeo: { x: B - 5.05, z: -0.72, yaw: 40 }, deoem: { x: B - 3.42, z: -0.72, yaw: -20 }, com: { x: B - 0.30, z: -0.92, yaw: -25 }, deo: { x: B + 0.55, z: -0.85, yaw: -25 }, besao: { x: B + 1.28, z: -0.45, yaw: -25 }, bin: { x: B + 1.98, z: -0.75, yaw: -30 } },
      setup: [['call', 'giu', 0], ['call', 'the', 0], DOI, ['call', 'tamso'], ['call', 'dongcua'], ['call', 'khoa', S1, 0], ['hold', 'besao', 'densao'], ['call', 'onhin', 0], ['call', 'meo', 0]],
      cham: [],
      beats: [
        { goc: 't2.l1', do: [DOI, ['call', 'tamso'], ['call', 'dongcua'], im(V, [B - 4.0, -1.7]), ...sau(2600, ['focus', kh(B - 3.75, 0.86, -1.4, 2.6, 4)]), ...sau(3700, im(V, [B - 3.8, -1.7], 'reachTouch')), ...sau(4200, ['call', 'mocua', 'c12', -102, 420], ['call', 'keu1', 'tung'], im(V, [B - 3.9, -1.6], 'cheer')), im('bedeo', V)] },
        { goc: 't2.l2', focus: kh(B - 3.74, 0.80, -1.4, 2.4, 4), do: [['call', 'dongcua'], ['call', 'mocua', 'c12', -102, 0], ['call', 'tho', 0, { cho: 1500, tre: 700, noi: 900 }], ...sau(1750, ['call', 'nhay', V, [B - 3.20, -0.88], [B - 3.7, -0.2], 460, 0.36, [im(V, [B - 3.6, 0], 'gasp'), ['dang', V, { s: [1.12, 0.84, 1.12], y: 0 }, 160]]]), ...sau(2700, ['dang', V, null, 240])] },
        { goc: 't2.l3', focus: kh(B - 2.60, 0.80, -1.4, 2.4, 4), do: [['dang', V, null, 0], ['call', 'sam', 0], ['walk', V, [B - 2.28, -0.70], [B - 2.9, -1.7], 3.6], ...sau(200, ['hide', 'choi']), ...sau(900, im(V, [B - 2.9, -1.7], 'reachTouch')), ...sau(1150, ['call', 'mocua', 'c24', -102, 340], ['call', 'tho', 1, { cho: 260, tre: 520, noi: 1300 }]), ...sau(1650, ['call', 'nhay', V, [B - 2.02, -0.86], [B - 2.5, 0], 460, 0.46, [im(V, [B - 2.4, 0.4], 'gasp')]], ['call', 'keu1', 'phut'])] },
        { goc: 't2.l4', focus: kh(B - 1.45, 0.80, -1.4, 2.35, 4), do: [['call', 'sam', 1], ['walk', V, [B - 1.12, -0.72], [B - 1.8, -1.7], 3.0], ...sau(200, ['hide', 'choi']), ...sau(700, im(V, [B - 1.8, -1.7], 'reachTouch')), ...sau(950, ['call', 'mocua', 'c30', -102, 700, 0], ['call', 'tho', 2, { cho: 420, tre: 500, noi: 4200, tach: 1 }], ['emit', 'steam', [B - 2.08, 0.50, -1.30], { ms: 6000, rate: 0.8 }]), ...sau(2300, im(V, [B - 1.3, 0.6], 'gasp'), ['dang', V, { s: [1.12, 0.86, 1.12], y: 0 }, 900]), im('com', V)] },
        { goc: 't2.l5', focus: kh(B - 1.20, 0.74, -1.2, 2.2, 4), do: [['call', 'dongcua'], ['call', 'mocua', 'c30', -102, 0], ['dang', V, null, 200], ['call', 'chodung', 1], noi(V, [B - 0.9, 2], 'cheer'), ['call', 'lac', V, { deg: 12, hz: 3, ms: 2200 }], ...sau(2500, noi(V, [B - 1.0, 2], 'pointAt'))] },
        { goc: 't2.l6', focus: kh(B - 0.62, 0.76, -1.0, 2.1, 4), do: [['call', 'sam', 2], ...sau(180, ['hide', 'choi']), ['call', 'tamso'], ['walk', 'com', [B - 0.32, -0.88], [B - 0.6, 1.4], 1.4], noi('com', [B - 0.6, 1.4], 'holdShow'), ['walk', V, [B - 1.08, -0.66], 'com', 1.6]] },
        { goc: 't2.l7', focus: kh(B - 0.86, 0.62, -0.8, 1.9, 4), do: [['call', 'dongcua'], ['call', 'tamso'], ['enter', V, [B - 1.08, -0.66], [B - 0.7, 1.6]], noi(V, [B - 0.7, 1.6], 'cheer'), ...sau(1900, noi(V, [B - 1.6, 1.2]), ['dang', V, { s: [1.10, 0.70, 1.10], y: 0 }, 900], ['emit', 'drops', { at: V, d: [0.1, 0.18, 0.06] }, { ms: 2600, rate: 2 }]), im('com', V, 'holdShow')] },
        { goc: 't2.l8', focus: kh(B - 1.28, 0.80, -0.9, 2.1, 4), do: [['dang', V, null, 300], ['enter', V, [B - 1.08, -0.66], [B - 1.3, 1.4]], ['walk', 'deo', [B - 1.76, -0.78], [B - 1.2, 1.2], 3.2], ...sau(1500, noi('deo', [B - 1.3, 1.6])), ...sau(2900, noi('deo', [B - 1.0, 0.9], 'wave')), im(V, [B - 1.8, 0.7]), im('com', [B - 1.5, 0.9], 'holdShow')] },
        { goc: 't2.l9', focus: kh(B - 1.30, 0.82, -0.8, 2.15, 4), do: [['enter', 'deo', [B - 1.76, -0.78], [B - 1.4, 1.2]], ['dang', 'deo', { s: [1.1, 0.72, 1.1], y: 0 }, 400], im(V, [B - 1.0, 2], 'gasp'), ...sau(500, ['call', 'the', 'treo', 0, { dau: 1 }], ['call', 'giu', 1]), ...sau(950, ['call', 'the', 'treo', 1300], ['dang', 'deo', null, 900], im('deo', [B - 1.4, 1.2])), ...sau(1700, ['call', 'roimu']), ...sau(2300, im(V, [B - 1.0, 2]))] },
        { goc: 't2.l10', focus: kh(B - 0.95, 0.94, -0.9, 2.7, 3), do: [['call', 'the', 'treo'], ['call', 'roimu0'], ['call', 'tamso'], ['enter', 'deo', [B - 1.76, -0.78], [B - 1.4, 1.2]], ['call', 'giu', 1], noi(V, [B - 0.7, 2]), ['walk', 'com', [B + 0.02, -0.92], [B - 0.5, 1.6], 1.4, 'holdShow'], ['call', 'onhin', 'b9', [B - 0.42, 1.36, -1.10], 't', 900], ...sau(2300, noi(V, [B - 0.7, 2]))] },
        { goc: 't2.l11', focus: kh(B + 1.05, 0.76, -0.8, 2.45, 4), do: [['call', 'onhin', 0], ['call', 'the', 'treo'], ['enter', 'deo', [B - 1.76, -0.78], [B - 1.4, 1.2]], ['call', 'giu', 1], ['call', 'roimu0'], noi('besao', [B + 1.2, 2], 'cheer'), ['nhun', 'besao', 0.08, 2, 800], ['call', 'meo', [B + 1.10, 1.12, -0.85]], ...sau(1500, noi('besao', [B + 1.15, 2], 'pointAt')), im('bin', 'besao')] },
      ] },
    // ═════ Trang 3 · cửa mười tám
    { zone: 'b', light: 'night', title: 'Đi bằng tay', travelMs: 2600, leave: [['call', 'meo', 0], ['call', 'giu', 0]],
      camera: { target: [B + 1.55, 1.18, -1.4], yaw: 0, pitch: 4, dist: 5.4, fov: 41 }, close: { target: [B + 2.6, 0.92, -1.3], yaw: 0, pitch: 5, dist: 3.3, fov: 41 },
      startActors: { deoem: { x: B - 1.05, z: -0.62, yaw: 20 }, deo: { x: B + 0.02, z: -1.10, yaw: 20 }, besao: { x: B + 0.86, z: -1.18, yaw: 15 }, bedeo: { x: B + 4.02, z: -0.92, yaw: -25 }, bin: { x: B + 4.72, z: -0.72, yaw: -25 }, com: { x: B + 5.42, z: -0.85, yaw: -25 } },
      setup: [['call', 'giu', 0], ['call', 'the', 'tay'], ['gian', V, { tay: 2.1 }], ['call', 'chan', 1], ['gian', 'deo', { tay: 1 }], ['call', 'dongcua'], ['call', 'khoa', S1, 0], ['call', 'onhin', 0], ['call', 'meo', 0], ['drop', 'com'], ['hide', 'so9'], ['hold', 'besao', 'densao'], ['hide', 'giay'], ['call', 'mocua', 'cuathat', 0, 0], ['call', 'mocua', 'cuati', 0, 0]],
      cham: [],
      beats: [
        { goc: 't3.l1', focus: kh(B + 0.45, 0.80, -1.0, 3.4, 5), do: [['call', 'the', 'tay'], ['gian', V, { tay: 2.1 }], ['call', 'chan', 1], ['walk', V, [B + 1.72, -0.50], [B + 2.2, 1.4], 0.85], im('deo', V, 'clap'), im('besao', V, 'clap')] },
        { goc: 't3.l2', focus: kh(B + 2.2, 1.02, -1.2, 2.95, 3), do: [['enter', V, [B + 1.72, -0.50], [B + 2.2, 2]], ['call', 'the', 'tay'], ['call', 'chan', 1], noi(V, [B + 2.1, 2]), ['call', 'onhin', 'b18', [B + 1.62, 1.40, -1.10], 't', 800], im('bedeo', [B + 2.9, 0.4])] },
        { goc: 't3.l3', focus: kh(B + 3.1, 1.05, -1.3, 2.9, 3), do: [['call', 'onhin', 'b18', [B + 1.62, 1.40, -1.10], 't', 0], ['walk', 'bedeo', [B + 3.92, -1.02], [B + 3.6, 1.4], 1.2], noi('bedeo', [B + 3.6, 1.6], 'pointAt'), ...sau(1400, ['glow', 'cuathat/than', 0, 1200, 0.18]), ...sau(2200, noi('bedeo', [B + 3.7, 2]))] },
        { goc: 't3.l4', focus: kh(B + 1.6, 0.96, -1.2, 2.7, 3), do: [['call', 'onhin', 'b18', [B + 1.80, 1.36, -1.10], 't', 0], noi('besao', [B + 1.0, 2], 'cheer'), ['nhun', 'besao', 0.10, 3, 1300], im(V, [B + 1.8, 2]), ...sau(2600, noi('besao', [B + 1.2, 2], 'clap'))] },
        { goc: 't3.l5', focus: kh(B + 2.85, 0.98, -1.5, 2.15, 3), do: [['call', 'onhin', 0], ['call', 'khoa', S1, 0], ['emit', 'sparkle', [B + 2.85, 1.0, -1.5], { n: 14, area: [0.6, 0.6, 0.02] }], ...[1, 2, 3].flatMap((k) => sau(1500 + k * 520, ['glow', `cuathat/v${k}`, 0, 700, 0.5], ['call', 'keu1', 'bop']))] },
        { goc: 't3.l6', focus: kh(B + 2.0, 1.00, -1.4, 2.5, 3), do: [['call', 'khoa', S1, 0], ['walk', V, [B + 0.95, -0.35], [B + 1.8, 0.6], 1.0], ['walk', 'besao', [B + 1.72, -1.15], [B + 2.0, 1], 1.6], ...sau(1000, noi('besao', [B + 2.0, 1.2], 'pointAt')), ['glow', 'cuathat/v1', 0, 2400, 0.4]] },
        { goc: 't3.l7', focus: OK1, do: [['call', 'khoa', S1, 0], ['enter', 'besao', [B + 1.72, -1.15], [B + 2.2, 0.6]]], interactive: { type: 'quay', hint: '🔒 Xoay vòng số: 2 cộng mấy là 9?', prop: 'cuathat/v1', truc: 'z', nac: 10, tu: 0, dich: 7, size: 190, focus: OK1, settleMs: 700, onNac: (i, api) => api.run(['call', 'so', 1, i]), saiDo: [['rung', 'cuathat', 420]], onDone: [['call', 'so', 1, 7], ['call', 'tach', 1]] } },
        { goc: 't3.l8', focus: kh(B + 3.6, 0.96, -1.2, 2.6, 3), do: [['call', 'khoa', [7], 1], noi('bin', [B + 4.3, 2], 'cheer'), ['nhun', 'bin', 0.12, 3, 1300], im('bedeo', [B + 3.6, 1.6], 'clap'), ...sau(2700, noi('bin', [B + 4.4, 2], 'clap'))] },
        { goc: 't3.l9', focus: sat(B + 2.98, 1.13, -1.6, 1.62, 3), do: [['call', 'khoa', [7], 1]], interactive: { type: 'quay', hint: '🔒 Xoay tiếp: 3 cộng mấy là 9?', prop: 'cuathat/v2', truc: 'z', nac: 10, tu: 0, dich: 6, size: 190, focus: sat(B + 2.98, 1.13, -1.6, 1.62, 3), settleMs: 700, onNac: (i, api) => api.run(['call', 'so', 2, i]), saiDo: [['rung', 'cuathat', 420]], onDone: [['call', 'so', 2, 6], ['call', 'tach', 2]] } },
        { goc: 't3.l10', focus: kh(B + 3.4, 0.96, -1.2, 2.4, 3), do: [['call', 'khoa', [7, 6], 2], noi('bedeo', [B + 3.7, 2], 'cheer'), ['nhun', 'bedeo', 0.12, 3, 1300], ...sau(2300, noi('bedeo', [B + 3.8, 2], 'holdShow'))] },
        { goc: 't3.l11', focus: kh(B + 2.55, 0.46, -1.3, 1.45, 4), do: [['call', 'khoa', [7, 6], 2], ['walk', 'besao', [B + 0.86, -1.18], [B + 1.8, 1], 1.6], ['walk', V, [B + 2.28, -1.12], [B + 2.9, -0.86], 1.5], ...sau(3300, ['call', 'mattrom', 1], ['call', 'keu1', 'bop'], ['focus', sat(B + 2.58, 0.42, -1.45, 1.16, 3)])] },
        { goc: 't3.l12', focus: kh(B + 2.35, 0.62, -1.2, 1.9, 4), do: [['call', 'mattrom', 1], ['call', 'nhay', V, [B + 1.62, -0.42], [B + 2.1, 1.6], 700, 0.55, [noi(V, [B + 2.0, 2], 'gasp')]], ['call', 'keu1', 'phut'], ...sau(900, ['call', 'lac2', 1]), im('bedeo', [B + 2.9, -0.4], 'gasp')] },
      ] },
    // ═════ Trang 4 · cửa trong cửa
    { zone: 'b', light: 'night', title: 'Cửa bé tí', travelMs: 2300,
      camera: { target: [B + 2.75, 1.18, -1.4], yaw: 0, pitch: 4, dist: 5.2, fov: 41 }, close: { target: [B + 2.7, 0.86, -1.3], yaw: 0, pitch: 5, dist: 3.2, fov: 41 },
      startActors: { deoem: { x: B + 1.62, z: -0.42, yaw: 15 }, deo: { x: B + 0.12, z: -1.02, yaw: 25 }, besao: { x: B + 0.88, z: -1.15, yaw: 20 }, com: { x: B + 3.98, z: -0.92, yaw: -25 }, bedeo: { x: B + 4.72, z: -1.02, yaw: -25 }, bin: { x: B - 0.68, z: -0.68, yaw: 30 } },
      setup: [['call', 'giu', 0], ['call', 'the', 'tay'], ['gian', V, { tay: 2.1 }], ['call', 'chan', 1], ['gian', 'deo', { tay: 1 }], ['call', 'khoa', [7, 6], 2], ['call', 'onhin', 0], ['call', 'mocua', 'cuathat', 0, 0], ['call', 'mocua', 'cuati', 0, 0], ['hold', 'besao', 'densao'], ['hide', 'chia'], ['put', 'giay', [B + 2.845, 1.22, -1.595], [0, 0, -4], 0, 0]],
      cham: [],
      beats: [
        { goc: 't4.l1', focus: kh(B + 3.02, 0.62, -1.3, 1.95, 4), do: [['call', 'khoa', [7, 6], 2], ['walk', 'com', [B + 3.30, -1.27], [B + 2.7, -1.36], 1.6], ...sau(800, im('com', [B + 2.7, -1.36]), ['call', 'ghe', 'com', { B: [B + 3.07, 0.55, -1.52], cui: 36, dau: -12, D: [-0.25, 1, 0.25], N: [-1, 0, 0.1] }]), ['put', 'giay', [B + 2.845, 1.22, -1.595], [0, 0, -4], 0, 0], ...sau(3000, ['call', 'ghe', 'com', null], im('com', [B + 3.1, 1.6]))] },
        { goc: 't4.l2', focus: kh(B + 3.55, 0.80, -1.2, 1.85, 4), do: [['dang', 'com', null, 300], ['walk', 'com', [B + 3.92, -0.92], [B + 3.6, 2], 1.6], ['show', 'giay'], ['hold', 'com', 'giay'], noi('com', [B + 3.7, 2], 'holdShow'), ...sau(1900, ['size', 'giay', 1.25, 320, 1]), ...sau(2600, ['size', 'giay', 1, 320, 1.25])] },
        { goc: 't4.l3', focus: OK3, do: [['drop', 'com'], ['call', 'khoa', [7, 6], 2], ['put', 'giay', [B + 2.845, 1.22, -1.595], [0, 0, -4], 500, 0.1], ['enter', 'com', [B + 3.98, -0.92], [B + 3.4, 1]]],
          interactive: { type: 'quay', hint: '🔒 Vòng bên trái: hàng chục là mấy?', prop: 'cuathat/v3', truc: 'z', nac: 10, tu: 0, dich: 4, size: 170, focus: OK3, settleMs: 350, onNac: (i, api) => api.run(['call', 'so', 3, i]), saiDo: [['rung', 'cuathat', 420]], onDone: [['call', 'so', 3, 4]],
            next: { type: 'quay', hint: '🔒 Vòng bên phải: 4 cộng mấy là 9?', prop: 'cuathat/v4', truc: 'z', nac: 10, tu: 0, dich: 5, size: 170, focus: OK3, settleMs: 700, onNac: (i, api) => api.run(['call', 'so', 4, i]), saiDo: [['rung', 'cuathat', 420]], onDone: [['call', 'so', 3, 4], ['call', 'so', 4, 5], ['call', 'tach', 3]] } } },
        { goc: 't4.l4', focus: kh(B + 1.98, 0.86, -1.3, 2.5, 3), do: [['call', 'khoa', [7, 6, 4, 5], 3], ['walk', 'besao', [B + 1.42, -1.20], [B + 1.8, 1.6], 1.6], noi('besao', [B + 1.8, 1.8], 'cheer'), ['walk', V, [B + 0.98, -0.25], [B + 1.8, 0.6], 1.0], ...sau(1300, ['nhun', 'besao', 0.12, 3, 1300], ['glow', 'cuathat/v3', 0, 1500, 0.4], ['glow', 'cuathat/v4', 0, 1500, 0.4])] },
        { goc: 't4.l5', focus: kh(B + 2.70, 0.90, -1.4, 3.0, 5, -8), do: [['call', 'khoa', [7, 6, 4, 5], 3], ['hide', 'giay'], ['call', 'keu1', 'tach'], ['walk', 'com', [B + 1.90, -1.12], [B + 2.7, 0.2], 3.8], ['walk', 'bedeo', [B + 5.62, -0.70], [B + 4.0, 0.4], 3.0], ['rung', 'cuathat', 500], ...sau(1050, ['call', 'mocua', 'cuathat', 125, 1700, 0], ['emit', 'light', [B + 2.85, 0.6, -1.8], { n: 14, area: [0.5, 0.5, 0.05] }]), ...sau(2300, ['focus', kh(B + 2.62, 0.60, -1.5, 2.45, 6, -4)], ['call', 'mocua', 'cuati', 100, 700], ['fx', [B + 2.85, 0.5, -1.9]]), ...sau(1500, im('com', [B + 2.8, -0.2], 'gasp')), ...sau(3000, im('com', [B + 3.0, -0.9], 'pointAt'))] },
        { goc: 't4.l6', focus: kh(B + 2.30, 0.62, -1.0, 2.1, 5, -6), do: [['call', 'mocua', 'cuathat', 125, 0], ['call', 'mocua', 'cuati', 100, 0], ['walk', 'com', [B + 4.98, -0.42], [B + 3.6, 0.2], 3.6], ['walk', 'bin', [B + 1.55, -0.74], [B + 2.2, 0.4], 3.0], ['walk', 'besao', [B + 0.88, -1.15], [B + 2.0, 0.4], 2.0], ...sau(1700, noi('bin', [B + 2.3, 0.6], 'pointAt')), ...sau(1500, ['walk', V, [B + 2.42, -0.86], [B + 2.2, 2], 2.6]), ...sau(600, ['call', 'the', 0, 700], ['gian', V, { tay: 1 }], ['call', 'chan', 0]), ...sau(3300, ['emit', 'light', { at: V, d: [0, 0, 0.15] }, { n: 12 }], ['glow', 'vuongmien', 0, 900, 0.5]), im('deo', 'bin')] },
        { goc: 't4.l7', focus: kh(B + 2.42, 0.44, -1.4, 1.6, 6, -8), do: [['call', 'the', 0], ['gian', V, { tay: 1 }], ['call', 'chan', 0], ['walk', V, [B + 2.56, -1.30], [B + 2.9, -1.9], 2.6], ['walk', 'bin', [B + 1.15, -0.55], [B + 2.4, -1], 1.6], ...sau(900, noi(V, [B + 2.2, 1.0], 'gasp')), ...sau(2300, noi(V, [B + 3.2, -0.7], 'pointAt'), ['call', 'lac', V, { deg: 5, hz: 7, ms: 1500 }])] },
        { goc: 't4.l8', focus: kh(B + 2.35, 0.62, -1.3, 2.05, 6, -8), do: [['call', 'chan', 0], ['enter', V, [B + 2.56, -1.30], [B + 2.3, 0.6]], ['walk', 'deo', [B + 1.86, -0.98], [B + 2.5, 0.6], 3.2], ...sau(900, noi('deo', [B + 2.6, 0.8], 'cheer')), ...sau(1700, noi('deo', [B + 2.8, -1.0], 'reachTouch'), ['gian', 'deo', { tay: 1.3 }]), im(V, 'deo')] },
        { goc: 't4.l9', focus: sat(B + 2.70, 0.27, -1.62, 1.22, 16, -20), do: [['call', 'mocua', 'cuathat', 125, 0], ['call', 'mocua', 'cuati', 100, 0], ['enter', 'deo', [B + 1.98, -1.16], [B + 2.8, -1.7]], im('deo', [B + 2.7, -0.6]), ['call', 'giu', 1], ['call', 'chui', 0, 1100], ...sau(2300, ['call', 'giu', 0], ['call', 'chui', 1, 0], ['call', 'keu1', 'keng'], ['emit', 'sparkle', [B + 2.85, 0.30, -1.95], { ms: 3800, rate: 9, area: [0.2, 0.12, 0.05] }]), ...sau(3300, im('deo', [B + 2.6, 0.2], 'gasp'))] },
        { goc: 't4.l10', focus: kh(B + 2.60, 0.48, -1.2, 1.7, 5, -6), do: [['call', 'giu', 0], ['call', 'the', 0], ['gian', V, { chan: 1 }], ['enter', V, [B + 2.82, -1.28], [B + 2.6, 2]], ['call', 'chan', 0], ['show', 'chia'], ['hold', V, 'chia'], noi(V, [B + 2.6, 2], 'holdShow'), ['nhun', V, 0.16, 3, 1400], ['emit', 'star', 'chia', { ms: 3000, rate: 5, area: [0.1, 0.1, 0.02] }], ['enter', 'deo', [B + 1.98, -1.16], [B + 2.4, 0.6]], im('deo', [B + 2.4, 0.6], 'clap'), im('com', V, 'clap')] },
      ] },
    // ═════ Trang 5 · phòng đồng hồ, chín tiếng chuông
    { zone: 'c', light: 'dusk', title: 'Chín tiếng boong', travelMs: 5400, carry: ['chia'], leave: [['call', 'the', 0], ['gian', 'deo', { tay: 1 }]],
      camera: { target: [C + 0.25, 1.26, -1.5], yaw: 0, pitch: 4, dist: 5.7, fov: 41 }, close: { target: [C - 0.3, 0.95, -1.4], yaw: 0, pitch: 5, dist: 3.6, fov: 41 },
      startActors: { bin: { x: C - 3.05, z: -0.78, yaw: 25 }, besao: { x: C - 2.18, z: -1.18, yaw: 25 }, deoem: { x: C - 0.86, z: -1.18, yaw: 0 }, deo: { x: C - 0.12, z: -1.22, yaw: 0 }, bedeo: { x: C + 0.82, z: -1.08, yaw: -20 }, com: { x: C + 1.58, z: -0.98, yaw: -20 } },
      setup: [['call', 'giu', 0], ['call', 'the', 0], ['gian', V, { tay: 1, chan: 1 }], ['call', 'chan', 0], ['show', 'chia'], ['hold', V, 'chia'], ['hold', 'besao', 'densao'], ['call', 'dh', 0, 8], ['call', 'quaylac'], ['call', 'mocua', 'cong1', 0, 0], ['call', 'mocua', 'cong2', 0, 0], ['call', 'nangra', 0], ['hide', 'choi']],
      cham: [],
      beats: [
        { goc: 't5.l1', do: [...sau(1900, ['focus', kh(C - 1.42, 0.98, -1.6, 2.9, 4)]), ['call', 'dh', 0, 8], ['call', 'chan', 0], ['show', 'chia'], ['hold', V, 'chia'], noi('besao', [C - 1.9, 2], 'pointAt'), im(V, [C - 1.4, 1], 'holdShow'), ...sau(2300, ['focus', sat(C - 1.02, 0.66, -1.6, 2.4, 4)], ['gian', V, { tay: 2.2 }], im(V, [C - 1.5, -1.5], 'reachTouch'), ['put', 'chia', [DH[0], DH[1] + 1.19, DH[2] + 0.31], [48, 0, 0], 800, 0.2], ['size', 'chia', 1.45, 700, 1]), ...sau(3500, ['gian', V, { tay: 1 }], ['rung', 'chia', 500], ['call', 'keu1', 'tach']), ...sau(3700, noi('besao', [C - 1.9, 2], 'gasp'))] },
        { goc: 't5.l2', focus: sat(C - 0.42, 0.99, -1.6, 3.5, 3), do: [['gian', V, { tay: 1 }], ['put', 'chia', [DH[0], DH[1] + 1.19, DH[2] + 0.31], [48, 0, 0], 0, 0], ['size', 'chia', 1.45, 0], ['walk', V, [C - 0.90, -0.98], [C - 0.5, 1], 2.4, 'gasp'], ['walk', 'bedeo', [C + 1.02, -0.92], [C + 0.2, 0.4], 1.5, 'gasp'], im('com', 'deo', 'gasp'), im('besao', 'deo', 'gasp'), im('bin', 'deo', 'gasp'), im('deo', [C - 0.12, 3]), ['call', 'boong']] },
        { goc: 't5.l3', focus: kh(C - 0.70, 0.48, -0.6, 1.55, 4), do: [['call', 'dh', 9], ['dang', 'deo', null, 300], ['enter', V, [C - 0.78, -0.42], [C - 0.6, 2]], noi(V, [C - 0.6, 2], 'cheer'), ...sau(2300, noi(V, [C - 0.5, 2])), ...sau(4200, noi(V, [C - 0.4, 2], 'pointAt'), ['dang', V, { s: [1.05, 0.86, 1.05], y: 0 }, 600])] },
        { goc: 't5.l4', focus: kh(C - 1.12, 0.52, -0.7, 1.95, 4), do: [['dang', V, null, 200], ['walk', 'bin', [C - 1.62, -0.62], V, 3.2], ...sau(900, noi('bin', [C - 1.0, 0.8])), ...sau(2300, noi('bin', [C - 0.9, 0.2], 'pointAt'), ['focus', sat(C - 0.92, 0.26, -0.5, 1.15, 7)], ['rung', 'vuongmien/mu', 900], ['call', 'daochan', 1]), ...sau(3400, im(V, [C - 0.8, 2], 'gasp'))] },
        { goc: 't5.l5', focus: kh(C + 1.75, 0.98, -1.6, 3.9, 6), do: [['call', 'daochan', 0], DOI, ['light', 'golden', 2600], ['call', 'mocua', 'cong1', 104, 2600, 0], ['call', 'mocua', 'cong2', -104, 2600, 0], ...sau(700, ['call', 'nangra', 1, 1900]), ['call', 'quet', 0], im('com', [C + 2.5, -2.4], 'gasp'), im('bedeo', [C + 2.5, -2.4], 'gasp'), im('deo', [C + 2.4, -1.4], 'gasp'), im(V, [C + 2.4, -0.8], 'cheer'), ['emit', 'light', [C + 2.55, 1.0, -2.1], { ms: 3200, rate: 8, area: [0.8, 0.7, 0.2] }]] },
        { goc: 't5.l6', focus: kh(C + 2.12, 0.86, -1.7, 2.7, 4), do: [['light', 'golden', 0], ['call', 'mocua', 'cong1', 104, 0], ['call', 'mocua', 'cong2', -104, 0], ['call', 'nangra', 1, 0], ['call', 'quet', 0], ['enter', 'com', [C + 1.58, -0.98], [C + 2.0, 1.2]], noi('com', [C + 2.2, 0.8]), ...sau(1500, noi('com', [C + 2.6, 0.0], 'pointAt')), im('bedeo', [C + 1.6, 0.4])] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: kh(C + 0.30, 1.06, -1.3, 4.6, 5), do: [['light', 'golden', 0], DOI, ['call', 'mocua', 'cong1', 104, 0], ['call', 'mocua', 'cong2', -104, 0], ['call', 'nangra', 1, 0], ['call', 'quet', 0], ['walk', V, [C - 0.86, -0.72], [C - 0.4, 2], 1.4], ['walk', 'bin', [C - 2.42, -0.70], [C - 1.6, 2], 1.6], im('deo', [C, 3]), im('bedeo', [C + 0.7, 3]), ['walk', 'com', [C + 1.50, -1.02], [C + 1.3, 3], 1.4], im('besao', [C - 1.8, 3])], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: kh(C + 2.36, 0.74, -2.2, 2.05, 5), do: [['light', 'golden', 0], DOI, ['call', 'mocua', 'cong1', 104, 0], ['call', 'mocua', 'cong2', -104, 0], ['call', 'nangra', 1, 0], ['call', 'quet', 1], ['walk', V, [C + 0.60, -0.40], [C + 2.4, -2.2], 2.6], ['enter', 'com', [C + 1.36, -1.02], [C + 2.5, -1.8]], ...sau(7600, im('com', [C + 2.0, 1.4], 'gasp'))] },
      ] },
  ],
};
Object.assign(calls, {
  roimu0(ctx) { ctx.run(['put', 'vuongmien', [B - 0.70, 0.03, -0.60], [0, 0, 0], 0, 0], true); for (const n of ['to', 'gap', 'mu']) { const q = node(ctx, `vuongmien/${n}`); if (q) q.enabled = n === 'mu'; } },
  // chổi đứng sẵn trong cửa thứ ba, nhấp trà
  chodung(ctx) { const { world } = ctx, e = world.props.choi, w = e.__wrap, s0 = w.__s0 ||= w.getLocalScale().x, me = e.__anim = {}; e.enabled = true; e.__touched = true; node(ctx, 'choi/tach').enabled = true; calls.mat(ctx, {}); e.setPosition(CUA[2], 0.03, -1.50); e.setLocalEulerAngles(0, 0, -7); w.setLocalScale(s0, s0, s0); if (ctx.now) return; world.tween(3e5, (k) => { if (e.__anim !== me) return; const t = k * 300, n = t % 2.6; e.setLocalEulerAngles(0, 0, -7 + Math.sin(t * 1.6) * 2.5); calls.mat(ctx, { nham: n > 0.9 && n < 1.7 }); }); },
  lac2(ctx) { const a = ctx.cast.actors[V]; if (!ctx.now) ctx.run(['nhun', V, 0.08, 4, 1300]); if (a) a.heldProp && ctx.cast.releaseProp(V); },
  // giơ cái chân có vương miện lên xem
  daochan(ctx, on) { const a = ctx.cast.actors[V], b = a.bones.legA, g = b.__bq0 ||= b.bq.clone(), me = a.__dao = {}; if (!on || ctx.now) { b.bq = g.clone(); return; } const q = new pc.Quat(); ctx.world.tween(3e5, (k) => { if (a.__dao !== me) return; const t = k * 300, u = muot(kep(t / 0.5)); b.bq = q.setFromEulerAngles(-62 * u + Math.sin(t * 9) * 9 * u, 0, 14 * u).clone().mul(g); }); },
});
