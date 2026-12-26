// phatminh Ch.2 — the chapter's own world data, props and prop states. The generic runtime is chapter-kit.js.
// One seamless A Day Out landscape (models/world.glb, sculpted in Blender, UV1 lightmap): the wooden pier of Đảo Cún
// at X=-9.4, the Jura meadow at X=0 and de Mestral's open workshop at X=9.4 along one path; the kit's watercolour
// trees and velvet meadow dress it. Everything that moves or is touched is its own sculpted GLB in models/props.
import {
  installGpuWatchdog, loadContainer, loadWorld, filterMeadow, createPropBox, createLighting, createCamera,
  createStarFx, createPageBook, createChoreography, setStorybookTime,
} from './chapter-kit.js?v=13';
import { placeSet, softDot, discs, flatMat } from '../engine/phatminh-dressing.js?v=1';
import { SOFT } from './soft.js?v=1';
import { startPerfMonitor } from '../engine/world-helpers-v9.js';
import { bootMark } from '../engine/phatminh-fixes.js?v=2';

const B = -9.4, X = 9.4;           // pier and workshop zone centres (the Jura zone is X = 0)
const DECK = 0.035;                // pier boards and workshop floor stand this high over the path
const SEAT = DECK + 0.34;          // pier bench seat
const TOP = 0.483;                 // workbench top

const WORLD = {
  url: './models/world.glb?v=7',
  lightmapUrl: './textures/ch02_lightmap.webp?v=6',
  preset: 'a-day-out-meadow',
  profile: {
    Terrain_World: 'terrain', Path_Dirt: 'stone', Path_Stones: 'stone', Trees_Bark: 'wood', Trees_CrownCore: 'foliage',
    Water_Sea: 'distant', Far_Spruce: 'foliage', Far_Mountains: 'distant', Trim: 'trim', Stonework: 'stone', Roofs: 'roof',
    P_props: 'prop', J_props: 'prop', W_props: 'prop', J_soft: 'prop', P_soft: 'prop', Glass: 'trim', W_floor: 'wood',
    P_deck: 'wood', P_walls: 'architecture', JW_wood: 'architecture', JW_plaster: 'architecture', Signs: 'prop',
  },
  unlit: ['W_glow', 'Water_Foam', 'Sky_Day', 'Sky_Dusk'],
  lightmapped: ['Path_Dirt', 'Path_Stones', 'Trim', 'Stonework', 'P_props', 'J_props', 'W_props', 'Glass', 'W_floor',
    'P_deck', 'P_walls', 'JW_wood', 'JW_plaster', 'Roofs', 'Signs'],
  castShadows: /^(Trees_|P_props|J_props|W_props|J_soft|P_soft|JW_|P_walls|Roofs|Trim|Signs)/,
  noReceive: /^(Far_|Water_)/,
};

const LIGHTS = {
  pier: { cx: B, tint: [1, 1, 1], sun: '#fff4dc', k: 1.12, dir: [-6.0, 9.0, 7.5], ambient: [0.10, 0.14, 0.19], clear: [0.46, 0.79, 0.92], exposure: 0.95, sky: 'Sky_Day', glow: { W_glow: 0 } },
  jura: { cx: 0, tint: [1, 1, 1], sun: '#fff0cf', k: 1.14, dir: [5.0, 9.0, 7.0], ambient: [0.10, 0.13, 0.17], clear: [0.46, 0.79, 0.92], exposure: 0.95, sky: 'Sky_Day', glow: { W_glow: 0 } },
  dusk: { cx: X, tint: [0.96, 0.915, 0.98], sun: '#ffe6cc', k: 1.08, dir: [-5.0, 7.0, 8.0], ambient: [0.17, 0.165, 0.225], clear: [0.72, 0.70, 0.92], exposure: 0.98, sky: 'Sky_Dusk', glow: { W_glow: 1.0 } },
};

// where the kit's grass and flowers may not grow: sea and pier, floors, the burdock bush, furniture, houses
const NO_GRASS = [
  [-99, -4.95, -99, 99],            // sea, shore and pier
  [6.85, 11.95, -3.75, 0.45],       // workshop floor and its front step
  [-4.2, -0.4, -7.1, -3.8],         // chalet
  [-3.7, -2.1, -1.35, -0.6],        // trough and milk cans
  [0.7, 2.1, -1.0, 0.1],          // burdock bush
];
const keepTuft = (x, z) => !NO_GRASS.some(([x0, x1, z0, z1]) => x > x0 && x < x1 && z > z0 && z < z1);

const onDeck = (x, z) => (x > B - 4.6 && x < B + 4.25 && z > -1.6 && z < 1.95) || (x > 7.0 && x < 11.8 && z > -3.5 && z < 0.14);
const heightAt = (x, z) => (onDeck(x, z) ? DECK : 0);

const circle = (id, x, z, r) => ({ id, kind: 'circle', x, z, r });
const box = (id, x, z, hx, hz) => ({ id, kind: 'obb', x, z, hx, hz, yawDeg: 0 });
const OBSTACLES = [
  box('pierBench', B, -0.95, 0.82, 0.19), box('ropeRail', B + 1.05, -1.45, 2.3, 0.06), circle('lifeRing', -11.12, -1.42, 0.12),
  box('boathouse', -12.85, -3.47, 1.3, 1.35), circle('crateA', -6.35, -1.05, 0.28), circle('crateB', -5.75, -1.0, 0.26),
  circle('pierBarrel', -7.12, -1.0, 0.24), circle('lampPost', -4.98, -1.42, 0.1),
  box('chalet', -2.3, -5.45, 1.8, 1.5), box('trough', -3.1, -0.95, 0.42, 0.2), circle('canA', -2.35, -0.85, 0.12), circle('canB', -2.6, -1.08, 0.12),
  box('fenceA', -3.9, -2.0, 0.9, 0.06), box('fenceB', 0.35, -2.0, 0.9, 0.06), box('fenceC', 2.5, -2.0, 0.9, 0.06), box('fenceD', 4.62, -2.0, 0.9, 0.06),
  circle('signpost', 4.55, -0.75, 0.1), circle('cow', 3.55, -3.9, 0.7), circle('hay', 1.75, -4.9, 0.9), circle('bush', 1.35, -0.4, 0.34),
  circle('boulderA', 5.35, -2.95, 0.5), circle('boulderB', 4.1, 2.35, 0.35), circle('boulderC', -5.1, -1.2, 0.35),
  circle('treeA', -4.7, -3.4, 0.22), circle('treeC', 4.7, -3.9, 0.22),
  box('workbench', X, -0.95, 0.56, 0.22), circle('postL', 7.0, 0.1, 0.09), circle('postR', 11.8, 0.1, 0.09),
  box('wallL', 6.98, -1.75, 0.06, 1.8), box('wallR', 11.84, -1.75, 0.06, 1.8), box('wallBack', X, -3.5, 2.4, 0.08),
  circle('sideTable', 11.3, -2.75, 0.42), circle('workCrate', 11.35, -1.55, 0.28), circle('stool', 8.35, -2.1, 0.18), circle('basket', 7.55, -2.35, 0.24),
  circle('workBarrel', 6.35, -1.05, 0.26), circle('workCan', 6.55, -0.35, 0.12), box('woodpile', 12.75, -0.8, 0.5, 0.25),
];

// summer dressing: sculpted flower pots, sunflowers, a rabbit, gulls and strings of flags (models/set/summer.glb)
//            node          x        z     yaw  scale  y
const DRESSING = [
  ['chauHoa', -11.42, -0.98, 10, 1.05, DECK], ['chauOaiHuong', -8.1, -1.28, 0, 0.98, DECK], ['chauHoa', -6.62, -0.45, 40, 0.8, DECK], ['haiAu', -7.12, -1.0, -35, 1.0, 0.655], ['haiAu', -10.42, -1.45, 50, 0.92, 0.5], ['dayCo', -12.85, -2.06, 0, 1.08, 1.30],
  ['huongDuong', -4.35, -1.62, 8, 1.12], ['huongDuong', 2.35, -1.62, -12, 1.12], ['huongDuong', 2.85, -1.45, 40, 0.92], ['chauHoa', -1.22, -3.45, 0, 1.0], ['chauHoa', -2.62, -3.45, 60, 1.0], ['chauOaiHuong', -3.75, -0.42, 0, 1.0], ['tho', 2.2, -0.72, -38, 0.95], ['tho', -0.72, -1.55, 30, 0.8], ['dayCo', -2.3, -3.80, 0, 1.45, 1.22],
  ['chauOaiHuong', 12.15, 0.12, 0, 1.0], ['huongDuong', 12.35, -1.75, -20, 1.2], ['chauHoa', 7.32, -0.42, 20, 0.95, DECK], ['huongDuong', 6.5, -1.7, 15, 1.15], ['dayCo', 9.4, -3.33, 0, 1.55, 1.42],
];
const SHADOW_R = { chauHoa: 0.16, chauOaiHuong: 0.17, huongDuong: 0.17, tho: 0.12 };
const SOLID_R = { chauHoa: 0.17, chauOaiHuong: 0.18, huongDuong: 0.14, tho: 0.14 };
// butterflies: [wing colour, centre x, y, z, roaming radius, pace]
const BUTTERFLIES = [['canhHong', 1.7, 0.78, -0.35, 0.55, 0.9], ['canhVang', -0.6, 0.95, -0.9, 0.7, 0.7], ['canhXanh', -3.1, 0.75, -0.4, 0.5, 1.1], ['canhVang', -8.25, 0.85, -0.95, 0.4, 0.8], ['canhHong', -11.2, 0.8, -0.7, 0.35, 1.0], ['canhXanh', 3.3, 1.0, -1.2, 0.8, 0.6]];

const PROP_DIR = './models/props/';
const BOOK_ON_SEAT = { pos: [B - 0.5, SEAT + 0.012, -0.84], rot: [-72, 0, 0] };

export async function buildWorldStage(app, script, helpers = {}) {
  installGpuWatchdog(app, 'phatminh-ch02-gpu');
  const root = new pc.Entity('Stage_V9World');
  app.root.addChild(root);
  const fix = (a) => { if (a?.resource) helpers.fixContainerForWebgpu?.(app.graphicsDevice, a.resource); return a; };
  const model = (n) => loadContainer(app, `${PROP_DIR}${n}.glb?v=8`).then(fix);

  // first paint needs only the world, the cast and what lies on the pier bench; everything else starts downloading
  // once the story is on screen, in the order the story uses it (the reader needs a few taps to get there)
  const first = Object.fromEntries(['tuivai', 'giay_day'].map((n) => [n, model(n)]));
  const setModel = loadContainer(app, './models/set/summer.glb?v=1').then(fix);
  const W = await loadWorld(app, root, WORLD, helpers);
  const { SH, LT, named, mats } = W;
  filterMeadow(root, keepTuft);
  await Promise.all(Object.values(first));
  const onScreen = new Promise((go) => { const t0 = performance.now(); const t = setInterval(() => { if (window.__story || performance.now() - t0 > 20000) { clearInterval(t); go(); } }, 60); });
  const rest = {};
  let queue = onScreen;
  for (const pair of [['so', 'bachkhoa'], ['bui_nguubang', 'hatke'], ['kinhhienvi', 'bang_moc'], ['bang_vong', 'cuctay'], ['giay_dan']]) {
    const start = queue;
    const got = pair.map((n) => (rest[n] = start.then(() => model(n))));
    queue = Promise.all(got);
  }

  // ───── set dressing, butterflies and the workshop's warm lamp light ─────
  const setAsset = await setModel;
  const dressed = placeSet(app, root, setAsset, DRESSING, { SH, LT, shadowR: SHADOW_R, solidR: SOLID_R, name: 'SummerDressing' });
  const flutter = BUTTERFLIES.map(([nm, x, y, z, r, v], i) => {
    const e = new pc.Entity(`Butterfly_${i}`); root.addChild(e);
    const [bd, a, b] = placeSet(app, e, setAsset, [['thanBuom', 0, 0, 0, 1], [nm, 0, 0, 0, 1], [nm, 0, 0, 0, 1]], { SH, LT, name: 'B' }).ents;
    return bd && a && b ? { e, a, b, x, y, z, r, v, ph: i * 1.7 } : null;
  }).filter(Boolean);
  function flyButterflies(t) {
    for (const f of flutter) {
      const u = t * f.v * 0.55 + f.ph, px = Math.sin(u) * f.r, pz = Math.sin(u * 1.7 + 1) * f.r * 0.45, dx = Math.cos(u) * f.r, dz = Math.cos(u * 1.7 + 1) * f.r * 0.76;
      f.e.setPosition(f.x + px, f.y + Math.sin(u * 2.3) * 0.12 + Math.sin(t * 9 + f.ph) * 0.012, f.z + pz); f.e.setEulerAngles(24, Math.atan2(dx, dz) * 180 / Math.PI, 0); f.e.setLocalScale(1.25, 1.25, 1.25);
      const w = 18 + Math.sin(t * 15 + f.ph) * 52;
      f.a.setLocalEulerAngles(0, 0, w); f.b.setLocalEulerAngles(0, 0, -w); f.b.setLocalScale(-1, 1, 1);
    }
  }
  const lampMat = flatMat(softDot(app, [[0, 1], [0.18, 0.62], [0.5, 0.17], [1, 0]]), [1.0, 0.66, 0.28], 0, pc.BLEND_ADDITIVEALPHA);
  const lampGlow = discs(app, 'WorkshopGlow', [[X, 1.86, -1.0, 0.75, 0.62, 'face'], [X - 0.02, TOP + 0.012, -0.95, 0.62, 0.30, 'floor'], [X, DECK + 0.02, -0.45, 1.1, 0.45, 'floor']], lampMat); root.addChild(lampGlow);

  // ───── props, true size, where they belong ─────
  const box3 = createPropBox(app, root, SH, LT);
  const { props, rec } = box3;
  box3.add('giay_day', first.giay_day, [B - 0.08, SEAT, -0.84], { rot: [0, 8, 0] });
  box3.add('giay_dan', rest.giay_dan, [B + 0.18, SEAT, -0.84], { rot: [0, -6, 0], hidden: true });
  box3.add('tuivai', first.tuivai, [B + 0.6, SEAT, -0.98], { rot: [0, -12, 0] });
  box3.add('bachkhoa', rest.bachkhoa, [B + 0.6, SEAT + 0.02, -0.98], { rot: [0, -12, 0], hidden: true });
  box3.add('so', rest.so, BOOK_ON_SEAT.pos, { rot: BOOK_ON_SEAT.rot, hidden: true });
  box3.add('cuctay', rest.cuctay, [B - 0.2, SEAT + 0.01, -0.8], { rot: [0, 30, 0], hidden: true });
  box3.add('bui_nguubang', rest.bui_nguubang, [1.4, 0, -0.45], { scale: 1.25 });
  box3.add('hatke', rest.hatke, [0.8, 0.2, -0.4], { hidden: true });
  box3.add('kinhhienvi', rest.kinhhienvi, [X + 0.34, TOP, -1.0], { rot: [0, -25, 0] });
  box3.add('bang_vong', rest.bang_vong, [X - 0.12, TOP + 0.004, -0.9], { rot: [0, 8, 0], scale: 1.5 });
  box3.add('bang_moc', rest.bang_moc, [X - 0.16, TOP + 0.004, -1.08], { rot: [0, -10, 0], scale: 1.5 });
  const ZONE_PROPS = {
    pier: ['giay_day', 'giay_dan', 'tuivai', 'bachkhoa', 'so', 'cuctay'],
    jura: ['bui_nguubang'],
    workshop: ['kinhhienvi', 'bang_vong', 'bang_moc'],
  };

  const book = createPageBook(app, { bookEnt: props.so, eraserEnt: props.cuctay, wrongUrl: './textures/so-trang2-sai.webp?v=2', rightUrl: './textures/so-trang2-dung.webp?v=2', SH, LT });

  // ───── burrs that ride the dog's back and the man's trouser legs (cloned once the cast and the burr model are here)
  let burrsDog = [], burrsLegs = [];
  async function attachBurrs(cast) {
    const asset = await rest.hatke;
    if (!asset) return;
    const cluster = (bone, spots, scale) => spots.map(([x, y, z, rx, rz]) => {
      const e = box3.clone(asset, bone.e, { scale });
      e.setLocalPosition(x, y, z); e.setLocalEulerAngles(rx, 0, rz); e.enabled = false;
      return e;
    });
    const dog = cast.actors.cun, man = cast.actors.demestral;
    if (dog?.bones?.spine) burrsDog = cluster(dog.bones.spine,
      [[0.0, 0.048, 0.02, 0, 0], [0.032, 0.035, -0.03, 0, -40], [-0.03, 0.036, 0.04, 0, 40], [0.02, 0.044, 0.06, 10, -20], [-0.025, 0.04, -0.06, -10, 30], [0.036, 0.02, 0.05, 0, -70]], 1.5 / dog.normScale);
    const leg = (s) => [[s * 0.036 - s * 0.031, 0.13 - 0.168, 0.03, 0, s * -30], [s * 0.02 - s * 0.031, 0.1 - 0.168, 0.034, 0, s * -10]];
    if (man?.bones?.legA) burrsLegs = burrsLegs.concat(cluster(man.bones.legA, leg(1), 1.5 / man.normScale));
    if (man?.bones?.legB) burrsLegs = burrsLegs.concat(cluster(man.bones.legB, leg(-1), 1.5 / man.normScale));
    for (const v of seen.hatke || []) if (v === 'bamCun' || v === 'bamQuan') STATES.hatke(v, true);
    lighting.regrade();
  }

  // ───── prop states used by the script ─────
  const st = { flap: 0, flapGoal: 0, sway: 0, tape: null };
  const node = (key, n) => props[key].findByName(n);
  const burrScale = (k) => { const m = props.hatke.__model; if (m) m.setLocalScale(k, k, k); };
  const STATES = {
    giay_day(v) {
      const a = node('giay_day', 'day2'), t = node('giay_day', 'dayTuot');
      if (a) a.enabled = v !== 'tuot';
      if (t) t.enabled = v === 'tuot';
      props.giay_day.enabled = v !== 'cat';
    },
    giay_dan(v) {
      const a = node('giay_dan', 'quaiDong'), o = node('giay_dan', 'quaiMo');
      if (a) a.enabled = v === 'quaiDong';
      if (o) o.enabled = v !== 'quaiDong';
      props.giay_dan.enabled = v !== 'an';
    },
    tuivai(v, now) { st.flapGoal = v === 'mo' ? 1 : 0; if (now || v !== 'mo') st.flap = st.flapGoal; },
    so(v) {
      if (v === 'moTrenGhe') { box3.reset('so'); props.so.enabled = true; book.setMode('sai'); }
      else if (v === 'dung') { book.setMode('dung'); props.cuctay.enabled = false; }
      else if (v === 'sai') book.setMode('sai');
      else if (v === 'cat') { box3.reset('so'); props.so.enabled = false; }
    },
    bui_nguubang(v, now) { if (v === 'layDong' && !now) st.sway = 1; },
    hatke(v) {
      const h = props.hatke;
      if (v === 'an') { burrsDog.concat(burrsLegs).forEach((e) => { e.enabled = false; }); box3.reset('hatke'); }
      if (v === 'bamCun') burrsDog.forEach((e) => { e.enabled = true; });
      if (v === 'bamQuan') burrsLegs.forEach((e) => { e.enabled = true; });
      if (v === 'goMot') {
        burrScale(2.4);
        if (burrsDog[3]) { burrsDog[3].enabled = false; h.setPosition(burrsDog[3].getPosition()); }
        h.enabled = true;
      }
      if (v === 'duoiKinh') {
        burrScale(1.4);
        h.reparent(props.kinhhienvi);
        h.enabled = true;
        h.setLocalPosition(0, 0.106, 0.004); h.setLocalEulerAngles(0, 0, 0); h.setLocalScale(1, 1, 1);
      }
    },
    kinhhienvi(v) { box3.glow(node('kinhhienvi', 'guong'), v === 'denSang' ? 1.0 : 0.15, '#e8f4ff'); },
    bangvai(v) {
      const m = props.bang_moc, o = props.bang_vong.getLocalPosition();
      if (v === 'roi') { st.tape = null; box3.reset('bang_moc'); return; }
      if (m.parent !== root) m.reparent(root);
      m.enabled = true;
      m.setLocalScale(1, 1, 1);
      m.setLocalPosition(o.x, o.y + 0.03, o.z); m.setLocalEulerAngles(0, 8, 0);
      st.tape = v === 'tach' ? { t: 0 } : null;
    },
  };

  const lighting = createLighting(app, root, W, LIGHTS);
  const camera = createCamera(app, lighting, { farClip: 400 });
  const stars = createStarFx(app, root);
  const seaMat = mats.Water_Sea?.[0];

  // a model that streams in after its state was set takes that state on (and the current light) when it arrives
  const seen = {};
  const replay = (key) => { for (const v of seen[key] || []) if (!['layDong', 'tach', 'goMot'].includes(v)) STATES[key]?.(v, true); };
  const homeStates = (keys) => {
    for (const k of keys) delete seen[k];
    for (const k of keys) box3.reset(k);
    if (keys.includes('giay_day')) STATES.giay_day('that');
    if (keys.includes('giay_dan')) STATES.giay_dan('an');
    if (keys.includes('tuivai')) STATES.tuivai('dong', true);
    if (keys.includes('kinhhienvi')) STATES.kinhhienvi('tat');
    if (keys.includes('bang_moc')) st.tape = null;
  };

  let stageBytes = 0;
  fetch('./models/world.glb?v=7', { method: 'HEAD' }).then((r) => { stageBytes = Number(r.headers.get('content-length')) || 0; }).catch(() => {}).finally(() => {
    startPerfMonitor(app, { stageBytes, sceneCount: script.scenes.length, palettePreset: W.palettePreset, stageTris: Math.round(W.stats.tris), meshCount: W.stats.meshes, hasUV1: `${W.stats.uv1}/${W.stats.meshes}` });
  });

  const world = {
    root,
    palette: { preset: W.preset, SH, LT },
    heightFn: heightAt,
    obstacles: [...OBSTACLES, ...dressed.obstacles], soft: SOFT,
    props, book, camera, lighting, attachBurrs,
    get traveling() { return camera.traveling; },
    updateZoneVisibility() {},            // every zone stays drawn: the whole landscape is one view (draw budget checked in QA)
    setState(key, val, now) { (seen[key] ||= []).push(val); if (['an', 'roi', 'sai'].includes(val)) seen[key] = [val]; STATES[key]?.(val, now); },
    stowProp(key) { box3.reset(key); if (['bachkhoa', 'so'].includes(key)) props[key].enabled = false; },
    resetZone(zone) { homeStates((ZONE_PROPS[zone] || []).filter((k) => !Object.values(window.__story?.cast?.actors || {}).some((a) => a.heldProp?.ent === props[k]))); },
    resetAll() { homeStates(Object.keys(rec)); STATES.hatke('an'); book.setMode('sai'); st.sway = 0; },
    starFx: (p) => stars.play(p),
    update(elapsed, dt = 0.016) {
      setStorybookTime(app, elapsed); flyButterflies(elapsed);
      { const wg = named.W_glow, g = wg?.enabled ? wg.render?.meshInstances?.[0]?.material?.emissive?.r ?? 0 : 0, a = 0.28 * Math.min(1, g); if (Math.abs(a - lampMat.opacity) > 0.01) { lampMat.opacity = a; lampMat.update(); } lampGlow.enabled = a > 0.02; }
      camera.update(dt);
      stars.update();
      book.update();
      if (seaMat) { seaMat.diffuseMapOffset = new pc.Vec2((elapsed * 0.012) % 1, Math.sin(elapsed * 0.35) * 0.02); seaMat.update(); }
      st.flap += (st.flapGoal - st.flap) * Math.min(1, dt * 5);
      node('tuivai', 'nap')?.setLocalEulerAngles(-st.flap * 118, 0, 0);
      st.sway = Math.max(0, st.sway - dt * 0.55);
      const wob = Math.sin(elapsed * 14) * 9 * st.sway + Math.sin(elapsed * 1.3) * 1.2;
      props.bui_nguubang.setLocalEulerAngles(wob * 0.6, 0, wob);
      if (st.tape) {      // the hook tape peels up from one end and lands beside the loop tape
        st.tape.t = Math.min(1, st.tape.t + dt / 0.9);
        const k = st.tape.t, o = props.bang_vong.getLocalPosition();
        props.bang_moc.setLocalPosition(o.x - 0.05 * k, o.y + 0.03 + Math.sin(k * Math.PI) * 0.12, o.z - 0.17 * k);
        props.bang_moc.setLocalEulerAngles(-Math.sin(k * Math.PI) * 35, 8 - 18 * k, 0);
        if (k >= 1) st.tape = null;
      }
    },
  };
  world.resetAll();
  for (const [key, r] of Object.entries(rec)) r.ent.__ready.then(() => {
    if (key === 'hatke') { burrScale(props.hatke.parent === props.kinhhienvi ? 1.4 : 2.4); }
    else if (key === 'giay_dan') STATES.giay_dan(seen.giay_dan?.at(-1) || 'an');
    else if (key === 'giay_day') STATES.giay_day(seen.giay_day?.at(-1) || 'that');
    else if (key === 'kinhhienvi') { STATES.kinhhienvi('tat'); replay('kinhhienvi'); }
    lighting.regrade();
  });
  Promise.all([...Object.values(rec).map((r) => r.ent.__ready), book.ready]).then(() => { lighting.regrade(); bootMark('all-props'); });
  lighting.apply('pier');
  bootMark('world-built');
  return world;
}

// ───────────────────────── choreography ─────────────────────────
const HOLDS = {
  so: { offset: [0, 0.02, 0.2] },
  bachkhoa: { offset: [0, -0.15, 0.2] },
  hatke: { socket: 'L', offset: [0, -0.035, 0.01] },       // small things sit in the hand the reach / inspect poses lift
  bang_moc: { socket: 'L', offset: [0, -0.03, 0.02] },
};

export function createChapterActions(ctx) {
  const { cast, world } = ctx;
  // the kit's hand sockets fit the small characters; de Mestral is sculpted at full size, so move them to his hands
  const man = cast.actors.demestral;
  for (const k of ['L', 'R']) {
    const sock = man?.sockets?.[k], bone = sock?.parent;
    if (!bone) continue;
    const ws = bone.getScale().y || 1;
    sock.setLocalPosition((k === 'L' ? 0.015 : -0.015) / ws, -(man.spec.height * 0.19) / ws, 0.03 / ws);
  }
  world.attachBurrs(cast);

  const calls = {
    // the dog dashes right through the burdock bush, shakes itself on the far side and trots back with burrs in its coat
    cunQuaBui({ later, cast: c, world: w, now }) {
      const back = () => c.walkTo('cun', 0.8, 0.45, { speed: 1.8, facePos: [0.2, 1.6], ignoreCollisions: true });
      if (now) { c.setActorImmediate('cun', { x: 0.8, z: 0.45, yaw: -30 }); w.setState('hatke', 'bamCun', true); return; }
      c.walkTo('cun', 1.35, -0.32, {
        speed: 2.3, ignoreCollisions: true,
        onArrive: () => {
          w.setState('bui_nguubang', 'layDong');
          w.setState('hatke', 'bamCun');
          c.walkTo('cun', 2.15, 0.15, { speed: 2.3, facePos: [0.8, 0.9], ignoreCollisions: true, onArrive: () => later(450, back) });
        },
      });
    },
  };
  return createChoreography(ctx, { holds: HOLDS, calls }).actions;
}
