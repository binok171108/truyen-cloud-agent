import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch35/src/_raw/props')
V0, V1, V2 = '#7a4428', '#c98a50', '#ffdca0'; L, W_ = .345, .135; PIT = .165
def mot(name, cx, cy_, s=1.0, seed=0):   # một chiếc vảy to: gốc ở trên, mũi chĩa xuống phía đuôi, mũi nhô ra trước để đè lên hàng dưới
    def rong(u): return W_*np.where(u < .5, .72+.28*np.sin(u*math.pi), np.sqrt(np.clip(1-((np.clip(u, .5, 1)-.5)/.5)**2.4, 0, 1)))
    def g(U, V): u, v = U, V*2-1; return np.stack([cx+v*np.maximum(rong(u), .004)*s, cy_-u*L*s, .012+.105*u+.040*(1-np.abs(v)**3.2)*np.sqrt(np.clip((1.02-u)*6, 0, 1))-.022*np.abs(v)**6], 1)
    def c(Q, n): v = (Q[:, 0]-cx)/W_; u = (cy_-Q[:, 1])/L; k = mix(V0, V1, ss(u, .02, .58)); k = mix(k, V2, ss(u, .55, 1.0)*.9); k = mix(k, '#6a3a26', ss(np.sin(v*15+seed*2), .3, .9)*.32*ss(-u, -.95, -.15)); return mix(k, '#fff2d0', ss(-np.abs(v), -.16, 0)*ss(u, .15, .5)*.45)
    return grid(name, g, np.linspace(0, 1, 15), np.linspace(0, 1, 13), c, wrap=False)
def hang(n, dx): return [mot(f'v{i}', (i-(n-1)/2)*.262+dx, 0, 1.0, i) for i in range(n)]
for k in (1, 2, 3):
    @P(f'hang{k}', elev=6, azim=-20)
    def f(k=k): return [fuse(f'hang{k}', hang(3 if k % 2 else 4, 0), (0, 0, 0))]
@P('tam', elev=6, azim=-20)   # giá gỗ mang mảnh lưng phóng to: đã có sẵn hàng vảy sát đuôi
def f():
    w = wood('#d8a468', '#a86f42', 18); fr = [box((s*.60, .70, -.045), .035, .70, .035, .012) for s in (-1, 1)]+[box((0, y, -.05), .60, .03, .025, .01) for y in (.17, 1.36)]+[box((s*.60, .03, .02), .045, .03, .20, .012) for s in (-1, 1)]
    da = grid('da', lambda U, V: np.stack([(U-.5)*1.12, .22+V*1.10, .004-.03*np.abs(U*2-1)**3], 1), np.linspace(0, 1, 25), np.linspace(0, 1, 25), lambda Q, n: mix('#9c6258', '#b87c70', ss(np.sin(Q[:, 1]*38), -.6, .9)*.7), wrap=False)
    cot = sculpt('khung', [(fr, w), ([ball((s*.60, 1.42, -.045), .05) for s in (-1, 1)], '#4a94a8')], .013, tris_max=1100)
    r0 = hang(4, 0); [setattr(o, 'location', o.location) for o in r0]
    for o in r0:
        for v in o.data.vertices: v.co.z += .56
    return [cot, fuse('lung', [da]+r0, (0, 0, 0))]
@P('moi')   # đàn mối nâu nhạt ở miệng ụ (phóng to cho dễ thấy)
def f():
    r = np.random.RandomState(3); s = []
    for k in range(10):   # một dòng mối bò từ miệng ụ xuống chân ụ, so le
        x, y, z = -.012-.007*k+.020*(k % 2), .050-.018*k+.010*r.random(), .004+.006*k; d = -2.0+r.uniform(-.7, .7)
        s += [([ell((x, y, z), .0105, .0062, .0062, (0, 0, math.degrees(d)))], '#fff0cc'), ([ball((x+.0125*math.cos(d), y+.0125*math.sin(d), z), .0052)], '#d8843c')]
    return sculpt('moi', s, .0022, tris_max=1500)
P.run()
