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
SNOW = lambda P, n: mix('#c4d6f0', '#fdfeff', ss(n[:,1]+n[:,2]*.25, -.1, .8))
def drift(W, x, z, w=.6, h=.16, d=.35): W.add(ell((x, W.h(W.x0+x, z)+.0, z), w, h, d), SNOW, 'prop', res=.42)
def icicles(W, x0, x1, y, z, n=14):
    for k in range(n): L = W.rs.uniform(.07, .2); W.add(cyl((x0+(k+.5)*(x1-x0)/n,y,z), (x0+(k+.5)*(x1-x0)/n,y-L,z), .022, .003), '#dff0fc', 'trim', res=.17, bake=False)
def bulbline(W, p0, p1, n=8, sag=.22, cols=('#ff8c78','#ffe07a','#8cd8e8','#a8e08c')):
    q = [(p0[0]+(p1[0]-p0[0])*t, p0[1]+(p1[1]-p0[1])*t-sag*math.sin(math.pi*t), p0[2]+(p1[2]-p0[2])*t) for t in np.linspace(0, 1, n+1)]; W.add(tube(q, .008), '#4c5a78', res=.2)
    for k, a in enumerate(q[1:-1]): c = cols[k%len(cols)]; W.add(ell((a[0],a[1]-.05,a[2]), .038,.05,.038), c, res=.24); W.add(ell((a[0],a[1]-.05,a[2]), .044,.056,.044), c, 'glow', res=.24)
def snowtop(W, x, y, z, w, d, h=.05): W.add([ell((x,y,z), w/2, h, d/2)], SNOW, 'prop', res=.45)
def gaslamp(W, x, y, z, s=1.0): W.add([cap((x,y+.34*s,z), (x,y+.12*s,z), .011*s), cap((x-.12*s,y+.12*s,z), (x+.12*s,y+.12*s,z), .011*s)], '#d8a850', res=.3); [W.add(ell((x+q*.12*s,y+.04*s,z), .05*s,.06*s,.05*s), '#fff0c4', res=.4) for q in (-1,1)]; [W.add(ell((x+q*.12*s,y+.04*s,z), .054*s,.064*s,.054*s), '#ffe2a0', 'glow', res=.3) for q in (-1,1)]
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
