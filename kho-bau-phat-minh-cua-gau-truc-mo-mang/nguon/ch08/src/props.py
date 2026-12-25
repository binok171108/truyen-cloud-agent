import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch08/src/_raw/props')
GOLD = metal('#e0ac48', '#fff2bc', '#a8703e'); ALGAE = lambda a, b: grad('#3f9a5c', '#a4e078', a, b)
@P('chausen')
def f():   # potted lotus: a wide leaf cupped to hold one raindrop
    def leaf(P, n): a = np.arctan2(P[:,2], P[:,0]+.02); r = np.hypot(P[:,0]+.02, P[:,2]); return mix(mix('#5fb87a', '#b4e08c', ss(n[:,1], -.6, .8)*.8), '#d8f0a4', ss(np.cos(a*11), .93, .99)*ss(r, .02, .06)*.7)
    def st(o): k = K(V(o)); a = np.arctan2(k[:,2], k[:,0]); r = np.hypot(k[:,0], k[:,2]); up = ss(k[:,1], .5, .55); k[:,1] += up*ss(r, .1, .3)*.018*np.sin(a*5+1); setV(o, KB(k))
    pet = [(ell((.2+.045*math.cos(b), .46+.02*(k % 2), .1+.045*math.sin(b)), .028, .062, .02, (0, -math.degrees(b)+90, 0)), grad('#fff0ee', '#f07a9c', .42, .52)) for k, b in enumerate(np.linspace(0, 6.28, 7)[:-1])]
    return [sculpt('chau', [(lathe(curve([(0,0), (.15,0), (.19,.06), (.21,.17), (.225,.18), (.225,.21), (.19,.21), (.18,.17), (0,.165)], 3)), lambda P, n: mix('#3f7ea6', '#8cc4dc', ss(P[:,1], 0, .2)*.8+.2*ss(np.sin(np.arctan2(P[:,2],P[:,0])*10), .6, .95))), (cap((0,.15,0), (-.02,.56,0), .013), '#6fae5c'), (cap((.03,.15,.03), (.2,.42,.1), .01), '#6fae5c')] + pet, .0075, tris_max=2200),
            sculpt('la', [(lathe(curve([(0,.545), (.1,.55), (.24,.585), (.33,.63), (.325,.64), (.23,.6), (.1,.566), (0,.562)], 3), (-.02,0,0)), leaf)], .0068, tris_max=2000, strokes=st),
            sculpt('glassygiot', [(ell((-.02,.618,.0), .09,.066,.09), lambda P, n: mix('#4fb0ec', '#dff6ff', ss(n[:,1]*.7+n[:,0]*-.4, .1, .9)))], .004, tris_max=700, pivot=(-.02,.565,0)), sculpt('sang', [(ell((-.052,.668,.034), .02,.012,.014), '#ffffff')], .002, tris_max=120)]
@P('dia')
def f():   # iron grinding dish with wet sand
    return sculpt('dia', [(lathe(curve([(0,0), (.13,0), (.15,.03), (.175,.075), (.165,.08), (.13,.045), (.06,.03), (0,.028)], 4)), metal('#8a9cb4', '#dce8f4', '#5f708c')), (lathe([(0,.026), (.09,.036), (.1,.042), (0,.036)]), speck('#e8d4a8', '#c4a478', 60))], .0055, tris_max=1700)
@P('quemai')
def f():   # lens glued on a holding stick
    return [sculpt('que', [(cap((0,.045,0), (0,.24,0), .016, .02), wood('#d8a878', '#a87a58', 60, 1)), (ball((0,.255,0), .032), '#c8604c')], .0042, tris_max=900), sculpt('kinh', [(ell((0,.026,0), .05,.022,.05), lambda P, n: mix('#8cc8ec', '#ffffff', ss(n[:,1], -.2, .9)))], .0032, tris_max=600, pivot=(0,.026,0))]
@P('matkinh')
def f():   # tiny lens in its ring
    return [sculpt('vong', [(ring((0,0,0), .036, .0095, axis='z', n=28), GOLD)], .003, tris_max=800), sculpt('kinh', [(ell((0,0,0), .034,.034,.014), lambda P, n: mix('#7cc0ec', '#ffffff', ss(n[:,1]*.6-n[:,0]*.5, .0, .9)))], .0028, tris_max=500)]
@P('vitkinh')
def f():   # focusing screw with a sharp pin that holds the drop
    return sculpt('vit', [(cap((0,-.09,0), (0,.07,0), .0085), lambda P, n: mix('#a8703e', '#ffe9a8', ss(np.sin(P[:,1]*420), -.3, .6))), (box((0,.075,.0), .026,.012,.014,.004), GOLD), (cap((0,.08,.004), (0,.125,.004), .0055,.003), STEEL), (cyl((0,-.112,-.006), (0,-.112,.006), .024), GOLD), (cap((0,-.095,0), (0,-.1,0), .012), GOLD)], .0027, tris_max=1300)
@P('kinhhv')
def f():   # single-lens microscope: two brass plates with one hole, standing in a wooden block
    pl = [(-.085,.05), (.085,.05), (.098,.09), (.098,.33), (.075,.375), (.03,.395), (-.03,.395), (-.075,.375), (-.098,.33), (-.098,.09)]
    return [sculpt('gia', [(box((0,.03,0), .15,.03,.075,.014), wood('#c08e64', '#8e6656', 40)), ([box((0,.07,s*.03), .1,.02,.012,.006) for s in (-1,1)], wood('#d8a878', '#a87a58', 40))], .006, tris_max=700),
            sculpt('tam', [(extr(pl, .02), GOLD), (ring((0,.3,.01), .045,.007, axis='z', n=26), '#a8703e'), (cyl((0,.3,.008), (0,.3,.0125), .036), '#5f6a88'), ([ball((q*.078,y,.01), .009) for q in (-1,1) for y in (.11,.22,.325)], '#fff2bc'), (box((0,.135,.014), .024,.011,.01,.004), '#c08a40')], .0036, tris_max=2400)]
@P('lo')
def f():   # little glass flask with lake water
    return [sculpt('glassylo', [(lathe(curve([(0,0), (.06,0), (.075,.03), (.075,.1), (.04,.14), (.034,.175), (.042,.185), (0,.185)], 4)), grad('#5fb0e0', '#a8dcf4', 0, .18))], .0045, tris_max=1200), sculpt('nuoc', [(lathe(curve([(0,.008), (.055,.008), (.066,.03), (.066,.095), (0,.095)], 3)), lambda P, n: mix('#9cd8b8', '#4fae78', ss(nz3(P, 40, 3), .1, .5)*.8))], .0045, tris_max=700), sculpt('nut', [(cyl((0,.17,0), (0,.215,0), .034, .04), speck('#d8ac78', '#a87a58', 80))], .0045, tris_max=350, pivot=(0,.17,0))]
SP = lambda n, w, h, t: [((i/(n-1)-.5)*w, math.sin(i/(n-1)*math.pi*2*t)*h, math.cos(i/(n-1)*math.pi*2*t)*.012) for i in range(n)]
@P('guong')
def f():   # round window that shows what the lens sees
    c = (0,.42,0); out = [sculpt('khung', [(ring(c, .335,.026, axis='z', n=44), lambda P, n: mix('#3f7ea6', '#8cc8dc', ss(n[:,1]*.6+n[:,2]*.5, -.2, .9))), ([ball((math.cos(a)*.335,.42+math.sin(a)*.335,.022), .014) for a in np.linspace(0,6.28,17)[:-1]], '#ffd85a'), (lathe([(0,0), (.16,0), (.15,.025), (.04,.05), (.03,.1), (0,.1)]), wood('#c08e64','#8e6656',40))], .0075, tris_max=2600),
        sculpt('nen', [(cyl((0,.42,-.016), (0,.42,-.004), .325), lambda P, n: mix('#e6fbf0', '#8fd4cc', ss(np.hypot(P[:,0]+.06, P[:,1]-.48)+nz3(P,9)*.03, .05, .36)))], .007, tris_max=900)]
    def spir(nm, x, y, w, rot, tm=1100):
        R = rotm((0,0,rot)); pts = [tuple(np.array((x,y,.022))+R@np.array(p)) for p in SP(26, w, .024, 3.2)]; return sculpt(nm, [(tube(pts, .0105), lambda P, n: mix('#2f8f58', '#a8e47c', ss(n[:,1]+n[:,2]*.4, -.4, .9)))], .0042, tris_max=tm, pivot=(x,y,.02))
    eye = lambda x, y, z, r=.008: ([ball((x-.014,y,z), r), ball((x+.014,y,z), r)], '#3a2a3e')
    out += [spir('xoan', -.15,.56,.2, 28), spir('xoan2', .12,.25,.17, -20)]
    x, y = .13,.55; out.append(sculpt('tron', [(ball((x,y,.028), .056), lambda P, n: mix('#5fc48c', '#d4f4a0', ss(n[:,1]+n[:,2]*.3, -.5, .9))), ([ball((x+math.cos(a)*.03,y+math.sin(a)*.03,.072), .009) for a in np.linspace(.6,5.6,5)], '#3f9a5c'), eye(x, y+.004, .083)], .0042, tris_max=1100, pivot=(x,y,.028)))
    x, y = -.13,.33; legs = [cap((x+math.cos(a)*.07,y+math.sin(a)*.045,.03), (x+math.cos(a)*.1,y+math.sin(a)*.072,.03), .006) for a in np.linspace(0,6.28,15)[:-1]]
    out.append(sculpt('bau', [(ell((x,y,.03), .078,.052,.034), lambda P, n: mix('#a8bce8', '#ffffff', ss(n[:,1]+n[:,2]*.4, -.5, .9))), (legs, '#8fa4dc'), eye(x+.03, y+.012, .06, .008), (ball((x-.03,y-.004,.052), .016), '#f0b4d0')], .0042, tris_max=1500, pivot=(x,y,.03)))
    x, y = .02,.42; out.append(sculpt('chuong', [(lathe(curve([(0,-.03), (.03,-.015), (.045,.03), (.056,.04), (.03,.045), (0,.04)], 3), (x,y+.02,.03)), grad('#f0c86a', '#fff4c0', .39, .48)), (tube([(x,y-.01,.03), (x+.012,y-.04,.03), (x-.008,y-.07,.03), (x+.006,y-.1,.03)], .0055), '#d8a848'), ([cap((x+q*.018,y+.06,.03), (x+q*.03,y+.092,.03), .005) for q in (-1.4,-.5,.5,1.4)], '#f8e090'), eye(x, y+.022, .068, .007)], .004, tris_max=1300, pivot=(x,y,.03)))
    out.append(sculpt('cham', [([ball((-.02+dx,.62+dy,.02), .012) for dx, dy in ((0,0), (.05,.02), (.09,-.02))] + [ball((.21,.4,.02), .013), ball((.235,.44,.02), .01), ball((-.25,.44,.02), .012), ball((-.03,.2,.02), .012)], '#7cb4dc')], .004, tris_max=700))
    out.append(sculpt('glassymo', [(cyl((0,.42,.105), (0,.42,.117), .318), lambda P, n: mix('#dff2e4', '#8fc8b4', ss(nz3(P, 7, 2), -.2, .4)))], .007, tris_max=700))
    return out
@P('thu')
def f():   # letter with little drawings, quill and ink pot
    return sculpt('thu', [(box((0,.006,0), .15,.006,.11,.004,(0,8,0)), '#fff6dc'), ([box((-.055,.013,-.06+.026*k), .06-.012*(k%2),.0025,.004,.002,(0,8,0)) for k in range(5)], '#7a6a90'), (ring((.075,.013,-.02), .03,.005), '#3f9a5c'), (ell((.07,.013,.05), .03,.005,.016), '#7c94d0'), (lathe(curve([(0,0), (.04,0), (.045,.03), (.025,.05), (.03,.06), (0,.055)], 3), (.22,0,-.03)), '#3f6f9c'), (cap((.22,.05,-.03), (.27,.17,-.06), .006), '#f4f0e4'), (ell((.285,.2,-.068), .016,.075,.03,(0,0,-22)), grad('#ffffff', '#8cc4dc', .14, .27))], .0045, tris_max=2300)
@P('chaurua')
def f():   # wash basin with water, jug behind
    return [sculpt('chau', [(lathe(curve([(0,0), (.09,0), (.1,.02), (.16,.07), (.18,.1), (.17,.105), (.13,.06), (0,.04)], 4)), lambda P, n: mix('#f4fafc', '#5fa4c8', ss(.012-np.abs(P[:,1]-.082), 0, .004)))], .0058, tris_max=1500), sculpt('nuoc', [(cyl((0,.05,0), (0,.078,0), .142), grad('#6cc0e8', '#c4ecfa', .05, .08))], .0065, tris_max=500)]
@P('binhnuoc')
def f():
    return sculpt('binh', [(lathe(curve([(0,0), (.06,0), (.085,.06), (.07,.14), (.045,.18), (.06,.215), (.05,.215), (0,.18)], 4)), lambda P, n: mix('#f4fafc', '#5fa4c8', ss(.016-np.abs(P[:,1]-.08), 0, .004))), (tube([(-.065,.17,0), (-.12,.15,0), (-.115,.08,0), (-.08,.055,0)], .011), '#5fa4c8'), (ell((.06,.2,0), .025,.014,.02,(0,0,25)), '#f4fafc')], .0052, tris_max=1500)
@P('xaphong')
def f(): return sculpt('xp', [(box((0,.022,0), .06,.022,.038,.018), grad('#f29ec0', '#ffd4e4', 0, .044)), (ring((0,.043,0), .02,.004), '#fff4f8'), (box((0,.004,0), .075,.006,.052,.006), '#8fc4d0')], .004, tris_max=700)
@P('khan')
def f(): return sculpt('khan', [([box((0,.012+.02*k,0), .085,.0105,.06,.01) for k in range(3)], stripes('#fff8e8', '#ffd05a', 24, 0, .3))], .0048, tris_max=800)
@P('canhquat')
def f():   # windmill sails, turn about z
    pr = []; cl = []
    for k in range(4):
        R = rotm((0,0,90*k+20)); m = lambda x, y, hx, hy, hz=.03, z=0: box(tuple(R@np.array((x,y,z))), hx, hy, hz, .02, (0,0,90*k+20)); pr += [m(0,1.1,.05,1.1), m(.42,1.3,.03,.85)] + [m(.21,.5+.32*j,.22,.03) for j in range(6)]; cl.append(m(.21,1.3,.18,.78,.028,-.03))
    return sculpt('canh', [(pr, '#b8785a'), (cl, '#fffaf0'), (ball((0,0,.03), .13), '#ffd85a')], .034, tris_max=2600, pivot=(0,0,0), clay_amp=.004)
@P('vaicuon')
def f():   # cloth roll with a loose end and a wooden ruler
    return sculpt('vai', [(cap((-.22,.075,0), (.22,.075,0), .072), stripes('#4f94c0', '#8cc4e0', 14, 0, .35)), (box((0,.012,.12), .2,.011,.12,.008), stripes('#4f94c0', '#8cc4e0', 14, 0, .35)), ([cyl((s*.2,.075,0), (s*.31,.075,0), .024) for s in (-1,1)], '#d8a878'), (box((.02,.03,.17), .24,.008,.018,.004,(0,6,0)), stripes('#ffe08a', '#c08a50', 30, 0, .12))], .0068, tris_max=1900)
P.run()
