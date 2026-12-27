# Chương 21 · Lá lành đùm lá rách.  a: sân trường mái xanh sau mưa: vũng nước, cầu vồng, dù màu, bàn đồ và xe quà (x -12) · b: cổng trường mái xanh, chòi bác bảo vệ, bảng góp quà (x 0) · c: hành lang có dây phơi thiệp, Cuốn Sách Cổ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch21', zones=dict(a=-12, b=0, c=12), theme='spring', seed=2121, path='paving', theme_over=dict(leaf=['#3a8c70', '#5cb06c', '#94cc6c', '#cfeb94'], flowers=dict(blue=1.2, daisy=1.3, butter=1, pink=.7), bark=['#6a5668', '#8e7068', '#b89880']))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3a78b0', '#3c8c94', '#f07a64', '#f6bc48', '#a8785c'
MAI, NOC = '#6aa6dc', '#3f74ae'      # mái xanh lam của trường
CV = ('#f58a86', '#f9b878', '#fbe48c', '#a4dca0', '#8cc8f0', '#b8a4e4')
def du(x, y, z, r, c0, c1, tilt=0, yaw=0, n=8, can=True):      # cây dù mở: gốc (x,y,z) là đỉnh chỗ tay cầm giữa vòm; tilt nghiêng về trước, yaw xoay
    R = rotm((tilt, 0, 0)) if tilt else np.eye(3); a = math.radians(yaw); Y = np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]]); M = Y @ np.asarray(R, float)
    T = lambda p: tuple(np.array([x,y,z])+M @ np.array(p, float)); prof_ = ((0,.50), (.42,.40), (.80,.18), (1.0,-.06))
    for k in range(n):
        a0, a1 = 2*math.pi*k/n, 2*math.pi*(k+1)/n; V_ = []
        for q, h in prof_: V_ += [T((r*q*math.cos(a0), r*h, r*q*math.sin(a0))), T((r*q*math.cos((a0+a1)/2)*.95, r*(h+(.05 if q > .9 else 0)), r*q*math.sin((a0+a1)/2)*.95)), T((r*q*math.cos(a1), r*h, r*q*math.sin(a1)))]
        F_ = [(0,3,4),(0,4,5)]+[f for i in (1, 2) for f in ((3*i,3*i+3,3*i+4,3*i+1),(3*i+1,3*i+4,3*i+5,3*i+2))]; m = (a0+a1)/2; d = M @ np.array([math.cos(m)*.6, 1, math.sin(m)*.6]); c = c0 if k % 2 else c1
        W.mesh(V_, F_, c, 'trim', flip_to=tuple(d), bake=False); W.mesh(V_, F_, mix(c, '#7a88a8', .22) if 0 else c, 'trim', flip_to=tuple(-d), bake=False)
    W.add([cap(T((0,.48*r,0)), T((0,.62*r,0)), .016)], YE, res=.3)
    if can: W.add([cap(T((0,.46*r,0)), T((0,-.92*r,0)), .013)]+tube([T((0,-.92*r,0)), T((.05,-1.04*r,0)), T((.11,-.95*r,0))], .018), BR, 'wood', res=.35)
def vung(x, z, rx, rz, seed=1):      # vũng nước phẳng soi trời
    r = np.random.default_rng(seed); n = 26; ph = r.uniform(0, 6.28, 3); R_ = [1+.13*math.sin(2*t+ph[0])+.09*math.sin(3*t+ph[1])+.05*math.sin(5*t+ph[2]) for t in np.linspace(0, 2*math.pi, n, endpoint=False)]
    for s, yy, c in ((1.10, .018, '#c4b8ae'), (1.0, .022, None), (.5, .025, '#eefaff')):
        ox, oz = ((-rx*.18, -rz*.2) if s == .5 else (0, 0)); P_ = [(x+ox, yy, z+oz)]+[(x+ox+rx*s*R_[i]*math.cos(2*math.pi*i/n), yy, z+oz+rz*s*(.55 if s == .5 else 1)*R_[i]*math.sin(2*math.pi*i/n)) for i in range(n)]
        W.mesh(P_, [(0,1+i,1+(i+1) % n) for i in range(n)], c or (lambda P, n_: mix('#6cb8e4', '#b8e4f8', ss(P[:,2], z-rz, z+rz))), 'trim', flip_to=(0,1,0), bake=False)
    W.clear(x-rx, x+rx, z-rz, z+rz)
def bang(x, z, s=1.0, seed=3):      # cây bàng: tán xếp tầng như những chiếc ô
    y = W.h(W.x0+x, z); W.add([cap((x,y-.1,z), (x+.04*s,y+2.6*s,z), .15*s, .07*s)]+[cap((x,y+h*s,z), (x+d*s,y+(h+.18)*s,z+.1), .06*s, .03*s) for h, d in ((1.35,-.9),(1.42,.95),(2.0,-.6),(2.05,.65))], lambda P, n: mix('#8a7068', '#c4a890', ss(n[:,0]*-.5+n[:,2]*.5, -.3, .8)), 'wood', res=.5)
    for dx, dy, dz, q in ((-.95,1.72,0,.86), (1.0,1.78,0,.88), (0,1.95,-.3,.9), (-.45,2.45,.1,.78), (.5,2.5,.05,.78), (0,2.95,0,.62)): W.trees.append((W.x0+x+dx*s, y+(dy-2.15*q*.62)*s, z+dz*s, q*s*.62))
    W.block(x, z, .22*s); W.clear(x-.3, x+.3, z-.3, z+.3)
def ung(x, z, c, dx=0):      # đôi ủng đi mưa
    for s in (-1, 1): y = W._floor(x, z); W.add([cap((x+s*.07,y+.05,z), (x+s*.07,y+.20,z), .048, .052), ell((x+s*.07,y+.045,z+.055), .048,.045,.075)], c, res=.36); W.add([cyl((x+s*.07,y+.20,z), (x+s*.07,y+.235,z), .056)], CR, res=.35)
# ═════ a · sân trường sau mưa
W.zone('a'); SCX, SCZ = 1.15, -5.7
W.house(SCX, SCZ, w=6.4, d=2.8, wh=2.35, rh=3.75, axis='x', wall=('clapboard', '#fff2d6'), roof=('tiles', MAI), ridge=NOC, base='#d8d0c8', trimcol=CR)
W.house(SCX, SCZ+.75, w=1.9, d=1.2, wh=2.45, rh=3.45, axis='z', wall=('plaster', '#ffe2c4'), roof=('tiles', MAI), ridge=NOC, oh=.26, base='#d8d0c8')
for dx in (-2.55, -1.55, 1.55, 2.55): W.window(SCX+dx, 1.32, SCZ, .66, .95, shutters=None if abs(dx) < 2 else None); W.flowerbox(SCX+dx, .72, SCZ+.16, .8)
W.door(SCX, SCZ+.75, .95, 1.7, '#e87058', arch=False); W.sign('Trường Mái Xanh', (SCX, 2.14, SCZ+.86), 1.62, .30, bg=BL); clockL(W, SCX, 2.80, SCZ+.79, .20, CO)
W.box((SCX,.06,SCZ+1.05), (1.7,.12,.5), '#e4dcd0', 'stone')
W.paving(-3.9, 4.6, -4.85, -.12, 'paving', '#f0dfcc')
for x, z, rx, rz, s in ((2.35,-.62,.62,.26,2), (-2.75,-.50,.50,.21,5), (.2,-3.25,.85,.34,8), (-2.3,-3.5,.55,.24,11), (3.4,-3.05,.55,.24,14)): vung(x, z, rx, rz, s)
# cầu vồng
RX, RY, RZ = 14, -8.0, -60
for k, c in enumerate(CV):
    R0, R1 = 25.4-k*.86, 25.4-(k+1)*.86; A_ = np.linspace(.20, math.pi-.20, 44); V_ = [p for t in A_ for p in ((RX+R0*math.cos(t), RY+R0*math.sin(t), RZ), (RX+R1*math.cos(t), RY+R1*math.sin(t), RZ))]
    W.mesh(V_, [(2*i,2*i+2,2*i+3,2*i+1) for i in range(43)], c, 'distant', flip_to=(0,0,1), bake=False)
# dây dù màu phơi bên trái sân
P0, P1 = (-5.7, 2.62, -3.5), (-2.35, 2.62, -3.5)
for p in (P0, P1): W.cyl((p[0],0,p[2]), .055, 2.72, '#5a8cb8', prof='trim'); W.ball((p[0],2.76,p[2]), .085, YE); W.block(p[0], p[2], .12)
W.add(tube([(P0[0]+(P1[0]-P0[0])*t, 2.62-.16*math.sin(math.pi*t), -3.5) for t in np.linspace(0,1,9)], .012), CR, res=.3)
for k, (c0, c1) in enumerate((('#f0604c','#fff4e0'), ('#4a9cd0','#bfe4f4'), ('#f6bc48','#fff0b8'), ('#4cb08c','#d4f0d0'))): t = (k+.5)/4; du(P0[0]+(P1[0]-P0[0])*t, 2.10-.16*math.sin(math.pi*t), -3.45, .47, c0, c1, tilt=(40 if k % 2 else 33), yaw=(k-1.5)*9, can=False)
# dù mở úp phơi trên sân
du(-3.35, .30, -1.75, .52, '#f58ab0', '#fff0f4', tilt=58, yaw=22); W.block(-3.35, -1.75, .42)
du(3.75, .30, -1.95, .55, '#4a9cd0', '#fff6e0', tilt=60, yaw=-28); W.block(3.75, -1.95, .45)
# bàn đồ quyên góp
TX, TZ = -1.4, -1.5
W.table(TX, TZ, 1.66, .50, .42, id='bando', col='#e8b884', leg='#4a88a6'); W.box((TX,.428,TZ), (1.50,.014,.44), '#d4eef2'); W.box((TX,.40,TZ+.255), (1.50,.10,.012), '#7cc4d4', 'trim'); W.add([ell((TX-.7+.14*k,.352,TZ+.258), .070,.030,.008) for k in range(11)], CR, res=.32)
W.box((TX+.15,.075,TZ-.66), (1.2,.15,.42), '#4a88a6', 'wood'); W.deck(TX-.45, TX+.75, TZ-.90, TZ-.42, .15)
W.block(.72, -1.05, .64, .34); W.mark('xea', .72, 0, -1.05); W.clear(-.2, 1.6, -1.6, -.5)
W.box((.86,.07,-2.0), (1.62,.14,.62), '#5a94c0', 'wood'); W.box((.86,.075,-1.685), (1.56,.03,.02), CR, 'trim'); W.deck(.05, 1.67, -2.31, -1.69, .14)      # bục gỗ cho các bạn đứng sau xe
# giá cắm dù và ủng trước cửa lớp
gx, gz = -.75, -4.35; W.box((gx,.10,gz), (.9,.05,.34), '#c89468', 'wood'); W.add([cap((gx+a*.43,0,gz+b*.15), (gx+a*.43,.52,gz+b*.15), .022) for a in (-1,1) for b in (-1,1)]+[cap((gx-.43,.5,gz+b*.15), (gx+.43,.5,gz+b*.15), .018) for b in (-1,1)], '#b07c5c', 'wood', res=.4); W.block(gx, gz, .5, .22)
for k, c in enumerate((CO, '#4a9cd0', YE, '#4cb08c', '#b08ad8')): W.add([cap((gx-.32+.16*k,.14,gz), (gx-.32+.16*k+.02,.62,gz-.02), .018, .048), cap((gx-.32+.16*k+.02,.62,gz-.02), (gx-.32+.16*k+.02,.78,gz-.02), .013)], c, res=.35)
for k, c in enumerate(('#f6bc48', '#e8604c', '#4a9cd0', '#58b07c')): ung(2.05+.36*k, -4.40, c)
# cầu trượt nhỏ và bập bênh ướt mưa phía phải
SX, SZ = 5.0, -3.6; W.add([cap((SX+.55+s*.0,0,SZ+q*.22), (SX+.40,1.15,SZ+q*.22), .035) for s in (0,) for q in (-1,1)]+[cap((SX+.55-.03*k,.2+.22*k,SZ-.22), (SX+.55-.03*k,.2+.22*k,SZ+.22), .022) for k in range(5)], YE, 'trim', res=.4)
W.box((SX+.2,1.12,SZ), (.46,.06,.52), BL, 'trim'); W.box((SX-.52,.60,SZ), (1.40,.045,.44), CO, 'trim', rot=(0,0,42)); [W.box((SX-.52,.65,SZ+q*.22), (1.40,.10,.04), YE, 'trim', rot=(0,0,42)) for q in (-1,1)]; W.block(SX-.1, SZ, .75, .32)
pt(W, -3.95, -2.35, .22, .32, '#3f7fb0', fl='#ffd85a'); pt(W, 2.75, -2.55, .2, .3, CO, fl='#fff0f4'); pt(W, SCX-1.25, -4.55, .18, .28, TE, fl='#f58ab0'); pt(W, SCX+1.25+.02, -4.55, .18, .28, TE, fl='#ffd85a') if 0 else None
bang(-5.1, -5.0, 1.15); W.tree(6.6, -4.9, 1.15); shr(W, -4.7, -1.1, .46, fl='#c4e0fa'); shr(W, -6.0, -2.3, .5, fl='#fff0b0'); W.bench(-4.55, -2.45, 1.1, '#e88a70') if 0 else None
W.bunting((-2.35,2.5,-3.5), (SCX-3.1,2.2,SCZ+.1), 7, .22); W.lamp(4.55, -2.9, 1.9, '#4f7a9c')
# ═════ b · cổng trường
W.zone('b'); GZ = -2.75
W.paving(-1.5, 1.5, -6.6, -.12, 'paving', '#f0dfcc'); W.paving(-3.6, 3.6, -2.2, -.12, 'paving', '#f0dfcc')
for s in (-1, 1):
    W.box((s*1.62,1.08,GZ), (.42,2.16,.42), '#fff0d4', 'architecture', 'plaster'); W.box((s*1.62,.16,GZ), (.54,.32,.54), '#7ca8c4', 'stone'); W.box((s*1.62,2.13,GZ), (.54,.10,.54), CO, 'trim'); W.box((s*1.62,1.25,GZ+.215), (.24,.62,.02), '#8cc4e4', 'trim'); W.block(s*1.62, GZ, .29)
    W.add([ell((s*1.62,1.25+.13*math.sin(a),GZ+.235), .001+.055,.055,.012) for a in ()]+[ell((s*1.62+.06*math.cos(a),1.36+.06*math.sin(a),GZ+.232), .036,.036,.010) for a in np.arange(0, 6.2, 1.257)], CR, res=.3); W.add([ell((s*1.62,1.36,GZ+.24), .032,.032,.012)], YE, res=.3); W.add([cap((s*1.62,1.30,GZ+.232), (s*1.62,1.02,GZ+.232), .010), ell((s*1.62+.045,1.14,GZ+.232), .042,.018,.008,(0,0,30))], '#3f9468', res=.3)
    # cánh cổng sắt mở vào trong
    for k in range(6): W.add([cap((s*1.40,.14,GZ-.12-.17*k), (s*1.40,1.38-.10*abs(k-2.5)*.6,GZ-.12-.17*k), .018)], '#3a8c94', 'trim', res=.35)
    W.add([cap((s*1.40,y,GZ-.08), (s*1.40,y,GZ-1.0), .022) for y in (.22,.72,1.20)], '#3a8c94', 'trim', res=.35); W.block(s*1.40, GZ-.55, .06, .5)
W.box((0,2.28,GZ), (3.9,.22,.34), CR, 'trim'); W._roof(-2.1, 2.1, GZ+.34, GZ-.34, 2.42, 2.92, 'x', .22, 'tiles', MAI, ridge=NOC); W.sign('Trường Mái Xanh', (0, 2.36, GZ+.68), 1.9, .32, bg=BL)
for x0, x1 in ((-6.2,-1.9), (1.9,6.2)):
    c = (x0+x1)/2; W.box((c,.36,GZ), (x1-x0,.72,.18), '#ffe8cc', 'architecture', 'plaster'); W.box((c,.75,GZ), (x1-x0+.04,.08,.28), CO, 'roof'); W.block(c, GZ, (x1-x0)/2, .14)
    r = np.random.default_rng(int(x0*10)+80); climb(W, [(x0+.25+(x1-x0-.5)*k/10, .86+r.uniform(-.03,.05), GZ-.05) for k in range(11)], .17, ('#f58ab0' if x0 < 0 else '#ffd86a'), n=3)
W.block(-.35, -1.05, .64, .34); W.mark('xeb', -.35, 0, -1.05); W.box((-.33,.07,-2.0), (2.05,.14,.60), '#5a94c0', 'wood'); W.box((-.33,.075,-1.695), (1.99,.03,.02), CR, 'trim'); W.deck(-1.355, .695, -2.30, -1.70, .14)
# bảng góp quà bên trái
bx, bz = -3.15, -1.95; W.add([cap((bx+s*.72,0,bz-.03), (bx+s*.72,1.66,bz-.03), .042) for s in (-1,1)], '#b07c5c', 'wood', res=.4); W.box((bx,1.02,bz-.02), (1.42,.86,.05), '#c89468', 'wood'); W.box((bx,1.02,bz+.008), (1.30,.74,.02), '#dff0e4', 'trim'); W.block(bx, bz, .78, .12)
W._roof(bx-.82, bx+.82, bz+.16, bz-.22, 1.62, 1.84, 'x', .10, 'tiles', MAI, thick=.06, ridge=None)
W.sign('Góp Quà Cho Bạn', (bx, 1.26, bz+.03), 1.16, .20, bg='#f2935c')
for k, (dx, dy, c) in enumerate(((-.47,-.10,'#ffe28c'), (-.16,-.13,'#ffc4cc'), (.16,-.09,'#bfe4f6'), (.47,-.13,'#fff6e4'))):
    W.box((bx+dx,1.0+dy,bz+.026), (.25,.29,.012), c, 'trim', rot=(0,0,(-4,3,-2,5)[k])); q = (bx+dx, .99+dy, bz+.040); W.add([ell((q[0]-.026,q[1]+.02,q[2]), .038,.038,.008), ell((q[0]+.026,q[1]+.02,q[2]), .038,.038,.008), ell((q[0],q[1]-.018,q[2]), .030,.046,.008)], (CO,'#4a9cd0','#f2a83c','#58b07c')[k], res=.3); W.ball((q[0],1.13+dy,q[2]), .016, '#e8604c', res=.25)
# chòi bác bảo vệ bên phải
hx, hz = 3.45, -1.75; W.box((hx,.95,hz-.55), (1.25,1.9,1.1), '#bfe0dc', 'architecture', 'clapboard'); W.block(hx, hz-.55, .70, .62); W.window(hx, 1.22, hz, .74, .62, bars=True); W.awning(hx, 1.84, hz+.02, 1.2, .42, CO, CR, .20, 6); W.box((hx,.80,hz+.10), (.96,.05,.22), '#c89468', 'wood')
W._roof(hx-.70, hx+.70, hz+.05, hz-1.15, 1.92, 2.52, 'x', .16, 'tiles', MAI, ridge=NOC); vaseL(W, hx-.30, .825, hz+.11, '#5aa4c8', '#ffd85a', .7); W.books(hx+.22, .825, hz+.10, 3, .55, lying=True)
for s in (-1, 1): W.box((hx+s*.63,.95,hz+.01), (.09,1.9,.06), CR, 'trim')
stool(W, 2.42, -1.95, CO, .34); W.block(2.42, -1.95, .16)
bike(W, -4.75, 0, -1.9, 1.0, '#3a8cc0', yaw=8); W.block(-4.75, -1.9, .6, .2)
du(4.75, .28, -1.55, .50, YE, '#fff6e0', tilt=60, yaw=-24); W.block(4.75, -1.55, .42)
vung(-1.95, -.42, .48, .2, 21); vung(2.45, -.62, .6, .24, 24); vung(.5, -4.1, .5, .24, 27)
# làng bên phía sau cổng: đường nhỏ, nhà, cầu
W.house(-2.9, -7.6, w=2.8, d=2.2, wh=1.9, rh=3.2, axis='x', wall=('plaster', '#ffdcc0'), roof=('tiles', '#f0a070')); W.window(-3.5, 1.1, -7.6, .6, .7, shutters=TE); W.door(-2.3, -7.6, .75, 1.6, BL)
W.house(3.1, -8.2, w=2.6, d=2.2, wh=1.9, rh=3.3, axis='z', wall=('clapboard', '#d8ecd4'), roof=('shingle', '#e88a80')); W.window(3.1, 1.2, -8.2, .8, .8, shutters='#e0895c')
W.house(.2, -11.6, w=2.6, d=2.0, wh=1.8, rh=3.0, axis='x', wall=('plaster', '#fff0cc'), roof=('tiles', '#6cb0a8')); W.window(-.3, 1.1, -11.6, .6, .7); W.door(.8, -11.6, .7, 1.5, CO)
bang(-5.2, -4.5, 1.2); bang(5.7, -4.3, 1.1); W.tree(-1.9, -10.2, 1.0); W.lamp(-1.95+.05, -1.95, 1.9, '#4f7a9c') if 0 else None
pt(W, -2.05, -2.10, .19, .3, '#3f7fb0', fl='#ffd85a'); pt(W, 2.05, -2.30, .17, .28, TE, fl='#f58ab0') if 0 else None; shr(W, -6.1, -2.05, .46, fl='#c4e0fa'); shr(W, 6.1, -1.2, .46, fl='#f8c0d0')
W.bunting((-1.62,2.3,GZ+.3), (-5.2,2.0,-3.6), 9, .30); W.bunting((1.62,2.3,GZ+.3), (hx-.5,2.35,hz+.1), 5, .16)
# ═════ c · hành lang phơi thiệp
W.zone('c'); GX = 1.05; HX, HZ = .05, -2.62
gia_sach(W, GX, -1.55, wood_=('#e0a878', '#b07c60'), kieu='cot')
W.room(HX, HZ, w=6.3, d=1.5, h=2.06, wall=('clapboard', '#fff0c8'), floor=('floortile', '#fff0d8'), roof=('tiles', MAI), rtype='shed', side=False, posts=CR, beam=CR, fy=.08, back_window=((-2.3,1.22,.72,.8), (.0,1.25,.8,.8), (2.35,1.22,.72,.8)), oh=.30)
for x in (-1.05, 1.15): W.cyl((HX+x,.08,HZ), .065, 1.98, CR, prof='trim'); W.block(HX+x, HZ, .1)
def daythiep(x0, x1, y, z, n, s=1.0, seed=1):      # dây phơi thiệp: mỗi tấm một hình vẽ nhỏ, kẹp gỗ
    r = np.random.default_rng(seed); sag = .10; W.add(tube([(x0+(x1-x0)*t, y-sag*math.sin(math.pi*t), z) for t in np.linspace(0,1,9)], .009), '#f6e8cc', res=.3); C_ = ('#ffd0c4', '#ffeaa0', '#c4e6f8', '#d4f0c8', '#fff8ec', '#e4d4f6')
    for k in range(n):
        t = (k+.5)/n; x, yy = x0+(x1-x0)*t, y-sag*math.sin(math.pi*t); a = r.uniform(-5, 5); h = .27*s; w = .21*s; W.box((x,yy-h/2-.01,z+.004), (w,h,.014), C_[(k+seed) % 6], 'trim', rot=(0,0,a)); W.box((x,yy-.004,z+.016), (.022,.055,.022), '#c08a5c')
        cx, cy, cz = x+math.sin(math.radians(a))*h*.5, yy-h*.52, z+.018; q = (k*5+seed) % 4; c = ('#e8604c', '#3f8cc0', '#f2a030', '#4ca868', '#a070c8')[(k*2+seed) % 5]
        if q == 0: W.add([ell((cx-.026*s,cy+.016*s,cz), .036*s,.036*s,.007), ell((cx+.026*s,cy+.016*s,cz), .036*s,.036*s,.007), ell((cx,cy-.018*s,cz), .028*s,.044*s,.007)], c, res=.28)
        elif q == 1: W.add([ell((cx+.040*s*math.cos(b),cy+.040*s*math.sin(b),cz), .024*s,.024*s,.007) for b in np.arange(0,6.2,1.257)], c, res=.26); W.add([ell((cx,cy,cz+.003), .022*s,.022*s,.008)], YE, res=.26)
        elif q == 2: W.add([extr(star(.062*s,.028*s), .012, (cx,cy,cz))], c)
        else: W.add([ell((cx,cy+.01,cz), .030*s,.066*s,.007,(0,0,-32))], '#4ca868', res=.28); W.add([ell((cx+.03*s,cy-.02,cz+.002), .024*s,.048*s,.007,(0,0,38))], '#f2a030', res=.28)
daythiep(HX-3.05, HX-1.1, 1.92, HZ+.02, 6, 1.1, 1); daythiep(HX-1.0, HX+1.1, 1.92, HZ+.02, 6, 1.1, 2); daythiep(HX+1.2, HX+3.05, 1.92, HZ+.02, 6, 1.1, 4)
wz = HZ-1.46
W.box((HX+1.18,1.32,wz+.03), (.9,.07,.04), BR, 'wood')      # móc treo cặp sách
for k, c in enumerate((CO, '#4a9cd0', YE)): x = HX+.90+.28*k; W.add([box((x,1.08,wz+.09), .10,.115,.045,.03)], c, res=.5); W.add([box((x,1.03,wz+.14), .07,.05,.012,.01)], CR, res=.4); W.add(tube([(x-.04,1.19,wz+.07), (x,1.30,wz+.06), (x+.04,1.19,wz+.07)], .010), c, res=.3)
W.bench(HX-2.3, HZ-1.10, 1.3, '#4a90b8', back=False); cushion(W, HX-2.65, .47, HZ-1.10, CO, .15) if 0 else None
W.box((HX-.25,.30,HZ-1.24), (1.3,.40,.30), '#e8c094', 'wood'); W.box((HX-.25,.52,HZ-1.24), (1.38,.05,.34), CR, 'trim'); W.block(HX-.25, HZ-1.24, .7, .2)      # tủ thấp có chậu cây
for k, c in enumerate(('#3f7fb0', CO, '#4cb08c')): pt(W, HX-.70+.45*k, HZ-1.24, .11, .16, c, fl=('#ffd85a','#fff0f4','#f58ab0')[k], y=.545)
for k, c in enumerate((YE, '#e8604c', '#4a9cd0')): ung(HX+2.0+.34*k, HZ-1.18, c)
for x in (-2.1, .05, 2.2): W.lantern(HX+x, 1.62 if 0 else 1.78, HZ-.75, .10, (CO, YE, CO)[int(x > -1)+int(x > 1)])
# vườn hai bên
du(-3.75, .30, -1.55, .52, '#4cb08c', '#f0f8dc', tilt=58, yaw=24); W.block(-3.75, -1.55, .42)
pt(W, -3.05, -2.10, .2, .3, '#3f7fb0', fl='#ffd85a'); pt(W, 3.75, -2.30, .22, .32, '#3f7fb0', fl='#f58ab0'); W.bench(4.75, -2.45, 1.25, '#3f86b4'); pt(W, 4.05, -1.55, .18, .27, CO, fl='#ffd85a')
bang(5.2, -3.3, 1.15); W.tree(-5.4, -3.6, 1.15); shr(W, -4.9, -1.0, .44, fl='#c4e0fa'); shr(W, 5.7, -1.1, .46, fl='#fff0b0'); W.fence(3.6, -4.0, 7.2, -4.0, 'picket', CR); vung(-2.55, -.55, .5, .2, 31); vung(4.3, -.55, .55, .22, 33)
W.house(6.4, -7.4, w=3.0, d=2.4, wh=2.0, rh=3.3, axis='x', wall=('plaster', '#ffe2c4'), roof=('tiles', MAI), ridge=NOC); W.window(5.8, 1.2, -7.4, .7, .7, shutters=CO, glow=True); W.lamp(3.55, -3.25, 1.8, '#4f7a9c'); W.tree(2.0, -6.6, 1.1)
W.zone('all', 0); forest_dry(W, 1.0, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
if os.environ.get('LIST'): report()
