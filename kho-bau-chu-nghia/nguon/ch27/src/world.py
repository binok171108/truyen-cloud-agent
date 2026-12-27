# Chương 27 · Vẽ đường cho hươu chạy.  a: quầy bánh mái kem xoắn bên bãi biển Đảo Ngon Miệng, tủ bánh, kệ thấp (x -12) · b: bàn tiệc nhỏ dưới mái vải xanh ngọc (x 0) · c: cầu gỗ cong nối hai đảo, đèn dây, Cuốn Sách Cổ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch27', zones=dict(a=-12, b=0, c=12), theme='tropic', seed=277, path='board', theme_over=dict(leaf=['#2f8a72', '#4cb070', '#8cd068', '#cdec86'], flowers=dict(pink=.8, butter=.7, blue=.45, daisy=.55), hill=.6))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, HO, HO2, MI = '#fffaf0', '#3c80a6', '#3f9490', '#ee7a5c', '#f6bc3c', '#f27ca4', '#ffb4cc', '#a4e0d2'
def no_(x, y, z, s=1.0, c=HO, c2=HO2, duoi=True):      # chiếc nơ hồng nhìn thẳng
    W.add([ell((x+k*.085*s,y+.012*s,z), .085*s,.055*s,.030*s,(0,0,k*18)) for k in (-1,1)], lambda P, n: mix(c, c2, ss(n[:,1]+n[:,2]*.4, -.2, 1.0)), res=.28); W.ball((x,y,z+.012*s), .036*s, c, res=.25)
    if duoi: W.add([cap((x+k*.02*s,y-.02*s,z), (x+k*.075*s,y-.17*s,z), .022*s, .034*s) for k in (-1,1)], c, res=.22)
def dayno(p0, p1, n=5, sag=.18, s=.55):      # dây ruy băng hồng có nơ nhỏ
    q = [(p0[0]+(p1[0]-p0[0])*t, p0[1]+(p1[1]-p0[1])*t-sag*math.sin(math.pi*t), p0[2]+(p1[2]-p0[2])*t) for t in np.linspace(0, 1, n+2)]
    W.add(tube(q, .010), HO, res=.15)
    for a in q[1:-1]: no_(a[0], a[1], a[2]+.015, s, *((HO, HO2) if q.index(a) % 2 else ('#f6a83c', '#ffe08c')), duoi=False)
def bongkem(x, y, z, c='#f49ab8', s=1.0, tren='#e8483c'):      # bánh kem nhỏ trong cốc giấy
    W.add([cyl((x,y,z), (x,y+.055*s,z), .038*s,.050*s, n=14)], '#f0b46c', res=.26); W.add([ell((x,y+.075*s,z), .056*s,.034*s,.056*s), ell((x,y+.108*s,z), .036*s,.028*s,.036*s)], lambda P, n: mix(c, '#ffffff', ss(n[:,1], .2, 1.0)*.6), res=.22); W.ball((x,y+.140*s,z), .016*s, tren, res=.2)
def cat(cx, cz, rx, rz, seed):      # bãi cát mép lượn
    n = 44; V = [(cx, .009, cz)]; rr = lambda a: 1+.07*math.sin(3*a+seed)+.05*math.sin(5*a+2.1*seed)
    for q in (.5, .86, 1.0): V += [(cx+rx*q*rr(a)*math.cos(a), .009 if q < 1 else -.01, cz+rz*q*rr(a)*math.sin(a)) for a in np.linspace(0, 2*math.pi, n, endpoint=False)]
    F_ = [(0, 1+(i+1)%n, 1+i) for i in range(n)]+[(1+k*n+i, 1+k*n+(i+1)%n, 1+(k+1)*n+(i+1)%n, 1+(k+1)*n+i) for k in range(2) for i in range(n)]
    W.mesh(V, F_, lambda P, n_: mix(mix('#f8e4b4', '#fff4d4', ss(nz3(P*np.array([1,0,1]), 1.1, seed), -.4, .5)), '#f0d8a0', ss(np.sin(P[:,2]*4+P[:,0]*.6+nz3(P, 1.3)*2), .5, 1)*.5), 'stone', flip_to=(0,1,0))
    for x0, x1, z0, z1 in ((-.62,.62,-.75,.75), (-.88,.88,-.42,.42), (-.36,.36,-.92,.92)): W.clear(cx+x0*rx, cx+x1*rx, cz+z0*rz, cz+z1*rz)
def leu(x, z, c, mai, cua='#3c80a6'):      # lều gỗ nhỏ sọc màu trên bãi biển
    W.house(x, z, w=1.15, d=1.1, wh=1.45, rh=2.10, axis='z', wall=('clapboard', c), roof=('shingle', mai), oh=.14, ridge=CR); W.door(x, z, .56, 1.12, cua); W.ball((x,1.62,z+.02), .085, CR)
def thuyen(x, z, s, sail, hull='#3f86b8', y=-.12):      # thuyền buồm nhỏ
    W.add([ell((x,y+.16*s,z), .85*s,.24*s,.28*s), box((x,y+.28*s,z), .62*s,.05*s,.20*s,.03)], lambda P, n: np.where((P[:,1] > y+.24*s)[:,None], hexrgb(CR), hexrgb(hull)), res=.32, bake=False); W.add([cap((x,y+.2*s,z), (x,y+2.1*s,z), .03*s,.02*s)], '#a87c5c', res=.2, bake=False)
    for a, b, c in ((1,.80,sail), (-1,.50,CR)): W.mesh([(x+a*.06*s,y+.46*s,z), (x+a*b*s,y+.50*s,z+.04), (x+a*.05*s,y+(2.0 if a > 0 else 1.7)*s,z), (x+a*b*.55*s,y+1.05*s,z+.10*s)], [(0,1,3), (0,3,2)], c, 'prop', flip_to=(0,0,1), bake=False)
def saobien(x, z, r, c, y=.012): W.add([cap((x,y+r*.18,z), (x+math.cos(a)*r,y+.006,z+math.sin(a)*r), r*.28, r*.10) for a in np.arange(.3, 6.4, 1.2566)[:5]], c, res=.3)
def bong(x, y, z, r, c): W.add([ell((x,y,z), r,r*1.18,r)], lambda P, n: mix(c, '#ffffff', ss(n[:,1]*.6+n[:,2]*.5-n[:,0]*.4, .55, 1.1)*.7), res=.36); W.add([cap((x,y-r*1.18,z), (x,y-r*1.3,z), r*.12)], c, res=.3)
# ═════ biển cho cả ba khu
W.zone('all', 0); W.water(-34, 36, -48, -5.9, y=-.16, shore=2.4)
# ═════ a · quầy bánh mái kem xoắn
W.zone('a'); cat(.2, -2.6, 6.3, 2.3, 2)
KZ = -1.75
W.box((0,.03,KZ-.25), (3.0,.06,2.5), '#ffe8c8', 'wood', 'deck'); W.deck(-1.5, 1.5, KZ-1.5, KZ+1.0, .06)
VX = 1.22
for sx in (-1, 1):
    for z in (-1.42, -2.72): W.add(lathe(curve([(.085,.06), (.060,.20), (.050,.9), (.046,1.6), (.075,1.92)], 2), (sx*VX,0,z)), CR, 'trim', res=.26); W.cyl((sx*VX,.06,z), .10, .12, MI, prof='trim'); W.block(sx*VX, z, .11)
    no_(sx*VX, 1.52, -1.35, 1.15)
# mái: đế bánh quế, năm vòng kem bạc hà, quả dâu
W._rp = 'roof'; W.add([lathe([(0,1.90), (1.60,1.90), (1.74,2.00), (1.70,2.10), (0,2.10)], (0,0,KZ), n=36, kz=.78)], lambda P, n: mix('#f6c47c', '#d8934c', ((np.sin(np.arctan2(P[:,2]-KZ, P[:,0])*30) > .75) | (np.abs(P[:,1]-2.0) < .012)) & (n[:,1] > -.5)), 'roofo', res=1.0)
TI = [(1.72,2.04), (1.40,2.27), (1.05,2.49), (.70,2.69), (.36,2.86)]; PF = [(0,2.02)]+[(r*q, y+dy) for r, y in TI for q, dy in ((.93,.0), (1.0,.10), (.95,.20))]+[(.12,3.08), (0,3.11)]
W.add([lathe(PF, (0,0,KZ), n=38, kz=.78)], lambda P, n: mix(mix('#7cccbc', '#c4f0e2', ss(n[:,1]*.7+n[:,2]*.4, -.5, .8)), '#fffaf0', ss(np.sin(np.arctan2((P[:,2]-KZ)*1.28, P[:,0])*3+P[:,1]*7.5), .1, .8)*.85), 'roof', res=1.0)
W.add([ell((0,3.24,KZ), .19,.22,.19)], lambda P, n: mix('#d83440', '#ff7868', ss(n[:,1]*.4+n[:,2]*.5-n[:,0]*.3, -.2, 1.0)), 'roof', res=.7); W.add([ell((.10*math.cos(a),3.42,KZ+.10*math.sin(a)), .10,.030,.055,(0,-math.degrees(a),18)) for a in np.arange(0, 6, 1.05)], '#58b058', 'roof', res=.35)
r_ = np.random.default_rng(3)
for k, c in enumerate(('#f27ca4', '#f6bc3c', '#3c80a6', '#ee6a54')):      # cốm đường rắc trên kem
    L = []
    for i in range(9): r, y = TI[int(r_.integers(0, 4))]; a = r_.uniform(.12, 3.02); w = r_.uniform(-.8, .8); px, pz = math.cos(a)*r*1.0, KZ+math.sin(a)*r*.78; L.append(cap((px-.030*math.cos(w),y+.10-.03*math.sin(w),pz+.004), (px+.030*math.cos(w),y+.10+.03*math.sin(w),pz+.004), .017))
    W.add(L, c, 'roof', res=.2, bake=False)
W.sign('Ngon Miệng', (0, 1.98, KZ+1.40), 1.36, .32, bg='#2f7f9c'); no_(0, 2.36, KZ+1.30, 2.3)
# quầy: chân xếp nếp như cốc giấy bánh, mặt gỗ sáng
QZ = -1.06
W.box((0,.30,QZ), (1.92,.50,.54), '#ffc4d4', 'trim')
for k in range(24): W.add([cap((-.92+.08*k,.09,QZ+.272), (-.92+.08*k,.53,QZ+.285), .036, .042)], ('#ff9ebc', '#fff4ec')[k%2], 'trim', res=.2)
W.box((0,.575,QZ), (2.04,.06,.64), '#f6d4a0', 'wood'); W.block(0, QZ, 1.02, .32); W.mark('quay', 0, .605, QZ)
W.box((0,.075,QZ+.30), (1.98,.05,.06), TE, 'trim')
bongkem(.90, .605, QZ-.12, '#8cd8c8', 1.25); bongkem(.92, .605, QZ+.08, '#ffd45c', 1.25, '#3c80a6')
W.box((.40,.15,-1.72), (1.0,.20,.56), TE, 'wood'); W.deck(-.10, .90, -2.00, -1.44, .25)
# kệ sau quầy thấp để thấy biển
W.shelf(0, -2.66, 2.0, .92, .30, 2, '#f0c890', 'jars')
for k, c in enumerate(('#f49ab8', '#ffd45c', '#8cd8c8', '#f49ab8')): bongkem(-.78+.19*k, .93, -2.62, c, 1.3)
vaseL(W, .30, .93, -2.62, BL, '#ffd45c', 1.0); W.add(lathe([(0,0), (.05,0), (.03,.05), (.03,.12), (.17,.15), (.17,.17), (0,.17)], (.72,.93,-2.62)), CR, res=.5); W.add([cyl((.72,1.10,-2.62), (.72,1.20,-2.62), .13, n=22)], '#f7a8c0', res=.5); W.add([ell((.72,1.20,-2.62), .13,.03,.13)], '#fff4e8', res=.4); dots(W, [(.72+.10*math.cos(a), 1.24, -2.62+.10*math.sin(a)) for a in np.arange(0, 6.2, 1.55)], .024, '#e8483c')
lampL(W, -.55, 1.62, -1.95, YE, .28); lampL(W, .60, 1.62, -1.95, '#f27ca4', .28)
# tủ kính bánh bên trái
TX, TZ = -2.72, -1.85
W.box((TX,.20,TZ), (1.36,.40,.50), TE, 'trim'); W.box((TX,.20,TZ+.255), (1.20,.24,.02), '#64b8ac', 'trim'); W.box((TX,.82,TZ-.22), (1.30,.84,.04), '#ffeec8', 'architecture'); W.box((TX,1.28,TZ), (1.42,.08,.56), TE, 'trim')
for sx in (-1, 1):
    for sz in (-1, 1): W.box((TX+sx*.65,.82,TZ+sz*.22), (.05,.88,.05), TE, 'trim')
for k, y in enumerate((.42, .70, .98)):
    W.box((TX,y,TZ), (1.28,.03,.44), '#f6d4a0', 'wood')
    if k == 0: [W.add([ell((TX-.48+.24*i,y+.075,TZ+.06), .10,.065,.11)], lambda P, n: mix('#c8783c', '#f8c880', ss(n[:,1], -.3, .9)), res=.28) for i in range(5)]
    if k == 1: [bongkem(TX-.50+.20*i, y+.015, TZ+.06, ('#f49ab8', '#fff0c0', '#8cd8c8')[i%3], 1.15) for i in range(6)]
    if k == 2: [W.add([ring((TX-.46+.23*i,y+.105,TZ+.05), .058, .034, axis='z', n=10)], ('#f27ca4', '#f6bc3c', '#6cb8d8', '#fff0dc', '#b88ad4')[i], res=.30) for i in range(5)]
W.add([cap((TX-.52+q,.50+q*.2,TZ+.225), (TX-.24+q,1.18,TZ+.225), .006) for q in (0, .08)], '#ffffff', res=.2, bake=False)
W.block(TX, TZ, .70, .28); W.clear(TX-.8, TX+.8, TZ-.3, TZ+.35); no_(TX, 1.42, TZ+.20, 1.5); W.add([cyl((TX-.42,1.32,TZ), (TX-.42,1.50,TZ), .13, .15, n=18)], '#ffd98c', res=.5); [W.add([cap((TX-.42+a*.03,1.42,TZ+b*.03), (TX-.42+a*.13,1.80,TZ+b*.06), .030)], '#e0a05c', res=.35) for a, b in ((-1,0), (0,1), (1,0), (.3,-1))]
# kệ thấp bên phải, chỗ dựng ba tấm bảng
KX, KE = 2.86, -1.22
W.box((KX,.40,KE), (1.92,.06,.42), '#f6d4a0', 'wood'); [W.box((KX+s*.80,.19,KE), (.09,.38,.34), TE, 'trim') for s in (-1, 1)]; W.box((KX,.12,KE), (1.56,.04,.28), '#64b8ac', 'trim'); W.block(KX, KE, .97, .23); W.clear(KX-1.0, KX+1.0, KE-.3, KE+.3); W.mark('ke', KX, .43, KE)
[wbasket(W, KX+dx, KE-.02, .13, .15, c, fill=f, y=.14, n=4) for dx, c, f in ((-.42,'#d8a868','#f0b060'), (0,'#c8905c','#f49ab8'), (.42,'#d8a868','#e8483c'))]
# chỗ kín Puggie nhòm: thùng gỗ, giỏ mây có nắp
W.barrel(-3.95, -1.25, .27, .62, '#c0885c'); W.block(-3.95, -1.25, .28); W.add([cyl((-3.95,.62,-1.25), (-3.95,.66,-1.25), .27)], BL, res=.5)
GX_, GZ_ = -3.22, -.98; W.add(lathe(curve([(0,.0), (.17,.0), (.21,.16), (.19,.28), (0,.28)], 2), (GX_,0,GZ_)), lambda P, n: mix('#e0b070', '#b8804c', (np.sin(P[:,1]*120) > .1)*.6), res=.5); W.add([ell((GX_,.29,GZ_), .20,.08,.20)], '#ee7a5c', res=.45); W.ball((GX_,.38,GZ_), .03, YE); W.block(GX_, GZ_, .22); W.clear(GX_-.3, GX_+.3, GZ_-.3, GZ_+.3)
# phía sau: lều gỗ sọc màu, cọ, thuyền, hải đăng
leu(-5.7, -4.15, '#a8dce8', '#ee7a5c', '#e8604c'); leu(-4.35, -4.35, '#ffe0a0', '#3c9aa8', BL); leu(4.55, -4.2, '#ffc8d4', '#4a90b8', TE); leu(5.95, -4.0, '#c0ecd4', '#f0a040', CO)
palm(W, -3.1, -4.5, 1.15); palm(W, 3.25, -4.7, 1.25); W.tree(-7.0, -3.6, 1.15)
dayno((-VX,1.72,-1.42), (TX-.2,1.72,TZ-.6), 3, .12, .6); dayno((VX,1.78,-1.42), (4.35,1.62,-2.2), 5, .26, .6); W.cyl((4.35,0,-2.2), .05, 1.75, CR, prof='trim'); W.ball((4.35,1.78,-2.2), .07, HO); W.block(4.35, -2.2, .1); W.cyl((TX-.2,0,TZ-.6), .045, 1.85, CR, prof='trim')
HX, HZ = 6.6, -17.0; W.add([ell((HX,-.1,HZ), 2.2,.8,1.6), ell((HX+1.4,-.1,HZ+.3), 1.2,.6,1.0)], '#b8c0cc', 'distant', res=.5, bake=False); W.add(lathe([(.85,.4), (.58,4.0), (.80,4.02), (.80,4.22), (.42,4.22), (.42,4.85), (.62,4.88), (0,5.5)], (HX,0,HZ)), lambda P, n: mix('#fffaf0', '#f0685c', (np.sin(P[:,1]*4.4+.6) > .1) | (P[:,1] > 4.84)), 'distant', res=.7, bake=False); W.add([cyl((HX,4.25,HZ), (HX,4.84,HZ), .44, n=16)], '#ffe07c', 'glow', res=.5, bake=False)
thuyen(-1.9, -10.5, 1.15, '#f6bc3c'); thuyen(2.3, -12.5, 1.1, '#f27ca4', '#e8604c'); thuyen(-7.4, -13, 1.2, '#7cc8dc', TE)
pt(W, 1.72, -2.05, .2, .32, BL, fl='#ffd85a'); pt(W, 4.15, -1.0, .2, .3, BL, fl='#f29eb6'); shr(W, 5.1, -1.25, .46, fl='#f8c0d0'); saobien(-2.2, -.42, .09, CO); saobien(1.8, -.36, .08, YE); saobien(4.6, -.5, .08, HO); W.rock(-4.55, -.6, .16)
# ═════ b · bàn tiệc nhỏ dưới mái vải
W.zone('b'); cat(.1, -2.2, 5.6, 2.0, 5)
W.box((0,.03,-1.45), (4.5,.06,2.5), '#f8e0c0', 'wood', 'deck'); W.deck(-2.25, 2.25, -2.70, -.20, .06)
P4 = [(-2.12,-2.55), (2.12,-2.55), (-2.12,-.42), (2.12,-.42)]
for i, (x, z) in enumerate(P4): h = 2.30 if z < -1 else 2.05; W.cyl((x,.06,z), .05, h-.06, CR, prof='trim'); W.ball((x,h+.05,z), .075, HO); W.block(x, z, .1); W.cyl((x,.06,z), .10, .10, TE, prof='trim')
nx, nz = 18, 9; V_ = []      # vải võng mềm, sọc xanh ngọc và kem
for j in range(nz+1):
    for i in range(nx+1): u, v = i/nx, j/nz; V_.append((-2.12+4.24*u, 2.30*(1-v)+2.05*v-.20*math.sin(math.pi*u)*(.55+.45*math.cos(math.pi*2*v))-.10*math.sin(math.pi*v)+.03*math.cos(u*31), -2.55+2.13*v+.03*math.sin(math.pi*u)))
Q = [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)]; soc = lambda P, n: mix('#4fb4ac', '#fffaf0', (np.floor((P[:,0]+2.12+20)/.4711) % 2)[:,None][:,0])
W.mesh(V_, Q, soc, 'roofo', flip_to=(0,1,0), smooth_=True); W.mesh([(a, b-.012, c) for a, b, c in V_], Q, soc, 'roofo', flip_to=(0,-1,0), smooth_=True)
F0 = V_[-(nx+1):]; W.add([ell((F0[i][0]+.118,(F0[i][1]+F0[i+1][1])/2-.045,F0[i][2]+.004), .118,.085,.012) for i in range(0, nx, 2)], '#4fb4ac', 'trim', res=.25, bake=False); W.add([ell((F0[i][0]+.118,(F0[i][1]+F0[i+1][1])/2-.045,F0[i][2]+.004), .118,.085,.012) for i in range(1, nx, 2)], CR, 'trim', res=.25, bake=False)
for sx in (-1, 1): no_(sx*2.12, 1.80, -.35, 1.3)
bulbline(W, (-2.12,2.1,-2.5), (2.12,2.1,-2.5), 6, .28)
BZ = -1.35
W.table(0, BZ, 2.05, .76, .42, y=.06, id='ban', col='#f0c890'); W.box((0,.488,BZ), (1.50,.012,.78), HO2, 'trim'); W.box((0,.40,BZ+.392), (1.50,.17,.012), HO2, 'trim'); [W.ball((-.70+.20*k,.312,BZ+.394), .024, CR, res=.2) for k in range(8)]
W.mark('bantiec', 0, .494, BZ)
for k, x in enumerate((-.56, 0, .56)): W.add([cyl((x,.494,BZ+.22), (x,.506,BZ+.22), .085, .112, n=24)], CR, res=.55); W.add([cyl((x,.505,BZ+.22), (x,.509,BZ+.22), .085, n=24)], ('#8cd8d8', '#ffd98c', '#b8d8f4')[k], res=.55); W.mark(f'dia{k+1}', x, .510, BZ+.22)
for x, z, c in ((-.29,.10,'#f6a83c'), (.29,.10,'#ee6a7c'), (.84,.22,'#8cc850')): W.add([cyl((x,.494,BZ+z), (x,.60,BZ+z), .036, .045, n=16)], c, res=.45); W.add([cap((x+.01,.56,BZ+z), (x+.035,.68,BZ+z-.01), .007)], CR, res=.3); W.add([ring((x-.035,.61,BZ+z), .024,.007, axis='z', n=10)], '#ffd45c', res=.3)
W.teaset(.66, .494, BZ-.16, BL)
W.box((0,.12,-2.12), (2.3,.12,.62), '#64b8ac', 'wood'); W.deck(-1.15, 1.15, -2.43, -1.81, .18)
stool(W, -1.90, -2.12, CO, .30); stool(W, 1.90, -2.12, BL, .30); W.block(-1.90, -2.12, .17); W.block(1.90, -2.12, .17); cushion(W, -1.90, .34, -2.12, YE, .15); cushion(W, 1.90, .34, -2.12, HO, .15)
for k, (dx, y, c) in enumerate(((-.12,2.62,'#f27ca4'), (.16,2.84,'#f6bc3c'), (.02,3.10,'#5ab0d4'))): bong(2.45+dx, y-.45, -2.2, .17, c); W.add([cap((2.45+dx,y-.66,-2.2), (2.45,.40,-2.2), .005)], '#8a7a84', res=.15)
W.add([cyl((2.45,.0,-2.2), (2.45,.40,-2.2), .15, .19, n=16)], BL, res=.45); W.block(2.45, -2.2, .2)
W.house(-3.9, -4.6, w=2.9, d=1.9, wh=1.95, rh=3.05, axis='x', wall=('clapboard', '#fff0cc'), roof=('shingle', '#4a94b8'), ridge='#3a7898', corner=CR); W.window(-4.65, 1.12, -4.6, .62, .68, shutters=CO, glow=True); W.door(-3.35, -4.6, .78, 1.6, TE); W.awning(-3.35, 1.88, -4.55, 1.1, .5, HO, CR, .2, 6); W.flowerbox(-4.65, .70, -4.5, .8)
RX, RZ = 3.72, -2.55      # giá ván lướt sóng
W.box((RX,.30,RZ), (1.5,.07,.10), '#d8a06c', 'wood'); W.box((RX,1.02,RZ-.06), (1.5,.07,.08), '#d8a06c', 'wood'); [W.cyl((RX+s*.72,0,RZ-.06), .045, 1.12, '#c08a5c', prof='wood') for s in (-1,1)]; W.block(RX, RZ, .8, .2)
for k, (c, c2) in enumerate((('#ee7a5c','#fff4dc'), ('#3c80a6','#ffd45c'), ('#58c0b0','#fff4dc'))): W.add([ell((RX-.45+.45*k,.92,RZ+.075), .185,.84,.035)], lambda P, n, k=k, c=c, c2=c2: mix(c, c2, (np.abs(P[:,0]-(RX-.45+.45*k)) < .028) | (np.abs(P[:,1]-1.12) < .075)), res=.7)
palm(W, 5.2, -3.3, 1.2); palm(W, -5.9, -3.6, 1.1); palm(W, 1.2, -4.9, 1.05); W.tree(6.8, -3.9, 1.1); leu(4.0, -4.5, '#ffd0b4', '#4a90b8', '#e8604c')
thuyen(-.9, -9.5, 1.2, '#f27ca4', BL); thuyen(3.6, -13, 1.2, '#f6bc3c', CO); W.add([ell((-3.0,-.4,-19), 4.2,1.9,1.6), ell((.4,-.5,-20), 2.4,1.3,1.4)], '#7cc4a8', 'distant', res=.5, bake=False)
pt(W, -2.75, -1.0, .2, .32, BL, fl='#ffd85a'); pt(W, 2.85, -.95, .2, .32, CO, fl='#ffffff'); shr(W, 5.0, -1.3, .46, fl='#fff0b0'); saobien(-3.3, -.45, .09, YE); saobien(3.6, -.62, .09, CO); W.rock(4.35, -.8, .15); W.fence(-5.6, -2.5, -3.2, -2.5, 'rope')
# ═════ c · cầu gỗ cong nối hai đảo, đèn dây
W.zone('c'); GX = 1.05; W.water(-3.9, 5.2, -7.0, -3.75, y=-.14, shore=.9)
gia_sach(W, GX, -1.55, wood_=('#d89a70', '#9a6650'), kieu='cot')
CZ, X0, X1 = -4.75, -4.7, 6.0; yy = lambda x: .04+.98*math.sin(math.pi*min(1, max(0, (x-X0)/(X1-X0))))
xs = np.linspace(X0, X1, 31)
for a, b in zip(xs[:-1], xs[1:]): m = (a+b)/2; W.box((m,yy(m),CZ), ((X1-X0)/30*.93,.06,.98), ('#e8b47c', '#d89c68', '#f0c48c')[int(m*31) % 3], 'wood', rot=(0,0,math.degrees(math.atan2(yy(b)-yy(a), b-a))))
for z in (CZ+.46, CZ-.46):
    W.add(tube([(x,yy(x)-.09,z) for x in xs[::3]], .055), '#b87c54', 'wood', res=.22, bake=False); W.add(tube([(x,yy(x)+.56,z) for x in xs[::2]], .032), CR, 'trim', res=.18, bake=False); W.add(tube([(x,yy(x)+.32,z) for x in xs[::3]], .020), CR, 'trim', res=.15, bake=False)
    for k, x in enumerate(xs[::3]): W.add([cap((x,yy(x)-.08,z), (x,yy(x)+.64,z), .040)], '#3c80a6' if k % 2 else TE, 'trim', res=.25, bake=False)
for x in (X0+2.7, (X0+X1)/2, X1-2.7): [W.add([cap((x,-1.0,z), (x,yy(x)-.06,z), .085, .070)], '#a8785c', 'wood', res=.3, bake=False) for z in (CZ+.40, CZ-.40)]
C5 = [X0+.3, X0+2.9, (X0+X1)/2, X1-2.9, X1-.3]      # cột treo đèn dây dọc cầu
for x in C5: W.add([cap((x,yy(x),CZ-.46), (x,yy(x)+1.55,CZ-.46), .035)], '#4a7890', 'trim', res=.25, bake=False); W.ball((x,yy(x)+1.6,CZ-.46), .06, YE)
for a, b in zip(C5[:-1], C5[1:]): bulbline(W, (a,yy(a)+1.55,CZ-.44), (b,yy(b)+1.55,CZ-.44), 5, .24, ('#ffb48c', '#ffe07a', '#ffc8dc', '#ffe8a8'))
W.house(-6.6, -5.5, w=2.2, d=1.7, wh=1.7, rh=2.7, axis='x', wall=('clapboard', '#ffd8c8'), roof=('shingle', '#3f9aa4'), ridge='#2f7888', corner=CR); W.window(-7.1, 1.0, -5.5, .55, .6, shutters=BL, glow=True); W.door(-6.1, -5.5, .62, 1.35, CO)
leu(7.4, -4.6, '#bce4ec', '#ee7a5c', BL); W.window(7.4, .0, -9, .1, .1) if 0 else None
palm(W, -5.3, -3.4, 1.2); palm(W, 6.4, -3.0, 1.2); W.tree(-7.6, -3.3, 1.1)
thuyen(-1.2, -11, 1.3, '#f6bc3c', BL); thuyen(4.2, -13, 1.2, '#f27ca4', TE); W.add([ell((9.5,-.5,-21), 4.6,2.6,1.8), ell((5.6,-.5,-22), 2.8,1.5,1.4)], '#74b8b0', 'distant', res=.5, bake=False); W.add([ell((-7.5,-.5,-20), 3.8,2.1,1.6)], '#84c4b0', 'distant', res=.5, bake=False)
W.add([ell((x,-.06,z), r,r*.6,r*.8,(0,k*40,0)) for k, (x, z, r) in enumerate(((-3.6,-3.55,.26), (-3.1,-3.45,.18), (4.6,-3.55,.26), (5.05,-3.4,.20), (-1.6,-3.5,.15), (2.6,-3.5,.17), (3.0,-3.45,.12)))], lambda P, n: mix('#94a4b8', '#dcdcd4', ss(n[:,1], -.4, .7)), 'stone', res=.35)
reeds(W, -2.5, -3.5, 5, .6); reeds(W, 3.8, -3.5, 5, .6)
W.bench(-3.1, -2.45, 1.25, BL); cat(.6, -2.35, 5.2, 1.35, 9); W.box((1.0,.02,-1.55), (3.9,.04,1.5), '#f0d0a8', 'wood', 'deck'); W.deck(-.95, 2.95, -2.3, -.8, .04); basketboat(W, 4.35, -2.55, tilt=62, yaw=-14, r=.52) ; W.block(4.35, -2.55, .5, .3)
W.lamp(-1.75, -2.75, 1.75, '#3f6f8c'); pt(W, 3.55, -.95, .2, .3, BL, fl='#ffd85a'); pt(W, -4.35, -1.7, .2, .3, CO, fl='#ffffff'); shr(W, -4.9, -1.0, .45); saobien(-2.6, -1.55, .09, CO)
W.zone('all', 0); forest_dry(W, .8, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
report() if os.environ.get("LIST") else None
