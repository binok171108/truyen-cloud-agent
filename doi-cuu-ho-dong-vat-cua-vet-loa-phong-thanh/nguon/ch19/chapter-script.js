// Chương 19 · Kangaroo không biết đi lùi? (chân như lò xo, đuôi chống khi đi chậm, giữ thăng bằng khi nhảy; rất khó đi lùi). Nguồn: facts/ch19.md
// Ba khu trên một lối đất đỏ: a trại đất đỏ có cối gió (x -12,5) · b bãi cát có vạch trắng (x 0) · c bệ đá trước bồn nước vẽ tranh (x 12,5)
import { tones, hisses } from '../shared/sfx.js';
const A = -12.5, B = 0, C = 12.5;
// ── KG: dáng của kangaroo tính theo xương thật (cùng số đo với src/animals.py) ─────────────────────────────
const RD = Math.PI / 180, cl = (v, a, b) => Math.max(a, Math.min(b, v)), lp = (a, b, t) => a + (b - a) * t, em = (t) => { t = cl(t, 0, 1); return t * t * (3 - 2 * t); };
const HIP = [-0.030, 0.150], KNEE = [0.045, 0.108], ANK = [-0.048, 0.028], BALL = [0.050, 0.011], THAN = [-0.016, 0.176], NGUC = [0.016, 0.214], SH = [0.046, 0.236], EL = [0.040, 0.194], WR = [0.074, 0.180];
const DU = [[-0.066, 0.124], [-0.108, 0.086], [-0.150, 0.050], [-0.195, 0.027], [-0.242, 0.017], [-0.290, 0.014], [-0.332, 0.012]], DR = [0.030, 0.024, 0.0185, 0.016, 0.0135, 0.011, 0.0095];
const sub = (a, b) => [a[0] - b[0], a[1] - b[1]], add = (a, b) => [a[0] + b[0], a[1] + b[1]], ro = (v, d) => { const c = Math.cos(d * RD), s = Math.sin(d * RD); return [v[0] * c - v[1] * s, v[0] * s + v[1] * c]; }, ag = (v) => Math.atan2(v[1], v[0]) / RD, n1 = (a) => ((a + 540) % 360 + 360) % 360 - 180, len = (v) => Math.hypot(v[0], v[1]);
const noi = (H, A, L1, L2, dir) => { const d = sub(A, H), D = cl(len(d), Math.abs(L1 - L2) + 0.002, L1 + L2 - 0.001), al = Math.acos(cl((L1 * L1 + D * D - L2 * L2) / (2 * L1 * D), -1, 1)) / RD, a1 = ag(d) + dir * al, K = add(H, ro([L1, 0], a1)), A1 = add(H, ro([D, 0], ag(d))); return { K, A: A1, a1, a2: ag(sub(A1, K)) }; };
const key = (T, u) => { let i = 0; while (i < T.length - 2 && u > T[i + 1][0]) i++; const a = T[i], b = T[i + 1], p = T[Math.max(0, i - 1)], q = T[Math.min(T.length - 1, i + 2)], h = b[0] - a[0] || 1, t = cl((u - a[0]) / h, 0, 1); return a.slice(1).map((v, j) => { const w = b[j + 1], m0 = (w - p[j + 1]) / (b[0] - p[0] || 1) * h, m1 = (q[j + 1] - v) / (q[0] - a[0] || 1) * h, t2 = t * t, t3 = t2 * t; return (2 * t3 - 3 * t2 + 1) * v + (t3 - 2 * t2 + t) * m0 + (-2 * t3 + 3 * t2) * w + (t3 - t2) * m1; }); };
// o: hip dời [hx,hy], bàn chân [bx,by] và góc gót f, ngả hông P, lưng t, ngực u, cổ, đầu, tay (tới đất hoặc góc), đuôi (góc tuyệt đối hoặc tự chạm đất)
function dang(o) {
  const H = add(HIP, [o.hx || 0, o.hy || 0]), P = o.P || 0, t = o.t || 0, u = o.u || 0, B = o.b || BALL, f = o.f || 0, R = { hong: P, than: t, nguc: u, co: o.co || 0, dau: o.dau || 0 };
  const A = add(B, ro(sub(ANK, BALL), f)), L = noi(H, A, len(sub(KNEE, HIP)), len(sub(ANK, KNEE)), 1), th = n1(L.a1 - ag(sub(KNEE, HIP))), sh = n1(L.a2 - ag(sub(ANK, KNEE)));
  R.h = n1(th - P); R.g = n1(sh - th); R.c = n1(f - sh); R.n = o.n ?? cl(-f, 0, 62);
  const T = add(H, ro(sub(THAN, HIP), P)), N = add(T, ro(sub(NGUC, THAN), P + t)), S = add(N, ro(sub(SH, NGUC), P + t + u)), W0 = P + t + u; let E, Wp;
  if (o.tay) { const Q = noi(S, o.tay, len(sub(EL, SH)), len(sub(WR, EL)), -1), a = n1(Q.a1 - ag(sub(EL, SH))), b = n1(Q.a2 - ag(sub(WR, EL))); R.v = n1(a - W0); R.k = n1(b - a); R.t = n1((o.ban ?? -62) - b); E = Q.K; Wp = Q.A; } else { R.v = o.v ?? 0; R.k = o.k ?? 0; R.t = 0; E = add(S, ro(sub(EL, SH), W0 + R.v)); Wp = add(E, ro(sub(WR, EL), W0 + R.v + R.k)); }
  // đuôi: a[i] = góc chúc xuống của từng khúc
  const D0 = add(H, ro(sub(DU[0], HIP), P)), Ls = DU.slice(1).map((p, i) => len(sub(p, DU[i]))), a0 = DU.slice(1).map((p, i) => { const v = sub(p, DU[i]); return Math.atan2(-v[1], -v[0]) / RD; });
  const chain = (an) => { const pts = [D0]; an.forEach((a, i) => pts.push([pts[i][0] - Ls[i] * Math.cos(a * RD), pts[i][1] - Ls[i] * Math.sin(a * RD)])); return pts; }; let an;
  if (o.duoi) an = o.duoi; else { const W = [1, 1.02, 0.82, 0.44, 0.10, 0], V = [-0.75, -0.15, 0.55, 0.75, 0.25, 0], at = (b) => { let lo = -20, hi = 88; for (let i = 0; i < 22; i++) { const m = (lo + hi) / 2, p = chain(W.map((w, j) => m * w + b * V[j])); (Math.min(...p.slice(1).map((q, j) => q[1] - DR[j + 1])) > 0) ? lo = m : hi = m; } return W.map((w, j) => lo * w + b * V[j]); };
    if (o.mut != null) { let lo = 0, hi = 60; for (let i = 0; i < 16; i++) { const m = (lo + hi) / 2; chain(at(m))[6][0] < o.mut ? lo = m : hi = m; } an = at(lo); } else an = at(o.cong || 0); }
  let pr = P; an.forEach((a, i) => { const w = a - a0[i]; R['d' + (i + 1)] = n1(w - pr); pr = w; });   // đuôi trỏ về -x: chúc xuống = quay dương
  return { h: [o.hx || 0, o.hy || 0], R, pts: { H, K: L.K, A: L.A, B, T, N, S, E, W: Wp, tail: chain(an), toe: add(B, [0.036, 0]) } };
}
const SF = 0.30;
function nhun(k) { return dang({ hx: -0.012 * k, hy: -0.052 * k, P: -13 * k, t: -9 * k, u: -4 * k, co: 12 * k, dau: 12 * k, v: 14 * k, k: 16 * k }); }   // nhún xuống, bàn chân bằng, đuôi chống
function nhay(p, o = {}) {   // một cú nhảy hai chân, p 0..1: chạm đất, nén, bật, bay
  p = ((p % 1) + 1) % 1; const hop = o.cao ?? 0.10, sw = cl((o.sai ?? 0.5) * SF, 0, 0.19), a = 0.095, z = a - sw; let hy, b, f;
  if (p < SF) { const u = p / SF; hy = 0.028 + 0.024 * u - 0.056 * Math.sin(Math.PI * u) * (1 - 0.35 * u); b = [HIP[0] + a - sw * u, BALL[1]]; f = key([[0, -16], [0.35, -8], [0.65, -20], [1, -66]], u)[0]; }
  else { const s = (p - SF) / (1 - SF); hy = 0.052 - 0.024 * s + 4 * hop * s * (1 - s); const q = key([[0, z, BALL[1] - HIP[1] - 0.052, -66], [0.20, z - 0.040, -0.150, -84], [0.45, -0.030, -0.128, -66], [0.72, 0.066, -0.142, -34], [1, a, BALL[1] - HIP[1] - 0.028, -16]], s); b = [HIP[0] + q[0], HIP[1] + hy + q[1]]; f = q[2]; }
  const w = Math.sin(2 * Math.PI * (p - 0.42)), tt = 7 - 15 * Math.sin(2 * Math.PI * (p - 0.30)); return dang({ hy, b, f, P: -13 + 5 * w, t: -11 + 3 * w, u: -5, co: 12 - 4 * w, dau: 17 - 4 * w, v: 16 + 8 * w, k: 22, n: p < SF ? cl(-f, 0, 60) : 18, duoi: [tt + 8, tt + 3, tt * 0.9 - 2, tt * 0.8 - 6, tt * 0.7 - 9, tt * 0.6 - 11] });
}
const BUOC = 0.085;
function dicham(p, o = {}) {   // đi năm chân: đuôi và hai tay chống, hai chân sau đưa lên; rồi hai chân đứng, tay và đuôi dời lên
  p = ((p % 1) + 1) % 1; const S = BUOC, A = p < 0.5, u = em(A ? p / 0.5 : (p - 0.5) / 0.5), fx = 0.046 + (A ? S * u : S), hx = 0.040 + (A ? 0.72 * S * u : S * (0.72 + 0.28 * u)), up = Math.sin(Math.PI * (A ? p / 0.5 : 0)), hy = -0.022 + 0.014 * up;
  const tx = 0.150 + (A ? 0 : S * u), ty = 0.022 + (A ? 0 : 0.026 * Math.sin(Math.PI * (p - 0.5) / 0.5)), m = -0.245 + (A ? 0 : S * u);
  return dang({ hx, hy, b: [fx, BALL[1] + 0.026 * up], f: -14 * up, P: -38, t: -22, u: -12, co: 20 + (o.nhin || 0), dau: 22 + (o.nhin || 0) * 0.6, tay: [tx, ty], mut: m });
}

// ── Bộ chạy: mỗi khung hình tính một dáng rồi đặt vào khớp. ['call','kg',tên prop,kiểu,{…}]
const KH = ['hong', 'than', 'nguc', 'co', 'dau', 'd1', 'd2', 'd3', 'd4', 'd5', 'd6'], CAP = ['h', 'g', 'c', 'n', 'v', 'k', 't'], ST = new Map();
const TI = 4;   // cỡ mô hình khổng lồ
const nhip = (T) => T.reduce((s, h) => s + 0.24 + 0.74 * Math.sqrt(h / 0.13), 0);
function bat(t, T) {   // chuỗi cú bật tại chỗ, T = độ cao từng cú
  for (const [i, h] of T.entries()) {
    const f = 0.74 * Math.sqrt(h / 0.13); if (t < 0.24) { const u = t / 0.24, d = i ? 0.9 * Math.sqrt(T[i - 1] / 0.13) : 1, k = i ? d * Math.sin(Math.PI * Math.min(1, u * 1.25)) : 1 - em(u * 1.1), e = em((u - 0.45) / 0.55) * Math.min(1, h / 0.05); return dang({ hx: -0.012 * k, hy: -0.052 * k + 0.044 * e, f: -44 * e, P: -13 * k - 4 * e, t: -9 * k, u: -4 * k, co: 12 * k + 4 * e, dau: 12 * k, v: 14 * k + 10 * e, k: 16 * k, cong: 0 }); }
    t -= 0.24; if (t < f) { const s = t / f, q = key([[0, -0.183, -44], [0.3, -0.200, -52], [0.62, -0.184, -34], [1, -0.176, -8]], s), e0 = Math.min(1, h / 0.05), hy = 0.044 * e0 * (1 - s) + 0.036 * s + 4 * h * s * (1 - s), w = Math.sin(Math.PI * s), c = h / 0.13; return dang({ hy, b: [BALL[0] - 0.012 * w, Math.max(BALL[1], HIP[1] + hy + q[0])], f: q[1] * e0, P: -4 - 5 * w, t: -6 * w, co: 6 * w, dau: 6 * w, v: 14 + 20 * w, k: 16 + 14 * w, n: 14, duoi: [44 - 26 * w * c, 40 - 22 * w * c, 30 - 14 * w * c, 16 - 14 * w * c, 6 - 12 * w * c, 2 - 14 * w * c] }); }
    t -= f; }
  const k = 0.55 * Math.sin(Math.min(1, t / 0.55) * Math.PI) * Math.exp(-t * 1.5); return nhun(k);
}
function lui(t) {   // thử lùi: bàn chân dài vướng, đuôi to bị dồn cong lên, đành nhích lại chỗ cũ
  const q = key([[0, 0, 0, 0, 0], [0.5, 0.012, -0.018, 0, 8], [1.0, -0.040, -0.020, 0, 12], [1.35, -0.044, -0.022, -0.036, 6], [1.9, -0.058, -0.030, -0.036, 14], [2.3, -0.052, -0.026, -0.052, 10], [2.9, -0.060, -0.030, -0.052, 15], [3.3, -0.030, -0.018, -0.052, 2], [3.8, 0, 0, 0, 0]], Math.min(3.8, t)), nh = (a, b) => (t > a && t < b ? Math.sin(Math.PI * (t - a) / (b - a)) : 0), up = nh(1.0, 1.35) + 0.7 * nh(1.95, 2.3) + nh(3.3, 3.75), w = t > 1.3 && t < 3.2 ? Math.sin(t * 13) : 0;
  return dang({ hx: q[0], hy: q[1] + 0.012 * up, b: [BALL[0] + q[2], BALL[1] + 0.016 * up], f: -10 * up, P: q[3], t: q[3] * 0.7, u: 2, co: -q[3] + 3 * w, dau: -6 * em(t) + 4 * w, v: 26 * em(t) * (t < 3.4 ? 1 : 0.2) + 14 * w, k: 10 + 10 * w, mut: lp(-0.350, -0.322, em(t * 1.6)) });
}
const KIEU = {   // mỗi kiểu trả về dáng ở giây t; e = thực thể, o = tùy chọn, K = thanh kéo 0..1
  dung: (t, o) => { const b = Math.sin(t * 2.1), d = nhun(0.05 + 0.04 * b); d.R.co += 3 * Math.sin(t * 0.7); d.R.dau += 2 * Math.sin(t * 0.7 + 1); d.ry = (o.liec || 0) + 14 * Math.sin(t * 0.55) * em(Math.abs(Math.sin(t * 0.27)) * 3 - 1); if (o.tay) { d.R.v = -8; d.R.k = 74 + 3 * b; } return d; },
  gam: (t) => { const d = dicham(0.985, {}); d.R.co += -20 + 5 * Math.sin(t * 1.3); d.R.dau += -12 + 5 * Math.sin(t * 3.1); return d; },
  buoc: (t, o, K) => { const n = o.n || 6, p = K * n * 0.9999; o.x = o.at[0] + BUOC * o.s * Math.floor(p); return dicham(p, { nhin: 6 * Math.sin(p * 2) }); },
  nhay: (t, o) => { const T = o.ms / 1000, d = (o.to[0] - o.from[0]), n = o.n; let u = t / T; if (t < 0.22) { o.x = o.from[0]; return nhun(em(t / 0.22)); } u = cl((t - 0.22) / (T - 0.22), 0, 1); o.x = o.from[0] + d * u; if (u >= 1) { const w = t - T; return nhun(0.95 * Math.exp(-w * 4) * Math.cos(w * 9) * (w < 0.5 ? 1 : 0.3)); } return nhay(SF * 0.72 + u * (n - SF * 0.72 + 0.03), { cao: o.cao ?? 0.11, sai: Math.abs(d) / n / o.s }); },
  quay: (t, o) => { const n = o.n || 3, T = 0.42, i = Math.min(n, Math.floor(t / T)), s = i >= n ? 0 : (t - i * T) / T, up = Math.sin(Math.PI * s); o.yaw = lp(o.y0, o.y1, (i + em(s)) / n); return dang({ hy: -0.02 * (1 - up) * (i < n ? 1 : 0) + 0.02 * up, b: [BALL[0], BALL[1] + 0.022 * up], f: -12 * up, P: -6, co: 4, dau: 4, duoi: [38, 33, 22, 10, 2, 0].map((a) => a - 6 * up) }); },
  tumtim: (t, o, K) => { const d = nhun(K); d.ry = 0; return d; },
  bat: (t, o) => bat(t, o.T),
  batlap: (t, o) => { const T = [0.085, 0.085], L = nhip(T); const c = 0.24 + 0.74 * Math.sqrt(0.085 / 0.13); return bat(t < c ? t : c + ((t - c) % (L - c)), T); },
  lui: (t) => lui(t),
  tron: (t, o, K, dt) => { const z = em((K - 0.40) / 0.16), p = (o.p = (o.p || 0) + dt * lp(0.55 + K * 0.5, 1.25 + 0.35 * K, z)), a = dicham(p), b = nhay(p, { cao: 0.078, sai: 0.42 }); a.x = -BUOC * (((p % 1) + 1) % 1) - 0.012; b.x = 0; if (z <= 0.001) return a; if (z >= 0.999) return b; const R = {}; for (const j of Object.keys(a.R)) R[j] = lp(a.R[j], b.R[j], z); return { h: [lp(a.h[0], b.h[0], z), lp(a.h[1], b.h[1], z) + 0.02], R, x: a.x * (1 - z), pts: b.pts }; },
};
function khop(e) { if (e.__kj) return e.__kj; const J = {}; for (const j of ['root', ...KH, 'taiA', 'taiB', ...CAP.flatMap((c) => [c + 'A', c + 'B'])]) { const n = e.findByName(j); if (n) { n.__rest ||= { p: n.getLocalPosition().clone(), r: n.getLocalRotation().clone(), s: n.getLocalScale().clone() }; J[j] = n; } } return (e.__kj = J); }
function dat(e, v, q) {   // v = véc-tơ dáng: 0-1 hông, 2 root x, 3 xoay đầu, rồi các góc
  const J = khop(e), g = (j, rx, ry, rz) => { const n = J[j]; if (n) { q.setFromEulerAngles(rx, ry, rz); n.setLocalRotation(n.__rest.r.clone().mul(q)); } }, h = J.hong, r = J.root; h.setLocalPosition(h.__rest.p.x + v[0], h.__rest.p.y + v[1], h.__rest.p.z); r.setLocalPosition(r.__rest.p.x + v[2], r.__rest.p.y, r.__rest.p.z);
  KH.forEach((j, i) => g(j, 0, j === 'co' ? v[3] * 0.5 : j === 'dau' ? v[3] * 0.5 : 0, v[4 + i])); CAP.forEach((c, i) => { g(c + 'A', 0, 0, v[4 + KH.length + i]); g(c + 'B', 0, 0, v[4 + KH.length + i]); }); const t = v[v.length - 1]; g('taiA', 0, t, -8 + t * 0.6); g('taiB', 0, t * 0.4, -8 - t * 0.5);
}
function gan(world, e, d, q) {   // lò xo gân gót: từ gót lên bắp chân sau, dài theo góc cổ chân
  const g = world.props.gan; if (!g?.enabled || !d.pts) return; const { K, A: A0 } = d.pts, f = n1(d.R.c + d.R.g + d.R.h + d.R.hong), hl = add(A0, ro([-0.024, 0.004], f)), up = add(A0, [(K[0] - A0[0]) * 0.80, (K[1] - A0[1]) * 0.80]), v = sub(up, hl), L = len(v), k = 0.092 * (1 + 3.2 * (L / 0.1035 - 1)), dir = ag(v), bx = v[0] / L, by = v[1] / L, off = 0.012, vec = e.getPosition().clone(), s = TI;
  vec.set((hl[0] - by * off + d.rx) * s, (hl[1] + bx * off) * s, 0.056 * s); e.getWorldTransform().transformPoint(vec, vec); g.setPosition(vec.x, vec.y, vec.z); q.setFromEulerAngles(0, 0, dir - 90); g.setRotation(e.getRotation().clone().mul(q)); const w = s * 0.135 * Math.sqrt(0.092 / Math.max(0.04, k)); g.setLocalScale(w, s * cl(k, 0.055, 0.17), w);
}
function gio(world) {
  if (world.__kg) return; world.__kg = true; const up = world.onUpdate, ra = world.resetAll, rz = world.resetZone; let q = null; const xoa = (z) => { for (const [k, s] of [...ST]) if (!z || CHAPTER_SCRIPT.props[k].zone === z) { ST.delete(k); if (q) dat(world.props[k], Array(5 + KH.length + CAP.length).fill(0), q); } };
  world.resetAll = () => { xoa(); ra(); }; world.resetZone = (z) => { xoa(z); rz(z); };
  world.onUpdate = (el, dt) => { up?.(el, dt); const bi = world.props.bi?.findOne?.((n) => n.__move)?.__move, K = cl(bi ? bi[0] : 0, 0, 1);
    for (const [k, s] of ST) { const e = world.props[k]; if (!e?.enabled) continue; q ||= e.getRotation().clone(); const h = dt * world.tempo; s.t += h; const d = KIEU[s.kieu](s.t, s.o, K, h), tw = Math.sin(el * 1.7) > 0.93 ? 26 * Math.sin(el * 21) : 5 * Math.sin(el * 0.9); d.rx = d.x || 0; let v = [d.h[0], d.h[1], d.rx, d.ry || 0, ...KH.map((j) => d.R[j] || 0), ...CAP.map((c) => d.R[c] || 0), tw];
      s.bl = Math.min(1, (s.bl ?? 1) + dt / 0.2); if (s.tu && s.bl < 1) { const b = em(s.bl); v = v.map((x, i) => lp(s.tu[i], x, b)); } s.v = v; dat(e, v, q);
      if (s.o.x != null || s.o.yaw != null) { const p = e.getPosition(), b = s.o.from || s.o.at; e.setPosition(s.o.x ?? p.x, b ? b[1] : p.y, b ? b[2] : p.z); if (s.o.yaw != null) e.setEulerAngles(0, s.o.yaw, 0); }
      if (k === 'bigkang') gan(world, e, d, q);
      if (s.kieu === 'nhay' && s.t < s.o.ms / 1000 && s.t > 0.22) { const c = Math.floor((s.t - 0.22) / (s.o.ms / 1000 - 0.22) * s.o.n + 0.001); if (c !== s.c) { s.c = c; boing(0.8); } } if ((s.kieu === 'batlap' || (s.kieu === 'tron' && K > 0.52))) { const c = Math.floor(s.kieu === 'tron' ? s.o.p : s.t / 0.84); if (c !== s.c) { s.c = c; boing(0.7); } } } };
}
const boing = (v = 1) => { tones([[0, 190], [0.35, 430], [0.6, 300], [0.8, 390], [1, 330]], { d: 0.26, a: 0.01, v: 0.10 * v, type: 'triangle', vib: 26, vr: 24 }); hisses({ d: 0.1, a: 0.01, v: 0.06 * v, f: 380, q: 0.8 }); };
const kg = (k, kieu, o = {}) => ['call', 'kg', k, kieu, o];

// ── Khung hình
const BANG = { target: [A + 3.05, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const DONG = { target: [A + 2.02, 0.68, -2.0], yaw: 0, pitch: 7, dist: 3.65, fov: 41, up: 0.05 };
const CHAM = { target: [B - 2.15, 0.46, -2.2], yaw: 0, pitch: 11, dist: 3.1, fov: 41, up: 0.04 };
const VET = { target: [B - 2.05, 0.38, -2.1], yaw: 0, pitch: 22, dist: 3.1, fov: 41, up: 0.05 };
const NHAY = { target: [B + 0.42, 0.42, -2.2], yaw: 0, pitch: 13, dist: 4.1, fov: 41, up: 0.04 };
const TO = { target: [C + 0.0, 1.13, -1.95], yaw: 0, pitch: 7, dist: 4.3, fov: 41, up: 0.04 };
const CHAN = { target: [C + 0.18, 0.80, -1.95], yaw: 0, pitch: 6, dist: 3.3, fov: 41, up: 0.04 };
const TUI = { target: [C + 0.60, 0.98, -1.6], yaw: 0, pitch: 5, dist: 1.55, fov: 41, up: 0.03 };
const KA = 2.6, KB = 2.7, ZA = -2.2, ZB = -2.25;
const mo = (k) => ['size', `${k}/mi`, 0.01, 0];
const chop = (k, t) => [['delay', t, ['size', `${k}/mi`, 1, 90, 0.01]], ['delay', t + 170, ['size', `${k}/mi`, 0.01, 110, 1]]];
const LEN = [C + 0.44, 0.20, -1.95], tol = (y = 0) => [['reset', 'bigkang'], ['show', 'bigkang'], ['size', 'bigkang', 1, 0], ['turn', 'bigkang/root', [0, 0, 0], 0], mo('bigkang'), kg('bigkang', 'dung', { at: LEN, yaw: y })];
const BANDAP = [-1.52, -0.07, 1.38, 2.83];   // chỗ đứng của kangaroo trước và sau mỗi cú nhảy ở khu b

export const CHAPTER_SCRIPT = {
  n: 19, id: 'dongvatla-ch19', v: 1, icon: '🦘', title: 'Kangaroo không biết đi lùi?',
  lesson: 'Chân kangaroo như lò xo, đuôi chống khi đi chậm và giữ thăng bằng khi nhảy. Việc mới thì mình thử từng bước một nhé!',
  cast: [['datdo', 'Chú Đất Đỏ', 1.15]],
  calls: {
    kg: ({ world, now }, k, kieu, o = {}) => { gio(world); const e = world.props[k]; if (!e) return; const cu = ST.get(k); o = { ...o, s: CHAPTER_SCRIPT.props[k].scale || 1 };
      if (now && kieu === 'nhay') { o = { at: o.to, x: o.to[0], yaw: o.yaw, s: o.s }; kieu = 'dung'; } if (now && kieu === 'quay') { o = { at: o.at, yaw: o.y1, s: o.s }; kieu = 'dung'; } if (now && (kieu === 'bat' || kieu === 'lui')) { kieu = 'dung'; o = { at: o.at, yaw: o.yaw, s: o.s }; }
      if (o.at && o.x == null) o.x = o.at[0]; if (o.from) o.x = o.from[0]; ST.set(k, { kieu, o, t: 0, tu: now || !cu ? null : cu.v, bl: 0 }); },
    boing: ({ now }, v) => { if (!now) boing(v); },
  },
  moods: { morning: { tint: [0.93, 0.97, 1.08], sky: ['#3f97dc', '#62b2ea', '#8cccf0', '#b4def2', '#ffe6cc'], fog: '#d4e2f0' } },
  props: {
    canhgio: { zone: 'a', at: 'gio', scale: 1.0 },
    kanga: { zone: 'a', model: 'kang', scale: KA, at: [A + 7.4, 0.01, ZA], rot: [0, 180, 0], hidden: true },
    kangb: { zone: 'b', model: 'kang', scale: KB, at: [B - 2.9, 0.02, ZB] },
    bo: { zone: 'b', model: 'kangbo', scale: 3.0, at: 'bo', rot: [0, 200, 0] },
    vetcham: { zone: 'b', at: [B - 2.80, 0.02, ZB], scale: 0.78, off: ['v1', 'v2', 'v3'] },
    ...Object.fromEntries([0, 1, 2].map((i) => [`dau${i + 1}`, { zone: 'b', model: 'vetnhay', scale: 0.95, at: [B + BANDAP[i] + 0.14, 0.02, ZB], off: i ? ['chan', 'co'] : ['chan', 'co'] }])),
    ...Object.fromEntries([0, 1].map((i) => [`cung${i + 1}`, { zone: 'b', model: 'cung', scale: 1.45, at: [B + BANDAP[i] + 0.14, 0.05, ZB + 0.02], hidden: true }])),
    cung3: { zone: 'b', model: 'cung', scale: 1.30, at: [B + BANDAP[2] + 0.14, 0.05, ZB + 0.02], hidden: true },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    bigkang: { zone: 'c', model: 'kang', scale: TI, at: LEN, hidden: true },
    cuatui: { zone: 'c', scale: TI, at: LEN, rot: [0, -42, 0], hidden: true },
    gan: { zone: 'c', at: LEN, hidden: true },
    bi: { zone: 'c', model: 'k', at: [C, -0.6, -3.0] },
  },
  flocks: [{ model: 'yenphung', at: [A + 1.5, 3.7, -7], r: [6, 0.5, 1.6], n: 12, v: 1.0, s: 0.95, kind: 'fly' }, { model: 'yenphung', at: [B + 1, 3.8, -8], r: [7, 0.5, 2], n: 12, v: 0.9, s: 0.95, kind: 'fly', ph: 2 }, { model: 'chim', at: [C - 2, 5.6, -15], r: [9, 0.5, 2], n: 3, v: 0.5, s: 1.7, kind: 'fly', ph: 1 }],
  dress: [], butterflies: [],
  scenes: [
    { id: 's1', title: 'Tin nóng ở trại đất đỏ', zone: 'a', light: 'morning',
      camera: { target: [A + 0.35, 1.18, -0.5], yaw: 0, pitch: 6, dist: 6.6, fov: 41 }, close: { target: [A + 0.2, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { cunkl: { x: A - 2.3, z: 0.35, yaw: 25 }, vet: { x: A - 1.5, z: 0.2, yaw: 15 }, com: { x: A - 0.65, z: 0.1, yaw: 10 }, datdo: { x: A + 0.3, z: -0.55, yaw: 0 }, doozie: { x: A + 1.2, z: 0.1, yaw: -15 } },
      setup: [['spin', 'canhgio/canh', 'z', -46], mo('kanga')],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Bim bim! Xe Tin Nóng lăn trên con đường đất đỏ giữa nước Úc mênh mông. Chú Đất Đỏ, người chăm trại, đang vẫy tay chờ cả đội.',
          do: [['sfx', 'honk', 0.5], ['delay', 700, ['pose', 'datdo', 'wave', [A + 0.4, 4]]], ['delay', 1700, ['pose', 'com', 'wave', [A - 0.2, 3]]], ['delay', 2300, ['pose', 'doozie', 'wave', [A + 0.9, 3]]], ['delay', 2800, ['bay', 1400]]] },
        { voice: 'datdo', speaker: 'Chú Đất Đỏ', text: 'Chào mấy đứa! Trời sắp nắng to đấy, uống miếng nước đã nào. Sáng nào hàng xóm của chú cũng nhảy ngang qua đây, để ý ngoài đồng nhé!',
          focus: { target: [A + 0.25, 0.92, -0.4], yaw: 0, pitch: 5, dist: 3.7, fov: 41, up: 0.04 },
          do: [['walk', 'datdo', [A + 0.35, -0.35], [A + 0.4, 4], 1.2], ['delay', 500, ['pose', 'datdo', 'cheer', [A + 0.4, 4], true]], ['delay', 4200, ['pose', 'datdo', 'pointAt', [A + 1.4, 1.6], true]], ['delay', 4600, ['face', 'com', [A + 1.2, 2]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Boing, boing, boing! Tới rồi kìa! Bạn ấy nhảy hai chân một lượt, tai dài, đuôi to, bụng lại còn có cái túi nữa!',
          focus: DONG,
          do: [['walk', 'doozie', [A + 0.86, -0.75], [A + 1.6, 2], 2.0], ['walk', 'datdo', [A - 0.35, -0.6], [A + 0.6, 2], 1.4], ['walk', 'com', [A - 0.95, 0.25], [A + 0.6, 2], 1.4], ['show', 'kanga'], mo('kanga'), kg('kanga', 'nhay', { from: [A + 6.75, 0.01, ZA], to: [A + 2.4, 0.01, ZA], yaw: 180, n: 3, ms: 2400 }), ...chop('kanga', 3600), ['delay', 1400, ['pose', 'doozie', 'pointAt', [A + 1.5, 1.5], true]], ['delay', 1700, ['pose', 'com', 'gasp', [A + 1.0, 2]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Bụi cây chắn ngay trước mũi, vậy mà bạn ấy chẳng lùi bước nào. Bạn ấy quay hẳn người lại rồi mới nhảy đi. Lạ ghê!',
          focus: DONG,
          do: [['show', 'kanga'], mo('kanga'), kg('kanga', 'dung', { at: [A + 2.4, 0.01, ZA], yaw: 180 }), ['walk', 'doozie', [A - 0.45, 0.3], [A + 0.6, 2], 2.2], ['walk', 'datdo', [A - 1.6, -0.3], [A + 0.6, 2], 1.8], ['walk', 'com', [A + 0.86, -0.75], [A + 1.6, 2], 2.4], ['walk', 'vet', [A - 0.05, 0.75], [A + 0.9, 3], 1.8], ['delay', 1500, ['pose', 'com', 'pointAt', [A + 1.5, 1.4], true]], ['delay', 2300, kg('kanga', 'quay', { at: [A + 2.4, 0.01, ZA], y0: 180, y1: 360, n: 4 })], ['delay', 4700, kg('kanga', 'nhay', { from: [A + 2.4, 0.01, ZA], to: [A + 6.75, 0.01, ZA], yaw: 0, n: 3, ms: 2400 })], ['delay', 7300, ['hide', 'kanga']], ['delay', 3000, ['pose', 'doozie', 'gasp', [A + 1.2, 2]]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Kangaroo đang giận dỗi nên nhất định không thèm đi lùi! Lần này tớ cầm ống nhòm đúng đầu hẳn hoi nhé!',
          focus: BANG,
          do: [['hide', 'kanga'], ['walk', 'vet', [A + 2.62, 0.05], [A + 2.9, 3], 2.8], ['walk', 'datdo', [A + 1.35, -0.6], [A + 2.2, 2], 1.6], ['walk', 'cunkl', [A + 0.6, 0.45], [A + 2.2, 3], 2.0], ['walk', 'doozie', [A - 0.75, 0.3], [A + 0.6, 3], 1.6], ['walk', 'com', [A - 0.05, 0.1], [A + 1.0, 3], 1.4], ['delay', 1700, ['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 2.7, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Đúng đầu rồi, giỏi đó. Nhưng cậu đã hỏi ai biết rõ chưa? Bạn ấy giận thật hay không, mình ra bãi cát xem đã.',
          focus: { target: [A + 1.75, 0.80, -0.1], yaw: 0, pitch: 5, dist: 3.5, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [A + 1.75, 0.5], [A + 2.0, 4], 1.6], ['walk', 'vet', [A + 2.55, 0.42], [A + 2.4, 4], 1.4], ['walk', 'datdo', [A + 1.05, -0.35], [A + 1.6, 3], 1.4], ['delay', 900, ['pose', 'cunkl', 'pointAt', [A + 2.3, 2.2], true]], ['delay', 2500, ['xu', 1700]], ['delay', 3600, ['pose', 'datdo', 'wave', [A + 1.6, 3]]]] },
      ] },
    { id: 's2', title: 'Dấu vết trên bãi cát', zone: 'b', light: 'day',
      camera: { target: [B + 0.25, 1.10, -0.7], yaw: 0, pitch: 7, dist: 6.6, fov: 41 }, close: { target: [B - 0.1, 0.86, -0.5], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { doozie: { x: B - 3.35, z: 0.25, yaw: 25 }, cunkl: { x: B - 1.62, z: 0.3, yaw: 15 }, vet: { x: B - 0.98, z: 0.15, yaw: 10 }, datdo: { x: B + 2.1, z: -0.1, yaw: -22 }, com: { x: B + 2.75, z: 0.2, yaw: -28 } },
      setup: [mo('kangb'), mo('bo'), kg('kangb', 'gam', { at: [B - 2.9, 0.02, ZB], yaw: 0 }), kg('bo', 'dung', {})],
      beats: [
        { voice: 'datdo', speaker: 'Chú Đất Đỏ', text: 'Suỵt! Hai mẹ con đang gặm cỏ, bố thì nghỉ dưới bóng cây. Mình đứng sau vạch trắng, đừng lại gần, đừng cho ăn nhé.',
          do: [['pose', 'datdo', 'wave', [B + 2.0, 4], true], ['delay', 1700, ['pose', 'datdo', 'pointAt', [B + 1.4, 1.6], true]], ['delay', 1500, ['pose', 'com', 'gasp', [B + 2.4, 2.4]]], ['delay', 2600, ['pose', 'vet', 'gasp', [B - 0.6, 3]]], ...chop('kangb', 2200)] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Bạn ấy đi chậm trông ngộ ghê: hai tay chống, cái đuôi cũng chống theo! Bé kéo cho bạn ấy bước, rồi nhìn kỹ cái đuôi nha!',
          focus: CHAM, do: [['move', 'bi/k', [0, 0, 0], 0], mo('kangb'), kg('kangb', 'buoc', { at: [B - 2.9, 0.02, ZB], yaw: 0, n: 6 })],
          interactive: { type: 'slider', hint: '🐾 Kéo thật chậm, nhìn cái đuôi', from: '🌾', to: '🐾', focus: CHAM, drive: [['move', 'bi/k', [1, 0, 0], [0, 0, 0]]], steps: [{ at: 0.18, hint: '👀 Đuôi chống, hai chân sau đưa lên', do: [['show', 'vetcham/v1']] }, { at: 0.5, hint: '👀 Đuôi đẩy cả người tới kìa', do: [['show', 'vetcham/v2'], ['sfx', 'step', 0.4]] }, { at: 0.82, do: [['show', 'vetcham/v3'], ['sfx', 'step', 0.4]] }], doneText: '🐾 Đuôi đẩy như chân thứ năm!', onDone: [['fx', { at: 'kangb', d: [0, 0.7, 0.2] }]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Vệt trên cát nè: hai bàn chân dài, ở giữa là vệt đuôi. Ủa, bạn ấy ngẩng lên rồi, sắp nhảy đó!',
          focus: VET, do: [['walk', 'datdo', [B + 2.85, -0.05], [B + 1.8, 2], 1.4], ['walk', 'com', [B + 3.5, 0.25], [B + 2.4, 2], 1.4], ['show', 'vetcham/v1'], ['show', 'vetcham/v2'], ['show', 'vetcham/v3'], mo('kangb'), kg('kangb', 'dung', { at: [B - 1.52, 0.02, ZB], yaw: 0 }), ['delay', 4300, ['focus', NHAY]], ['delay', 5200, kg('kangb', 'nhay', { from: [B + BANDAP[0], 0.02, ZB], to: [B + BANDAP[3], 0.02, ZB], yaw: 0, n: 3, ms: 2500 })], ['delay', 5500, ['show', 'dau1/chan']], ['delay', 6500, ['show', 'dau2/chan']], ['delay', 7250, ['show', 'dau3/chan']], ['delay', 5500, ['emit', 'dust', 'dau1', { n: 6 }]], ['delay', 6500, ['emit', 'dust', 'dau2', { n: 6 }]], ['delay', 7250, ['emit', 'dust', 'dau3', { n: 6 }]]] },
        { voice: 'datdo', speaker: 'Chú Đất Đỏ', text: 'Có cú nhảy xa hơn bảy mét, dài hơn cả Xe Tin Nóng! Bé chạm từng chỗ chân đáp, xem ở đây có vệt đuôi nào không nhé!',
          focus: NHAY, do: [['walk', 'vet', [B - 1.15, 0.85], [B - 0.6, 3], 1.4], ...['dau1/chan', 'dau2/chan', 'dau3/chan'].map((r) => ['show', r]), mo('kangb'), kg('kangb', 'dung', { at: [B + BANDAP[3], 0.02, ZB], yaw: 0 })],
          interactive: { type: 'tap', seq: true, hint: '🦘 Chạm từng chỗ chân đáp', focus: NHAY, targets: [1, 2, 3].map((i) => ({ at: { at: `dau${i}`, d: [0.02, 0.06, 0] }, size: 80, do: [['show', `dau${i}/co`], ['size', `dau${i}/co`, 1, 380, 0.05], ['show', `cung${i}`], ['size', `cung${i}`, 1, 420, [0.05, 0.05, 0.05]], ['call', 'boing', 1]] })), doneText: '🦘 Chỉ có hai bàn chân, không vệt đuôi!', onDone: [['sfx', 'ding']] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Đi chậm thì đuôi chống, nhảy nhanh thì đuôi nhấc lên! Còn chuyện không đi lùi... Ống Nhòm Soi Kỹ ơi, giúp tớ với!',
          focus: { target: [B + 0.05, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.0, fov: 41, up: 0.05 },
          do: [...[1, 2, 3].flatMap((i) => [['show', `dau${i}/co`], ['show', `cung${i}`]]), ['walk', 'vet', [B + 0.0, 0.5], [B + 0.1, 4], 1.4], ['walk', 'cunkl', [B - 0.85, 0.4], [B - 0.5, 3], 1.4], ['walk', 'doozie', [B - 1.65, 0.3], [B - 0.9, 3], 2.2], ['walk', 'datdo', [B + 0.85, -0.05], [B + 0.6, 3], 2.0], ['walk', 'com', [B + 1.6, 0.35], [B + 1.0, 3], 2.0], ['delay', 800, ['pose', 'vet', 'cheer', [B + 0.1, 4], true]], ['delay', 3600, ['pose', 'com', 'cheer', [B + 1.2, 3]]], ['delay', 3900, ['loa', 2200, [B + 0.1, 4]]]] },
      ] },
    { id: 's3', title: 'Chân lò xo, đuôi đa năng', zone: 'c', light: 'golden',
      camera: { target: [C + 0.0, 1.22, -0.7], yaw: 0, pitch: 6, dist: 6.6, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.6, fov: 41 },
      startActors: { vet: { x: C - 2.6, z: 0.3, yaw: 18 }, doozie: { x: C - 1.9, z: 0.5, yaw: 18 }, com: { x: C + 1.95, z: 0.45, yaw: -22 }, datdo: { x: C + 2.6, z: 0.05, yaw: -24 }, cunkl: { x: C + 3.3, z: 0.4, yaw: -32 } },
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Mời bạn kangaroo mô hình lên bệ đá! Nhìn một lần chưa đủ, tớ phải soi cả chân, cả đuôi, cả túi. Quác quác, to lên nào!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.8, 2]], mo('bigkang'), kg('bigkang', 'dung', { at: LEN, yaw: 0 }), ['size', 'bigkang/con', 0.004, 0], ['delay', 900, ['loa', 2400, [C - 1.4, 3]]], ['delay', 2200, ['size', 'bigkang', 1, 1500, 0.05]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3300, ['fx', { at: 'be', d: [0, 1.2, 0.3] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 0.8, 2]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 1.0, 2]]], ...chop('bigkang', 4600)] },
        { voice: 'datdo', speaker: 'Chú Đất Đỏ', text: 'Sau gót chân có sợi gân to, co giãn như lò xo. Bé nhấn giữ cho mô hình nhún xuống, gân căng ra thì thả tay thật khéo nhé!',
          focus: CHAN, do: [...tol(), ['size', 'bigkang/con', 0.004, 0], ['show', 'gan'], ['move', 'bi/k', [0, 0, 0], 0], kg('bigkang', 'tumtim', { at: LEN, yaw: 0 })],
          interactive: { type: 'hold', label: '👇 Giữ để nhún', hint: '🦵 Nhún cho gân căng rồi thả', window: [0.6, 0.92], ms: 2600, focus: { ...TO, target: [C + 0.05, 1.20, -1.95], dist: 4.4 }, drive: [['move', 'bi/k', [1, 0, 0], [0, 0, 0]]], early: '🙂 Gân chưa căng, giữ thêm chút nhé!', late: '😮 Nhún lâu quá, mình thử lại nhé!', doneText: '🦘 Boing! Gân bật lại rồi!', onDone: [kg('bigkang', 'bat', { at: LEN, yaw: 0, T: [0.13, 0.07, 0.025] }), ['delay', 180, ['call', 'boing', 1.6]], ['delay', 1260, ['call', 'boing', 1]], ['delay', 240, ['emit', 'dust', 'be', { n: 12, area: [0.6, 0.05, 0.3] }]]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Đáp xuống thì gân giãn ra, giữ lại sức. Bật lên thì gân co lại, trả sức ấy cho cú nhảy sau. Boing, boing, sướng ghê!',
          focus: { ...TO, target: [C + 0.05, 1.16, -1.95], dist: 4.4 }, do: [...tol(), ['size', 'bigkang/con', 0.004, 0], ['show', 'gan'], kg('bigkang', 'batlap', { at: LEN, yaw: 0 })] },
        { voice: 'com', speaker: 'Cốm', text: 'Vậy còn cái đuôi? Bé kéo cho mô hình đi chậm rồi nhanh dần, xem lúc nào đuôi chống xuống, lúc nào đuôi nhấc lên nhé!',
          focus: TO, do: [...tol(), ['size', 'bigkang/con', 0.004, 0], ['hide', 'gan'], ['move', 'bi/k', [0, 0, 0], 0], kg('bigkang', 'tron', { at: LEN, yaw: 0 })],
          interactive: { type: 'slider', hint: '🌾 Đi chậm: đuôi chống đất', from: '🐾', to: '🦘', focus: TO, drive: [['move', 'bi/k', [1, 0, 0], [0, 0, 0]]], steps: [{ at: 0.2, hint: '🌾 Đuôi đẩy như chân thứ năm' }, { at: 0.56, hint: '🦘 Nhảy nhanh: đuôi nhấc lên!', do: [['emit', 'dust', { at: 'be', d: [0.3, 0.05, 0.1] }, { ms: 2600, rate: 7, area: [0.5, 0.05, 0.3] }], ['sfx', 'whoosh', 0.4]] }, { at: 0.8, hint: '⚖️ Đuôi giữ thăng bằng' }], doneText: '⚖️ Chậm thì chống, nhanh thì giữ thăng bằng!', onDone: [['fx', { at: 'be', d: [0, 1.6, 0.4] }]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Còn đi lùi? Tớ không đoán nữa, tớ thử cho chắc! Bé bấm nút cho mô hình lùi một bước xem sao nào!',
          focus: TO, do: [...tol(), ['size', 'bigkang/con', 0.004, 0], ['hide', 'gan'], ['move', 'bi/k', [0, 0, 0], 0]],
          interactive: { type: 'button', label: '↩️ Lùi thử xem', runningText: '😮 Ối, vướng đuôi rồi!', doneText: '😅 Nhích được chút xíu thôi!', ms: 4200, focus: TO, do: [kg('bigkang', 'lui', { at: LEN, yaw: 0 }), ['delay', 1200, ['sfx', 'step', 0.6]], ['delay', 1400, ['sfx', 'oops']], ['delay', 2150, ['sfx', 'step', 0.6]], ...chop('bigkang', 1700), ...chop('bigkang', 2500), ['delay', 3900, kg('bigkang', 'dung', { at: LEN, yaw: 0 })]] } },
        { voice: 'datdo', speaker: 'Chú Đất Đỏ', text: 'Bàn chân dài thượt, cái đuôi to lại chắn ngay sau lưng. Thế nên kangaroo rất khó đi lùi, chỉ nhích được vài bước ngắn, chứ có giận ai đâu!',
          focus: { target: [C + 1.1, 1.02, -0.9], yaw: 0, pitch: 6, dist: 4.4, fov: 41, up: 0.05 },
          do: [...tol(), ['size', 'bigkang/con', 0.004, 0], ['walk', 'datdo', [C + 1.95, -0.25], [C + 1.7, 4], 1.4], ['walk', 'com', [C + 2.65, 0.4], [C + 1.8, 3], 1.6], ['walk', 'cunkl', [C + 3.45, 0.35], [C + 2.4, 3], 1.6], ['delay', 1100, ['pose', 'datdo', 'pointAt', [C + 1.2, 1.2], true]], ['delay', 5200, ['pose', 'datdo', 'cheer', [C + 1.7, 4], true]], ...chop('bigkang', 2500)] },
        { voice: 'datdo', speaker: 'Chú Đất Đỏ', text: 'Chỉ mẹ mới có túi. Bé mới sinh nhẹ chừng một gam thôi mà tự bò được lên đây! Bé rê ống nhòm soi thử trong túi nào!',
          focus: TUI, do: [...tol(-42), ['size', 'bigkang/con', 0.004, 0], kg('bigkang', 'dung', { at: LEN, yaw: -42, tay: true }), ['show', 'cuatui'], ['size', 'cuatui', 1, 700, 0.05], ['flap', 'cuatui/be', 'x', 4, 0.5], ['flap', 'cuatui/chan', 'z', 9, 0.8]],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm soi chiếc túi', focus: TUI, from: [C - 0.5, 0.6, -1.2], targets: [{ at: 'cuatui/be', label: 'Bé tí hon đang bú', size: 46 }, { at: { at: 'bigkang/con', d: [0.10, 0.10, 0.12] }, label: 'Miệng túi', size: 46 }], doneText: '💗 Túi ấm như một chiếc nôi!', onDone: [['emit', 'hearts', { at: 'cuatui/be', d: [0, 0.3, 0.2] }, { n: 5 }]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Gần tám tháng sau, bé lớn rồi thì ra ngoài hẳn. Dễ thương quá! Đính chính, đính chính! Kangaroo không giận dỗi, tớ về sửa tin đây!',
          do: [...tol(-30), ['hide', 'cuatui'], kg('bigkang', 'dung', { at: LEN, yaw: -30 }), ['size', 'bigkang/con', 0.004, 0], ['delay', 900, ['size', 'bigkang/con', 1.35, 700, 0.1]], ['delay', 900, ['sfx', 'pop']], ['walk', 'vet', [C - 1.05, 0.5], [C - 0.9, 4], 1.8], ['walk', 'com', [C + 1.55, 0.4], [C + 1.1, 3], 1.6], ['walk', 'datdo', [C + 2.35, 0.0], [C + 1.7, 3], 1.4], ['delay', 1500, ['pose', 'doozie', 'gasp', [C - 1.4, 3]]], ['delay', 1600, ['pose', 'com', 'clap', [C + 1.0, 3]]], ['delay', 3300, ['xu', 1200]], ['delay', 4700, ['loa', 2400, [C - 0.9, 4]]]] },
      ] },
    { id: 's4', title: 'Bản tin đính chính', zone: 'a', light: 'dusk',
      camera: { target: [A + 1.30, 1.12, -0.5], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [A + 1.5, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.55, z: 0.15, yaw: 10 }, com: { x: A + 1.60, z: 0.35, yaw: 12 }, cunkl: { x: A + 0.8, z: 0.4, yaw: 20 }, doozie: { x: A - 0.1, z: 0.2, yaw: 22 }, datdo: { x: A + 1.95, z: -0.80, yaw: 5 } },
      setup: [['spin', 'canhgio/canh', 'z', -24], ['show', 'kanga'], mo('kanga'), kg('kanga', 'gam', { at: [A + 2.55, 0.01, ZA - 0.2], yaw: 0 })],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tớ chưa hỏi mà đã bảo người ta giận, kỳ quá đi! Bé vuốt miếng lau, xóa dòng tin vội này giúp tớ nhé!',
          do: [['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true], ['delay', 1500, ['xu', 1200]], ['delay', 800, ['pose', 'com', 'cheer', [A + 1.8, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin đã kiểm chứng đây!', onDone: [['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít còn một chỗ nói oan cho bạn kangaroo đó. Bé tìm ra rồi đổi thành lý do đúng nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A + 1.9, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào chỗ sai trong tin', words: ['Kangaroo rất khó đi lùi', 'vì', 'giận dỗi'], wrongPart: 2, options: ['mải chơi', 'chân dài, đuôi to'], answer: 1, wrong: '🤔 Nhớ lúc mô hình thử lùi nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'datdo', speaker: 'Chú Đất Đỏ', text: 'Gặp kangaroo ngoài đồng thì đứng xa, đừng chen vào giữa mẹ và con. Bạn ấy lại gần, mình từ từ lùi ra, đừng chạy. Bạn ấy lùi khó, chứ mình lùi dễ mà!',
          focus: { target: [A + 0.95, 0.90, -0.4], yaw: 0, pitch: 5, dist: 3.9, fov: 41, up: 0.05 },
          do: [['walk', 'datdo', [A + 1.0, -0.45], [A + 1.1, 4], 1.4], ['walk', 'cunkl', [A + 0.25, 0.35], [A + 0.8, 3], 1.4], ['walk', 'com', [A + 1.85, 0.25], [A + 1.4, 3], 1.4], ['delay', 1100, ['pose', 'datdo', 'pointAt', [A + 1.6, 1.8], true]], ['delay', 6200, ['pose', 'datdo', 'cheer', [A + 1.1, 4], true]], ['delay', 6600, ['pose', 'com', 'cheer', [A + 1.5, 3]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Đố bé: sắp thử một việc mới mà trong bụng hơi run, mình nên làm sao?',
          do: [['walk', 'cunkl', [A + 0.95, 0.55], [A + 1.0, 4], 1.4], ['walk', 'datdo', [A + 0.3, -0.45], [A + 0.8, 3], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A + 1.0, 4], true]]],
          interactive: { type: 'pick', hint: '🌱 Hơi run thì mình làm sao?', options: ['Thử từng bước một', 'Bỏ luôn cho khỏe'], answer: 0, wrong: '🤔 Bé kangaroo cũng tập từng chút đó, chọn lại nhé!', doneText: '🌱 Từng bước một, cần thì dừng lại nghĩ!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.0, 4]], ['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Hai câu đố nhảy tới rồi đây! Trả lời xong, bé nhận ngay Thẻ Siêu Lạ số mười chín.',
          do: [['pose', 'com', 'cheer', [A + 1.7, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Khi đi chậm, đuôi kangaroo làm gì?', options: ['Vẫy gọi bạn', 'Chống đất như chân thứ năm', 'Quét cát cho sạch'], answer: 1, praise: 'Đúng rồi! Đuôi chống rồi đẩy cả người tới.', hint: 'Nhớ vệt dài giữa hai dấu chân nhé!' },
            { q: 'Bé kangaroo lớn lên ở đâu?', options: ['Trong tổ cỏ', 'Trên lưng bố', 'Trong túi của mẹ'], answer: 2, praise: 'Chính xác! Chiếc túi ấm của mẹ.', hint: 'Nhớ bé tí hon mình vừa soi thấy nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ mười chín đây rồi! Ủa, bên con suối kia có con gì mỏ như mỏ vịt mà lại khoác áo lông? Nhảy lên xe, boing!',
          do: [['walk', 'vet', [A + 0.3, 0.55], [A + 0.5, 4], 2.4], ['walk', 'doozie', [A - 0.65, 0.35], [A, 3], 1.5], ['walk', 'datdo', [A - 0.15, -0.55], [A + 0.4, 3], 1.4], ['delay', 1500, ['loa', 3000, [A + 0.5, 4]]], ['delay', 3600, ['pose', 'doozie', 'gasp', [A - 0.3, 3]]], ['delay', 5600, ['call', 'boing', 1]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
