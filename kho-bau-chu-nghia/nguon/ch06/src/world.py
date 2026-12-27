# Chương 6 · Một cây làm chẳng nên non.  a: gốc sồi vàng trong công viên, thảm dã ngoại, gò kiến (x -12) · b: phòng đồ chơi của Ngô (x 0) · c: hốc cây cổ thụ có đèn lồng nấm, Cuốn Sách Cổ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch06', zones=dict(a=-12, b=0, c=12), theme='autumn', seed=66, path='dirt', theme_over=dict(ground=['#9cc468', '#c0dc88', '#84ac60'], far=['#8cb060', '#c4cc6c'], grass=['#e4e47c', '#b8cc5c', '#8cb050', '#5c8c4c'], leaf=['#b07058', '#e4a050', '#f6c464', '#fdea9c'], flowers=dict(butter=1, daisy=1.0, lavender=.9, blue=.7)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#a8785c'
rr = np.random.default_rng(66)
VO = lambda P, n: mix(mix('#6a5464', '#a88068', ss(n[:,0]*-.35+n[:,2]*.55+n[:,1]*.3+nz3(P*np.array([1,.35,1]), 6)*.45, -.5, .9)), '#d8b088', ss(nz3(P*np.array([1,.3,1]), 9), .45, .95)*.5)
def tan(x, y, z, s, loi=True):      # một khóm lá vàng, tâm ở độ cao y
    W.trees.append((W.x0+x, y-2.12*s, z, s))
    if loi: W.add(ell((x,y-.05*s,z-.1*s), .92*s,.70*s,.85*s), lambda P, n: mix('#cc8848', '#f4b858', ss(n[:,1]+n[:,2]*.3, -.6, .8)), 'foliage', res=.30, bake=False)
def nam(x, z, h=.24, r=.13, c='#e4503c', y=0, cham=5, den=False):      # nấm mũ tròn; den = mũ sáng như đèn lồng
    W.add(lathe(curve([(0,0), (r*.42,0), (r*.30,h*.45), (r*.34,h*.86), (0,h*.86)], 2), (x,y,z), n=14), '#fff0dc', res=.36)
    W.add(lathe(curve([(0,h*.74), (r*.55,h*.72), (r,h*.76), (r*.92,h*1.02), (r*.5,h*1.22), (0,h*1.28)], 2), (x,y,z), n=20), (lambda P, n: mix(c, '#fff2c0', ss(-n[:,1], .1, .8)*.8)), 'glow' if den else 'prop', res=.44)
    if cham:
        pts = []
        for i in range(cham): a = -.5+i*2.4/cham*1.6; q = .55 if i % 2 else .82; pts.append((x+math.sin(a)*r*q, y+h*(1.02+.17*(1-q)*2.0), z+math.cos(a)*r*q*.98))
        W.add([ell(p, r*.13, r*.11, r*.13) for p in pts], '#fffaf0', res=.24)
def la_rung(x0, x1, z0, z1, n):      # lá vàng rụng trên cỏ: mỗi lá một hình thoi cong nhẹ
    V, Q = [], []
    for k in range(n):
        x, z, a = rr.uniform(x0,x1), rr.uniform(z0,z1), rr.uniform(0,6.28); y = W.h(W.x0+x, z)+.014; u, v = np.array([math.cos(a),0,math.sin(a)])*.062, np.array([-math.sin(a),0,math.cos(a)])*.034; o = np.array([x,y,z]); m = len(V)
        V += [tuple(o-u), tuple(o+v+(0,.020,0)), tuple(o+u*1.1), tuple(o-v+(0,.012,0))]; Q.append((m,m+1,m+2,m+3))
    for k, c in enumerate(('#f2a850', '#e07c4c', '#fbdc70')): W.mesh([p for i, p in enumerate(V) if (i//4) % 3 == k], [tuple(range(4*i,4*i+4)) for i in range(len(Q[k::3]))], c, 'prop', flip_to=(0,1,0))
def bi(x, z, r=.17, c='#f0903c'): W.add([ell((x+math.cos(a)*r*.48,r*.72,z+math.sin(a)*r*.48), r*.62,r*.72,r*.62) for a in np.arange(0,6.2,1.047)], lambda P, n: mix('#c8602c', c, ss(n[:,1]+n[:,2]*.6, -.5, .8)), res=.27); W.add(cap((x,r*1.3,z), (x+r*.2,r*1.72,z), r*.12, r*.09), '#5c8c4c', res=.3); W.block(x, z, r); W.clear(x-r, x+r, z-r, z+r)
# ═════ a · gốc sồi trong công viên
W.zone('a')
OX, OZ = -2.75, -3.55      # cây sồi khổng lồ, rễ nổi
W.clay([([cap((0,.0,0), (.05,1.3,0), .72, .52), cap((.05,1.3,0), (.10,2.7,0), .52, .46), cap((.08,2.3,0), (1.35,3.35,.15), .27, .15), cap((.05,2.2,0), (-1.35,3.2,.1), .28, .15), cap((.1,2.6,0), (.2,3.7,-.2), .36, .2)]+[cap((math.cos(a)*.45,.36,math.sin(a)*.40), (math.cos(a)*L,-.02,math.sin(a)*L*.82), .24, .09) for a, L in ((.25,1.45), (.95,1.35), (1.75,1.30), (2.6,1.4), (3.5,1.2))], VO)], (OX,0,OZ), voxel=.045, tris=3400, prof='wood')
W.block(OX, OZ, .78, .70); W.clear(OX-1.4, OX+1.4, OZ-.9, OZ+1.2)
W.add([ell((OX+.10,.98,OZ+.560), .20,.27,.05)], '#5a3c4c', res=.5); W.add([ring((OX+.10,.98,OZ+.60), .215, .036, axis='z', n=16)], '#c89a74', res=.3)      # hốc sóc
for x, y, z, s in ((-1.55,3.55,-.1,1.05), (0,4.05,-.3,1.35), (1.55,3.75,0,1.05), (-.75,3.35,.55,.80), (.80,3.45,.6,.80), (2.45,3.35,-.3,.72)): tan(OX+x, y, OZ+z, s)
W.add([cap((OX+1.30,2.72,OZ+.35), (OX+1.30,1.62,OZ+.35), .010)], CR, res=.3); W.add(lathe(curve([(0,0), (.13,.02), (.15,.14), (.09,.26), (0,.30)], 3), (OX+1.30,1.36,OZ+.35)), '#4a90b0', res=.42); W.add(ell((OX+1.30,1.50,OZ+.495), .05,.05,.02), '#3a4a64', res=.4)      # nhà chim xanh treo cành
W.mark('re', OX+1.05, .215, OZ+.98); W.add([cyl((OX+1.05,-.02,OZ+.98), (OX+1.05,.20,OZ+.98), .165, .145, n=18)], VO, 'wood', res=.42); W.add([cyl((OX+1.05,.20,OZ+.98), (OX+1.05,.212,OZ+.98), .130, n=18)], '#f2cc94', res=.42); W.block(OX+1.05, OZ+.98, .17)
for x, z, h, r, c in ((-4.05,-2.35,.40,.21,'#e4503c'), (-3.72,-2.05,.24,.14,'#f0704c'), (-4.35,-2.05,.20,.12,'#e4503c'), (-1.15,-3.05,.30,.16,'#e4503c'), (-.88,-2.92,.18,.10,'#f0704c')): nam(x, z, h, r, c)
# thảm dã ngoại, bàn thấp, giỏ đồ ăn
PX, PZ = -1.08, -1.50
W.rug(PX, PZ+.10, 2.35, 1.45, '#3f8fb4', '#fff6e4', '#e8705c')
W.box((PX+.05,.205,PZ), (1.0,.045,.44), '#e8bc84', 'wood'); [W.box((PX+.05+s*.42,.10,PZ), (.07,.19,.36), '#a8745a', 'wood') for s in (-1,1)]; W.block(PX+.05, PZ, .52, .24); W.mark('mam', PX+.05, .23, PZ)
W.box((PX+.05,.231,PZ), (.40,.006,.442), CR, 'prop'); W.box((PX+.05,.17,PZ+.224), (.40,.12,.006), CR, 'prop')
cushion(W, PX+.05, .0, PZ-.50, '#4a90b0', .24); W.deck(PX-.38, PX+.48, PZ-.86, PZ-.27, -.17)
W.add(lathe([(0,0), (.05,0), (.15,.022), (.15,.032), (0,.018)], (PX+.05,.232,PZ+.02)), '#5a9cc0', res=.4); W.add([cyl((PX+.05+dx,.255,PZ+.02+dz), (PX+.05+dx,.255,PZ+.10+dz), .044, n=16) for dx, dz in ((-.05,-.02), (.05,-.02))]+[cyl((PX+.05,.33,PZ-.02), (PX+.05,.33,PZ+.06), .042, n=16)], '#f0b45c', res=.4); W.add([ring((PX+.05+dx,y,PZ+z), .020, .006, axis='z', n=10) for dx, y, z in ((-.05,.255,.101), (.05,.255,.101), (0,.33,.081))], CR, res=.25)
W.add([cyl((PX+.42,.232,PZ+.06), (PX+.42,.345,PZ+.06), .046, .054)], '#8cd0e0', res=.4); W.add([cap((PX+.43,.30,PZ+.06), (PX+.47,.41,PZ+.06), .008)], CO, res=.3); jug(W, PX-.37, .23, PZ-.06, 1.1, '#4a90b0')
W.add([ell((PX-.22+.055*k,.262,PZ+.12+.02*(k%2)), .032,.032,.032) for k in range(3)], '#e8483c', res=.36)
# giỏ mây có nắp khăn
BX, BZ = PX-.90, PZ+.18; W.add([box((BX,.14,BZ), .22,.13,.16,.03)], lambda P, n: mix('#e0b070', '#b87c48', (np.sin(P[:,0]*85)*np.sin(P[:,1]*85) > 0)*.55), res=.42); W.add([box((BX,.275,BZ), .232,.018,.172,.012)], '#a86c44', res=.4); W.add(ring((BX,.27,BZ), .19, .015, axis='z', n=18, a0=0, a1=180), '#a86c44', res=.35); W.add([ell((BX+.02,.275,BZ+.12), .13,.035,.075)], '#e8705c', res=.4); W.add([cap((BX-.10,.30,BZ-.04), (BX-.02,.50,BZ-.08), .035)], '#e8b064', res=.4); W.block(BX, BZ, .24, .18)
W.add([ell((PX+.80,.075,PZ+.42), .15,.075,.10,(0,20,0))], '#e8604c', res=.42) if 0 else None
W.add([extr([(.13*math.cos(a), .13*math.sin(a)) for a in np.linspace(0,math.pi,14)], .05, (PX-.42,.018,PZ+.52), (0,14,0))], lambda P, n: mix('#f0584c', '#3f9c5c', ss(np.hypot(P[:,0]-(PX-.42)-(W.x0 if np.abs(P[:,0]).mean() > 6 else 0), P[:,1]-.018), .100,.108)), res=.42)      # miếng dưa hấu
# lối đất nhỏ của đàn kiến, từ thảm tới gò
W.add([ell((.35+.30*k,.004,-.93+.02*math.sin(k*2)), .25,.010,.17) for k in range(8)], '#dcb884', res=.5)
W.clear(-2.4, 2.3, -2.2, -.68); W.clear(-.3, 2.2, -.75, -.60)
# gò kiến năm cửa
NX, NZ = 2.80, -1.90; CUA = [(-.56,.13), (-.24,.43), (.05,.14), (.36,.45), (.64,.15)]
DAT = lambda P, n: mix(mix('#a86c50', '#e4ac78', ss(n[:,1]*.6+n[:,2]*.5+nz3(P, 8)*.4, -.5, .9)), '#f4cc98', ss(nz3(P, 26), .35, .9)*.6)
W.clay([([ell((0,0,0), 1.0,.80,.66), ell((.05,.55,-.08), .46,.42,.36), ell((-.62,.0,.12), .46,.34,.46), ell((.70,.0,.10), .46,.36,.46)], DAT)], (NX,0,NZ), voxel=.036, tris=2300); W.block(NX, NZ, 1.05, .62); W.clear(NX-1.15, NX+1.15, NZ-.7, NZ+.75)
def mat_go(dx, y):      # mặt trước của gò tại (dx, y)
    z = -9
    for cx, cy, cz, a, b, c in ((0,0,0,1.0,.80,.66), (.05,.55,-.08,.46,.42,.36), (-.62,0,.12,.46,.34,.46), (.70,0,.10,.46,.36,.46)):
        t = 1-((dx-cx)/a)**2-((y-cy)/b)**2
        if t > 0: z = max(z, cz+c*math.sqrt(t))
    return z
def mat_y(dx, z):      # độ cao mặt gò tại (dx, z)
    y = 0
    for cx, cy, cz, a, b, c in ((0,0,0,1.0,.80,.66), (.05,.55,-.08,.46,.42,.36), (-.62,0,.12,.46,.34,.46), (.70,0,.10,.46,.36,.46)):
        t = 1-((dx-cx)/a)**2-((z-cz)/c)**2
        if t > 0: y = max(y, cy+b*math.sqrt(t))
    return y
for i, (dx, y) in enumerate(CUA):
    z = NZ+mat_go(dx, y+.02); W.add([ell((NX+dx,y+.02,z-.02), .125,.135,.05)], '#5a3440', res=.36); W.add([ring((NX+dx,y+.02,z+.01), .130, .030, axis='z', n=14)], '#fbdcae', res=.20); W.add([ell((NX+dx,y-.115,z+.045), .17,.032,.12)], '#fbdcae', res=.30); W.mark(f'cua{i+1}', NX+dx, y-.085, z+.05)
W.add([ell((NX+dx,mat_y(dx,z),NZ+z), r,r*.7,r) for dx, z, r in ((-.44,.42,.045), (-.02,.40,.035), (.22,.50,.045), (.50,.42,.040), (.10,.20,.040), (-.36,.10,.035), (.80,.30,.045), (-.75,.30,.040), (.62,.12,.035), (-.10,.56,.040))], lambda P, n: mix('#b8a498', '#f4ead8', ss(n[:,1], -.3, .8)), res=.30)
for dx, dz, h in ((-1.02,.30,.20), (-.86,.60,.17), (-.40,.72,.13), (.38,.74,.13), (.98,.55,.20), (1.10,.25,.24)): W.add([cap((NX+dx+k*.022,0,NZ+dz), (NX+dx+k*.055,h*(1-.12*abs(k)),NZ+dz+.01*k), .013, .004) for k in (-2,-1,0,1,2)], lambda P, n: mix('#4c9450', '#b8e070', ss(P[:,1], .0, .2)), 'foliage', res=.24)
for dx, dz, a in ((-.52,.18,20), (.28,.12,-30), (.72,.24,50), (-.1,.30,80)): W.add([ell((NX+dx,mat_y(dx,dz)+.012,NZ+dz), .062,.010,.034,(0,a,8))], ('#f2a850' if a > 0 else '#e07c4c'), res=.3)
nam(NX-.98, NZ+.35, .26, .13, '#e4503c'); nam(NX-.80, NZ+.50, .15, .085, '#f0704c', cham=3); W.add([cap((NX+.12,.92,NZ-.1), (NX+.14,1.28,NZ-.1), .012)], BR, res=.3); W.add([ell((NX+.24,1.21,NZ-.1), .11,.055,.012,(0,0,8))], '#3f9c5c', res=.4)      # cờ lá trên đỉnh gò
W.mark('go', NX-.80, .02, NZ+.95)
# phía sau: hồ nước xanh, chòi nghỉ mái xanh, cầu tuột, ghế
W.water(-.9, 6.6, -9.6, -6.6, -.10)
KX, KZ = 4.35, -4.7
for sx in (-1, 1):
    for sz in (-.75, .75): W.cyl((KX+sx*1.0,.1,KZ+sz), .07, 1.85, CR, prof='trim'); W.block(KX+sx*1.0, KZ+sz, .1)
W.cyl((KX,0,KZ), 1.45, .12, '#e8dcc8', prof='stone'); W.add([cyl((KX,1.98,KZ), (KX,2.95,KZ), 1.75, .10, n=8)], lambda P, n: mix('#2f7c8c', '#5cb0b4', ss(n[:,0]*-.5+n[:,2]*.6+n[:,1]*.2, -.5, .9)), 'roofo', res=.5); W.ball((KX,3.02,KZ), .12, YE); W.fence(KX-1.0, KZ-.75, KX+1.0, KZ-.75, 'rail', CR); W.bunting((KX-1.05,1.90,KZ+.80), (KX+1.05,1.90,KZ+.80), 7, .22); W.sign('Công Viên', (KX, 2.10, KZ+1.38), 1.15, .28, bg='#c8584c') if 0 else None
W.sign('Công Viên', (1.05, 1.02, -4.25), 1.35, .36, bg='#3f8fa8', post=True); W.bench(-.15, -3.55, 1.25, '#3c80a6'); W.lamp(1.95, -3.75, 1.9, '#3f6c84'); W.fence(-6.4, -4.4, -4.4, -4.4, 'log')
SX, SZ = 1.45, -5.55      # cầu tuột nhỏ
W.add([cap((SX-.62+a*.0,0,SZ+b*.20), (SX-.62,1.25,SZ+b*.20), .035) for a in (0,) for b in (-1,1)]+[cap((SX-.62,.25+.25*k,SZ-.2), (SX-.62,.25+.25*k,SZ+.2), .022) for k in range(4)], '#3c80a6', res=.4); W.add([box((SX+.10,.62,SZ), .88,.020,.19,.01,(0,0,-39))], YE, res=.42); W.add([box((SX+.10,.68,SZ+s*.20), .88,.055,.022,.01,(0,0,-39)) for s in (-1,1)], CO, res=.42)
la_rung(-4.8, 2.0, -3.0, -2.3, 24); la_rung(-5.0, 5.0, -.65, -.1, 24); la_rung(.4, 1.7, -2.6, -1.4, 12)
bi(-3.55, -1.35, .19); bi(-3.95, -1.18, .13, '#f4a84c'); bi(4.45, -1.35, .21); pt(W, 4.95, -1.75, .2, .3, '#3c80a6', fl='#ffd85a'); shr(W, -4.95, -1.5, .46, fl='#fff0b0'); shr(W, 5.6, -2.2, .50, fl='#c8a0e0'); shr(W, .35, -3.0, .30, fl='#a8c4f0'); cyp(W, 6.3, -4.6, 1.1); cyp(W, -5.6, -5.8, 1.2); cyp(W, -.9, -6.0, .9); W.tree(-6.2, -3.4, 1.1); W.tree(6.5, -6.4, 1.2); W.tree(.4, -10.8, 1.25)
# ═════ b · phòng đồ chơi của Ngô
W.zone('b')
RX, RZ, RD, RW = .10, -.40, 2.75, 5.0; ZB = RZ-RD+.04
W.room(RX, RZ, w=RW, d=RD, h=2.25, wall=('clapboard', '#d8eef0'), floor=('deck', '#ffe8c8'), roof=('tiles', '#e87c60'), rtype='gable', posts=CR, beam='#3f8fa8', side=.55, ridge='#c05c50', oh=.35, rh=3.35)
for k in range(9): W.box((RX-RW/2+.29+.555*k,.28,ZB+.005), (.50,.46,.03), ('#fff6e2','#fde4c0')[k%2], 'trim')      # chân tường ốp sáng
W.box((RX,.53,ZB+.02), (RW-.05,.05,.06), CR, 'trim')
W.window(RX+.35, 1.40, ZB, 1.05, .95); W.curtain(RX+.35, 1.44, ZB+.03, 1.35, 1.08, '#f2a08c'); W.box((RX+.45,.40,ZB+.24), (1.24,.10,.42), '#4a90b0'); W.box((RX+.45,.19,ZB+.24), (1.19,.36,.38), '#fff0d8', 'trim'); W.block(RX+.45, ZB+.24, .62, .24); cushion(W, RX+.05, .45, ZB+.24, CO, .17); cushion(W, RX+.85, .45, ZB+.24, YE, .17)
W.shelf(RX-1.95, ZB+.17, .92, 1.65, .30, 4, col='#e8bc84', fill='mix'); W.clock(RX-.62, 1.88, ZB, .15, '#e8705c'); W.picture(RX-1.10, 1.42, ZB, .46, .38, 'boat'); W.picture(RX-.55, 1.38, ZB, .34, .30, 'star', '#4a90b0'); W.picture(RX+1.35, 1.62, ZB, .40, .34, 'sea', '#e8705c')
KX2 = RX-.88      # kệ thấp để đồ chơi
W.table(KX2, ZB+.24, 1.14, .40, .50, col='#f0c890', id='ke'); W.box((KX2,.25,ZB+.24), (1.06,.03,.36), '#e8bc84', 'wood'); [W.box((KX2-.35+.35*k,.13+.0*k,ZB+.27), (.30,.20,.28), ('#4a90b0','#f2b84c','#58a88c')[k]) for k in range(3)]; [W.box((KX2-.35+.35*k,.36,ZB+.27), (.27,.17,.24), ('#e8705c','#58a88c','#4a90b0')[k]) for k in range(3)]
# rương đồ chơi mở nắp
CX, CZ = RX+.62, -2.05; W.box((CX,.17,CZ+.20), (.86,.34,.045), '#3f8fa8', 'trim'); W.box((CX,.17,CZ-.20), (.86,.34,.045), '#3f8fa8', 'trim'); [W.box((CX+s*.42,.17,CZ), (.045,.34,.42), '#357c96', 'trim') for s in (-1,1)]; W.box((CX,.06,CZ), (.80,.08,.38), '#c89468', 'wood'); W.box((CX,.50,CZ-.26), (.88,.36,.045), '#5cacc0', 'trim', rot=(-14,0,0)); W.box((CX,.345,CZ+.21), (.90,.035,.07), YE); W.add([extr(star(.075,.033), .02, (CX,.18,CZ+.230))], YE, res=.4); W.block(CX, CZ-.02, .46, .26); W.mark('ruong', CX, .17, CZ)
# lều vải, giường nhỏ
TX, TZ = RX+1.90, -2.45
W.add([cap((TX+sx*.50,0,TZ+sz*.42), (TX-sx*.09,1.72,TZ-sz*.07), .022) for sx in (-1,1) for sz in (-1,1)], '#c89468', 'wood', res=.4)
W.mesh([(TX-.50,0,TZ-.42), (TX+.50,0,TZ-.42), (TX+.50,0,TZ+.42), (TX-.50,0,TZ+.42), (TX,1.55,TZ)], [(0,3,4), (2,1,4), (1,0,4)], lambda P, n: mix('#fff2dc', '#f2b84c', (np.sin(P[:,1]*16) > .1)*.8)); W.mesh([(TX-.50,0,TZ-.42), (TX+.50,0,TZ-.42), (TX+.50,0,TZ+.42), (TX-.50,0,TZ+.42), (TX,1.55,TZ)], [(3,0,4), (1,2,4), (0,1,4)], '#f0c890')
for s in (-1, 1): W.mesh([(TX+s*.50,0,TZ+.42), (TX+s*.20,0,TZ+.43), (TX,1.55,TZ), ], [(0,1,2), (0,2,1)], lambda P, n: mix('#fff2dc', '#f2b84c', (np.sin(P[:,1]*16) > .1)*.8))
cushion(W, TX, .05, TZ+.08, '#4a90b0', .26); W.block(TX, TZ, .52, .46); W.lantern(TX, 1.02, TZ+.30, .055, YE)
W.wallshelf(RX+1.35, 1.18, ZB, .55, 'books') if 0 else None
W.rug(RX+.05, -1.18, 2.5, 1.0, '#58a8b8', '#fff6e4', '#f2a05c'); W.bunting((RX-2.35,2.08,-1.6), (RX+2.35,2.08,-1.6), 13, .24); hangpot(W, RX-1.55, 2.12, -.55); hangpot(W, RX+1.75, 2.12, -.55, '#ffd85a', '#4a90b0'); lampL(W, RX+.35, 2.15, -1.75, '#f2b84c')
W.sign('Phòng Của Ngô', (RX, 2.36, RZ+.10), 1.55, .30, bg='#c8584c') if 0 else None
# sân quanh nhà
shr(W, -3.35, -.95, .44, fl='#f8c0d0'); shr(W, 3.65, -.95, .44, fl='#fff0b0'); pt(W, -2.85, -.10, .18, .28, '#3c80a6', fl='#ffd85a'); pt(W, 3.02, -.10, .18, .28, '#e8a070', fl='#a8c4f0'); W.fence(-5.6, -2.4, -3.3, -2.4); W.fence(3.6, -2.4, 5.8, -2.4); W.tree(-4.4, -3.8, 1.25); W.tree(4.9, -3.9, 1.3); cyp(W, -3.5, -4.9, 1.0); cyp(W, 6.0, -3.2, 1.0); bi(-4.2, -1.3, .20); bi(4.65, -1.25, .17); la_rung(-6.0, -2.8, -2.2, -.2, 21); la_rung(3.2, 6.0, -2.2, -.2, 21)
# ═════ c · hốc cây cổ thụ
W.zone('c'); GX = 1.05
gia_sach(W, GX, -1.55, wood_=('#b8845c', '#8a5c54'), top='#d8a470', kieu='cot')
HX, HZ = 1.05, -3.55      # thân cây rỗng: hai trụ lớn, vòm, rễ tỏa hai bên
W.clay([([cap((-2.15,0,0), (-1.95,1.6,-.05), .62, .50), cap((-1.95,1.6,-.05), (-1.25,2.85,-.1), .50, .52), cap((-1.25,2.85,-.1), (0,3.25,-.15), .52, .60), cap((2.15,0,0), (2.0,1.6,-.05), .62, .50), cap((2.0,1.6,-.05), (1.25,2.85,-.1), .50, .52), cap((1.25,2.85,-.1), (0,3.25,-.15), .52, .60), cap((-.9,3.1,-.2), (-1.9,4.3,-.3), .48, .3), cap((.9,3.1,-.2), (1.9,4.3,-.3), .48, .3), cap((0,3.3,-.2), (0,4.6,-.3), .7, .4)]+[cap((s*2.2,.42,.05), (s*L,-.03,z), .34, .12) for s, L, z in ((-1,3.55,.45), (-1,3.0,1.0), (1,3.5,.5), (1,3.05,1.05), (-1,3.4,-.4), (1,3.4,-.4))], VO)], (HX,0,HZ), voxel=.062, tris=3800, prof='wood')
for s in (-1, 1): W.block(HX+s*2.2, HZ+.05, .72, .62); W.block(HX+s*3.0, HZ+.65, .42, .30)
W.clear(HX-3.7, HX+3.7, HZ-.8, HZ+1.2)
def go_(P, n): return mix(mix('#b87858', '#e8b47c', ss(np.sin(np.arctan2(P[:,0]-HX-(W.x0 if np.abs(P[:,0]).mean() > 8 else 0), .9)*16+nz3(P*np.array([1,.5,1]), 3)*1.6), -.8, .9)*.55+.2), '#ffdc9c', ss(-np.hypot((P[:,0]-HX-(W.x0 if np.abs(P[:,0]).mean() > 8 else 0))*.8, P[:,1]-1.7), -1.7, -.1)*.75)
N_ = 22; V_ = [(HX+2.1*math.sin(a), y, HZ-.15-.95*math.cos(a)) for y in (0,.4,.8,1.2,1.6,2.0,2.4,3.2) for a in np.linspace(-1.45,1.45,N_)]; W.mesh(V_, [(j*N_+i, j*N_+i+1, (j+1)*N_+i+1, (j+1)*N_+i) for j in range(7) for i in range(N_-1)], go_, 'glow', flip_to=(0,0,1), smooth_=True, bake=False)      # lòng hốc cong
W.block(HX, HZ-.95, 2.0, .15); W.cyl((HX,-.02,HZ-.05), 1.75, .05, '#d8a470', prof='wood')
ZC = HZ-1.03      # đồ trong hốc: cửa sổ tròn, kệ sách, đèn nấm
W.add([ell((HX-.02,1.72,ZC+.03), .36,.36,.03)], '#ffd98c', 'glow', res=.45); W.add([ring((HX-.02,1.72,ZC+.06), .37, .055, axis='z', n=20)], '#8a5c54', res=.35); W.add([box((HX-.02,1.72,ZC+.07), .36,.018,.018,.005), box((HX-.02,1.72,ZC+.07), .018,.36,.018,.005)], '#8a5c54', res=.4)
W.shelf(HX-1.12, HZ-.62, .85, 1.35, .28, 3, col='#a8745c', fill='books'); W.shelf(HX+1.15, HZ-.62, .85, 1.35, .28, 3, col='#a8745c', fill='mix')
for x, y, c in ((-1.0,2.18,'#ffb45c'), (1.0,2.18,'#ff9c6c'), (-.42,2.42,'#ffe08c'), (.46,2.42,'#ffd070')): W.add([cap((HX+x,y+.16,HZ+.25), (HX+x,2.95,HZ+.1), .010)], '#6a5464', res=.3); W.add(lathe(curve([(0,.0), (.05,.0), (.15,.03), (.13,.12), (.06,.18), (0,.19)], 3), (HX+x,y,HZ+.25)), c, 'glow', res=.42); W.add([ell((HX+x,y-.01,HZ+.25), .045,.05,.045)], '#fff6d8', 'glow', res=.35)
# đèn lồng nấm quanh sân
for x, z, h, r, c in ((-2.75,-1.75,.82,.36,'#ffa04c'), (-3.35,-1.35,.44,.22,'#5cb8c8'), (4.55,-1.85,.90,.38,'#ff8c5c'), (5.15,-1.40,.46,.23,'#5cb8c8'), (3.75,-2.45,.48,.22,'#ffc85c'), (-1.75,-2.35,.50,.24,'#ffc85c')): nam(x, z, h, r, c, den=True); W.block(x, z, r*.6); W.clear(x-r, x+r, z-r, z+r)
for x, y, z, s in ((-1.9,4.75,-.3,1.15), (1.9,4.75,-.3,1.15), (0,5.2,-.5,1.35), (-3.1,4.1,-.4,.85), (3.1,4.1,-.4,.85)): tan(HX+x, y, HZ+z, s)
climb(W, line((HX-2.45,.5,HZ+.62), (HX-2.1,2.3,HZ+.45), 7), .12, '#a8b4f0', c=('#2f7c64', '#7cc070'), n=2); climb(W, line((HX+2.5,.4,HZ+.62), (HX+2.2,1.9,HZ+.45), 6), .12, '#ffd85a', c=('#2f7c64', '#7cc070'), n=2)
W.house(-4.9, -6.2, w=2.6, d=2.4, wh=1.8, rh=3.1, axis='x', wall=('plaster', '#e0ecf0'), roof=('shingle', '#4f94a8'), corner=CR, ridge='#357c96'); W.window(-5.4, 1.05, -6.2, .6, .65, shutters='#e0895c', glow=True); W.door(-4.3, -6.2, .7, 1.5, '#c8584c')
W.water(5.2, 8.6, -7.4, -4.6, -.10); W.fence(-5.6, -3.0, -3.4, -3.0, 'log'); W.lamp(-3.95, -2.55, 1.75, '#3f6c84'); W.bench(5.95, -2.6, 1.2, '#3c80a6'); shr(W, -4.9, -1.2, .46, fl='#a8c4f0'); shr(W, 6.1, -1.2, .46, fl='#fff0b0'); bi(-4.05, -.95, .19); bi(4.1, -.95, .15); pt(W, -2.35, -.85, .19, .29, '#3c80a6', fl='#ffd85a'); W.tree(-6.2, -4.2, 1.15); cyp(W, 5.3, -4.2, 1.1); cyp(W, -3.0, -5.4, 1.1); la_rung(-5.0, -1.6, -2.8, -.3, 24); la_rung(3.0, 6.4, -2.6, -.3, 24)
W.zone('all', 0); forest_dry(W, 1.0, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
