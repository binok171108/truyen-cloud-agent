// Universal Story Cast Loader — Pipeline v5: 100% Sculpted .glb Characters Only (no cutout25d or JS primitives!)
import { computeSafePath, resolveCollisions, measureOverlaps } from './nav-avoid.js?b=45709536';
import { createCutoutProp } from './cutout-prop.js?b=599436f4';

const flatGround = () => 0;

export const CAST_SPECS = [
  {
    id: 'doozie',
    num: 1,
    name: 'Doozie',
    url: './models/cast/doozie.glb',
    x: -1.86,
    z: 0.68,
    yaw: 36,
    height: 0.86,
    color: '#ef7b24',
    line: 'Doozie: "Nắng sớm đẹp quá! Cùng chăm luống cà rốt nào!"',
    emote: '🌟',
  },
  {
    id: 'com',
    num: 2,
    name: 'Cốm',
    url: './models/cast/com.glb',
    x: -1.16,
    z: 0.64,
    yaw: 48,
    height: 0.82,
    color: '#2ca8ec',
    line: 'Cốm: "Mười hai củ cà rốt xanh mướt đang đón nắng sáng kìa!"',
    emote: '🌱',
  },
  {
    id: 'chuotchui',
    num: 3,
    name: 'Chuột Chũi',
    url: './models/cast/chuotchui.glb',
    x: 1.96,
    z: 0.78,
    yaw: -54,
    height: 0.78,
    color: '#dd3b4e',
    line: 'Chuột Chũi: "Khục khục! Bình đồng đã đầy nước tưới cây rồi đây!"',
    emote: '💧',
  },
  {
    id: 'sao',
    num: 4,
    name: 'Sao Ước (bay)',
    url: './models/cast/sao.glb',
    x: -0.22,
    yHover: 1.56,
    z: -1.25,
    yaw: 10,
    height: 0.34,
    hover: true,
    color: '#f2c72e',
    line: 'Sao Ước: "Lấp lánh! Cả khu vườn sau nhà Doozie sáng bừng luôn!"',
    emote: '✨',
  },
];

function createShadowDiscTexture(app) {
  const c = document.createElement('canvas');
  c.width = 128;
  c.height = 128;
  const ctx = c.getContext('2d');
  const g = ctx.createRadialGradient(64, 64, 6, 64, 64, 60);
  g.addColorStop(0, 'rgba(32, 56, 24, 0.45)');
  g.addColorStop(0.55, 'rgba(32, 56, 24, 0.22)');
  g.addColorStop(1, 'rgba(32, 56, 24, 0.0)');
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, 128, 128);
  const t = new pc.Texture(app.graphicsDevice, {
    width: 128,
    height: 128,
    format: pc.PIXELFORMAT_RGBA8,
    mipmaps: false,
    addressU: pc.ADDRESS_CLAMP_TO_EDGE,
    addressV: pc.ADDRESS_CLAMP_TO_EDGE,
  });
  t.setSource(c);
  return t;
}

function tuneGLBMaterials(rootEntity) {
  const renders = rootEntity.findComponents('render');
  for (const rc of renders) {
    rc.castShadows = true;
    rc.receiveShadows = true;
    for (const mi of rc.meshInstances) {
      mi.cull = false;
      const m = mi.material;
      if (!m) continue;
      const nm = m.name || '';
      if (nm.includes('Outline')) {
        m.useLighting = false;
        m.diffuse = new pc.Color(0, 0, 0);
        m.emissive = new pc.Color().fromString('#3d291e');
        m.update();
        continue;
      }
      m.useMetalness = false;
      m.metalness = 0;
      m.glossInvert = false;
      m.gloss = 0.08;
      m.shininess = 6;
      m.glossMap = null;
      m.metalnessMap = null;
      m.clearCoat = 0;
      m.specular = new pc.Color(0.08, 0.07, 0.05);
      if (m.diffuseMap) {
        m.diffuseMap.anisotropy = 8;
        m.emissiveMap = m.diffuseMap;
        m.emissive = new pc.Color(0.20, 0.19, 0.17);
      } else if (m.diffuse) {
        m.emissive = new pc.Color(m.diffuse.r * 0.20, m.diffuse.g * 0.19, m.diffuse.b * 0.17);
      }
      m.update();
    }
  }
}

export const VALID_POSES = [
  'idle', 'walk', 'cheer', 'wave', 'clap', 'gasp',
  'pointAt', 'reachTouch', 'bendPull', 'holdShow',
  'inspectGlasses', 'waterHigh', 'waterLow', 'blowWind',
];
const VALID_POSE_SET = new Set(VALID_POSES);

function bind9JointRig(wrap) {
  const bones = {};
  const names = ['root', 'spine', 'head', 'armA', 'armB', 'legA', 'legB', 'mouth', 'eyes'];
  for (const n of names) {
    const b = wrap.findByName(n);
    if (b) {
      const p = b.getLocalPosition();
      const r = b.getLocalEulerAngles();
      const q = b.getLocalRotation();
      const s = b.getLocalScale();
      bones[n] = {
        e: b,
        bp: [p.x, p.y, p.z],
        br: [r.x, r.y, r.z],
        bq: q.clone(),
        bs: [s.x, s.y, s.z],
      };
    }
  }
  return bones;
}

const _qDelta = new pc.Quat();
const _qOut = new pc.Quat();

function setBoneRot(b, dx, dy, dz) {
  if (!b) return;
  _qDelta.setFromEulerAngles(dx, dy, dz);
  _qOut.mul2(_qDelta, b.bq);
  b.e.setLocalRotation(_qOut);
}

function setLimbRot(b, dx, dy, dz) {
  if (!b) return;
  _qDelta.setFromEulerAngles(dx, dy, dz);
  _qOut.mul2(_qDelta, b.bq);
  b.e.setLocalRotation(_qOut);
}

function setBonePos(b, dx, dy, dz) {
  if (!b) return;
  b.e.setLocalPosition(b.bp[0] + dx, b.bp[1] + dy, b.bp[2] + dz);
}

function setBoneScale(b, sx, sy, sz) {
  if (!b) return;
  b.e.setLocalScale(b.bs[0] * sx, b.bs[1] * sy, b.bs[2] * sz);
}

function shortestAngleDelta(fromDeg, toDeg) {
  let d = ((toDeg - fromDeg + 540) % 360) - 180;
  return d;
}

export async function loadStoryCast(app, castSpecs = CAST_SPECS, { defaultHeightFn = flatGround } = {}) {
  const root = new pc.Entity('StoryCast');
  app.root.addChild(root);

  const shadowTex = createShadowDiscTexture(app);
  const shadowMat = new pc.StandardMaterial();
  shadowMat.useLighting = false;
  shadowMat.diffuse = new pc.Color(0, 0, 0);
  shadowMat.emissive = new pc.Color(0.14, 0.24, 0.11);
  shadowMat.opacityMap = shadowTex;
  shadowMat.opacityMapChannel = 'a';
  shadowMat.blendType = pc.BLEND_NORMAL;
  shadowMat.depthWrite = false;
  shadowMat.depthBias = -2;
  shadowMat.slopeDepthBias = -2;
  shadowMat.update();

  const loadedAssets = {};
  await Promise.all(
    castSpecs.map(
      (spec) =>
        new Promise((resolve) => {
          const isGlb = spec.type === 'glb' || (spec.type !== 'cutout25d' && String(spec.url || '').toLowerCase().endsWith('.glb'));
          if (!isGlb || !spec.url) return resolve();
          app.assets.loadFromUrl(spec.url, 'container', (err, asset) => {
            if (!err && asset) loadedAssets[spec.id] = asset;
            else console.warn('Could not load GLB:', spec.url, err);
            resolve();
          });
        })
    )
  );

  const actors = {};
  for (let i = 0; i < castSpecs.length; i++) {
    const spec = castSpecs[i];
    const startX = spec.x ?? 0;
    const startZ = spec.z ?? 0;
    const groundY = defaultHeightFn(startX, startZ);
    const y = spec.hover ? (spec.yHover ?? 1.55) : groundY;
    const actorH = spec.height || 0.84;

    const actorWrap = new pc.Entity(`actor_${spec.id}`);
    actorWrap.setLocalPosition(0, 0, 0);
    root.addChild(actorWrap);

    const sh = new pc.Entity(`shadow_${spec.id}`);
    sh.addComponent('render', { type: 'plane', material: shadowMat, castShadows: false, receiveShadows: false });
    const shScale = spec.hover ? 0.34 : 0.58;
    sh.setLocalPosition(0, spec.hover ? groundY - y + 0.02 : 0.015, 0);
    sh.setLocalScale(shScale, 1, shScale * 0.78);
    actorWrap.addChild(sh);

    const modelHolder = new pc.Entity(`holder_${spec.id}`);
    actorWrap.addChild(modelHolder);

    const asset = loadedAssets[spec.id];
    const isGlbLoaded = Boolean(asset && asset.resource);
    const isCutout = !isGlbLoaded && (spec.type === 'cutout25d' || (spec.url && !String(spec.url).toLowerCase().endsWith('.glb')));
    let bones = {};
    let sockets = {};
    let normScale = 1;
    let cutoutEnt = null;

    if (isCutout) {
      console.warn(`FORBIDDEN: cutout25d character "${spec.id}" is banned in Pipeline v5 — MUST use a sculpted .glb passing glb-mesh-qa.mjs!`);
      const cut = createCutoutProp(app, modelHolder, `cutout_${spec.id}`, spec.url, {
        width: spec.width ?? actorH * 0.84,
        height: spec.height ?? actorH,
        pivotY: 0,
        stripWhiteBg: spec.stripWhiteBg ?? true,
        stripEnclosedWhite: spec.stripEnclosedWhite ?? false,
      });
      cutoutEnt = cut.ent;
      cutoutEnt.__isActorCutout = true;
      const spine = new pc.Entity('cutoutSpine');
      spine.setLocalPosition(0, actorH * 0.48, 0);
      modelHolder.addChild(spine);
      const sockFront = new pc.Entity('handSocketFront');
      sockFront.setLocalPosition(0, 0.04, 0);
      spine.addChild(sockFront);
      sockets.FRONT = sockFront;
    } else if (isGlbLoaded) {
      const inst = asset.resource.instantiateRenderEntity();
      inst.__isGlbAsset = true;
      inst.__glbUrl = spec.url;
      actorWrap.__glbUrl = spec.url;
      modelHolder.addChild(inst);

      const aabb = new pc.BoundingBox();
      let first = true;
      inst.findComponents('render').forEach((rc) => {
        rc.meshInstances.forEach((mi) => {
          if (first) { aabb.copy(mi.aabb); first = false; }
          else aabb.add(mi.aabb);
        });
      });
      const h = Math.max(0.05, aabb.halfExtents.y * 2);
      normScale = actorH / h;
      inst.setLocalScale(normScale, normScale, normScale);
      inst.setLocalPosition(
        -aabb.center.x * normScale,
        -(aabb.center.y - aabb.halfExtents.y) * normScale,
        -aabb.center.z * normScale
      );
      tuneGLBMaterials(inst);
      bones = bind9JointRig(inst);

      if (bones.armA) {
        const sockL = new pc.Entity('handSocketL');
        sockL.setLocalPosition(0.015, -0.058, 0.052);
        bones.armA.e.addChild(sockL);
        sockets.L = sockL;
      }
      if (bones.armB) {
        const sockR = new pc.Entity('handSocketR');
        sockR.setLocalPosition(-0.015, -0.058, 0.052);
        bones.armB.e.addChild(sockR);
        sockets.R = sockR;
      }
      if (bones.spine) {
        const sockFront = new pc.Entity('handSocketFront');
        sockFront.setLocalPosition(0, 0.04, 0);
        bones.spine.e.addChild(sockFront);
        sockets.FRONT = sockFront;
      }
    }

    actorWrap.setLocalPosition(startX, y, startZ);
    modelHolder.setLocalEulerAngles(0, spec.yaw ?? 0, 0);

    const ringMat = new pc.StandardMaterial();
    ringMat.useLighting = false;
    ringMat.diffuse = new pc.Color(0, 0, 0);
    ringMat.emissive = new pc.Color().fromString(spec.color || '#ffffff');
    ringMat.opacity = 0.85;
    ringMat.blendType = pc.BLEND_NORMAL;
    ringMat.depthWrite = false;
    ringMat.update();

    const ring = new pc.Entity(`ring_${spec.id}`);
    ring.addComponent('render', { type: 'cylinder', material: ringMat, castShadows: false, receiveShadows: false });
    ring.setLocalPosition(0, spec.hover ? 0.0 : 0.025, 0);
    ring.setLocalScale(spec.hover ? 0.44 : 0.62, 0.015, spec.hover ? 0.44 : 0.62);
    ring.enabled = false;
    actorWrap.addChild(ring);

    actors[spec.id] = {
      spec,
      wrap: actorWrap,
      holder: modelHolder,
      shadow: sh,
      ring,
      bones,
      sockets,
      normScale,
      isCutout: Boolean(isCutout),
      glbUrl: isGlbLoaded ? spec.url : null,
      cutoutEnt,
      curX: startX,
      curY: y,
      curZ: startZ,
      curYaw: spec.yaw ?? 0,
      goalYaw: spec.yaw ?? 0,
      groundY,
      heightFn: defaultHeightFn,
      waypoints: [],
      walkSpeed: 1.45,
      onArrive: null,
      stuckTime: 0,
      lastDist: Infinity,
      pose: 'idle',
      speaking: false,
      lookTarget: null,
      heldProp: null,
      ignoreCollisions: false,
      visible: true,
      phase: i * 1.45,
      waveUntil: -1,
      jumpUntil: -1,
    };
  }

  let activeObstacles = [];
  function setObstacles(obs) {
    activeObstacles = obs || [];
  }

  function setHeightFn(fn) {
    const hFn = fn || defaultHeightFn;
    for (const a of Object.values(actors)) {
      a.heightFn = hFn;
    }
  }

  const invalidPoses = [];
  const telemetry = { walks: [], poses: [], grabs: [], faces: [] };

  function validatePose(actorId, pose) {
    if (!pose) return;
    if (!VALID_POSE_SET.has(pose)) {
      invalidPoses.push({ actorId, pose });
      console.error(`V6 INV-6 VIOLATION: Unknown pose "${pose}" on actor "${actorId}". Valid poses: ${VALID_POSES.join(', ')}`);
    }
  }

  function setActorImmediate(id, { x, y, z, yaw, pose = 'idle', lookAt = null, ignoreCollisions = false }) {
    const a = actors[id];
    if (!a) return;
    validatePose(id, pose);
    a.waypoints = [];
    a.onArrive = null;
    a.keepFacing = false;
    if (x !== undefined) a.curX = x;
    if (z !== undefined) a.curZ = z;
    a.groundY = a.heightFn(a.curX, a.curZ);
    a.curY = y !== undefined ? y : (a.spec.hover ? a.spec.yHover : a.groundY);
    if (yaw !== undefined) {
      a.curYaw = yaw;
      a.goalYaw = yaw;
    }
    a.pose = pose;
    a.lookTarget = lookAt;
    a.ignoreCollisions = ignoreCollisions;
    a.wrap.setLocalPosition(a.curX, a.curY, a.curZ);
    a.holder.setLocalEulerAngles(0, a.curYaw, 0);
  }

  function walkTo(id, targetX, targetZ, { obstacles = activeObstacles, facePos = null, speed = 1.45, poseOnArrive = 'idle', ignoreCollisions = false, keepFacing = false, onArrive = null } = {}) {
    const a = actors[id];
    if (!a) return;
    validatePose(id, poseOnArrive);
    telemetry.walks.push({
      actorId: id,
      from: [Number(a.curX.toFixed(3)), Number(a.curZ.toFixed(3))],
      to: [Number(targetX.toFixed(3)), Number(targetZ.toFixed(3))],
      dist: Number(Math.hypot(targetX - a.curX, targetZ - a.curZ).toFixed(3)),
      facePos: facePos ? [...facePos] : null,
      poseOnArrive,
    });
    a.ignoreCollisions = ignoreCollisions;
    a.keepFacing = Boolean(keepFacing || (poseOnArrive === 'gasp' && facePos));
    if (a.spec.hover) {
      a.waypoints = [[targetX, targetZ, a.spec.yHover]];
      a.walkSpeed = speed;
      a.poseOnArrive = poseOnArrive;
      a.faceOnArrive = facePos;
      a.onArrive = onArrive;
      return;
    }
    const pts = ignoreCollisions
      ? [[targetX, targetZ]]
      : computeSafePath([a.curX, a.curZ], [targetX, targetZ], obstacles);
    a.waypoints = pts;
    a.walkSpeed = speed;
    a.poseOnArrive = poseOnArrive;
    a.faceOnArrive = facePos;
    a.onArrive = onArrive;
    a.stuckTime = 0;
    a.lastDist = Infinity;
  }

  function flyTo(id, x, y, z, { speed = 2.0, facePos = null, poseOnArrive = 'idle', onArrive = null } = {}) {
    const a = actors[id];
    if (!a) return;
    validatePose(id, poseOnArrive);
    telemetry.walks.push({
      actorId: id,
      from: [Number(a.curX.toFixed(3)), Number(a.curZ.toFixed(3))],
      to: [Number(x.toFixed(3)), Number(z.toFixed(3))],
      dist: Number(Math.hypot(x - a.curX, z - a.curZ).toFixed(3)),
      facePos: facePos ? [...facePos] : null,
      poseOnArrive,
    });
    a.waypoints = [[x, z, y]];
    a.walkSpeed = speed;
    a.poseOnArrive = poseOnArrive;
    a.faceOnArrive = facePos;
    a.onArrive = onArrive;
  }

  function faceAt(id, targetXZ) {
    const a = actors[id];
    if (!a || !Array.isArray(targetXZ)) return;
    a.goalYaw = Math.atan2(targetXZ[0] - a.curX, targetXZ[1] - a.curZ) * (180 / Math.PI);
    telemetry.faces.push({
      actorId: id,
      target: [Number(targetXZ[0].toFixed(3)), Number(targetXZ[1].toFixed(3))],
      from: [Number(a.curX.toFixed(3)), Number(a.curZ.toFixed(3))],
    });
  }

  function setPose(id, pose, { facePos = null, speaking = false } = {}) {
    const a = actors[id];
    if (!a) return;
    validatePose(id, pose);
    telemetry.poses.push({
      actorId: id,
      pose,
      facePos: facePos ? [...facePos] : null,
      x: Number(a.curX.toFixed(3)),
      z: Number(a.curZ.toFixed(3)),
    });
    a.pose = pose;
    if (a.waypoints && a.waypoints.length > 0) a.poseOnArrive = pose;
    a.speaking = speaking;
    if (facePos) {
      a.goalYaw = Math.atan2(facePos[0] - a.curX, facePos[1] - a.curZ) * (180 / Math.PI);
      if (a.waypoints && a.waypoints.length > 0) a.faceOnArrive = facePos;
    }
  }

  function setSpeaking(speakerId) {
    for (const a of Object.values(actors)) {
      a.speaking = a.spec.id === speakerId;
    }
  }

  // Attach any 3D prop entity to a character's hand/front socket (synced smoothly every frame)
  function holdProp(id, propEnt, socketKey = 'R', localOffset = [0, 0, 0], localEuler = [0, 0, 0], worldScale = [1, 1, 1]) {
    const a = actors[id];
    if (!a || !propEnt) return;
    const sock = a.sockets[socketKey] || a.sockets.R || a.holder;
    // Reparent onto actorWrap or sync via world matrix so parent scaling never distorts prop!
    propEnt.reparent(root);
    telemetry.grabs.push({ actorId: id, propName: propEnt.name });
    a.heldProp = {
      ent: propEnt,
      socket: sock,
      offset: new pc.Vec3(...localOffset),
      euler: localEuler,
      worldScale,
    };
  }

  function releaseProp(id) {
    const a = actors[id];
    if (!a) return;
    a.heldProp = null;
  }

  function triggerActorReact(id) {
    const a = actors[id];
    if (!a) return null;
    a.waveUntil = performance.now() * 0.001 + 2.2;
    a.jumpUntil = performance.now() * 0.001 + 0.75;
    return a.spec;
  }

  function setActorVisible(id, visible) {
    const a = actors[id];
    if (!a) return;
    const v = Boolean(visible);
    a.visible = v;
    a.wrap.enabled = v;
  }

  function setDiagramRings(visible) {
    for (const a of Object.values(actors)) {
      a.ring.enabled = visible;
    }
  }

  function auditOverlaps(obstacles = activeObstacles) {
    return measureOverlaps(Object.values(actors), obstacles);
  }

  const sockPos = new pc.Vec3();
  const sockRot = new pc.Quat();
  const offVec = new pc.Vec3();
  const offQuat = new pc.Quat();

  function update(elapsed, dt = 0.016) {
    const safeDt = Math.min(dt, 0.05);
    const nowSec = performance.now() * 0.001;
    const list = Object.values(actors);

    // 1. Advance walking / flying waypoints
    for (const a of list) {
      let isMoving = false;
      if (a.waypoints && a.waypoints.length > 0) {
        const wp = a.waypoints[0];
        const tx = wp[0];
        const tz = wp[1];
        const ty = wp[2];
        const dx = tx - a.curX;
        const dz = tz - a.curZ;
        const dy = ty !== undefined ? ty - a.curY : 0;
        const dist = a.spec.hover ? Math.hypot(dx, dy, dz) : Math.hypot(dx, dz);
        if (Math.abs(dist - a.lastDist) < 0.002) {
          a.stuckTime += safeDt;
        } else {
          a.stuckTime = 0;
        }
        a.lastDist = dist;

        if (dist < 0.06 || a.stuckTime > 1.2) {
          if (dist < 0.06) {
            a.curX = tx;
            a.curZ = tz;
            if (ty !== undefined) a.curY = ty;
          }
          a.stuckTime = 0;
          a.lastDist = Infinity;
          a.waypoints.shift();
          if (a.waypoints.length === 0) {
            a.pose = a.poseOnArrive || 'idle';
            a.keepFacing = false;
            if (a.faceOnArrive) {
              a.goalYaw = Math.atan2(a.faceOnArrive[0] - a.curX, a.faceOnArrive[1] - a.curZ) * (180 / Math.PI);
            }
            const cb = a.onArrive;
            a.onArrive = null;
            if (cb) cb(a);
          }
        } else {
          isMoving = true;
          const step = Math.min(dist, a.walkSpeed * safeDt);
          a.curX += (dx / dist) * step;
          a.curZ += (dz / dist) * step;
          if (ty !== undefined) a.curY += (dy / dist) * step;
          if (a.keepFacing && a.faceOnArrive) {
            a.goalYaw = Math.atan2(a.faceOnArrive[0] - a.curX, a.faceOnArrive[1] - a.curZ) * (180 / Math.PI);
          } else if (Math.hypot(dx, dz) > 0.02) {
            a.goalYaw = Math.atan2(dx, dz) * (180 / Math.PI);
          }
        }
      }
      a._isMoving = isMoving;
    }

    // 2. Enforce strict anti-clipping collision resolution every frame!
    resolveCollisions(list, activeObstacles);

    // 3. Update world positions, smooth facing yaw & 9-joint skeletal animation
    for (const a of list) {
      a.groundY = a.heightFn(a.curX, a.curZ);
      if (!a.spec.hover) {
        a.curY = a.groundY;
      }

      const yawDiff = shortestAngleDelta(a.curYaw, a.goalYaw);
      a.curYaw += yawDiff * Math.min(1, safeDt * 10);

      const b = a.bones;
      const t = elapsed + a.phase;

      // Sao Uoc floating / flying animation
      if (a.spec.hover) {
        const hoverOff = Math.sin(t * 2.5) * 0.055;
        const spinAdd = a.pose === 'blowWind' ? elapsed * 540 : Math.sin(t * 1.3) * 14;
        a.wrap.setLocalPosition(a.curX, a.curY + hoverOff, a.curZ);
        a.holder.setLocalEulerAngles(0, a.curYaw + spinAdd, Math.sin(t * 2.1) * 6);
        a.shadow.setLocalPosition(0, a.groundY - (a.curY + hoverOff) + 0.02, 0);
        if (nowSec < a.waveUntil) {
          a.holder.setLocalEulerAngles(0, a.curYaw + (a.waveUntil - nowSec) * 360, 0);
        }
        continue;
      }

      // Ground actors jumping or walking bounce
      let jumpY = 0;
      if (nowSec < a.jumpUntil) {
        jumpY = Math.max(0, Math.sin(((a.jumpUntil - nowSec) / 0.75) * Math.PI)) * 0.14;
      } else if (a.pose === 'cheer') {
        jumpY = Math.abs(Math.sin(elapsed * 5.2 + a.phase)) * 0.10;
      } else if (a._isMoving) {
        jumpY = Math.abs(Math.sin(elapsed * 9.5 + a.phase)) * 0.028;
      }

      a.wrap.setLocalPosition(a.curX, a.curY + jumpY, a.curZ);
      a.shadow.setLocalPosition(0, 0.015 - jumpY, 0);

      if (a.isCutout && a.cutoutEnt) {
        // Keep 2.5D character cutouts facing the camera (never paper-thin at 90 deg!)
        const clampedYaw = Math.max(-24, Math.min(24, a.curYaw * 0.22));
        a.holder.setLocalEulerAngles(0, clampedYaw, 0);
        const flipX = a.curYaw < -15 ? -1 : 1;
        const tiltZ = a._isMoving
          ? Math.sin(elapsed * 9.5 + a.phase) * 5.5
          : a.pose === 'waterHigh' || a.pose === 'waterLow'
            ? -7
            : a.pose === 'bendPull'
              ? -10
              : 0;
        const pulse = a.speaking ? 1.0 + Math.abs(Math.sin(elapsed * 10.0)) * 0.045 : 1.0 + Math.sin(t * 2.2) * 0.012;
        a.cutoutEnt.setLocalEulerAngles(0, 0, tiltZ);
        a.cutoutEnt.setLocalScale((1.0 / Math.sqrt(pulse)) * flipX, pulse, 1);
      } else {
        a.holder.setLocalEulerAngles(0, a.curYaw, 0);
        // Blink & mouth talking
        const blink = (elapsed + a.phase) % 4.1;
        const eyeScale = blink > 3.96 ? 0.12 : 1.0;
        setBoneScale(b.eyes, 1, eyeScale, 1);

        if (a.speaking) {
          const talkOpen = 1.0 + Math.abs(Math.sin(elapsed * 13.5)) * 0.9;
          setBoneScale(b.mouth, 1.08, talkOpen, 1.05);
        } else {
          setBoneScale(b.mouth, 1, 1, 1);
        }

        const breathe = Math.sin(t * 2.2);
        setBonePos(b.spine, 0, 0, 0);

        if (a._isMoving) {
          // Expressive walking gait
          const stride = Math.sin(elapsed * 9.5 + a.phase);
          setLimbRot(b.legA, stride * 32, 0, 0);
          setLimbRot(b.legB, -stride * 32, 0, 0);
          if (a.heldProp) {
            setLimbRot(b.armA, -46, -14, 10, true);
            setLimbRot(b.armB, -46, 14, -10, true);
          } else {
            setLimbRot(b.armA, -stride * 26, 0, 6, true);
            setLimbRot(b.armB, stride * 26, 0, -6, true);
          }
          setBoneRot(b.spine, 6, stride * 4, 0);
          setBoneRot(b.head, -3, -stride * 3, 0);
        } else if (nowSec < a.waveUntil || a.pose === 'cheer') {
          const w = Math.sin(elapsed * 10.5 + a.phase) * 24;
          setLimbRot(b.legA, 0, 0, 0);
          setLimbRot(b.legB, 0, 0, 0);
          setBoneRot(b.spine, -4, 0, 0);
          setBoneRot(b.head, -6 + Math.sin(elapsed * 6) * 4, 0, 0);
          setLimbRot(b.armA, -110 + w, 0, 22, true);
          setLimbRot(b.armB, -110 - w, 0, -22, true);
        } else if (a.pose === 'wave') {
          const w = Math.sin(elapsed * 9.5 + a.phase) * 16;
          setLimbRot(b.legA, 0, 0, 0);
          setLimbRot(b.legB, 0, 0, 0);
          setBoneRot(b.spine, 0, 0, 0);
          setBoneRot(b.head, 0, 0, Math.sin(elapsed * 4.0) * 5);
          setLimbRot(b.armA, breathe * 2, 0, 8, true);
          // Swing right arm cleanly outward & slightly forward below chibi head so waving hand is 100% visible!
          setLimbRot(b.armB, -28, 0, -88 + w, true);
        } else if (a.pose === 'reachTouch') {
          setLimbRot(b.legA, 6, 0, 0);
          setLimbRot(b.legB, -6, 0, 0);
          setBoneRot(b.spine, 14, -6, 0);
          setBoneRot(b.head, 8, 4, 0);
          setLimbRot(b.armA, -22, -6, 8, true);
          setLimbRot(b.armB, -82 + Math.sin(elapsed * 7.5) * 14, 10 + Math.cos(elapsed * 7.5) * 10, -8, true);
        } else if (a.pose === 'waterHigh') {
          const pourBob = Math.sin(elapsed * 5.0) * 5;
          setLimbRot(b.legA, -6, 0, 0);
          setLimbRot(b.legB, 6, 0, 0);
          setBoneRot(b.spine, -4, 0, 0);
          setBoneRot(b.head, -10, 0, 0);
          setLimbRot(b.armA, -68 + pourBob, -18, 14, true);
          setLimbRot(b.armB, -68 + pourBob, 18, -14, true);
        } else if (a.pose === 'waterLow') {
          const pourBob = Math.sin(elapsed * 3.8) * 4;
          setLimbRot(b.legA, 8, 0, 0);
          setLimbRot(b.legB, -8, 0, 0);
          setBoneRot(b.spine, 20, 0, 0);
          setBoneRot(b.head, -8, 0, 0);
          setLimbRot(b.armA, -50 + pourBob, -16, 12, true);
          setLimbRot(b.armB, -52 + pourBob, 16, -12, true);
        } else if (a.pose === 'bendPull') {
          setLimbRot(b.legA, 14, 0, 0);
          setLimbRot(b.legB, -14, 0, 0);
          setBoneRot(b.spine, 34, 0, 0);
          setBoneRot(b.head, -18, 0, 0);
          setLimbRot(b.armA, -68, -22, 10, true);
          setLimbRot(b.armB, -68, 22, -10, true);
        } else if (a.pose === 'holdShow') {
          setLimbRot(b.legA, 0, 0, 0);
          setLimbRot(b.legB, 0, 0, 0);
          setBoneRot(b.spine, -2, 0, 0);
          setBoneRot(b.head, 4, Math.sin(t * 1.4) * 5, 0);
          setLimbRot(b.armA, -62, -14, 12, true);
          setLimbRot(b.armB, -62, 14, -12, true);
        } else if (a.pose === 'inspectGlasses') {
          setLimbRot(b.legA, 0, 0, 0);
          setLimbRot(b.legB, 0, 0, 0);
          setBoneRot(b.spine, 18, 0, 0);
          setBoneRot(b.head, 12, Math.sin(elapsed * 2.5) * 10, 0);
          setLimbRot(b.armA, -84, -24, 10, true);
          setLimbRot(b.armB, 14, 0, -10, true);
        } else if (a.pose === 'pointAt') {
          setLimbRot(b.legA, 0, 0, 0);
          setLimbRot(b.legB, 0, 0, 0);
          setBoneRot(b.spine, 6, -8, 0);
          setBoneRot(b.head, 4, 4, 0);
          setLimbRot(b.armA, breathe * 2, 0, 6, true);
          setLimbRot(b.armB, -76 + Math.sin(elapsed * 4) * 5, 10, -8, true);
        } else if (a.pose === 'gasp') {
          setLimbRot(b.legA, 0, 0, 0);
          setLimbRot(b.legB, 0, 0, 0);
          setBoneRot(b.spine, -10, 0, 0);
          setBoneRot(b.head, -8, 0, 0);
          setLimbRot(b.armA, -88, 12, 34, true);
          setLimbRot(b.armB, -88, -12, -34, true);
        } else if (a.pose === 'clap') {
          const cl = Math.abs(Math.sin(elapsed * 9.0)) * 22;
          setLimbRot(b.legA, 0, 0, 0);
          setLimbRot(b.legB, 0, 0, 0);
          setBoneRot(b.spine, 0, 0, 0);
          setBoneRot(b.head, Math.sin(elapsed * 4) * 5, 0, 0);
          setLimbRot(b.armA, -62, -28 + cl, 14, true);
          setLimbRot(b.armB, -62, 28 - cl, -14, true);
        } else {
          setLimbRot(b.legA, 0, 0, 0);
          setLimbRot(b.legB, 0, 0, 0);
          const nod = a.speaking ? Math.sin(elapsed * 5.2) * 5.5 : 0;
          setBoneRot(b.spine, breathe * 1.8, Math.sin(t * 0.9) * 2.2, 0);
          setBoneRot(b.head, nod + Math.sin(t * 1.4) * 2.5, Math.sin(t * 0.8) * 4.5, Math.cos(t * 1.1) * 1.6);
          const talkArm = a.speaking ? Math.sin(elapsed * 5.5) * 14 - 22 : breathe * 2.2;
          setLimbRot(b.armA, talkArm, 0, 6, true);
          setLimbRot(b.armB, -breathe * 2.2, 0, -6, true);
        }
      }

      // Sync any held prop directly to the character's socket in world space!
      if (a.heldProp && a.heldProp.ent) {
        const hp = a.heldProp;
        sockPos.copy(hp.socket.getPosition());
        sockRot.copy(hp.socket.getRotation());
        sockRot.transformVector(hp.offset, offVec);
        sockPos.add(offVec);
        offQuat.setFromEulerAngles(hp.euler[0], hp.euler[1], hp.euler[2]);
        sockRot.mul(offQuat);
        hp.ent.setPosition(sockPos);
        hp.ent.setRotation(sockRot);
        hp.ent.setLocalScale(...hp.worldScale);
      }
    }
  }

  return {
    root,
    actors,
    setObstacles,
    setHeightFn,
    setActorImmediate,
    setActorVisible,
    walkTo,
    flyTo,
    setPose,
    faceAt,
    setSpeaking,
    holdProp,
    releaseProp,
    triggerActorReact,
    setDiagramRings,
    auditOverlaps,
    getInvalidPoses: () => [...invalidPoses],
    getTelemetry: () => telemetry,
    resetTelemetry: () => {
      telemetry.walks.length = 0;
      telemetry.poses.length = 0;
      telemetry.grabs.length = 0;
      telemetry.faces.length = 0;
    },
    VALID_POSES,
    update,
  };
}
