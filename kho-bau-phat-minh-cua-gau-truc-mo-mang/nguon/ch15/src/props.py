import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch15/src/_raw/props')
MUS = lambda P, n: mix('#e8dcc0', '#fffdf2', ss(n[:,1]*.6+n[:,2]*.3, -.6, .8)); SPR = wood('#d8a874', '#a87850', 50); SUIT = '#4c5f88'
@P('mbgiay')
def f():   # paper plane, nose to the right
    W_ = lambda s: extr([(-.13,0), (.15,0), (-.13,.10)], .009, (0,.022,0), (s*78,0,0)); return sculpt('mb', [([W_(1), W_(-1)], lambda P, n: mix('#dfeaf4','#ffffff', ss(n[:,1],-.2,.7))), (extr([(-.13,.022), (.15,.022), (-.11,-.045)], .014), '#f27a6a')], .0052, tris_max=900, clay_amp=.0006)
@P('covach')
def f():   # little flag that marks how far it went
    return sculpt('co', [(cap((0,-.03,0), (0,.34,0), .0085), '#fffaf0'), (extr([(.005,.0), (.16,-.055), (.005,-.11)], .012, (0,.33,0)), '#f27a5a'), (ball((0,.35,0), .015), '#ffd45c')], .005, tris_max=700)
def prop_blade(name, L=.33, c=SPR, pv=(0,0,0), ax='z'):   # ax = the axis it turns about
    x, y, z = pv
    if ax == 'x': return sculpt(name, [([cap((x,y+s*L*.0,z), (x,y+s*L*.55,z), .015, .026) for s in (-1,1)]+[ell((x,y+s*L*.68,z), .013, L*.34, .036, (0,s*24,0)) for s in (-1,1)], c), (cyl((x-.03,y,z), (x+.03,y,z), .026), BRASS)], .0055, tris_max=700, pivot=pv)
    return sculpt(name, [([cap((x,y,z), (x,y+s*L*.55,z), .017, .03) for s in (-1,1)]+[ell((x,y+s*L*.68,z), .036, L*.34, .013, (0,s*24,0)) for s in (-1,1)], c), (cyl((x,y,z-.03), (x,y,z+.03), .03), BRASS)], .0055, tris_max=900, pivot=pv)
P('canhquat')(lambda: prop_blade('canh', .3))
@P('khungmay')
def f():   # test frame in the workshop: engine, two chain wheels, bicycle chain, a crank
    X = .5; fr = [box((0,.02,0), .62,.02,.12,.01)]+[cap((s*X,.03,-.02), (s*X,.62,-.02), .02) for s in (-1,1)]+[cap((-X,.6,-.02), (X,.6,-.02), .014), cap((-X,.32,-.02), (-.12,.03,-.02), .013), cap((X,.32,-.02), (.12,.03,-.02), .013)]
    eng = [box((0,.13,0), .16,.085,.085,.018)]; cyls = [cyl((-.11+.073*k,.21,0), (-.11+.073*k,.3,0), .027) for k in range(4)]; ch = []
    for s in (-1, 1):
        a, b = np.array([s*.06,.14]), np.array([s*X,.44])
        for off in (-1, 1): d = (b-a)/np.linalg.norm(b-a); n_ = np.array([-d[1], d[0]])*.036*off; ch += [ell((*(a+n_+(b-a)*t), .105), .0145, .0085, .008, (0,0,math.degrees(math.atan2(d[1],d[0])))) for t in np.linspace(0,1,17)]
    wheels = lambda x, y, r, nm: sculpt(nm, [(extr(gear(r,r*.8,12), .016, (x,y,.105)), '#f0b84c'), (cyl((x,y,.08), (x,y,.13), .014), IRON), (extr(circle(r*.42,14), .02, (x,y,.107)), '#c87c3c')], .0048, tris_max=800, pivot=(x,y,.105))
    return [sculpt('khung', [(fr, SPR), (eng, '#4a86a0'), (cyls, metal('#c8d4dc','#ffffff','#7c8ca4')), ([ball((-.11+.073*k,.315,0), .014) for k in range(4)], '#e8604c'), ([cyl((s*X,.44,-.03), (s*X,.44,.1), .016) for s in (-1,1)], IRON)], .0078, tris_max=2700), sculpt('xich', [(ch, IRON)], .0052, tris_max=2600), wheels(-X,.44,.058,'bx0'), wheels(X,.44,.058,'bx1'), wheels(-.06,.14,.04,'bx2'), wheels(.06,.14,.04,'bx3'),
            sculpt('tayquay', [(cap((0,.13,.12), (0,.13,.15), .017), IRON), (cap((0,.13,.15), (.085,.13,.15), .013), '#e8604c'), (cap((.085,.13,.15), (.085,.13,.205), .015), '#fffaf0')], .005, tris_max=700, pivot=(0,.13,.13)), sculpt('truc', [(cap((-X,.44,.12), (-X,.44,.14), .012), BRASS), (cap((X,.44,.12), (X,.44,.14), .012), BRASS)], .005, tris_max=300)]
@P('motcanh')
def f():   # small glider model on a stand: the wings twist one way or the other
    st = sculpt('gia', [(lathe(curve([(0,0), (.09,0), (.08,.02), (.02,.035), (0,.035)], 3)), '#4a86a0'), (cap((0,.03,0), (0,.2,0), .01), BRASS), ([box((x,.27+s*.055,0), .006,.004,.006,.002) for x in (0,) for s in (-1,1)], SPR), (cap((0,.21,-.02), (0,.33,-.02), .007), SPR), (cap((0,.215,.0), (0,.22,.17), .006), SPR), (box((0,.225,.17), .07,.005,.025,.003), MUS)], .0052, tris_max=1300)
    def half(nm, s): return sculpt(nm, [([box((s*.15,y,0), .15,.0062,.055,.005) for y in (.215,.33)], MUS), ([cap((s*x,.215,z), (s*x,.33,z), .0055) for x in (.09,.2,.285) for z in (-.04,.04)], SPR)], .0052, tris_max=1300, pivot=(0,.27,0))
    return [st, half('trai', -1), half('phai', 1)]
@P('dongxu')
def f(): return sculpt('xu', [(cyl((0,0,-.007), (0,0,.007), .06, n=32), metal('#e8b04a','#fff0b0','#b07c3a')), (ring((0,0,.007), .052,.005, axis='z', n=24), '#fff0b8'), (extr(star(.034,.015), .008, (0,0,.008)), '#fff4c8'), (extr(star(.034,.015), .008, (0,0,-.008)), '#fff4c8')], .0036, tris_max=1100)
@P('maybay')
def f():   # the flying machine; nose points to +x, the wings reach along z; skids stand at y 0
    S = 1.32; ch = .30; y0, y1 = .2, .74; zs = (-1.2,-.82,-.42,.42,.82,1.2)
    wing = lambda y: [box((0, y, -S+(k+.5)*S/3), ch,.0125,S/6+.004,.01) for k in range(6)]
    w = sculpt('canh', [(wing(y0)+wing(y1), MUS), ([box((ch-.004,y,0), .012,.017,S,.006) for y in (y0,y1)]+[box((-ch+.02,y,0), .01,.015,S,.005) for y in (y0,y1)], SPR)], .0125, tris_max=3400, clay_amp=.0012)
    st = sculpt('khung', [([cap((x,y0,z), (x,y1,z), .0135) for x in (-.22,.27) for z in zs]+[cap((-.35,.05,s*.2), (.5,.05,s*.2), .017) for s in (-1,1)]+[cap((.5,.05,s*.2), (.86,.25,s*.17), .015) for s in (-1,1)]+[cap((x,.05,s*.2), (x,y0,s*.2), .013) for x in (-.22,.27) for s in (-1,1)]+[cap((.3,y0,s*.2), (.88,.29,s*.17), .012) for s in (-1,1)]+[cap((-.28,y,s*.1), (-.86,.46+(y-.47)*.5,s*.06), .012) for y in (y0,y1) for s in (-1,1)], SPR), ([box((.92,y,0), .1,.011,.42,.007) for y in (.2,.38)], MUS), ([cap((.92,.2,z), (.92,.38,z), .010) for z in (-.38,0,.38)], SPR), ([box((-.92,.46,s*.075), .11,.22,.0115,.006) for s in (-1,1)], MUS)], .0115, tris_max=3600, clay_amp=.0008)
    en = sculpt('dongco', [(box((.0,.3,.26), .13,.075,.085,.014), '#4a7ca0'), ([cyl((-.085+.057*k,.3,.345), (-.085+.057*k,.3,.375), .02) for k in range(4)], metal('#c8d4dc','#ffffff','#7c8ca4')), (cap((.2,.33,.42), (.2,.68,.42), .024,.024), metal('#d8b45c','#fff0b8','#a87c3c')), ([cap((-.12,.33,.24+off), (-.33,.47,s*.55), .0075) for s in (-1,1) for off in (0,.035)], IRON), ([cap((-.22,.47,s*.55), (-.37,.47,s*.55), .014) for s in (-1,1)], BRASS)], .0085, tris_max=1500)
    pilot = sculpt('nguoilai', [(ell((-.02,.262,-.12), .17,.05,.075), SUIT), ([cap((-.18,.25,-.12+s*.04), (-.46,.245,-.12+s*.05), .034,.026) for s in (-1,1)], '#5c6a94'), ([ell((-.5,.235,-.12+s*.05), .036,.022,.022) for s in (-1,1)], '#7a4c40'), ([tube([(.08,.27,-.12+s*.07), (.19,.24,-.12+s*.1), (.27,.232,-.12+s*.06)], .025) for s in (-1,1)], SUIT), ([ball((.285,.232,-.12+s*.055), .023) for s in (-1,1)], '#f6d2b6'), (ell((.2,.355,-.12), .098,.095,.095), '#f6d2b6'), (ell((.185,.405,-.12), .102,.062,.1), '#5a6f98'), (ell((.275,.395,-.12), .045,.012,.07), '#48597e'), ([ell((.291,.352,-.12+s*.034), .008,.017,.013) for s in (-1,1)], '#33222c'), ([ell((.291,.325,-.12+s*.016), .012,.0085,.02,(s*14,0,0)) for s in (-1,1)], '#6a4a40'), ([ell((.27,.328,-.12+s*.058), .012,.01,.014) for s in (-1,1)], '#f0a498'), (box((.105,.3,-.12), .02,.03,.045,.01), '#fffaf0')], .0072, tris_max=3000)
    return [w, st, en, pilot, prop_blade('cq0', .25, SPR, (-.38,.47,-.55), 'x'), prop_blade('cq1', .25, SPR, (-.38,.47,.55), 'x')]
@P('dientin')
def f(): return sculpt('to', [(box((0,0,0), .12,.085,.006,.006), grad('#f2dfae','#fff6d8',-.08,.08)), (box((0,.062,.005), .1,.012,.004,.003), '#4a86a0'), ([box((-.012*(k%2),.03-.026*k,.0055), .09-.014*(k%2),.0042,.003,.002) for k in range(4)], '#7a6a80')], .0042, tris_max=1000)
P.run()
