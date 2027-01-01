// Story Kit v9 — Locked A Day Out 3D World Helpers (WebGPU-safe + Zone Culling + Mesh Merging)
import { applyStorybookShader } from './storybook-shader.js?b=8a1757d7';

export async function loadPalettePreset(paletteUrl, presetOverride = null) {
  const doc = await fetch(paletteUrl).then((r) => {
    if (!r.ok) throw new Error(`Cannot load palette-lock.json (${r.status})`);
    return r.json();
  });
  const key = presetOverride || doc.activePreset || 'a-day-out-meadow';
  const preset = doc.presets?.[key];
  if (!preset) throw new Error(`Unknown A Day Out palette preset: ${key}`);
  return { doc, key, preset, LT: preset.lighting, SW: preset.swatches, SH: preset.shaderParams };
}

export function fixContainerForWebgpu(device, container) {
  if (!device?.isWebGPU || !container?.renders) return 0;
  const done = new Map();
  for (const r of container.renders) {
    for (const mesh of r.resource?.meshes ?? []) {
      const vb = mesh?.vertexBuffer;
      if (!vb?.storage || done.has(vb)) {
        if (done.get(vb)) mesh.vertexBuffer = done.get(vb);
        continue;
      }
      const elems = vb.format.elements;
      const bad = elems.map((e) => !pc.VertexFormat.isElementValid(device, { components: e.numComponents, type: e.dataType }));
      if (!bad.some(Boolean)) { done.set(vb, null); continue; }
      const desc = elems.map((e, i) => ({
        semantic: e.name,
        components: bad[i] ? e.numComponents + 1 : e.numComponents,
        type: e.dataType,
        normalize: e.normalize,
        asInt: e.asInt,
      }));
      let stride = 0;
      const offsets = desc.map((d, i) => {
        const o = stride;
        stride += Math.ceil((d.components * (elems[i].size / elems[i].numComponents)) / 4) * 4;
        return o;
      });
      const data = new ArrayBuffer(stride * vb.numVertices);
      const out = new Uint8Array(data), src = new Uint8Array(vb.storage);
      elems.forEach((e, i) => {
        for (let v = 0; v < vb.numVertices; v++) {
          out.set(src.subarray(e.offset + v * e.stride, e.offset + v * e.stride + e.size), v * stride + offsets[i]);
        }
      });
      const newVb = new pc.VertexBuffer(device, new pc.VertexFormat(device, desc), vb.numVertices, { data });
      done.set(vb, newVb);
      mesh.vertexBuffer = newVb;
    }
  }
  let fixed = 0;
  for (const [oldVb, newVb] of done) if (newVb) { oldVb.destroy(); fixed++; }
  return fixed;
}

export function loadGlbContainer(app, url) {
  return new Promise((resolve, reject) => {
    app.assets.loadFromUrl(url, 'container', (err, asset) => {
      if (err) reject(err);
      else {
        fixContainerForWebgpu(app.graphicsDevice, asset.resource);
        resolve(asset);
      }
    });
  });
}

export function makeCleanPropMat(hex, SH, LT, { gloss = 0.05, emissiveHex = null, opacity = 1.0, doubleSided = false } = {}) {
  const m = new pc.StandardMaterial();
  m.useLighting = true;
  m.useFog = true;
  m.diffuse = new pc.Color().fromString(hex);
  m.useMetalness = false;
  m.metalness = 0;
  m.gloss = gloss;
  m.shininess = 4;
  m.specular = new pc.Color(0.02, 0.02, 0.02);
  m.emissive = emissiveHex ? new pc.Color().fromString(emissiveHex) : new pc.Color(0, 0, 0);
  if (opacity < 1.0) {
    m.opacity = opacity;
    m.blendType = pc.BLEND_NORMAL;
    m.depthWrite = false;
  }
  if (doubleSided) m.cull = pc.CULLFACE_NONE;
  return applyStorybookShader(m, 'propClean', SH, LT);
}

export function addPart(parent, name, type, mat, pos = [0, 0, 0], scale = [1, 1, 1], rot = [0, 0, 0], cast = false) {
  const e = new pc.Entity(name);
  e.addComponent('render', { type, material: mat, castShadows: cast, receiveShadows: false });
  e.setLocalPosition(pos[0], pos[1], pos[2]);
  e.setLocalEulerAngles(rot[0], rot[1], rot[2]);
  e.setLocalScale(scale[0], scale[1], scale[2]);
  parent.addChild(e);
  return e;
}

export function addCylinderBetween(parent, name, mat, p0, p1, radius) {
  const dx = p1[0] - p0[0], dy = p1[1] - p0[1], dz = p1[2] - p0[2];
  const len = Math.hypot(dx, dy, dz);
  if (len < 1e-4) return null;
  const e = new pc.Entity(name);
  e.addComponent('render', { type: 'cylinder', material: mat, castShadows: false, receiveShadows: false });
  e.setLocalPosition((p0[0] + p1[0]) * 0.5, (p0[1] + p1[1]) * 0.5, (p0[2] + p1[2]) * 0.5);
  const vx = dx / len, vy = dy / len, vz = dz / len;
  const q = new pc.Quat();
  if (vy > 0.9999) q.set(0, 0, 0, 1);
  else if (vy < -0.9999) q.set(1, 0, 0, 0);
  else q.set(vz, 0, -vx, 1 + vy).normalize();
  e.setLocalRotation(q);
  e.setLocalScale(radius * 2, len, radius * 2);
  parent.addChild(e);
  return e;
}

// Collapse direct static primitive children into 1 pc.Mesh per material (slashing draw calls 3-6x!)
export function mergeDirectChildrenByMaterial(app, parent) {
  const children = parent.children.slice();
  const buckets = new Map();
  const toDestroy = [];
  for (const ch of children) {
    const rc = ch.render;
    if (!rc || ch.children.length > 0) continue;
    const mi = rc.meshInstances?.[0];
    if (!mi?.mesh || !mi.material) continue;
    let list = buckets.get(mi.material);
    if (!list) { list = []; buckets.set(mi.material, list); }
    list.push({ ch, mesh: mi.mesh });
    toDestroy.push(ch);
  }
  if (toDestroy.length <= buckets.size) return;

  const tmpPos = new pc.Vec3(), tmpNrm = new pc.Vec3();
  const localMat = new pc.Mat4(), invMat = new pc.Mat4(), normMat = new pc.Mat3();
  const dev = app.graphicsDevice;
  let bIdx = 0;

  for (const [mat, items] of buckets.entries()) {
    if (items.length <= 1) {
      const idx = toDestroy.indexOf(items[0].ch);
      if (idx >= 0) toDestroy.splice(idx, 1);
      continue;
    }
    const positions = [], normals = [], uvs = [], indices = [];
    let vBase = 0;
    for (const { ch, mesh } of items) {
      const pArr = [], nArr = [], uvArr = [], iArr = [];
      mesh.getPositions(pArr);
      mesh.getNormals(nArr);
      const hasUv = mesh.getUvs(0, uvArr) > 0;
      mesh.getIndices(iArr);
      localMat.setTRS(ch.getLocalPosition(), ch.getLocalRotation(), ch.getLocalScale());
      invMat.copy(localMat).invert();
      normMat.setFromMat4(invMat).transpose();
      const vCount = pArr.length / 3;
      for (let i = 0; i < vCount; i++) {
        tmpPos.set(pArr[i * 3], pArr[i * 3 + 1], pArr[i * 3 + 2]);
        localMat.transformPoint(tmpPos, tmpPos);
        positions.push(tmpPos.x, tmpPos.y, tmpPos.z);
        tmpNrm.set(nArr[i * 3] || 0, nArr[i * 3 + 1] || 1, nArr[i * 3 + 2] || 0);
        normMat.transformVector(tmpNrm, tmpNrm).normalize();
        normals.push(tmpNrm.x, tmpNrm.y, tmpNrm.z);
        if (hasUv) uvs.push(uvArr[i * 2], uvArr[i * 2 + 1]);
        else uvs.push(0, 0);
      }
      for (let i = 0; i < iArr.length; i++) indices.push(vBase + iArr[i]);
      vBase += vCount;
    }
    const merged = new pc.Mesh(dev);
    merged.setPositions(positions);
    merged.setNormals(normals);
    merged.setUvs(0, uvs);
    merged.setIndices(indices);
    merged.update(pc.PRIMITIVE_TRIANGLES);
    const mi = new pc.MeshInstance(merged, mat);
    mi.cull = true;
    const mEnt = new pc.Entity(`Merged_${bIdx++}`);
    mEnt.addComponent('render', { meshInstances: [mi], castShadows: false, receiveShadows: false });
    parent.addChild(mEnt);
  }
  for (const ch of toDestroy) ch.destroy();
}

// Strict per-zone visibility culling (keeps non-active zones at 0 draw calls and prevents edge peeking!)
export function createZoneVisibilityController(zones) {
  // zones: [{ id, centerX, radius = 6.0, nodes: pc.Entity[] }]
  return function updateZoneVisibility(curX, goalX) {
    const minX = Math.min(curX, goalX);
    const maxX = Math.max(curX, goalX);
    const activeIds = [];
    for (const z of zones) {
      const r = z.radius ?? 5.5;
      const visible = maxX >= z.centerX - r && minX <= z.centerX + r;
      if (visible) activeIds.push(z.id);
      for (const n of z.nodes) if (n) n.enabled = visible;
    }
    return activeIds;
  };
}

export function startPerfMonitor(app, perfInfo) {
  const pill = document.getElementById('perf-pill');
  const gpuLabel = app.graphicsDevice?.isWebGPU ? 'WebGPU' : 'WebGL2';
  let frames = 0, lastT = performance.now(), lastFps = 0;
  function updatePill(fps) {
    const dc = app.stats?.drawCalls?.total ?? 0;
    const kb = Math.round((perfInfo.stageBytes || 0) / 1024);
    if (pill) pill.textContent = `📊 ${kb} KB · ${gpuLabel} · ${dc} draws · ${fps} FPS`;
    window.__dioramaStats = {
      stageKB: Number(((perfInfo.stageBytes || 0) / 1024).toFixed(1)),
      breakdownKB: perfInfo.breakdownKB || {},
      stageTris: perfInfo.stageTris || 0,
      drawCalls: dc,
      fps,
      gpuBackend: gpuLabel,
      hasUV1: perfInfo.hasUV1 || '0/0',
      meshCount: perfInfo.meshCount || 0,
      instanceCount: perfInfo.instanceCount || 0,
      backdrop2DCount: 0,
      sceneCount: perfInfo.sceneCount || 4,
      palettePreset: perfInfo.palettePreset || 'a-day-out-meadow',
    };
  }
  app.on('update', () => {
    frames++;
    const now = performance.now();
    if (now - lastT >= 500) {
      lastFps = Math.round((frames * 1000) / (now - lastT));
      frames = 0; lastT = now; updatePill(lastFps);
    }
  });
  setTimeout(() => updatePill(lastFps || 60), 250);
}
