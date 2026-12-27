# đồ vật chương 1 (mọi thứ di chuyển hay chạm được đều nặn riêng)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *
from chu3d import chu
P = Props('/home/user/book/ch01/src/_raw/props')
GOLD = metal('#eab23c', '#fff2b4', '#b8782c'); PAGE = lambda P, n: mix('#fdf3d8', '#fffdf4', ss(n[:,2]+n[:,1]*.3, .1, .9))
def seed_prims(c=(0,0,0), s=1.0, rot=0):   # hạt giống: hạt vàng có mầm cuộn
    x, y, z = c; a = math.radians(rot); q = lambda u, v, w=0: (x+(u*math.cos(a)-v*math.sin(a))*s, y+(u*math.sin(a)+v*math.cos(a))*s, z+w*s)
    return [([ell(q(0,0), .034*s, .044*s, .028*s, (0,0,rot)), cap(q(0,.02), q(.004,.052), .020*s, .006*s)], lambda P, n: mix('#f2a72e', '#fff3a6', ss(n[:,1]*.6+n[:,2]*.6, -.4, .9))), (tube([q(.002,.048), q(.010,.064,.002), q(.026,.070,.004), q(.034,.060,.006), q(.026,.052,.007)], .0052*s), '#7cc84c')]
@P('hat')
def f(): return sculpt('hat', seed_prims((0,0,0), 1.25), .0032, tris_max=900)
@P('hatbay')
def f():   # 30 hạt bay ra cửa sổ: 6 cụm, mỗi cụm 5 hạt
    out = []; r = np.random.default_rng(5)
    for g in range(6):
        o = []
        for k in range(5): o += seed_prims((r.uniform(-.17,.17), r.uniform(-.13,.13), r.uniform(-.08,.08)), .72, r.uniform(-50,50))
        out.append(sculpt(f'c{g}', o, .0048, tris_max=760, it=1))
    return out
def book_cover(y0, y1, w, d): return [box((s*w, (y0+y1)/2, 0), .012, (y1-y0)/2, d, .008) for s in (-1, 1)]
TEAL = lambda P, n: mix('#2f7f92', '#5cb2bc', ss(n[:,1]+n[:,2]*.4+nz3(P,14)*.3, -.3, 1.1))
@P('sachco')
def f():   # Cuốn Sách Cổ đứng, gáy sách quay ra trước
    H = .50; w, d = .085, .185
    corners = [box((s*(w+.004), y, z), .013, .034, .034, .008) for s in (-1,1) for y in (.034, H-.034) for z in (-d+.03,)]
    than = sculpt('than', [(book_cover(0, H, w, d), TEAL), (box((0,H/2,-.012), w-.010, H/2-.020, d-.020, .006), stripes('#fff6dc', '#e4cfa0', 210, 0)), (corners, GOLD)], .0055, tris_max=2300)
    band = [box((0,y,d+.012), w+.012, .011, .020, .008) for y in (.085, .20, .33, .43)]
    gay = sculpt('gay', [([box((0,H/2,d+.002), w+.008, H/2, .020, .016)], TEAL), (band, GOLD), (extr(star(.040,.020), .012, (0,.265,d+.024)), GOLD)], .0050, tris_max=1500)
    r_ = lambda x, y, tz, rz: box((x, y, d+.012), .036, .085, .008, .006, (tz, 0, rz))      # gáy rách: hai mép xoăn, chỉ khâu, hở ruột vàng sáng
    rach = sculpt('gayrach', [([box((0,.045,d), w+.008, .045, .018, .012), box((0,H-.04,d), w+.008, .040, .018, .012)], TEAL), ([box((-w+.010,.175,d+.020), .030,.085,.008,.006,(0,-38,6)), box((w-.006,.300,d+.024), .034,.095,.008,.006,(0,42,-7)), box((-w+.006,.385,d+.012), .022,.050,.008,.006,(0,-30,-10)), box((w-.004,.140,d+.014), .020,.045,.008,.006,(0,34,12))], lambda P, n: mix('#2f7f92', '#e8c890', ss(-n[:,2], -.2, .4))), ([cap((-.03+.012*k, .13+.075*k, d-.004), (.032-.010*k, .16+.075*k, d-.002), .0055) for k in range(3)], '#e8604c')], .0050, tris_max=1700)
    ruot = sculpt('ruotsang', [(box((0,.26,d-.012), w-.016, .19, .008, .006), '#fff1a8')], .0060, tris_max=220)
    return [than, gay, rach, ruot]
@P('kesang')
def f():   # một hàng sách phép thuật phát sáng trên giá
    r = np.random.default_rng(3); x = -.74; o = []; cs = ['#f2b84c','#5fb0d8','#ef8a6c','#8cc87c','#b99be4','#fff0c0','#f29eb6']; k = 0
    while x < .72:
        t, h = r.uniform(.040,.075), r.uniform(.24,.335); c = cs[k % 7]
        if k == 9: x += .17; k += 1; continue
        o += [(box((x+t/2, h/2, .02), t/2*.93, h/2, .105, .006, (0,0,r.uniform(-1.5,1.5))), lit(c, '#fff6d8', .2, 1.3)), (box((x+t/2, h*.72, .126), t/2*.80, .010, .004, .002), GOLD)]; x += t+.004; k += 1
    return sculpt('hang', o, .0085, tris_max=2600, clay_amp=.001)
# ── quyển sách mở lớn: trang trái có tranh ếch và giếng, trang phải có câu ghép chữ
A_ = -18
def onpage(x, y, z=0): a = math.radians(A_); return (x, y*math.cos(a)-z*math.sin(a), y*math.sin(a)+z*math.cos(a))
def tilt(ob):
    a = math.radians(A_); M_ = Matrix.Rotation(a, 4, 'X'); ob.data.transform(M_); ob.data.update(); return ob
def bulge(P): x = np.abs(P); return .020+.040*np.clip(x/.12, 0, 1)**.6*np.clip((.68-x)/.62, .25, 1)
@P('sachmo')
def f():
    H, WD = .39, .645
    pr = [cap((s*(.05+.075*k), -H+.02, 0), (s*(.05+.075*k), H-.02, 0), .001) for s in (-1,1) for k in range(1)]
    cover = [box((0,0,-.014), WD+.028, H+.028, .014, .012)]
    pages = [box((s*(WD/2+.004), 0, .020), WD/2, H, .024, .014, (0, 0, 0)) for s in (-1, 1)]
    edge = lambda P, n: np.where((np.abs(n[:,2]) > .55)[:,None], mix('#fff6de', '#fffdf4', ss(np.abs(P[:,0]), 0, .3)), mix('#fff6dc', '#dcc594', ss(np.sin(P[:,2]*420), 0, 1)))
    cn = [box((s*(WD+.006), t*(H+.004), -.004), .045, .045, .020, .012) for s in (-1,1) for t in (-1,1)]
    bia = tilt(sculpt('bia', [(cover, TEAL), (pages, edge), (cn, GOLD), (cap((0,-H+.01,.028), (0,H-.01,.028), .006), '#d8bc88')], .0085, tris_max=2600, clay_amp=0, ao=0, jitter=0))
    # khung hoa văn mép trang và tranh nổi bên trái
    z = .049; fr = [box((s*.325, t*.335, z), .262, .0055, .004, .003) for s in (-1,1) for t in (-1,1)]+[box((s*.325+u*.262, 0, z), .0055, .335, .004, .003) for s in (-1,1) for u in (-1,1)]
    khung = tilt(sculpt('khung', [(fr, '#e0a850')], .0052, tris_max=1100, clay_amp=0))
    c = (-.325, 0)
    tranh = tilt(sculpt('tranh', [(ell((c[0], .055, z-.006), .235, .235, .010), grad('#cfeaf4', '#8fd0ee', -.16, .28)), ([ell((c[0]-.09,.19,z+.003), .055,.022,.008), ell((c[0]-.05,.205,z+.003), .040,.022,.008), ell((c[0]+.12,.15,z+.003), .045,.018,.008)], '#ffffff'), (ball((c[0]+.10,.215,z-.004), .030), '#ffd45c'),
        (ell((c[0], -.150, z-.004), .238, .100, .010), '#8cc860'), ([box((c[0], -.105, z+.004), .125, .075, .012, .014), ell((c[0],-.030,z+.004), .135,.028,.014)], stripes('#c4ccd4', '#a4b0c0', 46, 1)), (ell((c[0],-.028,z+.012), .105,.017,.010), '#3f6a8c'),
        ([ell((c[0]+.01,.010,z+.014), .058,.036,.018), ball((c[0]-.018,.044,z+.016), .019), ball((c[0]+.038,.044,z+.016), .019)], '#74c850'), ([ball((c[0]-.018,.047,z+.031), .009), ball((c[0]+.038,.047,z+.031), .009)], '#3a3444'), (ell((c[0]+.01,-.006,z+.024), .034,.012,.010), '#fff2c8')], .0050, tris_max=2600, clay_amp=.0004, ao=.12))
    INK = '#35507c'; zt = .050
    t1 = tilt(chu('chu1', 'Ếch ngồi', .118, .010, (.325, .205, zt), INK)); t2 = tilt(chu('chu2', 'đáy', .118, .010, (.168, .015, zt), INK))
    ow, oh, ox, oy = .125, .078, .425, .030
    o = tilt(sculpt('otrong', [([box((ox, oy+s*oh, zt), ow, .0085, .009, .006) for s in (-1,1)]+[box((ox+s*ow, oy, zt), .0085, oh, .009, .006) for s in (-1,1)], '#f0903c'), (box((ox, oy, zt-.006), ow-.006, oh-.006, .004, .003), '#ffe6b0')], .0052, tris_max=900, clay_amp=0))
    g = tilt(chu('giengchu', 'giếng', .118, .010, (ox+.005, .015, zt), INK)); v1 = tilt(chu('vang1', 'Ếch ngồi', .118, .016, (.325, .205, zt), '#d8601c', hi='#f08a24')); v2 = tilt(chu('vang2', 'đáy giếng', .118, .016, (.328, .015, zt), '#d8601c', hi='#f08a24'))
    net = tilt(sculpt('net', [(tube([(.08,-.155,zt), (.20,-.190,zt), (.33,-.160,zt), (.46,-.195,zt), (.57,-.150,zt)], .0085), '#5a7cc0'), ([ell((.325+q*.05,-.255,zt), .020,.010,.006,(0,0,q*30)) for q in (-1,1)]+[ball((.325,-.258,zt), .010)], '#7cb85c')], .0052, tris_max=700, clay_amp=0))
    return [bia, khung, tranh, t1, t2, o, g, v1, v2, net]
def the(name, text):
    ob = sculpt('go', [(box((0,.075,0), .118, .072, .026, .018), wood('#f2cc8c', '#d8a464', 34, amt=.5)), ([box((0,.075+s*.058,.0245), .100, .0040, .004, .003) for s in (-1,1)]+[box((s*.102,.075,.0245), .0040, .058, .004, .003) for s in (-1,1)], '#e08a4c')], .0055, tris_max=900); t = chu('chu', text, .112, .012, (0, .052, .024), '#35507c'); return fuse('the', [ob, t])
for nm, tx in (('thegieng','giếng'), ('theao','ao'), ('thenoi','nồi')): P(nm)(lambda nm=nm, tx=tx: the(nm, tx))
# ── Cây Thành Ngữ trong chậu sứ xanh trắng: 30 nụ, mỗi chương một lá
def branches():
    T_ = [((0,.30,0), (.02,.62,.01), .052, .040), ((.02,.62,.01), (-.02,.92,.0), .040, .030)]; tips = []
    for a, y, l, up in ((20,.55,.36,.22), (165,.60,.36,.24), (95,.66,.26,.26), (-50,.70,.32,.26), (215,.76,.32,.28), (40,.84,.30,.30), (140,.88,.28,.30), (-90,.86,.24,.30), (0,.92,.22,.36), (180,.92,.20,.36)):
        q = math.radians(a); b = (.02*(1-y), y, 0); m = (b[0]+math.cos(q)*l*.55, y+up*.40, math.sin(q)*l*.45); e = (b[0]+math.cos(q)*l, y+up, math.sin(q)*l*.75); T_ += [(b, m, .021, .015), (m, e, .015, .008)]; tips.append(e); tips.append((m[0], m[1]+.012, m[2]+.016)); tips.append((e[0]*.8+m[0]*.2+.03, e[1]*.8+m[1]*.2-.03, e[2]+.02))
    return T_, tips
def leaf(name, at, yaw, s=1.0, tiltz=0):
    pr = [ell((0,.115*s,0), .062*s, .110*s, .010*s), cap((0,0,0), (0,.05*s,0), .009*s, .010*s)]
    ob = sculpt(name, [(pr, lambda P, n: mix(mix('#4fae4c', '#c8f070', ss(P[:,1]/s, .02, .22)), '#fff6b0', ss(.006-np.abs(P[:,0]), 0, .005)*.8)), (cap((0,.02*s,.006*s), (0,.195*s,.009*s), .0045*s), '#f6f0a0')], .0052, tris_max=520, clay_amp=.0006); ob.data.transform(Matrix.Rotation(math.radians(tiltz), 4, 'Y') @ Matrix.Rotation(math.radians(yaw), 4, 'Z')); ob.location = B(at); return ob
@P('cay')
def f():
    T_, tips = branches(); pot = lathe(curve([(0,0), (.13,0), (.20,.10), (.215,.20), (.185,.29), (.205,.32), (.175,.325), (.16,.29), (0,.29)], 3))
    def potc(P, n): a = np.arctan2(P[:,0], P[:,2]); y = P[:,1]; w = np.sin(a*6+np.sin(y*40)*1.1); return np.where(((np.abs(y-.045) < .012) | (np.abs(y-.275) < .010) | ((w > .55) & (y > .08) & (y < .25)))[:,None], hexrgb('#3f74b8'), mix('#f4f8fc', '#ffffff', ss(n[:,1], -.4, .6)))
    chau = sculpt('chau', [(pot, potc), (ell((0,.292,0), .160,.022,.160), '#8a6a5c')], .0060, tris_max=3000)
    than = sculpt('than', [([cap(*b) for b in T_]+[cap((0,.28,0), (0,.34,0), .085, .050)], lambda P, n: mix('#8a6250', '#caa078', ss(n[:,0]*-.4+n[:,2]*.6+nz3(P*np.array([1,.3,1]), 22)*.6, -.5, .9)))], .0080, tris_max=2300)
    nu = join([sculpt('n', [([ell((x,y+.012,z), .0125,.018,.0125) for x, y, z in tips], lambda P, n: mix('#8fcf5c', '#e8f49c', ss(n[:,1], -.3, .9)))], .0052, tris_max=1500, clay_amp=.0004)], 'nu')
    e = tips[3]; la = leaf('la1', (e[0], e[1]+.01, e[2]+.04), 14, 1.5, 12); return [chau, than, nu, la]
@P('trangbay')
def f():   # một trang sách bay đi, hai nửa vỗ như cánh
    out = []
    for s, nm in ((-1,'canhT'), (1,'canhP')): out.append(sculpt(nm, [(box((s*.115,0,0), .113,.150,.0065,.006), PAGE), ([box((s*.112,.085-.046*k,.0075), .078-.014*(k%2),.0052,.003,.002) for k in range(4)], '#7f93bc'), ([box((s*.118,t*.132,.0070), .092,.0040,.003,.002) for t in (-1,1)], '#e8b45c')], .0050, tris_max=620, pivot=(0,0,0), clay_amp=.0006))
    return out
from duong import DUONG, HATS
@P('duongsang')
def f():   # những đốm sáng dẫn đường dọc thành giếng (đặt ở gốc toạ độ, mỗi đốm một nút)
    out = []
    for k, p in enumerate(HATS): o = sculpt(f'd{k:02d}', [(ball((0,0,0), .036), lambda P, n: mix('#ffd23c', '#fffbd0', ss(n[:,2]+n[:,1]*.4, -.2, .8)))], .0075, tris_max=150, clay_amp=0); o.location = B(p); out.append(o)
    return out
P.run()
