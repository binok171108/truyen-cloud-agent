import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch13/src/_raw/props')
CHOC = lambda P, n: mix('#7c4a34', '#b87850', ss(n[:,1]*.5+n[:,2]*.6, -.3, .95))
@P('keochay')
def f():   # half-open chocolate bar, soft and dripping
    drips = [cap((x,-.02,.012), (x+.004,-.02-l,.016), .014, .017) for x, l in ((-.07,.05), (-.03,.085), (.02,.045), (.055,.075))]
    return sculpt('keo', [([box((-.01,.03,0), .085,.05,.016,.012), box((-.05,.05,.014), .03,.018,.008,.007), box((.02,.05,.014), .03,.018,.008,.007), ell((-.02,-.02,.006), .085,.026,.022)]+drips, CHOC), ([box((.095,.028,0), .05,.058,.023,.012,(0,0,-6)), extr([(.045,-.03), (.07,-.045), (.062,.0), (.078,.03), (.058,.06), (.075,.09), (.045,.085)], .046, (0,0,0))], lambda P, n: np.where((P[:,0] > .075)[:,None], np.where((np.abs(P[:,1]-.03) < .018)[:,None], hexrgb('#ffe08a'), hexrgb('#e8604c')), mix('#b8ccd8', '#f4faff', ss(n[:,2], .1, .9))))], .0045, tris_max=2200)
def oven(body, trim, inner, retro=False):   # small table oven, door on the left, buttons on the right
    X, Y_, Z = .23, .15, .15; b = [box((0,.02+.012,0), X,.012,Z,.008), box((0,.02+2*Y_-.012,0), X,.012,Z,.008), box((0,.02+Y_,-Z+.012), X,Y_,.012,.008), box((-X+.012,.02+Y_,0), .012,Y_,Z,.008), box((X-.055,.02+Y_,0), .055,Y_,Z,.01)]
    btn = [box((X-.056+dx*.026, .13+.034*k, Z+.004), .010,.010,.006,.004) for k in range(3) for dx in (-1,0,1)] if not retro else [cyl((X-.055,.2,Z), (X-.055,.2,Z+.022), .032), cyl((X-.055,.115,Z), (X-.055,.115,Z+.022), .026), box((X-.055,.226,Z+.024), .004,.012,.004,.002)]
    parts = [(b, lambda P, n: np.where(((np.abs(P[:,0]+.06) < .165) & (P[:,2] > -Z+.02) & (P[:,2] < Z-.012) & (np.abs(P[:,1]-.17) < .135))[:,None], hexrgb(inner), colfn(body)(P, n))), (btn, '#fff6dc' if not retro else metal('#c8d4dc','#ffffff','#7c8ca4')), ([cyl((s*.19,0,z), (s*.19,.03,z), .018) for s in (-1,1) for z in (-.1,.1)], '#4c5a70')]
    if not retro: parts.append((box((X-.056,.265,Z+.002), .036,.018,.006,.004), '#5fd0b8'))
    else: parts.append(([box((0,.02+2*Y_-.002,Z-.004), X,.01,.012,.004)], metal('#c8d4dc','#ffffff','#7c8ca4')))
    than = sculpt('than', parts, .0062, tris_max=2600)
    cua = sculpt('cua', [([box((-.06,.17,Z+.014), .168,.022,.014,.008,(0,0,0)) for _ in (0,)] and [box((-.06,.17+s*.125,Z+.014), .168,.022,.013,.008) for s in (-1,1)] + [box((-.06+s*.148,.17,Z+.014), .022,.145,.013,.008) for s in (-1,1)], trim), (cap((.088,.1,Z+.042), (.088,.24,Z+.042), .010), metal('#c8d4dc','#ffffff','#7c8ca4')), ([cap((.088,y,Z+.02), (.088,y,Z+.042), .008) for y in (.1,.24)], metal('#c8d4dc','#ffffff','#7c8ca4'))], .0058, tris_max=1200, pivot=(-.228,.17,Z+.01))
    kinh = sculpt('glassy_kinh', [(box((-.06,.17,Z+.012), .13,.105,.004,.003), '#5a7c98')], .0062, tris_max=200, clay_amp=0); kinh.parent = cua; kinh.location = kinh.location-cua.location
    dia = sculpt('dia', [(lathe([(0,.045), (.11,.045), (.115,.055), (0,.055)], (-.06,0,.0)), '#cfe8f0'), (lathe([(0,.055), (.038,.055), (.05,.13), (.043,.13), (.034,.07), (0,.07)], (-.06,0,.0)), '#f2a04c'), (ell((-.06,.118,0), .042,.006,.042), '#fff6e4')], .0055, tris_max=900, pivot=(-.06,.05,0))
    den = sculpt('glassy_sang', [(box((-.06,.16,-.02), .15,.11,.11,.03), '#ffe08a')], .012, tris_max=200, clay_amp=0)
    return [than, cua, dia, den]
P('lo')(lambda: oven(lit('#f2f8f6','#ffffff',.2,.9), '#58a8a4', '#fff2d4'))
P('loban')(lambda: oven(wood('#c8905c','#94644c',46), metal('#b8c8d4','#ffffff','#7c8ca4'), '#fff2d4', True))
@P('mag')
def f():   # the wave tube: cooling fins between two magnets, a pipe and a horn that points right
    fins = [box((-.16,.13+.022*k,0), .075,.006,.075,.004) for k in range(7)]; mg = [box((-.16,.2+s*.115,0), .06,.028,.06,.012) for s in (-1,1)]+[box((-.262,.2,0), .024,.14,.05,.012)]
    horn = extr([(-.02,-.035), (.16,-.105), (.16,.105), (-.02,.035)], .17, (.06,.2,0)); lip = [box((.226,.2+s*.108,0), .014,.012,.1,.005) for s in (-1,1)]+[box((.226,.2,s*.09), .014,.115,.012,.005) for s in (-1,1)]
    body = sculpt('than', [([box((-.05,.028,0), .27,.028,.12,.012)], '#4a86a0'), (fins, metal('#d8dee4','#ffffff','#8c9cb0')), (cyl((-.16,.12,0), (-.16,.28,0), .05), COPPER), (mg, lambda P, n: np.where((P[:,1] > .2)[:,None], hexrgb('#e8604c'), hexrgb('#5a90c8'))), (cap((-.1,.2,0), (.05,.2,0), .034), BRASS), (horn, metal('#e0a850','#ffe8b0','#a8703e')), (lip, '#fff2d0'), (box((.227,.2,0), .004,.098,.082,.003), '#7a4a3c'), ([cap((.12,.05,0), (.12,.13,0), .018)], '#8c9cb0'), ([cyl((-.26+.07*k,.055,.09), (-.26+.07*k,.075,.09), .017) for k in range(3)], '#ffd45c')], .0066, tris_max=3000)
    den = sculpt('den', [(ell((-.06,.075,.085), .022,.026,.022), '#e8604c')], .005, tris_max=260)
    wv = [sculpt(f'song{k}', [(tube([(.27+.075*k+.02*math.cos(t)*(1+k), .2+(.055+.03*k)*math.sin(t), 0) for t in np.linspace(-1.2,1.2,9)], .009), '#ffd86a')], .0055, tris_max=420, pivot=(.27+.075*k,.2,0)) for k in range(3)]
    return [body, den]+wv
KER = lambda P, n: mix('#e89a2c', '#ffd85c', ss(n[:,1], -.5, .8))
@P('khay')
def f():   # shallow tray: kernels, then a heap of popcorn
    r_ = random.Random(5); ks = [ell((r_.uniform(-.1,.1), .028, r_.uniform(-.06,.06)), .013,.011,.01,(0,r_.uniform(0,180),0)) for _ in range(20)]
    pop = [ball((math.cos(k*2.4)*.022*math.sqrt(k)*1.25, .05+.075*math.exp(-k/9.)+r_.uniform(-.012,.012), math.sin(k*2.4)*.022*math.sqrt(k)*.85), r_.uniform(.022,.032)) for k in range(26)]
    return [sculpt('khay', [([box((0,.009,0), .15,.009,.095,.007), box((0,.022,.095), .155,.016,.008,.005), box((0,.022,-.095), .155,.016,.008,.005), box((.152,.022,0), .008,.016,.1,.005), box((-.152,.022,0), .008,.016,.1,.005)], '#5a9cb8')], .0055, tris_max=700), sculpt('hat', [(ks, KER)], .0044, tris_max=900), sculpt('dong', [(pop, lambda P, n: mix('#f2c458','#fffbec', ss(n[:,1]*.6+n[:,2]*.3+nz3(P,60)*.4, -.6, .3)))], .006, tris_max=1900, pivot=(0,.02,0), ao=.55)]
@P('bong')
def f():   # single popped corns that fly about
    out = []
    for k in range(14):
        r_ = random.Random(k+9); s = r_.uniform(.9,1.25); out.append(sculpt(f'p{k}', [([ball((0,0,0), .017*s)]+[ball((math.cos(a)*.018*s, r_.uniform(-.008,.014)*s, math.sin(a)*.018*s), r_.uniform(.012,.017)*s) for a in np.linspace(0,5.2,5)], lambda P, n: mix('#f6cc62','#fffcf0', ss(nz3(P,80,k)+n[:,1]*.4, -.5, .15)))], .0048, tris_max=240, pivot=(0,0,0), ao=.5))
    return out
@P('tuingo')
def f():   # paper bag of corn kernels
    r_ = random.Random(3); return sculpt('tui', [(lathe(curve([(0,0), (.07,0), (.076,.06), (.066,.13), (.074,.165), (.062,.16), (.055,.12), (0,.115)], 3), kz=.72), lambda P, n: np.where(((np.abs(P[:,1]-.07) < .028) & (P[:,2] > 0) & (np.abs(P[:,0]) < .042))[:,None], hexrgb('#ffd45c'), mix('#d8a868','#f2d8a4', ss(n[:,1]+n[:,2]*.4+nz3(P,30)*.3,-.4,.9)))), ([ell((r_.uniform(-.042,.042), .13+r_.uniform(0,.012), r_.uniform(-.028,.028)), .012,.011,.01) for _ in range(16)], KER), (ell((0,.07,.054), .012,.02,.008), '#e8962c')], .0046, tris_max=1700)
@P('amtrung')
def f():   # kettle with a hole cut in its side, an egg inside
    c = '#5fa4b8'
    body = sculpt('am', [(lathe(curve([(0,0), (.1,0), (.125,.05), (.115,.12), (.075,.165), (.06,.165), (.095,.115), (.105,.05), (.08,.018), (0,.018)], 4)), lambda P, n: np.where(((np.hypot(P[:,0],P[:,1]-.078) < .052) & (P[:,2] > .06))[:,None], hexrgb('#35556c'), mix(c, '#a8dce4', ss(n[:,1]+n[:,2]*.3,-.3,1)))), ([cap((.1,.07,0), (.165,.14,0), .02,.012)], c), (ring((0,.17,0), .075,.009, axis='z', a0=10, a1=170, n=12), '#c8784c'), (ring((0,.078,.112), .054,.008, axis='z', n=20), '#e8eef0')], .0062, tris_max=2300)
    egg = sculpt('trung', [(ell((0,.078,.096), .032,.043,.034), grad('#f8dcc0','#fff8ec',.04,.12))], .005, tris_max=420, pivot=(0,.05,.09)); nap = sculpt('nap', [(lathe(curve([(0,.158), (.066,.158), (.06,.18), (0,.195)], 3)), c), (ball((0,.204,0), .015), '#c8784c')], .005, tris_max=480, pivot=(0,.16,0)); return [body, nap, egg]
@P('trungvo')
def f():   # splashed egg: origin = centre of a head with radius about .2
    r_ = random.Random(8); q = lambda a, e, r=.205: (math.sin(a)*math.cos(e)*r, math.sin(e)*r, math.cos(a)*math.cos(e)*r)
    w = [ell(q(a,e), .055,.05,.02,(-math.degrees(e),math.degrees(a),0)) for a, e in ((-.1,.75),(.25,.62),(-.4,.62),(.05,.98),(.5,.8))]+[cap(q(a,.6), q(a,e,.212), .019,.022) for a, e in ((-.42,.22),(.42,.3),(.06,.42))]
    return [sculpt('trang', [(w, '#fffaf0'), ([ell(q(.02,.8,.225), .042,.036,.02,(-46,0,0))], lit('#f6a82c','#ffd45c',.0,.9)), ([box(q(a,e,.23), .02,.014,.005,.004,(-math.degrees(e),math.degrees(a),r_.uniform(0,80))) for a, e in ((-.35,.85),(.35,.95))], '#f0c8a4')], .0072, tris_max=1500)]
@P('hopsat')
def f():   # first closed metal box, open to the camera, waves bouncing inside
    m = metal('#a8bccb','#f4faff','#7688a0'); X = .2
    b = [box((0,.018,0), X,.014,.16,.006), box((0,.35,0), X,.014,.16,.006), box((0,.18,-.15), X,.18,.012,.006), box((-X+.012,.18,0), .012,.18,.16,.006), box((X-.012,.18,0), .012,.18,.16,.006)]
    than = sculpt('hop', [(b, lambda P, n: np.where(((np.abs(P[:,0]) < X-.02) & (P[:,1] > .025) & (P[:,1] < .345) & (P[:,2] > -.146) & (P[:,2] < .15))[:,None], hexrgb('#ffe6b0'), m(P, n))), ([ball((s*(X-.004),y,z), .008) for s in (-1,1) for y in (.05,.18,.31) for z in (-.1,.0,.1)], '#f0c45c')], .0066, tris_max=1900)
    cua = sculpt('cua', [(box((0,.18,.172), X,.18,.010,.006), m), (cap((X-.05,.12,.2), (X-.05,.24,.2), .011), '#e8604c'), ([box((-X+.01,y,.182), .024,.018,.008,.004) for y in (.08,.28)], '#f0c45c')], .006, tris_max=800, pivot=(-X,.18,.165))
    zig = [(-.17,.1), (-.06,.3), (.05,.07), (.17,.24), (.09,.32), (-.1,.06), (-.17,.24)]; song = sculpt('song', [(tube([(a+(c-a)*t, b_+(d-b_)*t+.012*math.sin(t*25), .02) for (a,b_), (c,d) in zip(zig[:-1], zig[1:]) for t in np.linspace(0,1,8)], .0068), '#ffb83c')], .0055, tris_max=1500); mon = sculpt('mon', [(lathe([(0,.034), (.07,.034), (.09,.052), (0,.048)]), '#5a9cc0'), ([ell((-.02,.078,.03), .034,.032,.03), ell((.032,.074,.02), .03,.028,.028)], '#e8a45c')], .0055, tris_max=700)
    return [than, cua, song, mon]
@P('kinhnuoc')
def f():   # a big lens over a cup: water molecules shown as little balls
    stand = sculpt('gia', [(ring((0,.36,0), .235,.022, axis='z', n=36), BRASS), (cyl((0,.36,-.014), (0,.36,-.004), .226), grad('#7cc4e4','#c8ecf8',.15,.58)), (cap((0,.125,0), (0,.03,0), .018), '#4a86a0'), (lathe(curve([(0,0), (.13,0), (.11,.025), (.03,.045), (0,.045)], 3)), '#4a86a0')], .0066, tris_max=2300); out = [stand]
    for k, (x, y, a) in enumerate(((-.115,.43,20), (.09,.455,140), (0,.35,250), (-.125,.265,75), (.115,.27,310))):
        h = [ball((x+.038*math.cos(math.radians(a+s*52)), y+.038*math.sin(math.radians(a+s*52)), .035), .022) for s in (-1,1)]; out.append(sculpt(f'm{k}', [(ball((x,y,.03), .036), lambda P, n: mix('#d8503c','#ff9a80', ss(n[:,1]+n[:,2]*.5,-.3,1.1))), (h, lambda P, n: mix('#d4e4f0','#ffffff', ss(n[:,1]+n[:,2]*.5,-.3,.8)))], .0048, tris_max=620, pivot=(x,y,.03), clay_amp=0))
    coc = sculpt('coc', [(lathe(curve([(0,0), (.05,0), (.06,.05), (.062,.12), (.052,.12), (.05,.05), (0,.03)], 3), (.34,0,.05)), '#f2a04c'), (ring((.405,.065,.05), .03,.009, axis='z', n=14), '#f2a04c'), (ell((.34,.1,.05), .052,.006,.052), '#8fd4ee')], .0052, tris_max=1000); return out+[coc]
@P('loto')
def f():   # the first oven on sale: a steel cabinet nearly as tall as a grown-up
    m = metal('#bccad6','#ffffff','#8496ac'); X, H, Z = .3, 1.2, .24; b = [box((0,.05,0), X-.02,.05,Z-.02,.01), box((0,.36,0), X,.27,Z,.016), box((0,1.12,0), X,.075,Z,.016), box((-X+.014,.84,0), .014,.22,Z,.008), box((X-.055,.84,0), .055,.22,Z,.012), box((0,.84,-Z+.012), X,.22,.012,.008)]
    than = sculpt('than', [(b, lambda P, n: np.where(((P[:,0] > -X+.03) & (P[:,0] < X-.115) & (P[:,1] > .625) & (P[:,1] < 1.05) & (P[:,2] > -Z+.022) & (P[:,2] < Z-.012))[:,None], hexrgb('#ffedc4'), m(P, n))), ([box((0,.2+.05*k,Z+.003), .2,.011,.006,.004) for k in range(6)], '#5a7c98'), ([cyl((X-.055,y,Z), (X-.055,y,Z+.028), .028) for y in (.78,.7)], '#3f6a80'), (cyl((X-.055,.92,Z), (X-.055,.92,Z+.014), .04), '#fffaf0'), (cap((X-.055,.915,Z+.018), (X-.04,.945,Z+.018), .004), '#e8604c'), (box((0,1.125,Z+.003), .2,.03,.008,.006), '#e8604c'), ([cap((-.14,1.19,-.12), (-.14,1.27,-.12), .022), cap((-.14,1.27,-.12), (-.24,1.27,-.18), .022)], COPPER)], .0115, tris_max=3000)
    cua = sculpt('cua', [([box((-.055,.84+s*.18,Z+.018), .235,.036,.016,.01) for s in (-1,1)]+[box((-.055+s*.2,.84,Z+.018), .036,.215,.016,.01) for s in (-1,1)], m), (cap((.13,.74,Z+.055), (.13,.94,Z+.055), .015), '#3f6a80'), ([cap((.13,y,Z+.02), (.13,y,Z+.055), .012) for y in (.75,.93)], '#3f6a80')], .009, tris_max=1100, pivot=(-.29,.84,Z+.01)); kinh = sculpt('glassy_kinh', [(box((-.055,.84,Z+.016), .17,.15,.005,.004), '#5a7c98')], .009, tris_max=160, clay_amp=0); kinh.parent = cua; kinh.location = kinh.location-cua.location
    mon = sculpt('mon', [(lathe([(0,.63), (.12,.63), (.15,.655), (0,.65)], (-.055,0,0)), '#5a9cc0'), ([ell((-.055,.7,0), .09,.055,.075), cap((.02,.69,.02), (.07,.72,.03), .022,.016)], lambda P, n: mix('#c8783c','#f2b464', ss(n[:,1],-.3,.9)))], .0095, tris_max=800); den = sculpt('glassy_sang', [(box((-.055,.84,-.02), .21,.19,.18,.03), '#ffdc7a')], .018, tris_max=160, clay_amp=0); return [than, cua, mon, den]
@P('thia')
def f(): return sculpt('thia', [([ell((0,.012,-.085), .038,.012,.055), cap((0,.014,-.035), (0,.012,.12), .0085,.013)], metal('#b4c4d2','#ffffff','#7486a0')), (ell((0,.0215,-.085), .027,.006,.042), '#8ea2b8')], .0042, tris_max=900)
@P('bat')
def f(): return sculpt('bat', [(lathe(curve([(0,0), (.05,0), (.055,.016), (.1,.075), (.093,.078), (.05,.03), (0,.026)], 3)), lambda P, n: np.where((np.abs(P[:,1]-.058) < .008)[:,None], hexrgb('#4a90c0'), hexrgb('#fbfdfd'))), (ell((0,.062,0), .083,.009,.083), '#ffe6b0'), ([ell((x,.072,z), .012,.006,.012) for x, z in ((-.03,.02),(.03,-.02),(.02,.035),(-.035,-.03),(.0,.0))], '#7cc05c'), ([ell((x,.072,z), .013,.007,.013) for x, z in ((.045,.01),(-.01,-.045),(-.05,.0))], '#f09040')], .0048, tris_max=1500)
P.run()
