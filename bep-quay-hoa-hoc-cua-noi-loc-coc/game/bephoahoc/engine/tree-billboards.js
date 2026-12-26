// Camera-Facing Soft Watercolor Tree Canopy Billboards (A Day Out technique in PlayCanvas v2)
// Places ~640 pillowy rounded leaf-puff billboards across ALL 10 trees in ONE draw call!
// Uses radial spherical crown normals + 4-stop pastel watercolor foliage ramp + soft smoothstep cutout.

function mulberry32(seed) {
  let a = seed >>> 0;
  return () => {
    a |= 0; a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function hexToLinearVec3(hex) {
  const h = (hex || '#cdeaea').replace('#', '');
  const toLin = (c) => {
    const s = parseInt(c, 16) / 255.0;
    return s <= 0.04045 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4);
  };
  return [
    toLin(h.slice(0, 2)).toFixed(4),
    toLin(h.slice(2, 4)).toFixed(4),
    toLin(h.slice(4, 6)).toFixed(4),
  ];
}

function makeWatercolorLeafPuffTexture(app) {
  // 256x256 RGBA cloud of 28 soft overlapping rounded clover/oval leaves with grayscale tonal depth!
  const S = 256;
  const c = document.createElement('canvas');
  c.width = S; c.height = S;
  const ctx = c.getContext('2d');
  // Fill RGB background soft mid-gray (zero dark halo on mipmaps!) with alpha = 0
  ctx.clearRect(0, 0, S, S);
  const rand = mulberry32(99123);

  const puffs = [];
  // Inner dense cushion + outer scalloped cloud lobes (NO jagged spiky leaves!)
  for (let i = 0; i < 12; i++) {
    const a = (i / 12) * Math.PI * 2 + rand() * 0.4;
    const d = 14 + rand() * 34;
    puffs.push({
      x: 128 + Math.cos(a) * d,
      y: 132 + Math.sin(a) * d * 0.88,
      rx: 34 + rand() * 14,
      ry: 30 + rand() * 13,
      tone: 145 + (1 - (Math.sin(a) * 0.5 + 0.5)) * 55 + rand() * 18,
    });
  }
  for (let i = 0; i < 16; i++) {
    const a = (i / 16) * Math.PI * 2 + rand() * 0.25;
    const d = 48 + rand() * 30;
    const ny = Math.sin(a);
    puffs.push({
      x: 128 + Math.cos(a) * d * 1.02,
      y: 128 + ny * d * 0.88,
      rx: 26 + rand() * 13,
      ry: 24 + rand() * 12,
      // Upper lobes brighter, lower lobes softer shaded!
      tone: 175 + (-ny) * 58 + rand() * 20,
    });
  }
  // Draw soft watercolor discs from bottom-to-top
  puffs.sort((a, b) => b.y - a.y);
  for (const p of puffs) {
    const g = Math.max(138, Math.min(255, Math.round(p.tone)));
    const hi = Math.min(255, g + 26);
    const rg = ctx.createRadialGradient(p.x - p.rx * 0.16, p.y - p.ry * 0.22, 4, p.x, p.y, Math.max(p.rx, p.ry));
    rg.addColorStop(0.0, `rgba(${hi},${hi},${hi},0.98)`);
    rg.addColorStop(0.72, `rgba(${g},${g},${g},0.94)`);
    rg.addColorStop(1.0, `rgba(${g},${g},${g},0.0)`);
    ctx.fillStyle = rg;
    ctx.beginPath();
    ctx.ellipse(p.x, p.y, p.rx, p.ry, rand() * Math.PI, 0, Math.PI * 2);
    ctx.fill();
  }

  // Color-dilate RGB into transparent pixels so bilinear filtering never creates dark edge fringes!
  const id = ctx.getImageData(0, 0, S, S);
  const d = id.data;
  for (let i = 0; i < d.length; i += 4) {
    if (d[i + 3] < 8) {
      d[i] = 188; d[i + 1] = 188; d[i + 2] = 188;
    }
  }
  ctx.putImageData(id, 0, 0);

  const tex = new pc.Texture(app.graphicsDevice, {
    width: S, height: S, format: pc.PIXELFORMAT_RGBA8, mipmaps: true,
    minFilter: pc.FILTER_LINEAR_MIPMAP_LINEAR, magFilter: pc.FILTER_LINEAR,
    addressU: pc.ADDRESS_CLAMP_TO_EDGE, addressV: pc.ADDRESS_CLAMP_TO_EDGE,
    flipY: false,
  });
  tex.setSource(c);
  return tex;
}

export function buildWatercolorTreeBillboards(app, parent, worldEnt, LT) {
  const canopies = worldEnt.findComponents('render').filter((rc) => (rc.entity.name || '').startsWith('Inst_TreeCanopy'));
  const rand = mulberry32(445566);
  const positions = [];
  const normals = [];
  const uvs = [];
  const uvs1 = [];
  const indices = [];
  const golden = Math.PI * (3.0 - Math.sqrt(5.0));

  let puffIdx = 0;
  for (const rc of canopies) {
    const wp = rc.entity.getPosition();
    const ws = rc.entity.getLocalScale();
    const s = Math.max(0.5, (ws.x + ws.y + ws.z) / 3.0);
    // Match lowered rounded Proto_TreeCanopy crown center (PlayCanvas Y-up: center=(0.08, 2.22, 0))
    const crownCx = wp.x + 0.08 * s;
    const crownCy = wp.y + 2.22 * s;
    const crownCz = wp.z;

    const lobes = [
      [0.0,   2.36,  0.00, 1.32, 0.96, 1.06, 28],
      [-0.86, 1.98, -0.06, 0.96, 0.78, 0.84, 18],
      [ 0.94, 2.02,  0.06, 1.00, 0.80, 0.86, 18],
    ];
    for (const [lx, ly, lz, rx, ry, rz, cnt] of lobes) {
      const lcx = wp.x + lx * s;
      const lcy = wp.y + ly * s;
      const lcz = wp.z + lz * s;
      for (let i = 0; i < cnt; i++) {
        const yn = Math.max(-0.78, Math.min(0.96, 1.0 - (i / Math.max(1, cnt - 1)) * 1.76));
        const rXZ = Math.sqrt(Math.max(0, 1.0 - yn * yn));
        const th = golden * i + rand() * 0.45;
        const dx = Math.cos(th) * rXZ;
        const dz = Math.sin(th) * rXZ;
        const cx = lcx + dx * rx * s;
        const cy = lcy + yn * ry * s;
        const cz = lcz + dz * rz * s;

        // Smooth outward spherical canopy normal biased +0.28 Y upward!
        let nx = cx - crownCx;
        let ny = (cy - (crownCy - 0.16 * s)) + 0.30 * s;
        let nz = cz - crownCz;
        const nlen = Math.hypot(nx, ny, nz) || 1;
        nx /= nlen; ny /= nlen; nz /= nlen;

        const cardSize = (0.78 + rand() * 0.34) * s;
        const toneSeed = rand();

        const base = puffIdx * 4;
        const corners = [[0, 0], [1, 0], [1, 1], [0, 1]];
        for (const [cu, cv] of corners) {
          positions.push(cx, cy, cz);
          normals.push(nx, ny, nz);
          uvs.push(cu, cv);
          uvs1.push(cardSize, toneSeed);
        }
        indices.push(base, base + 1, base + 2, base, base + 2, base + 3);
        puffIdx++;
      }
    }
  }

  const mesh = pc.createMesh(app.graphicsDevice, positions, { normals, uvs, uvs1, indices });
  const puffTex = makeWatercolorLeafPuffTexture(app);

  const mat = new pc.StandardMaterial();
  mat.useLighting = true;
  mat.useFog = true;
  mat.useMetalness = false;
  mat.diffuse = new pc.Color(1, 1, 1);
  mat.diffuseMap = puffTex;
  mat.opacityMap = puffTex;
  mat.opacityMapChannel = 'a';
  mat.alphaTest = 0.01;
  mat.blendType = pc.BLEND_NONE;
  mat.depthWrite = true;
  mat.cull = pc.CULLFACE_NONE;
  mat.emissive = new pc.Color(0, 0, 0);

  const [fR, fG, fB] = hexToLinearVec3(LT?.fogColor || '#cdeaea');
  const fStart = Number(LT?.fogStart ?? 30.0).toFixed(2);
  const fEnd = Number(LT?.fogEnd ?? 82.0).toFixed(2);

  mat.shaderChunksVersion = pc.CHUNKAPI_2_8 || '2.8';
  const chunks = mat.getShaderChunks(pc.SHADERLANGUAGE_GLSL);
  const wChunks = pc.SHADERLANGUAGE_WGSL ? mat.getShaderChunks(pc.SHADERLANGUAGE_WGSL) : null;

  chunks.set(
    'litUserDeclarationVS',
    `
#ifndef VIEWMATRIX
#define VIEWMATRIX
uniform mat4 matrix_view;
#endif
uniform float uStoryTime;
varying float vLeafRnd;
`
  );
  chunks.set('litUserDeclarationPS', 'varying float vLeafRnd;\n');

  chunks.set(
    'transformVS',
    `
#ifdef PIXELSNAP
uniform vec4 screen_size;
#endif
#ifdef SCREENSPACE
uniform float projectionFlipY;
#endif
vec4 evalWorldPosition(vec3 vertexPosition, mat4 modelMatrix) {
  vec3 localPos = getLocalPosition(vertexPosition);
  vec4 posW = modelMatrix * vec4(localPos, 1.0);
  float cardSize = 0.92;
  float cardRnd = 0.5;
  #ifdef UV1
    cardSize = vertex_texCoord1.x;
    cardRnd = vertex_texCoord1.y;
  #endif
  vLeafRnd = cardRnd;
  // Gentle breeze sway synchronized with meadow wind!
  float sway = sin(uStoryTime * 1.35 + posW.x * 0.45 + posW.z * 0.35 + cardRnd * 6.2831);
  posW.x += sway * 0.036;
  posW.y += cos(uStoryTime * 1.15 + posW.x * 0.6 + cardRnd * 5.0) * 0.018;
  // Expand quad in camera-facing billboard basis!
  vec2 corner = vec2(0.0);
  #ifdef UV0
    corner = (vertex_texCoord0 - 0.5) * cardSize;
  #endif
  float ang = cardRnd * 6.2831 + sway * 0.08;
  float ca = cos(ang), sa = sin(ang);
  vec2 q = vec2(corner.x * ca - corner.y * sa, corner.x * sa + corner.y * ca);
  vec3 camRight = vec3(matrix_view[0][0], matrix_view[1][0], matrix_view[2][0]);
  vec3 camUp    = vec3(matrix_view[0][1], matrix_view[1][1], matrix_view[2][1]);
  vec3 camFwd   = vec3(matrix_view[0][2], matrix_view[1][2], matrix_view[2][2]);
  posW.xyz += camRight * q.x + camUp * q.y + camFwd * (cardSize * 0.16);
  return posW;
}
vec4 getPosition() {
  dModelMatrix = getModelMatrix();
  vec4 posW = evalWorldPosition(vertex_position.xyz, dModelMatrix);
  dPositionW = posW.xyz;
  return matrix_viewProjection * posW;
}
vec3 getWorldPosition() {
  return dPositionW;
}
`
  );

  chunks.set(
    'endPS',
    `
  float a = smoothstep(0.32, 0.58, litArgs_opacity);
  if (a < 0.05) discard;
  // Soft Half-Lambert watercolor lighting + 4-stop A Day Out pastel sage-to-moss ramp!
  vec3 wcN = normalize(dVertexNormalW);
  float hl = dot(wcN, normalize(vec3(0.60, 0.58, -0.52))) * 0.5 + 0.5;
  float l = clamp(hl * 0.92 + (vLeafRnd - 0.5) * 0.24 + (litArgs_albedo.r - 0.72) * 0.42, 0.0, 1.0);
  vec3 c0 = vec3(0.062, 0.255, 0.168); // #478a6a crisp seafoam-teal shade
  vec3 c1 = vec3(0.145, 0.395, 0.155); // #6aa967 clear pastel sage
  vec3 c2 = vec3(0.280, 0.525, 0.132); // #91c062 clear sunlit meadow
  vec3 c3 = vec3(0.475, 0.685, 0.195); // #b8d979 bright moss crest
  vec3 wcCol = mix(c0, c1, smoothstep(0.00, 0.38, l));
  wcCol = mix(wcCol, c2, smoothstep(0.38, 0.72, l));
  wcCol = mix(wcCol, c3, smoothstep(0.72, 1.00, l));
  // Minimal clear-sky aerial depth (zero milky haze!)
  float wcDist = length(vPositionW - view_position);
  float wcFogLin = clamp((wcDist - ${fStart}) / max(0.01, ${fEnd} - ${fStart}), 0.0, 1.0);
  float wcFogMix = min(0.16, wcFogLin * wcFogLin * (3.0 - 2.0 * wcFogLin) * 0.85);
  wcCol = mix(wcCol, vec3(${fR}, ${fG}, ${fB}), wcFogMix);
  gl_FragColor.rgb = toneMap(wcCol);
  gl_FragColor.rgb = gammaCorrectOutput(gl_FragColor.rgb);
  gl_FragColor.a = 1.0;
`
  );
  if (wChunks) {
    wChunks.set(
      'litUserDeclarationVS',
      `
#ifndef VIEWMATRIX
#define VIEWMATRIX
  uniform matrix_view: mat4x4f;
#endif
uniform uStoryTime: f32;
varying vLeafRnd: f32;
var<private> dLeafRnd: f32;
`
    );
    wChunks.set('litUserMainEndVS', 'output.vLeafRnd = dLeafRnd;\n');
    wChunks.set('litUserDeclarationPS', 'varying vLeafRnd: f32;\n');
    wChunks.set(
      'transformVS',
      `
#ifdef PIXELSNAP
  uniform screen_size: vec4f;
#endif
#ifdef SCREENSPACE
  uniform projectionFlipY: f32;
#endif
fn evalWorldPosition(vertexPosition: vec3f, modelMatrix: mat4x4f) -> vec4f {
  let localPos: vec3f = getLocalPosition(vertexPosition);
  var posW: vec4f = modelMatrix * vec4f(localPos, 1.0);
  var cardSize: f32 = 0.92;
  var cardRnd: f32 = 0.5;
  #ifdef UV1
    cardSize = vertex_texCoord1.x;
    cardRnd = vertex_texCoord1.y;
  #endif
  dLeafRnd = cardRnd;
  let sway: f32 = sin(uniform.uStoryTime * 1.35 + posW.x * 0.45 + posW.z * 0.35 + cardRnd * 6.2831);
  posW.x = posW.x + sway * 0.036;
  posW.y = posW.y + cos(uniform.uStoryTime * 1.15 + posW.x * 0.6 + cardRnd * 5.0) * 0.018;
  var corner: vec2f = vec2f(0.0);
  #ifdef UV0
    corner = (vertex_texCoord0 - vec2f(0.5)) * cardSize;
  #endif
  let ang: f32 = cardRnd * 6.2831 + sway * 0.08;
  let ca: f32 = cos(ang);
  let sa: f32 = sin(ang);
  let q: vec2f = vec2f(corner.x * ca - corner.y * sa, corner.x * sa + corner.y * ca);
  let camRight: vec3f = vec3f(uniform.matrix_view[0][0], uniform.matrix_view[1][0], uniform.matrix_view[2][0]);
  let camUp: vec3f    = vec3f(uniform.matrix_view[0][1], uniform.matrix_view[1][1], uniform.matrix_view[2][1]);
  let camFwd: vec3f   = vec3f(uniform.matrix_view[0][2], uniform.matrix_view[1][2], uniform.matrix_view[2][2]);
  let offsetW: vec3f = camRight * q.x + camUp * q.y + camFwd * (cardSize * 0.16);
  posW = vec4f(posW.xyz + offsetW, posW.w);
  return posW;
}
fn getPosition() -> vec4f {
  dModelMatrix = getModelMatrix();
  let posW: vec4f = evalWorldPosition(vertex_position.xyz, dModelMatrix);
  dPositionW = posW.xyz;
  return uniform.matrix_viewProjection * posW;
}
fn getWorldPosition() -> vec3f {
  return dPositionW;
}
`
    );
    wChunks.set(
      'endPS',
      `
  let a: f32 = smoothstep(0.32, 0.58, litArgs_opacity);
  if (a < 0.05) { discard; }
  let wcN: vec3f = normalize(dVertexNormalW);
  let hl: f32 = dot(wcN, normalize(vec3f(0.60, 0.58, -0.52))) * 0.5 + 0.5;
  let l: f32 = clamp(hl * 0.92 + (vLeafRnd - 0.5) * 0.24 + (litArgs_albedo.r - 0.72) * 0.42, 0.0, 1.0);
  let c0: vec3f = vec3f(0.062, 0.255, 0.168);
  let c1: vec3f = vec3f(0.145, 0.395, 0.155);
  let c2: vec3f = vec3f(0.280, 0.525, 0.132);
  let c3: vec3f = vec3f(0.475, 0.685, 0.195);
  var wcCol: vec3f = mix(c0, c1, smoothstep(0.00, 0.38, l));
  wcCol = mix(wcCol, c2, smoothstep(0.38, 0.72, l));
  wcCol = mix(wcCol, c3, smoothstep(0.72, 1.00, l));
  let wcDist: f32 = length(vPositionW - uniform.view_position);
  let wcFogLin: f32 = clamp((wcDist - ${fStart}) / max(0.01, ${fEnd} - ${fStart}), 0.0, 1.0);
  let wcFogMix: f32 = min(0.16, wcFogLin * wcFogLin * (3.0 - 2.0 * wcFogLin) * 0.85);
  wcCol = mix(wcCol, vec3f(${fR}, ${fG}, ${fB}), wcFogMix);
  let wcFinal: vec3f = gammaCorrectOutput(toneMap(wcCol));
  output.color = vec4f(wcFinal, 1.0);
`
    );
  }
  mat.update();

  const mi = new pc.MeshInstance(mesh, mat);
  mi.cull = false;
  const ent = new pc.Entity('TreeBillboardCanopies');
  ent.addComponent('render', {
    meshInstances: [mi],
    castShadows: false,
    receiveShadows: false,
  });
  parent.addChild(ent);

  console.info('TREE_BILLBOARDS_READY', { trees: canopies.length, puffs: puffIdx, drawCalls: 1 });
  return { ent, puffCount: puffIdx };
}
