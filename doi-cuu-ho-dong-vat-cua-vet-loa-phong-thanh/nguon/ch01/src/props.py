import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch01/src/_raw/props')
DO, CAM, VA = '#f0503c', '#ff9a4c', '#ffd45a'
def ongf(o, d, L=.16, r=.020, r1=.036):   # một bông hoa hình ống: gốc o, hướng d
    o, d = np.array(o, float), np.array(d, float); d /= np.linalg.norm(d); e = o+d*L; u = np.cross(d, [0, 0, 1.]); u = u/np.linalg.norm(u) if np.linalg.norm(u) > .1 else np.array([0, 1., 0]); v = np.cross(d, u)
    return ([cap(tuple(o), tuple(e), r*.7, r)] + [ell(tuple(e+(u*math.cos(a)+v*math.sin(a))*r1*.78+d*.006), r1*.62, r1*.34, r1*.44, (0, 0, math.degrees(math.atan2(d[1], d[0]))+math.sin(a)*0)) for a in np.linspace(0, 2*math.pi, 6)[:-1]], lambda P_, n: mix(mix(DO, CAM, ss((P_-o) @ d, L*.35, L*1.02)), VA, ss((P_-o) @ d, L*1.0, L*1.10)*.7))
@P('hoa')   # cành hoa ống: miệng bông chính nằm đúng gốc tọa độ, quay về phía chim (-x)
def f():
    main = ongf((.165, .012, 0), (-1, -.06, 0), .16, .024, .044); th = '#4c9a54'
    s = [main, ongf((.20, .06, .01), (-.75, .75, .15), .13), ongf((.21, .055, -.01), (-.1, 1, -.1), .13), ongf((.22, .05, .02), (.75, .7, .2), .13), ongf((.20, -.015, .02), (-.6, -.85, .35), .12), ongf((.225, -.01, .0), (.55, -.8, .3), .11)]
    s += [([cap((.18, .012, 0), (.26, -.02, -.02), .012, .016), cap((.26, -.02, -.02), (.42, -.18, -.06), .016, .020), cap((.42, -.18, -.06), (.52, -.42, -.10), .020, .024)], th)]
    s += [([ell(c, .11, .012, .045, r) for c, r in (((.36, .02, .02), (0, -20, 32)), ((.34, -.16, .06), (0, 24, -26)), ((.52, -.14, -.02), (0, 10, 12)), ((.46, -.32, .06), (10, 40, -30)))], lambda P_, n: mix('#2f8a5a', '#9ce070', ss(n[:, 1], -.3, .9)))]
    return sculpt('hoa', s, .0062, tris_max=3800)
S8 = 1.0
def wing8(sg):    # vệt đầu cánh: hình số tám nằm nghiêng, vẽ trong cùng không gian với chimruoi
    t = np.linspace(0, 2*math.pi, 73); ph = np.radians(58)*np.sin(t); r = .208; return [(.012+r*math.sin(p), .200+.032*math.sin(2*q), sg*(.034+r*math.cos(p))) for p, q in zip(ph, t)]
@P('vet8', elev=30, azim=-32)
def f():
    out = []
    for sg, nm in ((1, 'a'), (-1, 'b')):
        L = np.array(wing8(sg)[:-1]); n = len(L)
        def g(U, V_, L=L, sg=sg): i = np.round(U*n).astype(int) % n; T = np.roll(L, -1, 0)[i]-np.roll(L, 1, 0)[i]; T /= np.linalg.norm(T, axis=1)[:, None]; Q_ = L[i]-np.array([.012, .2, sg*.034]); Q_[:, 1] = 0; A_ = np.cross(T, Q_); A_ /= np.linalg.norm(A_, axis=1)[:, None]; B_ = np.cross(T, A_); a = V_*2*math.pi; return L[i]+(A_*np.cos(a)[:, None]+B_*np.sin(a)[:, None])*.0052
        out.append(grid('vet'+nm, g, n, 9, lambda P_, n_: mix('#ffc83c', '#fff3b0', ss(np.sin(P_[:, 0]*60), -.6, .8)), flip=False))
    return out
def arrow(x, z, y0, y1, w): h = (y0-y1)*.45; return [cap((x, y0, z), (x, y1+h, z), w*.42, w*.50), lathe([(0, 0), (w*1.25, h), (0, h*1.02)], (x, y1, z), n=18)]
@P('gio')   # gió đẩy xuống: hai mũi to (quạt tới), hai mũi nhỏ (quạt về)
def f():
    c = lambda P_, n: mix('#4aa8dc', '#c8f0ff', ss(n[:, 1]+n[:, 2]*.6, -.4, 1))
    return [sculpt('to', [([arrow(.09, s*.17, .165, .055, .020) for s in (1, -1)], c)], .0042, tris_max=900), sculpt('nho', [([arrow(-.10, s*.17, .165, .100, .013) for s in (1, -1)], c)], .0034, tris_max=700)]
@P('voi')   # bình tưới nhỏ
def f():
    b = '#4a9cc0'; return sculpt('voi', [(lathe([(0, 0), (.085, 0), (.095, .10), (.075, .15), (.060, .15), (.070, .10), (0, .02)]), b), ([cap((.085, .05, 0), (.185, .15, 0), .016, .013)], b), (ell((.195, .160, 0), .014, .030, .030, (0, 0, 40)), VA), (ring((-.105, .09, 0), .052, .010, 'z'), VA)], .0056, tris_max=1500)
P.run()
