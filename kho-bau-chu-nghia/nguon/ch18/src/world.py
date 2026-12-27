# Chương 18 · Kiến tha lâu cũng đầy tổ.  a: Đảo Nghỉ Ngơi, chòi võng, bàn đá, chum gạo (x -12) · b: nhà học bên biển, ban đêm (x 0) · c: bãi cát hoàng hôn, thuyền buồm (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch18', zones=dict(a=-12, b=0, c=12), theme='coast', seed=181, path='sand', theme_over=dict(flowers=dict(pink=1, daisy=1, butter=1, blue=.8), density=.75))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#3f8a94', '#e87a64', '#f2b84c', '#a8785c'
SA = lambda P, n: mix(mix('#f2dcae', '#fff0cc', ss(nz3(P*np.array([1,0,1]), .8, 3), -.4, .5)), '#dcc090', ss(nz3(P*np.array([1,0,1]), 2.2, 8), .2, .7)*.45)
W.zone('all', 0); W.water(-58, 58, -48, -7.0, y=-.16, shore=2.2)
def bai(x0, x1, z0, z1, seed=1, st=.5):      # bãi cát mép lượn, theo đúng dáng đất
    r = np.random.default_rng(seed); xs = np.arange(x0, x1+.01, st); zs = np.linspace(z0, z1, max(3, int((z1-z0)/st)+1)); V_, F_ = [], []; n = len(xs); ph = r.uniform(0, 6, 3)
    for j, z in enumerate(zs):
        for i, x in enumerate(xs):
            e = min(1, min(i, n-1-i)/2.0); u = j/(len(zs)-1); zz = z+(1-e)*((z0+z1)/2-z)*.8+(.22*math.sin(x*1.3+ph[0])+.12*math.sin(x*2.9+ph[1]))*(2*u-1); V_.append((x, W.h(W.x0+x, zz)+.013+.01*e, zz))
    for j in range(len(zs)-1):
        for i in range(n-1): b = j*n+i; F_.append((b, b+1, b+n+1, b+n))
    W.mesh(V_, F_, SA, 'stone', flip_to=(0,1,0), smooth_=True); W.clear(x0+.5, x1-.5, z0+.2, z1-.1)
def vai(x, z, s=1.0, c0='#b8684a', c1='#eab088', y=None, nap=True, band='#3f8a94'):      # chum, vại sành
    y0 = W._floor(x, z) if y is None else y; W.add(lathe(curve([(0,0), (.15*s,0), (.25*s,.18*s), (.25*s,.36*s), (.17*s,.50*s), (.19*s,.55*s), (.15*s,.55*s), (0,.46*s)], 3), (x,y0,z), n=22), lambda P, n: np.where((np.abs(P[:,1]-y0-.40*s) < .035*s)[:,None], hexrgb(band), mix(c0, c1, ss(n[:,0]*-.4+n[:,1]*.5+n[:,2]*.45, -.2, .9))), 'stone', res=.55)
    if nap: W.add([cyl((x,y0+.55*s,z), (x,y0+.585*s,z), .20*s, n=18), ball((x,y0+.61*s,z), .035*s)], '#d8a868', 'wood', res=.45)
    if y0 < .3: W.block(x, z, .26*s); W.clear(x-.3*s, x+.3*s, z-.3*s, z+.3*s)
def oc(x, z, s=.09, c='#ffd8c8', c2='#f0a090', y=None):      # vỏ sò xòe quạt nằm nghiêng
    y0 = (W.h(W.x0+x, z) if y is None else y)+.015; W.add([ell((x+math.sin(a)*s*.45, y0+.02+math.cos(a)*s*.42, z-math.cos(a)*s*.18), s*.17, s*.52, s*.14, (-22,0,-math.degrees(a))) for a in np.linspace(-1.05,1.05,6)]+[ball((x,y0+.012,z+.01), s*.22)], lambda P, n: mix(c, c2, ss(np.sin(P[:,0]*150), .2, .9)*.6), res=.28)
def saobien(x, z, s=.12, c='#f0805c'): y0 = W.h(W.x0+x, z)+.03; W.add(extr(star(s, s*.42), .03, (x,y0,z), (-78,0,20)), c, res=.4); dots(W, [(x+.3*s*math.cos(a),y0+.025,z+.3*s*math.sin(a)) for a in np.arange(0,6.2,1.26)], .012, '#ffe0b0')
def dao(x, z, r=3.0, h=2.2, seed=1, cols=('#4f9a80', '#9cd08c')):      # đảo nhỏ ngoài khơi
    q = np.random.default_rng(seed); W.add([ell((x,-.25,z), r*1.25,.42,r*.7)], '#f4e0b4', 'distant', bake=False, res=.5)
    W.add([ell((x+q.uniform(-.55,.55)*r,h*.12,z+q.uniform(-.2,.2)*r), r*q.uniform(.35,.6), h*q.uniform(.5,1.0), r*.42) for _ in range(5)], lambda P, n: mix(cols[0], cols[1], ss(n[:,1]*.8+n[:,0]*-.3+nz3(P,1.2)*.3, -.3, .8)), 'distant', bake=False, res=.5)
def haidang(x, z, s=1.0, y=.4):      # hải đăng sọc đỏ trắng
    W.add([cyl((x,y,z), (x,y+3.0*s,z), .46*s, .30*s, n=18)], lambda P, n: np.where((np.floor((P[:,1]-y)/(.6*s)) % 2 == 0)[:,None], hexrgb('#fff6ea'), hexrgb('#e86a58')), 'distant', bake=False, res=.8); W.add([cyl((x,y+3.0*s,z), (x,y+3.08*s,z), .44*s, n=18)], '#3c6a90', 'distant', bake=False, res=.5); W.add([cyl((x,y+3.08*s,z), (x,y+3.5*s,z), .22*s, n=14)], '#ffe08a', 'glow', bake=False, res=.5); W.add([cyl((x,y+3.5*s,z), (x,y+3.85*s,z), .34*s, .02, n=16)], '#e86a58', 'distant', bake=False, res=.5)
def den(x, z, h=1.35, c='#f2b84c'):      # đèn cắm cọc tre
    y = W.h(W.x0+x, z); W.add([cap((x,y,z), (x,y+h,z), .024), cap((x,y+h-.03,z), (x+.20,y+h+.02,z), .016)], '#b8905c', 'wood', res=.35); W.lantern(x+.20, y+h-.16, z, .10, c); W.block(x, z, .08); W.clear(x-.1, x+.1, z-.1, z+.1)
def vong(x0, x1, y, z, sag=.62, w=.40, c=('#e87a64', '#fff2dc', '#4f9ab0')):      # chiếc võng vải sọc
    N_, M_ = 14, 6; V_, F_ = [], []
    for i in range(N_+1):
        u = .10+.80*i/N_; s = math.sin(math.pi*u); X = x0+(x1-x0)*u
        for j in range(M_+1): v = j/M_*2-1; V_.append((X, y-sag*s+.17*v*v*s+.10*v*-s*0, z+v*w*s**.6))
    for i in range(N_):
        for j in range(M_): b = i*(M_+1)+j; F_.append((b, b+1, b+M_+2, b+M_+1))
    f = lambda P, n: np.stack([hexrgb(c[int(k) % 3]) for k in np.floor((P[:,0]-W.x0)*7.5)]) if len(P) else np.zeros((0,3))
    W.mesh(V_, F_, f, 'roofo', flip_to=(0,1,0), smooth_=True, bake=False); W.mesh([(a,b-.012,q) for a, b, q in V_], F_, f, 'roofo', flip_to=(0,-1,0), smooth_=True, bake=False)
    e = [V_[j] for j in (0,2,4,6)]; g = [V_[N_*(M_+1)+j] for j in (0,2,4,6)]; W.add([cap(p, (x0,y,z), .009) for p in e]+[cap(p, (x1,y,z), .009) for p in g], '#f0e0bc', res=.25)
    W.add(tube([V_[i*(M_+1)+M_] for i in range(N_+1)], .012), CR, res=.25)
# ═════ a · Đảo Nghỉ Ngơi
W.zone('a'); bai(-6.2, 5.8, -4.9, -.25, 4)
HX, HF, HB = -2.95, -1.95, -4.0
W.box((HX,.08,(HF+HB)/2), (3.0,.16,HF-HB), '#f0d4b0', 'wood', 'deck'); W.box((HX+.1,.04,HF+.17), (1.3,.08,.30), '#c89468', 'wood'); W.deck(HX-1.5, HX+1.5, HB, HF, .16); W.block(HX, (HF+HB)/2, 1.5, 1.05)
for sx in (-1, 1):
    for z in (HF-.10, HB+.10): W.cyl((HX+sx*1.38,.0,z), .075, 2.0, '#c89c70', prof='wood'); W.cyl((HX+sx*1.38,.52,z), .085, .10, TE, prof='trim')
W.box((HX,1.98,HF-.10), (3.1,.12,.12), '#c08c60', 'wood'); W.box((HX,1.98,HB+.10), (3.1,.12,.12), '#c08c60', 'wood')
W._roof(HX-1.75, HX+1.75, HF+.28, HB-.25, 2.04, 3.05, 'x', .22, 'thatch', '#ffffff', ridge='#d8b070')
W.sign('Đảo Nghỉ Ngơi', (HX, 1.80, HF+.62), 1.80, .38, bg=TE); W.add([cap((HX+s*.75,1.98,HF+.60), (HX+s*.75,2.16,HF+.48), .012) for s in (-1,1)], CR, res=.3); W.fence(HX-1.38, HB+.10, HX+1.38, HB+.10, 'rail', '#d8a878')
vong(HX-1.32, HX+1.32, 1.42, HF-.75); cushion(W, HX-.62, .90, HF-.76, '#f2b84c', .20)
hangpot(W, HX-1.0, 1.42, HF-.02, '#f58ab8', drop=.5); W.lantern(HX+1.05, 1.66, HF-.02, .11)
W.table(HX+.72, HF-1.62, .7, .4, .40, col='#e0b07c'); vaseL(W, HX+.55, .56, HF-1.62, '#5fa6b8', '#f28aa4', 1.1); W.books(HX+.86, .56, HF-1.62, 3, .8, lying=True); wbasket(W, HX-.95, HF-.28, .17, .2, '#d8a868', fill=['#f0863c','#ffd45c','#7cb85c'], y=.16)
bulbline(W, (HX+1.4, 1.95, HF-.05), (.55, 2.25, -3.3), 9, .30); W.cyl((.55,0,-3.3), .045, 2.3, '#c89c70', prof='wood'); W.cyl((.55,.6,-3.3), .055, .5, BL, prof='trim'); W.block(.55, -3.3, .12); lifering(W, .55, 1.35, -3.22, .20)
# bộ bàn đá: mặt đá dài trên hai chân, ghế đẩu đá
TX, TZ = .25, -1.38
W.box((TX,.435,TZ), (1.46,.09,.64), '#eceae0', 'stone', r=.03); W.add([box((TX,.485,TZ), .70,.006,.29,.005)], lambda P, n: mix('#dfe6e4', '#fbf8ee', ss(nz3(P, 5), -.3, .4)), 'stone', res=.5)
for s in (-1, 1): W.box((TX+s*.50,.20,TZ), (.20,.40,.42), '#c8d2d4', 'stone', 'stonewall'); W.box((TX+s*.50,.03,TZ), (.28,.06,.50), '#d8dcd8', 'stone')
W.block(TX, TZ, .73, .32); W.clear(TX-1.0, TX+1.0, TZ-1.0, TZ+.9); W.mark('mat', TX, .491, TZ)
W.box((TX+.02,.09,TZ-.66), (.62,.18,.44), '#3a84ac', 'wood'); W.deck(TX-.30, TX+.34, TZ-.88, TZ-.44, .18)      # bục gỗ cho Doozie
W.add(lathe(curve([(0,0), (.14,0), (.20,.16), (.15,.31), (0,.31)], 4), (-.98,0,-1.75), n=20), lambda P, n: np.where((np.abs(P[:,1]-.16) < .05)[:,None], hexrgb('#5fa6b8'), mix('#e0cca8', '#fff4dc', ss(n[:,1]*.6+n[:,2]*.5, -.3, .8))), res=.6); W.block(-.98, -1.75, .2)
# tổ kiến bé xíu cạnh chân bàn: ụ đất có cửa tròn
NX, NZ = -.10, -.92
W.clay([([ell((0,.02,0), .19,.075,.14), ell((-.02,.075,-.01), .115,.075,.09), ell((.09,.035,.05), .07,.04,.05)], lambda P, n: mix('#b07850', '#e8b888', ss(n[:,1]*.7+nz3(P,22)*.6, -.5, .7))), (ell((.015,.062,.078), .042,.046,.022,(-20,0,0)), '#5c3a34')], (NX, 0, NZ), voxel=.010, tris=900); W.mark('to', NX, 0, NZ); W.block(NX, NZ, .15, .12)
dots(W, [(NX+math.cos(a)*r_, .022, NZ+.03+math.sin(a)*r_*.6) for a, r_ in ((.2,.24),(.7,.22),(1.4,.21),(2.2,.24),(2.9,.23),(.45,.29),(1.9,.27))], .016, '#c89468')
W.add([cap((NX-.17,.02,NZ-.02), (NX-.20,.20,NZ-.02), .006)], '#8a6656', res=.25); W.add(extr([(0,0), (.10,.03), (0,.06)], .008, (NX-.20,.14,NZ-.02)), CO, res=.4)
# bệ chum gạo, vại sành quanh, rổ rá
CX, CZ = 1.42, -1.10; W.add([cyl((CX,-.02,CZ), (CX,.055,CZ), .34, n=26)], lambda P, n: mix('#c4ced2', '#f0eee4', ss(nz3(P, 6), -.3, .4)), 'stone', res=.7); W.block(CX, CZ, .33); W.clear(CX-.5, CX+.5, CZ-.4, CZ+.4); W.mark('chumdat', CX, .055, CZ)
W.add([ell((.98,.022,-.70), .15,.010,.075,(0,12,0))], lambda P, n: mix('#4fa458', '#a8dc6c', ss(np.abs(P[:,2]+.70), .0, .05)), 'foliage', res=.4); W.mark('lagao', .98, .034, -.70)      # chiếc lá có mấy hạt gạo rơi
vai(2.75, -2.25, 1.15, '#4a88a6', '#a8d4e0', band=CR); vai(3.32, -1.95, .82); vai(3.72, -2.5, .95, '#c87a54', '#f4c090'); wbasket(W, 2.95, -1.62, .19, .17, '#d8a868', fill='#fff2d0'); W.add([cyl((2.50,.03,-2.62), (2.50,.42,-2.78), .33, n=20)], '#d8a868', res=.4) if 0 else None
# nhà của Doozie: vách ván sơn xanh, mái tranh
W.house(3.15, -4.0, w=3.5, d=2.3, wh=2.0, rh=3.35, axis='x', wall=('clapboard', '#cfe8e6'), roof=('thatch', '#ffffff'), corner=CR, ridge='#d8b070'); W.door(2.35, -4.0, .82, 1.7, '#2f7f9c'); W.window(3.75, 1.12, -4.0, .95, .85, shutters=CO, glow=True); W.flowerbox(3.75, .60, -3.88, 1.05); lifering(W, 4.60, 1.30, -3.94, .19, '#e8604c'); W.steps(2.35, -3.75, 1.0, 1)
pt(W, 1.65, -3.55, .2, .3, '#4a88a6', fl='#ffd85a'); pt(W, 4.35, -1.35, .21, .3, '#e8a878', fl='#f58ab8'); pt(W, -1.10, -2.55, .18, .28, TE, fl='#ffd85a'); shr(W, -4.95, -1.15, .46, fl='#f8c0d0'); shr(W, 5.35, -1.5, .46, fl='#fff0b0'); shr(W, -.55, -4.35, .40, fl='#ffe08a'); shr(W, 1.25, -4.55, .42, fl='#f8c0d0')
palm(W, -5.4, -3.6, 1.15); palm(W, .95, -5.0, 1.05); palm(W, 5.75, -4.6, 1.2); bam(W, -5.9, -2.0, .85, 4); W.rock(-.75, -4.9, .30, '#f0ece0'); W.rock(1.9, -5.3, .36, '#f0ece0')
oc(-1.35, -.62); oc(2.35, -.60, .08, '#fff0e0', '#f0c090'); saobien(-2.1, -.72); oc(3.55, -.75, .09, '#d8e8f8', '#8ab8d8'); saobien(4.6, -.62, .10, '#f2b84c')
sailship(W, -.3, -17, -.12, .95, sail='#fff2dc', yaw=10); fishboat(W, 3.0, -11.5, -.12, 2.3, yaw=14); dao(-7.5, -30, 4.2, 2.6, 3); dao(6.5, -36, 5.4, 3.4, 5)
# ═════ b · nhà học bên biển
W.zone('b'); bai(-6.2, 6.2, -4.9, -.25, 9)
RF, RD = -.62, 2.65; ZB = RF-RD+.04; FY = .08
W.room(.15, RF, w=5.6, d=RD, h=2.24, wall=('plaster', '#ffeccc'), floor=('deck', '#f6dcc0'), roof=('thatch', '#ffffff'), rtype='shed', back_window=[(-.20,1.36,1.25,.92)], side=.45, posts=BL, beam=CR, fy=FY, oh=.34, ridge='#d8b070')
W.box((.15,.035,RF+.20), (2.2,.07,.34), '#c89468', 'wood')
W.curtain(-.05-.15, 1.38, ZB, 1.55, 1.05, '#f2a890'); W.shelf(-2.12, ZB+.17, 1.05, 1.62, .30, 4, fill='books'); W.picture(-1.22, 1.52, ZB, .42, .34, 'sea'); clockL(W, -1.22, 1.98, ZB+.02, .13) if 0 else None
W.wallshelf(1.95, 1.72, ZB, 1.35, 'mix'); W.picture(2.62, 1.22, ZB, .34, .42, 'boat')
W.box((2.35,.28,ZB+.36), (.92,.40,.56), '#4f94a8', 'wood'); W.box((2.35,.50,ZB+.36), (.98,.06,.62), '#e0b07c', 'wood'); cushion(W, 2.15, .53, ZB+.36, CO, .18); cushion(W, 2.55, .53, ZB+.36, YE, .18); W.block(2.35, ZB+.36, .5, .32)
W.rug(.2, -1.55, 3.9, 1.35, '#4f9ab0', '#fff2dc', '#f2a45c', y=FY+.012)
DX, DZ = -1.12, -1.72; W.table(DX, DZ, 1.24, .56, .50, col='#e0b07c', id='banhoc', leg=BL); W.box((DX,FY+.09,DZ-.60), (.66,.18,.42), TE, 'wood'); W.deck(DX-.32, DX+.32, DZ-.80, DZ-.40, FY+.18)
YB = FY+.50; W.add([cyl((DX-.48,YB,DZ-.12), (DX-.48,YB+.03,DZ-.12), .075), cap((DX-.48,YB+.03,DZ-.12), (DX-.48,YB+.26,DZ-.12), .012)], BL, res=.4); W.add([cyl((DX-.48,YB+.24,DZ-.12), (DX-.48,YB+.36,DZ-.12), .105, .055, n=18)], '#ffd880', 'glow', res=.5)
W.books(DX+.47, YB, DZ-.10, 4, .72, lying=True); W.add(lathe([(.04,0), (.05,.11), (.036,.11), (.034,.02)], (DX+.28,YB,DZ-.17)), CO, res=.4); W.add([cap((DX+.28+a*.02,YB+.04,DZ-.17), (DX+.28+a*.05,YB+.20,DZ-.17+b*.02), .008) for a, b in ((-1,0),(1,1),(0,-1))], YE, res=.3)
W.mark('bangdat', 1.22, FY, -2.28); W.block(1.22, -2.28, .56, .16)
lampL(W, -1.15, 1.92, -1.9); lampL(W, 1.25, 1.98, -1.75, '#f27a6a'); W.lantern(-2.35, 1.72, RF+.02, .11); W.lantern(2.65, 1.72, RF+.02, .11, YE)
hangpot(W, -1.55, 1.56, RF+.06, '#f58ab8'); hangpot(W, 1.9, 1.56, RF+.06, '#ffd45c', c=BL)
bulbline(W, (2.95, 2.18, RF), (4.9, 1.9, -1.5), 7, .25); W.cyl((4.9,0,-1.5), .04, 1.95, '#c89c70', prof='wood'); W.block(4.9, -1.5, .1); W.sign('Nhà Học', (-3.55, 1.02, -1.0), .95, .32, bg=BL, post=True)
den(-4.5, -1.35, 1.35); den(3.7, -.80, 1.25, '#f27a6a'); pt(W, 3.2, -.72, .19, .28, TE, fl='#ffd85a'); pt(W, -2.98, -.70, .19, .28, '#e8a878', fl='#f58ab8'); vai(-3.35, -1.75, 1.0); vai(3.5, -1.7, .95, '#4a88a6', '#a8d4e0', band=CR)
shr(W, -4.75, -2.3, .5, fl='#f8c0d0'); shr(W, 4.4, -2.5, .5, fl='#fff0b0'); palm(W, -4.3, -4.0, 1.2); palm(W, 4.35, -4.1, 1.15); palm(W, 5.9, -3.0, 1.0); W.tree(-6.1, -3.8, 1.0); W.fence(3.2, -3.4, 5.6, -3.4, 'rope'); W.fence(-6.0, -2.9, -3.2, -2.9, 'rope')
fishboat(W, -5.2, -10.5, -.12, 2.3, hull='#e8a04c', yaw=-14); dao(1.0, -31, 4.6, 2.8, 8); haidang(5.6, -21, 1.25, -.1); dao(5.6, -21.5, 2.2, .75, 12); oc(-3.9, -.55); saobien(4.35, -.60); oc(2.95, -.42+0, .08, '#fff0e0', '#f0c090') if 0 else None
# ═════ c · bãi cát hoàng hôn
W.zone('c'); GX = 1.05; bai(-6.0, 7.0, -6.0, .02, 14)
gia_sach(W, GX, -1.55, wood_=('#c8986c', '#946a54'), kieu='da')
UX, UZ = -2.75, -2.75      # dù che, khăn trải, phao, xô xẻng
W.add([cap((UX,0,UZ), (UX+.10,2.15,UZ), .032)], CR, 'trim', res=.4); W.block(UX, UZ, .12)
for k in range(10): a0, a1 = 2*math.pi*k/10, 2*math.pi*(k+1)/10; W.mesh([(UX+.10,2.30,UZ)]+[(UX+.10+math.cos(a)*r_,y_,UZ+math.sin(a)*r_) for r_, y_ in ((.62,2.16),(1.15,1.84)) for a in (a0, a1)], [(0,1,2),(1,3,4,2)], ('#4a9ac0', CR)[k%2], 'roofo', flip_to=(0,1,0), bake=False); W.mesh([(UX+.10,2.28,UZ)]+[(UX+.10+math.cos(a)*1.15,1.82,UZ+math.sin(a)*1.15) for a in (a0, a1)], [(0,1,2)], ('#7ab8d4', '#ffeedd')[k%2], 'roofo', flip_to=(0,-1,0), bake=False)
W.ball((UX+.10,2.33,UZ), .05, YE); W.box((UX-.55,.035,UZ+.30), (.72,.03,1.25), '#5aa6bc'); [W.box((UX-.55,.0385,UZ+q), (.72,.03,.10), CR) for q in (-.1,.25,.6)]; cushion(W, UX-.55, .05, UZ-.18, YE, .19)
W.add(ring((UX+.72,.075,UZ+.35), .20, .075, axis='y', n=22), lambda P, n: np.where((np.sin(np.arctan2(P[:,2]-UZ-.35, P[:,0]-W.x0*(np.abs(P[:,0]).mean() > 8)-UX-.72)*4) > 0)[:,None], hexrgb('#f07a64'), hexrgb('#fffaf0')), res=.5); W.block(UX+.72, UZ+.35, .26)
def lau(x, z, s=1.0):      # lâu đài cát
    t = lambda a, b, h, r_: [cyl((x+a*s,0,z+b*s), (x+a*s,h*s,z+b*s), r_*s, r_*.82*s, n=14), cyl((x+a*s,h*s,z+b*s), (x+a*s,(h+.13)*s,z+b*s), r_*.95*s, .008, n=14)]
    W.add([ell((x,.02,z), .62*s,.07,.42*s), box((x,.14*s,z), .30*s,.13*s,.15*s,.02)]+t(-.32,.05,.34,.115)+t(.32,.05,.34,.115)+t(0,-.12,.50,.13), lambda P, n: mix('#d8b478', '#fbe6b4', ss(n[:,1]*.5+n[:,2]*.5+nz3(P,14)*.3, -.3, .8)), 'stone', res=.6); W.add(ell((x,.10*s,z+.155*s), .06*s,.09*s,.012), '#a8805c', res=.4)
    for a, h, c in ((-.32,.47,BL), (.32,.47,YE), (0,.63,CO)): q = .05 if a else -.12; W.add(cap((x+a*s,h*s,z+q*s), (x+a*s,(h+.15)*s,z+q*s), .006), BR, res=.25); W.add(extr([(0,0), (.10*s,.03*s), (0,.06*s)], .008, (x+a*s,(h+.09)*s,z+q*s)), c, res=.4)
    W.block(x, z, .55*s, .36*s)
lau(4.55, -1.62, 1.0); W.add(lathe([(.075,0), (.105,.17), (.09,.17), (0,.15)], (3.72,0,-1.05)), BL, res=.45); W.add([cap((3.92,.02,-.95), (4.12,.06,-.90), .012), ell((4.17,.05,-.89), .05,.012,.035)], CO, res=.4); W.block(3.72, -1.05, .12)
basketboat(W, 3.65, -3.35, 0, .70, tilt=62, yaw=-14); W.block(3.65, -3.3, .7, .3)
W.add([cap((-4.55,.12,-1.55), (-3.55,.13,-1.65), .115, .095), cap((-3.95,.16,-1.6), (-3.72,.36,-1.72), .045, .02)], lambda P, n: mix('#a88a78', '#e4ccb0', ss(np.sin(P[:,1]*80+P[:,0]*4)*.4+n[:,1]*.6, -.3, .8)), 'wood', res=.5); W.block(-4.05, -1.6, .55, .16)
PX = -.35; [W.cyl((x, -.6, z), .055, 1.05, '#c89c70', prof='wood') for x in (PX-.5, PX+.5) for z in (-6.0, -7.4, -8.8)]; W.box((PX,.16,-7.2), (1.15,.07,3.6), '#e8c49c', 'wood', 'deck')      # cầu gỗ nhỏ ra biển
sailship(W, -2.6, -11.5, -.12, 1.25, hull='#3f7a9c', sail='#cfe6f6', yaw=-8); fishboat(W, 5.9, -12.5, -.12, 2.5, yaw=12); buoy(W, 2.4, -9.0, -.16, .9); dao(-9.0, -30, 4.8, 2.8, 21); dao(4.2, -34, 5.2, 3.2, 23); haidang(9.0, -24, 1.3, .2); dao(9.0, -24.5, 2.6, .8, 25)
palm(W, -5.1, -3.4, 1.3); palm(W, 5.75, -3.6, 1.25); palm(W, 2.55, -5.0, 1.05); W.tree(7.9, -4.6, 1.0); shr(W, -5.5, -1.3, .46, fl='#f8c0d0'); shr(W, 6.0, -1.5, .48, fl='#fff0b0'); shr(W, 6.9, -2.6, .5, fl='#f8c0d0'); reeds(W, -4.2, -3.9, 9, .75); reeds(W, 4.9, -3.6, 8, .7)
den(-1.55, -3.35, 1.45); den(2.95, -2.45, 1.4, '#f27a6a'); den(5.3, -.75, 1.25); W.rock(-3.6, -4.6, .34, '#f0ece0'); W.rock(1.35, -4.9, .30, '#f0ece0'); W.rock(5.1, -4.9, .40, '#f0ece0')
for x, z, s, c, d in ((-3.3,-.62,.11,'#ffd8c8','#f0a090'), (-.75,-2.75,.12,'#fff0e0','#f0c090'), (3.35,-.72,.10,'#d8e8f8','#8ab8d8'), (-4.7,-.72,.10,'#fff0e0','#f0a090'), (.35,-3.4,.13,'#ffd8c8','#f0a090'), (4.6,-.60,.09,'#e8d8f4','#b89ad0'), (2.4,-3.45,.12,'#d8e8f8','#8ab8d8')): oc(x, z, s, c, d)
saobien(-2.15, -.62, .13); saobien(1.75, -3.1, .13, '#f2b84c'); saobien(4.05, -2.35, .12, '#e87a94')
# hàng cây ở hai quãng giữa các khu
W.zone('all', 0)
for x, z, s in ((-6.6,-5.4,1.1), (-5.2,-5.9,.95), (6.4,-5.6,1.05), (-19.5,-4.2,1.2), (-20.8,-2.8,1.0), (20.6,-4.4,1.2), (22.0,-2.6,1.0)): W.tree(x, z, s)
for x, z, s in ((-18.4,-5.2,1.2), (7.0,-3.2,1.1), (19.8,-5.6,1.2)): palm(W, x, z, s)
W.mountains('low', amp=.8)
W.finish(bake='nobake' not in sys.argv)
