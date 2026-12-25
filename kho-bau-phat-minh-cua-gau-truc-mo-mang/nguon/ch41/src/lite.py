"""lighter versions of a few worldlib plants, so three rich zones stay under the world.glb size limit"""
from worldlib import *
def cyp(W, x, z, s=1.0, c=('#2f7264', '#86b878')):
    zs, W.zn = W.zn, 'all'; W.add([ell((x, 1.55*s, z), .36*s, 1.5*s, .36*s), ell((x+.05*s, .95*s, z+.04*s), .4*s, .8*s, .38*s)], lambda P, n: mix(c[0], c[1], ss(n[:,0]*.5+n[:,1]*.6+nz3(P,5)*.8, -.5, .9)), 'foliage', res=.42, bake=False); W.cyl((x, -.05, z), .07*s, .3*s, '#7a5c5c', prof='wood', res=.2); W.zn = zs; W.clear(x-.3*s, x+.3*s, z-.3*s, z+.3*s)
    if z > -3: W.block(x, z, .3*s)
def shr(W, x, z, s=.4, fl=None, c=('#3f9454', '#a8dc62'), n=7):
    r = W.rs; y = W.h(W.x0+x, z)
    for k in range(3): W.add(ell((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s), lambda P, nn: mix(c[0], c[1], ss(nn[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.3)
    if fl:
        for k in range(n): a = math.pi*(k+.5)/n; q = r.uniform(.45, .95); W.add(ell((x+math.cos(a)*q*s, y+(.45+.5*math.sin(a)*q+.12)*s, z+.42*s*r.uniform(.6, 1)), .07*s+.014), fl, 'prop', res=.16)
def pt(W, x, z, r=.2, h=.3, col='#4a88a6', fl=None, plant='#64b84a', y=None, dark='#3f9454'):
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.65,0), (r,h*.85), (r*1.1,h*.86), (r*1.1,h), (r*.88,h), (0,h*.9)], (x,y,z)), col, res=.32)
    for k in range(4): a = k*1.57+.5; W.add(ell((x+math.cos(a)*r*.5, y+h+r*(.55+.25*(k%2)), z+math.sin(a)*r*.5), r*.68), lambda P, n: mix(dark, plant, ss(n[:,1], -.3, .8)), 'foliage', res=.28)
    if fl:
        for k in range(6): a = k*1.05; W.add(ell((x+math.cos(a)*r*.85, y+h+r*(.9+.35*(k%2)), z+math.sin(a)*r*.7+.03), .045), fl, res=.16)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def palm(W, x, z, s=1.0):   # coconut / date palm: curved trunk + 8 drooping leaves
    r = W.rs; zs, W.zn = W.zn, 'all'; y0 = W.h(W.x0+x, z); b = r.choice((-1, 1))*r.uniform(.25, .5); p = [(x+b*t*t*s, y0-.05+t*2.8*s, z) for t in np.linspace(0, 1, 6)]
    W.add([cyl(p[i], p[i+1], (.125-.009*i)*s, (.1-.009*i)*s) for i in range(5)], lambda P, n: mix('#a47c60', '#d8b488', ss(n[:,0]*.5+np.sin(P[:,1]*22/s)*.5, -.4, .6)), 'wood', res=.22, bake=False); T0 = p[-1]; V_, F_ = [], []
    for k in range(8):
        a = 2*math.pi*k/8+r.uniform(-.2, .2); L = r.uniform(1.1, 1.4)*s; dx, dz = math.cos(a), math.sin(a); o = len(V_)
        for i in range(6): t = i/5; q = L*t; yy = T0[1]+.32*s*math.sin(t*2.2)-.62*s*t*t; w = .21*s*math.sin(math.pi*min(1, .12+t*.88))**.7; V_ += [(T0[0]+dx*q-dz*w, yy-.07*s, T0[2]+dz*q+dx*w), (T0[0]+dx*q, yy+.05*s, T0[2]+dz*q), (T0[0]+dx*q+dz*w, yy-.07*s, T0[2]+dz*q-dx*w)]
        for i in range(5): c = o+i*3; F_ += [(c, c+1, c+4, c+3), (c+1, c+2, c+5, c+4)]
    W._two(V_, F_, lambda P, n: mix('#3f9c5c', '#a8dc6c', ss(np.hypot(P[:,0]-T0[0]-W.x0, P[:,2]-T0[2])/(1.3*s)+nz3(P, 4)*.2, 0, 1)))
    for k in range(3): W.ball((T0[0]+math.cos(k*2.1)*.13*s, T0[1]-.12*s, T0[2]+math.sin(k*2.1)*.13*s), .1*s, '#a87850', bake=False, res=.25)
    W.zn = zs; W.clear(x-.15, x+.15, z-.15, z+.15); W.block(x, z, .2*s)
def bam(W, x, z, s=1.0, n=5):   # small bamboo clump
    r = W.rs; zs, W.zn = W.zn, 'all'; y0 = W.h(W.x0+x, z); V_, F_ = [], []
    for k in range(n):
        ax, az = x+(k/(n-1)-.5)*.8*s, z+r.uniform(-.25, .25)*s; H = r.uniform(2.5, 3.5)*s; ln = r.uniform(-.2, .2)*s; p = [(ax+ln*t*t*2, y0-.05+H*t, az) for t in np.linspace(0, 1, 4)]
        W.add([cyl(p[i], p[i+1], .045*s, .04*s) for i in range(3)], lambda P, m: mix('#9ccc5c', '#4f9a48', ss(np.sin(P[:,1]*13/s), .7, .95)), 'foliage', res=.17, bake=False)
        for q in range(14):
            t = r.uniform(.4, 1); bx, by = ax+ln*t*t*2, y0+H*t; a = r.uniform(0, 6.28); L = r.uniform(.32, .56)*s; dx, dz = math.cos(a), math.sin(a)*.6; b = len(V_); V_ += [(bx,by,az), (bx+dx*L*.5-dz*.06*s,by-.02*s,az+dz*L*.5+dx*.06*s), (bx+dx*L,by-.2*s,az+dz*L), (bx+dx*L*.5+dz*.06*s,by+.05*s,az+dz*L*.5-dx*.06*s)]; F_.append((b, b+1, b+2, b+3))
    W._two(V_, F_, lambda P, m: mix('#4fa04c', '#b8e070', ss(nz3(P, 5), -.5, .6))); W.zn = zs; W.clear(x-.5*s, x+.5*s, z-.3*s, z+.3*s); W.block(x, z, .35*s)
def brl(W, x, z, r=.22, h=.46, col='#8a9cb0'):
    y = W._floor(x, z); W.add(lathe([(r*.82,0), (r*.97,h*.3), (r*.97,h*.7), (r*.82,h), (0,h)], (x,y,z)), col, res=.35)
    for t in (.2, .76): W.cyl((x, y+h*t, z), r*1.0, h*.07, '#6a7a94', res=.35)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
# ── more set pieces for the chapters by the water
def forest_dry(W, density=1.0, kinds=('round',), s=1.0, zmin=-20):   # the kit's tree belt, but never standing in water
    r = random.Random(W.seed*7+5); zs, xs = W.zn, W.x0; W.x0 = 0
    wet = lambda x, z: any(a-1.2 < x < b+1.2 and c-1.2 < z < d+1.2 for a, b, c, d, *_ in W.waters)
    for i, x in enumerate(np.arange(W.xmin-18, W.xmax+18, 5.0/density)):
        X, Z = float(x)+r.uniform(-1.2,1.2), zmin-(i % 3)*3+r.uniform(-1,1); q = (1.05+r.uniform(0,.4))*s
        if not wet(X, Z): W.tree(X, Z, q, r.choice(kinds))
    for i, x in enumerate(np.arange(W.xmin-26, W.xmax+26, 8/density)):
        X, Z = float(x)+r.uniform(-2,2), -33-(i % 2)*5
        if not wet(X, Z): W.tree(X, Z, (1.35+r.uniform(0,.3))*s, r.choice(kinds))
    W.zn, W.x0 = zs, xs
def lifering(W, x, y, z, r=.2, c='#e8604c', yaw=0):
    W.add(ring((0,0,0), r, r*.3, axis='z', n=12), lambda P, n: np.where((np.sin(np.arctan2(P[:,1], P[:,0])*4) > .1)[:,None], hexrgb(c), hexrgb('#fffaf0')), at=(x,y,z), yaw=yaw, res=.4)
def buoy(W, x, z, y=0, s=1.0, c0='#e8604c', c1='#fffaf0', yaw=0):
    W.add(lathe(curve([(0,0), (.17,.02), (.22,.16), (.17,.3), (.07,.4), (.05,.62), (0,.64)], 3), (0,0,0)), lambda P, n: np.where((np.abs(P[:,1]-.22) < .075)[:,None], hexrgb(c1), hexrgb(c0)), at=(x,y,z), scale=s, res=.28); W.ball((x, y+.67*s, z), .05*s, '#ffd45c', res=.2)
def basketboat(W, x, z, y=0, r=.62, tilt=0, yaw=0, lift=0):   # thúng chai: round woven boat of the central coast; tilt 60-70 = leaning, open side to the camera
    pr = [(0,0), (r*.45,.01), (r*.78,r*.12), (r*.95,r*.3), (r,r*.5), (r,r*.58), (r*.92,r*.58), (r*.90,r*.46), (r*.80,r*.26), (r*.5,.07), (0,.05)]
    def col(P, n):   # P is already turned: measure along the bowl's own axis
        a = math.radians(tilt); h = P[:,1]*math.cos(a)+P[:,2]*math.sin(a); e = np.abs((h/r*9) % 1-.5) < .22; return np.where((h > r*.47)[:,None], hexrgb('#a8704a'), np.where(e[:,None], hexrgb('#e8be80'), hexrgb('#cf9c60')))
    W.add(lathe(pr, rot=(tilt,0,0)), col, at=(x,y+lift,z), yaw=yaw, res=.6, two=True)
    a = math.radians(tilt); q = lambda X, Y, Z: (X, Y*math.cos(a)-Z*math.sin(a), Y*math.sin(a)+Z*math.cos(a)); W.add([cap(q(-r*.86,r*.4,0), q(r*.86,r*.4,0), r*.06)], '#8e6650', at=(x,y+lift,z), yaw=yaw, res=.3)
def fishboat(W, x, z, y=-.1, L=2.4, hull='#3f86b8', band='#e8604c', yaw=0, cabin='#fff4dc'):   # wooden fishing boat with painted eyes
    def H(P, n):
        e = [(L*.38, .30)]; c = np.where((P[:,1] > .40)[:,None], hexrgb(band), hexrgb(hull)); c = np.where((P[:,1] < .1)[:,None], hexrgb('#b8483c'), c)
        for ex, ey in e: d = np.hypot(P[:,0]-ex, (P[:,1]-ey)*1.5); c = np.where((d < .11)[:,None], hexrgb('#fffaf0'), c); c = np.where((d < .05)[:,None], hexrgb('#3a3048'), c)
        return c
    W.add([ell((0,.18,0), L*.5,.30,L*.17), box((L*.40,.44,0), L*.10,.12,L*.045,.03,(0,0,24)), box((-L*.40,.42,0), L*.08,.1,L*.1,.03,(0,0,-10)), box((0,.40,0), L*.4,.06,L*.155,.03)], H, at=(x,y,z), yaw=yaw, res=.8)
    W.add(box((-L*.12,.66,0), L*.15,.22,L*.11,.03), cabin, at=(x,y,z), yaw=yaw, res=.4); W.add(box((-L*.12,.92,0), L*.19,.035,L*.14,.02), band, at=(x,y,z), yaw=yaw, res=.4); W.add(box((-L*.12,.70,L*.115), L*.10,.08,.012,.01), '#7cc0dc', at=(x,y,z), yaw=yaw, res=.4)
    W.add([cap((L*.16,.4,0), (L*.16,1.5,0), .025)], '#c49464', at=(x,y,z), yaw=yaw, res=.35); W.add(extr([(0,0), (.34,.07), (0,.2)], .012, (L*.16+.02,1.28,0)), '#e8483c', at=(x,y,z), yaw=yaw, res=.4)
def sailship(W, x, z, y=-.1, s=1.0, hull='#8a5a44', sail='#fff6e2', yaw=0):   # small two-master
    W.add([ell((0,.2,0), 1.5,.46,.42), box((1.2,.62,0), .34,.16,.14,.05,(0,0,20)), box((-1.15,.62,0), .34,.2,.24,.05,(0,0,-6)), box((0,.52,0), 1.2,.1,.36,.04)], lambda P, n: np.where((np.abs(P[:,1]-.46) < .06)[:,None], hexrgb('#f2c458'), hexrgb(hull)), at=(x,y,z), yaw=yaw, scale=s, res=.8)
    W.add([cap((q,.5,0), (q,3.0,0), .05, .03) for q in (-.55,.55)] + [cap((1.4,.75,0), (2.2,1.15,0), .035)], '#a87c5c', at=(x,y,z), yaw=yaw, scale=s, res=.35)
    for q in (-.55, .55):
        for y0, h, w0, w1 in ((.85,.95,.58,.46), (1.88,.78,.44,.32)):
            V_ = []; F_ = []; c, sn = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
            for a in range(4):
                for b in range(5): t = a/3; u = b/4*2-1; X = q+u*(w0+(w1-w0)*t)*(1-.05*math.sin(t*math.pi)); Y = y0+h*t; Z = .10+.17*math.sin(t*math.pi*.9+.15)*(1-u*u*.55); V_.append((x+s*(X*c+Z*sn), y+s*Y, z+s*(-X*sn+Z*c)))
            for a in range(3):
                for b in range(4): k = a*5+b; F_.append((k, k+1, k+6, k+5))
            W.mesh(V_, F_, lambda P, n: mix('#dccbb8', sail, ss(n[:,1]*.5+n[:,2]*.6, .2, .75)), 'prop', bake=False, smooth_=True, flip_to=(0,0,1))
            W.add([cap((q-w0*1.06,y0,.08), (q+w0*1.06,y0,.08), .02), cap((q-w1*1.08,y0+h,.08), (q+w1*1.08,y0+h,.08), .02)], '#a87c5c', at=(x,y,z), yaw=yaw, scale=s, res=.25)
    W.add(extr([(0,0), (.42,.06), (0,.2)], .012, (.57,2.95,0)), '#e8604c', at=(x,y,z), yaw=yaw, scale=s, res=.4)
def reeds(W, x, z, n=9, h=.7, y=None):
    y = W.h(W.x0+x, z) if y is None else y; r = W.rs; V_, F_ = [], []
    for k in range(n):
        a, b, H = x+r.uniform(-.3,.3), z+r.uniform(-.12,.12), h*r.uniform(.7,1.15); l = r.uniform(-.16,.16); q = len(V_); V_ += [(a-.022,y-.1,b), (a+.022,y-.1,b), (a+l*.5+.014,y+H*.6,b), (a+l*.5-.014,y+H*.6,b), (a+l,y+H,b)]; F_ += [(q,q+1,q+2,q+3), (q+3,q+2,q+4)]
        if k % 3 == 0: W.add(ell((a+l*.8, y+H*1.0, b), .026,.085,.026), '#a8744c', res=.3)
    W._two(V_, F_, lambda P, m: mix('#4f9a4c', '#c4e078', ss(P[:,1]-y, .0, h)))
def costs():   # COST=1: triangles per kind of piece, to see what makes world.glb heavy
    import inspect, collections, atexit; C = collections.Counter(); K0 = World._keep
    def keep(self, ob, *a, **k):
        f = next((q for q in inspect.stack()[1:] if q.function not in ('keep','box','cyl','ball','add','mesh','<listcomp>','<lambda>','_two','clay','costs')), None)
        C[(f.function if f.function != '<module>' else f'line{f.lineno}')] += tris(ob); return K0(self, ob, *a, **k)
    World._keep = keep; atexit.register(lambda: print('COST', C.most_common(34)))
if os.environ.get('COST'): costs()
def vz(W, x, y, z, col='#7ab8c8', fl='#f28aa4', s=1.0):   # light vase of flowers
    W.add(lathe([(.001,0),(.05*s,.0),(.062*s,.06*s),(.034*s,.12*s),(.044*s,.15*s),(0,.13*s)],(x,y,z)), col, res=.3)
    for k in range(5): a = k*1.257; q = .055*s; t = (x+math.cos(a)*q, y+.235*s+.035*s*(k%2), z+math.sin(a)*q); W.add(cyl((x,y+.13*s,z), t, .006*s), '#4f9a58', res=.12); W.add(ell(t, .038*s, .032*s, .038*s), fl if k%3 else '#fff4dc', res=.2)
def _rug(self, x, z, w=1.8, d=1.0, c0='#e88a7a', c1='#fff2dc', c2='#5a9cb4', y=None):   # worldlib's rug takes zone-local x for its pattern, so it stays plain white away from x 0
    y = (self._floor(x, z) if y is None else y)+.016; X0 = self.x0+x; self.box((x, y-.008, z), (w, .016, d), c1, res=.3)
    V_ = [(x-w/2+w*i/18, y+.003, z-d/2+d*j/8) for j in range(9) for i in range(19)]; F_ = [(j*19+i, j*19+i+1, (j+1)*19+i+1, (j+1)*19+i) for j in range(8) for i in range(18)]
    def col(P, n):
        u, v = np.abs(P[:,0]-X0)/(w/2), np.abs(P[:,2]-z)/(d/2); m = np.maximum(u, v); dia = (np.abs(((P[:,0]-X0)/w*6) % 1-.5)+np.abs(((P[:,2]-z)/d*3) % 1-.5) < .34)
        return np.where((m > .93)[:,None], hexrgb(c1), np.where((m > .74)[:,None], hexrgb(c2), np.where(dia[:,None], np.asarray(mix(c0, c1, .55)).reshape(-1,3)[:1], hexrgb(c0))))
    self.mesh(V_, F_, col, flip_to=(0,1,0))
World.rug = _rug
# ── more helpers gathered from other chapters
def dots(W, pts, r, col, prof='prop'):   # little 8-sided beads (8 tris each): blossoms, studs, buttons
    V_, F_ = [], []
    for (x, y, z) in pts:
        b = len(V_); V_ += [(x+r,y,z), (x-r,y,z), (x,y+r,z), (x,y-r,z), (x,y,z+r), (x,y,z-r)]; F_ += [(b+q[0], b+q[1], b+q[2]) for q in ((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]
    W.mesh(V_, F_, col, prof, smooth_=True, bake=False)
def stool(W, x, z, c='#4a88a6', h=.36, leg='#8e6656'): y = W._floor(x, z); W.add([cyl((x,y+h-.05,z), (x,y+h,z), .15)], c, res=.42); W.add([cap((x+a*.08,y+h-.04,z+b*.08), (x+a*.12,y,z+b*.12), .018) for a in (-1,1) for b in (-1,1)], leg, res=.26); W.block(x, z, .15)
def hangpot(W, x, y, z, fl='#f29eb6', c='#e08a5c', r=.15, drop=.4):   # hanging flower basket under a beam
    W.add([cap((x+s*r*.8,y+.03,z), (x,y+drop,z), .006) for s in (-1,1)], '#8e6656', res=.22); W.add([ell((x,y,z), r,r*.7,r)], c, res=.36)
    for k in range(4): a = k*1.57+.8; W.add(ell((x+math.cos(a)*r*.62,y+r*.5-.03*(k%2),z+math.sin(a)*r*.62), r*.72,r*.55,r*.66), lambda P, n: mix('#3f9454', '#a8dc62', ss(n[:,1], -.4, .8)), 'foliage', res=.23, smooth_=False)
    dots(W, [(x+math.cos(k*.785)*r*1.05, y+r*(.35+.5*(k%3)/2), z+math.sin(k*.785)*r*.95+.03) for k in range(8)]+[(x-.05,y+r*.4,z+r*1.25), (x+.07,y+r*.7,z+r*1.1), (x-.12,y+r*.8,z+r)], .034, fl)
def small(W, lim=.42):   # little things take no baked light (props and people have none either): far fewer split vertices, sharper light map for the rest
    k0 = W._keep
    def keep(ob, prof, tex, bake=True, zone=None):
        if bake and not tex and prof in ('prop','trim','wood','stone'):
            c = np.array([v.co[:] for v in ob.data.vertices]); d = c.max(0)-c.min(0)
            if d.max() < lim: bake = False
        return k0(ob, prof, tex, bake, zone)
    W._keep = keep
def jug(W, x, y, z, s=1.0, c='#7ab8c8'): W.add(lathe([(.045*s,0), (.07*s,.06*s), (.06*s,.12*s), (.038*s,.16*s), (.048*s,.2*s), (0,.19*s)], (x,y,z)), c, res=.42); W.add(tube([(x+.05*s,y+.17*s,z), (x+.105*s,y+.13*s,z), (x+.066*s,y+.06*s,z)], .009*s), c, res=.28)
def cone_hat(W, x, y, z, r=.2): W.add([cyl((x,y,z), (x,y,z+.13), r, .004)], lambda P, n: mix('#f4dca0', '#d8b070', (np.sin(np.hypot(P[:,0]-x,P[:,1]-y)*130) > .3)*.6), res=.42)
def skyline(W, z=-46, n=26, cols=('#b4c4e0', '#c8d4ea', '#a4b8d8', '#d8dcec'), hmin=3, hmax=9, roofs=None):   # far town silhouette (W.skyline passes an argument World.add does not take)
    r = random.Random(W.seed+4); x0s, W.x0 = W.x0, 0; y = min(0, W.h((W.xmin+W.xmax)/2, z))-1
    for k in range(n):
        x = W.xmin-30+(W.xmax-W.xmin+60)*k/n+r.uniform(-.8,.8); w, h = r.uniform(2,4), r.uniform(hmin,hmax); zz = z-r.uniform(0,8); c = r.choice(cols); V_ = [(x-w/2,y,zz),(x+w/2,y,zz),(x+w/2,y+h,zz),(x-w/2,y+h,zz)]
        W.mesh(V_, [(0,1,2,3)], c, 'distant', bake=False, flip_to=(0,0,1))
        q = [];  
        for i in range(int(w/.7)):
            for j in range(int((h-1.6)/1.1)):
                if r.random() < .6: a, b = x-w/2+.35+i*.7, y+1.6+j*1.1; o = len(q); q += [(a,b,zz+.05),(a+.3,b,zz+.05),(a+.3,b+.5,zz+.05),(a,b+.5,zz+.05)]
        if q: W.mesh(q, [(i,i+1,i+2,i+3) for i in range(0,len(q),4)], '#f4ecd8', 'distant', bake=False, flip_to=(0,0,1))
        if roofs and r.random() < .7: W.mesh([(x-w/2-.2,y+h,zz+.02),(x+w/2+.2,y+h,zz+.02),(x,y+h+w*.55,zz+.02)], [(0,1,2)], r.choice(roofs), 'distant', bake=False, flip_to=(0,0,1))
    W.x0 = x0s
def drape(W, x, y, z, w, h, c='#d8604c', c2='#f6c86c', n=4):   # swagged cloth under a beam
    for k in range(n):
        x0 = x-w/2+w*k/n; V_, F_ = [], []
        for i in range(7): t = i/6; V_ += [(x0+w/n*t,y,z), (x0+w/n*t,y-h*(.25+.75*math.sin(math.pi*t)),z+.03)]
        for i in range(6): b = 2*i; F_.append((b,b+1,b+3,b+2))
        W.mesh(V_, F_, lambda P, m: np.where((y-P[:,1] > .02)[:,None], hexrgb(c2), hexrgb(c)), 'trim', bake=False, smooth_=True, flip_to=(0,0,1))
def bloom(W, pts, r, col, prof='prop'):   # little five-petal blossoms that face the camera (10 tris each)
    V_, F_, C_ = [], [], []; k = 0
    for (x, y, z) in pts:
        k += 1; b = len(V_); C_.append((W.x0+x, y, z+r*.45)); V_.append((x, y, z+r*.45)); a0 = k*1.9
        for i in range(10): q = r*(1.18 if i % 2 else .66); a = a0+i*math.pi/5; V_.append((x+math.cos(a)*q, y+math.sin(a)*q*.94, z+(-.1*r if i % 2 else .2*r)-math.sin(a)*q*.3))
        F_ += [(b, b+1+i, b+1+(i+1)%10) for i in range(10)]
    C_ = np.array(C_)
    def paint(P, n): return np.where((np.linalg.norm(P[:,None,:]-C_[None], axis=2).min(1) < r*.12)[:,None], hexrgb('#ffdf7a' if col != '#ffd85a' else '#f0a040'), hexrgb(col))
    W.mesh(V_, F_, paint, prof, smooth_=True, bake=False, flip_to=(0,0,1))
def climb(W, pts, r=.13, fl='#f07aa8', c=('#3f8f54', '#a0d468'), n=3, jit=.05):   # climbing plant along a line: leaf balls and beads of blossom
    q = W.rs; pts = [p for a, b in zip(pts[:-1], pts[1:]) for p in ((a, tuple((a[i]+b[i])/2 for i in range(3))) if math.dist(a, b) < .5 else (a,))]+[pts[-1]]; W.add([ell((x+q.uniform(-jit,jit), y+q.uniform(-jit,jit), z+q.uniform(0,.03)), r*q.uniform(.8,1.2), r*q.uniform(.65,.95), r*.7) for x, y, z in pts], lambda P, m: mix(c[0], c[1], ss(m[:,1]+nz3(P, 7)*.7, -.45, .9)), 'foliage', res=.14, bake=False)
    if fl: bloom(W, [(x+q.uniform(-1,1)*r*.95, y+q.uniform(-.8,.8)*r, z+r*q.uniform(.6,.85)) for x, y, z in pts for _ in range(n)], .032, fl)
def line(a, b, n): return [tuple(a[i]+(b[i]-a[i])*t for i in range(3)) for t in np.linspace(0, 1, n)]
def cushion(W, x, y, z, col, r=.2): W.add(ell((x,y+.07,z), r,.075,r*.85), lambda P, n: mix(col, '#fff4e4', ss(np.sin(np.arctan2(P[:,2]-z,P[:,0]-x-W.x0*0)*8), .75, .95)*.5), res=.42)
def bike(W, x, y, z, s=1.0, col='#e8604c', yaw=0, tilt=0):   # old safety bicycle, seen from the side
    T = lambda p: (x+(p[0]*math.cos(math.radians(yaw)))*s, y+p[1]*s, z+(-p[0]*math.sin(math.radians(yaw))+(p[2] if len(p) > 2 else 0))*s)
    for cx in (-.36, .36): W.add(tube([T((cx+.25*math.cos(t), .26+.25*math.sin(t))) for t in np.linspace(0, 2*math.pi, 15)], .017*s), '#5a5470', res=.14, smooth_=80); W.add([cap(T((cx,.26)), T((cx+.24*math.cos(t), .26+.24*math.sin(t))), .005*s) for t in np.linspace(0, 6.283, 6, endpoint=False)], '#e4ecf2', res=.12); W.add(ball(T((cx,.26)), .026*s), '#f0c45c', res=.3)
    A_, B_, C_, D_, E_ = (-.36,.26), (-.04,.24), (-.16,.6), (.24,.62), (.36,.26); W.add([cap(T(p), T(q), .016*s) for p, q in ((A_,B_), (A_,C_), (B_,C_), (C_,D_), (B_,D_), (D_,E_))]+[cap(T(D_), T((.21,.76)), .013*s), cap(T((.21,.76,-.13)), T((.21,.76,.13)), .012*s), cap(T((.21,.76,.13)), T((.13,.74,.13)), .013*s)], col, res=.2); W.add(ell(T((-.17,.67)), .09*s, .026*s, .05*s), '#8a5a48', res=.35); W.add(tube([T((-.04+.075*math.cos(t), .24+.075*math.sin(t), .02)) for t in np.linspace(0, 6.283, 7)], .008*s), '#f0c45c', res=.12)
def wbasket(W, x, z, r=.17, h=.2, col='#d8a868', fill=None, y=None, fr=.045, n=9):   # woven basket, filled with little balls
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.78,0), (r,h*.9), (r*1.06,h), (r*.9,h), (r*.86,h*.7), (0,h*.7)], (x,y,z)), lambda P, m: mix(col, '#a87448', ss(np.sin(P[:,1]*95)*np.sin(P[:,0]*60+P[:,2]*60), 0, .5)*.6), res=.42)
    if fill:
        for k in range(n): a = k*2.4; d = r*.72*math.sqrt((k+.3)/n); W.ball((x+math.cos(a)*d, y+h*.86+.02*(k%2)+fr*.5*(1-k/n), z+math.sin(a)*d), fr, fill if isinstance(fill, str) else fill[k % len(fill)], res=.26)
    if y < .3: W.block(x, z, r); W.clear(x-r, x+r, z-r, z+r)
def bulbline(W, p0, p1, n=8, sag=.22, cols=('#ff8c78','#ffe07a','#8cd8e8','#a8e08c')):
    q = [(p0[0]+(p1[0]-p0[0])*t, p0[1]+(p1[1]-p0[1])*t-sag*math.sin(math.pi*t), p0[2]+(p1[2]-p0[2])*t) for t in np.linspace(0, 1, n+1)]; W.add(tube(q, .008), '#4c5a78', res=.12)
    for k, a in enumerate(q[1:-1]): c = cols[k%len(cols)]; W.add(ell((a[0],a[1]-.05,a[2]), .038,.05,.038), c, res=.17); W.add(ell((a[0],a[1]-.05,a[2]), .044,.056,.044), c, 'glow', res=.17)
COST = {}
def track(W):   # tris per source line of world.py (LIST=1): find what is heavy
    import traceback; k0 = W._keep
    def keep(ob, *a, **k):
        f = [q for q in traceback.extract_stack() if q.filename.endswith('world.py') and '/ch' in q.filename]; q = f[0] if f else None
        m = ob.data; key = (q.lineno, (q.line or '')[:50]) if q else (0, '?'); COST[key] = COST.get(key, 0)+sum(len(p.vertices)-2 for p in m.polygons); return k0(ob, *a, **k)
    W._keep = keep
def report(): print('\n'.join(f'COST {v:6d} L{k[0]} {k[1]}' for k, v in sorted(COST.items(), key=lambda t: -t[1])[:45]))
def lampL(W, x, y, z, col='#e8a04c', drop=.4):   # đèn treo nhẹ
    W.box((x,y+.15+drop/2,z), (.014,drop,.014), '#5c5470'); W.add(lathe([(.14,0),(.12,.05),(.045,.13),(.0,.15)], (x,y,z), n=14), col, two=True, res=.3); W.add(ell((x,y+.012,z), .052,.04,.052), '#ffe9a8', 'glow', res=.28)
def vaseL(W, x, y, z, col='#7ab8c8', fl='#f28aa4', s=1.0):   # bình hoa nhẹ
    W.add(lathe([(.045*s,0),(.062*s,.06*s),(.034*s,.12*s),(.044*s,.15*s),(0,.14*s)], (x,y,z), n=12), col, res=.4); P_ = [(x+math.cos(a)*.06*s, y+.225*s+.045*s*(k % 2), z+math.sin(a)*.055*s) for k, a in enumerate(np.arange(0, 6.2, .9))]
    W.mesh([q for p in P_ for q in ((x-.006,y+.13*s,z), (x+.006,y+.13*s,z), p)], [(3*i,3*i+1,3*i+2) for i in range(len(P_))], '#4f9a58', 'foliage', flip_to=(0,0,1), bake=False); dots(W, P_[::2], .042*s, fl); dots(W, P_[1::2], .04*s, '#fff4dc')
def clockL(W, x, y, z, r=.16, col='#5a9cb4'):   # light wall clock
    W.add([cyl((x,y,z), (x,y,z+.035), r, r*.96, n=16)], col, res=1.0); W.add([cyl((x,y,z+.034), (x,y,z+.042), r*.80, n=16)], '#fffaf0', res=1.0); dots(W, [(x+math.sin(k*math.pi/2)*r*.64, y+math.cos(k*math.pi/2)*r*.64, z+.044) for k in range(4)], .011, '#4c465c')
    W.box((x+r*.03,y+r*.26,z+.047), (.012,r*.52,.006), '#4c465c', rot=(0,0,-6)); W.box((x+r*.18,y+r*.06,z+.047), (r*.38,.015,.006), '#d8584c', rot=(0,0,18))
def hexlines(W, cs, r, w, col, z):   # flat honeycomb lines on a wall plane
    V_, F_ = [], []
    for cx, cy in cs:
        for k in range(6):
            a, b = k*math.pi/3, (k+1)*math.pi/3; o = len(V_); V_ += [(cx+(r-w)*math.sin(a),cy+(r-w)*math.cos(a),z), (cx+r*math.sin(a),cy+r*math.cos(a),z), (cx+r*math.sin(b),cy+r*math.cos(b),z), (cx+(r-w)*math.sin(b),cy+(r-w)*math.cos(b),z)]; F_.append((o,o+1,o+2,o+3))
    W.mesh(V_, F_, col, 'trim', flip_to=(0,0,1), bake=False)
def donuts(W, L_, R, r, col):   # small rings facing the camera
    for x, y, z in L_:
        n, m = 10, 5; V_ = [(x+(R+r*math.cos(2*math.pi*j/m))*math.cos(2*math.pi*i/n), y+(R+r*math.cos(2*math.pi*j/m))*math.sin(2*math.pi*i/n), z+r*math.sin(2*math.pi*j/m)) for i in range(n) for j in range(m)]
        W.mesh(V_, [(i*m+j, ((i+1)%n)*m+j, ((i+1)%n)*m+(j+1)%m, i*m+(j+1)%m) for i in range(n) for j in range(m)], col, 'prop', smooth_=True, bake=False)
# ── chương 41: đồ của ngày hội và của bảo tàng
def tag(W, text, x, y, z, w=.46, h=.13, bg='#fffaf0', fg='#4a5a78', edge='#e0a848', tilt=0, k=2.3):   # biển tên hiện vật: chữ vẽ to gấp k lần cho rõ
    W.signs.append((text, w*k, h*k, bg, fg, edge)); i = len(W.signs)-1; W.box((x,y,z-.012), (w+.03,h+.03,.02), edge, 'trim', bake=False)
    ob = W.mesh([(x+a*w/2,y+b*h/2,z+.003) for a, b in ((-1,-1),(1,-1),(1,1),(-1,1))], [(0,1,2,3)], '#ffffff', 'prop', 'signs', uvs=[(0,0),(1,0),(1,1),(0,1)], flip_to=(0,0,1), bake=False); ob['sign'] = i
BAL = ('#f27a7a','#ffd05c','#7cc4ec','#94d49c','#f8a4c4','#b8a4ec')
def balloon(W, x, y, z, r=.13, c='#f27a7a', res=.3): W.add([ell((x,y,z), r,r*1.16,r)], lambda P, n: mix(c, '#ffffff', ss(n[:,1]*.6+n[:,2]*.5-n[:,0]*.4, .75, 1.05)*.75), res=res); W.add([cyl((x,y-r*1.28,z), (x,y-r*1.1,z), r*.16, .004)], c, res=.3)
def bunch(W, x, y0, z, y=1.5, n=5, r=.13, cs=BAL, k0=0):   # chùm bóng bay buộc vào một chỗ
    q = [(0,.26), (-.2,.1), (.2,.12), (-.09,-.1), (.12,-.08), (.0,.06), (-.28,.3), (.28,.32)][:n]
    for k, (a, b) in enumerate(q): balloon(W, x+a, y+b, z+.05*((k*2)%3-1), r*(1-.06*(k%3)), cs[(k+k0) % len(cs)])
    W.mesh([p for a, b in q for p in ((x+a-.004,y+b-r*1.2,z), (x+a+.004,y+b-r*1.2,z), (x,y0,z))], [(3*k,3*k+1,3*k+2) for k in range(len(q))], '#fffaf0', 'trim', bake=False, flip_to=(0,0,1))
def plinth(W, x, z, h=.5, w=.44, c='#fffaf0', top='#4a94a8', y=None):   # bệ trưng bày vuông, nắp phủ vải; trả về độ cao mặt bệ
    y = W._floor(x, z) if y is None else y; W.box((x,y+.03,z), (w+.08,.06,w+.08), '#e6dccb', 'trim'); W.box((x,y+h/2,z), (w-.06,h-.06,w-.06), c, 'trim'); W.box((x,y+h-.03,z), (w,.06,w), top, 'trim'); W.box((x,y+h/2,z+w/2-.022), (w*.62,h*.55,.012), '#f2e6d2', 'trim', bake=False); W.block(x, z, w/2); W.clear(x-w/2, x+w/2, z-w/2, z+w/2); return y+h
def rope(W, x0, x1, z, c='#d8504c', n=2, h=.5, y=None):   # cột đồng và dây nhung
    y = W._floor(x0, z) if y is None else y; xs = [x0+(x1-x0)*k/(n-1) for k in range(n)]
    for x in xs: W.add([cyl((x,y,z), (x,y+.03,z), .075), cyl((x,y,z), (x,y+h,z), .018), ball((x,y+h+.02,z), .036)], '#e8b04c', res=.34); W.block(x, z, .08)
    for a, b in zip(xs[:-1], xs[1:]): W.add(tube([(a+(b-a)*t, y+h-.05-.13*math.sin(math.pi*t), z) for t in np.linspace(0, 1, 8)], .019), c, res=.22)
def vault(W, x, zf, zb, w, y, rise, col='#5b9fb4', tex='tiles', rim='#fffaf0', glass='#d4eef6', oh=.22, n=12):   # mái vòm nửa ống, mặt trước là cửa kính rẻ quạt
    T = np.linspace(0, math.pi, n+1); a, b = w/2+.14, rise+.1; m = TEXM.get(tex, 1.7); V_, U_, F_ = [], [], []; L = 0; prev = None
    for t in T:
        p = (x-a*math.cos(t), y+b*math.sin(t)); L += 0 if prev is None else math.dist(p, prev); prev = p
        for z in (zf+oh, zb-.15): V_.append((p[0],p[1],z)); U_.append((z/m, L/m))
    F_ = [(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]; ob = W.mesh(V_, F_, col, 'roofo', tex, U_, smooth_=True)
    for f in ob.data.polygons:
        c = f.center; d = Vector((c.x-(W.x0+x), 0, c.z-y))
        if f.normal.dot(d) < 0: f.flip()
    ob.data.update(); W.mesh([(p[0],p[1]-.05,p[2]) for p in V_], [tuple(reversed(f)) for f in F_], '#f4ead8', 'roofo')
    for z, r0, r1 in ((zf+oh+.01, 1.0, .90), (zf+.02, .885, .84)):
        V2 = [(x-a*q*math.cos(t), y+b*q*math.sin(t)+(0 if q > .95 else 0), z) for t in T for q in (r0, r1)]; W.mesh(V2, [(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)], rim, 'trim', flip_to=(0,0,1))
    W.mesh([(x,y,zf)]+[(x-a*.88*math.cos(t), y+b*.88*math.sin(t), zf) for t in T], [(0,i+1,i+2) for i in range(n)], grad('#a8d8ec', glass, y, y+rise), 'trim', flip_to=(0,0,1))
    W.mesh([(x,y,zf-.02)]+[(x-a*.88*math.cos(t), y+b*.88*math.sin(t), zf-.02) for t in T], [(0,i+1,i+2) for i in range(n)], glass, 'trim', flip_to=(0,0,-1), bake=False)
    for t in np.linspace(0, math.pi, 7)[1:-1]: W.add([cap((x-.34*math.cos(t),y+.2*math.sin(t),zf+.02), (x-a*.87*math.cos(t),y+b*.87*math.sin(t),zf+.02), .017)], rim, 'trim', res=.2)
    W.mesh([(x,y,zf+.03)]+[(x-.36*math.cos(t), y+.22*math.sin(t), zf+.03) for t in T], [(0,i+1,i+2) for i in range(n)], rim, 'trim', flip_to=(0,0,1), bake=False)
def hotair(W, x, y, z, s=1.0, c0='#f27a6a', c1='#fff2dc'):   # khinh khí cầu ở xa
    zs, W.zn = W.zn, 'all'; W.add(lathe(curve([(0,1.35),(.55,1.2),(.82,.75),(.70,.25),(.28,-.25),(.2,-.38),(0,-.38)], 3), (0,0,0), n=20), lambda P, n: np.where((np.sin(np.arctan2(P[:,2],P[:,0])*5) > 0)[:,None], hexrgb(c0), hexrgb(c1)), 'distant', at=(x,y,z), scale=s, res=.7, bake=False)
    W.add([box((0,-.78,0), .15,.11,.15,.03)], '#c08a58', 'distant', at=(x,y,z), scale=s, res=.5, bake=False); W.add([cap((a*.13,-.68,b*.13), (a*.19,-.36,b*.19), .012) for a in (-1,1) for b in (-1,1)], '#8e6656', 'distant', at=(x,y,z), scale=s, res=.25, bake=False); W.zn = zs
def tentroof(W, x, y, z, rx, rz, peak, c0='#e8705c', c1='#fffaf0', n=12, drop=.2):   # mái lều sọc, viền rủ
    P_ = [(x+rx*math.cos(2*math.pi*k/n+math.pi/n), y, z+rz*math.sin(2*math.pi*k/n+math.pi/n)) for k in range(n)]
    for k in range(n):
        a, b = P_[k], P_[(k+1) % n]; c = c0 if k % 2 else c1; m = ((a[0]+b[0])/2-x, .9, (a[2]+b[2])/2-z); W.mesh([a, b, (x,y+peak,z)], [(0,1,2)], c, 'trim', flip_to=m, bake=False); W.mesh([a, b, (x,y+peak-.02,z)], [(0,1,2)], mix(c,'#c8b8b0',.25)[0] if 0 else c, 'trim', flip_to=(-m[0],-1.6,-m[2]), bake=False)
        o = ((a[0]+b[0])/2-x, 0, (a[2]+b[2])/2-z); q = ((a[0]+b[0])/2, y-drop, (a[2]+b[2])/2); r = lambda u, v: tuple(u[i]*.75+v[i]*.25 for i in range(3)); V_ = [a, b, (b[0],y-drop*.55,b[2]), q, (a[0],y-drop*.55,a[2])]; W.mesh(V_, [(0,1,2,3,4)], c, 'trim', flip_to=o, bake=False); W.mesh(V_, [(0,1,2,3,4)], c, 'trim', flip_to=(-o[0],0,-o[2]), bake=False)
    W.ball((x,y+peak+.04,z), .06, '#f2b84c', res=.3)
