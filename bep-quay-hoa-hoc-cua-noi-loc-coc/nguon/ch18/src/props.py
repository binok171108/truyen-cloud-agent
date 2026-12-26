import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch18/src/_raw/props')
WHITE = lambda P_, n: mix('#e9e4dc', '#fffefa', ss(n[:, 1]*.6+n[:, 2]*.3+nz3(P_, 30)*.2, -.3, .8)); WD = wood('#e2ae74', '#b07a48')
BUM = lambda c, d: lambda P_, n: mix(d, c, ss(n[:, 1]*.5+n[:, 2]*.5, -.6, .5))
def dia(name, R, y, col, n=30, dome=.0):   # mặt nước tròn
    return grid(name, lambda u, v: np.stack([R*v*np.cos(u*2*math.pi), y+dome*(1-v*v), R*v*np.sin(u*2*math.pi)], 1), n, 5, col)
def tien(name, prof, band, c, d, cb, n=34, inn=None):   # vật tiện tròn vẽ sắc nét: prof đi từ đáy ngoài lên miệng rồi vào trong; band = (y0, y1) dải màu ngoài
    pr = np.array(prof, float); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(pr, axis=0).T))]); L /= L[-1]; top = L[int(np.argmax(pr[:, 1]))]
    oy = lambda y: float(np.interp(y, pr[:int(np.argmax(pr[:, 1]))+1, 1], L[:int(np.argmax(pr[:, 1]))+1])); vs = sorted(set(np.round(L, 4)) | {round(oy(y)+q*.004, 4) for y in band for q in (-1, 1)})
    f = lambda u, v: np.stack([np.interp(v, L, pr[:, 0])*np.cos(u*2*math.pi), np.interp(v, L, pr[:, 1]), np.interp(v, L, pr[:, 0])*np.sin(u*2*math.pi)], 1); lo, hi = band
    rin = lambda P_: np.interp(P_[:, 1], pr[:int(np.argmax(pr[:, 1]))+1, 1], pr[:int(np.argmax(pr[:, 1]))+1, 0])
    def col(P_, n_):
        r = np.hypot(P_[:, 0], P_[:, 2]); out = r > rin(P_)-.004; k = mix(d, c, ss(n_[:, 1]*.35+n_[:, 2]*.6, -.8, .6)); k = np.where((out & (P_[:, 1] > lo) & (P_[:, 1] < hi))[:, None], hexrgb(cb), k); return np.where(out[:, None], k, hexrgb(inn or cb))
    return grid(name, f, n, vs, col, flip=True, jitter=0)
def bat(R, h, c, d, band, name='vo', inn=None):   # chậu tròn thành dày
    return tien(name, curve([(0, .004), (R*.60, .0), (R*.90, h*.45), (R, h), (R*.985, h+.012), (R*.93, h), (R*.82, h*.45), (R*.55, .024), (0, .022)], 4), (h*.60, h*.80), c, d, band, inn=inn)
MILK = lambda P_, n: mix('#f4f0e6', '#fffefa', ss(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*2+np.hypot(P_[:, 0], P_[:, 2])*34), -.4, .8))
NUOC = lambda P_, n: mix('#6cbfe0', '#b4e6f6', ss(np.sin(np.hypot(P_[:, 0], P_[:, 2])*70), .1, 1.))
@P('chau', elev=40)
def f():   # chậu trộn: vỏ, nước, đống bột khô, bột đã hòa
    return [bat(.25, .15, '#f2907c', '#c86450', '#fff2dc', inn='#4a94ac'), dia('nuoc', .205, .092, NUOC), sculpt('dongbot', [([ell((0, .045, 0), .15, .058, .15), ell((.03, .075, .02), .085, .042, .08)], WHITE)], .0065, tris_max=700, pivot=(0, .02, 0)), dia('dich', .212, .10, MILK, dome=.004)]
@P('thia')
def f():   # thìa gỗ nghiêng trong chậu tròn: quay quanh tâm chậu, mũi thìa cách tâm 7 cm, cán chìa qua miệng chậu
    p0, p1 = np.array((.07, .055, 0)), np.array((.215, .43, 0)); d = (p1-p0)/np.linalg.norm(p1-p0); a = -math.degrees(math.atan2(d[0], d[1]))
    return sculpt('q', [(ell(tuple(p0+d*.012), .036, .052, .016, (0, 0, a)), WD), (cap(tuple(p0+d*.05), tuple(p1), .0125, .0145), WD), (ell(tuple(p1), .018, .02, .018), '#4a94a8')], .0052, tris_max=900, pivot=(0, 0, 0))
def coc(col, band, ruot, top):
    return [fuse('coc', [tien('c', [(0, .001), (.050, 0), (.053, .004), (.060, .065), (.066, .124), (.062, .128), (.058, .124), (.047, .012), (0, .012)], (.058, .086), col, col, band, 26, col), sculpt('q', [(tube([(.060, .10, 0), (.092, .100, 0), (.104, .072, 0), (.092, .042, 0), (.056, .035, 0)], .0085), col)], .0045, tris_max=320)]), sculpt('ruot', [(ell((0, .108, 0), .054, top, .054), ruot)], .0045, tris_max=360)]
for k in ('cocbot1', 'cocbot2'):
    @P(k)
    def f(): return coc('#ffd97c', '#f0826c', WHITE, .034)
@P('cocnuoc')
def f(): return coc('#8cd0e0', '#fffaf0', '#6cbfe0', .010)
@P('goi')
def f():   # gói bột thừa buộc dây
    return sculpt('goi', [(ell((0, .075, 0), .10, .08, .085), lambda P_, n: mix('#3c86ac', '#8ccfe6', ss(n[:, 1]*.4+n[:, 2]*.5+np.sin(P_[:, 0]*70)*.2, -.5, .7))), (cap((0, .13, 0), (0, .165, 0), .034, .022), '#7cc0dc'), (lathe([(0, .16), (.024, .16), (.062, .21), (.05, .212), (0, .175)]), '#a8dcec'), (ring((0, .152, 0), .031, .009), '#f0826c')], .0058, tris_max=1100)
@P('thungrac')
def f():   # thùng rác có nắp bật
    t = [sculpt('than', [(lathe([(0, 0), (.145, 0), (.18, .36), (.165, .36), (.13, .02), (0, .02)]), lambda P_, n: np.where((np.abs(P_[:, 1]-.29) < .02)[:, None], hexrgb('#fffaf0'), mix('#2f7c84', '#5cb0b0', ss(n[:, 2]*.6+n[:, 0]*.3, -.5, .8)))), ([box((0, .17, .163), .045, .034, .006, .01), ], '#fffaf0')], .0088, tris_max=1300)]
    return t+[sculpt('nap', [(lathe([(0, .37), (.192, .37), (.186, .392), (.09, .425), (0, .43)]), '#f2b04c'), (cap((-.035, .445, 0), (.035, .445, 0), .012), '#c8783c')], .008, tris_max=700, pivot=(0, .37, -.17))]
# ── cối đá quay tay
DA = speck('#d4ccd0', '#a8a0b0', 40, .3)
@P('coi', elev=26)
def f():
    duoi = sculpt('duoi', [(cyl((0, 0, 0), (0, .10, 0), .215, .215), DA), (lathe([(0, .07), (.265, .07), (.285, .115), (.262, .115), (.25, .092), (0, .092)]), DA), (box((0, .094, .30), .034, .012, .06, .006), DA)], .0088, tris_max=1500)
    k = [ell((.055*math.cos(i*2.4)*math.sqrt((i+.4)/9), .272+.006*(i % 2), .055*math.sin(i*2.4)*math.sqrt((i+.4)/9)), .017, .013, .014, (0, i*50, 0)) for i in range(9)]
    tren = sculpt('tren', [(lathe([(0, .125), (.205, .125), (.21, .14), (.21, .245), (.198, .26), (.09, .262), (.075, .25), (0, .25)]), DA), (k, '#ffc83c'), (cap((.145, .25, 0), (.145, .40, 0), .016), WD), (ell((.145, .41, 0), .024, .03, .024), '#f0826c'), ([ring((0, .19, 0), .211, .007)], '#f2b04c')], .0075, tris_max=2100, pivot=(0, .19, 0))
    # dòng nước bột: từ mỏ cối rơi xuống thau, nằm phía trước, không chạm phần quay
    dong = sculpt('dong', [(tube([(0, .098, .30), (0, .10, .355), (0, .06, .385), (0, -.235, .392)], .017), '#fffdf6')], .0055, tris_max=500, pivot=(0, .098, .36))
    return [duoi, tren, dong]
@P('thau')
def f(): return [bat(.17, .12, '#6cb4cc', '#3c80a0', '#fffaf0', inn='#4a90ac'), dia('sua', .140, .085, MILK, 26)]
# ── thí nghiệm: hai chậu, hai thìa đứng
@P('chaunuoc', elev=40)
def f(): return [bat(.21, .19, '#5ab0cc', '#357c9c', '#fffaf0'), dia('mat', .183, .145, NUOC)]
@P('chaubot', elev=40)
def f(): return [bat(.21, .19, '#f2b04c', '#c07c30', '#fffaf0', inn='#c8843a'), dia('mat', .183, .145, MILK), sculpt('cuc', [(ell((0, .142, 0), .075, .014, .06), '#fff0b0')], .004, tris_max=260, pivot=(0, .14, 0))]
@P('thiago')
def f():   # thìa đứng, gốc ở mũi thìa
    return sculpt('t', [(ell((0, .058, 0), .040, .058, .017), WD), (cap((0, .11, 0), (0, .22, 0), .0125, .0135), WD), (cap((0, .22, 0), (0, .43, 0), .0145, .0155), '#ec6a58'), (ell((0, .435, 0), .021, .022, .021), '#ffd04a')], .0055, tris_max=800)
@P('nambot')
def f():   # nắm bột: lúc tròn, lúc chảy thành dòng qua kẽ ngón
    ch = [cap((x, -.02, .02), (x+.004, -L, .03), .016, .010) for x, L in ((-.055, .20), (-.012, .30), (.034, .25), (.068, .16))]+[ball((x+.004, -L, .03), .016) for x, L in ((-.055, .20), (-.012, .30), (.034, .25), (.068, .16))]
    return [sculpt('tron', [(ball((0, 0, 0), .080), lambda P_, n: mix('#fffaf0', '#f0dcb4', ss(nz3(P_, 26), .1, .7)*.7))], .006, tris_max=600), sculpt('chay', [(ch, '#fffdf4')], .0055, tris_max=900, pivot=(0, 0, 0)), sculpt('bet', [(ell((0, -.006, .0), .112, .034, .082), WHITE)], .006, tris_max=500)]
@P('khayhung')
def f(): return [bat(.17, .09, '#8cc47c', '#4f8c58', '#fffaf0', inn='#5a9c64'), dia('vung', .135, .062, MILK, 24)]
# ── HỒ BỘT KHỔNG LỒ: mặt trước bằng kính, trong là các hạt bột phóng to. Tâm hồ x 0, z 0; đáy y 0; mặt bột y .60
HX, HZ, YM = 1.70, .55, .66; R0 = .066; DX = .15; NC = 22; rr = random.Random(5) if 'random' in globals() else __import__('random').Random(5)
JX = (0, .010, -.008, .006)
def hat(c, r, n=(11, 6)):   # một hạt: viên phấn ráp trắng kem
    f = lambda u, v: np.stack([c[0]+r*np.sin(v*math.pi)*np.cos(u*2*math.pi), c[1]-r*np.cos(v*math.pi), c[2]+r*np.sin(v*math.pi)*np.sin(u*2*math.pi)], 1)
    return grid('h', f, n[0], n[1], lambda P_, m: mix(mix('#d9c6a6', '#fff9ea', ss(m[:, 1]*.55+m[:, 2]*.45, -.7, .75)), '#e6d2ae', ss(nz3(P_, 24), .25, .6)*.5), flip=True, jitter=.05)
def tam(i, j): return ((i-10.5)*DX+JX[j]*.6, .092+(.0 if i % 2 else .070)+j*.140, .40)   # cột lẻ, cột chẵn so le: hạt nằm trong hõm của nhau
def bk(i, j): return R0*(1-.06*((i*7+j*5) % 3)/2)
@P('ho', elev=14, azim=0, size=420)
def f():
    out = []
    for i in range(NC):
        if i in (10, 11): out += [fuse(f'b{i}_{j}', [hat(tam(i, j), bk(i, j), (14, 8))], pivot=tam(i, j)) for j in range(4)]
        else: out.append(fuse(f'k{i}', [hat(tam(i, j), bk(i, j)) for j in range(4)], pivot=tam(i, 1)))
    # nền nước phía sau có hạt xa vẽ mờ
    cs = [((i-8)*.185+(.09 if j % 2 else 0), .05+j*.125, .085) for i in range(18) for j in range(5)]
    def nen(P_, n):
        c = mix('#7cc6e0', '#a8def0', ss(P_[:, 1], 0, .6)); d = np.min(np.stack([np.hypot(P_[:, 0]-a, P_[:, 1]-b)/q for a, b, q in cs], 1), 1); return mix(c, '#d8eef0', ss(1-d, 0, .9)*.6)
    out.append(grid('nen', lambda u, v: np.stack([-HX+.02+u*2*(HX-.02), .02+v*(YM-.03), 0*u+.29], 1), 150, 28, nen, wrap=False, jitter=0, flip=False))
    # khung hồ: đáy, hai đầu, thanh trước, thanh sau; thành trước là kính
    kh = lambda P_, n: mix('#2f7890', '#5cb4c8', ss(n[:, 1]*.5+n[:, 2]*.6, -.4, .9))
    out.append(sculpt('khung', [([box((0, .008, 0), HX+.05, .012, HZ, .006), box((0, .036, HZ-.02), HX+.05, .036, .022, .01)]+[box((s*(HX+.022), YM/2+.0, 0), .026, YM/2, HZ, .012) for s in (-1, 1)], kh), ([box((0, YM/2, .27), HX, YM/2-.02, .012, .004)], '#8ccfe4'), ([box((s*(HX+.022), YM/2, HZ-.018), .034, YM/2+.006, .030, .012) for s in (-1, 1)], '#f2b04c')], .018, tris_max=1500))
    out.append(grid('mat', lambda u, v: np.stack([-HX+u*2*HX, 0*u+YM-.004, -HZ+.01+v*(2*HZ-.02)], 1), 24, 9, lambda P_, n: mix('#f1ece0', '#fffefa', ss(np.sin(P_[:, 0]*7+np.sin(P_[:, 2]*9)*1.4), -.5, .7)), wrap=False, flip=True))
    out.append(grid('mep', lambda u, v: np.stack([-HX+u*2*HX, YM-.045+v*.041, 0*u+HZ-.03], 1), 24, 3, lambda P_, n: np.tile(hexrgb('#fffdf4'), (len(P_), 1)), wrap=False))
    out.append(fuse('vach', [grid('v', lambda u, v: np.stack([-HX+u*2*HX, .06+v*(YM-.10), 0*u+HZ-.012], 1), 2, 2, lambda P_, n: np.tile(hexrgb('#e4f8ff'), (len(P_), 1)), wrap=False)]))
    return out
@P('thiato')
def f():   # thìa gỗ khổng lồ, gốc ở mũi thìa
    return sculpt('t', [(ell((0, .17, 0), .118, .17, .050), WD), (cap((0, .32, 0), (0, .56, 0), .036, .040), WD), (cap((0, .56, 0), (0, 1.02, 0), .042, .046), '#ec6a58'), (ell((0, 1.04, 0), .058, .062, .058), '#ffd04a')], .014, tris_max=1300)
P.run()
