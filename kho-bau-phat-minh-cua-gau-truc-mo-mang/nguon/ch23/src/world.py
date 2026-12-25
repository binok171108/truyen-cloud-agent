import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch23', zones=dict(a=-12, b=0, c=12), theme='alpine', seed=23, path='dirt'); track(W)
SPOT = lambda c0, c1, sd: (lambda P, n: np.where((nz3(P, 7, sd) > .18)[:,None], hexrgb(c1), hexrgb(c0)))
def cow(x, z, yaw=0, s=1.0, c1='#6a5464', graze=False, y=None):   # round friendly cow, own design (about 1 m long)
    y = W.h(W.x0+x, z) if y is None else y; H = (.62,.4) if graze else (.6,.86)
    WH = lambda P, n: mix('#e8dcd8', '#fffdf8', ss(n[:,1]+n[:,2]*.3, -.8, .5))
    W.add([ell((0,.6,0), .46,.27,.24), ell((.3,.66,0), .2,.2,.19), cap((.36,.7,0), (H[0]-.04,H[1]-.02,0), .13,.11), ell((H[0],H[1],0), .125,.12,.12)], WH, at=(x,y,z), yaw=yaw, scale=s, res=.42)
    W.add([ell((-.12,.68,q*.155), .15,.13,.085,(q*-14,0,12)) for q in (-1,1)]+[ell((.2,.72,q*.13), .1,.085,.075) for q in (-1,1)]+[ell((-.34,.66,q*.08), .1,.09,.1) for q in (-1,1)]+[ell((H[0]-.02,H[1]+.045,.055), .07,.07,.07)], c1, at=(x,y,z), yaw=yaw, scale=s, res=.27)
    W.add([ell((H[0]+.1,H[1]-.05,0), .075,.065,.09)], '#f8b8b4', at=(x,y,z), yaw=yaw, scale=s, res=.35)
    W.add([ell((H[0]-.02,H[1]+.06,q*.14), .035,.03,.065) for q in (-1,1)], c1, at=(x,y,z), yaw=yaw, scale=s, res=.28); W.add([cap((H[0]-.03,H[1]+.1,q*.06), (H[0]-.01,H[1]+.17,q*.085), .02,.01) for q in (-1,1)], '#f0dcb0', at=(x,y,z), yaw=yaw, scale=s, res=.25)
    W.add([ell((H[0]+.085,H[1]+.03,q*.075), .018,.022,.016) for q in (-1,1)]+[ell((H[0]+.165,H[1]-.045,q*.035), .01,.012,.012) for q in (-1,1)], '#3a2c38', at=(x,y,z), yaw=yaw, scale=s, res=.25); W.add([cap((a,.42,b), (a,.04,b), .055,.045) for a in (-.3,.3) for b in (-.12,.12)], '#fff4e8', at=(x,y,z), yaw=yaw, scale=s, res=.3); W.add([ell((-.1,.36,0), .11,.08,.1)], '#f8b8b4', at=(x,y,z), yaw=yaw, scale=s, res=.3)
    W.add([cap((-.45,.68,0), (-.53,.36,.02), .015), ell((-.535,.32,.02), .035,.06,.035)], c1, at=(x,y,z), yaw=yaw, scale=s, res=.25); W.add([ball((H[0]-.13,H[1]-.16,0), .04)], '#f0b84a', at=(x,y,z), yaw=yaw, scale=s, res=.3)
    if z > -3: W.block(x, z, .42*s, .26*s, yaw)
def can(x, z, s=1.0, y=None): y = W._floor(x, z) if y is None else y; W.add(lathe([(.13*s,0), (.14*s,.03*s), (.14*s,.3*s), (.075*s,.38*s), (.075*s,.43*s), (.1*s,.44*s), (.1*s,.47*s), (0,.48*s)], (x,y,z)), lambda P, n: mix('#8ea8bc', '#f4fafc', ss(n[:,0]*.7+n[:,1]*.5+.2, -.5, .8)), 'trim', res=.42); W.block(x, z, .14*s)
def bottle(x, y, z, s=1.0, lid='#e8705c'): W.add(lathe([(.045*s,0), (.048*s,.12*s), (.02*s,.17*s), (.02*s,.2*s), (0,.2*s)], (x,y,z)), '#fffdf8', 'trim', res=.32); W.cyl((x,y+.195*s,z), .025*s, .02*s, lid, res=.3)
def carton(x, y, z, s=1.0, c='#5aa8d4', yaw=0): W.box((x,y+.08*s,z), (.085*s,.16*s,.065*s), '#fffaf0', 'trim', rot=(0,yaw,0)); W.box((x,y+.055*s,z), (.089*s,.07*s,.069*s), c, 'trim', rot=(0,yaw,0))
# ── a · bàn dã ngoại trên đồng cỏ
W.zone('a')
W.room(2.0, -.5, w=2.9, d=2.2, h=2.1, wall=('clapboard', '#fff0cc'), floor=('deck', '#fff4e0'), roof=('shingle', '#6fa8b8'), side=.55, posts='#fffaf0', beam='#4a8ca4', ridge='#4a8098'); ZB = -2.7+.04
W.sign('Chòi dã ngoại', (2.0, 2.3, -.06), 1.5, .3, bg='#4f8a74', edge='#3a6a5a')
W.box((1.05, .72, -2.35), (.62, 1.34, .52), '#8fd0d4', 'trim'); W.box((1.05, 1.06, -2.08), (.58, .6, .03), '#a8e0e0', 'trim'); W.box((1.05, .42, -2.08), (.58, .6, .03), '#a8e0e0', 'trim'); [W.add([cap((.83,y-.12,-2.05), (.83,y+.12,-2.05), .016)], '#fffaf0', res=.35) for y in (1.02,.5)]; W.block(1.05, -2.35, .34, .28); W.box((1.12,1.12,-2.06), (.12,.1,.02), '#ffd97a', 'trim'); W.vase(1.05, 1.39, -2.35, '#f0a0b0', '#ffd85a')
W.shelf(2.15, -2.5, .95, 1.35, .28, 3, fill='none', col='#f0d4a4')
for k in range(3):
    for q in range(4): y0 = .1+.433*k; (carton if (k+q) % 3 else bottle)(1.8+.23*q, y0, -2.48, 1.55 if (k+q) % 3 else 1.35, *([('#5aa8d4','#f0907c','#7cbf8c','#f0b84a')[(k+q)%4]] if (k+q) % 3 else []))
W.picture(2.15, 1.72, ZB, .55, .38, 'hill', '#4a94a8'); W.curtain(2.95, 1.4, ZB, .5, .8, '#f29e8c'); W.window(2.95, 1.4, -2.7, .45, .7); W.hanglamp(1.7, 1.62, -1.5, '#f0a84c', .3); rug(W, 2.0, -1.2, 1.9, .95, '#8cc0a0', '#fff6e4', '#4a8ca4'); W.clock(1.55, 1.7, ZB, .13, '#e07a64')
# bàn dã ngoại, khăn ca rô, dù che
W.table(-.85, -1.15, 1.75, .78, .5, col='#d8ac74', leg='#a87c58', id='banPicnic'); T = .505; W.box((-.85, T, -1.15), (1.8, .012, .84), '#fffaf0', 'trim')
V_, F_ = [], []
for i in range(13):
    for j in range(6):
        if (i+j) % 2 == 0: b = len(V_); x0, z0 = -1.75+i*.1385, -1.57+j*.14; V_ += [(x0,T+.0085,z0+.14), (x0+.1385,T+.0085,z0+.14), (x0+.1385,T+.0085,z0), (x0,T+.0085,z0)]; F_.append((b,b+1,b+2,b+3))
W.mesh(V_, F_, '#f08c7c', 'trim', flip_to=(0,1,0)); [W.box((-.85+.1385*(k-6), .455, -.726), (.1385,.1,.01), '#f08c7c' if k % 2 else '#fffaf0', 'trim') for k in range(13)]
W.cyl((-.85,.5,-1.45), .025, 1.45, '#fffaf0', prof='trim', res=.35)
for k in range(10):
    a, b = 2*math.pi*k/10, 2*math.pi*(k+1)/10; c = '#4a9cb4' if k % 2 else '#fffaf0'; q = lambda t, r, y: (-.85+math.cos(t)*r, y, -1.45+math.sin(t)*r*.8); W.mesh([(-.85,2.3,-1.45), q(a,1.15,1.86), q(b,1.15,1.86)], [(0,1,2)], c, 'trim', flip_to=(0,1,0), bake=False); W.mesh([(-.85,2.28,-1.45), q(a,1.15,1.84), q(b,1.15,1.84)], [(0,1,2)], '#dcecf0' if k % 2 == 0 else '#86bccc', 'trim', flip_to=(0,-1,0), bake=False)
W.add([ell((-1.4,.56,-1.38), .15,.07,.1)], '#e0a860', res=.4); W.add([cap((-1.46+.06*k,.62,-1.36), (-1.42+.06*k,.625,-1.3), .012) for k in range(3)], '#fff0cc', res=.3); W.cyl((-.42,.51,-1.42), .12, .02, '#fffaf0', res=.5); W.add([ball((-.46,.57,-1.44), .05), ball((-.37,.565,-1.4), .046)], '#e8604c', res=.35); W.add([ball((-.41,.57,-1.48), .045)], '#8cc054', res=.35)
W.bench(-2.55, -1.75, 1.2, '#5a94b0'); W.tree(-2.9, -3.1, 1.15)
for x, z, yaw, g in ((-4.6,-1.9,25,False), (-5.4,-5.6,178,False), (4.6,-3.3,200,True), (-1.0,-5.0,-8,False)): cow(x, z, yaw, 1.05 if z > -3 else 1.15, graze=g)
W.fence(-6.6, -4.0, 4.9, -4.0, 'rail'); W.house(5.9, -6.6, w=4.0, d=3.4, wh=2.3, rh=4.3, wall=('clapboard', '#e88474'), roof=('shingle', '#8ca4b8')); W.box((5.9, .95, -6.55), (1.5, 1.8, .06), '#fffaf0', 'trim'); W.box((5.9, .95, -6.51), (1.3, 1.65, .05), '#5a8ca4', 'trim'); W.window(5.9, 2.95, -6.6, .6, .6)
W.tree(-6.4, -2.6, 1.0, 'pine'); W.tree(-7.4, -4.0, 1.2, 'pine'); W.tree(4.4, -5.0, 1.0, 'pine'); shr(W, -5.8, -1.3, .36, fl='#ffffff'); pt(W, 3.65, -.7, .2, .32, '#4a88a6', fl='#ffd85a'); shr(W, 4.5, -1.6, .4, fl='#c8a0ec'); can(-3.25, -.95, .9)
# ── b · trại sữa và bàn thợ của chú Erik (Thụy Điển, thập niên 1940)
W.zone('b')
W.room(.35, -.4, w=4.4, d=2.6, h=2.25, wall=('clapboard', '#fff2d4'), floor=('deck', '#fff2dc'), roof=('shingle', '#88a4b8'), side=.6, posts='#e07a68', beam='#e07a68', back_window=[(.05, 1.4, .95, .85)], ridge='#6a8ca4'); ZB = -3.0+.04
W.sign('Xưởng hộp giấy 1944', (.35, 2.46, .04), 2.1, .34, bg='#4a7f98', edge='#35627a')
W.table(.2, -1.4, 2.1, .66, .54, col='#e8c088', leg='#4a8ca4', id='banHop'); rug(W, .3, -.95, 2.5, 1.0, '#7cb0c4', '#fff6e4', '#e89080')
W.shelf(-1.35, -2.82, .85, 1.7, .3, 4, fill='none', col='#f0d4a4'); W.shelf(2.0, -2.82, .9, 1.7, .3, 4, fill='none', col='#f0d4a4')
for k in range(4):
    y0 = .1+.413*k
    if k % 2: [bottle(-1.62+.18*q, y0, -2.8, 1.3, ('#e8705c','#4a94ac')[k//2]) for q in range(4)]
    else: [W.add([cyl((-1.58+.24*q,y0,-2.8), (-1.58+.24*q,y0+.2,-2.8), .085)], ('#fff6e4','#f6d8a0','#cfe4ec')[q], res=.4) for q in range(3)]; [W.add([cyl((-1.58+.24*q,y0+.2,-2.8), (-1.58+.24*q,y0+.205,-2.8), .03)], '#a87c58', res=.4) for q in range(3)]
    if k in (0, 2): W.books(1.85, y0, -2.8, 5, 1.0); W.box((2.22,y0+.09,-2.8), (.26,.18,.2), '#8cc0d0')
    else: [W.mesh([(1.72+.2*q-.08,y0,-2.72),(1.72+.2*q+.08,y0,-2.72),(1.72+.2*q,y0+.15,-2.72),(1.72+.2*q,y0+.01,-2.88)], [(0,1,2),(1,3,2),(3,0,2)], ('#fff6e4','#f0b84a','#e88a7a','#7cb8d0')[(k+q)%4], 'trim') for q in range(4)]
W.curtain(.4, 1.4, ZB, .95, .85, '#f0b46c'); W.picture(-.55, 1.6, ZB, .5, .4, 'flower', '#4a94a8'); W.hanglamp(.2, 1.76, -1.7, '#4a94a8', .33); W.clock(1.22, 1.72, ZB, .15, '#e07a64'); W.wallshelf(1.22, 1.22, ZB, .55, 'jars')
W.add([cyl((1.0,.54,-1.6), (1.0,.62,-1.6), .07)], '#f0b84a', res=.42); W.add([cap((.98+.025*k,.6,-1.6), (.96+.04*k,.76,-1.6), .008) for k in range(3)], '#e87a6a', res=.3)
W.house(-5.2, -3.2, w=4.2, d=3.4, wh=2.4, rh=4.5, wall=('clapboard', '#ec8674'), roof=('shingle', '#88a4b8'), base='#d8d4c8'); W.box((-5.2, .98, -3.16), (1.62, 1.9, .06), '#fffaf0', 'trim'); W.box((-5.2, .95, -3.12), (1.46, 1.76, .05), '#4f8098', 'trim'); W.add([box((-5.2,.95,-3.08), .98,.05,.015,.004,(0,0,50*q)) for q in (-1,1)], '#fffaf0', 'trim', res=.4); W.window(-6.55, 1.3, -3.2, .6, .7); W.window(-3.85, 1.3, -3.2, .6, .7); W.window(-5.2, 3.1, -3.2, .7, .65)
W.add([cyl((-7.7,0,-4.6), (-7.7,3.5,-4.6), .8)], '#e8e4d8', 'stone', 'clapboard', res=.6); W.add([ell((-7.7,3.5,-4.6), .85,.6,.85)], '#7ca0b4', 'roof', res=.5); W.clear(-8.5, -6.9, -5.4, -3.8)
cow(-3.55, -1.35, 160, 1.05); cow(5.2, -2.5, 205, 1.1, graze=True); cow(4.6, -5.4, 20, 1.15, c1='#b87c5c'); can(-2.35, -1.2, 1.05); can(-2.65, -1.0, .95); can(2.95, -1.0, 1.0)
W.add([ell((-4.9,.35,-1.75), .62,.42,.5)], lambda P, n: mix('#d8a048', '#ffe08c', ss(np.sin(P[:,0]*40+P[:,1]*9)*.5+n[:,1]*.7, -.6, .9)), 'foliage', res=.5); W.block(-4.9, -1.75, .6, .45); W.add([cap((-4.55,.1,-1.45), (-4.3,1.15,-1.6), .02)], '#b08058', res=.3)
W.fence(3.6, -3.4, 8.0, -3.4, 'picket'); W.tree(6.9, -2.2, 1.05); W.tree(3.6, -4.6, 1.0, 'pine'); pt(W, -2.05, -.55, .2, .32, '#4a88a6', fl='#f27a6a'); pt(W, 2.75, -.55, .19, .3, '#4a88a6', fl='#ffd85a'); shr(W, 3.9, -1.7, .38, fl='#f29eb6'); shr(W, -6.6, -1.8, .4, fl='#ffffff')
# ── c · nhà máy sữa (khoảng năm 1961)
W.zone('c')
W.room(0, -.35, w=5.6, d=3.0, h=2.35, wall=('clapboard', '#e8f4f2'), floor=('floortile', '#eaf2f0'), roof=('slate', '#8fb0c8'), rtype='flat', side=.6, posts='#fffaf0', beam='#4a94a8'); ZB = -3.35+.04
W.sign('Nhà máy sữa', (0, 2.7, .02), 1.8, .36, bg='#4a94a8', edge='#35728a'); W.box((0, .62, ZB), (5.5, .06, .03), '#7cc0cc', 'trim'); [W.box((-2.55+.34*k, .3, ZB-.005), (.32,.52,.02), ('#bfe2e2','#e0f2f0')[k%2], 'trim') for k in range(16)]
STEEL = lambda P, n: mix('#7c98b0', '#f8fcfe', ss(n[:,0]*.7+n[:,1]*.45+n[:,2]*.25, -.6, .8))
for x, c in ((-1.95, '#e8705c'), (1.95, '#4a94c4')):   # hai bồn sữa lớn
    W.add(lathe([(0,.32), (.2,.34), (.46,.5), (.46,1.5), (.25,1.72), (0,1.76)], (x,0,-2.65)), STEEL, 'trim', res=.62); W.add([cap((x+a*.32,.02,-2.65+b*.25), (x+a*.32,.5,-2.65+b*.25), .035) for a in (-1,1) for b in (-1,1)], '#8ca4b8', res=.35); W.add(ring((x,1.42,-2.65), .465,.018,n=18), c, res=.3); W.add(ring((x,.6,-2.65), .465,.018,n=18), c, res=.3); W.block(x, -2.65, .48)
    W.add([cyl((x-.1,1.1,-2.21), (x-.1,1.1,-2.17), .09)], '#fffaf0', res=.42); W.add([cap((x-.1,1.1,-2.16), (x-.06,1.15,-2.16), .008)], '#e0604c', res=.3); W.box((x+.2,1.02,-2.2), (.14,.2,.03), c, 'trim')
P0 = [(-1.95,1.74,-2.65), (-1.95,2.02,-2.85), (-1.2,2.02,-3.18), (1.2,2.02,-3.18), (1.95,2.02,-2.85), (1.95,1.74,-2.65)]; W.add([cap(P0[i],P0[i+1],.045) for i in range(5)], STEEL, 'trim', res=.4)
for q, (y, c) in enumerate(((1.78,'#f08c7c'), (1.62,'#7cb8dc'))): W.add([cap((-1.42,y,-3.24), (1.42,y,-3.24), .032)], c, 'trim', res=.35); [W.add(ring((x,y,-3.16), .055,.014,axis='z',n=10), '#ffd166', res=.28) for x in (-.9+.3*q, .7+.3*q)]
W.box((0, 1.2, ZB+.01), (1.3,.56,.03), '#4a8ca4', 'trim'); W.box((0, 1.2, ZB+.02), (1.2,.47,.03), '#fffaf0', 'trim'); Q = ZB+.045   # tranh: nóng, nguội, đóng hộp
W.add([ell((-.4,1.2,Q), .11,.13,.006), ell((-.4,1.32,Q), .05,.08,.006)], '#f27a5c', 'trim', res=.42); W.add([ell((-.4,1.17,Q+.006), .055,.07,.005)], '#ffd166', 'trim', res=.4); W.add([box((0,1.2,Q), .13,.012,.005,.003,(0,0,a)) for a in (0,60,120)], '#5aa8dc', 'trim', res=.4); W.box((.4,1.18,Q), (.15,.24,.012), '#7cc0a4', 'trim'); W.box((.4,1.22,Q+.006), (.15,.07,.012), '#fffaf0', 'trim'); W.add([cap((x-.05,1.2,Q), (x+.05,1.2,Q), .009) for x in (-.2,.2)], '#4a7a9c', 'trim', res=.3)
W.table(-.05, -1.45, 2.4, .68, .54, col='#f4f8f8', leg='#7c9cb4', id='banMay'); rug(W, 0, -.9, .01, .01) if 0 else None
# băng chuyền có hộp sữa
W.box((2.05,.42,-1.15), (1.15,.08,.36), '#5a7a94', 'trim'); W.box((2.05,.475,-1.15), (1.15,.03,.3), '#3f5a74', 'trim'); W.add([cap((2.05+a*.48,.02,-1.15+b*.13), (2.05+a*.48,.4,-1.15+b*.13), .03) for a in (-1,1) for b in (-1,1)], '#8ca4b8', res=.35); [carton(1.65+.27*k, .49, -1.15, 1.35, ('#5aa8d4','#f0907c','#7cbf8c','#f0b84a')[k]) for k in range(4)]; W.block(2.05, -1.15, .6, .2)
W.shelf(-1.05, -3.12, .7, .55, .24, 1, fill='boxes', col='#f4f4ec') if 0 else None; W.hanglamp(-.9, 1.82, -1.8, '#4a94a8', .34); W.hanglamp(.9, 1.82, -1.8, '#4a94a8', .34); can(-2.35, -1.15, 1.05); can(-2.05, -.95, .95); W.crate(-2.4, -1.65, .36, col='#f0b84a')
def truck(x, z):   # xe chở sữa bồn tròn, dáng tự vẽ
    W.add([ell((x+.32,.72,z), .72,.34,.33)], STEEL, res=.55); W.add([box((x+.32,.38,z), .8,.05,.28,.02)], '#4a7a98', res=.4); W.add([box((x-.72,.6,z), .26,.3,.31,.1)], '#4a94c4', res=.5); W.box((x-.76,.74,z+.315), (.26,.22,.02), '#e4f6fc', 'trim'); W.box((x-.985,.74,z), (.02,.22,.46), '#e4f6fc', 'trim'); W.box((x+.32,.72,z+.335), (.34,.24,.02), '#fffaf0', 'trim'); W.add([ell((x+.27,.75,z+.348), .06,.045,.006), ell((x+.38,.68,z+.348), .05,.035,.006)], '#6a5464', res=.35)
    for s in (-.72,.1,.72): W.add([cyl((x+s,.19,z+.24), (x+s,.19,z+.36), .19)], '#4a5068', res=.48); W.add([cyl((x+s,.19,z+.35), (x+s,.19,z+.375), .1)], '#fff6e4', res=.42)
    W.add([ball((x-.98,.42,z+.2), .05)], '#ffe49a', res=.38); W.block(x, z, 1.05, .42); W.clear(x-1.1, x+1.1, z-.45, z+.45)
truck(4.75, -1.4); W.box((6.0,1.5,-5.2), (4.6,3.0,2.8), '#fff0dc', prof='architecture', tex='clapboard'); W.box((6.0,3.05,-5.2), (4.9,.18,3.1), '#6fa8b8', 'trim'); [W.window(x, 1.85, -3.8, .8, .8, glow=True) for x in (4.5,6.0,7.5)]; W.box((6.0, .62, -3.78), (4.5,.1,.04), '#4a94a8', 'trim'); W.clear(3.6, 8.4, -6.7, -3.7); W.block(6.0, -5.0, 2.4, 1.3); W.box((8.0, 3.6, -5.6), (.5,4.6,.5), '#f0c0a8', 'stone', 'brick')
W.add([cyl((-4.0,.35,-3.4), (-4.0,2.7,-3.4), .62)], STEEL, 'trim', res=.6); W.add([ell((-4.0,2.7,-3.4), .62,.36,.62)], STEEL, 'trim', res=.45); W.add([cyl((-5.5,.35,-3.6), (-5.5,2.3,-3.6), .62)], STEEL, 'trim', res=.6); W.add([ell((-5.5,2.3,-3.6), .62,.36,.62)], STEEL, 'trim', res=.45); [W.add(ring((x,y,-3.5+.1*(x > -5)), .63,.03,n=16), c, res=.3) for x, y, c in ((-4.0,2.2,'#4a94c4'), (-5.5,1.8,'#e8705c'))]; W.add([cap((x+q*.45,0,-3.1), (x+q*.45,.6,-3.2), .05) for x in (-4.0,-5.5) for q in (-1,1)], '#7c94ac', res=.3); W.block(-4.75, -3.5, 1.4, .65); W.clear(-6.2, -3.3, -4.3, -2.8)
W.lamp(-3.25, -.65, 2.1, '#4f7c94'); W.bench(-4.6, -1.4, 1.3, '#5a94b0'); pt(W, 3.05, -.6, .2, .32, '#4a88a6', fl='#f27a6a'); W.tree(-6.9, -2.3, 1.0, 'pine'); W.tree(7.2, -2.4, 1.05); shr(W, -6.0, -1.7, .38, fl='#f29eb6'); pt(W, -3.6, -1.7, .2, .32, '#4a88a6', fl='#ffd85a')
W.zone('all', 0); W.orchard(kinds=('round','pine'), n=6); W.forest(density=.62, kinds=('pine','round')); W.mountains('alps')
report(); W.finish(bake='nobake' not in sys.argv)
