# Chương 15 · Ba Chú Gấu Dẻo.  a: rừng sồi thu, tổ ong treo, ghế khúc gỗ (x -12) · b: nhà gấu trong một thân cây khổng lồ nằm ngang, bổ dọc, rêu nấm trên lưng (x 0) · c: bờ suối cạn, cầu đá, bụi dâu, bàn dài dưới đèn lồng (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
W = World('/home/user/book/ch15', zones=dict(a=-12, b=0, c=12), theme='autumn', seed=1515, path='stones', theme_over=dict(leaf=['#d08868','#ea9e64','#f8c070','#ffe49e'], bark=['#7e7488','#a08c8c','#c8ac98'], ground=['#b0c888','#c8d89c','#98bc84'], far=['#a4c48c','#c4d4a0'], edge='#d8d0a0', grass=['#e4ecb4','#bcd890','#90c08c','#6ca07c'], density=.6))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, PK, WD, HO = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#e2b886', '#f0a83c'
R_ = np.random.default_rng(15); ngau = lambda a, b, n: [R_.uniform(a, b) for _ in range(n)]
vo_ = lambda P, n: mix('#7e6056', '#b48e70', ss(nz3(P*np.array([.35,1,1]), 5, 3, 2)+n[:,1]*.4, -.5, .9))
reu = lambda P, n: mix('#4e9450', '#b4d864', ss(n[:,1]+nz3(P, 5, 5, 2)*.5, -.3, 1.0))
def quad(p0, p1, y0, y1, col, prof='architecture', tex='plaster', to=(0,0,1), **k): W.mesh([(p0[0],y0,p0[1]),(p1[0],y0,p1[1]),(p1[0],y1,p1[1]),(p0[0],y1,p0[1])], [(0,1,2,3)], col, prof, tex, flip_to=to, **k)
def nam(x, z, s=1.0, c='#e8705c', y=None):      # nấm mũ đỏ chấm kem
    y = W.h(W.x0+x, z) if y is None else y; W.add(lathe([(.045*s,0),(.032*s,.10*s),(.030*s,.15*s),(0,.16*s)], (x,y,z), n=9), CR, res=.8); W.add(lathe(curve([(0,.125*s),(.085*s,.125*s),(.100*s,.150*s),(.070*s,.205*s),(0,.225*s)],2), (x,y,z), n=13), lambda P, n: mix(c, '#ffc0a8', ss(n[:,1], .2, 1.1)), res=.8)
    dots(W, [(x+.070*s*math.sin(a), y+.188*s, z+.070*s*math.cos(a)) for a in (.2,1.4,-1.0,3.0)]+[(x,y+.224*s,z+.02*s)], .014*s, CR)
def toong(x, y, z, s=1.0, day=.4):      # tổ ong treo: chồng vành rơm
    pf = [(0,0),(.10,.01),(.155,.06),(.150,.085),(.195,.12),(.190,.155),(.200,.19),(.190,.225),(.165,.26),(.155,.29),(.105,.335),(.09,.355),(0,.37)]
    W.add(lathe([(r*s,h*s) for r, h in pf], (x,y,z), n=15), lambda P, n: mix('#d89038', '#ffdc80', ss(n[:,1]*.5+n[:,2]*.6, -.4, .9)), res=1); W.add([ell((x,y+.135*s,z+.180*s), .042*s,.048*s,.022*s)], '#6e4c40', res=.45); W.add([ell((x+.06*s,y+.055*s,z+.150*s), .026*s,.050*s,.018*s)], '#ffb83c', res=.4); W.add(cap((x,y+.36*s,z),(x,y+.36*s+day,z),.010), '#a87c54', res=.3)
def ong(x, y, z, s=1.0, yaw=1):
    W.add([ell((x,y,z), .040*s,.030*s,.030*s)], lambda P, n: np.where((np.sin((P[:,0]-x)*130/s) > .1)[:,None], hexrgb('#ffcc48'), hexrgb('#5c4848')), res=.5); W.add([ell((x-.005,y+.034*s,z+q*.014), .016*s,.026*s,.006,(0,0,q*14)) for q in (-1,1)], '#f2fafc', res=.3)
def goc(x, z, r=.17, h=.30, chan=True):      # gốc cây làm ghế, mặt có vân
    y = W._floor(x, z); W.add(cyl((x,y,z),(x,y+h,z),r*1.06,r,n=16), vo_, 'wood', res=1); W.add(cyl((x,y+h-.004,z),(x,y+h+.004,z),r*.93,n=18), lambda P, n: mix('#f4d8a8', '#dca870', (np.sin(np.hypot(P[:,0]-x,P[:,2]-z)*150) > .2)*.6), res=1)
    if chan: W.block(x, z, r)
def lakho(x0, x1, z0, z1, n, y=.012):      # lá thu rơi: phiến lá bốn cạnh
    cs = ('#f0a040','#e8784c','#f8cc60','#d88848')
    for i in range(4):
        V_, F_ = [], []
        for _ in range(n//4):
            x, z, a, s = R_.uniform(x0,x1), R_.uniform(z0,z1), R_.uniform(0,6.28), R_.uniform(.035,.062); h = (W.h(W.x0+x, z) if y is None else y)+R_.uniform(.004,.02); k = len(V_)
            V_ += [(x+math.cos(a+q)*s*(1 if j%2==0 else .55), h+.010*(j==2), z+math.sin(a+q)*s*(1 if j%2==0 else .55)) for j, q in enumerate((0,1.57,3.14,4.71))]; F_.append((k,k+1,k+2,k+3))
        W.mesh(V_, F_, cs[i], 'prop', flip_to=(0,1,0))
def chau2(x, z, r=.18, h=.28, c=BL, fl=None): pt(W, x, z, r, h, c, fl)
def caythu(x, z, s, k='round'): W.tree(x, z, s, k)

# ═════ a · rừng sồi
W.zone('a')
for x, z, s in ((-5.6,-4.4,1.25),(4.4,-5.4,1.3),(5.9,-6.8,1.45),(-7.0,-3.0,1.05),(2.9,-8.6,1.4)): caythu(x, z, s)
for x, z, s in ((4.9,-3.3,1.0),(-4.4,-7.4,1.25)): caythu(x, z, s, 'birch')
W.water(-2.6, 1.3, -6.0, -4.3, -.10); W.block(1.60, -2.35, .40)      # chân cây sồi rung (đồ riêng)
# cành khô ngang treo tổ ong, giữa hai cọc cây bạch dương
for x in (-3.95,-2.15): W.cyl((x,0,-2.75), .075, 2.05, '#f4ead8', r2=.055, prof='wood', res=.6); W.add([box((x+.01,h,-2.68), .035,.012,.012,.004) for h in (.4,.75,1.15,1.6)], '#7c6a68', res=.3); W.block(x, -2.75, .10)
W.add(cap((-4.25,1.92,-2.75),(-1.85,2.02,-2.75),.050,.042), vo_, 'wood', res=.6); W.add([ell((x,2.02+.05*(i%2),-2.74), .20,.13,.15) for i, x in enumerate((-4.2,-3.7,-2.4,-1.95))], lambda P, n: mix('#e08840','#ffd468',ss(n[:,1],-.4,.9)), 'foliage', res=.35)
[cyp(W, x, z, s) for x, z, s in ((-3.1,-6.7,1.15),(-1.6,-7.4,1.35),(2.6,-6.9,1.2),(3.6,-4.3,.9),(-6.4,-5.2,1.1),(6.6,-4.6,1.1))]; toong(-3.45, 1.15, -2.72, 1.15, .36); toong(-2.72, 1.30, -2.74, .95, .30)
for x, y, z in ((-3.05,1.48,-2.35),(-3.75,1.05,-2.30),(-2.35,1.12,-2.35),(-2.95,.92,-2.2)): ong(x, y, z, 1.15)
W.sign('Rừng gấu', (-4.32, .98, -1.62), .92, .26, bg='#3f8fa8', post=True); W.block(-4.32, -1.62, .50, .10)
goc(-.95, -1.50, .30, .42)      # gốc cây to kê cuốn vở
W.mark('gocvo', -.95, .424, -1.50)
goc(-3.30, -1.20, .19, .30); goc(2.72, -1.05, .19, .28); goc(3.5, -1.75, .17, .26)
khuc = lambda x, z, L=1.4, yaw=0: (W.add([cap((x-L/2*math.cos(math.radians(yaw)),.15,z+L/2*math.sin(math.radians(yaw))),(x+L/2*math.cos(math.radians(yaw)),.15,z-L/2*math.sin(math.radians(yaw))),.155)], vo_, 'wood', res=.7), W.add([ell((x+q,.29,z), .22,.05,.12) for q in (-.35,.2)], reu, 'foliage', res=.35), W.block(x, z, L/2, .16))
khuc(5.75, -2.0, 1.2, 12); khuc(4.35, -.95, 1.1, -14)
for x, z, s, c in ((-2.1,-1.0,1.0,'#e8705c'),(-1.88,-1.12,.7,'#f0a050'),(3.85,-1.5,1.0,'#e8705c'),(.55,-3.0,1.1,'#f0a050'),(-5.75,-1.2,1.0,'#e8705c'),(5.3,-1.4,.9,'#e8705c'),(-5.1,-1.4,.7,'#f0a050')): nam(x, z, s, c)
for x, z, s, f in ((-5.1,-2.9,.5,None),(-1.1,-3.1,.45,'#f8a0a0'),(.2,-3.6,.5,None),(2.9,-3.1,.5,'#ffe08a'),(4.2,-2.2,.42,None),(-6.6,-1.7,.5,'#f8a0a0'),(5.7,-2.3,.5,'#ffe08a')): shr(W, x, z, s, f, c=('#c8703c','#f8c860') if f is None else ('#4f9454','#b8dc6c'))
W.rock(-1.75, -2.2, .30); W.rock(4.95, -3.6, .45); W.rock(-5.9, -.9, .22); duong = [(-2.9,-3.6),(3.5,-2.6),(-.2,-2.6)]
for x, z in duong: W.add([ell((x+.14*math.cos(a),W.h(W.x0+x,z)+.10,z+.10*math.sin(a)), .15,.045,.05,(0,-math.degrees(a),28)) for a in np.linspace(0,6.283,7)[:-1]], lambda P, n: mix('#4a8c50','#b4d868',ss(n[:,1],-.2,.9)), 'foliage', res=.35)
W.clear(-.75, 1.95, -1.75, -.65); lakho(-5.8, 5.8, -3.0, -.15, 130, None); lakho(-5.8, 5.8, .1, 1.0, 46, .03)
W.fence(5.4, -2.9, 7.3, -2.9, 'log')
# ═════ b · nhà gấu: thân cây khổng lồ bổ dọc
W.zone('b')
X0, X1, ZB = -4.45, 4.55, -3.10; DX, DW, DH, DV = 3.05, .87, 1.06, .74      # cửa: tâm, nửa rộng, cao thẳng, cao vòm
W.paving(X0, X1, ZB+.02, -.06, 'deck', '#f8e6c8'); W.add([ell((x,.0,-.05), .30,.055,.07) for x in np.arange(X0+.25, X1, .56)], '#c8a078', 'wood', res=.4)
cong = [(.0,ZB),(1.0,ZB-.02),(1.60,ZB+.06),(1.98,ZB+.26),(2.24,ZB+.58),(2.36,ZB+.98)]      # mặt trong cong dần ra trước
MT = ['#fbecca','#f8e4bc','#fdf0d4']
xs = sorted(set([round(x,3) for x in np.linspace(X0, X1, 31)]+[round(DX-DW,3), round(DX+DW,3)]+[round(DX+DW*math.sin(a),3) for a in np.linspace(-1.35,1.35,9)]))
cua_ = lambda x: 0 if abs(x-DX) >= DW-1e-3 else DH+DV*math.sqrt(max(0, 1-((x-DX)/DW)**2))
for i, (a, b) in enumerate(zip(xs[:-1], xs[1:])):
    if b-a < .004: continue
    m = (a+b)/2; tc = abs(m-DX) < DW
    if tc: W.mesh([(a,cua_(a) or DH,ZB),(b,cua_(b) or DH,ZB),(b,1.98,ZB+.26),(a,1.98,ZB+.26)], [(0,1,2,3)], ['#fbe8c0','#f8e0b0','#fdedcc'][i%3], 'distant', None, flip_to=(0,0,1), bake=False)
    for (y0,z0),(y1,z1) in zip(cong[:-1], cong[1:]):
        if tc and y1 < 2.0: continue
        hi = y0 > 1.5; W.mesh([(a,y0,z0),(b,y0,z0),(b,y1,z1),(a,y1,z1)], [(0,1,2,3)], ['#cfe8ec','#c2e0e8','#dcf0f0'][i%3] if hi else MT[i%3], 'distant' if hi else 'architecture', None if hi else 'plaster', flip_to=(0,-.2,1), bake=not hi)
    if not tc: W.block(m, ZB-.06, (b-a)/2+.01, .08)
# vân gỗ dọc thân trên tường (đường mảnh lượn sóng), nẹp chân tường
for k, y in enumerate((.50,.88,1.42)): W.add(tube([(x, y+.035*math.sin(x*2.1+k*1.7), ZB+.012+(.05 if y > 1.6 else 0)) for x in np.linspace(X0+.1, DX-DW-.2, 10)], .007), '#e8c48c', 'trim', res=.3)
W.box(((X0+DX-DW)/2,.07,ZB+.03), (DX-DW-X0,.14,.05), '#c8946a', 'trim')
# vành cửa
kh = [(DX-DW-.05,.0),(DX-DW-.05,DH)]+[(DX+(DW+.05)*math.sin(a), DH+(DV+.05)*math.cos(a)) for a in np.linspace(-1.45,1.45,13)]+[(DX+DW+.05,DH),(DX+DW+.05,0)]
W.add(tube([(x,y,ZB+.05) for x, y in kh], .075), '#c08c60', 'wood', res=.55); W.box((DX,.018,ZB-.12), (DW*2+.1,.036,.36), WD, 'wood')
# vỏ cây bên ngoài, rêu, nấm, cành gãy làm ống khói
ngoai = [(2.34,ZB+1.02),(2.52,ZB+.72),(2.58,ZB+.34),(2.50,ZB-.10),(2.20,ZB-.50),(1.6,ZB-.80)]
nx = np.linspace(X0-.12, X1+.12, 15)
for (y0,z0),(y1,z1) in zip(ngoai[:-1], ngoai[1:]):
    for a, b in zip(nx[:-1], nx[1:]):
        w = lambda x: .06*math.sin(x*1.7)+.03*math.sin(x*4.1)
        W.mesh([(a,y0+w(a),z0),(b,y0+w(b),z0),(b,y1+w(b),z1),(a,y1+w(a),z1)], [(0,1,2,3)], '#a07e66' if int(a*3)%2 else '#94725c', 'architecture', 'bark' if False else 'plaster', flip_to=(0,1,.2), smooth_=True)
W.add([ell((x,2.46+.06*math.sin(x*1.7)+.03*(i%2),ZB+.86-.18*(i%3)), .36,.115,.24) for i, x in enumerate(np.linspace(X0+.15, X1-.15, 17))], reu, 'foliage', res=.34)
W.add([cap((x,2.44,ZB+1.04),(x+.02,2.44-l,ZB+1.08),.032,.010) for x, l in zip(np.linspace(X0+.3,X1-.3,24), ngau(.08,.26,24))], reu, 'foliage', res=.3)
for x, s, c in ((-3.7,1.5,'#e8705c'),(-1.0,1.7,'#e8705c'),(-.68,1.1,'#f0a050'),(1.55,1.4,'#f0a050'),(4.0,1.5,'#e8705c')): nam(x, ZB+.72, s, c, 2.52+.06*math.sin(x*1.7))
W.add(cap((-2.75,2.62,ZB+.22),(-2.95,3.10,ZB+.18),.24,.185), vo_, 'wood', res=.7); W.cyl((-2.955,3.08,ZB+.18), .150, .03, '#6a5448', res=.6); W.add(cap((-2.85,2.72,ZB+.24),(-2.42,3.0,ZB+.30),.07,.045), vo_, 'wood', res=.5); W.add([ell((-2.36,3.05,ZB+.30), .13,.09,.10)], lambda P, n: mix('#e08840','#ffd468',ss(n[:,1],-.4,.9)), 'foliage', res=.4)
# hai đầu thân cây: mặt cắt có vòng tuổi
for s, x in ((-1,X0),(1,X1)):
    V_ = [(x,0,ZB-.02)]+[(x,y,z) for y, z in cong]+[(x,1.95,ZB+1.10),(x,1.45,ZB+1.20),(x,.80,ZB+1.28),(x,0,ZB+1.36)]
    W.mesh(V_, [tuple(range(len(V_)))], '#f4dcb0', 'architecture', 'plaster', flip_to=(-s,0,0)); W.block(x, ZB+.65, .08, .70)
    W.add(tube([(x,0,ZB+1.38),(x,.80,ZB+1.31),(x,1.45,ZB+1.23),(x,1.95,ZB+1.13),(x,2.36,ZB+1.02)], .115), vo_, 'wood', res=.6)
    for r in (.40,.78): W.add(tube([(x-s*.012,1.05+r*.95*math.sin(a),ZB+.55+r*.55*math.cos(a)) for a in np.linspace(0,6.283,11)], .011), '#d8a468', 'trim', res=.3)
W.add([cap((X0-.2,.02,ZB+1.2),(X0-.75,-.05,ZB+1.55),.14,.05), cap((X1+.2,.02,ZB+1.2),(X1+.75,-.05,ZB+1.5),.14,.05)], vo_, 'wood', res=.5)
# cửa sổ tròn
def cuaso(cx, cy, r):
    W.add([cyl((cx,cy,ZB+.0),(cx,cy,ZB+.028),r,n=26)], '#a8dcec', 'trim', res=.9); W.add([ell((cx+r*.2,cy-r*.55,ZB+.03), r*.62,r*.30,.006), ell((cx-r*.42,cy-r*.50,ZB+.03), r*.42,r*.30,.006)], '#f0b060', res=.4); W.add([ring((cx,cy,ZB+.035), r+.02, .045, 'z', 22)], '#b88058', res=.4); W.box((cx,cy,ZB+.045), (.035,r*2,.03), '#f4dcb0', 'trim'); W.box((cx,cy,ZB+.045), (r*2,.035,.03), '#f4dcb0', 'trim')
cuaso(-1.72, 1.20, .30); cuaso(1.42, 1.24, .26)
# bếp lò đất tròn, nồi cháo sôi
KX = -3.55; W.add(lathe(curve([(0,0),(.50,0),(.54,.20),(.50,.46),(.44,.56),(0,.58)],3), (KX,0,-2.45), n=22), lambda P, n: mix('#d89078','#f8ccb0',ss(n[:,1]*.5+n[:,2]*.6-n[:,0]*.2,-.4,.9)), 'stone', res=1); W.add([ell((KX,.24,-1.94), .17,.15,.05)], '#6a4c4c', res=.6); W.add([ell((KX,.21,-1.915), .125,.095,.03)], '#ffb45c', res=.6); W.add([ell((KX,.21,-1.90), .12,.09,.03)], '#ffc87a', 'glow', res=.6, bake=False); W.block(KX, -2.45, .55)
W.add(lathe([(0,0),(.24,0),(.30,.06),(.31,.28),(.335,.29),(.335,.32),(.285,.32),(.285,.27),(0,.27)], (KX,.57,-2.45), n=26), lambda P, n: np.where(((np.hypot(P[:,0]-KX,P[:,2]+2.45) < .29) & (P[:,1] > .82))[:,None], hexrgb('#fff0cc'), mix('#4a88a0','#8cc4d4',ss(n[:,2]*.7+n[:,1]*.3,-.3,.9))), res=1); W.add([ell((KX+x,.852,-2.45+z), r,.018,r) for x, z, r in ((.08,.10,.05),(-.10,.03,.04),(.02,-.10,.045))], '#fff8e4', res=.4)
W.mark('chao', KX, .92, -2.45); W.add([cyl((KX-.30,.50,-2.80),(KX-.30,2.15,-2.74),.085,.085,n=12), cyl((KX-.30,1.55,-2.78),(KX-.30,1.62,-2.78),.105,n=12)], '#e0a88c', res=.7)
W.add([box((KX+.92,.24,-2.72), .24,.24,.26,.02)], '#6cb0b4', 'wood', res=.5); W.box((KX+.92,.50,-2.70), (.56,.04,.60), CR, 'trim'); W.block(KX+.92, -2.72, .27, .28)
for i, (dx, c) in enumerate(((-.13,'#f0b84c'),(.03,'#e88a6c'),(.17,'#f0b84c'))): W.add(lathe([(.050,0),(.068,.05),(.062,.12),(.040,.145),(0,.15)], (KX+.92+dx,.52,-2.74), n=10), c, res=.8); W.cyl((KX+.92+dx,.665,-2.74), .046, .022, '#fff2dc', res=.6)
# kệ hũ mật, tranh gia đình gấu, ba cái móc khăn, ba cái mũ rơm: cỡ to, vừa, bé
def huMat(x, y, z, s=1.0): W.add(lathe([(.055*s,0),(.085*s,.06*s),(.080*s,.14*s),(.055*s,.17*s),(.064*s,.19*s),(0,.19*s)], (x,y,z), n=12), lambda P, n: mix('#e89c34','#ffd878',ss(n[:,2]*.6-n[:,0]*.4,-.2,.9)), res=.9); W.box((x,y+.095*s,z+.080*s), (.075*s,.055*s,.012), CR, 'trim')
W.box((-.55,1.62,ZB+.17), (1.05,.05,.24), WD, 'wood'); [W.add(cap((x,1.60,ZB+.06),(x,1.50,ZB+.03),.018), '#b88058', res=.3) for x in (-.95,-.15)]
for x, s in ((-.93,1.0),(-.72,.8),(-.50,1.1),(-.28,.85),(-.10,.7)): huMat(x, 1.645, ZB+.17, s)
def mat(x, y, r, c, z):      # chân dung gấu nhỏ trong tranh
    W.add([ell((x,y,z), r,r*.9,.008)]+[ell((x+s*r*.75,y+r*.72,z-.002), r*.36,r*.36,.007) for s in (-1,1)], c, res=.45); W.add([ell((x,y-r*.30,z+.006), r*.48,r*.36,.006)], '#fbecd0', res=.4); W.add([ell((x,y-r*.14,z+.011), r*.18,r*.12,.005)]+[ell((x+s*r*.36,y+r*.18,z+.006), r*.10,r*.13,.005) for s in (-1,1)], '#4a3640', res=.3)
W.box((.47,1.28,ZB+.035), (.86,.60,.045), '#c08050', 'trim'); W.box((.47,1.28,ZB+.06), (.76,.50,.02), '#cfe8ea', 'trim'); mat(.27,1.32,.135,'#b28261',ZB+.082); mat(.62,1.29,.115,'#c8966c',ZB+.084); mat(.46,1.15,.080,'#dcae7c',ZB+.094)
W.box((.42,.86,ZB+.035), (1.25,.06,.05), '#c08050', 'trim')
for x, s, c in ((-.02,1.0,TE),(.42,.82,CO),(.80,.58,YE)): W.add(ball((x,.86,ZB+.075), .022), CR, res=.4); W.add([cap((x-.03*s,.83,ZB+.075),(x-.055*s,.83-.30*s,ZB+.075),.022,.045*s), cap((x+.03*s,.83,ZB+.075),(x+.04*s,.83-.25*s,ZB+.08),.022,.040*s)], c, res=.45)
hexlines(W, [(-2.62+dx,1.45+dy) for dx, dy in ((0,0),(.17,.10),(.17,-.10),(0,.20))], .095, .014, HO, ZB+.02)
W.table(2.0, -2.86, .50, .30, .50, col=CR); vaseL(W, 2.02, .50, -2.86, '#7ab8c8', '#f0a050', 1.1)
W.rug(-.35, -.78, 3.2, 1.25, '#f0a48c', '#fff2dc', '#6cb0b4'); W.rug(3.05, -2.35, 1.35, .9, '#6cb0b4', '#fff2dc', '#f0b84c')
lampL(W, -.85, 2.30, -2.15, '#f0a03c', .30); lampL(W, 1.65, 2.30, -2.15, '#f0a03c', .26)
TX = -.45; W.block(TX, -1.25, 2.10, .43)      # cái bàn dài (đồ riêng)
goc(.87, -2.10, .20, .288); W.obs.pop(); goc(.25, -2.12, .19, .12); W.obs.pop(); goc(1.92, -1.82, .19, .16); W.obs.pop()
W.deck(.07, .43, -2.30, -1.94, .12); W.deck(1.74, 2.10, -2.0, -1.64, .16)
chau2(-4.05, -.62, .20, .32, BL, '#ffd85a'); chau2(4.18, -.90, .20, .30, '#f0a878', '#f29eb6')
W.crate(-4.02, -1.40, .40); W.add([ell((-4.02+.10*math.cos(a),.44,-1.40+.10*math.sin(a)), .075,.070,.075) for a in (0,1.6,3.2,4.7)], '#e87850', res=.45)
wbasket(W, 1.72, -2.82, .17, .20, '#d8a868', '#f0a040')
# sau nhà và hai bên
for x, z, s in ((-5.9,-4.3,1.2),(5.9,-4.6,1.2),(1.2,-8.8,1.3),(5.0,-8.6,1.3),(-6.4,-7.4,1.3)): caythu(x, z, s)
caythu(2.35, -6.2, 1.15, 'birch'); caythu(4.35, -6.4, 1.1, 'birch')
W.paving(DX-.8, DX+.8, -4.9, ZB-.28, 'paving', '#f0e4d0'); chau2(DX-1.22, -3.72, .16, .26, BL, '#ffd85a'); chau2(DX+1.24, -3.72, .16, .26, BL, '#f29eb6')
for x, z, s, f in ((-5.2,-1.9,.5,'#f8a0a0'),(5.4,-1.9,.5,None),(1.5,-4.4,.5,None),(4.75,-4.6,.5,'#ffe08a'),(6.1,-2.6,.45,'#f8a0a0')): shr(W, x, z, s, f, c=('#c8703c','#f8c860') if f is None else ('#4f9454','#b8dc6c'))
nam(-5.35, -.95, 1.0); nam(5.25, -.95, 1.1); nam(5.55, -1.15, .7, '#f0a050'); toong(-5.62, 1.15, -2.9, 1.0, .5); W.add(cap((-6.0,2.0,-3.0),(-5.3,2.06,-2.9),.04,.03), vo_, 'wood', res=.4)
lakho(-6.2, -4.7, -3.0, -.2, 26, None); lakho(4.8, 6.2, -3.0, -.2, 26, None); lakho(-5.5, 5.5, .1, 1.0, 34, .03); lakho(DX-.9, DX+.9, -4.6, -3.45, 16, .02); shr(W, DX-.33, -5.15, .46, None, c=('#4f9454','#b8dc6c'))
# ═════ c · bờ suối
W.zone('c')
W.water(-7.0, 9.5, -5.6, -3.35, -.10); W.h  # suối cạn
for x, z, r in ((-4.6,-3.55,.26),(-3.9,-4.3,.20),(-2.6,-3.35,.22),(-1.2,-4.6,.24),(.1,-3.45,.24),(1.2,-4.5,.20),(4.6,-3.4,.28),(5.6,-4.4,.22),(-5.8,-5.2,.3),(6.9,-3.5,.3)): W.rock(x, z, r)
archbridge(W, 1.75, 3.75, -4.35, .85, .55, '#e8dccc') if False else None
def cauda(cx, z0, z1, w=1.0, rise=.50):      # cầu đá bắc ngang suối, đi về phía xa
    q = np.linspace(0,1,9); yy = lambda t: .03+rise*math.sin(math.pi*t)
    for a, b in zip(q[:-1], q[1:]): W.mesh([(cx-w/2,yy(a),z0+(z1-z0)*a),(cx+w/2,yy(a),z0+(z1-z0)*a),(cx+w/2,yy(b),z0+(z1-z0)*b),(cx-w/2,yy(b),z0+(z1-z0)*b)], [(0,1,2,3)], '#f4e8d4', 'stone', 'paving', flip_to=(0,1,0))
    for s in (-1,1):
        for t in np.linspace(.04,.96,8): W.add(ell((cx+s*w/2,yy(t)+.10,z0+(z1-z0)*t), .11,.13,.17), lambda P, n: mix('#a8b4c0','#f0e6d6',ss(n[:,1]+nz3(P,9)*.4,-.4,.8)), 'stone', res=.36)
    W.add([ell((cx+w/2+.02,.02,z0+(z1-z0)*t), .10,.16,.30) for t in (.12,.88)], '#c8ccd0', 'stone', res=.36)
cauda(3.35, -3.1, -5.9)
# bụi dâu rừng
def buidau(x, z, s=.5):
    shr(W, x, z, s, None, c=('#3f8c50','#a4d468')); y = W.h(W.x0+x, z); dots(W, [(x+s*.95*math.cos(a)*q, y+s*(.55+.45*u), z+s*.62+.05*u) for a, q, u in ((.2,.9,.2),(1.0,.5,.8),(1.9,.4,.1),(2.6,.8,.6),(3.0,1.0,.1),(1.4,.1,.5),(.7,.75,.55),(2.2,.55,.95))], .042, '#e04c58')
for x, z, s in ((-3.7,-2.75,.52),(-2.5,-2.95,.46),(-.9,-3.0,.44),(4.95,-2.45,.52),(1.35,-3.0,.42),(6.2,-2.0,.5)): buidau(x, z, s)
W.block(TX, -1.25, 2.10, .43); goc(.87, -2.10, .20, .288); W.obs.pop(); goc(.25, -2.12, .19, .12); W.obs.pop(); goc(1.92, -1.82, .19, .16); W.obs.pop()
W.deck(.07, .43, -2.30, -1.94, .12); W.deck(1.74, 2.10, -2.0, -1.64, .16)
W.clear(-2.3, 2.3, -.82, .06)
# cọc đèn lồng quanh bàn tiệc
LC = ('#ff9c88','#ffe07a','#9cdcea','#f8b0c8')
for x, z in ((-4.15,-2.35),(3.55,-2.30),(-.35,-3.12)): W.add(cap((x,0,z),(x+.03,2.30,z),.052,.036), vo_, 'wood', res=.5); W.block(x, z, .09); W.add([ell((x,2.33,z), .13,.08,.11)], lambda P, n: mix('#e08840','#ffd468',ss(n[:,1],-.4,.9)), 'foliage', res=.35)
def dayden(a, b, n):
    q = [(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t-.30*4*t*(1-t), a[2]+(b[2]-a[2])*t) for t in np.linspace(0,1,n+2)]; W.add(tube(q, .008), '#a87c54', res=.25)
    for i, (x, y, z) in enumerate(q[1:-1]): c = LC[i%4]; W.add(ell((x,y-.13,z), .085,.100,.085), c, res=.42); W.add(ell((x,y-.13,z), .087,.102,.087), mix_(c), 'glow', res=.42, bake=False); W.add([cyl((x,y-.04,z),(x,y-.02,z),.035,n=8)], '#c08850', res=.4)
mix_ = lambda c: '#ffdc98'
dayden((-4.12,2.26,-2.35), (-.32,2.26,-3.12), 5); dayden((-.32,2.26,-3.12), (3.58,2.26,-2.30), 5)
# bếp lửa nướng cá của gấu mẹ
FX, FZ = 4.05, -1.35
W.add([ell((FX+.27*math.cos(a),.05,FZ+.24*math.sin(a)), .085,.065,.075) for a in np.linspace(0,6.283,9)[:-1]], '#c4c8d0', 'stone', res=.36); W.add([cap((FX-.15,.06,FZ-.08),(FX+.13,.11,FZ+.08),.04), cap((FX+.15,.06,FZ-.07),(FX-.13,.11,FZ+.07),.04)], vo_, 'wood', res=.4); W.block(FX, FZ, .34)
W.add([ell((FX+dx,.17+h/2,FZ), r,h/2+.03,r) for dx, h, r in ((0,.24,.07),(-.07,.14,.05),(.07,.16,.05))], '#ffb04c', res=.45); W.add([ell((FX,.19,FZ+.03), .045,.10,.045)], '#ffe48c', 'glow', res=.45, bake=False)
for x, z, s, f in ((-5.1,-1.7,.5,'#f8a0a0'),(5.5,-1.0,.42,None),(-6.4,-2.6,.55,None),(7.2,-1.4,.5,'#ffe08a')): shr(W, x, z, s, f, c=('#c8703c','#f8c860') if f is None else ('#4f9454','#b8dc6c'))
for x, z in ((-1.9,-3.55),(-3.2,-3.75),(5.3,-3.35),(-5.2,-3.3),(6.3,-3.6)): reeds(W, x, z, 7, .62)
goc(-4.35, -.95, .20, .30); nam(-3.95, -1.55, 1.1); nam(4.72, -.75, 1.0, '#f0a050'); nam(-5.7, -.95, .9); khuc(6.25, -.85, 1.2, 8); W.rock(5.05, -1.55, .26)
for x, z, s in ((-6.0,-7.2,1.3),(-4.0,-8.8,1.3),(5.6,-7.6,1.3),(7.6,-6.8,1.4),(9.2,-3.6,1.2),(7.9,-2.9,1.0)): caythu(x, z, s)
[cyp(W, x, z, s) for x, z, s in ((-2.7,-7.2,1.2),(-1.4,-8.2,1.4),(1.3,-7.4,1.15),(5.0,-6.9,1.2),(-5.0,-6.6,1.1))]; caythu(-6.6, -6.4, 1.2, 'birch'); caythu(6.4, -6.6, 1.15, 'birch')
W.add([ell((x,-.075,z), .15,.012,.12) for x, z in ((-4.2,-3.9),(-1.7,-4.1),(.6,-3.9),(5.2,-3.9))], '#84c870', 'foliage', res=.4); dots(W, [(x+.03,-.03,z) for x, z in ((-4.2,-3.9),(.6,-3.9))], .045, PK)
lakho(-6.2, 6.8, -2.9, -.1, 110, None); lakho(-6.2, 6.8, .1, 1.0, 40, .03)
W.zone('all', 0); forest_dry(W, .42, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
