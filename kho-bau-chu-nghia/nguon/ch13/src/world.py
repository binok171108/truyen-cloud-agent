# Chương 13 · Tốt gỗ hơn tốt nước sơn.  a: gian lớn nhà sách hai tầng: gác lửng, cầu thang, thang trượt, đèn chùm giấy, quầy dài (x -12) · b: lối đi giữa hai dãy kệ, cửa sổ tròn cuối lối (x 0) · c: góc đọc trong nhà kính vòm, đệm tròn, Cuốn Sách Cổ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch13', zones=dict(a=-12, b=0, c=12), theme='city', seed=131, path='paving', theme_over=dict(leaf=['#3c8f74', '#66b46c', '#9ccc64', '#d0e884'], flowers=dict(butter=1.0, pink=1.2, blue=.8, daisy=1.0)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, GO = '#fffaf0', '#2f7f9c', '#3f9490', '#ee7a5c', '#f6bc3c', '#e4b07c'
MAU = ('#ee6a54', '#4f9ac4', '#f6c44c', '#62b884', '#a88ad4', '#f49ab4', '#fff2d8', '#3f8a9c')
R = np.random.default_rng(13)
def hangsach(p0, L, y, H, mat='z', tb=.085, D=.16, day=.93, he=1, prof='prop'):
    """một hàng sách: bắt đầu ở p0=(x, z) mặt trước, dài L; mat 'z' = quay ra máy, '+x' / '-x' = kệ dọc lối đi (chạy lùi vào trong). he = phía thấy cạnh bên"""
    Q = {}; u = 0
    while u < L-tb*.7:
        w = tb*R.uniform(.72, 1.25); w = min(w, L-u)
        if R.random() > day: u += w*1.3; continue
        h = H*R.uniform(.66, .93); c = MAU[int(R.integers(0, 8))]; a, b = u+.003, u+w-.003; g = R.uniform(0, .025)
        if mat == 'z': f = lambda s, yy, d: (p0[0]+s, y+yy, p0[1]-g-d)
        else: k = 1 if mat == '+x' else -1; f = lambda s, yy, d: (p0[0]-k*(g+d), y+yy, p0[1]-s)
        q = [[f(a,0,0), f(b,0,0), f(b,h,0), f(a,h,0)], [f(a,h,0), f(b,h,0), f(b,h,D), f(a,h,D)]]; e = (b if he > 0 else a) if mat == 'z' else a
        q.append([f(e,0,0), f(e,h,0), f(e,h,D), f(e,0,D)]); Q.setdefault(c, []).extend(zip(q, 'abc'))
        if R.random() < .55: t = -.004; c2 = CR if c != '#fff2d8' else CO; Q.setdefault(c2, []).append(([f(a+w*.12,h*.62,t), f(b-w*.12,h*.62,t), f(b-w*.12,h*.78,t), f(a+w*.12,h*.78,t)], 'a'))
        u += w
    nx = {'z': (0,0,1), '+x': (1,0,0), '-x': (-1,0,0)}[mat]; ny = (he,0,0) if mat == 'z' else (0,0,1)
    for c, qs in Q.items():
        for kind, dr in (('a', nx), ('b', (0,1,0)), ('c', ny)):
            S = [q for q, t in qs if t == kind]
            if S: V_ = [p for q in S for p in q]; W.mesh(V_, [tuple(range(i*4, i*4+4)) for i in range(len(S))], c, prof, flip_to=dr, bake=False)
def ke(x0, x1, y0, y1, z, rows, col=GO, back='#6cb8c0', d=.28, tb=.085, day=.93):      # kệ quay ra máy, z = mặt trước
    xm, w, h = (x0+x1)/2, x1-x0, y1-y0; W.box((xm,(y0+y1)/2,z-d+.01), (w,h,.02), back)
    for x in (x0, x1): W.box((x,(y0+y1)/2,z-d/2), (.055,h,d), col, 'wood')
    for k in range(rows+1): W.box((xm, y0+.02+k*(h-.04)/rows, z-d/2), (w,.04,d), col, 'wood')
    rh = (h-.04)/rows
    for k in range(rows): hangsach((x0+.04, z-.04), w-.08, y0+.04+k*rh, rh-.05, 'z', tb, he=1 if xm < 0 else -1, day=day)
def ong(pts, r, c, prof='trim', kin=False, bake=False, m=4):      # thanh cong nhẹ, tiết diện m cạnh
    Q = [np.array(p, float) for p in pts]; n = len(Q); V_, F_ = [], []
    for i in range(n):
        t = (Q[(i+1) % n]-Q[i-1]) if kin else Q[min(n-1, i+1)]-Q[max(0, i-1)]; t = t/np.linalg.norm(t); u = np.cross(t, (0,0,1)) if abs(t[2]) < .9 else np.cross(t, (0,1,0)); u /= np.linalg.norm(u); v = np.cross(t, u); V_ += [tuple(Q[i]+r*(math.cos(2*math.pi*(k+.5)/m)*u+math.sin(2*math.pi*(k+.5)/m)*v)) for k in range(m)]
    for i in range(n if kin else n-1):
        j = (i+1) % n; F_ += [(i*m+k, i*m+(k+1)%m, j*m+(k+1)%m, j*m+k) for k in range(m)]
    if not kin: F_ += [tuple(range(m))[::-1], tuple((n-1)*m+k for k in range(m))]
    W.mesh(V_, F_, c, prof, smooth_=m > 4, bake=bake)
def vong(c, R_, r, col, axis='z', n=20, prof='trim'): ong([(c[0]+R_*math.cos(a), c[1]+(R_*math.sin(a) if axis == 'z' else 0), c[2]+(0 if axis == 'z' else R_*math.sin(a))) for a in np.linspace(0, 2*math.pi, n, endpoint=False)], r, col, prof, kin=True)
def pt(W, x, z, r=.2, h=.3, col='#4a88a6', fl=None, plant='#6cc054', y=None, dark='#3f9454'):      # chậu hoa nhẹ
    q = W.rs; y = W._floor(x, z) if y is None else y; W.add([cyl((x,y,z), (x,y+h*.88,z), r*.66, r*.98, n=10), cyl((x,y+h*.84,z), (x,y+h,z), r*1.12, n=10)], col, res=.3)
    W.add([ell((x+math.cos(a)*r*.5, y+h+r*(.50+.3*(k%2)), z+math.sin(a)*r*.5), r*.70) for k, a in enumerate((.5,2.1,3.7,5.2))], lambda P, n: mix(dark, plant, ss(n[:,1], -.3, .8)), 'foliage', res=.14, bake=False)
    if fl: bloom(W, [(x+math.cos(a)*r*.85, y+h+r*(.85+.5*(k%3)/2), z+r*(.55+.35*math.sin(a))) for k, a in enumerate(np.linspace(.2, 3.0, 7))], max(.034, r*.24), fl)
    if h > .22: W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def shr(W, x, z, s=.4, fl=None, c=('#3f9454', '#a8dc62')):      # bụi cây nhẹ, hoa năm cánh
    y = W.h(W.x0+x, z); W.add([ell((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s) for k in range(3)], lambda P, n: mix(c[0], c[1], ss(n[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.42)
    if fl: bloom(W, [(x+math.cos(a)*s*(.55+.3*(k%2)), y+(.52+.42*math.sin(a))*s, z+.46*s) for k, a in enumerate(np.linspace(.2, 2.9, 8))], .13*s, fl)
def cuaso(cx, cy, z, w, h, cua=None, sang=False):      # cửa sổ nhà phía xa
    W.box((cx,cy,z+.03), (w+.16,h+.16,.06), CR, 'trim'); W.box((cx,cy,z+.064), (w,h,.01), grad('#ffd890', '#fff2c8', cy-h/2, cy+h/2) if sang else grad('#8cc8ea', '#e0f4fc', cy-h/2, cy+h/2), 'trim'); W.box((cx,cy,z+.075), (.04,h,.02), CR, 'trim'); W.box((cx,cy+.05,z+.075), (w,.04,.02), CR, 'trim')
    if sang: W.box((cx,cy,z+.071), (w,h,.004), '#ffe0a0', 'glow', bake=False)
    if cua: [W.box((cx+s*(w/2+.26),cy,z+.04), (.30,h+.1,.05), cua, 'trim') for s in (-1,1)]
def nhapho(x, z, w, wh, c, mai, cua, cot=2, sang=True):
    W.house(x, z, w=w, d=2.2, wh=wh, rh=wh+(1.0 if mai else .12), axis='x', wall=('plaster', c), roof=('tiles', mai or '#e8dcc8'), ridge='#c0645a')
    for j in range(2):
        for i in range(cot): cuaso(x-w/2+w*(i+.5)/cot, .95+1.4*j, z, .62, .78, cua if w/cot > 1.2 else None, sang and (i+j) % 2 == 0)
def cot(x, z, h, r=.055, y=0, c=CR): W.cyl((x,y,z), r, h, c, prof='trim', res=.45); W.cyl((x,y,z), r*1.6, .09, YE, prof='trim', res=.45); W.cyl((x,y+h-.10,z), r*1.7, .08, YE, prof='trim', res=.45)
def lancan(x0, x1, y, z, h=.42, c=BL):      # lan can gác lửng: nan mảnh, tay vịn gỗ
    n = int((x1-x0)/.17); W.box(((x0+x1)/2,y+h,z), (x1-x0,.05,.07), GO, 'wood'); W.box(((x0+x1)/2,y+.05,z), (x1-x0,.03,.04), c, 'trim')
    for k in range(n+1): x = x0+(x1-x0)*k/n; W.box((x,y+h/2+.02,z), (.024,h-.04,.024), c, 'trim')
    W.add([ell((x0+(x1-x0)*(k+.5)/n,y+h*.55,z+.004), .034,.05,.016) for k in range(0,n,2)], YE, res=.25)
def dentrum(x, y, z, r=.50, tran=3.7):      # đèn chùm giấy: ba tầng tờ giấy quanh khung tròn, quả cầu sáng ở giữa
    W.add([cap((x,y+.42,z), (x,tran,z), .009)], YE, res=.3); [vong((x,y+q,z), r*s, .014, YE, 'y', 20) for q, s in ((0,1.0), (.20,.70), (.38,.38))]
    W.add([ell((x,y+.06,z), .17,.17,.17)], '#fff0c4', res=.55); W.add([ell((x,y+.06,z), .175,.175,.175)], '#ffe0a0', 'glow', res=.55, bake=False)
    for q, s, n, h, cs in ((0,1.0,20,.25,(CR,'#ffe2b8')), (.20,.70,15,.21,('#ffd8c0',CR)), (.38,.38,9,.18,(CR,'#bfe4ec'))):
        for i in range(n):
            a = 2*math.pi*(i+.5*(q == .20))/n; t = 2*math.pi*r*s/n*.46; ca, sa = math.cos(a), math.sin(a); o = r*s; hh = h*(1 if i % 2 else .82); P0 = lambda u, v, k: (x+ca*(o+k)-sa*u, y+q+v, z+sa*(o+k)+ca*u); V_ = [P0(-t,.0,.012), P0(t,.0,.012), P0(t*.9,-hh,.05), P0(-t*.9,-hh,.05)]
            s_ = 1 if sa > -.1 else -1; W.mesh(V_, [(0,1,2,3)], cs[i%2], 'trim', flip_to=(ca*s_,0,sa*s_), bake=False)
def hac(x, y, z, c, tran, s=.13):      # hạc giấy treo
    W.add([cap((x,y+.02,z), (x,tran,z), .004)], CR, res=.15)
    for V_, c_ in (([(0,0,0), (-1.0,.55,.1), (-.25,.05,.25)], c), ([(0,0,0), (1.0,.55,.1), (.25,.05,.25)], c), ([(-.25,.05,.2), (.25,.05,.2), (0,-.35,.1)], CR), ([(.2,0,.1), (.75,-.1,.1), (.2,-.18,.1)], c), ([(-.2,0,.1), (-.62,.38,.1), (-.18,-.14,.1)], c)):
        P_ = [(x+a*s, y+b*s, z+d*s) for a, b, d in V_]
        for q in (1, -1): W.mesh(P_, [(0,1,2)], c_, 'trim', flip_to=(0,.2*q,q), bake=False)
def chong(x, y, z, n, s=1.0, k0=0):      # chồng sách nằm
    for k in range(n): W.box((x+.012*((k*7+k0)%3-1), y+(.022+.044*k)*s, z), (.25*s,.040*s,.18*s), MAU[(k*3+k0)%6], rot=(0,((k*5+k0)%5-2)*6,0)); W.box((x+.012*((k*7+k0)%3-1), y+(.022+.044*k)*s, z+.004), (.238*s,.028*s,.178*s), CR, rot=(0,((k*5+k0)%5-2)*6,0))
def dem(x, z, c, r=.30, y=None, blk=True):      # đệm tròn dày, có múi và cúc
    y = W._floor(x, z) if y is None else y; W.add([ell((x,y+.105,z), r,.105,r)], lambda P, n: mix(c, '#fff8ea', ss(np.sin(np.arctan2(P[:,2]-z, P[:,0]-x)*8), .45, .95)*.55), res=.62); W.add([ell((x,y+.205,z), .036,.018,.036)], YE, res=.3); W.clear(x-r, x+r, z-r, z+r)
    if blk: W.block(x, z, r)
# ═════ a · gian lớn hai tầng
W.zone('a')
XW, ZB, ZF, HW, GY, GZF = 3.95, -3.35, -.12, 3.12, 1.70, -2.55      # nửa bề ngang, tường sau, mép trước, cao tường, sàn gác, mép gác
W.mesh([(-XW-.05,.05,ZF), (XW+.05,.05,ZF), (XW+.05,.05,ZB), (-XW-.05,.05,ZB)], [(0,1,2,3)], '#ffedd2', 'wood', 'deck', flip_to=(0,1,0)); W.box((0,.02,ZF+.03), (2*XW+.2,.09,.08), '#c8a088', 'stone'); W.deck(-XW, XW, ZB, ZF, .05); W.clear(-XW-.1, XW+.1, ZB-.2, ZF+.1)
W.box((0,HW/2,ZB-.06), (2*XW,HW,.12), '#ffeec4', 'architecture', 'plaster'); W.block(0, ZB, XW, .12)
for s in (-1, 1): W.box((s*XW,HW/2,ZB+.62), (.12,HW,1.24), '#c8e8e4', 'architecture', 'plaster'); W.box((s*XW,HW/2,ZB+1.25), (.18,HW,.12), CR, 'trim'); W.block(s*XW, ZB+.62, .10, .68)
W.box((0,HW+.05,ZB+.05), (2*XW+.3,.14,.30), CR, 'trim'); W.box((0,HW-.08,ZB+.04), (2*XW,.08,.16), YE, 'trim')
W.add([extr([(-1.25,0)]+[(-1.25*math.cos(a), .16+.34*math.sin(a)) for a in np.linspace(0,math.pi,13)]+[(1.25,0)], .10, (0,HW+.08,ZB+.12))], BL, 'trim', res=.7); W.sign('Nhà Sách Lớn', (0, HW+.27, ZB+.21), 1.72, .32, bg='#e8604c', edge='#f6bc3c')
# vòm kính: sườn cong mảnh phía trên
for x in (-3.95, -2.0, 2.0, 3.95): ong([(x, HW+.10+.95*math.sin(math.pi*t)*(1-.25*t), ZB+(ZF-ZB)*t) for t in np.linspace(0,1,9)], .028, CR)
for t in (.25, .5): W.add([cap((-XW, HW+.10+.95*math.sin(math.pi*t)*(1-.25*t), ZB+(ZF-ZB)*t), (XW, HW+.10+.95*math.sin(math.pi*t)*(1-.25*t), ZB+(ZF-ZB)*t), .018)], CR, 'trim', res=.3)
for s in (-1, 1): cot(s*XW, ZF-.04, HW+.1, .075); W.block(s*XW, ZF-.04, .13)
W.box((0,HW+.16,ZF-.04), (2*XW+.2,.12,.12), CR, 'trim')
# tầng dưới: bốn khoang kệ dưới gác; tầng trên: hai khoang kệ, cửa sổ hoa hồng tròn ở giữa
for x0, x1 in ((-3.82,-2.0), (-1.92,-.04), (.04,1.92)): ke(x0, x1, .05, 1.60, ZB+.32, 4, tb=.092)
W.box((0,GY+.04,(ZB+GZF)/2), (2*XW,.10,GZF-ZB), '#eac090', 'wood'); W.box((0,GY+.03,GZF+.02), (2*XW,.15,.05), CR, 'trim')
for x in (-3.78, -1.96, 0, 1.96): cot(x, GZF-.06, GY, .045); W.block(x, GZF-.06, .09)
lancan(-XW+.08, 2.98, GY+.09, GZF)
for x0, x1 in ((-3.80,-2.32), (-2.26,-.82), (.82,2.26), (2.32,3.80)): ke(x0, x1, GY+.09, GY+1.22, ZB+.30, 3, col='#f0c48c', back='#f49a7c' if abs(x0+x1) < 4 else '#6cb8c0', tb=.098)
WY = GY+.72; W.add([cyl((0,WY,ZB+.0), (0,WY,ZB+.10), .60, n=28)], CR, 'trim', res=.9); W.add([cyl((0,WY,ZB+.10), (0,WY,ZB+.115), .52, n=28)], grad('#8cccec', '#e4f6fc', WY-.5, WY+.5), 'trim', res=.9)
W.add([cap((.52*math.cos(a),WY+.52*math.sin(a),ZB+.12), (-.52*math.cos(a),WY-.52*math.sin(a),ZB+.12), .014) for a in (0,math.pi/4,math.pi/2,3*math.pi/4)], CR, 'trim', res=.3); vong((0,WY,ZB+.13), .24, .016, CR)
for s in (-1, 1): pt(W, s*.64, ZB+.62, .10, .15, CO if s > 0 else '#3f86a8', fl='#ffd85a', y=GY+.09)
chong(-3.4, GY+1.22, ZB+.16, 3, 1.0, 1); chong(3.1, GY+1.22, ZB+.16, 3, 1.0, 4); W.add([ball((1.2,GY+1.36,ZB+.17), .12)], lambda P, n: mix('#4fa0cc', '#8ccc74', ss(nz3(P, 11), .0, .25)), res=.5)
# cầu thang lên gác bên phải: thành bậc gỗ, lan can
SX0, SZ0, NB = 2.22, -2.10, 9
for k in range(NB): W.box((SX0+.19*(k+.5), .05+(GY+.04)*(k+1)/NB-.03, SZ0-.02), (.215,.06,.72), '#eac090', 'wood'); W.box((SX0+.19*k+.012, .05+(GY+.04)*(k+.5)/NB-.02, SZ0-.02), (.02,(GY+.04)/NB,.68), CR, 'trim')
W.add([extr([(SX0,.05)]+[p for k in range(NB) for p in ((SX0+.19*k,(GY+.04)*(k+1)/NB-.01), (SX0+.19*(k+1),(GY+.04)*(k+1)/NB-.01))]+[(SX0+.19*NB,.05)], .05, (0,0,SZ0+.33))], lambda P, n: mix('#2f7f9c', '#58acbc', ss(P[:,1], .1, 1.7)), 'trim', res=.6); W.block(SX0+.19*NB/2, SZ0-.02, .19*NB/2+.04, .38)
W.add([cap((SX0+.10,.72,SZ0+.33), (SX0+.19*NB-.1,GY+.52,SZ0+.33), .030)], GO, 'wood', res=.4); W.add([cap((SX0+.19*(k+.5),(GY+.04)*(k+1)/NB,SZ0+.33), (SX0+.19*(k+.5),.72+(GY-.20)*(k+.02)/(NB-1),SZ0+.33), .013) for k in range(NB)], CR, res=.3); W.add([ball((SX0+.08,.80,SZ0+.33), .06), cap((SX0+.08,.05,SZ0+.33), (SX0+.08,.76,SZ0+.33), .032)], YE, res=.4)
for k in range(4): W.add([ell((SX0+.62+.30*k,.30+.20*k,SZ0+.362), .075+.012*k,.075+.012*k,.010)], (YE, CR, CO, CR)[k], res=.4)
# thang trượt trên thanh ray, tựa vào kệ
LX = -2.86; W.add([cap((-3.75,1.50,GZF+.10), (-2.05,1.50,GZF+.10), .018)]+[cap((x,1.50,GZF+.10), (x,1.50,GZF-.02), .012) for x in (-3.6,-2.9,-2.2)], YE, res=.4)
W.add([cap((LX+s*.19,.10,GZF+.68), (LX+s*.17,1.60,GZF+.13), .026) for s in (-1,1)]+[cap((LX-.18,.32+.23*k,GZF+.60-.084*k), (LX+.18,.32+.23*k,GZF+.60-.084*k), .018) for k in range(6)], '#d8905c', 'wood', res=.42); W.add([cyl((LX+s*.19-.02,.10,GZF+.70), (LX+s*.19+.02,.10,GZF+.70), .05) for s in (-1,1)], '#3c6c88', res=.4); W.block(LX, GZF+.42, .26, .32)
# đèn chùm giấy, hạc giấy
dentrum(-.95, 2.40, -1.70, .50, 4.02); dentrum(1.55, 2.62, -2.00, .36, 4.02)
for x, y, z, c in ((.35,2.62,-1.5,'#f49ab4'), (-2.4,2.55,-1.4,'#6cb8d8'), (2.75,2.5,-1.3,'#f6c44c'), (-.0,2.95,-1.9,'#7cc894')): hac(x, y, z, c, 4.0, .16)
# quầy dài và bục đứng phía sau
QX0, QX1, QZ, QH = -1.32, 1.86, -1.12, .52
QM = (QX0+QX1)/2; W.box((QM,.27,QZ), (QX1-QX0-.10,.44,.50), BL, 'wood'); W.box((QM,.08,QZ), (QX1-QX0-.02,.07,.58), '#c08a64', 'wood'); W.box((QM,QH-.025,QZ), (QX1-QX0,.05,.62), '#f4c890', 'wood'); W.box((QM,QH-.065,QZ+.27), (QX1-QX0-.06,.03,.05), YE, 'trim')
for k in range(6): x = QX0+.05+(QX1-QX0-.10)*(k+.5)/6; W.box((x,.28,QZ+.258), (.42,.28,.018), '#58acbc', 'trim'); W.add([extr(star(.075,.036,6), .014, (x,.28,QZ+.272))], YE if k % 2 else CR, res=.4)
W.block(QM, QZ, (QX1-QX0)/2, .31); W.mark('quay', 0, QH, QZ); W.mark('ban1', -.98, QH, QZ+.02)
W.box((QM,.12,QZ-.72), (QX1-QX0-.10,.14,.74), '#e8bc8c', 'wood'); W.deck(QX0+.05, QX1-.05, QZ-1.09, QZ-.35, .19)
# trên quầy phía phải: máy tính tiền kiểu cũ, chuông, bình hoa, chồng sách
MX = 1.46; W.box((MX,QH+.09,QZ-.02), (.34,.18,.30), CO); W.box((MX,QH+.23,QZ-.08), (.28,.14,.16), '#f49a7c', rot=(-14,0,0)); W.box((MX,QH+.36,QZ-.12), (.30,.12,.07), YE); W.box((MX,QH+.36,QZ-.082), (.24,.075,.01), '#e4f6fc'); dots(W, [(MX-.09+.06*i, QH+.205+.038*j, QZ+.028-.018*j) for i in range(4) for j in range(3)], .017, CR); W.box((MX,QH+.06,QZ+.135), (.28,.06,.012), CR); W.add([cap((MX+.17,QH+.20,QZ-.04), (MX+.21,QH+.36,QZ+.0), .011), ball((MX+.21,QH+.37,QZ+.0), .026)], YE, res=.35)
chong(1.02, QH, QZ-.12, 4, .95, 2); W.vase(1.0, QH+.176*.95, QZ-.12, '#4f9ac4', '#ffd85a', .8) if 0 else pt(W, 1.02, QZ-.12, .055, .08, '#ee7a5c', fl='#ffd85a', y=QH+.17)
W.add([ell((.62,QH+.012,QZ+.16), .062,.012,.062)], '#3c6c88', res=.4); W.add([ell((.62,QH+.035,QZ+.16), .052,.042,.052), ball((.62,QH+.082,QZ+.16), .012)], YE, res=.45)
# bàn trưng sách ba tầng tròn bên trái, quả địa cầu đứng và chậu cọ bên phải, thảm dài
TX, TZ = -3.02, -.92
for y, r, h, c in ((.05,.52,.24,TE), (.29,.36,.22,'#58b0a8'), (.51,.20,.20,TE)): W.cyl((TX,y,TZ), r*.94, h-.03, c, prof='wood'); W.cyl((TX,y+h-.03,TZ), r, .03, '#f4c890', prof='wood')
for r, y, n, k0 in ((.43,.29,7,0), (.275,.51,5,2)):
    for i in range(n):
        a = math.pi*(i+.5)/n; c = MAU[(i*3+k0)%6]; W.add([box((0,.095,0), .066,.095,.014,.004)], c, at=(TX+r*math.cos(a),y,TZ+r*math.sin(a)), yaw=90-math.degrees(a)); W.add([ell((0,.115,.016), .034,.034,.006)], YE if c != YE else CO, at=(TX+r*math.cos(a),y,TZ+r*math.sin(a)), yaw=90-math.degrees(a), res=.3)
W.box((TX,.80,TZ), (.24,.17,.035), '#ee6a54', rot=(-14,0,0)); W.box((TX,.80,TZ+.02), (.10,.08,.012), YE, rot=(-14,0,0)); W.block(TX, TZ, .54)
UX, UZ = 3.15, -1.05; W.add([cap((UX,.05,UZ), (UX,.42,UZ), .030)]+[cap((UX,.16,UZ), (UX+.24*math.cos(a),.06,UZ+.24*math.sin(a)), .024) for a in (.5,2.6,4.7)], '#d8905c', 'wood', res=.4); vong((UX,.72,UZ), .315, .020, '#d8905c', n=22); W.add([ball((UX,.72,UZ), .285)], lambda P, n: mix(mix('#4a9ccc', '#90d4ec', ss(n[:,1], -.4, .9)), '#8ccc6c', ss(nz3(P*1.0, 5.5, 3), .02, .14)), res=.9); W.block(UX, UZ, .34)
palm(W, 3.72, -1.72, .52) if 0 else None
W.rug(.2, -.44, 4.6, .52, '#ee8a74', '#fff2dc', '#3f94a8')
pt(W, 2.42, -.46, .19, .30, '#ee7a5c', fl='#ffd85a'); pt(W, -3.72, -.36, .17, .28, '#3f86a8', fl='#f49ab4')
for x in (-1.96, 0, 1.96): W.lantern(x, 1.36, GZF+.05, .085, CO if x == 0 else '#58acbc')
W.picture(2.55, 1.20, ZB+.05, .5, .4, 'boat')
# phố hai bên nhà sách
nhapho(-6.0, -3.9, 2.8, 3.0, '#f9c4a4', '#4f92ac', '#3f9490'); nhapho(6.1, -4.6, 2.7, 3.1, '#bfe0dc', '#ee8468', '#f0a850'); W.house(-2.4, -7.6, w=3.0, d=2.2, wh=4.1, rh=5.1, axis='x', wall=('plaster','#ffe0a4'), roof=('tiles','#ee9070'), corner=None); W.house(2.4, -8.2, w=3.2, d=2.2, wh=4.4, rh=5.4, axis='x', wall=('plaster','#cfe0f0'), roof=('tiles','#5a9cb8'), corner=None)
W.tree(-5.3, -2.2, 1.05); W.tree(5.5, -2.5, 1.1); W.lamp(4.75, -.95, 2.0, '#2f7088'); shr(W, -4.75, -.95, .42, fl='#f8c0d0'); shr(W, 5.7, -1.1, .42, fl='#ffe28a')
# ═════ b · lối đi giữa hai dãy kệ
W.zone('b')
BW, BZB = 3.7, -4.7
W.mesh([(-BW,.05,ZF), (BW,.05,ZF), (BW,.05,BZB), (-BW,.05,BZB)], [(0,1,2,3)], '#ffe8cc', 'wood', 'deck', flip_to=(0,1,0)); W.box((0,.02,ZF+.03), (2*BW+.1,.09,.08), '#c8a088', 'stone'); W.deck(-BW, BW, BZB, ZF, .05); W.clear(-BW-.1, BW+.1, BZB-.2, ZF+.1)
W.box((0,1.25,BZB-.06), (2*BW,2.50,.12), '#cdeae4', 'architecture', 'plaster'); W.block(0, BZB, BW, .12); W.box((0,2.54,BZB+.02), (2*BW+.2,.12,.24), CR, 'trim')
KX, KZ0, KZ1, KH = 2.02, -1.18, -4.45, 2.02      # hai dãy kệ dọc
for s in (-1, 1):
    zm, L, RO = (KZ0+KZ1)/2, KZ0-KZ1, 'roofo' if s < 0 else 'wood'; W.box((s*(KX+.17),KH/2+.05,zm), (.03,KH,L), '#6cc0c0', RO); W.box((s*(KX+.10),KH+.07,zm), (.40,.06,L+.08), '#f4c890', RO); W.box((s*(KX+.10),KH/2+.05,KZ0+.02), (.38,KH,.05), '#e8604c' if s < 0 else BL, RO)
    
    for j in range(3):      # đầu kệ: ba nấc bày sách quay bìa ra ngoài
        y = .36+.56*j; W.box((s*(KX+.10),y,KZ0+.09), (.34,.035,.12), '#f4c890', RO); c = MAU[(j*2+(3 if s > 0 else 1)) % 6]; W.box((s*(KX+.10),y+.20,KZ0+.085), (.25,.35,.035), c, RO, rot=(-7,0,0)); W.box((s*(KX+.10),y+.09,KZ0+.118), (.17,.035,.01), CR, rot=(-7,0,0)); W.add([(extr(star(.075,.036,6), .014, (s*(KX+.10),y+.24,KZ0+.103)) if (j+s) % 2 else extr(circle(.066, 14), .014, (s*(KX+.10),y+.24,KZ0+.103)))], YE if c != '#f6c44c' else CO, res=.35)
    for k in range(4): z = KZ0-L*(k+1)/4+.02; W.box((s*(KX+.06),KH/2+.05,z), (.24,KH,.05), GO, RO)
    for k in range(6): W.box((s*(KX+.06),.08+k*(KH-.06)/5,zm), (.24,.04,L), GO, RO)
    for k in range(5): hangsach((s*(KX-.02), KZ0-.04), L-.08, .10+k*(KH-.06)/5, (KH-.06)/5-.05, '+x' if s < 0 else '-x', .112, D=.12, day=.95, prof='roofo' if s < 0 else 'prop')
    W.block(s*(KX+.10), zm, .21, L/2+.04); chong(s*(KX+.08), KH+.10, KZ0-.3, 3, .95, s+3); pt(W, s*(KX+.08), KZ0-1.2, .10, .14, CO if s < 0 else '#f6bc3c', y=KH+.10); W.add([ball((s*(KX+.08),KH+.24,KZ0-2.1), .13)], '#f49ab4' if s < 0 else '#7cc894', res=.4)
    ke(min(s*2.36,s*3.62), max(s*2.36,s*3.62), .05, 1.86, -2.35, 5, tb=.10); W.block(s*2.99, -2.5, .64, .18); chong(s*2.7, 1.86, -2.5, 4, 1.0, 2); pt(W, s*3.3, -2.5, .10, .14, '#3f86a8', y=1.86)
    W.box((s*2.99,.23,-1.62), (.80,.05,.40), '#f4c890', 'wood'); [W.box((s*2.99+q*.32,.13,-1.62), (.06,.16,.32), '#c08a64') for q in (-1,1)]; chong(s*2.80, .255, -1.62, 5, .95, 1+s); chong(s*3.16, .255, -1.62, 3, .95, 3); W.block(s*2.99, -1.62, .42, .22)
W.sign('Truyện Tranh', (-(KX+.10), KH+.29, KZ0+.06), .86, .22, bg='#e8604c', edge=YE); W.sign('Cổ Tích', (KX+.10, KH+.29, KZ0+.06), .74, .22, bg=BL, edge=YE)
# cuối lối: cửa sổ tròn lớn, ghế bệ có đệm
VY = 1.50; W.add([cyl((0,VY,BZB), (0,VY,BZB+.12), .86, n=32)], CR, 'trim', res=1.0); W.add([cyl((0,VY,BZB+.12), (0,VY,BZB+.135), .76, n=32)], grad('#ffe2a8', '#a8dcf0', VY-.45, VY+.6), 'trim', res=1.0)
W.add([extr([(-.62,-.44), (-.40,-.22), (-.12,-.12), (.14,-.22), (.40,-.10), (.66,-.36), (.58,-.49), (.36,-.66), (0,-.752), (-.36,-.66), (-.58,-.49)], .012, (0,VY,BZB+.139))], '#8ccc74', 'trim'); W.add([extr([(-.60,-.46), (-.2,-.42), (.2,-.50), (.60,-.46), (.36,-.66), (0,-.75), (-.36,-.66)], .012, (0,VY,BZB+.146))], '#5cb06c', 'trim'); W.add([extr(circle(.12, 16), .012, (.34,VY+.24,BZB+.140))], '#fff4c4', 'trim'); W.add([ell((x,VY+y,BZB+.14), .13*q,.055*q,.012) for x, y, q in ((-.34,.30,1.1), (-.22,.35,.8), (.10,.06,.8))], '#ffffff', res=.3)
for s in (-1, 1): W.curtain(s*1.12, 1.52, BZB+.05, .34, 1.62, '#f49a7c'); W.picture(s*1.62, 1.62, BZB+.05, .42, .54, 'flower' if s < 0 else 'star')
W.bunting((-1.9,2.42,BZB+.16), (1.9,2.42,BZB+.16), 16, sag=.12)
W.add([cap((.76*math.cos(a),VY+.76*math.sin(a),BZB+.15), (-.76*math.cos(a),VY-.76*math.sin(a),BZB+.15), .020) for a in (0,math.pi/3,2*math.pi/3)], BL, 'trim', res=.3); vong((0,VY,BZB+.155), .34, .022, BL)
W.box((0,.28,BZB+.34), (3.2,.44,.50), '#58acbc', 'wood'); W.box((0,.52,BZB+.34), (3.24,.06,.54), '#f4c890', 'wood'); W.block(0, BZB+.34, 1.6, .28); [cushion(W, x, .54, BZB+.34, c, .23) for x, c in ((-1.15,CO), (-.45,YE), (.4,'#6cb8d8'), (1.1,'#f49ab4'))]
W.mesh([(-.62,.058,-.5), (.62,.058,-.5), (.62,.058,-4.1), (-.62,.058,-4.1)], [(0,1,2,3)], '#ee8a74', flip_to=(0,1,0), bake=False); [W.mesh([(-.62,.061,z), (.62,.061,z), (.62,.061,z-.10), (-.62,.061,z-.10)], [(0,1,2,3)], c, flip_to=(0,1,0), bake=False) for z, c in ((-.56,CR), (-.74,BL), (-1.6,CR), (-2.4,CR), (-3.2,CR), (-3.9,BL))]
# vòm mảnh, đèn lồng giấy tròn, hạc giấy dọc lối
for z in (-1.3, -3.0, BZB+.1): ong([(-KX*math.cos(a)-0, 2.24+.95*math.sin(a), z) for a in np.linspace(0,math.pi,15)], .030, CR)
W.add([cap((0,3.19,-1.3), (0,3.19,BZB), .018)], CR, 'trim', res=.3)
for x, y, z, c, r in ((-.75,2.52,-1.9,'#fff2d0',.19), (.72,2.66,-2.5,'#ffd8c0',.22), (-.45,2.62,-3.4,'#d4eef0',.20)): W.add([cap((x,y+r,z), (x,3.02,z), .006)], CR, res=.15); W.add([ell((x,y,z), r,r*.92,r)], lambda P, n, c=c, y=y: mix(c, '#f0b888', (np.sin((P[:,1]-y)*90) > .72)*.5), res=.7); W.add([ell((x,y,z), r*1.02,r*.94,r*1.02)], '#ffd890', 'glow', res=.6, bake=False)
for x, y, z, c in ((.05,2.45,-1.5,'#6cb8d8'), (1.1,2.35,-1.7,'#f49ab4'), (-1.2,2.4,-2.6,'#f6c44c')): hac(x, y, z, c, 3.1, .15)
stool(W, -1.52, -1.95, CO, .30); chong(-1.52, .35, -1.95, 3, .85, 2); W.block(-1.52, -1.95, .17); wbasket(W, 1.48, -2.55, .19, .24, '#d8a868', y=.05); W.add([cap((1.42+.05*k,.24,-2.58+.03*(k%2)), (1.36+.10*k,.56,-2.62), .030) for k in range(3)], CR, res=.35); W.block(1.48, -2.55, .2)
nhapho(-5.4, -4.4, 2.5, 3.1, '#c4dcf0', '#ee8468', '#f0a850'); nhapho(5.5, -4.9, 2.6, 3.0, '#ffd8a0', '#4f92ac', '#3f9490'); W.tree(-4.9, -2.3, 1.05); W.tree(4.95, -2.5, 1.1); W.tree(-2.2, -7.0, 1.7); W.tree(2.3, -7.4, 1.8)
pt(W, -3.85, -.55, .19, .30, '#3f86a8', fl='#ffd85a'); pt(W, 3.55, -.55, .19, .30, CO, fl='#ffe28a'); shr(W, 5.3, -1.0, .42, fl='#f8c0d0'); W.lamp(-4.55, -.95, 2.0, '#2f7088')
# ═════ c · góc đọc trong nhà kính vòm
W.zone('c'); GX = 1.05; CX, CW, CZB = .45, 4.0, -3.75
W.mesh([(CX-CW,.03,ZF), (CX+CW,.03,ZF), (CX+CW,.03,CZB), (CX-CW,.03,CZB)], [(0,1,2,3)], '#f4ead8', 'stone', 'floortile', flip_to=(0,1,0)); W.clear(CX-CW-.1, CX+CW+.1, CZB-.2, ZF+.1); W.deck(CX-CW, CX+CW, CZB, ZF, .03)
gia_sach(W, GX, -1.55, wood_=('#b8845c', '#8a5c4c'), kieu='cot')
W.box((CX,.28,CZB), (2*CW,.56,.18), '#8cc8c4', 'architecture', 'plaster'); W.box((CX,.58,CZB+.02), (2*CW+.1,.07,.30), CR, 'trim'); W.block(CX, CZB, CW, .14)
vom = lambda x: 1.75+1.25*math.sqrt(max(0, 1-((x-CX)/CW)**2))      # mép vòm kính
for k in range(11): x = CX-CW+2*CW*k/10; W.box((x,(.6+vom(x))/2,CZB), (.05 if k % 5 else .09,vom(x)-.6,.06), CR if k % 5 else BL, 'trim')
for y in (1.25, 1.90): W.box((CX,y,CZB), (2*CW,.04,.05), CR, 'trim')
ong([(CX+CW*math.cos(a), 1.75+1.25*math.sin(a), CZB) for a in np.linspace(0,math.pi,21)], .055, BL)
for y in (2.35,): xx = CW*math.sqrt(1-((y-1.75)/1.25)**2); W.box((CX,y,CZB), (2*xx,.04,.05), CR, 'trim')
for k in (1, 3, 5, 7, 9): x = CX-CW+2*CW*k/10; ong([(CX+(x-CX)*(1+.04*t), vom(x)+.55*math.sin(t*math.pi*.5), CZB+(ZF-CZB)*t) for t in np.linspace(0,1,7)], .024, CR)
for s in (-1, 1): W.box((CX+s*CW,.28,CZB+.75), (.16,.56,1.5), '#8cc8c4', 'architecture', 'plaster'); W.box((CX+s*CW,.58,CZB+.75), (.26,.07,1.55), CR, 'trim'); W.block(CX+s*CW, CZB+.75, .14, .78); [W.box((CX+s*CW,1.18,CZB+z), (.05,1.16,.05), CR, 'trim') for z in (.75,1.48)]; W.box((CX+s*CW,1.75,CZB+.75), (.06,.06,1.5), BL, 'trim')
# chậu cây trên bệ, giỏ treo, dây leo
for k, (x, c, f) in enumerate(((-2.9,CO,'#ffd85a'), (-2.1,'#3f86a8','#f49ab4'), (-1.3,YE,None), (-.45,CO,'#fff0c0'), (2.75,'#3f86a8','#ffd85a'), (3.5,CO,'#f49ab4'))): pt(W, x, CZB+.02, .13, .18, c, fl=f, y=.615)
for x, y, f in ((-2.5,1.98,'#f49ab4'), (-.75,2.30,'#ffd85a'), (2.95,2.25,'#f49ab4')): hangpot(W, x, y, CZB+.55, f, '#ee8a5c', .15, .55)
climb(W, [(CX-CW+.02,.7+.18*k,CZB+.05) for k in range(6)]+[(CX+CW*math.cos(a), 1.78+1.22*math.sin(a), CZB+.05) for a in np.linspace(math.pi,math.pi*.68,7)], .14, '#f49ab4', n=2)
# đệm tròn, thảm tròn, kệ sách thấp cong, bàn trà thấp
W.add([cyl((-1.55,.030,-1.95), (-1.55,.044,-1.95), 1.02, n=34)], lambda P, n: mix('#ee8a74', '#fff2dc', (np.sin(np.hypot(P[:,0]+1.55, P[:,2]+1.95)*21) > .1)*.9), res=1.0)
for x, z, c in ((-2.28,-2.10,'#4f9ac4'), (-1.62,-2.58,YE), (-.86,-2.30,'#f08a9c')): dem(x, z, c, .31)
dem(-2.95, -1.45, '#62b884', .30); dem(-2.12, -1.28, '#ee7a5c', .29); dem(4.12, -1.12, '#4f9ac4', .30); dem(3.70, -1.75, '#a88ad4', .30); W.add([ell((3.70,.30,-1.75), .24,.09,.24)], '#f6c44c', res=.55); chong(-1.55, .044, -1.72, 4, .9, 3); W.block(-1.55, -1.72, .16)
ke(-3.35, -1.95, .03, .56+.40, CZB+.46, 2, tb=.10); W.block(-2.65, CZB+.30, .72, .20); chong(-3.1, .96, CZB+.32, 3, .95, 1); W.add([ball((-2.25,1.10,CZB+.32), .13)], lambda P, n: mix('#4fa0cc', '#8ccc74', ss(nz3(P, 11), .0, .25)), res=.5)
ke(.10, 1.95, .03, .96, CZB+.46, 2, back='#f49a7c', tb=.10); W.block(1.0, CZB+.30, .95, .20); chong(.4, .96, CZB+.32, 4, .95, 5); pt(W, 1.62, CZB+.32, .10, .14, '#3f86a8', fl='#ffd85a', y=.96)
W.lamp(3.95, -2.75, 1.65, '#2f7088'); bulbline(W, (-3.4,2.10,-2.5), (.6,2.62,-2.9), 6, .26); bulbline(W, (.6,2.62,-2.9), (4.3,2.05,-2.5), 5, .26)
for x, y, z, c in ((-1.7,2.12,-2.4,'#6cb8d8'), (1.9,2.36,-2.6,'#f49ab4')): hac(x, y, z, c, y+.5, .15)
nhapho(-3.6, -5.6, 2.9, 2.9, '#ffd8a8', '#4f92ac', '#3f9490'); nhapho(2.9, -5.7, 2.9, 2.9, '#f8c4b4', '#5a9cb8', '#3c80a6')
W.tree(-5.4, -3.2, 1.1); W.tree(6.3, -3.0, 1.15); shr(W, -4.6, -1.0, .44, fl='#f8c0d0'); shr(W, 5.5, -1.0, .45, fl='#fff0b0')
W.zone('all', 0); forest_dry(W, .6, kinds=('round',)); skyline(W, roofs=('#e8a890', '#9cb4d4')); W.mountains('low')
W.finish(bake='nobake' not in sys.argv)
