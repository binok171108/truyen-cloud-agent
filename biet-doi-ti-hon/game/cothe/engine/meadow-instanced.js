// Zero-KB Lush A Day Out GPU-Instanced Meadow (v10)
// 18,000 crossed-V 2-blade arching grass tufts (= 36,000 blades in 1 draw call!) with billowing height waves
// + 2,450 stemmed 3D wildflowers across 5 botanical species (Pink Cosmos, Tall Lavender Spikes,
//   Milk-White Daisies, Sunny Buttercups, Sky Forget-Me-Nots) swaying in synchronized wind (5 draw calls!)
// Total = 6 GPU-instanced draw calls, 0 KB GLB, 0 dynamic lights!

import { applyStorybookShader } from './storybook-shader.js?b=8a1757d7';

function mulberry32(seed) {
  let a = seed >>> 0;
  return () => {
    a |= 0; a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function hexToLin(hex) {
  const h = hex.replace('#', '');
  const toLin = (c) => {
    const s = parseInt(c, 16) / 255.0;
    return s <= 0.04045 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4);
  };
  return [toLin(h.slice(0, 2)), toLin(h.slice(2, 4)), toLin(h.slice(4, 6))];
}

function buildTerrainHeightSampler(worldEnt) {
  const rc = worldEnt.findComponents('render').find((r) => (r.entity.name || '').includes('Terrain_World'));
  const mesh = rc?.meshInstances?.[0]?.mesh;
  const pts = [];
  if (mesh) {
    const raw = [];
    mesh.getPositions(raw);
    const wm = rc.entity.getWorldTransform();
    const tmp = new pc.Vec3();
    for (let i = 0; i < raw.length; i += 3) {
      tmp.set(raw[i], raw[i + 1], raw[i + 2]);
      wm.transformPoint(tmp, tmp);
      pts.push(tmp.x, tmp.y, tmp.z);
    }
  }
  const GX = 56, GZ = 40;
  const minX = -26, maxX = 26, minZ = -24, maxZ = 4.5;
  const grid = new Float32Array(GX * GZ);
  for (let iz = 0; iz < GZ; iz++) {
    const z = minZ + (iz / (GZ - 1)) * (maxZ - minZ);
    for (let ix = 0; ix < GX; ix++) {
      const x = minX + (ix / (GX - 1)) * (maxX - minX);
      let wSum = 0, ySum = 0;
      for (let k = 0; k < pts.length; k += 3) {
        const dx = pts[k] - x, dz = pts[k + 2] - z;
        const d2 = dx * dx + dz * dz + 0.35;
        if (d2 < 36.0) {
          const w = 1.0 / (d2 * d2);
          wSum += w;
          ySum += pts[k + 1] * w;
        }
      }
      grid[iz * GX + ix] = wSum > 0 ? ySum / wSum : 0.0;
    }
  }
  return (x, z) => {
    const u = Math.max(0, Math.min(GX - 1.001, ((x - minX) / (maxX - minX)) * (GX - 1)));
    const v = Math.max(0, Math.min(GZ - 1.001, ((z - minZ) / (maxZ - minZ)) * (GZ - 1)));
    const x0 = Math.floor(u), z0 = Math.floor(v);
    const fx = u - x0, fz = v - z0;
    const h00 = grid[z0 * GX + x0];
    const h10 = grid[z0 * GX + x0 + 1];
    const h01 = grid[(z0 + 1) * GX + x0];
    const h11 = grid[(z0 + 1) * GX + x0 + 1];
    return (h00 * (1 - fx) + h10 * fx) * (1 - fz) + (h01 * (1 - fx) + h11 * fx) * fz;
  };
}

function boxSignedDist(x, z, x0, x1, z0, z1) {
  const cx = (x0 + x1) * 0.5, cz = (z0 + z1) * 0.5;
  const hx = (x1 - x0) * 0.5, hz = (z1 - z0) * 0.5;
  const dx = Math.max(0, Math.abs(x - cx) - hx);
  const dz = Math.max(0, Math.abs(z - cz) - hz);
  return Math.hypot(dx, dz);
}

// Smooth height taper (0 inside forbidden footprints -> smooth ramp 0..1 across 0.76m margin!)
function computeGrassHeightFactor(x, z) {
  let d = 99;
  d = Math.min(d, boxSignedDist(x, z, -0.96, 1.52, -0.94, 0.36));   // carrot bed
  d = Math.min(d, boxSignedDist(x, z, -2.06, -0.76, -1.42, -0.44)); // scallion box
  d = Math.min(d, boxSignedDist(x, z, -4.05, 0.05, -7.02, -3.45));  // cottage
  d = Math.min(d, boxSignedDist(x, z, 7.82, 10.98, -1.25, 0.16));   // Zone 2 cutaway
  d = Math.min(d, boxSignedDist(x, z, -10.42, -7.58, -1.30, 0.18)); // Zone 3 sorting table
  // Main stepping-stone path corridor
  if (x >= -12.0 && x <= 12.0) {
    const pathCenterZ = 0.58 - Math.sin(x * 0.25) * 0.08;
    d = Math.min(d, Math.max(0, Math.abs(z - pathCenterZ) - 0.56));
  }
  // Cottage door branch path
  if (z >= -3.65 && z <= 0.45) {
    const t = Math.max(0, Math.min(1, (-z - 0.22) / 3.33));
    const doorX = -1.35 - t * 0.55;
    d = Math.min(d, Math.max(0, Math.abs(x - doorX) - 0.44));
  }
  // Character feet circles
  const actors = [
    [-1.78, 0.48, 0.40], [-1.14, 0.56, 0.40], [1.88, 0.52, 0.44],
    [8.65, 0.52, 0.42], [9.95, 0.52, 0.42], [-9.0, 0.52, 0.44],
  ];
  for (const [ax, az, ar] of actors) {
    d = Math.min(d, Math.max(0, Math.hypot(x - ax, z - az) - ar));
  }
  if (d <= 0.02) return 0.0;
  const t = Math.min(1.0, d / 0.76);
  return t * t * (3.0 - 2.0 * t);
}

// Organic billowing meadow clump height wave (0.65..1.35)
function meadowWaveHeight(x, z) {
  const w1 = Math.sin(x * 0.42 + z * 0.31) * 0.5 + 0.5;
  const w2 = Math.cos(x * 0.85 - z * 0.62 + 1.2) * 0.5 + 0.5;
  return 0.68 + 0.44 * w1 + 0.22 * w2;
}

// Graceful 2-blade arching grass tuft (36,000 blades from 18,000 instances in ONE draw call!)
function makeGrassTuftMesh(app) {
  const positions = [];
  const normals = [];
  const uvs = [];
  const indices = [];

  function addBlade(ox, oz, yawDeg, wBase, h, bend) {
    const base = positions.length / 3;
    const rad = (yawDeg * Math.PI) / 180;
    const ca = Math.cos(rad), sa = Math.sin(rad);
    // 3 curved segments: root -> lower -> upper -> pointed arching tip
    const segs = [
      { y: -0.012, z: 0.0,         w: wBase * 0.50, v: 0.00 },
      { y: h * 0.36, z: bend * 0.16, w: wBase * 0.42, v: 0.36 },
      { y: h * 0.72, z: bend * 0.52, w: wBase * 0.24, v: 0.72 },
    ];
    for (const s of segs) {
      const lx0 = -s.w, lz0 = s.z;
      const lx1 =  s.w, lz1 = s.z;
      positions.push(ox + lx0 * ca - lz0 * sa, s.y, oz + lx0 * sa + lz0 * ca);
      normals.push(0, 1, 0);
      uvs.push(0.15, s.v);
      positions.push(ox + lx1 * ca - lz1 * sa, s.y, oz + lx1 * sa + lz1 * ca);
      normals.push(0, 1, 0);
      uvs.push(0.85, s.v);
    }
    // Arching pointed tip
    positions.push(ox - bend * sa, h, oz + bend * ca);
    normals.push(0, 1, 0);
    uvs.push(0.5, 1.0);

    indices.push(
      base + 0, base + 1, base + 3,  base + 0, base + 3, base + 2,
      base + 2, base + 3, base + 5,  base + 2, base + 5, base + 4,
      base + 4, base + 5, base + 6
    );
  }

  addBlade(-0.012,  0.004,  18, 0.048, 0.31, 0.098);
  addBlade( 0.015, -0.008, -26, 0.042, 0.24, 0.078);

  return pc.createMesh(app.graphicsDevice, positions, { normals, uvs, indices });
}

function makeGrassGradientTex(app) {
  // Rich A Day Out 4-stop meadow blade gradient: deep emerald root -> vibrant spring mid -> golden-lime tip!
  const c = document.createElement('canvas');
  c.width = 4; c.height = 64;
  const ctx = c.getContext('2d');
  const g = ctx.createLinearGradient(0, 0, 0, 64);
  g.addColorStop(0.00, '#c8e862'); // sunlit golden-lime tip (UV v=1)
  g.addColorStop(0.32, '#96cc4e'); // fresh spring green
  g.addColorStop(0.68, '#6bb046'); // lush meadow mid
  g.addColorStop(1.00, '#468d46'); // anchored emerald root (UV v=0)
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, 4, 64);
  const t = new pc.Texture(app.graphicsDevice, {
    width: 4, height: 64, format: pc.PIXELFORMAT_RGBA8, mipmaps: false,
    addressU: pc.ADDRESS_CLAMP_TO_EDGE, addressV: pc.ADDRESS_CLAMP_TO_EDGE, flipY: true,
  });
  t.setSource(c);
  return t;
}

function createVertexColoredMesh(app, positions, normals, uvs, colorsLinearRGBA, indices) {
  const mesh = new pc.Mesh(app.graphicsDevice);
  mesh.setPositions(new Float32Array(positions));
  mesh.setNormals(new Float32Array(normals));
  mesh.setUvs(0, new Float32Array(uvs));
  mesh.setColors(new Float32Array(colorsLinearRGBA));
  mesh.setIndices(indices.length > 65535 ? new Uint32Array(indices) : new Uint16Array(indices));
  mesh.update();
  return mesh;
}

// Stemmed 3D multi-petal wildflower (green stem + 2 basal leaves + tilted cupped blossom!)
function makeStemmedBloomMesh(app, {
  stemH = 0.24,
  bloomR = 0.060,
  petals = 6,
  cupH = 0.014,
  tiltDeg = 18,
  petalOuterHex = '#f884b4',
  petalInnerHex = '#e66498',
  centerHex = '#ffe268',
}) {
  const pos = [], nrm = [], uvs = [], col = [], idx = [];
  const pushV = (x, y, z, nx, ny, nz, u, v, rgb) => {
    const id = pos.length / 3;
    pos.push(x, y, z);
    nrm.push(nx, ny, nz);
    uvs.push(u, v);
    col.push(rgb[0], rgb[1], rgb[2], 1.0);
    return id;
  };

  const cStemBot = hexToLin('#4a9244');
  const cStemTop = hexToLin('#72ba52');
  const cLeafTip = hexToLin('#88cc58');
  const cPetOut = hexToLin(petalOuterHex);
  const cPetIn = hexToLin(petalInnerHex);
  const cCenter = hexToLin(centerHex);

  // 1. Crossed slender stem (2 vertical ribbons)
  const sw = 0.008;
  for (let plane = 0; plane < 2; plane++) {
    const a = plane * Math.PI * 0.5;
    const dx = Math.cos(a) * sw, dz = Math.sin(a) * sw;
    const v0 = pushV(-dx, -0.01, -dz, 0, 1, 0, 0, 0.0, cStemBot);
    const v1 = pushV( dx, -0.01,  dz, 0, 1, 0, 1, 0.0, cStemBot);
    const v2 = pushV(-dx * 0.7, stemH * 0.52, -dz * 0.7 + 0.010, 0, 1, 0, 0, 0.50, cStemTop);
    const v3 = pushV( dx * 0.7, stemH * 0.52,  dz * 0.7 + 0.010, 0, 1, 0, 1, 0.50, cStemTop);
    const v4 = pushV(-dx * 0.5, stemH, -dz * 0.5 + 0.018, 0, 1, 0, 0, 0.94, cStemTop);
    const v5 = pushV( dx * 0.5, stemH,  dz * 0.5 + 0.018, 0, 1, 0, 1, 0.94, cStemTop);
    idx.push(v0, v1, v3, v0, v3, v2, v2, v3, v5, v2, v5, v4);
  }

  // 2. Two cute basal leaves near bottom third of stem
  for (let side of [-1, 1]) {
    const y0 = stemH * 0.24;
    const v0 = pushV(0, y0, 0.005, 0, 1, 0, 0.5, 0.24, cStemBot);
    const v1 = pushV(side * 0.022, y0 + 0.030, 0.014, 0, 1, 0, 0.2, 0.34, cStemTop);
    const v2 = pushV(side * 0.022, y0 + 0.030, -0.004, 0, 1, 0, 0.8, 0.34, cStemTop);
    const v3 = pushV(side * 0.056, y0 + 0.058, 0.008, 0, 1, 0, 0.5, 0.45, cLeafTip);
    idx.push(v0, v1, v3, v0, v3, v2);
  }

  // 3. Tilted cupped multi-petal blossom at top of stem (visible from low storybook camera!)
  const tilt = (tiltDeg * Math.PI) / 180;
  const ct = Math.cos(tilt), st = Math.sin(tilt);
  const bx = 0.0, by = stemH, bz = 0.018;
  const xform = (lx, ly, lz) => [bx + lx, by + ly * ct - lz * st, bz + ly * st + lz * ct];

  // Center raised golden cushion
  const cTop = xform(0, cupH * 0.95, 0);
  const cTopIdx = pushV(cTop[0], cTop[1], cTop[2], 0, ct, st, 0.5, 1.0, cCenter);
  const cR = bloomR * 0.30;
  const cRing = [];
  for (let i = 0; i < petals; i++) {
    const a = (i / petals) * Math.PI * 2;
    const p = xform(Math.cos(a) * cR, cupH * 0.28, Math.sin(a) * cR);
    cRing.push(pushV(p[0], p[1], p[2], Math.cos(a) * 0.15, ct, st, 0.5, 0.96, cCenter));
  }
  for (let i = 0; i < petals; i++) {
    idx.push(cTopIdx, cRing[(i + 1) % petals], cRing[i]);
  }

  // Rounded spoon petals fanning outward & gently cupped upward
  const halfAng = (Math.PI / petals) * 0.84;
  for (let i = 0; i < petals; i++) {
    const a = (i / petals) * Math.PI * 2;
    const pBase = xform(Math.cos(a) * cR * 0.82, 0.0, Math.sin(a) * cR * 0.82);
    const pMidL = xform(Math.cos(a - halfAng) * bloomR * 0.68, cupH * 0.65, Math.sin(a - halfAng) * bloomR * 0.68);
    const pMidR = xform(Math.cos(a + halfAng) * bloomR * 0.68, cupH * 0.65, Math.sin(a + halfAng) * bloomR * 0.68);
    const pTip  = xform(Math.cos(a) * bloomR, cupH * 1.10, Math.sin(a) * bloomR);
    const vb = pushV(pBase[0], pBase[1], pBase[2], 0, ct, st, 0.5, 0.95, cPetIn);
    const vl = pushV(pMidL[0], pMidL[1], pMidL[2], 0, ct, st, 0.2, 0.98, cPetOut);
    const vr = pushV(pMidR[0], pMidR[1], pMidR[2], 0, ct, st, 0.8, 0.98, cPetOut);
    const vt = pushV(pTip[0],  pTip[1],  pTip[2],  0, ct, st, 0.5, 1.00, cPetOut);
    idx.push(vb, vr, vt, vb, vt, vl);
  }

  return createVertexColoredMesh(app, pos, nrm, uvs, col, idx);
}

// Tall vertical A Day Out Lavender / Salvia flower spike (4 stacked violet-lavender floret tiers!)
function makeLavenderSpikeMesh(app, {
  stemH = 0.38,
  baseHex = '#8668d8',
  midHex = '#a88cf8',
  tipHex = '#d0bcff',
}) {
  const pos = [], nrm = [], uvs = [], col = [], idx = [];
  const pushV = (x, y, z, nx, ny, nz, u, v, rgb) => {
    const id = pos.length / 3;
    pos.push(x, y, z);
    nrm.push(nx, ny, nz);
    uvs.push(u, v);
    col.push(rgb[0], rgb[1], rgb[2], 1.0);
    return id;
  };

  const cStemBot = hexToLin('#488f46');
  const cStemTop = hexToLin('#6cb450');
  const cBase = hexToLin(baseHex);
  const cMid = hexToLin(midHex);
  const cTip = hexToLin(tipHex);

  // Slender stem + 2 grassy basal leaves
  const sw = 0.008;
  for (let plane = 0; plane < 2; plane++) {
    const a = plane * Math.PI * 0.5;
    const dx = Math.cos(a) * sw, dz = Math.sin(a) * sw;
    const v0 = pushV(-dx, -0.01, -dz, 0, 1, 0, 0, 0.0, cStemBot);
    const v1 = pushV( dx, -0.01,  dz, 0, 1, 0, 1, 0.0, cStemBot);
    const v2 = pushV(-dx * 0.7, stemH * 0.62, -dz * 0.7, 0, 1, 0, 0, 0.62, cStemTop);
    const v3 = pushV( dx * 0.7, stemH * 0.62,  dz * 0.7, 0, 1, 0, 1, 0.62, cStemTop);
    idx.push(v0, v1, v3, v0, v3, v2);
  }
  for (const side of [-1, 1]) {
    const v0 = pushV(0, 0.02, 0, 0, 1, 0, 0.5, 0.05, cStemBot);
    const v1 = pushV(side * 0.028, 0.09, 0.010, 0, 1, 0, 0.2, 0.24, cStemTop);
    const v2 = pushV(side * 0.028, 0.09, -0.010, 0, 1, 0, 0.8, 0.24, cStemTop);
    const v3 = pushV(side * 0.058, 0.16, 0, 0, 1, 0, 0.5, 0.42, cStemTop);
    idx.push(v0, v1, v3, v0, v3, v2);
  }

  // 4 stacked plush diamond-octahedron floret whorls climbing up the spike!
  const tiers = [
    { y: stemH * 0.48, r: 0.036, h: 0.064, c: cBase, rot: 0.0,  v: 0.52 },
    { y: stemH * 0.63, r: 0.034, h: 0.062, c: cBase, rot: 0.78, v: 0.68 },
    { y: stemH * 0.78, r: 0.029, h: 0.058, c: cMid,  rot: 0.35, v: 0.84 },
    { y: stemH * 0.91, r: 0.022, h: 0.052, c: cTip,  rot: 1.10, v: 1.00 },
  ];
  for (const tr of tiers) {
    const bot = pushV(0, tr.y - tr.h * 0.45, 0, 0, 0.4, 0, 0.5, Math.max(0.4, tr.v - 0.08), tr.c);
    const top = pushV(0, tr.y + tr.h * 0.58, 0, 0, 1.0, 0, 0.5, tr.v, tr.c);
    const ring = [];
    for (let k = 0; k < 5; k++) {
      const a = tr.rot + (k / 5) * Math.PI * 2;
      const nx = Math.cos(a) * 0.55, nz = Math.sin(a) * 0.55;
      ring.push(pushV(Math.cos(a) * tr.r, tr.y, Math.sin(a) * tr.r, nx, 0.82, nz, 0.5, tr.v, tr.c));
    }
    for (let k = 0; k < 5; k++) {
      const k2 = (k + 1) % 5;
      idx.push(top, ring[k2], ring[k]);
      idx.push(bot, ring[k], ring[k2]);
    }
  }

  return createVertexColoredMesh(app, pos, nrm, uvs, col, idx);
}

function fillInstanceBuffer(app, transforms) {
  const fmt = pc.VertexFormat.getDefaultInstancingFormat(app.graphicsDevice);
  const vb = new pc.VertexBuffer(app.graphicsDevice, fmt, transforms.length, { usage: pc.BUFFER_STATIC });
  const data = new Float32Array(vb.lock());
  const mat = new pc.Mat4();
  const q = new pc.Quat();
  const pos = new pc.Vec3();
  const scl = new pc.Vec3();
  for (let i = 0; i < transforms.length; i++) {
    const tr = transforms[i];
    pos.set(tr.x, tr.y, tr.z);
    q.setFromEulerAngles(tr.rx, tr.ry, tr.rz);
    scl.set(tr.sx, tr.sy, tr.sz);
    mat.setTRS(pos, q, scl);
    data.set(mat.data, i * 16);
  }
  vb.unlock();
  return vb;
}

export function buildInstancedMeadow(app, parent, worldEnt, SH, LT) {
  const sampleH = buildTerrainHeightSampler(worldEnt);
  const rand = mulberry32(20261222);

  // 1. 18,000 crossed-V 2-blade curved grass tufts (= 36,000 blades in ONE draw call!)
  const grassCount = 18000;
  const grassT = [];
  let tries = 0;
  while (grassT.length < grassCount && tries < 65000) {
    tries++;
    const band = rand();
    let x, z;
    if (band < 0.72) {
      x = -14.5 + rand() * 29.0;
      z = -6.8 + rand() * 10.6;
    } else if (band < 0.90) {
      x = -19.5 + rand() * 39.0;
      z = -14.0 + rand() * 7.8;
    } else {
      x = -13.0 + rand() * 26.0;
      z = 1.5 + rand() * 2.9;
    }
    const hf = computeGrassHeightFactor(x, z);
    if (hf < 0.14) continue;
    const y = sampleH(x, z);
    const wave = meadowWaveHeight(x, z);
    // Coherent gentle breeze orientation leaning along +X/+Z with organic variation
    const yaw = 52 + (rand() - 0.5) * 72;
    const hScale = (0.68 + rand() * 0.56) * wave * (0.28 + 0.72 * hf);
    grassT.push({
      x, y, z,
      rx: (rand() - 0.5) * 10,
      ry: yaw,
      rz: (rand() - 0.5) * 10,
      sx: 0.85 + rand() * 0.45,
      sy: hScale,
      sz: 0.95 + rand() * 0.25,
    });
  }

  const grassMesh = makeGrassTuftMesh(app);
  const grassMat = new pc.StandardMaterial();
  grassMat.useLighting = true;
  grassMat.useFog = true;
  grassMat.useMetalness = false;
  grassMat.gloss = 0.02;
  grassMat.specular = new pc.Color(0.02, 0.02, 0.02);
  grassMat.diffuse = new pc.Color(1, 1, 1);
  grassMat.diffuseMap = makeGrassGradientTex(app);
  grassMat.emissive = new pc.Color(0, 0, 0);
  grassMat.cull = pc.CULLFACE_NONE;
  grassMat.twoSidedLighting = true;
  applyStorybookShader(grassMat, 'grass', SH, LT);

  const grassMi = new pc.MeshInstance(grassMesh, grassMat);
  grassMi.setInstancing(fillInstanceBuffer(app, grassT), false);

  const grassEnt = new pc.Entity('InstancedGrassCarpet');
  grassEnt.addComponent('render', {
    meshInstances: [grassMi],
    castShadows: false,
    receiveShadows: true,
  });
  parent.addChild(grassEnt);

  // 2. ~2,450 stemmed 3D wildflowers in 5 rich color-zoned A Day Out botanical species (5 draw calls!)
  const species = [
    {
      name: 'PinkCosmos',
      target: 650,
      mesh: makeStemmedBloomMesh(app, { stemH: 0.25, bloomR: 0.064, petals: 6, cupH: 0.015, tiltDeg: 20, petalOuterHex: '#f886b4', petalInnerHex: '#e26296', centerHex: '#ffe268' }),
      drifts: [
        [-3.0, -1.6, 1.7], [2.4, -1.2, 1.8], [4.5, -2.5, 2.0], [-5.2, -2.2, 1.9],
        [-2.8, 1.7, 1.6], [2.8, 1.8, 1.7], [-3.4, -4.8, 2.1],
        [7.0, -1.3, 1.7], [11.3, -1.2, 1.8], [-7.0, -1.4, 1.7], [-11.0, -1.2, 1.7],
      ],
    },
    {
      name: 'LavenderSpike',
      target: 420,
      mesh: makeLavenderSpikeMesh(app, { stemH: 0.38, baseHex: '#8668d8', midHex: '#a88cf8', tipHex: '#d0bcff' }),
      drifts: [
        [-4.2, -2.0, 1.8], [3.8, -2.2, 1.9], [6.2, -2.6, 1.8], [-6.6, -2.4, 1.8],
        [-3.4, 1.9, 1.5], [3.6, 1.9, 1.5], [11.5, -1.9, 1.8], [-11.2, -2.2, 1.8],
        [7.6, -2.5, 1.6], [-8.2, -2.8, 1.6],
      ],
    },
    {
      name: 'CreamDaisy',
      target: 560,
      mesh: makeStemmedBloomMesh(app, { stemH: 0.22, bloomR: 0.058, petals: 6, cupH: 0.013, tiltDeg: 18, petalOuterHex: '#fffef8', petalInnerHex: '#f2ece0', centerHex: '#ffd850' }),
      drifts: [
        [2.9, -1.6, 1.7], [-3.5, -1.2, 1.6], [0.8, -2.4, 1.5], [-1.0, 1.8, 1.6],
        [0.8, 1.9, 1.6], [4.8, 1.8, 1.6], [-4.8, 1.8, 1.6],
        [7.2, -1.4, 1.6], [11.4, -2.2, 1.7], [-7.4, -1.5, 1.6], [-10.8, 1.7, 1.6],
      ],
    },
    {
      name: 'Buttercup',
      target: 460,
      mesh: makeStemmedBloomMesh(app, { stemH: 0.21, bloomR: 0.052, petals: 5, cupH: 0.014, tiltDeg: 18, petalOuterHex: '#ffe258', petalInnerHex: '#f2c43c', centerHex: '#e4922c' }),
      drifts: [
        [2.0, -1.8, 1.5], [-2.2, -1.8, 1.5], [5.2, -1.6, 1.7], [-6.8, -1.2, 1.6],
        [1.8, 1.9, 1.5], [-1.8, 1.9, 1.5], [8.2, -2.4, 1.6], [11.0, 1.7, 1.6],
        [-10.2, 1.7, 1.5], [-6.8, 1.8, 1.5],
      ],
    },
    {
      name: 'SkyBlushFlora',
      target: 360,
      mesh: makeStemmedBloomMesh(app, { stemH: 0.22, bloomR: 0.048, petals: 5, cupH: 0.012, tiltDeg: 20, petalOuterHex: '#94c4fc', petalInnerHex: '#74a4ee', centerHex: '#fff0a4' }),
      drifts: [
        [-2.4, -2.4, 1.6], [3.2, -2.5, 1.6], [-5.6, -1.6, 1.7], [5.8, -2.0, 1.7],
        [3.2, 1.7, 1.4], [-3.2, 1.7, 1.4], [7.8, 1.8, 1.5], [-7.8, 1.8, 1.5],
      ],
    },
  ];

  // Shared clean vertex-colored flower material (pure multiplicative A Day Out cel + synchronized UV0.y breeze!)
  const fMat = new pc.StandardMaterial();
  fMat.useLighting = true;
  fMat.useFog = true;
  fMat.useMetalness = false;
  fMat.gloss = 0.04;
  fMat.specular = new pc.Color(0.02, 0.02, 0.02);
  fMat.diffuse = new pc.Color(1, 1, 1);
  fMat.diffuseVertexColor = true;
  fMat.emissive = new pc.Color(0, 0, 0);
  fMat.cull = pc.CULLFACE_NONE;
  fMat.twoSidedLighting = true;
  applyStorybookShader(fMat, 'flower', SH, LT);

  let totalFlowers = 0;
  for (const sp of species) {
    const list = [];
    for (const [cx, cz, rad] of sp.drifts) {
      const per = Math.ceil(sp.target / sp.drifts.length);
      for (let i = 0; i < per * 2 && list.length < sp.target; i++) {
        const a = rand() * Math.PI * 2;
        const r = Math.sqrt(rand()) * rad;
        const x = cx + Math.cos(a) * r;
        const z = cz + Math.sin(a) * r * 0.85;
        const hf = computeGrassHeightFactor(x, z);
        if (hf < 0.28) continue;
        const y = sampleH(x, z);
        const s = (0.78 + rand() * 0.48) * (0.65 + 0.35 * hf);
        list.push({
          x, y, z,
          rx: (rand() - 0.5) * 10,
          ry: (rand() - 0.5) * 140, // gently biased toward camera (+Z) so tilted blooms face viewer nicely!
          rz: (rand() - 0.5) * 10,
          sx: s,
          sy: s * (0.85 + rand() * 0.30),
          sz: s,
        });
      }
    }
    totalFlowers += list.length;
    const fMi = new pc.MeshInstance(sp.mesh, fMat);
    fMi.setInstancing(fillInstanceBuffer(app, list), false);
    const fEnt = new pc.Entity(`InstancedFlower_${sp.name}`);
    fEnt.addComponent('render', {
      meshInstances: [fMi],
      castShadows: false,
      receiveShadows: true,
    });
    parent.addChild(fEnt);
  }

  console.info('INSTANCED_MEADOW_READY', {
    grassTufts: grassT.length,
    grassBlades: grassT.length * 2,
    flowers: totalFlowers,
    drawCalls: 1 + species.length,
  });
  return { grassCount: grassT.length * 2, flowerCount: totalFlowers };
}
