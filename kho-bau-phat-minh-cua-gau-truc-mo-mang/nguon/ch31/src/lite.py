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
    for k in range(9):
        a = 2*math.pi*k/9+r.uniform(-.2, .2); L = r.uniform(1.1, 1.4)*s; dx, dz = math.cos(a), math.sin(a); o = len(V_)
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
        f = inspect.stack()[2]; f = f if f.function not in ('box','cyl','ball','add') else inspect.stack()[3]; f = f if f.function not in ('box','cyl','ball','add') else inspect.stack()[4]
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
# ── borrowed from other chapters
def small(W, lim=.42):   # little things take no baked light (props and people have none either): far fewer split vertices, sharper light map for the rest
    k0 = W._keep
    def keep(ob, prof, tex, bake=True, zone=None):
        if bake and not tex and prof in ('prop','trim','wood','stone'):
            c = np.array([v.co[:] for v in ob.data.vertices]); d = c.max(0)-c.min(0)
            if d.max() < lim: bake = False
        return k0(ob, prof, tex, bake, zone)
    W._keep = keep
def slim(W, lim=.5, profs=('prop', 'trim', 'stone', 'wood')):
    """call right before W.finish(): small pieces (jars, books, roses, knobs) leave the baked light map, so they need no second UV set and world.glb stays small"""
    n = 0
    for key in list(W.B):
        z, prof, tex, bake = key
        if not bake or prof not in profs or tex != 'none': continue
        keep = []
        for o in W.B[key]:
            c = V(o); s = (c.max(0)-c.min(0)).max() if len(c) else 0
            if s < lim: W.B.setdefault((z, 'prop' if prof in ('trim', 'wood') else prof, 'none', False), []).append(o); n += 1
            else: keep.append(o)
        if keep: W.B[key] = keep
        else: del W.B[key]
    print('slim', n)
def logs(W, x, z, w=.9, rows=3, r=.065, L=.4):   # stacked firewood, round ends to the camera
    y = W._floor(x, z); n = int(w/(2*r))
    for j in range(rows):
        for i in range(n-j % 2): X = x-w/2+r+(i+.5*(j % 2))*2*r; W.add([cyl((X,y+r+j*r*1.75,z-L/2), (X,y+r+j*r*1.75,z+L/2), r*.96)], lambda P, k: np.where((k[:,2] > .7)[:,None], hexrgb('#f0cc98'), hexrgb('#94705c')), 'wood', res=.25)
    W.block(x, z, w/2, L/2); W.clear(x-w/2-.05, x+w/2+.05, z-L/2-.05, z+L/2+.05)
def rug2(W, x, z, w=1.8, d=1.0, c0='#e88a7a', c1='#fff2dc', c2='#5a9cb4', y=None):   # W.rug paints its pattern only in the zone at x = 0; this one works in every zone
    y = (W._floor(x, z) if y is None else y)+.014; X = W.x0+x; nx, nz = 18, 8
    V_ = [(x-w/2+w*i/nx, y, z-d/2+d*j/nz) for j in range(nz+1) for i in range(nx+1)]; F_ = [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)]
    def col(P, n):
        u, v = np.abs(P[:,0]-X)/(w/2), np.abs(P[:,2]-z)/(d/2); m = np.maximum(u, v); q = ((np.round((P[:,0]-X)/(w/nx))+np.round((P[:,2]-z)/(d/nz))) % 2 == 0)
        return np.where((m > .93)[:,None], hexrgb(c1), np.where((m > .72)[:,None], hexrgb(c2), np.where(q[:,None], mix(c0, c1, np.array([.45]))[0], hexrgb(c0))))
    W.mesh(V_, F_, col, flip_to=(0,1,0)); [W.box((x+a*w/2, y-.006, z+b*d/2), (.02 if a else w, .014, .02 if b else d), c1, 'prop') for a, b in ((1,0),(-1,0),(0,1),(0,-1))]
def basket(W, x, z, r=.17, h=.2, col='#d8a868', fill=None, y=None, fr=.045, n=9):   # woven basket, filled with little balls
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.78,0), (r,h*.9), (r*1.06,h), (r*.9,h), (r*.86,h*.7), (0,h*.7)], (x,y,z)), lambda P, m: mix(col, '#a87448', ss(np.sin(P[:,1]*95)*np.sin(P[:,0]*60+P[:,2]*60), 0, .5)*.6), res=.42)
    if fill:
        for k in range(n): a = k*2.4; d = r*.72*math.sqrt((k+.3)/n); W.ball((x+math.cos(a)*d, y+h*.86+.02*(k%2)+fr*.5*(1-k/n), z+math.sin(a)*d), fr, fill if isinstance(fill, str) else fill[k % len(fill)], res=.26)
    if y < .3: W.block(x, z, r); W.clear(x-r, x+r, z-r, z+r)
def cushion(W, x, y, z, col, r=.2): W.add(ell((x,y+.07,z), r,.075,r*.85), lambda P, n: mix(col, '#fff4e4', ss(np.sin(np.arctan2(P[:,2]-z,P[:,0]-x-W.x0*0)*8), .75, .95)*.5), res=.42)
