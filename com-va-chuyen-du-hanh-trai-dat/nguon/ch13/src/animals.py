# Lưỡng cư thời Than Đá: đầu dẹt rộng như cái xẻng, mắt lồi trên đỉnh đầu, thân mập, bốn chân ngắn (trước bốn ngón, sau năm ngón), đuôi dài. Đầu hướng +x, chân chạm y = 0.
import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch13')
VA, KH, CT = (.046, .040), (.050, .024, .058), (.062, .0062, .066); HO, GO, CC = (-.050, .038), (-.044, .022, .056), (-.060, .0062, .066); DX = [-.070, -.108, -.146]; YB = .044
J = dict(root=(None, (0,0,0)), than=('root', (0,YB,0)), dau=('than', (.066,.050,0)), hong=('dau', (.088,.030,0)), duoi1=('than', (DX[0],YB,0)), duoi2=('duoi1', (DX[1],YB,0)), duoi3=('duoi2', (DX[2],YB,0)))
for q, s in (('A',1), ('B',-1)): J['vai'+q] = ('than', (*VA, s*.026)); J['hongchan'+q] = ('than', (*HO, s*.022)); J['mat'+q] = ('dau', (.103,.064,s*.0215))
def da(P, n):      # da ẩm: vàng nghệ, mảng lam thẫm, đốm cam, bụng kem
    k = mix('#f0a838', '#ffd458', ss(nz3(P, 42, 3, 2)+n[:,1]*.25, -.35, .6)); k = over(k, '#2c6c80', ss(nz3(P, 46, 9), .14, .26)*.92); k = over(k, '#f07848', ss(nz3(P, 92, 5), .38, .46)*ss(n[:,1], -.1, .5)*.9); k = mix(k, '#fbe4b8', ss(-n[:,1]+(.030-P[:,1])*14, .15, .85)*.95); k = mix(k, '#fffbe0', ss(n[:,1]*.8+n[:,2]*.35-n[:,0]*.2+nz3(P, 30, 7)*.15, .93, 1.08)*.45); return shade(k, n, '#4a5478', .20)
ym = lambda P: .0395+.0085*ss(np.abs(P[:,2]), .016, .040)
@A('luongcu', J, tall=.13, reach=.20, azim=38, elev=18, q=74)
def f(F):
    nm = ['than', 'duoi1', 'duoi2', 'duoi3']; W = chain(nm, 0, [-.045]+DX)
    F.part('than', field([ell((.040,.046,0), .042,.0290,.0330), ell((-.012,.046,0), .050,.0300,.0345), cap((-.050,.044,0), (-.108,.036,0), .0240,.0140), cap((-.108,.036,0), (-.180,.028,0), .0140,.0035)], k=.016), da, 'than', weights=W, tris=1500, voxel=.0024)
    def fin(P): x = P[:,0]; t = np.clip((-.050-x)/.135, 0, 1); top = .064-.006*t+.008*np.sin(np.pi*t)-.030*ss(t,.55,1)**2; return np.maximum(np.maximum((P[:,1]-top)*.8, .030-P[:,1]), np.maximum(np.maximum(x+.040, -.186-x), np.abs(P[:,2])-.0032))
    F.part('vay', field([sdf(fin)]), lambda P, n: mix('#2c7c88', '#ffb060', ss(P[:,1], .046, .068)), 'than', weights=W, tris=420, voxel=.0019, box=((-.190,.022,-.006), (-.036,.078,.006)), cull=False, occl=False)
    hd = field([ell((.104,.0450,0), .046,.0195,.0470), ell((.126,.0430,0), .030,.0160,.0370), ell((.074,.0450,0), .026,.0250,.0320)], k=.016)
    def md(P, n):
        k = da(P, n); k = over(k, '#ff9c8c', ss(1-np.hypot((P[:,0]-.128)/.012, (P[:,1]-.0465)/.0080), 0, .9)*(np.abs(P[:,2]) > .026)*.75); k = over(k, '#3c3a50', ss(-np.abs(P[:,1]-ym(P)), -.0017, -.0006)*(P[:,0] > .094))
        for s in (1,-1): k = over(k, '#2c4a5c', ss(-np.hypot(P[:,0]-.150, np.hypot(P[:,1]-.0520, P[:,2]-s*.0110)), -.0026, -.0015))
        return k
    F.part('dau', hd, md, 'dau', tris=1500, voxel=.0019, density=1.8)
    F.part('hong', field([ell((.098,.0310,0), .024,.0105,.0270)]), lambda P, n: mix('#f4d0a0', '#fff0cc', ss(n[:,2]+n[:,0], -.5, 1)), 'hong', tris=260, voxel=.0026, cull=False, occl=False)
    for s, q in ((1,'A'), (-1,'B')):
        F.part('goimat', field([ell((.102,.0615,s*.0215), .0180,.0140,.0155)]), da, 'dau', tris=240, voxel=.0020, cull=False); eye3(F, (.1085,.0745,s*.0240), .0142, 'mat'+q, '#3cb0a0', s, ring='#e89c38', look=(.62,.10), tris=320)
        S, K1, C1 = (VA[0],VA[1],s*.024), (KH[0],KH[1],s*KH[2]), (CT[0],CT[1],s*CT[2]); H1, G1, D1 = (HO[0],HO[1],s*.020), (GO[0],GO[1],s*GO[2]), (CC[0],CC[1],s*CC[2])
        ngon = lambda c, A_, L: [cap((c[0]+math.cos(a)*.005, c[1]-.001, c[2]+s*math.sin(a)*.005), (c[0]+math.cos(a)*L, .0032, c[2]+s*math.sin(a)*L), .0040,.0030) for a in np.radians(A_)]
        F.part('tay', field([cap(S, K1, .0150,.0115), cap(K1, C1, .0110,.0085), ell((C1[0]+.003,C1[1],C1[2]), .0125,.0058,.0118)]+ngon(C1, (-42,-4,34,72), .023), k=.005), da, 'vai'+q, tris=620, voxel=.0019, cull=False)
        F.part('chan', field([cap(H1, G1, .0165,.0125), cap(G1, D1, .0120,.0088), ell((D1[0],D1[1],D1[2]), .0130,.0058,.0122)]+ngon(D1, (-20,16,52,88,124), .023), k=.005), da, 'hongchan'+q, tris=660, voxel=.0019, cull=False)
A.run()
