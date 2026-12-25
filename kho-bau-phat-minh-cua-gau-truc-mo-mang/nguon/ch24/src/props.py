import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch24/src/_raw/props')
NOO = lambda P_, n: mix('#f0c86c', '#fff2b8', ss(n[:,1]*.7+n[:,2]*.4, -.5, .8))
STEEL = lambda P_, n: mix('#7c98b0', '#f8fcfe', ss(n[:,0]*.7+n[:,1]*.45+n[:,2]*.25, -.6, .8))
def wave(x0, x1, z, y, amp=.008, k=5, r=.0065, ph=0): return tube([(x0+(x1-x0)*t, y+amp*math.sin(t*math.pi*2*k+ph), z+amp*.8*math.cos(t*math.pi*2*k+ph)) for t in np.linspace(0,1,k*5+1)], r)
def block(w=.13, d=.1, rows=6, layers=2, y0=.014, r=.0074): return [q for l in range(layers) for j in range(rows) for q in wave(-w/2, w/2, -d/2+d*j/(rows-1), y0+l*.022, .0065, 5, r, ph=j*1.3+l)]
@P('vatmi')
def f(): return sculpt('v', [(block(), NOO), (box((0,.024,0), .062,.012,.046,.01), '#d8a850')], .0046, tris_max=2600, clay_amp=0)
@P('goimi')
def f():   # clear wrapper round a noodle block, own label: a sun over a bowl
    return [sculpt('mi', [([q for j in range(6) for q in tube([(-.075+.15*t, -.05+.02*j+.006*math.sin(t*31+j), .0) for t in np.linspace(0,1,22)], .0085)], NOO), (box((0,0,-.004), .076,.056,.010,.008), '#dcae58'), (box((0,-.004,.0165), .05,.03,.004,.004), '#e8604c'), (extr([(.026*math.cos(a),.018*math.sin(a)-.006) for a in np.linspace(math.pi,2*math.pi,10)], .004, (0,0,.022)), '#fffaf0'), (ell((0,.008,.0215), .012,.009,.003), '#ffd45c')], .0042, tris_max=2600, clay_amp=0),
            sculpt('glass', [(box((0,0,.003), .088,.066,.022,.018), '#eaf6f8'), ([box((s*.1,0,.003), .014,.058,.004,.003) for s in (-1,1)], '#eaf6f8')], .006, tris_max=600, clay_amp=0)]
@P('batmi')
def f():   # big bowl: broth, dry block, soft noodles (separate nodes)
    b = sculpt('bat', [(lathe(curve([(0,0), (.062,0), (.066,.02), (.12,.06), (.155,.115), (.158,.125), (.146,.125), (.112,.07), (.06,.034), (0,.03)], 2)), '#fff6e8'), (ring((0,.119,0), .1535,.0085,n=30), '#d8604c'), ([ell((math.cos(a)*.124,.066,math.sin(a)*.124), .013,.013,.013) for a in np.linspace(0,6.28,10,endpoint=False)], '#4a94a8')], .0072, tris_max=2600, clay_amp=0)
    w = sculpt('nuoc', [(cyl((0,.088,0), (0,.097,0), .134), lambda P_, n: mix('#f2b85c', '#ffe0a0', ss(np.hypot(P_[:,0],P_[:,2]), .02, .13)))], .006, tris_max=500, clay_amp=0, pivot=(0,.05,0))
    d = sculpt('mikho', [(shift(block(.15,.12,7,2,.075,.0078), (0,0,0)), NOO), (box((0,.085,0), .072,.012,.056,.01), '#d8a850')], .005, tris_max=2600, clay_amp=0, pivot=(0,.07,0))
    r = random.Random(4); s = []
    for k in range(17): a = k*2.4; q = .02+.085*math.sqrt(k/17); s += ring((math.cos(a)*q*.55,.1+.004*(k%3),math.sin(a)*q*.55), .045+.016*(k%3), .0062, n=12, a0=a*57, a1=a*57+210)
    m = sculpt('mimem', [(s, NOO)], .0048, tris_max=2800, clay_amp=0, pivot=(0,.09,0))
    return [b, w, d, m]
def shift(m, d): return m
@P('amnuoc')
def f():   # enamel kettle, origin at the middle of its belly
    B_ = '#5a9cb4'
    return sculpt('am', [([ell((0,0,0), .105,.085,.1), cyl((0,-.082,0), (0,-.06,0), .075)], B_), (ell((0,.068,0), .06,.022,.06), '#fff6e4'), (ball((0,.098,0), .016), '#e8705c'), (tube([(-.085,.0,0), (-.13,.03,0), (-.155,.075,0)], .022, .013), B_), (tube([(.07,.055,0), (.075,.14,0), (0,.175,0), (-.07,.14,0), (-.065,.06,0)], .0105), '#8e6656'), ([ell((math.cos(a)*.04,-.01+math.sin(a)*.03,.094), .013,.013,.008) for a in np.linspace(0,6.28,5,endpoint=False)], '#fff6e4'), (ell((0,-.01,.098), .011,.011,.008), '#ffd45c')], .0066, tris_max=2600)
@P('maycan')
def f():   # hand-cranked noodle roller on the table: dough sheet goes in on top, strands come out in front
    fr = sculpt('khung', [([box((s*.15,.15,0), .018,.15,.08,.014) for s in (-1,1)]+[box((0,.012,0), .19,.012,.12,.008)], '#4a94a4'), ([cyl((-.14,y,z), (.14,y,z), .034) for y, z in ((.2,-.036),(.2,.036))], STEEL), (box((0,.12,.055), .135,.03,.02,.008), '#dfe8ec'), ([box((-.12+.024*k,.12,.077), .004,.03,.004,.001) for k in range(11)], '#7c94ac'), (ring((-.172,.2,0), .05,.012,axis='x',n=16), '#e8a83c')], .0078, tris_max=2600)
    tay = sculpt('tay', [(cyl((.165,.2,0), (.21,.2,0), .016), STEEL), (cap((.205,.2,0), (.205,.29,0), .012), STEEL), (cap((.205,.29,0), (.275,.29,0), .018), '#c8604c')], .0056, tris_max=800, pivot=(.18,.2,0))
    bot = sculpt('bot', [(box((0,.33,-.004), .115,.105,.009,.007), '#fbe6b0')], .0056, tris_max=400, pivot=(0,.225,0))
    soi = sculpt('soi', [([tube([(-.11+.0245*k,.115,.08), (-.11+.0245*k,.105,.105), (-.11+.0245*k+.004*math.sin(k),.06,.118), (-.11+.0245*k,.03,.13), (-.11+.0245*k+.006*math.sin(k*2),.02,.17)], .0072) for k in range(10)], NOO)], .0056, tris_max=2000, clay_amp=0, pivot=(0,.115,.08))
    return [fr, tay, bot, soi]
@P('chao')
def f():   # small stove with a deep pan of hot oil
    lo = sculpt('lo', [(lathe([(.13,0), (.15,.02), (.14,.12), (.12,.13), (0,.13)]), '#c8745c'), ([box((math.cos(a)*.142,.06,math.sin(a)*.142), .03,.022,.008,.006,(0,90-math.degrees(a),0)) for a in (.9,1.57,2.24)], '#5c4650'), ([ell((math.cos(a)*.142,.056,math.sin(a)*.145), .02,.013,.008) for a in (.9,1.57,2.24)], '#ffb84c')], .0078, tris_max=1300)
    pan = sculpt('chao', [(lathe(curve([(0,.125), (.07,.127), (.15,.17), (.185,.23), (.192,.235), (.176,.235), (.14,.18), (.06,.142), (0,.14)], 2)), lambda P_, n: mix('#5a6a80', '#a8bccc', ss(n[:,1]+n[:,2]*.4, -.4, .9))), ([ring((s*.2,.225,0), .03,.0085,axis='y',n=14) for s in (-1,1)], '#5a6a80')], .0074, tris_max=2000)
    dau = sculpt('dau', [(cyl((0,.195,0), (0,.205,0), .155), lambda P_, n: mix('#f0a83c', '#ffdc7c', ss(np.hypot(P_[:,0],P_[:,2]), .02, .15)))], .0068, tris_max=500, clay_amp=0)
    return [lo, pan, dau]
@P('vot')
def f():   # long-handled basket with a nest of noodles; origin = basket middle
    cg = sculpt('vot', [(ring((0,.03,0), .085,.008,n=22), STEEL), ([tube([(math.cos(a)*.085,.03,math.sin(a)*.085), (math.cos(a)*.06,-.015,math.sin(a)*.06), (0,-.03,0)], .0042) for a in np.linspace(0,6.28,12,endpoint=False)], STEEL), (ring((0,-.008,0), .064,.004,n=20), STEEL), (cap((0,.03,-.085), (0,.12,-.32), .009), STEEL), (cap((0,.1,-.27), (0,.155,-.41), .014), '#a87858')], .0054, tris_max=2600, clay_amp=0)
    s = [];  [s.extend(ring((math.cos(k*2.4)*.022,.0+.008*(k%3),math.sin(k*2.4)*.022), .034+.008*(k%3), .0066, n=12, a0=k*50, a1=k*50+250)) for k in range(9)]
    return [cg, sculpt('mi', [(s, NOO)], .005, tris_max=1900, clay_amp=0, pivot=(0,0,0)), sculpt('mikho', [(shift(block(.11,.09,6,2,-.012,.0074), 0), lambda P_, n: mix('#d89a3c', '#ffd87c', ss(n[:,1]*.7+n[:,2]*.4, -.5, .8)))], .0048, tris_max=2000, clay_amp=0, pivot=(0,0,0))]
@P('rauchien')
def f():   # battered vegetable held by long chopsticks; origin at the food
    return sculpt('r', [([ell((0,0,0), .05,.022,.034), *[ball((.045*math.cos(a),.004*math.sin(3*a),.03*math.sin(a)), .014) for a in np.linspace(0,6.28,11,endpoint=False)]], lambda P_, n: mix('#e8a84c', '#fff0b4', ss(n[:,1]+nz3(P_, 60)*.4, -.4, .8))), ([ell((-.01,.018,.004), .022,.007,.012), ell((.022,.017,-.006), .013,.006,.011)], '#6cb85c'), ([cap((s*.012,.012,-.01), (s*.035,.17,-.2), .0055,.007) for s in (-1,1)], '#a8605c')], .0046, tris_max=1700)
@P('donghocat')
def f():
    y = .13; return [sculpt('khung', [([cyl((0,y+s*.11,0), (0,y+s*.11+s*.018,0), .072,.068) for s in (-1,1)] + [cap((.058*math.cos(a),y-.11,.058*math.sin(a)), (.058*math.cos(a),y+.11,.058*math.sin(a)), .0075) for a in (.5, 2.6, 4.7)], wood('#c08c5c','#8e6248',70,1)), (lathe([(0,-.1), (.04,-.1), (.034,-.055), (.006,-.03), (.03,-.012), (.0,-.01)], (0,y+.02,0)), '#f4c25c')], .0056, tris_max=1400, pivot=(0,y,0)), sculpt('glass', [(lathe(curve([(0,-.105), (.048,-.1), (.046,-.045), (.01,0), (.046,.045), (.048,.1), (0,.105)], 3), (0,y,0)), '#c8ecf8')], .0062, tris_max=700, clay_amp=0, pivot=(0,y,0))]
@P('rau')
def f(): return sculpt('r', [([ell((.02*(k-1),.016+.006*(k%2),.004*(k%2)), .042,.009,.024,(8*(k-1),30*k-20,12*(k-1))) for k in range(4)], lambda P_, n: mix('#3f9c50', '#a8e070', ss(n[:,1]+nz3(P_, 50)*.4, -.5, .8))), ([cap((-.055,.014,.01*(k-1)), (-.01,.016,.004*(k-1)), .0065) for k in range(3)], '#e8f6cc')], .0044, tris_max=1300)
@P('trung')
def f(): return sculpt('t', [(ell((0,.014,0), .05,.022,.036), '#fffdf8'), (ell((0,.027,0), .024,.012,.022), '#ffb02c')], .0042, tris_max=900, clay_amp=0)
@P('carot')
def f(): return sculpt('c', [([cyl((x,.004+.006*k,z), (x+.006,.016+.006*k,z), .023,.022) for k, (x, z) in enumerate(((-.03,.006),(.0,-.012),(.03,.008)))], '#f58a3c'), ([ell((x+.004,.0165+.006*k,z), .009,.003,.009) for k, (x, z) in enumerate(((-.03,.006),(.0,-.012),(.03,.008)))], '#ffc07c')], .0038, tris_max=1100, clay_amp=0)
@P('dia')
def f(): return sculpt('d', [(lathe([(0,0), (.09,0), (.15,.022), (.155,.028), (.145,.028), (.09,.012), (0,.012)], kz=.62), '#fffaf0'), (ring((0,0,0), .001,.001), '#fffaf0'), ([cap((math.cos(a)*.148,.0265,math.sin(a)*.092), (math.cos(a+.18)*.148,.0265,math.sin(a+.18)*.092), .005) for a in np.linspace(0,6.28,24,endpoint=False)], '#4a94a8')], .0062, tris_max=1100, clay_amp=0)
P.run()
