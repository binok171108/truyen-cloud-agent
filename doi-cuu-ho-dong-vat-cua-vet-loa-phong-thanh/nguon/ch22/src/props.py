import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch22/src/_raw/props')
# ── mảnh lông khổng lồ cắt đứng (nhỏ hơn 5 lần): da y 0..,05 · rừng lông tơ tới ,165 · vài sợi dài tới ,215. Sáu ô s1..s6 (tơi) và k1..k6 (bết), mỗi ô rộng ,06
R = random.Random(22); XS = [-.15+.06*i for i in range(6)]; Y0 = .048
def soi(o, tip, r, bend, c0, c1, nv=4, nu=4, rt=.16):   # một sợi lông thon, cong nhẹ
    o, tip = np.array(o, float), np.array(tip, float); b = np.array(bend, float)
    def g(U, V_): a = U*2*math.pi+.6; q = o+(tip-o)*V_[:, None]+b*np.sin(V_*math.pi)[:, None]; w = r*(1-V_*(1-rt))*(1+.25*np.sin(V_*math.pi)); return np.stack([q[:, 0]+np.cos(a)*w, q[:, 1], q[:, 2]-np.sin(a)*w], 1)
    return grid('soi', g, nu, nv, lambda P_, n: mix(c0, c1, ss((P_[:, 1]-o[1])/(tip[1]-o[1]), .05, 1.0)), jitter=.01)
@P('longda', elev=16, azim=-14)
def f():
    def cda(P_, n): return mix(mix('#e88c80', '#ffc4b0', ss(P_[:, 1]+.004*np.sin(P_[:, 0]*90), .006, .046)), '#c86c70', ss(-P_[:, 1], -.010, -.002))
    da = sculpt('da', [([box((0, .024, 0), .186, .024, .060, .012)], cda), ([ell((x, .018, .058), .016, .007, .005) for x in (-.13, -.05, .04, .12)], '#ffdcb8')], .0062, tris_max=520, pivot=(0, 0, 0))
    nen = sculpt('nen', [([box((0, .100, -.018), .176, .054, .024, .012)], lambda P_, n: mix('#4a2c28', '#8a5a3c', ss(P_[:, 1], .06, .135)))], .0066, tris_max=200, pivot=(0, .05, 0)); out = [da, nen]
    for i, x0 in enumerate(XS):
        q = []
        for a in range(6):
            for b in range(3): x = x0+(a-2.5)*.0100+R.uniform(-.0015, .0015); z = -.006+b*.024+R.uniform(-.003, .003); h = R.uniform(.105, .122)-.006*b; q.append(soi((x, Y0-.004, z), (x+R.uniform(-.006, .008), Y0+h, z+.004), .0062, (R.uniform(-.004, .004), 0, 0), '#5c3628', '#c89058' if (a+b) % 2 else '#b07848'))
        for c in range(3): x = x0+(c-1)*.020+R.uniform(-.004, .004); q.append(soi((x, Y0-.004, .030+.014*(c % 2)), (x+.016+R.uniform(-.004, .006), Y0+R.uniform(.150, .172), .036), .0052, (-.007, 0, 0), '#7a4c30', '#ffe2a4', 5, 5, .12))
        out.append(fuse(f's{i+1}', q, (x0, Y0, 0)))
    return out
@P('longban', elev=16, azim=-14)
def f():
    out = []
    for i, x0 in enumerate(XS):
        q = []; t = np.array([x0+.012*(-1)**i, Y0+.074+.008*(i % 3), .030])
        for a in range(5):
            for b in range(3): x = x0+(a-2)*.0115; z = -.004+b*.022; q.append(soi((x, Y0-.004, z), t+np.array([(a-2)*.0022, R.uniform(-.004, .006), (b-1)*.003]), .0066, ((a-2)*.003, 0, (b-1)*.003), '#3c2826', '#6c5046', 4, 4, .45))
        q.append(sculpt('ban', [([ell(tuple(t+np.array(d)), *s) for d, s in (((0, .001, 0), (.013, .008, .012)), ((.006, -.012, .008), (.010, .007, .007)), ((-.008, -.010, .008), (.008, .006, .006)))], lambda P_, n: mix('#453c4a', '#8c8494', ss(n[:, 1]+n[:, 2]*.4, .3, 1.2)))], .0038, tris_max=130))
        out.append(fuse(f'k{i+1}', q, (x0, Y0, 0)))
    return out
@P('khi', elev=12, azim=-10)   # bọt khí b1..b6 kẹt giữa lông, giọt nước g1..g6 (gốc: sát da; chải xong thì bị đẩy lên trên ngọn)
def f():
    out = []
    cb = lambda P_, n: mix(mix('#9cd4ec', '#f4fdff', ss(n[:, 1]+n[:, 2]*.5, -.5, .8)), '#ffffff', ss(n[:, 1]-n[:, 0]*.5, .8, 1.1)); cg = lambda P_, n: mix(mix('#1f78c0', '#5cc0f0', ss(n[:, 1]+n[:, 2]*.3, -.6, .8)), '#ffffff', ss(n[:, 1]*.8-n[:, 0]*.6+n[:, 2]*.4, .98, 1.12))
    for i, x0 in enumerate(XS):
        q = [ball((x0+R.uniform(-.026, .026), Y0+.012+.013*k+R.uniform(-.003, .003), .052+R.uniform(0, .008)), R.uniform(.0045, .0082)) for k in range(7)]; out.append(sculpt(f'b{i+1}', [(q, cb)], .0024, tris_max=330, pivot=(x0, Y0+.05, .05)))
        out.append(sculpt(f'g{i+1}', [([ball((x0-.008, Y0+.022, .066), .0125), cap((x0-.008, Y0+.026, .066), (x0-.008, Y0+.046, .066), .0088, .0014)], cg)], .0024, tris_max=240, pivot=(x0-.008, Y0+.022, .066)))
    return out
@P('taychai', elev=14, azim=-20)   # bàn tay rái cá khổng lồ, ngón như chiếc lược
def f():
    lo = lambda P_, n: mix(mix('#5c3a2c', '#a87850', ss(nz3(P_*np.array([1, .35, 1]), 90)+.3*n[:, 1], -.2, .9)), '#4a2e2a', ss(-n[:, 1], .3, 1)*.4)
    return sculpt('tay', [([cap((.045, .16, -.01), (.012, .07, 0), .036, .031)], lo), ([ell((0, .036, .004), .036, .032, .028)], lambda P_, n: mix('#6a4a40', '#9a7468', ss(n[:, 2], .2, .9))), ([cap((x, .022, .010), (x*1.12, -.006, .012), .0115, .0075) for x in (-.026, -.009, .009, .026)], '#7c5a50'), ([cap((x*1.12, -.006, .013), (x*1.14, -.024, .015), .0042, .0014) for x in (-.026, -.009, .009, .026)], '#fff0d4')], .0042, tris_max=1500, pivot=(0, 0, 0))
@P('dasoi')   # hòn đá và con sò cất trong túi da dưới nách
def f(): return [sculpt('da', [([ell((0, .030, 0), .042, .029, .034, (0, 20, 8))], speck('#8c9cb0', '#c8d4e0') if 0 else (lambda P_, n: mix(mix('#7488a4', '#b4c4d8', ss(n[:, 1]+.4*nz3(P_, 40), -.3, .8)), '#eef4fa', ss(-np.abs(P_[:, 1]-.034-.2*P_[:, 0]), -.0035, -.0012)*.8)))], .0036, tris_max=600, pivot=(0, .03, 0)), sculpt('so', [([ell((.085, .022, .010), .032, .020, .028, (0, 0, 6))], lambda P_, n: mix('#b8708c', '#ffe0d0', ss(np.sin(np.hypot(P_[:, 0]-.062, P_[:, 2]-.010)*520), -.3, .6))), ([ring((.085, .022, .010), .030, .0022, 'y')], '#7c4a68')], .0032, tris_max=600, pivot=(.085, .022, .01))]
@P('go', elev=20)   # khúc gỗ trôi
def f():
    def c(P_, n): e = ss(np.abs(n[:, 0]), .75, .9); r = np.hypot(P_[:, 1]-.03, P_[:, 2]); return mix(mix(mix('#8c7c78', '#d8c4ac', ss(np.sin(P_[:, 1]*330+P_[:, 2]*260+2*nz3(P_*np.array([.2, 1, 1]), 30)), -.6, .8)), '#fff0d8', ss(n[:, 1], .5, 1)*.35), mix('#f0d4a8', '#c89c70', ss(np.sin(r*620), 0, .7)), e)
    return sculpt('go', [([cap((-.15, .028, 0), (.15, .032, 0), .032, .029), cap((.05, .045, 0), (.085, .092, .012), .013, .009), cap((-.07, .045, 0), (-.095, .075, -.012), .011, .008)], c)], .0052, tris_max=1100, pivot=(0, .03, 0))
@P('dong', elev=60)   # mũi tên dòng nước nằm trên mặt nước
def f():
    c = lambda P_, n: mix('#3c94c8', '#f0fcff', ss(n[:, 1], .2, .9)); out = []
    for i in range(3): x = -.13+.13*i; out.append(sculpt(f'm{i+1}', [([cap((x-.030, .006, -.045), (x+.020, .006, 0), .0085), cap((x+.020, .006, 0), (x-.030, .006, .045), .0085)], c)], .0036, tris_max=420, pivot=(x, .006, 0)))
    return out
@P('song', elev=14)   # con sóng thấp có bọt trắng trên lưng
def f():
    c = lambda P_, n: mix(mix('#3f8cae', '#86c6d6', ss(P_[:, 1], .012, .044)), '#f4ffff', ss(-np.abs(P_[:, 2]-.012*np.sin(P_[:, 0]*24)-.012), -.010, -.004)*ss(nz3(P_, 26, 4), -.25, .25)*ss(P_[:, 1], .026, .036))
    return sculpt('song', [([ell((0, .0, 0), .26, .046, .075), ell((-.05, .006, .010), .15, .046, .05), ell((.10, .002, -.008), .12, .046, .045)], c)], .0075, tris_max=1100)
def la(o, d, L, w, lift): o = np.array(o, float); d = np.array(d, float); d /= np.linalg.norm(d); n = 5; return [ell(tuple(o+d*L*(k+.5)/n+np.array([0, lift*math.sin((k+.5)/n*2.6), 0])), L/n*.85, w*(.30+.85*math.sin(math.pi*(k+.9)/(n+1.0))), .0042, (0, math.degrees(math.atan2(-d[2], d[0])), math.degrees(math.asin(np.clip(d[1]+lift*2.0*math.cos((k+.5)/n*2.6), -1, 1))))) for k in range(n)]
CL = lambda P_, n: mix(mix('#66702c', '#d8b444', ss(nz3(P_, 26)+n[:, 1]*.4, -.5, .9)), '#f8e08c', ss(np.sin(P_[:, 0]*230+P_[:, 1]*60), .6, 1)*.35)
@P('caytao', elev=6, azim=-10)   # cây tảo bẹ lớn dần: chan (rễ bám trên đá), d1..d6 (mỗi đoạn hai lá, mỗi lá một phao tròn)
def f():
    r = random.Random(5); pt = lambda y: np.array([.022*math.sin(y*11), y, .010*math.cos(y*9)])
    out = [sculpt('chan', [([ell((0, .012, 0), .105, .030, .065), ell((-.05, .010, .02), .06, .032, .045)], lambda P_, n: mix('#5c6c90', '#a8b8cc', ss(n[:, 1]+.4*nz3(P_, 30), -.3, .8))), ([cap((0, .075, 0), (math.cos(a)*.052, .036-.004*(k % 2), math.sin(a)*.042), .0095, .0060) for k, a in enumerate(np.linspace(0, 6.28, 10)[:-1])]+[cap(tuple(np.array([0, .06, 0])), tuple(pt(.095)), .017, .010)], lambda P_, n: mix('#7c6428', '#d0a848', ss(n[:, 1]+n[:, 2]*.5, -.3, .9)))], .0056, tris_max=1100, pivot=(0, .06, 0))]
    for i in range(6):
        y0, y1 = .085+.076*i, .085+.076*(i+1); s = [([cap(tuple(pt(y0)), tuple(pt(y1)), .0082, .0074)], '#a08434')]; ph, lb = [], []
        for k, sg in enumerate((1, -1)): yy = y0+.020+.036*k; o = pt(yy); e = o+np.array([sg*.024, .012, .006]); ph += [cap(tuple(o), tuple(e), .0040, .0050), ball(tuple(e+np.array([sg*.006, .003, 0])), .0128)]; lb += la(e+np.array([sg*.014, .004, 0]), (sg, .15+r.uniform(-.1, .15), .22), .098+r.uniform(-.006, .012), .0155, .016)
        s += [(ph, lambda P_, n: mix('#c08c28', '#ffe898', ss(n[:, 1]+n[:, 2]*.4, -.3, .9))), (lb, CL)]; out.append(sculpt(f'd{i+1}', s, .0044, tris_max=560, pivot=tuple(pt(y0))))
    return out
@P('cacam')   # cá cam ga-ri-ban-đi, nhìn dọc +x
def f():
    o = lambda P_, n: mix('#f0641c', '#ffb03c', ss(n[:, 1]+n[:, 2]*.2, -.4, .9)); return sculpt('cacam', [([ell((0, .06, 0), .060, .038, .017)], o), ([ell((-.072, .076, 0), .024, .013, .005, (0, 0, -36)), ell((-.072, .044, 0), .024, .013, .005, (0, 0, 36)), ell((-.005, .098, 0), .036, .012, .004), ell((-.010, .024, 0), .024, .012, .004)], '#ff8a2c'), ([ball((.036, .068, s*.0135), .0068) for s in (-1, 1)], '#2a2030')], .0036, tris_max=420)
P.run()
