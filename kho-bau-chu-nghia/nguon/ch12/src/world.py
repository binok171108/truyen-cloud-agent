# Chương 12 · Ăn quả nhớ kẻ trồng cây.  a: bếp vàng nhạt lát gạch hoa, cửa sổ rộng trông ra cây xoài trĩu quả (x -12) · b: sân gạch dưới giàn mướp, mâm cơm tròn (x 0) · c: vườn xoài chung hai nhà, thang gỗ, Cuốn Sách Cổ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch12', zones=dict(a=-12, b=0, c=12), theme='spring', seed=127, path='brick', theme_over=dict(leaf=['#3c9058', '#66b254', '#a4d060', '#d2ea8c'], flowers=dict(butter=1.3, pink=.9, daisy=1.1, blue=.8)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#2f78a4', '#3f8f92', '#e87a64', '#f2b84c', '#a8785c'
XO = [lambda P, n: mix('#ffcc44', '#f2705c', ss(n[:,0]*.7+n[:,1]*.5, -.1, .9)), lambda P, n: mix('#ffd65c', '#f29a4c', ss(n[:,0]*-.5+n[:,1]*.5, -.2, .9)), lambda P, n: mix('#c4d85c', '#ffc044', ss(n[:,1]*.8+n[:,0]*.3, -.4, .7))]
def quaxoai(pts, r, k=0, res=.27, bake=True): W.add([ell((x,y,z), r*.86, r*1.05, r*.76, (0,0,10)) for x, y, z in pts], XO[k%3], 'prop' if bake else 'foliage', res=res, bake=bake)
def tan(x, y, z, R): s = R/1.2; W.trees.append((W.x0+x, y-2.22*s, z, s))      # một cụm tán lá tâm (x,y,z)
def xoai(x, z, s=1.0, qs=(), r=.10, seed=1, cao=1.0):      # cây xoài: thân to, tán tròn rủ thấp, quả treo thành chùm dưới tán
    y = W.h(W.x0+x, z); g = np.random.default_rng(seed); bark = lambda P, n: mix('#8a7068', '#c8a888', ss(n[:,0]*-.5+n[:,2]*.5, -.3, .8))
    W.add([cyl((x,y-.1,z), (x+.05*s,y+1.1*s*cao,z), .21*s,.15*s, n=14)]+[cap((x+.05*s,y+1.0*s*cao,z), (x+dx*s,y+1.75*s*cao,z+dz*s), .10*s,.05*s) for dx, dz in ((-.85,.1),(.9,.05),(.1,-.5),(-.25,.45),(.5,.35))], bark, 'wood', res=.45)
    for dx, dy, dz, q in ((-.95,2.05,.05,.98), (1.0,2.12,0,.98), (0,2.55,-.2,1.25), (-.35,2.0,.40,.80), (.55,2.05,.40,.80)): tan(x+dx*s, y+dy*s*cao, z+dz*s, q*s)
    qs = [(a, b, c+.52) for a, b, c in qs]
    if qs: W.add([cap((x+a*s,y+(b+.02)*s,z+c*s), (x+a*s+.01,y+(b+.30)*s,z+(c-.06)*s), .008) for a, b, c in qs], '#6a9848', res=.3)
    for k in range(3): quaxoai([(x+a*s, y+b*s, z+c*s) for a, b, c in qs[k::3]], r, k%2, .30, bake=False) if qs[k::3] else None
    W.block(x, z, .25*s); W.clear(x-.35, x+.35, z-.35, z+.35)
def ro(x, z, r, h, y=None, n=9, c='#d8a868', q=.085, top=True):      # rổ tre đan đựng xoài đầy có ngọn
    y = W._floor(x, z) if y is None else y
    W.add([lathe([(r*.72,0), (r*.90,h*.55), (r,h), (r*.92,h), (r*.80,h*.45), (0,h*.40)], (x,y,z), n=20)], lambda P, n_: mix(c, '#9c6c40', ((np.sin(P[:,1]*150) > .1) ^ (np.sin(np.arctan2(P[:,2]-z, P[:,0]-x-W.x0*(abs(P[:,0].mean()) > 8))*22) > 0))*.55), res=.5); W.add([ring((x,y+h,z), r*.97, .016, n=18)], '#b8804c', res=.3)
    P1 = [(x+math.cos(a)*r*.62, y+h+q*.28, z+math.sin(a)*r*.62) for a in np.linspace(0, 6.283, n, endpoint=False)]; P2 = [(x+math.cos(a+.5)*r*.24, y+h+q*1.15, z+math.sin(a+.5)*r*.24) for a in np.linspace(0, 6.283, 3, endpoint=False)] if top else []
    for k in range(3): quaxoai((P1+P2)[k::3], q, k, .25)
    return y+h
def hoavan(x0, x1, z0, z1, y, s, c0, c1, c2, c3):      # sàn gạch hoa: viên xen màu, giữa mỗi viên một hoa bốn cánh
    nx, nz = round((x1-x0)/s), round((z1-z0)/s); V1, F1, V2, F2, V3, F3 = [], [], [], [], [], []
    for i in range(nx):
        for j in range(nz):
            cx, cz = x0+(i+.5)*s, z0+(j+.5)*s; A = (V1, F1) if (i+j) % 2 else (V2, F2); b = len(A[0]); h = s*.485
            A[0].extend([(cx-h,y,cz+h), (cx+h,y,cz+h), (cx+h,y,cz-h), (cx-h,y,cz-h)]); A[1].append((b,b+1,b+2,b+3))
            for k in range(4): a = k*math.pi/2+(0 if (i+j) % 2 else math.pi/4); b = len(V3); u = (math.cos(a), math.sin(a)); w = (-u[1], u[0]); L = s*.36; V3.extend([(cx+u[0]*.03*s,y+.002,cz+u[1]*.03*s), (cx+u[0]*L*.55+w[0]*L*.26,y+.002,cz+u[1]*L*.55+w[1]*L*.26), (cx+u[0]*L,y+.002,cz+u[1]*L), (cx+u[0]*L*.55-w[0]*L*.26,y+.002,cz+u[1]*L*.55-w[1]*L*.26)]); F3.append((b,b+1,b+2,b+3))
    W.mesh([(x0,y-.004,z1), (x1,y-.004,z1), (x1,y-.004,z0), (x0,y-.004,z0)], [(0,1,2,3)], c3, 'stone', flip_to=(0,1,0)); W.mesh(V1, F1, c0, 'stone', flip_to=(0,1,0)); W.mesh(V2, F2, c1, 'stone', flip_to=(0,1,0)); W.mesh(V3, F3, c2, 'stone', flip_to=(0,1,0))
# ═════ a · bếp nhà Én
W.zone('a')
RW, RD, ZF, RH = 5.2, 2.75, -.25, 2.12; ZB = ZF-RD; HX, HY0, HY1 = .98, .98, 1.94      # ô cửa sổ khoét thật: |x| < HX
_m = W.mesh; _c = [0]
def _tuong(V_, F_, col, *a, **k):      # hai mặt tường sau: chừa ô cửa sổ
    _c[0] += 1
    if _c[0] > 2: return _m(V_, F_, col, *a, **k)
    x0, x1, h, z = -RW/2, RW/2, RH, V_[0][2]; v = [(x0,0,z),(x1,0,z),(x1,h,z),(x0,h,z),(-HX,HY0,z),(HX,HY0,z),(HX,HY1,z),(-HX,HY1,z)]
    return _m(v, [(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], col, *a, **k)
W.mesh = _tuong
W.room(0, ZF, w=RW, d=RD, h=RH, wall=('plaster', '#ffedb0'), floor=('floortile', '#fff4e0'), roof=('curvedtile', '#e8906c'), rtype='gable', rh=2.72, side=.50, beam=CR, posts=CR, ridge='#c0604c', oh=.32)
W.mesh = _m
hoavan(-RW/2+.04, RW/2-.04, ZB+.02, ZF+.06, .056, .385, '#fff6e0', '#a8d8d4', '#e88a6c', '#d8c8a8')
for s in (-1, 1): W.box((s*(HX+.0),(HY0+HY1)/2,ZB-.04), (.07,HY1-HY0+.06,.24), CR, 'trim')      # khuôn cửa
W.box((0,HY1+.02,ZB-.04), (2*HX+.10,.07,.24), CR, 'trim'); W.box((0,HY0-.02,ZB+.03), (2*HX+.30,.06,.30), CR, 'trim')
for s in (-1, 1):      # hai cánh cửa mở áp vào tường
    x = s*(HX+.30); W.box((x,1.46,ZB+.05), (.46,.96,.012), grad('#a4d4ec', '#e8f7fc', 1.0, 1.9), 'trim')
    for a, b, c, d in ((x,1.92,.50,.06), (x,1.00,.50,.06), (x,1.46,.50,.045), (x-.235,1.46,.055,.98), (x+.235,1.46,.055,.98)): W.box((a,b,ZB+.065), (c,d,.045), BL, 'trim')
drape(W, 0, HY1+.10, ZB+.12, 2.2, .20, '#f07c6c', '#fff2d8', 7)
# hàng gạch men sau bếp
for i in range(13):
    x = -2.40+.202*i
    for j in range(1 if -1.02 < x < 1.2 else 2):
        W.box((x,(.925, 1.10)[j],ZB+.012), (.192,(.12, .192)[j],.02), ('#fffaf0', '#bfe4e0')[(i+j)%2], 'trim')
        if j and i%2: W.add([ell((x+a*.04,1.10+b*.04,ZB+.026), .030,.030,.006) for a, b in ((-1,0),(1,0),(0,1),(0,-1))], ('#e88a6c', '#f2b84c')[i%2], res=.17)
# tủ bếp dưới: chạy dưới cửa sổ, mặt đá kem
KX0, KX1, KZ = -2.50, 1.18, ZB+.28; kw = KX1-KX0; kc = (KX0+KX1)/2
W.box((kc,.42,KZ-.02), (kw,.76,.50), '#2f6f98', 'wood'); W.box((kc,.83,KZ), (kw+.06,.07,.58), '#fff4e0', 'stone'); W.block(kc, KZ, kw/2, .30); W.clear(KX0, KX1, ZB, KZ+.3)
for k in range(6): x = KX0+.31+.612*k; W.box((x,.42,KZ+.24), (.55,.62,.03), '#5aa0bc', 'wood'); W.box((x,.42,KZ+.258), (.40,.46,.012), '#7cbccc', 'wood'); W.add([ell((x+(.21 if k%2 == 0 else -.21),.52,KZ+.275), .020,.020,.014)], YE, res=.3)
# bếp ga hai lò, nồi canh nghi ngút, ấm nước, bồn rửa
W.box((-1.95,.885,KZ), (.86,.05,.42), '#5c6a84'); 
for x in (-2.15, -1.74): W.add([ring((x,.915,KZ), .12, .014, n=12)], '#3f4a64', res=.25)
W.cyl((-2.15,.92,KZ), .15, .19, '#e8604c', r2=.158, res=.4); W.add([ell((-2.15,1.115,KZ), .160,.040,.160), ell((-2.15,1.165,KZ), .028,.024,.028), cap((-2.34,1.05,KZ), (-2.29,1.05,KZ), .02), cap((-2.01,1.05,KZ), (-1.96,1.05,KZ), .02)], '#fff0d8', res=.4); W.mark('noi', -2.15, 1.18, KZ)
jug(W, -1.74, .92, KZ, 1.45, '#f2b84c')
W.box((.02,.868,KZ+.02), (.62,.012,.36), '#c8d4dc'); W.box((.02,.872,KZ+.02), (.52,.012,.27), '#8fb4c4'); W.add(tube([(.02,.86,KZ-.20), (.02,1.10,KZ-.20), (.02,1.13,KZ-.12), (.02,1.08,KZ-.06)], .016), '#d4dce4', res=.4)
pt(W, .72, KZ-.10, .075, .11, '#e8906c', y=.865, fl='#ffd85a'); W.box((-.86,.885,KZ+.06), (.36,.035,.24), '#d8a468', 'wood'); quaxoai([(-.93,.95,KZ+.06), (-.80,.945,KZ+.10)], .055, 0)
for k, c in enumerate(('#e8604c', '#5a9cc0', '#6cb884')): W.cyl((1.0,.865+.024*k,KZ), .12-.008*k, .02, c, res=.4)
# kệ gia vị trên bếp, vá treo
W.wallshelf(-1.95, 1.62, ZB, .98, 'jars'); W.add([cap((-2.3+.17*k,1.48,ZB+.06), (-2.3+.17*k,1.30,ZB+.06), .010) for k in range(5)], '#8a94a8', res=.3); W.add([ell((-2.3+.17*k,1.27,ZB+.06), .036,.046,.012) for k in range(5)], '#c8d0dc', res=.3)
# chạn bát gỗ bên phải, tỏi treo, ảnh cây xoài non
CX = 2.10; W.shelf(CX, ZB+.22, .78, 1.62, .36, 4, col='#e0a868', fill='pots'); W.box((CX,.36,ZB+.41), (.70,.56,.02), '#5aa0bc', 'wood'); W.add([ell((CX+s*.06,.42,ZB+.43), .018,.018,.012) for s in (-1,1)], YE, res=.3); W.box((CX,1.65,ZB+.22), (.86,.05,.42), '#c88c50', 'wood')
wbasket(W, CX-.16, ZB+.22, .15, .14, '#d8a868', y=1.675, fill='#e8604c'); jug(W, CX+.22, 1.675, ZB+.22, 1.05, '#3f8fa8')
W.add([ell((1.52,1.72-.075*k,ZB+.09), .038,.040,.034) for k in range(4)]+[ell((1.56,1.68-.075*k,ZB+.11), .034,.036,.030) for k in range(4)], '#fff4e4', res=.35)
W.picture(1.55, 1.18, ZB, .30, .34, 'flower') if 0 else None
lampL(W, -1.25, 2.02, -1.25, '#e8604c', .30); lampL(W, 1.25, 2.02, -1.25, '#e8604c', .30)
# bàn gỗ và rổ xoài
TX, TZ = 0, -1.42; W.rug(TX, TZ+.16, 2.1, 1.25, '#5aa8b8', '#fff2dc', '#f0a24c', y=.062)
W.table(TX, TZ, 1.34, .64, .45, id='banbep', col='#e6b880', leg='#a8684c', y=.05); W.box((TX,.503,TZ+.02), (.98,.008,.50), '#fff6e4'); 
for s in (-1, 1): W.box((TX+s*.455,.508,TZ+.02), (.035,.004,.50), CO)
yr = ro(TX, TZ-.02, .27, .19, y=.508, n=9, q=.088, top=False); W.mark('roxoai', TX, .508, TZ-.02); W.mark('dinhro', TX, yr, TZ-.02)
# giỏ xoài dưới sàn, thùng gỗ xoài

# ngoài cửa sổ: cây xoài trĩu quả, hàng rào, bụi hoa
xoai(.10, -5.05, 1.12, (), seed=4); tan(-.5, 3.1, -5.5, 1.1)      # quả của cây này là đồ 'quacay' trong props
W.fence(-1.9, -7.3, 2.1, -7.3, 'picket', '#fffaf0'); shr(W, -1.6, -6.6, .5, fl='#f58ab8'); shr(W, 1.7, -6.6, .5, fl='#fff0b0')
# hai bên bếp: chum nước, luống rau, thang hái, vợt tre
W.sign('Bếp Nhà Én', (0, 2.24, ZF+.46), 1.45, .32, bg='#2f78a4')
def chum(x, z, s=1.0, c=('#8a5c4c', '#d09070')):
    W.add(lathe(curve([(0,0), (.17*s,0), (.29*s,.22*s), (.27*s,.46*s), (.19*s,.56*s), (.23*s,.60*s), (.19*s,.60*s), (0,.54*s)], 2), (x,W.h(W.x0+x,z),z)), lambda P, n: mix(c[0], c[1], ss(n[:,0]*-.4+n[:,1]*.5+n[:,2]*.4, -.2, .9)), 'stone', res=.46); W.add([cyl((x,.555*s,z), (x,.562*s,z), .19*s)], '#7cc4dc', res=.35); W.block(x, z, .3*s); W.clear(x-.35*s, x+.35*s, z-.35*s, z+.35*s)
def luong(x0, z, w, kind=0):
    W.box((x0,.07,z), (w,.14,.46), '#b08468', 'wood'); W.box((x0,.13,z), (w-.12,.06,.36), '#8a6a5c'); W.block(x0, z, w/2+.02, .25); W.clear(x0-w/2-.05, x0+w/2+.05, z-.3, z+.3)
    for i in range(int(w/.29)): W.add([ell((x0-w/2+.2+.29*i+dx*.055,.22+.02*(i%2),z+dz*.05), .075,.075,.055) for dx, dz in ((-1,0),(1,0),(0,1))], [lambda P, n: mix('#3f9a4c', '#a8dc68', ss(n[:,1], -.3, .9)), lambda P, n: mix('#4f9ab0', '#a8dcd4', ss(n[:,1], -.3, .9)), lambda P, n: mix('#a84c78', '#f0a0c0', ss(n[:,1], -.3, .9))][kind], 'foliage', res=.22)
chum(-3.25, -1.75, 1.05, ('#2f6f98', '#7cc0d8')); pt(W, -3.05, -.85, .19, .28, '#3f8fa8', fl='#ffd85a'); luong(-4.55, -1.55, 1.5, 0); luong(-4.55, -2.35, 1.5, 2)
W.house(-5.7, -5.8, w=3.0, d=2.6, wh=2.0, rh=3.4, axis='x', wall=('plaster', '#cfe8e0'), roof=('tiles', '#e88a78'), corner=CR); W.window(-5.2, 1.1, -5.8, .74, .72, shutters='#e8a04c'); W.tree(-4.0, -5.0, 1.0); W.tree(-7.4, -3.4, 1.2)
def thang(x, z, y1, dz, w=.19, n=8, dx=0):      # thang gỗ dựa cây
    W.add([cap((x+s*w,0,z), (x+dx+s*w*.8,y1,z-dz), .030) for s in (-1,1)]+[cap((x+dx*t-w,y1*t,z-dz*t), (x+dx*t+w,y1*t,z-dz*t), .020) for t in [(k+.7)/n for k in range(n)]], '#d09a5c', 'wood', res=.42)
W.paving(2.75, 4.7, -2.9, -.25, 'paving', '#fbe4cc')
W.bench(3.75, -2.25, 1.25, '#2f78a4'); ro(3.55, -1.35, .24, .24, n=8, q=.078); W.crate(4.25, -1.45, .46); quaxoai([(4.15,.45,-1.42), (4.32,.45,-1.38), (4.24,.46,-1.55)], .08, 1); W.block(3.55, -1.35, .25)
W.add([cap((2.98,0,-1.55), (3.02,2.3,-2.55), .020)], '#c8b060', 'wood', res=.4); W.add([ring((3.02,2.36,-2.57), .13, .014, axis='z', n=16)], '#c86c4c', res=.4)      # vợt hái xoài
W.tree(5.8, -5.4, 1.0); pt(W, 2.95, -.55, .19, .30, '#2f78a4', fl='#f29eb6'); shr(W, -5.9, -.95, .44, fl='#fff0b0')
# ═════ b · sân gạch dưới giàn mướp, mâm cơm
W.zone('b'); BX, BZ = 0, -1.62
W.paving(-3.3, 3.4, -3.7, -.10, 'paving', '#f8dcc0')
GW, GZ0, GZ1 = 1.95, -3.05, -.62
W.add([cap((s*GW,0,z), (s*GW,2.12,z), .050) for s in (-1,1) for z in (GZ0, GZ1)]+[cap((-GW-.25,2.14,z), (GW+.25,2.14,z), .042) for z in (GZ0, GZ1)]+[cap((-GW+.05+.487*k,2.20,GZ0-.25), (-GW+.05+.487*k,2.20,GZ1+.25), .026) for k in range(9)], '#c89468', 'wood', res=.4)
for s in (-1, 1):
    for z in (GZ0, GZ1): W.block(s*GW, z, .09)
climb(W, line((-GW-.2,2.27,GZ1+.05), (GW+.2,2.27,GZ1+.05), 10)+line((-GW,2.32,-1.5), (GW,2.32,-1.5), 6)+line((-GW,2.32,GZ0+.2), (GW,2.32,GZ0+.2), 6), .22, '#ffd84c', n=1); climb(W, line((-GW,2.1,GZ1+.04), (-GW-.02,.3,GZ1+.06), 6), .13, '#ffd84c', n=1)
for k, (x, z, l) in enumerate(((-1.45,-.70,.40), (-.95,-.78,.30), (1.02,-.72,.36), (1.50,-.80,.28), (-1.2,-2.7,.34), (1.25,-2.7,.38))): W.add([cap((x,2.12-.04,z), (x,2.12-.04-l,z), .040, .052)], lambda P, n: mix('#5aa84c', '#b8e070', ss(np.sin(np.arctan2(n[:,2], n[:,0])*6), .1, .9)), res=.45)
# bàn tròn thấp, mâm đồng, các món
TB = .42; W.cyl((BX,TB-.05,BZ), .74, .05, '#c88850', prof='wood', res=.8); W.cyl((BX,0,BZ), .10, TB-.05, '#8e5c44', prof='wood'); W.cyl((BX,0,BZ), .34, .05, '#a86c4c', prof='wood', res=.6); W.block(BX, BZ, .74); W.clear(BX-.8, BX+.8, BZ-.8, BZ+.8)
W.cyl((BX,TB,BZ), .56, .018, lambda P, n: mix('#e0a83c', '#ffe08c', ss(np.sin(np.hypot(P[:,0]-(W.x0+BX if 0 else 0),P[:,2]-BZ)*40), -.2, .9)), res=.6); W.add([ring((BX,TB+.024,BZ), .555, .016, n=24)], '#f2c45c', res=.3)
ty = TB+.018; W.mark('mam', BX, ty, BZ); W.mark('banan', BX, TB, BZ)
def dia(x, z, r, c, h=.030): W.add(lathe([(0,0), (r*.6,.004), (r,h*.75), (r*.97,h), (r*.6,.014), (0,.012)], (BX+x,ty,BZ+z)), c, res=.5)
def to(x, z, r, c, h=.075): W.add(lathe([(0,0), (r*.55,0), (r,h), (r*.94,h), (r*.8,h*.66), (0,h*.66)], (BX+x,ty,BZ+z)), c, res=.5)
dia(0, .20, .175, CR); W.add([ell((.0,ty+.050,BZ+.20), .115,.030,.045), ell((-.130,ty+.050,BZ+.20), .034,.034,.012)], lambda P, n: mix('#e08a44', '#f8c478', ss(np.sin(P[:,0]*70), -.2, .8)), res=.45); W.add([ell((.06,ty+.082,BZ+.23), .020,.008,.015), ell((-.02,ty+.084,BZ+.20), .020,.008,.015), ell((.02,ty+.083,BZ+.17), .018,.008,.013)], '#6cbc50', res=.3)      # cá chiên
to(-.29, -.02, .145, '#3f8cb4'); W.add([ell((-.29,ty+.055,BZ-.02), .122,.010,.122)], '#f4c878', res=.4); W.add([ell((-.29+dx,ty+.066,BZ-.02+dz), .028,.012,.022) for dx, dz in ((-.05,.03),(.05,.02),(0,-.05),(.0,.06))], '#7ccc58', res=.3); W.add([ell((-.29+dx,ty+.068,BZ-.02+dz), .022,.014,.020) for dx, dz in ((.02,.01),(-.06,-.03),(.07,-.04))], '#f0603c', res=.3); W.mark('canh', -.29, ty+.09, BZ-.02)      # canh chua
dia(.29, -.02, .135, '#ffe8c0'); W.add([ell((.29+dx,ty+.045,BZ-.02+dz), .055,.032,.034,(0,40*k,0)) for k, (dx, dz) in enumerate(((-.04,.03),(.04,.02),(0,-.04),(.02,.0)))], '#4fa84c', res=.35)      # rau luộc
dia(0, -.24, .125, CR); W.add([box((-.045+.045*k,ty+.045,BZ-.24), .020,.020,.055,.008) for k in range(3)], '#ffd04c', res=.4)      # trứng cuộn
for x, z in ((-.44,-.30), (.44,-.30), (-.40,.33), (.40,.33)):      # chén cơm bốn chỗ và đũa
    to(x*1.02, z, .072, CR, .055); W.add([ell((x*1.02,ty+.052,BZ+z), .060,.028,.060)], '#fffdf4', res=.35); W.add([cap((x*1.02+.095+k*.014,ty+.008,BZ+z-.08), (x*1.02+.095+k*.014,ty+.008,BZ+z+.09), .0055) for k in (0,1)], '#c8604c', res=.3)
# ghế băng phía sau cho Ba Mẹ (chân lún sau bàn như đang ngồi), ghế đẩu hai bên
W.deck(-.95, .95, BZ-1.25, BZ-.80, -.17)
W.box((0,.27,BZ-.98), (1.9,.06,.34), '#d8a060', 'wood'); [W.box((s*.8,.13,BZ-.98), (.08,.26,.28), BR, 'wood') for s in (-1,1)]
stool(W, -1.60, -2.74, '#2f78a4', .30); stool(W, 1.60, -2.74, '#2f78a4', .30)
# nồi cơm trên ghế thấp, xoài tráng miệng trên ghế thấp kia
W.box((-1.42,.12,-.98), (.46,.24,.38), '#c88850', 'wood'); W.cyl((-1.42,.24,-.98), .155, .17, '#8494ac', r2=.165, res=.5); W.add([ell((-1.42,.41,-.98), .15,.035,.15)], '#fffdf4', res=.45); W.add([cap((-1.62,.36,-.98), (-1.56,.36,-.98), .02), cap((-1.28,.36,-.98), (-1.22,.36,-.98), .02)], '#6c7a94', res=.35); W.block(-1.42, -.98, .25, .21); W.mark('noicom', -1.42, .47, -.98)
W.add([cap((-1.36,.43,-.95), (-1.16,.56,-.92), .010, .012)], '#d8a060', res=.35)
W.box((1.42,.12,-.98), (.46,.24,.38), '#c88850', 'wood'); W.block(1.42, -.98, .25, .21); W.add(lathe([(0,0), (.10,.004), (.19,.030), (.18,.036), (.10,.014), (0,.012)], (1.42,.24,-.98)), '#5aa8c0', res=.5)
W.add([ell((1.42+.085*math.cos(a),.285,-.98+.085*math.sin(a)), .060,.028,.036,(0,-math.degrees(a),0)) for a in np.linspace(0,6.28,6,endpoint=False)]+[ell((1.42,.310,-.98), .055,.028,.036)], '#ffc040', res=.35)
for x in (-1.0, 1.0): W.lantern(x, 1.86, GZ1, .11, '#f0644c' if x < 0 else '#f2b84c'); W.add([cap((x,1.98,GZ1), (x,2.12,GZ1), .006)], '#8e6656', res=.3)
# nhà ba gian phía sau, cột xanh, hiên có chiếu phơi
W.house(-.2, -5.9, w=6.2, d=2.8, wh=2.1, rh=3.55, axis='x', wall=('plaster', '#ffdc84'), roof=('curvedtile', '#d8705c'), oh=.22, ridge='#a84c44', base='#dcd4c4', curve_=.35)
for x in (-2.35, 1.95): W.window(x, 1.15, -5.9, .85, .9, shutters='#2f78a4', glow=True)
W.door(-.2, -5.9, 1.3, 1.7, '#2f78a4'); [W.box((-.2+s*1.35,1.05,-5.35), (.11,2.1,.11), '#3f8f92', 'trim') for s in (-2.05,-.85,.85,2.05)]; W.box((-.2,.06,-5.5), (6.4,.12,.75), '#e4dccc', 'stone'); W.box((-.2,2.06,-5.35), (6.2,.12,.12), '#3f8f92', 'trim')
pt(W, -1.05, -5.0, .2, .3, '#3f8fa8', fl='#f29eb6')
# cây rơm, cây cau, chum nước, gà vịt bằng đất… hai bên sân
sx, sz = 3.6, -3.75; W.add(lathe(curve([(0,0), (.62,0), (.74,.45), (.62,1.05), (.30,1.55), (.05,1.78), (0,1.78)], 4), (sx,0,sz)), lambda P, n: mix('#f4d474', '#c8963c', ss(nz3(P*np.array([3,1,3]), 9), -.2, .6)*.75), 'stone', res=.6); W.cyl((sx,1.7,sz), .035, .35, BR); W.block(sx, sz, .75); W.clear(sx-.8, sx+.8, sz-.8, sz+.8)
W.tree(-4.4, -3.6, 1.05); W.tree(5.9, -3.6, 1.1); chum(2.85, -2.35, 1.1, ('#2f6f98', '#7cc0d8')); chum(-2.75, -2.65, 1.0); luong(-4.35, -1.7, 1.5, 1); pt(W, -2.55, -.55, .2, .3, '#2f78a4', fl='#ffd85a'); pt(W, 2.55, -.55, .2, .3, '#2f78a4', fl='#f29eb6'); shr(W, 4.3, -1.35, .46, fl='#f8c0d0'); shr(W, -5.6, -1.0, .44, fl='#fff0b0'); W.fence(3.2, -4.9, 6.2, -4.9, 'bamboo'); W.tree(-5.4, -5.0, 1.2); W.tree(6.8, -5.6, 1.1)
# ═════ c · vườn xoài chung hai nhà
W.zone('c'); GX = 1.05
gia_sach(W, GX, -1.55, wood_=('#c08a58', '#8a5c4c'), kieu='go')
QC = [(-1.15,1.42,.62), (-.72,1.62,.88), (-.36,1.40,.86), (.10,1.60,.95), (.50,1.42,.85), (.95,1.62,.75), (-.9,1.95,.92), (.25,1.98,1.05), (.72,2.05,.95), (-.3,2.15,1.05), (1.25,1.5,.5)]
xoai(-2.75, -3.35, 1.12, QC, r=.115, seed=7, cao=1.14); thang(-1.72, -2.45, 1.95, .55, dx=-.30)
W.block(-1.75, -2.5, .24, .12); xoai(4.9, -3.7, 1.05, QC[::-1], r=.115, seed=9, cao=1.18); xoai(.75, -5.6, 1.0, QC[2:9], r=.12, seed=11)
W.house(-4.2, -7.0, w=3.6, d=2.8, wh=2.1, rh=3.5, axis='x', wall=('clapboard', '#cfe8e4'), roof=('tiles', '#e88a78'), corner=CR); W.window(-5.1, 1.15, -7.0, .75, .75, shutters='#e0895c', glow=True); W.door(-3.5, -7.0, .85, 1.7, '#2f78a4')
W.house(5.9, -7.0, w=3.6, d=2.8, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#ffe6a4'), roof=('curvedtile', '#e8906c'), corner=CR); W.window(5.0, 1.15, -7.0, .75, .75, shutters='#2f78a4', glow=True); W.door(6.6, -7.0, .85, 1.7, '#3f8f92')
W.fence(-1.4, -4.6, .15, -4.6, 'picket', '#fffaf0'); W.fence(1.45, -4.6, 3.1, -4.6, 'picket', '#fffaf0')
for s in (-1, 1): W.box((.8+s*.62,.80,-4.6), (.10,1.6,.10), CR, 'trim'); W.block(.8+s*.62, -4.6, .1)
W.box((.8,1.62,-4.6), (1.5,.09,.14), BL, 'trim'); climb(W, line((.1,1.70,-4.56), (1.5,1.70,-4.56), 7), .12, '#f58ab8', n=2)
ro(-2.35, -1.55, .25, .25, n=9, q=.082); W.block(-2.35, -1.55, .27); W.crate(-3.05, -1.75, .50); quaxoai([(-3.16,.49,-1.70), (-2.96,.49,-1.72), (-3.05,.50,-1.88)], .085, 1)
# xe cút kít xoài bên phải
wx, wz = 3.95, -1.75; W.add([extr([(-.42,.0), (.34,.0), (.46,.30), (-.50,.30)], .46, (wx,.24,wz))], '#2f78a4', 'wood', res=.6); W.box((wx-.02,.545,wz), (.94,.03,.50), '#5aa0bc', 'wood'); W.add([ring((wx+.50,.17,wz), .14, .032, axis='z', n=16)], '#5c6a84', res=.45); W.add([cap((wx-.30,.30,wz+s*.20), (wx-.90,.52,wz+s*.20), .022) for s in (-1,1)]+[cap((wx-.34,.28,wz+s*.20), (wx-.40,.0,wz+s*.20), .022) for s in (-1,1)], '#c88c50', 'wood', res=.4)
for k in range(3): quaxoai([(wx-.32+.21*i,.60+.05*(j%2),wz-.12+.13*j) for i in range(4) for j in range(3)][k::3], .085, k, .25)
W.block(wx-.1, wz, .75, .30); W.clear(wx-.9, wx+.6, wz-.35, wz+.35)
pt(W, 4.15, -.80, .19, .28, '#2f78a4', fl='#ffd85a'); shr(W, -4.6, -1.05, .44, fl='#f8c0d0'); W.lamp(3.15, -2.75, 1.75, '#3f7088'); W.lantern(-3.3, 1.35, -2.55, .10); W.lantern(4.3, 1.35, -2.7, .10, '#f2b84c'); W.tree(-6.6, -4.0, 1.15); W.tree(7.6, -4.2, 1.2)
W.zone('all', 0); forest_dry(W, .75, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
if os.environ.get('LIST'): report()
