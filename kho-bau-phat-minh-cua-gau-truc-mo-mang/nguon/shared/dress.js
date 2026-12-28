// Set dressing for every chapter: painted flower pots, bushes, animals, strings of flags (shared/models/set/*.glb), butterflies, and soft contact
// shadows under the furniture and houses of world.glb.   chapter-script.js:  dress: [['tulip', x, z, yaw, scale, y?], …]   (world coordinates; y defaults to the ground)
import { placeSet, softDot, discs, flatMat } from '../engine/phatminh-dressing.js?v=1';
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
  return { ready, mood(n) { wings.enabled = n !== 'night'; },
    update(t) {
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
