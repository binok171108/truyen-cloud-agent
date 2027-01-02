// Chương 1 · Chiếc máy thời gian của Lịch Nhỏ.  a: phòng học của Tí, bàn có ngăn kéo, cửa sổ tròn (x -12) · b: hiên sau nhà có ba bảng tranh, đồng hồ hoa 24 giờ (x 0) · c: bãi cất cánh cuối vườn, vòm cổng hoa (x 12)
// Bé làm: kéo ngăn kéo cho ánh sáng xanh tràn ra · nối ba quy tắc với ba bảng tranh · quay đồng hồ hoa hết một ngày, trời đổi, khủng long gỗ mọc lên · bấm ba, hai, một cho đèn vòm sáng dần.
import { doChung, bongMo, bongThu, congMo, kimQuay, maySang, ghiVo, catVo, banDo, khungChan as chan } from '../shared/traidat.js?v=3';
const A = -12, B = 0, C = 12;
const khung = (x, y, z, dist, pitch = 5, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 41, up: up ?? 0.06 });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const LAM = '#9fe6ff', VANG = '#ffe08a';
// ── a: ngăn kéo, luồng sáng, máy thời gian
const NG = [A - 1.35, 0.485, -2.42], MO = [0, 0, 0.44], LU = [A - 1.35, 0.50, -2.18], MAY = [A + 1.62, 0.16, -1.80], MC = [C - 1.9, 0.05, -1.95];
const nganMo = (sang = 0.85) => [['move', 'ngan/hop', MO, 0], ['move', 'ngan/sang', MO, 0], ['glow', 'ngan/sang', sang, 0, 0, LAM]];
const luongDat = () => [['show', 'luong'], ['size', 'luong', 1, 0], ['glow', 'luong', 0.5, 0, 0, LAM], ['spin', 'luong', 'y', 70]];
const mayDat = (k = 0.88) => [['show', 'mtg'], ['size', 'mtg', k, 0], ['put', 'mtg', MAY, [0, -14, 0], 0, 0], ['glow', 'mtg/vanh', 0.7, 0], ['glow', 'mtg/mam', 0.9, 0, 0, LAM], ['call', 'noi', 'mtg', MAY[1], 0.045]];
const anA = () => [['call', 'noi', 0], ['hide', 'luong'], ['stop', 'light']];
// ── b: ba bảng, đồng hồ
const BG = [1, 2, 3].map((k) => [B - 4.15 + 1.2 * (k - 1), 1.62, -1.985]), BB = [B - 3.0, -0.46], CO = [1.70, 1.14, 1.0];
const den = (k, g = 0.95, ms = 350) => [['glow', `bang${k}/den`, g, ms, 0, VANG], ['glow', `bang${k}/tranh`, g * 0.16, ms, 0]];
const nhun = (k) => [['size', `bang${k}`, 1.10, 220, 1], ['delay', 240, ['size', `bang${k}`, 1, 260, 1.10]], ['emit', 'star', BG[k - 1], { n: 7, area: [0.5, 0.35, 0.1] }]];
const DH = [B + 3.0, 1.46, -2.55], NGHIENG = 14, tren = (r, x = 0, z = 0.12) => { const a = NGHIENG * Math.PI / 180; return [DH[0] + x, DH[1] + r * Math.cos(a) + z * Math.sin(a), DH[2] - r * Math.sin(a) + z * Math.cos(a)]; };
const K1 = [B + 5.72, 0, -2.0], K2 = [B + 4.25, 0, -0.55], TD = tren(1.515, 0, 0);
const klDat = () => [['show', 'klong1'], ['put', 'klong1', K1, [0, 14, 0], 0, 0], ['show', 'klong2'], ['put', 'klong2', K2, [0, 34, 0], 0, 0], ['call', 'klong', 1]];
const klMoc = (k, t0 = 0) => { const P = k === 1 ? K1 : K2, r = k === 1 ? 14 : 34, y = k === 1 ? -2.05 : -1.0; return [...sau(t0, ['put', `klong${k}`, [P[0], y, P[2]], [0, r, 0], 0, 0], ['show', `klong${k}`]), ...sau(t0 + 30, ['put', `klong${k}`, P, [0, r, 0], 850, 0], ['emit', 'leaves', [P[0], 0.15, P[2] + 0.3], { n: 12, area: [0.5, 0.05, 0.2], co: 1.3 }]), ...sau(t0 + 900, ['fx', [P[0], k === 1 ? 1.5 : 0.8, P[2] + 0.2]])]; };
const kim = (h) => [0, 0, -15 * h], GIO = { 4: 'dawn', 7: 'morning', 11: 'day', 16: 'golden', 19: 'dusk', 22: 'dem' };
// ── c: bàn ba nút, vòm cổng
const GX = C + 1.75, GZ = -1.75, NUT = (k) => [['move', `bangnut/n${k}`, [0, -0.026, -0.034], 0], ['glow', `bangnut/n${k}`, 0.45, 0], ['glow', `dencong/d${k}`, 1, 0, 0, VANG]];
const nutDat = () => [3, 2, 1].flatMap(NUT), nutTat = () => [3, 2, 1].flatMap((k) => [['move', `bangnut/n${k}`, [0, 0, 0], 0], ['glow', `bangnut/n${k}`, 0, 0], ['glow', `dencong/d${k}`, 0, 0]]);
const congDat = () => [['show', 'cong'], ['put', 'cong', [GX, 0, GZ], [0, 0, 0], 0, 0], ['size', 'cong', 1, 0], ['glow', 'cong', 0.5, 0, 0, LAM], ['show', 'nensao'], ['size', 'nensao', 1, 0], ['glow', 'nensao', 0.35, 0]];

const chay = (ctx, ten, f) => { const st = ctx.world[`__${ten}`] ||= {}; if (!st.chay) { st.chay = true; pc.Application.getApplication().on('update', () => { if (st.on) f(performance.now() / 1000, st); }); } return st; };
const calls = {
  // máy bay lơ lửng, nhấp nhô rất nhẹ
  noi(ctx, key, y = 0, h = 0.04) { const st = chay(ctx, 'noi', (t, s) => { const e = ctx.world.props[s.key]; if (!e?.enabled || e.__anim !== s.an) return; const p = e.getLocalPosition(); e.setLocalPosition(p.x, s.y + s.h * (1 + Math.sin(t * 1.7)), p.z); }); st.on = Boolean(key); if (key) { st.key = key; st.y = y; st.h = h; st.an = ctx.world.props[key].__anim; } },
  // khủng long gỗ gật đầu, vẫy đuôi
  klong(ctx, on = 1) {
    const N = (r) => ctx.world.P.node(r), st = chay(ctx, 'klong', (t) => {
      const a = Math.sin(t * 1.3), b = Math.sin(t * 0.8 + 1), c = Math.sin(t * 2.1), q = Math.sin(t * 1.5 + 2);
      for (const [r, x, y, z] of [['klong1/co', 0, 10 * b, 5 * a], ['klong1/mat', 0, 10 * b, 5 * a], ['klong1/duoi', 0, 16 * c, 3 * a], ['klong2/dau', 0, 13 * q, 6 * c], ['klong2/mat', 0, 13 * q, 6 * c], ['klong2/duoi', 0, 20 * Math.sin(t * 3), 0]]) { const e = N(r); if (e?.enabled) e.setLocalEulerAngles(x, y, z); }
    }); st.on = Boolean(on);
  },
  // chấm đỏ bé xíu phập phồng gọi mắt
  cham(ctx, on = 1) { const n = ctx.world.P.node('dongho/cham'), g = n.__co ||= n.getLocalScale().x, st = chay(ctx, 'cham', (t) => { const s = g * (1.15 + 0.30 * Math.sin(t * 4.2)); n.setLocalScale(s, s, s); }); st.on = Boolean(on); if (!on) n.setLocalScale(g, g, g); },
  // ba bạn đưa tay sang hai bên, nắm tay nhau
  namtay({ cast }, on = 1) {
    for (const id of ['ti', 'lichnho', 'com']) { const a = cast.actors[id], R = a?.__tay; if (R) { R.who0 ||= R.who; R.who = on ? { ...R.who0, ra: 0.80 } : R.who0; continue; } for (const [k, s] of [['armA', 1], ['armB', -1]]) { const b = a?.bones?.[k]; if (!b) continue; const g = b.__bq0 ||= b.bq.clone(); b.bq = on ? new pc.Quat().setFromEulerAngles(0, 0, s * 34).mul(g) : g.clone(); } }
  },
  // quả bóng bay tới, chạm vỏ bong bóng rồi nảy ra
  nay(ctx, k, tu, cham, ra, ms = 1000, t0 = 0) {
    const { world, now, run } = ctx, e = world.props[k]; if (now) { e.enabled = false; return; } e.__touched = true; const me = e.__anim = {}, L = (a, b, u, h) => a.map((v, i) => v + (b[i] - v) * u + (i === 1 ? h * 4 * u * (1 - u) : 0));
    ctx.later(t0, () => { if (e.__anim !== me) return; e.enabled = true; e.setLocalScale(1.25, 1.25, 1.25); let da = 0; world.tween(ms * 1.9, (q) => { if (e.__anim !== me) return; const t = q * 1.9; if (t < 1) e.setPosition(...L(tu, cham, t, 0.35)); else { if (!da) { da = 1; run(['fx', cham]); run(['glow', 'bong', 0.55, 160, 0, LAM]); run(['delay', 200, ['glow', 'bong', 0, 700, 0.55, LAM]]); run(['emit', 'ring', cham, { n: 3, co: 2 }]); } e.setPosition(...L(cham, ra, (t - 1) / 0.9, 0.5)); } e.setLocalEulerAngles(q * 500, q * 260, 0); }); });
  },
};

export const CHAPTER_SCRIPT = {
  n: 1, id: 'traidat-ch01', v: 1, icon: '🛸',
  cast: [], calls, dress: [],
  butterflies: [[A - 4.6, 0.9, -0.9], [A - 1.1, 1.5, -4.2], [B + 1.9, 1.0, -0.9], [C + 3.9, 1.0, -1.0]],
  moods: {
    dem: { tint: [0.84, 0.88, 1.0], sun: '#dfe4ff', k: 1.06, dir: [-4, 7.0, 8.8], ambient: [0.19, 0.21, 0.32], clear: [0.40, 0.48, 0.80], exposure: 1.04, fog: '#a0aede', glow: 0.95, sky: ['#3450a4', '#4668bc', '#6484d0', '#94a8e2', '#c4c0ea'], cloud: ['#c4cef0', '#7084c4', 0.6], stars: 1, orb: 1 },
    dusk: { tint: [0.96, 0.915, 0.99], k: 1.08, exposure: 1.02 },
  },
  props: {
    ...doChung({ mtg: MC, zone: 'a', yaw: 14, vo: true }),
    sach: { model: 'vo', zone: 'a', at: [A - 1.72, 0.70, -2.62], rot: [16, 14, 0], off: ['dong1', 'dong2', 'dong3'], hold: { socket: 'FRONT', offset: [0, 0.015, 0.15], euler: [38, 0, 0] } },
    ngan: { zone: 'a', at: NG }, luong: { zone: 'a', at: LU, hidden: true, thoang: true }, diacau: { zone: 'a', at: [A - 1.06, 0.665, -2.78] }, 
    ...Object.fromEntries(BG.map((p, i) => [`bang${i + 1}`, { zone: 'b', at: p }])), banh: { zone: 'b', at: [B + 0.1, 0.12, 0.2], hidden: true },
    dongho: { zone: 'b', at: DH, rot: [-NGHIENG, 0, 0] }, tdcon: { zone: 'b', at: TD, hidden: true }, klong1: { zone: 'b', at: K1, rot: [0, 14, 0], hidden: true }, klong2: { zone: 'b', at: K2, rot: [0, 34, 0], hidden: true },
    bangnut: { zone: 'c', at: [C - 0.12, 0, -1.55], scale: 1.12 }, dencong: { zone: 'c', at: [GX, 0, GZ], thoang: true }, nensao: { zone: 'c', at: [GX, 1.08, GZ - 1.25], hidden: true },
    tem: { zone: 'c', at: [C, 1.4, 0], hidden: true },
  },
  scenes: [
    // ═════ trang 1 · phòng học của Tí
    { zone: 'a', light: 'day', title: 'Chủ nhật ở nhà Tí',
      camera: khung(A - 0.25, 1.40, -1.7, 6.6, 3), close: chan(A - 0.7, 3.6, { za: -1.2 }),
      startActors: { ti: { x: A - 2.15, z: -1.42, yaw: 24 }, lichnho: { x: A + 0.72, z: -1.55, yaw: -16 }, com: { x: A - 0.62, z: -0.92, yaw: -14 }, sao: { x: A + 0.08, y: 1.22, z: -1.15, yaw: -16 } },
      setup: [['hide', 'mtg'], ['hide', 'luong'], ['show', 'vo'], ['hide', 'vo/cu'], ['put', 'vo', [A - 1.33, 0.70, -2.56], [16, -4, 0], 0, 0]],
      cham: [{ goc: 't1.c1', at: 'vo', d: [0, 0.05, 0], tu: 2 }, { goc: 't1.c2', at: 'ti', d: [0, 0.42, 0], tu: 3 }, { goc: 't1.c3', at: 'sao', d: [0, 0.25, 0], tu: 3 }],
      beats: [
        { goc: 't1.l1', do: [im('ti', [A - 1.5, 0.6]), im('lichnho', [A - 1.6, 0.4]), ['enter', 'com', [A - 4.9, 0.45], [A, 0.6]], ['enter', 'sao', [A - 5.5, 0.35], [A, 0.6]], ...sau(250, ['walk', 'com', [A - 0.62, -0.92], [A - 1.9, 0.6], 1.7, 'wave']), ...sau(100, ['fly', 'sao', [A + 0.08, 1.22, -1.15], [A - 1.6, 0.6], 2.0]), ...sau(2600, im('lichnho', [A - 0.5, 1.2], 'wave'))] },
        { goc: 't1.l2', focus: chan(A - 1.0, 3.7, { yaw: -4, za: -1.15 }), do: [noi('sao', [A - 1.5, 0.3]), ['fly', 'sao', [A - 1.28, 1.20, -0.98], [A - 1.9, 0.9], 1.2], ...sau(1300, noi('sao', [A - 1.6, 1.6])), im('ti', [A - 1.2, 1.0]), im('com', [A - 1.6, 0.6])] },
        { goc: 't1.l3', focus: chan(A - 1.45, 3.0, { yaw: 4, za: -1.3 }), do: [noi('ti', [A - 1.3, 1.8], 'wave'), ...sau(1800, noi('ti', [A - 1.5, 1.8], 'gasp')), im('com', [A - 1.9, 0.5]), im('sao', [A - 1.9, 0.9])] },
        { goc: 't1.l4', focus: chan(A - 1.3, 3.5, { pitch: 5, yaw: 2, za: -0.95, zt: -1.9 }), do: [['fly', 'sao', [A - 0.36, 1.36, -1.62], [A - 1.4, 0.4], 1.2], noi('ti', [A - 1.2, 0.6], 'pointAt'), ['spin', 'diacau/cau', 'y', 60], ['glow', 'diacau/cau', 0.25, 700, 0], im('com', [A - 1.5, 0.2])] },
        { goc: 't1.l5', focus: chan(A - 1.55, 2.9, { pitch: 7, yaw: -3, za: -1.35, zt: -2.0 }), do: [noi('ti', [A - 1.1, 1.0]), ['spin', 'diacau/cau', 'y', 110], ['emit', 'sparkle', [A - 1.06, 1.0, -2.6], { n: 9, area: [0.25, 0.2, 0.1] }], im('com', [A - 1.3, -0.2])] },
        { goc: 't1.l6', focus: chan(A - 0.35, 3.0, { yaw: -2, za: -1.05 }), do: [['spin', 'diacau/cau', 'y', 24], ['glow', 'diacau/cau', 0, 600, 0.25], noi('com', [A - 0.9, 1.6], 'gasp'), ...sau(2000, noi('com', [A - 0.3, 1.8])), im('ti', [A - 1.0, 0.8]), im('lichnho', [A - 0.5, 0.8])] },
        { goc: 't1.l7', focus: chan(A - 1.75, 2.7, { yaw: 5, za: -1.35 }), do: [['hold', 'ti', 'sach'], noi('ti', [A - 1.6, 2.0], 'holdShow'), im('com', [A - 2.0, 0.3])] },
        { goc: 't1.l8', focus: chan(A - 1.2, 3.3, { yaw: 2, za: -1.25 }), do: [['drop', 'ti'], ['put', 'sach', [A - 1.72, 0.70, -2.62], [16, 14, 0], 500, 0.15], noi('ti', [A - 1.2, 1.6], 'cheer'), ...sau(1700, noi('ti', [A - 1.0, 1.8])), im('com', [A - 1.7, 0.8]), im('sao', [A - 1.4, 0.8]), im('lichnho', [A - 0.9, 0.9])] },
        { goc: 't1.l9', focus: chan(A - 1.15, 3.7, { pitch: 4, yaw: 3, za: -1.35, zt: -2.5 }), do: [im('ti', [A - 1.4, -3.4]), ['call', 'lac', 'ti', { deg: 3, hz: 0.5, ms: 2600, tho: 0.10 }], ...sau(2400, im('ti', [A - 1.3, 0.8])), ['walk', 'com', [A - 0.35, -1.30], [A - 2.2, -1.5], 1.0], im('lichnho', [A - 1.2, -2.6]), ['emit', 'light', [A - 1.35, 1.5, -3.0], { ms: 3600, rate: 7, area: [0.5, 0.4, 0.1] }]] },
      ] },
    // ═════ trang 2 · ngăn kéo thần kỳ
    { zone: 'a', light: 'golden', title: 'Ngăn kéo thần kỳ', travelMs: 1500,
      camera: chan(A - 0.45, 4.5, { pitch: 4, za: -1.0, zt: -1.8 }), close: chan(A - 0.6, 3.5, { za: -1.2 }),
      startActors: { ti: { x: A - 2.15, z: -1.42, yaw: 24 }, com: { x: A + 0.02, z: -1.05, yaw: -18 }, lichnho: { x: A - 0.56, z: -1.72, yaw: -8 }, sao: { x: A + 0.72, y: 1.22, z: -1.35, yaw: -20 } },
      setup: [['hide', 'mtg'], ['hide', 'luong'], ['show', 'vo'], ['hide', 'vo/cu'], ['put', 'vo', [A - 1.33, 0.70, -2.56], [16, -4, 0], 0, 0], ['glow', 'ngan/sang', 0, 0], ['move', 'ngan/hop', [0, 0, 0], 0], ['move', 'ngan/sang', [0, 0, 0], 0]],
      cham: [{ goc: 't2.c1', at: 'ngan/hop', d: [0, 0, 0.1], tu: 2 }, { goc: 't2.c2', at: 'lichnho', d: [0, 0.4, 0], tu: 3 }, { goc: 't2.c3', at: 'sao', d: [0, 0.25, 0], tu: 3 }],
      beats: [
        { goc: 't2.l1', do: [im('lichnho', [A - 1.3, 0.6], 'wave'), ...sau(1500, im('lichnho', [A - 1.35, -1.5], 'reachTouch')), im('ti', [A - 1.2, 0.4]), im('com', [A - 1.3, -0.6]), im('sao', [A - 1.0, 0.4])],
          interactive: { type: 'slider', hint: '🗄️ Kéo ngăn kéo bàn học ra', from: '🗄️', to: '✨', goal: 0.95, focus: chan(A - 0.85, 3.5, { pitch: 10, za: -1.35, zt: -2.1 }), drive: [['move', 'ngan/hop', MO, [0, 0, 0]], ['move', 'ngan/sang', MO, [0, 0, 0]], ['glow', 'ngan/sang', 0.85, 0, LAM]],
            steps: [{ at: 0.35, do: [['emit', 'sparkle', [A - 1.35, 0.55, -2.15], { n: 8, area: [0.3, 0.1, 0.1] }]] }, { at: 0.75, do: [['emit', 'light', [A - 1.35, 0.55, -2.15], { ms: 1800, rate: 14, area: [0.3, 0.05, 0.15] }], im('ti', [A - 1.3, 0.2], 'gasp'), im('com', [A - 1.3, -0.4], 'gasp')] }],
            onDone: [...nganMo(), ['fx', [A - 1.35, 0.75, -2.0]]] } },
        { goc: 't2.l2', focus: chan(A - 1.2, 3.1, { yaw: 2, za: -1.45 }), do: [...nganMo(0.6), noi('lichnho', [A - 1.3, 0.9]), ...sau(1800, noi('lichnho', [A - 0.9, 1.6], 'holdShow')), im('ti', [A - 1.0, 0.5])] },
        { goc: 't2.l3', focus: chan(A - 1.05, 3.8, { pitch: 5, za: -1.0, zt: -1.95 }), do: [...nganMo(), ['show', 'luong'], ['size', 'luong', 1, 1300, 0.04], ['glow', 'luong', 0.5, 900, 0, LAM], ['spin', 'luong', 'y', 70], ['emit', 'light', { at: 'luong', d: [0, 0.4, 0] }, { ms: 3600, rate: 20, area: [0.35, 0.5, 0.2] }], ['emit', 'sparkle', { at: 'luong', d: [0, 0.8, 0] }, { ms: 3000, rate: 9, area: [0.45, 0.4, 0.2] }], im('ti', [A - 1.3, 0.2], 'gasp'), im('com', [A - 1.2, -0.3], 'gasp'), im('lichnho', [A - 1.0, 1.0], 'holdShow'), im('sao', [A - 0.9, 0.5], 'cheer')] },
        { goc: 't2.l4', focus: chan(A - 0.6, 3.3, { yaw: -5, za: -1.2 }), do: [...luongDat(), noi('com', [A - 0.8, 1.2], 'gasp'), ...sau(1900, noi('com', [A - 0.6, 1.4])), im('lichnho', [A - 0.2, 0.6])] },
        { goc: 't2.l5', focus: chan(A - 1.0, 3.3, { pitch: 6, yaw: 2, za: -1.35, zt: -1.9 }), do: [noi('lichnho', [A - 0.5, 1.2], 'holdShow'), ...sau(2200, noi('lichnho', [A - 1.3, 0.2], 'pointAt')), ['show', 'mtg'], ['size', 'mtg', 0.10, 0], ['put', 'mtg', [A - 1.35, 0.48, -2.14], [0, 0, 0], 0, 0], ...sau(900, ['put', 'mtg', [A - 1.35, 0.98, -2.12], [0, 0, 0], 1300, 0], ['size', 'mtg', 0.16, 1300, 0.10]), ['glow', 'mtg/vanh', 0.8, 0], im('com', [A - 1.1, -0.2])] },
        { goc: 't2.l6', focus: chan(A + 0.1, 5.1, { pitch: 3, za: -0.8, zt: -1.7 }), do: [...luongDat(), ['show', 'mtg'], ['put', 'mtg', [A - 1.35, 0.98, -2.12], [0, 0, 0], 0, 0], ['size', 'mtg', 0.16, 0], ...sau(100, ['put', 'mtg', MAY, [0, -14, 0], 2300, 0.75]), ...sau(700, ['size', 'mtg', 0.88, 1700, 0.16]), ['glow', 'mtg/vanh', 0.8, 400, 0], ['glow', 'mtg/mam', 0.9, 400, 0, LAM], ...sau(2500, ['call', 'noi', 'mtg', MAY[1], 0.045], ['fx', [A + 1.62, 1.2, -1.2]], ['emit', 'sparkle', [A + 1.62, 0.9, -1.0], { n: 14, area: [0.9, 0.4, 0.2] }]), ['walk', 'com', [A - 0.10, -0.80], [A + 1.0, 0.2], 1.0], ['fly', 'sao', [A + 0.25, 1.50, -1.65], [A + 1.2, 0.4], 1.0], im('ti', [A, 0.2], 'gasp'), ...sau(1500, im('com', [A + 1.3, 0.2], 'cheer')), im('lichnho', [A + 1.0, 0.2])] },
        { goc: 't2.l7', focus: chan(A - 0.55, 4.0, { yaw: 2, za: -1.2 }), do: [...mayDat(), ['walk', 'ti', [A - 1.35, -1.12], [A - 0.2, 1.2], 1.4, 'cheer'], ...sau(1500, noi('ti', [A - 0.6, 1.5])), im('lichnho', [A - 1.0, 0.6]), im('com', [A - 1.0, 1.0])] },
        { goc: 't2.l8', focus: chan(A - 0.75, 2.9, { yaw: -3, za: -1.3 }), do: [noi('lichnho', [A - 1.1, 0.8], 'wave'), im('ti', [A - 0.7, 0.6]), im('com', [A - 0.6, 0.6])] },
        { goc: 't2.l9', focus: chan(A + 0.25, 4.7, { pitch: 4, yaw: 2, za: -0.8, zt: -1.7 }), do: [noi('lichnho', [A + 0.4, 1.0], 'pointAt'), ...sau(2300, noi('lichnho', [A - 0.4, 1.6], 'holdShow')), ...kimQuay(3, 2600), im('com', [A + 1.4, 0.0]), im('ti', [A + 0.9, 0.2]), ['emit', 'light', { at: 'mtg', d: [0, 0.3, 0.3] }, { ms: 3000, rate: 10, area: [0.8, 0.05, 0.4] }]] },
      ] },
    // ═════ trang 3 · hiên sau nhà, ba bảng quy tắc
    { zone: 'b', light: 'morning', title: 'Ba quy tắc an toàn', travelMs: 5200,
      camera: chan(B - 2.6, 6.2, { pitch: 3, za: -0.3, zt: -1.5 }), close: chan(B - 3.0, 3.8),
      leave: [['call', 'noi', 0], ['hide', 'luong'], ['size', 'mtg', 0.24, 600, 0.88], ['put', 'mtg', [A + 1.6, 1.78, 0.9], [0, 20, 0], 700, 0.2], ...sau(720, ['put', 'mtg', [B + 1.6, 2.05, 0.7], [0, 20, 0], 3300, 0.3]), ...sau(4050, ['hide', 'mtg'])],
      startActors: { ti: { x: B - 4.02, z: -0.28, yaw: 18 }, com: { x: B - 3.30, z: -0.44, yaw: 8 }, lichnho: { x: B - 2.28, z: -0.40, yaw: -14 }, sao: { x: B - 1.62, y: 0.98, z: -0.50, yaw: -20 } },
      setup: [...anA(), ['hide', 'mtg'], ['hide', 'bong'], ['hide', 'vo'], ...[1, 2, 3].flatMap((k) => den(k, 0, 0))],
      cham: [{ goc: 't3.c1', at: 'bang2', tu: 1, den: 7 }, { goc: 't3.c2', at: 'bang1', tu: 3, den: 7 }, { goc: 't3.c3', at: 'lichnho', d: [0, 0.4, 0], tu: 2 }],
      beats: [
        { goc: 't3.l1', do: [noi('lichnho', [B - 3.0, 1.6], 'pointAt'), ...sau(2000, noi('lichnho', [B - 2.9, 1.6], 'holdShow')), im('com', [B - 2.5, 1.0]), im('ti', [B - 2.6, 1.0]), im('sao', [B - 2.6, 1.2])] },
        { goc: 't3.l2', focus: chan(B - 2.9, 3.4, { yaw: -2 }), do: [noi('lichnho', [B - 2.9, 1.4], 'wave'), im('com', [B - 2.4, 1.0]), im('ti', [B - 2.6, 1.2], 'cheer'), im('sao', [B - 2.5, 1.2])] },
        { goc: 't3.l3', focus: chan(B - 3.05, 4.7, { pitch: 1.5, za: -0.3, zt: -1.0 }), do: [...den(1), ...nhun(1), ...bongMo(...BB, CO, 900), noi('lichnho', [B - 3.2, 1.2], 'holdShow'), ...sau(1700, im('com', [B - 2.8, 1.6], 'cheer'), im('ti', [B - 3.4, 1.6], 'gasp')), im('sao', [B - 2.6, 1.0])] },
        { goc: 't3.l4', focus: chan(B - 2.9, 3.3, { yaw: 3 }), do: [noi('lichnho', [B - 2.8, 1.6]), ...sau(2300, noi('lichnho', [B - 2.9, 1.4], 'holdShow')), im('com', [B - 2.6, 1.6]), im('ti', [B - 3.6, 2.0]), ['emit', 'bubbles', [B - 3.0, 0.5, 0.0], { ms: 2600, rate: 6, area: [1.0, 0.3, 0.2], co: 1.1 }]] },
        { goc: 't3.l5', focus: chan(B - 2.35, 3.2, { yaw: -5 }), do: [noi('sao', [B - 2.3, 1.4]), ['fly', 'sao', [B - 1.66, 1.06, -0.40], [B - 2.4, 1.6], 0.7], im('lichnho', [B - 1.7, 0.8]), im('com', [B - 1.9, 0.8])] },
        { goc: 't3.l6', focus: chan(B - 2.2, 4.1, { yaw: -2 }), do: [noi('lichnho', [B - 2.4, 1.4], 'wave'), ...sau(2400, noi('lichnho', [B - 2.5, 1.6], 'holdShow')), ['call', 'nay', 'banh', [B + 0.5, 1.5, 0.3], [B - 1.25, 0.62, -0.20], [B + 0.55, 0.13, 0.15], 1000, 900], ...sau(1950, im('com', [B - 1.6, 1.0], 'cheer'), im('ti', [B - 2.4, 1.2], 'clap')), im('sao', [B - 1.3, 1.2])] },
        { goc: 't3.l7', focus: chan(B - 2.9, 4.5, { pitch: 1.5, za: -0.3, zt: -1.0 }), do: [...bongThu(CO), ['hide', 'banh'], ...den(1, 0.3), ...den(2), ...nhun(2), noi('lichnho', [B - 2.8, 1.2], 'pointAt'), ...sau(2400, noi('lichnho', [B - 2.8, 1.6])), im('com', [B - 2.9, 1.0]), im('ti', [B - 3.2, 1.0]), im('sao', [B - 2.5, 1.2])] },
        { goc: 't3.l8', focus: chan(B - 2.7, 4.5, { pitch: 1.5, yaw: -2, za: -0.3, zt: -1.0 }), do: [...den(2, 0.3), ...den(3), ...nhun(3), ['walk', 'lichnho', [B - 2.45, -0.36], [B - 2.5, 1.6], 1.2], ...sau(900, noi('lichnho', [B - 2.6, 1.4], 'holdShow')), im('com', [B - 2.2, 1.0]), im('ti', [B - 2.6, 1.0]), im('sao', [B - 2.4, 1.2])] },
        { goc: 't3.l9', focus: chan(B - 3.0, 3.2, { yaw: 2 }), do: [...[1, 2, 3].flatMap((k) => den(k, 0)), noi('com', [B - 2.7, 1.8], 'cheer'), im('lichnho', [B - 2.9, 1.2]), im('ti', [B - 3.3, 1.2])],
          interactive: { type: 'noi', hint: '🔗 Nối ba quy tắc với đúng bức tranh', focus: { ...chan(B - 2.95, 6.9, { pitch: 1, za: -0.3, zt: -1.5 }), target: [B - 2.95, 1.62, -1.5] }, thuTu: [1, 2, 0],
            cap: [['Không mang', 3], ['Bong bóng', 1], ['Chỉ nhìn', 2]].map(([chu, k]) => ({ tu: { chu }, den: { prop: `bang${k}` }, do: [...den(k), ...nhun(k)] })),
            onDone: [...[1, 2, 3].flatMap((k) => den(k)), im('com', [B - 2.8, 1.8], 'clap'), im('ti', [B - 3.4, 1.8], 'cheer'), im('sao', [B - 2.2, 1.6], 'cheer')] } },
        { goc: 't3.l10', focus: chan(B - 3.25, 3.3, { yaw: 5 }), do: [...[1, 2, 3].flatMap((k) => den(k)), noi('ti', [B - 3.2, 1.8], 'cheer'), ...sau(1700, noi('ti', [B - 3.1, 1.8])), im('com', [B - 3.7, 1.0]), im('lichnho', [B - 3.4, 1.0])] },
      ] },
    // ═════ trang 4 · đồng hồ hoa 24 giờ
    { zone: 'b', light: 'day', title: 'Một ngày của Trái Đất', travelMs: 3600,
      camera: chan(B + 2.35, 6.3, { pitch: 3, za: -0.3, zt: -1.7 }), close: chan(B + 1.3, 3.8, { zt: -0.9 }),
      startActors: { ti: { x: B + 0.18, z: -0.22, yaw: 24 }, com: { x: B + 0.92, z: -0.42, yaw: 18 }, lichnho: { x: B + 1.78, z: -0.42, yaw: -10 }, sao: { x: B + 1.42, y: 1.50, z: -0.80, yaw: 10 } },
      setup: [['hide', 'bong'], ['hide', 'banh'], ['hide', 'klong1'], ['hide', 'klong2'], ['call', 'klong', 0], ['call', 'cham', 0], ['hide', 'tdcon'], ['turn', 'dongho/kim', kim(9), 0], ...catVo(), ['hide', 'vo/cu']],
      cham: [{ goc: 't4.c1', at: 'dongho/cham', tu: 9, den: 9 }, { goc: 't4.c2', at: 'ti', d: [0, 0.42, 0], tu: 2 }, { goc: 't4.c3', at: 'klong1', d: [0, 0.9, 0], tu: 7 }],
      beats: [
        { goc: 't4.l1', do: [noi('lichnho', [B + 0.9, 1.4], 'holdShow'), im('ti', [B + 1.6, 0.8], 'gasp'), im('com', [B + 1.7, 0.8]), ...sau(2600, noi('lichnho', [B + 0.7, 1.6]))] },
        { goc: 't4.l2', focus: chan(B + 1.05, 3.1, { yaw: 2 }), do: [noi('com', [B + 1.3, 1.6], 'gasp'), ...sau(2200, noi('com', [B + 1.8, 1.0])), im('lichnho', [B + 1.2, 1.0]), im('ti', [B + 0.9, 0.8])] },
        { goc: 't4.l3', focus: chan(B + 1.3, 3.2, { yaw: -3 }), do: [noi('lichnho', [B + 1.2, 1.6], 'holdShow'), ['emit', 'petals', [B + 1.9, 2.3, -0.9], { ms: 3000, rate: 26, area: [1.8, 0.2, 0.4] }], im('com', [B + 1.3, 1.6], 'cheer'), im('ti', [B + 0.8, 1.2])] },
        { goc: 't4.l4', focus: chan(B + 2.45, 5.3, { pitch: 2.5, za: -0.3, zt: -1.9 }), do: [noi('lichnho', [B + 2.2, 0.8], 'pointAt'), ...sau(2500, noi('lichnho', [B + 1.4, 1.6])), ['turn', 'dongho/kim', kim(24), 2600, kim(9)], ['glow', 'dongho/so', 0.35, 600, 0], ...sau(2800, ['fx', tren(0.8)]), im('com', [B + 2.2, 0.6]), im('ti', [B + 1.6, 0.6]), im('sao', [B + 2.2, 0.8])] },
        { goc: 't4.l5', focus: chan(B + 2.6, 5.9, { pitch: 1, za: -0.35, zt: -2.0 }), do: [['light', 'dem', 1200], ['turn', 'dongho/kim', kim(0), 0], noi('lichnho', [B + 2.0, 1.0], 'pointAt'), ...sau(900, ['show', 'tdcon'], ['size', 'tdcon', 1, 900, 0.05], ['glow', 'tdcon', 0.35, 800, 0, '#ffb060'], ['emit', 'sparkle', tren(1.5, 0, 0.3), { n: 16, area: [0.3, 0.3, 0.1] }]), ...sau(1900, ['fx', tren(1.5, 0, 0.3)]), ['spin', 'tdcon', 'y', 40], im('com', [B + 2.2, 0.6], 'gasp'), im('ti', [B + 1.6, 0.6], 'gasp')] },
        { goc: 't4.l6', focus: chan(B + 2.6, 5.5, { pitch: 2.5, za: -0.3, zt: -1.9 }), do: [['light', 'dem', 300], ['show', 'tdcon'], ['size', 'tdcon', 1, 0], noi('lichnho', [B + 1.9, 1.2], 'pointAt'), im('com', [B + 2.2, 0.6]), im('ti', [B + 1.6, 0.6]), im('sao', [B + 2.2, 0.8])],
          interactive: { type: 'quay', hint: '🕚 Quay kim từ nửa đêm tới gần 11 giờ đêm', at: 'dongho', truc: 'z', vong: 1, chieu: 1, nac: 24, vongMs: 5200, size: 210, settleMs: 1100, focus: chan(B + 2.85, 6.1, { pitch: 2, za: -0.3, zt: -1.9 }), drive: [['turn', 'dongho/kim', kim(22.75), kim(0)]],
            onNac: (i, api) => { if (GIO[i]) api.run(['light', GIO[i], 700]); if (i === 21) for (const c of klMoc(1)) api.run(c); if (i === 23) for (const c of klMoc(2)) api.run(c); },
            onDone: [['turn', 'dongho/kim', kim(22.75), 0], ['light', 'dem', 500], ...klDat(), im('com', [B + 2.0, 1.4], 'cheer'), im('ti', [B + 1.2, 1.4], 'cheer'), im('sao', [B + 2, 1.4], 'cheer')] } },
        { goc: 't4.l7', focus: chan(B + 1.05, 3.5, { yaw: -2 }), do: [['light', 'dem', 300], ...klDat(), noi('sao', [B + 1.6, 1.6]), ['fly', 'sao', [B + 1.36, 1.30, -0.62], [B + 1.6, 1.6], 0.8], im('lichnho', [B + 1.3, 1.2]), im('com', [B + 1.5, 0.9]), im('ti', [B + 1.2, 0.9])] },
        { goc: 't4.l8', focus: chan(B + 2.8, 5.5, { pitch: 2, za: -0.3, zt: -1.9 }), do: [['turn', 'dongho/kim', kim(23.98), 2000, kim(22.75)], ...sau(2050, ['fx', tren(0.95)], ['call', 'cham', 1]), noi('lichnho', [B + 2.1, 1.0], 'pointAt'), ...sau(2300, noi('lichnho', [B + 1.5, 1.6], 'holdShow')), im('com', [B + 2.3, 0.4]), im('ti', [B + 1.6, 0.4]), im('sao', [B + 2.2, 0.6])] },
        { goc: 't4.l9', focus: khung(B + 2.86, 2.28, -2.6, 1.75, 2, 0, 0), do: [['turn', 'dongho/kim', kim(23.98), 0], ['call', 'cham', 1], ...sau(600, ['emit', 'star', tren(1.0, -0.02, 0.2), { n: 6, area: [0.3, 0.2, 0.05] }]), im('lichnho', [B + 2.4, 0.2], 'pointAt'), im('com', [B + 2.3, 0.4], 'gasp'), im('ti', [B + 1.8, 0.4], 'gasp')] },
        { goc: 't4.l10', focus: chan(B + 0.85, 3.2, { yaw: 4 }), do: [['light', 'day', 1200], noi('ti', [B + 0.9, 1.6], 'gasp'), ...sau(1900, noi('ti', [B + 1.0, 1.6], 'cheer')), im('com', [B + 0.4, 1.2]), im('lichnho', [B + 0.7, 1.0])] },
        { goc: 't4.l11', focus: khung(B + 0.42, 0.72, -0.25, 2.1, 11, 4), do: [['light', 'day', 300], ['hide', 'vo/cu'], ...ghiVo([B + 0.35, 2.2], 0), im('com', [B + 0.2, 0.8]), im('lichnho', [B + 0.6, 1.0])] },
      ] },
    // ═════ trang 5 · bãi cất cánh, cổng thời gian
    { zone: 'c', light: 'dusk', title: 'Cổng thời gian mở ra', travelMs: 5200,
      camera: chan(C - 0.05, 6.8, { pitch: 3, za: -0.2, zt: -1.9 }), close: chan(C + 0.1, 3.8, { zt: -0.9 }),
      leave: [...catVo()],
      startActors: { ti: { x: C - 1.55, z: -0.28, yaw: 20 }, com: { x: C + 0.78, z: -0.46, yaw: -10 }, lichnho: { x: C - 0.86, z: -0.62, yaw: 10 }, sao: { x: C + 0.28, y: 1.45, z: -0.85, yaw: -6 } },
      setup: [['call', 'klong', 0], ['call', 'cham', 0], ['show', 'mtg'], ['size', 'mtg', 1, 0], ['put', 'mtg', MC, [0, 14, 0], 0, 0], ['glow', 'mtg/vanh', 0.6, 0], ['hide', 'cong'], ['hide', 'nensao'], ...nutTat(), ['hide', 'bando'], ['hide', 'tem']],
      cham: [{ goc: 't5.c1', at: 'mtg', d: [0, 0.75, 0.4], tu: 2, den: 5 }, { goc: 't5.c2', at: 'sao', d: [0, 0.25, 0], tu: 7, den: 7 }, { goc: 't5.c3', at: 'com', d: [0, 0.42, 0], tu: 3, den: 7 }],
      beats: [
        { goc: 't5.l1', do: [noi('lichnho', [C - 1.2, 0.8], 'pointAt'), ['turn', 'mtg/kim', [0, 0, 250], 2600, [0, 0, 0]], ...maySang(), ...sau(2600, ['fx', 'mtg/kim'], noi('lichnho', [C - 0.5, 1.6], 'holdShow')), im('com', [C - 0.6, 0.8]), im('ti', [C - 1.6, 1.2]), im('sao', [C - 0.6, 0.8])] },
        { goc: 't5.l2', focus: chan(C - 1.2, 3.2, { yaw: 4, zt: -0.8 }), do: [noi('ti', [C - 1.1, 1.8], 'gasp'), ['call', 'lac', 'ti', { deg: 2.2, hz: 7, ms: 2600, tho: 0.02 }], im('lichnho', [C - 1.3, 1.0])] },
        { goc: 't5.l3', focus: chan(C - 0.2, 3.9, { yaw: -3, zt: -0.8 }), do: [noi('com', [C + 0.5, 1.8], 'cheer'), ...sau(2300, noi('com', [C + 0.2, 1.0])), ['fly', 'sao', [C + 0.10, 1.28, -0.66], [C + 0.5, 1.2], 0.9], im('lichnho', [C + 0.1, 1.0])] },
        { goc: 't5.l4', focus: chan(C - 0.05, 3.6, { yaw: 2, zt: -0.8 }), do: [noi('sao', [C + 0.3, 1.8], 'cheer'), ['call', 'lac', 'sao', { deg: 12, hz: 2.2, ms: 2200, tho: 0.05 }], ['emit', 'notes', { at: 'sao', d: [0, 0.3, 0.1] }, { n: 7 }], im('com', [C + 0.5, 1.2], 'clap')] },
        { goc: 't5.l5', focus: chan(C - 0.3, 3.9, { zt: -1.0 }), do: [...nutTat(), ['walk', 'lichnho', [C - 0.70, -0.90], [C - 0.5, 0.8], 1.2], ...sau(1100, noi('lichnho', [C - 0.5, 1.0], 'pointAt')), ['fly', 'sao', [C + 0.52, 1.62, -1.30], [C + 0.3, 1.4], 1.0], ['walk', 'com', [C + 1.0, -0.90], [C + 0.2, 1.0], 1.0], im('ti', [C - 0.9, 1.0])],
          interactive: { type: 'tap', hint: '👆 Bấm ba, hai, một', seq: true, focus: chan(C + 0.52, 3.2, { pitch: 9, yaw: -2, za: -1.05, zt: -1.5 }), targets: [3, 2, 1].map((k) => ({ at: `bangnut/n${k}`, times: 1, size: 60, do: [['move', `bangnut/n${k}`, [0, -0.026, -0.034], 180], ['glow', `bangnut/n${k}`, 0.45, 250, 0], ['glow', `dencong/d${k}`, 1, 350, 0, VANG], ['fx', `bangnut/n${k}`], ['emit', 'sparkle', [GX, { 3: 0.6, 2: 1.5, 1: 2.35 }[k], GZ + 0.3], { n: 10, area: [1.2, 0.2, 0.1] }]] })),
            onDone: [...nutDat(), ['glow', 'mtg/vanh', 1, 400, 0.5], im('com', [C + 0.9, 0.8], 'cheer'), im('ti', [C - 0.6, 1.2], 'cheer'), im('sao', [C + 0.9, 1], 'cheer')] } },
        { goc: 't5.l6', focus: chan(C + 0.15, 5.8, { pitch: 2, za: -0.25, zt: -1.8 }), do: [...nutDat(), ['turn', 'mtg/kim', [0, 0, 360 * 7], 3200, [0, 0, 0]], ['glow', 'mtg/vanh', 0.9, 400, 0.5], ...sau(500, ...congMo(GX, GZ, 0, 1300), ['show', 'nensao'], ['size', 'nensao', 1, 1300, 0.04], ['glow', 'nensao', 0.35, 1200, 0]), ...sau(1900, ['fx', [GX, 1.3, GZ + 0.3]]), im('com', [C + 1.4, -0.6], 'gasp'), im('ti', [C + 0.2, 0.2], 'gasp'), im('lichnho', [C, 0.9]), im('sao', [C + 1.4, 0.2], 'gasp')] },
        { goc: 't5.l7', focus: chan(C + 1.35, 4.3, { yaw: -2, zt: -1.1 }), do: [...nutDat(), ...congDat(), ['spin', 'cong/glassyMang', 'z', -90], ['walk', 'com', [C + 2.26, -0.54], [C + 1.3, 1.8], 1.2, 'cheer'], ...sau(1100, noi('com', [C + 1.4, 1.8], 'cheer')), ...sau(200, ['walk', 'lichnho', [C + 1.72, -0.60], [C + 1.3, 1.2], 1.4]), ...sau(500, ['walk', 'ti', [C + 1.16, -0.54], [C + 1.2, 1.0], 1.5]), ['fly', 'sao', [C + 2.62, 1.45, -0.95], [C + 1.6, 1.2], 1.2]] },
        { goc: 't5.l8', focus: chan(C + 1.72, 4.8, { pitch: 2.5, za: -0.75, zt: -2.0 }), do: [['emit', 'light', [GX, 1.0, GZ + 0.2], { ms: 5600, rate: 18, area: [0.7, 0.7, 0.1] }], ['call', 'namtay', 1], im('ti', [C + 1.3, 2.4]), im('lichnho', [C + 1.72, 2.4]), im('com', [C + 2.1, 2.4]),
          ...sau(1500, ['walk', 'lichnho', [C + 1.83, -2.56], [C + 1.75, 2], 1.0], ['walk', 'com', [C + 2.38, -2.30], [C + 2.2, 2], 1.0], ['walk', 'ti', [C + 1.28, -2.30], [C + 1.3, 2], 1.0]), ...sau(1800, ['fly', 'sao', [C + 2.02, 1.50, -2.40], [C + 1.8, 2], 1.2]), ...sau(4300, ['size', 'cong/glassyMang', 0.04, 600, 1], ['fx', [GX, 1.2, GZ + 0.2]])] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: chan(C + 1.72, 4.6, { pitch: 1, za: -1.2, zt: -2.0 }), do: [['size', 'cong/glassyMang', 0.04, 0], ['call', 'namtay', 0], im('com', [C + 2.1, 2], 'clap'), im('ti', [C + 1.4, 2]), im('lichnho', [C + 2.0, 2])], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: chan(C + 2.25, 4.7, { pitch: 1, za: -1.2, zt: -2.0 }), do: [['size', 'cong/glassyMang', 0.04, 0], ['call', 'namtay', 0], ...banDo(1, [C + 3.35, 0.36, -0.35], { k: 0.95, yaw: -10 }), ...sau(900, im('com', [C + 2.3, 1.6], 'cheer')), im('ti', [C + 1.9, 1.8], 'clap'), im('lichnho', [C + 2.6, 1.6])] },
      ] },
  ],
};
