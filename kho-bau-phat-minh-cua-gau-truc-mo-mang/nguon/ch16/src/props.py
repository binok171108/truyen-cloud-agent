import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch16/src/_raw/props')
RED, AMB, GRN = '#e8483c', '#ffb528', '#3cb878'; STEEL_B = metal('#4f7aa0','#a8cbe4','#3a5c80')
DO, VANG, XANH = grad('#8a3c44','#b85a58',-.05,.05), grad('#a87830','#d8a850',-.05,.05), grad('#2f6a5c','#58a08a',-.05,.05)
def lens(name, c, pts, r, zz=.02):   # one colour of a signal: lamps on several faces; dark until it glows
    base = {'do': ('#a8453f','#d86a5c'), 'vang': ('#b8862c','#e8b850'), 'xanh': ('#2f7a64','#58b090'), 'tim': ('#8a68c8','#b898e8'), 'hong': ('#e87aa8','#ffb4d0')}[name]
    return sculpt(name, [([ell(p, r if ax != 'x' else zz, r, zz if ax != 'x' else r) for p, ax in pts], lambda P, n: mix(base[0], base[1], ss(n[:,1]*.6+n[:,2]*.4, -.4, .9)))], .006, tris_max=700, clay_amp=0)
@P('dentoy')
def f():   # small toy traffic light on a striped pole
    y = (1.02,.88,.74); return [sculpt('cot', [(lathe(curve([(0,0), (.13,0), (.12,.03), (.03,.05), (0,.05)], 3)), '#4a86a6'), (cap((0,.04,0), (0,.66,0), .024), lambda P, n: np.where((np.sin(P[:,1]*34) > 0)[:,None], hexrgb('#fffaf0'), hexrgb('#f2844c'))), (box((0,.88,0), .095,.225,.07,.03), '#4a7ca0'), ([extr([(-.07,0), (.07,0), (.055,.03), (-.055,.03)], .05, (0,yy+.052,.08)) for yy in y], '#3f6a90'), (ball((0,1.13,0), .03), '#f2b84c')], .0072, tris_max=2300), lens('do', RED, [((0,y[0],.068),'z')], .05), lens('vang', AMB, [((0,y[1],.068),'z')], .05), lens('xanh', GRN, [((0,y[2],.068),'z')], .05)]
@P('denpotts')
def f():   # the first three-colour, four-way light on a pole, with a push-button box for the officer
    Y0 = 1.62; y = (Y0+.19,Y0,Y0-.19); X = .118
    cot = sculpt('cot', [(lathe(curve([(0,0), (.19,0), (.17,.04), (.05,.07), (0,.07)], 3)), '#4a7ca0'), (cap((0,.05,0), (0,1.34,0), .036), STEEL_B), (box((0,Y0,0), .115,.3,.115,.02), STEEL_B), (lathe([(.16,Y0+.29), (.05,Y0+.38), (.02,Y0+.4), (0,Y0+.4)]), '#e8c060'), (box((0,Y0-.31,0), .13,.018,.13,.008), '#e8c060'), ([box((0,yy+.088,.135), .062,.009,.03,.004) for yy in y]+[box((s*.135,yy+.088,0), .03,.009,.062,.004) for yy in y for s in (-1,1)], '#e8c060')], .0088, tris_max=3000)
    F = lambda yy: [((0,yy,X),'z'), ((X,yy,0),'x'), ((-X,yy,0),'x')]
    return [cot, lens('do', RED, F(y[0]), .066, .026), lens('vang', AMB, F(y[1]), .066, .026), lens('xanh', GRN, F(y[2]), .066, .026)]
@P('hopnut')
def f():   # control box: three big push buttons on a slanting top
    a = (38,0,0); hop = sculpt('hop', [(box((0,.26,0), .07,.26,.06,.012), wood('#b8804c','#7a5440')), (box((0,.0,0), .15,.02,.12,.01), '#7a5440'), (box((0,.56,.0), .25,.035,.13,.016,a), '#f2e6c8'), (tube([(-.1,.12,-.07), (-.24,.05,-.12), (-.4,.03,-.1), (-.52,.03,-.02)], .013), '#e0705c')], .0068, tris_max=1700)
    B_ = lambda nm, x, c: sculpt(nm, [(cyl((x,.585,.02), (x,.63,.055), .055), lit(c, '#ffffff', .1, 1.9)), (cyl((x,.58,.016), (x,.597,.029), .066), '#c8d4dc')], .0052, tris_max=600, pivot=(x,.58,.016)); return [hop, B_('nutxanh', -.15, GRN), B_('nutvang', .0, AMB), B_('nutdo', .15, RED)]
def car(body, dark, hood=True, name='xe'):   # square old motor car facing +x
    G = '#a8dcee'; than = [box((-.02,.24,0), .55,.055,.2,.02), box((-.2,.38,0), .36,.12,.22,.03), box((.36,.37,0), .22,.1,.16,.03)]; roof = [box((-.2,.72,0), .4,.028,.25,.02)]+[box((x,.6,s*.2), .018,.12,.018,.006) for x in (-.54,-.2,.13) for s in (-1,1)]
    return [sculpt('than', [(than, lit(body, '#ffffff', .2, 2.4)), (roof, dark), ([box((-.37,.58,s*.205), .145,.09,.008,.004) for s in (-1,1)]+[box((-.035,.58,s*.205), .14,.09,.008,.004) for s in (-1,1)]+[box((.125,.58,0), .008,.09,.18,.004)], G), (box((.585,.38,0), .014,.095,.13,.01), metal('#e8c060','#fff6c8','#a87c3c')), ([ell((.6,.41,s*.15), .035,.042,.042) for s in (-1,1)], '#fff2b8'), ([extr([(-.2,.0), (-.12,.09), (.12,.09), (.2,.0), (.16,.0), (.1,.055), (-.1,.055), (-.16,0)], .075, (x,.19,s*.235)) for x in (-.36,.36) for s in (-1,1)]+[box((0,.17,s*.25), .19,.012,.04,.006) for s in (-1,1)], dark), ([cap((-.36,.17,-.22), (-.36,.17,.22), .02), cap((.36,.17,-.22), (.36,.17,.22), .02)], '#7486a0'), (box((-.6,.3,0), .012,.02,.14,.005), '#c8d4dc'), ([ell((-.61,.35,s*.13), .016,.022,.022) for s in (-1,1)], RED)], .0112, tris_max=4200)] + [sculpt(f'banh{k}', [([ring((x,.17,s*.245), .125,.036, axis='z', n=22) for s in (-1,1)], '#5a6480'), ([cap((x-.1*math.cos(t),.17-.1*math.sin(t),s*.25), (x+.1*math.cos(t),.17+.1*math.sin(t),s*.25), .011) for s in (-1,1) for t in (0,1.05,2.1)], '#f2dca8'), ([ell((x,.17,s*.27), .034,.034,.02) for s in (-1,1)], '#e8c060')], .0085, tris_max=1300, pivot=(x,.17,0)) for k, x in enumerate((-.36,.36))]
P('otoden')(lambda: car('#56688c', '#46567a'))
P('otodo')(lambda: car('#d8604c', '#8a4450'))
@P('xedien')
def f():   # cream and green streetcar
    L = 1.05; body = [box((0,.3,0), L,.11,.285,.03)]; tren = [box((0,.475,0), L,.055,.285,.02)]; up = [box((0,.93,0), L+.05,.045,.33,.03), box((0,1.0,0), L-.25,.04,.2,.02)]; post = [box((x,.71,s*.275), .022,.19,.02,.006) for x in np.linspace(-1.02,1.02,8) for s in (-1,1)]
    return [sculpt('than', [(body, lit('#4a9a88','#8fd0bc',.2,1.4)), (tren, '#fff2d8'), ([box((0,.415,s*.288), L-.01,.013,.008,.004) for s in (-1,1)], '#f0c65a'), (up, '#e8785c'), (post, '#fff2d8'), ([box((x,.71,s*.265), .125,.155,.006,.004) for x in np.linspace(-.875,.875,7) for s in (-1,1)]+[box((s*1.03,.71,0), .008,.155,.24,.004) for s in (-1,1)], '#a8dcee'), (box((0,.15,0), .9,.04,.2,.012), '#6a7c9c'), ([cyl((x,.1,s*.21), (x,.1,s*.27), .1) for x in (-.72,-.45,.45,.72) for s in (-1,1)], '#5a6480'), ([cap((0,1.03,0), (-.28,1.32,0), .014)], '#6a7c9c'), (ell((1.08,.36,0), .03,.05,.05), '#fff2b8')], .0165, tris_max=5200)]
@P('xengua')
def f():   # brown horse with a milk cart
    H = lambda P, n: mix('#9c6444','#d8a070', ss(n[:,1]*.7+n[:,2]*.3,-.5,.9)); hx = .62
    ngua = [ell((hx,.5,0), .25,.13,.115), cap((hx+.18,.55,0), (hx+.31,.78,0), .085,.06), ell((hx+.38,.83,0), .115,.062,.055,(0,0,-22)), ell((hx+.47,.79,0), .05,.045,.045)]+[cap((hx+x,.45,s*.06), (hx+x*1.04,.05,s*.062), .04,.026) for x in (-.18,.17) for s in (-1,1)]+[cap((hx+.31,.88,s*.035), (hx+.3,.95,s*.045), .018,.008) for s in (-1,1)]
    mane = [ell((hx+.2+.03*k,.66+.055*k,0), .035,.05,.03) for k in range(4)]+[cap((hx-.24,.54,0), (hx-.34,.3,0), .035,.02)]
    xe = [box((-.28,.42,0), .38,.03,.21,.012), box((-.28,.62,0), .34,.17,.19,.02)]
    return [sculpt('ngua', [(ngua, H), (mane, '#6a4450'), ([ell((hx+x*1.04,.03,s*.062), .032,.03,.03) for x in (-.18,.17) for s in (-1,1)], '#5c4450'), ([ball((hx+.425,.855,s*.05), .013) for s in (-1,1)], '#33222c'), (ring((hx+.17,.52,0), .13,.018, axis='x', n=16), '#e8604c'), ([cap((hx+.17,.46,s*.125), (-.02,.4,s*.17), .013) for s in (-1,1)], '#b8804c')], .0108, tris_max=3400), sculpt('xe', [(xe, lambda P, n: np.where((P[:,1] > .73)[:,None], hexrgb('#5aa4c0'), hexrgb('#fff4e0'))), (box((-.28,.62,.195), .2,.06,.006,.004), '#5aa4c0'), (box((-.28,.82,0), .39,.025,.23,.012), '#5aa4c0'), ([ring((x,.2,s*.22), .16,.02, axis='z', n=22) for x in (-.46,-.1) for s in (-1,1)], '#e8785c'), ([cap((x-.15*math.cos(t),.2-.15*math.sin(t),s*.22), (x+.15*math.cos(t),.2+.15*math.sin(t),s*.22), .01) for x in (-.46,-.1) for s in (-1,1) for t in (0,.79,1.57,2.36)], '#f2dca8'), ([cap((x,.2,-.22), (x,.2,.22), .018) for x in (-.46,-.1)], '#8e6656')], .0108, tris_max=3400)]
def letters(txt, x0, y, z, h=.085, w=.062, gap=.02, r=.0085):   # block letters made of small rods
    G = {'S': [[(1,1),(0,1),(0,.5),(1,.5),(1,0),(0,0)]], 'T': [[(0,1),(1,1)],[(.5,1),(.5,0)]], 'O': [[(0,0),(0,1),(1,1),(1,0),(0,0)]], 'P': [[(0,0),(0,1),(1,1),(1,.5),(0,.5)]], 'G': [[(1,1),(0,1),(0,0),(1,0),(1,.45),(.55,.45)]]}; out = []
    for i, c in enumerate(txt):
        for l in G[c]: out += tube([(x0+i*(w+gap)+a*w, y+b*h, z) for a, b in l], r)
    return out
@P('cotmorgan')
def f():   # T-shaped signal: a turning head with two arms that can swing up, a hand crank low on the post
    Y0 = 1.42; cot = sculpt('cot', [(lathe(curve([(0,0), (.2,0), (.18,.05), (.06,.09), (0,.09)], 3)), '#4a8a88'), (cap((0,.06,0), (0,1.24,0), .042), lambda P, n: np.where((np.abs(P[:,1]-.9) < .03)[:,None], hexrgb('#f0c65a'), hexrgb('#5a9a98'))), (box((0,.62,.03), .075,.1,.06,.014), '#f2dca8'), (cyl((0,1.2,0), (0,1.27,0), .066), '#f0c65a')], .0085, tris_max=1900)
    dau = sculpt('dau', [(box((0,Y0,0), .085,.16,.085,.02), '#5a9a98'), (lathe([(.12,Y0+.15), (.05,Y0+.22), (.02,Y0+.25), (0,Y0+.25)]), '#f0c65a'), (ball((0,Y0+.27,0), .028), '#e8604c'), (box((0,Y0,.087), .05,.085,.006,.004), '#fff4d8'), (letters('GO', -.036, Y0-.03, .095, .06, .03, .012, .0065), '#3c9a70')], .0062, tris_max=1900, pivot=(0,Y0,0))
    def arm(nm, s):
        a = sculpt(nm, [(box((s*.36,Y0+.02,0), .27,.062,.024,.012), '#fff4d8'), ([box((s*.36,Y0+.02+q*.06,.0), .27,.0075,.028,.004) for q in (-1,1)]+[box((s*.63,Y0+.02,0), .008,.066,.028,.004)], '#e8604c'), (letters('STOP', s*.36-.153, Y0-.022, .025, .083, .06, .022, .0095), '#d8483c'), (letters('STOP', s*.36-.153, Y0-.022, -.025, .083, .06, .022, .0095), '#d8483c'), (cyl((s*.1,Y0+.02,-.03), (s*.1,Y0+.02,.03), .034), '#f0c65a')], .0062, tris_max=2300, pivot=(s*.1,Y0+.02,0)); a.parent = dau; a.location = a.location-dau.location; return a
    tay = [arm('tayT', -1), arm('tayP', 1)]
    quay = sculpt('tayquay', [(cap((0,.62,.09), (0,.62,.125), .018), IRON), (cap((0,.62,.12), (.1,.62,.12), .014), '#e8604c'), (cap((.1,.62,.12), (.1,.62,.185), .018), '#fffaf0')], .0055, tris_max=700, pivot=(0,.62,.1)); return [cot, dau, quay]+tay
@P('dennguoi')
def f():   # pedestrian light: a red standing man above a green walking man
    m = lambda y, walk: [ball((0,y+.05,.05), .0135), cap((0,y+.025,.05), (0,y-.012,.05), .0125)]+([cap((0,y-.012,.05), (s*.022,y-.052,.05), .0075) for s in (-1,1)] if walk else [cap((s*.008,y-.012,.05), (s*.008,y-.055,.05), .0075) for s in (-1,1)])+([cap((0,y+.022,.05), (s*.028,y-.004,.05), .0065) for s in (-1,1)] if walk else [cap((s*.017,y+.022,.05), (s*.018,y-.018,.05), .0065) for s in (-1,1)])
    return [sculpt('cot', [(lathe(curve([(0,0), (.1,0), (.09,.03), (.025,.045), (0,.045)], 3)), '#4a7ca0'), (cap((0,.04,0), (0,.72,0), .02), '#4a7ca0'), (box((0,.86,0), .078,.15,.042,.016), '#4a7ca0'), ([box((0,.86+s*.07,.04), .058,.062,.004,.003) for s in (-1,1)], '#34506e')], .0068, tris_max=1500), sculpt('do', [(m(.93,False), '#e8584c')], .0042, tris_max=600), sculpt('xanh', [(m(.79,True), '#4cc88c')], .0042, tris_max=700)]
@P('xedap')
def f():   # child's bicycle
    A_, B_, C_, D_, E_ = (-.26,.17), (-.03,.17), (-.1,.42), (.17,.43), (.26,.17); T = lambda p, z=0: (p[0],p[1],z)
    khung = sculpt('khung', [([cap(T(p), T(q), .016) for p, q in ((A_,B_),(A_,C_),(B_,C_),(C_,D_),(B_,D_),(D_,E_))]+[cap(T(D_), (.15,.56,0), .013), cap(T(C_), (-.11,.47,0), .012)], '#e8604c'), (cap((.15,.56,-.12), (.15,.56,.12), .012), '#c8d4dc'), ([cap((.15,.56,s*.1), (.12,.555,s*.13), .018) for s in (-1,1)], '#4a90b8'), (ell((-.115,.49,0), .075,.024,.045), '#8a5a48'), (box((.27,.46,0), .06,.05,.075,.012), '#e8b870'), (ring((B_[0],B_[1],.03), .045,.008, axis='z', n=14), '#f0c45c'), ([ball((.27+.03*math.cos(a),.53,.04*math.sin(a)), .025) for a in (0,2.1,4.2)], '#f28aa4')], .0062, tris_max=2600)
    w = [sculpt(f'banh{k}', [(ring((x,.17,0), .145,.02, axis='z', n=26), '#5a6480'), ([cap((x-.14*math.cos(t),.17-.14*math.sin(t),0), (x+.14*math.cos(t),.17+.14*math.sin(t),0), .005) for t in (0,.79,1.57,2.36)], '#e4ecf2'), (ball((x,.17,0), .024), '#f0c45c')], .0058, tris_max=900, pivot=(x,.17,0)) for k, x in enumerate((-.26,.26))]; return [khung]+w
P.run()
