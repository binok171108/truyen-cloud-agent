import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch06/src/_raw/props')
GRA = lambda P, n: mix('#2c3148', '#a4b4d4', ss(n[:,1]*.6+n[:,2]*.35+nz3(P,45)*.45, .15, 1.05))
CEDAR = wood('#e4a878', '#b87850', 60, 0)
def hexa(r): return [(r*math.cos(math.radians(60*k+30)), r*math.sin(math.radians(60*k+30))) for k in range(6)]
def pencil(L, r, body, tail=None, x0=0):   # lying along x, tip towards +x
    q = [(extr(hexa(r), L*.72, (x0-L*.1,0,0), (0,90,0)), body), (cyl((x0+L*.25,0,0),(x0+L*.42,0,0), r*.98, r*.38), '#f6dcae'), (cap((x0+L*.41,0,0),(x0+L*.47,0,0), r*.36, r*.12), '#333a52')]
    return q+([(cyl((x0-L*.52,0,0),(x0-L*.455,0,0), r*.95), metal('#b8c4d4')), (cap((x0-L*.56,0,0),(x0-L*.52,0,0), r*.8), '#f29eb6')] if tail else [])
@P('butchi')
def f(): return sculpt('but', pencil(.36,.026,'#3f9ab4',1), .0042, tris_max=1300)
@P('butlo')
def f():   # cup of pencils for the table
    st = [(cap((math.cos(a)*.022,.05,math.sin(a)*.022),(math.cos(a)*.055,.21+.02*(k%2),math.sin(a)*.05),.0115), c) for k, (a, c) in enumerate(zip(np.linspace(0,6.28,6,endpoint=False), ('#e0574c','#ffd040','#4a94c0','#82c086','#f0a04c','#8a78c8')))]
    tips = [cap((math.cos(a)*.057,.215+.02*(k%2),math.sin(a)*.052),(math.cos(a)*.064,.245+.02*(k%2),math.sin(a)*.058),.0095,.003) for k, a in enumerate(np.linspace(0,6.28,6,endpoint=False))]
    return sculpt('lo', [(lathe([(.052,0),(.06,.12),(.052,.12),(.046,.02),(0,.02)]), stripes('#f8f4ea','#5fa8c0',28,1)), *st, (tips, '#f6dcae')], .004, tris_max=2200)
@P('giave')
def f():   # easel with a drawing sheet: `la` is the maple leaf drawing
    lf = []; 
    for k, (a, L) in enumerate(((90,.13),(38,.115),(142,.115),(-8,.08),(188,.08))): t = math.radians(a); lf.append(ell((math.cos(t)*L*.5,.68+math.sin(t)*L*.5,.043), L*.56,.03,.006,(0,0,a)))
    return [sculpt('gia', [([cap((s*.25,0,.08),(s*.05,1.08,-.02),.02) for s in (-1,1)]+[cap((0,0,-.32),(0,1.0,-.045),.018), box((0,.40,.05),.3,.018,.04,.008)], wood('#c49464','#8e6656',40,1)), (box((0,.68,.02),.29,.25,.011,.01), '#d8a870'), (box((0,.68,.034),.265,.225,.008,.006), grad('#f4f2ea','#fffef8',.45,.9))], .0085, tris_max=2000),
            sculpt('la', [(lf, lambda P, n: mix('#e0644a','#f8b04c', ss(nz3(P,16)+P[:,1]*2-1.3,-.6,.6))), (cap((0,.66,.043),(.02,.54,.043),.007), '#8e5a48'), ([cap((0,.67,.05),(math.cos(math.radians(a))*.09,.68+math.sin(math.radians(a))*.09,.05),.004) for a in (90,38,142)], '#a8483c')], .0052, tris_max=1000)]
@P('sotrac')
def f(): return sculpt('sot', [(lathe([(.11,0),(.15,.3),(.158,.305),(.158,.325),(.135,.325),(.1,.03),(0,.03)]), lambda P, n: mix('#4f9ab4','#8cc8dc', ss(np.sin(np.arctan2(P[:,2],P[:,0])*14),.2,.8))), (ring((0,.315,0),.146,.012), '#f8f4ea')], .0068, tris_max=1500)
def vo(name, c, sd):   # curly pencil shaving: a scalloped fan
    pts = [(math.cos(a)*(.055+.006*math.sin(k*1.9)), .018+.012*math.sin(a*2+sd), math.sin(a)*(.055+.006*math.sin(k*1.9))) for k, a in enumerate(np.linspace(.2,5.2,18))]
    return sculpt(name, [([ell((p[0]*.72,p[1],p[2]*.72), .024,.007,.018,(0,-math.degrees(math.atan2(p[2],p[0])),18)) for p in pts], '#f8dcb0'), ([ell((p[0],p[1]+.005,p[2]), .0085,.0085,.0095) for p in pts], c)], .0038, tris_max=900)
@P('vobut1')
def f(): return vo('vo', '#3f9ab4', 0)
@P('vobut2')
def f(): return vo('vo', '#e0574c', 2)
@P('thanchi')
def f():   # raw lump of graphite, dark and shiny
    return sculpt('cuc', [([ell((0,.07,0), .1,.066,.075,(0,20,12)), ell((.05,.085,.02), .06,.05,.05,(0,-30,-18)), ell((-.055,.06,.015), .06,.05,.055,(10,0,24))], GRA)], .006, tris_max=700, strokes=lambda o: [crease(o, [(-.08+.05*k,.14,-.05),(-.05+.05*k,.09,.08)], .02,.008) for k in range(4)], clay_amp=.004)
@P('cuudau')
def f():   # the sheep that gets its mark; faces +x, flank to the reader
    r = random.Random(4); w = [ell((0,.36,0), .25,.18,.17)]+[ball((math.cos(a)*.2*q, .37+math.sin(a)*.13*q, .09*s), .078) for s in (-1,1) for q, n in ((1,9),(.45,5)) for a in np.linspace(0,6.28,n,endpoint=False)]+[ball((.22,.5,0),.075), ball((-.25,.4,0),.06)]
    D = '#6a6078'; return [sculpt('cuu', [(w, lambda P, n: mix('#dcdce8','#fffdf6', ss(n[:,1]+nz3(P,16)*.4, -.7,.5))), ([ell((.33,.46,0), .105,.08,.075,(0,0,-24)), ell((.4,.42,0), .05,.045,.05)]+[ell((.27,.5,s*.09), .022,.028,.058,(0,s*20,0)) for s in (-1,1)]+[cap((a*.13,.22,b*.085),(a*.13,.025,b*.085),.034,.03) for a in (-1,1) for b in (-1,1)], D), (ball((.365,.49,.066),.017), '#ffffff'), (ball((.37,.49,.076),.011), '#2c2430'), (ell((.445,.43,.02),.012,.012,.03), '#f2a0a8')], .0085, tris_max=2600),
        sculpt('dau', [(tube([(-.13,.45,.175),(-.06,.33,.186),(.0,.45,.186),(.07,.33,.182)], .02), GRA)], .006, tris_max=500, pivot=(-.03,.39,.17))]
@P('chiquan')
def f():   # graphite stick wrapped in string
    return sculpt('que', [(cap((-.15,0,0),(.15,0,0),.019,.015), GRA), ([ring((-.12+.0185*k,0,0),.022,.0085,'x',12) for k in range(11)], lambda P, n: mix('#f4e4b8','#c8a05c', ss(np.sin(P[:,1]*160+P[:,0]*90),.1,.9)))], .0042, tris_max=1700)
BOWL = [(0,0),(.08,0),(.15,.06),(.158,.072),(.142,.072),(.07,.018),(0,.018)]
@P('todat')
def f(): return [sculpt('to', [(lathe(curve(BOWL,3)), lambda P, n: mix('#f8f4ea','#d8844c', ss(P[:,1],.052,.062)))], .006, tris_max=1000), sculpt('dat', [([ell((0,.045,0),.105,.052,.1), ell((.02,.085,.0),.062,.04,.06), ell((-.04,.075,.03),.045,.03,.04)], lambda P, n: mix('#b87a5c','#e8b490', ss(n[:,1]+nz3(P,30)*.5,-.4,.8)))], .006, tris_max=700, pivot=(0,.02,0))]
@P('tothan')
def f(): return [sculpt('to', [(lathe(curve(BOWL,3)), lambda P, n: mix('#f8f4ea','#4a88b0', ss(P[:,1],.052,.062)))], .006, tris_max=1000), sculpt('than', [([ell((0,.045,0),.105,.05,.1), ell((0,.085,0),.06,.045,.06)], lambda P, n: mix('#2c3148','#7484a8', ss(n[:,1]+nz3(P,60)*.7,.1,1.1)))], .006, tris_max=700, pivot=(0,.02,0))]
@P('giaythu')
def f():   # test sheet on a slanted board: three strokes, H thin and pale, HB in between, B thick and dark
    zz = lambda y: .031-.364*(y-.22); X = [box((0,.22,0),.33,.215,.012,.01,(-20,0,0))]
    def row(name, y, r, c, s, h=.034):
        w = lambda pts: tube([(px, y+py*h, zz(y+py*h)) for px, py in pts], max(.0058, r*.62))
        H = [w([(-.27,-1),(-.27,1)]), w([(-.225,-1),(-.225,1)]), w([(-.27,0),(-.225,0)])]
        def Bb(x): return [w([(x,-1),(x,1)]), w([(x,1),(x+.03,.8),(x+.032,.3),(x,.05)]), w([(x,.05),(x+.036,-.2),(x+.036,-.75),(x,-1)])]
        L = H if s == 'H' else H+Bb(-.18) if s == 'HB' else Bb(-.26)
        return sculpt(name, [(tube([(x, y+.026*math.sin(x*34), zz(y+.026*math.sin(x*34))) for x in np.linspace(-.1,.27,22)], r), c), (L, c)], max(.0032, r*.45), tris_max=1000, clay_amp=.0004)
    return [sculpt('bang', [(X, wood('#c49464','#8e6656')), (box((0,.22,.013),.3,.186,.009,.006,(-20,0,0)), '#fffdf4'), ([cap((s*.22,.04,.055),(s*.22,.22,-.15),.012) for s in (-1,1)]+[box((0,.02,.09),.31,.013,.025,.006)], '#8e6656')], .0068, tris_max=1600),
            row('net1', .335, .0062, '#a8b0c4', 'H'), row('net2', .225, .0095, '#6c7690', 'HB'), row('net3', .115, .0165, '#262b42', 'B')]
@P('khay')
def f():   # tray with four thin rods: soft grey before firing, dark after
    def rods(c, y): return [(cap((-.14,y,-.075+.05*k),(.14,y,-.075+.05*k),.0135), c) for k in range(4)]
    return [sculpt('khay', [(box((0,.01,0),.2,.01,.125,.008), metal('#a8785c','#e8c0a0','#7c5444')), ([box((0,.025,s*.12),.2,.018,.009,.005) for s in (-1,1)]+[box((s*.195,.025,0),.009,.018,.12,.005) for s in (-1,1)], metal('#a8785c','#e8c0a0','#7c5444'))], .006, tris_max=900), sculpt('song', rods('#a89ca4',.034), .005, tris_max=700), sculpt('chin', rods(GRA,.034), .005, tris_max=700)]
@P('lonung')
def f():   # small brick kiln: `cua` opens, `lua` glows
    brick = lambda P, n: mix('#e09c78', '#f8d0b0', ss(P[:,1]+nz3(P,3)*.12, .05, 1.0))
    r = random.Random(3); bk = [box((sx*(.355+.02*(j%2)), .17+.115*j, .355), .062, .036, .022, .012) for sx in (-1,1) for j in range(5)]+[box((.445, .15+.15*j, -.18+.2*k+.1*(j%2)), .02, .038, .07, .012) for j in range(4) for k in range(2)]+[box((-.445, .15+.15*j, -.18+.2*k+.1*(j%2)), .02, .038, .07, .012) for j in range(4) for k in range(2)]+[box((math.sin(t)*.36, .60+math.cos(t)*.17, .345), .036, .055, .03, .012, (0,0,-math.degrees(t))) for t in np.linspace(-1.0,1.0,7)]
    return [sculpt('lo', [([box((0,.36,0),.45,.36,.36,.05), ell((0,.72,-.02),.42,.34,.34)], brick), (bk, '#cf7656'), (cyl((0,.98,-.2),(0,1.2,-.2),.13), '#8a98b0'), (box((0,.05,.02),.5,.05,.4,.02), '#c8ccd4'), (box((0,.44,.355),.27,.25,.03,.02), '#5f7a9c'), (box((0,.44,.385),.21,.19,.012,.01), '#3a3040')], .0125, tris_max=4200, jitter=.01, ao=.2),
            sculpt('lua', [([ell((-.1+.065*k,.36+.03*(k%2),.395),.045,.075+.02*(k%2),.012) for k in range(4)], grad('#ff8a3c','#ffe07a',.28,.46))], .008, tris_max=500),
            sculpt('cua', [(box((0,.44,.42),.23,.21,.018,.015), metal('#5a7498','#a8c0dc','#42587c')), ([box((0,.44+s*.12,.441),.2,.016,.008,.005) for s in (-1,1)]+[ball((.17,.44,.455),.022)], '#e8c060')], .009, tris_max=900, pivot=(-.23,.44,.42))]
@P('nuago')
def f():   # lower half of a pencil with a groove
    return sculpt('go', [(extr([(-.05,-.028),(.05,-.028),(.052,.006),(.016,.006),(.012,-.008),(-.012,-.008),(-.016,.006),(-.052,.006)], .52, (0,.03,0), (0,90,0)), CEDAR)], .0055, tris_max=1100)
@P('nuago2')
def f(): return sculpt('go', [(extr([(-.052,-.004),(-.016,-.004),(-.012,.01),(.012,.01),(.016,-.004),(.052,-.004),(.05,.03),(.03,.044),(-.03,.044),(-.05,.03)], .52, (0,.004,0), (0,90,0)), CEDAR)], .0055, tris_max=1100)
@P('ruot')
def f(): return sculpt('ruot', [(cap((-.255,.012,0),(.255,.012,0),.0125), GRA)], .0045, tris_max=500)
@P('butmoi')
def f(): return sculpt('but', pencil(.5,.036,CEDAR), .0055, tris_max=1400)
P.run()
