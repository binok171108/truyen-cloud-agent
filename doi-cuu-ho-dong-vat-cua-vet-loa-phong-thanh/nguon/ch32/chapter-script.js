// Chương 32 · Bọ hung nhìn sao để đi thẳng (chống tay trước, chân sau đẩy viên phân, đi giật lùi; nhớ dải sáng Ngân Hà nằm bên nào để giữ đường thẳng). Nguồn: facts/ch32.md
// Ba khu trên một lối đất: a trại ngắm sao (x -12,5) · b sân cát thử đường đi (x 0) · c sân đá la bàn sao (x 12,5)
const A = -12.5, B = 0, C = 12.5;
// ── TRỜI SAO: tấm Dải Ngân Hà lớn (textures/nganha.webp) cộng sáng lên nền trời; độ sáng đi theo giá trị `stars` của ánh sáng đang dùng, nên mây che hay đèn sáng là dải sao tự nhạt đi
const TROI = { y0: -30, w: 292, h: 116, z: -130 };
function moTroi(world) {
  if (world.__troi) return; const T = world.__troi = { bay: -1 }, app = pc.Application.getApplication(), dev = app.graphicsDevice, C1 = (v) => new pc.Color(v, v, v);
  const mat = (o) => { const m = new pc.StandardMaterial(); Object.assign(m, { useLighting: false, useFog: false, diffuse: C1(0), emissive: C1(1), blendType: pc.BLEND_ADDITIVE, depthWrite: false, cull: pc.CULLFACE_NONE }, o); m.__unlit = true; m.update(); return m; };
  const put = (n, mesh, m) => { const mi = new pc.MeshInstance(mesh, m), e = new pc.Entity(n); mi.cull = false; e.addComponent('render', { meshInstances: [mi], castShadows: false, receiveShadows: false }); world.root.addChild(e); e.enabled = false; return e; };
  const w = TROI.w / 2, h = TROI.h, img = new Image();
  const m2 = mat({}), sb = put('SaoBang', pc.createMesh(dev, [0, 0, 0, 13, 4.5, 0, 12.7, 4.9, 0], { indices: [0, 1, 2] }), m2);
  img.onload = () => { const t = new pc.Texture(dev, { width: img.width, height: img.height, format: pc.PIXELFORMAT_SRGBA8 ?? pc.PIXELFORMAT_RGBA8, mipmaps: true, addressU: pc.ADDRESS_CLAMP_TO_EDGE, addressV: pc.ADDRESS_CLAMP_TO_EDGE }); t.anisotropy = 4; t.setSource(img); T.m = mat({ emissiveMap: t }); T.e = put('NganHa', pc.createMesh(dev, [-w, 0, 0, w, 0, 0, w, h, 0, -w, h, 0], { uvs: [0, 0, 1, 0, 1, 1, 0, 1], indices: [0, 1, 2, 0, 2, 3] }), T.m); };
  img.src = new URL('./textures/nganha.webp?v=1', import.meta.url).href;
  const up = world.onUpdate; world.onUpdate = (el, dt) => { up?.(el, dt);
    const S = T.s ||= app.root.findByName('Stars'), cam = T.c ||= app.root.findByName('MainCamera'), k = S?.enabled ? S.render.meshInstances[0].material.opacity : 0, x = cam ? cam.getPosition().x : 0;
    if (T.e) { T.e.enabled = k > 0.02; if (T.e.enabled) { T.e.setPosition(x, TROI.y0, TROI.z); const g = Math.min(1, k) * (0.97 + 0.03 * Math.sin(el * 0.9)); T.m.emissive = C1(g); T.m.update(); } }
    if (T.bay >= 0) { T.bay += dt / 1.1; const u = T.bay; sb.enabled = u < 1 && k > 0.4; if (u >= 1) { T.bay = -1; sb.enabled = false; } else { sb.setPosition(x + 26 - 66 * u, 36 - 20 * u, TROI.z + 2); m2.emissive = C1(Math.sin(Math.PI * u)); m2.update(); } } };
}
// ── BỌ HUNG: bước chân (chỉ nhấc ra khỏi viên phân, không lún vào), đầu và râu nhúc nhích
const buoc = (k, hz = 1.5, a = 5) => [['A', 0], ['B', 0.5]].flatMap(([s, p]) => [['turn', `${k}/s${s}`, [0, 0, -a], 0], ['turn', `${k}/g${s}`, [0, 0, -a], 0], ['flap', `${k}/s${s}`, 'z', a, hz, p], ['flap', `${k}/g${s}`, 'z', a, hz, p + 0.5], ['flap', `${k}/t${s}`, 'z', a, hz, p + 0.25]]);
const song = (k, ph = 0) => [['flap', `${k}/rauA`, 'z', 13, 0.55, ph], ['flap', `${k}/rauB`, 'z', 13, 0.5, ph + 0.4], ['flap', `${k}/dau`, 'y', 7, 0.22, ph], ['bob', `${k}/than`, [0, 0.0022, 0], 0.4, ph]];
// ── đường đi trên sân cát
const SX = B + 0.10, SZ = -2.05, KS = 0.85, YS = 0.026, DX0 = B + 1.42, DX1 = B - 1.10, ZT = SZ + 0.25, R = 0.165;
const LANG = [[0, 0], [-0.34, 0.20], [-0.62, -0.02], [-0.38, -0.36], [0.06, -0.34], [0.26, 0.02], [0.02, 0.36], [0.46, 0.48], [0.86, 0.20], [0.72, -0.24]].map(([x, z]) => [SX + x, YS, SZ - 0.05 + z]);   // mây che: đi lòng vòng
const VONG = Array.from({ length: 9 }, (_, i) => `vong/v${i + 1}`), DAI = (DX0 - DX1) / 2.04, LAN = (DX0 - DX1) / (R * KS) * 57.3;
const lanDen = (k) => [['path', 'bob', [[DX0 + (DX1 - DX0) * k, YS, ZT], [DX0 + (DX1 - DX0) * k - 0.001, YS, ZT]], 10, { face: false }], ['show', 'thang'], ['size', 'thang/vet', [Math.max(0.01, DAI * k), 1, 1], 0]];
// ── Khung hình
const BANG = { target: [A + 3.1, 0.72, -0.5], yaw: 0, pitch: 5, dist: 2.9, fov: 40, up: 0.05 };
const SAN = { target: [SX - 0.02, 0.44, -1.85], yaw: 0, pitch: 16, dist: 3.4, fov: 41, up: 0.04 };
const SAN2 = { target: [SX + 0.1, 1.22, -2.0], yaw: 0, pitch: 7, dist: 4.2, fov: 52, up: 0.02 };
const NGAN = (x, y = 1.8, d = 6.0) => ({ target: [x, y, -0.6], yaw: 0, pitch: -2, dist: d, fov: 51, up: 0.02 });   // ngước lên trời, mọi người nhỏ phía dưới
const ZC = -1.95, YC = 0.172, G = 3.6;
const TO = { target: [C - 0.05, 1.02, -1.75], yaw: 0, pitch: 2, dist: 3.5, fov: 42, up: 0.03 };
const TOD = { target: [C + 0.42, 1.26, -1.75], yaw: 0, pitch: 0, dist: 4.4, fov: 42, up: 0.02 };
const HO = { target: [C, 0.78, -1.75], yaw: 0, pitch: 8, dist: 3.3, fov: 42, up: 0.03 };
const DEN = [['den1', A - 1.72, -1.55], ['den2', A + 0.10, -1.42], ['den3', A + 2.66, -1.50]];
const batDen = DEN.flatMap(([k]) => [['show', `${k}/glassyquang`], ['glow', `${k}/bong`, 1, 0]]), tatDen = DEN.flatMap(([k]) => [['hide', `${k}/glassyquang`], ['glow', `${k}/bong`, 0, 0]]);
const DO = [['hold', 'saodem', 'dendo'], ['show', 'dendo'], ['glow', 'dendo/chup', 0.8, 0, 0, '#ff6a3c']];
const xongHo = [['hide', 'vien'], ['hide', 'bodan']];
export const CHAPTER_SCRIPT = {
  n: 32, id: 'dongvatla-ch32', v: 1, icon: '🌌', title: 'Bọ hung nhìn sao để đi thẳng',
  lesson: 'Bọ hung nhớ Dải Ngân Hà sáng bên nào để lăn viên phân đi thẳng. Đèn ngoài sân không ai dùng thì mình tắt nhé!',
  cast: [['saodem', 'Chú Sao Đêm', 1.15]],
  calls: { troi: ({ world }) => moTroi(world), saobang: ({ world, now }) => { if (!now && world.__troi) world.__troi.bay = 0; } },
  moods: {
    dusk: { tint: [0.86, 0.84, 1.02], sun: '#ffe0d0', ambient: [0.19, 0.18, 0.26], fog: '#a4a4dc', fs: 34, fe: 110, sky: ['#223c84', '#3454a4', '#5c70c0', '#a48cc4', '#ffb090'], cloud: ['#e8b8cc', '#8c84bc', 0.35], glow: 1, stars: 0.5, orb: 0 },
    night: { tint: [0.76, 0.83, 1.06], sun: '#e4eaff', k: 1.04, ambient: [0.19, 0.21, 0.33], clear: [0.12, 0.2, 0.44], exposure: 1.04, fog: '#4c6cb4', fs: 34, fe: 130, glow: 1, sky: ['#142a66', '#1a3478', '#24428c', '#345aa4', '#5478bc'], cloud: ['#5a78b8', '#33589c', 0], stars: 1, orb: 0 },
    cloudy: { tint: [0.70, 0.77, 0.98], sun: '#dfe6fb', k: 1.0, ambient: [0.19, 0.21, 0.31], clear: [0.2, 0.26, 0.42], exposure: 1.03, fog: '#5a70a4', fs: 30, fe: 110, glow: 1, sky: ['#38507e', '#3e5888', '#486494', '#5872a0', '#6c84ac'], cloud: ['#a0b0d4', '#6078a8', 1], stars: 0, orb: 0 },
    nang: { tint: [0.90, 0.87, 0.98], sun: '#fff0d8', k: 1.06, ambient: [0.20, 0.19, 0.26], clear: [0.4, 0.44, 0.62], exposure: 1.02, fog: '#a8a0bc', fs: 32, fe: 110, glow: 1, sky: ['#4a5c96', '#5c6ca2', '#7a80ac', '#a898ac', '#e4b898'], cloud: ['#b0a8c4', '#7c80a8', 0.25], stars: 0.05, orb: 0 },
    dawn: { stars: 0, glow: 0.5, exposure: 1.0 },
  },
  props: {
    dendo: { zone: 'a', first: true, at: [A + 1.45, 0.4, -2.9], scale: 1.45, hidden: true, hold: { socket: 'R', offset: [0, 0.01, 0.03] } },
    boa: { zone: 'a', model: 'boday', at: [A + 3.4, 0.012, 0.95], scale: 1.0, hidden: true },
    ...Object.fromEntries(DEN.map(([k, x, z]) => [k, { zone: 'a', model: 'densan', at: [x, 0, z], scale: 1, off: ['glassyquang'] }])),
    thiep: { zone: 'a', at: [A + 0.2, 0.7, 0.3], scale: 1.9, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.03, 0.36] } },
    dong: { zone: 'b', model: 'dongphan', at: 'dong', scale: 1.35 },
    bob: { zone: 'b', model: 'boday', at: [DX0, YS, ZT], scale: KS },
    bobc: { zone: 'b', model: 'boday', at: LANG[0], rot: [0, 0, 0], scale: KS, hidden: true },
    bo2: { zone: 'b', model: 'bodi', at: [B + 2.30, 0.012, -2.02], rot: [0, 52, 0], scale: 0.85 }, bo3: { zone: 'b', model: 'bodi', at: [B + 3.28, 0.012, -2.12], rot: [0, 130, 0], scale: 0.8 },
    thang: { zone: 'b', model: 'vetthang', at: [DX0 - 0.2 * KS, YS, ZT], hidden: true }, vong: { zone: 'b', model: 'vetvong', at: LANG[0], hidden: true, off: ['v1', 'v2', 'v3', 'v4', 'v5', 'v6', 'v7', 'v8', 'v9'] },
    nhom: { zone: 'c', at: 'nhom', rot: [0, 150, 0] },
    bigday: { zone: 'c', model: 'boday', at: [C + 0.22, YC, ZC], rot: [0, -20, 0], scale: G, hidden: true },
    bigdung: { zone: 'c', model: 'bodung', at: [C - 0.35, YC, ZC], rot: [0, -24, 0], scale: G, hidden: true },
    mat: { zone: 'c', at: [C + 1.12, 1.86, -1.75], scale: 0.95, hidden: true },
    khoidat: { zone: 'c', at: [C, YC, ZC], scale: 1.05, hidden: true, off: ['lap', 'mun', 're', 'co'] },
    vien: { zone: 'c', at: [C - 0.72, YC + 1.0, ZC], scale: 1.05, hidden: true }, bodan: { zone: 'c', model: 'bodi', at: [C + 0.62, YC + 0.842, ZC], rot: [0, 180, 0], scale: 1.05, hidden: true },
  },
  dress: [],   // đêm đồng cỏ: không chậu hoa, không bướm
  butterflies: [],
  scenes: [
    { id: 's1', title: 'Trại ngắm sao lên đèn đỏ', zone: 'a', light: 'dusk',
      camera: { target: [A + 0.75, 1.36, -0.5], yaw: 0, pitch: 3, dist: 6.4, fov: 42 }, close: { target: [A + 0.5, 0.9, -0.4], yaw: 0, pitch: 4, dist: 4.4, fov: 41 },
      startActors: { cunkl: { x: A - 1.35, z: 0.4, yaw: 22 }, vet: { x: A - 0.55, z: 0.1, yaw: 12 }, com: { x: A + 0.35, z: 0.1, yaw: -8 }, doozie: { x: A + 1.2, z: 0.0, yaw: -16 }, saodem: { x: A + 2.1, z: -0.4, yaw: -20 } },
      setup: [['call', 'troi'], ...DO, ...song('boa'), ...buoc('boa', 2.2)],
      beats: [
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Bim bim! Xe Tin Nóng lăn qua đồng cỏ khô ở Nam Phi, đỗ bên trại ngắm sao. Chú Sao Đêm xách đèn đỏ mờ ra đón, cho mắt quen bóng tối.',
          do: [['pose', 'saodem', 'wave', [A + 1.6, 3]], ['delay', 1300, ['pose', 'com', 'wave', [A + 1.0, 2]]], ['delay', 1900, ['pose', 'doozie', 'wave', [A + 1.5, 2]]], ['delay', 2400, ['bay', 1300]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Ôi, dưới đất kìa! Một bạn đen bóng bé tí đang đẩy viên tròn to hơn cả người bạn ấy!',
          focus: { target: [A + 0.55, 0.62, 0.0], yaw: 0, pitch: 7, dist: 3.7, fov: 41, up: 0.05 },
          do: [['walk', 'doozie', [A + 1.35, 0.1], [A + 0.9, 2], 1.4], ['path', 'boa', [[A + 2.35, 0.012, 0.95], [A - 0.45, 0.012, 0.95]], 7600, { face: false, ease: false }], ['turn', 'boa/bong', [0, 0, 972], 7600, [0, 0, 0]], ['delay', 900, ['pose', 'doozie', 'pointAt', [A + 1.0, 1.9], true]], ['delay', 1500, ['pose', 'com', 'gasp', [A + 0.6, 3]]], ['delay', 2100, ['pose', 'vet', 'inspectGlasses', [A - 0.2, 3]]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Tin nóng đây! Có cầu thủ tí hon tập đá bóng dưới trời sao! Lần này tớ cầm đúng đầu ống nhòm rồi nhé, viết lên Bảng Tin thôi!',
          focus: BANG,
          do: [['hide', 'boa'], ['walk', 'vet', [A + 2.62, 0.05], [A + 2.9, 3], 2.6], ['walk', 'saodem', [A + 1.55, -0.55], [A + 2.2, 2], 1.3], ['walk', 'cunkl', [A - 0.2, 0.55], [A + 1.5, 3], 1.8], ['delay', 1900, ['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true]], ['delay', 2100, ['kinh', 've']], ['delay', 3700, ['loa', 2600, [A + 2.7, 4]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Ơ, lại có bưu thiếp của Thính Giả Số Một! Trong thiếp chỉ viết một câu: Bạn đã thử lại lần nữa chưa?',
          focus: { target: [A + 0.45, 0.76, 0.0], yaw: 0, pitch: 3, dist: 2.9, fov: 41, up: 0.06 },
          do: [['hold', 'com', 'thiep'], ['delay', 300, ['pose', 'com', 'holdShow', [A + 0.45, 4], true]], ['delay', 800, ['emit', 'sparkle', 'thiep', { n: 6 }]], ['delay', 500, ['sfx', 'ding', 0.6]], ['walk', 'doozie', [A + 1.2, 0.1], [A + 0.8, 3], 1.4], ['delay', 4200, ['pose', 'doozie', 'gasp', [A + 0.9, 3]]]] },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, hỏi hay ghê! Đá bóng thì đá tới trước chứ, sao bạn này cứ đi giật lùi? Mình ra sân cát xem lại lần nữa nhé!',
          do: [['drop', 'com'], ['hide', 'thiep'], ['pose', 'com', 'idle', [A + 0.4, 3]], ['walk', 'cunkl', [A - 0.35, 0.55], [A, 4], 1.4], ['walk', 'vet', [A + 2.35, 0.4], [A + 1.6, 3], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A, 4], true]], ['delay', 2900, ['pose', 'saodem', 'cheer', [A + 1.2, 3]]], ['delay', 3200, ['pose', 'com', 'cheer', [A + 0.4, 3]]]] },
      ] },
    { id: 's2', title: 'Sân cát thử đường đi', zone: 'b', light: 'night',
      camera: { target: [B + 0.1, 1.72, -0.5], yaw: 0, pitch: -1, dist: 6.0, fov: 48 }, close: { target: [B - 0.2, 0.92, -0.5], yaw: 0, pitch: 4, dist: 4.4, fov: 41 },
      startActors: { cunkl: { x: B + 2.9, z: 0.4, yaw: -32 }, saodem: { x: B - 1.85, z: 0.0, yaw: 25 }, com: { x: B - 0.95, z: 0.3, yaw: 10 }, vet: { x: B + 1.2, z: 0.35, yaw: -15 }, doozie: { x: B + 2.05, z: 0.15, yaw: -30 } },
      setup: [['call', 'troi'], ...DO, ...song('bob'), ...buoc('bob'), ...song('bobc', 0.3), ...buoc('bobc'), ...song('bo2', 0.2), ...song('bo3', 0.6), ['flap', 'bo2/tA', 'z', 14, 0.9], ['flap', 'bo3/tA', 'z', 14, 0.8, 0.4]],
      beats: [
        { voice: 'saodem', speaker: 'Chú Sao Đêm', text: 'Đây là sân cát thử đường đi. Vòng ván che hết cỏ cây, chỉ chừa lại bầu trời. Mình đứng sau dây, nói khẽ, đừng chạm vào bạn ấy nhé.',
          do: [['pose', 'saodem', 'wave', [B - 1.3, 3], true], ['delay', 1900, ['pose', 'saodem', 'pointAt', [B - 1.0, 1.4], true]], ['delay', 2400, ['pose', 'doozie', 'gasp', [B + 1.6, 3]]]] },
        { voice: 'com', speaker: 'Cốm', text: 'Tay trước chống đất, chân sau đẩy viên tròn, thế là đi giật lùi! Bé vuốt qua vuốt lại để đẩy cùng bạn ấy nhé!',
          focus: SAN, do: [['walk', 'com', [B - 2.0, 0.65], [B - 1.4, 3], 1.4], ['walk', 'saodem', [B - 2.65, -0.15], [B - 1.4, 2], 1.4], ['walk', 'cunkl', [B + 3.1, 0.6], [B + 1.6, 3], 1.4], ['walk', 'vet', [B + 2.05, 0.95], [B + 1, 3], 1.4], ['walk', 'doozie', [B + 3.75, 0.2], [B + 2, 3], 1.4]],
          interactive: { type: 'swipe', hint: '🪲 Vuốt qua lại để đẩy lùi', at: { at: 'san', d: [0, 0.12, 0.3] }, size: 190, need: 1000, focus: SAN, drive: [['path', 'bob', [[DX0, YS, ZT], [DX1, YS, ZT]], null, { face: false }], ['turn', 'bob/bong', [0, 0, LAN], [0, 0, 0]], ['size', 'thang/vet', [DAI, 1, 1], [0.01, 1, 1]]], during: [['sfx', 'step', 0.35]], duringMs: 420,
            steps: [{ at: 0.01, do: [['show', 'thang']] }, { at: 0.5, hint: '📏 Vệt lăn thẳng quá kìa!' }], doneText: '📏 Lùi một mạch, thẳng băng!', onDone: [...lanDen(1), ['fx', { at: 'bob', d: [0, 0.3, 0] }]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu! Có khung thành nào đâu. Đó là viên phân, bữa tối của bọ hung đấy! Phải lăn thật nhanh ra xa, kẻo bạn khác giành mất.',
          focus: { target: [B + 2.62, 0.66, -1.2], yaw: 0, pitch: 8, dist: 3.5, fov: 41, up: 0.05 },
          do: [...lanDen(1), ['walk', 'vet', [B + 1.05, 0.5], [B + 1.6, 3], 1.4], ['walk', 'doozie', [B + 3.35, 0.2], [B + 3.0, 3], 1.4], ['walk', 'cunkl', [B + 1.9, 0.15], [B + 2.2, 4], 1.8], ['delay', 1300, ['pose', 'cunkl', 'pointAt', [B + 2.3, 2.2], true]], ['delay', 3300, ['pose', 'doozie', 'gasp', [B + 3.0, 3]]]] },
        { voice: 'doozie', speaker: 'Doozie', text: 'Đường lăn thẳng ghê! Mà sân tròn vo, chẳng có biển chỉ đường. Bạn ấy nhìn vào đâu nhỉ... hay là nhìn lên trời?',
          focus: NGAN(B + 0.7), do: [...lanDen(1), ['walk', 'doozie', [B + 1.05, 0.45], [B + 1.0, 4], 2.4], ['walk', 'vet', [B + 0.2, 0.35], [B + 0.4, 3], 1.4], ['walk', 'com', [B - 0.75, 0.3], [B - 0.4, 3], 1.5], ['walk', 'cunkl', [B + 2.0, 0.45], [B + 1.6, 3], 1.4], ['walk', 'saodem', [B - 1.75, 0.0], [B - 1.2, 3], 1.4], ['delay', 1500, ['pose', 'doozie', 'gasp', [B + 1.0, 4], true]], ['delay', 3300, ['pose', 'com', 'cheer', [B - 0.4, 3]]], ['delay', 2800, ['call', 'saobang']]] },
        { voice: 'saodem', speaker: 'Chú Sao Đêm', text: 'Vậy mình thử lại lần nữa, y như bưu thiếp dặn. Bé kéo mây che kín Dải Ngân Hà, rồi xem bọ hung lăn ra sao nhé!',
          focus: SAN2, do: [...lanDen(1), ['hide', 'bob'], ['put', 'bobc', LANG[0], [0, 30, 0], 0], ['show', 'vong'], ...VONG.map((v) => ['hide', v]), ['walk', 'doozie', [B + 2.75, 0.2], [B + 2, 3], 1.8], ['walk', 'vet', [B + 3.5, 0.45], [B + 2.6, 3], 2.0], ['walk', 'com', [B - 3.4, 0.5], [B - 2, 3], 1.6], ['walk', 'saodem', [B - 2.65, 0.0], [B - 1.4, 3], 1.2], ['walk', 'cunkl', [B + 4.3, 0.45], [B + 3, 3], 2.2]],
          interactive: { type: 'slider', hint: '☁️ Kéo mây che Dải Ngân Hà', from: '🌌', to: '☁️', focus: SAN2, drive: [['light', 'cloudy', 'night'], ['path', 'bobc', LANG, null, { yaw: 180, pitch: 0 }], ['turn', 'bobc/bong', [0, 0, 2300], [0, 0, 0]]],
            steps: VONG.map((v, i) => ({ at: Math.min(0.94, (i + 1) / 9 - 0.03), ...(i === 3 ? { hint: '🌀 Ủa, sao bạn ấy đi vòng vèo?' } : {}), do: [['show', v]] })), doneText: '🌀 Hết dải sáng là lạc vòng vòng!', onDone: [...VONG.map((v) => ['show', v]), ['sfx', 'oops', 0.6]] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Có dải sáng thì lăn thẳng băng, mây che thì đi lòng vòng! Quác, vậy là bạn ấy nhìn trời thật. Tớ phải soi kỹ mới được!',
          focus: { target: [B + 0.75, 1.16, -0.6], yaw: 0, pitch: 3, dist: 4.8, fov: 46, up: 0.03 },
          do: [['light', 'night', 1800], ['hide', 'bob'], ['show', 'bobc'], ['show', 'vong'], ...VONG.map((v) => ['show', v]), ['walk', 'vet', [B + 0.95, 0.5], [B + 0.8, 4], 2.0], ['walk', 'doozie', [B + 1.85, 0.2], [B + 1.4, 3], 1.4], ['walk', 'com', [B - 0.55, 0.35], [B, 3], 1.5], ['walk', 'cunkl', [B + 2.7, 0.55], [B + 2, 3], 1.5], ['delay', 1500, ['pose', 'vet', 'cheer', [B + 0.8, 4], true]], ['delay', 3200, ['bay', 1500]], ['delay', 2600, ['pose', 'com', 'clap', [B, 3]]]] },
      ] },
    { id: 's3', title: 'Bọ hung khổng lồ dưới Dải Ngân Hà', zone: 'c', light: 'night',
      camera: { target: [C, 1.72, -0.5], yaw: 0, pitch: -1, dist: 6.0, fov: 48 }, close: { target: [C + 0.1, 0.95, -0.5], yaw: 0, pitch: 4, dist: 4.5, fov: 41 },
      startActors: { cunkl: { x: C - 2.55, z: 0.45, yaw: 28 }, vet: { x: C - 1.75, z: 0.2, yaw: 15 }, doozie: { x: C - 0.95, z: 0.5, yaw: 12 }, com: { x: C + 1.35, z: 0.4, yaw: -22 }, saodem: { x: C + 2.2, z: 0.0, yaw: -25 } },
      setup: [['call', 'troi'], ...DO, ...song('bigday'), ...buoc('bigday', 0.7), ...song('bigdung', 0.3), ...song('bodan')],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Ống Nhòm Soi Kỹ ơi, giúp tớ một tay! Bọ hung tí hon ơi, to lên, to lên nào!',
          do: [['pose', 'vet', 'inspectGlasses', [C - 1.4, 2]], ['delay', 900, ['loa', 2400, [C - 1.2, 3]]], ['delay', 2200, ['size', 'bigday', 1, 1500, 0.05]], ['delay', 2150, ['sfx', 'whoosh']], ['delay', 3300, ['fx', { at: 'be', d: [0, 1.2, 0.3] }]], ['delay', 3600, ['pose', 'doozie', 'gasp', [C - 0.6, 3]]], ['delay', 3700, ['pose', 'com', 'gasp', [C + 0.9, 3]]]] },
        { voice: 'saodem', speaker: 'Chú Sao Đêm', text: 'Đầu bạn ấy dẹt, có răng như chiếc xẻng. Mắt thì mỗi bên hai con: một con nhìn lên trời, một con nhìn xuống đất. Bé rê ống nhòm tìm nhé!',
          focus: TO, do: [['size', 'bigday', 1, 0], ['pose', 'saodem', 'wave', [C + 1.6, 3]], ['walk', 'doozie', [C - 2.3, 0.0], [C - 1.6, 3], 1.4], ['walk', 'vet', [C - 1.75, 0.65], [C - 1.2, 3], 1.4], ['walk', 'com', [C + 1.75, 0.6], [C + 1.2, 3], 1.4], ['walk', 'saodem', [C + 2.45, -0.1], [C + 1.6, 3], 1.3]],
          interactive: { type: 'soi', hint: '🔍 Rê ống nhòm tìm ba chỗ', focus: TO, from: [C + 0.1, 1.75, -1.4], targets: [{ at: { at: 'bigday/dau', d: [0.02, 0.04, 0.2] }, label: 'Mắt nhìn trời' }, { at: { at: 'bigday/dau', d: [0.26, -0.15, 0.15] }, label: 'Đầu xẻng', size: 44 }, { at: { at: 'bigday/sA2', d: [-0.1, 0.05, 0] }, label: 'Chân sau đẩy' }], doneText: '🎉 Thấy đủ cả ba rồi!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Trước khi lăn, bạn ấy trèo lên viên phân, xoay người, dừng vài nhịp như đang khiêu vũ. Bé vẽ vòng tròn cho bạn ấy xoay nhé!',
          focus: { ...TOD, target: [C - 0.3, 1.18, -1.75], dist: 3.7 }, do: [['hide', 'bigday'], ['size', 'bigdung', 1, 700, 0.6], ['sfx', 'pop'], ['delay', 200, ['fx', { at: 'be', d: [-0.35, 1.3, 0.4] }]]],
          interactive: { type: 'spin', hint: '💃 Vẽ vòng tròn cho bọ hung xoay', at: { at: 'be', d: [-0.35, 1.25, 0.2] }, size: 200, turns: 2.5, focus: { ...TOD, target: [C - 0.3, 1.18, -1.75], dist: 3.7 }, drive: [['turn', 'bigdung/xoay', [0, -720, 0], [0, 0, 0]]], during: [['sfx', 'step', 0.4]], duringMs: 700,
            steps: [{ at: 0.35, hint: '⏸️ Dừng một nhịp... rồi xoay tiếp' }], doneText: '🌌 Bạn ấy nhớ được bên sáng rồi!', onDone: [['fx', { at: 'be', d: [-0.35, 1.7, 0.4] }], ['size', 'mat', 1, 700, 0.05], ['sfx', 'ding']] } },
        { voice: 'saodem', speaker: 'Chú Sao Đêm', text: 'Bạn ấy không ngắm từng ngôi sao đâu. Mắt bạn ấy chỉ thấy một dải sáng mờ. Nhớ dải sáng nằm bên nào, giữ đúng bên ấy là đi thẳng!',
          focus: TOD, do: [['hide', 'bigday'], ['show', 'bigdung'], ['show', 'mat'], ['size', 'mat', 1, 0], ['glow', 'mat/troi', 0.16, 900, 0, '#7090ff'], ['walk', 'saodem', [C + 1.95, 0.22], [C + 1.4, 3], 1.2], ['walk', 'com', [C + 2.85, 0.45], [C + 2, 3], 1.4], ['delay', 1500, ['pose', 'saodem', 'pointAt', [C + 1.4, 1.6], true]], ['delay', 3000, ['call', 'saobang']]] },
        { voice: 'saodem', speaker: 'Chú Sao Đêm', text: 'Ra tới chỗ xa, bạn ấy đào hố, chôn viên phân rồi chui xuống ngồi ăn. Bé kéo viên phân tới miệng hố giúp bạn ấy nhé!',
          focus: HO, do: [['hide', 'bigday'], ['hide', 'bigdung'], ['hide', 'mat'], ['size', 'khoidat', 1, 600, 0.3], ['delay', 620, ['show', 'vien']], ['delay', 620, ['show', 'bodan']], ['sfx', 'rumble', 0.4], ['walk', 'saodem', [C + 2.45, -0.1], [C + 1.6, 3], 1.3]],
          interactive: { type: 'drag', hint: '🕳️ Kéo viên phân tới miệng hố', focus: HO, settleMs: 5600, items: [{ prop: 'vien', to: { at: 'be', d: [0, 1.02, 0] }, size: 92, do: [
            ['path', 'vien', [[C, YC + 1.02, ZC], [C, YC + 0.45, ZC], [C, YC + 0.262, ZC]], 900], ['delay', 300, ['sfx', 'whoosh', 0.4]], ['delay', 1000, ['path', 'vien', [[C, YC + 0.262, ZC], [C - 0.21, YC + 0.262, ZC]], 500]], ['delay', 1000, ['sfx', 'pop', 0.6]],
            ['delay', 1400, ['path', 'bodan', [[C + 0.62, YC + 0.842, ZC], [C + 0.02, YC + 0.88, ZC]], 900, { face: false }]], ['delay', 2350, ['path', 'bodan', [[C + 0.02, YC + 0.88, ZC], [C + 0.02, YC + 0.40, ZC], [C + 0.19, YC + 0.112, ZC]], 1000, { face: false }]],
            ['delay', 3500, ['size', 'khoidat/lap', 1, 700, [1, 0.05, 1]]], ['delay', 3500, ['sfx', 'step', 0.6]], ['delay', 3900, ['emit', 'dust', { at: 'be', d: [0, 0.95, 0.2] }, { n: 8 }]]] }], doneText: '😋 Bữa tối ngon lành dưới đất!' } },
        { voice: 'com', speaker: 'Cốm', text: 'Phần còn lại trộn vào đất, thế là rễ cỏ dài ra, cỏ xanh hơn hẳn! Bé tí thế mà bạn ấy chăm cả đồng cỏ đấy.',
          focus: { ...HO, target: [C + 0.55, 0.86, -1.3], dist: 3.6 }, do: [['hide', 'bigdung'], ['hide', 'mat'], ['show', 'khoidat'], ['size', 'khoidat', 1, 0], ['path', 'vien', [[C - 0.2, YC + 0.262, ZC], [C - 0.21, YC + 0.262, ZC]], 10], ['path', 'bodan', [[C + 0.18, YC + 0.112, ZC], [C + 0.19, YC + 0.112, ZC]], 10, { face: false }], ['show', 'khoidat/lap'], ['size', 'khoidat/lap', 1, 0], ['walk', 'com', [C + 1.62, 0.15], [C + 1.4, 3], 1.6], ['walk', 'saodem', [C + 2.75, -0.1], [C + 2, 3], 1.2], ['delay', 900, ['size', 'khoidat/mun', 1, 900, [1, 0.05, 1]]], ['delay', 1700, ['size', 'khoidat/re', 1, 1600, [1, 0.05, 1]]], ['delay', 2700, ['size', 'khoidat/co', 1, 1600, [1, 0.05, 1]]], ['delay', 2700, ['size', 'khoidat/kho', [1, 0.3, 1], 1200]], ['delay', 1300, ['pose', 'com', 'cheer', [C + 1.4, 3], true]], ['delay', 4300, ['fx', { at: 'be', d: [0, 1.1, 0.3] }]]] },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Vậy là chẳng có trận bóng nào! Bạn ấy lăn phân về chôn để ăn, nhờ Dải Ngân Hà dẫn đường. Đính chính, đính chính!',
          focus: { target: [C - 0.75, 1.22, -0.6], yaw: 0, pitch: 1, dist: 5.0, fov: 45, up: 0.02 },
          do: [['walk', 'vet', [C - 1.15, 0.5], [C - 1.0, 4], 1.5], ['delay', 900, ['xu', 1200]], ['delay', 2500, ['loa', 2400, [C - 1.0, 4]]], ['delay', 2600, ['pose', 'doozie', 'clap', [C - 1.8, 3]]], ['delay', 2800, ['pose', 'cunkl', 'cheer', [C - 2.2, 3]]]] },
      ] },
    { id: 's4', title: 'Tắt đèn cho sao sáng', zone: 'a', light: 'nang',
      camera: { target: [A + 1.05, 1.36, -0.5], yaw: 0, pitch: 3, dist: 6.3, fov: 42 }, close: { target: [A + 1.3, 0.9, -0.4], yaw: 0, pitch: 4, dist: 4.4, fov: 41 },
      startActors: { vet: { x: A + 2.55, z: 0.15, yaw: 10 }, com: { x: A + 1.6, z: 0.3, yaw: 12 }, cunkl: { x: A + 0.75, z: 0.35, yaw: 18 }, doozie: { x: A - 0.15, z: 0.1, yaw: 20 }, saodem: { x: A - 1.0, z: -0.25, yaw: 22 } },
      setup: [['call', 'troi'], ...DO, ...batDen],
      beats: [
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Về trại rồi! Kể nhầm thì phải sửa liền. Bé vuốt miếng lau, xóa giúp tớ trận bóng tưởng tượng này nhé!',
          do: [['pose', 'vet', 'pointAt', [A + 3.3, 0.9], true], ['delay', 800, ['pose', 'com', 'cheer', [A + 1.8, 3]]]],
          interactive: { type: 'erase', doneText: '📰 Tin đã kiểm chứng đây!', onDone: [['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'com', speaker: 'Cốm', text: 'Dòng tít còn đúng một khúc sai. Bé chạm vào khúc ấy, rồi thay bằng điều tụi mình vừa thấy dưới hố nhé!',
          focus: BANG, do: [['kinh', 'ro'], ['pose', 'com', 'wave', [A + 1.9, 3], true]],
          interactive: { type: 'tin', hint: '🖍️ Chạm vào khúc sai trong tin', words: ['Bọ hung lăn phân', 'dưới trời sao', 'để đá bóng'], wrongPart: 2, options: ['để làm ghế ngồi', 'về chôn để ăn'], answer: 1, wrong: '🤔 Nhớ bữa tối dưới lòng đất nhé!', onDone: [['fx', 'kinh'], ['sfx', 'ding']] } },
        { voice: 'saodem', speaker: 'Chú Sao Đêm', text: 'Ơ, Dải Ngân Hà nhạt mất rồi! Đèn sân sáng quá, bọ hung cũng dễ lạc đường. Ba ngọn này chẳng ai dùng, bé tắt giúp chú nhé!',
          focus: { target: [A + 0.5, 1.72, -0.7], yaw: 0, pitch: -1, dist: 5.8, fov: 49, up: 0.02 }, do: [['kinh', 'ro'], ['walk', 'saodem', [A - 0.85, 0.3], [A - 0.4, 4], 1.4], ['walk', 'doozie', [A + 0.15, 0.35], [A + 0.4, 3], 1.2], ['delay', 1200, ['pose', 'saodem', 'gasp', [A - 0.4, 4], true]]],
          interactive: { type: 'tap', hint: '💡 Chạm tắt ba ngọn đèn sân', settleMs: 2600, focus: { target: [A + 0.5, 1.72, -0.7], yaw: 0, pitch: -1, dist: 5.8, fov: 49, up: 0.02 }, drive: [['light', 'night', 'nang']],
            targets: DEN.map(([k, x, z]) => ({ at: [x, 1.6, z], size: 72, do: [['hide', `${k}/glassyquang`], ['glow', `${k}/bong`, 0, 0], ['sfx', 'click']] })), doneText: '🌌 Dải Ngân Hà sáng trở lại rồi!', onDone: [...tatDen, ['light', 'night', 0], ['call', 'saobang'], ['pose', 'saodem', 'cheer', [A - 0.4, 4]], ['pose', 'com', 'gasp', [A + 1.4, 4]], ['pose', 'doozie', 'cheer', [A + 0.4, 4]]] } },
        { voice: 'cunkl', speaker: 'Cún Kiểm Lâm', text: 'Gâu, trời đẹp lại rồi! Nghịch đất xong tớ đã rửa tay sạch nhé. Đố bé: trước khi đi ngủ, mình làm gì với đèn ngoài sân?',
          focus: { target: [A + 0.7, 1.22, -0.4], yaw: 0, pitch: 0, dist: 4.7, fov: 46, up: 0.02 }, do: [...tatDen, ['light', 'night', 400], ['walk', 'cunkl', [A + 0.9, 0.6], [A + 1.0, 4], 1.4], ['delay', 900, ['pose', 'cunkl', 'wave', [A + 1.0, 4], true]]],
          interactive: { type: 'pick', hint: '💡 Đèn sân không ai dùng thì...', options: ['Tắt đi cho sao sáng', 'Bật thêm cho vui'], answer: 0, wrong: '🤔 Sáng quá thì Dải Ngân Hà trốn mất đấy, chọn lại nhé!', doneText: '🌌 Tắt bớt đèn, thêm nhiều sao!', onDone: [['pose', 'cunkl', 'cheer', [A + 1.0, 4]], ['pose', 'vet', 'cheer', [A + 2.6, 4]]] } },
        { voice: 'ke', speaker: 'Dẫn truyện', text: 'Trời hửng sáng, sao đi ngủ rồi. Bé trả lời hai câu đố để nhận Thẻ Siêu Lạ số ba mươi hai nhé!',
          do: [...tatDen, ['light', 'dawn', 2600], ['pose', 'com', 'cheer', [A + 1.5, 3]]],
          interactive: { type: 'quiz', questions: [
            { q: 'Đêm không trăng, bọ hung nhìn gì để đi thẳng?', options: ['Bảng chỉ đường', 'Dải Ngân Hà', 'Chiếc đèn pin'], answer: 1, praise: 'Đúng rồi! Dải sáng mờ vắt ngang trời.', hint: 'Nhớ lúc mình kéo mây che trời nhé!' },
            { q: 'Bọ hung lăn viên phân đi để làm gì?', options: ['Để đá vào lưới', 'Để làm ghế ngồi', 'Chôn xuống đất để ăn'], answer: 2, praise: 'Chính xác! Bữa tối của bạn ấy đấy.', hint: 'Nhớ cái hố dưới lòng đất nhé!' }] } },
        { voice: 'vet', speaker: 'Vẹt Loa Phóng Thanh', text: 'Thẻ ba mươi hai lấp lánh như sao! Ủa, ở phố cổ Hội An có ai in dấu chân lên tận trần nhà thế kia? Lên xe thôi!',
          do: [...tatDen, ['light', 'dawn', 600], ['walk', 'vet', [A + 2.4, 0.5], [A + 2.2, 4], 1.4], ['walk', 'doozie', [A - 0.1, 0.4], [A + 0.6, 3], 1.4], ['delay', 1300, ['loa', 3000, [A + 2.2, 4]]], ['delay', 3600, ['pose', 'doozie', 'gasp', [A + 0.4, 3]]], ['delay', 1200, ['emit', 'confetti', { at: 'gia', d: [-1, 1.4, 0.4] }, { n: 24, area: [0.8, 0.1, 0.2] }]]] },
      ] },
  ],
};
