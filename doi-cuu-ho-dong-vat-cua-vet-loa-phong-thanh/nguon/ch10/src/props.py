import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch10/src/_raw/props')
@P('dau', elev=50, azim=20)   # một dấu chân in xuống đất (có vết vuốt) + cờ nhỏ của người theo dấu
def f():
    D = '#7a4a34'; T_ = [(.085, -.062, -14), (.118, -.022, -5), (.118, .024, 5), (.085, .062, 14)]
    rim = (ell((.03, .004, 0), .150, .010, .125), lambda P_, n: mix('#c88a58', '#e8b880', ss(n[:, 1], .2, 1)))
    pad = [ell((-.030, .013, 0), .048, .009, .052), ell((-.052, .013, -.030), .030, .009, .026), ell((-.052, .013, .030), .030, .009, .026)]; toe = [ell((x, .013, z), .026, .009, .017, (0, -a, 0)) for x, z, a in T_]; nail = [cap((x+.034, .013, z*1.10), (x+.050, .013, z*1.16), .0055, .0030) for x, z, a in T_]
    co = [(cyl((-.115, 0, -.09), (-.115, .36, -.09), .009, .008), '#fff4dc'), (extr([(0, 0), (.17, -.055), (0, -.11)], .014, (-.108, .355, -.09)), lambda P_, n: mix('#f0603c', '#ff9a4c', ss(P_[:, 0], -.10, .05))), (ball((-.115, .368, -.09), .016), '#ffd45a')]
    return [sculpt('in', [rim, (pad+toe+nail, D)], .0052, tris_max=1100), sculpt('co', co, .0060, tris_max=520, pivot=(-.115, 0, -.09))]
R = 1.0
@P('mam', elev=40, azim=0)   # mặt mâm xoay: nan quạt, vòng vạch, mũi tên chỉ hướng mặt báo (bán kính 1)
def f():
    def g(U, V_): a = U*2*math.pi; r = V_*R; return np.stack([r*np.cos(a), np.full_like(a, .0)+.012*(1-V_**6), r*np.sin(a)], 1)
    def c(P_, n):
        r = np.hypot(P_[:, 0], P_[:, 2]); a = np.arctan2(P_[:, 2], P_[:, 0]); k = (a/(2*math.pi)*24) % 1; q = np.where(((a/(2*math.pi)*12) % 1 < .5)[:, None], hexrgb('#7cc4c0'), hexrgb('#94d2ca')); q = mix(q, '#fff4dc', ss(-np.abs(r-.80), -.012, -.004)); q = mix(q, '#fff4dc', (ss(-np.abs(k-.5), -.10, -.05)*(r > .86)*(r < .93))); return mix(q, '#3f8a92', ss(r, .955, .965))
    s = grid('mat', g, 193, edges(26, [.795, .805, .86, .93, .955, .965]), c, flip=True, wrap=False)
    mt = sculpt('tam', [([cap((.62, .012, -.10), (.74, .012, 0), .020, .020), cap((.62, .012, .10), (.74, .012, 0), .020, .020)], '#f0603c')], .009, tris_max=260)
    return fuse('dia', [s, mt], (0, 0, 0))
def cung(a0, a1, r, w, h, y=.02, n=40):   # mũi tên cong nằm trên mâm: từ góc a0 tới a1 (độ, đo từ +x về phía +z)
    A_ = np.radians(np.linspace(a0, a1, n)); p = [(r*math.cos(t), y, r*math.sin(t)) for t in A_]; e = A_[-1]; s = 1 if a1 > a0 else -1; T_ = np.array([-math.sin(e)*s, 0, math.cos(e)*s]); N_ = np.array([math.cos(e), 0, math.sin(e)]); o = np.array(p[-1]); tip = tuple(o+T_*h)
    return [cap(p[i], p[i+1], w, w) for i in range(n-1)] + [cap(tuple(o+N_*h*.62), tip, w*.95, w*.7), cap(tuple(o-N_*h*.62), tip, w*.95, w*.7), cap(tuple(o+N_*h*.62), tuple(o-N_*h*.62), w*.95, w*.95), cap(tuple(o), tip, w*1.6, w)]
@P('mui', elev=50, azim=0)   # xanh: thân xoay về phía này · cam: đuôi quất về phía kia
def f(): return [sculpt('than', [(cung(-10, 32, .93, .020, .13), '#2f7cc0')], .010, tris_max=900), sculpt('duoi', [(cung(183, 232, .93, .020, .13), '#f0603c')], .010, tris_max=900)]
P.run()
