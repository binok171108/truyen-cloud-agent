import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
import deco; SNOW = deco.SNOW = lambda P, n: mix('#c4d8f2', '#ffffff', ss(n[:, 1], -.1, .8))
def dat(x, z, y):   # đỉnh núi (khu b): sau chòi đất đổ dốc xuống biển mây
    k = float(ss(-abs(x), -15, -9)); s = float(ss(-z, 4.6, 9.5)); return y*(1-k*s)-7.5*k*s
W = World('/home/user/book/ch28', zones=dict(a=-12.5, b=0, c=12.5), theme='alpine', seed=28, path='stones', ground=dat, theme_over=dict(leaf=['#2f7a74', '#4c9c74', '#80bc70', '#b8dc8c'])); W_init(W)
CR, BL, TE, CO, YE, NV = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#4a6c9c'
r = random.Random(28)
def tuyet(P): return ss(-np.abs(P[:, 0])+1.1*nz3(P*np.array([1, 0, 1]), .7, 5), -7.0, -5.2)
_m = W.mesh
def mesh(V_, F_, col, prof='prop', *a, **k):   # đất trên đỉnh phủ tuyết
    if prof == 'terrain': c0 = col; col = lambda P, n: mix(c0(P, n), mix('#dbe8f6', '#ffffff', ss(nz3(P*np.array([1, 0, 1]), .9, 3), -.5, .5)), np.clip(tuyet(P)+.85*ss(nz3(P*np.array([1, 0, 1]), .55, 11), .34, .46)*ss(-P[:, 2], 2.2, 3.2), 0, 1))
    return _m(V_, F_, col, prof, *a, **k)
W.mesh = mesh
LOG = lambda P, n: mix('#a87450', '#e8bc84', ss(n[:, 1]*.6+n[:, 2]*.4+nz3(P*np.array([3, 1, 3]), 8)*.3, -.5, .9))
DA = lambda c0='#93a6bc', c1='#eef0ea': (lambda P, n: mix(c0, c1, ss(n[:, 1]*.8+n[:, 2]*.3+nz3(P, 4)*.35, -.55, .85)))
def da(x, z, rr=.3, sy=.7, y=None, c=DA(), hs=True): y = W.h(W.x0+x, z) if y is None else y; W.clay([(ell((0, rr*sy*.55, 0), rr, rr*sy, rr*.85), c)], (x, y, z), voxel=rr*.14, tris=int(70+230*min(rr, 1)), prof='stone'); hs and z > -3 and W.block(x, z, rr*.9)
def leu(x, z, w, d, h, c0, c1, trong='#ffe0a0', n=7):   # lều chữ A, cửa mở về phía máy quay
    V_, F_ = [], []
    for s in (-1, 1):
        b = len(V_)
        for k in range(n+1):
            t = k/n
            for q in range(3): zz = z-d*q/2; sag = .05*math.sin(t*math.pi); V_.append((x+s*(w/2*(1-t)-sag), h*t-sag*.4, zz))
        F = [(b+3*k+q, b+3*k+q+1, b+3*k+q+4, b+3*k+q+3) for k in range(n) for q in range(2)]; f = lambda P, nn: np.where((np.floor(P[:, 1]/h*n) % 2 == 0)[:, None], hexrgb(c0), hexrgb(c1))
        W.mesh(V_, F, f, 'trim', flip_to=(s, .6, 0)); W.mesh([(a-s*.02, b_-.02, c) for a, b_, c in V_], F, trong, 'trim', flip_to=(-s, -.6, 0))
    W.mesh([(x-w/2, 0, z-d), (x+w/2, 0, z-d), (x, h, z-d)], [(0, 1, 2)], trong, 'trim', flip_to=(0, 0, 1))
    for s in (-1, 1):   # vạt cửa vén
        W.mesh([(x+s*w*.48, .01, z+.02), (x+s*.03, h*.95, z+.02), (x+s*w*.34, .42*h, z+.12), (x+s*w*.33, .01, z+.10)], [(0, 1, 2, 3)], c0, 'trim', flip_to=(0, 0, 1)); W.add([cap((x+s*w*.355, .40*h, z+.12), (x+s*w*.30, .44*h, z+.14), .03)], CO, res=.3)
        W.add([cap((x+s*w*.5, 0, z+.01), (x-s*.05, h*1.05, z+.01), .028)], LOG, 'trim', res=.4)
        for zz in (z-.1, z-d+.1): W.add([cap((x+s*w*.42, h*.16, zz), (x+s*(w*.5+.34), .02, zz), .008)], '#fff6e0', 'trim', res=.3)
    W.add([cap((x, h*1.0, z+.04), (x, h*1.0, z-d-.04), .03)], LOG, 'trim', res=.4); W.block(x-w*.44, z-d/2, .12, d/2); W.block(x+w*.44, z-d/2, .12, d/2); W.block(x, z-d, w/2, .1); W.clear(x-w/2-.2, x+w/2+.2, z-d-.1, z+.15)
    W.mesh([(x-w*.46, .02, z), (x+w*.46, .02, z), (x+w*.46, .02, z-d), (x-w*.46, .02, z-d)], [(0, 1, 2, 3)], '#f2dca8', 'trim', flip_to=(0, 1, 0))
def tui(x, z, yaw, c0, rr=.10, L=.55, y=.02):   # túi ngủ
    W.add([cap((-L/2, rr, 0), (L/2, rr, 0), rr), ], c0, at=(x, y, z), yaw=yaw, res=.6); W.add([ell((-L/2-.02, rr*1.4, 0), .12, .07, .13)], '#fffaf0', at=(x, y, z), yaw=yaw, res=.45); W.add([ring((0, rr, 0), rr*1.02, .014, axis='x', n=14)], YE, at=(x, y, z), yaw=yaw, res=.35)
def balo(x, z, c0, c1, y=None, s=1.0, yaw=0):
    y = W._floor(x, z) if y is None else y; k = dict(at=(x, y, z), yaw=yaw, scale=s)
    W.add([box((0, .22, 0), .15, .21, .10, .06)], c0, res=.5, **k); W.add([box((0, .13, .10), .11, .08, .04, .03), ell((0, .42, .0), .155, .07, .12)], c1, res=.45, **k); W.add([cap((-.17, .49, 0), (.17, .49, 0), .055)], '#8cc0a0', res=.5, **k); W.add([box((q*.07, .22, .105), .012, .2, .012, .004) for q in (-1, 1)], '#fff0cc', res=.3, **k); y < .3 and W.block(x, z, .17*s)
def cot(x, z, h, y0=None, c='#5a94b0'):   # trụ cáp treo chữ A
    y0 = W.h(W.x0+x, z) if y0 is None else y0; W.add([cap((x+q*.55, y0-.2, z), (x+q*.12, y0+h, z), .075, .055) for q in (-1, 1)]+[cap((x-.36+.04*k, y0+h*(.3+.25*k), z), (x+.36-.04*k, y0+h*(.3+.25*k), z), .04) for k in range(3)]+[box((x, y0+h, z), .55, .07, .10, .02)], c, 'trim', res=.42); return y0+h+.09
def cabin(x, y, z, c, s=1.0):   # cabin cáp treo tròn trịa
    W.add([cap((x, y, z), (x, y-.42*s, z), .022*s), box((x, y-.86*s, z), .40*s, .36*s, .28*s, .12*s)], c, 'trim', res=.55); W.add([box((x+q*.19*s, y-.78*s, z+.27*s), .15*s, .16*s, .025*s, .03*s) for q in (-1, 1)], '#c4e8f4', 'trim', res=.4); W.add([box((x, y-1.12*s, z+.02), .41*s, .045*s, .29*s, .03*s)], CR, 'trim', res=.4)
def cap_(p, q, sag=.4, n=8, rr=.018): pts = [tuple(np.array(p)+(np.array(q)-np.array(p))*t-np.array([0, sag*4*t*(1-t), 0])) for t in np.linspace(0, 1, n+1)]; W.add([cap(a, b, rr) for a, b in zip(pts, pts[1:])], '#5c6d86', 'trim', res=.22, bake=False); return pts
def dachong(x, z, s=1.0, n=4):   # đá xếp chồng đánh dấu đường
    y = W.h(W.x0+x, z); [da(x+.03*math.sin(k*2), z, s*(.24-.045*k), .5, y+s*(.0+.165*k-.012*k*k), hs=False) for k in range(n)]; W.block(x, z, .24*s)
# ── a · trại dưới chân núi: mái bạt xanh che bếp đá, lều sọc, dây an toàn
W.zone('a'); X0 = .3
W.paving(-2.35, 3.0, -3.0, -.18, 'paving', '#f6eedc')
# bếp đá phẳng, tường chắn gió bằng đá
for k, (x, z, q) in enumerate(((-.42, .16, .20), (-.14, .22, .19), (.16, .22, .20), (.44, .16, .19), (-.44, -.16, .20), (.44, -.18, .20), (0, -.1, .30))): da(X0+x, -1.6+z, q, 1.15, 0, DA(('#8ea4bc', '#a4b4c4')[k % 2]), hs=False)
W.box((X0, .44, -1.6), (1.22, .08, .74), '#f4efe4', 'stone', r=.03); W.block(X0, -1.6, .62, .4); W.mark('bep', X0, .48, -1.55); W.clear(-.5, 1.1, -2.1, -1.1)
for k in range(5): da(X0-.50+.25*k, -1.90, .16, .9, .48, DA('#a0b0c4', '#f6f4ea'), hs=False)
for k in range(4): da(X0-.38+.25*k, -1.92, .14, .8, .64, DA('#8ea4bc', '#eceee8'), hs=False)
# mái bạt căng trên bốn cọc
PX, PZ_, HY = 1.95, (-.62, -2.75), (2.2, 2.0)
for s in (-1, 1):
    for z, h in zip(PZ_, HY): W.cyl((X0+s*PX, 0, z), .045, h, LOG, prof='trim', res=.42); W.block(X0+s*PX, z, .08); W.add([cap((X0+s*PX, h, z), (X0+s*(PX+.55), .03, z+(.35 if z > -1 else -.3)), .009)], '#fff6e0', 'trim', res=.3)
nx, nz = 14, 7; V_, F_ = [], []
for j in range(nz+1):
    for i in range(nx+1):
        u, v = i/nx*2-1, j/nz; V_.append((X0+u*(PX+.12), HY[0]+(HY[1]-HY[0])*v+.42*(1-u*u)*(.5+.5*math.sin(v*math.pi))-.10*math.sin(v*math.pi)*(u*u)+.05, PZ_[0]+.14+(PZ_[1]-PZ_[0]-.28)*v))
F_ = [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)]
W.mesh(V_, F_, lambda P, n: np.where((np.floor((P[:, 0]-W.zones['a']*0)*2.6) % 2 == 0)[:, None], hexrgb('#4a9cb0'), hexrgb('#6cb8c4')), 'roofo', flip_to=(0, 1, 0), smooth_=True); W.mesh([(a, b-.02, c) for a, b, c in V_], F_, '#bfe4e4', 'roofo', flip_to=(0, -1, 0), smooth_=True)
for i in range(nx): a, b = V_[i], V_[i+1]; W.mesh([a, b, (b[0], b[1]-.12, b[2]+.01), ((a[0]+b[0])/2, (a[1]+b[1])/2-.20, b[2]+.01), (a[0], a[1]-.12, a[2]+.01)], [(0, 1, 2, 3, 4)], (CR, CO)[i % 2], 'trim', flip_to=(0, 0, 1))
W.sign('Trại Chân Núi', (X0, 2.30, -.36), 1.6, .32, bg=TE, edge='#2f6664')
# đồ bếp trại sau bếp: giá cành cây treo xoong, tủ thùng gỗ, bàn gỗ thấp
W.add([cap((-1.72, 1.52, -2.72), (2.32, 1.52, -2.72), .03)], LOG, 'trim', res=.4); potrail(W, -1.35, -.25, 1.42, -2.72, 'plph'); potrail(W, .95, 2.05, 1.42, -2.72, 'psl')
W.shelf(-1.12, -2.55, 1.05, .92, .34, 2, fill='jars', col='#e2b480'); W.shelf(1.72, -2.55, .95, .92, .34, 2, fill='pots', col='#e2b480'); W.teaset(-1.3, .92, -2.5, '#e87a64', 1.1); W.books(1.5, .92, -2.52, 4); vz(W, 2.02, .92, -2.52, '#7ab8c8', '#f2b84c', .9)
lampL(W, -.55, 1.78, -1.6, YE, .32); lampL(W, 1.2, 1.78, -1.6, YE, .32)
brl(W, 1.92, -1.75, .2, .42, '#4a90b0'); W.add([cyl((1.92, .42, -1.75), (1.92, .74, -1.75), .15), cap((1.92, .52, -1.62), (1.92, .52, -1.54), .022)], '#8cd0e4', res=.5); W.add([cyl((1.92, .74, -1.75), (1.92, .79, -1.75), .09)], CR, res=.4)   # bình nước
W.table(-1.05, -1.62, .72, .52, .42, col='#e8bc84', leg='#5a9cb0'); bowl(W, -1.2, .42, -1.62, .11, CO, '#fff4dc'); board(W, -.92, .42, -1.55, .28, .2, 12); vegbasket(W, -1.62, -.98, 'mix', .17, .17)
# dây an toàn: bốn cọc sơn, dây thừng võng
POST = [(-.92, -.72), (-.12, -.50), (.72, -.50), (1.52, -.72)]
for k, (x, z) in enumerate(POST): W.add([cyl((x, 0, z), (x, .34, z), .04)], ('#fffaf0'), 'trim', res=.5); W.add([cyl((x, .12, z), (x, .22, z), .043)], CO, 'trim', res=.5); W.add([ball((x, .37, z), .05)], CO, res=.42); W.block(x, z, .07); W.mark(f'coc{k+1}', x, .42, z)
for (a, b), (c, d) in zip(POST, POST[1:]): W.add([tube([(a, .30, b), (a+(c-a)*.25, .24, b+(d-b)*.25), ((a+c)/2, .22, (b+d)/2), (a+(c-a)*.75, .24, b+(d-b)*.75), (c, .30, d)], .014)], '#ffd46c', 'trim', res=.4)
W.block(.3, -.52, 1.2, .05); W.mark('gia', 2.98, .02, -.60)
W.add([cyl((-.55, 0, -.14), (-.55, .42, -.14), .18, .17)], LOG, 'wood', res=.6); W.add([cyl((-.55, .415, -.14), (-.55, .43, -.14), .15)], '#ffe0ac', 'trim', res=.5); W.block(-.55, -.14, .18); W.mark('guc', -.55, .43, -.14)   # gốc cây đặt đồng hồ, ngoài vạch dây
# lều sọc lớn, túi ngủ, ba lô, ủng
leu(-4.15, -1.35, 2.5, 2.1, 1.95, '#4f90b8', '#fff4dc'); tui(-4.45, -2.1, 72, CO); tui(-3.85, -2.1, 104, '#5fb08c'); lampL(W, -4.15, 1.42, -1.7, YE, .22); W.bunting((-5.3, 1.7, -1.2), (-3.0, 1.7, -1.2), 1, .1) if False else None
balo(-2.72, -1.35, CO, '#f6a08a', yaw=14); balo(-2.42, -1.95, '#4a90b0', '#8cc4d8', yaw=-10, s=.92); [W.add([ell((x, .09, -.98), .05, .09, .09), ell((x, .04, -.90), .05, .045, .09)], YE, res=.4) for x in (-5.02, -4.86)]
# phơi tất giữa hai cọc, đống củi, ghế gỗ khúc
W.add([cap((x, 0, -2.2), (x, 1.45, -2.2), .035) for x in (-7.0, -5.75)], LOG, 'trim', res=.4); cap_((-7.0, 1.4, -2.2), (-5.75, 1.4, -2.2), .05, 4, .008); W.block(-7.0, -2.2, .07); W.block(-5.75, -2.2, .07)
for k, c in enumerate((CO, '#5a9cc0', YE, '#8cc26c')): x = -6.78+.27*k; W.add([box((x, 1.24, -2.2), .045, .11, .02, .015), box((x+.035, 1.13, -2.2), .08, .042, .02, .015)], c, res=.35)
for j in range(3):
    for i in range(4-j): W.add([cap((3.72+.2*i+.1*j, .10+.17*j, -2.35), (3.72+.2*i+.1*j, .10+.17*j, -1.95), .095)], LOG, 'wood', res=.42); W.add([cyl((3.72+.2*i+.1*j, .10+.17*j, -1.86), (3.72+.2*i+.1*j, .10+.17*j, -1.848), .075)], '#ffe0ac', 'trim', res=.4)
W.block(4.0, -2.1, .48, .3); W.add([cap((-3.35, .15, -.42), (-2.75, .15, -.42), .15)], LOG, 'wood', res=.6) if False else None
leu(5.75, -2.0, 1.9, 1.7, 1.5, '#f2b04c', '#fff4dc', '#ffe8b0', 5); balo(4.62, -1.5, '#7cb884', '#bce0a8', yaw=8, s=.9); W.lamp(4.7, -2.6, 1.7, '#4f7494') ; pt(W, 3.78, -.62, .18, .28, '#3f86a4', fl='#ffd85a')
# kính thiên văn, bảng bản đồ
W.add([cap((6.9, .75, -.9), (6.9+math.cos(a)*.3, 0, -.9+math.sin(a)*.3), .022) for a in (.5, 2.6, 4.7)], LOG, 'trim', res=.35); W.add([cap((6.62, .70, -.86), (7.12, 1.0, -.98), .065, .085)], '#4a90b0', res=.5); W.add([cap((7.10, .99, -.975), (7.15, 1.02, -.985), .095)], YE, res=.45); W.block(6.9, -.9, .28)
for x, z, s in ((-6.3, -3.9, 1.15), (-2.35, -4.3, 1.2), (3.3, -4.4, 1.15), (4.6, -5.2, 1.3), (-4.9, -5.4, 1.35), (7.5, -3.6, 1.1)): W.tree(x, z, s, 'pine')
for x, z, q in ((-6.4, -.9, .3), (3.45, -3.1, .4), (-2.6, -3.2, .42), (6.3, -4.4, .6), (-7.4, -1.4, .24)): da(x, z, q)
# ── b · chòi chữ A trên đỉnh cao, tuyết và biển mây
W.zone('b'); W.clear(-6.4, 6.4, -14, 1.9); HB, AP, ZF, ZK = 2.95, 4.05, -.55, -3.0
SY = lambda x: AP*(1-abs(x)/HB)
W.mesh([(-HB, .05, ZF), (HB, .05, ZF), (HB, .05, ZK), (-HB, .05, ZK)], [(0, 1, 2, 3)], '#ffffff', 'wood', 'deck', flip_to=(0, 1, 0)); W.box((0, .02, ZF+.03), (2*HB+.1, .10, .08), '#8e6656', 'stone'); W.deck(-HB, HB, ZK, ZF, .05)
for zz, d in ((ZK, 1), (ZK-.1, -1)): W.mesh([(-HB, 0, zz), (HB, 0, zz), (0, AP, zz)], [(0, 1, 2)], '#fff0d0', 'architecture', 'clapboard', flip_to=(0, 0, d))
for s in (-1, 1):
    a, b = (s*(HB+.12), -.02), (0, AP+.14); L = math.hypot(a[0], b[1]); q = lambda x, y, z, u: (x, y, z)
    n = 6; VV = [(a[0]*(1-t), a[1]+(b[1]-a[1])*t, z) for t in np.linspace(0, 1, n+1) for z in (ZF+.32, ZK-.25)]; FF = [(2*k, 2*k+1, 2*k+3, 2*k+2) for k in range(n)]; UV = [(v[2]/1.7, (i//2)/n*L/1.7) for i, v in enumerate(VV)]
    W.mesh(VV, FF, '#6aa0c4', 'roofo', 'shingle', UV, flip_to=(s, .6, 0)); W.mesh([(x-s*.10, y-.07, z) for x, y, z in VV], FF, '#d4ecec', 'roofo', 'clapboard', UV, flip_to=(-s, -.6, 0))
    W.add([cap((a[0]*1.0, a[1], ZF+.32), (-s*.18, AP*1.045+.14, ZF+.32), .085)], '#e8895c', 'trim', res=.5)
    # tuyết dày phủ nửa trên mái
    m, w_ = 9, 7; SV = []
    for i in range(m+1):
        t = .40+.60*i/m
        for j in range(w_+1): zz = ZF+.36+(ZK-ZF-.66)*j/w_; tt = max(t-.0, .40+.06*math.sin(j*2.3)+.03*math.sin(j*5)) if i == 0 else t; e = 0 if i == 0 else .10+.03*math.sin(i*1.7+j*2); e = e*(.35 if j in (0, w_) else 1); SV.append((a[0]*(1-tt)+s*e*.8, a[1]+(b[1]-a[1])*tt+e*.6, zz))
    W.mesh(SV, [(i*(w_+1)+j, i*(w_+1)+j+1, (i+1)*(w_+1)+j+1, (i+1)*(w_+1)+j) for i in range(m) for j in range(w_)], lambda P, nn: mix('#c8dcf2', '#ffffff', ss(nn[:, 1], .1, .7)), 'roofo', flip_to=(s, .6, 0), smooth_=True)
    W.block(s*2.52, (ZF+ZK)/2, .30, (ZK-ZF)/-2); drift(W, s*3.0, ZF-.6, .5, .3, .9)
W.add([cap((-1.62, 1.72, ZF+.2), (1.62, 1.72, ZF+.2), .05)], '#e8895c', 'trim', res=.4) if False else None; W.add([ell((0, AP+.24, (ZF+ZK)/2), .22, .13, 1.45)], SNOW, 'roofo', res=.6)
W.sign('Chòi Đỉnh Núi', (0, 2.62, ZF+.30), 1.45, .32, bg=BL, edge='#2c6080'); ZB = ZK+.04
W.window(0, 1.55, ZK, .95, .8); W.curtain(0, 1.55, ZB, .95, .8, '#f2a08c'); W.shelf(-1.1, -2.78, .8, 1.0, .3, 2, fill='books', col='#e2b480'); W.shelf(1.05, -2.78, .8, 1.0, .3, 2, fill='jars', col='#e2b480'); W.clock(0, 2.35, ZB, .16, CO); W.picture(-1.05, 1.42, ZB, .42, .34, 'hill')
W.add([cyl((.98, 1.42, ZB), (.98, 1.42, ZB+.04), .17)], '#c89464', res=.6); W.add([cyl((.98, 1.42, ZB+.03), (.98, 1.42, ZB+.055), .13)], CR, res=.6); W.add([cap((.98, 1.42, ZB+.06), (1.05, 1.50, ZB+.06), .010)], CO, res=.3); dots(W, [(.98+.1*math.cos(a), 1.42+.1*math.sin(a), ZB+.06) for a in np.linspace(-.5, 3.6, 7)], .012, NV)   # áp kế
vz(W, -1.3, 1.0, -2.76, '#7ab8c8', '#f2b84c', .9); W.teaset(1.05, 1.0, -2.76, '#5a9cb4', 1.0); lampL(W, -.75, 2.02, -1.6, YE, .34); lampL(W, .75, 2.02, -1.6, YE, .34); rug2(W, 0, -.92, 2.6, .5, '#4a94a8', '#fff2dc', CO, y=.06)
W.table(-.15, -1.42, 2.45, .66, .50, col='#f0cfa0', leg='#5a9cb0', id='banchoi')
W.box((.50, .565, -1.42), (.62, .05, .46), '#c4d0dc', 'stone', r=.02); W.mark('bepchoi', .50, .59, -1.42)   # phiến đá kê bếp
[W.sign(t, (x, .385, -1.05), .56, .16, bg=c, edge=e) for t, x, c, e in (('Chân núi', -.98, '#d8764c', '#a8543a'), ('Đỉnh núi', -.32, '#3c94b8', '#2c6c88'))]
W.add([ring((.02, .515, -1.26), .062, .020, n=14)], CO, res=.3); W.mark('batcho', .02, .515, -1.26)
# bảng hai nhiệt kế
BX, BZ_ = 1.56, -.98
W.add([cap((BX+q*.26, .05, BZ_+.02), (BX+q*.20, 1.22, BZ_-.02), .026) for q in (-1, 1)]+[cap((BX, .05, BZ_-.36), (BX, 1.1, BZ_-.05), .024)], LOG, 'trim', res=.4); W.box((BX, .80, BZ_), (.90, .84, .04), '#4a94b0', 'trim', r=.02); W.box((BX, .80, BZ_+.015), (.82, .76, .03), CR, 'trim', r=.015); W.block(BX, BZ_-.1, .45, .2)
for x, c in ((BX-.25, '#d8764c'), (BX+.25, '#3c94b8')):
    W.add([cap((x, .60, BZ_+.045), (x, 1.12, BZ_+.045), .040)], '#d4e4ec', res=.5); W.add([ball((x, .56, BZ_+.05), .062)], '#e8483c', res=.55)
    for k in range(6): W.box((x-.060*(1 if x < BX else -1)*-1, .70+.07*k, BZ_+.035), (.03 if k % 2 else .045, .008, .008), '#5c6d86', 'trim')
for y, t, c, e in ((1.06, '100', '#d8764c', '#a8543a'), (.88, '90', '#3c94b8', '#2c6c88')): W.sign(t, (BX, y, BZ_+.05), .25, .125, bg=c, edge=e)
W.sign('Chân núi', (BX-.21, .465, BZ_+.05), .36, .115, bg='#d8764c', edge='#a8543a'); W.sign('Đỉnh núi', (BX+.21, .465, BZ_+.05), .36, .115, bg='#3c94b8', edge='#2c6c88')
W.mark('cot1', BX-.25, .60, BZ_+.066); W.mark('cot2', BX+.25, .60, BZ_+.066)
# quanh chòi: ống gió, đá chồng, biển đỉnh, kính viễn vọng, lan can, người tuyết, nhà ga cáp treo
W.sign('Đỉnh cao ba nghìn mét', (-4.25, .98, -1.05), 1.75, .32, post=True, bg='#c4744c', edge='#8e4c38')
W.cyl((-5.6, 0, -1.7), .035, 2.5, CR, prof='trim', res=.42); W.block(-5.6, -1.7, .08)
[W.add([cyl((-5.6+.22*k, 2.42-.03*k, -1.7), (-5.6+.22*(k+1), 2.39-.03*k, -1.7), .17-.02*k, .15-.02*k, n=14)], (CO, CR)[k % 2], 'trim', res=.6) for k in range(5)]
dachong(-3.45, -.62, 1.0); dachong(3.6, -.70, 1.15, 5); dachong(5.5, -2.6, 1.5, 5)
W.add([cap((4.45, .85, -1.5), (4.45+math.cos(a)*.32, 0, -1.5+math.sin(a)*.32), .024) for a in (.5, 2.6, 4.7)], '#5c6d86', 'trim', res=.35); W.add([cap((4.2, .80, -1.5), (4.8, 1.12, -1.56), .07, .10)], CO, res=.5); W.add([cap((4.78, 1.11, -1.555), (4.84, 1.14, -1.56), .11)], CR, res=.45); W.block(4.45, -1.5, .3)
W.fence(-6.6, -3.75, -3.2, -3.75, 'rail'); W.fence(3.2, -3.75, 6.6, -3.75, 'rail')
W.add([ball((-4.9, .20, -2.55), .27), ball((-4.9, .60, -2.55), .20), ball((-4.9, .90, -2.55), .145)], SNOW, res=.6); W.add([cap((-4.9, .90, -2.42), (-4.9, .885, -2.27), .028, .006)], '#f08a3c', res=.4); dots(W, [(-4.96, .95, -2.42), (-4.84, .95, -2.42), (-4.9, .68, -2.35), (-4.9, .56, -2.345)], .02, '#3a3440'); W.add([ring((-4.9, .77, -2.55), .13, .04, n=16), cap((-4.80, .74, -2.42), (-4.76, .56, -2.38), .035)], CO, res=.42); W.add([ell((-4.9, 1.03, -2.55), .13, .07, .13)], '#4a90b0', res=.45); W.block(-4.9, -2.55, .28)
W.bench(6.0, -1.35, 1.1, '#4a90b0'); snowtop(W, 6.0, .46, -1.35, .9, .3, .04) if False else None; pt(W, 3.05, -.40, .17, .26, '#3f86a4', fl='#ffd85a') if False else None
W.bunting((0, 3.55, ZF+.34), (-5.6, 2.2, -1.7), 14, .5); W.bunting((0, 3.55, ZF+.34), (5.6, 2.3, -2.2), 14, .5); W.cyl((5.6, 0, -2.2), .035, 2.35, CR, prof='trim', res=.42); W.block(5.6, -2.2, .08)
for x, z, s in ((-6.3, -3.0, 1.05), (6.9, -3.2, 1.1), (-7.3, -4.6, 1.3)): snowpine(W, x, z, s)
for x, z, w in ((-3.7, -2.3, .7), (3.9, -2.6, .6), (-5.9, -.7, .6), (5.0, -.55, .55), (-2.6, 1.55, .7), (2.8, 1.6, .8), (.1, 1.75, .6)): drift(W, x, z, w, .13, .3)
# biển mây và các chóp núi nhô lên
def may(x, y, z, s): W.add([ell((x+a*s, y+b*s, z), c*s, d*s, e*s) for a, b, c, d, e in ((0, 0, 1.7, .55, 1.0), (1.5, -.08, 1.2, .42, .8), (-1.5, -.05, 1.3, .45, .9), (.2, .36, 1.0, .42, .7))], lambda P, n: mix('#c4d8f2', '#ffffff', ss(n[:, 1]*.8+n[:, 2]*.2, -.3, .7)), 'distant', res=.24, bake=False)
for x, y, z, s in ((-6.5, -2.5, -12, 1.5), (0, -2.9, -13, 1.7), (6.3, -2.5, -12, 1.5), (-3.4, -3.0, -17, 2.2), (4.2, -3.1, -18, 2.4), (-10, -2.8, -19, 2.4), (11, -2.8, -20, 2.5), (-7.5, -3.0, -23, 2.8), (6.5, -3.1, -24, 2.9), (0, -3.6, -25, 3.6), (-9, -3.6, -28, 3.8), (10, -3.6, -29, 4.0)): may(x, y, z, s)
def chop(x, z, h, w):   # chóp núi tuyết
    n = 9; VV = [(x, h, z)]+[(x+math.cos(2*math.pi*k/n)*w*q*(1+.16*math.sin(k*2.7)), y, z+math.sin(2*math.pi*k/n)*w*q*.6) for q, y in ((.32, h*.50-.6*0), (1.0, -7)) for k in range(n)]
    for k in range(n): a = VV[1+k]; VV[1+k] = (a[0], a[1]+.12*h*math.sin(k*4.1), a[2])
    W.mesh(VV, [(0, 1+k, 1+(k+1) % n) for k in range(n)]+[(1+k, 1+n+k, 1+n+(k+1) % n, 1+(k+1) % n) for k in range(n)], lambda P, nn: mix(mix('#7c9cc8', '#a8c4e4', ss(nn[:, 0]*.6+nn[:, 2]*.6, -.4, .8)), '#fbfdff', ss(P[:, 1]+nz3(P, .5)*1.2, h*.34, h*.55)), 'distant', flip_to=(0, .5, 1), bake=False)
chop(-8.5, -34, 7.5, 11); chop(7.5, -36, 9.0, 12); chop(-1.5, -40, 5.5, 10)
# cáp treo: ga dưới sau trại, hai trụ, ga trên sau chòi
W.zone('all', 0); y1 = cot(-6.9, -5.6, 5.2, -2.0); y2 = cot(8.6, -6.6, 5.4, -2.4)
P1 = cap_((-19.5, 2.6, -8.2), (-7.35, y1, -5.6), .7, 7); cap_((-7.35, y1, -5.6), (9.0, y2, -6.6), 1.0, 12); cap_((9.0, y2, -6.6), (20.5, 3.0, -8.6), .7, 7)
cabin(-15.2, 3.05-.05, -7.2, CO, .95); cabin(-9.4, 3.30-.1, -6.0, YE, 1.0); cabin(4.0, 2.6, -6.35, '#4a9cb4', 1.0) if False else None; cabin(10.9, 2.95, -6.9, CO, .95); cabin(16.5, 2.6, -7.9, YE, .95)
# ── c · bếp đá khổng lồ trong lòng núi: giá ba chân bằng thân cây, vách đá, thác nước
W.zone('c')
W.add([cyl((0, 0, -1.5), (0, .045, -1.5), 3.05, 3.0, n=44)], '#f2ecdf', 'stone', 'paving', res=.8); W.clear(-3.2, 3.2, -4.4, -.05)
TX = (0, 4.05, -2.2)
for x, z in ((-2.55, -2.35), (2.55, -2.35), (0, -4.0)): W.add([cap((x, 0, z), (TX[0]-x*.06, TX[1]+.15, TX[2]-(z+2.2)*.05), .11, .08)], LOG, 'wood', res=.55); W.block(x, z, .16)
W.add([ring((0, 3.88-.07*k, -2.2), .13, .035, n=10) for k in range(3)], '#ffd98c', 'trim', res=.45); W.add([cap((0, 3.8, -2.2), (0, 3.18, -2.2), .022)], '#5c6d86', 'trim', res=.4)
DONG = lambda P, n: mix(mix('#c4683c', '#f09a64', ss(n[:, 1]*.6+n[:, 2]*.5, -.4, .7)), '#ffe0b4', ss(n[:, 1]*.6+n[:, 2]*.4-n[:, 0]*.5, .62, .98)*.8)
W.add([lathe(curve([(1.05, 0), (1.06, .06), (.80, .24), (.40, .36), (.10, .40), (0, .40)], 1), (0, 2.70, -2.2), n=28)], DONG, 'prop', res=.6); W.add([ball((0, 3.18, -2.2), .13)], CO, res=.55); W.add([ring((0, 2.71, -2.2), 1.05, .045, n=28)], '#4a94b0', res=.35)   # nắp khổng lồ treo trên giá
# lò đá: hở phía trước để thấy lửa
for k in range(11):
    a = math.radians(-28+k*23.6); a = -a; x, z = math.cos(a)*1.02, -1.5+math.sin(a)*.98; z = -1.5-abs(math.sin(a))*.92 if math.sin(a) < 0 else -1.5+math.sin(a)*.98; da(x, z, .28+.03*(k % 3), 1.12, 0, DA(('#8398b2', '#9cacc0')[k % 2]), hs=False)
for s in (-1, 1): da(s*.98, -.92, .22, 1.45, 0, DA('#8398b2'), hs=False)
W.box((0, .10, -1.5), (1.7, .10, 1.5), '#6c5c70', 'stone', r=.04); W.block(0, -1.5, 1.22); W.mark('noito', 0, .58, -1.5); W.mark('luato', 0, .13, -1.25); W.clear(-1.4, 1.4, -2.9, -.3)
for x, z, a in ((-.45, -.92, 12), (.05, -.86, -8), (.5, -.95, -20)): W.add([cap((-.26, 0, 0), (.26, 0, 0), .065)], LOG, 'wood', at=(x, .13, z+.05), yaw=a, res=.5)
# tháp nhiệt kế khổng lồ
NX, NZ = 2.02, -1.55; W.box((NX, .09, NZ), (.62, .18, .5), '#c4d0dc', 'stone', r=.04); W.box((NX, 1.14, NZ-.05), (.52, 1.98, .08), '#4a94b0', 'trim', r=.05); W.box((NX, 1.14, NZ-.02), (.44, 1.90, .06), CR, 'trim', r=.04); W.block(NX, NZ, .32)
W.add([cap((NX-.09, .55, NZ+.05), (NX-.09, 1.95, NZ+.05), .075)], '#d4e4ec', res=.7); W.add([ball((NX-.09, .42, NZ+.07), .125)], '#e8483c', res=.7); W.mark('cotto', NX-.09, .50, NZ+.09)
for k in range(8): W.box((NX+.04, .72+.15*k, NZ+.02), (.05 if k % 2 else .08, .015, .015), '#5c6d86', 'trim')
for y, t, c, e in ((1.77, '100', '#d8764c', '#a8543a'), (1.47, '90', '#3c94b8', '#2c6c88')): W.sign(t, (NX+.125, y, NZ+.03), .25, .17, bg=c, edge=e)
# thìa gỗ và muôi đồng khổng lồ cắm hai bên
W.add([cap((-3.45, 0, -2.0), (-3.3, 2.1, -2.1), .075, .06), ell((-3.27, 2.52, -2.1), .30, .46, .09)], LOG, 'wood', res=.7); W.add([ell((-3.27, 2.54, -2.04), .21, .35, .06)], '#c89464', 'wood', res=.6); W.block(-3.45, -2.0, .12)
W.add([cap((3.5, 0, -2.1), (3.35, 2.25, -2.2), .055, .05), ell((3.33, 2.62, -2.1), .40, .38, .22)], DONG, res=.7); W.add([ell((3.33, 2.64, -1.96), .30, .28, .10)], '#a8542c', res=.6); W.add([cap((3.48, .1, -2.1), (3.44, .62, -2.12), .068)], '#4a94b0', res=.5); W.block(3.5, -2.1, .12)
W.sign('Bếp Đá Khổng Lồ', (-4.55, 1.0, -1.35), 1.5, .32, post=True, bg=TE, edge='#2f6664')
# vách đá hai bên, thông trên vách, thác nước đổ xuống hồ nhỏ
def vach(x, z, s, h, tr=True):
    W.clay([([ell((0, h*.42, 0), 1.15*s, h*.62, .85*s), box((-.35*s, h*.30, .28*s), .62*s, h*.38, .5*s, .2*s), box((.42*s, h*.42, .10*s), .58*s, h*.46, .55*s, .2*s), ell((0, .15*h, .5*s), 1.2*s, .3*h, .6*s)], lambda P, n: mix(mix('#8499b4', '#d8dcdc', ss(n[:, 1]*.6+n[:, 2]*.35+nz3(P*np.array([1, 3, 1]), 1.6)*.35, -.5, .75)), '#8cc47c', ss(n[:, 1]+nz3(P, 2)*.2, .72, .92)))], (x, W.h(W.x0+x, z)-.1, z), voxel=.12, tris=460, prof='stone')
    tr and W.tree(x-.2, z, .75, 'pine', y=W.h(W.x0+x, z)+h*.93)
vach(-5.6, -4.1, 1.35, 2.4); vach(-3.5, -5.6, 1.4, 3.0); vach(5.9, -5.0, 1.5, 3.2); vach(3.6, -6.2, 1.2, 2.6, False)
W.water(4.05, 7.3, -3.1, -2.2, -.06, .5)
V_, F_ = [], []
for j in range(9):
    t = j/8; y = 2.75*(1-t)**1.0-.05; z = -4.35+1.45*t**.6+.0
    for i in range(6): u = i/5-.5; V_.append((5.45+u*(.62+.3*t)+.03*math.sin(j*2+i), y, z+.10*math.cos(u*3)+.03*math.sin(i*2.6)))
F_ = [(j*6+i, j*6+i+1, (j+1)*6+i+1, (j+1)*6+i) for j in range(8) for i in range(5)]; W.mesh(V_, F_, lambda P, n: mix('#7cc8e8', '#ffffff', ss(np.sin(P[:, 0]*24+P[:, 1]*2.2)+.5*nz3(P, 3), -.3, .9)), 'trim', flip_to=(0, .3, 1), smooth_=True); W.add([ell((5.45+q*.22, -.02+.03*(k % 2), -2.85+.1*(k % 2)), .17, .09, .13) for k, q in enumerate((-2, -1, 0, 1, 2))], '#ffffff', 'prop', res=.45)
for x, z, q in ((4.0, -1.75, .26), (7.4, -2.0, .32), (4.9, -1.75, .2), (-6.6, -1.3, .28), (-2.9, -3.5, .4), (6.2, -1.72, .22)): da(x, z, q)
for x, z, s in ((-7.2, -3.0, 1.1), (-1.6, -6.0, 1.3), (1.6, -5.4, 1.2), (7.9, -4.0, 1.2)): W.tree(x, z, s, 'pine')
W.bench(-6.0, -1.35, 1.1, '#4a90b0'); pt(W, -3.35, -1.05, .19, .3, '#3f86a4', fl='#f29eb6'); pt(W, 3.85, -1.0, .19, .3, '#e08a5c', fl='#ffd85a'); shr(W, 4.6, -.95, .34, fl='#f29eb6'); shr(W, -7.5, -1.2, .36, fl='#ffd85a')
W.zone('all', 0); W.orchard(kinds=('pine',), n=5, avoid=((-9, 9),)) if False else None; _t = W.tree; W.tree = lambda x, z, *a, **k: None if abs(x) < 12 and z > -31 else _t(x, z, *a, **k); forest_dry(W, .38, ('pine', 'pine', 'round')); W.tree = _t; W.mountains('alps', amp=1.05)
W.nograss = [(-7.4, 7.4)]   # tuyết trên đỉnh: không mọc cỏ
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
