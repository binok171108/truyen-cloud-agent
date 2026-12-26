// Chương 30 · Nồi Lốc Cốc bị xỉn màu (đồng gặp ô-xy trong không khí thì có thêm lớp áo nâu; chanh và muối gỡ áo ra). Nguồn: facts/ch30.md
// Ba khu trên một lối đi: a sân gương nhà bác Gò (x -12,5) · b xưởng gò đồng (x 0) · c giá treo mặt đồng khổng lồ (x 12,5)
const A = -12.5, B = 0, C = 12.5;
// ── lớp áo nâu của Nồi: tô thẳng lên ảnh sơn của nhân vật. textures/noi-xin.webp cho biết chỗ nào là đồng và chỗ nào sáng ra trước
const MAP = typeof Image === 'undefined' ? null : new Image(); if (MAP) MAP.src = './textures/noi-xin.webp';
let SON = null, muc = 0;
const kep = (v) => Math.max(0, Math.min(1, v));
function chuanbi(world, cast) {
  const mats = ['noi', 'bong'].flatMap((id) => (cast.actors[id]?.wrap.findComponents('render') || []).flatMap((r) => r.meshInstances.map((q) => q.material))).filter((m) => m?.diffuseMap && !/Outline/.test(m.name || '')); if (!mats.length) return null;
  const goc = mats[0].diffuseMap, src = goc.getSource?.() || goc._levels?.[0], w = src.width || src.naturalWidth, h = src.height || src.naturalHeight;
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d', { willReadFrequently: true });
  g.drawImage(MAP, 0, 0, w, h); const o = g.getImageData(0, 0, w, h).data; g.drawImage(src, 0, 0, w, h); const im = g.getImageData(0, 0, w, h), s = im.data, px = [];
  for (let i = 0; i < s.length; i += 4) {
    const R = s[i], G = s[i + 1], Bl = s[i + 2], q = o[i]; if (q < 13 || R < Bl * 1.35 && !(R > 200 && G < 175)) continue;
    const L = (R * 0.3 + G * 0.59 + Bl * 0.11) / 255, t = kep((L - 0.16) / 0.62), v = kep((q - 150) / 90) * 0.34, ma = R > 225 && Bl > G * 0.78 ? 0.45 : 1;   // má hồng vẫn còn hồng
    const N = [70 + 102 * t, 42 + 76 * t, 40 + 50 * t], D = [66 + 50 * t, 52 + 44 * t, 58 + 48 * t]; px.push(i, q, R, G, Bl, ...[0, 1, 2].map((k) => (N[k] * (1 - v) + D[k] * v) * ma + [R, G, Bl][k] * (1 - ma)));
  }
  const P = Float32Array.from(px), tex = new pc.Texture(goc.device || world.app?.graphicsDevice, { name: 'noi-xin', width: w, height: h, format: pc.PIXELFORMAT_RGBA8, mipmaps: true, minFilter: pc.FILTER_LINEAR_MIPMAP_LINEAR, magFilter: pc.FILTER_LINEAR, addressU: goc.addressU, addressV: goc.addressV, flipY: Boolean(goc.flipY) });
  tex.anisotropy = 8; return { mats, goc, tex, g, im, P, c };
}
function xin({ world, cast }, k) {   // 1 = xỉn kín, 0 = sáng bóng
  muc = k; if (!MAP) return; if (!MAP.complete || !MAP.naturalWidth) { MAP.addEventListener('load', () => xin({ world, cast }, muc), { once: true }); return; }
  SON ||= chuanbi(world, cast); if (!SON) return; const { P, im, g, tex, c, mats, goc } = SON, d = im.data, nguong = -10 + (1 - k) * 285;
  for (let j = 0; j < P.length; j += 8) { const a = kep((P[j + 1] - nguong) / 28), i = P[j]; for (let q = 0; q < 3; q++) d[i + q] = P[j + 2 + q] + (P[j + 5 + q] - P[j + 2 + q]) * a; }
  g.putImageData(im, 0, 0); tex.setSource(c); for (const m of mats) { const t = k <= 0 ? goc : tex; if (m.diffuseMap !== t) { m.diffuseMap = t; if (m.emissiveMap) m.emissiveMap = t; m.update(); } }
}
// ── gương: một Nồi thứ hai đứng sau khung tròn, làm y hệt Nồi thật
const XM = A - 1.55, ZM = -1.02; let GUONG = false;
function guong({ cast }) {
  if (GUONG) return; GUONG = true; const cu = cast.update; cast.update = (el, dt) => {
    cu(el, dt); const a = cast.actors.noi, b = cast.actors.bong; if (!a || !b) return; const dx = a.curX - XM, gan = a.wrap.enabled && Math.abs(dx) < 1.0 && a.curZ < 0.35 && a.curZ > ZM; b.wrap.enabled = gan; if (!gan) return;
    const x = XM - 0.10 + dx * 0.16, z = ZM - 0.40 - (a.curZ - ZM - 0.5) * 0.25, y = 0.04; b.curX = x; b.curZ = z; b.wrap.setPosition(x, y, z); b.holder.setLocalEulerAngles(0, 180 - a.curYaw, 0); b.holder.setLocalScale(a.holder.getLocalScale());
    for (const k of Object.keys(a.bones)) { const p = a.bones[k]?.e, q = b.bones[k]?.e; if (!p || !q) continue; q.setLocalPosition(p.getLocalPosition()); q.setLocalRotation(p.getLocalRotation()); q.setLocalScale(p.getLocalScale()); }
  };
}
// ── chà quanh bụng Nồi: chừa mặt ra
const CHA = [[-56, 0.33], [-42, 0.21], [-14, 0.12], [16, 0.12], [42, 0.21], [56, 0.33]]; let nhip = 0;
const quanh = (cast, i, day) => { const n = cast.actors.noi, [g, y] = CHA[i % 6], r = (y < 0.18 ? 0.218 : y < 0.25 ? 0.268 : 0.278) + day, t = g * Math.PI / 180; return [[n.curX + Math.sin(t) * r, y, n.curZ + Math.cos(t) * r], [0, g, 0]]; };
const calls = {
  xin, guong,
  cha: ({ cast, run, now }, ten, day) => { if (now) return; const [p, r] = quanh(cast, [2, 1, 0, 1, 2, 3, 4, 5, 4, 3][nhip++ % 10], day); run(['put', ten, p, r, 210, 0]); },
};
const G7 = [1, 2, 3, 4, 5, 6, 7], G4 = [1, 2, 3, 4], all = (L, f) => L.flatMap((k) => { const r = f(k); return Array.isArray(r[0]) ? r : [r]; });
const thu = (k, y, z) => ({ at: 'banthu', d: [(k - 2.5) * 0.55, y, z] }), ban = (x, y, z) => ({ at: 'ban', d: [x, y, z] });
const SOI = { target: [A - 1.15, 0.70, -0.75], yaw: 0, pitch: 5, dist: 2.75, fov: 40, up: 0.05 }, KINH = { target: [A + 4.62, 0.70, -0.5], yaw: 0, pitch: 5, dist: 3.0, fov: 40, up: 0.05 };
const THU = { target: [B - 0.1, 0.735, -1.0], yaw: 0, pitch: 19, dist: 2.45, fov: 41 }, TO = { target: [C, 1.06, -1.35], yaw: 0, pitch: 6, dist: 4.2, fov: 41 };
const NX = A + 1.08, NZ = -0.22, LAU = { target: [NX + 0.05, 0.62, -0.5], yaw: 0, pitch: 7, dist: 2.4, fov: 41, up: 0.1 };
export const CHAPTER_SCRIPT = {
  n: 30, id: 'bephoahoc-ch30', v: 1, icon: '🍋', title: 'Nồi Lốc Cốc bị xỉn màu',
  lesson: 'Đồng gặp ô-xy trong không khí thì khoác áo nâu mỏng. Chanh với muối gỡ áo ra, nhớ tráng sạch, lau khô. Muốn thử, hãy nhờ người lớn nhé!',
  cast: [['bacgo', 'Bác Gò', 1.15], ['bong', 'Nồi trong gương', 0.68, { shared: 'v2/noi' }]], calls,
  props: {
    khankho: { zone: 'a', model: 'khanlau', at: ban(-0.42, 0.022, 0.06), rot: [-90, 0, 0] },
    khanlau: { zone: 'a', at: ban(0.02, 0.022, 0.08), rot: [-90, 0, 0], scale: 1.2, hidden: true },
    diachanh: { zone: 'a', at: ban(0.42, 0, 0.0), scale: 1.1, hidden: true },
    chanh: { zone: 'a', at: ban(0.22, 0.06, 0.12), rot: [-90, 0, 0], scale: 1.25, hidden: true },
    gao: { zone: 'a', at: ban(-0.46, 0.062, 0.02), scale: 1.12, hidden: true },
    chauhung: { zone: 'a', at: [A + 0.30, 0.012, -0.42], scale: 1.05, hidden: true },
    naichuoi: { zone: 'a', at: ban(-0.05, 0, 0.0), scale: 1.35, hidden: true },
    mambay: { zone: 'b', at: { at: 'bay', d: [-0.30, 0.225, -0.06] }, rot: [-14, 0, 0] },
    chaubay: { zone: 'b', at: { at: 'bay', d: [0.30, 0, 0.0] }, scale: 1.1 },
    mxanh: { zone: 'b', at: thu(2.5, 0.03, 0.2), scale: 1.35, hidden: true, hold: { offset: [0.36, 0.27, 0.26], euler: [72, 0, 0] } },
    ...Object.fromEntries(G4.flatMap((k) => [[`m${k}`, { zone: 'b', model: 'mieng', at: thu(k, 0, 0.14), scale: 1.2, off: ['sang'] }], [`lo${k}`, { zone: 'b', at: thu(k, 0, -0.22), scale: 1.2 }], [`g${k}`, { zone: 'b', model: 'gie', at: thu(k, 0.022, 0.14), scale: 1.2, hidden: true }]])),
    matto: { zone: 'c', at: { at: 'matdong', d: [0, 0.80, 0] }, rot: [45, 0, 0], hidden: true, off: [...G7.flatMap((k) => [`ao${k}`, `o${k}`, `d${k}`]), 'nuoc'], glass: ['nuoc'] },
    voi: { zone: 'c', scale: 1.25, at: { at: 'matdong', d: [0, 1.965, -0.60] }, off: ['cot'] },
  },
  // trang trí quanh sân (shared/dress.js)
  dress: [['chauHoa', -15.58, 1.22, -15, 0.95], ['gioTao', -9, 1.31, -4, 0.92], ['chauHoa', -2.8, 1.34, 0, 0.99], ['gioTao', 3.63, 1.23, -6, 0.97], ['tho', -4.39, -0.67, 23, 0.93], ['duongXi', -3.7, -2.48, -40, 0.96], ['duongXi', -4.9, -2.28, -11, 0.97], ['duongXi', 9.19, 1.29, 38, 0.99], ['biNgo', 15, 1.26, -15, 1.08], ['namDo', 16.68, -1.24, -38, 1.15], ['chauHoa', 7.84, -0.65, 10, 1.12], ['gioTao', 17.23, -2.71, -18, 1.03], ['duongXi', 8.86, -1.12, 10, 1.16], ['biNgo', 8.11, -2.79, -28, 1.07]],
  butterflies: [['Vang', -16.9, 1.3, -1.5, 0.4, 1.1], ['Hong', -6.9, 1.2, -1.2, 0.4, 1.1], ['Hong', -4.7, 1.2, -1.3, 0.4, 1.1], ['Vang', 5.9, 1.2, -1.9, 0.4, 1], ['Vang', 8.3, 1.25, -1.2, 0.4, 1], ['Xanh', 17, 1.2, -1.2, 0.4, 0.9]],
  scenes: [
    { id: 's1', title: 'Ai ở trong gương thế?', zone: 'a', light: 'cloudy',
      camera: { target: [A + 0.55, 1.08, -0.5], yaw: 0, pitch: 6, dist: 6.1, fov: 41 }, close: { target: [A + 0.5, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { com: { x: A + 1.95, z: 0.05, yaw: -20 }, doozie: { x: A + 0.2, z: -0.2, yaw: 10 }, noi: { x: A + 1.1, z: 0.12, yaw: 0 }, cunbo: { x: A - 2.75, z: 0.05, yaw: 35 } },
      setup: [['call', 'guong'], ['call', 'xin', 1]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Mùa thu, lá vàng rơi khắp làng gò đồng. Cả nhóm ghé sân nhà bác Gò chơi. Giữa sân có chiếc gương tròn to ơi là to!',
          do: [['emit', 'leaves', [A + 0.4, 2.6, -0.6], { ms: 7000, rate: 3, area: [3.4, 0.2, 0.8] }], ['delay', 700, ['pose', 'doozie', 'wave', [A + 0.4, 3]]], ['delay', 1600, ['pose', 'com', 'cheer', [A + 1.6, 3]]], ['delay', 2600, ['rattle', 900]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Để tớ soi xem hôm nay mình bóng cỡ nào... Ối! Bạn nâu xì, lấm tấm kia là ai mà đứng trong gương thế?', focus: SOI,
          do: [['walk', 'noi', [A - 0.88, -0.40], [A - 1.55, -1.1], 2.2], ['delay', 2600, ['pose', 'noi', 'gasp', [A - 1.55, -1.1], true]], ['delay', 2700, ['rattle', 1100]], ['delay', 4200, ['pose', 'noi', 'wave', [A - 1.55, -1.1], true]]] },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Bạn ấy đội nắp giống cậu, quàng khăn giống cậu, vẫy tay cũng giống cậu luôn. Là cậu đó, Nồi ơi!', focus: { ...SOI, target: [A - 1.45, 0.70, -0.6], dist: 3.0 },
          do: [['walk', 'cunbo', [A - 2.42, -0.12], [A - 1.9, 1.6], 1.5], ['delay', 900, ['pose', 'cunbo', 'pointAt', [A - 1.6, 0.9], true]], ['pose', 'noi', 'wave', [A - 1.55, -1.1]], ['delay', 3600, ['pose', 'noi', 'gasp', [A - 0.7, 3]]], ['delay', 3700, ['rattle', 900]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Chắc chỉ là bụi bám thôi. Bé lấy khăn khô lau bụng Nồi thử xem, biết đâu lại sáng ngay!',
          do: [['walk', 'doozie', [A - 0.08, -0.38], [A - 0.5, 1.5], 1.3], ['walk', 'noi', [A - 0.88, -0.35], [A - 0.88, 3], 1], ['delay', 700, ['pose', 'doozie', 'pointAt', [A - 0.5, 0.8], true]], ['delay', 500, ['put', 'khankho', [A - 0.96, 0.12, -0.35 + 0.245], [0, -14, 0], 700]]],
          interactive: { type: 'swipe', hint: '🧽 Vuốt qua lại để lau bụng Nồi', at: [A - 0.88, 0.32, -0.1], size: 190, need: 1000, focus: { target: [A - 0.62, 0.56, -0.4], yaw: 0, pitch: 5, dist: 2.05, fov: 40, up: 0.05 }, during: [['call', 'cha', 'khankho', 0.026]], duringMs: 230,
            steps: [{ at: 0.3, do: [['emit', 'dust', [A - 0.88, 0.4, -0.1], { n: 6, area: [0.2, 0.1, 0.05] }]] }, { at: 0.7, do: [['rattle', 700], ['emit', 'dust', [A - 0.88, 0.4, -0.1], { n: 6, area: [0.2, 0.1, 0.05] }]] }],
            onDone: [['delay', 350, ['put', 'khankho', ban(-0.42, 0.022, 0.06), [-90, 0, 0], 700]], ['pose', 'noi', 'gasp', [A - 0.88, 3]]], doneText: '🤔 Hết bụi rồi mà Nồi vẫn nâu xì!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Lau mãi vẫn nâu! Thôi, tớ hiểu rồi: tớ già mất rồi. Già thì có râu, có gậy, tớ vẽ lên Kính Mờ Bếp đây!', focus: KINH,
          do: [['walk', 'noi', [A + 3.82, -0.12], [A + 4.3, 3], 3.2], ['walk', 'com', [A + 5.72, 0.0], [A + 5.0, 2.2], 2.6], ['delay', 2300, ['pose', 'noi', 'pointAt', [A + 4.4, 1.6], true]], ['delay', 2500, ['kinh', 've']], ['walk', 'doozie', [A + 1.3, 0.1], [A + 2.6, 1.6], 1.6], ['walk', 'cunbo', [A + 0.4, 0.3], [A + 2, 1.8], 2.2]] },
        { voice: 'com', speaker: 'Cốm', text: 'Khoan buồn đã, râu cậu còn chưa mọc mà! Mình sang xưởng hỏi bác Gò nhé. Bác làm đồ đồng nên biết vì sao đồng đổi màu.',
          do: [['walk', 'com', [A + 5.58, 0.22], [A + 4.4, 3], 1.6], ['delay', 900, ['pose', 'com', 'cheer', [A + 4.4, 3], true]], ['walk', 'noi', [A + 3.9, 0.2], [A + 4.0, 3], 1.2], ['delay', 2300, ['pose', 'noi', 'cheer', [A + 4.0, 3]]], ['delay', 2400, ['rattle', 900]], ['walk', 'doozie', [A + 2.95, 0.2], [A + 3.2, 3], 1.6]] },
      ] },
    { id: 's2', title: 'Bốn miếng đồng, bốn cách lau', zone: 'b', light: 'day',
      camera: { target: [B - 0.1, 1.10, -0.5], yaw: 0, pitch: 6, dist: 6.1, fov: 41 }, close: { target: [B, 0.86, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { bacgo: { x: B - 0.1, z: -1.72, yaw: 0 }, com: { x: B - 1.62, z: -0.28, yaw: 35 }, noi: { x: B + 1.62, z: -0.2, yaw: -30 }, doozie: { x: B + 2.4, z: 0.1, yaw: -35 }, cunbo: { x: B + 3.15, z: 0.12, yaw: -40 } },
      beats: [
        { voice: 'bacgo', speaker: 'Bác Gò', text: 'Chào các cháu! Mâm nâu kia bác mới gò năm nay. Chậu sáng choang bên cạnh thì ông nội bác làm đấy. Đâu phải cứ già là xỉn!',
          do: [['pose', 'bacgo', 'wave', [B, 3], true], ['delay', 2300, ['pose', 'bacgo', 'pointAt', [B - 1.6, 0.4], true]], ['delay', 2500, ['emit', 'sparkle', 'chaubay', { n: 12 }]], ['delay', 2600, ['face', 'com', [B - 3.0, 0.2]]], ['delay', 3200, ['pose', 'noi', 'gasp', [B + 0.9, 2]]], ['delay', 4300, ['emit', 'sparkle', 'chaubay', { n: 10 }]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Vậy mình thử cho công bằng nhé! Bốn miếng đồng xỉn giống hệt nhau, chỉ khác thứ nhỏ lên thôi. Bé chạm từng lọ nào!',
          do: [['walk', 'com', [B - 1.55, -0.55], [B - 0.8, 1], 1.3], ['delay', 700, ['pose', 'com', 'pointAt', [B - 0.8, 0.4], true]]],
          interactive: { type: 'tap', seq: true, hint: '💧 Chạm từng lọ để nhỏ lên miếng đồng', focus: THU, settleMs: 1700,
            targets: G4.map((k) => ({ at: { at: `lo${k}`, d: [0, 0.10, 0] }, size: 88, do: [['put', `lo${k}`, thu(k, 0.40, 0.14 ), [0, 0, 128], 380, 0.1], ...[430, 640, 850].map((t) => ['delay', t, ['emit', 'drops', thu(k, 0.24, 0.16), { n: 4, area: [0.05, 0.01, 0.03] }]]), ['delay', 1150, ['put', `lo${k}`, thu(k, 0, -0.22), [0, 0, 0], 380, 0.12]]] })), doneText: '💧 Mỗi miếng một thứ, còn lại y như nhau!' } },
        { voice: 'bacgo', speaker: 'Bác Gò', text: 'Giờ lau cả bốn miếng, số vòng bằng nhau. Bác đeo găng vì chanh muối làm rát tay. Bé vuốt qua lại giúp bác nhé!',
          do: [...all(G4, (k) => ['show', `g${k}`]), ['pose', 'bacgo', 'reachTouch', [B - 0.1, 0.5], true]],
          interactive: { type: 'swipe', hint: '🧽 Vuốt qua lại để lau cả bốn miếng', at: thu(2.5, 0, 0.14), size: 260, need: 1500, focus: THU,
            drive: [...all(G4, (k) => ['turn', `g${k}/gie`, [0, 1440, 0], [0, 0, 0]]), ['size', 'm2/sang', [0.16, 1, 0.16], [0.02, 1, 0.02]], ['size', 'm3/sang', [0.52, 1, 0.52], [0.02, 1, 0.02]], ['size', 'm4/sang', [1.08, 1, 1.08], [0.02, 1, 0.02]]],
            onDone: [['size', 'm2/sang', [0.16, 1, 0.16], 0], ['size', 'm3/sang', [0.52, 1, 0.52], 0], ['size', 'm4/sang', [1.08, 1, 1.08], 0], ...all(G4, (k) => ['size', `g${k}/gie`, 0, 320]), ['delay', 420, ['emit', 'sparkle', 'm4', { n: 14 }]], ['delay', 700, ['pose', 'com', 'gasp', [B - 0.6, 0.8]]]], doneText: '✨ Ô, có một miếng sáng loáng!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Miếng nước lã với miếng nước muối gần như chưa đổi. Miếng chanh sáng lên một ít. Chanh có thêm muối thì sáng nhất!', focus: { target: [B + 0.35, 0.80, -0.9], yaw: 0, pitch: 15, dist: 2.75, fov: 41 },
          do: [...all(G4, (k) => ['hide', `g${k}`]), ...all(G4, (k) => ['size', `lo${k}/lo`, 0, 300]), ['walk', 'noi', [B + 2.35, 0.3], [B + 1.4, 1.8], 1.3], ['walk', 'doozie', [B + 1.45, -0.42], [B + 0.9, 1.2], 1.6], ['delay', 900, ['pose', 'doozie', 'pointAt', [B + 0.8, 0.5], true]], ['delay', 4200, ['emit', 'sparkle', 'm4', { n: 12 }]], ['pose', 'bacgo', 'clap', [B - 0.1, 3]]] },
        { voice: 'bacgo', speaker: 'Bác Gò', text: 'Nhưng lau xong phải tráng sạch rồi lau khô nhé. Miếng này bác để quên giấm với muối, chỉ chừng một giờ đã lấm tấm xanh rồi!', focus: { target: [B - 0.1, 0.94, -1.4], yaw: 0, pitch: 6, dist: 2.35, fov: 40 },
          do: [['show', 'mxanh'], ['hold', 'bacgo', 'mxanh'], ['pose', 'bacgo', 'holdShow', [B - 0.1, 3], true], ['pose', 'com', 'gasp', [B - 0.5, 1]]] },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Vậy là tớ đâu có già! Thế màu nâu này ở đâu ra nhỉ? Để tớ phóng to mặt đồng lên cho cả nhóm cùng xem!',
          do: [['walk', 'noi', [B + 1.9, 0.38], [B + 1.5, 3], 1.3], ['delay', 900, ['pose', 'noi', 'cheer', [B + 1.5, 3], true]], ['delay', 1000, ['rattle', 1200]], ['pose', 'bacgo', 'idle', [B, 3]], ['drop', 'bacgo'], ['hide', 'mxanh'], ['pose', 'doozie', 'clap', [B + 1.4, 3]]] },
      ] },
    { id: 's3', title: 'Chiếc áo nâu mỏng dính', zone: 'c', light: 'golden',
      camera: { target: [C, 1.18, -0.6], yaw: 0, pitch: 6, dist: 6.2, fov: 41 }, close: { target: [C, 0.96, -0.6], yaw: 0, pitch: 6, dist: 4.8, fov: 41 },
      startActors: { noi: { x: C - 1.0, z: 0.42, yaw: 5 }, com: { x: C - 2.1, z: 0.0, yaw: 40 }, doozie: { x: C + 1.95, z: 0.1, yaw: -40 }, cunbo: { x: C - 2.85, z: 0.3, yaw: 40 }, bacgo: { x: C + 1.98, z: -1.42, yaw: -15 } },
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Xem một mẩu đồng vừa lau xong nhé! Lốc cốc, lốc cốc, to lên nào!',
          do: [['pose', 'noi', 'cheer', [C - 0.9, 3], true], ['rattle', 1100], ['delay', 1100, ['lid', 1, 350]], ['delay', 1200, ['emit', 'steam', 'noi/top', { ms: 2600, rate: 26 }]], ['delay', 1500, ['emit', 'steam', { at: 'matdong', d: [0, 0.6, 0.3] }, { ms: 1500, rate: 26, area: [0.7, 0.3, 0.3] }]],
            ['size', 'matto', 0.05, 0], ['hide', 'matto'], ['delay', 1900, ['show', 'matto']], ['delay', 1950, ['size', 'matto', 1, 1100, 0.05]], ['delay', 3300, ['fx', { at: 'matdong', d: [0, 1.0, 0.6] }]], ['delay', 3400, ['pose', 'com', 'gasp', [C - 1.0, 1]]], ['delay', 3400, ['pose', 'doozie', 'gasp', [C + 1.0, 1]]], ['delay', 4200, ['lid', 0, 500]]] },
        { voice: 'bacgo', speaker: 'Bác Gò', text: 'Những viên tròn màu cam là hạt đồng, nắm tay nhau thật khít. Còn mấy bạn đỏ bay tới kia là ô-xy, luôn có sẵn trong không khí.', focus: TO,
          do: [['walk', 'noi', [C - 2.28, 0.1], [C - 1.2, 2], 1.8], ['walk', 'com', [C - 1.98, -0.75], [C - 1, 1.2], 1.4], ['walk', 'doozie', [C + 2.12, -0.4], [C + 0.9, 1.4], 1], ['pose', 'bacgo', 'pointAt', [C + 1.2, 0.5], true], ['delay', 2600, ['pose', 'bacgo', 'wave', [C + 1.2, 1.5], true]], ...G7.flatMap((k) => [['delay', 2600 + k * 160, ['size', `matto/o${k}`, 1, 500, 0.05]], ['delay', 2600 + k * 160, ['move', `matto/o${k}`, [0, 0, 0], 700, [0, 0.35, -0.2]]]])] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Bé kéo cho ngày trôi qua nhé! Ô-xy đáp xuống nắm tay hạt đồng, thành một lớp áo nâu mỏng. Tên áo là đồng ô-xít.',
          do: [['pose', 'doozie', 'pointAt', [C + 1.0, 0.8], true]],
          interactive: { type: 'slider', hint: '🍂 Kéo cho ngày trôi qua', from: '☀️', to: '🍂', focus: TO, drive: [],
            steps: G7.map((k) => ({ at: 0.02 + k * 0.125, do: [['move', `matto/o${k}`, [0, -0.36, 0], 420], ['delay', 380, ['size', `matto/ao${k}`, 1, 460, 0.05]], ['delay', 420, ['size', `matto/o${k}`, 0, 260]]] })),
            onDone: [...G7.flatMap((k) => [['delay', 950, ['size', `matto/o${k}`, 0, 0]], ['delay', 1000, ['size', `matto/ao${k}`, 1, 0]]]), ['delay', 1000, ['pose', 'noi', 'gasp', [C - 1.0, 1.2]]]], doneText: '🟤 Áo nâu phủ kín, mặt đồng hết bóng!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Giờ mời hạt chua vàng của chanh đi cùng hạt muối trắng. Có đôi có cặp thì gỡ áo nâu nhanh hơn. Bé chạm từng cặp nhé!',
          do: [...G7.flatMap((k) => [['hide', `matto/o${k}`], ['delay', 200 + k * 110, ['size', `matto/d${k}`, 1, 420, 0.05]], ['move', `matto/d${k}`, [0, 0.26, 0], 0]]), ['pose', 'com', 'pointAt', [C - 1.2, 0.8], true]],
          interactive: { type: 'tap', hint: '🍋 Chạm từng cặp chanh và muối', focus: TO, settleMs: 1300,
            targets: G7.map((k) => ({ at: { at: `matto/d${k}`, d: [0, 0.05, 0.05] }, size: 72, do: [['move', `matto/d${k}`, [0, 0, 0], 260, [0, 0.26, 0]], ['delay', 280, ['size', `matto/ao${k}`, 0, 620]], ['delay', 300, ['emit', 'dust', `matto/ao${k}`, { n: 6, area: [0.15, 0.05, 0.1] }]], ['delay', 300, ['move', `matto/d${k}`, [0, -0.083, 0], 640]], ['delay', 800, ['emit', 'sparkle', `matto/ao${k}`, { n: 4 }]]] })),
            onDone: [...G7.map((k) => ['size', `matto/ao${k}`, 0, 0])], doneText: '✨ Áo nâu rời ra, đồng lại sáng!' } },
        { voice: 'bacgo', speaker: 'Bác Gò', text: 'Đừng để chanh muối nằm lại, kẻo sinh ra đốm xanh. Bé vặn vòi cho nước cuốn đi hết nào!',
          do: [['pose', 'bacgo', 'pointAt', [C + 1.3, 0.6], true]],
          interactive: { type: 'spin', hint: '🚿 Xoay tròn ngón tay để vặn vòi', at: 'voi/tay', size: 150, turns: 2.5, focus: { ...TO, target: [C, 1.27, -1.35], dist: 4.3 }, drive: [['turn', 'voi/tay', [0, 0, -720], [0, 0, 0]]], during: [['emit', 'drops', { at: 'matdong', d: [0, 1.35, -0.4] }, { n: 5, area: [0.12, 0.03, 0.1] }]], duringMs: 240,
            steps: [{ at: 0.12, do: [['size', 'voi/cot', 1, 300, [1, 0.05, 1]]] }, { at: 0.2, do: [['size', 'matto/nuoc', [1, 1, 1], 1100, [1, 1, 0.05]]] }, { at: 0.38, do: [3, 2, 4].flatMap((k) => [['move', `matto/d${[6, 5, 7][k - 2]}`, [0, 0.02, 0.45], 700, [0, -0.083, 0]], ['size', `matto/d${[6, 5, 7][k - 2]}`, 0, 700]]) }, { at: 0.62, do: [['move', 'matto/d1', [0, 0.02, 0.6], 700, [0, -0.083, 0]], ['size', 'matto/d1', 0, 700]] }, { at: 0.84, do: [2, 3, 4].flatMap((k) => [['move', `matto/d${k}`, [0, 0.02, 0.45], 700, [0, -0.083, 0]], ['size', `matto/d${k}`, 0, 700]]) }],
            onDone: [...G7.map((k) => ['delay', 760, ['size', `matto/d${k}`, 0, 0]]), ['emit', 'drops', { at: 'matdong', d: [0, 0.3, 0.7] }, { ms: 1600, rate: 18, area: [0.8, 0.05, 0.1] }], ['delay', 1500, ['size', 'matto/nuoc', [1, 1, 0.02], 500]], ['delay', 1500, ['size', 'voi/cot', [1, 0.02, 1], 260]], ['delay', 2050, ['hide', 'matto/nuoc']], ['delay', 2050, ['hide', 'voi/cot']], ['delay', 2100, ['fx', { at: 'matdong', d: [0, 0.9, 0.6] }]]], doneText: '💦 Sạch chanh, sạch muối rồi!' } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'À, ra tớ không già mà cũng chẳng dơ! Tớ chỉ khoác thêm chiếc áo nâu mỏng, bên dưới vẫn là đồng sáng. Về sửa hình thôi!', focus: { target: [C - 0.35, 0.98, -0.8], yaw: 0, pitch: 6, dist: 4.4, fov: 41, up: 0.07 },
          do: [['walk', 'noi', [C - 0.95, 0.42], [C - 0.9, 3], 1.7], ['delay', 1000, ['pose', 'noi', 'cheer', [C - 0.9, 3], true]], ['delay', 800, ['rattle', 1000]], ['pose', 'com', 'clap', [C - 1.8, 3]], ['pose', 'doozie', 'cheer', [C + 1.5, 3]], ['pose', 'bacgo', 'clap', [C + 1.8, 3]], ['walk', 'cunbo', [C - 1.85, 0.5], [C - 1.6, 3], 1.4, 'cheer']] },
      ] },
    { id: 's4', title: 'Nồi thay áo mới', zone: 'a', light: 'day',
      camera: { target: [A + 1.7, 1.04, -0.4], yaw: 0, pitch: 6, dist: 5.8, fov: 41 }, close: { target: [A + 1.4, 0.84, -0.3], yaw: 0, pitch: 6, dist: 4.2, fov: 41 },
      startActors: { noi: { x: A + 3.82, z: -0.12, yaw: 15 }, doozie: { x: A + 5.68, z: 0.0, yaw: -30 }, com: { x: A - 0.3, z: -0.1, yaw: 35 }, cunbo: { x: A - 1.0, z: 0.25, yaw: 40 }, bacgo: { x: A + 1.42, z: -1.36, yaw: 0 } },
      setup: [['call', 'guong'], ['call', 'xin', 1], ['hide', 'khankho'], ['show', 'khanlau'], ['show', 'diachanh'], ['show', 'gao'], ['show', 'chauhung']],
      beats: [
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Kính Mờ Bếp ơi, tớ về sửa hình cụ nồi râu dài đây! Bé lau lớp hơi nước giúp tớ nhé!', focus: KINH,
          do: [['pose', 'noi', 'pointAt', [A + 4.7, 0.8], true], ['face', 'doozie', [A + 4.8, 1.5]]], interactive: { type: 'erase', doneText: '🍋 Kính sáng rồi, hình đúng hiện ra!' } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Rõ rồi nhé: đồng gặp ô-xy trong không khí thì khoác thêm áo nâu. Chanh với muối gỡ áo ra, đồng lại sáng.', focus: { ...KINH, dist: 2.8 },
          do: [['kinh', 'ro'], ['pose', 'doozie', 'pointAt', [A + 4.7, 1.0], true], ['pose', 'noi', 'clap', [A + 4.1, 3]]] },
        { voice: 'bacgo', speaker: 'Bác Gò', text: 'Bác cắt chanh, chấm muối sẵn rồi. Mình chỉ lau áo ngoài thôi, lòng nồi tráng thiếc thì để yên. Bé chà nhẹ quanh bụng Nồi nhé!',
          do: [['kinh', 'ro'], ['walk', 'noi', [NX, NZ], [NX, 3], 2.8], ['pose', 'bacgo', 'wave', [NX, 3], true], ['delay', 2300, ['show', 'chanh']], ['delay', 2320, ['put', 'chanh', [NX - 0.06, 0.12, NZ + 0.228], [0, -14, 0], 600]], ['pose', 'com', 'clap', [A + 0.5, 1.5]]],
          interactive: { type: 'swipe', hint: '🍋 Vuốt qua lại để chà quanh bụng Nồi', at: [NX, 0.33, NZ + 0.2], size: 210, need: 1700, helpMs: 3200, focus: LAU, during: [['call', 'cha', 'chanh', 0.014]], duringMs: 230,
            steps: [[0.14, 0.84], [0.28, 0.68], [0.42, 0.53], [0.56, 0.39], [0.7, 0.26], [0.84, 0.13], [0.98, 0]].map(([at, k], i) => ({ at, do: [['call', 'xin', k], ...(i % 2 ? [['emit', 'bubbles', [NX, 0.3, NZ + 0.3], { n: 5, area: [0.2, 0.1, 0.02] }]] : []), ...(i === 3 ? [['rattle', 900]] : [])] })),
            onDone: [['call', 'xin', 0], ['delay', 300, ['put', 'chanh', ban(0.22, 0.06, 0.12), [-90, 0, 0], 600]], ['emit', 'sparkle', 'noi', { n: 16, area: [0.25, 0.3, 0.1] }], ['pose', 'noi', 'cheer', [NX, 3]]], doneText: '✨ Áo nâu biến mất, Nồi sáng bừng!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Chưa xong đâu! Bé kéo gáo nước lên tráng cho Nồi, rồi kéo khăn lau thật khô, kẻo cậu ấy lấm tấm xanh bây giờ!',
          do: [['call', 'xin', 0], ['put', 'chanh', ban(0.22, 0.06, 0.12), [-90, 0, 0], 0], ['walk', 'com', [A - 0.35, -0.3], [A + 0.4, 1.2], 1.3], ['delay', 600, ['pose', 'com', 'pointAt', [A + 0.6, 0.6], true]], ['face', 'noi', [NX, 3]]],
          interactive: { type: 'drag', seq: true, hint: '💦 Kéo gáo nước, rồi kéo khăn khô', focus: { ...LAU, target: [NX + 0.45, 0.62, -0.5], dist: 2.6 }, settleMs: 2300,
            items: [{ prop: 'gao', to: [NX + 0.02, 0.86, NZ + 0.02], rot: [34, 0, 0], size: 96, goalSize: 90, do: [['turn', 'gao/nuoc', [0, 0, 0], 0], ['emit', 'pour', [NX, 0.80, NZ + 0.12], { n: 16, area: [0.06, 0.01, 0.02] }], ['delay', 200, ['emit', 'drops', [NX, 0.66, NZ + 0.16], { ms: 900, rate: 26, area: [0.2, 0.04, 0.1] }]], ['delay', 260, ['pose', 'noi', 'gasp', [NX, 3]]], ['delay', 900, ['hide', 'gao/nuoc']], ['delay', 1150, ['put', 'gao', ban(-0.46, 0.062, 0.02), [0, 0, 0], 600]]] },
              { prop: 'khanlau', to: [NX - 0.06, 0.12, NZ + 0.245], rot: [0, -14, 0], size: 96, goalSize: 90, do: [0, 240, 480, 720, 960, 1200].map((t) => ['delay', t, ['call', 'cha', 'khanlau', 0.03]]) }],
            onDone: [['put', 'khanlau', ban(0.02, 0.022, 0.08), [-90, 0, 0], 600], ['hide', 'gao/nuoc'], ['fx', [NX, 0.9, 0.3]], ['emit', 'sparkle', 'noi', { n: 18, area: [0.25, 0.3, 0.1] }], ['pose', 'noi', 'cheer', [NX, 3]], ['rattle', 900]], doneText: '🌟 Khô ráo, sáng bóng, hết lo đốm xanh!' } },
        { voice: 'cunbo', speaker: 'Cún Bơ', text: 'Gâu! Trong chậu còn nước chanh muối đã lau nồi. Mùi thơm thơm, nhưng tớ không nếm đâu! Mình làm gì với nó nhỉ?',
          do: [['put', 'khanlau', ban(0.02, 0.022, 0.08), [-90, 0, 0], 0], ['walk', 'com', [A - 1.0, -0.4], [A + 0.0, 1.4], 1.3], ['walk', 'cunbo', [A - 0.25, 0.22], [A - 0.1, 3], 1.4], ['delay', 900, ['pose', 'cunbo', 'pointAt', [A + 0.2, 0.9], true]]], focus: { target: [A + 0.35, 0.66, -0.35], yaw: 0, pitch: 9, dist: 2.75, fov: 41, up: 0.04 },
          interactive: { type: 'pick', hint: '🍋 Nước đã lau nồi thì...', options: ['Nếm thử một ngụm', 'Đổ đi rồi rửa tay'], answer: 1, wrong: '🙅 Nước ấy đã dính áo nâu của đồng, không uống được đâu. Chọn lại nhé!', doneText: '🫧 Đổ đi, rửa tay thật kỹ!', onDone: [['size', 'chauhung/nuoc', 0, 500], ['emit', 'bubbles', 'chauhung', { n: 10, area: [0.2, 0.05, 0.1] }]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Lâu lâu mới cần lau thế này, vì mỗi lần chà là mất một chút xíu đồng. Bé trả lời hai câu hỏi để nhận Thẻ Bí Kíp nhé!', focus: { ...SOI, target: [A - 0.95, 0.74, -0.7], dist: 3.3, up: 0 },
          do: [['size', 'chauhung/nuoc', 0, 0], ['walk', 'cunbo', [A - 2.42, -0.05], [A - 1.8, 2], 2.2], ['walk', 'com', [A + 0.3, 0.3], [A - 0.4, 2], 1.4], ['walk', 'noi', [A - 0.88, -0.40], [A - 1.55, -1.1], 2.2], ['delay', 2500, ['pose', 'noi', 'cheer', [A - 1.55, -1.1]]], ['delay', 2500, ['emit', 'sparkle', 'guong', { n: 14, area: [0.4, 0.4, 0.05] }]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Vì sao Nồi Lốc Cốc bị xỉn màu?', options: ['Vì Nồi già rồi', 'Vì đồng gặp ô-xy trong không khí', 'Vì Nồi lười tắm'], answer: 1, praise: '🎉 Đúng rồi! Ô-xy với đồng làm thành áo nâu!', hint: 'Nhớ mấy bạn đỏ đáp xuống nắm tay hạt đồng nhé!' },
            { q: 'Lau đồng bằng chanh muối xong thì làm gì?', options: ['Tráng sạch rồi lau khô', 'Để nguyên cho thơm', 'Mang ra phơi nắng'], answer: 0, praise: '🎉 Giỏi lắm! Sạch và khô thì hết lo đốm xanh!', hint: 'Nhớ miếng đồng lấm tấm xanh trong xưởng bác Gò nhé!' } ] } },
        { voice: 'noi', speaker: 'Nồi Lốc Cốc', text: 'Ai mà sáng thế kia? À, tớ chứ ai! Ơ, mà nải chuối trên bàn sao vẫn xanh lè, chẳng chịu chín nhỉ? Hẹn bé chương sau!', focus: { target: [A + 1.75, 0.76, -0.5], yaw: 0, pitch: 7, dist: 3.2, fov: 41, up: 0.03 },
          do: [['hide', 'diachanh'], ['hide', 'chanh'], ['hide', 'khanlau'], ['hide', 'gao'], ['hide', 'chauhung'], ['show', 'naichuoi'], ['walk', 'noi', [NX, 0.0], [A + 1.3, 3], 2.6], ['delay', 1900, ['pose', 'noi', 'pointAt', [A + 1.9, 0.9], true]], ['walk', 'doozie', [A + 3.45, 0.05], [A + 2.8, 2.4], 2.2], ['walk', 'com', [A + 0.25, 0.05], [A + 0.9, 2.6], 1.4], ['delay', 1600, ['pose', 'bacgo', 'wave', [A + 1.6, 3]]], ['delay', 3600, ['rattle', 900]], ['delay', 2400, ['emit', 'confetti', [A + 1.6, 2.0, 0.1], { n: 26, area: [0.9, 0.1, 0.2] }]]] },
      ] },
  ],
};
