import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch17/src/_raw/props')
TE, CR, YE, RE = '#2f8f9c', '#fff6e0', '#ffc84a', '#ec6a58'
@P('dongho')   # đồng hồ bấm giờ lớn trên cột tre
def f():
    mat = lambda P_, n: mix('#fffaf0', '#e8f4f4', ss(P_[:, 1], .7, 1.1)); C = (0, .86, 0)
    than = sculpt('than', [([cap((0, 0, 0), (0, .70, 0), .026, .024)], '#d8b468'), ([cyl((0, 0, 0), (0, .03, 0), .10, .09)], '#8a6248'), ([cyl((0, .86, -.035), (0, .86, .020), .205, .205)], TE), ([cyl((0, 1.05, -.01), (0, 1.12, -.01), .026)], YE), ([cap((.15, 1.0, -.01), (.18, 1.035, -.01), .020)], YE)], .0085, tris_max=1500)
    def g(U, V_): a = U*2*math.pi; r = V_*.176; return np.stack([np.sin(a)*r, .86+np.cos(a)*r, np.full(len(U), .026)], 1)
    def cf(P_, n): x, y = P_[:, 0], P_[:, 1]-.86; r = np.hypot(x, y); a = (np.degrees(np.arctan2(x, y)) % 30+15) % 30-15; k = np.tile(hexrgb('#fffdf4'), (len(P_), 1)); return mix(k, '#3c80a6', ss(-np.abs(np.radians(a)*r), -.010, -.005)*(r > .128)*(r < .165))
    face = grid('mat', g, 73, 23, cf, flip=False)
    kim = sculpt('kim', [([cap((0, .86, .036), (0, .985, .036), .010, .006)], RE), ([ell((0, .86, .036), .020, .020, .012)], RE)], .0045, tris_max=320, pivot=(0, .86, .036))
    return [than, face, kim]
R0 = .405   # độ cao dây trong sa bàn
@P('saban', elev=22)   # sa bàn: đường xe cắt ngang hai mảnh rừng, xe dừng chờ
def f():
    co = lambda P_, n: mix(mix('#5cac58', '#9cd868', ss(nz3(P_, 16), -.3, .5)), '#8a6248', ss(-n[:, 1], -.4, -.1)); out = []
    base = sculpt('de', [([box((s*.315, .022, 0), .165, .022, .205, .012)], co) for s in (-1, 1)]+[([box((0, .014, 0), .16, .014, .200, .004)], '#7c8494'), ([box((0, .029, z), .010, .003, .036, .001) for z in (-.14, 0, .14)], '#fff6d8')], .0075, tris_max=1500)
    cay = [([cap((s*.36, .03, 0), (s*.36, .43, 0), .026, .019), cap((s*.36, R0, 0), (s*.392, .47, .02), .016, .010), cap((s*.36, .33, 0), (s*.425, .40, -.03), .014, .010)], lambda P_, n: mix('#8c8478', '#ece4d0', ss(n[:, 0]*.4+n[:, 2]*.7, -.6, .6))) for s in (-1, 1)]
    la = [([ell((s*.36+a, b, c), .078, .05, .068) for a, b, c in ((-.05*s, .515, -.02), (.055*s, .49, .03), (.02*s, .55, -.02), (.075*s, .42, -.05))]+[ell((s*.42, .075, q), .05, .04, .045) for q in (-.12, .11)], lambda P_, n: mix('#1f7464', '#a4e080', ss(n[:, 1]+.5*nz3(P_, 30), -.4, .9))) for s in (-1, 1)]
    out += [base, sculpt('cay', cay, .0068, tris_max=1000), sculpt('la', la, .0085, tris_max=1500)]
    xe = sculpt('xe', [([box((0, .072, -.105), .052, .024, .062, .016)], YE), ([box((0, .108, -.112), .044, .022, .038, .014)], CR), ([box((0, .108, -.074), .036, .015, .004, .002), box((.044, .108, -.112), .003, .014, .026, .002), box((-.044, .108, -.112), .003, .014, .026, .002)], '#5aa8c8'), ([cyl((s*.040, .046, z), (s*.058, .046, z), .021) for s in (-1, 1) for z in (-.145, -.066)], '#3c4458'), ([ball((s*.030, .074, -.042), .009) for s in (-1, 1)], '#fffbe0')], .0046, tris_max=1500)
    return out+[xe]
@P('day', elev=30)   # một đoạn thang dây thừng dài .24, gốc ở giữa
def f():
    d = lambda P_, n: mix('#d8a860', '#fff0c4', ss(n[:, 1]+.4*np.sin(P_[:, 0]*260+P_[:, 2]*60), -.5, .9)); return sculpt('day', [([cap((-.118, 0, z), (.118, 0, z), .0072) for z in (-.024, .024)], d), ([cap((x, 0, -.026), (x, 0, .026), .0056) for x in (-.09, -.03, .03, .09)], '#c88a4c'), ([ball((s*.116, 0, z), .0098) for s in (-1, 1) for z in (-.024, .024)], RE)], .0038, tris_max=900)
def so(k):   # thẻ số tròn cắm trên cọc
    net = {1: [(-.022, .030), (.006, .052), (.006, -.050)], 2: [(-.032, .026), (-.018, .048), (.012, .050), (.030, .028), (.018, .002), (-.034, -.048), (.036, -.048)], 3: [(-.030, .044), (.002, .052), (.028, .032), (.018, .008), (-.006, .002), (.024, -.008), (.032, -.030), (.006, -.052), (-.032, -.042)]}[k]
    return sculpt('so', [([cyl((0, 0, -.010), (0, 0, .010), .098, .098)], '#fff6e0'), ([ring((0, 0, .004), .096, .012, 'z')], RE), ([tube([(x, y, .014) for x, y in net], .0125)], '#246f86'), ([cap((0, -.19, 0), (0, -.09, 0), .010)], '#d8b468')], .0058, tris_max=900)
for k_ in (1, 2, 3): P(f'so{k_}', elev=6, azim=-10)(lambda k_=k_: so(k_))
P.run()
