import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch05/src/_raw/props')
SALT = lambda P_, n: mix('#a4c0de', '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.35-n[:, 0]*.25+nz3(P_, 60)*.22, -.35, .5))
EGGC = speck('#ffe8c8', '#fbcf9c', 30, amt=.7)
W1, W2 = wood('#e2b07a', '#b07c50'), wood('#c8925c', '#94643f', axis=1)
def bi(c, r, col, us=9, vs=6):   # viên bi tròn nhẹ
    def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+r*np.sin(t)*np.cos(a), c[1]-r*np.cos(t), c[2]+r*np.sin(t)*np.sin(a)], 1)
    return grid('b', f, us, vs, col, flip=True, jitter=0)
def tru(name, r0, r1, y0, y1, col, us=30, vs=2, k=1.0):   # thành tròn mỏng, chỉ mặt ngoài
    def f(u, v): a = u*2*math.pi; r = r0+(r1-r0)*v**k; return np.stack([r*np.cos(a), y0+(y1-y0)*v, r*np.sin(a)], 1)
    return grid(name, f, us, vs, col, flip=True, jitter=0)
def dia(name, r, y, col, us=30):
    def f(u, v): a = u*2*math.pi; return np.stack([v*r*np.cos(a), y+0*v, v*r*np.sin(a)], 1)
    return grid(name, f, us, 3, col, flip=True, jitter=0)
def lat(name, segs, us=26, c=(0, 0, 0)):   # mặt tròn xoay sơn nét: mỗi đoạn [(điểm…), màu]
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*2*math.pi; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=True, jitter=0))
    return fuse(name, out)
def nua_sau(r0, r1, y0, y1, us=16):   # nửa sau của khối nước, nhìn từ phía trước: màu đặc để quả trứng nổi rõ
    def f(u, v): a = -math.pi*u; r = r0+(r1-r0)*v; return np.stack([r*np.cos(a), y0+(y1-y0)*v, r*np.sin(a)], 1)
    return grid('sau', f, us, 5, lambda P_, n: mix('#4aa6dc', '#a4def6', ss(P_[:, 1], y0, y1)), wrap=False, flip=False, jitter=0)
def egg(name, c, L=.078, R=.056, rot=(0, 0, 0), pivot=None, us=24, vs=16):   # đầu to ở dưới, đầu nhọn ở trên
    M = rotm(rot)
    def f(u, v):
        t = v*math.pi; h = -np.cos(t)*L; r = np.sin(t)*R*(1-.17*h/L); a = u*2*math.pi; return np.stack([r*np.cos(a), h, r*np.sin(a)], 1) @ M.T + np.array(c)
    o = grid(name, f, us, vs, lambda P_, n: mix(EGGC(P_, n), '#fff6e4', ss(n[:, 1]*.6+n[:, 2]*.4, .45, 1)*.6), flip=True); set_pivot(o, pivot or c); return o
def pile(name, r, h, c=(0, 0, 0), us=20): 
    o = grid(name, lambda u, v: np.stack([c[0]+r*(1-v)**.85*np.cos(u*2*math.pi)*(1+.05*np.sin(u*25)), c[1]+h*np.sin(v*math.pi/2), c[2]+r*(1-v)**.85*np.sin(u*2*math.pi)], 1), us, 7, SALT, flip=True); set_pivot(o, c); return o
def spoon(L=.42, r=.034, col=W2): return [(cap((0, .03, 0), (0, L, 0), .009, .011), col), (ell((0, .02, 0), r, r*1.2, r*.45), col)]
# ── a · chậu thủy tinh, lọ muối
RB, HB, WB = .235, .27, .215
@P('chau')
def f():
    v = sculpt('mieng', [(ring((0, HB, 0), RB, .011, n=30), '#8fd0e4'), (lathe([(0, 0), (RB*.80, 0), (RB*.86, .016), (0, .016)]), '#7cc4dc')], .0062, tris_max=1300)
    st = [sculpt('thia', spoon(.44, .036), .0052, tris_max=520, pivot=(0, 0, 0))]
    return [v, tru('vo', RB*.86, RB, .01, HB, '#d8f4fc'), nua_sau(RB*.84, RB*.95, .018, WB), fuse('glass_nuoc', [dia('m', RB*.955, WB, '#9adcf4')]), fuse('glass_duc', [tru('n', RB*.82, RB*.94, .02, WB-.004, '#ffffff')]),
            pile('muoi', .15, .075, (0, .018, 0)), egg('q1', (-.082, .078, .05), rot=(0, 24, 90)), egg('q2', (.088, .078, .02), rot=(0, -30, 90))]+st
@P('lomuoi')
def f():   # lọ muối hạt; gốc tọa độ ở mép đáy bên trái để đổ nghiêng
    c = (.095, 0, 0); B = '#3c80a6'; ob = lat('lo', [([(.080, .002), (.093, .018), (.095, .05)], SALT), ([(.0955, .05), (.0955, .058)], '#f2b84c'), ([(.096, .058), (.096, .150)], B), ([(.0955, .150), (.0955, .158)], '#f2b84c'), ([(.095, .158), (.095, .19), (.086, .21), (.070, .225)], SALT), ([(.070, .225), (.064, .240), (.066, .252), (.050, .252)], '#bfe8f4'), ([(.052, .249), (0, .240)], SALT)], 28, c)
    nh = sculpt('nh', [(box((.095, .104, .0955), .030, .030, .006, .004, (0, 0, 45)), '#fffaf0'), (box((.095, .104, .1015), .014, .014, .005, .003, (0, 0, 45)), '#7cc4dc')], .0034, tris_max=260, clay_amp=0, ao=0); return fuse('lo', [ob, nh])
@P('dongmuoi')
def f():   # dòng muối đang rơi, treo từ trên xuống
    r = random.Random(4); return fuse('dong', [bi((r.uniform(-.014, .014)*(1+k*.03), -.012*k, r.uniform(-.014, .014)), r.uniform(.006, .0105), '#ffffff', 6, 4) for k in range(26)], pivot=(0, 0, 0))
@P('tocanh', elev=40)
def f():   # tô canh trứng cà chua
    R = .235; C, B, K = '#fffdf6', '#4a9cc0', '#f0846c'
    v = [lat('to', [([(.085, 0), (.095, .002), (.10, .02)], B), ([(.10, .02), (.19, .065), (.212, .092)], C), ([(.213, .092), (.225, .118)], K), ([(.226, .118), (R, .138), (R, .146), (R-.014, .148), (R-.022, .118)], C)], 34), dia('canh', R-.020, .122, lambda P_, n: mix('#f09a4c', '#ffcf78', ss(nz3(P_, 14), -.4, .6)))]
    r = random.Random(7); top = []
    for k in range(7): a = k*.9; q = .055+.10*(k % 2); top.append((ell((q*math.cos(a), .126, q*math.sin(a)), .040, .012, .024, (0, r.uniform(0, 180), 0)), '#ee5038'))
    for k in range(9): a = k*.7+.4; q = .03+.13*((k*2 % 5)/5); top.append((ell((q*math.cos(a), .128, q*math.sin(a)), .042, .011, .020, (0, r.uniform(0, 180), 0)), ('#fff2c0', '#ffe07a')[k % 2]))
    for k in range(10): a = k*2.4; q = .02+.15*((k*3 % 7)/7); top.append((ell((q*math.cos(a), .134, q*math.sin(a)), .012, .006, .007, (0, k*40, 0)), '#5cb050'))
    return v+[sculpt('rau', top, .0044, tris_max=1900)]
@P('lorac')
def f():   # lọ rắc muối nhỏ; gốc ở giữa thân
    c = (0, -.075, 0); ob = lat('lorac', [([(0, 0), (.046, .001), (.050, .010), (.045, .066)], SALT), ([(.045, .066), (.041, .104)], '#c4eaf6'), ([(.045, .102), (.046, .122), (.034, .146), (0, .154)], '#3c80a6')], 22, c)
    return fuse('lorac', [ob]+[bi((.013*math.cos(a), .0785, .013*math.sin(a)), .005, '#fff6dc', 6, 4) for a in (0, 2.1, 4.2)])
@P('banhcun')
def f():   # bát bánh xương của Cún Bơ
    def x(c, ry): d = (math.cos(math.radians(ry))*.045, 0, -math.sin(math.radians(ry))*.045); return [cap((c[0]-d[0], c[1], c[2]-d[2]), (c[0]+d[0], c[1], c[2]+d[2]), .014)]+[ball((c[0]+e*d[0]+q*d[2]*.35, c[1], c[2]+e*d[2]-q*d[0]*.35), .019) for e in (-1, 1) for q in (-1, 1)]
    return [lat('bat', [([(.115, 0), (.12, .004), (.108, .05)], '#3c80a6'), ([(.1075, .05), (.100, .066), (.092, .066), (.088, .045), (0, .044)], '#fffaf0')], 24), sculpt('banh', [([x((-.02, .062, .02), 20), x((.02, .074, -.015), -35), x((.0, .088, .01), 80)], '#e8a85c')], .0040, tris_max=900)]
# ── b · ô muối, bồ cào, hai cốc thử
@P('oruong', elev=40)
def f():   # lớp muối phủ ô (co dần về bên trái) và đống muối lớn dần
    def g(u, v): x, z = -1.02+2.04*u, -.52+1.04*v; return np.stack([x, .012+.016*nz3(np.stack([x, 0*x, z], 1), 9, 2)*np.sin(np.clip(u, 0, 1)*math.pi)**.3+.012*np.sin(v*math.pi), z], 1)
    lop = grid('lop', g, 30, 12, lambda P_, n: mix('#c4d8ec', '#ffffff', ss(nz3(P_, 16)+nz3(P_, 40)*.5, -.5, .4)), wrap=False, flip=True); set_pivot(lop, (-1.02, 0, 0))
    return [lop, pile('dong', .40, .48, (-.66, 0, 0), 26)]
@P('bocao')
def f():   # bồ cào gỗ, lưỡi chạm đất ở gốc tọa độ
    return sculpt('bocao', [(box((0, .055, 0), .018, .058, .27, .012), '#4a94b0'), (cap((0, .07, 0), (.62, .80, -.05), .018), W1)], .0085, tris_max=900)
def coc(col):
    R, H, w = .125, .30, .222
    m = fuse('mieng', [sculpt('x', [(ring((0, H, 0), R, .0075, n=26), '#8fd0e4')], .0042, tris_max=700), lat('y', [([(0, .016), (0, .0162)], col), ([(R*.94, .001), (R*.975, .004), (R*.975, .022), (R*.93, .024)], col), ([(R*.93, .018), (0, .018)], '#e4f6fc')], 26)])
    return [m, tru('vo', R*.95, R, .01, H, '#d8f4fc', 26), nua_sau(R*.92, R*.96, .017, w), fuse('glass_nuoc', [dia('m', R*.97, w, '#9adcf4', 26)]), fuse('glass_duc', [tru('n', R*.90, R*.94, .018, w-.004, '#ffffff', 26)]), pile('muoi', .08, .035, (0, .017, 0), 16),
            sculpt('thia', [(cap((.045, .03, -.05), (.092, .42, -.055), .0065, .008), W2), (ell((.043, .03, -.05), .020, .026, .010), W2)], .0040, tris_max=420, pivot=(0, 0, 0))]
@P('cocngot')
def f(): return coc('#4a9cc8')[:4]
@P('cocman')
def f(): return coc('#f0785c')
@P('trungthu')
def f(): return egg('trung', (0, 0, 0), .074, .055)
@P('thiamuoi')
def f():   # thìa muối, gốc ở lòng thìa
    return [sculpt('thia', [(lathe([(0, -.018), (.022, -.014), (.034, .002), (.028, .004), (0, -.006)]), W1), (cap((.03, .0, 0), (.20, .035, 0), .008, .010), W1)], .0036, tris_max=700), pile('hat', .030, .024, (0, -.002, 0), 12)]
@P('batmuoi')
def f(): return [lat('bat', [([(.045, 0), (.052, .002), (.055, .012), (.085, .036)], '#3c80a6'), ([(.0855, .036), (.095, .047)], '#fff6e4'), ([(.0955, .047), (.108, .070), (.100, .072), (.092, .056)], '#3c80a6')], 26), pile('muoi', .096, .066, (0, .052, 0))]
@P('bangdem')
def f():   # bảng nhỏ đếm thìa muối
    F_ = (-12, 0, 0); b = sculpt('bang', [(box((0, .125, 0), .20, .085, .010, .008, F_), '#3f6f7c'), ([box((0, .125+s*.088, -s*.019), .212, .010, .014, .006, F_) for s in (-1, 1)]+[box((s*.206, .125, 0), .010, .094, .014, .006, F_) for s in (-1, 1)], W1), ([cap((s*.12, .04, .012), (s*.12, .0, .03), .008) for s in (-1, 1)]+[cap((0, .15, -.03), (0, .004, -.10), .008)], W1)], .0052, tris_max=1100)
    out = [b]
    for k in range(5):
        x = -.145+.0725*k; out.append(sculpt(f'd{k+1}', [([ell((x, .155, .0085), .019, .024, .006, F_), cap((x, .135, .012), (x, .088, .022), .0062)], '#ffffff')], .0034, tris_max=220, clay_amp=0, ao=0))
    return out
# ── c · chiếc cân, hai bể nước khổng lồ
XT, YP, YB, HD = 1.3, .34, 2.18, .60   # x hai bên, đáy bể, tay đòn (tính từ mark 'can', y .16)
@P('can')
def f():
    BR = metal('#e0a848', '#fff0b4', '#a87440')
    t = sculpt('tru', [(lathe([(.30, 0), (.30, .05), (.16, .10), (.075, .22), (.062, 1.2), (.055, YB-.04), (0, YB-.04)]), lambda P_, n: mix('#3f86a4', '#8cccdc', ss(n[:, 2]*.6+n[:, 0]*-.4, -.3, .9))), ([ring((0, y, 0), .072, .02) for y in (.26, 1.3)], BR), (ball((0, YB+.17, 0), .055), BR), (cap((0, YB, .0), (0, YB+.13, 0), .04), BR)], .0145, tris_max=1500)
    d = sculpt('don', [([cap((0, YB, .06), (s*XT, YB, .06), .05, .032) for s in (-1, 1)], '#e8806c'), (cyl((0, YB, .04), (0, YB, .13), .095), BR), ([ball((s*XT, YB, .06), .055) for s in (-1, 1)], BR), (extr([(-.022, 0), (.022, 0), (0, -.34)], .02, (0, YB-.07, .11)), '#e8483c')], .0125, tris_max=1200, pivot=(0, YB, .06))
    out = [t, d]
    for i, s in ((1, -1), (2, 1)):
        x = s*XT; q = .05; out.append(sculpt(f'treo{i}', [(box((x, YP-.035, q), HD+.02, .032, .33, .02), W1), ([cap((x+e*HD, YP-.03, q), (x+e*HD, 1.62, q), .017) for e in (-1, 1)]+[cap((x+e*HD, 1.62, q), (x, YB-.03, .06), .017) for e in (-1, 1)], '#4a94b0'), ([ball((x+e*HD, 1.62, q), .032) for e in (-1, 1)], BR)], .0135, tris_max=900))
    return out
HX, HT, HZ, HW = .53, 1.06, .27, .84   # nửa bề ngang, cao, nửa bề sâu, mực nước
@P('be', elev=10, azim=-14)
def f():
    e = '#3f8ca8'; k = sculpt('khung', [([box((0, .02, 0), HX+.02, .022, HZ+.02, .01)]+[box((s*HX, HT/2, z), .016, HT/2, .016, .006) for s in (-1, 1) for z in (-HZ, HZ)]+[box((0, HT, z), HX+.016, .016, .016, .006) for z in (-HZ, HZ)]+[box((s*HX, HT, 0), .016, .016, HZ, .006) for s in (-1, 1)], e)], .0105, tris_max=900)
    r = random.Random(9); w = []; NX, NY = 7, 5; dx, dy = (2*HX-.10)/NX, (HW-.09)/NY
    for j in range(NY):
        for i in range(NX): w.append(bi((-HX+.05+dx*(i+.5)+r.uniform(-.008, .008), .10+dy*(j+.5)-.02+r.uniform(-.008, .008), -.16+r.uniform(-.02, .02)), .060, lambda P_, n: mix('#2f8cd0', '#b4e6fc', ss(n[:, 1]*.6+n[:, 2]*.55-n[:, 0]*.3, .0, 1.05))))
    out = [k, fuse('bi', w)]; g = [[], [], [], []]; q = 0
    for j in range(NY+1):
        for i in range(NX+1):
            x, y = -HX+.05+dx*i, .10+dy*j-.02
            if not (.05 < y < HW-.02) or abs(x) > HX-.045: continue
            c = ('#ff7aa0', '#ff9a3c')[q % 2]; g[(q*7) % 4].append(bi((x+r.uniform(-.012, .012), y+r.uniform(-.012, .012), -.085+r.uniform(-.015, .015)), .040, lambda P_, n, c=c: mix(c, '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.4, .45, 1.1)*.7), 8, 5)); q += 1
    out += [fuse(f'm{i+1}', o, pivot=(0, HW/2, -.08)) for i, o in enumerate(g)]
    a = HX-.014; nen = grid('s', lambda u, v: np.stack([-a+2*a*u, .04+(HW-.04)*v, 0*u-.235], 1), 2, 6, lambda P_, n: mix('#4e9fdc', '#c4ecfa', ss(P_[:, 1], .0, HW)), wrap=False, jitter=0)
    mat = grid('s', lambda u, v: np.stack([-a+2*a*u, 0*u+HW, -.235+.17*v], 1), 2, 2, '#e8fbff', wrap=False, jitter=0, flip=True); day = grid('s', lambda u, v: np.stack([-a+2*a*u, 0*u+.046, -.235+.48*v], 1), 2, 2, '#7cc4e8', wrap=False, jitter=0, flip=True)
    out.append(fuse('nen', [nen, mat, day])); out.append(grid('glass_nuoc', lambda u, v: np.stack([-a+2*a*u, .04+(HW-.04)*v, 0*u+HZ-.03], 1), 2, 2, '#5ab8e8', wrap=False, jitter=0))
    def hand(x, y0, h, s, lean=0):   # cánh tay nước vươn lên, lòng bàn tay ngửa
        c = (x+lean, y0+h, .20); return [cap((x, y0, .20), c, .030*s, .038*s), ell((c[0], c[1]+.035*s, c[2]), .062*s, .050*s, .042*s)]+[cap((c[0]+(k-1)*.040*s, c[1]+.06*s, c[2]), (c[0]+(k-1)*.052*s, c[1]+.115*s, c[2]-.01), .0175*s, .015*s) for k in range(3)]+[cap((c[0]-.05*s*(1 if x > 0 else -1), c[1]+.02*s, c[2]), (c[0]-.095*s*(1 if x > 0 else -1), c[1]+.055*s, c[2]), .017*s)]
    HC = lambda P_, n: mix('#58b4e8', '#ffffff', ss(n[:, 2]*.9+n[:, 1]*.3, .2, .95))
    out.append(sculpt('tayyeu', [([hand(-.17, .05, .05, .72), hand(.17, .05, .05, .72)], HC)], .0078, tris_max=700, pivot=(0, .04, .2)))
    out.append(sculpt('taykhoe', [([hand(-.13, .05, .40, 1.18, -.0), hand(.13, .05, .40, 1.18, .0)], HC)], .0098, tris_max=1000, pivot=(0, .04, .2))); return out
@P('trungto')
def f(): return egg('trung', (0, 0, 0), .200, .148, us=32, vs=22)
P.run()
