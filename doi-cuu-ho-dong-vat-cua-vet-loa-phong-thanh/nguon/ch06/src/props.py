import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch06/src/_raw/props')
# ba tiếng huýt: hình đường cong (0..1 theo thời gian) dùng chung cho màn hình, dải lụa, bảng tên; chapter-script.js phát đúng ba hình này
def hinh(k, t):
    t = np.asarray(t, float)
    if k == 1: return np.sin(math.pi*t)**.9
    if k == 2: return .5-.5*np.cos(6*math.pi*t)
    return np.where(t < .7, ss(t, 0, .7), 1-.88*ss(t, .7, 1))
MAU = {1: ('#ffc428', '#ffe68a'), 2: ('#ff6a4c', '#ffb09a'), 3: ('#28b48c', '#9cf0cc')}
def dai(name, k, w, h, a, b, col, at=(0, 0, 0), wave=0.0, n=66, taper=True, pivot=None):   # dải dẹt: nửa bề ngang a (trong mặt phẳng hình), nửa bề dày b
    e = 1e-3; c = lambda t: np.stack([at[0]+(t-.5)*w, at[1]+(hinh(k, np.clip(t, 0, 1))-.5)*h, at[2]+wave*np.sin(t*9)], 1)
    def f(U, V_):
        T = c(V_+e)-c(V_-e); T[:, 2] = 0; T /= np.linalg.norm(T, axis=1)[:, None]; N_ = np.stack([-T[:, 1], T[:, 0], 0*V_], 1); q = np.sqrt(np.clip(1-(2*np.abs(V_-.5))**14, .02, 1)) if taper else 1+0*V_; an = U*2*math.pi; return c(V_)+N_*(np.cos(an)*a*q)[:, None]+np.array([0, 0, 1.])*(np.sin(an)*b*q)[:, None]
    g = grid(name, f, 8, n, col, flip=True); pivot is not None and set_pivot(g, pivot); return g
def lua(k): a, b = MAU[k]; return lambda P_, n: mix(mix(a, b, ss(np.sin(P_[:, 0]*30+P_[:, 1]*16), .2, 1)*.55), '#ffffff', ss(n[:, 1], .7, 1)*.3)
SX = {1: -.66, 2: 0, 3: .66}
@P('may', elev=8, azim=-12)
def f():   # máy vẽ tiếng: ba màn hình xanh, mỗi màn hình một đường cong
    BO, SC = '#f7efdc', '#1f4e78'; s = [(box((0, .90, 0), 1.02, .36, .055, .05), BO), (box((0, 1.27, 0), 1.04, .03, .075, .02), '#3c80a6'), (box((0, .535, 0), 1.04, .03, .075, .02), '#3c80a6')]
    s += [(cap((q*.82, .02, .02), (q*.74, .54, 0), .034), '#3c80a6') for q in (-1, 1)]+[(box((q*.82, .02, .02), .11, .02, .15, .015), '#2f5f8c') for q in (-1, 1)]+[(cap((0, 1.28, 0), (0, 1.40, 0), .014), '#f08a4c'), (ball((0, 1.42, 0), .036), '#ffc84a')]
    than = sculpt('than', s, .016, tris_max=1500); out = [than]
    def man(k):   # mặt màn hình có lưới mờ
        x0 = SX[k]; return grid(f'm{k}', lambda U, V_: np.stack([x0+(U-.5)*.60, .90+(V_-.5)*.54, .062+0*U], 1), edges(9, [i/6 for i in range(1, 6)], .008), edges(9, [i/5 for i in range(1, 5)], .009), lambda P_, n: mix('#235a88', '#3f86b4', np.maximum(ss(-np.abs((((P_[:, 0]-x0)/.60+.5)*6+.5) % 1-.5), -.06, -.03), ss(-np.abs((((P_[:, 1]-.90)/.54+.5)*5+.5) % 1-.5), -.06, -.03))*.55), wrap=False)
    vien = [sculpt('v', [([cap((SX[k]+a*.31, .62, .06), (SX[k]+a*.31, 1.18, .06), .014) for a in (-1, 1)]+[cap((SX[k]-.31, y, .06), (SX[k]+.31, y, .06), .014) for y in (.62, 1.18)], MAU[k][0]) for k in (1, 2, 3)], .009, tris_max=900)]
    out.append(fuse('manhinh', [man(1), man(2), man(3)]+vien))
    for k in (1, 2, 3): out.append(dai(f'net{k}', k, .48, .34, .020, .014, MAU[k][0], (SX[k], .90, .082), pivot=(SX[k]-.24 if 1 else 0, .90, .082)))
    return out
@P('cham')
def f(): return sculpt('cham', [(ball((0, 0, 0), .036), lambda P_, n: mix('#ffffff', '#fff2b0', ss(-n[:, 1], 0, 1))), (ring((0, 0, 0), .058, .009, 'z'), '#ff8a4c')], .005, tris_max=700)
@P('ongnghe', elev=10)
def f():   # ống nghe dưới nước: dây thả từ ròng rọc, đầu nghe trong lồng vàng
    day = sculpt('day', [(cyl((0, 0, 0), (0, -.30, 0), .013, n=12), '#ffd45a')], .006, tris_max=200, pivot=(0, 0, 0)); y = -.30
    dau = sculpt('dau', [(cap((0, y-.07, 0), (0, y-.23, 0), .040), lambda P_, n: mix('#28486c', '#5a86ba', ss(n[:, 1]+n[:, 2]*.5, 0, 1))), (cap((0, y, 0), (0, y-.05, 0), .022, .034), '#f08a4c')]+[([ring((0, y-d, 0), .078, .009, 'y') for d in (.06, .15, .24)]+[cap((math.cos(a)*.078, y-.06, math.sin(a)*.078), (math.cos(a)*.078, y-.24, math.sin(a)*.078), .008) for a in np.linspace(0, 2*math.pi, 7)[:-1]], '#ffc84a')], .0062, tris_max=2000, pivot=(0, y, 0)); return [day, dau]
for k in (1, 2, 3):
    P(f'dai{k}', elev=6, azim=-10)(lambda k=k: dai(f'dai{k}', k, .88, .36, .046, .016, lua(k), wave=.018, n=80))
    def kh(k=k):   # bảng tên treo phao: hình tiếng huýt vẽ nét mảnh
        b = sculpt('bang', [(box((0, 0, -.03), .54, .275, .018, .03), '#fff4dc'), ([cap((q*.40, .27, -.03), (q*.40, .36, -.03), .009) for q in (-1, 1)], '#6a7a94'), ([ball((q*.40, .41, -.03), .055) for q in (-1, 1)], '#f08a4c'), ([cap((-.55, y, -.03), (.55, y, -.03), .022) for y in (-.28, .28)]+[cap((x, -.28, -.03), (x, .28, -.03), .022) for x in (-.55, .55)], '#3c80a6')], .011, tris_max=1100, ao=0, clay_amp=0, jitter=.008)
        return fuse(f'khe{k}', [b, dai('n', k, .88, .36, .014, .008, '#7c98b4', (0, 0, -.006), n=60)])
    P(f'khe{k}', elev=6, azim=-10)(kh)
@P('song', elev=6, azim=-8)
def f():   # sóng âm tỏa ra từ trán: năm vòng cung nối nhau
    out = []
    for i in range(5):
        r = .20+.165*i; A_ = np.radians(np.linspace(-34, 34, 12)); out.append(sculpt(f's{i+1}', [(tube([(r*math.cos(a), r*math.sin(a), 0) for a in A_], .017+.002*i), lambda P_, n, i=i: mix(('#2478c0', '#2f8cd0', '#2f9cd4', '#38acd8', '#48bcdc')[i], '#d8f4ff', ss(n[:, 1]*.6+n[:, 2]*.5, .55, 1)*.6))], .0065, tris_max=500, pivot=(0, 0, 0)))
    return out
@P('sang')
def f(): return sculpt('sang', [(tube([(-.16, .045, 0), (-.09, .012, 0), (0, 0, 0), (.09, .012, 0), (.16, .045, 0)], .020), lambda P_, n: mix('#ffb428', '#fff0a0', ss(n[:, 1]+n[:, 2]*.5, 0, 1)))]+[(cap((x*.7, -.05, 0), (x, -.11, 0), .012), '#ffc83c') for x in (-.17, 0, .17)], .007, tris_max=700)
P.run()
