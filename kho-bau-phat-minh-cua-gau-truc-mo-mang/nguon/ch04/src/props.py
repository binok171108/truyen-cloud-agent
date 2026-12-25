import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch04/src/_raw/props')
CHIP = lambda P, n: mix(mix('#f0b040', '#ffe08c', ss(n[:,1]*.6+nz3(P,40)*.5, -.4, .7)), '#c87c2c', ss(nz3(P,55,3), .55, .8)*.55)
WICK = lambda P, n: mix('#d8a45c', '#9c6a40', ss(np.sin(P[:,1]*190)*np.sin(np.arctan2(P[:,2],P[:,0])*18), -.1, .6))
SPUD = speck('#e8c07c', '#b98650', 42)
def heap(R, y, n, s, seed=1, h=.45):   # crisps leaning towards the reader, each with a browner rim
    r = random.Random(seed); out = []
    for k in range(n):
        a = k*2.4; q = R*math.sqrt((k+.3)/n); c = (math.cos(a)*q, y+(1-(q/R)**2)*R*h+r.uniform(-.003,.005), math.sin(a)*q); rot = (r.uniform(8,66), r.uniform(-60,60), r.uniform(-40,40)); t = r.uniform(0,.5)
        def col(P, n_, c=np.array(c), Rm=rotm(rot), t=t): d = np.hypot(((P-c)@Rm)[:,0], ((P-c)@Rm)[:,2])/s; return mix(mix('#ffe9a0','#ffd873',t), '#c9741f', ss(d+nz3(P,60)*.1, .56, .92))
        out.append((ell(c, s, s*.15, s*.9, rot), col))
    return out
@P('rokhoai')
def f():   # basket of freshly dug potatoes
    return sculpt('ro', [(lathe([(.09,0),(.13,.11),(.14,.115),(.14,.13),(.12,.13),(.09,.09),(0,.09)]), WICK), (ring((0,.13,0), .132, .011), '#b07c48'), ([ell((math.cos(k*2.4)*.075*(k>0), .15+.03*(k==0), math.sin(k*2.4)*.06*(k>0)), .048,.036,.038,(0,k*47,k*25)) for k in range(6)], SPUD)], .0055, tris_max=2300)
@P('latmong')
def f(): return sculpt('lat', [(ell((0,.055,0), .055,.05,.0075), lambda P, n: mix('#ffe9a0', '#f2b84c', ss(np.hypot(P[:,0], P[:,1]-.055), .025, .056))), (ell((.02,.07,.004), .012,.01,.006), '#e8a03c')], .0036, tris_max=700)
@P('diachip')
def f():   # little plate of thin crisps on the garden counter
    return sculpt('dia', [(lathe(curve([(0,0),(.09,0),(.15,.022),(.15,.03),(.09,.013),(0,.012)],3)), lambda P, n: mix('#ffffff', '#5f9fc4', ss(np.hypot(P[:,0],P[:,2]), .128,.136))), *heap(.09,.034,13,.041,2,.5)], .0036, tris_max=2600)
@P('diaday')
def f():   # the plate sent back: thick, pale potato rounds
    r = random.Random(4); ch = [cyl((x, y, z), (x+.012*math.cos(k), y+.038, z+.012*math.sin(k)), .046) for k, (x, y, z) in enumerate(((-.06,.014,.03), (.05,.014,.045), (0,.014,-.055), (-.02,.05,.01), (.055,.052,-.02)))]
    return sculpt('dia', [(lathe(curve([(0,0),(.1,0),(.165,.024),(.165,.032),(.1,.014),(0,.013)],3)), lambda P, n: mix('#ffffff', '#4a88b0', ss(np.hypot(P[:,0],P[:,2]), .143,.15))), (ch, lambda P, n: mix('#e8b458', '#fdeec0', ss(n[:,1], .2,.9)))], .005, tris_max=2300)
@P('thot')
def f():   # cutting board, half a potato and five slices whose thickness the child changes
    out = [sculpt('van', [(box((0,.013,0), .33,.013,.13,.012), wood('#d8a870','#a87850')), (box((.36,.013,0), .035,.012,.035,.012), wood('#d8a870','#a87850'))], .006, tris_max=700),
           sculpt('cu', [(ell((-.225,.095,0), .095,.07,.07), SPUD), (cyl((-.165,.095,0),(-.158,.095,0), .062), '#fdf0c4')], .005, tris_max=900)]
    for k in range(5):
        x = -.085+k*.088; out.append(sculpt(f'lat{k}', [(ell((x,.095,0), .027,.068,.066), '#dcae68'), (cyl((x-.0275,.095,0),(x+.0275,.095,0), .061), grad('#f8e0a0','#fff6d4', .03,.15))], .0045, tris_max=420, pivot=(x,.028,0), clay_amp=.0006))
    return out
@P('dao')
def f(): return sculpt('dao', [(extr([(0,-.022),(.2,-.024),(.225,.0),(.2,.026),(0,.026)], .013, (0,.0,0)), STEEL), (cap((-.015,.004,0),(-.1,.004,0), .017), DARKWOOD), ([ball((-.03-.03*k,.004,.0165), .005) for k in range(3)], '#f0c65a')], .0042, tris_max=1000)
@P('chao')
def f():   # deep iron kettle of oil with raw and golden slices
    def sl(y, col, sd): 
        r = random.Random(sd); return [(ell((math.cos(k*2.4)*.125*math.sqrt((k+.4)/9), y, math.sin(k*2.4)*.125*math.sqrt((k+.4)/9)), .036,.009,.032,(r.uniform(-14,14),k*40,r.uniform(-14,14))), col) for k in range(9)]
    return [sculpt('noi', [(lathe(curve([(0,0),(.12,0),(.175,.05),(.185,.13),(.195,.135),(.195,.15),(.17,.15),(.165,.1),(0,.1)],3)), metal('#5c7194','#a4bcd8','#42526e')), ([ring((s*.2,.115,0), .036,.011,'z') for s in (-1,1)], '#42526e')], .0065, tris_max=1700),
            sculpt('dau', [(cyl((0,.098,0),(0,.113,0), .17), lambda P, n: mix('#f4b63c','#ffe28a', ss(nz3(P,22), -.3,.7)))], .006, tris_max=500),
            sculpt('song', sl(.118, '#fdf0c8', 1), .005, tris_max=1100), sculpt('chin', sl(.119, CHIP, 2), .005, tris_max=1100)]
@P('vot')
def f():   # long-handled skimmer with a load of crisps
    return [sculpt('can', [(lathe(curve([(0,0),(.07,.006),(.105,.03),(.105,.038),(.07,.016),(0,.01)],3)), STEEL), (cap((.09,.035,0),(.34,.09,0), .011), STEEL), (cap((.31,.084,0),(.42,.11,0), .018), DARKWOOD)], .005, tris_max=1200), sculpt('khoai', [*heap(.07,.034,9,.038,5,.55)], .0036, tris_max=1500)]
@P('lomuoi')
def f(): return sculpt('lo', [(lathe(curve([(0,0),(.05,0),(.055,.02),(.044,.09),(.05,.115),(0,.115)],3)), lambda P, n: mix('#f4fafe','#8cc4e0', ss(np.sin(P[:,1]*170), .3,.9)*.7)), (lathe(curve([(.05,.113),(.052,.13),(.03,.158),(0,.164)],3)), STEEL), ([ball((math.cos(a)*.02,.158,math.sin(a)*.02), .005) for a in np.linspace(0,6.28,6,endpoint=False)], '#4a5a78')], .004, tris_max=1300, pivot=(0,.08,0))
@P('giokhoai')
def f():   # basket lined with a checked cloth, heaped with crisps
    return sculpt('gio', [(lathe([(.11,0),(.155,.085),(.165,.09),(.165,.1),(.14,.1),(.11,.07),(0,.07)]), WICK), ([ell((math.cos(a)*.15,.098,math.sin(a)*.15), .034,.012,.03,(0,-math.degrees(a),-16)) for a in np.linspace(0,6.28,13,endpoint=False)], check('#ffffff','#e0574c',95,0,2)), *heap(.125,.11,24,.047,7,.55)], .004, tris_max=3400)
@P('saukhoai')
def f():   # raw-potato bowl
    return sculpt('to', [(lathe(curve([(0,0),(.07,0),(.13,.07),(.135,.08),(.12,.08),(.06,.02),(0,.02)],3)), lambda P, n: mix('#5f9fc4','#ffffff', ss(P[:,1], .05,.062))), ([ell((math.cos(k*2.4)*.06*(k>0),.075+.03*(k==0),math.sin(k*2.4)*.05*(k>0)), .042,.032,.034,(0,k*47,k*25)) for k in range(5)], '#f6dc98')], .005, tris_max=1700)
@P('sachbep')
def f():   # old English cookery book open on a stand
    a = (-20,0,0)
    return sculpt('sach', [(box((0,.15,-.012), .2,.135,.012,.01,a), '#8a3f54'), ([box((s*.098,.152,.012), .09,.122,.013,.012,(-20,s*8,0)) for s in (-1,1)], grad('#f6e4b8','#fffaea', .04,.26)), ([box((.098,.212-.026*k,.024+.0*k-.0095*(1-k)*-1-.0), .064-.012*(k%3==2),.0032,.004,.002,(-20,8,0)) for k in range(5)], '#a08a78'),
        (ell((-.098,.175,.034), .046,.034,.008,(-20,-8,0)), '#e8b458'), ([ell((-.13+k*.032,.105,.056), .017,.015,.006,(-20,-8,0)) for k in range(3)], '#f6cc6c'), (box((0,.018,.05), .16,.012,.05,.01), DARKWOOD), ([cap((s*.12,.02,.0),(s*.12,.1,-.075), .011) for s in (-1,1)] + [cap((0,.24,-.06),(0,.008,-.14), .011)], DARKWOOD)], .0052, tris_max=2600)
@P('tuisap')
def f():   # waxed-paper bag of crisps (1926)
    return sculpt('tui', [(ell((0,.115,0), .098,.118,.052), lambda P, n: mix('#fffaf0','#f6d890', ss(np.abs(P[:,0]), .0,.1)*.4)), (box((0,.215,0), .088,.022,.012,.008), stripes('#fffaf0','#e0794f',46,0)), (box((0,.226,.0), .092,.006,.015,.004), '#5f9fc4'), (extr(circle(.05,24), .02, (0,.115,.048)), '#4f9fc0'), ([ell((-.014,.12,.062), .026,.02,.006,(0,0,20)), ell((.016,.106,.064), .024,.018,.006,(0,0,-24))], '#ffd868')], .005, tris_max=1700)
@P('khoailuoc')
def f():   # steamed potatoes, carrots, broccoli and an egg
    br = [ball((.075+.028*math.cos(a),.062+.012*(k%2),-.02+.028*math.sin(a)), .022) for k, a in enumerate(np.linspace(0,6.28,7,endpoint=False))] + [ball((.075,.082,-.02), .024)]
    return sculpt('dia', [(lathe(curve([(0,0),(.11,0),(.18,.024),(.18,.032),(.11,.014),(0,.013)],3)), lambda P, n: mix('#ffffff','#82c086', ss(np.hypot(P[:,0],P[:,2]), .155,.163))), ([ell((-.075,.045,-.03), .045,.034,.036), ell((-.02,.045,-.065), .042,.034,.036), ell((-.055,.075,-.05), .038,.03,.032)], '#ffe8a4'), (br, lambda P, n: mix('#2f8a4c','#8cd860', ss(nz3(P,70)+n[:,1]*.5, -.3,.8))), (cap((.075,.02,-.02),(.075,.05,-.02), .014), '#a8d870'), ([cap((-.075+.034*k,.026,.062),(-.055+.034*k,.026,.11-.008*k), .013,.008) for k in range(3)], '#f58a3c'), (ell((.075,.03,.07), .032,.018,.038), '#ffffff'), (ball((.075,.042,.074), .015), '#ffc038')], .0052, tris_max=2600)
P.run()
