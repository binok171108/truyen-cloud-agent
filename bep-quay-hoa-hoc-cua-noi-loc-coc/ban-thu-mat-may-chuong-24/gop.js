// Fewer draw calls, same picture: pieces that look different only because the engine keeps them apart are drawn together.
//   gopWorld(app, root, ent)      the still set of world.glb: one mesh per zone (plain painted pieces) or per tiling texture (all zones), one storybook shader that
//                                 holds the look of every profile in it; which look a vertex has is written in the unused alpha of its colour. Shadows: two meshes for all.
//   createGop(app, root, zones)   pieces that move, turn, hide or are carried (props, potted plants, animals, butterflies, the round shadows under the friends):
//                                 one mesh per zone and look; every piece keeps its own entity, its place is read from it each frame. A piece that glows, fades or
//                                 changes its material steps out of the group by itself and is drawn alone until it is back to normal.
// The engine files stay untouched. ?gop=0 switches all of it off (to compare). Vertex data is always 4-byte aligned (WebGPU).
const F32 = 6, BYTES = [1, 1, 2, 2, 4, 4, 4];
const GL = () => pc.SHADERLANGUAGE_GLSL, WG = () => pc.SHADERLANGUAGE_WGSL;
export const gopOn = () => !/[?&]gop=0/.test(location.search);
const AB = /[?&]gop=ab/.test(location.search), ab = { world: [], casters: [], groups: [], on: true };   // ?gop=ab keeps both versions, so tools/qa/pixels.mjs can photograph the very same moment twice

const el = (mesh, name) => mesh.vertexBuffer.format.elements.find((e) => e.name === name);
// numbers of one vertex attribute as floats (normalised types come out as −1…1 / 0…1, just as the graphics chip reads them)
function floats(mesh, name, nc) {
  const e = el(mesh, name), vb = mesh.vertexBuffer, n = vb.numVertices, out = new Float32Array(n * nc), T = [Int8Array, Uint8Array, Int16Array, Uint16Array, Int32Array, Uint32Array, Float32Array][e.dataType], b = BYTES[e.dataType];
  const src = new T(vb.storage), st = e.stride / b, o = e.offset / b, k = e.normalize ? 1 / [127, 255, 32767, 65535][e.dataType] : 1;
  for (let i = 0; i < n; i++) for (let c = 0; c < nc; c++) out[i * nc + c] = e.normalize ? Math.max(-1, src[i * st + o + c] * k) : src[i * st + o + c];
  return out;
}
function copyRaw(mesh, name, dst, at, stride, first, bytes) {
  const e = el(mesh, name), vb = mesh.vertexBuffer, src = new Uint8Array(vb.storage), n = vb.numVertices;
  for (let i = 0; i < n; i++) for (let c = 0; c < bytes; c++) dst[(first + i) * stride + at + c] = src[i * e.stride + e.offset + c];
}
function indicesOf(mesh) { const p = mesh.primitive[0], ib = mesh.indexBuffer[0]; return new [Uint8Array, Uint16Array, Uint32Array][ib.getFormat()](ib.storage).subarray(p.base, p.base + p.count); }
const same = (a, b) => a && b && a.dataType === b.dataType && a.numComponents === b.numComponents && a.normalize === b.normalize;

// items: [{ mesh, mat (Mat4 or null = leave in its own space), id (0…15, goes into colour alpha), bone (number) }] → one interleaved mesh, plus where each piece's triangles are
function merge(app, items, { uv0, uv1, color, bone, normal = true }) {
  const dev = app.graphicsDevice, desc = [{ semantic: pc.SEMANTIC_POSITION, components: 3, type: pc.TYPE_FLOAT32 }]; let stride = 12; const at = {};
  const add = (k, semantic, components, type, normalize, bytes) => { at[k] = stride; stride += bytes; desc.push({ semantic, components, type, normalize }); };
  if (normal) add('n', pc.SEMANTIC_NORMAL, 4, pc.TYPE_INT8, true, 4);
  if (color) add('c', pc.SEMANTIC_COLOR, 4, pc.TYPE_UINT8, true, 4);
  if (uv0) add('u0', pc.SEMANTIC_TEXCOORD0, 2, uv0.dataType, uv0.normalize, 2 * BYTES[uv0.dataType]);
  if (uv1) add('u1', pc.SEMANTIC_TEXCOORD1, 2, uv1.dataType, uv1.normalize, 2 * BYTES[uv1.dataType]);
  if (bone) add('b', pc.SEMANTIC_BLENDINDICES, 1, pc.TYPE_FLOAT32, false, 4);
  let nv = 0, ni = 0; for (const it of items) { it.first = nv; it.start = ni; nv += it.mesh.vertexBuffer.numVertices; it.count = it.mesh.primitive[0].count; ni += it.count; }
  const buf = new ArrayBuffer(nv * stride), f = new Float32Array(buf), u8 = new Uint8Array(buf), i8 = new Int8Array(buf), idx = new (nv > 65535 ? Uint32Array : Uint16Array)(ni), S4 = stride / 4;
  const p = new pc.Vec3(), lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9], cof = new pc.Mat3();
  for (const it of items) {
    const P = floats(it.mesh, pc.SEMANTIC_POSITION, 3), n = P.length / 3, M = it.mat, d = M?.data;
    for (let i = 0; i < n; i++) { p.set(P[i * 3], P[i * 3 + 1], P[i * 3 + 2]); if (M) M.transformPoint(p, p); const o = (it.first + i) * S4; f[o] = p.x; f[o + 1] = p.y; f[o + 2] = p.z; lo[0] = Math.min(lo[0], p.x); hi[0] = Math.max(hi[0], p.x); lo[1] = Math.min(lo[1], p.y); hi[1] = Math.max(hi[1], p.y); lo[2] = Math.min(lo[2], p.z); hi[2] = Math.max(hi[2], p.z); }
    if (normal) {
      const plain = !d || (Math.abs(d[1]) + Math.abs(d[2]) + Math.abs(d[4]) + Math.abs(d[6]) + Math.abs(d[8]) + Math.abs(d[9]) < 1e-6 && Math.abs(d[0] - d[5]) + Math.abs(d[0] - d[10]) < 1e-5 && d[0] > 0), e = el(it.mesh, pc.SEMANTIC_NORMAL);
      if (plain && e.dataType === pc.TYPE_INT8) copyRaw(it.mesh, pc.SEMANTIC_NORMAL, u8, at.n, stride, it.first, 3);
      else { const N = floats(it.mesh, pc.SEMANTIC_NORMAL, 3); if (M) cof.invertMat4(M).transpose(); for (let i = 0; i < n; i++) { p.set(N[i * 3], N[i * 3 + 1], N[i * 3 + 2]); if (M) cof.transformVector(p, p); p.normalize(); const o = (it.first + i) * stride + at.n; i8[o] = Math.round(p.x * 127); i8[o + 1] = Math.round(p.y * 127); i8[o + 2] = Math.round(p.z * 127); } }
    }
    if (color) { copyRaw(it.mesh, pc.SEMANTIC_COLOR, u8, at.c, stride, it.first, 4); if (it.id !== undefined) for (let i = 0; i < n; i++) u8[(it.first + i) * stride + at.c + 3] = it.id * 16; }
    if (uv0) copyRaw(it.mesh, pc.SEMANTIC_TEXCOORD0, u8, at.u0, stride, it.first, 2 * BYTES[uv0.dataType]);
    if (uv1) copyRaw(it.mesh, pc.SEMANTIC_TEXCOORD1, u8, at.u1, stride, it.first, 2 * BYTES[uv1.dataType]);
    if (bone) for (let i = 0; i < n; i++) f[(it.first + i) * S4 + at.b / 4] = it.bone;
    const I = indicesOf(it.mesh); for (let k = 0; k < I.length; k++) idx[it.start + k] = I[k] + it.first;
  }
  const mesh = new pc.Mesh(dev); mesh.vertexBuffer = new pc.VertexBuffer(dev, new pc.VertexFormat(dev, desc), nv, { data: buf });
  mesh.indexBuffer[0] = new pc.IndexBuffer(dev, nv > 65535 ? pc.INDEXFORMAT_UINT32 : pc.INDEXFORMAT_UINT16, ni, bone ? pc.BUFFER_DYNAMIC : pc.BUFFER_STATIC, idx.buffer.slice(0));
  mesh.primitive[0] = { type: pc.PRIMITIVE_TRIANGLES, base: 0, baseVertex: 0, count: ni, indexed: true };
  mesh.aabb = new pc.BoundingBox(new pc.Vec3((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2), new pc.Vec3((hi[0] - lo[0]) / 2, (hi[1] - lo[1]) / 2, (hi[2] - lo[2]) / 2));
  return { mesh, idx };
}
function piece(root, name, mesh, mat, receive) {
  const e = new pc.Entity('Gop_' + name), mi = new pc.MeshInstance(mesh, mat); mi.cull = true;
  e.addComponent('render', { meshInstances: [mi], castShadows: false, receiveShadows: receive }); root.addChild(e); return mi;
}

// one material that paints like each of `mats` (all storybook materials with the same maps): the look is chosen per vertex
function uber(mats) {
  const m = mats[0].clone(); if (mats.length === 1) return m;
  const windy = mats.findIndex((x) => x.getShaderChunks(GL()).get('transformVS'));
  for (const [lang, open, id, vid] of [[GL(), 'float', 'int sbLook = int(vVertexColor.a * 15.9375 + 0.5);', 'int(vertex_color.a * 15.9375 + 0.5)'], [WG(), 'f32', 'let sbLook: i32 = i32(vVertexColor.a * 15.9375 + 0.5);', 'i32(vertex_color.a * 15.9375 + 0.5)']]) {
    const C = m.getShaderChunks(lang), ends = mats.map((x) => x.getShaderChunks(lang).get('endPS')); if (ends.some((x) => !x)) throw new Error('gop: no storybook look');
    C.set('endPS', `\n  ${id}\n` + ends.map((s, i) => `${i ? '  else ' : '  '}${i < ends.length - 1 ? `if (sbLook == ${i}) ` : ''}{\n${s}\n  }\n`).join(''));
    if (windy < 0) continue;
    const W = mats[windy].getShaderChunks(lang); C.set('litUserDeclarationVS', W.get('litUserDeclarationVS'));
    const src = W.get('transformVS'), out = src.replace(/(sbWMask(?:: f32)? = )(clamp\([^;]*\));/, (_, a, b) => `${a}${b} * ${open}(${vid} == ${windy});`); if (out === src) throw new Error('gop: wind not found'); C.set('transformVS', out);
  }
  return m;
}
const windOf = (m) => m.getShaderChunks(GL()).get('transformVS') || '';

export function gopWorld(app, root, ent) {
  const t0 = performance.now(), groups = {}, solid = [], leafy = [], gone = []; ent.syncHierarchy?.(); root.syncHierarchy();
  for (const rc of ent.findComponents('render')) {
    const name = rc.entity.name, m = name.match(/^Z_([^_]+)__([^_]+)__([^_]+)__(lm|no)/), terrain = /^Terrain_World/.test(name); if (!m && !terrain) continue;
    const [, zone, prof, tx, lm] = m || [0, 'all', 'terrain', 'none', 'no']; if (prof === 'glow' || prof === 'distant' || rc.meshInstances.length !== 1) continue;
    const mi = rc.meshInstances[0], it = { mesh: mi.mesh, mat: mi.node.getWorldTransform().clone(), mi, prof, rc }, wind = windOf(mi.material);
    if (rc.castShadows) (wind ? leafy : solid).push(it);
    (groups[tx === 'none' ? `${zone}_${lm}` : `${tx}_${lm}`] ||= []).push(it); gone.push(it);
  }
  for (const [k, items] of Object.entries(groups)) {
    const looks = [], mats = []; for (const it of items) { const s = it.mi.material.getShaderChunks(GL()).get('endPS') + windOf(it.mi.material); let i = looks.indexOf(s); if (i < 0) { i = looks.push(s) - 1; mats.push(it.mi.material); } it.id = i; }
    const { mesh } = merge(app, items, { uv0: /^(a|b|c|all|[a-z]\d*)_/.test(k) && !el(items[0].mesh, pc.SEMANTIC_TEXCOORD0) ? null : items[0].mi.material.diffuseMap && el(items[0].mesh, pc.SEMANTIC_TEXCOORD0), uv1: items[0].mi.material.lightMap && el(items[0].mesh, pc.SEMANTIC_TEXCOORD1), color: true });
    const mat = uber(mats); mat.update(); const one = piece(root, 'the_' + k, mesh, mat, true); if (AB) ab.world.push(one);
  }
  const layer = app.scene.layers.getLayerById(pc.LAYERID_WORLD), casters = [];   // pieces that only throw shadows: never drawn on the screen, only into the shadow map
  for (const [nm, l] of [['dac', solid], ['la', leafy]]) if (l.length) { const { mesh } = merge(app, l, { normal: false }), mat = l[0].mi.material.clone(); mat.lightMap = null; mat.diffuseMap = null; mat.update(); const e = new pc.Entity('GopBong_' + nm); root.addChild(e); const mi = new pc.MeshInstance(mesh, mat, e); mi.castShadow = true; mi.cull = false; casters.push(mi); }
  layer.addShadowCasters(casters);
  if (AB) { ab.casters = casters; ab.old = gone.map((it) => it.rc); for (const rc of ab.old) rc.enabled = false; } else for (const it of gone) { const me = it.mesh; it.rc.entity.destroy(); if (me.vertexBuffer) me.destroy(); }
  (window.__gopT ||= {}).world = Math.round(performance.now() - t0); console.info('GOP_WORLD', { from: gone.length, to: Object.keys(groups).length, shadow: `${solid.length + leafy.length} -> ${casters.length}`, ms: Math.round(performance.now() - t0) });
}

// ───────────────────────── moving pieces
class Places extends pc.SkinInstance {
  constructor(dev, nodes) { super(); this.dev = dev; this.nodes = nodes; this.init(dev, nodes.length); }
  updateMatrices() {} _updateMatrices() {}
  updateMatrixPalette() { const mp = this.matrixPalette; this.nodes.forEach((nd, i) => { const e = nd.getWorldTransform().data, b = i * 12; mp[b] = e[0]; mp[b + 1] = e[4]; mp[b + 2] = e[8]; mp[b + 3] = e[12]; mp[b + 4] = e[1]; mp[b + 5] = e[5]; mp[b + 6] = e[9]; mp[b + 7] = e[13]; mp[b + 8] = e[2]; mp[b + 9] = e[6]; mp[b + 10] = e[10]; mp[b + 11] = e[14]; }); this.uploadBones(this.dev); }
}
// pieces may be squashed unevenly (['size', …, [1, .6, 1]]): normals need the inverse-transpose, which the engine's batching leaves out
const NRM = { gl: 'mat3 dNormalMatrix;\nvec3 getNormal() {\n  vec3 a = dModelMatrix[0].xyz, b = dModelMatrix[1].xyz, c = dModelMatrix[2].xyz;\n  dNormalMatrix = mat3(cross(b, c), cross(c, a), cross(a, b));\n  return normalize(dNormalMatrix * getLocalNormal(vertex_normal)) * sign(dot(a, cross(b, c)));\n}\n',
  wg: 'var<private> dNormalMatrix: mat3x3f;\nfn getNormal() -> vec3f {\n  let a: vec3f = dModelMatrix[0].xyz; let b: vec3f = dModelMatrix[1].xyz; let c: vec3f = dModelMatrix[2].xyz;\n  dNormalMatrix = mat3x3f(cross(b, c), cross(c, a), cross(a, b));\n  return normalize(dNormalMatrix * getLocalNormal(vertex_normal)) * sign(dot(a, cross(b, c)));\n}\n' };
const black = (c) => !c || (c.r === 0 && c.g === 0 && c.b === 0);

export function createGop(app, root, zones) {
  const Z = Object.entries(zones), zoneAt = (x) => Z.reduce((a, b) => (Math.abs(b[1] - x) < Math.abs(a[1] - x) ? b : a))[0], groups = [];
  const calm = (it) => it.mi.material === it.mat && it.mat.opacity === it.op && it.mat.blendType === it.bl && black(it.mat.emissive) === it.dark;
  function group(name, items, { share = false, bucket } = {}) {
    if (items.length < 2) return;
    const m0 = items[0].mi.material, M0 = items[0].mi.mesh, lit = m0.useLighting;
    items.forEach((it, i) => { it.mesh = it.mi.mesh; it.bone = i; it.mat = null; });
    const { mesh, idx } = merge(app, items, { uv0: (m0.diffuseMap || m0.opacityMap || m0.emissiveMap) && el(M0, pc.SEMANTIC_TEXCOORD0), color: el(M0, pc.SEMANTIC_COLOR), bone: true, normal: lit });
    const mat = share ? m0 : m0.clone(); if (!share) { mat.diffuse = (m0.__d0 || m0.diffuse).clone(); if (lit) { mat.getShaderChunks(GL()).set('normalVS', NRM.gl); if (WG()) mat.getShaderChunks(WG()).set('normalVS', NRM.wg); } mat.update(); }
    const mi = piece(root, name, mesh, mat, false); mi.batching = true; mi.skinInstance = new Places(app.graphicsDevice, items.map((it) => it.mi.node)); mi._updateAabb = false; if (bucket !== undefined) mi.drawBucket = bucket;
    items.forEach((it) => { it.mat = it.mi.material; it.op = it.mat.opacity; it.bl = it.mat.blendType; it.dark = black(it.mat.emissive); });
    groups.push({ mi, items, idx, out: idx.slice(0), box: new pc.BoundingBox(), key: '', ib: mesh.indexBuffer[0], prim: mesh.primitive[0] });
  }
  function update() {
    if (!ab.on) { for (const g of groups) { g.mi.visible = false; for (const it of g.items) it.mi.visible = true; } return; }
    for (const g of groups) {
      let key = '', any = false;
      for (const it of g.items) {
        const ok = calm(it), on = ok && it.mi.node.enabled && it.rc.enabled; it.mi.visible = !ok; key += !on ? 0 : it.mi.node.worldScaleSign < 0 ? 2 : 1;   // 2 = mirrored (a butterfly's other wing): its triangles are wound the other way round
        if (on) { const b = it.mi.aabb; if (any) g.box.add(b); else g.box.copy(b); any = true; }
      }
      if (key !== g.key) { g.key = key; let n = 0; for (const it of g.items) if (key[it.bone] !== '0') { g.out.set(g.idx.subarray(it.start, it.start + it.count), n); if (key[it.bone] === '2') for (let k = n; k < n + it.count; k += 3) { const q = g.out[k + 1]; g.out[k + 1] = g.out[k + 2]; g.out[k + 2] = q; } n += it.count; } if (n) { new g.out.constructor(g.ib.lock()).set(g.out.subarray(0, n)); g.ib.unlock(); } g.prim.count = n; }
      g.mi.visible = any; if (any) { g.mi.aabb = g.box; g.mi._aabbVer = 0; }
    }
  }
  app.on('prerender', update);
  return { groups, update,
    // roots: entities whose pieces may be drawn together; anything see-through, unusual or alone is left as it is
    add(name, roots, zoneOf) {
      const by = {}, tex = new Map(), tid = (t) => { if (!t) return 0; if (!tex.has(t)) tex.set(t, tex.size + 1); return tex.get(t); };
      for (const r of roots) for (const rc of r.findComponents('render')) for (const mi of rc.meshInstances) {
        const m = mi.material, P = mi.mesh.primitive[0]; if (!m || m.blendType !== pc.BLEND_NONE || !m.useLighting || !P.indexed || P.type !== pc.PRIMITIVE_TRIANGLES || mi.instancingData || mi.skinInstance || !mi.visible || rc.castShadows || windOf(m) || m.normalMap || m.lightMap || m.alphaTest) continue;
        const d = m.__d0 || m.diffuse, z = zoneOf?.(r) || zoneAt(mi.aabb.center.x), k = [z, tid(m.diffuseMap), tid(m.emissiveMap), tid(m.opacityMap), m.gloss, m.specular.r, d.r, d.g, d.b, m.emissive.r, m.cull, m.twoSidedLighting, m.getShaderChunks(GL()).get('endPS'), mi.mesh.vertexBuffer.format.elements.map((e) => e.name + e.dataType + e.numComponents).join()].join('|');
        (by[k] ||= []).push({ mi, rc });
      }
      Object.entries(by).forEach(([k, l], i) => group(`${name}_${k[0]}${i}`, l));
    },
    // the round shadows under the friends: one shared see-through material, drawn first among the see-through things because they lie on the ground
    blobs(ents) { const l = ents.flatMap((e) => e.findComponents('render').flatMap((rc) => rc.meshInstances.map((mi) => ({ mi, rc })))); if (l.length > 1 && l.every((x) => x.mi.material === l[0].mi.material)) group('bongchan', l, { share: true, bucket: 128 }); },
    done(t0) { (window.__gopT ||= {}).moving = Math.round(performance.now() - t0); console.info('GOP_MOVING', { groups: groups.length, pieces: groups.reduce((a, g) => a + g.items.length, 0), ms: Math.round(performance.now() - t0) }); },
  };
}
if (AB) window.__gopAB = (on) => { ab.on = on; for (const mi of ab.world) mi.visible = on; for (const mi of ab.casters) mi.castShadow = on; for (const rc of ab.old) rc.enabled = !on; pc.Application.getApplication().root.findByName('PrimarySun').light.shadowUpdateMode = pc.SHADOWUPDATE_THISFRAME; };
