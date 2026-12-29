// Pure 2DXZ Anti-Clipping Navigation, Separation & QA Overlap Auditor
// Ensures characters never intersect each other or any 3D prop/furniture during movement or acting.

export const ACTOR_RADIUS = 0.27;
export const ACTOR_PAIR_MIN_DIST = 0.62; // > 2 * ACTOR_RADIUS so hats & arms never clip

function obbPushOut(px, pz, obb, radius) {
  const rad = (obb.yawDeg || 0) * (Math.PI / 180);
  const c = Math.cos(rad);
  const s = Math.sin(rad);
  const dx = px - obb.x;
  const dz = pz - obb.z;
  // Rotate into OBB local space (inverse rotation)
  const lx = dx * c - dz * s;
  const lz = dx * s + dz * c;

  const ex = obb.hx + radius;
  const ez = obb.hz + radius;

  // Closest point inside inner box [-hx, hx] x [-hz, hz]
  const cx = Math.max(-obb.hx, Math.min(obb.hx, lx));
  const cz = Math.max(-obb.hz, Math.min(obb.hz, lz));
  const vx = lx - cx;
  const vz = lz - cz;
  const distSq = vx * vx + vz * vz;

  if (distSq >= radius * radius) return null; // Clear

  let pushLx = 0;
  let pushLz = 0;
  let pen = 0;

  if (distSq > 1e-6) {
    const dist = Math.sqrt(distSq);
    pen = radius - dist;
    pushLx = (vx / dist) * pen;
    pushLz = (vz / dist) * pen;
  } else {
    // Center is inside the box itself: push out along nearest axis
    const penX = ex - Math.abs(lx);
    const penZ = ez - Math.abs(lz);
    if (penX < penZ) {
      pen = penX;
      pushLx = (lx >= 0 ? 1 : -1) * pen;
    } else {
      pen = penZ;
      pushLz = (lz >= 0 ? 1 : -1) * pen;
    }
  }

  // Rotate push vector back to world space
  const wx = pushLx * c + pushLz * s;
  const wz = -pushLx * s + pushLz * c;
  return { wx, wz, pen };
}

function circlePushOut(px, pz, cir, radius) {
  const dx = px - cir.x;
  const dz = pz - cir.z;
  const minDist = cir.r + radius;
  const dist = Math.hypot(dx, dz);
  if (dist >= minDist) return null;
  const pen = minDist - dist;
  if (dist > 1e-5) {
    return { wx: (dx / dist) * pen, wz: (dz / dist) * pen, pen };
  }
  return { wx: pen, wz: 0, pen };
}

export function pointBlocked(px, pz, obstacles, radius = ACTOR_RADIUS) {
  for (const ob of obstacles) {
    if (ob.active === false) continue;
    const hit = ob.kind === 'obb' ? obbPushOut(px, pz, ob, radius) : circlePushOut(px, pz, ob, radius);
    if (hit && hit.pen > 0.005) return ob;
  }
  return null;
}

function segmentHitsObstacle(ax, az, bx, bz, ob, radius) {
  const steps = Math.max(8, Math.ceil(Math.hypot(bx - ax, bz - az) / 0.14));
  for (let i = 1; i < steps; i++) {
    const t = i / steps;
    const px = ax + (bx - ax) * t;
    const pz = az + (bz - az) * t;
    const hit = ob.kind === 'obb' ? obbPushOut(px, pz, ob, radius) : circlePushOut(px, pz, ob, radius);
    if (hit && hit.pen > 0.01) return true;
  }
  return false;
}

function candidateWaypointsFor(ob, margin) {
  if (ob.kind === 'obb') {
    const rad = (ob.yawDeg || 0) * (Math.PI / 180);
    const c = Math.cos(rad), s = Math.sin(rad);
    const rx = ob.hx + margin;
    const rz = ob.hz + margin;
    const locals = [
      [-rx, -rz],
      [rx, -rz],
      [rx, rz],
      [-rx, rz],
      [0, -rz - 0.08],
      [0, rz + 0.08],
      [-rx - 0.08, 0],
      [rx + 0.08, 0],
    ];
    return locals.map(([lx, lz]) => [ob.x + lx * c + lz * s, ob.z - lx * s + lz * c]);
  }
  const r = ob.r + margin;
  return [
    [ob.x + r, ob.z],
    [ob.x - r, ob.z],
    [ob.x, ob.z + r],
    [ob.x, ob.z - r],
  ];
}

// Computes an obstacle-free 2DXZ polyline from start [x,z] to goal [x,z]
export function computeSafePath(start, goal, obstacles, radius = ACTOR_RADIUS, depth = 0) {
  const [ax, az] = start;
  const [bx, bz] = goal;
  if (!obstacles || obstacles.length === 0 || depth >= 2) {
    return [[bx, bz]];
  }

  let blockingOb = null;
  for (const ob of obstacles) {
    if (ob.active === false) continue;
    if (segmentHitsObstacle(ax, az, bx, bz, ob, radius + 0.04)) {
      blockingOb = ob;
      break;
    }
  }

  if (!blockingOb) return [[bx, bz]];

  const candidates = candidateWaypointsFor(blockingOb, radius + 0.16);
  let bestPt = null;
  let bestCost = Infinity;

  for (const pt of candidates) {
    if (pointBlocked(pt[0], pt[1], obstacles, radius + 0.02)) continue;
    const seg1Blocked = segmentHitsObstacle(ax, az, pt[0], pt[1], blockingOb, radius + 0.02);
    const seg2Blocked = segmentHitsObstacle(pt[0], pt[1], bx, bz, blockingOb, radius + 0.02);
    const penalty = (seg1Blocked ? 4 : 0) + (seg2Blocked ? 4 : 0);
    const cost = Math.hypot(pt[0] - ax, pt[1] - az) + Math.hypot(bx - pt[0], bz - pt[1]) + penalty;
    if (cost < bestCost) {
      bestCost = cost;
      bestPt = pt;
    }
  }

  if (!bestPt) return [[bx, bz]];

  const firstHalf = computeSafePath([ax, az], bestPt, obstacles, radius, depth + 1);
  const secondHalf = computeSafePath(bestPt, [bx, bz], obstacles, radius, depth + 1);
  return [...firstHalf, ...secondHalf];
}

// Separates moving/standing ground actors from obstacles and from one another
export function resolveCollisions(actorList, obstacles = []) {
  const groundActors = actorList.filter((a) => !a.spec.hover && a.visible !== false && !a.ignoreCollisions);

  for (let iter = 0; iter < 3; iter++) {
    // 1. Push out of scene obstacles
    for (const a of groundActors) {
      for (const ob of obstacles) {
        if (ob.active === false) continue;
        const hit = ob.kind === 'obb'
          ? obbPushOut(a.curX, a.curZ, ob, ACTOR_RADIUS)
          : circlePushOut(a.curX, a.curZ, ob, ACTOR_RADIUS);
        if (hit && hit.pen > 0) {
          a.curX += hit.wx;
          a.curZ += hit.wz;
        }
      }
    }

    // 2. Separate character pairs
    for (let i = 0; i < groundActors.length; i++) {
      for (let j = i + 1; j < groundActors.length; j++) {
        const a = groundActors[i];
        const b = groundActors[j];
        const dx = b.curX - a.curX;
        const dz = b.curZ - a.curZ;
        const dist = Math.hypot(dx, dz);
        if (dist < ACTOR_PAIR_MIN_DIST) {
          const pen = (ACTOR_PAIR_MIN_DIST - dist) * 0.5;
          const nx = dist > 1e-5 ? dx / dist : 1;
          const nz = dist > 1e-5 ? dz / dist : 0;
          // Push moving actor more than stationary actor if one is standing still
          const aMoving = a.waypoints && a.waypoints.length > 0;
          const bMoving = b.waypoints && b.waypoints.length > 0;
          if (aMoving && !bMoving) {
            a.curX -= nx * pen * 1.7;
            a.curZ -= nz * pen * 1.7;
            b.curX += nx * pen * 0.3;
            b.curZ += nz * pen * 0.3;
          } else if (bMoving && !aMoving) {
            b.curX += nx * pen * 1.7;
            b.curZ += nz * pen * 1.7;
            a.curX -= nx * pen * 0.3;
            a.curZ -= nz * pen * 0.3;
          } else {
            a.curX -= nx * pen;
            a.curZ -= nz * pen;
            b.curX += nx * pen;
            b.curZ += nz * pen;
          }
        }
      }
    }
  }
}

// QA Gate: returns array of any overlaps exceeding tolerance (empty array = PASS!)
export function measureOverlaps(actorList, obstacles = [], tolerance = 0.025) {
  const issues = [];
  const groundActors = actorList.filter((a) => !a.spec.hover && a.visible !== false);

  for (let i = 0; i < groundActors.length; i++) {
    const a = groundActors[i];
    for (const ob of obstacles) {
      if (ob.active === false) continue;
      const hit = ob.kind === 'obb'
        ? obbPushOut(a.curX, a.curZ, ob, ACTOR_RADIUS)
        : circlePushOut(a.curX, a.curZ, ob, ACTOR_RADIUS);
      if (hit && hit.pen > tolerance) {
        issues.push({
          kind: 'actor-obstacle',
          a: a.spec.id,
          b: ob.id,
          penetration: Number(hit.pen.toFixed(3)),
          pos: [Number(a.curX.toFixed(2)), Number(a.curZ.toFixed(2))],
        });
      }
    }
    for (let j = i + 1; j < groundActors.length; j++) {
      const b = groundActors[j];
      const dist = Math.hypot(b.curX - a.curX, b.curZ - a.curZ);
      const pen = ACTOR_PAIR_MIN_DIST - dist;
      if (pen > tolerance) {
        issues.push({
          kind: 'actor-actor',
          a: a.spec.id,
          b: b.spec.id,
          penetration: Number(pen.toFixed(3)),
          dist: Number(dist.toFixed(2)),
        });
      }
    }
  }
  return issues;
}
