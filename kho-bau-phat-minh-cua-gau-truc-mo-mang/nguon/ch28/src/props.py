import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch28/src/_raw/props')
GOLD = metal('#e0a848', '#fff0b4', '#a87440')
# ── đàn dáng cánh (chung cho đàn dây gảy và đàn búa). Gốc = mặt đất, phím quay ra phía người xem
def wing(body, inside, lid, leg, keys=True, W_=.50, L=1.35, y=.62):
    out = [(-W_,.0), (W_,.0), (W_,-.42), (.16,-.78), (-.12,-L), (-W_,-L)]; pl = lambda s, c, d, yy: (extr([(p[0]*s+c, p[1]*s) for p in out], d, (0,yy,0), (-90,0,0)))
    # extr lies in x-y; turn it flat: y of the outline becomes -z ... so mirror first
    flat_ = [(p[0], -p[1]) for p in out]
    def slab(k, yy, th): return extr([(p[0]*k-(1-k)*.0, p[1]*(1 if k == 1 else .97)+.02*(k != 1)) for p in flat_], th, (0,yy,0), (-90,0,0))
    T = []
    for (a, b), (c, d) in zip(flat_, flat_[1:]+flat_[:1]):
        m = ((a+c)/2, (b+d)/2); ln = math.hypot(c-a, d-b); ang = math.degrees(math.atan2(d-b, c-a)); T.append(box((m[0], y+.10, -m[1]), ln/2+.012, .115, .018, .008, (0, ang, 0)))
    strings = [cap((-W_+.07+.062*k, y+.13, -.16), (-W_+.07+.062*k, y+.13, -min(L-.08, max(.30, L-.10-.075*k)) if k > 3 else -L+.07), .0042) for k in range(15)]
    legs = [cap((x, y-.02, z), (x*.96, .0, z), .034, .022) for x, z in ((-W_+.07,-.10), (W_-.07,-.10), (-W_+.10,-L+.10))] + [cap((-W_+.07,.16,-.10), (W_-.07,.16,-.10), .016)]
    parts = [(T, body), (slab(1, y, .03), body), (slab(.95, y+.055, .02), inside), (strings, '#fff0b8'), (legs, leg), ([box((0,y+.06,.09), W_+.0,.045,.095,.012)], body), ([box((s*(W_-.02),y+.12,.08), .028,.06,.11,.012) for s in (-1,1)], body), (box((0,y+.175,-.03), W_-.02,.062,.012,.006), inside)]
    lidp = [(x-(-W_), z) for x, z in flat_]; lo = extr(lidp, .02, (0,0,0), (-90,0,0))
    return parts, lo, y, W_, L
def keyset(y, W_, white, black, special=()):
    n = 14; w = (2*W_-.10)/n; ks = [(box((-W_+.05+w*(k+.5), y+.115, .10), w*.44, .016, .085, .005), white) for k in range(n) if k not in special]; bl = [(box((-W_+.05+w*(k+1), y+.140, .062), w*.24, .014, .050, .004), black) for k in range(n-1) if k % 7 not in (2,6)]
    return [([p for p, _ in ks], white), ([p for p, _ in bl], black)], w
def instrument(nm, body, inside, lidc, leg, white, black, special=()):
    parts, lo, y, W_, L = wing(body, inside, lidc, leg); kk, w = keyset(y, W_, white, black, special); parts += kk
    nodes = [sculpt('than', parts, .0098, tris_max=6200)]
    a = math.radians(62); li = sculpt('nap', [(lo, lidc)], .0105, tris_max=900)
    li.rotation_euler = (0, -a, 0); li.location = B((-W_-.01, y+.215, 0)); nodes.append(li)
    nodes.append(sculpt('chong', [(cap((W_*.72,y+.20,-.30), (.02,y+.80,-.34), .012), leg)], .006, tris_max=200))
    for i, k in enumerate(special): nodes.append(sculpt(f'p{i+1}', [(box((-W_+.05+w*(k+.5), y+.117, .10), w*.45, .017, .088, .005), white)], .005, tris_max=260, pivot=(-W_+.05+w*(k+.5), y+.117, .0)))
    return nodes
flower = lambda P, n: np.where((np.sin(P[:,0]*21)*np.sin(P[:,2]*21) > .86)[:,None], hexrgb('#f2c45c'), mix('#5a9484', '#8cc0a8', ss(n[:,1]+n[:,2]*.4, -.4, .9)))
P('damgay')(lambda: instrument('damgay', flower, lambda P, n: mix('#f6e0b0', '#fff4d4', ss(n[:,1], 0, 1)), lambda P, n: np.where((n[:,1]*.5+n[:,0] > .2)[:,None], hexrgb('#f8ecd0'), hexrgb('#5a9484')), '#c89058', '#8a6250', '#fffaf0'))
P('danbua')(lambda: instrument('danbua', wood('#d08a58','#9a5c48',26,0), lambda P, n: mix('#f2d49c', '#fff0c8', ss(n[:,1], 0, 1)), lambda P, n: np.where((n[:,1]*.5+n[:,0] > .2)[:,None], hexrgb('#f8e4bc'), hexrgb('#a8644c')), '#8a5648', '#fff8e8', '#4c3c50', special=(3, 5, 7, 9)))
# ── hai bộ máy phím phóng to: gảy và gõ
def frame_(c): return [([box((0,.02,0), .56,.022,.13,.01)], c), ([box((s*.53,.26,-.07), .02,.24,.03,.008) for s in (-1,1)], c)]
@P('cogay')
def f():   # harpsichord: the key lifts a jack, its quill plucks the string
    return [sculpt('de', frame_('#5a9484') + [(box((.02,.075,0), .02,.035,.07,.006), '#c89468')], .0078, tris_max=1200), sculpt('phim', [(box((-.10,.125,0), .40,.022,.05,.008), wood('#e8c898','#c49a68')), (box((-.40,.152,0), .10,.010,.05,.006), '#fffaf0')], .0068, tris_max=700, pivot=(.02,.115,0)),
        sculpt('que', [(box((.24,.30,0), .022,.15,.03,.006), wood('#d8a870','#a87a54',50,1)), (cap((.24,.405,.0), (.155,.418,.0), .012,.004), '#4a4458'), (ell((.19,.413,0), .05,.006,.02), '#5a6a88')], .0058, tris_max=700, pivot=(.24,.15,0)), sculpt('day', [(cyl((-.53,.455,0), (.53,.455,0), .0085), '#ffd870'), ([ell((s*.53,.455,0), .02,.02,.02) for s in (-1,1)], '#8a9cb0')], .0050, tris_max=700, pivot=(0,.455,0))]
@P('cogo')
def f():   # Cristofori: key, lever, small paper-roll hammer faced with leather, string, damper
    return [sculpt('de', frame_('#b06a50') + [(box((.02,.075,0), .02,.035,.07,.006), '#c89468'), ([box((.44,.22,s*.045), .018,.19,.012,.005) for s in (-1,1)], '#c89468'), ([box((-.20,.36,-.085), .018,.34,.016,.005), box((-.20,.69,-.03), .018,.014,.065,.005)], '#c89468')], .0078, tris_max=1400), sculpt('phim', [(box((-.10,.125,0), .40,.022,.05,.008), wood('#e8c898','#c49a68')), (box((-.40,.152,0), .10,.010,.05,.006), '#fffaf0'), (cap((.24,.145,0), (.24,.20,0), .018,.014), '#c86a50')], .0068, tris_max=800, pivot=(.02,.115,0)),
        sculpt('donbay', [(box((.30,.235,0), .15,.014,.03,.006), wood('#d8a870','#a87a54')), (ell((.44,.235,0), .024,.024,.05), GOLD)], .0062, tris_max=500, pivot=(.44,.235,0)), sculpt('cocbua', [(cap((.18,.255,0), (.18,.33,0), .013,.011), '#e8c898'), (ell((.18,.335,0), .018,.012,.018), '#c89468')], .0052, tris_max=400, pivot=(.44,.235,0)), sculpt('bua', HAM(.18,.375), .0052, tris_max=900, pivot=(.44,.235,0)),
        sculpt('day', [(cyl((-.53,.455,0), (.53,.455,0), .0085), '#ffd870'), ([ell((s*.53,.455,0), .02,.02,.02) for s in (-1,1)], '#8a9cb0')], .0050, tris_max=700, pivot=(0,.455,0)), sculpt('haim', [(box((-.20,.545,0), .035,.03,.03,.008), '#5a86ba'), (box((-.20,.502,0), .035,.014,.03,.006), '#e88a9c'), (cap((-.20,.57,0), (-.20,.60,0), .008), '#8a6656')], .0056, tris_max=500, pivot=(-.20,.545,0))]
def HAM(x, y): return [([ring((x,y,z), .024,.013, axis='z', n=16) for z in (-.018,0,.018)], lambda P, n: mix('#e8d8b8', '#fffaec', ss(n[:,1]+np.sin(np.hypot(P[:,0]-x,P[:,1]-y)*520)*.4, -.5, .9))), (ell((x,y+.036,0), .026,.012,.034), '#b8683c')]
P('bua')(lambda: sculpt('bua', HAM(0, 0) + [(cap((0,-.025,0), (0,-.06,0), .011), '#e8c898')], .0044, tris_max=1200))
@P('notnhac')
def f(): return sculpt('not', [([ell((-.075,-.13,0), .062,.047,.036,(0,0,24)), ell((.105,-.09,0), .062,.047,.036,(0,0,24)), cap((-.022,-.115,0), (-.022,.13,0), .013), cap((.158,-.075,0), (.158,.17,0), .013), box((.068,.145,0), .10,.026,.016,.008,(0,0,12.5))], lambda P, n: mix('#e8604c', '#ffb0a0', ss(n[:,1]*.6+n[:,2]*.5-n[:,0]*.2, .0, 1)))], .0062, tris_max=1300)
# ── sân khấu của nhóm
@P('dannho')
def f():   # Cốm's toy grand: round coral case, five bright keys
    cols = ('#5aa8d0','#7cc86a','#ffd45c','#f2a04c','#e8708c'); case = [(-.26,0), (.26,0), (.26,.18), (.10,.34), (-.10,.42), (-.26,.36)]
    return [sculpt('than', [(extr(case, .10, (0,.20,0), (-90,0,0)), lambda P, n: mix('#e8705c', '#ff9c84', ss(n[:,1]+n[:,2]*.4, -.3, .9))), (box((0,.185,.05), .26,.028,.065,.01), '#e8705c'), ([box((s*.245,.225,.05), .02,.035,.07,.01) for s in (-1,1)], '#e8705c'), ([cap((x,.16,z), (x,.0,z), .022,.016) for x, z in ((-.2,.03), (.2,.03), (-.12,-.32))], '#fff0d4'), (extr(star(.05,.024,5), .012, (0,.20,.117)), '#ffe28a'), ([ell((-.12+.09*k,.257,-.15), .022,.008,.022) for k in range(3)], '#fff0d4')], .0066, tris_max=2600),
        *[sculpt(f'p{k+1}', [(box((-.17+.085*k,.227,.055), .036,.014,.052,.006), cols[k])], .0045, tris_max=260, pivot=(-.17+.085*k,.227,.0)) for k in range(5)]]
@P('meongu')
def f():   # a cat asleep on a cushion
    fur = lambda P, n: np.where((np.sin(P[:,0]*52+P[:,2]*24) > .55)[:,None], hexrgb('#e8924c'), mix('#f2b06c', '#ffe0b0', ss(n[:,1], .1, 1)))
    return [sculpt('goi', [(ell((0,.045,0), .25,.05,.19), lambda P, n: mix('#6a5aa8', '#a894dc', ss(n[:,1], -.3, .9))), ([ball((math.cos(a)*.24,.045,math.sin(a)*.18), .02) for a in (.7,2.4,3.9,5.5)], '#ffd86a')], .0078, tris_max=900), sculpt('than', [([ell((.02,.13,-.01), .15,.085,.115), tube([(.14,.10,.03), (.16,.09,.11), (.06,.085,.15), (-.03,.085,.145)], .028)], fur), (ell((-.02,.105,.10), .06,.025,.03), '#fff4e0')], .0072, tris_max=1500),
        sculpt('dau', [([ell((-.125,.15,.05), .078,.066,.066)] + [cap((-.125+s*.045,.195,.045), (-.125+s*.062,.245,.04), .024,.006) for s in (-1,1)], fur), (ell((-.13,.13,.105), .036,.026,.022), '#fff4e0'), ([ell((-.13+s*.034,.155,.108), .017,.0045,.007,(0,0,s*-14)) for s in (-1,1)], '#4a3a48'), (ell((-.13,.139,.127), .009,.006,.006), '#f27a8a')], .0056, tris_max=1200, pivot=(-.08,.13,.03))]
P.run()
