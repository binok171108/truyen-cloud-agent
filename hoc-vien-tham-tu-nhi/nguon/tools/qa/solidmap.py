# python3 tools/qa/solidmap.py -- [fix] NN ... : things in world.glb between knee and chest height, on or near the walking ground, that no obstacle covers (walls somebody could run through)
import struct, sys, json, os, numpy as np
C = .1
CT = {5126: 'f4', 5123: 'u2', 5125: 'u4', 5121: 'u1', 5120: 'i1', 5122: 'i2'}; NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}
def meshes(f):
    b = open(f, 'rb').read(); L = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + L]); B = b[28 + L:]
    def rd(i):
        a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; dt = np.dtype(CT[a['componentType']]); n = NC[a['type']]; st = v.get('byteStride') or dt.itemsize * n; off = v.get('byteOffset', 0) + a.get('byteOffset', 0); r = np.frombuffer(B, 'u1', st * (a['count'] - 1) + dt.itemsize * n, off); x = r[np.arange(a['count'])[:, None] * st + np.arange(dt.itemsize * n)[None]].tobytes(); x = np.frombuffer(x, dt).reshape(-1, n).astype('f8'); return x / np.iinfo(dt).max if a.get('normalized') else x
    def mat(n):
        if 'matrix' in n: return np.array(n['matrix']).reshape(4, 4).T
        x, y, z, w = n.get('rotation', (0, 0, 0, 1)); R = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]); M = np.eye(4); M[:3, :3] = R * np.array(n.get('scale', (1, 1, 1))); M[:3, 3] = n.get('translation', (0, 0, 0)); return M
    def walk(i, P):
        n = j['nodes'][i]; M = P @ mat(n)
        if 'mesh' in n:
            for p in j['meshes'][n['mesh']]['primitives']: v = rd(p['attributes']['POSITION'])[:, :3] @ M[:3, :3].T + M[:3, 3]; t = rd(p['indices']).astype(int).reshape(-1, 3); yield v[t]
        for c in n.get('children', []): yield from walk(c, M)
    for r in j['scenes'][0]['nodes']: yield from walk(r, np.eye(4))
for n in [a for a in sys.argv[sys.argv.index('--') + 1:] if a != 'fix']:
    d = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')) + f'/ch{n}/'; J = json.load(open(d + 'world.json')); P = []; top = max([0] + [q[4] for q in J.get('decks', [])])
    for T in meshes(d + 'models/world.glb'):
        X, Y, Z = T[:, :, 0], T[:, :, 1], T[:, :, 2]; ok = (Y.min(1) < .8 + top) & (Y.max(1) > .35) & (Z.max(1) > -3.4) & (Z.min(1) < 1.6) & (np.abs(X).max(1) < 20); T = np.stack([X, Y, Z], 2)[ok]
        a = np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1) / 2; k = np.minimum(400, np.ceil(a / .004).astype(int) + 1); i = np.repeat(np.arange(len(T)), k); r = np.random.default_rng(1).random((len(i), 2)); s = np.sqrt(r[:, :1]); q = T[i, 0] * (1 - s) + T[i, 1] * s * (1 - r[:, 1:]) + T[i, 2] * s * r[:, 1:]; P.append(q)
    P = np.concatenate(P); G = np.zeros(len(P))   # height of the floor people walk on there
    for q in J.get('decks', []): G[(P[:, 0] >= q[0]) & (P[:, 0] <= q[1]) & (P[:, 2] >= q[2]) & (P[:, 2] <= q[3])] = q[4]
    P[:, 1] -= G; P = P[(P[:, 1] > .3) & (P[:, 1] < .8) & (P[:, 2] > -3.2) & (P[:, 2] < 1.5)]; m = np.full(len(P), 9.)
    for o in J['obstacles']:
        dx, dz = P[:, 0] - o['x'], P[:, 2] - o['z']
        if o['kind'] == 'obb': r = np.radians(o.get('yawDeg', 0)); c, s = np.cos(r), np.sin(r); qx = np.abs(dx * c - dz * s) - o['hx']; qz = np.abs(dx * s + dz * c) - o['hz']; e = np.hypot(np.maximum(qx, 0), np.maximum(qz, 0)) + np.minimum(np.maximum(qx, qz), 0)
        else: e = np.hypot(dx, dz) - o['r']
        m = np.minimum(m, e)
    for a, b, L in J.get('ramps', []): m[(P[:, 0] > a) & (P[:, 0] < b) & (P[:, 2] < L[0][0]) & (P[:, 2] > L[-1][0])] = 0   # a way over: steps, a ship's side
    F = P[m > .12]; g = {}
    for x, y, z in F: g.setdefault((int(np.floor(x / C)), int(np.floor(z / C))), []).append(y)
    cells = {c for c, ys in g.items() if len(ys) > 5}; seen = set(); out = []; COMP = []
    for c in cells:
        if c in seen: continue
        st, comp = [c], []; seen.add(c)
        while st:
            u = st.pop(); comp.append(u)
            for a in (-1, 0, 1):
                for b in (-1, 0, 1):
                    w = (u[0] + a, u[1] + b)
                    if w in cells and w not in seen: seen.add(w); st.append(w)
        COMP.append(comp)
        if len(comp) >= 2: xs = [u[0] * C for u in comp]; zs = [u[1] * C for u in comp]; out.append((len(comp), f'x {min(xs):.1f}..{max(xs)+C:.1f} z {min(zs):.1f}..{max(zs)+C:.1f}'))
    # 'fix': write them as `soft` boxes, used only by the way-finder (nobody is pushed by them)
    if 'fix' in sys.argv:
        big = set(); [big.update(c) for c in COMP if len(c) >= 2]; soft = []
        while big:
            x, z = min(big); w = 1
            while (x + w, z) in big: w += 1
            h = 1
            while all((x + i, z + h) in big for i in range(w)): h += 1
            big -= {(x + i, z + k) for i in range(w) for k in range(h)}; soft.append(dict(id=f'soft{len(soft)}', kind='obb', x=round((x + w / 2) * C, 2), z=round((z + h / 2) * C, 2), hx=round(w * C / 2, 2), hz=round(h * C / 2, 2)))
        wet = set()   # open water nobody should run over (piers and bridges are decks)
        for q in J.get('water') or []:
            for i in range(int(np.ceil((q[0] + .15) / C)), int(np.floor((q[1] - .15) / C))):
                for k in range(int(np.ceil(max(q[2] + .15, -3.4) / C)), int(np.floor(min(q[3] - .15, 1.9) / C))):
                    x, z = (i + .5) * C, (k + .5) * C
                    if not any(a <= x <= b and c <= z <= e for a, b, c, e, *_ in J.get('decks', [])): wet.add((i, k))
        while wet:
            x, z = min(wet); w = h = 1
            while (x + w, z) in wet: w += 1
            while all((x + i, z + h) in wet for i in range(w)): h += 1
            wet -= {(x + i, z + k) for i in range(w) for k in range(h)}; soft.append(dict(id=f'water{len(soft)}', kind='obb', x=round((x + w / 2) * C, 2), z=round((z + h / 2) * C, 2), hx=round(w * C / 2, 2), hz=round(h * C / 2, 2)))
        J['soft'] = soft + J.get('shut', []);   # shut = narrow gaps closed by hand (W.shut in world.py)
        raw = json.dumps(J, ensure_ascii=False, separators=(',', ':')); open(d + 'world.json', 'w').write(raw); print('CH', n, 'soft', len(soft), end=' ')
    print('CH', n, len(J['obstacles']), 'obstacles; uncovered:', [f'{a} cells {b}' for a, b in sorted(out, reverse=True)[:9]])
