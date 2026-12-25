import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch30/src/_raw/props')
STONE_ = lambda P, n: mix('#8294b6', '#efe6da', ss(n[:,1]*.7+n[:,2]*.4+nz3(P, 14)*.35, -.5, .9))
BARK = wood('#b8845c', '#6e5150', 46, 0)
@P('bep')
def f():   # ring of stones, half-burnt logs, warm embers
    L = [cap((math.cos(a)*.25,.045,math.sin(a)*.2), (math.cos(a+2.7)*.10,.13+.02*k,math.sin(a+2.7)*.08), .036,.028) for k, a in enumerate((.2,1.4,2.5,3.7,5.0))]
    return [sculpt('da', [([ell((math.cos(k*.628)*.36,.05,math.sin(k*.628)*.30), .092+.012*(k%3),.068+.012*(k%2),.078,(0,-math.degrees(k*.628)+90,0)) for k in range(10)], STONE_)], .0125, tris_max=1700),
        sculpt('cui', [(L, lambda P, n: mix('#4e3f58', '#b4806a', ss(np.hypot(P[:,0],P[:,2]), .08, .25)))], .009, tris_max=1000),
        sculpt('than', [([ell((math.cos(k*1.3)*.11*(1+.4*(k%2)),.035,math.sin(k*1.3)*.09*(1+.4*(k%2))), .05,.032,.042) for k in range(7)], lambda P, n: mix('#e85c34', '#ffc45c', ss(nz3(P, 26)+n[:,1]*.4, -.1, .5)))], .009, tris_max=600)]
def tongue(name, x, z, h, w, bend, seed):   # one flame: yellow heart, orange rim, red tip
    T = np.linspace(0, 1, 9); r = lambda t: w*(math.sin(math.pi*min(1, .16+.62*t))**1.1)*(1-t**2.2)+.006
    pts = [(x+bend*h*(math.sin(t*3.0)*.42+t*t*.35), .02+h*t, z+.02*math.sin(t*4+seed)) for t in T]
    def c(P, n): u = np.clip(P[:,1]/h, 0, 1); q = ss(n[:,2]*.8+.25-u*.55, .1, .75); return mix(mix('#f4602c', '#ffa03c', ss(-u, -.95, -.35)), '#ffec94', q*(1-ss(u, .62, .95)))
    return sculpt(name, [([cap(pts[i], pts[i+1], r(T[i]), r(T[i+1])) for i in range(8)], c)], max(.006, h/62), tris_max=700, clay_amp=0, ao=0, jitter=0, pivot=(x,0,z))
P('lua')(lambda: [tongue('f1', 0, .02, .56, .118, .12, 1), tongue('f2', -.115, .035, .36, .082, -.26, 2), tongue('f3', .115, .045, .40, .084, .26, 3)])
@P('tamda')
def f(): return sculpt('tam', [([box((0,.14,0), .20,.15,.045,.022,(4,0,5)), box((-.10,.10,.012), .09,.10,.044,.02,(2,8,-10)), box((.11,.085,.015), .08,.085,.042,.02,(0,-7,12))], STONE_)], .0095, tris_max=1100, clay_amp=.006)
@P('canhcui')
def f(): return sculpt('canh', [([cap((-.23,.035,0), (.02,.04,.01), .034,.030), cap((.02,.04,.01), (.24,.035,-.01), .030,.022), cap((.05,.05,.01), (.14,.115,.03), .018,.010), cap((-.09,.05,0), (-.15,.10,-.03), .015,.009)], BARK), ([ell((-.262,.035,0), .008,.031,.031), ell((.262,.035,-.011), .007,.020,.020)], '#f4d4a4')], .0066, tris_max=900)
@P('mat')
def f():   # two round eyes and the tips of two ears peeping over a bush
    return [sculpt('dau', [([ell((0,.16,-.04), .15,.12,.10), extr([(-.05,0),(.05,0),(-.02,.11)], .04, (-.09,.235,-.05)), extr([(-.05,0),(.05,0),(.02,.11)], .04, (.09,.235,-.05))], lambda P, n: mix('#54506e', '#9a88a0', ss(n[:,1], -.2, .9)))], .0095, tris_max=800), sculpt('mat', [([ell((s*.062,.18,.055), .031,.034,.016) for s in (-1,1)], '#ffd45c'), ([ell((s*.062+.006,.18,.070), .011,.020,.008) for s in (-1,1)], '#3a2c48')], .0052, tris_max=600)]
@P('dalua')
def f():   # a dark flint in one place, a heavy golden stone in the other
    return [sculpt('hon1', [([ell((-.10,.125,.0), .062,.046,.044,(0,0,30)), ell((-.085,.10,.005), .045,.032,.038,(0,0,-10))], lambda P, n: mix('#56689a', '#f4f0ea', ss(nz3(P, 24)+n[:,1]*.25, .12, .45)))], .0052, tris_max=700, pivot=(-.17,.04,0)),
        sculpt('hon2', [([box((.055,.048,0), .058,.046,.048,.008,(8,22,10)), box((.095,.036,.02), .036,.034,.036,.007,(-14,40,-8)), box((.02,.030,.025), .032,.028,.030,.007,(10,60,14))], metal('#e0ac48','#fff0b4','#a8743c'))], .0052, tris_max=900)]
EARTH = lambda P, n: mix('#a4805c', '#e4c494', ss(n[:,1]*.5+nz3(P, 12)*.7, -.5, .7))
@P('hodao')
def f():   # a tidy square dug by scientists: string on pegs, burnt red clay, cracked axe, two shiny crumbs, three covers of earth
    X, Z = .52, .34
    pit = sculpt('nen', [(box((0,.014,0), X,.022,Z,.012), lambda P, n: mix('#dc6a48', '#efb88c', ss(np.hypot((P[:,0]+.10)/.36, P[:,2]/.24)+nz3(P, 9)*.25, .5, 1.1))), ([box((s*(X+.035),.03,0), .045,.045,Z+.07,.02) for s in (-1,1)]+[box((0,.03,s*(Z+.035)), X+.07,.045,.045,.02) for s in (-1,1)], EARTH)], .013, tris_max=1500, clay_amp=.004)
    pegs = sculpt('coc', [([cap((a*(X+.05),0,b*(Z+.05)), (a*(X+.05),.20,b*(Z+.05)), .015,.013) for a in (-1,1) for b in (-1,1)], '#4a90b0'), ([cap((-X-.05,.165,s*(Z+.05)), (X+.05,.165,s*(Z+.05)), .0055) for s in (-1,1)]+[cap((s*(X+.05),.165,-Z-.05), (s*(X+.05),.165,Z+.05), .0055) for s in (-1,1)], '#fff6e4')], .0062, tris_max=900)
    axe = sculpt('riu', [(extr([(-.115,-.02), (-.07,.055), (.03,.062), (.115,.03), (.13,-.012), (.04,-.06), (-.06,-.062)], .036, (.02,.058,.02), (76,0,14)), lambda P, n: mix(mix('#7c8cb4', '#eaeaf2', ss(nz3(P, 20)+n[:,1]*.4, -.3, .6)), '#c8604c', ss(nz3(P, 13, 4), .25, .5)*.7))], .0055, tris_max=700, strokes=lambda o: [crease(o, [(.0,.078,-.03), (.03,.08,.02), (.015,.08,.07)], .008, .006), crease(o, [(-.05,.078,.0), (.03,.08,.02), (.09,.078,.01)], .007, .005)])
    q = sculpt('quang', [([box((.33,.052,.12), .026,.022,.022,.004,(10,30,8)), box((.40,.050,.05), .020,.018,.018,.004,(-12,10,20))], metal('#e8b444','#fff4c0','#b07c3c'))], .0045, tris_max=500)
    cov = [sculpt(f'dat{k+1}', [([ell((x,.055,0), .20,.055,.30), ell((x+.05,.075,.10), .12,.045,.14), ell((x-.04,.078,-.12), .13,.042,.13)], EARTH), ([ell((x+.06*q-.03,.12,.05*q), .016,.012,.014) for q in (-1,1,2)], '#efe6da')], .0125, tris_max=700, pivot=(x,.0,0)) for k, x in enumerate((-.33, 0.0, .335))]
    return [pit, pegs, axe, q, *cov]
@P('choi')
def f(): return [sculpt('choi', [([cap((0,.16,0), (0,.34,0), .017,.013)], wood('#5a9cc0','#3a7090',40,1)), (box((0,.135,0), .052,.024,.019,.008), '#f0c458'), ([cap((-.042+.012*k,.125,0), (-.052+.0149*k,.02,.004*(k%3-1)), .0085,.0075) for k in range(8)], lambda P, n: mix('#fff2d4', '#d8a468', ss(-P[:,1], -.06, -.0)))], .0056, tris_max=1200)]
@P('ot')   # only for the notebook page
def f():
    pts = [(0,.30,0), (.02,.24,0), (.03,.17,0), (.02,.10,0), (-.02,.04,0), (-.07,.0,0)]; r = (.045,.052,.047,.036,.022,.006)
    return sculpt('ot', [([cap(pts[i],pts[i+1],r[i],r[i+1]) for i in range(5)], lit('#d8382c','#ff7a5c')), ([ell((0,.325,0), .042,.018,.042), cap((0,.33,0), (-.03,.40,0), .012,.009)], '#5ca84c')], .006, tris_max=900)
P.run()
