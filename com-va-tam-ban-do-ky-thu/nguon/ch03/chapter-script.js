// Chương 3 · Mơ sợ bóng tối.  a: phòng Mơ tròn như ruột chiếc gối (x 0) · b: phòng thủ công của Mít, mái giấy gấp nếp (x 12) · c: vườn trăng (x -12), nhìn sâu bên trái
// Phòng sáng dần: đêm trăng → hạt sáng → tiếng đàn → bóng sao. Bóng sao tính thật mỗi khung hình: tâm đèn, ngôi sao, vách xiên trái (tia sáng thẳng), sao gần đèn thì bóng to.
import { TAY_NGHE as T } from '../shared/tay-nghe.js?v=2';
const A = 0, B = 12, S2 = Math.SQRT1_2;
const khung = (x, y, z, dist, pitch = 6, yaw = 0, up) => ({ target: [x, y, z], yaw, pitch, dist, fov: 40, up: up ?? 0.07 });
const noi = (id, face, pose = 'idle') => ['pose', id, pose, face, true], im = (id, face, pose = 'idle') => ['pose', id, pose, face], sau = (ms, ...cs) => cs.map((c) => ['delay', ms, c]);
// ── số đo khớp với src/world.py
const BD = [-0.519, 0.461, -1.169], DEN = [BD[0], BD[1] + 0.165, BD[2]], XA = 2.2, U = [-S2, 0, -S2], RS = 0.130;      // tâm đèn, khoảng cách tới vách, hướng tia, bán kính sao
const GIUONG = [1.98, 0.44, -2.02], MAT = [0.06, 1.42, -4.60], TRANG = [0.62, 1.70, -5.45], CS = [WXr(), 1.5, -3.6]; function WXr() { return 0.28; }
const GB = [B, 0.538, -1.55];      // mặt bàn gấp giấy
const D = {};
const anhVe = (W, H, ve) => { const c = document.createElement('canvas'); c.width = W; c.height = H; ve(c.getContext('2d'), W, H); const dev = pc.Application.getApplication().graphicsDevice, t = new pc.Texture(dev, { width: W, height: H, format: pc.PIXELFORMAT_SRGBA8 ?? pc.PIXELFORMAT_RGBA8, mipmaps: true, addressU: pc.ADDRESS_CLAMP_TO_EDGE, addressV: pc.ADDRESS_CLAMP_TO_EDGE }); t.setSource(c); return t; };
const tam = (world, ten, hex, tex, them) => {      // một tấm mỏng 1×1 m quay mặt về +z, không nhận đèn
  const app = pc.Application.getApplication(), m = new pc.StandardMaterial(); m.useLighting = false; m.useFog = false; m.diffuse = new pc.Color(0, 0, 0); m.emissive = new pc.Color().fromString(hex); m.opacityMap = tex; m.opacityMapChannel = 'a'; m.blendType = pc.BLEND_NORMAL; m.depthWrite = false; m.cull = pc.CULLFACE_NONE; m.opacity = 0; m.__unlit = true; m.update();
  const e = new pc.Entity(ten), mi = new pc.MeshInstance(pc.createMesh(app.graphicsDevice, [-.5, -.5, 0, .5, -.5, 0, .5, .5, 0, -.5, .5, 0], { uvs: [0, 0, 1, 0, 1, 1, 0, 1], indices: [0, 1, 2, 0, 2, 3] }), m); mi.cull = false; e.addComponent('render', { meshInstances: [mi], castShadows: false, receiveShadows: false }); world.root.addChild(e); e.enabled = false; e.__m = m; return e;
};
const mo_ = (e, o) => { e.enabled = o > .01; e.__m.opacity = o; e.__m.update(); };
// ánh đèn: quầng quanh bầu đèn, vệt sáng trên vách, vũng sáng dưới sàn, tia trăng qua cửa sổ, và cái bóng
function dung(ctx) {
  const { world, cast } = ctx; if (world.__anh) return world.__anh; const S = world.__anh = { k: 0, trang: 0, bong: 0 };
  const quang = anhVe(256, 256, (g) => { const r = g.createRadialGradient(128, 128, 4, 128, 128, 126); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.25, 'rgba(255,255,255,.62)'); r.addColorStop(.6, 'rgba(255,255,255,.2)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 256, 256); });
  const sang = anhVe(256, 256, (g) => { const r = g.createRadialGradient(128, 128, 20, 128, 128, 126); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.62, 'rgba(255,255,255,.86)'); r.addColorStop(.86, 'rgba(255,255,255,.3)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 256, 256); });
  const sao = anhVe(256, 256, (g) => { g.filter = 'blur(2.2px)'; g.fillStyle = '#fff'; g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 112 * .062 / .130 : 112; g[i ? 'lineTo' : 'moveTo'](128 + r * Math.cos(a), 128 + r * Math.sin(a)); } g.closePath(); g.fill(); g.filter = 'none'; });
  const tia = anhVe(128, 256, (g) => { const q = g.createLinearGradient(0, 0, 128, 0); q.addColorStop(0, 'rgba(255,255,255,0)'); q.addColorStop(.25, 'rgba(255,255,255,.7)'); q.addColorStop(.75, 'rgba(255,255,255,.7)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, 128, 256); g.globalCompositeOperation = 'destination-in'; const v = g.createLinearGradient(0, 0, 0, 256); v.addColorStop(0, 'rgba(0,0,0,.95)'); v.addColorStop(1, 'rgba(0,0,0,.12)'); g.fillStyle = v; g.fillRect(0, 0, 128, 256); });
  S.quang = tam(world, 'QuangDen', '#ffe2a0', quang, true); S.vach = tam(world, 'VetVach', '#fff0c4', sang, true); S.san = tam(world, 'VungSan', '#ffdc98', quang, true); S.tia = tam(world, 'TiaTrang', '#e0eaff', tia, true); S.vung = tam(world, 'VungTrang', '#dce8ff', sang, true); S.sao = tam(world, 'BongSao', '#5a4688', sao, false);
  { const mi = S.vach.render.meshInstances[0], xa = () => 900; if ('calculateSortDistance' in mi) mi.calculateSortDistance = xa; else mi.setCustomSortDistance?.(xa); }      // vệt sáng luôn vẽ trước, bóng sao nằm trên nó nên lúc nào cũng đậm như nhau
  S.vach.setPosition(DEN[0] + U[0] * (XA - .012), 1.22, DEN[2] + U[2] * (XA - .012)); S.vach.setLocalEulerAngles(0, 45, 0); S.vach.setLocalScale(2.55, 2.2, 1); S.san.setPosition(-.62, .104, -1.05); S.san.setLocalEulerAngles(-90, 0, 0);
  S.tia.setPosition(.42, .98, -2.75); S.tia.setLocalEulerAngles(-52, 0, 0); S.tia.setLocalScale(1.15, 2.15, 1); S.vung.setPosition(.52, .108, -1.72); S.vung.setLocalEulerAngles(-90, 0, 0); S.vung.setLocalScale(1.25, .95, 1);
  const app = pc.Application.getApplication(), v = new pc.Vec3(); let t = 0;
  app.on('update', (dt) => {
    t += dt; const c = app.root.findByName('MainCamera'), q = 1 + .025 * Math.sin(t * 2.3) + .015 * Math.sin(t * 5.1); if (!c) return; S.quang.setPosition(...DEN); S.quang.setRotation(c.getRotation()); const g = (.62 + 1.15 * S.k) * q; S.quang.setLocalScale(g, g, 1); const f = (1.3 + 2.5 * S.k) * q; S.san.setLocalScale(f * 1.1, f * .8, 1);
    // bóng: tia từ tâm đèn qua tâm sao kéo tới vách. d = khoảng cách đèn tới sao dọc theo tia; mọi thứ phóng to XA / d lần
    const e = world.props.saogiay, n = world.P.node('de/truot'), co = e?.enabled && n && e.parent === n && world.props.de.enabled; const o = co ? S.k * .80 : 0; S.oB = (S.oB ?? 0) + (o - (S.oB ?? 0)) * Math.min(1, dt * 7); if (Math.abs(S.oB - S.oT) > .004 || S.oT === undefined) { S.oT = S.oB; mo_(S.sao, S.oB); }
    if (co) { const p = e.getPosition(), d = Math.max(.2, (p.x - DEN[0]) * U[0] + (p.z - DEN[2]) * U[2]), z = XA / d, ng = (p.x - DEN[0]) * S2 - (p.z - DEN[2]) * S2, s = 2 * RS * z * 128 / 112; S.phong = z; S.sao.setPosition(DEN[0] + U[0] * (XA - .022) + S2 * ng * z, DEN[1] + (p.y - DEN[1]) * z, DEN[2] + U[2] * (XA - .022) - S2 * ng * z); S.sao.setLocalEulerAngles(0, 45, 0); S.sao.setLocalScale(s, s, 1); }
  });
  app.on('prerender', () => { for (const a of Object.values(cast.actors)) { const b = a.bones?.eyes; if (!a.__dip || !b) continue; const g = b.bs || [1, 1, 1], h = Math.max(.07, 1 - .93 * a.__dip); b.e.setLocalScale(g[0], g[1] * h, g[2]); } });
  return S;
}
const calls = {
  // tường trong phòng sạch: dầm, cột, đèn treo không đổ bóng loang lên vách (bàn, giường, người vẫn có bóng)
  sachvach() { for (const c of pc.Application.getApplication().root.findComponents('render')) if (/^Z_([ab]__(trim|architecture)|b__(prop|wood__none))__/.test(c.entity.name)) c.castShadows = false; },
  // đèn ngủ sáng tới mức k (0 tắt, .3 yếu, 1 ấm như nắng chiều); tr = ánh trăng qua cửa sổ
  den(ctx, k, ms = 900, tr) {
    const S = dung(ctx), { world, now, run } = ctx, k0 = S.k, t0 = S.trang, t1 = tr ?? S.trang, me = S.me = {}, dat = (u) => { S.k = k0 + (k - k0) * u; S.trang = t0 + (t1 - t0) * u; mo_(S.quang, .22 + .34 * S.k); mo_(S.vach, .78 * S.k); mo_(S.san, .34 * S.k); mo_(S.tia, .20 * S.trang); mo_(S.vung, .24 * S.trang); run(['glow', 'den/bong', .25 + .5 * S.k, 0]); };
    if (now || !ms) dat(1); else world.tween(ms, (u) => { if (S.me === me) dat(u); });
  },
  // bé rắc hạt: cả phòng ấm dần theo tay. k = 0..1 giữa hai ánh sáng, hạt hiện dần quanh bầu đèn
  rac(ctx, k) { const { world, run } = ctx; calls.den(ctx, .3 + .7 * k, 0, 1 - .55 * k); if (k >= .999) world.lighting.apply('toi@a'); else world.lighting.mix('night@a', 'toi@a', k); for (let i = 1; i <= 8; i++) if (k * 8 >= i - .3) { const n = world.P.node(`den/h${i}`); if (n && !n.enabled) { run(['show', `den/h${i}`]); if (!ctx.now) run(['size', `den/h${i}`, 1, 300, .2]); run(['glow', `den/h${i}`, .5, 0]); } } },
  dip({ cast, world, now }, id, k, ms = 700) { const a = cast.actors[id]; if (!a) return; const k0 = a.__dip || 0, me = a.__dipT = {}; if (now || !ms) { a.__dip = k; return; } world.tween(ms, (u) => { if (a.__dipT === me) a.__dip = k0 + (k - k0) * u; }); },
  // lên giường: 'ngoi' ngồi trong chăn, 'nam' nằm nghiêng ôm gối ngủ, 0 là xuống
  giuong(ctx, kieu, ms = 0) {
    const { cast, run, now } = ctx, a = cast.actors.mo; if (!a) return; run(['hide', 'chan/ngoi']); run(['hide', 'chan/nam']); if (!kieu) { a.__dang = a.__dangNow = null; return; }
    const nam = kieu === 'nam', x = nam ? 1.80 : 2.0; cast.setActorImmediate('mo', { x, z: -2.02, yaw: nam ? 0 : -14, pose: 'idle', ignoreCollisions: true }); run(['dang', 'mo', nam ? { r: [-14, 0, -86], y: .255 } : { y: -.12 }, now ? 0 : ms], now); run(['show', `chan/${kieu}`]); if (!now) run(['size', `chan/${kieu}`, 1, 420, .4]);
  },
  ngoiyen(ctx) { ctx.run(['leave', 'mo'], true); queueMicrotask(() => calls.giuong(ctx, 'ngoi')); },      // sang cảnh mới Mơ vẫn ngồi nguyên trên giường, không đứng dậy chạy
  nhayLen(ctx, kieu) { if (ctx.now) { calls.giuong(ctx, kieu); return; } T.nhay(ctx, 'mo', [2.0, -2.02], [1.6, 1], 620, .42, () => calls.giuong(ctx, kieu, 500)); },
  run_(ctx, id, ms = 1800) { T.lac(ctx, id, { deg: 1.6, hz: 9, ms }); },
  dipchan(ctx, id, ms = 2600) { T.lac(ctx, id, { deg: 5, hz: .35, ms }); },
  // Cô Tiên bay từ cao xuống, vừa bay vừa rắc lấp lánh
  bayvao(ctx, tu, den, nhin) { const { run, now } = ctx; run(['enter', 'tien', now ? den : tu, nhin], now); if (now) return; run(['dang', 'tien', { y: 1.15 }, 0], true); run(['walk', 'tien', den, nhin, 1.7]); run(['dang', 'tien', null, 2300]); run(['emit', 'sparkle', 'tien', { ms: 2300, rate: 22, area: [.25, .3, .1] }]); },
  gap(ctx, i) { ctx.run(['turn', `giay5/f${i}`, [-(176 - i * 1.3), 0, 0], 420]); ctx.run(['emit', 'sparkle', `giay5/f${i}`, { n: 4 }]); },
  // một phím đàn: phím lún xuống, nốt nhạc bay như bong bóng
  phim(ctx) { const { run, world } = ctx, k = [1, 3, 5, 2, 4, 5, 1, 3, 4, 2, 3, 1][(world.__phim = ((world.__phim ?? -1) + 1)) % 12]; run(['turn', `danru/p${k}`, [7, 0, 0], 90]); run(['delay', 110, ['turn', `danru/p${k}`, [0, 0, 0], 190, [7, 0, 0]]]); run(['glow', `danru/p${k}`, 0, 420, .5]); run(['emit', 'notes', { at: `danru/p${k}`, d: [0, .08, .02] }, { n: 1 }]); },
  datSao(ctx) { const { run, world } = ctx, n = world.P.node('de/truot'), k = n?.getScale().y || 1; run(['attach', 'saogiay', 'de/truot', [0, .268 / k, 0], [0, 90, 0]]); },
  // chim đêm chớp mắt rồi bay đi: hai mắt mờ dần, lá rung, một chiếc lông rơi
  bayDi(ctx) { const { run, now } = ctx; run(['call', 'chop', 'matcu', 0]); if (now) return; run(['emit', 'sparkle', MAT, { n: 6 }]); run(['show', 'longroi']); run(['put', 'longroi', [MAT[0] + .1, 1.75, -4.4], [0, 0, 20], 0, 0]); run(['put', 'longroi', [MAT[0] + .42, .95, -4.3], [0, 40, -60], 2600, -.1]); run(['delay', 2700, ['hide', 'longroi']]); },
};
const NEN = { orb: 0, dir: [1.4, 7.4, 9.8] };
const CA = khung(0.1, 1.02, -1.5, 3.4, 6);
const TRONG = { den: 'com' };
export const CHAPTER_SCRIPT = {
  n: 3, id: 'bando-ch03', v: 1, icon: '🌙', theme: undefined, calls,
  moods: {
    night: { ...NEN, tint: [0.75, 0.81, 1.0], sun: '#dce4ff', k: 1.06, ambient: [0.19, 0.21, 0.31], fog: '#94a6d6' },
    toi: { ...NEN, tint: [0.96, 0.92, 0.98], sun: '#fff0dc', k: 1.08, ambient: [0.19, 0.18, 0.25], clear: [0.36, 0.42, 0.72], exposure: 1.0, fog: '#98a4d4', glow: 1, sky: ['#2c4690', '#3c5cac', '#5676c2', '#8094d2', '#a4b0de'], cloud: ['#aebce6', '#5a70b0', 0.6], stars: 1 },
    amap: { ...NEN, tint: [1.0, 0.94, 0.93], sun: '#ffecd0', k: 1.10, ambient: [0.19, 0.17, 0.22], clear: [0.36, 0.42, 0.72], exposure: 1.0, fog: '#a0a8d4', glow: 1, sky: ['#2c4690', '#3c5cac', '#5676c2', '#8094d2', '#a4b0de'], cloud: ['#aebce6', '#5a70b0', 0.6], stars: 1 },
    dusk: { ...NEN, tint: [1.0, 0.95, 0.96], k: 1.09 },
  },
  cast: [['mo', { onTop: true }], 'mit', 'tien', 'op', 'me'],
  props: {
    den: { zone: 'a', at: 'banden', scale: 1, off: ['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'h7', 'h8'] }, trang: { zone: 'a', at: TRANG, scale: 0.62 }, matcu: { zone: 'a', at: MAT, scale: 1.6 }, chan: { zone: 'a', at: GIUONG, off: ['ngoi', 'nam'] },
    banhngu: { zone: 'a', at: 'ghedau', rot: [0, -16, 0] }, tuingu: { zone: 'a', at: [-0.6, 0.15, -0.6], hidden: true, hold: { socket: 'FRONT', offset: [0, 0.0, 0.2] } }, de: { zone: 'a', at: BD, rot: [0, 135, 0], hidden: true },
    giay: { zone: 'b', at: GB, off: ['nep'] }, giay5: { zone: 'b', at: GB, hidden: true, scale: 1.15 }, keomiet: { zone: 'b', at: [B + 0.36, 0.532, -1.42], rot: [0, 24, 0] }, long1: { model: 'longchim', zone: 'b', at: [B - 0.62, 0.55, -1.36], rot: [-90, 0, 24], scale: 1.1 },
    saogiay: { zone: 'b', at: GB, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.03, 0.22] } }, tuihat: { zone: 'a', at: BD, hidden: true, hold: { socket: 'FRONT', offset: [0, -0.05, 0.19] } }, longroi: { model: 'longchim', zone: 'a', at: MAT, hidden: true, scale: 0.8 },
    danru: { zone: 'a', at: BD, hidden: true, hold: { socket: 'FRONT', offset: [0, -0.04, 0.2], euler: [28, 0, 0] } }, donke: { zone: 'a', at: [0.25, 0.06, -0.82], hidden: true }, goiom: { zone: 'a', at: GIUONG, hidden: true, hold: { socket: 'FRONT', offset: [0, 0.0, 0.17] } },
    densao: { zone: 'a', at: BD, hidden: true, scale: 1.15 }, bando: { zone: 'a', at: BD },
  },
  dress: [], butterflies: [],
  scenes: [
    { zone: 'a', light: 'night', title: 'Phòng Mơ đêm trăng',
      camera: { target: [0.0, 1.50, -1.4], yaw: 0, pitch: 3, dist: 6.9, fov: 41 }, close: CA,
      startActors: { com: { x: -1.0, z: 0.10, yaw: 40 }, me: { x: -1.85, z: 0.05, yaw: 50 }, mo: { x: 0.98, z: -1.30, yaw: -14 }, sao: { x: 0.35, y: 1.45, z: -0.4, yaw: 0 } },
      setup: [['call', 'sachvach'], ['call', 'giuong', 'ngoi'], ['call', 'den', 0.3, 0, 1], ['glow', 'trang', 0.75, 0], ['hold', 'com', 'tuingu'], ['call', 'dip', 'mo', 0.35, 0], ['emit', 'firefly', [0.4, 1.2, -5.4], { loop: true, rate: 3, area: [1.2, 0.5, 0.4] }]],
      cham: [{ goc: 't1.c1', at: 'banhngu', d: [0, 0.16, 0], tu: 0, den: 2 }, { goc: 't1.c2', at: 'den', d: [0, 0.36, 0], tu: 1, den: 4 }, { goc: 't1.c3', at: 'matcu', d: [0, 0.2, 0], tu: 5, den: 6 }, { goc: 't1.c4', at: 'mo', d: [0, 0.32, 0], tu: 2, den: 5 }],
      beats: [
        { goc: 't1.l1', do: [im('me', [-1.0, 1.4], 'wave'), im('com', [-1.6, 1.6]), ...sau(1900, ['walk', 'com', [0.35, -0.95], [1.2, -0.4], 1.35]), ...sau(2300, im('me', 'com', 'wave'))] },
        { goc: 't1.l2', focus: khung(0.62, 1.10, -2.5, 3.9, 3, -4), do: [['leave', 'me', [-6.4, 0.45], 1.7], ['walk', 'com', [0.12, -1.72], [1.1, -0.9], 1.6], ['fly', 'sao', [1.15, 1.72, -2.2], [0.6, 1]], ['emit', 'motes', [0.4, 1.0, -2.6], { ms: 5000, rate: 9, area: [0.5, 0.6, 0.4] }]] },
        { goc: 't1.l3', focus: khung(1.92, 0.86, -2.0, 1.95, 5, -8), do: [noi('mo', [1.6, 1], 'gasp'), ['call', 'dip', 'mo', 0.75, 900], ['call', 'dipchan', 'mo', 3600], ...sau(2300, noi('mo', [1.6, 1])), ...sau(2500, ['call', 'dip', 'mo', 0.2, 500])] },
        { goc: 't1.l4', focus: khung(1.45, 0.80, -1.6, 2.45, 5, 27), do: [['drop', 'com'], ['put', 'tuingu', [-0.10, 0.155, -0.85], [0, 20, 0], 450, 0.1], ['walk', 'com', [0.93, -1.30], [1.9, -1.2], 1.2], ...sau(700, noi('com', [1.75, -0.9], 'reachTouch')), im('mo', [1.0, -0.8])] },
        { goc: 't1.l5', focus: khung(1.52, 0.80, -1.8, 2.3, 5, 22), do: [noi('mo', [1.3, 0.6]), ['call', 'run_', 'mo', 3000], ['size', 'chan/ngoi', [1, 1.35, 1], 900], ...sau(1500, noi('mo', [1.3, 0.6], 'gasp')), im('com', [1.8, -1.3])] },
        { goc: 't1.l6', focus: khung(0.30, 1.40, -3.7, 2.2, 0, -5), do: [['call', 'giuong', 'ngoi'], im('mo', [0.8, -1]), ...sau(900, ['call', 'chop', 'matcu', 1]), ...sau(900, ['emit', 'sparkle', MAT, { n: 5 }]), ['fly', 'sao', [1.45, 1.75, -1.2], CS]] },
        { goc: 't1.l7', focus: khung(1.02, 0.74, -1.2, 2.35, 5, 2), do: [['call', 'chop', 'matcu', 1], ['call', 'dip', 'mo', 0, 0], ['call', 'giuong', 0], ['walk', 'com', [0.62, -1.30], [0.9, 0.6], 1.6], ['call', 'nhay', 'mo', [1.30, -1.18], [0.9, 0.8], 560, 0.4], ...sau(640, noi('mo', [1.15, 1], 'gasp')), ...sau(700, ['call', 'run_', 'mo', 2200])] },
        { goc: 't1.l8', focus: khung(1.0, 0.98, -1.15, 2.4, 3, 0), do: [['fly', 'sao', [0.98, 1.30, -0.98], [1.0, 2], 2.2], ...sau(700, noi('sao', [1.05, 2], 'cheer')), ['emit', 'sparkle', 'sao', { ms: 2600, rate: 8, area: [0.15, 0.1, 0.05] }], im('mo', [1.0, 0.8]), im('com', [0.9, 1])] },
        { goc: 't1.l9', focus: khung(0.95, 0.72, -1.2, 1.95, 4, 0), do: [['fly', 'sao', [0.25, 1.55, -1.9], [0.8, 1]], ['walk', 'mo', [1.24, -1.22], [1.0, 1], 1.2], noi('com', [1.0, 1.2]), ['call', 'om', 'com', 4200, { tay: 'armA' }], im('mo', [0.95, 0.6])] },
      ] },
    { zone: 'b', light: 'dusk', title: 'Phòng thủ công của Mít', travelMs: 5400,
      camera: { target: [B + 0.0, 1.42, -1.4], yaw: 0, pitch: 4, dist: 6.4, fov: 41 }, close: khung(B, 0.92, -1.5, 3.4, 8),
      startActors: { com: { x: B - 1.22, z: -1.30, yaw: 45 }, mit: { x: B - 0.02, z: -2.27, yaw: 0 }, mo: { x: B + 1.26, z: -1.36, yaw: -40 }, sao: { x: B - 0.62, y: 1.62, z: -2.5, yaw: 10 } },
      setup: [['call', 'sachvach'], ['hide', 'trang'], ['call', 'dip', 'mo', 0.1, 0]],
      cham: [{ goc: 't2.c1', at: GB, d: [0.30, 0.10, 0.12], tu: 1, den: 3 }, { goc: 't2.c2', at: 'mit', d: [0, 0.34, 0], tu: 0 }, { goc: 't2.c3', at: 'saogiay', d: [0, 0.26, 0], tu: 5, den: 5 }, { goc: 't2.c4', at: 'long1', d: [0, 0.12, 0], tu: 0 }],
      beats: [
        { goc: 't2.l1', do: [im('mit', [B - 0.3, 1], 'wave'), im('com', [B - 0.5, 0.4], 'wave'), im('mo', 'mit')] },
        { goc: 't2.l2', focus: khung(B + 0.04, 1.0, -2.1, 1.85, 4, 3), do: [noi('mit', [B + 0.3, 1], 'cheer'), ...sau(1500, noi('mit', [B - 0.2, 1], 'pointAt')), im('mo', [B + 0.6, 0])] },
        { goc: 't2.l3', focus: khung(B - 0.92, 0.74, -1.4, 2.0, 6, -6), do: [noi('com', [B - 0.8, 1], 'gasp'), ...sau(1500, noi('com', [B - 0.7, 1], 'cheer')), im('mit', [B - 0.8, -0.6])] },
        { goc: 't2.l4', focus: khung(B, 0.86, -1.75, 2.3, 14, 0), do: [noi('mit', [B, 1], 'reachTouch'), ['walk', 'com', [B - 1.42, -0.94], [B - 0.2, -1.5], 1.2], ['walk', 'mo', [B + 1.42, -0.94], [B + 0.2, -1.5], 1.2]],
          interactive: { type: 'swipe', hint: '👆 Vuốt qua vuốt lại cho giấy gấp đôi!', doneText: '✨ Phẳng lì rồi!', strokes: 7, at: { at: GB, d: [0, 0.03, 0.02] }, size: 200, focus: khung(B, 0.62, -1.76, 1.95, 25, 0, 0.02),
            drive: [['turn', 'giay/nua', [0, 0, 177]]], each: [['emit', 'sparkle', { at: GB, d: [0, 0.04, 0.05] }, { n: 3 }], ['put', 'keomiet', { at: GB, d: [-0.02, 0.03, 0.10] }, [0, 0, 0], 110, 0], ['delay', 120, ['put', 'keomiet', { at: GB, d: [-0.02, 0.03, -0.10] }, [0, 0, 0], 110, 0]]],
            onDone: [['show', 'giay/nep'], ['glow', 'giay/nep', 0.5, 700, 1], ['put', 'keomiet', [B + 0.36, 0.532, -1.42], [0, 24, 0], 420, 0.08], im('mit', [B, 1], 'clap'), im('com', [B - 0.4, -1.5], 'cheer')] } },
        { goc: 't2.l5', focus: khung(B, 0.86, -1.75, 2.3, 14, 0), do: [['turn', 'giay/nua', [0, 0, 177], 0], ['hide', 'giay'], ['show', 'giay5'], ['size', 'giay5', 1, 520, 0.4], ['emit', 'sparkle', GB, { n: 8 }], noi('mit', [B, 1], 'pointAt'), im('com', [B - 0.4, -1], 'reachTouch')],
          interactive: { type: 'tap', seq: true, hint: '👆 Chạm từng cánh để gấp vào nhé!', doneText: '⭐ Đủ năm cánh rồi!', focus: khung(B, 0.76, -1.80, 1.8, 27, 0, 0.02),
            targets: [1, 2, 3, 4, 5].map((i) => ({ id: `f${i}`, at: () => canhGiay(i), size: 74, do: [['call', 'gap', i]] })) } },
        { goc: 't2.l6', focus: khung(B + 0.02, 0.94, -1.7, 3.0, 7, 0), do: [...[1, 2, 3, 4, 5].map((i) => ['turn', `giay5/f${i}`, [-(176 - i * 1.3), 0, 0], 0]), ...sau(500, ['hide', 'giay5'], ['show', 'saogiay'], ['size', 'saogiay', 1.35, 650, 0.12], ['put', 'saogiay', { at: GB, d: [0.36, 0.30, 0.05] }, [0, 0, 0], 0, 0], ['fx', { at: GB, d: [0.36, 0.30, 0.05] }], ['emit', 'confetti', { at: GB, d: [0, 0.4, 0.1] }, { n: 16 }]), ...sau(1250, ['spin', 'saogiay', 'y', 70, 2600]), im('mit', [B, 1], 'cheer'), ['walk', 'com', [B - 1.22, -1.24], [B - 0.7, 1], 1.3], ['walk', 'mo', [B + 1.26, -1.30], [B + 0.7, 1], 1.3], ...sau(900, im('com', [B - 0.7, 1], 'cheer'), im('mo', [B + 0.7, 1], 'clap'))] },
        { goc: 't2.l7', focus: khung(B + 1.12, 0.74, -1.35, 1.95, 5, 6), do: [['spin', 'saogiay', 'y', 0], ['size', 'saogiay', 1, 0], ['hold', 'mo', 'saogiay'], noi('mo', [B + 1.15, 2], 'holdShow'), ...sau(1700, noi('mo', [B + 0.9, 1.2], 'holdShow')), ...sau(1800, ['call', 'lac', 'mo', { deg: 5, hz: 0.5, ms: 1900 }]), im('mit', 'mo')] },
        { goc: 't2.l8', focus: khung(B + 0.08, 1.16, -2.3, 2.2, 3, 3), do: [noi('mit', [B + 0.2, 1]), ...sau(700, noi('mit', [B + 1.0, -1.75], 'pointAt')), ...sau(2300, noi('mit', [B + 0.2, 1], 'cheer')), ['fly', 'sao', [B - 0.95, 1.62, -2.6], [B, 0]]] },
        { goc: 't2.l9', focus: khung(B - 0.76, 0.78, -1.05, 1.95, 5, 0), do: [['drop', 'mo'], ['walk', 'com', [B - 0.62, -0.92], [B - 0.5, 1.4], 1.7], ['hold', 'com', 'saogiay'], ...sau(600, noi('com', [B - 0.55, 1.4], 'holdShow')), im('mit', [B - 0.4, 1], 'wave'), im('mo', [B, 0.6], 'cheer')] },
      ] },
    { zone: 'a', light: 'night', title: 'Hạt sáng của Cô Tiên', travelMs: 5400, carry: ['saogiay'],
      camera: { target: [0.15, 1.40, -1.4], yaw: 0, pitch: 4, dist: 6.2, fov: 41 }, close: CA,
      startActors: { com: { x: 0.42, z: -2.25, yaw: 10 }, mo: { x: 0.95, z: -1.18, yaw: -10 }, sao: { x: -0.35, y: 1.62, z: -2.55, yaw: 10 } },
      setup: [['call', 'sachvach'], ['show', 'trang'], ['glow', 'trang', 0.75, 0], ['call', 'den', 0.3, 0, 1], ['call', 'chop', 'matcu', 1], ['put', 'saogiay', { at: BD, d: [-0.55, 0.045, -0.55] }, [-90, 45, 0], 0, 0], ['call', 'dip', 'mo', 0, 0], ['emit', 'firefly', [0.4, 1.2, -5.4], { loop: true, rate: 3, area: [1.2, 0.5, 0.4] }]],
      cham: [{ goc: 't3.c1', at: 'tien', d: [0, 0.40, 0], tu: 2, den: 5 }, { goc: 't3.c2', at: 'den', d: [0, 0.36, 0], tu: 2 }, { goc: 't3.c3', at: 'mo', d: [0, 0.34, 0], tu: 2 }, { goc: 't3.c4', at: 'matcu', d: [0, 0.2, 0], tu: 3, den: 7 }],
      beats: [
        { goc: 't3.l1', do: [['call', 'bayvao', [3.0, 0.25], [-0.02, -1.62], [-0.1, 1]], ['hold', 'tien', 'tuihat'], im('mo', [1.6, 0.6], 'gasp'), im('com', [1.2, 0.4], 'wave')] },
        { goc: 't3.l2', focus: khung(-0.20, 0.88, -1.5, 2.3, 6, 4), do: [['enter', 'tien', [-0.02, -1.62], [-0.1, 1]], ['hold', 'tien', 'tuihat'], noi('tien', [-0.15, 1], 'holdShow'), ['walk', 'mo', [0.76, -1.66], [-0.3, -0.9], 1.4], im('com', [-0.3, -0.6])],
          interactive: { type: 'swipe', hint: '👆 Vuốt trên đèn để rắc hạt sáng!', doneText: '🌟 Đèn sáng ấm rồi!', need: 1300, at: { at: 'den', d: [0, 0.18, 0] }, size: 190, focus: khung(-0.22, 0.84, -1.4, 1.95, 7, 4), during: [['emit', 'light', { at: DEN, d: [0, 0.26, 0.03] }, { n: 4, area: [0.09, 0.02, 0.05] }], ['emit', 'sparkle', { at: DEN, d: [0, 0.1, 0.05] }, { n: 2 }]], duringMs: 130,
            steps: Array.from({ length: 16 }, (_, i) => ({ at: (i + 1) / 16.01, do: [['call', 'rac', (i + 1) / 16]] })), onDone: [['call', 'rac', 1], im('tien', [-0.15, 1], 'cheer'), im('mo', [-0.2, 0.2], 'clap'), im('com', [-0.2, 0.2], 'cheer')] } },
        { goc: 't3.l3', focus: khung(-0.10, 0.96, -1.6, 3.2, 6, 6), do: [['call', 'rac', 1], ['drop', 'tien'], ['hide', 'tuihat'], ['emit', 'light', { at: DEN, d: [0, 0.2, 0] }, { ms: 2600, rate: 8, area: [0.12, 0.06, 0.08] }], im('tien', 'den'), im('mo', [-0.3, -0.7], 'cheer'), im('com', [-0.3, -0.8])] },
        { goc: 't3.l4', focus: khung(0.45, 1.00, -2.1, 2.75, 3, -6), do: [['walk', 'com', [-0.42, -2.12], [0.3, -1], 1.5], noi('mo', [0.9, 1], 'gasp'), ...sau(1200, noi('mo', [-0.3, -1.0], 'pointAt')), ['fly', 'sao', [-0.75, 1.70, -2.7], [0.2, 0]]] },
        { goc: 't3.l5', focus: khung(0.25, 0.94, -1.65, 2.15, 4, 0), do: [['walk', 'tien', [0.22, -1.62], [0.4, 1], 1.4], noi('tien', [0.45, 1]), ...sau(900, noi('tien', [0.6, 1], 'wave')), ['walk', 'mo', [0.94, -1.42], [0.45, -0.6], 1.4]] },
        { goc: 't3.l6', focus: khung(0.02, 1.02, -2.0, 2.35, 2, -7), do: [noi('tien', [-0.5, -2.2], 'pointAt'), ...sau(1300, noi('tien', [-0.3, 0.6], 'pointAt')), im('mo', [0.1, -1.2]), ...sau(700, ['rung', 'matcu', 900])] },
        { goc: 't3.l7', focus: khung(-0.44, 0.84, -2.1, 2.05, 4, 20), do: [noi('com', [-0.1, 1], 'gasp'), ...sau(1500, noi('com', [0.1, 0.2], 'pointAt')), im('tien', [-0.3, -1.4])] },
        { goc: 't3.l8', focus: khung(-0.02, 0.92, -2.0, 2.85, 3, 2), do: [['fly', 'sao', [-0.12, 1.46, -2.2], [0, 1], 1.8], ...sau(500, noi('sao', [0.05, 1], 'wave')), ['emit', 'sparkle', 'sao', { ms: 2200, rate: 7, area: [0.12, 0.08, 0.05] }], im('com', [-0.1, 0.6], 'gasp'), im('tien', [0.05, 0.8]), im('mo', [0.1, -1.1], 'gasp')] },
        { goc: 't3.l9', focus: khung(0.30, 1.40, -3.7, 2.3, 0, -4), do: [['fly', 'sao', [-0.95, 1.72, -2.5], [0.3, -3]], im('com', [0.3, -3.6]), ['call', 'chop', 'matcu', 1], ...sau(2600, ['call', 'bayDi'])] },
      ] },
    { zone: 'a', light: 'toi', title: 'Bài ru của DJ Ộp', travelMs: 2600,
      camera: { target: [0.5, 1.30, -1.4], yaw: 0, pitch: 5, dist: 5.4, fov: 41 }, close: CA,
      startActors: { com: { x: -0.42, z: -2.12, yaw: 25 }, tien: { x: 0.70, z: -2.50, yaw: 5 }, mo: { x: 0.98, z: -1.30, yaw: 10 }, sao: { x: -0.95, y: 1.72, z: -2.5, yaw: 20 } },
      setup: [['call', 'sachvach'], ['call', 'rac', 1], ['show', 'trang'], ['glow', 'trang', 0.75, 0], ['call', 'chop', 'matcu', 0], ['put', 'saogiay', { at: BD, d: [-0.55, 0.045, -0.55] }, [-90, 45, 0], 0, 0]],
      cham: [{ goc: 't4.c1', at: 'danru', d: [0, 0.22, 0], tu: 1 }, { goc: 't4.c2', at: 'op', d: [0, 0.36, 0], tu: 1 }, { goc: 't4.c3', at: 'com', d: [0, 0.36, 0], tu: 2 }],
      beats: [
        { goc: 't4.l1', do: [['enter', 'op', [3.3, 0.22], [2, 0.3]], ['hold', 'op', 'danru'], ['walk', 'op', [0.25, -1.32], [0.35, 1], 1.65], ['delay', 1200, ['call', 'nhayLen', 'ngoi']], im('com', [1.4, 0.2], 'wave'), im('tien', [1.4, 0.2], 'wave')] },
        { goc: 't4.l2', focus: khung(0.32, 0.78, -1.25, 2.05, 6, 4), do: [['enter', 'op', [0.25, -1.32], [0.35, 1]], ['show', 'donke'], ['size', 'donke', 1, 450, 0.3], ['drop', 'op'], ['put', 'danru', { at: 'donke', d: [0, 0.232, 0.0] }, [14, 0, 0], 520, 0.12], noi('op', [0.4, 1], 'cheer'), ...sau(1700, noi('op', [0.6, 1], 'pointAt'))] },
        { goc: 't4.l3', focus: khung(0.75, 0.80, -1.5, 2.7, 9, 0), do: [im('op', [0.25, 0], 'reachTouch'), im('mo', [0.7, 0]), im('com', [0.3, 0.6]), im('tien', [0.4, 0.6])],
          interactive: { type: 'nhip', hint: '👆 Gõ nhè nhẹ lên phím đàn!', doneText: '🎵 Êm quá là êm!', at: { at: 'danru', d: [0, 0.08, 0] }, vat: 'danru', so: 12, nhom: 3, size: 130, focus: khung(1.0, 0.66, -1.45, 2.55, 9, 0), each: [['call', 'phim']],
            eachNhom: [0.25, 0.45, 0.62, 0.78].map((k) => [['call', 'dip', 'mo', k], ['call', 'dipchan', 'mo', 1500]]), onDone: [['call', 'dip', 'mo', 0.78], ['emit', 'notes', { at: 'danru', d: [0, 0.2, 0] }, { n: 5 }]] } },
        { goc: 't4.l4', focus: khung(0.72, 0.78, -1.45, 2.35, 7, 4), do: [noi('op', [0.4, 1], 'wave'), ...sau(1400, noi('op', [0.35, 1], 'holdShow')), ['emit', 'notes', { at: 'danru', d: [0, 0.2, 0] }, { ms: 3200, rate: 1.4 }]] },
        { goc: 't4.l5', focus: khung(2.18, 0.86, -2.0, 1.75, 5, -13), do: [noi('mo', [1.7, 1], 'gasp'), ['call', 'dip', 'mo', 0.95, 700], ['call', 'dipchan', 'mo', 4200], ...sau(1900, noi('mo', [1.7, 1])), ...sau(2000, ['call', 'dip', 'mo', 0.6, 400]), ...sau(2900, ['call', 'dip', 'mo', 0.9, 900])] },
        { goc: 't4.l6', focus: khung(-0.14, 0.80, -1.6, 2.05, 5, 4), do: [['hold', 'com', 'saogiay'], noi('com', [0.0, 1], 'holdShow'), ['emit', 'sparkle', 'saogiay', { ms: 1600, rate: 8, area: [0.1, 0.1, 0.03] }], ['walk', 'op', [0.76, -2.10], [0.2, 0.2], 1.6], ['walk', 'tien', [0.42, -2.85], [0.2, 1], 1.4], ['walk', 'com', [0.04, -1.58], [0.05, 1.2], 1.3, 'holdShow']] },
      ] },
    { zone: 'a', light: 'toi', title: 'Bóng ngôi sao trên tường', travelMs: 2600, carry: ['saogiay'], leave: [['call', 'ngoiyen']],
      camera: { target: [-0.25, 1.28, -1.5], yaw: 10, pitch: 5, dist: 5.2, fov: 41 }, close: khung(-0.6, 0.98, -1.7, 3.3, 5, 20),
      startActors: { com: { x: -0.42, z: -2.05, yaw: 15 }, tien: { x: 0.0, z: -2.95, yaw: 5 }, mo: { x: 0.98, z: -1.30, yaw: -14 }, op: { x: 0.66, z: -2.90, yaw: -5 }, sao: { x: 0.0, y: 1.72, z: -2.95, yaw: 0 } },
      setup: [['call', 'sachvach'], ['call', 'giuong', 'ngoi'], ['call', 'rac', 1], ['show', 'trang'], ['glow', 'trang', 0.75, 0], ['call', 'chop', 'matcu', 0], ['hide', 'donke'], ['hold', 'op', 'danru'], ['hold', 'com', 'saogiay'], ['show', 'de'], ['call', 'dip', 'mo', 0.45, 0]],
      cham: [{ goc: 't5.c1', at: 'mit', d: [0, 0.34, 0], tu: 3, den: 5 }, { goc: 't5.c2', at: [-1.95, 1.30, -2.62], tu: 1, den: 4 }, { goc: 't5.c3', at: [2.35, 0.75, -1.9], d: [0, 0.32, 0], tu: 6, den: 7 }, { goc: 't5.c4', at: 'den', d: [0, 0.36, 0], tu: 3, den: 5 }],
      beats: [
        { goc: 't5.l1', focus: khung(-0.92, 0.88, -1.65, 2.9, 7, 16), do: [im('com', [-1.05, -1.6], 'reachTouch'), ...sau(1100, ['put', 'saogiay', { at: 'de/truot', d: [0, 0.268, 0] }, [0, 45, 0], 620, 0.12]), ...sau(1760, ['call', 'datSao']), ...sau(1700, im('com', [-0.6, 0], 'idle')), ['enter', 'mit', [-3.75, 0.30], [-2, 0]], ['walk', 'mit', [-1.86, -0.98], [-1.0, -0.2], 1.6], im('mo', [0.6, -1.2])] },
        { goc: 't5.l2', focus: khung(-1.12, 1.02, -2.0, 3.1, 4, 26), do: [['call', 'datSao'], ['light', 'amap', 2200], ['fx', [-1.95, 1.0, -2.6]], im('com', [-1.7, -1.6], 'gasp'), im('mit', [-1.2, 0.2], 'cheer'), ['call', 'dip', 'mo', 0, 300], im('mo', [0.4, -1.0], 'gasp')] },
        { goc: 't5.l3', focus: khung(1.82, 0.90, -2.0, 2.05, 5, 6), do: [['call', 'datSao'], ['call', 'dip', 'mo', 0, 0], noi('mo', [0.9, 0.2], 'gasp'), ...sau(1300, noi('mo', [0.5, -0.9], 'pointAt'))] },
        { goc: 't5.l4', focus: khung(-1.25, 0.94, -1.8, 2.95, 5, 24), do: [['call', 'datSao'], noi('mit', [-0.9, 0.4]), ...sau(500, noi('mit', [-0.9, -1.1], 'pointAt')), ...sau(2600, noi('mit', [-1.2, 0.8])), ['glow', 'saogiay', 0.35, 900, 0], ...sau(2200, ['glow', 'saogiay', 0, 900, 0.35]), im('mo', [0.5, -1.0])] },
        { goc: 't5.l5', focus: khung(-1.05, 1.00, -2.0, 3.1, 5, 26), do: [['call', 'datSao'], noi('com', [-0.9, -1.0], 'reachTouch'), im('mit', [-1.3, -0.2])],
          interactive: { type: 'slider', from: '⭐', to: '💡', hint: '👆 Kéo ngôi sao lại gần đèn!', doneText: '🌟 Bóng sao to thật to!', drive: [['move', 'de/truot', [-0.28, 0, 0]]], focus: khung(-1.12, 1.06, -2.0, 3.8, 4, 26), steps: [{ at: 0.35, do: [im('mit', [-1.3, 0.2], 'clap')], hint: 'Bóng to dần kìa!' }, { at: 0.75, do: [im('mo', [0.5, -0.8], 'gasp')] }], onDone: [['move', 'de/truot', [-0.28, 0, 0], 0], ['fx', [-1.9, 1.5, -2.5]], im('com', [-0.6, 1], 'cheer'), im('mit', [-1.3, 0.6], 'cheer'), im('mo', [0.6, 0], 'cheer')] } },
        { goc: 't5.l6', focus: khung(1.86, 0.88, -2.0, 2.1, 5, 2), do: [['call', 'datSao'], ['move', 'de/truot', [-0.28, 0, 0], 0], noi('mo', [1.5, 1], 'cheer'), ...sau(1700, noi('mo', [1.4, 1])), im('com', [0.8, -1]), ['emit', 'motes', [-0.4, 1.0, -1.6], { ms: 4000, rate: 9, area: [1.0, 0.5, 0.5] }]] },
        { goc: 't5.l7', focus: khung(2.24, 0.74, -2.0, 1.85, 13, -18), do: [['move', 'de/truot', [-0.28, 0, 0], 0], ['call', 'dip', 'mo', 1, 500], ['call', 'giuong', 'nam', 900], noi('mo', null, 'holdShow'), ['put', 'goiom', [2.05, 1.05, -1.66], [0, 0, 30], 0, 0], ['show', 'goiom'], ['size', 'goiom', 0.95, 300, 0.3], ...sau(500, ['put', 'goiom', [2.04, 0.68, -1.80], [0, 0, 80], 650, 0.04]), ...sau(1500, ['emit', 'zzz', [2.45, 0.98, -1.9], { ms: 9000, rate: 0.8 }])] },
        { goc: 't5.l8', focus: khung(1.45, 0.82, -1.65, 2.6, 7, 8), do: [['call', 'giuong', 'nam'], ['walk', 'tien', [0.86, -1.32], [1.2, 1], 1.5], ...sau(900, noi('tien', [1.05, 1], 'wave')), ['emit', 'zzz', [2.45, 0.98, -1.9], { ms: 9000, rate: 0.8 }]] },
        { goc: 't5.l9', focus: khung(-0.02, 0.74, -0.75, 2.1, 4, 6), do: [['drop', 'op'], ['hide', 'danru'], ['walk', 'com', [-0.05, -0.72], [0, 2], 1.8], ...sau(700, ['call', 'bando', 3]), ...sau(1500, ['call', 've', 3]), ['walk', 'mit', [-1.16, -0.86], [-0.3, 0.1], 1.4]] },
        { goc: 't5.l10', focus: khung(-0.52, 0.84, -0.62, 2.45, 4, 6), do: [['drop', 'com'], ['hide', 'bando'], ['walk', 'mit', [-0.86, -0.56], [-0.3, 0.8], 1.5], ['hold', 'mit', 'densao'], ['glow', 'densao/sao', 0.55, 900, 0], ...sau(500, noi('mit', [-0.35, 0.9], 'holdShow')), im('com', [-0.4, 0.8], 'clap')] },
        { goc: 't5.l11', focus: khung(-0.42, 0.80, -0.62, 2.25, 4, 5), do: [['drop', 'mit'], ['hold', 'com', 'densao'], ['glow', 'densao/sao', 0.55, 0], noi('com', [-0.1, 1.4], 'holdShow'), ['emit', 'sparkle', 'densao', { ms: 2200, rate: 8, area: [0.08, 0.08, 0.03] }], im('mit', [-0.4, 1], 'wave')] },
        { text: 'Mấy câu hỏi nhỏ nào!', focus: khung(-0.80, 0.98, -1.6, 4.3, 5, 18), do: [], interactive: { type: 'quiz' } },
        { goc: 'ket', focus: khung(-0.30, 0.86, -0.95, 2.6, 4, 8), do: [['drop', 'com'], ['put', 'densao', [-0.42, 0.06, -0.35], [0, 0, 0], 0, 0], ['call', 'bando', 3, 'com', { moi: 1 }], im('mit', [-0.5, 1], 'cheer'), ['fx', 'bando']] },
      ] },
  ],
};
function canhGiay(i) { const e = window.__story?.world?.P.node(`giay5/f${i}`); if (!e) return GB; const p = e.getPosition(), dx = p.x - GB[0], dz = p.z - GB[2]; return [GB[0] + dx * 1.5, GB[1] + .01, GB[2] + dz * 1.5]; }
