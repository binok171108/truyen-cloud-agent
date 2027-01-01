// Pipeline v4 Default-Deny 2D Cutout Helper (Cloud-CPU Safe — zero Blender/GPU required)
// ALLOWED ONLY for non-moving peripheral foliage (role: 'static-foliage') or flat prints physically
// mounted onto a real 3D easel/board (role: 'mounted-print'). Untagged cutouts (role: null) FAIL QA!
// Loads PNG (native alpha) or JPG (auto flood-fill strips near-white border background cleanly).
import { buildMesh } from './mesh-builder.js?b=1d6a76b9';

function createDoubleSidedQuad(device, w, h, pivotY = 0) {
  const hw = w * 0.5;
  const y0 = -pivotY * h;
  const y1 = y0 + h;
  return buildMesh(device, {
    positions: [
      -hw, y0, 0,  hw, y0, 0,  hw, y1, 0,  -hw, y1, 0,
       hw, y0, 0, -hw, y0, 0, -hw, y1, 0,   hw, y1, 0,
    ],
    normals: [
      0, 0, 1,  0, 0, 1,  0, 0, 1,  0, 0, 1,
      0, 0, -1, 0, 0, -1, 0, 0, -1, 0, 0, -1,
    ],
    uvs: [
      0, 1, 1, 1, 1, 0, 0, 0,
      1, 1, 0, 1, 0, 0, 1, 0,
    ],
    indices: [0, 1, 2, 0, 2, 3, 4, 5, 6, 4, 6, 7],
  });
}

function stripOuterWhiteBg(img, threshold = 236, stripEnclosedWhite = false, maxDim = 768, fadeEdgeX = 0) {
  const scale = Math.min(1, maxDim / Math.max(img.naturalWidth || img.width, img.naturalHeight || img.height));
  const w = Math.max(4, Math.round((img.naturalWidth || img.width) * scale));
  const h = Math.max(4, Math.round((img.naturalHeight || img.height) * scale));

  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  const ctx = c.getContext('2d');
  ctx.drawImage(img, 0, 0, w, h);

  const imgData = ctx.getImageData(0, 0, w, h);
  const data = imgData.data;

  function applyEdgeFadeX() {
    if (fadeEdgeX <= 0) return;
    const fadePx = Math.max(2, Math.round(w * fadeEdgeX));
    for (let y = 0; y < h; y++) {
      for (let x = 0; x < fadePx; x++) {
        const t = x / fadePx;
        const s = t * t * (3 - 2 * t);
        const pL = (y * w + x) * 4 + 3;
        const pR = (y * w + (w - 1 - x)) * 4 + 3;
        data[pL] = Math.round(data[pL] * s);
        data[pR] = Math.round(data[pR] * s);
      }
    }
  }

  // If the image already has real transparent corners, preserve original alpha!
  const cornerAlpha = Math.min(
    data[3],
    data[((w - 1) * 4) + 3],
    data[((h - 1) * w) * 4 + 3],
    data[(((h - 1) * w + (w - 1)) * 4) + 3]
  );
  if (cornerAlpha < 220) {
    if (fadeEdgeX > 0) {
      applyEdgeFadeX();
      ctx.putImageData(imgData, 0, 0);
    }
    return c;
  }

  // BFS flood-fill from outer border so interior white eyes/shirts stay opaque!
  const visited = new Uint8Array(w * h);
  const queue = new Int32Array(w * h);
  let head = 0, tail = 0;

  function isBg(idx) {
    const p = idx * 4;
    const r = data[p], g = data[p + 1], b = data[p + 2];
    const minC = Math.min(r, g, b);
    const maxC = Math.max(r, g, b);
    return minC >= threshold && (maxC - minC) <= 22;
  }

  function pushIfBg(x, y) {
    const idx = y * w + x;
    if (visited[idx] || !isBg(idx)) return;
    visited[idx] = 1;
    queue[tail++] = idx;
  }

  for (let x = 0; x < w; x++) {
    pushIfBg(x, 0);
    pushIfBg(x, h - 1);
  }
  for (let y = 0; y < h; y++) {
    pushIfBg(0, y);
    pushIfBg(w - 1, y);
  }

  while (head < tail) {
    const idx = queue[head++];
    data[idx * 4 + 3] = 0;
    const x = idx % w;
    const y = (idx - x) / w;
    if (x > 0) pushIfBg(x - 1, y);
    if (x < w - 1) pushIfBg(x + 1, y);
    if (y > 0) pushIfBg(x, y - 1);
    if (y < h - 1) pushIfBg(x, y + 1);
  }

  if (stripEnclosedWhite) {
    const holeThresh = Math.max(threshold, 244);
    for (let i = 0; i < w * h; i++) {
      if (visited[i]) continue;
      const p = i * 4;
      const r = data[p], g = data[p + 1], b = data[p + 2];
      const minC = Math.min(r, g, b);
      const maxC = Math.max(r, g, b);
      if (minC >= holeThresh && (maxC - minC) <= 14) {
        data[p + 3] = 0;
        visited[i] = 1;
      }
    }
  }

  // Soft 1px edge feather to avoid white halo
  for (let y = 1; y < h - 1; y++) {
    for (let x = 1; x < w - 1; x++) {
      const idx = y * w + x;
      if (visited[idx]) continue;
      if (visited[idx - 1] || visited[idx + 1] || visited[idx - w] || visited[idx + w]) {
        const p = idx * 4;
        const lum = (data[p] + data[p + 1] + data[p + 2]) / 3;
        if (lum > threshold - 26) {
          data[p + 3] = Math.round(data[p + 3] * 0.45);
        }
      }
    }
  }

  applyEdgeFadeX();
  ctx.putImageData(imgData, 0, 0);
  return c;
}

const deviceTexCache = new WeakMap();

export function loadCutoutTexture(app, imgUrl, { stripWhiteBg = true, whiteThreshold = 236, stripEnclosedWhite = false, maxDim = 768, fadeEdgeX = 0 } = {}) {
  let map = deviceTexCache.get(app.graphicsDevice);
  if (!map) {
    map = new Map();
    deviceTexCache.set(app.graphicsDevice, map);
  }
  const cacheKey = `${imgUrl}|${stripWhiteBg}|${whiteThreshold}|${stripEnclosedWhite}|${maxDim}|${fadeEdgeX}`;
  if (map.has(cacheKey)) return map.get(cacheKey);

  const tex = new pc.Texture(app.graphicsDevice, {
    width: 4,
    height: 4,
    format: pc.PIXELFORMAT_RGBA8,
    mipmaps: false,
    flipY: false,
    minFilter: pc.FILTER_LINEAR,
    magFilter: pc.FILTER_LINEAR,
    addressU: pc.ADDRESS_CLAMP_TO_EDGE,
    addressV: pc.ADDRESS_CLAMP_TO_EDGE,
  });
  map.set(cacheKey, tex);

  const img = new Image();
  img.crossOrigin = 'anonymous';
  img.onload = () => {
    let canvasSrc;
    if (stripWhiteBg) {
      canvasSrc = stripOuterWhiteBg(img, whiteThreshold, stripEnclosedWhite, maxDim, fadeEdgeX);
    } else {
      const nw = img.naturalWidth || img.width;
      const nh = img.naturalHeight || img.height;
      const sc = Math.min(1, maxDim / Math.max(nw, nh));
      const w = Math.max(4, Math.round(nw * sc));
      const h = Math.max(4, Math.round(nh * sc));
      const c = document.createElement('canvas');
      c.width = w;
      c.height = h;
      const ctx = c.getContext('2d');
      ctx.drawImage(img, 0, 0, w, h);
      if (fadeEdgeX > 0) {
        const imgData = ctx.getImageData(0, 0, w, h);
        const data = imgData.data;
        const fadePx = Math.max(2, Math.round(w * fadeEdgeX));
        for (let y = 0; y < h; y++) {
          for (let x = 0; x < fadePx; x++) {
            const t = x / fadePx;
            const s = t * t * (3 - 2 * t);
            const pL = (y * w + x) * 4 + 3;
            const pR = (y * w + (w - 1 - x)) * 4 + 3;
            data[pL] = Math.round(data[pL] * s);
            data[pR] = Math.round(data[pR] * s);
          }
        }
        ctx.putImageData(imgData, 0, 0);
      }
      canvasSrc = c;
    }
    tex.__sourceCanvas = canvasSrc;
    tex.__loaded = true;
    tex.__url = imgUrl;
    tex.resize(canvasSrc.width, canvasSrc.height);
    tex.setSource(canvasSrc);
  };
  img.onerror = () => {
    console.warn('Could not load cutout image:', imgUrl);
  };
  img.src = imgUrl;
  return tex;
}

export function createCutoutProp(
  app,
  parent,
  name,
  imgUrl,
  { width = 0.55, height = 0.55, pivotY = 0, stripWhiteBg = true, whiteThreshold = 236, stripEnclosedWhite = false, tint = '#ffffff', hoverAllowed = false, diagramScale = false, role = null } = {}
) {
  const tex = loadCutoutTexture(app, imgUrl, { stripWhiteBg, whiteThreshold, stripEnclosedWhite });
  const mat = new pc.StandardMaterial();
  mat.useLighting = false;
  mat.diffuse = new pc.Color(0, 0, 0);
  mat.emissive = new pc.Color().fromString(tint);
  mat.emissiveMap = tex;
  mat.opacityMap = tex;
  mat.opacityMapChannel = 'a';
  mat.blendType = pc.BLEND_NORMAL;
  mat.alphaTest = 0.14;
  mat.cull = pc.CULLFACE_NONE;
  mat.depthWrite = true;
  mat.update();

  const ent = new pc.Entity(name);
  const mesh = createDoubleSidedQuad(app.graphicsDevice, width, height, pivotY);
  ent.addComponent('render', {
    meshInstances: [new pc.MeshInstance(mesh, mat)],
    castShadows: false,
    receiveShadows: false,
  });
  ent.__isCutout = true;
  ent.__cutoutRole = role;
  ent.__cutoutMeta = { name, imgUrl, width, height, pivotY, role };
  if (hoverAllowed) ent.__hoverAllowed = true;
  if (diagramScale) ent.__diagramScale = true;
  if (parent) parent.addChild(ent);
  return { ent, mat, tex };
}
