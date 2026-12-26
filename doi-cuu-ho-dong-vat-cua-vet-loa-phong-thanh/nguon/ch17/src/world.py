import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch17', zones=dict(a=-12.5, b=0, c=12.5), theme='rainforest', seed=17, path='board', theme_over=dict(beach=0, hill=.9, density=.5, waterCol=['#4ea6ac', '#84c8bc', '#33808e', '#d4f4e6'], leaf=['#17585a', '#2c8468', '#52b070', '#9cdc84'], mount=['#7cb8b4', '#a4d4c4', '#d4eee0'], edge='#7ca868')); W_init(W)
CR, BL, TE, RE, YE, OR, MI = '#fffaf0', '#3c80a6', '#2f8f9c', '#ec6a58', '#ffc84a', '#f58a3c', '#a4dcd0'
WY = -.14
W.zone('all', 0); W.water(-60, 60, -15.5, -.14, y=WY, shore=.22); W.water(-60, 60, 1.75, 30, y=WY, shore=.32)
# mép cầu ván: đà ngang và cọc suốt lối đi
for z in (.01, 1.15): W.box((0, -.035, z), (52, .09, .07), '#8a6248', 'wood')
for x in np.arange(-24, 24.1, 1.9): W.cyl((float(x), -.7, -.03), .055, .86, '#9a7458', prof='wood', res=.35)
def cecropia(x, z, s=1.0, y=-.5, ng=(), lean=.06):   # cây tay phật: thân trắng xám có ngấn, lá xòe như bàn tay
    top = (x+lean*s*2.2, y+2.55*s, z); E_ = [top]+[(x+lean*s*1.6+a*s, y+b*s, z+c*s) for a, b, c in ng]; pr = [cyl((x, y, z), (x+lean*s, y+1.3*s, z), .105*s, .085*s, n=14), cyl((x+lean*s, y+1.3*s, z), top, .085*s, .05*s, n=12)]
    for e in E_[1:]: m = (x+lean*s*1.4, y+min(e[1]-y-.25*s, 2.0*s), z); pr += rods([m, (m[0]*.45+e[0]*.55, m[1]*.5+e[1]*.5-.03, m[2]*.45+e[2]*.55), e], .038*s, m=6)
    W.add(pr, lambda P, n: mix(mix('#a8a49c', '#f0ebdc', ss(n[:, 0]*.5+n[:, 2]*.6, -.7, .6)), '#8c8a80', ss(np.sin(P[:, 1]*21/s), .86, .97)*.7), 'wood', res=.36, bake=False); V_, F_ = [], []
    for ex, ey, ez in E_:
        for j in range(3):
            a0 = PI2*j/3+.5+W.rs.uniform(-.3, .3); o = (ex+math.cos(a0)*.30*s, ey+.16*s-.10*s*(j % 2), ez+math.sin(a0)*.24*s); W.add([rod((ex, ey, ez), o, .010*s, m=3)], '#c8a06c', 'foliage', res=.3, bake=False)
            for k in range(7): leaf(V_, F_, o, PI2*k/7+a0, .32*s, .078*s, .18, .50, 2)
    W._two(V_, F_, lambda P, m: mix('#1f7464', '#b4e48c', ss(m[:, 1]+nz3(P, 4)*.5, -.2, 1.05))); W.block(x, z, .14*s)
def beo(x, z, s=1.0, hoa=True):   # đám lục bình nổi trên nước
    V_, F_ = [], []; r = W.rs
    for k in range(3):
        cx, cz = x+r.uniform(-.34, .34)*s, z+r.uniform(-.16, .16)*s
        for j in range(6): leaf(V_, F_, (cx, WY+.02, cz), PI2*j/6+k, .19*s, .062*s, .9, .35, 2)
    W._two(V_, F_, lambda P, m: mix('#2c8a58', '#a8e070', ss(P[:, 1]-WY, .0, .13*s)))
    if hoa: [W.add([ell((x+a*s, WY+(.20+.055*q)*s, z+.02), .036*s, .030*s, .036*s) for q in range(3)], lambda P, n: mix('#9a7cdc', '#dcc8ff', ss(n[:, 1], -.2, 1)), res=.28) for a in (-.16, .18)]
def cotre(x, z, h, y=-.5, c='#d8b468'): W.cyl((x, y, z), .042, h-y, c, prof='trim', res=.4)
def ech(x, y, z, s=1.0, yaw=0):   # ếch dâu tây đỏ, chân xanh
    c, q = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); T = lambda a, b, d: (x+(a*c+d*q)*s, y+b*s, z+(-a*q+d*c)*s); W.add([ell(T(0, .055, 0), .062*s, .045*s, .045*s, (0, yaw, 14)), ell(T(.045, .085, 0), .038*s, .030*s, .036*s, (0, yaw, 0))], '#e8402c', 'trim', res=.32); W.add([ell(T(-.03, .03, d*.045), .034*s, .018*s, .018*s, (0, yaw, 20)) for d in (-1, 1)]+[cap(T(.035, .05, d*.03), T(.055, .005, d*.055), .010*s) for d in (-1, 1)], '#3a5a9c', res=.3); W.add([ball(T(.062, .105, d*.024), .012*s) for d in (-1, 1)], '#1c1420', res=.3)
def tucang(x, y, z, s=1.0, f=1):   # chim tu-căng mỏ cầu vồng
    W.add([ell((x, y+.16*s, z), .085*s, .14*s, .08*s, (0, 0, -f*18)), cap((x-f*.04*s, y+.07*s, z), (x-f*.12*s, y-.10*s, z), .032*s, .022*s)], '#2c2834', 'trim', res=.4); W.add([ell((x+f*.055*s, y+.22*s, z), .062*s, .085*s, .066*s), ell((x+f*.06*s, y+.30*s, z), .058*s, .055*s, .054*s)], '#ffe25a', 'trim', res=.4)
    W.add([ell((x+f*.03*s, y+.335*s, z), .060*s, .045*s, .055*s)], '#2c2834', 'trim', res=.36); W.add([cap((x+f*.09*s, y+.31*s, z), (x+f*.20*s, y+.31*s, z), .036*s, .032*s), cap((x+f*.20*s, y+.31*s, z), (x+f*.28*s, y+.275*s, z), .032*s, .014*s)], lambda P, n: mix(mix('#8ed44c', '#ff9a3c', ss((P[:, 0]-W.x0-x)*f, .12*s, .19*s)), '#c8362c', ss((P[:, 0]-W.x0-x)*f, .23*s, .26*s)), 'trim', res=.34); W.add([ball((x+f*.075*s, y+.325*s, z+.047*s), .013*s)], '#1c1420', res=.3)
def tosao(x, y, z, s=1.0):   # tổ treo của chim sáo Mông-tê-xu-ma
    W.add([rod((x, y, z), (x, y-.30*s, z), .012*s, m=4), lathe(curve([(.02*s, .55*s), (.055*s, .42*s), (.075*s, .22*s), (.11*s, .06*s), (.06*s, -.02*s), (0, -.03*s)], 3), (x, y-.82*s, z), n=12)], lambda P, n: mix(mix('#8a6a44', '#d4b478', ss(n[:, 0]*.5+n[:, 2]*.6, -.6, .8)), '#6a4c34', ss(np.sin(P[:, 1]*70+P[:, 0]*50), .4, .9)*.45), 'wood', res=.4, bake=False)
def caynuoc(x, z, s=1.1, y=-.62):   # cây rừng ngập: thân cao, bạnh gốc như vây đứng trong nước
    H = 3.45*s; V_, F_ = [], []; b0, b1, b2 = W.T['bark']; bark = lambda P, n: mix(mix(b0, b2, ss(n[:, 0]*.6+n[:, 2]*.6, -.7, .7)), '#7cb860', ss(nz3(P, 2.6)+n[:, 1]*.4, .35, .8)*.7)
    for a in (-.25, .75, 1.75, 2.75, 3.4): ca_, sa_ = math.cos(a), math.sin(a); nxz = (-sa_*.05*s, ca_*.05*s); b = len(V_); V_ += [(x+ca_*r_*s+k*nxz[0], y+h*s, z+sa_*r_*s+k*nxz[1]) for r_, h, k in ((.12, 0, 1), (.82, 0, .5), (.52, .55, .5), (.33, 1.05, .5), (.20, 1.65, .5), (.12, 0, -1), (.82, 0, -.5), (.52, .55, -.5), (.33, 1.05, -.5), (.20, 1.65, -.5))]; F_ += [(b, b+1, b+2, b+3, b+4), (b+9, b+8, b+7, b+6, b+5), (b+1, b+6, b+7, b+2), (b+2, b+7, b+8, b+3), (b+3, b+8, b+9, b+4)]
    ob = W.mesh(V_, F_, bark, 'wood', bake=False); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free(); c = W.T['leaf']
    W.add([cyl((x, y, z), (x, y+H, z), .27*s, .19*s, n=13)], bark, 'wood', res=.5, bake=False); W.add([ell((x+a*s, y+H+b*s, z+q*s), .95*s, .5*s, .8*s) for a, b, q in ((-.7, .1, .1), (.7, .2, 0), (0, .5, -.2))], lambda P, n: mix(c[0], c[2], ss(n[:, 1]+nz3(P, 3)*.6, -.5, .9)), 'foliage', res=.25, bake=False); W.block(x, z, .55*s)
    W.add([ell((x+q*.09*s, y+(1.5+.42*abs(q))*s, z+.25*s), .10*s, .16*s, .05*s, (0, 0, q*30)) for q in (-1.5, 0, 1.5)], lambda P, n: mix('#2c8a58', '#b4e87c', ss(n[:, 1], -.4, .9)), 'foliage', res=.26, bake=False)
# ── a · bến nhà nổi sơn nhiều màu
W.zone('a')
xetin(W, -3.72, -1.42, 'be', y=-.30)
W.pier(1.30, 5.0, -1.12, .0, y=.035, posts=False); [W.cyl((x, -.7, -1.05), .06, .80, '#9a7458', prof='wood', res=.35) for x in (1.4, 4.9)]; W.block(-1.6, -.62, 2.85, .42) if 0 else None
for x in np.arange(.15, 5.1, .82): W.add([cyl((float(x)-.32, -.10, -1.30), (float(x)+.32, -.10, -1.30), .19, n=16)], BL, 'trim', res=.5); W.add([cyl((float(x)-.10, -.10, -1.30), (float(x)+.10, -.10, -1.30), .196, n=16)], '#6cb0cc', 'trim', res=.5)
W.pier(-.35, 5.05, -3.35, -1.14, y=.10, posts=False)
XR = 1.08; W.room(XR, -1.62, w=2.55, d=1.62, h=1.92, wall=('clapboard', '#86d8cc'), floor=('deck', '#ffffff'), roof=('shingle', '#f28a70'), rtype='gable', back_window=[(-.62, 1.28, .62, .62)], side=.55, posts=CR, beam=CR, rh=2.85, oh=.34, ridge='#c85a4c', fy=.12); ZB = -3.24+.04
W.sign('Bến Nhà Nổi', (XR, 2.06, -1.40), 1.62, .36, bg='#2f7f94', edge='#1f5a6c')
W.house(3.72, -2.05, w=1.95, d=1.25, wh=1.72, rh=2.62, axis='z', wall=('clapboard', '#ffdc82'), roof=('shingle', '#5aa0b8'), corner=CR, base='#c8a07c', oh=.26, ridge='#3c7c98')
W.window(4.14, 1.05, -2.05, .52, .62, frame=CR, shutters=TE); W.add([ring((3.72, 2.08, -2.02), .13, .025, 'z', 18)], CR, 'trim', res=.4)
# trong hiên: võng, kệ, đèn, áo phao, mái chèo
cv = [(XR-.98+1.86*t, .98-.42*math.sin(math.pi*t), -2.35) for t in np.linspace(0, 1, 13)]; V_ = [(p[0], p[1]+dy*math.sin(math.pi*t)**.6, p[2]+dz*math.sin(math.pi*t)**.6) for p, t in zip(cv, np.linspace(0, 1, 13)) for dz, dy in ((-.24, .16), (0, -.02), (.24, .12))]; F_ = [(3*i+j, 3*i+j+1, 3*i+j+4, 3*i+j+3) for i in range(12) for j in range(2)]
W._two(V_, F_, lambda P, m: np.where((np.sin((P[:, 0]-W.x0)*21) > 0)[:, None], hexrgb('#f0705c'), hexrgb('#fff0c8'))); W.add([rod(cv[0], (XR-1.24, 1.42, -2.35), .013, m=4), rod(cv[-1], (XR+1.24, 1.42, -2.35), .013, m=4)], '#fff4de', res=.3)
W.shelf(XR+.62, ZB+.18, .78, 1.05, .26, 3, col='#c89a62', fill='mix', y=.12); W.hanglamp(XR-.1, 1.86, -2.5, '#ffc84a')
for k, c in enumerate((OR, YE)): W.add([box((XR+.02+k*.30, 1.36, ZB+.06), .10, .15, .035, .03)], c, 'trim', res=.4); W.box((XR+.02+k*.30, 1.36, ZB+.10), (.20, .035, .012), CR, 'trim')
W.block(XR, -2.3, 1.25, .30)
for q, c in ((-1.05, RE), (1.05, YE)): W.add([cyl((XR+q, .12, -1.50), (XR+q, .30, -1.50), .10, .125, n=12)], c, 'trim', res=.5); leafy(W, [(XR+q-.07, .42, -1.50), (XR+q+.07, .44, -1.49), (XR+q, .54, -1.52)], .12)
W.lamp(4.92, -1.25, 1.55, BL); W.bunting((XR+1.42, 1.80, -1.36), (4.85, 1.52, -1.24), 9, .22, ('#f27a6a', '#ffd85a', '#7ab4ec', '#fff4de'))
for x, c in ((2.62, RE), (2.88, CR)): W.add([ring((x, .62, -1.98), .13, .045, 'z', 12)], c, 'trim', res=.26) if x > 2.8 else W.barrel(2.62, -1.95, .20, .46, col='#5a9cb4', y=.10)
# xuồng của anh Xuồng Lá, neo ở lạch nước
def xuong(x, y, z, L=1.0, c0='#2f8f9c', c1='#5cc0bc', yaw=0):
    n = 13; V_, F_ = [], []; ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    for i in range(n):
        u = -1+2*i/(n-1); w = .30*(1-abs(u)**2.6)+.012; k = .10*abs(u)**2.4
        for a, b in ((-1, .24), (-.80, .06), (0, 0), (.80, .06), (1, .24), (.86, .24), (.66, .10), (0, .05), (-.66, .10), (-.86, .24)): X, Z = u*L, a*w; V_.append((x+X*ca+Z*sa, y+b+k*(1 if b > .2 else .7), z-X*sa+Z*ca))
        if i: F_ += [(10*(i-1)+j, 10*i+j, 10*i+(j+1) % 10, 10*(i-1)+(j+1) % 10) for j in range(10)]
    def col(P, m): h = P[:, 1]-y; return mix(mix(c0, c1, ss(h, .02, .20)), '#fff0c4', ss(h, .215, .225))
    ob = W.mesh(V_, F_, col, 'trim', smooth_=False); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free(); [W.box((x+q*L*ca, y+.17, z-q*L*sa), (.10, .025, .44), '#e8b878', 'wood', rot=(0, yaw, 0)) for q in (-.38, .30)]
W.add([ell((.18, -.115, -.66), .72, .03, .17)], '#8a5a40', 'wood', res=.5); xuong(.18, -.22, -.66, 1.0); W.add([rod((-.45, .06, -.58), (.72, .12, -.72), .018, m=6), ell((.86, .125, -.735), .17, .014, .065, (0, 6, 3))], '#e8a05c', 'wood', res=.45); W.block(.18, -.60, 1.02, .30)
W.mark('gia', 3.42, .047, -.62); W.clear(2.6, 4.3, -1.2, -.1); W.mark('sa', 2.02, .53, -.66)
W.box((2.02, .26, -.66), (1.02, .04, .50), '#e0b078', 'wood') if 0 else None
[W.cyl((2.02+a*.44, .035, -.66+b*.17), .032, .47, TE, prof='trim', res=.4) for a in (-1, 1) for b in (-1, 1)]; W.box((2.02, .515, -.66), (1.06, .035, .48), '#e8bc84', 'wood'); W.block(2.02, -.66, .54, .26)
# cây lười hay leo, cù lao nhỏ
cecropia(-1.55, -2.75, 1.0, -.5, ((-.75, 2.35, .05), (.62, 2.75, -.12)), .03); W.clay([([ell((0, 0, 0), .62, .20, .36)], lambda P, n: mix('#8a6a50', '#7cb85c', ss(n[:, 1], .3, .8)))], (-1.62, -.22, -2.82), voxel=.05, tris=300, clay_amp=0, prof='stone'); duongxi(W, -1.95, -2.62, .36, y=-.04); W.mark('than', -1.44, 1.2, -2.70)
beo(-2.0, -1.45, 1.0); beo(-.55, -3.9, 1.2); beo(-5.6, -.8, 1.1)
caynuoc(-5.6, -3.4, 1.15); caynuoc(6.15, -3.3, 1.2); caynuoc(-2.9, -7.6, 1.35); cecropia(5.75, -5.8, 1.15, -.5, ((-.7, 2.3, 0), (.7, 2.6, 0))); lato(W, 5.55, -.95, .85, y=-.10); dayleo(W, -6.4, -5.1, 2.7, -3.0, 4, 1.1); chuoihoa(W, 6.3, -1.0, 1.0)
ech(4.72, .035, -.28, 1.0, 200); tucang(XR+.55, 2.98, -2.3, 1.25, 1)
# ── b · cầu ván giữa rừng ngập: bờ đất, hàng cọc, mặt nước trong
W.zone('b')
W.clay([([ell((0, 0, 0), 1.35, .20, .40), ell((-.9, .0, -.1), .85, .21, .42), ell((.78, -.03, .02), .42, .16, .30)], lambda P, n: mix(mix('#a87c58', '#e0bc88', ss(n[:, 1]+nz3(P, 4)*.3, -.1, .8)), '#8cbc5c', ss(nz3(P, 3, 5)+n[:, 1]*.5-P[:, 2]*2.4, .85, 1.15)*.9))], (-2.60, -.13, -1.72), voxel=.045, tris=1100, clay_amp=.006, prof='stone')
for k, x in enumerate((-2.0, -1.1, -.2, .7, 1.6)):   # năm cọc cách đều nhau
    c = (OR, YE, YE, YE, YE)[k]; W.cyl((x, -.6, -2.18), .042, 1.02, CR, prof='trim', res=.45); W.add([cyl((x, .20, -2.18), (x, .34, -2.18), .047, n=12)], RE if k else TE, 'trim', res=.45); W.ball((x, .45, -2.18), .062, c, res=.45); W.mark(f'coc{k}', x, .45, -2.18)
for a in np.arange(-4.4, 4.5, 1.1): W.cyl((float(a), -.02, -.02), .036, .36, '#d8b468', prof='trim', res=.4); W.ball((float(a), .36, -.02), .046, (RE, BL)[int(round(a/1.1)) % 2], res=.4); W.block(float(a), -.02, .05)
W.add(rods([(-4.4+8.8*t, .28-.08*abs(math.sin(t*8*math.pi)), -.02) for t in np.linspace(0, 1, 49)], .014, m=5), '#fff0c8', res=.35)
W.sign('Đứng cách\nbạn lười 2 mét', (3.62, .92, -.42), 1.18, .50, bg='#fff4dc', fg='#2f7f94', edge='#58b0b8', post=True)
W.pier(-4.75, -3.55, -1.05, .0, y=.035, posts=False); W.bench(-4.15, -.70, .95, col='#e0a468', back=True); caynuoc(-4.35, -3.1, 1.2); cecropia(-2.95, -2.75, .95, -.45, ((-.6, 2.3, .1), (.6, 2.6, -.1)), .05); caynuoc(4.75, -2.75, 1.25); caynuoc(1.0, -7.4, 1.35); cecropia(2.55, -4.6, 1.1, -.5, ((-.65, 2.3, .1), (.7, 2.7, 0)))
# cầu dây thừng nối hai cây cho lười (cao trên đầu)
B0, B1 = np.array([-4.2, 2.35, -2.95]), np.array([4.6, 2.35, -2.65]); bq = lambda t, dz=0, dy=0: tuple(B0+(B1-B0)*t+np.array([0, -.42*math.sin(math.pi*t)+dy, dz])); W.add([p for dz in (-.09, .09) for p in rods([bq(t, dz) for t in np.linspace(0, 1, 19)], .020, m=5)]+[rod(bq(t, -.09), bq(t, .09), .014, m=4) for t in np.linspace(.02, .98, 34)], '#f0dcae', 'wood', res=.3, bake=False)
for k, (q, L) in enumerate(((3.55, .72), (3.95, .95), (4.25, .78), (5.35, .95), (5.75, .75))): tosao(q, 2.72, -2.55-.05*(k % 2), L)
W.add([cap((3.3, 2.74, -2.6), (6.0, 2.72, -2.6), .045)], '#84685c', 'wood', res=.4, bake=False)
beo(2.55, -.85, .9); beo(-.65, -3.0, 1.2); beo(3.2, -2.1, 1.1, False); beo(.95, -3.4, 1.0); duongxi(W, -3.3, -1.95, .42, y=.06); lato(W, -4.95, -2.0, .9, y=-.1); lato(W, 5.7, -1.0, .9, y=-.1); khuc(W, 2.1, -2.75, 1.3, .14, 8) if 0 else W.add([cap((1.55, -.10, -2.75), (2.95, -.04, -2.62), .12, .10)], lambda P, n: mix('#6a5058', '#84b85c', ss(n[:, 1], .2, .9)), 'wood', res=.5)
W.add([ell((.2, -.10, -5.4), .30, .05, .10), ell((.52, -.08, -5.4), .14, .045, .07), ball((.42, -.03, -5.36), .028), ball((.42, -.03, -5.45), .028)], '#5c7c58', 'stone', res=.4); dacum(W, 6.3, -.75, .4) if 0 else None   # cá sấu nhỏ nằm tuốt đằng xa
W.mark('dongho', -.72, -.12, -.78); ech(-4.55, .47, -.68, 1.0, 20)
# ── c · chiếc xuồng khổng lồ cắt dọc làm bể bơi, buồm làm phông, bờ đất phía sau
W.zone('c'); W.pier(-4.9, 4.9, -3.75, .0, y=.03, posts=False); ZF, ZB, YW, YF = -1.22, -2.36, 1.02, .20; XL = 2.12
ca = lambda P: nz3(P, 2.6, 3)
nx, ny = 34, 10; W.mesh([(-XL+2*XL*u/nx, YF+(YW-YF)*v/ny, ZB) for v in range(ny+1) for u in range(nx+1)], [(v*(nx+1)+u, v*(nx+1)+u+1, (v+1)*(nx+1)+u+1, (v+1)*(nx+1)+u) for v in range(ny) for u in range(nx)], lambda P, n: mix(mix('#2f86ac', '#8cdcea', ss(P[:, 1]+ca(P)*.12, YF, YW)), '#dcfaff', ss(-np.abs(nz3(P, 4.2, 4)), -.09, -.01)*.42*ss(P[:, 1], YF+.1, YW)), 'glow', flip_to=(0, 0, 1), bake=False, smooth_=True)
W.mesh([(-XL+2*XL*u/nx, YF+.004, ZF+(ZB-ZF)*v/6) for v in range(7) for u in range(nx+1)], [(v*(nx+1)+u, v*(nx+1)+u+1, (v+1)*(nx+1)+u+1, (v+1)*(nx+1)+u) for v in range(6) for u in range(nx)], lambda P, n: mix(mix('#e8d8a8', '#c4d4b4', ss(ca(P), -.4, .5)), '#fffbe0', ss(-np.abs(nz3(P, 4.6, 6)), -.10, -.01)*.7), 'glow', flip_to=(0, 1, 0), bake=False, smooth_=True)
W.mesh([(-XL+2*XL*u/nx, YW+.012*math.sin(u*1.3+v*1.7), -1.70+(ZB+1.70)*v/5) for v in range(6) for u in range(nx+1)], [(v*(nx+1)+u, v*(nx+1)+u+1, (v+1)*(nx+1)+u+1, (v+1)*(nx+1)+u) for v in range(5) for u in range(nx)], lambda P, n: mix(mix('#6cc8dc', '#b4ecf0', ss(ca(P*np.array([1, 1, 2.4])), -.5, .5)), '#ffffff', ss(-np.abs(nz3(P*np.array([1, 1, 2.2]), 3.4, 8)), -.07, -.01)*.7), 'glow', flip_to=(0, 1, 0), bake=False, smooth_=True)
W.add(rods([(-XL+2*XL*u/36, YW+.014*math.sin(u*1.2), -1.70) for u in range(37)], .012, m=4), '#f4ffff', 'glow', res=.3, bake=False)
# mạn xuồng: thành trước thấp, mũi và lái cong vút lên hai bên
W.add([box((0, .115, ZF+.02), XL+.05, .095, .06, .03)], TE, 'trim', res=.6); W.box((0, .215, ZF+.02), (2*XL+.1, .03, .16), '#fff0c4', 'trim')
for s in (-1, 1):
    V_, F_ = [], []; prof = [(0, .03, YW+.10), (.18, .04, YW+.14), (.40, .20, YW+.24), (.62, .46, YW+.38), (.80, .84, YW+.55), (.90, 1.24, YW+.66)]
    for dx, y0, y1 in prof:
        w = (1-(dx/.92)**2.2); zc = (ZF+ZB)/2-.03; V_ += [(s*(XL+dx), y0, zc+.60*w+.03), (s*(XL+dx), y1, zc+.64*w+.03), (s*(XL+dx), y1, zc-.64*w-.03), (s*(XL+dx), y0, zc-.60*w-.03)]
    for i in range(5): b = 4*i; F_ += [(b+j, b+4+j, b+4+(j+1) % 4, b+(j+1) % 4) for j in range(4)]
    F_ += [(0, 1, 2, 3), (20, 21, 22, 23)]; ob = W.mesh(V_, F_, lambda P, n: mix(mix('#247888', '#48b0b4', ss(P[:, 1], .1, 1.5)), RE, ss(-np.abs(P[:, 1]-.62-.55*ss(np.abs(P[:, 0]-W.x0), XL, XL+.9)), -.075, -.065)), 'trim', smooth_=False); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free()
    W.add(rods([(s*(XL+a), y+.01, (ZF+ZB)/2+.64*(1-(a/.92)**2.2)) for a, _, y in prof], .035, m=6), '#fff0c4', 'trim', res=.4); W.add([ball((s*(XL+.92), YW+.70, (ZF+ZB)/2-.03), .10)], YE, 'trim', res=.5); W.block(s*(XL+.42), (ZF+ZB)/2, .46, .60)
W.block(0, (ZF+ZB)/2, XL, .62)
# bờ đất phía sau, cao hơn mặt nước một chút
W.box((0, .62, -2.93), (2*XL+.1, 1.24, .92), '#c89868', 'stone'); W.box((0, 1.13, -2.42), (2*XL+.1, .21, .10), '#c89868', 'stone'); W.mesh([(-XL-.05, 1.245, -2.36), (XL+.05, 1.245, -2.36), (XL+.05, 1.245, -3.36), (-XL-.05, 1.245, -3.36)], [(0, 1, 2, 3)], '#f0d0a0', 'stone', 'dirt', flip_to=(0, 1, 0)); W.add([ell((x+.12*W.rs.uniform(-1, 1), 1.17, -2.37), .17, .085, .06) for x in np.arange(-2.0, 2.05, .27)], lambda P, n: mix('#4c9c54', '#b4e070', ss(n[:, 1], -.2, .9)), 'foliage', res=.34)
for k, x in enumerate((-1.10, -.30, .50, 1.30)):   # vạch chia khúc chung cho hai làn
    W.cyl((x, 1.24, -3.18), .030, .78, CR, prof='trim', res=.4); W.add([extr([(0, 0), (.30, -.10), (0, -.20)], .02)], (TE, YE, YE, RE)[k], 'trim', at=(x+.03, 2.0, -3.18), res=.4); W.cyl((x, YF, ZB+.05), .022, YW-YF+.14, (TE, YE, YE, RE)[k], prof='trim', res=.4); W.ball((x, YW+.05, ZB+.09), .055, (TE, YE, YE, RE)[k], res=.4)
# cánh buồm
W.cyl((-2.28, .0, -3.60), .065, 3.02, '#c08a5c', prof='wood', res=.45); W.cyl((2.28, .0, -3.60), .055, 2.62, '#c08a5c', prof='wood', res=.45); nu, nv = 18, 9
W.mesh([(-2.2+4.4*u/nu, 1.12+(1.80-.42*u/nu)*v/nv, -3.62-.16*math.sin(math.pi*u/nu)*math.sin(math.pi*v/nv)) for v in range(nv+1) for u in range(nu+1)], [(v*(nu+1)+u, v*(nu+1)+u+1, (v+1)*(nu+1)+u+1, (v+1)*(nu+1)+u) for v in range(nv) for u in range(nu)], lambda P, n: mix(mix('#ffeecb', '#fffaea', ss(P[:, 1], 1.1, 2.5)), '#a8dcd4', ss(-np.abs(((P[:, 0]-W.x0+2.2) % 1.1)-.55), -.085, -.07)*.55), 'trim', flip_to=(0, 0, 1), bake=False, smooth_=True); W.add([cap((-2.36, 2.96, -3.60), (2.36, 2.54, -3.60), .042)], '#c08a5c', 'wood', res=.4)
W.sign('Đường Bơi Lười', (3.92, .98, -.62), 1.30, .34, bg=RE, edge='#b8443a', post=True); W.mark('nhom', -3.12, .03, -.52)
caynuoc(-5.4, -3.9, 1.25); caynuoc(5.75, -4.1, 1.3); cecropia(-3.55, -4.75, 1.1, -.5, ((-.7, 2.3, .1), (.7, 2.7, 0))); cecropia(3.75, -4.9, 1.05, -.5, ((-.7, 2.4, .1), (.7, 2.6, 0))); lato(W, -4.55, -1.9, .85, y=.03); lato(W, 4.6, -1.9, .85, y=.03); W.barrel(-4.35, -.95, .22, .5, col='#5a9cb4', y=.03); W.crate(4.3, -1.35, .38, y=.03); W.add([ring((-4.35, .58, -.95), .17, .05, 'y', 16)], RE, 'trim', res=.4); tucang(4.3, .42, -1.35, 1.15, -1); beo(-5.7, -1.0, 1.0); beo(5.9, -1.2, 1.1)
chuoihoa(W, -3.75, -2.7, 1.0) if 0 else None
# ── chung: bìa trước và rừng xa
W.zone('all', 0)
for x in (-7.0, 5.9): duongxi(W, x, 1.42, .34, n=7)
for x in (-7.1, 6.55): beo(x, -1.5, 1.2); lato(W, x+.5, -.85, .8, y=-.1)
for x, z in ((-20.5, -3.2), (19.8, -3.4)): duoc(W, x, z, 1.25, y=-.55)
forest_dry(W, .85, zmin=-18.5); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
