// Chương 4 · Mặt Trăng ra đời.  a: ban công kính tròn sát bên Trái Đất nứt đỏ (x -12) · b: bãi ba đĩa tròn nhìn vành lửa (x 0) · c: mặt đất cam, Mặt Trăng khổng lồ (x 12)
// Bé làm: kéo quả cầu đá lao tới đâm vào Trái Đất · xoay vành mảnh vỡ cho dính thành Mặt Trăng · dắt Mặt Trăng nhỏ đi một vòng quanh Trái Đất · kéo năm tháng cho Mặt Trăng lùi xa.
import { doChung, bongDat, bongMo, bongThu, congMo, congDong, kimQuay, maySang, ghiVo, catVo, banDo, khungChan as chan } from '../shared/traidat.js?v=3';
const A = -12, B = 0, C = 12;
const khung = (x, y, z, dist, pitch = 5, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 41, up: up ?? 0.06 });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const CO = [1.72, 1.30, 1.12], BA = [A - 0.2, -0.5], BB = [B - 1.15, -0.45], BC = [C - 1.05, -0.45], MAY = [A - 2.75, 0.01, -1.75], MAYC = [C - 3.35, 0, -2.1];
// ── bầu trời: Trái Đất lúc ở gần (trang 1, 2), lúc lùi xa (trang 3); hướng chỗ bị đâm U0; Mặt Trăng trên mặt đất lúc gần, lúc xa
const GAN = { p: [-7.5, -14.2, -50], R: 26, v: 1.34, n: 27 }, XA = { p: [7.5, 7.6, -72], R: 17, v: 1.66, n: 20 }, U0 = [0.6185, 0.7183, 0.3192], RT = 10.5, RM = 6.4, GOCM = 52;
const TN = [C + 10, 9.6, -70], TF = [C - 3, 30.5, -146], RN = 17, RF = 6.4;
const MH = [C + 1.72, 0, -0.72], vongNho = (g) => { const a = g * Math.PI / 180; return [MH[0] + 0.46 * Math.cos(a), 0.86 - 0.23 * Math.sin(a), MH[2] + 0.398 * Math.sin(a)]; }, BG = [C + 1.62, 0, -0.62];
const dat = (o, ms = 0, t0 = 0) => ['call', 'dat', o, ms, t0];
const D0 = { xa: 0, theia: 0, hien: 0, chim: 0, seo: 0, bung: 0, tung: 0, gom: 0, tron: 0, g: 0, trangxa: 0, quanh: 0, nhanh: 0 };
const num = () => ['a', 'b', 'c'].map((k) => ['size', `num/${k}`, 1, 0]);
const troi = (o, ms = 0, t0 = 0) => [['call', 'vutru'], ...num(), dat({ ...D0, ...o }, ms, t0)];
const TRAI = ['traidat', 'theia', 'vanh', 'trangnon', 'trangto', 'num'];
const mem = (k) => k * k * (3 - 2 * k), kep = (v) => Math.max(0, Math.min(1, v)), tron3 = (a, b, k) => a.map((v, i) => v + (b[i] - v) * k);

const calls = {
  // đặt đích cho bầu trời: { tên: giá trị }, trôi tới đó trong ms, chờ t0
  dat(ctx, o, ms = 0, t0 = 0) { const { world, now } = ctx, V = (world.__ch4 ||= { V: {} }).V, ngay = now && !world.traveling; for (const [k, b] of Object.entries(o)) { const c = V[k] ||= { x: b, a: b, b, t: 1, ms: 1, cho: 0 }; c.a = c.x; c.b = b; c.t = 0; c.cho = ngay ? 0 : t0; c.ms = ngay ? 0 : ms; if (!c.ms && !c.cho) { c.x = b; c.t = 1; } } },
  // quả cầu đá chạm Trái Đất: chớp sáng, đất rung, vương miện lửa bung lên
  va(ctx) { const st = ctx.world.__ch4; calls.dat(ctx, { theia: 1, hien: 1 }, 0); calls.dat(ctx, { chim: 1 }, 620); calls.dat(ctx, { seo: 1 }, 380, 120); calls.dat(ctx, { bung: 1 }, 760, 160); if (!ctx.now && st) { st.chop = 1; st.rung = 1; } },
  rung(ctx, k = 1, chop = 0) { const st = ctx.world.__ch4; if (st && !ctx.now) { st.rung = k; st.chop = Math.max(st.chop || 0, chop); } },
  vutru(ctx) {
    const { world } = ctx, app = pc.Application.getApplication(), st = world.__ch4 ||= { V: {} }; if (st.chay) return; st.chay = true; Object.assign(st, { t: 20, rung: 0, chop: 0, xoay: 0, goc: 0, b0: 0, ng: 20 });
    const N = (r) => world.P.node(r), DEG = 180 / Math.PI, x = (k) => st.V[k]?.x ?? 0, co = (n, k) => { const r = n?.__rest?.s; if (r) n.setLocalScale(r.x * k, r.y * k, r.z * k); }, nut = (k) => { const n = N(`num/${k}`), r = n?.__rest?.s; return r ? kep(n.getLocalScale().x / r.x - 1) : 0; };
    // quầng sáng mềm
    const tam = document.createElement('canvas'); tam.width = tam.height = 256; const g2 = tam.getContext('2d'), gr = g2.createRadialGradient(128, 128, 0, 128, 128, 128); for (const [u, v] of [[0, 1], [0.12, 0.80], [0.28, 0.42], [0.5, 0.17], [0.75, 0.05], [1, 0]]) { const c = Math.round(255 * v); gr.addColorStop(u, `rgb(${c},${c},${c})`); } g2.fillStyle = gr; g2.fillRect(0, 0, 256, 256);
    const tex = new pc.Texture(app.graphicsDevice, { width: 256, height: 256, format: pc.PIXELFORMAT_RGBA8, mipmaps: true }); tex.setSource(tam); const mesh = pc.createMesh(app.graphicsDevice, [-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], { uvs: [0, 0, 1, 0, 1, 1, 0, 1], indices: [0, 1, 2, 0, 2, 3] });
    const quang = (hex) => { const m = new pc.StandardMaterial(); m.useLighting = false; m.useFog = false; m.diffuse = new pc.Color(0, 0, 0); m.emissive = new pc.Color().fromString(hex); m.emissiveMap = tex; m.blendType = pc.BLEND_ADDITIVE; m.depthWrite = false; m.cull = pc.CULLFACE_NONE; m.__unlit = true; m.update(); const mi = new pc.MeshInstance(mesh, m); mi.cull = false; const e = new pc.Entity('Quang'); e.addComponent('render', { meshInstances: [mi], castShadows: false, receiveShadows: false }); world.root.addChild(e); e.enabled = false; e.__c = m.emissive.clone(); e.__m = m; return e; };
    const qd = quang('#ff6a34'), qc = quang('#ffe2a0'), qt = quang('#ff9a8c'), qm = quang('#ffd8a8'), ql = quang('#8cc8ff'), sang = (e, k, r, p, dz = 0) => { e.enabled = k > 0.01; if (!e.enabled) return; e.setPosition(p[0], p[1], p[2] + dz); e.setLocalScale(r, r, 1); if (Math.abs((e.__k || 0) - k) > 0.004) { e.__k = k; const c = e.__c; e.__m.emissive = new pc.Color(c.r * k, c.g * k, c.b * k); e.__m.update(); } };
    // đồ trên trời: không ăn sương; nút "sang…" tự sáng theo màu đỉnh; màn lửa mỏng thì cộng sáng
    const son = (k) => { const h = world.props[k]; if (!h?.__wrap || h.__son) return; h.__son = true; for (const rc of h.__wrap.findComponents('render')) for (const mi of rc.meshInstances) { const n = rc.entity.name; if (n.startsWith('sang')) { const m = new pc.StandardMaterial(); m.useLighting = false; m.useFog = false; m.diffuse = new pc.Color(0, 0, 0); m.emissive = new pc.Color(1, 1, 1); m.emissiveVertexColor = true; m.cull = n === 'sangDai' ? pc.CULLFACE_NONE : pc.CULLFACE_BACK; if (n === 'sangDai') { m.blendType = pc.BLEND_NORMAL; m.opacity = 0; m.depthWrite = false; st.dai = m; } m.__unlit = true; m.update(); mi.material = m; } else { const m = mi.material; m.useFog = false; const e = { cau: [0.20, 0.035, 0.03], tron: k === 'trangto' ? [0.10, 0.075, 0.07] : [0.24, 0.06, 0.05], von: [0.24, 0.06, 0.03], da: [0.03, 0.06, 0.08] }[n]; if (e) m.emissive = new pc.Color(...e); m.update(); } } };
    const TG = []; world.root.forEach((e) => { if (/^(Terrain_World|Z_c__|Z_\w+__distant)/.test(e.name)) TG.push([e, 'dat', e.getLocalPosition().clone()]); else if (/^Z_manh__/.test(e.name)) TG.push([e, 'manh', null]); else if (/^Z_nen__/.test(e.name)) TG.push([e, 'sao', null]); else if (/^Z_[ab]__/.test(e.name)) TG.push([e, 'kinh', null]); });
    const Q = new pc.Quat(), Q2 = new pc.Quat(), v3 = new pc.Vec3(), rn = (i) => { const s = Math.sin(i * 91.7 + 3) * 43758.5; return s - Math.floor(s); }; let g0 = -1;
    const buoc = (dt) => {
      dt = Math.min(0.05, dt); const t = st.t += dt, P = world.props; for (const k of [...TRAI.slice(0, 5), 'mohinh']) son(k);
      for (const c of Object.values(st.V)) { if (c.t >= 1) continue; if (c.cho > 0) { c.cho -= dt * 1000; continue; } c.t = c.ms ? Math.min(1, c.t + dt * 1000 / c.ms) : 1; c.x = c.a + (c.b - c.a) * mem(c.t); }
      st.rung = Math.max(0, st.rung - dt * 0.62); st.chop = Math.max(0, st.chop - dt * 1.15);
      // mặt đất hiện lên, vòm sao tan đi
      const g = x('g'); if (g !== g0) { g0 = g; for (const [e, loai, p] of TG) { if (loai === 'dat') { e.enabled = g > 0.002; e.setLocalPosition(p.x, p.y - 34 * (1 - g) ** 2, p.z); } else if (loai !== 'manh') e.enabled = g < 0.998; } }
      const km = Math.max(0, x('tung') * 1.6 - 0.6) * kep(1 - 2 * g); if (km !== st.km) { st.km = km; for (const [e, loai] of TG) if (loai === 'manh') { e.enabled = km > 0.01; for (const mi of e.render?.meshInstances || []) { const m = mi.material; m.opacity = km; m.blendType = km < 0.99 ? pc.BLEND_NORMAL : pc.BLEND_NONE; m.depthWrite = km >= 0.99; m.update(); } } } if (km > 0.01) for (const [e, loai] of TG) if (loai === 'manh') e.setLocalPosition(0, 0.14 * Math.sin(t * 0.7), 0);
      if (g > 0 && g < 0.998) for (const [e, loai] of TG) if (loai === 'sao') for (const mi of e.render?.meshInstances || []) { const m = mi.material; m.opacity = 1 - g; m.blendType = pc.BLEND_NORMAL; m.depthWrite = false; m.update(); } else ; else if (g === 0 && st.mo) for (const [e, loai] of TG) if (loai === 'sao') for (const mi of e.render?.meshInstances || []) { const m = mi.material; m.opacity = 1; m.blendType = pc.BLEND_NONE; m.depthWrite = true; m.update(); } st.mo = g > 0;
      const vt = 1 - g, xa = x('xa'), R = GAN.R + (XA.R - GAN.R) * xa, rg = 0.9 * st.rung ** 1.5, E = tron3(GAN.p, XA.p, xa); E[1] -= 70 * g * g; const E0 = E.slice(); E[0] += rg * Math.sin(t * 31); E[1] += rg * 0.8 * Math.sin(t * 37 + 1); const nghieng = GAN.n + (XA.n - GAN.n) * xa;
      for (const k of TRAI.slice(0, 5)) if (P[k]) P[k].__anim = null;
      const td = P.traidat; if (td) { td.enabled = vt > 0.01; td.setPosition(...E); td.setLocalScale(R, R, R); td.setLocalEulerAngles(0, 0, 0); st.xoay += dt * (0.5 + 2.6 * xa); N('traidat/cau')?.setLocalEulerAngles(0, st.xoay, 8); N('traidat/sangKhe')?.setLocalEulerAngles(0, st.xoay, 8);
        const s = N('traidat/sangSeo'), b = N('traidat/sangBung'), ks = x('seo'), kb = x('bung'); if (s) { s.enabled = ks > 0.02; co(s, ks * (1 + 0.05 * Math.sin(t * 3.1))); } if (b) { b.enabled = kb > 0.02; co(b, kb * (1 + 0.07 * Math.sin(t * 5.3) + 0.04 * Math.sin(t * 9))); } }
      sang(qd, vt * (0.50 + 0.05 * Math.sin(t * 1.3) + 0.4 * st.rung), R * 2.0, E, -R * 0.55);
      // quả cầu đá lạ
      const th = P.theia, p0 = x('theia'), p = p0 + (1 - p0) * nut('a'), chim = x('chim'); if (th) { th.enabled = x('hien') > 0.5 && chim < 0.98 && xa < 0.5 && g < 0.5; const q = (1 - p) * 88, cx = R + RT * 0.72 - RT * 1.5 * chim, s = RT * (1 - 0.55 * chim); th.setPosition(E0[0] + U0[0] * cx + 0.48 * q, E0[1] + U0[1] * cx + 0.15 * q, E0[2] + U0[2] * cx - 0.86 * q); th.setLocalScale(s, s, s); N('theia/da')?.setLocalEulerAngles(t * 5, t * 11, 12); sang(ql, th.enabled ? 0.42 * (1 - chim) : 0, s * 2.1, th.getPosition().toArray?.() || [th.getPosition().x, th.getPosition().y, th.getPosition().z], -s); }
      const ch = [E0[0] + U0[0] * (R + 3), E0[1] + U0[1] * (R + 3), E0[2] + U0[2] * (R + 3)]; sang(qc, Math.min(1, st.chop * 1.2 + 0.34 * x('bung') * vt), 9 + 26 * st.chop ** 0.5, ch, 5);
      // vành mảnh vỡ: tung lên từ chỗ bị đâm, quay quanh, rồi dồn về một chỗ thành Mặt Trăng
      const nb = N('num/b'); if (nb) { const q = nb.getLocalRotation(), a = 2 * Math.atan2(q.y, q.w) * DEG, d = ((a - st.b0) % 360 + 540) % 360 - 180; st.b0 = a; st.goc += d; } st.goc += dt * 7;
      const va = P.vanh, tung = x('tung'), g1 = x('gom'), gom = g1 + (1 - g1) * nut('b'), Rv = R * (GAN.v + (XA.v - GAN.v) * xa); Q.setFromEulerAngles(-nghieng, 0, -9); Q2.copy(Q).invert();
      const cho = (goc, r, y = 0) => { const a = goc / DEG; return v3.set(r * Math.sin(a), y, r * Math.cos(a)); };
      if (va) { va.enabled = tung > 0.005 && gom < 0.995 && vt > 0.01; if (va.enabled) { va.setPosition(...E0); va.setLocalScale(Rv, Rv, Rv); va.setRotation(Q); const u0 = Q2.transformVector(new pc.Vec3(...U0)).mulScalar(R / Rv), z = Q2.transformVector(new pc.Vec3(0, 1, 0));
        for (let i = 0; i < 16; i++) { const n = N(`vanh/sangM${i + 1}`); if (!n) continue; const u = mem(kep(tung * 1.55 - rn(i) * 0.55)), goc = ((i * 22.5 - st.goc) % 360 + 360) % 360, xaM = ((goc - GOCM) % 360 + 540) % 360 - 180, w = mem(kep(gom * 1.5 - ((i * 7) % 16) / 15 * 0.5)), gc = GOCM + xaM * (1 - w), c = cho(gc, 1, 0.03 * Math.sin(i * 2.1 + t * 0.6)).clone(), nay = Math.sin(Math.PI * u) * (0.35 + 0.35 * rn(i + 9));
          n.setLocalPosition(u0.x + (c.x - u0.x) * u + (c.x * 0.5 + z.x) * nay, u0.y + (c.y - u0.y) * u + (c.y * 0.5 + z.y) * nay, u0.z + (c.z - u0.z) * u + (c.z * 0.5 + z.z) * nay); n.setLocalEulerAngles(0, gc + 90, t * 9 * (i % 2 ? 1 : -1)); const s = (0.25 + 0.75 * u) * (1 - w) ** 0.6 * (0.82 + 0.36 * xa); n.enabled = s > 0.02; co(n, s); }
        const dai = N('vanh/sangDai'), kd = kep(tung * 2 - 1) * (1 - gom) * vt * (0.26 + 0.5 * xa); if (dai) { dai.enabled = kd > 0.01; dai.setLocalEulerAngles(0, -st.goc, 0); if (st.dai && Math.abs((st.kd || 0) - kd) > 0.01) { st.kd = kd; st.dai.opacity = kd; st.dai.update(); } } } }
      const tn = P.trangnon, tr = x('tron'); if (tn) { tn.enabled = gom > 0.03 && vt > 0.01; if (tn.enabled) { const m = Q.transformVector(cho(GOCM, Rv)), s = RM * (0.28 + 0.72 * mem(gom)), pm = [E0[0] + m.x, E0[1] + m.y + 0.25 * Math.sin(t * 0.9), E0[2] + m.z]; tn.setPosition(...pm); tn.setLocalScale(s, s, s); const a = N('trangnon/von'), b = N('trangnon/tron'); if (a) { a.enabled = tr < 0.97; co(a, 1.02 - 0.24 * tr); a.setLocalEulerAngles(t * 6, t * 15, 0); } if (b) { b.enabled = tr > 0.03; co(b, 0.72 + 0.28 * tr); b.setLocalEulerAngles(0, t * 7, 6); } sang(qt, vt * (0.30 + 0.35 * mem(gom) + 0.3 * Math.sin(Math.PI * tr)), s * 2.3, pm, -3); } else sang(qt, 0); }
      // Mặt Trăng nhìn từ mặt đất
      const tt = P.trangto; if (tt) { tt.enabled = g > 0.02; const x0 = x('trangxa'), k = x0 + (0.72 - x0) * (x0 < 0.72 ? nut('c') : 0), pt = tron3(TN, TF, k), s = RN + (RF - RN) * k; pt[1] -= 46 * (1 - g); tt.setPosition(...pt); tt.setLocalScale(s, s, s); N('trangto/tron')?.setLocalEulerAngles(4, -6 + 5 * Math.sin(t * 0.06), -8); sang(qm, g * (0.34 - 0.08 * k), s * 2.1, pt, -s * 1.1); }
      // mô hình của Lịch Nhỏ
      if (P.mohinh?.enabled) { st.tq = (st.tq || 0) + dt * (24 + 330 * x('nhanh')); N('mohinh/td')?.setLocalEulerAngles(0, st.tq, 0); } if (P.trangbe?.enabled && x('quanh') > 0.5) { st.ng += dt * 42; P.trangbe.__anim = null; P.trangbe.setPosition(...vongNho(st.ng)); }
      if (P.mtg?.enabled && P.mtg.__wrap && g < 0.5) P.mtg.__wrap.setLocalPosition(0, 0.04 + 0.04 * Math.sin(t * 1.2), 0); else P.mtg?.__wrap?.setLocalPosition(0, 0, 0);
    };
    app.on('update', buoc); buoc(0.016);
  },
};
const hien = (k, p, r = [0, 0, 0], s = 1) => [['show', k], ['put', k, p, r, 0, 0], ['size', k, s, 0]];
const cat = (...ks) => ks.flatMap((k) => [['size', k, 1, 0], ['hide', k]]);
const moHinh = () => [...hien('mohinh', MH), ['show', 'trangbe'], dat({ quanh: 1 })];
const bangDat = (trang = 0.43, mong = 1) => [...hien('bang', BG, [0, -12, 0], 1.18), ['move', 'bang/trang', [trang, 0, 0], 0], ['size', 'bang/mong', [mong, 1, 1], 0]];

export const CHAPTER_SCRIPT = {
  n: 4, id: 'traidat-ch04', v: 1, icon: '🌕',
  cast: [], calls, dress: [],
  moods: {
    toi: { tint: [1.0, 0.97, 0.98], sun: '#ffe4d4', k: 1.10, dir: [-5, 6.4, 8.6], ambient: [0.19, 0.17, 0.27], clear: [0.24, 0.24, 0.52], exposure: 1.0, fog: '#3c3c88', fs: 900, fe: 2000, glow: 1, sky: ['#4c509e', '#5458a8', '#6464b0', '#7468b0', '#8470b4'], cloud: ['#ffffff', '#bad5e9', 0], stars: 0, orb: 0 },
    dusk: { tint: [1.0, 0.965, 0.97], sun: '#ffdccc', k: 1.12, dir: [-5, 6.4, 8.6], ambient: [0.20, 0.17, 0.27], clear: [0.26, 0.24, 0.52], exposure: 1.0, fog: '#44408c', fs: 900, fe: 2000, glow: 1, sky: ['#4c509e', '#5a5aa8', '#6c64b0', '#8070b4', '#9c7cb8'], cloud: ['#ffffff', '#bad5e9', 0], stars: 0, orb: 0 },
    cam: { tint: [1.0, 0.975, 0.95], sun: '#ffdcb0', k: 1.13, dir: [-5.6, 6.2, 8.4], ambient: [0.18, 0.16, 0.24], clear: [0.5, 0.46, 0.76], exposure: 1.0, fog: '#eca890', fs: 34, fe: 120, glow: 0.8, sky: ['#3a58b4', '#5068c0', '#7c7ccc', '#e09ca4', '#ffbe7c'], cloud: ['#ffd8c0', '#b880a4', 0.7], stars: 0.6, orb: 0 },
    ngay: { tint: [1.0, 0.99, 0.965], sun: '#fff0cc', k: 1.18, dir: [-6, 6.6, 8.2], ambient: [0.16, 0.16, 0.21], clear: [0.6, 0.72, 0.9], exposure: 1.0, fog: '#f8d0a8', fs: 34, fe: 120, glow: 0.5, sky: ['#4a8cdc', '#62a4ea', '#90bcf0', '#f6d4bc', '#ffe0a0'], cloud: ['#fff2dc', '#e4b4a8', 0.9], stars: 0, orb: 0 },
    dem: { tint: [0.90, 0.90, 1.0], sun: '#f0dcdc', k: 1.06, dir: [-4.6, 6.8, 8.6], ambient: [0.21, 0.20, 0.32], clear: [0.3, 0.34, 0.66], exposure: 1.03, fog: '#9c7cac', fs: 34, fe: 125, glow: 0.95, sky: ['#26388c', '#3448a0', '#5860b4', '#a080bc', '#f0a48c'], cloud: ['#d8b8d0', '#7868a8', 0.6], stars: 1, orb: 0 },
  },
  props: {
    ...doChung({ mtg: MAY, zone: 'a', yaw: 16 }), mtg: { first: true, at: MAY, rot: [0, 16, 0] },
    // không ghi zone: đồ trên trời phải còn nguyên khi cả nhóm chạy sang khu khác
    num: { first: true, at: [0, -40, -60], thoang: true }, traidat: { first: true, at: GAN.p, thoang: true }, theia: { first: true, at: [60, 40, -150], hidden: true, thoang: true }, vanh: { at: GAN.p, hidden: true, thoang: true }, trangnon: { at: XA.p, hidden: true, thoang: true }, trangto: { at: TN, hidden: true, thoang: true },
    mohinh: { zone: 'c', at: MH, hidden: true }, trangbe: { zone: 'c', at: vongNho(20), hidden: true, thoang: true }, bang: { zone: 'c', at: BG, hidden: true },
    tem: { zone: 'c', at: [C, 1.4, 0], hidden: true },
  },
  scenes: [
    // ═════ trang 1 · ban công bên Trái Đất nóng
    { zone: 'a', light: 'toi', title: 'Cách đây khoảng 4,5 tỉ năm',
      camera: chan(A + 0.15, 6.5, { pitch: 1, zt: -1.4 }), close: chan(A - 0.1, 3.6),
      startActors: { com: { x: A - 0.30, z: -0.62, yaw: 8 }, ti: { x: A - 1.04, z: -0.30, yaw: 16 }, lichnho: { x: A + 0.44, z: -0.34, yaw: -12 }, sao: { x: A + 0.96, y: 1.14, z: -0.65, yaw: -20 } },
      setup: [...troi({}), ['hide', 'bong']],
      cham: [{ goc: 't1.c1', at: [A + 2.0, 1.5, -6], tu: 1, den: 3 }, { goc: 't1.c2', at: 'theia', tu: 4 }, { goc: 't1.c3', at: 'com', d: [0, 0.42, 0], tu: 5 }],
      beats: [
        { goc: 't1.l1', focus: chan(A + 0.15, 6.5, { pitch: 1, zt: -1.4 }), do: [['hide', 'mtg'], ...congMo(A - 0.7, -2.3, 8, 800), ...[['ti', -1.14, -1.7], ['com', -0.64, -2.0], ['lichnho', -0.14, -1.65]].map(([id, x, z]) => ['enter', id, [A + x, z], [A, 2]]), ['enter', 'sao', [A - 0.7, -2.1], [A, 2]],
          ['delay', 700, ['put', 'mtg', [A - 1.4, 0.45, -2.5], [0, 16, 0], 0, 0]], ['delay', 700, ['show', 'mtg']], ['delay', 710, ['size', 'mtg', 1, 1100, 0.15]], ['delay', 710, ['put', 'mtg', MAY, [0, 16, 0], 1300, 0.6]],
          ...sau(1300, ['walk', 'lichnho', [A + 0.44, -0.34], [A + 0.3, 2], 1.7]), ...sau(1900, ['walk', 'com', [A - 0.30, -0.62], [A, 2], 1.5]), ...sau(2500, ['walk', 'ti', [A - 1.04, -0.30], [A - 0.5, 2], 1.5]), ...sau(1500, ['fly', 'sao', [A + 0.96, 1.14, -0.65], [A + 0.4, 2], 1.5]), ...sau(4000, ...congDong(600)), ...sau(4300, ...bongMo(...BA, CO))] },
        { goc: 't1.l2', focus: chan(A - 1.05, 4.3, { pitch: 3, yaw: 6, zt: -1.1 }), do: [['hide', 'cong'], ...bongDat(...BA, CO), ...kimQuay(4, 2400), noi('lichnho', [A - 1.4, 0.9], 'pointAt'), ...sau(2100, noi('lichnho', [A - 0.2, 2.2])), im('com', [A - 1.9, 0.2]), im('ti', [A - 2.0, 0.3])] },
        { goc: 't1.l3', focus: chan(A + 0.35, 4.4, { yaw: -3, pitch: 0, zt: -1.0 }), do: [noi('com', [A + 0.3, 1.8], 'gasp'), ...sau(1500, noi('com', [A + 1.3, 0.1], 'pointAt')), im('lichnho', 'com'), im('ti', [A + 0.4, 0.9], 'gasp')] },
        { goc: 't1.l4', focus: chan(A + 1.05, 4.6, { yaw: -11, pitch: -1.5, zt: -1.0 }), do: [dat({ hien: 1 }), dat({ theia: 0.16 }, 4200), ['fly', 'sao', [A + 1.02, 1.30, -0.35], [A + 0.6, 2.2], 0.8], ...sau(500, noi('sao', [A + 0.8, 2.2], 'cheer')), ...sau(1900, noi('sao', [A + 2.0, 0.6], 'pointAt')), im('com', [A + 1.4, 0.4]), im('lichnho', [A + 1.4, 0.8])] },
        { goc: 't1.l5', focus: chan(A + 0.95, 4.0, { yaw: -10, pitch: -0.5, zt: -0.9 }), do: [dat({ hien: 1, theia: 0.16 }), dat({ theia: 0.26 }, 4500), ['fly', 'sao', [A - 0.68, 1.22, -0.95], [A + 0.6, 1.2], 1.1], noi('lichnho', [A + 0.4, 2.2], 'holdShow'), ...sau(1900, noi('lichnho', [A + 1.6, 0.8], 'pointAt')), im('com', 'lichnho'), im('ti', 'lichnho')] },
        { goc: 't1.l6', focus: chan(A + 0.15, 4.3, { yaw: -12, pitch: -0.5, zt: -0.9 }), do: [dat({ theia: 0.26 }), dat({ theia: 0.38 }, 4500), ['walk', 'ti', [A - 0.92, -0.18], [A - 0.3, 2], 1.0], ...sau(600, noi('ti', [A - 0.5, 2.2], 'gasp')), ...sau(2200, noi('ti', [A + 1.0, 0.9], 'pointAt')), im('com', [A + 0.4, 1.2], 'gasp'), im('lichnho', [A - 0.4, 1.4])] },
        { goc: 't1.l7', focus: chan(A - 0.05, 3.5, { yaw: -2, pitch: 2 }), do: [dat({ theia: 0.38 }), noi('lichnho', [A + 0.1, 2.2], 'wave'), ...sau(1900, noi('lichnho', [A + 0.1, 2.2])), im('com', 'lichnho'), im('ti', 'lichnho'), ['glow', 'bong', 0.45, 700, 0, '#9fe6ff'], ...sau(1500, ['glow', 'bong', 0, 900, 0.45, '#9fe6ff'])] },
      ] },
    // ═════ trang 2 · cú va chạm
    { zone: 'a', light: 'toi', title: 'Cú va chạm lớn', travelMs: 1600,
      camera: chan(A + 0.9, 6.9, { yaw: -7, pitch: -1, zt: -1.6 }), close: chan(A - 0.1, 3.6),
      startActors: { com: { x: A - 0.16, z: -0.30, yaw: 10 }, ti: { x: A - 0.92, z: -0.70, yaw: 16 }, lichnho: { x: A + 0.58, z: -0.62, yaw: -8 }, sao: { x: A - 1.30, y: 1.24, z: -0.45, yaw: 18 } },
      setup: [...troi({ hien: 1, theia: 0.38 }), ['hide', 'cong'], ['show', 'mtg'], ...bongDat(...BA, CO)],
      cham: [{ goc: 't2.c1', at: [A + 2.0, 1.4, -6], tu: 1, den: 3 }, { goc: 't2.c2', at: [A + 1.0, 1.75, -4], tu: 5 }, { goc: 't2.c3', at: 'ti', d: [0, 0.42, 0], tu: 1 }],
      beats: [
        { goc: 't2.l1', do: [im('com', [A + 1.2, 0.5], 'gasp'), im('ti', [A + 1, 0.6], 'pointAt'), im('lichnho', [A + 1.6, 0.6]), im('sao', [A + 0.6, 1.0])],
          interactive: { type: 'slider', hint: '☄️ Kéo cho quả cầu đá lao tới', from: '🪨', to: '🌍', goal: 0.95, settleMs: 2300, xem: '💥 Chạm rồi kìa!', focus: chan(A + 1.25, 6.9, { yaw: -8, pitch: -1.5, zt: -1.6 }), drive: [['size', 'num/a', 2, 1]],
            steps: [{ at: 0.5, do: [im('ti', [A + 1, 0.8], 'gasp'), im('sao', [A + 0.6, 1.0], 'gasp')] }, { at: 0.94, do: [['call', 'va'], im('com', [A + 0.9, 0.9], 'gasp'), im('lichnho', [A + 1.4, 0.9], 'gasp')] }],
            onDone: [dat({ theia: 1, hien: 1, chim: 1, seo: 1, bung: 1 }), ...num()] } },
        { goc: 't2.l2', focus: chan(A + 1.15, 5.8, { yaw: -8, pitch: -1, zt: -1.4 }), do: [...num(), dat({ theia: 1, chim: 1, seo: 1, bung: 1 }), ['call', 'rung', 1.5, 0.55], ['emit', 'sparks', [A + 3.2, 2.4, -4.6], { ms: 1600, rate: 40, area: [0.8, 0.4, 0.2], co: 4 }], im('com', [A + 0.5, 1.6], 'gasp'), im('ti', [A, 1.4], 'gasp'), im('sao', [A - 0.4, 1.8], 'gasp'), im('lichnho', [A + 0.9, 1.5])] },
        { goc: 't2.l3', focus: chan(A + 0.35, 3.7, { yaw: -4, pitch: 1 }), do: [noi('lichnho', [A + 0.3, 2.2], 'holdShow'), ...sau(2000, noi('lichnho', 'com')), im('com', 'lichnho'), im('ti', 'lichnho')] },
        { goc: 't2.l4', focus: chan(A + 1.15, 7.0, { yaw: -7, pitch: -2, zt: -1.6 }), do: [dat({ tung: 1 }, 4200), dat({ bung: 0.35 }, 3800, 600), ['call', 'rung', 0.7, 0.4], ['emit', 'sparks', [A + 3.2, 2.5, -4.6], { ms: 2600, rate: 60, area: [1.2, 0.7, 0.2], co: 6 }], im('com', [A + 0.9, 0.9], 'pointAt'), im('ti', [A + 0.6, 1.2], 'cheer'), im('lichnho', [A + 1.2, 1.1]), ['fly', 'sao', [A - 0.56, 1.24, -1.0], [A, 1.6], 0.7]] },
        { goc: 't2.l5', focus: chan(A + 0.1, 3.0, { yaw: -2, pitch: 2 }), do: [dat({ tung: 1, bung: 0.3 }), noi('com', [A + 0.1, 2.2], 'gasp'), ...sau(1800, noi('com', 'lichnho')), im('lichnho', 'com'), im('ti', [A, 1.4])] },
        { goc: 't2.l6', focus: chan(A + 0.3, 3.1, { yaw: 3, pitch: 2 }), do: [noi('lichnho', [A + 0.3, 2.2], 'wave'), ...sau(1400, noi('lichnho', 'com')), im('com', 'lichnho'), im('ti', 'lichnho')] },
        { goc: 't2.l7', focus: chan(A + 0.95, 4.5, { yaw: -5, pitch: 0, zt: -1.0 }), do: [noi('lichnho', [A + 1.6, 0.9], 'pointAt'), ...sau(1900, noi('lichnho', [A + 0.5, 2.2])), im('com', [A + 1.2, 0.5]), im('ti', [A + 0.5, 1.2])] },
        { goc: 't2.l8', focus: chan(A - 0.05, 4.5, { yaw: -4, pitch: -1, zt: -1.0 }), do: [dat({ bung: 0 }, 1500), ['fly', 'sao', [A - 0.56, 1.42, -0.30], [A - 0.1, 2.2], 0.9], ...sau(700, noi('sao', [A - 0.2, 2.2], 'cheer')), ...sau(2600, noi('sao', [A + 0.6, 1.2], 'pointAt')), im('com', [A - 0.4, 1.5], 'clap'), im('ti', [A - 0.3, 1.5], 'cheer'), ['emit', 'sparks', [A + 0.6, 2.2, -3.6], { ms: 3000, rate: 20, area: [3.0, 0.5, 0.2], co: 2 }]] },
      ] },
    // ═════ trang 3 · vành lửa vón thành Mặt Trăng
    { zone: 'b', light: 'dusk', title: 'Mảnh vỡ vón lại', travelMs: 5200,
      camera: chan(B + 0.75, 7.2, { yaw: -3, pitch: -1, zt: -1.9 }), close: chan(B - 1.1, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: B - 1.22, z: -0.64, yaw: 14 }, ti: { x: B - 1.96, z: -0.32, yaw: 20 }, lichnho: { x: B - 0.46, z: -0.30, yaw: -6 }, sao: { x: B - 0.80, y: 1.42, z: -0.85, yaw: 4 } },
      setup: [...troi({ xa: 1, tung: 1, chim: 1, theia: 1 }, 2600), ...bongDat(...BB, CO), ['hide', 'cong']],
      cham: [{ goc: 't3.c1', at: 'trangnon', tu: 3, den: 7 }, { goc: 't3.c2', at: [B + 1.1, 2.0, -5], tu: 4 }, { goc: 't3.c3', at: 'lichnho', d: [0, 0.42, 0], tu: 1 }],
      beats: [
        { goc: 't3.l1', focus: chan(B + 0.85, 7.2, { yaw: -3, pitch: -1, zt: -1.9 }), do: [im('com', [B + 0.3, 0.9], 'pointAt'), im('ti', [B, 1.0], 'gasp'), im('lichnho', [B + 1.0, 0.8]), im('sao', [B + 0.4, 1.4], 'cheer')] },
        { goc: 't3.l2', focus: chan(B + 0.35, 4.8, { yaw: -5, pitch: 0, zt: -1.2 }), do: [dat({ gom: 0, tron: 0 }), ...num(), noi('lichnho', [B - 0.3, 2.2], 'holdShow'), ...sau(1900, noi('lichnho', [B + 0.9, 0.7], 'pointAt')), im('com', 'lichnho'), im('ti', 'lichnho')],
          interactive: { type: 'quay', hint: '🔥 Xoay vành lửa cho mảnh vỡ dính lại', prop: 'num/b', at: XA.p, vong: 3, size: 230, settleMs: 900, focus: chan(B + 1.2, 7.2, { yaw: -5, pitch: -2, zt: -1.9 }), drive: [['size', 'num/b', 2, 1]], eachVong: [['emit', 'sparks', [B + 2.6, 2.1, -5.2], { n: 16, area: [1.6, 0.4, 0.2], co: 2.4 }]],
            onDone: [dat({ gom: 1 }), ...num(), im('com', [B - 0.6, 2.2], 'cheer'), im('ti', [B - 1.3, 2.2], 'clap'), im('sao', [B - 0.3, 2], 'cheer')] } },
        { goc: 't3.l3', focus: chan(B + 0.15, 4.8, { yaw: -9, pitch: 0, zt: -1.0 }), do: [...num(), dat({ gom: 1, tron: 0 }), ['walk', 'ti', [B - 1.82, -0.16], [B - 1, 2], 1.0], ...sau(600, noi('ti', [B - 1.2, 2.2])), ...sau(2100, noi('ti', [B - 1.0, 2.2], 'cheer')), im('com', 'ti'), im('lichnho', 'ti')] },
        { goc: 't3.l4', focus: chan(B + 1.3, 6.2, { yaw: -8, pitch: -2, zt: -1.6 }), do: [dat({ gom: 1 }), dat({ tron: 1 }, 2600, 500), ['emit', 'sparkle', [B + 3.4, 2.5, -4.8], { ms: 3000, rate: 12, area: [0.9, 0.7, 0.2] }], im('com', [B + 0.5, 0.9], 'gasp'), im('ti', [B - 0.2, 1.2], 'pointAt'), im('lichnho', [B + 0.8, 1.0]), im('sao', [B + 0.3, 1.4])] },
        { goc: 't3.l5', focus: chan(B + 0.35, 4.9, { yaw: -9, pitch: 0, zt: -1.0 }), do: [dat({ gom: 1, tron: 1 }), noi('lichnho', [B - 0.2, 2.2], 'cheer'), ...sau(1900, noi('lichnho', [B + 1.1, 0.8], 'pointAt')), im('com', [B + 0.1, 1.2], 'clap'), im('ti', [B - 0.9, 1.6])] },
        { goc: 't3.l6', focus: chan(B + 0.25, 4.9, { yaw: -9, pitch: -0.5, zt: -1.0 }), do: [['fly', 'sao', [B + 0.10, 1.28, -0.45], [B + 0.1, 2.2], 0.9], ...sau(700, noi('sao', [B + 0.1, 2.2], 'cheer')), ...sau(2400, noi('sao', [B + 1.1, 1.0], 'pointAt')), im('com', [B - 0.4, 1.4]), im('lichnho', [B + 0.5, 1.3]), im('ti', [B - 0.9, 1.6])] },
        { goc: 't3.l7', focus: chan(B + 0.0, 4.5, { yaw: -11, pitch: 0, zt: -0.9 }), do: [['walk', 'com', [B - 1.16, -0.26], [B - 0.6, 2], 1.0], ...sau(600, noi('com', [B + 0.3, 1.0], 'wave')), ...sau(2300, noi('com', [B - 0.8, 2.2], 'cheer')), im('ti', [B - 1.0, 1.6], 'wave'), im('lichnho', [B - 0.4, 2.0], 'wave')] },
      ] },
    // ═════ trang 4 · mặt đất cam, Mặt Trăng khổng lồ
    { zone: 'c', light: 'cam', title: 'Mặt Trăng to trên trời', travelMs: 5600,
      camera: chan(C + 0.45, 7.2, { yaw: -2, pitch: -4, zt: -1.9 }), close: chan(C - 1.0, 3.6),
      leave: [...bongThu(CO), ...congMo(C - 3.3, 0.50, 52, 900)],
      startActors: { com: { x: C - 1.0, z: -0.34, yaw: 10 }, ti: { x: C - 1.80, z: -0.62, yaw: 16 }, lichnho: { x: C - 0.26, z: -0.62, yaw: -8 }, sao: { x: C + 0.26, y: 1.30, z: -0.55, yaw: -14 } },
      setup: [...troi({ xa: 1, tung: 1, chim: 1, theia: 1, gom: 1, tron: 1, g: 1 }, 2100, 500), ...bongDat(...BC, CO), ['size', 'bong', CO, 900, 0.05], ['show', 'mtg'], ['put', 'mtg', MAYC, [0, 18, 0], 0, 0], ['size', 'mtg', 1, 0], ...cat('mohinh', 'trangbe', 'bang')],
      cham: [{ goc: 't4.c1', at: 'mtg', d: [0, 0.75, 0.4], tu: 1 }, { goc: 't4.c2', at: [C + 1.5, 2.1, -6], tu: 1, den: 4 }, { goc: 't4.c3', at: 'sao', d: [0, 0.3, 0], tu: 1 }],
      beats: [
        { goc: 't4.l1', focus: chan(C + 0.45, 7.2, { yaw: -2, pitch: -3.5, zt: -1.9 }), do: [...sau(700, ...congDong(700)), im('com', [C, 0.9], 'gasp'), im('ti', [C - 0.8, 0.9], 'gasp'), im('lichnho', [C + 0.7, 0.9]), im('sao', [C + 0.8, 1.2], 'cheer')] },
        { goc: 't4.l2', focus: chan(C - 0.35, 3.9, { yaw: -5, pitch: -2, zt: -0.9 }), do: [['hide', 'cong'], noi('com', [C - 0.6, 2.2], 'cheer'), ...sau(1900, noi('com', [C + 0.7, 0.7], 'pointAt')), im('lichnho', 'com'), im('ti', [C - 0.5, 1.4])] },
        { goc: 't4.l3', focus: chan(C + 0.1, 4.2, { yaw: -3, pitch: -2, zt: -0.9 }), do: [noi('lichnho', [C + 0.1, 2.2], 'holdShow'), ...sau(2000, noi('lichnho', [C + 1.2, 0.6], 'pointAt')), im('com', 'lichnho'), im('ti', 'lichnho')] },
        { goc: 't4.l4', focus: chan(C - 1.05, 3.2, { yaw: -4, pitch: 0 }), do: [['walk', 'ti', [C - 1.72, -0.28], [C - 1.2, 2], 1.0], ...sau(600, noi('ti', [C - 1.2, 2.2], 'gasp')), ...sau(2100, noi('ti', 'lichnho')), im('com', 'ti'), im('lichnho', 'ti')] },
        { goc: 't4.l5', focus: chan(C + 0.45, 3.9, { yaw: -3, pitch: 2, zt: -0.8 }), do: [...hien('mohinh', MH), dat({ quanh: 0 }), ['size', 'mohinh', 1, 600, 0.05], ...hien('trangbe', vongNho(20)), ['size', 'trangbe', 1, 600, 0.05], ['fx', { at: 'mohinh', d: [0, 0.9, 0.3] }], noi('lichnho', [C + 0.1, 2.2], 'wave'), ...sau(1700, noi('lichnho', [C + 1.2, 0.5], 'pointAt')), im('com', [C + 1.0, 0.6]), im('ti', [C + 0.4, 1.0]), ['fly', 'sao', [C + 0.62, 1.08, -1.15], [C + 1.2, 1.0], 0.9]],
          interactive: { type: 'path', hint: '🌕 Dắt Mặt Trăng đi quanh Trái Đất', prop: 'trangbe', grab: [0, 0, 0], size: 84, tol: 80, helpMs: 4200, focus: khung(C + 0.75, 0.86, -0.7, 4.0, 6, -2, 0.03), path: Array.from({ length: 13 }, (_, i) => vongNho(20 + i * 30)), during: [['emit', 'sparkle', 'trangbe', { n: 2, co: 0.6 }]], duringMs: 260,
            onDone: [dat({ quanh: 1 }), ['fx', { at: 'mohinh', d: [0, 1.0, 0.3] }], im('com', [C - 0.4, 2.2], 'clap'), im('ti', [C - 1, 2.2], 'cheer'), im('sao', [C + 0.4, 2], 'cheer')] } },
        { goc: 't4.l6', focus: chan(C + 0.35, 4.6, { yaw: -2, pitch: 0, zt: -1.0 }), do: [...moHinh(), dat({ nhanh: 1 }, 500), ['turn', 'mtg/kim', [0, 0, 1480], 4600, [0, 0, 0]], ['light', 'ngay', 900], ...sau(1300, ['light', 'dem', 900]), ...sau(2600, ['light', 'ngay', 900]), ...sau(3900, ['light', 'cam', 900]), noi('lichnho', [C + 0.1, 2.2], 'holdShow'), ...sau(2200, noi('lichnho', [C + 1.2, 0.7], 'pointAt')), im('com', [C + 0.7, 1.2], 'gasp'), im('ti', [C - 0.4, 1.4], 'gasp')] },
        { goc: 't4.l7', focus: chan(C - 0.3, 3.5, { yaw: -3, pitch: 0 }), do: [['light', 'cam', 300], dat({ nhanh: 0 }, 900), ['fly', 'sao', [C - 0.62, 1.20, -0.20], [C - 0.5, 2.2], 0.9], ...sau(700, noi('sao', [C - 0.4, 2.2], 'gasp')), ...sau(2500, noi('sao', [C - 0.5, 2.2], 'cheer')), ['walk', 'com', [C - 1.18, -0.30], [C - 0.7, 2], 0.8], im('ti', 'sao', 'clap'), im('lichnho', 'sao')] },
      ] },
    // ═════ trang 5 · Mặt Trăng xa dần
    { zone: 'c', light: 'dem', title: 'Mặt Trăng xa dần', travelMs: 1700,
      camera: chan(C + 0.3, 6.0, { yaw: -3, pitch: -3, zt: -1.5 }), close: chan(C - 0.9, 3.6),
      startActors: { com: { x: C - 0.66, z: -0.62, yaw: 8 }, ti: { x: C - 2.02, z: -0.34, yaw: 20 }, lichnho: { x: C + 0.14, z: -0.34, yaw: -10 }, sao: { x: C - 1.34, y: 1.36, z: -0.75, yaw: 10 } },
      setup: [...troi({ xa: 1, tung: 1, chim: 1, theia: 1, gom: 1, tron: 1, g: 1 }), ['hide', 'cong'], ...bongDat(...BC, CO), ['show', 'mtg'], ['put', 'mtg', MAYC, [0, 18, 0], 0, 0], ['size', 'mtg', 1, 0], ...cat('mohinh', 'trangbe', 'bang'), ...catVo(), ['hide', 'bando'], ['hide', 'tem']],
      cham: [{ goc: 't5.c1', at: [C + 1.0, 1.95, -6], tu: 6, den: 7 }, { goc: 't5.c2', at: 'com', d: [0, 0.42, 0], tu: 3, den: 5 }, { goc: 't5.c3', at: 'ti', d: [0, 0.42, 0], tu: 8 }],
      beats: [
        { goc: 't5.l1', focus: chan(C + 0.3, 5.4, { yaw: -3, pitch: -2.5, zt: -1.3 }), do: [noi('lichnho', [C + 0.1, 2.2], 'holdShow'), ...sau(1800, noi('lichnho', [C + 1.0, 0.7], 'pointAt')), im('com', [C + 0.4, 0.9]), im('ti', [C - 1, 1.1]), im('sao', [C - 0.6, 1.4])] },
        { goc: 't5.l2', focus: chan(C + 0.75, 4.4, { yaw: -3, pitch: 0, zt: -0.9 }), do: [...bangDat(0, 1), ['size', 'bang', 1.18, 600, 0.05], ['fx', { at: 'bang', d: [0, 1.0, 0.3] }], noi('lichnho', [C + 0.3, 2.2]), ...sau(1700, noi('lichnho', [C + 1.2, 0.3], 'pointAt')), im('com', [C + 1.0, 0.5]), im('ti', [C + 0.4, 0.8])],
          interactive: { type: 'slider', hint: '⏳ Kéo năm tháng cho Mặt Trăng lùi xa', from: '🌕', to: '🌙', goal: 0.95, settleMs: 900, xem: '🌙 Xa dần rồi kìa!', focus: chan(C + 0.75, 5.9, { yaw: -3, pitch: -3.5, zt: -1.2 }), drive: [['size', 'num/c', 2, 1], ['move', 'bang/trang', [0.6, 0, 0], [0, 0, 0]]],
            steps: [{ at: 0.5, do: [im('com', [C + 0.5, 0.8], 'pointAt'), im('ti', [C - 0.6, 1.0], 'gasp')] }], onDone: [dat({ trangxa: 0.72 }), ...num(), ['move', 'bang/trang', [0.6, 0, 0], 0], im('sao', [C - 0.4, 1.8], 'cheer')] } },
        { goc: 't5.l3', focus: chan(C + 0.28, 3.7, { yaw: -2, pitch: 2 }), do: [...num(), dat({ trangxa: 0.72 }), ...bangDat(0.6, 1), ['fly', 'sao', [C - 1.16, 1.10, -0.95], [C - 0.6, 2], 0.8], ['walk', 'com', [C - 0.56, -0.40], [C - 0.1, 2], 0.9], ...sau(500, noi('com', [C - 0.2, 2.2], 'gasp')), ...sau(1900, noi('com', 'lichnho')), im('lichnho', 'com'), im('ti', 'com')] },
        { goc: 't5.l4', focus: khung(C + 0.85, 0.82, -0.5, 2.95, 3, -2, 0.06), do: [...bangDat(0.6, 1), ['size', 'bang/mong', [6, 1, 1], 3200, [1, 1, 1]], noi('lichnho', [C + 0.3, 2.2], 'wave'), ...sau(1500, noi('lichnho', [C + 1.0, 0.4], 'pointAt')), im('com', [C + 0.7, 0.7])] },
        { goc: 't5.l5', focus: chan(C - 0.05, 3.2, { yaw: 2, pitch: 2 }), do: [...bangDat(0.6, 6), noi('com', [C - 0.4, 2.2], 'holdShow'), ...sau(2000, noi('com', 'lichnho', 'gasp')), im('lichnho', 'com'), im('ti', 'com')] },
        { goc: 't5.l6', focus: chan(C + 0.25, 4.9, { yaw: -4, pitch: -3, zt: -1.0 }), do: [dat({ trangxa: 0.72 }), dat({ trangxa: 1 }, 5200), noi('lichnho', [C + 0.3, 2.2], 'holdShow'), ...sau(2100, noi('lichnho', [C + 1.0, 0.7], 'pointAt')), im('com', [C + 0.4, 0.9]), im('ti', [C - 0.6, 1.2])] },
        { goc: 't5.l7', focus: chan(C + 0.05, 4.4, { yaw: -4, pitch: -2, zt: -0.9 }), do: [dat({ trangxa: 1 }), noi('lichnho', [C + 0.9, 0.8], 'pointAt'), ...sau(2000, noi('lichnho', [C + 0.1, 2.2])), im('com', 'lichnho'), im('ti', [C - 0.6, 1.4])] },
        { goc: 't5.l8', focus: chan(C + 0.35, 3.9, { yaw: -2, pitch: 1, zt: -0.8 }), do: [...cat('bang'), ...moHinh(), ['size', 'mohinh', 1, 600, 0.05], ['fx', { at: 'mohinh', d: [0, 0.9, 0.3] }], ['fly', 'sao', [C + 0.72, 1.34, -0.40], [C + 0.6, 2.2], 1.4], ...sau(1100, noi('sao', [C + 0.5, 2.2], 'cheer')), ...sau(2900, noi('sao', [C + 1.4, 0.9], 'pointAt')), im('com', [C + 0.8, 0.9]), im('lichnho', [C + 1.0, 0.8]), im('ti', [C - 0.4, 1.0])] },
        { goc: 't5.l9', focus: khung(C - 1.42, 0.76, -0.3, 2.5, 11, 5), do: [...ghiVo([C - 1.8, 2.2], 0), im('com', 'ti'), im('lichnho', 'ti')] },
        { text: 'Mấy câu hỏi nhỏ nào!', do: [...catVo(), ...maySang(), ['fly', 'sao', [C - 1.12, 1.16, -0.95], [C - 0.8, 2.2], 1.3], im('com', [C - 0.5, 2.2], 'clap'), im('ti', [C - 1.6, 2.2]), im('lichnho', [C, 2.2])], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: chan(C - 0.05, 4.1, { pitch: 1, zt: -0.4 }), do: [...cat('mohinh', 'trangbe'), ['walk', 'lichnho', [C - 0.10, -0.34], [C + 0.2, 2.2], 1.0], ...banDo(4, [C + 1.02, 0.30, 0.42], { k: 0.92, yaw: -6 }), ...sau(900, im('com', [C + 0.3, 1.8], 'cheer')), im('ti', [C - 1.2, 2.2], 'clap'), ['fly', 'sao', [C - 0.35, 1.50, -0.75], [C + 0.3, 2.2], 1.2]] },
      ] },
  ],
};
