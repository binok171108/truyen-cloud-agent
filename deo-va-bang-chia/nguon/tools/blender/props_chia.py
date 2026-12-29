"""Đồ dùng chung của truyện Bảng Chia:  bpy311 tools/blender/props_chia.py   -> /tmp/chia/raw, rồi nén vào shared/models/props"""
import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/tmp/chia/raw')
W, D = .165, .215          # nửa bề ngang một trang, nửa chiều sâu
@P('vo')
def f():                  # cuốn vở ô li của Cốm, mở nằm trên sàn: mặt trang ở y .035, giữa vở là gốc. Nút: bia, trang, oli
    bia = sculpt('bia', [([box((s*(W+.004), .008, 0), W+.012, .007, D+.014, .006) for s in (-1, 1)]+[cap((0, .008, -D-.008), (0, .008, D+.008), .010)], lambda P, n: mix('#3f8fb4', '#86c6dc', ss(n[:,1]+nz3(P,14)*.3, -.3, 1.1))),
        ([box((s*(W*2+.008), .010, t*(D+.006)), .026, .009, .026, .008) for s in (-1, 1) for t in (-1, 1)], '#f0b23c')], .0075, tris_max=700, clay_amp=0, ao=0, jitter=0)
    trang = sculpt('trang', [([box((s*(W-.004), .021, 0), W-.010, .011, D, .008) for s in (-1, 1)], lambda P, n: mix('#e8d9b8', '#fffdf4', ss(n[:,1], .1, .9)))], .0075, tris_max=700, clay_amp=0, ao=0, jitter=0)
    ob = []
    for s in (-1, 1):     # mặt trang cong nhẹ, kẻ ô li xanh, lề đỏ
        X = [.045 + .052*k for k in range(6)]; Z = [-.182 + .052*k for k in range(8)]; us = sorted({.006, 2*W-.018, *[x+e for x in X for e in (-.0040, -.0024, .0024, .0040)]}); vs = sorted({-D+.008, D-.008, *[z+e for z in Z for e in (-.0040, -.0024, .0024, .0040)]})
        y = lambda u: .0345 + .010*np.sin(np.pi*np.clip(u/(2*W), 0, 1))**.8
        def col(P, n, X=X, Z=Z):
            u, z = np.abs(P[:,0]), P[:,2]; c = np.tile(hexrgb('#fffdf4'), (len(P), 1)); g = np.min([np.abs(u-x) for x in X], 0) < .0032; h = np.min([np.abs(z-q) for q in Z], 0) < .0032
            c = np.where((g | h)[:,None], hexrgb('#a9cfe6'), c); return np.where((np.abs(u-X[0]) < .0032)[:,None], hexrgb('#f0948c'), c)
        ob.append(grid('oli%d' % (s+1), lambda u, v, s=s: np.stack([s*u, y(u), v], 1), us, vs, col, flip=s > 0, wrap=False))
    return [bia, trang, join(ob, 'oli')]
P.run()
