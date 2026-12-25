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
