// Ways through the rooms and gardens: a grid search over the clearance to every wall, table, post, tree and to the big props that stand on the floor,
// so that nobody runs through a house. Where there is no free way (someone boxed in behind a table) the least bad one is taken.
const S = 0.12, CELL = (v) => Math.round(v / S);
function clear(px, pz, o) {   // distance to the outline, negative inside
  if (o.kind !== 'obb') return Math.hypot(px - o.x, pz - o.z) - o.r;
  const r = (o.yawDeg || 0) * Math.PI / 180, c = Math.cos(r), s = Math.sin(r), dx = px - o.x, dz = pz - o.z, qx = Math.abs(dx * c - dz * s) - o.hx, qz = Math.abs(dx * s + dz * c) - o.hz;
  return Math.hypot(Math.max(qx, 0), Math.max(qz, 0)) + Math.min(Math.max(qx, qz), 0);
}
export const clearance = (x, z, obs) => { let m = 9; for (const o of obs) { if (o.active === false) continue; const d = clear(x, z, o); if (d < m) m = d; } return m; };
// price of one metre at this clearance: free ground, brushing past, squeezing, through something
const price = (d) => (d > 0.33 ? 1 : d > 0.27 ? 1.25 : d > 0.2 ? 3 : d > 0.1 ? 9 : d > 0 ? 26 : 240);
export function createNav(getObstacles) {
  const memo = new Map(); let src = null, col = [];
  // only what stands within half a metre of this half-metre strip counts (farther away the price is the same), so a search stays quick on a phone
  const fresh = () => { const o = getObstacles(); if (o !== src) { src = o; memo.clear(); col = []; } return o; };
  const near = (x) => { const o = fresh(), c = Math.floor(x * 2) + 200; return (col[c] ||= o.filter((e) => { const r = e.kind === 'obb' ? (e.yawDeg ? Math.hypot(e.hx, e.hz) : e.hx) : e.r, a = c / 2 - 100; return e.x + r > a - .5 && e.x - r < a + 1; })); };
  const fixed = (i, k) => { fresh(); const key = i * 4096 + k; let v = memo.get(key); if (v === undefined) memo.set(key, v = clearance(i * S, k * S, near(i * S))); return v; };
  // extra = things that stand there just now: [{x,z,hx,hz,kind}] ; folk = friends standing still (go round them if it is easy)
  function route(a, b, extra = [], folk = []) {
    const cost = (x, z, f) => { let c = price(Math.min(f ?? clearance(x, z, near(x)), extra.length ? clearance(x, z, extra) + 0.06 : 9)); for (const p of folk) { const d = Math.hypot(x - p[0], z - p[1]); if (d < 0.6) c += d < 0.3 ? 16 : d < 0.42 ? 6 : 1.6; } return c + (z > 1.9 ? (z - 1.9) * 3 : 0); };
    const line = (p, q) => { const L = Math.hypot(q[0] - p[0], q[1] - p[1]), n = Math.max(1, Math.ceil(L / 0.07)); let s = 0; for (let i = 0; i <= n; i++) { const t = i / n; s += cost(p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t); } return s / (n + 1) * L; };
    const L0 = Math.hypot(b[0] - a[0], b[1] - a[1]); if (L0 < 0.02) return [[b[0], b[1]]]; if (line(a, b) < L0 * 1.02) return [[b[0], b[1]]];
    const i0 = CELL(Math.min(a[0], b[0]) - 2.6), i1 = CELL(Math.max(a[0], b[0]) + 2.6), k0 = CELL(Math.min(a[1], b[1]) - 1.6), k1 = CELL(Math.max(a[1], b[1], 1.2) + 1.0), W = i1 - i0 + 1, H = k1 - k0 + 1;
    const G = new Float32Array(W * H).fill(Infinity), C = new Float32Array(W * H), from = new Int32Array(W * H).fill(-1), done = new Uint8Array(W * H), at = (i, k) => (k - k0) * W + (i - i0), heap = [];
    const push = (f, n) => { let i = heap.length; heap.push([f, n]); while (i) { const u = (i - 1) >> 1; if (heap[u][0] <= heap[i][0]) break; [heap[u], heap[i]] = [heap[i], heap[u]]; i = u; } };
    const pop = () => { const t = heap[0], e = heap.pop(); if (heap.length) { heap[0] = e; let i = 0; for (;;) { let m = i; const l = 2 * i + 1; if (l < heap.length && heap[l][0] < heap[m][0]) m = l; if (l + 1 < heap.length && heap[l + 1][0] < heap[m][0]) m = l + 1; if (m === i) break; [heap[m], heap[i]] = [heap[i], heap[m]]; i = m; } } return t; };
    const price1 = (i, k) => { const n = at(i, k); return C[n] || (C[n] = cost(i * S, k * S, fixed(i, k))); };
    const s = [CELL(a[0]), CELL(a[1])], g = [CELL(b[0]), CELL(b[1])], h = (i, k) => Math.hypot(i - g[0], k - g[1]) * S, gn = at(...g); G[at(...s)] = 0; push(h(...s), at(...s));
    while (heap.length) {
      const [, n] = pop(); if (done[n]) continue; done[n] = 1; if (n === gn) break; const i = n % W + i0, k = (n / W | 0) + k0;
      for (let di = -1; di < 2; di++) for (let dk = -1; dk < 2; dk++) { if (!di && !dk) continue; const x = i + di, z = k + dk; if (x < i0 || x > i1 || z < k0 || z > k1) continue; const m = at(x, z); if (done[m]) continue; const c = G[n] + (di && dk ? 1.4142 : 1) * S * (price1(i, k) + price1(x, z)) / 2; if (c < G[m]) { G[m] = c; from[m] = n; push(c + h(x, z), m); } }
    }
    const pts = [[b[0], b[1]]]; for (let n = from[gn]; n >= 0 && from[n] >= 0; n = from[n]) pts.push([(n % W + i0) * S, ((n / W | 0) + k0) * S]); pts.push([a[0], a[1]]); pts.reverse();
    const out = []; let u = 0;    // pull the string tight
    while (u < pts.length - 1) { let best = u + 1, acc = 0; const sum = [0]; for (let v = u + 1; v < pts.length; v++) { acc += line(pts[v - 1], pts[v]); sum.push(acc); } for (let v = pts.length - 1; v > u + 1; v -= Math.max(1, (v - u) >> 4)) if (line(pts[u], pts[v]) <= sum[v - u] * 1.015 + 0.004) { best = v; break; } out.push(pts[best]); u = best; }
    return out;
  }
  const worst = (a, pts, extra = []) => { let m = 9, p = a; for (const q of pts) { const n = Math.max(1, Math.ceil(Math.hypot(q[0] - p[0], q[1] - p[1]) / 0.06)); for (let i = 0; i <= n; i++) { const t = i / n, x = p[0] + (q[0] - p[0]) * t, z = p[1] + (q[1] - p[1]) * t; m = Math.min(m, clearance(x, z, near(x)), extra.length ? clearance(x, z, extra) : 9); } p = q; } return m; };
  const clear = (x, z) => fixed(CELL(x), CELL(z));   // clearance to all that never moves, quick (12 cm cells)
  // work the clearance map out ahead in small bites, so that the first run does not hitch
  const warm = (x0, x1, z0 = -4.5, z1 = 2.4) => { const i1 = CELL(x1), k0 = CELL(z0), k1 = CELL(z1); let i = CELL(x0); const bite = () => { const t = performance.now(); while (i <= i1 && performance.now() - t < 4) { for (let k = k0; k <= k1; k++) fixed(i, k); i++; } if (i <= i1) setTimeout(bite, 24); }; bite(); };
  return { route, warm, worst, clear, length: (a, pts) => { let L = 0, p = a; for (const q of pts) { L += Math.hypot(q[0] - p[0], q[1] - p[1]); p = q; } return L; } };
}
