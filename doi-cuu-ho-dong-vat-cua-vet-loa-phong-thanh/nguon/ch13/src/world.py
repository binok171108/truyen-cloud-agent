import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
BD = dict(ground=['#9cba62', '#b8cc78', '#86a85c'], far=['#7cae86', '#a4c89c'], hill=.9, leaf=['#3f7c74', '#6aa48c', '#9cc49c', '#cfe0b4'], grass=['#e8e49a', '#bccc78', '#8cb068', '#5c8c5c'], density=.8, flowers=dict(butter=1.1, daisy=.7, lavender=.4), mount=['#7ca4d0', '#a4c4e4', '#dceaf6'], bark=['#8a7c88', '#c4b0a4', '#f2e8d8'], edge='#d4c08c', beach=0)
W = World('/home/user/book/ch13', zones=dict(a=-12.5, b=0, c=12.5), theme='meadow', seed=13, path='board', theme_over=BD); W_init(W)
CR, BL, TE, RE, YE, GO, DA = '#fff6e2', '#3c80a6', '#458a88', '#e0604c', '#ffc84a', '#9a6c50', '#f2d2a0'
# khe suối dưới cầu treo ở khu b: đất thụt xuống, chỉ còn cây cầu bắc ngang
W.gfn = lambda x, z, y: y-1.75*float(ss(4.75-abs(x), 0, .75))*float(ss(z, -8.6, -7.2))
def vo(P, n, f=1):   # vỏ cây nhẵn, bong từng dải: kem, xám lam, cam đất
    a = nz3(P*np.array([3.2, .9, 3.2]), 1, 3); b = nz3(P*np.array([4.4, 1.3, 4.4]), 1, 8); c = mix('#b3a2b0', '#fbeeda', ss(n[:, 0]*.6+n[:, 2]*.55, -.7, .7)); c = mix(c, '#d99c74', ss(a, .20, .30)*.72); c = mix(c, '#98acb0', ss(b, .26, .36)*.70); return mix(c, '#fff8ea', ss(-a, .30, .42)*.5)
def thancay(q, r, n=14, step=.10):   # thân cong mượt, đủ điểm để vẽ vỏ: q = các điểm, r = bán kính
    C = np.array(curve([tuple(p) for p in q], 6)); t = np.linspace(0, len(q)-1, len(C)); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; m = max(3, int(L[-1]/step)); u = np.linspace(0, L[-1], m); C = np.stack([np.interp(u, L, C[:, i]) for i in range(3)], 1); R_ = np.interp(np.interp(u, L, t), range(len(r)), r); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    V_, F_ = [], []; e = np.array([0, 0, 1.]) if abs(T[0][2]) < .8 else np.array([1., 0, 0])
    for k in range(m):
        U_ = np.cross(T[k], e); U_ /= np.linalg.norm(U_); W_ = np.cross(U_, T[k]); V_ += [tuple(C[k]+(U_*math.cos(PI2*i/n)+W_*math.sin(PI2*i/n))*R_[k]) for i in range(n)]
    F_ = [(k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i) for k in range(m-1) for i in range(n)]; ob = W.mesh(V_, F_, vo, 'wood', smooth_=True); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free(); W._col(ob, vo(K(V(ob)), K(N(ob))))
def tan(pts, s=1.0): W.add([ell((x+a*s, y+b*s, z+c*s), .46*s, .27*s, .38*s) for x, y, z in pts for a, b, c in ((-.24, .06, .1), (.26, .16, -.06))], lambda P, n: mix('#467f78', '#b8d8ac', ss(n[:, 1]+nz3(P, 5)*.6, -.5, .9)), 'foliage', res=.30, bake=False)
def laru(pts, L=.30, n=7):   # lá bạch đàn hẹp, cong, treo rủ
    V_, F_ = [], []; r = W.rs
    for x, y, z in pts:
        for k in range(n):
            a, b = x+r.uniform(-.22, .22), z+r.uniform(-.10, .14); l = L*r.uniform(.7, 1.15); c = r.uniform(-.35, .35)*l; w = .024; i = len(V_); V_ += [(a, y, b), (a+c*.35-w, y-l*.45, b+.02), (a+c*.35+w, y-l*.45, b+.02), (a+c, y-l, b+.03)]; F_ += [(i, i+1, i+3, i+2)]
    W._two(V_, F_, lambda P, m: mix('#4c8a7c', '#c0dca4', ss(nz3(P, 7), -.5, .6)))
def caykoala(x, z, yf, S, yaw=-30, top=3.7, goc=None):   # cây có chạc: koala ngồi đúng chỗ (x, yf, z), ôm nhánh phía trước, lưng tựa nhánh sau
    a = math.radians(-yaw); d = np.array([math.cos(a), 0, math.sin(a)]); o = np.array([x, yf, z]); g = W.h(W.x0+x, z) if goc is None else goc; L = lambda q, y, e=0: tuple(o+d*q*S+np.array([e, y, 0]))
    A1, A2 = L(.152, 0), L(-.125, .02); m = L(.02, -.36); r = .040*S
    thancay([(x+.03, g-.1, z-.02), (x+.02, g+.5*(yf-g), z), m, L(.150, -.08), L(.152, .35), L(.152, 1.15), L(.24, top-yf)], [.25, .19, .165, r*1.12, r, r*.92, .05]); thancay([L(.0, -.42), L(-.055, -.22), A2, L(-.33, .75), L(-.50, top-yf-.3)], [.14, .125, .088, .062, .035], 12)
    W.add([ell(L(.01, -.112), .19, .105, .155)], vo, 'wood', res=1.0)
    e = [L(.24, top-yf), L(-.50, top-yf-.3)]; tan([(p[0]+q, p[1]+b, p[2]) for p in e for q, b in ((-.35, .05), (.35, .12), (0, .36))], 1.15); laru([(e[0][0]-.2, e[0][1]-.1, e[0][2]+.15), (e[0][0]+.4, e[0][1], e[0][2]+.15), (e[1][0]-.3, e[1][1]-.05, e[1][2]+.15), (e[1][0]+.2, e[1][1], e[1][2]+.12)], .34, 8); W.block(x, z, .34, .30); return L
def co(x, z, s=.6, n=12): coto(W, x, z, s, '#7c9c5c', '#ece49c', n)
def hoavang(x, z, s=.8):   # bụi keo Úc: chùm hoa tròn vàng bông
    y = W.h(W.x0+x, z); leafy(W, [(x-.32*s, y+.30*s, z), (x+.32*s, y+.32*s, z), (x, y+.56*s, z-.05)], .34*s, ('#4c8a70', '#a4c884'), res=.34); r = W.rs
    [W.ball((x+math.cos(a)*q*.55*s, y+(.32+.50*math.sin(a)*q)*s, z+.27*s), .055*s, r.choice(('#ffd23c', '#ffe27a')), res=.26) for a, q in ((r.uniform(.05, 3.1), r.uniform(.35, 1.0)) for _ in range(11))]; W.block(x, z, .4*s, .3*s)
def cay(x, z, s=1.0, H=3.4, y=None):   # bạch đàn gần: thân vỏ bong, tán từng cụm có lá rủ
    y = W.h(W.x0+x, z) if y is None else y; k = W.rs.choice((-1, 1)); j = (x+k*.10*s, y+H*.52, z); T = [(x+k*.62*s, y+H*.80, z+.05), (x-k*.66*s, y+H*.86, z-.1), (x+k*.05*s, y+H*1.02, z)]
    thancay([(x, y-.05, z), (x+k*.03, y+H*.25, z), j, T[2]], [.17*s, .135*s, .115*s, .04*s], 10, .22); [thancay([j, ((j[0]+t[0])/2, (j[1]+t[1])/2-.05, z), t], [.08*s, .06*s, .035*s], 7, .3) for t in T[:2]]
    r = W.rs; pts = [(t[0]+a*s, t[1]+b*s, t[2]+c*s, q*s) for t in T for a, b, c, q in ((-.28, .02, .10, .30), (.28, .06, .06, .32), (0, .20, -.04, .34), (.02, .02, .20, .24))]
    W.add([ell((a, b, c), q, q*.62, q*.8) for a, b, c, q in pts], lambda P, n: mix('#41807a', '#c0dcac', ss(n[:, 1]+nz3(P, 6)*.7, -.6, .95)), 'foliage', res=.40, bake=False); laru([(a, b-.08, c+.12) for a, b, c, q in pts[::2]], .26*s, 5); W.clear(x-.25, x+.25, z-.2, z+.2); W.block(x, z, .22*s)
def bang(x, z, s=1.0, H=3.1, y=None): bachdan(W, x, z, s, y=y, H=H)
# ── a · trạm chăm thú: nhà gỗ mái tôn xanh có hiên, võng, bảng tin bên trái, koala trong chạc cây bên phải
W.zone('a')
X, Z = -1.30, -2.25; w_, d_ = 3.1, 1.5
W.box((X, .86, Z-d_/2), (w_, 1.72, d_), '#ffe6a8', 'architecture', 'clapboard'); W.box((X, .08, Z-d_/2), (w_+.12, .18, d_+.1), '#c8b8a8', 'stone')
for s in (-1, 1): W.box((X+s*w_/2, .88, Z+.01), (.12, 1.70, .10), CR, 'trim')
W.door(X+.10, Z+.03, .62, 1.30, col=BL); W.window(X-.95, .95, Z+.03, .66, .62, shutters=TE); W.window(X+1.05, .95, Z+.03, .60, .62, shutters=TE)
def ton(x0, x1, z0, y0, z1, y1):   # mái tôn lượn sóng
    n = int((x1-x0)/.06); V_ = [(x0+(x1-x0)*k/n, y+.018*(k % 2), z) for z, y in ((z0, y0), (z1, y1)) for k in range(n+1)]; W.mesh(V_, [(k, k+1, n+2+k, n+1+k) for k in range(n)], lambda P, m: mix('#4f97a4', '#a8dcd8', ss(np.sin((P[:, 0])*104.7), -.4, 1)*.75+.1), 'trim', flip_to=(0, 1, 0)); W.box(((x0+x1)/2, y0-.02, z0), (x1-x0+.06, .07, .05), CR, 'trim')
ton(X-w_/2-.25, X+w_/2+.25, Z+.12, 1.80, Z-d_/2, 2.42); W.mesh([(X-w_/2-.25, 1.80, Z-d_-.1), (X+w_/2+.25, 1.80, Z-d_-.1), (X+w_/2+.25, 2.42, Z-d_/2), (X-w_/2-.25, 2.42, Z-d_/2)], [(0, 1, 2, 3)], '#4f97a4', 'trim', flip_to=(0, 1, -.5))
for s in (-1, 1): W.mesh([(X+s*w_/2, 1.70, Z), (X+s*w_/2, 1.70, Z-d_), (X+s*w_/2, 2.38, Z-d_/2)], [(0, 1, 2)], '#ffe6a8', 'architecture', flip_to=(s, 0, 0))
ton(X-w_/2-.25, X+w_/2+.25, Z+1.02, 1.48, Z+.04, 1.76)
W.box((X, .05, Z+.52), (w_+.3, .10, 1.0), '#ffffff', 'wood', 'deck'); W.deck(X-w_/2-.15, X+w_/2+.15, Z+.02, Z+1.02, .10)
for q in (-1, -.36, .36, 1): W.box((X+q*w_/2, .80, Z+.95), (.075, 1.40, .075), CR, 'trim')
W.sign('Trạm Bạch Đàn', (X+.02, 1.63, Z+1.08), 1.55, .30, bg=TE, edge='#2f6664')
W.box((X+1.02, .46, Z+.32), (.78, .05, .42), '#e0b078', 'wood', 'planks'); [W.box((X+1.02+a*.34, .27, Z+.32), (.05, .36, .34), GO, 'wood') for a in (-1, 1)]; W.deck(X+.63, X+1.41, Z+.11, Z+.53, .485); basket(W, X+.88, Z+.30, .13, .15, fill='#8cc4c8'); W.pot(X+1.20, Z+.32, .08, .13, '#d98a5c', fl='#ffd85a'); W.barrel(X-1.25, Z+.40, .19, .48, TE); W.pot(X-.72, Z+.42, .13, .22, '#d98a5c', fl='#ffd23c')
W.block(X, Z-.25, w_/2+.12, 1.28)
W.mark('gia', -3.85, .012, -.62); W.clear(-4.6, -3.1, -1.2, -.1)
# võng căng giữa hai gốc bạch đàn bên trái
bang(-6.75, -1.7, 1.0, 3.1); bang(-4.75, -2.35, .95, 3.0)
HV = [(-6.62+1.80*t, .92-.42*math.sin(math.pi*t), -1.62-.60*t) for t in np.linspace(0, 1, 13)]; W.mesh([(p[0], p[1]+dy, p[2]+dz) for dz, dy in ((-.20, .10), (0, 0), (.20, .10)) for p in HV[2:-2]], [(k+j*9, k+1+j*9, k+10+j*9, k+9+j*9) for j in (0, 1) for k in range(8)], lambda P, n: mix('#f0785c', '#fff0d0', (np.sin(P[:, 0]*30) > 0)*1.0), 'trim', flip_to=(0, 1, .5), bake=False); W.mesh([(p[0], p[1]+dy-.012, p[2]+dz) for dz, dy in ((-.20, .10), (0, 0), (.20, .10)) for p in HV[2:-2]], [(k+j*9, k+1+j*9, k+10+j*9, k+9+j*9) for j in (0, 1) for k in range(8)], '#e0604c', 'trim', flip_to=(0, -1, 0), bake=False)
W.add([rod(HV[0], (HV[2][0], HV[2][1]+.1, HV[2][2]+q)) for q in (-.2, 0, .2)]+[rod(HV[-1], (HV[-3][0], HV[-3][1]+.1, HV[-3][2]+q)) for q in (-.2, 0, .2)], '#e8d4a8', 'wood', res=.3, bake=False); W.block(-5.7, -1.95, 1.0, .3)
KA = caykoala(1.55, -2.05, 1.30, 2.5, -30, 3.7); W.mark('ka', 1.55, 1.30, -2.05); W.fence(.72, -1.18, 2.55, -1.18, 'rope')
W.add(lathe([(.0, .0), (.20, 0), (.24, .07), (.21, .07), (.18, .03), (0, .03)], (2.05, 0, -1.55), n=18), '#c8785c', 'trim', res=.7); W.add([cyl((2.05, .045, -1.55), (2.05, .052, -1.55), .205, n=18)], '#8cd4e8', 'trim', res=.7)   # chậu nước dưới gốc cây
xetin(W, 4.35, -1.15, flip=-1)
W.sign('Đừng chạm\nđừng bế', (6.35, .78, -.80), .92, .5, bg='#fff4dc', fg='#c8483a', edge='#e0a45c', post=True)
cay(3.05, -3.6, 1.0, 3.1); bang(6.3, -3.0, 1.1, 3.3); bang(.55, -4.9, 1.1, 3.4); bang(-3.4, -4.8, 1.1, 3.4); hoavang(5.45, -2.75, .95); hoavang(-6.0, -3.2, .9); hoavang(3.0, -2.45, .6)
duongxi(W, .78, -1.62, .34); duongxi(W, 2.75, -1.75, .36); duongxi(W, -4.35, -1.25, .36); co(-7.1, -.9, .6); co(5.9, -1.7, .55); co(3.5, -4.2, .7); dacum(W, 6.95, -1.6, .42, DA); khuc(W, -5.7, -.62, 1.1, .12, 6, nam=False)
vach(W, 2.3, -8.9, 5.2, 2.5, 1.0, '#fff0d2', '#a8c888', 9, block=False); vach(W, -4.2, -9.6, 4.0, 2.0, 1.0, '#fff0d2', '#a8c888', 7, block=False)
# ── b · cầu treo bắc qua khe suối, ngang tầm tán lá
W.zone('b')
Zb, Zf = -.66, 1.30
for k, x in enumerate(np.arange(-4.95, 4.96, .31)): W.box((float(x), .012, (Zb+Zf)/2), (.285, .055, Zf-Zb), ('#e8bc84', '#d8a46c', '#f0cc98')[k % 3], 'wood')
for z in (Zb+.12, Zf-.12): W.add([rod((-5.0, -.045, z), (5.0, -.045, z), .035, m=6)], GO, 'wood', res=.4)
W.deck(-5.1, 5.1, Zb, Zf, .04); W.clear(-5.2, 5.2, -9, 6)
sag = lambda x, lo, hi: lo+(hi-lo)*(x/4.75)**2
for s in (-1, 1):
    for z in (Zb, Zf):
        if z < 0: W.cyl((s*4.75, -.6, z), .085, 2.65, GO, prof='wood', res=.5); W.ball((s*4.75, 2.10, z), .11, TE, res=.5); W.block(s*4.75, z, .12)
        else: W.cyl((s*4.75, -.6, z), .07, .98, GO, prof='wood', res=.5)
xs_ = np.linspace(-4.75, 4.75, 25)
W.add(rods([(x, sag(x, .74, 1.95), Zb) for x in xs_], .026, m=6), '#e8cc94', 'wood', res=.4); W.add(rods([(x, sag(x, .40, .95), Zb) for x in xs_], .016, m=5), '#e8cc94', 'wood', res=.4)
W.add([rod((x, .03, Zb), (x, sag(x, .74, 1.95), Zb), .013, m=4) for x in xs_[1:-1]], '#d8b880', 'wood', res=.4); W.block(0, Zb, 4.8, .05)
W.add(rods([(x, .06+.22*(x/4.75)**4, Zf-.02) for x in xs_], .020, m=5), '#e8cc94', 'wood', res=.4)
W.sign('Nói khẽ thôi nhé!', (-3.62, .78, Zb+.06), 1.25, .30, bg=RE, edge='#a83c34')
W.water(-2.6, 3.0, -6.0, -3.4, y=-1.34, shore=.5)
KB = caykoala(.55, -2.15, 1.22, 2.75, -28, 3.9, goc=-1.8); W.mark('kb', .55, 1.22, -2.15)
q_ = [KB(.152, 1.05), (1.15, 2.55, -1.95), (1.55, 2.53, -1.76), (2.25, 2.42, -1.62)]; thancay(q_, [.058, .046, .034, .020], 8); W.mark('canh', 1.62, 2.66, -1.74)
cay(-1.65, -3.3, 1.0, 3.3, y=-1.6); cay(-3.3, -2.3, 1.1, 3.8, y=-1.6); cay(3.45, -2.6, 1.1, 3.7, y=-1.6); bang(4.6, -4.4, 1.15, 3.9, y=-1.2); bang(-4.7, -4.6, 1.15, 3.9, y=-1.2); cay(2.3, -5.6, 1.05, 3.1, y=-1.6); bang(-2.4, -6.6, 1.1, 3.4, y=-1.6)
for x, z, s in ((-3.9, -1.35, .55), (3.9, -1.4, .55), (-2.2, -1.9, .5), (2.5, -1.5, .5), (-.6, -2.9, .5)): duongxi(W, x, z, s, y=W.h(x, z)+.02)
dacum(W, -1.0, -4.2, .5, DA); dacum(W, 2.9, -4.4, .5, DA)
vach(W, -.2, -10.2, 7.6, 3.0, 1.2, '#fff2d8', '#a8c888', 12, block=False); vach(W, -6.6, -10.8, 4.4, 2.3, 1.0, '#ffeccc', '#a8c888', 7, block=False); vach(W, 6.6, -10.6, 4.6, 2.5, 1.0, '#ffeccc', '#a8c888', 7, block=False)
hoavang(-5.8, -1.6, .9); hoavang(5.9, -1.7, .95); bang(-6.5, -3.6, 1.1, 3.3); bang(6.6, -3.5, 1.1, 3.3); co(-5.3, -1.1, .5); co(5.4, -1.0, .5)
# ── c · sàn gỗ có hàng ván sơn trời ngày sang đêm
W.zone('c')
W.box((0, .065, -1.95), (4.9, .13, 2.15), '#ffffff', 'wood', 'deck'); W.box((0, .06, -.86), (5.0, .14, .07), GO, 'wood'); W.clear(-2.6, 2.6, -3.7, -.7); W.block(0, -1.95, 2.45, 1.08); W.mark('be', 0, .13, -1.95)
N_ = 16; CT = ['#ffdf9c', '#ffd0a0', '#f8b4a8', '#d8a4c4', '#9a94d0', '#6478bc', '#46599c', '#3c4c8c']
for k in range(N_):
    t = k/(N_-1); x = -2.40+4.80*t; h = 2.02+.62*math.sin(math.pi*(.12+.76*t))+.05*(k % 2); q = t*(len(CT)-1); i = min(int(q), len(CT)-2); c0 = mix(CT[i], CT[i+1], np.array([q-i]))[0]
    W.add([box((x, .13+h/2, -3.02-.012*(k % 2)), .155, h/2, .03, .03)], lambda P, n, c0=c0: mix(c0, '#ffffff', ss(-P[:, 1], -1.4, .1)*.30), 'trim', res=.5, bake=False)
W.add([cyl((-1.12, 1.86, -2.985), (-1.12, 1.86, -2.965), .62, n=36)], '#fff0b8', 'trim', res=1.0, bake=False)   # vầng mặt trời sau đầu koala
r_ = W.rs
for x, y, s in ((.12, 2.42, .05), (.42, 2.22, .035), (1.75, 2.30, .05), (2.05, 1.85, .04), (1.98, 1.25, .035), (2.25, 2.02, .03), (2.22, 1.40, .045), (.05, 1.6, .03), (.10, 1.95, .035), (1.05, 2.48, .04), (2.28, .8, .035)): W.add([extr(star(s, s*.45), .02, c=(x, y, -2.955))], '#fff4c0', 'trim', res=.5, bake=False)
# khúc gỗ chạc ba cho koala khổng lồ ngồi
thancay([(-1.82, .30, -2.02), (-1.1, .30, -2.06), (-.40, .30, -2.10)], [.20, .19, .185], 16, .08); thancay([(-1.70, .30, -2.05), (-1.90, .55, -2.14), (-2.05, .90, -2.22)], [.12, .09, .055], 10); W.add([cyl((-1.50, .13, -2.0), (-1.50, .30, -2.03), .15, .17, n=12), cyl((-.72, .13, -2.0), (-.72, .30, -2.06), .15, .17, n=12), cyl((-.402, .30, -2.10), (-.388, .30, -2.10), .15, n=14)], '#f0d0a0', 'wood', res=.6); W.add([cyl((-1.818, .30, -2.02), (-1.835, .30, -2.02), .165, n=14)], '#f0d0a0', 'wood', res=.5); laru([(-2.05, .98, -2.15)], .22, 6); W.mark('kc', -1.10, .47, -2.06)
for s in (-1, 1): W.cyl((s*2.42, .0, -.92), .06, .62, GO, prof='wood', res=.4); W.lantern(s*2.42, .72, -.92, .085, YE); W.block(s*2.42, -.92, .1)
cay(-3.35, -2.75, 1.05, 3.2); cay(3.35, -2.75, 1.05, 3.2); bang(-5.4, -3.4, 1.1, 3.2); bang(5.5, -3.5, 1.1, 3.2); hoavang(-4.4, -2.1, 1.0); hoavang(4.5, -2.0, 1.0); hoavang(-6.4, -1.9, .8); hoavang(3.05, -4.2, 1.0)
duongxi(W, -3.0, -1.5, .45); duongxi(W, 3.05, -1.55, .45); duongxi(W, -4.9, -1.0, .4); duongxi(W, 5.3, -1.2, .42); dacum(W, 5.9, -1.9, .45, DA); khuc(W, -5.6, -1.35, 1.0, .13, -8, nam=False); co(3.8, -1.2, .5); co(-3.75, -1.15, .5); co(6.2, -.9, .55)
W.mark('nhom', -2.95, .0, -.62); W.sign('Nhìn cả ngày\nrồi hãy kể', (3.95, .92, -.98), 1.10, .46, bg=TE, edge='#2f6664', post=True)
vach(W, -3.9, -9.8, 4.4, 2.3, 1.0, '#fff0d2', '#a8c888', 7, block=False); vach(W, 4.2, -9.8, 4.4, 2.5, 1.0, '#fff0d2', '#a8c888', 7, block=False)
# ── chung: rừng bạch đàn bạc, núi xanh mờ
W.zone('all', 0)
for x, z, s in ((-20.4, -3.0, 1.1), (-19.0, -5.6, 1.1), (-15.2, -6.6, 1.1), (-10.4, -7.0, 1.1), (-7.2, -6.0, 1.1), (7.2, -5.8, 1.1), (10.2, -6.6, 1.1), (15.4, -6.6, 1.1), (18.6, -5.4, 1.1), (20.2, -2.8, 1.1)): bang(x, z, s, 3.3)
for x in (-18.6, -15.2, -9.3, 8.2, 15.6, 18.0): co(x, 1.42, .28, 8)
forest_dry(W, .45, s=.8); W.mountains('soft', amp=.8)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
