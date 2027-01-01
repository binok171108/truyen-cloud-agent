// cothe shared set dressing (NOT part of the hash-locked kit v9 files; safe to edit). See build9/SHARED-FIXES.md, section 4.
// placeSet()  puts the nodes of one small sculpted GLB (models/set/*.glb, one painted texture) around a scene, with soft contact shadows
// discs()     soft flat discs merged into one mesh = one draw call (contact shadows, lamp halos, light pools)
import { applyStorybookShader } from './storybook-shader.js?b=8a1757d7';

export function softDot(app, stops) {
  const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'), r = g.createRadialGradient(64, 64, 0, 64, 64, 63);
  for (const [t, a] of stops) r.addColorStop(t, `rgba(255,255,255,${a})`);
  g.fillStyle = r; g.fillRect(0, 0, 128, 128);
  const t = new pc.Texture(app.graphicsDevice, { width: 128, height: 128, format: pc.PIXELFORMAT_RGBA8, mipmaps: true, addressU: pc.ADDRESS_CLAMP_TO_EDGE, addressV: pc.ADDRESS_CLAMP_TO_EDGE });
  t.setSource(c); return t;
}
// list items: [x, y, z, rx, ry, 'floor' | 'face']
export function discs(app, name, list, mat) {
  const pos = [], uv = [], idx = [];
  for (const [x, y, z, rx, ry, k] of list) {
    const b = pos.length / 3;
    for (const [u, v] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { pos.push(x + u * rx, k === 'face' ? y + v * ry : y, k === 'face' ? z : z - v * ry); uv.push((u + 1) / 2, (v + 1) / 2); }
    idx.push(b, b + 1, b + 2, b, b + 2, b + 3);
  }
  const mesh = new pc.Mesh(app.graphicsDevice); mesh.setPositions(pos); mesh.setUvs(0, uv); mesh.setIndices(idx); mesh.update();
  const e = new pc.Entity(name); e.addComponent('render', { meshInstances: [new pc.MeshInstance(mesh, mat)], castShadows: false, receiveShadows: false }); return e;
}
export function flatMat(tex, col, op, blend) {
  const m = new pc.StandardMaterial(); m.useLighting = false; m.useFog = false; m.diffuse = new pc.Color(0, 0, 0); m.emissive = new pc.Color(...col);
  m.opacityMap = tex; m.opacityMapChannel = 'a'; m.opacity = op; m.blendType = blend; m.depthWrite = false; m.cull = pc.CULLFACE_NONE; m.depthBias = -2; m.slopeDepthBias = -2; m.update(); return m;
}
// list items: [node, x, z, yaw, scale, y = 0]   shadowR / solidR: radius of the contact shadow / of the obstacle per node name (metres at scale 1)
export function placeSet(app, parent, asset, list, { SH, LT, shadowR = {}, solidR = {}, shadowCol = [0.10, 0.20, 0.16], shadowA = 0.36, shade = null, name = 'SetDressing' }) {
  const root = new pc.Entity(name); parent.addChild(root);
  const obstacles = [], ents = [];
  if (!asset?.resource) return { root, obstacles, ents };
  const src = asset.resource.instantiateRenderEntity({ castShadows: false, receiveShadows: false }), mats = new Map(), sh = [];
  list.forEach(([nm, x, z, yaw, s, y = 0], i) => {
    const from = src.name === nm ? src : src.findByName(nm); if (!from) return;
    const h = new pc.Entity(`Set_${nm}_${i}`), e = from.clone(); h.addChild(e); root.addChild(h); ents.push(h);
    h.setPosition(x, y, z); h.setEulerAngles(0, yaw, 0); h.setLocalScale(s, s, s);
    for (const rc of e.findComponents('render')) for (const mi of rc.meshInstances) {
      mi.cull = true;
      if (!mats.has(mi.material)) {
        const m = mi.material.clone(); m.useMetalness = false; m.gloss = 0.06; m.specular = new pc.Color(0.03, 0.03, 0.03); m.emissive = new pc.Color(0, 0, 0); m.emissiveMap = null;
        applyStorybookShader(m, 'propClean', shade ? { ...SH, propClean: { ...(SH.propClean || SH.prop), shadeCol: shade } } : SH, LT); m.update(); mats.set(mi.material, m);
      }
      mi.material = mats.get(mi.material);
    }
    if (shadowR[nm] && !(y > 0.2)) sh.push([x + 0.05 * s, y + 0.022, z - 0.03, shadowR[nm] * s * 1.25, shadowR[nm] * s * 0.95, 'floor']);
    if (solidR[nm] && !(y > 0.2)) obstacles.push({ id: `set_${nm}_${i}`, kind: 'circle', x, z, r: solidR[nm] * s });
  });
  if (sh.length) root.addChild(discs(app, name + 'Shadows', sh, flatMat(softDot(app, [[0, 1], [0.45, 0.72], [1, 0]]), shadowCol, shadowA, pc.BLEND_NORMAL)));
  return { root, obstacles, ents };
}
