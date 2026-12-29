// Chương 15 · Ba Chú Gấu Dẻo.  a: rừng sồi thu (x -12) · b: nhà gấu trong thân cây khổng lồ, bàn dài, cửa có vết chân gấu (x 0) · c: bờ suối, tiệc đèn lồng (x 12)
// Ba bạn Dẻo đeo tai gấu gầm ba cỡ; mười tám quả dâu san ba lượt, mỗi lượt một cách kéo (rắc từng chùm, múc bằng muôi, đẩy bát tới cho dâu tự nhảy); cái nồi úp đầu mỗi lần chuông reo.
import { TAY_NGHE as T } from '../shared/tay-nghe.js?v=1';
let tieng = () => {}; if (typeof document !== 'undefined') import('../shared/tro-moi.js?v=1').then((m) => { tieng = m.tieng; }).catch(() => {});
const A = -12, B = 0, C = 12, V = 'deoem', D2R = Math.PI / 180;
const khung = (x, y, z, dist, pitch = 5, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 41, up: up ?? 0.06 });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true];
const im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const muot = (t) => t * t * (3 - 2 * t), kep = (t, a = 0, b = 1) => Math.max(a, Math.min(b, t)), day = (n, f) => Array.from({ length: n }, (_, i) => f(i));

// ═════════════ BÀN, CHỖ NGỒI, BÁT, DÂU (x tính từ tâm khu)
const TX = -0.45, TY = 0.392, TZ = -1.25, DX = 3.05, CUA = [B + 3.945, 0.02, -3.065];
const BUC = 0.30, GHE = { gaubo: [-3.04, -1.30, 48], gaume: [-2.35, -2.12, 14], ba: [-1.65, -2.12, 8], khoai: [-1.00, -2.12, 4], com: [-0.38, -2.14, 0], bedeo: [0.25, -2.12, 0], [V]: [0.87, -2.10, -4], gaube: [1.92, -1.82, -28], deo: [2.24, -0.98, -42] };
const ngoi = (O, ...ids) => Object.fromEntries(ids.map((id) => [id, { x: O + GHE[id][0], z: GHE[id][1], yaw: GHE[id][2] }]));
const cho = (id, O = B) => [O + GHE[id][0], GHE[id][1]];
const BAT = { batvua: [0.10, -1.34, 0.140, 0.100, 0.066], batto: [0.70, -1.32, 0.238, 0.128, 0.098], batbe: [1.36, -1.02, 0.112, 0.078, 0.056], bat1: [-0.40, -1.36, 0.122, 0.09, 0.060], bat2: [-0.88, -1.36, 0.122, 0.09, 0.060], bat3: [-1.36, -1.36, 0.122, 0.09, 0.060], bat4: [-1.84, -1.36, 0.122, 0.09, 0.060], bat5: [-2.32, -1.34, 0.122, 0.09, 0.060], bat6: [1.32, -1.50, 0.118, 0.09, 0.060] };   // [x, z, mặt cháo, vòng 6, vòng 3]
const NHA = (b, O = B) => [O + BAT[b][0], TY, BAT[b][1]], N = 18, DAU = day(N, (i) => `q${i + 1}`), LA = [B - 1.12, TY, -1.19];
const CU = ['batvua', 'batto', 'batbe'], MOI = ['bat1', 'bat2', 'bat3'], GAU = ['bat5', 'bat4', 'bat6'];
// chỗ quả thứ j khi bát có n quả
const o_ = (b, n, j) => { const [, , y, r6, r3] = BAT[b]; if (n === 6) { if (!j) return [0, y + 0.016, 0]; const a = (18 + 72 * [0, 0, 1, 2, 3, 4][j]) * D2R; return [r6 * Math.sin(a), y, r6 * Math.cos(a)]; } if (n === 3) { const a = 120 * j * D2R; return [r3 * Math.sin(a), y, r3 * Math.cos(a)]; } const s = j ? 1 : -1; return [s * (b === 'batto' ? 0.075 : 0.050), y, 0.012 * s]; };
const NHOM = [0, 0, 1, 1, 2, 2], CAP3 = [1, 1, 2, 0, 2, 0];      // sáu chùm; lượt ba: chùm k góp một quả cho bát gấu thứ CAP3[k]
const GOP = [[1, 'bat2', 'bat3'], [0, 'batvua', 'bat1'], [0, 'batto', 'batbe']];
function the(ten, i) {   // quả i nằm bát nào, thế mấy quả, chỗ thứ mấy
  const k = Math.floor(i / 3), t = i % 3, u = k % 2, cu = u ? MOI[(k - 1) / 2] : CU[NHOM[k]];
  if (ten === 'ba') return [CU[NHOM[k]], 6, u * 3 + t]; if (ten === 'sau') return [cu, 3, t]; if (t < 2) return [cu, 2, t]; const p = CAP3[k], c = [0, 1, 2, 3, 4, 5].filter((q) => CAP3[q] === p); return [GAU[p], 2, c.indexOf(k)];
}
const cum = (k) => [B - 1.74 + 0.255 * k, TY + 0.056, k % 2 ? -1.02 : -1.36], trongCum = (t) => [0.050 * Math.sin(t * 120 * D2R), 0, 0.050 * Math.cos(t * 120 * D2R)];
const KEO = {}; for (const k of ['nam1', 'nam2', 'nam3', 'nam4', 'nam5', 'nam6', 'muoi1', 'muoi2', 'muoi3', ...GAU]) KEO[k] = [0, 0, 0];      // ô đích của từng món: tự đổi sang bát gần tay bé nhất còn chỗ
const SAN3 = [[B - 1.12, TY, -1.01], [B - 0.15, TY, -1.01], [B + 1.04, TY, -0.95]];
const TAI = { deo: ['tai1', 0.112, 1.16], bedeo: ['tai2', 0.100, 1.05], [V]: ['tai3', 0.100, 1.05] };
const ALL = ['deo', 'bedeo', V, 'ba', 'com', 'khoai', 'gaubo', 'gaume', 'gaube'];

let q1_ = null; const qe = (x, y, z) => (q1_ ||= new pc.Quat()).setFromEulerAngles(x, y, z);
function nao(ctx) {
  const { world, cast } = ctx, st = world.__gau ||= { t: 0, tay: {}, hut: null, ban: 'b', toi: {}, dau: {}, vui: {} }; if (st.chay) return st; st.chay = true; const app = pc.Application.getApplication();
  app.on('update', (dt) => { st.t += Math.min(0.05, dt); veBan(ctx, st); veHut(ctx, st); });
  window.addEventListener('pointermove', (e) => { if (!st.cam || !st.hut) return; const r = document.querySelector('canvas').getBoundingClientRect(); veHut(ctx, st, [e.clientX - r.left, e.clientY - r.top]); }, true);
  for (const t of ['pointerup', 'pointercancel']) window.addEventListener(t, () => { setTimeout(() => { st.cam = null; st.tro = null; }, 0); }, true);
  const xoay = (b, r) => b && b.e.setLocalRotation(qe(r[0], r[1], r[2]).clone().mul(b.bq));
  app.on('prerender', () => {
    const t = st.t;
    for (const id of ['gaubo', 'gaume', 'gaube']) {   // tay gấu ngắn, một khớp: tự giơ sang hai bên, không che mặt
      const a = cast.actors[id], b = a?.bones; if (!b || !a.wrap.enabled || st.tay[id] || a.waypoints?.length) continue; const s = Math.sin(t * 8 + a.phase), p = a.pose; const r = { cheer: [-14, 0, 128 + 12 * s], wave: [-14, 0, 128 + 12 * s], gasp: [-34, 0, 58 + 3 * s], clap: [-66, -14 - 12 * s, 0], holdShow: [-44, 0, 26 + 3 * s] }[p]; if (r) { xoay(b.armA, r); xoay(b.armB, [r[0], -r[1], -r[2]]); }
    }
    for (const [id, k] of Object.entries(st.tay)) {
      const a = cast.actors[id], b = a?.bones; if (!b || !a.wrap.enabled || !k) continue; const s = Math.sin(t * 7), c = Math.sin(t * 2.2);
      if (k === 'gai') { xoay(b.armA, [-18, 0, 171 + 7 * Math.sin(t * 11)]); xoay(b.head, [6, 14, -9 + 2 * s]); }
      if (k === 'nang') { xoay(b.armA, [0, 0, 158]); xoay(b.armB, [0, 0, -158]); }
      if (k === 'om') { xoay(b.armA, [-78, 26 + 4 * c, 0]); xoay(b.armB, [-78, -26 - 4 * c, 0]); }
      if (k === 'gam') { xoay(b.armA, [-40, 0, 112 + 10 * s]); xoay(b.armB, [-40, 0, -112 - 10 * s]); xoay(b.head, [-14, 0, 0]); }
      if (k === 'cheo') { const u = Math.sin(t * 2.6); xoay(b.armA, [-62 + 26 * u, 24, 0]); xoay(b.armB, [-62 + 26 * u, -24, 0]); }
      if (k === 'cui') { xoay(b.head, [24, 0, 0]); xoay(b.armA, [-24, 0, 4]); xoay(b.armB, [-24, 0, -4]); }
      if (k === 'cung') { xoay(b.armA, [0, 0, 62 + 0.8 * Math.sin(t * 40)]); xoay(b.armB, [0, 0, -62 - 0.8 * Math.sin(t * 40)]); }
      if (k === 'ngua') xoay(b.head, [-26, 0, 0]);
      if (k === 'ngo') { xoay(b.head, [30, 10 * c, 0]); }
      if (k === 'keo') { xoay(b.armA, [-86, 0, 0]); xoay(b.armB, [-86, 0, 0]); }
    }
    if (st.thuyen) veThuyen(ctx, st);
  });
  return st;
}
// ── cái bàn: ở nhà, trên tay gấu bố, hay bên suối
function veBan({ world, cast }, st) {
  const e = world.props.ban; if (!e?.__wrap) return; e.enabled = true; e.__touched = true; e.__anim = null; if (e.parent !== world.root) e.reparent(world.root); const b = cast.actors.gaubo;
  if (st.ban === 'khieng') {   // đầu gấu bố nằm giữa hai chân bàn; bàn nhấc lên dần rồi mới đi theo
    const h = b.spec.height + 0.02 + Math.abs(Math.sin(st.t * 9)) * 0.03, u = muot(kep((st.t - st.nhac) / 0.8)), g = [b.curX + 0.72, h - 0.25, b.curZ - 0.04], H0 = [B + TX, 0.012, TZ], p = g.map((v, i) => H0[i] + (v - H0[i]) * u); p[1] += Math.sin(Math.PI * u) * 0.5; e.setPosition(...p); e.setLocalEulerAngles(0, 0, Math.sin(st.t * 4.5) * 3 * u); st.banP = p; return;
  }
  const O = st.ban === 'c' ? C : B, G = [O + TX, 0.012, TZ]; if (st.ha) { const u = kep((st.t - st.ha.t) / 0.9), f = muot(u), p = st.ha.p; e.setPosition(p[0] + (G[0] - p[0]) * f, p[1] + (G[1] - p[1]) * f + Math.sin(Math.PI * u) * 0.25, p[2] + (G[2] - p[2]) * f); e.setLocalEulerAngles(0, 0, 0); if (u >= 1) st.ha = null; return; }
  e.setPosition(...G); e.setLocalEulerAngles(0, 0, 0);
}
// ── ô đích tự tìm: món đang cầm nhắm tới bát gần nhất còn chỗ, món khác chia vào chỗ còn lại
function veHut({ world }, st, tro = null) {
  const H = st.hut; if (!H) return; const con = H.cho.map((c) => c.cap); for (const k of Object.keys(H.xong)) con[H.xong[k]]--; const nghi = [];
  for (const k of H.mon) { if (k in H.xong || k === st.cam) continue; if (world.props[k].__anim?.den) con[H.asg[k]]--; else nghi.push(k); }
  const dat = (k, j) => { H.asg[k] = j; con[j]--; const c = H.cho[j].p; KEO[k][0] = c[0]; KEO[k][1] = c[1]; KEO[k][2] = c[2]; };
  if (st.cam && !(st.cam in H.xong) && world.props[st.cam].__anim?.den) con[H.asg[st.cam]]--; else if (st.cam && !(st.cam in H.xong)) { if (tro) st.tro = tro; const q = st.tro, c = q && pc.Application.getApplication().root.findByName('MainCamera')?.camera; let m = -1, D = 1e9; if (c) H.cho.forEach((o, j) => { const w = c.worldToScreen(new pc.Vec3(...o.p)), d = Math.hypot(w.x - q[0], w.y - q[1]); if (con[j] > 0 && d < D) { D = d; m = j; } }); if (m < 0) m = H.asg[st.cam]; dat(st.cam, m); }
  for (const k of nghi) { const cu = H.asg[k], j = con[cu] > 0 ? cu : con.findIndex((c) => c > 0); if (j >= 0) dat(k, j); }
}
const hut = (ctx, st, mon, chos, nha) => { st.hut = { mon, cho: chos, nha: Object.fromEntries(mon.map((k, i) => [k, nha[i]])), xong: {}, asg: {} }; let c = chos.map((q) => q.cap); for (const k of mon) { const j = c.findIndex((v) => v > 0); st.hut.asg[k] = j; c[j]--; [0, 1, 2].forEach((d) => { KEO[k][d] = chos[j].p[d]; }); } };
// quả dâu bay vào một chỗ trong bát (bát có dời thì đích dời theo), đến nơi thì gắn luôn vào bát
function nem(ctx, i, b, n, j, { ms = 520, cao = 0.26, tre = 0, tu = null, keu = 'bop' } = {}) {
  const { world, run, now } = ctx, key = DAU[i], e = world.props[key], g = world.props[b], o = o_(b, n, j), r = [0, (i * 53) % 360, 0], xong = () => { run(['attach', key, b, o, r], now); };
  if (now) { xong(); return; } const me = e.__anim = {}; let p = null;
  world.tween(ms + tre, (k) => {
    if (e.__anim !== me) return; const t = k * (ms + tre) - tre; if (t < 0) return; if (!p) { const q = tu ? new pc.Vec3(...tu) : e.getPosition().clone(); e.reparent(world.root); e.enabled = true; e.setLocalScale(1, 1, 1); p = q; }
    const u = kep(t / ms), G = g.getPosition(), x = [G.x + o[0], G.y + o[1], G.z + o[2]]; e.setPosition(p.x + (x[0] - p.x) * u, p.y + (x[1] - p.y) * u + Math.sin(Math.PI * u) * cao, p.z + (x[2] - p.z) * u); e.setLocalEulerAngles(-360 * u, r[1], 0);
    if (k >= 1) { xong(); tieng(keu); const s0 = g.getLocalScale().x; const m2 = g.__nay = {}; world.tween(220, (q) => { if (g.__nay !== m2) return; const w = Math.sin(Math.PI * q) * 0.07; g.setLocalScale(1 + w, 1 - w, 1 + w); }); void s0; }
  });
}
function veThuyen({ world, cast }, st) {
  const W = st.thuyen, g = Math.sin(st.t * 2.4) * W.lac, e = world.props.batto, P = W.p, chu = cast.actors[W.ai.at(-1)[0]].wrap; e.enabled = true; if (e.parent !== chu) { e.reparent(chu); e.setLocalScale(1, 1, 1); } e.setPosition(P[0], P[1] + Math.abs(Math.sin(st.t * 2.4)) * 0.012, P[2]); e.setLocalEulerAngles(Math.sin(st.t * 1.7) * W.lac * 0.35, 0, g);
  for (const [id, s] of W.ai) { const a = cast.actors[id]; if (!a?.wrap.enabled || a.__hop) continue; const x = s * 0.118, y = 0.055, c = Math.cos(g * D2R), n = Math.sin(g * D2R), w = a.wrap.getPosition(); a.holder.setLocalScale(0.94, 1, 0.94); a.holder.setPosition(P[0] + x * c - y * n, P[1] + x * n + y * c, P[2] + 0.0); a.holder.setLocalRotation(qe(0, 0, g - s * 5).clone().mul(new pc.Quat().setFromEulerAngles(0, a.curYaw, 0))); void w; }
}

const luot = (tu, den, ms = 2600, bung = 1.6) => ['call', 'luot', tu, den, ms, bung];
const NHA1 = khung(B - 0.15, 1.16, -1.9, 5.7, 4.5), LO = khung(B - 3.0, 0.95, -2.2, 2.7, 8), RUNG = khung(A + 0.85, 0.92, -1.3, 3.2, 5), CUA7 = khung(B + 3.00, 0.86, -3.0, 2.7, 6), RO7 = khung(B + 2.80, 0.42, -3.0, 1.52, 13), COM8 = khung(C - 0.40, 0.92, -2.1, 1.75, 5), BUI8 = khung(B + 2.80, 0.44, -3.9, 1.95, 7);
const calls = {
  // lướt máy quay êm qua quãng dài (hơn 6 m), lùi ra một chút ở giữa đường
  luot(ctx, tu, den, ms = 2600, bung = 1.6) {
    const { world, run, now } = ctx, S = typeof window === 'undefined' ? null : window.__story, id = () => (S?.getSceneIdx ? `${S.getSceneIdx()}.${S.getBeatIdx()}` : ''), me = world.__luotMay = {}; if (now) { world.__luotM = null; run(['focus', den], true); return; } let i0 = null; const L = (a, b, k) => a + (b - a) * k, cu = world.__luotM; if (cu && S && cu.s === S.getSceneIdx() && S.getBeatIdx() - cu.b <= 1 && S.getBeatIdx() >= cu.b) { const xa = Math.abs(cu.target[0] - tu.target[0]); if (xa > 0.5) { ms = Math.max(ms, 900 + 420 * Math.abs(cu.target[0] - den.target[0])); bung = Math.max(bung, 0.5 * Math.min(4, Math.abs(cu.target[0] - den.target[0]))); } tu = { ...tu, target: [...cu.target], pitch: cu.pitch, dist: cu.dist }; }      // bé bấm nhanh, máy còn đang ở giữa đường: đi tiếp từ chỗ ấy, vòng ra trước bàn chứ không cắt ngang
    const m = { ...tu, target: [...tu.target], s: S?.getSceneIdx?.(), b: S?.getBeatIdx?.() }; world.__luotM = m;   // một khung duy nhất, đổi số dần: máy quay đi theo ngay
    run(['focus', m]); world.tween(ms, (k) => { if (world.__luotMay !== me) return; i0 ??= id(); if (id() !== i0) { world.__luotMay = null; return; } const f = muot(k); m.target = tu.target.map((v, i) => L(v, den.target[i], f)); m.pitch = L(tu.pitch, den.pitch, f); m.dist = L(tu.dist, den.dist, f) + Math.sin(Math.PI * f) * bung; });
  },
  // đặt lại mọi thứ của một cảnh. s: { ban, dau, bat, noi, tai, cua }
  canh(ctx, o = {}) {
    const { world, cast, run } = ctx, st = nao(ctx), P = world.props, now = true; st.tay = {}; st.hut = null; st.cam = null; st.thuyen = null; st.ngoc = {}; if (o.ban) { st.ha = null; st.ban = o.ban; }
    for (const id of ['deo', 'bedeo', V]) { const a = cast.actors[id]; if (a) { a.gian = null; a.__cao = null; if (a.__san) { a.heightFn = a.__san; a.__san = null; } } }
    for (const k of ['song', 'gu1', 'gu2', 'gu3', 'lum', 'mui1', 'mui2', 'mui3', 'nam1', 'nam2', 'nam3', 'nam4', 'nam5', 'nam6', 'muoi1', 'muoi2', 'muoi3', ...day(7, (i) => `hat${i + 1}`)]) if (P[k]) { P[k].__anim = null; P[k].enabled = false; if (P[k].parent !== world.root) { P[k].reparent(world.root); P[k].setLocalScale(1, 1, 1); } }
    if (o.ban && !o.rung) calls.cao({ ...ctx, now: true }, V); calls.tai(ctx, o.tai === undefined ? 3 : o.tai, true); const O = o.ban === 'c' || o.ban === 'khieng' ? C : B, hien = o.bat || []; for (const b of Object.keys(BAT)) { P[b].__anim = null; if (hien.includes(b)) { run(['put', b, NHA(b, O), [0, 0, 0], 0], now); P[b].enabled = true; P[b].setLocalScale(1, 1, 1); } else P[b].enabled = false; }
    calls.xep(ctx, o.dau || 'an'); P.la.enabled = o.dau === 'la'; calls.noi({ ...ctx, now: true }, o.noi || 'ban'); if (o.cua !== undefined) run(['turn', 'cua/canh', [0, o.cua, 0], 0], now); calls.toi(ctx, 1);
    for (const [k, hienra] of [['banhmat', o.tiec], ['dia', o.tiec]]) for (let i = 1; i <= (k === 'dia' ? 3 : 9); i++) { const e = P[k + i]; if (e) { e.__anim = null; e.enabled = Boolean(hienra); if (hienra) { e.reparent(world.root); e.setLocalScale(1, 1, 1); e.setPosition(...(k === 'dia' ? DIA(i) : BANH(i))); } } }
    if (P.rodau) P.rodau.enabled = Boolean(o.ro);
  },
  // đeo tai gấu: n = mấy bạn đã đeo; nẩy ra từng cái
  tai(ctx, n = 3, im_ = false) { Object.keys(TAI).forEach((id, i) => { const [k, y, co] = TAI[id], e = ctx.world.props[k]; if (i >= n) { e.enabled = false; return; } const moi = !e.enabled; if (!T.gan(ctx, k, id, 'head', [0, y, 0], [0, 0, 0], co)) return; if (im_ || ctx.now || !moi) return; calls.bat_(ctx, e, 420); tieng('bop'); ctx.run(['emit', 'star', { at: id, d: [0, 0.55 * ctx.cast.actors[id].spec.height, 0.1] }, { n: 5 }]); }); },
  tai1(ctx, i) { const id = Object.keys(TAI)[i], [k, y, co] = TAI[id], e = ctx.world.props[k]; if (e.enabled) return; if (!T.gan(ctx, k, id, 'head', [0, y, 0], [0, 0, 0], co) || ctx.now) return; calls.bat_(ctx, e, 460); tieng('bop'); },
  taivay(ctx, id, ms = 3000) { const e = ctx.world.props[TAI[id][0]]; if (!e || ctx.now) return; const me = e.__vay = {}; ctx.world.tween(ms, (k) => { if (e.__vay !== me) return; const t = k * ms / 1000; e.setLocalEulerAngles(0, 0, k >= 1 ? 0 : Math.sin(t * 9) * 11 * Math.max(0, Math.sin(t * 2.1))); }); },
  bat_(ctx, e, ms = 420) { const s = e.getLocalScale().x, me = e.__no = {}; ctx.world.tween(ms, (k) => { if (e.__no !== me) return; const v = k < 0.45 ? muot(k / 0.45) * 1.3 : 1 + 0.3 * Math.cos((k - 0.45) * 14) * (1 - k); e.setLocalScale(s * Math.max(0.02, v), s * Math.max(0.02, v), s * Math.max(0.02, v)); if (k >= 1) e.setLocalScale(s, s, s); }); },
  taytheo(ctx, id, k = 0) { const st = nao(ctx); if (k) st.tay[id] = k; else delete st.tay[id]; },
  // chỗ đứng cao thấp sau bàn (0 = xuống sàn, null = theo bục)
  cao(ctx, id, y = null, ms = 260) {
    const a = ctx.cast.actors[id]; if (!a) return; if (y === null) y = id === V ? BUC : null; if (!a.__san) a.__san = a.heightFn; if (y === null) { a.heightFn = a.__san; a.__san = null; return; } const g = a.__san, y0 = a.__cao ?? y, me = a.__caoT = {}, G = GHE[id];
    if (ctx.now || y0 === y) a.__cao = y; else ctx.world.tween(ms, (k) => { if (a.__caoT === me) a.__cao = y0 + (y - y0) * muot(k) + Math.sin(Math.PI * k) * 0.06; }); a.heightFn = (x, z) => { const s = g(x, z), d = Math.min(Math.hypot(x - B - G[0], z - G[1]), Math.hypot(x - C - G[0], z - G[1])); return d > 0.36 ? s : s + (a.__cao - s) * muot(kep((0.36 - d) / 0.24)); };
  },
  // ═ tiếng gầm: k = 1 Dẻo cỡ vừa, 2 Bé Dẻo bé xíu, 3 Vua to nhất rừng
  gam(ctx, id, k = 1) {
    const { world, cast, run, now } = ctx, st = nao(ctx), P = world.props, s = P.song, g = P[`gu${k}`], a = cast.actors[id]; for (const n of [1, 2, 3]) P[`gu${n}`].enabled = false; if (now) { s.enabled = false; return; } const o = [0, { ms: 1500, S: 1.0, n: 1, xa: 0.62, cao: 0.50 }, { ms: 1000, S: 0.28, n: 1, xa: 0.20, cao: 0.36 }, { ms: 2900, S: 2.4, n: 5, xa: 2.0, cao: 0.62 }][k], h = a.spec.height, me = s.__anim = {}; s.enabled = g.enabled = true; s.__touched = g.__touched = true; const y0 = world.heightFn(a.curX, a.curZ) + h * 0.80; st.tay[id] = k === 2 ? 0 : 'gam'; run(['pose', id, 'gasp']);
    run(['call', 'lac', id, k === 3 ? { deg: 5, hz: 14, ms: o.ms, tho: 0.05, s: [1.18, 1.16, 1.18] } : k === 1 ? { deg: 3, hz: 8, ms: o.ms, s: [1.06, 1.12, 1.06] } : { deg: 1, hz: 4, ms: o.ms }]); tieng(k === 3 ? 'tung' : k === 1 ? 'cac' : 'bop'); let n0 = 0;
    world.tween(o.ms, (q) => {
      if (s.__anim !== me) return; const t = q * o.n, i = Math.min(o.n - 1, Math.floor(t)), u = q >= 1 ? 1 : t - i, m = o.S * (0.30 + 0.70 * muot(u)); if (i > n0) { n0 = i; tieng('tung'); }
      s.setPosition(a.curX + h * 0.20 + o.xa * u, y0 + 0.02, a.curZ + 0.16); s.setLocalEulerAngles(0, 0, 0); s.setLocalScale(m, m * (1 + 0.10 * Math.sin(u * 20)), m); ['v1', 'v2', 'v3'].forEach((v, j) => { const z = s.findByName(v); if (z) z.enabled = u < 0.96 && u > j * 0.14; });
      const f = q < 0.16 ? muot(q / 0.16) * 1.25 : q > 0.86 ? (1 - q) / 0.14 : 1 + 0.06 * Math.sin(q * 60); g.setPosition(a.curX + (k === 3 ? 1.05 : k === 1 ? 0.42 : 0.30) + (k === 3 ? 0.30 * q : 0), y0 + o.cao + 0.05 * Math.sin(q * 30) * (k === 3 ? 1 : 0.2), a.curZ + 0.30); g.setLocalEulerAngles(0, 0, (k === 3 ? 7 : 5) + Math.sin(q * 70) * (k === 3 ? 3 : 0.8)); g.setLocalScale(Math.max(0.02, f), Math.max(0.02, f), Math.max(0.02, f));
      if (q >= 1) { s.enabled = g.enabled = false; st.tay[id] = 0; run(['pose', id, 'idle']); }
    });
  },
  giat(ctx, id, deg, ms = 2600) { const { cast, now } = ctx, a = cast.actors[id]; if (now || !a) return; const me = a.__lac = {}; ctx.world.tween(ms, (k) => { if (a.__lac !== me) return; const f = Math.min(1, k * 7, (1 - k) * 6), r = [0, 0, (deg + Math.sin(k * 90) * 3) * f], c = { s: [1 - 0.10 * f, 1 + 0.06 * f, 1], r, y: 0 }; a.__dang = { from: c, to: c, t0: -1e9, ms: 1 }; }); },
  // ═ hạt dẻ rơi trúng đầu ai đó rồi nảy ra đất; hạt cuối đậu lại trên đầu
  hatroi(ctx, id = 'deo') {
    const { world, cast, run, now } = ctx, a = cast.actors[id], X = a.curX, Z = a.curZ, H = a.spec.height, D = [[-0.42, 0.34], [0.46, 0.30], [-0.30, 0.62], [0.30, 0.66], [0.62, -0.10], [-0.10, 0.56]];
    for (let i = 0; i < 7; i++) {
      const e = world.props[`hat${i + 1}`], cuoi = i === 6, ra = () => (cuoi ? T.gan(ctx, `hat${i + 1}`, id, 'head', [0.0, 0.272, 0.0], [0, 0, 8], 1.5) : null); if (now) { e.enabled = true; e.setLocalScale(1.45, 1.45, 1.45); if (!cuoi) { e.setPosition(X + D[i][0], 0.07, Z + D[i][1]); e.setLocalEulerAngles(70, i * 60, 0); } ra(); continue; }
      const me = e.__anim = {}, tre = i * 0.34 + (cuoi ? 0.5 : 0), x0 = X + [0.05, -0.04, 0.02, -0.06, 0.05, 0, 0][i], y0 = 2.55; let da = 0; e.enabled = false; world.tween((tre + 1.15) * 1000, (k) => {
        if (e.__anim !== me) return; const t = k * (tre + 1.15) - tre; if (t < 0) return; e.enabled = true; e.__touched = true; e.setLocalScale(1.45, 1.45, 1.45); const yd = H + 0.045, T1 = 0.42; if (t < T1) { const u = t / T1; e.setPosition(x0, y0 + (yd - y0) * u * u, Z + 0.02); e.setLocalEulerAngles(u * 300, 0, 40); return; }
        if (!da) { da = 1; tieng('cac'); const c = { s: [1.13, 0.84, 1.13], r: [0, 0, 0], y: 0 }; a.__lac = null; a.__dang = { from: c, to: { s: [1, 1, 1], r: [0, 0, 0], y: 0 }, t0: performance.now(), ms: 260 }; run(['emit', 'star', [x0, H + 0.08, Z + 0.1], { n: 3 }]); if (cuoi) { ra(); calls.bat_(ctx, e, 500); e.__anim = null; return; } }
        const u = kep((t - T1) / 0.62), g = [X + D[i][0], 0.07, Z + D[i][1]]; const v = u < 0.72 ? u / 0.72 : 1; e.setPosition(x0 + (g[0] - x0) * u, yd + (g[1] - yd) * v * v + Math.sin(Math.PI * v) * 0.26 + (u > 0.72 ? Math.sin(Math.PI * (u - 0.72) / 0.28) * 0.05 : 0), Z + (g[2] - Z) * u); e.setLocalEulerAngles(300 + u * 500, i * 60, 40);
      });
    }
  },
  // ═ dâu. xep: đặt ngay vào thế 'la' | 'ba' | 'sau' | 'chin' | 'an'
  xep(ctx, ten = 'an') {
    const { world, run } = ctx, st = nao(ctx); st.hut = null; st.dauT = ten; for (let k = 1; k <= 6; k++) world.props[`nam${k}`].enabled = false; for (let k = 1; k <= 3; k++) world.props[`muoi${k}`].enabled = false; if (ten === 'la') world.props.la.enabled = true;
    for (let i = 0; i < N; i++) { const e = world.props[DAU[i]]; e.__anim = null; if (ten === 'an') { e.enabled = false; continue; } if (ten === 'la') { const c = cum(Math.floor(i / 3)), d = trongCum(i % 3); e.reparent(world.root); e.setLocalScale(1, 1, 1); e.setPosition(c[0] + d[0], c[1], c[2] + d[2]); e.setLocalEulerAngles(0, 0, 0); e.enabled = true; e.__touched = true; continue; } const [b, n, j] = the(ten, i); run(['attach', DAU[i], b, o_(b, n, j), [0, (i * 53) % 360, 0]], true); }
  },
  // Bé Dẻo tung dâu: mười tám quả nảy tưng tưng xuống khay lá
  tungdau(ctx) {
    const { world, cast, now } = ctx; calls.xep(ctx, 'la'); if (now) return; const a = cast.actors.bedeo, p0 = [a.curX - 0.1, 0.82, a.curZ + 0.30];
    for (let i = 0; i < N; i++) { const e = world.props[DAU[i]], g = e.getPosition().clone(), me = e.__anim = {}, tre = 0.25 + i * 0.13; e.enabled = false; world.tween((tre + 1.0) * 1000, (k) => { if (e.__anim !== me) return; const t = k * (tre + 1.0) - tre; if (t < 0) return; e.enabled = true; const u = kep(t / 0.55), v = kep((t - 0.55) / 0.3), z = 0.22; e.setPosition(p0[0] + (g.x - p0[0]) * u, p0[1] + (g.y - p0[1]) * u * u + Math.sin(Math.PI * u) * 0.45 + Math.sin(Math.PI * v) * z * 0.5, p0[2] + (g.z - p0[2]) * u); e.setLocalEulerAngles(-500 * u, 0, 0); if (u >= 1 && !e.__k) { e.__k = 1; tieng('bop'); } if (k >= 1) { e.setPosition(g); e.setLocalEulerAngles(0, 0, 0); e.__k = 0; } }); }
  },
  // lượt 1: sáu chùm ba quả, rắc vào ba bát, bát nào cũng chỉ chứa hai chùm
  luot1(ctx) { const st = nao(ctx), { world } = ctx; calls.xep(ctx, 'la'); for (let i = 0; i < N; i++) world.props[DAU[i]].enabled = false; const K = day(6, (k) => `nam${k + 1}`); K.forEach((k, i) => { const e = world.props[k]; e.reparent(world.root); e.enabled = true; e.__touched = true; e.__anim = null; e.setLocalScale(1, 1, 1); e.setPosition(...cum(i)); e.setLocalEulerAngles(0, 0, 0); }); st.dem = {}; hut(ctx, st, K, CU.map((b) => ({ b, cap: 2, p: [NHA(b)[0], TY + BAT[b][2] + 0.05, NHA(b)[2]] })), day(6, cum)); },
  // lượt 2: ba cái muôi đã múc sẵn ba quả ở ba bát cũ, kéo sang ba bát mới
  luot2(ctx) {
    const st = nao(ctx), { world, run } = ctx; calls.xep(ctx, 'ba'); st.dauT = 'muc'; const K = ['muoi1', 'muoi2', 'muoi3'], nha = CU.map((b, m) => [NHA(b)[0] + [0, 0, 0][m], TY + BAT[b][2] + 0.115, NHA(b)[2] + 0.05]);
    K.forEach((k, m) => { const e = world.props[k]; e.reparent(world.root); e.enabled = true; e.__touched = true; e.__anim = null; e.setLocalScale(1, 1, 1); e.setPosition(...nha[m]); e.setLocalEulerAngles(0, 0, 0); for (let t = 0; t < 3; t++) { const i = (m * 2 + 1) * 3 + t, d = trongCum(t); run(['attach', DAU[i], k, [d[0] * 0.86, 0.004, d[2] * 0.86], [0, 0, 0]], true); const c = m * 2 * 3 + t; if (ctx.now) run(['attach', DAU[c], CU[m], o_(CU[m], 3, t), [0, (c * 53) % 360, 0]], true); else nem(ctx, c, CU[m], 3, t, { ms: 420, cao: 0.03, tre: 200, keu: '' }); } });
    hut(ctx, st, K, MOI.map((b) => ({ b, cap: 1, p: [NHA(b)[0], TY + BAT[b][2] + 0.13, NHA(b)[2] + 0.02] })), nha);
  },
  // lượt 3: bát không của nhà gấu; đẩy tới cạnh hai bát nào thì hai bát ấy mỗi bát nhảy sang một quả
  luot3(ctx) { const st = nao(ctx), { world, run } = ctx; calls.xep(ctx, 'sau'); GAU.forEach((b) => { run(['put', b, NHA(b), [0, 0, 0], 0], true); world.props[b].enabled = true; }); hut(ctx, st, GAU, SAN3.map((p, j) => ({ j, cap: 1, p })), GAU.map((b) => NHA(b))); },
  cam_(ctx, key) { nao(ctx).cam = key; },
  tha(ctx, key) {
    const st = nao(ctx), H = st.hut, { world, now, later, run } = ctx; if (!H || now) return; const j = H.asg[key]; H.xong[key] = j; const c = H.cho[j], e = world.props[key];
    if (key.startsWith('nam')) { const k = Number(key.slice(3)) - 1, u = (st.dem[c.b] = (st.dem[c.b] || 0) + 1) - 1, p = e.getPosition(); e.enabled = false; for (let t = 0; t < 3; t++) { const d = trongCum(t); nem(ctx, k * 3 + t, c.b, 6, u * 3 + t, { ms: 380, cao: 0.20, tre: t * 90 + 1, tu: [p.x + d[0], p.y + 0.03, p.z + d[2]] }); } later(400, () => run(['emit', 'drops', { at: c.b, d: [0, BAT[c.b][2] + 0.04, 0] }, { n: 4, area: [0.06, 0.01, 0.05] }])); }
    else if (key.startsWith('muoi')) { const m = Number(key.slice(4)) - 1, me = e.__anim = {}, r0 = e.getPosition().clone(); world.tween(900, (q) => { if (e.__anim !== me) return; const f = muot(kep(q / 0.35)); e.setLocalEulerAngles(0, 0, 58 * f); e.setPosition(r0.x + 0.05 * f, r0.y + 0.04 * f, r0.z); if (q > 0.72) { const s = Math.max(0.02, 1 - (q - 0.72) / 0.28); e.setLocalScale(s, s, s); } if (q >= 1) e.enabled = false; }); for (let t = 0; t < 3; t++) later(180 + t * 170, () => nem(ctx, (m * 2 + 1) * 3 + t, c.b, 3, t, { ms: 420, cao: 0.16 })); }
    else { const cap = GOP[c.j], ks = [0, 1, 2, 3, 4, 5].filter((q) => CAP3[q] === c.j); ks.forEach((k, s) => { const i = k * 3 + 2, [b] = the('sau', i); nem(ctx, i, key, 2, s, { ms: 520, cao: 0.42, tre: 80 + s * 330 }); for (let t = 0; t < 2; t++) nem(ctx, k * 3 + t, b, 2, t, { ms: 320, cao: 0.02, tre: 400 + s * 330, keu: '' }); }); void cap; later(1000, () => run(['put', key, NHA(key), [0, 0, 0], 460, 0.22])); }
  },
  // hiện mấy cái bát mới, nảy lạch cạch xuống bàn
  batmoi(ctx, L, O = B) { const { world, run, now } = ctx; L.forEach((b, i) => { const e = world.props[b], g = NHA(b, O); if (now) { run(['put', b, g, [0, 0, 0], 0], true); e.enabled = true; return; } e.enabled = false; ctx.later(250 + i * 260, () => { run(['put', b, [g[0], g[1] + 0.75, g[2] - 0.25], [0, 0, 0], 0]); e.enabled = true; run(['put', b, g, [0, 0, 0], 420, 0.05]); ctx.later(420, () => { tieng('cac'); calls.bat_(ctx, e, 300); }); }); }); },
  // Vua đổi bát: bát to trượt về mình, bát bé nhảy sang chỗ Dẻo
  doibat(ctx, xong = 1) { const { world, run, now } = ctx, a = [B + 0.84, TY, -1.16], b = [B + 1.32, TY, -1.20]; if (!xong) { run(['put', 'batto', b, [0, 0, 0], 0], true); run(['put', 'batbe', a, [0, 0, 0], 0], true); return; } if (now) { run(['put', 'batto', NHA('batto'), [0, 0, 0], 0], true); run(['put', 'batbe', NHA('batbe'), [0, 0, 0], 0], true); return; } run(['put', 'batbe', NHA('batbe'), [0, 0, 0], 900, 0.62]); run(['put', 'batto', NHA('batto'), [0, 0, 0], 800, 0.03]); ctx.later(900, () => tieng('cac')); void world; },
  // ═ quả dâu nhấc từ bát to lên trước miệng Vua rồi lắc lư; 0 = rơi tõm lại bát
  nhacdau(ctx, on = 1) { const { world, cast, now } = ctx, i = 6, e = world.props[DAU[i]], [b, n, j] = the('ba', i); if (!on || now) { if (now) { ctx.run(['attach', DAU[i], b, o_(b, n, j), [0, 0, 0]], true); } else nem(ctx, i, b, n, j, { ms: 320, cao: 0.05, keu: 'tung' }); return; } const me = e.__anim = {}, p = e.getPosition().clone(); e.reparent(world.root); e.setLocalScale(1, 1, 1); world.tween(9000, (k) => { if (e.__anim !== me) return; const t = k * 9, u = muot(kep(t / 1.5)), h = cast.actors[V].bones.head.e.getPosition(), g = [h.x + 0.01, h.y + 0.10 + 0.012 * Math.sin(t * 6), h.z + 0.20]; e.setPosition(p.x + (g[0] - p.x) * u, p.y + (g[1] - p.y) * u, p.z + (g[2] - p.z) * u); e.setLocalEulerAngles(160 * u, 0, Math.sin(t * 6) * 14); }); },
  // ═ chuông cửa kêu n tiếng; cả nhà giật nảy
  reng(ctx, n = 1) { const { world, run, now, cast } = ctx, q = world.P.node('chuong/qua'); if (now || !q) return; const ms = 700 * n + 900, me = q.__reng = {}; let d = -1; world.tween(ms, (k) => { if (q.__reng !== me) return; const t = k * ms / 1000, f = t < 0.7 * n ? 1 : Math.max(0, 1 - (t - 0.7 * n) / 0.9), i = Math.floor(t / 0.7); if (i > d && i < n) { d = i; tieng('keng'); run(['emit', 'notes', { at: 'chuong', d: [0.16, 0, 0.12] }, { n: 4 }]); } q.setLocalEulerAngles(0, 0, Math.sin(t * 18) * 34 * f); }); void cast; },
  // ═ cái nồi. 'ban' nằm trên bàn · 'chup' úp sụp xuống đầu Vua · 'run' úp và run cầm cập · 'mu' đẩy lên trán như cái mũ · 'roi' tuột khỏi đầu, rơi loảng xoảng · 'dat' nằm đất
  noi(ctx, kieu = 'ban', o = {}) {
    const { world, cast, now, run } = ctx, st = nao(ctx), e = world.props.noi, a = cast.actors[V], tai = world.props.tai3, me = e.__anim = {}; st.noi = kieu; e.enabled = kieu !== 'an'; e.__touched = true; if (kieu === 'an') return;
    const O = st.ban === 'b' ? B : C, DAT = o.dat || [O + 1.05, 0.018, -0.46], len = (y, r, z = 0) => T.gan(ctx, 'noi', V, 'head', [0, y, z], r, 0.94); e.__anim = me;
    if (kieu === 'ban') { run(['put', 'noi', [B - 0.22, TY, -1.57], [0, 20, 0], 0], true); return; } if (kieu === 'dat') { run(['put', 'noi', DAT, [0, 30, 0], 0], true); tai.enabled = true; return; }
    if (kieu === 'mu') { tai.enabled = false; if (now) { len(0.425, [150, 0, 8], -0.075); return; } len(0.285, [180, 0, 0]); world.tween(420, (k) => { if (e.__anim !== me) return; const f = muot(k), s = 1 / a.normScale; e.setLocalPosition(0, (0.285 + 0.140 * f) * s, -0.075 * f * s); e.setLocalEulerAngles(180 - 30 * f, 0, 8 * f); }); return; }
    const run_ = () => { world.tween(6e4, (k) => { if (e.__anim !== me) return; const t = k * 60, s = 1 / a.normScale, w = a.speaking ? Math.max(0, Math.sin(t * 13)) * 0.020 : 0; e.setLocalEulerAngles(180 + Math.sin(t * 43) * 1.6, Math.sin(t * 5) * 7, Math.sin(t * 37) * 2.4); e.setLocalPosition(Math.sin(t * 51) * 0.003 * s, (0.285 + w) * s, 0); }); };
    if (kieu === 'run' || (kieu === 'chup' && now)) { len(0.285, [180, 0, 0]); tai.enabled = false; if (!now) run_(); else run_(); return; }
    if (kieu === 'chup') {
      const h0 = a.bones.head.e.getPosition(), p0 = e.getPosition().clone(); if (e.parent !== world.root) { e.reparent(world.root); e.setLocalScale(1, 1, 1); } e.setPosition(p0); const gan0 = Math.hypot(p0.x - h0.x, p0.y - h0.y, p0.z - h0.z) < 0.6; let da = 0;
      world.tween(520, (k) => { if (e.__anim !== me) return; const h = a.bones.head.e.getPosition(), top = [h.x, h.y + 0.80, h.z], u = kep(k / 0.55), v = kep((k - 0.55) / 0.30), f = muot(u), y1 = h.y + 0.285; if (k < 0.85) { e.setPosition(p0.x + (top[0] - p0.x) * f, (p0.y + (top[1] - p0.y) * f + (gan0 ? 0 : Math.sin(Math.PI * u) * 0.15)) * (1 - v) + (v ? (top[1] + (y1 - top[1]) * v * v) * v + 0 : 0) + (v ? (top[1]) * 0 : 0), p0.z + (top[2] - p0.z) * f); if (v) e.setPosition(top[0], top[1] + (y1 - top[1]) * v * v, top[2]); e.setLocalEulerAngles(180 * f, 0, 0); return; }
        if (!da) { da = 1; tai.enabled = false; len(0.285, [180, 0, 0]); e.__anim = me; tieng('cac'); tieng('tung'); run(['emit', 'star', { at: V, d: [0, 0.55, 0.16] }, { n: 7 }]); const c = { s: [1.30, 0.62, 1.30], r: [0, 0, 0], y: 0 }; a.__lac = null; a.__dang = { from: c, to: { s: [1, 1, 1], r: [0, 0, 0], y: 0 }, t0: performance.now(), ms: 420 }; } if (k >= 1) run_(); });
      return;
    }
    if (kieu === 'roi') {
      if (now) { calls.noi(ctx, 'dat'); return; } const p = e.getPosition().clone(); e.reparent(world.root); e.setLocalScale(1, 1, 1); let d = 0; const Q0 = [p.x, p.y, p.z], TG = [0.62, 1.02, 1.34, 1.58, 1.76], H = [0.30, 0.17, 0.09, 0.045]; tai.enabled = true;
      world.tween(3000, (k) => { if (e.__anim !== me) return; const t = k * 3; if (t < TG[0]) { const u = t / TG[0]; e.setPosition(Q0[0] + (DAT[0] + 0.16 - Q0[0]) * u, Q0[1] + (DAT[1] + 0.10 - Q0[1]) * u * u + Math.sin(Math.PI * u) * 0.22, Q0[2] + (DAT[2] - Q0[2]) * u); e.setLocalEulerAngles(180 + 250 * u, 0, 40 * u); return; }
        for (let i = 0; i < 4; i++) if (t >= TG[i] && t < TG[i + 1]) { if (d <= i) { d = i + 1; tieng(i % 2 ? 'cac' : 'keng'); run(['emit', 'star', [DAT[0], 0.12, DAT[2] + 0.12], { n: 6 - i }]); } const u = (t - TG[i]) / (TG[i + 1] - TG[i]); e.setPosition(DAT[0] + 0.16 * (1 - (i + u) / 4), DAT[1] + 0.09 * (1 - (i + u) / 4) + Math.sin(Math.PI * u) * H[i], DAT[2]); e.setLocalEulerAngles(430 + (i + u) * -17.5 + 0, 0, 40 - 10 * (i + u)); return; }
        const q = kep((t - TG[4]) / 1.2), w = (1 - q) ** 1.5 * 13, z = t * (18 + 16 * q); e.setPosition(DAT[0], DAT[1] + w * 0.0022, DAT[2]); e.setLocalEulerAngles(Math.sin(z) * w, 30, Math.cos(z) * w); if (Math.floor(t * 7) > d + 8 && q < 0.8) { d = Math.floor(t * 7) - 8; tieng('keng'); } });
    }
  },
  // ═ ba chú gấu tối om như ba cái bóng, chỉ có mũi ướt lấp lánh; k 0..1 = sáng
  toi(ctx, k = 1, ms = 0) {
    const { world, cast, now } = ctx, st = nao(ctx), ids = ['gaubo', 'gaume', 'gaube'], me = st.toiT = {}, k0 = st.toik ?? 1; const mi_ = (id) => { const a = cast.actors[id]; if (!a) return []; return (a.__mi ||= a.holder.findComponents('render').flatMap((r) => r.meshInstances.map((mi) => { const m = mi.material = mi.material.clone(); return { m, d: m.diffuse.clone(), e: m.emissive.clone() }; }))); };
    const dat = (v) => { st.toik = v; for (const id of ids) for (const { m, d, e } of mi_(id)) { const g = 0.24 + 0.76 * v; m.diffuseTint = true; m.emissiveTint = true; m.diffuse.set(d.r * g * (v < 1 ? 0.8 + 0.2 * v : 1), d.g * g * (v < 1 ? 0.8 + 0.2 * v : 1), d.b * g); m.emissive.set(e.r * g, e.g * g, e.b * g); m.update(); } };
    ids.forEach((id, i) => { const key = `mui${i + 1}`, a = cast.actors[id], h = a.spec.height; if (k < 1 && k <= 0.3) T.gan(ctx, key, id, 'head', MUI[id].slice(0, 3), [0, 0, 0], MUI[id][3]); else world.props[key].enabled = false; void h; }); if (now || !ms) { dat(k); return; } world.tween(ms, (q) => { if (st.toiT === me) dat(k0 + (k - k0) * muot(q)); });
  },
  // Dẻo túm lông bụng gấu bố, kéo dài ra rồi buông: tưng!
  tumlong(ctx) {
    const { world, cast, run, now } = ctx, e = world.props.lum, st = nao(ctx); if (now) { e.enabled = false; st.tay.deo = 0; return; } const a = cast.actors.deo, b = cast.actors.gaubo, me = e.__anim = {}; e.enabled = true; e.__touched = true; e.reparent(world.root); let da = 0; st.tay.deo = 'keo'; run(['gian', 'deo', { tay: 2.1 }]);
    world.tween(5200, (k) => { if (e.__anim !== me) return; const t = k * 5.2, h = b.bones.spine.e.getPosition(), H = b.spec.height, p = [h.x - 0.205 * H, h.y + 0.27 * H, h.z + 0.165 * H], dx = a.curX + 0.12 - p[0], dz = a.curZ - p[2], L = Math.hypot(dx, dz) || 1, yaw = Math.atan2(dx, dz) / D2R, s = t < 0.5 ? 0.6 : t < 2.5 ? 0.8 + 2.4 * muot((t - 0.5) / 2.0) + 0.06 * Math.sin(t * 30) : t < 2.62 ? 3.2 * (1 - (t - 2.5) / 0.12) + 0.5 : 0.7 + 0.5 * Math.cos((t - 2.62) * 26) * Math.exp(-(t - 2.62) * 3.2); void L; e.setPosition(...p); e.setLocalEulerAngles(0, yaw, 0); e.setLocalScale(2.0, 2.0, Math.max(0.05, s * 1.1));
      if (t > 2.5 && !da) { da = 1; tieng('tung'); st.tay.deo = 0; run(['gian', 'deo']); run(['pose', 'deo', 'cheer', 'gaubo', true]); run(['call', 'lac', 'gaubo', { deg: 5, hz: 5, ms: 1500, tho: 0.10 }]); run(['pose', 'gaubo', 'gasp', 'deo']); run(['emit', 'star', { at: 'gaubo', d: [-0.2, 0.7, 0.35] }, { n: 6 }]); } if (k >= 1) e.enabled = false; });
  },
  // hai quả dâu lăn một vòng trong bát to rồi cụng nhau
  cung(ctx) { const { world, now, run } = ctx; calls.xep(ctx, 'chin'); if (now) return; const L = day(N, (i) => i).filter((i) => the('chin', i)[0] === 'batto'), y = BAT.batto[2], R = 0.150; const E = L.map((i) => world.props[DAU[i]]), me = {}; E.forEach((e) => { e.__anim = me; }); let da = 0; world.tween(5200, (k) => { const t = k * 5.2; E.forEach((e, s) => { if (e.__anim !== me) return; const u = kep((t - 0.4) / 2.9), g = s ? 1 : -1, th = (s ? 90 : -90) + 360 * muot(u) * 1.0 * (1) + 0, a = u < 1 ? (90 * g + (s ? 1 : 1) * 360 * muot(u)) * D2R : 90 * g * D2R; void th; let r = R; if (t > 3.3) { const v = kep((t - 3.3) / 0.35); r = R + (0.042 - R) * v * v; if (v >= 1) { if (!da) { da = 1; tieng('cac'); tieng('bop'); run(['emit', 'star', { at: 'batto', d: [0, y + 0.10, 0] }, { n: 12, area: [0.05, 0.02, 0.03] }]); } const w = t - 3.65; r = 0.042 + 0.055 * Math.abs(Math.sin(w * 7)) * Math.exp(-w * 2.2); } } e.setLocalPosition(r * Math.sin(a), y, r * Math.cos(a)); e.setLocalEulerAngles(0, a / D2R, (t < 3.3 && u > 0 ? -1 : 0) * t * 420); }); }); },
  // ═ khiêng bàn, bày tiệc
  khieng(ctx, on = 1) { const st = nao(ctx); if (on && !ctx.now) { st.ban = 'khieng'; st.nhac = st.t; st.tay.gaubo = 'nang'; return; } if (st.ban === 'khieng' && !ctx.now) st.ha = { t: st.t, p: st.banP || [C - 3, 1.1, -1.3] }; st.ban = 'c'; st.tay.gaubo = 0; },
  bay_(ctx, loai, tu, on = 1) { const { world, now, cast } = ctx, n = loai === 'dia' ? 3 : 9, F = loai === 'dia' ? DIA : BANH; for (let i = 1; i <= n; i++) { const e = world.props[loai + i], g = F(i), me = e.__anim = {}; e.reparent(world.root); e.setLocalScale(1, 1, 1); e.setLocalEulerAngles(0, loai === 'dia' ? 0 : i * 40, 0); e.setPosition(...g); e.enabled = Boolean(on) && now; e.__touched = true; if (!on || now) continue; const p = cast.actors[tu] ? [cast.actors[tu].curX + 0.1, 0.95, cast.actors[tu].curZ + 0.35] : tu, tre = 0.3 + i * (loai === 'dia' ? 0.5 : 0.24); let da = 0; world.tween((tre + 0.75) * 1000, (k) => { if (e.__anim !== me) return; const t = k * (tre + 0.75) - tre; if (t < 0) return; e.enabled = true; const u = kep(t / 0.6), w = kep((t - 0.6) / 0.15); e.setPosition(p[0] + (g[0] - p[0]) * u, p[1] + (g[1] - p[1]) * u + Math.sin(Math.PI * u) * 0.55 + Math.sin(Math.PI * w) * 0.03, p[2] + (g[2] - p[2]) * u); if (u >= 1 && !da) { da = 1; tieng('bop'); } }); } },
  // Vua và gấu bé ngồi chung cái bát to, lắc lư như thuyền
  thuyen(ctx, on = 1, lac = 8) {
    const { world, cast, run, now } = ctx, st = nao(ctx), P = THUYEN; if (!on) { st.thuyen = null; for (const id of [V, 'gaube']) { const a = cast.actors[id]; a.holder.setLocalScale(1, 1, 1); a.holder.setLocalPosition(0, 0, 0); a.holder.setLocalEulerAngles(0, 0, 0); a.ignoreCollisions = false; if (a.shadow) a.shadow.enabled = true; } world.props.muoi1.enabled = false; st.tay[V] = 0; run(['put', 'batto', P, [0, 0, 0], 0], true); return; }
    const W = { p: P, lac: 0, ai: [[V, -1], ['gaube', 1]] }, cheo = () => { W.lac = lac; T.gan(ctx, 'muoi1', V, 'armB', [-0.03, -0.20, 0.03], [20, 200, 150], 1.0); st.tay[V] = 'cheo'; };
    run(['put', 'batto', P, [0, 0, 0], 0], true); for (const [id, s] of W.ai) { const xz = [P[0] + s * 0.245, P[2]]; if (now) { cast.setActorImmediate(id, { x: xz[0], z: xz[1], yaw: 0, pose: 'idle', ignoreCollisions: true }); } else run(['call', 'nhay', id, xz, [P[0] + s * 0.1, 3], id === V ? 620 : 760, 0.62, [['emit', 'star', { at: 'batto', d: [0, 0.35, 0.2] }, { n: 5 }]]]); } st.thuyen = W; calls.gancho(ctx); if (now) cheo(); else ctx.later(950, () => { if (st.thuyen === W) { cheo(); tieng('tung'); } });
  },
  batto_(ctx, p, ms = 0, cao = 0.4) { ctx.run(['put', 'batto', p, [0, 0, 0], ctx.now ? 0 : ms, cao], ctx.now); },
  // đi qua mấy chặng cho sẵn
  di(ctx, id, L, face, sp = 1.7, pose = 'idle') { const { cast, now } = ctx, z = L[L.length - 1]; if (now) { const f = Array.isArray(face) ? face : null; cast.setActorImmediate(id, { x: z[0], z: z[1], yaw: f ? Math.atan2(f[0] - z[0], f[1] - z[1]) / D2R : 0, pose }); return; } const buoc = (i) => { const c = i === L.length - 1; cast.walkTo(id, L[i][0], L[i][1], c ? { speed: sp, facePos: face, poseOnArrive: pose } : { speed: sp, poseOnArrive: 'idle', onArrive: () => buoc(i + 1) }); }; buoc(0); },
};
const MUI = { gaubo: [0, 0.262, 0.420, 0.070], gaume: [0, 0.245, 0.390, 0.062], gaube: [0, 0.15, 0.19, 0.036] };
const THUYEN = [C + 0.20, 0.010, -0.30], NOIDAT = [C - 0.55, 0.02, -0.52];
const BX = [-2.22, -1.62, -1.05, -0.50, 0.06, 0.60, 1.10, 1.34, -2.30], BZ = [-1.42, -1.46, -1.46, -1.46, -1.46, -1.46, -1.42, -1.04, -1.04];
const BANH = (i) => [C + BX[i - 1], TY, BZ[i - 1]], DIA = (i) => [C - 1.55 + (i - 1) * 1.05, TY, -1.06];
const CUOI_NHA = ['deo', 'bedeo', V, 'ba', 'com', 'khoai'], camB = khung(B - 0.15, 0.92, -1.6, 4.7, 9);
const GAUROI = { gaubo: { x: B + 3.08, z: -4.02, yaw: 0 }, gaume: { x: B + 2.60, z: -3.55, yaw: 6 }, gaube: { x: B + 3.52, z: -3.50, yaw: -6 } }, KHACH = { ba: { x: B + 3.08, z: -3.98, yaw: 0 }, com: { x: B + 2.68, z: -3.46, yaw: 5 }, khoai: { x: B + 3.46, z: -3.46, yaw: -8 } };
const TR = (id, O = B) => [O + GHE[id][0], 0.1];      // nhìn về phía một bạn cùng hàng mà mặt vẫn quay ra bé
const mo = (o = 110) => ['turn', 'cua/canh', [0, o, 0], 0];
const cuaVuot = (hint, onDone) => ({ type: 'swipe', hint, at: [B + 3.02, 0.98, -2.98], size: 210, need: 640, focus: khung(B + 2.35, 1.22, -2.6, 4.5, 4), settleMs: 500, drive: [['turn', 'cua/canh', [0, 110, 0], [0, 0, 0]]], onDone });

export const CHAPTER_SCRIPT = {
  n: 15, id: 'cuuchia-ch15', v: 1, away: ['sao'], icon: '🐻', calls,
  cast: ['ba', 'khoai', ['gaubo', 'Gấu bố', 1.40], ['gaume', 'Gấu mẹ', 1.24], ['gaube', 'Gấu bé', 0.58]],
  props: {
    vuongmien: { at: [A + 1, 0.9, -1], hidden: true, first: true, off: ['to', 'gap'] }, vo: { zone: 'a', at: [A - 0.95, 0.428, -1.48] }, soi: { zone: 'a', at: [A + 1.60, 0, -2.35] },
    ...Object.fromEntries(day(7, (i) => [`hat${i + 1}`, { model: 'hatde', at: [A + 1, 2, -2], hidden: true }])),
    tai1: { model: 'taigau', at: [A, 1, -1], hidden: true, first: true }, tai2: { model: 'taigau', at: [A, 1, -1], hidden: true, first: true }, tai3: { model: 'taigau', at: [A, 1, -1], hidden: true, first: true },
    song: { at: [A, 1, -1], hidden: true, first: true }, gu1: { at: [A, 1, -1], hidden: true, first: true }, gu2: { at: [A, 1, -1], hidden: true, first: true }, gu3: { at: [A, 1, -1], hidden: true, first: true },
    ban: { at: [B + TX, 0.012, TZ], first: true }, cua: { zone: 'b', at: CUA }, chuong: { zone: 'b', at: [B + 1.86, 1.62, -3.02] }, noi: { at: [B - 0.22, TY, -1.57] }, la: { at: LA, scale: 1.72, hidden: true },
    ...Object.fromEntries(Object.keys(BAT).map((b) => [b, { at: NHA(b), hidden: !CU.includes(b) }])), ...Object.fromEntries(DAU.map((k) => [k, { model: 'dau', at: LA, hidden: true }])),
    ...Object.fromEntries(day(6, (i) => [`nam${i + 1}`, { model: 'nam', at: cum(i), hidden: true }])), ...Object.fromEntries(day(3, (i) => [`muoi${i + 1}`, { model: 'muoi', at: [B, 0.8, -1], hidden: true }])),
    ...Object.fromEntries(day(3, (i) => [`mui${i + 1}`, { model: 'mui', at: [B + 3, 1, -4], hidden: true }])), lum: { at: [B + 3, 1, -2], hidden: true },
    ...Object.fromEntries(day(9, (i) => [`banhmat${i + 1}`, { model: 'banhmat', at: BANH(i + 1), hidden: true }])), ...Object.fromEntries(day(3, (i) => [`dia${i + 1}`, { model: 'diaca', at: DIA(i + 1), hidden: true }])),
    rodau: { at: [B + DX - 0.30, 0.04, -3.02], hidden: true }, mat1: { model: 'matdu', scale: 2.0, at: [B + 2.72, 0.37, -4.70], hidden: true },
  },
  dress: [],
  scenes: [
    // ═════ Trang 1 · rừng sồi
    { zone: 'a', light: 'morning', title: 'Ba tiếng gầm',
      camera: { target: [A - 0.35, 1.42, -1.5], yaw: 0, pitch: 3, dist: 6.0, fov: 41 }, close: { target: [A + 0.45, 0.72, -1.3], yaw: 0, pitch: 6, dist: 3.6, fov: 41 },
      startActors: {},
      setup: [['call', 'canh', { ban: 'b', bat: CU, dau: 'an', noi: 'ban', tai: 0, rung: 1 }], ['emit', 'steam', [B - 3.55, 0.98, -2.45], { loop: true, rate: 5, area: [0.12, 0.02, 0.08] }]],
      cham: [],
      beats: [
        { goc: 't1.l1', do: [['emit', 'leaves', [A + 0.5, 2.6, -1.4], { ms: 9000, rate: 2, area: [2.2, 0.2, 0.6] }], ...sau(1500, ['focus', khung(A - 0.70, 0.85, -1.5, 3.4, 9)]), ...sau(2600, ['rung', 'vo', 1700])] },
        { goc: 't1.l2', focus: khung(A - 0.35, 0.62, -1.15, 2.35, 8), do: [['bat', V, 'vo', [A - 0.25, -1.00], [A - 0.2, 3]], ['call', 'doi', 'vuongmien', V], ...sau(1100, noi(V, [A - 0.2, 3], 'cheer')), ...sau(2700, noi(V, [A - 0.1, 3], 'holdShow')), ['emit', 'star', 'vo', { n: 8 }]] },
        { goc: 't1.l3', focus: khung(A + 0.50, 0.72, -1.2, 3.1, 7), do: [['enter', V, [A - 0.25, -1.00], [A - 0.1, 3]], ['bat', 'bedeo', 'vo', [A + 0.50, -1.25], [A + 0.5, 3]], ...sau(420, ['bat', 'deo', 'vo', [A + 1.25, -1.30], [A + 1.1, 3]]), ...sau(2700, ['hide', 'vuongmien'], ['call', 'tai1', 2]), ...sau(3350, ['call', 'tai1', 1]), ...sau(4000, ['call', 'tai1', 0]), ...sau(4400, im('deo', [A + 1.1, 3], 'cheer'), im(V, [A - 0.1, 3], 'cheer'), im('bedeo', [A + 0.5, 3], 'cheer'))] },
        { goc: 't1.l4', focus: khung(A + 1.30, 0.80, -1.3, 2.85, 5), do: [['hide', 'vuongmien'], ['call', 'tai', 3], noi('deo', [A + 1.25, 3], 'cheer'), im('bedeo', 'deo'), im(V, 'deo'), ...sau(2700, ['call', 'gam', 'deo', 1]), ...sau(4500, noi('deo', [A + 0.6, 1.2], 'holdShow'))] },
        { goc: 't1.l5', focus: khung(A + 0.66, 0.60, -1.25, 2.15, 5), do: [['call', 'tai', 3], noi('bedeo', [A + 0.6, 3], 'holdShow'), im('deo', 'bedeo'), im(V, 'bedeo'), ...sau(3000, ['call', 'gam', 'bedeo', 2])] },
        { goc: 't1.l6', focus: khung(A + 0.72, 0.98, -1.2, 3.5, 5), do: [['call', 'tai', 3], noi(V, [A + 0.4, 2.4], 'cheer'), im('deo', V), im('bedeo', V), ...sau(1500, ['call', 'gam', V, 3], ['call', 'giat', 'bedeo', -17, 2700], ['call', 'giat', 'deo', -21, 2900], im('deo', V, 'gasp'), im('bedeo', V, 'gasp'), ['emit', 'leaves', [A + 1.4, 2.4, -1.6], { ms: 3000, rate: 22, area: [1.1, 0.3, 0.5] }], ['call', 'rungcay', 3000])] },
        { goc: 't1.l7', focus: khung(A + 0.85, 0.92, -1.3, 3.2, 5), do: [['call', 'tai', 3], ['call', 'giat', 'deo', 0, 10], im(V, 'deo', 'gasp'), im('bedeo', 'deo', 'gasp'), im('deo', [A + 1.1, 3]), ['call', 'rungcay', 3200], ['emit', 'leaves', [A + 1.4, 2.4, -1.6], { ms: 4000, rate: 9, area: [1.1, 0.3, 0.5] }], ...sau(1800, ['call', 'hatroi', 'deo']), ...sau(2300, im('deo', [A + 1.1, 3], 'gasp')), ...sau(4300, im('deo', [A + 1.1, 3])), ...sau(5400, im(V, [A + 0.2, 3], 'cheer'))] },
        { goc: 't1.l8', focus: RUNG, do: [mo(26), luot(RUNG, NHA1, 2900), ...sau(3700, ['focus', khung(B + 2.75, 1.0, -2.6, 3.0, 4)]), ...sau(5600, luot(khung(B + 2.75, 1.0, -2.6, 3.0, 4), LO, 1700, 1.2))] },
        { goc: 't1.l9', focus: LO, do: [luot(LO, khung(A + 0.35, 0.68, -1.2, 2.7, 6), 2300), ['call', 'tai', 3], ['call', 'vunhat'], noi(V, [A + 0.2, 3], 'holdShow'), im('deo', V), im('bedeo', V), ...sau(2600, noi(V, [A + 3, 0], 'pointAt')), ...sau(4800, noi(V, [A + 0.3, 3], 'cheer'))] },
      ] },
    // ═════ Trang 2 · ba bát cháo
    { zone: 'b', light: 'day', title: 'Ba bát cháo', travelMs: 5400,
      camera: { target: [B + 0.05, 1.16, -1.7], yaw: 0, pitch: 4.5, dist: 5.8, fov: 41 }, close: { target: [B + 0.65, 0.72, -1.5], yaw: 0, pitch: 12, dist: 3.1, fov: 41 },
      leave: [['call', 'quethat']], startActors: ngoi(B, 'bedeo', V, 'deo'),
      setup: [['call', 'canh', { ban: 'b', bat: CU, dau: 'an', noi: 'ban', cua: 0 }], ['call', 'doibat', 0], ['emit', 'steam', [B - 3.55, 0.98, -2.45], { loop: true, rate: 4, area: [0.12, 0.02, 0.08] }]],
      cham: [],
      beats: [
        { goc: 't2.l1', do: [['call', 'doibat', 0], im('deo', [B + 1.2, -1.2]), im(V, [B + 1.2, -1.2]), im('bedeo', [B + 0.3, 0]), ...sau(1900, ['focus', khung(B + 0.78, 0.66, -1.35, 2.5, 17)]), ...sau(2500, ['call', 'nhunbat', 'batto']), ...sau(3150, ['call', 'nhunbat', 'batvua']), ...sau(3800, ['call', 'nhunbat', 'batbe'])] },
        { goc: 't2.l2', focus: khung(B + 1.10, 0.74, -1.6, 2.35, 11), do: [['call', 'doibat', 0], noi(V, [B + 0.9, 3], 'pointAt'), ...sau(2300, ['call', 'doibat', 1], ['gian', V, { tay: 1.8 }], ['call', 'taytheo', V, 'keo']), ...sau(3300, ['gian', V], ['call', 'taytheo', V, 0], noi(V, [B + 0.8, 3], 'cheer'), im('deo', 'batbe', 'gasp'))] },
        { goc: 't2.l3', focus: khung(B + 0.87, 0.64, -1.5, 1.5, 4), do: [['call', 'doibat', 1], ['put', 'batto', [B + 0.87, TY, -1.42], [0, 0, 0], 300, 0.02], ['gian', V, { tay: 1.7 }], ['call', 'taytheo', V, 'om'], im(V, [B + 0.85, 3]), ['call', 'cao', V, 0.19, 500], im('bedeo', TR(V)), im('deo', V), ...sau(1200, ['call', 'taivay', V, 6500])] },
        { goc: 't2.l4', focus: khung(B - 0.42, 0.72, -1.6, 3.0, 14), do: [['call', 'doibat', 1], ['gian', V], ['call', 'taytheo', V, 0], ['call', 'cao', V], ['show', 'la'], im(V, [B - 0.4, 0]), im('deo', 'la'), noi('bedeo', [B - 0.3, 1], 'cheer'), ['call', 'tungdau'], ...sau(3300, noi('bedeo', [B - 0.1, 2], 'holdShow'))] },
        { goc: 't2.l5', focus: khung(B + 1.55, 0.72, -1.25, 2.3, 10), do: [['call', 'doibat', 1], ['call', 'xep', 'la'], noi('deo', [B + 1.4, 2], 'holdShow'), im('bedeo', TR('deo')), im(V, TR('deo')), ...sau(1600, ['call', 'nhunbat', 'batto']), ...sau(2100, ['call', 'nhunbat', 'batbe']), ...sau(3000, noi('deo', [B + 1.2, 1.4], 'pointAt'))] },
        { goc: 't2.l6', focus: khung(B - 0.14, 0.55, -1.25, 3.55, 24), do: [['call', 'doibat', 1], ['call', 'luot1'], im('deo', [B + 1.0, -0.6]), im(V, [B + 0.6, 0]), im('bedeo', [B + 0.1, 0])],
          interactive: { type: 'drag', strict: false, hint: '🍓 Rắc dâu, bát nào cũng bằng nhau!', focus: khung(B - 0.14, 0.55, -1.25, 3.55, 24), settleMs: 1100, items: day(6, (k) => ({ prop: `nam${k + 1}`, to: KEO[`nam${k + 1}`], rot: [0, 0, 0], size: 46, goalSize: 70, snap: 44, pick: [['call', 'cam_', `nam${k + 1}`]], do: [['call', 'tha', `nam${k + 1}`]] })), onDone: [['call', 'xep', 'ba'], ['hide', 'la'], im('bedeo', [B + 0.3, 2], 'cheer')] } },
        { goc: 't2.l7', focus: khung(B + 0.72, 0.60, -1.5, 2.35, 24), do: [['call', 'xep', 'ba'], ['hide', 'la'], noi('bedeo', [B + 0.35, 2], 'cheer'), im(V, [B + 0.8, 0]), im('deo', 'batbe'), ...CU.flatMap((b, i) => sau(1500 + i * 700, ['call', 'nhunbat', b], ['emit', 'sparkle', { at: b, d: [0, BAT[b][2] + 0.05, 0] }, { n: 6, area: [0.1, 0.02, 0.08] }]))] },
        { goc: 't2.l8', focus: khung(B + 0.84, 0.78, -1.9, 1.55, 8), do: [['call', 'xep', 'ba'], ['call', 'cao', V], noi(V, [B + 0.85, 3], 'holdShow'), im('bedeo', TR(V)), im('deo', V), ...sau(1700, ['call', 'nhacdau', 1], ['call', 'taytheo', V, 'ngua'], im(V, [B + 0.85, 3], 'gasp'))] },
        { goc: 't2.l9', focus: khung(B + 1.15, 1.02, -2.0, 2.75, 5), do: [['call', 'xep', 'ba'], ['call', 'taytheo', V, 0], ['call', 'cao', V], ['call', 'reng', 1], im(V, [B + 1.8, -1], 'gasp'), im('deo', [B + 1.3, 0.8], 'gasp'), im('bedeo', [B + 1.6, 0.4], 'gasp'), ...sau(1300, im('bedeo', [B + 0.7, 2.6]), im(V, [B + 0.86, 3], 'idle'), ['call', 'noi', 'chup'], ['focus', khung(B + 0.80, 0.76, -1.8, 1.95, 7)]), ...sau(2500, ['call', 'giaubat', 1])] },
        { goc: 't2.l10', focus: khung(B + 0.80, 0.70, -1.8, 1.50, 7), do: [['call', 'xep', 'ba'], ['call', 'noi', 'run'], ['call', 'giaubat', 1], noi(V, [B + 0.85, 3]), im('deo', V, 'gasp'), im('bedeo', [B + 0.7, 2.6]), ['call', 'lac', V, { deg: 2, hz: 13, ms: 5200 }]] },
      ] },
    // ═════ Trang 3 · khách gõ cửa
    { zone: 'b', light: 'day', title: 'Khách đi lạc', travelMs: 1800,
      camera: { target: [B + 1.75, 1.10, -2.1], yaw: 0, pitch: 5, dist: 4.9, fov: 41 }, close: { target: [B + 0.2, 0.78, -1.6], yaw: 0, pitch: 12, dist: 4.0, fov: 41 },
      startActors: { ...ngoi(B, 'bedeo', V, 'deo'), ...KHACH },
      setup: [['call', 'canh', { ban: 'b', bat: CU, dau: 'ba', noi: 'run', cua: 0 }], ['call', 'giaubat', 1]],
      cham: [],
      beats: [
        { goc: 't3.l1', focus: khung(B + 2.0, 1.42, -2.4, 5.7, 3, 0, 0.09), do: [mo(0), ['call', 'noi', 'run'], ['call', 'giaubat', 1], im('deo', [B + 2.9, -3]), im('bedeo', [B + 3, -3]), im(V, [B + 0.9, 3])],
          interactive: cuaVuot('🚪 Vuốt để kéo cánh cửa ra!', [mo(), im('ba', [B + 2.9, 3], 'wave'), im('com', [B + 2.6, 3], 'wave'), im('khoai', [B + 3.2, 3])]) },
        { goc: 't3.l2', focus: khung(B + 3.05, 1.02, -3.5, 2.55, 3), do: [mo(), ['call', 'noi', 'run'], noi('ba', [B + 2.9, 3], 'gasp'), im('com', [B + 2.4, 1]), im('khoai', [B + 2.6, 3]), ...sau(1500, noi('ba', [B + 2.8, 2], 'holdShow')), ...sau(4300, noi('ba', [B + 2.9, 2], 'wave'))] },
        { goc: 't3.l3', focus: khung(B + 3.42, 0.74, -3.4, 1.85, 4), do: [mo(), ['call', 'noi', 'run'], noi('khoai', [B + 3.3, 3], 'holdShow'), im('ba', [B + 3.3, -2.6]), im('com', [B + 3.0, -2.4]), ['call', 'lac', 'khoai', { deg: 6, hz: 1.4, ms: 4200, tho: 0.05 }], ['emit', 'hearts', { at: 'khoai', d: [-0.25, 0.75, 0.1] }, { ms: 3800, rate: 1.4, area: [0.1, 0.05, 0.02] }], ...sau(2200, noi('khoai', [B + 1.9, 0.6], 'pointAt'))] },
        { goc: 't3.l4', focus: khung(B + 2.70, 0.84, -3.4, 1.9, 4), do: [mo(), ['call', 'noi', 'run'], ['call', 'giaubat', 1], noi('com', [B + 2.4, 1.5], 'pointAt'), im('khoai', [B + 2.2, 2]), im('ba', [B + 2.6, 0]), im('bedeo', [B + 0.7, 2.6]), ...sau(1500, ['focus', khung(B + 1.2, 1.30, -2.4, 4.2, 12)]), ...sau(2300, ['focus', khung(B + 0.82, 0.74, -1.8, 1.65, 6)], ['call', 'lac', V, { deg: 3, hz: 13, ms: 3600 }])] },
        { goc: 't3.l5', focus: khung(B + 0.55, 0.92, -1.7, 4.3, 9), do: [mo(), ['call', 'giaubat', 0], ['call', 'noi', 'mu'], noi('deo', [B + 1.6, 2], 'holdShow'), ['call', 'di', 'ba', [[B + 2.75, -2.70], [B - 1.65, -2.66], cho('ba')], [B - 1.5, 2], 2.6], ...sau(450, ['call', 'di', 'khoai', [[B + 2.75, -2.70], [B - 1.00, -2.66], cho('khoai')], [B - 0.9, 2], 2.3]), ...sau(1100, ['call', 'di', 'com', [[B + 2.60, -2.70], [B - 0.38, -2.66], cho('com')], [B - 0.3, 2], 2.0]), ...sau(2600, ['call', 'batmoi', MOI]), ...sau(3800, noi('deo', [B + 1.3, 1.6], 'pointAt'))] },
        { goc: 't3.l6', focus: khung(B - 0.02, 0.58, -1.3, 3.75, 23), do: [mo(), ['call', 'noi', 'mu'], ['enter', 'ba', cho('ba'), [B - 1.5, 2]], ['enter', 'khoai', cho('khoai'), [B - 0.9, 2]], ['enter', 'com', cho('com'), [B - 0.3, 2]], ['call', 'batmoi_', MOI], ['call', 'luot2'], im('deo', [B + 1.0, -0.6]), im(V, [B + 0.6, 0]), im('bedeo', [B + 0.1, 0])],
          interactive: { type: 'drag', strict: false, hint: '🥄 Kéo muôi dâu sang bát chưa có!', focus: khung(B - 0.02, 0.58, -1.3, 3.75, 23), settleMs: 1300, items: day(3, (m) => ({ prop: `muoi${m + 1}`, to: KEO[`muoi${m + 1}`], rot: [0, 0, 0], size: 88, goalSize: 72, snap: 46, pick: [['call', 'cam_', `muoi${m + 1}`]], do: [['call', 'tha', `muoi${m + 1}`]] })), onDone: [['call', 'xep', 'sau'], im('khoai', [B - 0.8, 2], 'cheer'), im('com', [B - 0.3, 2], 'cheer')] } },
        { goc: 't3.l7', focus: khung(B - 0.70, 0.74, -1.7, 2.6, 17), do: [['call', 'batmoi_', MOI], ['call', 'xep', 'sau'], ['call', 'noi', 'mu'], noi('khoai', [B - 0.85, 2], 'cheer'), im('com', TR('khoai')), im('ba', TR('khoai')), ...[...MOI, ...CU].flatMap((b, i) => sau(1000 + i * 420, ['call', 'nhunbat', b]))] },
        { goc: 't3.l8', focus: khung(B + 0.80, 0.76, -1.8, 1.65, 15), do: [['call', 'xep', 'sau'], ['call', 'noi', 'mu'], ['call', 'cao', V], im('bedeo', TR(V)), noi(V, [B + 0.75, -0.6]), ['call', 'lac', V, { deg: 7, hz: 1.1, ms: 1700 }], ...sau(1700, noi(V, [B + 0.9, 3], 'gasp')), ...sau(3700, noi(V, [B + 0.8, 3], 'holdShow'))] },
        { goc: 't3.l9', focus: khung(B - 0.35, 0.86, -1.8, 3.1, 13), do: [['call', 'xep', 'sau'], ['call', 'noi', 'mu'], noi('bedeo', [B + 0.4, 2], 'holdShow'), ...['com', 'khoai', 'ba'].map((id) => im(id, TR('bedeo'))), im(V, TR('bedeo')), ...sau(2000, noi('bedeo', [B - 1.2, -0.8], 'pointAt')), ...['ba', 'khoai', 'com'].flatMap((id, i) => sau(2500 + i * 420, ['nhun', id, 0.10, 1, 420])), ...['bedeo', V, 'deo'].flatMap((id, i) => sau(3760 + i * 420, ['nhun', id, 0.08, 1, 420]))] },
        { goc: 't3.l10', focus: khung(B + 1.10, 1.02, -2.0, 2.9, 5), do: [['call', 'xep', 'sau'], mo(0), ['call', 'noi', 'mu'], ['call', 'reng', 2], ...CUOI_NHA.map((id) => im(id, id === 'deo' ? [B + 1.3, 0.8] : [B + 2.4, 0.2], 'gasp')), ...sau(1900, im(V, [B + 0.86, 3], 'idle'), ['focus', khung(B + 0.80, 0.78, -1.8, 1.8, 7)]), ...sau(2500, ['call', 'noi', 'chup']), ...sau(3300, ['call', 'giaubat', 1])] },
      ] },
    // ═════ Trang 4 · ba chú gấu thật
    { zone: 'b', light: 'golden', title: 'Ba chú gấu… thật!', travelMs: 1800,
      camera: { target: [B + 1.75, 1.10, -2.1], yaw: 0, pitch: 5, dist: 4.9, fov: 41 }, close: { target: [B - 0.2, 0.86, -1.6], yaw: 0, pitch: 12, dist: 4.4, fov: 41 },
      startActors: { ...ngoi(B, ...CUOI_NHA), ...GAUROI },
      setup: [['call', 'canh', { ban: 'b', bat: [...CU, ...MOI], dau: 'sau', noi: 'run', cua: 0 }], ['call', 'giaubat', 1], ['call', 'toi', 0]],
      cham: [],
      beats: [
        { goc: 't4.l1', focus: khung(B + 2.0, 1.42, -2.4, 5.7, 3, 0, 0.09), do: [mo(0), ['call', 'noi', 'run'], ['call', 'giaubat', 1], ['call', 'toi', 0], ...CUOI_NHA.map((id) => im(id, id === V ? [B + 0.9, 3] : [B + 3, -3]))],
          interactive: cuaVuot('🚪 Vuốt mở cửa lần nữa!', [mo(), ['focus', khung(B + 2.92, 0.98, -3.2, 2.9, 3)], ...sau(1300, ['call', 'toi', 0.35, 900]), ...sau(2300, ['call', 'toi', 1, 1000])]) },
        { goc: 't4.l2', focus: khung(B + 2.74, 0.88, -2.3, 2.45, 5), do: [mo(), ['call', 'toi', 1], ['walk', 'gaubo', [B + 3.12, -2.52], [B + 2.7, 1.5], 1.4], ['walk', 'gaume', [B + 2.62, -3.42], [B + 2.7, 2], 1.2], im('gaube', [B + 3.0, 2]), ['walk', 'deo', [B + 2.36, -1.62], 'gaubo', 1.8], ...sau(900, noi('deo', 'gaubo', 'holdShow')), ...sau(1500, ['call', 'tumlong'])] },
        { goc: 't4.l3', focus: khung(B + 2.98, 1.02, -2.5, 2.15, 4), do: [mo(), ['call', 'toi', 1], ['enter', 'gaubo', [B + 3.12, -2.52], [B + 2.9, 3]], ['walk', 'deo', [B + 2.24, -1.35], 'gaubo', 1.4], im('gaubo', [B + 2.9, 3]), ['call', 'taytheo', 'gaubo', 'gai'], ['emit', 'drops', { at: 'gaubo', d: [0.26, 1.28, 0.2] }, { ms: 3600, rate: 1.6, area: [0.02, 0.02, 0.01] }], im('gaume', 'gaubo'), im('gaube', 'gaubo')] },
        { goc: 't4.l4', focus: khung(B + 0.25, 0.92, -1.75, 3.9, 8), do: [mo(), ['call', 'toi', 1], ['call', 'taytheo', 'gaubo', 0], im('gaubo', [B + 1.5, 0]), ['walk', 'deo', cho('deo'), [B + 1.9, 3], 2.2], ['call', 'noi', 'run'], ...CUOI_NHA.map((id) => im(id, id === 'deo' ? [B + 1.9, 3] : [B + 1.0, 3], 'gasp')), ...CUOI_NHA.flatMap((id) => sau(700, ['call', 'taytheo', id, id === 'com' || id === 'ba' ? 0 : 'cung'], ['call', 'lac', id, { deg: 1.2, hz: 15, ms: 4200 }])), ...sau(2100, ['focus', khung(B + 0.95, 0.44, -1.0, 2.6, 13)]), ...sau(2500, ['call', 'giaubat', 0], ['call', 'noi', 'roi'])] },
        { goc: 't4.l5', focus: khung(B + 0.92, 0.86, -1.8, 1.9, 9), do: [['call', 'cungxong'], ['call', 'giaubat', 0], ['call', 'noi', 'dat'], ['call', 'cao', V, 0.46], ...CUOI_NHA.filter((id) => id !== V).map((id) => im(id, TR(V))), noi(V, [B + 1.6, 1.6], 'gasp'), ...sau(1900, ['call', 'coitai', 1], noi(V, [B + 1.6, 1.6], 'holdShow')), ...sau(4300, ['call', 'taytheo', V, 'cui'], ['dang', V, { s: [1, 1, 1], r: [20, 0, 0], y: 0 }, 380])] },
        { goc: 't4.l6', focus: khung(B - 1.45, 1.00, -2.0, 2.3, 5), do: [['call', 'cungxong'], ['dang', V, null, 260], ['call', 'coitai', 1], ['call', 'noi', 'dat'], noi('ba', [B - 0.9, 2], 'holdShow'), ['call', 'cao', V], im('khoai', TR('ba')), im('com', TR('ba')), im('bedeo', TR('ba')), ...sau(2400, noi('ba', [B - 0.6, 0.6], 'pointAt')), ...sau(5000, noi('ba', [B - 1.2, 3], 'holdShow'))] },
        { goc: 't4.l7', focus: khung(B + 2.90, 1.02, -2.5, 2.4, 4), do: [mo(), ['call', 'coitai', 1], noi('gaubo', [B + 2.8, 3], 'cheer'), ['call', 'lac', 'gaubo', { deg: 4, hz: 4.5, ms: 3400, tho: 0.10 }], im('gaume', [B + 2.6, 3], 'cheer'), im('gaube', [B + 3.4, 3], 'cheer'), im('deo', 'gaubo', 'cheer'), im('ba', 'gaubo'), ...sau(4000, ['focus', khung(B - 0.1, 0.92, -1.5, 4.7, 8)], ['call', 'di', 'gaume', [[B + 2.95, -2.30], [B + 2.98, -0.38], [B - 2.75, -0.38], [B - 2.92, -1.9], cho('gaume')], [B - 2.1, 2], 3.0]), ...sau(4700, ['call', 'di', 'gaubo', [[B + 2.98, -0.38], [B - 3.0, -0.36], cho('gaubo')], [B - 1.8, 0.6], 2.7]), ...sau(4900, ['call', 'di', 'gaube', [[B + 3.1, -2.60], cho('gaube')], [B + 1.4, 1.4], 1.6])] },
        { goc: 't4.l8', focus: khung(B - 0.46, 0.58, -1.3, 4.5, 23), do: [mo(), ['call', 'tai', 3], ['call', 'coitai', 0], ...['gaubo', 'gaume', 'gaube'].map((id) => ['enter', id, cho(id), [B + (id === 'gaube' ? 1.4 : -1.6), 1.2]]), ...CUOI_NHA.map((id) => im(id, [B, 0.4])), ['call', 'batmoi_', [...MOI, ...GAU]], ['call', 'luot3']],
          interactive: { type: 'drag', strict: false, hint: '🥣 Kéo bát không tới, dâu nhảy sang!', focus: khung(B - 0.46, 0.58, -1.3, 4.5, 23), settleMs: 1550, items: GAU.map((b) => ({ prop: b, to: KEO[b], rot: [0, 0, 0], size: 60, goalSize: 66, snap: 40, grab: [0, 0.06, 0], pick: [['call', 'cam_', b]], do: [['call', 'tha', b]] })), onDone: [['call', 'batmoi_', GAU], ['call', 'xep', 'chin'], ...['gaubo', 'gaume', 'gaube', 'khoai', 'bedeo'].map((id) => im(id, [B - 0.3, 2], 'cheer'))] } },
        { goc: 't4.l9', focus: khung(B - 0.32, 0.88, -1.6, 4.35, 13), do: [['call', 'batmoi_', [...MOI, ...GAU]], ['call', 'xep', 'chin'], noi('bedeo', [B + 0.2, 2], 'cheer'), ...['gaubo', 'gaume', 'ba', 'khoai', 'com', V, 'gaube', 'deo'].map((id) => im(id, [B - 0.2, 1.4])), ...['bat5', 'bat4', 'bat3', 'bat2', 'bat1', 'batvua', 'batto', 'bat6', 'batbe'].flatMap((b, i) => sau(900 + i * 300, ['call', 'nhunbat', b]))] },
        { goc: 't4.l10', focus: khung(B + 0.74, 0.70, -1.50, 1.55, 30), do: [['call', 'batmoi_', [...MOI, ...GAU]], im(V, 'batto', 'gasp'), ['call', 'taytheo', V, 'ngo'], im('bedeo', [B + 0.7, -0.4]), im('gaube', 'batto'), ['call', 'cung'], ...sau(3900, ['call', 'taytheo', V, 0], im(V, [B + 0.85, 3], 'gasp')), ...sau(5600, ['focus', khung(B - 0.2, 0.95, -1.5, 4.7, 8)])] },
      ] },
    // ═════ Trang 5 · tiệc bờ suối
    { zone: 'c', light: 'dusk', title: 'Thuyền bát bên suối', travelMs: 5600, carry: ['ban'],
      camera: { target: [C - 0.05, 1.42, -1.5], yaw: 0, pitch: 3.5, dist: 5.9, fov: 41 }, close: { target: [C - 0.1, 0.80, -1.4], yaw: 0, pitch: 9, dist: 4.1, fov: 41 },
      leave: [['call', 'don'], ['turn', 'cua/canh', [0, 0, 0], 320, [0, 110, 0]], ['call', 'khieng', 1]],
      startActors: ngoi(C, ...ALL),
      setup: [['call', 'dontiec']],
      cham: [],
      beats: [
        { goc: 't5.l1', do: [['call', 'khieng', 0], ['call', 'noi', 'dat', { dat: NOIDAT }], ['call', 'bay_', 'dia', 'gaume', 0], ['call', 'bay_', 'banhmat', 'gaume', 0], ...['ba', 'com', 'khoai', 'deo', 'bedeo', V, 'gaube'].map((id) => im(id, [C - 0.4, 2], 'cheer')), im('gaume', [C - 1.9, 2], 'holdShow'), ...sau(2600, ['focus', khung(C - 0.62, 0.84, -1.6, 4.4, 13)]), ...sau(3000, ['call', 'bay_', 'banhmat', 'gaume'])] },
        { goc: 't5.l2', focus: khung(C - 0.55, 0.76, -1.6, 2.9, 17), do: [['call', 'dontiec', 1], ['call', 'bay_', 'dia', [C + 3.9, 0.7, -1.2]], noi('khoai', [C - 0.9, 2], 'pointAt'), im('com', 'khoai'), im('ba', 'khoai'), ...sau(2600, noi('khoai', [C - 0.95, 2], 'cheer'))] },
        { goc: 't5.l3', focus: khung(C + 0.92, 0.66, -0.8, 2.5, 9), do: [['call', 'dontiec', 2], ['call', 'batbay'], ['call', 'nhay', V, [C + 0.86, -0.36], [C + 0.6, 3], 700, 0.55], ['walk', 'deo', [C + 2.75, -1.10], [C + 1.6, 1.2], 1.8], ...sau(1100, ['call', 'nhay', 'gaube', [C + 1.52, -0.42], [C + 1.1, 1.4], 700, 0.45]), ...sau(900, noi(V, [C + 0.4, 1.0], 'holdShow')), ...sau(2800, noi(V, [C + 1.7, 1.0], 'holdShow')), ...sau(3300, im('gaube', [C + 1.1, 1.4], 'cheer'))] },
        { goc: 't5.l4', focus: khung(C + 0.22, 0.44, -0.35, 1.7, 9), do: [['call', 'dontiec', 2], ['call', 'thuyen', 1], ...sau(1500, im(V, [C + 0.1, 3], 'cheer'), im('gaube', [C + 0.3, 3], 'cheer')), ...sau(4200, im(V, [C + 0.1, 3]), im('gaube', [C + 0.3, 3]))] },
        { goc: 't5.l5', focus: khung(C + 0.05, 0.88, -1.4, 3.9, 9), do: [['call', 'dontiec', 2], ['call', 'thuyen', 1, 2], ...ALL.filter((id) => id !== V).map((id) => im(id, V)), im(V, [C + 0.1, 3], 'gasp'), ['emit', 'notes', [C - 2.6, 1.5, -1.6], { ms: 1500, rate: 6, area: [0.3, 0.2, 0.1] }], ['call', 'keng'], ...sau(1500, ['focus', khung(C + 0.12, 0.48, -0.4, 1.9, 9)], im(V, [C - 0.75, 0.6])), ...sau(4000, im(V, [C - 0.2, 3], 'holdShow')), ...sau(4700, ['call', 'rathuyen'], ['call', 'laybat'])] },
        { goc: 't5.l6', focus: khung(C - 0.62, 0.56, -0.4, 1.95, 6), do: [['call', 'dontiec', 2], ['call', 'rathuyen', 1], ['call', 'laybat', 1], noi(V, [C - 1.3, 2], 'holdShow'), im('gaube', [C - 0.6, 1.2]), ...sau(1500, noi(V, [C - 2.0, 1.2], 'wave'))] },
        { goc: 't5.l7', focus: khung(C - 0.62, 0.56, -0.4, 1.95, 6), do: [luot(khung(C - 0.62, 0.56, -0.4, 1.95, 6), CUA7, 2500), ['turn', 'cua/canh', [0, 110, 0], 700, [0, 0, 0]], ['call', 'canhro'], ...sau(4200, ['focus', RO7])] },
        { goc: 't5.l8', focus: RO7, do: [mo(), luot(RO7, COM8, 2200, 2.4), ['call', 'canhro'], noi('com', [C - 0.6, 3], 'pointAt'), ...sau(1400, noi('com', [C - 0.4, 3], 'holdShow')), ...sau(4700, luot(COM8, BUI8, 2300, 2.4)), ...sau(6600, ['call', 'chop', 'mat1', 1])] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: BUI8, do: [luot(BUI8, khung(C - 0.05, 0.96, -1.4, 4.6, 7), 2200, 0.8), ['call', 'dontiec', 2], ['call', 'laybat', 0], ['call', 'thuyen', 1, 5], ...ALL.map((id) => im(id, [C - 0.1, 3]))], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: khung(C + 0.0, 0.88, -0.7, 4.1, 6), do: [['call', 'dontiec', 2], ['call', 'laybat', 0], ['call', 'chop', 'mat1', 0], ['call', 'thuyen', 1, 6], ['call', 'tai', 3], ['walk', 'gaubo', [C - 2.16, -0.40], [C - 1.5, 3], 2.0], ['walk', 'gaume', [C - 1.32, -0.42], [C - 0.9, 3], 2.0], ['walk', 'bedeo', [C + 0.98, -0.40], [C + 0.8, 3], 2.4], ['walk', 'deo', [C + 1.66, -0.40], [C + 1.4, 3], 2.0], ['walk', 'ba', [C + 0.92, -2.16], [C + 0.6, 3], 2.0, 'clap'], ...['com', 'khoai'].map((id) => im(id, [C, 2], 'clap')), ...sau(4300, ...['gaubo', 'gaume', 'gaube', 'deo', 'bedeo', V].map((id) => im(id, [C, 3], 'cheer')), ['emit', 'confetti', [C, 1.9, -0.5], { n: 30, area: [1.6, 0.1, 0.2] }])] },
      ] },
  ],
};
Object.assign(calls, {
  rungcay(ctx, ms = 2800) { const n = ctx.world.P.node('soi/tan'); if (!n || ctx.now) return; const me = n.__rung = {}; ctx.world.tween(ms, (k) => { if (n.__rung !== me) return; const f = Math.min(1, k * 8, (1 - k) * 3), t = k * ms / 1000; n.setLocalEulerAngles(Math.sin(t * 31) * 1.6 * f, 0, Math.sin(t * 24) * 4.2 * f); if (k >= 1) n.setLocalEulerAngles(0, 0, 0); }); },
  nhunbat(ctx, b) { const e = ctx.world.props[b]; if (!e || ctx.now) return; const p = e.getPosition().clone(), me = e.__nay = {}; tieng('bop'); ctx.world.tween(460, (k) => { if (e.__nay !== me) return; const u = Math.sin(Math.PI * k), w = Math.sin(k * 14) * (1 - k) * 0.08; if (!e.__anim) e.setPosition(p.x, p.y + u * 0.07, p.z); e.setLocalScale(1 + w, 1 - w, 1 + w); if (k >= 1) e.setLocalScale(1, 1, 1); }); },
  batmoi_(ctx, L) { for (const b of L) { ctx.run(['put', b, NHA(b), [0, 0, 0], 0], true); ctx.world.props[b].enabled = true; ctx.world.props[b].setLocalScale(1, 1, 1); } },
  // Vua thụp xuống sau bát to, ôm bát vào lòng
  giaubat(ctx, on = 1) { const { run, now, world } = ctx, g = on ? [B + 0.86, TY, -1.52] : NHA('batto'), st = nao(ctx); run(['put', 'batto', g, [0, 0, 0], now ? 0 : 420, 0.02], now); if (on) { calls.cao(ctx, V, 0.42, 300); st.tay[V] = 'om'; run(['gian', V, { tay: 1.5 }], now); } else { calls.cao(ctx, V); st.tay[V] = 0; run(['gian', V], now); } void world; },
  cungxong(ctx) { const st = nao(ctx); for (const id of CUOI_NHA) st.tay[id] = 0; },
  coitai(ctx, on = 1) { const e = ctx.world.props.tai3; e.__no = null; if (on) { T.gan(ctx, 'tai3', V, 'spine', [0, -0.035, 0.15], [14, 0, 0], 0.9); } else calls.tai(ctx, 3, true); },
  don(ctx) { const { world } = ctx; calls.canh(ctx, { bat: [], dau: 'an', noi: 'an', tai: 3 }); world.props.batto.enabled = false; },
  dontiec(ctx, m = 0) { const { world, run } = ctx, st = nao(ctx); if (m || (ctx.now && !world.traveling)) { st.ban = 'c'; st.ha = null; st.tay.gaubo = 0; } if (!m) { calls.canh(ctx, { bat: [], dau: 'an', noi: 'an', tai: 3 }); calls.cao({ ...ctx, now: true }, V); for (const id of [V, 'gaube']) { const a = ctx.cast.actors[id]; a.ignoreCollisions = false; } if (st.ban === 'khieng') st.tay.gaubo = 'nang'; } calls.noi(ctx, 'dat', { dat: NOIDAT }); if (!m) return; const N1 = { ...ctx, now: true }; if (!world.props.banhmat9.enabled) calls.bay_(N1, 'banhmat', 'gaume'); if (m > 1 && !world.props.dia3.enabled) calls.bay_(N1, 'dia', 'gaume'); run(['put', 'batto', THUYEN, [0, 0, 0], 0], true); world.props.batto.enabled = m > 1; const k = world.P.node('batto/chao'); if (k) k.enabled = false; },
  vunhat(ctx) { for (let i = 1; i <= 6; i++) { const e = ctx.world.props[`hat${i}`]; if (e.enabled || ctx.now) { e.enabled = true; e.setLocalScale(1.45, 1.45, 1.45); ctx.run(['put', `hat${i}`, [A + 2.22 + 0.11 * (i % 3) , i > 3 ? 0.14 : 0.07, -2.42 + 0.10 * (i % 2)], [70, i * 60, 0], ctx.now ? 0 : 500 + i * 90, 0.25], ctx.now); } } },
  quethat(ctx) { for (let i = 1; i <= 7; i++) { const e = ctx.world.props[`hat${i}`]; if (e?.enabled) { ctx.run(['size', `hat${i}`, 0.02, 420], ctx.now); ctx.later(440, () => { e.enabled = false; }); } } },
  gancho({ world, cast }) { const W = world.__gau.thuyen, e = world.props.batto; e.reparent(cast.actors[W.ai.at(-1)[0]].wrap); e.setLocalScale(1, 1, 1); e.setPosition(...W.p); },
  batbay({ run, now }) { if (now) return; run(['put', 'batto', [C + 1.9, 1.35, -1.9], [0, 0, 0], 0], true); run(['put', 'batto', THUYEN, [0, 0, 0], 800, 0.45]); },
  keng() { tieng('keng'); },
  rathuyen(ctx) { calls.thuyen(ctx, 0); ctx.run(['call', 'nhay', V, [C - 1.12, -0.38], [C - 0.8, 3], 620, 0.5], ctx.now); const st = nao(ctx), P = THUYEN; st.thuyen = { p: P, lac: 4, ai: [['gaube', 0]] }; calls.gancho(ctx); if (ctx.now) ctx.cast.setActorImmediate('gaube', { x: P[0] + 0.245, z: P[2], yaw: 0, pose: 'idle', ignoreCollisions: true }); },
  laybat(ctx, on = 1) { const e = ctx.world.props.bat1; if (!on) { e.enabled = false; e.reparent(ctx.world.root); return; } const f = () => { T.gan(ctx, 'bat1', V, 'spine', [0, 0.0, 0.17], [0, 0, 0], 0.80); if (!ctx.now) { calls.bat_(ctx, e, 360); tieng('bop'); } }; if (ctx.now || on === 1 && e.enabled) f(); else ctx.later(700, f); },
  canhro(ctx) { const e = ctx.world.props.rodau; e.enabled = true; e.__touched = true; },
});
