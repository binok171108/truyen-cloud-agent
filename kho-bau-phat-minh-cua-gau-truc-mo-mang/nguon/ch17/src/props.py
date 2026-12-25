import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch17/src/_raw/props')
TAN = lambda P, n: mix('#e8b088', '#ffdcb8', ss(n[:,1]*.6+n[:,2]*.5, -.3, .8)); GAUZE = lambda P, n: mix('#e4e8ea', '#ffffff', ss(np.sin(P[:,0]*520)*np.sin(P[:,2]*520)+n[:,1], -.4, .9))
def heart(r): return [(r*1.05*(16*math.sin(t)**3)/16, r*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/15) for t in np.linspace(0, 2*math.pi, 25)[:-1]]
PADX = (-.4, .02, .44)
@P('buihong')
def f():   # rose bush with one big bloom at a child's nose height, thorny stem in front
    gr = lambda P, n: mix('#3f9458', '#a4dc6c', ss(n[:,1]+nz3(P, 9)*.7, -.5, .9)); rs = random.Random(4)
    lv = [ell((x,y,z), r, r*.8, r*.8) for x, y, z, r in ((-.18,.2,0,.17), (.17,.19,.02,.17), (0,.32,-.06,.19), (-.06,.15,.12,.14), (.2,.36,-.05,.13), (-.22,.36,-.04,.12))]
    st = [cap((.02,.1,.1), (.04,.56,.13), .014, .011)]; th = [cap((.03+.011*s,.36+.05*k,.115+.006*k), (.03+.04*s,.375+.05*k,.12+.006*k), .007, .002) for k, s in ((0,1), (1,-1), (2,1))]
    lf = [ell((.03+.055*s,.44+.05*(s>0),.13), .045,.012,.024,(0,20*s,18*s)) for s in (-1,1)]
    def big(P, n): a = np.arctan2(P[:,1]-.64, P[:,0]-.045); r = np.hypot(P[:,0]-.045, P[:,1]-.64); return mix('#e84f78', '#ffc4d0', ss(np.sin(r*150+a*2.0), -.4, .7)*ss(r, .0, .03))
    small = [ell((x,y,z), .042,.036,.04) for x, y, z in ((-.24,.3,.13), (.27,.27,.12), (-.1,.45,.08), (.24,.46,.03), (-.3,.42,.04), (.1,.2,.18))]
    out = [sculpt('bui', [(lv, gr), (small, lambda P, n: mix('#f0688c', '#ffc8d4', ss(nz3(P, 55), -.2, .5))), (cyl((0,0,0), (0,.06,0), .12,.1), '#a87858')], .0095, tris_max=2300, clay_amp=.006)]
    out.append(sculpt('hoa', [(st, '#5fa050'), (th, '#a86a4c'), (lf, '#7cc458'), ([ell((.045+.052*math.cos(a),.625+.03*math.sin(a*2+1)*.4,.14+.05*math.sin(a)), .05,.05,.03,(0,-math.degrees(a)+90,0)) for a in np.linspace(0,6.28,7)[:-1]] + [ell((.045,.65,.145), .052,.055,.05)], big)], .0052, tris_max=2300, pivot=(.02,.3,.1)))
    return out
@P('chaunuoc')
def f(): return [sculpt('chau', [(lathe(curve([(0,0), (.09,0), (.1,.02), (.16,.07), (.18,.1), (.17,.105), (.13,.06), (0,.04)], 4)), lambda P, n: mix('#f4fafc', '#5fa4c8', ss(.012-np.abs(P[:,1]-.082), 0, .004)))], .0058, tris_max=1400), sculpt('nuoc', [(cyl((0,.05,0), (0,.078,0), .142), grad('#6cc0e8', '#c4ecfa', .05, .08))], .0065, tris_max=450)]
@P('gacto')
def f():   # the clumsy old way: a big lump of gauze with loose ends
    return sculpt('gac', [([ell((0,0,0), .062,.058,.056), ring((0,.0,0), .05,.02, axis='y'), ring((0,.03,0), .042,.017, axis='y'), ring((0,-.03,0), .044,.018, axis='y')], GAUZE), (tube([(.05,-.01,.03), (.1,-.04,.05), (.09,-.1,.05), (.13,-.15,.05)], .011), '#f6f4ee'), (tube([(-.045,.02,.04), (-.09,.05,.05), (-.11,.01,.05)], .01), '#f6f4ee'), (box((.0,.0,.062), .024,.013,.01,.005,(0,0,20)), TAN)], .0045, tris_max=1700)
def strip(x0, x1, hz, y=.009): c = (x0+x1)/2; return [box((c,y,0), (x1-x0)/2,.007,hz,.006)]
@P('daibang')
def f():   # one long strip, sticky side up; gauze pads; crinoline cover; the roll; the end that is cut off
    L = .72
    def st(P, n): e = np.abs(P[:,2]); return mix(mix('#ffe6c6', '#f6cfa4', ss(nz3(P, 16), -.2, .6)*.6), '#dc9c74', ss(e, .066, .072))
    pads = [box((x,.024,0), .062,.012,.044,.01) for x in PADX]
    def cov(P, n): return mix('#bfe6dc', '#f4fffa', ss(np.sin(P[:,0]*190)*np.sin(P[:,2]*190), -.3, .4))
    def swirl(P, n): r = np.hypot(P[:,0]-L, P[:,1]-.1); a = np.arctan2(P[:,1]-.1, P[:,0]-L); f = ss(np.abs(n[:,2]), .6, .9); return mix(mix('#ecb890', '#ffe0c0', ss(n[:,1], -.5, .8)), mix('#c4e8de', '#d8946c', ss(np.sin(r*330+a), -.2, .4)), f)
    return [sculpt('bang', [(strip(-L, L, .078), st)], .0078, tris_max=900, pivot=(-L,.009,0), clay_amp=.0012), sculpt('gacs', [(pads, GAUZE)], .0055, tris_max=1100, pivot=(-L,.009,0), clay_amp=.001),
        sculpt('vai', [([box((0,.03,0), L*.985,.0065,.082,.005)] + [ell((x,.034,0), .075,.014,.055) for x in PADX], cov)], .0075, tris_max=1500, pivot=(-L,.02,0), clay_amp=.0012),
        sculpt('cuon', [(cyl((L,.1,-.082), (L,.1,.082), .1), swirl), (cyl((L,.1,.07), (L,.1,.088), .022), '#8e6656')], .0062, tris_max=1500, pivot=(L,.1,0), clay_amp=.001),
        sculpt('duoi', [(strip(-L+.02, -L+.42, .07, .012), st), (box((-L+.25,.027,0), .06,.012,.042,.01), GAUZE)], .0066, tris_max=900, pivot=(-L,.012,0), clay_amp=.001)]
@P('gac')
def f(): return sculpt('gac', [(box((0,.012,0), .062,.012,.044,.01), GAUZE), ([box((0,.0245,s*.018), .05,.0018,.002,.001) for s in (-1,1)], '#cfdce2')], .0042, tris_max=700, clay_amp=.001)
@P('keo')
def f():   # scissors lying flat, blades toward -x, pivot at the screw
    def half(s, nm): return sculpt(nm, [(box((-.085,.014+.006*s,s*.004), .09,.0055,.0135,.004,(0,-4*s,0)), STEEL), (cap((-.005,.014+.006*s,0), (.075,.014,s*.04), .0095), STEEL), (ring((.112,.014,s*.052), .034,.0105, axis='y'), '#e0604c'), (cyl((0,.004,0), (0,.03,0), .011), '#f0c050')], .0042, tris_max=1200, pivot=(0,.014,0))
    return [half(1, 'luoi1'), half(-1, 'luoi2')]
@P('khungtay')
def f():   # round window (Sao Ước's magic) that shows one finger close up
    c = (0,.42,0); SK = lambda P, n: mix('#f0b898', '#ffe2cc', ss(n[:,1]*.5+n[:,2]*.6, -.4, .8)); y = .53
    out = [sculpt('khung', [(ring(c, .335,.026, axis='z', n=44), lambda P, n: mix('#e09a30', '#ffe68a', ss(n[:,1]*.6+n[:,2]*.5, -.2, .9))), ([extr(star(.034,.016), .016, (math.cos(a)*.335,.42+math.sin(a)*.335,.026)) for a in np.linspace(0,6.28,9)[:-1]], '#fff6cc'), (lathe([(0,0), (.17,0), (.16,.025), (.04,.05), (.03,.1), (0,.1)]), wood('#c08e64','#8e6656',40))], .0072, tris_max=2600),
        sculpt('nen', [(cyl((0,.42,-.016), (0,.42,-.004), .325), lambda P, n: mix('#fff6e2', '#9cd8e4', ss(np.hypot(P[:,0]+.06, P[:,1]-.5)+nz3(P,9)*.03, .05, .38)))], .007, tris_max=800),
        sculpt('tay', [([cap((0,.12,.03), (0,.22,.03), .05,.055), ell((.02,.25,.03), .09,.075,.05), cap((0,.28,.035), (0,.6,.035), .046,.042), cap((-.05,.24,.05), (-.12,.335,.05), .034,.03), ball((.06,.315,.05), .034), ball((.095,.29,.048), .032), ball((.118,.255,.045), .029)], SK), ([ell((0,.622,.066), .024,.022,.016)], '#ffd0c4'), (cap((-.014,.52,.0765), (.016,.545,.0765), .0055), '#e86a72'), (cyl((0,.1,.03), (0,.17,.03), .075,.068), '#5f9cc8')], .0056, tris_max=2600)]
    band = lambda P, n: mix(TAN(P, n), '#c88a64', ss(np.sin(P[:,0]*600)*np.sin(P[:,1]*600), .55, .8)*.5)
    out.append(sculpt('mieng', [(box((0,y,.092), .05,.04,.006,.006), band), (box((0,y,.084), .036,.03,.006,.006), GAUZE)], .0042, tris_max=700, pivot=(0,y,.09), clay_amp=.0008))
    for s, nm in ((-1,'trai'), (1,'phai')): out.append(sculpt(nm, [(box((s*.092,y,.092), .05,.04,.0055,.0055), band), (ell((s*.142,y,.092), .02,.04,.0055), band)], .004, tris_max=600, pivot=(s*.045,y,.09), clay_amp=.0008))
    out.append(sculpt('tim', [(extr(heart(.05), .03, (.19,.56,.06)), lambda P, n: mix('#e8486c', '#ffb0bc', ss(n[:,1]+n[:,2]*.4, -.2, 1)))], .0045, tris_max=600, pivot=(.19,.56,.06)))
    return out
@P('maycuon')
def f():   # hand-cranked winding frame: big roll on the left, small spool + crank on the right
    OAKK = wood('#d8a878', '#a87a58', 40)
    def sw(cx, cy): return lambda P, n: mix(mix('#ecb890', '#ffe0c0', ss(n[:,1], -.5, .8)), mix('#fff2dc', '#d8946c', ss(np.sin(np.hypot(P[:,0]-cx, P[:,1]-cy)*300), -.2, .4)), ss(np.abs(n[:,2]), .6, .9))
    return [sculpt('khung', [(box((0,.02,0), .5,.02,.15,.012), OAKK), ([box((x,.17,z), .024,.15,.018,.01) for x in (-.33,.33) for z in (-.12,.12)], '#5a94a8'), (cap((0,.06,-.09), (0,.06,.09), .02), '#8aa4bc'), ([cap((0,.05,s*.1), (0,.2,s*.1), .014) for s in (-1,1)] + [cap((0,.2,-.1), (0,.2,.1), .018)], '#8aa4bc')], .0075, tris_max=1900),
        sculpt('tang', [(cyl((-.33,.27,-.085), (-.33,.27,.085), .17), sw(-.33,.27)), (cap((-.33,.27,-.14), (-.33,.27,.145), .022), '#f0c050')], .0075, tris_max=1300, pivot=(-.33,.27,0), clay_amp=.001),
        sculpt('dai', [([box((-.165,.325,0), .172,.006,.07,.005,(0,0,-39)), box((.165,.228,0), .172,.006,.07,.005,(0,0,5))], '#ffdcb8')], .0068, tris_max=700, clay_amp=.001),
        sculpt('loi', [(cyl((.33,.27,-.078), (.33,.27,.078), .085), sw(.33,.27))], .006, tris_max=900, pivot=(.33,.27,0), clay_amp=.001),
        sculpt('tayquay', [(cap((.33,.27,-.14), (.33,.27,.16), .02), '#f0c050'), (cap((.33,.27,.165), (.33,.41,.165), .017), IRON), (cap((.33,.41,.16), (.33,.41,.235), .024), '#e0604c')], .0058, tris_max=1100, pivot=(.33,.27,0))]
@P('hopcuon')
def f():   # little cardboard box, a roll peeping out, heart on the front
    return sculpt('hop', [(box((0,.06,0), .075,.06,.055,.008), grad('#7cc0c8', '#a8dce0', 0, .12)), (box((0,.115,0), .078,.012,.058,.006), '#fff6e2'), (box((0,.058,.054), .05,.036,.004,.003), '#fff6e2'), (extr(heart(.024), .01, (0,.058,.06)), '#e85c74'), (cyl((0,.12,-.035), (0,.12,.035), .035), '#ffdcb8')], .0044, tris_max=1300, clay_amp=.001)
@P('balo')
def f():   # canvas rucksack, open at the top
    CV = lambda P, n: mix('#5a8f6c', '#a4cc90', ss(n[:,1]*.5+n[:,2]*.5+nz3(P, 20)*.2, -.4, .9))
    return [sculpt('than', [(lathe(curve([(0,0), (.15,0), (.19,.05), (.19,.25), (.165,.33), (.15,.33), (.165,.25), (.16,.08), (0,.06)], 4), kz=.72), CV), ([box((s*.11,.13,.125), .052,.065,.035,.02) for s in (-1,1)], '#7fb084'), ([box((s*.11,.185,.142), .055,.022,.028,.014) for s in (-1,1)], '#4f8064'), ([cap((s*.11,.19,.17), (s*.11,.14,.168), .009) for s in (-1,1)], '#c08a50'), (cap((-.21,.36,-.06), (.21,.36,-.06), .045), '#e8b45c'), ([ring((s*.13,.36,-.06), .047,.01, axis='x') for s in (-1,1)], '#c08a50')], .0078, tris_max=2600),
            sculpt('nap', [(box((0,.4,-.17), .15,.13,.014,.02,(-14,0,0)), CV), (extr(star(.05,.024), .02, (0,.42,-.158),(-14,0,0)), '#ffd85a')], .0078, tris_max=900, pivot=(0,.31,-.12))]
@P('maybang')
def f():   # the 1924 machine: funnel, two gears, chute
    B_ = lambda P, n: mix('#3f7f9c', '#8cc8d8', ss(n[:,1]*.6+n[:,2]*.5, -.3, .9))
    def g(nm, cx, cy, R, col): return sculpt(nm, [(extr(gear(R, R*.8, 10), .03, (cx,cy,.175)), col), (cyl((cx,cy,.17), (cx,cy,.205), R*.3), '#fff2c8'), ([cyl((cx+math.cos(a)*R*.5,cy+math.sin(a)*R*.5,.17), (cx+math.cos(a)*R*.5,cy+math.sin(a)*R*.5,.196), R*.13) for a in np.linspace(0,6.28,5)[:-1]], '#8a5c4c')], .0058, tris_max=1300, pivot=(cx,cy,.18))
    body = [box((-.1,.22,0), .34,.17,.15,.035), box((-.36,.05,0), .04,.05,.13,.012), box((.16,.05,0), .04,.05,.13,.012)]
    return [sculpt('than', [(body, B_), (lathe([(0,.37), (.07,.37), (.17,.52), (.15,.52), (.05,.4), (0,.4)], (-.24,0,0)), metal('#e0ac48','#fff2bc','#a8703e')), (cap((.02,.38,0), (.02,.5,0), .02), '#e0604c'), (ball((.02,.52,0), .034), '#ffd85a'), (box((.4,.1,0), .27,.014,.11,.01,(0,0,-6)), '#d8a878'), ([box((.4,.125,s*.105), .27,.02,.01,.006,(0,0,-6)) for s in (-1,1)], '#a87a58'), (box((.62,.035,0), .02,.035,.1,.008), '#a87a58'), (box((.12,.33,.152), .07,.03,.008,.006), '#fff6e2')], .0085, tris_max=2800),
            g('banh1', -.2,.22,.115,'#f0b84a'), g('banh2', .0,.2,.085,'#e8745c'),
            *[sculpt(f'm{k}', [(box((.26+.13*k,.137-.014*k,0), .05,.007,.075,.006,(0,0,-6)), TAN), (box((.26+.13*k,.146-.014*k,0), .042,.006,.026,.005,(0,0,-6)), GAUZE)], .0055, tris_max=420, pivot=(.26+.13*k,.137-.014*k,0), clay_amp=.0008) for k in range(3)]]
@P('hopbang')
def f():   # present-day tin with bandages standing in it
    return sculpt('hop', [(box((0,.055,0), .085,.055,.05,.014), lambda P, n: mix('#f27a8c', '#ffb8c0', ss(P[:,1], 0, .11))), (box((0,.055,.05), .05,.034,.004,.003), '#fff8ec'), (extr(heart(.026), .01, (0,.055,.056)), '#e85c74'), ([box((-.05+.034*k,.12+.008*(k%2),0), .013,.045,.034,.012,(0,0,-6+4*k)) for k in range(4)], stripes('#f4c49c', '#ffe4c8', 40, 1, .3))], .0044, tris_max=1500)
@P('khansach')
def f(): return sculpt('khan', [([box((0,.014+.024*k,0), .1,.0125,.068,.011) for k in range(3)], stripes('#fff8e8', '#7cc4dc', 22, 0, .3))], .0052, tris_max=800)
@P('xaphong')
def f(): return sculpt('xp', [(box((0,.026,0), .066,.024,.042,.02), grad('#a4d47c', '#e4f8c0', 0, .05)), (ring((0,.05,0), .022,.004), '#fff8f0')], .0044, tris_max=600)
@P('hopyeu')
def f():   # care box: open wooden box with a heart, lid leaning behind
    W_ = lambda P, n: mix('#d8a878', '#f4d0a0', ss(n[:,1]*.5+n[:,2]*.3+np.sin(P[:,0]*4+P[:,2]*90)*.25, -.5, .8))
    return [sculpt('hop', [([box((0,.012,0), .24,.012,.15,.006), box((0,.075,.142), .24,.075,.011,.006), box((0,.075,-.142), .24,.075,.011,.006), box((-.232,.075,0), .011,.075,.15,.006), box((.232,.075,0), .011,.075,.15,.006)], W_), (extr(heart(.046), .016, (0,.075,.156)), '#e85c74'), ([box((s*.17,.075,.155), .03,.05,.004,.003) for s in (-1,1)], '#7cc0c8')], .0072, tris_max=1700), sculpt('nap', [(box((0,.155,0), .25,.012,.16,.008), W_), (extr(heart(.05), .016, (0,.17,0), (-90,0,0)), '#e85c74')], .0072, tris_max=900, pivot=(0,.155,-.15))]
P.run()
