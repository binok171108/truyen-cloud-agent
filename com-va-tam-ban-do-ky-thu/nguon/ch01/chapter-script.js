// Chương 1 · Tấm bản đồ trắng.  a: phòng gác của Cốm (x -12) · b: căn bếp (x 0) · c: cổng vòm hoa giấy, mặt tiền nhà Cốm (x 12)
// Bé kéo rèm cho nắng ùa vào, cởi nơ, trải cuộn giấy, xếp bốn hướng quanh la bàn, tìm hướng Đông, vuốt cho nét mực vẽ ngôi nhà.
const A = -12, B = 0, C = 12, R2D = 180 / Math.PI, muot = (t) => t * t * (3 - 2 * t), kep = (t) => Math.min(1, Math.max(0, t));
const khung = (x, y, z, dist, pitch = 6, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40, ...(up ? { up } : {}) });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face], sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
// ── phòng gác: số đo khớp src/nha_com.py
const CS = [A - 0.15, 1.56, -3.15], GIUONG = [A - 1.77, 0.47, -2.475], NGU = { x: A - 1.52, z: -2.44 }, NGOI = { x: A - 1.98, z: -2.42 }, BC = [A + 1.30, 0.57, -1.78], CUON = [BC[0] - 0.09, BC[1] + 0.004, BC[2] + 0.02];
const REM_MO = [['size', 'rem/trai', [0.30, 1, 1], 0], ['size', 'rem/phai', [0.30, 1, 1], 0], ['show', 'daivai'], ['glow', 'rem/trai', 0, 0], ['glow', 'rem/phai', 0, 0], ['turn', 'canhcua/trai', [0, 100, 0], 0], ['turn', 'canhcua/phai', [0, -100, 0], 0], ['call', 'nang', 2], ['call', 'bongsao', 0]];
// ── bếp: bảng dựng nghiêng 25 độ trên bàn; tren(u, v) = điểm trên mặt bảng (u ngang, v dọc tính từ mép dưới)
const TOP = 0.594, BZ = -1.10, NG = 25 / R2D, tren = (u, v, w = 0.020) => [B + u, TOP + v * Math.cos(NG) + w * Math.sin(NG), BZ - v * Math.sin(NG) + w * Math.cos(NG)], NGHIENG = [-25, 0, 0];
const THE = { thebac: [0, 0.635], thenam: [0, 0.080], thedong: [0.310, 0.33], thetay: [-0.310, 0.33] }, O = (k) => tren(...THE[k]), LB = { at: tren(0, 0.33, 0.012), rot: [65, 0, 0] };
const khay = (s, h) => { const v = h ? 0.245 : 0.085, z = -1.24; return [B + s * 0.70, TOP + v * Math.cos(NG) + 0.022 * Math.sin(NG), z - v * Math.sin(NG) + 0.022 * Math.cos(NG)]; };
const xep = (...ks) => ks.map((k) => ['put', k, O(k), NGHIENG, 0, 0]), DAT_LB = ['put', 'laban', LB.at, LB.rot, 0, 0];

const D = {};
// một tấm ánh sáng: bốn góc trong thế giới, ảnh vẽ bằng canvas, cộng sáng
const tam = (world, P4, ve, mau, cong = true) => {
  const app = pc.Application.getApplication(), dev = app.graphicsDevice, c = document.createElement('canvas'); c.width = 128; c.height = 128; ve(c.getContext('2d')); const t = new pc.Texture(dev, { width: 128, height: 128, format: pc.PIXELFORMAT_RGBA8, mipmaps: true }); t.setSource(c); t.addressU = t.addressV = pc.ADDRESS_CLAMP_TO_EDGE;
  const m = new pc.StandardMaterial(); m.useLighting = false; m.useFog = false; m.useTonemap = false; m.diffuse = new pc.Color(0, 0, 0); m.emissive = new pc.Color().fromString(mau); m.opacityMap = t; m.opacityMapChannel = 'a'; m.opacity = 0; m.blendType = cong ? pc.BLEND_ADDITIVEALPHA : pc.BLEND_NORMAL; m.depthWrite = false; m.cull = pc.CULLFACE_NONE; m.update();
  const g = new pc.Mesh(dev); g.setPositions(P4.flat()); g.setNormals(P4.flatMap(() => [0, 0, 1])); g.setUvs(0, [0, 1, 1, 1, 1, 0, 0, 0]); g.setIndices([0, 1, 2, 0, 2, 3]); g.update(); const mi = new pc.MeshInstance(g, m), e = new pc.Entity('Nang'); e.addComponent('render', { meshInstances: [mi], castShadows: false, receiveShadows: false }); world.root.addChild(e); e.__m = m; e.enabled = false; return e;
};
const dai = (g) => { const a = g.createImageData(128, 128); for (let y = 0; y < 128; y++) for (let x = 0; x < 128; x++) { const u = x / 127, v = y / 127, e = Math.min(1, Math.sin(Math.PI * u) * 1.6), k = 0.75 * Math.pow(1 - v, 0.9) + 0.05; a.data.set([255, 255, 255, 255 * e * k * Math.min(1, (1 - v) * 4, v * 30 + 0.2)], (y * 128 + x) * 4); } g.putImageData(a, 0, 0); };
const tron = (g) => { const r = g.createRadialGradient(64, 64, 4, 64, 64, 63); r.addColorStop(0, 'rgba(255,255,255,.95)'); r.addColorStop(0.55, 'rgba(255,255,255,.6)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 128, 128); };
const calls = {
  // phần chung lúc viết chương này quên gọi giaDinhDeo mỗi khung hình (shared/crowd.js), nên dang, nhun, lac không chạy. Nối lại ở đây; phần chung sửa rồi thì tự thôi
  va({ cast, run }) { if (!cast.__va) { cast.__va = 1; const cu = cast.update; let noi = null; import('../shared/deo.js').then((m) => fetch('../shared/crowd.js?v=4').then((r) => r.text()).then((t) => { if (!t.includes('giaDinhDeo(')) noi = m.giaDinhDeo; })); cast.update = (...q) => { const r = cu(...q); if (noi) noi(Object.values(cast.actors), q[0], q[1]); return r; }; } const a = cast.actors.com; if (window.__story?.getSceneIdx?.()) { a.__ngu = false; } },
  // giấy chưa có nét nào: giấu đường chấm và khung, giữ màu giấy kem ấm, viền sẫm và hai thanh cuộn của mẫu. Dịu bớt để nắng không làm cháy
  trang({ world }, on = 1) { const n = world.P.node('bando/giay'), t = world.P.node('bando/net'), c = on ? new pc.Color(1.04, 1.03, 1.0) : new pc.Color(1, 1, 1); if (t) t.enabled = !on; if (n) for (const r of n.findComponents('render')) for (const m of r.meshInstances) { if (m.material.__d0) m.material.__d0 = c.clone(); m.material.diffuse = c.clone(); m.material.update(); } },
  // nắng: 1 = chỉ lọt qua khe rèm, 2 = ùa vào phòng
  nang({ world, now }, k = 2, ms = 900) {
    if (!D.nang) { const [x, y, z] = CS, L = (a, b, c, d, f) => [[x + a, y - f, z + 0.16], [x + b, y + f, z + 0.16], [x + d, 0.10, -0.75], [x + c, 0.10, -1.0]];
      D.nang = [L(-0.60, -0.14, -0.15, 0.75, 0.30), L(-0.10, 0.22, 0.85, 1.45, 0.45), L(0.28, 0.60, 1.55, 2.25, 0.25)].map((p) => tam(world, p, dai, '#ffe6a8')); D.nang.push(tam(world, [[x - 0.30, 0.098, -0.62], [x + 1.30, 0.098, -0.62], [x + 1.10, 0.098, -2.05], [x - 0.35, 0.098, -2.05]], tron, '#ffe2a0')); D.muc = [0, 0, 0, 0]; }
    const den = k === 2 ? [0.24, 0.30, 0.22, 0.36] : k === 1 ? [0, 0.16, 0, 0.10] : [0, 0, 0, 0], tu = [...D.muc], me = D.nangT = {}; D.muc = den; const dat = (t) => D.nang.forEach((e, i) => { const o = tu[i] + (den[i] - tu[i]) * t; e.enabled = o > 0.004; e.__m.opacity = o; e.__m.update(); }); if (now || !ms) { dat(1); return; } world.tween(ms, (t) => { if (D.nangT === me) dat(muot(t)); });
  },
  // bóng ngôi sao in lên rèm khi Sao Ước gõ cửa
  bongsao({ world, now }, on = 1) {
    if (!D.bs) { const [x, y, z] = CS; D.bs = tam(world, [[x - 0.34, y - 0.36, z + 0.185], [x + 0.34, y - 0.36, z + 0.185], [x + 0.34, y + 0.32, z + 0.185], [x - 0.34, y + 0.32, z + 0.185]], (g) => { g.filter = 'blur(2.5px)'; g.fillStyle = 'rgba(255,255,255,1)'; g.lineJoin = 'round'; g.lineWidth = 14; g.strokeStyle = '#fff'; g.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 23 : 44, a = -Math.PI / 2 + i * Math.PI / 5; g.lineTo(64 + r * Math.cos(a), 64 + r * Math.sin(a)); } g.closePath(); g.fill(); g.stroke(); }, '#c07a2c', false); }
    const e = D.bs, me = D.bsT = {}, tu = e.__m.opacity, den = on ? 0.42 : 0, dat = (o) => { e.enabled = o > 0.01; e.__m.opacity = o; e.__m.update(); }; if (now) { dat(den); return; } world.tween(350, (t) => { if (D.bsT === me) dat(tu + (den - tu) * t); });
  },
  // Cộc, cộc, cộc: cánh cửa và rèm rung ba nhịp
  go({ world, run, later, now }) { if (now) return; [350, 850, 1350].forEach((t) => later(t, () => { const n = world.P.node('rem'), p = n.getLocalPosition().clone(), q = D.bs; run(['fx', [CS[0] + 0.05, CS[1] + 0.05, CS[2] + 0.3]]); world.tween(260, (k) => { const h = Math.sin(k * Math.PI * 3) * (1 - k); n.setLocalPosition(p.x, p.y, p.z + (k >= 1 ? 0 : Math.abs(h) * 0.035)); if (q) q.setPosition(h * 0.04, Math.abs(h) * 0.05, 0); if (k >= 1 && q) q.setPosition(0, 0, 0); }); })); },
  // Cốm ngủ nằm nghiêng (1), ngồi dậy trong chăn (2), 0 = dậy hẳn
  ngu({ cast, run, now }, k = 1) {
    const a = cast.actors.com; a.__ngu = k === 1; if (!D.mat) { D.mat = 1; pc.Application.getApplication().on('prerender', () => { const m = a.bones?.eyes; if (a.__ngu && m) { const s = m.e.getLocalScale(); m.e.setLocalScale(s.x, 0.10, s.z); } }); }
    const b = a.shadow?.render; if (b) b.enabled = !k; if (!k) { run(['dang', 'com', null, 0], true); return; }
    const p = k === 1 ? NGU : NGOI; cast.setActorImmediate('com', { ...p, yaw: k === 1 ? 0 : 38, pose: 'idle', ignoreCollisions: true }); run(['dang', 'com', k === 1 ? { s: [1, 1, 1], r: [0, 32, 87], y: 0.50 } : { s: [1, 1, 1], r: [0, 0, 0], y: 0.11 }, k === 1 || now ? 0 : 520], k === 1 || now);
  },
  // Cốm phóng khỏi giường
  day(ctx, to, face) { const a = ctx.cast.actors.com; calls.ngu(ctx, 0); ctx.run(['hide', 'chan/phong']); ctx.run(['show', 'chan/gon']); ctx.run(['call', 'nhay', 'com', to, face, 700, 0.34], ctx.now); a.__ngu = false; },
  // đung đưa mãi: bóng bay, xích đu. [[món, trục, độ, nhịp giây]]
  dua({ world }, ds) { const me = world.__dua = {}; world.tween(3e6, (k) => { if (world.__dua !== me) return; const t = k * 3000; ds.forEach(([key, truc, deg, T], i) => { const e = world.props[key]; if (!e?.enabled) return; const g = Math.sin(t * 2 * Math.PI / T + i * 1.7) * deg; e.setLocalEulerAngles(truc === 'x' ? g : 0, 0, truc === 'z' ? g : 0); }); }); },
  // bóng bác chim đeo kính bay xa dần ngoài cửa sổ
  cubay({ world, now }) { const e = world.props.chimcu, me = e.__anim = {}; if (now) { e.enabled = false; return; } e.enabled = true; e.__touched = true; const T = e.findByName('canhT'), P = e.findByName('canhP'), [x, y] = CS; world.tween(4200, (k) => { if (e.__anim !== me) return; const f = k * (0.55 + 0.45 * k), s = 1.35 - 0.92 * f; e.setPosition(x - 0.52 + 0.80 * f, y - 0.18 + 0.42 * f + Math.sin(k * 26) * 0.012, -3.52 - 0.66 * f); e.setLocalScale(s, s, s); e.setLocalEulerAngles(0, 28, 10); const v = Math.sin(k * 4.2 * 9) * 34; T?.setLocalEulerAngles(v, 0, 0); P?.setLocalEulerAngles(-v, 0, 0); if (k >= 1) e.enabled = false; }); },
  // lông chim chao qua chao lại rồi nằm trên bệ cửa sổ, giữa hai gối
  longroi({ world, now }) { const e = world.props.longchim, me = e.__anim = {}, D1 = [A + 0.06, 0.525, -2.86]; e.enabled = true; e.__touched = true; const dat = (k) => { const l = Math.sin(k * 11) * 0.26 * (1 - k); e.setPosition(CS[0] + 0.1 + (D1[0] - CS[0] - 0.1) * k + l, 1.45 + (D1[1] - 1.45) * k + Math.abs(l) * 0.25, -2.75 + (D1[2] + 2.75) * k); e.setLocalEulerAngles(-90 * Math.min(1, k * 1.3) + l * 90, 25 * k + l * 60, 0); if (k >= 1) e.setLocalEulerAngles(-90, 25, 0); }; if (now) { dat(1); return; } world.tween(3600, (k) => { if (e.__anim === me) dat(k); }); },
  // các nơi thoáng hiện lên bản đồ rồi tan đi. ds = số ô, ms = giữ bao lâu
  thoang({ world, run, later, now }, ds, ms = 1500, nhip = 220) { const N = (k) => `bando/d${String(k).padStart(2, '0')}`; for (const k of ds) run(['hide', N(k)]); if (now) return; ds.forEach((k, i) => { later(i * nhip, () => { run(['size', N(k), 1, 380, 0.05]); run(['emit', 'sparkle', N(k), { n: 4 }]); }); later(i * nhip + ms, () => { run(['size', N(k), 0.02, 360, 1]); later(380, () => run(['hide', N(k)])); }); }); },
  // cởi nơ: nơ tuột ra, nằm bên mép giấy
  coino({ run, now }) { run(['size', 'cuon/day', 0.02, now ? 0 : 300, 1]); run(['delay', 320, ['hide', 'cuon/day']], now); run(['move', 'cuon/no', [-0.155, -0.086, 0.15], now ? 0 : 620, [0, 0, 0]]); run(['turn', 'cuon/no', [0, -65, 0], now ? 0 : 620]); if (!now) { run(['emit', 'star', 'cuon/no', { n: 7 }]); } },
  // kim la bàn chao đảo rồi dừng ở hướng Bắc
  kim({ world, now }, ms = 2600, bien = 150) { const n = world.P.node('laban/kim'), me = n.__kim = {}, r = (n.__r0 ||= n.getLocalRotation().clone()), q = new pc.Quat(); if (now) { n.setLocalRotation(r); return; } world.tween(ms, (k) => { if (n.__kim !== me) return; const g = k >= 1 ? 0 : bien * Math.cos(k * 17) * Math.exp(-k * 4.2); q.setFromEulerAngles(0, g, 0); n.setLocalRotation(new pc.Quat().mul2(r, q)); }); },
  // mẹ ôm Cốm: hai người nghiêng vào nhau
  omnhau({ run, now }, on = 1) { const ms = now ? 0 : 480; if (!on) { run(['dang', 'me', null, ms]); run(['dang', 'com', null, ms]); return; } run(['dang', 'me', { s: [1, 1, 1], r: [9, 0, 0], y: 0 }, ms], now); run(['dang', 'com', { s: [1, 1, 1], r: [4, 0, 0], y: 0 }, ms], now); },
};
const DUA_A = ['call', 'dua', [['bonghong', 'z', 5, 3.4], ['bongtim', 'z', 6, 3.9]]], DUA_C = ['call', 'dua', [['xichdu', 'x', 13, 2.6]]];
const TRAI = [['hide', 'cuon/day'], ['move', 'cuon/no', [-0.155, -0.086, 0.15], 0], ['turn', 'cuon/no', [0, -65, 0], 0]];

export const CHAPTER_SCRIPT = {
  n: 1, id: 'com-ch01', v: 1, icon: '🗺️', cast: ['ba', 'me'], calls,
  props: {
    rem: { zone: 'a', at: [CS[0], 2.32, CS[2] + 0.12] }, daivai: { zone: 'a', at: [CS[0], 2.32, CS[2] + 0.12], hidden: true }, canhcua: { zone: 'a', at: [CS[0], CS[1], -3.21], glass: ['kinhtrai', 'kinhphai'] },
    chan: { zone: 'a', at: [GIUONG[0] + 0.16, GIUONG[1], GIUONG[2]], off: ['gon'] }, gaubong: { zone: 'a', at: [A - 1.20, GIUONG[1] + 0.02, -2.66], rot: [0, 16, 0] },
    bonghong: { zone: 'a', at: 'bongA' }, bongtim: { zone: 'a', at: 'bongB' }, longchim: { zone: 'a', at: [A + 0.06, 0.525, -2.86], rot: [-90, 25, 0], hidden: true, scale: 1.15 }, chimcu: { zone: 'a', at: [A - 0.6, 1.4, -3.55] },
    cuon: { zone: 'a', at: CUON, hidden: true, off: ['to'], hold: { socket: 'FRONT', offset: [0, -0.05, -0.12], euler: [0, 90, 0] } }, bando: { zone: 'a', at: CUON },
    am: { zone: 'b', at: [B - 1.56, 0.86, -2.68], rot: [0, 12, 0], scale: 0.95 }, dia3: { zone: 'b', at: [B + 0.72, TOP, -0.98], scale: 0.86 }, bang: { zone: 'b', at: [B, TOP, BZ], rot: NGHIENG }, laban: { zone: 'b', at: LB.at, rot: LB.rot, scale: 2.0, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.03, 0.24], euler: [58, 0, 0] } },
    thebac: { zone: 'b', at: khay(-1, 1), rot: NGHIENG }, thenam: { zone: 'b', at: khay(-1, 0), rot: NGHIENG }, thedong: { zone: 'b', at: khay(1, 1), rot: NGHIENG }, thetay: { zone: 'b', at: khay(1, 0), rot: NGHIENG }, muiten: { zone: 'b', at: tren(0.45, 0.33, 0.03), rot: NGHIENG, hidden: true },
    xichdu: { zone: 'c', at: [C + 2.10, 2.12, -1.95] },
  },
  dress: [], butterflies: [['Vang', C + 1.9, 1.0, -0.9, 0.5, 0.9], ['Hong', A + 3.4, 0.9, -0.9, 0.4, 0.8]],
  scenes: [
    { zone: 'a', light: 'dawn', title: 'Sáng Chủ nhật',
      camera: { target: [A - 0.05, 1.50, -1.3], yaw: 0, pitch: 4, dist: 6.4, fov: 41 }, close: { target: [A - 0.7, 1.1, -2.0], yaw: 0, pitch: 6, dist: 4.0, fov: 41 },
      startActors: { com: { x: A - 1.18, z: -1.42, yaw: 0 }, sao: { x: CS[0], y: 1.36, z: -3.66, yaw: 0 } },
      setup: [['call', 'va'], ['size', 'chan/phong', [1, 1.35, 1], 0], ['call', 'ngu', 1], ['call', 'nang', 1, 0], ['call', 'bongsao', 0], ['glow', 'rem/trai', 0.20, 0], ['glow', 'rem/phai', 0.20, 0], DUA_A],
      cham: [{ goc: 't1.c1', at: 'giuong', d: [0.25, 0.22, 0.3], tu: 3 }, { goc: 't1.c2', at: 'gaubong', d: [0, 0.30, 0], tu: 2 }, { goc: 't1.c3', at: 'bonghong', d: [0, 1.0, 0], tu: 2 }, { goc: 't1.c4', at: 'longchim', d: [0, 0.10, 0], tu: 4 }],
      beats: [
        { goc: 't1.l1', do: [['emit', 'light', [A - 0.1, 1.3, -2.6], { ms: 5000, rate: 5, area: [0.8, 0.5, 0.3] }]] },
        { goc: 't1.l2', focus: khung(A - 0.86, 1.10, -2.7, 3.5, 5, 3), do: [['call', 'bongsao', 1], ['call', 'go']],
          interactive: { type: 'swipe', at: [CS[0], CS[1] - 0.20, CS[2] + 0.2], size: 170, need: 760, hint: '👆 Kéo rèm sang hai bên nhé!', doneText: '☀️ Nắng ùa vào rồi!', focus: khung(A - 0.84, 1.08, -2.7, 3.4, 5, 0),
            drive: [['size', 'rem/trai', [0.30, 1, 1], [1, 1, 1]], ['size', 'rem/phai', [0.30, 1, 1], [1, 1, 1]]], steps: [{ at: 0.12, do: [['call', 'bongsao', 0], ['pose', 'sao', 'wave', [CS[0], 2]]] }, { at: 0.5, do: [['call', 'nang', 2, 1400], ['light', 'morning', 1500]] }],
            onDone: [['call', 'bongsao', 0], ['light', 'morning', 900], ['call', 'nang', 2], ['show', 'daivai'], ['glow', 'rem/trai', 0, 300], ['glow', 'rem/phai', 0, 300], ['turn', 'canhcua/trai', [0, 100, 0], 900], ['turn', 'canhcua/phai', [0, -100, 0], 900], ['emit', 'light', CS, { ms: 1800, rate: 14, area: [0.6, 0.5, 0.2] }], ['pose', 'sao', 'cheer', [CS[0], 2]]] } },
        { goc: 't1.l3', focus: khung(A - 1.05, 1.12, -2.3, 2.75, 7, -4), do: [...REM_MO, ['light', 'morning', 300], ['hold', 'sao', 'cuon'], ['fly', 'sao', [CS[0], 1.40, -2.55], [A - 1.2, -1.0], 1.9], ['delay', 900, ['fly', 'sao', [A - 0.48, 1.12, -1.80], [A - 1.3, -0.6], 1.5]], ['delay', 1700, noi('sao', [A - 1.35, -0.4], 'cheer')], ['delay', 1300, ['call', 'ngu', 2]], ['delay', 1900, im('com', [A - 1.35, -0.6], 'cheer')]] },
        { goc: 't1.l4', focus: khung(A - 0.80, 0.86, -1.5, 2.55, 6, 5), do: [['fly', 'sao', [A - 0.42, 1.02, -1.62], [A - 0.9, 0.2], 1.6], ['call', 'day', [A - 1.18, -1.42], [A - 0.6, 0.2]], ['delay', 850, noi('com', [A - 0.72, 0.0], 'cheer')], ['delay', 2300, noi('com', [A - 0.62, -0.2], 'reachTouch')], ['delay', 1400, ['call', 'longroi']]] },
        { goc: 't1.l5', focus: khung(A - 0.52, 1.00, -2.0, 2.85, 4, -3), do: [['call', 'longroi'], ['fly', 'sao', [A - 0.42, 0.90, -1.60], [A - 0.45, 0.6], 1.4], noi('sao', [A - 0.35, 0.8], 'pointAt'), ['delay', 400, ['call', 'cubay']], im('com', [A - 0.45, -0.45], 'gasp')] },
        { goc: 't1.l6', focus: khung(A - 0.98, 0.84, -1.4, 1.85, 5, 8), do: [['drop', 'sao'], ['hold', 'com', 'cuon'], noi('com', [A - 0.55, 0.3], 'holdShow'), ['nhun', 'com', 0.03, 1, 400], ['face', 'sao', [A - 1.0, -0.4]]] },
        { goc: 't1.l7', focus: khung(A - 0.72, 0.98, -1.6, 2.05, 4, -4), do: [['hold', 'com', 'cuon'], im('com', [A - 0.45, 0.4], 'holdShow'), noi('sao', [A - 0.55, 1.0], 'gasp'), ['delay', 1100, noi('sao', [A - 0.6, 1.0], 'wave')], ['delay', 300, ['emit', 'star', { at: 'sao', d: [0, 0.35, 0.1] }, { n: 8 }]], ['call', 'lac', 'sao', { deg: 9, hz: 1.4, ms: 2600 }]] },
      ] },
    { zone: 'a', light: 'morning', title: 'Tấm bản đồ trắng tinh', travelMs: 2400,
      camera: { target: [A + 1.05, 1.05, -1.75], yaw: -14, pitch: 10, dist: 4.3, fov: 41 }, close: { target: [A + 0.8, 0.9, -1.7], yaw: -8, pitch: 8, dist: 3.2, fov: 41 },
      startActors: { com: { x: A + 0.36, z: -1.72, yaw: 58 }, sao: { x: A + 1.62, y: 1.06, z: -2.28, yaw: -22 } },
      setup: [['call', 'va'], ...REM_MO, ['hide', 'chan/phong'], ['show', 'chan/gon'], ['put', 'cuon', CUON, [0, 0, 0], 0, 0], ['show', 'cuon/ong'], ['show', 'longchim'], ['call', 'longroi'], DUA_A],
      cham: [{ goc: 't2.c1', at: 'gaubong', d: [0, 0.30, 0], tu: 0 }, { goc: 't2.c2', at: 'bongtim', d: [0, 1.0, 0], tu: 0 }, { goc: 't2.c3', at: 'giasach', d: [0.1, -0.35, 0.2], tu: 0 }],
      beats: [
        { goc: 't2.l1', do: [im('com', [A + 1.2, -1.2], 'reachTouch'), ['face', 'sao', [A + 1.1, -0.4]]],
          interactive: { type: 'tap', targets: [{ at: 'cuon/no', size: 84, do: [['call', 'coino']] }], hint: '👆 Chạm vào chiếc nơ!', focus: khung(BC[0] - 0.16, 0.76, -1.72, 1.75, 30, -8),
            next: { type: 'slider', from: '📜', to: '🗺️', hint: '👆 Kéo cho cuộn giấy trải ra!', doneText: '✨ Trải phẳng rồi!', focus: khung(BC[0] - 0.05, 0.72, -1.72, 1.75, 34, -6),
              drive: [['size', 'cuon/to', [1, 1, 1], [0.02, 1, 1]], ['move', 'cuon/ong', [0.60, -0.029, 0], [0, 0, 0]], ['turn', 'cuon/ong', [0, 0, -900], [0, 0, 0]], ['size', 'cuon/ong', [0.42, 0.42, 1], [1, 1, 1]]], onDone: [['emit', 'sparkle', { at: 'ban_com', d: [0, 0.05, 0] }, { ms: 1200, rate: 14, area: [0.3, 0.03, 0.2] }], ['pose', 'com', 'gasp', [A + 1.3, -1.0]]] } } },
        { goc: 't2.l2', focus: khung(A + 0.36, 0.63, -1.1, 1.75, 6, 3), do: [...TRAI, ['hide', 'cuon/to'], ['hide', 'cuon/ong'], ['walk', 'com', [A + 0.26, -1.18], [A + 0.36, 2], 1.6], ['call', 'bando', 1, 'com', { mat: [A + 0.36, 2] }], ['call', 'trang'], ['delay', 500, noi('com', [A + 0.36, 2], 'holdShow')], ['fly', 'sao', [A + 0.98, 0.74, -1.32], [A + 0.5, 0.4], 1.4]] },
        { goc: 't2.l3', focus: khung(A + 0.62, 0.68, -1.2, 1.95, 5, -5), do: [['call', 'bando', 1], ['call', 'trang'], ['fly', 'sao', [A + 1.0, 0.82, -1.28], [A + 0.70, 1.2], 1.4], noi('sao', [A + 0.70, 1.2], 'cheer'), ['delay', 1200, noi('sao', [A + 0.42, 0.6], 'pointAt')], im('com', [A + 0.6, 1.4], 'holdShow'), ['emit', 'sparkle', 'bando', { ms: 2200, rate: 12, area: [0.28, 0.2, 0.03] }]] },
        { goc: 't2.l4', focus: khung(A + 0.34, 0.57, -1.0, 1.52, 6, 2), do: [['call', 'bando', 1], ['call', 'trang'], ['fly', 'sao', [A + 0.95, 0.62, -1.24], [A + 0.5, 0.6], 1.4], ['delay', 500, noi('sao', [A + 0.42, 0.6], 'pointAt')], im('com', [A + 0.36, 2], 'holdShow'), ['delay', 1300, ['call', 'thoang', [2, 3, 5], 1700, 380]]] },
        { goc: 't2.l5', focus: khung(A + 0.32, 0.61, -1.0, 1.72, 6, -4), do: [['call', 'bando', 1], ['call', 'trang'], noi('com', [A + 0.30, 2], 'holdShow'), ['nhun', 'com', 0.06, 3, 1200], ['delay', 500, ['call', 'thoang', [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 1500, 110]], ['fly', 'sao', [A + 0.98, 0.72, -1.30], [A + 0.6, 1.0], 1.4], ['delay', 500, im('sao', [A + 0.6, 1.0], 'cheer')]] },
        { goc: 't2.l6', focus: khung(A + 0.22, 0.61, -1.1, 1.70, 5, 10), do: [['call', 'bando', 1], ['call', 'trang'], noi('com', [A - 0.5, 0.6], 'holdShow'), ['delay', 1300, noi('com', [A + 0.9, 0.7], 'holdShow')], ['fly', 'sao', [A + 0.90, 0.72, -1.42], [A + 0.55, 0.2], 1.4]] },
        { goc: 't2.l7', focus: khung(A + 0.75, 0.71, -1.0, 2.1, 5, -6), do: [['call', 'bando', 1], ['call', 'trang'], ['fly', 'sao', [A + 1.10, 0.88, -1.12], [A + 1.4, 0.8], 1.4], ['delay', 700, noi('sao', [A + 1.7, 0.8], 'pointAt')], im('com', [A + 1.1, 0.6], 'holdShow')] },
      ] },
    { zone: 'b', light: 'day', title: 'Chiếc la bàn của ba', travelMs: 5200, carry: ['bando'],
      camera: { target: [B - 0.05, 1.42, -1.3], yaw: 0, pitch: 5, dist: 6.3, fov: 41 }, close: { target: [B, 0.95, -1.4], yaw: 0, pitch: 7, dist: 3.6, fov: 41 },
      startActors: { com: { x: B + 1.22, z: -1.24, yaw: -30 }, ba: { x: B - 1.20, z: -1.17, yaw: 40 }, me: { x: B + 1.02, z: -2.16, yaw: 160 }, sao: { x: B + 1.80, y: 1.22, z: -0.42, yaw: -25 } },
      setup: [['call', 'va'], ['call', 'bando', 1], ['call', 'trang'], ['emit', 'steam', { at: 'am', d: [0.17, 0.16, 0] }, { loop: true, rate: 5, area: [0.02, 0.01, 0.02] }]],
      cham: [{ goc: 't3.c1', at: 'am', d: [0, 0.25, 0.1], tu: 0, den: 1 }, { goc: 't3.c2', at: 'dia3', d: [0, 0.16, 0], tu: 0 }, { goc: 't3.c3', at: [B + 2.03, 1.15, -2.4], tu: 0 }],
      beats: [
        { goc: 't3.l1', do: [['delay', 4600, ['fly', 'sao', [B + 1.72, 1.22, -1.72], [B + 1.2, 0.2], 1.3]], im('ba', [B + 1.0, -1.0], 'wave'), ['delay', 900, im('me', [B + 0.7, 0.6])]] },
        { goc: 't3.l2', focus: khung(B + 0.62, 0.80, -1.4, 2.7, 5, 8), do: [['call', 'bando', 1], ['call', 'trang'], noi('com', [B + 0.55, -0.3], 'holdShow'), im('ba', 'com'), im('me', [B + 0.9, 0.6])] },
        { goc: 't3.l3', focus: khung(B - 0.94, 0.90, -1.3, 2.05, 5, 6), do: [['hold', 'ba', 'laban'], noi('ba', [B - 0.35, 0.6], 'holdShow'), ['delay', 400, ['emit', 'sparkle', 'laban', { ms: 1400, rate: 10, area: [0.15, 0.1, 0.05] }]], im('com', 'ba', 'holdShow')] },
        { goc: 't3.l4', focus: khung(B - 0.05, 0.98, -1.2, 2.1, 9, 0), do: [['drop', 'ba'], ['put', 'laban', LB.at, LB.rot, 700, 0.12], ['delay', 720, ['call', 'kim']], ['delay', 3300, ['fx', tren(0, 0.52, 0.05)]], noi('ba', [B + 0.05, -1.2], 'pointAt'), im('com', [B + 0.2, -0.9], 'holdShow')] },
        { goc: 't3.l5', focus: khung(B - 0.12, 0.99, -1.2, 2.0, 9, 0), do: [DAT_LB, noi('ba', [B, -1.0], 'pointAt'), im('com', [B + 0.2, -0.9], 'holdShow')],
          interactive: { type: 'drag', hint: '👆 Đặt Bắc lên trên, Nam ở dưới', doneText: '🧭 Trên Bắc, dưới Nam!', focus: { ...khung(B - 0.12, 0.96, -1.2, 1.78, 9, 0), doc: { target: [B - 0.22, 0.96, -1.2], dist: 1.38 } }, items: [{ prop: 'thebac', to: O('thebac'), rot: NGHIENG, rot0: NGHIENG, snap: 30, size: 62, goalSize: 56, do: [['fx', O('thebac')]] }, { prop: 'thenam', to: O('thenam'), rot: NGHIENG, rot0: NGHIENG, snap: 30, size: 62, goalSize: 56, do: [['fx', O('thenam')]] }], onDone: [['pose', 'ba', 'clap', [B + 0.2, 0.6]]] } },
        { goc: 't3.l6', focus: khung(B - 0.04, 0.99, -1.2, 2.0, 9, 0), do: [DAT_LB, ...xep('thebac', 'thenam'), noi('ba', [B + 0.1, 0.6], 'wave')],
          interactive: { type: 'drag', hint: '👆 Đông bên phải, Tây bên trái', doneText: '🧭 Đủ bốn hướng rồi!', focus: { ...khung(B - 0.04, 0.96, -1.2, 1.78, 9, 0), doc: { target: [B + 0.20, 0.96, -1.2], dist: 1.38 } }, items: [{ prop: 'thedong', to: O('thedong'), rot: NGHIENG, rot0: NGHIENG, snap: 30, size: 62, goalSize: 56, do: [['fx', O('thedong')]] }, { prop: 'thetay', to: O('thetay'), rot: NGHIENG, rot0: NGHIENG, snap: 30, size: 62, goalSize: 56, do: [['fx', O('thetay')]] }], onDone: [['pose', 'ba', 'clap', [B + 0.2, 0.6]], ['emit', 'star', LB.at, { n: 10 }]] } },
        { goc: 't3.l7', focus: khung(B - 0.25, 1.05, -1.5, 2.2, 7, 4), do: [DAT_LB, ...xep('thebac', 'thenam', 'thedong', 'thetay'), noi('ba', [B + 1.2, -0.6], 'pointAt')],
          interactive: { type: 'tap', hint: '👆 Nhà Én hướng nào? Chạm thẻ nhé!', doneText: '🏠 Đúng rồi, hướng Đông!', focus: khung(B, 0.96, -1.2, 1.78, 9, 0), targets: [{ at: 'thedong', size: 70, do: [['show', 'muiten'], ['size', 'muiten', 1, 420, 0.05], ['glow', 'thedong', 0.30, 500], ['fx', 'thedong']] }, ...['thebac', 'thenam', 'thetay'].map((k) => ({ at: k, size: 70, sai: true, do: [['rung', k, 500]] }))], onDone: [['move', 'muiten', [0.10, 0, 0], 700, [0, 0, 0]]] } },
        { goc: 't3.l8', focus: khung(B + 1.16, 0.70, -1.2, 2.0, 5, -12), do: [['show', 'muiten'], ['size', 'muiten', 1, 0], ['call', 'bando', 1], ['call', 'trang'], noi('com', [B + 1.35, 1.0], 'holdShow'), ['nhun', 'com', 0.10, 3, 1100], ['delay', 1500, noi('com', [B + 2.6, 0.2], 'holdShow')], im('sao', [B + 1.5, 0.6], 'cheer')] },
        { goc: 't3.l9', focus: khung(B + 1.45, 0.98, -0.9, 4.5, 6, -3), do: [['walk', 'com', [B + 2.95, 0.34], [B + 4.3, 1.5], 3.7], ['delay', 200, ['emit', 'dust', [B + 1.7, 0.08, -0.5], { ms: 1000, rate: 14, area: [0.4, 0.02, 0.2] }]], ['delay', 500, ['fly', 'sao', [B + 3.5, 1.2, -0.1], [B + 4.1, 1.5], 2.9]], im('me', [B + 2.0, -0.4], 'gasp'), ['delay', 900, im('me', [B + 1.9, 0.6], 'wave')], im('ba', [B + 2.4, 0.2], 'gasp')] },
      ] },
    { zone: 'c', light: 'day', title: 'Nhớ báo mẹ nhé', travelMs: 5200,
      camera: { target: [C - 0.05, 1.45, -1.0], yaw: 0, pitch: 4, dist: 6.5, fov: 41 }, close: { target: [C + 0.4, 0.95, -0.6], yaw: 0, pitch: 6, dist: 3.6, fov: 41 },
      startActors: { com: { x: C + 0.92, z: 0.10, yaw: 60 }, sao: { x: C + 1.62, y: 0.98, z: -0.05, yaw: -20 } },
      setup: [['call', 'va'], DUA_C],
      cham: [{ goc: 't4.c1', at: 'me', d: [0, 1.3, 0], tu: 2 }, { goc: 't4.c2', at: [C + 3.2, 2.0, -2.0], tu: 0 }, { goc: 't4.c3', at: 'sao', d: [0, 0.42, 0], tu: 0 }],
      beats: [
        { goc: 't4.l1', do: [['enter', 'me', [C + 0.2, -4.35], [C + 0.2, 0]], ['delay', 500, ['walk', 'me', [C + 0.2, -2.30], [C + 0.7, 0.4], 1.5, 'wave']], im('com', [C + 2.4, 0.7], 'gasp'), ['delay', 1500, im('com', [C + 0.2, 1.2], 'gasp')]] },
        { goc: 't4.l2', focus: khung(C + 0.32, 1.02, -2.0, 2.9, 5, 0), do: [['walk', 'me', [C + 0.2, -2.05], [C + 0.5, 0.6], 1.5, 'wave'], ['delay', 700, noi('me', [C + 0.45, 1.0], 'wave')], ['face', 'com', [C + 0.4, -1.4]]] },
        { goc: 't4.l3', focus: khung(C + 1.28, 0.94, 0.0, 2.0, 5, 5), do: [noi('sao', [C + 1.2, 1.2], 'pointAt'), im('com', [C + 1.5, 0.9]), ['walk', 'me', [C + 0.2, -1.35], [C + 0.7, 0.4], 1.3]] },
        { goc: 't4.l4', focus: khung(C + 0.86, 0.78, 0.05, 1.7, 5, 6), do: [noi('com', [C + 0.95, 1.6], 'gasp'), ['delay', 1300, noi('com', [C + 0.45, 0.7], 'clap')], ['walk', 'me', [C + 0.06, -0.62], [C + 0.7, 0.3], 1.3], im('sao', [C + 1.15, 1.3])] },
        { goc: 't4.l5', focus: khung(C + 0.46, 0.98, -0.1, 2.35, 5, 3), do: [['walk', 'me', [C + 0.10, -0.16], [C + 0.75, 0.45], 1.4], noi('com', [C + 0.45, 0.75], 'pointAt'), im('sao', [C + 1.1, 1.4])] },
        { goc: 't4.l6', focus: khung(C + 0.46, 0.94, -0.05, 1.95, 4, 12), do: [['walk', 'me', [C + 0.10, -0.16], [C + 0.60, 0.7], 1.4], ['delay', 200, noi('me', [C + 0.60, 0.7], 'pointAt')], ['delay', 1700, noi('me', [C + 0.50, 0.9])], im('com', [C + 0.40, 0.75])] },
        { goc: 't4.l7', focus: khung(C + 0.74, 0.80, 0.05, 1.75, 5, -4), do: [noi('com', [C + 0.55, 0.9], 'cheer'), ['nhun', 'com', 0.04, 2, 700], im('me', [C + 0.7, 0.5])] },
        { goc: 't4.l8', focus: khung(C + 0.36, 0.92, 0.0, 2.2, 5, 0), do: [['walk', 'com', [C + 0.60, 0.02], 'me', 1.5], ['delay', 500, ['pose', 'com', 'bendPull', 'me']], ['delay', 420, ['pose', 'me', 'bendPull', 'com']], ['delay', 650, ['call', 'omnhau', 1]], ['delay', 900, ['emit', 'hearts', [C + 0.36, 1.25, 0.1], { ms: 1600, rate: 4, area: [0.25, 0.08, 0.05] }]], ['delay', 3000, ['call', 'omnhau', 0]], ['delay', 3300, ['walk', 'com', [C + 1.02, 0.16], [C + 0.7, 1.4], 1.4, 'wave']], ['delay', 3400, im('me', [C + 0.55, 1.2], 'wave')]] },
        { goc: 't4.l9', focus: khung(C + 0.98, 0.67, 0.2, 2.25, 6, 0), do: [['call', 'omnhau', 0], ['walk', 'com', [C + 1.02, 0.16], [C + 0.98, 2.4], 1.4], ['call', 'bando', 1, 'com', { mat: [C + 0.98, 2.4] }], ['call', 'trang'], ['delay', 500, im('com', [C + 0.98, 2.4], 'holdShow')], ['emit', 'sparkle', 'bando', { ms: 3200, rate: 18, area: [0.3, 0.22, 0.04] }], ['walk', 'me', [C + 0.02, -1.45], [C + 0.55, 0.6], 1.4, 'wave'], ['fly', 'sao', [C + 1.66, 0.84, -0.02], [C + 1.3, 1.0], 1.4], ['delay', 500, im('sao', [C + 1.3, 1.0], 'gasp')]] },
        { goc: 't4.l10', focus: khung(C + 1.26, 0.54, 0.3, 1.66, 4, 0), do: [['call', 'bando', 1, 'com', { mat: [C + 0.98, 2.4] }], ['call', 'trang'], ['walk', 'me', [C + 0.02, -1.45], [C + 0.55, 0.6], 1.4, 'wave'], ['fly', 'sao', [C + 1.66, 0.62, -0.02], [C + 1.3, 1.0], 1.4], im('com', [C + 0.98, 2.4], 'holdShow')],
          interactive: { type: 'swipe', at: 'bando', size: 180, need: 720, hint: '👆 Vuốt cho nét mực hiện ra!', doneText: '🏠 Ngôi nhà của Cốm!', drive: [['size', 'bando/d01', [1, 1, 1], [0.05, 0.05, 1]]], during: [['emit', 'sparkle', 'bando/d01', { n: 3 }]], onDone: [['call', 've', 1, 500], ['call', 'trang', 0], ['emit', 'star', 'bando/d01', { n: 10 }]] } },
        { goc: 't4.l11', focus: khung(C + 1.28, 0.62, 0.15, 1.98, 5, 4), do: [['call', 'bando', 1, 'com', { moi: 1, mat: [C + 1.0, 2.4] }], ['call', 'trang', 0], ['fly', 'sao', [C + 1.68, 0.80, -0.02], [C + 1.3, 1.0], 1.4], ['delay', 400, noi('sao', [C + 1.2, 1.0], 'pointAt')], ['delay', 1400, noi('sao', [C + 1.35, 1.4], 'cheer')], im('com', [C + 1.15, 2.0], 'holdShow'), ['walk', 'me', [C + 0.02, -1.45], [C + 0.55, 0.6], 1.4, 'clap']] },
        { goc: 't4.l12', focus: khung(C + 1.30, 0.74, 0.1, 2.9, 5, 0), do: [['call', 'bando', 1, 'com', { moi: 1, mat: [C + 1.3, 1.6] }], ['call', 'trang', 0], noi('com', [C + 1.4, 1.6], 'holdShow'), ['nhun', 'com', 0.10, 2, 800], ['delay', 1300, ['walk', 'com', [C + 1.56, 0.62], [C + 1.95, 2.4], 1.5]], ['delay', 2000, noi('com', [C + 1.95, 2.4], 'holdShow')], ['delay', 1100, ['fly', 'sao', [C + 2.26, 0.98, 0.30], [C + 2.5, 2.6], 1.4]], ['delay', 1700, noi('sao', [C + 2.5, 2.6], 'cheer')], ['delay', 600, im('me', [C + 0.9, 0.6], 'wave')]] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: khung(C + 1.35, 0.80, 0.2, 3.0, 5, 0), do: [im('com', [C + 1.6, 2.6], 'holdShow'), im('sao', [C + 2.4, 1.6], 'wave')], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: khung(C + 1.60, 0.56, 0.67, 1.82, 6, 3), do: [['call', 'bando', 1, 'com', { moi: 1, mat: [C + 1.60, 2.8] }], ['call', 'trang', 0], im('com', [C + 1.60, 2.8], 'holdShow'), ['emit', 'star', 'bando/d01', { n: 10 }], ['fly', 'sao', [C + 2.28, 0.72, 0.42], [C + 2.0, 2.0], 1.4], ['delay', 500, im('sao', [C + 2.0, 2.0], 'cheer')]] },
      ] },
  ],
};
