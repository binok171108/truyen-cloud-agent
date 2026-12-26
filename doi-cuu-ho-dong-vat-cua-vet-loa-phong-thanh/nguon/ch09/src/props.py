import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch09/src/_raw/props')
PI2 = 2*math.pi; YE, RE, BL = '#ffc83c', '#f0604c', '#3c80a6'
GOC = [90, 162, 234, 306, 18]
@P('nuocvung', elev=50)   # mặt nước vũng: xanh ngọc, vệt nắng lay động (khớp lòng vũng 1,72 x 0,80)
def f():
    def m(U, V_): a = U*PI2; r = V_; return np.stack([1.86*r*np.cos(a), .004*np.sin(r*9+a*3), -.92*r*np.sin(a)], 1)
    def c(P_, n): q = P_*np.array([1, 0, 1.4]); w = np.abs(nz3(q, 2.7, 3))+.35*np.abs(nz3(q, 6, 5)); e = np.hypot(P_[:, 0]/1.86, P_[:, 2]/.92); return mix(mix('#a8f6ee', '#3cc0dc', ss(e, .50, 1)), '#ffffff', ss(-w, -.15, -.02)*.9)
    return grid('glassynuoc', m, 97, 22, c, flip=False, jitter=0)
@P('song', elev=30)   # lưỡi sóng bọt trắng, nhìn dọc +z
def f():
    return sculpt('song', [([ell((0, .03, 0), .30, .07, .34), ell((-.16, .06, .20), .13, .07, .12), ell((.14, .06, .22), .14, .075, .12), ell((0, .07, .28), .13, .07, .10)], lambda P_, n: mix('#7cd4e8', '#ffffff', ss(P_[:, 2]+P_[:, 1]*2+.08*np.sin(P_[:, 0]*40), .05, .28)))], .012, tris_max=700)
@P('van')   # tấm ván trôi kẹt ngang khe
def f():
    return sculpt('van', [(box((0, .13, 0), .40, .125, .030, .018, (0, 0, 3)), wood('#c89a68', '#8a6244')), (box((-.26, .15, .034), .030, .15, .014, .008, (0, 0, 3)), '#9a6c48'), (box((.26, .16, .034), .030, .15, .014, .008, (0, 0, 3)), '#9a6c48'), ([ball((.02, .19, .036), .010), ball((-.26, .20, .050), .012), ball((.26, .21, .050), .012)], '#5c6a80')], .0075, tris_max=1100)
@P('chai')   # chai nhựa rỗng
def f():
    return sculpt('chai', [(lathe([(0, 0), (.048, 0), (.054, .02), (.050, .06), (.054, .10), (.050, .14), (.030, .19), (.020, .215), (0, .215)], (-.10, .05, 0), (0, 0, -90)), lambda P_, n: mix('#7cc8e8', '#e4faff', ss(n[:, 1]+np.sin(P_[:, 0]*90)*.3, -.4, .9))), (cyl((.108, .05, 0), (.138, .05, 0), .026), RE), (cyl((-.03, .05, 0), (.02, .05, 0), .0545), '#fff4d8')], .0055, tris_max=1000)
@P('lon')   # lon móp
def f():
    return sculpt('lon', [(cyl((-.075, .048, 0), (.075, .048, 0), .048), lambda P_, n: mix(RE, '#ffd45a', ss(np.sin(P_[:, 0]*38+P_[:, 1]*30), .2, .5))), ([ring((-.074, .048, 0), .042, .007, 'x'), ring((.074, .048, 0), .042, .007, 'x')], '#e4ecf4')], .0055, tris_max=900)
@P('tui')   # túi ni lông rách
def f():
    return sculpt('tui', [([ell((0, .05, 0), .13, .055, .09), ell((-.09, .06, .03), .06, .05, .05), ell((.09, .045, -.02), .07, .045, .05), tube([(-.05, .08, 0), (-.08, .16, .01), (-.02, .17, .01), (0, .09, 0)], .013), tube([(.04, .08, 0), (.05, .15, -.01), (.11, .14, 0), (.09, .07, 0)], .013)], lambda P_, n: mix('#f4f8ff', '#b4c8e8', ss(np.sin(P_[:, 0]*70+P_[:, 2]*50+P_[:, 1]*40), -.3, .9)*.8))], .008, tris_max=1200)
@P('gio')   # giỏ tre đựng rác
def f():
    return sculpt('gio', [(lathe([(0, 0), (.17, 0), (.215, .26), (.225, .30), (.195, .30), (.185, .26), (.145, .03), (0, .03)]), lambda P_, n: mix('#e8b46c', '#b07c44', ss(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*22)*np.sin(P_[:, 1]*95), -.1, .5))), (ring((0, .295, 0), .210, .018, 'y'), '#4a94a8'), (tube([(-.20, .30, 0), (-.15, .46, 0), (0, .52, 0), (.15, .46, 0), (.20, .30, 0)], .014), '#8a6244')], .0095, tris_max=2000)
@P('kep')   # kẹp gắp rác
def f():
    return sculpt('kep', [([cap((0, 0, 0), (.010, .24, 0), .011), cap((0, 0, 0), (.0, -.10, 0), .015)], BL), ([cap((.010, .24, 0), (-.018, .33, 0), .008), cap((.010, .24, 0), (.045, .33, 0), .008)], '#ffc83c')], .0055, tris_max=700)
ZF = .115
@P('kim')   # kim lịch: mặt trăng vàng chạy quanh vành, tâm quay ở giữa mặt lịch
def f():
    return sculpt('kim', [([cyl((0, 1.40, ZF-.035), (0, 1.40, ZF+.02), .100)], '#ffb01c'), ([cyl((0, 1.40, ZF-.02), (0, 1.40, ZF+.036), .076)], '#fff0a0'), ([extr([(-.05, 1.31), (.05, 1.31), (0, 1.245)], .03, (0, 0, ZF-.005))], '#ffb01c')], .0075, tris_max=1100, pivot=(0, 0, 0))
@P('mui')   # mũi tên chạy tiếp quá mười hai tháng
def f():
    A_ = [math.pi/2-t for t in np.linspace(.30, .86, 10)]; p = [(math.cos(a)*1.56, math.sin(a)*1.56, ZF-.06) for a in A_]; a = A_[-1]; t = np.array([math.sin(a), -math.cos(a), 0]); o = np.array([math.cos(a), math.sin(a), 0])
    return sculpt('mui', [([tube(p, .040), extr([tuple((np.array(p[-1])-o*.115)[:2]), tuple((np.array(p[-1])+o*.115)[:2]), tuple((np.array(p[-1])+t*.19)[:2])], .075, (0, 0, ZF-.06))], '#ff8a3c')], .013, tris_max=900, pivot=(1.56*math.cos(A_[5]), 1.56*math.sin(A_[5]), ZF-.06))
@P('ongnuoc', elev=-55, azim=-6)   # đường nước trong người sao biển (mặt dưới): một vòng quanh giữa thân, mỗi cánh một nhánh, cánh mới nhánh ngắn
def f():
    H = .024; Y = .0025; pr = [ring((0, Y+.001, 0), .0185, .0042, 'y')]
    for k, g in enumerate(GOC):
        d = np.array([math.cos(math.radians(g)), 0, -math.sin(math.radians(g))]); s = np.array([-d[2], 0, d[0]]); u = [.004, -.005, .005, -.004, 0][k]; L = .134 if k < 4 else .046
        q = [d*r+s*u*float(ss(np.array([r]), .02, .1)[0])*(1 if r < .115 else .6)+np.array([0, Y, 0]) for r in np.linspace(.018, L, 7)]; pr.append(tube([tuple(v) for v in q], .0040)); pr += [ball(tuple(v), .0056) for v in q[1:]]
    return sculpt('xoay', [(pr, lambda P_, n: mix('#0a5cd8', '#28c4ff', ss(-n[:, 1], .1, 1)))], .0017, tris_max=2600, pivot=(0, H, 0))
@P('cua')   # cua đá nhỏ
def f():
    c = lambda P_, n: mix('#7a4a8c', '#f08a5c', ss(n[:, 1]+P_[:, 0]*3, -.5, .9)); s = [([ell((0, .055, 0), .062, .034, .080)], c)]
    for q in (-1, 1): s += [([cap((.03-.03*k, .05, q*.06), (.05-.045*k, .075, q*.115), .010, .008) for k in range(4)]+[cap((.05-.045*k, .075, q*.115), (.055-.05*k, .004, q*.150), .008, .004) for k in range(4)], '#e87a54'), ([cap((.045, .05, q*.05), (.100, .055, q*.070), .013), ell((.125, .062, q*.060), .030, .022, .020)], '#ff9a5c'), (cap((.050, .07, q*.024), (.060, .105, q*.026), .006), '#e87a54'), (ball((.062, .112, q*.026), .013), '#2a2030')]
    return sculpt('cua', s, .0055, tris_max=1900)
@P('keo')   # ba lọ keo dán của Vẹt
def f():
    s = []
    for x, z, c in ((-.10, 0, '#fffaf0'), (.10, .02, '#fffaf0'), (0, .10, '#fffaf0')): s += [(lathe([(0, 0), (.060, 0), (.066, .02), (.066, .12), (.040, .155), (0, .155)], (x, 0, z)), lambda P_, n: mix('#fffaf0', '#4aa0d0', ss(-np.abs(P_[:, 1]-.07), -.036, -.032))), (cap((x, .15, z), (x, .20, z), .022, .010), RE)]
    return sculpt('keo', s, .007, tris_max=1500)
P.run()
