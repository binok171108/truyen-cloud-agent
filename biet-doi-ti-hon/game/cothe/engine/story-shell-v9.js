// Story Kit v9 — Locked Seamless 1-World 3D WebGPU Shell (A Day Out aesthetic)
// Enforces: WebGPU-first + native WGSL fallback, parallel stage+cast loading,
// 1 static-baked sun (0 dynamic omni/fill lights), per-zone culling, zero-overlap Safari 844x340 UI.

import { loadStoryCast } from './cast-rig.js?b=9e127df2';
import { applyStorybookShader } from './storybook-shader.js?b=8a1757d7';
import { remapActorPalette } from './character-palette.js?b=8225fef3';
import { fixContainerForWebgpu } from './world-helpers-v9.js?b=d2330ba2';

export async function bootSeamlessStoryV9({ script, buildWorldStage, createActions }) {
  const appShell = document.getElementById('app-shell');
  const canvas = document.getElementById('pc-canvas');

  const urlParams = new URLSearchParams(window.location.search);
  const forceWebGL = urlParams.get('gpu') === 'webgl';
  const deviceTypes = forceWebGL
    ? [pc.DEVICETYPE_WEBGL2]
    : [pc.DEVICETYPE_WEBGPU, pc.DEVICETYPE_WEBGL2];

  const graphicsDevice = await pc.createGraphicsDevice(canvas, {
    deviceTypes,
    alpha: false,
    antialias: true,
    preserveDrawingBuffer: false,
    powerPreference: 'high-performance',
  });
  if (graphicsDevice?.isWebGPU && graphicsDevice.wgpu) {
    graphicsDevice.wgpu.addEventListener?.('uncapturederror', (e) => {
      console.error('WEBGPU_UNCAPTURED_ERROR', e?.error?.constructor?.name, e?.error?.message || e);
    });
    graphicsDevice.wgpu.lost?.then?.((info) => {
      console.error('WEBGPU_DEVICE_LOST', info?.reason, info?.message);
    });
  }

  const app = new pc.Application(canvas, { graphicsDevice });
  app.graphicsDevice.maxPixelRatio = Math.min(window.devicePixelRatio || 2, 2);
  app.setCanvasFillMode(pc.FILLMODE_FILL_WINDOW);
  app.setCanvasResolution(pc.RESOLUTION_AUTO);
  app.resizeCanvas();

  console.info('GPU_DEVICE_READY', {
    deviceType: app.graphicsDevice.deviceType,
    isWebGPU: Boolean(app.graphicsDevice.isWebGPU),
    maxPixelRatio: app.graphicsDevice.maxPixelRatio,
  });

  const theme = script.theme || {};
  app.scene.ambientLight = new pc.Color(0.06, 0.08, 0.12);
  app.scene.toneMapping = pc.TONEMAP_NEUTRAL;
  app.scene.exposure = theme.exposure ?? 0.94;

  // Single static-baked key sun (0 dynamic omni/fill lights, 0 per-frame shadow updates!)
  const sun = new pc.Entity('PrimarySun');
  sun.addComponent('light', {
    type: 'directional',
    color: new pc.Color().fromString(theme.sunColor || '#fff4dc'),
    intensity: theme.sunIntensity ?? 1.12,
    castShadows: true,
    shadowResolution: 1024,
    shadowDistance: 32,
    shadowBias: 0.12,
    normalOffsetBias: 0.035,
    shadowType: pc.SHADOW_PCF3,
    shadowUpdateMode: pc.SHADOWUPDATE_THISFRAME,
  });
  const sDir = theme.sunDir || [7.2, 6.2, -5.5];
  sun.setPosition(sDir[0], sDir[1], sDir[2]);
  sun.lookAt(0, 0, -0.5);
  app.root.addChild(sun);

  let pendingShadowBake = false;
  function bakeStaticShadowsOnce() {
    app.root.syncHierarchy();
    sun.light.shadowUpdateMode = pc.SHADOWUPDATE_THISFRAME;
  }

  const camera = new pc.Entity('MainCamera');
  const cc = theme.clearColor || [0.64, 0.84, 0.96];
  camera.addComponent('camera', {
    clearColor: new pc.Color(cc[0], cc[1], cc[2]),
    fov: 39, nearClip: 0.2, farClip: 130,
  });
  app.root.addChild(camera);

  // Parallel stage + cast loading (eliminates sequential waterfall!)
  const [world, cast] = await Promise.all([
    buildWorldStage(app, script, { fixContainerForWebgpu }),
    loadStoryCast(app, script.cast || []),
  ]);

  if (app.graphicsDevice.isWebGPU) {
    for (const actor of Object.values(cast.actors)) {
      if (actor.asset?.resource) fixContainerForWebgpu(app.graphicsDevice, actor.asset.resource);
    }
  }

  // Apply locked A Day Out per-part character colors (ZERO silvery veil!) + pure multiplicative cel shader
  if (world.palette?.SH) {
    const seenCharMats = new Set();
    const seenShadowMats = new Set();
    for (const [id, actor] of Object.entries(cast.actors)) {
      const target = actor.holder || actor.wrap;
      remapActorPalette(app, id, target);
      const rcs = target?.findComponents?.('render') || [];
      for (const rc of rcs) {
        rc.castShadows = false;
        rc.receiveShadows = false;
        for (const mi of rc.meshInstances) {
          const m = mi.material;
          if (!m) continue;
          if ((m.name || '').includes('Outline')) { mi.visible = false; continue; }
          if (seenCharMats.has(m)) continue;
          seenCharMats.add(m);
          m.emissive = new pc.Color(0, 0, 0);
          m.emissiveMap = null;
          m.gloss = 0.04;
          m.shininess = 4;
          m.specular = new pc.Color(0.02, 0.02, 0.02);
          applyStorybookShader(m, 'character', world.palette.SH, world.palette.LT);
        }
      }
      const shEnt = actor.shadow || actor.wrap?.findByName?.(`shadow_${id}`);
      const sm = shEnt?.render?.meshInstances?.[0]?.material;
      if (sm && !seenShadowMats.has(sm)) {
        seenShadowMats.add(sm);
        sm.emissive = new pc.Color().fromString('#368466');
        sm.opacity = 0.34;
        sm.update();
      }
    }
    console.info('CAST_SHADER_APPLIED', { actors: Object.keys(cast.actors).length, mats: seenCharMats.size });
  }

  cast.setHeightFn(world.heightFn || (() => 0));
  cast.setObstacles(world.obstacles || []);

  const camState = {
    baseYaw: 0, basePitch: 12, baseDist: 7.6,
    yawOffset: 0, pitchOffset: 0, distOffset: 0,
    yaw: 0, pitch: 12, dist: 7.6,
    target: new pc.Vec3(0, 0.9, -0.45),
    goalTarget: new pc.Vec3(0, 0.9, -0.45),
    fov: 39,
  };

  function applyCamera(instant = false) {
    const gy = camState.baseYaw + camState.yawOffset;
    const gp = Math.max(5.5, Math.min(22.0, camState.basePitch + camState.pitchOffset));
    const gd = Math.max(3.2, Math.min(11.0, camState.baseDist + camState.distOffset));
    if (instant) {
      camState.yaw = gy; camState.pitch = gp; camState.dist = gd;
      camState.target.copy(camState.goalTarget);
    }
    const vv = window.visualViewport;
    const vw = vv ? vv.width : window.innerWidth;
    const vh = vv ? vv.height : window.innerHeight;
    const aspect = vw / Math.max(1, vh);
    let effFov = camState.fov;
    let d = camState.dist;
    if (aspect < 1.35) {
      const tN = Math.min(1, (1.35 - aspect) / 0.90);
      effFov = camState.fov + tN * Math.min(11, Math.max(0, 52 - camState.fov));
      const needed = camState.dist * ((Math.tan(camState.fov * 0.5 * Math.PI / 180) * 1.18) / Math.max(0.08, Math.tan(effFov * 0.5 * Math.PI / 180) * Math.max(0.38, aspect)));
      d = Math.min(13.2, Math.max(camState.dist, needed));
    }
    const yr = (camState.yaw * Math.PI) / 180;
    const pr = (camState.pitch * Math.PI) / 180;
    camera.setPosition(
      camState.target.x + Math.sin(yr) * Math.cos(pr) * d,
      camState.target.y + Math.sin(pr) * d,
      camState.target.z + Math.cos(yr) * Math.cos(pr) * d
    );
    camera.lookAt(camState.target);
    camera.camera.fov = effFov;
  }

  function setCamCfg(cfg, instant = false) {
    if (!cfg) return;
    camState.baseYaw = cfg.yaw ?? 0;
    camState.basePitch = cfg.pitch ?? 12;
    camState.baseDist = cfg.dist ?? 7.6;
    camState.yawOffset = 0; camState.pitchOffset = 0; camState.distOffset = 0;
    camState.goalTarget.set(...(cfg.target || [0, 0.9, -0.45]));
    camState.fov = cfg.fov ?? 39;
    if (instant) applyCamera(true);
  }

  function syncViewportSize() {
    const vv = window.visualViewport;
    const vw = Math.max(1, Math.round(vv ? vv.width : window.innerWidth));
    const vh = Math.max(1, Math.round(vv ? vv.height : window.innerHeight));
    appShell.style.width = `${vw}px`;
    appShell.style.height = `${vh}px`;
    app.resizeCanvas(vw, vh);
    applyCamera(true);
  }
  syncViewportSize();
  window.addEventListener('resize', syncViewportSize);
  window.visualViewport?.addEventListener('resize', () => requestAnimationFrame(syncViewportSize));

  let dragging = false, lastX = 0, lastY = 0;
  canvas.addEventListener('pointerdown', (e) => { dragging = true; lastX = e.clientX; lastY = e.clientY; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointermove', (e) => {
    if (!dragging) return;
    camState.yawOffset = Math.max(-14, Math.min(14, camState.yawOffset - (e.clientX - lastX) * 0.12));
    camState.pitchOffset = Math.max(-5, Math.min(7, camState.pitchOffset + (e.clientY - lastY) * 0.08));
    lastX = e.clientX; lastY = e.clientY;
  });
  canvas.addEventListener('pointerup', () => { dragging = false; });
  canvas.addEventListener('pointercancel', () => { dragging = false; });

  const speakerBadge = document.getElementById('speaker-badge');
  const subtitleText = document.getElementById('subtitle-text');
  const beatCounter = document.getElementById('beat-counter');
  const actionZone = document.getElementById('action-zone');
  const quizOverlay = document.getElementById('quiz-overlay');
  const quizQ = document.getElementById('quiz-q');
  const quizChoices = document.getElementById('quiz-choices');
  const quizFeedback = document.getElementById('quiz-feedback');
  const btnPrev = document.getElementById('btn-prev');

  let sceneIdx = 0, beatIdx = 0, quizActive = false, quizIdx = 0;
  const actions = createActions ? createActions({ app, world, cast, script, nextBeat: () => nextBeat() }) : {};

  function openQuiz(questions) {
    quizActive = true;
    quizIdx = 0;
    quizOverlay.classList.remove('hidden');
    appShell.classList.add('hide-top-hud');
    function renderQ() {
      const q = questions[quizIdx];
      quizQ.textContent = `Câu ${quizIdx + 1}/${questions.length}: ${q.q}`;
      quizFeedback.textContent = '';
      quizChoices.innerHTML = '';
      q.options.forEach((opt, i) => {
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'quiz-opt';
        b.textContent = opt;
        b.addEventListener('click', () => {
          if (i === q.answer) {
            b.classList.add('correct');
            quizFeedback.textContent = q.praise || 'Đúng rồi! Giỏi quá!';
            setTimeout(() => {
              quizIdx++;
              if (quizIdx < questions.length) renderQ();
              else {
                quizOverlay.classList.add('hidden');
                quizActive = false;
                nextBeat();
              }
            }, 900);
          } else {
            b.classList.add('wrong');
            quizFeedback.textContent = q.hint || 'Thử lại nhé bé ơi!';
          }
        });
        quizChoices.appendChild(b);
      });
    }
    renderQ();
  }

  function renderBeatUI(sc, beat, bIdx) {
    speakerBadge.textContent = beat.speaker || 'Dẫn truyện';
    subtitleText.textContent = beat.text || '';
    beatCounter.textContent = `${sceneIdx + 1}/${script.scenes.length}·${bIdx + 1}/${sc.beats.length}`;
    actionZone.innerHTML = '';
    quizOverlay.classList.add('hidden');
    quizActive = false;
    appShell.classList.toggle('hide-top-hud', Boolean(beat.interactive));

    if (!beat.interactive) return;
    if (beat.interactive.type === 'quiz') {
      openQuiz(beat.interactive.questions || []);
    } else if (beat.interactive.type === 'action_btn') {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'action-pill';
      b.textContent = beat.interactive.label || 'Thực hiện';
      b.addEventListener('click', () => {
        b.disabled = true;
        actions[beat.interactive.action]?.();
      });
      actionZone.appendChild(b);
    } else if (beat.interactive.render) {
      beat.interactive.render({ actionZone, world, cast, nextBeat });
    }
  }

  function goToScene(idx, { instant = false, targetBeat = 0 } = {}) {
    if (idx < 0 || idx >= script.scenes.length) return;
    sceneIdx = idx;
    beatIdx = targetBeat;
    const sc = script.scenes[idx];
    setCamCfg(sc.camera, instant);
    world.updateZoneVisibility?.(camState.target.x, camState.goalTarget.x);
    if (instant) { pendingShadowBake = false; bakeStaticShadowsOnce(); }
    else pendingShadowBake = true;

    for (const [id, p] of Object.entries(sc.startActors || {})) {
      if (instant) cast.setActorImmediate(id, { x: p.x, y: p.y, z: p.z, yaw: p.yaw ?? 0, pose: 'idle' });
      else {
        const a = cast.actors[id];
        if (!a) continue;
        if (a.spec.hover) cast.flyTo(id, p.x, p.y ?? 1.56, p.z, { speed: 4.2 });
        else cast.walkTo(id, p.x, p.z, { speed: 4.0, poseOnArrive: 'idle' });
      }
    }
    const beat = sc.beats[beatIdx];
    renderBeatUI(sc, beat, beatIdx);
    if (beat.action && actions[beat.action]) actions[beat.action]();
  }

  function goToBeat(sIdx, bIdx, opts = {}) {
    if (sIdx !== sceneIdx) { goToScene(sIdx, { ...opts, targetBeat: bIdx }); return; }
    const sc = script.scenes[sceneIdx];
    beatIdx = Math.max(0, Math.min(sc.beats.length - 1, bIdx));
    const beat = sc.beats[beatIdx];
    renderBeatUI(sc, beat, beatIdx);
    if (beat.action && actions[beat.action]) actions[beat.action]();
  }

  function nextBeat() {
    const sc = script.scenes[sceneIdx];
    if (beatIdx < sc.beats.length - 1) goToBeat(sceneIdx, beatIdx + 1);
    else if (sceneIdx < script.scenes.length - 1) goToScene(sceneIdx + 1, { targetBeat: 0 });
  }
  function prevBeat() {
    if (beatIdx > 0) goToBeat(sceneIdx, beatIdx - 1);
    else if (sceneIdx > 0) goToScene(sceneIdx - 1, { targetBeat: script.scenes[sceneIdx - 1].beats.length - 1 });
  }

  btnPrev?.addEventListener('click', prevBeat);
  let tapX = 0, tapY = 0, tapT = 0, tapIgnore = false;
  appShell.addEventListener('pointerdown', (e) => {
    tapX = e.clientX; tapY = e.clientY; tapT = performance.now();
    tapIgnore = Boolean(e.target.closest('button, .action-zone, #quiz-overlay'));
  });
  appShell.addEventListener('pointerup', (e) => {
    if (tapIgnore || quizActive || e.target.closest('button, .action-zone, #quiz-overlay')) return;
    if (Math.hypot(e.clientX - tapX, e.clientY - tapY) < 12 && performance.now() - tapT < 500) {
      const isLast = sceneIdx === script.scenes.length - 1 && beatIdx === script.scenes[sceneIdx].beats.length - 1;
      if (isLast) goToScene(0, { targetBeat: 0 });
      else nextBeat();
    }
  });

  goToScene(0, { instant: true, targetBeat: 0 });
  bakeStaticShadowsOnce();
  app.start();

  const allLights = app.root.findComponents('light');
  console.info('LIGHTING_AUDIT', {
    totalLights: allLights.length,
    omniLights: allLights.filter((l) => l.type === 'omni').length,
    realtimeShadowLights: allLights.filter((l) => l.castShadows && l.shadowUpdateMode === pc.SHADOWUPDATE_REALTIME).length,
    staticShadowLights: allLights.filter((l) => l.castShadows && l.shadowUpdateMode !== pc.SHADOWUPDATE_REALTIME).length,
  });

  let elapsed = 0;
  app.on('update', (dt) => {
    const safeDt = Math.min(dt, 0.05);
    elapsed += safeDt;
    const lerpK = Math.min(1, safeDt * 3.8);
    camState.yaw += (camState.baseYaw + camState.yawOffset - camState.yaw) * Math.min(1, safeDt * 6.5);
    camState.pitch += (Math.max(5.5, Math.min(22, camState.basePitch + camState.pitchOffset)) - camState.pitch) * Math.min(1, safeDt * 6.5);
    camState.dist += (Math.max(3.2, Math.min(11.0, camState.baseDist + camState.distOffset)) - camState.dist) * lerpK;
    camState.target.lerp(camState.target, camState.goalTarget, lerpK);
    applyCamera(false);
    world.updateZoneVisibility?.(camState.target.x, camState.goalTarget.x);
    if (pendingShadowBake && camState.target.distance(camState.goalTarget) < 0.15) {
      pendingShadowBake = false;
      bakeStaticShadowsOnce();
    }
    world.update?.(elapsed, safeDt);
    cast.update(elapsed, safeDt);
  });

  document.getElementById('loader')?.classList.add('hide');

  window.__story = {
    script, cast, world, goToScene, goToBeat, nextBeat, prevBeat,
    getSceneIdx: () => sceneIdx,
    getBeatIdx: () => beatIdx,
    setCameraOffset: (yawOff = 0, pitchOff = 0) => {
      camState.yawOffset = Math.max(-14, Math.min(14, yawOff));
      camState.pitchOffset = Math.max(-5, Math.min(7, pitchOff));
      applyCamera(true);
      app.root.syncHierarchy();
    },
    auditOverlaps: () => cast.auditOverlaps(),
    getActorPositions: () =>
      Object.fromEntries(Object.values(cast.actors).map((a) => [a.spec.id, { x: Number(a.curX.toFixed(2)), y: Number(a.curY.toFixed(2)), z: Number(a.curZ.toFixed(2)), pose: a.pose }])),
  };
}
