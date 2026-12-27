# python3 tools/qa/vong.py NN s1b4  — the smallest way round for a glide that xuyen.py finds in a wall: rises by `up` and swings by `dx` half way (put it in the beat as via: [dx, up])
import sys, json, struct, base64, re, collections, numpy as np
a = sys.argv[1:]; T = {5120: 'i1', 5121: 'u1', 5122: '<i2', 5123: '<u2', 5125: '<u4', 5126: '<f4'}; NM = {5120: 127, 5121: 255, 5122: 32767, 5123: 65535}
def mat(n):
    if 'matrix' in n: return np.array(n['matrix']).reshape(4, 4).T
    x, y, z, w = n.get('rotation', [0, 0, 0, 1]); R = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]); M = np.eye(4); M[:3, :3] = R * np.array(n.get('scale', [1, 1, 1])); M[:3, 3] = n.get('translation', [0, 0, 0]); return M
BEAT = a[1]
for c in a[:1]:
    D = f'/home/user/book/ch{c}'; b = open(f'{D}/models/world.glb', 'rb').read(); L = struct.unpack('<I', b[12:16])[0]; G = json.loads(b[20:20+L]); B = b[28+L:]
    assert not any('meshopt' in e or 'draco' in e for e in G.get('extensionsUsed', [])), 'compressed'
    def acc(i):
        A = G['accessors'][i]; V = G['bufferViews'][A['bufferView']]; k = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[A['type']]; t = np.dtype(T[A['componentType']]); st = V.get('byteStride') or t.itemsize * k; o = V.get('byteOffset', 0) + A.get('byteOffset', 0)
        r = np.lib.stride_tricks.as_strided(np.frombuffer(B, t, offset=o, count=((A['count']-1)*st)//t.itemsize + k), (A['count'], k), (st, t.itemsize)).astype(float)
        return np.maximum(r / NM[A['componentType']], -1) if A.get('normalized') else r
    TR, NM_ = [], []
    def walk(i, P, nm):
        nd = G['nodes'][i]; W = P @ mat(nd); nm = nd.get('name', '') if nd.get('name', '').startswith('Z_') else nm
        if 'mesh' in nd and nm:
            for p in G['meshes'][nd['mesh']]['primitives']:
                v = acc(p['attributes']['POSITION'])[:, :3]; v = (W @ np.c_[v, np.ones(len(v))].T).T[:, :3]; t = v[acc(p['indices']).astype(int).reshape(-1, 3)]; TR.append(t); NM_.extend([nm] * len(t))
        for k in nd.get('children', []): walk(k, W, nm)
    for r in G['scenes'][G.get('scene', 0)]['nodes']: walk(r, np.eye(4), '')
    t = np.concatenate(TR); A = t[:, 0]; E1 = t[:, 1]-A; E2 = t[:, 2]-A; lo = t.min(1); hi = t.max(1); out = {}
    P = np.array([q_[:3] for b_, tr, *q_ in json.load(open(f'/tmp/duong/{c}.json')) if b_ == BEAT and not tr] ); P = P[np.r_[True, np.linalg.norm(np.diff(P, axis=0), axis=1) > .004]]; F = np.linalg.norm(P-P[-1], axis=1)
    # e = how far along; the camera eases, so the way itself gives it
    e = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; e /= e[-1]; best = []
    def hit(Q):
        n = 0
        for o, z in zip(Q[:-1], Q[1:]):
            d = z-o; k = np.nonzero(((lo <= np.maximum(o, z)+.12) & (hi >= np.minimum(o, z)-.12)).all(1))[0]
            if not len(k): continue
            for off in ((0, 0, 0), (.12, 0, 0), (-.12, 0, 0), (0, .12, 0), (0, -.12, 0)):
                oo = o+off; h_ = np.cross(d, E2[k]); a_ = (E1[k]*h_).sum(1); a_[abs(a_) < 1e-12] = 1e-12; s_ = oo-A[k]; u = (s_*h_).sum(1)/a_; q1 = np.cross(s_, E1[k]); v_ = (q1 @ d)/a_; w = (E2[k]*q1).sum(1)/a_; n += int(((u >= 0) & (v_ >= 0) & (u+v_ <= 1) & (w >= 0) & (w <= 1)).sum())
            if n: return n
        return n
    print('tu', P[0].round(1), 'den', P[-1].round(1))
    for r, dx, up in sorted((np.hypot(dx, up*1.0), dx, up) for dx in np.arange(-5, 5.1, .5) for up in np.arange(0, 4.1, .4)):
        Q = P + np.sin(np.pi*e)[:, None]*np.array([dx, up, 0]); 
        if not hit(Q[::3]): best.append((round(float(dx), 1), round(float(up), 1)))
        if len(best) > 5: break
    print(f'ch{c} {BEAT} via [dx, up]:', best)
