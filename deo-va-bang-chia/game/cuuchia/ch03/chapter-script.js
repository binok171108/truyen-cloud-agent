// Chương 3 · Vua Tí Hon đi biển.  a: bến tàu, kho lưới, hải đăng (x -12) · b: eo biển (x 0) · c: đảo Ba Cây Dừa (x 12)
// Thuyền ba ghế chạy theo vòng bọt sóng, phao vịt buộc dây theo sau, nước rút thật rồi cả đội đi bộ về. Quả dừa thứ mười sáu là manh mối của Bé Dư.
const A = -12, B = 0, C = 12, V = 'deoem', D2R = Math.PI / 180;
const khung = (x, y, z, dist, pitch = 6, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40, ...(up ? { up } : {}) });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true];
const im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const DOI = ['call', 'doi', 'vuongmien', V], THU = { tay: 1.002 };
const kep = (v, a, b) => Math.max(a, Math.min(b, v)), muot = (t) => t * t * (3 - 2 * t), s1 = (x, a, b) => muot(kep((x - a) / (b - a), 0, 1)), lechXe = (b) => (b.xe || 0) * Math.min(1, b.k * 1.5) + (b.xe0 || 0) * Math.max(0, 1 - b.k * 1.5), gan180 = (d) => ((d + 540) % 360 + 360) % 360 - 180;
// ── đáy biển: chép đúng hàm dat(x, z) trong src/world.py
const zb = (x) => -2.0 - 1.2 * (1 - s1(x, -14.4, -13.4)) - 3.0 * (1 - s1(x, -19, -16.5)) - 1.7 * s1(x, 6.5, 8.5) - 2.6 * s1(x, 16.5, 19);
const day = (x, z) => -(0.5 + 0.7 * s1(-z, 2.6, 7.5)) * (1 - Math.max(1 - s1(x, -4.9, -3.4), s1(x, 3.4, 4.9)) * s1(z, zb(x) - 1.5, zb(x)));
const MUC = [-0.10, -0.325, -0.66];      // mặt nước: đầy, tới đầu gối, rút sạch
// ── vòng thuyền đi (giống VONG trong props.py): chặng chẵn là chở sang ở phía gần bé, chặng lẻ là vòng về phía xa
const VONG = [[-2.15, -0.50], [-0.75, -0.36], [0.75, -0.36], [2.15, -0.50], [2.92, -1.22], [2.10, -2.00], [0.70, -2.10], [-0.70, -2.10], [-2.10, -2.00], [-2.92, -1.22]];
const cr = (a, b, c, d, t) => 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t);
const vong = (u, j) => { const n = 10, i = ((Math.floor(u) % n) + n) % n, t = u - Math.floor(u), g = (k) => VONG[(i + k + n) % n][j]; return cr(g(-1), g(0), g(1), g(2), t); };
const cho = (K, s) => { const i = Math.floor(K + 1e-6), t = K - i, u = i % 2 ? 3 + 7 * t : 3 * t; return [vong(u, 0) * s, vong(u, 1)]; };
const huong = (K, s) => { const a = cho(K, s), b = cho(K + 0.02, s); return Math.atan2(b[0] - a[0], b[1] - a[1]) / D2R; };
// ── ghế, chỗ đứng, đống dừa
const GHE = [[-0.68, 0.325, 0], [0, 0.325, 0], [0.68, 0.325, 0]], LINH = [1, 2, 3, 4, 5].map((i) => `l${i}`), DUA = Array.from({ length: 15 }, (_, i) => `d${i + 1}`);
const DONG = [[4.76, -1.15, 0], [5.08, -1.50, 0], [5.40, -1.22, 0], [5.07, -1.13, 0], [5.72, -1.52, 0], [5.74, -1.16, 0], [4.76, -1.52, 0], [5.40, -1.58, 0], [5.40, -0.88, 0], [6.04, -1.34, 0], [5.24, -1.34, 1], [5.56, -1.36, 1], [4.92, -1.32, 1], [5.55, -1.02, 1], [5.38, -1.24, 2]].map(([x, z, t]) => [x, 0.145 + t * 0.235, z]);
const PHAI = DONG, TRAI = DONG.map(([x, y, z]) => [-x, y, z]), DAO = DONG.map(([x, y, z]) => [x + C - 4.25, y, z - 0.64]);
const CHUYEN = [[15, 14, 13], [12, 11, 10], [9, 8, 7], [6, 5, 4], [3, 2, 1]].map((t) => t.map((i) => `d${i}`)), VE = {}; CHUYEN.flat().forEach((d, j) => { VE[d] = TRAI[j]; });
const BO_TRAI = { com: [-5.78, -1.02], deo: [-4.86, -0.72], bedeo: [-5.30, -0.10], ngo: [-6.05, -0.30], l1: [-5.02, -1.45], l2: [-5.40, -1.68], l3: [-5.86, -1.52], l4: [-6.26, -1.70], l5: [-6.42, -1.22] };
const BO_PHAI = { com: [4.78, -0.72], deo: [5.92, -0.82], bedeo: [5.36, -0.18], ngo: [6.10, 0.0], l1: [5.02, -1.45], l2: [5.46, -1.62], l3: [6.98, -1.12], l4: [6.05, -1.42], l5: [5.42, -0.98] };
const CHE = {
  nguoi: { s: 1, len: { 0: ['deo', 'bedeo', 'ngo'], 2: ['com', 'l1', 'l2'], 4: ['l3', 'l4', 'l5'] }, ghe: { deo: 2, bedeo: 1, ngo: 0, com: 1, l1: 2, l2: 0, l3: 2, l4: 1, l5: 0 }, dich: BO_PHAI },
  dua: { s: -1, len: Object.fromEntries(CHUYEN.map((t, i) => [2 * i, t])), ghe: Object.fromEntries(CHUYEN.flatMap((t) => t.map((d, i) => [d, 2 - i]))), dich: VE },
};
const laDua = (id) => /^d\d/.test(id);
// ═════ bộ máy biển: chạy mỗi khung hình, giữ mặt nước, thuyền, phao, dây và ai đang ngồi trên đó
let M = null;
const cai = ({ world, cast, run }) => {
  if (world.__bien) return world.__bien;
  const S = M = world.__bien = { t: 0, muc: MUC[0], mucDen: null, che: 'nguoi', K: 0, K1: 0, giu: 0, nhanh: 1, xong: new Set(), tu: null, x: -2.15, z: -0.5, h: 90, chim: 0, chimT: 0, vc: 0, nghieng: 0, can: 0, ngoi: new Map(), bay: new Map(), coPhao: false, day: true, px: -4.4, pz: -0.5, ph: 90, phaoDen: null, song: 0, xi: 0, xanh: 0, xe: null, troi: null, hong: {} };
  const P = world.props, v = new pc.Vec3(), q = new pc.Quat(), q2 = new pc.Quat(), nuoc = world.root.findByName('Water'), h0 = world.heightFn, A_ = cast.actors;
  const cao = S.cao = (x, z) => { const d = day(x, z); return d < -0.004 ? d : h0(x, z); }; world.heightFn = cao;
  for (const a of Object.values(A_)) if (!a.spec.hover) a.heightFn = (x, z) => a.__Y ?? cao(x, z);
  const hop = S.hop = (o) => { P.thuyen.getWorldTransform().transformPoint(v.set(...o), v); return [v.x, v.y, v.z]; };
  const hong = (a) => (S.hong[a.spec.id] ??= Math.max(0.05, a.bones.legA.e.getPosition().y - a.wrap.getPosition().y));
  // chỗ của người hay đồ đang ngồi: [x, y, z, hướng]
  const ghe = S.ghe = (id, r) => {
    const a = A_[id]; if (r.tren === 'thuyen') { const p = hop([r.o[0], r.o[1], r.o[2]]), nh = (r.dx || 0) ? 0 : 0; return [p[0], p[1] + (a ? 0.09 - hong(a) : 0.13) + nh, p[2], r.h ?? kep(gan180(S.h), -150, 150) * 0.42]; }
    if (r.tren === 'phao') { const y = P.phao.getPosition().y; return [S.px, Math.max(y - 0.075, cao(S.px, S.pz)), S.pz, r.h ?? kep(gan180(S.ph), -150, 150) * 0.3]; }
    const b = A_[r.tren]; if (b) { const w = b.wrap.getPosition(), g = b.curYaw * D2R; return [w.x + Math.sin(g) * r.o[2] + Math.cos(g) * r.o[0], w.y + r.o[1], w.z + Math.cos(g) * r.o[2] - Math.sin(g) * r.o[0], b.curYaw]; }
    const e = P[r.tren].getPosition(); return [e.x + r.o[0], e.y + r.o[1] - (a && r.ngoi !== false ? hong(a) : 0), e.z + r.o[2], r.h ?? 0];
  };
  const dat = (id, p, a = A_[id]) => { if (!a) { P[id].setPosition(p[0], p[1], p[2]); return; } a.waypoints = []; a.curX = a.__cx = p[0]; a.curZ = a.__cz = p[2]; a.__Y = p[1]; };
  // nhảy phốc: cả người lẫn đồ; den là điểm, hay một chỗ ngồi { tren, o, … }
  S.nhay = (id, den, { ms = 620, cao: c = 0.55, vong: vg = 0, xong, tre = 0, face, xoay = 0 } = {}, now = false) => {
    const a = A_[id], e = P[id], toi = Array.isArray(den) ? () => [den[0], den.length === 3 ? den[1] : cao(den[0], den[1]), den.at(-1)] : () => ghe(id, den), dap = () => { S.bay.delete(id); const p = toi(); if (Array.isArray(den)) { S.ngoi.delete(id); if (a) { a.__Y = null; a.wrap.setLocalEulerAngles(0, 0, 0); a.holder.setLocalPosition(0, 0, 0); const yaw = face ? Math.atan2(face[0] - p[0], face[1] - p[2]) / D2R : a.curYaw; cast.setActorImmediate(id, { x: p[0], z: p[2], yaw, pose: 'idle', ignoreCollisions: false }); } else dat(id, p); } else { S.ngoi.set(id, { ...den, h1: a?.curYaw }); if (a) cast.setActorImmediate(id, { x: a.curX, z: a.curZ, yaw: ghe(id, den)[3], pose: 'idle', ignoreCollisions: true }); } if (e) { e.enabled = true; e.__touched = true; } for (const k of xong || []) run(k, now); };
    if (e) { for (const o of Object.values(A_)) if (o.heldProp?.ent === e) cast.releaseProp(o.spec.id); e.__anim = null; if (e.parent !== world.root) { const w = e.getPosition().clone(); e.reparent(world.root); e.setPosition(w); e.setLocalScale(1, 1, 1); } }
    if (now) { dap(); return; } S.bay.set(id, { t: -tre / 1000, ms: ms / 1000, c, vg, toi, dap, p0: null, a, e, xoay, xe: !Array.isArray(den) && A_[den.tren] ? 0.9 : 0, xe0: A_[S.ngoi.get(id)?.tren] ? 0.9 : 0 }); };
  // việc ở bến: len = lên thuyền lúc rời bến chẵn, tới bến lẻ thì xuống
  const lenBen = (n, now) => { const D = CHE[S.che]; if (S.xong.has(`l${n}`) || !D.len[n]) return false; S.xong.add(`l${n}`); D.len[n].filter((id) => S.ngoi.get(id)?.tren !== 'thuyen').forEach((id, i) => S.nhay(id, { tren: 'thuyen', o: GHE[D.ghe[id]] }, { ms: 430, tre: i * 70, cao: 0.5, vong: 0.45 }, now)); return true; };
  const xuongBen = (n, now) => { const D = CHE[S.che]; if (n % 2 === 0 || S.xong.has(`x${n}`) || !D.len[n - 1]) return false; S.xong.add(`x${n}`); D.len[n - 1].forEach((id, i) => { const g = D.dich[id]; S.nhay(id, g, { ms: 520, tre: i * 90, cao: 0.6, vong: 0.35, face: [g[0] * 0.75, 3], xoay: laDua(id) ? 400 : 0 }, now); }); return true; };
  // đặt ngay trạng thái khi thuyền đã ở chặng K
  S.toi = (che, K, { len0 = false } = {}) => {
    const D = CHE[che]; if (S.che !== che) { S.che = che; S.xong.clear(); S.K = 0; } S.tu = null; for (const [, b] of [...S.bay]) b.dap();
    if (K < S.K - 1e-6) { S.xong.clear(); for (const id of Object.values(D.len).flat()) S.ngoi.delete(id); } for (let n = 0; n <= K + 1e-6; n++) { if (n % 2) xuongBen(n, true); else if (n < K - 1e-6 || (n === 0 && len0)) lenBen(n, true); }
    S.K = S.K1 = K; S.giu = 0; [S.x, S.z] = cho(K, D.s); S.h = huong(Math.max(0, K - 0.001), D.s); datThuyen(0); const e = hop([-1.4, 0.3, 0]), g = S.h * D2R; if (!S.phaoDen) { S.px = e[0] - Math.sin(g) * 0.92; S.pz = e[2] - Math.cos(g) * 0.92; S.ph = S.h; } datPhao(0); for (const [id, r] of S.ngoi) if (A_[id]) { const p = ghe(id, r); cast.setActorImmediate(id, { x: p[0], z: p[2], yaw: p[3], pose: 'idle', ignoreCollisions: true }); r.h1 = p[3]; }
  };
  const datThuyen = (dt) => {
    const n = S.muc - 0.165 - 0.20 * S.chim, d = cao(S.x, S.z) + 0.005, can = n <= d; S.can += ((can ? 1 : 0) - S.can) * Math.min(1, dt ? dt * 5 : 1); const y = Math.max(n, d) + (can ? 0 : Math.sin(S.t * 1.9) * 0.012);
    const rl = S.can * 14 + (1 - S.can) * (Math.sin(S.t * 1.5) * 2.0 + S.nghieng); P.thuyen.setPosition(S.x, y + S.can * 0.06, S.z); q.setFromEulerAngles(0, S.h - 90, 0); q2.setFromEulerAngles(rl, 0, (1 - S.can) * Math.sin(S.t * 1.1) * 1.2 - S.can * 2); P.thuyen.setRotation(q.mul(q2)); S.rl = rl;
  };
  const datPhao = (dt) => {
    if (!S.coPhao) { P.phao.enabled = false; P.dayt.enabled = false; return; } P.phao.enabled = true; P.phao.__touched = true; const e = hop([-1.40, 0.42, 0]), qx = S.px, qz = S.pz;
    if (S.phaoDen) { const D = S.phaoDen; D.t = Math.min(1, D.t + dt * 1000 / D.ms); const k = muot(D.t); D.p0 ||= [S.px, S.pz]; S.px = D.p0[0] + (D.x - D.p0[0]) * k; S.pz = D.p0[1] + (D.z - D.p0[1]) * k + Math.sin(Math.PI * k) * 0.7; S.ph += gan180((D.h ?? 60) - S.ph) * Math.min(1, dt * 4); } else {
      const dx = S.px - e[0], dz = S.pz - e[2], d = Math.hypot(dx, dz) || 1, L = 0.92; if (d > L) { S.px = e[0] + dx / d * L; S.pz = e[2] + dz / d * L; } { const f = S.h * D2R, ax = S.px - S.x, az = S.pz - S.z, l = ax * Math.sin(f) + az * Math.cos(f), w = ax * Math.cos(f) - az * Math.sin(f), w1 = (w < 0 ? -1 : 1) * 0.84; if (Math.abs(l) < 1.6 && Math.abs(w) < 0.84) { const k = Math.min(1, dt * 9) * (w1 - w); S.px += k * Math.cos(f); S.pz -= k * Math.sin(f); } } if (d < 0.7) { S.px += dx / d * dt * 1.2; S.pz += dz / d * dt * 1.2; } S.ph += gan180(Math.atan2(e[0] - S.px, e[2] - S.pz) / D2R - S.ph) * Math.min(1, dt * 7 + (dt ? 0 : 1)); }
    if (dt) { const dx = S.px - qx, dz = S.pz - qz, d = Math.hypot(dx, dz), m = 6.9 * dt; if (d > m) { S.px = qx + dx / d * m; S.pz = qz + dz / d * m; } }
    const g = cao(S.px, S.pz) + 0.115 * (1 - S.xi * 0.72), y = Math.max(S.muc - 0.02 + Math.sin(S.t * 2.3) * 0.02 * (1 + S.song), g), noi_ = S.muc - 0.02 > g ? 1 : 0, r = P.phao, R = noi_ * (2.5 + S.song * 7); r.setPosition(S.px, y, S.pz); q.setFromEulerAngles(0, S.ph - 90, 0); q2.setFromEulerAngles(Math.sin(S.t * 2.6) * R, S.xiL || 0, Math.sin(S.t * 1.9 + 1) * R * 0.7); r.setRotation(q.mul(q2)); r.setLocalScale(1 + S.xi * 0.16, 1 - S.xi * 0.74, 1 + S.xi * 0.16);
    const D = P.dayt; D.enabled = S.day; D.__touched = true; if (S.day) { const g2 = S.ph * D2R, b = [S.px + Math.sin(g2) * 0.36, y + 0.10 * (1 - S.xi), S.pz + Math.cos(g2) * 0.36], dx = b[0] - e[0], dy = b[1] - e[1], dz = b[2] - e[2], L = Math.hypot(dx, dy, dz); D.setPosition(...e); D.setLocalScale(1, 1, L); D.setEulerAngles(-Math.asin(dy / L) / D2R, Math.atan2(dx, dz) / D2R, 0); }
  };
  const truoc = (dt) => {
    S.t += dt; if (S.mucDen) { const D = S.mucDen; D.t = Math.min(1, D.t + dt * 1000 / D.ms); S.muc = D.a + (D.b - D.a) * muot(D.t); if (D.t >= 1) S.mucDen = null; }
    S.vc += ((S.chimT - S.chim) * 60 - S.vc * 7) * dt; S.chim += S.vc * dt;
    if (S.tu) { const D = S.tu; D.t = Math.min(1, D.t + dt * 1000 / D.ms); const k = muot(D.t), b = (j) => (1 - k) ** 3 * D.p[0][j] + 3 * k * (1 - k) ** 2 * D.p[1][j] + 3 * k * k * (1 - k) * D.p[2][j] + k ** 3 * D.p[3][j], x = b(0), z = b(1), hh = k > 0.86 || D.t === 0 ? D.h : Math.atan2(x - S.x, z - S.z) / D2R; S.h += gan180(hh - S.h) * Math.min(1, dt * 5); S.x = x; S.z = z; if (D.t >= 1) S.tu = null; } else {
      const s = CHE[S.che].s; if (S.giu > 0) S.giu -= dt; else if (S.K1 > S.K + 1e-6) {
        const n = Math.floor(S.K + 1e-6), dau = S.K - n < 1e-6; if (dau && n % 2 === 0 && lenBen(n, false)) { S.giu = 0.42 / S.nhanh; } else { const v_ = (n % 2 ? 0.76 : 1.02) * (S.nhanh > 1 ? (n % 2 ? 1.08 : 1.6) : 1), con = S.K1 - S.K, K = Math.min(S.K1, n + 1, S.K + v_ * dt * Math.min(1, 0.35 + con * 3)); S.K = K; if (K >= n + 1 - 1e-6 && xuongBen(n + 1, false)) S.giu = 0.30 / S.nhanh; } }
      const p = cho(S.K, s), x0 = S.x; S.x = p[0]; S.z = p[1]; const h1 = huong(S.K > 0 && S.K - Math.floor(S.K + 1e-6) < 1e-6 ? S.K - 0.021 : S.K, s), dh = gan180(h1 - S.h); S.h += dh * Math.min(1, dt * 9); S.nghieng += ((S.K1 > S.K ? kep(dh * 0.5, -9, 9) : 0) - S.nghieng) * Math.min(1, dt * 4); void x0; }
    datThuyen(dt); datPhao(dt);
    if (P.vetsong.enabled) { P.vetsong.setPosition(B, S.muc + 0.012, 0.5); P.vetsong.setLocalScale(CHE[S.che].s, 1, 1); }
    if (S.xe) { const X = S.xe; X.t += dt; const e = P.xe1, f = Math.min(1, X.t * 2), j = Math.abs(Math.sin(X.t * 9)); e.setPosition(X.x, X.y + j * 0.05 * f, X.z); e.setLocalEulerAngles(0, X.r, Math.sin(X.t * 9) * 7 * f); }
    if (S.troi) { const T = S.troi; P.d16.setPosition(T.x + Math.sin(S.t * 0.7) * 0.06, S.muc + 0.075 + Math.sin(S.t * 1.7) * 0.022, T.z); P.d16.setLocalEulerAngles(0, 0, Math.sin(S.t * 1.3) * 9); }
    for (const [id, r] of S.ngoi) if (!S.bay.has(id)) { const p = ghe(id, r), a = A_[id]; if (r.nay) p[1] += Math.abs(Math.sin(S.t * 9 + 0.5)) * r.nay; dat(id, p); if (a && A_[r.tren]) a.curX = p[0] + 0.9; if (a && !r.tuDo) { a.goalYaw = r.h1 = (r.h1 ?? p[3]) + gan180(p[3] - (r.h1 ?? p[3])) * Math.min(1, dt * 6); } }
    for (const [id, b] of [...S.bay]) { b.t += dt; if (b.t < 0) continue; if (!b.p0) { const w = b.a ? b.a.wrap.getPosition() : b.e.getPosition(); b.p0 = [w.x, w.y, w.z]; if (b.e) { b.e.enabled = true; b.e.__touched = true; } S.ngoi.delete(id); }
      const k = Math.min(1, b.t / b.ms), g = b.toi(), s = Math.sin(Math.PI * k); dat(id, [b.p0[0] + (g[0] - b.p0[0]) * k, b.p0[1] + (g[1] - b.p0[1]) * k + s * b.c, b.p0[2] + (g[2] - b.p0[2]) * k + s * b.vg]); b.k = k; if (b.xe || b.xe0) b.a.curX = b.a.__cx + lechXe(b); if (b.a && Math.hypot(g[0] - b.p0[0], g[2] - b.p0[2]) > 0.3) b.a.goalYaw = kep(Math.atan2(g[0] - b.p0[0], g[2] - b.p0[2]) / D2R, -80, 80); if (b.xoay) b.e.setLocalEulerAngles(0, 0, -b.xoay * k); if (k >= 1) b.dap(); }
  };
  const chan = (a, g) => { for (const [k, s] of [['legA', 1], ['legB', -1]]) { const b = a.bones[k]; if (!b) continue; b.e.setLocalRotation(q.setFromEulerAngles(g, 0, s * 9).clone().mul(b.bq)); const c = a.__chan0 ||= {}; c[k] ||= b.e.getLocalScale().clone(); b.e.setLocalScale(c[k].x, c[k].y * 0.52, c[k].z); a.__co = true; } };
  const duoi = (a) => { if (!a.__co) return; a.__co = false; for (const k in a.__chan0) a.bones[k].e.setLocalScale(a.__chan0[k]); };
  const sau_ = () => {
    for (const [id, a] of Object.entries(A_)) if (a.__co && (!S.ngoi.has(id) || S.ngoi.get(id).tren === 'phao')) duoi(a);
    for (const [id, r] of S.ngoi) { const a = A_[id]; if (!a || S.bay.has(id)) continue; a.curX = a.__cx; a.curZ = a.__cz; const p = ghe(id, r); if (r.nay) p[1] += Math.abs(Math.sin(S.t * 9 + 0.5)) * r.nay; a.wrap.setLocalPosition(p[0], p[1], p[2]); a.shadow.enabled = false; const n = r.tren === 'thuyen' ? S.rl * 0.8 : r.tren === 'phao' ? Math.sin(S.t * 2.6) * (2 + S.song * 9) * (S.muc > -0.5 ? 1 : 0) : r.nay ? Math.sin(S.t * 9) * 6 : 0; a.wrap.setLocalEulerAngles(0, 0, r.tren === 'thuyen' ? -n * 0.4 : n); if (r.tren === 'thuyen' || r.ngoi) chan(a, -82); else if (A_[r.tren]) { chan(a, -58); a.curX = a.__cx + 0.9; } }
    for (const [, b] of S.bay) if (b.a && b.p0) { b.a.curX = b.a.__cx + lechXe(b); b.a.curZ = b.a.__cz; b.a.wrap.setLocalPosition(b.a.__cx, b.a.__Y, b.a.__cz); b.a.shadow.enabled = false; }
  };
  const up0 = cast.update, on0 = world.onUpdate; cast.update = (el, dt) => { truoc(Math.min(dt, 0.05)); up0(el, dt); sau_(); }; world.onUpdate = (el, dt) => { on0?.(el, dt); nuoc.setPosition(0, S.muc + Math.sin(el * 0.8) * 0.010, 0); };
  S.don = () => { S.ngoi.clear(); S.bay.clear(); S.xong.clear(); S.tu = S.phaoDen = S.mucDen = S.xe = S.troi = null; S.K = S.K1 = 0; S.nhanh = 1; S.chim = S.chimT = S.vc = S.song = S.xi = S.nghieng = 0; S.day = true; for (const a of Object.values(A_)) { a.__Y = null; if (!a.spec.hover) { a.wrap.setLocalEulerAngles(0, 0, 0); a.curX = a.curX; } } };
  return S;
};
// ── cái ná (trang 6): hai cọc ở NX ± .475, các bạn biển b1..b30
const NX = 2.35, NZ = -2.0, BIEN = Array.from({ length: 30 }, (_, i) => `b${i + 1}`), LOAI = (i) => (i < 18 ? (i % 2 ? 'cuax' : 'cua') : i < 21 ? 'ocbien' : i < 24 ? 'saob' : i === 24 ? 'sua' : i < 27 ? 'suacon' : 'canoc');
let N = null;
const toMau = (cast, k) => { const a = cast.actors[V]; a.__mx ||= a.holder.findComponents('render').flatMap((r) => r.meshInstances).filter((m) => /luoi|vertex/i.test(m.material.name + m.node.name) || !m.material.opacityMap); for (const m of a.__mx) { m.material.emissive = new pc.Color(0.24 * k, 0.56 * k, 0.17 * k); m.material.update(); } };
const calls = {
  // trạng thái đầu của từng cảnh
  canh(ctx, n) {
    if (N && n < 5) N.tat();
    const { world, cast, now } = ctx, S = cai(ctx), P = world.props, hien = (k, b) => { P[k].enabled = b; P[k].__touched = true; }; if (now) { S.don(); calls.xanh(ctx, 0, 0); }
    for (const l of LINH) { const g = n === 1 ? LINH1[l] : n === 2 ? BO_TRAI[l] : n === 3 ? LINH3[l] : BO_PHAI4[l]; if (now || n !== 3) { S.ngoi.delete(l); P[l].setPosition(g[0], S.cao(...g), g[1]); P[l].setLocalEulerAngles(0, g[2] || 0, 0); } hien(l, true); }
    if (n === 1) { S.muc = MUC[0]; S.coPhao = false; S.x = A + 3.35; S.z = -3.35; S.h = 82; S.tu = { p: [[S.x, S.z], [S.x, S.z], [S.x, S.z], [S.x, S.z]], t: 0, ms: 1e12, h: 82 }; }
    if (n === 2) { S.muc = MUC[0]; if (now) { S.coPhao = false; S.toi('nguoi', 0); } }
    if (n === 3) { S.muc = MUC[0]; S.coPhao = true; if (now) { S.toi('nguoi', 5); S.phaoDen = { x: 3.95, z: 0.35, h: 60, t: 1, ms: 1 }; for (const [id, g] of Object.entries(CHAPTER_SCRIPT.scenes[2].startActors)) cast.setActorImmediate(id, { x: g.x, z: g.z, yaw: g.yaw, pose: 'idle' }); } }
    if (n === 4 || n === 5) { S.coPhao = true; S.phaoDen = null; S.day = true; S.song = 0; for (let i = 0; i < 15; i++) { const d = `d${i + 1}`; hien(d, true); P[d].setPosition(...PHAI[i]); P[d].setLocalEulerAngles(0, i * 70, (i % 3) * 8); } S.toi('dua', 0); if (now) S.nhay(V, { tren: 'phao', o: [0, 0, 0] }, {}, true); hien('banhlai', true); if (n === 4) { S.muc = MUC[0]; hien('d16', true); P.d16.setPosition(5.86, 0.145, -0.56); } }
    if (n === 5) { S.day = false; S.toi('dua', 9); S.muc = MUC[2]; S.toi('dua', 9); hien('d16', false); }
  },
  thuyenden(ctx) { const S = cai(ctx); if (ctx.now) return; S.tu = { p: [[S.x, S.z], [-5.2, -3.7], [-3.1, -2.6], cho(0, 1)], t: 0, ms: 5200, h: huong(0, 1) }; S.che = 'nguoi'; S.K = S.K1 = 0; S.xong.clear(); },
  len(ctx, id, g, o = {}) { const S = cai(ctx); if (S.ngoi.get(id)?.tren === 'thuyen' && !ctx.now) return; if (S.tu) S.toi('nguoi', 0); S.nhay(id, { tren: 'thuyen', o: g }, { ms: 640, cao: 0.6, vong: 0.32, ...o }, ctx.now); },
  // chốt chỗ ngồi: ba = ba bạn ngồi ba ghế, bon = vua chen vào giữa
  ba(ctx) { calls.ngoiyen(ctx, { deo: 0.68, bedeo: 0, ngo: -0.68 }); },
  bon(ctx) { calls.ngoiyen(ctx, { deo: 0.80, bedeo: -0.27, ngo: -0.80, [V]: 0.27 }); },
  ngoiyen(ctx, G) { const S = cai(ctx); if (S.tu) S.toi('nguoi', 0); for (const [id, x] of Object.entries(G)) { const r = S.ngoi.get(id); if (r?.tren !== 'thuyen' || S.bay.has(id)) S.nhay(id, { tren: 'thuyen', o: [x, 0.325, 0] }, {}, true); else { const d = Math.abs(r.o[0] - x); r.o = [x, 0.325, 0]; if (d > 0.08) { const p = S.ghe(id, r); ctx.cast.setActorImmediate(id, { x: p[0], z: p[2], yaw: p[3], pose: 'idle', ignoreCollisions: true }); } } } },
  dich(ctx, id, dx) { const S = cai(ctx), r = S.ngoi.get(id); if (!r) return; const x0 = r.o[0]; if (ctx.now) { r.o = [dx, r.o[1], 0]; return; } ctx.world.tween(260, (k) => { r.o = [x0 + (dx - x0) * muot(k), r.o[1], 0]; }); },
  chim(ctx, k) { const S = cai(ctx); S.chimT = k; if (ctx.now) { S.chim = k; S.vc = 0; } },
  phao(ctx) { const S = cai(ctx); S.coPhao = true; S.day = true; S.phaoDen = null; S.px = -4.40; S.pz = -0.72; },
  vaophao(ctx, o = {}) { const S = cai(ctx); S.coPhao = true; if (S.ngoi.get(V)?.tren === 'phao' && !S.bay.has(V)) return; S.nhay(V, { tren: 'phao', o: [0, 0, 0] }, { ms: 700, cao: 0.75, vong: 0.45, ...o }, ctx.now); },
  dat(ctx, che, K) { const S = cai(ctx); if (!ctx.now && S.che === che && S.K >= K - 1e-3 && !S.bay.size) return; S.toi(che, K); S.nhanh = 1; },      // xong một đoạn chèo
  di(ctx, che, K, nhanh = 1) { const S = cai(ctx); if (ctx.now) { S.toi(che, K); return; } S.nhanh = nhanh; S.K1 = K; },
  phaoden(ctx, x, z, h, ms) { const S = cai(ctx); if (!ctx.now && S.phaoDen?.x === x) return; S.day = false; S.phaoDen = { x, z, h, ms, t: ctx.now ? 1 : 0, p0: ctx.now ? [x, z] : null }; if (ctx.now) { S.px = x; S.pz = z; S.ph = h; } },
  song(ctx, k) { cai(ctx).song = k; },
  muc(ctx, i, ms = 0) { const S = cai(ctx); if (ctx.now || !ms) { S.muc = MUC[i]; S.mucDen = null; } else S.mucDen = { a: S.muc, b: MUC[i], t: 0, ms }; },
  xanh(ctx, k, ms = 900) { const S = cai(ctx), a = S.xanh, me = S.xm = {}; if (ctx.now || !ms) { S.xanh = k; toMau(ctx.cast, k); return; } ctx.world.tween(ms, (t) => { if (S.xm !== me) return; S.xanh = a + (k - a) * t; toMau(ctx.cast, S.xanh); }); },
  xuong(ctx, id, x, z, face, o = {}) { const S = cai(ctx); if (!S.ngoi.has(id) && !S.bay.has(id)) { if (ctx.now) ctx.run(['enter', id, [x, z], face], true); return; } S.nhay(id, [x, z], { ms: 640, cao: 0.5, face, ...o }, ctx.now); },
  nhayden(ctx, id, x, z, face, o = {}) { cai(ctx).nhay(id, [x, z], { ms: 640, cao: 0.5, face, ...o }, ctx.now); },
  tren(ctx, id, tren, o, them = {}, ms = 720) { cai(ctx).nhay(id, { tren, o, ...them }, { ms, cao: 0.7, vong: 0.3 }, ctx.now || Boolean(ctx.cast.actors.deo.waypoints?.length)); },
  xi(ctx, ms) { const S = cai(ctx); if (ctx.now || !ms) { S.xi = 1; S.xiL = 0; S.day = false; return; } S.day = false; let l = 0; ctx.world.tween(ms, (k) => { S.xi = muot(k); S.xiL = Math.sin(k * 70) * 16 * (1 - k); const n = Math.floor(k * 22); if (n !== l && k < 0.95) { l = n; ctx.run(['emit', 'bubbles', [S.px + 0.44, ctx.world.props.phao.getPosition().y + 0.16, S.pz + 0.05], { n: 3 }]); } }); },
  // chai: trôi vào, vọt lên cao, rơi trúng đầu vua, nảy xuống cát
  chai({ world, cast, now, run }) {
    const e = world.props.chai, me = e.__anim = {}, a = cast.actors[V], r = CHAI, dat = (x, y, z, g) => { e.setPosition(x, y, z); e.setLocalEulerAngles(0, 14, g); }; e.enabled = true; e.__touched = true; if (now) { dat(r[0], 0.07, r[1], 0); return; } let cop = false, q1 = null;
    world.tween(4300, (k) => { if (e.__anim !== me) return; const t = k * 4.3; if (t < 1.6) { const f = t / 1.6; dat(CH0[0] + (CH1[0] - CH0[0]) * f, -0.07 + Math.sin(t * 5) * 0.03, CH0[1] + (CH1[1] - CH0[1]) * f, 10 + Math.sin(t * 4) * 14); return; }
      const dx = a.curX, dz = a.curZ + 0.02, H = 0.60; if (t < 2.75) { const f = (t - 1.6) / 1.15; dat(CH1[0] + (dx - CH1[0]) * f, -0.07 + (H + 0.07) * f + Math.sin(Math.PI * Math.pow(f, 0.8)) * 1.25, CH1[1] + (dz - CH1[1]) * f, f * 720 + 90 * f); return; }
      if (!cop) { cop = true; run(['dang', V, { s: [1.65, 0.34, 1.65], y: 0 }, 70]); run(['emit', 'star', [dx, 0.42, dz + 0.1], { n: 12 }]); run(['pose', V, 'gasp', [dx, 3]]); } if (t < 3.35) { q1 = 0.30; dat(dx, 0.30 + Math.abs(Math.sin((t - 2.75) * 16)) * 0.03, dz, 90 * (1 - Math.min(1, (t - 2.75) * 8))); return; }
      const f = kep((t - 3.35) / 0.6, 0, 1); if (f > 0 && cop !== 2) { cop = 2; run(['dang', V, null, 200]); run(['nhun', V, 0.12, 2, 700]); } dat(dx + (r[0] - dx) * f, q1 + (0.07 - q1) * f + Math.sin(Math.PI * f) * 0.5, dz + (r[1] - dz) * f, -360 * (1 - f)); });
  },
  // ống nhòm trên mắt Ngô: nguoc = cầm ngược
  nhom(ctx, nguoc) { const e = ctx.world.props.ongnhom, a = ctx.cast.actors.ngo, h = a.bones.head.e, k = 1 / a.normScale; for (const o of Object.values(ctx.cast.actors)) if (o.heldProp?.ent === e) ctx.cast.releaseProp(o.spec.id); e.enabled = true; e.__touched = true; if (e.parent !== h) e.reparent(h); const c = nguoc ? 1.15 : 1; e.setLocalScale(k * c, k * c, k * c); const m = a.bones.eyes.e.getLocalPosition(), z = m.z + 0.03 * k; const cuoi = nguoc ? 1 : 0, a0 = e.__ng ?? cuoi; e.__ng = cuoi; const dat = (g) => { e.setLocalEulerAngles(0, g * 180, 0); e.setLocalPosition(m.x * 0, m.y + 0.004 * k, z + (g * 0.33 + Math.sin(Math.PI * g) * 0.16) * k); }; if (ctx.now || a0 === cuoi) dat(cuoi); else ctx.world.tween(700, (t) => { if (e.__ng === cuoi) dat(a0 + (cuoi - a0) * muot(t)); }); },
  // tay Dẻo chui lên từ hố kia, lắc lư, rồi vỗ vai
  taychui(ctx, on = 1) {
    const { world, now, run, cast } = ctx, e = world.props.taydeo, d = world.P.node('taydeo/doc'), b = world.P.node('taydeo/ban'), me = e.__anim = {}; e.enabled = Boolean(on); e.__touched = true; if (!on) return; const H = 0.56, dat = (h, g, vo) => { d.setLocalScale(1, Math.max(0.02, h), 1); b.setLocalPosition(0, h, 0); b.setLocalEulerAngles(0, 0, 62 * (1 - g) - vo); };
    if (now) { dat(0.02, 0, 0); e.enabled = false; return; } dat(0.02, 0, 0); let n = 0;
    world.tween(7000, (k) => { if (e.__anim !== me) return; const t = k * 7, u = kep((t - 1.2) / 1.0, 0, 1), h = 0.02 + (H + 0.12 - 0.02) * (1 - (1 - u) ** 3) - 0.12 * s1(t, 2.7, 3.0), g = s1(t, 2.6, 2.95), vo = t > 3 ? Math.max(0, Math.sin((t - 3) * 9)) : 0; e.setLocalEulerAngles(0, t < 2.6 ? Math.sin(t * 6) * 35 : 0, 0); dat(h, g, -vo * 26 * 0 + (vo ? -vo * 22 : 0)); const m = Math.floor((t - 3) * 9 / Math.PI / 2 + 0.5); if (t > 3 && m > n && m < 5) { n = m; run(['nhun', 'deo', 0.03, 1, 200]); run(['emit', 'star', [cast.actors.deo.curX - 0.1, 0.62, cast.actors.deo.curZ + 0.1], { n: 2 }]); } });
  },
  // mười sáu quả dừa phun lên khỏi hố, rơi thành đống
  phun(ctx) { const S = cai(ctx), P = ctx.world.props; DUA.concat('d16').forEach((d, i) => { const g = i < 15 ? DAO[i] : [C + 2.10, 0.145, -1.90]; P[d].enabled = false; P[d].__touched = true; P[d].setPosition(HO1[0], 0.0, HO1[1]); S.nhay(d, g, { ms: 760, tre: 150 + i * 120, cao: 1.15 + (i % 3) * 0.18, vong: 0.1, xoay: 540 }, ctx.now); }); },
  // cần chọn số chuyến: n nhóm ba quả nhảy lên, sáng lên
  nhom3(ctx, n) { const { world, now, run } = ctx; CHUYEN.forEach((t, i) => t.forEach((d, j) => { const e = world.props[d], on = i < n; run(['glow', d, on ? 0.34 : 0, now ? 0 : 160]); if (on && i === n - 1 && !now) { const p = PHAI[DUA.indexOf(d)], me = e.__anim = {}; world.tween(460, (k) => { if (e.__anim !== me) return; e.setPosition(p[0], p[1] + Math.sin(Math.PI * k) * (0.30 + j * 0.05), p[2]); }); } })); },
  // quả thứ mười sáu tự lăn đi sau lưng Bé Dẻo rồi tõm xuống nước
  trondi(ctx) { const e = ctx.world.props.d16, S = cai(ctx), me = e.__anim = {}; if (ctx.now) { e.enabled = false; return; } const p0 = [5.86, -0.56], p1 = [6.45, 1.75], p2 = [2.9, 1.35]; let tom = false; ctx.world.tween(5600, (k) => { if (e.__anim !== me) return; const t = k * 5.6; if (t < 0.9) { e.setLocalEulerAngles(0, 0, Math.sin(t * 16) * 7); return; } const f = s1(t, 0.9, 5.6), x = (1 - f) ** 2 * p0[0] + 2 * f * (1 - f) * p1[0] + f * f * p2[0], z = (1 - f) ** 2 * p0[1] + 2 * f * (1 - f) * p1[1] + f * f * p2[1], y = Math.max(S.cao(x, z) + 0.145, S.muc + 0.03 + Math.sin(t * 4) * 0.015); e.setPosition(x, y, z); e.setLocalEulerAngles(0, 0, (6.0 - x) / 0.15 / D2R); if (!tom && S.cao(x, z) < -0.22) { tom = true; ctx.run(['emit', 'drops', [x, 0, z], { n: 14 }]); } if (k >= 1) e.enabled = false; }); },
  ki(ctx, ms = 3000) { const n = ctx.world.P.node('toluat/net'); if (!n) return; n.enabled = true; const me = n.__ki = {}; if (ctx.now || !ms) { n.setLocalScale(1, 1, 1); return; } ctx.world.tween(ms, (k) => { if (n.__ki === me) n.setLocalScale(1, Math.max(0.01, k), 1); }); },
  toluat(ctx, on = 1) { const S = cai(ctx), e = ctx.world.props.toluat, me = e.__anim = {}; e.enabled = Boolean(on); e.__touched = true; if (!on) return; const dat = () => { e.setPosition(S.px + 0.40, 0.80 + Math.sin(S.t * 2.3) * 0.02 + S.muc, S.pz + 0.30); e.setLocalEulerAngles(-4, -16, Math.sin(S.t * 2.2) * 5); }; dat(); if (!ctx.now) ctx.world.tween(3e5, () => { if (e.__anim === me && e.enabled) dat(); }); },
  // mười hai quả chia vào ba xe
  lenxe(ctx) { const S = cai(ctx), P = ctx.world.props; CHUYEN.slice(0, 4).flat().forEach((d, i) => { const x = Math.floor(i / 4), o = [[-0.13, 0.36, 0.13], [0.13, 0.36, 0.13], [-0.13, 0.36, -0.15], [0.13, 0.36, -0.15]][i % 4]; void P; S.nhay(d, { tren: `xe${x + 1}`, o }, { ms: 620, tre: 200 + (i % 4) * 330 + x * 90, cao: 0.8, xoay: 360 }, ctx.now); }); },
  xelac(ctx, on = 1) { const S = cai(ctx); S.xe = on ? { t: 0, x: XE[0][0], y: 0, z: XE[0][1], r: -90 } : null; for (const d of CHUYEN[0].concat(CHUYEN[1][0])) { const r = S.ngoi.get(d); if (r) r.nay = on ? 0.06 : 0; } },
  troi(ctx) { const S = cai(ctx), e = ctx.world.props.d16; e.enabled = true; e.__touched = true; e.__anim = null; S.troi = { x: -1.0, z: -5.6 }; const m = ctx.world.props.mat1; void m; },
};
const CH0 = [A + 0.35, -3.2], CH1 = [A + 0.62, -2.35], CHAI = [A + 0.66, -1.78], HO1 = [C - 0.66, -0.86], HO2 = [C - 1.79, -1.12], XE = [[-6.45, -0.90], [-7.35, -0.90], [-8.25, -0.90]];
const LINH1 = { l1: [A - 1.05, -1.02, 20], l2: [A - 1.45, -1.32, 15], l3: [A - 1.62, -0.88, 25], l4: [A - 2.0, -0.55, 28], l5: [A - 1.22, -0.55, 18] }, LINH3 = { l1: [C - 3.30, -0.95, 30], l2: [C - 3.62, -0.62, 30], l3: [C - 3.70, -1.15, 25], l4: [C - 4.10, -1.30, 25], l5: [C - 4.05, -0.85, 35] }, BO_PHAI4 = { l1: [7.55, -1.35, -20], l2: [7.95, -1.05, -25], l3: [7.95, -1.6, -20], l4: [8.4, -1.3, -25], l5: [8.35, -0.75, -30] };
const chay = (tu, den, moi) => Array.from({ length: Math.round((den - tu) * moi) + 1 }, (_, i) => tu + i / moi);
const duong = (tu, den, s) => chay(tu, den, 8).map((K) => { const p = cho(K, s); return [p[0], -0.05, p[1] + 0.50]; });
const EOG = khung(0, 0.30, -0.6, 7.6, 14);
const theoPhao = (dy = 0.42, d = 2.0, p = 8) => ({ ...khung(0, dy, 0, d, p) });
const NG = { com: { x: 9.75, z: -0.34, yaw: -30 }, deo: { x: 7.02, z: -0.30, yaw: 5 }, bedeo: { x: 5.34, z: 0.06, yaw: 15 }, ngo: { x: 8.12, z: -0.22, yaw: -20 } };

export const CHAPTER_SCRIPT = {
  n: 3, id: 'cuuchia-ch03', v: 1, icon: '⛵', calls,
  cast: ['ngo'], away: ['sao'],
  props: {
    vuongmien: { at: [A + 0.9, 0.5, -0.7], hidden: true, off: ['to', 'gap'] },
    chai: { zone: 'a', at: [CH0[0], -0.07, CH0[1]] },
    bando: { zone: 'a', at: [A + 0.9, 0.4, -0.5], hidden: true, hold: { socket: 'FRONT', offset: [0, -0.09, 0.2], euler: [-14, 0, 0] } },
    ongnhom: { at: [A + 2, 0.5, -0.6], hidden: true, hold: { socket: 'FRONT', offset: [0, 0, 0.2], euler: [0, 90, 0] } },
    thuyen: { at: [A + 3.35, -0.26, -3.35] }, phao: { at: [-4.4, 0.1, -0.7], hidden: true }, dayt: { at: [-3.5, 0, -0.6], hidden: true },
    ...Object.fromEntries(LINH.map((l) => [l, { model: 'linh', at: [LINH1[l][0], 0, LINH1[l][1]] }])),
    ...Object.fromEntries([...DUA, 'd16'].map((d) => [d, { model: 'dua', at: [HO1[0], -0.6, HO1[1]], hidden: true }])),
    ...Object.fromEntries([1, 2, 3].map((i) => [`uong${i}`, { model: 'uong', at: [-5.5, 0.2, -0.5], hidden: true, hold: { socket: 'FRONT', offset: [0, -0.12, 0.2] } }])),
    ...Object.fromEntries([1, 2, 3].map((i) => [`xe${i}`, { model: 'xekeo', at: [XE[i - 1][0], 0, XE[i - 1][1]], rot: [0, -90, 0], hidden: true }])),
    vetsong: { at: [0, -0.09, 0], hidden: true }, muc: { at: [-2.15, -0.05, 0], hidden: true },
    daux: { zone: 'c', at: [HO1[0], 0.01, HO1[1]] }, ho1: { model: 'ho', zone: 'c', at: [HO1[0], 0.005, HO1[1]], hidden: true, scale: 0.84 }, ho2: { model: 'ho', zone: 'c', at: [HO2[0], 0.005, HO2[1]], hidden: true, scale: 0.8 }, taydeo: { zone: 'c', at: [HO2[0], 0, HO2[1]], hidden: true, scale: 1.12 },
    banhlai: { at: [7.38, 0, -0.92], rot: [0, -6, 0], hidden: true }, toluat: { at: [4, 0.8, 0], hidden: true, off: ['net'] },
    mat1: { model: 'matdu', at: [-1, -0.6, -5.4], hidden: true },
    cocna: { at: [NX, -0.5, NZ], hidden: true }, voso: { at: [NX, -0.46, NZ + 0.7], hidden: true }, gang1: { model: 'gang', at: [NX, -0.4, NZ], hidden: true }, gang2: { model: 'gang', at: [NX, -0.4, NZ], hidden: true }, soluot: { at: [NX, 0.8, NZ - 0.4], hidden: true },
    ...Object.fromEntries(BIEN.map((b, i) => [b, { model: LOAI(i), at: [NX, -0.6, -5.6], hidden: true }])),
  },
  dress: [],
  scenes: [
    // ═════ Trang 1 · bến tàu
    { zone: 'a', light: 'morning', title: 'Bến tàu có hải đăng',
      camera: { target: [A + 0.35, 1.12, -1.2], yaw: 0, pitch: 6, dist: 6.1, fov: 41 }, close: { target: [A + 0.8, 0.70, -0.8], yaw: 0, pitch: 8, dist: 3.9, fov: 41 },
      startActors: { com: { x: A - 0.45, z: -0.62, yaw: 30 }, deoem: { x: A + 0.95, z: -0.72, yaw: 5 }, ngo: { x: A + 2.05, z: -0.62, yaw: -20 }, deo: { x: A + 0.22, z: -1.28, yaw: 25 }, bedeo: { x: A + 1.62, z: -1.32, yaw: -15 } },
      setup: [['call', 'canh', 1], DOI], cham: [],
      beats: [
        { goc: 't1.l1', do: [['call', 'chai'], im(V, [A + 0.9, 3]), ...sau(1300, ['focus', khung(A + 0.85, 0.82, -0.8, 3.3, 7)]), ...sau(1700, im(V, [A + 0.9, 3], 'cheer')), ...sau(2850, im('com', V, 'gasp'), im('deo', V, 'gasp'), im('bedeo', V, 'gasp'), im('ngo', V, 'gasp'))] },
        { goc: 't1.l2', focus: khung(A + 0.78, 0.50, -0.6, 2.25, 7), do: [['call', 'chai0'], ['dang', V], noi(V, [A + 0.8, 3], 'gasp'), ...sau(1500, ['show', 'bando'], ['hold', V, 'bando'], ['size', 'bando', 1, 420, [0.12, 1, 1]], noi(V, [A + 0.95, 3], 'holdShow'), ['emit', 'sparkle', { at: V, d: [0, 0.1, 0.25] }, { n: 8 }]), im('deo', V), im('bedeo', V)] },
        { goc: 't1.l3', focus: khung(A + 1.98, 0.56, -0.55, 1.9, 5, -8), do: [['call', 'chai0'], ['call', 'nhom', 1], noi('ngo', [A + 1.3, 3], 'holdShow'), ['hold', V, 'bando'], im(V, 'ngo', 'holdShow'), im('com', 'ngo')] },
        { goc: 't1.l4', focus: khung(A + 1.52, 0.56, -0.60, 2.6, 7, 6), do: [['call', 'nhom', 1], ['walk', 'com', [A + 1.36, -0.60], 'ngo', 2.2, 'reachTouch'], ...sau(1100, noi('com', 'ngo', 'reachTouch')), ...sau(1500, ['call', 'nhom', 0]), ...sau(2900, noi('com', [A + 6, -0.6], 'pointAt'), im('ngo', [A + 6, 0.6], 'holdShow')), ...sau(3500, ['focus', khung(2.2, 0.95, -1.2, 9.6, 8, -36)]), ['walk', V, [A + 0.55, -0.62], [A + 1.5, 1], 1.6, 'holdShow']] },
        { goc: 't1.l5', focus: khung(A + 0.75, 0.62, -0.95, 2.9, 7), do: [['call', 'nhom', 0], ['call', 'nhomcat'], ['hide', 'bando'], ['walk', 'com', [A - 0.75, -0.55], [A + 0.4, 2], 2.4], ['enter', V, [A + 0.55, -0.62], [A + 0.6, 3]], noi('deo', [A + 0.6, 3], 'cheer'), ['gian', 'deo', { tay: 1.7, chan: 1.25 }], ...sau(500, ['call', 'nhay', V, [A + 0.92, -0.72], [A + 0.9, 3], 520, 0.5]), ...sau(1100, im(V, [A + 0.9, 3], 'cheer'), im('bedeo', [A + 1.2, 3], 'cheer'), ['nhun', 'deo', 0.12, 2, 900]), ...sau(2600, ['nhun', V, 0.2, 2, 900], ['emit', 'star', { at: 'deo', d: [0.4, 0.5, 0.2] }, { n: 10 }])] },
        { goc: 't1.l6', focus: khung(A + 1.45, 0.62, -1.05, 2.0, 6), do: [['gian', 'deo', THU], noi('bedeo', [A + 1.0, 1.0], 'pointAt'), im('deo', 'bedeo', 'gasp'), im('ngo', [A + 1.3, 1.6]), im(V, [A + 1.7, 0.8], 'gasp'), ...sau(2200, noi('bedeo', [A + 1.3, 3], 'holdShow'))] },
        { goc: 't1.l7', focus: khung(A + 2.75, 0.44, -2.0, 4.3, 11), do: [['call', 'nhomcat'], ['walk', 'ngo', [A + 2.62, -0.62], [A + 2.4, 3], 1.8], ...sau(700, noi('ngo', [A + 3.2, -2.6], 'pointAt')), ...sau(3200, noi('ngo', [A + 2.4, 3])), im('bedeo', [A + 3, -3]), im('deo', [A + 3, -3]), im('com', [A + 3, -2]), ['walk', V, [A + 3.42, -0.22], [A + 3.2, -2], 2.4]] },
        { goc: 't1.l8', focus: khung(A - 0.02, 0.56, -0.8, 4.3, 9), do: [['walk', 'ngo', [A + 1.42, -0.58], [A + 1.2, 3], 2.6], im(V, [A + 1.0, 1]), im('com', [A - 0.2, 3]), im('deo', [A + 0.2, 3]), noi('bedeo', [A + 0.6, 3], 'pointAt'), ['walk', 'bedeo', [A + 0.86, -1.22], [A + 0.4, 3], 2.0, 'pointAt'], ...['com', 'deo', 'bedeo', 'ngo'].flatMap((a, i) => sau(900 + i * 420, ['nhun', a, 0.16, 1, 380], ['emit', 'star', { at: a, d: [0, 0.35, 0.1] }, { n: 4 }])), ...LINH.flatMap((l, i) => sau(2620 + i * 330, ['hop', l, [LINH1[l][0], 0, LINH1[l][1]], 1, 320, [0, LINH1[l][2], 0], 0.22], ['emit', 'star', { at: l, d: [0, 0.5, 0.1] }, { n: 3 }]))] },
        { goc: 't1.l9', focus: khung(A + 2.92, 0.80, -0.95, 2.3, 4), do: [['walk', 'bedeo', [A + 1.62, -1.32], [A + 2.6, 0.4], 2.0], ['call', 'nhay', V, [A + 3.05, -1.0], [A + 2.9, 3], 620, 0.62], ...sau(680, noi(V, [A + 2.9, 3], 'cheer'), ['dang', V, { s: [0.94, 1.22, 0.94], y: 0 }, 240]), ...sau(2300, noi(V, [A + 2.0, 1.6], 'pointAt')), ...sau(3900, noi(V, [A + 2.9, 3], 'cheer')), im('ngo', V), im('deo', V)] },
        { goc: 't1.l10', focus: khung(A + 1.78, 0.58, -0.75, 2.8, 7), do: [['dang', V, null, 200], ['call', 'nhay', V, [A + 2.52, -0.98], [A + 2.2, 3], 560, 0.4], ['walk', 'ngo', [A + 1.72, -0.30], [A + 1.5, 3], 1.8, 'wave'], ...sau(700, noi('ngo', [A + 1.5, 3], 'wave')), ['nhun', 'ngo', 0.10, 4, 2400], ...sau(2600, noi('ngo', [A + 3.4, 0.6], 'pointAt')), im('deo', 'ngo'), im('bedeo', 'ngo')] },
      ] },
    // ═════ Trang 2 · eo biển
    { zone: 'b', light: 'day', title: 'Thuyền chỉ có ba ghế', travelMs: 5400,
      camera: { target: [-0.9, 0.55, -0.6], yaw: 0, pitch: 10, dist: 7.3, fov: 41 }, close: khung(-1.5, 0.4, -0.5, 5.2, 10),
      leave: [['call', 'thuyenden'], ['hide', 'ongnhom'], ['dang', V]],
      startActors: { com: { x: BO_TRAI.com[0], z: BO_TRAI.com[1], yaw: 30 }, deo: { x: BO_TRAI.deo[0], z: BO_TRAI.deo[1], yaw: 60 }, bedeo: { x: BO_TRAI.bedeo[0], z: BO_TRAI.bedeo[1], yaw: 60 }, ngo: { x: BO_TRAI.ngo[0], z: BO_TRAI.ngo[1], yaw: 55 }, deoem: { x: -4.66, z: 0.56, yaw: 40 } },
      setup: [['call', 'canh', 2], DOI], cham: [],
      beats: [
        { goc: 't2.l1', focus: khung(-2.75, 0.42, -0.6, 5.2, 11), do: [...sau(800, ['call', 'len', 'deo', GHE[2]]), ...sau(1700, ['call', 'len', 'bedeo', GHE[1]]), ...sau(2600, ['call', 'len', 'ngo', GHE[0]]), ...sau(3400, im('deo', null, 'cheer'), im('bedeo', null, 'cheer'), im('ngo', null, 'cheer'))] },
        { goc: 't2.l2', focus: khung(-4.56, 0.44, 0.44, 2.3, 7), do: [['call', 'ba'], noi(V, [-4.4, 3], 'cheer'), ['nhun', V, 0.16, 2, 800], ...sau(1300, noi(V, [-3.4, 1.8], 'pointAt'))] },
        { goc: 't2.l3', focus: khung(-2.12, 0.30, -0.45, 3.5, 9), do: [['call', 'ba'], ['call', 'len', V, [0.27, 0.325, 0], { ms: 1020, cao: 0.95, vong: 1.2 }], ...sau(760, ['call', 'dich', 'ngo', -0.80], ['call', 'dich', 'bedeo', -0.27], ['call', 'dich', 'deo', 0.80]), ...sau(1030, ['call', 'chim', 0.35], ['emit', 'drops', [-2.1, 0, 0], { n: 16 }]), ...sau(2100, ['call', 'chim', 0.65], im('deo', null, 'gasp'), im('ngo', null, 'gasp')), ...sau(3200, ['call', 'chim', 1], im('bedeo', null, 'gasp'), ['emit', 'bubbles', [-2.1, -0.02, -0.02], { ms: 2600, rate: 12, area: [1.1, 0.02, 0.12] }], ['emit', 'drops', [-2.1, 0.02, 0.05], { ms: 1600, rate: 10, area: [1.0, 0.02, 0.1] }]), ...sau(3700, im(V, null, 'cheer'))] },
        { goc: 't2.l4', focus: khung(-2.42, 0.36, -0.45, 1.95, 8), do: [['call', 'bon'], ['call', 'chim', 1], noi('bedeo', null, 'gasp'), ['call', 'lac', 'bedeo', { deg: 4, hz: 9, ms: 2600 }], ['call', 'lac', 'ngo', { deg: 4, hz: 8, ms: 3200 }], ...sau(2300, noi('bedeo', null)), ['emit', 'bubbles', [-2.3, -0.02, 0], { ms: 1800, rate: 6, area: [0.8, 0.02, 0.1] }]] },
        { goc: 't2.l5', focus: khung(-1.82, 0.36, -0.45, 1.85, 6), do: [['call', 'bon'], ['call', 'chim', 1], noi(V, null, 'pointAt'), im('deo', null, 'gasp'), im('bedeo', null), ...sau(2300, noi(V, null, 'holdShow'))] },
        { goc: 't2.l6', focus: khung(-5.2, 0.60, -0.9, 2.5, 6), do: [['call', 'bon'], ['call', 'chim', 1], noi('com', [-4.6, 3], 'pointAt'), ...sau(2100, noi('com', [-5.2, 3], 'holdShow'))] },
        { goc: 't2.l7', focus: khung(-3.25, 0.34, -0.45, 3.1, 9), do: [['call', 'bon'], ['call', 'chim', 1], noi('ngo', null, 'cheer'), ['call', 'phao'], ['size', 'phao', 1, 0], ...sau(600, ['emit', 'drops', [-4.2, 0, -0.5], { n: 14 }]), ...sau(1600, noi('ngo', [-4.6, 0.6], 'pointAt')), im(V, [-4.4, 0.4])] },
        { goc: 't2.l8', focus: khung(-3.95, 0.40, -0.55, 2.7, 9), do: [['call', 'phao'], ['call', 'vaophao', { vong: 1.35, ms: 860 }], ...sau(120, ['call', 'chim', 0], ['call', 'dich', 'ngo', -0.68], ['call', 'dich', 'bedeo', 0], ['call', 'dich', 'deo', 0.68]), ...sau(920, noi(V, null, 'cheer'), ['call', 'song', 0.25], ['emit', 'star', { at: 'phao', d: [0, 0.4, 0.2] }, { n: 10 }])] },
        { goc: 't2.l9', focus: EOG, do: [['call', 'chim', 0], ['call', 'phao0'], ['call', 'ba'], ['call', 'dat', 'nguoi', 0], ['show', 'vetsong'], im(V, null, 'wave')],
          interactive: { type: 'path', hint: '⛵ Dắt thuyền theo vệt sóng!', prop: 'muc', path: duong(0, 5, 1), rest: [0, 0.2, 0.4, 0.6, 0.8], grab: [0, 0.05, -0.2], size: 108, tol: 84, reach: 0.07, helpMs: 8200, settleMs: 2300, focus: EOG,
            do: [['call', 'dat0']], onK: (u) => { if (M) { M.K1 = Math.max(M.K1, 5 * u); } }, onDone: [['hide', 'muc'], ['call', 'di', 'nguoi', 5], ['call', 'song', 0.3]] } },
        { goc: 't2.l10', focus: khung(5.5, 0.62, -0.5, 3.4, 8), do: [['call', 'dat', 'nguoi', 5], ['hide', 'muc'], ['hide', 'vetsong'], ['call', 'phaoden', 3.95, 0.35, 60, 1700], noi('ngo', [5.6, 3], 'cheer'), ['nhun', 'ngo', 0.18, 3, 1500], im('deo', [5.4, 3], 'clap'), im('bedeo', [5.2, 3], 'clap'), im('com', [5.0, 3], 'cheer')] },
        { goc: 't2.l11', focus: khung(4.05, 0.24, 0.35, 2.0, 8), do: [['call', 'phaoden', 3.95, 0.35, 60, 1500], ['call', 'vaophao'], ['call', 'song', 0.35], im(V, [4, 3], 'cheer'), ['emit', 'notes', { at: V, d: [0, 0.25, 0.1] }, { ms: 1500, rate: 7, area: [0.2, 0.05, 0.05] }], ...sau(1900, im(V, [4.2, 3]), ['call', 'song', 0.7], ['call', 'xanh', 0.35, 1300], ['emit', 'notes', { at: V, d: [0, 0.2, 0.1] }, { ms: 1200, rate: 2, area: [0.1, 0.05, 0.05] }]), ...sau(3700, ['call', 'xanh', 1, 1500], ['call', 'song', 1.15], im(V, [4, 3], 'gasp'), ['dang', V, { s: [1.18, 0.86, 1.18], y: 0 }, 900])] },
        { goc: 't2.l12', focus: khung(4.62, 0.26, 0.42, 1.9, 13), do: [['call', 'xanh', 1, 0], ['call', 'phaoden', 3.95, 0.35, 60, 0], ['call', 'xuong', V, 4.84, 0.44, [4.8, 3], { ms: 760, cao: 0.45 }], ['call', 'song', 0.3], ...sau(820, ['dang', V, { s: [1.5, 0.42, 1.5], y: 0 }, 260], ['call', 'lacdat'], noi(V, [4.8, 3], 'gasp')), im('com', [4.9, 1], 'gasp')] },
      ] },
    // ═════ Trang 3 · đảo Ba Cây Dừa
    { zone: 'c', light: 'day', title: 'Đảo Ba Cây Dừa', travelMs: 5400,
      camera: { target: [C - 0.2, 1.16, -1.2], yaw: 0, pitch: 6, dist: 6.3, fov: 41 }, close: { target: [C, 0.70, -0.9], yaw: 0, pitch: 9, dist: 4.0, fov: 41 },
      leave: [['call', 'dung'], ['dang', V, null, 200], ['call', 'xanh', 0, 2500], ['call', 'linhnhay']],
      startActors: { com: { x: C + 0.60, z: -0.98, yaw: -30 }, deo: { x: C - 1.22, z: -0.98, yaw: 60 }, bedeo: { x: C + 0.05, z: -1.42, yaw: -10 }, ngo: { x: C + 1.18, z: -0.92, yaw: -30 }, deoem: { x: C + 1.80, z: -0.84, yaw: -30 } },
      setup: [['call', 'canh', 3], DOI], cham: [],
      beats: [
        { goc: 't3.l1', do: [im('com', HO1, 'cheer'), im('ngo', HO1, 'gasp'), im('deo', HO1), ...sau(1700, ['focus', khung(C - 0.35, 0.36, -0.85, 3.4, 19)], ['glow', 'daux', 0.5, 500], ['emit', 'sparkle', { at: 'daux', d: [0, 0.1, 0] }, { n: 14 }]), ...sau(2900, ['glow', 'daux', 0, 700])] },
        { goc: 't3.l2', focus: khung(C - 0.66, 0.62, -0.95, 2.8, 8), do: [noi('deo', [C - 0.8, 3], 'cheer'), ['gian', 'deo', { tay: 1.7 }], ...sau(2000, noi('deo', [C - 0.3, 1], 'holdShow'), ['gian', 'deo', { tay: 1.25 }])] },
        { goc: 't3.l3', focus: khung(C - 0.96, 0.46, -0.95, 3.15, 12), do: [['hide', 'daux'], ['show', 'ho1'], ['show', 'ho2'], ['size', 'ho1', 1, 400, 0.3], ['size', 'ho2', 1, 500, 0.2], ['emit', 'dust', [HO1[0], 0.1, HO1[1] + 0.1], { n: 8 }], im('deo', HO1, 'bendPull'), ['gian', 'deo', { tay: 2.6 }], ['call', 'taychui', 1], im('com', [C - 1.8, -1.1], 'gasp'), im('bedeo', [C - 1.8, -1.1], 'gasp'), ...sau(1250, ['emit', 'dust', [HO2[0], 0.12, HO2[1] + 0.12], { n: 7 }]), ...sau(4600, im('deo', [C - 0.9, 3], 'gasp'))] },
        { goc: 't3.l4', focus: khung(C - 1.32, 0.60, -0.95, 1.9, 6), do: [['hide', 'daux'], ['show', 'ho1'], ['show', 'ho2'], ['call', 'taychui', 0], ['gian', 'deo', THU], noi('deo', [C - 1.2, 3], 'gasp'), ['nhun', 'deo', 0.26, 1, 520], ...sau(900, noi('deo', [C - 3, -0.6], 'gasp')), ...sau(2100, noi('deo', [C + 0.2, 1], 'gasp'))] },
        { goc: 't3.l5', focus: khung(C + 0.62, 0.62, -1.15, 3.7, 11), do: [['call', 'dung'], ['walk', 'bedeo', [C - 0.40, -1.52], [C + 0.6, 0], 2.0], ['walk', 'deo', [C - 1.42, -0.36], [C - 0.6, -0.9], 1.8, 'gasp'], ['walk', 'ngo', [C + 0.02, -0.52], [C + 0.4, 3], 2.0], im(V, [C + 1, -1.4], 'gasp'), ['call', 'phun'], ...sau(900, noi('ngo', [C + 0.5, 3], 'cheer')), ['walk', 'com', [C + 3.90, -0.40], [C + 1.2, 0.2], 3.0, 'gasp'], ...sau(2600, im('com', [C + 2.4, 1], 'cheer'), im(V, [C + 1.4, 3], 'cheer'))] },
        { goc: 't3.l6', focus: khung(C + 0.35, 0.52, -1.5, 3.1, 9), do: [['call', 'dongdua'], noi('bedeo', [C + 0.3, 1], 'pointAt'), im('ngo', [C + 0.9, 1.6]), ...sau(1600, ['call', 'nangthu']), ...sau(3600, noi('bedeo', [C + 0.1, 3], 'holdShow'))] },
        { goc: 't3.l7', focus: khung(C + 3.6, 0.60, -0.45, 2.5, 6), do: [['call', 'dongdua'], noi('com', [C + 2.0, 1.6], 'pointAt'), im('ngo', 'com')] },
        { goc: 't3.l8', focus: khung(C + 0.18, 0.56, -0.5, 2.0, 5), do: [['call', 'nhom', 0], noi('ngo', [C + 0.9, 3], 'holdShow'), ['nhun', 'ngo', 0.08, 2, 800], ...sau(2300, noi('ngo', [C + 0.3, 3], 'cheer')), im('com', 'ngo', 'clap')] },
        { goc: 't3.l9', focus: khung(C + 1.95, 0.46, -0.75, 2.5, 7), do: [['call', 'nhomcat'], noi(V, [C + 1.8, 3], 'holdShow'), ...sau(1500, ['walk', V, [C + 2.92, -0.78], [C + 3.4, 0], 1.3]), ...sau(2700, ['walk', V, [C + 2.84, -1.50], [C + 2.7, 2], 1.1, 'gasp']), im('com', V)] },
        { goc: 't3.l10', focus: khung(C + 1.35, 0.56, -0.7, 3.2, 8), do: [im('com', V), ['walk', 'bedeo', [C + 0.92, -0.76], V, 2.2, 'pointAt'], ...sau(900, noi('bedeo', [C + 1.9, 0.6], 'pointAt')), ...sau(2500, ['walk', V, [C + 2.92, -0.70], [C + 2, -0.7], 2.8]), ...sau(3500, ['walk', V, [C + 1.90, -0.80], [C + 2.3, -1.1], 2.8]), ['walk', 'deo', [C - 0.62, -0.12], V, 1.8]] },
        { goc: 't3.l11', focus: khung(C + 1.02, 0.52, -0.95, 3.3, 8), do: [['call', 'omcay'], ['walk', 'bedeo', [C + 0.98, -0.94], [C + 3, -0.94], 2.4, 'bendPull'], ['walk', 'deo', [C + 0.51, -0.94], [C + 3, -0.94], 2.6, 'bendPull'], ['walk', 'ngo', [C + 0.02, -0.92], [C + 3, -0.94], 2.4, 'bendPull'], ...sau(1700, ['call', 'keocay'])] },
      ] },
    // ═════ Trang 4 · chở dừa về
    { zone: 'b', light: 'golden', title: 'Chở dừa về bến', travelMs: 5400,
      camera: { target: [3.9, 0.92, -0.8], yaw: 0, pitch: 7, dist: 6.4, fov: 41 }, close: khung(5.8, 0.5, -0.6, 4.4, 9),
      leave: [['call', 'dung'], ['call', 'omcay0']],
      startActors: { com: { ...NG.com }, deo: { ...NG.deo }, bedeo: { ...NG.bedeo }, ngo: { ...NG.ngo }, deoem: { x: 4.78, z: 0.92, yaw: -10 } },
      setup: [['call', 'canh', 4], DOI, ['gian', 'deo', THU], ['call', 'linhtoi']], cham: [],
      beats: [
        { goc: 't4.l1', focus: khung(6.38, 0.52, -0.95, 3.9, 9), do: [['call', 'vaophao'], ['call', 'nhom3', 1], ['walk', 'deo', [6.60, -0.24], [6.8, 2], 1.6], im('ngo', [7.0, 1.4]), im('bedeo', [6.4, 1.4]), im('com', [6.8, 3])],
          interactive: { type: 'quay', prop: 'banhlai/banh', truc: 'z', nac: 6, tu: 0, dich: 4, hint: '🎯 Kéo cần tới đúng số chuyến!', size: 150, focus: khung(6.38, 0.52, -0.95, 3.9, 9), settleMs: 1200, saiDo: [['rung', 'banhlai', 500]],
            onNac: (i, api) => calls.nhom3({ ...api, now: false }, i + 1), onDone: [['call', 'nhom3', 5], ['turn', 'banhlai/banh', [0, 0, -240], 0], ['fx', { at: 'banhlai', d: [0, 0.9, 0.1] }]] } },
        { goc: 't4.l2', focus: khung(7.45, 0.62, -0.5, 2.7, 7), do: [['turn', 'banhlai/banh', [0, 0, -240], 0], ['call', 'nhom3', 0], ['call', 'vaophao'], noi('ngo', [6.8, 3], 'cheer'), ['nhun', 'ngo', 0.14, 3, 1300], im('deo', [6.6, 3], 'clap')] },
        { goc: 't4.l3', focus: khung(5.35, 0.38, 0.1, 2.7, 10), do: [['call', 'nhom3', 0], noi('bedeo', 'd16', 'reachTouch'), ...sau(1300, noi('bedeo', [5.1, 3])), ...sau(1500, ['call', 'trondi']), ...sau(3500, noi('bedeo', [6.2, 0.5], 'gasp'), ['nhun', 'bedeo', 0.12, 1, 400]), ...sau(4700, noi('bedeo', [5.6, 3], 'gasp'))] },
        { goc: 't4.l4', focus: EOG, do: [['hide', 'd16'], ['call', 'vaophao'], ['call', 'muc', 1, 5200], ['call', 'song', 0.8], ['call', 'di', 'dua', 6, 2], im('deo', [3, 1], 'cheer'), im('com', [3, 1], 'cheer'), im('bedeo', [3, 1])] },
        { goc: 't4.l5', focus: EOG, do: [['call', 'dat', 'dua', 6], ['call', 'muc', 1], ['call', 'song', 0.8], ['show', 'vetsong'], im('ngo', [3, 1], 'cheer')],
          interactive: { type: 'path', hint: '🥥 Chèo nốt hai chuyến dừa!', prop: 'muc', path: duong(6, 8.72, -1), rest: [0, 0.36, 0.72], grab: [0, 0.05, -0.2], size: 108, tol: 84, reach: 0.10, helpMs: 5600, settleMs: 2100, focus: EOG,
            onK: (u) => { if (M) { M.K1 = Math.max(M.K1, 6 + 2.72 * u); } }, onDone: [['hide', 'muc'], ['call', 'di', 'dua', 8.72]] } },
        { goc: 't4.l6', focus: khung(6.75, 0.60, -0.3, 2.9, 7), do: [['call', 'dat', 'dua', 8.72], ['hide', 'muc'], ['hide', 'vetsong'], noi('deo', [4.6, 1.8], 'cheer'), ['gian', 'deo', { tay: 1.6 }], ['nhun', 'deo', 0.10, 4, 2200], im('ngo', [5, 1.6], 'cheer')] },
        { goc: 't4.l7', focus: () => 0, do: [] },
        { goc: 't4.l8', focus: khung(5.36, 0.52, 0.05, 2.1, 6), do: [['gian', 'deo', THU], ['call', 'song', 0.7], noi('bedeo', [4.4, 3], 'pointAt'), ...sau(1600, noi('bedeo', [4.9, 3], 'holdShow'))] },
        { goc: 't4.l9', focus: () => 0, do: [] },
        { goc: 't4.l10', focus: khung(-1.7, 0.20, -0.6, 5.2, 12), do: [] },
      ] },
    // ═════ Trang 6 thêm vào · cái ná Dẻo, đưa các bạn biển mắc cạn về nước sâu
    { zone: 'b', light: 'golden', title: 'Cái ná Dẻo',
      camera: { target: [1.5, 0.30, -1.6], yaw: 0, pitch: 10, dist: 6.4, fov: 41 }, close: khung(1.6, 0.0, -1.4, 4.6, 10),
      leave: [['call', 't6vao']],
      startActors: { com: { x: 3.95, z: -0.85, yaw: -50 }, deo: { x: 3.30, z: -2.45, yaw: -30 }, bedeo: { x: 4.60, z: -0.50, yaw: -50 }, ngo: { x: 3.15, z: -0.72, yaw: -50 }, deoem: { x: 0.15, z: -0.5, yaw: 0 } },
      setup: [], cham: [], beats: [] },
    // ═════ Trang 5 · đi bộ về
    { zone: 'b', light: 'dusk', title: 'Nước rút, đi bộ về', travelMs: 2600,
      camera: { target: [0.4, 0.48, -0.7], yaw: 0, pitch: 11, dist: 7.4, fov: 41 }, close: khung(-0.6, 0.2, -0.5, 4, 9),
      startActors: { com: { x: 3.95, z: -0.40, yaw: -60 }, deo: { x: 3.50, z: -1.92, yaw: -60 }, bedeo: { x: 4.62, z: -0.55, yaw: -60 }, ngo: { x: 5.24, z: -0.10, yaw: -60 }, deoem: { x: 0.15, z: -0.5, yaw: 0 } },
      setup: [], cham: [], beats: [] },
  ],
};
// ── các hàm nhỏ và những câu cần số đo của vòng thuyền
Object.assign(calls, {
  chai0(ctx) { const e = ctx.world.props.chai; e.__anim = null; e.enabled = true; e.__touched = true; e.setPosition(CHAI[0], 0.07, CHAI[1]); e.setLocalEulerAngles(0, 14, 0); },
  nhomcat({ world }) { world.props.ongnhom.enabled = false; world.props.ongnhom.__ng = undefined; },
  phao0(ctx) { const S = cai(ctx); S.coPhao = true; if (S.ngoi.get(V)?.tren !== 'phao' || ctx.now) calls.vaophao({ ...ctx, now: true }); },
  dat0() {},
  lacdat({ run }) { run(['call', 'lac', V, { s: [1.5, 0.42, 1.5], deg: 12, hz: 0.9, ms: 6000 }]); },
  dung(ctx) { const S = cai(ctx), a = ctx.cast.actors[V]; if (ctx.now) return; for (const [, b] of [...S.bay]) b.dap(); if (S.ngoi.has(V)) { const x = Math.max(4.3, a.curX); S.nhay(V, [Math.abs(a.curX) < 4.3 ? x : a.curX, a.curZ], {}, true); } a.__Y = null; },
  linhnhay(ctx) { if (ctx.now) return; const S = cai(ctx); LINH.forEach((l, i) => ctx.run(['delay', 1300, ['hop', l, [LINH3[l][0], 0, LINH3[l][1]], 5, 2900 + i * 160, [0, LINH3[l][2], 0], 0.30]])); void S; },
  linhtoi() {},
  dongdua(ctx) { const S = cai(ctx); if (S.bay.has('d16') || ctx.now) calls.phun({ ...ctx, now: true }); },
  nangthu(ctx) { const e = ctx.world.props.d15, p = DAO[14]; if (ctx.now) return; ctx.world.tween(1700, (k) => { const h = Math.sin(Math.PI * Math.min(1, k * 1.15)) ; e.setPosition(p[0], p[1] + Math.max(0, h) * 0.13, p[2]); e.setLocalEulerAngles(0, 0, Math.sin(k * 40) * 5 * (1 - k)); }); },
  omcay({ run, cast, now, world }) { run(['enter', V, [C + 1.38, -0.96], [C + 3, -0.98]]); run(['gian', V, { tay: 1.9 }]); run(['dang', V, { s: [0.92, 1.45, 0.92], r: [82, 0, 0], y: 0.35 }, 380]); run(['pose', V, 'cheer', [C + 3, -0.98]]); void cast; void now; void world; },
  keocay(ctx) { const { run, world, now, cast } = ctx, a = cast.actors[V]; if (now) { calls.omcay0(ctx); run(['enter', V, [C + 1.40, -0.36], [C + 1.2, 3]], true); return; } let xong = false; world.tween(3600, (k) => { if (xong || a.__omxong) return; const t = k * 3.6, w = Math.max(0, Math.sin(t * 3.4)), s = 1.45 + 0.25 * t / 3.6 + w * 0.38; if (k < 0.86) { run(['dang', V, { s: [0.92 - w * 0.1, s, 0.92 - w * 0.1], r: [82, 0, 0], y: 0.35 }, 0], true); cast.actors.deo.holder && ['deo', 'bedeo', 'ngo'].forEach((id) => cast.actors[id].holder.setLocalPosition(-w * 0.10, 0, 0)); return; } xong = true; run(['gian', V, THU]); run(['dang', V, null, 160]); run(['emit', 'star', [C + 1.9, 0.5, -0.8], { n: 14 }]); run(['call', 'nhay', V, [C + 1.52, -0.24], [C + 1.2, 3], 760, 1.0]); for (const id of ['deo', 'bedeo', 'ngo']) { run(['dang', id, { s: [1.25, 0.55, 1.25], y: 0 }, 160]); run(['delay', 900, ['dang', id, null, 300]]); run(['pose', id, 'gasp', [C + 1.4, 1]]); } run(['delay', 900, ['pose', V, 'gasp', [C + 1.3, 3]]]); }); },
  omcay0({ run, now }) { run(['gian', V, THU]); run(['dang', V, null, 200]); for (const id of ['deo', 'bedeo', 'ngo']) run(['dang', id, null, 200], now); },
});
const S4 = CHAPTER_SCRIPT.scenes[3], S6 = CHAPTER_SCRIPT.scenes[4], S5 = CHAPTER_SCRIPT.scenes[5], PH = (K, s = -1) => { const p = cho(K, s), g = huong(K, s) * D2R; return [p[0] - Math.sin(g) * 2.32, p[1] - Math.cos(g) * 2.32]; }, p872 = PH(8.72), p9 = [-0.02, 0.36];
Object.assign(S4.beats[6], { focus: khung(p872[0], 0.12, p872[1], 2.3, 9), do: [['call', 'dat', 'dua', 8.72], ['gian', 'deo', THU], ['call', 'song', 1.2], ['call', 'xanh', 0.55, 1200], noi(V, null, 'gasp'), ...sau(3000, noi(V, [5, 1.2], 'pointAt')), ...sau(4200, noi(V, [5, 1.2], 'cheer'))] });
Object.assign(S4.beats[8], { focus: khung(p872[0] + 0.30, 0.20, p872[1], 2.5, 7), do: [['call', 'dat', 'dua', 8.72], ['call', 'song', 0.9], ['call', 'xanh', 0.55, 0], ['call', 'toluat', 1], ['size', 'toluat/giay', 1, 500, [1, 0.1, 1]], im(V, [p872[0] + 0.5, 1.0], 'reachTouch'), ...sau(600, ['call', 'ki', 3400]), ...sau(4100, im(V, [p872[0], 3], 'cheer'))] });
Object.assign(S4.beats[9], { do: [['call', 'toluat', 0], ['call', 'song', 0.5], ['call', 'di', 'dua', 9], ...sau(900, ['call', 'muc', 2, 2100], ['emit', 'bubbles', [-1.8, -0.25, 0.1], { ms: 1900, rate: 10, area: [1.2, 0.02, 0.3] }], ['call', 'song', 0]), ...sau(2900, im(V, [0.3, 3], 'gasp'), ['emit', 'dust', [-2.1, -0.42, 0.1], { n: 8 }], ['call', 'xanh', 0, 900])] });
const KHO = [['call', 'dat', 'dua', 9], ['call', 'muc', 2]], DI = { com: [1.45, -0.15], bedeo: [2.10, -0.45], ngo: [2.70, 0.0], deo: [-1.02, 0.40] };
S5.setup = [['call', 'canh5'], DOI, ['call', 'xanh', 0, 0]];
S5.beats = [
  { goc: 't5.l1', do: [...KHO, ['walk', 'com', DI.com, [0.9, 3], 1.15], ['walk', 'bedeo', DI.bedeo, [1.2, 3], 1.05], ...sau(300, ['walk', 'deo', DI.deo, [0, 3], 1.65]), ...sau(500, ['walk', 'ngo', DI.ngo, [1.6, 3], 1.25]), im(V, [2.5, 0.4], 'gasp')] },
  { goc: 't5.l2', focus: khung(1.45, 0.08, -0.2, 2.4, 6), do: [...KHO, noi('com', [0.7, 3], 'holdShow'), ...sau(2300, noi('com', [0.2, -0.3], 'pointAt')), im('bedeo', 'com')] },
  { goc: 't5.l3', focus: khung(p9[0] + 0.16, -0.16, p9[1], 2.3, 10), do: [...KHO, im(V, [0.3, 3], 'gasp'), ...sau(1500, ['call', 'xi', 3600], ['call', 'lac', V, { deg: 10, hz: 7, ms: 3400 }])] },
  { goc: 't5.l4', focus: khung(0.32, -0.12, 0.42, 2.0, 7), do: [...KHO, ['call', 'xi', 0], ['call', 'xuong', V, 0.60, 0.50, [0.5, 3], { ms: 520, cao: 0.35 }], ...sau(600, noi(V, [0.5, 3])), ...sau(2300, noi(V, [0.5, 3], 'cheer'), ['nhun', V, 0.10, 2, 800])] },
  { goc: 't5.l5', focus: khung(-0.52, 0.14, 0.1, 2.8, 7), do: [...KHO, ['call', 'xi', 0], noi('deo', [-0.4, 3], 'wave'), ['dang', 'deo', { s: [1.08, 0.80, 1.08], y: 0 }, 300], ...sau(1000, ['call', 'tren', V, 'deo', [0.10, 0.52, -0.13]]), ...sau(1800, ['dang', 'deo', null, 260], im(V, null, 'cheer')), ...sau(2300, ['nhun', 'deo', 0.05, 4, 1800])] },
  { goc: 't5.l6', focus: khung(-6.8, 0.48, -0.75, 4.5, 10), do: [...KHO, ['call', 'xi', 0], ['call', 'cong'], ['call', 'cho6'], ['hide', 'd1'], ['hide', 'd2'], ['hide', 'd3'], ['show', 'xe1'], ['show', 'xe2'], ['show', 'xe3'], ['call', 'lenxe'], ...['uong1', 'uong2', 'uong3'].map((u) => ['show', u]), ['hold', 'com', 'uong1'], ['hold', 'bedeo', 'uong2'], ['hold', 'ngo', 'uong3'], im('com', [-6, 3], 'holdShow'), im('bedeo', [-6, 3], 'holdShow'), noi('ngo', [-6, 3], 'holdShow'), ...sau(2600, noi('ngo', [-7.4, 1.5], 'holdShow'))] },
  { goc: 't5.l7', focus: khung(-6.75, 0.74, -0.85, 3.1, 6), do: [...KHO, ['call', 'cong'], ['call', 'lenxe1'], ['call', 'tren', V, 'xe1', [0, 0.635, 0], { ngoi: true }], ...sau(900, noi(V, [-6.7, 3], 'cheer')), ...sau(2500, ['call', 'xelac', 1], ['call', 'xanhxe'], noi(V, [-6.7, 3], 'gasp'))] },
  { text: 'Mấy câu hỏi nhỏ nào!', focus: khung(-6.6, 0.60, -0.8, 4.2, 9), do: [['call', 'xelac', 0], ['call', 'xanh', 0, 600]], interactive: { type: 'quiz' } },
  { goc: 'ket', focus: khung(-1.0, -0.54, -5.6, 1.75, 9), do: [['call', 'troi'], ['attach', 'mat1', 'd16', [0, 0.045, 0.155]], ['hide', 'mat1'], ...sau(3300, ['call', 'chop', 'mat1', 1])] },
];
Object.assign(calls, {
  canh5(ctx) { const S = cai(ctx); if (N && !N.ra) N.tat(); if (ctx.now) calls.canh(ctx, 5); else { S.muc = MUC[2]; S.mucDen = null; S.song = 0; } },
  cong(ctx) { const S = cai(ctx), r = S.ngoi.get(V); if (r?.tren !== 'deo' && r?.tren !== 'xe1') S.nhay(V, { tren: 'deo', o: [0.10, 0.52, -0.13] }, {}, true); ctx.run(['dang', 'deo', null, ctx.now ? 0 : 200]); },
  cho6(ctx) { const G = { com: [-5.62, -0.30], bedeo: [-5.05, -0.02], ngo: [-6.20, 0.02], deo: [-9.55, -0.55] }; void G; for (const [id, g] of Object.entries(DI6)) ctx.run([ctx.now ? 'enter' : 'walk', id, g, [-6.2, 3], ...(ctx.now ? [] : [5.2])], ctx.now); },
  lenxe1(ctx) { const S = cai(ctx); for (const d of CHUYEN.slice(0, 4).flat()) if (S.ngoi.get(d)?.tren?.slice(0, 2) !== 'xe') { calls.lenxe({ ...ctx, now: true }); break; } },
  xanhxe({ run }) { run(['call', 'xanh', 0.8, 1500]); },
});
const DI6 = { com: [-5.02, -0.62], bedeo: [-4.42, -0.32], ngo: [-5.62, -0.28], deo: [-9.15, -0.30] };

// ═════ bộ máy cái ná: tay Dẻo là hai sợi dẻo vẽ lại mỗi khung hình (vai → chạc cọc → vỏ sò), các bạn biển đi, nhảy vào vỏ sò, bay, rơi tõm, bơi
const GD = -0.5, CHAC = [[NX + 0.475, GD + 0.68, NZ], [NX - 0.475, GD + 0.68, NZ]], MIN = Math.min, MAX = Math.max, HYP = Math.hypot, lon = (i) => ((Math.sin(i * 127.1 + 11.7) * 43758.5453) % 1 + 1) % 1;
const COB = (i) => (i < 18 ? 0.86 : i === 24 ? 1.5 : i < 24 ? 1.0 : i < 27 ? 0.85 : 1.0);
// các chỗ đứng: rai = lạc khắp bãi, hang = xếp hàng rồng rắn, quanh = vây vòng cung hò reo, cho = như quanh, bác sứa đứng trước, thap = ba cái tháp, mỗi tháp mười bạn (4 3 2 1)
const xaPhao = (x, z, r = 0.78) => HYP(x + 0.02, z - 0.36) > r, CHO_ = {};
const cung = (n) => { const L = []; for (let r = 1.0, k = 0; L.length < n; r += 0.40, k++) { const m = Math.round(r * 1.62 / 0.345); for (let i = 0; i < m && L.length < n; i++) { const a = (-38 + 98 * (i + (k % 2) * 0.5) / m) * D2R, x = NX - 0.12 - Math.cos(a) * r, z = NZ + 0.62 + Math.sin(a) * r; if (xaPhao(x, z)) L.push([x, z]); } } return L; };
const CHO = (lay) => (CHO_[lay] ||= {
  rai: () => { const L = []; for (let i = 0; L.length < 18 && i < 9000; i++) { const x = -0.55 + 2.35 * lon(i), z = -3.0 + 3.5 * lon(i + 0.37), q = HYP(x - NX, z - NZ - 0.7); if (xaPhao(x, z) && q > 0.75 && L.every((p) => HYP(p[0] - x, p[1] - z) > 0.47)) L.push([x, z]); } return L.sort((a, b) => HYP(a[0] - NX, a[1] - NZ - 0.7) - HYP(b[0] - NX, b[1] - NZ - 0.7)); },
  hang: () => Array.from({ length: 24 }, (_, i) => { const h = Math.floor(i / 6), k = i % 6, t = h % 2 ? 5 - k : k; return [1.62 - 0.345 * t + (h % 2 ? -0.06 : 0.06), -1.16 - 0.44 * h + 0.10 * Math.sin(t * 1.25 + h)]; }),
  quanh: () => cung(24), cho: () => { const L = cung(26); L.splice(24, 0, [1.18, 0.34]); return L; },
  thap: () => { const T = [[0.02, -2.75], [1.28, -2.45], [0.62, -1.30]], L = []; for (let i = 0; i < 10; i++) for (const t of T) { const h = [3, 2, 2, 1, 1, 1, 0, 0, 0, 0][i], k = [0, 0, 1, 0, 1, 2, 0, 1, 2, 3][i]; L.push([t[0] + (k - (3 - h) / 2) * 0.295, t[1], h * 0.178]); } return L; },
}[lay]());
const BIENXA = (j) => { const v = Math.floor(j / 3), c = [-0.35, 0.95, -1.35, 2.0, -2.25, 0.35, -0.85, 1.55, -1.85, 2.6][v % 10], z = v % 2 ? -6.25 : -5.25; return [NX + c + (j % 3 - 1) * 0.36, z - (j % 3 === 1 ? 0.42 : 0) + (v > 4 ? -0.95 : 0)]; };
const GHESO = [[-0.155, 0.045, 0.02], [0.155, 0.045, 0.02], [0, 0.055, -0.10]], NHO = [0, 0, 0, 0, 0.03, 0.10, 0.18, 0.18, 0.32, 0.36, 0.78, 0.90, 0.90, 1.25, 1.35, 1.35];      // tay dài thêm bao nhiêu ở đầu mỗi câu
const caiNa = (ctx) => {
  if (N) return N; const { world, cast, run } = ctx, S = cai(ctx), W = world.props, app = pc.Application.getApplication(), q = new pc.Quat(), D = cast.actors.deo, up = [0, 1, 0];
  N = { bat: false, g: 0, gDen: 0, dai: 0, daiDen: 0, p: [NX, GD + 0.04, NZ + 0.7], v: [0, 0, 0], keo: null, cang: 0, rung: 0, q: [], t: 0, B: BIEN.map((id, i) => ({ id, i, e: W[id], m: 'an', x: 0, y: 0, z: 0, yaw: 0, s: 1, k: COB(i) })), tui: [], so: 0, soT: 0, choi: null, ra: false, lay: null };
  const cao = (x, z) => S.cao(x, z), nuoc = () => S.muc, day_ = (x, z) => MAX(cao(x, z), nuoc() - 0.09);
  const at = N.at = (ms, fn) => N.q.push({ t: N.t + ms / 1000, fn }), keu = (t) => tieng(t);
  // ── vỏ sò (túi ná)
  const cho = () => { const d = N.bung > 0 ? 0 : N.dai; return [NX, MAX(GD + 0.07, GD + 0.45 - 0.42 * d) , NZ + 0.60 + 0.30 * MIN(1, d)]; };
  const vat = (dt) => {
    if (N.bung > 0) N.bung -= dt; if (N.g < 0.97) { N.p = [NX, GD + 0.05, NZ + 0.7]; N.v = [0, 0, 0]; if (N.g > 0.6) N.p[1] += 0; return; }
    if (N.keo) { const k = MIN(1, dt * (N.keo.f || 20)); for (let i = 0; i < 3; i++) { const o = N.p[i]; N.p[i] += (N.keo.p[i] - N.p[i]) * k; N.v[i] = (N.p[i] - o) / MAX(dt, 1e-3) * 0; } return; }
    const g = cho(), n = MAX(1, Math.ceil(dt / 0.008)), h = dt / n, K = N.mem ? 60 : 300, C = N.mem ? 9 : 8.5; for (let j = 0; j < n; j++) for (let i = 0; i < 3; i++) { N.v[i] += ((g[i] - N.p[i]) * K - N.v[i] * C) * h; N.p[i] += N.v[i] * h; } const y = cao(N.p[0], N.p[2]) + 0.07; if (N.p[1] < y) { N.p[1] = y; N.v[1] = Math.abs(N.v[1]) * 0.3; }
  };
  // ── các bạn biển
  const den = (b, p, o = {}) => { b.m = 'nhay'; b.t = -(o.tre || 0) / 1000; b.ms = (o.ms || 420) / 1000; b.c = o.cao ?? 0.45; b.toi = typeof p === 'function' ? p : () => p; b.xong = o.xong; b.p0 = null; b.xoay = o.xoay || 0; };
  const trongTui = (b, j) => () => { const g = GHESO[j]; return [N.p[0] + g[0], N.p[1] + g[1], N.p[2] + g[2]]; };
  const hien = (b, on = true) => { b.e.enabled = on; b.e.__touched = true; if (!on) b.m = 'an'; };
  const dungO = (b, c) => { b.m = 'dung'; b.x = c[0]; b.z = c[1]; b.h = c[2] || 0; b.s = 1; hien(b); };
  N.noi = (b, j) => { const s = BIENXA(j); b.m = 'noi'; b.x = s[0]; b.z = s[1]; b.s = 1; b.h = 0; hien(b); };
  // đưa n bạn về chỗ của kiểu đứng `lay`: ai ở xa thì bơi vào, bò ngang tới chỗ, tới tháp thì nhảy lên vai nhau
  N.xep = (n, lay, { now = false, tre = 0, sp = 3.0 } = {}) => {
    const C = CHO(lay), cu = N.lay; N.lay = lay; N.tui = []; N.so = 0; N.B.forEach((b, i) => {
      if (i >= n) { hien(b, false); return; } const c = C[i]; if (now) { dungO(b, c); return; } if (b.m === 'dung' && cu === lay && HYP(b.x - c[0], b.z - c[1]) < 0.05) return;
      if (b.m === 'an' || !b.e.enabled) { const s = BIENXA(i); b.x = s[0]; b.z = s[1] - 0.5; b.s = 1; hien(b); } if (b.m === 'bay' || b.m === 'tui' || b.m === 'nhay') b.h = 0;
      b.m = 'di'; b.t = -(tre + (i % 9) * 60) / 1000; b.sp = sp * (0.88 + 0.24 * lon(i)); b.cho = c; b.xong = null; const xa = b.z < -3.6; b.path = xa ? [[MIN(1.75, MAX(-0.5, c[0] * 0.7 + b.x * 0.25)), -3.45], [c[0], c[1]]] : [[c[0], c[1]]];
    });
  };
  N.bien = (n, now) => { N.lay = null; N.B.forEach((b, i) => { if (i >= n) { hien(b, false); return; } if (now || !['bay', 'noi'].includes(b.m) || !b.e.enabled) N.noi(b, i); }); N.tui = []; };
  // ba bạn của lượt v nhảy vào vỏ sò
  N.ba = (v) => [0, 1, 2].map((j) => N.B[(N.thuTu ? N.thuTu[v * 3 + j] : v * 3 + j)]);
  N.nap = (v, { ms = 420, now = false } = {}) => { N.tui = N.ba(v); N.tui.forEach((b, j) => { if (!b) return; if (now) { b.m = 'tui'; b.j = j; b.s = 1; b.h = 0; hien(b); return; } b.h = b.h || 0; den(b, trongTui(b, j), { ms: ms * (1 - j * 0.08), tre: j * ms * 0.22, cao: 0.42, xong: () => { b.m = 'tui'; b.j = j; b.h = 0; N.v[1] -= 1.1; keu('bop'); } }); });
    if (N.lay === 'hang') N.B.forEach((b, i) => { if (b.m === 'dung' || b.m === 'di') { const c = CHO('hang')[i - v * 3 - 3]; if (c) { b.m = 'di'; b.t = 0; b.sp = 1.7; b.cho = c; b.path = [[c[0], c[1]]]; } } }); };
  // thả: ba bạn bay vòng cung ra biển, mỗi bạn rơi một chỗ, tõm tõm tõm
  N.tha = (v, { luc = 0.8, so = true } = {}) => {
    const p = [...N.p], d = [NX - p[0], CHAC[0][1] - p[1], NZ - p[2]], L = HYP(...d) || 1; N.keo = null; N.bung = 0.34; N.rung = 0.10 + luc * 0.10; const f = 5 + luc * 7; N.v = [d[0] / L * f, d[1] / L * f + 2, d[2] / L * f]; N.cang = 0; keu('tung');
    N.tui.forEach((b, j) => { if (!b) return; const s = BIENXA(v * 3 + j), du = b.i === 24; b.m = 'bay'; b.t = 0; b.h = 0; b.p0 = trongTui(b, j)(); b.ms = du ? 3.1 : 1.05 + luc * 0.12 + j * 0.13; b.c = (du ? 1.5 : 1.05 + luc * 0.55) + (j % 2) * 0.16; b.p1 = [s[0], nuoc() - 0.05, s[1]]; b.xoay = du ? 0 : (j % 2 ? -1 : 1) * (360 + 0 * j); b.du = du; b.s = 1; });
    N.tui = []; N.dai = MIN(N.daiDen, N.dai + N.moiLuot); if (so) N.hienSo(v + 1); run(['nhun', 'deo', 0.07, 1, 300]);
  };
  N.hienSo = (k) => { N.so = k; N.soT = N.t; };
  const buocBan = (b, dt) => {
    if (b.m === 'an') return; const e = b.e, w = nuoc(), ph = b.i * 1.7, nh = N.t * 6.2 + ph; let rx = 0, rz = 0, yaw = b.yaw, s = [1, 1, 1], y;
    if (b.m === 'dung') { y = cao(b.x, b.z) + (b.h || 0); const vui = N.vui ?? 0.5, u = Math.abs(Math.sin(nh * (0.7 + 0.5 * vui))); if (b.h) { rz = Math.sin(N.t * 2.6 + b.z * 3) * 3.2 * b.h; b.dx = Math.sin(N.t * 2.6 + b.z * 3) * -0.03 * b.h / 0.18; } else b.dx = 0; y += (N.lay === 'thap' ? 0 : u * 0.10 * vui); s = [1 + (1 - u) * 0.05, 1 - (1 - u) * 0.07, 1]; const T = N.nhin || [NX, 3], g = Math.atan2(T[0] - b.x, T[1] - b.z) / D2R; yaw = b.yaw + gan180(g + (N.ngo ? Math.sin(N.t * 1.9 + ph) * 55 : Math.sin(N.t * 1.1 + ph) * 14) - b.yaw) * MIN(1, dt * 6); }
    else if (b.m === 'di') { b.t += dt; if (b.t > 0) { const g = b.path[0], dx = g[0] - b.x, dz = g[1] - b.z, d = HYP(dx, dz), st = b.sp * dt; if (d <= st) { b.x = g[0]; b.z = g[1]; b.path.shift(); if (!b.path.length) { if (b.cho[2]) { const c = b.cho; den(b, () => [c[0], cao(c[0], c[1]) + c[2], c[1]], { ms: 420, cao: 0.35, tre: 120, xong: () => dungO(b, c) }); } else dungO(b, b.cho); } } else { b.x += dx / d * st; b.z += dz / d * st; const g2 = Math.atan2(dx, dz) / D2R + (b.i < 18 && b.z > -3.6 ? (dx > 0 ? -80 : 80) : 0); yaw = b.yaw + gan180(g2 - b.yaw) * MIN(1, dt * 10); } } y = day_(b.x, b.z) + Math.abs(Math.sin(N.t * 13 + ph)) * 0.055; rz = Math.sin(N.t * 13 + ph) * 9; if (b.m !== 'di') y = b.m === 'nhay' ? cao(b.x, b.z) : y; }
    else if (b.m === 'nhay') { b.t += dt; if (!b.p0) b.p0 = [b.x, (b.y0 ?? cao(b.x, b.z) + (b.h || 0)), b.z]; const k = kep(b.t / b.ms, 0, 1), g = b.toi(); b.x = b.p0[0] + (g[0] - b.p0[0]) * k; b.z = b.p0[2] + (g[2] - b.p0[2]) * k; y = b.p0[1] + (g[1] - b.p0[1]) * k + Math.sin(Math.PI * k) * b.c; s = [1 - Math.sin(Math.PI * k) * 0.08, 1 + Math.sin(Math.PI * k) * 0.14, 1]; if (k >= 1) { b.xong?.(); } }
    else if (b.m === 'tui') { const g = trongTui(b, b.j)(); b.x = g[0]; b.z = g[2]; const c = N.cang; y = g[1] + Math.abs(Math.sin(N.t * 8 + ph)) * 0.02 * (1 - c); s = [1 + c * 0.12, 1 - c * 0.16, 1]; rx = c * 16; yaw = b.yaw + gan180((b.j === 0 ? -14 : b.j === 1 ? 14 : 0) + (N.keo?.quay || 0) - b.yaw) * MIN(1, dt * 9); }
    else if (b.m === 'bay') { b.t += dt; const k = MIN(1, b.t / b.ms), A = b.p0, Z = b.p1, f = b.du ? 1 - (1 - k) ** 1.7 : k; b.x = A[0] + (Z[0] - A[0]) * f; b.z = A[2] + (Z[2] - A[2]) * f; if (b.du) { const l = 0.30; y = k < l ? A[1] + (b.c + 0.5 - A[1]) * Math.sin(k / l * Math.PI / 2) : b.c + 0.5 + (Z[1] - b.c - 0.5) * ((k - l) / (1 - l)) ** 1.1; rz = Math.sin(N.t * 3.2) * 16 * (k > l ? 1 : 0); b.x += Math.sin(N.t * 3.2) * 0.12 * (k > l ? 1 - k : 0); const ph2 = k > l ? 1 : k / l; s = [1 + 0.30 * ph2 * (1 - k), 1 - 0.10 * ph2, 1 + 0.30 * ph2 * (1 - k)]; } else { y = A[1] + (Z[1] - A[1]) * k + Math.sin(Math.PI * k) * b.c * 1.28; rx = -b.xoay * k; const v = Math.abs(Math.cos(Math.PI * k)); s = [1 - v * 0.06, 1 + v * 0.10, 1]; } yaw = b.yaw + gan180(0 - b.yaw) * MIN(1, dt * 8);
      if (k >= 1) { const s_ = { n: b.du ? 9 : 13 }; run(['emit', 'splash', [b.x, w + 0.03, b.z], s_]); run(['emit', 'ring', [b.x, w + 0.02, b.z], { n: 1 }]); run(['emit', 'spray', [b.x, w + 0.02, b.z], { n: 4 }]); keu('phut'); b.m = 'noi'; b.t0 = N.t; b.p0 = null; } }
    else { const u = b.t0 ? N.t - b.t0 : 9, nay = N.nhao ? MAX(0, Math.sin(N.t * 2.6 + ph * 2.1)) ** 2 * 0.42 : 0; y = w - 0.055 + Math.sin(N.t * 2.3 + ph) * 0.03 - (u < 0.5 ? Math.sin(u * Math.PI * 2) * 0.16 : 0) + nay; rz = Math.sin(N.t * 1.9 + ph) * 9; rx = nay * -40; yaw = b.yaw + gan180(Math.sin(N.t * 0.8 + ph) * 22 - b.yaw) * MIN(1, dt * 5); }
    if (N.ra) y -= N.ra.k * 0.45; b.y = y; b.yaw = yaw; const K = b.k * b.s; e.setPosition(b.x + (b.m === 'dung' ? b.dx || 0 : 0), y, b.z); e.setEulerAngles(rx, yaw, rz); e.setLocalScale(K * s[0], K * s[1], K * s[2]);
  };
  // ── hai cánh tay: lưới ống mềm
  const n1 = 7, n2 = 20, NR = n1 + n2, NS = 8, tay = [0, 1].map(() => null), u3 = (a, b, k) => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k];
  const lamTay = (i) => {
    const m0 = world.P.node('taydeo/doc')?.findComponents('render')[0]?.meshInstances[0]?.material; if (!m0) return null; const m = m0.clone(); m.__baseDiffuse = m0.__baseDiffuse?.clone(); m.update();
    const mesh = new pc.Mesh(app.graphicsDevice), I = [], C = new Uint8Array(NR * NS * 4), uv = new Float32Array(NR * NS * 2), P = new Float32Array(NR * NS * 3), Q = new Float32Array(NR * NS * 3); for (let r = 0; r < NR; r++) for (let s = 0; s < NS; s++) { const o = r * NS + s; C.set([13, 11, 17, 255], o * 4); if (r < NR - 1) { const a = o, b = r * NS + (s + 1) % NS; I.push(a, b, a + NS, b, b + NS, a + NS); } }
    mesh.clear(true, false); mesh.setPositions(P); mesh.setNormals(Q); mesh.setUvs(0, uv); mesh.setColors32(C); mesh.setIndices(I); mesh.update(pc.PRIMITIVE_TRIANGLES); mesh.aabb = new pc.BoundingBox(new pc.Vec3(NX, 0.4, NZ), new pc.Vec3(6, 4, 6)); const mi = new pc.MeshInstance(mesh, m), e = new pc.Entity(`TayNa${i}`); mi.cull = false; e.addComponent('render', { meshInstances: [mi], castShadows: false, receiveShadows: false }); world.root.addChild(e); return { e, mesh, P, Q };
  };
  const veTay = (dt) => {
    const on = N.g > 0.01; for (const [i, k] of [[0, 'armA'], [1, 'armB']]) {
      const T = (tay[i] ||= lamTay(i)), G = W[`gang${i + 1}`], bn = D.bones[k]; if (!T) continue; T.e.enabled = on; G.enabled = on && !(N.ra && N.ra.k > 0.15); G.__touched = true; if (!on) { if (N.an) bn.e.setLocalScale(...bn.bs); continue; } bn.e.setLocalScale(0.01, 0.01, 0.01);
      const v = bn.e.getPosition(), A = [v.x, v.y, v.z], M = CHAC[i], sd = i ? -1 : 1, H = N.ben ? [N.p[0] - 0.22 * N.ben, N.p[1] + 0.03, N.p[2] + (i ? 0.17 : -0.17)] : [N.p[0] + sd * 0.275, N.p[1] + 0.055, N.p[2] - 0.07], d = HYP(H[0] - M[0], H[1] - M[1], H[2] - M[2]), L1 = 0.78 + N.dai * 1.55, L0 = L1 - MAX(0, L1 - d) * muot(MIN(1, MAX(N.cang * 1.7, N.ben || 0))), du = Math.sqrt(MAX(0, L0 * L0 - d * d)), sag = du * 0.50;
      const pos = (u) => { if (u < 0.26) { const t = u / 0.26, c = u3(A, M, t), b = Math.sin(Math.PI * t); c[1] += b * (0.05 - N.dai * 0.14); c[2] -= b * 0.03; c[0] += sd * b * 0.03; return c; }
        const t = (u - 0.26) / 0.74, c = u3(M, H, t), b = Math.sin(Math.PI * t), lo = Math.sin(Math.PI * t * 3 + N.t * 1.6 + i) * b * du * 0.16, r = Math.sin(t * Math.PI * 2) * Math.sin(N.t * 52) * N.rung; c[1] -= b * sag; c[1] += r; c[0] += sd * (b * du * 0.24) + lo + r * 0.4; c[2] += Math.cos(Math.PI * t * 3) * b * du * 0.10; const y = cao(c[0], c[2]) + 0.035; if (c[1] < y) c[1] = y; return c; };
      const g = MIN(1, N.g), R = 0.036 * kep(Math.sqrt((L0 + 0.1) / MAX(d, L0 + 0.1)), 0.55, 1); let nx = 0, ny = 0, nz = 1, cuoi, truoc_; for (let r = 0; r < NR; r++) { const u = (r < n1 ? 0.26 * r / n1 : 0.26 + 0.74 * (r - n1) / (n2 - 1)) * g, c = pos(u), a = pos(MAX(0, u - 0.012)), b = pos(MIN(1, u + 0.012)); let tx = b[0] - a[0], ty = b[1] - a[1], tz = b[2] - a[2]; const l = HYP(tx, ty, tz) || 1; tx /= l; ty /= l; tz /= l; const dt_ = nx * tx + ny * ty + nz * tz; nx -= dt_ * tx; ny -= dt_ * ty; nz -= dt_ * tz; const nl = HYP(nx, ny, nz) || 1; nx /= nl; ny /= nl; nz /= nl; const bx = ty * nz - tz * ny, by = tz * nx - tx * nz, bz = tx * ny - ty * nx;
        for (let s = 0; s < NS; s++) { const o = (r * NS + s) * 3, w = s / NS * Math.PI * 2, cs = Math.cos(w), sn = Math.sin(w), X = nx * cs + bx * sn, Y = ny * cs + by * sn, Z = nz * cs + bz * sn; T.P[o] = c[0] + X * R; T.P[o + 1] = c[1] + Y * R; T.P[o + 2] = c[2] + Z * R; T.Q[o] = X; T.Q[o + 1] = Y; T.Q[o + 2] = Z; } if (r === NR - 1) { cuoi = c; truoc_ = [tx, ty, tz]; } }
      T.mesh.setPositions(T.P); T.mesh.setNormals(T.Q); T.mesh.update(pc.PRIMITIVE_TRIANGLES, false); G.setPosition(...cuoi); const bam = N.g >= 0.98 && !N.ben, h = bam ? [-sd * 0.55, -0.35, 0.75] : truoc_; G.setEulerAngles(-Math.asin(kep(h[1] / HYP(...h), -1, 1)) / D2R, Math.atan2(h[0], h[2]) / D2R, 0); G.setLocalScale(1.05, 1.05, 1.05);
    } N.an = on;
  };
  N.coc = (k) => { W.cocna.enabled = true; W.cocna.__touched = true; W.cocna.setLocalScale(1, MAX(0.02, k), 1); W.voso.enabled = true; W.voso.__touched = true; };
  // ── lượt tự động: nạp, kéo, thả trong T giây
  N.luot = (v, T, luc = 0.75) => { const w = T * 1000; at(0, () => N.nap(v, { ms: w * 0.42 })); at(w * 0.52, () => { const r = cho(); N.keo = { p: [NX + (v % 3 - 1) * 0.16, MAX(GD + 0.10, r[1] - 0.16), NZ + 0.66 + luc * 0.85], f: 5.5 / T }; N.luc_ = luc; }); at(w * 0.93, () => N.tha(v, { luc })); };
  N.chuoi = (tu, den_, T, xong) => { let ms = 0; for (let v = tu; v < den_; v++) { const t = typeof T === 'function' ? T(v) : T; const v_ = v; at(ms, () => N.luot(v_, t)); ms += t * 1000; } if (xong) at(ms + 200, xong); return ms; };
  N.don = () => { N.q = []; N.keo = null; N.choi?.het?.(); N.choi = null; N.bung = 0; N.nhin = null; N.ngo = false; N.nhao = false; N.vui = 0.5; N.thuTu = null; N.ben = 0; N.mem = false; N.cang = 0; };
  N.tat = () => { N.don(); N.bat = false; N.ra = false; N.g = N.gDen = 0; N.dai = 0; N.so = 0; N.lay = null; N.B.forEach((b) => hien(b, false)); for (const k of ['cocna', 'voso', 'gang1', 'gang2', 'soluot']) { W[k].enabled = false; W[k].setLocalScale(1, 1, 1); } veTay(0); };
  // mốc đầu của câu k: tay dài bao nhiêu, mỗi lượt dài thêm bao nhiêu
  N.moc = (k, luot) => { N.don(); N.bat = true; N.ra = false; N.dai = NHO[k]; N.daiDen = NHO[k + 1]; N.moiLuot = (NHO[k + 1] - NHO[k]) / (luot || 1); N.coc(1); };
  const truoc = (dt) => { if (!N.bat) return; N.t += dt; N.g += (N.gDen > N.g ? 1 : -1) * MIN(Math.abs(N.gDen - N.g), dt / 0.75); N.rung *= Math.exp(-dt * 4.2); for (let k = 0; k < 40; k++) { let j = -1; N.q.forEach((c, i) => { if (c.t <= N.t && (j < 0 || c.t < N.q[j].t)) j = i; }); if (j < 0) break; N.q.splice(j, 1)[0].fn(); } N.choi?.buoc?.(dt); vat(dt);
    if (N.keo) { const r = cho(); N.cang = kep((HYP(N.p[0] - NX, N.p[2] - NZ) - 0.6) / 0.95, 0, 1); void r; } else N.cang *= Math.exp(-dt * 14); W.voso.setPosition(...N.p); W.voso.setEulerAngles(N.ben ? 0 : 10 + N.cang * 20, 0, N.ben ? -26 * MIN(1, N.ben * 1.2) : (N.p[0] - NX) * -30);
    for (const b of N.B) buocBan(b, dt); if (N.ra) { N.ra.t += dt; const k = N.ra.k = MIN(1, N.ra.t / 0.35); W.cocna.setLocalScale(1, MAX(0.02, 1 - k), 1); N.g = MAX(0, 1 - k * 1.3); N.p[1] = GD + 0.05 - 0.15 * k; W.voso.setPosition(...N.p); if (k >= 1) { N.tat(); return; } }
    const E = W.soluot; E.enabled = N.so > 0; E.__touched = true; if (N.so) { const t = N.t - N.soT, k = MIN(1, t / 0.22), s = (0.2 + 0.8 * k) * (1 + Math.sin(MIN(1, t / 0.45) * Math.PI) * 0.32); E.setLocalScale(s, s, s); E.setPosition(NX, 0.80 + Math.sin(N.t * 2.4) * 0.02, NZ - 0.62); E.setEulerAngles(0, N.gocSo || 0, 0); for (let i = 1; i <= 10; i++) { const n = E.findByName(`n${i}`); if (n) n.enabled = i === N.so; } } };
  const c0 = cast.update; cast.update = (el, dt) => { const h = MIN(dt, 0.05); truoc(h); c0(el, dt); if (N.bat || N.an) veTay(h); }; return N;
};
// ── trò kéo ná: ngón tay bé nắm vỏ sò, kéo về phía mình rồi thả. `be` lượt đầu do bé kéo, còn lại Dẻo bắn liền tay
const thanh = () => document.querySelector('.kb-panel .kb-range'), datThanh = (v) => { const t = thanh(); if (t && Number(t.value) < v) { t.value = String(v); t.dispatchEvent(new Event('input')); } };
const choiNa = (ctx, n, be) => {
  const { world } = ctx, app = pc.Application.getApplication(), shell = document.getElementById('app-shell'), canvas = app.graphicsDevice.canvas, cam = () => app.root.findByName('MainCamera').camera, v3 = new pc.Vec3(), C = N.choi = { k: 0, muon: 0, n, be, san: false, ban: false, cho: 0, pad: null, T: 0.60 }; let ngon = null, x0 = 0, y0 = 0, xa = 0, bang = null;
  const manhinh = (p) => { cam().worldToScreen(new pc.Vec3(...p), v3); return [v3.x, v3.y]; };
  // điểm dưới ngón tay, trên mặt phẳng nghiêng đi qua vỏ sò: kéo càng xa ná, tay càng dài
  const diem = (sx, sy) => { const c = cam(), o = c.entity.getPosition(), d = c.screenToWorld(sx, sy, 10).sub(o), nn = [0, 1, 0.22], g = N.choi.goc, t = ((g[0] - o.x) * nn[0] + (g[1] - o.y) * nn[1] + (g[2] - o.z) * nn[2]) / (d.x * nn[0] + d.y * nn[1] + d.z * nn[2]); if (!(t > 0)) return null; let x = o.x + d.x * t, z = o.z + d.z * t; const dx = x - NX, dz = z - NZ, L = HYP(dx, dz), m = L > 1.4 ? 1.4 + (L - 1.4) * 0.3 : L; x = NX + dx / (L || 1) * MIN(m, 1.68); z = NZ + dz / (L || 1) * MIN(m, 1.68); z = MAX(NZ + 0.35, z); return [x, MAX(S_cao(x, z) + 0.09, g[1] - (z - g[2]) * 0.22), z]; };
  const S_cao = (x, z) => M.cao(x, z), xy = (e) => { const r = canvas.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  const lap = () => {
    bang = document.querySelector('.kb-panel'); const p = C.pad = document.createElement('div'); p.className = 'pm-erase-pad kb-pad kb-ring kb-na'; p.style.width = p.style.height = '124px'; const m = document.createElement('b'); m.textContent = '👇'; Object.assign(m.style, { position: 'absolute', left: '0', top: '0', display: 'block' }); p.append(m); C.tro = m; shell.append(p); const t = thanh(); if (t) t.style.pointerEvents = 'none';
    p.addEventListener('pointerdown', (e) => { e.stopPropagation(); moTieng(); if (ngon !== null || !C.san) return; ngon = e.pointerId; try { p.setPointerCapture(ngon); } catch (_) { /* synthetic */ } [x0, y0] = xy(e); const s = manhinh(N.p); C.lech = [s[0] - x0, s[1] - y0]; C.goc = [...N.p]; xa = 0; p.classList.add('kb-hold'); ctx.run(['pose', 'deo', 'gasp', [NX, 3]]); });
    p.addEventListener('pointermove', (e) => { if (e.pointerId !== ngon) return; e.stopPropagation(); const [x, y] = xy(e); xa = HYP(x - x0, y - y0); const q = diem(x + C.lech[0], y + C.lech[1]); if (q) { N.keo = { p: q, f: 26 }; if (!C.kich && N.cang > 0.55) { C.kich = true; tieng('phut'); } } });
    const len = (e) => { e.stopPropagation(); if (e.pointerId !== ngon) return; ngon = null; p.classList.remove('kb-hold'); C.kich = false; const L = HYP(N.p[0] - NX, N.p[2] - NZ); if (!N.keo || xa < 24 || L < 0.80) { N.keo = null; N.rung = 0.05; C.cho = 0; bang?.classList.remove('kb-wiggle'); void bang?.offsetWidth; bang?.classList.add('kb-wiggle'); return; } C.san = false; ban(kep((L - 0.6) / 1.0, 0.35, 1.15)); }; p.addEventListener('pointerup', len); p.addEventListener('pointercancel', len);
  };
  const ban = (luc) => { const v = C.k++; N.tha(v, { luc }); C.muon = MAX(C.muon, C.k); datThanh((v + 1) / n * 90); ctx.run(['pose', 'deo', 'cheer', [NX, 3]]); N.at(260, tiep); };
  const tiep = () => { if (N.choi !== C) return; if (C.k >= n) { N.at(1500, () => { if (N.choi === C) { datThanh(100); C.xong = true; C.bo(); } }); return; } if (C.k >= be) C.muon = n; if (C.k < C.muon) { tuBan(); return; } N.nap(C.k, { ms: 420 }); N.at(560, sang); };
  const sang = () => { if (N.choi !== C) return; C.san = true; C.cho = 0; if (C.muon > C.k) C.giup(C.muon - 1); };
  const tuBan = () => { C.san = false; if (C.pad) C.pad.style.visibility = 'hidden'; const v = C.k++, T = C.T; C.T = MAX(0.34, C.T * 0.90); N.luot(v, T, 0.55 + (v % 3) * 0.2); N.at(T * 930, () => datThanh((v + 1) / n * 90)); N.at(T * 1000, tiep); };
  C.bo = () => { C.pad?.remove(); C.pad = null; }; C.het = () => { C.bo(); if (ngon !== null) { ngon = null; N.keo = null; } };
  C.giup = (i) => { if (i < C.k) return; C.muon = MAX(C.muon, i + 1); C.T = MIN(C.T, 0.46); if (C.san) { C.san = false; ngon = null; const v = C.k; C.k++; N.keo = { p: [NX, MAX(GD + 0.1, N.p[1] - 0.1), NZ + 1.35], f: 14 }; N.at(230, () => N.tha(v, { luc: 0.8 })); N.at(300, tiep); } };
  C.buoc = (dt) => { if (C.xong) return; if (!C.pad) { if (!C.co && thanh() && !world.camera.traveling) { C.co = true; lap(); } return; } if (!bang?.isConnected) { C.het(); return; } const [x, y] = manhinh(N.p), s = shell.getBoundingClientRect(), c = canvas.getBoundingClientRect(); C.pad.style.transform = `translate(${x + c.left - s.left - 62}px, ${y + c.top - s.top - 62}px)`; if (C.muon < n) C.pad.style.visibility = C.san ? 'visible' : 'hidden';
    if (C.san && ngon === null) { C.cho += dt; const u = (C.cho % 2.6) / 2.6, k = C.cho > 1.2 ? Math.sin(Math.PI * kep(u / 0.45, 0, 1)) : 0; const g = N.p; if (k > 0.02) N.keo = { p: [NX, MAX(GD + 0.08, g[1] * 0 + GD + 0.45 - 0.42 * N.dai - 0.05 * k), NZ + 0.60 + 0.30 * MIN(1, N.dai) + 0.26 * k], f: 14 }; else N.keo = null; C.tro.style.transform = `translate(${50}px, ${72 + Math.sin(C.cho * 5) * 8}px) scale(1.7)`; C.tro.style.visibility = 'visible'; } else C.tro.style.visibility = 'hidden'; };
  N.nap(0, { ms: 460 }); N.at(620, sang);
};
let tieng = () => {}, moTieng = () => {}; if (typeof window !== 'undefined') import('../shared/tro-moi.js?v=1').then((m) => { tieng = m.tieng; moTieng = m.moTieng; });
const NEO = { deo: [NX, -2.56], com: [3.95, -0.85], bedeo: [4.60, -0.50], ngo: [3.15, -0.72] };
Object.assign(calls, {
  t6vao(ctx) { const n = caiNa(ctx); if (ctx.now) return; n.tat(); n.bat = true; n.coc(0.02); ctx.world.tween(700, (k) => { if (n.bat) n.coc(muot(k)); }); },
  canh6(ctx) { const n = caiNa(ctx); calls.canh({ ...ctx, now: true }, 5); if (!n.bat) { n.tat(); n.bat = true; n.coc(1); } },
  t6ra(ctx) { if (!N?.bat) return; if (ctx.now) { N.tat(); return; } N.don(); N.so = 0; N.ra = { t: 0, k: 0 }; },
  // mỗi câu của trang: đặt đúng mốc đầu, rồi diễn (now: đặt luôn kết quả)
  t6(ctx, k) {
    const { now, run } = ctx, n = caiNa(ctx), S = cai(ctx), ra = () => { n.g = n.gDen = 1; }; if (!n.bat) n.bat = true;
    const F = [
      () => { n.moc(0); n.g = n.gDen = 0; n.ngo = true; n.vui = 0.25; if (now) { n.xep(18, 'rai', { now }); return; } n.xep(18, 'rai', { now: true }); n.B.slice(0, 18).forEach((b, i) => { b.s = 0.02; const x = b.x, z = b.z, t = 200 + ((i * 7) % 18) * 105; n.at(t, () => { run(['emit', 'dust', [x, GD + 0.06, z + 0.05], { n: 4 }]); tieng('bop'); ctx.world.tween(420, (u) => { b.s = MAX(0.02, u < 0.6 ? u / 0.6 * 1.22 : 1.22 - (u - 0.6) / 0.4 * 0.22); b.h = Math.sin(Math.PI * u) * 0.16; if (u >= 1) { b.s = 1; b.h = 0; } }); }); }); },
      () => { n.moc(1); n.g = n.gDen = 0; n.ngo = true; n.vui = 0.45; n.xep(18, 'rai', { now }); if (!now) n.at(2300, () => { n.ngo = false; n.nhin = [NX, -8]; }); },
      () => { n.moc(2); n.xep(18, 'rai', { now }); n.nhin = [NX, NZ + 0.4]; if (now) { ra(); n.p = [NX, GD + 0.45, NZ + 0.6]; n.nap(0, { now }); return; } n.g = n.gDen = 0; n.at(1500, () => { n.gDen = 1; tieng('tung'); }); n.at(2300, () => { n.rung = 0.14; n.v = [0, 3.4, 0]; tieng('tung'); run(['emit', 'star', [NX, 0.1, NZ + 0.8], { n: 8 }]); }); n.at(2900, () => n.nap(0, { ms: 520 })); },
      () => { n.moc(3); n.nhin = [NX, NZ - 3]; n.vui = 0.9; ra(); if (now) { n.xep(18, 'rai', { now }); n.ba(0).forEach((b, j) => n.noi(b, j)); return; } if (n.lay !== 'rai') n.xep(18, 'rai', { now: true }); n.nap(0, { now: true }); n.at(250, () => { n.keo = { p: [NX, GD + 0.24, NZ + 1.62], f: 4.2 }; }); n.at(1050, () => n.tha(0, { luc: 1 })); },
      () => { n.moc(4, 5); n.nhin = [NX, NZ - 3]; n.vui = 1; ra(); if (now) { n.bien(18, true); n.hienSo(6); n.dai = n.daiDen; return; } if (n.lay !== 'rai') { n.xep(18, 'rai', { now: true }); } n.ba(0).forEach((b, j) => { if (b.m !== 'noi') n.noi(b, j); }); n.chuoi(1, 6, 0.70, () => { n.nhao = true; }); },
      () => { n.moc(5); ra(); n.vui = 0.9; n.xep(21, 'hang', { now, sp: 3.6 }); },
      () => { n.moc(6, 7); ra(); n.vui = 0.9; n.xep(21, 'hang', { now }); if (now) { n.bien(21, true); n.dai = n.daiDen; return; } choiNa(ctx, 7, 3); },
      () => { n.moc(7); ra(); n.vui = 1; if (now) { n.xep(24, 'quanh', { now }); return; } n.bien(21, false); n.hienSo(7); n.nhao = true; n.at(2300, () => { n.nhao = false; n.xep(24, 'quanh', { sp: 3.7 }); }); },
      () => { n.moc(8, 8); ra(); n.vui = 1; if (now) { n.bien(24, true); n.hienSo(8); n.dai = n.daiDen; return; } n.xep(24, 'quanh'); n.at(500, () => n.chuoi(0, 8, 0.52, () => { run(['pose', 'deo', 'gasp', [NX - 0.6, 1]]); })); },
      () => { n.moc(9, 9); ra(); n.vui = 1; if (now) { n.bien(27, true); n.hienSo(9); n.dai = n.daiDen; return; } n.xep(27, 'cho', { sp: 4.4 }); n.thuTu = [...Array(24).keys(), 25, 26, 24]; n.at(3000, () => n.chuoi(0, 9, 0.44)); },
      () => { n.moc(10); ra(); n.vui = 1; n.xep(30, 'thap', { now, sp: 4.2 }); },
      () => { n.moc(11, 10); ra(); n.vui = 1; n.xep(30, 'thap', { now }); if (now) { n.bien(30, true); n.dai = n.daiDen; return; } choiNa(ctx, 10, 4); },
      () => { n.moc(12); ra(); n.vui = 1; n.bien(30, now); n.hienSo(10); n.nhao = true; },
      () => { n.moc(13); ra(); n.so = 0; n.dai = 1.25; n.bien(30, now); n.nhao = true; n.ben = 0; if (now) { n.ben = 1; n.p = [...KEOVUA]; n.keo = { p: KEOVUA, f: 20 }; S.nhay(V, { tren: 'voso', o: [0, 0.15, 0], ngoi: true }, {}, true); return; }
        S.nhay(V, [1.02, -0.30], { ms: 520, cao: 0.55, face: [NX, -1.2] }); n.at(560, () => S.nhay(V, [1.80, -0.98], { ms: 460, cao: 0.5, face: [NX, -1.2] })); n.at(1080, () => { n.bung = 3; S.nhay(V, { tren: 'voso', o: [0, 0.15, 0], ngoi: true, h: 20 }, { ms: 460, cao: 0.6, vong: 0 }); }); n.at(1560, () => { n.v[1] -= 3; run(['pose', V, 'cheer', [NX, 3]]); });
        [[2000, 0.34], [2450, 0.68], [2900, 1]].forEach(([t, u]) => n.at(t, () => { n.ben = u; const r = [NX, GD + 0.40, NZ + 0.60]; n.keo = { p: r.map((v, i) => v + (KEOVUA[i] - v) * u), f: 9 }; tieng('bop'); })); },
      () => { n.moc(14); ra(); n.so = 0; n.bien(30, now); n.nhao = true; if (now) { S.nhay(V, { tren: 'phao', o: [0, 0, 0] }, {}, true); return; } if (S.ngoi.get(V)?.tren !== 'voso') { n.p = [...KEOVUA]; S.nhay(V, { tren: 'voso', o: [0, 0.15, 0], ngoi: true }, {}, true); } n.ben = 1; n.keo = { p: KEOVUA, f: 20 };
        n.at(420, () => { n.keo = null; n.ben = 0; n.bung = 0.5; n.rung = 0.24; n.v = [-13, 3, 0]; tieng('tung'); run(['pose', V, 'cheer', [0, 0.3]]); run(['dang', V, { s: [0.94, 1.22, 0.94], r: [72, 0, 0], y: 0.10 }, 220]); S.nhay(V, { tren: 'phao', o: [0, 0, 0] }, { ms: 1650, cao: 1.75, vong: 0 }); for (const id of ['com', 'ngo', 'bedeo', 'deo']) run(['pose', id, id === 'bedeo' ? 'cheer' : 'gasp', [0.4, -0.2]]); });
        n.at(1880, () => run(['dang', V, null, 160])); n.at(2090, () => { run(['call', 'lun']); run(['emit', 'star', [0, 0, 0.4], { n: 16 }]); run(['emit', 'dust', [0, GD + 0.08, 0.6], { n: 9 }]); tieng('keng'); run(['nhun', V, 0.16, 3, 1100]); }); n.at(3300, () => run(['pose', V, 'idle', [0.3, 3]])); },
    ]; F[k]();
  },
  lun(ctx) { const S = cai(ctx); ctx.world.tween(700, (k) => { S.xi = k < 1 ? Math.max(0, Math.sin(k * Math.PI * 3)) * (1 - k) * 0.42 : 0; }); },
  naLuot(ctx, i) { if (!ctx.now) N?.choi?.giup?.(i); },
});
const KEOVUA = [3.95, GD + 0.12, -1.58];
const NHIN = { rong: khung(1.55, 0.02, -2.0, 5.1, 16), na: khung(NX - 0.45, 0.10, -1.7, 3.9, 14, -14), choi: khung(NX - 0.35, -0.08, -1.75, 4.75, 21) };
S6.setup = [['call', 'canh6'], DOI, ['gian', 'deo', THU]];
S6.beats = [
  { goc: 't6.l1', focus: khung(0.95, -0.22, -1.35, 3.7, 17), do: [['call', 't6', 0], im('com', [1.2, -1]), im('bedeo', [1.2, -1], 'gasp'), im('ngo', [1.2, -1]), im('deo', [1.2, -1])] },
  { goc: 't6.l2', focus: khung(2.55, 0.12, -1.1, 3.1, 10), do: [['call', 't6', 1], noi('ngo', [2.0, 1.2], 'gasp'), ...sau(1500, noi('ngo', [2.2, 0.6], 'pointAt')), im('com', [2, -1], 'gasp'), im('bedeo', [2, -1])] },
  { goc: 't6.l3', focus: khung(NX - 0.1, 0.10, -1.9, 3.3, 12), do: [['call', 't6', 2], ['walk', 'deo', NEO.deo, [NX, 3], 2.0, 'cheer'], ...sau(1300, noi('deo', [NX, 3], 'cheer')), im('ngo', [NX, -1.4], 'clap'), im('com', [NX, -1.4]), im('bedeo', [NX, -1.4])] },
  { goc: 't6.l4', focus: khung(NX - 0.3, 0.18, -2.2, 5.4, 15, -24), do: [['call', 't6', 3], ['enter', 'deo', NEO.deo, [NX, 3]], im('deo', [NX, 3], 'cheer'), ...sau(1200, im('ngo', [NX, -6], 'cheer'), im('com', [NX, -6], 'cheer'), im('bedeo', [NX, -6], 'cheer'))] },
  { goc: 't6.l5', focus: khung(2.45, 0.22, -1.9, 4.8, 13), do: [['call', 't6', 4], ['enter', 'deo', NEO.deo, [NX, 3]], im('deo', [NX, 3], 'cheer'), noi('ngo', [2.6, 3], 'cheer'), ['nhun', 'ngo', 0.10, 5, 3000]] },
  { goc: 't6.l6', focus: khung(3.0, 0.05, -1.2, 4.4, 13), do: [['call', 't6', 5], noi('bedeo', [3.4, 2.2], 'pointAt'), ...sau(2000, noi('bedeo', [2.0, 0.6], 'pointAt')), im('deo', [1.2, -1], 'gasp'), im('ngo', [1.2, -1], 'gasp'), im('com', [1.2, -1])] },
  { goc: 't6.l7', focus: NHIN.choi, do: [['call', 't6', 6], im('deo', [NX, 3], 'cheer'), im('ngo', [NX, -1.2]), im('com', [NX, -1.2]), im('bedeo', [NX, -1.2])],
    interactive: { type: 'slider', hint: '👇 Kéo tay ná về phía bé rồi thả!', from: '🏖️', to: '🌊', focus: NHIN.choi, goal: 0.99, steps: Array.from({ length: 7 }, (_, i) => ({ at: (i + 1) / 7 * 0.9, do: [['call', 'naLuot', i]] })) } },
  { goc: 't6.l8', focus: khung(2.75, 0.18, -1.5, 3.9, 12), do: [['call', 't6', 7], noi('ngo', [2.6, 3], 'cheer'), ['nhun', 'ngo', 0.16, 3, 1500], im('deo', [NX, 3], 'cheer'), ...sau(2300, noi('ngo', [1.6, -1.0], 'gasp'))] },
  { goc: 't6.l9', focus: khung(NX - 0.35, 0.05, -1.9, 3.7, 13), do: [['call', 't6', 8], noi('deo', [NX, 3], 'cheer'), im('ngo', [NX, -6]), im('com', [NX, -6], 'cheer'), im('bedeo', [NX, -6], 'cheer')] },
  { goc: 't6.l10', focus: khung(1.35, -0.18, -0.5, 2.7, 12), do: [['call', 't6', 9], im('deo', [NX, 3], 'cheer'), ...sau(2700, ['focus', khung(1.75, 0.40, -2.6, 5.6, 14)]), im('ngo', [1.2, 0.3], 'gasp'), im('com', [1.2, 0.3]), im('bedeo', [1.2, 0.3], 'cheer')] },
  { goc: 't6.l11', focus: khung(2.05, 0.18, -1.6, 5.0, 10), do: [['call', 't6', 10], noi('com', [2.4, 1.6], 'wave'), ...sau(1900, noi('com', [1.6, 0.4], 'pointAt')), im('deo', [NX, 3], 'gasp'), im('ngo', [1, -1], 'gasp'), im('bedeo', [1, -1], 'cheer')] },
  { goc: 't6.l12', focus: khung(NX - 0.75, -0.08, -1.75, 4.85, 20), do: [['call', 't6', 11], im('deo', [NX, 3], 'cheer'), im('ngo', [NX, -1.2]), im('com', [NX, -1.2]), im('bedeo', [NX, -1.2])],
    interactive: { type: 'slider', hint: '👇 Kéo thật khéo rồi thả!', from: '🏖️', to: '🌊', focus: khung(NX - 0.75, -0.08, -1.75, 4.85, 20), goal: 0.99, steps: Array.from({ length: 10 }, (_, i) => ({ at: (i + 1) / 10 * 0.9, do: [['call', 'naLuot', i]] })) } },
  { goc: 't6.l13', focus: khung(2.75, 0.22, -1.6, 4.1, 13), do: [['call', 't6', 12], noi('ngo', [2.6, 3], 'cheer'), ['nhun', 'ngo', 0.18, 4, 2200], im('com', [3.4, 3], 'cheer'), im('bedeo', [4.0, 3], 'clap'), im('deo', [NX, 3], 'gasp')] },
  { goc: 't6.l14', focus: khung(3.0, 0.02, -1.3, 3.7, 12, -26), do: [['walk', 'ngo', [2.55, -0.12], [NX, -1.2], 1.6, 'gasp'], ['call', 't6', 13], noi(V, null, 'cheer'), im('com', [NX, -1.2], 'gasp'), im('bedeo', [NX, -1.2], 'cheer'), im('deo', [NX, 3], 'gasp')] },
  { goc: 't6.l15', focus: khung(1.95, 0.42, -0.9, 5.0, 11), do: [['enter', 'ngo', [2.55, -0.12], [0, 0.4]], ['call', 't6', 14], ...sau(2700, ['focus', khung(0.35, -0.05, 0.1, 2.7, 9)]), ...sau(3300, im('com', [0, 0.4], 'cheer'), im('bedeo', [0, 0.4], 'clap'), im('ngo', [0, 0.4], 'cheer'))] },
];
S5.leave = [['call', 't6ra']];
