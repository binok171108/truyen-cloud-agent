import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch14')
def long_(P, n, f=330, warm=.0):   # lông kem có sợi, chỗ khuất ngả xanh tuyết
    s = nz3(P*np.array([.34, 1, .8]), f, 3, 2); c = mix('#fffcf4', '#e2cda6', ss(s, -.4, .9)*.46+warm); c = mix(c, '#ffffff', ss(nz3(P*np.array([.3, 1, 1]), f*1.5, 9), .2, .8)*.5); return mix(c, '#7f97c6', ss(-n[:, 1], -.15, .95)*.42)
rl = lambda a, f=95: (lambda P: a*nz3(P*np.array([.5, 1, .9]), f, 5, 2))
def khop(L, T, H):   # L dài thân · T cỡ chân · H cỡ đầu; trả về khớp và hàm vẽ
    X = lambda x: x*L; Y = lambda y: y*T; O = np.array([X(.108), Y(.160), 0]); q = lambda x, y, z=0: (O[0]+x*H, O[1]+y*H, z*H)
    J = dict(root=(None, (0, 0, 0)), than=('root', (0, Y(.12), 0)), co=('than', (X(.062), Y(.140), 0)), dau=('co', tuple(O)), ham=('dau', q(.020, -.012)), taiA=('dau', q(-.006, .018, .015)), taiB=('dau', q(-.006, .018, -.015)), miA=('dau', q(.027, .0085, .0145)), miB=('dau', q(.027, .0085, -.0145)), duoi=('than', (X(-.120), Y(.138), 0)))
    for s, a in ((1, 'A'), (-1, 'B')): J['truoc'+a] = ('than', (X(.055), Y(.108), s*.026)); J['cotruoc'+a] = ('truoc'+a, (X(.055), Y(.055), s*.028)); J['sau'+a] = ('than', (X(-.080), Y(.110), s*.026)); J['cosau'+a] = ('sau'+a, (X(-.088), Y(.050), s*.029))
    def f(F):
        F.part('than', field([ell((X(-.066), Y(.130), 0), .062*L, .050, .046), ell((X(-.005), Y(.126), 0), .070*L, .046, .044), ell((X(.050), Y(.128), 0), .044*L, .046, .042), ell((X(-.095), Y(.122), 0), .034*L, .040, .038)], k=.03, disp=rl(.0016)), long_, 'than', tris=1700, voxel=.0026)
        F.part('co', field([cap((X(.045), Y(.134), 0), tuple(O+np.array([-.004, .001, 0])), .037, .0245*H**.6)], k=.02, disp=rl(.0014)), long_, None, tris=700, voxel=.0023, weights=blend('than', 'co', 0, X(.045), X(.078)))
        def dau(P, n):
            x, y, z = (P[:, 0]-O[0])/H, (P[:, 1]-O[1])/H, P[:, 2]/H; c = long_(P, n, 420); c = over(c, '#c9b59a', ss(x, .048, .066)*.35); c = over(c, '#4a4048', soft(np.abs(y+.0142-7.5*(x-.048)**2)-.0009, .0007)*(x > .022)*(x < .068)*.85); return over(c, '#5c5058', soft(e2(x, y, .0275, .0070, .0086, .0076), .0014)*(np.abs(z) > .008)*.55)
        F.part('dau', field([ell(q(.006, .004), .0265*H, .0225*H, .0225*H), cap(q(.024, .000), q(.060, -.0060), .0165*H, .0105*H), ell(q(.022, .010), .015*H, .010*H, .014*H)], k=.012*H, disp=rl(.0007, 150)), dau, 'dau', tris=1200, voxel=.0017*H**.5, density=1.7)
        F.part('ham', field([cap(q(.016, -.013), q(.054, -.0165), .0098*H, .0064*H)], k=.004), lambda P, n: long_(P, n, 420), 'ham', tris=260, voxel=.0017)
        F.part('mui', field([ell(q(.0695, -.0010), .0062*H, .0056*H, .0082*H), ell(q(.0675, -.0050), .0044*H, .0050*H, .0040*H)], k=.004*H), lambda P, n: mix('#241d28', '#7c7690', ss(n[:, 1], .55, .98)*.8), 'dau', tris=300, voxel=.0011*H, density=1.6)
        for s, a in ((1, 'A'), (-1, 'B')):
            eye3(F, q(.0275, .0078, s*.0146), .0068*H, 'dau', '#4a2c20', s, ring='#4c4048', look=(.3, .25), tris=230)
            F.part('nham', field([ell(q(.0275, .0080, s*.0152), .0082*H, .0082*H, .0064*H)]), lambda P, n: long_(P, n, 420, .12), 'mi'+a, tris=130, voxel=.0011*H, cull=False, occl=False)
            F.part('tai', field([ell(q(-.0075, .0245, s*.0165), .0052*H, .0098*H, .0098*H, (s*-14, s*20, 0))]), lambda P, n: mix(long_(P, n, 420), '#5a4c58', ss(n[:, 0], .35, .8)*.75), 'tai'+a, tris=220, voxel=.0013*H, cull=False)
            wf = lambda j, c, y0: (lambda P: (lambda t: {j: t, c: 1-t})(ss(P[:, 1], y0-.012, y0+.012)))
            mau = lambda P, n: over(long_(P, n), '#d8bf92', ss(-P[:, 1], -.030, -.006)*.35)
            F.part('truoc', field([cap((X(.053), Y(.112), s*.024), (X(.056), Y(.055), s*.028), .0300, .0195), cap((X(.056), Y(.055), s*.028), (X(.060), .016, s*.029), .0190, .0170), ell((X(.069), .0105, s*.029), .0270, .0112, .0195)], k=.012, disp=rl(.0010)), mau, None, tris=760, voxel=.0022, weights=wf('truoc'+a, 'cotruoc'+a, Y(.055)))
            F.part('sau', field([ell((X(-.078), Y(.102), s*.026), .037*L, .042*T, .0255), cap((X(-.086), Y(.070), s*.028), (X(-.092), .016, s*.029), .0235, .0165), ell((X(-.081), .0105, s*.029), .0280, .0112, .0190)], k=.014, disp=rl(.0010)), mau, None, tris=780, voxel=.0022, weights=wf('sau'+a, 'cosau'+a, Y(.055)))
            for x0, j in ((X(.069)+.0245, 'cotruoc'), (X(-.081)+.0255, 'cosau')): F.part('vuot', field([cap((x0-.002-.0035*abs(k), .0105, s*.029+k*.0072), (x0+.0055-.0035*abs(k), .0030, s*.029+k*.0078), .0024, .0011) for k in (-2, -1, 0, 1, 2)]), '#2c2430', j+a, tris=240, voxel=.0010, cull=False, occl=False)
        F.part('duoi', field([ell((X(-.124), Y(.132), 0), .010, .015, .010, (0, 0, -18))]), long_, 'duoi', tris=150, voxel=.0018, cull=False)
    return J, f
J, f = khop(1, 1, 1.12); A('gau', J, tall=.23, reach=.20, azim=-28, q=78)(f)
J, f = khop(.74, .86, 1.24); A('gaucon', J, tall=.22, reach=.18, tex=512, azim=-28, q=80)(f)
JH = dict(root=(None, (0, 0, 0)), dau=('root', (.055, .045, 0)), duoi=('root', (-.10, .025, 0)))
@A('haicau', JH, tall=.11, reach=.17, tex=512, azim=-28)
def f(F):   # hải cẩu nằm phơi trên băng
    def c(P, n): k = ss(nz3(P, 60, 4), .28, .42); r = mix('#7c8ca4', '#b9c4d0', ss(-n[:, 1], -.4, .5)); return over(r, '#465268', k*.8*(n[:, 1] > -.3))
    F.part('than', field([ell((-.010, .036, 0), .070, .034, .038), ell((-.065, .028, 0), .045, .022, .025), cap((.03, .042, 0), (.075, .058, 0), .029, .020)], k=.02), c, 'root', tris=700, voxel=.0024)
    F.part('dau', field([ell((.086, .066, 0), .023, .020, .020), ell((.104, .061, 0), .011, .009, .012)], k=.008), c, 'dau', tris=420, voxel=.0018)
    F.part('mui', field([ell((.1145, .064, 0), .0035, .003, .0045)]), '#1c1a24', 'dau', tris=80, voxel=.001)
    for s in (1, -1): eye3(F, (.096, .0715, s*.0145), .0055, 'dau', '#2c2230', s, tris=170); F.part('vay', field([ell((.022, .014, s*.040), .024, .005, .013, (0, s*-26, 0))]), '#5c6a82', 'root', tris=130, voxel=.0016, cull=False); F.part('vaysau', field([ell((-.118, .022, s*.012), .024, .006, .011, (0, s*24, 0))]), '#5c6a82', 'duoi', tris=130, voxel=.0016, cull=False)
# ───────── khối cắt bộ áo ấm, đúng tỉ lệ: cơ 5 · mỡ 8 · da mỏng · lông lót 5 (· lông ngoài 15 ở props.py). 1 cm = .0168
U_ = .0168; W_, D_ = .24, .125; J0 = dict(root=(None, (0, 0, 0)))
kh = lambda h, dw=0, r=.010, **k: field([box((0, h/2, 0), W_+dw, h/2, D_+dw, r)], **k)
@A('lopco', J0, tall=.12, reach=.27, tex=512, azim=-24, elev=22)
def f(F):
    def c(P, n): t = P[:, 1]*150+2.2*nz3(P*np.array([.35, 1, .35]), 26, 2); v = np.abs((t/3.0) % 1-.5)*2; r = mix('#f08a8c', '#d85a68', ss(nz3(P*np.array([.15, 1, 1]), 160, 4), -.2, .8)); return mix(r, '#ffd0c4', ss(v, .80, .97)*.75)
    F.part('khoi', kh(5*U_, disp=lambda P: .0015*nz3(P*np.array([.3, 1, 1]), 60, 3)), c, 'root', tris=900, voxel=.005, density=1.2)
@A('lopmo', J0, tall=.17, reach=.27, tex=512, azim=-24, elev=22)
def f(F):
    def o(P):   # từng hạt mỡ tròn
        Q = P*42+.35*np.stack([nz3(P, 30, k) for k in (1, 2, 3)], 1); I = np.floor(Q); b1 = np.full(len(P), 9.); b2 = b1.copy()
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for k in (-1, 0, 1):
                    C = I+[i, j, k]; v = np.sin(C @ np.array([[127.1, 269.5, 113.5], [311.7, 183.3, 271.9], [74.7, 246.1, 124.6]]))*43758.5453; R = np.linalg.norm(Q-(C+.5+.36*((v-np.floor(v))*2-1)), axis=1); m = R < b1; b2 = np.where(m, b1, np.minimum(b2, R)); b1 = np.where(m, R, b1)
        return b2-b1
    F.part('khoi', kh(8*U_, disp=lambda P: -.0028*ss(-o(P), -.22, 0)), lambda P, n: (lambda e: mix(mix('#f0b84c', '#ffe08c', ss(e, .02, .22)), '#fff6cc', ss(e, .25, .7)*.8))(o(P)), 'root', tris=2200, voxel=.0045, density=1.2)
@A('lopda', J0, tall=.05, reach=.27, tex=512, azim=-24, elev=22)
def f(F): F.part('da', kh(.0155, .004, .006), lambda P, n: mix(mix('#2a2430', '#4c4658', ss(n[:, 1], .2, 1)*.7), '#8c88a4', ss(nz3(P, 210, 5), .35, .6)*ss(n[:, 1], .5, 1)*.5), 'root', tris=700, voxel=.004)
@A('dahong', J0, tall=.05, reach=.27, tex=512, azim=-24, elev=22)
def f(F): F.part('da', kh(.0155, .010, .006), lambda P, n: mix('#f7a3ae', '#ffd3d3', ss(n[:, 1]+.4*nz3(P, 60, 5), .1, 1)*.8), 'root', tris=700, voxel=.004)
@A('loplot', J0, tall=.12, reach=.27, tex=512, azim=-24, elev=22)
def f(F):   # lông lót ngắn, dày như len
    w = lambda P: nz3(np.stack([P[:, 0]*150+.42*np.sin(P[:, 1]*260+P[:, 0]*90), P[:, 1]*16, P[:, 2]*150], 1), 1, 6, 2)
    F.part('len', kh(5*U_, -.003, .012, disp=lambda P: .0050*w(P)+.004*nz3(P, 55, 8)*(P[:, 1] > .07)), lambda P, n: mix(mix('#cbb288', '#f8ecd2', ss(w(P), -.8, .05)), '#fffaf0', ss(w(P)+n[:, 1]*.3, .2, .8)), 'root', tris=2600, voxel=.0040, density=1.2)
A.run()
