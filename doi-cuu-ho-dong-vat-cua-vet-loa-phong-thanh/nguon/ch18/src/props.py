import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch18/src/_raw/props')
@P('nhay', elev=10, azim=-20)
def f():   # lớp nhầy mỏng ôm quanh thân cá (cùng hình với cahe, dày thêm một chút)
    e = .0085; b = [((.030, .101, 0), .088, .0535, .0315), ((.080, .102, 0), .050, .0415, .0275), ((.112, .099, 0), .0235, .0235, .0180), ((-.040, .102, 0), .066, .0370, .0225), ((-.082, .103, 0), .022, .0195, .0105)]
    return [sculpt('glassynhay', [([ell(c, x+e, y+e, z+e) for c, x, y, z in b], lambda P_, n: mix(mix('#7ad8f4', '#e8ffff', ss(n[:, 1]*.8+n[:, 2]*.3, -.2, .9)), '#ffffff', ss(np.sin(P_[:, 0]*120+P_[:, 1]*70), .75, .98)*.8))], .0040, tris_max=1200)]
@P('bithu')
def f():   # viên bi gỗ để thử, có sọc
    return [sculpt('bi', [(ball((0, 0, 0), .12), lambda P_, n: mix(mix('#b87a48', '#f0c48c', ss(n[:, 1], -.6, .9)), '#3c80a6', ss(-np.abs(P_[:, 1]-P_[:, 0]*.35), -.030, -.024)))], .009, tris_max=700)]
@P('ke')
def f():   # trụ san hô kê viên bi
    return [sculpt('ke', [([cap((0, .02, 0), (0, .42, 0), .15, .10), ell((0, .47, 0), .16, .06, .16), ell((.08, .06, .05), .14, .08, .12), ell((-.09, .05, .04), .13, .07, .12)], lambda P_, n: mix(mix('#c86c80', '#ffd8c0', ss(n[:, 1]+nz3(P_, 9)*.3, -.3, .9)), '#fff4e0', ss(P_[:, 1], .45, .50)*.8))], .018, tris_max=800)]
def dia(col, col2): return [cyl((0, 0, -.016), (0, 0, .014), .150, .150)], col, (ring((0, 0, 0), .150, .021, 'z', 28), col2)   # thẻ tròn có vành
@P('tkduoi', elev=4, azim=0)
def f():   # thẻ: đuổi cá gặm tua (cá bướm vàng, vòng đỏ gạch chéo)
    a, c, v = dia('#e8f8ff', '#e83c3c'); ca = [([ell((-.005, 0, .026), .066, .056, .018), cap((.045, -.003, .026), (.085, -.006, .026), .018, .008), extr([(-.06, 0), (-.10, .045), (-.10, -.045)], .022, (0, 0, .026))], lambda P_, n: mix(mix('#ffd21c', '#ffffff', ss(P_[:, 0], .035, .05)), '#241c28', ss(-np.abs(P_[:, 0]-.030), -.011, -.007)))]
    return [sculpt('the', [(a, c), v]+ca+[([cap((-.098, .098, .045), (.098, -.098, .045), .015)], '#e83c3c')], .0055, tris_max=2000)]
@P('tkquat', elev=4, azim=0)
def f():   # thẻ: quạt nước mới (ba dải sóng xanh)
    a, c, v = dia('#fff6dc', '#2f86c0'); s = [tube([(-.092+.0184*k, q+.017*math.sin(k*1.25), .028) for k in range(11)], .0125) for q in (-.052, 0, .052)]
    return [sculpt('the', [(a, c), v, (s, lambda P_, n: mix('#2f7ec8', '#6cc8f0', ss(P_[:, 0], -.08, .09)))], .0055, tris_max=1900)]
@P('tknha', elev=4, azim=0)
def f():   # thẻ: chỗ trốn an toàn (ngôi nhà)
    a, c, v = dia('#fdeeff', '#8a50d0'); return [sculpt('the', [(a, c), v, (box((0, -.030, .028), .058, .046, .016, .006), '#ffb84c'), (extr([(-.088, .012), (0, .092), (.088, .012)], .040, (0, 0, .028)), '#e8506c'), (box((0, -.044, .046), .018, .030, .006, .004), '#7a3c8c')], .0055, tris_max=1500)]
P.run()
