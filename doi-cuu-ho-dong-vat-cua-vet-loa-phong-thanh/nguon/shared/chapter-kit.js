// dongvatla chapter kit (Story Kit v9) — reusable runtime for "one seamless world" chapters.
// Nothing here knows about a particular story: a chapter's world-stage.js passes its own data in.
//   loadWorld        world.glb + UV1 lightmap, kit storybook shader per mesh, unlit skies / glows, kit trees + meadow
//   filterMeadow     removes kit grass / flowers where the chapter has water, floors or furniture (engine untouched)
//   createPropBox    sculpted prop GLBs with a home pose each, re-homed on reset
//   createLighting   named light keys (sun, tint, ambient, sky, glows) that can be blended
//   createCamera     zone-to-zone glide (travel) and per-beat close-ups (focus) on top of the shell's camera
//   createPageBook   a notebook page painted on a canvas, erased through a mask (swipe) on the 3D page itself
//   createStarFx     little star sparkle
//   createChoreography  runs the script's `do` commands, scene journeys, jumps (previous button / QA) and buttons
import { applyStorybookShader, setStorybookTime } from '../engine/storybook-shader.js';
import { buildInstancedMeadow } from '../engine/meadow-instanced.js';
import { buildWatercolorTreeBillboards } from '../engine/tree-billboards.js';
import { installSubtitleSafeFrame } from '../engine/book-fixes.js?v=1';
import { loadPalettePreset, loadGlbContainer } from '../engine/world-helpers-v9.js';

export { setStorybookTime };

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

export { installGpuWatchdog } from './gpu-watch.js?v=4';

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
export function createCamera(app, lighting, { farClip = 130, farZones = 9.4, crowd = () => [] } = {}) {
  const cam = () => app.root.findByName('MainCamera');
  const safe = installSubtitleSafeFrame(app);
  let travel = null, relit = null;
  const focus = { goal: null, last: null, k: 0, ms: 1100, from: null, b: 1, bms: 1100, lift: 0, side: 0 };   // k: wide view → close-up · b: one close-up → the next
  // where the camera stands for a framing, and how long a glide of that length takes: a far-away bear is not reached in one second
  const eye = (F, d = F.dist) => { const y = F.yaw * Math.PI / 180, h = F.pitch * Math.PI / 180; return [F.target[0] + Math.sin(y) * Math.cos(h) * d, F.target[1] + Math.sin(h) * d, F.target[2] + Math.cos(y) * Math.cos(h) * d]; };
  const pace = (a, b) => Math.max(1100, Math.min(3300, 1100 + 125 * (Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]) - 3)));
  // the close-up as it stands right now: gliding from the previous one, never jumping (yaw takes the short way round)
  const framing = () => {
    const F = focus.last, A = focus.from; if (!A || focus.b >= 1 || !F) return F; const e = ease(focus.b);
    return { target: mixA(A.target, F.target, e), yaw: A.yaw + (((F.yaw - A.yaw) % 360 + 540) % 360 - 180) * e, pitch: mixN(A.pitch, F.pitch, e), dist: mixN(A.dist, F.dist, e), fov: mixN(A.fov, F.fov, e), up: mixN(A.up ?? 0, F.up ?? 0, e), lift: focus.lift * Math.sin(Math.PI * e), side: focus.side * Math.sin(Math.PI * e) };
  };
  // a glide that would run through somebody goes over the heads instead: how high it has to rise on the way (crowd = [[x, z, top], …])
  const over = () => {
    const A = focus.from, F = focus.last, C = crowd(); let up = 0;
    for (let i = 1; i < 40; i++) {
      const e = i / 40, s = Math.sin(Math.PI * e), yaw = A.yaw + (((F.yaw - A.yaw) % 360 + 540) % 360 - 180) * e;
      const [x, y, z] = eye({ target: mixA(A.target, F.target, e), yaw, pitch: mixN(A.pitch, F.pitch, e), dist: mixN(A.dist, F.dist, e) });
      for (const [cx, cz, top] of C) if (Math.hypot(x - cx, z - cz) < .85) up = Math.max(up, Math.min(1.7, (top + .32 - y) / Math.max(.3, s)));
    }
    return up;
  };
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
    // change the light where we are; the framing stays
    relight(toKey, ms = 2400) { relit = { from: lighting.current || toKey, to: toKey, ms, acc: 0 }; lighting.current = toKey; },
    // close-up for one beat: { target:[x,y,z], yaw, pitch, dist, fov } or null to go back to the scene's own framing
    // via = [dx, up]: swing this far aside and up half way, where the straight way would cut through a house (tools/qa/xuyen.py, vong.py)
    focus(cfg, instant = false, via = null) {
      if (cfg && cfg !== focus.last) { focus.from = !instant && focus.k > 0 ? framing() : null; focus.b = focus.from ? 0 : 1; focus.lift = focus.side = 0; focus.last = cfg; if (focus.from) { focus.bms = pace(eye(focus.from), eye(cfg)); focus.lift = over() + (via?.[1] || 0); focus.side = via?.[0] || 0; } }
      focus.goal = cfg || null;
      if (instant) { focus.k = cfg ? 1 : 0; focus.b = 1; }
    },
    get focused() { return focus.goal ? focus.k : 0; },
    update(dt) {
      const c = cam();
      if (!c) return;
      if (c.camera.farClip !== farClip) c.camera.farClip = farClip;
      if (relit) { relit.acc += dt * 1000; const t = Math.min(1, relit.acc / relit.ms); if (travel || t >= 1) { if (!travel) lighting.apply(relit.to); relit = null; } else lighting.mix(relit.from, relit.to, ease(t)); }
      if (travel) {
        travel.acc += dt * 1000;
        const t = Math.min(1, travel.acc / travel.ms), e = ease(t);
        lighting.mix(travel.from, travel.to, e);
        if (travel.p0) {
          const lift = travel.glide ? Math.sin(Math.PI * e) : 0;   // a new scene in the same place: glide too, only without the lift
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
      if (focus.last && focus.k < 1) { const w = c.getPosition(); focus.ms = pace([w.x, w.y, w.z], eye(focus.last)); }
      focus.k = Math.max(0, Math.min(1, focus.k + (goingIn ? 1 : -1) * (dt * 1000) / focus.ms));
      safe.enabled = !goingIn;
      if (focus.k > 0 && focus.last) {
        focus.b = Math.min(1, focus.b + (dt * 1000) / focus.bms);
        const F = framing(), e = ease(focus.k);
        const cv = app.graphicsDevice.canvas.getBoundingClientRect();
        const aspect = cv.width / Math.max(1, cv.height);
        const d = F.dist * (aspect < 1.35 ? 1.35 / Math.max(0.42, aspect) : 1);   // portrait: step back, same width in view
        goalT.set(...F.target); goalP.set(...eye(F, d)); goalP.y += F.lift || 0; goalP.x += F.side || 0;
        probe.setPosition(goalP); probe.lookAt(goalT);
        p.lerp(c.getPosition(), goalP, e);
        q.slerp(c.getRotation(), probe.getRotation(), e);
        c.camera.fov = mixN(c.camera.fov, F.fov, e);
        c.setPosition(p); c.setRotation(q);
      }
    },
  };
  // a close-up frames its subject itself: fade the subtitle lens shift out while it is on
  const off = new pc.Vec2();
  app.on('prerender', () => {   // after every update; engine/book-fixes.js leaves the offset alone while a close-up is on
    const c = cam();
    if (!c || (focus.k <= 0 && !travel)) return;
    const H = app.graphicsDevice.canvas.getBoundingClientRect().height || 1;
    if (travel) { off.set(0, mixN(travel.o0, -2 * safe.shift / H, ease(Math.min(1, travel.acc / travel.ms)))); c.camera.camera.projectionOffset = off; return; }   // the picture's own shift glides along, no nudge at the start of a scene
    const up = framing()?.up ?? 0;                                        // fraction of the screen height to lift the subject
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

// ───────────────────────── notebook page with a real erase mask ─────────────────────────
export function createPageBook(app, { bookEnt, eraserEnt, wrongUrl, rightUrl, SH, LT, wrongBox = [40, 40, 270, 330] }) {
  const W = 640, H = 440;
  const canvas = document.createElement('canvas'); canvas.width = W; canvas.height = H;
  const cx = canvas.getContext('2d');
  const mask = document.createElement('canvas'); mask.width = W; mask.height = H;
  const mk = mask.getContext('2d', { willReadFrequently: true });
  const top = document.createElement('canvas'); top.width = W; top.height = H;
  const tx = top.getContext('2d');
  const tex = new pc.Texture(app.graphicsDevice, {
    width: W, height: H, format: pc.PIXELFORMAT_RGBA8, mipmaps: false, minFilter: pc.FILTER_LINEAR, magFilter: pc.FILTER_LINEAR,
    addressU: pc.ADDRESS_CLAMP_TO_EDGE, addressV: pc.ADDRESS_CLAMP_TO_EDGE,
  });
  const st = { mode: 'sai', wrong: null, right: null, auto: null };
  function paint() {
    cx.clearRect(0, 0, W, H);
    if (st.right) cx.drawImage(st.right, 0, 0);
    if (st.mode !== 'dung' && st.wrong) {
      tx.globalCompositeOperation = 'source-over';
      tx.clearRect(0, 0, W, H);
      tx.drawImage(st.wrong, 0, 0);
      tx.globalCompositeOperation = 'destination-out';
      tx.drawImage(mask, 0, 0);
      cx.drawImage(top, 0, 0);
    }
    tex.setSource(canvas);
  }
  const ready = Promise.all([loadImage(wrongUrl), loadImage(rightUrl), bookEnt.__ready]).then(([a, b]) => {
    st.wrong = a; st.right = b;
    for (const rc of bookEnt.findByName('page')?.findComponents('render') || []) for (const mi of rc.meshInstances) {
      const pm = new pc.StandardMaterial();
      pm.diffuse = new pc.Color(1, 1, 1);
      pm.diffuseMap = tex; pm.emissiveMap = tex;
      pm.emissive = new pc.Color(0.42, 0.40, 0.38);
      pm.gloss = 0.05; pm.useMetalness = false;
      applyStorybookShader(pm, 'propClean', SH, LT);
      pm.update();
      mi.material = pm;
    }
    paint();
  });
  // page image px -> book-local point (the sculpted page spread spans x ±0.228, y ±0.151)
  const local = (px, py) => {
    const x = -0.228 + (px - 28) / 583 * 0.456, y = 0.151 - (py - 20) / 387 * 0.302;
    return new pc.Vec3(x, y, 0.012 + 0.06 * Math.pow(Math.min(1, Math.abs(x) / 0.23), 0.7));
  };
  const s = new pc.Vec3(), w = new pc.Vec3();
  const book = {
    ready,
    get mode() { return st.mode; },
    setMode(m) { st.mode = m; st.auto = null; if (m !== 'dung') mk.clearRect(0, 0, W, H); paint(); },
    eraseAt(px, py, r = 34) {
      mk.fillStyle = '#000'; mk.beginPath(); mk.arc(px, py, r, 0, Math.PI * 2); mk.fill();
      paint();
      bookEnt.getWorldTransform().transformPoint(local(px, py).add(new pc.Vec3(0, 0, 0.012)), w);
      eraserEnt.enabled = true;
      eraserEnt.setPosition(w);
      const wag = new pc.Quat().setFromEulerAngles(0, 0, Math.sin(performance.now() * 0.02) * 14);
      eraserEnt.setRotation(new pc.Quat().mul2(bookEnt.getRotation(), new pc.Quat().mul2(new pc.Quat().setFromEulerAngles(90, 0, 0), wag)));
    },
    erasedFraction() {
      const d = mk.getImageData(...wrongBox).data;
      let n = 0, tot = 0;
      for (let i = 3; i < d.length; i += 36) { tot++; if (d[i] > 100) n++; }
      return n / Math.max(1, tot);
    },
    // CSS px on the canvas -> page px
    pick(cam, sx, sy) {
      const wt = bookEnt.getWorldTransform();
      let best = null, bd = 1e9;
      for (let py = 20; py <= 407; py += 9) for (let px = 28; px <= 611; px += 9) {
        wt.transformPoint(local(px, py), w);
        cam.worldToScreen(w, s);
        const d = (s.x - sx) ** 2 + (s.y - sy) ** 2;
        if (d < bd) { bd = d; best = [px, py]; }
      }
      return bd < 45 * 45 ? best : null;
    },
    screenRect(cam) {
      const wt = bookEnt.getWorldTransform();
      let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      for (const [px, py] of [[28, 20], [611, 20], [611, 407], [28, 407], [320, 213]]) {
        wt.transformPoint(local(px, py), w);
        cam.worldToScreen(w, s);
        x0 = Math.min(x0, s.x); y0 = Math.min(y0, s.y); x1 = Math.max(x1, s.x); y1 = Math.max(y1, s.y);
      }
      return { x0, y0, x1, y1 };
    },
    autoErase(ms = 1800) { st.auto = { t0: performance.now(), ms, k: 0 }; },
    update() {
      const a = st.auto;
      if (!a) return;
      const k = Math.min(1, (performance.now() - a.t0) / a.ms);
      const [bx, by, bw, bh] = wrongBox;
      while (a.k < k) {
        a.k += 0.012;
        const row = Math.floor(a.k * 9), f = (a.k * 9) % 1;
        book.eraseAt(bx + 10 + (row % 2 ? 1 - f : f) * (bw - 20), by + 10 + a.k * (bh - 10), 36);
      }
      if (k >= 1) st.auto = null;
    },
  };
  return book;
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
  function place(id, xz, face) {
    const act = cast.actors[id];
    if (!act || !xz) return;
    const f = faceXZ(face);
    const yaw = f ? Math.atan2(f[0] - xz[0], f[1] - xz[1]) * 180 / Math.PI : act.curYaw;
    cast.setActorImmediate(id, { x: xz[0], z: xz[1], yaw, pose: 'idle' });
  }

  // ── a journey: friends run over in loose lanes of the path, the furthest one sets off first
  const LANES = [0.2, 0.65, 1.1, 0.42];
  function runTo(id, p, lane, delay, ms) {
    later(delay, () => {
      const a = cast.actors[id];
      if (!a) return;
      const dist = Math.abs(a.curX - p.x);
      const speed = Math.max(1.7, Math.min(4.2, dist / (ms * 0.00082)));
      if (a.spec.hover) { cast.flyTo(id, p.x, p.y ?? 1.56, p.z, { speed: speed * 1.05 }); return; }
      const face = p.yaw !== undefined ? [p.x + Math.sin(p.yaw * Math.PI / 180), p.z + Math.cos(p.yaw * Math.PI / 180)] : null;
      const finish = () => cast.walkTo(id, p.x, p.z, { speed: Math.min(1.7, speed * 0.6), facePos: face, poseOnArrive: 'idle' });
      if (dist > 2.5) cast.walkTo(id, p.x - Math.sign(p.x - a.curX) * 0.7, LANES[lane % LANES.length], { speed, poseOnArrive: 'idle', ignoreCollisions: true, onArrive: finish });
      else finish();
    });
  }
  function runAll(list, ms) {
    const byZ = [...list].sort((u, v) => u[1].z - v[1].z);
    const dx = ([id, p]) => Math.abs((cast.actors[id]?.curX ?? 0) - p.x);
    [...list].sort((u, v) => dx(v) - dx(u)).forEach(([id, p], k) => runTo(id, p, byZ.findIndex((e) => e[0] === id), k * 150, ms - k * 150));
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
  let last = null, forced = false;
  script.scenes.forEach((sc, s) => sc.beats.forEach((b, i) => {
    actions[b.action] = () => {
      clearTimers();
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
    const g = st.goToScene, gb = st.goToBeat;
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
        later(it.doneDelayMs || 2400, () => { if (btn) btn.textContent = it.doneText || '✓'; });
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
    if (it.kind === 'erase-page') it.render = (ctx) => whenArrived(() => renderErasePage(ctx, it, { app, world, run, later }));
  }
  return { actions, run, later };
}

// Swipe-to-erase on the real 3D notebook: a see-through pad sits exactly over the page on screen, every stroke erases
// where the finger is and the 3D eraser follows it. The small pill does the same rubbing for kids who only tap.
function renderErasePage({ actionZone }, it, { app, world, run, later }) {
  const book = world.book;
  const cam = app.root.findByName('MainCamera').camera;
  const canvas = app.graphicsDevice.canvas;
  const shell = document.getElementById('app-shell') || document.body;
  let started = false, done = book.mode === 'dung';
  const start = () => { if (started) return; started = true; for (const c of it.onStart || []) run(c); };
  const pill = document.createElement('button');
  pill.type = 'button'; pill.className = 'action-pill'; pill.textContent = it.label;
  actionZone.appendChild(pill);
  const hint = document.createElement('div');
  hint.className = 'swipe-hint';
  hint.textContent = it.swipeHint;
  hint.style.cssText = 'position:absolute;z-index:30;pointer-events:none;font-weight:800;font-size:14px;color:#3a2a1e;background:rgba(255,248,232,0.94);border-radius:12px;padding:4px 10px;box-shadow:0 2px 6px rgba(0,0,0,.2);white-space:nowrap;transform:translateX(-50%);transition:opacity .3s;';
  const pad = document.createElement('div');
  pad.className = 'erase-pad';
  pad.style.cssText = 'position:absolute;z-index:25;touch-action:none;cursor:grab;border:2.5px dashed rgba(255,190,70,0.95);border-radius:14px;';
  shell.append(pad, hint);
  const clean = () => { pad.remove(); hint.remove(); clearInterval(watch); };
  const watch = setInterval(() => { if (!pill.isConnected) clean(); }, 150);
  const finish = () => {
    if (done) return;
    done = true;
    for (const c of it.onDone || []) run(c);
    clean();
    pill.disabled = true;
    pill.textContent = it.doneText;
  };
  const placePad = () => {
    if (!pad.isConnected) return;
    const r = book.screenRect(cam), cr = canvas.getBoundingClientRect(), sr = shell.getBoundingClientRect();
    const L = cr.left - sr.left + r.x0 - 8, T = cr.top - sr.top + r.y0 - 8, w = r.x1 - r.x0 + 16, h = r.y1 - r.y0 + 16;
    Object.assign(pad.style, { left: `${L}px`, top: `${T}px`, width: `${w}px`, height: `${h}px` });
    Object.assign(hint.style, { left: `${L + w / 2}px`, top: `${T + h + 3}px` });
    requestAnimationFrame(placePad);
  };
  requestAnimationFrame(placePad);
  let down = false;
  const rub = (e) => {
    if (!down || done) return;
    const cr = canvas.getBoundingClientRect();
    const hit = book.pick(cam, e.clientX - cr.left, e.clientY - cr.top);
    if (!hit) return;
    book.eraseAt(hit[0], hit[1], 34);
    if (book.erasedFraction() >= it.eraseThreshold) finish();
  };
  pad.addEventListener('pointerdown', (e) => { e.stopPropagation(); down = true; try { pad.setPointerCapture(e.pointerId); } catch (err) { /* synthetic */ } start(); hint.style.opacity = '0'; rub(e); });
  pad.addEventListener('pointermove', (e) => { e.stopPropagation(); rub(e); });
  const up = (e) => { e.stopPropagation(); down = false; };
  pad.addEventListener('pointerup', up);
  pad.addEventListener('pointercancel', up);
  pill.addEventListener('click', () => {
    if (done) return;
    start();
    pill.disabled = true;
    pill.textContent = it.runningText;
    pad.remove(); hint.remove();
    later(it.helpDelayMs ?? 1500, () => { book.autoErase(1800); later(2000, finish); });
  });
  if (done) { clean(); pill.disabled = true; pill.textContent = it.doneText; }
}
