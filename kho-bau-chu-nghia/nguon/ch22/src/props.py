# đồ vật chương 22 · Chậm mà chắc
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
from chu3d import chu
P = Props('/home/user/book/ch22/src/_raw/props')
CR = '#fff6e2'
# rộng, cao, sâu, màu, màu sáng: to → nhỏ
KH = [(.46,.135,.36,'#3b8db6','#7cc4e0'), (.39,.125,.32,'#ec6c56','#ffa488'), (.32,.115,.28,'#f2b53a','#ffdc80'), (.26,.105,.24,'#55b07c','#a0dca4'), (.20,.100,.20,'#9a7ad0','#c8b0ee'), (.15,.115,.15,'#f08a3c','#ffbe7c')]
def van(c, h, k): return lambda P, n: mix(mix(c, h, ss(n[:,1], .1, .95)*.75), h, ss(np.sin(P[:,1]*150+np.sin(P[:,0]*14+k)*2.2+P[:,2]*20), .55, .95)*.30)
def hinh(k, z, s):      # hình nổi ở mặt trước mỗi khối
    if k == 0: return [extr(star(s,s*.48), .012, (0,0,z))]
    if k == 1: return [ell((-s*.42,s*.22,z), s*.56,s*.56,.009), ell((s*.42,s*.22,z), s*.56,s*.56,.009), extr([(-s*.88,s*.02), (0,-s*.95), (s*.88,s*.02), (0,s*.4)], .012, (0,0,z))]
    if k == 2: return [ell((0,0,z), s*.5,s*.5,.011)]+[ell((s*.86*math.cos(a),s*.86*math.sin(a),z), s*.20,s*.20,.009) for a in np.arange(0,6.2,math.pi/4)]
    if k == 3: return [ell((0,0,z), s*.95,s*.52,.009,(0,0,28)), cap((-s*.9,-s*.5,z), (-s*1.2,-s*.72,z), .006)]
    if k == 4: return [ell((0,0,z), s*.8,s*.8,.010)]
    return [extr([(-s*.8,-s*.6), (s*.8,-s*.6), (0,s*.85)], .012, (0,0,z))]
for k, (w, h, d, c, c2) in enumerate(KH):
    def f(k=k, w=w, h=h, d=d, c=c, c2=c2):
        z = d/2+.002; s = h*.33; parts = [(box((0,0,0), w/2, h/2, d/2, .016), van(c, c2, k)), (hinh(k, z, s), CR if k != 4 else '#ffe48c')]
        if w > .22: parts.append(([ell((q*(w/2-.045),0,z-.001), .014,.014,.008) for q in (-1,1)], CR))
        return sculpt('khoi', parts, .0062 if w > .3 else .0046, tris_max=1300 if w > .3 else 1000, clay_amp=.0004)
    P(f'khoi{k}')(f)
def tranh():      # tháp sáu khối đứng vững trên thảm, hạt giống sáng trên đỉnh
    y, T = -.150, []
    for w, h, c in ((.26,.050,'#3b8db6'), (.215,.046,'#ec6c56'), (.172,.044,'#f2b53a'), (.134,.040,'#55b07c'), (.098,.038,'#9a7ad0'), (.066,.038,'#f08a3c')): T.append((box((0,y+h/2,.016), w/2,h/2-.001,.018,.007), grad(c, mix(c, '#ffffff', np.array([.45]))[0] if 0 else c, y, y+h))); y += h
    return [(ell((0,.045,-.004), .235,.235,.010), grad('#ffeec8', '#a8dcec', -.10, .25)), (ell((0,-.160,-.002), .226,.080,.010), '#f0948a'), (ell((0,-.160,.004), .165,.050,.010), '#fff2dc')]+T+[(ell((0,y+.026,.020), .020,.027,.014), '#ffd84c'), ([extr(star(.018,.007), .008, (q*.075,y+.020+.018*abs(q),.012)) for q in (-1,1)], '#fff6d0'),
        ([ell((-.13,.175,.004), .046,.018,.008), ell((.135,.150,.004), .040,.016,.008)], '#ffffff')]
trang5(P, 22, tranh)
@P('tau')
def f():      # tàu gỗ chạy vòng trên đường ray treo; bán kính 1.15, trục ở giữa
    R, S = 1.15, []; q = lambda a, r, y: (r*math.sin(a), y, r*math.cos(a))
    def toa(a, c, c2, dau=False):
        yaw = math.degrees(a); O = q(a, R, 0); ca, sa = math.cos(a), math.sin(a); L = lambda u, y, o: (O[0]+u*ca+o*sa, y, O[2]-u*sa+o*ca)      # u dọc đường ray, o ra ngoài
        p = [(box(L(0,.105,0), .150,.035,.075,.012,(0,yaw,0)), c2), ([cyl(L(u,.055,.078), L(u,.055,.096), .045) for u in (-.09,.09)]+[cyl(L(u,.055,-.096), L(u,.055,-.078), .045) for u in (-.09,.09)], '#7a5a50'), ([ell(L(u,.055,.100), .018,.018,.018) for u in (-.09,.09)], '#ffd860')]
        if dau: p += [(cap(L(.0,.195,0), L(.125,.195,0), .062), c), (box(L(-.085,.235,0), .062,.095,.070,.012,(0,yaw,0)), c), (box(L(-.085,.345,0), .080,.016,.088,.010,(0,yaw,0)), c2), (box(L(-.085,.265,.066), .034,.034,.010,.006,(0,yaw,0)), '#d8f0fa'), (cyl(L(.095,.24,0), L(.095,.335,0), .022,.034), '#ffd860')]
        else: p += [(box(L(0,.185,0), .135,.055,.068,.014,(0,yaw,0)), c), ([ball(L(u,.255,0), .046) for u in (-.075,.0,.075)], c2)]
        return p
    for i, (c, c2, d) in enumerate((('#e8604c','#3b8db6',True), ('#f2b53a','#ec6c56',False), ('#55b07c','#f2b53a',False), ('#4f9ac4','#ff9c84',False))): S += toa(-i*.315, c, c2, d)
    return sculpt('doan', S, .0130, tris_max=3000, clay_amp=.0004)
@P('vo')
def f():      # quyển vở lớn dựng nghiêng trên giá: ba phép tính, hai chỗ viết vội sai; chỗ đúng và dấu dò ẩn sẵn
    A_ = -24; ng = lambda ob: (ob.data.transform(Matrix.Rotation(math.radians(A_), 4, 'X')), ob.data.update(), ob)[2]; Z = .020; Y = (.395, .255, .115); MU, DO, XA = '#35507c', '#e0503c', '#2f9a58'
    bia = sculpt('bia', [(box((0,.255,0), .335,.262,.010,.014), '#e8705c'), (box((0,.255,.010), .312,.240,.009,.008), '#fffdf4'), ([box((0,y-.052,.0190), .290,.0022,.0012,.001) for y in Y], '#a8c8e4'), (box((-.262,.255,.0190), .0022,.236,.0012,.001), '#f0a098'), ([ring((-.28+.112*i,.515,.004), .018,.0055, axis='x', n=14) for i in range(6)], '#8a9cb0')], .0062, tris_max=1500, clay_amp=.0002)
    T = [ng(bia)]; C = lambda n, t, x, y, c, s=.118: ng(chu(n, t, s, .010, (x, y-s*.33, Z), c))
    T += [C('t1', '3 + 2 =', -.088, Y[0], MU), C('t2', '2 + 2 =', -.088, Y[1], MU), C('t3', '4 + 3 =', -.088, Y[2], MU), C('k1', '5', .122, Y[0], MU), C('s2', '5', .122, Y[1], MU), C('s3', '6', .122, Y[2], MU), C('d2', '4', .122, Y[1], XA), C('d3', '7', .122, Y[2], XA)]
    for i, y in enumerate(Y): T.append(ng(sculpt(f'dau{i+1}', [([cap((.200,y,Z+.004), (.226,y-.032,Z+.004), .0095), cap((.226,y-.032,Z+.004), (.284,y+.040,Z+.004), .0095)], DO)], .0050, tris_max=260, clay_amp=0)))
    return T
@P('but')
def f(): return sculpt('but', [(cap((0,.030,0), (0,.200,0), .0115, .0115), '#3b8db6'), (cap((0,.004,0), (0,.030,0), .0022, .0110), '#ffe2b8'), (ball((0,.206,0), .0130), '#f08a94')], .0040, tris_max=420)
P.run()
