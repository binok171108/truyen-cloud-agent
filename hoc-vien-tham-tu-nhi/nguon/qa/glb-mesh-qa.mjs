// Pipeline v5 — Zero-Dependency GLB & Runtime Geometry Sculpt QA Gate
// Detects primitive-kitbash slop (cubes, UV-spheres, cylinders, cones, capsules, beveled/subsurfed boxes),
// Boolean-cube flat shading, floating detached parts, missing skin rigs, and flat untextured materials.
// Usage:
//   node qa/glb-mesh-qa.mjs <model.glb> --kind character|prop [--turntable out.png] [--browser auto|webkit]
import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import crypto from 'node:crypto';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';

const STAMP_ALPHA = '23456789ABCDEFGHJKLMNPQRSTUVWXYZ';
function generateVisualStamp() {
  const bytes = crypto.randomBytes(6);
  let code = 'QA-';
  for (let i = 0; i < 6; i++) code += STAMP_ALPHA[bytes[i] % STAMP_ALPHA.length];
  const salt = crypto.randomBytes(8).toString('hex');
  const hash = crypto.createHash('sha256').update(`${salt}:${code}`).digest('hex');
  return { code, salt, hash };
}

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const STORY_KIT_ROOT = path.resolve(__dirname, '..');

function jacobiEigen3x3(cov) {
  // Symmetric 3x3 covariance matrix -> orthonormal eigenvector columns e0, e1, e2
  const A = [
    [cov[0], cov[1], cov[2]],
    [cov[1], cov[3], cov[4]],
    [cov[2], cov[4], cov[5]],
  ];
  const V = [
    [1, 0, 0],
    [0, 1, 0],
    [0, 0, 1],
  ];
  for (let iter = 0; iter < 24; iter++) {
    let p = 0, q = 1, maxOff = Math.abs(A[0][1]);
    if (Math.abs(A[0][2]) > maxOff) { p = 0; q = 2; maxOff = Math.abs(A[0][2]); }
    if (Math.abs(A[1][2]) > maxOff) { p = 1; q = 2; maxOff = Math.abs(A[1][2]); }
    if (maxOff < 1e-12) break;
    const app = A[p][p], aqq = A[q][q], apq = A[p][q];
    const tau = (aqq - app) / (2 * apq);
    const t = tau >= 0 ? 1 / (tau + Math.sqrt(1 + tau * tau)) : -1 / (-tau + Math.sqrt(1 + tau * tau));
    const c = 1 / Math.sqrt(1 + t * t);
    const s = t * c;
    A[p][p] = app - t * apq;
    A[q][q] = aqq + t * apq;
    A[p][q] = A[q][p] = 0;
    const r = 3 - p - q;
    const arp = A[r][p], arq = A[r][q];
    A[r][p] = A[p][r] = c * arp - s * arq;
    A[r][q] = A[q][r] = s * arp + c * arq;
    for (let i = 0; i < 3; i++) {
      const vip = V[i][p], viq = V[i][q];
      V[i][p] = c * vip - s * viq;
      V[i][q] = s * vip + c * viq;
    }
  }
  return [
    [V[0][0], V[1][0], V[2][0]],
    [V[0][1], V[1][1], V[2][1]],
    [V[0][2], V[1][2], V[2][2]],
  ];
}

function dot3(a, b) {
  return a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
}

function aabbGap(a, b) {
  const dx = Math.max(0, a.min[0] - b.max[0], b.min[0] - a.max[0]);
  const dy = Math.max(0, a.min[1] - b.max[1], b.min[1] - a.max[1]);
  const dz = Math.max(0, a.min[2] - b.max[2], b.min[2] - a.max[2]);
  return Math.hypot(dx, dy, dz);
}

function classifyComponent(cpts) {
  const n = cpts.length;
  let mx = 0, my = 0, mz = 0;
  for (let i = 0; i < n; i++) {
    mx += cpts[i][0]; my += cpts[i][1]; mz += cpts[i][2];
  }
  mx /= n; my /= n; mz /= n;

  // Covariance matrix (rotation-invariant PCA basis)
  let cxx = 0, cxy = 0, cxz = 0, cyy = 0, cyz = 0, czz = 0;
  for (let i = 0; i < n; i++) {
    const dx = cpts[i][0] - mx, dy = cpts[i][1] - my, dz = cpts[i][2] - mz;
    cxx += dx * dx; cxy += dx * dy; cxz += dx * dz;
    cyy += dy * dy; cyz += dy * dz; czz += dz * dz;
  }
  const basis = jacobiEigen3x3([cxx / n, cxy / n, cxz / n, cyy / n, cyz / n, czz / n]);

  // Project onto PCA axes & compute OBB midpoint + half-extents
  const mins = [Infinity, Infinity, Infinity];
  const maxs = [-Infinity, -Infinity, -Infinity];
  const proj = new Array(n);
  for (let i = 0; i < n; i++) {
    const d = [cpts[i][0] - mx, cpts[i][1] - my, cpts[i][2] - mz];
    const p0 = dot3(d, basis[0]);
    const p1 = dot3(d, basis[1]);
    const p2 = dot3(d, basis[2]);
    proj[i] = [p0, p1, p2];
    if (p0 < mins[0]) mins[0] = p0; if (p0 > maxs[0]) maxs[0] = p0;
    if (p1 < mins[1]) mins[1] = p1; if (p1 > maxs[1]) maxs[1] = p1;
    if (p2 < mins[2]) mins[2] = p2; if (p2 > maxs[2]) maxs[2] = p2;
  }
  const mids = [(mins[0] + maxs[0]) * 0.5, (mins[1] + maxs[1]) * 0.5, (mins[2] + maxs[2]) * 0.5];
  const exts = [
    Math.max(1e-5, (maxs[0] - mins[0]) * 0.5),
    Math.max(1e-5, (maxs[1] - mins[1]) * 0.5),
    Math.max(1e-5, (maxs[2] - mins[2]) * 0.5),
  ];

  // Normalized [-1, 1]^3 coordinates + raw centered coordinates for capsule test
  let boxSum = 0, ellSum = 0, super4 = 0, super6 = 0, super8 = 0;
  const normPts = new Array(n);
  const rawPts = new Array(n);
  for (let i = 0; i < n; i++) {
    const rx = proj[i][0] - mids[0];
    const ry = proj[i][1] - mids[1];
    const rz = proj[i][2] - mids[2];
    rawPts[i] = [rx, ry, rz];
    const u = rx / exts[0], v = ry / exts[1], w = rz / exts[2];
    normPts[i] = [u, v, w];
    const au = Math.abs(u), av = Math.abs(v), aw = Math.abs(w);
    boxSum += Math.abs(Math.max(au, av, aw) - 1);
    ellSum += Math.abs(Math.sqrt(u * u + v * v + w * w) - 1);
    super4 += Math.abs(Math.pow(au ** 4 + av ** 4 + aw ** 4, 0.25) - 1);
    super6 += Math.abs(Math.pow(au ** 6 + av ** 6 + aw ** 6, 1 / 6) - 1);
    super8 += Math.abs(Math.pow(au ** 8 + av ** 8 + aw ** 8, 1 / 8) - 1);
  }
  const boxErr = boxSum / n;
  const ellErr = ellSum / n;
  const superErr = Math.min(super4, super6, super8) / n;

  // Cylinder, Cone/Frustum, Capsule along each PCA axis
  let cylErr = Infinity, coneErr = Infinity, capErr = Infinity;
  for (let ax = 0; ax < 3; ax++) {
    const b = (ax + 1) % 3;
    const c = (ax + 2) % 3;
    let cSum = 0;
    const sidePts = [];
    let capSum = 0;
    const rad = (exts[b] + exts[c]) * 0.5;
    const halfSeg = Math.max(0, exts[ax] - rad);
    for (let i = 0; i < n; i++) {
      const np = normPts[i];
      const av = Math.abs(np[ax]);
      const rv = Math.hypot(np[b], np[c]);
      cSum += Math.min(Math.abs(av - 1), Math.abs(rv - 1));
      if (av < 0.94 && rv > 0.02) sidePts.push([np[ax], rv]);

      // Capsule in centered PCA metric space
      const rp = rawPts[i];
      const clampedA = Math.max(-halfSeg, Math.min(halfSeg, rp[ax]));
      const da = rp[ax] - clampedA;
      const dist = Math.sqrt(da * da + rp[b] * rp[b] + rp[c] * rp[c]);
      capSum += Math.abs(dist - rad) / rad;
    }
    const ce = cSum / n;
    if (ce < cylErr) cylErr = ce;
    if (exts[ax] > rad * 1.15) {
      const kErr = capSum / n;
      if (kErr < capErr) capErr = kErr;
    }
    // Linear regression r(a) = m * a + k for cone / frustum
    if (sidePts.length >= 6) {
      let sa = 0, sr = 0, saa = 0, sar = 0;
      for (const [aVal, rVal] of sidePts) { sa += aVal; sr += rVal; saa += aVal * aVal; sar += aVal * rVal; }
      const denom = sidePts.length * saa - sa * sa;
      if (Math.abs(denom) > 1e-6) {
        const slope = (sidePts.length * sar - sa * sr) / denom;
        const intercept = (sr - slope * sa) / sidePts.length;
        // Require non-trivial taper so cylinders don't double-count
        if (Math.abs(slope) > 0.12) {
          let errSum = 0;
          for (const [aVal, rVal] of sidePts) {
            errSum += Math.abs(rVal - (slope * aVal + intercept));
          }
          const kErr = errSum / sidePts.length;
          if (kErr < coneErr) coneErr = kErr;
        }
      }
    }
  }

  let matched = null;
  if (boxErr < 0.020) matched = 'box';
  else if (ellErr < 0.020) matched = 'ellipsoid';
  else if (cylErr < 0.025) matched = 'cylinder';
  else if (coneErr < 0.025) matched = 'cone';
  else if (capErr < 0.022) matched = 'capsule';
  else if (superErr < 0.025) matched = 'superellipsoid';

  return { matched, boxErr, ellErr, cylErr, coneErr, capErr, superErr };
}

export function auditGeometryData(positions, indices, normals, opts = {}) {
  const kind = opts.kind || 'prop';
  const name = opts.name || 'mesh';
  const isChar = kind === 'character';
  const maxPrimAreaPct = opts.maxPrimAreaPct ?? (isChar ? 10 : 15);
  const maxFlatShadedPct = opts.maxFlatShadedPct ?? (isChar ? 20 : 30);
  const maxDominantNormalPct = opts.maxDominantNormalPct ?? (isChar ? 68 : 72);
  const minTris = opts.minTris ?? (isChar ? 800 : 300);
  const maxDetachedGapLimit = opts.maxDetachedGapRatio ?? 0.035;

  const vertCount = Math.floor(positions.length / 3);
  const idx = indices && indices.length ? indices : Array.from({ length: vertCount }, (_, i) => i);
  const totalTris = Math.floor(idx.length / 3);
  const failures = [];

  if (vertCount === 0 || totalTris === 0) {
    return { pass: false, failures: [`Empty geometry on "${name}"`], metrics: { totalTris: 0 } };
  }

  let gMinX = Infinity, gMinY = Infinity, gMinZ = Infinity;
  let gMaxX = -Infinity, gMaxY = -Infinity, gMaxZ = -Infinity;
  for (let i = 0; i < vertCount; i++) {
    const x = positions[i * 3], y = positions[i * 3 + 1], z = positions[i * 3 + 2];
    if (x < gMinX) gMinX = x; if (x > gMaxX) gMaxX = x;
    if (y < gMinY) gMinY = y; if (y > gMaxY) gMaxY = y;
    if (z < gMinZ) gMinZ = z; if (z > gMaxZ) gMaxZ = z;
  }
  const height = Math.max(1e-4, gMaxY - gMinY);
  const diag = Math.max(1e-4, Math.hypot(gMaxX - gMinX, gMaxY - gMinY, gMaxZ - gMinZ));
  const invWeld = 1 / Math.max(1e-5, diag * 0.002);

  // Weld coincident vertices across UV/material seams
  const keyToWeld = new Map();
  const weldPts = [];
  const origToWeld = new Int32Array(vertCount);
  for (let i = 0; i < vertCount; i++) {
    const x = positions[i * 3], y = positions[i * 3 + 1], z = positions[i * 3 + 2];
    const key = `${Math.round(x * invWeld)},${Math.round(y * invWeld)},${Math.round(z * invWeld)}`;
    let id = keyToWeld.get(key);
    if (id === undefined) {
      id = weldPts.length;
      keyToWeld.set(key, id);
      weldPts.push([x, y, z]);
    }
    origToWeld[i] = id;
  }

  // Union-Find connected components
  const parent = new Int32Array(weldPts.length);
  for (let i = 0; i < parent.length; i++) parent[i] = i;
  function find(x) {
    while (parent[x] !== x) {
      parent[x] = parent[parent[x]];
      x = parent[x];
    }
    return x;
  }
  function union(a, b) {
    const ra = find(a), rb = find(b);
    if (ra !== rb) parent[rb] = ra;
  }

  let flatTris = 0;
  let totalArea = 0;
  const normalBins = new Map();
  const hasNorms = normals && normals.length >= positions.length;

  for (let t = 0; t < totalTris; t++) {
    const ia = idx[t * 3], ib = idx[t * 3 + 1], ic = idx[t * 3 + 2];
    union(origToWeld[ia], origToWeld[ib]);
    union(origToWeld[ib], origToWeld[ic]);

    const ax = positions[ia * 3], ay = positions[ia * 3 + 1], az = positions[ia * 3 + 2];
    const bx = positions[ib * 3], by = positions[ib * 3 + 1], bz = positions[ib * 3 + 2];
    const cx = positions[ic * 3], cy = positions[ic * 3 + 1], cz = positions[ic * 3 + 2];
    const ux = bx - ax, uy = by - ay, uz = bz - az;
    const vx = cx - ax, vy = cy - ay, vz = cz - az;
    const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
    const len = Math.hypot(nx, ny, nz);
    const area = 0.5 * len;
    totalArea += area;
    if (len > 1e-10) {
      const bKey = `${Math.round((nx / len) * 4)},${Math.round((ny / len) * 4)},${Math.round((nz / len) * 4)}`;
      normalBins.set(bKey, (normalBins.get(bKey) || 0) + area);
    }
    if (hasNorms) {
      const nax = normals[ia * 3], nay = normals[ia * 3 + 1], naz = normals[ia * 3 + 2];
      const nbx = normals[ib * 3], nby = normals[ib * 3 + 1], nbz = normals[ib * 3 + 2];
      const ncx = normals[ic * 3], ncy = normals[ic * 3 + 1], ncz = normals[ic * 3 + 2];
      if (nax * nbx + nay * nby + naz * nbz > 0.9995 && nax * ncx + nay * ncy + naz * ncz > 0.9995) {
        flatTris++;
      }
    }
  }

  const compVerts = new Map();
  const compBoxes = new Map();
  for (let i = 0; i < weldPts.length; i++) {
    const r = find(i);
    let arr = compVerts.get(r);
    if (!arr) {
      arr = [];
      compVerts.set(r, arr);
      compBoxes.set(r, { min: [Infinity, Infinity, Infinity], max: [-Infinity, -Infinity, -Infinity] });
    }
    const p = weldPts[i];
    arr.push(p);
    const bb = compBoxes.get(r);
    if (p[0] < bb.min[0]) bb.min[0] = p[0]; if (p[0] > bb.max[0]) bb.max[0] = p[0];
    if (p[1] < bb.min[1]) bb.min[1] = p[1]; if (p[1] > bb.max[1]) bb.max[1] = p[1];
    if (p[2] < bb.min[2]) bb.min[2] = p[2]; if (p[2] > bb.max[2]) bb.max[2] = p[2];
  }

  const compTris = new Map();
  const compArea = new Map();
  for (let t = 0; t < totalTris; t++) {
    const ia = idx[t * 3], ib = idx[t * 3 + 1], ic = idx[t * 3 + 2];
    const r = find(origToWeld[ia]);
    compTris.set(r, (compTris.get(r) || 0) + 1);
    const ax = positions[ia * 3], ay = positions[ia * 3 + 1], az = positions[ia * 3 + 2];
    const ux = positions[ib * 3] - ax, uy = positions[ib * 3 + 1] - ay, uz = positions[ib * 3 + 2] - az;
    const vx = positions[ic * 3] - ax, vy = positions[ic * 3 + 1] - ay, vz = positions[ic * 3 + 2] - az;
    const area = 0.5 * Math.hypot(uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx);
    compArea.set(r, (compArea.get(r) || 0) + area);
  }

  let primArea = 0;
  let primComponents = 0;
  const matchedKinds = [];
  const sigBoxes = [];
  for (const [cid, cpts] of compVerts.entries()) {
    const nt = compTris.get(cid) || 0;
    const ca = compArea.get(cid) || 0;
    if (nt < 4 || cpts.length < 4) continue;
    const apct = (100 * ca) / Math.max(1e-9, totalArea);
    if (apct >= 0.5) sigBoxes.push(compBoxes.get(cid));
    const res = classifyComponent(cpts);
    if (res.matched) {
      primArea += ca;
      primComponents++;
      matchedKinds.push(`${res.matched}(${apct.toFixed(1)}%)`);
    }
  }

  let maxDetachedGap = 0;
  if (sigBoxes.length >= 2) {
    for (let i = 0; i < sigBoxes.length; i++) {
      let nearest = Infinity;
      for (let j = 0; j < sigBoxes.length; j++) {
        if (i === j) continue;
        const g = aabbGap(sigBoxes[i], sigBoxes[j]);
        if (g < nearest) nearest = g;
      }
      if (nearest > maxDetachedGap) maxDetachedGap = nearest;
    }
  }

  const primLikeAreaPct = Number(((100 * primArea) / Math.max(1e-9, totalArea)).toFixed(1));
  const flatShadedPct = Number(((100 * flatTris) / Math.max(1, totalTris)).toFixed(1));
  const sortedBins = Array.from(normalBins.values()).sort((a, b) => b - a);
  const top6Area = sortedBins.slice(0, 6).reduce((s, v) => s + v, 0);
  const dominantNormalPct = Number(((100 * top6Area) / Math.max(1e-9, totalArea)).toFixed(1));
  const maxDetachedGapRatio = Number((maxDetachedGap / height).toFixed(4));

  if (primLikeAreaPct > maxPrimAreaPct) {
    failures.push(`PRIM_AREA_EXCEEDED: "${name}" has ${primLikeAreaPct}% primitive-shaped surface area (> ${maxPrimAreaPct}%; matched=${matchedKinds.slice(0, 6).join(', ')})`);
  }
  if (flatShadedPct > maxFlatShadedPct) {
    failures.push(`FLAT_SHADING_HIGH: "${name}" has ${flatShadedPct}% flat-shaded triangles (> ${maxFlatShadedPct}%)`);
  }
  if (dominantNormalPct > maxDominantNormalPct) {
    failures.push(`LOW_NORMAL_ENTROPY: "${name}" concentrates ${dominantNormalPct}% area in <= 6 normal directions (> ${maxDominantNormalPct}% — looks like Booleaned boxes)`);
  }
  if (totalTris < minTris) {
    failures.push(`LOW_POLY_TRIS: "${name}" has only ${totalTris} tris (< ${minTris})`);
  }
  if (maxDetachedGapRatio > maxDetachedGapLimit) {
    failures.push(`DETACHED_PART_GAP: "${name}" has floating detached component gap ratio ${maxDetachedGapRatio} (> 0.035 of model height)`);
  }
  if (isChar && opts.hasSkin === false) {
    failures.push(`MISSING_SKIN_RIG: Character "${name}" lacks glTF skin/rig (skins=0)`);
  }
  if (isChar && opts.hasSkin === true && Array.isArray(opts.jointNames) && opts.jointNames.length >= 4) {
    const counts = opts.jointVertCounts || {};
    const totalW = Math.max(1, opts.totalWeightedVerts || 0);
    const coreJoints = ['spine', 'head', 'armA', 'armB', 'legA', 'legB'];
    const missingCore = coreJoints.filter((j) => !opts.jointNames.includes(j));
    if (missingCore.length > 0) {
      failures.push(`MISSING_CORE_JOINTS: Character "${name}" missing core joints: ${missingCore.join(', ')}`);
    } else {
      for (const arm of ['armA', 'armB']) {
        const c = counts[arm] || 0;
        const pct = (100 * c) / totalW;
        if (c < 90 || pct < 1.5) {
          failures.push(`WEAK_ARM_SKINNING: Character "${name}" joint "${arm}" binds only ${c} verts (${pct.toFixed(1)}% < min 90 verts & 1.5%) — arms will look frozen/stubby!`);
        }
      }
      for (const body of ['head', 'spine']) {
        const c = counts[body] || 0;
        const pct = (100 * c) / totalW;
        if (pct < 5.0) {
          failures.push(`WEAK_BODY_SKINNING: Character "${name}" joint "${body}" binds only ${c} verts (${pct.toFixed(1)}% < min 5.0%)!`);
        }
      }
    }
  }
  if (!opts.skipSurfaceCheck && opts.hasTexture === false && opts.hasVaryingVertexColors === false) {
    if (opts.color0Stats) {
      failures.push(`COLOR0_MONOCHROME_OR_WASHED_OUT: "${name}" relies on COLOR_0 without UV texture and failed palette richness check (${JSON.stringify(opts.color0Stats)}; need var>0.04, sigBuckets>=${isChar ? 4 : 2}, maxBucket<=78%, washedWhite<=65%) — pack a UV PNG texture (hasTexture:true) instead of raw Blender COLOR_0!`);
    } else {
      failures.push(`NO_SURFACE_DETAIL: "${name}" has neither embedded image texture+UV nor varying vertex colors (COLOR_0)`);
    }
  }

  return {
    pass: failures.length === 0,
    failures,
    metrics: {
      name,
      kind,
      totalTris,
      components: compVerts.size,
      primComponents,
      primLikeAreaPct,
      flatShadedPct,
      dominantNormalPct,
      maxDetachedGapRatio,
      hasSkin: opts.hasSkin ?? null,
      jointVertCounts: opts.jointVertCounts || null,
      hasTexture: opts.hasTexture ?? null,
      hasVaryingVertexColors: opts.hasVaryingVertexColors ?? null,
      color0Stats: opts.color0Stats || null,
      surfaceHint: (!opts.hasTexture && opts.hasVaryingVertexColors) ? 'PREFER_PACKED_UV_TEXTURE_VERIFY_TURNTABLE' : null,
      matchedSample: matchedKinds.slice(0, 5),
    },
  };
}

// ---------- GLB Binary Parser + Scene-Graph World-Transform Flatten ----------
function mat4Identity() {
  return [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1];
}

function mat4Mul(a, b) {
  const out = new Array(16).fill(0);
  for (let col = 0; col < 4; col++) {
    for (let row = 0; row < 4; row++) {
      out[col * 4 + row] =
        a[0 * 4 + row] * b[col * 4 + 0] +
        a[1 * 4 + row] * b[col * 4 + 1] +
        a[2 * 4 + row] * b[col * 4 + 2] +
        a[3 * 4 + row] * b[col * 4 + 3];
    }
  }
  return out;
}

function nodeLocalMat(node) {
  if (node.matrix && node.matrix.length === 16) return node.matrix;
  const [tx, ty, tz] = node.translation || [0, 0, 0];
  const [qx, qy, qz, qw] = node.rotation || [0, 0, 0, 1];
  const [sx, sy, sz] = node.scale || [1, 1, 1];
  const x2 = qx + qx, y2 = qy + qy, z2 = qz + qz;
  const xx = qx * x2, xy = qx * y2, xz = qx * z2;
  const yy = qy * y2, yz = qy * z2, zz = qz * z2;
  const wx = qw * x2, wy = qw * y2, wz = qw * z2;
  return [
    (1 - (yy + zz)) * sx, (xy + wz) * sx, (xz - wy) * sx, 0,
    (xy - wz) * sy, (1 - (xx + zz)) * sy, (yz + wx) * sy, 0,
    (xz + wy) * sz, (yz - wx) * sz, (1 - (xx + yy)) * sz, 0,
    tx, ty, tz, 1,
  ];
}

function transformPos(m, x, y, z) {
  return [
    m[0] * x + m[4] * y + m[8] * z + m[12],
    m[1] * x + m[5] * y + m[9] * z + m[13],
    m[2] * x + m[6] * y + m[10] * z + m[14],
  ];
}

function transformDir(m, x, y, z) {
  const rx = m[0] * x + m[4] * y + m[8] * z;
  const ry = m[1] * x + m[5] * y + m[9] * z;
  const rz = m[2] * x + m[6] * y + m[10] * z;
  const l = Math.hypot(rx, ry, rz) || 1;
  return [rx / l, ry / l, rz / l];
}

export function auditGlbBuffer(buf, { kind = 'prop', fileName = 'model.glb' } = {}) {
  const ab = Buffer.isBuffer(buf) ? buf : Buffer.from(buf);
  if (ab.length < 20 || ab.readUInt32LE(0) !== 0x46546c67) {
    return { pass: false, failures: [`INVALID_GLB: "${fileName}" is not a valid binary glTF (.glb)`], metrics: { name: fileName } };
  }
  const jsonLen = ab.readUInt32LE(12);
  const gltf = JSON.parse(ab.subarray(20, 20 + jsonLen).toString('utf8'));
  const binOff = 20 + jsonLen;
  const binLen = binOff + 8 <= ab.length ? ab.readUInt32LE(binOff) : 0;
  const bin = ab.subarray(binOff + 8, binOff + 8 + binLen);

  const compRead = {
    5120: (off) => bin.readInt8(off),
    5121: (off) => bin.readUInt8(off),
    5122: (off) => bin.readInt16LE(off),
    5123: (off) => bin.readUInt16LE(off),
    5125: (off) => bin.readUInt32LE(off),
    5126: (off) => bin.readFloatLE(off),
  };
  const compSize = { 5120: 1, 5121: 1, 5122: 2, 5123: 2, 5125: 4, 5126: 4 };
  const typeLen = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4 };

  function readAccessor(accIdx) {
    const acc = gltf.accessors[accIdx];
    const bv = gltf.bufferViews[acc.bufferView];
    const off0 = (bv.byteOffset || 0) + (acc.byteOffset || 0);
    const nc = typeLen[acc.type];
    const sz = compSize[acc.componentType];
    const stride = bv.byteStride || nc * sz;
    const reader = compRead[acc.componentType];
    const scaleNorm = acc.normalized ? (acc.componentType === 5121 ? 1 / 255 : acc.componentType === 5123 ? 1 / 65535 : 1) : 1;
    const out = new Array(acc.count * nc);
    for (let i = 0; i < acc.count; i++) {
      const base = off0 + i * stride;
      for (let k = 0; k < nc; k++) out[i * nc + k] = reader(base + k * sz) * scaleNorm;
    }
    return { data: out, nc, count: acc.count };
  }

  const nodes = gltf.nodes || [];
  const meshes = gltf.meshes || [];
  const mats = gltf.materials || [];
  const images = gltf.images || [];
  const skins = gltf.skins || [];

  const positions = [];
  const normals = [];
  const indices = [];
  let hasUvAndTex = false;
  let vcSum = [0, 0, 0], vcSq = [0, 0, 0], vcCount = 0, vcWashedWhite = 0;
  const vcBuckets = new Map();

  const skinJoints = skins.length >= 1 && Array.isArray(skins[0].joints) ? skins[0].joints : [];
  const jointNames = skinJoints.map((ji) => nodes[ji]?.name || `joint_${ji}`);
  const jointVertCounts = {};
  for (const jn of jointNames) jointVertCounts[jn] = 0;
  let totalWeightedVerts = 0;

  function appendMesh(meshIdx, worldMat) {
    const mesh = meshes[meshIdx];
    if (!mesh) return;
    for (const pr of mesh.primitives || []) {
      const attrs = pr.attributes || {};
      if (attrs.POSITION === undefined) continue;
      const posAcc = readAccessor(attrs.POSITION);
      const nrmAcc = attrs.NORMAL !== undefined ? readAccessor(attrs.NORMAL) : null;
      const hasUv = attrs.TEXCOORD_0 !== undefined;
      const mat = pr.material !== undefined ? mats[pr.material] : null;
      const hasMatTex = Boolean(mat?.pbrMetallicRoughness?.baseColorTexture);
      if (hasUv && hasMatTex && images.length >= 1) hasUvAndTex = true;

      if (attrs.JOINTS_0 !== undefined && attrs.WEIGHTS_0 !== undefined && jointNames.length > 0) {
        const jAcc = readAccessor(attrs.JOINTS_0);
        const wAcc = readAccessor(attrs.WEIGHTS_0);
        const cnt = Math.min(jAcc.count, wAcc.count);
        totalWeightedVerts += cnt;
        for (let i = 0; i < cnt; i++) {
          for (let k = 0; k < 4; k++) {
            const w = wAcc.data[i * wAcc.nc + k];
            if (w > 0.25) {
              const ji = jAcc.data[i * jAcc.nc + k];
              const jn = jointNames[ji];
              if (jn !== undefined) jointVertCounts[jn] = (jointVertCounts[jn] || 0) + 1;
            }
          }
        }
      }

      if (attrs.COLOR_0 !== undefined) {
        const colAcc = readAccessor(attrs.COLOR_0);
        for (let i = 0; i < colAcc.count; i++) {
          const r = colAcc.data[i * colAcc.nc];
          const g = colAcc.data[i * colAcc.nc + 1];
          const b = colAcc.data[i * colAcc.nc + 2];
          vcSum[0] += r; vcSum[1] += g; vcSum[2] += b;
          vcSq[0] += r * r; vcSq[1] += g * g; vcSq[2] += b * b;
          if (r > 0.85 && g > 0.85 && b > 0.85) vcWashedWhite++;
          const bk = `${Math.min(4, Math.max(0, Math.floor(r * 5)))},${Math.min(4, Math.max(0, Math.floor(g * 5)))},${Math.min(4, Math.max(0, Math.floor(b * 5)))}`;
          vcBuckets.set(bk, (vcBuckets.get(bk) || 0) + 1);
          vcCount++;
        }
      }

      const vBase = positions.length / 3;
      for (let i = 0; i < posAcc.count; i++) {
        const wp = transformPos(worldMat, posAcc.data[i * 3], posAcc.data[i * 3 + 1], posAcc.data[i * 3 + 2]);
        positions.push(wp[0], wp[1], wp[2]);
        if (nrmAcc) {
          const wn = transformDir(worldMat, nrmAcc.data[i * 3], nrmAcc.data[i * 3 + 1], nrmAcc.data[i * 3 + 2]);
          normals.push(wn[0], wn[1], wn[2]);
        }
      }
      if (pr.indices !== undefined) {
        const ia = readAccessor(pr.indices);
        for (let i = 0; i < ia.count; i++) indices.push(vBase + ia.data[i]);
      } else {
        for (let i = 0; i < posAcc.count; i++) indices.push(vBase + i);
      }
    }
  }

  const visited = new Set();
  function walkNode(idx, parentMat) {
    if (visited.has(idx)) return;
    visited.add(idx);
    const n = nodes[idx];
    if (!n) return;
    const wm = mat4Mul(parentMat, nodeLocalMat(n));
    if (n.mesh !== undefined) appendMesh(n.mesh, wm);
    for (const ch of n.children || []) walkNode(ch, wm);
  }
  const scenes = gltf.scenes || [];
  const defaultScene = scenes[gltf.scene || 0];
  if (defaultScene?.nodes?.length) {
    for (const ni of defaultScene.nodes) walkNode(ni, mat4Identity());
  } else {
    for (let i = 0; i < meshes.length; i++) appendMesh(i, mat4Identity());
  }

  let hasVaryingVertexColors = false;
  let color0Stats = null;
  if (vcCount > 0) {
    const varR = vcSq[0] / vcCount - (vcSum[0] / vcCount) ** 2;
    const varG = vcSq[1] / vcCount - (vcSum[1] / vcCount) ** 2;
    const varB = vcSq[2] / vcCount - (vcSum[2] / vcCount) ** 2;
    const vcTotalVar = Number((varR + varG + varB).toFixed(4));
    let vcSigBuckets = 0;
    let maxBucketCount = 0;
    for (const c of vcBuckets.values()) {
      if (c > maxBucketCount) maxBucketCount = c;
      if ((100 * c) / vcCount >= 1.5) vcSigBuckets++;
    }
    const vcMaxBucketPct = Number(((100 * maxBucketCount) / vcCount).toFixed(1));
    const vcWashedWhitePct = Number(((100 * vcWashedWhite) / vcCount).toFixed(1));
    const minSigBuckets = kind === 'character' ? 4 : 2;
    color0Stats = { vcTotalVar, vcSigBuckets, vcMaxBucketPct, vcWashedWhitePct };
    hasVaryingVertexColors = vcTotalVar > 0.04 && vcSigBuckets >= minSigBuckets && vcMaxBucketPct <= 78 && vcWashedWhitePct <= 65;
  }

  return auditGeometryData(positions, indices, normals, {
    kind,
    name: fileName,
    hasTexture: hasUvAndTex,
    hasVaryingVertexColors,
    color0Stats,
    hasSkin: skins.length >= 1,
    jointNames,
    jointVertCounts: skins.length >= 1 ? jointVertCounts : null,
    totalWeightedVerts,
  });
}

export function auditGlbFile(filePath, opts = {}) {
  const buf = fs.readFileSync(filePath);
  return auditGlbBuffer(buf, { ...opts, fileName: path.basename(filePath) });
}

// ---------- Standalone & Reusable 4-Angle Turntable Renderer (Playwright + PlayCanvas) ----------
const TURNTABLE_HTML = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>
    html,body,canvas{margin:0;padding:0;width:100%;height:100%;overflow:hidden;background:#ebe5d8;}
  </style></head><body><canvas id="c"></canvas><script src="/pc.js"></script><script>
    const params = new URLSearchParams(location.search);
    const initYaw = Number(params.get('yaw') || 0);
    const canvas = document.getElementById('c');
    const app = new pc.Application(canvas, { graphicsDeviceOptions: { preserveDrawingBuffer: true, antialias: true } });
    app.setCanvasFillMode(pc.FILLMODE_FILL_WINDOW);
    app.setCanvasResolution(pc.RESOLUTION_AUTO);
    app.scene.ambientLight = new pc.Color(0.55, 0.53, 0.50);
    app.scene.exposure = 1.1;

    const key = new pc.Entity('Key');
    key.addComponent('light', { type: 'directional', color: new pc.Color(1, 0.96, 0.88), intensity: 1.45, castShadows: false });
    key.setLocalEulerAngles(48, 35, 0);
    app.root.addChild(key);
    const fill = new pc.Entity('Fill');
    fill.addComponent('light', { type: 'directional', color: new pc.Color(0.84, 0.90, 1.0), intensity: 0.65, castShadows: false });
    fill.setLocalEulerAngles(25, -145, 0);
    app.root.addChild(fill);

    const cam = new pc.Entity('Cam');
    cam.addComponent('camera', { clearColor: new pc.Color(0.92, 0.89, 0.84), fov: 36, nearClip: 0.02, farClip: 100 });
    app.root.addChild(cam);

    let center = new pc.Vec3(0, 0.2, 0), dist = 1.2;
    window.__ready = false;
    window.__setView = (yawDeg, pitchDeg = 12) => {
      const y = yawDeg * Math.PI / 180, p = pitchDeg * Math.PI / 180;
      cam.setPosition(
        center.x + Math.sin(y) * Math.cos(p) * dist,
        center.y + Math.sin(p) * dist,
        center.z + Math.cos(y) * Math.cos(p) * dist
      );
      cam.lookAt(center);
      app.root.syncHierarchy();
      app.render();
    };

    app.assets.loadFromUrl('/model.glb', 'container', (err, asset) => {
      if (err) { console.error(err); window.__ready = 'err'; return; }
      const inst = asset.resource.instantiateRenderEntity();
      app.root.addChild(inst);
      inst.findComponents('render').forEach(rc => rc.meshInstances.forEach(mi => {
        const m = mi.material; if (!m) return;
        const nm = m.name || '';
        if (nm.includes('Outline')) {
          m.useLighting = false;
          m.diffuse = new pc.Color(0, 0, 0);
          m.emissive = new pc.Color().fromString('#3d291e');
          m.update();
          return;
        }
        m.useMetalness = false; m.metalness = 0; m.glossInvert = false; m.gloss = 0.08; m.shininess = 6;
        m.glossMap = null; m.metalnessMap = null; m.clearCoat = 0;
        m.specular = new pc.Color(0.08, 0.07, 0.05);
        if (m.diffuseMap) {
          m.diffuseMap.anisotropy = 8;
          m.emissiveMap = m.diffuseMap;
          m.emissive = new pc.Color(0.20, 0.19, 0.17);
        } else if (m.diffuse) {
          m.emissive = new pc.Color(m.diffuse.r * 0.20, m.diffuse.g * 0.19, m.diffuse.b * 0.17);
        }
        m.update();
      }));
      const box = new pc.BoundingBox(); let first = true;
      inst.findComponents('render').forEach(rc => rc.meshInstances.forEach(mi => {
        if (first) { box.copy(mi.aabb); first = false; } else box.add(mi.aabb);
      }));
      center = box.center.clone();
      const maxDim = Math.max(box.halfExtents.x, box.halfExtents.y, box.halfExtents.z) * 2;
      dist = Math.max(0.25, maxDim * 2.15);
      window.__setView(initYaw, 12);
      app.start();
      requestAnimationFrame(() => requestAnimationFrame(() => { window.__ready = true; }));
    });
  </script></body></html>`;

export async function renderGlbTurntableTile(browser, glbBuf, fileName = 'model.glb') {
  const ab = Buffer.isBuffer(glbBuf) ? glbBuf : Buffer.from(glbBuf);
  const pcPath = path.join(STORY_KIT_ROOT, 'vendor', 'playcanvas.min.js');
  const srv = http.createServer((req, res) => {
    const u = (req.url || '/').split('?')[0];
    if (u === '/pc.js') { res.writeHead(200, { 'Content-Type': 'application/javascript' }); fs.createReadStream(pcPath).pipe(res); }
    else if (u === '/model.glb') { res.writeHead(200, { 'Content-Type': 'model/gltf-binary', 'Content-Length': ab.length }); res.end(ab); }
    else { res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); res.end(TURNTABLE_HTML); }
  });
  await new Promise((r) => srv.listen(0, '127.0.0.1', r));
  const port = srv.address().port;
  try {
    const shots = [];
    for (const yaw of [0, 45, 90, 180]) {
      const ctx = await browser.newContext({ viewport: { width: 512, height: 512 } });
      const page = await ctx.newPage();
      await page.goto(`http://127.0.0.1:${port}/?yaw=${yaw}`, { waitUntil: 'networkidle', timeout: 30000 });
      await page.waitForFunction(() => window.__ready === true || window.__ready === 'err', { timeout: 25000 });
      shots.push(await page.screenshot());
      await ctx.close();
    }
    const sCtx = await browser.newContext({ viewport: { width: 1024, height: 1024 } });
    const sPage = await sCtx.newPage();
    const urls = shots.map((b) => 'data:image/png;base64,' + b.toString('base64'));
    const dataUrl = await sPage.evaluate(async ({ uList, labelName }) => {
      document.body.style.margin = '0';
      document.body.style.overflow = 'hidden';
      const c = document.createElement('canvas'); c.width = 1024; c.height = 1024; c.style.display = 'block';
      document.body.appendChild(c);
      const ctx2 = c.getContext('2d');
      ctx2.fillStyle = '#141812';
      ctx2.fillRect(0, 0, 1024, 1024);
      const labels = ['Front (0°)', '3/4 (45°)', 'Side (90°)', 'Back (180°)'];
      for (let i = 0; i < uList.length; i++) {
        const im = new Image();
        await new Promise((r) => { im.onload = r; im.onerror = r; im.src = uList[i]; });
        const dx = (i % 2) * 512, dy = Math.floor(i / 2) * 512;
        ctx2.drawImage(im, dx, dy, 512, 512);
        ctx2.fillStyle = 'rgba(20,24,18,0.78)';
        ctx2.fillRect(dx + 12, dy + 42, 126, 28);
        ctx2.fillStyle = '#f6ecd2';
        ctx2.font = 'bold 14px sans-serif';
        ctx2.fillText(labels[i], dx + 22, dy + 61);
      }
      ctx2.strokeStyle = '#141812';
      ctx2.lineWidth = 2;
      ctx2.beginPath(); ctx2.moveTo(512, 0); ctx2.lineTo(512, 1024); ctx2.moveTo(0, 512); ctx2.lineTo(1024, 512); ctx2.stroke();
      ctx2.fillStyle = 'rgba(20,24,18,0.92)';
      ctx2.fillRect(0, 0, 1024, 34);
      ctx2.fillStyle = '#ffe680';
      ctx2.font = 'bold 18px monospace';
      ctx2.textBaseline = 'middle';
      ctx2.fillText(String(labelName).slice(0, 64), 14, 17);
      return c.toDataURL('image/png');
    }, { uList: urls, labelName: fileName });
    const outBuf = dataUrl && dataUrl.startsWith('data:image/png;base64,') && dataUrl.length > 16000
      ? Buffer.from(dataUrl.split(',')[1], 'base64')
      : await sPage.screenshot({ clip: { x: 0, y: 0, width: 1024, height: 1024 } });
    await sCtx.close();
    return { buf: outBuf, fileName };
  } finally {
    srv.close();
  }
}

export async function renderGlbTurntable(glbPath, outPngPath, { browser: browserMode = 'auto' } = {}) {
  const require = createRequire(process.cwd() + '/package.json');
  let pw;
  try { pw = require('playwright'); } catch { pw = await import('playwright'); }

  const absGlb = path.resolve(glbPath);
  const fileName = path.basename(absGlb);
  const glbBuf = fs.readFileSync(absGlb);
  const glbSha256 = crypto.createHash('sha256').update(glbBuf).digest('hex');

  let browser;
  try {
    if (browserMode === 'webkit' || browserMode === 'auto') {
      try { browser = await pw.webkit.launch(); } catch (e) { if (browserMode === 'webkit') throw e; }
    }
    if (!browser) {
      browser = await pw.chromium.launch({
        args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'],
      });
    }
    const tile = await renderGlbTurntableTile(browser, glbBuf, fileName);
    const stamp = generateVisualStamp();
    const headerH = 28;
    const totalW = 1024, totalH = 1024 + headerH;
    const sCtx = await browser.newContext({ viewport: { width: totalW, height: totalH } });
    const sPage = await sCtx.newPage();
    const tileUrl = 'data:image/png;base64,' + tile.buf.toString('base64');
    const dataUrl = await sPage.evaluate(async ({ tileUrl, title, stampCode, headerH, totalW, totalH }) => {
      document.body.style.margin = '0';
      document.body.style.overflow = 'hidden';
      const c = document.createElement('canvas'); c.width = totalW; c.height = totalH; c.style.display = 'block';
      document.body.appendChild(c);
      const ctx = c.getContext('2d');
      ctx.fillStyle = '#141812';
      ctx.fillRect(0, 0, totalW, totalH);
      const im = new Image();
      await new Promise((r) => { im.onload = r; im.onerror = r; im.src = tileUrl; });
      ctx.drawImage(im, 0, headerH, 1024, 1024);
      ctx.fillStyle = '#f6ecd2';
      ctx.font = 'bold 14px sans-serif';
      ctx.textBaseline = 'middle';
      ctx.fillText(title, 10, headerH * 0.5);
      const bw = 138, bh = 22, bx = totalW - bw - 6, by = 3;
      ctx.fillStyle = '#ffe680'; ctx.fillRect(bx, by, bw, bh);
      ctx.strokeStyle = '#0e110c'; ctx.lineWidth = 2; ctx.strokeRect(bx, by, bw, bh);
      ctx.fillStyle = '#0e110c'; ctx.font = 'bold 16px monospace'; ctx.textAlign = 'center';
      ctx.fillText(stampCode, bx + bw * 0.5, by + bh * 0.5 + 0.5);
      return c.toDataURL('image/png');
    }, { tileUrl, title: `TURNTABLE 4-ANGLE · ${fileName}`, stampCode: stamp.code, headerH, totalW, totalH });
    const outBuf = dataUrl && dataUrl.startsWith('data:image/png;base64,') && dataUrl.length > 16000
      ? Buffer.from(dataUrl.split(',')[1], 'base64')
      : await sPage.screenshot({ clip: { x: 0, y: 0, width: totalW, height: totalH } });
    await sCtx.close();

    const absOut = path.resolve(outPngPath);
    fs.mkdirSync(path.dirname(absOut), { recursive: true });
    fs.writeFileSync(absOut, outBuf);
    const proof = {
      version: 'v8',
      glbFile: fileName,
      glbSha256,
      imageSha256: crypto.createHash('sha256').update(outBuf).digest('hex'),
      visualStampSalt: stamp.salt,
      visualStampHash: stamp.hash,
    };
    fs.writeFileSync(`${absOut}.proof.json`, JSON.stringify(proof, null, 2) + '\n', 'utf8');
    return outBuf.length;
  } finally {
    if (browser) await browser.close();
  }
}

// ---------- CLI ----------
const isMain = process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href;
if (isMain) {
  (async () => {
    const argv = process.argv.slice(2);
    const glbPath = argv.find((a) => !a.startsWith('--'));
    let kind = 'prop', turntable = null, browser = 'auto';
    for (let i = 0; i < argv.length; i++) {
      if (argv[i] === '--kind') kind = argv[++i];
      else if (argv[i] === '--turntable') turntable = argv[++i];
      else if (argv[i] === '--browser') browser = argv[++i];
    }
    if (!glbPath || !fs.existsSync(glbPath)) {
      console.error('Usage: node qa/glb-mesh-qa.mjs <model.glb> --kind character|prop [--turntable out.png] [--browser auto|webkit]');
      process.exit(1);
    }
    const res = auditGlbFile(glbPath, { kind });
    console.log('GLB_METRICS:', JSON.stringify(res.metrics));
    if (turntable) {
      const bytes = await renderGlbTurntable(glbPath, turntable, { browser });
      console.log('TURNTABLE_BYTES:', bytes, turntable);
    }
    if (!res.pass) {
      console.log('GLB_MESH_QA_FAIL:\n' + res.failures.join('\n'));
      process.exit(1);
    }
    console.log('GLB_MESH_QA_PASS');
  })().catch((err) => {
    console.error(err);
    process.exit(1);
  });
}
