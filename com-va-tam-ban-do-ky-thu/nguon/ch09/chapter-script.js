// Chương 9 · Robot Bin bị lạc lệnh.  a: bến cảng đá (x -21) · biển giữa a và b (thuyền ở x -5,2) · b: Xưởng Tí Hon mái vỏ thuyền úp (x 8) · c: Mũi Hải Đăng (x 22,2)
// Sàn xưởng: ô .74 m. Bin đứng ô (7.38, .42) nhìn vào trong là hướng Bắc; tiến 2 ô tới (7.38, -1.06); kệ sao bên phải (8.30, -1.06); thùng ở hàng đầu, phía rẽ phải (8.86, .42)
// Trò: mặc áo phao (drag) · cá chuồn nhảy qua sóng (tap) · hai thẻ sai thứ tự (drag) · ba thẻ đúng thứ tự (drag) · bấm nút chạy (tap) · xoay ngọn hải đăng (quay) · đố vui
// Biển, thuyền nhấp nhô, hải âu, bọt sóng, Bin chạy từng ô: calls.song và calls.bin ở dưới
import { lenXe, yawCua } from '../shared/xe.js?v=1';
import { TAY_NGHE as T } from '../shared/tay-nghe.js?v=2';
const B = 8, C = 22.2, WL = -0.34, D2R = Math.PI / 180, FY = 0.058;
const BEN = -13.95, KHOI = -5.2, TOI = -1.6, DAO = B - 5.55, TZ = 0.62;      // chỗ thuyền: ở bến, ngoài khơi, lúc thấy đảo, ở cầu đảo
const GC = [0, -0.10, -0.12, -52], GR = [0, 0.10, -1.02, -40], GS = [0, 0.60, 1.28, -66];      // ghế (mét, tính từ gốc thuyền, mũi về +z): Cốm, Ông Rùa, Sao Ước
const khung = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face], tre = (ms, c) => ['delay', ms, c];
// ô của Bin
const X0 = B - 0.62, O = 0.74, R0 = 0.42, oBin = [X0, R0], SAO_KE = 'kesao', THUNG = [X0 + 2 * O, FY, R0];
// bảng lệnh
const BX = B - 1.66, BZ = -2.45, oThe = (i) => [BX + (i - 2) * 0.54, FY + 1.16, BZ + 0.082], khay = (i) => [BX + (i - 2) * 0.54, FY + 0.672, BZ + 0.115];
const DEN = [C + 0.10, 0.49, -0.62];

const S = {}, kep = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), muot = (t) => t * t * (3 - 2 * t);
const mau = (o) => { const m = new pc.StandardMaterial(); m.useLighting = false; m.useFog = false; m.useTonemap = false; m.diffuse = new pc.Color(0, 0, 0); m.emissive = new pc.Color(1, 1, 1); m.cull = pc.CULLFACE_NONE; Object.assign(m, o); m.__unlit = true; m.update(); return m; };
const giay = (w, h, ve, lap = false) => { const c = document.createElement('canvas'); c.width = w; c.height = h; ve(c.getContext('2d'), w, h); const t = new pc.Texture(pc.Application.getApplication().graphicsDevice, { width: w, height: h, format: pc.PIXELFORMAT_RGBA8, mipmaps: lap, anisotropy: lap ? 8 : 1 }); t.addressU = t.addressV = lap ? pc.ADDRESS_REPEAT : pc.ADDRESS_CLAMP_TO_EDGE; t.setSource(c); return t; };
const vat = (world, ten, mesh, mat, order) => { const mi = new pc.MeshInstance(mesh, mat), e = new pc.Entity(ten); mi.cull = false; if (order) mi.drawOrder = order; e.addComponent('render', { meshInstances: [mi], castShadows: false, receiveShadows: false }); world.root.addChild(e); return e; };
// một đám cụm mềm vẽ chung một lần: bọt sóng, khói
function dam(world, ten, N, tex, op = 1) {
  const g = new pc.Mesh(pc.Application.getApplication().graphicsDevice), P = new Float32Array(N * 12), U = [], I = [], n = []; for (let i = 0; i < N; i++) { U.push(0, 0, 1, 0, 1, 1, 0, 1); const b = i * 4; I.push(b, b + 1, b + 2, b, b + 2, b + 3); n.push(0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1); }
  g.clear(true, false); g.setPositions(P); g.setNormals(n); g.setUvs(0, U); g.setIndices(I); g.update(); const m = mau({ opacityMap: tex, opacityMapChannel: 'a', emissiveMap: tex, opacity: op, blendType: pc.BLEND_NORMAL, depthWrite: false }), e = vat(world, ten, g, m, 6), R = new pc.Vec3(), Tt = new pc.Vec3();
  return { e, m, ve(L) { e.enabled = L.length > 0; if (!L.length) return; const cam = S.cam; R.copy(cam.right); Tt.copy(cam.up); P.fill(0); for (let i = 0; i < Math.min(N, L.length); i++) { const [x, y, z, s, sy = 1] = L[i], k = i * 12, v = s * sy; for (const [q, a, b] of [[0, -s, -v], [3, s, -v], [6, s, v], [9, -s, v]]) { P[k + q] = x + R.x * a + Tt.x * b; P[k + q + 1] = y + R.y * a + Tt.y * b; P[k + q + 2] = z + R.z * a + Tt.z * b; } } g.setPositions(P); g.update(); } };
}
const cumTex = () => S.cx ||= giay(64, 64, (g) => { const r = g.createRadialGradient(32, 32, 0, 32, 32, 32); [[0, 0.9], [0.3, 0.62], [0.65, 0.2], [1, 0]].forEach(([k, a]) => r.addColorStop(k, `rgba(255,255,255,${a})`)); g.fillStyle = r; g.fillRect(0, 0, 64, 64); });
// ── mặt biển: lưới theo máy quay, từng lớp sóng chạy vào bờ. Ảnh vẽ theo pha của sóng nên bọt nằm đúng đỉnh
const KS = 2 * Math.PI / 2.35, pha = (x, z, t) => z * KS + 1.15 * Math.sin(x * 0.37 + z * 0.21) + 0.55 * Math.sin(x * 0.93 - z * 0.4 + 1.7) - t * 1.25;
const song = (x, z, t) => { const s = Math.sin(pha(x, z, t)), A = (0.035 + 0.075 * kep((z + 9) / 11) + 0.05 * kep((z - 1) / 5)) * S.cao; return A * (2 * Math.pow((1 + s) / 2, 1.7) - 0.85) + 0.055 * S.cao * Math.sin(x * 0.85 + t * 1.5 + z * 0.3) * kep((z + 20) / 16); };
function bien(world) {
  const tex = giay(512, 512, (g, w) => {
    const im = g.createImageData(w, w), d = im.data, lop = [[0.00, 172, 220, 214], [0.17, 196, 232, 222], [0.25, 220, 243, 232], [0.33, 196, 231, 222], [0.52, 160, 210, 210], [0.75, 142, 198, 204], [0.90, 156, 208, 208], [1.00, 172, 220, 214]];
    for (let y = 0; y < w; y++) { const v = y / w; let i = 0; while (v > lop[i + 1][0]) i++; const a = lop[i], b = lop[i + 1], k = muot((v - a[0]) / (b[0] - a[0])); for (let x = 0; x < w; x++) { const q = (y * w + x) * 4; for (let c = 0; c < 3; c++) d[q + c] = a[c + 1] + (b[c + 1] - a[c + 1]) * k; d[q + 3] = 255; } } g.putImageData(im, 0, 0);
    let s = 23; const r = () => ((s = (s * 16807) % 2147483647) / 2147483647); g.lineCap = 'round';
    for (let i = 0; i < 64; i++) { const x = r() * w, y = (0.30 + r() * 0.78) * w % w, l = 26 + r() * 60; g.globalAlpha = 0.30; g.strokeStyle = r() < 0.5 ? '#d2f0e8' : '#84bcc8'; g.lineWidth = 2 + r() * 4; for (const o of [-w, 0, w]) { g.beginPath(); g.moveTo(x + o, y); g.quadraticCurveTo(x + o + l / 2, y - 7, x + o + l, y); g.stroke(); } }
    for (let i = 0; i < 9; i++) { const x = i * w / 9 + r() * 22, l = 30 + r() * 30, y = 0.245 * w + (r() - 0.5) * 12; g.globalAlpha = 0.9; g.strokeStyle = '#fbfffa'; for (const o of [-w, 0, w]) { g.lineWidth = 6.5; g.beginPath(); g.moveTo(x + o, y + 3); g.quadraticCurveTo(x + o + l / 2, y - 9, x + o + l, y + 3); g.stroke(); g.lineWidth = 3; g.globalAlpha = 0.55; g.beginPath(); g.moveTo(x + o + 6, y + 15); g.quadraticCurveTo(x + o + l / 2, y + 6, x + o + l - 8, y + 15); g.stroke(); g.globalAlpha = 0.9; } }
  }, true);
  const Zs = []; for (let z = 9; z > -84;) { Zs.push(z); z -= z > 4 ? 0.55 : z > -7 ? 0.33 : z > -14 ? 0.7 : z > -30 ? 1.7 : 6; } const nx = 72, dx = 0.62, nz = Zs.length, N = (nx + 1) * nz, P = new Float32Array(N * 3), U = new Float32Array(N * 2), K = new Float32Array(N * 4).fill(1), I = [];
  for (let j = 0; j < nz - 1; j++) for (let i = 0; i < nx; i++) { const a = j * (nx + 1) + i, b = a + nx + 1; I.push(a, a + 1, b + 1, a, b + 1, b); } const g = new pc.Mesh(pc.Application.getApplication().graphicsDevice); g.clear(true, false); g.setPositions(P); g.setUvs(0, U); g.setColors(K); g.setNormals(P.map((_, i) => (i % 3 === 1 ? 1 : 0))); g.setIndices(I); g.update();
  const m = mau({ emissiveMap: tex, emissiveVertexColor: true }); m.useFog = true; m.update(); const e = vat(world, 'BienSong', g, m);
  return { e, m, ve(cx, t, th) {
    const x0 = Math.round((cx - nx * dx / 2) / dx) * dx; let k = 0; const co = th && Math.abs(th.x - cx) < 14, rong = 1 + Math.max(0, 0);
    for (let j = 0; j < nz; j++) { const z = Zs[j], xa = z < -14 ? 1 + (-14 - z) / 22 : 1; for (let i = 0; i <= nx; i++, k++) {
      const x = cx + (x0 + i * dx - cx) * xa * rong; let y = song(x, z, t), b = 1; if (co && Math.abs(x - th.x) < 3.2 && Math.abs(z - TZ) < 1.6) { const u = Math.max(0, 1 - Math.max(0, Math.hypot((x - th.x - 0.1) / 1.75, (z - TZ) / 0.62) - 1) / 0.55), q = muot(kep(u)); y += (th.h - 0.11 + th.dp * (x - th.x) - y) * q; b = 1 - 0.13 * q; }
      P[k * 3] = x; P[k * 3 + 1] = WL + y; P[k * 3 + 2] = z; U[k * 2] = x * 0.16 + S.troi; U[k * 2 + 1] = pha(x, z, t) / (2 * Math.PI); const n = kep((z + 12) / 20), xa_ = kep((-z - 8) / 40); K[k * 4] = (1 - 0.17 * n) * b + 0.0 * xa_; K[k * 4 + 1] = (1 - 0.07 * n) * b; K[k * 4 + 2] = (1 - 0.045 * n) * b; } }
    g.setPositions(P); g.setUvs(0, U); g.setColors(K); g.update();
  } };
}
// tia đèn: hai nón sáng mềm, quay quanh đèn
function tia(world, ten, dai, r0, r1) {
  const P = [], K = [], I = [], n = 14, m = 6; for (const s of [-1, 1]) for (let j = 0; j <= m; j++) for (let i = 0; i < n; i++) { const u = j / m, r = r0 + (r1 - r0) * u, a = i / n * Math.PI * 2; P.push(s * dai * u, Math.sin(a) * r, Math.cos(a) * r); K.push(1, 1, 1, Math.pow(1 - u, 1.6)); } for (let s = 0; s < 2; s++) for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) { const o = s * (m + 1) * n, a = o + j * n + i, b = o + j * n + (i + 1) % n; I.push(a, b, a + n, b, b + n, a + n); }
  const g = new pc.Mesh(pc.Application.getApplication().graphicsDevice); g.setPositions(P); g.setNormals(P.map((_, i) => (i % 3 === 1 ? 1 : 0))); g.setColors(K); g.setIndices(I); g.update(); const mt = mau({ emissive: new pc.Color(1, 0.86, 0.50), opacityVertexColor: true, opacityVertexColorChannel: 'a', opacity: 0, blendType: pc.BLEND_ADDITIVEALPHA, depthWrite: false }), e = vat(world, ten, g, mt, 7); e.enabled = false; return { e, m: mt };
}
const CA = [[KHOI + 2.85, -1.30, 0], [KHOI + 4.0, -0.55, 0.9], [KHOI + 2.95, 0.45, 1.9]];      // chỗ ba con cá chuồn ló đầu, trước mũi thuyền
const nut = (world, r) => world.P.node(r), goc = (e) => e.__goc ||= { r: e.getLocalRotation().clone(), p: e.getLocalPosition().clone(), s: e.getLocalScale().clone() };

const calls = {
  // mọi thứ sống động: biển, thuyền, cá, hải âu, bánh răng, cối gió, khói, tia đèn, Bin chạy
  song({ world, cast, now }) {
    S.q ||= new pc.Quat(); S.cam = pc.Application.getApplication().root.findByName('MainCamera'); S.cao ??= 1; S.troi ??= 0; S.tk ||= { cao: 0.55, toc: 0, mau: [1, 1, 1], tia: 0, tiaN: 0 }; if (now) { S.cao = S.tk.cao; S.mauNay = null; }
    if (!S.bien) { for (const e of world.root.children.slice()) if (e.name === 'Water') e.enabled = false; for (const w of pc.Application.getApplication().root.find((n) => n.name === 'Water')) w.enabled = false; S.bien = bien(world); S.bot = dam(world, 'BotSong', 90, cumTex(), 0.9); S.khoi = dam(world, 'Khoi', 26, cumTex(), 0.7); S.tiaTo = tia(world, 'TiaTo', 11, 0.10, 1.15); S.tiaNho = tia(world, 'TiaNho', 0.95, 0.022, 0.17); }
    const xoay = (r, x, y, z) => { const e = nut(world, r); if (!e) return; const g = goc(e); S.q.setFromEulerAngles(x, y, z); e.setLocalRotation(S.q.mul2(g.r, S.q)); }; let doi = true;
    world.onUpdate = (_el, dt0) => {
      const dt = Math.min(0.1, dt0 || 0.016), t = S.t = (S.t || 0) + dt, c = S.cam?.getPosition(); if (!c) return; const cx = S.cx0 = c.x, tk = S.tk, pr = world.props;
      S.cao += (tk.cao - S.cao) * Math.min(1, dt * 1.5); S.toc = (S.toc || 0) + (tk.toc - (S.toc || 0)) * Math.min(1, dt * 2); S.troi = (S.troi + S.toc * dt * 0.16) % 1; S.mauNay ||= [...tk.mau]; for (let i = 0; i < 3; i++) S.mauNay[i] += (tk.mau[i] - S.mauNay[i]) * Math.min(1, dt * 1.2); S.bien.m.emissive = new pc.Color(...S.mauNay); S.bien.m.update(); const ms = S.bot.m; ms.emissive = new pc.Color(...S.mauNay.map((v) => Math.min(1, v * 1.02))); ms.update();
      // thuyền: nổi theo sóng
      const e = pr.thuyen; let th = null; if (e?.enabled) {
        if (S.di && e.__anim?.den) S.di = null; if (S.di) { const d = S.di; d.t += dt * 1000; const k = kep(d.t / d.ms), p = e.getPosition(); e.setPosition(d.a + (d.b - d.a) * (d.deu ? k : muot(k)), p.y, TZ); if (k >= 1) S.di = null; }
        const p = e.getPosition(), h = (song(p.x - 0.7, TZ, t) + song(p.x + 0.7, TZ, t) + song(p.x, TZ - 0.4, t) + song(p.x, TZ + 0.4, t)) / 4 * 0.95, dp = (song(p.x + 1.2, TZ, t) - song(p.x - 1.2, TZ, t)) / 2.4 * 1.5 + 0.018 * S.cao * Math.sin(t * 1.3), dr = (song(p.x, TZ + 0.45, t) - song(p.x, TZ - 0.45, t)) / 0.9 * 0.28, y = yawCua(e);
        e.setPosition(p.x, WL + h, p.z); e.setEulerAngles(0, y, 0); S.q.setFromEulerAngles(-Math.atan(dp) / D2R, 0, 0); const qr = new pc.Quat().mul2(e.getRotation(), S.q); S.q.setFromEulerAngles(0, 0, kep(Math.atan(dr) / D2R, -5, 5)); e.setRotation(qr.mul(S.q)); th = { x: p.x, h, dp }; xoay('thuyen/co', 0, Math.sin(t * 5) * 12 + Math.sin(t * 7.3) * 6, 0); const b = nut(world, 'thuyen/buom'), g = b && goc(b); if (b) b.setLocalScale(g.s.x * (1 + 0.10 * Math.sin(t * 1.7)), g.s.y, g.s.z); }
      S.bien.ve(cx, t, th);
      // bọt sóng: trước mũi, dọc mạn, sau đuôi; nước bắn khi cá nhảy
      const L = []; if (th && S.toc > 0.05) { const f = Math.min(1, S.toc); for (let i = 0; i < 44; i++) { const u = (t * (0.42 + (i % 5) * 0.05) + i * 0.137) % 1, s = i % 2 ? 1 : -1, x = th.x + 1.85 - u * 4.4, w = (0.10 + 0.50 * Math.min(1, u * 3.2)) + 0.22 * u, z = TZ + s * w + Math.sin(i * 7) * 0.05; L.push([x, WL + th.h + 0.01 + 0.05 * Math.sin(Math.PI * Math.min(1, u * 5)), z, (0.045 + 0.085 * u + (i % 3) * 0.018) * f * Math.sin(Math.PI * Math.min(1, u * 1.05 + 0.04)) * 1.2, 0.48]); } }
      (S.ban ||= []).forEach((b) => { b.t += dt; const u = b.t / 0.85; if (u < 1) for (let i = 0; i < 9; i++) { const a = i * 0.7 + b.x; L.push([b.x + Math.cos(a) * 0.26 * u * (0.5 + (i % 3) * 0.3), b.y + (0.34 + (i % 3) * 0.12) * u - 0.60 * u * u, b.z + Math.sin(a) * 0.13 * u, 0.055 * (1 - u) + 0.018]); } }); S.ban = S.ban.filter((b) => b.t < 0.85); if (L.length || S.bot.e.enabled) S.bot.ve(L);
      // cá chuồn
      CA.forEach(([x0, z, f], i) => { const k = `ca${i + 1}`, a = pr[k], x = x0 + (th && Math.abs(th.x - KHOI) < 5 ? th.x - KHOI : 0); if (!a?.enabled || Math.abs(x - cx) > 13) return; const N = S.nhay?.[i]; xoay(`${k}/duoi`, 0, Math.sin(t * 9 + i) * 24, 0); let canh = 62 + Math.sin(t * 3 + i) * 6;
        if (N === undefined || N === null) { a.setPosition(x, WL + song(x, z, t) + 0.03 + Math.sin(t * 2.1 + f) * 0.03, z); a.setEulerAngles(0, -24, 36); } else { const T0 = 3.3, q = (t - N) % (T0 + i * 0.35), d = 1.35, u = q / d; if (u < 1) { const X = x - 0.5 + 1.75 * u; a.setPosition(X, WL + 0.02 + Math.sin(Math.PI * u) * (0.78 + 0.10 * i), z); a.setEulerAngles(0, 6, Math.atan2(Math.cos(Math.PI * u) * 1.5, 1) / D2R * 0.8); canh = 62 - 62 * kep(u * 6) * kep((1 - u) * 7) + Math.sin(t * 34) * 9; if (!a.__bay) { a.__bay = 1; S.ban.push({ t: 0, x: x - 0.5, y: WL + 0.05, z }); } } else { if (a.__bay) { a.__bay = 0; S.ban.push({ t: 0, x: x + 1.25, y: WL + 0.05, z }); } a.setPosition(x - 0.5, WL - 0.6, z); } }
        xoay(`${k}/vT`, 0, -canh, 0); xoay(`${k}/vP`, 0, canh, 0); });
      // hải âu lượn theo khung hình
      ['ha1', 'ha2', 'ha3'].forEach((k, i) => { const a = pr[k]; if (!a) return; const g = S.ha ||= [cx, 3.1]; if (i === 0) { g[0] += (cx - g[0]) * Math.min(1, dt * 0.4); } const q = t * (0.30 + i * 0.05) + i * 2.3, R = 2.5 + i * 0.8, zz = tk.haZ ?? -7.5; a.setPosition(g[0] + Math.cos(q) * R + (i - 1) * 0.9, (tk.haY ?? 2.7) + i * 0.42 + Math.sin(q * 2) * 0.14, zz - Math.sin(q) * R * 0.45); a.setEulerAngles(0, 90 + q / D2R, 0); const f = Math.sin(t * 5 + i * 2) * 22 * (0.6 + 0.4 * Math.sin(t * 0.8 + i)); xoay(`${k}/cT`, -f, 0, 0); xoay(`${k}/cP`, f, 0, 0); });
      for (const k of ['phao1', 'phao2', 'phao3']) { const a = pr[k]; if (!a || Math.abs(a.getPosition().x - cx) > 15) continue; const p = a.getPosition(); a.setPosition(p.x, WL + song(p.x, p.z, t) + 0.03, p.z); a.setEulerAngles(Math.sin(t * 1.3 + p.x) * 6, 0, Math.sin(t * 1.6 + p.z) * 8); }
      if (Math.abs(cx - B) < 9) { xoay('rang1', 0, 0, t * 16); xoay('rang2', 0, 0, -t * 16 * 1.4 + 9); xoay('rang3', 0, 0, t * 16 * 1.75); const n = 22, V = []; for (let i = 0; i < n; i++) { const u = (t * 0.16 + i / n) % 1; V.push([B - 1.9 + Math.sin(u * 5 + i) * 0.06 + u * 0.55, 4.02 + u * 1.25, -1.97, (0.07 + 0.20 * u) * Math.sin(Math.PI * Math.min(1, u * 0.96 + 0.05))]); } S.khoi.ve(V); } else if (S.khoi.e.enabled) S.khoi.ve([]);
      if (Math.abs(cx - B) < 16) xoay('canhgio', 0, 0, -t * 34);
      for (const k of ['cua1']) if (pr[k]?.enabled) { xoay(`${k}/cT`, 0, 0, Math.sin(t * 3.1) * 12); xoay(`${k}/cP`, 0, 0, -Math.sin(t * 3.1 + 1) * 12); }
      // tia đèn
      for (const [o, key] of [[S.tiaTo, 'tia'], [S.tiaNho, 'tiaN']]) { const g = tk[key] || 0; o.k = (o.k || 0) + (g - (o.k || 0)) * Math.min(1, dt * 2.2); o.e.enabled = o.k > 0.02 && cx > 11; o.m.opacity = o.k * (o === S.tiaTo ? 0.26 : 0.44 + 0.20 * Math.sin(t * 5.2)); o.m.update(); }
      if (S.tiaTo.e.enabled) { S.tiaTo.e.setPosition(...world.pos('denbien')); S.tiaTo.e.setEulerAngles(0, t * 26, 2); }
      const hd = nut(world, 'haidang/den'); if (S.tiaNho.e.enabled && hd) { if (tk.xoayN) hd.rotateLocal(0, dt * 95, 0); const p = hd.getPosition(), f = hd.right; S.tiaNho.e.setPosition(p.x, p.y + 0.015, p.z); S.tiaNho.e.setEulerAngles(0, -Math.atan2(f.z, f.x) / D2R, 0); }
      // sao choáng quanh đầu, sao thưởng nhún
      if (pr.choang?.enabled) { const a = cast.actors.bin; pr.choang.setPosition(a.curX, FY + 0.98, a.curZ); pr.choang.setEulerAngles(0, t * 150, 0); }
      if (S.vong) { const a = S.vong.a += dt * 1.55, [vx, vz, r] = S.vong.c, bp = Math.abs(Math.sin(a * 3)); cast.setActorImmediate('bin', { x: vx + Math.cos(a) * r, z: vz - Math.sin(a) * r * 0.85, yaw: Math.atan2(-Math.sin(a), -Math.cos(a) * 0.85) / D2R, pose: 'idle', ignoreCollisions: true }); cast.actors.bin.holder.setLocalPosition(0, bp * 0.035, 0); }
      if (S.sao && e?.enabled) { const a = cast.actors.sao, v = S.v3 ||= new pc.Vec3(), o = S.sao; a.__xe = null; o.k = Math.min(1, o.k + dt * 0.9); e.getWorldTransform().transformPoint(v.set(GS[0], GS[1] + Math.sin(t * 2) * 0.03, GS[2]), v); const q = muot(o.k), y = yawCua(e) + o.rot; cast.setActorImmediate('sao', { x: o.p[0] + (v.x - o.p[0]) * q, y: o.p[1] + (v.y - o.p[1]) * q + Math.sin(Math.PI * q) * 0.55, z: o.p[2] + (v.z - o.p[2]) * q, yaw: a.curYaw + (((y - a.curYaw) % 360 + 540) % 360 - 180) * Math.min(1, dt * 5 + (dt < 0.002 ? 1 : 0)), pose: a.pose, ignoreCollisions: true }); }
      if (S.chay) calls.__buoc(world, cast, dt);
      doi = false;
    };
    world.onUpdate(0, 0.001);
  },
  dat(ctx, o) { S.tk ||= { cao: 0.55, toc: 0, mau: [1, 1, 1], tia: 0, tiaN: 0 }; Object.assign(S.tk, o); if (ctx.now) { S.toc = S.tk.toc; if (o.cao !== undefined) S.cao = o.cao; if (o.mau) S.mauNay = [...o.mau]; } },
  cho({ world, now }, x, ms = 3000, deu = true) { const e = world.props.thuyen, p = e.getPosition(); e.__anim = null; if (now || !ms) { S.di = null; e.setPosition(x, p.y, TZ); return; } S.di = { a: p.x, b: x, t: 0, ms, deu }; },
  // cá nhảy: 1..3, 0 là chờ
  ca({ now }, i) { S.nhay ||= []; if (!i) { S.nhay = []; return; } S.nhay[i - 1] = (S.t || 0) - (now ? i * 0.9 : 0); },
  macao(ctx, on = 1) { if (on) { T.gan(ctx, 'aophao', 'com', 'spine', [0, 0, 0], [0, 0, 0], 1); } else { const e = ctx.world.props.aophao; e.reparent(ctx.world.root); e.setLocalScale(1, 1, 1); e.setPosition(...ctx.world.pos('moctreo')); e.setEulerAngles(0, 20, 0); } },
  aorua(ctx, on = 1) { if (on) T.gan(ctx, 'aorua', 'ongrua', 'spine', [0, 0, 0], [0, 0, 0], 1); else ctx.world.props.aorua.enabled = false; },
  longmui({ run, world }) { run(['attach', 'longchim', 'thuyen', [0, 0.885, 1.90]], true); const a = new pc.Quat().setFromEulerAngles(0, -90, 0), b = new pc.Quat().setFromEulerAngles(0, 0, 66), e = world.props.longchim; e.setLocalRotation(a.mul(b)); const k = e.getLocalScale().x; e.setLocalScale(k * 1.25, k * 1.25, k * 1.25); },
  // nhảy lên thuyền từ cầu, đáp đúng ghế
  lenthuyen({ world, cast, now }, id, G, ms = 760) {
    const a = cast.actors[id], e = world.props.thuyen; if (!a || a.__xe?.ent === e) return; const m = e.getWorldTransform().clone().invert(), p = m.transformPoint(new pc.Vec3(a.curX, a.curY || 0, a.curZ)), y = yawCua(e), r = ((a.curYaw - y) % 360 + 540) % 360 - 180; lenXe(e, 'thuyen', a, now ? [...G] : [p.x, p.y, p.z, r]); if (now) return; const g = a.__xe, d = g.d, o = [...d];
    world.tween(ms, (k) => { if (a.__xe !== g) return; const s = muot(k); for (let i = 0; i < 4; i++) d[i] = o[i] + (G[i] - o[i]) * s; d[1] += Math.sin(Math.PI * k) * 0.24; });
  },
  ghe({ world, cast, now }, id, deg = 0, ms = 520) { if (id === 'sao') { if (S.sao) S.sao.rot = deg; return; } const a = cast.actors[id], g = a?.__xe; if (!g) return; g.d = [...g.d]; g.d[3] ||= 0; const d = g.d, d0 = d[3], me = g.xoay = {}; if (now) { d[3] = deg; return; } world.tween(ms, (k) => { if (a.__xe !== g || g.xoay !== me) return; d[3] = d0 + (deg - d0) * muot(k); }); },
  // xuống thuyền: chờ thuyền cập cầu đã (máy yếu thì thuyền tới muộn hơn lời), rồi nhảy lên cầu, chạy tiếp; sao: Sao Ước bay theo
  roi(ctx, id, to, face, roi2, sao) {
    const e = ctx.world.props.thuyen, di = () => { calls.__roi(ctx, id, to, face, roi2); if (sao) { calls.thaSao(ctx); ctx.run(['fly', 'sao', ...sao], ctx.now); } }; if (ctx.now) { e.__anim?.den?.(); di(); return; } if (!e.__anim?.den) { di(); return; }
    let xong = false; ctx.world.tween(9000, () => { if (xong || e.__anim?.den) return; xong = true; if (ctx.cast.actors[id].__xe) di(); });
  },
  __roi(ctx, id, to, face, roi2) { const a = ctx.cast.actors[id]; if (!a?.__xe) { if (roi2 && ctx.now) ctx.run(['walk', id, ...roi2], true); return; } T.xuong(ctx, id, to, face, roi2 ? [['walk', id, ...roi2]] : null); },
  saolen({ cast, now }, on = 1) { const a = cast.actors.sao; if (!on) { S.sao = null; return; } if (S.sao && !now) return; S.sao = { rot: S.sao?.rot ?? GS[3], k: now ? 1 : 0, p: [a.curX, a.curY, a.curZ] }; a.waypoints = []; },
  thaSao({ cast }) { S.sao = null; const a = cast.actors.sao; if (a?.__xe) { a.__xe = null; a.ignoreCollisions = false; } },
  // Bin đi vòng vòng; 0 là thôi
  vong({ cast, now }, on = 1, c = [X0 + 0.20, -0.42, 0.50]) { if (on) { S.chay = null; S.vong = { a: 1.0, c }; } else if (S.vong) { S.vong = null; const a = cast.actors.bin; a.holder.setLocalPosition(0, 0, 0); } },
  // Bin chạy lệnh. buoc: ['quay', độ đích] | ['tien', số ô] | ['cop'] | ['cho', ms] | ['lam', [lệnh…]]
  bin(ctx, buoc, tu = [X0, R0, 180]) {
    const { cast, run, now } = ctx, p = { x: tu[0], z: tu[1], yaw: tu[2] }; S.vong = null; if (now || !buoc.length) { for (const [k, v] of buoc) { if (k === 'quay') p.yaw = v; else if (k === 'tien') { p.x += Math.sin(p.yaw * D2R) * O * v; p.z += Math.cos(p.yaw * D2R) * O * v; } else if (k === 'lam') for (const c of v) run(c, true); } cast.setActorImmediate('bin', { ...p, pose: 'idle', ignoreCollisions: true }); cast.actors.bin.holder.setLocalPosition(0, 0, 0); S.chay = null; return; }
    S.chay = { L: buoc.flatMap(([k, v]) => (k === 'tien' ? Array.from({ length: v }, () => ['o', 1]) : [[k, v]])), i: 0, t: 0, p, a: { ...p }, run };
  },
  __buoc(world, cast, dt) {
    const c = S.chay, [k, v] = c.L[c.i] || []; if (!k) { S.chay = null; cast.actors.bin.holder.setLocalPosition(0, 0, 0); return; } const MS = { quay: 620, o: 700, cop: 620, cho: v || 300, lam: 1 }[k]; if (c.t === 0) { c.a = { ...c.p }; if (k === 'lam') for (const q of v) c.run(q); } c.t += dt * 1000; const u = kep(c.t / MS), a = c.a, p = c.p; let hop = 0;
    if (k === 'quay') { p.yaw = a.yaw + (((v - a.yaw) % 360 + 540) % 360 - 180) * muot(u); hop = Math.sin(Math.PI * u) * 0.03; } else if (k === 'o') { const s = muot(kep(u / 0.82)); p.x = a.x + Math.sin(a.yaw * D2R) * O * s; p.z = a.z + Math.cos(a.yaw * D2R) * O * s; hop = Math.sin(Math.PI * kep(u / 0.82)) * 0.085; } else if (k === 'cop') { const s = u < 0.42 ? (u / 0.42) ** 2 * 0.20 : 0.20 * (1 - muot((u - 0.42) / 0.58)); p.x = a.x + Math.sin(a.yaw * D2R) * s; p.z = a.z + Math.cos(a.yaw * D2R) * s; if (u > 0.42 && !c.va) { c.va = 1; for (const q of v) c.run(q); } }
    cast.setActorImmediate('bin', { x: p.x, z: p.z, yaw: p.yaw, pose: 'idle', ignoreCollisions: true }); cast.actors.bin.holder.setLocalPosition(0, hop, 0); if (k === 'cop') cast.actors.bin.holder.setLocalEulerAngles(u > 0.42 ? -14 * Math.sin(Math.PI * (u - 0.42) / 0.58) : 8 * u, p.yaw, 0);
    if (u >= 1) { if (k === 'quay') p.yaw = v; if (k === 'o') { p.x = a.x + Math.sin(a.yaw * D2R) * O; p.z = a.z + Math.cos(a.yaw * D2R) * O; } c.i++; c.t = 0; }
  },
  // đặt ba thẻ: 'lon' dán lộn xộn trên bảng, 'khay' xếp dưới khay, [tên, …] nằm vào ô 1, 2, 3 (thẻ còn lại ở khay)
  the({ run, now }, kieu, ms = 620) {
    const K = kieu === 'khay2' ? { thesao: 1, thetien: 2, there: 3 } : { there: 1, thesao: 2, thetien: 3 }; if (kieu === 'lon') { run(['put', 'thesao', [oThe(1)[0] + 0.05, oThe(1)[1] - 0.03, oThe(1)[2]], [0, 0, 24], ms], now); run(['put', 'there', [oThe(2)[0] - 0.06, oThe(2)[1] + 0.02, oThe(2)[2]], [0, 0, 168], ms], now); run(['put', 'thetien', [oThe(3)[0] - 0.02, oThe(3)[1] - 0.05, oThe(3)[2]], [0, 0, -72], ms], now); return; }
    const o = Array.isArray(kieu) ? kieu : []; for (const k of Object.keys(K)) { const i = o.indexOf(k); run(['put', k, i < 0 ? khay(K[k]) : oThe(i + 1), [i < 0 ? -6 : 0, 0, 0], ms], now); }
  },
  nhac({ run, now }, k) { if (now) return; run(['size', k, 1, 420, 1.28]); run(['emit', 'star', k, { n: 4 }]); },
  nhunC({ run, now }, id = 'com') { if (!now) run(['nhun', id, 0.08, 2, 760]); },
};
const LENH_SAI = [['cho', 350], ['lam', [['call', 'nhac', 'there']]], ['quay', 90], ['cho', 260], ['lam', [['call', 'nhac', 'thetien']]], ['tien', 1], ['cop', [['rung', 'thung', 620], ['emit', 'star', [X0 + 1.36, 0.66, R0 + 0.1], { n: 9 }], ['emit', 'dust', [X0 + 1.3, 0.2, R0 + 0.1], { n: 6 }], ['show', 'rangle'], ['hop', 'rangle', [X0 + 1.42, FY + 0.03, R0 + 0.52], 3, 900, [-84, 0, 20], 0.16], ['show', 'choang']]]];
const LENH_DUNG = [['cho', 450], ['lam', [['call', 'nhac', 'thetien']]], ['tien', 1], ['lam', [['emit', 'ring', [X0, FY + 0.05, R0 - O], { n: 1 }]]], ['tien', 1], ['cho', 260], ['lam', [['call', 'nhac', 'there']]], ['quay', 90], ['cho', 260], ['lam', [['call', 'nhac', 'thesao'], ['call', 'laysao']]]];
calls.laysao = (ctx) => { const { run, now } = ctx; if (now) { run(['hold', 'bin', 'saothuong'], true); return; } run(['put', 'saothuong', [X0 + 0.52, 0.66, -1.02], [0, 30, 0], 520, 0.30]); run(['delay', 540, ['hold', 'bin', 'saothuong']]); run(['delay', 560, ['emit', 'star', { at: 'saothuong', d: [0, 0.15, 0.05] }, { n: 10 }]]); };
const NGOI = [['call', 'lenthuyen', 'ongrua', GR], ['call', 'lenthuyen', 'com', GC], ['call', 'saolen', 1]], MAC = [['call', 'macao'], ['call', 'aorua'], ['call', 'longmui']];
const mat3 = (r, c, s = -70, ms = 520) => [['call', 'ghe', 'ongrua', r, ms], ['call', 'ghe', 'com', c, ms], ['call', 'ghe', 'sao', s, ms]];
const BUC = [B - 0.16, -2.42], DUOIBUC = [B - 0.16, -1.76];
const LONGBAN = (ms) => ['put', 'long2', [B + 2.44, 0.605, -1.0], [-88, 0, 70], ms, 0.3];
const TRE_THE = ['thetien', 'there', 'thesao'];
const o12 = (b) => [b ? ['show', 'o1'] : ['hide', 'o1'], b ? ['show', 'o2'] : ['hide', 'o2']];

export const CHAPTER_SCRIPT = {
  n: 9, id: 'com-ch09', v: 1, icon: '🤖', lesson: 'Máy làm đúng khi lệnh xếp đúng thứ tự. Mặt nhìn hướng Bắc, rẽ phải là hướng Đông. Sai thì sửa, làm từng bước một!',
  cast: ['ongrua', 'bin', 'besao'], calls,
  moods: { dusk: { sky: ['#4a7ccc', '#6090dc', '#7ea6e6', '#dcc6e2', '#ffcba6'], clear: [0.56, 0.66, 0.92] } },
  props: {
    thuyen: { first: true, at: [BEN, WL, TZ], rot: [0, 90, 0] }, aophao: { first: true, at: [-16.95, 0.55, -1.02], rot: [0, 12, 0] }, aorua: { first: true, at: [BEN, -3, 0] }, longchim: { first: true, at: [BEN, -3, 0] },
    ha1: { first: true, model: 'haiau', at: [-19, 4, -7] }, ha2: { model: 'haiau', at: [-17, 4, -7], scale: 0.85 }, ha3: { model: 'haiau', at: [-17, 4, -7], scale: 0.75 }, haiaudau: { zone: 'a', at: [-16.3 + 1.45, 0.68, -1.57], rot: [0, 20, 0], scale: 0.95 },
    phao1: { model: 'phaonoi', at: [-9.4, WL, -3.6] }, phao2: { model: 'phaonoi', at: [-2.0, WL, -4.9], scale: 0.9 }, phao3: { model: 'phaonoi', at: [C - 5, WL, -9.4] },
    ca1: { model: 'cachuon', at: [CA[0][0], WL, CA[0][1]], scale: 1.45 }, ca2: { model: 'cachuon', at: [CA[1][0], WL, CA[1][1]], scale: 1.3 }, ca3: { model: 'cachuon', at: [CA[2][0], WL, CA[2][1]], scale: 1.15 },
    banglenh: { zone: 'b', at: [BX, FY, BZ] }, thetien: { zone: 'b', at: khay(3), rot: [-6, 0, 0] }, there: { zone: 'b', at: khay(1), rot: [-6, 0, 0] }, thesao: { zone: 'b', at: khay(2), rot: [-6, 0, 0] }, nutchay: { zone: 'b', at: [B - 0.60, FY, -2.26] },
    thung: { zone: 'b', at: THUNG, rot: [0, -8, 0] }, rangle: { zone: 'b', at: [X0 + 1.36, 0.60, R0 + 0.12], rot: [0, 20, 0], hidden: true }, choang: { at: [X0, 1, R0], hidden: true }, saothuong: { zone: 'b', at: SAO_KE, rot: [0, 8, 0], hold: { socket: 'FRONT', offset: [0, 0.02, 0.24] } },
    o1: { at: [X0, FY + 0.006, R0 - O], hidden: true }, o2: { at: [X0, FY + 0.006, R0 - 2 * O], hidden: true }, muire: { at: [X0, FY + 0.045, R0 - 2 * O], hidden: true },
    rang1: { zone: 'b', at: [B + 1.95, 1.72, -2.86] }, rang2: { zone: 'b', at: [B + 2.49, 1.56, -2.86] }, rang3: { zone: 'b', at: [B + 1.60, 1.30, -2.86] }, canhgio: { at: 'truccoi' }, cua1: { model: 'cua', at: [B - 3.85, 0, 1.28], rot: [0, 25, 0] },
    long2: { zone: 'b', model: 'longchim', at: [B + 2.44, 0.605, -1.0], rot: [-88, 0, 70], scale: 1.25, hidden: true }, laban: { at: [B, -3, 0], hidden: true, scale: 1 }, haidang: { at: [C, -3, 0], hidden: true, scale: 1.3 },
    bando: { at: [0, -3, 0] },
  },
  dress: [],
  scenes: [
    // ═════ trang 1 · bến cảng
    { zone: 'a', light: 'morning', title: 'Bến Cảng',
      camera: khung(-16.50, 1.02, -0.6, 6.0, -8, 6), close: khung(-15.60, 0.6, 0, 3.2, 0, 6),
      startActors: { ongrua: { x: BEN, y: WL, z: TZ, yaw: 90, xe: 'thuyen', ghe: GR }, com: { x: -17.90, z: 0.42, yaw: 60 }, sao: { x: -18.50, y: 1.28, z: 0.1, yaw: 40 } },
      setup: [['call', 'dat', { cao: 0.5, toc: 0, mau: [1, 0.985, 0.95], tia: 0, tiaN: 0, haY: 2.7, haZ: -7.5 }], ['call', 'song'], ['call', 'aorua'], ['call', 'longmui'], ['call', 'thaSao'], ['call', 'ca', 0], ['call', 'vong', 0]],
      cham: [{ goc: 't1.c1', at: [BEN + 0.25, 0.95, 0.5], tu: 0, den: 4 }, { goc: 't1.c2', at: 'aophao', d: [0, 0.16, 0.05], tu: 1, den: 5 }, { goc: 't1.c3', at: 'ongrua', d: [0, 0.36, 0], tu: 2, den: 6 }],
      beats: [
        { goc: 't1.l1', do: [['walk', 'com', [-16.62, 0.02], [-15.40, 0.8], 1.1], tre(1300, im('com', [-15.00, 0.9], 'wave')), ['fly', 'sao', [-17.30, 1.24, -0.45], [-15, 1], 0.9], ['call', 'ghe', 'ongrua', -62]] },
        { goc: 't1.l2', focus: khung(-15.35, 0.42, 0.15, 2.5, 4, 6), do: [['walk', 'com', [-16.02, -0.42], [-15.20, 0.9], 1.3], noi('ongrua', null, 'wave'), ['call', 'ghe', 'ongrua', -86], tre(2200, noi('ongrua', null, 'pointAt')), ['fly', 'sao', [-16.66, 0.98, -0.95], [-15.20, 0.8], 1.2]] },
        { goc: 't1.l3', focus: khung(-15.98, 0.48, -0.05, 2.15, -6, 6), do: [['call', 'ghe', 'ongrua', -106], noi('com', [-15.50, 1.5], 'holdShow'), tre(1700, noi('com', [-14.20, 0.9], 'pointAt'))] },
        { goc: 't1.l4', focus: khung(-15.20, 0.40, 0.25, 2.1, 10, 6), do: [['call', 'ghe', 'ongrua', -84], noi('ongrua', null), tre(1400, noi('ongrua', null, 'holdShow')), im('com', [-15.00, 1.0])] },
        { goc: 't1.l5', focus: khung(-16.10, 0.52, -0.15, 1.85, 2, 6), do: [['call', 'ghe', 'ongrua', -110], noi('com', [-15.70, 2.0], 'cheer'), ['call', 'nhunC'], ['fly', 'sao', [-16.60, 0.92, -0.85], [-15.80, 1.0], 1.2], tre(1500, noi('com', [-15.00, 1.2], 'pointAt'))] },
        { goc: 't1.l6', focus: khung(-15.75, 0.44, 0.0, 2.55, 4, 7), do: [['call', 'ghe', 'ongrua', -98], noi('ongrua', null, 'pointAt'), ['walk', 'com', [-16.02, -0.42], [-15.95, 2.4], 1], ['fly', 'sao', [-16.50, 1.12, -1.35], [-16.20, 1.0], 1.4], tre(900, ['rung', 'aophao', 500])],
          interactive: { type: 'drag', hint: '🧡 Kéo áo phao mặc cho Cốm', focus: khung(-15.95, 0.42, -0.1, 2.75, 2, 7), items: [{ prop: 'aophao', to: { at: 'com', d: [0, -0.18, 0.02] }, rot: [0, 4, 0], rot0: [0, 12, 0], size: 104, goalSize: 96, snap: 58, do: [['call', 'macao'], ['emit', 'star', { at: 'com', d: [0, 0, 0.1] }, { n: 9 }], im('com', [-15.95, 2.4], 'cheer'), ['call', 'nhunC']] }], settleMs: 1100, doneText: '🦺 Áo phao mặc gọn rồi!' } },
        { goc: 't1.l7', focus: khung(-14.55, 0.44, 0.25, 3.1, -4, 7), do: [['call', 'macao'], ['walk', 'com', [BEN - 0.92, -0.40], [BEN - 0.5, 1.4], 1.5], tre(1700, ['call', 'lenthuyen', 'com', GC, 820]), tre(2600, im('com', null, 'cheer')), ['call', 'ghe', 'ongrua', -40], im('ongrua', null, 'clap'), ['call', 'saolen', 1]] },
      ] },
    // ═════ trang 2 · trên biển
    { zone: 'b', light: 'day', title: 'Trên Thuyền Cầu Vồng', travelMs: 5200,
      camera: khung(-4.75, 0.42, 0.0, 5.0, -12, 7), close: khung(-5.00, 0.5, 0.3, 3.0, 0, 6),
      startActors: { ongrua: { x: KHOI - 0.35, y: WL, z: TZ, yaw: 90, xe: 'thuyen', ghe: GR, duong: [[KHOI - 1.6, WL, TZ], [KHOI - 0.35, WL, TZ]] }, com: { x: KHOI, z: TZ, xe: 'thuyen', ghe: GC }, sao: { x: KHOI + 1.28, y: 0.4, z: TZ, xe: 'thuyen', ghe: GS } },
      leave: [tre(40, ['call', 'dat', { toc: 1, cao: 0.9 }])],
      setup: [['call', 'dat', { cao: 1, toc: 1, mau: [0.90, 0.955, 0.965], tia: 0, tiaN: 0, haY: 2.2, haZ: -6.5 }], ['call', 'song'], ...MAC, ['call', 'ca', 0], ['call', 'vong', 0]],
      cham: [{ goc: 't2.c1', at: 'longchim', d: [0, 0.16, 0], tu: 3, den: 3 }, { goc: 't2.c2', at: [-6.9, 0.0, -1.9], tu: 0, den: 1 }, { goc: 't2.c3', at: [-3.0, 0.30, -0.4], tu: 2, den: 3 }, { goc: 't2.c4', at: 'ongrua', d: [0, 0.36, 0], tu: 4, den: 6 }],
      beats: [
        { goc: 't2.l1', do: [['call', 'cho', KHOI, 4200], ...NGOI, ...mat3(-30, -40, -62), im('com', null), tre(1400, im('com', null, 'cheer')), im('ongrua', null)] },
        { goc: 't2.l2', focus: khung(-5.18, 0.26, 0.5, 2.25, 4, 7), do: [['call', 'cho', KHOI, 0], ...NGOI, ['call', 'dat', { cao: 1.45 }], ...mat3(-60, -82), noi('com', null, 'cheer'), tre(2000, noi('com', null, 'holdShow'))] },
        { goc: 't2.l3', focus: khung(-4.05, 0.34, 0.1, 3.5, -8, 7), do: [['call', 'cho', KHOI, 0], ...NGOI, ['call', 'dat', { cao: 1.1 }], ...mat3(-30, -30, -70), noi('sao', null, 'cheer'), tre(1400, noi('sao', null, 'pointAt')), im('com', null, 'pointAt')],
          interactive: { type: 'tap', hint: '🐟 Chạm gọi cá chuồn nhảy', focus: khung(-3.25, 0.34, 0.05, 3.7, -4, 8), settleMs: 1900, doneText: '🌊 Cá chuồn bay qua sóng kìa!', targets: CA.map(([x, z], i) => ({ at: [x, WL + 0.16, z], size: 84, do: [['call', 'ca', i + 1], im('com', null, i === 2 ? 'cheer' : 'gasp')] })) } },
        { goc: 't2.l4', focus: khung(-4.75, 0.38, 0.5, 2.9, -20, 7), do: [['call', 'cho', KHOI, 0], ...NGOI, ['call', 'dat', { cao: 0.9 }], ...mat3(-20, -62, -70), tre(1200, im('ongrua', null, 'clap')), tre(500, ['emit', 'sparkle', 'longchim', { n: 8 }]), ['glow', 'longchim', 0.25, 700, 0, '#ffe2a0'], im('com', null)] },
        { goc: 't2.l5', focus: khung(-6.02, 0.34, 0.55, 1.75, 6, 6), do: [['call', 'cho', KHOI, 0], ...NGOI, ['glow', 'longchim', 0, 300, 0.25, '#ffe2a0'], ...mat3(-68, -130, -60), noi('ongrua', null, 'holdShow'), tre(1900, noi('ongrua', null, 'wave'))] },
        { goc: 't2.l6', focus: khung(-5.42, 0.30, 0.5, 1.95, -4, 7), do: [['call', 'cho', KHOI, 0], ...NGOI, ...mat3(-36, -122, -60), noi('com', null, 'holdShow'), im('ongrua', null)] },
        { goc: 't2.l7', focus: khung(-4.45, 0.44, 0.5, 2.0, 6, 5), do: [['call', 'cho', KHOI, 0], ...NGOI, ...mat3(-36, -40, -88), noi('sao', null, 'wave'), tre(1000, noi('sao', null, 'cheer')), ['emit', 'star', { at: 'sao', d: [0, 0.1, 0.1] }, { n: 8 }], im('com', null, 'gasp')] },
        { goc: 't2.l8', focus: khung(-1.0, 0.42, -0.2, 5.8, -48, 7), do: [...NGOI, ['call', 'cho', TOI, 5200], ...mat3(-16, -8, -12), im('ongrua', null), tre(700, im('com', null, 'pointAt')), tre(1500, im('sao', null, 'cheer'))] },
      ] },
    // ═════ trang 3 · Xưởng Tí Hon
    { zone: 'b', light: 'morning', title: 'Xưởng Tí Hon', travelMs: 4600,
      camera: khung(B - 0.25, 1.62, -1.0, 7.1, -6, 5), close: khung(7.4, 0.7, -0.8, 3.6, 0, 9),
      startActors: { ongrua: { x: DAO, y: WL, z: TZ, yaw: 90, xe: 'thuyen', ghe: GR, duong: [[TOI + 1, WL, TZ], [DAO - 1, WL, TZ], [DAO, WL, TZ]] }, com: { x: DAO, z: TZ, xe: 'thuyen', ghe: GC }, sao: { x: DAO + 1.28, y: 0.6, z: TZ, xe: 'thuyen', ghe: GS }, bin: { x: X0 + 0.5, z: -0.4, yaw: 90 }, besao: { x: B + 1.30, z: -0.42, yaw: -40 } },
      setup: [['call', 'dat', { cao: 0.5, toc: 0, mau: [0.97, 1, 0.99], tia: 0, tiaN: 0, haY: 3.4, haZ: -8 }], ['call', 'song'], ...MAC, ['call', 'saolen', 1], ['call', 'vong', 1], ['call', 'the', 'lon', 0], ['hide', 'choang'], ['hide', 'rangle'], ...o12(0), ['hide', 'muire'], ['reset', 'saothuong']],
      cham: [{ goc: 't3.c1', at: 'bin', d: [0, 0.42, 0], tu: 1, den: 5 }, { goc: 't3.c2', at: 'saothuong', d: [0.1, 0.34, 0], tu: 1, den: 7 }, { goc: 't3.c3', at: 'bin', d: [0.42, 0.16, 0], tu: 7, den: 9 }, { goc: 't3.c4', at: [X0 - O, 0.1, 0.42], tu: 5, den: 7 }],
      beats: [
        { goc: 't3.l1', do: [['call', 'vong', 1], ['call', 'roi', 'com', [DAO + 0.45, -0.55], [DAO + 3, 0.3], [[B - 2.55, 0.40], [B - 0.6, -0.3], 2.0], [[B - 2.25, 1.55, -0.45], [B - 0.6, 0.6], 2.2]], im('besao', [X0, 0.6]), tre(1500, im('besao', [X0, 0.4], 'pointAt')), im('ongrua', null, 'wave'), tre(2600, ['call', 'macao', 0])] },
        { goc: 't3.l2', focus: khung(7.62, 0.52, -0.5, 2.5, 4, 10), do: [['call', 'thaSao'], ['call', 'macao', 0], ['call', 'vong', 0], ['walk', 'bin', [X0 + 0.08, -0.30], [X0 + 0.15, 2.4], 1.4], tre(350, noi('bin', [X0 + 0.15, 2.4], 'holdShow')), tre(1600, noi('bin', [X0 + 0.9, 0.3], 'pointAt')), im('besao', [X0 + 0.3, 0.6]), ['fly', 'sao', [B - 1.75, 1.40, -1.0], [X0, 0.4], 1.6]] },
        { goc: 't3.l3', focus: khung(B - 1.22, 0.84, -1.9, 3.45, -18, 7), do: [['walk', 'besao', DUOIBUC, [B - 0.16, -3], 2.2], tre(1150, ['call', 'nhay', 'besao', BUC, [B - 0.5, 0.2], 520, 0.22]), ['walk', 'com', [B - 2.78, -1.30], [B - 1.4, -1.6], 1.6], tre(1750, noi('besao', [B - 0.5, 0.2], 'pointAt')), tre(2500, noi('besao', [B - 0.35, 0.3], 'holdShow')), tre(700, ['rung', 'thesao', 700]), tre(1000, ['rung', 'there', 700]), tre(1300, ['rung', 'thetien', 700]), ['walk', 'bin', [X0 + 0.30, -0.36], [B - 1.4, -2.0], 1.2]] },
        { goc: 't3.l4', focus: khung(B - 0.78, 0.60, -0.3, 2.15, 6, 8), do: [['walk', 'bin', [B - 0.78, -0.22], [B - 0.72, 2.4], 1.3], ['show', 'long2'], ['put', 'long2', [B - 1.50, 1.42, 0.10], [0, 0, 40], 0, 0], ['put', 'long2', [B - 0.72, 0.44, 0.16], [0, 0, 30], 1500, -0.10], tre(300, noi('bin', [B - 0.72, 2.4], 'gasp')), tre(1540, ['hold', 'bin', 'long2', { offset: [0, 0.0, 0.24], euler: [0, 0, 30] }]), tre(1560, noi('bin', [B - 0.70, 2.4], 'holdShow')), tre(1700, ['emit', 'sparkle', 'long2', { n: 7 }])] },
        { goc: 't3.l5', focus: khung(B - 2.10, 0.62, -0.7, 2.3, 8, 7), do: [['drop', 'bin'], LONGBAN(700), ['walk', 'com', [B - 2.30, -0.72], [B - 1.9, 1.6], 1.5], noi('com', [B - 1.9, 1.5], 'gasp'), tre(1500, noi('com', [B - 1.6, 1.2], 'cheer')), tre(520, ['walk', 'bin', [B - 1.10, -0.52], [B - 1.9, 0.4], 1.2])] },
        { goc: 't3.l6', focus: khung(B - 1.15, 0.82, -1.9, 3.1, 2, 6), do: [['walk', 'com', [B - 2.78, -1.30], [B - 1.6, -0.9], 1.5], ['drop', 'bin'], LONGBAN(0), ['walk', 'bin', [B + 0.88, -0.38], [B - 0.4, -2.0], 1.6], noi('besao', [B - 0.6, 0.6], 'pointAt'), tre(600, ['call', 'the', 'khay', 760]), tre(1900, noi('besao', [B - 0.3, 0.6], 'cheer'))] },
        { goc: 't3.l7', focus: khung(B - 1.30, 0.80, -2.0, 3.1, 0, 6), do: [['call', 'the', 'khay', 0], im('com', [B - 1.6, -0.6], 'pointAt'), im('besao', [B - 0.8, -0.6], 'pointAt'), ['walk', 'bin', oBin, [X0, -3], 1.6]],
          interactive: { type: 'drag', hint: '👆 Rẽ phải vào ô 1, tiến vào ô 2', focus: khung(B - 1.50, 0.80, -2.3, 2.75, 0, 4), items: [{ prop: 'there', to: oThe(1), rot: [0, 0, 0], size: 88, snap: 34, do: [['emit', 'star', oThe(1), { n: 5 }]] }, { prop: 'thetien', to: oThe(2), rot: [0, 0, 0], size: 88, snap: 34, do: [['emit', 'star', oThe(2), { n: 5 }]] }], doneText: '🤔 Xem Bin chạy thử nhé!' } },
        { goc: 't3.l8', focus: khung(7.55, 0.46, -0.45, 3.9, -18, 22), do: [['call', 'the', ['there', 'thetien'], 0], ['walk', 'com', [B - 2.70, -1.10], [X0, 0.2], 1.6], im('besao', [X0, 0.4]), ['call', 'bin', LENH_SAI], tre(4300, im('com', [X0 + 0.8, 0.4], 'gasp')), tre(4300, im('besao', [X0 + 0.8, 0.4], 'gasp'))] },
        { goc: 't3.l9', focus: khung(X0 + 0.62, 0.62, 0.1, 2.0, -6, 9), do: [['call', 'bin', [], [X0 + O, R0 - 0.02, 90]], ['show', 'choang'], ['show', 'rangle'], ['put', 'rangle', [X0 + 1.42, FY + 0.03, R0 + 0.52], [-84, 0, 20], 0, 0], tre(150, noi('bin', [X0 + 0.55, 3], 'holdShow')), tre(400, ['call', 'lac', 'bin', { deg: 6, hz: 1.1, ms: 3000 }])] },
        { goc: 't3.l10', focus: khung(X0 + 0.0, 0.50, 0.0, 2.35, 4, 9), do: [['hide', 'choang'], ['walk', 'com', [X0 - 0.10, -0.12], [X0 + 0.1, 2.6], 2.0], noi('com', [X0 + 0.1, 2.6], 'cheer'), tre(900, ['call', 'nhunC']), ['call', 'nhay', 'besao', DUOIBUC, [X0, 0], 420, 0.2, [['walk', 'besao', [X0 + 0.02, -1.10], [X0 + 0.2, 2], 2]]], im('bin', [X0 + 0.2, 2.0], 'clap'), ['fly', 'sao', [X0 - 0.85, 1.05, -0.45], [X0, 1.4], 1.8]] },
      ] },
    // ═════ trang 4 · bảng lệnh
    { zone: 'b', light: 'day', title: 'Bảng lệnh của Bin', travelMs: 2300,
      camera: khung(7.55, 0.86, -0.9, 5.0, -24, 17), close: khung(7.4, 0.7, -1.2, 3.4, 0, 9),
      startActors: { ongrua: { x: DAO, y: WL, z: TZ, yaw: 90, xe: 'thuyen', ghe: GR }, com: { x: B - 2.05, z: -0.78, yaw: 50 }, sao: { x: B - 2.5, y: 1.35, z: -1.3, yaw: 30 }, bin: { x: oBin[0], z: oBin[1], yaw: 180 }, besao: { x: B - 0.16, z: -2.42, yaw: -10 } },
      setup: [['call', 'thaSao'], ['call', 'dat', { cao: 0.5, toc: 0, mau: [0.96, 1, 1], tia: 0, tiaN: 0, haY: 3.4, haZ: -8 }], ['call', 'song'], ['call', 'cho', DAO, 0], ['call', 'aorua'], ['call', 'longmui'], ['call', 'macao', 0], ['call', 'vong', 0], ['call', 'the', 'khay2', 500], ['hide', 'choang'], ['show', 'rangle'], ['put', 'rangle', [B + 1.50, FY + 0.03, 0.72], [-84, 0, 20], 0, 0], ['show', 'long2'], ...o12(0), ['hide', 'muire'], ['reset', 'saothuong']],
      cham: [{ goc: 't4.c1', at: [B + 1.95, 1.35, -1.0], tu: 3, den: 5 }, { goc: 't4.c2', at: [X0 + 0.1, 0.25, R0 - O], tu: 2, den: 3 }, { goc: 't4.c3', at: 'there', d: [0, 0.28, 0], tu: 3, den: 7 }, { goc: 't4.c4', at: 'thesao', d: [0, 0.28, 0], tu: 4, den: 7 }],
      beats: [
        { goc: 't4.l1', do: [['walk', 'bin', oBin, [X0, -3], 1.6], noi('besao', [X0 + 0.2, 0.9], 'pointAt'), tre(1900, noi('besao', [B + 0.2, 1.5], 'holdShow')), im('com', [X0, 0.2])] },
        { goc: 't4.l2', focus: khung(7.20, 0.44, -0.75, 3.8, -24, 23), do: [noi('com', [X0 + 0.9, -0.6], 'pointAt'), tre(500, ['show', 'o1']), tre(500, ['size', 'o1', 1, 420, 0.1]), tre(1200, ['show', 'o2']), tre(1200, ['size', 'o2', 1, 420, 0.1]), tre(1900, ['emit', 'star', { at: 'saothuong', d: [0, 0.2, 0.05] }, { n: 8 }]), tre(1900, ['rung', 'saothuong', 700]), im('besao', [X0 + 0.9, 0.4], 'pointAt')] },
        { goc: 't4.l3', focus: khung(6.95, 0.46, -0.75, 3.4, -24, 22), do: [...o12(1), noi('com', [X0 - 0.4, 1.8], 'holdShow'), ['put', 'thetien', { at: [B - 1.86, 0.44, -0.48] }, [-8, 18, 0], 700, 0.25], tre(1300, ['glow', 'o1', 0.35, 300, 0, '#ffd27a']), tre(1900, ['glow', 'o2', 0.35, 300, 0, '#ffd27a']), tre(700, ['call', 'nhac', 'thetien'])] },
        { goc: 't4.l4', focus: khung(6.95, 0.46, -0.75, 3.3, -24, 22), do: [...o12(1), ['glow', 'o1', 0, 200], ['glow', 'o2', 0, 200], ['call', 'the', 'khay2', 420], ['show', 'laban'], ['hold', 'com', 'laban', { offset: [0, 0.02, 0.22], euler: [38, 0, 0] }], noi('com', [X0 - 0.2, 1.8], 'holdShow'), tre(500, ['show', 'muire']), tre(500, ['size', 'muire', 1, 460, 0.1]), tre(900, ['emit', 'star', [X0 + 0.25, 0.25, R0 - 2 * O], { n: 6 }])] },
        { goc: 't4.l5', focus: khung(B - 1.15, 0.82, -2.0, 3.1, 2, 6), do: [['drop', 'com'], ['hide', 'laban'], ...o12(1), ['show', 'muire'], ['call', 'the', 'khay2', 0], ['walk', 'com', [B - 2.78, -1.30], [B - 1.6, -0.9], 1.5], noi('besao', [B - 0.7, 0.4], 'cheer'), tre(1200, noi('besao', [B - 1.2, -0.6], 'pointAt'))],
          interactive: { type: 'drag', hint: '👆 Tiến 2, rẽ phải, nhặt sao', focus: khung(B - 1.50, 0.80, -2.3, 2.75, 0, 4), items: TRE_THE.map((k, i) => ({ prop: k, to: oThe(i + 1), rot: [0, 0, 0], size: 88, snap: 34, do: [['emit', 'star', oThe(i + 1), { n: 5 }]] })), doneText: '✅ Đúng thứ tự rồi!' } },
        { goc: 't4.l6', focus: khung(7.05, 0.66, -0.95, 4.6, -24, 22), do: [['call', 'the', TRE_THE, 0], ...o12(1), ['show', 'muire'], ['call', 'bin', []], ['walk', 'com', [B - 2.45, -0.95], [X0, -0.6], 1.5], ['fly', 'sao', [B - 2.92, 1.02, -0.62], [X0, -0.4], 1.5], im('besao', [X0, -0.4])],
          interactive: { type: 'tap', hint: '🔴 Bấm nút cho Bin chạy', targets: [{ at: { at: 'nutchay', d: [0, 0.54, 0.05] }, size: 92, do: [['move', 'nutchay/nut', [0, -0.035, 0], 140], ['delay', 260, ['move', 'nutchay/nut', [0, 0, 0], 200, [0, -0.035, 0]]], ['emit', 'star', { at: 'nutchay', d: [0, 0.6, 0] }, { n: 6 }], ['call', 'bin', LENH_DUNG]] }], settleMs: 6400, onDone: [im('com', [X0, -0.6], 'cheer'), im('besao', [X0, -0.5], 'cheer')], doneText: '⭐ Bin lấy được sao rồi!' } },
        { goc: 't4.l7', focus: khung(X0 - 0.02, 0.62, -0.95, 2.05, -4, 8), do: [...o12(0), ['hide', 'muire'], ['call', 'bin', [], [X0, R0 - 2 * O, 90]], ['hold', 'bin', 'saothuong'], tre(120, noi('bin', [X0 + 0.1, 2.5], 'holdShow')), tre(900, ['nhun', 'bin', 0.10, 3, 1300]), ['emit', 'confetti', [X0, 1.5, -0.9], { ms: 1500, rate: 12, area: [0.5, 0.1, 0.2] }], im('besao', [X0 + 0.2, 0.3], 'clap')] },
        { goc: 't4.l8', focus: khung(7.0, 0.68, -0.9, 2.9, -4, 8), do: [...o12(0), ['hide', 'muire'], ['put', 'thung', [B + 1.80, FY, -0.36], [0, -8, 0], 0, 0], ['hide', 'rangle'], ['walk', 'com', [X0 - 0.72, -0.72], [X0 - 0.3, 2.2], 1.8], noi('com', [X0 - 0.3, 2.2], 'cheer'), ['call', 'nhunC'], ['call', 'nhay', 'besao', DUOIBUC, [X0, 0], 420, 0.2, [['walk', 'besao', [X0 - 0.10, -0.02], [X0, 2.4], 2]]], im('bin', [X0 - 0.1, 2.2], 'holdShow'), ['fly', 'sao', [X0 - 0.30, 1.42, -1.1], [X0 - 0.2, 1.4], 1.6], tre(500, ['call', 'roi', 'ongrua', [DAO + 0.5, -0.55], [DAO + 3, 0.3], [[B - 3.45, 0.35], [B, 0.4], 0.8]])] },
      ] },
    // ═════ trang 5 · Mũi Hải Đăng
    { zone: 'c', light: 'dusk', title: 'Mũi Hải Đăng', travelMs: 5600,
      camera: khung(C + 0.35, 1.19, -0.9, 6.5, 0, 3), close: khung(C + 0.1, 0.66, -0.4, 3.0, 0, 6),
      startActors: { ongrua: { x: C - 1.35, z: -0.72, yaw: 25 }, com: { x: C - 0.55, z: -0.18, yaw: 15 }, sao: { x: C - 0.95, y: 1.42, z: -1.05, yaw: 15 }, bin: { x: C + 0.78, z: -0.30, yaw: -20 }, besao: { x: C + 1.45, z: -0.75, yaw: -25 } },
      leave: [['drop', 'bin'], ['hide', 'saothuong'], ['call', 'aorua', 0]],
      setup: [['call', 'thaSao'], ['call', 'dat', { cao: 0.6, toc: 0, mau: [0.90, 0.80, 0.93], tia: 1, tiaN: 0, xoayN: 0, haY: 3.0, haZ: -7 }], ['call', 'song'], ['call', 'aorua', 0], ['call', 'longmui'], ['call', 'macao', 0], ['call', 'vong', 0], ['hide', 'saothuong'], ['hide', 'haidang']],
      cham: [{ goc: 't5.c1', at: 'haidang', d: [0.26, 0.36, 0], tu: 2, den: 3 }, { goc: 't5.c2', at: 'ongrua', d: [0, 0.38, 0], tu: 1, den: 5 }, { goc: 't5.c3', at: 'bin', d: [0, 0.42, 0], tu: 1, den: 4 }],
      beats: [
        { goc: 't5.l1', do: [im('com', [C + 1.2, -1.6], 'pointAt'), im('bin', [C + 1.5, -1.8]), im('besao', [C + 1.2, -1.6], 'cheer'), im('ongrua', [C + 0.5, 0.6])] },
        { goc: 't5.l2', focus: khung(C + 0.22, 0.58, -0.1, 2.25, 2, 7), do: [['show', 'haidang'], ['hold', 'bin', 'haidang'], ['walk', 'bin', [C + 0.55, 0.05], [C - 0.1, 0.9], 1.4], tre(500, noi('bin', [C - 0.05, 1.0], 'holdShow')), ['walk', 'com', [C - 0.30, 0.10], [C + 0.3, 0.7], 1.2], tre(900, im('com', [C + 0.35, 0.8], 'gasp')), im('ongrua', [C + 0.3, 0.7])] },
        { goc: 't5.l3', focus: khung(C + 0.12, 0.66, -0.35, 2.5, 0, 7), do: [['drop', 'bin'], ['show', 'haidang'], ['put', 'haidang', DEN, [0, 0, 0], 700, 0.15], tre(760, ['walk', 'com', [C - 0.62, -0.38], [C + 0.1, 0.5], 1.4]), tre(760, ['walk', 'bin', [C + 0.82, -0.40], [C + 0.1, 0.5], 1.4]), ['call', 'dat', { tiaN: 0.35, xoayN: 0 }], ['glow', 'haidang/den', 0.3, 600, 0, '#ffe08a']],
          interactive: { type: 'quay', hint: '🔄 Xoay đèn hai vòng nhé', prop: 'haidang/den', at: { at: 'haidang', d: [0, 0.30, 0] }, truc: 'y', vong: 2, size: 168, focus: khung(C + 0.12, 0.72, -0.5, 2.15, 0, 8), eachVong: [[['call', 'dat', { tiaN: 0.7 }], ['emit', 'star', { at: 'haidang', d: [0, 0.35, 0] }, { n: 6 }]], [['emit', 'star', { at: 'haidang', d: [0, 0.35, 0] }, { n: 8 }]]], onDone: [['call', 'dat', { tiaN: 1, xoayN: 1 }], ['glow', 'haidang/den', 0.7, 500, 0.3, '#ffe08a'], im('com', [C + 0.1, 1], 'cheer'), im('bin', [C + 0.1, 1], 'clap')], doneText: '💡 Đèn nháy, đèn xoay tròn!' } },
        { goc: 't5.l4', focus: khung(C - 0.05, 0.60, -0.15, 2.1, 4, 6), do: [['call', 'dat', { tiaN: 0.8, xoayN: 1 }], ['glow', 'haidang/den', 0.7, 0, 0.7, '#ffe08a'], ['walk', 'com', [C - 0.28, 0.08], [C + 0.15, 2.0], 1.3], ['hold', 'com', 'haidang'], noi('com', [C + 0.15, 2.0], 'holdShow'), ['walk', 'bin', [C + 0.52, 0.02], [C + 0.1, 1.2], 1.3], im('bin', [C, 1.2], 'clap')] },
        { goc: 't5.l5', focus: khung(C + 1.02, 0.34, 0.0, 1.75, -26, 8), do: [['drop', 'com'], ['put', 'haidang', DEN, [0, 0, 0], 500, 0.1], ['walk', 'besao', [C + 1.12, 0.16], [C + 0.95, 2.4], 1.6], noi('besao', [C + 0.95, 2.4], 'holdShow'), tre(2000, noi('besao', [C + 1.0, 2.4], 'cheer')), ['walk', 'bin', [C + 0.74, -0.46], [C + 1.1, 1.0], 1.4], tre(700, ['walk', 'com', [C - 0.55, -0.15], [C + 0.6, 0.8], 1.3])] },
        { goc: 't5.l6', focus: khung(C - 1.12, 0.58, -0.35, 2.05, 8, 5), do: [['walk', 'ongrua', [C - 1.28, -0.38], [C - 0.9, 1.8], 0.8], noi('ongrua', [C - 0.9, 1.8], 'holdShow'), tre(2200, noi('ongrua', [C - 1.0, 1.8], 'cheer')), im('com', [C - 1.1, 0.5]), ['walk', 'besao', [C + 1.45, -0.55], [C - 0.5, 0.8], 1.4]] },
        { goc: 't5.l7', focus: khung(C - 0.10, 0.53, 0.0, 1.95, 2, 4), do: [['call', 'dat', { tiaN: 0.6, xoayN: 1 }], ['walk', 'com', [C - 0.22, 0.02], [C - 0.10, 3], 1.0], ['call', 'bando', 9], tre(1300, ['call', 've', 9]), ['walk', 'bin', [C + 0.72, -0.28], [C - 0.1, 0.9], 1.3], ['fly', 'sao', [C - 0.92, 0.98, -0.55], [C - 0.2, 1.4], 1.4]] },
        { goc: 't5.l8', focus: khung(C - 0.05, 0.54, 0.0, 1.95, 0, 5), do: [['call', 'bando', 9, 'com', { moi: 1 }], noi('com', [C - 0.15, 3], 'holdShow'), im('bin', [C + 0.3, 1.8], 'clap'), ['fly', 'sao', [C - 0.92, 0.98, -0.55], [C - 0.2, 1.8], 1.4]] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: khung(C + 0.1, 0.84, -0.4, 3.4, 0, 4), do: [['call', 'bando', 9, 'com', { moi: 1 }], im('bin', [C + 0.5, 3]), im('besao', [C + 1, 3]), im('ongrua', [C - 0.9, 3])], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: khung(C + 0.0, 0.56, 0.0, 2.05, 0, 5), do: [['call', 'bando', 9, 'com', { moi: 1 }], im('bin', [C + 0.4, 3], 'cheer'), ['fly', 'sao', [C - 0.92, 0.98, -0.55], [C - 0.3, 2.0], 1.4], tre(700, noi('sao', [C - 0.3, 2.4], 'cheer'))] },
      ] },
  ],
};
