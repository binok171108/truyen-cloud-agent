# Chương 14 · Đêm Thời Trang Dẻo.  a: nhà hát, sân khấu bụng tròn có lỗ vòm, năm ghế khách (x -12) · b: xưởng may, bàn cắt nghiêng, giá trục ruy băng (x 0) · c: phòng mười gương cong, tủ mũ, cửa vòm (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
W = World('/home/user/book/ch14', zones=dict(a=-12, b=0, c=12), theme='city', seed=1414, path='tiles')
track(W); small(W, 1.0)
import claylib
def tube(pts, r, r1=None, m=None):      # ống liền nhẹ: một vỏ quét theo điểm, thay cho chuỗi viên nhộng
    P_ = np.array([p for i, p in enumerate(pts) if i == 0 or np.linalg.norm(np.subtract(p, pts[i-1])) > 1e-5], float); kin = np.linalg.norm(P_[0]-P_[-1]) < 1e-4; r1 = r if r1 is None else r1
    def mesh(bm):
        Q = P_[:-1] if kin else P_; n = len(Q); k = m or (5 if r < .035 else 7); T = np.array([(Q[(i+1)%n]-Q[i-1]) if kin else (Q[min(n-1,i+1)]-Q[max(0,i-1)]) for i in range(n)]); T /= np.linalg.norm(T, axis=1)[:,None]+1e-12
        u = np.cross(T[0], (0,0,1) if abs(T[0][2]) < .9 else (0,1,0)); V = []
        for i in range(n): u = u-T[i]*(u@T[i]); u /= np.linalg.norm(u)+1e-12; w = np.cross(T[i], u); rr = r+(r1-r)*i/max(1,n-1); V += [tuple(Q[i]+(u*math.cos(a)+w*math.sin(a))*rr) for a in np.linspace(0,6.28319,k+1)[:-1]]
        F_ = [(i*k+j, i*k+(j+1)%k, ((i+1)%n)*k+(j+1)%k, ((i+1)%n)*k+j) for i in range(n if kin else n-1) for j in range(k)]
        if not kin: F_ += [tuple(range(k))[::-1], tuple(range((n-1)*k, n*k))]
        claylib._put(bm, V, F_)
    return dict(sdf=None, mesh=mesh)
def ring(c, R, r, axis='y', n=20, a0=0, a1=360): A_ = np.radians(np.linspace(a0, a1, n+1)); return tube([{'y': (c[0]+R*math.cos(a),c[1],c[2]+R*math.sin(a)), 'z': (c[0]+R*math.cos(a),c[1]+R*math.sin(a),c[2]), 'x': (c[0],c[1]+R*math.cos(a),c[2]+R*math.sin(a))}[axis] for a in A_], r)
CR, BL, TE, CO, YE, PK, WD = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#e2b886'
ngau = lambda a, b, n: [W.rs.uniform(a, b) for _ in range(n)]
def quad(p0, p1, y0, y1, col, prof='architecture', tex='plaster', to=(0,0,1), **k): W.mesh([(p0[0],y0,p0[1]),(p1[0],y0,p1[1]),(p1[0],y1,p1[1]),(p0[0],y1,p0[1])], [(0,1,2,3)], col, prof, tex, flip_to=to, **k)
def pt2(x, z, r=.2, h=.3, col='#4a88a6', fl=None, y=None):
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.65,0), (r,h*.85), (r*1.1,h*.86), (r*1.1,h), (0,h*.92)], (x,y,z), n=14), col, res=1)
    W.add([ell((x+math.cos(a)*r*.5, y+h+r*(.55+.25*(k%2)), z+math.sin(a)*r*.5), r*.70) for k, a in enumerate((.5,2.07,3.64,5.21))], lambda P, n: mix('#3f9454', '#7cc85c', ss(n[:,1], -.3, .8)), 'foliage', res=.2)
    if fl: dots(W, [(x+math.cos(a)*r*.9, y+h+r*(.95+.40*(k%2)), z+math.sin(a)*r*.75+.05) for k, a in enumerate(np.linspace(0,6.28,9)[:-1])], .042, fl)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def sh2(x, z, s=.4, fl=None): shr(W, x, z, s, fl)
def nhaxa(x, z, w, wh, rh, wall, roof, sh):      # nhà xa, cửa sổ sáng đèn
    W.house(x, z, w=w, d=2.2, wh=wh, rh=rh, axis='x', wall=('plaster', wall), roof=('tiles', roof))
    for s in (-1,1):
        W.box((x+s*w*.26,wh*.56,z+.03), (.74,.84,.05), CR, 'trim'); W.box((x+s*w*.26,wh*.56,z+.06), (.6,.7,.02), '#ffeaa0', 'trim'); W.box((x+s*w*.26,wh*.56,z+.064), (.6,.7,.02), '#ffe49a', 'glow', bake=False); W.box((x+s*w*.26,wh*.56,z+.085), (.04,.7,.02), CR, 'trim'); [W.box((x+s*w*.26+q*.42,wh*.56,z+.05), (.2,.78,.04), sh, 'trim') for q in (-1,1)]
def denquad(x, y, z, r=.06, c='#ffe9a8'): W.add(ell((x,y,z), r), '#fff2cc', res=.1); W.add(ell((x,y,z), r*1.08), c, 'glow', res=.1, bake=False)
def treo(x, y, z, c0, c1, w=.30, h=.46, k=0):      # áo treo trên móc: thân áo hai vạt, tay áo
    W.add([tube([(x,y+.10,z),(x+.02,y+.13,z),(x,y+.155,z),(x-.02,y+.13,z)], .006), cap((x-w*.42,y,z),(x,y+.09,z), .008), cap((x+w*.42,y,z),(x,y+.09,z), .008)], '#8e6656', res=.3)
    W.add([extr([(-w*.20,.07),(w*.20,.07),(w*.46,.0),(w*.40,-.05),(w*.27,-.02),(w*(.34+.1*k),-h),(-w*(.34+.1*k),-h),(-w*.27,-.02),(-w*.40,-.05),(-w*.46,.0)], .05, (x,y,z))], c0, res=.5); W.add([box((x,y-h+.03,z+.028), w*(.33+.1*k),.018,.004,.002)]+[ell((x,y-.05-.07*i,z+.030), .011) for i in range(4)], c1, res=.25)

# ═════ a · nhà hát
W.zone('a')
SY = .36; SX0, SX1, SZ0, ZB, CX, RA, RB = -4.80, -.35, -.80, -2.95, -2.90, 1.50, .42      # sàn diễn, bụng tròn phía trước
W.paving(-5.3, 5.3, -3.1, -.03, 'floortile', '#e2e4ee'); W.add([box((x,.022,-.03), .30,.022,.05,.012) for x in np.arange(-5.0, 5.3, .62)], '#d8c4cc', 'stone', res=.35)
W.mesh([(-.25,.018,-.06),(5.05,.018,-.06),(5.05,.018,-1.72),(-.25,.018,-1.72)], [(0,1,2,3)], '#8fb8cc', 'stone', 'fabric', flip_to=(0,1,0)); [W.box(((-.25+5.05)/2,.020,z), (5.3,.012,.05), '#ffd884', 'stone') for z in (-.09,-1.69)]
el_ = [(CX+RA*math.sin(t), SZ0+RB*math.cos(t)) for t in np.linspace(-math.pi/2, math.pi/2, 25)]
vien = [(SX0,ZB),(SX0,SZ0)]+el_+[(SX1,SZ0),(SX1,ZB)]
W.mesh([(x,SY,z) for x, z in vien], [tuple(range(len(vien)))], '#f2d8ba', 'wood', 'deck', flip_to=(0,1,0))
def mat(p, q, y0, y1, c, d=0): nx, nz = q[1]-p[1], -(q[0]-p[0]); l = math.hypot(nx, nz); s = -1 if nz < 0 or (abs(nz) < 1e-6 and nx < 0) else 1; nx, nz = nx/l*s, nz/l*s; W.mesh([(p[0]+nx*d,y0,p[1]+nz*d),(q[0]+nx*d,y0,q[1]+nz*d),(q[0]+nx*d,y1,q[1]+nz*d),(p[0]+nx*d,y1,p[1]+nz*d)], [(0,1,2,3)], c, 'architecture', 'plaster', flip_to=(nx,0,nz))
HW, HH = .33, .285      # lỗ vòm dưới gầm
E = [(SX0,SZ0)]+el_+[(SX1,SZ0)]
for i in range(len(E)-1):
    p, q = E[i], E[i+1]
    if abs((p[0]+q[0])/2-CX) < HW-.02: mat(p, q, HH, SY, '#fdeedd'); continue
    mat(p, q, 0, SY, '#fdeedd'); 
    if i % 2 == 0 and abs(q[0]-p[0]) > .05: m0 = (p[0]*.85+q[0]*.15, p[1]*.85+q[1]*.15); m1 = (p[0]*.15+q[0]*.85, p[1]*.15+q[1]*.85); mat(m0, m1, .07, .27, '#5c9fb4', .006)
W.add(tube([(x,SY-.015,z+.012) for x, z in E], .026), '#ffcf6c', 'trim', res=.4)
W.add(extr([(-HW-.05,-.02),(-HW-.05,.20)]+[((HW+.05)*-math.cos(a), .20+.10*math.sin(a)) for a in np.linspace(0,math.pi,11)][1:-1]+[(HW+.05,.20),(HW+.05,-.02),(HW-.01,-.02),(HW-.01,.19)]+[((HW-.01)*math.cos(a), .19+.075*math.sin(a)) for a in np.linspace(0,math.pi,11)][1:-1]+[(-HW+.01,.19),(-HW+.01,-.02)], .045, (CX,0,SZ0+RB+.012)), '#ffcf6c', 'trim', res=.6)
quad((CX-HW,SZ0-.35), (CX+HW,SZ0-.35), 0, SY, '#a890c4'); [quad((CX+s*HW,SZ0-.35), (CX+s*HW,SZ0+RB), 0, SY, '#b89ccc', to=(-s,0,0)) for s in (-1,1)]; W.mesh([(CX-HW,.02,SZ0+RB),(CX+HW,.02,SZ0+RB),(CX+HW,.02,SZ0-.35),(CX-HW,.02,SZ0-.35)], [(0,1,2,3)], '#c8a4b8', 'stone', 'plaster', flip_to=(0,1,0))
quad((SX1,ZB), (SX1,SZ0), 0, SY, '#fdeedd', to=(1,0,0))
for k, (x, z) in enumerate(el_[2:-2:2]):      # đèn chân sân khấu
    if abs(x-CX) > .1 and x < -1.75: W.add(lathe([(.05,0),(.055,.03),(.03,.055),(0,.05)], (x,SY,z-.05), n=9), '#ffcf6c', res=.5); denquad(x, SY+.055, z-.05, .028)
W.ramps = [[-12-1.62, -12-.62, [[-.26,0.0],[-.83,SY]]]]      # ba bậc lên sàn diễn
for k in range(3): W.box((-1.12,.06+.115*k,-.36-.18*k-.10), (1.04,.12,.40-.02*k), ('#f6b0a0','#fbd0c0','#f6b0a0')[k], 'stone')
W.decks += [[round(-12+a,3), round(-12+b,3), ZB, round(SZ0+RB*math.sqrt(max(0,1-(((a+b)/2-CX)/RA)**2)),3), SY] for a, b in zip(np.linspace(CX-RA,CX+RA,15)[:-1], np.linspace(CX-RA,CX+RA,15)[1:])]; W.deck(SX0, SX1, ZB, SZ0, SY)
for x, z in el_[::2]+[(-4.72,SZ0)]:
    if x < -1.72: W.block(x, z+.02, .05)
W.block(-.46, SZ0+.02, .09, .03); W.block(SX1, -1.9, .05, 1.05)
# khung sân khấu: tường sau, hai trụ, xà vòm, diềm rèm
quad((SX0,ZB), (SX1,ZB), 0, 2.25, '#fbe0d4'); W.block(-2.6, ZB, 2.2, .08)
for k in range(9): x = -4.55+.49*k; W.box((x,1.30,ZB+.02), (.20,1.70,.02), '#f6c8bc', 'trim')      # sọc tường sau
W.add([ell((-2.6+.95*math.cos(a),1.30+.62*math.sin(a),ZB+.04), .06) for a in np.linspace(0,6.283,19)[:-1]], '#ffe6a4', res=.3); W.add([cyl((-2.6,1.30,ZB+.02),(-2.6,1.30,ZB+.035), .001, n=8)], CR)
W.add(extr([(.88*math.cos(a),.56*math.sin(a)) for a in np.linspace(0,6.283,29)[:-1]], .03, (-2.6,1.30,ZB+.035)), '#8cc4cc', res=1); W.add(extr(star(.36,.16), .03, (-2.6,1.30,ZB+.06)), '#ffd880', res=1)
for x in (-4.88, -.42):
    W.cyl((x,0,-1.30), .15, .42, '#fdeedd', r2=.13, res=.7); W.cyl((x,.40,-1.30), .10, 1.72, CR, r2=.088, prof='trim', res=.7); W.add([ring((x,y,-1.30), .115,.025,n=14) for y in (.44,2.10)], '#ffcf6c', res=.5); W.block(x, -1.30, .15); W.ball((x,2.46,-1.30), .11, YE, res=.6)
W.box((-2.65,2.24,-1.32), (4.72,.22,.22), '#f29a88', 'trim'); W.box((-2.65,2.37,-1.32), (4.86,.06,.28), '#ffcf6c', 'trim'); W.add([ell((-4.6+.488*k,2.13,-1.205), .245,.13,.035) for k in range(9)], lambda P, n: mix('#a8547c', '#f49c94', ss(n[:,1]+n[:,2]*.4, -.5, .9)), res=.6); W.add([ell((-4.355+.488*k,2.06,-1.18), .035) for k in range(8)], YE, res=.3)
for k in range(10): denquad(-4.75+.467*k, 2.24, -1.195, .034)
W.sign('Đêm Thời Trang Dẻo', (-2.65, 2.235, -1.165), 1.75, .25, bg='#3c80a6')
W.box((-1.50,2.42,-.98), (.07,.06,.66), '#ffcf6c', 'trim'); W.add(cap((-1.50,2.42,-.72),(-1.50,2.26,-.72), .010), '#ffcf6c', res=.4)      # tay đỡ đèn chùm
# hai cánh rèm cố định hai bên
for s, x in ((1,-4.62),(-1,-.66)): W.add([cap((x+s*(.05*k),SY,-1.42+.03*(k%2)),(x+s*(.035*k),2.16,-1.42+.03*(k%2)), .042,.034) for k in range(4)], lambda P, n: mix('#a8547c', '#f49c94', ss(n[:,2]*.7+n[:,0]*.3, -.2, .95)), res=.5); W.add(ring((x+s*.07,1.05,-1.41), .115,.022,n=12), YE, res=.4)
# góc DJ: bàn đĩa nhạc, loa chồng
W.box((-4.35,SY+.20,-1.95), (.62,.40,.40), '#5a9cb4', 'wood'); W.box((-4.35,SY+.41,-1.95), (.68,.03,.46), CR, 'trim'); [W.add([cyl((-4.35+s*.16,SY+.425,-1.93),(-4.35+s*.16,SY+.440,-1.93), .125, n=20)], '#4c4658', res=1) for s in (-1,1)]; [W.add([cyl((-4.35+s*.16,SY+.440,-1.93),(-4.35+s*.16,SY+.446,-1.93), .04, n=12)], c, res=1) for s, c in ((-1,CO),(1,YE))]; W.add(extr(star(.10,.045), .012, (-4.35,SY+.20,-1.745)), YE, res=1); W.block(-4.35, -1.95, .34, .24)
for y, r in ((SY,.20),(SY+.44,.15)): W.box((-4.55,y+.21,-2.62), (.44,.42,.34), '#5c6d86', 'wood'); W.cyl((-4.55,y+.21,-2.45), .001, .001, CR); W.add([ell((-4.55,y+.21,-2.45), r*.8,r*.8,.03)], '#8494b0', res=.6); W.add([ell((-4.55,y+.21,-2.425), r*.35,r*.35,.025)], '#fff0cc', res=.4)
W.block(-4.55, -2.62, .24, .20)
# khán phòng: tường thấp có cột, tranh, lô ghế, năm ghế nhung
quad((-.30,ZB), (5.05,ZB), 0, 1.42, '#fdeedd'); quad((-.30,ZB+.012), (5.05,ZB+.012), 0, .50, '#9cd0cc', tex='clapboard'); W.box((2.38,.53,ZB+.03), (5.36,.06,.07), CR, 'trim'); W.box((2.38,1.45,ZB+.03), (5.46,.09,.18), '#ffcf6c', 'trim'); W.block(2.38, ZB, 2.70, .09)
for x in (-.22, 1.10, 2.42, 3.74, 5.02): W.cyl((x,0,ZB+.10), .075, 1.42, CR, r2=.065, prof='trim', res=.5); W.ball((x,1.58,ZB+.08), .085, '#ffcf6c', res=.45)
for x, a, b, k in ((.44,'#f6c8bc','#4a88a6',0),(1.76,'#bfe0ea','#f0826c',1),(3.08,'#ffe6b0','#458a88',2),(4.38,'#f6d0de','#e8a83c',3)):      # tranh các bộ áo
    W.box((x,1.02,ZB+.05), (.62,.62,.05), WD, 'wood'); W.box((x,1.02,ZB+.08), (.52,.52,.02), a, 'trim')
    if k < 3: W.add(extr([(-.05,.17),(.05,.17),(.07,.06),(.18+.03*k,-.17),(-.18-.03*k,-.17),(-.07,.06)], .012, (x,1.01,ZB+.095)), b, res=1)
    else: W.add([extr([(-.17,-.11),(.17,-.11),(.17,-.07),(-.17,-.07)], .012, (x,1.02,ZB+.095)), extr([(-.10,-.07),(.10,-.07),(.09,.14),(-.09,.14)], .012, (x,1.02,ZB+.095))], b, res=1)
GX = [.45+.96*k for k in range(5)]; GZ, GW = -.95, -22
for x in GX:
    P_ = dict(at=(x,0,GZ), yaw=GW); W.add([box((0,.215,-.01), .20,.045,.185,.03)], lambda P, n: mix('#458a94', '#7cc0c4', ss(n[:,1], -.2, .9)), res=.7, **P_); W.add(extr([(-.20,.0),(-.215,.24),(-.17,.36),(-.08,.42),(0,.435),(.08,.42),(.17,.36),(.215,.24),(.20,.0)], .07, (0,.235,-.205)), lambda P, n: mix('#458a94', '#7cc0c4', ss(n[:,2]+n[:,1]*.4, -.3, 1.0)), res=.8, **P_)
    W.add(tube([(-.205,.24,-.20),(-.225,.48,-.20),(-.175,.605,-.20),(-.08,.668,-.20),(0,.685,-.20),(.08,.668,-.20),(.175,.605,-.20),(.225,.48,-.20),(.205,.24,-.20)], .019), '#ffcf6c', 'trim', res=.4, **P_); W.add([cap((s*.18,.18,z),(s*.19,.0,z*1.05), .020,.014) for s in (-1,1) for z in (-.17,.15)]+[ell((0,.70,-.20), .035)], '#ffcf6c', res=.35, **P_); W.block(x, GZ+.07, .33)
for x, z, r, h, c, f in ((5.05,-1.95,.20,.34,'#4a88a6','#ffd85a'),(-.02,-2.55,.18,.32,'#458a88','#f29eb6'),(5.45,-.9,.18,.30,'#f0a878','#ffd85a'),(-5.25,-.72,.20,.34,'#4a88a6','#f29eb6'),(2.42,-2.60,.16,.28,'#f0a878','#ffd85a')): pt2(x, z, r, h, c, f)
for x in (1.76, 3.08): W.cyl((x,0,-2.62), .17, .30, '#ffd070', prof='wood', res=.5); W.ball((x,.34,-2.62), .17, '#f6a48e', res=.5)
for a, b in (((-.42,2.30,-1.30),(2.42,1.72,-2.85)),((2.42,1.72,-2.85),(5.02,1.66,-2.85))): bulbline(W, a, b, 9, .22, ('#fff0b8','#ffd8a0'))
nhaxa(-7.2, -5.8, 2.8, 2.0, 3.2, '#fff0d8', '#7ea4c4', '#458a88'); nhaxa(.4, -6.6, 3.2, 1.9, 3.2, '#e4f0ea', '#e88a74', '#4a88a6'); nhaxa(4.6, -6.2, 2.8, 2.2, 3.5, '#fbe8dc', '#7ea4c4', '#e0895c')
W.tree(-6.1, -3.5, 1.05); W.tree(2.4, -5.2, 1.05); W.tree(6.2, -3.8, 1.15); sh2(-5.6, -1.9, .46, '#f8c0d0'); sh2(5.9, -2.1, .5, '#fff0b0'); W.lamp(5.75, -.72, 1.9, '#4f7a8c')

# ═════ b · xưởng may
W.zone('b')
F = .06; XW, ZF, D_, HB = 4.35, -.02, 3.0, 2.05
W.mesh([(-XW,F,ZF),(XW,F,ZF),(XW,F,ZF-D_),(-XW,F,ZF-D_)], [(0,1,2,3)], '#f6dcb8', 'wood', 'deck', flip_to=(0,1,0)); W.box((0,.03,ZF), (XW*2+.1,.06,.06), WD, 'wood'); W.deck(-XW, XW, ZF-D_, ZF, F); W.clear(-XW-.1, XW+.1, -3.2, .05)
ZW = ZF-D_; quad((-XW,ZW), (XW,ZW), 0, HB, '#d8eee4'); quad((-XW,ZW+.012), (XW,ZW+.012), F, .60, '#fbf0dc', tex='clapboard'); W.box((0,.63,ZW+.03), (XW*2,.06,.06), CR, 'trim'); W.box((0,HB+.02,ZW+.05), (XW*2+.2,.10,.20), CR, 'trim'); W.block(0, ZW, XW, .10)
for s in (-1,1): quad((s*XW,ZW), (s*XW,ZW+1.15), 0, HB, '#cfe6e0', to=(-s,0,0)); quad((s*(XW+.1),ZW), (s*(XW+.1),ZW+1.15), 0, HB, '#cfe6e0', to=(s,0,0)); W.box((s*(XW+.05),HB/2,ZW+1.17), (.16,HB,.08), CR, 'trim'); W.block(s*(XW+.05), ZW+.6, .08, .6)
# mái hiên sọc nhỏ giật cấp phía sau, ống khói cuộn chỉ khổng lồ
for k in range(15): W.mesh([(-XW-.15+.60*k,HB+.06,ZW+.35),(-XW-.15+.60*(k+1),HB+.06,ZW+.35),(-XW-.15+.60*(k+1),HB+.75,ZW-.75),(-XW-.15+.60*k,HB+.75,ZW-.75)], [(0,1,2,3)], '#7cb8c0' if k % 2 else '#fff4e2', 'distant', flip_to=(0,.5,1), bake=False)
W.cyl((-2.6,HB+.40,ZW-.35), .34, .10, WD, prof='distant', res=.7, bake=False); W.cyl((-2.6,HB+.50,ZW-.35), .25, .62, lambda P, n: mix('#e8806c', '#f8b0a0', ss(np.sin(P[:,1]*95), -.6, .8)), prof='distant', res=1, bake=False); W.cyl((-2.6,HB+1.12,ZW-.35), .34, .10, WD, prof='distant', res=.7, bake=False)
W.sign('Xưởng may Nếp', (.05, 2.42, ZW+.42), 1.7, .32, bg='#3c80a6')
W.box((1.62,1.56,ZW+.04), (1.36,.07,.05), WD, 'wood'); W.box((1.62,1.56,ZW+.055), (1.36,.02,.03), '#f0826c', 'wood')      # thanh treo dây lưng: bốn móc
for k in range(4): W.add([cap((1.14+.32*k,1.55,ZW+.06),(1.14+.32*k,1.575,ZW+.13), .012), ell((1.14+.32*k,1.58,ZW+.135), .020)], YE, res=.3)
for x in (-1.62,):      # cửa sổ tròn sáng, rèm hoa
    W.add(ring((x,1.28,ZW+.03), .40,.045,axis='z',n=26), CR, 'trim', res=.8); W.add([cyl((x,1.28,ZW+.015),(x,1.28,ZW+.025), .39, n=26)], '#9cc4ec', 'trim', res=1); W.box((x,1.28,ZW+.04), (.035,.78,.03), CR, 'trim'); W.box((x,1.28,ZW+.04), (.78,.035,.03), CR, 'trim'); W.add([ell((x+.18,1.42,ZW+.035), .07,.07,.01)], '#fff4cc', res=.5)
# bàn cắt nghiêng: hai chân tam giác, mặt gỗ kem có vạch, gờ trước
TX, TZ, TL, TD, TA = 0, -.76, 1.24, .20, 37
c_, s_ = math.cos(math.radians(TA)), math.sin(math.radians(TA)); TY = .36+F
W.box((TX,TY-.022,TZ), (TL*2,.040,TD*2), '#fff4e0', 'wood', rot=(TA,0,0)); W.box((TX,TY-.052,TZ), (TL*2+.06,.030,TD*2+.05), WD, 'wood', rot=(TA,0,0)); W.box((TX,TY-s_*TD-.005,TZ+c_*TD+.012), (TL*2+.06,.035,.035), '#f0826c', 'wood', rot=(TA,0,0))
for x in (-1.02, 1.02): W.add([cap((x,TY-.05,TZ),(x,F,TZ+.16), .024,.020), cap((x,TY-.03,TZ-.06),(x,F,TZ-.20), .024,.020)], '#4a88a6', res=.4)
W.add(cap((-1.02,.16,TZ+.09),(1.02,.16,TZ+.09), .015), '#4a88a6', res=.4); W.block(TX, TZ, TL+.03, .22); W.box((0,F+.075,-1.42), (2.5,.15,.52), '#8cc8c4', 'wood'); W.box((0,F+.155,-1.42), (2.56,.02,.58), CR, 'wood'); W.deck(-1.26, 1.26, -1.70, -1.13, F+.165)      # bục cho Nếp đứng sau bàn
# giá trục ruy băng bên phải: đế, cột, tay ngang (cuộn là đồ riêng)
RX, RZ = 2.72, -1.34; W.cyl((RX+.42,F,RZ-.10), .26, .045, '#8e6656', prof='wood', res=.7); W.cyl((RX+.42,F+.04,RZ-.10), .032, 2.06, '#4a88a6', res=.5); W.add(cap((RX+.42,2.14,RZ-.10),(RX-.16,2.14,RZ-.10), .026), '#4a88a6', res=.5); W.ball((RX+.42,2.20,RZ-.10), .055, YE, res=.5); W.block(RX+.42, RZ-.10, .16)
W.box((RX,1.10,RZ-.13), (.34,2.04,.03), '#fff4e0', 'wood'); W.box((RX,1.10,RZ-.15), (.42,2.12,.03), WD, 'wood'); W.box((RX,.10,RZ-.10), (.5,.08,.20), '#8e6656', 'wood'); W.block(RX, RZ-.13, .22, .06)
# tủ vải, máy may, ma nơ canh, giá treo áo, chỉ
W.shelf(-3.50, -2.72, 1.35, 1.55, .32, 3, col='#e8c498', fill='cloth'); W.shelf(3.62, -2.74, 1.20, 1.10, .30, 3, col='#e8c498', fill='cloth')
for i, (x, c) in enumerate(((3.25,'#f0826c'),(3.45,'#ffc84a'),(3.65,'#5a9cb4'),(3.86,'#a98ad6'),(4.04,'#7cc09c'))): W.add([cyl((x,1.13+F,-2.72),(x,1.15+F,-2.72), .07, n=12), cyl((x,1.32+F,-2.72),(x,1.34+F,-2.72), .07, n=12)], WD, res=.6); W.cyl((x,1.15+F,-2.72), .058, .17, c, res=.6)
W.table(-1.62, -2.42, 1.10, .50, .50, col='#f2cc9c', y=F); y0 = F+.50      # máy may
W.box((-1.62,y0+.035,-2.42), (.52,.05,.20), '#4a88a6', 'prop'); W.add([box((-1.44,y0+.16,-2.42), .045,.12,.055,.03), box((-1.62,y0+.27,-2.42), .23,.045,.05,.035), box((-1.81,y0+.18,-2.42), .035,.07,.04,.02)], '#5a9cb4', res=.6); W.add([cyl((-1.36,y0+.22,-2.42),(-1.33,y0+.22,-2.42), .075, n=14)], YE, res=.7); W.add([cap((-1.81,y0+.12,-2.42),(-1.81,y0+.05,-2.42), .006)], '#dce4ea', res=.3); W.add([cyl((-1.55,y0+.31,-2.42),(-1.55,y0+.39,-2.42), .032, n=10)], CO, res=.5); W.add([ell((-1.98,y0+.05,-2.36), .10,.045,.11)], PK, res=.5); W.add([ell((-1.30,y0+.03,-2.28), .04,.03,.04), ell((-1.22,y0+.03,-2.34), .035,.03,.035)], YE, res=.4)
def manocanh(x, z, y, c0, c1, s=1.0, váy=True):
    W.add([cyl((x,y,z),(x,y+.04,z), .15*s, n=16), cap((x,y,z),(x,y+.50*s,z), .018)], '#c49464', 'wood', res=.5); W.add(lathe([(0,.46*s),(.085*s,.47*s),(.075*s,.56*s),(.115*s,.72*s),(.105*s,.80*s),(.035*s,.85*s),(.034*s,.90*s),(0,.905*s)], (x,y,z), n=11, kz=.75), '#f4dcc0', res=.8); W.ball((x,y+.93*s,z), .035*s, '#c49464', res=.4)
    if váy: W.add(lathe([(.078*s,.57*s),(.118*s,.72*s),(.108*s,.79*s)], (x,y,z), n=11, kz=.80), c0, two=True, res=.8); W.add(lathe([(.086*s,.58*s),(.15*s,.42*s),(.23*s,.24*s),(.215*s,.235*s),(.08*s,.55*s)], (x,y,z), n=14, kz=.85), c0, res=.8); W.add([ell((x+.225*s*math.cos(a),y+.245*s,z+.19*s*math.sin(a)), .026*s) for a in np.linspace(0,6.283,13)[:-1]]+[ring((x,y+.575*s,z), .082*s,.014*s,n=11)], c1, res=.1)
    W.block(x, z, .20*s)
manocanh(-4.02, -1.18, F, '#8cc4d8', '#fff4dc', .95); manocanh(.98, -2.55, F, '#f6b0c4', '#fff4dc', .92)
W.add([cap((-.78,F,-2.62),(-.78,1.42,-2.62), .02), cap((.42,F,-2.62),(.42,1.42,-2.62), .02), cap((-.86,1.42,-2.62),(.50,1.42,-2.62), .018)], '#8e6656', res=.4); W.block(-.18, -2.62, .66, .10)
for i, (c, d) in enumerate((('#f6a48e',CR),('#8cc4d8','#ffc84a'),('#ffe09c','#f0826c'),('#c4b0ec',CR))): treo(-.62+.30*i, 1.24, -2.62+.02*(i%2), c, d, .27, .40+.05*(i%2), i%2)
W._rug = None; rx = W.rug(-.1, -.36, 2.0, .44, '#f0907c', '#fff2dc', '#5a9cb4') if hasattr(W, 'rug') else None
W.barrel if False else None
for x, z, r, h, c, f in ((4.95,-.72,.20,.32,'#4a88a6','#ffd85a'),(-4.72,-.72,.20,.32,'#f0a878','#f29eb6'),(4.80,-1.5,.18,.30,'#458a88','#f29eb6')): pt2(x, z, r, h, c, f, 0 if abs(x) > XW else F)
wbasket(W, -2.35, -2.30, .19, .22, fill='#f29eb6', y=F); wbasket(W, 2.02, -2.50, .19, .24, fill='#7ab4ec', y=F); W.block(-2.35, -2.30, .2); W.block(2.02, -2.50, .2)
for k, c in enumerate(('#f0826c','#ffc84a','#5a9cb4')): W.cyl((3.92,F,-1.95+.0*k), .001, .001, c); W.add(cap((3.72+.16*k,F+.08,-1.78+.05*(k%2)),(3.72+.16*k,F+.86-.10*k,-1.84), .068), c, res=.5); W.add(cap((3.72+.16*k,F+.86-.10*k,-1.84),(3.72+.16*k,F+.90-.10*k,-1.843), .022), WD, res=.4)
W.block(3.88, -1.80, .26, .14)
lampL(W, -1.05, HB-.0, -1.6, '#f0826c', .30) if False else None
nhaxa(-6.6, -5.6, 2.8, 2.0, 3.2, '#fbe8dc', '#e88a74', '#4a88a6'); nhaxa(6.2, -5.4, 2.8, 2.0, 3.3, '#fff0d8', '#7ea4c4', '#458a88'); W.tree(-5.7, -3.4, 1.05); W.tree(5.6, -3.4, 1.1); W.tree(1.6, -5.8, 1.35); sh2(5.6, -2.0, .48, '#fff0b0'); W.lamp(-5.3, -.72, 1.9, '#4f7a8c'); W.fence(5.2, -2.7, 6.8, -2.7)

# ═════ c · phòng gương
W.zone('c')
W.paving(-5.0, 5.0, -3.25, -.03, 'floortile', '#efe4f2'); W.add([box((x,.022,-.03), .30,.022,.05,.012) for x in np.arange(-4.7, 5.0, .62)], '#d4c4dc', 'stone', res=.35)
W.mesh([(-.30+1.95*math.cos(a),.018,-.92+.72*math.sin(a)) for a in np.linspace(0,6.283,33)[:-1]], [tuple(range(32))], '#f6b4c0', 'stone', 'fabric', flip_to=(0,1,0)); W.mesh([(-.30+1.72*math.cos(a),.022,-.92+.60*math.sin(a)) for a in np.linspace(0,6.283,33)[:-1]], [tuple(range(32))], '#fde4dc', 'stone', 'fabric', flip_to=(0,1,0))
GCX, GCZ, GR, N_ = -.30, .25, 3.05, 10; GA = [math.radians(-57+12.667*k) for k in range(N_)]; HG = 1.62; DA = math.radians(12.667)/2
pg = lambda a, r, y=0: (GCX+r*math.sin(a), y, GCZ-r*math.cos(a))
for k, a in enumerate(GA):      # mười hốc gương trên tường cong: khung vàng vòm, đáy hốc xanh nhạt; Vua trong gương là đồ riêng
    nn = (-math.sin(a), 0, math.cos(a)); w0, OW, OH = GR*math.tan(DA), .245, 1.02
    def L(u, y, d, a=a): return (GCX+(GR+d)*math.sin(a)+u*math.cos(a), y, GCZ-(GR+d)*math.cos(a)+u*math.sin(a))
    ar = [(OW*math.cos(t), OH-.22+.22*math.sin(t)) for t in np.linspace(0, math.pi, 11)]; op = [(OW,.12)]+ar+[(-OW,.12)]
    mau = '#f4e4f4' if k % 2 else '#fbeef0'
    W.mesh([L(-w0,0,0), L(-OW,0,0), L(-OW,HG,0), L(-w0,HG,0)], [(0,1,2,3)], mau, 'architecture', 'plaster', flip_to=nn); W.mesh([L(OW,0,0), L(w0,0,0), L(w0,HG,0), L(OW,HG,0)], [(0,1,2,3)], mau, 'architecture', 'plaster', flip_to=nn); W.mesh([L(-OW,0,0), L(OW,0,0), L(OW,.12,0), L(-OW,.12,0)], [(0,1,2,3)], mau, 'architecture', 'plaster', flip_to=nn)
    for i in range(len(ar)-1): W.mesh([L(ar[i][0],ar[i][1],0), L(ar[i+1][0],ar[i+1][1],0), L(ar[i+1][0],HG,0), L(ar[i][0],HG,0)], [(0,1,2,3)], mau, 'architecture', 'plaster', flip_to=nn)
    W.mesh([L(-OW,.12,.42), L(OW,.12,.42), L(OW,OH+.02,.42), L(-OW,OH+.02,.42)], [(0,1,2,3)], '#cfe4f6', 'trim', flip_to=nn, bake=False); W.mesh([L(-OW,.12,0), L(OW,.12,0), L(OW,.12,.42), L(-OW,.12,.42)], [(0,1,2,3)], '#dcdcf4', 'trim', flip_to=(0,1,0), bake=False)
    for s in (-1,1): W.mesh([L(s*OW,.12,0), L(s*OW,.12,.42), L(s*OW,OH,.42), L(s*OW,OH,0)], [(0,1,2,3)], '#b8d0ec', 'trim', flip_to=(-s*math.cos(a),0,-s*math.sin(a)), bake=False)
    W.mesh([L(-OW,OH,0), L(OW,OH,0), L(OW,OH,.42), L(-OW,OH,.42)], [(0,1,2,3)], '#b8d0ec', 'trim', flip_to=(0,-1,0), bake=False)
    W.mesh([L(-.20,.62,.40), L(-.12,.62,.40), L(.10,.98,.40), L(.02,.98,.40)], [(0,1,2,3)], '#eef8ff', 'trim', flip_to=nn, bake=False)
    W.add(tube([L(x,y,-.02) for x, y in op], .030), '#ffcf6c' if k % 2 == 0 else '#f6b0a0', 'trim', res=.42); W.add(ell(L(0,OH+.05,-.04), .045), '#ffe9a8', res=.4); m = L(0,0,.2); W.block(m[0], m[2], .30)
W.add(tube([pg(a, GR-.02, HG) for a in np.linspace(GA[0]-DA, GA[-1]+DA, 21)], .055), CR, 'trim', res=.45)
for a in np.linspace(GA[0]-DA, GA[-1]+DA, 11): x, y, z = pg(a, GR-.02, HG+.10); denquad(x, y+.02, z, .055)
for i, a in enumerate((GA[0]-DA, GA[-1]+DA)): x, y, z = pg(a, GR); W.cyl((x,0,z), .10, HG+.25, CR, r2=.085, prof='trim', res=.6); W.ball((x,HG+.34,z), .10, YE, res=.5); W.block(x, z, .13)
W.sign('Phòng gương', (GCX, 1.37, GCZ-GR+.075), .98, .24, bg='#3c80a6')
# ghế đẩu nệm giữa đường áo đi qua
W.cyl((.92,0,-1.12), .20, .20, '#ffcf6c', r2=.17, res=.7); W.add([ell((.92,.235,-1.12), .235,.075,.235)], '#7cc0c4', res=.8); W.block(.92, -1.12, .24)
# cửa vòm bên phải (đuôi áo chui ra)
DX, DZ = 3.42, -1.92
for s in (-1,1): W.box((DX+s*.50,.62,DZ), (.15,1.24,.22), '#8cc8c4', 'architecture'); W.box((DX+s*.50,.08,DZ), (.21,.16,.28), CR, 'trim'); W.block(DX+s*.50, DZ, .09, .12)
W.add(tube([(DX+.50*-math.cos(t),1.24+.46*math.sin(t),DZ) for t in np.linspace(0,math.pi,13)], .085), '#8cc8c4', res=.6); W.add(tube([(DX+.60*-math.cos(t),1.24+.56*math.sin(t),DZ+.04) for t in np.linspace(0,math.pi,13)], .026), YE, 'trim', res=.4); W.ball((DX,1.86,DZ+.04), .075, YE, res=.5)
quad((DX+.55,DZ-.02), (5.0,DZ-.02), 0, 1.25, '#fbeef0'); W.box(((DX+.55+5.0)/2,1.28,DZ), (.95+.12,.08,.16), CR, 'trim'); W.block(4.50, DZ, .50, .07); W.box((4.50,.80,DZ+.02), (.50,.58,.04), WD, 'wood'); W.box((4.50,.80,DZ+.045), (.40,.48,.02), '#ffe6b0', 'trim'); W.add(extr([(-.04,.16),(.04,.16),(.06,.05),(.15,-.16),(-.15,-.16),(-.06,.05)], .012, (4.50,.80,DZ+.06)), CO, res=1)
# tủ mũ bên trái
W.box((-3.95,.90,-2.32), (1.10,1.72,.04), '#5a9cb4', 'wood'); [W.box((-3.95+s*.54,.90,-2.15), (.06,1.72,.38), CR, 'wood') for s in (-1,1)]; [W.box((-3.95,y,-2.15), (1.10,.045,.38), CR, 'wood') for y in (.06,.52,.98,1.40,1.76)]; W.block(-3.95, -2.15, .58, .22)
def mu(x, y, z, k, c, d):
    if k == 0: W.add(lathe([(0,.0),(.13,.0),(.135,.012),(.075,.02),(.072,.13),(0,.135)], (x,y,z), n=11), c, res=.7); W.add(ring((x,y+.035,z), .074,.011,n=14), d, res=.4)
    elif k == 1: W.add(lathe([(0,.0),(.14,-.005),(.14,.008),(.085,.018),(.07,.075),(0,.095)], (x,y,z), n=11), c, res=.7); W.add([ell((x+.06,y+.035,z+.06), .030,.026,.02)], d, res=.4)
    elif k == 2: W.add([cyl((x,y,z),(x,y+.20,z), .075,.006, n=14)], c, res=.8); W.add([ell((x,y+.205,z), .025)]+[ell((x+.05*math.sin(i*2.1),y+.03+.045*i,z+.055-.012*i), .012) for i in range(3)], d, res=.35)
    else: W.add([ell((x,y+.045,z), .115,.055,.105)], c, res=.7); W.add([ell((x,y+.105,z), .022)], d, res=.35)
for i, (k, c, d) in enumerate(((0,'#5c6d86','#f0826c'),(1,'#ffe09c','#f29eb6'),(3,'#f0826c','#ffc84a'),(2,'#a98ad6','#ffe09c'),(1,'#f6b0c4','#fffaf0'),(0,'#4a9478','#ffc84a'),(3,'#7ab4ec','#fffaf0'),(2,'#f2b84c','#f0826c'),(1,'#8cc4d8','#f0826c'))): mu(-4.27+.32*(i%3), (.545,1.005,1.425)[i//3], -2.12, k, c, d)
[W.add([box((-4.22+.36*i,.24,-2.12), .15,.13,.13,.02)], c, res=.5) or W.add([box((-4.22+.36*i,.38,-2.12), .16,.025,.14,.015)], CR, res=.5) for i, c in enumerate(('#f6b0a0','#9cd0cc','#ffd880'))]
manocanh(-4.90, -1.30, 0, '#ffd880', '#f0826c', 1.0); manocanh(4.75, -1.15, 0, '#a8d8c0', '#fffaf0', .95)
W.add([ell((-3.05,.14,-1.92), .22,.14,.20)], '#f6a8bc', res=.6); W.add([ell((-3.05,.275,-1.92), .03,.02,.03)], YE, res=.4); W.block(-3.05, -1.92, .24)
for x, z, r, h, c, f in ((5.35,-1.5,.18,.30,'#f0a878','#ffd85a'),(2.72,-2.35,.16,.28,'#4a88a6','#f29eb6'),(-5.35,-.75,.20,.32,'#458a88','#ffd85a')): pt2(x, z, r, h, c, f)
nhaxa(-6.4, -5.8, 2.8, 2.0, 3.2, '#e4f0ea', '#7ea4c4', '#e0895c'); nhaxa(5.6, -5.6, 3.0, 2.1, 3.4, '#fff0d8', '#e88a74', '#4a88a6'); W.tree(-5.6, -3.4, 1.1); W.tree(3.4, -4.6, 1.15); W.tree(6.9, -3.4, 1.1); W.tree(-2.2, -5.6, 1.3); sh2(-5.8, -1.9, .48, '#f8c0d0'); W.lamp(5.95, -.72, 1.9, '#4f7a8c'); W.fence(5.3, -2.6, 7.2, -2.6)
W.zone('all', 0); forest_dry(W, .6, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
