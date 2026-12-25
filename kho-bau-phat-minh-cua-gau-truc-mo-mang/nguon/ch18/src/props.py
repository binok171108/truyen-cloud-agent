import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch18/src/_raw/props')
GOLD = metal('#e0ac48', '#fff2bc', '#a8703e'); OAKK = wood('#c08e64', '#8e6656', 40)
def tubeX(x0, x1, r0, r1, y=0, z=0): return cyl((x0,y,z), (x1,y,z), r0, r1)
def rngX(x, R, r, y=0, z=0): return ring((x,y,z), R, r, axis='x', n=26)
@P('kinhnay')
def f():   # present-day child's telescope on a tripod; `ong` turns about the mount
    BL = lambda P, n: mix('#2f6fa0', '#8cc8e8', ss(n[:,1]*.7+n[:,2]*.5, -.4, 1)); R = rotm((0,0,28)); T = lambda p: tuple(np.array((0,.62,.0))+R@np.array(p)); c2 = lambda a, b, r0, r1: cyl(T((a,0,0)), T((b,0,0)), r0, r1)
    return [sculpt('chan', [([cap((0,.56,0), (math.cos(a)*.24,.012,math.sin(a)*.2), .02,.016) for a in (.5,2.6,4.7)], wood('#d8a878','#a87a58',50,1)), (ball((0,.56,0), .04), '#5a6c84'), (cap((0,.3,0), (0,.31,0), .03), '#f0c050')], .0072, tris_max=1500),
            sculpt('ong', [([c2(-.17,.27,.055,.075)], BL), ([c2(.25,.33,.088,.095)], '#ffd05a'), ([c2(-.3,-.15,.036,.04)], '#5a6c84'), ([c2(-.36,-.28,.05,.046)], '#ffd05a'), (extr(star(.036,.017), .012, T((.08,.0,.072)), (0,0,28)), '#fff2c0'), ([cyl(T((.325,0,0)), T((.338,0,0)), .078)], '#bfe8f8'), ([cyl(T((-.368,0,0)), T((-.355,0,0)), .03)], '#bfe8f8')], .0062, tris_max=2300, pivot=(0,.62,0))]
def frame(nen, col=('#3f7ea6', '#8cc8dc'), studs='#ffd85a'):
    c = (0,.42,0)
    return [sculpt('khung', [(ring(c, .335,.026, axis='z', n=44), lambda P, n: mix(col[0], col[1], ss(n[:,1]*.6+n[:,2]*.5, -.2, .9))), ([ball((math.cos(a)*.335,.42+math.sin(a)*.335,.022), .014) for a in np.linspace(0,6.28,17)[:-1]], studs), (lathe([(0,0), (.16,0), (.15,.025), (.04,.05), (.03,.1), (0,.1)]), OAKK)], .0075, tris_max=2300), sculpt('nen', [(cyl((0,.42,-.016), (0,.42,-.004), .325), nen)], .007, tris_max=900)]
def fog(c0, c1): return sculpt('mo', [(cyl((0,.42,.125), (0,.42,.137), .318), lambda P, n: mix(c0, c1, ss(nz3(P, 7, 2), -.2, .4)))], .007, tris_max=700)
NIGHT = lambda P, n: mix('#3c56a0', '#25346e', ss(np.hypot(P[:,0], P[:,1]-.42), .05, .33))
def stars(l, r=.008): return [ell((x,y,.0), r*q, r*q, .006) for x, y, q in l]
@P('guongtrang')
def f():   # round window: the Moon through the glass, with mountains and pits
    cr = [(-.07,.52,.045), (.075,.46,.056), (-.03,.38,.036), (.1,.34,.03), (-.12,.42,.03), (.03,.57,.028), (-.075,.31,.026), (.15,.42,.02)]
    def moon(P, n):
        k = mix('#d8cfc4', '#fff8e4', ss(n[:,0]*-.4+n[:,1]*.5+n[:,2]*.5, -.2, 1))
        for x, y, r in cr: d = np.hypot(P[:,0]-x, P[:,1]-y); k = mix(k, '#b4a8b4', (1-ss(d, r*.6, r*.95))*.7); k = mix(k, '#fffdf2', np.exp(-((d-r)/(r*.22))**2)*.8)
        return k
    def st(o):
        for x, y, r in cr: draw(o, (x,y,.02+math.sqrt(max(.0004,.2**2-x*x-(y-.42)**2))*.42), r, -r*.35)
    return frame(NIGHT, ('#5a70b8', '#a8bcec'), '#ffe690') + [sculpt('sao', [(stars([(-.24,.56,1),(.2,.64,1.2),(.25,.28,1),(-.2,.24,1.3),(-.27,.42,.8),(.05,.71,.9),(.27,.5,.8)]), '#fff2b8')], .0032, tris_max=600), sculpt('trang', [(ell((0,.42,.02), .2,.2,.085), moon)], .0056, tris_max=2600, strokes=st, pivot=(0,.42,.02)), fog('#dfe6f4', '#a4b4d8')]
@P('guongmoc')
def f():   # Jupiter and four little moons; every moon turns about Jupiter
    def jup(P, n): return mix(mix('#f0c890', '#c88a64', ss(np.sin((P[:,1]-.42)*88+np.sin(P[:,0]*30)*.35), -.1, .6)), '#fff2d4', ss(n[:,1]*.4+n[:,2]*.5, .3, 1)*.45)
    m = [sculpt(f't{k+1}', [(ball((x,.42,.055), .0165), c), ([box((x,.42,.055), .03,.0022,.003,.001), box((x,.42,.055), .0022,.03,.003,.001)], c)], .003, tris_max=420, pivot=(0,.42,.055)) for k, (x, c) in enumerate(((-.21,'#fff6c8'), (-.135,'#ffe9a0'), (.14,'#fff6c8'), (.235,'#cfe8ff')))]
    return frame(NIGHT, ('#5a70b8', '#a8bcec'), '#ffe690') + [sculpt('sao', [(stars([(-.2,.62,.7),(.16,.66,.6),(.2,.22,.6),(-.18,.25,.7),(.05,.15,.6)], .006), '#aebce8')], .003, tris_max=400), sculpt('moc', [(ell((0,.42,.055), .07,.066,.05), jup), (ell((.022,.402,.1), .016,.01,.006), '#d8644c')], .0042, tris_max=1100, pivot=(0,.42,.055))] + m
@P('guongxa')
def f():   # day view: a far windmill comes near
    sky = lambda P, n: mix('#bfe6f4', '#6cb4e0', ss(P[:,1], .3, .72)); g = lambda P, n: mix('#5fae5c', '#b4dc78', ss(P[:,1], .1, .3))
    sail = []; frm = []
    for k in range(4): R = rotm((0,0,90*k+24)); q = lambda x, y, hx, hy, hz, z: box(tuple(np.array((0,.47,.075+z))+R@np.array((x,y,0))), hx, hy, hz, .003, (0,0,90*k+24)); frm.append(q(0,.09,.006,.09,.006,.0)); sail.append(q(.026,.1,.022,.07,.004,.002))
    mill = [sculpt('coi', [(cyl((0,.17,.03), (0,.44,.03), .1,.066), lambda P, n: mix('#e8c8a0', '#fff2d8', ss(n[:,0]*-.5+n[:,2]*.5, -.4, .8))), (ell((0,.45,.03), .076,.058,.056), '#4f8a94'), (box((0,.215,.12), .026,.045,.008,.006), '#c8604c'), ([box((0,y,.105-.03*k), .016,.02,.01,.004) for k, y in enumerate((.31,.385))], '#7fb0d4'), (ell((0,.13,.03), .23,.055,.03), g), ([ell((x,.175,.045), .035,.03,.03) for x in (-.15,.16,-.19)], '#5fa45c')], .0062, tris_max=1900, pivot=(0,.42,.02)), sculpt('canh', [(frm, '#a86a4c'), (sail, '#fffaf0'), (ball((0,.47,.085), .017), '#ffd85a')], .0048, tris_max=1500, pivot=(0,.47,.08))]
    return frame(sky, ('#c8785a', '#f4b890'), '#ffe8a8') + [sculpt('may', [([ell((-.17,.62,.0), .07,.024,.01), ell((-.13,.635,.0), .045,.026,.01), ell((.18,.55,.0), .06,.02,.01)], '#ffffff')], .005, tris_max=500)] + mill + [fog('#f4f8f4', '#bcd4dc')]
@P('ongkinh')
def f():   # Lipperhey's tube lying in a cradle; the thin tube slides, the two ends wait for their lenses
    RED = lambda P, n: mix('#8a3f4c', '#e08a74', ss(n[:,1]*.7+n[:,2]*.5, -.4, 1)); y = .2
    holl = lambda x0, x1, r, t: lathe([(r-t,x0), (r,x0), (r,x1), (r-t,x1), (r-t,x0)], (0,y,0), (0,0,-90))
    return [sculpt('gia', [(box((.02,.018,0), .3,.018,.1,.01), OAKK), ([box((x,.075,s*.052), .02,.062,.016,.008,(s*-26,0,0)) for x in (-.16,.2) for s in (-1,1)], OAKK)], .007, tris_max=1100),
            sculpt('ongto', [(tubeX(-.12,.33,.072,.076,y), RED), ([rngX(x,.074,.011,y) for x in (-.115,.02,.2,.33)], GOLD), (tubeX(.328,.336,.062,.062,y), '#4a3444')], .0056, tris_max=2300, pivot=(0,y,0)),
            sculpt('ongnho', [(tubeX(-.36,-.05,.05,.05,y), lambda P, n: mix('#a87a58', '#ecc898', ss(n[:,1]*.7+n[:,2]*.5, -.4, 1))), ([rngX(-.36,.052,.011,y)], GOLD), (tubeX(-.368,-.358,.04,.04,y), '#4a3444')], .005, tris_max=1500, pivot=(0,y,0))]
GL = lambda P, n: mix('#5fb0e4', '#f4fcff', ss(n[:,1]*.5+n[:,2]*.5-n[:,0]*.3, -.3, .9))
@P('kinhloi')
def f(): return sculpt('kinh', [(ell((0,0,0), .06,.06,.03), GL), (ring((0,0,0), .062,.0105, axis='z', n=28), GOLD)], .0042, tris_max=1100)
@P('kinhlom')
def f():
    pf = [(0,-.007), (.02,-.009), (.036,-.017), (.044,-.024), (.044,.024), (.036,.017), (.02,.009), (0,.007)]
    return sculpt('kinh', [(lathe(pf, (0,0,0), (90,0,0)), lambda P, n: mix('#6cc4b4', '#f4fffa', ss(n[:,1]*.5+n[:,2]*.5-n[:,0]*.3, -.3, .9))), (ring((0,0,0), .046,.0105, axis='z', n=28), GOLD)], .0038, tris_max=1100)
@P('giakinh')
def f():   # wooden rack with two notches for the lenses
    return sculpt('gia', [(box((0,.018,0), .17,.018,.06,.01), OAKK), ([box((x,.045,z), .055,.02,.008,.005) for x in (-.09,.09) for z in (-.032,.032)], wood('#d8a878','#a87a58',40))], .0055, tris_max=700)
@P('donxin')
def f():   # petition with a wax seal
    return sculpt('don', [(box((0,0,0), .115,.15,.006,.008), grad('#f0dcb0', '#fff8e4', -.15, .15)), ([cyl((-.115,s*.15,0), (.115,s*.15,0), .014) for s in (-1,1)], '#f4e2b8'), ([box((-.008*(k%2),.1-.03*k,.0075), .08-.012*(k%3),.004,.0025,.002) for k in range(6)], '#8a6a78'), (cyl((.055,-.09,.004), (.055,-.09,.018), .028), '#d8503f'), (box((.05,-.13,.008), .01,.03,.003,.002,(0,0,12)), '#d8503f')], .0044, tris_max=1500)
@P('tuitien')
def f(): return sculpt('tui', [(ell((0,.075,0), .09,.08,.075), speck('#c88a54', '#a86a44', 40)), (ell((0,.165,0), .045,.03,.04), '#c88a54'), (ring((0,.145,0), .036,.01), '#f0c050'), ([cyl((x,.008,z), (x,.02,z), .03) for x, z in ((.12,.04), (.15,-.02), (-.12,.06))] + [cyl((.13,.022,.02), (.13,.034,.02), .03)], GOLD)], .0052, tris_max=1500)
@P('kinhgali')
def f():   # Galileo's long slim tube on a stand, pointing to the sky
    R = rotm((0,0,26)); T = lambda a, z=0: tuple(np.array((0,.98,z))+R@np.array((a,0,0))); BR = lambda P, n: mix('#7a4450', '#d89a78', ss(n[:,1]*.7+n[:,2]*.5, -.4, 1))
    return [sculpt('chan', [([cap((0,.88,0), (math.cos(a)*.3,.014,math.sin(a)*.22), .023,.018) for a in (.5,2.6,4.7)], OAKK), (ball((0,.88,0), .045), GOLD), (cap((0,.88,0), (0,.94,0), .022), GOLD), ([cap((math.cos(a)*.15,.45,math.sin(a)*.11), (math.cos(b)*.15,.45,math.sin(b)*.11), .011) for a, b in ((.5,2.6),(2.6,4.7),(4.7,.5))], OAKK)], .008, tris_max=1900),
            sculpt('ong', [([cyl(T(-.42), T(.5), .046,.054)], BR), ([cyl(T(a), T(a+.035), .062) for a in (-.3,-.02,.24)] + [cyl(T(.47), T(.54), .068,.072), cyl(T(-.5), T(-.42), .05,.056)], GOLD), ([cyl(T(-.56), T(-.5), .036)], '#5a4458'), ([cyl(T(.535), T(.546), .056)], '#bfe8f8')], .0066, tris_max=2300, pivot=(0,.98,0)), ]
@P('sogali')
def f():   # open notebook: a circle for Jupiter, little dots that change place, quill
    pg = lambda s: [box((s*.115,.022,0), .108,.014,.09,.012,(0,0,-s*7))]; rows = []
    for r, xs in enumerate(((-.05,-.025,.035), (.03,.05,.07), (-.06,-.03,.02,.06))): z = -.05+.045*r; rows += [ell((.115+x,.0405-.012*0-(.115+x-.115)*.12,z), .0065,.004,.0065) for x in xs]
    circ = [ring((.115,.04,-.05+.045*r), .011,.0028, n=12) for r in range(3)]
    return sculpt('so', [(box((0,.007,0), .235,.007,.1,.006), '#5a78b0'), (pg(-1), grad('#f4e4bc', '#fff8e4', 0, .05)), (pg(1), grad('#f4e4bc', '#fff8e4', 0, .05)), ([box((-.12,.0365,-.055+.026*k), .07-.01*(k%2),.0022,.0045,.002,(0,0,7)) for k in range(5)], '#7a6a90'), (rows, '#4a4a8a'), (circ, '#c8644c'), (cap((.2,.03,.05), (.3,.19,-.02), .0055), '#fff4e0'), (ell((.315,.215,-.03), .016,.07,.028,(0,0,-30)), grad('#ffffff','#8cc4dc',.15,.28))], .0046, tris_max=2600)
@P('nen')
def f():   # candle in a holder
    return [sculpt('de', [(lathe(curve([(0,0), (.075,0), (.085,.016), (.06,.02), (.026,.024), (.026,.06), (0,.06)], 3)), GOLD), (ring((.095,.022,0), .022,.007, axis='z'), GOLD), (cyl((0,.04,0), (0,.17,0), .021,.019), grad('#f8e8c4', '#fffaf0', .04, .17))], .0046, tris_max=1100), sculpt('lua', [(ell((0,.205,0), .013,.028,.013), grad('#ff9a3c', '#fff4a8', .18, .23))], .0028, tris_max=260, pivot=(0,.18,0))]
@P('canhquat')
def f():   # windmill sails, turn about z
    pr = []; cl = []
    for k in range(4):
        R = rotm((0,0,90*k+20)); m = lambda x, y, hx, hy, hz=.03, z=0: box(tuple(R@np.array((x,y,z))), hx, hy, hz, .02, (0,0,90*k+20)); pr += [m(0,1.1,.05,1.1), m(.42,1.3,.03,.85)] + [m(.21,.5+.32*j,.22,.03) for j in range(6)]; cl.append(m(.21,1.3,.18,.78,.028,-.03))
    return sculpt('canh', [(pr, '#a86a54'), (cl, '#fff4e0'), (ball((0,0,.03), .13), '#ffd85a')], .034, tris_max=2300, pivot=(0,0,0), clay_amp=.004)
P.run()
