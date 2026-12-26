import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
from PIL import Image, ImageDraw, ImageFont
A = Beasts('/home/user/book/ch16')
# Cú lợn lưng xám (Tyto javanica): mặt trắng hình trái tim, lưng vàng cát pha xám lốm đốm, bụng trắng kem chấm đen, không có túm lông tai. Nhìn về +x
VG, VG2, XA, TR, KE = '#ecc48c', '#cc9458', '#8e90a8', '#fffaf2', '#fff0d8'
def hs(a, s): v = np.sin(a @ np.array([127.1, 311.7, 74.7])+s*17.3)*43758.5453; return v-np.floor(v)
def cham(P, f, r, seed=1, keep=.75):   # chấm nhỏ rải trong từng ô
    Q = P*f; I = np.floor(Q); d = np.full(len(P), 9.); o = d.copy()
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            for k in (-1, 0, 1):
                C = I+[i, j, k]; J_ = C+.5+.30*(np.stack([hs(C, seed), hs(C, seed+1), hs(C, seed+2)], 1)*2-1); ok = hs(C, seed+3) < keep; q = np.linalg.norm(Q-J_, axis=1)+np.where(ok, 0, 9); u = np.linalg.norm((Q-J_-[0, -.24, 0])*[1, 1, 1], axis=1)+np.where(ok, 0, 9); d = np.minimum(d, q); o = np.minimum(o, u)
    return ss(-d, -r-.05, -r+.02), ss(-o, -r*.8-.05, -r*.8+.02)
def lung(P, n, dirv=(-.35, -.94, 0), f=62):   # lưng: vàng cát, mạng xám tro, chấm trắng viền đen
    c = plume(P, VG, VG2, 92, dirv=dirv, amt=.55, hi=.12); c = mix(c, XA, ss(nz3(P*[1, .6, 1], 120, 3, 2), -.05, .38)*.78); a, b = cham(P, f*1.25, .15, 4, .9); c = over(c, '#4c3c48', b*.9); return over(c, '#fffaf0', a)
def bung(P, n): c = plume(P, TR, KE, 78, dirv=(-.1, -1, 0), amt=.55, hi=.10); a, _ = cham(P, 58, .11, 9, .55); return over(shade(c, n, '#a89cc0', .30), '#6a5460', a)
def tim(z, y):   # đĩa mặt hình trái tim: khoảng cách có dấu
    return np.minimum(e2(z, y, .0165, .0030, .0225, .0385, -24), e2(z, y, -.0165, .0030, .0225, .0385, 24))
def matcu(F, c, r, bone):   # mắt đen láy nhìn thẳng ra trước, không có phần nào đảo được
    c = np.array(c, float)
    def col(P, n):
        x, y = (P[:, 2]-c[2])/r, (P[:, 1]-c[1])/r; k = mix('#2a1c24', '#5a3a34', ss(np.hypot(x, y), .55, .95)*ss(-y, -.1, .6)); k = over(k, '#ffffff', ss(-np.hypot(x+.28, y-.38), -.34, -.24)); return over(k, '#cfe0ff', ss(-np.hypot(x-.36, y+.36), -.17, -.09)*.9)
    F.part('mat', field([ell(tuple(c), r*.74, r, r)]), col, bone, tris=260, voxel=r/8, density=2.4, cull=False, occl=False)
def dau(F, o, k, bone, T=1.0, D=1.0, lid=None):
    q = lambda x, y, z=0: (o[0]+x*k, o[1]+y*k, o[2]+z*k)
    def c(P, n):
        x, y, z = (P[:, 0]-o[0])/k, (P[:, 1]-o[1])/k, (P[:, 2]-o[2])/k; fr = ss(x, .008, .016); d = tim(z, y)+.0010*nz3(P/k, 220); back = lung(P, n, (-.6, -.75, 0), 60); back = back*(1-ss(-y, .016, .034)[:, None]*ss(x, -.02, .01)[:, None])+hexrgb(KE)*(ss(-y, .016, .034)*ss(x, -.02, .01))[:, None]
        w = mix(TR, '#f6e2d0', ss(np.abs(np.sin(np.arctan2(y-.006, np.abs(z)-.018)*13)), .86, 1)*.5*ss(np.hypot(np.abs(z)-.0185, y-.006), .010, .018)); w = over(w, '#d8965c', soft(e2(np.abs(z), y, .0085, -.0010, .0065, .0050, 40), .003)*.75)
        a = (soft(d+.0022, .0009)*fr)[:, None]; c = over(back, '#8c5434', soft(np.abs(d+.0002)-.0024, .0008)*fr*(.72+.28*np.sin(np.arctan2(y, z)*46))); return c*(1-a)+w*a
    F.part('dau', field([ell(q(-.004, .002), .0440*k, .0450*k, .0490*k)]+[ell(q(.0245, .003, s*.0175), .0165*k, .0380*k, .0250*k, (s*0, s*-14, 0)) for s in (1, -1)]+[(cap(q(.040, .024), q(.0475, -.006), .0040*k, .0058*k), .006*k)], k=.012*k), c, bone, tris=int(2100*T), voxel=.0017*k, density=1.7*D, tint=(.70, .62, .70))
    F.part('mo', field([cap(q(.0480, -.006), q(.0545, -.0165), .0058*k, .0046*k), cap(q(.0545, -.0165), q(.0525, -.0265), .0046*k, .0018*k)], k=.004*k), lambda P, n: mix('#f6d0b0', '#c88a78', ss(-(P[:, 1]-o[1])/k, .016, .026)), bone, tris=240, voxel=.0011*k, density=1.4, cull=False)
    for s in (1, -1):
        matcu(F, q(.0385, .0065, s*.0190), .0112*k, bone)
        if lid: F.part('mi', field([ell(q(.0240, .0065, s*.0190), .0095*k, .0124*k, .0124*k)]), lambda P, n: mix(KE, '#c88a5c', ss(-(P[:, 1]-o[1])/k, .000, .006)), lid, tris=200, voxel=.0013*k, cull=False, occl=False)
def canhgap(F, c, r, s, bone, rz=-10):   # cánh xếp bên mình, lông dài có vằn
    c = (c[0], c[1], s*c[2])
    def col(P, n): b = lung(P, n); t = c[1]-P[:, 1]; v = ss(t, r[1]*.10, r[1]*.45); e = mix(VG, '#8c5c40', ss(np.sin((P[:, 1]+P[:, 0]*.4)*270), .25, .7)*.75); e = mix(e, '#fff2dc', ss(np.abs(np.sin((P[:, 0]-P[:, 1]*.18)*330)), .93, 1)*.35); return b*(1-v[:, None])+e*v[:, None]
    F.part('canh', field([ell(c, *r, (s*3, 0, rz))]), col, bone, tris=620, voxel=.0020, density=1.1)
def chan(F, x, y0, s, bone, r=1.0):
    z = s*.019*r; F.part('dui', field([cap((x-.006, y0, z), (x+.004, .012*r, z), .0170*r, .0075*r)]), lambda P, n: shade(plume(P, TR, KE, 80, dirv=(0, -1, 0), amt=.4), n, '#a89cc0', .3), bone, tris=260, voxel=.0017, cull=False)
    F.part('ngon', field([cap((x+.003, .010*r, z), (x+.022*r, .0045, z+k*.0105*r), .0050*r, .0036*r) for k in (-1, 0, 1)]+[cap((x+.002, .010*r, z), (x-.013*r, .0040, z), .0046*r, .0032*r)], k=.004), '#e8c8a8', bone, tris=260, voxel=.0012, cull=False)
    F.part('vuot', field([cap((x+.021*r, .0050, z+k*.0105*r), (x+.0285*r, .0012, z+k*.0125*r), .0026*r, .0009) for k in (-1, 0, 1)], k=.001), '#4a3440', bone, tris=110, voxel=.0008, cull=False, occl=False)
def duoi(F, a, b, bone):
    a, b = np.array(a), np.array(b); u = (b-a)/np.linalg.norm(b-a); m = np.array([u[1], -u[0], 0])
    F.part('duoi', field([cap(tuple(a), tuple(b+[0, 0, z]), .012, .013) for z in (-.013, 0, .013)], k=.008, clip=lambda P: np.abs((P-a) @ m)-.0045), lambda P, n: mix(mix(VG, XA, ss(nz3(P, 60), 0, .8)*.5), '#6c4a40', ss(np.sin((P @ u)*300), .35, .8)*.75), bone, tris=360, voxel=.0017, cull=False)
# ───────── bạn cú đậu cành (cảnh 1, 2, 4): thân và chân đứng yên, chỉ khớp dau quay
@A('cu', dict(root=(None, (0, 0, 0)), than=('root', (0, .07, 0)), dau=('than', (0, .245, 0)), duoi=('than', (-.040, .075, 0))), tall=.35, reach=.13, azim=58, q=82)
def f(F):
    def than(P, n): b = bung(P, n); l = lung(P, n); a = ss(P[:, 0]+.012+(P[:, 1]-.15)*-.10+.004*nz3(P, 70), -.004, .010)[:, None]; return l*(1-a)+b*a
    F.part('than', field([ell((-.006, .160, 0), .046, .074, .049, (0, 0, -10)), ell((-.018, .110, 0), .038, .052, .042, (0, 0, -14)), ell((0, .222, 0), .043, .036, .046)], k=.030), than, 'than', tris=1700, voxel=.0023, density=1.2, tint=(.70, .62, .70))
    for s in (1, -1): canhgap(F, (-.022, .138, .0425), (.030, .080, .0125), s, 'than'); chan(F, .006, .082, s, 'than')
    duoi(F, (-.044, .085, 0), (-.074, .000, 0), 'duoi'); dau(F, (.000, .283, 0), 1.06, 'dau')
# ───────── bạn cú đang lượn êm
JB = dict(root=(None, (0, 0, 0)), than=('root', (0, .11, 0)), dau=('than', (.056, .115, 0)), vaiA=('than', (.012, .125, .026)), coA=('vaiA', (.012, .127, .125)), vaiB=('than', (.012, .125, -.026)), coB=('vaiB', (.012, .127, -.125)))
@A('cubay', JB, tall=.24, reach=.29, elev=24, azim=52, q=78)
def f(F):
    def two(P, n): a = ss(n[:, 1]+.10*nz3(P, 60), -.10, .22)[:, None]; return bung(P, n)*(1-a)+lung(P, n, (-1, 0, 0))*a
    F.part('than', field([ell((.012, .112, 0), .062, .036, .038), ell((-.045, .110, 0), .050, .024, .027)], k=.030), two, 'than', tris=1100, voxel=.0022, density=1.1)
    F.part('duoi', field([cap((-.075, .110, 0), (-.135, .108, z), .012, .014) for z in (-.022, 0, .022)], k=.010, clip=lambda P: np.abs(P[:, 1]-.109)-.0042), lambda P, n: mix(mix(VG, TR, ss(-n[:, 1], 0, .5)), '#7c5444', ss(np.sin(P[:, 0]*230), .4, .8)*.6*ss(n[:, 1], -.4, .4)), 'than', tris=320, voxel=.0018, cull=False)
    for s in (1, -1): F.part('chan', field([cap((-.03, .092, s*.014), (-.098, .092, s*.013), .0100, .0052)]+[cap((-.098, .092, s*.013), (-.116, .090, s*(.013+k*.006)), .0042, .0026) for k in (-1, 0, 1)], k=.004), lambda P, n: mix(TR, '#d8b498', ss(-P[:, 0], .092, .100)), 'than', tris=260, voxel=.0016, cull=False)
    dau(F, (.086, .117, 0), .94, 'dau')
    for s, a, b in ((1, 'vaiA', 'coA'), (-1, 'vaiB', 'coB')):
        def shape(P):   # cánh rộng, tròn đầu
            z = (np.abs(P[:, 2])-.018)/.262; x = P[:, 0]; zc = np.clip(z, 0, 1); lead = .050+.020*np.sin(zc*2.6)-.075*zc**3.4; tr = lead-(.098+.012*np.sin(zc*3))*np.sqrt(np.clip(1-zc**5.0, 0, 1)); tr = tr+.0050*np.abs(np.sin(zc*30))*(zc > .1); d = np.maximum(np.maximum(x-lead, tr-x), np.maximum(-z, z-1)*.262); return np.maximum(d*.8, np.abs(P[:, 1]-.125-.012*np.sin(zc*2.8))-.0030-.0030*(1-zc))
        def canh(P, n):
            z = np.abs(P[:, 2]); x = P[:, 0]; up = ss(n[:, 1], -.15, .15)[:, None]; l = lung(P, n, (-1, 0, 0)); lead = .050+.020*np.sin(np.clip((z-.018)/.262, 0, 1)*2.6); b = ss(lead-x, .040, .056)[:, None]; e = mix(mix(VG, KE, .25), '#7c5444', ss(np.sin((x+z*.10)*210), .30, .75)*.7); e = mix(e, '#5c4038', ss(np.abs(np.sin(z*150)), .95, 1)*.45); top = l*(1-b)+e*b; und = mix(TR, '#d8c8c8', ss(np.sin((x+z*.10)*210), .5, .9)*.55*b[:, 0]); return und*(1-up)+top*up
        F.part('canh', field([sdf(shape)]), canh, None, tris=1100, voxel=.0024, box=((-.10, .105, min(s*.015, s*.285)), (.085, .155, max(s*.015, s*.285))), cull=False, occl=False, density=1.1, weights=lambda P, a=a, b=b: (lambda t: {a: 1-t, b: t})(ss(np.abs(P[:, 2]), .100, .150)))
# ───────── mô hình khổng lồ: khoét lông một bên để thấy đủ mười bốn đốt cổ hình chữ S
S_ = np.array([(-.052, .180), (-.029, .1795), (-.009, .187), (.002, .205), (-.001, .227), (-.008, .247), (-.008, .331)]); seg_ = np.linalg.norm(np.diff(S_, axis=0), axis=1); L_ = np.r_[0, np.cumsum(seg_)]
def at(t): i = min(len(seg_)-1, int(np.searchsorted(L_, t, 'right')-1)); u = (t-L_[i])/seg_[i]; return S_[i]*(1-u)+S_[i+1]*u
N = 14; ST = L_[-1]/N; NODE = [at(ST*i) for i in range(N+1)]
def gan(P):   # tham số dọc cổ (theo đốt) và khoảng cách trong mặt phẳng xy
    d = np.full(len(P), 9.); t = np.zeros(len(P))
    for i in range(len(seg_)):
        a, b = S_[i], S_[i+1]; ab = b-a; u = np.clip(((P[:, 0]-a[0])*ab[0]+(P[:, 1]-a[1])*ab[1])/(ab @ ab), 0, 1); r = np.hypot(P[:, 0]-a[0]-u*ab[0], P[:, 1]-a[1]-u*ab[1]); t = np.where(r < d, L_[i]+u*seg_[i], t); d = np.minimum(d, r)
    return t/ST, d
JT = dict(root=(None, (0, 0, 0)), than=('root', (0, .06, 0)), duoi=('than', (-.075, .075, 0)))
for i in range(N): JT[f'd{i+1}'] = ('than' if i == 0 else f'd{i}', (*NODE[i], 0))
JT['dau'] = ('d14', (-.008, .331, 0)); JT['mi'] = ('dau', (.036, .3925, 0))
def wc(P):   # da mạch máu uốn theo từng đốt
    t, _ = gan(P); t = np.clip(t, 0, N-1e-6); i = np.floor(t).astype(int); u = ss(t-i, .30, 1.0); W = {f'd{k+1}': np.zeros(len(P)) for k in range(N)}
    for k in range(N): W[f'd{k+1}'] = np.where(i == k, 1-u*(k < N-1), 0)+np.where(i == k-1, u, 0)
    return W
@A('cuto', JT, tall=.43, reach=.13, azim=16, elev=6, q=78)
def f(F):
    R0 = .0255
    def ruot(P): _, d = gan(P); return np.maximum(np.maximum(d-R0, -.0225-P[:, 2]), .152-P[:, 1])   # phần khoét
    def vo(P, n):
        _, d = gan(P); b, l = bung(P, n), lung(P, n); xc = np.interp(P[:, 1], [.05, .16, .19, .205, .247, .33], [-.050, -.040, -.012, .000, -.010, -.010]); a = ss(P[:, 0]-xc+.004*nz3(P, 70), .000, .014)[:, None]; c = l*(1-a)+b*a; k = ruot(P); c = over(c, '#ffd0b0', soft(k-.0030, .0006)*(P[:, 2] > -.02)); c = over(c, '#1f6478', soft(k-.0009, .0006)); return over(c, '#123f58', soft(k-.0009, .0006)*ss(-P[:, 2], .014, .022)*.6)
    F.part('than', field([ell((-.046, .118, 0), .056, .074, .052, (0, 0, -14)), ell((-.050, .160, 0), .042, .034, .042)]+[(cap((*S_[i], 0), (*S_[i+1], 0), .0415, .0405), .020) for i in range(1, 5)]+[(cap((*S_[5], 0), (-.008, .322, 0), .0405, .0385), .020)], k=.026, clip=lambda P: np.maximum(P[:, 1]-.3215, -ruot(P))), vo, 'than', tris=3000, voxel=.0024, density=1.0, tint=(.70, .62, .70), occl=False)
    for s in (1, -1): canhgap(F, (-.066, .092, .0455), (.030, .058, .0120), s, 'than', -16); chan(F, -.036, .062, s, 'than', 1.1)
    duoi(F, (-.078, .070, 0), (-.100, .010, 0), 'duoi')
    for i in range(N):   # từng đốt: thân đốt, gai sau, hai vòng xương rộng cho mạch máu
        a, b = np.array(NODE[i]), np.array(NODE[i+1]); u = (b-a)/np.linalg.norm(b-a); m = np.array([-u[1], u[0]]); g = ST*.10; p, q = a+u*g, b-u*g; c = (a+b)/2; sm = 1-.10*(i/13); rz = math.degrees(math.atan2(u[1], u[0]))-90
        pr = [cap((*(p+u*.0034), 0), (*(q-u*.0034), 0), .0070*sm, .0066*sm), ell((*p, 0), .0078*sm, .0030, .0078*sm, (0, 0, rz)), ell((*q, 0), .0078*sm, .0030, .0078*sm, (0, 0, rz)), cap((*(c+m*.006), 0), (*(c+m*.0135-u*.002), 0), .0034, .0020)]
        for s in (1, -1): pr += [cap((*(c+u*dy+m*dx), s*.0060), (*(c+u*dy2+m*dx2), s*zz), .0019, .0019) for dx, dy, dx2, dy2, zz in ((.0052, 0, .0052, 0, .0125), (-.0052, 0, -.0052, 0, .0125), (.0052, 0, -.0052, 0, .0125))][:2]+[cap((*(c+m*.0052), s*.0125), (*(c-m*.0052), s*.0125), .0019, .0019)]
        F.part(f'dot{i+1}', field(pr, k=.0028), lambda P, n, c=c, u=u: shade(mix('#fff4d8', '#f0cf94', ss(np.abs((P[:, 0]-c[0])*u[0]+(P[:, 1]-c[1])*u[1]), .0030, .0056)), n, '#a87c78', .35), f'd{i+1}', tris=230, voxel=.0012, density=1.0, cull=False, occl=False)
    for s in (1, -1):   # hai đường máu luồn qua vòng xương
        pts = [(*at(t), s*.0088) for t in np.linspace(.004, L_[-1], 30)]; F.part('mach', field([cap(pts[i], pts[i+1], .0021, .0021) for i in range(29)], k=.001), lambda P, n: mix('#d83440', '#ff8a7c', ss(n[:, 2]*.6+n[:, 0]*.5, .1, 1)), None, tris=560, voxel=.0010, density=.8, cull=False, occl=False, weights=wc)
    dau(F, (-.004, .3775, 0), 1.14, 'dau', lid='mi')
# ───────── mười bốn thẻ số cạnh từng đốt
def chu(txt, size): im = Image.new('L', (256, 256), 0); ImageDraw.Draw(im).text((128, 132), txt, font=ImageFont.truetype(FONT, size), fill=255, anchor='mm'); return np.asarray(im, float)/255
import glob; FONT = [p for p in glob.glob('/home/user/book/tools/blender/fonts/*.ttf')][0]
def dan(P, c, r, M): u = np.clip(((P[:, 0]-c[0])/r*.5+.5)*255, 0, 255).astype(int); v = np.clip((.5-(P[:, 1]-c[1])/r*.5)*255, 0, 255).astype(int); return M[v, u]
TAG = []
for i in range(N): c = (NODE[i]+NODE[i+1])/2; a, b = NODE[i], NODE[i+1]; u = (b-a)/np.linalg.norm(b-a); m = np.array([u[1], -u[0]]); TAG.append(c+m*((.026, .046)[i % 2] if i < 6 else (-.031, .034)[i % 2]))
@A('so14', dict(root=(None, (0, 0, 0)), **{f'k{i+1}': ('root', (*TAG[i], .058)) for i in range(N)}), tall=.36, reach=.09, azim=0, elev=0, q=88)
def f(F):
    for i in range(N):
        c, r = TAG[i], .0112; M = chu(str(i+1), 170 if i < 9 else 140); bg = ('#ffc83c', '#6cc4dc', '#ff9a6c')[0 if i < 5 else 1 if i < 9 else 2]
        F.part('the', field([cyl((*c, .0565), (*c, .0595), r, r*.96)]), lambda P, n, c=c, r=r, M=M, bg=bg: over(over(np.tile(hexrgb(bg), (len(P), 1)), '#fffdf4', soft(np.hypot(P[:, 0]-c[0], P[:, 1]-c[1])-r*.80, .0006)), '#3a2c4a', dan(P, c, r, M)*(n[:, 2] > .3)), f'k{i+1}', tris=90, voxel=.0012, density=2.4, cull=False, occl=False)
# ───────── đồng hồ vòng quay, nhìn từ trên xuống: 0 bên phải, quay ngược lên trên, dừng ở ba phần tư
C0 = np.array([0, .16])
def goc(P): return np.degrees(np.arctan2(P[:, 1]-C0[1], P[:, 0]-C0[0])) % 360
def quat(a0, a1, r0, r1, z0, z1):
    def f(P): r = np.hypot(P[:, 0], P[:, 1]-C0[1]); t = np.radians((goc(P)-(a0+a1)/2+180) % 360-180); d = np.maximum(np.abs(t)*r-math.radians((a1-a0)/2)*r, np.maximum(r0-r, r-r1)); return np.maximum(d, np.abs(P[:, 2]-(z0+z1)/2)-(z1-z0)/2)
    return sdf(f)
@A('dongho', dict(root=(None, (0, 0, 0)), kim=('root', (0, .16, .02)), q1=('root', (0, .16, .008)), q2=('root', (0, .16, .008)), q3=('root', (0, .16, .008))), tall=.31, reach=.15, azim=0, elev=0, q=90)
def f(F):
    Ms = [(chu(t, z), (x*.108, .16+y*.108)) for t, x, y, z in (('0', 1, 0, 190), ('90', 0, 1, 150), ('180', -1, 0, 118), ('270', 0, -1, 118))]
    def mat(P, n):
        r = np.hypot(P[:, 0], P[:, 1]-.16); c = np.tile(hexrgb('#fff8e6'), (len(P), 1)); g = goc(P); c = over(c, '#d8d4e4', ss(-r, -.0845, -.0835)*(g > 271.5)); c = over(c, '#e4f2f4', ss(-r, -.0845, -.0835)*(g <= 271.5)); c = over(c, '#3c80a6', ss(r, .126, .1275)); a = np.minimum(g % 90, 90-g % 90); c = over(c, '#8a90b0', (np.radians(a)*r < .0009)*(r < .084)*1.0)
        for M, q in Ms: c = over(c, '#2f5c7c', dan(P, q, .021, M)*(np.abs(P[:, 0]-q[0]) < .0205)*(np.abs(P[:, 1]-q[1]) < .0205)*(n[:, 2] > .4))
        return over(c, '#e8503c', ((np.abs(P[:, 0]-.0035) < .0028)*(P[:, 1] < .152)*(r < .092)*(r > .008))*1.0)
    F.part('mat', field([cyl((0, .16, 0), (0, .16, .010), .137, .135)]), mat, 'root', tris=420, voxel=.0030, density=1.5, cull=False, occl=False)
    for k, c in enumerate(('#ffd45a', '#ffb03c', '#ff8a4c')): F.part(f'q{k+1}', field([quat(k*90+1.5, k*90+88.5, .006, .083, .0095, .0125)]), lambda P, n, c=c: mix(c, '#fff0c0', ss(n[:, 2], .9, 1)*.10), f'q{k+1}', tris=160, voxel=.0022, cull=False, occl=False, density=.6)
    F.part('kim', field([cap((0, .16, .019), (.058, .16, .019), .0068, .0050), ell((0, .16, .019), .017, .017, .006), extr([(.056, .147), (.081, .16), (.056, .173)], .009, (0, 0, .019))], k=.002), lambda P, n: mix('#7a4a34', '#ffcf9c', ss(P[:, 0], .050, .056)), 'kim', tris=420, voxel=.0016, cull=False, occl=False)
    F.part('chan', field([cap((0, .0, -.004), (0, .04, -.004), .008, .008), cyl((0, 0, -.004), (0, .008, -.004), .055, .045)], k=.006), '#8a5c4c', 'root', tris=260, voxel=.0024, cull=False, occl=False, density=.5)
# ───────── bảng hai con mắt: mắt bé đảo trong mí, mắt cú gắn chặt nên cả khuôn mặt phải quay
@A('haimat', dict(root=(None, (0, 0, 0)), nguoi=('root', (-.085, .150, .012)), cu=('root', (.085, .150, -.012))), tall=.27, reach=.18, azim=0, elev=6, q=88)
def f(F):
    F.part('de', field([box((0, .012, -.02), .165, .012, .035, .006)]+[cap((s*.085, .02, -.026), (s*.085, .10, -.026), .010, .010) for s in (-1, 1)], k=.006), lambda P, n: mix('#8a5c4c', '#c89468', ss(n[:, 1], 0, 1)), 'root', tris=420, voxel=.0030, cull=False, occl=False, density=.6)
    def da(P, n):
        x, y = P[:, 0]+.085, P[:, 1]-.150; c = np.tile(hexrgb('#f8d2b4'), (len(P), 1)); c = over(c, '#f4a49a', soft(np.hypot(x+.012, (y+.058)*1.3)-.012, .008)*.7); c = over(c, '#4a2f34', soft(seg2(x, y, [(-.040, .046), (0, .060), (.040, .046)], .0055, .0035), .0008)); return over(c, '#5a343c', soft(np.abs(e2(x, y, 0, 0, .046, .031))-.0022, .0007)*(y > -.004))
    F.part('matnguoi', field([ell((-.085, .150, -.012), .072, .082, .022)], clip=lambda P: -np.maximum(e2(P[:, 0], P[:, 1], -.085, .150, .044, .029), -.014-P[:, 2]), k=.01), da, 'root', tris=900, voxel=.0024, density=1.3, cull=False, occl=False)
    def cau(P, n): d = np.hypot(P[:, 0]+.085, P[:, 1]-.150); fr = P[:, 2] > -.002; c = np.tile(hexrgb('#ffffff'), (len(P), 1)); c = over(c, '#8a5434', ss(-d, -.0195, -.0180)*fr); c = over(c, '#c8844c', ss(-d, -.0160, -.0120)*ss(-(P[:, 1]-.150), 0, .012)*fr); c = over(c, '#201418', ss(-d, -.0095, -.0083)*fr); return over(c, '#ffffff', ss(-np.hypot(P[:, 0]+.079, P[:, 1]-.158), -.0050, -.0038)*fr)
    F.part('caumat', field([ell((-.085, .150, -.022), .042, .042, .034)]), cau, 'nguoi', tris=520, voxel=.0024, density=1.6, cull=False, occl=False)
    def mc(P, n):
        z, y = (P[:, 0]-.085)/2.05, (P[:, 1]-.150)/2.05+.001; d = tim(z, y); c = np.tile(hexrgb('#c8863c'), (len(P), 1)); c = lung(P*.55, n); c = over(c, '#8c5434', soft(d-.0022, .0008)); w = mix(TR, '#f2dcc8', ss(np.abs(np.sin(np.arctan2(y-.006, np.abs(z)-.0185)*13)), .86, 1)*.6); a = soft(d+.0022, .0008)[:, None]; c = c*(1-a)+w*a; return over(c, '#d8965c', soft(e2(np.abs(z), y, .0085, -.001, .0065, .005, 40), .003)*.75)
    F.part('matcu', field([ell((.085, .150, -.014), .094*.92, .088, .030)]+[cap((.085, .196, .010), (.085, .138, .018), .008, .011)], k=.012), mc, 'cu', tris=1000, voxel=.0026, density=1.4, cull=False, occl=False)
    F.part('mo', field([cap((.085, .138, .022), (.085, .108, .028), .011, .005)]), '#f0c0a4', 'cu', tris=140, voxel=.0020, cull=False, occl=False)
    for s in (-1, 1):   # mắt ống: dài ra trước, đế là vòng xương
        x = .085+s*.039; F.part('vong', field([cyl((x, .162, .000), (x, .162, .0205), .0235, .0215)]), '#f0dcb8', 'cu', tris=200, voxel=.0020, cull=False, occl=False)
        F.part('ong', field([cyl((x, .162, .000), (x, .162, .0225), .0185, .0185), ell((x, .162, .0225), .0185, .0185, .0085)], k=.002), lambda P, n, x=x: over(mix('#2a1c24', '#6a4238', ss(np.hypot(P[:, 0]-x, P[:, 1]-.162), .010, .018)*.8), '#ffffff', ss(-np.hypot(P[:, 0]-x+.006, P[:, 1]-.169), -.0060, -.0045)), 'cu', tris=300, voxel=.0018, density=1.6, cull=False, occl=False)
if __name__ == '__main__': A.run()
