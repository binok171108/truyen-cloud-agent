// Chương 2 · Đám mây bụi khổng lồ.  Cầu kính giữa vũ trụ.  a: bến đỗ máy, đường ray sao (x -12) · b: ban công tròn có vòng cung sao (x 0) · c: dòng đá bay, trụ pha lê (x 12)
// Đám mây, Mặt Trời, vành bụi, tám hành tinh cùng nằm ở một chỗ SUN cách cầu 62 m, đúng cỡ thật: đứng đâu trên cầu cũng thấy cùng một vật.
// Bé làm: xoay cho đám mây cuộn và dồn lại · vuốt nén phần giữa cho tới lúc bừng sáng · kéo bụi rồi sỏi dính vào nhau thành quả cầu · dẫn Trái Đất đi một vòng quanh Mặt Trời.
import { doChung, bongDat, bongMo, bongThu, congMo, congDong, kimQuay, maySang, ghiVo, catVo, banDo, khungChan as chan } from '../shared/traidat.js?v=3';
const A = -12, B = 0, C = 12, SUN = [8, 4, -62], NGHIENG = [28, 0, -8], XOAY = [43, 0, -10], XA1 = [38, 14, -112], R3 = 21.0;
const khung = (x, y, z, dist, pitch = 5, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 41, up: up ?? 0.06 });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const CO = [1.72, 1.30, 1.12], BA = [A - 0.3, -0.45], BB = [B - 1.3, -0.55], BC = [C - 1.45, -0.5], BD = [C - 1.5, -0.5];
const MAY = [A - 2.85, 0.02, -3.05];
// ── chỗ trên đường đi quanh Mặt Trời: bán kính R, góc g độ (-90 là gần cầu nhất, tăng là đi ngược chiều kim đồng hồ nhìn từ trên)
const quy = (R, g, dy = 0) => { const a = g * Math.PI / 180, x = R * Math.cos(a), z = -R * Math.sin(a), p = NGHIENG[0] * Math.PI / 180, q = NGHIENG[2] * Math.PI / 180, y1 = dy - z * Math.sin(p), z1 = z * Math.cos(p); return [SUN[0] + x * Math.cos(q) - y1 * Math.sin(q), SUN[1] + x * Math.sin(q) + y1 * Math.cos(q), SUN[2] + z1]; };
const mayDat = (den, s, n) => [['show', 'may'], ['put', 'may', den, XOAY, 0, 0], ['size', 'may', s, 0], ['size', 'may/dk', n, 0]];
const troi = (k = 1) => [['show', 'mattroi'], ['put', 'mattroi', SUN, [0, 0, 0], 0, 0], ['size', 'mattroi', k, 0], ['glow', 'mattroi/cau', 0.34, 0, 0.34, '#ffdc9a'], ['glow', 'mattroi/lua', 0.3, 0, 0.3, '#ffcf8a']];
const vanh = (k = 1) => [['show', 'dia'], ['put', 'dia', SUN, NGHIENG, 0, 0], ['size', 'dia', k, 0]];
const PS = [1, 2, 3, 4, 5, 6, 7, 8], tinh = (q = true) => [['show', 'hetinh'], ['put', 'hetinh', SUN, NGHIENG, 0, 0], ...PS.flatMap((k) => [['show', `hetinh/p${k}`], ['size', `hetinh/p${k}`, 1, 0]]), [q ? 'show' : 'hide', 'hetinh/quy'], ['call', 'sap']];
// ── quả cầu đá đang vón, lơ lửng sau lan can
const NQ = [C + 1.4, 1.16, -2.35], BUI = [[C + 0.62, 1.56, -2.35], [C + 2.18, 1.58, -2.35], [C + 2.0, 0.72, -2.35]], SOI = [[C + 0.72, 0.80, -2.35], [C + 2.3, 1.10, -2.35], [C + 1.42, 1.84, -2.35]], T1 = [C + 2.95, 1.75, -3.3], T2 = [C + 0.55, 1.95, -3.6];
const rai = () => [1, 2, 3].flatMap((k) => [['put', `bui${k}`, BUI[k - 1], [0, k * 40, 0], 0, 0], ['put', `soi${k}`, SOI[k - 1], [0, k * 70, 0], 0, 0], ['show', `bui${k}`], ['show', `soi${k}`], ['size', `bui${k}`, 1, 0], ['size', `soi${k}`, 1, 0]]);
const CUC = ['hat', 'g1', 'g2', 'g3', 'd1', 'd2', 'd3'];
const quaBat = () => [['show', 'qua'], ['put', 'qua', NQ, [0, 0, 0], 0, 0], ['size', 'qua', 1, 0], ['show', 'qua/hat'], ...CUC.slice(1).map((n) => ['hide', `qua/${n}`]), ['hide', 'qua/tron']];
const quaVon = () => [['show', 'qua'], ['put', 'qua', NQ, [0, 0, 0], 0, 0], ['size', 'qua', 1.42, 0], ...CUC.map((n) => ['show', `qua/${n}`]), ['hide', 'qua/tron'], ...[1, 2, 3].flatMap((k) => [['hide', `bui${k}`], ['hide', `soi${k}`]])];
const quaTron = (k = 1) => [['show', 'qua'], ['put', 'qua', NQ, [0, 0, 0], 0, 0], ['size', 'qua', k, 0], ...CUC.map((n) => ['hide', `qua/${n}`]), ['show', 'qua/tron'], ['size', 'qua/tron', 1, 0]];
const dinh = (item, node, k0, k1, mau) => [['hide', item], ['show', `qua/${node}`], ['size', `qua/${node}`, 1, 320, 0.3], ['size', 'qua', k1, 420, k0], ['fx', { at: NQ, d: [0, 0, 0.3] }], ['emit', 'dust', { at: NQ, d: [0, 0, 0.25] }, { n: 8, area: [0.15, 0.15, 0.05], co: 1.4 }]];
const lao = (k, tu, den, t0, ms = 900) => [['delay', t0, ['put', k, tu, [0, 0, 0], 0, 0]], ['delay', t0, ['show', k]], ['delay', t0 + 20, ['put', k, den, [200, 260, 0], ms, 0.1]], ['delay', t0 + ms + 30, ['hide', k]], ['delay', t0 + ms, ['emit', 'dust', den, { n: 8, area: [0.15, 0.1, 0.1], co: 1.5 }]]];
const tangDat = () => [['show', 'tang1'], ['put', 'tang1', T1, [0, 0, 0], 0, 0], ['size', 'tang1', 1.05, 0], ['show', 'tang2'], ['put', 'tang2', T2, [0, 120, 0], 0, 0], ['size', 'tang2', 0.9, 0]];
const donGan = () => [...[1, 2, 3].flatMap((k) => [['hide', `bui${k}`], ['hide', `soi${k}`]]), ...[1, 2, 3, 4, 5, 6].map((k) => ['hide', `ds${k}`]), ['hide', 'tang1'], ['hide', 'tang2'], ['hide', 'qua']];

const TILE = [[1, 0.80, 0.42], [1, 0.78, 0.38], [1, 0.76, 0.35], [1, 0.74, 0.33], [1, 0.72, 0.31], [1, 0.70, 0.30]], CUON = [[0, 130, 300], [0, 104, 240], [0, 78, 180], [0, 52, 120], [0, 26, 60], [0, 0, 0]];
const noiSuy = (L, k) => { const i = Math.min(1, Math.floor(k)), t = Math.min(1, k - i); return L[i] + (L[i + 1] - L[i]) * t; };
const calls = {
  // nhịp thở của cả vũ trụ: mây xoay (vòng trong nhanh hơn vòng ngoài), lửa Mặt Trời phập phồng, vành đá trôi, hành tinh đi quanh, đồ gần bồng bềnh. Núm 'may/dk': cỡ 1 = mây còn rộng, 2 = đã cuộn và dồn, 3 = nén chặt
  vutru(ctx) {
    const { world } = ctx, app = pc.Application.getApplication(), st = world.__vt ||= { t: 20, goc: 0, a0: 0, p3: 0 }; app.scene.fog.start = 900; app.scene.fog.end = 2000; if (st.chay) return; st.chay = true;
    const N = (r) => world.P.node(r), D = 180 / Math.PI, xoay = (n, g) => n?.setLocalEulerAngles(0, g, 0), co = (n, x, y = x, z = x) => { const r = n?.__rest?.s; if (r) n.setLocalScale(r.x * x, r.y * y, r.z * z); };
    // quầng sáng mềm (màu cộng thêm) sau Mặt Trời và trong lòng đám mây
    const tam = document.createElement('canvas'); tam.width = tam.height = 256; const g2 = tam.getContext('2d'), gr = g2.createRadialGradient(128, 128, 0, 128, 128, 128); for (const [u, v] of [[0, 1], [0.12, 0.80], [0.28, 0.42], [0.5, 0.17], [0.75, 0.05], [1, 0]]) { const c = Math.round(255 * v); gr.addColorStop(u, `rgb(${c},${c},${c})`); } g2.fillStyle = gr; g2.fillRect(0, 0, 256, 256);
    const tex = new pc.Texture(app.graphicsDevice, { width: 256, height: 256, format: pc.PIXELFORMAT_RGBA8, mipmaps: true }); tex.setSource(tam); const mesh = pc.createMesh(app.graphicsDevice, [-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], { uvs: [0, 0, 1, 0, 1, 1, 0, 1], indices: [0, 1, 2, 0, 2, 3] });
    const quang = (hex, z) => { const m = new pc.StandardMaterial(); m.useLighting = false; m.useFog = false; m.diffuse = new pc.Color(0, 0, 0); m.emissive = new pc.Color().fromString(hex); m.emissiveMap = tex; m.blendType = pc.BLEND_ADDITIVE; m.depthWrite = false; m.cull = pc.CULLFACE_NONE; m.__unlit = true; m.update(); const mi = new pc.MeshInstance(mesh, m); mi.cull = false; const e = new pc.Entity('Quang'); e.addComponent('render', { meshInstances: [mi], castShadows: false, receiveShadows: false }); world.root.addChild(e); e.enabled = false; e.setPosition(SUN[0], SUN[1], SUN[2] + z); e.__c = m.emissive.clone(); e.__m = m; return e; };
    const q1 = quang('#ffb060', -9), q2 = quang('#ff8c6c', -44), q3 = quang('#ffb8a0', 4), dat = (e, k, r) => { e.enabled = k > 0.01; if (!e.enabled) return; e.setLocalScale(r, r, 1); const c = e.__c; e.__m.emissive = new pc.Color(c.r * k, c.g * k, c.b * k); e.__m.update(); };
    app.on('update', (dt) => {
      const t = st.t += Math.min(0.05, dt), P = world.props, may = P.may, dk = may?.enabled && N('may/dk'); let km = 0;
      if (dk?.__rest && N('may/v6')) {
        const q = dk.getLocalRotation(), a = 2 * Math.atan2(q.y, q.w) * D, d = ((a - st.a0) % 360 + 540) % 360 - 180; st.a0 = a; st.goc += d; const k = Math.max(0, Math.min(2, dk.getLocalScale().x / dk.__rest.s.x - 1)); km = may.getLocalScale().x;
        for (let i = 0; i < 6; i++) { const v = N(`may/v${i + 1}`), s = noiSuy(TILE[i], k); xoay(v, st.goc + t * 5.5 + noiSuy(CUON[i], k)); co(v, s); }
        const s4 = noiSuy(TILE[5], k), h = N('may/hat'), l = N('may/loi'); co(h, s4, s4 * (1 + k)); xoay(h, t * 6 + st.goc); co(l, noiSuy([1, 1.3, 1.25], k) * (1 + 0.03 * Math.sin(t * 2.2))); xoay(l, t * 12 + st.goc);
        const p = may.getPosition(); q3.setPosition(p.x, p.y, p.z + 3); dat(q3, noiSuy([0.34, 0.5, 0.95], k) * (1 + 0.05 * Math.sin(t * 2)) * Math.min(1, km * 1.2), km * noiSuy([27, 24, 20], k));
      } else dat(q3, 0);
      const mt = P.mattroi; if (mt?.enabled) { const k = mt.getLocalScale().x, s = 1 + 0.035 * Math.sin(t * 2.6), l = N('mattroi/lua'); xoay(N('mattroi/cau'), t * 5); if (l) { co(l, s, s, 1); l.setLocalEulerAngles(0, 0, t * 4); } dat(q1, Math.min(1, 0.25 + 0.65 * k), 34 * (0.35 + 0.65 * k) * (1 + 0.02 * Math.sin(t * 1.5))); dat(q2, 0.42 * k, 150 * k); } else { dat(q1, 0); dat(q2, 0); }
      if (P.dia?.enabled) [5.2, 3.2, 2.1].forEach((w, i) => xoay(N(`dia/r${i + 1}`), t * w));
      if (P.hetinh?.enabled) [12.8, 16.6, R3, 25.4, 31.8, 39.0, 45.2, 50.4].forEach((R, i) => { const g = (i === 2 ? st.p3 + t * 5 : [205, 335, 0, 150, 195, 12, 160, 350][i] + (t - (st.h0 || 0)) * [8, 6.5, 5, 4, 2.2, 1.7, 1.2, 1][i]) * Math.PI / 180; N(`hetinh/p${i + 1}`)?.setLocalPosition(R * Math.cos(g), 0, -R * Math.sin(g)); });
      for (const [k, b] of [['mtg', 0.05], ['qua', 0.03], ['bui1', 0.05], ['bui2', 0.05], ['bui3', 0.05], ['soi1', 0.04], ['soi2', 0.04], ['soi3', 0.04], ['tang1', 0.05], ['tang2', 0.05]]) { const e = P[k]; if (e?.enabled && e.__wrap) e.__wrap.setLocalPosition(0, b * Math.sin(t * 1.3 + k.length + k.charCodeAt(k.length - 1)), 0); }
      const tr = P.qua?.enabled && N('qua/tron'); if (tr?.enabled) tr.setLocalEulerAngles(0, t * 14, 8);
    });
  },
  // xếp tám hành tinh về chỗ đầu tiên
  sap(ctx) { const st = ctx.world.__vt; if (st) st.h0 = st.t; },
  // đặt hành tinh thứ ba ở chỗ gần cầu nhất, rồi đi tiếp từ đó
  p3(ctx, g = -90) { const st = ctx.world.__vt; if (st) st.p3 = g - st.t * 5; },
};

const VT = ['call', 'vutru'];
export const CHAPTER_SCRIPT = {
  n: 2, id: 'traidat-ch02', v: 1, icon: '🌌',
  cast: [], calls, dress: [],
  moods: {
    toi: { tint: [0.95, 0.96, 1.0], sun: '#eee8ff', k: 1.10, dir: [-5, 6.4, 8.6], ambient: [0.19, 0.20, 0.31], clear: [0.42, 0.48, 0.80], exposure: 1.0, fog: '#8c94d4', glow: 1, sky: ['#5464b0', '#6270bc', '#7480cc', '#8c96dc', '#a8a4e4'], cloud: ['#ffffff', '#bad5e9', 0], stars: 0, orb: 0 },
    dusk: { tint: [0.99, 0.96, 1.0], sun: '#ffe6ec', k: 1.12, dir: [-5, 6.4, 8.6], ambient: [0.20, 0.19, 0.29], clear: [0.52, 0.50, 0.80], exposure: 1.0, fog: '#b4a4dc', glow: 1, sky: ['#6a70c0', '#8c84cc', '#bc98d4', '#eab0d4', '#ffc8cc'], cloud: ['#ffffff', '#bad5e9', 0], stars: 0, orb: 0 },
    nangmoi: { tint: [1.0, 0.985, 0.955], sun: '#ffe6b8', k: 1.17, dir: [-5.5, 6.2, 8.4], ambient: [0.17, 0.16, 0.22], clear: [0.72, 0.62, 0.78], exposure: 0.98, fog: '#f0c8b8', glow: 1, sky: ['#7480c8', '#a08ccc', '#e8a8b8', '#ffc894', '#ffe0a0'], cloud: ['#ffffff', '#bad5e9', 0], stars: 0, orb: 0 },
    golden: { tint: [1.0, 0.985, 0.96], sun: '#ffe8c0', k: 1.16, dir: [-6, 6.2, 8.4], ambient: [0.16, 0.16, 0.22], clear: [0.66, 0.62, 0.82], exposure: 0.98, fog: '#ecc4bc', glow: 1, sky: ['#6c80cc', '#9090d4', '#d8a8c8', '#ffc4a4', '#ffdca4'], cloud: ['#ffffff', '#bad5e9', 0], stars: 0, orb: 0 },
  },
  props: {
    ...doChung({ mtg: MAY, zone: 'a', yaw: 16 }),
    may: { first: true, at: SUN, rot: XOAY, hidden: true, thoang: true },
    // không ghi zone: các món ở xa này phải còn nguyên khi cả nhóm chạy sang khu khác
    mattroi: { at: SUN, hidden: true, thoang: true }, dia: { at: SUN, rot: NGHIENG, hidden: true, thoang: true }, song: { at: SUN, rot: NGHIENG, hidden: true, thoang: true },
    hetinh: { zone: 'c', at: SUN, rot: NGHIENG, hidden: true, thoang: true, off: ['quy'] }, tdat: { zone: 'c', at: quy(R3, -30), hidden: true, thoang: true }, vet: { zone: 'c', at: SUN, rot: NGHIENG, hidden: true, thoang: true },
    qua: { zone: 'c', at: NQ, scale: 1.5, hidden: true, off: [...CUC.slice(1), 'tron'] },
    ...Object.fromEntries([1, 2, 3].flatMap((k) => [[`bui${k}`, { model: 'bui', scale: 1.9, zone: 'c', at: BUI[k - 1], hidden: true }], [`soi${k}`, { model: k === 2 ? 'soi2' : 'soi', scale: 1.45, zone: 'c', at: SOI[k - 1], hidden: true }]])),
    ...Object.fromEntries([1, 2, 3, 4, 5, 6].map((k) => [`ds${k}`, { model: k % 2 ? 'soi2' : 'soi', zone: 'c', at: [C + 1, 2.6, -3.4], hidden: true }])),
    tang1: { model: 'tang', zone: 'c', at: T1, hidden: true }, tang2: { model: 'tang', zone: 'c', at: T2, hidden: true },
    tem: { zone: 'c', at: [C, 1.4, 0], hidden: true },
  },
  scenes: [
    // ═════ trang 1 · cầu kính giữa trời sao
    { zone: 'a', light: 'toi', title: 'Cách đây khoảng 4,6 tỉ năm',
      camera: chan(A + 0.1, 6.4, { pitch: 2, zt: -1.35 }), close: chan(A - 0.2, 3.6),
      startActors: { com: { x: A - 0.38, z: -0.34, yaw: 8 }, ti: { x: A - 1.08, z: -0.74, yaw: 18 }, lichnho: { x: A + 0.36, z: -0.72, yaw: -12 }, sao: { x: A + 0.86, y: 1.06, z: -0.45, yaw: -20 } },
      setup: [VT, ['hide', 'bong'], ['hide', 'may'], ['hide', 'mattroi'], ['hide', 'dia'], ['hide', 'song'], ['hide', 'hetinh'], ...donGan()],
      cham: [{ goc: 't1.c1', at: 'may', tu: 7 }, { goc: 't1.c2', at: 'mtg', d: [0, 0.75, 0.4], tu: 1 }, { goc: 't1.c3', at: 'com', d: [0, 0.42, 0], tu: 2 }],
      beats: [
        { goc: 't1.l1', do: [['hide', 'mtg'], ...congMo(A - 2.0, -0.85, 30, 800), ...[['ti', -2.05, -0.55], ['com', -1.60, -0.88], ['lichnho', -1.35, -0.38]].map(([id, x, z]) => ['enter', id, [A + x, z], [A, 2]]), ['enter', 'sao', [A - 1.7, -0.7], [A, 2]],
          ['delay', 700, ['put', 'mtg', [A - 2.1, 0.75, -1.5], [0, 16, 0], 0, 0]], ['delay', 700, ['show', 'mtg']], ['delay', 710, ['size', 'mtg', 1, 1100, 0.15]], ['delay', 710, ['put', 'mtg', MAY, [0, 16, 0], 1500, 0.9]], ['delay', 2150, ['emit', 'light', [MAY[0], 0.1, -2.2], { n: 16, area: [0.9, 0.05, 0.3] }]],
          ...sau(1300, ['walk', 'lichnho', [A + 0.36, -0.72], [A + 0.3, 2], 1.6]), ...sau(1900, ['walk', 'com', [A - 0.38, -0.34], [A, 2], 1.4]), ...sau(2500, ['walk', 'ti', [A - 1.08, -0.74], [A - 0.5, 2], 1.3]), ...sau(1500, ['fly', 'sao', [A + 0.86, 1.06, -0.45], [A + 0.4, 2], 1.4]), ...sau(4000, ...congDong(600)), ...sau(4300, ...bongMo(...BA, CO))] },
        { goc: 't1.l2', focus: chan(A - 1.45, 4.5, { pitch: 3, yaw: 6, zt: -1.4 }), do: [['hide', 'cong'], ...bongDat(...BA, CO), ...kimQuay(4, 2400), noi('lichnho', [A - 1.6, 0.6], 'pointAt'), im('com', [A - 2.2, -0.4]), im('ti', [A - 2.2, 0.2])] },
        { goc: 't1.l3', focus: chan(A - 0.25, 2.8, { yaw: 3 }), do: [noi('com', [A + 0.3, 1.8], 'gasp'), ...sau(1700, noi('com', [A + 1.2, 0.6])), im('lichnho', 'com'), im('ti', [A - 0.2, 1.6])] },
        { goc: 't1.l4', focus: chan(A + 0.1, 3.0, { yaw: -4 }), do: [noi('lichnho', [A + 0.1, 2.0], 'wave'), ...sau(1500, noi('lichnho', 'com')), im('com', 'lichnho'), im('ti', 'lichnho')] },
        { goc: 't1.l5', focus: chan(A + 0.45, 4.2, { yaw: -5, pitch: 1, zt: -1.1 }), do: [noi('lichnho', [A + 1.4, 0.8], 'pointAt'), ...sau(1900, noi('lichnho', [A + 0.3, 2.2])), im('com', [A + 1.2, 0.8]), im('ti', [A + 0.6, 1.2]), im('sao', [A + 0.9, 2])] },
        { goc: 't1.l6', focus: chan(A - 0.75, 2.8, { yaw: 6 }), do: [['walk', 'ti', [A - 1.06, -0.36], [A - 0.5, 2], 1.0], ...sau(700, noi('ti', [A - 0.6, 2.2], 'gasp')), ['fly', 'sao', [A - 0.02, 1.16, -1.05], [A - 0.3, 2], 0.9], im('com', [A - 0.9, 1.2]), im('lichnho', [A - 0.5, 1.2])] },
        { goc: 't1.l7', focus: chan(A + 1.3, 5.6, { yaw: -7, pitch: 0, zt: -1.5 }), do: [...mayDat([74, 30, -168], 0.4, 1), ['put', 'may', XA1, XOAY, 4200, 0], ['size', 'may', 0.95, 4200, 0.4], noi('lichnho', [A + 1.6, 0.4], 'pointAt'), im('com', [A + 1.6, 0.2]), im('ti', [A + 1.2, 0.4]), im('sao', [A + 1.6, 1])] },
        { goc: 't1.l8', focus: chan(A + 1.5, 6.0, { yaw: -7, pitch: 0, zt: -1.6 }), do: [...mayDat(XA1, 0.95, 1), ['emit', 'sparkle', [A + 2.4, 2.2, -4], { ms: 2600, rate: 9, area: [1.8, 0.8, 0.3] }], im('com', [A + 0.9, 1.6], 'cheer'), im('ti', [A + 0.4, 1.4], 'gasp'), im('lichnho', [A + 1.2, 1.4]), ['fly', 'sao', [A + 0.95, 1.5, -0.55], [A + 1.6, 1.2], 0.8]] },
      ] },
    // ═════ trang 2 · đám mây khí và bụi
    { zone: 'b', light: 'dusk', title: 'Đám mây khí và bụi', travelMs: 5000,
      camera: chan(B - 0.05, 7.2, { pitch: 1, zt: -1.9 }), close: chan(B - 1.3, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: B - 1.42, z: -0.36, yaw: 12 }, ti: { x: B - 0.70, z: -0.84, yaw: 4 }, lichnho: { x: B - 2.10, z: -0.80, yaw: 20 }, sao: { x: B - 0.34, y: 1.14, z: -0.55, yaw: -10 } },
      setup: [VT, ['hide', 'cong'], ['hide', 'mattroi'], ['hide', 'dia'], ['hide', 'song'], ['hide', 'hetinh'], ...donGan(), ...bongDat(...BB, CO), ...mayDat(XA1, 0.95, 1)],
      cham: [{ goc: 't2.c1', at: 'may', tu: 1 }, { goc: 't2.c2', at: 'com', d: [0, 0.42, 0], tu: 1 }, { goc: 't2.c3', at: 'sao', d: [0, 0.3, 0], tu: 1 }],
      beats: [
        { goc: 't2.l1', do: [['put', 'may', SUN, XOAY, 3600, 0], ['size', 'may', 1, 3600, 0.95], im('com', [B + 0.2, 1.0], 'gasp'), im('ti', [B + 0.4, 0.6], 'pointAt'), im('lichnho', [B - 0.8, 1.2]), im('sao', [B + 0.5, 1.4], 'cheer')] },
        { goc: 't2.l2', focus: chan(B - 0.9, 4.4, { yaw: -5, pitch: 1, zt: -1.2 }), do: [...mayDat(SUN, 1, 1), noi('lichnho', [B - 1.7, 2.2], 'holdShow'), ...sau(2200, noi('lichnho', [B - 0.6, 1.0], 'pointAt')), im('com', 'lichnho'), im('ti', [B + 0.2, 1.2])] },
        { goc: 't2.l3', focus: chan(B - 0.55, 3.5, { yaw: -4, pitch: 2 }), do: [noi('sao', [B - 0.5, 2.0], 'cheer'), ...sau(1400, noi('sao', [B + 0.6, 1.2], 'pointAt')), im('com', 'sao'), im('ti', 'sao')] },
        { goc: 't2.l4', focus: chan(B - 1.0, 4.0, { yaw: -4, pitch: 2, zt: -1.0 }), do: [noi('lichnho', [B - 1.6, 2.2]), ...sau(1800, noi('lichnho', [B - 0.6, 1.0], 'pointAt')), im('com', [B - 0.2, 1.0]), im('ti', [B + 0.2, 1.0])],
          interactive: { type: 'quay', hint: '🌀 Xoay tròn cho đám mây cuộn lại', prop: 'may/dk', vong: 3, size: 210, chieu: -1, settleMs: 900, focus: chan(B + 0.45, 7.2, { pitch: 1, zt: -1.9 }), drive: [['size', 'may/dk', 2, 1]], eachVong: [['emit', 'sparkle', [2.0, 2.4, -5.2], { n: 14, area: [2.6, 1.0, 0.2], co: 1.6 }]],
            onDone: [['size', 'may/dk', 2, 0], im('com', [B - 0.8, 2.2], 'cheer'), im('ti', [B - 0.5, 2.2], 'clap'), im('sao', [B - 0.2, 2], 'cheer')] } },
        { goc: 't2.l5', focus: chan(B - 1.5, 2.9, { yaw: 3 }), do: [...mayDat(SUN, 1, 2), noi('com', [B - 1.3, 2.2], 'gasp'), ...sau(1900, noi('com', 'lichnho')), im('lichnho', 'com'), im('ti', 'com')] },
        { goc: 't2.l6', focus: chan(B - 1.7, 3.0, { yaw: 6 }), do: [noi('lichnho', [B - 1.6, 2.2], 'clap'), ...sau(1400, noi('lichnho', 'com', 'wave')), im('com', [B - 1.5, 2.0], 'clap'), im('ti', 'lichnho')] },
        { goc: 't2.l7', focus: chan(B - 0.75, 4.2, { yaw: -5, pitch: 2, zt: -1.1 }), do: [noi('ti', [B - 0.6, 2.2], 'wave'), ...sau(1700, noi('ti', [B + 0.5, 1.0], 'pointAt')), im('com', 'ti'), im('lichnho', 'ti')] },
      ] },
    // ═════ trang 3 · Mặt Trời ra đời
    { zone: 'b', light: 'dusk', title: 'Mặt Trời ra đời', travelMs: 1600,
      camera: chan(B - 0.1, 7.0, { pitch: 1, zt: -1.9 }), close: chan(B - 1.2, 3.6),
      startActors: { com: { x: B - 1.20, z: -0.84, yaw: 8 }, ti: { x: B - 0.46, z: -0.42, yaw: -4 }, lichnho: { x: B - 2.06, z: -0.46, yaw: 20 }, sao: { x: B - 1.56, y: 1.24, z: -0.95, yaw: 8 } },
      setup: [VT, ['hide', 'mattroi'], ['hide', 'dia'], ['hide', 'song'], ['hide', 'hetinh'], ...donGan(), ...bongDat(...BB, CO), ...mayDat(SUN, 1, 2)],
      cham: [{ goc: 't3.c1', at: 'mattroi', tu: 2, den: 3 }, { goc: 't3.c2', at: 'sao', d: [0, 0.3, 0], tu: 2 }, { goc: 't3.c3', at: 'mattroi', tu: 4 }],
      beats: [
        { goc: 't3.l1', do: [['light', 'dusk', 0], noi('lichnho', [B - 1.4, 2.2], 'holdShow'), ...sau(2000, noi('lichnho', [B - 0.6, 0.9], 'pointAt')), im('com', [B - 0.1, 1.0]), im('ti', [B + 0.5, 1.2])],
          interactive: { type: 'swipe', hint: '🤲 Vuốt qua lại cho phần giữa nén chặt', strokes: 10, at: 'may/dk', size: 230, settleMs: 900, focus: chan(B + 0.45, 7.2, { pitch: 1, zt: -1.9 }), drive: [['size', 'may/dk', 3, 2], ['glow', 'may/loi', 0.85, 0.05, '#ffb870'], ['glow', 'may/v1', 0.5, 0, '#ff9a6a']],
            each: [['emit', 'sparkle', [2.0, 2.3, -5.2], { n: 6, area: [1.0, 0.6, 0.1], co: 1.4 }]],
            onDone: [['size', 'may/dk', 3, 0], ['light', 'nangmoi', 1600], ['show', 'mattroi'], ['put', 'mattroi', SUN, [0, 0, 0], 0, 0], ['glow', 'mattroi/cau', 0.6, 0, 0.6, '#ffe6b0'], ['size', 'mattroi', 0.5, 1300, 0.05], ['emit', 'light', [2.0, 2.2, -5.2], { n: 24, area: [0.8, 0.6, 0.1], co: 1.8 }], im('com', [B - 0.5, 2.0], 'gasp'), im('ti', [B - 0.1, 2.0], 'gasp'), im('sao', [B - 0.6, 2], 'cheer')] } },
        { goc: 't3.l2', focus: chan(B + 0.45, 7.2, { pitch: 0, zt: -1.9 }), do: [['light', 'nangmoi', 500], ...mayDat(SUN, 1, 3), ...troi(0.5), ['size', 'mattroi', 1, 1500, 0.5], ['glow', 'mattroi/cau', 0.34, 2200, 0.9, '#ffdc9a'], ['size', 'may', 0.02, 800, 1], ['delay', 820, ['hide', 'may']], ['show', 'song'], ['glow', 'song', 0.9, 0, 0.9, '#fff0c0'], ['put', 'song', SUN, NGHIENG, 0, 0], ['size', 'song', 46, 2400, 4], ['delay', 2420, ['hide', 'song']], ['show', 'dia'], ['put', 'dia', SUN, NGHIENG, 0, 0], ['size', 'dia', 1, 2600, 0.25],
          ['emit', 'sparkle', [B + 1.2, 2.4, -4.6], { ms: 2600, rate: 22, area: [3.2, 1.4, 0.3], co: 1.6 }], im('com', [B - 0.3, 1.4], 'cheer'), im('ti', [B + 0.3, 1.5], 'cheer'), im('lichnho', [B - 1.2, 1.5], 'cheer'), im('sao', [B - 0.6, 1.8], 'cheer')] },
        { goc: 't3.l3', focus: chan(B - 0.7, 4.4, { yaw: -5, pitch: 1, zt: -1.2 }), do: [['light', 'nangmoi', 0], ['hide', 'may'], ['hide', 'song'], ...troi(), ...vanh(), noi('lichnho', [B - 1.5, 2.2], 'holdShow'), ...sau(2000, noi('lichnho', [B - 0.7, 1.0], 'pointAt')), im('com', [B - 1.7, 1.2]), im('ti', [B - 1.2, 1.2])] },
        { goc: 't3.l4', focus: chan(B - 1.35, 3.2, { yaw: 2, pitch: 2 }), do: [['fly', 'sao', [B - 1.54, 1.10, -0.42], [B - 1.3, 2.2], 0.7], ...sau(700, noi('sao', [B - 1.4, 2.2], 'cheer')), ...sau(2600, noi('sao', 'com', 'clap')), im('com', [B - 1.5, 1.2]), im('ti', [B - 1.0, 1.2]), im('lichnho', [B - 1.7, 1.5])] },
        { goc: 't3.l5', focus: chan(B - 0.55, 4.0, { yaw: -5, pitch: 1, zt: -1.1 }), do: [noi('com', [B - 0.9, 2.2], 'gasp'), ...sau(1700, noi('com', [B + 0.6, 0.9], 'pointAt')), im('sao', 'com'), im('lichnho', [B - 1.5, 1.4]), im('ti', [B - 0.9, 1.4])] },
        { goc: 't3.l6', focus: chan(B - 0.75, 3.5, { yaw: -3, pitch: 2, zt: -0.9 }), do: [['walk', 'ti', [B - 0.58, -0.28], [B - 0.6, 2], 1.0], ...sau(700, noi('ti', [B - 0.7, 2.2], 'cheer')), ...sau(2300, noi('ti', [B - 0.6, 2.2])), im('com', [B - 0.8, 1.2]), im('lichnho', [B - 1.3, 1.4])] },
      ] },
    // ═════ trang 4 · bụi vón thành đá
    { zone: 'c', light: 'golden', title: 'Bụi vón thành đá', travelMs: 5000,
      camera: chan(C + 0.1, 6.8, { pitch: 1, zt: -1.9 }), close: chan(C - 1.3, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: C - 1.56, z: -0.80, yaw: 14 }, ti: { x: C - 2.24, z: -0.40, yaw: 20 }, lichnho: { x: C - 0.84, z: -0.40, yaw: -4 }, sao: { x: C - 0.46, y: 1.14, z: -0.75, yaw: -14 } },
      setup: [VT, ['hide', 'may'], ['hide', 'song'], ['hide', 'hetinh'], ...troi(), ...vanh(), ...donGan(), ...rai(), ...quaBat(), ...bongDat(...BC, CO)],
      cham: [{ goc: 't4.c1', at: 'qua', tu: 3, den: 6 }, { goc: 't4.c2', at: 'mattroi', tu: 1, den: 6 }, { goc: 't4.c3', at: 'sao', d: [0, 0.3, 0], tu: 1 }],
      beats: [
        { goc: 't4.l1', do: [noi('lichnho', [C - 0.6, 2.2], 'holdShow'), ...sau(2000, noi('lichnho', [C + 0.4, 0.6], 'pointAt')), im('com', [C + 0.4, 0.6]), im('ti', [C - 0.6, 1.2]), im('sao', [C + 0.6, 1.4])] },
        { goc: 't4.l2', focus: chan(C - 0.75, 3.9, { yaw: -4, pitch: 2, zt: -1.0 }), do: [noi('com', [C - 1.2, 2.2], 'gasp'), ...sau(1700, noi('com', 'lichnho')), im('lichnho', [C - 1.3, 1.4]), im('ti', [C - 1.5, 1.4])] },
        { goc: 't4.l3', focus: chan(C + 0.1, 4.4, { yaw: -3, pitch: 2, zt: -1.1 }), do: [...rai(), ...quaBat(), noi('lichnho', [C - 0.5, 2.2]), ...sau(1700, noi('lichnho', [C + 0.3, 0.4], 'pointAt')), im('com', [C + 0.4, 0.4]), im('ti', [C - 0.4, 0.9]), im('sao', [C + 0.4, 1.2])],
          interactive: { type: 'drag', hint: '☄️ Kéo bụi, rồi kéo sỏi dính vào nhau', focus: chan(C + 0.5, 5.3, { pitch: 2, yaw: -3, zt: -1.5 }), settleMs: 900,
            items: [...[1, 2, 3].map((k) => ({ prop: `bui${k}`, g: 0, to: NQ, size: 84, goalSize: 76, do: dinh(`bui${k}`, `g${k}`, 1 + 0.07 * (k - 1), 1 + 0.07 * k) })), ...[1, 2, 3].map((k) => ({ prop: `soi${k}`, g: 1, to: NQ, size: 84, goalSize: 90, do: dinh(`soi${k}`, `d${k}`, 1.21 + 0.07 * (k - 1), 1.21 + 0.07 * k) }))],
            onDone: [...quaVon(), ['fx', { at: NQ, d: [0, 0, 0.5] }], ['emit', 'sparkle', { at: NQ, d: [0, 0, 0.4] }, { n: 16, area: [0.5, 0.4, 0.1] }], im('com', [C - 0.4, 2.0], 'cheer'), im('ti', [C - 1.4, 2.0], 'clap'), im('sao', [C, 2], 'cheer')] } },
        { goc: 't4.l4', focus: chan(C + 0.45, 5.3, { yaw: -3, pitch: 1, zt: -1.5 }), do: [...quaVon(), ['hide', 'tang1'], ['hide', 'tang2'], ...lao('ds1', [C + 5.4, 3.0, -4.2], T1, 300), ...lao('ds2', [C + 5.0, 0.6, -3.8], T1, 900), ...lao('ds3', [C + 2.6, 4.2, -4.4], T1, 1500), ...sau(1200, ['show', 'tang1'], ['put', 'tang1', T1, [0, 0, 0], 0, 0], ['size', 'tang1', 0.5, 300, 0.2]), ...sau(1850, ['size', 'tang1', 0.8, 300, 0.5]), ...sau(2420, ['size', 'tang1', 1.05, 360, 0.8]),
          ...lao('ds4', [C - 2.2, 3.4, -5.0], T2, 2100), ...lao('ds5', [C + 1.6, 4.0, -4.6], T2, 2700), ...lao('ds6', [C - 1.6, 1.9, -4.8], T2, 3300), ...sau(3000, ['show', 'tang2'], ['put', 'tang2', T2, [0, 120, 0], 0, 0], ['size', 'tang2', 0.45, 300, 0.2]), ...sau(3620, ['size', 'tang2', 0.7, 300, 0.45]), ...sau(4220, ['size', 'tang2', 0.9, 360, 0.7]), im('com', [C + 0.4, 0.2], 'pointAt'), im('ti', [C - 0.4, 0.8]), im('lichnho', [C + 0.4, 0.8])] },
        { goc: 't4.l5', focus: chan(C - 1.65, 2.9, { yaw: 5 }), do: [...tangDat(), noi('ti', [C - 1.5, 2.2], 'bendPull'), ...sau(1700, noi('ti', [C - 1.5, 2.2], 'holdShow')), im('com', [C - 2.0, 1.2]), im('lichnho', [C - 1.5, 1.4])] },
        { goc: 't4.l6', focus: chan(C - 1.2, 3.1, { yaw: -3 }), do: [noi('com', [C - 1.3, 2.2], 'clap'), ...sau(1900, noi('com', [C - 1.1, 2.2], 'cheer')), im('ti', [C - 1.5, 1.4], 'clap'), im('lichnho', [C - 1.3, 1.5])] },
        { goc: 't4.l7', focus: chan(C + 0.35, 5.2, { yaw: -4, pitch: 1, zt: -1.5 }), do: [...tangDat(), ...quaVon(), noi('lichnho', [C - 0.3, 2.2], 'holdShow'), ...sau(1500, noi('lichnho', [C + 0.3, 0.6], 'pointAt')), im('com', [C + 0.4, 0.4]), im('ti', [C - 0.4, 0.8]),
          ['delay', 700, ['show', 'qua/tron']], ['delay', 710, ['size', 'qua/tron', 1, 900, 0.55]], ...sau(1250, ...CUC.map((n) => ['hide', `qua/${n}`])), ['delay', 750, ['emit', 'dust', NQ, { n: 14, area: [0.35, 0.3, 0.2], co: 1.6 }]], ['delay', 1650, ['size', 'qua', 1.75, 1100, 1.42]], ['delay', 1900, ['fx', { at: NQ, d: [0, 0, 0.8] }]],
          ['show', 'hetinh'], ['put', 'hetinh', SUN, NGHIENG, 0, 0], ['hide', 'hetinh/quy'], ...PS.flatMap((k) => [['hide', `hetinh/p${k}`], ...sau(1400 + k * 320, ['show', `hetinh/p${k}`], ['size', `hetinh/p${k}`, 1, 600, 0.1])])] },
        { goc: 't4.l8', focus: chan(C - 0.1, 7.0, { pitch: -1, zt: -1.9 }), do: [...tinh(true), ['call', 'p3', -60], ...quaTron(1.75), ['hide', 'tang1'], ['hide', 'tang2'], noi('lichnho', [C - 0.3, 1.6], 'cheer'), im('com', [C - 0.6, 1.8], 'cheer'), im('ti', [C - 1.4, 1.8], 'cheer'), im('sao', [C, 1.8], 'cheer')] },
      ] },
    // ═════ trang 5 · Trái Đất ra đời
    { zone: 'c', light: 'golden', title: 'Trái Đất ra đời', travelMs: 1600,
      camera: chan(C - 0.1, 6.8, { pitch: 1, zt: -1.9 }), close: chan(C - 1.3, 3.6),
      startActors: { com: { x: C - 1.52, z: -0.82, yaw: 10 }, ti: { x: C - 2.28, z: -0.42, yaw: 18 }, lichnho: { x: C - 0.84, z: -0.42, yaw: 2 }, sao: { x: C - 0.34, y: 1.12, z: -0.8, yaw: -10 } },
      setup: [VT, ['hide', 'may'], ['hide', 'song'], ...troi(), ...vanh(), ...donGan(), ...tinh(true), ['hide', 'tdat'], ['hide', 'vet'], ...bongDat(...BD, CO), ...catVo(), ['hide', 'bando'], ['hide', 'tem'], ['put', 'mtg', MAY, [0, 16, 0], 0, 0]],
      cham: [{ goc: 't5.c1', at: 'qua', tu: 2, den: 6 }, { goc: 't5.c2', at: 'ti', d: [0, 0.42, 0], tu: 2 }, { goc: 't5.c3', at: 'sao', d: [0, 0.3, 0], tu: 1 }],
      beats: [
        { goc: 't5.l1', do: [['hide', 'hetinh/p3'], ['show', 'vet'], ['put', 'vet', SUN, NGHIENG, 0, 0], ['glow', 'vet', 0.5, 0, 0.5, '#9fe6ff'], ...Array.from({ length: 12 }, (_, i) => ['show', `vet/h${i + 1}`]), ['show', 'tdat'], ['put', 'tdat', quy(R3, -30), [0, 0, 0], 0, 0], ['size', 'tdat', 1.45, 0], ['glow', 'tdat', 0.18, 0, 0.18, '#ffd0b0'], noi('lichnho', [C - 0.6, 2.2]), ...sau(1900, noi('lichnho', [C + 0.3, 0.9], 'pointAt')), im('com', [C - 0.5, 1.0]), im('ti', [C - 1.3, 1.2]), im('sao', [C - 0.2, 1.4])],
          interactive: { type: 'path', hint: '🌍 Dẫn Trái Đất đi một vòng', prop: 'tdat', grab: [0, 0, 0], size: 64, tol: 72, helpMs: 4200, focus: chan(C + 0.5, 7.0, { pitch: -1.5, zt: -1.9 }), path: Array.from({ length: 13 }, (_, i) => quy(R3, -30 + i * 30)), beads: Array.from({ length: 12 }, (_, i) => `vet/h${(i + 2) % 12 + 1}`),
            onDone: [['hide', 'vet'], ['hide', 'tdat'], ['call', 'p3', -30], ['show', 'hetinh/p3'], ['size', 'hetinh/p3', 1, 500, 1.45], im('com', [C - 1.1, 2.0], 'cheer'), im('ti', [C - 1.9, 2.0], 'clap'), im('sao', [C - 0.2, 2], 'cheer')] } },
        { goc: 't5.l2', focus: chan(C + 0.25, 4.3, { yaw: -3, pitch: 2, zt: -1.2 }), do: [['hide', 'tdat'], ['hide', 'vet'], ['show', 'hetinh/p3'], ...quaTron(1), ['put', 'qua', quy(R3, -30), [0, 0, 0], 0, 0], ['size', 'qua', 5, 0], ['put', 'qua', NQ, [0, 0, 0], 2100, 0.6], ['size', 'qua', 1.15, 2100, 5], ['delay', 2150, ['fx', { at: NQ, d: [0, 0, 0.6] }]], ['delay', 3600, ['glow', 'qua/tron', 0.5, 900, 0, '#4cc4ff']], ['delay', 5200, ['glow', 'qua/tron', 0, 1200, 0.5, '#4cc4ff']],
          ['walk', 'lichnho', [C - 0.36, -0.46], [C + 0.4, 0.8], 1.5], ['walk', 'com', [C - 1.08, -0.80], [C + 0.2, 0.8], 1.0], ['walk', 'ti', [C - 1.80, -0.44], [C + 0.0, 0.9], 1.0], ['fly', 'sao', [C - 1.45, 1.26, -0.95], [C + 0.2, 1.2], 1.0], ...sau(1500, noi('lichnho', [C + 0.5, 0.5], 'pointAt')), ...sau(3800, noi('lichnho', [C - 0.2, 2.2], 'holdShow'))] },
        { goc: 't5.l3', focus: chan(C - 0.25, 3.9, { yaw: -4, pitch: 2, zt: -1.1 }), do: [...quaTron(1.15), noi('com', [C - 0.7, 2.2], 'clap'), ...sau(1700, noi('com', [C + 0.4, 0.7], 'pointAt')), im('lichnho', [C - 0.9, 1.5]), im('ti', [C - 0.6, 1.2])] },
        { goc: 't5.l4', focus: chan(C - 0.95, 3.6, { yaw: 2, pitch: 3 }), do: [noi('sao', [C - 1.0, 2.2], 'cheer'), ...[[0.48, -0.62], [0.50, 0.05], [0, 0.34], [-0.44, -0.16], [-0.40, -0.66], [0.30, -0.80], [0.50, -0.06], [-0.37, -0.05]].flatMap(([dx, dz], i) => sau(300 + i * 620, ['fly', 'sao', [C - 1.08 + dx, 1.34, -0.80 + dz + 0.1], [C - 1.0, 2.2], 1.5])), im('com', [C - 1.0, 2.2], 'clap'), im('lichnho', [C - 0.9, 1.5]), im('ti', [C - 1.1, 1.4])] },
        { goc: 't5.l5', focus: chan(C - 1.5, 3.0, { yaw: 4 }), do: [noi('ti', [C - 1.6, 2.2], 'cheer'), ...sau(1700, noi('ti', [C - 1.5, 2.2])), im('com', [C - 1.6, 1.4]), im('lichnho', [C - 1.1, 1.5]), ['fly', 'sao', [C - 1.45, 1.26, -0.95], [C - 1.4, 2], 0.9]] },
        { goc: 't5.l6', focus: khung(C - 1.72, 0.76, -0.4, 2.1, 12, 4), do: [...ghiVo([C - 1.65, 2.2], 0), ['fly', 'sao', [C - 1.2, 0.98, -1.05], 'ti', 0.8], im('com', 'ti'), im('lichnho', 'ti')] },
        { goc: 't5.l7', focus: khung(C - 1.75, 1.12, -1.3, 5.0, 4, 5), do: [...catVo(), ['put', 'mtg', [C - 8.5, 1.6, -5.5], [0, 16, 0], 0, 0], ['show', 'mtg'], ['put', 'mtg', [C - 3.55, 0.05, -2.95], [0, 16, 0], 2200, 0.5], noi('lichnho', [C - 0.6, 2.2], 'clap'), ...sau(1700, noi('lichnho', [C - 1.2, 2.0], 'wave')), im('com', [C - 1.3, 2.2], 'cheer'), im('ti', [C - 1.8, 2.2], 'cheer'), im('sao', [C - 1.3, 2.2], 'cheer'), ...sau(2300, ...maySang())] },
        { text: 'Mấy câu hỏi nhỏ nào!', do: [['put', 'mtg', [C - 3.55, 0.05, -2.95], [0, 16, 0], 0, 0], im('com', [C - 1.0, 2.2], 'clap'), im('ti', [C - 1.8, 2.2]), im('lichnho', [C - 0.5, 2.2])], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: chan(C - 0.45, 4.1, { pitch: 3, zt: -0.3 }), do: [['hide', 'qua'], ...banDo(2, [C + 0.62, 0.36, 0.42], { k: 0.95, yaw: -6 }), ...sau(900, im('com', [C - 0.2, 1.8], 'cheer')), im('ti', [C - 0.8, 2.2], 'clap'), im('lichnho', [C + 0.1, 2.0]), im('sao', [C - 0.6, 2.2], 'cheer')] },
      ] },
  ],
};
