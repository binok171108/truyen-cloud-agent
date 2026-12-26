import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
from scipy.interpolate import PchipInterpolator as PI_
def mix_hex(a, b, t): h = lambda c, i: int(c[i:i+2], 16); return '#'+''.join('%02x' % int(h(a, i)*(1-t)+h(b, i)*t) for i in (1, 3, 5))
A = Beasts('/home/user/book/ch11')
def prof(xs, ys): f = PI_(xs, ys); return lambda x: f(np.clip(x, xs[0], xs[-1]))
def than_sdf(top, bot, rz, x0, x1, pw=2.0):   # thân thuôn: mép trên, mép dưới, nửa bề ngang theo x
    def f(P):
        x = P[:, 0]; t, b, r = top(x), bot(x), rz(x); cy, ry = (t+b)/2, (t-b)/2; q = (np.abs((P[:, 1]-cy)/ry)**pw+np.abs(P[:, 2]/r)**pw)**(1/pw); return np.maximum(np.maximum((q-1)*np.minimum(ry, r), x-x1), x0-x)
    return f
# ── cả con: đầu dẹt chữ U chiếm một phần tư thân, vây lưng bé tẹo gần đuôi, đuôi nằm ngang
XS = [-.268, -.240, -.200, -.150, -.080, 0, .080, .150, .210, .250, .272, .281]
TOP = prof(XS, [.0665, .0695, .0745, .0825, .0915, .0970, .0975, .0905, .0775, .0665, .0585, .0530]); BOT = prof(XS, [.0605, .0575, .0525, .0425, .0260, .0110, .0050, .0070, .0145, .0255, .0360, .0450]); RZ = prof(XS, [.0040, .0070, .0130, .0220, .0345, .0420, .0440, .0430, .0390, .0310, .0200, .0060])
J = dict(root=(None, (0, 0, 0)), than=('root', (.02, .054, 0)), d1=('than', (-.070, .058, 0)), d2=('d1', (-.140, .062, 0)), d3=('d2', (-.198, .063, 0)), d4=('d3', (-.240, .063, 0)), vayA=('than', (.112, .034, .038)), vayB=('than', (.112, .034, -.038)))
MIENG = [(.281, .0490), (.250, .0520), (.215, .0545), (.185, .0530), (.166, .0460), (.158, .0340)]
C0, C1, SANG, BUNG = '#90cbe6', '#5f9cc4', '#e0f6fc', '#d4f0f8'
def da(P, n, k=1.0):   # da xanh loang lổ như mây: đốm sáng to nhỏ trên nền xanh
    Q = P*k; c = mix(C1, C0, ss(n[:, 1]+nz3(Q, 14)*.5, -.7, .5)); a = nz3(Q*np.array([.8, 1.2, 1.2]), 62, 3); b = nz3(Q, 130, 8); m = nz3(Q, 22, 5)
    c = mix(c, SANG, ss(a+b*.55+m*.35, .22, .72)*.46); return mix(c, '#4a86b0', ss(-a+b*.5, .45, .8)*.34)
@A('cavoi', J, tall=.115, reach=.295, tex=2048, azim=-28, elev=14, q=66)
def f(F):
    def col(P, n):
        x, y, z = P.T; c = da(P, n); w = ss(-(y-BOT(x)-(TOP(x)-BOT(x))*.42), -.004, .006); c = mix(c, BUNG, w*.55)
        th = np.arctan2(z, .06-y); g = ss(np.sin(th*26), .35, .95)*ss(x, -.055, -.02)*ss(-(y-np.interp(x, [.10, .158, .185, .25, .281], [.040, .034, .050, .049, .046])), -.001, .003)*ss(-n[:, 1], -.75, -.1); c = over(c, '#3f7aa4', g*.8)     # nếp họng
        d = seg2(x, y, MIENG, .0011, .0014); c = over(c, '#24506f', soft(d, .0009)); c = over(c, '#e4f6fb', soft(np.abs(d-.0022)-.0007, .0008)*.35)
        for s in (-1, 1): c = over(c, '#1f3f5c', soft(e2(x, z, .152, s*.0042, .0085, .0021, s*8), .0009)*(y > .07))     # hai lỗ thở
        return over(c, SANG, ss(-np.abs(z), -.0022, -.0008)*ss(x, .165, .18)*(n[:, 1] > .5)*.6)
    F.part('than', field([sdf(than_sdf(TOP, BOT, RZ, -.268, .281)), ell((.158, .0905, 0), .017, .0055, .012), cap((.17, .0862, 0), (.262, .0625, 0), .0035, .0025)], k=.006), col, tris=5000, voxel=.0021, density=1.5, tint=(.45, .56, .68), weights=chain(['d4', 'd3', 'd2', 'd1', 'than'], 0, [-.240, -.198, -.140, -.070, .01]))
    def duoi(P):
        z = np.abs(P[:, 2])/.078; q = np.clip(z, 0, 1); lead = -.236-.052*q**1.35; tr = -.269-.020*np.sin(q*2.1)**1.2-.0*q; tr = np.minimum(tr, lead-.0005); return np.maximum(np.maximum(np.maximum(P[:, 0]-lead, tr-P[:, 0]), (z-1)*.078), np.abs(P[:, 1]-.0635-.004*q*q)-.0034*(1-.55*q)-.0008)
    F.part('duoi', field([sdf(duoi)]), lambda P, n: over(da(P, n), '#3a6f98', ss(-P[:, 0], .278, .290)*.6), 'd4', tris=520, voxel=.0014, box=((-.298, .052, -.082), (-.225, .076, .082)), cull=False, density=1.4)
    F.part('lung', field([cap((-.148, .080, 0), (-.164, .0915, 0), .0055, .0016)], k=.004, clip=lambda P: np.abs(P[:, 2])-.0022), lambda P, n: mix('#3a6f98', C0, .4+0*P[:, 0]), 'd2', tris=130, voxel=.0012, cull=False)
    for s, k in ((1, 'A'), (-1, 'B')):
        F.part('vay', field([ell((.078, .026, s*.062), .043, .0042, .0125, (0, s*38, 9))]), lambda P, n: mix(da(P, n), '#e4f6fb', ss(-n[:, 1], .2, .8)*.6), 'vay'+k, tris=300, voxel=.0014, cull=False)
        eye3(F, (.1445, .0385, s*.0412), .0048, 'than', '#5a3c2c', s, ring='#4a86ae', look=(.3, .2), tris=200)
# ── chiếc miệng khổng lồ: hàm trên có hai hàng tấm sừng đen, hàm dưới như cái muỗng có họng nếp gấp, lưỡi hồng
JM = dict(root=(None, (0, 0, 0)), dau=('root', (-.10, .13, 0)), ham=('dau', (-.066, .118, 0)), hong=('ham', (.002, .088, 0)), luoi=('ham', (-.020, .080, 0)), mi=('dau', (-.090, .139, .080)))
XM = [-.178, -.160, -.110, -.060, 0, .060, .110, .150, .170, .178]
T2 = prof(XM, [.150, .186, .203, .206, .200, .187, .172, .157, .148, .143]); B2 = prof(XM, [.142, .140, .140, .146, .152, .152, .148, .1425, .1395, .1385]); R2 = prof(XM, [.020, .055, .072, .077, .073, .062, .049, .032, .018, .006])
BH = prof(XM, [.10, .070, .052, .048, .052, .070, .092, .114, .126, .132]); TH_ = prof(XM, [.115, .120, .122, .124, .130, .136, .1375, .1365, .135, .1345])
@A('mieng', JM, tall=.235, reach=.20, azim=-24, elev=8, q=74)
def f(F):
    def dau(P, n):
        x, y, z = P.T; c = da(P, n, .62); c = over(c, '#f09aa8', ss(-n[:, 1], .25, .6)*ss(x, -.062, -.05)*ss(-(y-B2(x)), -.012, -.004)); c = over(c, '#8c3c54', ss(-np.abs(z), -.016, -.010)*(n[:, 1] < -.5)*(x > -.05)*.35)
        for s in (-1, 1): c = over(c, '#1f3f5c', soft(e2(x, z, -.080, s*.0085, .017, .0042, s*8), .0016)*(y > .19))
        return over(c, '#e8f8fc', soft(np.abs(y-B2(x)-.004)-.0013, .0015)*(x > -.05)*.45*(np.abs(n[:, 1]) < .75))
    def bus(P): x = P[:, 0]; b = np.where(x > -.062, B2(x), B2(x)-(B2(x)-.062)*ss(-x, .062, .092)); t, r = T2(x), R2(x); cy, ry = (t+b)/2, (t-b)/2; q = np.sqrt(((P[:, 1]-cy)/ry)**2+(P[:, 2]/r)**2); return np.maximum(np.maximum((q-1)*np.minimum(ry, r), x-.178), -.176-x)*.8
    F.part('dau', field([sdf(bus), ell((-.080, .2035, 0), .032, .008, .022), cap((-.055, .2055, 0), (.140, .1615, 0), .0055, .004)], k=.008), dau, 'dau', tris=2300, voxel=.0024, density=1.2, tint=(.45, .56, .68))
    # tấm sừng: mỗi bên một hàng, tấm nào cũng treo từ hàm trên
    def sung(s):
        def f(P):
            x = P[:, 0]; u = (x+.046)/.0090; k = np.clip(np.round(u), 0, 20); xc = -.046+k*.0090; r = R2(xc); L = .050*np.sin(np.clip((xc+.075)/.24, 0, 1)*math.pi)**.6; z = P[:, 2]*s-(r-.018); y0 = B2(xc)+.006; h = np.clip((y0-P[:, 1])/L, 0, 1)
            return np.maximum(np.maximum(np.abs(x-xc)-.0021, np.abs(z+h*.003)-.0125*(1-.35*h)), np.maximum(P[:, 1]-y0, y0-L-P[:, 1]))
        return f
    def msung(P, n): h = ss(-(P[:, 1]-.150), 0, .05); c = mix('#26304a', '#4a5c80', ss(nz3(P*np.array([1, .12, 1]), 420, 3), -.2, .6)*.6+.1); c = mix(c, '#6a7ca0', ss(n[:, 2], .5, 1)*.55); return mix(c, '#d8cdb8', ss(h+nz3(P*np.array([1, .2, 1]), 500, 6)*.12, .78, .95)*.85)
    for s, k in ((1, 'A'), (-1, 'B')): F.part('sung'+k, field([sdf(sung(s))]), msung, 'dau', tris=1000 if s > 0 else 700, voxel=.0014, box=((-.055, .090, min(s*.0, s*.075)), (.142, .162, max(s*.0, s*.075))), cull=False, occl=False, density=1.1)
    # hàm dưới: vỏ muỗng rỗng
    def ngoai(P): x = P[:, 0]; t, b, r = TH_(x), BH(x), R2(x)+.007-.014*ss(-x, .045, .092); q = np.sqrt(((P[:, 1]-t)/(t-b))**2+(P[:, 2]/r)**2); return np.maximum((q-1)*np.minimum(t-b, r)*.8, np.maximum(x-.182, -.100-x))
    def trong(P): x = P[:, 0]; t, b, r = TH_(x), BH(x)+.013, R2(x)-.004; b = np.minimum(b, t-.004); q = np.sqrt(((P[:, 1]-t)/(t-b))**2+(P[:, 2]/np.maximum(r, .003))**2); return np.maximum((q-1)*np.minimum(t-b, r)*.8, x-.170)
    def nep(P, c, k=24): th = np.arctan2(P[:, 2], .135-P[:, 1]); return over(c, '#356c98', ss(np.sin(th*k), .1, .9)*.8)
    def ham(P, n):
        x, y, z = P.T; i = ss(-(trong(P)-.004), -.002, .002)*(y > BH(x)+.006); c = mix(da(P, n, .62), BUNG, .55+0*x); c = nep(P, c)*1.0; lip = ss(y-TH_(x), -.019, -.012); c = c*(1-lip[:, None])+da(P, n, .62)*lip[:, None]; c = over(c, '#e8f8fc', ss(y-TH_(x), -.0045, -.002)*.5); return over(c, mix('#c8607c', '#f29aac', ss(n[:, 1], -.1, .9)), i)
    F.part('ham', field([sdf(lambda P: np.maximum(np.maximum(ngoai(P), -trong(P)), P[:, 1]-TH_(P[:, 0])))]), ham, 'ham', tris=2000, voxel=.0022, density=1.2, tint=(.5, .55, .66), cull=False)
    F.part('hong', field([ell((-.006, .088, 0), .100, .031, .0695)], clip=lambda P: P[:, 1]-.0875), lambda P, n: nep(P, mix(da(P, n, .62), BUNG, .55+0*P[:, 0])), 'hong', tris=800, voxel=.0024, cull=False, density=1.2)
    F.part('luoi', field([ell((.012, .0815, 0), .070, .0145, .030), ell((.062, .0905, 0), .034, .010, .022)], k=.012), lambda P, n: mix('#e0708c', '#ffb4c0', ss(n[:, 1]+nz3(P, 60)*.2, .1, 1)), 'luoi', tris=420, voxel=.0022, cull=False)
    for s in (1, -1): eye3(F, (-.090, .131, s*.0735), .0098, 'dau', '#5a3c2c', s, ring='#4a86ae', look=(.3, .2), tris=260)
# ── trái tim: hai tâm thất tù đáy, hai tâm nhĩ, mạch lớn ở trên
JT = dict(root=(None, (0, 0, 0)), tT=('root', (.016, .150, 0)), tP=('root', (-.034, .150, .006)), nT=('root', (.050, .150, 0)), nP=('root', (-.056, .152, .004)))
@A('timvoi', JT, tall=.285, reach=.135, azim=-14, elev=8, q=80)
def f(F):
    R0, R1, RX, MO = '#e2566a', '#b43a56', '#f79aa0', '#ffdca8'
    def thit(P, n, seed=1): c = mix(R1, R0, ss(n[:, 1]*.5+n[:, 2]*.5+nz3(P, 24, seed)*.4, -.6, .5)); c = mix(c, RX, ss(n[:, 2]*.6+n[:, 1]*.8+nz3(P, 40, seed+3)*.25, .55, 1.15)*.6); return mix(c, '#f8a8a4', ss(np.sin((P[:, 1]+P[:, 0]*.6)*420+nz3(P, 30, 5)*3), .6, 1)*.14)
    def mach(c, P, n, L):     # mạch vành: vệt mỡ vàng kem, giữa là mạch đỏ
        for pts, w in L: d = seg2(P[:, 0], P[:, 1], pts, w, w*.4); c = over(c, MO, soft(d-.0022+.0012*nz3(P, 160), .0014)*(n[:, 2] > -.1)*.85); c = over(c, '#8c2c50', soft(d+.0002, .0009)*(n[:, 2] > -.1)*.9)
        return c
    LT = [([(.030, .140), (.044, .110), (.046, .080), (.036, .045)], .0030), ([(.044, .110), (.062, .088)], .0020), ([(.046, .082), (.026, .062)], .0020)]; LP = [([(-.060, .140), (-.058, .112), (-.046, .080), (-.036, .048)], .0028), ([(-.058, .110), (-.030, .092)], .0020), ([(-.004, .150), (-.006, .110), (-.004, .070), (.004, .030)], .0034)]
    F.part('tT', field([ell((.022, .086, -.002), .058, .072, .054, (0, 0, 10)), ell((.014, .036, .002), .034, .030, .034)], k=.022), lambda P, n: mach(thit(P, n), P, n, LT), 'tT', tris=1100, voxel=.0024, density=1.2, tint=(.62, .36, .46))
    F.part('tP', field([ell((-.032, .092, .012), .052, .064, .049, (0, 0, -14)), ell((-.020, .046, .008), .032, .028, .032)], k=.022), lambda P, n: mach(thit(P, n, 6), P, n, LP), 'tP', tris=1000, voxel=.0024, density=1.2, tint=(.62, .36, .46))
    for k, x, s in (('nT', .056, 1), ('nP', -.062, -1)): F.part(k, field([ell((x, .158, 0), .034, .027, .036, (0, 0, -s*18)), ell((x+s*.016, .148, .016), .020, .017, .020)], k=.014), lambda P, n: mix(thit(P, n, 9), '#c8527c', .35+0*P[:, 0]), k, tris=480, voxel=.0024)
    vong = lambda P, n, c: mix(mix(mix_hex(c, '#5a2c50', .35), c, ss(n[:, 2]*.6+n[:, 1]*.5, -.5, .5)), '#ffffff', ss(n[:, 2]*.5+n[:, 1]*.6, .75, 1.1)*.35)
    F.part('chu', field([tube(rcurve([(.004, .140, .000), (.000, .196, .004), (.016, .236, .002), (.050, .240, -.004), (.070, .214, -.008), (.074, .188, -.012)], 5), .0205)]+[cap((x, .236, 0), (x+.004, .272, -.002), .0085) for x in (.012, .036, .058)], k=.006), lambda P, n: vong(P, n, '#f0606c'), 'root', tris=1000, voxel=.0024, density=1.1)
    F.part('phoi', field([tube(rcurve([(-.024, .134, .030), (-.012, .172, .034), (.014, .196, .030), (.044, .200, .020)], 5), .0165)], k=.004), lambda P, n: vong(P, n, '#5a8cd0'), 'root', tris=460, voxel=.0024)
    F.part('tinh', field([cap((-.054, .150, -.008), (-.050, .262, -.012), .0150, .0145)], k=.004), lambda P, n: vong(P, n, '#4a7cc4'), 'root', tris=260, voxel=.0024)
A.run()
