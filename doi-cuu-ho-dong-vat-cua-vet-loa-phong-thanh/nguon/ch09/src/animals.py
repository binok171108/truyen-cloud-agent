import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch09')
# Sao biển xanh (Linckia laevigata) nằm trên mặt phẳng y = 0, lưng hướng +y. Cánh số 5 (góc 18 độ) là cánh đang mọc lại: phóng to thu nhỏ bằng khớp t5.
GOC = [90, 162, 234, 306, 18]; H = .024; R = .150
D = [np.array([math.cos(math.radians(g)), 0, -math.sin(math.radians(g))]) for g in GOC]
P0 = lambda k, r, s=0.0: tuple(D[k]*r+np.array([-D[k][2], 0, D[k][0]])*s+np.array([0, H, 0]))
UON = [.004, -.005, .005, -.004, 0]   # mỗi cánh cong nhẹ một kiểu
J = dict(root=(None, (0, 0, 0)), xoay=('root', (0, H, 0)), than=('xoay', (0, H, 0)))
for k in range(5):
    J[f't{k+1}'] = ('than', P0(k, .032)); J[f'c{k+1}'] = (f't{k+1}', tuple(np.array(P0(k, .032))-[0, .012, 0]))
    if k < 4: J[f'd{k+1}'] = (f't{k+1}', P0(k, .090, UON[k]*.6)); J[f'e{k+1}'] = (f'd{k+1}', tuple(np.array(P0(k, .090, UON[k]*.6))-[0, .012, 0]))
def tay(k, r0=.0, w=1.0): return [cap(P0(k, r0), P0(k, .060, UON[k]*.4), .0205*w, .0185*w), cap(P0(k, .060, UON[k]*.4), P0(k, .105, UON[k]), .0185*w, .0175*w), cap(P0(k, .105, UON[k]), P0(k, R-.017, UON[k]*.2), .0175*w, .0165*w)]
def doc(P, k): return P @ D[k]
def ngang(P, k): return P @ np.array([-D[k][2], 0, D[k][0]])
def ranh(k, r1): return [cap(tuple(np.array(P0(k, .010))-[0, .0195, 0]), tuple(np.array(P0(k, .100, UON[k]))-[0, .0185, 0]), .0062, .0056), cap(tuple(np.array(P0(k, .100, UON[k]))-[0, .0185, 0]), tuple(np.array(P0(k, r1, UON[k]*.3))-[0, .0170, 0]), .0056, .0035)]
def da(moi):
    def f(P, n):   # da xanh dương lấm tấm, chót cánh tím nhạt, rãnh dưới bụng vàng kem
        a = nz3(P, 70, 3, 2); b = nz3(P, 260, 6); c = mix('#2f7cf0', '#1d50c8', ss(a, -.1, .5)*.75); c = mix(c, '#63b4ff', ss(-a, .12, .6)*.6); c = over(c, '#9ad4ff', ss(b, .46, .60)*.45); c = mix(c, '#8fd0ff', ss(n[:, 1], .55, 1)*.28)
        r = np.hypot(P[:, 0], P[:, 2]); c = mix(c, '#8a7cf0', ss(r, .118, .150)*.45); c = mix(c, '#6a86e8', ss(-n[:, 1], .1, .9)*.35)
        if moi: c = mix(c, '#a4dcff', .50)
        k = np.argmax(np.stack([doc(P, i) for i in range(5)], 1), 1); q = np.choose(k, [np.abs(ngang(P, i)-UON[i]*ss(doc(P, i), .02, .1)) for i in range(5)])
        c = over(c, '#ffe9a8', ss(-q, -.0078, -.0060)*ss(-n[:, 1], .15, .4)*(P[:, 1] < H)); c = over(c, '#f0b45c', ss(-q, -.0030, -.0012)*ss(-n[:, 1], .1, .4)*(P[:, 1] < H)*.8)
        c = over(c, '#8a4a5c', ss(-r, -.0060, -.0044)*(n[:, 1] < 0)*(P[:, 1] < H))                                   # miệng ở chính giữa mặt dưới
        if not moi: c = over(c, '#bfe4ff', ss(-np.hypot(P[:, 0]+.016, P[:, 2]+.012), -.0050, -.0038)*(n[:, 1] > .2)*.8)  # đốm lọc nước trên lưng
        return c
    return f
def nang(P):   # da mềm: mỗi cánh uốn theo hai khớp của mình
    S = np.stack([doc(P, i) for i in range(5)], 1); k = S.argmax(1); r = S.max(1); W = {j: np.zeros(len(P)) for j in ['than']+[f't{i+1}' for i in range(4)]+[f'd{i+1}' for i in range(4)]}; a, b = ss(r, .026, .046), ss(r, .072, .108)
    for i in range(4): m = k == i; W[f't{i+1}'] = np.where(m, a*(1-b), 0); W[f'd{i+1}'] = np.where(m, a*b, 0)
    W['than'] = np.where(k < 4, 1-a, 1.0); return W
def chan(F, k, r0, r1, n, j):   # chân ống: hai hàng, đầu tròn, vàng nhạt
    P_ = []
    for r in np.linspace(r0, r1, n):
        u = UON[k]*float(ss(np.array([r]), .02, .1)[0])*(1 if r < .115 else .5)
        for s in (-1, 1): t = np.array(P0(k, r+s*.0016, u+s*.0042)); P_ += [cap(tuple(t-[0, .012, 0]), tuple(t-[0, .0255, 0]+D[k]*.0012), .0019, .0017), ball(tuple(t-[0, .0262, 0]+D[k]*.0012), .0026)]
    F.part('chan', field(P_, k=.0008), lambda P, m: mix('#ffd45c', '#fff6cc', ss(-P[:, 1], -.010, .001)), j, tris=int(n*2*44), voxel=.00085, cull=False, occl=False, density=.8)
@A('saoxanh', J, tall=.06, reach=.17, elev=52, azim=-6)
def f(F):
    body = [ell((0, H+.001, 0), .036, .0195, .036)]+[p for k in range(4) for p in tay(k)]+[cap(P0(4, 0), P0(4, .030), .0205, .0190)]
    F.part('than', field(body, k=.018, carve=[p for k in range(4) for p in ranh(k, .138)]+[cap(tuple(np.array(P0(4, .01))-[0, .0195, 0]), tuple(np.array(P0(4, .036))-[0, .0195, 0]), .0062, .005)], kc=.003, disp=lambda P: .0005*nz3(P, 95, 4)), da(0), 'than', weights=nang, tris=2700, voxel=.0021, tint=(.60, .66, .85), density=1.1)
    F.part('moi', field(tay(4, .034, .93), k=.010, carve=ranh(4, .138), kc=.003, disp=lambda P: .0004*nz3(P, 95, 4)), da(1), 't5', tris=700, voxel=.0020, tint=(.62, .72, .88), density=1.2)
    for k in range(4): chan(F, k, .030, .084, 6, f'c{k+1}'); chan(F, k, .094, .134, 5, f'e{k+1}')
    chan(F, 4, .042, .132, 9, 'c5')
A.run()
