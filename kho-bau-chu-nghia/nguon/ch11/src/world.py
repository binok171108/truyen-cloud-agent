# Chương 11 · Gần mực thì đen, gần đèn thì sáng.  a: phòng thủ công nhà Én, tường bạc hà, giá treo năm khung tranh, bàn đèn dầu và lọ mực (x -12) · b: sân chơi trong xóm có cầu trượt, tường tranh, ba thùng rác (x 0) · c: vườn oải hương có xích đu, tổ ong, cối xay gió, Cuốn Sách Cổ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch11', zones=dict(a=-12, b=0, c=12), theme='lavender', seed=111, path='tiles')
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR, TIM = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#a8785c', '#8a78c4'
def oai(x, z, s=1.0, n=7, y=None, seed=1):      # một bụi oải hương: lá xanh bạc, bông tím
    y = W.h(W.x0+x, z) if y is None else y; r = np.random.default_rng(seed+int(abs(x)*97+abs(z)*31))
    W.add([ell((x,y+.09*s,z), .17*s,.12*s,.15*s)], lambda P, n: mix('#4c8a6c', '#a8cc84', ss(n[:,1], -.3, .9)), 'foliage', res=.34)
    A = [(k*2.399, .30+.55*math.sqrt((k+.5)/n)) for k in range(n)]; T = [(x+math.cos(a)*q*.30*s, y+(.36+r.uniform(-.04,.05)-.10*q)*s, z+math.sin(a)*q*.24*s) for a, q in A]
    V_, F_ = [], []
    for t in T:      # mỗi bông: tháp năm cạnh phình giữa
        d = ((t[0]-x)*.24, (t[2]-z)*.24); L = [(-.20,.008), (.0,.020), (.07,.031), (.155,.004)]; o = len(V_)
        for h_, q in L:
            for k in range(5): a = k*1.2566; V_.append((t[0]+d[0]*h_/.13*(1 if h_ > 0 else .9)+math.cos(a)*q*s, t[1]+h_*s, t[2]+d[1]*h_/.13+math.sin(a)*q*s))
        F_ += [(o+l*5+k, o+(l+1)*5+k, o+(l+1)*5+(k+1)%5, o+l*5+(k+1)%5) for l in range(3) for k in range(5)]
    W.mesh(V_, F_, lambda P, n: mix('#7cac74', mix('#7a5cc0', '#c8a8f4', ss(n[:,1]*.5+n[:,2]*.4, -.4, .9)), ss(P[:,1]-y, .33*s, .36*s)), 'foliage', smooth_=True)
def hu(x, y, z, r, h, c, nap=CR, n=9):      # hũ màu nhẹ: thân, nắp nhô (60 tam giác)
    for y0, y1, q, cc in ((y, y+h, r, c), (y+h, y+h+.028, r*1.06, nap)):
        A = [(math.cos(k*2*math.pi/n)*q, math.sin(k*2*math.pi/n)*q) for k in range(n)]; V_ = [(x+a, y0, z+b) for a, b in A]+[(x+a, y1, z+b) for a, b in A]+[(x, y1, z)]
        W.mesh(V_, [(k, n+k, n+(k+1)%n, (k+1)%n) for k in range(n)]+[(n+k, 2*n, n+(k+1)%n) for k in range(n)], cc, 'prop')
def luong(x0, x1, z, w=.30, h=.46, seed=1, dens=9):      # luống oải hương dài: gò xanh, ngọn tím gợn từng bụi
    nx = max(6, int((x1-x0)*dens)); prof = [(-1,0), (-.98,.34), (-.70,.80), (-.22,1.0), (.22,1.0), (.70,.80), (.98,.34), (1,0)]; V_ = []; r = np.random.default_rng(seed); j_ = r.uniform(.88, 1.12, nx+1)
    for i in range(nx+1):
        x = x0+(x1-x0)*i/nx; b = (.80+.24*abs(math.sin(x*3.6+seed)))*j_[i]; e = min(1, min(i, nx-i)*.6+.25); y = W.h(W.x0+x, z)
        for k, (a, c) in enumerate(prof): V_.append((x+r.uniform(-.02,.02), y-.03+h*c*b*e+(r.uniform(-.03,.03) if 1 < k < 6 else 0), z-a*w*(.86+.14*b)))
    m = len(prof); F_ = [(i*m+k, (i+1)*m+k, (i+1)*m+k+1, i*m+k+1) for i in range(nx) for k in range(m-1)]
    W.mesh(V_, F_, lambda P, n: mix(mix('#5a9470', '#9a7cd8', ss(P[:,1]-W.h(W.x0+x0, z)+nz3(P, 5)*.10, h*.22, h*.55)), '#d0b4f8', ss(P[:,1]-W.h(W.x0+x0, z)+nz3(P, 11)*.10, h*.70, h*1.05)), 'foliage', smooth_=True, flip_to=(0,.8,.6)); W.clear(x0-.1, x1+.1, z-w-.1, z+w+.1)
# ═════ a · phòng thủ công nhà Én
W.zone('a'); FL = .05
W.room(.1, -.42, w=6.5, d=2.95, h=2.42, wall=('plaster', '#c2ecdc'), floor=('planks', '#f2d4ac'), roof=('shingle', '#8f8ad0'), rtype='shed', posts=CR, beam=CR, side=.80, ceiling='#f4ece0'); ZW = -3.37+.04
W.box((.1,.40,ZW+.0), (6.46,.72,.05), '#58b0ac', 'wood'); W.box((.1,.78,ZW+.03), (6.5,.06,.10), CR, 'trim')
for k in range(16): W.box((-2.92+.403*k,.40,ZW+.032), (.022,.66,.02), '#3f8684', 'wood')
for sx in (-1, 1): X_ = .1+sx*3.25; W.mesh([(X_,2.42,-3.37),(X_,2.42,-.42),(X_,2.98,-3.37)], [(0,1,2)], '#c2ecdc', 'architecture', 'plaster', flip_to=(-sx,0,0))
W.sign('Nhà Én', (1.15, 2.80, .06), 1.5, .40, bg='#3c80a6')
# giá treo tranh: hai trụ, xà ngang, năm móc
RX, RZ, HY = .1, -2.62, 1.90
for s in (-1, 1):
    W.add([cap((RX+s*1.80,FL,RZ), (RX+s*1.80,HY+.12,RZ), .038), cap((RX+s*1.80,FL+.02,RZ-.26), (RX+s*1.80,FL+.02,RZ+.26), .034), cap((RX+s*1.80,.42,RZ), (RX+s*1.80,.08,RZ+.22), .022)], '#c88c58', 'wood', res=.45); W.ball((RX+s*1.80,HY+.16,RZ), .058, YE); W.block(RX+s*1.80, RZ, .06, .28)
W.add([cap((RX-1.92,HY,RZ), (RX+1.92,HY,RZ), .030)], '#c88c58', 'wood', res=.45)
for k in range(5): x = RX+(k-2)*.68; W.add(ring((x,HY-.035,RZ+.034), .022, .007, axis='x'), YE, res=.4); W.mark(f'moc{k+1}', x, HY-.055, RZ+.045)
# bàn thủ công: đèn dầu, lọ mực, giấy trắng, cốc bút
TX, TZ = .1, -1.32; TY = W.table(TX, TZ, 1.75, .66, .50, id='ban', col='#e8b884'); W.box((TX,TY+.004,TZ+.02), (1.62,.008,.56), '#6ab0b4'); W.rug(TX, TZ+.30, 3.1, 1.35, '#8f86d0', '#fff2dc', '#f0a08c')
W.add(lathe([(.044,0),(.052,.11),(.044,.11),(.04,.02)], (TX-.74,TY,TZ-.20)), CO, res=.42); W.add([cap((TX-.74+a*.018,TY+.03,TZ-.20), (TX-.74+a*.045,TY+.22,TZ-.20+b*.02), .009) for a, b in ((-1,0),(1,1),(0,-1),(.4,.6))], YE, res=.3)
W.box((TX-.44,TY+.022,TZ-.22), (.24,.044,.16), '#f29eb6'); W.box((TX-.43,TY+.060,TZ-.22), (.22,.032,.15), '#8fd0e0'); W.box((TX-.44,TY+.090,TZ-.22), (.21,.028,.14), YE)
# trái: kệ lọ màu, cửa sổ; phải: kệ vải và hộp, cửa sổ
W.shelf(-2.42, -3.14, 1.15, 1.18, .34, 3, '#e8c08c', fill='none')
COLS = ['#e8604c', '#f2a43c', '#ffd85a', '#6cc070', '#3f9ab0', '#4a78c0', '#8f6cc8', '#f08ab0', '#f6f0e4']; k = 0
for r_ in range(3):
    for i in range(6): y = .115+r_*.377; h_ = .15+.02*((i+r_)%3); hu(-2.86+.176*i, y, -3.06, .066, h_, COLS[(k*4+r_)%9]); k += 1
W.shelf(2.62, -3.14, 1.15, 1.18, .34, 3, '#e8c08c', fill='boxes')
for x, c in ((-2.42, '#f4b0a4'), (2.62, '#f6cc74')): W.window(x, 1.80, -3.37, .82, .78); W.curtain(x, 1.80, ZW, .86, .80, c)
vaseL(W, -2.70, 1.235, -3.12, '#4a88a6', '#b48af0', 1.1); W.books(-2.16, 1.235, -3.12, 5, 1.0); wbasket(W, 2.38, -3.12, .13, .14, '#d8a868', fill='#8f6cc8', y=1.235); vaseL(W, 2.92, 1.235, -3.12, CO, '#ffd85a', 1.1)
W.bunting((-1.72,2.32,ZW+.10), (1.92,2.32,ZW+.10), 15, .16)
# giá vẽ có tranh vườn oải hương, giỏ len, hộp giấy cuộn, đệm ngồi
EX, EZ = -2.68, -1.55
W.add([cap((EX+s*.30,FL,EZ+.14), (EX+s*.06,1.32,EZ-.10), .022) for s in (-1,1)]+[cap((EX,FL,EZ-.34), (EX,1.20,EZ-.12), .020), cap((EX-.30,.52,EZ+.10), (EX+.30,.52,EZ+.10), .022)], BR, 'wood', res=.42); W.box((EX,.84,EZ+.045), (.64,.60,.035), CR, rot=(-9,0,0)); W.box((EX,.96,EZ+.050), (.56,.28,.03), '#bfe4f4', rot=(-9,0,0))
for i, (y, c) in enumerate(((.80,'#8cc878'), (.73,'#9a7cd8'), (.67,'#c4a4f0'), (.61,'#7a5cc0'))): W.box((EX,y,EZ+.092+.010*i), (.56,.066,.02), c, rot=(-9,0,0))
W.add([ell((EX+.16,1.02,EZ+.062), .045,.045,.010)], YE, res=.4); W.block(EX, EZ, .32, .26)
wbasket(W, 2.95, -1.62, .20, .20, '#d8a868', fill='#f08ab0'); W.block(2.95, -1.62, .22)
for i, c in enumerate((CO, '#5a9cc0', YE, '#8f6cc8')): W.add([cap((3.02+.035*i-.05,FL+.05,-2.55), (2.98+.10*i-.14,.92-.05*(i%2),-2.62), .036)], c, res=.42)
W.cyl((3.02,FL,-2.55), .15, .34, '#4a88a6', r2=.17); W.block(3.02, -2.55, .18)
stool(W, -1.72, -2.42, '#4a88a6', .34); W.obs.pop(); W.block(-1.62, -2.42, .17)
lampL(W, -2.05, 2.42, -1.05, '#f2a84c', .36); lampL(W, 2.35, 2.42, -1.05, '#e87a64', .36)
# ngoài nhà: cột tổ én, giàn dây leo, xe hoa, oải hương, nhà hàng xóm
W.add([cap((-4.25,0,-1.85), (-4.25,1.55,-1.85), .045)], '#c88c58', 'wood', res=.42); W.box((-4.25,1.72,-1.85), (.44,.38,.36), '#f6d27c', 'wood'); W._roof(-4.53, -3.97, -1.60, -2.10, 1.90, 2.16, 'x', .06, 'shingle', '#e87a64'); W.add(ell((-4.25,1.74,-1.665), .075,.075,.012), '#5a4668', res=.5); W.box((-4.25,1.60,-1.62), (.20,.025,.10), CR); W.block(-4.25, -1.85, .1)
climb(W, line((-3.28,.3,-.36), (-3.24,2.35,-.38), 8)+line((-3.1,2.50,-.10), (-1.7,2.54,-.10), 5), .13, '#b48af0', n=2); climb(W, line((3.42,.3,-.36), (3.42,1.7,-.38), 6), .12, '#f58ab8', n=2)
CX, CZ = 4.55, -1.45; W.box((CX,.50,CZ), (1.10,.12,.60), '#3c80a6', 'wood'); W.box((CX,.60,CZ+.28), (1.10,.12,.05), '#4a90b4', 'wood'); W.add(ring((CX-.30,.24,CZ+.36), .22, .030, axis='z')+[cap((CX-.30-.2*math.cos(a),.24-.2*math.sin(a),CZ+.36), (CX-.30+.2*math.cos(a),.24+.2*math.sin(a),CZ+.36), .013) for a in (0,.785,1.571,2.356)], CR, res=.32); W.add([cap((CX+.5,.5,CZ+.2), (CX+.98,.66,CZ+.2), .024), cap((CX+.5,.5,CZ-.2), (CX+.98,.66,CZ-.2), .024), cap((CX+.40,.45,CZ+.2), (CX+.40,0,CZ+.2), .024)], BR, 'wood', res=.4); W.block(CX+.1, CZ, .68, .36); W.clear(CX-.7, CX+1.0, CZ-.4, CZ+.5)
for i, c in enumerate(('#f58ab8', '#ffd85a', '#ff8c78', '#fff4dc')): bloom(W, [(CX-.40+.27*i+.075*math.cos(a), .84+.05*math.sin(a*2), CZ+.12+.06*math.sin(a)) for a in np.arange(0,6.2,1.05)], .062, c); W.add([ell((CX-.40+.27*i,.72,CZ), .13,.12,.18)], lambda P, n: mix('#4a9a5c', '#a4d070', ss(n[:,1], -.3, .9)), 'foliage', res=.2)
for x, z, s in ((-3.75,-.92,.95), (-4.75,-1.05,1.1), (3.75,-.90,.9), (5.95,-1.1,1.1), (-5.0,-2.2,1.0)): oai(x, z, s)
W.house(-5.6, -6.4, w=3.2, d=2.6, wh=2.0, rh=3.4, axis='x', wall=('plaster', '#fbe4c4'), roof=('tiles', '#e88a70')); W.window(-6.3, 1.1, -6.4, .7, .75, shutters='#458a88', glow=True); W.door(-5.0, -6.4, .8, 1.7, '#3c80a6')
W.house(5.9, -6.0, w=3.0, d=2.6, wh=2.0, rh=3.5, axis='z', wall=('plaster', '#f6d4cc'), roof=('shingle', '#5f9ab4')); W.window(5.3, 1.1, -6.0, .7, .75, shutters='#3c80a6', glow=True); W.door(6.5, -6.0, .8, 1.7, '#8a5c9c')
W.tree(-5.9, -4.7, 1.15); W.tree(6.0, -4.5, 1.1); W.tree(-7.0, -3.4, 1.0); W.fence(-6.6, -2.9, -4.5, -2.9); W.fence(4.6, -2.9, 6.6, -2.9); pt(W, -3.62, -.35, .17, .26, '#4a88a6', fl='#ffd85a'); W.lamp(3.98, -2.35, 1.9, '#4f6a9c')
# ═════ b · sân chơi trong xóm
W.zone('b')
W.paving(-3.9, 4.0, -3.9, -.40, 'paving', '#f4e0d4')
MZ = -4.15; W.box((-1.35,.72,MZ), (4.3,1.44,.16), '#fbeedd', 'architecture', 'plaster'); W.box((-1.35,1.48,MZ), (4.46,.10,.26), '#d8705c', 'roof'); W.block(-1.35, MZ, 2.2, .15)      # tường tranh: đồi, mặt trời, cầu vồng, diều
q = MZ+.085; W.add([ell((-1.35+dx,.16,q), rx,ry,.012) for dx, rx, ry in ((-1.3,.80,.42),(1.35,.75,.36))], '#8cc878', res=.5); W.add([ell((-1.15,.10,q+.004), 1.05,.34,.012)], '#4f9a88', res=.5); W.box((-1.35,.06,q+.006), (4.2,.12,.03), '#4f9a88')
for i, c in enumerate(('#e8604c', '#f2a43c', '#ffd85a', '#5ab0a0', '#4a78c0')): W.add(tube([(-2.35+(.86-.10*i)*math.cos(a), .34+(.86-.10*i)*math.sin(a), q+.002) for a in np.linspace(.15,2.99,9)], .046), c, res=.35)
W.add([ell((.15,1.02,q), .17,.17,.012)]+[cap((.15+.21*math.cos(a),1.02+.21*math.sin(a),q), (.15+.27*math.cos(a),1.02+.27*math.sin(a),q), .016) for a in np.arange(0,6.2,.785)], '#ffc23c', res=.42); W.add(extr([(-.16,0),(0,.2),(.16,0),(0,-.24)], .014, (-.85,1.02,q)), '#8a78c4', res=.42); W.add(tube([(-.85,.78,q),(-.92,.68,q),(-.84,.60,q),(-.90,.50,q)], .010), '#e87a64', res=.35)
bloom(W, [(-1.75+.33*k, .30+.05*(k%2), q+.02) for k in range(7)], .062, '#fff4e4'); bloom(W, [(-1.6+.5*k, .20, q+.02) for k in range(5)], .055, '#f58ab8')
# cầu trượt nhà chòi
SX, SZ = 2.75, -2.75
for sx in (-1, 1):
    for sz in (-1, 1): W.cyl((SX+.50*sx,0,SZ+.38*sz), .050, 1.72, '#3c80a6', prof='trim')
W.box((SX,.86,SZ), (1.12,.08,.88), YE, 'trim'); W._roof(SX-.58, SX+.58, SZ+.46, SZ-.46, 1.74, 2.28, 'x', .14, 'shingle', '#e87a64'); W.box((SX,1.16,SZ-.40), (1.0,.42,.05), '#6cc0b4', 'trim'); W.box((SX+.51,1.16,SZ), (.05,.42,.72), '#6cc0b4', 'trim'); W.add([ell((SX,1.18,SZ-.37), .10,.10,.02)], CR, res=.42)
W.add([cap((SX-.17+.34*k,.0,SZ+.82), (SX-.17+.34*k,.88,SZ+.44), .028) for k in range(2)]+[cap((SX-.17,.18+.18*k,SZ+.74-.078*k), (SX+.17,.18+.18*k,SZ+.74-.078*k), .022) for k in range(4)], CO, 'trim', res=.42)
V_ = []; pr = [(-.24,.15),(-.22,.02),(0,0),(.22,.02),(.24,.15)]; LX = [(-.52,.88),(-.80,.78),(-1.15,.46),(-1.48,.20),(-1.78,.13),(-1.98,.13)]
for a, b in LX: V_ += [(SX+a, b+q_, SZ+p) for p, q_ in pr]
W.mesh(V_, [(i*5+k, i*5+k+1, (i+1)*5+k+1, (i+1)*5+k) for i in range(5) for k in range(4)], '#ff9a5c', 'trim', smooth_=True, two=True) if 0 else [W.mesh(V_, [t if s else tuple(reversed(t)) for t in [(i*5+k, i*5+k+1, (i+1)*5+k+1, (i+1)*5+k) for i in range(5) for k in range(4)]], '#ff9a5c' if s else '#e8804c', 'trim', smooth_=True) for s in (0, 1)]
W.add([cap((SX+LX[i][0],LX[i][1]+.16,SZ+s*.25), (SX+LX[i+1][0],LX[i+1][1]+.16,SZ+s*.25), .028) for i in range(5) for s in (-1,1)], YE, 'trim', res=.4); W.add([cap((SX-1.55,.17,SZ),(SX-1.55,0,SZ), .03)], BL, res=.4); W.block(SX-.72, SZ, 1.30, .48); W.block(SX, SZ+.66, .26, .22)
# ba thùng rác có hình
for k, (x, c, d) in enumerate(((-.62,'#3f8ab8','#2f6c98'), (.10,'#4aa078','#347c5c'), (.82,'#f0b43c','#c88c24'))):
    z = -1.72; W.add(lathe(curve([(0,.02),(.215,.02),(.232,.06),(.268,.54),(.288,.56),(.288,.60),(.256,.60),(.250,.55),(.21,.20),(0,.20)],2), (x,0,z)), lit(c, '#ffffff', .55, 2.6), 'trim', res=.55); W.add([cyl((x,.40,z),(x,.405,z), .238)], d, res=.5); W.add([box((x,.33,z+.262), .125,.125,.012,.03,(-4,0,0))], CR, res=.5); W.block(x, z, .29); W.mark(f'thung{k+1}', x, .62, z)
    if k == 0: W.add([box((x,.33,z+.276), .062,.080,.008,.006,(-4,0,0))], '#a8c4e8', res=.42); W.add([box((x,.37-.03*i,z+.286), .042,.005,.004,.002) for i in range(4)], BL, res=.35)
    if k == 1: W.add(extr([(-.034,-.085),(.034,-.085),(.034,.02),(.014,.05),(.014,.085),(-.014,.085),(-.014,.05),(-.034,.02)], .012, (x,.33,z+.278)), '#4aa078', res=.42)
    if k == 2: W.add([cap((x,.275,z+.278), (x,.385,z+.278), .046)], '#e8804c', res=.42); W.add(extr(star(.030,.013), .012, (x,.33,z+.318)), CR, res=.4)
# lò cò, thú nhún, ghế, cây
for i, (x, z, c) in enumerate(((-3.2,-1.35,'#f4a8a0'), (-3.2,-1.80,'#fce08c'), (-3.44,-2.25,'#a4d8e4'), (-2.96,-2.25,'#c4b0f0'), (-3.2,-2.70,'#a8dcb4'), (-3.2,-3.15,'#f4a8a0'))): W.box((x,.018,z), (.42,.012,.40), c, 'stone')
bulbline(W, (-3.95,2.15,-3.2), (1.0,2.5,-4.3), 7, .30); W.add([cap((-3.95,0,-3.2), (-3.95,2.2,-3.2), .040), cap((1.0,0,-4.35), (1.0,2.55,-4.35), .040)], '#5a7cb4', 'trim', res=.42); W.block(-3.95, -3.2, .08); W.block(1.0, -4.35, .08)
W.bench(4.75, -1.35, 1.15, '#3c80a6'); W.tree(4.75, -3.6, 1.25); W.tree(-5.2, -3.5, 1.2);
W.house(-.75, -7.4, w=3.2, d=2.6, wh=2.1, rh=3.6, axis='x', wall=('plaster', '#d4e6f4'), roof=('tiles', '#e07c6c')); W.window(-1.5, 1.6, -7.4, .7, .7, shutters='#e0a048'); W.house(4.3, -7.0, w=3.2, d=2.6, wh=2.1, rh=3.6, axis='z', wall=('clapboard', '#fff0c8'), roof=('shingle', '#7c86cc')); W.window(4.3, 1.4, -7.0, .8, .9, shutters='#3c80a6')
W.house(-7.4, -6.6, w=3.0, d=2.6, wh=2.0, rh=3.4, axis='x', wall=('plaster', '#f8d8d0'), roof=('shingle', '#4f94a8')); W.window(-7.9, 1.1, -6.6, .7, .7, shutters='#458a88')
pt(W, -4.4, -1.1, .20, .30, '#4a88a6', fl='#ffd85a'); shr(W, 5.9, -1.2, .46, fl='#fff0b0'); shr(W, -5.4, -1.3, .46, fl='#f8b8c8'); oai(-4.9, -.9, 1.0); oai(5.5, -.85, 1.0); oai(1.65, -4.1, 1.1); W.fence(-6.8, -2.5, -4.9, -2.5); W.lamp(3.95, -2.2, 1.9, '#4f6a9c') if 0 else None
# ═════ c · vườn oải hương
W.zone('c'); GX = 1.05; W.clear(1.8, 3.9, -1.6, -.1)
gia_sach(W, GX, -1.55, wood_=('#c8986c', '#946a54'), kieu='tre')
for i, z in enumerate((-3.55, -4.30, -5.15, -6.10, -7.20, -8.50)): luong(-7.2+.1*i, 7.4, z, .30+.03*i, .46+.03*i, i+3, (8,7,5,4,3.4,3)[i])
for x, z, s in ((-4.35,-.95,1.05), (-3.95,-1.20,.95), (5.05,-1.0,1.0), (5.50,-1.25,1.1), (3.35,-2.75,1.0), (-1.05,-2.80,1.05), (.15,-2.85,1.0)): oai(x, z, s)
# xích đu khung gỗ quấn hoa
HX, HZ = -2.75, -2.35
W.add([cap((HX+s*.88,0,HZ+t*.42), (HX+s*.80,1.92,HZ), .042) for s in (-1,1) for t in (-1,1)]+[cap((HX-.98,1.94,HZ), (HX+.98,1.94,HZ), .046)]+[cap((HX+s*.86,.55,HZ-.30), (HX+s*.86,.55,HZ+.30), .024) for s in (-1,1)], CR, 'trim', res=.42)
W.add([cap((HX+s*.40,1.92,HZ), (HX+s*.40,.44,HZ), .012) for s in (-1,1)], '#c8986c', res=.35); W.box((HX,.42,HZ), (.98,.06,.34), '#3c80a6', 'wood'); W.box((HX,.68,HZ-.17), (.98,.30,.04), '#4a90b4', 'wood', rot=(-8,0,0)); cushion(W, HX-.24, .45, HZ+.02, '#f29eb6', .16); cushion(W, HX+.24, .45, HZ+.02, YE, .16)
climb(W, line((HX-.98,2.00,HZ+.02), (HX+.98,2.00,HZ+.02), 8)+line((HX-.84,1.8,HZ+.08), (HX-.88,.5,HZ+.30), 6), 0.13, '#f58ab8', n=2); W.block(HX, HZ, .95, .46); W.clear(HX-1.1, HX+1.1, HZ-.5, HZ+.6)
# tổ ong ba tầng màu
for i, (x, c) in enumerate(((4.05,'#ffd85a'), (4.72,'#6cc0b4'), (5.39,'#f4a08c'))):
    z = -2.55-.1*(i%2); W.box((x,.10,z), (.46,.06,.40), BR, 'wood'); [W.box((x+s*.17,.04,z+t*.14), (.05,.10,.05), BR) for s in (-1,1) for t in (-1,1)]; [W.box((x,.24+.21*j,z), (.42,.19,.36), c if j%2 == 0 else CR, 'wood') for j in range(3)]; W.box((x,.785,z), (.50,.05,.44), '#5a7cb4', 'roof'); W.box((x,.175,z+.19), (.20,.03,.03), '#5a4668'); W.block(x, z, .26, .24)
# cối xay gió, nhà nhỏ, tường đá, cây bách
MX, MZ = -5.3, -11.2; my = W.h(W.x0+MX, MZ); W.add([cyl((MX,my-.2,MZ), (MX,my+3.0,MZ), 1.0, .72, n=20)], '#fff4e4', 'architecture', 'plaster', res=.8); W.add([cyl((MX,my+3.0,MZ), (MX,my+3.9,MZ), .86, .04, n=20)], '#e08070', 'roof', res=.8); W.box((MX,my+.6,MZ+.96), (.6,1.2,.10), BL, 'trim'); W.box((MX,my+2.0,MZ+.84), (.4,.5,.10), '#5a7cb4', 'trim')
for a in (.5, 2.07, 3.64, 5.21): c_, s_ = math.cos(a), math.sin(a); W.add([cap((MX,my+2.9,MZ+1.0), (MX+1.7*c_,my+2.9+1.7*s_,MZ+1.0), .045)], BR, res=.42); W.add(extr([(.35,.02),(1.65,.02),(1.65,.42),(.35,.36)], .03, (0,0,0), (0,0,math.degrees(a))), CR, 'trim', at=(MX,my+2.9,MZ+1.03), res=.5)
W.house(5.2, -11.0, w=4.0, d=3.0, wh=2.3, rh=4.0, axis='x', wall=('plaster', '#fbe0b8'), roof=('curvedtile', '#e88a70')); W.window(4.1, 1.35, -11.0, .8, .9, shutters='#6a7cc0', glow=True); W.window(6.3, 1.35, -11.0, .8, .9, shutters='#6a7cc0', glow=True); W.door(5.2, -11.0, .9, 1.9, '#3c80a6')
cyp(W, 2.4, -11.4, 1.25); cyp(W, -2.9, -11.8, 1.2); cyp(W, 8.0, -9.6, 1.2); cyp(W, -7.9, -9.8, 1.15); W.tree(6.9, -3.0, 1.2); W.tree(-6.3, -2.7, 1.15)
pt(W, 3.55, -.95, .19, .28, '#4a88a6', fl='#ffd85a'); shr(W, 6.0, -1.2, .46, fl='#fff0b0'); shr(W, -5.7, -1.0, .46, fl='#f8b8c8'); W.lamp(-4.55, -2.55, 1.9, '#4f6a9c'); W.rock(-5.2, -.75, .16)
W.zone('all', 0); forest_dry(W, 1.0, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
