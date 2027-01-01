"""lighter versions of a few worldlib plants, so three rich zones stay under the world.glb size limit"""
from worldlib import *
def cyp(W, x, z, s=1.0, c=('#2f7264', '#86b878')):
    zs, W.zn = W.zn, 'all'; W.add([ell((x, 1.55*s, z), .36*s, 1.5*s, .36*s), ell((x+.05*s, .95*s, z+.04*s), .4*s, .8*s, .38*s)], lambda P, n: mix(c[0], c[1], ss(n[:,0]*.5+n[:,1]*.6+nz3(P,5)*.8, -.5, .9)), 'foliage', res=.36, bake=False); W.cyl((x, -.05, z), .07*s, .3*s, '#7a5c5c', prof='wood', res=.2); W.zn = zs; W.clear(x-.3*s, x+.3*s, z-.3*s, z+.3*s)
    if z > -3: W.block(x, z, .3*s)
def shr(W, x, z, s=.4, fl=None, c=('#3f9454', '#a8dc62'), n=7):
    r = W.rs; y = W.h(W.x0+x, z)
    for k in range(3): W.add(ell((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s), lambda P, nn: mix(c[0], c[1], ss(nn[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.3)
    if fl:
        n = 12; bloom(W, [(x+math.cos(a)*q*s, y+(.45+.5*math.sin(a)*q+.12)*s, z+.45*s*r.uniform(.6, 1)) for a, q in ((math.pi*(k+.5)/n, r.uniform(.35, .97)) for k in range(n))], .07*s+.016, fl)
def pt(W, x, z, r=.2, h=.3, col='#4a88a6', fl=None, plant='#64b84a', y=None, dark='#3f9454'):
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.65,0), (r,h*.85), (r*1.1,h*.86), (r*1.1,h), (r*.88,h), (0,h*.9)], (x,y,z)), col, res=.32)
    for k in range(4): a = k*1.57+.5; W.add(ell((x+math.cos(a)*r*.5, y+h+r*(.55+.25*(k%2)), z+math.sin(a)*r*.5), r*.68), lambda P, n: mix(dark, plant, ss(n[:,1], -.3, .8)), 'foliage', res=.28)
    if fl:
        bloom(W, [(x+math.cos(k*.7)*r*.85, y+h+r*(.75+.5*((k*2)%3)/2), z+math.sin(k*.7)*r*.7+.04) for k in range(9)], .046, fl)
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
# ── set pieces used by chapters 17–20
def glob(W, x, y, z, r=.05, c0='#f27a9a', c1='#ffd8e0', res=.2):   # one rose: a painted ball with a darker heart
    W.add(ell((x,y,z), r, r*.86, r*.9), lambda P, n: mix(c1, c0, ss(np.sin(np.hypot(P[:,0]-x, P[:,1]-y)/r*7.5), -.5, .6)*.8+.15), 'prop', res=res)
def leafy(W, pts, r, c=('#3f9454', '#a8dc62'), res=.36):
    W.add([ell(p, r*q, r*.8*q, r*.8*q) for p, q in ((p, 1 if len(p) == 3 else 1) for p in pts)], lambda P, n: mix(c[0], c[1], ss(n[:,1]+nz3(P, 6)*.7, -.45, .9)), 'foliage', res=res)
def rosebush(W, x, z, s=.42, cols=('#f0688c',), n=9):
    r = W.rs; y = W.h(W.x0+x, z); leafy(W, [(x-.42*s,y+.4*s,z), (x+.42*s,y+.42*s,z), (x,y+.72*s,z-.05*s), (x+.05*s,y+.36*s,z+.24*s)], .6*s)
    for k in range(n): a = math.pi*(k+.3)/n; q = r.uniform(.35, 1); c = cols[k % len(cols)]; glob(W, x+math.cos(a)*q*.92*s, y+(.35+.9*math.sin(a)*q)*s, z+.5*s*r.uniform(.75, 1.05), .1*s+.012, c)
    W.clear(x-.8*s, x+.8*s, z-.4*s, z+.45*s); W.block(x, z, .75*s, .4*s)
def lattice(W, x0, x1, y0, y1, z, col='#fffaf0', s=.3):
    w, h = x1-x0, y1-y0; V_, F_ = [], []
    def seg(a, b):
        dx, dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dy); nx, ny = -dy/L*.017, dx/L*.017; k = len(V_); V_.extend([(a[0]+nx,a[1]+ny,z), (a[0]-nx,a[1]-ny,z), (b[0]-nx,b[1]-ny,z), (b[0]+nx,b[1]+ny,z)]); F_.append((k,k+1,k+2,k+3))
    for t in np.arange(-h+s/2, w, s):
        a = (x0+max(0,t), y0+max(0,-t)); m = min(w-max(0,t), h-max(0,-t)); seg(a, (a[0]+m, a[1]+m)); a2 = (x1-max(0,t), y0+max(0,-t)); seg(a2, (a2[0]-m, a2[1]+m))
    W.mesh(V_, F_, col, 'trim', flip_to=(0,0,1)); [W.box(c, d, col, 'trim') for c, d in (((x0,(y0+y1)/2,z), (.06,h,.06)), ((x1,(y0+y1)/2,z), (.06,h,.06)), (((x0+x1)/2,y1,z), (w,.06,.06)), (((x0+x1)/2,y0,z), (w,.06,.06)))]
def stove(W, x, z, col='#4a86a0', top='#5a6c84', pipe=2.2, w=.95):   # iron kitchen range against the back wall (z = its centre)
    y = W._floor(x, z); d = .56; W.box((x,y+.43,z), (w,.62,d), col); W.box((x,y+.77,z), (w+.08,.07,d+.06), top); [W.box((x+q*(w/2-.09),y+.06,z+.18), (.08,.13,.08), top) for q in (-1,1)]
    W.box((x-.12*w,y+.44,z+d/2+.012), (w*.56,.4,.03), '#7cb4c8', 'trim'); W.box((x-.12*w,y+.6,z+d/2+.04), (w*.4,.03,.04), '#f0d79a', 'trim'); W.box((x+.32*w,y+.52,z+d/2+.012), (w*.22,.2,.03), '#f2a45c', 'trim'); [W.ball((x+q,y+.7,z+d/2+.02), .022, '#f0d79a', res=.25) for q in (-.3*w,-.1*w,.1*w,.3*w)]
    W.cyl((x+.28*w,y+.8,z-.14), .075, pipe-y-.8, top, res=.4); W.cyl((x-.22*w,y+.805,z+.04), .15, .15, '#e88a6a', res=.45); W.cyl((x-.22*w,y+.955,z+.04), .155, .025, '#f7c39c', res=.45); W.ball((x-.22*w,y+1.0,z+.04), .026, '#5a6c84', res=.3)
    W.clear(x-w/2, x+w/2, z-d/2, z+d/2); W.block(x, z, w/2+.03, d/2+.03)
def counter(W, x, z, w=1.6, h=.78, col='#8cc0cc', top='#fffaf0', d=.52, doors=3, knob='#f0c050', sink=True):
    y = W._floor(x, z); W.box((x,y+h/2,z), (w,h-.04,d), col); W.box((x,y+h,z), (w+.06,.06,d+.06), top)
    for k in range(doors): W.box((x-w/2+w*(k+.5)/doors,y+h*.46,z+d/2+.01), (w/doors-.06,h*.72,.02), lambda P, n: np.tile(mix(col, '#ffffff', .35), (len(P), 1)), 'trim'); W.ball((x-w/2+w*(k+.8)/doors,y+h*.55,z+d/2+.03), .02, knob, res=.25)
    if sink: W.box((x,y+h+.035,z+.02), (.5,.02,.34), '#7ab4cc', 'trim'); W.add([cap((x,y+h,z-.2), (x,y+h+.26,z-.2), .02), cap((x,y+h+.26,z-.2), (x,y+h+.22,z-.04), .018)], '#8aa4bc', res=.35)
    W.clear(x-w/2, x+w/2, z-d/2, z+d/2); W.block(x, z, w/2, d/2); return y+h+.03
def paneroof(W, x, z, w, d, wh, rh, col='#5a9cb4', glass=('#a8d8ea', '#e8f8f4')):   # small glasshouse, gable to the camera
    x0, x1 = x-w/2, x+w/2; g = grad(glass[0], glass[1], 0, rh)
    W.mesh([(x0,0,z),(x1,0,z),(x1,wh,z),(x,rh,z),(x0,wh,z)], [(0,1,2,3,4)], g, 'trim', flip_to=(0,0,1)); W.box((x,.16,z-d/2), (w+.08,.32,d+.08), '#e6dcc8', 'stone')
    for s, X in ((-1,x0),(1,x1)): W.mesh([(X,0,z),(X,0,z-d),(X,wh,z-d),(X,wh,z)], [(0,1,2,3)], g, 'trim', flip_to=(s,0,0)); W.mesh([(X,wh,z),(X,wh,z-d),(x,rh,z-d),(x,rh,z)], [(0,1,2,3)], g, 'trim', flip_to=(s*.7,.7,0)); [W.add(cyl((X,wh,z-d*k/4),(x,rh,z-d*k/4),.035), col, 'trim', res=.18) for k in range(5)]; W.add(cyl((X,0,z),(X,wh,z),.045), col, 'trim', res=.18)
    [W.box((x0+w*k/4,(wh+(rh-wh)*(1-abs(k-2)/2))/2,z+.02), (.045,wh+(rh-wh)*(1-abs(k-2)/2),.04), col, 'trim') for k in range(1,4)]; W.box((x,wh,z+.03), (w,.06,.05), col, 'trim'); W.box((x,wh*.5,z+.03), (w,.04,.05), col, 'trim'); W.box((x,rh,z-d/2), (.1,.1,d+.1), col, 'trim'); W.clear(x0,x1,z-d,z+.1); W.block(x, z-d/2, w/2+.05, d/2+.05)
def bale(W, x, z, y=None, s=.5, col='#fbf6ea', strap='#b88a5e', yaw=0):   # pressed cotton
    y = W._floor(x, z) if y is None else y; W.add([box((0,s*.36,0), s*.62, s*.35, s*.42, .07)], lambda P, n: mix('#e8dcc4', col, ss(n[:,1]+nz3(P, 9)*.5, -.7, .5)), at=(x,y,z), yaw=yaw, res=.5); W.add([box((q*s*.36,s*.36,0), .02, s*.365, s*.435, .012) for q in (-1,0,1)], strap, at=(x,y,z), yaw=yaw)
    [W.ball((x+(k-1)*s*.38, y+s*.7, z+.1*s*(k%2)), s*.13, '#fffdf6', sy=.7, res=.25) for k in range(3)]
    if y < .3: W.block(x, z, s*.62, s*.42); W.clear(x-s*.62, x+s*.62, z-s*.42, z+s*.42)
def truck(W, x, z, col='#4f94ac', box_='#f2dcae', s=1.0, flip=1):   # small round 1920s delivery van, own design
    X = lambda q: x+q*flip*s; W.box((X(-.28),.72*s,z), (1.15*s,.72*s,.66*s), box_, 'wood'); W.box((X(-.28),1.1*s,z), (1.25*s,.07,.74*s), col, 'trim'); W.box((X(-.28),.72*s,z+.335*s), (.95*s,.5*s,.02), '#fff6e0', 'trim'); W.add([ell((X(-.28),.75*s,z+.35*s), .11*s,.1*s,.015), ], '#f29eb6', res=.4)
    W.add([box((X(.52),.7*s,z), .26*s,.34*s,.3*s,.07)], col, res=.5); W.box((X(.54),.86*s,z+.305*s), (.34*s,.26*s,.02), '#dff4fa', 'trim'); W.add([box((X(.98),.5*s,z), .27*s,.19*s,.25*s,.08)], col, res=.5); W.box((X(.3),.33*s,z), (1.9*s,.08,.5*s), '#4a5c78'); W.ball((X(1.22),.54*s,z+.18*s), .07*s, '#ffe49a', res=.35)
    for q in (-.5, .85): W.add([cyl((X(q),.24*s,z+.27*s), (X(q),.24*s,z+.37*s), .24*s)], '#56607a', res=.55); W.add([cyl((X(q),.24*s,z+.36*s), (X(q),.24*s,z+.385*s), .14*s)], '#fff0d0', res=.5); W.add([ell((X(q),.38*s,z+.29*s), .3*s,.13*s,.12*s)], col, res=.4)
    W.block(x, z, 1.1*s, .42*s); W.clear(x-1.2*s, x+1.3*s, z-.45*s, z+.45*s)
def dish(W, x, y, z, r=.09, col='#fffaf0', rim='#5fa4c8'): W.add(lathe([(0,0),(r*.6,0),(r,r*.22),(r*.95,r*.26),(r*.55,r*.08),(0,r*.08)],(x,y,z)), lambda P, n: mix(col, rim, ss(np.hypot(P[:,0]-x,P[:,2]-z), r*.8, r*.86)), res=.42)
def rug2(W, x, z, w=1.8, d=1.0, c0='#e88a7a', c1='#fff2dc', c2='#5a9cb4', y=None):   # W.rug paints its pattern only in the zone at x = 0; this one works in every zone
    y = (W._floor(x, z) if y is None else y)+.014; X = W.x0+x; nx, nz = 18, 8
    V_ = [(x-w/2+w*i/nx, y, z-d/2+d*j/nz) for j in range(nz+1) for i in range(nx+1)]; F_ = [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)]
    def col(P, n):
        u, v = np.abs(P[:,0]-X)/(w/2), np.abs(P[:,2]-z)/(d/2); m = np.maximum(u, v); q = ((np.round((P[:,0]-X)/(w/nx))+np.round((P[:,2]-z)/(d/nz))) % 2 == 0)
        return np.where((m > .93)[:,None], hexrgb(c1), np.where((m > .72)[:,None], hexrgb(c2), np.where(q[:,None], mix(c0, c1, np.array([.45]))[0], hexrgb(c0))))
    W.mesh(V_, F_, col, flip_to=(0,1,0)); [W.box((x+a*w/2, y-.006, z+b*d/2), (.02 if a else w, .014, .02 if b else d), c1, 'prop') for a, b in ((1,0),(-1,0),(0,1),(0,-1))]
def arch(W, x, z, w, h, col='#7fb0d4', frame='#fffaf0', d=.05, prof='trim', glow=False):   # arched window / opening on a wall plane z (x centre, stands on y0 = h[0], height h[1])
    y0, hh = h; r = w/2; pts = [(x-r,y0), (x+r,y0)]+[(x+r*math.cos(t), y0+hh-r+r*math.sin(t)) for t in np.linspace(0, math.pi, 11)]
    big = [(x+(p[0]-x)*(1+.16/w*1.0), y0-.05+(p[1]-y0)*(1+.1/hh)) for p in pts]
    W.mesh([(p[0],p[1],z+d*.5) for p in big], [tuple(range(len(big)))], frame, 'trim', flip_to=(0,0,1)); W.mesh([(p[0],p[1],z+d) for p in pts], [tuple(range(len(pts)))], col, prof, flip_to=(0,0,1))
    if glow: W.mesh([(p[0],p[1],z+d*1.3) for p in pts], [tuple(range(len(pts)))], grad('#ffc870', '#fff0c0', y0, y0+hh), 'glow', flip_to=(0,0,1), bake=False)
def baluster(W, x0, x1, z, y=.05, h=.62, col='#f4ead6', step=.26):
    n = int((x1-x0)/step); [W.add(lathe([(.045,0),(.05,.05),(.03,.1),(.055,h*.4),(.028,h*.72),(.045,h*.86),(0,h*.86)], (x0+(k+.5)*(x1-x0)/n,y,z)), col, 'stone', res=.24) for k in range(n)]
    W.box(((x0+x1)/2,y+h*.9,z), (x1-x0,.09,.16), col, 'stone'); W.box(((x0+x1)/2,y+.02,z), (x1-x0,.07,.16), col, 'stone')
    for x in (x0, x1): W.box((x,y+h*.52,z), (.2,h*1.08,.2), col, 'stone'); W.ball((x,y+h*1.2,z), .1, col, res=.35, bake=False)
    W.block((x0+x1)/2, z, (x1-x0)/2, .1)
def bigship(W, x, z, y=-.2, s=1.0, hull='#a8644c', flag='#e88a5a', sail='#fff6e4'):   # little merchant ship side-on, three sails
    V_ = [(-1.5,.55),(-1.35,.12),(-1.0,-.05),(1.0,-.05),(1.35,.15),(1.6,.62),(1.0,.5),(-1.0,.42)]; P_ = [(p[0]*s,p[1]*s) for p in V_]
    W.add(extr(P_, .7*s, (x,y,z)), lambda P, n: mix('#6a4454', hull, ss(P[:,1], y, y+.45*s)), 'wood', res=.6); W.box((x,y+.4*s,z+.36*s), (2.3*s,.06*s,.02), '#f4d08a', 'trim'); W.box((x-1.15*s,y+.68*s,z), (.6*s,.34*s,.62*s), hull, 'wood'); W.box((x-1.15*s,y+.7*s,z+.32*s), (.4*s,.14*s,.02), '#8cc4dc', 'trim')
    for mx, h, w in ((-.55,2.1,.95), (.45,2.4,1.1)):
        W.add(cyl((x+mx*s,y+.3*s,z), (x+mx*s,y+(.3+h)*s,z), .035*s), DARK, 'wood', res=.2)
        for a, b, q in ((.45,.62*h,1.0), (.66*h,.97*h,.72)):
            VV = []; m = 6
            for j in range(5):
                t = j/4
                for i in range(m+1): u = i/m-.5; VV.append((x+mx*s+u*w*q*s*(1-.12*t), y+(.3+a+(b-a)*t)*s, z+(.08+.2*math.cos(u*math.pi)*math.sin(t*math.pi))*s))
            W.mesh(VV, [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(4) for i in range(m)], lambda P, n: mix('#e4d4c4', sail, ss(n[:,2]+n[:,1]*.4, .3, 1)), 'trim', flip_to=(0,0,1), smooth_=True, bake=False)
        W.mesh([(x+mx*s,y+(.28+h)*s,z), (x+mx*s+.42*s,y+(.34+h)*s,z), (x+mx*s,y+(.44+h)*s,z)], [(0,1,2)], flag, 'trim', flip_to=(0,0,1), bake=False)
def millbody(W, x, z, s=1.0, col='#f4e2c4', cap_='#4f8a94', y=-.1):   # windmill tower; the sails are a turning prop (or static=True)
    W.add(lathe([(1.0*s,0),(.95*s,.5*s),(.7*s,2.6*s),(.66*s,2.7*s),(0,2.7*s)], (x,y,z), n=20), col, 'architecture', 'plaster', res=.6); W.add(lathe([(1.3*s,0),(1.3*s,.1*s),(0,.1*s)], (x,y+.95*s,z), n=20), DARK, 'wood', res=.6); W.add(ell((x,y+2.75*s,z), .72*s,.62*s,.72*s), cap_, 'roof', res=.5)
    W.box((x,y+.55*s,z+.96*s), (.5*s,.9*s,.1), '#c8604c', 'trim'); [W.box((x,y+h*s,z+.88*s-.1*h*s*.5), (.26*s,.3*s,.12), '#7fb0d4', 'trim') for h in (1.5,2.15)]; W.add(cyl((x,y+2.8*s,z+.4*s), (x,y+2.8*s,z+.98*s), .1*s), DARK, 'wood', res=.4); W.clear(x-1.2*s, x+1.2*s, z-1.2*s, z+1.2*s)
def oliveT(W, x, z, s=1.0): W.tree(x, z, s, 'round')
def cushion(W, x, y, z, col, r=.2): W.add(ell((x,y+.07,z), r,.075,r*.85), lambda P, n: mix(col, '#fff4e4', ss(np.sin(np.arctan2(P[:,2]-z,P[:,0]-x-W.x0*0)*8), .75, .95)*.5), res=.42)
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
def frameset(W, x, y, z, w, h, kind='portrait', frame='#c89a62', bg='#e8dccc'):   # framed old photographs, soft grey-brown figures
    W.box((x,y,z+.015), (w,h,.03), frame); W.box((x,y,z+.028), (w*.8,h*.8,.012), bg, 'trim'); q = z+.038; E = lambda cx, cy, rx, ry, c: W.add(ell((x+cx*w, y+cy*h, q), rx*w, ry*h, .007), c, res=.34)
    if kind == 'portrait': E(0,-.2,.24,.18,'#8a7c88'); E(0,.08,.13,.14,'#c8b4a8'); E(0,.17,.14,.07,'#6a5c70')
    elif kind == 'tower': [W.box((x+dx*w,y+dy*h,q), (a*w,b*h,.008), c, 'trim') for dx,dy,a,b,c in ((-.2,-.05,.16,.6,'#8a7c88'),(.12,-.2,.4,.3,'#a894a0'))]
    else: E(-.12,-.18,.3,.16,'#a894a0'); E(.16,-.14,.24,.22,'#8a7c88'); E(.2,.2,.08,.09,'#fff4dc')
def gazebo(W, x, z, r=1.25, h=1.95, roof_='#5f94b8', post='#fffaf0', n=8):   # round open pavilion with a pointed roof
    W.add(cyl((x,0,z), (x,.12,z), r+.12, n=24), '#e8dccc', 'stone', res=.8); W.deck(x-r, x+r, z-r, z+r, .12); P_ = [(x+math.cos(a)*r, z+math.sin(a)*r) for a in np.linspace(math.pi/n, 2*math.pi+math.pi/n, n+1)[:-1]]
    for i, (px, pz) in enumerate(P_):
        W.box((px,h/2+.1,pz), (.1,h,.1), post, 'trim'); W.block(px, pz, .08); a, b = P_[i], P_[(i+1)%n]; m = ((a[0]+b[0])/2, (a[1]+b[1])/2)
        W.add(cyl((a[0],h+.04,a[1]), (b[0],h+.04,b[1]), .055), post, 'trim', res=.2)
        if m[1] < z+r*.55:
            for yy in (.34, .72): W.add(cyl((a[0],yy,a[1]), (b[0],yy,b[1]), .028), post, 'trim', res=.18)
            [W.box((a[0]+(b[0]-a[0])*t,.5,a[1]+(b[1]-a[1])*t), (.035,.42,.035), post, 'trim') for t in (.2,.4,.6,.8)]
    rr = r+.32; V_ = [(x,h+1.05,z)]+[(x+math.cos(a)*rr, h+.05, z+math.sin(a)*rr) for a in np.linspace(math.pi/n, 2*math.pi+math.pi/n, n+1)[:-1]]
    for i in range(n): c = roof_ if i % 2 else '#7fb0cc'; W.mesh([V_[0], V_[1+i], V_[1+(i+1)%n]], [(0,1,2)], c, 'roofo', flip_to=(V_[1+i][0]-x, 1, V_[1+i][2]-z)); W.mesh([(V_[0][0],V_[0][1]-.05,V_[0][2]), (V_[1+i][0],V_[1+i][1]-.03,V_[1+i][2]), (V_[1+(i+1)%n][0],V_[1+(i+1)%n][1]-.03,V_[1+(i+1)%n][2])], [(0,1,2)], '#e8dcc8', 'trim', flip_to=(0,-1,0), bake=False)
    W.ball((x,h+1.1,z), .09, '#f0c050', res=.4); W.clear(x-r, x+r, z-r, z+r)
def archbridge(W, x0, x1, z, w=.9, rise=.5, col='#e6dcd0', y=.02, n=9):   # small stone bridge along x
    A_ = [(x0+(x1-x0)*t, y+rise*math.sin(math.pi*t)) for t in np.linspace(0, 1, n)]; cx, L = (x0+x1)/2, (x1-x0)
    lo = lambda q: -.4+(rise+.12)*max(0, 1-((q-cx)/(L*.32))**2)**.5 if abs(q-cx) < L*.32 else -.4
    for a, b in zip(A_[:-1], A_[1:]):
        W.mesh([(a[0],a[1],z+w/2), (b[0],b[1],z+w/2), (b[0],b[1],z-w/2), (a[0],a[1],z-w/2)], [(0,1,2,3)], '#ffffff', 'stone', 'paving', flip_to=(0,1,0)); W.mesh([(a[0],lo(a[0]),z+w/2+.01), (b[0],lo(b[0]),z+w/2+.01), (b[0],b[1]+.03,z+w/2+.01), (a[0],a[1]+.03,z+w/2+.01)], [(0,1,2,3)], col, 'stone', 'stonewall', flip_to=(0,0,1))
        for s in (1, -1): W.mesh([(a[0],a[1],z+s*w/2+.02), (b[0],b[1],z+s*w/2+.02), (b[0],b[1]+.3,z+s*w/2+.02), (a[0],a[1]+.3,z+s*w/2+.02)], [(0,1,2,3)], col, 'stone', 'stonewall', flip_to=(0,0,1)); W.add(cyl((a[0],a[1]+.32,z+s*w/2), (b[0],b[1]+.32,z+s*w/2), .07), '#fff6ea', 'stone', res=.2)
def hen(W, x, z, yaw=0, col='#fff6ea', s=1.0): W.add([ell((0,.15*s,0), .13*s,.1*s,.09*s), ball((.1*s,.26*s,0), .055*s), ell((-.13*s,.22*s,0), .05*s,.08*s,.03*s,(0,0,24))], col, at=(x,W._floor(x,z),z), yaw=yaw, res=.42); W.add([ell((.1*s,.325*s,0), .035*s,.03*s,.012*s), ell((.13*s,.215*s,0), .014*s,.026*s,.014*s)], '#e8604c', at=(x,W._floor(x,z),z), yaw=yaw, res=.3); W.add([cap((.15*s,.26*s,0), (.185*s,.25*s,0), .014*s,.004*s)]+[cap((q*s,.0,.03*s*(-1 if q else 1)), (q*s,.09*s,.03*s*(-1 if q else 1)), .009*s) for q in (0,.03)], '#f0a84c', at=(x,W._floor(x,z),z), yaw=yaw, res=.25)

COST = {}
def track(W):   # tris per source line of world.py (LIST=1): find what is heavy
    import traceback; k0 = W._keep
    def keep(ob, *a, **k):
        f = [q for q in traceback.extract_stack() if q.filename.endswith('world.py') and '/ch' in q.filename]; q = f[0] if f else None
        m = ob.data; key = (q.lineno, (q.line or '')[:50]) if q else (0, '?'); COST[key] = COST.get(key, 0)+sum(len(p.vertices)-2 for p in m.polygons); return k0(ob, *a, **k)
    W._keep = keep
def report(): print('\n'.join(f'COST {v:6d} L{k[0]} {k[1]}' for k, v in sorted(COST.items(), key=lambda t: -t[1])[:45]))
def dots(W, pts, r, col, prof='prop'):   # little 8-sided beads (8 tris each): blossoms, studs, buttons
    V_, F_ = [], []
    for (x, y, z) in pts:
        b = len(V_); V_ += [(x+r,y,z), (x-r,y,z), (x,y+r,z), (x,y-r,z), (x,y,z+r), (x,y,z-r)]; F_ += [(b+q[0], b+q[1], b+q[2]) for q in ((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]
    W.mesh(V_, F_, col, prof, smooth_=True, bake=False)
def bloom(W, pts, r, col, prof='prop'):   # little five-petal blossoms that face the camera (10 tris each)
    V_, F_, C_ = [], [], []; k = 0
    for (x, y, z) in pts:
        k += 1; b = len(V_); C_.append((W.x0+x, y, z+r*.45)); V_.append((x, y, z+r*.45)); a0 = k*1.9
        for i in range(10): q = r*(1.18 if i % 2 else .66); a = a0+i*math.pi/5; V_.append((x+math.cos(a)*q, y+math.sin(a)*q*.94, z+(-.1*r if i % 2 else .2*r)-math.sin(a)*q*.3))
        F_ += [(b, b+1+i, b+1+(i+1)%10) for i in range(10)]
    C_ = np.array(C_)
    def paint(P, n): return np.where((np.linalg.norm(P[:,None,:]-C_[None], axis=2).min(1) < r*.12)[:,None], hexrgb('#ffdf7a' if col != '#ffd85a' else '#f0a040'), hexrgb(col))
    W.mesh(V_, F_, paint, prof, smooth_=True, bake=False, flip_to=(0,0,1))
# ── small set pieces of chapters 10–12
def climb(W, pts, r=.13, fl='#f07aa8', c=('#3f8f54', '#a0d468'), n=3, jit=.05):   # climbing plant along a line: leaf balls and beads of blossom
    q = W.rs; pts = [p for a, b in zip(pts[:-1], pts[1:]) for p in ((a, tuple((a[i]+b[i])/2 for i in range(3))) if math.dist(a, b) < .5 else (a,))]+[pts[-1]]; W.add([ell((x+q.uniform(-jit,jit), y+q.uniform(-jit,jit), z+q.uniform(0,.03)), r*q.uniform(.8,1.2), r*q.uniform(.65,.95), r*.7) for x, y, z in pts], lambda P, m: mix(c[0], c[1], ss(m[:,1]+nz3(P, 7)*.7, -.45, .9)), 'foliage', res=.19, bake=False)
    if fl: bloom(W, [(x+q.uniform(-1,1)*r*.95, y+q.uniform(-.8,.8)*r, z+r*q.uniform(.6,.85)) for x, y, z in pts for _ in range(n)], .032, fl)
def line(a, b, n): return [tuple(a[i]+(b[i]-a[i])*t for i in range(3)) for t in np.linspace(0, 1, n)]
def basket(W, x, z, r=.17, h=.2, col='#d8a868', fill=None, y=None, fr=.045, n=9):   # woven basket, filled with little balls
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.78,0), (r,h*.9), (r*1.06,h), (r*.9,h), (r*.86,h*.7), (0,h*.7)], (x,y,z)), lambda P, m: mix(col, '#a87448', ss(np.sin(P[:,1]*95)*np.sin(P[:,0]*60+P[:,2]*60), 0, .5)*.6), res=.42)
    if fill:
        for k in range(n): a = k*2.4; d = r*.72*math.sqrt((k+.3)/n); W.ball((x+math.cos(a)*d, y+h*.86+.02*(k%2)+fr*.5*(1-k/n), z+math.sin(a)*d), fr, fill if isinstance(fill, str) else fill[k % len(fill)], res=.26)
    if y < .3: W.block(x, z, r); W.clear(x-r, x+r, z-r, z+r)
def lemon(W, x, z, s=1.0, pot='#e08a64', fr='#ffd84a'):   # citrus tree in a terracotta pot
    y = W._floor(x, z); r = .2*s; W.add(lathe([(r*.68,0), (r,.26*s), (r*1.12,.27*s), (r*1.12,.32*s), (r*.9,.32*s), (0,.3*s)], (x,y,z)), pot, res=.4); W.cyl((x,y+.28*s,z), .028*s, .5*s, '#9a7458', prof='wood', res=.25)
    W.add([ell((x+a*s, y+b*s, z+c*s), .23*s,.21*s,.22*s) for a, b, c in ((-.12,.92,0), (.13,.9,.03), (0,1.12,-.02), (.02,.88,.12))], lambda P, m: mix('#3a8a58', '#a4d86c', ss(m[:,1]+nz3(P, 6)*.7, -.45, .9)), 'foliage', res=.34)
    for k in range(7): a = k*.95-.3; W.ball((x+math.cos(a)*.24*s, y+(.8+.38*((k*3)%5)/4)*s, z+(.13+.12*math.sin(k*2.1)**2)*s), .042*s, fr, res=.28)
    W.block(x, z, r*1.1); W.clear(x-r, x+r, z-r, z+r)
def lavrow(W, x0, x1, z, h=.34, col='#a98ae0', step=.13):   # lavender hedge: grey-green cushions with upright purple spikes
    n = max(2, int((x1-x0)/.3)); y = W.h(W.x0+(x0+x1)/2, z); W.add([ell((x0+(k+.5)*(x1-x0)/n, y+.1, z), .2,.14,.17) for k in range(n)], lambda P, m: mix('#5a8f74', '#b4cc98', ss(m[:,1], -.3, .9)), 'foliage', res=.28)
    V_, F_ = [], []; q = W.rs
    for k in range(int((x1-x0)/step)*2):
        x = x0+(k+.5)*step/2+q.uniform(-.02,.02); zz = z+q.uniform(-.1,.12); H = h*q.uniform(.85,1.15); w = .02; b = len(V_); lx = q.uniform(-.03,.03); V_ += [(x-w,y+H*.55,zz), (x+w,y+H*.55,zz), (x+w+lx,y+H*.9,zz), (x+lx,y+H*1.08,zz), (x-w+lx,y+H*.9,zz)]; F_.append((b,b+1,b+2,b+3,b+4))
    W._two(V_, F_, lambda P, m: mix('#8468c4', col, ss(P[:,1], y+h*.5, y+h))); W.clear(x0-.05, x1+.05, z-.2, z+.2)
def scroll(W, x, y, z, L=.22, r=.028, yaw=0, tie='#c8604c'): a = math.radians(yaw); d = (math.cos(a)*L/2, 0, -math.sin(a)*L/2); W.add([cap((x-d[0],y+r,z-d[2]), (x+d[0],y+r,z+d[2]), r)], '#fbf0d4', res=.35); W.add([cap((x-d[0]*.12,y+r,z-d[2]*.12), (x+d[0]*.12,y+r,z+d[2]*.12), r*1.12)], tie, res=.35)
def herbbed(W, x, z, w=1.2, d=.6, rows=2, cols=('#a98ae0','#fff0c8','#f29eb6'), wall='#efe2cc'):   # raised stone-edged bed with herbs
    y = W.h(W.x0+x, z); [W.box(c, s_, wall, 'stone', 'stonewall') for c, s_ in (((x,y+.09,z+d/2), (w,.2,.1)), ((x,y+.09,z-d/2), (w,.2,.1)), ((x-w/2,y+.09,z), (.1,.2,d+.1)), ((x+w/2,y+.09,z), (.1,.2,d+.1)))]; W.box((x,y+.07,z), (w-.08,.14,d-.08), '#a87c60', 'stone')
    n = max(2, int(w/.24)); P_ = [(x-w/2+(i+.5)*w/n, y+.2, z+(j+.5-rows/2)*d/rows*.8) for i in range(n) for j in range(rows)]; W.add([ell(p, .1,.09,.09) for p in P_], lambda P, m: mix('#4c9460', '#b0dc80', ss(m[:,1], -.3, .9)), 'foliage', res=.26)
    for k, p in enumerate(P_): bloom(W, [(p[0]+.05*math.cos(a*2.1+k), p[1]+.09, p[2]+.05*math.sin(a*2.1+k)+.02) for a in range(3)], .024, cols[k % len(cols)])
    W.block(x, z, w/2+.05, d/2+.05); W.clear(x-w/2, x+w/2, z-d/2, z+d/2)
def wheat(W, x0, x1, z0, z1, rows=6, step=.17, h=.62, c0='#d89a3c', c1='#ffe08a'):   # a golden field: fans of thin stalks with fat ears, drawn as flat triangles
    r = W.rs; V_, F_ = [], []
    for j in range(rows):
        z = z0+(z1-z0)*j/(rows-1); x = x0+r.uniform(0, step)
        while x < x1:
            y = W.h(W.x0+x, z); H = h*r.uniform(.85, 1.15); l = r.uniform(-.08, .08); b = len(V_); w = step*.62
            V_ += [(x-w, y+H*.62, z), (x-w*.25, y-.03, z), (x+w*.25, y-.03, z), (x+w, y+H*.62, z), (x+w*.5+l, y+H*1.02, z), (x+l, y+H*.72, z), (x-w*.5+l, y+H, z)]; F_ += [(b, b+1, b+5, b+6), (b+1, b+2, b+5), (b+2, b+3, b+4, b+5)]; x += step*r.uniform(.8, 1.2)
    W.mesh(V_, F_, lambda P, n: mix(c0, c1, ss((P[:,1])%9+nz3(P, 3)*.12, .1, h*.95)), 'foliage', bake=False, flip_to=(0,0,1)); W.clear(x0, x1, min(z0,z1)-.1, max(z0,z1)+.1)
def cuu(W, x, z, s=1.0, yaw=0):   # a woolly sheep
    y = W.h(W.x0+x, z); r = random.Random(int(x*7+z*3)); wool = [ell((0,.34,0), .24,.17,.17)]+[ball((r.uniform(-.2,.2), .34+r.uniform(-.05,.15), r.uniform(-.13,.13)), .085) for _ in range(12)]
    W.clay([(wool, lambda P, n: mix('#d8d8e4', '#fffdf6', ss(n[:,1]+nz3(P,14)*.4, -.6,.6))), ([ell((.3,.42,0), .1,.075,.07,(0,0,-22))]+[ell((.25,.45,q*.085), .02,.025,.05) for q in (-1,1)]+[cap((a*.13,.2,b*.08),(a*.13,.02,b*.08),.03) for a in (-1,1) for b in (-1,1)], '#5c5468')], (x,y,z), yaw, s, voxel=.024, tris=420); W.block(x, z, .24*s)
def bike(W, x, y, z, s=1.0, col='#e8604c', yaw=0, tilt=0):   # old safety bicycle, seen from the side
    T = lambda p: (x+(p[0]*math.cos(math.radians(yaw)))*s, y+p[1]*s, z+(-p[0]*math.sin(math.radians(yaw))+(p[2] if len(p) > 2 else 0))*s)
    for cx in (-.36, .36): W.add(tube([T((cx+.25*math.cos(t), .26+.25*math.sin(t))) for t in np.linspace(0, 2*math.pi, 17)], .017*s), '#5a5470', res=.24); W.add([cap(T((cx,.26)), T((cx+.24*math.cos(t), .26+.24*math.sin(t))), .005*s) for t in np.linspace(0, 6.283, 8, endpoint=False)], '#e4ecf2', res=.18); W.add(ball(T((cx,.26)), .026*s), '#f0c45c', res=.3)
    A_, B_, C_, D_, E_ = (-.36,.26), (-.04,.24), (-.16,.6), (.24,.62), (.36,.26); W.add([cap(T(p), T(q), .016*s) for p, q in ((A_,B_), (A_,C_), (B_,C_), (C_,D_), (B_,D_), (D_,E_))]+[cap(T(D_), T((.21,.76)), .013*s), cap(T((.21,.76,-.13)), T((.21,.76,.13)), .012*s), cap(T((.21,.76,.13)), T((.13,.74,.13)), .013*s)], col, res=.3); W.add(ell(T((-.17,.67)), .09*s, .026*s, .05*s), '#8a5a48', res=.35); W.add(tube([T((-.04+.075*math.cos(t), .24+.075*math.sin(t), .02)) for t in np.linspace(0, 6.283, 9)], .008*s), '#f0c45c', res=.2)

def lotusf(W, x, y, z, c='#f29ec0', r=.07): W.add([ell((x+math.cos(a)*r*.5, y+r*.5, z+math.sin(a)*r*.5), r*.32, r*.75, r*.32, (math.sin(a)*-30, 0, -math.cos(a)*30)) for a in (0,1.05,2.1,3.14,4.2,5.2)]+[ell((x,y+r*.6,z), r*.3,r*.7,r*.3)], c, res=.28); W.add(ell((x,y+.004,z), r*1.7,.006,r*1.5), '#5fae5c', 'foliage', res=.4)

def bulbline(W, p0, p1, n=8, sag=.22, cols=('#ff8c78','#ffe07a','#8cd8e8','#a8e08c')):
    q = [(p0[0]+(p1[0]-p0[0])*t, p0[1]+(p1[1]-p0[1])*t-sag*math.sin(math.pi*t), p0[2]+(p1[2]-p0[2])*t) for t in np.linspace(0, 1, n+1)]; W.add(tube(q, .008), '#4c5a78', res=.2)
    for k, a in enumerate(q[1:-1]): c = cols[k%len(cols)]; W.add(ell((a[0],a[1]-.05,a[2]), .038,.05,.038), c, res=.24); W.add(ell((a[0],a[1]-.05,a[2]), .044,.056,.044), c, 'glow', res=.24)

def gaslamp(W, x, y, z, s=1.0): W.add([cap((x,y+.34*s,z), (x,y+.12*s,z), .011*s), cap((x-.12*s,y+.12*s,z), (x+.12*s,y+.12*s,z), .011*s)], '#d8a850', res=.3); [W.add(ell((x+q*.12*s,y+.04*s,z), .05*s,.06*s,.05*s), '#fff0c4', res=.4) for q in (-1,1)]; [W.add(ell((x+q*.12*s,y+.04*s,z), .054*s,.064*s,.054*s), '#ffe2a0', 'glow', res=.3) for q in (-1,1)]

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

def tex_hex(a): return '#%02x%02x%02x' % tuple(int(max(0, min(1, v))*255) for v in a)

def curls(W, n, x0, x1, z0, z1, y, col='#f8e0ae', r=.04):   # wood shavings: small curled ribbons
    R_ = W.rs; V_, F_ = [], []
    for k in range(n):
        x, z, yaw, a0 = R_.uniform(x0,x1), R_.uniform(z0,z1), R_.uniform(0,3.14), R_.uniform(0,6.28); b = len(V_)
        for i in range(6): a = a0+i*.85; q = r*(1-.07*i); u, v = q*math.cos(a), r+q*math.sin(a); [V_.append((x+u*math.cos(yaw)-s*.016*math.sin(yaw), y+v, z+u*math.sin(yaw)+s*.016*math.cos(yaw))) for s in (-1,1)]
        F_ += [(b+2*i, b+2*i+1, b+2*i+3, b+2*i+2) for i in range(5)]
    W._two(V_, F_, col)

def vz(W, x, y, z, col='#7ab8c8', fl='#f28aa4', s=1.0):   # light vase of flowers
    W.add(lathe([(.001,0),(.05*s,.0),(.062*s,.06*s),(.034*s,.12*s),(.044*s,.15*s),(0,.13*s)],(x,y,z)), col, res=.3)
    for k in range(5): a = k*1.257; q = .055*s; t = (x+math.cos(a)*q, y+.235*s+.035*s*(k%2), z+math.sin(a)*q); W.add(cyl((x,y+.13*s,z), t, .006*s), '#4f9a58', res=.12); W.add(ell(t, .038*s, .032*s, .038*s), fl if k%3 else '#fff4dc', res=.2)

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

def reeds(W, x, z, n=9, h=.7, y=None):
    y = W.h(W.x0+x, z) if y is None else y; r = W.rs; V_, F_ = [], []
    for k in range(n):
        a, b, H = x+r.uniform(-.3,.3), z+r.uniform(-.12,.12), h*r.uniform(.7,1.15); l = r.uniform(-.16,.16); q = len(V_); V_ += [(a-.022,y-.1,b), (a+.022,y-.1,b), (a+l*.5+.014,y+H*.6,b), (a+l*.5-.014,y+H*.6,b), (a+l,y+H,b)]; F_ += [(q,q+1,q+2,q+3), (q+3,q+2,q+4)]
        if k % 3 == 0: W.add(ell((a+l*.8, y+H*1.0, b), .026,.085,.026), '#a8744c', res=.3)
    W._two(V_, F_, lambda P, m: mix('#4f9a4c', '#c4e078', ss(P[:,1]-y, .0, h)))

# ── thin round things made of few triangles (wheels, rails, wires): no rounded ends, open tubes
def hoop(c, R, r, axis='z', n=18, m=5):
    def mesh(bm):
        V_ = []
        for k in range(n):
            a = 2*math.pi*k/n
            for j in range(m):
                b = 2*math.pi*j/m; q = R+r*math.cos(b); u, v, w = q*math.cos(a), q*math.sin(a), r*math.sin(b); V_.append({'z': (c[0]+u, c[1]+v, c[2]+w), 'y': (c[0]+u, c[1]+w, c[2]+v), 'x': (c[0]+w, c[1]+u, c[2]+v)}[axis])
        claylib._put(bm, V_, [(k*m+j, ((k+1)%n)*m+j, ((k+1)%n)*m+(j+1)%m, k*m+(j+1)%m) for k in range(n) for j in range(m)])
    return dict(mesh=mesh, sdf=None)
def rod(a, b, r=.012, r1=None, m=4):
    a, b = np.array(a, float), np.array(b, float); r1 = r if r1 is None else r1
    def mesh(bm):
        d, u, w = claylib._frame(b-a); V_ = [tuple(o+(u*math.cos(2*math.pi*(i+.5)/m)+w*math.sin(2*math.pi*(i+.5)/m))*q) for o, q in ((a, r), (b, r1)) for i in range(m)]; claylib._put(bm, V_, [(i, (i+1)%m, m+(i+1)%m, m+i) for i in range(m)])
    return dict(mesh=mesh, sdf=None)
def rods(pts, r, m=4): return [rod(p, q, r, m=m) for p, q in zip(pts[:-1], pts[1:])]
def spokes(c, R, n, r=.006): return [rod(c, (c[0]+R*math.cos(a), c[1]+R*math.sin(a), c[2]), r, m=3) for a in np.linspace(0, 2*math.pi, n+1)[:-1]]
def bike(W, x, y, z, s=1.0, col='#e8604c', yaw=0, tilt=0, basket=None):   # safety bicycle, light version
    k = dict(at=(x,y,z), yaw=yaw, scale=s)
    W.add([hoop((cx,.26,0), .25, .019) for cx in (-.36,.36)], '#4c4a68', res=.3, **k); W.add([q for cx in (-.36,.36) for q in spokes((cx,.26,0), .24, 9, .005)], '#e4ecf2', **k); A_, B_, C_, D_, E_ = (-.36,.26,0), (-.04,.24,0), (-.16,.6,0), (.24,.62,0), (.36,.26,0)
    W.add([rod(p, q, .018, m=5) for p, q in ((A_,B_), (A_,C_), (B_,C_), (C_,D_), (B_,D_), (D_,E_))]+rods([D_, (.21,.76,0)], .015, 5)+rods([(.13,.74,-.14), (.21,.76,-.13), (.21,.76,.13), (.13,.74,.14)], .014, 5), col, **k); W.add(ell((-.17,.67,0), .09, .028, .05), '#8a5a48', res=.3, **k); W.add([hoop((-.04,.24,.02), .075, .009, n=10, m=4)], '#f0c45c', **k)
    if basket: W.add(box((.33,.66,0), .10,.075,.11,.02), basket, res=.3, **k)

# ═══ gathered from the other chapters of the invention book
def stool(W, x, z, c='#4a88a6', h=.34, leg='#8e6656'): y = W._floor(x, z); W.add([cyl((x,y+h-.05,z), (x,y+h,z), .15)], c, res=.42); W.add([cap((x+a*.08,y+h-.04,z+b*.08), (x+a*.12,y,z+b*.12), .018) for a in (-1,1) for b in (-1,1)], leg, res=.28); W.block(x, z, .15)
def tris_of(W): return sum(tris(o) for l in W.B.values() for o in l)
def hop(W, c, s, col, prof='trim', tex=None, rot=(0,0,0), **k): W.box(c, s, col, prof, tex, rot=rot, **k)
def fach(W, x, z, w=3, d=2.8, wh=2.2, rh=3.9, wall='#fff2d8', beam='#8a5c4c', roof=('tiles','#dc7a62'), axis='z', win=True, sh='#3c80a6', door=None, bays=4, fl=True):   # half-timbered house: dark beams on light plaster
    W.house(x, z, w=w, d=d, wh=wh, rh=rh, axis=axis, wall=('plaster', wall), roof=roof, corner=beam, trimcol=beam, base='#d8d0c4'); q = z+.03
    B_ = lambda x0, y0, x1, y1, t=.09: W.box(((x0+x1)/2, (y0+y1)/2, q), (math.hypot(x1-x0, y1-y0), t, .06), beam, 'trim', rot=(0, 0, math.degrees(math.atan2(y1-y0, x1-x0))))
    a, b = x-w/2, x+w/2; B_(a, .16, b, .16); B_(a, wh*.52, b, wh*.52); B_(a, wh, b, wh, .12)
    for k in range(1, bays): u = a+w*k/bays; B_(u, .16, u, wh)
    B_(a, .2, a+w/bays, wh*.5); B_(b, .2, b-w/bays, wh*.5); B_(a, wh*.55, a+w/bays, wh*.97); B_(b, wh*.55, b-w/bays, wh*.97)
    if axis == 'z': m = wh+(rh-wh)*.45; B_(x-w/2*.52, m, x+w/2*.52, m); B_(x, wh, x, rh-.18); B_(x-w*.24, wh, x-w*.05, m); B_(x+w*.24, wh, x+w*.05, m)
    if win:
        for k in range(1, bays-1) if bays > 3 else (0,2): u = a+w*(k+.5)/bays; W.window(u, wh*.76, z, w/bays*.62, wh*.34, shutters=sh, flowers=fl)
    if door is not None: W.door(x+door, z, .62, 1.05, '#3c80a6')
def lines(W, x, y, z, w, h, n=6, col='#54506a', cols=2, th=.004):   # printed text on an upright sheet
    P_ = []
    for c in range(cols):
        cw = w/cols*.86; cx = x-w/2+w/cols*(c+.5)
        for k in range(n): s = 1 if k % 3 != 2 else .7; P_.append(box((cx-cw*(1-s)/2, y+h/2-h*(k+.5)/n, z), cw*s/2, h/n*.26, th, .001))
    W.add(P_, col, 'prop', res=.3, bake=False)
def sheet(W, x, y, z, w=.34, h=.44, col='#fff6e2', ini='#d8604c', yaw=0, n=7, cols=2):   # printed page hanging from a line (y = top edge)
    W.box((x, y-h/2, z), (w, h, .012), col, 'prop', bake=False); W.box((x-w*.3, y-h*.16, z+.009), (w*.2, h*.17, .006), ini, 'prop', bake=False); lines(W, x+w*.1, y-h*.16, z+.009, w*.5, h*.15, 2, cols=1); lines(W, x, y-h*.62, z+.009, w*.84, h*.6, n, cols=cols)
    [W.box((x+s*w*.36, y+.01, z+.01), (.022, .06, .03), '#c49464', 'prop', bake=False) for s in (-1, 1)]
def openbook(W, x, y, z, s=1.0, yaw=0, col='#5a9cb4', tilt=0):   # open book lying or leaning
    for q in (-1, 1):
        W.add([box((q*.115,.012,0), .115,.012,.15,.004,(0,0,q*8))], col, at=(x,y,z), yaw=yaw, scale=s, res=.4); W.add([box((q*.108,.034,0), .104,.012,.138,.006,(0,0,q*8))], '#fff8e6', at=(x,y,z), yaw=yaw, scale=s, res=.4)
        W.add([box((q*.108,.050,-.10+.045*k), .08,.002,.008,.001,(0,0,q*8)) for k in range(5)], '#8a88a4', at=(x,y,z), yaw=yaw, scale=s, res=.3)
def mx(a, b, t): return '#%02x%02x%02x' % tuple(int(round(float(v)*255)) for v in np.clip(np.asarray(mix(a, b, np.array([t]))).ravel()[:3], 0, 1))
def lampL(W, x, y, z, col='#e8a04c', drop=.4):
    W.add(cyl((x,y+.14,z), (x,y+.15+drop,z), .008), '#5c5470', res=.15, bake=False); W.add(lathe([(.14,0),(.12,.05),(.045,.13),(0,.16)],(x,y,z)), col, two=True, res=.36, bake=False); W.add(ell((x,y+.015,z), .05,.045,.05), '#ffe9a8', 'glow', res=.28)
def cow(W, x, z, yaw=0, s=1.0, c1='#6a5464', graze=False, y=None):   # round friendly cow, own design (about 1 m long)
    y = W.h(W.x0+x, z) if y is None else y; H = (.62,.4) if graze else (.6,.86)
    WH = lambda P, n: mix('#e8dcd8', '#fffdf8', ss(n[:,1]+n[:,2]*.3, -.8, .5))
    W.add([ell((0,.6,0), .46,.27,.24), ell((.3,.66,0), .2,.2,.19), cap((.36,.7,0), (H[0]-.04,H[1]-.02,0), .13,.11), ell((H[0],H[1],0), .125,.12,.12)], WH, at=(x,y,z), yaw=yaw, scale=s, res=.42)
    W.add([ell((-.12,.68,q*.155), .15,.13,.085,(q*-14,0,12)) for q in (-1,1)]+[ell((.2,.72,q*.13), .1,.085,.075) for q in (-1,1)]+[ell((-.34,.66,q*.08), .1,.09,.1) for q in (-1,1)]+[ell((H[0]-.02,H[1]+.045,.055), .07,.07,.07)], c1, at=(x,y,z), yaw=yaw, scale=s, res=.27)
    W.add([ell((H[0]+.1,H[1]-.05,0), .075,.065,.09)], '#f8b8b4', at=(x,y,z), yaw=yaw, scale=s, res=.35)
    W.add([ell((H[0]-.02,H[1]+.06,q*.14), .035,.03,.065) for q in (-1,1)], c1, at=(x,y,z), yaw=yaw, scale=s, res=.28); W.add([cap((H[0]-.03,H[1]+.1,q*.06), (H[0]-.01,H[1]+.17,q*.085), .02,.01) for q in (-1,1)], '#f0dcb0', at=(x,y,z), yaw=yaw, scale=s, res=.25)
    W.add([ell((H[0]+.085,H[1]+.03,q*.075), .018,.022,.016) for q in (-1,1)]+[ell((H[0]+.165,H[1]-.045,q*.035), .01,.012,.012) for q in (-1,1)], '#3a2c38', at=(x,y,z), yaw=yaw, scale=s, res=.25); W.add([cap((a,.42,b), (a,.04,b), .055,.045) for a in (-.3,.3) for b in (-.12,.12)], '#fff4e8', at=(x,y,z), yaw=yaw, scale=s, res=.3); W.add([ell((-.1,.36,0), .11,.08,.1)], '#f8b8b4', at=(x,y,z), yaw=yaw, scale=s, res=.3)
    W.add([cap((-.45,.68,0), (-.53,.36,.02), .015), ell((-.535,.32,.02), .035,.06,.035)], c1, at=(x,y,z), yaw=yaw, scale=s, res=.25); W.add([ball((H[0]-.13,H[1]-.16,0), .04)], '#f0b84a', at=(x,y,z), yaw=yaw, scale=s, res=.3)
    if z > -3: W.block(x, z, .42*s, .26*s, yaw)
def bikeW(W, x, y, z, s=1.0, col='#e8604c', yaw=0, tilt=0):   # old safety bicycle, seen from the side
    T = lambda p: (x+(p[0]*math.cos(math.radians(yaw)))*s, y+p[1]*s, z+(-p[0]*math.sin(math.radians(yaw))+(p[2] if len(p) > 2 else 0))*s)
    for cx in (-.36, .36): W.add(tube([T((cx+.25*math.cos(t), .26+.25*math.sin(t))) for t in np.linspace(0, 2*math.pi, 17)], .017*s), '#5a5470', res=.24); W.add([cap(T((cx,.26)), T((cx+.24*math.cos(t), .26+.24*math.sin(t))), .005*s) for t in np.linspace(0, 6.283, 8, endpoint=False)], '#e4ecf2', res=.18); W.add(ball(T((cx,.26)), .026*s), '#f0c45c', res=.3)
    A_, B_, C_, D_, E_ = (-.36,.26), (-.04,.24), (-.16,.6), (.24,.62), (.36,.26); W.add([cap(T(p), T(q), .016*s) for p, q in ((A_,B_), (A_,C_), (B_,C_), (C_,D_), (B_,D_), (D_,E_))]+[cap(T(D_), T((.21,.76)), .013*s), cap(T((.21,.76,-.13)), T((.21,.76,.13)), .012*s), cap(T((.21,.76,.13)), T((.13,.74,.13)), .013*s)], col, res=.3); W.add(ell(T((-.17,.67)), .09*s, .026*s, .05*s), '#8a5a48', res=.35); W.add(tube([T((-.04+.075*math.cos(t), .24+.075*math.sin(t), .02)) for t in np.linspace(0, 6.283, 9)], .008*s), '#f0c45c', res=.2)
def rails(W, x0, x1, z, y=-.01, w=.25, sl=.34, bed='#d8d0c4'):
    L = x1-x0; m = (x0+x1)/2; W.box((m, y+.045, z), (L, .09, w*3.3), bed, 'stone')
    for k in range(int(L/sl)): W.box((x0+(k+.5)*sl, y+.105, z), (.12, .035, w*2.7), '#a87c62', 'wood', bake=False)
    for s in (-1, 1): W.box((m, y+.15, z+s*w), (L, .06, .045), '#8fa4b8', 'trim')
def folk(W, x, y, z, c, hat=None, s=1.0, skin='#f8d6bc', dress=False):   # người xem nhỏ ở xa
    W.add(lathe([(.10 if not dress else .15,0),(.085,.22),(.05,.36),(0,.38)], (0,0,0), n=16), c, at=(x,y,z), scale=s, res=.45, bake=False); W.add(ell((0,.47,0), .095,.095,.09), skin, at=(x,y,z), scale=s, res=.3, bake=False); W.add([ell((q*.034,.475,.082), .012,.016,.008) for q in (-1,1)], '#3a2c38', at=(x,y,z), scale=s, res=.2, bake=False)
    if hat == 'top': W.add([cyl((0,.535,0), (0,.55,0), .12, n=22), cyl((0,.55,0), (0,.70,0), .075, n=22)], '#4a4458', at=(x,y,z), scale=s, res=.42, bake=False)
    elif hat: W.add([ell((0,.525,-.01), .115,.05,.11)], hat, at=(x,y,z), scale=s, res=.3, bake=False)
def horse(W, x, z, y=0, yaw=0, s=1.0, c='#b8784c', mane='#6a4c44'):
    A = dict(at=(x,y,z), yaw=yaw, scale=s, bake=False)
    W.add([ell((0,.62,0), .36,.19,.16), cap((.24,.68,0), (.42,.98,0), .12,.085), ell((.50,1.02,0), .15,.085,.08,(0,0,-24))] + [cap((a,.55,b), (a+q,.04,b), .055,.038) for a, q in ((-.24,-.05),(.22,.06)) for b in (-.09,.09)], c, res=.34, **A); W.add([cap((.30,.92,0), (.40,1.12,0), .045,.04), cap((.20,.80,0), (.30,.96,0), .045,.04), cap((-.35,.68,0), (-.46,.36,0), .05,.03)] , mane, res=.28, **A); W.add([cap((.42,1.1,q*.04), (.43,1.19,q*.05), .025,.01) for q in (-1,1)], c, res=.2, **A); W.add([ell((.52,1.06,q*.072), .014,.018,.010) for q in (-1,1)], '#2c2438', res=.2, **A)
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
def costs():   # COST=1: triangles per kind of piece, to see what makes world.glb heavy
    import inspect, collections, atexit; C = collections.Counter(); K0 = World._keep
    def keep(self, ob, *a, **k):
        f = next((q for q in inspect.stack()[1:] if q.function not in ('keep','box','cyl','ball','add','mesh','<listcomp>','<lambda>','_two','clay','costs')), None)
        C[(f.function if f.function != '<module>' else f'line{f.lineno}')] += tris(ob); return K0(self, ob, *a, **k)
    World._keep = keep; atexit.register(lambda: print('COST', C.most_common(34)))
def _rug(self, x, z, w=1.8, d=1.0, c0='#e88a7a', c1='#fff2dc', c2='#5a9cb4', y=None):   # worldlib's rug takes zone-local x for its pattern, so it stays plain white away from x 0
    y = (self._floor(x, z) if y is None else y)+.016; X0 = self.x0+x; self.box((x, y-.008, z), (w, .016, d), c1, res=.3)
    V_ = [(x-w/2+w*i/18, y+.003, z-d/2+d*j/8) for j in range(9) for i in range(19)]; F_ = [(j*19+i, j*19+i+1, (j+1)*19+i+1, (j+1)*19+i) for j in range(8) for i in range(18)]
    def col(P, n):
        u, v = np.abs(P[:,0]-X0)/(w/2), np.abs(P[:,2]-z)/(d/2); m = np.maximum(u, v); dia = (np.abs(((P[:,0]-X0)/w*6) % 1-.5)+np.abs(((P[:,2]-z)/d*3) % 1-.5) < .34)
        return np.where((m > .93)[:,None], hexrgb(c1), np.where((m > .74)[:,None], hexrgb(c2), np.where(dia[:,None], np.asarray(mix(c0, c1, .55)).reshape(-1,3)[:1], hexrgb(c0))))
    self.mesh(V_, F_, col, flip_to=(0,1,0))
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
def drape(W, x, y, z, w, h, c='#d8604c', c2='#f6c86c', n=4):   # swagged cloth under a beam
    for k in range(n):
        x0 = x-w/2+w*k/n; V_, F_ = [], []
        for i in range(7): t = i/6; V_ += [(x0+w/n*t,y,z), (x0+w/n*t,y-h*(.25+.75*math.sin(math.pi*t)),z+.03)]
        for i in range(6): b = 2*i; F_.append((b,b+1,b+3,b+2))
        W.mesh(V_, F_, lambda P, m: np.where((y-P[:,1] > .02)[:,None], hexrgb(c2), hexrgb(c)), 'trim', bake=False, smooth_=True, flip_to=(0,0,1))
def wbasket(W, x, z, r=.17, h=.2, col='#d8a868', fill=None, y=None, fr=.045, n=9):   # woven basket, filled with little balls
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.78,0), (r,h*.9), (r*1.06,h), (r*.9,h), (r*.86,h*.7), (0,h*.7)], (x,y,z)), lambda P, m: mix(col, '#a87448', ss(np.sin(P[:,1]*95)*np.sin(P[:,0]*60+P[:,2]*60), 0, .5)*.6), res=.42)
    if fill:
        for k in range(n): a = k*2.4; d = r*.72*math.sqrt((k+.3)/n); W.ball((x+math.cos(a)*d, y+h*.86+.02*(k%2)+fr*.5*(1-k/n), z+math.sin(a)*d), fr, fill if isinstance(fill, str) else fill[k % len(fill)], res=.26)
    if y < .3: W.block(x, z, r); W.clear(x-r, x+r, z-r, z+r)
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
def logs(W, x, z, w=.9, rows=3, r=.065, L=.4):   # stacked firewood, round ends to the camera
    y = W._floor(x, z); n = int(w/(2*r))
    for j in range(rows):
        for i in range(n-j % 2): X = x-w/2+r+(i+.5*(j % 2))*2*r; W.add([cyl((X,y+r+j*r*1.75,z-L/2), (X,y+r+j*r*1.75,z+L/2), r*.96)], lambda P, k: np.where((k[:,2] > .7)[:,None], hexrgb('#f0cc98'), hexrgb('#94705c')), 'wood', res=.25)
    W.block(x, z, w/2, L/2); W.clear(x-w/2-.05, x+w/2+.05, z-L/2-.05, z+L/2+.05)
def windmill(W, x, z, s=1.0, body='#fff6e6', cap_='#4f8094', sail='#fffaf0'):
    y = W.h(W.x0+x, z); W.add(lathe([(1.0*s,0), (.62*s,2.9*s), (0,2.9*s)], (x,y,z)), body, 'architecture', 'plaster', res=.5); W.add([ell((x,y+3.0*s,z), .72*s,.62*s,.72*s)], cap_, 'roof', res=.5); W.box((x, y+.55*s, z+.93*s), (.5*s, 1.1*s, .1), '#3c80a6', 'trim'); W.box((x, y+1.8*s, z+.76*s), (.36*s, .4*s, .1), '#8cc0e6', 'trim')
    c = (x, y+2.95*s, z+.85*s); W.add([cyl((x,y+2.95*s,z+.5*s), (x,y+2.95*s,z+.95*s), .12*s)], '#8e6656', res=.4)
    for k in range(4):
        a = math.radians(25+90*k); dx, dy = math.cos(a), math.sin(a); L = 2.1*s; W.add([cap((c[0],c[1],c[2]), (c[0]+dx*L,c[1]+dy*L,c[2]), .05*s, .03*s)], '#b07c58', res=.3); px, py = -dy, dx
        q = [(c[0]+dx*L*t+px*o*s, c[1]+dy*L*t+py*o*s, c[2]+.02) for t, o in ((.25,.03),(1,.03),(1,.42),(.25,.42))]; W.mesh(q, [(0,1,2,3)], sail, 'trim', flip_to=(0,0,1), bake=False); W.mesh([(a_,b_,d_-.01) for a_,b_,d_ in q], [(0,1,2,3)], sail, 'trim', flip_to=(0,0,-1), bake=False)
        for t in (.45, .65, .85): W.add([cap((c[0]+dx*L*t, c[1]+dy*L*t, c[2]+.03), (c[0]+dx*L*t+px*.42*s, c[1]+dy*L*t+py*.42*s, c[2]+.03), .014*s)], '#b07c58', res=.2)
    W.clear(x-1.1*s, x+1.1*s, z-1.1*s, z+1.1*s)
def shade(c, k=.35): return np.clip(hexrgb(c)*(1-k*.6) if k > 0 else hexrgb(c)*(1+k)-k, 0, 1)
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
def plate(W, x, y, z, r=.1, c='#fffaf0', c2='#5a9cb4', up=False):
    if up: W.add([cyl((x,y+r,z), (x,y+r,z+.014), r)], c2, res=.42); W.add([cyl((x,y+r,z+.014), (x,y+r,z+.02), r*.74)], c, res=.42)
    else: W.cyl((x,y,z), r*.7, .016, c2, r2=r, res=.32); W.cyl((x,y+.014,z), r*.72, .006, c, res=.32)
def garlic(W, x, y, z, n=5, c='#fff6ea', L=.5):
    W.add([cap((x,y,z), (x,y-L,z), .008)], '#c8a468', res=.25)
    for k in range(n): W.add(ell((x+(.03 if k % 2 else -.03), y-.08-(L-.08)*k/(n-1), z+.02), .042, .038, .036), c, res=.27, smooth_=False)
def herbs(W, x, y, z, c='#6fae62', s=1.0, fl=None): W.add([ell((x,y-.17*s,z), .06*s,.11*s,.04*s), cap((x,y-.09*s,z), (x,y,z), .02*s, .008*s)], lambda P, n: mix(c, '#fff4c8', ss(n[:,1]+nz3(P,9)*.7, -.1, 1.2)*.45), 'foliage', res=.32, smooth_=False); fl and dots(W, [(x+.03*math.cos(k*2.1)*s, y-.24*s+.03*(k%3)*s, z+.035*s) for k in range(5)], .017*s, fl)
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
def jar(W, x, y, z, r=.2, h=.42, c='#4a94a8', c2='#fff4dc', lid=None):   # big glazed jar with a pale band
    W.add(lathe(curve([(r*.6,0), (r*.95,h*.35), (r,h*.6), (r*.7,h*.9), (r*.78,h), (r*.6,h), (0,h*.94)], 2), (x,y,z)), lambda P, n: np.where(((P[:,1]-y > h*.52) & (P[:,1]-y < h*.68))[:,None], hexrgb(c2), hexrgb(c)), res=.42); lid and W.add([ell((x,y+h,z), r*.72,r*.16,r*.72), ball((x,y+h+r*.17,z), r*.12)], lid, res=.36)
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
def drift(W, x, z, w=.6, h=.16, d=.35): W.add(ell((x, W.h(W.x0+x, z)+.0, z), w, h, d), SNOW, 'prop', res=.42)
def icicles(W, x0, x1, y, z, n=14):
    for k in range(n): L = W.rs.uniform(.07, .2); W.add(cyl((x0+(k+.5)*(x1-x0)/n,y,z), (x0+(k+.5)*(x1-x0)/n,y-L,z), .022, .003), '#dff0fc', 'trim', res=.17, bake=False)
def snowtop(W, x, y, z, w, d, h=.05): W.add([ell((x,y,z), w/2, h, d/2)], SNOW, 'prop', res=.45)
def snowpine(W, x, z, s=1.0, y=None):   # fir with green needles under thick white snow
    wx = W.x0+x; y0 = W.h(wx, z) if y is None else y; zs, W.zn = W.zn, 'all'; r = W.rs; W.add(cyl((x,y0-.05,z),(x,y0+.8*s,z),.13*s,.1*s), '#7a6474', 'wood', res=.22, bake=False); far = z < -13; rot = r.uniform(0,6); n = 9 if far else 13
    for k in range(3 if far else 4):
        t = k/(2 if far else 3); R_ = (1.02-.62*t)*s; yb = y0+(.5+1.5*t)*s; H = (1.05-.1*t)*s; V_ = [(x,yb+H,z)]; C_ = [(x,yb+H+.05*s,z)]
        for i in range(n):
            a = rot+k+2*math.pi*i/n; q = R_*(1 if i % 2 == 0 else .76); yy = yb-(.12*s if i % 2 == 0 else -.02*s); V_.append((x+math.cos(a)*q, yy, z+math.sin(a)*q)); f = .80 if i % 2 == 0 else .60; C_.append((x+math.cos(a)*q*f, yy+(yb+H-yy)*(1-f)+.055*s, z+math.sin(a)*q*f))
        F_ = [(0,1+i,1+(i+1)%n) for i in range(n)]; W.mesh(V_, F_, lambda P, n_, yb=yb: mix('#2c6a68', '#6cb094', ss(P[:,1]-yb+nz3(P,3)*.1*s, -.1*s, .5*s)), 'foliage', bake=False, smooth_=True, flip_to=(0,1,0)); W.mesh(C_, F_, lambda P, n_, yb=yb: mix('#c8dcf4', '#ffffff', ss(P[:,1]-yb, .05*s, .55*s)), 'foliage', bake=False, smooth_=True, flip_to=(0,1,0))
    W.zn = zs; W.foot.append((wx-.12*s, wx+.12*s, z-.12*s, z+.12*s))
    if -3.0 < z < 3.2: W.block(x, z, .3*s)
def winterize(W):
    """snowy firs instead of grey ones; snow on open rooms throws no shadow, so the people inside stay in the light"""
    t0 = W.tree; W.tree = lambda x, z, s=1.0, kind='round', y=None: snowpine(W, x, z, s, y) if kind == 'pine' else t0(x, z, s, kind, y)
    c0 = W._snowcaps
    def caps():
        B0 = W.B; ro = {k: v for k, v in B0.items() if k[1] == 'roofo'}; W.B = dict(ro); c0(); new = {k: v for k, v in W.B.items() if k[1] == 'snow'}
        W.B = {k: v for k, v in B0.items() if k[1] == 'roof'}; keep = set(W.B); c0(); sn = {k: v for k, v in W.B.items() if k not in keep}; W.B = B0
        for k, v in sn.items(): W.B.setdefault(k, []).extend(v)
        for (z, p, t, b), v in new.items(): W.B.setdefault((z, 'roofo', 'none', b), []).extend(v)
    W._snowcaps = caps
def petal(W, pts, r, col):   # small three-petal blossoms that face the camera
    V_, F_ = [], []; a0 = 0
    for x, y, z in pts:
        a0 += 1.7
        for k in range(3):
            a = a0+k*2.094; b = len(V_); c, d = math.cos(a), math.sin(a); V_ += [(x,y,z+.02), (x+(c*.62-d*.5)*r,y+(d*.62+c*.5)*r,z+.004), (x+c*1.15*r,y+d*1.15*r,z-.01), (x+(c*.62+d*.5)*r,y+(d*.62-c*.5)*r,z+.004)]; F_.append((b,b+1,b+2,b+3))
    W.mesh(V_, F_, lambda P, n: mix(col, '#ffffff', ss(n[:,1]*.5+nz3(P,14)*.5, .2, 1.0)*.25), 'foliage', bake=False, flip_to=(0,0,1))
