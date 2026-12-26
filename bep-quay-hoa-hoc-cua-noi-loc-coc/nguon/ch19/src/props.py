import sys; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, '/home/user/book/ch19/src')
from claylib import *
import claylib, net, os
P = Props('/home/user/book/ch19/src/_raw/props')
W1, W2, CR = wood('#e8bc84', '#b8855a'), wood('#c8925c', '#94643f', axis=1), '#fffaf0'
BL, TE, CO, YE, INKC, SUA = '#3c80a6', '#458a88', '#e8705c', '#ffcf4c', '#3a3450', '#fffef8'
PAL = ('#f27a6a', '#ffd06c', '#7cc0dc', '#fff0d8', '#8cc88c', '#5a9cc0', '#f2a0b8', '#b49ad8')
def raw(name, parts, pivot=None, res=.5, ang=38, jit=.012):   # khối cạnh nét, không remesh
    out = []
    for prims, col in parts:
        claylib.RES = res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new('r'); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new('r', me))
        paint(ob, colfn(col), ao=0, jitter=jit); shade_smooth(ob); me.set_sharp_from_angle(angle=math.radians(ang)); vmat(ob, 'r'); out.append(ob)
    return fuse(name, out, pivot)
def el(c, a, b, d, col, us=12, vs=8):
    def f(u, v): t = v*math.pi; q = u*2*math.pi; return np.stack([c[0]+a*np.sin(t)*np.cos(q), c[1]-b*np.cos(t), c[2]+d*np.sin(t)*np.sin(q)], 1)
    return grid('e', f, us, vs, col, flip=True, jitter=0)
def lat(name, segs, us=26, c=(0, 0, 0), pivot=None):
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*2*math.pi; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=True, jitter=0))
    return fuse(name, out, pivot)
def sang(c0, c1, k=.0): return lambda P_, n: mix(c0, c1, ss(n[:, 1]*.55+n[:, 2]*.5-n[:, 0]*.25+k, -.4, .95))
def nap_go(y0=0): return [sculpt('nap', [(cyl((0, y0, 0), (0, y0+.030, 0), .090, .088), W1), (ring((0, y0+.012, 0), .090, .008), '#4a94b0'), (ell((0, y0+.046, 0), .026, .020, .026), CO)], .0052, tris_max=700, ao=.1)]
# ── hũ sữa thủy tinh: vo trong mờ, sữa lỏng / sữa chua / sữa bỏ quên vón cục
R, H = .085, .20
@P('husua', elev=10, azim=0)
def f():
    q = R*.92; vo = lat('glass_vo', [([(0, .002), (R*.92, .002), (R, .016), (R, H-.03), (R*.86, H-.008), (R*.86, H)], '#d4f0fa')], 24); vien = lat('vien', [([(R*1.01, .160), (R*1.02, .163), (R*1.02, .174), (R*1.01, .177)], CO), ([(R*.88, H-.004), (R*.92, H), (R*.88, H+.004)], '#e8f8fc')], 24)
    sua = lat('sua', [([(0, .008), (q*.9, .008), (q, .02), (q, .150)], SUA), ([(q, .150), (0, .152)], '#ffffff')], 24); r = random.Random(4)
    k_ = [el((q*.70*math.cos(a), .088+.022*(k % 3)+.006*r.random(), q*.70*math.sin(a)), *([.017+.005*r.random()]*3), '#fffdf4' if k % 2 else '#f6efd4', 8, 5) for k, a in enumerate(np.linspace(0, 2*math.pi, 15)[:-1])]+[el((.028*math.cos(a), .142, .028*math.sin(a)), .024, .024, .024, '#fffdf4', 8, 5) for a in (0, 2, 4)]
    return [vo, vien, sua, fuse('von', [lat('w', [([(0, .008), (q*.9, .008), (q*.96, .02), (q*.96, .112)], '#dfd68e'), ([(q*.96, .112), (0, .114)], '#ece4a8')], 24)]+k_)]
@P('naphu', elev=20)
def f(): return nap_go()
def tuong_chan(P_, n):   # ô vải quanh hũ
    a = (np.arctan2(P_[:, 2], P_[:, 0])/(2*math.pi) % 1)*10; i = np.floor(a+1e-6).astype(int); j = (P_[:, 1] > .088).astype(int); return np.array([hexrgb(PAL[(k*3+m*5) % 8]) for k, m in zip(i % 10, j)])
@P('chanu', elev=16, azim=0)
def f():   # chăn bông quấn quanh hũ, thắt nơ; lòng rỗng rộng hơn hũ
    pf = [(.094, .004), (.120, .0), (.140, .02), (.147, .055), (.140, .0875), (.140, .0885), (.146, .125), (.136, .158), (.118, .172), (.096, .165), (.094, .10)]
    q = np.array(pf); us = sorted([k/10+e for k in range(10) for e in (.002, .05, .098)]); n = len(q)
    def g(u, v): t = v*(n-1); a = u*2*math.pi; r = np.interp(t, range(n), q[:, 0]); r = r+(.010*np.abs(np.sin(a*5))-.006)*(r > .125); return np.stack([r*np.cos(a), np.interp(t, range(n), q[:, 1]), r*np.sin(a)], 1)
    return [fuse('chan', [grid('c', g, us, n, tuong_chan, flip=True, jitter=0), sculpt('no', [([ring((0, .088, 0), .148, .008, n=26)]+[ell((s*.034, .094, .160), .034, .022, .014, (0, 0, s*18)) for s in (-1, 1)]+[ball((0, .088, .164), .014)]+[cap((s*.008, .082, .162), (s*.034, .030, .166), .010, .013) for s in (-1, 1)], CO)], .0062, tris_max=900, ao=.1)])]
@P('changap', elev=26)
def f():   # chăn gấp vuông vắn
    o = []
    for k, (c, w) in enumerate((('#5a9cc0', .150), ('#fff0d8', .146), ('#f27a6a', .150), ('#ffd06c', .144))): o.append(([box((.002*(k % 2), .018+.030*k, 0), w, .017, .105, .014)], c))
    return raw('chan', o+[([box((-.10+.066*i, .1255, -.052+.052*j), .030, .0035, .023, .003)], PAL[(i*3+j*5+2) % 8]) for i in range(4) for j in range(3)], res=.45)
@P('thungrac', elev=16)
def f():   # thùng rác có nắp, miệng rộng hơn hũ
    return [fuse('t', [lat('a', [([(0, .01), (.15, .0), (.172, .40)], sang('#3c7c98', '#7cc0d4')), ([(.172, .40), (.182, .402), (.182, .418), (.158, .418)], CR), ([(.158, .418), (.140, .06), (0, .05)], '#4a6c84')], 26)]), sculpt('nap', [(cyl((0, .418, 0), (0, .440, 0), .186, .176), CO), (ell((0, .452, 0), .05, .018, .03), CR)], .010, tris_max=500, pivot=(0, .425, -.182), ao=.1)]
@P('chen', elev=30, azim=0)
def f():   # khay ba chén trống, mỗi thìa đầy một chén
    x_ = (-.17, 0, .17); o = [raw('khay', [([box((0, .012, 0), .27, .012, .105, .02)], W1)], res=.4)]+[lat('c', [([(0, .024), (.040, .024), (.066, .054), (.074, .088)], c), ([(.074, .088), (.069, .088), (.050, .046), (0, .036)], CR)], 20, (x, 0, 0)) for x, c in zip(x_, ('#5a9cc0', CO, '#8cc88c'))]
    return [fuse('khay', o)]+[fuse(f's{k+1}', [lat('s', [([(.066, .076), (.050, .082), (.040, .080), (.024, .096), (0, .100)], SUA)], 18, (x, 0, 0)), el((x-.02, .092, .026), .016, .014, .016, '#f0506c', 8, 5), el((x+.022, .092, .02), .012, .011, .012, '#4a78c8', 8, 5), el((x+.002, .098, -.024), .012, .011, .012, '#4a78c8', 8, 5)], (x, .08, 0)) for k, x in enumerate(x_)]
@P('muong', elev=20)
def f(): return sculpt('m', [(cap((0, .02, 0), (.02, .27, 0), .010, .013), W2), (ell((0, .012, 0), .034, .020, .028), W1), (ell((0, .026, 0), .028, .016, .023), SUA)], .0052, tris_max=700, ao=.1)
@P('banhcun', elev=26)
def f():   # bánh xương riêng của Cún Bơ
    return raw('b', [([lathe([(0, 0), (.09, 0), (.12, .035), (.11, .038), (.07, .014), (0, .014)], n=22)], '#7cc0dc'), ([cap((-.045, .040, .0), (.045, .040, .0), .018)]+[ball((s*.055, .042, q*.016), .019) for s in (-1, 1) for q in (-1, 1)], '#e0a45c')], res=.55)
# ── thảo nguyên: xô gỗ, men cái, chăn dạ, nhiệt kế tròn, cầu mặt trời
@P('xogo', elev=24, azim=0)
def f():
    van = lambda P_, n: mix('#c08a54', '#ecc48c', ss(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*16), -.85, -.3)*.8+.2*ss(n[:, 0]*-1, -.6, .8))
    than = fuse('xo', [lat('x', [([(0, 0), (.118, 0), (.150, .24)], van), ([(.150, .24), (.153, .246), (.136, .246), (.134, .24)], '#f4d8a8'), ([(.134, .24), (.112, .03), (0, .03)], '#d8a870')], 48)]+[raw('d', [([ring((0, y, 0), r, .008, n=22)], BL)], res=.26) for y, r in ((.045, .125), (.185, .144))]+[raw('t', [([box((s*.150, .262, 0), .016, .036, .034, .008)], W2)], res=.4) for s in (-1, 1)])
    sua = lat('sua', [([(.119, -.004), (.119, 0), (.07, .001), (0, .001)], lambda P_, n: mix('#e4f0f4', '#ffffff', ss(np.sin(np.hypot(P_[:, 0]*1.0, P_[:, 2])*170), -.6, .5)))], 30); set_pivot(sua, (0, 0, 0)); sua.location = Vector(B((0, .190, 0)))
    dac = fuse('dac', [lat('d', [([(.124, -.006), (.126, .004), (.112, .012), (.05, .015), (0, .016)], '#ffecc0')], 30, (0, .192, 0)), raw('x', [([ring((0, .206, 0), .078, .009, n=22), ring((0, .208, 0), .038, .010, n=16), ell((0, .211, 0), .018, .013, .018)], '#fffaf0')], res=.26)], (0, .192, 0))
    r_ = lambda P_, n: np.where((np.abs(((np.arctan2(P_[:, 2], P_[:, 0])/(2*math.pi)*12) % 1)-.5)*.055+.085 > P_[:, 1])[:, None] & (P_[:, 1] > .052)[:, None], hexrgb('#5a9cc0'), hexrgb('#f0785c'))
    vs = [(.158, .0), (.186, .004), (.196, .03), (.196, .052), (.196, .068), (.196, .084), (.196, .098), (.196, .112), (.196, .150), (.184, .176), (.160, .182)]
    chan = fuse('chan', [lat('c', [(vs, lambda P_, n: np.where(((P_[:, 1] > .056) & (P_[:, 1] < .118))[:, None], np.where((np.sin(np.arctan2(P_[:, 2], P_[:, 0])*12) > 0)[:, None], hexrgb('#fff0d8'), hexrgb('#5a9cc0')), hexrgb('#f0785c')))], 48), raw('no', [([ring((0, .140, 0), .197, .009, n=24), ball((0, .140, .204), .016)]+[cap((s*.01, .136, .206), (s*.034, .075, .208), .009, .012) for s in (-1, 1)], YE)], res=.4)], (0, 0, 0))
    return [than, sua, dac, chan]
@P('mui', elev=24)
def f():   # muôi men cái, gốc ở lòng muôi
    return sculpt('m', [(cap((.03, .006, 0), (.20, .13, 0), .010, .013), W2), (ell((0, 0, 0), .046, .030, .040), W1), (ell((0, .016, 0), .040, .022, .035), '#fff6dc')], .0056, tris_max=800, ao=.1)
@P('batmen', elev=30)
def f(): return fuse('b', [lat('c', [([(0, 0), (.06, 0), (.11, .045), (.128, .10)], sang('#3c80a6', '#7cc0dc')), ([(.128, .10), (.120, .10), (.116, .082)], CR), ([(.116, .082), (.07, .088), (.03, .084), (0, .092)], '#fff6dc')], 28)])
def quat(r0, r1, a0, a1, z, col, n=14):   # cung quạt trên mặt đồng hồ, góc tính từ đỉnh, dương về bên phải
    return grid('q', lambda u, v: np.stack([(r0+(r1-r0)*v)*np.sin(np.radians(a0+(a1-a0)*u)), (r0+(r1-r0)*v)*np.cos(np.radians(a0+(a1-a0)*u)), 0*u+z], 1), n, 2, col, wrap=False, jitter=0, flip=False)
@P('nhiet', elev=4, azim=0)
def f():   # nhiệt kế tròn: xanh lam nguội, xanh lá vừa ấm, đỏ quá nóng
    Y = .86; g = lambda v: -115+230*v
    mat = [quat(.0, .19, -180, 180, .026, '#fffdf6', 40)]+[quat(.115, .165, g(a), g(b), .029, c) for a, b, c in ((0, .54, '#5ab0dc'), (.55, .85, '#5cc05c'), (.86, 1.0, '#ea5548'))]
    for o in mat:
        o.data.transform(Matrix.Translation(Vector(B((0, Y, 0)))))
        o.data.flip_normals() if sum(p.normal.y for p in o.data.polygons) > 0 else None
    than = raw('t', [([cyl((0, 0, 0), (0, .03, 0), .13, .12), cap((0, .03, 0), (0, Y-.2, 0), .026)], W2), ([cyl((0, Y, -.03), (0, Y, .02), .215, n=36)], CO), ([ring((0, Y, .024), .200, .018, axis='z', n=36)], YE), ([cap((s*.05, Y-.10, .03), (s*.05, Y-.10, .031), .010) for s in ()], CR)] [:3], res=.6)
    kim = raw('kim', [([cap((0, Y, .042), (0, Y+.135, .042), .013, .005), cyl((0, Y, .030), (0, Y, .054), .026)], INKC)], (0, Y, .042), res=.5); return [fuse('mat', [than]+mat), kim]
@P('cau', elev=4, azim=0)
def f():   # cầu mặt trời: vòng gỗ bảy hạt, mỗi hạt một tiếng
    RC, Y = 1.2, .45; an = np.linspace(0, math.pi, 25); vom = [(RC*math.cos(a), Y+RC*math.sin(a), 0) for a in an]
    b = raw('vom', [(tube([(RC, 0, 0)]+vom+[(-RC, 0, 0)], .024), '#f4d8ae'), ([ball((RC*math.cos(a), Y+RC*math.sin(a), .0), .044) for a in np.linspace(math.radians(28), math.radians(152), 7)], BL), ([ell((s*RC, .02, 0), .10, .03, .10) for s in (-1, 1)], CO)], res=.42)
    m = raw('mat', [([cyl((0, Y+RC, .055), (0, Y+RC, .095), .105, n=26)], '#ffd43c'), ([ell((math.sin(a)*.150, Y+RC+math.cos(a)*.150, .072), .020, .040, .014, (0, 0, -math.degrees(a))) for a in np.linspace(0, 2*math.pi, 11)[:-1]], '#ff9c3c'), ([ell((s*.036, Y+RC+.018, .096), .011, .017, .006) for s in (-1, 1)], INKC), (tube([(-.032, Y+RC-.022, .097), (0, Y+RC-.040, .098), (.032, Y+RC-.022, .097)], .007), '#b8502c'), ([ell((s*.066, Y+RC-.016, .096), .016, .010, .004) for s in (-1, 1)], '#ff9c6c')], (0, Y, .07), res=.5); return [b, m]
@P('gio', elev=6, azim=0)
def f():   # ống gió vải sọc, gốc ở vòng buộc
    r = lambda t: .115-.055*t; n = 6
    s = fuse('gio', [grid('s', lambda u, v: np.stack([.05+.74*v, -.16*v**1.6+r(v)*np.sin(u*2*math.pi), r(v)*np.cos(u*2*math.pi)], 1), 18, edges(13, [k/n for k in range(1, n)]), lambda P_, m: np.where((np.floor((P_[:, 0]-.05)/.74*n) % 2 == 0)[:, None], hexrgb('#f27a6a'), hexrgb('#fffaf0')), jitter=0, flip=True), raw('v', [([ring((.05, 0, 0), .118, .010, axis='x', n=18), cap((0, 0, 0), (.05, .11, 0), .006), cap((0, 0, 0), (.05, -.11, 0), .006)], BL)], res=.4)], (0, 0, 0)); return s
# ── giọt sữa khổng lồ
RG, YG, TG = .84, .86, 2.06
def vien_giot(n=26):   # nửa phải của đường viền, từ đáy lên chóp
    f1 = math.radians(134); arc = [(RG*math.sin(a), YG-RG*math.cos(a)) for a in np.linspace(0, f1, n)]; x1, y1 = arc[-1]; return arc+[(x1*(1-t)+.018*math.sin(t*math.pi)*0, y1+(TG-y1)*t) for t in np.linspace(0, 1, 9)[1:]]
VG = vien_giot(); OUT = VG+[(-x, y) for x, y in VG[-2:0:-1]]
@P('giot', elev=6, azim=0)
def f():
    o = np.array(OUT); m = len(o); cs = np.array([0, .98]); vs = [0, .15, .3, .45, .6, .72, .82, .90, .96, 1.0]
    def sh(u, v): k = np.rint(u*m).astype(int) % m; q = cs+(o[k]-cs)*v[:, None]; return np.stack([q[:, 0], q[:, 1], -.36*np.sqrt(np.clip(1-v**4, 0, 1))], 1)
    def c(P_, n): v = np.clip(1-(-P_[:, 2]/.36)**2, 0, 1); return mix(mix('#4a9cc0', '#8cd0e4', ss(P_[:, 1], .1, 1.9)), '#d8f2f6', ss(v, .55, 1.)*.8)
    lo = grid('long', sh, m, vs, c, flip=False, jitter=.01); S2 = VG[::2]+[VG[-1]]; S2 = S2+[(-x, y) for x, y in S2[-2:0:-1]]; vi = [(x*1.03, YG+(y-YG)*1.03, .0) for x, y in S2]; vi = vi+[vi[0]]
    rim = raw('vien', [(tube(vi, .058), lambda P_, n: mix('#dcd8e0', '#fffef8', ss(n[:, 2]*.6+n[:, 1]*.4-n[:, 0]*.3, -.5, .7)))], res=.42, ang=80)
    de = raw('de', [([ring((0, .035, -.05), .34, .055, n=26)], BL)], res=.5); return [fuse('giot', [lo, rim, de])]
@P('bong', elev=6, azim=0)
def f():   # vệt sáng trên mặt giọt
    def ve(a0, a1, r0, w): return grid('v', lambda u, v: np.stack([(r0+w*np.sin(u*math.pi)*(v-.5))*np.cos(np.radians(a0+(a1-a0)*u)), YG+(r0+w*np.sin(u*math.pi)*(v-.5))*np.sin(np.radians(a0+(a1-a0)*u)), 0*u+.17], 1), 14, 3, '#ffffff', wrap=False, jitter=0, flip=False)
    return fuse('glassy_bong', [ve(158, 205, .72, .07), ve(210, 222, .72, .05)])
def mat_cuoi(x, y, z, s=1.0, ha=True):   # mắt, má, miệng há
    o = [w for q in (-1, 1) for w in (el((x+q*.034*s, y+.020*s, z), .021*s, .026*s, .012*s, '#ffffff', 10, 6), el((x+q*.032*s, y+.018*s, z+.008*s), .013*s, .017*s, .008*s, INKC, 9, 5), el((x+q*.032*s-.004*s, y+.025*s, z+.015*s), .005*s, .006*s, .003*s, '#ffffff', 6, 4), el((x+q*.062*s, y-.010*s, z-.006*s), .014*s, .009*s, .008*s, '#ff8c84', 8, 5))]
    cuoi = grid('m', lambda u, v: np.stack([x+.030*s*np.sin(v*math.pi/2)*np.cos(u*2*math.pi), y-.010*s-.027*s*np.cos(v*math.pi/2), z+.010*s*np.sin(v*math.pi/2)*np.sin(u*2*math.pi)], 1), 14, 6, '#8c3040', flip=True, jitter=0)   # miệng cười nửa vành
    return o+[cuoi, el((x, y-.030*s, z+.005*s), .014*s, .006*s, .007*s, '#ff9cac', 8, 5), raw('v', [([cap((x-.031*s, y-.009*s, z+.003*s), (x+.031*s, y-.009*s, z+.003*s), .0035*s)], '#ffffff')], res=.3)]
def pg(a, r=.665): return (r*math.sin(math.radians(a)), YG-r*math.cos(math.radians(a)))
VA, VB = (-.42, .33), (.42, .33)   # gốc hai bạn vi khuẩn trong giọt
@P('vkchuoi', elev=4, azim=0)
def f():   # vi khuẩn lành kiểu chuỗi hạt
    an = (-66, -50, -33, -16); rr = (.080, .098, .118, .092); c = [(pg(a)[0]-VA[0], pg(a)[1]-VA[1], 0) for a in an]
    b = sculpt('b', [([ball(p, r) for p, r in zip(c, rr)], sang('#ea6c4c', '#ffb48c'))]+[([cap((c[0][0]-.05, c[0][1]+.05, 0), (c[0][0]-.07, c[0][1]+.13, .02), .010, .014)], '#ea6c4c')], .0088, tris_max=1100, ao=.25); return fuse('vk', [b]+mat_cuoi(c[2][0], c[2][1]+.012, .108, 1.35))
@P('vkque', elev=4, azim=0)
def f():   # vi khuẩn lành kiểu que dài
    pts = [(pg(a)[0]-VB[0], pg(a)[1]-VB[1], 0) for a in np.linspace(17, 64, 7)]; c = (pg(33)[0]-VB[0], pg(33)[1]-VB[1])
    b = sculpt('b', [(tube(pts, .100), sang('#d85890', '#ffb4d0')), ([ell((*pts[k][:2], .0), .030, .104, .104, (0, 0, a)) for k, a in ()], '#e08028')][:1], .0088, tris_max=1000, ao=.2); return fuse('vk', [b]+mat_cuoi(c[0], c[1]+.012, .092, 1.35))
@P('duong', elev=20)
def f(): return raw('d', [([box((0, 0, 0), .056, .056, .050, .014, (0, 14, 6))], lambda P_, n: mix('#c8dcf0', '#ffffff', ss(n[:, 2]*.6+n[:, 1]*.6, .1, .8))), ([box((0, 0, 0), .032, .032, .053, .008, (0, 14, 6))], '#e8f4ff')], res=.4)
@P('chua', elev=4, azim=0)
def f():   # giọt chua màu vàng chanh
    return [raw(f'c{k+1}', [([ball((x, y, 0), .046), cap((x, y+.02, 0), (x, y+.088, 0), .036, .004)], sang('#f0b818', '#fff07c'))], (x, y, 0), res=.42) for k, (x, y) in enumerate(net.ACID)]
@P('dam', elev=4, azim=0)
def f():   # mười ba bóng đạm ở đúng chỗ trong lưới
    sp = [np.array(p) for p in ((0, .1, .99), (.62, .3, .72), (-.6, .42, .68), (.3, -.62, .72), (-.42, -.5, .75), (.05, .85, .5))]
    def c(P_, n): return mix(mix('#e0c08c', '#fff4d4', ss(n[:, 2]*.6+n[:, 1]*.4-n[:, 0]*.2, -.3, .8)), '#ffffff', ss(np.max(np.stack([n@q for q in sp], 1), 1), .93, .97))
    out = []
    for k, (x, y) in enumerate(net.L): o = el((x, y, 0), net.RB, net.RB, net.RB, c, 14, 9); o.name = f'd{k}'; out.append(set_pivot(o, (x, y, 0)))
    return out
DUT = max(range(len(net.E)), key=lambda k: sum(net.L[i][0] for i in net.E[k]))
@P('day', elev=4, azim=0)
def f():   # dây nối: hai tay nắm nhau, nút 'dut' là sợi sẽ đứt
    g = [[], [], [], []]
    for k, (i, j) in enumerate(net.E): a, b = net.L[i], net.L[j]; g[3 if k == DUT else k % 3].append(cap((*a, 0), (*b, 0), .030))
    print('DUT', net.E[DUT], [net.L[i] for i in net.E[DUT]]); return [raw(f'n{k}', [(q, sang('#e8b874', '#fff0c8'))], res=.35) for k, q in enumerate(g)]
@P('nuoc', elev=4, azim=0)
def f():   # nước nằm trong ba ô lưới
    return [fuse(f'n{k}', [el((x, y, -.02), .150, .150, .060, sang('#5ab8e8', '#d8f6ff', .1), 20, 9), el((x-.055, y+.055, .030), .030, .020, .010, '#ffffff', 8, 5)], (x, y, -.02)) for k, (x, y) in enumerate(net.CE)]
if os.environ.get('ANH'):   # ảnh cho mặt kính trong, không đóng gói
    J = {n: f for n, f, k in P.jobs}; P = Props('/home/user/book/ch19/src/_raw/anh')
    @P('luoi', elev=3, azim=0)
    def f(): return J['dam']()+J['day']()+J['nuoc']()
    @P('giotchua', elev=3, azim=0)
    def f(): return raw('c', [([ball((0, 0, 0), .046), cap((0, .02, 0), (0, .088, 0), .036, .004)], sang('#f0b818', '#fff07c'))])
P.run()
