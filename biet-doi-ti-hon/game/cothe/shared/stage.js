import {atlas} from "./atlas.js"
// Kho Báu Chữ Nghĩa — shared, data-driven stage for every chapter (Story Kit v9 shell, engine files untouched).
// A chapter only supplies data: chapter-script.js (cast, props, scenes) + models/world.glb + world.json (made by tools/blender/worldlib.py).
// See GUIDE.md for the full command list.
import { applyStorybookShader, setStorybookTime } from '../engine/storybook-shader.js';
import { buildInstancedMeadow } from '../engine/meadow-instanced.js';
import { buildWatercolorTreeBillboards } from '../engine/tree-billboards.js';
import { bootMark } from '../engine/book-fixes.js';
import { loadPalettePreset, loadGlbContainer, startPerfMonitor } from '../engine/world-helpers-v9.js';
import { installGpuWatchdog, loadContainer, loadTexture, createCamera, createStarFx } from './chapter-kit.js?v=7';
import { createSky, MOODS } from './sky.js';
import { createEmitters } from './emitters.js';
import { createChoreo } from './choreo.js?v=7';
import { createDressing } from './dress.js';

const lin = (h) => { const c = new pc.Color().fromString(h); return [c.r, c.g, c.b].map((v) => Math.pow(v, 2.2)); };
const mixN = (a, b, e) => a + (b - a) * e;
const mixA = (a, b, e) => a.map((v, i) => mixN(v, b[i], e));
const hexRgb = (h) => { const c = new pc.Color().fromString(h); return [c.r, c.g, c.b]; };
export const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);

// ───────────────────────── world.glb: one mesh per zone + material, named Z_<zone>__<profile>__<texture>__<lm|no>
const TEX_DIR = '../shared/tex/';
async function loadWorld(app, root, script, helpers) {
  const v = script.v || 1;
  const J = await fetch(`./world.json?v=${v}.2`).then((r) => r.json());
  const texNames = J.tex || [];
  const [{ key: palettePreset, preset, LT, SH: SH0 }, asset, lightmap, ...texs] = await Promise.all([
    loadPalettePreset('../engine/palette-lock.json', script.palettePreset || 'a-day-out-meadow'),
    loadGlbContainer(app, `./models/world.glb?v=${v}`),
    J.lightmap ? loadTexture(app, `./textures/${J.lightmap}?v=${v}`) : null,
    ...texNames.map((n) => loadTexture(app, n === 'signs' ? `./textures/signs.webp?v=${v}` : `${TEX_DIR}${n}.webp?v=1`)),
  ]);
  // wood shades toward blue like the rest of the set, so warm interiors keep the kit's cool shadows
  SH0.wood = { ...SH0.wood, shadeTintMul: [0.62, 0.58, 0.78], shadeCol: [0.27, 0.27, 0.46], shadeBlend: 0.46 };
  const SH = J.snow ? { ...SH0,
    foliage: { ...SH0.foliage, litMult: [1, 1, 1], shadeCol: [0.34, 0.42, 0.58], shadeBlend: 0.55 },
    grass: { ...SH0.grass, litMult: [1.02, 1, 0.96], shadeCol: [0.36, 0.38, 0.52], shadeBlend: 0.5 },
    snow: { ...SH0.terrain, litMult: [1, 1, 1], shadeCol: [0.50, 0.60, 0.86], shadeBlend: 0.55, pastelLift: [0.01, 0.012, 0.02] } }
    : { ...SH0, sandy: { ...SH0.terrain, litMult: [1.02, 0.99, 0.90], shadeCol: [0.42, 0.34, 0.36], shadeBlend: 0.5 } };
  app.scene.fog.type = pc.FOG_LINEAR;
  app.scene.fog.color = new pc.Color().fromString(LT.fogColor || '#cdeaea');
  app.scene.fog.start = LT.fogStart ?? 30; app.scene.fog.end = LT.fogEnd ?? 82;
  if (lightmap) { lightmap.addressU = pc.ADDRESS_CLAMP_TO_EDGE; lightmap.addressV = pc.ADDRESS_CLAMP_TO_EDGE; }
  const tex = {};
  texNames.forEach((n, i) => { const t = texs[i]; tex[n] = t; if (t) { t.anisotropy = 8; const m = n === 'signs' ? pc.ADDRESS_CLAMP_TO_EDGE : pc.ADDRESS_REPEAT; t.addressU = m; t.addressV = m; } });
  const ent = asset.resource.instantiateRenderEntity({ castShadows: false, receiveShadows: true });
  root.addChild(ent);
  const glows = {}, stats = { tris: 0, meshes: 0, uv1: 0 };
  for (const rc of ent.findComponents('render')) {
    let node = rc.entity;
    while (node.parent && node.parent !== ent && !/^(Z_|Terrain_World)/.test(node.name)) node = node.parent;
    const name = node.name;
    if(script.n!==1 && (/^Z_[bc]__/.test(name)||name.startsWith('Z_all__wood')))rc.enabled=false;
    const [zn, prof, tx, lm] = name.startsWith('Z_') ? name.slice(2).split('__') : ['all', 'terrain', 'none', 'no'];
    const glow = prof === 'glow', far = prof === 'distant';
    rc.castShadows = !glow && !far && prof !== 'terrain' && prof !== 'roofo' && tx !== 'dirt';
    rc.receiveShadows = !glow && !far;
    for (const mi of rc.meshInstances) {
      mi.cull = true; stats.meshes++; stats.tris += (mi.mesh.primitive[0].count || 0) / 3;
      if (mi.mesh.vertexBuffer?.format?.elements?.some((e) => e.name === pc.SEMANTIC_TEXCOORD1)) stats.uv1++;
      const m = mi.material.clone(); mi.material = m;
      if (glow) {
        m.useLighting = false; m.useFog = false; m.diffuse = new pc.Color(0, 0, 0); m.diffuseVertexColor = false;
        m.emissive = new pc.Color(1, 1, 1); m.emissiveVertexColor = true; m.update(); (glows[zn] ||= []).push({ m, rc }); m.__unlit = true; continue;
      }
      m.gloss = 0.05; m.useMetalness = false; m.specular = new pc.Color(0.03, 0.03, 0.03); m.diffuseVertexColor = true;
      if (tex[tx]) { m.diffuseMap = tex[tx]; if (tx !== 'signs') m.diffuseMapTiling = new pc.Vec2(64, 64); }
      if (lightmap && lm === 'lm') { m.lightMap = lightmap; m.lightMapUv = 1; }
      const P = prof === 'terrain' ? (J.snow ? 'snow' : J.theme === 'desert' ? 'sandy' : 'terrain') : prof === 'snow' ? 'snow' : prof === 'roofo' ? 'roof' : prof;
      applyStorybookShader(m, SH[P] ? P : 'prop', SH, LT); m.update();
    }
  }
  const ground = groundSampler(J);
  if (J.trees.length) {
    const marks = J.trees.map(([x, y, z, s]) => ({ entity: { name: 'Inst_TreeCanopy', getPosition: () => ({ x, y, z }), getLocalScale: () => ({ x: s, y: s, z: s }) } }));
    buildWatercolorTreeBillboards(app, root, { findComponents: () => marks }, LT);
    leafRamp(root.findByName('TreeBillboardCanopies')?.render?.meshInstances?.[0]?.material, J.leaf);
  }
  buildInstancedMeadow(app, root, { findComponents: () => [] }, SH, LT);
  plantMeadow(app, root, J, ground);
  const waters = J.water.map((w) => waterPlane(app, root, w, SH, LT, J));
  return { ent, J, glows, stats, palettePreset, preset, LT, SH, ground, waters };
}

function b64(s) { const b = atob(s), a = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) a[i] = b.charCodeAt(i); return a; }
function groundSampler(J) {
  const M = J.meadow, mask = b64(M.mask), h = new Uint16Array(b64(M.h).buffer);
  const at = (arr, x, z) => {
    const u = Math.max(0, Math.min(M.nx - 1.001, (x - M.x0) / M.cs)), w = Math.max(0, Math.min(M.nz - 1.001, (z - M.z0) / M.cs));
    const i = Math.floor(u), j = Math.floor(w), a = u - i, b = w - j, k = j * M.nx + i;
    return (arr[k] * (1 - a) + arr[k + 1] * a) * (1 - b) + (arr[k + M.nx] * (1 - a) + arr[k + M.nx + 1] * a) * b;
  };
  return { mask: (x, z) => at(mask, x, z) / 255, h: (x, z) => at(h, x, z) * M.hs + M.hmin, M };
}

// the chapter's own leaf colours in the kit's canopy shader, plus a grade uniform for dusk / night
function leafRamp(m, leaf) {
  if (!m) return;
  const L = leaf.map(lin), f = (a) => a.map((v) => v.toFixed(3)).join(', ');
  const sub = (src, vec) => src.replace(new RegExp(`(c([0-3])(?:: vec3f)? = )${vec}\\([^)]*\\)`, 'g'), (_, p, i) => `${p}${vec}(${f(L[i])})`);
  const g = m.getShaderChunks(pc.SHADERLANGUAGE_GLSL);
  g.set('litUserDeclarationPS', (g.get('litUserDeclarationPS') || '') + 'uniform vec3 uSbGrade;\n');
  g.set('endPS', sub(g.get('endPS'), 'vec3').replace('toneMap(wcCol)', 'toneMap(wcCol * uSbGrade)'));
  if (pc.SHADERLANGUAGE_WGSL) {
    const w = m.getShaderChunks(pc.SHADERLANGUAGE_WGSL);
    if (w.get('endPS')) {
      w.set('litUserDeclarationPS', (w.get('litUserDeclarationPS') || '') + 'uniform uSbGrade: vec3f;\n');
      w.set('endPS', sub(w.get('endPS'), 'vec3f').replace('toneMap(wcCol)', 'toneMap(wcCol * uniform.uSbGrade)'));
    }
  }
  m.setParameter('uSbGrade', [1, 1, 1]); m.__canopy = true; m.update();
}

function rng(s) { return () => { s |= 0; s = (s + 0x6d2b79f5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function instBuf(app, list) {
  const vb = new pc.VertexBuffer(app.graphicsDevice, pc.VertexFormat.getDefaultInstancingFormat(app.graphicsDevice), list.length, { usage: pc.BUFFER_STATIC });
  const d = new Float32Array(vb.lock()), m = new pc.Mat4(), q = new pc.Quat(), p = new pc.Vec3(), s = new pc.Vec3();
  list.forEach((t, i) => { m.setTRS(p.set(t[0], t[1], t[2]), q.setFromEulerAngles(t[3], t[4], t[5]), s.set(t[6], t[7], t[8])); d.set(m.data, i * 16); });
  vb.unlock(); return vb;
}
// kit grass tuft + kit wildflowers, replanted over this chapter's own ground (mask keeps paths, floors, water and houses clear)
function plantMeadow(app, root, J, G) {
  const M = G.M, x0 = M.x0, x1 = M.x0 + (M.nx - 1) * M.cs, R = rng(977), W = x1 - x0;
  const grass = root.findByName('InstancedGrassCarpet'), gmi = grass.render.meshInstances[0];
  const c = document.createElement('canvas'); c.width = 4; c.height = 64;
  const g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 64);
  [0, 0.22, 0.6, 1].forEach((s, i) => gr.addColorStop(s, J.grass[i])); g.fillStyle = gr; g.fillRect(0, 0, 4, 64);
  const t = new pc.Texture(app.graphicsDevice, { width: 4, height: 64, format: pc.PIXELFORMAT_SRGBA8 ?? pc.PIXELFORMAT_RGBA8, mipmaps: false, addressU: pc.ADDRESS_CLAMP_TO_EDGE, addressV: pc.ADDRESS_CLAMP_TO_EDGE, flipY: true });
  t.setSource(c); gmi.material.diffuseMap = t; gmi.material.update();
  const n = Math.round(W * 470 * J.density), N = Math.max(1, Math.round(W / 13)), parts = Array.from({ length: N }, () => []);
  for (let i = 0; i < n; i++) {
    const b = R(), x = x0 + R() * W, z = b < 0.74 ? -7 + R() * 10.8 : b < 0.88 ? -14 + R() * 7.2 : 1.5 + R() * 2.8, k = G.mask(x, z);
    if ((x > -6 && J.name !== "ch01") || k < 0.14 || (k < 0.6 && R() > k)) continue;
    const wave = 0.86 + 0.2 * Math.sin(x * 0.7 + z * 0.4) + 0.12 * Math.sin(x * 1.7 - z * 1.1);
    parts[Math.min(N - 1, Math.floor((x - x0) / W * N))].push([x, G.h(x, z), z, (R() - 0.5) * 10, 52 + (R() - 0.5) * 72, (R() - 0.5) * 10, 0.85 + R() * 0.45, (0.68 + R() * 0.56) * wave * (0.28 + 0.72 * k), 0.95 + R() * 0.25]);
  }
  const mis = parts.map((p, i) => {
    if (!p.length) return null;
    const mi = new pc.MeshInstance(gmi.mesh, gmi.material); mi.setInstancing(instBuf(app, p), false); mi.cull = true;
    mi.setCustomAabb(new pc.BoundingBox(new pc.Vec3(x0 + (i + 0.5) * W / N, 1, -4.8), new pc.Vec3(W / N / 2 + 0.4, 5, 9.6))); return mi;
  }).filter(Boolean);
  grass.render.meshInstances = mis;
  const KEY = { PinkCosmos: 'pink', LavenderSpike: 'lavender', CreamDaisy: 'daisy', Buttercup: 'butter', SkyBlushFlora: 'blue' };
  for (const e of root.find((o) => String(o.name).startsWith('InstancedFlower_'))) {
    const k = J.flowers[KEY[e.name.slice(16)]] || 0;
    if (!k) { e.enabled = false; continue; }
    const L = [], drifts = Math.round(W / 3.1 * Math.min(1.8, 0.5 + k * 0.5));
    for (let d = 0; d < drifts; d++) {
      const cx = x0 + R() * W, cz = R() < 0.5 ? -5.6 + R() * 5 : 1.2 + R() * 1.5, r = 0.7 + R() * 1.1, m = Math.round(21 * Math.min(2.4, k) * (0.7 + R() * 0.6));
      for (let i = 0; i < m; i++) {
        const a = R() * 6.283, q = Math.sqrt(R()) * r, x = cx + Math.cos(a) * q * 1.4, z = cz + Math.sin(a) * q * 0.8;
        if ((x > -6 && J.name !== "ch01") || G.mask(x, z) < 0.55) continue;
        const s = 0.75 + R() * 0.5; L.push([x, G.h(x, z), z, (R() - 0.5) * 14, R() * 360, (R() - 0.5) * 14, s, s * (0.85 + R() * 0.35), s]);
      }
    }
    if (!L.length) { e.enabled = false; continue; }
    e.render.meshInstances[0].setInstancing(instBuf(app, L), false);
  }
}

// painted water: a soft ripple texture that drifts; one draw per pond / sea
function waterPlane(app, root, [x0, x1, z0, z1, y], SH, LT, J) {
  const S = 256, c = document.createElement('canvas'); c.width = c.height = S; const g = c.getContext('2d'), R = rng(41);
  const pal = J.waterCol || ['#7cc8e4', '#a8e0ee', '#58acd4', '#e6fafc'];
  g.fillStyle = pal[0]; g.fillRect(0, 0, S, S); g.lineCap = 'round';
  for (let i = 0; i < 210; i++) {
    const x = R() * S, yy = R() * S, w = 14 + R() * 46, k = R(); g.strokeStyle = k < 0.42 ? pal[2] : k < 0.86 ? pal[1] : pal[3]; g.globalAlpha = k > 0.86 ? 0.8 : 0.42; g.lineWidth = k > 0.86 ? 1.6 : 2 + R() * 4;
    for (const ox of [-S, 0, S]) { g.beginPath(); g.moveTo(x + ox, yy); g.quadraticCurveTo(x + ox + w / 2, yy - 4 - R() * 3, x + ox + w, yy); g.stroke(); }
  }
  const t = new pc.Texture(app.graphicsDevice, { width: S, height: S, format: pc.PIXELFORMAT_SRGBA8 ?? pc.PIXELFORMAT_RGBA8, mipmaps: true, anisotropy: 8 }); t.setSource(c);
  const X0 = x0 - 1.5, X1 = x1 + 1.5, Z0 = z0 - 1.5, Z1 = z1 + 1.5, k = 0.28;
  const mesh = pc.createMesh(app.graphicsDevice, [X0, 0, Z1, X1, 0, Z1, X1, 0, Z0, X0, 0, Z0], { normals: [0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0], uvs: [X0 * k, -Z1 * k, X1 * k, -Z1 * k, X1 * k, -Z0 * k, X0 * k, -Z0 * k], indices: [0, 1, 2, 0, 2, 3] });
  const m = new pc.StandardMaterial(); m.diffuseMap = t; m.useMetalness = false; m.gloss = 0.05; m.specular = new pc.Color(0.03, 0.03, 0.03);
  applyStorybookShader(m, 'distant', SH, LT); m.update();
  const e = new pc.Entity('Water'); e.addComponent('render', { meshInstances: [new pc.MeshInstance(mesh, m)], castShadows: false, receiveShadows: false }); e.setPosition(0, y, 0); root.addChild(e);
  return { e, m, y, update(tm) { m.diffuseMapOffset = new pc.Vec2((tm * 0.012) % 1, Math.sin(tm * 0.3) * 0.02); m.update(); e.setPosition(0, y + Math.sin(tm * 0.8) * 0.012, 0); } };
}

const unglow = (e) => { for (const [mi, c] of e.__mats0 || []) { mi.material.emissive = c.clone(); mi.material.update(); } };
const world_unfade = (e) => { if (e.__faded) window.__story?.world?.unfade?.(e); };
// ───────────────────────── props: sculpted GLBs with a home pose; `node` parts can be moved on their own
function createProps(app, root, SH, LT) {
  const rec = {}, props = {};
  function fill(h, asset, { scale = 1, glass = [], glowNodes = [] } = {}) {
    const wrap = new pc.Entity('fit'), inst = asset.resource.instantiateRenderEntity({ castShadows: false, receiveShadows: false });
    wrap.addChild(inst); h.addChild(wrap); wrap.setLocalScale(scale, scale, scale);
    for (const rc of inst.findComponents('render')) for (const mi of rc.meshInstances) {
      mi.cull = true;
      const m = mi.material.clone(), n = rc.entity.name; m.useMetalness = false; m.gloss = 0.08; m.specular = new pc.Color(0.05, 0.05, 0.05);
      if (n.startsWith('glass') || glass.includes(n)) { m.opacity = n.startsWith('glassy') ? 0.45 : 0.24; m.blendType = pc.BLEND_NORMAL; m.depthWrite = false; m.gloss = 0.7; }
      applyStorybookShader(m, 'propClean', SH, LT); m.update(); mi.material = m;
    }
    inst.forEach?.((e) => { e.__rest = { p: e.getLocalPosition().clone(), r: e.getLocalRotation().clone(), s: e.getLocalScale().clone() }; });
    h.__wrap = wrap;
  }
  return { rec, props, fill,
    add(key, asset, home, opts = {}) {
      const h = new pc.Entity('Prop_' + key); root.addChild(h); rec[key] = { ent: h, home, opts }; props[key] = h; h.__key = key;
      h.__ready = Promise.resolve(asset).then((a) => { if (a) fill(h, a, opts); return h; }); this.reset(key); return h;
    },
    reset(key) {
      const r = rec[key]; if (!r) return; const h = r.ent;
      if (h.parent !== root) h.reparent(root);
      h.setLocalPosition(...r.home.pos); h.setLocalEulerAngles(...(r.home.rot || [0, 0, 0])); h.setLocalScale(1, 1, 1); h.enabled = !r.opts.hidden; h.__anim = null; world_unfade(h); h.__wrap?.forEach?.((e) => world_unfade(e));
      h.__wrap?.forEach?.((e) => { if (e.__rest) { e.setLocalPosition(e.__rest.p); e.setLocalRotation(e.__rest.r); e.setLocalScale(e.__rest.s); } if (e !== h) e.enabled = !(r.opts.off || []).includes(e.name); unglow(e); }); unglow(h);
    },
    node(ref) { const [k, n] = String(ref).split('/'); const h = props[k]; if (!h) return null; return n ? h.findByName(n) : h; },
  };
}

// ───────────────────────── light: mood keys blend; the cast, props, world, trees and sky all follow
function createLight(app, root, W, sky, sceneMoods) {
  const canopy = root.findByName('TreeBillboardCanopies')?.render?.meshInstances?.[0]?.material;
  const key = (k) => { const [mood, zone] = k.split('@'); return { ...MOODS[mood], ...(sceneMoods[mood] || {}), cx: W.J.zones[zone] ?? 0, name: mood }; };
  let last = [1, 1, 1], tk = '', tick = 0;
  function grade(tint, force) {
    last = tint; const s = tint.map((v) => v.toFixed(3)).join(); if (s === tk && !force) return; tk = s; const done = new Set();
    for (const rc of app.root.findComponents('render')) for (const mi of rc.meshInstances) {
      const m = mi.material; if (!m || done.has(m) || m.__unlit || m === canopy || !m.useLighting || !m.diffuse) continue; done.add(m);
      if (!m.__d0) { if (tint.every((v) => v === 1)) continue; m.__d0 = m.diffuse.clone(); }
      m.diffuse = new pc.Color(m.__d0.r * tint[0], m.__d0.g * tint[1], m.__d0.b * tint[2]); m.update();
    }
    canopy?.setParameter('uSbGrade', tint);
  }
  const api = { current: null,
    mix(a, b, e) {
      const A = key(a), B = key(b), settled = e <= 0 || e >= 1, cx = mixN(A.cx, B.cx, e), d = mixA(A.dir, B.dir, e), s = app.root.findByName('PrimarySun');
      if (s) {
        s.light.color = new pc.Color(...mixA(hexRgb(A.sun), hexRgb(B.sun), e)); s.light.intensity = mixN(A.k, B.k, e);
        s.setPosition(cx + d[0], d[1], d[2]); s.lookAt(cx, 0, -1); s.rotateLocal(90, 0, 0);
        if (settled || tick % 8 === 0) s.light.shadowUpdateMode = pc.SHADOWUPDATE_THISFRAME;
      }
      if (settled || tick % 3 === 0) grade(mixA(A.tint, B.tint, e), false);
      tick++;
      app.scene.ambientLight = new pc.Color(...mixA(A.ambient, B.ambient, e)); app.scene.exposure = mixN(A.exposure, B.exposure, e);
      const cam = app.root.findByName('MainCamera'); if (cam) cam.camera.clearColor = new pc.Color(...mixA(A.clear, B.clear, e));
      app.scene.fog.color = new pc.Color(...mixA(hexRgb(A.fog), hexRgb(B.fog), e));
      sky.set(A, B, e);
      const gl = mixN(A.glow, B.glow, e);
      for (const list of Object.values(W.glows)) for (const { m, rc } of list) {   // lamps and windows fade in over the painted glass, never through black
        rc.enabled = gl > 0.04; const o = Math.min(1, gl * 1.25), c = 0.8 + 0.2 * gl; m.emissive = new pc.Color(c, c, c); m.opacity = o; m.blendType = o < 0.99 ? pc.BLEND_NORMAL : pc.BLEND_NONE; m.depthWrite = o >= 0.99; m.update(); }
    },
    apply(k) { api.current = k; api.mix(k, k, 1); api.onMood?.(k.split('@')[0]); }, regrade() { grade(last, true); },
  };
  return api;
}

// ───────────────────────── the stage the kit shell asks for
export async function buildWorldStage(app, script, helpers = {}) {
  installGpuWatchdog(app, 'cothe-gpu');
  const root = new pc.Entity('Stage_V9World'); app.root.addChild(root);
  const fix = (a) => { if (a?.resource) helpers.fixContainerForWebgpu?.(app.graphicsDevice, a.resource); return a; };
  const v = script.v || 1, cache = {};
  const SHARED = new Set(script.sharedProps || []);
  const model = (n) => (cache[n] ||= loadContainer(app, n.startsWith('../') ? `${n}.glb?v=${v}` : SHARED.has(n) ? `../shared/models/props/${n}.glb?v=1` : `./models/props/${n}.glb?v=${v}`).then(fix));
  const defs = { ...(script.props || {}) };
  const firstZone = script.scenes[0].zone, first = Object.entries(defs).filter(([, d]) => d.zone === firstZone || d.first).map(([k, d]) => model(d.model || k));
  const W = await loadWorld(app, root, script, helpers);
  const outdoors=root.children.slice()
  const landscape=atlas(app,root,script.n)
  const voyage=root.children.slice(outdoors.length)
  const hasRoom=voyage.length>3
  const rides=Object.entries(defs).filter(([,d])=>d.passenger)
  if(script.n!==1)app.on('prerender',()=>{
    const cast=window.__story?.cast
    if(!cast)return
    for(const [key,d] of rides){
     const deck=props[key],a=cast.actors[d.passenger]
     if(!deck.enabled||!a?.wrap.enabled)continue
     const p=a.wrap.getLocalPosition()
     if(deck.parent!==a.wrap)deck.reparent(a.wrap)
     deck.setLocalPosition(0,-.095,.025)
     deck.setEulerAngles(d.model==='hongcau'?-87:0,d.model==='pod'?-20:0,0)
     a.wrap.setLocalPosition(p.x,a.curY+.225,p.z)
    }
  })
  await Promise.all(first);
  const { SH, LT, J } = W, P = createProps(app, root, SH, LT), { props } = P;
  const pos = (r) => {   // a place: [x,y,z] | 'mark' | 'prop' | 'prop/node' | 'actor' | { at: place, d: [dx,dy,dz] }
    if (Array.isArray(r)) return r; if (r && typeof r === 'object') { const p = pos(r.at) || [0, 0, 0], d = r.d || [0, 0, 0]; return [p[0] + d[0], p[1] + d[1], p[2] + d[2]]; }
    if (J.marks[r]) return J.marks[r];
    const a = window.__story?.cast?.actors?.[r]; if (a) return [a.curX, (a.curY || 0) + (a.spec.height || 0.9) * 0.7, a.curZ];
    const e = P.node(r); if (e) { const q = e.getPosition(); return [q.x, q.y, q.z]; } return null;
  };
  for (const [k, d] of Object.entries(defs)) {
    const p = pos(d.at); if (!p) console.error('PROP_NO_PLACE', k, d.at);
    P.add(k, model(d.model || k), { pos: p || [0, 0, 0], rot: d.rot, zone: d.zone }, { scale: d.scale || 1, hidden: d.hidden, off: d.off, glass: d.glass });
  }
  // Move the background current independently of the interactive objects.
  const drifting=Object.entries(defs).filter(([id,d])=>id.startsWith('set')&&d.at[2]<-1.9)
  function currents(time){
    for(const [id,d] of drifting){
      const e=props[id],[x,y,z]=d.at,u=time+x*3.23
      if(d.model==='hongcau'){
        const dx=((x+time*1.25+6)%24+24)%24-6
        e.setLocalPosition(dx,y+.22*Math.sin(u*2),z)
        e.setLocalEulerAngles(32*Math.cos(u),time*34+x*30,d.rot[2])
      }else if(['nuoc','bot','virus','saoNgu','cloudbank'].includes(d.model)){
        e.setLocalPosition(x+.21*Math.cos(u*.66),y+.13*Math.sin(u*1.43),z)
        e.setLocalEulerAngles(d.rot[0],d.rot[1],d.rot[2]+7*Math.cos(u*1.25))
      }else if(['coral','cilia','tendril','tuiKhi'].includes(d.model)){
        e.setLocalEulerAngles(d.rot[0],d.rot[1],d.rot[2]+5*Math.sin(time*1.79+x))
        if(d.model==='tuiKhi'){const k=1+.14*Math.sin(time*2.23);e.setLocalScale(k,k,k)}
      }
    }
  }
  const sky = createSky(app, root, J), light = createLight(app, root, W, sky, script.moods || {});
  const camera = createCamera(app, light, { farClip: 420 }), stars = createStarFx(app, root), fx = createEmitters(app, root, { pos, script });
  fetch(`./models/world.glb?v=${v}`, { method: 'HEAD' }).then((r) => Number(r.headers.get('content-length')) || 0).catch(() => 0).then((stageBytes) => startPerfMonitor(app, { stageBytes, sceneCount: script.scenes.length, palettePreset: W.palettePreset, stageTris: Math.round(W.stats.tris), meshCount: W.stats.meshes, hasUV1: `${W.stats.uv1}/${W.stats.meshes}` }));
  const decks = J.decks, tweens = new Set(), spins = new Map();
  const world = {
    root, J, props, P, camera, lighting: light, sky, fx, pos, defs, palette: { preset: W.preset, SH, LT },
    heightFn: (x, z) => { for (const [x0, x1, line] of J.ramps || []) if (x >= x0 && x <= x1 && z >= line.at(-1)[0] && z <= line[0][0]) { let k = 1; while (z < line[k][0]) k++; const [za, ya] = line[k - 1], [zb, yb] = line[k]; return ya + (yb - ya) * (za - z) / (za - zb); } for (let i = decks.length - 1; i >= 0; i--) { const d = decks[i]; if (x >= d[0] && x <= d[1] && z >= d[2] && z <= d[3]) return d[4]; } return Math.max(0, W.ground.h(x, z)); },
    obstacles: J.obstacles, get traveling() { return camera.traveling; }, updateZoneVisibility() {},
    starFx: (p) => stars.play(pos(p) || [0, 1, 0]),
    tween(ms, fn, done) { const t = { t: 0, ms: Math.max(1, ms), fn, done }; tweens.add(t); return t; },
    spin(ref, axis, dps) { if (dps) spins.set(ref, { e: P.node(ref), axis, dps, cur: spins.get(ref)?.cur || 0 }); else spins.delete(ref); },
    cancelTweens() { tweens.clear(); },
    resetAll() { tweens.clear(); spins.clear(); fx.clear(); for (const k of Object.keys(P.rec)) P.reset(k); },
    resetZone(zone) { for (const [k, r] of Object.entries(P.rec)) if (r.home.zone === zone && !Object.values(window.__story?.cast?.actors || {}).some((a) => a.heldProp?.ent === r.ent)) { P.reset(k); for (const s of [...spins.keys()]) if (s.split('/')[0] === k) spins.delete(s); } fx.clear(zone); },
    update(el, dt = 0.016) {
      setStorybookTime(app, el); camera.update(dt); stars.update(); sky.update(el, dt); fx.update(el, dt);
      for (const w of W.waters) w.update(el);
      for (const t of [...tweens]) { t.t += dt * 1000; const k = Math.min(1, t.t / t.ms); t.fn(k); if (k >= 1) { tweens.delete(t); t.done?.(); } }
      for (const s of spins.values()) { s.cur += (s.dps - s.cur) * Math.min(1, dt * 3); s.e?.rotateLocal(s.axis === 'x' ? s.cur * dt : 0, s.axis === 'y' ? s.cur * dt : 0, s.axis === 'z' ? s.cur * dt : 0); }
      if(script.n!==1){
       const cam=app.root.findByName('MainCamera')
       const interior=cam&&cam.getPosition().x>-7.37
       for(const node of voyage.slice(0,2))node.enabled=Boolean(interior)
       for(const node of outdoors)if(node.name.startsWith("InstancedFlower_")&&hasRoom)node.enabled=false;else if(node.name==='InstancedGrassCarpet'||node===W.ent||node.name==='TreeBillboardCanopies')node.enabled=!interior&&!hasRoom
      }
      currents(el);landscape(el);dressing.update(el); world.onUpdate?.(el, dt); world.chamTick?.(dt);
    },
  };
  const dressing = createDressing(app, root, { script, J, SH, LT, load: (u) => loadContainer(app, u).then(fix), heightFn: (x, z) => world.heightFn(x, z), obstacles: J.obstacles });
  light.onMood = (n) => dressing.mood(n);
  light.apply(`${script.scenes[0].light}@${script.scenes[0].zone}`);
  Promise.all([...Object.values(P.rec).map((r) => r.ent.__ready), dressing.ready]).then(() => {
    for (const r of Object.values(P.rec)) r.ent.__wrap?.forEach?.((e) => { if ((r.opts.off || []).includes(e.name) && e.__touched === undefined) e.enabled = false; });
    light.regrade(); bootMark('all-props'); world.allReady = true; window.__propsReady = true;
  });
  bootMark('world-built');
  return world;
}
export const createChapterActions = (ctx) => createChoreo(ctx);
