import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch32/src/_raw/props'); PI2 = 2*math.pi
def phan(c=(0, 0, 0)):
    c = np.array(c)
    def f(P_, n): Q = P_-c; k = mix('#6e4830', '#a87848', ss(nz3(Q, 24, 2, 3), -.5, .6)); k = mix(k, '#f0d080', ss(nz3(Q*np.array([1, 5, 1]), 38, 5), .50, .72)*.8); return k
    return f
@P('dendo')   # đèn chụp đỏ mờ, xách tay: gốc ở quai cầm
def f():
    chup = lambda P_, n: mix('#ff6a4a', '#ffc08a', ss(-np.abs(P_[:, 1]+.085), -.045, .01))
    return [sculpt('khung', [(ring((0, -.012, 0), .030, .0045, 'z'), '#5a4a5c'), ([cyl((0, -.040, 0), (0, -.030, 0), .034, .012), cyl((0, -.150, 0), (0, -.136, 0), .046)], '#3c6c94'), ([cap((.040*math.cos(a), -.036, .040*math.sin(a)), (.044*math.cos(a), -.140, .044*math.sin(a)), .0036) for a in (.8, 2.36, 3.93, 5.5)], '#3c6c94')], .0040, tris_max=800),
            sculpt('chup', [([ell((0, -.088, 0), .036, .046, .036)], chup)], .0042, tris_max=300)]
@P('densan', elev=6)   # đèn sân kiểu cũ: cột xanh, bóng để hở nên hắt sáng cả lên trời
def f():
    q = [grid('glassyquang', lambda U, V_: np.stack([np.cos(U*PI2)*(.10+.52*V_), 1.50-1.46*V_, np.sin(U*PI2)*(.10+.40*V_)], 1), 18, 6, lambda P_, n: mix('#ffeeb0', '#ffd890', ss(P_[:, 1], 1.4, .2)), jitter=0)]
    return [sculpt('cot', [([cyl((0, 0, 0), (0, .05, 0), .13, .10), cyl((0, .04, 0), (0, 1.44, 0), .030, .024)], '#4a7ca0'), ([cyl((0, 1.42, 0), (0, 1.50, 0), .045, .085)], '#ffc84a'), ([cyl((0, 1.72, 0), (0, 1.76, 0), .10, .03)], '#4a7ca0')], .016, tris_max=700), sculpt('bong', [([ell((0, 1.61, 0), .095, .115, .095)], '#fff2c8')], .010, tris_max=300)]+q
def vet(name, q, w=.055, piv=None):   # vệt lăn trên cát: rãnh giữa phẳng, hai hàng dấu chân hai bên
    q = np.asarray(q, float); T_ = np.gradient(q, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; S = np.stack([-T_[:, 1], T_[:, 0]], 1); n = len(q)
    def f(U, V_): i = np.round(U*(n-1)).astype(int); p = q[i]+S[i]*((V_-.5)*2*w)[:, None]; return np.stack([p[:, 0], np.full(len(p), .004), p[:, 1]], 1)
    o = [grid(name, f, n, 5, lambda P_, m: '#a06c58' and mix('#a87460', '#8c5a50', ss(np.sin(P_[:, 0]*90+P_[:, 2]*70), -.3, .8)), wrap=False, jitter=0, flip=True)]
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]
    for k, l in enumerate(np.arange(.03, L[-1], .075)):
        i = min(n-1, int(np.searchsorted(L, l)))
        for s in (1, -1): c = q[i]+S[i]*s*(w+.035)+T_[i]*(.02*s); o.append(grid('d', lambda U, V_, c=c: np.stack([c[0]+np.cos(U*PI2)*.013*V_, np.full(len(U), .005), c[1]-np.sin(U*PI2)*.013*V_], 1), 6, 2, lambda P_, m: mix('#7c4e4c', '#7c4e4c', np.zeros(len(P_))), jitter=0, flip=False))
    return fuse(name, o, pivot=piv or (q[0][0], 0, q[0][1]))
@P('vetthang', elev=60, azim=0)
def f(): x = np.linspace(0, -2.04, 60); return vet('vet', np.stack([x, .016*np.sin(x*7)], 1))
LANG = [(0, 0), (-.34, .20), (-.62, -.02), (-.38, -.36), (.06, -.34), (.26, .02), (.02, .36), (.46, .48), (.86, .20), (.72, -.24)]   # giống LANG trong chapter-script.js
def spl(pts, k):
    n = len(pts); g = lambda i: np.array(pts[max(0, min(n-1, i))], float); u = k*(n-1); i = min(n-2, int(u)); t = u-i; a, b, c, d = g(i-1), g(i), g(i+1), g(i+2); return .5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
@P('vetvong', elev=60, azim=0)
def f(): return [vet(f'v{i+1}', [spl(LANG, (i+t)/9) for t in np.linspace(0, 1, 15)]) for i in range(9)]
@P('dongphan', elev=24)
def f(): return sculpt('dong', [([ell((0, .07, 0), .27, .10, .20), ell((.03, .15, 0), .19, .09, .15), ell((.0, .22, .01), .10, .06, .09), ell((-.22, .04, .08), .09, .05, .08)], phan())], .012, tris_max=900, clay_amp=.006)
@P('vien')
def f(): return sculpt('vien', [([ball((0, 0, 0), .135)], phan())], .0085, tris_max=1100, clay_amp=.0016, pivot=(0, 0, 0))
@P('mat', elev=4, azim=0)   # điều bọ hung thấy: không có từng ngôi sao, chỉ một dải sáng mờ
def f():
    def c(P_, n): q = (P_[:, 1]-.10*P_[:, 0]-.42*P_[:, 0]-.02); d = np.exp(-(q/.115)**2)*(.75+.25*ss(P_[:, 0], -.4, .4)); return mix(mix('#2c4c9c', '#4a74cc', ss(P_[:, 1], .4, -.4)), '#ffffff', d)
    o = [grid('troi', lambda U, V_: np.stack([np.cos(U*PI2)*.47*V_, np.sin(U*PI2)*.47*V_, np.full(len(U), .012)], 1), 40, np.linspace(0, 1, 16), c, jitter=0)]
    return o+[sculpt('vien', [(ring((0, 0, 0), .49, .030, 'z'), '#ffe2a8'), ([ell((-.40, -.60, 0), .060, .046, .02), ell((-.56, -.72, 0), .036, .028, .015)], '#ffe2a8')], .013, tris_max=1300)]
@P('khoidat', elev=10, azim=-10)   # khối đất cắt dọc: hố ăn của bọ hung, rồi mẩu nâu, rễ cỏ, mầm xanh
def f():
    lop = lambda P_, n: mix(mix(mix('#8a5444', '#a8684c', ss(P_[:, 1]+.03*np.sin(P_[:, 0]*9), .22, .30)), '#c88a5c', ss(P_[:, 1]+.03*np.sin(P_[:, 0]*7+1), .52, .58)), '#f0cc94', np.maximum(ss(P_[:, 1], .755, .785), ss(n[:, 1], .7, .95)*(P_[:, 1] > .7)))*(1-.10*ss(nz3(P_, 26), .3, .7))[:, None]
    U_ = [(-1.05, 0), (1.05, 0), (1.05, .80), (.20, .80), (.20, .50), (.38, .44), (.38, .10), (-.38, .10), (-.38, .44), (-.20, .50), (-.20, .80), (-1.05, .80)]
    out = [sculpt('dat', [([extr(U_, .40)], lop)], .024, tris_max=2600, clay_amp=.004), sculpt('nen', [([box((0, .39, -.215), 1.045, .385, .03, .01)], lambda P_, n: mix('#4c3034', '#6a4440', ss(P_[:, 1], 0, .7)))], .03, tris_max=300)]
    out += [sculpt('lap', [([ell((0, .70, 0), .185, .125, .17), ell((-.07, .80, .02), .10, .05, .11), ell((.08, .79, 0), .10, .05, .11)], lambda P_, n: mix('#b87a54', '#e8bc88', ss(n[:, 1], .1, .8)))], .014, tris_max=500, pivot=(0, .80, 0))]
    r = np.random.default_rng(4); s = []
    for k in range(34): a = r.uniform(0, PI2); q = r.uniform(.5, 1.0); s.append(ell((max(-.98, min(.98, (.44+.42*q*r.random())*(1 if k % 2 else -1))), r.uniform(.10, .70), .203), r.uniform(.018, .034), r.uniform(.014, .026), .012))
    out.append(sculpt('mun', [(s, '#6a4030')], .009, tris_max=1500, pivot=(0, .27, .2)))
    re, xs = [], np.linspace(-.92, .92, 12)
    for k, x in enumerate(xs):
        if abs(x) < .24: continue
        L = .30+.12*(k % 3); p = [(x+.03*math.sin(t*5+k), .79-L*t, .205) for t in np.linspace(0, 1, 6)]; re += tube(p, .0095, .004)+[cap(p[2], (p[2][0]+.07, p[2][1]-.09, .205), .006, .003), cap(p[3], (p[3][0]-.07, p[3][1]-.08, .205), .006, .003)]
    out.append(sculpt('re', [(re, '#ffe9c0')], .0058, tris_max=2600, pivot=(0, .79, .2)))
    def la(n, h, c0, c1, seed):
        g = np.random.default_rng(seed); V_ = []
        for k in range(n):
            x = g.uniform(-1.0, 1.0); x = x if abs(x) > .12 or n > 60 else .3; z = g.uniform(-.16, .17); H = h*g.uniform(.65, 1.15); a = g.uniform(-.35, .35); V_.append(cap((x, .78, z), (x+a*H*.5, .78+H*.6, z), .011, .009)); V_.append(cap((x+a*H*.5, .78+H*.6, z), (x+a*H*1.1, .78+H, z+.02), .009, .002))
        return V_, lambda P_, n_: mix(c0, c1, ss(P_[:, 1], .80, .80+h))
    out.append(sculpt('kho', [la(26, .13, '#c89a50', '#ffe49c', 2)], .0068, tris_max=1100, pivot=(0, .78, 0))); out.append(sculpt('co', [la(64, .27, '#2f8a58', '#a8e468', 3)], .0072, tris_max=3000, pivot=(0, .78, 0)))
    return out
P.run()
