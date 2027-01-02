"""Habitats and the news van for dongvatla.   from wild import *   (brings worldlib + deco + kitchen along; W_init(W) after World(...)).
Every function: (W, x, z, …) in zone-local metres, stands on the ground there, clears grass and blocks walkers when it is big."""
from kitchen import *
PI2 = 2 * math.pi
def _g(W, x, z): return W.h(W.x0 + x, z)
def leaf(V_, F_, o, d, L, w, lift=.3, drop=.5, n=5, up=0.0):   # one bent leaf blade added to a vertex list: o start, d = heading (radians)
    dx, dz = math.cos(d), math.sin(d); b = len(V_)
    for i in range(n + 1): t = i / n; q = L * t; y = o[1] + lift * L * math.sin(t * 2.2) - drop * L * t * t + up * t; k = w * math.sin(math.pi * min(1, .12 + t * .88)) ** .7; V_ += [(o[0] + dx*q - dz*k, y - .03*L, o[2] + dz*q + dx*k), (o[0] + dx*q, y + .03*L, o[2] + dz*q), (o[0] + dx*q + dz*k, y - .03*L, o[2] + dz*q - dx*k)]
    for i in range(n): c = b + i*3; F_ += [(c, c+1, c+4, c+3), (c+1, c+2, c+5, c+4)]
def blades(W, x, z, n, h, spread, c0, c1, w=.02, lean=.25, y=None):   # a clump of upright blades (grass, reed, seagrass)
    r = W.rs; y = _g(W, x, z) if y is None else y; V_, F_ = [], []
    for k in range(n):
        a = r.uniform(0, PI2); q = spread * math.sqrt(r.random()); bx, bz = x + math.cos(a)*q, z + math.sin(a)*q*.6; H = h * r.uniform(.65, 1.1); l = r.uniform(-lean, lean) * H; b = len(V_)
        V_ += [(bx-w, y-.04, bz), (bx+w, y-.04, bz), (bx+l*.4+w*.8, y+H*.55, bz), (bx+l*.4-w*.8, y+H*.55, bz), (bx+l, y+H, bz)]; F_ += [(b, b+1, b+2, b+3), (b+3, b+2, b+4)]
    W._two(V_, F_, lambda P, m: mix(c0, c1, ss(P[:, 1] - y, 0, h)))
# ═════════ Xe Tin Nóng: the round red and cream news van with a giant megaphone. mode: xe (wheels) · be (floats, y = water level) · lan (submarine) · truot (skis)
def xetin(W, x, z, mode='xe', flip=1, y=None, s=1.0, block=True):
    y = _g(W, x, z) if y is None else y; X = lambda q: x + q*flip*s; Y = lambda q: y + (q + (.10 if mode == 'lan' else 0))*s; Z = lambda q: z + q*s; RED_, CR_, BL_, YE_ = '#e8503c', '#fff4de', '#3c80a6', '#ffc83c'
    W.add([box((X(-.22), Y(1.02), Z(0)), .90*s, .26*s, .405*s, .17*s)], CR_, 'trim', res=.46); red = lambda P, n: mix('#b8323a', RED_, ss(n[:, 1] + n[:, 2]*.5, -.7, .4)); W.add([box((X(-.22), Y(.56), Z(0)), .93*s, .235*s, .425*s, .11*s)], red, 'trim', res=.46); W.add([box((X(.92), Y(.56), Z(0)), .30*s, .24*s, .37*s, .13*s)], red, 'trim', res=.38)
    W.box((X(-.05), Y(.775), Z(0)), (2.02*s, .045*s, .87*s), YE_, 'trim'); [W.add(ball((X(1.20), Y(.58), Z(q)), .085*s), '#fff0b0', 'trim', res=.42) for q in (-.2, .2)]; [W.add(ring((X(1.17), Y(.58), Z(q)), .088*s, .018*s, 'x', 12), YE_, 'trim', res=.32) for q in (-.2, .2)]
    for zz, sg in ((.425, 1), (-.425, -1)):
        W.add([box((X(.43), Y(.99), Z(zz)), .19*s, .15*s, .012*s, .01)], '#a8dcf0', 'trim', res=.32); W.add([cyl((X(-.86), Y(.98), Z(zz-.012*sg)), (X(-.86), Y(.98), Z(zz+.016*sg)), .125*s, n=20)], '#a8dcf0', 'trim', res=.6); W.add(ring((X(-.86), Y(.98), Z(zz+.012*sg)), .128*s, .022*s, 'z', 14), YE_, 'trim', res=.32)
        W.add([box((X(.43), Y(.99), Z(zz-.004*sg)), .215*s, .175*s, .012*s, .02)], YE_, 'trim', res=.32)
    W.add([box((X(.68), Y(.98), Z(0)), .022*s, .16*s, .33*s, .02)], '#a8dcf0', 'trim', res=.32); W.sign('XE TIN NÓNG', (X(-.28), Y(1.03), Z(.432)), .74*s, .20*s, bg='#fff8e8', fg='#c8362c', edge='#ffc83c')
    # giant megaphone on the roof, bells of light, a parrot tail behind
    W.cyl((X(-.12), Y(1.24), Z(0)), .07*s, .20*s, BL_, prof='trim', res=.32); a, b = np.array([X(-.46), Y(1.46), Z(0)]), np.array([X(.62), Y(1.80), Z(0)]); d = (b - a) / np.linalg.norm(b - a); L = np.linalg.norm(b - a)
    for t0, t1, c in ((0, .28, BL_), (.28, .52, CR_), (.52, .80, YE_), (.80, 1.0, '#ff8a4c')): r_ = lambda t: (.075 + .30*t**1.7)*s; W.add([cyl(tuple(a + d*L*t0), tuple(a + d*L*t1), r_(t0), r_(t1), n=16)], c, 'trim', res=.6)
    W.add([cyl(tuple(b), tuple(b + d*.012), .33*s, .33*s, n=16)], '#8a4a34', 'trim', res=.6); m = lambda t, R: tuple(b + np.array([-d[1]*math.sin(t)*R, d[0]*math.sin(t)*R, math.cos(t)*R])); W.add([cap(m(PI2*k/12, .375*s), m(PI2*(k+1)/12, .375*s), .028*s) for k in range(12)], CR_, 'trim', res=.22)
    for k, c in enumerate(('#2f8fd8', '#3cae78', YE_)): W.add([ell((X(-1.22 - .10*k), Y(.98 - .20*k), Z(0)), .30*s, .075*s, .13*s, (0, 0, flip*(-28 + 26*k)))], c, 'trim', res=.32)
    if mode in ('xe', 'truot'):
        for q in (-.72, .74):
            for g in (-.36, .36):
                if mode == 'xe': W.add([cyl((X(q), Y(.21), Z(g-.07)), (X(q), Y(.21), Z(g+.07)), .21*s, n=14)], '#4a5570', 'prop', res=.45); W.add([cyl((X(q), Y(.21), Z(g+math.copysign(.066, g))), (X(q), Y(.21), Z(g+math.copysign(.082, g))), .115*s, n=16)], YE_, 'trim', res=.38)
                else: W.add([cap((X(q), Y(.36), Z(g)), (X(q), Y(.07), Z(g)), .03*s)], '#6a7a94', res=.3)
        if mode == 'truot':
            for g in (-.36, .36): W.add([cap((X(-1.05), Y(.05), Z(g)), (X(1.10), Y(.05), Z(g)), .045*s), cap((X(1.10), Y(.05), Z(g)), (X(1.34), Y(.20), Z(g)), .045*s, .02*s)], BL_, res=.32)
    elif mode == 'be':
        for g in (-.46, .46): W.add([cap((X(-1.05), Y(.16), Z(g)), (X(1.12), Y(.16), Z(g)), .19*s)], lambda P, n: np.where((np.sin((P[:, 0])*7/s) > 0)[:, None], hexrgb(YE_), hexrgb('#fff4de')), res=.55)
    else:
        W.add([ell((X(-1.08), Y(.62), Z(0)), .30*s, .30*s, .30*s)], RED_, 'trim', res=.38); [W.add([ell((X(-1.42), Y(.62) + .16*s*math.sin(q), Z(0) + .16*s*math.cos(q)), .03*s, .13*s, .055*s, (math.degrees(-q)+90, 0, 0))], YE_, res=.35) for q in (0, PI2/3, 2*PI2/3)]
        for g in (-.42, .42): W.add([cap((X(-.7), Y(.06), Z(g)), (X(.75), Y(.06), Z(g)), .05*s)], '#6a7a94', res=.35); [W.add([cap((X(q), Y(.07), Z(g)), (X(q), Y(.36), Z(g*.8)), .032*s)], '#6a7a94', res=.3) for q in (-.45, .5)]
        W.add([cap((X(.05), Y(1.2), Z(-.25)), (X(.05), Y(1.95), Z(-.25)), .035*s), cap((X(.05), Y(1.95), Z(-.25)), (X(.24), Y(1.95), Z(-.25)), .045*s)], BL_, res=.35)
    W.clear(x-1.45*s, x+1.45*s, z-.5*s, z+.5*s); block and W.block(x-.05*flip*s, z, 1.32*s, .48*s)
def leu(W, x, z, col='#f2a44c', s=1.0, yaw=20):   # explorer's tent
    y = _g(W, x, z); W.add([extr([(-.85*s, 0), (.85*s, 0), (.12*s, 1.05*s), (-.12*s, 1.05*s)], 1.5*s)], lambda P, n: mix(col, '#fff0cc', ss(np.abs(n[:, 0])*.2+n[:, 1]*.6, .2, .7)*.5), 'trim', at=(x, y, z), yaw=yaw, res=.5)
    W.add([extr([(-.34*s, .01), (.34*s, .01), (0, .86*s)], .03)], '#7a5a6a', 'trim', at=(x+math.sin(math.radians(yaw))*.76*s, y, z+math.cos(math.radians(yaw))*.76*s), yaw=yaw, res=.4); W.add([extr([(-.46*s, 0), (-.30*s, 0), (-.02, .98*s), (-.06*s, .98*s)], .04)], '#fff4de', 'trim', at=(x+math.sin(math.radians(yaw))*.79*s, y, z+math.cos(math.radians(yaw))*.79*s), yaw=yaw, res=.4)
    W.clear(x-.9*s, x+.9*s, z-.8*s, z+.8*s); W.block(x, z, .85*s, .75*s)
def choi(W, x, z, w=2.2, d=1.7, h=1.55, col='#c89a5e', roof='#d8b05c', floor=.42, stairs=True):   # stilt hut of the rangers with a leaf roof, open front
    y = _g(W, x, z); [W.cyl((x+a*w*.44, y, z+b*d*.42), .055, floor+h, '#9a6c48', prof='wood', res=.35) for a in (-1, 1) for b in (-1, 1)]; W.box((x, y+floor, z), (w, .08, d), '#e0b078', 'wood', 'deck'); W.box((x, y+floor+h*.36, z-d*.42), (w*.86, h*.62, .05), col, 'wood', 'bamboo')
    for a in (-1, 1): W.box((x+a*w*.44, y+floor+.34, z), (.05, .05, d*.84), '#b88450', 'wood'); [W.box((x+a*w*.44, y+floor+.18, z+q*d*.3), (.035, .32, .035), '#b88450', 'wood') for q in (-1, 0, 1)]
    r = [(-w*.68, 0), (w*.68, 0), (w*.10, .85), (-w*.10, .85)]; W.add([extr(r, d*1.35)], lambda P, n: mix(roof, '#9a7440', ss(np.sin(P[:, 1]*26)*.5+nz3(P, 7)*.6, .1, .9)*.6), 'trim', at=(x, y+floor+h-.05, z), res=.6); W.cyl((x-w*.14, y+floor+h+.80, z), .07, .02, roof, res=.3)
    if stairs: [W.box((x-w*.2, y+floor*(k+.5)/3, z+d*.5+.30-.14*k), (.6, .05, .16), '#d8a868', 'wood') for k in range(3)]
    W.clear(x-w*.55, x+w*.55, z-d*.55, z+d*.6); W.block(x, z, w*.5, d*.5); W.deck(x-w*.48, x+w*.48, z-d*.45, z+d*.45, y+floor+.04)
# ═════════ savanna and dry country
def acacia(W, x, z, s=1.0, y=None):
    zs, W.zn = W.zn, 'all'; y = _g(W, x, z) if y is None else y; r = W.rs; b0, b1, b2 = W.T['bark']; k = r.choice((-1, 1)); bark = lambda P, n: mix(b0, b2, ss(n[:, 0]*.6+n[:, 2]*.4, -.6, .7)); j = (x+k*.16*s, y+1.35*s, z)
    W.add([cyl((x, y-.05, z), j, .13*s, .085*s)] + [cyl(j, (x+a*s, y+b*s, z+c*s), .065*s, .035*s) for a, b, c in ((-1.0, 2.35, .1), (-.35, 2.5, -.3), (.55, 2.55, .2), (1.15, 2.3, -.1))], bark, 'wood', res=.2, bake=False)
    c = W.T['leaf']; W.add([ell((x+a*s, y+b*s, z+q*s), rx*s, .20*s, rx*.62*s) for a, b, q, rx in ((-1.0, 2.45, .1, .85), (-.2, 2.68, -.25, .95), (.75, 2.62, .2, .95), (1.3, 2.40, -.1, .70))], lambda P, n: mix(mix(c[0], c[1], ss(n[:, 1], -.9, -.1)), c[2], ss(n[:, 1]+nz3(P, 4)*.5, .25, 1.1)), 'foliage', res=.4, bake=False); W.zn = zs; W.clear(x-.2, x+.2, z-.2, z+.2); W.block(x, z, .2*s)
def baobab(W, x, z, s=1.0, y=None):
    zs, W.zn = W.zn, 'all'; y = _g(W, x, z) if y is None else y; W.add([lathe(curve([(.62*s, 0), (.50*s, .3*s), (.55*s, 1.0*s), (.46*s, 1.7*s), (.24*s, 2.1*s), (0, 2.15*s)], 3), (x, y-.05, z), n=14)] + [cyl((x+math.cos(a)*.2*s, y+1.9*s, z+math.sin(a)*.15*s), (x+math.cos(a)*(1.0+.2*(k % 2))*s, y+(2.6+.25*(k % 3))*s, z+math.sin(a)*.6*s), .13*s, .05*s) for k, a in enumerate(np.linspace(.2, PI2-.6, 7))], lambda P, n: mix('#a07c74', '#e0bca4', ss(n[:, 0]*.5+n[:, 2]*.5+np.sin(P[:, 1]*9)*.15, -.6, .7)), 'wood', res=.45, bake=False)
    c = W.T['leaf']; W.add([ell((x+math.cos(a)*1.1*s, y+(2.7+.25*(k % 3))*s, z+math.sin(a)*.6*s), .42*s, .20*s, .34*s) for k, a in enumerate(np.linspace(.2, PI2-.6, 7))], lambda P, n: mix(c[0], c[2], ss(n[:, 1]+nz3(P, 5)*.5, -.5, .9)), 'foliage', res=.3, bake=False); W.zn = zs; W.clear(x-.6*s, x+.6*s, z-.5*s, z+.5*s); W.block(x, z, .55*s)
def coto(W, x, z, s=.6, c0=None, c1=None, n=16): g = W.T['grass']; blades(W, x, z, n, s, s*.42, c0 or g[2], c1 or g[0], .018*(.6+s*.6), .35)   # tall grass tuft
def gomoi(W, x, z, s=.7, col='#c87c50'):   # termite mound
    y = _g(W, x, z); W.clay([([ell((0, .34*s, 0), .34*s, .42*s, .30*s), ell((.10*s, .80*s, 0), .17*s, .42*s, .16*s), ell((-.16*s, .62*s, .04*s), .13*s, .34*s, .13*s)], lambda P, n: mix(mix(col, '#7c4c44', .4), mix(col, '#ffd8a8', .45), ss(n[:, 1]+nz3(P, 8)*.5, -.6, .8)))], (x, y, z), W.rs.uniform(0, 90), voxel=.05*s, tris=420, clay_amp=.03*s, prof='stone'); W.clear(x-.3*s, x+.3*s, z-.3*s, z+.3*s); W.block(x, z, .32*s)
def dacum(W, x, z, s=.6, col='#d8d4c8', n=4):   # heap of rounded boulders
    r = W.rs; y = _g(W, x, z); W.clay([([ell((r.uniform(-.7, .7)*s, (.26+.30*(k > 1))*s, r.uniform(-.25, .25)*s), r.uniform(.38, .58)*s, r.uniform(.28, .42)*s, r.uniform(.32, .48)*s, (0, r.uniform(0, 90), r.uniform(-14, 14))) for k in range(n)], lambda P, n: mix(mix(col, '#6c7c98', .55), col, ss(n[:, 1]+nz3(P, 4)*.4, -.5, .5)))], (x, y, z), 0, voxel=.06*s, tris=520, clay_amp=.03*s, prof='stone'); W.clear(x-s, x+s, z-.45*s, z+.45*s); W.block(x, z, .9*s, .42*s)
def vach(W, x, z, w=3.0, h=2.0, d=1.0, col='#d8c8b0', top=None, n=7, block=True):   # cliff wall made of stacked blocks, flat top at height h
    r = W.rs; y = _g(W, x, z); W.clay([([box((-w/2+w*(k+.5)/n, h*.5*(1-.10*(k % 2)), r.uniform(-.12, .12)*d), w/n*.62, h*.5*(1-.10*(k % 2)), d*.5, .12, (0, r.uniform(-9, 9), 0)) for k in range(n)], lambda P, m: mix(mix(mix(col, '#5c6c90', .5), col, ss(m[:, 1]*.4+m[:, 2]*.6+nz3(P*np.array([1, 3, 1]), 2)*.5, -.6, .7)), top or mix_hex(col, '#ffffff', .35), ss(m[:, 1], .55, .85)))], (x, y, z), 0, voxel=max(.05, w*.022), tris=560, clay_amp=.05, prof='stone'); W.clear(x-w/2, x+w/2, z-d/2, z+d/2); block and W.block(x, z, w/2, d/2)
def mix_hex(a, b, t): v = np.asarray(mix(a, b, np.array([t]))).ravel()[:3]; return '#%02x%02x%02x' % tuple(int(round(float(q)*255)) for q in np.clip(v, 0, 1))
def nuidavoi(W, x, z, s=1.0, col='#c8d4d0'):   # tall karst tower far away
    zs, W.zn = W.zn, 'all'; y = _g(W, x, z)-.3; r = W.rs; W.add([ell((x+a*s, y+b*s*.5, z), c*s, b*s*.55, c*.7*s) for a, b, c in ((0, 5.2, 1.3), (1.4, 3.6, 1.1), (-1.3, 3.0, 1.0))], lambda P, n: mix(mix('#8ca8b8', col, ss(n[:, 0]*.4+n[:, 2]*.6+nz3(P*np.array([1, .3, 1]), 2)*.4, -.5, .6)), '#6cae6c', ss(n[:, 1]+nz3(P, 1.6)*.55, .28, .62)), 'distant', res=.5, bake=False); W.zn = zs
# ═════════ rain forest and wetland
def caygo(W, x, z, s=1.0, y=None, H=3.4):   # giant forest tree with buttress roots, crown above the picture edge
    zs, W.zn = W.zn, 'all'; y = _g(W, x, z) if y is None else y; b0, b1, b2 = W.T['bark']; bark = lambda P, n: mix(mix(b0, b2, ss(n[:, 0]*.6+n[:, 2]*.5, -.6, .7)), '#7cae5c', ss(nz3(P, 3)+n[:, 1]*.6, .5, .9)*.7)
    W.add([cyl((x, y-.05, z), (x, y+H*s, z), .30*s, .20*s)] + [extr([(0, -.05), (.62*s, -.05), (.10*s, .95*s), (0, 1.0*s)], .07*s, (x+math.cos(a)*.18*s, y, z-math.sin(a)*.18*s), (0, math.degrees(a), 0)) for a in (0, .9, 2.2, 3.14, 4.3, 5.4)], bark, 'wood', res=.34, bake=False)
    c = W.T['leaf']; W.add([ell((x+a*s, y+(H+b)*s, z+q*s), .95*s, .5*s, .8*s) for a, b, q in ((-.7, .1, .1), (.7, .2, 0), (0, .5, -.2))], lambda P, n: mix(c[0], c[2], ss(n[:, 1]+nz3(P, 3)*.6, -.5, .9)), 'foliage', res=.36, bake=False); W.zn = zs; W.clear(x-.5*s, x+.5*s, z-.4*s, z+.4*s); W.block(x, z, .42*s)
def duongxi(W, x, z, s=.5, y=None, c=('#2f8a5c', '#a8e070'), n=9):   # fern
    y = _g(W, x, z) if y is None else y; V_, F_ = [], []; [leaf(V_, F_, (x, y+.03, z), PI2*k/n+W.rs.uniform(-.2, .2), s*W.rs.uniform(.85, 1.15), .13*s, .75, .62) for k in range(n)]; W._two(V_, F_, lambda P, m: mix(c[0], c[1], ss(np.hypot(P[:, 0]-x-W.x0, P[:, 2]-z)/s+nz3(P, 6)*.25, .1, 1))); W.clear(x-.2*s, x+.2*s, z-.2*s, z+.2*s)
def lato(W, x, z, s=.7, c=('#2a8a5c', '#94d860'), n=6, y=None, rib='#d8f0a0'):   # big round tropical leaves on stalks
    y = _g(W, x, z) if y is None else y; V_, F_ = [], []; r = W.rs
    for k in range(n):
        a = PI2*k/n+r.uniform(-.3, .3); h = s*r.uniform(.6, 1.05); q = s*r.uniform(.25, .5); o = (x+math.cos(a)*q, y+h, z+math.sin(a)*q*.7); W.add([rod((x, y, z), o, .016*s+.004, m=4)], c[0], 'foliage', res=.3); leaf(V_, F_, o, a, .62*s, .26*s, .25, .55)
    W._two(V_, F_, lambda P, m: mix(c[0], c[1], ss(P[:, 1]-y+nz3(P, 5)*.2*s, .3*s, 1.1*s))); W.clear(x-.3*s, x+.3*s, z-.25*s, z+.25*s)
def chuoihoa(W, x, z, s=.9, col='#f0503c', tip='#ffd84a'):   # heliconia: red claws with yellow tips
    y = _g(W, x, z); lato(W, x, z-.06, s*.9, n=5); zz = z+.12*s
    W.add([cap((x, y, zz), (x+.06*s, y+1.0*s, zz), .02*s)], '#4c9a54', 'foliage', res=.3); W.add([ell((x+(.06+sg*.10)*s, y+(1.0-.13*k)*s, zz), .12*s, .040*s, .045*s, (0, 0, sg*28)) for k in range(5) for sg in (1 if k % 2 else -1,)], lambda P, n: mix(col, tip, ss(np.abs(P[:, 0]-x-.06*s), .10*s, .19*s)), res=.32)
def dayleo(W, x0, x1, y, z, n=5, L=1.0, c=('#3a9a5c', '#a0dc6c'), hoa=None):   # hanging vines from a line
    for k in range(n):
        x = x0+(x1-x0)*(k+.5)/n; l = L*W.rs.uniform(.5, 1.1); W.add([rod((x, y, z), (x+W.rs.uniform(-.05, .05), y-l, z), .010, m=3)], '#5c7c4c', 'foliage', res=.3, bake=False); W.add([ell((x+W.rs.uniform(-.05, .05), y-l*(q+.6)/4, z+.02), .055, .075, .03) for q in range(4)], lambda P, m: mix(c[0], c[1], ss(m[:, 1]+m[:, 2]*.5, -.4, 1)), 'foliage', res=.24, bake=False)
        if hoa and k % 2: W.ball((x, y-l, z+.03), .05, hoa, res=.26, bake=False)
def phonglan(W, x, y, z, col='#f07ab8', s=1.0): W.add([ell((x+a*s, y+b*s, z), .05*s, .035*s, .015*s, (0, 0, r)) for a, b, r in ((-.05, .01, -20), (.05, .01, 20), (0, .055, 90), (-.03, -.04, 50), (.03, -.04, -50))], col, res=.3); W.ball((x, y, z+.015*s), .02*s, '#ffe06a', res=.25)
def duoc(W, x, z, s=1.0, y=None, wy=0):   # mangrove standing on arched stilt roots
    zs, W.zn = W.zn, 'all'; y = _g(W, x, z) if y is None else y; b0, b1, b2 = W.T['bark']; T0 = (x, y+.85*s, z); bark = lambda P, n: mix(b0, b2, ss(n[:, 0]*.6+n[:, 1]*.4, -.6, .7)); L = [T0]
    pr = [cyl(T0, (x+.08*s, y+1.9*s, z), .085*s, .05*s)]
    for k in range(7):
        a = PI2*k/7+.2; R_ = s*W.rs.uniform(.5, .85); p = [(x+math.cos(a)*R_*t, y+.95*s*(1-t**2.2)-.08*t, z+math.sin(a)*R_*.6*t) for t in np.linspace(0, 1, 5)]; pr += rods(p, .032*s, m=5)
    W.add(pr, bark, 'wood', res=.3, bake=False); c = W.T['leaf']; W.add([ell((x+a*s, y+b*s, z+q*s), .62*s, .42*s, .5*s) for a, b, q in ((-.45, 2.0, .1), (.5, 2.1, 0), (.05, 2.4, -.1))], lambda P, n: mix(c[0], c[2], ss(n[:, 1]+nz3(P, 4)*.6, -.5, .9)), 'foliage', res=.38, bake=False); W.zn = zs; W.clear(x-.5*s, x+.5*s, z-.4*s, z+.4*s); W.block(x, z, .5*s)
def bachdan(W, x, z, s=1.0, y=None, H=3.0):   # gum tree: pale smooth trunk with peeling patches, blue-green tufts
    zs, W.zn = W.zn, 'all'; y = _g(W, x, z) if y is None else y; k = W.rs.choice((-1, 1)); j = (x+k*.10*s, y+1.5*s, z); e = [(x+k*.55*s, y+2.35*s, z+.05), (x-k*.60*s, y+2.5*s, z-.1), (x+k*.05*s, y+H*s, z)]
    W.add([cyl((x, y-.05, z), j, .17*s, .12*s)]+[cyl(j, q, .085*s, .045*s) for q in e], lambda P, n: mix(mix('#c4b4c0', '#fbf3e4', ss(n[:, 0]*.6+n[:, 2]*.5, -.7, .5)), '#c49478', ss(nz3(P*np.array([1, .35, 1]), 5, 3), .25, .5)*.8), 'wood', res=.32, bake=False)
    W.add([ell((q[0]+a*s, q[1]+b*s, q[2]+c*s), .46*s, .30*s, .40*s) for q in e for a, b, c in ((-.2, .1, .1), (.25, .2, -.1))], lambda P, n: mix('#4f8c80', '#b4d8a4', ss(n[:, 1]+nz3(P, 5)*.6, -.5, .9)), 'foliage', res=.32, bake=False); W.zn = zs; W.clear(x-.25, x+.25, z-.2, z+.2); W.block(x, z, .22*s)
def senta(W, x, y, z, s=1.0, hoa='#f29ec0', n=4):   # lotus: round pads on the water (y = water level) and tall flowers
    r = W.rs
    for k in range(n): a, b, q = x+r.uniform(-.6, .6)*s, z+r.uniform(-.35, .35)*s, r.uniform(.16, .27)*s; W.add([cyl((a, y+.012, b), (a, y+.022, b), q, n=12)], lambda P, m, a=a, b=b, q=q: mix('#3f9a64', '#9cdc7c', ss(np.hypot(P[:, 0]-a, P[:, 2]-b), 0, q)), 'foliage', res=.8, bake=False)
    if hoa: h = .34*s; W.add([rod((x, y, z), (x+.03, y+h, z), .010, m=4)], '#4c9a54', 'foliage', res=.3); lotusf(W, x+.03, y+h, z, hoa, .11*s) if 0 else W.add([ell((x+.03+math.cos(a)*.05*s, y+h+.05*s, z+math.sin(a)*.05*s), .032*s, .085*s, .032*s, (math.sin(a)*-26, 0, -math.cos(a)*26)) for a in np.linspace(0, PI2, 8)[:-1]], lambda P, n: mix('#fff0f4', hoa, ss(P[:, 1], y+h, y+h+.12*s)), res=.3)
def khuc(W, x, z, L=1.4, r=.16, yaw=10, col='#a47858', nam=True):   # fallen log with moss (and mushrooms)
    y = _g(W, x, z); a = math.radians(yaw); d = (math.cos(a)*L/2, math.sin(a)*L/2); W.add([cyl((x-d[0], y+r*.85, z+d[1]), (x+d[0], y+r*.95, z-d[1]), r, r*.88, n=14)], lambda P, n: mix(mix('#6a5058', col, ss(n[:, 1]+n[:, 2]*.4, -.6, .6)), '#84b85c', ss(n[:, 1]+nz3(P, 6)*.4, .75, 1.1)*.8), 'wood', res=.5); W.add([cyl((x+d[0]*1.0, y+r*.95, z-d[1]), (x+d[0]*1.012, y+r*.95, z-d[1]*1.012), r*.72, n=12)], '#f0d0a0', 'wood', res=.4)
    if nam: [(W.add([cyl((x+q*L, y+r*1.7, z+.02), (x+q*L, y+r*1.7+.09, z+.02), .016)], '#fff4e0', res=.3), W.add([ell((x+q*L, y+r*1.7+.10, z+.02), .055, .035, .055)], '#f0705c', res=.35)) for q in (-.2, .12)]
    W.clear(x-L/2, x+L/2, z-.2, z+.2); W.block(x, z, L/2, r+.05)
def thac(W, x, z, w=1.0, h=2.2, col='#c8d0c8'):   # little waterfall over a rock wall (static white ribbons)
    vach(W, x-w*.95, z, w*1.3, h*1.02, .8, col, '#7cc068', 4); vach(W, x+w*.95, z, w*1.3, h*.96, .8, col, '#7cc068', 4); vach(W, x, z-.35, w*1.1, h*.94, .5, col, '#a8dce8', 3, block=False); y = _g(W, x, z)
    for k in range(7): a = x-w*.42+w*.84*k/6; W.mesh([(a-.07, y+h*.95, z-.08), (a+.07, y+h*.95, z-.08), (a+.08, y+.02, z+.26), (a-.08, y+.02, z+.26)], [(0, 1, 2, 3)], ('#ffffff', '#c4ecf6', '#94d4ec')[k % 3], 'trim', flip_to=(0, 0, 1), bake=False)
    W.add([ell((x+q*w*.25, y+.04, z+.32), .16, .07, .10) for q in (-1.6, -.6, .5, 1.5)], '#ffffff', res=.4)
# ═════════ ice
def tang(W, x, z, w=1.6, d=.9, h=.18, y=None, n=9, block=False):   # flat ice floe with a blue rim
    y = _g(W, x, z) if y is None else y; r = W.rs; R_ = [(math.cos(PI2*k/n)*w/2*r.uniform(.85, 1.08), math.sin(PI2*k/n)*d/2*r.uniform(.85, 1.08)) for k in range(n)]; V_ = [(x+a, y+h, z+b) for a, b in R_]+[(x+a*1.05, y-.05, z+b*1.05) for a, b in R_]; W.mesh(V_, [tuple(range(n))], '#fbfdff', 'stone', flip_to=(0, 1, 0)); ob = W.mesh(V_, [(k, (k+1) % n, n+(k+1) % n, n+k) for k in range(n)], lambda P, m: mix('#6cb4dc', '#e4f4fc', ss(P[:, 1], y-.02, y+h)), 'stone'); W.clear(x-w/2, x+w/2, z-d/2, z+d/2); W.deck(x-w*.42, x+w*.42, z-d*.40, z+d*.40, y+h)
    bm = bmesh.new(); bm.from_mesh(ob.data); c = Vector(B((W.x0+x, y, z))); [f.normal_flip() for f in bm.faces if f.normal.dot(f.calc_center_median()-c) < 0]; bm.to_mesh(ob.data); bm.free()
def nuibang(W, x, z, s=1.0, y=None):   # iceberg
    y = _g(W, x, z)-.1 if y is None else y; r = W.rs; pr = [extr([(-.9*s, 0), (.8*s, 0), (.55*s, .7*s), (.15*s, 1.5*s), (-.25*s, 1.1*s), (-.65*s, .8*s)], .8*s), extr([(-.5*s, 0), (1.3*s, 0), (1.0*s, .5*s), (.5*s, .75*s)], 1.1*s, (.2*s, 0, .1*s))]; W.add(pr, lambda P, n: mix(mix('#7cbce0', '#d8eef8', ss(n[:, 2]*.6+n[:, 0]*.5, -.6, .7)), '#fdfeff', ss(n[:, 1], .1, .6)), 'stone', at=(x, y, z), yaw=r.uniform(-20, 20), res=.5, smooth_=20); W.clear(x-1.0*s, x+1.3*s, z-.5*s, z+.5*s); z > -4 and W.block(x, z, 1.0*s, .5*s)
def dun(W, x, z, w=1.2, h=.4, d=.6, col='#fbfdff', lo='#bcd4ee'): y = _g(W, x, z); W.add([ell((x, y-.05, z), w/2, h, d/2)], lambda P, n: mix(lo, col, ss(n[:, 1], -.1, .7)), 'stone', res=.6); W.clear(x-w/2, x+w/2, z-d/2, z+d/2)   # smooth mound: snow or sand
# ═════════ under the sea (inside W.sea(x0, x1))
def congbong(W, x, z=.55, R=1.55, col='#f08a6c'):   # the bubble gate between shore and seabed: a coral ring across the path with a thin film
    y = 0; p = lambda t, q=R: (x+.05*math.sin(5*t), y+R*.86+q*math.sin(t), z+q*.86*math.cos(t)); n = 22; T_ = np.linspace(0, PI2, n+1); W.add([cap(p(T_[k]), p(T_[k+1]), (.10+.035*(k % 3))) for k in range(n)], lambda P, m: mix(col, '#ffd8c0', ss(m[:, 1]+nz3(P, 6)*.6, -.3, .9)), res=.28)
    for k in range(9): t = PI2*k/9+.2; q = p(t, R*1.08); W.ball(q, .09, ('#ffd45a', '#4aa8c4', '#f8a8c4')[k % 3], res=.35)
    f = [p(t, R*.97) for t in T_[:-1]]; W.mesh(f+[(x, y+R*.86, z)], [(k, (k+1) % n, n) for k in range(n)]+[((k+1) % n, k, n) for k in range(n)], lambda P, m: mix('#c8f4ff', '#fff0fc', ss(nz3(P, 1.4), -.4, .5)), 'clear', bake=False)
def sung(W, x, z, s=.5, col='#f0788c', y=None, n=7):   # staghorn coral
    y = _g(W, x, z) if y is None else y; r = W.rs; pr = []
    for k in range(n):
        a = PI2*k/n+r.uniform(-.3, .3); l = r.uniform(.25, .45); q = (x+math.cos(a)*l*s, y+r.uniform(.45, .8)*s, z+math.sin(a)*l*.6*s); pr.append(cap((x+math.cos(a)*.06*s, y, z), q, .075*s, .055*s))
        for u in (-1, 1): e = (q[0]+(math.cos(a)*.16+u*.13)*s, q[1]+r.uniform(.2, .36)*s, q[2]+.05*u*s); pr.append(cap(q, e, .05*s, .038*s))
    W.add(pr, lambda P, m: mix(mix_hex(col, '#5c4a8c', .35), mix_hex(col, '#fff4e8', .55), ss((P[:, 1]-y)/s+m[:, 1]*.15, .05, 1.05)), res=.24); W.block(x, z, .32*s)
def nao(W, x, z, s=.4, col='#8cc46c', y=None):   # brain coral
    y = _g(W, x, z) if y is None else y; W.add([ell((x, y+.28*s, z), .62*s, .52*s, .52*s)], lambda P, m: mix(mix_hex(col, '#3c5c7c', .4), mix_hex(col, '#fffae0', .35), ss(np.sin(P[:, 0]*26/s+np.sin(P[:, 1]*16/s)*2.2+np.sin(P[:, 2]*14/s)*1.6), -.5, .6)), res=.95); W.block(x, z, .5*s)
def quat(W, x, z, s=.7, col='#b07ad8', y=None, yaw=0):   # sea fan
    y = _g(W, x, z) if y is None else y; V_, F_ = [], []; ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); q = lambda u, v: (x+u*ca, y+v, z-u*sa)
    def br(px, py, a, l, w, k):
        ex, ey = px+math.cos(a)*l, py+math.sin(a)*l; nx, ny = -math.sin(a)*w, math.cos(a)*w; b = len(V_); V_.extend([q(px-nx, py-ny), q(px+nx, py+ny), q(ex+nx*.7, ey+ny*.7), q(ex-nx*.7, ey-ny*.7)]); F_.append((b, b+1, b+2, b+3))
        if k: [br(ex, ey, a+d, l*.78, w*.74, k-1) for d in (-.42, .10, .52)[:3 if k > 1 else 2]]
    br(0, -.03, math.pi/2, .24*s, .035*s, 4); W._two(V_, F_, lambda P, m: mix(mix_hex(col, '#3c4a8c', .25), mix_hex(col, '#fff0f4', .45), ss(P[:, 1]-y, .1*s, .9*s)))
def ongbien(W, x, z, s=.5, col='#ffb44c', y=None, n=5):   # tube sponges
    y = _g(W, x, z) if y is None else y; r = W.rs
    for k in range(n): a = x+(k-(n-1)/2)*.19*s+r.uniform(-.03, .03); h = r.uniform(.5, 1.0)*s; b = z+r.uniform(-.1, .1)*s; W.add([lathe([(.075*s, 0), (.095*s, h*.6), (.115*s, h), (.075*s, h), (.06*s, h*.7), (0, h*.68)], (a, y, b), n=10)], lambda P, m, h=h: mix(mix_hex(col, '#8c4a6c', .35), mix_hex(col, '#fff4d8', .4), ss(P[:, 1]-y, 0, h)), res=.5)
    W.block(x, z, .4*s, .2*s)
def banso(W, x, z, s=.8, col='#6cc4b4', y=None):   # table coral: flat plates on a stem
    y = _g(W, x, z) if y is None else y; W.add([cyl((x, y, z), (x, y+.42*s, z), .10*s, .07*s)]+[ell((x+a*s, y+h*s, z), r*s, .045*s, r*.62*s) for a, h, r in ((0, .45, .62), (.12, .66, .42), (-.08, .84, .26))], lambda P, m: mix(mix_hex(col, '#3c4a7c', .45), mix_hex(col, '#ffffe8', .4), ss(m[:, 1]+nz3(P, 9)*.2, -.2, .7)), res=.42); W.block(x, z, .42*s, .3*s)
def haiquy(W, x, z, s=.4, col='#f29ab0', tip='#c86ad8', y=None, n=26):   # sea anemone
    y = _g(W, x, z) if y is None else y; W.add([cyl((x, y-.02, z), (x, y+.30*s, z), .42*s, .50*s, n=14)], mix_hex(col, '#8c4a6c', .3), res=.5); pr = []; r = W.rs
    for k in range(n): a = k*2.4; q = math.sqrt((k+.5)/n)*.46*s; o = (x+math.cos(a)*q, y+.28*s, z+math.sin(a)*q); pr.append(cap(o, (o[0]+math.cos(a)*q*.55, y+r.uniform(.72, .95)*s, o[2]+math.sin(a)*q*.4), .055*s, .042*s))
    W.add(pr, lambda P, m: mix(col, tip, ss(P[:, 1]-y, .62*s, .9*s)), res=.2); W.block(x, z, .5*s)
def taobe(W, x, z, h=2.6, n=4, c=('#5c7c3c', '#d4c05c'), y=None):   # kelp: long stems with waving blades
    y = _g(W, x, z) if y is None else y; r = W.rs; V_, F_ = [], []
    for k in range(n):
        bx, bz = x+r.uniform(-.35, .35), z+r.uniform(-.2, .2); H = h*r.uniform(.8, 1.1); ph = r.uniform(0, 6); p = lambda t: (bx+.16*math.sin(ph+t*5)*t, y-.05+H*t, bz); W.add(rods([p(t) for t in np.linspace(0, 1, 6)], .018, m=3), c[0], 'foliage', res=.3, bake=False)
        for q in range(int(H*4.5)): t = (q+1)/(H*4.5+1); o = p(t); sg = 1 if q % 2 else -1; L = r.uniform(.30, .46); b = len(V_); V_ += [(o[0], o[1], o[2]), (o[0]+sg*L*.5, o[1]+.16, o[2]+.05), (o[0]+sg*L, o[1]+.12+r.uniform(-.05, .12), o[2]), (o[0]+sg*L*.5, o[1]+.02, o[2]-.02)]; F_.append((b, b+1, b+2, b+3))
    W._two(V_, F_, lambda P, m: mix(c[0], c[1], ss(P[:, 1]-y+nz3(P, 3)*.5, 0, h))); W.block(x, z, .22)
def cobien(W, x, z, h=.45, n=18, c=('#2f8a6c', '#9cdc6c'), spread=.4): blades(W, x, z, n, h, spread, c[0], c[1], .017, .4)
def daobien(W, x, z, s=.8, col='#b8a8c8', n=3):   # mossy reef rock with small corals on it
    dacum(W, x, z, s, col, n+1); y = _g(W, x, z); r = W.rs
    for k in range(n): a = r.uniform(-.55, .55)*s; W.ball((a+x, y+r.uniform(.42, .62)*s, z+.32*s), .06*s, ('#ff9a6c', '#ffd45a', '#f07ab0', '#5ac8c0')[r.randrange(4)], res=.3)
def vomda(W, x, z, w=2.2, h=1.7, col='#a8a0c4'):   # rock arch (background gate to swim through)
    y = _g(W, x, z); W.clay([([ell((math.cos(t)*w*.5, math.sin(t)*h*.86, 0), .30+.08*math.sin(t*7), .30+.06*math.cos(t*5), .34) for t in np.linspace(0, math.pi, 9)]+[ell((-w*.5, .1, 0), .5, .45, .45), ell((w*.5, .1, 0), .52, .5, .45)], lambda P, m: mix(mix_hex(col, '#4a5a90', .5), mix(col, '#e8a0b8', ss(nz3(P, 3, 5), .1, .5)), ss(m[:, 1]+nz3(P, 4)*.4, -.6, .5)))], (x, y, z), 0, voxel=.065, tris=900, clay_amp=.05, prof='stone'); [W.block(x+a*w*.5, z, .42) for a in (-1, 1)]
def saobien(W, x, z, s=.12, col='#ff8a5c', y=None): y = _g(W, x, z)+.015 if y is None else y; a0 = W.rs.uniform(0, 1); W.add([cap((x, y, z), (x+math.cos(a0+PI2*k/5)*s, y, z+math.sin(a0+PI2*k/5)*s), .034*s/.12, .014*s/.12) for k in range(5)], col, res=.25)
def vooc(W, x, z, s=.1, col='#ffe0c0', y=None): y = _g(W, x, z) if y is None else y; W.add([ell((x+k*.55*s, y+(.5-.09*k)*s, z), (.55-.12*k)*s, (.5-.11*k)*s, (.5-.11*k)*s) for k in range(4)], lambda P, m: mix(col, '#e08a7c', ss(np.sin(P[:, 0]*60/s*.1), .2, .7)), res=.3)
def caugai(W, x, z, s=.14, col='#5a4a8c'): y = _g(W, x, z); W.ball((x, y+.5*s, z), .5*s, col, res=.35); r = W.rs; W.add([rod((x, y+.5*s, z), (x+math.cos(a)*math.cos(e)*1.3*s, y+.5*s+math.sin(e)*1.3*s, z+math.sin(a)*math.cos(e)*1.3*s), .012, .002, m=3) for a, e in ((k*2.4, .1+(k % 7)*.2) for k in range(18))], mix_hex(col, '#ffffff', .15), res=.2)
def ria(W, kind, x0, x1, z=1.28, n=6, **k):   # a loose row of small things along the front edge: kind = function (W, x, z)
    for i in range(n): kind(W, x0+(x1-x0)*(i+W.rs.uniform(.2, .8))/n, z+W.rs.uniform(-.08, .12), **k)
def nenbien(W, x0, x1, z=-5, n=10, cols=('#8c8cc0', '#7ca0c8', '#a08cc0', '#6c94b8')):   # far reef ridge behind a sea zone, pale through the water
    r = W.rs; zs, W.zn = W.zn, 'all'
    for lay, (zz, h) in enumerate(((z, .9), (z-4, 1.6), (z-9, 2.6))):
        for k in range(n): x = x0+(x1-x0)*(k+r.uniform(0, 1))/n; s = h*r.uniform(.6, 1.25); W.add([ell((x, _g(W, x, zz), zz+r.uniform(-.6, .6)), s*r.uniform(.8, 1.3), s, s*.6)], lambda P, m, c=cols[k % 4]: mix(mix_hex(c, '#3c5a94', .3), mix_hex(c, '#ffd8d0', .28), ss(m[:, 1]+nz3(P, 2.4)*.6, -.4, .9)), 'stone', res=.4, bake=False)
    W.zn = zs
