// phatminh chapter kit (Story Kit v9) — reusable runtime for "one seamless world" chapters.
// Nothing here knows about a particular story: a chapter's world-stage.js passes its own data in.
//   loadWorld        world.glb + UV1 lightmap, kit storybook shader per mesh, unlit skies / glows, kit trees + meadow
//   filterMeadow     removes kit grass / flowers where the chapter has water, floors or furniture (engine untouched)
//   createPropBox    sculpted prop GLBs with a home pose each, re-homed on reset
//   createLighting   named light keys (sun, tint, ambient, sky, glows) that can be blended
//   createCamera     zone-to-zone glide (travel) and per-beat close-ups (focus) on top of the shell's camera
//   createPageBook   the notebook page and its erase step (re-exported from engine/phatminh-steps.js)
//   createStarFx     little star sparkle
//   createChoreography  runs the script's `do` commands, scene journeys, jumps (previous button / QA) and buttons
import { installNavWalk } from '../shared/nav-walk.js?v=2';
import { applyStorybookShader, setStorybookTime } from '../engine/storybook-shader.js';
import { buildInstancedMeadow } from '../engine/meadow-instanced.js';
import { buildWatercolorTreeBillboards } from '../engine/tree-billboards.js';
import { installSubtitleSafeFrame } from '../engine/phatminh-fixes.js?v=2';
import { createPageBook, createStepGate, openEraseStep } from '../engine/phatminh-steps.js?v=2';
import { loadPalettePreset, loadGlbContainer } from '../engine/world-helpers-v9.js';

export { setStorybookTime, createPageBook };

// ───────────────────────── loading ─────────────────────────
export function loadContainer(app, url) {
  return new Promise((res) => app.assets.loadFromUrl(url, 'container', (err, a) => {
    if (err || !a) { console.warn('missing model', url, err); res(null); } else res(a);
  }));
}
export function loadTexture(app, url) {
  return new Promise((res) => app.assets.loadFromUrl(url, 'texture', (err, a) => res(err || !a ? null : a.resource)));
}
export function loadImage(url) {
  return new Promise((res) => { const im = new Image(); im.onload = () => res(im); im.onerror = () => res(null); im.src = url; });
}

// unlit glow / sky: colour straight from the painted vertex colours
function makeUnlit(mi) {
  const m = mi.material.clone();
  m.useLighting = false;
  m.useFog = false;
  m.diffuse = new pc.Color(0, 0, 0);
  m.diffuseVertexColor = false;
  m.emissive = new pc.Color(1, 1, 1);
  m.emissiveVertexColor = true;
  m.emissiveMap = null;
  m.update();
  mi.material = m;
  return m;
}

export { installGpuWatchdog } from '../shared/gpu-watch.js?v=8';

// ───────────────────────── the world ─────────────────────────
// cfg: { url, lightmapUrl, preset, profile:{node:storybookProfile}, unlit:[], lightmapped:[], castShadows:RegExp, noReceive:RegExp }
export async function loadWorld(app, root, cfg, helpers = {}) {
  const [{ key: palettePreset, preset, LT, SH }, asset, lightmap] = await Promise.all([
    loadPalettePreset('../engine/palette-lock.json', cfg.preset || 'a-day-out-meadow'),
    loadGlbContainer(app, cfg.url),
    loadTexture(app, cfg.lightmapUrl),
  ]);
  if (asset?.resource) helpers.fixContainerForWebgpu?.(app.graphicsDevice, asset.resource);
  app.scene.fog.type = pc.FOG_LINEAR;
  app.scene.fog.color = new pc.Color().fromString(LT.fogColor || '#cdeaea');
  app.scene.fog.start = LT.fogStart ?? 30;
  app.scene.fog.end = LT.fogEnd ?? 82;
  if (lightmap) { lightmap.addressU = pc.ADDRESS_CLAMP_TO_EDGE; lightmap.addressV = pc.ADDRESS_CLAMP_TO_EDGE; }
  const ent = asset.resource.instantiateRenderEntity({ castShadows: false, receiveShadows: true });
  root.addChild(ent);
  const named = {}, unlitMats = {}, mats = {};
  const stats = { tris: 0, meshes: 0, uv1: 0 };
  const seen = new Set();
  for (const rc of ent.findComponents('render')) {
    let node = rc.entity;
    while (node.parent && node.parent !== ent && !cfg.profile[node.name] && !cfg.unlit.includes(node.name)) node = node.parent;
    const name = node.name;
    named[name] = rc.entity;
    rc.castShadows = cfg.castShadows.test(name);
    rc.receiveShadows = !cfg.unlit.includes(name) && !(cfg.noReceive && cfg.noReceive.test(name));
    for (const mi of rc.meshInstances) {
      mi.cull = true;
      stats.meshes++;
      stats.tris += (mi.mesh.primitive[0].count || 0) / 3;
      if (mi.mesh.vertexBuffer?.format?.elements?.some((e) => e.name === pc.SEMANTIC_TEXCOORD1)) stats.uv1++;
      if (cfg.unlit.includes(name)) (unlitMats[name] ||= []).push(makeUnlit(mi));
      else if (!seen.has(mi.material)) {
        seen.add(mi.material);
        const m = mi.material;
        (mats[name] ||= []).push(m);
        m.gloss = 0.05;
        m.useMetalness = false;
        m.specular = new pc.Color(0.03, 0.03, 0.03);
        if (lightmap && cfg.lightmapped.includes(name)) { m.lightMap = lightmap; m.lightMapUv = 1; }
        applyStorybookShader(m, cfg.profile[name] || 'architecture', SH, LT);
        m.update();
      }
    }
  }
  // the kit's watercolour canopies + velvet grass and wildflowers, read straight from the GLB markers / terrain
  buildWatercolorTreeBillboards(app, root, ent, LT);
  buildInstancedMeadow(app, root, ent, SH, LT);
  for (const rc of ent.findComponents('render')) if (rc.entity.name.startsWith('Inst_TreeCanopy')) rc.enabled = false;
  return { ent, named, unlitMats, mats, stats, palettePreset, preset, LT, SH };
}

// keep(x, z, isFlower) decides which of the kit's instanced tufts stay; the instance buffers are compacted in place
export function filterMeadow(root, keep) {
  let kept = 0, total = 0;
  for (const e of root.find((n) => n.name === 'InstancedGrassCarpet' || String(n.name).startsWith('InstancedFlower_'))) {
    const flower = e.name !== 'InstancedGrassCarpet';
    for (const mi of e.render?.meshInstances || []) {
      const vb = mi.instancingData?.vertexBuffer;
      if (!vb) continue;
      const d = new Float32Array(vb.lock());
      const n = mi.instancingCount;
      let k = 0;
      for (let i = 0; i < n; i++) {
        if (!keep(d[i * 16 + 12], d[i * 16 + 14], flower)) continue;
        if (k !== i) d.copyWithin(k * 16, i * 16, i * 16 + 16);
        k++;
      }
      vb.unlock();
      mi.instancingCount = k;
      kept += k; total += n;
      if (!k) e.enabled = false;
    }
  }
  return { kept, total };
}

// ───────────────────────── props ─────────────────────────
export function createPropBox(app, root, SH, LT) {
  const rec = {}, props = {};
  function fill(holder, asset, { scale = 1, tweak } = {}) {
    const inst = asset.resource.instantiateRenderEntity({ castShadows: false, receiveShadows: false });
    const sizer = new pc.Entity('size');      // a quantised GLB's own root may already carry a scale: never overwrite it
    sizer.addChild(inst);
    holder.addChild(sizer);
    sizer.setLocalScale(scale, scale, scale);
    for (const rc of inst.findComponents('render')) for (const mi of rc.meshInstances) {
      mi.cull = true;
      const m = mi.material.clone();
      m.useMetalness = false;
      m.gloss = m.blendType === pc.BLEND_NORMAL ? 0.7 : 0.08;
      m.specular = new pc.Color(0.05, 0.05, 0.05);
      tweak?.(m, rc.entity.name);
      applyStorybookShader(m, 'propClean', SH, LT);
      m.update();
      mi.material = m;
    }
    holder.__model = sizer;
  }
  return {
    rec, props,
    // key, Promise<asset>|asset, home position; the holder exists at once, the model arrives when it is loaded
    add(key, asset, pos, { rot = [0, 0, 0], hidden = false, scale = 1, parent = root, tweak, onReady } = {}) {
      const holder = new pc.Entity('Prop_' + key);
      parent.addChild(holder);
      rec[key] = { ent: holder, home: { pos, rot, parent }, hidden };
      props[key] = holder;
      holder.setLocalPosition(...pos);
      holder.setLocalEulerAngles(...rot);
      holder.enabled = !hidden;
      holder.__ready = Promise.resolve(asset).then((a) => { if (a) fill(holder, a, { scale, tweak }); onReady?.(holder); return holder; });
      return holder;
    },
    clone(asset, parent, { scale = 1 } = {}) { const h = new pc.Entity('PropClone'); parent.addChild(h); fill(h, asset, { scale }); return h; },
    reset(key) {
      const r = rec[key];
      if (!r) return;
      if (r.ent.parent !== r.home.parent) r.ent.reparent(r.home.parent);
      r.ent.setLocalPosition(...r.home.pos);
      r.ent.setLocalEulerAngles(...r.home.rot);
      r.ent.setLocalScale(1, 1, 1);
      r.ent.enabled = !r.hidden;
    },
    // small unlit glow on one node of a prop (a lamp, a mirror)
    glow(node, k, hex = '#ffffff') {
      if (!node) return;
      const c = new pc.Color().fromString(hex);
      for (const rc of node.findComponents('render')) for (const mi of rc.meshInstances) {
        mi.material.emissive = new pc.Color(c.r * k, c.g * k, c.b * k); mi.material.update();
      }
    },
  };
}

// ───────────────────────── light ─────────────────────────
const mixN = (a, b, e) => a + (b - a) * e;
const mixA = (a, b, e) => a.map((v, i) => mixN(v, b[i], e));
const hexRgb = (h) => { const c = new pc.Color().fromString(h); return [c.r, c.g, c.b]; };

// keys: { name: { tint, sun:'#hex', k, dir:[x,y,z], ambient, clear, exposure, sky:'Sky_X', cx, glow:{ node: level } } }
export function createLighting(app, root, world, keys) {
  const { named, unlitMats } = world;
  const skyNames = [...new Set(Object.values(keys).map((k) => k.sky))];
  const glowNames = [...new Set(Object.values(keys).flatMap((k) => Object.keys(k.glow || {})))];
  const unlitSet = new Set(Object.values(unlitMats).flat());
  const canopyMat = root.findByName('TreeBillboardCanopies')?.render?.meshInstances?.[0]?.material;
  // one-time hook: the canopy's fixed watercolour ramp is multiplied by a grade uniform (set per light key)
  if (canopyMat) {
    const g = canopyMat.getShaderChunks(pc.SHADERLANGUAGE_GLSL);
    g.set('litUserDeclarationPS', (g.get('litUserDeclarationPS') || '') + 'uniform vec3 uSbGrade;\n');
    g.set('endPS', g.get('endPS').replace('toneMap(wcCol)', 'toneMap(wcCol * uSbGrade)'));
    if (pc.SHADERLANGUAGE_WGSL) {
      const w = canopyMat.getShaderChunks(pc.SHADERLANGUAGE_WGSL);
      if (w.get('endPS')) {
        w.set('litUserDeclarationPS', (w.get('litUserDeclarationPS') || '') + 'uniform uSbGrade: vec3f;\n');
        w.set('endPS', w.get('endPS').replace('toneMap(wcCol)', 'toneMap(wcCol * uniform.uSbGrade)'));
      }
    }
    canopyMat.setParameter('uSbGrade', [1, 1, 1]);
    canopyMat.update();
  }
  let lastTint = [1, 1, 1], tintKey = '1,1,1';
  function grade(tint, force) {
    lastTint = tint;
    const key = tint.map((v) => v.toFixed(3)).join(',');
    if (key === tintKey && !force) return;
    tintKey = key;
    const done = new Set();
    for (const rc of app.root.findComponents('render')) for (const mi of rc.meshInstances) {
      const m = mi.material;
      if (!m || done.has(m) || unlitSet.has(m) || m === canopyMat || !m.useLighting || !m.diffuse) continue;
      done.add(m);
      if (!m.__baseDiffuse) { if (tint.every((v) => v === 1)) continue; m.__baseDiffuse = m.diffuse.clone(); }
      m.diffuse = new pc.Color(m.__baseDiffuse.r * tint[0], m.__baseDiffuse.g * tint[1], m.__baseDiffuse.b * tint[2]);
      m.update();
    }
    canopyMat?.setParameter('uSbGrade', tint);
  }
  function setSky(A, B, e) {
    for (const k of skyNames) {
      const ent = named[k];
      if (!ent) continue;
      const incoming = k === B.sky && A.sky !== B.sky;
      ent.enabled = (k === A.sky && (e < 1 || A.sky === B.sky)) || (k === B.sky && (e > 0 || A.sky === B.sky));
      const fading = incoming && e > 0 && e < 1;
      if (!ent.__baseScale) ent.__baseScale = ent.getLocalScale().clone();
      const s = fading ? 0.985 : 1;      // the incoming sky sits a hair inside the outgoing one
      ent.setLocalScale(ent.__baseScale.x * s, ent.__baseScale.y * s, ent.__baseScale.z * s);
      for (const m of unlitMats[k] || []) {
        const want = fading ? 'fade' : 'solid';
        if (m.__skyMode === want && !fading) continue;
        m.__skyMode = want;
        m.blendType = fading ? pc.BLEND_NORMAL : pc.BLEND_NONE;
        m.opacity = fading ? e : 1;
        m.depthWrite = !fading;
        m.update();
      }
    }
  }
  let tick = 0;
  const api = {
    current: null,
    mix(aKey, bKey, e) {
      const A = keys[aKey], B = keys[bKey];
      const settled = e <= 0 || e >= 1;
      const cx = mixN(A.cx, B.cx, e), dir = mixA(A.dir, B.dir, e);
      const s = app.root.findByName('PrimarySun');
      if (s) {
        s.light.color = new pc.Color(...mixA(hexRgb(A.sun), hexRgb(B.sun), e));
        s.light.intensity = mixN(A.k, B.k, e);
        s.setPosition(cx + dir[0], dir[1], dir[2]);     // a directional light shines down its -Y axis
        s.lookAt(cx, 0, -1.0);
        s.rotateLocal(90, 0, 0);
        if (settled || tick % 8 === 0) s.light.shadowUpdateMode = pc.SHADOWUPDATE_THISFRAME;
      }
      if (settled || tick % 3 === 0) grade(mixA(A.tint, B.tint, e), false);   // every material: not on every frame
      tick++;
      app.scene.ambientLight = new pc.Color(...mixA(A.ambient, B.ambient, e));
      app.scene.exposure = mixN(A.exposure, B.exposure, e);
      const cam = app.root.findByName('MainCamera');
      if (cam) cam.camera.clearColor = new pc.Color(...mixA(A.clear, B.clear, e));
      setSky(A, B, e);
      for (const g of glowNames) {
        const v = mixN(A.glow?.[g] ?? 0, B.glow?.[g] ?? 0, e);
        for (const m of unlitMats[g] || []) { m.emissive = new pc.Color(v, v, v); m.update(); }
        if (named[g]) named[g].enabled = v > 0.02;
      }
    },
    apply(key) { api.current = key; api.mix(key, key, 1); },
    regrade() { grade(lastTint, true); },
  };
  return api;
}

// ───────────────────────── camera ─────────────────────────
const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);

// update(dt) must run after the shell has placed its own camera (that is, from world.update)
export function createCamera(app, lighting, { farClip = 130, farZones = 9.4 } = {}) {
  const cam = () => app.root.findByName('MainCamera');
  const safe = installSubtitleSafeFrame(app);
  let travel = null;
  const focus = { goal: null, last: null, k: 0, ms: 1100, from: null, s: 1, pose: null, up: 0 };
  const p = new pc.Vec3(), q = new pc.Quat(), goalP = new pc.Vec3(), goalT = new pc.Vec3();
  const probe = new pc.Entity('FocusProbe');
  app.root.addChild(probe);
  const api = {
    get traveling() { return Boolean(travel); },
    // glide from where the camera is now into the pose the shell gives the new scene, fading the light on the way
    travelTo(toKey, { ms = 3800, glide = true } = {}) {
      const c = cam();
      travel = { from: lighting.current || toKey, to: toKey, ms, glide, acc: 0, p0: c?.getPosition().clone(), r0: c?.getRotation().clone(), f0: c?.camera.fov, o0: c?.camera.camera.projectionOffset.y ?? 0 };
      lighting.current = toKey;
      // the pose we leave from already holds any close-up
      focus.goal = null; focus.k = 0;
      safe.enabled = true;
    },
    stopTravel() { travel = null; },
    // close-up for one beat: { target:[x,y,z], yaw, pitch, dist, fov } or null to go back to the scene's own framing
    focus(cfg, instant = false) {
      focus.goal = cfg || null;
      // from one close-up to the next the camera glides, it never cuts
      if (cfg && cfg !== focus.last && focus.k > 0 && focus.pose && !instant) { focus.from = { ...focus.pose, p: focus.pose.p.clone(), q: focus.pose.q.clone(), up: focus.up }; focus.s = 0; } else if (cfg) { focus.from = null; focus.s = 1; }
      if (cfg) focus.last = cfg;
      if (instant) focus.k = cfg ? 1 : 0;
    },
    get focused() { return focus.goal ? focus.k : 0; },
    update(dt) {
      const c = cam();
      if (!c) return;
      if (c.camera.farClip !== farClip) c.camera.farClip = farClip;
      if (travel) {
        travel.acc += dt * 1000;
        const t = Math.min(1, travel.acc / travel.ms), e = ease(t);
        lighting.mix(travel.from, travel.to, e);
        if (travel.glide && travel.p0) {
          const lift = Math.sin(Math.PI * e);
          p.lerp(travel.p0, c.getPosition(), e);
          p.y += lift * 0.7; p.z += lift * 1.3;
          q.slerp(travel.r0, c.getRotation(), e);
          c.camera.fov = mixN(travel.f0, c.camera.fov, e);
          c.setPosition(p); c.setRotation(q);
        }
        if (t >= 1) { travel = null; lighting.apply(lighting.current); }
        return;
      }
      const goingIn = Boolean(focus.goal);
      focus.k = Math.max(0, Math.min(1, focus.k + (goingIn ? 1 : -1) * (dt * 1000) / focus.ms));
      safe.enabled = !goingIn;
      if (focus.k > 0 && focus.last) {
        const F = focus.last, e = ease(focus.k);
        const cv = app.graphicsDevice.canvas.getBoundingClientRect();
        const aspect = cv.width / Math.max(1, cv.height);
        const d = F.dist * (aspect < 1.35 ? 1.35 / Math.max(0.42, aspect) : 1);   // portrait: step back, same width in view
        const yr = F.yaw * Math.PI / 180, pr = F.pitch * Math.PI / 180;
        goalT.set(...F.target);
        goalP.set(F.target[0] + Math.sin(yr) * Math.cos(pr) * d, F.target[1] + Math.sin(pr) * d, F.target[2] + Math.cos(yr) * Math.cos(pr) * d);
        probe.setPosition(goalP); probe.lookAt(goalT);
        let gq = probe.getRotation(), gf = F.fov; focus.up = F.up ?? 0;
        if (focus.from && focus.s < 1) {
          focus.s = Math.min(1, focus.s + (dt * 1000) / focus.ms); const g = ease(focus.s);
          goalP.lerp(focus.from.p, goalP, g); gq = new pc.Quat().slerp(focus.from.q, gq, g); gf = mixN(focus.from.f, gf, g); focus.up = mixN(focus.from.up, focus.up, g);
        }
        focus.pose = { p: goalP.clone(), q: gq.clone(), f: gf };
        p.lerp(c.getPosition(), goalP, e);
        q.slerp(c.getRotation(), gq, e);
        c.camera.fov = mixN(c.camera.fov, gf, e);
        c.setPosition(p); c.setRotation(q);
      }
    },
  };
  // a close-up frames its subject itself: fade the subtitle lens shift out while it is on
  const off = new pc.Vec2();
  app.on('prerender', () => {      // after the shared subtitle fix, which listens to the same event
    const c = cam();
    if (!c || (focus.k <= 0 && !travel)) return;
    const H = app.graphicsDevice.canvas.getBoundingClientRect().height || 1;
    if (travel) { off.set(0, mixN(travel.o0, -2 * safe.shift / H, ease(Math.min(1, travel.acc / travel.ms)))); c.camera.camera.projectionOffset = off; return; }   // the picture's own shift glides along, no nudge at the start of a scene
    const up = focus.up;                                        // fraction of the screen height to lift the subject
    off.set(0, mixN(-2 * safe.shift / H, -2 * up, ease(focus.k)));
    c.camera.camera.projectionOffset = off;
  });
  api.safeFrame = safe;
  return api;
}

// ───────────────────────── star sparkle ─────────────────────────
export function createStarFx(app, root) {
  const mat = new pc.StandardMaterial();
  mat.useLighting = false;
  mat.diffuse = new pc.Color(0, 0, 0);
  mat.emissive = new pc.Color(1.0, 0.86, 0.36);
  mat.update();
  const bits = [];
  for (let i = 0; i < 6; i++) {
    const e = new pc.Entity('StarFx' + i);
    e.addComponent('render', { type: 'sphere', material: mat, castShadows: false, receiveShadows: false });
    e.enabled = false;
    root.addChild(e);
    bits.push(e);
  }
  let fx = null;
  return {
    play(at) { fx = { t0: performance.now(), p: at }; bits.forEach((e) => { e.enabled = true; }); },
    update() {
      if (!fx) return;
      const t = (performance.now() - fx.t0) / 1100;
      bits.forEach((e, i) => {
        const a = (i / bits.length) * Math.PI * 2, r = 0.12 + t * 0.55, s = Math.max(0, 0.07 * (1 - t));
        e.setPosition(fx.p[0] + Math.cos(a) * r, fx.p[1] + Math.sin(a) * r * 0.8, fx.p[2]);
        e.setLocalScale(s, s, s);
      });
      if (t >= 1) { fx = null; bits.forEach((e) => { e.enabled = false; }); }
    },
  };
}

// ───────────────────────── choreography ─────────────────────────
// Script commands (`do`): ['pose',id,pose,face?,speaking?] ['walk',id,[x,z],face?,speed?,poseOnArrive?] ['fly',id,[x,y,z],face?,speed?]
//   ['face',id,target] ['interact',id,{at:[x,z],face,pose,speed,wait,then:[…],after}] ['hold',id,prop] ['drop',id] ['show',prop]
//   ['state',key,value] ['fx',[x,y,z]] ['delay',ms,cmd] ['focus',cfg|null] ['call',name,…args]
// A face target is an [x,z] pair, a cast id or a prop key.
export function createChoreography({ app, world, cast, script }, { holds = {}, calls = {}, onEnter } = {}) {
  const timers = [];
  const later = (ms, fn) => timers.push(setTimeout(fn, ms));
  const clearTimers = () => { while (timers.length) clearTimeout(timers.pop()); };
  const hidden = {};
  const setVisible = (id, v) => { hidden[id] = !v; cast.setActorVisible(id, v); };
  const faceXZ = (t) => {
    if (!t) return null;
    if (Array.isArray(t)) return t;
    const a = cast.actors[t];
    if (a) return [a.curX, a.curZ];
    const e = world.props[t];
    if (e) { const q = e.getPosition(); return [q.x, q.z]; }
    return null;
  };
  function hold(id, key) {
    const a = cast.actors[id], e = world.props[key], h = holds[key] || {};
    if (!a || !e) return;
    e.enabled = true;
    if (a.heldProp?.ent === e) return;
    for (const o of Object.values(cast.actors)) if (o.heldProp?.ent === e) cast.releaseProp(o.spec.id);
    cast.holdProp(id, e, h.socket || 'FRONT', h.offset || [0, 0.02, 0.2], h.euler || [0, 0, 0], [1, 1, 1]);
  }
  // `now` = a jump (previous button, QA): end states only, no walking
  function run(cmd, now = false) {
    const [op, ...a] = cmd;
    switch (op) {
      case 'pose': cast.setPose(a[0], a[1], { facePos: faceXZ(a[2]), speaking: Boolean(a[3]) }); break;
      case 'walk':
        if (now) place(a[0], a[1], a[2]);
        else cast.walkTo(a[0], a[1][0], a[1][1], { facePos: faceXZ(a[2]), speed: a[3] ?? 1.45, poseOnArrive: a[4] || 'idle' });
        break;
      case 'fly':
        if (now) cast.setActorImmediate(a[0], { x: a[1][0], y: a[1][1], z: a[1][2], pose: 'idle' });
        else cast.flyTo(a[0], a[1][0], a[1][1], a[1][2], { facePos: faceXZ(a[2]), speed: a[3] ?? 1.4 });
        break;
      case 'face': { const t = faceXZ(a[1]); if (t) cast.faceAt(a[0], t); break; }
      case 'interact': {
        const o = a[1];
        if (now) { place(a[0], o.at, o.face); for (const c of o.then || []) run(c, true); break; }
        cast.walkTo(a[0], o.at[0], o.at[1], {
          facePos: faceXZ(o.face), speed: o.speed ?? 1.8, poseOnArrive: o.pose || 'reachTouch',
          onArrive: () => later(o.wait ?? 320, () => {
            for (const c of o.then || []) run(c);
            if (o.after) later(620, () => cast.setPose(a[0], o.after, { facePos: faceXZ(o.afterFace || o.face) }));
          }),
        });
        break;
      }
      case 'hold': hold(a[0], a[1]); break;
      case 'drop': cast.releaseProp(a[0]); break;
      case 'show': { const e = world.props[a[0]]; if (e) e.enabled = true; break; }
      case 'state': world.setState(a[0], a[1], now); break;
      case 'fx': if (!now) world.starFx(a[0]); break;
      case 'delay': if (now) run(a[1], true); else later(a[0], () => run(a[1])); break;
      case 'focus': world.camera.focus(a[0], now); break;
      case 'call': calls[a[0]]?.({ run, later, cast, world, now }, ...a.slice(1)); break;
      default: console.warn('unknown op', op);
    }
  }
  world.run = (c, now) => run(c, now);
  const way = world.way = installNavWalk({ cast, obstacles: () => world.obstacles, soft: world.soft || [], props: () => world.props, x0: -14.5, x1: 14.5 });
  function place(id, xz, face) {
    const act = cast.actors[id];
    if (!act || !xz) return;
    const f = faceXZ(face);
    const yaw = f ? Math.atan2(f[0] - xz[0], f[1] - xz[1]) * 180 / Math.PI : act.curYaw;
    cast.setActorImmediate(id, { x: xz[0], z: xz[1], yaw, pose: 'idle' });
  }

  // ── a journey: friends run over in loose lanes of the path, the furthest one sets off first
  const LANES = [0.15, 0.55, 0.95, 1.3, 0.35];
  function runTo(id, p, lane, delay, ms) {
    later(delay, () => {
      const a = cast.actors[id];
      if (!a) return;
      const dist = Math.abs(a.curX - p.x);
      const speed = Math.max(1.7, Math.min(4.2, dist / (ms * 0.00082)));
      if (a.spec.hover) { cast.flyTo(id, p.x, p.y ?? 1.56, p.z, { speed: speed * 1.05 }); return; }
      const face = p.yaw !== undefined ? [p.x + Math.sin(p.yaw * Math.PI / 180), p.z + Math.cos(p.yaw * Math.PI / 180)] : null;
      const settle = Math.min(1.7, speed * 0.6);
      const finish = () => cast.walkTo(id, p.x, p.z, { speed: settle, facePos: face, poseOnArrive: 'idle', ignoreCollisions: Boolean(p.via) });
      // p.via = corner points to walk round furniture before the final spot (behind a workbench, for example)
      const corners = [...(p.via || [])];
      const last = () => { const c = corners.shift(); if (c) cast.walkTo(id, c[0], c[1], { speed: Math.max(settle, 1.9), poseOnArrive: 'idle', ignoreCollisions: true, onArrive: last }); else finish(); };
      if (dist > 2.5) {       // step into an own lane first, run along it, then settle: friends never run inside one another
        const dir = Math.sign(p.x - a.curX), z = LANES[lane % LANES.length];
        cast.walkTo(id, a.curX + dir * 1.3, way.openLane(a.curX + dir * 1.3, z), { speed, ignoreCollisions: true, onArrive: () =>
          cast.walkTo(id, (corners[0]?.[0] ?? p.x) - dir * 0.7, way.openLane((corners[0]?.[0] ?? p.x) - dir * 0.7, z), { speed, ignoreCollisions: true, onArrive: last }) });
      }
      else last();
    });
  }
  function runAll(list, ms) {
    const byZ = list.filter(([id]) => !cast.actors[id]?.spec.hover).sort((u, v) => u[1].z - v[1].z);
    // whoever stands nearest to the goal sets off first: nobody has to run through a friend still standing there
    const way1 = Math.sign(list.reduce((m, [id, p]) => m + p.x - (cast.actors[id]?.curX ?? p.x), 0)) || 1, ahead = ([id]) => (cast.actors[id]?.curX ?? 0) * way1;
    [...list].sort((u, v) => ahead(v) - ahead(u)).forEach(([id, p], k) => runTo(id, p, byZ.findIndex((e) => e[0] === id), k * 150, ms - k * 150));
  }
  // things carried in the arms are tucked away (shrink out) before a run, unless the scene we go to keeps them
  function tuck(keep = []) {
    for (const a of Object.values(cast.actors)) {
      const h = a.heldProp;
      if (!h || keep.some((k) => world.props[k] === h.ent)) continue;
      const t0 = performance.now();
      const step = () => {
        if (a.heldProp !== h) return;
        const k = 1 - Math.min(1, (performance.now() - t0) / 260);
        h.worldScale = [k, k, k].map((v) => Math.max(0.001, v));
        if (k > 0) requestAnimationFrame(step);
        else { cast.releaseProp(a.spec.id); const key = Object.keys(world.props).find((n) => world.props[n] === h.ent); if (key) world.stowProp(key); }
      };
      step();
    }
  }
  const put = (id, p) => { setVisible(id, true); cast.setActorImmediate(id, { x: p.x, y: p.y, z: p.z, yaw: p.yaw ?? 0, pose: 'idle' }); };

  let curScene = -1, curZone = null, arriveMs = 0;
  function enterScene(s, jump) {
    const sc = script.scenes[s], prev = script.scenes[curScene];
    arriveMs = 0;
    if (jump || !prev) {
      world.camera.stopTravel();
      world.lighting.apply(sc.light);
      world.camera.focus(null, true);
      for (const a of Object.values(cast.actors)) if (a.heldProp) cast.releaseProp(a.spec.id);
      world.resetAll();
      for (const id of Object.keys(cast.actors)) if (!(sc.startActors || {})[id]) setVisible(id, false);
      for (const [id, p] of Object.entries(sc.startActors || {})) put(id, p);
      for (const [k, v] of Object.entries(sc.state || {})) world.setState(k, v, true);
    } else {
      const zoneChanged = sc.zone !== curZone;
      const ms = zoneChanged ? sc.travelMs || 3800 : 2400;
      world.camera.focus(null);
      world.camera.travelTo(sc.light, { ms, glide: zoneChanged });
      arriveMs = ms + 150;
      tuck(sc.carry);
      for (const cmd of sc.leave || []) run(cmd);
      const runners = [];
      for (const [id, p] of Object.entries(sc.startActors || {})) {
        if (hidden[id]) put(id, p);        // someone who lives in the new place is already there
        else runners.push([id, p]);
      }
      runAll(runners, ms);
      later(ms * 0.55, () => {             // the old zone goes back to its own state once the camera has left it
        world.resetZone(prev.zone);
        for (const [k, v] of Object.entries(sc.state || {})) world.setState(k, v, true);
        for (const id of Object.keys(cast.actors)) if (!(sc.startActors || {})[id]) setVisible(id, false);
      });
    }
    onEnter?.(s, jump);
    curScene = s; curZone = sc.zone;
  }

  const actions = {};
  const gate = createStepGate();
  let last = null, forced = false;
  script.scenes.forEach((sc, s) => sc.beats.forEach((b, i) => {
    actions[b.action] = () => {
      clearTimers();
      if (b.interactive && b.interactive.type !== 'quiz') gate.wait(); else gate.done();   // the story waits for the child's step
      const prevLen = last ? script.scenes[last.s].beats.length : 0;
      const natural = !forced && last && ((s === last.s && i === last.i + 1) || (s === last.s + 1 && i === 0 && last.i === prevLen - 1));
      forced = false;
      last = { s, i };
      if (!natural) {
        enterScene(s, true);
        for (let j = 0; j < i; j++) { const pb = sc.beats[j]; for (const c of [...(pb.do || []), ...(pb.interactive?.do || []), ...(pb.interactive?.onDone || [])]) run(c, true); }
        world.camera.focus(b.focus || null, true);
      } else if (i === 0) enterScene(s, false);
      else { arriveMs = 0; world.camera.focus(b.focus || null); }
      const go = () => { if (natural && i === 0 && b.focus) world.camera.focus(b.focus); for (const c of b.do || []) run(c); };
      if (natural && i === 0 && arriveMs) later(arriveMs, go); else go();
    };
  }));
  queueMicrotask(() => {      // QA / debug jumps through window.__story always snap into place
    const st = window.__story;
    if (!st) return;
    const g = st.goToScene, gb = st.goToBeat; st.step = (s, b) => gb(s, b);
    st.goToScene = (idx, o = {}) => { forced = true; return g(idx, o); };
    st.goToBeat = (s, b, o) => { forced = true; return gb(s, b, o); };
  });

  // panels wait for the journey to end, so nothing covers the glide (and only if we are still on that beat)
  const beatKey = () => { const st = window.__story; return `${st?.getSceneIdx?.()}_${st?.getBeatIdx?.()}`; };
  function whenArrived(fn) {
    const key = beatKey();
    const tick = () => { if (beatKey() !== key) return; if (world.camera.traveling) { setTimeout(tick, 120); return; } fn(); };
    setTimeout(tick, 60);
  }
  for (const sc of script.scenes) for (const b of sc.beats) {
    const it = b.interactive;
    if (!it) continue;
    if (it.type === 'action_btn') {
      actions[it.action] = () => {
        const btn = document.querySelector('#action-zone .action-pill');
        if (btn) btn.textContent = it.runningText || btn.textContent;
        for (const c of it.do || []) run(c);
        later(it.doneDelayMs || 2400, () => { gate.done(); if (btn) btn.textContent = it.doneText || '✓'; });
      };
      if (sc.beats[0] === b) {     // a scene's first button appears once everyone has arrived
        const plain = { ...it };
        it.type = 'custom';
        it.render = ({ actionZone }) => whenArrived(() => {
          const btn = document.createElement('button');
          btn.type = 'button'; btn.className = 'action-pill'; btn.textContent = plain.label;
          btn.addEventListener('click', () => { btn.disabled = true; actions[plain.action](); });
          actionZone.appendChild(btn);
        });
      }
    }
    if (it.kind === 'erase-page') it.render = ({ actionZone }) => whenArrived(() => openEraseStep({
      app, book: world.book, actionZone, it, gate,
      onStart: () => { for (const c of it.onStart || []) run(c); },
      onDone: () => { for (const c of it.onDone || []) run(c); },
    }));
  }
  return { actions, run, later };
}
