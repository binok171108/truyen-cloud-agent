import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch20/src/_raw/props')
GOLD = metal('#e0ac48', '#fff2bc', '#a8703e'); OAKK = wood('#c08e64', '#8e6656', 40)
FOIL = lambda P, n: mix(mix('#8c9cb8', '#dce6f2', ss(n[:,1]*.5+n[:,2]*.5+nz3(P, 38, 2)*.35, -.3, .7)), '#ffffff', ss(n[:,1]+nz3(P, 60, 5)*.3, .75, 1.0))
CY = .3; R = .115   # axis height and radius of the cylinder
@P('maythu')
def f():   # little toy recorder of today with a round microphone
    MT = lambda P, n: mix('#58b0a8', '#c4f0e0', ss(n[:,1]*.7+n[:,2]*.4, -.4, 1))
    return [sculpt('may', [(box((0,0,0), .085,.105,.034,.026), MT), (cyl((0,-.035,.03), (0,-.035,.05), .04), '#fff6e8'), (extr([(-.012,-.055), (-.012,-.015), (.022,-.035)], .012, (0,0,.054)), '#e8604c'), ([ell((x,.045,.034), .009,.024,.005) for x in (-.045,-.022,0,.022,.045)], '#3f7c80'), (cap((.045,.1,0), (.045,.135,0), .014), '#5a6c84'), (ball((.045,.165,0), .034), speck('#f0b84a','#c88a38',90)), ([ball((s*.055,-.082,.032), .01) for s in (-1,1)], '#ffd85a')], .0044, tris_max=2000)]
@P('mayhat')
def f():   # tinfoil phonograph: grooved brass cylinder on a long screw, crank, two needle holders
    groove = lambda P, n: mix('#a8743e', '#ffe6a0', ss(np.sin(P[:,0]*330), -.4, .5)*.55+ss(n[:,1]+n[:,2]*.4, -.4, 1)*.45)
    hy = CY
    de = [(box((0,.028,0), .42,.028,.17,.014), OAKK), (box((0,.062,0), .39,.008,.14,.005), wood('#d8a878','#a87a58',40)), ([box((x,.18,0), .022,.12,.055,.012) for x in (-.26,.26)] + [box((x,.075,0), .045,.014,.075,.006) for x in (-.26,.26)], GOLD), ([ring((x,hy,0), .03,.013, axis='x', n=16) for x in (-.26,.26)], GOLD)]
    tr = [(cyl((-.17,hy,0), (.17,hy,0), R), groove), (cap((-.4,hy,0), (.36,hy,0), .015), lambda P, n: mix('#8a9cb4', '#f0f6ff', ss(np.sin(P[:,0]*420), -.2, .6))), ([cyl((s*.17,hy,0), (s*.178,hy,0), R*.82) for s in (-1,1)], GOLD)]
    ty = [(cap((.36,hy,0), (.42,hy,0), .024), GOLD), (box((.41,hy-.06,0), .012,.075,.018,.008), IRON), (cap((.41,hy-.125,0), (.5,hy-.125,0), .024), '#c8503f'), (box((.41,hy+.035,0), .014,.03,.026,.01), IRON)]
    def cup(s, z, col): return [(cap((0,.07,s*(z-.0)), (0,hy-.055,s*z), .014), GOLD), (box((0,.075,s*z), .05,.012,.03,.006), GOLD), (cyl((0,hy,s*(R+.03)), (0,hy,s*(R+.055)), .062), GOLD), (lathe([(0,0), (.05,0), (.074,.07), (.062,.07), (.04,.012), (0,.012)], (0,hy,s*(R+.055)), (90*s,0,0)), col), (cap((0,hy,s*(R+.03)), (0,hy,s*(R+.004)), .006,.0025), STEEL)]
    foil = [cyl((-.15,hy,0), (.15,hy,0), R+.0068)]
    def dents(P, n):
        c = FOIL(P, n); a = np.arctan2(P[:,2], P[:,1]-hy); w = np.sin(P[:,0]*200+a*2)*np.sin(a*26+np.sin(P[:,0]*60)*2); return mix(c, '#6a7c9c', ss(w, .35, .8)*.55)
    out = [sculpt('de', de, .0072, tris_max=2000), sculpt('truc', tr, .0056, tris_max=2000, pivot=(0,hy,0), clay_amp=.0008), sculpt('thiec', [(foil, FOIL)], .0062, tris_max=1100, pivot=(0,hy,0), clay_amp=.0022), sculpt('vet', [([cyl((-.15,hy,0), (.15,hy,0), R+.0076)], dents)], .0052, tris_max=1500, pivot=(0,hy,0), clay_amp=.0022),
        sculpt('tay', ty, .0056, tris_max=1000, pivot=(0,hy,0)), sculpt('kimphat', cup(1, R+.085, lambda P, n: mix('#4a3a50', '#c88a6c', ss(n[:,1]+n[:,2]*.6, -.4, 1))), .005, tris_max=1500, pivot=(0,.07,R+.085)), sculpt('kimghi', cup(-1, R+.085, '#8a5c6c'), .005, tris_max=1300, pivot=(0,.07,-R-.085))]
    return out
@P('tothiec')
def f():   # sheet of tinfoil, a little curled
    return sculpt('to', [([box((-.15+.05*k,.012+.018*((k-3)/3)**2,0), .028,.0045,.13,.003,(0,0,(k-3)*7)) for k in range(7)], FOIL)], .0052, tris_max=1000, clay_amp=.0016)
@P('banve')
def f():   # working drawing pinned on a board that leans on a stand
    a = (-16,0,0); L = lambda u, v: tuple(np.array((0,.2,0))+rotm(a)@np.array((u,v,.0145))); ln = lambda p, q, r=.0032: cap(L(*p), L(*q), r)
    circ = [ln((-.0+.045*math.cos(t),.0+.045*math.sin(t)), (.045*math.cos(t+.42),.045*math.sin(t+.42))) for t in np.linspace(0,6.28,16)[:-1]]
    return sculpt('ban', [(box((0,.2,0), .2,.16,.011,.008,a), OAKK), (box(tuple(np.array((0,.2,0))+rotm(a)@np.array((0,0,.008))), .175,.135,.006,.003,a), '#e4f2f8'), (circ + [ln((-.13,0),(-.05,0)), ln((.05,0),(.12,0)), ln((.12,0),(.12,-.05)), ln((-.1,-.07),(.1,-.07)), ln((-.08,-.07),(-.08,0)), ln((.08,-.07),(.08,0))], '#3f6ca8'), ([ln((-.13,.1-.02*k), (-.02-.03*k,.1-.02*k), .0026) for k in range(2)], '#8a7a98'), (cap((0,.25,-.03), (0,.01,-.13), .012), OAKK), (box((0,.022,.07), .2,.012,.03,.006), OAKK)], .0052, tris_max=2300)
@P('giaysap')
def f():   # wax-paper strip from the summer trials: spool and a wavy strip
    pts = [(.05+.035*k,.012+.016*math.sin(k*.9),.0) for k in range(9)]
    return sculpt('gs', [(cyl((0,.08,-.04), (0,.08,.04), .068), lambda P, n: mix('#e8c878', '#fff2c4', ss(np.sin(np.hypot(P[:,0],P[:,1]-.08)*330)*ss(np.abs(n[:,2]),.6,.9)+n[:,1]*.4, -.4, .8))), ([cyl((0,.08,s*.042), (0,.08,s*.052), .08) for s in (-1,1)], '#c8785a'), ([box(((a[0]+b[0])/2,(a[1]+b[1])/2,0), .0195,.0042,.034,.003,(0,0,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])))) for a, b in zip(pts[:-1], pts[1:])], '#fff0c0'), ([box((.09+.035*k,.026+.012*math.sin(k*.9+.5),.0), .0035,.003,.014+.007*(k%3),.002) for k in range(6)], '#a87a5c')], .0048, tris_max=1600)
@P('cuu')
def f():   # the little lamb of the rhyme
    W_ = lambda P, n: mix('#d8dcec', '#ffffff', ss(n[:,1]+nz3(P, 30, 2)*.6, -.6, .7)); rs = random.Random(2)
    wool = [ell((0,.135,0), .1,.078,.075)] + [ball((.085*math.cos(a)*q,.14+.06*math.sin(b),.065*math.sin(a)*q), .034) for a, b, q in [(rs.uniform(0,6.28), rs.uniform(-.8,1.4), rs.uniform(.7,1)) for _ in range(22)]]
    return sculpt('cuu', [(wool, W_), ([cap((x,.08,z), (x*1.05,.012,z), .015,.017) for x in (-.055,.055) for z in (-.035,.035)], '#6a5468'), (ell((.115,.2,.0), .046,.052,.042), '#ffe6d4'), ([ball((.1+.022*k,.245-.006*abs(k),.012*(k%2)), .027) for k in (-1,0,1)], W_), ([ell((.1,.205,s*.055), .018,.012,.03,(s*24,0,0)) for s in (-1,1)], '#f4c4b4'), ([ell((.15,.21,s*.02), .006,.009,.006) for s in (-1,1)] , '#3a2a3e'), (ell((.158,.188,0), .007,.005,.008), '#e88a8a'), (ring((.095,.158,0), .036,.0085, axis='y', n=16), '#e8604c'), (ball((.13,.147,0), .013), '#ffd05a')], .0052, tris_max=2400)
@P('netve')
def f():   # Scott's paper of 1860: a wavy line traced in soot, in a frame
    z = .012; w = [cap((-.15+.012*k,.0+.05*math.sin(k*1.25)*(.45+.55*math.sin(k*.33)**2),z), (-.15+.012*(k+1),.05*math.sin((k+1)*1.25)*(.45+.55*math.sin((k+1)*.33)**2),z), .0045) for k in range(25)]
    return sculpt('khung', [([box((0,s*.125,0), .215,.02,.016,.008) for s in (-1,1)] + [box((s*.196,0,0), .02,.14,.016,.008) for s in (-1,1)], GOLD), (box((0,0,-.003), .188,.115,.008,.004), lambda P, n: mix('#6a5c74', '#94849c', ss(nz3(P, 24, 2), -.4, .5))), (w, '#fff4dc')], .0046, tris_max=2600, clay_amp=.0006)
@P('sotay')
def f():   # reporter's notebook and pencil
    return sculpt('so', [(box((0,0,0), .085,.11,.012,.008), '#4f86b4'), (box((0,-.003,.01), .075,.1,.006,.004), '#fff8e6'), ([box((-.006*(k%2),.06-.026*k,.0175), .055-.01*(k%2),.0032,.0025,.002) for k in range(5)], '#8a7a98'), ([ring((x,.108,.006), .014,.0042, axis='x', n=12) for x in (-.05,-.017,.017,.05)], '#c8d4e0'), (cap((.1,-.07,.02), (.1,.06,.02), .009), '#f0b84a'), (cap((.1,.06,.02), (.1,.085,.02), .009,.002), '#e8c8a0')], .0042, tris_max=1500)
@P('loa')
def f():   # speech bubble with a note: shows that the machine is talking
    b = lambda P, n: mix('#8cd0ec', '#ffffff', ss(n[:,2]*.5+n[:,1]*.5, -.4, .8))
    return sculpt('bong', [([ell((0,.02,0), .15,.1,.022), extr([(-.06,-.06), (.0,-.075), (-.075,-.15)], .03)], b), ([ell((-.045,-.005,.024), .024,.018,.009,(0,0,20)), ell((.05,.005,.024), .024,.018,.009,(0,0,20)), cap((-.025,.0,.026), (-.025,.075,.026), .006), cap((.07,.01,.026), (.07,.085,.026), .006), box((.022,.08,.026), .052,.011,.007,.004,(0,0,6))], '#e8604c')], .0056, tris_max=1300)
P.run()
