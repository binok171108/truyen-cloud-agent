import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch23/src/_raw/props')
TE, CR, YE, RE, BL = '#2f8f9c', '#fff6e0', '#ffc84a', '#ec6a58', '#3c80a6'
TRE = lambda P_, n: mix(mix('#c89a50', '#f0d488', ss(n[:, 1]+n[:, 2]*.4, -.6, .8)), '#9a7038', ss(np.sin(P_[:, 0]*46+P_[:, 1]*46), .90, .99)*.6)
def so(k):   # thẻ số tròn cắm trên cọc tre
    net = {1: [(-.022, .030), (.006, .052), (.006, -.050)], 2: [(-.032, .026), (-.018, .048), (.012, .050), (.030, .028), (.018, .002), (-.034, -.048), (.036, -.048)], 3: [(-.030, .044), (.002, .052), (.028, .032), (.018, .008), (-.006, .002), (.024, -.008), (.032, -.030), (.006, -.052), (-.032, -.042)]}[k]
    return sculpt('so', [([cyl((0, 0, -.010), (0, 0, .010), .098, .098)], CR), ([ring((0, 0, .004), .096, .012, 'z')], YE), ([tube([(x, y, .014) for x, y in net], .0125)], '#c8362c'), ([cap((0, -.19, 0), (0, -.09, 0), .010)], '#d8b468')], .0058, tris_max=900)
for k_ in (1, 2, 3): P(f'so{k_}', elev=6, azim=-10)(lambda k_=k_: so(k_))
def con(nm, c0, c1, c2, mat, nut):   # chuồn chuồn con dưới nước: mập, mắt to, mầm cánh, sáu chân
    s = [([ell((-.030, .036, 0), .062, .022, .027), ell((.036, .038, 0), .026, .022, .023), ell((-.085, .034, 0), .022, .014, .016)], lambda P_, n: mix(mix(c0, c1, ss(n[:, 1]+.4*nz3(P_, 60), -.5, .8)), c2, ss(np.sin(P_[:, 0]*240), .55, .95)*(P_[:, 0] < .012)*.7)),
         ([ell((.072, .042, 0), .020, .016, .023)], c1), ([ball((.078, .048, d*.020), .0125) for d in (-1, 1)], mat), ([ell((.002, .056, d*.013), .026, .006, .009, (0, d*8, 8)) for d in (-1, 1)], c2), ([cap((-.104, .034, d*.004), (-.128, .034, d*.012), .005, .0022) for d in (-1, 0, 1)], c2)]
    lg = [];  [lg.extend([cap((x, .032, d*.018), (x+dx*.6, .040, d*.050), .0052, .0042), cap((x+dx*.6, .040, d*.050), (x+dx, .003, d*.074), .0042, .0026)]) for d in (-1, 1) for x, dx in ((.050, .034), (.030, .004), (.010, -.034))]; s.append((lg, c2))
    if nut: s.append(([ell((.030, .060, 0), .034, .004, .0060)], '#6a4a34'))
    return sculpt(nm, s, .0036, tris_max=2400)
P('aut', elev=34, azim=-34)(lambda: con('aut', '#6a7a3c', '#b4b860', '#5c5a34', '#2a2420', False))
P('vo', elev=34, azim=-34)(lambda: con('vo', '#d8b880', '#fff0c8', '#c8a068', '#e8d0a0', True))
@P('lq', elev=8, azim=0)   # năm con lăng quăng, mỗi con một nút
def f():
    out = []
    for i, (x, y, z, a) in enumerate(((0, 0, 0, 30), (.13, .05, .02, -40), (.24, -.03, -.02, 20), (.08, -.10, .03, -20), (.20, -.14, .0, 50))):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); T = lambda u, v: (x+u*c-v*s, y+u*s+v*c, z); out.append(sculpt(f'l{i+1}', [([ball(T(0, .030), .0105), ball(T(.002, .016), .0085)], '#6a5a4c'), ([tube([T(.002, .010), T(.008, -.008), T(.004, -.026), T(-.006, -.040)], .0058)], '#a8947c'), ([cap(T(-.006, -.040), T(-.016, -.050), .003), cap(T(-.006, -.040), T(.004, -.052), .003)], '#6a5a4c')], .0030, tris_max=260, pivot=T(0, 0)))
    return out
# ── đồ đọng nước: gốc ở đáy, miệng ở trên; nút nuoc là mặt nước có vài con lăng quăng
nuoc = lambda y, r: grid('nuoc', lambda U, V_: np.stack([np.cos(U*2*math.pi)*r*V_, np.full(len(U), y), np.sin(U*2*math.pi)*r*V_], 1), 28, 7, lambda P_, n: mix(mix('#5cb0cc', '#c4eef6', ss(np.sin(P_[:, 0]*90+P_[:, 2]*50), .2, 1)), '#4a3c34', ss(np.sin(P_[:, 0]*170)*np.sin(P_[:, 2]*150+1), .86, .95)*.8), flip=True)
@P('lon', elev=30)
def f(): return [sculpt('lon', [(lathe([(0, 0), (.070, 0), (.074, .006), (.070, .012), (.070, .148), (.075, .156), (.066, .158), (.063, .146), (.063, .020), (0, .018)]), lambda P_, n: mix(mix('#9fb4c4', '#f0f8fc', ss(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*3+1), -.3, .9)), '#e8604c', ((P_[:, 1] > .045) & (P_[:, 1] < .112) & (np.hypot(P_[:, 0], P_[:, 2]) > .067))*1.0))], .0052, tris_max=1300), nuoc(.128, .063)]
@P('chau', elev=30)
def f(): return [sculpt('chau', [(lathe([(0, 0), (.100, 0), (.135, .075), (.152, .078), (.152, .088), (.126, .088), (.092, .014), (0, .014)]), lambda P_, n: mix('#2f7fb0', '#7cc4ec', ss(n[:, 1]+n[:, 2]*.5, -.6, .9)))], .0062, tris_max=1400), nuoc(.066, .115)]
@P('gao', elev=30)   # gáo dừa
def f(): return [sculpt('gao', [(lathe(curve([(0, 0), (.045, .004), (.085, .035), (.098, .080), (.092, .106), (.080, .106), (.084, .080), (.072, .042), (.038, .016), (0, .013)], 3)), lambda P_, n: mix(mix('#6a4030', '#b07848', ss(nz3(P_*np.array([1, 3, 1]), 26), -.4, .6)), '#fff0d0', ((np.hypot(P_[:, 0], P_[:, 2]) < .086) & (n[:, 1] > -.2) & (P_[:, 1] > .015))*.85))], .0056, tris_max=1400), nuoc(.090, .082)]
# ── bảng bốn cần gạt (ví dụ cho dễ hiểu): vị trí cần giống vị trí cánh, đầu chú chuồn chuồn vẽ ở bên phải
@P('bang', elev=16, azim=-6)
def f():
    cs = dict(tA=(.155, -.115, '#ffc93c'), tB=(.155, .115, '#3c9be8'), sA=(-.125, -.115, '#48c06c'), sB=(-.125, .115, '#a868e0')); C = (0, .30, 0)
    de = sculpt('de', [([box((0, .30, -.03), .36, .225, .030, .03)], lambda P_, n: mix('#b87c48', '#eab878', ss(nz3(P_*np.array([1, 7, 1]), 8)+n[:, 1]*.5, -.6, .8))), ([box((0, .30, -.004), .325, .190, .012, .02)], '#2f7f94'),
        ([cap((s*.32, -.24, -.08), (s*.27, .26, -.05), .022) for s in (-1, 1)], TRE), ([cap((.09, .30, .008), (-.27, .30, .008), .013, .009), ell((.045, .30, .008), .055, .030, .014), ell((.125, .30, .010), .026, .034, .014)], '#e8503c')]
        +[([cyl((x, .30+y, .000), (x, .30+y, .014), .082)], '#fff6e0') for x, y, c in cs.values()]+[([ring((x, .30+y, .014), .076, .009, 'z')], c) for x, y, c in cs.values()]+[([box((x, .30+y, .013), .012, .050, .004, .004)], '#4a4458') for x, y, c in cs.values()], .0078, tris_max=3400)
    return [de]+[sculpt('g'+k, [([cap((x, .30+y, .012), (x, .30+y-.012, .085), .010, .009)], '#c8d8e4'), ([ball((x, .30+y-.014, .098), .030)], c)], .0048, tris_max=520, pivot=(x, .30+y, .012)) for k, (x, y, c) in cs.items()]
P.run()
