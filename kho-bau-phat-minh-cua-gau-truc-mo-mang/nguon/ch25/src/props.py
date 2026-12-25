import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch25/src/_raw/props')
WATER = lambda P, n: mix('#4aa8d8', '#a8e2f6', ss(n[:,1]*.7+nz3(P, 9)*.4, -.3, .9))
def oval(a, b, p=2.0, n=36, a0=0, a1=360): 
    out = []
    for i in range(n+(0 if a1-a0 >= 360 else 1)):
        t = math.radians(a0+(a1-a0)*i/n); c, s = math.cos(t), math.sin(t); out.append((a*math.copysign(abs(c)**(2/p), c), b*math.copysign(abs(s)**(2/p), s)))
    return out
BR = metal('#dca848', '#fff0b4', '#a87440')
def lid(y=0): return [(lathe(curve([(.0,y), (.245,y), (.25,y+.03), (.20,y+.10), (.10,y+.15), (0,y+.16)], 4)), BR), (ring((0,y+.02,0), .245,.016), '#a87440'), ([cap((s*.05,y+.15,0), (s*.05,y+.21,0), .013) for s in (-1,1)] + [cap((-.05,y+.21,0), (.05,y+.21,0), .015)], '#5a7c98')]
# ── b · tàu Con Rùa
def staves(P, n):
    a = np.arctan2(P[:,2], P[:,0]); s = np.sin(a*11); c = mix('#b07a50', '#d8a470', ss(np.sin(np.floor(a*11/math.pi)*2.3)+nz3(P*np.array([1,.3,1]), 12)*.6, -.8, 1)); c = mix(c, '#7a5248', ss(-np.abs(s), -.16, -.02)*.75)
    for y in (.32, .62, .95): c = np.where((np.abs(P[:,1]-y) < .03)[:,None], mix('#5a7c98', '#a8c4d8', ss(n[:,1], -.2, .6)), c)
    return c
@P('conrua')
def f():
    egg = curve([(0,0), (.22,.015), (.42,.17), (.54,.44), (.55,.70), (.46,.98), (.30,1.15), (.24,1.17), (0,1.17)], 4)
    brass = metal('#dca848', '#fff0b4', '#a87440'); hub = (.60,.60,0)
    blade = lambda t: ell((hub[0]+.05, hub[1]+math.cos(t)*.15, math.sin(t)*.15), .024, .15, .065, (math.degrees(t), 32, 0))
    return [sculpt('than', [(lathe(egg, kz=.86), staves), ([lathe([(.25,1.13), (.27,1.13), (.27,1.27), (.25,1.29), (.21,1.29), (.21,1.2)], kz=1), ring((0,1.285,0), .235,.018)], brass), ([cyl((math.sin(a)*.262,1.21,math.cos(a)*.262), (math.sin(a)*.285,1.21,math.cos(a)*.285), .036) for a in (-1.15,-.4,.4,1.15)], '#8fd4ee'),
        ([cap((-.5,.56,0), (-.78,.56,0), .022)], '#5a7c98'), ([cap((.52,.60,0), (.62,.60,0), .03)], '#5a7c98'), (ell((0,.78,.44), .14,.14,.05), brass), (ell((0,.78,.468), .1,.1,.035), lambda P, n: mix('#4a90b8', '#d4f2fc', ss(P[:,1]+P[:,0]*.5, .70, .86)))], .0125, tris_max=5200),
        sculpt('canh', [([blade(0), blade(math.pi)], wood('#d8b080', '#a87c5c')), (ell((hub[0]+.06,hub[1],0), .06,.045,.045), '#e0794f')], .0085, tris_max=900, pivot=(hub[0]+.05,hub[1],0)),
        sculpt('banhlai', [(box((-.86,.56,0), .10,.16,.018,.015), wood('#c08a5c', '#8a5c4c', axis=1)), (cap((-.78,.40,0), (-.78,.74,0), .022), '#5a7c98')], .0085, tris_max=600, pivot=(-.78,.56,0)), sculpt('nap', lid(1.285), .0075, tris_max=900)]
P('napru')(lambda: sculpt('nap', lid(), .0065, tris_max=1200))
@P('matcat')
def f():   # Bushnell's little cut-open model: seat, crank, water box at the bottom, hand pump
    C = (0,.36,0); w = wood('#b07a50', '#7a5248', 40, 1); O = oval(.28,.33, 2.3); I = oval(.235,.285, 2.3)
    n = len(O); rim = [extr([O[i], O[(i+1)%n], I[(i+1)%n], I[i]], .17, C) for i in range(n)]
    low = [(x, y) for x, y in oval(.228,.278, 2.3, 28, 180, 360) if y < -.13]; low = [(-.205,-.13)] + low + [(.205,-.13)]
    return [sculpt('vo', [(rim, w), (extr(oval(.25,.30,2.3), .03, (0,.36,-.06)), grad('#f6e4c0', '#fff6de', .1, .6)), ([lathe([(.075,.685), (.085,.72), (.07,.75), (0,.76)])], metal('#dca848','#fff0b4','#a87440')), ([box((0,.215,-.01), .225,.009,.06,.005)], '#8a6650'), ([box((-.06,.30,-.01), .065,.012,.05,.008), box((-.06,.26,-.01), .012,.04,.04,.005), box((-.115,.37,-.01), .011,.07,.05,.008)], '#3f86a8'),
          ([box((0,.012,0), .2,.012,.12,.01), box((-.12,.05,0), .02,.04,.07,.01), box((.12,.05,0), .02,.04,.07,.01)], '#4a86a6'), (tube([(.13,.22,0), (.13,.40,0), (.19,.44,0)], .011), '#5a7c98'), (cyl((-.03,.53,-.045), (-.03,.53,-.03), .05), '#a8dc9c'), (cap((-.03,.53,-.026), (-.03,.565,-.026), .006), '#3f5c4c')], .0062, tris_max=4200),
        sculpt('nuoc', [(extr(low, .10, (0,.36,.012)), WATER)], .0058, tris_max=700, pivot=(0,.082,.012), clay_amp=.0008),
        sculpt('can', [(cap((.13,.36,.02), (-.0,.41,.03), .012), '#dca848'), (ball((-.01,.414,.03), .024), '#e8604c'), (ball((.13,.36,.02), .02), '#5a7c98')], .005, tris_max=600, pivot=(.13,.36,.02))]
# ── c · bể kính và tàu cắt đôi
@P('be')
def f():
    X, H, Z, y0 = 1.32, 1.12, .36, .34; e = '#3f8ca8'
    return [sculpt('khung', [([box((0,y0-.03,0), X+.05,.035,Z+.05,.012)] + [box((s*X,y0+H/2,z), .028,H/2+.02,.028,.01) for s in (-1,1) for z in (-Z,Z)] + [box((0,y0+H+.01,z), X+.03,.026,.028,.01) for z in (-Z,Z)] + [box((s*X,y0+H+.01,0), .028,.026,Z+.02,.01) for s in (-1,1)], e), ([box((s*(X-.16),(y0-.06)/2,z), .06,(y0-.06)/2,.06,.01) for s in (-1,1) for z in (-.24,.24)] + [box((0,.12,0), X-.2,.03,.05,.01)], '#8fb8c8'),
            (box((0,y0+.02,0), X-.02,.03,Z-.02,.012), speck('#f6dca4', '#e0b878', 26)), ([ell((x,y0+.055,z), r, r*.6, r*.8) for x, z, r in ((-1.1,.2,.09), (-.95,.05,.06), (1.05,.18,.10), (.9,-.05,.06), (.2,.26,.05))], '#c4ccd4'), ([tube([(x+math.sin(k)*.02,y0+.04,z), (x+.03,y0+.2,z), (x-.01,y0+.34+.04*(k%3),z)], .014) for k, (x, z) in enumerate(((-1.18,.0), (-1.12,-.05), (-1.22,.1), (1.18,.0), (1.12,-.06), (1.22,-.1)))], '#5cb070')], .0125, tris_max=3400),
        sculpt('glass_nuoc', [(box((0,y0+.5,0), X-.03,.49,Z-.03,.01), grad('#1c86cc', '#5cc4f0', y0, y0+1.0))], .03, tris_max=260, clay_amp=0, ao=0, jitter=0)]
RO = (.70, .235); RI = (.50, .135)
def edge(q, y, p): 
    a, b = q; return a*(max(0, 1-abs(y/b)**p))**(1/p) if abs(y) < b else 0
def band(y0, y1):   # part of the space between the two hulls, between two heights
    out = []; ys = np.linspace(y0, y1, 6)
    for s in (-1, 1):
        o = [(s*edge((RO[0]-.028, RO[1]-.028), y, 2.4), y) for y in ys]; i = [(s*edge((RI[0]+.012, RI[1]+.012), y, 2.6), y) for y in ys]
        for a in range(5): out.append(extr([o[a], o[a+1], i[a+1], i[a]], .035, (0,0,.068)))
    return out
@P('tauc')
def f():   # cut-open modern submarine, seen from its open side; middle of the hull = origin
    T = '#2f86a8'; y = np.linspace(-.205, .205, 7)
    room = [box((x,.0,.066), .006,.118,.012,.003) for x in (-.25,.02,.26)] + [box((0,-.03,.066), .44,.006,.012,.003)]
    return [sculpt('than', [([ell((0,0,-.10), RO[0], RO[1], .145), extr(oval(RO[0],RO[1],2.4), .10, (0,0,.0))], lambda P, n: np.where((n[:,2] > .8)[:,None], hexrgb('#eef8fa'), mix(T, '#6cc4dc', ss(n[:,1], -.4, .9)))), (extr(oval(RI[0]+.014,RI[1]+.014,2.6), .05, (0,0,.045)), '#e8805c'), (extr(oval(RI[0],RI[1],2.6), .05, (0,0,.05)), grad('#ffe9b8', '#fff8e0', -.1, .12)), (room, '#e8805c'),
            ([box((-.04,.27,-.02), .13,.075,.05,.03)], T), ([cap((-.02,.32,-.02), (-.02,.47,-.02), .012), cap((-.02,.47,-.02), (.05,.47,-.02), .013)], '#f2c04c'), ([cap((-.60,0,0), (-.76,0,0), .035,.026)], '#8a9cb0'),
            ([box((-.36,.03,.08), .05,.028,.012,.008), box((-.36,-.075,.08), .06,.02,.012,.006)], '#5a9cc0'), ([ell((-.12,-.01,.085), .032,.045,.012), ell((.13,-.005,.085), .03,.045,.012)], '#f2b04c'), ([ball((-.12,.05,.086), .022), ball((.13,.053,.086), .022)], '#f8d6bc'), ([cap((.33,-.08,.085), (.42,-.08,.085), .024), cap((.33,-.03,.085), (.42,-.03,.085), .024)], '#e8604c'), ([ell((.33+.12*0,.055,.082), .03,.022,.012)], '#7cc884')], .0066, tris_max=6200),
        *[sculpt(f'n{k+1}', [(band(y[2*k]*1.0 if 0 else -.205+k*.1025, -.205+(k+1)*.1025), WATER)], .0056, tris_max=560, clay_amp=0) for k in range(4)],
        sculpt('chanvit', [([ell((-.78, math.cos(t)*.085, math.sin(t)*.085), .016,.09,.036, (math.degrees(t), 30, 0)) for t in (0, 1.571, 3.1416, 4.712)], metal('#e0a848','#fff0b4','#a87440')), (ell((-.785,0,0), .045,.032,.032), '#f2c04c')], .0062, tris_max=1000, pivot=(-.78,0,0)),
        sculpt('canhlai', [(box((-.56,.02,.12), .07,.012,.09,.01), '#f2c04c'), (box((.42,.03,.15), .05,.011,.055,.01), '#f2c04c')], .0062, tris_max=500, pivot=(-.1,.02,.12))]
@P('ca')
def f():
    B_ = lambda P, n: np.where(((n[:,2] > .75) & (np.hypot((P[:,0]-.01)/.17, (P[:,1]-.01)/.082) < 1))[:,None], hexrgb('#fff4e0'), mix(mix('#f08a4c', '#ffd078', ss(n[:,1], -.5, .9)), '#fff4e0', ss(-n[:,1], .3, .9)))
    return [sculpt('than', [([ell((0,0,0), .25,.135,.07), extr(oval(.19,.10), .115, (.01,.005,.008))], B_), (extr([(-.22,0), (-.37,.12), (-.33,0), (-.37,-.12)], .03), '#f2a04c'), (extr([(-.1,.12), (.02,.2), (.09,.12)], .026), '#f2a04c'), (ell((.165,.045,.062), .026,.028,.014), '#fffdf6'), (ell((.17,.045,.074), .014,.016,.008), '#3a2e40'), (ell((.23,-.03,.03), .02,.01,.02), '#c85a4c')], .0062, tris_max=2300),
        sculpt('bong', [(ell((-.02,.02,.078), .082,.040,.024), lambda P, n: mix('#8fd0ee', '#ffffff', ss(n[:,1]+n[:,2]*.4, -.1, 1)))], .005, tris_max=600, pivot=(-.02,.02,.078))]
@P('bangdk')
def f():
    a = (-24,0,0); L = lambda c, x: [ (cap((x,.60,.05), (x,.80,.13), .016), '#e8eef2'), (ball((x,.815,.136), .042), c) ]
    pl = lambda c, x: (box((x,.588,.062), .075,.012,.085,.01,(24,0,0)), c)
    return [sculpt('ban', [(box((0,.27,0), .27,.27,.13,.03), '#e8f0f2'), (box((0,.56,.04), .30,.035,.16,.02,(24,0,0)), '#3f8ca8'), pl('#a8dcf0', -.13), pl('#ffd8c8', .13), ([ell((-.13,.36,.13), .036,.044,.012), extr([(-.030,.37), (.030,.37), (0,.44)], .02, (-.13,0,.125))], '#3f9cd0'), ([cap((.06,.33+.045*k,.133), (.19-.02*(k%2),.33+.045*k,.133), .009) for k in range(3)], '#e8604c')], .0085, tris_max=1900),
        sculpt('canxanh', L('#3f9cd0', -.13), .0066, tris_max=500, pivot=(-.13,.60,.05)), sculpt('cando', L('#e8604c', .13), .0066, tris_max=500, pivot=(.13,.60,.05))]
# ── a · chậu kính, tàu đồ chơi, chai có bóng bay
@P('chau')
def f():
    X, H, Z, y0 = .52, .50, .24, .30
    return [sculpt('khung', [([box((0,y0-.02,0), X+.04,.022,Z+.04,.01)] + [box((s*X,y0+H/2,z), .016,H/2,.016,.006) for s in (-1,1) for z in (-Z,Z)] + [box((0,y0+H,z), X+.016,.016,.016,.006) for z in (-Z,Z)] + [box((s*X,y0+H,0), .016,.016,Z,.006) for s in (-1,1)], '#3f8ca8'), ([box((s*(X-.06),(y0-.04)/2,z), .035,(y0-.04)/2,.035,.008) for s in (-1,1) for z in (-.17,.17)] + [box((0,.1,0), X-.06,.02,.17,.008)], wood('#d8a870','#a87c5c')), (box((0,y0+.012,0), X-.02,.018,Z-.02,.008), speck('#f6dca4','#e0b878', 40)), ([ell((x,y0+.035,z), .035,.018,.028) for x, z in ((-.38,.1), (.36,.12), (.3,-.08))], '#f2a89c')], .0082, tris_max=2300),
        sculpt('glass_nuoc', [(box((0,y0+.215,0), X-.018,.195,Z-.018,.008), grad('#1c8ed0', '#62c8f0', y0, y0+.42))], .02, tris_max=220, clay_amp=0, ao=0, jitter=0)]
@P('tauthiec')
def f():
    return [sculpt('than', [(ell((0,.0,0), .17,.066,.062), lambda P, n: np.where((np.abs(P[:,1]) < .012)[:,None], hexrgb('#fff4dc'), mix('#e8604c', '#ff9c80', ss(n[:,1], -.3, .9)))), (box((.0,.075,0), .042,.032,.026,.012), '#fff4dc'), (cap((.01,.1,0), (.01,.14,0), .008), '#3f8ca8'), ([ell((x,.012,.058), .017,.017,.009) for x in (-.07,0,.07)], '#8fd4ee')], .0052, tris_max=1500), sculpt('canh', [([ell((-.19,s*.03,0), .008,.032,.014,(0,30*s,0)) for s in (-1,1)] + [cap((-.16,0,0), (-.195,0,0), .011)], '#f2c04c')], .0042, tris_max=400, pivot=(-.19,0,0))]
@P('chai')
def f():   # bottle with coins at the bottom and a little balloon on a straw; origin = bottom
    return [sculpt('glass_chai', [(lathe(curve([(0,0), (.075,.0), (.085,.03), (.085,.17), (.05,.225), (.032,.25), (.032,.285), (0,.285)], 4)), '#bfeaf6')], .0055, tris_max=1300, clay_amp=0),
        sculpt('xu', [([cyl((x,.012+.014*k,z), (x,.022+.014*k,z), .036) for k, (x, z) in enumerate(((-.03,0), (.03,.01), (0,-.02), (.01,.02)))], metal('#e0a848','#fff0b4','#a87440'))], .0045, tris_max=700),
        sculpt('ong', [(tube([(0,.17,0), (0,.31,0), (.03,.37,0), (.15,.41,0)], .008), '#fff4dc'), (cyl((0,.28,0), (0,.302,0), .036), '#f2a05c'), (ell((.19,.415,0), .05,.032,.032), '#f2a05c')], .0046, tris_max=700),
        sculpt('bong', [(ell((0,.125,0), .055,.055,.055), lambda P, n: mix('#e8604c', '#ffb0a0', ss(n[:,1]*.6+n[:,0]*-.3+n[:,2]*.4, -.2, .95))), (cap((0,.165,0), (0,.18,0), .012), '#c84c40')], .0045, tris_max=700, pivot=(0,.175,0))]
P.run()
