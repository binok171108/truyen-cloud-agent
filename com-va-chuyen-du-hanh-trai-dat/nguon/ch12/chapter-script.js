// Chương 12 · Thế giới của loài cá.  a: đồi cát lượn sóng dưới nước xanh thẫm (x -12) · b: thung lũng giữa hai dãy rạn đá nhiều bậc (x 0) · c: bờ bùn nông ngập nắng, khúc cây trôi còn bộ rễ (x 12)
// Bé làm: đẩy chú cá miệng tròn ra hút mẩu thức ăn · kéo mở hàm cá giáp đầu cho ngoạm mồi · dẫn giọt ôxy chảy qua khe mang, mang đỏ hồng lên · gõ nhịp chống vây trái phải cho Tích-ta-a-lích nhích lên bùn.
import { doChung, bongDat, bongThu, congMo, congDong, kimQuay, maySang, ghiVo, catVo, banDo, khungChan } from '../shared/traidat.js?v=3';
const A = -12, B = 0, C = 12;
const khung = (x, y, z, dist, pitch = 5, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 41, up: up ?? 0.06 });
const chan = (x, d, o = {}) => khungChan(x, d, { za: -0.20, zt: -0.6, ...o });
const ha = (c, d) => ({ ...c, target: [c.target[0], c.target[1] - d, c.target[2]] });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const CO = [1.72, 1.30, 1.12], BA = [A + 1.35, -0.45], BB = [B - 2.35, -0.45], BT = [B + 2.35, -0.45], BC = [C - 2.6, -0.45], MAY = [A + 4.55, 0, -2.2], MAYC = [C - 5.55, 0, -2.0];
// điểm trên mình cá (tọa độ riêng, đầu hướng +x) ra tọa độ thế giới
const tren = (p, g, s) => ([x, y, z]) => { const c = Math.cos(g / 57.2958), n = Math.sin(g / 57.2958); return [p[0] + (x * c + z * n) * s, p[1] + y * s, p[2] + (-x * n + z * c) * s]; };
const dat = (k, p, g, ms = 0) => ['put', k, p, [0, g, 0], ms, 0];
// ── cá miệng tròn, mẩu thức ăn
const F1 = [A - 1.35, 1.05, -1.35], G1 = -24, S1 = 2.7, F2 = [A - 2.75, 1.72, -2.1], G2 = -16, NEO = [A - 1.45, 0.86, -1.2], MOI = [1, 2, 3, 4, 5].map((i) => `mau${i}`), moiCat = () => [...MOI.map((k) => ['hide', k]), ['hide', 'neo']];
const caDau = () => [dat('catron', F1, G1), ['show', 'catron'], dat('catron2', F2, G2), ['show', 'catron2']];
// ── cá giáp đầu: mồi lơ lửng trước miệng
const GP = [B + 1.65, 1.42, -2.75], GG = -164, GS = 8.5, GM = tren(GP, GG, GS), MM = [[0.215, -0.006, 0.006], [0.232, -0.030, -0.008], [0.240, 0.010, 0.012]].map(GM), DM = ['vooc', 'tomnho', 'mau6'], moiHien = () => DM.flatMap((k, i) => [dat(k, MM[i], [0, 20, 0][i]), ['show', k], ['size', k, [1.5, 1.6, 1.0][i], 0]]), moiHet = () => DM.map((k) => ['hide', k]);
// ── cá có mang: đường giọt ôxy chảy từ miệng, qua má, qua khe mang rồi ra sau
const KP = [B - 0.80, 1.12, -1.35], KG = -20, KS = 4.6, KM = tren(KP, KG, KS), DUONG = [[0.292, 0.026, 0.012], [0.215, 0.004, 0.012], [0.166, -0.010, 0.016], [0.118, -0.006, 0.052], [0.066, 0.000, 0.064], [0.022, 0.003, 0.070], [-0.030, 0.014, 0.090], [-0.085, 0.036, 0.100]].map(KM);
const mangDo = (k = 1.02) => [['show', 'mangca/do'], ['size', 'mangca/do', k, 0]], mangNhat = () => [['size', 'mangca/do', 0.72, 0], ['glow', 'mangca', 0, 0]];
// ── Tích-ta-a-lích nhích trên bùn
const TG = -152, TS = 6.2, TK = (i) => [C + 1.30 - 0.16 * i, 0.27 + 0.032 * i, -1.50 + 0.085 * i];
const botAt = (...L) => [['stop', 'bubbles'], ...L.map(([p, rate, co, area]) => ['emit', 'bubbles', p, { loop: true, rate, co, area: area || [0.07, 0.03, 0.05] }])];
const botA = () => botAt([[A - 4.0, 0.9, -3.0], 6, 2.4, [0.2, 0.05, 0.1]], [[A + 2.0, 1.4, -4.5], 5, 2.4, [4, 1.2, 0.6]]), botB = () => botAt([[B + 4.0, 1.6, -3.6], 6, 2.5, [0.3, 0.1, 0.1]], [[B - 4.0, 1.2, -3.6], 5, 2.3, [0.3, 0.1, 0.1]], [[B, 1.2, -5.5], 5, 2.6, [2.5, 0.8, 0.5]]), botC = () => botAt([[C + 2.4, 0.4, -2.6], 4, 1.8, [0.8, 0.05, 0.2]], [[C - 3.6, 0.5, -3.0], 4, 1.8, [0.6, 0.05, 0.2]]);

// ── tính bơi của từng bạn: [nhịp, biên độ, cỡ, khớp uốn]
const LOAI = { catron: [5.2, 1.0], catron2: [5.2, 1.0], giapdau: [2.3, 0.85], camang: [3.3, 1.0], canho: [7.5, 1.05], cavay: [3.0, 0.9] }, UON = [['k1', 4, 0.5], ['k2', 7, 1.15], ['k3', 10, 1.8], ['duoi', 15, 2.5]];
const CA = { catron: 'catron', catron2: 'catron2', c3: 'catron2', c4: 'catron', c5: 'catron2', giapdau: 'giapdau', camang: 'camang', cv1: 'cavay', cv2: 'cavay', ...Object.fromEntries([1, 2, 3, 4, 5, 6, 7, 8, 9].map((i) => [`n${i}`, 'canho'])) };
// các bạn tự bơi vòng ở mỗi cảnh: [tâm x, y, z, nửa rộng, nửa sâu, tốc độ góc, pha, nhấp nhô]
const DAN = {
  a: { c3: [A + 0.6, 2.75, -3.4, 2.6, 0.6, 0.26, 0.3, 0.18], c4: [A + 2.6, 2.35, -4.0, 2.2, 0.5, -0.24, 2.2, 0.15], c5: [A - 3.0, 2.5, -4.4, 1.8, 0.5, 0.28, 4.0, 0.15] },
  b: { cv1: [B - 2.0, 2.70, -3.6, 1.7, 0.6, 0.24, 1.0, 0.15], ...Object.fromEntries([1, 2, 3, 4, 5].map((i) => [`n${i}`, [B - 0.4 + 0.1 * (i % 3), 3.30 + 0.22 * (i % 3), -4.8, 2.8, 0.7 + 0.12 * (i % 2), 0.26, 2 - i * 0.16, 0.12]])) },
  k: { cv1: [B - 2.9, 2.35, -3.0, 1.0, 0.5, 0.30, 0.6, 0.18], cv2: [B + 3.2, 2.75, -3.2, 1.2, 0.5, -0.28, 2.4, 0.16], giapdau: [B + 0.2, 3.05, -7.0, 2.6, 0.4, -0.15, 1.2, 0.12], c3: [B - 3.6, 1.30, -3.3, 0.7, 0.35, 0.4, 3.0, 0.08], ...Object.fromEntries([1, 2, 3, 4, 5, 6, 7, 8, 9].map((i) => [`n${i}`, [B + 0.5 + 0.12 * (i % 3), 2.55 + 0.20 * (i % 4), -3.0, 2.5, 0.75 + 0.14 * (i % 3), 0.34, 1 - i * 0.17, 0.14]])) },
  c: Object.fromEntries([1, 2, 3, 4, 5].map((i) => [`n${i}`, [C - 0.6 + 0.1 * (i % 2), 1.75 + 0.16 * (i % 3), -3.2, 2.0, 0.45 + 0.1 * (i % 2), 0.30, 1 - i * 0.20, 0.06]])),
};
const MUA = { catron: [A - 0.9, 1.75, -2.05, 1.5, 0.45, 0.85, 3.6, 0.25], catron2: [A - 0.9, 1.75, -2.05, 1.5, 0.45, 0.85, 0.5, 0.25] };
const lop = (f) => pc.Application.getApplication().on('update', f);

const calls = {
  // lưới nắng trên đáy: hai lớp trôi ngược nhau
  nang(ctx) {
    const { world } = ctx, st = world.__nang ||= {}; if (st.chay) return; st.chay = true; const L = ['la', 'lb', 'lc'].flatMap((k, z) => [1, 2].map((i) => [world.props[k + i], [A + 0.4, B, C - 1.0][z], i]));
    lop(() => { const t = performance.now() / 1000; for (const [e, x, i] of L) { if (!e?.enabled) continue; const s = i === 1 ? 1 : -1; e.setPosition(x + s * 0.17 * Math.sin(t * 0.55 + i), 0.034 + 0.008 * i, -1.35 + s * 0.13 * Math.cos(t * 0.47)); const k = 1.30 + 0.05 * Math.sin(t * 0.8 + i * 1.9); e.setLocalScale(k, 1, k * (1 + 0.05 * Math.sin(t * 1.1 + i))); } });
  },
  // cá bơi: sóng uốn chạy từ vai ra đuôi, bơi nhanh thì quẫy mạnh, quay người thì cong mình theo
  boi(ctx, khu, them) {
    const { world } = ctx, st = world.__boi ||= { c: {}, mo: 5, moT: 5, ngua: 0, yen: 0 }; st.di = { ...DAN[khu], ...(them ? MUA : {}) }; st.khu = khu; st.neo = 0; st.ngua = 0; st.be = 0; st.moT = 5;
    for (const k in CA) { const e = world.props[k]; if (e && !['catron', 'catron2', 'giapdau', 'camang'].includes(k)) e.enabled = Boolean(st.di[k]); } if (st.di.giapdau) { world.props.giapdau.enabled = true; world.props.giapdau.__anim = null; } if (them) for (const k in MUA) world.props[k].__anim = null;
    if (st.chay) return; st.chay = true; const N = (k, n) => world.P.node(`${k}/${n}`), no = (k) => { const o = {}; for (const n of ['root', 'than', 'k1', 'k2', 'k3', 'duoi', 'dau', 'ham', 'vayA', 'vayB', 'mieng']) o[n] = N(k, n); return o; };
    lop((dt0) => {
      const t = performance.now() / 1000, dt = Math.min(0.06, Math.max(0.001, dt0)), mem = 1 - Math.exp(-dt * 5);
      if (st.neo && world.props.neo.enabled) { const p = world.props.neo.getPosition(), e = world.props.catron; e.__anim = null; e.setPosition(p.x, p.y, p.z); e.setEulerAngles(0, -34, 0); st.lac = world.props.neo.getLocalEulerAngles().z; if (st.lac > 180) st.lac -= 360; } else st.lac = 0;
      for (const k in CA) {
        const e = world.props[k]; if (!e?.enabled) continue; const L = LOAI[CA[k]], di = st.di[k];
        if (di) { const [cx, cy, cz, rx, rz, w, ph, nh] = di, u = t * w + ph, X = (q) => [cx + rx * Math.cos(q), cy + nh * Math.sin(q * 2.0 + ph * 3), cz + rz * Math.sin(q)], p = X(u), q = X(u + 0.06 * Math.sign(w)), dx = q[0] - p[0], dy = q[1] - p[1], dz = q[2] - p[2]; e.setPosition(...p); e.setEulerAngles(0, Math.atan2(-dz, dx) * 57.3, Math.atan2(dy, Math.hypot(dx, dz)) * 40); }
        const p = e.getPosition(), c = (st.c[k] ||= { x: p.x, y: p.y, z: p.z, v: 0, f: Math.random() * 6, g: 0, cong: 0, n: no(k) }); if (!c.n.root) { c.n = no(k); if (!c.n.root) continue; } const n = c.n, v = Math.min(2.5, Math.hypot(p.x - c.x, p.y - c.y, p.z - c.z) / dt); c.x = p.x; c.y = p.y; c.z = p.z; c.v += (v - c.v) * mem;
        const f = e.forward, g = Math.atan2(f.x, f.z) * 57.3; let d = g - c.g; c.g = g; if (d > 180) d -= 360; if (d < -180) d += 360; c.cong += (Math.max(-60, Math.min(60, d / dt)) - c.cong) * mem * 0.7;
        const yen = st.yen && k === st.yen ? 0.35 : 1, q = c.quay > t ? 1.9 : 1, am = L[1] * yen * q * (0.75 + 0.55 * Math.min(1.6, c.v)); c.f += dt * L[0] * q * (0.62 + 0.55 * Math.min(1.6, c.v));
        for (const [b, a, ph] of UON) n[b]?.setLocalEulerAngles(0, a * am * Math.sin(c.f - ph) - c.cong * 0.16, 0);
        const ng = k === 'catron' ? (st.nguaK = (st.nguaK ?? 0) + (st.ngua - (st.nguaK ?? 0)) * mem) : 0, a = ng / 57.3, nh = di ? 0 : yen * 0.010 * Math.sin(t * 1.5 + c.f * 0.05);
        n.root?.setLocalEulerAngles(3 * Math.sin(t * 1.1 + p.z), 2.2 * am * Math.sin(c.f + 0.6), ng + (k === 'catron' ? st.lac || 0 : 0) + yen * 1.6 * Math.sin(t * 1.3)); n.root?.setLocalPosition(ng > 1 ? -0.1475 * Math.cos(a) * Math.min(1, ng / 50) : 0, nh, 0);
        if (n.vayA) { const s = 10 * Math.sin(c.f * 0.55), l = 9 * Math.cos(c.f * 0.55); n.vayA.setLocalEulerAngles(s, l, 0); n.vayB.setLocalEulerAngles(-s, -l, 0); }
        if (n.mieng) { const m = 1 + (k === 'catron' && st.hut > t ? 0.30 : 0.10) * Math.sin(t * (k === 'catron' && st.hut > t ? 16 : 3.2) + c.f * 0.1); n.mieng.setLocalScale(1, m, m); }
        if (CA[k] === 'giapdau' && !st.be) { st.mo += (st.moT - st.mo) * (1 - Math.exp(-dt * 11)); const m = st.mo + 1.8 * Math.sin(t * 1.7); n.ham.setLocalEulerAngles(0, 0, -m); n.dau.setLocalEulerAngles(0, 0, m * 0.30); }
        if (k === 'camang') { const mg = world.props.mangca; if (mg.enabled) { mg.setPosition(n.than.getPosition()); mg.setRotation(n.than.getRotation()); const s = e.getLocalScale().x; mg.setLocalScale(s, s, s * (1 + 0.03 * Math.sin(t * 3))); } }
      }
    });
  },
  ham(ctx, mo) { const st = ctx.world.__boi; if (!st) return; st.be = 0; st.moT = mo; if (ctx.now) st.mo = mo; },      // hàm cá giáp đầu há `mo` độ
  be(ctx, on = 1) { const st = ctx.world.__boi; if (st) { st.be = on; if (!on) st.mo = st.moT = 5; } },      // bé đang cầm hàm
  ngoam(ctx) {      // lao tới, ngậm hàm, mồi biến mất, lùi về
    const { world, now, run } = ctx, st = world.__boi; for (const c of now ? [...moiHet(), dat('giapdau', GP, GG)] : []) run(c); if (now) { st.be = 0; st.mo = st.moT = 5; return; } run(['put', 'giapdau', GM([0.040, 0, 0]), [0, GG, 0], 260, 0]);
    ctx.later(240, () => { st.be = 0; st.mo = 30; st.moT = -1; for (const c of moiHet()) run(c); run(['emit', 'bubbles', MM[0], { n: 16, area: [0.15, 0.12, 0.1], co: 2.2 }]); run(['fx', MM[0]]); }); ctx.later(620, () => { st.moT = 9; run(['put', 'giapdau', GP, [0, GG, 0], 800, 0]); }); ctx.later(950, () => { st.moT = 0; }); ctx.later(1250, () => { st.moT = 5; });
  },
  ngua(ctx, g, neo = 0) { const st = ctx.world.__boi; if (!st) return; st.ngua = g; st.neo = neo; if (ctx.now) st.nguaK = g; },      // cá miệng tròn ngửa mình đón mồi
  hut(ctx, ms = 700) { const st = ctx.world.__boi; if (st && !ctx.now) st.hut = performance.now() / 1000 + ms / 1000; },
  quay(ctx, k, ms = 1200) { const c = ctx.world.__boi?.c[k]; if (c && !ctx.now) c.quay = performance.now() / 1000 + ms / 1000; },      // quẫy đuôi
  yen(ctx, k) { const st = ctx.world.__boi; if (st) st.yen = k; },
  // mẩu thức ăn bị hút thẳng vào miệng tròn
  hutMau(ctx, k, tu, ms = 900) { const { world, now, run } = ctx, e = world.props[k]; if (now) { e.enabled = false; return; } e.__touched = true; e.__anim = null; e.enabled = true; e.setPosition(...tu); e.setLocalScale(1, 1, 1); calls.hut(ctx, ms + 300); world.tween(ms, (u) => { const m = world.P.node('catron/mieng').getPosition(), q = u * u * u, s = Math.max(0.02, 1 - 0.75 * q); e.setPosition(tu[0] + (m.x - tu[0]) * q, tu[1] + (m.y - tu[1]) * q + 0.03 * Math.sin(u * 9), tu[2] + (m.z - tu[2]) * q); e.setLocalScale(s, s, s); if (u >= 1) { e.enabled = false; run(['emit', 'bubbles', [m.x, m.y, m.z], { n: 3, area: [0.04, 0.03, 0.02], co: 1.2 }]); } }); },
  // Tích-ta-a-lích: chống từng vây, đuôi lượn, ngẩng đầu. dau = góc ngẩng, bo = 1 thì tự bước đều
  tik(ctx, dau = 4, bo = 0) {
    const { world } = ctx, st = world.__tik ||= { d: 4, a: 0, b: 0, tA: -9, tB: -9 }; st.dich = dau; st.bo = bo; if (ctx.now) st.d = dau; if (st.chay) return; st.chay = true; const n = {}, tim = () => { for (const b of ['root', 'than', 'k1', 'k2', 'k3', 'duoi', 'co', 'dau', 'vaiA', 'banA', 'hongA', 'vaiB', 'banB', 'hongB']) n[b] = world.P.node(`tik/${b}`); return n.root && n.hongB; };
    lop((dt) => {
      if (!world.props.tik.enabled || !(n.hongB || tim())) return; const t = performance.now() / 1000; st.d += (st.dich - st.d) * (1 - Math.exp(-Math.min(dt, 0.06) * 4)); if (st.bo) { const u = (t / 0.62) % 2; if (u < 1 && t - st.tA > 0.9) st.tA = t; if (u >= 1 && t - st.tB > 0.9) st.tB = t; }
      const nhip = (t0) => { const u = (t - t0) / 0.62; return u < 0 || u > 1 ? [0, 0] : u < 0.38 ? [Math.sin(u / 0.38 * Math.PI / 2), Math.sin(u / 0.38 * Math.PI)] : [Math.cos((u - 0.38) / 0.62 * Math.PI / 2), 0]; }, [a, na] = nhip(st.tA), [b, nb] = nhip(st.tB), nga = st.d / 30;
      n.vaiA.setLocalEulerAngles(-22 * na + 7 * nga, 34 * a - 6, 0); n.banA.setLocalEulerAngles(16 * na - 7 * nga, -20 * a, 0); n.vaiB.setLocalEulerAngles(22 * nb - 7 * nga, -34 * b + 6, 0); n.banB.setLocalEulerAngles(-16 * nb + 7 * nga, 20 * b, 0); n.hongA.setLocalEulerAngles(0, 16 * b, 0); n.hongB.setLocalEulerAngles(0, -16 * a, 0);
      n.root.setLocalEulerAngles(4 * (nb - na), 5 * (a - b), 3.2 * nga); n.root.setLocalPosition(0, 0.0035 * (na + nb) + 0.004 * nga, 0); n.co.setLocalEulerAngles(0, 6 * (b - a) + 5 * Math.sin(t * 0.7), st.d * 0.55 + 1.5 * Math.sin(t * 1.6)); n.dau.setLocalEulerAngles(0, 5 * Math.sin(t * 0.7 - 0.5), st.d * 0.45);
      [['k1', 3, 0.4], ['k2', 6, 1.1], ['k3', 9, 1.8], ['duoi', 13, 2.5]].forEach(([k, g, ph]) => n[k].setLocalEulerAngles(0, g * Math.sin(t * 1.9 - ph) - 7 * (a - b) * g / 9, -1.2 * nga));
    });
  },
  chong(ctx) { const { world, now, run } = ctx, st = world.__tik; if (!st || now) return; st.l = !st.l; st[st.l ? 'tB' : 'tA'] = performance.now() / 1000; const p = world.P.node(st.l ? 'tik/banB' : 'tik/banA').getPosition(); run(['emit', 'sand', [p.x, 0.10, p.z + 0.05], { n: 9, area: [0.14, 0.02, 0.08], co: 1.2 }]); },
};

export const CHAPTER_SCRIPT = {
  n: 12, id: 'traidat-ch12', v: 1, icon: '🐟',
  cast: [], calls, dress: [],
  moods: {
    biensau: { rays: 0.65, tint: [0.78, 0.89, 1.0], k: 1.08, ambient: [0.17, 0.22, 0.34] }, bien: { rays: 0.8, tint: [0.97, 1.0, 1.0], k: 1.12 },
    bienchieu: { rays: 0.75, tint: [1.0, 0.985, 0.93], sun: '#ffeabc', k: 1.13, ambient: [0.25, 0.18, 0.21], clear: [0.66, 0.74, 0.86], fog: '#d2dcc4', fs: 8, fe: 40, sky: ['#fff2c0', '#f2e6c4', '#d4d8d4', '#b4c8e0', '#a4b8dc'] },
  },
  props: {
    ...doChung({ mtg: MAY, zone: 'a', yaw: -16 }),
    ...Object.fromEntries(['la', 'lb', 'lc'].flatMap((k, z) => [1, 2].map((i) => [k + i, { model: 'luoi', zone: 'abc'[z], at: [[A + 0.4, B, C - 1.0][z], 0.034 + 0.008 * i, -1.35], rot: [0, i === 2 ? 180 : 0, 0], thoang: true }]))),
    catron: { zone: 'a', at: F1, rot: [0, G1, 0], scale: S1, hidden: true, thoang: true }, catron2: { zone: 'a', at: F2, rot: [0, G2, 0], scale: 2.3, hidden: true, thoang: true },
    ...Object.fromEntries([['c3', 'catron2', 1.9], ['c4', 'catron', 1.8], ['c5', 'catron2', 1.7]].map(([k, model, scale]) => [k, { model, zone: 'a', at: [A, 2.5, -4], scale, hidden: true, thoang: true }])),
    neo: { model: 'vetnuoc', zone: 'a', at: NEO, hidden: true, thoang: true }, ...Object.fromEntries(MOI.map((k) => [k, { model: 'moi', zone: 'a', at: [A - 1.4, 2.3, -1.2], hidden: true, thoang: true }])),
    giapdau: { zone: 'b', at: GP, rot: [0, GG, 0], scale: GS, hidden: true, thoang: true }, vooc: { zone: 'b', at: MM[0], hidden: true, thoang: true }, tomnho: { zone: 'b', at: MM[1], hidden: true, thoang: true }, mau6: { model: 'moi', zone: 'b', at: MM[2], hidden: true, thoang: true },
    camang: { zone: 'b', at: KP, rot: [0, KG, 0], scale: KS, hidden: true, thoang: true }, mangca: { zone: 'b', at: KP, rot: [0, KG, 0], scale: KS, hidden: true, thoang: true }, giot: { zone: 'b', at: DUONG[0], hidden: true, thoang: true }, nholam: { zone: 'b', at: [B + 0.95, 1.95, -1.0], hidden: true, thoang: true },
    ...Object.fromEntries([1, 2, 3, 4, 5, 6, 7].map((i) => [`vn${i}`, { model: 'vetnuoc', zone: 'b', at: DUONG[i], hidden: true, thoang: true }])),
    cv1: { model: 'cavay', zone: 'b', at: [B - 2, 2.5, -3.5], scale: 3.0, hidden: true, thoang: true }, cv2: { model: 'cavay', zone: 'b', at: [B + 3, 2.5, -3.5], scale: 2.5, hidden: true, thoang: true },
    ...Object.fromEntries([1, 2, 3, 4, 5, 6, 7, 8, 9].map((i) => [`n${i}`, { model: 'canho', zone: 'b', at: [B, 2.8, -4], scale: 1.55 + 0.12 * (i % 3), hidden: true, thoang: true }])),
    tik: { zone: 'c', at: TK(0), rot: [0, TG, 0], scale: TS },
    tem: { zone: 'c', at: [C, 1.4, 0], hidden: true },
  },
  scenes: [
    // ═════ trang 1 · đồi cát xanh thẫm, những chú cá đầu tiên
    { zone: 'a', light: 'biensau', title: 'Cách đây khoảng 500 triệu năm',
      camera: ha(chan(A + 1.0, 7.0, { zt: -1.6, pitch: 2.5 }), 0.18), close: chan(A + 1.35, 3.6),
      startActors: { com: { x: A + 0.62, z: -0.42, yaw: -34 }, ti: { x: A + 2.06, z: -0.34, yaw: -24 }, lichnho: { x: A + 1.34, z: -0.70, yaw: -18 }, sao: { x: A + 1.70, y: 1.40, z: -0.95, yaw: -20 } },
      setup: [['call', 'nang'], ['call', 'boi', 'a'], ['call', 'yen', 0], ['size', 'catron', 1, 0], ['hide', 'catron'], ['hide', 'catron2'], ...moiCat(), ...bongDat(...BA, CO), ['hide', 'cong'], ...botA()],
      cham: [{ goc: 't1.c1', at: 'catron', d: [0.15, 0.05, 0.1], tu: 2, den: 9 }, { goc: 't1.c2', at: 'lichnho', d: [0, 0.42, 0], tu: 2, den: 8 }, { goc: 't1.c3', at: 'sao', d: [0, 0.3, 0], tu: 1, den: 8 }],
      beats: [
        { goc: 't1.l1', do: [...bongDat(...BA, [2.1, 1.6, 2.1]), ['hide', 'mtg'], ...congMo(A + 1.35, -1.6, 0, 800), ...[['com', 0.98, -1.25], ['lichnho', 1.35, -1.45], ['ti', 1.74, -1.25]].map(([id, x, z]) => ['enter', id, [A + x, z], [A + x, 2]]), ['enter', 'sao', [A + 1.4, -1.3], [A + 1.4, 2]],
          ['put', 'mtg', [A + 7.4, 4.2, -3.0], [0, -22, -12], 0, 0], ['delay', 250, ['show', 'mtg']], ['delay', 270, ['put', 'mtg', MAY, [0, -16, 0], 2600, 0]], ...[500, 950, 1400, 1850, 2300].map((t, i) => ['delay', t, ['emit', 'bubbles', [A + 6.9 - i * 0.56, 3.8 - i * 0.75, -2.4], { n: 12, area: [0.6, 0.2, 0.5], co: 2.6 }]]), ['delay', 2800, ['emit', 'sand', [MAY[0], 0.05, -1.2], { n: 24, area: [1.0, 0.03, 0.2], co: 1.6 }]], ...sau(3100, ...kimQuay(4, 2400)),
          ...sau(1300, ['walk', 'com', [A + 0.62, -0.42], [A + 0.8, 2], 1.4]), ...sau(1700, ['walk', 'ti', [A + 2.06, -0.34], [A + 1.8, 2], 1.3]), ...sau(2000, ['walk', 'lichnho', [A + 1.34, -0.70], [A + 1.2, 2], 1.2]), ...sau(1400, ['fly', 'sao', [A + 1.70, 1.40, -0.95], [A + 1.4, 2], 1.3]), ...sau(3400, ...congDong(600)), ...sau(4100, ['size', 'bong', CO, 800, [2.1, 1.6, 2.1]])] },
        { goc: 't1.l2', focus: chan(A + 0.1, 5.3, { zt: -1.3, pitch: 2, yaw: 4 }), do: [['hide', 'cong'], ...bongDat(...BA, CO), ['show', 'mtg'], ['put', 'mtg', MAY, [0, -16, 0], 0, 0], ['show', 'catron'], dat('catron', [A - 5.6, 1.75, -2.9], -14), ['delay', 60, ['put', 'catron', F1, [0, G1, 0], 4200, 0]], ['show', 'catron2'], dat('catron2', [A - 7.2, 2.3, -3.3], -12), ['delay', 60, ['put', 'catron2', F2, [0, G2, 0], 4800, 0]], noi('sao', [A - 0.4, 1.2], 'cheer'), ...sau(1900, noi('sao', [A - 1.4, 0.2], 'pointAt')), im('com', [A - 1.4, -0.4], 'gasp'), im('ti', [A - 1, 0.6]), im('lichnho', [A, 0.8])] },
        { goc: 't1.l3', focus: chan(A - 0.05, 3.9, { zt: -0.9, pitch: 3, yaw: 3 }), do: [...caDau(), ['walk', 'lichnho', [A + 0.02, -0.72], [A - 0.6, 1.6], 1.4], ...sau(1300, noi('lichnho', [A + 0.1, 2.2], 'holdShow')), ...sau(3000, noi('lichnho', [A - 1.2, 0.6], 'pointAt')), im('com', [A - 1.2, 0]), im('ti', [A - 0.8, 0.6]), ['delay', 300, ['put', 'catron', [F1[0] - 0.12, 1.15, F1[2]], [0, G1, 0], 2600, 0]]] },
        { goc: 't1.l4', focus: chan(A + 0.10, 3.8, { zt: -0.85, pitch: 2, yaw: 9 }), do: [dat('catron', [A - 1.25, 1.00, -1.00], -38, 900), ['walk', 'lichnho', [A + 1.34, -0.70], [A, 1], 1.5], ['walk', 'com', [A + 0.20, -0.40], [A - 0.6, 1.0], 0.9], ...sau(900, noi('com', [A - 0.5, 1.5], 'gasp')), ...sau(2300, noi('com', [A - 1.0, 0.6], 'pointAt')), ['call', 'hut', 3500]] },
        { goc: 't1.l5', focus: chan(A - 0.35, 3.8, { zt: -0.85, pitch: 1, yaw: -4 }), do: [dat('catron', [A - 1.35, 1.02, -1.05], -44, 900), ['walk', 'com', [A + 1.15, -0.34], [A, 1], 1.5], ['walk', 'lichnho', [A + 0.10, -0.52], [A - 0.4, 1.6], 1.5], ...sau(1300, noi('lichnho', [A - 0.4, 1.9], 'holdShow')), ['call', 'hut', 4500]] },
        { goc: 't1.l6', focus: chan(A - 0.55, 4.1, { zt: -0.9, pitch: 3, yaw: 3 }), do: [dat('catron', NEO, -34, 700), ['size', 'catron', 1, 0], noi('lichnho', [A - 0.5, 1.9], 'holdShow'), ...sau(2000, noi('lichnho', [A - 1, 0.8], 'pointAt')), im('com', [A - 0.6, 1]), im('ti', [A - 0.4, 1]), ...moiCat(), ['put', 'neo', NEO, [0, 0, 0], 0, 0], ['delay', 720, ['show', 'neo']], ['delay', 720, ['call', 'ngua', 58, 1]]],
          interactive: { type: 'hung', hint: '🐟 Đẩy chú cá ra hút mẩu thức ăn', ro: 'neo', tai: NEO, x: [A - 2.35, A - 0.72], mieng: 0.36, rong: 0.30, ban: 0.06, roiMs: 2100, size: 130, focus: chan(A - 0.70, 4.7, { zt: -1.0, pitch: 3 }), o: [[0.02, 0.24, 0], [-0.02, 0.24, 0.01], [0, 0.23, 0], [0.01, 0.24, -0.01], [0, 0.24, 0]], roi: [-1.15, -2.05, -1.45, -0.95, -1.8].map((x, i) => ({ prop: MOI[i], tu: [A + x, 2.20, -1.2] })),
            each: [['call', 'hut', 700]], onHung: (n, api) => { api.run(['size', MOI[n - 1], 0.02, 380, 1]); api.run(['size', 'catron', 1 + 0.045 * n, 420, 1 + 0.045 * (n - 1)]); api.run(['emit', 'bubbles', { at: 'neo', d: [0, 0.4, 0.1] }, { n: 5, area: [0.06, 0.03, 0.03], co: 1.5 }]); },
            onDone: [...MOI.map((k) => ['hide', k]), ['hide', 'neo'], ['size', 'catron', 1.225, 0], ['call', 'ngua', 0, 0], dat('catron', F1, G1, 700), ['call', 'quay', 'catron', 1400], im('com', [A - 0.2, 1.8], 'clap'), im('ti', [A + 0.8, 2], 'cheer'), im('sao', [A + 0.6, 2], 'cheer')] } },
        { goc: 't1.l7', focus: chan(A + 1.35, 3.3, { yaw: -4 }), do: [['call', 'ngua', 0, 0], ...moiCat(), ...caDau(), ['size', 'catron', 1.225, 0], ['walk', 'lichnho', [A + 1.20, -0.72], [A + 1.6, 1.6], 1.4], ['walk', 'com', [A + 0.52, -0.40], [A + 1.6, 1.4], 1.0], ['walk', 'ti', [A + 1.92, -0.24], [A + 1.6, 2.2], 0.9], ...sau(500, noi('ti', [A + 1.6, 2.2], 'gasp')), ...sau(2200, noi('ti', [A + 1.2, 1.2], 'holdShow'))] },
        { goc: 't1.l8', focus: chan(A + 0.1, 4.0, { zt: -0.9, pitch: 3, yaw: 3 }), do: [...caDau(), noi('lichnho', [A + 1.5, 2.2], 'wave'), ...sau(2400, noi('lichnho', [A - 0.6, 1.2], 'pointAt')), im('com', [A + 1.1, 1.4]), im('ti', [A + 1, 1.4], 'cheer'), ...[[0.58, 0.20, 0.3], [0.70, 0.02, 0.28], [0.60, -0.15, 0.32]].map(([x, y, z], i) => ['delay', 2600 + i * 900, ['call', 'hutMau', MOI[i], [F1[0] + x, F1[1] + y, F1[2] + z], 900]])] },
        { goc: 't1.l9', focus: chan(A + 0.35, 5.7, { zt: -1.4, pitch: 2, yaw: 3 }), do: [...moiCat(), ['call', 'boi', 'a', 1], ['walk', 'com', [A + 0.50, -0.34], [A - 0.4, 1.6], 0.8], noi('com', [A + 0.2, 2.2], 'wave'), ...sau(2100, noi('com', [A - 0.8, 0.4], 'wave')), ['walk', 'ti', [A + 2.06, -0.34], [A, 1], 0.8], im('lichnho', [A - 0.2, 1.4], 'clap'), im('sao', [A + 0.4, 1.6], 'cheer')] },
      ] },
    // ═════ trang 2 · rạn đá nhiều bậc, cá giáp đầu
    { zone: 'b', light: 'bien', title: 'Cá có hàm', travelMs: 5000,
      camera: ha(chan(B - 0.45, 7.0, { zt: -1.9, pitch: 1.5 }), 0.20), close: chan(B - 2.35, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: B - 1.62, z: -0.44, yaw: 30 }, ti: { x: B - 3.06, z: -0.34, yaw: 26 }, lichnho: { x: B - 2.34, z: -0.70, yaw: 18 }, sao: { x: B - 2.70, y: 1.42, z: -0.95, yaw: 20 } },
      setup: [['call', 'nang'], ['call', 'boi', 'b'], ['call', 'yen', 0], ['hide', 'cong'], ['hide', 'catron'], ['hide', 'catron2'], ['hide', 'camang'], ['hide', 'mangca'], ['hide', 'nholam'], ['hide', 'giot'], ['show', 'giapdau'], dat('giapdau', [B + 0.4, 3.0, -12.5], -100), ...moiHet(), ...bongDat(...BB, CO), ...botB()],
      cham: [{ goc: 't2.c1', at: 'giapdau/dau', tu: 2, den: 8 }, { goc: 't2.c2', at: 'ti', d: [0, 0.42, 0], tu: 3, den: 8 }, { goc: 't2.c3', at: 'giapdau/ham', d: [0, -0.1, 0], tu: 6, den: 8 }],
      beats: [
        { goc: 't2.l1', do: [['delay', 200, ['put', 'giapdau', [B + 1.1, 2.2, -5.6], [0, -112, 0], 2800, 0]], ['delay', 3050, ['put', 'giapdau', GP, [0, GG, 0], 2100, 0]], im('com', [B, -1]), im('ti', [B - 1, -0.6]), im('lichnho', [B - 1, 0.6]), im('sao', [B - 1, 0.4])] },
        { goc: 't2.l2', focus: chan(B - 0.55, 5.2, { zt: -1.4, pitch: 1, yaw: -3 }), do: [dat('giapdau', GP, GG), ['call', 'ham', 26], ['delay', 3200, ['call', 'ham', 8]], noi('com', [B - 1.0, 2.0], 'gasp'), ...sau(2000, noi('com', [B - 0.4, 0.4], 'pointAt')), im('ti', [B - 1, 0.4], 'gasp'), im('lichnho', [B - 1.4, 1])] },
        { goc: 't2.l3', focus: chan(B - 2.55, 3.1, { yaw: 4 }), do: [['call', 'ham', 5], ['walk', 'ti', [B - 3.00, -0.24], [B - 2.7, 2.2], 0.8], noi('ti', [B - 2.6, 2.2], 'gasp'), ...sau(1700, noi('ti', [B - 2.0, 1.0])), im('lichnho', [B - 3.0, 1.0]), im('com', [B - 2.8, 1.2])] },
        { goc: 't2.l4', focus: chan(B - 1.15, 4.5, { zt: -1.1, pitch: 2, yaw: -3 }), do: [noi('lichnho', [B - 2.2, 2.2], 'wave'), ...sau(2600, noi('lichnho', [B - 1.4, 1.2], 'pointAt')), ['delay', 400, ['put', 'giapdau', [B + 0.92, 1.32, -2.05], [0, GG, 0], 1700, 0]], ['delay', 2100, ['glow', 'bong', 0.5, 200, 0, '#9fe6ff']], ['delay', 2100, ['emit', 'ring', [B - 0.66, 1.1, -0.9], { n: 3, co: 2 }]], ['delay', 2400, ['glow', 'bong', 0, 900, 0.5, '#9fe6ff']], ['delay', 2500, ['put', 'giapdau', GP, [0, GG, 0], 2200, 0]], ...sau(2200, im('ti', [B - 1.6, 1.4], 'cheer')), im('com', [B - 1, 0.4])] },
        { goc: 't2.l5', focus: khung(B + 1.50, 1.36, -2.3, 3.3, 2, -6), do: [dat('giapdau', GP, GG), ['call', 'ham', 5], noi('lichnho', [B - 1.6, 1.8], 'holdShow'), ['delay', 500, ['put', 'giapdau', GP, [0, GG + 16, 0], 1900, 0]], ['delay', 2600, ['put', 'giapdau', GP, [0, GG, 0], 1900, 0]], ['delay', 1200, ['emit', 'sparkle', GM([0.11, 0.07, -0.05]), { n: 14, area: [0.6, 0.3, 0.1] }]], im('com', [B - 0.6, 1])] },
        { goc: 't2.l6', focus: chan(B - 0.85, 4.7, { zt: -1.2, pitch: 2, yaw: -3 }), do: [dat('giapdau', GP, GG), ['fly', 'sao', [B - 1.24, 1.62, -0.98], [B - 0.6, 1.4], 1.0], noi('sao', [B - 0.8, 1.9], 'cheer'), ...sau(2000, noi('sao', [B - 0.2, 0.4], 'pointAt')), ...[500, 1600, 2700].flatMap((t) => [['delay', t, ['call', 'ham', 28]], ['delay', t + 520, ['call', 'ham', 3]]]), im('com', [B - 0.8, 0.6]), im('ti', [B - 1, 0.6]), im('lichnho', [B - 1.2, 0.8])] },
        { goc: 't2.l7', focus: chan(B - 0.75, 4.8, { zt: -1.2, pitch: 2, yaw: -3 }), do: [dat('giapdau', GP, GG), ['call', 'ham', 2], ...moiHien(), ['fx', MM[0]], ['fly', 'sao', [B - 2.70, 1.42, -0.95], [B - 1.4, 1.4], 1.0], noi('lichnho', [B - 2.0, 2.2], 'holdShow'), ...sau(2300, noi('lichnho', [B - 1.0, 1.0], 'pointAt')), im('com', [B - 0.6, 0.6]), im('ti', [B - 0.8, 0.8])],
          interactive: { type: 'slider', hint: '🦈 Kéo cho bạn cá há hàm ra', from: '🤐', to: '😮', goal: 0.95, settleMs: 1500, xem: '😋 Ngoạm rồi kìa!', focus: khung(B + 1.25, 1.48, -2.2, 3.3, 2, -4), drive: [['turn', 'giapdau/ham', [0, 0, -32], [0, 0, 0]], ['turn', 'giapdau/dau', [0, 0, 10], [0, 0, 0]]],
            steps: [{ at: 0.02, do: [['call', 'be', 1]] }, { at: 0.5, do: [['emit', 'bubbles', GM([0.17, 0, 0.02]), { n: 8, area: [0.1, 0.05, 0.05], co: 1.8 }]] }, { at: 0.94, do: [['call', 'ngoam'], im('com', [B - 1.0, 1.8], 'clap'), im('ti', [B - 2.2, 2], 'cheer'), im('sao', [B - 2, 2], 'cheer')] }],
            onDone: [...moiHet(), ['call', 'be', 0], im('com', [B - 1.2, 2], 'clap'), im('ti', [B - 2.4, 2], 'cheer')] } },
        { goc: 't2.l8', focus: ha(chan(B - 0.45, 6.0, { zt: -1.6, pitch: 1, yaw: 2 }), 0.03), do: [['call', 'be', 0], ...moiHet(), dat('giapdau', GP, GG), ['delay', 300, ['put', 'giapdau', [B + 1.35, 1.75, -2.9], [0, GG + 24, 0], 2200, 0]], ['delay', 2700, ['put', 'giapdau', [B + 1.2, 1.65, -2.7], [0, GG, 0], 2200, 0]], noi('com', [B - 1.2, 2.2], 'cheer'), ...sau(2200, noi('com', [B - 0.4, 0.6], 'wave')), im('ti', [B - 1.6, 1.4], 'clap'), im('lichnho', [B - 1.6, 1.6], 'clap'), im('sao', [B - 1.4, 1.4], 'cheer')] },
      ] },
    // ═════ trang 3 · biển đầy cá, cá thở bằng mang
    { zone: 'b', light: 'bien', title: 'Kỷ của loài cá', travelMs: 2200,
      camera: ha(chan(B + 0.65, 7.3, { zt: -1.9, pitch: 0.5 }), 0.20), close: chan(B + 2.35, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: B + 1.62, z: -0.42, yaw: -30 }, ti: { x: B + 3.06, z: -0.34, yaw: -26 }, lichnho: { x: B + 2.34, z: -0.70, yaw: -18 }, sao: { x: B + 2.70, y: 1.42, z: -0.95, yaw: -20 } },
      setup: [['call', 'nang'], ['call', 'boi', 'k'], ['call', 'yen', 0], ['hide', 'cong'], ...moiHet(), ['show', 'giapdau'], ['show', 'camang'], ['show', 'mangca'], dat('camang', [B - 4.6, 1.7, -2.5], -8), ...mangNhat(), ['hide', 'giot'], ['hide', 'nholam'], ...[1, 2, 3, 4, 5, 6, 7].map((i) => ['hide', `vn${i}`]), ...bongDat(...BT, CO), ...botB()],
      cham: [{ goc: 't3.c1', at: 'mangca', d: [-0.05, 0, 0.3], tu: 4, den: 10 }, { goc: 't3.c2', at: 'com', d: [0, 0.42, 0], tu: 1, den: 10 }, { goc: 't3.c3', at: 'cv2', tu: 1, den: 4 }],
      beats: [
        { goc: 't3.l1', do: [['delay', 300, ['put', 'camang', [B - 2.2, 1.35, -2.0], [0, -14, 0], 5200, 0]], im('com', [B + 0.4, 0.4], 'cheer'), im('ti', [B + 1, 0.6], 'gasp'), im('lichnho', [B + 1, 1]), im('sao', [B + 1.2, 1])] },
        { goc: 't3.l2', focus: chan(B + 1.45, 4.3, { zt: -1.0, pitch: 1, yaw: -3 }), do: [dat('camang', KP, KG, 2600), noi('lichnho', [B + 2.1, 2.2], 'holdShow'), ...sau(2600, noi('lichnho', [B + 0.8, 1.0], 'pointAt')), im('com', [B + 2.3, 1.2]), im('ti', [B + 2.3, 1.2])] },
        { goc: 't3.l3', focus: ha(chan(B + 0.85, 6.5, { zt: -1.8, pitch: -3, yaw: 3 }), -0.05), do: [dat('camang', KP, KG), ['delay', 100, ['put', 'camang', [B - 1.1, 1.5, -1.7], [0, KG, 0], 3000, 0]], noi('lichnho', [B + 1.6, 2.0], 'wave'), im('com', [B + 0.8, -1.4]), im('ti', [B + 2, -1], 'pointAt'), im('sao', [B + 2, 1.2], 'cheer')] },
        { goc: 't3.l4', focus: chan(B + 0.75, 4.1, { zt: -0.9, pitch: 2, yaw: 4 }), do: [dat('camang', KP, KG, 1200), ['walk', 'com', [B + 1.34, -0.36], [B + 0.8, 1.8], 0.8], ...sau(600, noi('com', [B + 1.2, 2.2], 'holdShow')), ...sau(2600, noi('com', [B + 2.2, 0.8])), im('lichnho', [B + 1.5, 1.2]), im('ti', [B + 1.4, 1.2])] },
        { goc: 't3.l5', focus: chan(B + 0.55, 4.3, { zt: -0.9, pitch: 2, yaw: 6 }), do: [dat('camang', KP, KG), ['walk', 'com', [B + 2.02, -0.28], [B + 1, 1], 1.0], ['walk', 'lichnho', [B + 1.08, -0.60], [B + 0.4, 1.4], 1.4], ...sau(1300, noi('lichnho', [B + 0.6, 1.8], 'holdShow')), ...sau(2600, noi('lichnho', [B, 0.6], 'pointAt')), ['delay', 2400, ['glow', 'mangca', 0.45, 500, 0, '#ff5468']], ['delay', 2400, ['size', 'mangca/do', 1.0, 500, 0.72]], ['delay', 4200, ['glow', 'mangca', 0, 700, 0.45, '#ff5468']], ['delay', 4200, ['size', 'mangca/do', 0.72, 700, 1.0]]] },
        { goc: 't3.l6', focus: chan(B + 2.25, 3.4, { yaw: -4 }), do: [...mangNhat(), ['walk', 'lichnho', [B + 1.38, -0.72], [B + 2.4, 1.2], 1.2], ['walk', 'ti', [B + 2.74, -0.26], [B + 2.4, 2.2], 0.9], ...sau(500, noi('ti', [B + 2.4, 2.2], 'holdShow')), ...sau(2300, noi('ti', [B + 1.6, 0.8])), im('com', [B + 2.6, 1.2])] },
        { goc: 't3.l7', focus: chan(B + 0.35, 4.3, { zt: -0.9, pitch: 2, yaw: 3 }), do: [dat('camang', KP, KG), ['call', 'yen', 'camang'], ...mangNhat(), ['show', 'giot'], dat('giot', DUONG[0], 0), ['size', 'giot', 1, 500, 0.05], ['fx', DUONG[0]], ...[1, 2, 3, 4, 5, 6, 7].flatMap((i) => [['show', `vn${i}`], ['size', `vn${i}`, 1, 300, 0.1]]), noi('lichnho', [B + 1.0, 2.0], 'holdShow'), ...sau(2300, noi('lichnho', [B + 0.2, 0.8], 'pointAt')), im('com', [B + 0.6, 0.8]), im('ti', [B + 1, 1])],
          interactive: { type: 'path', hint: '💧 Dẫn giọt ôxy chảy qua mang cá', prop: 'giot', path: DUONG, grab: [0, 0, 0], size: 92, tol: 84, helpMs: 3600, focus: khung(KP[0] - 0.32, 1.22, -1.2, 2.75, 3, 0), beads: [1, 2, 3, 4, 5, 6, 7].map((i) => `vn${i}`), drive: [['size', 'mangca/do', [1.02, 1.02, 1.02], [0.72, 0.72, 0.72]], ['glow', 'mangca', 0.5, 0, '#ff5468']], during: [['emit', 'bubbles', 'giot', { n: 2, area: [0.04, 0.03, 0.02], co: 1.1 }]], duringMs: 280,
            onDone: [['hide', 'giot'], ...[1, 2, 3, 4, 5, 6, 7].map((i) => ['hide', `vn${i}`]), ...mangDo(), ['fx', DUONG[4]], ['call', 'yen', 0], ['call', 'quay', 'camang', 1700], ['emit', 'bubbles', DUONG[6], { n: 12, area: [0.1, 0.08, 0.04], co: 1.8 }], im('com', [B + 0.6, 1.8], 'clap'), im('ti', [B + 1.8, 2], 'cheer'), im('sao', [B + 1.6, 2], 'cheer')] } },
        { goc: 't3.l8', focus: chan(B + 1.15, 4.0, { zt: -0.9, pitch: 2, yaw: -2 }), do: [['call', 'yen', 0], ['hide', 'giot'], ...mangDo(1.0), ['glow', 'mangca', 0.15, 0, 0, '#ff5468'], ['show', 'nholam'], ['put', 'nholam', [B + 0.38, 1.55, -1.05], [0, 0, 0], 0, 0], ['size', 'nholam', 1, 700, 0.05], ...[0, 1, 2, 3].map((i) => ['delay', 1100 + i * 800, ['emit', 'bubbles', [B + 0.38, 1.8, -0.9], { n: 6, area: [0.25, 0.05, 0.05], co: 1.7 }]]), noi('lichnho', [B + 1.2, 2.2], 'holdShow'), ...sau(2200, noi('lichnho', [B + 0.5, 0.6], 'pointAt')), im('com', [B + 0.6, 0.4]), im('ti', [B + 1, 0.6])] },
        { goc: 't3.l9', focus: chan(B + 1.20, 4.0, { zt: -0.9, pitch: 1, yaw: 3 }), do: [['show', 'nholam'], ['size', 'nholam', 1, 0], ['delay', 500, ['put', 'nholam', [B + 0.38, 1.72, -1.05], [0, 0, 8], 1500, 0]], ['delay', 2100, ['put', 'nholam', [B + 0.38, 1.55, -1.05], [0, 0, -6], 1500, 0]], ['fly', 'sao', [B + 1.98, 1.44, -0.70], [B + 1.2, 1.6], 1.0], noi('sao', [B + 1.4, 2.0], 'cheer'), ...sau(2200, noi('sao', [B + 0.8, 0.6], 'wave')), ['delay', 600, ['emit', 'star', [B + 1.9, 1.7, -0.5], { n: 8, area: [0.3, 0.2, 0.05], co: 1 }]], im('com', [B + 0.6, 1], 'wave'), im('lichnho', [B + 0.8, 1], 'clap'), im('ti', [B + 1, 1], 'wave')] },
        { goc: 't3.l10', focus: chan(B + 0.85, 4.6, { zt: -1.0, pitch: 2, yaw: 3 }), do: [['size', 'nholam', 0.03, 500, 1], ['delay', 520, ['hide', 'nholam']], ['fly', 'sao', [B + 2.70, 1.42, -0.95], [B + 1.4, 1.6], 1.0], dat('camang', [B - 0.62, 1.12, -1.20], KG - 6, 1800), ['walk', 'com', [B + 1.90, -0.26], [B + 1.4, 2.2], 0.9], noi('com', [B + 1.5, 2.2], 'holdShow'), ...sau(2200, noi('com', [B + 0.8, 1.0], 'cheer')), im('lichnho', [B + 1.9, 1.2], 'wave'), im('ti', [B + 2, 1.4])] },
      ] },
    // ═════ trang 4 · bờ bùn nông, chú cá biết chống vây
    { zone: 'c', light: 'bienchieu', title: 'Chú cá biết chống vây', travelMs: 5600,
      camera: ha(chan(C - 1.05, 7.0, { zt: -1.6, pitch: 3 }), 0.22), close: chan(C - 2.6, 3.6),
      leave: [...bongThu(CO), ['hide', 'nholam']],
      startActors: { com: { x: C - 1.88, z: -0.44, yaw: 34 }, ti: { x: C - 3.32, z: -0.36, yaw: 24 }, lichnho: { x: C - 2.60, z: -0.70, yaw: 16 }, sao: { x: C - 2.96, y: 1.40, z: -0.95, yaw: 18 } },
      setup: [['call', 'nang'], ['call', 'boi', 'c'], ['call', 'tik', 4], ['hide', 'giapdau'], ['hide', 'camang'], ['hide', 'mangca'], ['hide', 'cong'], ['show', 'tik'], dat('tik', TK(0), TG), ['show', 'mtg'], ['size', 'mtg', 1, 0], ['put', 'mtg', MAYC, [0, 20, 0], 0, 0], ...bongDat(...BC, CO), ...catVo(), ['hide', 'bando'], ['hide', 'tem'], ...botC()],
      cham: [{ goc: 't4.c1', at: 'tik/dau', d: [0, 0.1, 0], tu: 2, den: 9 }, { goc: 't4.c2', at: 'ti', d: [0, 0.42, 0], tu: 1, den: 9 }, { goc: 't4.c3', at: 'sao', d: [0, 0.3, 0], tu: 1, den: 9 }],
      beats: [
        { goc: 't4.l1', do: [['put', 'mtg', [C - 8.2, 1.15, -2.4], [0, 26, 8], 0, 0], ['delay', 60, ['put', 'mtg', MAYC, [0, 20, 0], 2400, 0]], ['delay', 2400, ['emit', 'sand', [MAYC[0], 0.1, -1.0], { n: 20, area: [0.9, 0.03, 0.2], co: 1.5 }]], dat('tik', [C + 1.95, 0.27, -1.86], TG), ['call', 'tik', 6, 1], ['delay', 1200, dat('tik', TK(0), TG, 3600)], ['delay', 4900, ['call', 'tik', 8, 0]], im('com', [C, 0], 'pointAt'), im('ti', [C - 1, 0.4], 'gasp'), im('lichnho', [C - 1, 0.8]), im('sao', [C - 1, 0.6])] },
        { goc: 't4.l2', focus: chan(C - 0.55, 4.6, { zt: -1.0, pitch: 4, yaw: -3 }), do: [dat('tik', TK(0), TG), ['call', 'tik', 12, 0], noi('com', [C - 1.2, 2.0], 'gasp'), ...sau(2000, noi('com', [C - 0.4, 0.6], 'pointAt')), ...[600, 1500, 2400, 3300].map((t) => ['delay', t, ['call', 'chong']]), im('ti', [C - 0.8, 0.6]), im('lichnho', [C - 1, 0.8])] },
        { goc: 't4.l3', focus: khung(C + 1.05, 0.62, -1.3, 2.9, 9, -6), do: [['call', 'tik', 20, 0], noi('lichnho', [C - 1.6, 1.8], 'holdShow'), ...sau(2000, ['call', 'tik', 8, 0])] },
        { goc: 't4.l4', focus: chan(C - 2.35, 3.5, { yaw: 4, pitch: 3 }), do: [['call', 'tik', 8, 0], noi('lichnho', [C - 2.3, 2.2], 'wave'), ...sau(2200, noi('lichnho', [C - 2.0, 2.0], 'holdShow')), im('com', [C - 2.6, 1.0]), im('ti', [C - 2.6, 1.0])] },
        { goc: 't4.l5', focus: chan(C - 0.75, 4.8, { zt: -1.0, pitch: 4, yaw: -3 }), do: [dat('tik', TK(0), TG), ['call', 'tik', 6, 0], noi('lichnho', [C - 2.0, 2.2], 'holdShow'), ...sau(2400, noi('lichnho', [C - 1.0, 0.8], 'pointAt')), im('com', [C - 0.6, 0.4]), im('ti', [C - 0.8, 0.6])],
          interactive: { type: 'nhip', hint: '🐾 Gõ nhịp: chống trái, chống phải', at: { at: 'tik/than', d: [-0.1, 0.05, 0.1] }, so: 8, nhom: 2, size: 128, focus: khung(C + 1.05, 0.72, -1.2, 3.1, 9, 0), each: [['call', 'chong']], eachNhom: [1, 2, 3, 4].map((i) => [dat('tik', TK(i), TG, 620)]), onDone: [dat('tik', TK(4), TG, 200), ['call', 'tik', 26, 0], im('com', [C - 1.2, 1.8], 'clap'), im('ti', [C - 2.4, 2], 'cheer'), im('sao', [C - 2, 2], 'cheer')] } },
        { goc: 't4.l6', focus: chan(C - 2.75, 3.3, { yaw: 4 }), do: [dat('tik', TK(4), TG), ['call', 'tik', 14, 0], ['walk', 'ti', [C - 3.24, -0.26], [C - 3, 2.2], 0.8], noi('ti', [C - 2.9, 2.2], 'holdShow'), ...sau(1700, noi('ti', [C - 2.3, 1.0])), im('lichnho', [C - 3.2, 1.0]), im('com', [C - 3.0, 1.2])] },
        { goc: 't4.l7', focus: chan(C - 0.95, 4.6, { zt: -1.0, pitch: 4, yaw: -3 }), do: [dat('tik', TK(4), TG), ['call', 'tik', 6, 1], ['delay', 200, dat('tik', TK(5.4), TG, 2200)], ['delay', 2500, ['call', 'tik', 32, 0]], ...sau(3000, im('com', [C - 1.0, 1.0], 'gasp')), noi('lichnho', [C - 2.0, 2.2], 'holdShow'), ...sau(2600, noi('lichnho', [C - 1.2, 0.8], 'pointAt')), im('com', [C - 0.8, 0.4]), im('ti', [C - 1, 0.6])] },
        { goc: 't4.l8', focus: ha(chan(C - 0.45, 5.9, { zt: -1.5, pitch: 3, yaw: -3 }), 0.02), do: [dat('tik', TK(5.4), TG), ['call', 'tik', 28, 0], ['fly', 'sao', [C - 1.60, 1.52, -0.98], [C - 1, 1.4], 1.0], noi('sao', [C - 1.2, 1.9], 'cheer'), ...sau(2100, noi('sao', [C - 0.4, 0.4], 'pointAt')), im('com', [C - 0.8, 0.6], 'cheer'), im('lichnho', [C - 1.4, 0.8]), im('ti', [C - 1.2, 0.8])] },
        { goc: 't4.l9', focus: chan(C - 2.35, 3.6, { yaw: -4, pitch: 2 }), do: [['call', 'tik', 16, 0], ['fly', 'sao', [C - 2.96, 1.40, -0.95], [C - 2, 1.6], 1.0], ['walk', 'lichnho', [C - 2.56, -0.50], [C - 2.4, 2.2], 0.8], noi('lichnho', [C - 2.3, 2.2], 'holdShow'), ...sau(2700, noi('lichnho', [C - 1.4, 1.4], 'pointAt')), im('com', [C - 2.7, 1.2]), im('ti', [C - 2.4, 1.2])] },
        { goc: 't4.l10', focus: khung(C - 3.24, 0.74, -0.25, 2.1, 12, 4), do: [...ghiVo([C - 3.15, 2.2], 200), im('com', [C - 3.1, 1.0]), im('lichnho', [C - 3.1, 1.0])] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: chan(C - 2.5, 3.9, { pitch: 3 }), do: [...catVo(), dat('tik', [C + 1.75, 0.27, -1.75], TG, 2600), ['call', 'tik', 8, 0], im('com', [C - 2.2, 2.2], 'clap'), im('ti', [C - 2.9, 2.2]), im('lichnho', [C - 2.5, 2.2])], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: chan(C - 1.55, 4.5, { pitch: 3, zt: -0.3 }), do: [dat('tik', [C + 1.75, 0.27, -1.75], TG), ...banDo(12, [C - 0.62, 0.36, 0.30], { k: 0.95, yaw: -6 }), ...maySang(), ...sau(900, im('com', [C - 1.1, 1.8], 'cheer')), im('ti', [C - 2.4, 2.0], 'clap'), im('lichnho', [C - 1.8, 2.2], 'cheer'), ['fly', 'sao', [C - 2.50, 1.42, -0.85], [C - 1.8, 2.2], 1.2]] },
      ] },
  ],
};
