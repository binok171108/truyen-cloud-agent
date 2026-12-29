// Arms that bend like arms: shoulder, elbow, wrist, fingers. For every figure whose model has the joints of tools/blender/taykhop.py (tayA khA baA ngA cuA, and B); all others keep the kit's arms.
// The kit moves a figure first (cast.update), then `tay(all, elapsed, dt)` lays the arms anew: each pose says where the wrists go, where the elbows point, which way fingers and palm look; two bones reach for it.
// From one pose to the next everything glides (arms, back, head, legs). Whatever is held lies in the hands: small things in the two cupped palms or on the left one while the right hand points, larger things between the palms.
// Space of a pose: x = away from the body, y = up, z = forward, seen from the shoulder; 1 = the arm from shoulder to wrist.
const V = (x, y, z) => new pc.Vec3(x, y, z), D2R = Math.PI / 180, clamp = (v, a, b) => Math.min(b, Math.max(a, v)), mu = (k) => k * k * (3 - 2 * k);
// who: be = a little girl (short arms, big head), ra = how far the resting hands stay from the body, sau = depth of the body in front of the shoulders (model metres)
const NGUOI = { com: { be: 1, ra: .42, sau: .050, cui: .45 }, ba: { ra: .25, sau: .054 }, bo: { ra: .25, sau: .054 }, me: { ra: .25, sau: .052 }, covi: { ra: .30, sau: .052 } }, MAC = { ra: .28, sau: .05 };
const m4 = new pc.Mat4(), X = V(), Y = V(), Z = V(), t1 = V(), t2 = V(), t3 = V(), qa = new pc.Quat(), qb = new pc.Quat(), qc = new pc.Quat();
// the turn whose first axis is `d` and whose second lies nearest to `h`
function khung(d, h, out) { X.copy(d).normalize(); Z.cross(X, h); if (Z.lengthSq() < 1e-8) Z.cross(X, t3.set(.31, .87, .39)); Z.normalize(); Y.cross(Z, X); m4.set([X.x, X.y, X.z, 0, Y.x, Y.y, Y.z, 0, Z.x, Z.y, Z.z, 0, 0, 0, 0, 1]); return out.setFromMat4(m4); }
function cung(a, b, out) { t1.copy(a).normalize(); t2.copy(b).normalize(); t3.cross(t1, t2); const w = 1 + t1.dot(t2); if (w < 1e-4) return out.setFromAxisAngle(pc.Vec3.RIGHT, 180); return out.set(t3.x, t3.y, t3.z, w).normalize(); }
const quay = (q0, q1, k, out) => { let d = q0.x * q1.x + q0.y * q1.y + q0.z * q1.z + q0.w * q1.w; if (d < 0) { qc.set(-q1.x, -q1.y, -q1.z, -q1.w); return out.slerp(q0, qc, k).normalize(); } return out.slerp(q0, q1, k).normalize(); };

function lap(a) {      // find the joints once
  const f = (n) => a.holder.findByName(n); if (!f('tayA') || !a.bones.spine) return null; const R = { ben: [], who: NGUOI[a.spec.id] || MAC, khoa: '', tu: 9, dai: .3, noi: 0, than: ['spine', 'head', 'legA', 'legB'].filter((k) => a.bones[k]).map((k) => ({ ten: k, e: a.bones[k].e, ra: new pc.Quat(), cu: new pc.Quat() })) };
  for (const [s, b] of [[1, 'A'], [-1, 'B']]) {
    const e = ['arm', 'tay', 'kh', 'ba', 'ng', 'cu'].map((n) => f(n + b)), U = e[2].getLocalPosition().clone(), F = e[3].getLocalPosition().clone(), u = U.clone().normalize(), p = V(s * u.y, -s * u.x, 0), h = p.clone().mulScalar(s), S = e[0].getLocalPosition().clone();
    const o = { s, e, S, u, p, l1: U.length(), l2: F.length(), nam: V().cross(u, p), hand: e[4].getLocalPosition().length(), q: e.map(() => new pc.Quat()), cu: e.map(() => new pc.Quat()), dich: e.map(() => new pc.Quat()) }; o.L = o.l1 + o.l2; o.b0 = khung(u, h, new pc.Quat()).invert().clone(); o.c0 = khung(u, p, new pc.Quat()).invert().clone(); R.ben.push(o);
  }
  R.L = R.ben[0].L; return R;
}

// ── the poses. g = { T: wrist, K: where the elbow points } or { U, F: upper arm and forearm }, D = fingers, N = out of the palm, ng / cu = how far the index / the other fingers are bent
const tron = (a, b, k) => { if (k <= 0) return a; const r = {}, m = (p, q) => p.map((v, i) => v + (q[i] - v) * k); for (const n of ['T', 'K', 'D', 'N']) r[n] = m(a[n], b[n]); r.ng = a.ng + (b.ng - a.ng) * k; r.cu = a.cu + (b.cu - a.cu) * k; return r; };
function buong(w, t, s) { const h = Math.sin(t * 2.2 + (s > 0 ? 0 : .6)) * .010; return { T: [w.ra, -Math.sqrt(.955 - w.ra * w.ra) + h, .13 + h], K: [.35, 0, -1], D: [w.be ? .10 : .02, -1, .16], N: [-1, -.05, -.22], ng: 14, cu: 24 }; }
function ban(a, R, t, s) { const o = R.ben[0], M = a.bones.spine.e.getWorldTransform(), sc = M.getScale().x, y = M.transformPoint(new pc.Vec3(0, o.S.y, 0)).y; return { T: [-.12, clamp((a.taban + .034 - y) / (o.L * sc), -.72, -.10) + Math.sin(t * 2.2) * .006, .82], K: [.62, -.8, -.4], D: [-.42, -.04, 1], N: [-.15, -1, 0], ng: 6, cu: 12 }; }      // both hands on the table one sits at
function noi(w, t, s) { const b = Math.sin(t * 5.2 + s) * .045, c = Math.sin(t * 2.3 + s * 1.3) * .05; return w.be ? { T: [.34 + c, -.42 + b, .74], K: [.5, -.8, -.4], D: [.30 + c * 2, .25 + b * 3, 1], N: [-.35, .9, .1], ng: 8, cu: 16 } : { T: [.20 + c, -.50 + b, .56], K: [.42, -.7, -.6], D: [.28 + c * 2, .34 + b * 4, 1], N: [-.45, .9, 0], ng: 8, cu: 18 }; }
function the(a, R, ten, el, s) {
  const w = R.who, be = w.be, t = el + a.phase, A = s > 0, nghi = () => { const r = a.taban ? ban(a, R, t, s) : buong(w, t, s), n = R.noi; if (n < .01) return r; const g = A ? mu(clamp(.62 + Math.sin(t * .9) * .9, 0, 1)) : mu(clamp(.30 - Math.sin(t * .9) * .9, 0, 1)); return tron(r, noi(w, t, s), n * g); };
  switch (ten) {
    case 'di': { const r = clamp((a.walkSpeed - 1.7) / 1.6, 0, 1), f = Math.sin(el * 9.5 + a.phase) * s, p = (f * (25 + 11 * r) - 4 * r) * D2R, b = (16 + 62 * r + (f > 0 ? f * 12 : 0)) * D2R, x = be ? .42 : .17; const F = [x * (1 - r * 1.1), -Math.cos(p + b), Math.sin(p + b)]; return { U: [x, -Math.cos(p), Math.sin(p)], F, D: [F[0] * .6, F[1], F[2]], N: [-1, 0, 0], ng: 18 + 42 * r, cu: 26 + 44 * r }; }
    case 'cheer': { const v = Math.sin(el * 10.5 + a.phase) * (A ? 1 : -1) * .045; return be ? { T: [.76 + v, .50 + v, .36], K: [.6, -1, -.3], D: [.42 + v * 3, 1, .22], N: [-.1, -.2, 1], ng: 2, cu: 5 } : { U: [.92, .06 + v, .24], F: [.32 + v * 3, .94, .14], D: [.22 + v * 5, 1, .05], N: [-.15, 0, 1], ng: 2, cu: 5 }; }
    case 'wave': { if (A) return nghi(); const v = Math.sin(el * 9 + a.phase); return be ? { U: [.86, -.30, .42], F: [.66 + .24 * v, .84, .34], D: [.56 + .44 * v, 1, .16], N: [-.1, 0, 1], ng: 2, cu: 4 } : { U: [.62, -.62, .34], F: [.30 + .26 * v, .94, .22], D: [.18 + .50 * v, 1, .06], N: [-.1, 0, 1], ng: 2, cu: 4 }; }
    case 'clap': { const c = Math.abs(Math.sin(el * 7.2)), o = R.ben[0], x = (c * .20 * o.L + (be ? .0150 : .0085) - o.S.x) / o.L; return be ? { T: [x, -.30, .74], K: [.8, -.6, -.1], D: [-.34, .55, .9], N: [-1, 0, -.30], ng: 2, cu: 4 } : { T: [x, -.34, .60], K: [.75, -.65, -.1], D: [-.06, .62, .80], N: [-1, 0, -.04], ng: 2, cu: 4 }; }
    case 'gasp': { const v = Math.sin(el * 13 + s) * .010; return be ? { T: [.50, -.10 + v, .72], K: [.6, -.9, -.2], D: [.30, 1, .30], N: [-.25, -.2, 1], ng: 0, cu: 0 } : { T: [.42, .00 + v, .52], K: [.50, -.9, -.1], D: [.20, 1, .12], N: [-.2, 0, 1], ng: 0, cu: 0 }; }
    case 'pointAt': if (A) return nghi(); { const v = Math.sin(el * 4) * .02; return { T: [be ? .12 : .06, -.17 + v, .93], K: [.55, -.8, 0], D: [be ? .06 : 0, .02 + v, 1], N: [-.75, -.65, 0], ng: 0, cu: 84 }; }
    case 'reachTouch': if (A) return { T: [w.ra + .06, -.86, .26], K: [.4, 0, -1], D: [.05, -1, .35], N: [-1, 0, -.1], ng: 14, cu: 22 }; { const p = Math.sin(el * 5) * .05, q = Math.cos(el * 5) * .04; return { T: [-.02 + q, -.34 + p, .86], K: [.6, -.75, 0], D: [-.05, -.22 + p, 1], N: [-.25, -1, -.1], ng: 6, cu: 20 }; }
    case 'holdShow': { const v = Math.sin(t * 1.9 + s * .5) * .025; return be ? { T: [.32, -.42 + v, .76], K: [.5, -.8, -.3], D: [.30, .20, 1], N: [-.20, 1, -.1], ng: 6, cu: 14 } : { T: [.22, -.48 + v, .62], K: [.42, -.7, -.55], D: [.26, .20, 1], N: [-.22, 1, -.1], ng: 6, cu: 14 }; }
    case 'bendPull': { const v = Math.sin(el * 3.2) * .05; return { T: [be ? -.25 : -.22, -.52, .74 + v], K: [.8, -.5, -.2], D: [-.12, -.25, 1], N: [-1, -.25, 0], ng: 66, cu: 70 }; }
    case 'inspectGlasses': if (!A) return nghi(); { const v = Math.sin(el * 2.5) * .02; return be ? { T: [-.10, -.10 + v, .84], K: [.6, -.9, 0], D: [-.45, .85, .30], N: [-.6, 0, -.8], ng: 6, cu: 72 } : { T: [-.18, .02 + v, .66], K: [.45, -1, 0], D: [-.30, 1, -.10], N: [-.5, 0, -.9], ng: 6, cu: 72 }; }
    case 'waterHigh': case 'waterLow': { const v = Math.sin(el * 4) * .04, y = ten === 'waterHigh' ? -.10 : -.42; return { T: [be ? -.30 : -.24, y + v, .74], K: [.7, -.7, -.2], D: [-.15, .05, 1], N: [-1, 0, 0], ng: 40, cu: 46 }; }
    default: return nghi();
  }
}
// ── two bones reach
const P0 = V(), P1 = V(), P2 = V(), P3 = V(), P4 = V(), Rt = new pc.Quat(), Rk = new pc.Quat(), Rb = new pc.Quat(), Rv = new pc.Quat(), iv = new pc.Quat();
function dat(o, g) {
  const s = o.s, v = (p, out) => out.set(p[0] * s, p[1], p[2]), U = P0, F = P1, h = P2;
  if (g.U) { v(g.U, U).normalize(); v(g.F, F).normalize(); h.cross(U, F); if (h.lengthSq() < 1e-5) h.copy(o.p).mulScalar(s); }
  else {
    const T = v(g.T, P3).mulScalar(o.L), d = clamp(T.length(), o.L * .34, o.L * .992), K = v(g.K, P4); T.normalize(); K.sub(t1.copy(T).mulScalar(K.dot(T))); if (K.lengthSq() < 1e-6) K.set(0, 0, -1); K.normalize();
    const c = (o.l1 * o.l1 + d * d - o.l2 * o.l2) / (2 * o.l1 * d), y = Math.sqrt(Math.max(0, 1 - c * c)); U.set(T.x * c + K.x * y, T.y * c + K.y * y, T.z * c + K.z * y); F.set(T.x * d - U.x * o.l1, T.y * d - U.y * o.l1, T.z * d - U.z * o.l1).normalize(); h.cross(K, T); h.normalize();      // the forearm folds away from where the elbow points
  }
  cung(o.u, U, Rv); khung(U, h, Rt).mul(o.b0); khung(F, h, Rk).mul(o.b0); const Dn = v(g.D, P3), N = v(g.N, P4); khung(Dn, N, Rb).mul(o.c0);
  // half of the hand's turn already happens along the forearm, as in a real arm
  iv.copy(Rk).invert(); qa.mul2(iv, Rb); let tw = 2 * Math.atan2(qa.x * o.u.x + qa.y * o.u.y + qa.z * o.u.z, qa.w); if (tw > Math.PI) tw -= 2 * Math.PI; if (tw < -Math.PI) tw += 2 * Math.PI; qb.setFromAxisAngle(o.u, clamp(tw / D2R, -150, 150) * .5); Rk.mul(qb);
  const q = o.dich; q[0].copy(Rv); iv.copy(Rv).invert(); q[1].mul2(iv, Rt); iv.copy(Rt).invert(); q[2].mul2(iv, Rk); iv.copy(Rk).invert(); q[3].mul2(iv, Rb); q[4].setFromAxisAngle(o.nam, g.ng); q[5].setFromAxisAngle(o.nam, g.cu);
}
// ── things in the hands
function co(h) {      // middle (from its own origin) and half sizes of a thing as it is held, in the holder's axes
  if (h.co) return h.co; const e = h.ent, was = e.getRotation().clone(), ws = e.getLocalScale().clone(), p = e.getPosition(), box = new pc.BoundingBox(); let n = 0; qa.setFromEulerAngles(h.euler[0], h.euler[1], h.euler[2]); e.setRotation(qa); e.setLocalScale(1, 1, 1);
  for (const c of e.findComponents('render')) for (const mi of c.meshInstances || []) { if (!mi.visible && mi.visible !== undefined) continue; if (n++) box.add(mi.aabb); else box.copy(mi.aabb); }
  h.co = n ? { m: box.center.clone().sub(p), h: box.halfExtents.clone() } : { trong: true }; e.setRotation(was); e.setLocalScale(ws); return h.co;
}
const MOT = new Set(['pointAt', 'reachTouch', 'wave']), inv = new pc.Mat4(), W = V(), Hq = new pc.Quat();
function loai(a, R) {      // how it is held: mot = on the left palm, chum = in two cupped palms, hai = between the hands
  const h = a.heldProp; if (!h?.ent || h.socket !== a.sockets.FRONT || h.mang) return ''; if (h.yen) return 'yen'; const z = co(h); if (z.trong) return ''; const k = R.ben[0].hand * a.bones.spine.e.getWorldTransform().getScale().x, nho = z.h.x < k * 1.9 && z.h.z < k * 2.6; return nho && !a._isMoving && MOT.has(a.pose) ? 'mot' : nho ? 'chum' : 'hai';
}
function cam(a, R, dt, el, kieu) {      // puts the thing in place and says where the hands go
  const h = a.heldProp, z = kieu === 'yen' ? { h: V(), m: V() } : co(h), sp = a.bones.spine.e, sc = sp.getWorldTransform().getScale().x, [A, B] = R.ben, L = R.L * sc, w = R.who, k = A.hand * sc, hx = z.h.x, hy = z.h.y, hz = z.h.z, moving = a._isMoving;
  Hq.copy(a.holder.getRotation()).invert(); const S = sp.getWorldTransform().transformPoint(W.set(0, A.S.y, A.S.z)), sx = A.S.x * sc, mot = kieu === 'mot';
  // where the middle of the thing should be, seen from between the shoulders
  let x = 0, y, zz; const day = w.sau * sc;
  const G = a.holder.getRotation();
  if (kieu === 'yen') { t1.copy(a.holder.getPosition()).sub(S); Hq.transformVector(t1, t1); h.cho = t1.clone(); }      // a bicycle rides along by itself, only the hands go to its grips
  else {
  if (kieu === 'hai') { const mong = hz < k * .8 && hy > k * 1.4 && hx > sx * 1.35 && hx < sx + L * .62, gx = mong ? hx : Math.min(hx * .94, sx * 1.35), lui = mong ? k * .45 : k * .8; zz = Math.max(day + hz, L * (w.be ? .66 : .62)); y = -L * .50; const nang = Math.min(0, -hy + L * .02); y = Math.min(y + hy * .45, nang < y ? nang : y + hy * .45);      // the hands hold it a little below its middle, and its top stays under the chin
    const tay = y - hy * .35, rx = gx + .0055 * k / .0202 - sx, rz = zz - lui, r = Math.hypot(rx, tay, rz), M = L * .97; if (r > M) { const q = Math.sqrt(Math.max(0, M * M - rx * rx - tay * tay)); zz = Math.max(day + hz * .8, q + lui); } h.gx = gx; h.duoi = !mong && hx > sx * 1.5; h.mong = mong && Math.min(24, 13 + Math.max(0, hy - L * .5) / L * 45); if (mong) zz += L * .08; }      // a thin card or board is held by its two side edges, between the palms
  else { zz = Math.max(day + hz * .5 + k * .6, L * (w.be ? .84 : .70)); y = -L * (w.be ? .42 : .46) + hy; if (mot) { x = sx * .75; } }
  if (a.pose === 'cheer' || a.waveUntil > performance.now() * .001) y += L * .12 + Math.sin(el * 6) * L * .03; if (moving) y += Math.sin(el * 19 + a.phase) * L * .02;
  const c = h.cho; if (!c) { t1.copy(h.ent.getPosition()); t2.copy(z.m); a.holder.getRotation().transformVector(t2, t2); t1.add(t2).sub(S); Hq.transformVector(t1, t1); h.cho = t1.clone(); } const e = 1 - Math.exp(-dt * 8); h.cho.x += (x - h.cho.x) * e; h.cho.y += (y - h.cho.y) * e; h.cho.z += (zz - h.cho.z) * e;
  h.ngh = (h.ngh || 0) + ((a.pose.startsWith('water') && !moving ? 24 : -(h.mong || 0)) - (h.ngh || 0)) * e;      // whoever pours tips the can forward; a card leans back a little, its foot clear of the skirt
  const Gn = G.clone().mul(qa.setFromEulerAngles(h.ngh, 0, 0)); t1.copy(h.cho); G.transformVector(t1, t1); t2.copy(z.m); Gn.transformVector(t2, t2); h.ent.setPosition(S.x + t1.x - t2.x, S.y + t1.y - t2.y, S.z + t1.z - t2.z); qa.setFromEulerAngles(h.euler[0], h.euler[1], h.euler[2]); qb.mul2(Gn, qa); h.ent.setRotation(qb);
  }
  inv.copy(sp.getWorldTransform()).invert(); iv.copy(sp.getRotation()).invert(); const qh = iv.clone().mul(G), dir = (p, s) => { t1.set(p[0] * s, p[1], p[2]); qh.transformVector(t1, t1); return [t1.x * s, t1.y, t1.z]; };
  // wrist so that the middle of the palm lies on the point p (holder's axes), fingers along D, palm facing N
  const nam = (o, p, D, N, K, ng, cu) => { const s = o.s, d = V(D[0] * s, D[1], D[2]).normalize(), n = V(N[0] * s, N[1], N[2]); n.sub(t2.copy(d).mulScalar(n.dot(d))).normalize(); t1.set(h.cho.x + p[0] * s, h.cho.y + p[1], h.cho.z + p[2]); t1.sub(t2.copy(d).mulScalar(k * .62)).sub(t2.copy(n).mulScalar(k * .30)); G.transformVector(t1, t1); t1.add(S); inv.transformPoint(t1, t1); t1.sub(o.S); return { T: [t1.x * s / o.L, t1.y / o.L, t1.z / o.L], K, D: dir(D, s), N: dir(N, s), ng, cu }; };
  if (kieu === 'hai') { const g = h.duoi ? [[-.25, .15, 1], [-.55, .85, 0]] : [[-.22, .12, 1], [-1, .22, 0]], f = (o) => nam(o, h.duoi ? [h.gx, -hy, 0] : [h.gx, -hy * .35, h.mong ? hy * .35 * Math.sin(h.mong * .01745) : 0], g[0], g[1], [.62, -.75, -.25], 18, 24); return { A: f(A), B: f(B) }; }
  if (kieu === 'yen') { const f = (o) => nam(o, [h.yen[0], h.yen[1] + .010, h.yen[2]], [-.10, -.25, 1], [0, -1, -.25], [.75, -.60, -.30], 26, 34); return { A: f(A), B: f(B) }; }
  const D = w.be ? [-.50, .10, .85] : [-.48, .12, .88], f = (o) => nam(o, [k * .34, -hy, -k * .10], D, [-.32, 1, 0], [.6, -.75, -.3], 16, 24);
  return mot ? { A: nam(A, [0, -hy, 0], [-.30, .10, 1], [-.12, 1, 0], [.5, -.75, -.4], 16, 24), B: null } : { A: f(A), B: f(B) };
}

const THA = .36, xoe = (g) => g && { ...g, T: [g.T[0] + .46, g.T[1] - .16, g.T[2] - .06], ng: 4, cu: 6 };
const NHANH = { di: .20, gasp: .22, clap: .26, cheer: .30 };
export function tay(all, elapsed, dt) {
  const now = performance.now() * .001;
  for (const a of all) {
    const R = a.__tay === undefined ? (a.__tay = lap(a)) : a.__tay; if (!R) continue;
    const ten = a._isMoving ? 'di' : now < a.waveUntil || a.pose === 'cheer' ? 'cheer' : a.pose; R.noi += ((a.speaking && !a._isMoving ? 1 : 0) - R.noi) * (1 - Math.exp(-dt * 5));
    const kieu = loai(a, R); if (kieu) R.tha = 0; else if (R.giu) { R.tha = a._isMoving || ten === 'cheer' || !R.vat.enabled ? 0 : THA; if (!R.tha) R.giu = null; }      // just let go: the hands first open under the thing and wait until it has left them, then come down
    if (R.tha > 0 && (a._isMoving || (R.tha -= dt) <= 0)) { R.tha = 0; R.mo = null; } if (R.giu && !kieu) { R.mo = R.giu; R.giu = null; }
    // a.__vin = { A | B: world point for that wrist, D, N, K, ng, cu, cui: how far she bends at the waist (deg), dau: head }: a hand on a door, on a handle. Holds only while the line it was set in is on (cau)
    const vin = a.__vin && !a._isMoving && !kieu && a.__vin.cau === `${window.__story?.getSceneIdx?.()}_${window.__story?.getBeatIdx?.()}` ? a.__vin : null;
    const khoa = R.tha > 0 ? 'tha' : ten + kieu + (vin ? 'vin' : '');
    if (khoa !== R.khoa) { if (R.khoa) { for (const o of [...R.ben]) o.e.forEach((_, i) => o.cu[i].copy(o.q[i])); for (const b of R.than) b.cu.copy(b.ra); R.tu = 0; R.dai = R.tha > 0 ? .10 : NHANH[ten] || .34; } R.khoa = khoa; }
    R.tu += dt; const k = mu(clamp(R.tu / R.dai, 0, 1));
    for (const b of R.than) { b.ra.copy(b.e.getLocalRotation()); if (R.who.cui && b.ten === 'head') { const v = b.ra.getEulerAngles(t3); if (Math.abs(v.x) < 80) { b.ra.setFromEulerAngles((v.x > 0 ? v.x * R.who.cui : v.x) - 3, v.y, v.z); b.e.setLocalRotation(b.ra); } }      /* she looks down with her eyes, not with her whole head: brows seen from above look cross */ if (vin?.cui && (b.ten === 'spine' || b.ten === 'head')) { b.ra.mul(qa.setFromEulerAngles(b.ten === 'spine' ? vin.cui : vin.dau ?? -vin.cui * .5, 0, 0)); b.e.setLocalRotation(b.ra); } if (k < 1) { quay(b.cu, b.ra, k, qa); b.ra.copy(qa); b.e.setLocalRotation(b.ra); } }
    const g = kieu ? cam(a, R, dt, elapsed, kieu) : R.tha > 0 && R.mo; if (kieu) { R.giu = { A: xoe(g.A), B: xoe(g.B) }; R.vat = a.heldProp.ent; }
    const toi = vin && ((o, p) => { inv.copy(a.bones.spine.e.getWorldTransform()).invert(); inv.transformPoint(t1.set(p[0], p[1], p[2]), t1); t1.sub(o.S); return { T: [t1.x * o.s / o.L, t1.y / o.L, t1.z / o.L], K: vin.K || [.6, -.8, -.2], D: vin.D || [-.1, .5, .8], N: vin.N || [-.6, -.2, .8], ng: vin.ng ?? 8, cu: vin.cu ?? 12 }; });
    for (const o of R.ben) { const s = o.s, p = vin && (s > 0 ? vin.A : vin.B), f = p ? toi(o, p) : g && (s > 0 ? g.A : g.B); dat(o, f || the(a, R, ten, elapsed, s)); o.e.forEach((e, i) => { if (k < 1) quay(o.cu[i], o.dich[i], k, o.q[i]); else o.q[i].copy(o.dich[i]); e.setLocalRotation(o.q[i]); }); }
  }
}
