import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch11/src/_raw/props')
RE, YE, TE, BL, CR, OR = '#f0604c', '#ffc84a', '#3aa09c', '#3c80a6', '#fff6e4', '#ff9a4c'
@P('xebuyt', elev=10, azim=-24)
def f():   # xe buýt dài 1 đơn vị, hai mặt đều có cửa sổ
    s = [(box((0, .165, 0), .5, .115, .115, .05), lambda P_, n: mix(RE, CR, ss(P_[:, 1], .170, .174))), (box((0, .165, 0), .503, .010, .118, .01), YE)]
    for z in (-1, 1): s += [(box((-.35+k*.135, .222, z*.113), .052, .036, .006, .012), '#a8e0f4') for k in range(5)]+[(box((.375, .190, z*.113), .048, .070, .006, .012), '#8cd0ec')]
    s += [(box((.498, .215, 0), .008, .042, .092, .02), '#a8e0f4'), (box((-.498, .215, 0), .008, .036, .080, .02), '#a8e0f4')]+[(ball((.500, .110, z*.075), .018), '#fff0b0') for z in (-1, 1)]
    s += [(cyl((x, .052, z*.085), (x, .052, z*.125), .052, n=18), '#3c4660') for x in (-.30, .30) for z in (-1, 1)]+[(cyl((x, .052, z*.126), (x, .052, z*.132), .026, n=14), YE) for x in (-.30, .30) for z in (-1, 1)]
    return sculpt('xe', s, .0085, tris_max=2600)
@P('xedung', elev=16, azim=-30)
def f():   # xe đụng ở khu vui chơi: vành cao su tròn, ghế, vô lăng, cờ
    s = [(ell((0, .16, 0), .56, .085, .42), '#46506c'), (ell((0, .245, 0), .47, .135, .345), lambda P_, n: mix('#2f8f98', '#5accc8', ss(n[:, 1]+P_[:, 1]*2, -.2, 1.2))), (ell((.30, .34, 0), .16, .10, .22), '#5accc8'), (box((-.02, .372, 0), .17, .02, .20, .02), '#3c4660')]
    s += [(box((-.20, .46, 0), .045, .18, .20, .06), OR), (box((-.04, .385, 0), .13, .035, .18, .03), '#ffb46c'), (cap((.18, .36, 0), (.08, .52, 0), .016), '#e8eef4'), (tube([(.075+.055*math.sin(a)*.6, .53+.055*math.sin(a), .09*math.cos(a)) for a in np.linspace(0, 2*math.pi, 15)], .015), CR)]
    s += [(ball((.44, .315, z*.13), .045), '#fff0b0') for z in (-1, 1)]+[(cap((-.34, .32, 0), (-.36, 1.02, 0), .012), '#e8eef4'), (extr([(0, 0), (-.24, -.07), (0, -.15)], .02, (-.36, 1.02, 0)), YE), (ell((0, .25, .335), .12, .045, .02), YE)]
    return sculpt('xe', s, .012, tris_max=3600)
@P('banguoi', elev=8, azim=-12)
def f():   # ba người lớn bằng gỗ sơn, mỗi người một tấm
    out = []
    for k, (c, h, t) in enumerate(((TE, 1.0, '#5a3c34'), (OR, 1.05, '#3a3038'), ('#5a86ba', .97, '#8a5a3c'))):
        x = (k-1)*.44; s = [(ell((x, .025, 0), .17, .03, .12), '#c89a62'), (ell((x-.055, .20*h, 0), .042, .20*h, .042), '#4a5a7c'), (ell((x+.055, .20*h, 0), .042, .20*h, .042), '#4a5a7c'), (box((x, .53*h, 0), .115, .16*h, .055, .05), c), (cap((x-.13, .63*h, 0), (x-.165, .42*h, .01), .034), c), (cap((x+.13, .63*h, 0), (x+.165, .42*h, .01), .034), c), (cap((x, .66*h, 0), (x, .74*h, 0), .038), '#f0c09c'), (ball((x, .82*h, 0), .106), '#f0c09c'), (ell((x, .865*h, -.018), .112, .080, .108), t)]
        s += [(ball((x+q*.034, .82*h, .102), .012), '#3a3038') for q in (-1, 1)]+[(tube([(x-.028, .787*h, .098), (x, .778*h, .104), (x+.028, .787*h, .098)], .006), '#c8505c')]; out.append(sculpt(f'n{k+1}', s, .0095, tris_max=1000, pivot=(x, 0, 0)))
    return out
def motep(o, s, yaw=0, tilt=0):   # một chú tép biển cong cong, mắt đen
    ca, sa, ct, st = math.cos(yaw), math.sin(yaw), math.cos(tilt), math.sin(tilt)
    def T(p): x, y, z = p; x, y = x*ct-y*st, x*st+y*ct; return (o[0]+s*(x*ca+z*sa), o[1]+s*y, o[2]+s*(-x*sa+z*ca))
    B_ = [(.42, .06, 0), (.18, .13, 0), (-.10, .10, 0), (-.34, -.04, 0), (-.46, -.20, 0)]
    return [([cap(T(B_[i]), T(B_[i+1]), s*r0, s*r1) for i, (r0, r1) in enumerate(((.105, .125), (.125, .100), (.100, .070), (.070, .045)))], lambda P_, n: mix('#ff8a70', '#ffd8c0', ss(n[:, 1], -.5, .9))), ([cap(T((-.46, -.20, 0)), T((-.56, -.30, z)), s*.045, s*.03) for z in (-.09, .09)]+[cap(T((x, .02, 0)), T((x-.05, -.13, 0)), s*.03, s*.018) for x in (.22, .06, -.10)], '#ff7a5c'), ([ball(T((.40, .13, z)), s*.052) for z in (-.09, .09)], '#2c2438')]
@P('tep', elev=8, azim=-20)
def f(): return sculpt('tep', motep((0, .03, 0), .075), .0024, tris_max=190)
@P('tepbay', elev=8, azim=-20)
def f():   # một đám tép tí hon
    r = random.Random(4); s = []
    for k in range(26): a = k*2.4; q = math.sqrt((k+.5)/26); s += motep((math.cos(a)*q*.42, .22+math.sin(a)*q*.17, r.uniform(-.13, .13)), .082, r.uniform(-.5, .5), r.uniform(-.4, .4))
    return sculpt('bay', s, .0046, tris_max=3400)
@P('caheo', elev=8, azim=-20)
def f():   # cá heo xa: một nút, để bơi thành đàn
    c = lambda P_, n: mix(mix('#4a6c98', '#86a8cc', ss(n[:, 1], -.3, .8)), '#e8f2f8', ss(-n[:, 1], .2, .8)*.8)
    return sculpt('caheo', [([cap((.10, .10, 0), (-.02, .11, 0), .040, .044), cap((-.02, .11, 0), (-.18, .085, 0), .044, .012), cap((.12, .095, 0), (.185, .085, 0), .026, .010), ell((-.205, .080, 0), .022, .006, .055), ell((-.005, .160, 0), .022, .028, .005, (0, 0, 30)), ell((.05, .066, .045), .030, .005, .014, (0, 40, 20)), ell((.05, .066, -.045), .030, .005, .014, (0, -40, 20))], c)], .0042, tris_max=520)
@P('chai', elev=8, azim=-20)
def f(): return sculpt('chai', [([cyl((0, .0, 0), (0, .20, 0), .055, n=18), ell((0, .20, 0), .055, .045, .055), cyl((0, .22, 0), (0, .275, 0), .020, n=12)], lambda P_, n: mix('#7cc8e4', '#e4f8ff', ss(n[:, 0]*-.5+n[:, 1], 0, .9))), (cyl((0, .085, 0), (0, .145, 0), .058, n=18), '#ff9a6c'), (cyl((0, .265, 0), (0, .295, 0), .026, n=12), RE)], .0048, tris_max=700)
@P('tui', elev=8, azim=-20)
def f(): return sculpt('tui', [([ell((0, .085, 0), .085, .085, .055), ell((.03, .06, .02), .07, .05, .05), ell((-.04, .055, .01), .06, .05, .05)], lambda P_, n: mix('#a8c8e0', '#ffffff', ss(n[:, 1]+np.sin(P_[:, 0]*90)*.3, -.5, .8))), ([tube([(-.05, .14, q*.012), (-.052, .20, q*.014), (0, .235, q*.014), (.052, .20, q*.014), (.05, .14, q*.012)], .009) for q in (-1, 1)], '#e8f2fa')], .0048, tris_max=700)
@P('thung', elev=16, azim=-20)
def f(): return sculpt('thung', [(lathe([(0, .02), (.15, .02), (.19, .42), (.16, .42), (.13, .06), (0, .06)], (0, 0, 0)), lambda P_, n: mix('#2f7a78', '#5ac0b4', ss(n[:, 2]*.6+n[:, 1]*.4, -.5, .9))), (ring((0, .42, 0), .175, .020, 'y', 26), CR), (ell((0, .23, .168), .060, .060, .016), CR), (extr(star(.040, .018), .012, (0, .23, .186)) if 0 else ell((0, .23, .184), .030, .030, .008), '#5ac0b4')], .0085, tris_max=1100)
@P('nuocphun', elev=8, azim=0)
def f():   # vệt nước chảy ra giữa các tấm sừng: năm dòng cong
    out = []
    for k in range(5): x = -.30+k*.17; out.append(([tube(curve([(x, .10, 0), (x+.005, .10, .10), (x-.02, .02, .20), (x-.05, -.14, .27)], 5), .026)]+[ball((x-.06, -.22, .285), .030), ball((x-.02, -.10, .30), .018)], lambda P_, n: mix('#58b8ec', '#e4faff', ss(n[:, 1]*.7+n[:, 2]*.4, -.3, .9))))
    return sculpt('glassynuoc', out, .0095, tris_max=1500)
@P('cothoi', elev=4, azim=0)
def f():   # cột hơi thở: một chùm sương trắng mềm, dưới hẹp trên xòe, cao một đơn vị
    r = random.Random(3); q = [(0, .05, 0, .035), (0, .14, 0, .045)]+[(r.uniform(-1, 1)*(.02+.10*t), .20+.72*t, r.uniform(-.05, .05), .055+.075*t**.8) for t in np.linspace(0, 1, 15)]
    return sculpt('glassyhoi', [([ell((x, y, z), a, a*1.05, a*.8) for x, y, z, a in q], lambda P_, n: mix('#cfe6f2', '#ffffff', ss(n[:, 1]+P_[:, 1]*.5, -.4, .7)))], .013, tris_max=1500)
P.run()
