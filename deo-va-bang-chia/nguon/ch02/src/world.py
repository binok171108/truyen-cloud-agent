# Chương 2 · Phiên tòa chia đôi.  a: nhà sàn mái lá ôm thân sồi, dưới gốc là tòa án gỗ (x -12) · b: sân cát của Na, bập bênh, vũng bùn trũng thật (x 0) · c: vườn rau luống cong, giàn bí, bù nhìn, gốc cây cưa phẳng, mâm dâu (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from worldlib import _sbox
BX, BZ = 1.5, -1.42      # tâm vũng bùn (khu b); mặt bùn y -.05
def nen(x, z, y):      # đất dưới vũng bùn trũng xuống thật, bờ cát đắp riêng che mép
    return min(y, -.95) if .3 < x < 2.7 and -2.2 < z < -.9 else y
W = World('/home/user/book/ch02', zones=dict(a=-12, b=0, c=12), theme='meadow', seed=202, path='dirt', ground=nen, theme_over=dict(leaf=['#3f9468', '#6cb45c', '#a0cc5c', '#cfe888'], flowers=dict(butter=1.2, pink=.7, daisy=1.3, blue=.9)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, PK, WD, DK = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#e2b886', '#a87c5c'
def pt(W, x, z, r=.2, h=.3, col='#4a88a6', fl=None, plant='#64b84a', y=None):
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.65,0), (r,h*.85), (r*1.1,h*.86), (r*1.1,h), (0,h*.92)], (x,y,z), n=14), col, res=1)
    W.add([ell((x+math.cos(a)*r*.5, y+h+r*(.55+.25*(k%2)), z+math.sin(a)*r*.5), r*.70) for k, a in enumerate((.5,2.07,3.64,5.21))], lambda P, n: mix('#3f9454', plant, ss(n[:,1], -.3, .8)), 'foliage', res=.2)
    if fl: dots(W, [(x+math.cos(a)*r*.9, y+h+r*(.95+.40*(k%2)), z+math.sin(a)*r*.75+.05) for k, a in enumerate(np.linspace(0,6.28,9)[:-1])], .042, fl)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def shr(W, x, z, s=.4, fl=None, n=5):
    y = W.h(W.x0+x, z); W.add([ell((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s) for k in range(3)], lambda P, nn: mix('#3f9454', '#a8dc62', ss(nn[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.24)
    if fl: q = [W.rs.uniform(.45,.95) for _ in range(8)]; dots(W, [(x+math.cos(math.pi*(k+.5)/8)*q[k]*s, y+(.57+.5*math.sin(math.pi*(k+.5)/8)*q[k])*s, z+.50*s-.16*s*q[k]) for k in range(8)], .046, fl)
def gau(x, y, z, s=1.0, c=('#b8845c','#e2b48c'), yaw=0, tai='gau'):      # thú bông tự nghĩ: gấu tai tròn, thỏ tai dài
    t = [ell((q*.065*s,.335*s,0), .030*s) for q in (-1,1)] if tai == 'gau' else [ell((q*.045*s,.42*s,0), .024*s,.090*s,.018*s,(0,0,-q*10)) for q in (-1,1)]
    W.add([ell((0,.12*s,0), .095*s,.11*s,.085*s), ell((0,.27*s,.01*s), .085*s,.078*s,.078*s)]+t+[ell((q*.085*s,.05*s,.07*s), .040*s,.038*s,.055*s) for q in (-1,1)]+[ell((q*.105*s,.15*s,.03*s), .032*s,.055*s,.035*s) for q in (-1,1)], lambda P, n: mix(c[0], c[1], ss(n[:,1]*.5+n[:,2]*.5, -.4, .9)), at=(x,y,z), yaw=yaw, res=.22); W.add([ell((0,.25*s,.075*s), .040*s,.032*s,.025*s), ell((0,.12*s,.070*s), .055*s,.065*s,.030*s)], '#fff0dc', at=(x,y,z), yaw=yaw, res=.2); W.add([ell((q*.032*s,.285*s,.080*s), .0095*s) for q in (-1,1)]+[ell((0,.262*s,.099*s), .011*s,.008*s,.008*s)], '#3c3038', at=(x,y,z), yaw=yaw, res=.16)
def denlong(x, y, z, r, c): W.lantern(x, y, z, r, c); W.add(cap((x,y+r*1.2,z), (x,y+r*1.2+.20,z), .005), '#8e6656', res=.2)
def khuc(xa, za, xb, zb, r, c, y=0): W.add(cap((xa,y+r*.75,za), (xb,y+r*.75,zb), r), lambda P, n: mix('#a8785c', c, ss(n[:,1], -.5, .6)), 'wood', res=.5)
GOC = lambda P, n: mix(mix('#94705f', '#b08a6e', ss(np.sin(np.arctan2(P[:,2]+3.55, P[:,0]-np.median(P[:,0]))*13)*.6+nz3(P,3)*.4, -.8, .9)), '#cfa888', ss(n[:,1]*.5+n[:,2]*.5, .3, 1.1)*.5)
# ═════ a · nhà sàn ôm cây sồi và tòa án
W.zone('a'); TZ = -3.55; FY = 1.52
W.add([cyl((0,-.05,TZ), (0,.55,TZ), .82,.56, n=26), cyl((0,.55,TZ), (.03,2.2,TZ), .56,.48, n=26), cyl((.03,2.2,TZ), (0,4.0,TZ), .48,.34, n=22), cap((0,3.5,TZ), (-1.5,4.5,TZ), .20,.10), cap((0,3.6,TZ), (1.5,4.6,TZ-.1), .20,.10)]+[cap((math.sin(a)*.55,.12,TZ+math.cos(a)*.5), (math.sin(a)*1.18,-.03,TZ+math.cos(a)*1.0), .17,.06) for a in (-1.7,-.9,.9,1.7)], GOC, 'wood', res=.7); W.block(0, TZ, .8, .7)
for x, y, z, s in ((-1.75,4.65,-3.9,1.15), (1.75,4.75,-3.9,1.15), (0,5.35,-4.3,1.35), (-.2,4.75,-3.4,.75)): W.trees.append((W.x0+x, y-2.15*s, z, s))
# sàn nhà, cột, lan can
W.box((0,FY-.06,-3.42), (4.9,.12,2.15), '#d8aa7c', 'wood', bake=False); W.mesh([(-2.45,FY+.002,-2.35),(2.45,FY+.002,-2.35),(2.45,FY+.002,-4.5),(-2.45,FY+.002,-4.5)], [(0,1,2,3)], '#f6dcb8', 'wood', 'deck', flip_to=(0,1,0)); W.box((0,FY-.06,-2.335), (4.96,.17,.05), '#fff0d6', 'trim')
for x in (-2.32, 2.32):
    for z in (-2.44, -4.36): W.cyl((x,0,z), .085, FY-.1, '#c8946a', prof='wood'); W.block(x, z, .1)
    W.add(cap((x,FY-.55,-2.44), (x-.42*np.sign(x),FY-.12,-2.44), .040), '#c8946a', 'wood', res=.4)
for k in range(24):
    x = -2.36+.205*k
    if .9 < abs(x) or True: W.add(cyl((x,FY,-2.40), (x,FY+.36,-2.40), .021, n=8), '#fff6e6', 'trim', res=.4)
W.box((0,FY+.38,-2.40), (4.86,.055,.07), '#fff6e6', 'trim')
# hai căn buồng ôm hai bên thân cây, mái lá chung có thân sồi chui qua
for s, c in ((-1, '#fde9d6'), (1, '#d3ece2')):
    W.box((s*1.36,FY+.50,-3.55), (1.62,1.0,1.42), c, 'architecture', 'plaster'); W.window(s*1.36, FY+.56, -2.84, .52, .46, shutters=('#458a88','#e0895c')[s > 0]); W.box((s*1.36,FY+.22,-2.79), (.70,.09,.12), '#c49464', 'wood'); dots(W, [(s*1.36-.28+.08*k,FY+.30+.02*(k % 2),-2.77) for k in range(8)], .042, (CO,YE)[s > 0])
W._rp = 'roof'; W._roof(-2.25, 2.25, -2.72, -4.30, FY+1.0, FY+1.92, 'x', .30, 'thatch', '#f6d898', curve_=.35, ridge='#d8a860'); W.add([cyl((x,FY+1.95,-3.51), (x+.26,FY+1.95,-3.51), .085, n=10) for x in np.arange(-2.4,2.3,.30) if abs(x+.13) > .5], '#e2b468', 'roof', res=.5)
W.sign('Tòa Án Gốc Sồi', (0, FY+.17, -2.33), 1.62, .30, bg='#3f8fa8')
for s in (-1, 1): W.add([cap((-2.98+s*.17,0,-2.35), (-2.62+s*.17,FY+.35,-3.0), .030)], '#c49464', 'wood', res=.4)
W.add([cap((-2.98-.17+.36*t,FY*t,-2.35-.65*t*.82), (-2.98+.17+.36*t,FY*t,-2.35-.65*t*.82), .022) for t in (.12,.29,.46,.63,.80,.97)], WD, 'wood', res=.4); W.block(-2.85, -2.6, .22, .3)
# rổ kéo dây ngoài hiên phải
W.add([cap((2.78,FY+1.3,-2.5), (2.2,FY+1.3,-2.5), .03), cap((2.72,.86,-2.5), (2.72,FY+1.3,-2.5), .009)], '#c8a070', 'wood', res=.4); wbasket(W, 2.72, -2.5, .17, .2, '#d8a868', fill=CO, y=.62)
# tòa án dưới sàn: nền ván, thảm, bục quan tòa cao, lưng ghế có cái cân
W.box((.35,.02,-1.38), (4.7,.05,2.1), '#f0d0a4', 'wood', 'deck'); W.deck(-2.0, 2.7, -2.42, -.34, .045); W.clear(-2.05, 2.75, -2.5, -.28); W.rug(0, -1.30, 1.75, .95, '#f0907c', '#fff2dc', '#f6c05c', y=.050)
W.box((0,.12,-2.05), (1.10,.16,.60), WD, 'wood'); W.box((0,.24,-1.735), (1.20,.40,.05), '#8cc8c4', 'wood'); W.box((0,.45,-1.735), (1.28,.035,.09), CR, 'wood'); W.add([box((s*.585,.24,-2.03), .022,.20,.30,.008) for s in (-1,1)], '#8cc8c4', 'wood', res=.5); W.deck(-.55, .55, -2.34, -1.76, .20); W.box((.80,.13,-2.05), (.38,.22,.40), WD, 'wood'); W.block(.80, -2.05, .18, .2); W.box((0,.80,-2.36), (.50,.62,.06), '#5aa4b8', 'wood'); W.add(cyl((0,1.10,-2.39), (0,1.10,-2.33), .25, n=26), '#5aa4b8', 'wood', res=.7); W.add([ball((s*.25,1.10,-2.34), .035) for s in (-1,1)], YE, res=.4); W.add([cap((0,.98,-2.315), (0,1.24,-2.315), .009), cap((-.11,1.21,-2.315), (.11,1.21,-2.315), .008)], YE, res=.4); W.add([ell((s*.11,1.11,-2.315), .052,.015,.015) for s in (-1,1)], YE, res=.35)
# bục bị cáo tròn, bàn chứng cứ, chỗ nhân chứng
W.add([cyl((1.0,.045,-1.0), (1.0,.15,-1.0), .34,.32, n=26)], '#f6b46c', 'wood', res=.8); W.add(cyl((1.0,.15,-1.0), (1.0,.163,-1.0), .29, n=26), CR, res=.8); W.deck(.76, 1.24, -1.24, -.76, .165)
W.table(1.98, -1.86, 1.06, .40, .40, id='chungcu', col=WD, y=.045); W.box((1.98,.452,-1.86), (.96,.012,.42), '#9ed4dc')
W.add(cyl((2.95,0,-1.28), (2.95,.07,-1.28), .42,.40, n=26), '#8cc8c4', 'wood', res=.8); W.deck(2.60, 3.30, -1.62, -.94, .07); W.clear(2.5, 3.4, -1.75, -.85); W.sign('Nhân Chứng', (3.62, .44, -1.72), .74, .22, bg='#f0826c', post=True); W.block(3.62, -1.72, .38, .06)
# ghế thú bông đi xem xử
for x, z, y in ((-3.45,-1.75,0), (-3.55,-2.75,0), (4.15,-2.55,0)): W.bench(x, z, 1.35, '#5aa4b8' if z < -2 else '#f0a878', back=True)
for x, z, s, c, t, yw in ((-3.86,-1.72,.95,('#b8845c','#e2b48c'),'gau',14), (-3.42,-1.72,.88,('#d88c9c','#f6c4cc'),'tho',8), (-3.80,-2.72,.95,('#c8a848','#f4dc88'),'tho',12), (-3.30,-2.72,.9,('#74a88c','#b8dcc0'),'gau',6), (4.0,-2.52,.95,('#a890c8','#dccaf0'),'tho',-14), (4.42,-2.52,.9,('#d89a5c','#f4cc98'),'gau',-12)): gau(x, .44, z, s, c, yw, t)
# cành sồi thấp trước hiên trái cho chim đậu
W.add([tube([(-2.30,1.36,-2.52),(-2.62,1.38,-2.20),(-3.0,1.46,-1.95),(-3.45,1.42,-1.80)], .050, .020), cap((-2.86,1.42,-2.03), (-2.98,1.66,-1.90), .020,.010)], '#a87c60', 'wood', res=.5); W.add([ell((x,y,z), .16,.10,.13) for x, y, z in ((-3.38,1.52,-1.86),(-3.58,1.42,-1.80),(-3.02,1.74,-1.92),(-2.55,1.50,-2.30))], lambda P, n: mix('#3f9454', '#a0d85c', ss(n[:,1]+nz3(P,9)*.5, -.5, .9)), 'foliage', res=.3)
for x, c in ((-1.45,'#f0826c'), (1.45,'#f2b84c')): denlong(x, 1.12, -2.36, .095, c)
W.add(tube([(-2.30+4.6*t,1.36-.13*math.sin(math.pi*t),-2.30) for t in np.linspace(0,1,9)], .008), CR, res=.14)
for k in range(20):
    t = (k+.5)/20; x = -2.30+4.6*t; y = 1.355-.13*math.sin(math.pi*t); W.mesh([(x-.085,y,-2.29),(x+.085,y,-2.29),(x,y-.17,-2.285)], [(0,1,2)], ('#f27a6a','#ffd85a','#7ab4ec','#82c086','#f29eb6')[k % 5], 'trim', flip_to=(0,0,1), bake=False)
pass; W.barrel(-1.62, -2.95, .22, .5); W.crate(1.75, -3.0, .40); W.sack(2.15, -2.98, .30)
for x, c, f in ((-4.45,'#4a88a6','#ffd85a'), (4.95,'#f0a878','#f29eb6')): pt(W, x, -.80 if x < 0 else -1.6, .17, .27, c, fl=f)
shr(W, -4.85, -1.2, .46, fl='#f8c0d0'); shr(W, 4.4, -3.7, .46, fl='#fff0b0'); shr(W, -4.6, -3.6, .5, fl='#fff0b0'); W.fence(-6.8, -2.3, -5.2, -2.3); W.tree(-6.3, -3.8, 1.15); W.tree(5.7, -4.9, 1.05); W.tree(-4.4, -5.8, 1.1); W.rock(-5.6, -.9, .18); W.lamp(5.55, -2.4, 1.9, '#4f7a8c'); W.fence(5.2, -3.3, 6.6, -3.3)
# ═════ b · sân cát, vũng bùn
W.zone('b'); QX0, QX1, QZ0, QZ1 = -4.4, 4.45, -3.05, -.10; W.deck(QX0+.05, QX1-.05, QZ0, QZ1, .045); W.clear(QX0-.15, QX1+.15, QZ0-.15, QZ1+.12)
HX0, HX1, HZ0, HZ1 = .20, 2.80, -2.35, -.50      # ô lưới mịn quanh vũng
def bo(x, z): return math.hypot((x-BX)/1.02, (z-BZ)/.70)*(1+.045*math.sin(math.atan2(z-BZ, x-BX)*5+1))
def cao(x, z): e = bo(x, z); y = .045+.018*float(noise2(x*2.6, z*2.6, 1.0, 5)); return y+.075*math.exp(-((e-1.10)/.13)**2)-.72*float(ss(1.0-e, 0, .55))
MCAT = lambda P, n: mix('#f0d8a8', '#fdeecb', ss(nz3(P, 3.2)+nz3(P, 14)*.5, -.7, .8))
def catmau(P, n):      # cát ướt sẫm dần về phía bùn
    e = np.hypot((P[:,0]-BX)/1.02, (P[:,2]-BZ)/.70); return mix(MCAT(P, n), '#9a7050', ss(-e+nz3(P,9)*.05, -1.30, -.98))
def luoi(x0, x1, z0, z1, nx, nz, col): V_ = [(x0+(x1-x0)*i/(nx-1), cao(x0+(x1-x0)*i/(nx-1), z0+(z1-z0)*j/(nz-1)), z0+(z1-z0)*j/(nz-1)) for j in range(nz) for i in range(nx)]; W.mesh(V_, [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(nz-1) for i in range(nx-1)], col, 'stone', flip_to=(0,1,0), smooth_=True)
luoi(HX0, HX1, HZ0, HZ1, 33, 27, catmau); luoi(QX0, HX0, QZ0, QZ1, 25, 15, MCAT); luoi(HX1, QX1, QZ0, QZ1, 10, 15, MCAT); luoi(HX0, HX1, QZ0, HZ0, 33, 5, MCAT); luoi(HX0, HX1, HZ1, QZ1, 33, 4, MCAT)
W.block(BX, BZ, 1.12, .80); W.block(0, BZ, .25, .24); W.block(-1.55, BZ, .30, .20); W.block(-.75, BZ, .7, .10)
khuc(QX0, QZ0, QX1, QZ0, .10, '#e2b886'); khuc(QX0, QZ0, QX0, QZ1-.6, .09, '#e2b886'); khuc(QX1, QZ0, QX1, QZ1-.6, .09, '#e2b886')
for i, x in enumerate(np.arange(QX0+.12, QX1, .36)): W.add(ell((x,.030,QZ1+.02), .168,.050,.085), res=.2, col=('#8cc8d0','#fbe2b0','#f0a08c')[i % 3])
W.rock(2.52, -2.32, .17); W.rock(.52, -2.28, .13); W.rock(2.72, -1.98, .11)
# chum nước có vòi tre rỉ xuống vũng
JX, JZ = 1.55, -2.72; W.add(lathe(curve([(0,0),(.20,0),(.33,.20),(.34,.38),(.22,.58),(.20,.62),(.25,.66),(.23,.66),(.17,.60),(0,.58)], 3), (JX,.04,JZ)), lambda P, n: mix('#3c7c98', '#8cc8d8', ss(n[:,1]*.5+n[:,2]*.5+np.sin(P[:,1]*30)*.15, -.6, .9)), res=.7); W.add(cyl((JX,.60,JZ), (JX,.63,JZ), .19, n=20), '#bfe6f4', res=.6); W.block(JX, JZ, .36)
W.add([cap((JX-.62,.86,JZ+.02), (JX-.08,.74,JZ+.02), .035), cap((JX-.60,.0,JZ+.02), (JX-.60,.88,JZ+.02), .030)], '#b8c468', 'wood', res=.5); W.add([ell((JX+.03,.30,JZ+.34), .030,.05,.02), ell((JX+.02,.10,JZ+.33), .045,.09,.02), ell((JX+.02,.035,JZ+.40), .13,.02,.10)], '#a8e0f4', res=.4)
# xe dưa của Na
KX, KZ = 3.42, -1.86; W.box((KX,.40,KZ), (1.02,.05,.66), WD, 'wood'); W.add([box((KX,.455,KZ+s*.325), .51,.055,.018,.006) for s in (-1,1)]+[box((KX+s*.50,.455,KZ), .018,.055,.33,.006) for s in (-1,1)], '#5aa4b8', 'wood', res=.5); W.mark('xe', KX, .425, KZ); W.block(KX, KZ, .54, .38)
for s in (-1, 1): W.add([cyl((KX+.02,.20,KZ+s*.36), (KX+.02,.20,KZ+s*.40), .20, n=22)], '#e08a5c', 'wood', res=.8); W.add([cyl((KX+.02,.20,KZ+s*.40), (KX+.02,.20,KZ+s*.412), .055, n=12)], YE, res=.6); W.add(ring((KX+.02,.20,KZ+s*.405), .135, .012, axis='z', n=20), '#fff2dc', res=.4)
W.add([cap((KX+.48,.40,KZ+s*.24), (KX+.98,.56,KZ+s*.24), .024) for s in (-1,1)]+[cap((KX+.98,.56,KZ-.24), (KX+.98,.56,KZ+.24), .020), cap((KX-.40,0,KZ), (KX-.40,.38,KZ), .03)], '#c49464', 'wood', res=.4)
W.box((-.10,.17,-2.16), (.56,.26,.44), '#8cc8c4', 'wood'); W.box((-.10,.305,-2.16), (.62,.03,.50), CR, 'wood'); W.deck(-.40, .20, -2.40, -1.92, .32)
W.sign('Sân Cát Của Na', (-.62, 1.30, -3.32), 1.56, .32, bg='#3f8fa8', post=True)
# lều vải sọc, lốp xe chôn nửa, thú nhún, cát đắp
UX, UZ = -3.25, -4.25; A_ = [(UX+math.sin(a)*.95, 0, UZ+math.cos(a)*.95) for a in np.linspace(0, 6.2832, 11)[:-1]]
for k in range(10):
    if k == 0: continue
    a, b = A_[k], A_[(k+1) % 10]; W.mesh([(UX,2.15,UZ), a, b], [(0,1,2)], (CO,'#fff2dc')[k % 2], 'roofo', flip_to=((a[0]+b[0])/2-UX,.3,(a[2]+b[2])/2-UZ))
W.add([cap((UX-.10,2.08,UZ), (UX+.12,2.42,UZ), .02), cap((UX+.10,2.08,UZ), (UX-.12,2.42,UZ), .02)], WD, res=.4); W.block(UX, UZ, .9); W.clear(UX-1, UX+1, UZ-1, UZ+1)
for k, c in enumerate(('#5aa4b8','#f6c05c','#f0826c')): W.add(ring((-3.72+.42*k,.05,-2.72), .19, .062, axis='z' if 0 else 'x', n=18, a0=0, a1=360), c, res=.27)
W.block(-3.3, -2.72, .55, .22)
W.add([ell((-3.55,.50,-1.95), .24,.19,.16), ell((-3.32,.72,-1.95), .13,.13,.12)], lambda P, n: mix('#f0a83c', '#ffe08a', ss(n[:,1]*.6+n[:,2]*.5, -.6, .9)), res=.34); W.add([cap((-3.20,.71,-1.95), (-3.10,.69,-1.95), .035,.01)], CO, res=.4); W.add([ell((-3.29+q*0,.75,-1.95+.115), .017) for q in (0,)], '#3c3038', res=.3); W.add([ell((-3.36+.05*k,.86,-1.95), .03,.045,.02) for k in range(3)], CO, res=.3); W.add(tube([(-3.55+.09*math.sin(t*2.6*6.28),.05+.30*t,-1.95+.09*math.cos(t*2.6*6.28)) for t in np.linspace(0,1,20)], .016), '#8a9cb4', res=.16); W.add(cap((-3.42,.60,-2.12), (-3.42,.60,-1.78), .017), '#8a9cb4', res=.4); W.block(-3.5, -1.95, .28, .2)
def cat(P, n): return mix('#d8ac74', '#fbe4b4', ss(n[:,1]*.5+n[:,2]*.4+n[:,0]*-.2+nz3(P, 18)*.15, -.5, .9))
W.add([ell((-2.35,.02,-2.55), .34,.20,.24), cyl((-2.42,.18,-2.55), (-2.42,.36,-2.55), .10,.085, n=16), cyl((-2.18,.10,-2.50), (-2.18,.26,-2.50), .085,.072, n=16)], cat, 'stone', res=.6); W.block(-2.35, -2.55, .34, .24); W.add(lathe([(0,0),(.075,0),(.10,.17),(.106,.175),(.09,.16),(0,.13)], (-1.92,.05,-2.62)), '#5aa4b8', res=.6)
# dây phơi khăn, hàng rào, cây, nhà Na
W.add([cap((x,0,-3.75), (x,1.35,-3.75), .035) for x in (2.6,4.9)], CR, 'trim', res=.4); W.add(tube([(2.6+2.3*t,1.30-.12*math.sin(math.pi*t),-3.75) for t in np.linspace(0,1,8)], .008), CR, res=.3)
for x, c, w in ((2.95,'#8cc8d8',.36), (3.42,'#f6a8b8',.30), (3.86,'#fbd27a',.34), (4.38,'#f0907c',.40)): W.mesh([(x+w*u,1.27-.12*math.sin(math.pi*(x+w*u-2.6)/2.3)-v*.46,-3.75+.03*math.sin(u*7+v*3)) for v in (0,.5,1) for u in (0,.33,.66,1)], [(j*4+i,j*4+i+1,(j+1)*4+i+1,(j+1)*4+i) for j in range(2) for i in range(3)], c, 'trim', flip_to=(0,0,1), bake=False, smooth_=True)
W.fence(-1.9, -3.55, 1.1, -3.55); W.fence(5.0, -3.3, 6.0, -3.3)
W.house(4.6, -6.4, w=3.2, d=2.4, wh=2.0, rh=3.35, axis='x', wall=('clapboard', '#d8ecea'), roof=('tiles', '#e08c74')); W.window(3.85, 1.15, -6.4, .7, .7, shutters='#e0895c'); W.door(5.25, -6.4, .8, 1.7, '#3f8fa8')
W.tree(-1.2, -5.2, 1.15); W.tree(1.6, -5.9, 1.05); W.tree(-5.6, -4.6, 1.1); W.tree(7.1, -4.6, .95); shr(W, 5.35, -1.55, .44, fl='#f8c0d0'); shr(W, -5.25, -1.5, .46, fl='#fff0b0'); shr(W, -.6, -3.95, .42, fl='#f8c0d0'); shr(W, .9, -4.1, .44, fl='#fff0b0'); shr(W, -5.0, -2.9, .42, fl='#f8c0d0'); W.lamp(-4.75, -2.2, 1.85, '#4f7a8c'); W.bench(6.35, -1.75, 1.1, '#5aa4b8'); pt(W, 4.85, -.75, .17, .28, '#4a88a6', fl='#ffd85a'); pt(W, -4.85, -.70, .17, .28, '#f0a878', fl='#f29eb6')
# ═════ c · vườn rau
W.zone('c'); SX, SZ = -1.05, -1.62      # gốc cây cưa phẳng
W.add([cyl((SX,-.03,SZ), (SX,.12,SZ), .66,.54, n=26), cyl((SX,.12,SZ), (SX,.43,SZ), .54,.51, n=26)]+[cap((SX+math.sin(a)*.42,.10,SZ+math.cos(a)*.42), (SX+math.sin(a)*.84,-.02,SZ+math.cos(a)*.80), .11,.04) for a in (-1.3,.2,1.5,2.6,4.0)], lambda P, n: mix('#8a6860', '#c89a78', ss(np.sin(np.arctan2(P[:,2]-SZ,P[:,0]-SX)*17)*.6+n[:,2]*.6, -.7, .9)), 'wood', res=.7)
W.add(lathe([(.50,0),(.50,.015),(.47,.016),(.46,.016),(.45,.016),(.37,.016),(.36,.016),(.35,.016),(.26,.016),(.25,.016),(.24,.016),(.14,.016),(.13,.016),(.12,.016),(0,.016)], (SX,.43,SZ), n=30), lambda P, n: np.where(((np.abs(np.hypot(P[:,0]-np.median(P[:,0]), P[:,2]-SZ)[:,None]-np.array([.46,.36,.25,.13])) < .006).any(1))[:,None], hexrgb('#d09a68'), hexrgb('#f4d8ac')), 'wood', res=1); W.mark('goc', SX, .447, SZ); W.block(SX, SZ, .56); W.clear(SX-.8, SX+.8, SZ-.8, SZ+.8)
q = [(.12+2.98*math.cos(t)*(1+.05*math.sin(5*t)), -1.28+1.16*math.sin(t)*(1+.05*math.sin(4*t+1))) for t in np.linspace(0,6.2832,37)[:-1]]; W.mesh([(.12,.013,-1.28)]+[(x,.012,z) for x, z in q], [(0,1+k,1+(k+1) % 36) for k in range(36)], lambda P, n: mix('#f6ead2', '#ece0c0', ss(nz3(P,3), -.4, .5)), 'stone', flip_to=(0,1,0)); W.clear(-2.75, 2.95, -2.30, -.20)      # sân đất nhạt quanh gốc cây
# mâm gỗ thấp để hai đĩa dâu, thảm
MX, MZ = 1.62, -1.12; W.rug(MX, -1.45, 2.35, 1.35, '#a8d8dc', '#fff8ec', '#f8cfa0', y=.012); W.clear(MX-1.2, MX+1.2, -2.15, -.75); W.box((MX,.205,MZ), (1.36,.045,.46), WD, 'wood'); W.box((MX,.229,MZ), (1.26,.006,.36), '#fff6e6'); W.add([box((MX+s*.56,.09,MZ+q*.15), .035,.09,.035,.008) for s in (-1,1) for q in (-1,1)], DK, 'wood', res=.5); W.mark('mam', MX, .232, MZ); W.block(MX, MZ, .70, .25)
# luống cong: đất vun, rau các loại
def luong(R, a0, a1, cx=.6, cz=-7.4): return [(cx+R*math.sin(t), cz+R*math.cos(t)) for t in np.linspace(a0, a1, 15)]
def capcai(x, z, s=1): W.add([ell((x+.09*s*math.sin(a),.14*s,z+.09*s*math.cos(a)), .085*s,.085*s,.06*s,(0,a*57,0)) for a in (.5,2.07,3.64,5.21)], lambda P, n: mix('#4a9c5c', '#a8dc80', ss(n[:,1]+n[:,2]*.4, -.4, .9)), 'foliage', res=.17); W.add(ell((x,.17*s,z), .085*s), '#d8f0a0', 'foliage', res=.2)
def carot(x, z): W.add([cap((x,.06,z), (x+dx,.30+abs(dx)*-.3,z+dz), .012,.030) for dx, dz in ((-.08,0),(.08,.02),(0,.05))], '#64b84a', 'foliage', res=.16); W.add(ell((x,.075,z), .036,.05,.036), '#f08838', res=.2)
for R, a0, a1, kind in ((4.75,-.62,.60,'cai'), (4.05,-.66,.62,'carot'), (3.35,-.70,.66,'cai')):
    q = luong(R, a0, a1); W.add([cap((a[0],-.045,a[1]), (b[0],-.045,b[1]), .19) for a, b in zip(q, q[1:])], lambda P, n: mix('#a08068', '#cdaa8c', ss(n[:,1]+nz3(P,8)*.5, -.3, 1.0)), 'stone', res=.35); W.clear(q[0][0]-.2, q[-1][0]+.2, min(p[1] for p in q)-.25, max(p[1] for p in q)+.2)
    for k, (x, z) in enumerate(luong(R, a0+.05, a1-.03)[::2 if kind == 'carot' else 3]): capcai(x, z, 1.0+.12*(k % 2)) if kind == 'cai' else carot(x, z)
W.block(.6, -2.95, 2.4, .30)
# luống dâu bên phải
for r_, z in enumerate((-2.05, -2.62)):
    W.box((4.75,.07,z), (1.9,.16,.36), '#a07a5c', 'wood'); W.add([ell((3.95+.32*k,.21,z), .15,.10,.14) for k in range(6)], lambda P, n: mix('#3f9454', '#94d054', ss(n[:,1]+nz3(P,9)*.4, -.4, .9)), 'foliage', res=.24); dots(W, [(3.86+.16*k,.17+.05*(k % 3),z+.13+.012*(k % 2)) for k in range(12)], .042, '#ec5048')
    W.block(4.75, z, .96, .2); W.clear(3.75, 5.75, z-.25, z+.25)
W.sign('Vườn Của Na', (4.72, .92, -3.10), 1.30, .30, bg='#e87a64', post=True)
# giàn bí: khung tre, lá, quả lủng lẳng
GX, GZ = -3.75, -2.65; W.add([cap((GX+sx*1.05,0,GZ+sz*.52), (GX+sx*1.02,1.95,GZ+sz*.50), .042) for sx in (-1,1) for sz in (-1,1)]+[cap((GX-1.25,1.95,GZ+z), (GX+1.25,1.95,GZ+z), .036) for z in (-.50,0,.50)]+[cap((GX+x,1.99,GZ-.68), (GX+x,1.99,GZ+.68), .030) for x in (-.9,-.3,.3,.9)], '#c8b468', 'wood', res=.4)
W.add([ell((GX-1.15+.33*k,2.08+.05*math.sin(k*2.3),GZ+.42*math.sin(k*1.9)), .27,.13,.24) for k in range(8)]+[ell((GX+s*1.08,1.70-.36*k,GZ+.50), .14,.13,.12) for s in (-1,1) for k in range(4)], lambda P, n: mix('#3f9454', '#a0d85c', ss(n[:,1]+nz3(P,7)*.6, -.5, .9)), 'foliage', res=.27); dots(W, [(GX-1.0+.29*k,2.02+.10*(k % 2),GZ+.66) for k in range(8)], .055, '#ffd23c')
for x, y, r in ((-.78,1.52,.15), (-.22,1.62,.12), (.34,1.46,.17), (.84,1.60,.13)):
    W.add([cap((GX+x,y+r*.7,GZ+.42), (GX+x,1.96,GZ+.42), .014)], '#64a04c', res=.3); W.add([ell((GX+x+r*.42*math.sin(a),y,GZ+.42+r*.42*math.cos(a)), r*.66,r*.80,r*.66) for a in np.linspace(0,6.283,6)[:-1]], lambda P, n: mix('#e08838', '#ffc85c', ss(n[:,1]*.6+n[:,2]*.5, -.6, .9)), res=.2)
for s in (-1, 1): W.block(GX+s*1.05, GZ, .1, .55)
wbasket(W, GX-.45, GZ-.1, .2, .22, '#d8a868', fill='#f0a040'); W.block(GX-.45, GZ-.1, .2)
# bù nhìn cười
NX, NZ = 3.25, -3.55; W.add([cap((NX,0,NZ), (NX,1.45,NZ), .032), cap((NX-.62,1.12,NZ), (NX+.62,1.12,NZ), .028)], '#b88a5e', 'wood', res=.4); W.add([ell((NX,.98,NZ), .22,.27,.15)]+[cap((NX+s*.18,1.12,NZ), (NX+s*.50,1.11,NZ), .085,.075) for s in (-1,1)], lambda P, n: np.where((np.sin(P[:,0]*34)*np.sin(P[:,1]*34) > .1)[:,None], hexrgb('#5aa4b8'), hexrgb('#8cc8d8')), res=.5); W.add([ell((NX,1.46,NZ), .18,.17,.16)], '#f4dca4', res=.6); W.add([ell((NX+s*.065,1.49,NZ+.145), .020,.026,.012) for s in (-1,1)], '#3c3038', res=.4); W.add([ell((NX+s*.11,1.42,NZ+.128), .026,.018,.012) for s in (-1,1)], '#f6a08c', res=.3); W.add(tube([(NX-.07,1.41,NZ+.150),(NX-.03,1.385,NZ+.160),(NX+.03,1.385,NZ+.160),(NX+.07,1.41,NZ+.150)], .009), '#c0504c', res=.3); W.add([cyl((NX,1.58,NZ), (NX,1.60,NZ), .33,.31, n=22), cyl((NX,1.60,NZ), (NX,1.84,NZ), .19,.05, n=18)], '#e8b45c', res=.7); W.add(cyl((NX,1.60,NZ), (NX,1.645,NZ), .197,.188, n=18), CO, res=.7); W.add([cap((NX+s*.52,1.11,NZ), (NX+s*(.64+.02*k),1.05+.05*k,NZ+.02), .012,.006) for s in (-1,1) for k in range(3)]+[cap((NX-.14+.07*k,.76,NZ+.05), (NX-.17+.085*k,.60,NZ+.05), .015,.007) for k in range(5)], '#f0cc78', res=.3); W.block(NX, NZ, .2)
# bình tưới, xe cút kít, chòi nhỏ, hàng rào, cây
W.add([cyl((-2.42,.0,-.98), (-2.42,.22,-.98), .115,.10, n=20), cap((-2.33,.07,-.98), (-2.10,.24,-.98), .022), cyl((-2.10,.23,-.98), (-2.07,.27,-.98), .030,.045, n=12)], '#5aa4b8', res=.6); W.add(tube([(-2.50,.21,-.98),(-2.52,.33,-.98),(-2.40,.35,-.98),(-2.36,.21,-.98)], .012), '#5aa4b8', res=.4); W.block(-2.36, -.98, .17)
W.house(-1.6, -7.6, w=3.0, d=2.2, wh=1.9, rh=3.2, axis='x', wall=('plaster', '#fff2dc'), roof=('tiles', '#e08c74')); W.window(-2.3, 1.1, -7.6, .7, .7, shutters='#458a88'); W.door(-1.0, -7.6, .75, 1.6, '#4a8aa0')
W.fence(-6.4, -3.6, -5.2, -3.6); W.fence(5.95, -3.4, 7.1, -3.4); W.tree(-5.6, -4.9, 1.1); W.tree(4.3, -5.9, 1.1); W.tree(7.4, -4.9, 1.05); W.tree(.9, -9.2, 1.2); shr(W, -5.45, -1.5, .46, fl='#f8c0d0'); shr(W, 6.4, -1.5, .46, fl='#fff0b0'); shr(W, 6.6, -2.6, .42, fl='#f8c0d0'); pt(W, -4.85, -.85, .17, .28, '#4a88a6', fl='#ffd85a'); pt(W, 4.0, -1.35, .15, .25, '#f0a878', fl='#f29eb6'); W.rock(5.85, -.95, .15)
W.zone('all', 0); forest_dry(W, .60, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
