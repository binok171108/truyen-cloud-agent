import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch32/src/_raw/props')
STEEL = metal('#a8bcd8','#ffffff','#5c7498'); BRASS = metal('#e0a848','#fff0b8','#a06c38'); RED = '#e0483c'
def needle(L, r, c=(0,0,0), wax=False):   # sewing needle along x: +x end = red south tip, -x end = eye
    p = [(cap((c[0]-L*.42,c[1],c[2]), (c[0]+L*.30,c[1],c[2]), r*1.05, r), STEEL), (cap((c[0]+L*.28,c[1],c[2]), (c[0]+L*.5,c[1],c[2]), r*1.05, r*.28), RED), ([cap((c[0]-L*.42,c[1],c[2]+s*r*1.1), (c[0]-L*.52,c[1],c[2]+s*r*.9), r*.55) for s in (-1,1)]+[cap((c[0]-L*.52,c[1],c[2]-r*.9), (c[0]-L*.52,c[1],c[2]+r*.9), r*.55)], STEEL)]
    if wax: p.append((ell(c, r*2.6, r*2.0, r*2.4), '#ffe6a4'))
    return p
@P('laban')
def f():   # today's pocket compass: own shape, turquoise case, lies flat (y up)
    R = .15; tick = [box((math.cos(a)*R*.74,.043,math.sin(a)*R*.74), .012 if k%2 else .020,.003,.004,.001,(0,-math.degrees(a),0)) for k, a in enumerate(np.arange(0,6.28,.7854))]
    return [sculpt('hop', [(lathe(curve([(0,0), (R*.9,0), (R*1.05,.018), (R*1.04,.046), (R*.93,.054), (R*.88,.040), (0,.036)], 3)), lambda P, n: np.where(((np.hypot(P[:,0],P[:,2]) < R*.88) & (n[:,1] > .5))[:,None], hexrgb('#fffaf0'), mix('#2f8498','#7ad0d4', ss(n[:,1]+n[:,2]*.4, -.4, .9)))), (tick, '#4a5a80'), (ring((0,.03,-R*1.17), .028,.009, axis='y', n=14), BRASS), (box((0,.028,-R*1.05), .02,.012,.014,.005), BRASS)], .0052, tris_max=1900),
        sculpt('kim', [(extr([(0,.026), (.105,0), (0,-.026)], .009, (0,.062,0), (90,0,0)), RED), (extr([(0,.026), (-.105,0), (0,-.026)], .009, (0,.062,0), (90,0,0)), '#3f6ca0'), (ell((0,.066,0), .015,.009,.015), BRASS)], .0038, tris_max=600, pivot=(0,.062,0))]
@P('dala')
def f():   # the strange dark stone; iron filings and a nail cling to it
    q = random.Random(4); hair = [cap((x,y,z), (x+nx*.022,y+ny*.022,z+nz*.022), .0042,.0018) for _ in range(34) for a, b in ((q.uniform(0,6.28), q.uniform(.15,1.2)),) for nx, ny, nz in ((math.cos(a)*math.cos(b), math.sin(b), math.sin(a)*math.cos(b)),) for x, y, z in ((nx*.105, .068+ny*.066, nz*.082),)]
    return sculpt('da', [([ell((0,.066,0), .112,.070,.088,(0,0,8)), box((.05,.05,.02), .055,.045,.05,.02,(10,30,14)), box((-.055,.045,-.01), .05,.042,.055,.02,(-8,-20,-10))], lambda P, n: mix('#3a3f66','#8890b8', ss(n[:,1]+nz3(P, 22)*.5, -.5, .8))), (hair, '#b8c8e0')], .0058, tris_max=1800)
P('kimkhau')(lambda: sculpt('kim', needle(.34, .0105, (0,.011,0)), .0040, tris_max=700))
@P('gia')
def f():   # little frame; the needle hangs from ONE silk thread, held by a drop of wax
    w = wood('#d8a070','#94604c',44,1); H = .46
    return [sculpt('khung', [([box((0,.014,0), .20,.014,.095,.008)], w), ([cap((s*.165,.02,0), (s*.150,H,0), .013) for s in (-1,1)]+[cap((-.185,H,0), (.185,H,0), .013)], w), ([ell((s*.19,H,0), .016,.018,.018) for s in (-1,1)], '#c8504a'), (ring((0,H,0), .016,.005, axis='x', n=10), '#ffe08a')], .0066, tris_max=1200),
        sculpt('to', [(cap((0,H-.01,0), (0,.205,0), .0042), '#fff6dc')], .0036, tris_max=200, pivot=(0,H,0)), sculpt('kimtreo', needle(.30, .0100, (0,.195,0), True), .0040, tris_max=900, pivot=(0,.195,0))]
def bowl_(r, h, c, rim, wat='#58b8dc'): return [(lathe(curve([(0,.0), (r*.42,.0), (r*.45,h*.12), (r*.82,h*.45), (r,h), (r*.93,h), (r*.78,h*.52), (r*.3,h*.24), (0,h*.22)], 3)), lambda P, n: np.where((P[:,1] > h*.90)[:,None], hexrgb(rim), np.where((np.abs(P[:,1]-h*.55) < h*.07)[:,None], hexrgb(rim), hexrgb(c)))), (cyl((0,h*.60,0), (0,h*.72,0), r*.80, r*.86), wat)]
@P('batnuoc')
def f():
    b = sculpt('bat', bowl_(.17, .11, '#f8fbff', '#4a86b8'), .0062, tris_max=1600)
    return [b, sculpt('kimnoi', needle(.24, .0092, (0,.094,0))+[(cap((-.035,.088,0), (.035,.088,0), .0145), '#d8c070')], .0038, tris_max=800, pivot=(0,.09,0))]
@P('batkim')
def f():   # the pilot's bowl on the ship: a red mark on the rim says 'south'
    R = .23; h = .15; pt = [ell((math.cos(a)*R*.965,h+.004,math.sin(a)*R*.965), .010,.006,.010) for a in np.arange(0,6.28,.5236)]
    b = sculpt('bat', bowl_(R, h, '#c8584c', '#f2c45c', '#4aa8d0')+[(pt, '#fff4dc'), ([ell((0,h,-R*.965), .030,.022,.020)]+[cap((0,h,-R*.965), (0,h+.085,-R*.965), .008)], RED), (extr([(0,-.028), (0,.028), (.062,0)], .014, (.004,h+.066,-R*.965)), RED), (extr([(0,-.028), (0,.028), (-.062,0)], .014, (-.004,h+.066,-R*.965)), RED)], .0074, tris_max=2300)
    n = sculpt('kim', [(c_, k) for c_, k in needle(.34, .0125, (0,h*.72+.022,0))]+[(cap((-.05,h*.72+.010,0), (.05,h*.72+.010,0), .019), '#e0c878')], .0050, tris_max=1000, pivot=(0,h*.72+.02,0)); return [b, n]
@P('banhlai')
def f():   # tiller: a long handle on a post
    w = wood('#c88c64','#84584c',36,2); return [sculpt('tru', [(cyl((0,0,0), (0,.50,0), .055,.045), '#3f7c98'), (ell((0,.51,0), .060,.03,.060), '#f2c45c'), (box((0,.02,0), .10,.02,.10,.008), '#3f7c98')], .0085, tris_max=800), sculpt('can', [([cap((0,.555,-.10), (0,.60,.42), .030,.020)], w), (ell((0,.602,.44), .030,.028,.034), '#e0584c')], .0072, tris_max=700, pivot=(0,.555,0))]
ROCK = lambda P, n: mix(mix('#5c6e9c','#d4d4e4', ss(n[:,1]*.6+n[:,2]*.35+nz3(P, 3)*.35, -.5, .85)), '#8aa8a0', ss(-P[:,1], -.22, .05)*.5)
@P('danui')
def f():   # black rocks with a collar of foam, right in front of the bow
    B_ = [box((x,y,z), a,b,c,.08,(q*9,q*37,q*13)) for q, (x,y,z,a,b,c) in enumerate(((0,.35,0,.55,.6,.42), (-.15,.85,-.05,.36,.42,.3), (.75,.2,.1,.38,.42,.32), (-.85,.15,.12,.36,.34,.3), (.45,.65,-.1,.26,.36,.24)))]
    return [sculpt('da', [(B_, ROCK)], .045, tris_max=1100, clay_amp=.03), sculpt('bot', [([ell((math.cos(a)*1.15,-.02,math.sin(a)*.62), .24,.05,.13,(0,-math.degrees(a)+90,0)) for a in np.arange(0,6.28,.52)], lambda P, n: mix('#a8d4ec','#ffffff', ss(n[:,1], -.2, .7)))], .03, tris_max=700)]
@P('bennha')
def f():   # the home harbour: low island, houses with lit windows, a tall lantern post
    H = [(-1.1,0,.9,.55), (-.1,.05,1.0,.7), (.95,0,.8,.5)]; 
    def roof(x, w, y): return [extr([(-w*.62,0), (w*.62,0), (w*.40,.16), (0,.30), (-w*.40,.16)], .62, (x,y,0))]
    return [sculpt('dat', [([ell((0,-.12,0), 2.1,.34,.8), ell((-1.4,-.1,.1), .8,.26,.5), ell((1.5,-.1,0), .8,.26,.55)], lambda P, n: mix('#4a7c7c','#8cc48c', ss(n[:,1]+nz3(P,3)*.3, -.3, .8))), ([box((x,.20+y+h/2,0), w*.42,h/2,.26,.03) for x, y, w, h in H], '#e8dcd0'), ([r for x, y, w, h in H for r in roof(x, w, .20+y+h)], '#4a7898'), ([cap((1.75,.1,.2), (1.75,1.5,.2), .035)], '#a87c60')], .04, tris_max=1700, clay_amp=.01),
        sculpt('den', [([box((x+q*w*.2,.20+y+h*.5,.27), w*.10,h*.22,.02,.006) for x, y, w, h in H for q in (-1,1)], '#ffd870'), (ell((1.75,1.58,.2), .13,.15,.13), '#ffb84c'), ([ell((-1.75+.22*k,.42,.35), .05,.06,.05) for k in range(4)], '#ff9c5c')], .016, tris_max=1100)]
@P('mattroi')
def f(): return sculpt('nang', [(ell((0,0,0), .5,.5,.10), lambda P, n: mix('#ffb84c','#fff0a8', ss(n[:,2]+P[:,1]*.4, .0, 1.0))), ([cap((math.cos(a)*.60,math.sin(a)*.60,0), (math.cos(a)*.78,math.sin(a)*.78,0), .055,.03) for a in np.arange(0,6.28,.5236)], '#ffd05c')], .026, tris_max=1500, clay_amp=0)
@P('suong')
def f(): return sculpt('glassy_suong', [([ell((x,y,z), a,b,c) for x,y,z,a,b,c in ((0,.36,0,1.0,.40,.34), (-1.05,.26,.05,.85,.30,.3), (1.1,.28,.04,.9,.32,.3), (-.5,.56,-.05,.6,.30,.26), (.55,.55,-.05,.6,.30,.26), (1.95,.17,0,.6,.19,.22), (-1.9,.16,0,.6,.18,.22))], lambda P, n: mix('#d4e4f0','#ffffff', ss(n[:,1], -.5, .6)))], .06, tris_max=700, clay_amp=.01)
@P('kien')   # notebook page only
def f(): return sculpt('kien', [([ell((-.11,.07,0), .075,.05,.05,(0,0,14)), ell((0,.075,0), .038,.033,.033), ell((.085,.105,0), .055,.05,.05)], lit('#a8503c','#e88a5c')), ([cap((q*.025,.06,s*.02), (q*.055,.0,s*.075), .008,.006) for q in (-1,0,1) for s in (-1,1)]+[cap((.10,.145,s*.018), (.15,.21,s*.045), .006) for s in (-1,1)], '#7c3c34'), ([ell((.115,.118,s*.036), .015,.017,.010) for s in (-1,1)], '#fffaf0'), ([ell((.122,.118,s*.043), .008,.010,.007) for s in (-1,1)], '#2c2438')], .0052, tris_max=1400)
@P('banhbao')   # notebook page only
def f(): return sculpt('bao', [(lathe(curve([(0,0), (.10,.0), (.13,.05), (.10,.11), (.03,.145), (0,.14)], 4)), '#fff8ec'), ([cap((math.cos(a)*.015,.145,math.sin(a)*.015), (math.cos(a+.4)*.085,.112,math.sin(a+.4)*.085), .008,.005) for a in np.arange(0,6.28,.785)], '#e8d4b8'), (cyl((0,-.012,0), (0,.004,0), .15), '#d8a868')], .0056, tris_max=1400)
P.run()
