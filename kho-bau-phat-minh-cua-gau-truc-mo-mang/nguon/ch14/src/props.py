import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch14/src/_raw/props')
SOI = lambda P, n: mix('#4a3c44', '#7a6066', ss(n[:,2], .0, 1))
def bulbpf(R, y0, H): return curve([(R*.42,y0), (R*.46,y0+H*.12), (R*.8,y0+H*.36), (R,y0+H*.62), (R*.78,y0+H*.88), (0,y0+H)], 4)
def shoe(cx, y0, w, h, z=0, n=14): return [(cx-w, y0, z)]+[(cx+w*math.cos(math.pi*(1-t)), y0+h*.45+h*.55*math.sin(math.pi*t), z) for t in np.linspace(0,1,n)]+[(cx+w, y0, z)]
@P('dencay')
def f():   # reading lamp with a pull chain
    sh = lathe([(.2,1.0), (.115,1.27), (.105,1.27), (.19,1.0)]); fr = [cyl((s*.0,1.0,0), (s*.0,1.0,0.001), .001) for s in ()]
    return [sculpt('than', [(lathe(curve([(0,0), (.16,0), (.15,.03), (.04,.05), (0,.05)], 3)), '#4a86a0'), (cap((0,.04,0), (0,1.08,0), .018), BRASS), (ball((0,.55,0), .034), '#4a86a0'), ([cap((0,1.24,0), (s*.1,1.265,0), .008) for s in (-1,1)], BRASS)], .0085, tris_max=1100),
            sculpt('chup', [(sh, lambda P, n: np.where((np.abs(P[:,1]-1.02) < .012)[:,None], hexrgb('#f2b84c'), np.where((np.sin(np.arctan2(P[:,2],P[:,0])*12) > .4)[:,None], hexrgb('#ffe4b0'), hexrgb('#f8c884'))))], .008, tris_max=1300, ao=.1), sculpt('bong', [(ell((0,1.08,0), .052,.062,.052), '#fff4d4')], .009, tris_max=260), sculpt('day', [(cap((.13,.84,.11), (.13,1.03,.11), .005), BRASS), (ball((.13,.83,.11), .018), '#e8604c')], .004, tris_max=420, pivot=(.13,1.03,.11))]
@P('truyen')
def f():   # open story book for two hands
    a = (-52,0,0); return sculpt('truyen', [(box((0,.0,-.012), .15,.1,.008,.006,a), '#4a90b8'), ([box((s*.071,.006,.004), .068,.09,.009,.01,(-52,s*8,0)) for s in (-1,1)], '#fffaf0'), ([box((-.07,.022,.012), .045,.035,.004,.003,(-52,-8,0))], '#f2a04c'), ([box((.07,.03-.018*k,.02+.0*k-.018*0+.012*(k-1)), .045,.003,.004,.002,(-52,8,0)) for k in range(3)], '#a898a0')], .0052, tris_max=1300)
@P('denxach')
def f():   # little lantern with a handle
    return [sculpt('khung', [(lathe([(0,-.14), (.055,-.14), (.055,-.12), (0,-.12)]), '#4a86a0'), (lathe([(.06,-.02), (.03,.012), (0,.018)]), '#4a86a0'), ([cap((math.cos(t)*.05,-.13,math.sin(t)*.05), (math.cos(t)*.05,-.02,math.sin(t)*.05), .006) for t in np.linspace(.78,5.5,4)], '#4a86a0'), (ring((0,.03,0), .026,.005, axis='z', n=12), BRASS)], .0046, tris_max=1100), sculpt('lua', [(ell((0,-.07,0), .038,.045,.038), grad('#ffb84a','#fff6c8',-.11,-.03))], .006, tris_max=300)]
@P('bongthu')
def f():   # the big test bulb on its stand: glass, carbon thread, a crack that comes later
    de = sculpt('de', [(lathe(curve([(0,0), (.115,0), (.11,.03), (.05,.05), (.045,.085), (0,.09)], 3)), wood('#b8804c','#7a5440')), (cyl((0,.085,0), (0,.115,0), .038), BRASS), ([cap((s*.018,.11,0), (s*.03,.165,0), .0055) for s in (-1,1)], COPPER), ([cyl((s*.085,.03,.03), (s*.085,.058,.03), .013) for s in (-1,1)], BRASS), (lathe([(.0,.11), (.03,.11), (.014,.15), (0,.15)]), '#cfe8f0')], .0052, tris_max=1700)
    soi = sculpt('soi', [(tube(shoe(0,.165,.03,.15), .0068), SOI)], .0042, tris_max=800, clay_amp=0); kinh = sculpt('glass', [(lathe(bulbpf(.105,.1,.32)), '#dff2fa'), (cap((0,.415,0), (0,.44,0), .012,.004), '#dff2fa')], .008, tris_max=900, clay_amp=0)
    nut = sculpt('nut', [(tube([(.03,.37,.078), (.045,.335,.09), (.028,.31,.1), (.05,.28,.096), (.035,.25,.098)], .0035)+tube([(.028,.31,.1), (.0,.295,.106)], .003), '#ffffff')], .0036, tris_max=500, clay_amp=0); quang = sculpt('glassy_quang', [(ell((0,.285,0), .086,.115,.086), grad('#ffb04c','#ffe89a',.18,.36))], .01, tris_max=360, clay_amp=0); return [de, soi, nut, kinh, quang]
@P('giathu')
def f():   # two brass clips on a board, for trying one thread after another
    return sculpt('gia', [(box((0,.014,0), .15,.014,.06,.008), wood('#b8804c','#7a5440')), ([cyl((s*.105,.02,0), (s*.105,.15,0), .009) for s in (-1,1)], BRASS), ([box((s*.098,.155,0), .018,.012,.016,.005) for s in (-1,1)], COPPER), ([cyl((s*.13,.025,.03), (s*.13,.05,.03), .013) for s in (-1,1)], BRASS)], .0048, tris_max=1100)
@P('daycau')
def f(): return sculpt('day', [([ring((0,0,.006*k), .045+.004*(k%2),.0048, axis='z', n=22) for k in range(-1,2)], '#6cb4c8'), (tube([(-.09,.004,0), (-.06,.02,0), (-.044,.0,0)], .0046)+tube([(.044,0,0), (.065,-.012,0), (.09,.004,0)], .0046), '#6cb4c8'), (ell((0,-.062,.004), .015,.022,.015), lambda P, n: np.where((P[:,1] > -.062)[:,None], hexrgb('#e8604c'), hexrgb('#fffaf0')))], .0038, tris_max=1500)
@P('xodua')
def f():   # a tuft of coconut fibre tied in the middle, in front of a half shell
    r_ = random.Random(2); fan = [cap((0,.0,0), (sg*(.088+r_.uniform(-.008,.01)), t*.05, r_.uniform(-.006,.006)), .0062, .0036) for sg in (-1,1) for t in (-.8,-.4,0,.4,.8)]
    return sculpt('xo', [(fan, lambda P, n: mix('#a86c40','#eab878', ss(nz3(P,60)+n[:,1]*.4,-.5,.8))), (ring((0,0,0), .012,.006, axis='x', n=10), '#e8604c')], .0036, tris_max=1500)
@P('giay')
def f(): return sculpt('giay', [(extr([(-.095,-.012), (-.05,-.012), (-.02,.03), (.02,.03), (.05,-.012), (.095,-.012), (.095,.014), (.062,.014), (.03,.056), (-.03,.056), (-.062,.014), (-.095,.014)], .011), grad('#f2e2bc','#fffdf4',-.01,.05))], .004, tris_max=800)
@P('bom')
def f():   # air pump: a frame with glass tubes and a hand wheel, a hose towards the bulb
    kh = sculpt('khung', [(box((0,.018,0), .19,.018,.085,.01), wood('#a8744c','#6e4a3a')), ([box((s*.15,.26,-.02), .014,.235,.016,.006) for s in (-1,1)]+[box((0,.5,-.02), .17,.014,.018,.006)], wood('#a8744c','#6e4a3a')), (cyl((-.05,.035,-.01), (-.05,.13,-.01), .042), BRASS), (cyl((-.05,.13,-.01), (-.05,.15,-.01), .05), COPPER), (tube([(-.05,.47,-.015), (-.12,.53,-.015), (-.2,.5,-.0), (-.24,.36,.0), (-.27,.2,.0)], .0095), '#e0705c'), (cyl((.09,.17,-.02), (.09,.17,.05), .014), IRON)], .0062, tris_max=2400)
    bx = sculpt('banhxe', [(ring((.09,.17,.055), .095,.012, axis='z', n=28), '#4a86a0'), ([cap((.09,.17,.055), (.09+.092*math.cos(t),.17+.092*math.sin(t),.055), .0075) for t in np.linspace(.3,6.58,5)[:4]], '#4a86a0'), (cyl((.09,.17,.045), (.09,.17,.07), .02), BRASS), (cap((.09,.252,.06), (.09,.252,.115), .012), '#e8a04c')], .0052, tris_max=1500, pivot=(.09,.17,.055))
    return [kh, bx, sculpt('cot', [(cyl((-.05,.15,-.01), (-.05,.4,-.01), .017), grad('#5ab0c8','#a8e0ec',.15,.4))], .006, tris_max=220, pivot=(-.05,.15,-.01)), sculpt('glass', [(cyl((-.05,.15,-.01), (-.05,.47,-.01), .03), '#dff2fa')], .0072, tris_max=360, clay_amp=0)]
@P('congtac')
def f():   # knife switch
    return [sculpt('de', [(box((0,.012,0), .06,.012,.09,.006), wood('#b8804c','#7a5440')), ([box((0,.036,z), .014,.018,.009,.003) for z in (-.055,.05)], COPPER)], .0044, tris_max=700), sculpt('can', [(box((0,.044,-.0), .006,.007,.06,.003), COPPER), (cap((0,.044,.06), (0,.044,.1), .012), '#e8604c')], .0036, tris_max=600, pivot=(0,.04,-.055))]
@P('dongho')
def f():   # mantel clock whose hands run through the night
    return [sculpt('than', [(extr([(-.12,0), (.12,0), (.12,.14)]+[(.12*math.cos(t), .14+.12*math.sin(t)) for t in np.linspace(.2,2.94,10)]+[(-.12,.14)], .09, (0,.0,0)), wood('#c07c50','#7a4c40')), (box((0,.01,0), .145,.012,.06,.006), '#7a4c40'), (cyl((0,.145,.04), (0,.145,.05), .092), BRASS), (cyl((0,.145,.048), (0,.145,.056), .08), '#fffaf0'), ([ell((.064*math.sin(k*math.pi/6),.145+.064*math.cos(k*math.pi/6),.057), .0062,.0062,.004) for k in range(12)], '#4c465c')], .0052, tris_max=1900), sculpt('kimphut', [(cap((0,.145,.063), (0,.203,.063), .0045), '#4c465c')], .003, tris_max=240, pivot=(0,.145,.063)), sculpt('kimgio', [(cap((0,.145,.069), (.032,.163,.069), .006), '#e8604c'), (ball((0,.145,.069), .009), '#e8604c')], .0032, tris_max=300, pivot=(0,.145,.069))]
@P('cotden')
def f():   # wooden street post with a big clear bulb
    return [sculpt('cot', [(cap((0,.0,0), (0,1.56,0), .036,.028), wood('#a8785a','#6e5058', axis=1)), (lathe(curve([(0,0), (.1,0), (.07,.06), (0,.07)], 3)), '#4a84a0'), (tube([(0,1.46,0), (.1,1.6,.0), (.2,1.62,0), (.24,1.56,0)], .014), '#4a84a0'), (lathe([(.105,1.475), (.05,1.53), (.03,1.56), (0,1.56)], (.24,0,0)), '#4a84a0')], .0105, tris_max=1300), sculpt('soi', [(tube(shoe(.24,1.44,-.026,-.095), .0085), '#fff0b0')], .0062, tris_max=420, clay_amp=0), sculpt('quang', [(ell((.24,1.372,0), .076,.09,.076), grad('#ffd05c','#fff2b0',1.28,1.42))], .01, tris_max=360, clay_amp=0), sculpt('glass', [(lathe([(.034,1.5), (.05,1.46), (.09,1.39), (.082,1.31), (.045,1.265), (0,1.255)], (.24,0,0)), '#dff2fa')], .01, tris_max=460, clay_amp=0)]
@P('tre')
def f():   # bamboo: a cane, leaves and a thin curved strip
    G = lambda P, n: mix('#a8c860', '#5c9a48', ss(np.sin(P[:,1]*46), .75, .96)); lv = [ell((x,y,.012), .05,.013,.005,(0,0,a)) for x, y, a in ((.055,.12,28), (-.055,.05,152), (.06,-.02,18), (-.05,.15,140), (.05,.19,48))]
    return sculpt('tre', [([cap((0,-.16,0), (0,.2,0), .019), cap((.036,-.16,-.012), (.05,.1,-.012), .014)], G), (lv, lit('#4f9a48','#a4d468',-.2,.9)), (tube(shoe(-.07,-.1,.022,.12,.02), .005), '#f0dc9c')], .0048, tris_max=1900)
P.run()
