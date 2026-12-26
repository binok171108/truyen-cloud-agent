import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch19', zones=dict(a=-12.5, b=0, c=12.5), theme='outback', seed=19, path='dirt', theme_over=dict(mount=['#b87c98', '#dca4a4', '#f6d0b8'], hill=.35, density=.30)); W_init(W)
CR, BL, TE, RE, YE, GO, TIN, DA = '#fff6e2', '#3c80a6', '#458a88', '#e8604c', '#ffc84a', '#9a6c50', '#a8d8e8', '#e08c5c'
def co(x, z, s=.5, n=13, c=('#b8984c', '#fbe6a4')): coto(W, x, z, s, c[0], c[1], n)
def muoi(x, z, s=.6, blk=True):   # bụi muối xanh bạc
    y = W.h(W.x0+x, z); leafy(W, [(x-.52*s, y+.26*s, z), (x+.50*s, y+.28*s, z+.03), (x, y+.52*s, z-.08*s), (x-.12*s, y+.24*s, z+.26*s)], .42*s, ('#4f8488', '#bcd8cc'), res=.26); W.clear(x-.8*s, x+.8*s, z-.4*s, z+.45*s); blk and W.block(x, z, .78*s, .42*s)
def dau(x, z, s=.5, n=6):   # hoa đậu sa mạc: chùm cánh đỏ rủ, tâm đen
    y = W.h(W.x0+x, z); r = W.rs; leafy(W, [(x-.4*s, y+.10*s, z), (x+.4*s, y+.10*s, z), (x, y+.15*s, z-.1*s)], .26*s, ('#5c8c78', '#b0d0a4'), res=.30)
    for k in range(n):
        a = x+(k-(n-1)/2)/n*1.35*s; b = z+.22*s*(1 if k % 2 else .55); h = y+(.24+.16*(k % 2)+.05*r.random())*s; W.add([ell((a, h+.05*s, b), .032*s, .075*s, .026*s), ell((a, h-.055*s, b+.03*s), .030*s, .080*s, .024*s, (24, 0, 0))], '#ea3a34', res=.16, bake=False); W.add([ell((a, h, b+.028*s), .026*s, .026*s, .018*s)], '#2a1c26', res=.18, bake=False)
    W.clear(x-.7*s, x+.7*s, z-.3*s, z+.4*s)
def datda(x, z, s=1.0, rx=1.0, ry=.8, rz=.8, y=0, col=DA, blk=True):   # tảng đá đỏ tròn
    W.clay([([ell((0, .55*ry*s, 0), rx*s, ry*s, rz*s), ell((.35*rx*s, .30*ry*s, .1*s), .72*rx*s, .55*ry*s, .75*rz*s)], lambda P, n: mix(mix(col, '#8c4a5c', .55), mix(col, '#ffe0bc', .55), ss(n[:, 1]*.8+n[:, 2]*.2+nz3(P, 2.6)*.4, -.55, .75)))], (x, y, z), 0, voxel=.085*s, tris=340, clay_amp=.03*s, prof='stone'); blk and (W.clear(x-rx*s, x+rx*s, z-rz*s, z+rz*s), W.block(x, z, rx*s, rz*s*.9))
def coc(p, y1, r=.035, col=GO): W.add([cap(p, (p[0], y1, p[2]), r*1.1, r)], col, 'wood', res=.35)
def song(P0, P1, n, amp, col, ax, flip, bake=True):   # tấm tôn: hai đường biên P0, P1 (danh sách điểm), sóng theo hướng ax
    pass
def gomt(x, z, s=1.0, H=3.2): bachdan(W, x, z, s, H=H)
def emu(x, z, s=.8, f=1):   # đà điểu ê-mu ở rất xa
    y = W.h(W.x0+x, z); X = lambda q: x+q*f*s; Y = lambda q: y+q*s; c = lambda P, n: mix('#5c4a54', '#b89a88', ss(n[:, 1], -.4, .9)); W.add([ell((X(0), Y(.78), z), .36*s, .24*s, .22*s), cap((X(.26), Y(.88), z), (X(.40), Y(1.36), z), .075*s, .045*s), ell((X(.44), Y(1.42), z), .075*s, .055*s, .05*s)], c, 'distant', res=.30, bake=False); W.add([cap((X(a), Y(.62), z+b), (X(a+.04), Y(0), z+b), .035*s, .022*s) for a, b in ((-.06, .06*s), (.10, -.06*s))], '#6a5460', 'distant', res=.24, bake=False)
# ── a · trại đất đỏ: nhà vòm mái tôn, cối gió, bồn nước trên chân cao, hàng rào gỗ
W.zone('a')
xetin(W, -3.75, -1.1)
X, Z0, Z1, R_ = -.75, -1.55, -3.75, 1.50; BA = .62   # nhà vòm: chân tường BA, vòm bán kính R_
prof = [(X-R_, 0)]+[(X+R_*math.cos(a), BA+(R_-.10)*math.sin(a)) for a in np.linspace(math.pi, 0, 27)]+[(X+R_, 0)]
seg = 36
Vv = [(x+(x-X)*.022*(k % 2), y+.022*(k % 2), z) for k, z in enumerate(np.linspace(Z0+.22, Z1, seg+1)) for x, y in prof]; m_ = len(prof)
tc = lambda P, n: mix(mix('#4f9cc0', TIN, ss(n[:, 1], -.1, .8)), '#ffffff', ss(np.sin((P[:, 2])*126), .2, 1)*.25)
W.mesh(Vv, [(k*m_+i, k*m_+i+1, (k+1)*m_+i+1, (k+1)*m_+i) for k in range(seg) for i in range(m_-1)], tc, 'trim', flip_to=(0, 1, 0)); Vi = [(X+(x-X)*.965, y*.975, z) for z in np.linspace(Z0+.21, Z1, 3) for x, y in prof]; ob = W.mesh(Vi, [(k*m_+i, k*m_+i+1, (k+1)*m_+i+1, (k+1)*m_+i) for k in range(2) for i in range(m_-1)], '#9cd0dc', 'architecture', flip_to=(0, -1, 0))
W.mesh([(X+(x-X)*.97, y*.98, Z1+.03) for x, y in prof], [tuple(range(m_))], '#8cc4d4', 'architecture', 'clapboard', flip_to=(0, 0, 1)); W.mesh([(x, y, Z1-.01) for x, y in prof], [tuple(range(m_))], '#e8c898', 'architecture', flip_to=(0, 0, -1))
W.add(rods([(x, y, Z0+.22) for x, y in prof[1:-1]], .052, m=6), TE, 'trim', res=.45); [W.box((X+s*R_, .32, Z0+.22), (.12, .64, .12), TE, 'trim') for s in (-1, 1)]
W.box((X, .05, (Z0+Z1)/2+.05), (2*R_+.1, .10, Z0-Z1+.35), '#ffffff', 'wood', 'deck'); W.deck(X-R_, X+R_, Z1, Z0+.2, .10)
[W.add([rod((X+q*.55, 1.78, Z0+.27), (X+q*.55, 2.02, Z0+.24), .012)], '#e8d4a4', res=.3) for q in (-1, 1)]; W.sign('Trại Đất Đỏ', (X, 1.64, Z0+.27), 1.50, .32, bg=RE, edge='#a83c34')
ZB = Z1+.03; W.window(X+.02, 1.32, ZB, .72, .56, shutters=BL); W.table(X-.45, -2.75, 1.25, .5, .52, id='ban', col='#e0b078', leg=BL, y=.10); W.add([lathe(curve([(0, .0), (.10, .0), (.115, .10), (.085, .19), (0, .20)], 3), (X-.72, .62, -2.72)), cap((X-.62, .70, -2.72), (X-.53, .78, -2.72), .020, .013), ball((X-.72, .835, -2.72), .02)], BL, res=.42); [W.add([cyl((X-.40+k*.16, .62, -2.66), (X-.40+k*.16, .70, -2.66), .038, .045, n=10)], c, res=.4) for k, c in enumerate((RE, YE, '#8cc4c8'))]
W.shelf(X+.98, -3.45, .75, 1.15, .3, 3, col='#c89a62', fill='jars', y=.10); W.barrel(X-1.12, -3.25, .2, .52, TE, y=.10); W.sack(X+.45, -3.25, .30, y=.10); W.hanglamp(X+.1, 1.95, -2.5, YE); W.crate(X+1.12, -2.35, .36, y=.10)
for k, c in enumerate(('#a87850', '#e0c088')): W.add([cyl((X-.85+k*.36, 1.36, ZB+.06), (X-.85+k*.36, 1.38, ZB+.10), .15, n=16), ell((X-.85+k*.36, 1.37, ZB+.12), .085, .085, .06)], c, res=.45)   # mũ treo
W.block(X, (Z0+Z1)/2, R_+.05, 1.12)
# cối gió bơm nước: tháp giàn, đuôi lái (bánh gió là prop quay)
GX, GZ, GH = 2.85, -4.35, 3.10
for a in (-1, 1):
    for b in (-1, 1): W.add([rod((GX+a*.52, -.05, GZ+b*.42), (GX+a*.07, GH, GZ+b*.07), .030, m=5)], '#7ca4b4', res=.4)
for t in (.22, .46, .68): h = GH*t; w = .52*(1-t)+.07*t; d = .42*(1-t)+.07*t; W.add([rod((GX-w, h, GZ+d), (GX+w, h, GZ+d), .018), rod((GX-w, h, GZ-d), (GX+w, h, GZ-d), .018), rod((GX-w, h, GZ+d), (GX+w*.72, h+GH*.2, GZ+d*.72), .013), rod((GX+w, h, GZ+d), (GX-w*.72, h+GH*.2, GZ+d*.72), .013)], '#7ca4b4', res=.3)
W.add([cap((GX, GH+.05, GZ-.10), (GX, GH+.05, GZ+.22), .075, .065)], RE, res=.5); W.add([rod((GX-.05, GH+.05, GZ-.05), (GX-.85, GH+.05, GZ-.30), .018)], '#7ca4b4', res=.3); W.add([extr([(-.35, -.16), (.0, -.05), (.0, .05), (-.35, .16)], .02, (GX-.78, GH+.05, GZ-.30))], RE, 'trim', res=.6); W.mark('gio', GX, GH+.05, GZ+.24); W.block(GX, GZ, .6, .5); W.add([rod((GX, 0, GZ), (GX, GH, GZ), .016)], '#d8e4e8', res=.3)
# bồn nước tôn trên chân gỗ
TX, TZ = 5.35, -4.45
W.box((TX, 1.02, TZ), (1.5, .10, 1.3), '#e0b078', 'wood'); [W.cyl((TX+a*.58, 0, TZ+b*.48), .055, 1.0, GO, prof='wood', res=.4) for a in (-1, 1) for b in (-1, 1)]; W.add([rod((TX-.58, .1, TZ+.48), (TX+.58, .9, TZ+.48), .022), rod((TX+.58, .1, TZ+.48), (TX-.58, .9, TZ+.48), .022)], GO, 'wood', res=.35)
W.add([cyl((TX, 1.07, TZ), (TX, 2.02, TZ), .64, n=26)], lambda P, n: mix('#3c8cb0', '#a8dcec', ss(np.sin(P[:, 1]*52), -.5, .8)*.6+.3*ss(n[:, 2]*.6-n[:, 0]*.4, -.5, .8)), 'trim', res=.95); W.add([cyl((TX, 2.02, TZ), (TX, 2.20, TZ), .68, .10, n=30)], TE, 'trim', res=.8); [W.add([ring((TX, 1.07+h, TZ), .645, .018, n=24)], '#e8f4f4', 'trim', res=.45) for h in (.03, .48, .93)]; W.add([cap((TX-.5, 1.15, TZ+.42), (TX-.62, 1.0, TZ+.55), .03, .03), cap((TX-.62, 1.0, TZ+.55), (TX-.62, .35, TZ+.55), .025, .025)], RE, res=.35); W.block(TX, TZ, .72, .62)
W.box((5.0, .20, -3.35), (1.0, .06, .42), BL, 'trim'); W.box((5.0, .30, -3.15), (1.0, .22, .05), BL, 'trim'); W.box((5.0, .30, -3.55), (1.0, .22, .05), BL, 'trim'); [W.box((5.0+s*.48, .30, -3.35), (.05, .22, .42), BL, 'trim') for s in (-1, 1)]; W.box((5.0, .36, -3.35), (.92, .02, .36), '#8cd8ec', 'trim'); [W.box((5.0+s*.36, .10, -3.35), (.08, .22, .38), GO, 'wood') for s in (-1, 1)]; W.block(5.0, -3.35, .52, .24)   # máng nước
W.fence(4.5, -1.28, 6.6, -1.28, 'rail'); W.mark('gia', 3.65, .012, -.62); W.clear(2.9, 4.4, -1.2, -.1)
muoi(1.35, -2.45, .72); muoi(3.6, -3.6, .6); muoi(.95, -4.6, .8); muoi(6.9, -3.4, .8); muoi(-2.65, -3.9, .7); muoi(-5.6, -2.6, .85); dau(1.95, -1.05, .5); dau(-2.6, -1.15, .5, 5); dau(5.6, -.80, .55, 7); datda(-5.9, -1.15, .42); datda(6.4, -.95, .30)
gomt(-5.1, -4.3, 1.1, 3.3); gomt(6.6, -4.3, 1.1, 3.4); [co(x, z, s) for x, z, s in ((2.3, -3.4, .5), (3.4, -2.95, .4), (-2.55, -2.6, .5), (.95, -1.15, .32), (4.0, -4.3, .55), (-4.7, -2.4, .5), (6.0, -1.9, .45), (1.8, -5.2, .6))]
# ── b · bãi cát phẳng, vạch trắng, lòng suối cạn có khuynh diệp, đà điểu ở xa
W.zone('b')
def bai(x, z, rx, rz, y=.016, c0='#f0b07c', c1='#fbd2a0'):
    m = 44; q = [(x, y, z)]+[(x+rx*k*math.cos(a)*(1+.04*math.sin(5*a)), y if k < 1 else -.01, z+rz*k*math.sin(a)*(1+.06*math.sin(4*a+1))) for k in (.5, .88, 1.0) for a in np.linspace(0, PI2, m+1)[:-1]]
    f = [(0, 1+i, 1+(i+1) % m) for i in range(m)]+[(1+m*j+i, 1+m*j+(i+1) % m, 1+m*(j+1)+(i+1) % m, 1+m*(j+1)+i) for j in range(2) for i in range(m)]; W.mesh(q, f, lambda P, n: mix(c0, c1, ss(nz3(P, 2.2, 3), -.6, .7)), 'trim', flip_to=(0, 1, 0), smooth_=True); W.clear(x-rx, x+rx, z-rz*.92, z+rz*.92)
bai(.1, -2.25, 4.6, 1.15)
W.mesh([(x, .028, -.86+d+.015*math.sin(x*3)) for x in np.linspace(-4.6, 4.6, 40) for d in (-.055, .055)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(39)], '#fffdf4', 'trim', flip_to=(0, 1, 0), bake=False); W.clear(-4.7, 4.7, -1.1, -.6); W.block(0, -.86, 4.6, .05)
for k, x in enumerate((-4.6, 3.2, 4.6)): coc((x, 0, -.92), .55, .026, CR); W.mesh([(x, .54, -.92), (x+.24, .47, -.90), (x, .40, -.92)], [(0, 1, 2)], (BL, RE)[k % 2], 'trim', flip_to=(0, 0, 1), bake=False)
W.sign('Đứng sau vạch', (4.25, .84, -1.0), 1.20, .34, bg=RE, edge='#a83c34', post=True)
# chòi quan sát che bạt xanh
HX, HZ = -5.45, -2.25
[coc((HX+a*.85, 0, HZ+b*.62), 1.72 if b > 0 else 2.02, .045, CR) for a in (-1, 1) for b in (-1, 1)]; Vs = [(HX+u*1.05, 1.74+.30*v-.12*math.cos(u*1.5), HZ+.80-1.6*v) for v in np.linspace(0, 1, 7) for u in np.linspace(-1, 1, 13)]; Fs = [(j*13+i, j*13+i+1, j*13+i+14, j*13+i+13) for j in range(6) for i in range(12)]
sc = lambda P, n: mix('#fff6e2', '#4a98b8', ss(np.sin((P[:, 0]-HX)*12), -.08, .08)); W.mesh(Vs, Fs, sc, 'trim', flip_to=(0, 1, 0), bake=False); W.mesh([(a, b-.02, c) for a, b, c in Vs], Fs, sc, 'trim', flip_to=(0, -1, 0), bake=False)
W.box((HX, .42, HZ), (1.35, .07, .42), '#e0b078', 'wood'); [W.box((HX+a*.55, .20, HZ), (.07, .40, .36), GO, 'wood') for a in (-1, 1)]; W.add([cap((HX+.2, .54, HZ), (HX+.42, .60, HZ), .05, .065)], BL, res=.5); W.add([cyl((HX-.3, .455, HZ), (HX-.3, .70, HZ), .07, n=14)], TE, res=.5); W.crate(HX-.95, HZ+.75, .32); W.block(HX, HZ, .95, .72)
W.water(1.2, 7.2, -6.2, -4.9, y=-.10, shore=.7)   # vũng nước còn sót giữa lòng suối
[W.add([ell((x, W.h(x, z)+.02, z), .16, .07, .12)], '#f0e4d8', 'stone', res=.36) for x, z in ((-2.4, -5.0), (-1.9, -5.3), (-1.3, -4.9), (-.7, -5.2), (-.1, -5.0), (.5, -5.4), (-3.0, -5.4))]
gomt(-2.9, -4.6, 1.15, 3.4); gomt(5.05, -3.75, 1.25, 3.5); gomt(.95, -6.9, 1.1, 3.4); muoi(-1.2, -4.0, .7); muoi(.75, -4.15, .8); muoi(2.9, -4.2, .7); muoi(-6.9, -4.2, .9); muoi(6.4, -2.7, .8); muoi(5.5, -1.35, .5); dau(-4.1, -1.35, .5); dau(5.3, -.75, .55, 7); dau(-6.5, -.95, .5, 5); datda(6.4, -1.4, .42)
[co(x, z, s) for x, z, s in ((-3.6, -3.7, .55), (-2.1, -3.75, .5), (-.2, -3.85, .5), (1.8, -3.8, .55), (3.8, -3.85, .5), (-6.9, -2.0, .5), (-6.9, -1.4, .45), (4.9, -2.6, .4), (6.0, -4.3, .6), (.3, -5.9, .5))]; W.mark('bo', 4.35, 0, -3.0)
# ── c · bệ đá đỏ trước lưng bồn nước vẽ cảnh sa mạc
W.zone('c'); ZM = -1.95
for h0, h1, rx, rz, c in ((0, .10, 2.35, 1.22, '#c8704c'), (.10, .20, 2.05, 1.02, '#ec9c68')):
    m = 40; rr = lambda a: 1+.045*math.sin(3*a+.5)+.03*math.sin(7*a); O = [(rx*math.cos(a)*rr(a), rz*math.sin(a)*rr(a)) for a in np.linspace(0, PI2, m+1)[:-1]]; V_ = [(x*1.02, h0-.02, ZM+z*1.02) for x, z in O]+[(x, h1-.03, ZM+z) for x, z in O]+[(x*.985, h1, ZM+z*.975) for x, z in O]+[(0, h1, ZM)]
    W.mesh(V_, [(j*m+i, j*m+(i+1) % m, (j+1)*m+(i+1) % m, (j+1)*m+i) for j in range(2) for i in range(m)], lambda P, n, c=c: mix(mix(c, '#8c4a5c', .3), c, ss(nz3(P*np.array([1, 5, 1]), 2.5), -.4, .4)), 'stone', flip_to=(0, .1, 1)); W.mesh(V_, [(2*m+i, 2*m+(i+1) % m, 3*m) for i in range(m)], lambda P, n, c=c: mix(c, '#ffd4a4', ss(nz3(P, 2.4, 4), -.7, .7)*.7), 'stone', flip_to=(0, 1, 0))
W.block(0, ZM, 2.25, 1.15); W.mark('be', 0, .20, ZM); W.mark('nhom', -2.95, 0, -.62); W.clear(-2.5, 2.5, -3.6, -.6)
BR, BH, NS = 2.75, 2.35, 104   # nửa thành bồn tôn lượn sóng, mặt trong vẽ tranh: trời kem, mặt trời, hai dải đồi cát
vong = lambda a, e=0: ((BR-e)*math.cos(a), -2.45-(1.35-e)*math.sin(a))
Vb = [(vong(a, .022*(k % 2))[0], h, vong(a, .022*(k % 2))[1]) for h in (0, 1.2, BH) for k, a in enumerate(np.linspace(math.radians(4), math.radians(176), NS+1))]
W.mesh(Vb, [(j*(NS+1)+k, j*(NS+1)+k+1, (j+1)*(NS+1)+k+1, (j+1)*(NS+1)+k) for j in range(2) for k in range(NS)], lambda P, n: mix('#ffdc9c', '#c4e8ec', ss(P[:, 1], .7, 2.3)), 'trim', flip_to=(0, 0, 1), bake=False)
def dai(f, c0, c1, e, n=60, a0=5, a1=175):   # dải tranh ôm theo thành bồn, mép trên f(a)
    A_ = np.linspace(math.radians(a0), math.radians(a1), n+1); W.mesh([(vong(a, e)[0], .05, vong(a, e)[1]) for a in A_]+[(vong(a, e)[0], f(a), vong(a, e)[1]) for a in A_], [(k, k+1, n+2+k, n+1+k) for k in range(n)], lambda P, n_: mix(c0, c1, ss(P[:, 1], .1, 1.2)), 'trim', flip_to=(0, 0, 1), bake=False)
dai(lambda a: .98+.16*math.sin(a*4.2+.6), '#e89868', '#f8c494', .034); dai(lambda a: .62+.15*math.sin(a*5.4+2.4), '#d0704c', '#ec9c6c', .046)
sa = 1.90; sx, sz = vong(sa, .16); W.add([cyl((sx, 1.62, sz), (sx+.012, 1.62, sz+.02), .30, n=36)], '#ffc84a', 'trim', res=1.0, bake=False)
for k in range(12): W.add([cap((sx+math.cos(k*PI2/12)*.37, 1.62+math.sin(k*PI2/12)*.37, sz+.02), (sx+math.cos(k*PI2/12)*.46, 1.62+math.sin(k*PI2/12)*.46, sz+.02), .018, .018)], '#ffc84a', 'trim', res=.4, bake=False)
W.mesh([(x*1.012, y, z-.03) for x, y, z in Vb[:NS+1]+Vb[-NS-1:]], [(k, k+1, NS+1+k+1, NS+1+k) for k in range(NS)], '#7cb0c0', 'trim', flip_to=(0, 0, -1), bake=False)
W.add(rods([(BR*math.cos(a), BH, -2.45-1.35*math.sin(a)) for a in np.linspace(math.radians(4), math.radians(176), 40)], .045, m=6), TE, 'trim', res=.45); [W.add([cap((s*BR*.998, 0, -2.52), (s*BR*.998, BH, -2.52), .05, .05)], TE, 'trim', res=.45) for s in (-1, 1)]; W.block(0, -3.75, 2.0, .2); W.block(-2.6, -3.0, .25, .5); W.block(2.6, -3.0, .25, .5)
# thước đo cú nhảy
W.box((2.28, 1.12, -2.35), (.17, 2.05, .06), CR, 'trim'); [W.box((2.28, .20+k*.25, -2.315), (.17, .12, .02), RE if k % 2 else BL, 'trim') for k in range(1, 8)]; W.ball((2.28, 2.20, -2.35), .09, YE, res=.4)
for s in (-1, 1): gomt(s*4.15, -3.9, 1.15, 3.3)
datda(-4.55, -2.45, .62); datda(-5.25, -2.9, .75, ry=1.0); datda(-4.85, -2.75, .42, y=1.02, blk=False); datda(4.75, -2.35, .62); datda(5.55, -2.7, .72, ry=1.1); datda(5.2, -2.5, .40, y=1.10, blk=False)
muoi(-3.55, -2.75, .7); muoi(3.6, -2.8, .7); muoi(-6.4, -2.2, .8); muoi(6.7, -2.0, .8); dau(-3.7, -1.35, .62, 8); dau(3.35, -1.55, .60, 8); dau(-5.6, -1.2, .55, 7); dau(5.7, -1.25, .55, 7); [co(x, z, s) for x, z, s in ((-4.5, -1.15, .45), (4.75, -1.35, .5), (-3.1, -3.8, .5), (3.2, -3.9, .5), (6.3, -3.4, .55), (-6.3, -3.7, .55))]
W.sign('Thử lại được không?', (3.95, .92, -.98), 1.40, .34, bg=TE, edge='#2f6664', post=True)
# ── chung
W.zone('all', 0)
for x, z, f, s in ((-6.0, -9.2, 1, .95), (-4.6, -9.9, 1, .9), (3.4, -9.8, -1, .95), (-17.0, -9.6, 1, .95), (17.4, -9.4, -1, .95), (8.4, -9.8, 1, .9)): emu(x, z, s, f)
for x, z, s in ((-19.4, -4.6, 1.15), (-7.0, -5.6, 1.1), (6.9, -5.0, 1.1), (19.6, -4.8, 1.15), (-13.8, -8.8, 1.1), (12.2, -8.4, 1.1), (-2.6, -9.0, 1.0)): gomt(x, z, s, 3.3)
for x in (-6.5, 6.3): datda(x, -2.2, .45); muoi(x+.9, -1.6, .55)
for x in (-18.6, -15.4, -9.0, -3.2, 3.0, 8.6, 15.8, 18.4): co(x, 1.42, .30, 7); dau(x+1.1, 1.40, .34, 3)
W.mountains('mesa', amp=1.0)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
