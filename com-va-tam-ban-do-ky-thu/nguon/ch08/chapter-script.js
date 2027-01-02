// Chương 8 · Đường hầm dưới biển.  a: bờ biển cao 3,2 m, tháp vỏ ốc, trạm của Đậu, miệng hầm hình sóng (x -15) · b: hầm kính dưới đáy (x 0) · c: cuối hầm gần mặt nước (x 9) và Vòm Ngắm (x 14)
// Sàn hầm dốc xuống rồi dốc lên: công thức ở src/hinh.py, chép lại ở đây (sửa một nơi thì sửa cả hai)
// Trò: chạm ba lô tìm đèn sao (tap) · kéo cho đèn sáng dần (slider) · rọi đèn tìm ba bạn biển (denpin) · đếm bảy con cá (tap) · chạm nắp mang (tap) · đưa rùa lên mặt nước (slider) · vuốt gọi đàn cá tới vòm (swipe)
const A = -15, HB = 3.2, MN = 3.05, HC = 0.70, Z = -0.35, D2R = Math.PI / 180;
const doc = (x, a, b, r = 0.2) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t < r ? t * t / (2 * r * (1 - r)) : t > 1 - r ? 1 - (1 - t) ** 2 / (2 * r * (1 - r)) : (t - r / 2) / (1 - r); };
const H = (x) => HB * (1 - doc(x, -10.4, -1.6)) + HC * doc(x, 4.6, 8.2), san = (x) => H(x) + 0.05;
const duong = (x0, x1, d = 0.6) => { const n = Math.max(1, Math.round(Math.abs(x1 - x0) / d)); return Array.from({ length: n + 1 }, (_, i) => { const x = x0 + (x1 - x0) * i / n; return [x, san(x), Z]; }); };
const khung = (x, y, z, dist, yaw = 0, pitch = 6) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40 });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face], sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const day = (n, f) => Array.from({ length: n }, (_, i) => f(i + 1));
const xeo = (x) => [['put', 'xedau', [x, san(x), Z], [0, 90, 0], 0, 0]], chay = (x0, x1, ms, d = 0.4) => ['call', 'xe', 'xedau', duong(x0, x1, d), ms, { deu: true }];
const XA = -13.15, XE_A = [XA, HB, Z];      // xe đứng trước bảng tin
// bảy con cá: chỗ dừng cho bé đếm (chép từ src/hinh.py), chỗ bơi chơi khi đếm xong
const CA = [[0.55, 1.30, -2.55], [1.30, 1.74, -2.85], [1.95, 1.26, -2.50], [2.68, 1.80, -2.80], [3.22, 1.30, -2.50], [3.92, 1.74, -2.80], [4.50, 1.28, -2.55]];
const caDung = (ms = 0) => CA.map((p, i) => ['put', `ca${i + 1}`, p, [0, 0, 0], ms, 0]), caXa = (ms = 0) => CA.map(([x, y, z], i) => ['put', `ca${i + 1}`, [x - 0.9 + (i % 2) * 0.5, y + 0.34, z - 1.35], [0, 14, 0], ms, 0.1]);
const soHien = (n, ms = 0) => day(7, (i) => (i <= n ? [['show', `so/n${i}`]] : [['hide', `so/n${i}`]])).flat();
const CT = [3.22, 1.16, -2.16], catTo = (ms = 0) => ['put', 'catto', CT, [0, -16, 0], ms, 0.1];
// rùa: bơi ngang, lên cao, ló lên mặt nước, lặn xuống
const R1 = [[5.7, 1.86, -3.2], [6.7, 1.78, -2.85], [8.0, 1.80, -2.70], [9.2, 1.86, -2.75]], R2 = [[9.5, 1.90, -2.85], [9.95, 2.10, -3.05], [9.9, 2.24, -3.3]], R3 = [[9.9, 2.24, -3.3], [9.3, 2.42, -3.55], [8.5, 2.66, -3.5], [8.05, 2.90, -3.2]], R4 = [[8.05, 2.96, -3.15], [8.5, 2.60, -2.9], [8.75, 2.15, -2.65], [8.62, 1.98, -2.35]], R5 = [[8.62, 1.98, -2.35], [7.8, 2.05, -2.6], [6.2, 2.25, -3.3], [4.0, 2.4, -4.4]];
const rua = (P, ms, o = {}) => ['call', 'xe', 'rua', P, ms, { deu: true, ...o }];
// Vòm Ngắm
const VX = 14.0, V = HC + 0.04, XV = 11.95;

const S = {}, kepk = (v) => Math.max(0, Math.min(1, v));
const mau = (o) => { const m = new pc.StandardMaterial(); m.useLighting = false; m.useFog = false; m.useTonemap = false; m.diffuse = new pc.Color(0, 0, 0); m.emissive = new pc.Color(1, 1, 1); m.blendType = pc.BLEND_NORMAL; m.depthWrite = false; m.cull = pc.CULLFACE_NONE; Object.assign(m, o); m.__unlit = true; m.update(); return m; };
const giay = (w, h, ve, lap = false) => { const c = document.createElement('canvas'); c.width = w; c.height = h; ve(c.getContext('2d'), w, h); const t = new pc.Texture(pc.Application.getApplication().graphicsDevice, { width: w, height: h, format: pc.PIXELFORMAT_RGBA8, mipmaps: lap }); t.addressU = t.addressV = lap ? pc.ADDRESS_REPEAT : pc.ADDRESS_CLAMP_TO_EDGE; t.setSource(c); return t; };
const vat = (world, ten, mesh, mat, order) => { const mi = new pc.MeshInstance(mesh, mat), e = new pc.Entity(ten); mi.cull = false; if (order) mi.drawOrder = order; e.addComponent('render', { meshInstances: [mi], castShadows: false, receiveShadows: false }); world.root.addChild(e); return e; };
const vuong = () => { if (S.vg) return S.vg; const g = S.vg = new pc.Mesh(pc.Application.getApplication().graphicsDevice); g.setPositions([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0]); g.setNormals([0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1]); g.setUvs(0, [0, 0, 1, 0, 1, 1, 0, 1]); g.setIndices([0, 1, 2, 0, 2, 3]); g.update(); return g; };
// một đám chấm vẽ chung một lần: bong bóng, hạt khí
function dam(world, ten, N, tex, op = 1) {
  const g = new pc.Mesh(pc.Application.getApplication().graphicsDevice), P = new Float32Array(N * 12), U = [], I = [], n = []; for (let i = 0; i < N; i++) { U.push(0, 0, 1, 0, 1, 1, 0, 1); const b = i * 4; I.push(b, b + 1, b + 2, b, b + 2, b + 3); n.push(0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1); }
  g.clear(true, false); g.setPositions(P); g.setNormals(n); g.setUvs(0, U); g.setIndices(I); g.update(); const e = vat(world, ten, g, mau({ opacityMap: tex, opacityMapChannel: 'a', emissiveMap: tex, opacity: op }), 6), R = new pc.Vec3(), T = new pc.Vec3();
  return { e, ve(L) { const cam = pc.Application.getApplication().root.findByName('MainCamera'); if (!cam) return; R.copy(cam.right); T.copy(cam.up); P.fill(0); for (let i = 0; i < Math.min(N, L.length); i++) { const [x, y, z, s] = L[i], k = i * 12; for (const [q, a, b] of [[0, -s, -s], [3, s, -s], [6, s, s], [9, -s, s]]) { P[k + q] = x + R.x * a + T.x * b; P[k + q + 1] = y + R.y * a + T.y * b; P[k + q + 2] = z + R.z * a + T.z * b; } } g.setPositions(P); g.update(); } };
}
const bongTex = () => S.bt ||= giay(64, 64, (g) => { const r = g.createRadialGradient(32, 32, 4, 32, 32, 30); [[0, 0.10], [0.55, 0.16], [0.80, 0.50], [0.92, 0.72], [1, 0]].forEach(([k, a]) => r.addColorStop(k, `rgba(236,252,255,${a})`)); g.fillStyle = r; g.fillRect(0, 0, 64, 64); const q = g.createRadialGradient(23, 22, 0, 23, 22, 9); q.addColorStop(0, 'rgba(255,255,255,.95)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(8, 8, 30, 30); });
const hatTex = () => S.ht ||= giay(64, 64, (g) => { const r = g.createRadialGradient(32, 32, 0, 32, 32, 31); [[0, 1], [0.35, 0.8], [0.7, 0.25], [1, 0]].forEach(([k, a]) => r.addColorStop(k, `rgba(214,248,255,${a})`)); g.fillStyle = r; g.fillRect(0, 0, 64, 64); });
const hoiTex = () => S.hx ||= giay(64, 64, (g) => { const r = g.createRadialGradient(32, 32, 0, 32, 32, 32); [[0, 0.85], [0.3, 0.6], [0.65, 0.2], [1, 0]].forEach(([k, a]) => r.addColorStop(k, `rgba(255,255,255,${a})`)); g.fillStyle = r; g.fillRect(0, 0, 64, 64); });
// miệng phun bong bóng trên đáy biển (x, z)
const VOI = [[-4.3, -2.9], [-1.2, -3.2], [1.1, -3.5], [3.75, -3.0], [6.3, -3.1], [9.9, -4.2], [11.9, -4.9], [15.6, -5.3], [17.6, -3.6]];
// cá bơi vòng: tâm, bán kính, tốc độ, pha
const VONG = { v1: [[13.2, 2.05, -4.35], [2.5, 0.35], 0.30, 0], v2: [[14.9, 1.72, -4.5], [2.4, 0.4], -0.26, 1.2], v3: [[14.6, 2.38, -4.7], [2.8, 0.5], 0.22, 2.6], v4: [[13.4, 1.66, -4.8], [2.5, 0.4], -0.34, 3.9], v5: [[14.5, 2.22, -4.2], [2.3, 0.3], 0.36, 5.0], v6: [[13.8, 1.95, -4.9], [3.0, 0.4], 0.27, 4.0], v7: [[14.3, 2.45, -5.2], [3.0, 0.4], -0.24, 0.3], dan1: [[2.0, 2.6, -6.2], [4.6, 1.3], 0.12, 0.6], dan2: [[12.5, 2.0, -7.2], [4.8, 1.2], -0.13, 2.2] };
const VAYRUA = ['vT', 'vP', 'cT', 'cP'];

const calls = {
  // mọi thứ sống động dưới biển và trên bờ: rong, đuôi cá, vây rùa, sứa, mang cá, hải âu, bong bóng, mặt nước
  song({ world, now: nhay }) {
    const me = world.__song = {}, q = new pc.Quat(), nut = (r) => world.P.node(r), goc = (e) => e.__goc ||= { r: e.getLocalRotation().clone(), p: e.getLocalPosition().clone(), s: e.getLocalScale().clone() };
    const xoay = (r, x, y, z) => { const e = nut(r); if (!e) return; const g = goc(e); q.setFromEulerAngles(x, y, z); e.setLocalRotation(q.mul2(g.r, q)); };
    S.bong ||= dam(world, 'BongBong', 72, bongTex()); S.hat ||= dam(world, 'HatKhi', 40, hatTex(), 0.95); S.hoi ||= dam(world, 'HoiTho', 34, hoiTex(), 0.9); S.tk ||= { mang: 0, quat: 0, tap: 0 }; S.tk.mang = S.tk.mang || 0;
    const RONG = Object.keys(world.props).filter((k) => /^rong\d/.test(k)), N1 = [...day(7, (i) => `ca${i}`), ...day(7, (i) => `v${i}`)], cam = pc.Application.getApplication().root.findByName('MainCamera'); let t0 = performance.now(), dauTien = Boolean(nhay);
    world.tween(3e6, () => {
      if (world.__song !== me) return; if (dauTien) { dauTien = false; world.camera.relight(world.lighting.current, 1); }      // nhảy trang giữa lúc đèn đang đổi: bỏ lần đổi dở
      const now = performance.now(), dt = Math.min(0.1, (now - t0) / 1000), t = now / 1000; t0 = now; const cx = cam ? cam.getPosition().x : 0, duoi = cam ? cam.getPosition().y < MN - 0.05 : false;
      S.nui ||= world.root.findByName('Z_all__distant__none__no'); if (S.nui) S.nui.enabled = !duoi;
      for (const [k, o] of [['kinh', 0.15], ['kinhvom', 0.13]]) { const e = world.props[k]; if (!e || e.__trong || !e.__wrap) continue; e.__trong = true; for (const c of e.findComponents('render')) for (const mi of c.meshInstances) { const m = mi.material; m.opacity = c.entity.name.startsWith('glassy') ? 0.20 : o; m.update(); } }
      RONG.forEach((k, i) => { if (Math.abs(world.props[k].getPosition().x - cx) > 11) return; xoay(`${k}/r1`, Math.sin(t * 0.7 + i) * 3, 0, Math.sin(t * 0.95 + i * 1.3) * 9); xoay(`${k}/r2`, Math.sin(t * 0.8 + i * 2) * 3, 0, Math.sin(t * 1.1 + i * 1.3 + 0.9) * 10); });
      N1.forEach((k, i) => { const e = world.props[k]; if (!e?.enabled || Math.abs(e.getPosition().x - cx) > 13) return; xoay(`${k}/duoi`, 0, Math.sin(t * 7 + i * 1.7) * 26, 0); xoay(`${k}/vay`, Math.sin(t * 5 + i) * 20, 0, 0); e.__wrap?.setLocalPosition(0, Math.sin(t * 1.6 + i * 1.9) * 0.028, 0); });
      for (const [k, [c, r, v, p]] of Object.entries(VONG)) { const e = world.props[k]; if (!e || (!e.enabled && !e.__vong)) continue; if (Math.abs(c[0] - cx) > 15) continue; const gan = k[0] === 'v' ? 1 - 0.0 * S.tk.tap : 1, a = t * v * (k[0] === 'v' ? 1 + 0.25 * S.tk.tap : 1) + p, x = c[0] + Math.cos(a) * r[0], z = c[2] + Math.sin(a) * r[1] * gan, s = Math.sign(v), y = c[1] + Math.sin(a * 2 + p) * 0.16; if (e.__anim) continue; e.setPosition(x + (1 - S.tk.tap) * (k[0] === 'v' ? 5.5 : 0), y, z - (1 - S.tk.tap) * (k[0] === 'v' ? 2.5 : 0)); e.setEulerAngles(0, Math.atan2(-Math.cos(a) * r[1] * s, -Math.sin(a) * r[0] * s) / D2R, 0); }
      const su = world.props.sua; if (su?.enabled) { const k = Math.sin(t * 2.2), c = nut('sua/chuong'); if (c) { const g = goc(c); c.setLocalScale(g.s.x * (1 + k * 0.07), g.s.y * (1 - k * 0.09), g.s.z * (1 + k * 0.07)); } day(3, (i) => xoay(`sua/t${i}`, Math.sin(t * 1.5 + i * 2) * 8, 0, Math.sin(t * 1.3 + i * 1.4) * 9)); su.__wrap?.setLocalPosition(0, Math.sin(t * 1.1) * 0.07, 0); }
      const bt = world.props.bachtuoc; if (bt?.enabled) { xoay('bachtuoc/x1', 0, Math.sin(t * 1.2) * 7, 0); xoay('bachtuoc/x2', 0, -Math.sin(t * 1.2 + 0.6) * 7, 0); xoay('bachtuoc/dau', 0, 0, Math.sin(t * 1.4) * 4); }
      const cn = world.props.cangua; if (cn?.enabled) { xoay('cangua/vay', 0, Math.sin(t * 17) * 24, 0); cn.__wrap?.setLocalPosition(0, Math.sin(t * 1.5) * 0.045, 0); }
      for (const k of ['cua1', 'cua2']) if (world.props[k]?.enabled) { xoay(`${k}/cT`, 0, 0, Math.sin(t * 3.1) * 12); xoay(`${k}/cP`, 0, 0, -Math.sin(t * 3.1 + 1) * 12); }
      // cá to: nắp mang mở ra, khép vào
      const c = world.props.catto; if (c?.enabled) { S.tk.quat = Math.max(0, S.tk.quat - dt * 0.9); const mo = S.tk.mang * (0.5 - 0.5 * Math.cos(t * 2.5)) * 26 + Math.sin(Math.min(1, S.tk.quat) * Math.PI) * 20; xoay('catto/mangT', 0, -mo, 0); xoay('catto/mangP', 0, mo, 0); xoay('catto/duoi', 0, Math.sin(t * 2.7) * 20, 0); xoay('catto/vayT', Math.sin(t * 2.4) * 16, 0, 0); xoay('catto/vayP', -Math.sin(t * 2.4) * 16, 0, 0); c.__wrap?.setLocalPosition(0, Math.sin(t * 1.3) * 0.03, 0); }
      // dòng khí: vào miệng, đi ra ở khe mang
      const Lh = []; if (S.tk.khi && c?.enabled) { const m = c.getWorldTransform(), p = new pc.Vec3(); for (let i = 0; i < 26; i++) { const u = (t * 0.33 + i / 26) % 1, j = Math.sin(i * 7.3), k = Math.cos(i * 4.1); if (u < 0.42) { const w = u / 0.42; p.set(0.86 - 0.48 * w, -0.05 + j * 0.13 * (1 - w), 0.06 + k * 0.10 * (1 - w)); } else if (u < 0.5) continue; else { const w = (u - 0.5) / 0.5; p.set(0.05 - 0.50 * w, -0.02 + j * 0.10 + 0.10 * w, 0.19 + 0.16 * w); } m.transformPoint(p, p); Lh.push([p.x, p.y, p.z, 0.034 * Math.min(1, 5 * Math.min(u, 1 - u))]); } } S.hat.e.enabled = Lh.length > 0; if (Lh.length) S.hat.ve(Lh);
      // xe luôn nghiêng theo dốc hầm, cả lúc đứng yên giữa dốc
      const xd = world.props.xedau; if (xd?.enabled) { const x = xd.getPosition().x, f = xd.forward; if (x > -10.6 && x < 9 && f.x < -0.85) { const ng = -Math.atan2(H(x + 0.36) - H(x - 0.42), 0.78) / D2R; if (Math.abs(Math.asin(Math.max(-1, Math.min(1, f.y))) / D2R - ng) > 0.3) { xd.setEulerAngles(0, 90, 0); q.setFromEulerAngles(ng, 0, 0); xd.setRotation(new pc.Quat().mul2(xd.getRotation(), q)); } } }
      // rùa quạt vây
      const r = world.props.rua; if (r?.enabled) { const k = S.tk.vay ? 1.9 : 1, a = Math.sin(t * 1.9 * k), b = S.tk.ngoi ? 8 : 27, c0 = S.tk.ngoi ? -16 : -4; xoay('rua/vT', 0, a * 10, a * b + c0); xoay('rua/vP', 0, -a * 10, -a * b - c0); xoay('rua/cT', 0, Math.sin(t * 1.9 + 1) * 14, 0); xoay('rua/cP', 0, -Math.sin(t * 1.9 + 1) * 14, 0); const rl = S.tk.ngoi ? 0 : -r.forward.x * (26 + 22 * kepk((r.getPosition().y - 2.15) / 0.4)); S.rl = (S.rl || 0) + (rl - (S.rl || 0)) * Math.min(1, dt * 3); r.__wrap?.setLocalEulerAngles(0, 0, S.rl); xoay('rua/dau', Math.sin(t * 0.9) * 5 - (S.tk.ngoi || 0) * 24, Math.sin(t * 0.6) * 8, 0); }
      // hải âu lượn trên bờ
      ['ha1', 'ha2'].forEach((k, i) => { const e = world.props[k]; if (!e?.enabled || cx > -6 && !S.tk.ngoi) return; const g = S.tk.ngoi ? [7.6, 4.4, -7] : [-14.5, 6.0, -7.5], a = t * (0.32 + i * 0.07) + i * 2.6, R = 2.6 + i * 0.9; e.setPosition(g[0] + Math.cos(a) * R, g[1] + i * 0.5 + Math.sin(a * 2) * 0.14, g[2] - Math.sin(a) * R * 0.5); e.setEulerAngles(0, 90 + a / D2R, 0); const f = Math.sin(t * 5 + i * 2) * 22 * (0.6 + 0.4 * Math.sin(t * 0.8 + i)); xoay(`${k}/cT`, -f, 0, 0); xoay(`${k}/cP`, f, 0, 0); });
      // bong bóng nổi lục bục từng chùm
      const L = []; if (cx > -9) VOI.forEach(([x, z], v) => { if (Math.abs(x - cx) > 8.5) return; for (let i = 0; i < 10 && L.length < 72; i++) { const u = (t * (0.13 + (i % 3) * 0.018) + i * 0.083 + v * 0.37) % 1, y0 = H(x) + 0.35, y = y0 + (MN - y0) * u; L.push([x + Math.sin(t * 2 + i * 2.3) * 0.05 + Math.sin(i * 5.1) * 0.13, y, z + Math.cos(i * 3.7) * 0.10, (0.020 + (i % 4) * 0.011) * Math.min(1, u * 8, (1 - u) * 12)]); } });
      const th = S.tk.phi; if (th) { const u = (now - th.t) / 1500; if (u > 1) S.tk.phi = null; else for (let i = 0; i < 9 && L.length < 72; i++) L.push([th.x + Math.sin(i * 2.1) * (0.05 + 0.10 * u), th.y + 0.55 * u * (0.5 + (i % 3) * 0.3), th.z + Math.cos(i * 3.3) * 0.06, (0.014 + (i % 3) * 0.008) * Math.min(1, (1 - u) * 3)]); }
      const Lx = [], ht = S.tk.hoi; if (ht) { const u = (now - ht.t) / 2600; if (u > 1 || u < 0) { if (u > 1) S.tk.hoi = null; } else for (let i = 0; i < 34; i++) { const k = i / 34, q = (u - k * 0.55) / 0.45; if (q <= 0 || q >= 1) continue; const h1 = Math.sin(i * 12.9898) * 43758.5 % 1, h2 = Math.sin(i * 78.233) * 12543.1 % 1; Lx.push([ht.x + (h1 * 0.15 + 0.10) * q, ht.y + 0.46 * q * (0.75 + Math.abs(h2) * 0.5), ht.z + h2 * 0.10 * q, (0.035 + 0.085 * q) * Math.sin(Math.PI * Math.min(1, q * 1.1 + 0.1))]); } } S.hoi.e.enabled = Lx.length > 0; if (Lx.length) S.hoi.ve(Lx);
      S.bong.e.enabled = L.length > 0; if (L.length) S.bong.ve(L);
      if (S.mn?.e.enabled) { S.mn.m.emissiveMapOffset = new pc.Vec2(Math.sin(t * 0.11) * 0.3 + t * 0.010, t * 0.014); S.mn.m.update(); S.mn.e.setPosition(0, MN - 0.03 + Math.sin(t * 0.9) * 0.02, 0); }
      if (S.q?.e.enabled) { const l = world.props.densao?.getPosition(), o = S.sang || 0; if (l && cam) { const d = cam.forward; for (const [e, s, b] of [[S.q.e, 1.55, 0.34], [S.q.e2, 0.42, -0.10]]) { e.setPosition(l.x + d.x * b, l.y + 0.14 + d.y * b, l.z + d.z * b); e.setRotation(cam.getRotation()); const k = s * (0.35 + 0.65 * o) * (1 + Math.sin(t * 2.2) * 0.03); e.setLocalScale(k, k, k); } } }
    });
  },
  dat(ctx, o) { S.tk ||= {}; Object.assign(S.tk, o); },
  // mặt nước nhìn từ dưới lên: lưới nắng lấp lánh, 0 là giấu
  matnuoc({ world, now }, k = 1, ms = 1600) {
    if (!S.mn) { if (!k) return; const t = giay(256, 256, (g, w) => { g.fillStyle = '#8fdcec'; g.fillRect(0, 0, w, w); let s = 11; const r = () => ((s = (s * 16807) % 2147483647) / 2147483647), P = Array.from({ length: 26 }, () => [r() * w, r() * w]), im = g.getImageData(0, 0, w, w), d = im.data; for (let y = 0; y < w; y++) for (let x = 0; x < w; x++) { let a = 1e9, b = 1e9; for (const [px, py] of P) { let dx = Math.abs(x - px), dy = Math.abs(y - py); dx = Math.min(dx, w - dx); dy = Math.min(dy, w - dy); const q = Math.sqrt(dx * dx + dy * dy); if (q < a) { b = a; a = q; } else if (q < b) b = q; } const v = Math.max(0, 1 - (b - a) / 13) ** 2, i = (y * w + x) * 4; d[i] = 118 + 137 * v + a * 0.5; d[i + 1] = 208 + 47 * v; d[i + 2] = 228 + 27 * v; d[i + 3] = 255; } g.putImageData(im, 0, 0); }, true);
      const g = new pc.Mesh(pc.Application.getApplication().graphicsDevice), P = [], U = [], C = [], I = [], X = 30, n = 20; for (let j = 0; j <= n; j++) for (let i = 0; i <= X; i++) { const x = 1 + i * 0.8, z = -13 + j * 0.8; P.push(x, 0, z); U.push(x * 0.30, z * 0.30); C.push(1, 1, 1, Math.min(1, (x - 1) / 3, (z + 13) / 5, (25 - x) / 3)); } for (let j = 0; j < n; j++) for (let i = 0; i < X; i++) { const a = j * (X + 1) + i, b = a + X + 1; I.push(a, b, a + 1, a + 1, b, b + 1); }
      g.setPositions(P); g.setNormals(P.map((_, i) => (i % 3 === 1 ? -1 : 0))); g.setUvs(0, U); g.setColors(C); g.setIndices(I); g.update(); const m = mau({ emissiveMap: t, opacityVertexColor: true, opacityVertexColorChannel: 'a', opacity: 0 }); m.useFog = true; m.update(); S.mn = { m, e: vat(world, 'MatNuocDuoi', g, m, 1) }; }
    const { m, e } = S.mn, a = e.enabled ? m.opacity : 0, id = S.mn.id = {}, dat = (o) => { m.opacity = o; m.update(); e.enabled = o > 0.01; }; if (now || !ms) { dat(k * 0.92); return; } e.enabled = true; world.tween(ms, (u) => { if (S.mn.id === id) dat(a + (k * 0.92 - a) * u); });
  },
  // quầng sáng vàng quanh đèn sao, 0..1
  sang({ world, now, run }, k = 1, ms = 500) {
    if (!S.q) { const t = giay(128, 128, (g) => { const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); [[0, 0.9], [0.12, 0.62], [0.35, 0.28], [0.65, 0.09], [1, 0]].forEach(([q, a]) => r.addColorStop(q, `rgba(255,212,120,${a})`)); g.fillStyle = r; g.fillRect(0, 0, 128, 128); }), o = { emissive: new pc.Color(1, 0.80, 0.42), opacityMap: t, opacityMapChannel: 'a', blendType: pc.BLEND_ADDITIVEALPHA, opacity: 0 }; S.q = { m: mau(o), m2: mau(o) }; S.q.e = vat(world, 'QuangDen', vuong(), S.q.m, 7); S.q.e2 = vat(world, 'QuangDen2', vuong(), S.q.m2, 8); }
    const a = S.sang || 0, id = S.q.id = {}, dat = (v) => { S.sang = v; S.q.e.enabled = S.q.e2.enabled = v > 0.01; S.q.m.opacity = v * 0.62; S.q.m2.opacity = v * 0.34; S.q.m.update(); S.q.m2.update(); }; run(['glow', 'densao/sao', 0.62 * k, now ? 0 : ms, 0.62 * a, '#ffc860'], now);
    if (now || !ms) { dat(k); return; } world.tween(ms, (u) => { if (S.q.id === id) dat(a + (k - a) * u); });
  },
  balo(ctx) { ctx.run(['call', 'gan', 'balo', 'com', 'spine', [0, 0.075, -0.075], [0, 0, 0], 0.86], ctx.now); },
  // một hơi thổi ra từ mang hay từ mũi
  phi({ world, now }, at) { if (now) return; const p = world.pos(at); if (p) S.tk.phi = { t: performance.now(), x: p[0], y: p[1], z: p[2] }; },
  hoi({ now }, p) { if (!now) S.tk.hoi = { t: performance.now(), x: p[0], y: p[1], z: p[2] }; },
  mang({ run, now }, n) { S.tk.quat = 1; if (!now) { run(['call', 'phi', { at: 'catto', d: [0.02, 0.0, 0.24] }]); } },
  // nhảy lên xe từ chỗ đang đứng, đáp đúng ghế
  lenxe({ world, cast, now }, id, cho = 'lai', ms = 640, key = 'xedau') {
    const a = cast.actors[id], e = world.P.node(key); if (!a || a.__xe?.ent === e) return; const G = { lai: [0, 0.055, -0.01, 0], sau: [0, 0.045, -0.42, 0] }[cho], m = e.getWorldTransform().clone().invert(), p = m.transformPoint(new pc.Vec3(a.curX, a.curY || 0, a.curZ)), f = e.forward, y = Math.atan2(-f.x, -f.z) / D2R, r = ((a.curYaw - y) % 360 + 540) % 360 - 180;
    a.waypoints = []; a.onArrive = null; a.pose = 'idle'; const d = now ? [...G] : [p.x, p.y, p.z, r]; a.__xe = { ent: e, d }; if (now) return; const o = [...d], g = a.__xe;
    world.tween(ms, (k) => { if (a.__xe !== g) return; const s = k * k * (3 - 2 * k); for (let i = 0; i < 4; i++) d[i] = o[i] + (G[i] - o[i]) * s; d[1] += Math.sin(Math.PI * k) * 0.42; });
  },
  // xoay người trên ghế cho thấy mặt (độ, so với đầu xe)
  ghe({ world, cast, now }, id, deg = 0, ms = 520) { const a = cast.actors[id], g = a?.__xe; if (!g) return; g.d = [...g.d]; g.d[3] ||= 0; const d = g.d, d0 = d[3], me = g.xoay = {}; if (now) { d[3] = deg; return; } world.tween(ms, (k) => { if (a.__xe !== g || g.xoay !== me) return; d[3] = d0 + (deg - d0) * k * k * (3 - 2 * k); }); },
  xuong2(ctx, id, to, face) { const a = ctx.cast.actors[id]; if (!a?.__xe) return; a.curX += id === 'com' ? -0.07 : 0.07; ctx.run(['call', 'xuong', id, to, face], ctx.now); },
  // Sao Ước bám đuôi xe trên đường xuống hầm, tới nơi thì bay tiếp
  thaSao({ cast }) { const a = cast.actors.sao; if (a?.__xe) { a.__xe = null; a.ignoreCollisions = false; a.holder?.setLocalEulerAngles(0, a.curYaw, 0); } },
  soNhay({ run, now }, a, b) { for (let i = a; i <= b; i++) run(['delay', (i - a) * 620, ['size', `so/n${i}`, 1, 420, 0.4]], now); },
};
const TAYDEN = { socket: 'FRONT', offset: [0, 0.035, 0.205] };
const NGOI = [['call', 'lenxe', 'dau', 'lai', 0], ['call', 'lenxe', 'com', 'sau', 0]];
const DENCAM = [['show', 'densao'], ['hold', 'com', 'densao', TAYDEN]];
const mat3 = (a, b, ms = 520) => [['call', 'ghe', 'dau', a, ms], ['call', 'ghe', 'com', b, ms]];      // góc quay trên ghế: âm là quay về máy quay

export const CHAPTER_SCRIPT = {
  n: 8, id: 'com-ch08', v: 1, icon: '🐠', lesson: 'Dũng cảm là sợ mà vẫn bước tiếp. Cá thở bằng mang, rùa biển thở bằng phổi, và đi đâu cũng nhớ báo mẹ!',
  cast: ['dau', 'me'], calls,
  moods: {
    biensau: { tint: [0.90, 0.96, 1.0], sun: '#e4f2ff', k: 1.04, fog: '#4f9fd0', fs: 7, fe: 32, clear: [0.20, 0.50, 0.74], rays: 0.45, sky: ['#a4e0f0', '#74bfe2', '#57a6d4', '#4f9fd0', '#4a98ca'] },
    toi: { tint: [0.76, 0.84, 1.0], sun: '#d4e2ff', k: 1.0, dir: [-3, 7.2, 8.6], ambient: [0.19, 0.23, 0.36], clear: [0.12, 0.28, 0.52], exposure: 1.02, fog: '#2c5a94', fs: 4.5, fe: 19, glow: 0.95, rays: 0.12, sky: ['#4f84bc', '#396ca8', '#30609c', '#2c5a94', '#29548c'], cloud: ['#ffffff', '#bad5e9', 0], stars: 0, orb: 0 },
    amap: { tint: [1.0, 0.95, 0.88], sun: '#ffe9c4', k: 1.07, dir: [-3, 7.0, 8.8], ambient: [0.22, 0.20, 0.26], clear: [0.22, 0.44, 0.68], exposure: 1.0, fog: '#4c84b8', fs: 5.5, fe: 28, glow: 1, rays: 0.25, sky: ['#86b4d8', '#6498c6', '#548abc', '#4c84b8', '#477eb0'], cloud: ['#ffffff', '#bad5e9', 0], stars: 0, orb: 0 },
  },
  props: {
    xedau: { first: true, at: XE_A, rot: [0, 90, 0] }, densao: { first: true, at: [XA, 0, 0], hidden: true }, balo: { first: true, at: [0, -3, 0], hidden: true }, longchim: { zone: 'a', at: 'longchimg', rot: [0, 0, 62], scale: 1.05 },
    chan: { zone: 'a', at: [-12.25, HB, -1.62] }, ha1: { first: true, model: 'haiau', at: [-14.5, 6, -7.5] }, ha2: { model: 'haiau', at: [-12.5, 6.4, -7.5], scale: 0.85 }, cua1: { zone: 'a', model: 'cua', at: [-16.9, HB, -1.35], rot: [0, 20, 0] },
    kinh: { at: [0, 0, 0] }, kinhvom: { at: [0, 0, 0] },
    ...Object.fromEntries([[-3.3, -2.75, 1.0], [-0.35, -3.45, 1.05], [2.95, -3.55, 1.1], [5.6, -3.3, 0.95], [7.25, -2.75, 0.85], [10.6, -3.1, 0.8], [17.9, -2.9, 0.95], [12.1, -5.0, 0.9]].map(([x, z, s], i) => [`rong${i + 1}`, { model: 'rong', at: [x, H(x) - 0.03, z], rot: [0, i * 37 % 50 - 25, 0], scale: s }])),
    ...Object.fromEntries(CA.map(([x, y, z], i) => [`ca${i + 1}`, { model: ['ca1', 'ca2', 'ca3', 'ca4', 'ca1', 'ca2', 'ca3'][i], at: [x - 7.5, y + 0.25, z - 1.6], rot: [0, 0, 0] }])), so: { at: [0, 0, 0], off: day(7, (i) => `n${i}`) },
    catto: { at: [8.4, 1.6, -4.2], rot: [0, 180, 0], scale: 1.12 }, sua: { at: [-3.05, 1.38, -2.6] }, cangua: { at: [0.42, 0.98, -2.38], rot: [0, 200, 0] }, bachtuoc: { at: [-0.52, 0.315, -2.60], rot: [0, -6, 0], scale: 1.0 }, cua2: { model: 'cua', at: [9.25, HC - 0.03, -2.35], rot: [0, -14, 0] },
    dan1: { model: 'danca', at: [2, 2.6, -6.2] }, dan2: { model: 'danca', at: [12.5, 2, -7.2] }, rua: { at: R1[0], rot: [0, 90, 0], scale: 1.18, hidden: true },
    ...Object.fromEntries(day(7, (i) => [`v${i}`, { model: ['ca4', 'ca3', 'ca1', 'ca2', 'ca4', 'ca1', 'ca3'][i - 1], at: [18, 2, -7], scale: 1.9 }])),
    bando: { at: [0, -3, 0] },
  },
  dress: [],
  scenes: [
    // ═════ trang 1 · trạm của Đậu trên bờ, chân Tháp Xoắn
    { zone: 'a', light: 'day', title: 'Trạm của Đậu',
      camera: khung(-13.75, HB + 1.20, -1.1, 7.0, -8, 4), close: khung(-14.4, HB + 0.7, -0.4, 3.4, 0, 6),
      startActors: { com: { x: -15.25, z: -0.12, yaw: 40 }, dau: { x: -14.25, z: -0.42, yaw: 20 }, sao: { x: -15.95, y: HB + 1.02, z: -0.85, yaw: 20 }, me: { x: -16.75, z: -0.62, yaw: 35 } },
      setup: [['call', 'song'], ['call', 'balo'], ['call', 'dat', { mang: 0, khi: 0, ngoi: 0, vay: 0, tap: 0 }], ['call', 'matnuoc', 0, 0], ['call', 'sang', 0, 0]],
      cham: [{ goc: 't1.c1', at: 'bangtin', d: [-0.28, 0.50, 0.05], tu: 0 }, { goc: 't1.c2', at: 'longchim', d: [0.16, -0.28, 0.05], tu: 1 }, { goc: 't1.c3', at: 'com', d: [0, 0.42, 0], tu: 6, den: 7 }, { goc: 't1.c4', at: 'dau', d: [0, 0.4, 0], tu: 2, den: 8 }],
      beats: [
        { goc: 't1.l1', do: [im('dau', [-14.0, 2.0], 'wave'), im('com', [-13.2, 0.8]), ['delay', 1900, im('com', [-11.0, 0.4], 'pointAt')], im('me', [-14.8, 1.2])] },
        { goc: 't1.l2', focus: khung(-14.75, HB + 0.60, -0.3, 2.7, -4, 7), do: [noi('com', [-14.2, 2.0], 'cheer'), ['delay', 1700, noi('com', [-13.0, 1.2], 'holdShow')], im('dau', [-15.0, 1.0])] },
        { goc: 't1.l3', focus: khung(-13.72, HB + 0.66, -0.5, 3.0, -12, 6), do: [noi('dau', [-13.3, 1.4], 'pointAt'), ['delay', 1900, noi('dau', [-14.6, 1.6], 'gasp')], ['turn', 'chan/can', [0, 0, 7], 500], ['delay', 600, ['turn', 'chan/can', [0, 0, 0], 500, [0, 0, 7]]], im('com', [-13.2, 0.6])] },
        { goc: 't1.l4', focus: khung(-15.05, HB + 0.60, -0.2, 2.3, 4, 6), do: [noi('com', [-14.9, 2.4], 'holdShow'), ['delay', 1500, noi('com', [-16.2, 1.0], 'pointAt')], im('dau', [-15.2, 1.0])] },
        { goc: 't1.l5', focus: khung(-15.95, HB + 0.66, -0.4, 2.7, 6, 5), do: [['fly', 'sao', [-14.9, HB + 1.18, -1.3], [-15.8, 0.5], 1.6], ['walk', 'com', [-15.72, -0.22], [-16.2, 1.0], 1.3], ['delay', 800, noi('com', [-16.1, 0.9], 'reachTouch')], im('me', [-15.9, 0.6])] },
        { goc: 't1.l6', focus: khung(-16.35, HB + 0.80, -0.5, 2.35, 8, 4), do: [noi('me', [-15.9, 1.2], 'holdShow'), ['delay', 2100, noi('me', [-16.0, 1.4], 'wave')], im('com', [-16.1, 0.8])] },
        { goc: 't1.l7', focus: khung(-15.25, HB + 0.60, -0.3, 2.6, 0, 6), do: [noi('com', [-15.5, 2.4], 'cheer'), ['delay', 1900, ['walk', 'com', [-14.72, 0.12], [-14.2, 1.6], 1.3]], im('me', [-15.0, 1.0], 'wave'), ['delay', 300, ['walk', 'dau', [-13.3, 0.42], [-13.9, 1.4], 1.5]], ['delay', 1700, ['call', 'lenxe', 'dau', 'lai', 700]]] },
        { goc: 't1.l8', focus: khung(-14.95, HB + 0.66, -0.2, 2.5, 4, 5), do: [['call', 'lenxe', 'dau', 'lai', 500], ['walk', 'com', [-14.72, 0.12], [-15.0, 1.9], 1.4], ['fly', 'sao', [-15.32, HB + 0.86, -0.28], [-14.9, 1.6], 1.8], ['delay', 500, noi('sao', [-14.8, 1.4], 'pointAt')]] },
        { goc: 't1.l9', focus: khung(-14.72, HB + 0.56, 0.0, 2.05, 4, 8), do: [noi('com', [-15.9, 1.35], 'holdShow'), ['fly', 'sao', [-15.36, HB + 0.84, -0.62], [-14.6, 1.8], 1.4]],
          interactive: { type: 'tap', hint: '🎒 Chạm ba lô tìm đèn sao', focus: khung(-14.66, HB + 0.54, 0.0, 1.85, 10, 9), targets: [{ at: { at: 'balo', d: [0.02, 0.02, 0.03] }, times: 2, size: 96, each: [['rung', 'balo', 300], ['emit', 'star', { at: 'balo', d: [0.05, 0.12, 0.08] }, { n: 4 }]], do: [['turn', 'balo/nap', [-105, 0, 0], 360], ['put', 'densao', { at: 'balo', d: [0.02, 0.10, 0.02] }, [0, 20, 0], 0, 0], ['size', 'densao', 1, 420, 0.1], ['put', 'densao', { at: 'balo', d: [0.30, 0.02, 0.16] }, [0, 8, 0], 620, 0.2], ['emit', 'sparkle', { at: 'balo', d: [0.30, 0.2, 0.16] }, { n: 8 }], ['glow', 'densao/sao', 0.35, 700, 0, '#ffc860']] }], settleMs: 1300, onDone: [['delay', 1500, ['put', 'densao', { at: 'balo', d: [0.02, 0.08, 0.02] }, [0, 20, 0], 420, 0.12]], ['delay', 1500, ['size', 'densao', 0.3, 420, 1]], ['delay', 1950, ['hide', 'densao']], ['delay', 1950, ['turn', 'balo/nap', [0, 0, 0], 300, [-105, 0, 0]]], ['delay', 2150, ['call', 'lenxe', 'com', 'sau', 760]], ['fly', 'sao', [-14.45, HB + 1.06, -1.12], [-13, 0.6], 2.2]], doneText: '⭐ Đèn sao đây rồi!' } },
      ] },
    // ═════ trang 2 · vào hầm, càng xuống sâu càng tối
    { zone: 'b', light: 'biensau', title: 'Đường hầm tối', travelMs: 6400,
      camera: khung(-2.9, 1.28, -0.9, 6.0, 10, 4), close: khung(-1.5, 0.8, -0.5, 3.2, 8, 6),
      startActors: { dau: { x: -3.6, y: san(-3.6), z: Z, yaw: 90, xe: 'xedau', duong: duong(XA + 0.1, -3.6) }, com: { x: -4.0, z: Z, xe: 'xedau' }, sao: { x: -4.55, y: 1.1, z: Z, xe: 'xedau', ghe: [0, 0.92, -1.05, 0] } },
      setup: [['call', 'song'], ['call', 'balo'], ['hide', 'densao'], ['turn', 'balo/nap', [0, 0, 0], 0], ['turn', 'chan/can', [0, 0, 78], 0], ['call', 'dat', { mang: 0, khi: 0, ngoi: 0, vay: 0, tap: 0 }], ['call', 'matnuoc', 0, 0], ['call', 'sang', 0, 0]],
      cham: [{ goc: 't2.c1', at: 'com', d: [0, 0.42, 0], tu: 6, den: 8 }, { goc: 't2.c2', at: 'dau', d: [0, 0.4, 0], tu: 7, den: 8 }, { goc: 't2.c3', at: [-0.1, 1.75, -2.6], tu: 1, den: 4 }],
      beats: [
        { goc: 't2.l1', do: [['call', 'xe', 'xedau', duong(-3.6, -3.0, 0.2), 3000, { deu: true }], im('com', null), im('dau', null), ['call', 'thaSao'], ['fly', 'sao', [-4.15, 1.72, -0.8], [-1, 1], 0.7]] },
        { goc: 't2.l2', focus: khung(-1.7, 1.08, -0.9, 5.0, 2, 4), do: [...NGOI, ['light', 'toi', 3200], chay(-3.0, -1.15, 4400), ['fly', 'sao', [-2.25, 1.50, -0.75], [-1, 1], 0.5], ['delay', 2400, im('com', null, 'gasp')]] },
        { goc: 't2.l3', focus: khung(-1.5, 0.66, -0.35, 1.9, 12, 5), do: [...NGOI, ['light', 'toi', 0], ...xeo(-1.15), ...mat3(-20, -62), noi('com', null, 'holdShow'), ['delay', 300, ['call', 'lac', 'com', { deg: 2.6, hz: 6, ms: 2200 }]]] },
        { goc: 't2.l4', focus: khung(-1.33, 0.62, -0.35, 2.05, -4, 6), do: [...NGOI, ...mat3(-112, -40), noi('dau', null), ['delay', 1500, noi('dau', null, 'holdShow')], im('com', null)] },
        { goc: 't2.l5', focus: khung(-1.22, 0.62, -0.35, 1.9, 6, 5), do: [...NGOI, ...mat3(-74, -30), noi('dau', null, 'cheer'), ['delay', 1800, noi('dau', null, 'pointAt')], ['fly', 'sao', [-2.22, 0.98, -0.72], 'dau', 1.2]] },
        { goc: 't2.l6', focus: khung(-1.5, 0.66, -0.3, 2.1, 6, 6), do: [...NGOI, ...mat3(-20, -72), ...DENCAM, ['call', 'sang', 0, 0], noi('com', null, 'holdShow')],
          interactive: { type: 'slider', hint: '⭐ Kéo cho đèn sao sáng dần', from: '🌑', to: '🌟', focus: khung(-1.45, 0.70, -0.3, 2.5, 6, 6), drive: [['size', 'densao', 1.18, 1]], goal: 0.96, steps: [{ at: 0.2, do: [['call', 'sang', 0.3]] }, { at: 0.45, hint: '✨ Sáng hơn rồi, kéo tiếp nào!', do: [['call', 'sang', 0.55]] }, { at: 0.72, do: [['call', 'sang', 0.8], ['light', 'amap', 1200]] }], onDone: [['call', 'sang', 1], ['light', 'amap', 900], ['emit', 'sparkle', 'densao', { n: 8 }]], doneText: '🌟 Đường hầm ấm lên rồi!' } },
        { goc: 't2.l7', focus: khung(-1.25, 1.02, -1.1, 4.3, 0, 4), do: [...NGOI, ...mat3(-30, -60), ...DENCAM, ['call', 'sang', 1], ['light', 'amap', 600], ['fly', 'sao', [-2.05, 0.86, -0.95], [-1.5, 1], 1.0]],
          interactive: { type: 'denpin', hint: '🔦 Rọi đèn tìm ba bạn dưới biển', toi: 0.50, r: 104, focus: khung(-1.15, 1.06, -1.3, 4.6, 0, 4), dich: [{ at: { at: 'sua', d: [0, 0.02, 0] }, do: [['glow', 'sua/chuong', 0.30, 500, 0, '#f0a0e0'], ['nhun', 'sua', 0.1, 2, 700]] }, { at: { at: 'bachtuoc', d: [0, 0.2, 0] }, do: [['rung', 'bachtuoc', 500], ['call', 'phi', { at: 'bachtuoc', d: [0, 0.4, 0.05] }]] }, { at: { at: 'cangua', d: [0, 0.06, 0] }, do: [['put', 'cangua', [0.42, 1.14, -2.42], [0, 200, 0], 500, 0.1], ['emit', 'star', 'cangua', { n: 4 }]] }], doneText: '🐙 Ba bạn biển chào Cốm!' } },
        { goc: 't2.l8', focus: khung(-1.52, 0.66, -0.3, 1.85, 4, 6), do: [...NGOI, ['glow', 'sua/chuong', 0.30, 0, 0.30, '#f0a0e0'], ...DENCAM, ['call', 'sang', 1, 0], ['light', 'amap', 0], ...mat3(-20, -70), noi('com', null, 'holdShow'), ['delay', 1900, ['nhun', 'com', 0.05, 2, 600]]] },
        { goc: 't2.l9', focus: khung(-0.5, 0.96, -0.8, 4.1, 14, 4), do: [...NGOI, ...DENCAM, ['call', 'sang', 1, 0], ...mat3(-58, -30), noi('dau', null, 'pointAt'), ['delay', 1300, ['call', 'ghe', 'dau', 0]], ['delay', 1200, chay(-1.15, 0.45, 5200)], ['delay', 1200, ['fly', 'sao', [-0.75, 1.5, -0.8], [1, 1], 0.5]]] },
      ] },
    // ═════ trang 3 · đoạn hầm sáng, bảy con cá
    { zone: 'b', light: 'bien', title: 'Hầm kính có cá', travelMs: 3800,
      camera: khung(2.1, 1.0, -1.1, 4.9, 0, 4), close: khung(2.3, 0.9, -0.7, 3.4, 0, 6),
      startActors: { dau: { x: 2.35, y: san(2.35), z: Z, yaw: 90, xe: 'xedau', duong: duong(0.5, 2.35) }, com: { x: 1.9, z: Z, xe: 'xedau' }, sao: { x: 0.05, y: 1.34, z: -0.8, yaw: 30 } },
      setup: [['call', 'song'], ['call', 'balo'], ...DENCAM, ['call', 'sang', 0.35, 900], ...soHien(0), ['call', 'dat', { mang: 0, khi: 0, ngoi: 0, vay: 0, tap: 0 }], ['call', 'matnuoc', 0, 0]],
      cham: [{ goc: 't3.c1', at: 'ca6', d: [0.42, -0.30, 0], tu: 2, den: 2 }, { goc: 't3.c2', at: 'rong3', d: [0, 0.9, 0.1], tu: 0, den: 2 }, { goc: 't3.c3', at: { at: 'xedau', d: [1.9, 0.9, -0.9] }, tu: 3, den: 6 }],
      beats: [
        { goc: 't3.l1', do: [...NGOI, ['drop', 'com'], ['hide', 'densao'], ['call', 'sang', 0], ...CA.map((p, i) => ['delay', 150 + (i * 3 % 7) * 210, ['put', `ca${i + 1}`, p, [0, 0, 0], 2600, 0.12]]), ...mat3(-14, -26), im('com', null), ['delay', 1900, im('com', null, 'cheer')], im('dau', null), ['delay', 2200, im('dau', null, 'gasp')]] },
        { goc: 't3.l2', focus: khung(2.25, 0.96, -1.1, 4.3, 0, 4), do: [...NGOI, ['drop', 'com'], ['hide', 'densao'], ['call', 'sang', 0, 0], ...caDung(), ...soHien(0), ...mat3(-30, -66), noi('com', null, 'holdShow'), ['fly', 'sao', [0.72, 0.74, -0.95], [1.6, 1.0], 1.4]],
          interactive: { type: 'tap', seq: true, hint: '🐟 Chạm từng bạn cá để đếm', focus: khung(2.5, 1.02, -1.2, 4.5, 0, 4), settleMs: 900, doneText: '🐟 Một tới bảy: đủ bảy con cá!', targets: day(7, (i) => ({ at: { at: CA[i - 1], d: [0.02, 0, 0.05] }, size: 76, do: [['show', `so/n${i}`], ['size', `so/n${i}`, 1, 380, 0.05], ['nhun', `ca${i}`, 0.08, 1, 420], ['call', 'phi', { at: CA[i - 1], d: [0.2, 0.05, 0.05] }]] })) } },
        { goc: 't3.l3', focus: khung(2.55, 0.96, -1.0, 4.0, 0, 4), do: [...NGOI, ...caDung(), ...soHien(7), ['call', 'soNhay', 5, 7], ...mat3(-52, -66), noi('dau', null, 'pointAt'), ['delay', 1700, noi('dau', null, 'cheer')], ['delay', 1700, im('com', null, 'clap')]] },
        { goc: 't3.l4', focus: khung(2.62, 0.74, -1.0, 3.4, -6, 4), do: [...NGOI, ...soHien(0), ...caXa(2200), ['put', 'catto', [5.6, 1.3, -2.6], [0, 180, 0], 0, 0], ['put', 'catto', [3.9, 1.18, -2.4], [0, 110, 0], 1500, 0.05], ['delay', 1500, ['put', 'catto', CT, [0, -16, 0], 900, 0]], ['call', 'dat', { mang: 1 }], ...mat3(-16, -24), noi('com', null), ['delay', 1700, noi('com', null, 'pointAt')]] },
        { goc: 't3.l5', focus: khung(2.7, 0.78, -1.1, 3.3, -6, 4), do: [...NGOI, ...soHien(0), ...caXa(), catTo(), ['call', 'dat', { mang: 1 }], ...mat3(-38, -20), noi('dau', null, 'pointAt'), im('com', null)],
          interactive: { type: 'tap', hint: '👆 Chạm vào mang cá ba lần', focus: khung(3.28, 1.12, -2.0, 1.95, -12, 3), targets: [{ at: { at: 'catto', d: [0.14, 0.0, 0.18] }, times: 3, size: 108, each: [['call', 'mang']], do: [['call', 'dat', { khi: 1 }], ['call', 'mang']] }], settleMs: 1400, doneText: '🫧 Nước đi vào miệng, ra ở mang!' } },
        { goc: 't3.l6', focus: khung(2.75, 0.72, -0.9, 3.0, -8, 5), do: [...NGOI, ...caXa(), catTo(), ['call', 'dat', { mang: 1, khi: 1 }], ...mat3(-56, -20), noi('dau', null, 'holdShow'), ['delay', 2200, noi('dau', null, 'pointAt')]] },
        { goc: 't3.l7', focus: khung(2.2, 0.80, -0.7, 2.9, 0, 5), do: [...NGOI, ...caXa(), catTo(), ['call', 'dat', { mang: 1, khi: 1 }], ...mat3(-60, -66), ['fly', 'sao', [1.22, 1.14, -0.55], [1.8, 1.6], 1.6], ['delay', 600, noi('sao', [1.9, 1.6], 'cheer')], ['delay', 1600, im('com', null, 'cheer')]] },
      ] },
    // ═════ trang 4 · hầm lên gần mặt nước, bạn rùa
    { zone: 'c', light: 'bienchieu', title: 'Gần mặt nước', travelMs: 6000,
      camera: khung(8.5, HC + 1.22, -1.2, 5.4, 4, 3), close: khung(8.9, HC + 0.95, -0.9, 3.6, 0, 3),
      startActors: { dau: { x: 8.85, y: san(8.85), z: Z, yaw: 90, xe: 'xedau', duong: duong(2.4, 8.85) }, com: { x: 8.4, z: Z, xe: 'xedau' }, sao: { x: 7.25, y: HC + 1.42, z: -0.8, yaw: 30 } },
      setup: [['call', 'song'], ['call', 'balo'], ['call', 'dat', { mang: 0, khi: 0, ngoi: 0, vay: 0, tap: 0 }], ['call', 'sang', 0, 0], ['call', 'matnuoc', 1, 2200], ['show', 'rua'], ['hide', 'catto']],
      cham: [{ goc: 't4.c1', at: 'dau', d: [0, 0.4, 0], tu: 2, den: 3 }, { goc: 't4.c2', at: [7.7, 2.42, -2.9], tu: 1, den: 2 }, { goc: 't4.c3', at: [10.1, 1.25, -3.4], tu: 0, den: 2 }],
      beats: [
        { goc: 't4.l1', do: [...NGOI, rua(R1, 5600), ...mat3(-16, -30), im('com', null), im('dau', null), ['delay', 2000, im('com', null, 'wave')]] },
        { goc: 't4.l2', focus: khung(8.95, HC + 1.02, -1.2, 3.7, 4, 0), do: [...NGOI, ['put', 'rua', R1.at(-1), [0, 90, 0], 0, 0], rua(R2, 3800), ...mat3(-10, -66), noi('com', null, 'gasp'), ['delay', 1700, noi('com', null, 'holdShow')], im('dau', null)] },
        { goc: 't4.l3', focus: khung(8.72, HC + 0.64, -0.35, 2.15, 2, 5), do: [...NGOI, ['fly', 'sao', [7.72, HC + 0.84, -0.72], [8.4, 1], 1.4], ['put', 'rua', R2.at(-1), [0, 200, 0], 0, 0], ...mat3(-66, -40), noi('dau', null), ['delay', 1500, noi('dau', null, 'holdShow')], im('com', null)] },
        { goc: 't4.l4', focus: khung(8.85, HC + 1.02, -1.3, 4.1, 4, -1), do: [...NGOI, ['fly', 'sao', [7.35, HC + 1.20, -0.85], [8.6, 0.8], 1.4], ['put', 'rua', R3[0], [0, 265, 0], 0, 0], ...mat3(-36, -24), noi('dau', null, 'pointAt'), im('com', null)],
          interactive: { type: 'slider', hint: '🐢 Kéo rùa ngoi lên thở', from: '🐢', to: '☀️', focus: khung(8.75, HC + 1.06, -1.4, 4.5, 4, -2), drive: [['xe', 'rua', R3]], goal: 0.97, steps: [{ at: 0.3, hint: '💪 Lên nữa nào, sắp tới rồi!', do: [im('com', null, 'clap')] }, { at: 0.75, do: [['call', 'dat', { vay: 1 }], ['call', 'phi', { at: 'rua', d: [0, 0.2, 0] }]] }], onDone: [im('com', null, 'cheer')], doneText: '☀️ Rùa tới mặt nước rồi!' } },
        { goc: 't4.l5', focus: khung(8.06, MN + 0.24, -3.1, 2.15, 0, 7), do: [...NGOI, ['call', 'matnuoc', 0, 500], ['light', 'golden', 1100], ['call', 'dat', { ngoi: 1, vay: 0 }], ['put', 'rua', [8.05, 2.52, -3.1], [-16, 26, 0], 0, 0], ['put', 'rua', [8.05, 2.90, -3.05], [-15, 26, 0], 1500, 0], ['delay', 1900, ['call', 'hoi', [8.36, 3.18, -2.36]]], ['delay', 1200, ['emit', 'ring', [8.05, MN + 0.03, -2.9], { ms: 2600, rate: 2 }]]] },
        { goc: 't4.l6', focus: khung(8.75, HC + 1.0, -1.1, 3.7, 2, 1), do: [...NGOI, ['light', 'bienchieu', 900], ['call', 'matnuoc', 1, 700], ['call', 'dat', { ngoi: 0, vay: 1 }], ['put', 'rua', R4[0], [30, 60, 0], 0, 0], rua(R4, 3000, { yaw: 24 }), ...mat3(-24, -30), im('com', null, 'wave'), ['delay', 1400, im('dau', null, 'wave')]] },
        { goc: 't4.l7', focus: khung(8.55, HC + 0.92, -0.8, 3.0, 4, 2), do: [...NGOI, ['light', 'bienchieu', 0], ['call', 'matnuoc', 1, 0], ['call', 'dat', { ngoi: 0, vay: 0 }], ['put', 'rua', R4.at(-1), [0, 24, 0], 0, 0], ['delay', 1600, rua(R5, 5200)], ...mat3(-30, -58), noi('com', null, 'wave'), ['delay', 1800, noi('com', null, 'cheer')]] },
      ] },
    // ═════ trang 5 · Vòm Ngắm
    { zone: 'c', light: 'bien', title: 'Vòm Ngắm', travelMs: 4800,
      camera: khung(13.9, HC + 1.22, -1.3, 6.3, 0, 3), close: khung(VX, HC + 0.8, -0.7, 3.4, 0, 5),
      startActors: { dau: { x: XV, y: san(XV), z: Z, yaw: 90, xe: 'xedau', duong: duong(8.95, XV) }, com: { x: XV - 0.45, z: Z, xe: 'xedau' }, sao: { x: 12.9, y: HC + 1.24, z: -1.15, yaw: 20 } },
      setup: [['call', 'song'], ['call', 'balo'], ['call', 'dat', { mang: 0, khi: 0, ngoi: 0, vay: 0, tap: 0 }], ['call', 'matnuoc', 1, 900], ['drop', 'com'], ['hide', 'densao'], ['call', 'sang', 0, 0]],
      cham: [{ goc: 't5.c1', at: [13.25, HC + 1.42, -3.9], tu: 2, den: 5 }, { goc: 't5.c2', at: [11.7, HC + 0.85, -3.9], tu: 0, den: 3 }, { goc: 't5.c3', at: 'com', d: [0, 0.42, 0], tu: 2, den: 4 }],
      beats: [
        { goc: 't5.l1', do: [['delay', 500, ['call', 'xuong2', 'dau', [13.35, 0.0], [14.2, 1.4]]], ['delay', 1000, ['call', 'xuong2', 'com', [12.25, 0.52], [13.4, 1.4]]], ['delay', 2100, ['walk', 'com', [13.72, -0.28], [14.2, 1.6], 1.5]], ['delay', 1700, ['walk', 'dau', [14.62, -0.55], [14.0, 1.4], 1.5]], ['fly', 'sao', [13.0, HC + 1.26, -1.2], [14, 1], 1.0]] },
        { goc: 't5.l2', focus: khung(14.2, HC + 0.98, -1.4, 5.0, 0, 3), do: [['call', 'xuong2', 'dau', [14.62, -0.55], [14.0, 1.4]], ['delay', 950, ['call', 'xuong2', 'com', [12.45, 0.46], [13.6, 1.4]]], ['delay', 1750, ['walk', 'com', [13.72, -0.28], [12.6, 1.4], 1.6]], ['walk', 'dau', [14.62, -0.55], [15.9, 1.2], 1.6]],
          interactive: { type: 'swipe', hint: '👋 Vuốt qua lại gọi đàn cá tới', strokes: 5, at: [14.2, HC + 1.72, -3.2], size: 190, focus: khung(14.2, HC + 1.02, -1.5, 5.2, 0, 3), each: [['call', 'goica'], ['call', 'phi', { at: [14.2, HC + 1.6, -3.3], d: [0, 0, 0] }]], onDone: [['call', 'dat', { tap: 1 }], im('com', [14.0, 1.4], 'cheer'), im('dau', [14.4, 1.4], 'clap')], doneText: '🐠 Cá đỏ, cá vàng, cá xanh tới rồi!' } },
        { goc: 't5.l3', focus: khung(13.85, HC + 0.60, -0.3, 2.1, 4, 5), do: [['call', 'dat', { tap: 1 }], ['call', 'xuong2', 'dau', [14.62, -0.55], [14.0, 1.4]], ['call', 'xuong2', 'com', [13.72, -0.28], [14.2, 1.6]], ['fly', 'sao', [12.95, HC + 0.92, -0.95], [13.9, 1.2], 1.6], noi('com', [13.9, 2.4], 'cheer'), ['call', 'nhunC'], im('dau', [13.9, 0.6])] },
        { goc: 't5.l4', focus: khung(14.35, HC + 0.58, -0.45, 2.2, -4, 6), do: [['fly', 'sao', [12.95, HC + 0.92, -0.95], [14.4, 1.0], 1.6], noi('dau', [14.0, 1.4], 'holdShow'), ['delay', 2100, noi('dau', [14.5, 2.4], 'cheer')], im('com', [14.4, 0.7])] },
        { goc: 't5.l5', focus: khung(14.05, HC + 0.82, -0.5, 2.8, 2, 4), do: [['fly', 'sao', [14.18, HC + 1.28, -0.62], [14.2, 2.0], 2.0], ['delay', 700, noi('sao', [14.2, 2.4], 'cheer')], ['emit', 'star', [14.18, HC + 1.55, -0.55], { ms: 1800, rate: 6, area: [0.3, 0.1, 0.1] }], im('com', [14.0, 2.4], 'cheer'), im('dau', [14.3, 2.4], 'cheer')] },
        { goc: 't5.l6', focus: khung(14.05, HC + 0.56, -0.35, 2.3, 0, 7), do: [['fly', 'sao', [12.98, HC + 0.96, -0.95], [13.8, 1], 1.8], ['walk', 'com', [13.88, -0.22], [14.6, 0.5], 1.2], noi('com', [14.7, 0.5], 'reachTouch'), ['delay', 1900, noi('com', [14.5, 1.2], 'holdShow')], im('dau', [14.0, 0.8])] },
        { goc: 't5.l7', focus: khung(14.02, HC + 0.52, -0.1, 1.72, -2, 4), do: [['fly', 'sao', [13.0, HC + 0.76, -0.66], [13.7, 1.8], 1.4], ['walk', 'com', [13.80, -0.14], [13.85, 3], 1.0], ['call', 'bando', 8], ['delay', 1300, ['call', 've', 8]], im('dau', [13.9, 1.0])] },
        { goc: 't5.l8', focus: khung(14.06, HC + 0.52, -0.1, 1.80, 0, 5), do: [['call', 'bando', 8, 'com', { moi: 1 }], noi('com', [13.8, 3], 'holdShow'), im('dau', [14.2, 1.4], 'clap'), ['fly', 'sao', [13.0, HC + 0.76, -0.66], [13.7, 1.8], 1.4]] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: khung(14.1, HC + 0.86, -0.4, 3.3, 0, 4), do: [['call', 'bando', 8, 'com', { moi: 1 }], im('dau', [14.5, 3])], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: khung(13.98, HC + 0.54, -0.1, 1.95, 0, 5), do: [['call', 'bando', 8, 'com', { moi: 1 }], im('dau', [14.4, 3], 'cheer'), ['fly', 'sao', [12.92, HC + 0.78, -0.72], [13.6, 1.9], 1.4], ['delay', 700, noi('sao', [13.5, 2.4], 'cheer')], ['call', 'phi', { at: [14.6, HC + 1.2, -0.9], d: [0, 0, 0] }]] },
      ] },
  ],
};
calls.goica = ({ world, now }) => { if (now) { S.tk.tap = 1; return; } const a = S.tk.tap || 0, b = Math.min(1, a + 0.25); S.tk.tap = a; world.tween(620, (k) => { S.tk.tap = Math.max(S.tk.tap, a + (b - a) * k); }); };
calls.nhunC = ({ run, now }) => { if (!now) run(['nhun', 'com', 0.10, 2, 800]); };
