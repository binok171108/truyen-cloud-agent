import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch13/src/_raw/props')
W1, W2, CR = wood('#e2b07a', '#b07c50'), wood('#c8925c', '#94643f', axis=1), '#fffaf0'
def bi(c, r, col, us=12, vs=8, sy=1.0):
    def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+r*np.sin(t)*np.cos(a), c[1]-r*sy*np.cos(t), c[2]+r*np.sin(t)*np.sin(a)], 1)
    return grid('b', f, us, vs, col, flip=True, jitter=0)
def dia(name, r, y, col, us=30, c=(0, 0)):
    def f(u, v): a = u*2*math.pi; return np.stack([c[0]+v*r*np.cos(a), y+0*v, c[1]+v*r*np.sin(a)], 1)
    return grid(name, f, us, 3, col, flip=True, jitter=0)
def lat(name, segs, us=26, c=(0, 0, 0), pivot=None):   # mặt tròn xoay sơn nét
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*2*math.pi; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=True, jitter=0))
    return fuse(name, out, pivot)
FT = '/home/user/book/tools/blender/fonts/Baloo2-Bold.ttf'
def chu(t, w, h, c=(0, 0, 0), col='#5a3a2c'):   # chữ thật, mặt quay về phía trước (+z), vừa khung w x h, tâm tại c
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = t; cu.font = bpy.data.fonts.load(FT, check_existing=True); cu.size = 1; cu.resolution_u = 1; o = bpy.data.objects.new('t', cu); link(o); bpy.context.view_layer.update()
    m0 = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v = np.array([x.co[:2] for x in m0.vertices]); F = [tuple(p.vertices) for p in m0.polygons]; bpy.data.objects.remove(o)
    lo, hi = v.min(0), v.max(0); k = min(w/(hi[0]-lo[0]), h/(hi[1]-lo[1])); v = (v-(lo+hi)/2)*k; me = bpy.data.meshes.new('chu'); me.from_pydata([B((c[0]+x, c[1]+y, c[2])) for x, y in v], [], F); me.update(); ob = link(bpy.data.objects.new('chu', me))
    bm = bmesh.new(); bm.from_mesh(me); [f.normal_flip() for f in bm.faces if f.normal.y > 0]; bm.to_mesh(me); bm.free(); paint(ob, col, ao=0, jitter=0); shade_smooth(ob); vmat(ob, 'chu'); return ob
def the(t, w, h, col, c=(0, 0, 0), kh=.78):   # tấm nhãn: viền màu, nền kem, chữ
    return [sculpt('n', [(box(c, w/2, h/2, .005, .012), col)], .006, tris_max=120, clay_amp=0, ao=0, jitter=0), grid('m', lambda u, v: np.stack([c[0]+(u-.5)*(w-.026), c[1]+(v-.5)*(h-.026), 0*u+c[2]+.0072], 1), 2, 2, CR, wrap=False, jitter=0), chu(t, w-.044, (h-.03)*kh, (c[0], c[1], c[2]+.0095))]
def vong(name, pts, col, us=44, a0=0, a1=360, flip=True):
    q = np.array(pts, float); n = len(q)
    def f(u, v): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = math.radians(a0)+u*math.radians(a1-a0); return np.stack([r*np.cos(a), y, r*np.sin(a)], 1)
    return grid(name, f, us, n, col, flip=flip, wrap=a1-a0 >= 360, jitter=0)
def el(c, a, b_, d, col, us=12, vs=8):
    def f(u, v): t = v*math.pi; q = u*2*math.pi; return np.stack([c[0]+a*np.sin(t)*np.cos(q), c[1]-b_*np.cos(t), c[2]+d*np.sin(t)*np.sin(q)], 1)
    return grid('e', f, us, vs, col, flip=True, jitter=0)
def grd(c0, c1, y0, y1): return lambda P_, n: mix(c0, c1, ss(P_[:, 1], y0, y1))
def hatsang(c0, c1, k=.0): return lambda P_, n: mix(c0, c1, ss(n[:, 1]*.55+n[:, 2]*.5-n[:, 0]*.25+k, -.4, .95))
MAT = hatsang('#e08a18', '#ffd45c')
# ── cảnh 1: ổ bánh mọc râu mốc, hũ mật năm ngoái
@P('banhmoc', elev=14, azim=-8)
def f():
    r = random.Random(4); crust = lambda P_, n: mix(mix('#c87c3c', '#f4c888', ss(n[:, 1]*.6+n[:, 2]*.4+nz3(P_, 14)*.2, -.3, .9)), '#ffe8bc', ss(np.sin(P_[:, 0]*46)+n[:, 1]*.8, 1.25, 1.6)*.8)
    ra = []
    for i in range(46):
        x = -.135+.27*((i*.618) % 1); t = 1-abs(x)/.15; y = .084-r.uniform(0, .075)*t+.006; ra.append((ell((x, y+.012, .118+.026*t+r.uniform(-.004, .006)), .017, r.uniform(.020, .034), .015), ('#5f9c84', '#8cc4a4', '#c4e4d0', '#74b094')[i % 4]))
    for i in range(12): a = r.uniform(0, 6.3); ra.append((ell((-.13+.045*math.cos(a), .165+.022*math.sin(a), .045+.02*math.sin(a)), .020, .016, .020), ('#74b094', '#c4e4d0')[i % 2]))
    return fuse('banh', [lat('dia', [([(0, 0), (.13, 0), (.235, .022), (.24, .032), (.14, .016), (0, .014)], lambda P_, n: mix(CR, '#5fa8c4', ss(np.hypot(P_[:, 0], P_[:, 2]), .20, .212)))], 34),
        sculpt('b', [([ell((0, .110, 0), .215, .098, .125), ell((0, .072, 0), .200, .058, .118)], crust)]+ra, .0062, tris_max=1900, ao=.25)]+[el((s*.052, .130, .117), .015, .020, .010, '#3c2c3c', 8, 6) for s in (-1, 1)]+[el((s*.052-.005, .137, .1255), .005, .006, .003, '#ffffff', 6, 5) for s in (-1, 1)])
def humat(nhan=True):   # hũ mật có nắp gỗ (nút 'nap'), nhìn xuống thấy mặt mật vàng
    B_ = lat('hu', [([(0, 0), (.115, .001), (.130, .015)], '#ffe2a0'), ([(.130, .015), (.140, .05), (.140, .19), (.122, .225)], MAT), ([(.122, .225), (.108, .243), (.106, .265)], '#dff2f8'), ([(.106, .265), (.114, .268), (.114, .282), (.102, .284), (.098, .245), (0, .245)], lambda P_, n: np.where((P_[:, 1] < .249)[:, None], hexrgb('#ffc43c'), hexrgb('#eefaff')))], 28)
    sg = grid('sg', lambda u, v: np.stack([.1415*np.cos(np.radians(132+(u-.5)*13*np.sin(np.pi*(.1+.8*v)))), .06+.12*v, .1415*np.sin(np.radians(132+(u-.5)*13*np.sin(np.pi*(.1+.8*v))))], 1), 3, 7, '#fff8e0', wrap=False, flip=True, jitter=0)
    N_ = the('Hè năm ngoái', .175, .070, '#4a94b0', (0, .118, .140)) if nhan else []
    nap = sculpt('nap', [(cyl((0, .272, 0), (0, .315, 0), .118, .114), W1), (ring((0, .284, 0), .118, .010), '#4a94b0'), (ell((0, .326, 0), .034, .020, .034), '#e87a64')], .0056, tris_max=700, pivot=(0, .272, 0), ao=.1)
    return [fuse('hu', [B_, sg]+N_), nap]
@P('humat', elev=20)
def f(): return humat()
@P('banhcun', elev=36)
def f(): return sculpt('dia', [(lathe([(0, 0), (.07, 0), (.105, .035), (.095, .038), (.06, .012), (0, .012)]), '#5aa8c8'), ([cap((-.045, .034, .01), (.045, .034, -.005), .014)]+[ball((s*.05, .034+.0*s, .01+q*.016), .017) for s in (-1, 1) for q in (-1, 1)], '#e8b46c')], .0042, tris_max=700)
# ── mô hình tổ ong bằng gỗ: bảy ô, mật hoa loãng nhạt màu nằm trên lớp mật vàng; nắp sáp đậy sau
RH = .166; HC = [(0, 0)]+[(RH*math.sqrt(3)*math.cos(math.radians(60*k)), RH*math.sqrt(3)*math.sin(math.radians(60*k))) for k in range(6)]; YT = .80
def hexd(name, r, z, col, cs, dome=0):   # đĩa lục giác, có thể hơi phồng
    out = []
    for cx, cy in cs:
        def f(u, v, cx=cx, cy=cy):
            a = u*2*math.pi+math.pi/6*0; k = np.cos(math.pi/6)/np.cos((a % (math.pi/3))-math.pi/6); return np.stack([cx+np.sin(a)*v*r*k, YT+cy+np.cos(a)*v*r*k, z+dome*(1-v**2)], 1)
        us = [i/18 for i in range(18)]; out.append(grid('h', f, us, 3 if not dome else 5, col, flip=False, jitter=0))
    return fuse(name, out, None)
@P('tamong', elev=6, azim=0)
def f():
    W3 = wood('#f0c078', '#c08a4c', axis=0); fr = [(box((0, YT, -.05), .60, .46, .022, .02), '#fff2cc'), ([box((0, YT+s*.455, 0), .63, .040, .060, .012) for s in (-1, 1)]+[box((s*.60, YT, 0), .040, .47, .060, .012) for s in (-1, 1)], W3), ([box((s*.44, .17, -.02), .035, .19, .05, .01) for s in (-1, 1)]+[box((s*.44, .025, 0), .06, .025, .17, .01) for s in (-1, 1)]+[box((0, .12, -.02), .44, .025, .025, .008)], '#4a94b0')]
    cells = []
    for cx, cy in HC:
        for k in range(6): a = math.radians(60*k); ap = RH*math.cos(math.pi/6); cells.append(box((cx+math.cos(a)*ap, YT+cy+math.sin(a)*ap, .012), .0095, RH*.54, .050, .004, (0, 0, 60*k)))
    kh = fuse('khung', [sculpt('k', fr, .0115, tris_max=1500, ao=.15), sculpt('c', [(cells, lambda P_, n: mix('#d8943c', '#ffd888', ss(n[:, 2]+P_[:, 2]*6, .2, 1.1)))], .0075, tris_max=2600, ao=0, clay_amp=0)])
    nh = lambda P_, n: mix('#a4dcea', '#e4f4e0', ss(nz3(P_, 9)+(P_[:, 1]-YT)*.6, -.5, .5)); r = random.Random(3); gn = [bi((cx+r.uniform(-.07, .07), YT+cy+r.uniform(-.07, .07), .056), .016, '#e8faff', 8, 6) for cx, cy in HC for _ in range(3)]
    return [kh, hexd('dam', RH*.98, .016, lambda P_, n: mix('#f0981c', '#ffc848', ss(nz3(P_, 7)+(P_[:, 1]-YT)*.8, -.5, .6)), HC), fuse('nhat', [hexd('nn', RH*.98, .046, nh, HC)]+gn)]+[hexd(f'sap{k+1}', RH*.93, .050, lambda P_, n: mix('#f6e0ac', '#fffdf0', ss(nz3(P_, 30)*.6+n[:, 1], -.4, .7)), [c], .018) for k, c in enumerate(HC)]
def conong(s=1.0):   # ong gỗ nhìn từ lưng, đầu hướng lên, bốn cánh
    st = lambda P_, n: np.where((np.sin(P_[:, 1]*92/s+1.0) > .05)[:, None], hexrgb('#ffcf44'), hexrgb('#5a4048'))
    return [fuse('than', [grid('t', lambda u, v: (lambda t, a: np.stack([.050*s*np.sin(t)*np.cos(a)*(1+.15*np.sin(t)), -.035*s-.085*s*np.cos(t), .045*s*np.sin(t)*np.sin(a)], 1))(v*math.pi, u*2*math.pi), 16, 26, st, flip=True, jitter=0), sculpt('d', [(ball((0, .070*s, .010*s), .044*s), '#5a4048'), ([cap((q*.016*s, .10*s, .02*s), (q*.040*s, .145*s, .03*s), .006*s, .005*s) for q in (-1, 1)]+[ball((q*.042*s, .148*s, .03*s), .010*s) for q in (-1, 1)], '#5a4048')], .0055*s, tris_max=380, ao=0)]+[el((q*.020*s, .078*s, .050*s), .013*s, .016*s, .008*s, '#ffffff', 8, 6) for q in (-1, 1)]+[el((q*.020*s, .080*s, .057*s), .006*s, .008*s, .005*s, '#3c2c3c', 6, 5) for q in (-1, 1)])]+[
        fuse(nm, [el((q*.105*s, .055*s, .052*s), .080*s, .038*s, .006*s, hatsang('#a8dcf0', '#ffffff'), 12, 6), el((q*.085*s, -.005*s, .048*s), .058*s, .030*s, .006*s, hatsang('#a8dcf0', '#ffffff'), 12, 6)], pivot=(q*.030*s, .025*s, .05*s)) for nm, q in (('ca', -1), ('cb', 1))]
@P('ongmau', elev=6, azim=0)
def f(): return conong(1.12)
@P('dan', elev=20)
def f():   # đàn ong nhỏ bay vòng (nút 'vong')
    out = []
    for k in range(4):
        a = k*math.pi/2+.4; c = np.array((.42*math.cos(a), .10*math.sin(k*2.2), .30*math.sin(a))); d = np.array((-math.sin(a)*.8, 0, math.cos(a))); d = d/np.linalg.norm(d)
        out.append(sculpt('o', [([ell(tuple(c), .034, .026, .026, (0, -math.degrees(math.atan2(d[2], d[0])), 0))], '#ffcf44'), (ell(tuple(c-d*.018), .010, .028, .028, (0, -math.degrees(math.atan2(d[2], d[0])), 0)), '#5a4048'), (ball(tuple(c+d*.034), .018), '#5a4048'), ([ell((c[0]-d[2]*q*.018, c[1]+.034, c[2]+d[0]*q*.018), .020, .024, .006, (0, 0, q*14)) for q in (-1, 1)], '#e4f6ff')], .0048, tris_max=300, ao=0))
    return fuse('vong', out, pivot=(0, 0, 0))
# ── cảnh 2: hai hũ gốm miệng rộng, cùng hình con ong; một nắp, bình nước, vòng ngày đêm
def ongve(c, s=1.0, z=.0):   # hình con ong vẽ bằng mực trên hũ
    x, y, zf = c; return [el((x, y, zf), .046*s, .026*s, .010, stripes('#ffd048', '#5a4048', 130/s, 0), 16, 6), el((x+.048*s, y+.010*s, zf), .018*s, .018*s, .010, '#5a4048', 8, 6), el((x-.012*s, y+.040*s, zf), .016*s, .028*s, .007, '#ffffff', 8, 6), el((x+.016*s, y+.040*s, zf), .016*s, .028*s, .007, '#ffffff', 8, 6)]
def hugom(dai):
    G = lambda P_, n: mix('#cc7844', '#f4c090', ss(n[:, 2]*.45-n[:, 0]*.55+n[:, 1]*.3+nz3(P_, 12)*.15, -.4, .9))
    v = lat('hu', [([(0, 0), (.085, .001), (.100, .012)], G), ([(.100, .012), (.155, .07), (.178, .14), (.170, .195)], G), ([(.170, .195), (.160, .222)], dai), ([(.160, .222), (.143, .250), (.140, .268)], G), ([(.140, .268), (.152, .276), (.152, .292), (.138, .296), (.128, .285), (.126, .20), (0, .20)], '#b8683c')], 36)
    bt = lambda n, R, r0, r1, y0, y1, seed: [(ell((math.cos(i*2.4)*R*math.sqrt((i+.4)/n), y0+(y1-y0)*(1-(i+.4)/n), math.sin(i*2.4)*R*math.sqrt((i+.4)/n)), q, q*.85, q), hatsang('#f0cc84', '#fffbea')) for i in range(n) for q in [random.Random(seed*31+i).uniform(r0, r1)]]
    tran = []
    for a0, n in ((70, 6), (110, 8), (48, 4)):
        for i in range(n): y = .300-.030*i; R = float(np.interp(y, (0, .012, .07, .14, .195, .25, .292, .31), (.085, .10, .155, .178, .170, .143, .152, .140)))+.010; a = math.radians(a0+4*math.sin(i*2)); tran.append((ell((R*math.cos(a), y, R*math.sin(a)), .021+.004*(i == n-1), .020, .018), hatsang('#f0cc84', '#fffbea')))
    return [fuse('hu', [v]+ongve((0, .125, .176), 1.35)), dia('mat', .127, .255, lambda P_, n: mix('#f2a020', '#ffd04c', ss(nz3(P_, 12), -.4, .5)), 30), dia('loang', .129, .262, lambda P_, n: mix('#f2dc9c', '#fff6d4', ss(nz3(P_, 12), -.4, .5)), 30), sculpt('bot', bt(22, .112, .020, .036, .272, .315, 5), .0062, tris_max=900, pivot=(0, .262, 0), ao=.15), sculpt('tran', tran, .0058, tris_max=800, pivot=(0, .285, .08), ao=.1)]
@P('hua', elev=26)
def f(): return hugom('#3c80a6')
@P('hub', elev=26)
def f(): return hugom('#f08a3c')
@P('nap', elev=26)
def f(): return sculpt('nap', [(lathe([(0, 0), (.124, 0), (.124, .016), (.160, .016), (.160, .034), (.10, .058), (0, .064)]), lambda P_, n: mix('#c87444', '#f8c89c', ss(n[:, 1]*.6+n[:, 2]*.3, -.2, 1.0))), (ell((0, .076, 0), .036, .026, .036), '#3c80a6'), (ring((0, .036, 0), .148, .008), '#3c80a6')], .0060, tris_max=1100, ao=.1)
@P('binhnuoc')
def f(): return fuse('ca', [lat('c', [([(0, 0), (.062, .001), (.078, .014)], '#4a94b0'), ([(.078, .014), (.100, .08), (.092, .15), (.062, .215), (.056, .245)], hatsang('#3c80a6', '#a8d8ec')), ([(.056, .245), (.068, .270), (.062, .272), (.052, .245), (0, .240)], CR)], 24), sculpt('q', [(tube([(-.054, .245, 0), (-.115, .24, 0), (-.135, .18, 0), (-.118, .11, 0), (-.092, .09, 0)], .012), '#3c80a6'), (ell((.070, .264, 0), .024, .011, .022, (0, 0, 24)), CR)], .0055, tris_max=420, ao=0)]+[el((.0, .10, .099), .020, .028, .006, '#c8ecfa', 10, 6), el((0, .135, .094), .007, .018, .005, '#c8ecfa', 8, 5)])
@P('dongnuoc')
def f(): return grid('dong', lambda u, v: np.stack([(.013-.003*v)*np.cos(u*2*math.pi), -.20*(1-v), (.013-.003*v)*np.sin(u*2*math.pi)], 1), 10, 4, lambda P_, n: mix('#5ab0e0', '#d0f0fc', ss(n[:, 0]*-.6+n[:, 2]*.4, -.2, .6)), flip=True, jitter=0)
@P('vongngay', elev=4, azim=0)
def f():   # nửa ngày nửa đêm, quay quanh tâm
    R = .42
    def c(P_, n): return np.where((P_[:, 1] > 0)[:, None], mix('#8cd4f4', '#d4f0fc', ss(P_[:, 1], 0, R)), mix('#4a5ca4', '#6c84c8', ss(-P_[:, 1], 0, R)))
    def f_(u, v): a = u*2*math.pi; return np.stack([v*R*np.cos(a), v*R*np.sin(a), .012+0*v], 1)
    us = sorted(set(np.round(np.linspace(0, 1, 40, endpoint=False), 4)) | {.0015, .9985, .4985, .5015}-{0, .5})
    d = grid('d', f_, us, 3, c, jitter=0, flip=False)
    ic = sculpt('i', [([cyl((0, .22, .010), (0, .22, .034), .075)]+[cap((.10*math.cos(k*math.pi/4), .22+.10*math.sin(k*math.pi/4), .02), (.135*math.cos(k*math.pi/4), .22+.135*math.sin(k*math.pi/4), .02), .013, .007) for k in range(8)], '#ffc83c'), ([cyl((.02+.0, -.21, .010), (.02, -.21, .030), .085)], '#fff2c4'), ([cyl((.055, -.185, .012), (.055, -.185, .040), .072)], '#5a70b4'), ([extr(star(.030, .013), .018, (x, y, .022)) for x, y in ((-.16, -.12), (.20, -.14), (-.12, -.28), (.16, -.30))], '#ffe890'), ([ell((x, y, .018), a, b, .012) for x, y, a, b in ((-.22, .10, .07, .032), (-.26, .125, .035, .03), (.24, .12, .065, .03), (.21, .145, .035, .03))], '#ffffff')], .0068, tris_max=2300, ao=0, clay_amp=0)
    return [fuse('quay', [d, ic, sculpt('v', [(ring((0, 0, .008), R, .020, axis='z', n=44), '#f0b040'), (ball((0, 0, .02), .034), '#e87a64')], .009, tris_max=1000, ao=0)], pivot=(0, 0, 0))]
# ── cảnh 3: hũ mật khổng lồ, đường ôm nước, ba bạn vi khuẩn
HB = [(.0, .02), (.72, .02), (.86, .08), (.95, .22), (.99, .42), (.995, .60), (.965, .80), (.90, .96), (.79, 1.08), (.67, 1.16), (.65, 1.20), (.65, 1.26)]; LV = 1.09; RT = .765
CUM = [(-.53, .82), (0, .82), (.53, .82)]; ZC = .30
def vien(c, s=.050, face=True, rz=0):   # một hạt đường vuông
    x, y, z = c; S = lambda P_, n: mix('#f0a83c', '#fff2b4', ss(n[:, 1]*.6+n[:, 2]*.55-n[:, 0]*.2, -.3, .85)); o = [sculpt('v', [(box(c, s, s, s*.9, s*.32, (0, 0, rz)), S)], s*.20, tris_max=110, ao=0, clay_amp=0)]
    if face: o += [el((x+q*s*.36, y+s*.12, z+s*.90), s*.15, s*.20, s*.08, '#4a3038', 7, 5) for q in (-1, 1)]+[el((x, y-s*.32, z+s*.90), s*.17, s*.09, s*.07, '#e87a64', 7, 5)]
    return o
def giot(c, s=1.0): x, y, z = c; return [sculpt('g', [([ell((x, y-.012*s, z), .058*s, .054*s, .050*s), cap((x, y+.01*s, z), (x, y+.082*s, z), .042*s, .006*s)], hatsang('#2f8cd0', '#b8e8ff')), (ell((x-.022*s, y+.008*s, z+.047*s), .010*s, .016*s, .005*s, (0, 0, -18)), '#ffffff')], .0062*s, tris_max=260, ao=0, clay_amp=0)]
@P('hu', elev=6, azim=0)
def f():
    sau = vong('sau', [(r*.985, y) for r, y in HB[1:9]], grd('#f8b840', '#ffe28c', .05, 1.0), 26, 180, 360, flip=False); 
    mat = dia('mat', RT, LV, lambda P_, n: mix('#ffc038', '#ffe48c', ss(nz3(P_, 5), -.4, .6)), 40); day = dia('day', .82, .055, '#ffdc90', 40)
    r = random.Random(8); nen = []
    for i in range(20): a = i*2.4; nen += vien((.70*math.cos(a)*math.sqrt((i+1)/20), .16+.80*((i*7) % 20)/20, -.30-.18*((i*3) % 5)/5), .050, False, r.uniform(-30, 30))
    don = [w for q in (-1, 1) for w in vien((q*.268, .135, .40), .048)]
    out = [fuse('nen', [sau, mat, day]+nen), fuse('don', don)]
    for k, (cx, cy) in enumerate(CUM):
        p = giot((cx, cy-.006, ZC+.045), 1.12)
        for a in (45, 135, 225, 315): dx, dy = .148*math.cos(math.radians(a)), .130*math.sin(math.radians(a)); p += vien((cx+dx, cy+dy, ZC+.03), .053); 
        out.append(fuse(f'c{k+1}', p, pivot=(cx, cy, ZC)))
    vien_ = sculpt('v', [(ring((0, 1.25, 0), .655, .030, n=44), '#d4f0f8'), (ring((0, 1.165, 0), .675, .018, n=44), '#d4f0f8'), (ring((0, .045, 0), .80, .045, n=44), '#c8ecf6'), ([tube([(q*(r_+.004), y, .0) for r_, y in HB[2:10]], .014) for q in (-1, 1)], '#fff6dc')], .017, tris_max=1500, ao=0)
    rg = lambda y: 1.006*np.interp(y, [q[1] for q in HB[1:]], [q[0] for q in HB[1:]])
    sg = lambda a, y0, y1, w: grid('sg', lambda u, v: np.stack([rg(y0+(y1-y0)*v)*np.cos(np.radians(a+(u-.5)*w*np.sin(np.pi*(.1+.8*v)))), y0+(y1-y0)*v, rg(y0+(y1-y0)*v)*np.sin(np.radians(a+(u-.5)*w*np.sin(np.pi*(.1+.8*v))))], 1), 3, 8, '#fffdf0', wrap=False, flip=True, jitter=0)
    return out+[fuse('vien', [vien_, sg(143, .22, .90, 6), sg(135, .55, .88, 3)]), vong('glass_vo', HB[1:9], '#ffe9ae'), vong('glassy_co', HB[8:], '#dcf4fa')]
@P('naplon', elev=14)
def f(): return sculpt('nap', [(cyl((0, 0, 0), (0, .15, 0), .72, .70), lambda P_, n: mix(wood('#e2b07a', '#b07c50')(P_, n), '#fff0cc', ss(n[:, 1], .5, 1)*.35)), (ring((0, .045, 0), .72, .030, n=44), '#3c80a6'), (lathe([(0, .15), (.16, .15), (.13, .20), (.17, .26), (.10, .31), (0, .32)]), '#e87a64')], .020, tris_max=1300, ao=.1)
RV = .165
def vk(c0, c1):
    D = .066; zb = RV*.80; yb = -.058
    th = sculpt('t', [([ell((0, 0, 0), RV, RV*.95, RV*.82)]+[cap((s*.05, RV*.80, 0), (s*.085, RV*1.28, .01), .013, .009) for s in (-1, 1)]+[ball((s*.087, RV*1.32, .01), .019) for s in (-1, 1)]+[cap((s*RV*.92, -.02, .03), (s*RV*1.10, .035, .07), .020, .017) for s in (-1, 1)]+[ell((s*.065, -RV*.92, .03), .045, .024, .05) for s in (-1, 1)], hatsang(c0, c1)), (ring((0, yb, zb+.002), D+.006, .010, axis='z', n=24), '#fff4dc')], .0068, tris_max=1100, ao=.1)
    bung = grid('bung', lambda u, v: np.stack([D*v*np.cos(u*2*math.pi), yb+D*v*np.sin(u*2*math.pi), zb+.006+0*v], 1), 22, 3, lambda P_, n: mix('#3c9cdc', '#c4ecff', ss(P_[:, 1], yb-D, yb+D)), jitter=0)
    ma = [el((s*.103, .010, RV*.66), .022, .015, .012, '#ff9c98', 8, 5) for s in (-1, 1)]
    mo = fuse('mo', [w for s in (-1, 1) for w in (el((s*.056, .058, RV*.715), .030, .036, .014, '#ffffff', 14, 8), el((s*.054, .056, RV*.715+.010), .018, .023, .009, '#3c2c3c', 12, 7), el((s*.054-.007, .066, RV*.715+.018), .007, .008, .004, '#ffffff', 7, 5))]+[el((0, .020, RV*.80), .018, .010, .007, '#7a3040', 10, 6), el((0, .009, RV*.80+.004), .011, .014, .006, '#ff8ca0', 8, 6)])
    ngu = sculpt('ngu', [([w for s in (-1, 1) for w in (cap((s*.056-.026, .058, RV*.74), (s*.056, .046, RV*.755), .0055), cap((s*.056, .046, RV*.755), (s*.056+.026, .058, RV*.74), .0055))], '#3c2c3c'), (ell((0, .014, RV*.80), .011, .010, .006), '#7a3040')], .0034, tris_max=300, ao=0, clay_amp=0)
    cua = fuse('cua', [sculpt('c', [(cyl((0, yb, zb+.012), (0, yb, zb+.026), D), '#ffd45c'), (ring((0, yb, zb+.022), D*.96, .007, axis='z', n=24), '#f0a030'), (ball((0, yb+D*.62, zb+.034), .011), '#e87a64')], .0050, tris_max=620, ao=0, clay_amp=0)], pivot=(0, yb-D-.004, zb+.014))
    z = fuse('zzz', [chu('z', .055, .055, (RV*1.0, RV*1.05, .08), '#ffffff'), chu('z', .080, .080, (RV*1.35, RV*1.50, .08), '#ffffff'), chu('Z', .10, .10, (RV*1.85, RV*1.95, .08), '#ffffff')], pivot=(RV, RV, .08))
    return [fuse('than', [th, bung]+ma), mo, ngu, cua, z]
for nm, a, b in (('vk1', '#4c9c6c', '#b4ec9c'), ('vk2', '#8c5cc0', '#dcb8ff'), ('vk3', '#d85c88', '#ffc0d4')):
    @P(nm, elev=6, azim=0)
    def f(a=a, b=b): return vk(a, b)
@P('giotra', elev=6, azim=0)
def f(): return [fuse(f'g{k}', giot((0, 0, 0), s), pivot=(0, 0, 0)) for k, s in ((1, .74), (2, .74), (3, .62))]
@P('giottren', elev=16, azim=0)
def f(): return [fuse(f'g{k+1}', giot((x, .04, z), 1.0), pivot=(x, 0, z)) for k, (x, z) in enumerate(((-.36, .30), (.02, .46), (.38, .26)))]
# ── cảnh 4: bánh mới rưới mật
TL = 25; CT, ST = math.cos(math.radians(TL)), math.sin(math.radians(TL)); TP = lambda u, h, o=0: (u, .034+h*CT+o*ST, .085-h*ST+o*CT)   # mặt lát bánh dựng nghiêng
@P('banhmoi', elev=22)
def f():   # ổ bánh, phía trước tựa một lát bánh mì to; mật (nút 'mat') chảy từ mép trên xuống
    vo_ = lambda P_, n: mix('#b8682c', '#f4c07c', ss(n[:, 1]*.7+n[:, 2]*.4+nz3(P_, 16)*.2, -.3, .9))
    ruot = lambda P_, n: np.where((n[:, 1]*ST+n[:, 2]*CT > .82)[:, None], mix('#ffe2a8', '#fffbec', ss(nz3(P_, 42), -.35, .45)), hexrgb('#d08a48'))
    pl = [(-.125, -.115), (.125, -.115), (.130, .02), (.150, .055), (.145, .095), (.105, .122), (0, .130), (-.105, .122), (-.145, .095), (-.150, .055), (-.130, .02)]
    return [fuse('dia', [lat('d', [([(0, 0), (.15, 0), (.275, .022), (.28, .034), (.16, .016), (0, .014)], lambda P_, n: mix(CR, '#5fa8c4', ss(np.hypot(P_[:, 0], P_[:, 2]), .24, .252)))], 38), sculpt('o', [([ell((0, .100, -.150), .205, .088, .074), ell((0, .060, -.150), .19, .046, .070)], vo_)], .0075, tris_max=600, ao=.15), sculpt('b', [(extr(pl, .040, TP(0, .117), (-TL, 0, 0)), ruot)], .0055, tris_max=900, ao=.1, clay_amp=0)]),
            sculpt('mat', [([ell(TP(u, h, .022), a, b, .011, (-TL, 0, 0)) for u, h, a, b in ((0, .200, .108, .034), (-.05, .175, .05, .034), (.05, .180, .055, .034))]+[cap(TP(u, .18, .023), TP(u*1.05, h, .024), .017, .013) for u, h in ((-.075, .095), (-.022, .050), (.040, .110), (.082, .070))]+[ell(TP(u*1.05, h-.004, .025), .016, .020, .012, (-TL, 0, 0)) for u, h in ((-.075, .095), (-.022, .050), (.040, .110), (.082, .070))]+[cap(TP(-.085, .236, .004), TP(.085, .236, .004), .014)], MAT)], .0046, tris_max=1000, pivot=TP(0, .235, .02), ao=0)]
@P('que', elev=10)
def f():   # que lấy mật: gốc ở đầu que, cán chếch lên phải
    return [sculpt('que', [([cyl((0, .012+k*.017, 0), (0, .023+k*.017, 0), .026+.008*math.sin((k+.6)/6*math.pi), n=20) for k in range(6)], W2), (cap((0, .02, 0), (0, .34, 0), .010, .012), W1), (ball((0, .345, 0), .016), '#4a94b0'), ([ell((0, .040, 0), .030, .042, .030), ell((0, .0, 0), .014, .018, .014)], MAT)], .0042, tris_max=1100, ao=.1)]
@P('soi')
def f(): return grid('soi', lambda u, v: np.stack([(.0085-.0035*v+.004*(v < .02))*np.cos(u*2*math.pi), -.19*(1-v), (.0085-.0035*v)*np.sin(u*2*math.pi)], 1), 10, 6, lambda P_, n: mix('#f0a020', '#ffe07c', ss(n[:, 0]*-.6+n[:, 2]*.4, -.2, .6)), flip=True, jitter=0)
# ── ảnh cho mặt kính trong (chỉ chụp, không đóng gói vào chương): chạy  ANH=1 bpy311 props.py
if os.environ.get('ANH'):
    P = Props('/home/user/book/ch13/src/_raw/anh')
    @P('anhhu', elev=6, azim=0)
    def f():   # hũ mật nhìn xuyên: đường vàng ôm giọt nước
        L = lat('l', [([(0, 0), (.5, .01), (.60, .10), (.64, .35), (.62, .62), (.50, .80)], lambda P_, n: mix('#f6b43c', '#ffe08c', ss(P_[:, 1], .0, .8))), ([(.50, .80), (.42, .88), (.42, .95), (0, .95)], '#d4f0f8')], 34); o = [L, sculpt('n', [(cyl((0, .95, 0), (0, 1.05, 0), .48), '#e2b07a'), (ring((0, .97, 0), .48, .03), '#3c80a6'), (ell((0, 1.09, 0), .12, .07, .12), '#e87a64')], .016, tris_max=700)]
        for cx, cy in ((-.27, .56), (.27, .56), (0, .24)):
            o += giot((cx, cy-.01, .74), 1.5)
            for a in (45, 135, 225, 315): o += vien((cx+.165*math.cos(math.radians(a)), cy+.150*math.sin(math.radians(a)), .72), .070)
        return fuse('a', o)
    @P('anhngu', elev=6, azim=0)
    def f(): t, mo, ngu, cua, z = vk('#8c5cc0', '#dcb8ff'); bpy.data.objects.remove(mo); bpy.data.objects.remove(z); bpy.context.view_layer.objects.active = t; return [t, ngu, cua]
P.run()
