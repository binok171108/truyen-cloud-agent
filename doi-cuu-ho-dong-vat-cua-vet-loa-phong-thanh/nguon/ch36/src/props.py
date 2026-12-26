import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch36/src/_raw/props')
@P('loato', elev=12, azim=-50)   # loa khổng lồ nằm trên giá: miệng thổi ở gốc tọa độ (x=0, y=.62), miệng loa về +x, ngửa lên 8 độ; năm chùm đèn quanh vành
def f():
    YO, TA = .62, math.radians(8); ca, sa = math.cos(TA), math.sin(TA)
    def dat(x, r, a): r, a = np.asarray(r, float), np.asarray(a, float); y, z = r*np.cos(a), r*np.sin(a); return np.stack([x*ca-y*sa, YO+x*sa+y*ca, z], -1)
    prof = np.array([(-.02, .030), (-.03, .062), (.0, .078), (.04, .074), (.055, .058), (.20, .078), (.40, .118), (.62, .190), (.80, .285), (.95, .400), (1.06, .515), (1.10, .572), (1.125, .580), (1.120, .556), (1.05, .470), (.94, .368), (.78, .252), (.60, .160), (.40, .095), (.34, .0)])
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(prof, axis=0), axis=1))]; vs = np.unique(np.r_[L/L[-1], np.linspace(0, 1, 44)])
    ho = lambda V_: (np.interp(V_*L[-1], L, prof[:, 0]), np.interp(V_*L[-1], L, prof[:, 1])); trong = L[12]/L[-1]
    g = lambda U, V_: dat(*ho(V_), U*2*math.pi)
    def mau(P_, n_):
        d = np.stack([P_[:, 0], P_[:, 1]-YO, P_[:, 2]], 1); x = d[:, 0]*ca+d[:, 1]*sa; y = -d[:, 0]*sa+d[:, 1]*ca; rr = np.hypot(y, d[:, 2]); ngoai = np.interp(x, prof[4:13, 0], prof[4:13, 1]); inn = ss(ngoai-rr, .006, .012)*(x > .33)
        c = mix('#f07a34', '#ffb45c', ss(y/np.maximum(rr, .01), -.6, .9)); s = np.maximum(ss(-np.abs(x-.30), -.050, -.044), ss(-np.abs(x-.74), -.075, -.068)); c = mix(c, '#fff4dc', s); c = mix(c, '#c8482c', ss(x, 1.03, 1.05)*(1-inn)); c = mix(c, '#3c80a6', ss(-x, -.056, -.050))
        return mix(c, mix('#ffe6a4', '#e8903c', ss(-x, -.95, -.45)), inn)
    horn = grid('loa', g, np.linspace(0, 1, 41), vs, mau, flip=False)
    gia = sculpt('gia', [([box((.16, .16, s*.10), .035, .32, .028, .01, (0, 0, 8)) for s in (1, -1)]+[box((.70, .17, s*.24), .035, .24, .03, .01, (0, 0, -8)) for s in (1, -1)], '#5a86ba'), ([box((.44, .035, 0), .46, .035, .30, .02)], '#e2b480'), ([cap((.14, .47, -.13), (.14, .47, .13), .032), cap((.70, .43, -.27), (.70, .43, .27), .034)], '#ffd45a')], .014, tris_max=1300)
    out = [horn, gia]
    for k in range(5):   # mỗi lời hứa một chùm ba bóng đèn
        c = ('#ffe08a', '#ffb08c', '#a8e4f4', '#fff0c0', '#d8b8f4')[k]; out.append(sculpt(f'd{k+1}', [([ball(tuple(dat(1.105, .600, 2*math.pi*((k*3+i)/15)-math.pi)), .040) for i in range(3)], c)], .012, tris_max=420))
    return out
P.run()
