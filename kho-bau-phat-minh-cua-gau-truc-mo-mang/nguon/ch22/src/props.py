import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch22/src/_raw/props')
BRASS = lambda P_, n: mix('#d89a3c', '#ffe08a', ss(n[:,1]*.6+n[:,2]*.5-n[:,0]*.3, -.5, .9))
def lt(c, k=.3): return '#%02x%02x%02x' % tuple(int(v*255) for v in mix(c, '#ffffff', np.array([k]))[0])
def dk(c, k=.3): return '#%02x%02x%02x' % tuple(int(v*255) for v in mix(c, '#4a3a5c', np.array([k]))[0])
def coat(col, long_=True):   # cloth body on a tailor's stand; returns masses for one sculpt
    y0 = .3 if long_ else .5
    body = [lathe(curve([(.0,y0), (.2 if long_ else .15,y0), (.175 if long_ else .152,y0+.12), (.13,.66), (.135,.82), (.12,.92), (.055,.985), (0,.99)], 3), kz=.72), cap((-.12,.89,0), (-.185,.6,.02), .048,.04), cap((.12,.89,0), (.185,.6,.02), .048,.04)]
    return [(body, lambda P_, n: mix(dk(col,.22), lt(col,.12), ss(n[:,2]*.7+n[:,1]*.4+np.sin(P_[:,0]*34)*.12*(P_[:,1] < .62), -.6, .7))), ([cap((s*.185,.6,.02), (s*.186,.585,.021), .044) for s in (-1,1)], lt(col,.55))]
STAND = [([cap((0,.05,0), (0,.62,0), .018), ball((0,1.055,0), .032), cap((0,.97,0), (0,1.05,0), .02)], wood('#c08c5c','#8e6248',60,1)), (lathe([(0,0), (.13,0), (.12,.022), (.03,.045), (0,.045)]), wood('#c08c5c','#8e6248',60,1))]
@P('aokhoac')
def f():   # long coat, ten tabs with two buttons each = twenty buttons; the four lowest tabs are still open
    c = '#5f9ad0'; Y = [.90-.058*k for k in range(10)]; zf = lambda y: np.interp(y, [.3,.42,.66,.82,.92], [.146,.128,.096,.1,.088])
    a = sculpt('ao', coat(c)+STAND+[([ell((s*.05,.955,.055), .045,.018,.03,(20,0,s*-24)) for s in (-1,1)], '#fff2dc'), ([box((s*.105,.5,zf(.5)*.74), .035,.022,.012,.006,(0,s*32,0)) for s in (-1,1)], lt(c,.3)), (cap((0,.34,.139), (0,.9,.094), .006), dk(c,.4))], .0085, tris_max=3000)
    def tab(y): z = float(zf(y))+.008; return [(box((0,y,z), .05,.016,.007,.006), '#fff2dc'), ([ell((s*.031,y,z+.009), .0135,.0135,.007) for s in (-1,1)], '#e8604c')]
    fixed = [q for y in Y[:6] for q in tab(y)]
    return [a, sculpt('nep', fixed, .0042, tris_max=2000, clay_amp=0)]+[sculpt(f'n{k}', tab(y), .0042, tris_max=420, clay_amp=0, pivot=(-.05,y,float(zf(y))+.008)) for k, y in enumerate(Y[6:])]
@P('aokhoa')
def f():   # short jacket with a zipper: the open wedge shrinks while the slider climbs
    c = '#f29a5c'; a = sculpt('ao', coat(c, False)+STAND+[(box((0,.71,.094), .0125,.2,.006,.004), '#8a9cb4'), ([box((s*.0055,.52+.0125*k+.006*(s>0),.1005), .0052,.0036,.003,.001) for s in (-1,1) for k in range(31)], BRASS), (ring((0,.948,0), .066,.02), '#5fb0b4'), (lathe([(.155,.5), (.16,.52), (.155,.545), (.13,.545), (.13,.5)], kz=.72), '#5fb0b4'), ([ell((s*.095,.73,.082), .03,.03,.008,(0,s*36,0)) for s in (-1,1)], '#ffd97a')], .0074, tris_max=3200)
    w = sculpt('ho', [(extr([(-.006,-.37), (.006,-.37), (.05,0), (-.05,0)], .012, (0,.925,.1), (0,0,0)), '#fff6e4')], .0048, tris_max=300, clay_amp=0, pivot=(0,.925,.1))
    t = sculpt('ct', [(box((0,.55,.111), .017,.021,.008,.006), '#e8604c'), (cap((0,.545,.121), (0,.505,.124), .007), BRASS), (ring((0,.5,.124), .01,.0035,axis='z',n=12), BRASS)], .0036, tris_max=700, clay_amp=0, pivot=(0,.55,.111))
    return [a, w, t]
def boot(c, sole, cuff):   # high boot seen from the side, toe to the right, opening down the near side
    return [([lathe(curve([(0,.08), (.082,.1), (.086,.2), (.094,.34), (.1,.47), (.09,.475), (.08,.45), (0,.44)], 3), (-.05,0,0), kz=.92), ell((.06,.085,0), .15,.075,.078), ell((-.05,.085,0), .092,.075,.08)], lambda P_, n: mix(dk(c,.25), lt(c,.22), ss(n[:,2]*.5+n[:,1]*.6, -.5, .9))), ([box((.045,.018,0), .165,.018,.078,.012), box((-.085,.03,0), .05,.03,.07,.008)], sole), (ring((-.05,.47,0), .094,.014), cuff)]
HK = [.155+.045*k for k in range(7)]
@P('ung1893')
def f():   # Judson's boot: a row of hooks and eyes; every hook is its own node
    a = sculpt('ung', boot('#a8684c', '#5c4650', '#e8c088')+[(box((-.045,.295,.083), .016,.17,.006,.005,(-3,0,0)), '#fff0d4'), ([ring((-.012,y,.088+.012*(y-.15)), .0095,.0036,axis='z',n=10) for y in HK], BRASS)], .0066, tris_max=3200)
    return [a]+[sculpt(f'm{k}', [([cap((-.078,y,.092+.012*(y-.15)), (-.016,y,.096+.012*(y-.15)), .0058), cap((-.016,y,.096+.012*(y-.15)), (-.012,y+.009,.096+.012*(y-.15)), .005), ball((-.078,y,.092+.012*(y-.15)), .0105)], BRASS)], .0034, tris_max=420, clay_amp=0, pivot=(-.078,y,.092+.012*(y-.15))) for k, y in enumerate(HK)]
@P('ungcaosu')
def f():   # rubber boot with a zipper, 1923
    zs = lambda y: .083+.03*(y-.12)
    a = sculpt('ung', boot('#4f94b8', '#f4e8d0', '#ffd166')+[(box((-.045,.285,.082), .014,.175,.006,.004,(-3,0,0)), '#5a6a88'), ([box((-.045+s*.006,.125+.0115*k+.0055*(s>0),zs(.125+.0115*k)+.006), .0056,.0034,.004,.001) for s in (-1,1) for k in range(29)], BRASS)], .0062, tris_max=3400)
    w = sculpt('ho', [(extr([(-.006,-.31), (.006,-.31), (.044,0), (-.044,0)], .012, (-.045,.458,.098), (-3,0,0)), '#fff4dc')], .0046, tris_max=300, clay_amp=0, pivot=(-.045,.458,.098))
    t = sculpt('ct', [(box((-.045,.145,.1), .017,.02,.008,.006), '#e8604c'), (cap((-.045,.14,.11), (-.045,.1,.113), .0065), BRASS), (ring((-.045,.095,.113), .0095,.0034,axis='z',n=12), BRASS)], .0034, tris_max=700, clay_amp=0, pivot=(-.045,.145,.1))
    return [a, w, t]
def tooth(L=.085, up=1, s=1.0):   # spoon-like tooth: a clamp foot, a stem, a round head with a bump and a small hollow
    q = up; return [([box((0,-q*L*.42,0), .021*s,.02*s,.015*s,.006), box((0,0,0), .0155*s,L*.5,.011*s,.005), ell((0,q*L*.42,0), .0225*s,.019*s,.0135*s)], BRASS), (ell((0,q*L*.42,.013*s), .0085*s,.0075*s,.006*s), '#a8702c'), (ell((0,q*L*.54,0), .011*s,.012*s,.008*s), '#fff0b0')]
TX = [-.3+.075*k for k in range(9)]
@P('bangrang')
def f():   # sample board: two strips of cloth with big teeth, three places empty (marked)
    miss = (2, 5, 7); T = []
    for k, x in enumerate(TX):
        up = -1 if k % 2 == 0 else 1; y = .2+(.03 if up < 0 else -.03)
        if k in miss: T.append((box((x,y-up*.036,.03), .02,.02,.006,.004), '#fff6e4')); continue
        for m, c in tooth(.095, up):
            T.append((shift(m, (x,y,.036)), c))
    return sculpt('b', [(box((0,.2,0), .38,.17,.014,.012), wood('#e6bc80','#b4804f',40,0)), (box((0,.302,.017), .355,.042,.01,.006), '#6aa8d8'), (box((0,.098,.017), .355,.042,.01,.006), '#6aa8d8'), ([box((0,y,.0275), .35,.003,.002,.001) for y in (.33,.07)], '#fff2dc'), ([box((s*.25,.015,-.02), .03,.015,.09,.008) for s in (-1,1)], '#4a94ac')]+T, .0054, tris_max=5200, clay_amp=0)
def shift(m, d):   # move ready masses: rebuild them by wrapping sdf and mesh
    out = []
    for p in flat(m if isinstance(m, list) else [m]):
        def sdf(Q, p=p): return p['sdf'](Q-np.array(d))
        def mesh(bm, p=p):
            n0 = len(bm.verts); p['mesh'](bm); bm.verts.ensure_lookup_table(); v = Vector(B(d))
            for q in bm.verts[n0:]: q.co += v
        out.append(dict(sdf=sdf, mesh=mesh))
    return out
for k, up in ((1,-1), (2,1), (3,1)): P(f'rang{k}')(lambda up=up: sculpt('r', tooth(.095, up), .0034, tris_max=900, clay_amp=0))
N = 8; PH = .062
@P('khoalon')
def f():   # giant demonstration zipper: eight pairs of rows + a see-through slider with a Y channel
    base = sculpt('bang', [(box((0,.36,-.012), .34,.33,.014,.014), '#fff4dc'), ([box((0,.36+s*.33,-.008), .36,.02,.024,.01) for s in (-1,1)]+[box((s*.345,.36,-.008), .02,.34,.024,.01) for s in (-1,1)], wood('#c08c5c','#8e6248',50,1)), ([cap((s*.2,.05,-.03), (s*.24,.0,.09), .018) for s in (-1,1)]+[cap((0,.3,-.03), (0,.0,-.2), .018)], '#4a94ac')], .0088, tris_max=1900)
    out = [base]
    for i in range(N):
        y = .1+PH*(i+.5)
        for s, nm in ((-1,'l'), (1,'r')):
            yy = y+(PH/2 if s > 0 else 0)*.98; c = '#5aa0d0'
            out.append(sculpt(f'{nm}{i}', [(box((s*.115,y,.014), .075,PH/2+.001,.008,.002), c), (box((s*.165,y,.0225), .004,PH*.3,.002,.001), '#fff2dc'), ([box((s*.05,yy-.0,.026), .026,.0125,.014,.004), box((s*.022,yy,.026), .022,.0095,.011,.003), ell((s*.002,yy,.026), .0135,.0145,.013)], BRASS), (ell((s*.002,yy,.038), .0055,.006,.004), '#a8702c')], .0046, tris_max=520, clay_amp=0, pivot=(s*.115,y,.014)))
    out.append(sculpt('glass', [(extr([(-.06,-.05), (.06,-.05), (.066,.02), (.085,.06), (.03,.066), (0,.03), (-.03,.066), (-.085,.06), (-.066,.02)], .012, (0,.12,.052)), '#ffb8a4')], .0056, tris_max=700, clay_amp=0, pivot=(0,.12,.05)))
    out.append(sculpt('khung', [([cap((-.062,.07,.05), (-.066,.14,.05), .008), cap((-.066,.14,.05), (-.088,.182,.05), .008), cap((.062,.07,.05), (.066,.14,.05), .008), cap((.066,.14,.05), (.088,.182,.05), .008), cap((-.03,.186,.05), (0,.15,.05), .008), cap((.03,.186,.05), (0,.15,.05), .008)], '#e8604c'), (box((0,.1,.066), .014,.022,.01,.006), '#e8604c'), (cap((0,.095,.078), (0,.0,.086), .012), '#e8604c'), (ring((0,-.012,.086), .02,.007,axis='z',n=14), '#e8604c')], .0054, tris_max=1500, clay_amp=0, pivot=(0,.12,.05)))
    return out
P.run()
