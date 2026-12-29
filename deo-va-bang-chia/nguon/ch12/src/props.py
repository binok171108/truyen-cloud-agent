# đồ vật chương 12: ghế biết chạy (ba màu, một mẫu), trống tiệc, chũm chọe, dùi, chữ kêu TÙNG BENG XOẢNG, rèm có ngón chân cái, ba trống chọn nhịp, tay Dẻo dài, phần bánh của Dư
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch12/src/_raw/props')
KEM, SAN, VANG, HONG, LAM, NGOC, GO, GODAM, CHI = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886', '#a8785c', '#4c4658'
def nhe(name, parts, res=.6, pivot=None, goc=38, jitter=.012):
    obs = []
    for prims, col, *rr in parts:
        claylib.RES = rr[0] if rr else res; bm = bmesh.new()
        for p in flat([prims]): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=jitter); obs.append(ob)
    for ob in obs: vmat(ob, name)
    o = fuse(name, obs) if len(obs) > 1 else obs[0]; o.name = name
    for f in o.data.polygons: f.use_smooth = True
    o.data.set_sharp_from_angle(angle=math.radians(goc))
    if pivot is not None: set_pivot(o, pivot)
    return o
bong = lambda a, b: (lambda Q, n: mix(a, b, ss(n[:,1]*.6+n[:,2]*.5, -.5, .9)))
# ── cái ghế: gốc giữa bốn chân, mặt ngồi y .25, lưng tựa có mặt cao tới .58, đuôi ngắn phía sau
# than; l… s… d… (bốn chân theo thế); vt4 (hai tay nắm tay nhau); tayA tayB (tay rời, duỗi theo +x, tâm ở vai); nham (mi mắt), ngac (mắt to miệng tròn)
HX, HF, HB, HY = .098, .092, -.096, .238; BZ = -.112
RV = {3: .38, 4: .44, 5: .52, 6: .62}
def ghe(name, a, b, dam):      # a: bóng, b: sáng, dam: giày
    da = lambda Q, n: mix(mix(a, b, ss(n[:,1]*.55+n[:,2]*.45-n[:,0]*.15, -.5, .85)), '#ffffff', ss(n[:,1]*.7+n[:,2]*.3, .90, 1.0)*.25)
    f = BZ+.030
    vien = [(-.122,.27),(-.134,.40),(-.128,.505),(-.095,.566),(-.045,.590),(0,.596),(.045,.590),(.095,.566),(.128,.505),(.134,.40),(.122,.27)]
    than = nhe('than', [
        (box((0,.246,0), .146,.022,.138,.020), da), (lathe([(.125,.262),(.118,.284),(.095,.292),(.090,.284)], n=20), bong('#f4dcb8', KEM)), (cyl((0,.268,0),(0,.283,0), .098, n=16), bong('#f4e0c0', KEM)),
        (extr([(x,y) for x, y in vien], .044, (0,0,BZ-.014)), da), ([ell((s*.112,.590,BZ), .034,.034,.030) for s in (-1,1)], bong(dam, b)),
        ([cap((s*.10,.25,BZ),(s*.112,.33,BZ), .017) for s in (-1,1)], dam),
        (tube([(0,.30,BZ-.02),(0,.315,BZ-.065),(.012,.355,BZ-.090),(.034,.385,BZ-.085)], .013), dam, .3), (ell((.040,.396,BZ-.084), .022), KEM, .3),
        ([ell((s*.056,.468,f-.002), .040,.046,.016) for s in (-1,1)], '#fffdf8', .42), ([ell((s*.052,.462,f+.010), .021,.026,.009) for s in (-1,1)], '#3c3038'), ([ell((s*.052-.006,.473,f+.018), .0075,.0085,.004) for s in (-1,1)], '#ffffff', .2),
        ([ell((s*.100,.415,f-.002), .021,.014,.008) for s in (-1,1)], '#f6a6b4', .25), (tube([(-.032,.410,f+.003),(-.017,.396,f+.005),(0,.392,f+.006),(.017,.396,f+.005),(.032,.410,f+.003)], .0062), '#6a4450', .25)], .45)
    O = [than]
    # bốn chân: mỗi thế một mảnh liền (đỡ lệnh vẽ): l0 đứng · l1 l2 lm1 lm2 các nấc bước · lj nhảy · s0 s1 s2 ngồi đung đưa · d2…d6 đứng và nắm tay nhau
    goc4 = [nhe('g', [(cap((x,HY,z),(x*1.05,.050,z), .020,.017), da, .32), (ell((x*1.05,.026,z+.014), .034,.030,.048), lambda Q, n: mix(mix(dam, b, ss(n[:,1]*.6+n[:,2]*.4, -.4, .9)), '#fff2dc', ss(-Q[:,1], -.012, -.008)*0), .30)], .42) for x, z in ((-HX,HF),(HX,HF),(-HX,HB),(HX,HB))]
    def bo4(ten, goc_, ngoi=False, them=()):
        L = []
        for k, ((x, z), a_) in enumerate(zip(((-HX,HF),(HX,HF),(-HX,HB),(HX,HB)), goc_)):
            o = goc4[k].copy(); o.data = goc4[k].data.copy(); link(o); R = np.asarray(rotm((a_,0,0))); h = np.array([x,HY,z]); q = K(V(o))-h; t = np.array([x*.38 if ngoi and k > 1 else x, HY, z+(.115 if ngoi and k > 1 else 0)]); setV(o, KB(q @ R.T+t)); L.append(o)
        o = fuse(ten, L+list(them)); o.name = ten
        for f in o.data.polygons: f.use_smooth = True
        o.data.set_sharp_from_angle(angle=math.radians(40)); return o
    for ten, g_ in (('l0',(0,0,0,0)),('l1',(20,-20,-20,20)),('l2',(40,-40,-40,40)),('lm1',(-20,20,20,-20)),('lm2',(-40,40,40,-40)),('lj',(-36,-36,36,36))): O.append(bo4(ten, g_))
    for ten, g_ in (('s0',(-92,-62,-66,-90)),('s1',(-77,-77,-78,-78)),('s2',(-62,-92,-90,-66))): O.append(bo4(ten, g_, True))
    def tay(q): return [(tube(q, .0135), da, .28), ([ell(q[-1], .026,.024,.024)], KEM, .28)]
    ys = .350
    for n in (3, 4, 5, 6, 2):
        L = []
        for s in (-1, 1):
            p0 = np.array([s*.128, ys, BZ])
            if n == 2: p1 = np.array([s*.185, ys+.10, BZ+.03]); g = (p0+p1)/2+np.array([0,-.035,.0])
            else:
                t = 2*math.pi/n; r = RV[n]
                if n < 6: rs = r+BZ; p1 = np.array([s*rs*math.sin(t)/2, ys+.03, rs*(1+math.cos(t))/2-r])      # mặt quay ra ngoài vòng
                else: rs = r-BZ; p1 = np.array([s*rs*math.sin(t)/2, ys+.03, r-rs*(1+math.cos(t))/2])      # mặt quay vào bàn
                g = (p0+p1)/2+np.array([0,-.030,0])
            q = [tuple((1-u)**2*p0+2*u*(1-u)*g+u*u*p1) for u in np.linspace(0, 1, 6)]; L += tay(q)
        if n == 4: O.append(nhe('vt4', L, .40))
        O.append(bo4(f'd{n}', (0,0,0,0), False, [nhe('t', L, .40)]))
    for o in goc4: bpy.data.objects.remove(o)
    for s, k in ((-1,'A'),(1,'B')): O.append(nhe('tay'+k, [(tube([(s*(.128+.145*u),ys,BZ) for u in np.linspace(0,1,5)], .0145), da), (ell((s*.285,ys,BZ), .028,.026,.026), KEM), (cap((s*.290,ys,BZ),(s*.326,ys,BZ), .0105), KEM), (cap((s*.275,ys+.012,BZ),(s*.286,ys+.040,BZ), .010), KEM)], .45, (s*.128,ys,BZ)))
    O.append(nhe('nham', [([ell((s*.056,.468,f+.004), .043,.049,.019) for s in (-1,1)], da)]+[(tube([(s*.056-.030,.458,f+.024),(s*.056-.012,.449,f+.027),(s*.056+.012,.449,f+.027),(s*.056+.030,.458,f+.024)], .0050), '#5a4450') for s in (-1,1)], .45))
    O.append(nhe('ngac', [([ell((s*.058,.476,f), .047,.056,.019) for s in (-1,1)], '#fffdf8'), ([ell((s*.055,.474,f+.015), .015,.018,.008) for s in (-1,1)], '#3c3038'), ([ell((0,.398,f+.003), .030,.026,.008)], da), (ell((0,.398,f+.009), .018,.022,.008), '#7c4452')], .45))
    return O
@P('ghe1')
def f(): return ghe('ghe1', '#d8705c', '#f8a08a', '#b85a50')
@P('ghe2')
def f(): return ghe('ghe2', '#458f96', '#8ccfcc', '#3a7488')
@P('ghe3')
def f(): return ghe('ghe3', '#e0a040', '#ffd878', '#b87c4c')
# ── trống: gốc dưới đáy, mặt trống y .30, r .25
def trong(c0, c1, r=.25, h=.30, so=0):
    n = 28; zig = [cap((r*1.01*math.cos(a),(.06 if k%2 else h-.06),r*1.01*math.sin(a)),(r*1.01*math.cos(a+2*math.pi/16),(h-.06 if k%2 else .06),r*1.01*math.sin(a+2*math.pi/16)), .007) for k, a in enumerate(np.linspace(0,6.283,17)[:-1])]
    L = [(lathe([(0,.012),(r*.97,.012),(r,.04),(r,h-.03),(r*.97,h-.008),(0,h-.008)], n=n), lambda Q, nn: mix(c0, c1, ss(nn[:,2]*.6-nn[:,0]*.3+nn[:,1]*.3, -.5, .9))), (cyl((0,h-.012,0),(0,h+.004,0), r*.93, n=n), bong('#ecdcc0', '#fffaf0')), ([ring((0,h-.012,0), r*.985,.020,n=n), ring((0,.035,0), r*.985,.020,n=n)], bong('#c49464', '#f2d09c'), .42), (zig, KEM, .25), ([cyl((x*r*.7,0,z*r*.7),(x*r*.7,.02,z*r*.7), .03, n=8) for x, z in ((1,1),(-1,1),(1,-1),(-1,-1))], GODAM)]
    if so:      # chấm nhịp trên thân trống, chấm đầu to (tiếng mạnh)
        L.append((extr([(x*.170,y*.062+h*.5) for x, y in circle(1, 22)], .014, (0,0,r+.002)), '#fffaf0')); d = .29/so; L.append(([ell((-(so-1)/2*d+k*d,h*.5,r+.018), (.026 if k == 0 else .0155),(.026 if k == 0 else .0155),.008) for k in range(so)], '#3c80a6'))
    return L
@P('trong')
def f(): return nhe('trong', trong('#cc6858', '#f49c86'), .8)
@P('trong3')
def f(): return nhe('trong3', trong('#5a9c86', '#a4dcc0', .20, .30, 3), .7)
@P('trong4')
def f(): return nhe('trong4', trong('#d8984c', '#ffd890', .22, .34, 4), .7)
@P('trong6')
def f(): return nhe('trong6', trong('#5a88b8', '#a4ccec', .25, .38, 6), .7)
@P('chumchoe')
def f():      # chân: giá, dia: đĩa đồng (tâm ở giữa đĩa, y .80)
    return [nhe('chan', [([cap((0,.22,0),(.16*math.cos(a),.012,.16*math.sin(a)), .012) for a in (.5,2.6,4.7)]+[cyl((0,.2,0),(0,.79,0), .011, n=8)], '#5c6d86')], .5), nhe('dia', [(lathe([(0,.835),(.045,.832),(.055,.812),(.19,.796),(.20,.790),(.05,.796),(0,.80)], n=30), lambda Q, n: mix('#c8923c', '#ffe08c', ss(n[:,1]*.5+n[:,2]*.5+.35*np.sin(np.hypot(Q[:,0],Q[:,2])*190), -.4, 1.0))), (ell((0,.842,0), .020,.014,.020), SAN)], .8, (0,.80,0))]
@P('dui')
def f(): return nhe('dui', [(cap((0,-.03,0),(0,.17,0), .0105,.0085), bong('#c49464', '#f2d09c')), (ell((0,.185,0), .025,.028,.025), bong('#f4d8b8', KEM))], .45)
def tieng(name, t, c, hi, s=.24): o = chu(name, t, s, .045, (0,-s*.35,0), c, hi=hi); return o
@P('tung')
def f(): return tieng('tung', 'TÙNG!', '#d8604c', '#f8a08c', .20)
@P('cac')
def f(): return tieng('cac', 'CẮC!', '#3c80a6', '#8cc8e4', .16)
@P('beng')
def f(): return tieng('beng', 'BENG!', '#d8963c', '#ffd87c', .21)
@P('xoang')
def f(): return tieng('xoang', 'XOẢNG!', '#c0588c', '#f8b0d0', .25)
# ── rèm: gốc giữa, dưới đất; khung cao 1,35. vaiA vaiB (tâm ở thanh treo), ngon: ngón chân cái (tâm ở gót, thò ra +z)
@P('rem')
def f():
    H, WW = 1.26, .56
    def vai(name, s):
        def F(U, V): x = s*(.004+U*WW); fo = np.sin(U*31)*(.022+.016*V); return np.stack([x, H-V*(H-.035), fo+.0], 1)
        us, vs = np.linspace(0,1,41), [0,.03,.25,.5,.75,.93,.931,1]
        mau = lambda Q, n: mix(mix('#c8788c', '#f8b8c4', ss(np.sin(np.abs(Q[:,0]-s*.004)/WW*31), -1, 1)), '#ffe0a0', ss(-Q[:,1], -.125, -.118))
        o = fuse(name, [grid(name+'t', F, us, vs, mau, wrap=False, jitter=.006, flip=(s > 0)), grid(name+'s', lambda U, V: F(U, V)+np.array([0,0,-.004]), us, vs, '#d890a0', wrap=False, jitter=.006, flip=(s < 0))]); set_pivot(o, (s*.28,H,0)); return o
    khung = nhe('khung', [([cap((s*.66,.02,0),(s*.66,1.33,0), .026) for s in (-1,1)], bong('#c49464','#f2d09c')), (cap((-.72,1.30,0),(.72,1.30,0), .022), bong('#c49464','#f2d09c')), ([ball((s*.75,1.30,0), .042) for s in (-1,1)]+[ball((s*.66,1.38,0), .040) for s in (-1,1)], VANG), ([box((s*.66,.02,0), .06,.02,.16,.012) for s in (-1,1)], GODAM), ([ring((x,1.29,0), .032,.006,axis='x',n=10) for x in np.linspace(-.56,.56,9)], VANG, .25)], .42)
    tim = lambda Q, n: mix(mix('#a682d8', '#e6d0fa', ss(n[:,1]*.5+n[:,2]*.5-n[:,0]*.3, -.4, .9)), '#fbd3e2', ss(Q[:,1], .085, .125)*.75)      # Bé Dư lông tím, đầu ngón hồng
    ngon = nhe('ngon', [([ell((0,.034,-.050), .082,.044,.090), ell((0,.088,-.006), .043,.078,.041), ell((0,.158,.0), .054,.062,.046)], tim), (ell((0,.180,.0325), .045,.040,.018,(-14,0,0)), '#e88aa8'), (ell((0,.179,.0370), .041,.036,.0175,(-14,0,0)), '#fff2ec'), ([tube([(-.024,y,.036),(0,y-.007,.041),(.024,y,.036)], .0042) for y in (.100,.084)], '#9470c4', .3)], .8, (0,.0,-.05))
    return [khung, vai('vaiA', -1), vai('vaiB', 1), ngon]
@P('taydeo')
def f():      # tay Dẻo kéo dài: ống đen y 0..1, găng trắng từ y=1 trở lên là mét thật
    o = grid('o', lambda U, V: np.stack([.036*np.cos(U*6.2832)-.20*np.sin(V*np.pi)-.035*np.sin(V*np.pi*4), V, .036*np.sin(U*6.2832)], 1), 9, 34, lambda Q, n: mix('#2c2832','#5c5868', ss(n[:,0]*-.4-n[:,2]*.2+n[:,1]*.5, .1, .9)), jitter=0, flip=True)
    return fuse('ong', [o])
@P('gang')
def f(): return nhe('gang', [([ring((0,.0,0), .034, .014, n=14)], KEM), ([ell((0,.055,0), .050,.055,.030), cap((-.032,.085,0),(-.044,.135,0),.0165), cap((-.004,.095,0),(-.004,.152,0),.0170), cap((.026,.085,0),(.036,.138,0),.0165), cap((.042,.045,0),(.078,.075,0),.0155)], bong('#d8d4e0','#ffffff'))], .5)
# ── phần bánh của Dư: đĩa, bánh vòng, tấm thẻ tên; banh (tâm ở đĩa), vun (vụn bánh)
def banhvong(c, k0, k1, at=(0,0,0), R=.062, r=.032):
    g = np.random.default_rng(4); x, y, z = at; return [(ring((x,y+r,z), R, r, n=22), bong('#d89c5c', '#f6cc8c')), (ring((x,y+r+.007,z), R, r*.92, n=22), bong(k0, k1)), ([cap((x+math.cos(a)*(R+d),y+r*1.9,z+math.sin(a)*(R+d)),(x+math.cos(a+.16)*(R+d),y+r*1.93,z+math.sin(a+.16)*(R+d)), .0045) for a, d in zip(np.linspace(0,6.283,11)[:-1], g.uniform(-.014,.014,10))], '#fff4dc', .25)]
@P('phan')
def f():
    dia = nhe('dia', [(lathe([(0,.006),(.09,.006),(.15,.030),(.152,.036),(.09,.016),(0,.015)], n=28), bong('#a8d0d8', '#fffdf8'))], .8)
    banh = nhe('banh', banhvong('b', '#e47c94', '#fbb4c4', (0,.015,0), .078, .040), .5); vun = nhe('vun', [([ell((x,.020,z), s) for x, z, s in ((.02,.03,.011),(-.04,.01,.008),(.05,-.02,.007),(-.01,-.04,.009),(-.06,.045,.006))], '#e8b070')], .5)
    the = fuse('the', [nhe('t', [(box((.0,.30,-.13), .235,.085,.010,.014), KEM), (box((.0,.30,-.136), .250,.100,.008,.016), SAN), (cap((0,.012,-.137),(0,.24,-.137), .010), GO)], .5), chu('ct', 'Phần của Dư', .080, .008, (0,.275,-.122), '#3c80a6')]); return [dia, banh, vun, the]
P.run()
