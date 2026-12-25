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
