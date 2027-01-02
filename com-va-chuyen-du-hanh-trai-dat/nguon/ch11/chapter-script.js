// Chương 11 · Biển ốc anh vũ và cây rêu đầu tiên.  a: vườn san hô có tháp nhiều tầng dưới nước (x -18) · b: bờ đá ướt, tảng đá rêu, ba vũng nước (x 0) · c: vịnh cực nam có vách băng cao (x 18)
// Bé làm: kéo cho vỏ ốc xoay mở, thấy tám buồng nhỏ · vuốt đưa sóng táp vào đá, rêu loang thành thảm · chạm ba vũng nước tìm bọ ba thuỳ · kéo cho băng dày lên, mực nước hạ, bãi cạn trơ ra.
import { doChung, bongDat, bongThu, congMo, congDong, kimQuay, maySang, ghiVo, catVo, banDo, khungChan } from '../shared/traidat.js?v=3';
const A = -18, B = 0, C = 18;
const khung = (x, y, z, dist, pitch = 5, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 41, up: up ?? 0.06 });
const chan = (x, d, o = {}) => khungChan(x, d, { za: -0.20, zt: -0.6, ...o });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const CO = [1.72, 1.30, 1.12], BA = [A - 0.02, -0.45], BB = [B - 1.55, -0.45], BB3 = [B - 0.55, -0.45], BB4 = [B + 1.15, -0.45], BC = [C + 1.45, -0.45];
const MAY = [A - 2.95, 0, -2.05], MAYB = [B - 4.55, 0, -1.95], MAYC = [C + 4.55, 0, -1.55];
const mayDat = (p, g) => [['show', 'mtg'], ['size', 'mtg', 1, 0], ['put', 'mtg', p, [0, g, 0], 0, 0]];
// ── ốc anh vũ vỏ thẳng: OC chỗ nằm, OG góc quay (đầu hướng về nhóm bạn, mặt cắt về máy quay)
const OC = [A + 2.72, 0.50, -1.60], OG = 9, MO = [-174, 0, 0], BUONG = [1, 2, 3, 4, 5, 6, 7, 8];
const ocDat = (p = OC, g = OG) => [['show', 'oc'], ['put', 'oc', p, [0, g, 0], 0, 0], ['call', 'oc', 1]], ocDong = () => [['turn', 'oc/nap', [0, 0, 0], 0]];
// ── rêu: mảng 1, 2 có từ đầu (bé xíu), 3, 4 thành thảm nhỏ, 5 tới 11 loang ra khi sóng táp
const R_ = Array.from({ length: 11 }, (_, i) => i + 1), L_ = [1, 2, 3, 4], reu = (ds, s) => ds.flatMap((k) => [['show', `reu/p${k}`], ['size', `reu/p${k}`, s, 0]]), reuCat = (ds) => ds.map((k) => ['hide', `reu/p${k}`]);
const reuIt = () => [...reu([1, 2], 0.42), ...reuCat(R_.slice(2)), ['hide', 'dep']], reuVua = () => [...reu([1, 2, 3, 4], 1), ...reuCat(R_.slice(4)), ['show', 'dep']], reuDu = () => [...reu(R_, 1), ['show', 'dep']];
const moc = (ds) => ds.flatMap((k, i) => [['delay', i * 200, ['show', `reu/p${k}`]], ['delay', i * 200, ['size', `reu/p${k}`, 1, 900, 0.06]]]);
// ── ba vũng nước
const VUNG = [[B - 2.85, 0, -1.62], [B - 1.78, 0, -1.70], [B - 0.72, 0, -1.62]], BOV = [VUNG[0][0], 0.045, VUNG[0][2]], cheHien = () => [1, 2, 3].flatMap((i) => [['show', `mv${i}`], ['show', `mv${i}/che`], ['size', `mv${i}/che`, 1, 0]]), cheCat = () => [1, 2, 3].map((i) => ['hide', `mv${i}/che`]);
const loMat = (i) => [['size', `mv${i}/che`, 0.04, 520, 1], ['delay', 540, ['hide', `mv${i}/che`]], ['emit', 'drops', [VUNG[i - 1][0], 0.16, VUNG[i - 1][2]], { n: 16, area: [0.22, 0.02, 0.14], co: 1.4 }]];
// ── băng dày bao nhiêu thì nước biển hạ bấy nhiêu: mực nước đọc thẳng từ độ dày của bang/t2 (xem calls.nuoc)
const MONG = 0.52, bang = (k, ms = 0, tu) => [1, 2, 3].map((i) => ['size', `bang/t${i}`, [1, k, 1], ms, ...(tu !== undefined ? [[1, tu, 1]] : [])]), phu = (k, ms = 0, tu) => [1, 2, 3, 4].flatMap((i) => [['show', `phu/c${i}`], ['delay', ms ? (i % 4) * 260 : 0, ['size', `phu/c${i}`, k, ms, ...(tu !== undefined ? [tu] : [])]]]);
const KHE = [C - 0.85, -0.285, -3.2], NHOM = [1, 2, 3, 4], conSang = () => NHOM.flatMap((g) => [['show', `bang20/g${g}`], ['size', `bang20/g${g}`, 1, 0]]);
const botA = () => [['stop', 'bubbles'], ...[[[A + 3.5, 3.4, -4.4], 6, 2.6, [0.9, 0.3, 0.2]], [[A - 4.6, 2.2, -4.0], 5, 2.3, [0.9, 0.3, 0.3]], [[A + 0.5, 1.8, -4.2], 5, 2.4, [4, 1.4, 1]]].map(([p, rate, co, area]) => ['emit', 'bubbles', p, { loop: true, rate, co, area }])];

const calls = {
  // lưới nắng trên cát khu a: hai lớp trôi ngược nhau
  nang(ctx) { const { world } = ctx, st = world.__nang ||= {}; if (st.chay) return; st.chay = true; pc.Application.getApplication().on('update', () => { const t = performance.now() / 1000; for (const i of [1, 2]) { const e = world.props[`la${i}`]; if (!e?.enabled) continue; const s = i === 1 ? 1 : -1, k = 1.30 + 0.05 * Math.sin(t * 0.8 + i * 1.9); e.setPosition(A + 0.4 + s * 0.17 * Math.sin(t * 0.55 + i), 0.030 + 0.008 * i, -1.45 + s * 0.13 * Math.cos(t * 0.47)); e.setLocalScale(k, 1, k * (1 + 0.05 * Math.sin(t * 1.1 + i))); } }); },
  // ốc con phun nước bơi lùi (chóp vỏ đi trước), bọ ba thuỳ bước chân so le
  ban(ctx, khu) {
    const { world } = ctx, st = world.__ban ||= {}; st.khu = khu; for (let i = 1; i <= 4; i++) world.props[`con${i}`].enabled = khu === 'a'; if (st.chay) return; st.chay = true; const N = (k, n) => world.P.node(`${k}/${n}`), cu = {};
    pc.Application.getApplication().on('update', (dt) => {
      const t = performance.now() / 1000;
      if (st.khu === 'a') for (let i = 0; i < 4; i++) { const e = world.props[`con${i + 1}`], s = i % 2 ? -1 : 1, w = s * (0.20 + 0.03 * i), X = (q) => [A - 0.4 + (3.3 - 0.35 * i) * Math.cos(q), -3.35 + 0.42 * Math.sin(q)], nh = (q) => q + 0.22 * Math.sin(q * 6), u = nh(t * w + i * 1.7), v = nh(t * w + i * 1.7 + w * 0.1), p = X(u), q = X(v); e.setPosition(p[0], 1.75 + 0.24 * i + 0.14 * Math.sin(u * 3 + i), p[1]); e.setLocalEulerAngles(0, Math.atan2(-(q[1] - p[1]), q[0] - p[0]) * 57.3, 5 * Math.sin(t * 2 + i)); }
      for (const k of ['con1', 'con2', 'con3', 'con4', 'conC']) { const e = world.props[k]; if (!e?.enabled) continue; const a = N(k, 'tua'), r = a?.__rest; if (r) { const c = 1 + 0.16 * Math.sin(t * 4 + k.charCodeAt(3)); a.setLocalScale(r.s.x * c, r.s.y / Math.sqrt(c), r.s.z / Math.sqrt(c)); } if (k === 'conC') e.setLocalEulerAngles(0, 24 + 6 * Math.sin(t * 0.9), 4 * Math.sin(t * 1.7)); }
      for (const k of ['bo1', 'bo2', 'boV', 'boC']) { const e = world.props[k]; if (!e?.enabled) continue; const p = e.getPosition(), c = (cu[k] ||= { x: p.x, z: p.z, v: 0, f: 0 }), v = Math.hypot(p.x - c.x, p.z - c.z) / Math.max(dt, 0.004); c.x = p.x; c.z = p.z; c.v += (Math.min(v, 0.6) - c.v) * 0.15; c.f += dt * (2.2 + 26 * c.v); const a = 7 * (0.35 + Math.min(1, c.v * 5)) * Math.sin(c.f * 2); N(k, 'ca')?.setLocalEulerAngles(0, a, 0); N(k, 'cb')?.setLocalEulerAngles(0, -a, 0); N(k, 'rau1')?.setLocalEulerAngles(8 * Math.sin(t * 2.1 + 1), 13 * Math.sin(t * 1.7), 0); N(k, 'rau2')?.setLocalEulerAngles(8 * Math.sin(t * 2.4), 13 * Math.sin(t * 1.9 + 2), 0); }
    });
  },
  // ốc anh vũ to: đầu gật nhẹ, tám tua đung đưa; khi bắt mồi thì vươn dài rồi co về miệng
  oc(ctx, on = 1) {
    const { world } = ctx, st = world.__oc ||= { v: 0 }; st.on = on; if (!on) { world.props.oc.enabled = false; world.props.moi.enabled = false; st.bat = 0; } if (st.chay) return; st.chay = true; const N = (n) => world.P.node(`oc/${n}`);
    pc.Application.getApplication().on('update', (dt) => {
      if (!st.on || !world.props.oc.enabled) return; const t = performance.now() / 1000; let muon = 0, khep = 0; if (st.bat) { const u = t - st.bat; if (u < 1.5) muon = 1; else if (u < 2.9) { muon = -0.45; khep = 1; } else if (u > 3.6) st.bat = 0; }
      const e = 1 - Math.exp(-Math.min(dt, 0.1) * 3.6); st.v += (muon - st.v) * e; st.k = (st.k ?? 0) + (khep - (st.k ?? 0)) * e; const d = N('dau'); d?.setLocalEulerAngles(0, 2.2 * Math.sin(t * 0.9), 2.5 * Math.sin(t * 1.2));
      for (let i = 0; i < 8; i++) { const n = N(`tua${i + 1}`), r = n?.__rest; if (!r) continue; const g = 2 * Math.PI * i / 8 + 0.39, x = 1 + 0.42 * st.v + 0.04 * Math.sin(t * 1.9 + i), m = 1 - 0.6 * st.k; n.setLocalScale(r.s.x * x, r.s.y, r.s.z); n.setLocalEulerAngles(4 * Math.sin(t * 1.3 + i), (7 * Math.sin(t * 1.5 + i * 0.9)) * m + 9 * st.k * Math.cos(g), (8 * Math.sin(t * 1.7 + i * 1.3)) * m + 11 * st.k * Math.sin(g)); }
      const mo = world.props.moi; if (mo.enabled && st.bat) { const u = t - st.bat, p = world.props.oc.getPosition(), c = Math.cos(OG / 57.3), s = Math.sin(OG / 57.3), xa = u < 1.5 ? 1.32 : 1.32 - 0.88 * Math.min(1, (u - 1.5) / 1.1), k = u > 2.5 ? Math.max(0.02, 1.9 * (1 - (u - 2.5) / 0.35)) : 1.9; mo.setPosition(p.x - xa * c, p.y - 0.06 + 0.03 * Math.sin(t * 3), p.z + xa * s); mo.setLocalScale(k, k, k); if (u > 2.85) mo.enabled = false; }
    });
  },
  bat(ctx) { const { world, now } = ctx, m = world.props.moi; if (now) { m.enabled = false; return; } m.enabled = true; world.__oc.bat = performance.now() / 1000; },
  // buồng sáng lần lượt từ miệng vỏ tới chóp
  buong(ctx, t0 = 0) { BUONG.forEach((k) => { ctx.run(['delay', t0 + k * 170, ['glow', `oc/b${k}`, 0.45, 260, 0]]); ctx.run(['delay', t0 + k * 170 + 520, ['glow', `oc/b${k}`, 0, 420, 0.45]]); }); },
  // mặt nước: khu b lên xuống nhẹ; khu c theo độ dày băng. Kèm hai dải bọt ở mép
  nuoc(ctx, khu) {
    const { world } = ctx, st = world.__nuoc ||= {}; st.khu = khu; for (const i of [1, 2]) world.props[`mepB${i}`].enabled = khu === 'b'; world.props.mepC.enabled = khu === 'c'; if (st.chay) return; st.chay = true;
    const W = world.root.find((e) => e.name === 'Water'), wc = W[2], dat = wc?.setPosition.bind(wc); st.y = -0.12; if (wc) wc.setPosition = () => dat(0, st.y + 0.010 * Math.sin(performance.now() / 1100), 0);
    const SAU = [[0, -1.75], [-0.35, -2.6], [-0.38, -3.8], [-0.66, -4.6], [-1.05, -6.2]], mepZ = (y) => { for (let i = 1; i < SAU.length; i++) if (y >= SAU[i][0]) { const [a, b] = [SAU[i - 1], SAU[i]], k = (y - a[0]) / (b[0] - a[0]); return a[1] + (b[1] - a[1]) * k; } return -6.2; };
    pc.Application.getApplication().on('update', () => {
      const t = performance.now() / 1000, n = world.P.node('bang/t2'), r = n?.__rest; if (r) { const k = Math.max(0, Math.min(1, (n.getLocalScale().y / r.s.y - MONG) / (1 - MONG))); st.y = -0.12 - 0.84 * k; const c = world.props.mepC; if (c.enabled) { c.setPosition(C - 1.4, st.y + 0.02, mepZ(st.y) + 0.06 + 0.05 * Math.sin(t * 0.9)); c.setLocalScale(1.0, 1, 0.75 + 0.15 * Math.sin(t * 0.9)); } for (const i of [1, 2]) { const e = world.props[`troi${i}`]; if (e.enabled) { e.setPosition(C + [-3.4, 0.2][i - 1] + 0.12 * Math.sin(t * 0.3 + i), Math.max(st.y, -0.98) + 0.02 + 0.02 * Math.sin(t * 1.1 + i), [-6.0, -6.1][i - 1]); e.setLocalEulerAngles(2 * Math.sin(t + i), 20 * i, 2 * Math.cos(t * 0.8 + i)); } } }
      if (st.khu === 'b') for (const i of [1, 2]) { const e = world.props[`mepB${i}`], u = Math.sin(t * 0.9 + i * 2.6); e.setPosition(B + [-1.9, 1.9][i - 1] + 0.08 * u, -0.10, [-2.62, -3.72][i - 1] + 0.10 * u); e.setLocalScale([0.55, 0.9][i - 1], 1, 0.9 + 0.25 * u); }
    });
  },
  // một con sóng chạy vào, dựng lên, táp vào đá rồi toé bọt
  songvo(ctx) {
    const { world, now, run } = ctx, e = world.props.songtap; if (now) { e.enabled = false; return; } const st = world.__sv ||= {}, me = st.me = {}; e.enabled = true; world.tween(620, (u) => { if (st.me !== me) return; const k = u * u; e.setPosition(B + 1.9, -0.16, -6.2 + 2.75 * k); e.setLocalScale(1.25, 0.25 + 1.35 * Math.sin(Math.min(1, u * 1.1) * Math.PI / 2), 1.1); if (u >= 1) { run(['emit', 'drops', [B + 1.9, 1.15, -2.7], { n: 46, area: [1.5, 0.25, 0.2], co: 2.6 }]); run(['emit', 'ring', [B + 2.0, 0.6, -2.0], { n: 2, co: 1.6 }]); world.tween(420, (q) => { if (st.me !== me) return; e.setLocalScale(1.25, Math.max(0.05, 1.6 * (1 - q)), 1.1 + 0.5 * q); if (q >= 1) e.enabled = false; }); } });
  },
};

const nhin = (ids, p) => ids.map((id) => im(id, p));
export const CHAPTER_SCRIPT = {
  n: 11, id: 'traidat-ch11', v: 1, icon: '🐚',
  cast: [], calls, dress: [],
  moods: { bien: { rays: 0.75, tint: [0.98, 1.0, 1.0], k: 1.12 } },
  props: {
    ...doChung({ mtg: MAY, zone: 'a', yaw: 18 }),
    ...Object.fromEntries([1, 2].map((i) => [`la${i}`, { model: 'luoi', zone: 'a', at: [A + 0.4, 0.03 + 0.008 * i, -1.45], rot: [0, i === 2 ? 180 : 0, 0], thoang: true }])),
    oc: { zone: 'a', at: OC, rot: [0, OG, 0], hidden: true }, moi: { zone: 'a', at: [A + 1.9, 0.5, -1.4], hidden: true, thoang: true },
    ...Object.fromEntries([1, 2, 3, 4].map((i) => [`con${i}`, { model: 'ocnho', zone: 'a', at: [A - 2 + i, 2.0, -3.3], scale: [1.15, 0.9, 1.05, 0.8][i - 1], thoang: true }])),
    bo1: { model: 'bo', zone: 'a', at: [A - 1.0, 0, -2.0], rot: [0, 50, 0], scale: 0.85 }, bo2: { model: 'bo', zone: 'a', at: [A + 1.35, 0, -2.05], rot: [0, -40, 0], scale: 0.7 },
    reu: { zone: 'b', at: [B, 0, 0], off: R_.map((k) => `p${k}`) }, dep: { zone: 'b', at: [B, 0, 0], hidden: true }, songtap: { zone: 'b', at: [B + 1.9, -0.16, -6], hidden: true, thoang: true },
    ...Object.fromEntries([1, 2, 3].map((i) => [`mv${i}`, { model: 'matvung', zone: 'b', at: [VUNG[i - 1][0], 0.118, VUNG[i - 1][2]], rot: [0, i * 40 - 60, 0], scale: 1.0, thoang: true }])),
    boV: { model: 'bo', zone: 'b', at: BOV, rot: [0, 52, 0], scale: 0.78, hidden: true }, ocbe: { zone: 'b', at: [VUNG[1][0], 0.03, VUNG[1][2] + 0.04], rot: [0, 20, 0], scale: 1.5, hidden: true },
    mepB1: { model: 'mepsong', zone: 'b', at: [B - 1.9, -0.1, -2.6], thoang: true }, mepB2: { model: 'mepsong', zone: 'b', at: [B + 1.9, -0.1, -3.7], rot: [0, 180, 0], thoang: true },
    bang: { zone: 'c', at: [C, 0, 0] }, phu: { zone: 'c', at: [C, 0, 0], off: ['c1', 'c2', 'c3', 'c4'] }, mepC: { model: 'mepsong', zone: 'c', at: [C - 1.4, -0.1, -2.2], thoang: true },
    troi1: { model: 'tangtroi', zone: 'c', at: [C - 3.4, -0.1, -6], scale: 1.3 }, troi2: { model: 'tangtroi', zone: 'c', at: [C + 0.2, -0.1, -6.1], scale: 1.0 },
    bang20: { zone: 'c', at: [C - 0.95, 0, -1.25], rot: [0, 8, 0], hidden: true }, khe: { model: 'matvung', zone: 'c', at: KHE, scale: 1.7, hidden: true, thoang: true }, boC: { model: 'bo', zone: 'c', at: [KHE[0] - 0.22, KHE[1] - 0.005, KHE[2] + 0.1], rot: [0, 35, 0], scale: 0.95, hidden: true }, conC: { model: 'ocnho', zone: 'c', at: [KHE[0] + 0.30, KHE[1] + 0.16, KHE[2]], rot: [0, 24, 0], scale: 1.3, hidden: true, thoang: true },
    tem: { zone: 'c', at: [C, 1.4, 0], hidden: true },
  },
  scenes: [
    // ═════ trang 1 · vườn san hô, bạn ốc vỏ dài
    { zone: 'a', light: 'bien', title: 'Cách đây khoảng 470 triệu năm',
      camera: chan(A + 0.55, 6.5, { za: 0.22, zt: -1.6, pitch: 2 }), close: chan(A, 3.6),
      startActors: { com: { x: A + 0.06, z: -0.62, yaw: 8 }, ti: { x: A - 0.76, z: -0.40, yaw: 18 }, lichnho: { x: A + 0.78, z: -0.34, yaw: -14 }, sao: { x: A - 0.34, y: 1.38, z: -0.95, yaw: 8 } },
      setup: [['call', 'nang'], ['call', 'ban', 'a'], ['call', 'oc', 0], ...ocDong(), ['call', 'nuoc', 'a'], ['hide', 'cong'], ...bongDat(...BA, CO), ...botA()],
      cham: [{ goc: 't1.c1', at: 'thapsanho', tu: 1, den: 3 }, { goc: 't1.c2', at: 'oc', d: [0.5, 0.3, 0.2], tu: 6 }, { goc: 't1.c3', at: 'sao', d: [0, 0.3, 0], tu: 1, den: 9 }],
      beats: [
        { goc: 't1.l1', do: [...bongDat(...BA, [2.1, 1.6, 2.1]), ['hide', 'mtg'], ...congMo(A, -1.6, 0, 800), ...[['ti', -0.36, -1.25], ['com', 0.02, -1.45], ['lichnho', 0.42, -1.25]].map(([id, x, z]) => ['enter', id, [A + x, z], [A + x, 2]]), ['enter', 'sao', [A + 0.1, -1.3], [A, 2]],
          ['put', 'mtg', [A - 5.4, 3.4, -2.6], [0, 30, -14], 0, 0], ['delay', 250, ['show', 'mtg']], ['delay', 270, ['put', 'mtg', MAY, [0, 18, 0], 2600, 0]], ...[500, 950, 1400, 1850, 2300].map((t, i) => ['delay', t, ['emit', 'bubbles', [A - 5.0 + i * 0.5, 3.0 - i * 0.6, -2.2], { n: 12, area: [0.6, 0.2, 0.5], co: 2.6 }]]), ['delay', 2800, ['emit', 'sand', [MAY[0], 0.05, -1.1], { n: 24, area: [1.0, 0.03, 0.2], co: 1.6 }]],
          ...sau(1300, ['walk', 'lichnho', [A + 0.78, -0.34], [A + 0.2, 2], 1.4]), ...sau(1700, ['walk', 'com', [A + 0.06, -0.62], [A + 0.4, 2], 1.2]), ...sau(1500, ['walk', 'ti', [A - 0.76, -0.40], [A - 0.3, 2], 1.4]), ...sau(1400, ['fly', 'sao', [A - 0.34, 1.38, -0.95], [A, 2], 1.3]), ...sau(3400, ...congDong(600)), ...sau(4100, ['size', 'bong', CO, 800, [2.1, 1.6, 2.1]])] },
        { goc: 't1.l2', focus: chan(A + 1.15, 5.2, { zt: -1.5, pitch: 1, yaw: -4 }), do: [['hide', 'cong'], ...bongDat(...BA, CO), ...mayDat(MAY, 18), noi('com', [A + 0.5, 2.2], 'cheer'), ...sau(1700, noi('com', [A + 2.0, 0.2], 'pointAt')), im('ti', [A + 1.4, 1.0], 'gasp'), im('lichnho', [A + 0.06, 1.4])] },
        { goc: 't1.l3', focus: chan(A - 0.25, 4.1, { zt: -1.1, pitch: 2, yaw: 5 }), do: [...kimQuay(3, 2000), ['walk', 'lichnho', [A + 0.70, -0.30], [A + 0.2, 2.2], 1.0], noi('lichnho', [A + 0.1, 2.2], 'holdShow'), ...sau(2400, noi('lichnho', [A - 0.5, 1.4], 'pointAt')), im('com', [A + 0.7, 0.9]), im('ti', [A + 0.6, 0.8]), ['put', 'bo1', [A - 1.3, 0, -2.0], [0, 84, 0], 0, 0], ['delay', 60, ['put', 'bo1', [A - 0.2, 0, -1.95], [0, 84, 0], 6000, 0]]] },
        { goc: 't1.l4', focus: chan(A + 2.15, 6.0, { zt: -1.4, pitch: 3, yaw: -2 }), do: [...ocDat([A + 7.2, OC[1], -1.85], 4), ['delay', 60, ['put', 'oc', OC, [0, OG, 0], 4300, 0]], ...[600, 1700, 2800, 3900].map((t, i) => ['delay', t, ['emit', 'sand', [A + 6.2 - i * 1.0, 0.05, -1.3], { n: 9, area: [0.4, 0.02, 0.1], co: 1.3 }]]), ['fly', 'sao', [A + 0.42, 1.44, -0.9], [A + 2, 0.4], 1.0], noi('sao', [A + 1.6, 1.2], 'pointAt'), im('com', [A + 2.4, 0.2], 'gasp'), im('ti', [A + 2.4, 0.4]), im('lichnho', [A + 2.4, 0.6])] },
        { goc: 't1.l5', focus: khung(A + 3.55, 0.72, -1.5, 3.9, 4, -3), do: [...ocDat(), noi('lichnho', [A + 1.6, 1.6], 'holdShow'), ...nhin(['com', 'ti'], [A + 2.4, 0.2])],
          interactive: { type: 'slider', hint: '🐚 Kéo cho vỏ ốc mở ra', from: '🐚', to: '🌈', goal: 0.95, settleMs: 1700, xem: '🌈 Tám buồng nhỏ kìa!', focus: khung(A + 3.55, 0.62, -1.5, 2.85, 5, -3), drive: [['turn', 'oc/nap', MO, [0, 0, 0]]], steps: [{ at: 0.3, do: [['emit', 'bubbles', { at: 'oc', d: [1.0, 0.4, 0.1] }, { n: 10, area: [0.7, 0.05, 0.1], co: 1.6 }]] }, { at: 0.94, do: [['call', 'buong', 0]] }],
            onDone: [['turn', 'oc/nap', MO, 0], ['emit', 'sparkle', [A + 3.9, 0.7, -1.2], { n: 14, area: [0.9, 0.2, 0.05] }], im('com', [A + 1.6, 1.8], 'clap'), im('ti', [A + 1.2, 2], 'cheer')] } },
        { goc: 't1.l6', focus: chan(A + 0.35, 4.0, { yaw: -3, zt: -0.8 }), do: [...ocDat(), ['turn', 'oc/nap', [0, 0, 0], 1400, MO], ['walk', 'ti', [A - 0.66, -0.28], [A - 0.2, 2.2], 1.0], noi('ti', [A - 0.2, 2.2], 'gasp'), ...sau(1800, noi('ti', [A + 0.78, 0.8])), im('com', [A - 0.6, 1.4]), im('lichnho', [A - 0.6, 1.2])] },
        { goc: 't1.l7', focus: chan(A + 2.35, 5.3, { zt: -1.3, pitch: 2, yaw: -3 }), do: [...ocDong(), noi('lichnho', [A + 0.9, 2.2], 'holdShow'), ...sau(2200, noi('lichnho', [A + 2.2, 0.4], 'pointAt')), ...nhin(['com', 'ti'], [A + 2.4, 0.3]), ...sau(3000, ['call', 'bat'])] },
        { goc: 't1.l8', focus: chan(A + 0.15, 3.3, { yaw: 4, pitch: 3 }), do: [['hide', 'moi'], ['fly', 'sao', [A - 0.34, 1.38, -0.95], [A, 2.2], 1.0], noi('com', [A + 0.3, 2.2], 'wave'), ...sau(1900, noi('com', [A + 0.2, 2.2], 'cheer')), im('ti', [A + 0.06, 1.0], 'clap'), im('lichnho', [A + 0.06, 1.2]), ['glow', 'bong', 0.4, 700, 0, '#9fe6ff'], ...sau(1600, ['glow', 'bong', 0, 900, 0.4, '#9fe6ff'])] },
        { goc: 't1.l9', focus: chan(A + 0.75, 4.6, { zt: -1.0, pitch: 2, yaw: -3 }), do: [['put', 'oc', [A + 3.4, 0.95, -2.0], [0, 14, 4], 5200, 0], ...sau(400, ['emit', 'bubbles', [A + 2.9, 0.5, -1.7], { ms: 2400, rate: 18, area: [0.15, 0.05, 0.1], co: 1.7 }]), noi('lichnho', [A + 0.5, 2.2], 'holdShow'), ...sau(2600, noi('lichnho', [A + 1.2, 1.8], 'wave')), im('com', [A + 0.7, 0.9]), im('ti', [A + 0.7, 0.9], 'clap')] },
      ] },
    // ═════ trang 2 · bờ đá trơ trọi
    { zone: 'b', light: 'day', title: 'Bờ biển toàn đá', travelMs: 5200,
      camera: chan(B - 1.05, 6.8, { zt: -1.9, pitch: 3, yaw: 2 }), close: chan(B - 1.5, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: B - 1.18, z: -0.64, yaw: 14 }, ti: { x: B - 2.26, z: -0.36, yaw: 20 }, lichnho: { x: B - 0.62, z: -0.28, yaw: -20 }, sao: { x: B - 1.72, y: 1.42, z: -0.95, yaw: 10 } },
      setup: [['call', 'oc', 0], ['call', 'ban', 'b'], ['call', 'nuoc', 'b'], ['stop', 'bubbles'], ['hide', 'cong'], ['hide', 'songtap'], ...cheHien(), ['hide', 'boV'], ['hide', 'ocbe'], ...reuIt(), ...mayDat(MAYB, 22), ...bongDat(...BB, CO)],
      cham: [{ goc: 't2.c1', at: 'ti', d: [0, 0.42, 0], tu: 1, den: 4 }, { goc: 't2.c2', at: 'lichnho', d: [0, 0.42, 0], tu: 1, den: 4 }, { goc: 't2.c3', at: 'sao', d: [0, 0.3, 0], tu: 1, den: 4 }],
      beats: [
        { goc: 't2.l1', do: [['put', 'mtg', [MAYB[0] - 1.6, 3.2, MAYB[2] - 1.0], [0, 34, -12], 0, 0], ['delay', 120, ['put', 'mtg', MAYB, [0, 22, 0], 2300, 0]], ['delay', 2350, ['emit', 'dust', [MAYB[0], 0.05, -0.9], { n: 20, area: [1.0, 0.03, 0.2], co: 2 }]], im('com', [B - 3, 0.2]), im('ti', [B - 3.4, 0.6]), im('lichnho', [B - 2, 1.2]), im('sao', [B - 2.4, 1]), ...sau(2900, im('com', [B, 1]), im('ti', [B - 1, 1.2], 'gasp'))] },
        { goc: 't2.l2', focus: chan(B - 2.05, 4.7, { zt: -1.3, pitch: 2, yaw: 5 }), do: [...mayDat(MAYB, 22), noi('ti', [B - 1.9, 2.2], 'gasp'), ...sau(1700, ['walk', 'ti', [B - 2.10, -0.24], [B - 1.4, 2.0], 0.8]), ...sau(2300, noi('ti', [B - 1.0, 1.6])), im('com', [B - 2.2, 0.9]), im('lichnho', [B - 2.1, 0.9])] },
        { goc: 't2.l3', focus: chan(B - 0.75, 4.4, { zt: -1.2, pitch: 1, yaw: -4 }), do: [noi('lichnho', [B - 0.7, 2.2], 'holdShow'), ...sau(2300, noi('lichnho', [B + 0.4, 1.2], 'pointAt')), im('com', [B - 0.5, 0.8]), im('ti', [B - 0.7, 0.8]), ...sau(900, ['emit', 'dust', [B - 2.5, 0.5, -1.2], { ms: 2600, rate: 14, area: [0.2, 0.3, 0.2], co: 1.6 }])] },
        { goc: 't2.l4', focus: chan(B - 1.35, 3.3, { yaw: 4, pitch: 3 }), do: [['walk', 'com', [B - 1.30, -0.42], [B - 1.1, 2.2], 0.8], noi('com', [B - 1.1, 2.2]), ...sau(1700, noi('com', [B - 0.62, 0.9])), im('ti', [B - 1.3, 1.2]), im('lichnho', [B - 1.3, 1.2])] },
        { goc: 't2.l5', focus: chan(B + 0.35, 5.0, { zt: -1.4, pitch: 5, yaw: -3 }), do: [noi('lichnho', [B - 0.4, 2.2], 'wave'), ...sau(1400, noi('lichnho', [B + 0.9, 0.4], 'pointAt')), im('com', [B + 1, 0]), im('ti', [B + 1, 0.2]), ['glow', 'reu', 0.35, 800, 0, '#e0ffb0'], ...sau(2600, ['glow', 'reu', 0, 800, 0.35, '#e0ffb0'])] },
        { goc: 't2.l6', focus: khung(B + 1.95, 0.42, -1.75, 2.5, 20, -6), do: [['fly', 'sao', [B - 0.30, 1.30, -0.95], [B + 1, 0], 1.0], noi('sao', [B + 1, 0.2], 'pointAt'), ...sau(500, ['emit', 'sparkle', [B + 1.45, 0.38, -1.6], { n: 8, area: [0.15, 0.08, 0.05] }])] },
        { goc: 't2.l7', focus: chan(B + 0.0, 4.5, { zt: -1.0, pitch: 4, yaw: -4 }), do: [['put', 'bong', [BB3[0], 0, BB3[1]], [0, 0, 0], 1900, 0], ['walk', 'lichnho', [B + 0.22, -0.30], [B + 1, 0.4], 0.8], ['walk', 'com', [B - 0.42, -0.50], [B + 0.6, 1.0], 0.8], ['walk', 'ti', [B - 1.30, -0.40], [B, 1.0], 0.8], ...sau(1900, noi('com', [B + 0.4, 1.8], 'cheer')), ...sau(3000, noi('com', [B + 1.2, 0.2], 'pointAt'))] },
      ] },
    // ═════ trang 3 · thảm rêu sát mép nước
    { zone: 'b', light: 'morning', title: 'Rêu ven nước', travelMs: 1500,
      camera: chan(B + 0.75, 5.8, { zt: -1.6, pitch: 6, yaw: -3 }), close: chan(B, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: B - 0.02, z: -0.58, yaw: 30 }, ti: { x: B - 1.32, z: -0.44, yaw: 34 }, lichnho: { x: B - 0.68, z: -0.28, yaw: 14 }, sao: { x: B - 0.44, y: 1.42, z: -0.95, yaw: 14 } },
      setup: [['call', 'ban', 'b'], ['call', 'nuoc', 'b'], ['hide', 'cong'], ['hide', 'songtap'], ...cheHien(), ['hide', 'boV'], ['hide', 'ocbe'], ...reuVua(), ...mayDat(MAYB, 22), ...bongDat(...BB3, CO)],
      cham: [{ goc: 't3.c1', at: [B + 1.5, 0.35, -1.55], tu: 1, den: 4 }, { goc: 't3.c2', at: 'lichnho', d: [0, 0.42, 0], tu: 1, den: 4 }, { goc: 't3.c3', at: 'sao', d: [0, 0.3, 0], tu: 1, den: 4 }],
      beats: [
        { goc: 't3.l1', do: [im('com', [B + 1.4, -0.6]), im('ti', [B + 1, 0]), im('lichnho', [B + 1, 0.6]), im('sao', [B + 1, 0.4]), ['emit', 'drops', [B + 2.0, 0.2, -1.5], { ms: 2400, rate: 9, area: [1.0, 0.05, 0.05], co: 1.2 }]] },
        { goc: 't3.l2', focus: chan(B + 0.75, 4.4, { zt: -1.3, pitch: 6, yaw: -4 }), do: [noi('com', [B + 0.8, 1.6], 'gasp'), ...sau(1700, noi('com', [B + 1.2, 0], 'pointAt')), im('lichnho', [B + 1, 0.4]), ['size', 'reu/p2', [1.06, 1.06, 1.06], 500, 1], ...sau(600, ['size', 'reu/p2', 1, 600, 1.06])] },
        { goc: 't3.l3', focus: chan(B - 0.35, 3.3, { yaw: 3, pitch: 3 }), do: [['walk', 'lichnho', [B - 0.66, -0.24], [B - 0.4, 2.2], 0.8], noi('lichnho', [B - 0.4, 2.2], 'holdShow'), im('com', [B - 0.6, 1.0]), im('ti', [B - 0.66, 0.9])] },
        { goc: 't3.l4', focus: chan(B - 0.75, 3.4, { yaw: -4, pitch: 3 }), do: [['walk', 'ti', [B - 1.28, -0.32], [B - 0.9, 2.2], 0.8], noi('ti', [B - 0.9, 2.2], 'cheer'), ...sau(1800, noi('ti', [B, 1.0], 'pointAt')), im('com', [B - 1.2, 1.2]), im('lichnho', [B - 1.2, 1.2])] },
        { goc: 't3.l5', focus: chan(B + 0.85, 4.9, { zt: -1.5, pitch: 7, yaw: -3 }), do: [...reuVua(), noi('lichnho', [B - 0.3, 2.2], 'holdShow'), ...sau(1900, noi('lichnho', [B + 0.9, 0.4], 'pointAt')), im('com', [B + 1.3, -0.4]), im('ti', [B + 1, 0.2])],
          interactive: { type: 'swipe', hint: '🌊 Vuốt đưa sóng táp vào đá', strokes: 7, settleMs: 700, at: [B + 1.95, 0.55, -2.1], size: 220, focus: khung(B + 1.95, 0.62, -2.3, 3.7, 15, -2), each: [['call', 'songvo']], steps: [{ at: 0.25, do: moc([5, 6]) }, { at: 0.5, do: moc([7, 8]) }, { at: 0.75, do: moc([9, 10, 11]) }],
            onDone: [...reuDu(), ['hide', 'songtap'], ['emit', 'sparkle', [B + 1.95, 0.9, -2.0], { n: 16, area: [1.1, 0.3, 0.1] }], im('com', [B + 0.4, 2], 'clap'), im('ti', [B - 0.9, 2], 'cheer'), im('sao', [B, 2], 'cheer')] } },
        { goc: 't3.l6', focus: khung(B + 1.95, 0.45, -1.75, 2.5, 21, 5), do: [...reuDu(), ['hide', 'songtap'], ['fly', 'sao', [B + 0.72, 1.00, -1.00], [B + 1.8, 0], 1.0], noi('sao', [B + 1.7, 0.6], 'pointAt'), ...sau(900, ['glow', 'dep', 0.35, 700, 0, '#c0ffe0']), ...sau(2600, ['glow', 'dep', 0, 700, 0.35, '#c0ffe0'])] },
        { goc: 't3.l7', focus: khung(B + 2.45, 0.22, -1.72, 1.55, 30, 4), do: [['size', 'dep/d1', 1.1, 900, 1], ...sau(1000, ['size', 'dep/d1', 1, 900, 1.1]), ...sau(2100, ['size', 'dep/d2', 1.1, 800, 1]), ...sau(3000, ['size', 'dep/d2', 1, 800, 1.1]), noi('lichnho', [B + 0.4, 1.6], 'holdShow')] },
        { goc: 't3.l8', focus: chan(B + 0.55, 4.6, { zt: -1.2, pitch: 6, yaw: -3 }), do: [['fly', 'sao', [B - 0.44, 1.42, -0.95], [B, 2], 1.0], noi('com', [B + 0.3, 2.2], 'clap'), ...sau(1900, noi('com', [B + 1.2, 0.4], 'pointAt')), im('ti', [B + 0.4, 1.0], 'cheer'), im('lichnho', [B + 0.4, 1.0])] },
      ] },
    // ═════ trang 4 · xa bờ vẫn đá trơ, bạn trong vũng nước
    { zone: 'b', light: 'golden', title: 'Bờ vẫn trơ đá', travelMs: 1800,
      camera: chan(B - 0.35, 7.0, { za: 0.6, zt: -2.0, pitch: 4, yaw: 2 }), close: chan(B + 1.1, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: B + 0.44, z: -0.48, yaw: -34 }, ti: { x: B + 1.14, z: -0.70, yaw: -24 }, lichnho: { x: B + 1.86, z: -0.34, yaw: -28 }, sao: { x: B + 0.82, y: 1.42, z: -0.95, yaw: -14 } },
      setup: [['call', 'ban', 'b'], ['call', 'nuoc', 'b'], ['hide', 'cong'], ['hide', 'songtap'], ...reuDu(), ...cheHien(), ['hide', 'boV'], ['hide', 'ocbe'], ...mayDat(MAYB, 22), ...bongDat(...BB4, CO)],
      cham: [{ goc: 't4.c1', at: [B + 2.3, 0.95, -2.3], tu: 1, den: 1 }, { goc: 't4.c2', at: 'boV', d: [0, 0.14, 0], tu: 6, den: 8 }, { goc: 't4.c3', at: 'lichnho', d: [0, 0.42, 0], tu: 2, den: 4 }],
      beats: [
        { goc: 't4.l1', do: [im('com', [B + 1.6, -2.4]), im('ti', [B + 1.9, -2.2]), im('lichnho', [B + 0.9, 1.4]), ...sau(2600, im('com', [B - 1.5, 0.4]), im('ti', [B - 1.5, 0.6])), im('sao', [B - 0.6, 1])] },
        { goc: 't4.l2', focus: chan(B + 0.2, 4.6, { zt: -1.3, pitch: 2, yaw: 6 }), do: [['walk', 'ti', [B + 1.10, -0.40], [B + 0.6, 2.2], 0.8], noi('ti', [B + 0.6, 2.2], 'gasp'), ...sau(1700, noi('ti', [B - 0.8, 0.9], 'pointAt')), im('com', [B - 1.4, 0]), im('lichnho', [B + 0.9, 1.0])] },
        { goc: 't4.l3', focus: chan(B + 1.15, 3.9, { yaw: -5, zt: -1.0, pitch: 4 }), do: [noi('lichnho', [B + 1.5, 2.2], 'holdShow'), ...sau(2500, noi('lichnho', [B + 1.3, 1.6])), im('com', [B + 1.5, 0.9]), im('ti', [B + 1.7, 0.7])] },
        { goc: 't4.l4', focus: chan(B + 0.95, 3.2, { yaw: 4, pitch: 3 }), do: [['walk', 'com', [B + 0.36, -0.32], [B + 0.7, 2.2], 0.8], noi('com', [B + 0.7, 2.2]), ...sau(1900, noi('com', [B + 1.4, 1.0])), im('ti', [B + 0.5, 1.2]), im('lichnho', [B + 0.6, 1.1])] },
        { goc: 't4.l5', focus: chan(B - 0.15, 4.8, { zt: -1.3, pitch: 6, yaw: 4 }), do: [...cheHien(), noi('lichnho', [B + 1.3, 2.2], 'wave'), ...sau(2000, noi('lichnho', [B + 0.5, 0.8], 'pointAt')), im('com', [B - 0.9, -0.6]), im('ti', [B, 0.2])],
          interactive: { type: 'tap', hint: '💧 Chạm ba vũng nước tìm bạn nhỏ', focus: khung(B - 1.78, 0.18, -1.55, 2.75, 24, 0), settleMs: 900, targets: [{ at: [VUNG[2][0], 0.12, VUNG[2][2]], size: 92, do: loMat(3) }, { at: [VUNG[1][0], 0.12, VUNG[1][2]], size: 92, do: [...loMat(2), ['show', 'ocbe'], ['size', 'ocbe', 1.5, 500, 0.1]] }, { at: [VUNG[0][0], 0.12, VUNG[0][2]], size: 92, do: [...loMat(1), ['show', 'boV'], ['size', 'boV', 0.78, 500, 0.1]] }],
            onDone: [...cheCat(), ['show', 'boV'], ['show', 'ocbe'], ['fx', [VUNG[0][0], 0.35, VUNG[0][2] + 0.1]], im('com', [B, 1.6], 'clap'), im('ti', [B + 0.4, 1.8], 'cheer'), im('sao', [B, 1.6], 'cheer')] } },
        { goc: 't4.l6', focus: khung(B - 2.55, 0.34, -1.45, 1.95, 22, 6), do: [...cheCat(), ['show', 'boV'], ['size', 'boV', 0.78, 0], ['show', 'ocbe'], ['size', 'ocbe', 1.5, 0], ['fly', 'sao', [B - 2.02, 0.72, -1.55], [B - 2.6, -0.4], 1.6], noi('sao', [B - 2.4, 0.4], 'cheer'), ['delay', 500, ['put', 'boV', [BOV[0] + 0.05, BOV[1], BOV[2] + 0.02], [0, 20, 0], 2200, 0]]] },
        { goc: 't4.l7', focus: khung(B - 2.80, 0.12, -1.55, 1.5, 32, -4), do: [['put', 'boV', [BOV[0] + 0.05, BOV[1], BOV[2] + 0.02], [0, 20, 0], 0, 0], ['delay', 300, ['put', 'boV', [BOV[0] - 0.04, BOV[1], BOV[2]], [0, -24, 0], 3600, 0]], ['fly', 'sao', [B + 0.82, 1.42, -0.95], [B, 1], 1.6], noi('lichnho', [B + 0.9, 1.6], 'holdShow')] },
        { goc: 't4.l8', focus: chan(B + 0.75, 4.5, { zt: -1.1, pitch: 4, yaw: -3 }), do: [['walk', 'ti', [B + 1.12, -0.32], [B + 1.0, 2.2], 0.8], noi('ti', [B + 1.0, 2.2], 'holdShow'), ...sau(2500, noi('ti', [B + 0.9, 2.2], 'cheer')), im('com', [B + 1.1, 1.2], 'clap'), im('lichnho', [B + 1.2, 1.2]), im('sao', [B + 0.9, 2])] },
      ] },
    // ═════ trang 5 · vịnh cực nam lạnh dần
    { zone: 'c', light: 'bang', title: 'Cách đây khoảng 445 triệu năm', travelMs: 5600,
      camera: chan(C + 0.15, 6.8, { zt: -2.0, pitch: 4, yaw: 2 }), close: chan(C + 1.4, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: C + 0.78, z: -0.46, yaw: -20 }, ti: { x: C + 2.14, z: -0.38, yaw: -18 }, lichnho: { x: C + 1.46, z: -0.70, yaw: 0 }, sao: { x: C + 1.12, y: 1.42, z: -0.95, yaw: -6 } },
      setup: [['call', 'ban', 'c'], ['call', 'nuoc', 'c'], ['stop', 'bubbles'], ['hide', 'cong'], ...bang(MONG), ...[1, 2, 3, 4].map((i) => ['hide', `phu/c${i}`]), ['hide', 'khe'], ['hide', 'boC'], ['hide', 'conC'], ['hide', 'bang20'], ...conSang(), ...mayDat(MAYC, -18), ...bongDat(...BC, CO), ...catVo(), ['hide', 'bando'], ['hide', 'tem'], ['emit', 'snow', [C + 0.5, 3.6, -2.2], { loop: true, rate: 14, area: [5, 0.3, 1.8], co: 1.2 }]],
      cham: [{ goc: 't5.c1', at: 'vachbang', tu: 1, den: 3 }, { goc: 't5.c2', at: 'ti', d: [0, 0.42, 0], tu: 1, den: 4 }, { goc: 't5.c3', at: 'sao', d: [0, 0.3, 0], tu: 1, den: 9 }],
      beats: [
        { goc: 't5.l1', do: [['put', 'mtg', [MAYC[0] + 1.2, 3.2, MAYC[2] - 0.9], [0, -30, 12], 0, 0], ['delay', 120, ['put', 'mtg', MAYC, [0, -18, 0], 2300, 0]], im('com', [C + 2.6, 0.6]), im('ti', [C + 3.4, 0.6]), im('lichnho', [C + 2, 1.4]), im('sao', [C + 2, 1]), ...sau(2900, im('com', [C - 0.6, 0.6], 'gasp'), im('ti', [C + 1, 1.4]), im('lichnho', [C + 0.6, 1.4]))] },
        { goc: 't5.l2', focus: chan(C + 2.5, 6.6, { zt: -2.0, pitch: 3, yaw: -4 }), do: [...mayDat(MAYC, -18), ...phu(1, 2600, 0.05), ['emit', 'snow', [C + 4.2, 3.6, -4.4], { ms: 4200, rate: 46, area: [3, 0.3, 1.2], co: 1.5 }], im('com', [C + 2.6, -0.2]), im('ti', [C + 3.2, 0]), im('lichnho', [C + 2.6, 0.6])] },
        { goc: 't5.l3', focus: chan(C + 1.6, 3.3, { yaw: -4, pitch: 3 }), do: [...phu(1), ['walk', 'ti', [C + 2.10, -0.28], [C + 1.7, 2.2], 0.8], noi('ti', [C + 1.7, 2.2], 'gasp'), ['call', 'lac', 'ti', { deg: 3, hz: 7, ms: 1700, tho: 0.02 }], ...sau(2200, noi('ti', [C + 1.3, 1.4], 'pointAt')), im('com', [C + 1.9, 1.0]), im('lichnho', [C + 2.0, 1.0])] },
        { goc: 't5.l4', focus: chan(C + 0.1, 5.8, { zt: -2.0, pitch: 8, yaw: 3 }), do: [...bang(MONG), noi('lichnho', [C + 1.0, 2.0], 'holdShow'), ...sau(2100, noi('lichnho', [C + 0.1, 0.5], 'pointAt')), im('com', [C - 0.6, -0.4]), im('ti', [C + 0.4, 0.2])],
          interactive: { type: 'slider', hint: '❄️ Kéo cho băng dày lên', from: '🌊', to: '🧊', goal: 0.95, settleMs: 900, xem: '🧊 Nước rút, bãi cạn trơ ra!', focus: chan(C - 0.35, 6.3, { zt: -2.4, pitch: 9, yaw: 3 }), drive: [1, 2, 3].map((i) => ['size', `bang/t${i}`, [1, 1, 1], [1, MONG, 1]]), steps: [{ at: 0.4, do: [['emit', 'snow', [C - 1.2, 3.4, -5.5], { ms: 2600, rate: 50, area: [3, 0.3, 1.2], co: 1.5 }]] }],
            onDone: [...bang(1), im('com', [C + 0.4, 2], 'gasp'), im('ti', [C + 1.4, 2], 'gasp')] } },
        { goc: 't5.l5', focus: khung(C + 0.15, 0.78, -1.0, 3.9, 4, 2), do: [...bang(1), ['show', 'bang20'], ['size', 'bang20', 1, 600, 0.05], ...NHOM.flatMap((g, i) => [['delay', 3600 + i * 900, ['size', `bang20/g${g}`, 0.02, 800, 1]], ['delay', 4450 + i * 900, ['hide', `bang20/g${g}`]]]), noi('lichnho', [C + 1.0, 2.2], 'holdShow'), ...sau(2600, noi('lichnho', [C + 0.3, 0.9], 'pointAt')), im('com', [C + 0.2, 0.2]), im('ti', [C + 1.2, 0.8])] },
        { goc: 't5.l6', focus: chan(C + 1.2, 3.6, { yaw: 4, pitch: 3 }), do: [['size', 'bang20', 0.03, 400, 1], ['delay', 420, ['hide', 'bang20']], ['walk', 'com', [C + 0.72, -0.32], [C + 1.0, 2.2], 0.8], noi('com', [C + 1.0, 2.2], 'gasp'), ...sau(2200, noi('com', [C + 1.5, 1.0])), im('ti', [C + 1.0, 1.2]), im('lichnho', [C + 1.0, 1.2])] },
        { goc: 't5.l7', focus: khung(KHE[0] + 0.05, KHE[1] + 0.14, KHE[2] + 0.1, 2.0, 30, 4), do: [...bang(1), ['hide', 'bang20'], ['show', 'khe'], ['show', 'khe/che'], ['show', 'boC'], ['show', 'conC'], ['size', 'boC', 0.95, 700, 0.1], ['size', 'conC', 1.3, 700, 0.1], ['emit', 'bubbles', [KHE[0] + 0.1, KHE[1] + 0.08, KHE[2] + 0.1], { ms: 3000, rate: 9, area: [0.4, 0.02, 0.1], co: 1.2 }], ['delay', 900, ['put', 'conC', [KHE[0] + 0.24, KHE[1] + 0.30, KHE[2] + 0.05], [0, 24, 0], 900, 0]], noi('lichnho', [C + 0.8, 1.8], 'holdShow'), im('com', [C, 0])] },
        { goc: 't5.l8', focus: chan(C + 1.3, 3.5, { yaw: -3, pitch: 2 }), do: [['fly', 'sao', [C + 1.10, 1.26, -0.52], [C + 1.2, 2.2], 0.9], noi('sao', [C + 1.2, 2.2]), im('com', [C + 1.0, 1.2]), im('ti', [C + 1.3, 1.2]), im('lichnho', [C + 1.2, 1.2])] },
        { goc: 't5.l9', focus: chan(C + 0.2, 5.8, { zt: -2.0, pitch: 7, yaw: 3 }), do: [['fly', 'sao', [C + 1.12, 1.42, -0.95], [C + 1, 2], 0.9], ['hide', 'khe'], ...bang(MONG, 4200, 1), ...sau(1500, ['hide', 'boC'], ['hide', 'conC']), noi('lichnho', [C + 1.0, 2.2], 'holdShow'), ...sau(2400, noi('lichnho', [C + 0.5, 1.2], 'wave')), im('com', [C - 0.4, 0.2], 'cheer'), im('ti', [C + 0.6, 1.0], 'cheer')] },
        { goc: 't5.l10', focus: chan(C + 1.6, 3.0, { pitch: 7 }), do: [...bang(MONG), ...ghiVo([C + 2.0, 2.2], 200), im('com', [C + 1.8, 1.0]), im('lichnho', [C + 2.0, 1.0]), ...maySang()] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: chan(C + 1.45, 3.9, { pitch: 3 }), do: [...catVo(), im('com', [C + 1.2, 2.2], 'clap'), im('ti', [C + 1.8, 2.2]), im('lichnho', [C + 1.45, 2.2])], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: chan(C + 0.55, 4.3, { pitch: 3, zt: -0.3 }), do: [...banDo(11, [C - 0.85, 0.36, 0.30], { k: 0.95, yaw: 6 }), ...sau(900, im('com', [C + 0.2, 1.8], 'cheer')), im('ti', [C + 1.2, 2.0], 'clap'), im('lichnho', [C + 1.0, 2.2], 'cheer'), ['fly', 'sao', [C + 1.12, 1.42, -0.85], [C + 0.6, 2.2], 1.2]] },
      ] },
  ],
};
