import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch08/src/_raw/props')
@P('canhkho', elev=20)
def f():   # cành đước khô còn vài chiếc lá
    b = lambda P_, n: mix('#7c5440', '#d0a078', ss(n[:, 1]+nz3(P_, 40)*.3, -.5, .9))
    return sculpt('canhkho', [([cap((-.22, 0, 0), (.02, .02, .01), .015, .013), cap((.02, .02, .01), (.24, -.01, -.02), .013, .008), cap((.02, .02, .01), (.12, .10, .03), .009, .005), cap((-.08, .01, 0), (-.02, -.05, .08), .008, .005)], b), ([ell(c, .062, .010, .028, r) for c, r in (((.29, .0, -.02), (0, 10, -10)), ((.16, .13, .04), (0, -20, 40)), ((.00, -.06, .13), (0, -60, -15)), ((.22, .05, -.05), (0, 40, 25)))], lambda P_, n: mix('#c89a3c', '#f4d070', ss(n[:, 1], -.3, .9)))], .0052, tris_max=1100)
@P('vongmieng', elev=8, azim=60)
def f():   # vòng vải hình cái miệng cá to: môi xanh, hai mắt ngộ nghĩnh; tâm vòng tại (0, .150, 0), mặt vòng nhìn theo trục x
    lam = lambda P_, n: mix('#2f6fa8', '#7cc4e4', ss(n[:, 1]*.6+n[:, 0]*-.5, -.7, .9)); s = [(ring((0, .150, 0), .076, .0125, 'x', 40), lam), (ring((-.007, .150, 0), .0715, .0075, 'x', 40), '#ffb4a0')]
    for q in (-1, 1): s += [(ell((.004, .240, q*.030), .0190, .0190, .0190), lam), (ell((-.004, .243, q*.030), .0150, .0155, .0155), '#ffffff'), (ell((-.0155, .2425, q*.0265), .0050, .0080, .0080), '#2a2438')]
    s += [(ell((.012, .150, q*.098), .017, .026, .010, (0, q*30, 0)), lam) for q in (-1, 1)]; return sculpt('vong', s, .0036, tris_max=2600)
@P('giot')   # giọt nước dẫn đường
def f(): return sculpt('giot', [(ell((0, 0, 0), .022, .022, .022), lambda P_, n: mix('#2f8fd8', '#c0f0ff', ss(n[:, 1]*.8+n[:, 2]*.4-n[:, 0]*.3, -.3, 1))), (cap((0, .012, 0), (0, .038, 0), .015, .002), '#7cccf0'), (ell((-.009, .009, .0185), .0055, .0070, .0030), '#ffffff')], .0024, tris_max=600)
def vs(c0, c1):
    def f():   # vỏ sò đếm nhịp thở
        def c(P_, n): a = np.arctan2(P_[:, 0], P_[:, 1]+.012); return mix(mix(c0, c1, ss(np.cos(a*13), -.2, .7)), '#ffffff', ss(-np.abs((np.hypot(P_[:, 0], P_[:, 1]+.012)*42) % 1-.5), -.12, 0)*.35)
        return sculpt('vo', [([ell((math.sin(a)*.042, math.cos(a)*.056+.030, 0), .017, .034, .015, (0, 0, -math.degrees(a))) for a in np.linspace(-1.05, 1.05, 7)]+[ell((0, .034, 0), .040, .036, .017), box((0, .000, 0), .022, .009, .010, .004)], c)], .0036, tris_max=700)
    return f
for k, (a, b) in enumerate((('#f07a5c', '#ffd8b8'), ('#3c90c0', '#c8ecf8'), ('#e8a030', '#fff0b8'), ('#b05c9c', '#f8d0ec'))): P(f'vo{k+1}')(vs(a, b))
P.run()
