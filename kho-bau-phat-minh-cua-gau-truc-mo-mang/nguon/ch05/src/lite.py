"""lighter versions of a few worldlib plants, so three rich zones stay under the world.glb size limit"""
import worldlib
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
def wheat(W, x0, x1, z0, z1, rows=6, step=.17, h=.62, c0='#d89a3c', c1='#ffe08a'):   # a golden field: fans of thin stalks with fat ears, drawn as flat triangles
    r = W.rs; V_, F_ = [], []
    for j in range(rows):
        z = z0+(z1-z0)*j/(rows-1); x = x0+r.uniform(0, step)
        while x < x1:
            y = W.h(W.x0+x, z); H = h*r.uniform(.85, 1.15); l = r.uniform(-.08, .08); b = len(V_); w = step*.62
            V_ += [(x-w, y+H*.62, z), (x-w*.25, y-.03, z), (x+w*.25, y-.03, z), (x+w, y+H*.62, z), (x+w*.5+l, y+H*1.02, z), (x+l, y+H*.72, z), (x-w*.5+l, y+H, z)]; F_ += [(b, b+1, b+5, b+6), (b+1, b+2, b+5), (b+2, b+3, b+4, b+5)]; x += step*r.uniform(.8, 1.2)
    W.mesh(V_, F_, lambda P, n: mix(c0, c1, ss((P[:,1])%9+nz3(P, 3)*.12, .1, h*.95)), 'foliage', bake=False, flip_to=(0,0,1)); W.clear(x0, x1, min(z0,z1)-.1, max(z0,z1)+.1)
def windmill(W, x, z, s=1.0, body='#fff6e6', cap_='#4f8094', sail='#fffaf0'):
    y = W.h(W.x0+x, z); W.add(lathe([(1.0*s,0), (.62*s,2.9*s), (0,2.9*s)], (x,y,z)), body, 'architecture', 'plaster', res=.5); W.add([ell((x,y+3.0*s,z), .72*s,.62*s,.72*s)], cap_, 'roof', res=.5); W.box((x, y+.55*s, z+.93*s), (.5*s, 1.1*s, .1), '#3c80a6', 'trim'); W.box((x, y+1.8*s, z+.76*s), (.36*s, .4*s, .1), '#8cc0e6', 'trim')
    c = (x, y+2.95*s, z+.85*s); W.add([cyl((x,y+2.95*s,z+.5*s), (x,y+2.95*s,z+.95*s), .12*s)], '#8e6656', res=.4)
    for k in range(4):
        a = math.radians(25+90*k); dx, dy = math.cos(a), math.sin(a); L = 2.1*s; W.add([cap((c[0],c[1],c[2]), (c[0]+dx*L,c[1]+dy*L,c[2]), .05*s, .03*s)], '#b07c58', res=.3); px, py = -dy, dx
        q = [(c[0]+dx*L*t+px*o*s, c[1]+dy*L*t+py*o*s, c[2]+.02) for t, o in ((.25,.03),(1,.03),(1,.42),(.25,.42))]; W.mesh(q, [(0,1,2,3)], sail, 'trim', flip_to=(0,0,1), bake=False); W.mesh([(a_,b_,d_-.01) for a_,b_,d_ in q], [(0,1,2,3)], sail, 'trim', flip_to=(0,0,-1), bake=False)
        for t in (.45, .65, .85): W.add([cap((c[0]+dx*L*t, c[1]+dy*L*t, c[2]+.03), (c[0]+dx*L*t+px*.42*s, c[1]+dy*L*t+py*.42*s, c[2]+.03), .014*s)], '#b07c58', res=.2)
    W.clear(x-1.1*s, x+1.1*s, z-1.1*s, z+1.1*s)
def shade(c, k=.35): return np.clip(hexrgb(c)*(1-k*.6) if k > 0 else hexrgb(c)*(1+k)-k, 0, 1)
def tex_hex(a): return '#%02x%02x%02x' % tuple(int(max(0, min(1, v))*255) for v in a)
COST = {}
def track(W):   # tris per source line of world.py (LIST=1): find what is heavy
    import traceback; k0 = W._keep
    def keep(ob, *a, **k):
        f = [q for q in traceback.extract_stack() if q.filename.endswith('world.py') and '/ch' in q.filename]; q = f[0] if f else None
        m = ob.data; key = (q.lineno, (q.line or '')[:50]) if q else (0, '?'); COST[key] = COST.get(key, 0)+sum(len(p.vertices)-2 for p in m.polygons); return k0(ob, *a, **k)
    W._keep = keep
def report(): print('\n'.join(f'COST {v:6d} L{k[0]} {k[1]}' for k, v in sorted(COST.items(), key=lambda t: -t[1])[:45]))
def pt(W, x, z, r=.2, h=.3, col='#4a88a6', fl=None, plant='#64b84a', y=None, dark='#3f9454'):   # lightest flower pot (~330 tris)
    y = W._floor(x, z) if y is None else y; W.add(cyl((x,y,z), (x,y+h*.86,z), r*.68, r), col, res=.32); W.add(cyl((x,y+h*.84,z), (x,y+h,z), r*1.1, r*1.1), col, res=.32)
    for k in range(3): a = k*2.09+.5; W.add(ell((x+math.cos(a)*r*.45, y+h+r*(.55+.22*(k%2)), z+math.sin(a)*r*.45), r*.72), lambda P, n: mix(dark, plant, ss(n[:,1], -.3, .8)), 'foliage', res=.26)
    if fl: dots(W, [(x+math.cos(k*1.05)*r*.85, y+h+r*(.9+.35*(k%2)), z+math.sin(k*1.05)*r*.7+.04) for k in range(7)], .05, fl)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def dots(W, pts, r, col, prof='prop'):   # little 8-sided beads (8 tris each): blossoms, studs, buttons
    V_, F_ = [], []
    for (x, y, z) in pts:
        b = len(V_); V_ += [(x+r,y,z), (x-r,y,z), (x,y+r,z), (x,y-r,z), (x,y,z+r), (x,y,z-r)]; F_ += [(b+q[0], b+q[1], b+q[2]) for q in ((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]
    W.mesh(V_, F_, col, prof, smooth_=True, bake=False)
def shr(W, x, z, s=.4, fl=None, c=('#3f9454', '#a8dc62'), n=8):
    r = W.rs; y = W.h(W.x0+x, z)
    for k in range(3): W.add(ell((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s), lambda P, nn: mix(c[0], c[1], ss(nn[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.28)
    if fl: dots(W, [(x+math.cos(math.pi*(k+.5)/n)*q*s, y+(.45+.5*math.sin(math.pi*(k+.5)/n)*q+.12)*s, z+.42*s*q2) for k, q, q2 in [(k, r.uniform(.45,.95), r.uniform(.7,1.05)) for k in range(n)]], .075*s+.016, fl)
def curls(W, n, x0, x1, z0, z1, y, col='#f8e0ae', r=.04):   # wood shavings: small curled ribbons
    R_ = W.rs; V_, F_ = [], []
    for k in range(n):
        x, z, yaw, a0 = R_.uniform(x0,x1), R_.uniform(z0,z1), R_.uniform(0,3.14), R_.uniform(0,6.28); b = len(V_)
        for i in range(6): a = a0+i*.85; q = r*(1-.07*i); u, v = q*math.cos(a), r+q*math.sin(a); [V_.append((x+u*math.cos(yaw)-s*.016*math.sin(yaw), y+v, z+u*math.sin(yaw)+s*.016*math.cos(yaw))) for s in (-1,1)]
        F_ += [(b+2*i, b+2*i+1, b+2*i+3, b+2*i+2) for i in range(5)]
    W._two(V_, F_, col)
def rug(W, x, z, w=1.8, d=1.0, c0='#e88a7a', c1='#fff2dc', c2='#5a9cb4', y=None):   # woven rug: border, band, checks (own version: colours measured from the rug's own middle)
    y = (W._floor(x, z) if y is None else y)+.016; nx, nz = 18, 10; V_, F_, C_ = [], [], []
    def q(x0, x1, z0, z1, c, yy): W.mesh([(x0,yy,z1),(x1,yy,z1),(x1,yy,z0),(x0,yy,z0)], [(0,1,2,3)], c, flip_to=(0,1,0))
    q(x-w/2, x+w/2, z-d/2, z+d/2, c1, y); q(x-w/2+.05, x+w/2-.05, z-d/2+.05, z+d/2-.05, c2, y+.003); q(x-w/2+.13, x+w/2-.13, z-d/2+.13, z+d/2-.13, c0, y+.006)
    a, b = w-.3, d-.3; V_, F_ = [], []; m = tex_hex(mix(c0, c1, np.array([.55]))[0]); n, k_ = int(a/.17), max(2, int(b/.17))
    for i in range(n):
        for j in range(k_):
            if (i+j) % 2: continue
            cx, cz = x-a/2+(i+.5)*a/n, z-b/2+(j+.5)*b/k_; s, t = a/n*.5, b/k_*.5; o = len(V_); V_ += [(cx-s,y+.009,cz), (cx,y+.009,cz+t), (cx+s,y+.009,cz), (cx,y+.009,cz-t)]; F_.append((o,o+1,o+2,o+3))
    W.mesh(V_, F_, m, flip_to=(0,1,0))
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
# ── small household things (few triangles each): y = the height they stand or hang at
def plate(W, x, y, z, r=.1, c='#fffaf0', c2='#5a9cb4', up=False):
    if up: W.add([cyl((x,y+r,z), (x,y+r,z+.014), r)], c2, res=.42); W.add([cyl((x,y+r,z+.014), (x,y+r,z+.02), r*.74)], c, res=.42)
    else: W.cyl((x,y,z), r*.7, .016, c2, r2=r, res=.32); W.cyl((x,y+.014,z), r*.72, .006, c, res=.32)
def jug(W, x, y, z, s=1.0, c='#7ab8c8'): W.add(lathe([(.045*s,0), (.07*s,.06*s), (.06*s,.12*s), (.038*s,.16*s), (.048*s,.2*s), (0,.19*s)], (x,y,z)), c, res=.42); W.add(tube([(x+.05*s,y+.17*s,z), (x+.105*s,y+.13*s,z), (x+.066*s,y+.06*s,z)], .009*s), c, res=.28)
def basket(W, x, y, z, r=.15, cols=('#e8604c','#f2b43c','#7cbf60'), c='#d8a868', n=7, sy=1.0):
    W.add(lathe([(r*.72,0), (r,r*.62), (r*1.06,r*.68), (r*.9,r*.68), (0,r*.42)], (x,y,z)), lambda P, k: mix(c, '#a8744c', (np.sin(P[:,1]*260) > .35)*.55), res=.42)
    for k in range(n): a = k*2.4; q = r*.72*math.sqrt(k/n); W.add(ell((x+math.cos(a)*q, y+r*.72+.05*(1-k/n), z+math.sin(a)*q), r*.3, r*.28*sy, r*.3), cols[k % len(cols)], res=.27, smooth_=False)
def garlic(W, x, y, z, n=5, c='#fff6ea', L=.5):
    W.add([cap((x,y,z), (x,y-L,z), .008)], '#c8a468', res=.25)
    for k in range(n): W.add(ell((x+(.03 if k % 2 else -.03), y-.08-(L-.08)*k/(n-1), z+.02), .042, .038, .036), c, res=.27, smooth_=False)
def herbs(W, x, y, z, c='#6fae62', s=1.0, fl=None): W.add([ell((x,y-.17*s,z), .06*s,.11*s,.04*s), cap((x,y-.09*s,z), (x,y,z), .02*s, .008*s)], lambda P, n: mix(c, '#fff4c8', ss(n[:,1]+nz3(P,9)*.7, -.1, 1.2)*.45), 'foliage', res=.32, smooth_=False); fl and dots(W, [(x+.03*math.cos(k*2.1)*s, y-.24*s+.03*(k%3)*s, z+.035*s) for k in range(5)], .017*s, fl)
def logs(W, x, z, w=.9, rows=3, r=.065, L=.4):   # stacked firewood, round ends to the camera
    y = W._floor(x, z); n = int(w/(2*r))
    for j in range(rows):
        for i in range(n-j % 2): X = x-w/2+r+(i+.5*(j % 2))*2*r; W.add([cyl((X,y+r+j*r*1.75,z-L/2), (X,y+r+j*r*1.75,z+L/2), r*.96)], lambda P, k: np.where((k[:,2] > .7)[:,None], hexrgb('#f0cc98'), hexrgb('#94705c')), 'wood', res=.25)
    W.block(x, z, w/2, L/2); W.clear(x-w/2-.05, x+w/2+.05, z-L/2-.05, z+L/2+.05)
def stool(W, x, z, c='#4a88a6', h=.36, leg='#8e6656'): y = W._floor(x, z); W.add([cyl((x,y+h-.05,z), (x,y+h,z), .15)], c, res=.42); W.add([cap((x+a*.08,y+h-.04,z+b*.08), (x+a*.12,y,z+b*.12), .018) for a in (-1,1) for b in (-1,1)], leg, res=.26); W.block(x, z, .15)
def hangpot(W, x, y, z, fl='#f29eb6', c='#e08a5c', r=.15, drop=.4):   # hanging flower basket under a beam
    W.add([cap((x+s*r*.8,y+.03,z), (x,y+drop,z), .006) for s in (-1,1)], '#8e6656', res=.22); W.add([ell((x,y,z), r,r*.7,r)], c, res=.36)
    for k in range(4): a = k*1.57+.8; W.add(ell((x+math.cos(a)*r*.62,y+r*.5-.03*(k%2),z+math.sin(a)*r*.62), r*.72,r*.55,r*.66), lambda P, n: mix('#3f9454', '#a8dc62', ss(n[:,1], -.4, .8)), 'foliage', res=.23, smooth_=False)
    dots(W, [(x+math.cos(k*.785)*r*1.05, y+r*(.35+.5*(k%3)/2), z+math.sin(k*.785)*r*.95+.03) for k in range(8)]+[(x-.05,y+r*.4,z+r*1.25), (x+.07,y+r*.7,z+r*1.1), (x-.12,y+r*.8,z+r)], .034, fl)
def counter(W, x, z, w, d=.42, h=.74, top='#f0dcb4', body='#4a88a6', panel='#7fb4c4', n=3, knob='#f0c65a'):
    y = W._floor(x, z); W.box((x,y+h-.025,z), (w+.06,.05,d+.06), top, r=.01); W.box((x,y+(h-.05)/2,z), (w,h-.05,d), body)
    for k in range(n): X = x-w/2+w*(k+.5)/n; W.box((X,y+h*.45,z+d/2+.008), (w/n*.82,h*.66,.02), panel, 'trim'); W.box((X+w/n*.28,y+h*.55,z+d/2+.028), (.03,.05,.025), knob, 'trim')
    W.block(x, z, w/2, d/2); return y+h
def reeds(W, pts, h=.75, c0='#4c9a50', c1='#c4e078'):   # tall shore grass with brown heads
    r = W.rs; V_, F_, D_ = [], [], []
    for (x, z) in pts:
        y = W.h(W.x0+x, z)-.05
        for k in range(6): a = r.uniform(-.16,.16); l = r.uniform(-.12,.12); H = h*r.uniform(.7,1.15); b = len(V_); V_ += [(x+a-.022,y,z), (x+a+.022,y,z), (x+a+l,y+H,z+r.uniform(-.05,.05))]; F_.append((b,b+1,b+2)); (k % 3 == 0) and D_.append((x+a+l, y+H*1.02, z))
    W._two(V_, F_, lambda P, n: mix(c0, c1, ss(P[:,1], -.05, h))); [W.add(cap((p[0],p[1]-.07,p[2]), (p[0],p[1]+.03,p[2]), .02), '#a0684c', res=.22) for p in D_]
def pump(W, x, z, c='#3c80a6'):   # cast-iron yard pump over a wooden tub
    y = W._floor(x, z); W.cyl((x,y,z), .1, .06, c); W.cyl((x,y+.05,z), .055, .72, c, res=.4); W.add([ell((x,y+.8,z), .08,.09,.08), cap((x+.04,y+.62,z), (x+.22,y+.56,z), .028, .024), cap((x-.05,y+.82,z), (x-.3,y+.62,z), .018)], c, res=.36)
    W.add(lathe([(.17,0), (.21,.22), (.19,.22), (.17,.06), (0,.06)], (x+.3,y,z+.02)), '#c89a68', res=.4); W.cyl((x+.3,y+.16,z+.02), .185, .012, '#9cd8ec', res=.4); W.block(x+.12, z, .3, .2); W.clear(x-.15, x+.55, z-.25, z+.25)
def bed(W, x0, x1, z, kind='cai', edge='#c49464', d=.42):   # planked vegetable bed
    W.box(((x0+x1)/2,.09,z), (x1-x0,.18,d), edge, 'wood'); W.box(((x0+x1)/2,.185,z), (x1-x0-.08,.02,d-.08), '#8e6656', 'stone'); n = int((x1-x0)/.27)
    for k in range(n):
        X = x0+(x1-x0)*(k+.5)/n
        if kind == 'cai': W.add([ell((X,.27,z), .12,.095,.12)], lambda P, m: mix('#4fa060', '#d0ee90', ss(m[:,1], -.3, .9)), 'foliage', res=.32, smooth_=False)
        elif kind == 'cachua': W.add([ell((X,.42,z), .11,.24,.1)], lambda P, m: mix('#3f8f50', '#94cc62', ss(m[:,1]+nz3(P,8)*.7, -.4, .8)), 'foliage', res=.32, smooth_=False); dots(W, [(X-.05,.34,z+.1), (X+.06,.42,z+.09), (X-.02,.52,z+.08)], .036, '#ee5a44')
        else: W.add([ell((X+q*.05,.27,z), .035,.13,.04, (0,0,-q*22)) for q in (-1,0,1)], lambda P, m: mix('#4f9a4c', '#a8dc6c', ss(P[:,1], .2, .4)), 'foliage', res=.28, smooth_=False); W.add([ell((X,.2,z+.03), .045,.04,.045)], '#f08a3c', res=.28, smooth_=False)
    W.block((x0+x1)/2, z, (x1-x0)/2, d/2); W.clear(x0-.08, x1+.08, z-d/2-.06, z+d/2+.06)
def small(W, lim=.42):   # little things take no baked light (props and people have none either): far fewer split vertices, sharper light map for the rest
    k0 = W._keep
    def keep(ob, prof, tex, bake=True, zone=None):
        if bake and not tex and prof in ('prop','trim','wood','stone'):
            c = np.array([v.co[:] for v in ob.data.vertices]); d = c.max(0)-c.min(0)
            if d.max() < lim: bake = False
        return k0(ob, prof, tex, bake, zone)
    W._keep = keep
def jar(W, x, y, z, r=.2, h=.42, c='#4a94a8', c2='#fff4dc', lid=None):   # big glazed jar with a pale band
    W.add(lathe(curve([(r*.6,0), (r*.95,h*.35), (r,h*.6), (r*.7,h*.9), (r*.78,h), (r*.6,h), (0,h*.94)], 2), (x,y,z)), lambda P, n: np.where(((P[:,1]-y > h*.52) & (P[:,1]-y < h*.68))[:,None], hexrgb(c2), hexrgb(c)), res=.42); lid and W.add([ell((x,y+h,z), r*.72,r*.16,r*.72), ball((x,y+h+r*.17,z), r*.12)], lid, res=.36)
def scroll(W, x, y, z, w=.42, h=.9, kind='nui', c='#fff4dc', edge='#c8604c'):   # hanging silk picture: mountains, a branch of flowers, or a crane
    W.box((x,y,z+.012), (w,h,.014), edge, 'trim'); W.box((x,y,z+.022), (w*.8,h*.78,.01), c, 'trim'); [W.add([cap((x-w*.56,y+q*h/2,z+.02), (x+w*.56,y+q*h/2,z+.02), .02)], '#8e5a48', res=.28) for q in (-1,1)]; Q = z+.03
    if kind == 'nui': [W.add([ell((x+a*w,y-h*b,Q), w*r_,h*t,.006)], k, 'trim', res=.4) for a, b, r_, t, k in ((-.1,.12,.16,.26,'#7ca8b8'), (.13,.2,.2,.2,'#5a94a0'), (-.14,.29,.2,.1,'#8cbc8c'))]; W.add([ell((x+w*.16,y+h*.22,Q), w*.1,w*.1,.006)], '#e8704c', 'trim', res=.4)
    elif kind == 'hoa': W.add(tube([(x-w*.25,y-h*.35,Q), (x-w*.05,y-h*.05,Q), (x+w*.08,y+h*.1,Q), (x+w*.2,y+h*.3,Q)], .009), '#8e6656', 'trim', res=.28); dots(W, [(x-w*.18,y-h*.12,Q+.006), (x+w*.05,y+.0,Q+.006), (x+w*.18,y+h*.14,Q+.006), (x-.0,y+h*.18,Q+.006), (x+w*.24,y+h*.28,Q+.006), (x-w*.2,y-h*.26,Q+.006)], .03, '#f2869c')
    else: W.add([ell((x,y-h*.04,Q), w*.17,h*.07,.007, (0,0,20)), cap((x+w*.12,y,Q), (x+w*.08,y+h*.17,Q), .012), cap((x-.0,y-h*.09,Q), (x-.0,y-h*.27,Q), .005)], '#ffffff', 'trim', res=.4); W.add([ell((x+w*.08,y+h*.18,Q+.004), .02,.016,.006), ell((x-w*.17,y-h*.09,Q+.002), w*.08,h*.035,.006)], '#4a5a78', 'trim', res=.3)
def drape(W, x, y, z, w, h, c='#d8604c', c2='#f6c86c', n=4):   # swagged cloth under a beam
    for k in range(n):
        x0 = x-w/2+w*k/n; V_, F_ = [], []
        for i in range(7): t = i/6; V_ += [(x0+w/n*t,y,z), (x0+w/n*t,y-h*(.25+.75*math.sin(math.pi*t)),z+.03)]
        for i in range(6): b = 2*i; F_.append((b,b+1,b+3,b+2))
        W.mesh(V_, F_, lambda P, m: np.where((y-P[:,1] > .02)[:,None], hexrgb(c2), hexrgb(c)), 'trim', bake=False, smooth_=True, flip_to=(0,0,1))
def wheel(W, x, y, z, r=.85, w=.3, c='#a87454'):   # water wheel on the stream, axle towards the camera
    W.add(ring((x,y,z+w/2), r, .035, axis='z', n=15)+ring((x,y,z-w/2), r, .03, axis='z', n=12), c, 'wood', res=.3, bake=False); W.add([cap((x,y,z-w), (x,y,z+w), .06)], '#7c5648', res=.35)
    for k in range(10): a = k*.6283; W.add([_sb((x+math.cos(a)*r,y+math.sin(a)*r,z), (.24,.02,w), math.degrees(a))], '#c89468', 'wood', bake=False); (k % 2 == 0) and W.add([cap((x,y,z+w/2), (x+math.cos(a)*r,y+math.sin(a)*r,z+w/2), .022)], c, 'wood', res=.26, bake=False)
def _sb(c, s, rz): return worldlib._sbox(c, s[0]/2, s[1]/2, s[2]/2, (0,0,rz))
def stonelamp(W, x, z, s=1.0):
    y = W.h(W.x0+x, z); W.add([box((x,y+.05*s,z), .2*s,.05*s,.2*s,.02), box((x,y+.75*s,z), .17*s,.035*s,.17*s,.015)], '#dcd8d0', 'stone', res=.4); W.cyl((x,y+.08*s,z), .08*s, .65*s, '#dcd8d0', prof='stone', res=.35); W.box((x,y+.89*s,z), (.22*s,.2*s,.22*s), '#e8e4dc', 'stone'); W.box((x,y+.89*s,z+.112*s), (.12*s,.12*s,.01), '#ffdc90', 'glow'); W.add(lathe([(.26*s,0), (.24*s,.04*s), (.05*s,.16*s), (0,.2*s)], (x,y+1.0*s,z)), '#c8ccd0', 'stone', res=.4); W.block(x, z, .2*s); W.clear(x-.2,x+.2,z-.2,z+.2)
def rolls(W, x, y, z, n=5, r=.03, L=.42, cols=('#fffaf0','#f8b4c4','#a8d8f0','#ffe08a','#b8e0a8')):   # paper rolls standing in a pot
    for k in range(n): a = k*2.4; q = .045*math.sqrt(k); W.add([cap((x+math.cos(a)*q,y,z+math.sin(a)*q), (x+math.cos(a)*q*2.2,y+L*(.85+.15*(k%2)),z+math.sin(a)*q*1.6), r)], cols[k%len(cols)], res=.32)
def fan(W, x, y, z, r=.2, c='#f27a6a', c2='#fff4dc'):   # paper fan pinned on a wall
    V_ = [(x,y,z+.02)]; F_ = []
    for i in range(13): a = math.radians(12+13*i); V_.append((x+math.cos(a)*r,y+math.sin(a)*r,z+(.02 if i%2 else .04)))
    for i in range(12): F_.append((0,i+1,i+2))
    W.mesh(V_, F_, lambda P, n: mix(c, c2, ss(np.hypot(P[:,0]-W.x0-x,P[:,1]-y)/r, .0, .9)), 'trim', bake=False, flip_to=(0,0,1))
def cone_hat(W, x, y, z, r=.2): W.add([cyl((x,y,z), (x,y,z+.13), r, .004)], lambda P, n: mix('#f4dca0', '#d8b070', (np.sin(np.hypot(P[:,0]-x,P[:,1]-y)*130) > .3)*.6), res=.42)
def star5(W, x, y, z, r=.2, c='#f0604c'): W.add(extr([(math.sin(k*math.pi/5)*(r if k%2==0 else r*.42), math.cos(k*math.pi/5)*(r if k%2==0 else r*.42)) for k in range(10)], .04, (x,y,z)), c, res=.4); W.add(ring((x,y,z), r*1.08, .008, axis='z', n=18), '#f6c65a', res=.24); W.add([ell((x,y,z+.03), r*.2,r*.2,.012)], '#ffe28a', res=.36)
def crane(W, x, y, z, c='#ffffff', s=1.0, yaw=20):   # folded paper bird on a thread
    a = math.radians(yaw); f = lambda p: (x+(p[0]*math.cos(a))*s, y+p[1]*s, z+(p[2]+p[0]*math.sin(a))*s); V_ = [f(p) for p in ((0,0,0),(-.1,.07,0),(.1,.06,0),(.0,.02,.05),(.0,.02,-.05),(-.02,.12,.12),(-.02,.12,-.12),(.13,.03,0))]
    W._two(V_, [(0,3,1),(0,1,4),(0,2,3),(0,4,2),(3,5,1),(4,1,6),(2,7,0)], c); W.add([cap((x,y+.03*s,z), (x,y+.5,z), .003)], '#c8b8a0', res=.2)
def slips(W, L_):   # many rolled bundles of bamboo slips seen from the end: [(x, y, z_front, r, colour)] as one light mesh
    V_, F_, C_ = [], [], []; N = 7
    for (x, y, z, r, c) in L_:
        R_ = [(r,-.2,c), (r,0,c), (r*.72,.004,c), (r*.7,.004,'#a87848'), (r*.44,.004,'#a87848'), (r*.42,.008,c), (r*.12,.008,c)]; b = len(V_)
        for q, dz, cc in R_:
            for i in range(N): a = 6.2832*i/N; V_.append((x+math.cos(a)*q, y+math.sin(a)*q, z+dz)); C_.append(hexrgb(cc))
        for j in (0,1,3,5):
            for i in range(N): i2 = (i+1) % N; F_.append((b+j*N+i, b+j*N+i2, b+(j+1)*N+i2, b+(j+1)*N+i))
    W.mesh(V_, F_, lambda P, n: np.array(C_), 'prop', bake=False, smooth_=True, flip_to=None)
def net(W, P, nx, ny, c='#4f94a0', w=.007):   # knotted net: P = rows of points, drawn as thin flat strips
    V_, F_ = [], []
    def seg(a, b): d = np.array(b)-np.array(a); n = np.array([-d[1], d[0], 0]); n = n/max(1e-6, np.linalg.norm(n))*w; o = len(V_); V_.extend([tuple(np.array(a)-n), tuple(np.array(b)-n), tuple(np.array(b)+n), tuple(np.array(a)+n)]); F_.append((o,o+1,o+2,o+3))
    for j in range(ny):
        for i in range(nx):
            if i+1 < nx: seg(P[j*nx+i], P[j*nx+i+1])
            if j+1 < ny: seg(P[j*nx+i], P[(j+1)*nx+i])
    W._two(V_, F_, c)
