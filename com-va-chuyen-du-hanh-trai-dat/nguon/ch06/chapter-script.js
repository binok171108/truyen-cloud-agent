// Chương 6 · Sự sống đầu tiên. Cả chương dưới đáy biển nông.  a: bãi hòn đá tròn ngập nắng, máy đáp xuống cát (x -12) · b: màn tròn lớn giữa hai trụ đá, rừng ống khói đáy biển (x 0) · c: vách đá nhiều lớp như bánh kem (x 12)
// Bé làm: kéo thanh cho kính rõ dần, chấm mờ thành đàn vi khuẩn · kéo hạt chất bổ cho bạn vi khuẩn ăn, bạn ấy dài ra · chạm cho một thành hai, bốn, tám · rọi đèn tìm ba dấu vết trong lớp đá.
import { doChung, bongDat, bongThu, congMo, congDong, kimQuay, ghiVo, catVo, banDo, khungChan } from '../shared/traidat.js?v=3';
const A = -12, B = 0, C = 12;
const khung = (x, y, z, dist, pitch = 5, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 41, up: up ?? 0.06 });
const chan = (x, d, o = {}) => khungChan(x, d, { za: -0.18, zt: -0.6, ...o });   // chừa chân cả người đứng gần nhất
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face];
const sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
const CO = [1.72, 1.30, 1.12], BA = [A + 0.75, -0.42], BB = [B - 1.30, -0.45], BC = [C - 1.75, -0.45], MAY = [A - 2.55, 0, -1.95];
// ── màn tròn và đàn vi khuẩn: S = tâm màn
const S = [B + 1.69, 1.62, -2.30], KINH = [B - 0.60, 0.326, -0.42], TIA0 = [B - 0.56, 0.57, -0.42];
const LOAI = ['a', 'b', 'c', 'd', 'b', 'a', 'd', 'c', 'a', 'b'], VK = LOAI.map((_, i) => `v${i + 1}`), CD = [1, 2, 3, 4, 5, 6, 7, 8].map((i) => `cd${i}`), CHAT = [[-0.62, -0.62], [-0.22, -0.82], [0.24, -0.82], [0.64, -0.62]];
const vk = (k, ms = 0, tu) => VK.map((v) => ['size', v, k, ms, ...(tu === undefined ? [] : [tu])]), vkHien = (k) => [...VK.map((v) => ['show', v]), ...vk(k)];
// chỗ bơi của mười bạn (so với tâm màn), góc nghiêng: 1 = tản khắp màn, 2 = nép quanh vành
const CHO = { 1: [[-0.66, 0.50], [0.02, 0.66], [0.66, 0.46], [-0.82, -0.04], [-0.24, 0.16], [0.40, 0.06], [0.86, -0.12], [-0.50, -0.50], [0.08, -0.42], [0.58, -0.62]], 2: [90, 54, 18, -18, -54, -90, 234, 198, 162, 126].map((g) => [1.02 * Math.cos(g * Math.PI / 180), 1.02 * Math.sin(g * Math.PI / 180)]) };
// chỗ của các bạn đang chia đôi, theo số bạn
const CH = { 1: { k: 1.55, p: [[0, 0.06]] }, 2: { k: 1.30, p: [[-0.44, 0.10], [0.44, 0.02]] }, 4: { k: 1.0, p: [[-0.44, 0.42], [0.44, 0.36], [-0.40, -0.34], [0.46, -0.40]] }, 8: { k: 0.74, p: [[-0.38, 0.45], [0.38, 0.42], [-0.74, 0.08], [0.76, 0.05], [0.02, 0.12], [-0.40, -0.26], [0.42, -0.28], [0.02, -0.60]] } };
const MV = { a: '#ff7c6c', b: '#4cd0d0', c: '#ffc040', d: '#a080f0' }, sang = () => [...VK.map((v, i) => ['glow', v, 0.20, 0, 0, MV[LOAI[i]]]), ...CD.map((c) => ['glow', c, 0.30, 0, 0, '#ffa060'])];   // vi khuẩn sáng nhẹ trên màn
const hatDat = () => CHAT.flatMap(([x, y], i) => [['put', `h${i + 1}`, [S[0] + x, S[1] + y, S[2] + 0.20], [0, 0, i * 40], 0, 0], ['size', `h${i + 1}`, 1, 0], ['show', `h${i + 1}`]]), hatAn = () => CHAT.map((_, i) => ['hide', `h${i + 1}`]);
const boi = (on, cho, n, dai = 1) => [['call', 'boi', on, cho], ['call', 'chia', n || 0, 1], ['call', 'dai', dai, 0]];
const botAt = (...L) => [['stop', 'bubbles'], ...L.map(([p, rate, co, area]) => ['emit', 'bubbles', p, { loop: true, rate, co, area: area || [0.07, 0.03, 0.05] }])];
const botA = () => botAt(['suoi_a', 7, 2.4], [[A - 4.9, 0.6, -2.6], 4, 2.2, [0.5, 0.2, 0.3]], [[A + 4.4, 0.6, -2.5], 4, 2.2, [0.6, 0.2, 0.3]], [[A + 1, 1.8, -4.5], 6, 2.6, [4, 1.4, 1]]);
const botB = () => botAt(['khoi1', 9, 3], ['khoi2', 9, 3], ['khoi3', 9, 3.4], ['khoi4', 9, 3.4], [[B + 0.5, 1.4, -3.6], 5, 2.4, [4.5, 1.2, 0.5]]);
const botC = () => botAt(['suoi_c', 7, 2.4], [[C - 4.5, 2.4, -3.2], 5, 2.6, [1.6, 1.2, 0.4]], [[C + 3, 3.6, -3.6], 6, 2.8, [3.4, 0.8, 0.5]]);
const vetHien = () => ['vet1', 'vet2', 'vet3'].flatMap((v) => [['show', v], ['size', v, 1, 0], ['glow', v, 0.28, 0, 0, '#ffc870']]);
const vetMoc = (v) => [['show', v], ['size', v, 1, 700, 0.1], ['glow', v, 0.28, 900, 1, '#ffc870'], ['fx', { at: v, d: [0, 0, 0.15] }], ['emit', 'sparkle', { at: v, d: [0, 0, 0.1] }, { n: 10, area: [0.35, 0.2, 0.05] }]];

const co = (e, x, y, z) => { const s = e?.__rest?.s; if (s) e.setLocalScale(s.x * x, s.y * y, s.z * z); };   // nhân với cỡ gốc của nút (file GLB đã nén ghi cỡ vào nút)
const calls = {
  // lưới nắng trên cát: hai lớp trôi ngược nhau, co giãn nhẹ
  nang(ctx) {
    const { world } = ctx, st = world.__nang ||= {}; if (st.chay) return; st.chay = true; const L = ['la', 'lb', 'lc'].flatMap((k, z) => [1, 2].map((i) => [world.props[k + i], [A, B, C][z], i]));
    pc.Application.getApplication().on('update', () => { const t = performance.now() / 1000; for (const [e, x, i] of L) { if (!e?.enabled) continue; const s = i === 1 ? 1 : -1; e.setPosition(x + s * 0.16 * Math.sin(t * 0.55 + i), 0.030 + 0.008 * i, -1.45 + s * 0.13 * Math.cos(t * 0.47)); const k = 1.34 + 0.05 * Math.sin(t * 0.8 + i * 1.9); e.setLocalScale(k, 1, k * (1 + 0.05 * Math.sin(t * 1.1 + i))); } });
  },
  // đàn vi khuẩn bơi trong màn; `cho` là kiểu chỗ bơi
  boi(ctx, on = 1, cho) {
    const { world, now } = ctx, st = world.__boi ||= { v: {}, c: {}, n: 0, dai: 1, daiT: 1, lon: {} }; st.on = on; if (cho) st.cho = cho; if (!on) for (const k of [...VK, ...CD]) world.props[k].enabled = false; if (cho && (now || !on)) st.v = {};
    if (st.chay) return; st.chay = true; const N = (k, n) => world.P.node(`${k}/${n}`);
    pc.Application.getApplication().on('update', (dt) => {
      if (!st.on) return; const t = performance.now() / 1000, e = 1 - Math.exp(-Math.min(dt, 0.1) * 2.6);
      VK.forEach((k, i) => { const h = world.props[k]; if (!h.enabled) return; const q = CHO[st.cho || 1][i], lac = st.cho === 2 ? 0.05 : 0.13, c = (st.v[k] ||= [...q]); c[0] += (q[0] - c[0]) * e; c[1] += (q[1] - c[1]) * e; const w = 0.7 + 0.13 * (i % 4); h.setPosition(S[0] + c[0] + lac * Math.sin(t * w + i * 1.7), S[1] + c[1] + lac * 0.8 * Math.sin(t * w * 1.3 + i * 2.3), S[2] + 0.13 + 0.012 * (i % 3)); h.setLocalEulerAngles(0, 0, 20 * Math.sin(t * w * 0.9 + i) + (i % 3 - 1) * 16); N(k, 'duoi')?.setLocalEulerAngles(0, 0, 20 * Math.sin(t * 6.5 + i * 2)); co(N(k, 'than'), 1 + 0.05 * Math.sin(t * 3.1 + i), 1 - 0.05 * Math.sin(t * 3.1 + i), 1); });
      st.dai += (st.daiT - st.dai) * e * 1.3;
      CD.forEach((k, i) => { const h = world.props[k], c = st.c[k]; if (!c || !h.enabled) return; c.x += (c.tx - c.x) * e; c.y += (c.ty - c.y) * e; c.k += (c.tk - c.k) * e; if (c.tk < 0.02 && c.k < 0.06) { h.enabled = false; return; } const d = i === 0 && st.n === 1 ? st.dai : 1 + 0.35 * Math.min(1, Math.hypot(c.tx - c.x, c.ty - c.y) * 2.2); h.setPosition(S[0] + c.x + 0.025 * Math.sin(t * 1.1 + i), S[1] + c.y + 0.03 * Math.sin(t * 1.5 + i * 2), S[2] + 0.17 + 0.01 * (i % 3)); h.setLocalEulerAngles(0, 0, 7 * Math.sin(t * 1.3 + i * 1.3)); h.setLocalScale(c.k, c.k, Math.min(1, c.k)); const nhai = st.an && t - st.an < 0.5 ? 0.14 * Math.sin((t - st.an) * 12.5) : 0; co(N(k, 'than'), d, 1 + nhai + 0.03 * Math.sin(t * 2.7 + i), 1 + nhai); const m = N(k, 'mat'), u = N(k, 'duoi'); if (m?.__rest) m.setLocalPosition(m.__rest.p.x + (d - 1) * 0.17, m.__rest.p.y, m.__rest.p.z); if (u?.__rest) { u.setLocalPosition(u.__rest.p.x * d, u.__rest.p.y, u.__rest.p.z); u.setLocalEulerAngles(0, 0, 18 * Math.sin(t * 6 + i)); } });
      const tb = world.props.tebao; if (tb.enabled) { tb.setLocalEulerAngles(0, 6 * Math.sin(t * 0.7), 4 * Math.sin(t * 0.9)); N('tebao', 'duoi')?.setLocalEulerAngles(0, 0, 14 * Math.sin(t * 5)); N('tebao', 'trong')?.setLocalEulerAngles(0, 0, 5 * Math.sin(t * 1.6)); }
    });
  },
  // một bạn thành `n` bạn: bạn mới tách ra từ thân bạn cũ. ngay = đặt sẵn. n = -2: hai bạn lại gần, các bạn khác bơi khuất
  chia(ctx, n, ngay) {
    const { world, now, run } = ctx, st = world.__boi, snap = now || ngay, hai = n === -2, m = hai ? 2 : n, cu = st.n || 0; st.n = m;
    CD.forEach((k, i) => { const h = world.props[k], g = m ? CH[m] : null, c = st.c[k]; if (i < m) { const goc = m > 1 ? (i >= m / 2 ? st.c[CD[i - m / 2]] : st.c[k]) : null, [x, y] = g.p[i], f = snap || !h.enabled ? (snap || !goc ? { x, y, k: g.k } : { x: goc.x + 0.10, y: goc.y, k: goc.k }) : c; st.c[k] = { x: f.x, y: f.y, k: f.k, tx: x, ty: y, tk: g.k * (hai ? 1.12 : 1) }; h.enabled = true; } else if (snap || !h.enabled || !c) h.enabled = false; else { const r = Math.hypot(c.x, c.y) || 1; c.tx = c.x / r * 1.1; c.ty = c.y / r * 1.1; c.tk = 0; } });
    if (!snap && m > cu) for (let i = 0; i < m / 2; i++) { const c = st.c[CD[i]]; run(['emit', 'sparkle', [S[0] + c.x, S[1] + c.y, S[2] + 0.35], { n: 8, area: [0.25, 0.15, 0.05] }]); }
  },
  dai(ctx, k, an = 1) { const st = ctx.world.__boi; st.daiT = k; if (ctx.now || !an) st.dai = k; else st.an = performance.now() / 1000; },
};
const kinhDat = () => ['gia', 'kinh'].flatMap((k) => [['show', k], ['size', k, 1, 0]]), kinhCat = () => ['gia', 'kinh'].flatMap((k) => [['size', k, 0.03, 160, 1], ['delay', 180, ['hide', k]]]);   // Lịch Nhỏ gấp kính cất đi trước khi chạy
const maMo = (v = 0.7) => [['show', 'man/glassyMo'], ['fade', 'man/glassyMo', v, 0, v]];

export const CHAPTER_SCRIPT = {
  n: 6, id: 'traidat-ch06', v: 1, icon: '🔬',
  cast: [], calls, dress: [],
  moods: { bien: { rays: 0.8 }, bienchieu: { tint: [1.0, 0.965, 0.965], k: 1.16, exposure: 1.03, rays: 0.7 }, biensau: { rays: 0.6, tint: [0.80, 0.90, 1.0], k: 1.08, ambient: [0.17, 0.22, 0.33] } },
  props: {
    ...doChung({ mtg: MAY, zone: 'a', yaw: 18 }),
    ...Object.fromEntries(['la', 'lb', 'lc'].flatMap((k, z) => [1, 2].map((i) => [k + i, { model: 'luoi', zone: 'abc'[z], at: [[A, B, C][z], 0.03 + 0.008 * i, -1.45], rot: [0, i === 2 ? 180 : 0, 0], thoang: true }]))),
    kinhnho: { model: 'kinh', zone: 'a', at: [A, 0, 0], scale: 0.62, hidden: true, hold: { socket: 'FRONT', offset: [0, -0.02, 0.17], euler: [0, -20, 0] } },
    gia: { zone: 'b', at: [KINH[0], 0, KINH[2]] }, kinh: { zone: 'b', at: KINH }, tia: { zone: 'b', at: TIA0, hidden: true, thoang: true },
    man: { zone: 'b', at: [S[0], 0, S[2]] }, tebao: { zone: 'b', at: [S[0], S[1] + 0.02, S[2] + 0.30], hidden: true },
    ...Object.fromEntries(LOAI.map((m, i) => [`v${i + 1}`, { model: `vk${m}`, zone: 'b', at: [S[0] + CHO[1][i][0], S[1] + CHO[1][i][1], S[2] + 0.13], hidden: true }])),
    ...Object.fromEntries(CD.map((k) => [k, { model: 'cd', zone: 'b', at: [S[0], S[1], S[2] + 0.17], hidden: true }])),
    ...Object.fromEntries(CHAT.map(([x, y], i) => [`h${i + 1}`, { model: 'chat', zone: 'b', at: [S[0] + x, S[1] + y, S[2] + 0.20], scale: 1.35, hidden: true }])),
    vet1: { zone: 'c', at: [C + 0.95, 1.442, -2.317], hidden: true }, vet2: { zone: 'c', at: [C + 2.45, 0.613, -2.324], hidden: true }, vet3: { zone: 'c', at: [C + 3.95, 1.322, -2.479], hidden: true },
    tem: { zone: 'c', at: [C, 1.4, 0], hidden: true },
  },
  scenes: [
    // ═════ trang 1 · bãi đá tròn
    { zone: 'a', light: 'bien', title: 'Cách đây khoảng 3,5 tỉ năm',
      camera: chan(A - 0.15, 6.3, { zt: -1.5, pitch: 3 }), close: chan(A + 0.75, 3.6),
      startActors: { com: { x: A + 0.72, z: -0.62, yaw: 2 }, ti: { x: A + 1.45, z: -0.30, yaw: -14 }, lichnho: { x: A - 0.02, z: -0.28, yaw: 14 }, sao: { x: A + 1.12, y: 1.34, z: -0.7, yaw: -12 } },
      setup: [['call', 'nang'], ['call', 'boi', 0], ...bongDat(...BA, CO), ['hide', 'cong'], ...botA()],
      cham: [{ goc: 't1.c1', at: 'lichnho', d: [0, 0.42, 0], tu: 2, den: 5 }, { goc: 't1.c2', at: [A + 3.35, 0.75, -1.9], tu: 1 }, { goc: 't1.c3', at: 'sao', d: [0, 0.3, 0], tu: 1, den: 4 }],
      beats: [
        { goc: 't1.l1', do: [...bongDat(...BA, [2.3, 1.72, 2.2]), ['hide', 'mtg'], ...congMo(A + 0.75, -1.55, 0, 800), ...[['ti', 1.15, -1.2], ['com', 0.72, -1.3], ['lichnho', 0.25, -1.2]].map(([id, x, z]) => ['enter', id, [A + x, z], [A + x, 2]]), ['enter', 'sao', [A + 0.8, -1.2], [A, 2]],
          ['put', 'mtg', [A - 1.9, 4.3, -2.9], [0, 18, -9], 0, 0], ['delay', 250, ['show', 'mtg']], ['delay', 270, ['put', 'mtg', MAY, [0, 18, 0], 2700, 0]], ...[500, 1000, 1500, 2000, 2500].map((t, i) => ['delay', t, ['emit', 'bubbles', [A - 2.1 - i * 0.1, 3.9 - i * 0.75, -2.3 + i * 0.1], { n: 14, area: [0.9, 0.2, 0.5], co: 2.8 }]]),
          ['delay', 2900, ['emit', 'dust', [MAY[0], 0.05, -1.2], { n: 22, area: [1.1, 0.03, 0.3], co: 2.2 }]], ['delay', 2900, ['emit', 'sand', [MAY[0], 0.05, -1.1], { n: 24, area: [1.0, 0.03, 0.2], co: 1.6 }]],
          ...sau(1300, ['walk', 'lichnho', [A - 0.02, -0.28], [A, 2], 1.5]), ...sau(1700, ['walk', 'com', [A + 0.72, -0.62], [A + 0.2, 2], 1.2]), ...sau(1500, ['walk', 'ti', [A + 1.45, -0.30], [A + 0.4, 2], 1.4]), ...sau(1400, ['fly', 'sao', [A + 1.12, 1.34, -0.7], [A, 2], 1.3]), ...sau(3600, ...congDong(600)), ...sau(4300, ['size', 'bong', CO, 800, [2.3, 1.72, 2.2]])] },
        { goc: 't1.l2', focus: chan(A - 1.2, 3.7, { zt: -1.1, pitch: 3, yaw: 6 }), do: [['hide', 'cong'], ...bongDat(...BA, CO), ['show', 'mtg'], ['put', 'mtg', MAY, [0, 18, 0], 0, 0], ...kimQuay(4, 2400), noi('lichnho', [A - 1.6, 0.9], 'pointAt'), ...sau(2300, noi('lichnho', [A - 0.6, 2.2])), im('com', [A - 2.2, -0.4]), im('ti', [A - 2.2, 0.2])] },
        { goc: 't1.l3', focus: chan(A + 0.55, 3.0, { yaw: -3 }), do: [noi('com', [A + 0.5, 2.2], 'wave'), ...sau(1500, noi('com', [A - 0.02, 1.0])), im('lichnho', [A + 0.72, 1.0]), im('ti', [A + 2.6, 0.9]), ['fly', 'sao', [A + 1.1, 1.30, -0.7], [A + 2, 1.6], 1]] },
        { goc: 't1.l4', focus: chan(A + 0.75, 4.9, { yaw: -5, pitch: 1, zt: -1.3 }), do: [noi('lichnho', [A - 0.1, 2.2], 'holdShow'), ...sau(1800, noi('lichnho', [A + 1.2, 1.5], 'pointAt')), ...sau(3600, noi('lichnho', [A + 0.3, 2.2])), ['walk', 'com', [A + 0.78, -0.50], [A + 2.2, 0.6], 0.8], im('ti', [A + 2.6, 0.9], 'waterHigh')] },
        { goc: 't1.l5', focus: chan(A + 0.9, 3.1, { yaw: 3, pitch: 2 }), do: [im('ti', [A + 1.1, 1.0]), ['fly', 'sao', [A + 1.10, 1.22, -0.5], [A + 0.6, 2.2], 0.8], noi('sao', [A + 0.6, 2.2]), im('com', [A + 1.1, 1.0]), im('lichnho', [A + 1.1, 1.0])] },
        { goc: 't1.l6', focus: chan(A + 0.3, 3.0, { yaw: 5 }), do: [noi('lichnho', [A + 0.2, 2.2], 'holdShow'), im('com', [A - 0.02, 1.0]), im('ti', [A - 0.02, 1.0]), ['emit', 'motes', [A + 0.2, 0.9, 0.05], { ms: 2600, rate: 14, area: [0.5, 0.3, 0.1], co: 1.4 }]] },
        { goc: 't1.l7', focus: chan(A + 0.25, 2.7, { yaw: 2, pitch: 3 }), do: [noi('lichnho', [A + 0.1, 2.2], 'wave'), ...sau(1500, noi('lichnho', [A + 0.72, 1.0])), im('com', [A - 0.02, 1.0], 'gasp'), ['emit', 'motes', [A + 0.3, 0.95, 0.05], { ms: 2600, rate: 14, area: [0.5, 0.3, 0.1], co: 1.2 }]] },
        { goc: 't1.l8', focus: chan(A + 1.1, 3.0, { yaw: -4 }), do: [noi('ti', [A + 1.1, 2.2], 'gasp'), ...sau(1500, noi('ti', [A + 0.6, 1.6])), im('com', [A + 1.45, 1.0]), im('lichnho', [A + 1.45, 1.0])] },
        { goc: 't1.l9', focus: chan(A + 0.35, 2.9, { yaw: 3 }), do: [['hold', 'lichnho', 'kinhnho'], noi('lichnho', [A + 0.1, 2.2], 'holdShow'), ['fx', [A + 0.0, 0.75, 0.05]], im('com', [A - 0.02, 1.0], 'clap'), im('ti', [A - 0.02, 1.0], 'cheer'), ['fly', 'sao', [A + 0.72, 1.36, -0.75], [A, 2], 0.8]] },
      ] },
    // ═════ trang 2 · màn tròn giữa hai trụ đá
    { zone: 'b', light: 'bien', title: 'Nhìn qua kính hiển vi', travelMs: 5200,
      camera: chan(B + 0.35, 6.3, { zt: -1.6, pitch: 3 }), close: chan(B - 1.1, 3.6),
      leave: [...bongThu(CO), ['drop', 'lichnho'], ['hide', 'kinhnho']],
      startActors: { com: { x: B - 1.78, z: -0.66, yaw: 24 }, ti: { x: B - 1.12, z: -0.36, yaw: 80 }, lichnho: { x: B - 0.06, z: -0.26, yaw: 10 }, sao: { x: B - 1.42, y: 1.42, z: -0.9, yaw: 20 } },
      setup: [['hide', 'kinhnho'], ...kinhDat(), ['hide', 'cong'], ...bongDat(...BB, CO), ...vkHien(0.3), ...sang(), ...boi(1, 1, 0), ['hide', 'tebao'], ...hatAn(), ['show', 'tia'], ['glow', 'tia', 0.5, 0, 0, '#ffe890'], ['glow', 'man/ngoc', 0.5, 0, 0, '#9ff0ff'], ...maMo(), ...botB()],
      cham: [{ goc: 't2.c1', at: [S[0] + 1.25, S[1] + 0.95, S[2] + 0.15], tu: 2 }, { goc: 't2.c2', at: 'ti', d: [0, 0.42, 0], tu: 3 }, { goc: 't2.c3', at: [S[0] - 1.32, S[1] + 0.72, S[2] + 0.15], tu: 2, den: 6 }],
      beats: [
        { goc: 't2.l1', do: [im('ti', [KINH[0], KINH[2]], 'inspectGlasses'), im('lichnho', [B + 1.2, -1.2], 'pointAt'), im('com', [B + 0.9, 0.2]), im('sao', [B + 1.3, 0.1])],
          interactive: { type: 'slider', hint: '🔬 Kéo cho kính hiện rõ dần', from: '🌫️', to: '🔬', goal: 0.95, focus: chan(B + 0.70, 5.5, { zt: -1.6, pitch: 0.5 }), drive: [['fade', 'man/glassyMo', 0.02, 0.7], ['turn', 'man/num', [0, 0, -300], [0, 0, 0]], ...VK.map((v) => ['size', v, 0.66, 0.3])],
            steps: [{ at: 0.5, do: [['emit', 'sparkle', [S[0], S[1], S[2] + 0.4], { n: 10, area: [0.8, 0.7, 0.05] }]] }], onDone: [['hide', 'man/glassyMo'], ...vk(0.66), ['fx', [S[0], S[1] + 0.9, S[2] + 0.4]], im('com', [B + 0.2, 1.6], 'cheer'), im('lichnho', [B + 0.2, 2], 'cheer'), im('sao', [B, 2], 'cheer')] } },
        { goc: 't2.l2', focus: chan(B + 0.25, 4.5, { zt: -1.1, pitch: 2, yaw: -4 }), do: [['hide', 'man/glassyMo'], ...vk(0.66), noi('ti', [B + 0.2, 1.4], 'gasp'), ...sau(1700, noi('ti', [B + 0.9, -0.9], 'pointAt')), im('com', [B + 1.3, 0.2]), im('lichnho', [B - 1.12, 1.0])] },
        { goc: 't2.l3', focus: chan(B - 1.35, 3.1, { yaw: 4 }), do: [['fly', 'sao', [B - 2.35, 1.22, -0.55], [B - 1.4, 1.8], 0.9], noi('com', [B - 1.7, 2.2], 'cheer'), ...sau(1600, noi('com', [B - 1.0, 1.6], 'wave')), im('ti', [B - 1.78, 1.0])] },
        { goc: 't2.l4', focus: chan(B + 0.1, 5.0, { zt: -1.3, pitch: 1 }), do: [['fly', 'sao', [B - 0.72, 1.50, -0.8], [B + 0.2, 1.6], 0.9], noi('sao', [B + 0.1, 1.8], 'cheer'), im('com', [B + 1.3, 0.3]), im('ti', [B + 1.3, 0.3]), im('lichnho', [B + 0.5, 1.4])] },
        { goc: 't2.l5', focus: chan(B + 0.95, 4.9, { zt: -1.6, pitch: 0.5, yaw: -3 }), do: [...vk(1.25, 1400), noi('lichnho', [B + 0.3, 2.2], 'holdShow'), ...sau(2300, noi('lichnho', [B + 1.1, 0.4], 'pointAt')), im('ti', [B + 1.2, 0.5])] },
        { goc: 't2.l6', focus: chan(B - 1.3, 3.2, { yaw: -3 }), do: [...vk(1.25), ['walk', 'com', [B - 1.74, -0.42], [B - 1.2, 2.2], 0.8], noi('com', [B - 1.2, 2.2]), ...sau(1400, noi('com', [B - 0.06, 1.0])), im('lichnho', [B - 1.78, 1.0]), im('ti', [B - 1.78, 1.0]), ['fly', 'sao', [B - 1.42, 1.42, -0.9], [B - 1, 2], 0.9]] },
        { goc: 't2.l7', focus: khung(S[0] - 0.35, 1.45, -1.9, 3.9, 2, 3), do: [['call', 'boi', 1, 2], ...vk(0.55, 900), ['show', 'tebao'], ['size', 'tebao', 1.35, 1100, 0.08], ['fx', [S[0], S[1], S[2] + 0.5]], noi('lichnho', [B + 0.5, 1.8], 'holdShow'), im('com', [B + 1.3, 0.2]), im('ti', [B + 1.3, 0.2])] },
        { goc: 't2.l8', focus: khung(S[0], 1.52, -2.0, 3.0, 1, -4), do: [['show', 'tebao'], ['size', 'tebao', 1.35, 0], ...vk(0.55), noi('lichnho', [B + 1.0, 0.4], 'pointAt'), ['glow', 'tebao/trong', 0.45, 900, 0, '#ffd870'], ...sau(2200, ['glow', 'tebao/trong', 0.1, 900, 0.45, '#ffd870'])] },
        { goc: 't2.l9', focus: chan(B - 0.1, 4.6, { zt: -1.1, pitch: 2, yaw: 3 }), do: [['size', 'tebao', 0.04, 500, 1.35], ...sau(540, ['hide', 'tebao']), ['call', 'boi', 1, 1], ...vk(1.15, 900), noi('ti', [B - 0.4, 2.2], 'cheer'), ...sau(1700, noi('ti', [B + 0.1, 1.9])), im('com', [B - 1.12, 1.0]), im('lichnho', [B - 0.3, 2.2], 'clap'), im('sao', [B, 2.2], 'cheer')] },
      ] },
    // ═════ trang 3 · vi khuẩn chia đôi
    { zone: 'b', light: 'biensau', title: 'Vi khuẩn chia đôi', travelMs: 1800,
      camera: chan(B + 0.5, 5.9, { zt: -1.6, pitch: 3, yaw: -5 }), close: khung(B + 0.6, 1.36, -1.4, 4.8, 2),
      startActors: { com: { x: B - 1.14, z: -0.30, yaw: 30 }, ti: { x: B - 1.95, z: -0.34, yaw: 26 }, lichnho: { x: B - 0.06, z: -0.30, yaw: 0 }, sao: { x: B - 0.62, y: 1.44, z: -0.85, yaw: 12 } },
      setup: [['hide', 'tebao'], ...kinhDat(), ['hide', 'man/glassyMo'], ...bongDat(...BB, CO), ...vkHien(0.55), ...sang(), ...boi(1, 2, 1, 1), ...hatAn(), ['show', 'tia'], ['glow', 'tia', 0.5, 0, 0, '#ffe890'], ['glow', 'man/ngoc', 0.5, 0, 0, '#9ff0ff'], ...botB()],
      cham: [{ goc: 't3.c1', at: 'sao', d: [0, 0.3, 0], tu: 5 }, { goc: 't3.c2', at: [S[0] + 1.25, S[1] + 0.95, S[2] + 0.15], tu: 1 }, { goc: 't3.c3', at: 'com', d: [0, 0.42, 0], tu: 1, den: 6 }],
      beats: [
        { goc: 't3.l1', do: [im('com', [B + 1.3, 0.1]), im('ti', [B + 1.3, 0.1]), im('lichnho', [B + 1.3, 0.2]), im('sao', [B + 0.3, 1.6])] },
        { goc: 't3.l2', focus: chan(B + 0.72, 4.8, { zt: -1.6, pitch: 0.5, yaw: -2 }), do: [['call', 'chia', 1, 1], ['call', 'dai', 1.28, 0], noi('com', [B + 0.2, 1.2], 'pointAt'), ...sau(2000, noi('com', [B - 0.06, 1.0])), im('lichnho', [B - 1.08, 1.0])] },
        { goc: 't3.l3', focus: chan(B + 0.9, 4.7, { zt: -1.6, pitch: 0.5 }), do: [['call', 'dai', 1.28, 0], ...hatDat(), noi('lichnho', [B + 0.2, 2.2], 'holdShow'), im('com', [B + 1.3, 0.2]), im('ti', [B + 1.3, 0.2])],
          interactive: { type: 'drag', hint: '😋 Kéo chất bổ cho bạn vi khuẩn ăn', focus: khung(S[0], 1.48, -2.1, 3.3, 1), items: CHAT.map((_, i) => ({ prop: `h${i + 1}`, to: [S[0] + 0.12, S[1] + 0.04, S[2] + 0.36], rot: [0, 0, 90], size: 74, goalSize: 96, do: [['hide', `h${i + 1}`], ['call', 'dai', 1.28 + 0.15 * (i + 1)], ['emit', 'sparkle', [S[0], S[1] + 0.1, S[2] + 0.4], { n: 7, area: [0.3, 0.15, 0.03] }]] })), onDone: [...hatAn(), ['call', 'dai', 1.88], im('com', [B - 0.2, 2], 'clap'), im('ti', [B - 1, 2], 'cheer')] } },
        { goc: 't3.l4', focus: chan(B - 1.35, 3.1, { yaw: 4 }), do: [...hatAn(), ['call', 'dai', 1.88, 0], noi('ti', [B - 1.7, 2.2], 'wave'), ...sau(1400, noi('ti', [B - 0.9, 1.2])), im('com', [B - 1.95, 1.0]), im('lichnho', [B - 1.95, 1.0]), ['fly', 'sao', [B - 1.5, 1.46, -0.85], [B - 1.4, 2], 0.8]] },
        { goc: 't3.l5', focus: chan(B + 0.9, 4.7, { zt: -1.6, pitch: 0.5 }), do: [noi('lichnho', [B + 0.3, 2.2], 'holdShow'), im('com', [B + 1.3, 0.2]), im('ti', [B + 1.3, 0.2])],
          interactive: { type: 'tap', seq: true, hint: '👆 Chạm bạn vi khuẩn cho chia đôi', settleMs: 900, focus: khung(S[0], 1.60, -2.1, 3.8, 1), targets: [[1, 2], [2, 4], [3, 8]].map(([k, n]) => ({ at: `cd${k}`, size: 96, do: [['call', 'chia', n], ...(n === 4 ? [...vk(0.05, 500), ...sau(520, ...VK.map((v) => ['hide', v]))] : [])] })), onDone: [['call', 'chia', 8], ...VK.map((v) => ['hide', v]), im('com', [B, 2], 'cheer'), im('ti', [B - 1, 2], 'cheer'), im('sao', [B, 2], 'cheer')] } },
        { goc: 't3.l6', focus: chan(B + 0.72, 4.6, { zt: -1.6, pitch: 0.5, yaw: -2 }), do: [...VK.map((v) => ['hide', v]), ['call', 'chia', -2], ['fly', 'sao', [B - 0.14, 1.52, -0.75], [B + 0.3, 1.8], 1.0], noi('sao', [B + 0.3, 1.8], 'cheer'), im('com', [B + 1.3, 0.3], 'clap'), im('ti', [B + 1.3, 0.3]), im('lichnho', [B + 1.2, 0.6])] },
        { goc: 't3.l7', focus: chan(B - 0.1, 4.4, { zt: -1.1, pitch: 2, yaw: 2 }), do: [['call', 'chia', 8], noi('com', [B - 0.6, 2.2], 'cheer'), ...sau(1500, noi('com', [B - 0.2, 1.6])), im('lichnho', [B - 1.08, 1.0]), im('ti', [B - 1.08, 1.0])] },
        { goc: 't3.l8', focus: chan(B + 0.75, 5.0, { zt: -1.6, pitch: 0.5, yaw: -3 }), do: [['call', 'boi', 1, 2], ['call', 'chia', 8, 1], ...vkHien(0.05), ...vk(0.62, 1100), ['emit', 'motes', [B + 1.2, 1.6, -1.6], { ms: 4200, rate: 26, area: [2.4, 1.0, 0.5], co: 1.8 }], noi('lichnho', [B + 0.3, 2.2], 'cheer'), ...sau(1700, noi('lichnho', [B + 0.3, 2.2], 'holdShow')), im('com', [B + 0.1, 1.6], 'clap'), im('ti', [B - 0.6, 1.6], 'cheer'), im('sao', [B + 0.3, 2], 'cheer')] },
      ] },
    // ═════ trang 4 · vách đá bánh kem
    { zone: 'c', light: 'bienchieu', title: 'Dấu vết trong đá', travelMs: 5200,
      camera: chan(C + 0.15, 6.6, { zt: -1.6, pitch: 3 }), close: chan(C - 1.7, 3.6),
      leave: [...bongThu(CO), ...kinhCat(), ['hide', 'tia']],
      startActors: { com: { x: C - 1.72, z: -0.58, yaw: 4 }, ti: { x: C - 1.02, z: -0.34, yaw: -10 }, lichnho: { x: C - 2.42, z: -0.34, yaw: 14 }, sao: { x: C - 1.42, y: 1.42, z: -0.85, yaw: 6 } },
      setup: [['call', 'boi', 0], ['hide', 'tebao'], ...hatAn(), ['hide', 'tia'], ['hide', 'gia'], ['hide', 'kinh'], ...bongDat(...BC, CO), ['hide', 'vet1'], ['hide', 'vet2'], ['hide', 'vet3'], ...catVo(), ['hide', 'bando'], ['hide', 'tem'], ...botC()],
      cham: [{ goc: 't4.c1', at: [C + 0.4, 2.35, -2.3], tu: 1, den: 6 }, { goc: 't4.c2', at: 'ti', d: [0, 0.46, 0], tu: 7, den: 8 }, { goc: 't4.c3', at: 'sao', d: [0, 0.3, 0], tu: 1, den: 7 }],
      beats: [
        { goc: 't4.l1', do: [im('com', [C - 3.6, 0.6]), ...sau(1500, ['walk', 'com', [C - 1.70, -0.26], [C + 1.0, 1.0], 0.7]), ...sau(3000, im('com', [C - 1.5, 2.2])), im('ti', [C - 2.6, 1.4]), im('lichnho', [C - 1.6, 1.0]), im('sao', [C, 1.8])] },
        { goc: 't4.l2', focus: chan(C - 1.75, 3.1, { yaw: -3 }), do: [noi('com', [C - 1.5, 2.2]), ...sau(1700, noi('com', [C - 2.3, 1.0])), im('lichnho', [C - 1.6, 1.0]), im('ti', [C - 1.6, 1.0])] },
        { goc: 't4.l3', focus: chan(C - 1.75, 3.1, { yaw: 2 }), do: [noi('lichnho', [C - 2.1, 2.2], 'holdShow'), ...sau(2000, noi('lichnho', [C - 1.9, 2.0], 'wave')), im('com', [C - 2.3, 1.0], 'gasp'), im('ti', [C - 2.3, 1.0])] },
        { goc: 't4.l4', focus: chan(C - 1.6, 3.2, { yaw: -3, pitch: 2 }), do: [['fly', 'sao', [C - 1.36, 1.30, -0.75], [C - 1.4, 2.2], 0.8], noi('sao', [C - 1.4, 2.2]), im('com', [C - 1.6, 1.0]), im('lichnho', [C - 1.6, 1.0]), im('ti', [C - 1.6, 1.0])] },
        { goc: 't4.l5', focus: khung(C + 0.4, 1.35, -1.6, 5.4, 2), do: [noi('lichnho', [C + 0.3, 0.9], 'pointAt'), ...sau(2100, noi('lichnho', [C - 1.9, 2.2])), im('com', [C + 1.0, 0.4]), im('ti', [C + 1.0, 0.4]), ['fly', 'sao', [C - 1.42, 1.44, -0.85], [C + 1, 0], 0.9]],
          interactive: { type: 'denpin', hint: '🔦 Rọi đèn tìm dấu vết trong đá', toi: 0.6, focus: khung(C + 2.45, 1.16, -2.4, 4.3, 1), dich: ['vet2', 'vet1', 'vet3'].map((v) => ({ at: v, do: vetMoc(v) })), onDone: [...vetHien(), im('com', [C, 2], 'cheer'), im('ti', [C - 1.6, 2], 'cheer'), im('lichnho', [C - 1.4, 2.2], 'clap')] } },
        { goc: 't4.l6', focus: chan(C - 0.2, 4.6, { zt: -1.2, pitch: 2, yaw: -5 }), do: [...vetHien(), ['walk', 'ti', [C - 0.62, -0.36], [C + 0.2, 1.6], 0.8], ['walk', 'com', [C - 1.50, -0.50], [C + 0.2, 1.2], 0.7], ...sau(900, noi('ti', [C + 0.3, 1.6], 'holdShow')), ...sau(2600, noi('ti', [C - 0.6, 2.2], 'cheer')), im('lichnho', [C - 0.9, 1.0])] },
        { goc: 't4.l7', focus: chan(C - 1.05, 3.1, { yaw: 3 }), do: [...vetHien(), ...ghiVo([C - 0.7, 2.2], 300), im('com', [C - 0.9, 1.0]), im('lichnho', [C - 0.9, 1.0]), im('sao', [C - 0.9, 1.0])] },
        { goc: 't4.l8', focus: khung(C - 0.80, 0.76, -0.3, 2.1, 12, 2), do: [im('com', [C - 0.9, 1.0], 'clap'), im('lichnho', [C - 0.9, 1.0]), ['glow', 'vo', 0.18, 700, 0, '#fff0c0'], ...sau(1400, ['glow', 'vo', 0, 700, 0.18, '#fff0c0'])] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: chan(C - 1.35, 3.9, { pitch: 3 }), do: [...catVo(), ...vetHien(), im('com', [C - 1.4, 2.2], 'clap'), im('ti', [C - 0.8, 2.2]), im('lichnho', [C - 2.1, 2.2]), im('sao', [C - 1, 2.2])], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: chan(C - 0.6, 4.3, { pitch: 3, zt: -0.3 }), do: [...vetHien(), ...banDo(6, [C + 0.80, 0.36, 0.36], { k: 0.95, yaw: -6 }), ...sau(900, im('com', [C - 0.6, 1.8], 'cheer')), im('ti', [C - 0.3, 2.0], 'clap'), im('lichnho', [C - 1.9, 2.2], 'cheer'), ['fly', 'sao', [C - 1.42, 1.44, -0.75], [C - 0.6, 2.2], 1.2]] },
      ] },
  ],
};
