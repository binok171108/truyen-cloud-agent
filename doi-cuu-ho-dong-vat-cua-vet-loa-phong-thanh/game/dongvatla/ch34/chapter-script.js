// Chương 34 · Voi châu Á và chiếc vòi không xương (hút nước vào vòi, phun vào miệng, rồi mới nuốt). Nguồn: facts/ch34.md
// Ba khu trên một lối đi: a trạm gỗ bên suối (x -12,5) · b vũng nước cuối mùa khô, hàng rào là vạch đứng của người (x 0) · c đầu voi mẫu trên sàn lát gỗ, phông nhà dài (x 12,5)
const A = -12.5, B = 0, C = 12.5;
// ── Dáng vòi do src/posing.py giải: mười góc khớp v1..v10, góc đầu (độ). Vòi cong đều, không xuyên đầu, chân, đất
const DANG = {
  nghi: [9.3, 6.3, 2.2, -1.7, -4.6, -6.1, -6.1, -5.0, -3.4, -2.0, 0],
  nhung: [14.0, 8.0, -0.1, -7.0, -10.7, -10.5, -6.6, -0.5, 5.7, 9.9, 0],
  uong: [10.4, 7.3, 3.2, -0.5, -3.0, -3.8, -3.1, -1.4, 0.7, 2.1, -9],
  thang: [17.8, 11.9, 3.4, -4.7, -10.1, -12.0, -10.0, -5.2, 0.5, 4.7, 0],
  nhac: [5.1, 6.6, 7.6, 6.9, 3.9, -1.7, -10.7, -23.0, -36.9, -46.0, 4],
  mieng: [23.1, 14.2, 2.0, -11.1, -23.1, -31.3, -33.2, -28.6, -20.1, -12.3, 12],
  hot: [-12.4, 0.3, 8.6, 10.3, 8.6, 6.6, 3.7, -3.1, -16.8, -35.6, -4],
  vung: [5.6, 11.4, 19.7, 27.4, 32.1, 31.9, 26.8, 18.1, 8.5, 1.5, 8],
  lung: [46.0, 46.0, 40.1, 32.6, 25.0, 17.6, 10.7, 8.5, 18.6, 33.6, 8],
  cho: [29.1, 20.3, 7.0, -6.3, -16.2, -20.0, -17.2, -9.3, 0.4, 7.6, 0],
  kep: [24.1, 17.9, 8.6, -1.1, -8.8, -13.1, -13.2, -9.7, -4.6, -0.3, 0],
  kepcao: [46.0, 36.3, 18.4, -2.7, -20.9, -30.2, -26.6, -12.8, 4.4, 17.1, 0],
  cuon: [18.6, 12.9, 4.0, -5.5, -13.2, -17.5, -14.8, -39.0, -40.1, -42.4, -10],
  mooc: [19.9, 12.9, 4.0, -5.5, -13.2, -4.4, -3.7, -9.7, -10.0, -10.6, -10],
  nang: [27.6, 21.9, 10.0, -5.5, -13.2, -17.5, -14.8, -39.0, -40.1, -42.4, 6],
};
const HAM = { mieng: -27, nhac: -8 }, NGON = { kep: -8, kepcao: -24, cuon: -20, nang: -20 };   // hàm mở, ngón ở đầu vòi khép xuống môi dưới
const cl = (x, a, b) => Math.max(a, Math.min(b, x)), lp = (a, b, t) => a + (b - a) * t, em = (t) => { t = cl(t, 0, 1); return t * t * (3 - 2 * t); };
const vec = (d) => (Array.isArray(d) ? d : [...DANG[d], HAM[d] || 0, NGON[d] || 0]), ST = new Map(), GAN = new Map(), KHOP = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((i) => `v${i}`).concat('dau', 'ham', 'ngon');
function doan(T, t) { let i = 0; while (i < T.length - 2 && t >= T[i + 1][0]) i++; const [a, x] = T[i], [b, y] = T[Math.min(i + 1, T.length - 1)], k = b > a ? em((t - a) / (b - a)) : 1; if (typeof x === 'number') return lp(x, y, k); const p = vec(x), q = vec(y); return p.map((v, j) => lp(v, q[j], k)); }
const UONG = [[0, 'uong'], [1.0, 'uong'], [1.7, 'nhac'], [2.5, 'mieng'], [3.6, 'mieng'], [4.3, 'nhac'], [5.0, 'uong']], MOT = [[0, 'uong'], [0.35, 'nhac'], [0.95, 'mieng'], [1.55, 'mieng'], [2.0, 'nhac'], [2.5, 'uong']], TAMDAT = [[0, 'nghi'], [0.8, 'hot'], [1.3, 'hot'], [2.1, 'vung'], [2.7, 'lung'], [3.5, 'lung'], [4.2, 'vung'], [5.1, 'nghi']];
const HUT = { k: [[0, 'cho'], [0.14, 'nhung'], [0.56, 'nhung'], [0.70, 'nhac'], [0.92, 'mieng'], [1, 'mieng']], w: [[0, 0], [0.16, 0], [0.54, 7], [1, 7]] }, TAP = { k: [[0, 'thang'], [1, 'thang']], c: [[0, 0], [0.25, -1], [0.5, 1], [0.75, -1], [1, 1]] };   // c: -1 cơ dọc co (vòi ngắn, mập), 1 cơ nan hoa siết (vòi dài, thon)
function chay(world) {
  if (world.__voi) return; world.__voi = true; const up = world.onUpdate, ra = world.resetAll, rz = world.resetZone; let q = null, V3 = null; const node = (e, j) => { const M = (e.__kv ||= {}); if (!(j in M)) { const n = e.findByName(j); if (n) n.__rest ||= { p: n.getLocalPosition().clone(), r: n.getLocalRotation().clone(), s: n.getLocalScale().clone() }; M[j] = n; } return M[j]; };
  const dat = (e, v, w, c, el, du) => { KHOP.forEach((j, i) => { const n = node(e, j); if (!n) return; const s = i < 10 && du ? du * (0.4 + i * 0.12) * Math.sin(el * 1.1 - i * 0.45) : 0; q.setFromEulerAngles(0, 0, v[i] + s); n.setLocalRotation(n.__rest.r.clone().mul(q)); });
    const g = node(e, 'v1'); g?.setLocalScale(1 - 0.10 * c, 1 + (c > 0 ? 0.13 : 0.22) * c, 1 - 0.14 * c); for (let i = 3; i < 10; i++) { const n = node(e, `n${i}`), f = cl(w - (9 - i), 0, 1); if (n) { n.enabled = true; f < 0.02 ? n.setLocalScale(0.001, 0.001, 0.001) : n.setLocalScale(1, f, 1); } } };
  const xoa = (z) => { const P = CHAPTER_SCRIPT.props; for (const k of [...ST.keys()]) if (!z || P[k].zone === z) { ST.delete(k); if (q && world.props[k]) dat(world.props[k], Array(13).fill(0), 0, 0, 0, 0); } for (const k of [...GAN.keys()]) if (!z || P[k].zone === z) GAN.delete(k); };
  world.resetAll = () => { xoa(); ra(); }; world.resetZone = (z) => { xoa(z); rz(z); };
  world.onUpdate = (el, dt) => { up?.(el, dt); const bi = world.props.bi?.findOne?.((n) => n.__move)?.__move, K = cl(bi ? bi[0] : 0, 0, 1);
    for (const [k, s] of ST) { const e = world.props[k]; if (!e?.enabled) continue; if (!q) { q = e.getRotation().clone(); V3 = e.getPosition().clone(); } s.t += dt * world.tempo; const o = s.o; let v, w = s.w, c = 0;
      if (s.kieu === 'keo') { v = doan(o.k, K); if (o.w) w = doan(o.w, K); if (o.c) c = doan(o.c, K); } else if (s.kieu === 'chuoi') { const T = o.k.at(-1)[0]; v = doan(o.k, o.lap ? s.t % T : Math.min(T, s.t)); } else v = vec(o.d);
      if (o.nuoc) w = lp(o.nuoc[0], o.nuoc[1], cl((s.t - (o.nuoc[3] || 0)) / o.nuoc[2], 0, 1)); s.w = w; c = lp(s.c || 0, c, Math.min(1, dt * 14)); s.c = c;
      const m = (o.ms ?? 700) / 1000; s.b = Math.min(1, (s.b || 0) + dt / m); if (s.tu && s.b < 1) v = v.map((x, i) => lp(s.tu[i], x, em(s.b))); s.v = v; dat(e, v, w, c, el + k.length, o.du ?? 1.5); }
    for (const [k, g] of GAN) { const e = world.props[k], n = g.n; if (!e?.enabled) continue; if (!g.p) { const M = n.getWorldTransform().clone().invert(); g.p = M.transformPoint(e.getPosition().clone()); g.r = n.getRotation().clone().invert().mul(e.getRotation()); } const p = n.getWorldTransform().transformPoint(g.p.clone()); e.setPosition(p); e.setRotation(n.getRotation().clone().mul(g.r)); } };
}
const voi = (k, kieu, o = {}) => ['call', 'voi', k, kieu, o], dangvoi = (k, d, ms = 700, o = {}) => voi(k, 'dang', { d, ms, ...o });
const song = (k) => [['flap', `${k}/taiA`, 'y', 13, 0.42], ['flap', `${k}/taiB`, 'y', -13, 0.42, 0.12], ...(k === 'bigvoi' ? [] : [['flap', `${k}/duoi`, 'x', 14, 0.5]])];
const mo = (k) => [['size', `${k}/miA`, 0.01, 0], ['size', `${k}/miB`, 0.01, 0]], chop = (k, t) => ['miA', 'miB'].flatMap((m) => [['delay', t, ['size', `${k}/${m}`, 1, 90, 0.01]], ['delay', t + 180, ['size', `${k}/${m}`, 0.01, 120, 1]]]);
const buoc = (k, a, hz = 0.8) => [['flap', `${k}/chanTA`, 'z', a, hz], ['flap', `${k}/chanSB`, 'z', a, hz, 0.1], ['flap', `${k}/chanTB`, 'z', a, hz, 0.5], ['flap', `${k}/chanSA`, 'z', a, hz, 0.6]];
// ── voi con quỳ hai chân trước, uống thẳng bằng miệng
const QUY = { than: [0, 0, -26], chanSA: [0, 0, 26], chanSB: [0, 0, 26], chanTA: [0, 0, 26], chanTB: [0, 0, 26], goiTA: [0, 0, -90], goiTB: [0, 0, -90] }, quy = [...Object.entries(QUY).map(([j, r]) => ['turn', `voicon/${j}`, r, [0, 0, 0]]), ['move', 'voicon/than', [0, -0.036, 0], [0, 0, 0]]];
const CONCAO = [44, 44, 40, 34, 27, 20, 14, 8, 4, 0, -34, -8, 0], CONDUNG = [4, 8, 10, 8, 4, 0, -6, -10, -12, -10, 0, 0, 0];
// ── mô hình khổng lồ: chỗ đứng, cỡ, và phép đổi điểm trong mô hình ra sân
const G = 7.4, GX = C - 0.95, GY = 0.14, GZ = -2.12, YA = -18, cY = Math.cos(YA * Math.PI / 180), sY = Math.sin(YA * Math.PI / 180), M = (x, y, z = 0) => [GX + G * (x * cY + z * sY), GY + G * y, GZ + G * (-x * sY + z * cY)];
const CHAU = M(0.179, 0), HAT = M(0.2410, 0.0549), GOC = M(0.2375, 0), CANH = M(0.166, 0.104);
const mau = (d = 'thang') => [['show', 'bigvoi'], ['size', 'bigvoi', 1, 0], ...mo('bigvoi'), dangvoi('bigvoi', d, 600)];
// ── Khung hình
const BANG = { target: [A + 3.45, 0.74, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const XA = { target: [A - 1.15, 0.92, -6.4], yaw: 0, pitch: 5, dist: 4.9, fov: 41, up: 0.05 };
const ME = { target: [B - 0.15, 0.78, -3.7], yaw: 0, pitch: 7, dist: 4.0, fov: 41, up: 0.04 };
const TAMF = { target: [B - 0.45, 0.98, -3.8], yaw: 0, pitch: 6, dist: 4.8, fov: 41, up: 0.07 };
const CON = { target: [B + 2.18, 0.34, -3.7], yaw: 0, pitch: 8, dist: 2.75, fov: 41, up: 0.05 };
const TO = { target: [C + 0.10, 1.14, -1.9], yaw: 0, pitch: 7, dist: 4.5, fov: 41, up: 0.03 };
const VOI = { target: [C + 0.22, 1.10, -1.8], yaw: 0, pitch: 7, dist: 4.35, fov: 41, up: 0.04 };
const KEP = { target: [C + 0.30, 1.16, -1.75], yaw: 0, pitch: 7, dist: 4.0, fov: 41, up: 0.04 };
const KHOANH = { target: [C + 1.78, 0.76, -1.6], yaw: 0, pitch: 5, dist: 2.25, fov: 41, up: 0.02 };

export const CHAPTER_SCRIPT = {
  n: 34, id: 'dongvatla-ch34', v: 1, icon: '🐘', title: 'Voi và chiếc vòi không có xương',
  lesson: 'Vòi voi không có xương, toàn cơ là cơ. Voi hút nước vào vòi rồi phun vào miệng. Nhìn lâu thêm chút, tin sẽ đúng hơn!',
  cast: [['bandon', 'Anh Bản Đôn', 1.14, { bubble: .37, bubbleY: .82 }]],
  calls: {
    voi: ({ world, now }, k, kieu, o = {}) => { chay(world); const cu = ST.get(k); if (now && kieu === 'chuoi' && !o.lap) { o = { d: o.k.at(-1)[1] }; kieu = 'dang'; } if (now) o = { ...o, ms: 1, ...(o.nuoc ? { nuoc: [o.nuoc[1], o.nuoc[1], 1] } : {}) }; ST.set(k, { kieu, o, t: 0, b: now || !cu ? 1 : 0, tu: now || !cu ? null : cu.v, w: o.nuoc ? o.nuoc[0] : o.w0 ?? cu?.w ?? 0, c: cu?.c || 0 }); },
    gan: ({ world, now }, k, ref) => { if (now) return; chay(world); GAN.set(k, { n: world.props[ref.split('/')[0]].findByName(ref.split('/')[1]) }); },
    tha: (_, k) => { GAN.delete(k); },
  },
  moods: { morning: { tint: [0.98, 0.99, 1.02], sky: ['#3f97dc', '#64b4ea', '#90cef0', '#c4e4f0', '#fff0d2'], fog: '#e4e8e0' }, day: { fog: '#dcebec' } },
  props: {
    voia: { zone: 'a', model: 'voi', scale: 7.0, at: [A - 2.0, -0.12, -7.2], rot: [0, -22, 0] },
    voib: { zone: 'b', model: 'voi', scale: 6.3, at: [B - 1.05, -0.22, -4.0], rot: [0, -14, 0] },
    voicon: { zone: 'b', scale: 4.4, at: [B + 2.62, -0.30, -3.95], rot: [0, 196, 0] },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    bigvoi: { zone: 'c', model: 'voito', scale: G, at: [GX, GY, GZ], rot: [0, YA, 0], hidden: true },
    khoanh: { zone: 'c', scale: 3.1, at: [C + 1.80, 0.14, -1.75], rot: [0, -8, 0] },
    chau: { zone: 'c', scale: 1.13, at: CHAU, hidden: true },
    goc: { zone: 'c', at: GOC, hidden: true }, dau: { zone: 'c', at: HAT, rot: [0, 62, 0], scale: 1.0, hidden: true },
    gia2: { zone: 'c', at: CANH, rot: [0, YA, 0], hidden: true }, canh: { zone: 'c', at: CANH, rot: [0, YA, 0], hidden: true },
    xo: { zone: 'c', at: [C + 0.92, 0.14, -0.95], scale: 1.25, hidden: true },
    bi: { zone: 'c', at: [C, -3, -6], scale: 0.1 },
  },
  flocks: [{ model: 'chim', at: [A + 2, 4.8, -15], r: [9, 0.6, 2], n: 6, v: 0.6, s: 1.5, kind: 'fly' }, { model: 'chim', at: [C - 1, 5.2, -15], r: [9, 0.5, 2], n: 5, v: 0.6, s: 1.5, kind: 'fly', ph: 2 }],
  butterflies: [['Vang', A - 0.2, 0.9, -0.5, 0.55, 0.8], ['Xanh', B - 3.2, 0.9, -1.3, 0.55, 0.8], ['Vang', C - 3.9, 0.95, -0.9, 0.55, 0.8]],
  scenes: [
    { id: 's1', title: 'Chiếc vòi bên kia suối', zone: 'a', light: 'morning',
      camera: { target: [A + 0.55, 1.14, -0.5], yaw: 0, pitch: 6, dist: 6.4, fov: 41 }, close: { target: [A + 0.3, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A - 0.85, z: 0.35, yaw: 14 }, com: { x: A + 0.75, z: 0.15, yaw: -12 }, doozie: { x: A + 1.5, z: 0.3, yaw: -18 }, cunkl: { x: A - 1.65, z: 0.2, yaw: 24 }, bandon: { x: A + 2.45, z: -0.45, yaw: -22 } },
      setup: [...song('voia'), ...mo('voia'), voi('voia', 'chuoi', { k: UONG, lap: true }), ['emit', 'leaves', [A, 2.8, -1.8], { loop: true, rate: 1.2, area: [4.5, 0.3, 1.2] }]],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Xe Tin Nóng lăn êm trên lá khô, vào rừng khộp Tây Nguyên. Mùa này lá vàng, lá đỏ rụng đầy lối. Anh Bản Đôn, người chăm voi, đang chờ.',
          do: [['pose', 'bandon', 'wave', [A + 1.8, 3]], ['delay', 1300, ['pose', 'com', 'wave', [A + 1.4, 2]]], ['delay', 1900, ['pose', 'doozie', 'wave', [A + 1.9, 2]]], ['delay', 2500, ['bay', 1300]]] },
        { voice: 'bandon', speaker: 'Anh Bản Đôn', text: 'Chào cả đội! Ở trạm của anh không ai cưỡi voi đâu. Mình đi bộ theo anh, đứng thật xa mà ngắm các bạn ấy nhé.',
          focus: { target: [A + 1.75, 1.02, -0.5], yaw: 0, pitch: 5, dist: 4.0, fov: 41, up: 0.04 },
          do: [['pose', 'bandon', 'wave', [A + 2.0, 3], true], ['delay', 1700, ['pose', 'com', 'cheer', [A + 1.0, 3]]], ['delay', 2600, ['pose', 'bandon', 'pointAt', [A + 1.4, 1.2], true]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Nhìn bên kia suối kìa! Bạn voi nhúng vòi xuống nước, rồi vòi cong lên... Ơ, nước đâu mất rồi?',
          focus: XA,
          do: [voi('voia', 'chuoi', { k: UONG, lap: true }), ['walk', 'doozie', [A - 0.05, 0.2], [A - 0.4, 3], 2.0], ['walk', 'cunkl', [A - 2.75, 0.45], [A - 1.6, 2], 1.6], ['delay', 1500, ['pose', 'doozie', 'pointAt', [A - 0.4, 1.8], true]], ['delay', 900, ['sfx', 'sip', 0.4]], ['delay', 3300, ['pose', 'vet', 'gasp', [A - 0.9, 3]]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tớ ngắm hẳn hai giây rồi nhé! Tin nóng đây: voi có ống hút khổng lồ, nuốt nước bằng vòi ực một cái, thẳng lên đầu!',
          focus: BANG,
          do: [['walk', 'vet', [A + 3.02, 0.05], [A + 3.3, 3], 2.8], ['walk', 'bandon', [A + 2.15, -0.75], [A + 2.7, 2], 1.3], ['walk', 'cunkl', [A + 0.75, 0.55], [A + 2.2, 3], 2.4], ['delay', 1800, ['pose', 'vet', 'pointAt', [A + 3.7, 0.9], true]], ['delay', 2000, ['kinh', 've']], ['delay', 3600, ['loa', 2600, [A + 3.1, 4]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Hai giây mà cậu còn chớp mắt mất một. Nước chạy lên đầu thì bạn voi nghĩ ra toàn bong bóng à? Mình nhìn lại đi!',
          focus: { target: [A + 2.45, 0.80, -0.3], yaw: 0, pitch: 5, dist: 3.3, fov: 41, up: 0.05 },
          do: [['walk', 'cunkl', [A + 2.08, 0.5], [A + 2.3, 4], 1.7], ['walk', 'bandon', [A + 1.30, -0.55], [A + 1.9, 3], 1.4], ['walk', 'vet', [A + 2.88, 0.42], [A + 2.7, 4], 1.4], ['delay', 1000, ['pose', 'cunkl', 'pointAt', [A + 2.6, 2.4], true]], ['delay', 2600, ['emit', 'bubbles', { at: 'vet', d: [0, 1.0, 0.1] }, { n: 7 }]], ['delay', 2700, ['xu', 1700]], ['delay', 2700, ['sfx', 'bubble', 0.6]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Anh Bản Đôn ơi, voi uống nước thế nào mới đúng ạ? Cho tụi em ra chỗ suối cạn, ngắm lâu thật lâu nhé!',
          focus: { target: [A + 0.95, 0.96, -0.4], yaw: 0, pitch: 5, dist: 3.7, fov: 41, up: 0.05 },
          do: [['walk', 'com', [A + 0.50, 0.42], [A + 0.8, 3], 1.5], ['walk', 'doozie', [A - 0.30, 0.25], [A + 0.4, 3], 1.4], ['delay', 900, ['pose', 'com', 'cheer', [A + 0.8, 3], true]], ['delay', 2400, ['pose', 'bandon', 'wave', [A + 1.2, 3]]]] },
      ] },
    { id: 's2', title: 'Vũng nước cuối mùa khô', zone: 'b', light: 'day',
      camera: { target: [B + 0.05, 1.10, -0.5], yaw: 0, pitch: 7, dist: 6.3, fov: 41 }, close: { target: [B - 0.1, 0.92, -0.5], yaw: 0, pitch: 7, dist: 4.4, fov: 41 },
      startActors: { bandon: { x: B - 2.25, z: 0.0, yaw: 25 }, vet: { x: B - 1.45, z: 0.4, yaw: 18 }, com: { x: B + 1.35, z: 0.2, yaw: -20 }, doozie: { x: B + 2.95, z: 0.3, yaw: -28 }, cunkl: { x: B + 0.45, z: 0.5, yaw: -10 } },
      setup: [...song('voib'), ...mo('voib'), ...song('voicon'), voi('voib', 'chuoi', { k: UONG, lap: true }), voi('voicon', 'dang', { d: CONDUNG, du: 4 }), ['flap', 'voicon/than', 'x', 1.6, 0.45], ['emit', 'leaves', [B, 2.8, -2.4], { loop: true, rate: 1.0, area: [4.5, 0.3, 1.2] }]],
      beats: [
        { voice: 'bandon', speaker: 'Anh Bản Đôn', text: 'Hàng rào thấp này là vạch đứng của mình, không phải để nhốt voi. Voi mẹ và voi con đi đâu tùy thích. Mình nói khẽ thôi nhé.',
          do: [['pose', 'bandon', 'pointAt', [B - 1.7, 1.5], true], ['delay', 2400, ['pose', 'bandon', 'wave', [B - 1.8, 3], true]], ['delay', 1700, ['pose', 'com', 'gasp', [B + 0.8, 3]]], ['delay', 2600, ['pose', 'vet', 'inspectGlasses', [B - 1.0, 3]]], ...chop('voib', 2200)] },
        { voice: 'com', speaker: 'Cốm', text: 'Vòi nhúng xuống, cuộn vào miệng, rồi lại nhúng xuống. Bé chạm vào vòi ba lần, đếm giúp tớ ba lượt uống nhé!',
          focus: ME, do: [dangvoi('voib', 'uong', 700), ['pose', 'com', 'pointAt', [B + 0.9, 1.6], true]],
          interactive: { type: 'tap', hint: '🐘 Chạm vòi, đếm ba lượt uống', focus: ME, settleMs: 2900, targets: [{ at: { at: 'voib/v6', d: [0.05, 0, 0.1] }, times: 3, size: 108, each: [voi('voib', 'chuoi', { k: MOT, ms: 220 }), ['sfx', 'sip', 0.5], ['delay', 950, ['emit', 'drops', { at: 'voib/ham', d: [0.24, -0.16, 0.12] }, { n: 5, area: [0.03, 0.02, 0.03] }]], ['delay', 1000, ['sfx', 'ding', 0.35]]] }], doneText: '💦 Lượt nào cũng đưa lên miệng!' } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Khoan, cho tớ hỏi! Nếu vòi là ống hút thì còn đưa lên miệng làm gì nhỉ? Hay là nước chưa hề xuống bụng?',
          focus: { target: [B - 0.75, 0.92, -0.4], yaw: 0, pitch: 6, dist: 3.6, fov: 41, up: 0.05 },
          do: [voi('voib', 'chuoi', { k: UONG, lap: true }), ['walk', 'vet', [B - 0.55, 0.5], [B - 0.4, 4], 1.5], ['walk', 'bandon', [B - 1.55, -0.05], [B - 0.8, 3], 1.3], ['delay', 900, ['pose', 'vet', 'pointAt', [B - 0.2, 2.6], true]], ['delay', 3000, ['pose', 'vet', 'gasp', [B - 0.4, 4], true]], ['delay', 3300, ['pose', 'bandon', 'cheer', [B - 1.0, 3]]]] },
        { voice: 'bandon', speaker: 'Anh Bản Đôn', text: 'Voi con chưa rành dùng vòi nên quỳ xuống, uống thẳng bằng miệng. Bé giữ nút để cả đội đứng yên, cho bạn nhỏ uống nhé!',
          focus: CON, do: [['flap', 'voicon/than', 'x', 0], voi('voicon', 'dang', { d: CONCAO, ms: 1800, du: 2 })],
          interactive: { type: 'hold', label: '🤫 Giữ để đứng yên', hint: '🐘 Giữ yên cho voi con uống', window: [0.60, 0.90], ms: 3200, focus: CON, drive: quy, early: '🙂 Bạn nhỏ chưa chạm nước, giữ thêm nhé!', late: '😮 Lâu quá mỏi rồi, mình thử lại nhé!', doneText: '💧 Ừng ực! Uống bằng miệng!',
            onDone: [...quy.map(([op, ref, to]) => [op, ref, to, 700, to.map((x) => x * 0.76)]), ['delay', 500, ['sfx', 'sip', 0.6]], ['delay', 700, ['emit', 'ring', [B + 1.95, -0.08, -3.72], { n: 2 }]], ['delay', 900, ['emit', 'drops', [B + 1.95, 0.02, -3.65], { n: 6, area: [0.05, 0.02, 0.04] }]]] } },
        { voice: 'doozie', speaker: 'Doozie', text: 'Uống xong, voi mẹ hốt đất rắc lên lưng! Anh Bản Đôn bảo lớp đất che nắng, lại đỡ côn trùng cắn. Kem chống nắng nhà voi đó!',
          focus: TAMF,
          do: [...quy.map(([op, ref, to]) => [op, ref, to.map(() => 0), 1500, to]), voi('voicon', 'dang', { d: CONDUNG, ms: 1500, du: 4 }), ['walk', 'doozie', [B + 2.15, 0.45], [B + 1.6, 3], 1.4], ['walk', 'cunkl', [B + 0.6, 0.6], [B + 0.3, 3], 1.2], ['walk', 'vet', [B - 1.35, 0.45], [B - 0.8, 3], 1.4], ['walk', 'bandon', [B - 2.3, 0.0], [B - 1.4, 3], 1.4],
            dangvoi('voib', 'nghi', 700), ['turn', 'voib', [0, -18, 0], 1300], ...buoc('voib', 9), ...buoc('voib', 0).map((c) => ['delay', 1500, c]), ['delay', 1600, voi('voib', 'chuoi', { k: TAMDAT, ms: 300 })], ['delay', 2600, ['emit', 'sand', { at: 'voib/v10', d: [0, 0, 0] }, { n: 8, area: [0.08, 0.02, 0.08] }]], ['delay', 4200, ['emit', 'dust', { at: 'voib/v10', d: [0, 0.02, 0] }, { ms: 1000, rate: 34, area: [0.30, 0.06, 0.16] }]], ['delay', 4200, ['emit', 'sand', { at: 'voib/v10', d: [-0.1, 0.02, 0] }, { ms: 900, rate: 26, area: [0.26, 0.04, 0.14] }]], ['delay', 4200, ['sfx', 'whoosh', 0.5]], ['delay', 2200, ['pose', 'doozie', 'pointAt', [B + 1.6, 2.0], true]], ['delay', 4500, ['pose', 'com', 'gasp', [B + 0.9, 3]]], ['delay', 5200, ['pose', 'doozie', 'cheer', [B + 1.7, 3], true]], ['delay', 6600, ['focus', null]]] },
      ] },
    { id: 's3', title: 'Bên trong chiếc vòi', zone: 'c', light: 'golden',
      camera: { target: [C + 0.05, 1.26, -0.6], yaw: 0, pitch: 6, dist: 6.5, fov: 41 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 6, dist: 4.5, fov: 41 },
      startActors: { vet: { x: C - 2.55, z: 0.25, yaw: 20 }, doozie: { x: C - 1.75, z: 0.5, yaw: 15 }, com: { x: C - 3.35, z: 0.45, yaw: 25 }, bandon: { x: C + 2.65, z: 0.05, yaw: -25 }, cunkl: { x: C + 3.35, z: 0.5, yaw: -32 } },
      setup: [...song('bigvoi'), ...mo('bigvoi'), dangvoi('bigvoi', 'thang', 0), ...['mui', 'doc', 'hoa'].map((n) => ['size', `khoanh/${n}`, 0.001, 0]), ['emit', 'leaves', [C, 3.0, -2.2], { loop: true, rate: 0.8, area: [4.5, 0.3, 0.8] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Muốn biết nước dừng ở đâu thì phải soi! Ống Nhòm Soi Kỹ ơi, đầu voi to lên nào! Quác, to lên nữa!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 2.1, 3]], ['delay', 1300, ['loa', 2400, [C - 2.1, 4]]], ['delay', 2500, ['size', 'bigvoi', 1, 1500, 0.05]], ['delay', 2490, ['show', 'bigvoi']], ['delay', 2450, ['sfx', 'whoosh']], ['delay', 3700, ['fx', { at: 'be', d: [-0.2, 1.4, 0.4] }]], ['delay', 3900, ['pose', 'doozie', 'gasp', [C - 1.3, 3]]], ['delay', 4000, ['pose', 'com', 'gasp', [C - 2.6, 3]]], ...chop('bigvoi', 5000)] },
        { voice: 'bandon', speaker: 'Anh Bản Đôn', text: 'Vòi là mũi với môi trên dính liền làm một. Đây là khoanh vòi mẫu, phóng thật to. Bé rê ống nhòm xem bên trong có gì nhé!',
          focus: KHOANH, do: [...mau(), ['pose', 'bandon', 'pointAt', [C + 2.4, 1.6], true]],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm tìm ba thứ', focus: KHOANH, from: [C + 0.95, 0.55, -1.3], targets: [{ at: { at: 'khoanh', d: [-0.095, 0.62, 0.14] }, label: 'Lỗ mũi', do: [['size', 'khoanh/mui', 1, 300, 0.6], ['sfx', 'ding', 0.4]] }, { at: { at: 'khoanh', d: [0.0, 0.925, 0.14] }, label: 'Cơ dọc', do: [['size', 'khoanh/doc', 1, 300, 0.6], ['sfx', 'ding', 0.4]] }, { at: { at: 'khoanh', d: [0.225, 0.62, 0.14] }, label: 'Cơ nan hoa', do: [['size', 'khoanh/hoa', 1, 300, 0.6], ['sfx', 'ding', 0.4]] }], doneText: '🔍 Đủ rồi! Chẳng có khúc xương nào!' } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, tớ tìm mãi chẳng thấy khúc xương nào! Chỉ toàn cơ, hàng chục nghìn bó nhỏ xíu. Thế thì vòi cử động kiểu gì nhỉ?',
          focus: { target: [C + 2.05, 0.86, -0.5], yaw: 0, pitch: 5, dist: 3.5, fov: 41, up: 0.05 },
          do: [...mau(), ...['mui', 'doc', 'hoa'].map((n) => ['size', `khoanh/${n}`, 1, 0]), ['walk', 'cunkl', [C + 2.55, 0.55], [C + 2.3, 4], 1.5], ['walk', 'bandon', [C + 3.05, -0.05], [C + 2.4, 3], 1.4], ['delay', 1300, ['pose', 'cunkl', 'inspectGlasses', [C + 2.3, 4], true]], ['delay', 3600, ['pose', 'cunkl', 'gasp', [C + 2.3, 4], true]]] },
        { voice: 'bandon', speaker: 'Anh Bản Đôn', text: 'Cơ dọc co lại thì vòi ngắn đi. Cơ nan hoa siết vào thì vòi thon dài ra. Bé vuốt qua vuốt lại cho vòi tập thể dục nào!',
          focus: VOI, do: [...mau(), ['move', 'bi/k', [0, 0, 0], 0], voi('bigvoi', 'keo', { ...TAP, ms: 500, du: 0.6 })],
          interactive: { type: 'swipe', hint: '💪 Vuốt cho vòi co duỗi', at: { at: 'bigvoi/v6', d: [0, 0, 0.15] }, size: 200, need: 1700, helpMs: 5200, focus: VOI, drive: [['move', 'bi/k', [1, 0, 0], [0, 0, 0]]], during: [['sfx', 'whoosh', 0.25]], duringMs: 700, steps: [{ at: 0.12, hint: '⬆️ Cơ dọc co: vòi ngắn lại', do: [['size', 'khoanh/doc', 1, 0], ['size', 'khoanh/hoa', 0.001, 0], ['size', 'khoanh/mui', 0.001, 0]] }, { at: 0.38, hint: '⬇️ Nan hoa siết: vòi dài ra', do: [['size', 'khoanh/doc', 0.001, 0], ['size', 'khoanh/hoa', 1, 0]] }, { at: 0.63, hint: '⬆️ Ngắn lại lần nữa', do: [['size', 'khoanh/doc', 1, 0], ['size', 'khoanh/hoa', 0.001, 0]] }, { at: 0.86, hint: '⬇️ Rồi vươn dài ra', do: [['size', 'khoanh/doc', 0.001, 0], ['size', 'khoanh/hoa', 1, 0]] }], doneText: '💪 Không xương mà khỏe ghê!', onDone: [['delay', 900, voi('bigvoi', 'chuoi', { k: [[0, 'thang'], [1.0, 'vung'], [2.2, 'vung'], [3.2, 'thang']], ms: 500 })], ['delay', 1500, ['sfx', 'honk', 0.3]], ...chop('bigvoi', 1600)] } },
        { voice: 'com', speaker: 'Cốm', text: 'Giờ xem nước đi đâu nhé! Vòi mẫu có ô cửa để nhìn vào. Bé kéo thanh cho voi nhúng vòi, hút nước rồi đưa lên miệng.',
          focus: VOI, do: [...mau('cho'), ['show', 'chau'], ['move', 'chau/nuoc', [0, 0, 0], 0], ['move', 'bi/k', [0, 0, 0], 0], voi('bigvoi', 'keo', { ...HUT, ms: 500, du: 0.4, w0: 0 })],
          interactive: { type: 'slider', hint: '💧 Kéo cho voi hút nước', from: '💧', to: '👄', focus: VOI, drive: [['move', 'bi/k', [1, 0, 0], [0, 0, 0]]], steps: [{ at: 0.16, hint: '🌊 Nước dâng trong vòi kìa', do: [['sfx', 'sip', 0.6], ['move', 'chau/nuoc', [0, -0.07, 0], 1200]] }, { at: 0.56, hint: '✋ Nước dừng ở đây, chưa lên đầu', do: [['sfx', 'pop', 0.5]] }, { at: 0.74, hint: '👄 Cuộn vòi vào miệng nào' }], goal: 0.97, doneText: '💦 Phù! Phun vào miệng rồi mới nuốt!',
            onDone: [voi('bigvoi', 'dang', { d: 'mieng', ms: 300, du: 0.4, nuoc: [7, 0, 1900, 0.4] }), ['delay', 450, ['emit', 'spray', { at: 'bigvoi/ham', d: [0.30, -0.12, 0.10] }, { ms: 1700, rate: 9, area: [0.03, 0.02, 0.03] }]], ['delay', 450, ['emit', 'drops', { at: 'bigvoi/ham', d: [0.26, -0.20, 0.14] }, { ms: 1700, rate: 7, area: [0.05, 0.02, 0.03] }]], ['delay', 500, ['emit', 'splash', { at: 'bigvoi/ham', d: [0.30, -0.10, 0.14] }, { n: 9, area: [0.03, 0.02, 0.03] }]], ['delay', 450, ['sfx', 'splash', 0.5]], ['delay', 2500, ['sfx', 'pop', 0.5]], ['delay', 2700, ['fx', { at: 'bigvoi/dau', d: [0.2, 0.3, 0.3] }]], ...chop('bigvoi', 2500)] } },
        { voice: 'bandon', speaker: 'Anh Bản Đôn', text: 'Đầu vòi voi châu Á có một ngón. Hạt nhỏ thì ngón ấn xuống môi dưới mà kẹp, cành to thì cuốn quanh. Bé chạm từng món cho vòi mẫu thử nhé!',
          focus: KEP, do: [['hide', 'chau'], ...mau('cho'), voi('bigvoi', 'dang', { d: 'cho', ms: 700, du: 0.5, nuoc: [0, 0, 1] }), ...['goc', 'dau', 'gia2', 'canh'].flatMap((p) => [['call', 'tha', p], ['show', p]]), ['put', 'dau', HAT, [0, 62, 0], 0], ['put', 'canh', CANH, [0, YA, 0], 0]],
          interactive: { type: 'tap', seq: true, hint: '☝️ Chạm hạt đậu, rồi chạm cành cây', focus: KEP, settleMs: 3600, targets: [
            { at: 'dau', size: 78, do: [dangvoi('bigvoi', 'kep', 800, { du: 0 }), ['delay', 900, ['turn', 'bigvoi/ngon', [0, 0, 0], 0]], ['delay', 1000, voi('bigvoi', 'dang', { d: [...DANG.kep, 0, -24], ms: 300, du: 0 })], ['delay', 1250, ['sfx', 'pop', 0.6]], ['delay', 1380, ['call', 'gan', 'dau', 'bigvoi/v10']], ['delay', 1450, dangvoi('bigvoi', 'kepcao', 900, { du: 0 })], ['delay', 2300, ['emit', 'star', { at: 'dau', d: [0, 0.05, 0.1] }, { n: 5 }]]] },
            { at: { at: 'gia2', d: [0.05, 0, 0.30] }, size: 104, do: [['call', 'tha', 'dau'], ['put', 'dau', HAT, [0, 62, 0], 500, 0.05], dangvoi('bigvoi', 'cho', 700, { du: 0 }), ['delay', 750, dangvoi('bigvoi', 'mooc', 700, { du: 0 })], ['delay', 1500, dangvoi('bigvoi', 'cuon', 800, { du: 0 })], ['delay', 2300, ['sfx', 'step', 0.6]], ['delay', 2400, ['call', 'gan', 'canh', 'bigvoi/v9']], ['delay', 2480, dangvoi('bigvoi', 'nang', 1000, { du: 0 })], ['delay', 3300, ['emit', 'leaves', { at: 'canh', d: [0, 0.1, 0.3] }, { n: 7 }]]] }], doneText: '👌 Vừa khéo vừa khỏe!', onDone: [['fx', { at: 'canh', d: [0, 0.2, 0.3] }], ...chop('bigvoi', 400)] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Hóa ra nước dừng trong vòi, chừng bảy tám lít, gần đầy một xô nhỏ, rồi mới phun vào miệng. Đâu phải ống hút! Đính chính, đính chính!',
          focus: { target: [C + 0.05, 1.10, -0.6], yaw: 0, pitch: 6, dist: 5.4, fov: 41, up: 0.06 },
          do: [...['goc', 'dau', 'gia2', 'canh'].flatMap((p) => [['call', 'tha', p], ['hide', p]]), ...mau('nghi'), ['show', 'xo'], ['size', 'xo', 1, 500, 0.1], ['sfx', 'pop', 0.5], ['walk', 'vet', [C - 0.35, 0.50], [C - 0.1, 4], 1.9], ['walk', 'doozie', [C - 1.25, 0.45], [C - 0.7, 3], 1.4], ['walk', 'com', [C - 2.05, 0.40], [C - 1.2, 3], 1.4], ['walk', 'cunkl', [C + 1.65, 0.50], [C + 1.0, 3], 1.4], ['walk', 'bandon', [C + 2.60, 0.0], [C + 1.6, 3], 1.2], ['delay', 1500, ['pose', 'vet', 'pointAt', [C + 0.3, 2.2], true]], ['delay', 3700, ['xu', 1100]], ['delay', 4800, ['loa', 2400, [C - 0.1, 4]]], ['delay', 5200, ['pose', 'doozie', 'clap', [C - 0.8, 4]]], ['delay', 5300, ['pose', 'com', 'clap', [C - 1.4, 4]]], ...chop('bigvoi', 2500)] },
      ] },
    { id: 's4', title: 'Bản tin nhìn thật lâu', zone: 'a', light: 'golden',
      camera: { target: [A + 1.55, 1.12, -0.5], yaw: 0, pitch: 6, dist: 6.1, fov: 41 }, close: { target: [A + 1.7, 0.84, -0.4], yaw: 0, pitch: 6, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.95, z: 0.2, yaw: 10 }, com: { x: A + 2.1, z: 0.1, yaw: 12 }, cunkl: { x: A + 1.35, z: 0.45, yaw: 16 }, doozie: { x: A + 0.4, z: 0.3, yaw: 22 }, bandon: { x: A - 0.4, z: -0.05, yaw: 24 } },
      setup: [...song('voia'), ...mo('voia'), voi('voia', 'chuoi', { k: UONG, lap: true }), ['emit', 'leaves', [A, 2.8, -1.8], { loop: true, rate: 1.2, area: [4.5, 0.3, 1.2] }]],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tớ nhìn hai giây mà kể như nhìn cả ngày. Bé vuốt miếng lau, xóa cái ống hút giúp tớ nhé!',
          do: [['pose', 'vet', 'pointAt', [A + 3.7, 0.9], true], ['delay', 800, ['pose', 'com', 'cheer', [A + 2.4, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Bản tin nhìn thật lâu đây!', onDone: [['pose', 'vet', 'cheer', [A + 3.0, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít còn một khúc sai. Bé nhớ xem nước đi đâu sau khi vào vòi, rồi sửa lại nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A + 2.4, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào khúc sai trong tin', words: ['Voi hút nước', 'đầy vòi', 'rồi nuốt bằng vòi'], wrongPart: 2, options: ['rồi phun vào miệng', 'rồi cất lên đầu'], answer: 0, wrong: '🤔 Nhớ ô cửa trên chiếc vòi mẫu nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'bandon', speaker: 'Anh Bản Đôn', text: 'Voi nhà ở Đắk Lắk chỉ còn mấy chục con, quý lắm. Ngày trước anh dắt voi chở khách. Giờ anh theo ngắm voi khỏe mạnh, vui hơn nhiều.',
          focus: { target: [A + 0.15, 1.06, -0.5], yaw: 0, pitch: 5, dist: 3.9, fov: 41, up: 0.05 },
          do: [['walk', 'bandon', [A - 0.05, -0.2], [A + 0.2, 3], 1.4], ['walk', 'doozie', [A + 0.75, 0.35], [A + 0.4, 3], 1.4], ['delay', 1000, ['pose', 'bandon', 'wave', [A + 0.2, 3], true]], ['delay', 3600, ['pose', 'bandon', 'cheer', [A + 0.2, 3], true]], ['delay', 3900, ['pose', 'doozie', 'cheer', [A + 0.6, 3]]], ['delay', 2500, ['emit', 'hearts', { at: 'bandon', d: [0.2, 1.2, 0.1] }, { n: 4 }]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Đố bé: đi rừng gặp voi, mình làm sao để voi vui mà mình cũng an toàn?',
          do: [['walk', 'cunkl', [A + 1.45, 0.6], [A + 1.5, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A + 1.5, 4], true]]],
          interactive: { type: 'pick', hint: '🐘 Gặp voi trong rừng thì sao?', options: ['Chạy lại sờ vòi', 'Đứng xa, theo người dẫn'], answer: 1, wrong: '🤔 Voi cần khoảng trống rộng lắm, chọn lại nhé!', doneText: '👀 Ngắm từ xa, đi cùng người dẫn!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.5, 4]], ['pose', 'vet', 'cheer', [A + 3.0, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Thẻ Siêu Lạ số ba mươi tư đang lấp ló sau chiếc lá vàng. Bé giải hai câu đố nhé!',
          do: [['pose', 'com', 'cheer', [A + 2.1, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Voi uống nước thế nào?', options: ['Nuốt thẳng bằng vòi', 'Hút vào vòi rồi phun vào miệng', 'Dùng một chiếc cốc'], answer: 1, praise: 'Đúng rồi! Hút vào vòi rồi phun vào miệng.', hint: 'Nhớ lúc bé kéo thanh cho nước dâng nhé!' },
            { q: 'Trong vòi voi có gì?', options: ['Rất nhiều xương', 'Lò xo bằng sắt', 'Rất nhiều cơ, không có xương'], answer: 2, praise: 'Chính xác! Toàn cơ là cơ, chẳng có xương.', hint: 'Nhớ khoanh vòi mà Cún tìm mãi nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Có thẻ rồi! Suỵt, nghe gì không? Tiếng sột soạt trong rừng đêm: một quả thông biết lăn! Lần này tớ sẽ nhìn thật kỹ đã.',
          do: [['walk', 'vet', [A + 0.75, 0.68], [A + 0.9, 4], 2.4], ['walk', 'doozie', [A - 0.05, 0.4], [A + 0.4, 3], 1.4], ['walk', 'bandon', [A - 0.85, -0.05], [A + 0.2, 3], 1.4], ['walk', 'cunkl', [A + 1.6, 0.45], [A + 1.2, 4], 1.2], ['delay', 1800, ['pose', 'vet', 'gasp', [A + 0.9, 4], true]], ['delay', 3000, ['pose', 'vet', 'inspectGlasses', [A + 0.9, 4], true]], ['delay', 3600, ['pose', 'doozie', 'gasp', [A + 0.2, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
