import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch12/src/_raw/props')
BARK = lambda P, n: mix('#b07c5c', '#e0b48c', ss(nz3(P*np.array([.35,1,1]), 60)+n[:,1]*.6, -.4, .8))
# ── bàn chải hôm nay
def brush(c, tip='#ffffff', k=1.0):
    hd = [box((-.012+.024*(i%2),.236+.0,0), .0001,.0001,.0001) for i in ()]
    return [(cap((0,-.1,0), (0,.12,0), .0135,.011), lambda P, n: mix(c, mix(c, '#ffffff', .45), ss(n[:,2]+n[:,0]*.4, -.2, .9))), (cap((0,.12,0), (0,.175,0), .0085), c), (box((0,.215,-.002), .017,.042,.0095,.008), c), ([box((x,.186+.0195*j,.0225), .0062,.0074,.0165,.003) for x in (-.0085,.0085) for j in range(4)], lambda P, n: np.where((np.abs(P[:,1]-.215) < .012)[:,None], hexrgb(tip), hexrgb('#ffffff'))), (box((0,-.03,.0115), .006,.045,.004,.003), '#fff6e4')]
P('bchong')(lambda: sculpt('bc', brush('#f27a94', '#8fd8e8'), .0036, tris_max=1700)); P('bcxanh')(lambda: sculpt('bc', brush('#3f9cc4', '#ffd86a'), .0036, tris_max=1700)); P('bcvang')(lambda: sculpt('bc', brush('#f0a83c', '#8fd8a8'), .0036, tris_max=1700))
@P('cocban')
def f():   # striped cup for brushes with a tube of toothpaste
    return sculpt('coc', [(lathe([(0,0), (.058,0), (.066,.02), (.068,.13), (.058,.13), (.055,.02), (0,.02)]), lambda P, n: np.where((np.abs(P[:,1]-.075) < .024)[:,None], hexrgb('#5ab0c8'), hexrgb('#fffaf0'))), (ring((.07,.07,0), .03,.0085, axis='z', n=14, a0=-100, a1=100), '#7ac0d4'), (lathe(curve([(0,0), (.026,0), (.03,.02), (.036,.12), (0,.128)], 2), (.15,0,.02), kz=.6), lambda P, n: np.where((np.abs(P[:,1]-.07) < .02)[:,None], hexrgb('#f27a6a'), hexrgb('#fffaf0'))), (box((.15,.13,.02), .037,.008,.006,.003), '#e4f2f4')], .0052, tris_max=1700)
@P('hamrang')
def f():   # big friendly practice teeth on a stand: open mouth, four corners; spots are separate nodes
    def arch(y, s, up):
        t = []
        for k in range(8):
            a = math.pi*(k+.5)/8; x, z = -.185*math.cos(a), .15*math.sin(a)-.02; w = .031 if 2 <= k <= 5 else .034; t.append(ell((x, y+up*.026, z), w,.043,.029, (0, math.degrees(math.pi/2-a)*-1+0, 0)))
        return t
    gum = lambda y, up: tube([(-.19*math.cos(a), y-up*.012, .145*math.sin(a)-.022) for a in np.linspace(.05, math.pi-.05, 13)], .037)
    W_ = lambda P, n: mix('#e4eef2', '#ffffff', ss(n[:,1]*.3+n[:,2]*.8, -.4, .6)); G = '#f58a98'
    out = [sculpt('duoi', [(gum(.1,1), G), (arch(.115,1,1), W_), (ell((0,.088,.02), .1,.025,.09), '#f0707e'), (box((0,.03,-.01), .2,.03,.15,.03), '#5aa0b4'), (box((0,.03,.145), .09,.018,.008,.005), '#fff6e4')], .0074, tris_max=2800),
           sculpt('tren', [(gum(.375,-1), G), (arch(.36,1,-1), W_), (ell((0,.41,-.03), .2,.05,.15), G), ([cap((s*.19,.09,-.1), (s*.19,.4,-.1), .02) for s in (-1,1)], '#5aa0b4')], .0074, tris_max=2800)]
    for n, x, y, z in (('ban1',-.12,.334,.118), ('ban2',.12,.334,.118), ('ban3',-.12,.144,.118), ('ban4',.12,.144,.118)): out.append(sculpt(n, [([ell((x+dx,y+dy,z-abs(x+dx)*.16+.022+(.012 if abs(x+dx) < .12 else -.018)), r,r*.8,.008) for dx, dy, r in ((-.03,.006,.022), (.012,-.008,.026), (.045,.01,.018))], '#e8c84c')], .0046, tris_max=420, pivot=(x,y,z)))
    return out
# ── khu b · que chà răng
@P('que')
def f():   # chew stick lying along x: bark, a smooth end, a frayed brushy end (own node) and a sharpened other end
    r = random.Random(5); fr = []
    for i in range(34): a = r.uniform(0, 6.28); q = math.sqrt(r.random()); fr.append(cap((.0,q*.012*math.sin(a),q*.012*math.cos(a)), (.085+r.uniform(-.012,.012), q*.044*math.sin(a), q*.04*math.cos(a)), .0034,.0026))
    a = sculpt('que', [(cyl((-.2,0,0), (.15,0,0), .0185,.019), BARK), (cyl((-.285,0,0), (-.2,0,0), .003,.0165), '#f2dcb4'), (cyl((.15,0,0), (.165,0,0), .0165), '#f2dcb4'), (ell((-.06,.017,.006), .012,.007,.01), '#8e6248')], .0048, tris_max=1100)
    b = sculpt('dau', [(cap((.16,0,0), (.205,0,0), .0155,.0145), grad('#f2dcb4','#fff2d4',.16,.2,0))], .0042, tris_max=420, pivot=(.16,0,0)); c = sculpt('tua', [(fr, lambda P, n: mix('#f0d8a8','#fffbe8', ss(P[:,0], .0, .08))), (cap((-.004,0,0), (.02,0,0), .014,.015), '#f2dcb4')], .0033, tris_max=2600, clay_amp=.0004, pivot=(0,0,0))
    c.location = B((.165,0,0)); return [a, b, c]
@P('quecam')
def f():   # the same stick upright, ready to hold
    r = random.Random(6); fr = [cap((q*.009*math.cos(a), .1, q*.009*math.sin(a)), (q*.03*math.cos(a), .155, q*.03*math.sin(a)), .003,.0024) for a, q in ((r.uniform(0,6.28), math.sqrt(r.random())) for _ in range(20))]
    return sculpt('que', [(cyl((0,-.11,0), (0,.09,0), .0125), BARK), (cap((0,.085,0), (0,.105,0), .0115), '#f2dcb4'), (fr, '#fff4d8'), (cyl((0,-.155,0), (0,-.11,0), .002,.011), '#f2dcb4')], .0034, tris_max=1500, clay_amp=.0005)
@P('boque')
def f():   # a tied bundle of fresh sticks with a few leaves
    r = random.Random(3); st = [cap((-.13+r.uniform(-.02,.02), .02+.03*(k//4)+r.uniform(0,.004), -.045+.03*(k%4)), (.14+r.uniform(-.02,.02), .02+.03*(k//4)+r.uniform(0,.004), -.045+.03*(k%4)), .0145) for k in range(8)]
    return sculpt('bo', [(st, BARK), ([box((x,.035,0), .009,.042,.068,.008) for x in (-.06,.07)], '#58a4b0'), ([ell((.15,.05,-.02), .05,.007,.022,(0,20,18)), ell((.16,.035,.03), .05,.007,.02,(0,-28,4)), ell((-.15,.045,.0), .045,.007,.02,(0,8,-14))], '#7cc060')], .0056, tris_max=1700)
# ── khu c · hiệu bàn chải
HOG = lambda P, n: mix('#8a6450', '#e8c490', ss(P[:,1]+nz3(P*np.array([1,.1,1]), 220)*.02, -.005, .075))
def tuft(r=.024, h=.085, seed=1):
    q = random.Random(seed); return [cap((math.cos(a)*r*.6*d, 0, math.sin(a)*r*.6*d), (math.cos(a)*r*1.15*d, h+q.uniform(-.008,.006), math.sin(a)*r*1.15*d), .0052,.004) for a, d in [(q.uniform(0,6.28), math.sqrt(q.random())) for _ in range(20)]]
@P('banlong')
def f():   # large old brush on a cradle: bamboo handle, holes on top, two tufts already in
    H = lambda P, n: mix(mix('#e2c47c', '#f8e6b0', ss(n[:,1], -.3, .9)), '#b08c50', ss(np.sin((P[:,0]+.02)*32), .93, .995)*(P[:,0] < .1)); X = (.12,.185,.25,.315,.38)
    a = sculpt('can', [(cap((-.36,.165,0), (.1,.165,0), .027,.024), H), (box((.25,.165,0), .185,.021,.034,.018), H), ([cyl((x,.183,0), (x,.1905,0), .0215) for x in X], '#5a4448'), ([box((x,.05,0), .022,.05,.055,.01) for x in (-.24,.25)] + [box((0,.012,0), .33,.012,.07,.01)], '#4a90a8'), ([box((x,.125,s*.045), .022,.03,.01,.006) for x in (-.24,.25) for s in (-1,1)], '#4a90a8')], .0058, tris_max=2600)
    out = [a]
    for k, n in ((3,'co1'), (4,'co2')): o = sculpt(n, [(tuft(seed=k+3), HOG)], .0038, tris_max=900, clay_amp=.0004); o.location = B((X[k],.186,0)); out.append(o)
    return out
for k in (1, 2, 3): P(f'tum{k}')(lambda k=k: sculpt('tum', [(tuft(seed=k), HOG), (cyl((0,.004,0), (0,.016,0), .0185), '#e0645a')], .0038, tris_max=1000, clay_amp=.0004))
@P('giakho')
def f():   # drying race: old hog brush left, new nylon brush right; water drops and puddles are separate nodes
    def b(x, c, bc, n): return sculpt(n, [(cap((x,.06,0), (x,.3,0), .017,.0145), c), (box((x,.375,0), .023,.075,.0125,.01), c), ([box((x+dx,.322+.0265*j,.03), .009,.0098,.024,.003) for dx in (-.012,.012) for j in range(5)], bc)], .0046, tris_max=1700)
    dr = lambda x, s: [ell((x+dx,y,z), .0095,.0125,.009) for dx, y, z in ((-.022,.40,.056), (.012,.43,.058), (.02,.365,.058), (-.012,.335,.056), (.004,.30,.02), (.012,.24,.02), (-.01,.19,.02))]
    WAT = lambda P, n: mix('#46b0e0','#ecfaff', ss(n[:,1]*.6-n[:,0]*.4+n[:,2]*.2, -.2, .8)); pud = lambda x: [ell((x,.0465,.075), .075,.006,.035), ell((x+.05,.0465,.06), .04,.006,.028)]
    return [sculpt('gia', [(box((0,.022,.02), .24,.022,.11,.014), '#fff4dc'), ([cyl((x,.04,0), (x,.075,0), .032,.028) for x in (-.12,.12)], '#4a94ac'), ([box((x,.022,.13), .07,.014,.006,.005) for x in (-.12,.12)], '#4a94ac')], .0066, tris_max=1100), b(-.12, wood('#c08c5c','#8e6248',70,1), lambda P, n: mix('#a87c58','#ecca98', ss(P[:,2], .01, .052)), 'long'), b(.12, lambda P, n: mix('#38b0b4','#8ce4e0', ss(n[:,2]+n[:,0]*.5, -.3, .9)), '#ffffff', 'nilong'),
            sculpt('giotL', [(dr(-.12,1), WAT)], .0044, tris_max=700, clay_amp=0), sculpt('giotR', [(dr(.12,2), WAT)], .0044, tris_max=700, clay_amp=0), sculpt('vungL', [(pud(-.12), '#9cdcf4')], .0046, tris_max=300, clay_amp=0), sculpt('vungR', [(pud(.12), '#9cdcf4')], .0046, tris_max=300, clay_amp=0)]
@P('donghocat')
def f():
    y = .13; return [sculpt('khung', [([cyl((0,y+s*.11-.0,0), (0,y+s*.11+s*.018,0), .072,.068) for s in (-1,1)] + [cap((.058*math.cos(a),y-.11,.058*math.sin(a)), (.058*math.cos(a),y+.11,.058*math.sin(a)), .0075) for a in (.5, 2.6, 4.7)], wood('#c08c5c','#8e6248',70,1)), (lathe([(0,-.1), (.04,-.1), (.034,-.055), (.006,-.03), (.03,-.012), (.0,-.01)], (0,y+.02,0)), '#f4c25c')], .0056, tris_max=1400, pivot=(0,y,0)), sculpt('glass', [(lathe(curve([(0,-.105), (.048,-.1), (.046,-.045), (.01,0), (.046,.045), (.048,.1), (0,.105)], 3), (0,y,0)), '#c8ecf8')], .0062, tris_max=700, clay_amp=0, pivot=(0,y,0))]
@P('ongban')
def f():   # new brush sold in a clear tube, held up by the shopkeeper
    return [sculpt('ban', [(cap((0,-.1,0), (0,.06,0), .014,.012), lambda P, n: mix('#38b0b4','#8ce4e0', ss(n[:,2]+n[:,0]*.5, -.3, .9))), (box((0,.115,0), .019,.052,.0105,.009), '#46b8bc'), ([box((dx,.08+.018*j,.0235), .0072,.0074,.0165,.003) for dx in (-.0095,.0095) for j in range(5)], '#ffffff'), ([cyl((0,y,.006), (0,y+.03,.006), .044) for y in (-.155,.185)], '#f0b84a')], .0046, tris_max=1900), sculpt('glass', [(cyl((0,-.13,.006), (0,.19,.006), .041), '#c8ecf8')], .0068, tris_max=400, clay_amp=0)]
P.run()
