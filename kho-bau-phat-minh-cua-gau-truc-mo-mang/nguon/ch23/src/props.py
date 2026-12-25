import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch23/src/_raw/props')
def lt(c, k=.3): return '#%02x%02x%02x' % tuple(int(v*255) for v in mix(c, '#ffffff', np.array([k]))[0])
STEEL = lambda P_, n: mix('#7c98b0', '#f8fcfe', ss(n[:,0]*.7+n[:,1]*.45+n[:,2]*.25, -.6, .8))
MILK = lambda P_, n: mix('#f4ecdc', '#ffffff', ss(n[:,1]+n[:,2]*.4, -.5, .7))
def skin(hx, hy, hz, cy=None):   # carton skin in real layers (cream body, blue band, green hill band), so that the colours keep crisp edges
    y = lambda t: 2*hy*t; b = lambda y0, y1, e: box((0,(y0+y1)/2,0), hx+e, (y1-y0)/2, hz+e, .0045)
    return [(b(0, 2*hy, 0), '#fffaf0'), (b(y(.03), y(.60), .0028), '#62b2de'), (b(y(.03), y(.24), .0050), '#7cc46c'), (b(y(.70), y(.76), .0024), '#f0907c')]
def cowmark(x, y, z, s=1.0): return [([ell((x,y,z), .018*s,.013*s,.003), ell((x+.018*s,y+.012*s,z), .0095*s,.0085*s,.003)]+[box((x+q*.011*s,y-.014*s,z), .003*s,.008*s,.002,.001) for q in (-1,1)], '#fffdf6'), ([ell((x-.005*s,y+.003*s,z+.0025), .007*s,.005*s,.002), ell((x+.008*s,y-.003*s,z+.0025), .004*s,.004*s,.002)], '#5c4a60')]
@P('hopsua')
def f():   # one-litre style carton, own design (sky, hill, little cow), closed cap on top
    return sculpt('hop', skin(.05,.105,.036)+[(cyl((.022,.208,0), (.022,.228,0), .015), '#e8705c'), (box((-.012,.2125,0), .02,.0035,.03,.002), '#e4f0f0')]+cowmark(-.004,.085,.0395,1.3), .0036, tris_max=2600, clay_amp=0)
@P('lycsua')
def f(): return [sculpt('sua', [(cyl((0,.008,0), (0,.075,0), .026,.031), MILK)], .005, tris_max=500), sculpt('glass', [(lathe([(0,0), (.03,0), (.037,.1), (.033,.1), (.028,.008), (0,.008)]), '#d8f0f8')], .0052, tris_max=700, clay_amp=0)]
# ── khu b · hộp bốn góc nhọn
def tetra(s, c=(0,0,0)):   # tetrahedron: bottom edge along x, top edge along z, rests on one face after rotation
    h = s*.5; T = np.array([(-h,-h*.707,0), (h,-h*.707,0), (0,h*.707,h), (0,h*.707,-h)])+np.array(c); F = [(0,1,2), (0,3,1), (0,2,3), (1,3,2)]; cen = T.mean(0); N_ = []
    for a, b, d in F:
        n = np.cross(T[b]-T[a], T[d]-T[a]); n /= np.linalg.norm(n); n = n if n @ (T[a]-cen) > 0 else -n; N_.append((n, n @ T[a]))
    def sdf(Q): return np.max(np.stack([Q@n-d for n, d in N_], 1), 1)
    def mesh(bm):
        v = [bm.verts.new(B(tuple(p))) for p in T]
        for a, b, d in F: bm.faces.new([v[a], v[b], v[d]])
    return dict(sdf=sdf, mesh=mesh)
TC = (('#5aa8d4','#fffaf0'), ('#f0907c','#fff6e4'), ('#7cbf8c','#fffaf0'))
def tdots(s, c, col):   # round cream spots on the four faces
    h = s*.5; T = np.array([(-h,-h*.707,0), (h,-h*.707,0), (0,h*.707,h), (0,h*.707,-h)])+np.array(c); return ([ell(tuple(T[list(f)].mean(0)+d*(T[f[0]]-T[list(f)].mean(0))), r*s, r*s, r*s) for f in ((0,1,2),(0,3,1),(0,2,3),(1,3,2)) for d, r in ((0,.085),)], col)
for k, (a, b) in enumerate(TC): P(f'tu{k+1}')(lambda a=a, b=b: sculpt('t', [(tetra(.17), a), tdots(.17, (0,0,0), b), ([box((0,-.06,0), .084,.006,.004,.002), box((0,.06,0), .004,.006,.084,.002)], lt(a,.55))], .0044, tris_max=1300, clay_amp=0))
@P('mayong')
def f():   # Erik's bench rig: paper roll on top, paper tube coming down, two pairs of wooden clamps (gear and bicycle chain on the side)
    W_ = wood('#d8a870','#8e6248',40,1)
    fr = sculpt('khung', [([box((s*.25,.4,-.03), .022,.4,.026,.008) for s in (-1,1)]+[box((0,.78,-.03), .28,.024,.03,.01), box((0,.018,0), .3,.018,.13,.01)], W_), (ring((.31,.42,.0), .075,.013,axis='x',n=20), '#4a94ac'), (ring((.31,.66,.0), .04,.011,axis='x',n=16), '#4a94ac'), ([cap((.312,.42+.07,s*.072), (.312,.66,s*.04), .006) for s in (-1,1)], '#6a7890'), ([box((.31,.42+.088*math.cos(a),.088*math.sin(a)), .012,.012,.012,.004) for a in np.linspace(0,6.28,12,endpoint=False)], '#4a94ac')], .0092, tris_max=2600)
    cuon = sculpt('cuon', [(cyl((-.14,.86,-.02), (.14,.86,-.02), .085), lambda P_, n: mix('#f0dcae', '#fffaf0', ss(np.sin(np.hypot(P_[:,1]-.86,P_[:,2]+.02)*420), -.4, .6)*(np.abs(P_[:,0]) > .134)+(np.abs(P_[:,0]) <= .134)*.85)), (cyl((-.23,.86,-.02), (.23,.86,-.02), .02), '#a87c58'), ([box((s*.23,.83,-.03), .016,.05,.022,.006) for s in (-1,1)], W_)], .0082, tris_max=1100, pivot=(0,.86,-.02))
    ong = sculpt('ong', [(cyl((0,.18,.01), (0,.8,.01), .056), '#fffaf0'), ([cyl((0,y,.01), (0,y+.03,.01), .0585) for y in (.24,.34,.44,.54,.64,.74)], '#7cc0e4')], .0072, tris_max=900, clay_amp=0, pivot=(0,.8,.01))
    kn = sculpt('ngang', [([box((s*.15,.36,.01), .07,.022,.035,.008) for s in (-1,1)], '#f0b84a'), ([cap((s*.21,.36,.01), (s*.25,.36,-.01), .014) for s in (-1,1)], '#7c8ca4')], .0062, tris_max=700, pivot=(0,.36,.01))
    kd = sculpt('doc', [(box((0,.5,.125), .035,.022,.05,.008), '#e8705c'), (box((0,.5,-.085), .035,.022,.03,.008), '#e8705c')], .0062, tris_max=600, pivot=(0,.5,.01))
    return [fr, cuon, ong, kn, kd]
@P('giolucgiac')
def f():   # six-sided basket packed with pointed cartons
    hx = [(math.cos(a)*.19, math.sin(a)*.19) for a in np.linspace(0, 2*math.pi, 6, endpoint=False)]; W_ = wood('#e0b478','#a8743f',44,0)
    side = [cap((hx[k][0],y,hx[k][1]), (hx[(k+1)%6][0],y,hx[(k+1)%6][1]), .013) for k in range(6) for y in (.02,.07,.12)]; pk = []
    for k in range(6): a = math.pi/6+k*math.pi/3; pk += [(tetra(.17, (math.cos(a)*.1,.1,math.sin(a)*.1)), TC[k%3][0]), tdots(.17, (math.cos(a)*.1,.1,math.sin(a)*.1), '#fffaf0')]
    return sculpt('gio', [(side, W_), ([cap((x,.01,z), (x,.13,z), .014) for x, z in hx], W_), (extr(hx, .012, (0,.012,0), (90,0,0)), W_)]+pk+[(tetra(.15, (0,.135,0)), '#f0b84a')], .0062, tris_max=4200, clay_amp=0)
# ── khu c · mô hình máy: sữa chạy trong ống kín, hộp đỏ thật nóng, hộp xanh làm nguội
PX = [(-.44,.36), (-.36,.36), (-.36,.2), (-.28,.2), (-.28,.36), (-.2,.36), (-.2,.2), (-.12,.2), (-.12,.36), (-.02,.36), (.06,.36), (.06,.2), (.14,.2), (.14,.36), (.22,.36), (.22,.2), (.3,.2), (.3,.36), (.42,.36), (.42,.26)]
NS = 10
@P('mohinh')
def f():
    base = sculpt('de', [(box((0,.018,0), .54,.018,.13,.012), '#4a8ca4'), (box((0,.25,-.05), .54,.235,.012,.012), '#fffaf0'), (lathe([(0,.36), (.06,.36), (.075,.38), (.075,.5), (.06,.52), (0,.52)], (-.47,0,.0)), STEEL), (box((-.47,.19,0), .02,.17,.02,.006), '#8ca4b8'), (cap((-.47,.37,0), (-.44,.36,.02), .02), STEEL), (box((.42,.24,.02), .024,.03,.024,.006), STEEL)], .0078, tris_max=2600, clay_amp=0)
    nong = sculpt('nong', [(box((-.24,.28,-.026), .155,.125,.012,.02), '#f58a6c'), ([ell((-.24+.05*k,.115,-.012), .02,.034,.006) for k in (-2,-1,0,1,2)], '#ffc65c')], .0066, tris_max=900, clay_amp=0)
    ng = sculpt('nguoi', [(box((.18,.28,-.026), .155,.125,.012,.02), '#6ab4e4'), ([box((.18+.1*k,.115,-.012), .024,.0045,.005,.002,(0,0,a)) for k in (-1,0,1) for a in (0,60,120)], '#ffffff')], .0056, tris_max=1300, clay_amp=0)
    pts = [(x,y,.02) for x, y in PX]; gl = sculpt('glass', [(tube(pts, .0215), '#d4eef8')], .0066, tris_max=2400, clay_amp=0); out = [base, nong, ng, gl]
    seg = [(pts[i], pts[i+1]) for i in range(len(pts)-1)]; L = [math.dist(a, b) for a, b in seg]; tot = sum(L)
    def at(d):
        for (a, b), l in zip(seg, L):
            if d <= l: return tuple(a[i]+(b[i]-a[i])*d/l for i in range(3))
            d -= l
        return seg[-1][1]
    for s in range(NS):
        d0, d1 = tot*s/NS, tot*(s+1)/NS; q = [at(d0)]; acc = 0
        for (a, b), l in zip(seg, L):
            acc += l
            if d0 < acc < d1: q.append(b)
        q.append(at(d1)); c = ('#fffdf6','#ffe0c4','#ffc8a0','#ffc8a0','#ffdcc0','#fdf4ea','#e4f2fa','#dceffa','#eef8fc','#ffffff')[s]; out.append(sculpt(f's{s}', [(tube(q, .0135), c)], .0046, tris_max=620, clay_amp=0))
    out.append(sculpt('nhietke', [(box((-.03,.3,-.03), .026,.15,.01,.01), '#fffaf0'), (ball((-.03,.175,-.012), .022), '#e8503c'), ([box((-.012,.22+.03*k,-.018), .006,.002,.003,.001) for k in range(6)], '#5a5470')], .0052, tris_max=900, clay_amp=0))
    out.append(sculpt('thuyngan', [(cyl((-.03,.18,-.014), (-.03,.41,-.014), .008), '#e8503c')], .0042, tris_max=300, clay_amp=0, pivot=(-.03,.18,-.014)))
    return out
# ── ba lớp vỏ hộp: tấm lớn dựng trên giá
@P('giavo')
def f(): return sculpt('gia', [([box((0,.02,-.02), .3,.02,.11,.01), box((0,.05,.07), .3,.022,.012,.006)], wood('#d8a870','#8e6248',40,0)), ([cap((s*.22,.03,-.06), (s*.2,.4,-.1), .014) for s in (-1,1)]+[cap((-.21,.39,-.1), (.21,.39,-.1), .012)], '#4a94ac')], .0074, tris_max=1400)
@P('lopgiay')
def f(): return sculpt('l', [(box((0,0,-.002), .15,.19,.010,.006), '#e8cfa0'), (box((0,0,.008), .142,.182,.005,.003), '#6ab8e0'), (extr([(-.142,-.182),(.142,-.182),(.142,-.075),(.08,-.05),(.02,-.07),(-.05,-.045),(-.142,-.08)], .010, (0,0,.011)), '#7cc46c')]+cowmark(.0,-.01,.0165,4.2)+[(ell((.09,.12,.014), .026,.026,.006), '#ffd85a')], .0052, tris_max=2600, clay_amp=0)
@P('lopnhom')
def f(): return sculpt('l', [(box((0,0,0), .15,.19,.0065,.004), '#c4d2de'), ([cap((-.1,-.1+.13*k,.006), (.02+.03*k,.02+.13*k,.006), .010) for k in range(2)]+[cap((.02,-.13,.006), (.11,-.04,.006), .008)], '#ffffff'), ([box((0,s*.186,0), .153,.006,.0085,.003) for s in (-1,1)], '#9cb2c4')], .0048, tris_max=1100, clay_amp=0)
@P('lopnhua')
def f(): return [sculpt('glass', [(box((0,0,0), .15,.19,.007,.005), '#a8e4e8')], .0056, tris_max=500, clay_amp=0), sculpt('vien', [([box((0,s*.187,0), .153,.006,.0085,.003) for s in (-1,1)]+[box((s*.147,0,0), .006,.19,.0085,.003) for s in (-1,1)], '#5ab8c4'), ([cap((-.09,-.02,.008), (.02,.12,.008), .0045), cap((-.04,-.07,.008), (.07,.07,.008), .0045)], '#ffffff')], .005, tris_max=900, clay_amp=0)]
# ── vỏ hộp uống xong: bốn tai, thân bẹp lại · thùng tái chế
@P('vohop')
def f():
    body = sculpt('than', [*skin(.053,.099,.036)]+cowmark(0,.08,.0395,1.3)+[(box((0,.1985,0), .05,.0025,.033,.002), '#dfe8ec')], .0036, tris_max=2400, clay_amp=0, pivot=(0,.1,0))
    e = lambda n, x, y, s: sculpt(n, [(extr([(-.026,0), (.026,0), (0,s*.036)], .006, (x,y,0), (0,90,0)), '#e4f0f0')], .004, tris_max=260, clay_amp=0, pivot=(x,y,0))
    return [body, e('t1',-.056,.196,-1), e('t2',.056,.196,-1), e('t3',-.056,.004,1), e('t4',.056,.004,1)]
@P('thungtaiche')
def f():   # recycling bin, open top, three chasing arrows of our own drawing
    A = []
    for k in range(3):
        a = math.radians(90+120*k); b = a-math.radians(88); p = [(.062*math.cos(a+(b-a)*t), .062*math.sin(a+(b-a)*t)) for t in np.linspace(0,1,6)]; A += [cap((p[i][0],.22+p[i][1],.166-.0), (p[i+1][0],.22+p[i+1][1],.166), .011) for i in range(5)]; q = p[-1]; d = (math.sin(b), -math.cos(b)); A.append(extr([(q[0]+d[0]*.036,q[1]+d[1]*.036+.22), (q[0]+math.cos(b)*.027,q[1]+math.sin(b)*.027+.22), (q[0]-math.cos(b)*.027,q[1]-math.sin(b)*.027+.22)], .018, (0,0,.168)))
    return sculpt('thung', [([box((0,.2,.145), .17,.2,.012,.008), box((0,.2,-.145), .17,.2,.012,.008), box((.165,.2,0), .012,.2,.15,.008), box((-.165,.2,0), .012,.2,.15,.008), box((0,.012,0), .17,.012,.15,.006)], '#4f9e7c'), ([box((0,.4,s*.15), .185,.018,.018,.008) for s in (-1,1)]+[box((s*.172,.4,0), .018,.018,.16,.008) for s in (-1,1)], '#7cc4a0'), (A, '#fffaf0')], .0078, tris_max=3200)
P.run()
