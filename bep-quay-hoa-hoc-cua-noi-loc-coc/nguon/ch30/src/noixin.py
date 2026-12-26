"""textures/noi-xin.webp: bản đồ xám trên ảnh sơn của Nồi. 0 = không phải đồng; 20..255 = thứ tự lớp áo nâu rơi ra khi được lau (loang theo mảng, bụng trước trước)."""
import sys, json, struct, io; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from PIL import Image, ImageFilter
b = open('/home/user/book/shared/models/cast/v2/noi.glb', 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20+n]); O = 20+n+8
def acc(i):
    a = j['accessors'][i]; bv = j['bufferViews'][a['bufferView']]; dt = {5120: 'i1', 5121: 'u1', 5122: '<i2', 5123: '<u2', 5125: '<u4', 5126: '<f4'}[a['componentType']]; k = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]; w = np.dtype(dt).itemsize*k; st = bv.get('byteStride', w); o = O+bv.get('byteOffset', 0)+a.get('byteOffset', 0)
    r = np.stack([np.frombuffer(b, dt, k, o+q*st) for q in range(a['count'])]).astype(float)
    if a.get('normalized'): r /= {'i1': 127, 'u1': 255, '<i2': 32767, '<u2': 65535}[dt]
    return r
p = j['meshes'][0]['primitives'][0]; at = p['attributes']; P, U, F = acc(at['POSITION']), acc(at['TEXCOORD_0']), acc(p['indices']).astype(int).reshape(-1, 3)
print(P.min(0), P.max(0), U.min(0), U.max(0), len(F), j.get('extensionsUsed'))
key = {}; rep = np.array([key.setdefault(tuple(np.round(q, 4)), i) for i, q in enumerate(P)]); par = list(range(len(P)))
def find(a):
    while par[a] != a: par[a] = par[par[a]]; a = par[a]
    return a
for f in rep[F]:
    for q in f[1:]: par[find(q)] = find(f[0])
root = np.array([find(rep[i]) for i in range(len(P))]); ids, cnt = np.unique(root[F[:, 0]], return_counts=True); S = P.max(0)[1]
big = sorted(zip(cnt, ids), reverse=True)[:14]
for c, i in big: q = P[root == i]; print(c, i, np.round(q.min(0), 3), np.round(q.max(0), 3))
R = 512; pos = np.zeros((R, R, 3)); hit = np.zeros((R, R)); parts = {big[0][1]: 1, big[2][1]: 2}
for f in F:
    k = parts.get(root[f[0]], 0); uv = U[f]*R; x0, y0 = np.floor(uv.min(0)).astype(int); x1, y1 = np.ceil(uv.max(0)).astype(int); X, Y = np.meshgrid(np.arange(x0, x1+1), np.arange(y0, y1+1)); d = (uv[1, 0]-uv[0, 0])*(uv[2, 1]-uv[0, 1])-(uv[2, 0]-uv[0, 0])*(uv[1, 1]-uv[0, 1])
    if abs(d) < 1e-9: continue
    a = ((X+.5-uv[0, 0])*(uv[2, 1]-uv[0, 1])-(uv[2, 0]-uv[0, 0])*(Y+.5-uv[0, 1]))/d; c = ((uv[1, 0]-uv[0, 0])*(Y+.5-uv[0, 1])-(X+.5-uv[0, 0])*(uv[1, 1]-uv[0, 1]))/d; m = (a >= -.02) & (c >= -.02) & (a+c <= 1.02) & (X >= 0) & (X < R) & (Y >= 0) & (Y < R); q = P[f[0]]+a[..., None]*(P[f[1]]-P[f[0]])+c[..., None]*(P[f[2]]-P[f[0]]); pos[Y[m], X[m]] = q[m]; hit[Y[m], X[m]] = k if k else 3
Q = pos.reshape(-1, 3); h = hit.reshape(-1); no = nz3(Q, 17, 5, 3)*.5+.5; front = np.exp(-(((Q[:, 0])/.09)**2+((Q[:, 1]-.10)/.07)**2))*(Q[:, 2] > 0)
o = np.clip(.62*no+.22*(h == 2)+.20-.22*front, 0, 1); lo, hi = np.percentile(o[(h == 1) | (h == 2)], (1, 99)); o = 30+np.clip((o-lo)/(hi-lo), 0, 1)*225
im = np.where((h == 1) | (h == 2), o, 0).reshape(R, R)
for _ in range(5):   # lan mép để không lộ đường nối ảnh
    e = np.stack([np.roll(im, s, a) for s, a in ((1, 0), (-1, 0), (1, 1), (-1, 1))]); im = np.where((hit == 0) & (im == 0), e.max(0), im); hit = np.where((hit == 0) & (im > 0), 9, hit)
Image.fromarray(im.astype(np.uint8)).save('/home/user/book/ch30/textures/noi-xin.webp', quality=86); Image.fromarray(im.astype(np.uint8)).save('/tmp/30_t/xin.png')
# xem thử màu áo nâu ngay tại đây (công thức giống calls.xin trong chapter-script.js)
s = np.asarray(Image.open('/tmp/30_t/noi.png').convert('RGB')).astype(float); g = np.asarray(Image.open('/tmp/30_t/xin.png').resize((1024, 1024))).astype(float)
L = (s @ np.array([.3, .59, .11]))/255; cop = (g > 12) & (s[..., 0] > s[..., 2]*1.35)
t = np.clip((L-.18)/.62, 0, 1)[..., None]; br = np.array([62, 40, 44])*(1-t)+np.array([158, 116, 96])*t; v = np.clip((g-150)/90, 0, 1)[..., None]*.35; br = br*(1-v)+np.array([74, 62, 72])*v*(.6+.8*t); out = np.where(cop[..., None], br, s); Image.fromarray(out.astype(np.uint8)).save('/tmp/30_t/dark.png')
