import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
AX, BX, CX = -13, 0, 13
def hill(x, z, y): return y+float(ss(-(z+9.5), 0, 6))*float(ss(4.5-abs(x-CX), -3, 2))*1.2
W = World('/home/user/book/ch31', zones=dict(a=AX, b=BX, c=CX), theme='desert', seed=31, path='sand', theme_over=dict(density=.2), ground=hill)
small(W)
BLUE = '#3c7ea8'; TEAL = '#3a8a96'; TURQ = '#35b4b8'; RED = '#c8584c'; CREAM = '#fdf0d4'
CLAY = lambda P, n: mix('#b8765a', '#f0bc94', ss(n[:,1]*.6+n[:,2]*.4+nz3(P, 6)*.35, -.6, .9))
def date(x, z, s=1.0): palm(W, x, z, s)
def envelope(x, y, z, w=.2, c='#fffaf0', seal='#e0584c', rot=0): W.add(box((x,y,z), w/2, w*.34, .006, .003, (0,0,rot)), c, res=.3); W.add([cyl((x-w*.46,y+w*.30,z+.008), (x,y-w*.02,z+.010), .005), cyl((x+w*.46,y+w*.30,z+.008), (x,y-w*.02,z+.010), .005)], '#d8c4a8', res=.15); W.add(cyl((x,y-w*.03,z+.006), (x,y-w*.03,z+.016), w*.09), seal, res=.3)
def dove(x, y, z, yaw=0, s=1.0): W.add([ell((0,.09*s,0), .10*s,.07*s,.065*s,(0,0,12)), ball((.085*s,.165*s,0), .045*s), ell((-.12*s,.085*s,0), .07*s,.018*s,.04*s,(0,0,-10))], lambda P, n: mix('#d4dcf0', '#ffffff', ss(n[:,1], -.5, .6)), at=(x,y,z), yaw=yaw, res=.3); W.add([cap((.125*s,.165*s,0), (.155*s,.155*s,0), .010*s,.003*s)]+[ball((.105*s,.18*s,q*.036*s), .009*s) for q in (-1,1)], '#e8944c', at=(x,y,z), yaw=yaw, res=.25)
def bowl(x, y, z, r, c, fill=None): W.add(lathe([(0,0), (r*.5,0), (r*.95,r*.6), (r,r*.66), (r*.9,r*.64), (r*.45,.02), (0,.02)], (x,y,z)), c, res=.42); fill and W.add(ell((x,y+r*.5,z), r*.85,r*.22,r*.85), fill, res=.4)
def bigjar(x, z, r=.3, h=.85, c='#d89468', band=BLUE, y=None):
    y = W._floor(x, z) if y is None else y
    def col(P, n): t = (P[:,1]-y)/h; a = np.arctan2(P[:,2]-z, P[:,0]-W.x0-x); m = np.where((np.abs(t-.58) < .055)[:,None], hexrgb(band), mix(mix(c, '#8a5a52', .25), mix(c, '#ffffff', .28), ss(n[:,1]*.5+n[:,2]*.5, -.6, .9))); return np.where(((np.abs(t-.72) < .02) | (np.abs(t-.46) < .018))[:,None], hexrgb('#fff2d4'), m)
    W.add(lathe(curve([(r*.35,0), (r*.75,h*.2), (r,h*.52), (r*.8,h*.82), (r*.42,h*.92), (r*.5,h), (0,h*.96)], 2), (x,y,z), n=16), col, res=.5); W.block(x, z, r); W.clear(x-r, x+r, z-r, z+r)
# ════ a · chòi thư từ
W.zone('a')
W.water(-8.2, 7.4, -12.5, -6.6, y=-.16, shore=1.3)
x0, x1, zf, zb = -1.75, 2.05, -.62, -2.75; xm, zm = (x0+x1)/2, (zf+zb)/2
W.mesh([(x0-.2,.07,zf+.15), (x1+.2,.07,zf+.15), (x1+.2,.07,zb-.2), (x0-.2,.07,zb-.2)], [(0,1,2,3)], '#ffffff', 'wood', 'deck', flip_to=(0,1,0)); W.box((xm,.03,zf+.17), (x1-x0+.44,.09,.08), '#a87c58', 'wood'); W.deck(x0-.2, x1+.2, zb-.2, zf+.15, .07); W.clear(x0-.3, x1+.3, zb-.3, zf+.25)
for x in (x0, x1):
    for z in (zf, zb): W.cyl((x,.05,z), .055, 2.0, '#fffaf0', prof='trim', res=.4); W.cyl((x,.05,z), .09, .16, BLUE, prof='trim', res=.4); W.block(x, z, .1)
A0 = (xm, 3.15, zm); E = [(x0-.4,1.98,zf+.42), (x1+.4,1.98,zf+.42), (x1+.4,1.98,zb-.35), (x0-.4,1.98,zb-.35)]
for i in range(4):   # striped pyramid roof with a scalloped edge
    a, b = E[i], E[(i+1)%4]; n = 10 if i % 2 == 0 else 6; L = lambda t: tuple(a[k]+(b[k]-a[k])*t for k in range(3)); nr = ((a[0]+b[0])/2-A0[0], 1.4, (a[2]+b[2])/2-A0[2])
    for k in range(n):
        p, q, c = L(k/n), L((k+1)/n), ('#4a96b8','#fff8ea')[k%2]; W.mesh([p, q, A0], [(0,1,2)], c, 'roofo', flip_to=nr, bake=False); W.mesh([p, q, A0], [(0,1,2)], '#dcecf0' if k%2 else '#a8d0e0', 'trim', flip_to=(-nr[0],-1.4,-nr[2]), bake=False)
        m = tuple((p[j]+q[j])/2 for j in range(3)); W.mesh([p, q, (q[0],q[1]-.12,q[2]), (m[0],m[1]-.2,m[2]), (p[0],p[1]-.12,p[2])], [(0,1,2,3,4)], ('#fff8ea','#ef8468')[k%2], 'trim', flip_to=(nr[0],0,nr[2]), bake=False)
W.cyl((xm,3.1,zm), .03, .55, '#fffaf0', res=.3); dove(xm, 3.6, zm, 20, 1.5)
W.sign('Chòi Thư Từ', (xm, 1.72, zf+.46), 1.5, .32, bg=BLUE, edge='#2c5f80')
# pigeon holes full of letters, writing desk, stools, rug, inkwells, string of letters
sx, sz, sw, sh, sd = .62, -2.62, 2.3, 1.42, .26; W.box((sx,.07+sh/2,sz-sd/2), (sw,sh,.03), '#e8c8a4', 'prop', bake=False)
for k in range(7): W.box((sx-sw/2+sw*k/6,.07+sh/2,sz), (.035,sh,sd), '#fbe0b4', 'prop', bake=False)
for k in range(5): W.box((sx,.07+.02+(sh-.02)*k/4,sz), (sw,.035,sd), '#fbe0b4', 'prop', bake=False)
r = random.Random(5); PC = ['#fffaf0','#ffe6c0','#c8e6f4','#f8ccd0','#d8ecc8']
for i in range(6):
    for j in range(4):
        X, Y = sx-sw/2+sw*(i+.5)/6, .07+.05+(sh-.02)*j/4
        if (i*3+j*5) % 7 == 0: W.add([cyl((X-.06+.05*k, Y+.03, sz+.1), (X-.06+.05*k, Y+.03, sz-.08), .025) for k in range(3)], r.choice(PC), res=.35); continue
        for k in range(3): W.box((X-.07+.06*k, Y+.11, sz+.02), (.02,.2+.03*r.random(),.16), r.choice(PC), rot=(0,0,r.uniform(-9,4)))
W.table(.55, -1.65, 1.75, .56, .55, id='banViet', col='#e8c08c', leg=BLUE); ty = .62; W.add([box((.35,ty+.008,-1.62), .17,.006,.12,.003,(0,8,0)), box((.42,ty+.018,-1.60), .16,.005,.115,.003,(0,-6,0))], '#fffaf0', res=.3); W.add(lathe([(0,0), (.05,0), (.055,.05), (.03,.07), (.032,.085), (0,.08)], (.78,ty,-1.72)), '#3f7ca8', res=.5); W.add([cap((.79,ty+.07,-1.72), (.86,ty+.30,-1.76), .006), ell((.865,ty+.27,-1.765), .018,.075,.006,(0,0,-16))], '#fff4e0', res=.35); [envelope(1.08+.03*k, ty+.045+.0*k, -1.55-.05*k, .22, PC[k], '#e0584c', 0) for k in range(3)]; W.add(cyl((.1,ty,-1.75), (.1,ty+.12,-1.75), .045), '#ef8468', res=.45); W.add([cap((.1+.012*k,ty+.1,-1.75), (.1+.03*k-.02,ty+.26,-1.76), .008) for k in range(-1,2)], '#f2c45c', res=.3)
rug2(W, .4, -1.05, 2.2, .5, '#5aa0b8', '#fff2dc', '#ef9a70'); W.hanglamp(.15, 1.62, -1.6, '#ef8468', .3)
def stool(x, z, c): y = W._floor(x, z); W.add(cyl((x,y+.3,z), (x,y+.35,z), .16), c, res=.5); W.add([cap((x+a*.1,y,z+b*.1), (x+a*.07,y+.3,z+b*.07), .018) for a in (-1,1) for b in (-1,1)], '#c49464', res=.3); W.block(x, z, .16)
stool(-.95, -1.55, '#ef8468'); stool(1.72, -1.95, '#f2c45c')
pts = [(x0+(x1-x0)*t, 1.66-.13*math.sin(math.pi*t), zf+.05) for t in np.linspace(0,1,9)]; W.add([cyl(a, b, .007) for a, b in zip(pts[:-1], pts[1:])], '#fff4e0', res=.2)
[(envelope(x, 1.60-.13*math.sin(math.pi*(x-x0)/(x1-x0))-.09, zf+.06, .23, c, q, rr), W.box((x, 1.665-.13*math.sin(math.pi*(x-x0)/(x1-x0)), zf+.075), (.02,.05,.02), '#c49464')) for x, c, q, rr in ((-1.42,'#fffaf0','#e0584c',4), (-1.05,'#ffe0b8','#4a96b8',-5), (1.38,'#cfe8f4','#e0584c',5), (1.75,'#fffaf0','#4a96b8',-4))]
# dovecote, mail box, hand cart with parcels, domed clay house, bench
cx, cz = -4.15, -2.1; W.cyl((cx,0,cz), .09, 1.15, '#c49464', prof='wood', res=.4); W.add(lathe([(.0,0), (.58,.0), (.58,.05), (.46,.06), (.44,.72), (0,.72)], (cx,1.15,cz), n=16), '#fffaf0', 'architecture', res=.5); W.add(lathe([(.66,0), (.62,.05), (0,.62)], (cx,1.86,cz), n=16), '#e8785c', 'roofo', res=.5)
for k in range(5): a = math.radians(30+30*k); W.add(cyl((cx+math.cos(a)*.44, 1.52+.0*k, cz+math.sin(a)*.44), (cx+math.cos(a)*.455, 1.52, cz+math.sin(a)*.455), .08), '#4a5c80', res=.4)
[dove(x, y, z, yw) for x, y, z, yw in ((cx-.38,1.2,cz+.36,200), (cx+.3,1.2,cz+.42,-20), (cx-.15,2.38,cz+.02,170), (-3.35,.02,-1.25,-30), (-3.75,.02,-.95,190))]; W.block(cx, cz, .3)
mx, mz = 2.95, -.95; W.add([box((mx,.62,mz), .24,.3,.2,.03), cyl((mx-.24,.92,mz), (mx+.24,.92,mz), .2)], '#e0584c', res=.6); W.box((mx,.18,mz), (.16,.36,.16), '#5a7490'); W.box((mx,.9,mz+.205), (.3,.035,.02), '#5c3440'); envelope(mx, .62, mz+.21, .24, '#fffaf0', '#4a96b8'); W.box((mx+.27,.86,mz), (.03,.24,.05), '#f2c45c'); W.block(mx, mz, .3, .26)
hx, hz = 4.1, -1.7; W.box((hx,.42,hz), (1.15,.07,.62), '#c49464', 'wood'); [W.box((hx,.55,hz+q*.3), (1.15,.2,.035), '#4a96b8', 'wood') for q in (-1,1)]; [W.add([ring((hx-.12,.3,hz+q*.38), .26,.028, axis='z', n=14)]+[cyl((hx-.12,.3,hz+q*.38), (hx-.12+math.cos(a)*.25,.3+math.sin(a)*.25,hz+q*.38), .014) for a in np.arange(0,6.28,1.047)], '#8e6656', res=.35) for q in (-1,1)]; W.add([cap((hx+.55,.44,hz+q*.24), (hx+1.1,.62,hz+q*.24), .022) for q in (-1,1)]+[cap((hx+.42,.0,hz),(hx+.42,.42,hz),.025)], '#a87c58', res=.35); W.block(hx, hz, .65, .42); W.clear(hx-.7,hx+.8,hz-.45,hz+.45)
for x, y, w, h, c in ((hx-.3,.46,.42,.3,'#e8c08c'), (hx+.2,.46,.36,.24,'#8cc4d8'), (hx-.22,.76,.3,.2,'#f2b4a4')): W.box((x,y+h/2,hz), (w,h,.36), c); W.box((x,y+h/2,hz+.185), (.035,h,.01), '#e0584c'); W.box((x,y+h/2,hz+.185), (w,.035,.01), '#e0584c')
def dome(x, z, w=2.4, d=2.2, h=1.75, door=None, col='#fff4e2'):
    W._walls(x-w/2, x+w/2, z, z-d, h, h, 'x', 'plaster', col); W.box((x,h+.04,z-d/2), (w+.12,.14,d+.12), '#fffaf0', 'trim'); W.add(ell((x,h+.06,z-d/2), w*.36,w*.40,w*.36), lambda P, n: mix('#4a96b8', '#a8dce8', ss(n[:,1]+n[:,2]*.3, -.2, 1)), 'roofo', res=.8); W.add(lathe([(.05,0), (.03,.12), (.0,.3)], (x,h+w*.4+.02,z-d/2)), '#f2c45c', res=.4); W.clear(x-w/2-.1, x+w/2+.1, z-d-.1, z+.1); W.block(x, z-d/2, w/2+.05, d/2+.05)
    if door is not None: W.box((x+door,.68,z+.02), (.68,1.36,.05), '#fffaf0', 'trim'); W.add(cyl((x+door,1.3,z), (x+door,1.3,z+.045), .34), '#fffaf0', 'trim'); W.box((x+door,.64,z+.04), (.54,1.26,.05), BLUE, 'trim'); W.add(cyl((x+door,1.27,z+.01), (x+door,1.27,z+.065), .27), BLUE, 'trim'); W.ball((x+door+.18,.62,z+.085), .03, '#f0b84a', res=.3)
dome(5.9, -3.1, door=-.35); W.window(6.65, 1.0, -3.1, .4, .5); dome(-6.7, -2.9, 2.5, 2.2, 1.7, door=.5); W.window(-7.25, 1.0, -2.9, .4, .5, shutters=None)
W.bench(-2.75, -2.35, 1.0, '#4a96b8'); pt(W, -2.3, -.55, .19, .3, '#3f86a4', fl='#f27a90'); pt(W, 2.45, -2.4, .2, .32, '#3f86a4', fl='#f2a04c'); pt(W, 4.75, -2.9, .2, .32, '#3f86a4', fl='#f8b4c4'); pt(W, -5.3, -2.7, .2, .32, '#3f86a4', fl='#ffd85a')
date(-5.2, -4.4, 1.15); date(-3.0, -4.6, 1.0); date(3.6, -4.8, 1.15); date(-8.2, -4.2, 1.1); [reeds(W, x, -6.1, 9, .7) for x in (-6,-4.2,-1.8,.2,2.2,4.6)]; sailship(W, -1.6, -9.2, -.2, .62, '#a8644c', '#fff6e2', 6)
# ════ b · kho lúa đền Uruk
W.zone('b')
W.paving(-3.5, 3.6, -3.25, -.2, 'paving', '#fbe6c4', .05); W.deck(-3.5, 3.6, -3.25, -.2, .05); W.box((.05,.02,-.2), (7.14,.08,.09), '#d8bc94', 'stone')
def mosaic(x, z, r=.26, h=2.12, y=.05, cols=(RED,'#3a5f94','#fff2d8'), seed=0):   # column dressed with small coloured clay cones: zigzags and lozenges
    nT, nH = 12, 19; V_, F_, K_ = [], [], []; pos = lambda i, j: (lambda a: (x+math.cos(a)*r, y+.12+(h-.12)*j/nH, z+math.sin(a)*r))(-.2+(math.pi+.4)*i/nT)
    for j in range(nH):
        for i in range(nT): b = len(V_); V_ += [pos(i,j), pos(i,j+1), pos(i+1,j+1), pos(i+1,j)]; F_.append((b,b+1,b+2,b+3)); K_ += [(j+abs((i+seed*3) % 6-3)) % 6//2]*4
    W.mesh(V_, F_, lambda P, n: np.stack([hexrgb(c) for c in cols])[np.array(K_)], 'stone', bake=False, smooth_=True); W.cyl((x,y,z), r*1.25, .14, CREAM, prof='stone', res=.6); W.cyl((x,y+h,z), r*1.2, .12, CREAM, prof='stone', res=.6); W.block(x, z, r*1.2)
for x in (-3.15, 3.2): mosaic(x, -.55)
for x in (-2.95, 3.0): mosaic(x, -2.95, .22, 2.12, seed=1)
def frieze(x, y, z, w, h):   # blue band with cream rosettes and little cattle
    W.box((x,y,z), (w,h,.3), CREAM, 'stone'); W.box((x,y,z+.155), (w-.02,h*.66,.02), '#3a6a9c', 'trim'); n = int(w/.42)
    for k in range(n):
        X = x-w/2+(k+.5)*w/n
        if k % 2: W.mesh([(X,y,z+.172)]+[(X+math.cos(a*.3927)*h*(.27 if a%2 else .13), y+math.sin(a*.3927)*h*(.27 if a%2 else .13), z+.170) for a in range(16)], [(0,1+a,1+(a+1)%16) for a in range(16)], '#fff2d8', flip_to=(0,0,1), bake=False); W.add(cyl((X,y,z+.17), (X,y,z+.182), h*.08), '#f2b84c', res=.25)
        else: O = [(-.09,.03), (.06,.035), (.08,.065), (.10,.09), (.10,.06), (.13,.04), (.12,.015), (.09,.015), (.08,-.03), (.08,-.085), (.055,-.085), (.05,-.035), (-.05,-.035), (-.055,-.085), (-.08,-.085), (-.085,-.02)]; W.mesh([(X+a*1.05,y+b*1.05,z+.171) for a,b in O], [tuple(range(len(O)))], '#f6d8a4', flip_to=(0,0,1), bake=False)
frieze(.02, 2.42, -.55, 6.95, .34)
# back wall with buttresses and a painted dado, shelves of clay tablets in the niches
W.mesh([(-3.3,0,-3.2), (3.4,0,-3.2), (3.4,2.05,-3.2), (-3.3,2.05,-3.2)], [(0,1,2,3)], '#fff0d2', 'architecture', 'plaster', flip_to=(0,0,1)); W.box((.05,2.1,-3.25), (6.9,.14,.34), CREAM, 'stone'); W.block(.05, -3.25, 3.45, .16)
for k in range(8): x = -3.1+k*.9; W.box((x,1.03,-3.13), (.16,2.0,.14), '#fff6e0', 'architecture'); W.box((x,.36,-3.05), (.17,.6,.02), '#3a8296', 'trim')
for k in range(7): x = -2.65+k*.9; W.mesh([(x-.36,.08,-3.17), (x+.36,.08,-3.17), (x+.36,.6,-3.17), (x-.36,.6,-3.17)], [(0,1,2,3)], '#4a9cb0', 'trim', flip_to=(0,0,1), bake=False); W.mesh([(x-.36,.60,-3.165), (x+.36,.60,-3.165), (x+.36,.67,-3.165), (x-.36,.67,-3.165)], [(0,1,2,3)], '#f0b45c', 'trim', flip_to=(0,0,1), bake=False)
def marks(x, y, z, pts, col, w=.018, h=.05, yaw=0, lean=0):   # small wedges as flat triangles (light)
    V_, F_ = [], []; cy, sy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); cl, sl = math.cos(math.radians(lean)), math.sin(math.radians(lean))
    for px, py, a, k in pts:
        c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a)); b = len(V_)
        for u, v in ((-w*k, h*k*.5), (w*k, h*k*.5), (0, -h*k*.6)): X, Y = px+u*c-v*s_, py+u*s_+v*c; Yy, Zz = Y*cl, -Y*sl; V_.append((x+X*cy+Zz*sy, y+Yy, z-X*sy+Zz*cy))
        F_.append((b, b+2, b+1))
    W.mesh(V_, F_, col, flip_to=(sy,.15,cy), bake=False)
def tablet(x, y, z, w=.15, yaw=0, c='#d89a74', lean=14):
    W.add(box((0,w*.38,0), w/2, w*.38, w*.14, w*.10, (-lean,0,0)), c, at=(x,y,z), yaw=yaw, res=.2); a = math.radians(yaw); q = w*.17
    marks(x+math.sin(a)*q, y+.02*w, z+math.cos(a)*q, [(-w*.26+w*.26*i, w*.60-w*.23*j, (-20,14,40)[(i+j)%3], w*4.2) for i in range(3) for j in range(3)], '#8c584c', yaw=yaw, lean=lean)
for k in (0, 1, 5, 6): x = -2.65+k*.9; [W.box((x,.98+.42*j,-3.06), (.72,.045,.24), '#c89c70', 'wood') for j in range(2)]; [tablet(x-.22+.22*i, 1.0+.42*j, -3.05, .155+.02*((i+j)%2), (i*37+j*20)%20-10, ('#d89a74','#e4b088','#c8846a')[(i+j+k)%3]) for i in range(3) for j in range(2)]
W.picture(.05, 1.42, -3.17, .72, .5, 'fruit', '#c89a62') if 0 else None
# barley ear painted on the middle wall
W.box((.05,1.4,-3.15), (1.35,.92,.03), '#fff8e8', 'trim'); W.box((.05,1.4,-3.14), (1.25,.82,.03), '#5a9cb4', 'trim')
for bx in (-.32, .05, .42): W.add([cap((bx,1.03,-3.11), (bx,1.48,-3.11), .011)]+[ell((bx+q*.045,1.42+.06*j,-3.11), .022,.045,.01,(0,0,-q*24)) for j in range(5) for q in (-1,1)]+[ell((bx,1.74,-3.11), .02,.045,.01)], '#ffd880', res=.25)
# tables and stores
W.table(-.55, -1.5, 1.75, .6, .56, id='banDat', col='#deb080', leg='#4a8aa0'); W.table(1.5, -1.45, .95, .5, .46, id='banTam', col='#deb080', leg='#4a8aa0')
rug2(W, .35, -.72, 3.0, .62, '#c8604c', '#fff0d0', '#3f86a0')
for x, z, r, h, c, b in ((-2.75,-2.35,.33,.95,'#d89468',BLUE), (-2.15,-2.62,.27,.8,'#e4a87c','#c8584c'), (2.75,-2.4,.33,.98,'#d08a64',TEAL), (2.15,-2.68,.26,.76,'#e4a87c',BLUE), (3.95,-1.1,.3,.86,'#d89468','#c8584c'), (-3.95,-1.0,.32,.9,'#d08a64',TEAL)): bigjar(x, z, r, h, c, b)
def sack2(x, z, s=.34, y=None, c='#f0dcb0'): y = W._floor(x, z) if y is None else y; W.add([ell((x,y+.4*s,z), .52*s,.44*s,.42*s), ell((x,y+.92*s,z), .2*s,.13*s,.17*s)], lambda P, n: mix(mix(c, '#b88c60', .4), c, ss(n[:,1]+n[:,2]*.4+nz3(P,16)*.2, -.7, .5)), res=.38); W.add(ring((x,y+.8*s,z), .15*s,.035*s, n=10), RED, res=.35); y < .3 and W.block(x, z, s*.5)
for x, z, s in ((-1.35,-2.55,.4), (-.9,-2.72,.36), (3.35,-1.75,.42)): sack2(x, z, s)
bowl(-1.2, .61, -1.62, .12, '#d08a64', '#b87058'); W.add(cyl((-1.25,.61,-1.35), (-1.25,.74,-1.35), .045), '#5a9cb4', res=.45); W.add([cap((-1.25+.012*k,.72,-1.35), (-1.25+.035*k,.93,-1.36), .008) for k in (-1,0,1)], '#d8b468', res=.3)
W.lantern(-3.15, 1.6, -.2, .08, '#f2b84c') if 0 else None
# silos like white beehives, cattle, reed-boat river, stepped temple
def silo(x, z, r=.8, h=1.9, c='#fff2d8'):
    W.add(lathe(curve([(r,0), (r*1.02,h*.35), (r*.82,h*.68), (r*.4,h*.92), (0,h)], 4), (x,W.h(W.x0+x,z),z), n=20), lambda P, n: mix(mix('#d8bca0', c, ss(n[:,1]*.4+n[:,2]*.5+n[:,0]*.3, -.6, .5)), '#e8a878', (np.abs(P[:,1]-h*.42) < .05)*1.0), 'architecture', res=.7); W.box((x,.36,z+r*.97), (.42,.6,.1), '#a87c58', 'wood'); W.box((x,.36,z+r*.97+.05), (.32,.5,.04), BLUE, 'trim'); W.add([cap((x+r*.75+q*.1,.0,z+r*.75), (x+r*.42+q*.1,h*.72,z+r*.42), .02) for q in (-1,1)], '#c49464', 'wood', res=.25); [W.add(cap((x+r*(.75-.055*k)-.1,.2+.24*k,z+r*(.75-.055*k)), (x+r*(.75-.055*k)+.1,.2+.24*k,z+r*(.75-.055*k)), .014), '#c49464', 'wood', res=.2) for k in range(5)]; W.block(x, z, r*1.05); W.clear(x-r, x+r, z-r, z+r)
silo(-5.0, -2.3, .85, 2.0); silo(-6.6, -3.2, .8, 1.85); silo(5.5, -3.4, .8, 1.9)
def ox(x, z, yaw=0, s=1.0, c='#c8845c'):
    y = W.h(W.x0+x, z); W.clay([([ell((0,.62,0), .42,.25,.22), ell((.26,.78,0), .2,.2,.18), cap((.36,.76,0), (.58,.72,0), .12,.10), ell((.66,.66,0), .11,.09,.085)] + [cap((a,.5,q*.12), (a,.03,q*.12), .06,.05) for a in (-.27,.27) for q in (-1,1)] + [cap((-.42,.68,0), (-.5,.3,0), .02,.014), ell((-.5,.27,0), .035,.06,.035)], lambda P, n: mix(mix(c, '#8c5650', ss(-n[:,1], .0, .9)), '#f4c094', ss(n[:,1], .2, 1)*.7)), (ell((.75,.62,0), .055,.05,.065), '#f4c8ac'), ([tube([(.52,.84,q*.08), (.55,.98,q*.20), (.62,1.12,q*.19)], .024) for q in (-1,1)], '#fff0d0'), ([ell((.52,.80,q*.16), .035,.03,.07,(q*-12,0,0)) for q in (-1,1)], c), ([ball((.70,.72,q*.075), .017) for q in (-1,1)], '#3a2a30')], (x,y,z), yaw, s, voxel=.024, tris=760); W.block(x, z, .45*s, .25*s, yaw=yaw)
ox(4.95, -1.25, 158, 1.0); ox(6.1, -1.9, 24, .95, '#e0b48c'); W.add(lathe([(.0,.0), (.3,.0), (.36,.2), (.32,.2), (.27,.06), (0,.06)], (4.05,0,-1.95)), '#b88c68', 'wood', res=.5); W.add(ell((4.05,.16,-1.95), .3,.09,.3), '#f0d074', res=.4)
W.fence(4.5, -2.35, 7.3, -2.5, 'rail'); date(4.4, -4.6, 1.2); date(-4.1, -4.6, 1.2); date(6.9, -4.4, 1.05); date(-7.8, -4.6, 1.15)
def tier(z, x0_, x1_, y0, h, d, c='#fff0d2'): W.box(((x0_+x1_)/2, y0+h/2, z-d/2), (x1_-x0_, h, d), c, 'architecture', 'plaster'); W.box(((x0_+x1_)/2, y0+h, z-d/2), (x1_-x0_+.16, .12, d+.16), '#ffffff', 'trim'); [W.box((x0_+.3+k*(x1_-x0_-.6)/max(1,int((x1_-x0_)/.95)), y0+h*.48, z+.05), (.24, h*.94, .14), '#fff8ea', 'architecture') for k in range(int((x1_-x0_)/.95)+1)]
gy = W.h(.3, -9)-.1; tier(-8.0, -3.6, 4.2, gy, 1.75, 5, '#f8d8a8'); tier(-8.9, -2.3, 2.9, gy+1.75, 1.4, 3.6, '#fbe4bc'); tier(-9.7, -1.1, 1.7, gy+3.15, 1.35, 2.4, '#ffffff'); W.box((.3,gy+3.65,-9.62), (.5,.75,.06), BLUE, 'trim'); W.box((.3,gy+4.25,-9.6), (2.5,.14,.06), RED, 'trim'); [W.box((.3, gy+.12+.15*k, -7.7-.16*k), (1.15, .15, .32), '#fffaf0', 'stone') for k in range(9)]; W.clear(-3.8, 4.4, -13, -7.4)
# ════ c · cao nguyên Sinai, mỏ ngọc lam
W.zone('c')
STR = ('#e08c64','#f0b484','#d87c5c','#f8d0a0','#e89c70')
def cliff(x, z, w, h, d, sd, top='#fbdcac'):   # layered sandstone with turquoise veins
    q = random.Random(sd); y0 = W.h(W.x0+x, z)-.2; V_, F_ = [], []; nx, ny = int(w/.32), int(h/.2)
    for j in range(ny+2):
        for i in range(nx+1):
            u = i/nx*2-1; t = min(1, j/ny); st = math.floor(t*6)/6*.6; px = x+u*w/2*(1-.10*st-.05*nz3(np.array([[u*3,t*5,sd]]), 1)[0]); pz = z-(abs(u)**3)*d*.75-st*d*.35+.16*nz3(np.array([[px*1.5,t*8,sd]]), 1)[0]; H = y0+t*h*(1-.16*abs(u)**2+.10*nz3(np.array([[px*.7,sd,3]]), 1)[0])
            V_.append((px, H, pz-(d if j == ny+1 else 0)))
    F_ = [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(ny+1) for i in range(nx)]
    def col(P, n):
        k = np.floor((P[:,1]*2.6+nz3(P, .8)*.6)).astype(int) % 5; c = np.stack([hexrgb(s) for s in STR])[k]; c = mix(c, top, ss(n[:,1], .55, .9)); v = np.abs(nz3(P*np.array([1,1.6,1]), 1.7, sd+7)); c = mix(c, '#3fbcbc', ss(-v, -.075, -.02)*ss(nz3(P, .9, sd+3), .0, .3)); return mix(c, '#8878a8', ss(-n[:,1]-n[:,0]*.4, .1, .9)*.45)
    W.mesh(V_, F_, col, 'stone', bake=False, smooth_=True, flip_to=None); ob = W.B[(W.zn,'stone','none',False)][-1]; bm = bmesh.new(); bm.from_mesh(ob.data)
    for f in bm.faces:
        if f.normal.dot(Vector(B((0,.35,1)))) < 0: f.normal_flip()
    bm.to_mesh(ob.data); bm.free(); W.clear(x-w/2, x+w/2, z-d, z+.1); W.block(x, z-d/2, w/2, d/2)
cliff(-3.7, -2.5, 4.4, 3.0, 2.2, 5); cliff(5.6, -4.2, 4.6, 3.3, 2.4, 9); cliff(-7.4, -4.2, 4.2, 3.6, 2.4, 12)
# mine mouth with a timber frame, sparkling blue stones, baskets
gx, gz = -3.35, -2.28; W.add([box((gx,.62,gz), .52,.64,.05,.02), cyl((gx,1.2,gz-.05), (gx,1.2,gz+.05), .52)], '#4c4470', res=.6); [W.box((gx+q*.6,.68,gz+.16), (.15,1.36,.17), '#b8845c', 'wood') for q in (-1,1)]; W.box((gx,1.42,gz+.17), (1.55,.17,.2), '#c8946c', 'wood'); W.box((gx,.02,gz+.45), (1.0,.05,.9), '#e8c090', 'stone')
def gem(x, y, z, r=.08, yaw=0): W.add([ell((0,r*.6,0), r,r*.72,r*.8)], lambda P, n: mix(mix('#2f98a8', '#8cecdc', ss(n[:,1]+n[:,2]*.4, -.3, .9)), '#e8b080', ss(nz3(P, 9/r*.12), .32, .5)), at=(x,y,z), yaw=yaw, res=.34, smooth_=24)
for k, (x, y, z, rr) in enumerate(((-4.15,1.05,-2.2,.13), (-4.4,.6,-2.15,.16), (-2.45,1.2,-2.3,.12), (-2.3,.7,-2.25,.15), (-4.7,1.5,-2.3,.11), (-2.75,1.85,-2.42,.12), (-3.9,1.9,-2.4,.13))): gem(x, y, z, rr, k*50)
def gbasket(x, z, n=4): basket(W, x, z, .2, .2); [gem(x+.09*math.cos(k*2.2)*(k>0), W._floor(x,z)+.17+.02*(k%2), z+.08*math.sin(k*2.2)*(k>0), .065, k*40) for k in range(n)]
gbasket(-2.35, -1.5); gbasket(-4.35, -1.45, 4)
W.add([cap((-2.75,.02,-1.72), (-2.6,.95,-2.0), .022), cap((-4.0,.02,-1.75), (-4.05,.9,-2.0), .022)], '#a87c58', 'wood', res=.35); W.add([ell((-2.6,.98,-1.99), .11,.045,.045), ell((-4.05,.93,-1.99), .10,.05,.05)], '#94a0bc', res=.4)
# temple with round stelae and the small sphinx that carries letters
W.box((2.55,.06,-2.6), (3.5,.14,1.9), '#ffe8c0', 'stone'); W.deck(.8, 4.3, -3.5, -1.65, .13); W.clear(.7, 4.4, -3.6, -1.6)
for x in (1.15, 2.05, 3.05, 3.95): W.cyl((x,.13,-2.35), .15, 1.5, '#fff0d0', r2=.13, prof='stone', res=.4); W.add(lathe([(.14,0), (.24,.15), (.24,.2), (0,.2)], (x,1.63,-2.35), n=14), TURQ, res=.6); W.cyl((x,.13,-2.35), .2, .1, '#f6d8a4', prof='stone', res=.35); W.cyl((x,.48,-2.35), .152, .05, '#e8785c', res=.4); W.block(x, -2.35, .2)
W.box((2.55,1.93,-2.35), (3.35,.2,.42), '#fff0d0', 'stone'); W.box((2.55,2.1,-2.32), (3.55,.13,.55), TURQ, 'trim'); W.mesh([(.95,.13,-3.35), (4.15,.13,-3.35), (4.15,1.9,-3.35), (.95,1.9,-3.35)], [(0,1,2,3)], '#ffe0b0', 'architecture', 'plaster', flip_to=(0,0,1)); W.box((2.55,.95,-3.3), (.75,1.6,.06), '#3c7ea8', 'trim'); W.box((2.55,1.8,-3.28), (.95,.13,.1), '#fff0d0', 'stone')
for q in (-1, 1): W.add([ell((2.55+q*.95,1.05,-3.3), .2,.2,.012)]+[cap((2.55+q*.95+math.cos(a)*.22,1.05+math.sin(a)*.22,-3.3), (2.55+q*.95+math.cos(a)*.34,1.05+math.sin(a)*.34,-3.3), .014) for a in np.arange(0,6.28,.785)], '#f2a84c', res=.4)
def stela(x, z, w=.42, h=.95, c='#f4c890', yaw=0, y=None):
    y = W._floor(x, z) if y is None else y; W.add([box((0,h*.42,0), w/2,h*.42,.06,.02), cyl((0,h*.82,-.06), (0,h*.82,.06), w/2)], lambda P, n: mix('#c88860', c, ss(n[:,1]+n[:,2]*.6+nz3(P,7)*.2, -.5, .7)), 'stone', at=(x,y,z), yaw=yaw, res=.5); a = math.radians(yaw); marks(x+math.sin(a)*.068, y, z+math.cos(a)*.068, [(-w*.2,h*.84,0,1.1), (w*.0,h*.86,180,1.2), (w*.2,h*.84,30,1.1), (-w*.24,h*.62,90,1.3), (0,h*.62,90,1.3), (w*.24,h*.62,90,1.3), (-w*.2,h*.4,20,1.2), (0,h*.4,160,1.2), (w*.2,h*.4,-20,1.2), (-w*.1,h*.2,0,1.1), (w*.14,h*.2,70,1.1)], '#a85c48', yaw=yaw); W.block(x, z, w/2)
stela(4.75, -1.35, .44, 1.05, yaw=-14); stela(5.35, -1.8, .4, .85, '#f8d8a4', -20); stela(-.05, -2.3, .44, 1.0, yaw=6); stela(-.62, -2.75, .38, .85, '#f8d8a4')
sx, sz = -1.72, -1.72; W.box((sx,.2,sz), (.62,.4,1.0), '#f8d4a0', 'stone'); W.block(sx, sz, .34, .5); SP = lambda P, n: mix('#d08c64', '#ffdcae', ss(n[:,1]*.6+n[:,2]*.5, -.4, .9))
W.clay([([ell((0,.17,-.12), .17,.16,.32), ell((0,.27,.06), .15,.17,.14)]+[cap((q*.11,.05,.0), (q*.11,.05,.38), .055) for q in (-1,1)]+[ell((q*.15,.12,-.28), .07,.12,.13) for q in (-1,1)]+[ell((0,.53,.09), .125,.13,.115)]+[ell((q*.115,.50,.06), .06,.13,.07) for q in (-1,1)]+[ell((0,.63,.05), .13,.07,.11)], SP)], (sx,.4,sz+.05), 0, voxel=.018, tris=800, prof='stone'); W.add([ell((sx+q*.045,.945,sz+.258), .016,.018,.008) for q in (-1,1)], '#7a4a48', res=.35); W.add(tube([(sx+q*.035,.885+.008*q*q,sz+.262) for q in (-1,0,1)], .006), '#a8644c', res=.3)
W.add([cap((sx-.22+a,.2+b,sz+.505), (sx-.22+c,.2+d_,sz+.505), .012) for a, b, c, d_ in ((0,-.06,.05,.06), (.05,.06,.1,-.06), (.02,-.01,.08,-.01), (.17,-.06,.17,.06), (.17,.06,.25,.02), (.25,.02,.17,-.0), (.33,-.04,.37,.05), (.37,.05,.41,-.04), (.41,-.04,.45,.05))], TURQ, res=.3)
# travellers' tent, donkeys with panniers, water jars
def lowtent(x, z, w=2.2, d=1.3, h=1.35):
    c = [('#d8604c','#fff0d8')[k%2] for k in range(8)]
    for k in range(8):
        u0, u1 = x-w/2+w*k/8, x-w/2+w*(k+1)/8; Y = lambda u, t: h*(1-.32*t)-.12*math.sin((u-x+w/2)/w*math.pi)*(1-t)
        W.mesh([(u0,Y(u0,1),z+.35), (u1,Y(u1,1),z+.35), (u1,Y(u1,0),z-d*.4), (u0,Y(u0,0),z-d*.4)], [(0,1,2,3)], c[k], 'roofo', flip_to=(0,1,.4), bake=False); W.mesh([(u0,Y(u0,1)-.015,z+.35), (u1,Y(u1,1)-.015,z+.35), (u1,Y(u1,0)-.015,z-d*.4), (u0,Y(u0,0)-.015,z-d*.4)], [(0,1,2,3)], '#e8b8a0', 'trim', flip_to=(0,-1,-.4), bake=False); W.mesh([(u0,Y(u0,0),z-d*.4), (u1,Y(u1,0),z-d*.4), (u1,.02,z-d), (u0,.02,z-d)], [(0,1,2,3)], '#f0c4a4' if k%2 else '#e09078', 'trim', flip_to=(0,.4,1), bake=False)
    for q in (-1, 1): W.cyl((x+q*w*.46,0,z+.33), .035, h*.7, '#a87c58', prof='wood', res=.35); W.cyl((x+q*w*.46,0,z-d*.4), .035, h, '#a87c58', prof='wood', res=.35)
    W.block(x, z-d*.45, w/2, d*.45); W.clear(x-w/2, x+w/2, z-d, z+.4); rug2(W, x, z-.25, w*.8, .7, '#3f86a0', '#fff0d0', '#e8a45c'); [cushion(W, x+q*.5, .03, z-.45, cc, .2) for q, cc in ((-1,'#e8785c'), (1,'#f2c45c'))]
lowtent(-5.9, -1.25, 2.0, 1.2, 1.4)
def donkey(x, z, yaw=0, s=1.0, c='#a89aac'):
    y = W.h(W.x0+x, z); W.clay([([ell((0,.52,0), .31,.18,.16), cap((.24,.6,0), (.40,.82,0), .10,.08), ell((.50,.80,0), .14,.08,.08,(0,0,-22))] + [cap((a,.42,q*.09), (a,.03,q*.09), .045,.036) for a in (-.2,.2) for q in (-1,1)] + [cap((-.31,.56,0), (-.36,.28,0), .018,.012)], lambda P, n: mix(mix(c, '#786a84', ss(-n[:,1], .1, .9)), '#e4d8dc', ss(n[:,1], .3, 1)*.5)), (ell((.60,.755,0), .06,.055,.06), '#f4e8e0'), ([cap((.37,.89,q*.05), (.33,1.08,q*.08), .035,.018) for q in (-1,1)], c), ([ball((.51,.835,q*.068), .015) for q in (-1,1)], '#3a2a30'), ([ell((-.02,.50,q*.2), .15,.13,.07) for q in (-1,1)], '#d8a868'), (box((-.02,.70,0), .16,.02,.18,.012), '#e0584c')], (x,y,z), yaw, s, voxel=.019, tris=720); [gem(x+.0, y+.60*s, z+.2*s, .06)]; W.block(x, z, .4*s, .22*s, yaw=yaw)
donkey(-1.75, -1.35, 22, 1.0) if 0 else None
donkey(6.15, -1.1, 200, 1.05); bigjar(4.75, -2.4, .24, .7, '#d89468', TURQ); bigjar(-5.0, -1.9, .22, .6, '#e4a87c', BLUE)
for x, z, r in ((1.0,-1.45,.17), (4.2,-1.5,.2), (6.9,-2.3,.4), (-6.7,-2.6,.34)): W.rock(x, z, r, '#f8d4a4')
for x, z in ((-1.1,-4.8), (.9,-5.6), (3.0,-5.2)): W.rock(x, z, .4, '#f4c494')
date(7.6, -2.8, 1.05); date(-2.0, -6.0, 1.1); shr(W, 5.9, -2.6, .34, c=('#5c8c68','#c4d088')); shr(W, -2.0, -2.9, .3, c=('#5c8c68','#c4d088')); shr(W, 1.6, -4.4, .36, c=('#5c8c68','#c4d088'))
W.zone('all', 0); W.foot.append((4, 22, -15, -4)); W.orchard(('round',), n=5); W.foot.pop(); forest_dry(W, .5, ('round',)); W.mountains('mesa', amp=1.25)
slim(W); W.finish(bake='nobake' not in sys.argv)
