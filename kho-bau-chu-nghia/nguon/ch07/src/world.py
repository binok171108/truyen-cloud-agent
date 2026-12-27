# Chương 7 · Uống nước nhớ nguồn.  a: giếng đá cuội trắng trên Đảo Khởi Đầu, chòi canh, biển (x -12) · b: nhà Cốm: gian bếp ăn cơm và sân trước có xe đạp của Ba (x 0) · c: bến thuyền thúng, hải đăng nhỏ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch07', zones=dict(a=-12, b=0, c=12), theme='tropic', seed=77, path='sand', theme_over=dict(leaf=['#23806a', '#46a866', '#7ccc60', '#bce67c'], flowers=dict(pink=1.4, butter=1.2, blue=.5), edge='#ecd8a0'))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR, TB = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#a8785c', '#c89468'
def da(P, n, a='#c4ccd4', b='#fbf8ee', f=7): return mix(a, b, ss(n[:,1]*.7+n[:,2]*.35+nz3(P, f)*.4, -.55, .7))
def cuoi(cx, cz, x0, x1, z0, z1, n, seed, cut=.95):      # đá cuội trắng rải quanh
    r = np.random.default_rng(seed); L = []
    while len(L) < n:
        x, z = r.uniform(x0, x1), r.uniform(z0, z1)
        if math.hypot(x-cx, z-cz) < cut: continue
        q = r.uniform(.035, .075); L.append(ell((x, q*.25, z), q*1.2, q*.6, q, (0, r.uniform(0, 180), 0)))
    for k in range(2): W.add(L[k::2], ('#fbf8ee', '#dfe4e2')[k], 'stone', res=.15)
def catbien(cx, cz, rx, rz, seed):      # bãi cát mép lượn
    n = 44; V = [(cx, .007, cz)]; rr = lambda a: 1+.07*math.sin(3*a+seed)+.05*math.sin(5*a+2.1*seed)
    for q in (.5, .86, 1.0): V += [(cx+rx*q*rr(a)*math.cos(a), .007 if q < 1 else -.01, cz+rz*q*rr(a)*math.sin(a)) for a in np.linspace(0, 2*math.pi, n, endpoint=False)]
    F_ = [(0, 1+(i+1)%n, 1+i) for i in range(n)]+[(1+k*n+i, 1+k*n+(i+1)%n, 1+(k+1)*n+(i+1)%n, 1+(k+1)*n+i) for k in range(2) for i in range(n)]
    W.mesh(V, F_, lambda P, n_: mix(mix('#f6dfa6', '#fff0c8', ss(nz3(P*np.array([1,0,1]), 1.1, seed), -.4, .5)), '#ecd094', ss(np.sin(P[:,2]*4+P[:,0]*.6+nz3(P, 1.3)*2), .5, 1)*.5), 'stone', flip_to=(0,1,0))
    for x0, x1, z0, z1 in ((-.62,.62,-.75,.75), (-.88,.88,-.42,.42), (-.36,.36,-.92,.92)): W.clear(cx+x0*rx, cx+x1*rx, cz+z0*rz, cz+z1*rz)
def nhala(x0, x1, zf, zb, wh, rh, oh=.2, col='#ffffff'): W._rp = 'roofo'; W._roof(x0, x1, zf, zb, wh, rh, 'x', oh, 'thatch', col, ridge='#d8b070', trimcol='#c89468'); W._rp = 'roof'
# ═════ a · giếng đá trên đảo
W.zone('a'); W.water(-7.6, 6.6, -47, -6.9, y=-.16, shore=2.4); catbien(-.1, -2.75, 6.0, 2.55, 2)
X, Z, H = 0.0, -1.60, .52
W.paving(X-1.75, X+2.15, Z-.95, Z+1.0, 'cobble', '#fff6e4')
W.add(lathe([(0,0), (.665,0), (.665,.45), (.50,.45), (.47,.44), (.47,.30), (0,.30)], (X,0,Z)), lambda P, n: mix('#a8b4c0', '#d4d6d2', ss(nz3(P, 6), -.4, .6)), 'stone', res=.7)
W.add(lathe(curve([(.465,.40), (.465,.49), (.49,.52), (.70,.52), (.74,.495), (.735,.445), (.66,.44)], 1)+[(.62,.40)], (X,0,Z)) if 0 else [ring((X,.482,Z), .604, .040, axis='y')], '#f0ece0', 'stone', res=.5) if 0 else None
r_ = np.random.default_rng(5); ST = [[], [], []]
for k in range(4):
    N = 22; off = .5*(k % 2)
    for i in range(N):
        a = 2*math.pi*(i+off)/N
        if math.sin(a) < -.12: continue
        ST[r_.integers(0, 3)].append(ell((X+.672*math.cos(a), .058+.108*k, Z+.672*math.sin(a)), .098, .056, .050, (0, 90-math.degrees(a), r_.uniform(-6, 6))))
for L, c in zip(ST, ('#fffcf2', '#e2e8ea', '#f2e6d2')): W.add(L, c, 'stone', res=.24)
def band(r0, r1, y0, y1, n=40):      # vành đá phẳng của bờ giếng
    A = [2*math.pi*i/n for i in range(n)]; V = [(X+r*math.cos(a), y, Z+r*math.sin(a)) for r, y in ((r0,y0), (r0,y1), (r1,y1), (r1+.02,(y0+y1)/2), (r1,y0)) for a in A]; F_ = [(j*n+i, j*n+(i+1)%n, (j+1)*n+(i+1)%n, (j+1)*n+i) for j in range(4) for i in range(n)]
    return V, F_
V, F_ = band(.455, .735, .45, H); W.mesh([(v[0], v[1], v[2]) for v in V], F_, lambda P, n: mix('#d8dcdc', '#fffaec', ss(nz3(P, 4)+n[:,1]*.4, -.4, .7)), 'stone')
W.add([cyl((X,.46,Z), (X,.475,Z), .468, n=34)], lambda P, n: mix('#3fa4d0', '#a4e4f4', ss(np.sin(np.hypot(P[:,0]-X-.05, P[:,2]-Z-.05)*34)+nz3(P, 5), .2, 1.5)), res=.8)
W.add([cap((X-.17+.17*k,.532,Z-.50), (X-.17+.17*k,.532,Z+.47), .013) for k in (0, 1, 2)]+[cap((X-.49,.540,Z-.12), (X+.49,.540,Z-.12), .013)], '#c8b460', 'wood', res=.3)      # lưới tre che miệng giếng cho an toàn
W.block(X, Z, .74); W.clear(X-1.0, X+1.0, Z-1.0, Z+1.0); W.mark('gieng', X, 0, Z)
for n_, x, z in (('okhan', -.36, .475), ('oly', -.02, .59), ('ohoa', .24, .54)): W.mark(n_, X+x, H, Z+z)
W.add([cyl((X+s*.60,.50,Z-.16), (X+s*.60,1.74,Z-.16), .045, .038) for s in (-1,1)]+[cap((X-.74,1.60,Z-.16), (X+.74,1.60,Z-.16), .036)], lambda P, n: mix('#a87850', '#d8ac78', ss(np.sin(P[:,1]*30+P[:,0]*9), -.3, .9)), 'wood', res=.5)
nhala(X-.80, X+.80, Z+.34, Z-.66, 1.66, 2.10, .16)
W.add([ring((X,1.47,Z-.16), .085, .020, axis='z')], '#5a88a8', res=.24); W.add([cap((X+.08,1.47,Z-.16), (X+.08,1.12,Z-.16), .009), cap((X-.08,1.47,Z-.16), (X-.52,1.05,Z-.16), .009)], '#e8c88c', res=.3); W.add(cyl((X+.08,.86,Z-.16), (X+.08,1.04,Z-.16), .085, .110, n=18), lambda P, n: mix('#4a90b4', '#76b8cc', (np.sin(np.arctan2(P[:,2]-Z+.16, P[:,0]-X-.08)*12) > .2)*.6), 'wood', res=.5); W.add([cyl((X+.08,.885,Z-.16), (X+.08,.905,Z-.16), .096, .098, n=14), cyl((X+.08,1.005,Z-.16), (X+.08,1.025,Z-.16), .114, .116, n=14)], YE, res=.3); W.add(tube([(X-.02,1.03,Z-.16), (X+.03,1.12,Z-.16), (X+.13,1.12,Z-.16), (X+.18,1.03,Z-.16)], .007), '#8a94a8', res=.15)
climb(W, line((X-.60,.62,Z-.11), (X-.60,1.55,Z-.11), 5), .085, '#f07aa8', n=2)
W.clay([([ell((0,.10,0), .20,.14,.17), ell((-.10,.06,.05), .12,.09,.10)], da), (ell((0,.225,0), .13,.030,.11), '#fffdf4')], (X+1.28, 0, Z+.92), voxel=.016, tris=700); W.block(X+1.28, Z+.92, .20, .17); W.mark('hondahat', X+1.28, .252, Z+.92)
cuoi(X, Z, X-2.3, X+2.9, Z-1.3, Z+1.35, 34, 4)
# xô nước xà phòng, bàn chải và thùng đồ nghề của Bin
bx, bz = X-1.72, Z-.18
W.add(cyl((bx,.0,bz), (bx,.25,bz), .125, .160, n=20), lambda P, n: mix('#e8604c', '#f58a70', ss(P[:,1], 0, .25)), res=.5); W.add([ell((bx+dx,.265,bz+dz), q, q*.8, q) for dx, dz, q in ((-.06,.04,.065), (.05,.05,.07), (0,-.05,.07), (.08,-.02,.05), (-.09,-.02,.045))], '#f4fbff', res=.22); W.block(bx, bz, .17)
W.add([box((bx-.42,.13,bz-.12), .20,.13,.14,.02)], BL, res=.4); W.add([box((bx-.42,.27,bz-.12), .21,.02,.15,.01), box((bx-.42,.13,bz+.025), .05,.03,.01,.005)], YE, res=.3); W.block(bx-.42, bz-.12, .22, .16)
W.add([cap((bx-.30,.02,bz-.40), (bx-.46,1.05,bz-.46), .018)], TB, res=.3); W.add([box((bx-.29,.05,bz-.39), .10,.045,.04,.01)], '#5aa8c0', res=.3)
W.crate(-2.32, -1.12, .30, col='#7cbcc0'); W.mark('chobinh', -2.32, .285, -1.12)
# chòi canh trên bốn chân cao, thang gỗ do người lớn dùng
TX, TZ, TY = 3.55, -4.0, 1.30
W.add([cap((TX+sx*.86,0,TZ+sz*.72), (TX+sx*.70,TY,TZ+sz*.58), .065, .055) for sx in (-1,1) for sz in (-1,1)]+[cap((TX-.82,.30,TZ+.68), (TX+.74,1.10,TZ+.62), .030), cap((TX+.82,.30,TZ+.68), (TX-.74,1.10,TZ+.62), .030)], lambda P, n: mix('#a07450', '#d4a878', ss(nz3(P, 5), -.4, .6)), 'wood', res=.45)
W.box((TX,TY+.04,TZ), (1.75,.09,1.45), '#e0bc8c', 'wood', 'deck'); W.box((TX,TY+.68,TZ-.10), (1.30,1.20,.95), '#fff2d0', 'architecture', 'clapboard'); W.window(TX, TY+.74, TZ+.38, .62, .56, shutters='#3c8ca8')
W.fence(TX-.80, TZ+.68, TX+.80, TZ+.68, 'rail', '#fffaf0') if 0 else W.add([cap((TX+x,TY+.08,TZ+.68), (TX+x,TY+.42,TZ+.68), .022) for x in np.linspace(-.80,.80,6)]+[cap((TX-.84,TY+.42,TZ+.68), (TX+.84,TY+.42,TZ+.68), .026)], CR, 'trim', res=.35)
nhala(TX-.92, TX+.92, TZ+.55, TZ-.75, TY+1.28, TY+2.05, .20)
W.add([cap((TX-1.35+s*.17,0,TZ+.50), (TX-.98+s*.17,TY+.10,TZ+.30), .026) for s in (-1,1)]+[cap((TX-1.35+.37*t-.17,TY*t,TZ+.5-.2*t), (TX-1.35+.37*t+.17,TY*t,TZ+.5-.2*t), .019) for t in np.linspace(.14,.92,6)], '#c89468', 'wood', res=.35)
W.add([cap((TX+.72,TY+1.9,TZ), (TX+.72,TY+2.65,TZ), .020)], CR, 'trim', res=.3); W.add(extr([(0,0), (.46,.13), (0,.27)], .014, (TX+.74,TY+2.34,TZ)), CO, res=.4); lifering(W, TX-.42, TY-.35, TZ+.70, .19); W.block(TX, TZ, .95, .8); W.block(TX-1.3, TZ+.45, .3, .2); W.lantern(TX-.72, TY+1.16, TZ+.62, .09)
# nhà chài mái lá bên trái
W.house(-3.7, -4.5, w=2.9, d=2.2, wh=1.75, rh=2.95, axis='x', wall=('plaster', '#ffe6cc'), roof=('thatch', '#ffffff'), ridge='#d8b070', corner=CR); W.door(-3.05, -4.5, .76, 1.45, '#3c80a6'); W.window(-4.25, 1.0, -4.5, .74, .66, shutters='#458a88', flowers=True); W.awning(-3.05, 1.62, -4.45, 1.1, .5, '#3f9ab0', '#fffaf0', .22, 6)
basketboat(W, -2.35, -3.55, .52, .55, 66, 14); W.block(-2.35, -3.55, .5, .3); brl(W, -4.85, -3.7, .22, .46, '#4a88a6'); W.crate(-1.85, -3.05, .32); None
W.add([cap((-5.6+.62*k,0,-2.7), (-5.6+.62*k,.95,-2.7), .032) for k in range(3)], TB, 'wood', res=.35)
palm(W, -1.55, -4.6, 1.05); palm(W, 2.0, -5.0, 1.12); palm(W, 5.6, -3.3, 1.15); palm(W, -6.0, -3.4, 1.15)
fishboat(W, -.55, -9.6, -.16, 2.4, '#e8604c', '#fff0d0', 12); sailship(W, 1.7, -17, -.16, 1.5, '#8a5a44', '#fff6e2', -10)
for x, z, r in ((-4.6,-13,.95), (-3.7,-13.4,.6), (4.3,-14.5,1.1), (.95,-7.4,.26), (1.35,-7.6,.18)): W.rock(x, z, r, '#c8d4cc')
W.lamp(2.45, -2.75, 1.65, '#4f7a8c'); pt(W, -2.35, -1.15, .19, .28, '#4a88a6', fl='#ffd85a'); pt(W, 2.75, -1.75, .20, .30, '#3f8fa8', fl='#f58ab8'); shr(W, -3.6, -1.75, .46, fl='#f58ab8'); shr(W, 4.2, -1.55, .46, fl='#fff0b0'); None
W.add([extr(star(.10,.045), .03, (3.1,.03,-1.05), (-80,0,20))], '#f28a64', res=.5); W.add([ell((-3.0,.03,-.75), .08,.045,.06), ell((3.55,.03,-.85), .07,.04,.055)], '#ffd8cc', res=.4)
W.bunting((-1.45,2.35,-4.3), (2.0,2.45,-4.6), 11, .34)
# ═════ b · nhà Cốm: gian bếp mở và sân trước
W.zone('b'); RX, RZ, RW, RD = -1.05, -.55, 4.0, 2.55; ZB = RZ-RD+.04
W.room(RX, RZ, w=RW, d=RD, h=2.2, wall=('plaster', '#fff0c8'), floor=('deck', '#ffffff'), roof=('tiles', '#f0a274'), rtype='gable', rh=3.45, side=.42, beam=CR, wain='#8cc4bc', back_window=[(.55, 1.42, 1.05, .85)], ridge='#d0785c')
W.curtain(RX+.55, 1.52, ZB+.06, 1.35, .95, '#f7b0a4')
# bếp: tủ thấp, nồi canh, chảo, bồn rửa
kx = RX-1.18; W.box((kx,.36,ZB+.27), (1.45,.62,.46), '#4a90a4', 'wood'); W.box((kx,.70,ZB+.28), (1.55,.06,.52), '#fff4e0', 'stone'); [W.box((kx-.48+.48*k,.36,ZB+.51), (.42,.50,.02), '#66aebc', 'wood') for k in range(3)]; W.add([ell((kx-.48+.48*k+.14,.44,ZB+.53), .018,.018,.012) for k in range(3)], YE, res=.3); W.block(kx, ZB+.27, .78, .28)
W.box((kx-.28,.755,ZB+.28), (.52,.05,.36), '#6a7488'); W.add(cyl((kx-.28,.78,ZB+.28), (kx-.28,.98,ZB+.28), .15, .155, n=20), '#e8604c', res=.6); W.add([ell((kx-.28,.985,ZB+.28), .155,.035,.155), ell((kx-.28,1.03,ZB+.28), .026,.022,.026), cap((kx-.47,.92,ZB+.28), (kx-.42,.92,ZB+.28), .02), cap((kx-.14,.92,ZB+.28), (kx-.09,.92,ZB+.28), .02)], '#fff0d8', res=.4); W.mark('noi', kx-.28, 1.02, ZB+.30)
jug(W, kx+.35, .73, ZB+.24, 1.1, '#f2b84c'); W.add([ell((kx+.60,.76,ZB+.34), .06,.05,.05), ell((kx+.52,.76,ZB+.38), .05,.045,.045)], '#f0603c', res=.4)
W.wallshelf(kx+.05, 1.36, ZB, 1.35, 'jars'); W.add([cap((kx-.5+.2*k,1.22,ZB+.06), (kx-.5+.2*k,1.02,ZB+.06), .010) for k in range(3)], '#8a94a8', res=.3) ; W.add([ell((kx-.5+.2*k,1.0,ZB+.06), .035,.045,.012) for k in range(3)], '#c8d0dc', res=.3)
W.shelf(RX+1.62, ZB+.20, .62, 1.55, .30, 4, fill='pots', col='#e0b884'); W.clock(RX+1.30, 1.95, ZB) if 0 else clockL(W, RX-.28, 1.78, ZB+.02, .15, '#3f8fa8')
W.picture(RX+1.62, 1.86, ZB, .42, .32, 'boat')
# bàn ăn, bục gỗ cho bé đứng phía sau
TX_, TZ_ = RX+.18, -1.58; W.rug(TX_, TZ_+.05, 2.3, 1.35, '#5aa8b8', '#fff2dc', '#f0a24c', y=.056)
W.table(TX_, TZ_, 1.36, .66, .47, id='banan', col='#e8bc88', y=.05); W.box((TX_,.10,TZ_-.58), (.70,.16,.42), '#d8606c' if 0 else '#4a88a6', 'wood'); W.deck(TX_-.36, TX_+.36, TZ_-.80, TZ_-.36, .18)
ty = .52; plate = lambda x, z, r, c: W.add(lathe([(0,0), (r*.6,.004), (r,.022), (r*.97,.030), (r*.6,.014), (0,.012)], (x,ty,z)), c, res=.5)
plate(TX_-.02, TZ_+.10, .155, CR); W.add([ell((TX_-.02,ty+.045,TZ_+.10), .105,.028,.042), ell((TX_-.135,ty+.045,TZ_+.10), .032,.030,.012,(0,0,0))], lambda P, n: mix('#e89a50', '#f8cc80', ss(np.sin(P[:,0]*70), -.2, .8)), res=.45); W.add([ell((TX_+.05,ty+.075,TZ_+.13), .018,.008,.014), ell((TX_-.02,ty+.078,TZ_+.10), .018,.008,.014)], '#6cbc50', res=.3)      # đĩa cá kho
W.add(lathe([(0,0), (.07,.0), (.125,.075), (.118,.075), (.10,.050), (0,.050)], (TX_+.36,ty,TZ_+.05)), '#5aa8c0', res=.5); W.add([ell((TX_+.36,ty+.056,TZ_+.05), .105,.010,.105)], '#f4d07c', res=.4); W.add([ell((TX_+.36+dx,ty+.066,TZ_+.05+dz), .026,.010,.020) for dx, dz in ((-.04,.03),(.04,.02),(0,-.04),(.05,-.05),(-.05,-.03))], '#7ccc58', res=.3)      # tô canh rau
plate(TX_-.36, TZ_+.02, .115, '#fff0d8'); W.add([ell((TX_-.36+dx,ty+.045,TZ_+.02+dz), .05,.030,.03,(0,40*k,0)) for k, (dx, dz) in enumerate(((-.03,.02),(.03,.02),(0,-.03),(.02,.0)))], '#58b04c', res=.35)
W.mark('chobat', TX_, ty+.040, TZ_-.19); W.add([cap((TX_+.17+s*.012,ty+.008,TZ_-.28), (TX_+.17+s*.012,ty+.008,TZ_-.10), .0055) for s in (-1,1)], '#c8604c', res=.3)
for sx, c in ((-1, '#f29eb6'), (1, '#f2b84c')): W.add(cyl((TX_+sx*.56,ty,TZ_-.18), (TX_+sx*.56,ty+.10,TZ_-.18), .036, .042), c, res=.4)
W.hanglamp(TX_, 1.95, TZ_, '#e8804c', .3) if 0 else lampL(W, TX_, 2.02, TZ_-.1, '#e8a04c', .32)
# sân trước: xe đạp của Ba có ghế sau, cổng rào hoa, cây khế
bx, bz = 2.75, -1.08; bike(W, bx, .0, bz, 1.18, '#3c8cac'); W.block(bx, bz, .74, .15); W.clear(bx-.9, bx+.9, bz-.4, bz+.3)
W.add([box((bx-.50,.80,bz), .13,.022,.10,.02), box((bx-.63,.93,bz), .022,.14,.10,.02), box((bx-.50,.70,bz), .10,.012,.05,.005)], '#f29eb6', res=.5); W.add([cap((bx-.42,.32,bz+.05), (bx-.50,.70,bz+.04), .012), cap((bx-.42,.32,bz-.05), (bx-.50,.70,bz-.04), .012), cap((bx-.38,.88,bz-.10), (bx-.38,.88,bz+.10), .014)], '#6a7488', res=.3)
wbasket(W, bx+.42, bz+.01, .12, .16, '#d8a868', y=.70); W.add([box((bx+.42,.90,bz), .085,.09,.055,.02), box((bx+.42,.87,bz+.062), .055,.04,.012,.008)], '#e8604c', res=.4)      # cặp sách trong giỏ trước
W.paving(1.15, 4.3, -1.95, -.25, 'paving', '#fff0dc')
W.fence(1.35, -2.75, 2.35, -2.75, 'picket', '#fffaf0'); W.fence(3.35, -2.75, 5.3, -2.75, 'picket', '#fffaf0')
for s in (-1, 1): W.box((2.85+s*.48,.75,-2.75), (.10,1.5,.10), CR, 'trim'); W.block(2.85+s*.48, -2.75, .1)
W.add(tube([(2.85+.48*math.cos(a),1.5+.34*math.sin(a),-2.75) for a in np.linspace(0,math.pi,8)], .032), CR, 'trim', res=.4); climb(W, [(2.85+.50*math.cos(a),1.53+.36*math.sin(a),-2.71) for a in np.linspace(0,math.pi,9)]+line((2.36,1.4,-2.70), (2.36,.5,-2.70), 4), .12, '#ff9c5c', n=2)
W.house(4.4, -6.2, w=3.2, d=2.6, wh=1.95, rh=3.25, axis='x', wall=('plaster', '#d8ecf0'), roof=('tiles', '#e88a78'), corner=CR); W.window(3.7, 1.1, -6.2, .74, .72, shutters='#e8a04c'); W.door(4.95, -6.2, .8, 1.6, '#458a88')
W.tree(1.95, -4.3, 1.05); W.tree(6.1, -3.8, 1.15); W.tree(-4.9, -3.6, 1.2); bam(W, -3.9, -2.5, .95, 5); palm(W, 5.55, -2.0, 1.1); W.tree(-3.7, -5.8, 1.1)
pt(W, 1.45, -2.25, .19, .28, '#4a88a6', fl='#ffd85a'); pt(W, 4.35, -1.95, .22, .32, '#3f8fa8'); pt(W, -3.45, -.75, .20, .30, '#4a88a6', fl='#ff9c5c'); shr(W, 5.0, -1.1, .45, fl='#fff0b0'); W.sign('Nhà Cốm', (RX, 2.22, RZ+.10), 1.05, .27, bg='#3f8fa8'); W.lantern(RX-1.55, 1.92, RZ+.02, .10); W.lantern(RX+1.55, 1.92, RZ+.02, .10, '#f2b84c')
W.box((1.42,.55,-1.98), (.07,1.10,.07), CR, 'trim') if 0 else None
# ═════ c · bến thuyền thúng và hải đăng nhỏ
W.zone('c'); GX = 1.05; W.water(-6.6, 10.0, -47, -5.4, y=-.16, shore=2.2); catbien(.3, -2.55, 6.6, 2.35, 5)
gia_sach(W, GX, -1.55, wood_=('#c8b070', '#8f9c5c'), kieu='tre')
LX, LZ = 4.25, -6.1      # hải đăng trên mỏm đá
for dx, dz, q in ((0,0,.95), (-.85,.35,.55), (.9,.25,.60), (.2,.75,.50), (-1.5,.55,.30)): W.clay([(ell((0,q*.12,0), q, q*.42, q*.85), da)], (LX+dx, -.10, LZ+dz), voxel=.05, tris=360)
W.add(lathe([(0,.25), (.56,.25), (.52,.50), (.36,2.55), (0,2.55)], (LX,0,LZ)), lambda P, n: mix('#fffaf0', '#e8604c', (np.floor((P[:,1]-.25)/.46) % 2 == 1)*1.0), 'architecture', res=.8)
W.add([cyl((LX,2.55,LZ), (LX,2.63,LZ), .50, n=24)], CR, 'trim', res=.5); W.add([cap((LX+.46*math.cos(a),2.63,LZ+.46*math.sin(a)), (LX+.46*math.cos(a),2.86,LZ+.46*math.sin(a)), .014) for a in np.linspace(0, 6.283, 10, endpoint=False)]+[ring((LX,2.86,LZ), .46, .016, axis='y')], BL, res=.2)
W.add([cyl((LX,2.63,LZ), (LX,3.02,LZ), .24, n=18)], '#ffe48c', 'glow', res=.5); W.add([cap((LX+.25*math.cos(a),2.63,LZ+.25*math.sin(a)), (LX+.25*math.cos(a),3.02,LZ+.25*math.sin(a)), .016) for a in np.linspace(.3, 6.58, 6, endpoint=False)], CR, res=.3); W.add([cyl((LX,3.02,LZ), (LX,3.36,LZ), .36, .03, n=22), ell((LX,3.38,LZ), .05,.05,.05)], '#3c8cac', res=.5); W.box((LX,.62,LZ+.50), (.34,.62,.08), BL, 'wood'); W.add([box((LX,1.62,LZ+.44), .09,.13,.03,.02)], '#7cc0dc', res=.4)
W.block(LX, LZ, 1.1, .9)
W.pier(-3.55, -2.35, -8.2, -3.3, .10, '#ffffff'); fishboat(W, -.75, -7.6, -.16, 2.5, '#3f86b8', '#f2b84c', 8); basketboat(W, -4.5, -6.9, -.24, .62); basketboat(W, 1.5, -6.7, -.24, .58); buoy(W, 2.6, -8.8, -.14, .9)
# giàn phơi lưới và hai chiếc thúng dựng nghiêng
basketboat(W, -3.35, -2.35, .56, .60, 66, 18); W.block(-3.35, -2.35, .58, .32); basketboat(W, -4.75, -2.0, .50, .54, 66, 8); W.block(-4.75, -2.0, .52, .3)
NX, NZ = -1.45, -3.15; W.add([cap((NX+s*.78,0,NZ), (NX+s*.78,1.35,NZ), .036) for s in (-1,1)]+[cap((NX-.92,1.33,NZ), (NX+.92,1.33,NZ), .030)], TB, 'wood', res=.4)
W.add([cap((NX-.72+.16*k,1.30,NZ+.02), (NX-.72+.16*(k+3) if k+3 < 10 else NX+.72, 1.30-.27*min(3,9-k),NZ+.03), .0065) for k in range(0,9)]+[cap((NX-.72+.16*k,1.30,NZ+.02), (NX-.72+.16*max(k-3,0), 1.30-.27*min(3,k),NZ+.03), .0065) for k in range(1,10)], '#4a90a4', res=.16); W.add([ell((NX-.70+.20*k,.50+.05*math.sin(k*1.3),NZ+.04), .035,.045,.035) for k in range(8)], CO, res=.3); W.block(NX, NZ, .85, .1)
W.crate(-2.05, -2.45, .34); wbasket(W, -1.60, -2.45, .20, .22, '#d8a868', fill='#7cc4d8'); brl(W, 3.75, -2.65, .24, .5, '#4a88a6'); lifering(W, 3.75, .30, -2.38, .15); W.block(3.75, -2.6, .26)
W.house(-6.0, -4.4, w=2.6, d=2.2, wh=1.75, rh=2.9, axis='x', wall=('clapboard', '#bfe0e0'), roof=('thatch', '#ffffff'), ridge='#d8b070', corner=CR); W.door(-5.5, -4.4, .74, 1.45, '#e0895c'); W.window(-6.5, 1.0, -4.4, .66, .62, shutters='#3c80a6', glow=True)
palm(W, 5.5, -3.0, 1.15); palm(W, -2.55, -3.9, .0001) if 0 else None; palm(W, -7.2, -2.6, 1.15); None
pt(W, 4.25, -1.0, .2, .3, '#4a88a6', fl='#ffd85a'); shr(W, 5.35, -1.35, .46, fl='#f58ab8'); W.lamp(3.15, -3.0, 1.65, '#4f7a8c'); cuoi(GX, -1.5, -3.6, 5.2, -3.3, -.75, 20, 9, 1.25); W.rock(-2.7, -.80, .16)
W.add([extr(star(.10,.045), .03, (-1.95,.03,-.95), (-80,0,20))], '#f28a64', res=.5)
for x, z, r in ((-3.6,-15,1.1), (8.4,-14,.9)): W.rock(x, z, r, '#c8d4cc')
if os.environ.get('LIST'): report()
W.zone('all', 0); forest_dry(W, .9, kinds=('round',)); W.mountains('low')
W.finish(bake='nobake' not in sys.argv)
