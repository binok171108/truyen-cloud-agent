# Chương 25 · Mất bò mới lo làm chuồng.  a: hàng rào phía đông trang trại sát bìa rừng thông và bạch dương, chuồng gà con trên chân gỗ, máy kéo xanh (x -12) · b: sân kho mái đỏ cam tường xanh ngọc, chuồng bò kín, tháp nước, cột treo bóng đèn (x 0) · c: góc sân kho treo bóng đèn, nhà kính ươm cây, cây sồi có xích đu, Cuốn Sách Cổ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch25', zones=dict(a=-12, b=0, c=12), theme='olive', seed=2525, path='dirt', theme_over=dict(leaf=['#3c8474', '#62a468', '#a4c85c', '#e2de84'], flowers=dict(blue=1.4, butter=1.0, daisy=1.2, pink=.7)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR, HAY = '#fffaf0', '#3a78b0', '#3f8fa0', '#ec7a60', '#f6bc48', '#a8785c', '#f4d078'
GO = lambda P, n: mix('#c8966c', '#9a7058', ss(np.sin(P[:,1]*60+np.sin(P[:,0]*9)*2), -.3, .9)*.5)
def rom(c0='#f8dc88', c1='#dcae50'): return lambda P, n: mix(c0, c1, ss(np.sin(P[:,0]*46+P[:,1]*88+nz3(P,9)*3), -.2, .95)*.7)
def day(p0, p1, n=6, sag=.25, r=.055):      # dây bóng đèn vàng ấm
    q = [tuple(p0[i]+(p1[i]-p0[i])*t-(sag*math.sin(math.pi*t) if i == 1 else 0) for i in range(3)) for t in np.linspace(0, 1, n+1)]; W.add(tube(q, .009), '#4c5a78', res=.14)
    for k, a in enumerate(q[1:-1]):
        W.add([cyl((a[0],a[1]-.055,a[2]), (a[0],a[1],a[2]), .020)], TE, res=.2); W.add(ell((a[0],a[1]-.055-r,a[2]), r,r*1.12,r), '#ffe9a4', 'glow', res=.26)
def cot(x, z, h=2.2, c=BR):      # cột treo đèn
    W.add([cap((x,0,z), (x,h,z), .055, .045)], GO, 'wood', res=.4); W.ball((x,h+.04,z), .065, YE); W.cyl((x,0,z), .13, .10, '#d4d8dc', prof='stone'); W.block(x, z, .13)
def kienrom(x, z, y=0, yaw=0, w=.62):      # kiện rơm vuông
    W.add([box((0,.20,0), w/2,.19,.21,.03)], rom(), at=(x,y,z), yaw=yaw); W.add([box((s*w*.24,.20,0), .012,.195,.215,.004) for s in (-1,1)], CO, at=(x,y,z), yaw=yaw, res=.3)
def nam(x, z, s=1.0, c='#ec6a58'):      # nấm bìa rừng
    y = W.h(W.x0+x, z); W.add([cap((x,y,z), (x,y+.12*s,z), .030*s,.024*s)], CR, res=.3); W.add([ell((x,y+.14*s,z), .085*s,.055*s,.085*s)], c, res=.36); dots(W, [(x+.045*s*math.cos(a), y+.175*s, z+.055*s*math.sin(a)) for a in (.6,2.3,1.5)], .013*s, CR)
def canh(x, z, h=.34):      # bình sữa thiếc
    W.add(lathe([(.0,0), (.11,0), (.115,h*.62), (.06,h*.80), (.06,h*.95), (.085,h), (0,h)], (x,0,z)), '#a4c0d4', 'trim', res=.45); W.block(x, z, .13)
def bo(x, z, yaw=0, s=1.0):      # bò sữa khoang tím xám
    k = lambda P, n: mix('#fffaf0', '#8a7088', ss(nz3(P, 5.5, 5), .10, .16)*.95)
    W.clay([([ell((0,.56,0), .40,.25,.21), ell((.30,.64,0), .20,.20,.17), ell((-.32,.58,0), .16,.21,.19)], k), ([cap((dx,.42,dz), (dx,.04,dz), .068,.055) for dx in (-.28,.28) for dz in (-.11,.11)], '#fff4e8'), ([cyl((dx,0,dz), (dx,.055,dz), .060) for dx in (-.28,.28) for dz in (-.11,.11)], '#6c5a68'),
            (ell((.56,.82,0), .15,.155,.135), '#fff6ea'), (ell((.60,.90,.07), .07,.07,.06), '#8a7088'), (ell((.67,.755,0), .105,.085,.110), '#ffc8bc'), ([ball((.765,.77,s_*.040), .014) for s_ in (-1,1)], '#b87078'), ([ell((.50,.90,s_*.17), .035,.045,.085,(s_*18,0,0)) for s_ in (-1,1)], '#e8b0a0'), ([cap((.52,.95,s_*.07), (.55,1.05,s_*.11), .026,.012) for s_ in (-1,1)], '#f2d8a0'), ([ell((.650,.87,s_*.100), .034,.040,.026) for s_ in (-1,1)], '#3a3444'), (cap((-.47,.66,0), (-.53,.30,.02), .020,.014), '#fff4e8'), (ell((-.53,.27,.02), .035,.06,.035), '#8a7088'), ([ring((.44,.70,0), .155, .018, axis='x'), ball((.52,.55,0), .034)], CO)], (x, .05, z), yaw=yaw, voxel=.013, tris=4200)
    A = dict(at=(x,.05,z), yaw=yaw, bake=False); W.add([ell((.655,.872,s_*.108), .026,.034,.018) for s_ in (-1,1)], '#3a3444', res=.5, **A); W.add([ball((.672,.886,s_*.120), .009) for s_ in (-1,1)], CR, res=.3, **A); W.add([ell((.768,.775,s_*.042), .010,.016,.013) for s_ in (-1,1)], '#a8606c', res=.35, **A); W.add([ball((.60,.53,0), .040)], YE, res=.45, **A)
def vanrao(x0, x1, z, c='#ffeabc', y=0, h=.80, step=.185, seed=1, rail=True):      # mảng ván đứng đầu nhọn, kín khít
    n = max(1, round((x1-x0)/step)); w = (x1-x0)/n; r = np.random.default_rng(seed); A_, B_ = [], []
    for k in range(n):
        x = x0+(k+.5)*w; hh = h+r.uniform(-.018,.022); q = w/2-.008; (A_ if k % 3 else B_).append(extr([(-q,.05), (q,.05), (q,hh-.07), (0,hh), (-q,hh-.07)], .030, (x,y,z)))
    W.add(A_, lambda P, n_: mix(c, '#e8c890', ss(np.sin(P[:,0]*70+np.sin(P[:,1]*8)*2), .3, 1)*.6), 'wood', res=.35, bake=False); W.add(B_, '#fff3d2', 'wood', res=.35, bake=False)
# ═════ a · hàng rào phía đông, bìa rừng
W.zone('a'); RZ = -2.0; HO = (-1.25, .15, 1.55); GW = .178
seg = [-6.6]+[v for g in HO for v in (g-GW, g+GW)]+[6.0]
for k in range(0, len(seg), 2): vanrao(seg[k], seg[k+1], RZ, seed=k+3)
for y in (.25, .57): W.box((-.3,y,RZ-.045), (12.6,.075,.045), TE, 'trim')
for k in range(10): x = -6.15+1.4*k; W.box((x,.46,RZ-.10), (.11,.92,.09), '#3a7f98', 'trim'); W.ball((x,.97,RZ-.10), .070, YE, res=.4)
W.block(-.3, RZ, 6.35, .09); W.clear(-6.7, 6.1, RZ-.22, RZ+.18); [W.mark(f'ho{k+1}', g, .405, RZ+.004) for k, g in enumerate(HO)]
# ván rời kê trên hai thanh gỗ nhỏ
VX, VZ = .15, -1.36
W.box((VX-.24,.030,VZ), (.07,.06,.46), BR, 'wood'); W.box((VX+.24,.030,VZ), (.07,.06,.46), BR, 'wood'); W.block(VX, VZ, .44, .24); W.clear(VX-.5, VX+.5, VZ-.3, VZ+.3); W.mark('dongvan', VX, .06, VZ)
W.clay([(ell((0,.03,0), .16,.055,.12), lambda P, n: mix('#8094ac', '#b8c8d0', ss(n[:,1]+nz3(P,9)*.4, -.2, .8)))], (2.06, 0, -1.74), voxel=.014, tris=240); W.mark('dahat', 2.06, .082, -1.74); W.clear(1.86, 2.26, -1.95, -1.5); W.block(2.06, -1.74, .17, .13)
# chuồng gà con: nhà nhỏ trên chân gỗ, mặt trước mở, rơm ấm
CX, CZ, FY = -2.95, -1.05, .26
W.add([cap((CX+sx*.62,0,CZ-.36+sz*.30), (CX+sx*.62,FY,CZ-.36+sz*.30), .045) for sx in (-1,1) for sz in (-1,1)], TE, 'trim', res=.4); W.box((CX,FY-.02,CZ-.36), (1.52,.07,.86), '#d8a070', 'wood')
W.box((CX,FY+.38,CZ-.74), (1.40,.74,.05), '#ffe6b4', 'roofo', 'clapboard')
for s in (-1, 1): W.box((CX+s*.70,FY+.38,CZ-.38), (.05,.74,.74), '#7cc0c4', 'roofo', 'clapboard'); W.box((CX+s*.70,FY+.38,CZ+.01), (.09,.78,.07), CR, 'roofo')
W.box((CX,FY+.75,CZ+.01), (1.50,.10,.07), CR, 'roofo'); W.box((CX,FY+.055,CZ+.015), (1.36,.09,.04), CO, 'trim')
W._rp = 'roofo'; W._roof(CX-.76, CX+.76, CZ+.03, CZ-.78, FY+.78, FY+1.22, 'x', .13, 'tiles', '#f08468', thick=.06, ridge='#c85c4c'); W._rp = 'roof'
W.sign('Nhà Gà Con', (CX, FY+.93, CZ+.20), .92, .19, bg=BL)
W.add([ell((CX+.40*k,FY+.05,CZ-.34), .30,.055,.26) for k in (-1,0,1)], rom('#fbe49c', '#e4b858'), res=.42); W.mark('oga', CX, FY+.075, CZ-.27)
W.box((CX+.40,.135,CZ+.25), (.34,.035,.56), '#d8a070', 'wood', rot=(27,0,0)); W.add([cap((CX+.25,.055+.062*k,CZ+.42-.125*k), (CX+.55,.055+.062*k,CZ+.42-.125*k), .012) for k in range(4)], BR, 'wood', res=.3)
W.window(CX, FY+.44, CZ-.71, .40, .30) if 0 else None; W.picture(CX-.38, FY+.48, CZ-.70, .26, .20, 'flower'); W.picture(CX+.38, FY+.48, CZ-.70, .26, .20, 'star')
W.block(CX, CZ-.36, .80, .44); W.block(CX+.40, CZ+.26, .22, .26); W.clear(CX-.85, CX+.85, CZ-.9, CZ+.6); W.lantern(CX+.90, FY+.52, CZ+.04, .085, YE); W.add([cap((CX+.72,FY+.68,CZ+.02), (CX+.92,FY+.70,CZ+.04), .012)], BR, 'wood', res=.3)
W.add([ell((CX-.42,.05,CZ+.30), .13,.045,.13)], BL, res=.42); W.add([ell((CX-.42,.085,CZ+.30), .10,.018,.10)], YE, res=.36); W.block(CX-.42, CZ+.30, .15)
# máy kéo xanh
TX, TZ = 4.35, -1.28
W.add([box((TX-.42,.62,TZ), .42,.19,.20,.06)], BL, 'trim'); W.add([box((TX+.18,.58,TZ), .24,.15,.24,.04)], BL, 'trim'); W.box((TX-.86,.60,TZ), (.06,.30,.34), CR, 'trim'); W.box((TX+.42,.74,TZ), (.10,.44,.40), CO, 'trim'); W.box((TX+.24,.78,TZ), (.34,.09,.38), CO, 'trim')
for s in (-1, 1): W.add([cyl((TX+.38,.44,TZ+s*.26), (TX+.38,.44,TZ+s*.42), .43, n=22)], '#4c5478', res=.6); W.add([cyl((TX+.38,.44,TZ+s*.40), (TX+.38,.44,TZ+s*.435), .24, n=18)], YE, res=.5); W.add([cyl((TX-.60,.27,TZ+s*.24), (TX-.60,.27,TZ+s*.36), .26, n=20)], '#4c5478', res=.55); W.add([cyl((TX-.60,.27,TZ+s*.35), (TX-.60,.27,TZ+s*.375), .14, n=16)], YE, res=.5)
W.add([ball((TX+.38+.15*math.cos(a),.44+.15*math.sin(a),TZ+.44), .024) for a in np.arange(0,6.2,1.257)], CR, res=.25); W.add([cap((TX+.05,.72,TZ), (TX-.08,1.02,TZ), .018), ring((TX-.09,1.04,TZ), .11, .016, axis='x')], '#4c5478', res=.35)
W.add([cap((TX-.55,.78,TZ-.10), (TX-.55,1.22,TZ-.10), .030), cap((TX-.55,1.22,TZ-.10), (TX-.55,1.26,TZ-.10), .042)], '#8aa0b8', 'trim', res=.35); W.add([ell((TX-.90,.66,TZ+s*.12), .035,.055,.055) for s in (-1,1)], '#fff0b0', 'glow', res=.35)
W.add([cap((TX+.62,.70,TZ+s*.20), (TX+.62,1.46,TZ+s*.20), .024) for s in (-1,1)]+[cap((TX-.06,.72,TZ+s*.20), (TX+.02,1.46,TZ+s*.20), .022) for s in (-1,1)], CR, 'trim', res=.35); W._rp = 'roofo'; W.box((TX+.30,1.50,TZ), (.92,.07,.62), CO, 'roofo'); W._rp = 'roof'
W.block(TX, TZ, .98, .46); W.clear(TX-1.05, TX+1.05, TZ-.5, TZ+.5)
# ngoài rào: bìa rừng
for x, z, s in ((-5.6,-3.4,1.05), (-3.4,-4.6,1.25), (3.1,-3.9,1.0), (5.2,-4.4,1.3)): W.tree(x, z, s, 'pine')
for x, z, s in ((-2.35,-5.2,1.05), (2.2,-5.6,1.1)): W.tree(x, z, s)
for x, y, c, d in ((-1.95,.98,'#f2a85c',BL), (3.65,.98,'#8cd0d4',CO)):      # nhà chim trên cột rào
    W.box((x,y+.17,RZ-.10), (.24,.26,.20), c, 'trim'); W.add([extr([(-.17,0),(.17,0),(0,.15)], .26, (x,y+.29,RZ-.10))], d, 'trim', res=.4); W.add([cyl((x,y+.18,RZ-.005), (x,y+.18,RZ+.006), .042)], '#4c5478', res=.4); W.add([cap((x,y+.10,RZ-.01), (x,y+.10,RZ+.06), .010)], BR, res=.3)
W.add([cap((-1.62,.03,RZ+.14), (-1.70,1.12,RZ+.03), .016)], '#d8a070', 'wood', res=.35); W.add([cap((-1.62+dx,.02,RZ+.16), (-1.62+dx,.26,RZ+.13), .010) for dx in (-.07,0,.07)]+[cap((-1.69,.26,RZ+.13), (-1.55,.26,RZ+.13), .012)], '#7c94ac', res=.3)
W.add([cap((3.02,.03,RZ+.16), (2.98,.92,RZ+.03), .016)], '#d8a070', 'wood', res=.35); W.add([ell((3.02,.13,RZ+.16), .085,.13,.02)], '#7c94ac', res=.35)
for x, z, s, f in ((-1.45,-2.66,.42,'#b8d4fa'), (.0,-2.7,.44,'#fff0b0'), (1.75,-2.68,.42,'#f8c0d0'), (-3.6,-2.8,.42,'#fff0b0'), (3.3,-2.75,.40,'#b8d4fa'), (-5.2,-2.6,.4,'#f8c0d0')): shr(W, x, z, s, fl=f, c=('#2f7a62', '#74b45c'))
W.house(-.75, -8.2, w=3.6, d=2.6, wh=2.0, rh=3.5, axis='x', wall=('plaster', '#fff0d4'), roof=('tiles', '#e88468')); W.window(-1.7, 1.25, -8.2, .7, .75, shutters=TE, glow=True); W.window(.2, 1.25, -8.2, .7, .75, shutters=TE, glow=True); W.door(-.75, -8.2, .8, 1.6, BL); W.box((.3,3.35,-9.3), (.36,.9,.36), '#e8b0a0', 'stone')
for x, z, s, c in ((-.75,-2.45,1.0,'#ec6a58'), (.72,-2.5,1.15,'#f29a48'), (.92,-2.42,.8,'#f29a48'), (2.35,-2.5,1.1,'#ec6a58')): nam(x, z, s, c)
kienrom(-4.55, -1.35, yaw=8); kienrom(-4.5, -1.36, .39, yaw=-6, w=.56); W.block(-4.55, -1.35, .36, .26); canh(-4.0, -.62, .40); wbasket(W, 5.65, -.62, .19, .18, '#d8a868', fill='#fff0dc'); W.block(5.65, -.62, .2)
pt(W, -5.3, -1.0, .2, .3, '#4a88b4', fl='#ffd85a'); pt(W, 5.75, -1.3, .2, .3, TE, fl='#f58ab0'); W.lamp(3.18, -2.32+.02, 1.9, '#4a7c94') if 0 else None
cot(-2.02+.0, -1.72, 1.95) if 0 else None
# ═════ b · sân kho: kho xanh ngọc, chuồng bò, tháp nước, cột đèn
W.zone('b'); KX, KZ = .15, -4.7
W.house(KX, KZ, w=4.0, d=3.4, wh=2.15, rh=3.95, axis='z', wall=('clapboard', '#8cc8cc'), roof=('shingle', '#f08a68'), ridge='#c05c4c', base='#d8d4cc')
W.box((KX,.95,KZ+.05), (1.72,1.78,.06), '#fff2d8', 'trim')
for s in (-1, 1):
    W.box((KX+s*.41,.95,KZ+.09), (.76,1.66,.05), '#ec8468', 'trim')
    for y in (.17, .95, 1.73): W.box((KX+s*.41,y,KZ+.12), (.76,.08,.025), CR, 'trim')
    W.add([cap((KX+s*.41-.32,.24,KZ+.125), (KX+s*.41+.32,.88,KZ+.125), .030), cap((KX+s*.41-.32,1.66,KZ+.125), (KX+s*.41+.32,1.02,KZ+.125), .030)], CR, 'trim', res=.3)
W.window(KX, 2.72, KZ, .72, .66, glow=True); W.sign('Kho Trang Trại', (KX, 2.12, KZ+.16), 1.5, .28, bg=BL); W.window(KX-1.42, 1.25, KZ, .62, .72, glow=True); W.window(KX+1.42, 1.25, KZ, .62, .72, glow=True); W.flowerbox(KX-1.42, .74, KZ+.14, .8); W.flowerbox(KX+1.42, .74, KZ+.14, .8)
W.paving(-2.9, 3.4, -4.6, -.95, 'paving', '#f2dcc0')
# chuồng bò rào kín
BX, BZ = -3.45, -2.30
W.room(BX, BZ, w=2.3, d=1.5, h=1.55, wall=('clapboard', '#ffe8b8'), floor=('dirt', '#ffffff'), roof=('tiles', '#5c9cc0'), rtype='shed', posts=CR, oh=.18, side=False); W.box((BX+1.13,.42,BZ-.75), (.06,.07,1.4), TE, 'trim'); W.box((BX+1.13,.20,BZ-.75), (.06,.07,1.4), TE, 'trim'); W.block(BX+1.13, BZ-.75, .06, .75); bo(BX+.02, BZ-.55, -28); kienrom(BX-.80, BZ-1.15, .05, w=.5)
vanrao(BX-1.05, BX+1.05, BZ+.03, '#ffeabc', h=.52, seed=9); W.box((BX,.50,BZ-.01), (2.2,.07,.05), TE, 'trim'); W.box((BX,.20,BZ-.01), (2.2,.07,.05), TE, 'trim'); W.block(BX, BZ, 1.15, .12)
# tháp nước
NX, NZ = 3.85, -4.1
W.add([cap((NX+sx*.62,0,NZ+sz*.5), (NX+sx*.44,1.95,NZ+sz*.36), .055) for sx in (-1,1) for sz in (-1,1)]+[cap((NX+s*.60,.35,NZ+.48), (NX-s*.46,1.75,NZ+.38), .026) for s in (-1,1)], GO, 'wood', res=.4); W.cyl((NX,1.95,NZ), .74, .07, '#c89468', prof='wood')
W.add([cyl((NX,2.02,NZ), (NX,2.98,NZ), .64, .60, n=24)], lambda P, n: mix('#5c9cc4', '#a4d0e4', ss(np.sin(np.arctan2(P[:,2]-NZ, P[:,0]-NX)*16), -.2, .9)*.6), 'wood', res=.8); W.add([ring((NX,y,NZ), .635, .020, axis='y', n=24) for y in (2.2,2.78)], YE, res=.4); W.cyl((NX,2.96,NZ), .74, .48, CO, r2=.04, prof='roof'); W.ball((NX,3.48,NZ), .06, YE)
W.add(tube([(NX-.30,1.98,NZ+.40), (NX-.32,1.2,NZ+.62), (NX-.32,.72,NZ+.66), (NX-.32,.66,NZ+.80)], .035), '#8aa0b8', 'trim', res=.35); W.block(NX, NZ, .72, .58); brl(W, NX-.32, NZ+1.02, .23, .42, '#4a88b4'); W.block(NX-.32, NZ+1.02, .25)
# cột treo đèn, dây đèn, bàn đồ nghề
cot(-2.02, -2.55, 2.35); cot(2.45, -2.55, 2.35); day((-2.02,2.33,-2.55), (KX,2.95,KZ+.30), 5, .28, .06); day((KX,2.95,KZ+.30), (2.45,2.33,-2.55), 5, .28, .06); day((2.45,2.33,-2.55), (NX-.5,2.35,NZ+.62), 3, .12, .055) if 0 else None
W.add([cap((2.45,1.92,-2.55), (2.02,2.02,-2.50), .022), cap((2.45,1.66,-2.55), (2.16,1.96,-2.52), .016)], '#4a7c94', 'trim', res=.35); W.mark('mocden', 2.04, 1.97, -2.50)
W.table(-1.62, -3.35, 1.1, .5, .52, id='bannghe', col='#e8b884', leg='#4a88a6'); W.box((-1.92,.60,-3.35), (.38,.17,.24), CO, 'trim'); W.add(tube([(-2.05,.68,-3.35), (-2.04,.80,-3.35), (-1.80,.80,-3.35), (-1.79,.68,-3.35)], .016), '#8aa0b8', res=.35)
W.add([cap((-1.55,.545,-3.22), (-1.28,.545,-3.30), .016)], '#d8a070', res=.35); W.add([box((-1.27,.560,-3.30), .035,.030,.075,.010)], '#7c90a8', res=.35); W.add([cyl((-1.30,.52,-3.50), (-1.30,.64,-3.50), .062)], TE, res=.4); W.add([cyl((-1.30,.635,-3.50), (-1.30,.645,-3.50), .054)], YE, res=.35)
canh(2.95, -1.75, .42); canh(3.25, -1.95, .36); W.crate(-4.95, -1.75, .40, col='#e0b07c', yaw=8); W.block(-4.95, -1.75, .24); W.add([ell((-4.95+.09*a,.44,-1.75+.08*b), .075,.065,.075) for a, b in ((-1,-1),(1,-1),(0,0),(-1,1),(1,1))], '#7cc45c', res=.36); W.sack(1.70, -3.45, .36); W.sack(2.02, -3.62, .32, '#f0dcc0'); W.block(1.85, -3.5, .4, .25)
W.tree(-5.9, -3.9, 1.2, 'pine'); W.tree(-2.6, -6.4, 1.15, 'pine'); W.tree(6.0, -3.9, 1.0); W.tree(2.9, -7.0, 1.2); W.tree(5.6, -6.2, 1.25, 'pine'); vanrao(4.9, 7.0, -2.6, seed=21); W.box((5.95,.55,-2.64), (2.1,.07,.04), TE, 'trim'); W.block(5.95, -2.6, 1.05, .08); vanrao(-7.0, -5.0, -2.9, seed=22); W.box((-6.0,.55,-2.94), (2.0,.07,.04), TE, 'trim'); W.block(-6.0, -2.9, 1.0, .08)
pt(W, -2.45, -1.85, .16, .26, '#4a88b4', fl='#ffd85a'); pt(W, 4.35, -1.55, .2, .3, TE, fl='#f58ab0'); shr(W, -5.4, -1.5, .44, fl='#b8d4fa'); shr(W, 5.6, -1.6, .44, fl='#fff0b0')
# ═════ c · góc sân kho: nhà kính ươm cây, giàn đèn, cây sồi có xích đu
W.zone('c'); GX = 1.05
gia_sach(W, GX, -1.55, wood_=('#c8986c', '#946a54'), kieu='tre')
W.paving(-3.6, 3.7, -2.5, -.95, 'paving', '#f2dcc0')
KX, KZ, KW, KD, KH = -2.35, -3.0, 2.9, 1.7, 1.55      # nhà kính mở mặt trước
for y0, y1, z0, z1, c in ((0,KH,KZ-KD,KZ-KD,'#a8dce8'),): W.mesh([(KX-KW/2,y0,z0),(KX+KW/2,y0,z0),(KX+KW/2,y1,z1),(KX-KW/2,y1,z1)], [(0,1,2,3)], lambda P, n: mix('#8cd0dc', '#d8f4f4', ss(P[:,1], .2, 1.6)), 'trim', flip_to=(0,0,1))
for s in (-1, 1):
    xx = KX+s*KW/2; W.mesh([(xx,0,KZ-KD),(xx,0,KZ),(xx,KH,KZ),(xx,KH,KZ-KD),(xx,KH+.75,KZ-KD/2)], [(0,1,2,3),(3,2,4)], '#b4e4ec', 'trim', flip_to=(-s,0,0)); W.mesh([(xx+s*.02,0,KZ-KD),(xx+s*.02,0,KZ),(xx+s*.02,KH,KZ),(xx+s*.02,KH,KZ-KD),(xx+s*.02,KH+.75,KZ-KD/2)], [(0,1,2,3),(3,2,4)], '#8cccd8', 'trim', flip_to=(s,0,0))
W.mesh([(KX-KW/2-.12,KH-.06,KZ+.14),(KX+KW/2+.12,KH-.06,KZ+.14),(KX+KW/2+.12,KH+.75,KZ-KD/2),(KX-KW/2-.12,KH+.75,KZ-KD/2)], [(0,1,2,3)], lambda P, n: mix('#7cc4d8', '#c8ecf4', ss(np.sin(P[:,0]*3+P[:,1]*5), -.6, .9)), 'roofo', flip_to=(0,1,1))
W.add([cap((KX-KW/2-.12+(KW+.24)*k/6,KH-.05,KZ+.15), (KX-KW/2-.12+(KW+.24)*k/6,KH+.77,KZ-KD/2+.01), .024) for k in range(7)]+[cap((KX-KW/2-.14,y,z), (KX+KW/2+.14,y,z), .030) for y, z in ((KH-.05,KZ+.15),(KH+.36,KZ-.35),(KH+.77,KZ-KD/2+.01))], CR, 'trim', res=.35)
W.add([cap((KX+s*KW/2,0,KZ), (KX+s*KW/2,KH,KZ), .045) for s in (-1,1)]+[cap((KX-KW/2+KW*k/5,.0,KZ-KD+.02), (KX-KW/2+KW*k/5,KH,KZ-KD+.02), .022) for k in range(1,5)]+[cap((KX-KW/2,y,KZ-KD+.02), (KX+KW/2,y,KZ-KD+.02), .022) for y in (.55,1.05)], CR, 'trim', res=.35)
for q, (y, zz, dd) in enumerate(((.36, KZ-.42, .40), (.72, KZ-1.02, .40))):
    W.box((KX,y,zz), (KW-.4,.05,dd), '#e0b07c', 'wood'); W.add([cap((KX+s*(KW/2-.30),0,zz), (KX+s*(KW/2-.30),y,zz), .032) for s in (-1,0,1)], BR, 'wood', res=.35)
    for k in range(5): pt(W, KX-KW/2+.45+.50*k, zz, .115, .17, (CO,'#4a88b4','#f2a85c',TE,'#e88aa8')[(k+q*2) % 5], fl=(None,'#f58ab0','#ffd85a',None,'#b8d4fa')[(k*2+q) % 5], y=y+.025)
W.block(KX, KZ-KD/2, KW/2+.08, KD/2+.05); W.clear(KX-KW/2-.1, KX+KW/2+.1, KZ-KD-.1, KZ+.2); day((KX-KW/2+.1,1.42,KZ-.12), (KX+KW/2-.1,1.42,KZ-.12), 6, .06, .045)
cot(-.55, -2.75, 2.5); cot(3.55, -2.75, 2.5); day((-.55,2.48,-2.75), (3.55,2.48,-2.75), 9, .26, .065); cot(-4.75, -2.35, 2.4) ; day((-4.75,2.38,-2.35), (-.55,2.48,-2.75), 8, .20, .06)
OX, OZ = 4.95, -3.7      # cây sồi có xích đu
W.add([cap((OX,-.1,OZ), (OX-.05,1.7,OZ), .24,.15), cap((OX-.05,1.65,OZ), (OX-1.25,2.12,OZ+.25), .10,.055), cap((OX-.05,1.6,OZ), (OX+.85,2.3,OZ), .10,.05)], lambda P, n: mix('#8a7068', '#c4a890', ss(n[:,0]*-.5+n[:,2]*.5, -.3, .8)), 'wood', res=.5)
for dx, dy, q in ((-.95,2.75,.62), (.0,3.1,.78), (.95,2.7,.66)): W.trees.append((W.x0+OX+dx, W.h(W.x0+OX, OZ)+dy-2.15*q*.9, OZ-.05, q*.9))
W.add([cap((OX-1.12+s*.2,2.06,OZ+.24), (OX-1.12+s*.2,.46,OZ+.30), .012) for s in (-1,1)], '#f0dcb0', res=.3); W.box((OX-1.12,.45,OZ+.30), (.54,.045,.22), CO, 'wood'); W.block(OX, OZ, .28); W.block(OX-1.12, OZ+.3, .3, .16)
kienrom(-3.95, -1.50, yaw=12); kienrom(-3.55, -2.10, yaw=-10); W.block(-3.95, -1.5, .34, .25); W.block(-3.55, -2.1, .34, .25); W.add([cyl((3.95+.20*(k%3)-(.10 if k > 2 else 0),.10+.17*(k//3),-1.62), (3.95+.20*(k%3)-(.10 if k > 2 else 0),.10+.17*(k//3),-1.12), .098, n=10) for k in range(5)], lambda P, n: mix('#a87858', '#f0c890', ss(n[:,2], .6, .9)), 'wood', res=.4) if 0 else None
W.house(1.9, -6.6, w=3.4, d=2.6, wh=2.0, rh=3.6, axis='z', wall=('clapboard', '#ffe6bc'), roof=('shingle', '#e88468')); W.window(1.9, 2.55, -6.6, .55, .5, glow=True); W.window(1.1, 1.15, -6.6, .65, .75, shutters=TE, glow=True); W.window(2.7, 1.15, -6.6, .65, .75, shutters=TE, glow=True)
W.tree(-5.8, -4.2, 1.1); W.tree(-4.2, -6.4, 1.25, 'pine'); W.tree(6.9, -4.6, 1.2, 'pine'); W.tree(-.6, -5.8, 1.0, 'pine'); vanrao(5.6, 7.4, -2.6, seed=31); W.box((6.5,.55,-2.64), (1.8,.07,.04), TE, 'trim'); W.block(6.5, -2.6, .9, .08)
pt(W, 4.1, -1.05, .2, .3, '#4a88b4', fl='#ffd85a'); shr(W, -5.2, -1.4, .44, fl='#b8d4fa'); shr(W, 5.5, -1.35, .45, fl='#f8c0d0')
W.zone('all', 0); forest_dry(W, .85, kinds=('round','pine')); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
