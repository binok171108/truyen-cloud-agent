import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch19/src/_raw/props')
GOLD = metal('#e0ac48', '#fff2bc', '#a8703e'); OAKK = lambda P, n: mix('#a8704c', '#e0b080', ss(n[:,1]*.5+n[:,2]*.35+n[:,0]*.1+np.sin(P[:,1]*46+np.sin(P[:,0]*9))*.16, -.45, .75)); DARKB = lambda P, n: mix('#74503f', '#b88458', ss(n[:,1]*.6+n[:,2]*.4, -.4, .9)); PEW = lambda P, n: mix('#a8b0c0', '#eef2f6', ss(n[:,1]*.4+n[:,2]*.5+nz3(P, 14)*.25, -.2, .9))
@P('mayanh')
def f():   # present-day toy-coloured camera, own design
    PK = lambda P, n: mix('#e8788c', '#ffc4cc', ss(n[:,1]*.7+n[:,2]*.4, -.4, 1))
    return [sculpt('may', [(box((0,0,0), .12,.078,.045,.026), PK), (box((0,-.012,.0), .122,.03,.047,.012), '#fff4e8'), (box((-.045,.088,0), .034,.018,.028,.01), '#8cc8dc'), (cyl((.07,.075,0), (.07,.094,0), .02), '#f0c050'), (cyl((0,-.006,.04), (0,-.006,.078), .053,.05), '#fff4e8'), (ring((0,-.006,.08), .044,.01, axis='z', n=26), '#5a8cac'), (ell((0,-.006,.076), .036,.036,.014), lambda P, n: mix('#33507c', '#a4dcf4', ss(n[:,1]*.7-n[:,0]*.4, .1, .9))), (ell((.07,.044,.046), .018,.013,.008), '#fff2b8'), (ell((-.078,.048,.046), .01,.01,.007), '#e85c4c')], .0046, tris_max=2300)]
@P('mattroi')
def f():   # painted sun that wheels across the sky; pivot far below = middle of its arc
    c = (0,1.36,0)
    return sculpt('mt', [(ell(c, .23,.23,.05), lambda P, n: mix('#ffb038', '#fff2a0', ss(n[:,1]*.5+n[:,2]*.5, -.2, .9))), ([extr([(-.045,.27), (.045,.27), (0,.4)], .05, c, (0,0,30*k)) for k in range(12)], lambda P, n: mix('#ff9c30', '#ffe07a', ss(n[:,2], .2, 1)))], .0095, tris_max=1500, pivot=(0,0,0))
@P('hoptoi')
def f():   # dark box with a lens to the right (+x), slot on the top, cap on the lens
    y = .16
    return [sculpt('hop', [(box((-.03,y,0), .19,.14,.13,.012), OAKK), ([box((-.03,y+s*.128,0), .197,.016,.137,.008) for s in (-1,1)] + [box((-.03+s*.178,y,0), .018,.14,.137,.008) for s in (-1,1)], DARKB), (box((-.12,y+.146,0), .012,.006,.1,.003), '#3a3044'), ([ball((q*.12-.03,y,.133), .011) for q in (-1,1)], GOLD), (cyl((.15,y,0), (.25,y,0), .066,.06), GOLD), (ring((.25,y,0), .055,.011, axis='x', n=26), GOLD), (ell((.243,y,0), .014,.05,.05), lambda P, n: mix('#33507c', '#b4e4f8', ss(n[:,1], -.2, .9)))], .0062, tris_max=2600),
            sculpt('nap', [(cyl((.245,y,0), (.29,y,0), .072), lambda P, n: mix('#6a4a5c', '#b8848c', ss(n[:,1], -.3, 1))), (ball((.297,y,0), .02), '#f0c050')], .005, tris_max=700, pivot=(.27,y,0))]
def view(s=1.0):   # the view from the window: tower left, barn roof right, pear tree, courtyard, light on both sides
    z = .009; g = lambda c: c
    return [(box((0,.09,z-.003), .108,.078,.004,.004), '#e4dfd8'), (extr([(-.098,.02), (-.052,.02), (-.052,.125), (-.075,.15), (-.098,.125)], .007, (0,0,z)), '#6e6878'), (extr([(-.052,.02), (-.045,.02), (-.045,.12), (-.052,.125)], .007, (0,0,z)), '#b8b0b4'), (extr([(.03,.02), (.1,.02), (.1,.13), (.064,.105)], .007, (0,0,z)), '#847c8a'), (extr([(-.04,.02), (.03,.02), (.05,.075), (-.03,.075)], .007, (0,0,z)), '#a8a0a8'), (extr([(-.03,.075), (.05,.075), (.036,.1), (-.02,.1)], .007, (0,0,z)), '#c8c0c0'), (ell((.012,.12,z), .022,.02,.005), '#7c7684')]
@P('tamthiec')
def f():   # pewter plate: bare metal, dark varnish coat, and the picture that comes out
    return [sculpt('tam', [(box((0,.09,0), .125,.092,.0065,.006), PEW)], .0044, tris_max=700, pivot=(0,.09,0)), sculpt('hinh', view(), .0042, tris_max=1700, pivot=(0,.09,0), clay_amp=.0006), sculpt('nhua', [(box((0,.09,.0155), .116,.084,.004,.004), lambda P, n: mix('#7a5646', '#c89868', ss(nz3(P, 22, 2)*.7+P[:,1]*3, .0, .7)))], .0042, tris_max=600, pivot=(0,.09,.0155), clay_amp=.0006)]
@P('giado')
def f():   # little easel for the plate + tray under it
    return sculpt('gia', [(lathe(curve([(0,0), (.17,0), (.19,.03), (.175,.032), (.16,.014), (0,.012)], 3), kz=.62), lambda P, n: mix('#6fa4bc', '#cfeaf2', ss(n[:,1], -.3, .9))), ([cap((s*.09,.014,.02), (s*.075,.17,-.035), .009) for s in (-1,1)] + [cap((0,.014,-.075), (0,.15,-.035), .009), cap((-.1,.045,.022), (.1,.045,.022), .009)], OAKK)], .006, tris_max=1400)
@P('lodau')
def f():   # bottle of lavender oil with a sprig label
    return [sculpt('glasslo', [(lathe(curve([(0,0), (.05,0), (.06,.02), (.06,.11), (.03,.145), (.024,.185), (.03,.195), (0,.195)], 4)), grad('#8c78c8', '#d4c8f4', 0, .18))], .0045, tris_max=1100), sculpt('nhan', [(box((0,.065,.056), .035,.03,.008,.006), '#fff6e2'), (cap((0,.045,.066), (0,.07,.066), .0035), '#5f9c5c'), ([ell((x,.075+.008*k,.066), .008,.007,.004) for k, x in enumerate((-.006,.006,0))], '#8c6cc8'), (cyl((0,.19,0), (0,.225,0), .024,.028), speck('#d8ac78','#a87a58',80))], .0036, tris_max=900)]
@P('anhpho')
def f():   # framed street picture on an easel; three passers-by can fade, the one who stands still stays
    S = lambda a, b: grad(a, b, .5, 1.2); z = .012
    out = [sculpt('khung', [([cap((s*.2,.62,-.02), (s*.27,.0,.06), .017) for s in (-1,1)] + [cap((0,.8,-.03), (0,.0,-.22), .017), cap((-.26,.4,.03), (.26,.4,.03), .016)], OAKK), ([box((0,.78+s*.29,0), .43,.03,.022,.01) for s in (-1,1)] + [box((s*.4,.78,0), .03,.3,.022,.01) for s in (-1,1)], GOLD)], .0082, tris_max=2300),
        sculpt('nen', [(box((0,.78,-.006), .39,.28,.008,.005), S('#e8e0dc', '#fbf6f2'))], .0062, tris_max=300, clay_amp=.0004)]
    L_ = lambda nm, pr, c, v=.005, t=700: out.append(sculpt(nm, [(pr, c)], v, tris_max=t, clay_amp=.0004, ao=.15, jitter=.01))
    L_('duong', [extr([(-.38,.505), (.38,.505), (.13,.775), (.02,.775)], .006, (0,0,.004))], grad('#d8ccc8', '#f0e8e4', .5, .78))
    L_('nhaT', [extr([(-.38,.60), (-.02,.785), (-.02,.895), (-.13,.93), (-.16,.965), (-.27,.985), (-.3,1.03), (-.38,1.045)], .008, (0,0,.004))], grad('#8c8294', '#b4a8b4', .6, 1.0)); L_('nhaP', [extr([(.38,.58), (.13,.785), (.13,.885), (.22,.905), (.25,.945), (.34,.96), (.38,1.0)], .008, (0,0,.004))], grad('#a094a4', '#ccc0c8', .6, 1.0))
    L_('cua', [box((-.34+.068*k,y0+dy-.022*k*(1 if dy > 0 else -.35),.0095), .013-.0014*k,.022-.003*k,.003,.002) for k in range(4) for y0, dy in ((.9,.055),(.9,-.03))] + [box((.345-.062*k,.88+dy-.016*k*(1 if dy > 0 else -.3),.0095), .012-.0014*k,.02-.003*k,.003,.002) for k in range(3) for dy in (.045,-.035)], '#5e5468', .0036, 1100)
    L_('cay', [ell((-.235+.066*k,.715+.018*k,.012), .036-.006*k,.05-.008*k,.007) for k in range(4)] + [ell((.315-.058*k,.70+.024*k,.012), .034-.006*k,.047-.008*k,.007) for k in range(3)] + [cap((-.235+.066*k,.62+.036*k,.01), (-.235+.066*k,.69+.02*k,.01), .005) for k in range(3)], lambda P, n: mix('#6c6478', '#a89cac', ss(n[:,1]+nz3(P, 60)*.4, -.4, .9)), .0046, 1300)
    def man(x, y, h, c='#5e5468', step=.02, hat=True): return [(cap((x,y+h*.45,z), (x,y+h*.68,z), h*.13), c), (ball((x,y+h*.86,z), h*.115), '#c8b4ac'), ([cap((x,y+h*.42,z), (x+s*step,y+.006,z), h*.055) for s in (-1,1)], '#4a4256')] + ([(cyl((x,y+h*.93,z), (x,y+h*1.12,z), h*.09), c)] if hat else [])
    out.append(sculpt('n1', man(-.12,.53,.17), .0042, tris_max=700, pivot=(-.12,.6,z))); out.append(sculpt('n2', man(.07,.6,.13, '#6a5c74', .016, False) + [(extr([(.045,.606), (.095,.606), (.07,.68)], .012, (0,0,z)), '#7a6884')], .0038, tris_max=700, pivot=(.07,.66,z)))
    out.append(sculpt('n3', [(ell((.235,.6,z), .052,.034,.012), '#6a5c6e'), (cap((.28,.62,z), (.3,.655,z), .014), '#6a5c6e'), (ell((.312,.665,z), .022,.012,.01), '#6a5c6e'), ([cap((.235+q,.585,z), (.235+q*1.2,.535,z), .007) for q in (-.036,-.02,.022,.04)], '#5a4c60'), (box((.16,.6,z), .03,.03,.01,.006), '#7c6c84'), ([ring((.16+q,.555,z), .02,.005, axis='z', n=14) for q in (-.02,.022)], '#5a4c60')], .0044, tris_max=1100, pivot=(.23,.6,z)))
    out.append(sculpt('dung', man(-.27,.52,.15, '#4e4460', .012, True) + [(cap((-.262,.58,z+.004), (-.235,.555,z+.004), .008), '#4a4256'), (box((-.225,.53,z), .018,.014,.01,.003), '#6a4c44'), (ball((-.19,.575,z), .014), '#c8b4ac'), (cap((-.19,.535,z), (-.192,.56,z), .016), '#7c6a80'), (cap((-.2,.555,z+.006), (-.226,.552,z+.006), .006), '#7c6a80')], .0036, tris_max=1200, pivot=(-.27,.6,z))); return out
@P('mayco')
def f():   # big wooden studio camera on a tripod, lens toward +z, cloth at the back
    y = .82
    return [sculpt('may', [([cap((0,y-.13,0), (math.cos(a)*.27,.014,math.sin(a)*.25), .022,.018) for a in (.52,2.62,4.71)], OAKK), (box((0,y,-.02), .13,.12,.15,.012), OAKK), ([box((0,y+s*.112,-.02), .137,.014,.157,.007) for s in (-1,1)], DARKB), (cyl((0,y,.12), (0,y,.24), .068,.062), GOLD), (ring((0,y,.24), .057,.012, axis='z', n=26), GOLD), (ell((0,y,.232), .05,.05,.014), lambda P, n: mix('#33507c', '#b4e4f8', ss(n[:,1]-n[:,0]*.4, -.1, .9))), (ell((0,y+.04,-.17), .16,.15,.07), lambda P, n: mix('#4a4a78', '#8c8cc0', ss(n[:,1]+nz3(P,14)*.4, -.4, .9))), (ell((0,y-.12,-.2), .13,.14,.045), '#5a5a8c'), (box((0,y-.135,-.02), .1,.016,.1,.008), GOLD)], .0082, tris_max=2700),
            sculpt('nap', [(cyl((0,y,.235), (0,y,.282), .075), lambda P, n: mix('#a84c5c', '#f09a94', ss(n[:,1], -.3, 1))), (ball((0,y,.288), .02), '#f0c050')], .0052, tris_max=700, pivot=(0,y,.26))]
@P('giadau')
def f():   # iron head-rest stand
    return sculpt('gia', [(lathe(curve([(0,0), (.15,0), (.15,.02), (.05,.04), (.02,.07), (0,.07)], 3)), IRON), (cap((0,.05,0), (0,.86,0), .014), IRON), (ball((0,.55,0), .026), GOLD), (cap((0,.84,0), (0,.84,.05), .012), IRON), ([cap((0,.84,.03), (s*.085,.84,.05), .012) for s in (-1,1)] + [cap((s*.085,.84,.05), (s*.09,.84,.16), .012) for s in (-1,1)], IRON), ([ball((s*.09,.84,.16), .022) for s in (-1,1)], '#e88a7a')], .0066, tris_max=1500)
def face(tag, x, y, r, skin, hair, body, kind, z=.012, eye='#3a2a3e', mouth='#d8586c', cheek=None):
    """one little portrait made of flat clay layers, every colour its own crisp node"""
    o = []; S_ = lambda nm, pr, c, v=.0034, t=700: o.append(sculpt(f'{tag}_{nm}', [(pr, c)], v, tris_max=t, clay_amp=.0003, ao=.15, jitter=.01))
    ears = [ball((x+s*r*.86,y+r*.98,z), r*.36) for s in (-1,1)] if kind != 'com' else [ell((x+s*r*.98,y-r*.38,z), r*.34,r*.62,.013) for s in (-1,1)]      # Cốm: tóc ngắn ôm má
    S_('than', [extr([(x-r*.95,y-r*2.3), (x+r*.95,y-r*2.3), (x+r*.5,y-r*.8), (x-r*.5,y-r*.8)], .012, (0,0,z-.004))], body)
    S_('toc', [ell((x,y+r*.12,z-.002), r*1.2,r*1.1,.013)] + ears, hair)
    S_('mat', [ell((x,y-r*.12,z+.012), r*.92,r*.8,.011)], skin)
    if kind == 'gau': S_('quang', [ell((x+s*r*.36,y-r*.04,z+.0205), r*.25,r*.29,.0055,(0,0,s*18)) for s in (-1,1)], '#5a4e60'); S_('mu', [ell((x+r*.1,y+r*.86,z+.01), r*.85,r*.24,.02,(0,0,-8))], '#e0703c' if cheek else '#7c7284')
    else: S_('mai', [ell((x+q*r*.42,y+r*.5,z+.019), r*.4,r*.24,.007,(0,0,-q*24)) for q in (-1,1)], hair)
    if kind == 'com' and cheek: S_('hoa', [ell((x+r*.42+r*.2*math.cos(a),y+r*1.08+r*.2*math.sin(a),z+.022), r*.17,r*.17,.005) for a in np.linspace(0, 2*math.pi, 6)[:-1]], '#f48aa4', .0026, 400); S_('nhuy', [ell((x+r*.42,y+r*1.08,z+.027), r*.11,r*.11,.004)], '#ffd45c', .0026, 160); S_('co', [cap((x+s*r*.34,y-r*.86,z+.010), (x-s*r*.06,y-r*1.34,z+.010), r*.075) for s in (-1,1)], '#fffaf4', .0026, 300)
    S_('mieng', tube([(x-r*.2,y-r*.42,z+.024), (x,y-r*.52,z+.0245), (x+r*.2,y-r*.42,z+.024)], .0032), mouth, .0024, 300)
    S_('ma', [ell((x+s*r*.36,y-r*.06,z+.0255), r*.105,r*.15,.003) for s in (-1,1)], eye if kind != 'gau' else '#fffaf4', .0024, 300)
    if cheek: S_('hong', [ell((x+s*r*.58,y-r*.32,z+.0215), r*.15,r*.1,.003) for s in (-1,1)], cheek, .0026, 260)
    return o
@P('anhnhom')
def f():   # framed silver picture: two friends sharp, the panda who sneezed is a blur
    out = [sculpt('khung', [([box((0,s*.15,0), .275,.024,.016,.008) for s in (-1,1)] + [box((s*.252,0,0), .024,.165,.016,.008) for s in (-1,1)], GOLD), (box((0,0,-.006), .245,.145,.007,.005), lambda P, n: mix('#b8b0bc', '#ece6ea', ss(-np.hypot(P[:,0], P[:,1])*4, -1.0, 0)))], .0056, tris_max=1500)]
    out += face('c', -.155,.03,.05, '#e6dcd8','#4e4658','#a89ca8','com', mouth='#7a6a78') + face('d', .155,.03,.05, '#c4b4b0','#7c6470','#8a8098','doozie', mouth='#5a4a58')
    for k, (dx, a) in enumerate(((-.034,.0), (.0,.003), (.034,.0))): out.append(sculpt(f'nhoe{k}', [([ell((dx,.035,.004+a), .05,.052,.009), box((dx,-.075,.003+a), .042,.05,.006,.005)] + [ball((dx+s*.044,.082,.003+a), .017) for s in (-1,1)], ('#cfc6cc','#f2ecee','#d8d0d6')[k]), ([ell((dx+s*.019,.034,.0125+a), .012,.014,.004) for s in (-1,1)], '#a098a6')], .0042, tris_max=800, clay_amp=.0003, ao=.1))
    return out
@P('mayso')
def f():   # first digital camera (1975) as a friendly box: lens, cassette on the side, little screen with a smile made of dots
    y = .11; px = [(i, j) for i in range(7) for j in range(7) if (j == 5 and i in (2,4)) or (j == 2 and i in (1,5)) or (j == 1 and i in (2,3,4))]
    return [sculpt('may', [(box((-.17,y,0), .13,.105,.09,.016), lambda P, n: mix('#4a86ac', '#9cd0e0', ss(n[:,1]*.6+n[:,2]*.4, -.4, 1))), (box((-.17,y+.115,0), .06,.014,.03,.008), '#5a6c84'), (cyl((-.17,y+.02,.085), (-.17,y+.02,.14), .05,.046), '#5a6480'), (ell((-.17,y+.02,.138), .038,.038,.012), lambda P, n: mix('#33507c', '#b4e4f8', ss(n[:,1]-n[:,0]*.4, -.1, .9))), (box((-.17,y-.065,.09), .075,.028,.008,.005), '#fff0d2'), ([ring((-.17+s*.03,y-.065,.1), .012,.005, axis='z', n=12) for s in (-1,1)], '#8a5c4c')], .0056, tris_max=2300),
            sculpt('tv', [(box((.16,.13,0), .15,.125,.085,.026), lambda P, n: mix('#c8784c', '#f4c088', ss(n[:,1]*.6+n[:,2]*.4, -.4, 1))), (box((.14,.135,.082), .1,.092,.01,.016), '#3f4a5c'), ([box((.27,.17-.05*k,.086), .012,.012,.008,.005) for k in range(2)], '#fff0d2'), ([box((s*.07+.16,.006,0), .02,.01,.05,.005) for s in (-1,1)], '#6a4c44')], .0062, tris_max=1500), sculpt('cham', [([box((.14+(i-3)*.024,.135+(j-3)*.022,.094), .0095,.0088,.003,.002) for i, j in px], '#f4f8fc')], .0032, tris_max=700, clay_amp=.0003)]
@P('anhnay')
def f():   # colour photo of today, big smiles
    out = [sculpt('anh', [(box((0,0,0), .19,.14,.007,.006), '#fffdf8')], .005, tris_max=300, clay_amp=.0003), sculpt('nen', [(box((0,.01,.006), .172,.114,.005,.003), lambda P, n: mix('#8cd48c', '#8ccdf4', ss(P[:,1], -.04, -.02))), (ell((-.12,.09,.009), .03,.012,.004), '#ffffff')], .0046, tris_max=500, clay_amp=.0003, ao=.1)]
    return out + face('c', -.105,-.002,.042, '#ffdcc8','#43333c','#f8a4b8','com', cheek='#f8a0a8') + face('d', .105,-.002,.042, '#dca078','#c06a38','#6aa4dc','doozie', cheek='#f09080') + face('g', 0,.014,.047, '#fffaf4','#4a4050','#4a4050','gau', cheek='#f8b0b0')
P.run()
