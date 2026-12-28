// phatminh Ch.1 — Story Kit v9 world builder + chapter choreography.
// One seamless A Day Out garden (models/world.glb, sculpted in Blender, code-painted WebP textures, UV1 lightmap):
//   the museum "Bảo Tàng Đồ Vật" with its reading veranda at X=0, Frank's 1905 house with its porch at X=9.4,
//   joined by one stepping-stone path. The kit's watercolour tree canopies (tree-billboards.js) and velvet
//   grass + wildflowers (meadow-instanced.js) dress the whole garden.
// Interactive / moving props are separate Blender-sculpted GLBs (models/props), real size, placed in the set.
// Palette: kit preset a-day-out-meadow + storybook-shader.js on every mesh. Night and dawn are the same
// garden re-lit by the shell's single static sun (no extra lights).
import { installGpuWatchdog } from '../shared/gpu-watch.js?v=9';
import { installNavWalk } from '../shared/nav-walk.js?v=3';
import { SOFT } from './soft.js?v=1';
import { applyStorybookShader, setStorybookTime } from '../engine/storybook-shader.js';
import { buildInstancedMeadow } from '../engine/meadow-instanced.js';
import { installSubtitleSafeFrame, bootMark } from '../engine/phatminh-fixes.js?v=3';
import { createPageBook, createStepGate, openEraseStep } from '../engine/phatminh-steps.js?v=2';
import { placeSet, softDot, discs, flatMat } from '../engine/phatminh-dressing.js?v=1';
import { buildWatercolorTreeBillboards } from '../engine/tree-billboards.js';
import {
  loadPalettePreset,
  loadGlbContainer,
  createZoneVisibilityController,
  startPerfMonitor,
} from '../engine/world-helpers-v9.js';

const F = 9.4; // Frank's house zone centre (museum zone centre is X = 0)
const PROP_DIR = './models/props/';

// per-scene light: afternoon sun + blue sky (museum), soft blue moon-night and pale pink frost dawn (Frank's porch)
const LIGHTS = {
  library: { tint: [1, 1, 1], sun: '#fff4dc', k: 1.12, dir: [-6.0, 9.0, 7.5], ambient: [0.10, 0.14, 0.19], clear: [0.46, 0.79, 0.92], exposure: 0.94, sky: 'Sky_Day', glowL: 0.6, glowF: 0.0, lamp: 0.28, frost: false, snow: 0.72 },
  night: { tint: [0.64, 0.72, 1.0], sun: '#c8d4ff', k: 0.95, dir: [-4.0, 9.5, 6.5], ambient: [0.16, 0.18, 0.30], clear: [0.36, 0.42, 0.72], exposure: 1.0, sky: 'Sky_Night', glowL: 0.0, glowF: 0.95, lamp: 1, frost: true, snow: 0.95 },
  dawn: { tint: [1.0, 0.9, 1.04], sun: '#ffd8c0', k: 1.05, dir: [-9.0, 4.6, 5.0], ambient: [0.16, 0.14, 0.17], clear: [0.98, 0.84, 0.80], exposure: 0.96, sky: 'Sky_Dawn', glowL: 0.0, glowF: 0.0, lamp: 0.35, frost: true, snow: 0.5 },
};
const PROFILE = {
  Terrain_World: 'snow', Snow: 'snow', Path_Dirt: 'stone', Path_Stones: 'stone', Trees_Bark: 'wood', Trees_CrownCore: 'foliage',
  L_house_walls: 'architecture', F_house_walls: 'architecture', Roofs: 'roof', Trim: 'trim', Stonework: 'stone',
  Decks: 'wood', Glass: 'trim', L_props: 'prop', F_props: 'prop', G_props: 'prop', M_sign: 'prop', Far_Mountains: 'distant',
};
const UNLIT = ['L_glow', 'F_glow', 'F_frost', 'Sky_Day', 'Sky_Night', 'Sky_Dawn'];
const LIGHTMAPPED = ['Snow', 'Path_Dirt', 'Path_Stones', 'Trees_Bark', 'L_house_walls', 'F_house_walls', 'Roofs', 'Trim', 'Stonework',
  'Decks', 'Glass', 'L_props', 'F_props', 'G_props', 'M_sign'];
// decks are 3.5 cm above the garden: actors standing on them stand on the boards
const DECKS = [[-0.96, 1.52, -0.94, 0.36], [7.82, 10.98, -1.38, 0.18]];
const heightAt = (x, z) => (DECKS.some(([x0, x1, z0, z1]) => x >= x0 && x <= x1 && z >= z0 && z <= z1) ? 0.035 : 0);

function loadContainer(app, url) {
  return new Promise((res) => app.assets.loadFromUrl(url, 'container', (err, a) => {
    if (err || !a) { console.warn('missing model', url, err); res(null); } else res(a);
  }));
}
function loadTexture(app, url) {
  return new Promise((res) => app.assets.loadFromUrl(url, 'texture', (err, a) => res(err || !a ? null : a.resource)));
}
function loadImage(url) {
  return new Promise((res) => { const im = new Image(); im.onload = () => res(im); im.onerror = () => res(null); im.src = url; });
}

// unlit glow / sky: colour straight from the painted vertex colours
function makeUnlit(mi, k = 1) {
  const m = mi.material.clone();
  m.useLighting = false;
  m.useFog = false;
  m.diffuse = new pc.Color(0, 0, 0);
  m.diffuseVertexColor = false;
  m.emissive = new pc.Color(k, k, k);
  m.emissiveVertexColor = true;
  m.emissiveMap = null;
  m.update();
  mi.material = m;
  return m;
}


// ───── WebGPU watchdog: a WebGPU pipeline/validation error leaves a black canvas with the UI still running.
// If the device reports an error, or no frame finishes within 6 s, remember it for this tab and reload once:
// index.html then hides navigator.gpu and the kit shell falls back to WebGL2. Errors are also shown on the page.
// ───── falling snow over the whole garden: 2 depth layers × 2 stacked looping sheets = 4 draw calls
function buildSnowfall(app, root) {
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const g = c.getContext('2d');
  const rg = g.createRadialGradient(32, 32, 0, 32, 32, 30);
  rg.addColorStop(0, 'rgba(255,255,255,1)'); rg.addColorStop(0.45, 'rgba(250,252,255,0.85)'); rg.addColorStop(1, 'rgba(240,246,255,0)');
  g.fillStyle = rg; g.fillRect(0, 0, 64, 64);
  const tex = new pc.Texture(app.graphicsDevice, { width: 64, height: 64, format: pc.PIXELFORMAT_RGBA8, mipmaps: true });
  tex.setSource(c);
  const mat = new pc.StandardMaterial();
  mat.useLighting = false; mat.useFog = false;
  mat.diffuse = new pc.Color(0, 0, 0);
  mat.emissive = new pc.Color(1, 1, 1); mat.emissiveMap = tex;
  mat.opacityMap = tex; mat.opacityMapChannel = 'a'; mat.opacity = 0.8;
  mat.blendType = pc.BLEND_NORMAL; mat.depthWrite = false; mat.cull = pc.CULLFACE_NONE;
  mat.update();
  const H = 7.5;
  const R = (() => { let s = 20261222; return () => ((s = (s * 16807) % 2147483647) / 2147483647); })();
  const layers = [
    { n: 2600, x0: -14, x1: 24, z0: -11, z1: 0.6, s0: 0.026, s1: 0.05, v: 0.55, sw: 0.25 },
    { n: 560, x0: -12, x1: 22, z0: 0.6, z1: 2.8, s0: 0.026, s1: 0.050, v: 0.8, sw: 0.35 },
  ];
  const sheets = [];
  layers.forEach((L, li) => {
    const pos = [], uv = [], idx = [];
    for (let i = 0; i < L.n; i++) {
      const x = L.x0 + R() * (L.x1 - L.x0), y = R() * H, z = L.z0 + R() * (L.z1 - L.z0);
      const s = L.s0 + R() * (L.s1 - L.s0);
      const b = pos.length / 3;
      pos.push(x - s, y - s, z, x + s, y - s, z, x + s, y + s, z, x - s, y + s, z);
      uv.push(0, 0, 1, 0, 1, 1, 0, 1);
      idx.push(b, b + 1, b + 2, b, b + 2, b + 3);
    }
    const mesh = new pc.Mesh(app.graphicsDevice);
    mesh.setPositions(pos); mesh.setUvs(0, uv); mesh.setIndices(idx); mesh.update();
    for (let k = 0; k < 2; k++) {
      const e = new pc.Entity(`Snowfall_${li}_${k}`);
      const mi = new pc.MeshInstance(mesh, mat);
      e.addComponent('render', { meshInstances: [mi], castShadows: false, receiveShadows: false });
      root.addChild(e);
      sheets.push({ e, mi, L, k });
    }
  });
  return {
    mat,
    setLevel(v) { mat.opacity = v; mat.update(); },
    update(t) {
      for (const sh of sheets) {
        const y = H - ((t * sh.L.v + sh.k * H) % (2 * H));
        sh.e.setLocalPosition(Math.sin(t * 0.35 + sh.k * 1.7) * sh.L.sw, y, Math.cos(t * 0.21 + sh.k) * 0.12);
      }
    },
  };
}

// ───── winter dressing: sculpted set pieces (models/set/winter.glb, one painted texture) placed once each where they
// belong in the garden, with soft contact shadows and, after dark, lantern halos and warm pools on the snow
//            node          x      z     yaw  scale  y
const DRESSING = [
  ['nguoituyet', 2.86, -0.92, -18, 1.05], ['cayThong', 3.62, -2.35, 20, 1.28], ['cayThong', 4.35, -1.0, 70, 0.84], ['cayThong', 1.62, -3.75, 40, 1.05],
  ['cayThong', -5.35, -1.55, 10, 1.22], ['cayThong', -4.62, -0.62, 50, 0.78], ['cayThong', -6.2, -3.4, 90, 1.5],
  ['denLong', 1.98, -0.36, 0, 1.0], ['denLong', -2.5, -0.42, 0, 1.0], ['buiQuaDo', 1.32, -1.62, -8, 0.95], ['buiQuaDo', -3.55, -1.62, 14, 1.05], ['buiQuaDo', 2.42, -2.0, 24, 0.85],
  ['xeTruot', -3.22, -0.62, 38, 1.0], ['chimNho', -3.21, -0.64, 20, 1.0, 0.315], ['chimNho', 2.86, -0.93, -30, 1.0, 1.06],
  ['denLong', 6.72, -0.4, 0, 1.0], ['denLong', 11.42, -0.42, 0, 1.0], ['cuiTuyet', 7.32, -1.0, 6, 1.12], ['chimNho', 7.36, -0.95, 24, 1.0, 0.395],
  ['cayThong', 6.28, -1.55, 15, 1.2], ['cayThong', 5.5, -0.72, 60, 0.8], ['cayThong', 12.55, -1.45, 35, 1.24], ['cayThong', 13.3, -0.55, 80, 0.86],
  ['nguoituyet', 12.05, -0.78, -22, 0.86], ['buiQuaDo', 7.42, -2.15, 10, 0.9], ['buiQuaDo', 11.95, -1.85, -12, 1.0],
];
const SHADOW_R = { nguoituyet: 0.34, cayThong: 0.50, buiQuaDo: 0.36, denLong: 0.13, xeTruot: 0.27, cuiTuyet: 0.30, chimNho: 0 };
const SOLID_R = { nguoituyet: 0.27, cayThong: 0.40, buiQuaDo: 0.32, denLong: 0.12, xeTruot: 0.32, cuiTuyet: 0.32 };

export async function buildWorldStage(app, script, helpers = {}) {
  installGpuWatchdog(app);
  const root = new pc.Entity('Stage_V9World');
  app.root.addChild(root);

  const { key: palettePreset, preset, LT, SH: SH0 } = await loadPalettePreset('../engine/palette-lock.json', script.palettePreset || 'a-day-out-meadow');
  // winter: same A Day Out cel ramp, but snow shades toward periwinkle instead of the meadow's teal-green
  const SH = { ...SH0, foliage: { ...SH0.foliage, litMult: [1.0, 1.0, 1.0], shadeCol: [0.34, 0.42, 0.58], shadeBlend: 0.55 }, grass: { ...SH0.grass, litMult: [1.02, 1.0, 0.96], shadeCol: [0.36, 0.38, 0.52], shadeBlend: 0.5 }, snow: { ...SH0.terrain, litMult: [1.0, 1.0, 1.0], shadeCol: [0.50, 0.60, 0.86], shadeBlend: 0.55, pastelLift: [0.01, 0.012, 0.02] } };
  app.scene.fog.type = pc.FOG_LINEAR;
  app.scene.fog.color = new pc.Color().fromString(LT.fogColor || '#cdeaea');
  app.scene.fog.start = LT.fogStart ?? 30;
  app.scene.fog.end = LT.fogEnd ?? 82;

  // ───── the world: one GLB, merged per material ─────
  // first paint needs only the world, the lightmap and the museum props (scenes 1 and 4); Frank's porch props
  // (scenes 2-3) are fetched right after, while scene 1 is already playing
  const fixGpu = (a) => { if (a?.resource) helpers.fixContainerForWebgpu?.(app.graphicsDevice, a.resource); return a; };
  const [setAsset, worldAsset, lightmap, ...propAssets] = await Promise.all([
    loadContainer(app, './models/set/winter.glb?v=1'),
    loadGlbContainer(app, './models/world.glb?v=7'),
    loadTexture(app, './textures/ch01_lightmap.webp?v=6'),
    ...['bachkhoa', 'so', 'cuctay'].map((n) => loadContainer(app, PROP_DIR + n + '.glb?v=2')),
  ]);
  const [aBachkhoa, aSo, aCuctay] = propAssets;
  // Frank's porch props download only now, so they do not share the bandwidth of the first paint
  const porchAssets = Promise.all(['ly', 'quekem', 'nhietke', 'ban'].map((n) => loadContainer(app, PROP_DIR + n + '.glb?v=2').then(fixGpu)));
  for (const a of [setAsset, worldAsset, ...propAssets]) fixGpu(a);
  if (lightmap) { lightmap.addressU = pc.ADDRESS_CLAMP_TO_EDGE; lightmap.addressV = pc.ADDRESS_CLAMP_TO_EDGE; }

  const worldEnt = worldAsset.resource.instantiateRenderEntity({ castShadows: false, receiveShadows: true });
  root.addChild(worldEnt);
  const named = {};
  const glowMats = { L_glow: [], F_glow: [] };
  const unlitByName = {};
  const seen = new Set();
  let stageTris = 0, meshCount = 0, uv1 = 0;
  for (const rc of worldEnt.findComponents('render')) {
    let node = rc.entity;
    while (node.parent && node.parent !== worldEnt && !PROFILE[node.name] && !UNLIT.includes(node.name)) node = node.parent;
    const name = node.name;
    named[name] = rc.entity;
    rc.castShadows = /^(Trees_|L_house|F_house|Roofs|Trim|L_props|F_props|G_props|Stonework)/.test(name);
    rc.receiveShadows = !UNLIT.includes(name) && name !== 'Far_Mountains';
    for (const mi of rc.meshInstances) {
      mi.cull = true;
      meshCount++;
      stageTris += (mi.mesh.primitive[0].count || 0) / 3;
      if (mi.mesh.vertexBuffer?.format?.elements?.some((e) => e.name === pc.SEMANTIC_TEXCOORD1)) uv1++;
      if (UNLIT.includes(name)) {
        const m = makeUnlit(mi, 1);
        if (glowMats[name]) glowMats[name].push(m);
        (unlitByName[name] ||= []).push(m);
      } else if (!seen.has(mi.material)) {
        seen.add(mi.material);
        const m = mi.material;
        m.gloss = 0.05;
        m.useMetalness = false;
        m.specular = new pc.Color(0.03, 0.03, 0.03);
        if (lightmap && LIGHTMAPPED.includes(name)) { m.lightMap = lightmap; m.lightMapUv = 1; }
        applyStorybookShader(m, PROFILE[name] || 'architecture', SH, LT);
        m.update();
      }
    }
  }
  // the kit's watercolour canopies + velvet grass and wildflowers, read straight from the GLB markers / terrain
  buildWatercolorTreeBillboards(app, root, worldEnt, LT);
  buildInstancedMeadow(app, root, worldEnt, SH, LT);
  for (const rc of worldEnt.findComponents('render')) if (rc.entity.name.startsWith('Inst_TreeCanopy')) rc.enabled = false;
  // ───── winter: the meadow sleeps under snow — no flowers, only a few dry tufts poke through
  for (const e of root.find((n) => n.name && n.name.startsWith('InstancedFlower_'))) e.enabled = false;
  {
    const g = root.findByName('InstancedGrassCarpet');
    const mi = g?.render?.meshInstances?.[0];
    if (mi) {
      mi.instancingCount = Math.min(1000, mi.instancingCount || 1000);
      // dry winter straw blades with frosted tips (replaces the kit's spring-green gradient on this chapter only)
      const c = document.createElement('canvas'); c.width = 4; c.height = 64;
      const x = c.getContext('2d'); const gr = x.createLinearGradient(0, 0, 0, 64);
      gr.addColorStop(0.0, '#f4f2ea'); gr.addColorStop(0.22, '#e2d2a6'); gr.addColorStop(0.6, '#c2a676'); gr.addColorStop(1.0, '#8e7656');
      x.fillStyle = gr; x.fillRect(0, 0, 4, 64);
      const t = new pc.Texture(app.graphicsDevice, { width: 4, height: 64, format: pc.PIXELFORMAT_RGBA8, mipmaps: false,
        addressU: pc.ADDRESS_CLAMP_TO_EDGE, addressV: pc.ADDRESS_CLAMP_TO_EDGE, flipY: true });
      t.setSource(c);
      mi.material.diffuseMap = t;
      mi.material.diffuse = new pc.Color(1, 1, 1);
      mi.material.update();
    }
  }
  // snow surface: broad blue hollows between bright drifts, fine wind ripples and tiny sparkles (terrain + snow caps)
  const SNOW_G = `  vec2 snP = vPositionW.xz;
  float snA = sin(snP.x * 0.92 + sin(snP.y * 1.31) * 1.25) * sin(snP.y * 1.73 + sin(snP.x * 0.71) * 1.6);
  float snB = sin(snP.x * 3.1 + snP.y * 6.4 + sin(snP.x * 1.9 + snP.y * 0.6) * 1.8);
  float snT = smoothstep(-0.62, 0.55, snA + snB * 0.16);
  sbCol *= mix(vec3(0.80, 0.885, 1.03), vec3(1.03, 1.015, 1.0), snT);
  vec2 snC = floor(snP * 24.0); float snH = fract(sin(dot(snC, vec2(127.1, 311.7))) * 43758.5453);
  float snD = length(fract(snP * 24.0) - 0.5);
  sbCol += vec3(0.55, 0.60, 0.62) * step(0.965, snH) * smoothstep(0.34, 0.05, snD) * (0.35 + 0.65 * sin(snH * 900.0 + dot(view_position, vec3(7.0, 5.0, 9.0)))) * sbLightT;
`;
  const SNOW_W = `  let snP: vec2f = vPositionW.xz;
  let snA: f32 = sin(snP.x * 0.92 + sin(snP.y * 1.31) * 1.25) * sin(snP.y * 1.73 + sin(snP.x * 0.71) * 1.6);
  let snB: f32 = sin(snP.x * 3.1 + snP.y * 6.4 + sin(snP.x * 1.9 + snP.y * 0.6) * 1.8);
  let snT: f32 = smoothstep(-0.62, 0.55, snA + snB * 0.16);
  sbCol = sbCol * mix(vec3f(0.80, 0.885, 1.03), vec3f(1.03, 1.015, 1.0), snT);
  let snC: vec2f = floor(snP * 24.0); let snH: f32 = fract(sin(dot(snC, vec2f(127.1, 311.7))) * 43758.5453);
  let snD: f32 = length(fract(snP * 24.0) - 0.5);
  sbCol = sbCol + vec3f(0.55, 0.60, 0.62) * (step(0.965, snH) * (1.0 - smoothstep(0.05, 0.34, snD)) * (0.35 + 0.65 * sin(snH * 900.0 + dot(uniform.view_position, vec3f(7.0, 5.0, 9.0)))) * sbLightT);
`;
  for (const nm of ['Terrain_World', 'Snow']) for (const mi of named[nm]?.render?.meshInstances || []) {
    const m = mi.material, g = m.getShaderChunks(pc.SHADERLANGUAGE_GLSL), a = g.get('endPS') || '';
    if (m.__snowFx || !a.includes('  float sbFogLin')) continue;
    m.__snowFx = true; g.set('endPS', a.replace('  float sbFogLin', SNOW_G + '  float sbFogLin'));
    const w = pc.SHADERLANGUAGE_WGSL ? m.getShaderChunks(pc.SHADERLANGUAGE_WGSL) : null, b = w?.get('endPS') || '';
    if (b.includes('  let sbFogLin')) w.set('endPS', b.replace('  let sbFogLin', SNOW_W + '  let sbFogLin'));
    m.update();
  }
  // set pieces
  const { obstacles: dressObstacles } = placeSet(app, root, setAsset, DRESSING, { SH, LT, shadowR: SHADOW_R, solidR: SOLID_R, shadowCol: [0.115, 0.15, 0.38], shadowA: 0.42, shade: SH.snow.shadeCol, name: 'WinterDressing' });
  // lantern halos, light pools on the snow and the glow below the house window
  const lamps = DRESSING.filter((d) => d[0] === 'denLong'), warm = softDot(app, [[0, 1], [0.18, 0.62], [0.5, 0.17], [1, 0]]);
  const haloMat = flatMat(warm, [1.0, 0.62, 0.22], 0, pc.BLEND_ADDITIVEALPHA), poolMat = flatMat(softDot(app, [[0, 1], [0.4, 0.55], [1, 0]]), [1.0, 0.52, 0.20], 0, pc.BLEND_ADDITIVEALPHA);
  const halo = discs(app, 'LampHalo', [...lamps.map(([, x, z]) => [x, 1.07, z + 0.09, 0.52, 0.52, 'face'])], haloMat);
  const pool = discs(app, 'LampPool', [...lamps.map(([, x, z]) => [x, 0.030, z + 0.12, 1.15, 0.80, 'floor'])], poolMat);
  const winMat = flatMat(warm, [1.0, 0.62, 0.22], 0, pc.BLEND_ADDITIVEALPHA), win = discs(app, 'WindowGlow', [[10.12, 1.12, -1.30, 1.05, 0.95, 'face'], [10.1, 0.052, -0.55, 0.95, 0.75, 'floor']], winMat); root.addChild(win);
  root.addChild(halo); root.addChild(pool);
  function setLamps(k, w) { win.enabled = w > 0.02; winMat.opacity = 0.8 * w; winMat.update(); for (const [e, m, a] of [[halo, haloMat, 0.95], [pool, poolMat, 0.62]]) { e.enabled = k > 0.02; m.opacity = a * k; m.update(); } }
  const snowFall = buildSnowfall(app, root);
  const sky = { Sky_Day: named.Sky_Day, Sky_Night: named.Sky_Night, Sky_Dawn: named.Sky_Dawn };
  const frostEnt = named.F_frost;
  const zoneNodes = { library: [named.L_props].filter(Boolean), porch: [named.F_props].filter(Boolean) };

  // ───── props (separate sculpted GLBs, true size, placed where they belong in the set) ─────
  const zoneL = new pc.Entity('Zone_Library_Dynamic');
  const zoneP = new pc.Entity('Zone_Porch_Dynamic');
  root.addChild(zoneL); root.addChild(zoneP);
  zoneNodes.library.push(zoneL); zoneNodes.porch.push(zoneP);

  const propMats = new Set();
  function prop(parent, name, asset, opts = {}) {
    const holder = new pc.Entity(name);
    parent.addChild(holder);
    if (asset && typeof asset.then === 'function') {   // streamed prop: holder now, model when it arrives
      holder.__ready = asset.then((a) => { if (a) fillProp(holder, a, opts); return holder; });
      return holder;
    }
    if (asset) fillProp(holder, asset, opts);
    return holder;
  }
  function fillProp(holder, asset, { pivot = 'b', height = 0, scale = 1 } = {}) {
    // the GLB root can itself be the mesh node, whose transform carries the quantised-position scale/offset:
    // scale and pivot a wrapper around it instead of overwriting that transform
    const model = asset.resource.instantiateRenderEntity({ castShadows: false, receiveShadows: false });
    const inst = new pc.Entity(name + '_model');
    inst.addChild(model);
    holder.addChild(inst);
    inst.setLocalScale(scale, scale, scale);
    if (pivot === 'c' && height) inst.setLocalPosition(0, -height * scale / 2, 0);
    for (const rc of inst.findComponents('render')) {
      for (const mi of rc.meshInstances) {
        mi.cull = true;
        const m = mi.material.clone();
        m.useMetalness = false;
        m.gloss = m.blendType === pc.BLEND_NORMAL ? 0.7 : 0.08;
        m.specular = new pc.Color(0.05, 0.05, 0.05);
        const node = rc.entity.name;
        if (node === 'glass') { m.opacity = 0.18; m.blendType = pc.BLEND_NORMAL; m.depthWrite = false; }
        else if (node === 'liquid' || node === 'ice' || node === 'quekem') { m.blendType = pc.BLEND_NONE; m.opacity = 1; m.depthWrite = true; }
        applyStorybookShader(m, 'propClean', SH, LT);
        m.update();
        mi.material = m;
        propMats.add(m);
      }
    }
    holder.__model = inst;
    return holder;
  }
  const rec = {};
  const props = {};
  function homeOf(key, ent, pos, { parent, hidden = false, rot = [0, 0, 0] } = {}) {
    rec[key] = { ent, home: { pos, rot, parent: parent || ent.parent }, hidden };
    props[key] = ent;
  }

  // library: shelf anchor (the shelf itself is part of world.glb) + encyclopedia in its display slot
  const keAnchor = new pc.Entity('KeSachAnchor');
  zoneL.addChild(keAnchor);
  keAnchor.setLocalPosition(-3.25, 0, -3.22);
  keAnchor.setLocalEulerAngles(0, 0, 0);
  const bk = prop(keAnchor, 'BachKhoa', aBachkhoa, { pivot: 'c', height: 0.34 });
  homeOf('bachkhoa', bk, [-0.056, 0.452 + 0.17, 0.016], { parent: keAnchor });
  const ct = prop(zoneL, 'CucTay', aCuctay, { pivot: 'c', height: 0.026 });
  homeOf('cuctay', ct, [0, 0.5, 0], { hidden: true });
  const soEnt = prop(zoneL, 'SoLichSu', aSo, { pivot: 'none' });
  homeOf('so', soEnt, [1.6, 0.5, 0.6], { hidden: true });

  // notebook page: wrong picture over the right one, rubbed out by the child (engine/phatminh-steps.js)
  const book = createPageBook(app, { bookEnt: soEnt, eraserEnt: ct, wrongUrl: './textures/so-trang1-sai.webp?v=3', rightUrl: './textures/so-trang1-dung.webp?v=3', SH, LT });
  await book.ready;

  // porch: middle post anchor (post is in world.glb) + thermometer; table with the glass and the hidden ice pop
  const postAnchor = new pc.Entity('CotGiuaAnchor');
  zoneP.addChild(postAnchor);
  postAnchor.setLocalPosition(10.88, 0, 0.08);
  const aPorch = porchAssets.then(([ly, qk, nk_, bn]) => ({ ly, qk, nk: nk_, bn }));
  const nk = prop(postAnchor, 'NhietKe', aPorch.then((a) => a.nk));
  nk.setLocalPosition(0, 1.02, 0.09);
  let cot = null;
  const BULB_TOP = 0.102, ZERO = 0.345, PER_C = 0.011;
  const thermo = { T: 8 };
  function setTemp(Tc) {
    thermo.T = Tc;
    const top = ZERO + Math.max(-9, Math.min(9, Tc)) * PER_C;
    if (cot) cot.setLocalScale(1, Math.max(0.01, top - BULB_TOP), 1);
  }
  const ban = prop(zoneP, 'BanHien', aPorch.then((a) => a.bn));
  ban.setLocalPosition(F + 0.35, 0.035, -0.62);
  const tableTop = 0.515;
  const lyEnt = prop(ban, 'LyNuoc', aPorch.then((a) => a.ly), { scale: 0.78 });
  homeOf('ly', lyEnt, [0, tableTop, 0.02], { parent: ban });
  const qk = prop(ban, 'QueKem', aPorch.then((a) => a.qk), { pivot: 'c', height: 0.34, scale: 0.78 });
  homeOf('quekem', qk, [0, tableTop + 0.34 * 0.78 / 2, 0.025], { parent: ban, hidden: true });

  const parts = { liquid: null, ice: null, stick: null };
  // once the porch props have streamed in: find their moving parts, re-apply the current state and colour grade
  let markBuilt; const worldBuilt = new Promise((r) => { markBuilt = r; });
  const porchReady = Promise.all([nk.__ready, ban.__ready, lyEnt.__ready, qk.__ready, worldBuilt]).then(() => {
    cot = nk.findByName('cot');
    parts.liquid = lyEnt.findByName('liquid'); parts.ice = lyEnt.findByName('ice'); parts.stick = lyEnt.findByName('stick');
    setTemp(thermo.T);
    paintGlass();
    regrade();
    window.__bootMark?.('porch-props');
  });
  function setPartOpacity(part, a) {
    if (!part) return;
    for (const rc of part.findComponents('render')) for (const mi of rc.meshInstances) {
      const m = mi.material;
      if (m.__baseOpacity === undefined) m.__baseOpacity = m.opacity;
      m.opacity = m.__baseOpacity * a;
      if (a < 0.999 && m.blendType !== pc.BLEND_NORMAL) { m.blendType = pc.BLEND_NORMAL; m.__madeBlend = true; }
      if (a >= 0.999 && m.__madeBlend) { m.blendType = pc.BLEND_NONE; m.__madeBlend = false; }
      m.update();
    }
    part.enabled = a > 0.001;
  }
  const glass = { mode: 'long', freeze: 0, anim: null };
  function paintGlass() {
    const f = glass.mode === 'rong' ? 0 : glass.mode === 'dongda' ? 1 : glass.freeze;
    const full = glass.mode !== 'rong';
    setPartOpacity(parts.liquid, full ? 1 - f : 0);
    setPartOpacity(parts.ice, full ? f : 0);
    if (parts.ice) { const kk = 0.94 + 0.06 * f; parts.ice.setLocalScale(kk, 1, kk); }
    if (parts.stick) parts.stick.enabled = full;
  }

  // star sparkle fx (transient, 6 tiny unlit spheres)
  const fxMat = new pc.StandardMaterial();
  fxMat.useLighting = false;
  fxMat.diffuse = new pc.Color(0, 0, 0);
  fxMat.emissive = new pc.Color(1.0, 0.86, 0.36);
  fxMat.update();
  const fxBits = [];
  for (let i = 0; i < 6; i++) {
    const e = new pc.Entity('StarFx' + i);
    e.addComponent('render', { type: 'sphere', material: fxMat, castShadows: false, receiveShadows: false });
    e.enabled = false;
    root.addChild(e);
    fxBits.push(e);
  }
  let fxAnim = null;

  // ───── obstacles (both zones; actors never cross between them on foot) ─────
  const obstacles = [
    { id: 'museum', kind: 'obb', x: -2.0, z: -5.22, hx: 2.08, hz: 1.82, yawDeg: 0 },
    { id: 'verandaPostL', kind: 'circle', x: -4.22, z: -2.55, r: 0.14 },
    { id: 'verandaPostR', kind: 'circle', x: 0.22, z: -2.55, r: 0.14 },
    { id: 'bookshelf', kind: 'obb', x: -3.25, z: -3.22, hx: 0.8, hz: 0.2, yawDeg: 0 },
    { id: 'planterL', kind: 'obb', x: -0.55, z: -2.85, hx: 0.32, hz: 0.2, yawDeg: 0 },
    { id: 'planterR', kind: 'obb', x: 0.45, z: -2.85, hx: 0.32, hz: 0.2, yawDeg: 0 },
    { id: 'readingTable', kind: 'circle', x: 0.3, z: -0.42, r: 0.48 },
    { id: 'chairL', kind: 'circle', x: -0.35, z: -0.5, r: 0.28 },
    { id: 'chairR', kind: 'circle', x: 0.95, z: -0.15, r: 0.28 },
    { id: 'globe', kind: 'circle', x: -1.42, z: -0.92, r: 0.3 },
    { id: 'treeL', kind: 'circle', x: -4.5, z: 2.7, r: 0.22 },
    { id: 'treeM', kind: 'circle', x: 4.9, z: -1.7, r: 0.22 },
    { id: 'treeB', kind: 'circle', x: 5.8, z: -3.4, r: 0.22 },
    { id: 'frankHouse', kind: 'obb', x: 9.4, z: -3.64, hx: 2.12, hz: 2.27, yawDeg: 0 },
    { id: 'porchPostL', kind: 'circle', x: 7.92, z: 0.08, r: 0.12 },
    { id: 'porchPostR', kind: 'circle', x: 10.88, z: 0.08, r: 0.12 },
    { id: 'railL', kind: 'obb', x: 7.92, z: -0.62, hx: 0.05, hz: 0.68, yawDeg: 0 },
    { id: 'railR', kind: 'obb', x: 10.88, z: -0.62, hx: 0.05, hz: 0.68, yawDeg: 0 },
    { id: 'banHien', kind: 'obb', x: F + 0.35, z: -0.62, hx: 0.34, hz: 0.24, yawDeg: 0 },
    { id: 'porchBench', kind: 'obb', x: 10.4, z: -1.1, hx: 0.5, hz: 0.18, yawDeg: 0 },
    { id: 'washtub', kind: 'circle', x: 11.35, z: 0.55, r: 0.4 },
    { id: 'treeR', kind: 'circle', x: 14.0, z: 2.6, r: 0.22 },
    ...dressObstacles,
  ];

  const updateZoneVisibility = createZoneVisibilityController([
    { id: 'library', centerX: 0.0, radius: 5.2, nodes: zoneNodes.library },
    { id: 'porch', centerX: F, radius: 5.2, nodes: zoneNodes.porch },
  ]);
  updateZoneVisibility(0, 0);

  let stageBytes = 0;
  try {
    const r = await fetch('./models/world.glb?v=7', { method: 'HEAD' });
    stageBytes = Number(r.headers.get('content-length')) || 0;
  } catch { /* size pill only */ }
  startPerfMonitor(app, { stageBytes, sceneCount: script.scenes.length, palettePreset, stageTris: Math.round(stageTris), meshCount, hasUV1: `${uv1}/${meshCount}` });

  function resetProp(k) {
    const r = rec[k];
    if (!r) return;
    const home = r.home.parent || root;
    if (r.ent.parent !== home) r.ent.reparent(home);
    r.ent.setLocalPosition(...r.home.pos);
    r.ent.setLocalEulerAngles(...r.home.rot);
    r.ent.setLocalScale(1, 1, 1);
    r.ent.enabled = !r.hidden;
  }

  // colour grade for night / dawn: tint every lit material's albedo (world, grass, flowers, props, cast) and the
  // kit's watercolour canopy shader, so the same garden reads as a soft blue moon-night or a pale pink frost dawn
  const unlitMats = new Set([...glowMats.L_glow, ...glowMats.F_glow]);
  for (const k of UNLIT) { const e = named[k]; if (e) for (const rc of e.findComponents('render')) for (const mi of rc.meshInstances) unlitMats.add(mi.material); }
  const canopyEnt = root.findByName('TreeBillboardCanopies');
  const canopyMat = canopyEnt?.render?.meshInstances?.[0]?.material;
  // one-time hook: the canopy's fixed watercolour ramp is multiplied by a grade uniform (set per scene light)
  if (canopyMat) {
    const g = canopyMat.getShaderChunks(pc.SHADERLANGUAGE_GLSL);
    g.set('litUserDeclarationPS', (g.get('litUserDeclarationPS') || '') + 'uniform vec3 uSbGrade;\nuniform vec4 uSbSnow;\n');
    g.set('endPS', g.get('endPS').replace('toneMap(wcCol)', 'toneMap(mix(mix(wcCol, vec3(0.06, 0.20, 0.32) + wcCol.g * vec3(0.20, 0.40, 0.66), 0.72), mix(vec3(0.36, 0.50, 0.80), vec3(0.93, 0.955, 1.0), smoothstep(0.14, 1.0, l)), uSbSnow.a * clamp(smoothstep(0.22, 0.7, l) + smoothstep(0.0, 0.55, wcN.y) * 0.8, 0.0, 1.0)) * uSbGrade)'));
    if (pc.SHADERLANGUAGE_WGSL) {
      const w = canopyMat.getShaderChunks(pc.SHADERLANGUAGE_WGSL);
      if (w.get('endPS')) {
        w.set('litUserDeclarationPS', (w.get('litUserDeclarationPS') || '') + 'uniform uSbGrade: vec3f;\nuniform uSbSnow: vec4f;\n');
        w.set('endPS', w.get('endPS').replace('toneMap(wcCol)', 'toneMap(mix(mix(wcCol, vec3f(0.06, 0.20, 0.32) + wcCol.g * vec3f(0.20, 0.40, 0.66), 0.72), mix(vec3f(0.36, 0.50, 0.80), vec3f(0.93, 0.955, 1.0), smoothstep(0.14, 1.0, l)), uniform.uSbSnow.a * clamp(smoothstep(0.22, 0.7, l) + smoothstep(0.0, 0.55, wcN.y) * 0.8, 0.0, 1.0)) * uniform.uSbGrade)'));
      }
    }
    canopyMat.setParameter('uSbGrade', [1, 1, 1]);
    canopyMat.setParameter('uSbSnow', [0.80, 0.86, 0.96, 0.9]);   // snow-laden evergreen crowns (linear)
    canopyMat.update();
  }
  let curTint = '1,1,1';
  let lastTint = [1, 1, 1];
  function regrade() { curTint = ''; gradeScene(lastTint); }
  function gradeScene(tint) {
    lastTint = tint;
    const key = tint.join(',');
    if (key === curTint) return;
    curTint = key;
    const done = new Set();
    for (const rc of app.root.findComponents('render')) for (const mi of rc.meshInstances) {
      const m = mi.material;
      if (!m || done.has(m) || unlitMats.has(m) || m === canopyMat || !m.useLighting) continue;
      done.add(m);
      if (!m.__baseDiffuse) m.__baseDiffuse = m.diffuse.clone();
      const t = m.__cast ? tint.map((v) => 1 - (1 - v) * 0.42) : tint;     // faces stay warm and readable at night
      m.diffuse = new pc.Color(m.__baseDiffuse.r * t[0], m.__baseDiffuse.g * t[1], m.__baseDiffuse.b * t[2]);
      m.update();
    }
    if (canopyMat) canopyMat.setParameter('uSbGrade', tint);
  }

  // ───── light: one blended state between two LIGHTS keys (e = 0..1), so scene changes fade instead of cutting
  const LIGHT_CX = { library: 0, night: F, dawn: F };
  const mixN = (a, b, e) => a + (b - a) * e;
  const mixA = (a, b, e) => a.map((v, i) => mixN(v, b[i], e));
  const hex = (h) => { const c = new pc.Color().fromString(h); return [c.r, c.g, c.b]; };
  const sun = () => app.root.findByName('PrimarySun');
  const camEnt = () => app.root.findByName('MainCamera');
  function setSkyFade(A, B, e) {
    for (const [k, ent] of Object.entries(sky)) {
      if (!ent) continue;
      const isB = k === B.sky && A.sky !== B.sky;
      const on = k === A.sky ? e < 1 || A.sky === B.sky : isB ? e > 0 : false;
      ent.enabled = on || (k === B.sky && e >= 1);
      // the incoming sky sits a hair inside the outgoing one and fades in over it
      const fading = isB && e > 0 && e < 1;
      // the GLB node already carries a scale (quantised positions): shrink relative to it
      if (!ent.__baseScale) ent.__baseScale = ent.getLocalScale().clone();
      const sk = fading ? 0.985 : 1;
      ent.setLocalScale(ent.__baseScale.x * sk, ent.__baseScale.y * sk, ent.__baseScale.z * sk);
      for (const m of unlitByName[k] || []) {
        const want = fading ? 'fade' : 'solid';
        if (m.__skyMode !== want || fading) {
          m.__skyMode = want;
          m.blendType = fading ? pc.BLEND_NORMAL : pc.BLEND_NONE;
          m.opacity = fading ? e : 1;
          m.depthWrite = !fading;
          m.update();
        }
      }
    }
  }
  let shadowTick = 0;
  function applyLightMix(aKey, bKey, e) {
    const A = LIGHTS[aKey], B = LIGHTS[bKey];
    const cx = mixN(LIGHT_CX[aKey], LIGHT_CX[bKey], e);
    const dir = mixA(A.dir, B.dir, e);
    const s = sun();
    if (s) {
      const c = mixA(hex(A.sun), hex(B.sun), e);
      s.light.color = new pc.Color(c[0], c[1], c[2]);
      s.light.intensity = mixN(A.k, B.k, e);
      // a directional light shines down its -Y axis: aim -Y from the sun side toward the zone
      s.setPosition(cx + dir[0], dir[1], dir[2]);
      s.lookAt(cx, 0, -1.0);
      s.rotateLocal(90, 0, 0);
      if (e <= 0 || e >= 1 || (shadowTick++ % 8) === 0) s.light.shadowUpdateMode = pc.SHADOWUPDATE_THISFRAME;
    }
    gradeScene(mixA(A.tint, B.tint, e));
    app.scene.ambientLight = new pc.Color(...mixA(A.ambient, B.ambient, e));
    app.scene.exposure = mixN(A.exposure, B.exposure, e);
    const cam = camEnt();
    if (cam) cam.camera.clearColor = new pc.Color(...mixA(A.clear, B.clear, e));
    setSkyFade(A, B, e);
    const fr = mixN(A.frost ? 1 : 0, B.frost ? 1 : 0, e);
    if (frostEnt) frostEnt.enabled = fr > 0.02;
    for (const m of unlitByName.F_frost || []) { m.emissive = new pc.Color(fr, fr, fr); m.update(); }
    const gl = mixN(A.glowL, B.glowL, e), gf = mixN(A.glowF, B.glowF, e);
    for (const m of glowMats.L_glow) { m.emissive = new pc.Color(gl, gl, gl); m.update(); }
    for (const m of glowMats.F_glow) { m.emissive = new pc.Color(gf, gf, gf); m.update(); }
    if (named.L_glow) named.L_glow.enabled = gl > 0.02;   // lamps off: the painted glass shows through
    if (named.F_glow) named.F_glow.enabled = gf > 0.02;
    setLamps(mixN(A.lamp ?? 0, B.lamp ?? 0, e), mixN(A.glowF, B.glowF, e));
    snowFall.setLevel(mixN(A.snow ?? 0.7, B.snow ?? 0.7, e));
  }
  let curLight = null;
  function applyLight(key) {
    travel = null;
    if (curLight === key) return;
    curLight = key;
    applyLightMix(key, key, 1);
  }

  // ───── travel between zones: the camera glides along the garden path (eased, with a soft crane lift)
  // while the light fades; the shell's own camera already heads for the new scene, we ease from the old pose into it
  let travel = null;
  const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
  function beginTravel(toKey, { ms = 3600, glide = true } = {}) {
    const fromKey = curLight || toKey;
    const cam = camEnt();
    travel = {
      fromKey, toKey, ms, glide, acc: 0,
      p0: cam ? cam.getPosition().clone() : null,
      r0: cam ? cam.getRotation().clone() : null,
      f0: cam ? cam.camera.fov : null,
    };
    curLight = toKey;
  }
  const tmpP = new pc.Vec3(), tmpQ = new pc.Quat();
  function stepTravel(dt) {
    if (!travel) return;
    travel.acc += dt * 1000;   // story time (same clamped clock the actors run on)
    const t = Math.min(1, travel.acc / travel.ms);
    const e = ease(t);
    applyLightMix(travel.fromKey, travel.toKey, e);
    const cam = camEnt();
    if (travel.glide && cam && travel.p0) {
      // the shell has just placed the camera at its own (fast-converging) pose for the new scene
      const ps = cam.getPosition(), rs = cam.getRotation();
      tmpP.lerp(travel.p0, ps, e);
      const lift = Math.sin(Math.PI * e);
      tmpP.y += lift * 0.7;
      tmpP.z += lift * 1.3;
      tmpQ.slerp(travel.r0, rs, e);
      cam.setPosition(tmpP);
      cam.setRotation(tmpQ);
      cam.camera.fov = mixN(travel.f0, cam.camera.fov, e);   // the lens eases with the ride, it does not snap out of the close-up
    }
    if (t >= 1) { travel = null; applyLightMix(curLight, curLight, 1); }
  }

  // ───── framing per beat: ease from the scene's own framing into the beat's `focus` (and from one focus to the next)
  const focus = { goal: null, from: null, k: 0, cur: null };
  const probe = new pc.Entity('FocusProbe'); app.root.addChild(probe);
  const fPos = new pc.Vec3(), fTgt = new pc.Vec3();
  function focusPose(F) {
    const cv = app.graphicsDevice.canvas.getBoundingClientRect(), aspect = cv.width / Math.max(1, cv.height);
    const d = F.dist * (aspect < 1.35 ? 1.25 / Math.max(0.42, aspect) : 1);      // portrait: step back, same width in view
    const yr = F.yaw * Math.PI / 180, pr = F.pitch * Math.PI / 180;
    fTgt.set(...F.target); fPos.set(F.target[0] + Math.sin(yr) * Math.cos(pr) * d, F.target[1] + Math.sin(pr) * d, F.target[2] + Math.cos(yr) * Math.cos(pr) * d);
    probe.setPosition(fPos); probe.lookAt(fTgt); return { p: fPos.clone(), q: probe.getRotation().clone(), f: F.fov };
  }
  function setFocus(cfg, instant = false) {
    const cam = camEnt();
    focus.from = cam && !instant ? { p: cam.getPosition().clone(), q: cam.getRotation().clone(), f: cam.camera.fov } : null;
    focus.goal = cfg || null; focus.k = instant ? 1 : 0;
  }
  function stepFocus(dt) {
    const cam = camEnt(); if (!cam || (travel && travel.glide)) return;   // a change of light alone leaves the framing free to ease
    focus.k = Math.min(1, focus.k + dt / 1.15); const e = ease(focus.k);
    if (!focus.goal && (!focus.from || focus.k >= 1)) return;                      // the scene's own framing
    const g = focus.goal ? focusPose(focus.goal) : { p: cam.getPosition().clone(), q: cam.getRotation().clone(), f: cam.camera.fov };
    if (focus.from && focus.k < 1) { tmpP.lerp(focus.from.p, g.p, e); tmpQ.slerp(focus.from.q, g.q, e); cam.setPosition(tmpP); cam.setRotation(tmpQ); cam.camera.fov = mixN(focus.from.f, g.f, e); }
    else { cam.setPosition(g.p); cam.setRotation(g.q); cam.camera.fov = g.f; }
  }

  // the cast belongs to this winter: contact shadows turn snow-blue (the shell paints them meadow green) and skin keeps its warmth after dark
  function adoptCast(cast) {
    for (const [id, a] of Object.entries(cast.actors)) {
      const sm = (a.shadow || a.wrap?.findByName?.(`shadow_${id}`))?.render?.meshInstances?.[0]?.material;
      if (sm) { sm.emissive = new pc.Color(0.115, 0.15, 0.38); sm.opacity = 0.46; sm.update(); }
      for (const rc of (a.holder || a.wrap).findComponents('render')) for (const mi of rc.meshInstances) if (mi.material && mi.material !== sm) mi.material.__cast = true;
    }
    regrade();
  }

  const world = {
    root,
    adoptCast,
    focus: setFocus,
    palette: { preset, SH, LT },
    heightFn: heightAt,
    obstacles,
    props,
    book,
    thermo: { setTemp, get T() { return thermo.T; } },
    glass: { startFreeze(ms) { if (glass.mode !== 'long' || glass.anim) return; glass.anim = { t0: performance.now(), ms }; } },
    stirUntil: 0,
    updateZoneVisibility(a, b) {
      if (travel) { for (const n of [...zoneNodes.library, ...zoneNodes.porch]) if (n) n.enabled = true; return; }
      updateZoneVisibility(a, b);
    },
    applyLight,
    beginTravel,
    get traveling() { return Boolean(travel); },
    resetProp,
    resetZone(zone) {
      for (const k of Object.keys(rec)) {
        const inLib = ['bachkhoa', 'cuctay', 'so'].includes(k);
        if ((zone === 'library') === inLib) resetProp(k);
      }
    },
    setState(key, val) {
      if (key === 'so') {
        book.setMode(val === 'dung' ? 'dung' : 'sai');
        if (val === 'dung') ct.enabled = false;
      } else if (key === 'ly') {
        glass.anim = null;
        glass.mode = val === 'dongda' ? 'dongda' : val === 'rong' ? 'rong' : 'long';
        glass.freeze = glass.mode === 'long' ? 0 : 1;
        paintGlass();
      } else if (key === 'nhietke') setTemp(val === 'lanh' ? -6 : 8);
    },
    starFx(p) {
      fxAnim = { t0: performance.now(), p };
      fxBits.forEach((e) => { e.enabled = true; });
    },
    update(elapsed, dt = 0.016) {
      snowFall.update(elapsed);
      setStorybookTime(app, elapsed);
      stepTravel(dt);
      stepFocus(dt);
      if (glass.anim) {
        const kk = Math.min(1, (performance.now() - glass.anim.t0) / glass.anim.ms);
        glass.freeze = kk;
        paintGlass();
        if (kk >= 1) { glass.anim = null; glass.mode = 'dongda'; }
      }
      if (parts.stick) {
        const stir = performance.now() < world.stirUntil;
        parts.stick.setLocalEulerAngles(stir ? Math.sin(elapsed * 9) * 7 : 0, 0, stir ? Math.cos(elapsed * 9) * 7 : 0);
      }
      if (fxAnim) {
        const t = (performance.now() - fxAnim.t0) / 1100;
        fxBits.forEach((e, i) => {
          const a = (i / fxBits.length) * Math.PI * 2;
          const r = 0.12 + t * 0.55;
          e.setPosition(fxAnim.p[0] + Math.cos(a) * r, fxAnim.p[1] + Math.sin(a) * r * 0.8, fxAnim.p[2]);
          const s = Math.max(0, 0.07 * (1 - t));
          e.setLocalScale(s, s, s);
        });
        if (t >= 1) { fxAnim = null; fxBits.forEach((e) => { e.enabled = false; }); }
      }
    },
  };
  for (const k of Object.keys(rec)) resetProp(k);
  world.setState('ly', 'long');
  world.setState('nhietke', 'am');
  applyLight('library');
  world.porchReady = porchReady;
  world.safeFrame = installSubtitleSafeFrame(app, { maxSpeed: 260 });
  bootMark('world-built');
  markBuilt();
  return world;
}

// ───────────────────────── choreography (the approved beat commands) ─────────────────────────
export function createChapterActions({ app, world, cast, script, nextBeat }) {
  world.adoptCast(cast);
  const way = world.way = installNavWalk({ cast, obstacles: () => world.obstacles, soft: SOFT, props: () => world.props, x0: -5, x1: 14.5 });
  const timers = [];
  const clearTimers = () => { while (timers.length) clearTimeout(timers.pop()); };
  const later = (ms, fn) => timers.push(setTimeout(fn, ms));
  let curScene = -1;
  let curZone = null;
  const hidden = {};
  // whoever is shown again is solid again: a walk-out leaves the materials at opacity 0, and an unfinished fade must not hide them later
  const fadeRun = {};
  const setVisible = (id, v) => { hidden[id] = !v; if (v) makeSolid(id); cast.setActorVisible(id, v); };
  const showAt = (mi, o) => {   // o = 1 gives back exactly the look the material had before its first fade
    const m = mi.material, own = mi.__solid;
    m.opacity = own.opacity * o; m.blendType = o < 0.999 ? pc.BLEND_NORMAL : own.blendType; m.depthWrite = o < 0.999 ? false : own.depthWrite; m.update();
  };
  const makeSolid = (id) => {
    fadeRun[id] = (fadeRun[id] || 0) + 1;
    for (const rc of cast.actors[id]?.wrap.findComponents('render') || []) for (const mi of rc.meshInstances) {
      if (mi.__solid) showAt(mi, 1);
    }
  };

  const fadeActor = (id, from, to, ms, done) => {
    const a = cast.actors[id];
    if (!a) return;
    const mats = [];
    for (const rc of a.wrap.findComponents('render')) {
      if (rc.entity.name.startsWith('shadow_')) continue;
      for (const mi of rc.meshInstances) {
        if (!mi.__ownMat) { mi.__solid = { opacity: mi.material.opacity, blendType: mi.material.blendType, depthWrite: mi.material.depthWrite }; const base = mi.material.__baseDiffuse; mi.material = mi.material.clone(); mi.material.__cast = true; if (base) mi.material.__baseDiffuse = base.clone(); mi.__ownMat = true; }
        mats.push(mi);
      }
    }
    const t0 = performance.now();
    const turn = fadeRun[id] = (fadeRun[id] || 0) + 1;
    const step = () => {
      if (fadeRun[id] !== turn) return;
      const k = Math.min(1, (performance.now() - t0) / ms);
      const o = from + (to - from) * k;
      for (const mi of mats) if (mi.__solid) showAt(mi, o);
      if (k < 1) requestAnimationFrame(step); else if (done) done();
    };
    step();
  };

  const custom = {
    yawn(id) { cast.setPose(id, 'waterHigh', { speaking: true }); later(900, () => cast.setPose(id, 'idle', { speaking: true })); },
    showProp(key) { const e = world.props[key]; if (e) e.enabled = true; },
    ensureHeld(id, key) {
      const a = cast.actors[id];
      const e = world.props[key];
      if (!a || !e || (a.heldProp && a.heldProp.ent === e)) return;
      e.enabled = true;
      const off = key === 'quekem' ? [0.02, 0.06, 0.17] : key === 'bachkhoa' ? [0, 0.02, 0.24] : [0, 0.02, 0.2];
      cast.holdProp(id, e, 'FRONT', off, [0, 0, 0], [1, 1, 1]);
      if (key === 'quekem') world.setState('ly', 'rong');
    },
    stirGlass(ms = 2400) { world.stirUntil = performance.now() + ms; },
    freezeGlass(ms = 2200) { world.glass.startFreeze(ms); },
    fetchProp(id, key, to, face, back, backFace, speed = 2.0) {
      const a = cast.actors[id];
      if (a?.heldProp?.ent === world.props[key]) return;
      cast.walkTo(id, to[0], to[1], {
        facePos: face, speed, poseOnArrive: 'holdShow',
        onArrive: () => {
          const e = world.props[key];
          if (e) { e.enabled = true; cast.holdProp(id, e, 'FRONT', [0, 0.02, 0.24], [0, 0, 0], [1, 1, 1]); }
          later(250, () => cast.walkTo(id, back[0], back[1], { facePos: backFace, speed, poseOnArrive: 'holdShow' }));
        },
      });
    },
    walkExit(id, to, face, speed = 1.6) {
      cast.walkTo(id, to[0], to[1], { facePos: face, speed, ignoreCollisions: true, onArrive: () => fadeActor(id, 1, 0, 700, () => setVisible(id, false)) });
    },
    hideActor(id) { setVisible(id, false); },
    placeActor(id, x, z, yaw) {
      const a = cast.actors[id];
      if (!a) return;
      if (hidden[id] || Math.hypot(a.curX - x, a.curZ - z) > 0.6) {
        setVisible(id, true);
        fadeActor(id, 1, 1, 1);
        cast.setActorImmediate(id, { x, z, yaw, pose: 'idle' });
      }
    },
  };

  function run(cmd) {
    const [op, ...a] = cmd;
    switch (op) {
      case 'pose': cast.setPose(a[0], a[1], { facePos: a[2] || null, speaking: Boolean(a[3]) }); break;
      case 'walk': cast.walkTo(a[0], a[1][0], a[1][1], { facePos: a[2] || null, speed: a[3] ?? 1.45, poseOnArrive: a[4] || 'idle' }); break;
      case 'fly': cast.flyTo(a[0], a[1][0], a[1][1], a[1][2], { facePos: a[2] || null, speed: a[3] ?? 1.5 }); break;
      case 'grab': { const e = world.props[a[1]]; if (e) { e.enabled = true; cast.holdProp(a[0], e, 'FRONT', a[2] || [0, 0, 0.2], [0, 0, 0], [1, 1, 1]); } break; }
      case 'delay': later(a[0], () => run(a[1])); break;
      case 'fx': world.starFx(a[1]); break;
      case 'state': world.setState(a[0], a[1]); break;
      case 'custom': custom[a[0]]?.(...a.slice(1)); break;
      default: console.warn('unknown op', op);
    }
  }

  world.run = (c) => run(c);

  // scene entry: zone change (or a jump) teleports the cast into place, sets props, light and who is present
  // scene entry: a jump (QA / back button) snaps into place; walking forward into a new zone is a journey —
  // the camera glides along the stone path, the friends run over in a loose line and the light fades.
  const LANES = [0.2, 0.65, 1.1, 0.42];
  function runTo(id, p, lane, delay, speed) {
    later(delay, () => {
      const a = cast.actors[id];
      if (!a) return;
      if (a.spec.hover) { cast.flyTo(id, p.x, p.y ?? 1.56, p.z, { speed: speed * 1.05 }); return; }
      const laneZ = LANES[lane % LANES.length];
      const far = Math.abs(a.curX - p.x) > 2.5;
      const face = p.yaw !== undefined ? [p.x + Math.sin(p.yaw * Math.PI / 180), p.z + Math.cos(p.yaw * Math.PI / 180)] : null;
      const finish = () => cast.walkTo(id, p.x, p.z, { speed: speed * 0.55, facePos: face, poseOnArrive: 'idle' });
      // the long run happens in separate lanes of the path, so friends pass each other without shoving
      const x = p.x - Math.sign(p.x - a.curX) * 0.7;
      if (far) cast.walkTo(id, x, way.openLane(x, laneZ), { speed, poseOnArrive: 'idle', ignoreCollisions: true, onArrive: finish });
      else finish();
    });
  }
  function runAll(list, speed, gap) {
    // lane = order of the final spot front-to-back; whoever stands nearest to the goal sets off first, so nobody runs through a friend still standing there
    const byZ = [...list].sort((u, v) => u[1].z - v[1].z);
    const way1 = Math.sign(list.reduce((m, [id, p]) => m + p.x - (cast.actors[id]?.curX ?? p.x), 0)) || 1;
    const byDist = [...list].sort((u, v) => ((cast.actors[v[0]]?.curX ?? 0) - (cast.actors[u[0]]?.curX ?? 0)) * way1);
    byDist.forEach(([id, p], k) => runTo(id, p, byZ.findIndex((e) => e[0] === id), k * gap, speed));
  }
  let travelBeat = 0;
  function enterScene(s, beatIdx) {
    const sc = script.scenes[s];
    const prev = script.scenes[curScene];
    const jumped = s !== curScene + 1 || beatIdx > 0 || !prev;
    const zoneChanged = sc.zone !== curZone;
    travelBeat = 0;
    if (jumped) {
      world.applyLight(sc.light);
      for (const a of Object.values(cast.actors)) if (a.heldProp) cast.releaseProp(a.spec.id);
      world.resetZone(sc.zone);
      for (const [id, p] of Object.entries(sc.startActors || {})) {
        setVisible(id, true);
        cast.setActorImmediate(id, { x: p.x, y: p.y, z: p.z, yaw: p.yaw ?? 0, pose: 'idle' });
      }
    } else if (zoneChanged) {
      const oldZone = curZone;
      world.beginTravel(sc.light, { ms: 3800, glide: true });
      travelBeat = 3900;
      const runners = [];
      for (const [id, p] of Object.entries(sc.startActors || {})) {
        const a = cast.actors[id];
        if (!a) continue;
        if (hidden[id] || (prev.hide || []).includes(id)) {
          // someone who lives in the new place (Frank) is already there when the friends arrive
          setVisible(id, true);
          cast.setActorImmediate(id, { x: p.x, y: p.y, z: p.z, yaw: p.yaw ?? 0, pose: 'idle' });
        } else runners.push([id, p]);
      }
      runAll(runners, 2.7, 160);
      // the old zone's props go home once the camera has left them behind
      later(1700, () => {
        for (const a of Object.values(cast.actors)) if (a.heldProp) cast.releaseProp(a.spec.id);
        world.resetZone(oldZone);
        world.resetZone(sc.zone);
      });
    } else {
      if (sc.light !== prev.light) { world.beginTravel(sc.light, { ms: 2600, glide: false }); travelBeat = 900; }
      const walkers = [];
      for (const [id, p] of Object.entries(sc.startActors || {})) {
        if (hidden[id]) { setVisible(id, true); cast.setActorImmediate(id, { x: p.x, y: p.y, z: p.z, yaw: p.yaw ?? 0, pose: 'idle' }); }
        else walkers.push([id, p]);
      }
      runAll(walkers, 1.9, 110);
    }
    // someone who stays behind (Frank) leaves the frame with the old zone instead of vanishing in view
    if (!jumped && zoneChanged) later(1700, () => { for (const id of sc.hide || []) setVisible(id, false); });
    else for (const id of sc.hide || []) setVisible(id, false);
    for (const [k, v] of Object.entries(sc.state || {})) world.setState(k, v);
    curScene = s;
    curZone = sc.zone;
  }

  const actions = {};
  const gate = createStepGate();
  script.scenes.forEach((sc, s) => {
    sc.beats.forEach((b, i) => {
      actions[b.action] = () => {
        clearTimers();
        if (b.interactive && b.interactive.type !== 'quiz') gate.wait(); else gate.done();   // the story waits for the child's step
        const cs = window.__story?.getSceneIdx?.() ?? s;
        const snap = curJumpBeats.has(`${s}_${i}`);
        if (cs !== curScene || i === 0 || s !== curScene) enterScene(s, i);
        if (travelBeat > 0 && i === 0) { world.focus(null, sc.zone !== (script.scenes[s - 1] || sc).zone || snap); if (b.focus) later(travelBeat, () => world.focus(b.focus)); } else world.focus(b.focus || null, snap);
        // a jump back into the middle of a scene replays the earlier beats' end states first
        for (let j = 0; j < i; j++) for (const cmd of sc.beats[j].do || []) {
          if (cmd[0] === 'state' || (cmd[0] === 'custom' && ['ensureHeld', 'showProp', 'hideActor', 'placeActor'].includes(cmd[1]))) {
            if (curJumpBeats.has(`${s}_${i}`)) run(cmd);
          }
        }
        curJumpBeats.clear();
        // on a journey, the scene's first moves wait until everyone has arrived
        if (i === 0 && travelBeat > 0) later(travelBeat, () => { for (const cmd of b.do || []) run(cmd); });
        else for (const cmd of b.do || []) run(cmd);
      };
    });
  });
  const curJumpBeats = new Set();
  // mark direct jumps (QA / prev button) so the replay above runs only then
  queueMicrotask(() => {
    const st = window.__story;
    if (!st) return;
    const g = st.goToScene, gb = st.goToBeat; st.step = (s, b) => gb(s, b);
    st.goToScene = (idx, opts = {}) => { curJumpBeats.add(`${idx}_${opts.targetBeat ?? 0}`); curScene = -9; return g(idx, opts); };
    st.goToBeat = (s, b, opts) => { curJumpBeats.add(`${s}_${b}`); return gb(s, b, opts); };
  });

  // interactive panels wait for the journey to end, so nothing covers the glide (and only if we are still on that beat)
  function whenArrived(fn) {
    const st = window.__story;
    const key = `${st?.getSceneIdx?.()}_${st?.getBeatIdx?.()}`;
    const tick = () => {
      if (`${st?.getSceneIdx?.()}_${st?.getBeatIdx?.()}` !== key) return;
      if (world.traveling) { setTimeout(tick, 120); return; }
      fn();
    };
    // the shell draws the beat's panel just before it runs the beat's action (where a journey starts): look a moment later
    setTimeout(tick, 60);
  }

  // interactive renderers
  for (const sc of script.scenes) for (const b of sc.beats) {
    const it = b.interactive;
    if (!it) continue;
    if (it.kind === 'thermo-slider') it.render = (ctx) => whenArrived(() => renderThermoSlider(ctx, it, run, gate, later));
    if (it.kind === 'erase-book') it.render = (ctx) => whenArrived(() => openEraseStep({ app, book: world.book, actionZone: ctx.actionZone, it, gate, onDone: () => { for (const cmd of it.onDone || []) run(cmd); } }));
    if (it.type === 'action_btn') {
      actions[it.action] = () => {
        const btn = document.querySelector('#action-zone .action-pill');
        if (btn) btn.textContent = it.runningText || btn.textContent;
        for (const cmd of it.do || []) run(cmd);
        later(it.doneDelayMs || 2400, () => { gate.done(); if (btn) btn.textContent = it.doneText || '✓'; });
      };
    }
  }
  return actions;
}

function renderThermoSlider({ actionZone, world }, it, run, gate, later) {
  const p = document.createElement('div');
  p.className = 'sort-panel';
  const label = document.createElement('span');
  label.className = 'sort-prompt';
  const input = document.createElement('input');
  input.type = 'range';
  input.min = String(it.minC); input.max = String(it.maxC); input.step = '1';
  input.value = String(world.thermo.T ?? it.maxC);
  input.setAttribute('aria-label', 'Nhiệt độ ngoài hiên');
  input.style.cssText = 'width:min(34vw,240px);height:44px;accent-color:#5a8fe0;direction:rtl;';
  const deg = document.createElement('span');
  deg.className = 'sort-prompt';
  deg.style.minWidth = '48px';
  const help = document.createElement('button');
  help.type = 'button'; help.className = 'sort-btn opt-b'; help.textContent = '✨ Giúp bé'; help.style.minHeight = '44px';
  p.append(label, '🔥', input, '❄️', deg, help);
  help.addEventListener('click', () => { help.disabled = true; const step = () => { if (frozen || !p.isConnected) return; input.value = String(Number(input.value) - 1); show(); later(170, step); }; step(); });
  actionZone.appendChild(p);
  let frozen = false;
  const show = () => {
    const T = Number(input.value);
    deg.textContent = `${T}°C`;
    world.thermo.setTemp(T);
    if (frozen) return;
    label.textContent = T > 0 ? '🌡️ Kéo về ❄️ cho trời lạnh dần' : T > it.freezeAtC ? '🌡️ 0°C rồi, lạnh thêm chút nữa' : '';
    if (T <= it.freezeAtC) {
      frozen = true;
      for (const cmd of it.onFreeze || []) run(cmd);
      help.remove();
      label.textContent = '❄️ Ly nước đang đông lại...';
      later(1500, () => { label.textContent = it.doneText; gate.done(); });
    }
  };
  input.addEventListener('input', show);
  show();
}
