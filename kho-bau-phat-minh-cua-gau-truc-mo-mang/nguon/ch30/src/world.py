import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
AX, BX, CX = -13, 0, 13
W = World('/home/user/book/ch30', zones=dict(a=AX, b=BX, c=CX), theme='autumn', seed=30, path='dirt', theme_over=dict(beach=0, leaf=['#86548e', '#d8744e', '#f2a44c', '#fbd070']))
small(W)
RED = '#c8584c'; TEAL = '#3f8494'; BLUE = '#3c80a6'
FUR = lambda c0, c1, f=26: (lambda P, n: mix(c0, c1, ss(nz3(P*np.array([1,.6,1]), f), -.35, .5)))
ROCK = lambda P, n: mix(mix('#6e86b8', '#eadfd2', ss(n[:,1]*.6+n[:,2]*.35-n[:,0]*.2+nz3(P, 2.6)*.35, -.55, .85)), '#a8a0b4', ss(np.sin(P[:,1]*9+nz3(P, 1.4)*2.6), .45, .9)*.4)
def boulder(x, z, r, sy=.8, y=None, seed=1, k=1.0):   # painted rock with flat broken faces
    y = W.h(W.x0+x, z) if y is None else y; q = random.Random(seed)
    B_ = [box((q.uniform(-.25,.25)*r, r*sy*(.35+.25*j), q.uniform(-.2,.2)*r), r*(.78-.16*j)*q.uniform(.85,1.1), r*sy*.42, r*(.7-.13*j), .06, (q.uniform(-12,12), q.uniform(0,90), q.uniform(-14,14))) for j in range(3)]
    W.clay([(B_, ROCK)], (x,y-.04,z), q.uniform(0,360), voxel=r*.11, tris=int(300*k), clay_amp=r*.05, prof='stone', seed=seed)
    if z > -3: W.block(x, z, r*.8)
    W.clear(x-r*.8, x+r*.8, z-r*.7, z+r*.7)
def campring(x, z, r=.42, n=11, y=None):
    y = W._floor(x, z) if y is None else y
    for k in range(n): a = 2*math.pi*k/n; W.add(ell((x+math.cos(a)*r, y+.05, z+math.sin(a)*r), .098+.014*(k%3), .078, .085, (0,-math.degrees(a),0)), lambda P, m: mix('#8c9cb8', '#ece4d8', ss(m[:,1]+m[:,2]*.4+nz3(P, 9)*.4, -.5, .9)), 'stone', res=.36)
def logseat(x, z, w=1.0, yaw=0):
    W.add([cyl((-w/2,.17,0), (w/2,.17,0), .165)], lambda P, n: np.where((np.abs(n[:,0]) > .7)[:,None], mix('#f4d8a8', '#d8a870', ss(np.sin(np.hypot(P[:,1]-.17, P[:,2])*150), .1, .8)), mix('#7c6878', '#bc9c8a', ss(np.sin(np.arctan2(P[:,1]-.17, P[:,2])*13+P[:,0]*2), -.4, .8))), 'wood', at=(x,W._floor(x,z),z), yaw=yaw, res=.6); W.block(x, z, w/2, .17, yaw); W.clear(x-w/2, x+w/2, z-.2, z+.2)
# ════ a · góc cắm trại
W.zone('a')
campring(.1, -.95, .44)
W.cyl((.1, .0, -.95), .36, .03, '#8a8494', prof='stone', res=.5)
for k in range(6): a = k*1.047+.3; W.add(cap((.1+math.cos(a)*.27, .06, -.95+math.sin(a)*.27), (.1+math.cos(a+.3)*.045, .40, -.95+math.sin(a+.3)*.045), .042, .034), wood('#c08c64', '#7a5a50', 40, 1), 'wood', res=.4)
W.block(.1, -.95, .5); W.clear(-.5, .7, -1.5, -.4)
logseat(-1.45, -1.35, 1.0, -32); logseat(1.75, -1.3, 1.0, 30)
def bucket(x, z, c, s=1.0): y = W._floor(x, z); W.add(lathe([(.10*s,0), (.145*s,.26*s), (.155*s,.27*s), (.135*s,.26*s), (.125*s,.21*s), (0,.21*s)], (x,y,z)), lambda P, n: np.where(((n[:,1] > .7) & (P[:,1]-y < .24*s))[:,None], hexrgb('#7cc8e8'), hexrgb(c)), res=.5); W.add(ring((x,y+.27*s,z), .145*s, .009, axis='x', n=12, a0=0, a1=180), '#8494a8', res=.3); W.block(x, z, .16*s)
bucket(.86, -1.12, '#e0584c', 1.05); bucket(1.07, -1.42, '#4a90b8', .9)
# cabin of round logs, stone chimney
def logcabin(x, z, w=3.0, d=2.5, wh=1.9, rh=3.3):
    W.house(x, z, w=w, d=d, wh=wh, rh=rh, wall=('plaster', '#d8a878'), roof=('shingle', '#4f8c9c'), corner=None, ridge='#35748a', trimcol='#fff0d8', chimney=(.75,-.4,'#b8c0cc'))
    n = int(wh/.2)
    for k in range(n): W.add(cyl((x-w/2-.14, .2+k*.2, z+.02), (x+w/2+.14, .2+k*.2, z+.02), .1), lambda P, m: mix('#a8744e', '#ecc496', ss(m[:,1]+m[:,2]*.5+nz3(P*np.array([.4,6,6]), 5)*.4, -.5, 1.1)), 'wood', res=.24)
    for s in (-1, 1): [W.add(cyl((x+s*(w/2-.02), .3+k*.2, z+.16), (x+s*(w/2-.02), .3+k*.2, z-.2), .095), '#c4946a', 'wood', res=.24) for k in range(n-1)]
logcabin(-4.25, -2.35); W.window(-4.8, 1.12, -2.22, .62, .66, shutters=TEAL, flowers=True, glow=True); W.door(-3.5, -2.22, .68, 1.45, BLUE); W.sign('Trạm Kiểm Lâm', (-4.2, 1.98, -2.06), 1.55, .32, bg='#3f8494', edge='#2f6474'); W.steps(-3.5, -1.95, .85, 1)
# lookout tower of the rangers behind the trees
def tower(x, z, H=2.55, y=0):
    for a in (-1, 1):
        for b in (-1, 1): W.add(cyl((x+a*.62, y, z+b*.5), (x+a*.42, y+H, z+b*.36), .05), '#b88a68', 'wood', res=.25)
    for k in range(3): W.add([cyl((x-.6+.05*k, y+.15+k*.8, z+.48), (x+.54-.05*k, y+.8+k*.8, z+.42), .026), cyl((x+.6-.05*k, y+.15+k*.8, z+.48), (x-.54+.05*k, y+.8+k*.8, z+.42), .026)], '#c89c74', 'wood', res=.2)
    W.box((x, y+H+.04, z), (1.3, .09, 1.1), '#c89468', 'wood'); W.box((x, y+H+.42, z), (1.0, .68, .8), '#fbf0d8', 'architecture'); W.box((x, y+H+.5, z+.41), (.74, .34, .03), '#8cc8e4', 'trim'); W.box((x, y+H+.5, z+.43), (.72, .32, .012), '#ffe2a0', 'glow'); [W.box((x+q*.63, y+H+.3, z+.5), (.04, .5, .04), '#fffaf0', 'trim') for q in (-1, 0, 1)]; W.box((x, y+H+.55, z+.5), (1.32, .045, .045), '#fffaf0', 'trim')
    W.add(lathe([(.95,0), (.86,.05), (0,.62)], (x, y+H+.76, z), n=4, rot=(0,45,0)), '#d8604c', 'roofo', res=1, smooth_=False); W.cyl((x, y+H+1.36, z), .02, .5, '#fffaf0', res=.2); W.add(extr([(0,0), (.4,.09), (0,.2)], .012, (x+.02, y+H+1.62, z)), '#f2b43c', res=.4)
tower(4.7, -5.2, 2.2)
# tarp kitchen: table with corn and pumpkins, lanterns
for x, z, h in ((-1.75,-3.5,2.05), (1.75,-3.5,2.05), (-1.75,-2.15,1.75), (1.75,-2.15,1.75)): W.cyl((x, 0, z), .045, h, '#c89c74', prof='wood', res=.3)
V_ = [(-1.95+3.9*i/12, (2.14-.40*j/5)-.16*math.sin(math.pi*i/12)*math.sin(math.pi*(j+.6)/6.2), -3.65+1.68*j/5) for j in range(6) for i in range(13)]; F_ = [(j*13+i, j*13+i+1, (j+1)*13+i+1, (j+1)*13+i) for j in range(5) for i in range(12)]
TC = lambda P, n: mix('#3f8c9c', '#8cd0cc', ss(np.sin((P[:,0]-AX)*8.2), -.15, .15)*.75); W.mesh(V_, F_, TC, 'roofo', bake=False, smooth_=True, flip_to=(0,1,.6)); W.mesh([(a,b-.02,c) for a,b,c in V_], F_, '#d8ecdc', 'trim', bake=False, smooth_=True, flip_to=(0,-1,0))
for k in range(8): W.mesh([(-1.95+.4875*k,1.735-.02,-1.96), (-1.95+.4875*(k+1),1.735-.02,-1.96), (-1.95+.4875*(k+.5),1.56,-1.95)], [(0,1,2)], '#fff2d8' if k%2 else '#ef8a68', 'trim', flip_to=(0,0,1), bake=False)
[W.lantern(x, 1.42, -2.05, .1, c) for x, c in ((-1.3,'#f2b84c'), (1.42,'#f27a6a'))]
W.table(-.55, -2.95, 1.7, .55, .6, col='#dcb080', leg='#4a86a0'); ty = .6
def corn(x, y, z, yaw=0): W.add(cap((-.1,.035,0), (.09,.035,0), .034, .022), lambda P, n: mix('#f2b43c', '#ffe48c', ss(np.sin(P[:,0]*190)*np.sin(np.arctan2(P[:,1]-.035,P[:,2])*7), -.2, .5)), at=(x,y,z), yaw=yaw, res=.5); W.add([ell((-.12,.03,s*.02), .07,.018,.03,(0,s*20,0)) for s in (-1,1)], '#7cb85c', at=(x,y,z), yaw=yaw, res=.3)
for k in range(4): corn(-1.05+.21*k, ty, -2.86+.05*(k%2), 70+k*9)
basket(W, -.05, -3.0, .16, .17, fill=['#e8604c','#f2a43c','#e87a4c'], y=ty); vz(W, -1.25, ty, -3.08, '#5aa0b8', '#f2944c', 1.1); W.add(lathe(curve([(0,0), (.085,0), (.1,.05), (.088,.13), (.05,.15), (0,.15)], 3), (.17,ty,-2.85)), '#4a90b0', res=.4)
W.shelf(1.05, -3.35, .95, 1.15, .28, 3, fill='mix', col='#d8ac7c'); logs(W, 2.55, -2.35, 1.0, 4, .075, .5)
W.cyl((2.05, 0, -3.1), .1, .5, '#b08464', prof='wood', res=.4)
# the friends' tent, sleeping bags, boots
def tent(x, z, w=1.9, d=1.7, h=1.55, c0='#e88468', c1='#fff2da'):
    for s in (-1, 1):
        n = 6
        for k in range(n): za, zb_ = z-d*k/n, z-d*(k+1)/n; W.mesh([(x+s*w/2,.02,za), (x+s*w/2,.02,zb_), (x,h,zb_), (x,h,za)], [(0,1,2,3)], c0 if k % 2 else c1, 'roofo', flip_to=(s,.7,0)); W.mesh([(x+s*w/2*.98,.02,za), (x+s*w/2*.98,.02,zb_), (x,h*.98,zb_), (x,h*.98,za)], [(0,1,2,3)], '#f8d8c0', 'trim', flip_to=(-s,-.7,0))
        W.mesh([(x+s*w/2,.02,z+.01), (x+s*w*.24,.02,z+.09), (x,h,z+.01)], [(0,1,2)], c1, 'trim', flip_to=(0,0,1)); W.mesh([(x+s*w*.24,.02,z+.09), (x+s*w*.18,.02,z+.03), (x,h,z+.01)], [(0,1,2)], c0, 'trim', flip_to=(0,0,1)); W.add(cap((x+s*w*.55,0,z+.2), (x+s*.02,h,z), .008), '#fff4e0', res=.2)
    W.mesh([(x-w/2,.02,z-d), (x+w/2,.02,z-d), (x,h,z-d)], [(0,1,2)], '#ffdca8', 'trim', flip_to=(0,0,1)); W.add(cyl((x,0,z), (x,h+.12,z), .03), DARK, res=.3); W.ball((x,h+.15,z), .055, '#f0c050', res=.3); W.block(x, z-d/2, w/2, d/2); W.clear(x-w/2, x+w/2, z-d, z+.1)
    [W.add(cap((x+q*.26,.12,z-.3), (x+q*.26,.12,z-1.2), .115), stripes(c, '#fff2dc', 24, 2), res=.5) for q, c in ((-1,'#4a90b8'), (1,'#e8a04c'))]; [W.add(ell((x+q*.26,.27,z-1.3), .17,.08,.1), '#fffaf0', res=.4) for q in (-1,1)]
tent(3.75, -1.75, 2.0, 1.8, 1.6)
W.sign('Góc Cắm Trại', (-2.65, .92, -.95), 1.05, .3, bg='#c49464', post=True)
pt(W, -5.55, -1.75, .2, .32, '#3f86a4', fl='#f2a04c'); pt(W, -2.75, -1.8, .2, .32, '#3f86a4', fl='#f27a90'); brl(W, -5.9, -2.2, .24, .5, '#4a88a6')
# canoe leaning on its rack
W.add([ell((0,.62,0), 1.05,.2,.26)], lambda P, n: np.where((P[:,1] > .7)[:,None], hexrgb('#fff0d4'), mix('#2f7c98', '#5ab0c4', ss(n[:,1]+n[:,2]*.5, -.6, .8))), at=(5.35,0,-2.45), yaw=8, res=.7); W.add([cap((q*.6,.0,.22*s), (q*.6,.5,0), .035) for q in (-1,1) for s in (-1,1)], '#b08464', at=(5.35,0,-2.45), yaw=8, res=.3); W.block(5.35, -2.45, 1.0, .25)
W.fence(-7.6, -1.5, -6.3, -1.4, 'rail'); W.fence(5.4, -2.9, 7.6, -2.9, 'rail'); shr(W, 5.9, -1.7, .42, fl='#ffd85a'); shr(W, -6.6, -2.1, .42, fl='#f8c0d0'); shr(W, 2.5, -3.6, .42)
W.tree(-2.35, -4.6, 1.15); W.tree(2.9, -5.6, 1.1); W.tree(-6.9, -3.6, 1.15); W.tree(6.9, -4.4, 1.1); W.tree(.4, -6.2, 1.2, 'pine'); W.tree(-5.6, -6.4, 1.3, 'pine'); W.tree(1.7, -7.2, 1.25, 'pine')
# ════ b · hang đá đêm sâu
W.zone('b')
FX, FZ = .55, -1.3; CXm = .55; ZF = -.42; D_ = 2.95; RX, RY = 2.75, 2.28     # bếp lửa; miệng hang
def lump(p, f=1.3, a=1.0): return a*(nz3(np.array([p]), f, 5)[0]*.7+nz3(np.array([p]), f*2.7, 8)[0]*.3)
def cave():
    nT, nS, nO = 30, 9, 11; V_, F_ = [], []; inner = []
    th = [math.pi*(-.02+1.04*i/nT) for i in range(nT+1)]
    for j in range(nS+1):                      # inside: gets lower and narrower toward the back
        t = j/nS; rx, ry = RX*(1-.30*t*t), RY*(1-.24*t*t); z = ZF-D_*t
        for a in th:
            p = np.array([math.cos(a)*rx, max(0, math.sin(a))**.82*ry, z]); k = 1-.11*max(0, lump(p, 1.5)); V_.append((CXm+p[0]*k, p[1]*k if math.sin(a) > 0 else -.05, z))
    m = nT+1; F_ += [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in range(nS) for i in range(nT)]
    c = len(V_); V_.append((CXm, .9, ZF-D_-.25)); F_ += [(nS*m+i, nS*m+i+1, c) for i in range(nT)]+[(nS*m, nS*m+nT, c)]
    def cin(P, n):
        d = np.sqrt((P[:,0]-BX-FX)**2+(P[:,1]-.45)**2*1.1+(P[:,2]-FZ)**2); g = np.exp(-(d/3.1)**2)
        c = mix(mix('#62608c', '#a08cac', ss(nz3(P, 2.2)+.35*np.sin(P[:,1]*8+nz3(P, 1.5)*2.4), -.6, .8)), '#ffbe88', ss(g, .06, .80)*.95); return mix(c, '#ffe8b8', ss(g, .62, 1.0)*.7)
    W.mesh(V_, F_, cin, 'propClean', bake=False, smooth_=True, flip_to=None); ob = W.B[('b','propClean','none',False)][-1]
    bm = bmesh.new(); bm.from_mesh(ob.data); ctr = Vector(B((BX+CXm, .8, ZF-1.4)))
    for f in bm.faces:
        if f.normal.dot(ctr-f.calc_center_median()) < 0: f.normal_flip()
    bm.to_mesh(ob.data); bm.free()
    V2, F2 = [], []                            # outside: a rounded crag round the mouth
    for j in range(nO+1):
        s = j/nO; q = math.sin(s*math.pi/2)
        rx, ry = RX+(4.35-RX)*q, RY+(3.55-RY)*q; z = ZF+.16*math.sin(min(1, s*3)*math.pi)-2.5*(1-math.cos(s*math.pi/2))-.1*s
        for a in th:
            p = np.array([math.cos(a)*rx, max(0, math.sin(a))**.82*ry, z]); rg = 1-2.4*abs(nz3(np.array([p]), 1.1, 21)[0]); k = 1+(.15*lump(p, 1.25)+.085*max(-1, rg) if j else -.11*max(0, lump(np.array([math.cos(a)*RX, max(0, math.sin(a))**.82*RY, ZF]), 1.5)))*min(1, .25+s*1.6 if j else 1); zz = z+(.34*lump(p*np.array([1,1,.2]), 1.7) if 0 < j else 0)*min(1, s*4)
            k = max(k, 1.0) if j else k; V2.append((CXm+p[0]*k, p[1]*k if math.sin(a) > 0 else -.1, zz))
    F2 = [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in range(nO) for i in range(nT)]
    def cout(P, n):
        lip = np.hypot((P[:,0]-BX-CXm)/RX, P[:,1]/RY); c = ROCK(P, n); c = mix(c, '#6c7ca8', ss(np.abs(nz3(P, 1.1, 21)), .10, .0)*.55); c = mix(c, '#b8b458', ss(n[:,1]+nz3(P, 2)*.4, .72, .95)*ss(P[:,1], 1.8, 2.8)*.8); g = ss(1.24-lip, 0, .24); return mix(c, '#ffc488', g*.75)
    W.mesh(V2, F2, cout, 'roofo', bake=False, smooth_=True); ob = W.B[('b','roofo','none',False)][-1]; bm = bmesh.new(); bm.from_mesh(ob.data); ctr = Vector(B((BX+CXm, 0.2, ZF-2.2)))
    for f in bm.faces:
        if f.normal.dot(f.calc_center_median()-ctr) < 0: f.normal_flip()
    bm.to_mesh(ob.data); bm.free()
cave()
fl = [(CXm-RX-.05+(2*RX+.1)*i/14, .05, ZF+.22-(D_+.2)*j/8) for j in range(9) for i in range(15)]
def cfl(P, n): d = np.hypot(P[:,0]-BX-FX, (P[:,2]-FZ)*1.15); return mix(mix(mix('#a08c98', '#c8b0a4', ss(nz3(P, 3.2), -.5, .6)), '#ffc27c', ss(-d, -2.2, -.5)*.9), '#fff0b8', ss(-d, -.95, -.35)*.75)
W.mesh(fl, [(j*15+i, j*15+i+1, (j+1)*15+i+1, (j+1)*15+i) for j in range(8) for i in range(14)], cfl, 'propClean', bake=False, smooth_=True, flip_to=(0,1,0)); W.deck(CXm-RX, CXm+RX, ZF-D_, ZF+.2, .05); W.clear(CXm-4.2, CXm+4.2, ZF-4.5, ZF+.3)
for s in (-1, 1): W.block(CXm+s*(RX+.75), ZF-1.6, .85, 1.6)
W.block(CXm, ZF-D_-.1, RX, .35)
for x, z, r, sy, sd in ((-2.75,-.3,.5,1.0,3), (-3.3,-.75,.62,1.25,4), (3.95,-.28,.52,.95,5), (4.55,-.8,.66,1.3,6), (-2.35,-.12,.24,.8,7), (3.45,-.05,.26,.75,8), (5.35,-1.4,.5,.9,9)): boulder(x, z, r, sy, seed=sd)
for a, r, o in ((.98,.55,.62), (1.55,.6,.6), (2.12,.58,.62)):   # big blocks grown into the crag
    x = CXm+math.cos(a)*(RX+o); y = math.sin(a)*(RY+o*.9)
    W.clay([([ell((0,0,-.12), r*1.15, r*.72, r*.72, (0,0,math.degrees(a)-90)), box((r*.3,r*.1,-.1), r*.62, r*.5, r*.55, .1, (12,24,math.degrees(a)-70))], ROCK)], (x,y,ZF-.12), 0, voxel=r*.10, tris=360, clay_amp=r*.05, prof='roofo', seed=int(a*10))
W.block(FX, FZ, .42)
for x, z, L, q in ((-1.0,-2.2,.42,.09), (-.55,-2.7,.3,.07), (1.6,-2.5,.46,.10), (2.1,-2.0,.3,.075), (.2,-3.0,.34,.07), (1.2,-3.0,.26,.06), (-1.35,-1.5,.26,.07)):   # stone icicles
    top = RY*(1-.24*((ZF-z)/D_)**2)*max(.1, 1-((x-CXm)/(RX*(1-.30*((ZF-z)/D_)**2)))**2)**.45*.98; W.add(cap((x,top+.05,z), (x+.02,top-L,z), q*1.3, .018), lambda P, n: mix('#a48ca4', '#ffc890', ss(-P[:,1], -2.2, -1.2)), 'propClean', res=.42, bake=False)
hz = -2.98   # a hide stretched to dry between branches
W.add([cap((1.05,.05,hz), (1.12,1.28,hz-.06), .03), cap((2.05,.05,hz+.05), (1.98,1.25,hz-.03), .03), cap((.98,1.16,hz-.05), (2.12,1.13,hz-.02), .026), cap((1.0,.32,hz-.02), (2.1,.35,hz+.02), .024)], '#b08060', 'propClean', res=.35, bake=False)
W.add(extr([(-.36,.34), (-.20,.27), (.0,.33), (.20,.27), (.36,.34), (.28,.08), (.33,-.27), (.14,-.22), (0,-.33), (-.14,-.22), (-.33,-.27), (-.28,.08)], .03, (1.55,.75,hz+.02)), FUR('#c07c50','#ffd8a4', 14), 'propClean', res=.5, bake=False)
W.add([cap((1.55+a*.36,.75+b*.32,hz+.03), (1.55+a*.47,.75+b*.42,hz+.02), .008) for a in (-1,1) for b in (-1,1)], '#fff0d4', res=.2)
# in the cave: sleeping furs on dry grass, wood pile, roots, hand axes, ostrich eggs, water gourd
def nest(x, z, w, d, c0, c1, yaw=0):
    W.add(ell((0,.05,0), w*.56,.07,d*.6), lambda P, n: mix('#d8b060', '#f8e098', ss(nz3(P*np.array([1,4,1]), 14), -.3, .4)), at=(x,.05,z), yaw=yaw, res=.5); W.add([ell((0,.11,0), w*.48,.055,d*.48), ell((-w*.3,.16,0), w*.14,.07,d*.3)], FUR(c0, c1), at=(x,.05,z), yaw=yaw, res=.6)
nest(-1.05, -2.45, 1.15, .75, '#a86c4c', '#e8b888', 12); nest(2.35, -2.35, 1.0, .7, '#8a7488', '#d8c0bc', -16)
def sticks(x, z, n=9, L=.62, y=None, yaw=0):
    q = W.rs; y = W._floor(x, z) if y is None else y; W.add([cap((-L/2*q.uniform(.8,1.1), .035+.055*(k//4), -.16+.08*(k%5)), (L/2*q.uniform(.8,1.1), .035+.055*(k//4)+q.uniform(-.01,.02), -.16+.08*(k%5)+q.uniform(-.04,.04)), .03, .02) for k in range(n)], wood('#c49468', '#7c5a54', 30), 'wood', at=(x,y,z), yaw=yaw, res=.3)
sticks(1.85, -1.02, 13, .95, yaw=6); W.mark('dongcui', 1.85, .22, -1.02); W.block(1.85, -1.02, .5, .22)
def roots(x, z, n=5, y=None):
    y = W._floor(x, z) if y is None else y; [W.add([ell((0,.05,0), .1,.05,.05), cap((.08,.05,0), (.16,.035,.01), .016,.004)], c, at=(x+.13*math.cos(k*2.2), y+.05*(k//3), z+.09*math.sin(k*2.2)), yaw=k*63, res=.4) for k, c in zip(range(n), ('#c8785c','#e0a068','#b8684c','#d8906c','#c8785c'))]
def eggs(x, z, n=3, y=None): y = W._floor(x, z) if y is None else y; W.add([ell((x+.13*math.cos(k*2.1), y+.09, z+.11*math.sin(k*2.1)), .075,.092,.075) for k in range(n)], lambda P, m: mix('#e8d8c4', '#fffaf0', ss(m[:,1], -.4, .8)), res=.5)
def handaxe(x, y, z, yaw=0, s=1.0, c='#8ca0c4'): W.add(ell((0,.03*s,0), .1*s,.03*s,.065*s), lambda P, n: mix(c, '#e8ecf4', ss(nz3(P, 24)+n[:,1]*.3, -.2, .5)), at=(x,y,z), yaw=yaw, res=.35, smooth_=20)
W.add(ell((-1.85,.12,-1.75), .34,.12,.26), lambda P, n: mix('#8a94b0', '#e8dcd4', ss(n[:,1]+nz3(P,5)*.3, -.3, .8)), 'stone', res=.6); W.block(-1.85, -1.75, .34); roots(-1.85, -1.75, 5, .22); eggs(2.85, -1.55); [handaxe(-.45+.24*k, .06, -2.95+.05*(k%2), 40*k) for k in range(3)]
W.add([tube([(-2.02,.1,-2.6), (-1.9,.7,-2.62), (-1.95,1.2,-2.7)], .03), cap((-1.75,.1,-2.7), (-1.98,1.25,-2.72), .026)], '#a87c5c', 'wood', res=.35)   # spears / branches leaning on the wall
W.add(ell((3.02,.12,-1.95), .13,.13,.13), lambda P, n: mix('#c88448', '#f2c078', ss(n[:,1]+n[:,2]*.4, -.5, .8)), res=.5); W.add(cyl((3.02,.22,-1.95), (3.04,.33,-1.95), .04, .035), '#c88448', res=.35)
W.add([ell((.95+.34*k,.09,-2.75), .16,.1,.12) for k in range(3)], lambda P, n: mix('#8894b4', '#e8dcd0', ss(n[:,1]+nz3(P,6)*.4, -.4, .8)), 'stone', res=.4)
# night savanna: flat-topped acacias, termite mound, the lightning tree still glowing, kopjes
def acacia(x, z, s=1.0, lean=.2):
    y = W.h(W.x0+x, z); zs, W.zn = W.zn, 'all'; T = [(x+lean*s, 1.75*s+y), (x-.55*s, 1.62*s+y), (x+.85*s, 1.5*s+y)]
    W.add([cyl((x,y-.05,z), (x+lean*.45*s,y+.85*s,z), .11*s, .075*s)]+[cyl((x+lean*.45*s,y+.8*s,z), (tx,ty,z), .06*s, .03*s) for tx, ty in T], '#94705c', 'wood', res=.25, bake=False)
    for k, (tx, ty) in enumerate(T): W.add([ell((tx,ty+.14*s,z), (.95 if k == 0 else .62)*s,.17*s,.6*s), ell((tx+.2*s,ty+.26*s,z), .6*s,.13*s,.42*s)], lambda P, n: mix('#5c7c4c', '#e4c860', ss(n[:,1]+nz3(P,4)*.5, -.5, .9)), 'foliage', res=.42, bake=False)
    W.zn = zs; W.clear(x-.15, x+.15, z-.15, z+.15); z > -3 and W.block(x, z, .2*s)
acacia(-4.55, -3.1, 1.45); acacia(6.0, -3.6, 1.5, -.2); acacia(-6.6, -7.5, 1.35); acacia(-2.9, -9.5, 1.3, -.25); acacia(7.6, -9.5, 1.5)
W.clay([([cap((0,-.1,0), (.03,1.05,0), .3, .1), cap((.2,-.1,.05), (.26,.62,.05), .2, .08), cap((-.2,-.1,.08), (-.22,.45,.08), .17, .07)], lambda P, n: mix('#b86c50', '#f0b088', ss(n[:,1]*.5+n[:,2]*.4+nz3(P,7)*.4, -.4, .8)))], (-5.2,0,-1.9), 0, voxel=.045, tris=420, prof='stone', clay_amp=.02); W.block(-5.2, -1.9, .4)
bx, bz = -3.75, -5.6; by = W.h(W.x0+bx, bz); W.add([cyl((bx,by-.1,bz), (bx+.05,by+1.1,bz), .15,.1), cyl((bx+.03,by+.9,bz), (bx-.45,by+1.7,bz), .08,.03), cyl((bx+.05,by+1.0,bz), (bx+.5,by+1.55,bz), .07,.03), cyl((bx,by+.6,bz), (bx+.5,by+.95,bz), .05,.02)], lambda P, n: mix('#4a4462', '#8a7c94', ss(n[:,0]*.4+n[:,1]*.5+nz3(P,6)*.4, -.3, .8)), 'wood', res=.35)
W.add([ell((bx+dx,by+dy,bz+.11), r,r*1.2,.03) for dx, dy, r in ((.0,.35,.06), (.05,.7,.045), (-.03,.12,.07), (.28,.86,.035), (-.2,1.3,.035))], '#ff9a4c', 'glow', res=.35)
W.add([ell((bx+dx,by+.06,bz+.35+dz), .16,.07,.1) for dx, dz in ((-.5,0), (.1,.15), (.6,.05), (-.1,-.1))], '#5c5470', 'stone', res=.3); W.add([ell((bx+dx,by+.12,bz+.42+dz), .05,.035,.03) for dx, dz in ((-.5,0), (.12,.15), (.6,.05))], '#ffb45c', 'glow', res=.3)
def kopje(x, z, s, sd):
    q = random.Random(sd); y = W.h(W.x0+x, z); W.clay([([ell((q.uniform(-1.1,1.1)*s, .3*s+.42*s*(k//3), q.uniform(-.3,.3)*s), q.uniform(.5,.8)*s, q.uniform(.34,.5)*s, .55*s, (0,0,q.uniform(-14,14))) for k in range(8)], ROCK)], (x,y-.1,z), 0, voxel=.11*s, tris=420, prof='stone', clay_amp=.03, seed=sd)
kopje(-6.0, -11.5, 1.35, 3); kopje(5.6, -12, 1.5, 6)
W.mark('bui', -4.45, .24, -1.3); shr(W, -4.45, -1.18, .30, c=('#4c6c58','#b8b860')); shr(W, 5.6, -2.4, .45, c=('#4c6c58','#c4bc64')); shr(W, -6.2, -1.2, .4, c=('#4c6c58','#c4bc64'))
def tallgrass(x, z, n=16, h=.62, c0='#a88c4c', c1='#f8e09c'):
    y = W.h(W.x0+x, z); r = W.rs; V_, F_ = [], []
    for k in range(n): a, b, H = x+r.uniform(-.38,.38), z+r.uniform(-.14,.14), h*r.uniform(.65,1.15); l = r.uniform(-.2,.2); q = len(V_); V_ += [(a-.022,y-.05,b), (a+.022,y-.05,b), (a+l*.45+.015,y+H*.6,b), (a+l*.45-.015,y+H*.6,b), (a+l,y+H,b)]; F_ += [(q,q+1,q+2,q+3), (q+3,q+2,q+4)]
    W._two(V_, F_, lambda P, m: mix(c0, c1, ss(P[:,1]-y, .0, h)))
for x, z in ((-5.1,-.8), (-5.8,-.7), (-4.0,-2.7), (-5.9,-2.6), (-3.6,-3.6), (5.9,-.7), (6.6,-1.5), (6.3,-2.9), (-6.9,-3.9), (4.9,-3.6)): tallgrass(x, z)
# ════ c · bờ hồ thời đồ đá
W.zone('c')
W.water(-6.0, .5, -13.5, -3.6, y=-.16, shore=1.1); W.water(-3.2, -2.35, -3.6, -1.75, y=-.16, shore=.5)
HX, HZ = .35, -1.2
hv = [(HX+.72*r*math.cos(a)*(1+.10*math.sin(a*3)), .018+.004*(1-r), HZ+.5*r*math.sin(a)*(1+.10*math.sin(a*3))) for r in (0,.35,.7,1) for a in np.linspace(0, 6.283, 17)[:-1]]
W.mesh(hv, [(j*16+i, j*16+(i+1)%16, (j+1)*16+(i+1)%16, (j+1)*16+i) for j in range(3) for i in range(16)], lambda P, n: mix('#d86a48', '#e8b088', ss(np.hypot((P[:,0]-CX-HX)/.72, (P[:,2]-HZ)/.5)+nz3(P,7)*.2, .55, 1.05)), 'stone', bake=False, smooth_=True, flip_to=(0,1,0)); W.clear(HX-.85, HX+.85, HZ-.6, HZ+.6); W.block(HX, HZ, .5)
# flat working stone where the two special stones lie
W.clay([([box((0,.13,0), .34,.15,.24,.06,(2,14,-3))], ROCK)], (1.42,0,-.86), 0, voxel=.035, tris=320, prof='stone', clay_amp=.012); W.mark('deDa', 1.42, .285, -.84); W.block(1.42, -.86, .34)
# shelter of branches, grass and hides
def shelter(x, z, w=2.6, d=1.5, h=1.75):
    n = 10; T = lambda u: (x-w/2+w*u, h-.12*math.sin(u*math.pi), z)
    for u in (.04, .96): W.add([cap((T(u)[0]-.1, 0, z+.12), (T(u)[0]+.02, h+.18, z-.02), .05, .035), cap((T(u)[0]+.14, 0, z+.05), (T(u)[0]-.02, h+.2, z-.02), .045, .03)], '#a87c5c', 'wood', res=.35)
    W.add(cap(T(0), T(1), .05), '#b88a64', 'wood', res=.35)
    for k in range(n+1): u = k/n; W.add(cap((T(u)[0]+W.rs.uniform(-.05,.05), h+.12, z+.05), (x-w/2+w*u+W.rs.uniform(-.1,.1), .0, z-d), .028, .034), '#c8a07c', 'wood', res=.3)
    V_ = []; m, q = 18, 6
    for j in range(q+1):
        for i in range(m+1): t = j/q; u = i/m; V_.append((x-w/2-.06+(w+.12)*u, (h+.05)*(1-t)+.05*math.sin(i*1.9+j)+.03, z+.02-(d+.05)*t))
    F_ = [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(q) for i in range(m)]; TH = lambda P, n: mix('#b88c48', '#f8dc94', ss(np.sin(P[:,0]*42+nz3(P,3)*3)*.6+nz3(P, 9)*.5, -.5, .6))
    W.mesh([(a,b+.03,c-.03) for a,b,c in V_], F_, TH, 'roofo', bake=False, smooth_=True, flip_to=(0,1,-.6)); W.mesh(V_, F_, lambda P, n: mix(TH(P, n), '#8a8cb0', .25), 'roofo', bake=False, smooth_=True, flip_to=(0,-1,.6))
    for k, (u, c0, c1) in enumerate(((.24,'#7c5248','#c08860'), (.72,'#6c5c78','#b8a0a8'))):   # two hides hung inside
        a = [(-.36,.42), (-.2,.5), (.2,.5), (.36,.42), (.27,.1), (.4,-.36), (.2,-.3), (.0,-.46), (-.2,-.3), (-.4,-.36), (-.27,.1)]; X, Y = x-w/2+w*u, h*.52; W.add(extr([(p[0]*.95, p[1]*.95) for p in a], .03, (0,0,0), (42,0,0)), FUR(c0, c1, 18), at=(X, Y, z-d*.38), res=.5)
    W.block(x, z-d*.6, w/2, d*.42); W.clear(x-w/2-.1, x+w/2+.1, z-d-.1, z+.15)
shelter(3.55, -2.0, 2.7, 1.5, 1.8); W.zn = 'c'; nest(3.1, -2.3, 1.1, .7, '#a86c4c', '#e8b888', 8); nest(4.25, -2.35, .95, .65, '#8a7488', '#d8c0bc', -8)
# flint nodules and flakes, boulders at the lake
def flint(x, z, r=.12, y=None): y = W._floor(x, z) if y is None else y; W.add(ell((x,y+r*.6,z), r*1.2,r*.75,r), lambda P, n: mix('#e4dcd8', '#8898bc', ss(nz3(P, 20)+n[:,1]*.2, -.1, .3)), 'stone', res=.36)
for x, z, r in ((.98,-1.95,.15), (1.95,-.5,.11), (2.15,-.75,.14), (-.62,-1.75,.13), (-.85,-1.55,.1), (1.75,-1.25,.09)): flint(x, z, r)
W.add([extr([(-.05,0), (.03,.03), (.06,-.02), (0,-.045)], .012, (x,.025,z), (90,0,k*50)) for k, (x, z) in enumerate(((1.05,-.55), (1.2,-.45), (1.62,-.4), (1.85,-.98), (.95,-.7), (1.38,-.38)))], '#b4c2dc', 'stone', res=.4)
[handaxe(x, y, z, k*70, 1.25) for k, (x, y, z) in enumerate(((2.5,.02,-1.1), (2.75,.02,-1.35), (-1.35,.02,-1.5)))]
for x, z, r, sy, sd in ((-4.6,-1.2,.62,1.5,11), (-5.25,-1.05,.42,1.0,12), (-3.9,-1.0,.3,.8,13), (5.6,-2.7,.7,1.5,14), (6.2,-1.9,.42,.9,15), (-1.5,-3.2,.34,.8,16), (2.35,-3.6,.4,.8,17), (.95,-4.3,.32,.7,20), (1.1,-3.5,.22,.7,21), (-3.7,-2.6,.26,.8,18), (-1.75,-2.3,.24,.8,19)): boulder(x, z, r, sy, seed=sd)
logseat(-.75, -2.05, 1.05, 14); sticks(2.2, -1.75, 10, .7, yaw=-20)
W.add(lathe(curve([(0,.0), (.12,.0), (.2,.09), (.19,.1), (.1,.03), (0,.03)], 3), (-1.95,.02,-1.25)), '#b87c58', res=.5); [W.ball((-1.95+.07*math.cos(k*1.3), .1, -1.25+.07*math.sin(k*1.3)), .045, ('#c84c6c','#8a4a90')[k%2], res=.28) for k in range(5)]; W.block(-1.95, -1.25, .2)
# straight-tusked elephant and calf at the far shore, deer drinking
def elephant(x, z, s=1.0, yaw=0, y=None, sd=1):
    y = W.h(W.x0+x, z) if y is None else y; G = lambda P, n: mix('#8894b8', '#dcd8dc', ss(n[:,1]*.6+n[:,2]*.35+nz3(P,3)*.25, -.6, .8))
    W.clay([([ell((0,1.1,0), .78,.52,.46), ell((.62,1.35,0), .36,.38,.33), ell((-.45,1.05,0), .42,.46,.42)] + [cap((a,.8,b), (a+.02,.1,b), .17,.15) for a in (-.5,.42) for b in (-.22,.22)] + tube([(.86,1.25,0), (1.02,.9,0), (1.03,.5,0), (1.16,.25,0)], .15, .06) + [cap((-.8,1.2,0), (-.98,.7,.02), .035,.02)], G), ([ell((.55,1.4,q*.36), .22,.30,.05,(0,q*-28,0)) for q in (-1,1)], '#a8a4c0'), ([cap((.86,1.05,q*.15), (1.42,.78,q*.2), .045,.02) for q in (-1,1)], '#fff6e0'), ([ball((.86,1.44,q*.24), .03) for q in (-1,1)], '#3a3048')], (x,y,z), yaw, s, voxel=.045, tris=1300)
elephant(1.75, -5.9, 1.0, 172, sd=1); elephant(3.0, -5.0, .55, 165, sd=2)
def deer(x, z, yaw=0, s=1.0, c='#c88454', drink=False):
    y = W.h(W.x0+x, z); H = (.36,.34) if drink else (.42,.86); W.clay([([ell((0,.5,0), .27,.15,.125), cap((.2,.55,0), (H[0]-.06,H[1]-.02,0), .075,.05), ell((H[0]+.02,H[1],0), .1,.055,.055,(0,0,-24 if drink else -8))] + [cap((a,.45,q*.075), (a,.03,q*.08), .034,.02) for a in (-.18,.17) for q in (-1,1)], lambda P, n: mix(mix(c, '#f0bc8c', ss(n[:,1], -.4, .8)), '#fff4e0', ss(-P[:,1], -.42, -.36)*0+ss(nz3(P,26), .5,.62)*.6)), ([ell((H[0]-.05,H[1]+.05,q*.075), .02,.05,.03) for q in (-1,1)], c), ([tube([(H[0]-.04,H[1]+.05,q*.03), (H[0]-.12,H[1]+.2,q*.08), (H[0]-.02,H[1]+.32,q*.14)], .013) for q in (-1,1)] + [cap((H[0]-.12,H[1]+.2,q*.08), (H[0]-.0,H[1]+.22,q*.09), .011) for q in (-1,1)], '#e8d0a8'), ([ball((H[0]+.02,H[1]+.02,q*.048), .013) for q in (-1,1)], '#3a2a30')], (x,y,z), yaw, s, voxel=.017, tris=900); z > -3 and W.block(x, z, .3, .2)
deer(-5.9, -2.6, -14, 1.05); deer(-1.0, -14.6, 20, 1.3)
for x, z in ((-3.5,-1.55), (-1.95,-1.6), (-2.0,-3.3), (.4,-3.35), (-1.1,-3.4), (-4.6,-3.3), (-5.6,-3.4), (-.4,-3.5), (.75,-3.8), (1.0,-5.0), (.9,-5.7)): reeds(W, x, z, 9, .7)
for x, z in ((-5.9,-.7), (5.1,-.75), (6.7,-.9), (-4.2,-.6), (2.9,-3.4)): tallgrass(x, z, 14, .5, '#a8963c', '#f4e08c')
W.tree(6.0, -4.4, 1.25, 'birch'); W.tree(5.0, -5.8, 1.15, 'birch'); W.tree(-6.7, -3.4, 1.2, 'birch'); W.tree(7.4, -3.0, 1.1, 'birch'); W.tree(-7.2, -5.6, 1.3, 'pine'); W.tree(7.2, -7.2, 1.4, 'pine'); W.tree(3.9, -9.0, 1.3, 'pine')
shr(W, 5.0, -3.3, .42, fl='#e8604c'); shr(W, -5.6, -1.9, .42, fl='#e8604c'); shr(W, 6.9, -2.1, .4)
W.zone('all', 0); W.foot.append((-8.5, 8.5, -15, -4.2)); W.orchard(('round','pine'), n=6); W.foot.pop(); forest_dry(W, .9, ('round','pine','round')); W.mountains('mesa', amp=.75)
slim(W); W.finish(bake='nobake' not in sys.argv)
