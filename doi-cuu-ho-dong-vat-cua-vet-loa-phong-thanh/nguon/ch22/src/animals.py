import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
import beast
_sn = beast.snapshot
def _views(p, o, **k): _sn(p, o, **k); [_sn(p.replace('_shots/', '_shots/v_').replace('.png', f'_{i}.png'), o, size=460, elev=e, azim=z) for i, (e, z) in enumerate(((16, -90), (18, -55), (10, 0), (70, 0)))]
if 'VIEWS' in __import__('os').environ: beast.snapshot = _views
A = Beasts('/home/user/book/ch22')
# Rái cá biển (Enhydra lutris) nằm NGỬA trên mặt nước: đầu hướng +x, bụng lên trời, mặt nước ngang y = .055.
# Đầu to tròn màu kem, mõm phồng, ria trắng dài, mũi đen hình thoi rộng, tai bé tí ở thấp; tay ngắn như găng; chân sau to có màng như vây; đuôi ngắn dẹt.
HS = 1.26
CX, CY, TH = .145, .102, math.radians(143)            # tâm đầu, hướng mặt nhìn (chếch lên trời và về phía chân)
FX, FY, UX, UY = math.cos(TH), math.sin(TH), math.sin(TH), -math.cos(TH)
def L(P): P = np.asarray(P, float); d = P-np.array([CX, CY, 0]); return np.stack([d[:, 0]*FX+d[:, 1]*FY, d[:, 0]*UX+d[:, 1]*UY, -d[:, 2]], 1)/HS
def Ln(n): return np.stack([n[:, 0]*FX+n[:, 1]*FY, n[:, 0]*UX+n[:, 1]*UY, -n[:, 2]], 1)
def W_(a, b, c): a, b, c = a*HS, b*HS, c*HS; return (CX+a*FX+b*UX, CY+a*FY+b*UY, -c)
class Dau:   # khung riêng của đầu: mặt nhìn +x, đỉnh đầu +y
    def __init__(s, F): s.F = F
    def part(s, name, f, col, bone, **k):
        c = col if isinstance(col, str) else (lambda P, n: col(L(P), Ln(n))); s.F.part(name, lambda P: f(L(P))*HS, c, bone, **k)
MI = (.0300, .0105, .0205)
J = dict(root=(None, (0, 0, 0)), than=('root', (0, .054, 0)), dau=('than', (.098, .070, 0)), miA=('dau', W_(*MI[:2], -MI[2])), miB=('dau', W_(*MI)), tayA=('than', (.062, .072, .037)), tayB=('than', (.062, .072, -.037)), chanA=('than', (-.098, .050, .027)), chanB=('than', (-.098, .050, -.027)), duoi=('than', (-.118, .040, 0)), tao1=('than', (-.052, .054, 0)), tao2=('than', (-.012, .054, 0)), tao3=('than', (.026, .054, 0)))
def rai(F, pal, big=1.0, kelp=True, T=1.0):
    NAU, SANG, TOI, KEM, KEM2, BAN = pal
    def xu(a=.0016, f=92, q=(.42, 1, 1)): q = np.array(q); return lambda P: a*(ss(nz3(P*q, f, 3), -.4, .6)-.45)
    def longg(flow=(.28, 1, 1), sd=2):   # lông ướt chụm thành lọn: sáng tối dọc thân
        q = np.array(flow)
        def c(P, n): a = nz3(P*q, 170, sd, 2); b = nz3(P*q, 430, sd+5); k = mix(NAU, SANG, ss(a+.5*b+.35*n[:, 1], .05, 1.0)*.85); k = mix(k, TOI, ss(-a+.3*b, .15, .9)*.7); return shade(k, n, '#3c2a34', .25)
        return c
    fl = longg()
    prT = [ell((-.018, .053, 0), .098, .046, .053), ell((.058, .060, 0), .052, .043, .048), ell((-.092, .050, 0), .040, .036, .042)]; tf = field(prT, k=.024, disp=xu())
    def than(P, n): c = fl(P, n); return mix(c, KEM, ss(P[:, 0]+.35*(P[:, 1]-.06)+.008*nz3(P, 70, 4), .058, .098)*.85)
    F.part('than', tf, than, 'than', tris=int(1300*T), voxel=.0023, tint=(.60, .50, .56), density=1.1)
    F.part('co', field([cap((.076, .066, 0), (.122, .086, 0), .039, .036)], disp=xu(.0014)), lambda P, n: mix(than(P, n), KEM, ss(P[:, 0]+.004*nz3(P, 80), .080, .105)), None, tris=int(420*T), voxel=.0023, weights=blend('than', 'dau', 0, .080, .108))
    # ── đầu
    D = Dau(F); g = big
    hd = field([ell((-.002, .001, 0), .0400*g, .0385*g, .0430*g), ell((.010, -.013, .019), .0265*g, .0235*g, .0240*g), ell((.010, -.013, -.019), .0265*g, .0235*g, .0240*g), ell((.031, -.008, 0), .0150, .0125, .0185)], k=.014); fd = longg((1, .5, 1), 7)
    def dau(P, n):
        k = mix(KEM, KEM2, ss(nz3(P*np.array([.5, 1, 1]), 230, 3), -.1, .9)); k = over(k, fd(P, n), ss(-P[:, 0]+.6*P[:, 1]+.005*nz3(P, 90), .018, .040)*.80)
        d = np.hypot((P[:, 1]-.0100)*1.0, np.abs(P[:, 2])-.0205); k = over(k, SANG, ss(-d, -.0165, -.0080)*(P[:, 0] > 0)*.42)          # quầng nâu nhạt quanh mắt
        m = np.hypot((P[:, 1]+.0105), np.abs(P[:, 2])-.0245); return over(k, '#f2a08c', ss(-m, -.0110, -.003)*(P[:, 0] > .01)*.34)      # má hồng
    D.part('dau', lambda P: hd(P)-.0012*(ss(nz3(P*np.array([.5, 1, 1]), 120, 6), -.4, .7)-.4)*ss(.022-P[:, 0], -.004, .02), dau, 'dau', tris=int(1500*T), voxel=.0018, density=1.9, tint=(.72, .56, .54))
    def mom(P, n): k = mix(KEM2, KEM, ss(-n[:, 1], .1, 1)*.6); dt = ss(-np.abs(((P[:, 1]+.030)/.0042) % 1-.5), -.20, -.08)*ss(-np.abs(((np.abs(P[:, 2])-.006)/.0045) % 1-.5), -.20, -.08)*(np.abs(P[:, 2]) > .0095)*(P[:, 1] < -.0045)*(P[:, 1] > -.0165); k = over(k, '#8a6450', dt*.8); mo = seg2(np.abs(P[:, 2]), P[:, 1], [(0, -.0070), (.0004, -.0120), (.0050, -.0178), (.0110, -.0178), (.0160, -.0135)], .00085); return over(k, '#5a3430', soft(mo, .0005)*(P[:, 0] > .02))
    D.part('mom', field([ell((.0375, -.0095, .0092), .0135, .0110, .0118), ell((.0375, -.0095, -.0092), .0135, .0110, .0118), ell((.0290, -.0205, 0), .0115, .0080, .0115)], k=.0042), mom, 'dau', tris=int(620*T), voxel=.0013, density=2.4, tint=(.74, .58, .56))
    D.part('mui', field([ell((.0490, .0008, 0), .0050, .0056, .0102), ell((.0490, -.0032, 0), .0044, .0044, .0050)], k=.003), lambda P, n: mix('#2a1c24', '#a08088', ss(n[:, 1]*.8+n[:, 0]*.35, .72, 1.05)*.8), 'dau', tris=200, voxel=.0011, density=1.4, cull=False, occl=False)
    for s in (1, -1):
        c = np.array([MI[0], MI[1], s*MI[2]]); r = .0078; ax = np.array([.86, .10, s*.50]); ax /= np.linalg.norm(ax); up = np.array([0, 1., 0])-ax*ax[1]; up /= np.linalg.norm(up); rt = np.cross(up, ax)
        def mat(P, n, c=c, ax=ax, up=up, rt=rt): u = (P-c)/r; x, y = u@rt, u@up; d = np.hypot(x, y); k = np.tile(hexrgb('#1c1218'), (len(P), 1)); k = over(k, '#5a3824', ss(-np.hypot(x, y+.35), -.66, -.42)*.75); k = over(k, '#120c12', ss(-d, -.50, -.40)); k = over(k, '#ffffff', ss(-np.hypot(x-.24, y-.36), -.30, -.22)); return over(k, '#ffffff', ss(-np.hypot(x+.30, y+.30), -.14, -.08)*.9)
        D.part('mat', field([ell(tuple(c), r, r, r)]), mat, 'dau', tris=230, voxel=.0011, density=2.2, cull=False, occl=False)
        cu = lambda P, n, c=c, up=up, rt=rt: (lambda x, y: over(mix(KEM, SANG, np.full(len(P), .30)), '#3a2024', ss(-np.abs(y+.40-.36*x*x), -.20, -.11)*ss(-np.abs(x), -.86, -.74)*(P[:, 0] > c[0])))(((P-c)/r)@rt, ((P-c)/r)@up)   # mí khép: vệt cong cười
        D.part('mi', field([ell(tuple(c+ax*.0003), r*1.13, r*1.10, r*1.13)]), cu, 'miB' if s > 0 else 'miA', tris=190, voxel=.0011, density=1.8, cull=False, occl=False)
        D.part('tai', field([ell((-.007, .0215, s*.0400*g), .0060, .0085, .0068, (s*-24, 0, 0))], carve=[ell((-.0015, .0225, s*.0425*g), .0040, .0052, .0040)], kc=.0015), lambda P, n: mix(SANG, NAU, ss(-n[:, 0], -.2, .6)), 'dau', tris=130, voxel=.0012, cull=False)
        ria = []
        for k, (a, ln) in enumerate(((16, .032), (4, .037), (-9, .037), (-22, .033), (-36, .026))): t = math.radians(a); ria += lock([(.0405, -.0085+.0040*math.sin(t), s*.0175), (.0440, -.0100+ln*.45*math.sin(t), s*(.0175+ln*.52)), (.0385, -.0125+ln*.95*math.sin(t)-.004, s*(.0175+ln*.96))], .00085, .00045, 3)
        D.part('ria', field(ria), '#fffaf0', 'dau', tris=int(330*T), voxel=.00078, density=.5, cull=False, occl=False, ao=0.0)
        # ── tay ngắn như găng, gập trên ngực; đệm hồng xám
        q = 'A' if s > 0 else 'B'; sh, el, pa = np.array([.062, .074, s*.037]), np.array([.036, .099, s*.041]), np.array([.060, .118, s*.0225])
        F.part('tay', field([ell(tuple(sh), .019, .017, .015), cap(tuple(sh), tuple(el), .0150, .0125), cap(tuple(el), tuple(pa*.75+el*.25), .0125, .0112)], k=.008, disp=xu(.0012, 110)), longg((.6, .6, 1), 11), 'tay'+q, tris=int(420*T), voxel=.0017, density=1.1)
        d = pa-el; d /= np.linalg.norm(d); zz = np.array([0, 0, 1.]); 
        def ban(P, n, pa=pa, d=d): t = (P-pa)@d; w = P[:, 2]-pa[2]; k = mix(TOI, BAN, ss(-n[:, 0]*.55+n[:, 1]*.5, .15, .7)); return over(k, TOI, ss(-np.abs(np.abs(w)-.0036), -.0010, -.0003)*ss(t, .002, .005)*.8)
        F.part('ban', field([ell(tuple(pa), .0128, .0120, .0120), *[ell(tuple(pa+d*.0095+zz*w), .0052, .0052, .0046) for w in (-.0066, 0, .0066)]], k=.0035), ban, 'tay'+q, tris=int(300*T), voxel=.0013, density=1.3)
        # ── chân sau: vây có màng, giơ khỏi mặt nước
        h = np.array([-.098, .050, s*.027]); an = np.array([-.124, .066, s*.037]); tp = np.array([-.150, .112, s*.050]); fd_ = tp-an; Lf = np.linalg.norm(fd_); fd_ /= Lf; nr = np.array([-.80, -.45, s*.12]); nr -= fd_*(nr@fd_); nr /= np.linalg.norm(nr); sd = np.cross(fd_, nr)
        def vay(P, an=an, fd_=fd_, nr=nr, sd=sd):   # bản vây xòe, mép gợn theo năm ngón, ngón ngoài dài nhất
            u = P-an; t, w, h_ = u@fd_, u@sd, u@nr; tt = np.clip(t/Lf, 0, 1); hw = .0105+.0165*tt**.8; e = Lf*(1.0+.10*np.sign(1)*w/.027*s*0)+.0035*np.cos(w/hw*math.pi*2.5)-.010*(w/.027)**2; return np.maximum(np.maximum(np.abs(h_)-.0030-.0014*np.cos(w/np.maximum(hw, 1e-4)*math.pi*2)*(1-tt*.5), np.abs(w)-hw), np.maximum(t-e, -.006-t))*.8
        def cv(P, n, an=an, fd_=fd_, nr=nr, sd=sd): u = P-an; t, w = u@fd_, u@sd; tt = np.clip(t/Lf, 0, 1); hw = .0105+.0165*tt**.8; k = mix(TOI, BAN, ss(n@nr, -.1, .7)*.75); return over(k, TOI, ss(-np.abs(np.sin(w/hw*math.pi*1.25)), -.35, -.05)*.0+ss(np.abs(((w/hw+1)*2.5) % 1-.5), .36, .48)*ss(tt, .2, .5)*.55)
        F.part('dui', field([ell(tuple(h), .026, .022, .020), cap(tuple(h), tuple(an+fd_*.004), .018, .0105)], k=.010, disp=xu(.0012, 100)), fl, 'chan'+q, tris=int(320*T), voxel=.0020, density=.9)
        F.part('vay', vay, cv, 'chan'+q, tris=int(420*T), voxel=.0016, box=((-.185, .045, min(s*.005, s*.095)), (-.095, .135, max(s*.005, s*.095))), cull=False, density=1.2)
    F.part('duoi', field([ell((-.150, .039, 0), .044, .0095, .0170), ell((-.118, .043, 0), .022, .016, .020)], k=.014, disp=xu(.0012)), fl, 'duoi', tris=int(300*T), voxel=.0021, density=.8)
    if not kelp: return
    # ── tảo bẹ quấn quanh bụng: ba vòng lá mép gợn, có phao tròn
    base = field(prT, k=.024)
    for i, (x0, sl) in enumerate(((-.052, .010), (-.012, -.012), (.026, .009))):
        def lat(P, x0=x0): b = P-np.array([x0, .054, 0]); return np.arctan2(b[:, 2], b[:, 1])
        def vong(P, x0=x0, sl=sl): a = lat(P); x = P[:, 0]-x0-sl*np.sin(a+.6); d = base(P); w = .0115+.0022*np.sin(a*9+x0*300); return np.maximum(np.abs(d-.0050-.0012*np.sin(a*9))-.0015, np.abs(x)-w)*.8
        def cl(P, n, x0=x0, sl=sl): a = lat(P); x = (P[:, 0]-x0-sl*np.sin(a+.6))/.0115; k = mix('#74682a', '#c49c38', ss(nz3(P, 60, 5)+n[:, 1]*.5, -.4, .9)); k = over(k, '#f0d878', ss(-np.abs(x), -.14, -.03)*.8); return over(k, '#6c6424', ss(np.abs(((a*5+np.abs(x)*.5) % 1)-.5), .40, .49)*.55)
        F.part('tao', vong, cl, f'tao{i+1}', tris=int(560*T), voxel=.0020, box=((x0-.032, -.008, -.068), (x0+.032, .118, .068)), cull=False, occl=False, density=.9)
        F.part('phao', field([p for a in (.55-.5*i, -.9+.3*i) for p in (ell((x0+sl*math.sin(a+.6), .054+.060*math.cos(a), .067*math.sin(a)), .0092, .0092, .0092), cap((x0+sl*math.sin(a+.6), .054+.060*math.cos(a), .067*math.sin(a)), (x0+.018, .054+.055*math.cos(a+.2), .062*math.sin(a+.2)), .004, .0022))], k=.003), lambda P, n: mix('#b8902c', '#ffe48c', ss(n[:, 1]+n[:, 0]*.3, -.3, .9)), f'tao{i+1}', tris=int(170*T), voxel=.0015, cull=False, occl=False)
LON = ('#7a4e36', '#b07c52', '#4a2e2a', '#f0dcb4', '#fff4da', '#a88878')
CON = ('#c89868', '#ecc890', '#93643f', '#fae6bc', '#fffae8', '#b8938a')
@A('raica', J, tall=.17, reach=.225, elev=18, azim=-60)
def f(F): rai(F, LON)
@A('raicon', J, tall=.17, reach=.225, tex=512, elev=18, azim=-60)
def f(F): rai(F, CON, 1.10, True, .62)
A.run()
