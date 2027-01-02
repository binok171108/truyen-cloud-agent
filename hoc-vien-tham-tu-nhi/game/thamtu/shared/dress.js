// Set dressing for every chapter: painted flower pots, bushes, animals, strings of flags (shared/models/set/*.glb), butterflies, and soft contact
// shadows under the furniture and houses of world.glb.   chapter-script.js:  dress: [['tulip', x, z, yaw, scale, y?], …]   (world coordinates; y defaults to the ground)
import { placeSet, softDot, discs, flatMat } from '../engine/book-dressing.js?v=1';
import { applyStorybookShader } from '../engine/storybook-shader.js';
const IN = { summer: ['chauHoa', 'huongDuong', 'chauOaiHuong', 'haiAu', 'tho', 'dayCo'], garden: ['tulip', 'camTuCau', 'namDo', 'duongXi', 'gioTao', 'binhTuoi', 'meo', 'vit', 'xuongRong', 'biNgo'], winter: ['nguoituyet', 'cayThong', 'buiQuaDo', 'denLong', 'xeTruot', 'cuiTuyet', 'chimNho'] };
const FILE = {}; for (const [f, l] of Object.entries(IN)) for (const n of l) FILE[n] = f;
const SHADOW = { chauHoa: 0.16, chauOaiHuong: 0.17, huongDuong: 0.17, tho: 0.12, tulip: 0.15, camTuCau: 0.27, namDo: 0.13, duongXi: 0.2, gioTao: 0.18, binhTuoi: 0.13, meo: 0.13, vit: 0.11, xuongRong: 0.12, biNgo: 0.26, nguoituyet: 0.3, cayThong: 0.5, buiQuaDo: 0.3, denLong: 0.16, xeTruot: 0.4, cuiTuyet: 0.3, haiAu: 0.09 };
const SOLID = { chauHoa: 0.17, chauOaiHuong: 0.18, huongDuong: 0.14, tho: 0.14, tulip: 0.16, camTuCau: 0.24, gioTao: 0.17, meo: 0.14, vit: 0.12, xuongRong: 0.12, biNgo: 0.24, nguoituyet: 0.28, cayThong: 0.4, denLong: 0.14, xeTruot: 0.35, cuiTuyet: 0.28 };
export function createDressing(app, root, { script, J, SH, LT, load, heightFn, obstacles }) {
  const list = script.dress || [], fly = script.butterflies || [], files = new Set(list.map(([n]) => { if (!FILE[n]) console.error('DRESS?', n); return FILE[n]; }).filter(Boolean)); if (fly.length) files.add('summer');
  // the friends walk around the solid pieces from the first moment, also while the models are still loading
  list.forEach(([n, x, z, , s = 1, y], i) => { if (SOLID[n] && !(y > (heightFn(x, z) + 0.2))) obstacles.push({ id: `dress_${n}_${i}`, kind: 'circle', x, z, r: SOLID[n] * s }); });
  let truoc; const flutter = [], wings = new pc.Entity('Butterflies'); root.addChild(wings);
  // contact shadows: one soft disc per obstacle of the set, all in one draw
  const sh = []; for (const o of J.obstacles) { if (String(o.id).startsWith('dress_')) continue; const hx = o.r || o.hx, hz = o.r || o.hz; if (!(hx > 0.1) || hx > 2.4 || hz > 2) continue; sh.push([o.x + 0.03, heightFn(o.x, o.z + hz) + 0.016, o.z + 0.02, hx * 1.38 + 0.06, hz * 1.38 + 0.07, 'floor']); }
  if (sh.length) root.addChild(discs(app, 'ContactShadows', sh, flatMat(softDot(app, [[0, 1], [0.55, 0.8], [0.8, 0.28], [1, 0]]), J.theme === 'desert' || J.theme === 'coast' ? [0.30, 0.20, 0.20] : [0.12, 0.17, 0.24], 0.27, pc.BLEND_NORMAL)));
  const ready = Promise.all([...files].map(async (f) => {
    const a = await load(`../shared/models/set/${f}.glb?v=1`); if (!a) return;
    placeSet(app, root, a, list.filter(([n]) => FILE[n] === f).map(([n, x, z, yaw = 0, s = 1, y]) => [n, x, z, yaw, s, y ?? heightFn(x, z)]), { SH, LT, shadowR: SHADOW, name: 'Dress_' + f });
    if (f === 'summer') fly.forEach(([c, x, y, z, r = 0.5, v = 0.9], i) => {
      const e = new pc.Entity('Butterfly_' + i); wings.addChild(e); const [bd, l, k] = placeSet(app, e, a, [['thanBuom', 0, 0, 0, 1], ['canh' + c, 0, 0, 0, 1], ['canh' + c, 0, 0, 0, 1]], { SH, LT, name: 'B' }).ents; if (bd && l && k) flutter.push({ e, a: l, b: k, x, y, z, r, v, ph: i * 1.7 });
    });
  }));
  // schools of fish and flocks of birds, one draw each:  flocks: [{ model: 'ca1', at: [x, y, z], r: [rx, ry, rz], n: 14, v: .5, s: 1, kind: 'swim' | 'fly' }]   (one-node models that look along +x; ca1 ca2 ca3 chim are shared)
  const herds = [], SH_ = new Set(['ca1', 'ca2', 'ca3', 'chim']); const herdReady = Promise.all((script.flocks || []).map(async (f, k) => {
    const a = await load(SH_.has(f.model) ? `../shared/models/props/${f.model}.glb?v=1` : `./models/props/${f.model}.glb?v=${script.v || 1}`); if (!a) return; const src = a.resource.instantiateRenderEntity({ castShadows: false, receiveShadows: false }), mi0 = src.findComponents('render').flatMap((r) => r.meshInstances)[0], m = mi0.material.clone();
    m.useMetalness = false; m.gloss = .08; m.specular = new pc.Color(.05, .05, .05); applyStorybookShader(m, 'propClean', SH, LT); m.update(); const n = f.n || 12, vb = new pc.VertexBuffer(app.graphicsDevice, pc.VertexFormat.getDefaultInstancingFormat(app.graphicsDevice), n, { usage: pc.BUFFER_DYNAMIC }), mi = new pc.MeshInstance(mi0.mesh, m); mi.setInstancing(vb, false);
    let node = mi0.node, sc = 1; while (node && node !== src.parent) { sc *= node.getLocalScale().x; node = node.parent; } const e = new pc.Entity('Flock_' + k), R = f.r || [1.6, .3, .8]; e.addComponent('render', { meshInstances: [mi], castShadows: false, receiveShadows: false }); mi.cull = true; mi.setCustomAabb(new pc.BoundingBox(new pc.Vec3(...f.at), new pc.Vec3(R[0] + 1, R[1] + .8, R[2] + 1))); root.addChild(e); herds.push({ f, vb, n, R, sc: sc * (f.s || 1), data: new Float32Array(n * 16) });
  }));
  const M_ = new pc.Mat4(), Q_ = new pc.Quat(), V_ = new pc.Vec3(), S_ = new pc.Vec3(), hash = (i) => { const x = Math.sin(i * 127.1) * 43758.5; return x - Math.floor(x); };
  const drift = (t) => { for (const h of herds) { const { f, R, n } = h, fly_ = f.kind === 'fly', w = (f.v || .45) / R[0], g = f.gather ?? 1.5; for (let i = 0; i < n; i++) { const a = t * w + hash(i + 3) * g + (f.ph || 0), ox = (hash(i + 11) - .5) * .5, oy = (hash(i + 23) - .5) * 2 * R[1], oz = (hash(i + 37) - .5) * .6, x = Math.cos(a) * (R[0] + ox), z = Math.sin(a) * (R[2] + oz), dx = -Math.sin(a) * R[0], dz = Math.cos(a) * R[2]; Q_.setFromEulerAngles(0, Math.atan2(-dz, dx) * 57.2958 + (fly_ ? 0 : Math.sin(t * 9 + i) * 9), fly_ ? Math.sin(t * 3 + i) * 8 : 0); const s = h.sc * (.8 + hash(i + 51) * .4); M_.setTRS(V_.set(f.at[0] + x, f.at[1] + oy + Math.sin(t * 1.1 + i) * .04, f.at[2] + z), Q_, S_.set(s, s, s)); h.data.set(M_.data, i * 16); } new Float32Array(h.vb.lock()).set(h.data); h.vb.unlock(); } };
  return { ready: Promise.all([ready, herdReady]), mood(n) { wings.enabled = !['night', 'biensau', 'biendem'].includes(n); },
    update(t) {
      drift(t);
      if (!wings.enabled) return;
      const dt = Math.min(0.1, Math.max(0, t - (truoc ?? t))), dau = Object.values(window.__story?.cast?.actors || {}).filter((a) => a.wrap?.enabled && a.visible !== false && !a.spec.hover); truoc = t;
      for (const f of flutter) {
        const u = t * f.v * 0.55 + f.ph, w = 18 + Math.sin(t * 15 + f.ph) * 52, x = f.x + Math.sin(u) * f.r, z = f.z + Math.sin(u * 1.7 + 1) * f.r * 0.45; let y = f.y + Math.sin(u * 2.3) * 0.12, len = 0;
        // over people's heads, never across a face: whoever stands under it, or behind it as the camera sees them, lifts it
        for (const a of dau) { const q = a.wrap.getPosition(), dx = Math.abs(q.x - x), dz = z - q.z; if (dx > 0.95 || dz < -0.45 || dz > 1.7) continue; const k = Math.min(1, (0.95 - dx) / 0.5); len = Math.max(len, (q.y + (a.spec.height || 0.9) + 0.24 - y) * k * k * (3 - 2 * k)); }
        f.len = f.len === undefined ? len : f.len + (len - f.len) * (1 - Math.exp(-dt * 3.5)); y += f.len + Math.sin(t * 9 + f.ph) * 0.012; f.e.setPosition(x, y, z);
        f.e.setEulerAngles(24, Math.atan2(Math.cos(u), Math.cos(u * 1.7 + 1) * 0.76) * 180 / Math.PI, 0); f.e.setLocalScale(1.25, 1.25, 1.25); f.a.setLocalEulerAngles(0, 0, w); f.b.setLocalEulerAngles(0, 0, -w); f.b.setLocalScale(-1, 1, 1);
      }
    } };
}
