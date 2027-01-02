// Chương 3 · Trái Đất nóng như lửa.  a: bãi đá nóng bên hồ đá chảy, máy đậu trên đá (x -12) · b: chân núi lửa (x 0) · c: cao nguyên hố tròn dưới trời sao băng (x 12)
// Bé làm: vuốt cho bong bóng phồng lên trùm cả nhóm · chạm bọt đá cho nổ lốp bốp · kéo đá nóng dâng lên cho núi phun · đẩy Trái Đất nhỏ hứng đá, càng hứng càng lớn.
import { doChung, bongDat, bongThu, congMo, congDong, kimQuay, maySang, ghiVo, catVo, banDo, khungChan as chan } from '../shared/traidat.js?v=3';
const A = -12, B = 0, C = 12, NX = B + 0.3, NZ = -8.6, MIENG = [NX, 4.45, NZ];
const khung = (x, y, z, dist, pitch = 5, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 41, up: up ?? 0.06 });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const BA = [A + 0.1, -0.42], BB = [B - 1.3, -0.45], BC = [C - 1.45, -0.45], CO = [1.72, 1.30, 1.12];
// ── dung nham: ba dòng, khúc này chảy xong mới tới khúc kế
const DONG = [...[1, 2, 3, 4, 5, 6].map((k) => ['d1', k]), ...[1, 2, 3, 4, 5, 6].map((k) => ['d2', k]), ...[1, 2, 3, 4, 5].map((k) => ['d3', k])];
const dongHien = () => DONG.flatMap(([d, k]) => [['show', `dong/${d}s${k}`], ['size', `dong/${d}s${k}`, 1, 0]]);
const dongChay = (t0 = 0) => DONG.flatMap(([d, k]) => { const t = t0 + { d1: 0, d2: 350, d3: 700 }[d] + (k - 1) * 520; return [['delay', t, ['show', `dong/${d}s${k}`]], ['delay', t, ['size', `dong/${d}s${k}`, [1, 1, 1], 620, [0.7, 0.03, 0.7]]]]; });
const phunDat = () => [['show', 'cot'], ['size', 'cot', 1, 0], ['show', 'mach'], ['size', 'mach', 1, 0], ...dongHien(), ['call', 'lua', 1], ['call', 'khoi', 1], ['emit', 'sparks', [NX, 5.6, NZ], { loop: true, rate: 16, area: [0.5, 0.5, 0.2], co: 5 }]];
// ── mảnh đá vũ trụ: lao từ `tu` tới `den`; den có hố thì hố hiện ra
const bay = (k, tu, den, ms = 1000, t0 = 0, ho) => { const dx = tu[0] - den[0], dy = tu[1] - den[1], r = [0, 0, -Math.atan2(dx, dy) * 180 / Math.PI]; return [['delay', t0, ['put', k, tu, r, 0, 0]], ['delay', t0, ['show', k]], ['delay', t0 + 20, ['put', k, den, r, ms, 0]], ['delay', t0 + ms + 30, ['hide', k]], ...(ho ? [['delay', t0 + ms, ['fx', den]], ['delay', t0 + ms, ['emit', 'dust', den, { n: 14, area: [0.4, 0.05, 0.3], co: 3 }]], ['delay', t0 + ms, ['show', ho]], ['delay', t0 + ms, ['size', ho, HO[ho][3], 420, 0.08]]] : [])]; };
const HO = { ho1: [C + 0.75, 0.01, -2.2, 0.8], ho2: [C + 2.55, 0.01, -1.75, 0.62], ho3: [C + 2.6, 0.01, -4.9, 1.05] }, hoAt = (h) => HO[h].slice(0, 3);
const hoDat = () => Object.keys(HO).flatMap((h) => [['show', h], ['size', h, HO[h][3], 0]]);
const BOT = [[A + 0.75, -0.11, -2.75], [A + 1.75, -0.11, -3.35], [A + 2.55, -0.11, -2.62], [A + 3.45, -0.11, -3.3]];

const calls = {
  // bọt đá trong hồ phập phồng mãi, mỗi cái một nhịp
  bot(ctx, on = 1) {
    const { world } = ctx, st = world.__bot ||= {}; st.on = on; if (st.chay) return; st.chay = true;
    pc.Application.getApplication().on('update', () => { if (!st.on) return; const t = performance.now() / 1000; BOT.forEach((_, i) => { const n = world.P.node(`bot${i + 1}/phong`); if (!n?.enabled || st[`no${i}`]) return; const u = (t * 0.42 + i * 0.31) % 1, s = 0.55 + 0.55 * u; n.setLocalScale(s, s * (0.9 + 0.12 * Math.sin(t * 7 + i)), s); }); });
  },
  // bé chạm: bọt căng tròn rồi nổ, đá nóng bắn lên, vành sóng loang ra; lát sau bọt mới lại phồng
  no(ctx, i) {
    const { world, now, run } = ctx, st = world.__bot ||= {}, p = BOT[i], n = world.P.node(`bot${i + 1}/phong`), v = world.P.node(`bot${i + 1}/vanh`); if (now || !n) return; st[`no${i}`] = 1; const s0 = n.getLocalScale().x;
    world.tween(260, (k) => { const s = s0 + (1.75 - s0) * k; n.setLocalScale(s, s, s); if (k >= 1) { n.setLocalScale(0.02, 0.02, 0.02); run(['emit', 'sparks', [p[0], p[1] + 0.3, p[2]], { n: 26, area: [0.12, 0.08, 0.08], co: 3.2 }]); run(['fx', [p[0], p[1] + 0.35, p[2]]]); world.tween(700, (u) => { const w = 1 + 0.45 * u; v.setLocalScale(w, 1, w); if (u >= 1) v.setLocalScale(1, 1, 1); }); world.tween(1500, (u) => { if (u >= 1) st[`no${i}`] = 0; }); } });
  },
  // khói từ miệng núi: sáu cụm tròn nối nhau dâng lên, to dần rồi tan
  khoi(ctx, on = 1) { const { world } = ctx, st = world.__khoi ||= {}; st.on = on; for (let i = 1; i <= 6; i++) world.props[`khoi${i}`].enabled = Boolean(on); if (st.chay) return; st.chay = true; pc.Application.getApplication().on('update', () => { if (!st.on) return; const t = performance.now() / 1000; for (let i = 0; i < 6; i++) { const e = world.props[`khoi${i + 1}`]; if (!e.enabled) continue; const u = (t * 0.11 + i / 6) % 1, s = (0.5 + 2.1 * u) * (u < 0.1 ? u / 0.1 : u > 0.8 ? (1 - u) / 0.2 : 1); e.setPosition(NX + 0.35 * Math.sin(i * 2.3) + 1.7 * u * u, 4.7 + 5.0 * u, NZ - 0.9 - 0.4 * (i % 2)); e.setLocalScale(Math.max(0.02, s), Math.max(0.02, s * 0.9), Math.max(0.02, s)); e.setLocalEulerAngles(0, i * 60, t * 8 * (i % 2 ? 1 : -1)); } }); },
  // cột lửa phập phồng
  lua(ctx, on = 1) { const { world } = ctx, st = world.__lua ||= {}; st.on = on; if (st.chay) return; st.chay = true; pc.Application.getApplication().on('update', () => { const c = world.props.cot; if (!st.on || !c?.enabled || c.__lon) return; const t = performance.now() / 1000; c.setLocalScale(1 + 0.05 * Math.sin(t * 5.1), 1 + 0.11 * Math.sin(t * 3.7) + 0.05 * Math.sin(t * 9), 1 + 0.05 * Math.sin(t * 4.3)); }); },
  // hòn đá nóng văng tới, chạm vỏ bong bóng rồi nảy ra
  nay(ctx, k, tu, cham, ra, ms = 1000, t0 = 0) {
    const { world, now, run } = ctx, e = world.props[k]; if (now) { e.enabled = false; return; } e.__touched = true; const me = e.__anim = {}, L = (a, b, u, h) => a.map((v, i) => v + (b[i] - v) * u + (i === 1 ? h * 4 * u * (1 - u) : 0));
    ctx.later(t0, () => { if (e.__anim !== me) return; e.enabled = true; e.setLocalScale(1.5, 1.5, 1.5); let da = 0; world.tween(ms * 1.8, (q) => { if (e.__anim !== me) return; const t = q * 1.8; if (t < 1) e.setPosition(...L(tu, cham, t, 0.7)); else { if (!da) { da = 1; run(['fx', cham]); run(['glow', 'bong', 0.55, 160, 0, '#9fe6ff']); run(['delay', 200, ['glow', 'bong', 0, 700, 0.55, '#9fe6ff']]); run(['emit', 'ring', cham, { n: 3, co: 2 }]); } e.setPosition(...L(cham, ra, (t - 1) / 0.8, 0.35)); } e.setLocalEulerAngles(q * 700, q * 300, 0); if (q >= 1) { e.enabled = false; run(['emit', 'dust', ra, { n: 6 }]); } }); });
  },
};

export const CHAPTER_SCRIPT = {
  n: 3, id: 'traidat-ch03', v: 1, icon: '🌋',
  cast: [], calls, dress: [],
  moods: {
    lua: { tint: [1.0, 0.975, 0.95], sun: '#ffdcb4', k: 1.16, dir: [-6, 6.4, 8.2], ambient: [0.16, 0.15, 0.22], clear: [0.62, 0.62, 0.84], exposure: 0.98, fog: '#f4c4ac', glow: 0.7, sky: ['#4c80da', '#6496e4', '#8ea4e6', '#eeaaa8', '#ffbc74'], cloud: ['#ffe0c4', '#d898a8', 0.9], stars: 0, orb: 0 },
    luado: { tint: [1.0, 0.965, 0.945], sun: '#ffd0a4', k: 1.14, dir: [-6, 6.2, 8.2], ambient: [0.17, 0.15, 0.23], clear: [0.60, 0.58, 0.82], exposure: 0.98, fog: '#f0b4a4', glow: 0.8, sky: ['#4a74d2', '#648ce4', '#8c9ce4', '#f4a090', '#ffb060'], cloud: ['#ffd4bc', '#c88ca4', 0.9], stars: 0, orb: 0 },
    tim: { tint: [0.985, 0.965, 1.0], sun: '#ffd8c0', k: 1.10, dir: [-6, 6.6, 8.0], ambient: [0.18, 0.18, 0.29], clear: [0.45, 0.50, 0.80], exposure: 1.0, fog: '#d4acc4', glow: 0.7, sky: ['#3f5cb4', '#5f70cc', '#8c84dc', '#c494cc', '#ffbc94'], cloud: ['#f0cce0', '#a088c0', 0.8], stars: 0.6, orb: 0 },
    sau: { tint: [1.0, 0.985, 0.97], sun: '#ffe6c8', k: 1.15, dir: [-6.4, 6.4, 8.2], ambient: [0.16, 0.16, 0.22], clear: [0.6, 0.72, 0.9], exposure: 0.98, fog: '#f6d0b8', glow: 0.6, sky: ['#4c92e2', '#5ea2ec', '#80b2f0', '#f0c4bc', '#ffd494'], cloud: ['#fff0dc', '#e0b0b4', 0.95], stars: 0, orb: 0 },
  },
  props: {
    ...doChung({ mtg: [A - 2.85, 0, -2.05], zone: 'a', yaw: 16 }),
    ...Object.fromEntries(BOT.map((p, i) => [`bot${i + 1}`, { model: 'bot', zone: 'a', at: p, rot: [0, i * 70, 0], scale: [0.62, 0.5, 0.66, 0.54][i] }])),
    mach: { zone: 'b', at: [NX, 0, NZ], hidden: true }, dong: { zone: 'b', at: [NX, 0, NZ], off: DONG.map(([d, k]) => `${d}s${k}`) }, cot: { zone: 'b', at: MIENG, hidden: true },
    ...Object.fromEntries([1, 2, 3, 4, 5, 6].map((k) => [`khoi${k}`, { model: 'khoi', zone: 'b', at: MIENG, hidden: true }])),
    bom: { zone: 'b', at: [NX, 3, -6], hidden: true },
    ...Object.fromEntries([1, 2, 3, 4, 5, 6].map((k) => [`tb${k}`, { model: 'tb', zone: 'c', at: [C, 6, -10], hidden: true }])),
    ...Object.fromEntries(Object.keys(HO).map((h, i) => [h, { model: 'ho', zone: 'c', at: hoAt(h), rot: [0, i * 50, 0], scale: HO[h][3], hidden: true }])),
    cau: { zone: 'c', at: [C + 1.35, 0, -0.75], hidden: true },
    ...Object.fromEntries([1, 2, 3, 4, 5].map((k) => [`da${k}`, { model: 'da1', zone: 'c', at: [C + 1, 2.6, -0.75], hidden: true }])),
    tem: { zone: 'a', at: [A, 1.4, 0], hidden: true },
  },
  scenes: [
    // ═════ trang 1 · bãi đá nóng
    { zone: 'a', light: 'lua', title: 'Cách đây khoảng 4,5 tỉ năm',
      camera: khung(A + 0.15, 1.32, -1.35, 6.4, 3), close: chan(A + 0.1, 3.6),
      startActors: { com: { x: A - 0.05, z: -0.62, yaw: 6 }, ti: { x: A - 0.80, z: -0.28, yaw: 14 }, lichnho: { x: A + 0.68, z: -0.30, yaw: -14 }, sao: { x: A + 1.12, y: 1.12, z: -0.6, yaw: -20 } },
      setup: [['hide', 'bong'], ['call', 'bot', 1], ['emit', 'sparks', [A + 2.2, 0.0, -3.3], { loop: true, rate: 7, area: [1.8, 0.02, 0.9], co: 2.2 }]],
      cham: [{ goc: 't1.c1', at: 'bot3', d: [0, 0.35, 0], tu: 3, den: 6 }, { goc: 't1.c2', at: 'mtg', d: [0, 0.75, 0.4], tu: 1 }, { goc: 't1.c3', at: 'ti', d: [0, 0.42, 0], tu: 3 }],
      beats: [
        { goc: 't1.l1', do: [['hide', 'mtg'], ...congMo(A - 0.8, -2.35, 8, 800), ...[['ti', -1.22, -1.75], ['com', -0.72, -2.05], ['lichnho', -0.24, -1.7]].map(([id, x, z]) => ['enter', id, [A + x, z], [A, 2]]), ['enter', 'sao', [A - 0.8, -2.2], [A, 2]],
          ['delay', 700, ['put', 'mtg', [A - 1.3, 0.35, -2.7], [0, 16, 0], 0, 0]], ['delay', 700, ['show', 'mtg']], ['delay', 710, ['size', 'mtg', 1, 1100, 0.15]], ['delay', 710, ['put', 'mtg', [A - 2.85, 0, -2.05], [0, 16, 0], 1200, 0.5]], ['delay', 1900, ['emit', 'dust', [A - 2.85, 0.05, -1.3], { n: 12, area: [0.8, 0.02, 0.2], co: 2 }]],
          ...sau(1300, ['walk', 'lichnho', [A + 0.68, -0.30], [A + 0.3, 2], 1.7]), ...sau(1900, ['walk', 'com', [A - 0.05, -0.62], [A, 2], 1.5]), ...sau(2500, ['walk', 'ti', [A - 0.80, -0.28], [A - 0.5, 2], 1.5]), ...sau(1500, ['fly', 'sao', [A + 1.12, 1.12, -0.6], [A + 0.4, 2], 1.5]), ...sau(4000, ...congDong(600))] },
        { goc: 't1.l2', focus: chan(A - 0.35, 2.75, { yaw: 6, pitch: 3 }), do: [['hide', 'cong'], noi('ti', [A + 0.1, 2.2], 'gasp'), ...sau(1700, noi('ti', [A - 0.4, 2.2])), im('com', [A + 0.6, 2]), im('lichnho', 'ti')] },
        { goc: 't1.l3', focus: chan(A + 0.05, 3.1, { yaw: -3 }), do: [noi('lichnho', [A - 0.1, 2.2], 'wave'), im('com', 'lichnho'), im('ti', 'lichnho'), ...bongDat(...BA, [0.1, 0.1, 0.1])],
          interactive: { type: 'swipe', hint: '🫧 Vuốt tròn cho bong bóng phồng lên', strokes: 9, at: [A + 0.1, 1.0, -0.2], size: 230, focus: khung(A + 0.1, 1.06, -0.6, 4.9, 5), drive: [['size', 'bong', CO, [0.1, 0.1, 0.1]]], 
            each: [['emit', 'bubbles', [A + 0.1, 0.5, 0.2], { n: 5, area: [1.0, 0.3, 0.1], co: 1.4 }]], onDone: [...bongDat(...BA, CO), ['fx', [A + 0.1, 1.9, 0.2]], ['emit', 'sparkle', [A + 0.1, 1.3, 0.3], { n: 14, area: [1.4, 0.9, 0.1] }], im('com', [A, 2.2], 'cheer'), im('ti', [A - 0.5, 2.2], 'clap')] } },
        { goc: 't1.l4', focus: khung(A - 1.85, 0.82, -1.1, 3.4, 5, 8), do: [...bongDat(...BA, CO), ...kimQuay(4, 2400), noi('lichnho', [A - 2.4, -0.9], 'pointAt'), im('com', [A - 2.4, -0.6]), im('ti', [A - 2.4, -0.6])] },
        { goc: 't1.l5', focus: chan(A + 0.75, 3.3, { yaw: -4 }), do: [noi('lichnho', [A + 1.6, 1.4], 'pointAt'), ...sau(1500, noi('lichnho', [A + 0.3, 2.2])), im('com', [A + 1.4, 1.2]), im('ti', [A + 1.2, 1.4])] },
        { goc: 't1.l6', focus: chan(A + 0.05, 2.7, { yaw: 2, za: -0.35 }), do: [noi('com', [A + 0.5, 2], 'gasp'), ...sau(1500, noi('com', 'lichnho')), im('lichnho', 'com')] },
        { goc: 't1.l7', focus: chan(A + 1.25, 4.3, { yaw: -6, pitch: 8, zt: -1.3 }), do: [noi('lichnho', [A + 1.8, -1.2], 'pointAt'), ...sau(1900, noi('lichnho', [A + 0.6, 2.2], 'holdShow')), im('com', [A + 1.6, -0.4]), im('ti', [A + 1.6, 0.2]), ...[0, 1, 2, 3].flatMap((i) => sau(500 + i * 620, ['call', 'no', (i * 3) % 4]))] },
        { goc: 't1.l8', focus: chan(A + 1.0, 4.0, { yaw: -4, pitch: 6, zt: -1.0 }), do: [noi('sao', [A + 1.6, 1.6], 'pointAt'), im('com', [A + 1.7, 0.2], 'pointAt'), im('ti', [A + 1.4, 1.2], 'gasp'), im('lichnho', 'com')],
          interactive: { type: 'tap', hint: '👆 Chạm vào bọt đá cho nổ lốp bốp', focus: khung(A + 2.2, 0.42, -2.6, 3.9, 15, -5, 0.1), targets: BOT.map((p, i) => ({ at: { at: `bot${i + 1}`, d: [0, 0.12, 0] }, times: 2, size: 84, each: [['call', 'no', i]] })), onDone: [...[0, 1, 2, 3].flatMap((i) => sau(i * 170, ['call', 'no', i])), im('com', [A + 0.6, 2], 'clap'), im('sao', [A + 1, 2], 'cheer')] } },
      ] },
    // ═════ trang 2 · núi lửa
    { zone: 'b', light: 'luado', title: 'Núi lửa phun lửa', travelMs: 5000,
      camera: khung(B - 0.25, 1.75, -1.8, 7.2, 3), close: chan(B - 1.2, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: B - 1.35, z: -0.62, yaw: 10 }, ti: { x: B - 2.12, z: -0.34, yaw: 16 }, lichnho: { x: B - 0.62, z: -0.34, yaw: -10 }, sao: { x: B - 1.76, y: 1.40, z: -0.85, yaw: 10 } },
      setup: [['call', 'bot', 0], ['hide', 'cong'], ...bongDat(...BB, CO), ],
      cham: [{ goc: 't2.c1', at: [NX, 3.9, NZ + 1.4], tu: 1 }, { goc: 't2.c2', at: 'sao', d: [0, 0.3, 0], tu: 1 }, { goc: 't2.c3', at: 'com', d: [0, 0.42, 0], tu: 1 }],
      beats: [
        { goc: 't2.l1', do: [im('com', [B + 0.6, 1.2], 'pointAt'), im('ti', [B, 1.2], 'gasp'), im('lichnho', [B + 0.4, 1.6]), im('sao', [B + 0.6, 1.6])],
          interactive: { type: 'slider', hint: '🌋 Kéo cho đá nóng dâng lên trong núi', from: '🪨', to: '🌋', goal: 0.95, settleMs: 4600, xem: '🌋 Núi phun rồi kìa!', focus: chan(B - 0.25, 7.6, { pitch: -3, zt: -1.8 }), drive: [['size', 'mach', [1, 1, 1], [1, 0.03, 1]], ['glow', 'mach', 0.7, 0.1, '#ff9a4a']],
            steps: [{ at: 0.04, do: [['show', 'mach']] }, { at: 0.45, do: [['call', 'khoi', 1], im('ti', [B, 1.2], 'gasp')] }, { at: 0.8, do: [['emit', 'sparks', MIENG, { n: 30, area: [0.4, 0.2, 0.2], co: 5 }]] }, { at: 0.94, do: [['show', 'mach'], ['size', 'mach', 1, 0], ['show', 'cot'], ['size', 'cot', 1, 700, 0.05], ['emit', 'sparks', [NX, 5.6, NZ], { ms: 3500, rate: 60, area: [0.6, 0.7, 0.3], co: 6 }], ...dongChay(500), ...sau(900, ['call', 'lua', 1], ['call', 'khoi', 1]), im('com', [B - 0.4, 2.2], 'cheer'), im('ti', [B - 1.2, 2.2], 'cheer'), im('sao', [B, 2], 'cheer')] }],
            onDone: [...phunDat()] } },
        { goc: 't2.l2', focus: chan(B - 0.55, 6.2, { yaw: -2, pitch: -2.5, zt: -2.0 }), do: [...phunDat(), noi('sao', [B + 0.5, 1.6], 'cheer'), ...sau(1800, noi('sao', [B - 0.6, 2.2])), im('com', [B - 1.7, 1.8], 'cheer'), im('ti', [B - 0.6, 2], 'clap'), im('lichnho', [B - 0.4, 2])] },
        { goc: 't2.l3', focus: chan(B - 0.35, 6.0, { yaw: 4, pitch: 0, zt: -1.6 }), do: [noi('lichnho', [B - 0.2, 2.2], 'holdShow'), ...sau(1700, noi('lichnho', [B + 0.8, 1.2], 'pointAt')), im('com', 'lichnho'), im('ti', 'lichnho')] },
        { goc: 't2.l4', focus: chan(B - 1.2, 2.8, { yaw: 3 }), do: [noi('com', [B - 0.9, 2.2], 'gasp'), ...sau(1700, noi('com', 'lichnho')), im('lichnho', 'com')] },
        { goc: 't2.l5', focus: chan(B - 0.6, 4.0, { yaw: -2 }), do: [noi('lichnho', [B - 1.0, 2.2], 'wave'), ['call', 'nay', 'bom', [B + 1.5, 3.4, -4.4], [B + 0.22, 1.72, -0.30], [B + 2.0, 0.08, -0.95], 1100, 900], ...sau(2050, im('com', [B - 0.6, 2.2], 'gasp'), im('ti', [B - 1.2, 2.2], 'gasp')), ...sau(3300, im('com', [B - 0.9, 2.2], 'cheer'), noi('lichnho', [B - 1.0, 2.2]))] },
        { goc: 't2.l6', focus: chan(B - 1.6, 3.0, { yaw: 7, pitch: 3 }), do: [noi('ti', [B - 1.5, 2.2], 'holdShow'), ...sau(1500, noi('ti', [B - 1.4, 2.2])), im('com', 'ti'), im('lichnho', 'ti')] },
      ] },
    // ═════ trang 3 · mưa đá từ vũ trụ
    { zone: 'c', light: 'tim', title: 'Mưa đá từ vũ trụ', travelMs: 5000,
      camera: khung(C + 0.15, 1.52, -1.8, 7.0, 2.5), close: chan(C - 1.3, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: C - 1.5, z: -0.62, yaw: 12 }, ti: { x: C - 2.28, z: -0.34, yaw: 16 }, lichnho: { x: C - 0.76, z: -0.34, yaw: -8 }, sao: { x: C - 0.5, y: 1.36, z: -0.75, yaw: -14 } },
      setup: [['call', 'lua', 0], ['call', 'khoi', 0], ...bongDat(...BC, CO), ['hide', 'cau'], ['size', 'cau/qua', 1, 0]],
      cham: [{ goc: 't3.c1', at: 'sao', d: [0, 0.3, 0], tu: 1, den: 5 }, { goc: 't3.c2', at: 'ho1', d: [0, 0.2, 0], tu: 3 }, { goc: 't3.c3', at: 'sao', d: [0, 0.3, 0], tu: 6 }],
      beats: [
        { goc: 't3.l1', do: [im('com', [C, 1.4], 'pointAt'), im('ti', [C - 1, 1.6], 'gasp'), im('sao', [C, 1.6]), im('lichnho', [C, 1.8]), ...bay('tb1', [C + 6, 7.6, -14], [C - 3.5, 2.4, -14], 1500, 500), ...bay('tb2', [C + 8, 6.8, -12], [C + 1.2, 1.8, -12], 1300, 1200), ...bay('tb3', [C + 4.2, 6.6, -9], hoAt('ho3'), 1100, 2000, 'ho3')] },
        { goc: 't3.l2', focus: chan(C - 0.95, 3.9, { yaw: -3, pitch: 1 }), do: [['show', 'ho3'], noi('sao', [C - 0.4, 2.2], 'cheer'), ...sau(2200, noi('sao', [C - 0.6, 2.2], 'clap')), im('com', 'sao'), im('lichnho', [C - 0.8, 2.2]), ...bay('tb4', [C + 3, 6, -14], [C - 5, 2.2, -14], 1700, 700), ...bay('tb5', [C + 5, 6.2, -13], [C - 2, 2.0, -13], 1600, 2300)] },
        { goc: 't3.l3', focus: chan(C + 0.1, 4.2, { yaw: -3, pitch: 5, zt: -0.9 }), do: [noi('lichnho', [C + 0.7, 0.8], 'pointAt'), ...sau(2100, noi('lichnho', [C - 0.6, 2.2])), im('com', [C + 0.5, 0.6]), im('ti', [C + 0.4, 1]), ...bay('tb1', [C + 3.4, 5.6, -4], hoAt('ho1'), 1000, 500, 'ho1')] },
        { goc: 't3.l4', focus: chan(C + 0.15, 6.3, { yaw: 2, pitch: 1, zt: -1.6 }), do: [['show', 'ho1'], noi('lichnho', [C - 0.4, 2.2], 'holdShow'), im('com', [C - 0.4, 1.6]), im('ti', [C - 1.4, 1.8]), ...bay('tb2', [C + 5, 5.8, -3], hoAt('ho2'), 950, 300, 'ho2'), ...bay('tb3', [C + 7, 7, -13], [C + 1, 1.9, -13], 1200, 700), ...bay('tb4', [C + 3, 7, -14], [C - 4, 2.3, -14], 1400, 1200), ...bay('tb5', [C + 8.5, 6.5, -12], [C + 3.2, 1.6, -12], 1100, 1700), ...bay('tb6', [C + 1, 7, -13], [C - 6, 2.4, -13], 1400, 2100)] },
        { goc: 't3.l5', focus: chan(C - 1.0, 3.6, { yaw: 2 }), do: [...hoDat(), noi('com', [C - 0.8, 2.2], 'gasp'), ...sau(2000, noi('com', 'lichnho')), im('lichnho', 'com'), ['call', 'nay', 'da1', [C + 1.2, 3.6, -1.6], [C + 0.08, 1.66, -0.30], [C + 1.7, 0.08, -0.9], 900, 700]] },
        { goc: 't3.l6', focus: chan(C - 1.05, 2.9, { yaw: -3 }), do: [noi('lichnho', [C - 0.9, 2.2], 'wave'), ...sau(1900, noi('lichnho', [C - 0.9, 2.2])), im('com', 'lichnho'), im('ti', 'lichnho'), ['glow', 'bong', 0.4, 700, 0, '#9fe6ff'], ...sau(1500, ['glow', 'bong', 0, 900, 0.4, '#9fe6ff'])] },
        { goc: 't3.l7', focus: chan(C - 1.6, 3.2, { yaw: 6, pitch: 1 }), do: [noi('ti', [C - 1.6, 2.2], 'cheer'), ...sau(1500, noi('ti', [C - 1.6, 2.2])), im('com', 'ti'), ...bay('tb1', [C + 2, 6, -14], [C - 6, 2.6, -14], 1800, 600), ...bay('tb2', [C + 3, 6.6, -13], [C - 5, 2.8, -13], 1800, 2300)] },
        { goc: 't3.l8', focus: chan(C + 0.45, 4.6, { pitch: 5, zt: -0.8 }), do: [['show', 'cau'], ['put', 'cau', [C + 1.35, 0, -0.75], [0, 0, 0], 0, 0], ['size', 'cau', 1, 600, 0.05], ['size', 'cau/qua', 0.8, 0], ['fx', { at: 'cau', d: [0, 0.4, 0.2] }], im('lichnho', [C + 1.0, 0.6], 'pointAt'), im('com', [C + 0.8, 0.6]), im('ti', [C + 0.6, 0.8]), im('sao', [C + 0.6, 1.2])],
          interactive: { type: 'hung', hint: '🌍 Đẩy Trái Đất nhỏ ra hứng đá rơi', ro: 'cau', tai: [C + 1.35, 0, -0.75], x: [C + 0.62, C + 2.5], mieng: 0.5, rong: 0.36, ban: 0.08, focus: khung(C + 0.95, 0.94, -0.9, 4.1, 5),
            o: [[-0.08, 0.44, 0.10], [0.09, 0.46, 0.08], [0, 0.36, 0.12], [-0.06, 0.38, 0.06], [0.04, 0.42, 0.04]],
            roi: [[1.1, 2.2], [2.1, 2.2], [1.5, 2.3], [2.4, 2.2], [0.9, 2.3]].map(([x, y], i) => ({ prop: `da${i + 1}`, tu: [C + x, y, -0.75] })),
            each: [['emit', 'sparks', { at: 'cau', d: [0, 0.6, 0.1] }, { n: 14, co: 2 }]], onHung: (n, api) => api.run(['size', 'cau/qua', 0.8 + 0.12 * n, 380, 0.8 + 0.12 * (n - 1)]),
            onDone: [...[1, 2, 3, 4, 5].map((k) => ['hide', `da${k}`]), ['size', 'cau/qua', 1.4, 300, 1.4], ['fx', { at: 'cau', d: [0, 0.5, 0.3] }], im('com', [C - 0.4, 2.2], 'cheer'), im('ti', [C - 1.2, 2.2], 'clap'), im('sao', [C, 2], 'cheer')] } },
      ] },
    // ═════ trang 4 · về lại chỗ máy đậu
    { zone: 'a', light: 'sau', title: 'Chưa có gì cả', travelMs: 6400,
      camera: khung(A - 0.3, 1.32, -1.5, 6.2, 3), close: chan(A - 0.35, 3.6),
      leave: bongThu(CO),
      startActors: { com: { x: A + 0.25, z: -0.60, yaw: -4 }, ti: { x: A - 1.22, z: -0.36, yaw: 14 }, lichnho: { x: A - 0.48, z: -0.62, yaw: 4 }, sao: { x: A + 0.95, y: 1.30, z: -0.55, yaw: -18 } },
      setup: [...hoDat(), ['hide', 'cau'], ...bongDat(A - 0.2, -0.45, CO), ['show', 'mtg'], ['size', 'mtg', 1, 0], ['put', 'mtg', [A - 2.85, 0, -2.05], [0, 16, 0], 0, 0], ['call', 'bot', 1], ...catVo(), ['hide', 'bando'], ['hide', 'tem'], ['emit', 'sparks', [A + 2.2, 0.0, -3.3], { loop: true, rate: 5, area: [1.8, 0.02, 0.9], co: 2.2 }]],
      cham: [{ goc: 't4.c1', at: 'mtg', d: [0, 0.75, 0.4], tu: 4, den: 6 }, { goc: 't4.c2', at: 'bot2', d: [0, 0.3, 0], tu: 1, den: 5 }, { goc: 't4.c3', at: 'sao', d: [0, 0.3, 0], tu: 3 }],
      beats: [
        { goc: 't4.l1', do: [noi('lichnho', [A - 0.2, 2.2], 'holdShow'), im('com', [A + 1.4, 1.2]), im('ti', [A - 1.9, 1.4]), ...sau(1900, im('com', [A - 0.8, 1.8]), im('ti', [A - 0.3, 1.8]))] },
        { goc: 't4.l2', focus: chan(A + 0.35, 3.6, { yaw: -4 }), do: [noi('com', [A + 0.6, 2.2], 'wave'), ...sau(1500, noi('com', [A + 1.6, 0.8], 'pointAt')), im('lichnho', 'com')] },
        { goc: 't4.l3', focus: chan(A - 0.35, 3.1, { yaw: 2 }), do: [noi('lichnho', [A - 0.3, 2.2]), ...sau(1900, noi('lichnho', [A - 0.2, 2.2], 'holdShow')), im('com', 'lichnho'), im('ti', 'lichnho')] },
        { goc: 't4.l4', focus: chan(A + 0.5, 3.2, { yaw: -4, pitch: 2 }), do: [noi('sao', [A + 0.6, 2.2]), ['fly', 'sao', [A + 0.92, 1.16, -0.45], [A + 0.6, 2.2], 0.6], im('com', 'sao'), im('lichnho', 'sao')] },
        { goc: 't4.l5', focus: chan(A - 0.05, 3.4), do: [['fly', 'sao', [A + 0.95, 1.30, -0.55], [A, 2], 0.8], noi('lichnho', [A + 0.3, 2.2], 'wave'), ...sau(1900, noi('lichnho', [A + 0.1, 2.2])), ...sau(1500, im('sao', [A + 0.4, 2.2], 'cheer')), im('com', 'lichnho'), ...maySang()] },
        { goc: 't4.l6', focus: khung(A - 1.18, 0.74, -0.3, 2.0, 12, 4), do: [...ghiVo([A - 1.1, 2.2], 0), im('com', 'ti'), im('lichnho', 'ti')] },
        { goc: 't4.l7', focus: khung(A - 0.35, 0.98, -0.9, 4.0, 5, 5), do: [...catVo(), noi('com', [A - 0.1, 2.2], 'cheer'), im('ti', [A - 0.8, 2.2], 'cheer'), im('lichnho', [A - 0.3, 2.2], 'wave'), im('sao', [A + 0.5, 2.2], 'cheer'), ...maySang(), ['turn', 'mtg/kim', [0, 0, 760], 1800, [0, 0, 0]]] },
        { text: 'Mấy câu hỏi nhỏ nào!', do: [im('com', [A, 2.2], 'clap'), im('ti', [A - 0.8, 2.2]), im('lichnho', [A - 0.3, 2.2])], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: chan(A + 0.32, 4.0, { pitch: 3, zt: -0.3 }), do: [['walk', 'com', [A + 0.05, -0.6], [A + 0.4, 2.2], 1.2], ...banDo(3, [A + 1.12, 0.36, 0.42], { k: 0.95, yaw: -6 }), ...sau(900, im('com', [A + 0.6, 1.8], 'cheer')), im('ti', [A - 0.4, 2.2], 'clap'), im('lichnho', [A + 0.2, 2.2]), ['fly', 'sao', [A + 0.0, 1.42, -0.75], [A + 0.4, 2.2], 1.2]] },
      ] },
  ],
};
