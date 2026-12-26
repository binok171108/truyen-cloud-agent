import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch21/src/_raw/props')
TAU = 2*math.pi; W1 = wood('#e2b07a', '#b07c50')
SO = lambda P_, n: mix('#6e402c', '#b87450', ss(n[:, 1]*.7+n[:, 2]*.45, -.5, 1.))          # sô-cô-la sữa
BONG = lambda P_, n: mix(mix('#7a4630', '#a8664a', ss(n[:, 1]*.5+n[:, 2]*.3, -.4, .8)), '#e8bc9c', ss(n[:, 1]+n[:, 0]*-.35, 1.0, 1.32)*.9)   # sô-cô-la đang chảy: bóng ướt
def lat(name, segs, us=26, c=(0, 0, 0)):   # mặt tròn xoay sơn nét
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*TAU; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=True, jitter=0))
    return fuse(name, out)
def o_vuong(nx, nz, s, h, c=(0, 0, 0)):   # thanh sô-cô-la: nx × nz ô nổi trên một tấm
    m = [box((c[0], c[1]+h*.30, c[2]), nx*s/2, h*.30, nz*s/2, h*.12)]
    for i in range(nx):
        for k in range(nz): m.append(box((c[0]+(i-(nx-1)/2)*s, c[1]+h*.66, c[2]+(k-(nz-1)/2)*s), s*.42, h*.34, s*.42, h*.16))
    return m
def giay(w, h, y0, d, c='#e8604c'): return [([box((0, y0, 0), w, h, d, .010)], c), ([box((0, y0, d*.9), w*.62, h*.42, .006, .006)], '#fff2cc'), ([box((0, y0+h, 0), w*.97, .012, d*.8, .006)], '#eef4f8')]
@P('thanh', elev=8)
def f():   # thanh sô-cô-la đứng, nửa dưới còn giấy gói; gốc ở giữa
    b = [extr([(-.085, -.02), (.085, -.02), (.085, .13), (-.085, .13)], .028)]+[box((x, y, .016), .034, .029, .012, .008) for x in (-.042, .042) for y in (.092, .030)]
    return sculpt('thanh', [(b, SO)]+giay(.092, .058, -.055, .026), .0042, tris_max=1500)
@P('thanhchay', elev=8)
def f():   # thanh đã mềm: cong rủ, chảy giọt xuống giấy và tay
    b = [ell((-.030, .055, 0), .068, .058, .030), ell((.034, .040, .004), .066, .048, .030), ell((.075, .010, .014), .034, .048, .024), ell((-.075, .015, .012), .030, .052, .024)]
    dr = [cap((-.080, .0, .030), (-.084, -.085, .036), .020, .013), ball((-.084, -.098, .036), .018), cap((-.020, .02, .032), (-.018, -.060, .040), .018, .011), ball((-.018, -.070, .040), .015), cap((.045, .01, .034), (.047, -.100, .040), .019, .012), ball((.047, -.112, .040), .018), cap((.092, .0, .020), (.098, -.050, .024), .016, .011)]
    return sculpt('thanh', [(b+dr, BONG)]+giay(.092, .054, -.055, .026), .0042, tris_max=1900)
@P('banhcun')
def f():   # đĩa bánh riêng của cún
    def x(c, ry): d = (math.cos(math.radians(ry))*.045, 0, -math.sin(math.radians(ry))*.045); return [cap((c[0]-d[0], c[1], c[2]-d[2]), (c[0]+d[0], c[1], c[2]+d[2]), .014)]+[ball((c[0]+e*d[0]+q*d[2]*.35, c[1], c[2]+e*d[2]-q*d[0]*.35), .019) for e in (-1, 1) for q in (-1, 1)]
    return [lat('bat', [([(.115, 0), (.12, .004), (.108, .05)], '#5a9cb4'), ([(.1075, .05), (.100, .066), (.092, .066), (.088, .045), (0, .044)], '#fffaf0')], 24), sculpt('banh', [([x((-.02, .062, .02), 20), x((.02, .074, -.015), -35), x((.0, .088, .01), 80)], '#e8a85c')], .0040, tris_max=900)]
@P('vong', elev=12)
def f():   # võng vải sọc: xoay quanh trục nối hai đầu dây (y 1.16)
    Y = 1.16; L = .98
    def tam(sg):
        def g(u, v): x = (u*2-1)*L; s = 1-(x/L)**2; w = .10+.24*s**.6; a = (v*2-1); y = Y-.10-.42*s+.16*s*a*a; return np.stack([x, y+sg*.012, a*w], 1)
        return g
    ST = ('#f0826c', '#fff2dc', '#4a9cb4', '#fff2dc')
    def col(P_, n): k = np.floor((P_[:, 0]/L+1)*7).astype(int) % 4; return np.array([hexrgb(c) for c in ST])[k]
    us = sorted(set(np.round(np.concatenate([np.linspace(0, 1, 15), [k/14+e for k in range(1, 14) for e in (-.004, .004)]]), 4)))
    v = [grid('t', tam(1), us, 9, col, wrap=False, flip=False, jitter=0), grid('d', tam(-1), us, 9, col, wrap=False, flip=True, jitter=0)]
    r = [cap((s*L, Y-.10, a*.10), (s*1.36, Y, 0), .010) for s in (-1, 1) for a in (-1, 0, 1)]+[cap((s*L, Y-.10, -.11), (s*L, Y-.10, .11), .016) for s in (-1, 1)]
    goi = [ell((-.40, Y-.29, 0), .19, .09, .15, (0, 0, -20))]
    return fuse('vai', v+[sculpt('r', [(r, '#fff6e4')], .010, tris_max=700), sculpt('g', [(goi, lambda P_, n: mix('#ffc94c', '#fff0b4', ss(n[:, 1], -.4, .9)))], .012, tris_max=300)], pivot=(0, Y, 0))
# ── trái ca cao: nằm ngang trên thớt, nửa trên nhấc ra
AX, RR = .235, .112
def vo_nua(tren):
    def f(u, v):
        a = (u*math.pi) if tren else -(u*math.pi); t = v*math.pi; rr = np.sin(t)**.75; k = 1+.055*np.cos(a*8); return np.stack([-np.cos(t)*AX, RR*rr*k*np.sin(a), RR*rr*k*np.cos(a)], 1)
    return grid('v', f, 26, 20, lambda P_, n: mix('#e0782c', '#ffd05c', ss(np.cos(np.arctan2(P_[:, 1], P_[:, 2])*8)*.45+n[:, 1]*.3+n[:, 2]*.3, -.6, .9)), wrap=False, flip=not tren, jitter=0)
def mat_cat(y, k=1.0, fl=False, c0='#c88a4c', c1='#fff4dc'):   # mặt cắt phẳng: viền vỏ dày, ruột trắng
    def f(u, v): a = u*TAU; t = np.arccos(np.clip(np.cos(a), -1, 1)); return np.stack([AX*np.cos(a)*v*k, 0*u+y, RR*np.sign(np.sin(a))*np.abs(np.sin(a))**.75*v*k], 1)
    return grid('m', f, 40, [0, .5, .79, .81, 1], lambda P_, n: np.where(((np.abs(P_[:, 0])/AX)**2+(np.abs(P_[:, 2])/RR)**2.67 > .66)[:, None], hexrgb(c0), hexrgb(c1)), flip=fl, jitter=0)
@P('traicacao', elev=34)
def f():   # nửa dưới có hạt bọc cơm trắng quanh lõi; nửa trên úp vừa khít
    hat = [ell((x*.043, .004+.010*(1-abs(z)), z*.034), .025, .017, .019, (0, 12*z, 0)) for x in range(-3, 4) for z in (-1, 1) if abs(x) < 4 and not (abs(x) == 3 and False)]
    hat = [ell((x*.050, -.002, z*(.036 if abs(x) < 3 else .024)), .026, .019, .020 if abs(x) < 3 else .016, (0, 10*z*x, 0)) for x in range(-3, 4) for z in (-1, 1)]+[ell((x*.05+.025, .012, 0), .024, .016, .017) for x in range(-3, 3)]
    d = [vo_nua(False), mat_cat(-.004), sculpt('h', [(hat, lambda P_, n: mix('#e8d4cc', '#fffdf8', ss(n[:, 1]+nz3(P_, 40)*.3, -.3, .8)))], .0050, tris_max=1400)]
    c = [sculpt('c', [(cap((AX-.01, 0, 0), (AX+.045, .012, 0), .020, .016), '#8a6656')], .006, tris_max=120)]
    nap = fuse('nap', [vo_nua(True), mat_cat(.034, .86, True, '#f0d8b0', '#fff4dc'), grid('g', lambda u, v: np.stack([(AX*(.86+.14*v))*np.cos(u*TAU), .034*(1-v)+.001, RR*np.sign(np.sin(u*TAU))*np.abs(np.sin(u*TAU))**.75*(.86+.14*v)], 1), 40, 2, '#d89a5c', flip=True, jitter=0)], pivot=(0, .0, 0))
    out = [fuse('duoi', d+c), nap]
    for o in out: setV(o, V(o))
    return out
@P('thotke', elev=30)
def f():   # thớt có hai gối đỡ trái
    return sculpt('thot', [(box((0, .012, 0), .33, .012, .17, .01), W1), ([box((s*.12, .040, z*.085), .022, .022, .022, .01) for s in (-1, 1) for z in (-1, 1)], '#5a9cb4')], .0075, tris_max=900)
@P('chay', elev=20)
def f():   # chày gỗ: gốc ở đầu tay cầm, đầu gõ hướng sang trái
    return sculpt('chay', [(cap((0, 0, 0), (-.20, 0, 0), .017, .019), W1), (cyl((-.33, 0, 0), (-.19, 0, 0), .046, .046), wood('#c89060', '#94644a')), (ring((-.20, 0, 0), .044, .009, axis='x'), '#5a9cb4'), (ball((0, 0, 0), .024), '#e8604c')], .0062, tris_max=700)
# ── ba miếng thử: khối vuông và lớp chảy cùng màu
def mieng(k=1.0):
    cu = sculpt('cung', [(o_vuong(2, 2, .066, .046), SO)], .0036, tris_max=700, pivot=(0, 0, 0))
    a = [(0, 0, .094*k), (.07, .03, .040), (-.075, .035, .036), (-.03, -.075, .034), (.055, -.06, .036), (.01, .085, .034)]
    me = sculpt('mem', [([ell((x, .008, z), r_, .024 if i == 0 else .013, r_*.95) for i, (x, z, r_) in enumerate(a)]+[ell((-.012, .020, .0), .062, .018, .058)], BONG)], .0044, tris_max=900, pivot=(0, .002, 0)); return [cu, me]
@P('mieng', elev=32)
def f(): return mieng()
@P('miengtay', elev=26)
def f():   # miếng trong lòng bàn tay: chảy ít hơn, có giọt rơi mép
    cu = sculpt('cung', [(o_vuong(2, 2, .066, .046), SO)], .0036, tris_max=700, pivot=(0, 0, 0))
    me = sculpt('mem', [([ell((0, .014, 0), .080, .024, .076), cap((-.050, .010, .060), (-.055, -.055, .076), .018, .011), ball((-.055, -.064, .076), .015), cap((.040, .010, .066), (.044, -.030, .080), .017, .012), cap((.0, .010, .070), (-.004, -.075, .084), .016, .010), ball((-.004, -.084, .084), .014)], BONG)], .0042, tris_max=900, pivot=(0, .004, 0)); return [cu, me]
def dia(col, col2, us=30): return lat('d', [([(.12, 0), (.13, .004), (.170, .016)], col), ([(.170, .016), (.177, .020), (.172, .025)], col), ([(.172, .025), (.155, .019)], '#fffaf0'), ([(.155, .019), (.115, .010), (0, .009)], col2)], us)
@P('diaram', elev=20)
def f():   # đĩa dưới chiếc dù lá chuối
    la = []
    def l(u, v): a = u*TAU; r_ = v*(.27+.030*np.cos(a*7)); return np.stack([-.0+r_*np.cos(a), .50-.10*v**2+.010*np.cos(a*7)*v, -.05+r_*np.sin(a)], 1)
    c = lambda P_, n: mix('#3f9c5c', '#9cd86c', ss(np.cos(np.arctan2(P_[:, 2]+.05, P_[:, 0])*7)*.6, -.5, .6))
    return fuse('dia', [dia('#3f86a8', '#b4dcec'), grid('l', l, 56, 6, c, jitter=0, flip=True), grid('l2', lambda u, v: l(u, v)-np.array([0, .010, 0]), 56, 6, '#3f8c5c', jitter=0, flip=False), sculpt('q', [(cap((0, .02, -.20), (0, .50, -.05), .011), '#c89060'), (ball((0, .505, -.05), .022), '#e8604c'), (cyl((0, 0, -.215), (0, .035, -.215), .05), '#c89060')], .007, tris_max=300)])
@P('dianang', elev=20)
def f():   # đĩa ngoài nắng có biển mặt trời nhỏ
    s = [cap((.30*0+math.cos(a)*.050, .235+math.sin(a)*.050, -.20), (math.cos(a)*.074, .235+math.sin(a)*.074, -.20), .009, .005) for a in np.linspace(0, TAU, 10, endpoint=False)]
    return fuse('dia', [dia('#f0903c', '#ffe4a8'), sculpt('q', [(cap((0, .0, -.21), (0, .19, -.205), .009), '#c89060'), (cyl((0, 0, -.21), (0, .025, -.21), .045), '#c89060'), (cyl((0, .235, -.212), (0, .235, -.192), .046), '#ffc93c'), (s, '#ff9c3c'), ([ell((e*.016, .243, -.190), .005, .007, .004) for e in (-1, 1)]+[cap((-.013, .224, -.190), (0, .219, -.189), .003), cap((0, .219, -.189), (.013, .224, -.190), .003)], '#7a4a34')], .0046, tris_max=900)])
# ── mô hình khổng lồ (gốc = mặt bục, tâm bể)
YR, H = .42, .245
def nia(i):   # bạn nĩa ba răng có mặt cười; đứng, răng hướng +x; gốc ở tâm
    c0, c1 = (('#ffc83c', '#ffec94'), ('#ffe08c', '#fffbe0'), ('#ffb85c', '#ffe0a8'))[(i+i//3) % 3]; co = lambda P_, n: mix(c0, c1, ss(n[:, 1]*.5+n[:, 2]*.5, -.5, .9))
    b = [ell((-.135, 0, .004), .096, .106, .050), box((-.075, 0, 0), .030, .100, .030, .028)]+[cap((-.06, y, 0), (.205, y, 0), .0295, .0265) for y in (-.076, 0, .076)]
    m = [([ell((-.145+s*.036, .020, .050), .0155, .0215, .012) for s in (-1, 1)]+[cap((-.168, -.030, .052), (-.145, -.044, .053), .0072), cap((-.145, -.044, .053), (-.122, -.030, .052), .0072)], '#5a3440')]
    o = fuse(f'n{i}', [sculpt('t', [(b, co)], .0078, tris_max=440), sculpt('m', m, .0036, tris_max=230)], pivot=(0, 0, 0))
    if (i//3) % 2 == 1: setV(o, V(o)*np.array([-1, 1, 1])); o.data.flip_normals()   # hàng lẻ quay răng sang trái
    return o
def svd(L, R, n=48):   # hình sân vận động, tham số 0..1
    per = 4*L+TAU*R
    def g(u):
        s = (u % 1)*per; x = np.zeros_like(s); z = np.zeros_like(s); a = s < 2*L; b = (~a) & (s < 2*L+math.pi*R); c = (~a) & (~b) & (s < 4*L+math.pi*R); d = ~(a | b | c)
        x[a] = -L+s[a]; z[a] = R; t = (s[b]-2*L)/R; x[b] = L+R*np.sin(t); z[b] = R*np.cos(t); q = s[c]-2*L-math.pi*R; x[c] = L-q; z[c] = -R; t = (s[d]-4*L-math.pi*R)/R; x[d] = -L-R*np.sin(t); z[d] = -R*np.cos(t); return x, z
    return g
@P('tuong', elev=14, azim=-14)
def f():
    out = []; L = .95
    for i in range(12):   # vị trí nghỉ: xếp gạch, ba cột bốn hàng
        o = nia(i); setV(o, V(o)); out.append(o)
    VANG = lambda P_, n: mix('#a8643c', '#dc9c64', ss(nz3(P_, 5)*.7+n[:, 1]*.2, -.2, .7))
    def be_(R0, R1, y0, y1, col, fl): g0, g1 = svd(L, R0), svd(L, R1); return grid('b', lambda u, v: np.stack([g0(u)[0]*(1-v)+g1(u)[0]*v, y0+(y1-y0)*v, g0(u)[1]*(1-v)+g1(u)[1]*v], 1), 64, 2, col, flip=fl, jitter=0)
    TE_ = '#4a94b0'; out.append(fuse('be', [be_(.545, .56, 0, .30, TE_, False), be_(.56, .50, .30, .315, '#fff2dc', False), be_(.50, .49, .315, .06, '#8cc4d4', False), be_(.49, .02, .06, .06, '#8cc4d4', False)]))
    gs = svd(L, .488); out.append(fuse('suoi', [grid('s', lambda u, v: np.stack([gs(u)[0]*v, .012*np.sin(v*9)*np.sin(u*TAU*4)*(1-v**6)*.4, gs(u)[1]*v], 1), 64, 9, VANG, flip=True, jitter=0)], pivot=(0, 0, 0)))
    out.append(sculpt('khoi', [(box((0, .49, -.80), .80, .49, .055, .03), lambda P_, n: mix('#8a4e34', '#c07a50', ss(nz3(P_, 4)*.5+n[:, 1]*.5+n[:, 2]*.3, -.4, .9)))], .022, tris_max=400, pivot=(0, 0, -.80)))
    out.append(sculpt('ke', [(box((0, .19, -.74), .86, .19, .15, .03), '#f2907c'), (box((0, .385, -.74), .90, .022, .17, .015), '#fff2dc')], .018, tris_max=500))   # kệ đỡ tường, sau bể
    out.append(grid('thac', lambda u, v: np.stack([(u*2-1)*.74, -.16*v, -.565+.030*np.sin(v*math.pi/2)+.010*np.sin(u*40)], 1), 26, 5, VANG, wrap=False, jitter=0, flip=False)); set_pivot(out[-1], (0, 0, 0))
    out.append(sculpt('canh', [(cyl((0, -.10, 0), (0, .045, 0), .035), '#5a7ea8'), (ball((0, .065, 0), .042), '#e8604c'), ([box((math.cos(a)*.11, -.02, math.sin(a)*.11), .10, .035, .012, .008, (0, -math.degrees(a), 0)) for a in (0, math.pi/2, math.pi, 1.5*math.pi)], '#d8a468')], .0095, tris_max=600, pivot=(0, 0, 0)))
    out.append(sculpt('dem', [(ball((0, .03, -.80), .012), '#4a94b0')], .006, tris_max=40, pivot=(0, .03, -.80))); return out
@P('nhietke', elev=8)
def f():   # nhiệt kế to: vùng xanh mát, vùng cam ấm có hình bàn tay; cột đỏ dâng lên
    bg = [grid('v', lambda u, v: np.stack([(u*2-1)*.165, .36+1.30*v, 0*u+.046], 1), 2, [0, .40, .402, 1], lambda P_, n: np.where((P_[:, 1] < .88)[:, None], hexrgb('#7cc4ec'), hexrgb('#ffb45c')), wrap=False, jitter=0)]
    kh = [(box((0, 1.0, 0), .20, .72, .040, .05), '#fffaf0'), (cyl((0, .22, -.04), (0, .22, .04), .17), '#fffaf0'), ([cap((0, .05, 0), (0, -.02, 0), .05), cyl((0, -.02, 0), (0, .03, 0), .22, .18)], '#5a7ea8')]
    ong = [(cap((-.075, .24, .055), (-.075, 1.58, .055), .042), '#f4fbff')]; bau = [(ell((-.0, .22, .055), .118, .118, .050), '#e8483c'), (cap((-.03, .26, .070), (-.075, .36, .072), .034), '#e8483c')]
    hx, hy = .068, 1.40; tay = [(ell((hx, hy, .058), .042, .048, .016), '#fff2dc')]+[(cap((hx+dx*.6, hy+.03, .060), (hx+dx, hy+ly, .060), .0125), '#fff2dc') for dx, ly in ((-.034, .092), (-.012, .108), (.012, .106), (.034, .090))]+[(cap((hx-.03, hy-.01, .060), (hx-.068, hy+.030, .060), .0135), '#fff2dc')]
    tuyet = [([cap((.068-.045*math.cos(a), .58-.045*math.sin(a), .056), (.068+.045*math.cos(a), .58+.045*math.sin(a), .056), .0085) for a in (math.pi/2, math.pi/6, -math.pi/6)], '#ffffff')]
    return [fuse('khung', bg+[sculpt('k', kh, .016, tris_max=900), sculpt('o', ong, .010, tris_max=260), sculpt('b', bau, .010, tris_max=420), sculpt('t', tay+tuyet, .0055, tris_max=900)]), sculpt('thuy', [(cyl((-.075, .30, .088), (-.075, 1.56, .088), .034), '#e8483c')], .010, tris_max=160, pivot=(-.075, .30, .078))]
# ── đổ khuôn, bẻ thanh
KW, KD = .19, .125
@P('khuon', elev=36)
def f():   # khuôn xanh có vạch trắng; mặt sô-cô-la dâng lên; dòng rót
    k = [box((0, .008, 0), KW+.022, .008, KD+.022, .006)]+[box((0, .038, s*(KD+.012)), KW+.024, .036, .012, .008) for s in (-1, 1)]+[box((s*(KW+.012), .038, 0), .012, .036, KD+.024, .008) for s in (-1, 1)]
    v = [box((0, .052, -KD+.001), KW, .0028, .003, .001), box((-KW+.001, .052, 0), .003, .0028, KD, .001), box((KW-.001, .052, 0), .003, .0028, KD, .001)]
    ranh = [box((x*2*KW/3-KW/3, .017, 0), .004, .006, KD, .002) for x in (0, 1)]+[box((0, .017, 0), KW, .006, .004, .002)]
    mu = grid('muc', lambda u, v: np.stack([(u*2-1)*(KW-.002), .0+.0015*np.sin(u*9)*np.sin(v*7), (v*2-1)*(KD-.002)], 1), 14, 10, lambda P_, n: mix('#7a4630', '#b87454', ss(nz3(P_, 14), -.3, .6)), wrap=False, jitter=0, flip=False)
    dong = lat('dong', [([(.012, .0), (.011, .10), (.014, .205)], '#8e5238')], 10); trn = sculpt('tran', [([ell((-.12, .006, KD+.05), .07, .008, .032), ell((.05, .006, KD+.055), .10, .008, .036), cap((.03, .070, KD+.016), (.03, .015, KD+.032), .016), cap((-.12, .070, KD+.016), (-.12, .015, KD+.030), .014)], BONG)], .0050, tris_max=500)
    set_pivot(mu, (0, 0, 0)); set_pivot(dong, (0, 0, 0)); return [sculpt('khuon', [(k, '#58a4c4'), (v, '#ffffff'), (ranh, '#3f86a8')], .0052, tris_max=1500), mu, dong, trn]
@P('binh', elev=16)
def f():   # bình rót tráng men; node than xoay quanh tay cầm, vòi hướng +z
    b = lathe([(0, 0), (.070, 0), (.085, .03), (.080, .11), (.066, .16), (.076, .19), (.066, .19), (.056, .16), (.066, .10), (.066, .05), (0, .04)])
    return [sculpt('than', [(b, lambda P_, n: mix('#4a94b0', '#a8dcec', ss(n[:, 2]*.5+n[:, 1]*.4, -.4, .9))), (extr([(-.030, .150), (.030, .150), (.016, .190), (-.016, .190)], .045, (0, 0, .082)), '#fff4dc'), (cyl((0, .10, 0), (0, .155, 0), .062), '#8e5238'), (tube([(0, .165, -.070), (0, .150, -.130), (0, .075, -.130), (0, .050, -.082)], .013), '#fff4dc')], .0050, tris_max=1300, pivot=(0, .10, -.02))]
@P('thanhmoi', elev=34)
def f():   # thanh mới, bóng loáng, bẻ làm đôi được; nằm trên giấy
    out = [sculpt('giay', [(box((0, .003, 0), .27, .003, .17, .002), '#f4fafc'), ([box((s*.268, .004, 0), .010, .004, .172, .002) for s in (-1, 1)], '#5aa4c4')], .0060, tris_max=200)]
    G = lambda P_, n: mix(mix('#6e3c28', '#a8623f', ss(n[:, 1]*.6+n[:, 2]*.4, -.4, .9)), '#ffd8b8', ss(n[:, 1]*.7+n[:, 2]*.55-n[:, 0]*.3, .92, 1.12)*.8); s = .125; h = .056
    for nm, sg in (('trai', -1), ('phai', 1)):
        n = 2 if sg < 0 else 1; cx = -.0625 if sg < 0 else .125; m = [box((cx, .006+h*.30, 0), n*s/2-.001, h*.30, s, .004)]
        for i in range(n):
            for k in (-.5, .5): x = cx+(i-(n-1)/2)*s; m += [box((x, .006+h*.66, k*s), s*.43, h*.34, s*.43, .009), ell((x, .006+h*.99, k*s), .024, .006, .024)]
        out.append(sculpt(nm, [(m, G)], .0052, tris_max=900, pivot=(cx, .006, 0)))
    return out
@P('hopkin', elev=22)
def f():   # hộp thiếc đậy kín
    return [sculpt('hop', [(box((0, .065, 0), .16, .065, .11, .02), '#4a9cb4'), (box((0, .062, .108), .075, .034, .006, .01), '#fff4dc'), ([box((x, .062, .116), .018, .018, .004, .004) for x in (-.024, .024)], '#9a6248')], .0062, tris_max=900), sculpt('nap', [(box((0, .146, 0), .168, .020, .118, .014), '#f0826c'), (ell((0, .176, 0), .03, .016, .03), '#ffd85a')], .0066, tris_max=420)]
P.run()
