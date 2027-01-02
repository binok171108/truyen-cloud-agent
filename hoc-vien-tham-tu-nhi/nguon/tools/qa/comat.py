# python3 tools/qa/comat.py [fix] NN…  — grass and flowers that would come up through paving, paths, floors, steps: lays the world's own flat faces (models/world.glb) over the lawn mask of world.json; `fix` clears those cells
import os, sys, json, struct, base64, re, collections, numpy as np
a = sys.argv[1:]; fix = 'fix' in a; T = {5120: 'i1', 5121: 'u1', 5122: '<i2', 5123: '<u2', 5125: '<u4', 5126: '<f4'}; NM = {5120: 127, 5121: 255, 5122: 32767, 5123: 65535}
def mat(n):
    if 'matrix' in n: return np.array(n['matrix']).reshape(4, 4).T
    x, y, z, w = n.get('rotation', [0, 0, 0, 1]); R = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]); M = np.eye(4); M[:3, :3] = R * np.array(n.get('scale', [1, 1, 1])); M[:3, 3] = n.get('translation', [0, 0, 0]); return M
for c in [x for x in a if x != 'fix']:
    D = f'{os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))}/ch{c}'; b = open(f'{D}/models/world.glb', 'rb').read(); L = struct.unpack('<I', b[12:16])[0]; G = json.loads(b[20:20+L]); B = b[28+L:]
    assert not any('meshopt' in e or 'draco' in e for e in G.get('extensionsUsed', [])), 'compressed'
    def acc(i):
        A = G['accessors'][i]; V = G['bufferViews'][A['bufferView']]; k = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[A['type']]; t = np.dtype(T[A['componentType']]); st = V.get('byteStride') or t.itemsize * k; o = V.get('byteOffset', 0) + A.get('byteOffset', 0)
        r = np.lib.stride_tricks.as_strided(np.frombuffer(B, t, offset=o, count=((A['count']-1)*st)//t.itemsize + k), (A['count'], k), (st, t.itemsize)).astype(float)
        return np.maximum(r / NM[A['componentType']], -1) if A.get('normalized') else r
    s = open(f'{D}/world.json').read(); J = json.loads(s); M = J['meadow']; nx, nz, cs = M['nx'], M['nz'], M['cs']; mask = np.frombuffer(base64.b64decode(M['mask']), 'u1').reshape(nz, nx).copy(); H = np.frombuffer(base64.b64decode(M['h']), '<u2').reshape(nz, nx) * M['hs'] + M['hmin']; S = 5; q = cs / S; top = np.zeros((nz*S, nx*S), 'u1'); names = ['']
    def ground(x, z):
        u = np.clip((x-M['x0'])/cs, 0, nx-1.001); w = np.clip((z-M['z0'])/cs, 0, nz-1.001); i = u.astype(int); j = w.astype(int); f = u-i; g = w-j; return (H[j, i]*(1-f)+H[j, i+1]*f)*(1-g)+(H[j+1, i]*(1-f)+H[j+1, i+1]*f)*g
    def walk(i, P, nm):
        n = G['nodes'][i]; W = P @ mat(n); nm = n.get('name', '') if n.get('name', '').startswith('Z_') else nm
        if 'mesh' in n and nm:
            pr, tx = nm[2:].split('__')[1:3]
            if not re.search('distant|glow|leaf|foliage|water', pr):
                names.append(f'{pr}/{tx}')
                for p in G['meshes'][n['mesh']]['primitives']:
                    v = acc(p['attributes']['POSITION'])[:, :3]; v = (W @ np.c_[v, np.ones(len(v))].T).T[:, :3]; t = v[acc(p['indices']).astype(int).reshape(-1, 3)]; N = np.cross(t[:, 1]-t[:, 0], t[:, 2]-t[:, 0]); l = np.linalg.norm(N, axis=1); t = t[(l > 1e-7) & (N[:, 1] > .8*l)]
                    for A, Bq, C in t[(t[:, :, 1].min(1) < 3)]:
                        X = np.arange(max(0, int((min(A[0], Bq[0], C[0])-M['x0'])/q)), min(nx*S, int((max(A[0], Bq[0], C[0])-M['x0'])/q)+1)); Z = np.arange(max(0, int((min(A[2], Bq[2], C[2])-M['z0'])/q)), min(nz*S, int((max(A[2], Bq[2], C[2])-M['z0'])/q)+1))
                        if not len(X) or not len(Z): continue
                        x, z = np.meshgrid(M['x0']+(X+.5)*q, M['z0']+(Z+.5)*q); d = (Bq[2]-C[2])*(A[0]-C[0])+(C[0]-Bq[0])*(A[2]-C[2])
                        if abs(d) < 1e-9: continue
                        l1 = ((Bq[2]-C[2])*(x-C[0])+(C[0]-Bq[0])*(z-C[2]))/d; l2 = ((C[2]-A[2])*(x-C[0])+(A[0]-C[0])*(z-C[2]))/d; y = l1*A[1]+l2*Bq[1]+(1-l1-l2)*C[1]; g = ground(x, z); ok = (l1 >= 0) & (l2 >= 0) & (l1+l2 <= 1) & (y > g-.005) & (y < g+.45); top[Z[0]:Z[-1]+1, X[0]:X[-1]+1][ok] = len(names)-1
        for k in n.get('children', []): walk(k, W, nm)
    for r in G['scenes'][G.get('scene', 0)]['nodes']: walk(r, np.eye(4), '')
    # what the runtime sees: the mask between its points; grass from .14 up
    zz, xx = np.mgrid[0:nz*S, 0:nx*S]; u = np.clip((xx+.5)/S, 0, nx-1.001); w = np.clip((zz+.5)/S, 0, nz-1.001); i = u.astype(int); j = w.astype(int); f = u-i; g = w-j; m = mask/255
    k = (m[j, i]*(1-f)+m[j, i+1]*f)*(1-g)+(m[j+1, i]*(1-f)+m[j+1, i+1]*f)*g; bad = (k > .3) & (top > 0); by = collections.Counter(names[v] for v in top[bad]); P = np.argwhere(bad); at = collections.Counter((round((M['x0']+x*q)/2)*2, round(M['z0']+z*q)) for z, x in P); msg = ''
    if fix and len(P):
        n = 0
        for z in range(nz):
            for x in range(nx):
                w = top[max(0, z*S-S//2-1):z*S+S//2+2, max(0, x*S-S//2-1):x*S+S//2+2]
                if mask[z, x] and (w > 0).mean() > .3: mask[z, x] = 0; n += 1
        open(f'{D}/world.json', 'w').write(s.replace(M['mask'], base64.b64encode(mask.tobytes()).decode())); msg = f' | da xoa {n} o'
    print(f"ch{c} co tren nen cung {bad.sum()*q*q:.1f} m2 | {dict((a, round(b*q*q, 1)) for a, b in by.most_common(5))} | {' '.join(f'{a}:{round(b*q*q,1)}' for a, b in at.most_common(6))}{msg}", flush=True)
