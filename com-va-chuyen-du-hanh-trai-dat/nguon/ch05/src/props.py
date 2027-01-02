# đồ vật chương 5
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *
import dat as D
P = Props('/home/user/book/ch05/src/_raw/props')
def dai(name, Q, w, nv=None, seed=1, cao=.06, m=9, H0=None, gn=.10):      # dải nước ôm theo đường Q (Nx3): mặt cong, vệt trắng, chỗ dốc thì trắng xóa; gốc ở đầu trên
    Q = np.asarray(Q, float); N_ = len(Q); T = np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1)[:,None]; H = np.stack([-T[:,2], 0*T[:,0], T[:,0]], 1); hl = np.linalg.norm(H, axis=1)
    for i in range(N_):
        if hl[i] < .12: H[i] = H[i-1] if i else H[np.argmax(hl > .12)]
        else: H[i] /= hl[i]
    if H0: H = np.tile(np.array(H0, float), (N_, 1))
    for _ in range(3): H[1:-1] = (H[:-2]+H[1:-1]+H[2:])/3
    H /= np.linalg.norm(H, axis=1)[:,None]; U_ = np.cross(H, T); U_ *= np.where(U_[:,1:2]+.35*U_[:,2:3] < 0, -1, 1); w = np.broadcast_to(np.asarray(w, float), (N_,)); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]
    def f(u, v):
        k = v*(N_-1); i = np.clip(k.astype(int), 0, N_-2); t = (k-i)[:,None]; L = lambda A: A[i]*(1-t)+A[i+1]*t; x = (u*2-1); ww = np.interp(k, np.arange(N_), w)*(1+gn*np.sin(k*.9+seed)); return L(Q)+L(H)*(x*ww)[:,None]+L(U_)*(cao*(1-np.abs(x)**2.4)*1.2-.035)[:,None]
    doc = np.clip(-T[:,1], 0, 1)
    def col(P_, n):
        d = np.argmin(((P_[:,None,:]-Q[None])**2).sum(-1), 1); dd = doc[d]; off = ((P_-Q[d])*H[d]).sum(-1)/w[d]; v = np.sin(off*9+nz3(np.stack([off*2, s[d]*1.1, 0*off], 1), 1.4, seed)*3.2); c = mix(mix('#3f9fd6', '#86d2f2', ss(nz3(np.stack([off*2.5, s[d]*1.3, 0*off],1), 1.5, seed+3), -.4, .5)), '#f4fdff', ss(v, .72, .95)*.75); c = mix(c, '#eefaff', ss(dd*.75+.45*v*dd, .45, .95)*.72); return mix(c, '#d8f3fc', ss(np.abs(off), .72, 1.0)*.7)
    ob = grid(name, f, m, nv or N_, col, wrap=False); set_pivot(ob, tuple(Q[0])); return ob
@P('suoi')
def f():      # dòng nước chảy trong máng bậc thang: 14 khúc s1…s14, gốc món ở (0,0,0) của khu b
    Q = D.dong(); n = 14; out = []
    for k in range(n): a, b = k*10, k*10+11; q = Q[a:min(b, len(Q))]; out.append(dai(f's{k+1}', q, np.linspace(.30+.012*k, .30+.012*(k+1), len(q)), seed=k+1))
    return out
def duong(P_, n=8): return D.cr(P_, n)
@P('thac')
def f():      # nước đổ từ hai vách đá xuống lòng biển: trai1…3, phai1…3 (gốc: tâm khu c)
    out = []
    for t, x, zt, yt, S in (('trai', -5.0, -3.66, 2.25, [(-4.9,-1.55,-4.3), (-4.0,-1.85,-4.9), (-2.8,-2.1,-5.8), (-1.6,-2.35,-6.7), (-.6,-2.5,-7.6)]), ('phai', 6.0, -3.76, 1.98, [(5.9,-1.55,-4.4), (5.0,-1.85,-5.0), (3.8,-2.1,-5.8), (2.6,-2.35,-6.7), (1.6,-2.5,-7.6)])):
        T_ = duong([(x,yt-.06,zt-.36), (x,yt-.01,zt-.22), (x,yt-.10,zt-.05), (x,yt-.45,zt+.06), (x+.02,yt-1.3,zt+.10), (x,.0,zt+.11), (x,-.8,zt+.12), (x,-1.5,zt+.13)], 7)
        for k, (a, b) in enumerate(((0,27), (26,50))): q = T_[a:b]; out.append(dai(f'{t}{k+1}', q, np.linspace([.24,.29][k], [.29,.38][k], len(q)), seed=3+(t == 'phai')*5, cao=.09, H0=(-1,0,0), gn=0))
        q = duong(S, 8); out.append(dai(f'{t}3', q, np.linspace(.42, .75, len(q)), seed=9, cao=.09))
    return out
TR = lambda c0, c1, c2=None: (lambda P, n: mix(c0, c1, ss(n[:,1]+n[:,2]*.25+nz3(P, 3)*.12, -.55, .65)))
@P('hoi')
def f(): return sculpt('hoi', [([ell((0,0,0), .30,.27,.27), ell((.22,.07,.05), .21,.19,.19), ell((-.22,.04,.06), .22,.20,.20), ell((.04,.20,.0), .21,.18,.19), ell((-.05,-.10,.16), .18,.16,.15)], TR('#c8def2', '#ffffff'))], .024, tris_max=800, clay_amp=0)
@P('may')
def f():      # đám mây trắng nhỏ mới đọng
    return sculpt('may', [([ell((0,0,0), .62,.34,.36), ell((.52,-.05,.04), .40,.25,.28), ell((-.52,-.06,.05), .42,.26,.29), ell((.20,.24,0), .36,.28,.28), ell((-.24,.20,.04), .34,.26,.28), ell((0,-.06,.22), .42,.22,.22)], TR('#a9c4e2', '#ffffff'))], .040, tris_max=900, clay_amp=.003)
@P('mayd')
def f():      # mây mưa dày: bụng phẳng xám lam, đỉnh trắng bông
    L = [ell((x,y,z), a,b,c) for x,y,z,a,b,c in ((0,0,0,1.25,.48,.75), (1.15,-.06,.05,.85,.38,.60), (-1.2,-.05,.08,.90,.40,.62), (.45,.42,0,.72,.50,.58), (-.55,.38,.02,.70,.46,.56), (1.75,-.14,0,.52,.26,.42), (-1.85,-.14,0,.55,.27,.42), (.1,.06,.48,.80,.34,.40), (-.95,.12,.42,.55,.30,.34), (.98,.10,.42,.52,.30,.34), (-.02,.66,-.05,.44,.32,.4))]
    return sculpt('mayd', [(L, lambda P, n: mix(mix('#829cc8', '#b0c4de', ss(n[:,1]+nz3(P, 1.8)*.15, -.9, .0)), '#f2f6fb', ss(n[:,1]+n[:,2]*.15+P[:,1]*.35+nz3(P, 2)*.12, .0, .85)))], .070, tris_max=1100, clay_amp=.006)
NUOC = lambda P, n: mix(mix('#5fb6e6', '#a8e4fa', ss(n[:,1]+n[:,2]*.3, -.5, .6)), '#ffffff', ss(n[:,1]*.6-n[:,0]*.45+n[:,2]*.55, .84, .95))
@P('giot')
def f(): return sculpt('giot', [([ell((0,0,0), .034,.040,.030), cap((0,.01,0), (0,.085,0), .026,.006)], NUOC)], .0052, tris_max=300, clay_amp=0)      # giọt trượt trên vỏ bong bóng
@P('dau')
def f(): return sculpt('dau', [([ell((0,.17,0), .18,.17,.17), cap((0,.24,0), (0,.47,0), .125,.018)], NUOC)], .0120, tris_max=800, clay_amp=0)      # giọt nước lớn bé dắt đi
@P('song')
def f():      # một con sóng: lưng xanh, ngọn trắng cuộn, hai đầu thon
    X = lambda u: (u*2-1)*2.9
    def g(u, v):
        x = X(u); e = (1-np.abs(u*2-1)**2.2); a = v*math.pi*1.12; rr = .30*e+.004; return np.stack([x, np.sin(a)*rr*1.0*(1+.10*np.sin(x*2.1)), .30*np.sin(x*.8)+(-np.cos(a)*1.25+.50*v*v)*rr*(1.1+.1*np.sin(x*3))], 1)
    return grid('song', g, 42, 11, lambda P, n: mix(mix('#3f9fd4', '#8ad8f4', ss(P[:,1], .0, .16)), '#ffffff', ss(P[:,1]+.06*nz3(P, 5)+n[:,2]*.06, .10, .20)), wrap=False, flip=True)
@P('vienbot')
def f():      # dải bọt trắng dọc mép mỏm đá (gốc: tâm khu c, mặt nước y 0)
    xs = np.linspace(-6.4, 6.4, 60); L = []
    for i, x in enumerate(xs): L.append(ell((x, .0, -float(D.mep(12+x))-.62-.12*math.sin(x*2.3)), .17+.05*math.sin(i*1.7), .05, .11+.04*math.sin(i*2.9)))
    return sculpt('vienbot', [(L, '#f6fdff')], .034, tris_max=1300, clay_amp=0)
MUOI = lambda P, n: mix(mix('#a6cdf0', '#ffffff', ss(n[:,1]*.8+n[:,2]*.5, -.6, .5)), '#ffd6cc', ss(nz3(P, 14), .2, .55)*.5)
@P('damuoi')
def f():      # tảng đá hai bậc có vân muối trắng, hạt muối nằm trên hai bậc
    V_ = lambda P, n: mix(mix(mix('#4a7db4', '#7fb0d4', ss(n[:,1]*.8+n[:,2]*.3+nz3(P, 5)*.25, -.5, .7)), '#f2d2b8', ss(nz3(P, 2.6, 8), .2, .5)*.45), '#ffffff', ss(np.abs(np.sin(P[:,1]*6.5+P[:,0]*2.4+nz3(P, 2.0)*1.1)), .955, .985))
    return sculpt('damuoi', [([box((-.20,.11,.10), .62,.14,.34,.05,(0,3,1)), box((.42,.10,.08), .44,.13,.33,.05,(0,-5,-1)), box((-.16,.36,-.15), .46,.26,.22,.06,(0,-5,-1)), box((.28,.33,-.13), .32,.24,.23,.06,(0,6,1)), box((-.80,.07,.02), .18,.12,.20,.05,(0,20,4)), box((.84,.06,.04), .16,.10,.18,.05,(0,-18,-5))], V_)], .016, tris_max=4200, clay_amp=.005)
@P('hmuoi')
def f(): return sculpt('hmuoi', [([box((0,.062,0), .062,.060,.060,.010,(0,24,0)), box((.058,.040,.030), .036,.036,.036,.007,(12,50,8)), box((-.048,.036,.040), .032,.032,.032,.007,(-10,10,12))], MUOI)], .0062, tris_max=520, clay_amp=0)
@P('rai')
def f():      # rãnh nước: r1 trên đá, r2 qua mặt mỏm, r3 rơi xuống biển (gốc: gốc tảng đá)
    Qs = duong([(.02,.635,-.16), (.30,.635,-.17), (.52,.60,-.18), (.66,.36,-.18), (.80,.22,-.20), (1.00,.045,-.30), (1.10,.035,-.52), (1.15,.035,-.78), (1.17,-.06,-1.02), (1.18,-.45,-1.18)], 7)
    return [dai(f'r{k+1}', Qs[a:b], np.linspace(.08+.025*k, .105+.025*k, b-a), seed=k+2, cao=.022, m=7) for k, (a, b) in enumerate(((0,29), (28,50), (49,64)))]
@P('gon')
def f(): return sculpt('gon', [(ring((0,0,0), .30, .012, axis='y', n=40), '#ffffff')], .0090, tris_max=500, clay_amp=0)      # gợn nước tròn nằm trên mặt nước
@P('tem')
def f():      # hình dán: đại dương đầu tiên
    return sculpt('tem', [(cyl((0,0,-.006), (0,0,.006), .058,.058, n=30), '#fffaf0'), (cyl((0,0,.004), (0,0,.014), .049,.049, n=30), lambda P, n: mix('#2f8fd0', '#aee4f8', ss(P[:,1], -.006, .004))), ([ell((x,y,.015), .0135,.0085,.004) for x, y in ((-.012,.028), (.002,.032), (.014,.027))], '#ffffff'), ([cap((-.040+.016*i,-.004-.013*j+(.005 if i % 2 else 0),.015), (-.024+.016*i,-.004-.013*j+(0 if i % 2 else .005),.015), .0030) for j in range(3) for i in range(5) if abs(-.032+.016*i) < .046-.007*j], '#ffffff')], .0030, tris_max=1000, clay_amp=0)
P.run()
