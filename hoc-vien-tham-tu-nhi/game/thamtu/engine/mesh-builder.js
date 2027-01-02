// Organic 3D Mesh Generators for PlayCanvas
// Terrain, beveled planks, fieldstones, curved tree branches, lathe watering can & carrots, Ghibli foliage, meadow batch

export function computeNormals(positions, indices) {
  const normals = new Float32Array(positions.length);
  for (let i = 0; i < indices.length; i += 3) {
    const a = indices[i] * 3;
    const b = indices[i + 1] * 3;
    const c = indices[i + 2] * 3;
    const ax = positions[a], ay = positions[a + 1], az = positions[a + 2];
    const bx = positions[b], by = positions[b + 1], bz = positions[b + 2];
    const cx = positions[c], cy = positions[c + 1], cz = positions[c + 2];
    const abx = bx - ax, aby = by - ay, abz = bz - az;
    const acx = cx - ax, acy = cy - ay, acz = cz - az;
    const nx = aby * acz - abz * acy;
    const ny = abz * acx - abx * acz;
    const nz = abx * acy - aby * acx;
    normals[a] += nx; normals[a + 1] += ny; normals[a + 2] += nz;
    normals[b] += nx; normals[b + 1] += ny; normals[b + 2] += nz;
    normals[c] += nx; normals[c + 1] += ny; normals[c + 2] += nz;
  }
  for (let i = 0; i < normals.length; i += 3) {
    const len = Math.hypot(normals[i], normals[i + 1], normals[i + 2]) || 1;
    normals[i] /= len;
    normals[i + 1] /= len;
    normals[i + 2] /= len;
  }
  return normals;
}

export function buildMesh(device, { positions, normals = null, uvs = null, colors = null, indices }) {
  const mesh = new pc.Mesh(device);
  const posArr = positions instanceof Float32Array ? positions : new Float32Array(positions);
  const idxArr = indices instanceof Uint32Array || indices instanceof Uint16Array
    ? indices
    : (posArr.length / 3 > 65535 ? new Uint32Array(indices) : new Uint16Array(indices));

  mesh.setPositions(posArr);
  mesh.setNormals(normals ? (normals instanceof Float32Array ? normals : new Float32Array(normals)) : computeNormals(posArr, idxArr));
  if (uvs) mesh.setUvs(0, uvs instanceof Float32Array ? uvs : new Float32Array(uvs));
  if (colors) {
    mesh.setColors32(colors instanceof Uint8Array ? colors : new Uint8Array(colors));
  }
  mesh.setIndices(idxArr);
  mesh.update(pc.PRIMITIVE_TRIANGLES);
  return mesh;
}

function seededRand(seed) {
  let s = seed >>> 0;
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return s / 4294967296;
  };
}

// 1. Terrain mesh with path & shade masks encoded in vertex colors
export function createTerrainMesh(device, width, depth, segX, segZ, heightFn, normalFn, pathFn, shadeFn, zOffset = -11.5) {
  const nx = segX + 1;
  const nz = segZ + 1;
  const vCount = nx * nz;
  const positions = new Float32Array(vCount * 3);
  const normals = new Float32Array(vCount * 3);
  const uvs = new Float32Array(vCount * 2);
  const colors = new Uint8Array(vCount * 4);
  const indices = new Uint32Array(segX * segZ * 6);

  let k = 0;
  for (let iz = 0; iz <= segZ; iz++) {
    const vz = iz / segZ;
    const z = (vz - 0.5) * depth + zOffset;
    for (let ix = 0; ix <= segX; ix++) {
      const vx = ix / segX;
      const x = (vx - 0.5) * width;
      const y = heightFn(x, z);
      const n = normalFn(x, z);
      const p = pathFn(x, z);
      const sh = shadeFn(x, z);

      positions[k * 3] = x;
      positions[k * 3 + 1] = y;
      positions[k * 3 + 2] = z;

      normals[k * 3] = n[0];
      normals[k * 3 + 1] = n[1];
      normals[k * 3 + 2] = n[2];

      uvs[k * 2] = vx;
      uvs[k * 2 + 1] = vz;

      colors[k * 4] = Math.round(Math.max(0, Math.min(1, p)) * 255);
      colors[k * 4 + 1] = Math.round(Math.max(0, Math.min(1, sh)) * 255);
      colors[k * 4 + 2] = 0;
      colors[k * 4 + 3] = 255;
      k++;
    }
  }

  let q = 0;
  for (let iz = 0; iz < segZ; iz++) {
    for (let ix = 0; ix < segX; ix++) {
      const a = iz * nx + ix;
      const b = a + 1;
      const c = a + nx;
      const d = c + 1;
      indices[q++] = a; indices[q++] = c; indices[q++] = b;
      indices[q++] = b; indices[q++] = c; indices[q++] = d;
    }
  }

  return buildMesh(device, { positions, normals, uvs, colors, indices });
}

// 2. Organic irregular fieldstone / boulder / stepping-stone mesh
export function createOrganicRockMesh(device, rx = 0.25, ry = 0.18, rz = 0.22, seed = 1, flatTop = false) {
  const lat = 8, lon = 12;
  const positions = [];
  const uvs = [];
  const indices = [];

  const p1 = seed * 1.37;
  const p2 = seed * 2.91;

  for (let i = 0; i <= lat; i++) {
    const th = (i / lat) * Math.PI;
    const sinT = Math.sin(th), cosT = Math.cos(th);
    for (let j = 0; j <= lon; j++) {
      const ph = (j / lon) * Math.PI * 2;
      let ux = Math.cos(ph) * sinT;
      let uy = cosT;
      let uz = Math.sin(ph) * sinT;

      const n =
        0.13 * Math.sin(ux * 3.2 + p1) * Math.cos(uz * 2.8 - p2) +
        0.09 * Math.sin(uy * 4.1 + uz * 3.5 + p2) +
        0.05 * Math.cos(ux * 6.0 - uy * 5.0 + p1);

      let x = ux * rx * (1 + n);
      let y = uy * ry * (1 + n * 0.75);
      let z = uz * rz * (1 + n);

      if (flatTop && y > ry * 0.55) {
        y = ry * 0.55 + (y - ry * 0.55) * 0.2;
      }
      if (y < -ry * 0.65) {
        y = -ry * 0.65 + (y + ry * 0.65) * 0.25;
      }

      positions.push(x, y, z);
      uvs.push(j / lon, i / lat);
    }
  }

  for (let i = 0; i < lat; i++) {
    for (let j = 0; j < lon; j++) {
      const a = i * (lon + 1) + j;
      const b = a + lon + 1;
      indices.push(a, a + 1, b);
      indices.push(b, a + 1, b + 1);
    }
  }

  return buildMesh(device, { positions, uvs, indices });
}

// 3. Curved tapering tube for tree trunks, branches, watering can spout & handle
export function createBranchTubeMesh(device, points, radii, radialSegs = 10, uvRepeat = [1, 3]) {
  const positions = [];
  const uvs = [];
  const indices = [];

  const rings = points.length;
  const tangents = [];
  for (let i = 0; i < rings; i++) {
    const pPrev = points[Math.max(0, i - 1)];
    const pNext = points[Math.min(rings - 1, i + 1)];
    const tx = pNext[0] - pPrev[0];
    const ty = pNext[1] - pPrev[1];
    const tz = pNext[2] - pPrev[2];
    const tl = Math.hypot(tx, ty, tz) || 1;
    tangents.push([tx / tl, ty / tl, tz / tl]);
  }

  for (let i = 0; i < rings; i++) {
    const p = points[i];
    const r = radii[i];
    const t = tangents[i];
    const ref = Math.abs(t[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0];
    // side = normalize(cross(t, ref))
    let sx = t[1] * ref[2] - t[2] * ref[1];
    let sy = t[2] * ref[0] - t[0] * ref[2];
    let sz = t[0] * ref[1] - t[1] * ref[0];
    const sl = Math.hypot(sx, sy, sz) || 1;
    sx /= sl; sy /= sl; sz /= sl;
    // binormal = cross(side, t)
    const bx = sy * t[2] - sz * t[1];
    const by = sz * t[0] - sx * t[2];
    const bz = sx * t[1] - sy * t[0];

    const vCoord = (i / Math.max(1, rings - 1)) * uvRepeat[1];
    for (let j = 0; j <= radialSegs; j++) {
      const ang = (j / radialSegs) * Math.PI * 2;
      const ca = Math.cos(ang), sa = Math.sin(ang);
      // Slight organic bark fluting on larger trunks
      const flute = r > 0.08 ? 1 + 0.06 * Math.sin(ang * 5 + i * 0.8) : 1;
      const rr = r * flute;
      positions.push(
        p[0] + (sx * ca + bx * sa) * rr,
        p[1] + (sy * ca + by * sa) * rr,
        p[2] + (sz * ca + bz * sa) * rr
      );
      uvs.push((j / radialSegs) * uvRepeat[0], vCoord);
    }
  }

  const stride = radialSegs + 1;
  for (let i = 0; i < rings - 1; i++) {
    for (let j = 0; j < radialSegs; j++) {
      const a = i * stride + j;
      const b = a + stride;
      indices.push(a, a + 1, b);
      indices.push(b, a + 1, b + 1);
    }
  }

  // Cap ends if needed
  if (radii[rings - 1] > 0.005) {
    const centerIdx = positions.length / 3;
    const tip = points[rings - 1];
    positions.push(tip[0], tip[1], tip[2]);
    uvs.push(0.5, uvRepeat[1]);
    const base = (rings - 1) * stride;
    for (let j = 0; j < radialSegs; j++) {
      indices.push(base + j, base + j + 1, centerIdx);
    }
  }

  return buildMesh(device, { positions, uvs, indices });
}

// 4. Lathe mesh (revolved 2D profile [r, y]) for copper watering can, rose head & carrots
export function createLatheMesh(device, profile, radialSegs = 24, grooveFn = null) {
  const positions = [];
  const uvs = [];
  const indices = [];

  for (let i = 0; i < profile.length; i++) {
    const [r, y] = profile[i];
    const v = i / Math.max(1, profile.length - 1);
    for (let j = 0; j <= radialSegs; j++) {
      const ang = (j / radialSegs) * Math.PI * 2;
      const rr = grooveFn ? r * grooveFn(ang, v, i) : r;
      positions.push(Math.cos(ang) * rr, y, Math.sin(ang) * rr);
      uvs.push(j / radialSegs, v);
    }
  }

  const stride = radialSegs + 1;
  for (let i = 0; i < profile.length - 1; i++) {
    for (let j = 0; j < radialSegs; j++) {
      const a = i * stride + j;
      const b = a + stride;
      indices.push(a, b, a + 1);
      indices.push(b, b + 1, a + 1);
    }
  }

  return buildMesh(device, { positions, uvs, indices });
}

// 5. Ghibli foliage canopy built from layered leaf cards with spherical outward normals
export function createFoliageCanopyMesh(device, puffs, seed = 42) {
  const rnd = seededRand(seed);
  const positions = [];
  const normals = [];
  const uvs = [];
  const colors = [];
  const indices = [];

  // Compute global canopy center for warm-to-cool height gradient
  let minY = Infinity, maxY = -Infinity;
  for (const pf of puffs) {
    minY = Math.min(minY, pf.y - pf.r);
    maxY = Math.max(maxY, pf.y + pf.r);
  }
  const spanY = Math.max(0.2, maxY - minY);

  let vOffset = 0;
  for (const pf of puffs) {
    const count = pf.cards || 22;
    for (let c = 0; c < count; c++) {
      // Golden-angle distribution around the puff sphere
      const t = (c + 0.5) / count;
      const inc = Math.acos(1 - 2 * t);
      const az = c * 2.39996 + rnd() * 0.45;
      const nx = Math.sin(inc) * Math.cos(az);
      const ny = Math.cos(inc);
      const nz = Math.sin(inc) * Math.sin(az);

      const dist = pf.r * (0.55 + rnd() * 0.48);
      const cx = pf.x + nx * dist;
      const cy = pf.y + ny * dist * 0.88;
      const cz = pf.z + nz * dist;

      const size = pf.r * (0.72 + rnd() * 0.45);
      // Slight random card orientation facing outward + up/front bias
      const rx = nx * 0.4 + (rnd() - 0.5) * 0.6;
      const ry = ny * 0.35 + 0.25;
      const rz = nz * 0.4 + 0.65;
      const rl = Math.hypot(rx, ry, rz) || 1;
      const fx = rx / rl, fy = ry / rl, fz = rz / rl;

      // Tangent vectors for quad
      const upRef = Math.abs(fy) < 0.9 ? [0, 1, 0] : [1, 0, 0];
      let ux = fy * upRef[2] - fz * upRef[1];
      let uy = fz * upRef[0] - fx * upRef[2];
      let uz = fx * upRef[1] - fy * upRef[0];
      const ul = Math.hypot(ux, uy, uz) || 1;
      ux /= ul; uy /= ul; uz /= ul;

      const vx = uy * fz - uz * fy;
      const vy = uz * fx - ux * fz;
      const vz = ux * fy - uy * fx;

      const rot = rnd() * Math.PI * 2;
      const cr = Math.cos(rot), sr = Math.sin(rot);

      const hNorm = Math.max(0, Math.min(1, (cy - minY) / spanY));
      const rCol = Math.round(hNorm * 255);
      const gCol = Math.round((0.55 + rnd() * 0.45) * 255);

      const corners = [[-1, -1, 0, 0], [1, -1, 1, 0], [1, 1, 1, 1], [-1, 1, 0, 1]];
      for (const [lx, ly, u, v] of corners) {
        const px = (lx * cr - ly * sr) * size * 0.52;
        const py = (lx * sr + ly * cr) * size * 0.52;
        positions.push(
          cx + ux * px + vx * py,
          cy + uy * px + vy * py,
          cz + uz * px + vz * py
        );
        // Spherized outward normal for painterly cloud shading
        normals.push(nx, ny * 0.9 + 0.1, nz);
        uvs.push(u, v);
        colors.push(rCol, gCol, 128, 255);
      }

      indices.push(vOffset, vOffset + 1, vOffset + 2);
      indices.push(vOffset, vOffset + 2, vOffset + 3);
      vOffset += 4;
    }
  }

  return buildMesh(device, { positions, normals, uvs, colors, indices });
}

// 6. Feathery carrot frond cluster (6-8 arching stalks with fine leaflets)
export function createCarrotFrondMesh(device, seed = 7) {
  const rnd = seededRand(seed);
  const positions = [];
  const normals = [];
  const colors = [];
  const indices = [];
  let vOff = 0;

  const stalks = 7;
  for (let s = 0; s < stalks; s++) {
    const baseAng = (s / stalks) * Math.PI * 2 + (rnd() - 0.5) * 0.35;
    const tilt = 0.28 + rnd() * 0.42;
    const h = 0.24 + rnd() * 0.12;
    const ca = Math.cos(baseAng), sa = Math.sin(baseAng);
    const px = -sa, pz = ca; // perpendicular width vector

    // Main curved stem ribbon (3 segments)
    const segs = 4;
    for (let i = 0; i < segs; i++) {
      const t0 = i / segs;
      const t1 = (i + 1) / segs;
      const r0 = t0 * t0 * tilt * h;
      const r1 = t1 * t1 * tilt * h;
      const y0 = t0 * h * (1 - t0 * 0.18);
      const y1 = t1 * h * (1 - t1 * 0.18);

      const w0 = 0.011 * (1 - t0 * 0.55);
      const w1 = 0.011 * (1 - t1 * 0.55);

      const pts = [
        [ca * r0 - px * w0, y0, sa * r0 - pz * w0],
        [ca * r0 + px * w0, y0, sa * r0 + pz * w0],
        [ca * r1 + px * w1, y1, sa * r1 + pz * w1],
        [ca * r1 - px * w1, y1, sa * r1 - pz * w1],
      ];
      for (const pt of pts) {
        positions.push(pt[0], pt[1], pt[2]);
        normals.push(ca * 0.3, 0.9, sa * 0.3);
        colors.push(68, 152, 46, 255);
      }
      indices.push(vOff, vOff + 1, vOff + 2, vOff, vOff + 2, vOff + 3);
      vOff += 4;

      // Add feathered leaflet pairs along upper 3 segments
      if (i >= 1) {
        for (const side of [-1, 1]) {
          const lx = ca * r1, ly = y1, lz = sa * r1;
          const leafLen = (0.065 - i * 0.01) * (0.85 + rnd() * 0.35);
          const leafW = 0.018;
          const dirX = px * side * 0.85 + ca * 0.45;
          const dirZ = pz * side * 0.85 + sa * 0.45;
          const dl = Math.hypot(dirX, dirZ) || 1;
          const dx = dirX / dl, dz = dirZ / dl;
          const bx = -dz, bz = dx;

          positions.push(
            lx, ly, lz,
            lx + dx * leafLen * 0.5 + bx * leafW, ly + 0.018, lz + dz * leafLen * 0.5 + bz * leafW,
            lx + dx * leafLen, ly + 0.008, lz + dz * leafLen,
            lx + dx * leafLen * 0.5 - bx * leafW, ly + 0.018, lz + dz * leafLen * 0.5 - bz * leafW
          );
          const bright = i === segs - 1 ? 1 : 0;
          for (let q = 0; q < 4; q++) {
            normals.push(0, 1, 0);
            colors.push(bright ? 118 : 88, bright ? 198 : 174, 52, 255);
          }
          indices.push(vOff, vOff + 1, vOff + 2, vOff, vOff + 2, vOff + 3);
          vOff += 4;
        }
      }
    }
  }

  return buildMesh(device, { positions, normals, colors, indices });
}

// 7. Batched 3D Meadow Grass & Wildflowers (grass blades, white daisies, blue forget-me-nots, yellow buttercups, ferns)
export function createMeadowBatchMesh(device, items, seed = 99) {
  const rnd = seededRand(seed);
  const positions = [];
  const normals = [];
  const uvs = [];
  const colors = [];
  const indices = [];
  let vOff = 0;

  function addBlade(x, y, z, h, w, yaw, lean, colRoot, colTip) {
    const ca = Math.cos(yaw), sa = Math.sin(yaw);
    const rx = -sa, rz = ca;
    const midH = h * 0.54;
    const midL = lean * 0.35;

    // 5 vertices (2 quads forming tapered curved blade)
    positions.push(
      x - rx * w * 0.5, y, z - rz * w * 0.5,
      x + rx * w * 0.5, y, z + rz * w * 0.5,
      x + ca * midL - rx * w * 0.34, y + midH, z + sa * midL - rz * w * 0.34,
      x + ca * midL + rx * w * 0.34, y + midH, z + sa * midL + rz * w * 0.34,
      x + ca * lean, y + h, z + sa * lean
    );
    for (let k = 0; k < 5; k++) {
      normals.push(ca * 0.25, 0.94, sa * 0.25);
    }
    uvs.push(0, 0, 1, 0, 0, 0.55, 1, 0.55, 0.5, 1.0);
    colors.push(
      colRoot[0], colRoot[1], colRoot[2], 255,
      colRoot[0], colRoot[1], colRoot[2], 255,
      Math.round((colRoot[0] + colTip[0]) * 0.5), Math.round((colRoot[1] + colTip[1]) * 0.5), Math.round((colRoot[2] + colTip[2]) * 0.5), 255,
      Math.round((colRoot[0] + colTip[0]) * 0.5), Math.round((colRoot[1] + colTip[1]) * 0.5), Math.round((colRoot[2] + colTip[2]) * 0.5), 255,
      colTip[0], colTip[1], colTip[2], 255
    );
    indices.push(vOff, vOff + 1, vOff + 3, vOff, vOff + 3, vOff + 2);
    indices.push(vOff + 2, vOff + 3, vOff + 4);
    vOff += 5;
  }

  function addFlowerHead(fx, fy, fz, radius, petals, petalCol, centerCol, tiltX, tiltZ) {
    // Center disc (small octagon)
    const cIdx = vOff;
    positions.push(fx, fy + 0.008, fz);
    normals.push(tiltX * 0.3, 0.95, tiltZ * 0.3);
    uvs.push(0.5, 1.0);
    colors.push(centerCol[0], centerCol[1], centerCol[2], 255);
    vOff++;

    const cr = radius * 0.38;
    for (let i = 0; i < petals; i++) {
      const a = (i / petals) * Math.PI * 2;
      const dx = Math.cos(a), dz = Math.sin(a);
      positions.push(fx + dx * cr, fy + (dx * tiltX + dz * tiltZ) * cr, fz + dz * cr);
      normals.push(0, 1, 0);
      uvs.push(0.5, 0.95);
      colors.push(centerCol[0], centerCol[1], centerCol[2], 255);
      vOff++;
    }
    for (let i = 0; i < petals; i++) {
      const next = (i + 1) % petals;
      indices.push(cIdx, cIdx + 1 + i, cIdx + 1 + next);
    }

    // Petals radiating out
    for (let i = 0; i < petals; i++) {
      const a = (i / petals) * Math.PI * 2;
      const aL = a - 0.34, aR = a + 0.34;
      const p0x = fx + Math.cos(a) * cr * 0.7;
      const p0z = fz + Math.sin(a) * cr * 0.7;
      const p1x = fx + Math.cos(aL) * radius * 0.85;
      const p1z = fz + Math.sin(aL) * radius * 0.85;
      const p2x = fx + Math.cos(a) * radius * 1.12;
      const p2z = fz + Math.sin(a) * radius * 1.12;
      const p3x = fx + Math.cos(aR) * radius * 0.85;
      const p3z = fz + Math.sin(aR) * radius * 0.85;

      const pts = [
        [p0x, fy, p0z],
        [p1x, fy + 0.005 + (p1x - fx) * tiltX + (p1z - fz) * tiltZ, p1z],
        [p2x, fy + 0.008 + (p2x - fx) * tiltX + (p2z - fz) * tiltZ, p2z],
        [p3x, fy + 0.005 + (p3x - fx) * tiltX + (p3z - fz) * tiltZ, p3z],
      ];
      for (const pt of pts) {
        positions.push(pt[0], pt[1], pt[2]);
        normals.push(0, 1, 0);
        uvs.push(0.5, 1.0);
        colors.push(petalCol[0], petalCol[1], petalCol[2], 255);
      }
      indices.push(vOff, vOff + 1, vOff + 2, vOff, vOff + 2, vOff + 3);
      vOff += 4;
    }
  }

  for (const it of items) {
    const sc = it.scale || 1;
    if (it.type === 'tuft') {
      const blades = it.blades || 6;
      const rootCol = it.dark ? [64, 118, 44] : [86, 148, 52];
      const tipCol = it.dark ? [118, 178, 66] : [162, 214, 88];
      for (let b = 0; b < blades; b++) {
        const ang = rnd() * Math.PI * 2;
        const ox = (rnd() - 0.5) * 0.07 * sc;
        const oz = (rnd() - 0.5) * 0.07 * sc;
        const h = (0.11 + rnd() * 0.13) * sc;
        const w = (0.018 + rnd() * 0.014) * sc;
        const lean = (0.04 + rnd() * 0.07) * sc;
        addBlade(it.x + ox, it.y, it.z + oz, h, w, ang, lean, rootCol, tipCol);
      }
    } else if (it.type === 'fern') {
      // Broad leafy foreground shrub/fern blades
      const fronds = 8;
      for (let f = 0; f < fronds; f++) {
        const ang = (f / fronds) * Math.PI * 2 + rnd() * 0.4;
        const h = (0.20 + rnd() * 0.16) * sc;
        const w = (0.065 + rnd() * 0.03) * sc;
        const lean = (0.14 + rnd() * 0.10) * sc;
        addBlade(it.x, it.y, it.z, h, w, ang, lean, [54, 108, 42], [116, 176, 62]);
      }
    } else if (it.type === 'daisy' || it.type === 'blueflower' || it.type === 'yellowflower') {
      const stemH = (0.14 + rnd() * 0.10) * sc;
      const yaw = rnd() * Math.PI * 2;
      const lean = 0.04 * sc;
      addBlade(it.x, it.y, it.z, stemH, 0.012 * sc, yaw, lean, [72, 134, 46], [114, 174, 62]);
      const fx = it.x + Math.cos(yaw) * lean;
      const fz = it.z + Math.sin(yaw) * lean;
      const fy = it.y + stemH;

      if (it.type === 'daisy') {
        addFlowerHead(fx, fy, fz, 0.042 * sc, 7, [252, 250, 244], [244, 198, 52], 0.18, 0.25);
      } else if (it.type === 'blueflower') {
        addFlowerHead(fx, fy, fz, 0.032 * sc, 5, [132, 188, 245], [250, 224, 96], 0.15, 0.22);
      } else {
        addFlowerHead(fx, fy, fz, 0.036 * sc, 6, [252, 218, 66], [214, 134, 34], 0.12, 0.2);
      }
    }
  }

  return buildMesh(device, { positions, normals, uvs, colors, indices });
}

// 8. Full Taproot Carrot (shoulder + long tapered orange taproot + branching lateral rootlets)
export function createTaprootCarrotMesh(device) {
  const profile = [
    [0.001, -0.26],
    [0.007, -0.22],
    [0.014, -0.16],
    [0.025, -0.09],
    [0.039, -0.02],
    [0.056, 0.035],
    [0.062, 0.065],
    [0.052, 0.088],
    [0.024, 0.102],
    [0.003, 0.105],
  ];
  const taprootBody = createLatheMesh(device, profile, 18, (ang, v) => 1 + 0.04 * Math.sin(v * 32 + ang));

  // Lateral fine rootlets branching outward from taproot body
  const positions = [], uvs = [], indices = [];
  let vOff = 0;
  const rnd = seededRand(412);
  for (let i = 0; i < 14; i++) {
    const t = i / 13;
    const y0 = -0.03 - t * 0.18;
    const ang = i * 2.399 + rnd() * 0.4;
    const len = 0.055 + (1 - t) * 0.045;
    const r0 = 0.035 * (1 - t * 0.65);
    const ca = Math.cos(ang), sa = Math.sin(ang);
    const pts = [
      [ca * r0, y0, sa * r0],
      [ca * (r0 + len * 0.45), y0 - 0.015, sa * (r0 + len * 0.45)],
      [ca * (r0 + len), y0 - 0.038, sa * (r0 + len)],
    ];
    const perpX = -sa, perpZ = ca;
    for (let s = 0; s < 2; s++) {
      const p0 = pts[s], p1 = pts[s + 1];
      const w0 = 0.004 * (1 - s * 0.4), w1 = 0.004 * (1 - (s + 1) * 0.45);
      positions.push(
        p0[0] - perpX * w0, p0[1], p0[2] - perpZ * w0,
        p0[0] + perpX * w0, p0[1], p0[2] + perpZ * w0,
        p1[0] + perpX * w1, p1[1], p1[2] + perpZ * w1,
        p1[0] - perpX * w1, p1[1], p1[2] - perpZ * w1
      );
      uvs.push(0, 0, 1, 0, 1, 1, 0, 1);
      indices.push(vOff, vOff + 1, vOff + 2, vOff, vOff + 2, vOff + 3);
      vOff += 4;
    }
  }
  const lateralMesh = buildMesh(device, { positions, uvs, indices });
  return { taprootBody, lateralMesh };
}

// 9. Fibrous Root Bundle (for Green Onion & Rice Clump — "Rễ chùm")
export function createFibrousRootMesh(device, { count = 26, radius = 0.035, spread = 0.14, length = 0.21, seed = 61 } = {}) {
  const rnd = seededRand(seed);
  const positions = [], uvs = [], indices = [];
  let vOff = 0;

  for (let i = 0; i < count; i++) {
    const ang = (i / count) * Math.PI * 2 + (rnd() - 0.5) * 0.35;
    const tier = (i % 3) * 0.32 + 0.36;
    const startR = radius * (0.3 + rnd() * 0.7);
    const outR = startR + spread * tier * (0.65 + rnd() * 0.55);
    const depth = length * (0.72 + rnd() * 0.42);
    const ca = Math.cos(ang), sa = Math.sin(ang);
    const px = -sa, pz = ca;

    const pts = [
      [ca * startR, 0.0, sa * startR],
      [ca * (startR + (outR - startR) * 0.45), -depth * 0.36, sa * (startR + (outR - startR) * 0.45)],
      [ca * (outR * 0.92), -depth * 0.72, sa * (outR * 0.92)],
      [ca * outR + (rnd() - 0.5) * 0.03, -depth, sa * outR + (rnd() - 0.5) * 0.03],
    ];
    for (let s = 0; s < pts.length - 1; s++) {
      const p0 = pts[s], p1 = pts[s + 1];
      const w0 = 0.0055 * (1 - s * 0.22);
      const w1 = 0.0055 * (1 - (s + 1) * 0.26);
      positions.push(
        p0[0] - px * w0, p0[1], p0[2] - pz * w0,
        p0[0] + px * w0, p0[1], p0[2] + pz * w0,
        p1[0] + px * w1, p1[1], p1[2] + pz * w1,
        p1[0] - px * w1, p1[1], p1[2] - pz * w1
      );
      uvs.push(0, 0, 1, 0, 1, 1, 0, 1);
      indices.push(vOff, vOff + 1, vOff + 2, vOff, vOff + 2, vOff + 3);
      vOff += 4;
    }
  }
  return buildMesh(device, { positions, uvs, indices });
}

// 10. Green Onion Bulb + Hollow Tubular Stalks
export function createGreenOnionParts(device, seed = 71) {
  const bulbMesh = createLatheMesh(device, [
    [0.002, -0.01],
    [0.032, 0.01],
    [0.036, 0.045],
    [0.024, 0.095],
    [0.018, 0.135],
    [0.004, 0.145],
  ], 16);

  const rnd = seededRand(seed);
  const positions = [], normals = [], colors = [], indices = [];
  let vOff = 0;
  const stalks = 7;
  for (let i = 0; i < stalks; i++) {
    const ang = (i / stalks) * Math.PI * 2 + rnd() * 0.4;
    const h = 0.26 + rnd() * 0.14;
    const lean = 0.05 + rnd() * 0.08;
    const ca = Math.cos(ang), sa = Math.sin(ang);
    const px = -sa, pz = ca;
    const r0 = 0.012, r1 = 0.004;
    const pts = [
      [ca * 0.01, 0.10, sa * 0.01],
      [ca * (0.01 + lean * 0.4), 0.10 + h * 0.52, sa * (0.01 + lean * 0.4)],
      [ca * (0.01 + lean), 0.10 + h, sa * (0.01 + lean)],
    ];
    for (let s = 0; s < 2; s++) {
      const p0 = pts[s], p1 = pts[s + 1];
      const w0 = s === 0 ? r0 : r0 * 0.65;
      const w1 = s === 0 ? r0 * 0.65 : r1;
      positions.push(
        p0[0] - px * w0, p0[1], p0[2] - pz * w0,
        p0[0] + px * w0, p0[1], p0[2] + pz * w0,
        p1[0] + px * w1, p1[1], p1[2] + pz * w1,
        p1[0] - px * w1, p1[1], p1[2] - pz * w1
      );
      for (let q = 0; q < 4; q++) {
        normals.push(ca * 0.4, 0.85, sa * 0.4);
        colors.push(q < 2 && s === 0 ? 185 : 88, q < 2 && s === 0 ? 225 : 186, 62, 255);
      }
      indices.push(vOff, vOff + 1, vOff + 2, vOff, vOff + 2, vOff + 3);
      vOff += 4;
    }
  }
  const stalksMesh = buildMesh(device, { positions, normals, colors, indices });
  const rootsMesh = createFibrousRootMesh(device, { count: 24, radius: 0.028, spread: 0.12, length: 0.20, seed: seed + 9 });
  return { bulbMesh, stalksMesh, rootsMesh };
}

// 11. Pomelo Sapling Parts (woody taproot + brown stem + glossy oval citrus leaves)
export function createPomeloSaplingParts(device, seed = 81) {
  const stemAndTaproot = createBranchTubeMesh(
    device,
    [
      [0.0, -0.25, 0.0],
      [0.01, -0.14, 0.0],
      [-0.01, -0.02, 0.0],
      [0.0, 0.12, 0.0],
      [0.02, 0.26, 0.01],
      [-0.01, 0.38, 0.0],
    ],
    [0.005, 0.014, 0.026, 0.022, 0.015, 0.009],
    10
  );
  const sideRoots = createFibrousRootMesh(device, { count: 8, radius: 0.015, spread: 0.09, length: 0.14, seed: seed + 3 });

  const rnd = seededRand(seed);
  const positions = [], normals = [], colors = [], indices = [];
  let vOff = 0;
  for (let i = 0; i < 12; i++) {
    const ang = i * 2.399 + rnd() * 0.3;
    const h = 0.18 + (i / 11) * 0.20;
    const ca = Math.cos(ang), sa = Math.sin(ang);
    const px = -sa, pz = ca;
    const len = 0.095 + rnd() * 0.04;
    const wid = 0.036;
    const p0 = [0, h, 0];
    const p1 = [ca * len * 0.5 + px * wid, h + 0.03, sa * len * 0.5 + pz * wid];
    const p2 = [ca * len, h + 0.01, sa * len];
    const p3 = [ca * len * 0.5 - px * wid, h + 0.03, sa * len * 0.5 - pz * wid];
    for (const pt of [p0, p1, p2, p3]) {
      positions.push(pt[0], pt[1], pt[2]);
      normals.push(ca * 0.2, 0.96, sa * 0.2);
      colors.push(64, 154, 48, 255);
    }
    indices.push(vOff, vOff + 1, vOff + 2, vOff, vOff + 2, vOff + 3);
    vOff += 4;
  }
  const leavesMesh = buildMesh(device, { positions, normals, colors, indices });
  return { stemAndTaproot, sideRoots, leavesMesh };
}

// 12. Rice Clump Parts (slender green blades + golden grain panicles + dense fibrous roots)
export function createRiceClumpParts(device, seed = 91) {
  const rnd = seededRand(seed);
  const positions = [], normals = [], colors = [], indices = [];
  let vOff = 0;
  for (let i = 0; i < 10; i++) {
    const ang = (i / 10) * Math.PI * 2 + rnd() * 0.3;
    const ca = Math.cos(ang), sa = Math.sin(ang);
    const px = -sa, pz = ca;
    const h = 0.28 + rnd() * 0.12;
    const lean = 0.12 + rnd() * 0.08;
    const isGrain = i % 2 === 0;
    const p0 = [ca * 0.01, 0.0, sa * 0.01];
    const p1 = [ca * lean * 0.45, h * 0.6, sa * lean * 0.45];
    const p2 = [ca * lean, h * 0.92, sa * lean];
    const w = 0.011;
    positions.push(
      p0[0] - px * w, p0[1], p0[2] - pz * w,
      p0[0] + px * w, p0[1], p0[2] + pz * w,
      p1[0] + px * w * 0.8, p1[1], p1[2] + pz * w * 0.8,
      p1[0] - px * w * 0.8, p1[1], p1[2] - pz * w * 0.8,
      p2[0], p2[1], p2[2]
    );
    for (let k = 0; k < 5; k++) {
      normals.push(0, 1, 0);
      colors.push(isGrain && k >= 2 ? 236 : 96, isGrain && k >= 2 ? 196 : 178, isGrain && k >= 2 ? 58 : 54, 255);
    }
    indices.push(vOff, vOff + 1, vOff + 2, vOff, vOff + 2, vOff + 3, vOff + 3, vOff + 2, vOff + 4);
    vOff += 5;
  }
  const bladesMesh = buildMesh(device, { positions, normals, colors, indices });
  const rootsMesh = createFibrousRootMesh(device, { count: 28, radius: 0.032, spread: 0.13, length: 0.19, seed: seed + 5 });
  return { bladesMesh, rootsMesh };
}

// 13. Hollow Open-Top Wicker Basket (double-walled lathe so plants drop neatly inside)
export function createWickerBasketMesh(device, rBot = 0.22, rTop = 0.30, height = 0.26) {
  const thick = 0.022;
  const profile = [
    [0.001, 0.0],
    [rBot, 0.0],
    [rBot + (rTop - rBot) * 0.45, height * 0.45],
    [rTop, height],
    [rTop + 0.014, height + 0.015],
    [rTop - thick * 0.6, height + 0.015],
    [rTop - thick, height - 0.01],
    [rBot - thick, 0.03],
    [0.001, 0.03],
  ];
  return createLatheMesh(device, profile, 28);
}

// 14. Cute Curved Pink Earthworm for Underground Scene
export function createEarthwormMesh(device) {
  const pts = [
    [-0.14, 0.0, 0.0],
    [-0.07, 0.025, 0.02],
    [0.0, 0.0, -0.01],
    [0.07, -0.02, -0.02],
    [0.14, 0.01, 0.01],
  ];
  return createBranchTubeMesh(device, pts, [0.011, 0.018, 0.020, 0.018, 0.010], 8);
}
