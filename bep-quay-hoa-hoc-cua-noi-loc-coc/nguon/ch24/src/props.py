import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch24/src/_raw/props')
W1, W2 = wood('#e2b07a', '#b07c50'), wood('#c8925c', '#94643f', axis=1)
TRE = lambda P_, n: mix('#c89c4c', '#f6dc94', ss(n[:, 1]*.6+n[:, 2]*.5+nz3(P_, 30)*.3, -.3, .9))
def bi(c, r, col, us=10, vs=7, name='b'):
    def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+r*np.sin(t)*np.cos(a), c[1]-r*np.cos(t), c[2]+r*np.sin(t)*np.sin(a)], 1)
    return grid(name, f, us, vs, col, flip=True, jitter=0)
def tru(name, r0, r1, y0, y1, col, us=30, vs=2, a0=0., a1=360., flip=True):   # thành tròn mỏng (có thể chỉ một cung)
    A0, A1 = math.radians(a0), math.radians(a1); w = abs(a1-a0) >= 359.9
    def f(u, v): a = A0+(A1-A0)*u; r = r0+(r1-r0)*v; return np.stack([r*np.cos(a), y0+(y1-y0)*v, r*np.sin(a)], 1)
    return grid(name, f, us, vs, col, flip=flip, jitter=0, wrap=w)
def dia(name, r, y, col, us=30, c=(0, 0), vs=3):
    def f(u, v): a = u*2*math.pi; return np.stack([c[0]+v*r*np.cos(a), y+0*v, c[1]+v*r*np.sin(a)], 1)
    return grid(name, f, us, vs, col, flip=True, jitter=0)
def lat(name, segs, us=28, c=(0, 0, 0)):   # mặt tròn xoay sơn nét: mỗi đoạn [(điểm…), màu]
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*2*math.pi; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=True, jitter=0))
    return fuse(name, out)
# ── lá cải bẹ: cuống to trắng xanh, phiến xoăn; hai mặt. Mọc từ gốc c, cao L, ngả lean độ, xoay yaw
XANH = ('#eef6c4', '#3c9a40', '#a4dc54'); OLIU = ('#f4f0b4', '#90a03c', '#d0cc5c'); VANG = ('#fff2ac', '#d8a828', '#ffe06c'); NHOT = ('#d4d0b0', '#7c8458', '#a8a878')
def cai(L, Wd, c=(0, 0, 0), yaw=0, lean=0, bend=20, col=XANH, seed=0, nu=9, nv=12, ruff=.10, flat=False):
    M = rotm((0, yaw, 0)); a0, a1 = math.radians(lean), math.radians(lean+bend); T = np.linspace(0, 1, 40); an = a0+(a1-a0)*T
    Y = np.concatenate([[0], np.cumsum(np.cos(an[:-1]))])/39*L; Z = np.concatenate([[0], np.cumsum(np.sin(an[:-1]))])/39*L
    def f(u, v):
        s = u*2-1; stem = .30-.10*v; bl = np.clip((v-.34)/.66, 0, 1); w = np.maximum(stem*(1-bl*.6), np.sin(np.clip(bl*1.02+.02, 0, 1)**.72*math.pi)**.62*1.0*(bl > 0)); w = w*Wd/2
        wave = ruff*Wd*np.sin(v*26+s*2+seed)*np.abs(s)**2*np.clip(bl*3, 0, 1); cup = .20*Wd*(s**2)*(1-.5*bl)
        x = s*w; y = np.interp(v, T, Y); z = np.interp(v, T, Z); aa = np.interp(v, T, an); d = cup+wave
        q = np.stack([x, y-np.sin(aa)*d, z+np.cos(aa)*d], 1); return q @ M.T+np.array(c)
    us, vs = np.linspace(0, 1, nu), np.linspace(0, 1, nv)
    U, W_ = np.meshgrid(us, vs); U, W_ = U.ravel(), W_.ravel(); s = np.abs(U*2-1)
    k = ss(W_, .30, .52); vein = np.exp(-(s/.16)**2)*(1-W_*.75); g = mix(col[1], col[2], ss(s*.7+W_*.35+.15*np.sin(W_*26+seed), .25, 1.05)); C = mix(np.tile(hexrgb(col[0]), (len(s), 1)), g, k*(1-vein*.85))
    def paint_(P_, n):
        q = (P_-np.array(c)) @ M; d = np.abs(q[:, None, 1]-0)  # tìm điểm lưới gần nhất
        G = f(U, W_); i = np.argmin(((P_[:, None, :]-G[None])**2).sum(2), 1); return C[i]
    return [grid('l', f, us, vs, paint_, wrap=False, flip=True, jitter=0), grid('l', f, us, vs, paint_, wrap=False, flip=False, jitter=0)]
def vi_(r, y, soi=3, n=7, name='vi', c=(0, 0), vox=.0055, tm=1100, s=1.):   # vỉ tre tròn, trên có đá cuội
    pr = []
    for k in range(n):
        x = -r+2*r*(k+.5)/n; h = math.sqrt(max(r*r-x*x, 0))*.97; pr.append(box((c[0]+x, y, c[1]), r/n*.74, .006*s, h, .004*s))
    pr += [box((c[0], y+.011*s, c[1]+q*r*.5), r*.83, .005*s, r*.08, .003*s) for q in (-1, 1)]
    out = [(pr, TRE)]; r_ = random.Random(3)
    for k in range(soi): a = k*2.1+.4; q = r*.34 if soi > 1 else 0; out.append((ell((c[0]+q*math.cos(a), y+.03*s, c[1]+q*math.sin(a)), r*.27, .024*s, r*.22, (0, k*50, 0)), ('#dfe8ee', '#a8bcd0', '#f4eee2')[k % 3]))
    return sculpt(name, out, vox, tris_max=tm, pivot=(c[0], y, c[1]))
# ══ a · vại sành da lươn của bà Tư
SANH = lambda P_, n: mix(mix('#a85c30', '#d88c4c', ss(nz3(P_*np.array([1, .35, 1]), 11)*.6+n[:, 0]*-.25+n[:, 2]*.35, -.5, .7)), '#ffd48c', ss(n[:, 1]*.55+n[:, 2]*.4-n[:, 0]*.45, .62, .95)*.8)
GL = lambda P_, n: mix('#f0b45c', '#ffe0a0', ss(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*9)*.5+n[:, 1], -.2, 1.))
H, RM = .50, .215
@P('vai', elev=24)
def f():
    than = lat('than', [(curve([(.17, 0), (.205, .012), (.262, .16), (.278, .27), (.262, .36)], 3), SANH), ([(.263, .36), (.258, .378)], '#7a4030'), (curve([(.258, .378), (.238, .43), (.222, .455)], 3), GL), (curve([(.222, .455), (.244, .472), (.246, .496), (.232, H), (RM, .492)], 2), SANH), ([(RM, .492), (.212, .44), (.225, .36)], '#f0c088'), ([(.225, .36), (0, .355)], '#c8945c')], 34)
    r = random.Random(2)
    def la(col, name):
        o = []
        for k in range(6): a = k*60+10; q = .075; o += cai(.17, .12, (q*math.cos(math.radians(a))*.3, .405+.006*(k % 3), q*math.sin(math.radians(a))*.3), yaw=-a+90, lean=80, bend=12, col=col, seed=k, nu=6, nv=8)
        return fuse(name, o, pivot=(0, .40, 0))
    bot = fuse('bot', [bi((q*math.cos(a), .442, q*math.sin(a)), s, lambda P_, n: mix('#a8dcec', '#ffffff', ss(n[:, 1], -.2, .8)), 9, 6) for q, a, s in ((.17, .3, .020), (.15, 1.2, .015), (.18, 2.0, .022), (.16, 2.9, .017), (.175, 3.9, .021), (.15, 4.8, .015), (.18, 5.5, .019), (.04, 1.4, .02), (.07, 4.2, .016))], pivot=(0, .43, 0))
    nap = sculpt('nap', [(cyl((0, .502, 0), (0, .524, 0), .255), W1), (box((0, .534, 0), .20, .010, .024, .006), W2), (ball((0, .562, 0), .032), '#c8604c')], .0085, tris_max=900, pivot=(0, .502, 0))
    return [than, fuse('nuoc', [dia('n', .218, .428, lambda P_, n: mix('#a8d8c4', '#d8f0dc', ss(nz3(P_, 14), -.4, .6)))]), fuse('nuocv', [dia('n', .218, .428, lambda P_, n: mix('#f0d060', '#fff0a8', ss(nz3(P_, 14), -.4, .6)))]), la(XANH, 'non'), la(VANG, 'chin'), bot, nap]
@P('vitre', elev=40)
def f(): return vi_(.19, .008, 3)
@P('dia', elev=30)
def f(): return lat('dia', [([(.10, 0), (.112, .002), (.115, .012)], '#3c80a6'), ([(.115, .012), (.185, .030), (.215, .044)], '#fffdf6'), ([(.216, .044), (.226, .050)], '#3c80a6'), ([(.226, .050), (.222, .056), (.19, .042), (.12, .022), (0, .020)], '#fffdf6')], 34)
for k_ in range(3):
    @P(f'dua{k_+1}', elev=40)
    def f(k_=k_):   # miếng dưa chua: cuống dày cong cong, lá mềm nhăn, vàng đều
        CU = lambda P_, n: mix('#e8b83c', '#fff4b0', ss(n[:, 1]*.7+n[:, 2]*.3+nz3(P_*np.array([4, 1, 1]), 14)*.3, -.3, .9)); LA_ = lambda P_, n: mix('#a88c1c', '#f0cc48', ss(n[:, 1]*.6+nz3(P_, 34, k_)*.7, -.5, .9)); r = random.Random(k_+3)
        cu = [ell((q*.028, .020+.012*math.sin(t*3), .11-.16*t), .026-.006*t, .015, .030) for q in (-1, 1) for t in np.linspace(0, 1, 6)]+[tube([(q*.05, .030, .10-.15*t) for t in (0, .5, 1)], .008) for q in (-1, 1)]
        la = [ell((r.uniform(-.055, .055), .020+.012*r.random(), -.075-r.uniform(-.02, .06)), .036, .012, .030, (r.uniform(-22, 22), r.uniform(0, 180), r.uniform(-22, 22))) for _ in range(11)]
        return sculpt('dua', [(cu, CU), (la, LA_)], .0048, tris_max=1200)
@P('duadua', elev=30)
def f(): return sculpt('dua', [([cap((-.17, .008, z*.5), (.17, .010, z), .008, .0055) for z in (-.022, .022)], '#c8604c'), ([cap((.13, .010, z*.9), (.172, .010, z), .0072, .0062) for z in (-.022, .022)], '#ffe0a0')], .0042, tris_max=600)
@P('khoai', elev=30)
def f():   # khoai lang luộc của Cún Bơ
    k = lambda P_, n: mix('#b04a78', '#e080a0', ss(n[:, 1]*.6+n[:, 2]*.4+nz3(P_, 20)*.3, -.3, .9))
    return [lat('bat', [([(.115, 0), (.12, .004), (.108, .05)], '#3c80a6'), ([(.1075, .05), (.100, .066), (.092, .066), (.088, .045), (0, .044)], '#fffaf0')], 24), sculpt('khoai', [(ell((-.03, .078, -.01), .06, .034, .034, (0, 25, 8)), k), ([ell((.045, .076, .02), .036, .030, .032, (0, -20, 0))], k), (cyl((.030, .082, .035), (.016, .086, .048), .027, .025), '#ffc850')], .0045, tris_max=900)]
@P('mamcom', elev=30)
def f():   # mâm cơm: hai bát cơm, bát canh, đĩa dưa nhỏ
    out = [lat('mam', [([(.30, 0), (.33, .004), (.35, .03)], '#c8604c'), ([(.35, .03), (.356, .038), (.335, .036), (.325, .016), (0, .016)], '#e8886c')], 36)]
    for x, z, c in ((-.18, .10, '#4a9cc0'), (.18, .10, '#5fb08c')): out += [lat('b', [([(.035, .016), (.045, .02), (.082, .070)], c), ([(.0825, .070), (.090, .084), (.082, .084)], '#fffaf0')], 22, (x, 0, z)), lat('c', [([(.082, .080), (.066, .105), (.03, .124), (0, .127)], '#fffef6')], 20, (x, 0, z))]
    out += [lat('t', [([(.05, .016), (.06, .02), (.112, .078)], '#fffaf0'), ([(.1125, .078), (.118, .086), (.108, .084)], '#3c80a6')], 24, (-.10, 0, -.14)), dia('c', .108, .078, '#f2b45c', 24, (-.10, -.14)), lat('d', [([(.06, .016), (.11, .03), (.118, .036), (.07, .026), (0, .024)], '#d4ecf4')], 24, (.13, 0, -.14))]
    for k in range(3): out += cai(.10, .075, (.13+.03*math.cos(k*2.1), .034, -.14+.03*math.sin(k*2.1)), yaw=k*120, lean=70, bend=20, col=VANG, seed=k, nu=6, nv=7)
    rau = sculpt('rau', [([ell((-.10+.06*math.cos(k*1.9), .082, -.14+.06*math.sin(k*1.9)), .024, .008, .013, (0, k*50, 0)) for k in range(6)], '#5cb050'), ([ell((-.10+.03*math.cos(k*2.4+1), .084, -.14+.03*math.sin(k*2.4+1)), .02, .008, .016) for k in range(3)], '#ee5038')], .0044, tris_max=600)
    return [fuse('mam', out), rau]
# ══ b · nong tre phơi cải, hũ thử, thìa muối, lịch ngày
NR = .60
@P('nong', elev=40)
def f():
    def wv(P_, n): a = np.floor(P_[:, 0]*22)+np.floor(P_[:, 2]*22); return mix(mix('#e4bc6c', '#f8dea0', (a % 2 == 0)*1.), '#c8944c', ss(np.hypot(P_[:, 0], P_[:, 2]), NR*.93, NR*.97))
    n = [fuse('nong', [dia('m', NR, .012, wv, 48, vs=14), tru('r', NR, NR+.02, 0, .07, '#d09c50', 48), tru('r', NR-.012, NR+.004, .012, .07, '#e8c078', 48, flip=False), sculpt('v', [(ring((0, .07, 0), NR+.006, .018, n=44), '#b87c3c')], .012, tris_max=1100)])]
    for k in range(7):   # bảy tàu lá, mỗi lá một nút riêng, gốc hướng vào giữa
        a = k*360/7+12; b = .016+.004*(k % 3); n.append(fuse(f'l{k}', cai(.40, .28, (0, b, 0), yaw=90-a, lean=78, bend=10, col=XANH, seed=k*1.7, nu=9, nv=12, ruff=.09), pivot=(0, b, 0)))
    return n
HR, HH, NW = .128, .34, .25
@P('hu', elev=12)
def f():   # hũ thủy tinh thử: ba màu lá, vỉ nén, bọt, mốc, nước đục
    mi = fuse('mieng', [sculpt('x', [(ring((0, HH, 0), HR, .0085, n=28), '#8fd0e4')], .0046, tris_max=700), lat('y', [([(HR*.90, .001), (HR*.97, .004), (HR*.97, .016), (HR*.92, .018)], '#8fd0e4'), ([(HR*.92, .016), (0, .016)], '#e4f6fc')], 28)])
    def bo(col, name, dy=0., droop=0, L=.245, q=.040): 
        o = []
        for k in range(6): a = k*60+(15 if k % 2 else 0); ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); o += cai(L-.02*(k % 2), .115, (q*ca, .060+dy, q*sa), yaw=90-a, lean=2+droop*.2, bend=14+droop, col=col, seed=k, nu=7, nv=10, ruff=.08)
        return fuse(name, o, pivot=(0, .06, 0))
    sau = lambda c0, c1: (lambda P_, n: mix(c0, c1, ss(P_[:, 1], .02, NW)))
    nuoc = lambda nm, c0, c1: fuse(nm, [tru('s', HR*.90, HR*.945, .018, NW, sau(c0, c1), 18, 4, 180, 360, flip=False), dia('m', HR*.94, .0185, c0, 24)])
    vm = lambda nm, c: fuse(nm, [dia('m', HR*.95, NW, c, 26)])
    moc = sculpt('moc', [([ell((.066*math.cos(a), .312+.010*(k % 2), .066*math.sin(a)+.010), .034, .020, .030) for k, a in enumerate((.5, 1.57, 2.6, 3.7, 4.7, 5.7))]+[ell((0, .322, .01), .034, .018, .03)], lambda P_, n: mix('#b8ccd4', '#ffffff', ss(nz3(P_, 160), -.3, .4))), ([ell((.060*math.cos(a), .328, .060*math.sin(a)+.022), .019, .013, .016) for a in (1.0, 2.1, 3.3, 5.6)], '#6f9c80')], .0046, tris_max=1100)
    bot = fuse('bot', [bi((HR*.80*math.cos(a), y, HR*.80*math.sin(a)), s, '#ffffff', 7, 5) for y, a, s in ((.06, 1.2, .007), (.10, 2.0, .009), (.14, 1.5, .008), (.17, .7, .010), (.20, 2.3, .008), (.225, 1.1, .010), (.08, .5, .007), (.215, 1.9, .007), (.12, 2.6, .008))])
    return [mi, tru('vo', HR*.97, HR, .01, HH, '#d8f4fc', 28), nuoc('nuoc', '#7cc8e4', '#c0ecf8'), nuoc('nuocv', '#f0c23c', '#ffeC94'), nuoc('nuocd', '#a8a488', '#d4ccb0'), vm('mat', '#b4e4f4'), vm('matv', '#ffeC94'), vm('matd', '#d8d4bc'), bo(XANH, 'la'), bo(OLIU, 'lao'), bo(VANG, 'lav'), bo(NHOT, 'lan', droop=34, L=.165, q=.022), vi_(HR*.80, .262, 1, 5, vox=.004, tm=600, s=.8), bot, moc]
SALT = lambda P_, n: mix('#a4c0de', '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.35-n[:, 0]*.25+nz3(P_, 60)*.22, -.35, .5))
def pile(name, r, h, c=(0, 0, 0), us=16): return grid(name, lambda u, v: np.stack([c[0]+r*(1-v)**.85*np.cos(u*2*math.pi)*(1+.05*np.sin(u*25)), c[1]+h*np.sin(v*math.pi/2), c[2]+r*(1-v)**.85*np.sin(u*2*math.pi)], 1), us, 6, SALT, flip=True)
def thia(q):   # đĩa muối cân sẵn: gốc ở đáy bát thìa
    return [sculpt('thia', [(lathe([(0, 0), (.030, .003), (.056, .026), (.048, .028), (0, .012)]), W1), (cap((.05, .024, 0), (.20, .060, 0), .010, .012), W1)], .0046, tris_max=760), pile('hat', .046*q, .040*q, (0, .020, 0))]
@P('thiadu', elev=30)
def f(): return thia(1.0)
@P('thianhat', elev=30)
def f(): return thia(.45)
@P('lich', elev=5, azim=0)
def f():   # bảng ngày: mặt trời chạy vòng quanh tám chấm, tám ngày
    b = sculpt('khung', [(cyl((0, .20, -.02), (0, .20, .0), .165), '#4a94b0'), (cyl((0, .20, -.01), (0, .20, .008), .145), '#fff8e4'), ([box((s*.07, .02, -.01), .012, .025, .05, .005) for s in (-1, 1)], '#c8925c')], .008, tris_max=1100, clay_amp=0)
    d = fuse('cham', [bi((.112*math.sin(k*math.pi/4), .20+.112*math.cos(k*math.pi/4), .008), .011, '#e87a64' if k else '#3c80a6', 8, 5) for k in range(8)])
    kim = sculpt('kim', [(extr([(-.010, 0), (.010, 0), (0, .075)], .010, (0, .20, .016)), '#5c6d86'), (cyl((0, .20, .008), (0, .20, .026), .016), '#5c6d86'), (cyl((0, .288, .010), (0, .288, .024), .021), '#ffc23c')]+[(ell((.030*math.cos(a), .288+.030*math.sin(a), .017), .008, .008, .005), '#ff9c3c') for a in np.linspace(0, 2*math.pi, 8, endpoint=False)], .0042, tris_max=800, pivot=(0, .20, .016), clay_amp=0)
    return [b, d, kim]
# ══ c · vại khổng lồ mở mặt trước
A0, A1 = -17., 197.     # phần bị mở quay về máy quay; góc 270 là phía sau (z âm) => vẽ từ 180-… vòng ra sau
RO = curve([(.80, 0), (.86, .05), (.98, .45), (1.03, .85), (.97, 1.18), (.88, 1.36)], 3); LIP = curve([(.88, 1.36), (.97, 1.41), (.98, 1.48), (.92, 1.52), (.80, 1.51)], 3); RI = [(.80, 1.51), (.775, 1.40), (.79, 1.20), (.80, .10)]
def cung(name, pts, col, us=40, a=(163., 377.), fl=False):   # mặt tròn xoay chỉ một cung ở phía sau
    q = np.array(pts, float); n = len(q); a0, a1 = map(math.radians, a)
    def f(u, v): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); b = a0+(a1-a0)*u; return np.stack([r*np.cos(b), y, r*np.sin(b)], 1)
    return grid(name, f, us, n, col, flip=not fl, jitter=0, wrap=False)
def mep(deg, fl):   # mặt cắt của thành vại
    ys = np.linspace(.0, 1.515, 26); o = np.array(RO+LIP[1:9]); i = np.array(RI[::-1]); b = math.radians(deg)
    def f(u, v): y = v*1.515; ro = np.interp(y, o[:, 1], o[:, 0]); ri = np.interp(y, i[:, 1], i[:, 0]); r = ri+(ro-ri)*u; return np.stack([r*np.cos(b), y, r*np.sin(b)], 1)
    return grid('mep', f, 4, 26, lambda P_, n: mix('#f4bc84', '#ffe0b4', ss(nz3(P_, 12), -.4, .5)), flip=fl, jitter=0, wrap=False)
MN = 1.16; RN = .745
@P('vaito', elev=8, azim=0)
def f():
    vo = fuse('vo', [cung('n', RO, SANH), cung('m', LIP, SANH), cung('t', RI, '#f8d8a8'), mep(163, False), mep(17, True), lat('de', [([(.80, 0), (.87, .06), (.90, .15), (.86, .165)], SANH), ([(.86, .165), (.80, .155), (.79, .10)], '#ffe0b4'), ([(.79, .10), (0, .10)], '#f0c890')], 48)])
    nen = fuse('nen', [cung('n', [(RN+.02, .105), (RN+.02, MN)], lambda P_, n: mix('#4cb0d0', '#a8e4f0', ss(P_[:, 1], .1, MN)), 28, (168, 372))])
    nen.data.polygons.foreach_set('use_smooth', np.ones(len(nen.data.polygons), bool)); set_pivot(nen, (0, .105, 0))
    q = np.array([(RN+.008, .105), (RN+.008, MN-.004)]); nenv = fuse('nenv', [cung('n', [(RN+.008, .105+(MN-.109)*k/4) for k in range(5)], lambda P_, n: mix('#e8b428', '#fff0a0', ss(P_[:, 1], .1, MN)), 28, (168, 372)), dia('d', RN, .112, '#f0c040', 36)], pivot=(0, .105, 0))
    def bo(col, name): return fuse(name, [m for x, z, L, w, yw, sd in ((-.40, -.32, .98, .54, -10, 0), (.40, -.30, .94, .52, 10, 2), (.0, -.42, 1.04, .58, 0, 4)) for m in cai(L, w, (x, .42, z), yaw=yw, lean=-2, bend=6, col=col, seed=sd, nu=11, nv=16, ruff=.07)], pivot=(0, .42, 0))
    vi = vi_(.655, 1.47, 3, 9, vox=.016, tm=1500, s=2.2)
    kh = fuse('khi', [bi((x, y, z), s, '#ffffff', 9, 6) for x, y, z, s in ((-.52, .75, .02, .035), (-.12, .62, -.05, .03), (.18, .85, -.02, .04), (.52, .66, .02, .032), (-.30, .98, .05, .03), (.35, 1.02, .05, .03), (.02, 1.05, .0, .036))])
    return [vo, nen, nenv, fuse('mat', [dia('m', RN, MN, '#9cdcf0', 40)]), fuse('matv', [dia('m', RN, MN, '#ffe884', 40)]), tru('kinhn', RN+.01, RN+.01, .16, MN, '#8cd4f0', 26, 2, 20, 160), tru('kinhv', RN+.01, RN+.01, .16, MN, '#ffe884', 26, 2, 20, 160), bo(XANH, 'la'), bo(OLIU, 'lao'), bo(VANG, 'lav'), vi, kh]
def mat_(c, s, ngu=False):   # mắt, má và miệng: lưới riêng nên nét rõ, nhìn về máy quay
    x, y, z0 = c; E = '#3c2844'; o = []
    def el(c, rx, ry, rz, col, us=9, vs=6):
        def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+rx*np.sin(t)*np.cos(a), c[1]+ry*np.sin(t)*np.sin(a), c[2]+rz*np.cos(t)], 1)
        return grid('e', f, us, vs, col, flip=True, jitter=0)
    A = np.linspace(math.pi, 2*math.pi, 7) if not ngu else np.linspace(0, math.pi, 7); mx, my, cy = (.24, .20, y-s*.08) if not ngu else (.18, .12, y-s*.42)
    def mo(u, v): t = v*math.pi+(math.pi if not ngu else 0); q = u*2*math.pi; k = s*.05; return np.stack([x+(s*mx+k*np.cos(q))*np.cos(t), cy+(s*my+k*np.cos(q))*np.sin(t), z0+s*.02+k*np.sin(q)], 1)
    o.append(grid('m', mo, 4, 8, E, jitter=0)); o.append(grid('m', mo, 4, 8, E, flip=True, jitter=0))
    for q in (-1, 1):
        o.append(el((x+q*s*.44, y+s*.20, z0), s*.15, s*.20 if not ngu else s*.09, s*.08, E)); o.append(el((x+q*s*.44+s*.05, y+s*(.28 if not ngu else .23), z0+s*.07), s*.05, s*.055, s*.03, '#ffffff', 6, 4))
        if not ngu: o.append(el((x+q*s*.78, y-s*.10, z0-s*.05), s*.15, s*.09, s*.06, '#ff8c94', 8, 5))
    return o
LANH = ((-.42, .42, .32, 14), (.04, .40, .52, -8), (.46, .44, .30, 10), (-.20, .62, .44, -16), (.24, .64, .42, 12), (.02, .86, .44, 4))
@P('lanh', elev=6, azim=0)
def f():   # vi khuẩn lành: que xanh ngọc, mặt cười
    out = []; T = lambda P_, n: mix('#1f9c94', '#8cf0d4', ss(n[:, 1]*.6+n[:, 2]*.35-n[:, 0]*.2, -.4, .95))
    for k, (x, y, z, a) in enumerate(LANH):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); out.append(fuse(f'q{k}', [sculpt('q', [(cap((x-.095*c, y-.095*s, z), (x+.095*c, y+.095*s, z), .070), T)], .0098, tris_max=460)]+mat_((x, y, z+.068), .074), pivot=(x, y, z)))
    return out
XAU = ((-.47, .84, .26), (-.17, .98, .40), (.24, .98, .38), (.50, .82, .24))
@P('xau', elev=6, azim=0)
def f():   # vi khuẩn làm hỏng: cục tím gai mềm, mặt ngái ngủ
    out = []; T = lambda P_, n: mix('#6c4890', '#c49ce0', ss(n[:, 1]*.6+n[:, 2]*.35-n[:, 0]*.2, -.4, .95))
    for k, (x, y, z) in enumerate(XAU):
        g = [cap((x+.07*math.cos(a), y+.07*math.sin(a), z), (x+.125*math.cos(a), y+.125*math.sin(a), z), .034, .018) for a in np.linspace(.3, .3+2*math.pi, 7, endpoint=False)]+[cap((x+.05*math.cos(a), y+.05*math.sin(a), z-.03), (x+.08*math.cos(a), y+.08*math.sin(a), z-.09), .024, .012) for a in (.4, 2., 3.6, 5.2)]
        out.append(fuse(f'x{k}', [sculpt('x', [([ball((x, y, z), .092)]+g, T)], .0098, tris_max=640)]+mat_((x, y+.012, z+.086), .076, True), pivot=(x, y, z)))
    return out
for k_ in range(3):
    @P(f'muoi{k_+1}', elev=10, azim=0)
    def f(k_=k_): return fuse('muoi', [sculpt('m', [(box((0, .088, 0), .085, .085, .085, .016), lambda P_, n: mix('#9cbcdc', '#ffffff', ss(n[:, 1]*.7+n[:, 2]*.35-n[:, 0]*.35, -.3, .9)))], .0098, tris_max=420, clay_amp=0)]+mat_((0, .088, .086), .072))
DUONG = ((-.42, .66, .16), (.04, .66, .20), (.46, .68, .14))
@P('duong', elev=6, azim=0)
def f():   # chút đường từ lá cải chảy ra: viên hồng có ánh sáng; d_k: giọt nước
    out = []
    for k, (x, y, z) in enumerate(DUONG): out.append(sculpt(f'd{k}', [([box((x, y, z), .040, .040, .040, .010, (20, 30, 45)), box((x+.075, y-.045, z), .020, .020, .020, .006, (30, 20, 20))], lambda P_, n: mix('#f0609c', '#ffd4e4', ss(n[:, 1]*.6+n[:, 2]*.4-n[:, 0]*.3, -.2, 1.)))], .0085, tris_max=420, pivot=(x, y, z)))
    return out
@P('chua', elev=6, azim=0)
def f():   # giọt chua vàng chanh do vi khuẩn lành nhả ra
    out = []; Y = lambda P_, n: mix('#e8a800', '#fff49c', ss(n[:, 1]*.6+n[:, 2]*.4-n[:, 0]*.4, -.2, .95))
    for k, (x, y, z, a) in enumerate(LANH[:3]): x, y, z = x+(.0), y-.17, z+.02; out.append(sculpt(f'g{k}', [([ball((x, y, z), .052), cap((x, y+.02, z), (x, y+.105, z), .040, .006)], Y)], .0080, tris_max=420, pivot=(x, y, z)))
    return out
# ── hình cho trang kính: GLASS=1 bpy311 props.py (không dùng trong cảnh)
if os.environ.get('GLASS'):
    J = {n: f for n, f, k in P.jobs}; P.jobs = []; P.out = '/tmp/24_glass'; os.makedirs(P.out+'/_shots', exist_ok=True); nm = lambda o: o.name.split('.')[0]
    def giu(ten, goc, nut, **kw):
        def f():
            ob = J[goc](); ob = ob if isinstance(ob, list) else [ob]; [bpy.data.objects.remove(o) for o in ob if nm(o) not in nut]; bpy.context.view_layer.update(); ob = [o for o in list(bpy.context.scene.objects) if nm(o) in nut]
            for o in ob:
                if nm(o) in ('lav', 'vi'): V_ = K(V(o)); V_[:, 1] -= .33; setV(o, KB(V_))
            return ob
        P.jobs.append((ten, f, dict(elev=8, azim=0)))
    giu('g_vaito', 'vaito', ('vo', 'nenv', 'lav', 'vi')); giu('g_lanh', 'lanh', ('q0', 'q1', 'q2')); giu('g_xau', 'xau', ('x1',)); giu('g_chua', 'chua', ('g0',)); giu('g_muoi', 'muoi2', ('muoi',))
P.run()
