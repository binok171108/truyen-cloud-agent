import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch07/src/_raw/props')
CLAY = grad('#c07a58', '#e8a884', 0, .3); WET = lambda a, b: grad('#b87456', '#dd9c7a', a, b)
def spiral(R, y, r=.0045, n=26, k0=.3): return [cap((math.cos(a)*R*q, y, math.sin(a)*R*q), (math.cos(a2)*R*q2, y, math.sin(a2)*R*q2), r) for a, a2, q, q2 in [(6.28*2.2*i/n, 6.28*2.2*(i+1)/n, k0+(1-k0)*i/n, k0+(1-k0)*(i+1)/n) for i in range(n)]]
@P('banxoay')
def f():   # slow hand-turned potter's wheel: stone foot + round top that spins flat
    return [sculpt('de', [(lathe(curve([(0,0), (.2,0), (.21,.04), (.12,.09), (.09,.2), (.12,.29), (0,.29)], 4)), speck('#b8c4cc', '#8fa4b4', 22))], .008, tris_max=1100),
            sculpt('mat', [(lathe(curve([(0,.29), (.27,.29), (.3,.31), (.3,.34), (.285,.355), (0,.355)], 3)), wood('#d8a878', '#a87a58', 30)), (spiral(.27, .356, .006), '#8e6656'), ([box((.255, .357, 0), .04, .008, .022, .005), box((-.255, .357, 0), .04, .008, .022, .005)], '#4a88a6')], .0065, tris_max=2400, pivot=(0, .29, 0))]
def coils(rs, y0=0.0, r=.026):
    return [ring((0, y0+r+i*r*1.72, 0), R, r, n=26) for i, R in enumerate(rs)]
@P('daybinh')
def f(): return sculpt('day', [(lathe(curve([(0,0), (.115,0), (.125,.02), (.115,.035), (0,.03)], 3)), WET(0, .04))], .005, tris_max=700)
def coil(R, seed):
    a = seed*2.1
    return sculpt('day', [(ring((0,0,0), R, .027, n=30), WET(-.03, .03)), (cap((math.cos(a)*R, .012, math.sin(a)*R), (math.cos(a+.45)*R*1.03, .03, math.sin(a+.45)*R*1.03), .025, .014), '#e4a684')], .0055, tris_max=1000)
@P('cuon1')
def f(): return coil(.118, 1)
@P('cuon2')
def f(): return coil(.132, 2)
@P('cuon3')
def f(): return coil(.115, 3)
@P('binhquay')
def f():   # the pot on the wheel: coiled -> half smooth -> smooth and painted
    def shape(k, wob): return lathe(curve([(0,.0), (.11,.0), (.15+.0*k,.07), (.165-.01*k,.14), (.13-.03*k,.21+.05*k), (.075+.03*(1-k),.25+.1*k), (.095+.02*(1-k),.28+.14*k), (.08+.02*(1-k),.28+.14*k), (.06+.03*(1-k),.24+.1*k), (0,.2)], 4))
    lines = lambda c0, c1, f, w: (lambda P, n: mix(mix(c0, c1, ss(P[:,1], 0, .4)), '#a8664c', ss(np.sin(P[:,1]*f), .55, .95)*w))
    def deco(P, n):
        c = mix(mix('#d98c66', '#f0b490', ss(P[:,1], 0, .4)), '#f8e6c4', ss(.022-np.abs(P[:,1]-.2), 0, .004)); a = np.arctan2(P[:,2], P[:,0]); z = .2+.012*np.sign(np.sin(a*12))*np.abs(np.sin(a*12)); c = mix(c, '#3f7ea0', ss(.007-np.abs(P[:,1]-z), 0, .003)); return mix(c, '#3f7ea0', ss(.006-np.abs(P[:,1]-.105), 0, .003))
    return [sculpt('tho', [(lathe([(0,0), (.115,0), (.12,.03), (.1,.03), (0,.03)]), WET(0, .04)), ([ring((0, .028+i*.045, 0), R, .027, n=26) for i, R in enumerate((.118, .134, .128, .112))], WET(0, .2))], .0065, tris_max=2000, pivot=(0,0,0)),
            sculpt('vua', [(shape(.35, 0), lines('#c47e5c', '#e2a482', 120, .7))], .0062, tris_max=1500, pivot=(0,0,0)), sculpt('dep', [(shape(1, 0), deco)], .0055, tris_max=2200, pivot=(0,0,0))]
@P('batmeo')
def f():   # a wobbly bowl on a round board
    b = lathe(curve([(0,.02), (.06,.02), (.12,.07), (.15,.135), (.135,.14), (.1,.075), (.05,.045), (0,.045)], 4)); 
    def st(o): co = V(o); k = K(co); t = ss(k[:,1], .03, .14); k[:,0] += t*.035+t*.02*np.sin(k[:,2]*30); k[:,1] += t*(.035*np.sin(k[:,0]*17+1)+.018*np.cos(k[:,2]*26)); setV(o, KB(k))
    return [sculpt('van', [(cyl((0,0,0), (0,.02,0), .17), wood('#8fb8c0', '#5f94a4', 40))], .006, tris_max=700), sculpt('bat', [(b, WET(.02, .16))], .0055, tris_max=1700, strokes=st, pivot=(0,.02,0))]
@P('batdep')
def f():
    def c(P, n): return mix(mix('#e09a74', '#f6c4a2', ss(P[:,1], 0, .15)), '#4f9fb8', ss(.014-np.abs(P[:,1]-.1), 0, .004))
    return sculpt('bat', [(lathe(curve([(0,0), (.065,0), (.07,.018), (.125,.06), (.155,.135), (.142,.14), (.11,.075), (.05,.035), (0,.035)], 4)), c)], .005, tris_max=1700)
@P('datcuc')
def f(): return sculpt('dat', [([ell((0,.06,0), .1,.065,.085), ell((.06,.045,.05), .06,.045,.05), ell((-.07,.04,.03), .05,.04,.045)], WET(0, .12))], .006, tris_max=700)
@P('xedua')
def f():   # toy racing car (what sleepy Panda imagines)
    wh = [(s, z) for s in (-.13, .13) for z in (-.085, .085)]
    return sculpt('xe', [(ell((0,.075,0), .2,.045,.055), grad('#e4574c', '#ff9a84', .04, .12)), (ell((-.02,.11,0), .05,.035,.036), '#a8dcf0'), (box((-.19,.12,0), .02,.008,.09,.006), '#3c80a6'), ([box((-.18,.1,s*.04), .008,.02,.006,.003) for s in (-1,1)], '#3c80a6'), (box((.18,.045,0), .03,.008,.085,.006), '#ffd85a'), ([cyl((x,.055,z-.022), (x,.055,z+.022), .055) for x, z in wh], '#5a5a78'), ([cyl((x,.055,z-.026), (x,.055,z+.026), .024) for x, z in wh], '#f4f0e4')], .0055, tris_max=2600)
R_ = .27
def wheel(c=(0,0,0), voxel=.007, t=.03, tm=1500, name='banh', pivot=None):   # solid plank wheel: 3 boards, two cross bars, hub — no spokes
    x, y, z = c
    def wc(P, n): g = wood('#dcae7c', '#b07e58', 26, 1)(P, n); u = P[:,0]-x; return mix(g, '#7c5848', ss(.007-np.minimum(np.abs(u-.09), np.abs(u+.09)), 0, .003))
    return sculpt(name, [(cyl((x,y,z-t), (x,y,z+t), R_), wc), (ring((x,y,z), R_*.985, .017, axis='z', n=36), '#a87c58'), ([box((x,y+s*.135,z+t+.008), .2,.026,.014,.006) for s in (-1,1)], '#4a88a6'), ([cyl((x+q*.13,y+s*.135,z+t), (x+q*.13,y+s*.135,z+t+.032), .014) for q in (-1,1) for s in (-1,1)], '#f0d8a4'), (cyl((x,y,z-t-.01), (x,y,z+t+.04), .062), '#c08a60'), (cyl((x,y,z+t+.03), (x,y,z+t+.055), .03), '#7c5848')], voxel, tris_max=tm, pivot=pivot)
@P('banh1')
def f(): return wheel()
@P('banh2')
def f(): return wheel()
@P('xe')
def f():   # four-wheeled ox-cart style wagon seen from the side, pulled by hand; +x is forward
    ax = .47; body = [box((0,.40,0), .72,.03,.3,.012)]
    side = [box((0,.40+.075+.1*k,s*.29), .7,.042,.016,.01) for k in range(2) for s in (-1,1)] + [box((e*.7,.525,0), .018,.1,.28,.01) for e in (-1,1)]
    post = [box((q*.62,.51,s*.315), .028,.13,.018,.008) for q in (-1,0,1) for s in (-1,1)]
    axle = [cyl((q*ax,R_,-.42), (q*ax,R_,.44), .028) for q in (-1,1)] + [box((q*ax,.335,0), .05,.045,.27,.01) for q in (-1,1)]
    pole = [cap((.7,.38,0), (1.35,.62,0), .026, .022), cap((1.35,.62,-.17), (1.35,.62,.17), .022)]
    def sk(x, z, c, h=.2): return [(ell((x,.43+h*.75,z), .15,h*.8,.13), speck(c, '#d0ac78', 16)), (ball((x,.43+h*1.62,z), .05), c), (ring((x,.43+h*1.42,z), .045,.012), '#b0705c')]
    jar = [(lathe(curve([(0,.43), (.07,.43), (.12,.55), (.07,.68), (.09,.73), (0,.72)], 4), (.5,0,.03)), lambda P, n: mix('#d98a5c', '#3f7ea0', ss(.02-np.abs(P[:,1]-.57), 0, .005)))]
    return [sculpt('than', [(body, wood('#d8a878', '#a87a58', 26)), (side, wood('#e8c090', '#b88a62', 26)), (post, '#4a88a6'), (axle, '#a07a5c'), (pole, wood('#c08e64', '#8e6656', 40))], .0095, tris_max=3000),
            wheel((-ax, R_, .39), .0085, tm=1100, name='b1', pivot=(-ax, R_, .39)), wheel((ax, R_, .39), .0085, tm=1100, name='b2', pivot=(ax, R_, .39)), wheel((-ax, R_, -.37), .0095, tm=600, name='b3', pivot=(-ax, R_, -.37)), wheel((ax, R_, -.37), .0095, tm=600, name='b4', pivot=(ax, R_, -.37)),
            sculpt('ke', [([cyl((q*.16,.09,-.3), (q*.16,.09,.3), .075) for q in (-1,1)] + [cyl((0,.225,-.3), (0,.225,.3), .075), cyl((0,.335,-.3),(0,.335,.3),.045)], wood('#c8a078', '#8e6656', 40, 2))], .009, tris_max=900),
            sculpt('hang', sk(-.42, .05, '#f4e0b0', .22) + sk(-.1, -.03, '#e8cc98', .25) + sk(.22, .06, '#f4e0b0', .2) + jar, .0095, tris_max=2200)]
@P('baolua')
def f():   # heavy grain sack tied to a rope, dragged on the sand
    return sculpt('bao', [([ell((0,.17,0), .24,.175,.18), ell((.21,.17,0), .08,.075,.075)], speck('#f4e0b0', '#d4b480', 12)), (ring((.19,.17,0), .075,.017, axis='x'), '#b0705c'), (tube([(.24,.17,0), (.42,.22,.02), (.62,.33,.02)], .014), '#a87c58'), ([cap((-.06+.05*k,.2,.165), (-.06+.05*k+.02,.27,.15), .011,.005) for k in range(4)], '#e0a848')], .0075, tris_max=1700)
@P('chongchong')
def f():
    cs = ('#f27a6a', '#ffd85a', '#5fb8e4', '#8fce5c'); bl = []
    for k in range(4):
        a = math.pi/2*k; ca, sa = math.cos(a), math.sin(a); r = lambda x, y: (x*ca-y*sa, x*sa+y*ca); bl.append((extr([r(.01,0), r(.19,.0), r(.17,.12), r(.05,.08)], .016, (0,.62,.05)), cs[k])); bl.append((extr([r(.05,.02), r(.19,.0), r(.16,.055)], .03, (0,.62,.055)), '#fff6e6'))
    return [sculpt('coc', [(cap((0,.0,0), (0,.66,0), .016), '#4a88a6'), (lathe(curve([(0,0), (.09,0), (.12,.12), (.1,.13), (0,.12)], 3)), '#e8946c')], .0065, tris_max=800), sculpt('canh', bl + [(ball((0,.62,.07), .026), '#e0794f')], .0062, tris_max=1500, pivot=(0,.62,.05))]
@P('xecutkit')
def f():   # little wheelbarrow, side view, wheel at +x
    tray = lathe([(.1,.2), (.2,.36), (.185,.36), (.09,.215), (0,.215)], (0,0,0), kz=.75)
    return [sculpt('than', [(tray, grad('#3f8fa8', '#7cc4d0', .2, .36)), ([cap((-.36,.33,s*.14), (.34,.13,s*.05), .017) for s in (-1,1)], wood('#d8a878', '#a87a58', 50)), ([cap((-.12,.25,s*.12), (-.17,.0,s*.13), .016) for s in (-1,1)], '#a07a5c'), ([ball((-.05,.35,.02), .08), ball((.07,.345,-.02), .075), ball((.02,.37,.06), .06)], WET(.28, .44))], .0072, tris_max=1900),
            sculpt('banh', [(ring((.34,.13,0), .1,.028, axis='z', n=24), '#6a6a88'), (cyl((.34,.13,-.018), (.34,.13,.018), .085), '#ffd85a'), ([box((.34,.13,.02), .075,.013,.01,.004), box((.34,.13,.02), .013,.075,.01,.004)], '#e0794f')], .006, tris_max=900, pivot=(.34,.13,0))]
P.run()
