# python3 tools/qa/xuyen.py NN…  — does the camera fly through a wall, roof, tree, rock? lays the path that `DUONG=/tmp/duong node tools/qa/quay.mjs NN` wrote over the faces of models/world.glb
import os, sys, json, struct, base64, re, collections, numpy as np
a = sys.argv[1:]; T = {5120: 'i1', 5121: 'u1', 5122: '<i2', 5123: '<u2', 5125: '<u4', 5126: '<f4'}; NM = {5120: 127, 5121: 255, 5122: 32767, 5123: 65535}
def mat(n):
    if 'matrix' in n: return np.array(n['matrix']).reshape(4, 4).T
    x, y, z, w = n.get('rotation', [0, 0, 0, 1]); R = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]); M = np.eye(4); M[:3, :3] = R * np.array(n.get('scale', [1, 1, 1])); M[:3, 3] = n.get('translation', [0, 0, 0]); return M
for c in a:
    D = f'{os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))}/ch{c}'; b = open(f'{D}/models/world.glb', 'rb').read(); L = struct.unpack('<I', b[12:16])[0]; G = json.loads(b[20:20+L]); B = b[28+L:]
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
    for b_, tr, *q_ in json.load(open(f'/tmp/duong/{c}.json')):
        o = np.array(q_[:3]); d = np.array(q_[3:])-o; k = np.nonzero(((lo <= np.maximum(o, o+d)) & (hi >= np.minimum(o, o+d))).all(1))[0]
        if not len(k): continue
        h_ = np.cross(d, E2[k]); a_ = (E1[k]*h_).sum(1); a_[abs(a_) < 1e-12] = 1e-12; s_ = o-A[k]; u = (s_*h_).sum(1)/a_; q1 = np.cross(s_, E1[k]); v_ = (q1 @ d)/a_; w = (E2[k]*q1).sum(1)/a_; g = (u >= 0) & (v_ >= 0) & (u+v_ <= 1) & (w >= 0) & (w <= 1)
        for x in k[g]: out.setdefault((b_, 'chay' if tr else 'can', NM_[x]), [0, [round(float(z), 1) for z in o]])[0] += 1
    print(f'ch{c} xuyen {len(out)} | ' + ' ; '.join(f'{k[0]} {k[1]} {k[2][2:]} x{v[0]} {v[1]}' for k, v in out.items()), flush=True)
