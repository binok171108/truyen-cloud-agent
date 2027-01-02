// Chương 10 · Biển đông vui kỳ lạ.  a: rạn hải miên ống vàng dưới nước trong (x -12) · b: vòm đá lớn và vườn hải miên (x 0) · c: bờ đá cát trống trơn có mỏm đá hình lưỡi (x 12)
// Bé làm: kéo ba dải vỏ ghép thành bọ ba thuỳ, bọ bò đi · chạm năm con mắt của Ô-pa-bi-ni-a cho mở lần lượt · kéo cho nước chảy qua hải miên, thức ăn được lọc vào ống · gõ nhịp cho sứa co dù bơi lên.
import { doChung, bongDat, bongThu, congMo, congDong, kimQuay, maySang, ghiVo, catVo, banDo, khungChan } from '../shared/traidat.js?v=3';
const A = -12, B = 0, C = 12;
const khung = (x, y, z, dist, pitch = 5, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 41, up: up ?? 0.06 });
const chan = (x, d, o = {}) => khungChan(x, d, { za: -0.20, zt: -0.6, ...o });
const ha = (c, d) => ({ ...c, target: [c.target[0], c.target[1] - d, c.target[2]] });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const CO = [1.72, 1.30, 1.12], BA = [A - 0.02, -0.45], BA2 = [A + 1.15, -0.45], BB = [B - 1.55, -0.45], BB2 = [B - 1.75, -0.45], BC = [C - 0.35, -0.45], MAY = [A - 2.95, 0, -2.05], MAYC = [C - 3.45, 0, -1.95];
// ── bảng ghép ba dải vỏ: KH = chỗ đứng của bảng; ba dải đặt trùng gốc KT thì khớp thành bọ
const KH = [A + 4.45, 0, -1.35], KT = [KH[0], 0.74, KH[2] + 0.05], DAI = { dait: [KH[0] - 0.84, 0.74, KH[2] + 0.30], daig: [KH[0] - 0.80, 0.74, KH[2] + 0.34], daip: [KH[0] + 0.66, 0.74, KH[2] + 0.30] };
const daiCho = { dait: [KH[0] - 1.14, 0.74, KH[2] + 0.30], daig: DAI.daig, daip: [KH[0] + 0.72, 0.74, KH[2] + 0.30] };
const khuonCat = () => [['hide', 'khuon'], ...Object.keys(daiCho).map((k) => ['hide', k])];
const BOL = [KH[0] - 0.1, 0, -0.62];
// ── Ô-pa-bi-ni-a
const OP = [B + 1.72, 1.34, -1.85], OG = -50, MI = [1, 2, 3, 4, 5], matNham = () => MI.flatMap((i) => [['show', `opa/mi${i}`], ['size', `opa/mi${i}`, 1, 0]]), matMo = () => MI.map((i) => ['hide', `opa/mi${i}`]);
const opaDat = (p = OP, g = OG) => [['show', 'opa'], ['put', 'opa', p, [0, g, 0], 0, 0], ['call', 'opa', 1]];
// ── hải miên lọc nước, sứa
const MI0 = [B - 4.50, 0, -1.62], HAT = [[-0.95, 0.42, 0.34], [-0.74, 0.86, 0.30], [0.86, 0.34, 0.36], [0.98, 0.72, 0.28], [-0.56, 0.20, 0.50], [0.52, 1.02, 0.30], [0.26, 0.30, 0.56], [-0.98, 1.10, 0.20]].map(([x, y, z]) => [MI0[0] + x, y, MI0[2] + z]), HK = HAT.map((_, i) => `hat${i + 1}`);
const HD = HAT.map((p, i) => [MI0[0] + [0, -0.38, 0.41][i % 3] - p[0], [0.62, 0.48, 0.44][i % 3] - p[1], MI0[2] + 0.02 - p[2]]);
const hatHien = () => HK.flatMap((k, i) => [['put', k, HAT[i], [0, 0, 0], 0, 0], ['size', k, 1.15, 0], ['show', k]]), hatCat = () => HK.map((k) => ['hide', k]);
const SX = B - 3.42, SZ = -2.15, SY = [1.20, 1.36, 1.52, 1.68, 1.84], suaDat = (y) => [['show', 'sua'], ['put', 'sua', [SX, y, SZ], [0, 20, 0], 0, 0]];
const botAt = (...L) => [['stop', 'bubbles'], ...L.map(([p, rate, co, area]) => ['emit', 'bubbles', p, { loop: true, rate, co, area: area || [0.07, 0.03, 0.05] }])];
const botA = () => botAt([[A + 2.7, 3.1, -4.2], 7, 2.6, [0.9, 0.3, 0.2]], [[A - 4.5, 1.4, -4.0], 5, 2.3, [0.9, 0.3, 0.3]], [[A + 0.5, 1.8, -4.5], 5, 2.4, [4, 1.4, 1]]);
const botB = () => botAt([[B - 4.9, 2.3, -3.8], 7, 2.6, [0.9, 0.3, 0.2]], [[B + 1.2, 3.4, -4.6], 6, 2.6, [1.8, 0.3, 0.2]], [[B - 0.5, 1.4, -3.6], 5, 2.4, [4.5, 1.2, 0.5]]);

const calls = {
  // lưới nắng trên cát: hai lớp trôi ngược nhau
  nang(ctx) {
    const { world } = ctx, st = world.__nang ||= {}; if (st.chay) return; st.chay = true; const L = ['la', 'lb'].flatMap((k, z) => [1, 2].map((i) => [world.props[k + i], [A, B - 0.6][z], i]));
    pc.Application.getApplication().on('update', () => { const t = performance.now() / 1000; for (const [e, x, i] of L) { if (!e?.enabled) continue; const s = i === 1 ? 1 : -1; e.setPosition(x + s * 0.17 * Math.sin(t * 0.55 + i), 0.030 + 0.008 * i, -1.45 + s * 0.13 * Math.cos(t * 0.47)); const k = 1.30 + 0.05 * Math.sin(t * 0.8 + i * 1.9); e.setLocalScale(k, 1, k * (1 + 0.05 * Math.sin(t * 1.1 + i))); } });
  },
  // các bạn nhỏ: chân bọ bước so le, râu đung đưa, Pi-kai-a lượn vòng. khu = khu đang xem
  ban(ctx, khu) {
    const { world } = ctx, st = world.__ban ||= {}; st.khu = khu; const V = { a: [A - 0.6, 2.05, -2.75, 2.4, 0.42], b: [B - 1.6, 2.75, -3.3, 2.6, 0.35], c: [C + 3.3, -0.10, -2.75, 1.5, 0.30] }; st.v = V[khu]; for (let i = 1; i <= 4; i++) world.props[`pika${i}`].enabled = khu !== 'c'; if (st.chay) return; st.chay = true; const N = (k, n) => world.P.node(`${k}/${n}`), cu = {};
    pc.Application.getApplication().on('update', (dt) => {
      const t = performance.now() / 1000;
      for (const k of ['bo', 'bo2', 'bo3', 'boL', 'hal']) { const e = world.props[k]; if (!e?.enabled) continue; const p = e.getPosition(), c = (cu[k] ||= { x: p.x, z: p.z, v: 0, f: 0 }), v = Math.hypot(p.x - c.x, p.z - c.z) / Math.max(dt, 0.004); c.x = p.x; c.z = p.z; c.v += (Math.min(v, 0.6) - c.v) * 0.15; c.f += dt * (2.2 + 26 * c.v); const g = (k === 'hal' ? 9 : 7) * (0.35 + Math.min(1, c.v * 5)), a = g * Math.sin(c.f * 2); if (k === 'hal') { N(k, 'ca')?.setLocalEulerAngles(a, 0, 0); N(k, 'cb')?.setLocalEulerAngles(-a, 0, 0); N(k, 'than')?.setLocalEulerAngles(0, 2.5 * Math.sin(t * 1.3), 3 * Math.sin(t * 1.7)); } else { N(k, 'ca')?.setLocalEulerAngles(0, a, 0); N(k, 'cb')?.setLocalEulerAngles(0, -a, 0); N(k, 'rau1')?.setLocalEulerAngles(8 * Math.sin(t * 2.1 + 1), 13 * Math.sin(t * 1.7), 0); N(k, 'rau2')?.setLocalEulerAngles(8 * Math.sin(t * 2.4), 13 * Math.sin(t * 1.9 + 2), 0); } }
      const [cx, cy, cz, rx, rz] = st.v; for (let i = 0; i < 4; i++) { const e = world.props[`pika${i + 1}`]; if (!e.enabled) continue; const s = i % 2 ? -1 : 1, w = s * (0.30 + 0.04 * i), u = t * w + i * 1.7, X = (q) => [cx + rx * (1 - 0.12 * i) * Math.cos(q), cz + rz * Math.sin(q)], p = X(u), q = X(u + w * 0.1); e.setPosition(p[0], cy + (st.khu === 'c' ? 0.03 : 0.20) * Math.sin(u * 2.3 + i) + (st.khu === 'c' ? 0 : 0.17 * (i % 3)), p[1]); e.setLocalEulerAngles(0, Math.atan2(q[0] - p[0], q[1] - p[1]) * 57.3 + 9 * Math.sin(t * 5 + i), 0); N(`pika${i + 1}`, 'duoi')?.setLocalEulerAngles(0, 24 * Math.sin(t * 5 + i - 1.1), 0); }
      const w = world.props.wiwa; if (w?.enabled) { const k = 1.25 * (1 + 0.025 * Math.sin(t * 1.9)); w.setLocalScale(k, 1.25 * (1 - 0.03 * Math.sin(t * 1.9)), k); }
    });
  },
  // Ô-pa-bi-ni-a: thân lượn sóng, vây vỗ nối nhau, vòi năm khúc uốn. voi: 'nghi' | 'gap'
  opa(ctx, on = 1) {
    const { world } = ctx, st = world.__opa ||= { g: [20, 42, 58, 46, 20], t: 0 }; st.on = on; if (!on) { world.props.opa.enabled = false; world.props.moi.enabled = false; } if (st.chay) return; st.chay = true;
    const NGHI = [20, 42, 58, 46, 20], XUONG = [48, 74, 84, 82, 78], CUON = [62, 104, 152, 200, 236], N = (n) => world.P.node(`opa/${n}`), D = 0.115, dat = (n, dy, dz = 0, ...g) => { const e = N(n); if (!e?.__rest) return null; const p = e.__rest.p; e.setLocalPosition(p.x, p.y + dy, p.z + dz); if (g.length) e.setLocalEulerAngles(...g); return e; };
    st.dau = (g, s, yaw) => { let y = -0.055, z = 0.49; for (const a of g) { y -= D * Math.sin(a / 57.3); z += D * Math.cos(a / 57.3); } return [s * z * Math.sin(yaw / 57.3), s * y, s * z * Math.cos(yaw / 57.3)]; };
    pc.Application.getApplication().on('update', (dt) => {
      if (!st.on || !world.props.opa.enabled) return; const t = performance.now() / 1000, w = 2.5;
      for (let k = 1; k <= 6; k++) { const q = t * w - k * 0.72, dy = (0.008 + 0.0085 * k) * Math.sin(q); dat(`k${k}`, dy, 0, 5 * Math.cos(q), 0, 0); const v = 20 * Math.sin(t * 3.6 - k * 0.78); dat(`vt${k}`, dy, 0, 0, 0, v); dat(`vp${k}`, dy, 0, 0, 0, -v); }
      dat('duoi', 0.068 * Math.sin(t * w - 5.1), 0, 9 * Math.cos(t * w - 5.1), 5 * Math.sin(t * 1.3), 0);
      const dh = 0.010 * Math.sin(t * w - 0.2); dat('dau', dh); for (let i = 1; i <= 5; i++) { dat(`mat${i}`, dh + 0.004 * Math.sin(t * 2 + i)); dat(`mi${i}`, dh + 0.004 * Math.sin(t * 2 + i)); }
      let dich = NGHI, mo = 6 + 8 * Math.sin(t * 1.5); if (st.gap) { const u = t - st.gap; dich = u < 1.7 ? XUONG : u < 2.2 ? XUONG : u < 4.4 ? CUON : NGHI; mo = u < 1.9 ? 30 : u < 4.1 ? 3 : 14; if (u > 5) st.gap = 0; }
      const e = 1 - Math.exp(-Math.min(dt, 0.1) * 3.2); st.mo = (st.mo ?? 6) + (mo - (st.mo ?? 6)) * e * 2; let y = 0, z = 0; for (let i = 0; i < 5; i++) { st.g[i] += (dich[i] - st.g[i]) * e; const a = st.g[i] + (st.gap ? 1.5 : 5) * Math.sin(t * 1.6 - i * 0.7); dat(`voi${i + 1}`, dh + y, z - D * i, a, 0, 0); y -= D * Math.sin(a / 57.3); z += D * Math.cos(a / 57.3); if (i === 4) { dat('kep1', dh + y, z - D * 5, a - st.mo, 0, 0); dat('kep2', dh + y, z - D * 5, a + st.mo, 0, 0); } }
      const m = world.props.moi; if (m.enabled && st.gap) { const u = t - st.gap, q = N('kep1').getPosition(); if (u > 2.0) { const g = st.g[4] / 57.3, yw = world.props.opa.getLocalEulerAngles().y; m.setPosition(q.x + 0.09 * Math.cos(g) * Math.sin(yw / 57.3), q.y - 0.09 * Math.sin(g) - 0.03, q.z + 0.09 * Math.cos(g) * Math.cos(yw / 57.3)); } if (u > 3.9) { const s = Math.max(0.02, 1.5 * (1 - (u - 3.9) / 0.5)); m.setLocalScale(s, s, s); if (u > 4.4) m.enabled = false; } }
    });
  },
  // vòi với xuống gắp mẩu thức ăn rồi cuộn về miệng
  gap(ctx, p, yaw, s) { const { world, now } = ctx, st = world.__opa, m = world.props.moi; if (now) { m.enabled = false; return; } const d = st.dau([48, 74, 84, 82, 78], s, yaw); m.enabled = true; m.setLocalScale(1.5, 1.5, 1.5); m.setPosition(p[0] + d[0], Math.max(0.01, p[1] + d[1] - 0.12), p[2] + d[2]); st.gap = performance.now() / 1000; },
  // sứa: dù co rồi mở; tu = 1 tự bơi, 0 chờ bé gõ
  sua(ctx, on = 1, tu = 1) {
    const { world } = ctx, st = world.__sua ||= { n: -9, kk: 0 }; st.on = on; st.tu = tu; if (!on) world.props.sua.enabled = false; if (st.chay) return; st.chay = true; const N = (n) => world.P.node(`sua/${n}`), cs = (e, x, y) => { const s = e?.__rest?.s; if (s) e.setLocalScale(s.x * x, s.y * y, s.z * x); };
    pc.Application.getApplication().on('update', () => { if (!st.on || !world.props.sua.enabled) return; const t = performance.now() / 1000; if (st.tu && t - st.n > 2.5) st.n = t; const u = t - st.n, k = u < 0.28 ? Math.sin(u / 0.28 * Math.PI / 2) : Math.exp(-(u - 0.28) * 2.6), x = 1 + 0.05 * Math.sin(t * 1.4) - 0.30 * k, y = 1 + 0.20 * k; for (const n of ['glassyDu', 'long', 'rua']) cs(N(n), x, y); for (let i = 1; i <= 3; i++) { const e = N(`tua${i}`); cs(e, x * (1 - 0.10 * k), 1 + 0.16 * k + 0.04 * Math.sin(t * 2 + i)); e?.setLocalEulerAngles(5 * Math.sin(t * 1.3 + i), 4 * Math.sin(t * 0.9 + i), 5 * Math.cos(t * 1.1 + i)); } });
  },
  co(ctx) { const st = ctx.world.__sua; if (ctx.now || !st) return; st.n = performance.now() / 1000; const p = ctx.world.props.sua.getPosition(); ctx.run(['emit', 'bubbles', [p.x, p.y - 0.15, p.z + 0.1], { n: 9, area: [0.22, 0.05, 0.1], co: 1.8 }]); },
  // sóng liếm bờ: hai dải bọt ra vào so le
  song(ctx, on = 1) { const { world } = ctx, st = world.__song ||= {}; st.on = on; if (st.chay) return; st.chay = true; pc.Application.getApplication().on('update', () => { if (!st.on) return; const t = performance.now() / 1000; for (const i of [1, 2]) { const e = world.props[`mep${i}`]; if (!e.enabled) continue; const u = Math.sin(t * 0.9 + i * 2.6); e.setPosition(C + 3.15 + 0.1 * u, -0.105 + 0.012 * u, (i === 1 ? -1.66 : -2.12) + 0.13 * u); e.setLocalScale(1.15, 1, 0.9 + 0.25 * u); } }); },
};

const boBo = (k, p0, p1, ms, g, s) => [['put', k, p0, [0, g, 0], 0, 0], ['show', k], ...(s ? [['size', k, s, 0]] : []), ['delay', 30, ['put', k, p1, [0, g, 0], ms, 0]]];
const luBan = () => [['show', 'wiwa'], ['show', 'hal'], ['show', 'bo2'], ['show', 'bo3']];

export const CHAPTER_SCRIPT = {
  n: 10, id: 'traidat-ch10', v: 1, icon: '🪼',
  cast: [], calls, dress: [],
  moods: { bien: { rays: 0.8, tint: [0.97, 1.0, 1.0], k: 1.12 }, biensau: { rays: 0.65, tint: [0.88, 0.93, 1.0], k: 1.10, ambient: [0.18, 0.22, 0.33] } },
  props: {
    ...doChung({ mtg: MAY, zone: 'a', yaw: 18 }),
    ...Object.fromEntries(['la', 'lb'].flatMap((k, z) => [1, 2].map((i) => [k + i, { model: 'luoi', zone: 'ab'[z], at: [[A, B - 0.6][z], 0.03 + 0.008 * i, -1.45], rot: [0, i === 2 ? 180 : 0, 0], thoang: true }]))),
    bo: { zone: 'a', at: [A + 4.3, 0, -0.9], rot: [0, -50, 0], scale: 1.35, hidden: true }, boL: { model: 'bo', zone: 'a', at: BOL, scale: 1.52, hidden: true },
    bo2: { model: 'bo', zone: 'a', at: [A + 2.55, 0, -1.55], rot: [0, -70, 0], scale: 0.95 }, bo3: { model: 'bo', zone: 'a', at: [A - 0.9, 0, -2.3], rot: [0, 60, 0], scale: 0.7 },
    wiwa: { zone: 'a', at: [A + 3.75, 0, -1.75], rot: [0, -28, 0], scale: 1.25 }, hal: { zone: 'a', at: [A + 1.75, 0, -2.15], rot: [0, -42, 0], scale: 1.45 },
    ...Object.fromEntries([1, 2, 3, 4].map((i) => [`pika${i}`, { model: 'pika', zone: 'a', at: [A - 2 + i, 2.2, -2.7], scale: [1.35, 1.1, 1.25, 1.0][i - 1], thoang: true }])),
    khuon: { zone: 'a', at: KH, hidden: true }, ...Object.fromEntries(Object.entries(daiCho).map(([k, p]) => [k, { zone: 'a', at: p, hidden: true }])),
    opa: { zone: 'b', at: OP, rot: [0, OG, 0], scale: 1.55, hidden: true }, moi: { zone: 'b', at: [B + 1, 0, -0.8], hidden: true }, phien: { zone: 'b', at: [B + 1.08, 0, -1.55], rot: [0, -8, 0], scale: 1.4, hidden: true },
    mien: { zone: 'b', at: MI0, scale: 1.12 }, sua: { zone: 'b', at: [SX, SY[0], SZ], scale: 1.5, hidden: true },
    ...Object.fromEntries(HK.map((k, i) => [k, { model: 'hat', zone: 'b', at: HAT[i], hidden: true, thoang: true }])),
    mep1: { model: 'mepsong', zone: 'c', at: [C + 3.15, -0.1, -1.66], thoang: true }, mep2: { model: 'mepsong', zone: 'c', at: [C + 3.15, -0.1, -2.12], rot: [0, 180, 0], thoang: true },
    tem: { zone: 'c', at: [C, 1.4, 0], hidden: true },
  },
  scenes: [
    // ═════ trang 1 · rạn hải miên ống vàng
    { zone: 'a', light: 'bien', title: 'Cách đây khoảng 540 triệu năm',
      camera: ha(chan(A + 0.45, 6.5, { zt: -1.6, pitch: 2.5 }), 0.14), close: chan(A, 3.6),
      startActors: { com: { x: A + 0.02, z: -0.66, yaw: 4 }, ti: { x: A - 0.72, z: -0.34, yaw: 16 }, lichnho: { x: A + 0.74, z: -0.38, yaw: -12 }, sao: { x: A + 0.38, y: 1.36, z: -0.9, yaw: -8 } },
      setup: [['call', 'nang'], ['call', 'ban', 'a'], ['call', 'opa', 0], ['call', 'sua', 0], ['call', 'song', 0], ...luBan(), ...khuonCat(), ['hide', 'boL'], ['hide', 'bo'], ...bongDat(...BA, CO), ['hide', 'cong'], ...botA()],
      cham: [{ goc: 't1.c1', at: 'haimien', tu: 1 }, { goc: 't1.c2', at: 'lichnho', d: [0, 0.42, 0], tu: 2, den: 7 }, { goc: 't1.c3', at: 'sao', d: [0, 0.3, 0], tu: 1, den: 7 }],
      beats: [
        { goc: 't1.l1', do: [...bongDat(...BA, [2.1, 1.6, 2.1]), ['hide', 'mtg'], ...congMo(A, -1.6, 0, 800), ...[['ti', -0.36, -1.25], ['com', 0.02, -1.45], ['lichnho', 0.42, -1.25]].map(([id, x, z]) => ['enter', id, [A + x, z], [A + x, 2]]), ['enter', 'sao', [A + 0.1, -1.3], [A, 2]],
          ['put', 'mtg', [A - 6.6, 3.0, -2.6], [0, 24, 12], 0, 0], ['delay', 250, ['show', 'mtg']], ['delay', 270, ['put', 'mtg', MAY, [0, 18, 0], 2600, 0]], ...[500, 950, 1400, 1850, 2300].map((t, i) => ['delay', t, ['emit', 'bubbles', [A - 6.0 + i * 0.72, 2.7 - i * 0.55, -2.2], { n: 12, area: [0.6, 0.2, 0.5], co: 2.6 }]]), ['delay', 2800, ['emit', 'sand', [MAY[0], 0.05, -1.1], { n: 24, area: [1.0, 0.03, 0.2], co: 1.6 }]],
          ...sau(1300, ['walk', 'lichnho', [A + 0.74, -0.38], [A + 0.2, 2], 1.4]), ...sau(1700, ['walk', 'com', [A + 0.02, -0.66], [A + 0.2, 2], 1.2]), ...sau(1500, ['walk', 'ti', [A - 0.72, -0.34], [A - 0.3, 2], 1.4]), ...sau(1400, ['fly', 'sao', [A + 0.38, 1.36, -0.9], [A, 2], 1.3]), ...sau(3400, ...congDong(600)), ...sau(4100, ['size', 'bong', CO, 800, [2.1, 1.6, 2.1]])] },
        { goc: 't1.l2', focus: chan(A + 1.0, 5.0, { zt: -1.4, pitch: 2, yaw: -4 }), do: [['hide', 'cong'], ...bongDat(...BA, CO), ['show', 'mtg'], ['put', 'mtg', MAY, [0, 18, 0], 0, 0], noi('com', [A + 0.5, 2.2], 'cheer'), ...sau(1700, noi('com', [A + 1.8, 0.6], 'pointAt')), im('ti', [A + 1.4, 1.2], 'gasp'), im('lichnho', [A + 0.3, 2.0]), ...boBo('bo2', [A + 2.75, 0, -1.45], [A + 2.05, 0, -1.2], 5200, -70)] },
        { goc: 't1.l3', focus: chan(A - 0.95, 3.9, { zt: -1.0, pitch: 3, yaw: 5 }), do: [...kimQuay(4, 2400), ['walk', 'lichnho', [A - 1.18, -0.68], [A - 0.8, 2.2], 1.3], ...sau(1500, noi('lichnho', [A - 0.8, 2.2], 'holdShow')), im('com', [A - 1.18, 0.6]), im('ti', [A - 1.3, 0.6])] },
        { goc: 't1.l4', focus: khung(A + 2.55, 0.62, -1.5, 3.3, 10, -4), do: [['walk', 'lichnho', [A + 0.74, -0.38], [A + 2.2, 0.2], 1.6], ...boBo('bo2', [A + 2.05, 0, -1.2], [A + 2.95, 0, -0.95], 6500, 75), ...sau(1700, noi('lichnho', [A + 2.4, -0.2], 'pointAt')), im('com', [A + 2.2, 0]), im('ti', [A + 2.2, 0.2])] },
        { goc: 't1.l5', focus: chan(A + 1.25, 4.3, { yaw: -2 }), do: [['fly', 'sao', [A + 0.92, 1.18, -1.05], [A + 1.4, 1.2], 0.9], noi('sao', [A + 1.2, 1.8], 'cheer'), im('com', [A + 1.7, -0.6]), im('lichnho', [A + 1.6, 0.2]), ['put', 'hal', [A + 1.75, 0, -2.15], [0, -42, 0], 0, 0], ['delay', 200, ['put', 'hal', [A + 1.95, 0, -1.72], [0, -28, 0], 4200, 0]]] },
        { goc: 't1.l6', focus: chan(A + 0.35, 3.3, { yaw: 3 }), do: [['fly', 'sao', [A + 0.38, 1.36, -0.9], [A + 0.6, 2], 1.0], noi('lichnho', [A + 0.5, 2.2], 'holdShow'), ...sau(2300, noi('lichnho', [A + 0.1, 2.2], 'wave')), im('com', [A + 0.74, 0.8]), im('ti', [A + 0.74, 0.8])] },
        { goc: 't1.l7', focus: chan(A - 0.35, 3.2, { yaw: -4 }), do: [['walk', 'ti', [A - 0.62, -0.26], [A - 0.3, 2.2], 1.0], ...sau(500, noi('ti', [A - 0.3, 2.2], 'cheer')), ...sau(2000, noi('ti', [A + 1.2, 1.0], 'pointAt')), im('com', [A - 0.62, 1.2], 'clap'), im('lichnho', [A - 0.62, 1.0])] },
        { goc: 't1.l8', focus: chan(A + 0.3, 2.9, { yaw: 4, pitch: 3 }), do: [noi('lichnho', [A + 0.3, 2.2], 'wave'), ...sau(1700, noi('lichnho', [A - 0.5, 1.2])), im('com', [A + 0.74, 1.0]), im('ti', [A + 0.74, 0.8]), ['glow', 'bong', 0.4, 700, 0, '#9fe6ff'], ...sau(1700, ['glow', 'bong', 0, 900, 0.4, '#9fe6ff'])] },
      ] },
    // ═════ trang 2 · bãi cát của bọ ba thuỳ
    { zone: 'a', light: 'bien', title: 'Bọ ba thuỳ', travelMs: 2000,
      camera: ha(chan(A + 2.75, 5.6, { zt: -1.3, pitch: 5, yaw: -5 }), 0.15), close: chan(A + 1.2, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: A + 1.86, z: -0.44, yaw: 40 }, ti: { x: A + 1.18, z: -0.72, yaw: 34 }, lichnho: { x: A + 0.46, z: -0.34, yaw: 20 }, sao: { x: A + 1.55, y: 1.40, z: -0.95, yaw: 18 } },
      setup: [['call', 'nang'], ['call', 'ban', 'a'], ['hide', 'cong'], ['hide', 'bo2'], ['show', 'bo3'], ['show', 'hal'], ['show', 'wiwa'], ['put', 'hal', [A + 2.2, 0, -2.15], [0, -30, 0], 0, 0], ['put', 'wiwa', [A + 5.55, 0, -1.55], [0, -30, 0], 0, 0], ...khuonCat(), ['hide', 'boL'], ['show', 'bo'], ['put', 'bo', [A + 4.9, 0, -0.85], [0, -62, 0], 0, 0], ...bongDat(...BA2, CO), ...botA()],
      cham: [{ goc: 't2.c1', at: 'bo', d: [0, 0.16, 0], tu: 2, den: 4 }, { goc: 't2.c2', at: 'com', d: [0, 0.42, 0], tu: 1, den: 7 }, { goc: 't2.c3', at: 'boL', d: [0, 0.2, 0], tu: 6 }],
      beats: [
        { goc: 't2.l1', do: [['delay', 200, ['put', 'bo', [A + 3.75, 0, -0.62], [0, -62, 0], 6500, 0]], im('com', [A + 3.8, 0]), im('ti', [A + 3.6, 0.2], 'gasp'), im('lichnho', [A + 3, 0.6]), im('sao', [A + 3, 0.8])] },
        { goc: 't2.l2', focus: khung(A + 2.75, 0.64, -0.7, 3.2, 9, -4), do: [['put', 'bo', [A + 3.75, 0, -0.62], [0, -50, 0], 400, 0], noi('com', [A + 2.3, 2.2], 'gasp'), ...sau(1700, noi('com', [A + 3.4, 0.4], 'pointAt')), im('ti', [A + 3.4, 0.4])] },
        { goc: 't2.l3', focus: khung(A + 3.6, 0.30, -0.62, 2.0, 22, -12), do: [['put', 'bo', [A + 3.75, 0, -0.62], [0, -50, 0], 0, 0], ['delay', 200, ['put', 'bo', [A + 3.55, 0, -0.42], [0, -34, 0], 4500, 0]], noi('lichnho', [A + 2.2, 1.2], 'holdShow')] },
        { goc: 't2.l4', focus: chan(A + 1.25, 3.1, { yaw: 3 }), do: [['put', 'bo', [A + 3.55, 0, -0.42], [0, 60, 0], 500, 0], ['delay', 600, ['put', 'bo', [A + 5.6, 0, -0.45], [0, 85, 0], 7000, 0]], noi('ti', [A + 1.1, 2.2]), ...sau(1500, noi('ti', [A + 0.46, 0.8])), im('lichnho', [A + 1.18, 1.0]), im('com', [A + 1.0, 1.2])] },
        { goc: 't2.l5', focus: chan(A + 3.1, 5.0, { zt: -1.0, pitch: 3, yaw: -3 }), do: [['put', 'bo', [A + 6.1, 0, -0.5], [0, 85, 0], 0, 0], ['show', 'khuon'], ['size', 'khuon', 1, 600, 0.05], ...Object.entries(daiCho).flatMap(([k, p], i) => [['put', k, p, [0, 0, 0], 0, 0], ['delay', 300 + i * 160, ['show', k]], ['delay', 310 + i * 160, ['size', k, 1, 450, 0.05]]]), ['fx', [KH[0], 1.3, KH[2] + 0.2]], noi('lichnho', [A + 1.2, 2.2], 'holdShow'), ...sau(2000, noi('lichnho', [A + 2.4, 0.6], 'pointAt')), im('com', [A + 3.4, 0]), im('ti', [A + 3.2, 0.2])],
          interactive: { type: 'drag', hint: '🧩 Kéo ba dải vỏ vào đúng chỗ', settleMs: 900, focus: khung(KH[0], 0.74, KH[2], 3.6, 4), items: [['daig', 0, 0], ['dait', -0.24, 0.05], ['daip', 0.24, 0.05]].map(([k, gx, gy]) => ({ prop: k, to: KT, rot: [0, 0, 0], grab: [gx, gy, 0.05], size: 92, goalSize: 84, do: [['emit', 'sparkle', [KT[0] + gx, 0.8, KT[2] + 0.15], { n: 8, area: [0.15, 0.3, 0.03] }]] })),
            onDone: [...khuonCat(), ['fx', [KH[0], 0.8, KH[2] + 0.2]], ['show', 'boL'], ['put', 'boL', [BOL[0], 0.55, BOL[2] - 0.3], [55, -14, 0], 0, 0], ['size', 'boL', 1.52, 0], ['delay', 30, ['put', 'boL', [BOL[0], 0, -1.15], [0, -20, 0], 900, 0.15]], ['delay', 950, ['emit', 'sand', [BOL[0], 0.04, -0.95], { n: 14, area: [0.4, 0.02, 0.2], co: 1.4 }]], im('com', [A + 2.6, 2], 'clap'), im('ti', [A + 2.2, 2], 'cheer'), im('sao', [A + 2, 2], 'cheer')] } },
        { goc: 't2.l6', focus: khung(BOL[0] - 1.05, 0.66, -0.62, 3.1, 16, -6), do: [...khuonCat(), ['show', 'boL'], ['size', 'boL', 1.52, 0], ['put', 'boL', BOL, [0, -20, 0], 600, 0], ['fly', 'sao', [A + 3.15, 1.02, -0.85], [A + 3.0, 1.6], 1.1], noi('sao', [A + 3.2, 1.8], 'cheer'), ['delay', 700, ['put', 'boL', [BOL[0] - 0.25, 0, BOL[2] + 0.18], [0, -26, 0], 5200, 0]], im('com', [A + 3.2, 1.0]), im('ti', [A + 3.2, 0.6]), im('lichnho', [A + 3, 0.8])] },
        { goc: 't2.l7', focus: khung(BOL[0] - 0.3, 0.12, -0.45, 2.45, 27, 14), do: [['put', 'boL', [BOL[0] - 0.25, 0, BOL[2] + 0.18], [0, -26, 0], 0, 0], ['glow', 'boL/than', 0.30, 800, 0, '#ffd8a0'], ...sau(1800, ['glow', 'boL/than', 0, 900, 0.30, '#ffd8a0']), ['emit', 'sand', [BOL[0] + 0.3, 0.9, BOL[2] + 0.1], { ms: 1400, rate: 16, area: [0.25, 0.04, 0.15], co: 1.3 }], ['fly', 'sao', [A + 1.55, 1.40, -0.95], [A + 3, 1], 1.2], noi('lichnho', [A + 1.6, 2.0], 'holdShow')] },
        { goc: 't2.l8', focus: chan(A + 2.85, 4.3, { zt: -0.9, pitch: 6, yaw: -4 }), do: [['put', 'boL', [BOL[0] - 0.25, 0, BOL[2] + 0.18], [0, 70, 0], 900, 0], ['delay', 950, ['put', 'boL', [BOL[0] + 1.35, 0, BOL[2] - 0.1], [0, 84, 0], 6500, 0]], noi('com', [A + 2.6, 2.0], 'wave'), ...sau(1900, noi('com', [A + 3.8, 0.4], 'wave')), im('ti', [A + 2.6, 1.6], 'cheer'), im('lichnho', [A + 2.4, 1.6], 'wave')] },
      ] },
    // ═════ trang 3 · bạn năm mắt bơi qua vòm đá
    { zone: 'b', light: 'biensau', title: 'Sinh vật năm mắt', travelMs: 5000,
      camera: chan(B + 0.30, 6.5, { zt: -1.8, pitch: 2 }), close: chan(B - 1.5, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: B - 2.28, z: -0.42, yaw: 30 }, ti: { x: B - 0.90, z: -0.36, yaw: 24 }, lichnho: { x: B - 1.60, z: -0.72, yaw: 10 }, sao: { x: B - 1.95, y: 1.42, z: -0.95, yaw: 18 } },
      setup: [['call', 'nang'], ['call', 'ban', 'b'], ['call', 'sua', 0], ['hide', 'cong'], ...opaDat([B + 1.35, 1.35, -7.4], 0), ...matNham(), ['hide', 'phien'], ['hide', 'moi'], ...hatCat(), ...bongDat(...BB, CO), ...botB()],
      cham: [{ goc: 't3.c1', at: 'opa/voi3', tu: 3, den: 6 }, { goc: 't3.c2', at: 'lichnho', d: [0, 0.42, 0], tu: 1, den: 7 }, { goc: 't3.c3', at: 'ti', d: [0, 0.42, 0], tu: 3 }],
      beats: [
        { goc: 't3.l1', do: [['put', 'opa', [B + 1.35, 1.35, -7.4], [0, 0, 0], 0, 0], ['delay', 200, ['put', 'opa', [B + 1.45, 1.42, -3.6], [0, 0, 0], 2900, 0]], ['delay', 3120, ['put', 'opa', OP, [0, OG, 0], 1700, 0]], im('com', [B + 1, -1.2], 'pointAt'), im('ti', [B + 1, -0.6], 'gasp'), im('lichnho', [B + 0.6, 0.4]), im('sao', [B + 0.8, 0.2])] },
        { goc: 't3.l2', focus: chan(B + 0.35, 4.5, { zt: -1.2, pitch: 2, yaw: -3 }), do: [...opaDat(OP, -36), noi('ti', [B - 0.5, 2.2], 'gasp'), ...sau(1600, noi('ti', [B + 0.8, 0.0], 'pointAt')), im('com', [B + 1, 0]), im('lichnho', [B + 0.6, 0.6])],
          interactive: { type: 'tap', seq: true, hint: '👁️ Chạm cho năm con mắt mở ra', focus: khung(B + 1.30, 1.62, -1.25, 2.3, 3, -20), settleMs: 1300, targets: MI.map((i) => ({ at: `opa/mat${i}`, size: 66, do: [['size', `opa/mi${i}`, 0.03, 260, 1], ['delay', 280, ['hide', `opa/mi${i}`]], ['emit', 'star', { at: `opa/mat${i}`, d: [0, 0.03, 0.08] }, { n: 4, co: 0.7 }]] })), onDone: [...matMo(), im('com', [B - 0.8, 2.2], 'clap'), im('ti', [B - 0.5, 2.2], 'cheer'), im('sao', [B - 1, 2], 'cheer')] } },
        { goc: 't3.l3', focus: khung(B + 0.95, 1.10, -1.1, 2.9, 2, -16), do: [...matMo(), ...opaDat(), ['walk', 'com', [B - 0.28, -0.56], [B + 0.8, 0.6], 1.3], ['walk', 'ti', [B - 1.05, -0.28], [B + 0.4, 0.8], 1.0], ...sau(1700, noi('com', [B + 0.6, 1.2], 'pointAt')), im('lichnho', [B + 0.5, 0.8])] },
        { goc: 't3.l4', focus: chan(B + 0.45, 4.7, { zt: -1.3, pitch: 2, yaw: 4 }), do: [['put', 'opa', [B + 1.95, 1.50, -1.75], [0, -62, 0], 1800, 0], ['delay', 2100, ['put', 'opa', OP, [0, OG, 0], 2000, 0]], noi('lichnho', [B - 1.2, 2.2], 'holdShow'), ...sau(1700, noi('lichnho', [B + 0.3, 0.8], 'pointAt')), im('com', [B + 1.2, 0.4]), im('ti', [B + 1, 0.4])] },
        { goc: 't3.l5', focus: khung(B + 0.95, 0.72, -1.05, 3.3, 5, -14), do: [['put', 'opa', [OP[0], 1.06, OP[2]], [0, OG, 0], 900, 0], ['call', 'gap', [OP[0], 1.06, OP[2]], OG, 1.55], ['walk', 'com', [B - 2.28, -0.42], [B - 0.4, 0.6], 1.5], noi('lichnho', [B + 0.2, 1.2], 'holdShow'), im('ti', [B + 1, 0.2])] },
        { goc: 't3.l6', focus: chan(B - 1.2, 3.4, { yaw: 3 }), do: [['hide', 'moi'], ['put', 'opa', OP, [0, OG, 0], 1200, 0], im('com', [B - 1.5, 1.6]), ['walk', 'ti', [B - 0.90, -0.36], [B - 0.2, 1.4], 0.8], ['fly', 'sao', [B - 1.24, 1.22, -0.50], [B - 1.0, 2.2], 0.9], noi('sao', [B - 1.0, 2.2]), im('lichnho', [B - 1.2, 1.2])] },
        { goc: 't3.l7', focus: chan(B - 1.45, 2.9, { yaw: -4, pitch: 3 }), do: [['fly', 'sao', [B - 1.95, 1.42, -0.95], [B - 1.4, 1.8], 0.9], noi('lichnho', [B - 1.5, 2.2], 'wave'), im('com', [B - 1.4, 1.2]), im('ti', [B - 1.6, 1.2])] },
        { goc: 't3.l8', focus: chan(B - 0.35, 4.0, { zt: -0.9, pitch: 4, yaw: -3 }), do: [['put', 'opa', [B + 2.25, 1.75, -2.5], [0, -56, 0], 1200, 0], ['show', 'phien'], ['size', 'phien', 1.4, 700, 0.05], ['delay', 200, ['emit', 'sand', [B + 0.9, 0.05, -1.2], { n: 16, area: [0.4, 0.02, 0.1], co: 1.5 }]], ['walk', 'lichnho', [B - 0.24, -0.66], [B + 0.3, 1.6], 1.3], ...sau(1500, noi('lichnho', [B + 0.5, 0.9], 'pointAt')), ...sau(4200, noi('lichnho', [B + 0.1, 2.0], 'holdShow')), ['delay', 4200, ['glow', 'phien', 0.25, 700, 0, '#ffe8b0']], ['delay', 5600, ['glow', 'phien', 0, 700, 0.25, '#ffe8b0']], im('com', [B + 0.9, 0.2]), ['walk', 'ti', [B - 1.0, -0.34], [B + 0.8, 0.4], 0.8]] },
        { goc: 't3.l9', focus: chan(B + 0.3, 4.5, { zt: -1.2, pitch: 2, yaw: -3 }), do: [['size', 'phien', 0.03, 400, 1.4], ['delay', 420, ['hide', 'phien']], ['put', 'opa', [B + 1.55, 1.30, -1.70], [0, -44, 0], 1500, 0], ['walk', 'com', [B - 0.94, -0.30], [B - 0.6, 2.2], 1.3], ['walk', 'ti', [B - 1.72, -0.30], [B - 0.6, 1.2], 1.0], ...sau(1400, noi('com', [B - 0.6, 2.2], 'cheer')), ...sau(3000, noi('com', [B + 0.4, 0.6], 'wave')), im('lichnho', [B - 0.2, 2.2], 'clap')] },
      ] },
    // ═════ trang 4 · vườn hải miên, chú sứa
    { zone: 'b', light: 'bien', title: 'Hải miên và sứa', travelMs: 2000,
      camera: chan(B - 3.05, 6.4, { zt: -1.7, pitch: 2, yaw: 4 }), close: chan(B - 1.9, 3.6),
      leave: [...bongThu(CO), ['hide', 'phien']],
      startActors: { com: { x: B - 2.50, z: -0.60, yaw: -40 }, ti: { x: B - 1.84, z: -0.30, yaw: -34 }, lichnho: { x: B - 1.14, z: -0.56, yaw: -20 }, sao: { x: B - 1.50, y: 1.40, z: -0.95, yaw: -20 } },
      setup: [['call', 'nang'], ['call', 'ban', 'b'], ['call', 'opa', 0], ['hide', 'phien'], ...hatCat(), ...suaDat(2.0), ['call', 'sua', 1, 1], ...bongDat(...BB2, CO), ...botB()],
      cham: [{ goc: 't4.c1', at: 'sua', d: [0, 0.1, 0], tu: 1, den: 6 }, { goc: 't4.c2', at: 'mien', d: [0, 0.6, 0], tu: 2, den: 5 }, { goc: 't4.c3', at: 'sao', d: [0, 0.3, 0], tu: 1, den: 6 }],
      beats: [
        { goc: 't4.l1', do: [['put', 'sua', [SX + 0.5, 2.15, SZ], [0, 20, 0], 0, 0], ['delay', 100, ['put', 'sua', [SX - 0.1, 2.0, SZ], [0, 20, 0], 6000, 0]], im('com', [B - 4, -0.4]), im('ti', [B - 3.6, 0], 'gasp'), im('lichnho', [B - 2.4, 0.8]), im('sao', [B - 3, 0.4])] },
        { goc: 't4.l2', focus: chan(B - 3.3, 4.1, { zt: -1.1, pitch: 3, yaw: 3 }), do: [noi('com', [B - 2.9, 2.2], 'cheer'), ...sau(1900, noi('com', [B - 4.2, 0.2], 'pointAt')), im('ti', [B - 3.4, 0.4]), im('lichnho', [B - 2.3, 1.2])] },
        { goc: 't4.l3', focus: khung(B - 4.1, 0.86, -1.7, 3.3, 4, 8), do: [noi('lichnho', [B - 1.6, 2.2], 'holdShow'), ...MI.slice(0, 3).flatMap((i) => [['delay', 400 + i * 420, ['size', `mien/o${i}`, [1.07, 1.05, 1.07], 300, 1]], ['delay', 740 + i * 420, ['size', `mien/o${i}`, 1, 400, [1.07, 1.05, 1.07]]]]), im('com', [B - 1.5, 1.0])] },
        { goc: 't4.l4', focus: chan(B - 1.9, 3.1, { yaw: -3 }), do: [['walk', 'ti', [B - 1.78, -0.26], [B - 1.8, 2.2], 0.8], noi('ti', [B - 1.8, 2.2], 'gasp'), ...sau(1600, noi('ti', [B - 1.14, 0.9])), im('lichnho', [B - 1.78, 1.0]), im('com', [B - 1.78, 1.0])] },
        { goc: 't4.l5', focus: chan(B - 1.55, 3.0, { yaw: 3 }), do: [noi('lichnho', [B - 1.3, 2.2], 'holdShow'), ['walk', 'com', [B - 2.46, -0.40], [B - 1.4, 1.2], 0.7], im('ti', [B - 1.14, 1.0])] },
        { goc: 't4.l6', focus: chan(B - 3.2, 4.2, { zt: -1.1, pitch: 3, yaw: 3 }), do: [...hatHien(), noi('lichnho', [B - 1.8, 1.8], 'holdShow'), ...sau(2000, noi('lichnho', [B - 3, 0.6], 'pointAt')), im('com', [B - 4, 0]), im('ti', [B - 3.6, 0.2])],
          interactive: { type: 'slider', hint: '💧 Kéo cho nước chảy qua hải miên', from: '💧', to: '🫧', goal: 0.95, settleMs: 1600, focus: khung(MI0[0] + 0.05, 0.86, MI0[2], 2.9, 4, 4), drive: [...HK.flatMap((k, i) => [['move', k, HD[i], [0, 0, 0]], ['size', k, 0.25, 1.15]]), ['size', 'mien', [1.20, 1.16, 1.20], 1.12]],
            steps: [{ at: 0.35, do: [['emit', 'bubbles', [MI0[0], 1.2, MI0[2]], { ms: 2200, rate: 22, area: [0.08, 0.03, 0.05], co: 1.8 }]] }, { at: 0.7, do: [['emit', 'bubbles', [MI0[0] - 0.37, 0.95, MI0[2] + 0.08], { ms: 2200, rate: 18, area: [0.06, 0.03, 0.05], co: 1.5 }]] }, { at: 0.94, do: [...hatCat(), ['emit', 'bubbles', [MI0[0], 1.25, MI0[2]], { ms: 2200, rate: 30, area: [0.45, 0.05, 0.08], co: 2.0 }]] }],
            onDone: [...hatCat(), ['size', 'mien', 1.12, 500, 1.18], im('com', [B - 2.6, 2.2], 'clap'), im('ti', [B - 2.2, 2.2], 'cheer')] } },
        { goc: 't4.l7', focus: chan(B - 2.55, 4.3, { zt: -1.3, pitch: -1, yaw: 3 }), do: [...hatCat(), ['size', 'mien', 1.12, 0], ['put', 'sua', [SX, 1.75, SZ], [0, 20, 0], 1500, 0], ['fly', 'sao', [B - 1.86, 1.30, -0.62], [B - 2.0, 2.0], 0.9], noi('sao', [B - 2.0, 2.0]), ...sau(2000, noi('sao', [B - 3.2, 0.4], 'pointAt')), im('com', [B - 3.2, -1]), im('ti', [B - 2.6, 1.2], 'gasp'), im('lichnho', [B - 2.2, 0.8])] },
        { goc: 't4.l8', focus: chan(B - 2.6, 4.6, { zt: -1.3, pitch: -1, yaw: 3 }), do: [['put', 'sua', [SX, SY[0], SZ], [0, 20, 0], 1200, 0], ['fly', 'sao', [B - 1.50, 1.40, -0.95], [B - 2.6, 0.4], 0.9], noi('lichnho', [B - 1.5, 2.2], 'holdShow'), ...sau(1800, noi('lichnho', [B - 2.8, 0], 'pointAt')), im('com', [B - 3.2, -1]), im('ti', [B - 3.2, -0.4])],
          interactive: { type: 'nhip', hint: '🪼 Gõ nhịp cho sứa co dù bơi lên', at: { at: 'sua', d: [0, 0.10, 0] }, vat: 'sua', so: 8, nhom: 2, size: 128, focus: chan(B - 2.75, 5.0, { zt: -1.5, pitch: -2, yaw: 3 }), each: [['call', 'co']], eachNhom: SY.slice(1).map((y) => [['put', 'sua', [SX, y, SZ], [0, 20, 0], 650, 0]]), onDone: [['put', 'sua', [SX, SY[4], SZ], [0, 20, 0], 200, 0], im('com', [B - 2.6, 2.2], 'clap'), im('ti', [B - 2.2, 2.2], 'cheer'), im('sao', [B - 2, 2], 'cheer')] } },
        { goc: 't4.l9', focus: chan(B - 3.0, 5.0, { zt: -1.5, pitch: 1, yaw: 3 }), do: [['put', 'sua', [SX, SY[4], SZ], [0, 20, 0], 0, 0], ['delay', 100, ['put', 'sua', [SX - 0.5, 1.9, SZ], [0, 20, 0], 6000, 0]], ['walk', 'com', [B - 2.62, -0.34], [B - 2.6, 2.2], 0.8], noi('com', [B - 2.6, 2.2], 'cheer'), ...sau(2600, noi('com', [B - 1.6, 1.4], 'wave')), im('ti', [B - 2.2, 2.0], 'clap'), im('lichnho', [B - 1.6, 2.0]), im('sao', [B - 1.8, 2])] },
      ] },
    // ═════ trang 5 · bờ đá cát trống trơn
    { zone: 'c', light: 'nang', title: 'Đất liền còn trống trơn', travelMs: 5600,
      camera: chan(C + 0.55, 6.6, { zt: -1.7, pitch: 3, yaw: -3 }), close: chan(C - 0.3, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: C + 0.34, z: -0.50, yaw: 20 }, ti: { x: C - 1.06, z: -0.40, yaw: 16 }, lichnho: { x: C - 0.36, z: -0.70, yaw: 0 }, sao: { x: C - 0.70, y: 1.40, z: -0.95, yaw: 8 } },
      setup: [['call', 'opa', 0], ['call', 'sua', 0], ['call', 'ban', 'c'], ['call', 'song', 1], ['stop', 'bubbles'], ['hide', 'cong'], ['show', 'mtg'], ['size', 'mtg', 1, 0], ['put', 'mtg', MAYC, [0, 18, 0], 0, 0], ...bongDat(...BC, CO), ...catVo(), ['hide', 'bando'], ['hide', 'tem']],
      cham: [{ goc: 't5.c1', at: 'momcat', tu: 1, den: 7 }, { goc: 't5.c2', at: 'mtg', d: [0, 0.75, 0.4], tu: 1 }, { goc: 't5.c3', at: 'sao', d: [0, 0.3, 0], tu: 1, den: 8 }],
      beats: [
        { goc: 't5.l1', do: [im('com', [C + 1.6, -3]), ...sau(2600, im('com', [C + 1.6, 1.0], 'gasp')), im('ti', [C + 0.8, 0.6]), im('lichnho', [C + 0.8, 1.2]), im('sao', [C + 0.6, 0.8]), ['emit', 'drops', [C + 1.4, 0.05, -1.9], { ms: 2400, rate: 10, area: [1.2, 0.05, 0.1], co: 1.3 }]] },
        { goc: 't5.l2', focus: chan(C + 0.55, 4.2, { zt: -1.1, pitch: 2, yaw: -4 }), do: [noi('com', [C + 0.3, 2.2], 'gasp'), ...sau(1900, noi('com', [C + 1.8, 0.2], 'pointAt')), im('lichnho', [C + 0.34, 1.0]), im('ti', [C + 1, 0.6])] },
        { goc: 't5.l3', focus: chan(C - 0.15, 3.3, { yaw: 4 }), do: [['walk', 'lichnho', [C - 0.38, -0.36], [C - 0.2, 2.2], 0.9], noi('lichnho', [C - 0.2, 2.2], 'holdShow'), ...sau(2300, noi('lichnho', [C + 1.2, 0.8], 'pointAt')), im('com', [C - 0.3, 1.2]), im('ti', [C - 0.3, 1.0])] },
        { goc: 't5.l4', focus: chan(C - 0.6, 3.2, { yaw: -4 }), do: [['walk', 'ti', [C - 1.08, -0.26], [C - 0.9, 2.2], 0.8], noi('ti', [C - 0.8, 2.2], 'cheer'), ...sau(1700, noi('ti', [C - 0.3, 1.6], 'wave')), im('com', [C - 1.0, 1.2], 'clap'), im('lichnho', [C - 1.0, 1.2])] },
        { goc: 't5.l5', focus: chan(C + 0.05, 3.3, { yaw: 3, pitch: 2 }), do: [['fly', 'sao', [C - 0.02, 1.20, -0.50], [C + 0.1, 2.2], 0.9], noi('sao', [C + 0.1, 2.2], 'cheer'), im('com', [C, 1.0]), im('lichnho', [C + 0.1, 1.2])] },
        { goc: 't5.l6', focus: chan(C - 0.35, 3.0, { yaw: -3 }), do: [['fly', 'sao', [C - 0.70, 1.40, -0.95], [C - 0.4, 2], 0.9], noi('lichnho', [C - 0.3, 2.2], 'wave'), ...sau(1900, noi('lichnho', [C - 0.5, 1.8])), im('com', [C - 0.38, 1.2]), im('ti', [C - 0.38, 1.2])] },
        { goc: 't5.l7', focus: khung(C - 1.02, 0.74, -0.25, 2.1, 12, 4), do: [...ghiVo([C - 0.95, 2.2], 200), im('com', [C - 1.0, 1.0]), im('lichnho', [C - 1.0, 1.0])] },
        { goc: 't5.l8', focus: chan(C - 0.75, 4.7, { zt: -1.0, pitch: 3, yaw: 4 }), do: [...catVo(), ['walk', 'com', [C + 0.30, -0.34], [C + 0.2, 2.2], 0.8], noi('com', [C + 0.2, 2.2], 'wave'), ...sau(2000, noi('com', [C - 0.2, 2.2], 'cheer')), im('ti', [C - 0.9, 2.2], 'wave'), im('lichnho', [C - 0.3, 2.2], 'wave'), im('sao', [C - 0.6, 2.2], 'cheer'), ...maySang(), ['turn', 'mtg/kim', [0, 0, 760], 1800, [0, 0, 0]]] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: chan(C - 0.3, 3.9, { pitch: 3 }), do: [im('com', [C + 0.1, 2.2], 'clap'), im('ti', [C - 0.8, 2.2]), im('lichnho', [C - 0.3, 2.2])], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: chan(C + 0.55, 4.3, { pitch: 3, zt: -0.3 }), do: [...banDo(10, [C + 2.05, 0.36, 0.30], { k: 0.95, yaw: -6 }), ...sau(900, im('com', [C + 1.0, 1.8], 'cheer')), im('ti', [C - 0.5, 2.0], 'clap'), im('lichnho', [C + 0.2, 2.2], 'cheer'), ['fly', 'sao', [C - 0.30, 1.42, -0.85], [C + 0.4, 2.2], 1.2]] },
      ] },
  ],
};
