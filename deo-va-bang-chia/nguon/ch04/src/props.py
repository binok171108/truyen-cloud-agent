# đồ vật chương 4: thau bột, đám mây bột, Dẻo bẹp thành đế bánh (banhdeo), Dẻo úp trùm lên Vua (deophu), bàn xoay, nhân bánh (từng món và từng vòng bốn món), tô nhân, mũ đầu bếp, đế bánh thật, miếng bánh chín, khăn giấy, bảng điểm, găng, gió
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch04/src/_raw/props')
KEM, SAN, VANG, HONG, LAM, NGOC, GO, GODAM = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886', '#a8785c'
D0, D1 = '#322f39', '#4b4654'      # màu thân Dẻo, như mẫu gốc
CAM, CAM2 = '#f07a28', '#ffa04c'
R = .60; YM = .047      # bán kính bánh, độ cao mặt bánh: phải khớp chapter-script.js
def nhe(name, parts, res=.6, pivot=None, goc=38, jitter=.015):
    obs = []
    for prims, col, *rr in parts:      # phần tử thứ ba: độ mịn riêng (mắt, má, tay nhỏ thì thô hơn)
        claylib.RES = rr[0] if rr else res; bm = bmesh.new()
        for p in flat([prims]): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=jitter); obs.append(ob)
    for ob in obs: vmat(ob, name)
    o = fuse(name, obs) if len(obs) > 1 else obs[0]; o.name = name
    for f in o.data.polygons: f.use_smooth = True
    o.data.set_sharp_from_angle(angle=math.radians(goc))
    if pivot is not None: set_pivot(o, pivot)
    return o
def Y(c, d): return lambda P, n: mix(d, c, ss(n[:,1]*.7+n[:,2]*.5, -.6, .7))
def den(P, n): return mix(D0, D1, ss(n[:,1]*.6+n[:,2]*.4, -.2, 1.0))
def gang_tay(c, s): return [ell(c, .075,.040,.062), ell((c[0]+s*.055,c[1],c[2]-.035), .034,.026,.028), ell((c[0]+s*.070,c[1],c[2]+.004), .036,.026,.026), ell((c[0]+s*.052,c[1],c[2]+.042), .034,.026,.027), ell((c[0]-s*.02,c[1]+.004,c[2]+.062), .026,.024,.034)]

@P('banhdeo')
def f():      # Dẻo bẹp: đĩa tròn đen bóng, viền dính bột; đầu ở -z, chân ở +z. Gốc giữa đáy. 'v1','v2' hai vạch bột, 'mong' cái mông (chỉ hiện khi lật úp), 'chan' đôi giày
    def mau(P, n):
        r = np.hypot(P[:,0], P[:,2]); k = ss(r+nz3(P,9)*.030*(n[:,1] > 0), .490, .545)*.95+ss(nz3(P,18,4), .20, .55)*.30*(r > .29)*(n[:,1] > 0); a = np.arctan2(P[:,2], P[:,0]); s = ss(np.exp(-((a+2.1)/.45)**2)*np.exp(-((r-.44)/.05)**2), .3, .9)*.30
        return mix(mix(D0, D1, np.clip(ss(n[:,1], .2, 1)*.6+s, 0, 1)), '#fff0d8', np.clip(k, 0, 1))
    us = 72; prof = [(.0,0),(.30,0),(.50,0),(.525,0),(.560,.002),(.590,.016),(.602,.036),(.592,.058),(.566,.068),(.540,.063),(.518,.050),(.50,YM),(.40,YM),(.25,YM),(.0,YM)]
    r_, y_ = np.array(prof).T; ws = list(np.linspace(0, 1, len(prof)))
    def ham(U, W): rr = np.interp(W, ws, r_); yy = np.interp(W, ws, y_); bom = 1+.012*np.cos(U*2*np.pi*9)*(rr > .5); return np.stack([rr*bom*np.sin(U*2*np.pi), yy, rr*bom*np.cos(U*2*np.pi)], 1)
    dia = grid('dia', ham, us, ws, mau, jitter=.006)
    phu = nhe('p', [([cap((s*.56,.035,-.10), (s*.70,.040,-.13), .030) for s in (-1,1)], den), ([gang_tay((s*.755,.045,-.14), s) for s in (-1,1)], lambda P, n: mix('#d8dce8', '#ffffff', ss(n[:,1], -.5, .6))), (tube([(0,.040,-.58),(.02,.045,-.66),(-.03,.05,-.70),(-.045,.055,-.655),(.01,.06,-.64),(.035,.065,-.70),(-.01,.07,-.755)], .013), den),
        ([ell((0,.050,.600), .050,.034,.040), extr([(-.02,0),(-.10,-.13),(.0,-.10)], .018, (-.01,.045,.62), (-90,0,0)), extr([(.02,0),(.10,-.13),(.0,-.10)], .018, (.01,.045,.62), (-90,0,0))], Y(CAM2, CAM))], .6)
    chan = nhe('chan', [([cap((s*.20,.035,.57), (s*.205,.035,.66), .030) for s in (-1,1)], den), ([ell((s*.21,.055,.715), .062,.050,.075) for s in (-1,1)], Y(CAM2, CAM)), ([ell((s*.21,.018,.715), .066,.016,.080) for s in (-1,1)], '#fff0d8')], .6, pivot=(0,.0,.60))
    v = []
    for k, a in enumerate((45, 135)):      # vạch đi dưới khuôn mặt nên hở ở giữa
        d = math.radians(a); seg = []
        for s in (-1, 1): seg += [box((s*rr*math.sin(d), YM+.004, s*rr*math.cos(d)), .0125+.0025*(j % 2), .0045, .026, .004, (0, a, 0)) for j, rr in enumerate(np.linspace(.315,.505,5))]
        v.append(nhe(f'v{k+1}', [(seg, '#fffaf0')], .5, pivot=(0,YM,0)))
    mong = nhe('mong', [([ell((s*.142,-.030,.10), .165,.170,.175) for s in (-1,1)], lambda P, n: mix(mix('#26242c', '#565062', ss(-n[:,1]*.8+n[:,2]*.3, -.2, .9)), '#e4e0ee', ss(n@np.array([-.35,-.86,-.36]), .93, .985)*.7))], 1)
    return [fuse('dia', [dia, phu]), chan, *v, mong]

@P('deophu')
def f():      # Dẻo úp trùm lên Vua như cái chăn: chỏm tròn, gấu lượn sóng dính bột, hai bàn tay thõng, ô liu còn dính. Gốc ở sàn
    def ham(U, W):
        a = U*2*np.pi; th = np.clip(W/.45, 0, 1)*np.pi/2; r = np.where(W < .45, .235*np.sin(th), .235+(W-.45)/.55*.115); y = np.where(W < .45, .40+.17*np.cos(th), .40-(W-.45)/.55*.325)
        k = np.clip((W-.4)/.6, 0, 1); song = 1+k*(.16*np.cos(a*7+.4)+.05*np.cos(a*3)); y = y-k*.035*np.cos(a*7+.4); return np.stack([r*song*np.sin(a), y, r*song*np.cos(a)], 1)
    ws = [0,.08,.18,.28,.38,.48,.58,.68,.78,.88,.95,1.0]
    def mau(P, n): return mix(mix(D0, D1, ss(n[:,1]*.6+n[:,2]*.5, -.3, .9)), '#fff0d8', ss(-P[:,1]+nz3(P,12)*.025, -.150, -.112)*.95)
    a = grid('a', ham, 84, ws, mau, jitter=.006); b = grid('b', lambda U, W: ham(U, W)*np.array([.975,.985,.975]), 60, ws, '#3c3844', flip=True, jitter=0)
    ob = []
    for u, w in ((.10,.30),(.90,.26),(.20,.62),(.81,.60),(.32,.35),(.68,.36),(.02,.13),(.55,.40)):
        q = ham(np.array([u]), np.array([w]))[0]; d = q-np.array([0,.36,0]); d /= np.linalg.norm(d); c = q+d*.012; ob += [(ell(tuple(c), .036,.036,.036), Y('#a8cc58','#6f9c3c')), (ell(tuple(c+d*.030), .013,.013,.013), '#e8604c')]
    phu = nhe('p', [([cap((s*.25,.30,.02), (s*.40,.13,.05), .026) for s in (-1,1)], den), ([ell((s*.415,.085,.055), .052,.062,.045) for s in (-1,1)]+[ell((s*(.40+dx),.035,.06), .018,.034,.020) for s in (-1,1) for dx in (-.018,.018,.05)], lambda P, n: mix('#d8dce8', '#ffffff', ss(n[:,1]+n[:,2], -.5, .8))), (tube([(0,.565,0),(.03,.62,.01),(-.03,.645,.02),(-.04,.60,.05),(.03,.60,.07)], .011), den),
        ([ell((s*.17,.075,-.36), .055,.045,.065) for s in (-1,1)], Y(CAM2, CAM)), *ob], .5)
    return fuse('deophu', [a, b, phu])

@P('banxoay')
def f():      # mặt bàn xoay: 'mat' (tâm là trục xoay, mặt trên ở y 0). Vành có bốn nấc san hô và chấm vàng
    go = lambda P, n: mix('#d8a874', '#f2d0a0', ss(np.sin(np.hypot(P[:,0], P[:,2])*70)*.4+n[:,1]*.4, -.4, .8))
    m = nhe('mat', [(lathe([(0,-.060),(.60,-.060),(.665,-.050),(.680,-.028),(.672,-.006),(.655,0),(0,0)], n=56), go), (ring((0,-.029,0), .678, .017, n=56), '#5aa8a0'), ([ell((.688*math.sin(a),-.029,.688*math.cos(a)), .042,.026,.026,(0,math.degrees(a),0)) for a in (0,math.pi/2,math.pi,1.5*math.pi)], SAN), ([ball((.690*math.sin(a),-.029,.690*math.cos(a)), .017) for a in np.arange(8)*math.pi/4+math.pi/8], VANG)], .5)
    set_pivot(m, (0,0,0)); return [m]

# ── nhân: hướng ra ngoài là +z, gốc ở mặt bánh
def oliu(at, d): c = np.array(at); d = np.array(d)/np.linalg.norm(d); return [(ell(tuple(c), .037,.037,.037), lambda P, n: mix('#6f9c3c', '#b8d868', ss(n[:,1]*.6+n[:,2]*.4, -.5, .9))), (ell(tuple(c+d*.029), .0155,.0155,.0155), '#e8604c')]
NAM = [(-.017,-.050),(.017,-.050),(.014,-.012),(.030,-.018),(.050,-.012),(.054,.004),(.046,.024),(.027,.039),(0,.045),(-.027,.039),(-.046,.024),(-.054,.004),(-.050,-.012),(-.030,-.018),(-.014,-.012)]
def cat(poly, s):      # nửa hình: giữ phía x*s >= 0
    q = [(max(x*s, .0015)*s, y) for x, y in poly]; o = []
    for p in q:
        if not o or abs(o[-1][0]-p[0])+abs(o[-1][1]-p[1]) > .004: o.append(p)
    return o
def dat(poly, phi, r, y, h): a = math.radians(phi); c, s = math.cos(a), math.sin(a); return ([(x*c+(r+z)*s, -(-x*s+(r+z)*c)) for x, z in poly], y+h/2, h)      # hình phẳng (x, ra ngoài) đặt nằm
def phang(poly, phi, r, y, h): p, yy, hh = dat(poly, phi, r, y, h); return extr(p, hh, (0, yy, 0), (-90, 0, 0))
def nam(phi, r, y, half=0, k=1.0): q = [(x*k, z*k) for x, z in (NAM if not half else cat(NAM, half))]; t = [(x*.80, z*.80+.001) for x, z in q]; return [(phang(q, phi, r, y, .015), '#c89a70'), (phang(t, phi, r, y+.001, .0165), '#fff2dc')]
def xuc(phi, r, y, half=0, k=1.0, seed=0):
    q = [(.048*k*math.sin(t), .048*k*math.cos(t)) for t in np.linspace(0, 2*math.pi, 19)[:-1]]; q = q if not half else cat(q, half); t = [(x*.86, z*.86) for x, z in q]; g = np.random.default_rng(seed); a = math.radians(phi)
    dom = [(u*k, v*k) for u, v in ((-.020,.014),(.018,.020),(.006,-.018),(-.022,-.016),(.028,-.006)) if not half or u*half > .010]
    return [(phang(q, phi, r, y, .014), '#c8483c'), (phang(t, phi, r, y+.001, .0155), '#ee7460'), ([cyl((x*math.cos(a)+(r+z)*math.sin(a), y+.016, -x*math.sin(a)+(r+z)*math.cos(a)), (x*math.cos(a)+(r+z)*math.sin(a), y+.0180, -x*math.sin(a)+(r+z)*math.cos(a)), .0062*k, n=6) for x, z in dom], '#ffd8c4')]
GOL, GNA, GXU, RT, RN = (-18, 18), (-36, 0, 36), (-36, -18, 0, 18, 36), .355, .490
def ol_vong(name, off, ps): return nhe(name, [q for p in ps for phi in [p*90+off] for q in oliu((RT*math.sin(math.radians(phi)), YM+.026, RT*math.cos(math.radians(phi))), (.45*math.sin(math.radians(phi)), .9, .45*math.cos(math.radians(phi))))], .42)
@P('nhan')
def f():      # nhân theo vòng, mỗi vòng bốn món, mỗi phần một món: o1, o2a (món bên trái), o2b (ba món còn lại), n1..n3, x1..x5
    o = [ol_vong('o1', GOL[0], range(4)), ol_vong('o2a', GOL[1], [3]), ol_vong('o2b', GOL[1], [0,1,2])]
    o += [nhe(f'n{j+1}', [q for p in range(4) for q in nam(p*90+g, RT, YM)], .5) for j, g in enumerate(GNA)]
    o += [nhe(f'x{j+1}', [q for p in range(4) for q in xuc(p*90+g, RN, YM, seed=j*4+p)], .5) for j, g in enumerate(GXU)]
    for q in o: set_pivot(q, (0,0,0))
    return o
@P('oliu')
def f(): return nhe('oliu', oliu((0,0,0), (0,0,1)), .55)
@P('nam')
def f(): return nhe('nam', nam(0, 0, 0), .5)
@P('xuc')
def f(): return nhe('xuc', xuc(0, 0, 0), .5)
@P('to')
def f():      # tô nhân: 'to', hn1..3 mỗi lớp bốn cái nấm, hx1..5 mỗi lớp bốn lát xúc xích; gốc giữa đáy
    t = nhe('to', [(lathe([(0,0),(.085,0),(.095,.012),(.165,.075),(.190,.120),(.194,.128),(.182,.128),(.155,.080),(.08,.026),(0,.024)], n=30), lambda P, n: np.where((np.abs(P[:,1]-.092) < .012)[:,None], hexrgb(KEM), mix('#3f8fa8', '#7cc4d4', ss(n[:,1]*.4+n[:,2]*.6, -.5, .8))))], .8); O = [t]
    def nghieng(ob, c, rx, ry): ob.data.transform(Matrix.Translation(Vector(B(c))) @ Matrix.Rotation(math.radians(ry), 4, 'Z') @ Matrix.Rotation(math.radians(rx), 4, 'X')); ob.data.update(); return ob
    for j in range(3): O.append(fuse(f'hn{j+1}', [nghieng(nhe('m', nam(0,0,0), .45), (.085*math.sin(a+j*.7)*(1-.18*j), .070+.036*j, .085*math.cos(a+j*.7)*(1-.18*j)), 24, math.degrees(a+j*.7)) for a in (0,1.57,3.14,4.71)], pivot=(0,0,0)))
    for j in range(5): O.append(fuse(f'hx{j+1}', [nghieng(nhe('m', xuc(0,0,0,seed=j), .45), (.080*math.sin(a+j*.6)*(1-.07*j), .060+.026*j, .080*math.cos(a+j*.6)*(1-.07*j)), 20, math.degrees(a+j*.6)) for a in (0,1.57,3.14,4.71)], pivot=(0,0,0)))
    return O

@P('dethat')
def f():      # đế bánh thật: vỏ vàng nướng nhẹ, sốt cà chua, phô mai. Cùng cỡ, cùng độ cao mặt bánh với Dẻo
    prof = [(.0,0),(.30,0),(.545,.002),(.592,.016),(.606,.038),(.594,.062),(.566,.072),(.540,.064),(.520,.050),(.50,YM),(.45,YM),(.39,YM),(.33,YM),(.27,YM),(.21,YM),(.15,YM),(.09,YM),(.04,YM),(.0,YM)]; r_, y_ = np.array(prof).T; ws = list(np.linspace(0, 1, len(prof)))
    def ham(U, W): rr = np.interp(W, ws, r_); yy = np.interp(W, ws, y_); a = U*2*np.pi; return np.stack([rr*(1+(rr > .5)*.013*np.cos(a*7))*np.sin(a), yy, rr*(1+(rr > .5)*.013*np.cos(a*7))*np.cos(a)], 1)
    def mau(P, n):
        r = np.hypot(P[:,0], P[:,2]); vo = mix('#e8b068', '#ffe2a4', ss(n[:,1]+nz3(P,14)*.5, -.3, .9)); s = mix('#e8604c', '#f58468', ss(nz3(P,10), -.3, .5)); p = mix(s, '#ffe9a4', ss(nz3(P,6,3)-ss(r,.44,.53)*.5, -.30, .02)*.92); k = ((r < .525)*(n[:,1] > .5)*(P[:,1] > .03))[:,None]; return np.where(k, p, vo)
    return nhe2('dethat', ham, ws, mau)
def nhe2(name, ham, ws, mau): return grid(name, ham, 96, ws+[] if False else ws, mau, jitter=.006)

# ── bánh chín cắt bốn: cỡ .717, gốc miếng ở giữa miếng (cách tâm bánh .215), ra ngoài là +z
K, RC = .717, .215
def mieng(s=0):      # s = 0 cả miếng; -1, 1 = nửa trái, nửa phải
    a0, a1 = {0: (-44.2, 44.2), -1: (-44.2, -.3), 1: (.3, 44.2)}[s]; an = np.radians(np.linspace(a0, a1, 17)); q = lambda r: [(0+.004*math.sin((a0+a1)/2*math.pi/180), .008)]+[(r*math.sin(t), r*math.cos(t)) for t in an]
    f_ = lambda pts, y, h: extr([(x, -(z-RC)) for x, z in pts], h, (0, y+h/2, 0), (-90,0,0)); y = .034
    L = [(f_(q(.425), 0, .026), '#e0a058'), (f_(q(.385), .001, .030), '#e8604c'), (f_(q(.372), .002, .032), lambda P, n: mix('#ffd884', '#fff0b8', ss(nz3(P,16), -.3, .4)))]
    vo = [((.405+.004*math.cos(i*1.7))*math.sin(t), .030, (.405+.004*math.cos(i*1.7))*math.cos(t)-RC) for i, t in enumerate(an)]; L.append((tube(vo, .028), lambda P, n: mix('#c8803c', '#ffd890', ss(n[:,1]+nz3(P,20)*.35, -.3, .9))))
    def o_(phi, r): return ((r*math.sin(math.radians(phi)), r*math.cos(math.radians(phi))-RC))
    def dich(L2): return L2
    T = []
    for g in GOL:
        if s and g*s < 0: continue
        x, z = o_(g, RT*K); T += [(ell((x, y+.018, z), .028,.024,.028), Y('#a8cc58','#6f9c3c')), (ell((x, y+.041, z+.004), .0110,.0070,.0110), '#e8604c')]
    M = []
    for g in GNA:
        if s and g*s < 0: continue
        M += nam(g, RT*K, y, s if g == 0 else 0, K)
    for g in GXU:
        if s and g*s < 0: continue
        M += xuc(g, RN*K, y, s if g == 0 else 0, K)
    b = nhe('b', M, .45); b.data.transform(Matrix.Translation(Vector(B((0,0,-RC))))); b.data.update()
    return fuse('mieng', [nhe('a', L+T, .5), b])
@P('mieng')
def f(): return mieng()
@P('miengA')
def f(): return mieng(-1)
@P('miengB')
def f(): return mieng(1)

@P('mu')
def f():      # mũ đầu bếp cao gấp đôi Vua (1 m): đai, thân xếp nếp, chỏm phồng. Gốc ở mép dưới, úp lên đầu
    n_ = 14; nep = lambda P, n: mix('#d4dcec', '#ffffff', ss(n[:,1]*.4+n[:,2]*.4+np.cos(np.arctan2(P[:,0],P[:,2])*n_)*.45, -.7, .6))
    than = grid('than', lambda U, W: np.stack([(.142+.035*W+.007*np.cos(U*2*np.pi*n_))*np.sin(U*2*np.pi), .10+.64*W, (.142+.035*W+.007*np.cos(U*2*np.pi*n_))*np.cos(U*2*np.pi)], 1), n_*4, [0,.33,.66,1], nep, jitter=.004)
    trong = grid('trong', lambda U, W: np.stack([.143*np.sin(U*2*np.pi), .11*W, .143*np.cos(U*2*np.pi)], 1), 28, [0,1], '#c8ccdc', flip=True, jitter=0)
    phong = nhe('ph', [([ell((0,.84,0), .20,.155,.20)]+[ell((.155*math.sin(a),.80+.03*(i % 2),.155*math.cos(a)), .105,.115,.105) for i, a in enumerate(np.arange(7)*2*math.pi/7)], lambda P, n: mix('#d4dcec', '#ffffff', ss(n[:,1]*.7+n[:,2]*.4, -.6, .6)))], .8)
    dai = nhe('dai', [(lathe([(.146,0),(.156,.004),(.160,.055),(.158,.108),(.146,.112)], n=36), KEM), (extr(star(.036,.017), .010, (0,.056,.164)), VANG)], .8)
    return fuse('mu', [than, trong, phong, dai])
@P('maybot')
def f():      # đám mây bột: ba cụm b1..b3, gốc ở sàn giữa cụm giữa
    c = lambda P, n: mix('#e4d8c8', '#fffcf4', ss(n[:,1]*.7+n[:,2]*.4+nz3(P,5)*.25, -.7, .7)); O = []
    for k, (x, z) in enumerate(((-1.05,.0), (0,.22), (1.05,-.02))):
        g = np.random.default_rng(k+4); O.append(sculpt(f'b{k+1}', [([ell((x+dx, y, z+dz), r, r*.88, r*.8) for dx, y, dz, r in ((0,.34,0,.42), (-.42,.24,.05,.32), (.42,.26,.03,.33), (-.20,.62,-.05,.27), (.22,.58,-.02,.25), (0,.14,.22,.32))], c)], .036, tris_max=1300, clay_amp=0, pivot=(x,.05,z)))
    return O
@P('gang')
def f():      # găng tay lò nướng dày
    return nhe('gang', [([ell((0,-.075,0), .070,.095,.055), ell((.060,-.050,.010), .030,.052,.032,(0,0,-28))], Y('#f29080','#d8604c')), (cyl((0,.0,0), (0,.055,0), .058,.066, n=20), KEM), ([ell((q*.026,-.075+w*.03,.050), .010,.010,.006) for q in (-1,1) for w in (-1,1)], '#fff2dc')], .6)
@P('khan')
def f():      # bốn khăn giấy xòe quạt k1..k4, đếm được; gốc giữa
    O = []
    for k in range(4):
        x, a = -.075+.050*k, 24-16*k; c = (SAN, '#5aa8b8', VANG, '#82b886')[k]; q = lambda s: [(-s,-s),(s,-s),(s,s),(-s,s)]; O.append(nhe(f'k{k+1}', [(box((0,.003,0), .068,.0030,.068,.004), c), (box((0,.0045,0), .057,.0030,.057,.003), KEM), (extr(star(.022,.010), .003, (0,.0085,0), (-90,0,0)), c)], .4)); ob = O[-1]; ob.data.transform(Matrix.Translation(Vector(B((x,.007*k,.018*abs(k-1.5))))) @ Matrix.Rotation(math.radians(a), 4, 'Z')); ob.data.update(); set_pivot(ob, (x,.007*k,.018*abs(k-1.5)))
    return O
@P('bang10')
def f():      # bảng chấm điểm của Ớt; gốc ở tay cầm
    b = nhe('b', [(cap((0,-.10,0), (0,.10,0), .014), GODAM), (cyl((0,.24,-.012), (0,.24,.006), .150, n=36), SAN), (cyl((0,.24,-.010), (0,.24,.011), .128, n=36), KEM)], .8); return fuse('bang10', [b, chu('c', '10', .150, .010, (0,.187,.014), '#d8503c')])
@P('sot')
def f(): return nhe('sot', [([ell((0,0,0), .026,.018,.010), ell((.024,-.008,-.004), .014,.012,.008), ell((-.022,.008,-.004), .012,.010,.008)], Y('#f27460','#c8402c'))], .5)
@P('gio')
def f():      # luồng gió Vua thổi: ba dải cuộn, thổi về phía -x; gốc ở miệng
    L = []
    for y, z, l, r in ((.0,.0,.72,.055), (.085,.06,.50,.040), (-.075,.05,.54,.042)): L.append(tube([(-.04,y,z)]+[(-l*t, y+.018*math.sin(t*9), z) for t in (.25,.5,.75)]+[(-l+r*.2-r*math.sin(a), y+.0+r-r*math.cos(a), z) for a in np.linspace(.2, 4.4, 9)], .0115))
    return nhe('gio', [(L, '#ffffff')], .4)
# ═════ trang t6: cả phố kéo tới. Khách nặn thành CỤM BỐN BẠN (một cụm = một cái bánh = một lệnh vẽ), mặt nhìn ra +z, gốc ở sàn
DA, DA2 = '#f8d8bc', '#f0c4a0'
def tron8(c, r, ry=None, rz=None, rot=(0,0,0)): return ell(c, r, ry, rz, rot)
def nguoi(x, z, k, ao, toc, kieu, mieng='cuoi', tay='len', da=DA):      # người gỗ tròn trịa cao .54*k: thân chuông, đầu tròn, mắt đen, má hồng
    q = lambda a, b, c: (x+a*k, b*k, z+c*k); L = []; hy = .420
    L.append((lathe([(0,0),(.105*k,0),(.118*k,.03*k),(.100*k,.16*k),(.070*k,.29*k),(.040*k,.325*k),(0,.33*k)], (x,0,z), n=30), Y(mix(hexrgb(ao), hexrgb('#ffffff'), .30), ao)))
    L.append((ell(q(0,hy,0), .112*k,.106*k,.104*k), Y('#fff0e0', da)))
    if tay == 'len': L.append(([cap(q(s*.085,.255,.02), q(s*.165,.365,.045), .026*k, .022*k) for s in (-1,1)], ao, .38)); L.append(([ball(q(s*.172,.385,.047), .031*k) for s in (-1,1)], da, .26))
    elif tay == 'bung': L.append(([cap(q(s*.085,.25,.03), q(s*.050,.165,.108), .025*k, .022*k) for s in (-1,1)], ao, .38)); L.append(([ball(q(s*.036,.155,.118), .030*k) for s in (-1,1)], da, .26))
    L.append(([ell(q(s*.041,hy+.012,.094), .0165*k,.0225*k,.012*k) for s in (-1,1)], '#3a2f3c', .26)); L.append(([ball(q(s*.041+.006,hy+.021,.105), .0055*k) for s in (-1,1)], '#ffffff', .2)); L.append(([ell(q(s*.072,hy-.022,.076), .020*k,.013*k,.010*k) for s in (-1,1)], '#f6a8a0', .22))
    if mieng == 'cuoi': L.append((tube([q(.026*math.sin(a), hy-.030-.014*math.cos(a), .100) for a in np.linspace(-1.35,1.35,4)], .0052*k), '#a8505a', .3))
    else: L.append((ell(q(0,hy-.043,.090), .027*k,.029*k,.014*k), '#8c3c4a')); L.append((ell(q(0,hy-.058,.097), .016*k,.011*k,.009*k), '#f28a90', .22))
    if kieu in ('rau','non'): L.append(([ell(q(s*.024,hy-.018,.106), .026*k,.0095*k,.010*k,(0,0,-s*16)) for s in (-1,1)], '#7a5a50', .25))
    T = Y(mix(hexrgb(toc), hexrgb('#ffffff'), .28), toc)
    if kieu == 'non': L.append((lathe([(0,.215*k),(.02*k,.205*k),(.175*k,.045*k),(.178*k,.034*k),(.150*k,.044*k),(0,.13*k)], q(0,hy+.020,-.012), n=30), lambda P, n: mix('#e0b878', '#fff0c8', ss(np.sin(P[:,1]*260)*.35+n[:,1]*.6, -.3, .8))))
    elif kieu == 'mu': L.append((ell(q(0,hy+.050,-.006), .114*k,.078*k,.106*k), T)); L.append((ell(q(0,hy+.046,.105), .070*k,.012*k,.052*k), T))
    elif kieu == 'bui': L.append((ell(q(0,hy+.036,-.030), .118*k,.092*k,.092*k), T)); L.append((ball(q(0,hy+.142,-.030), .043*k), T))
    elif kieu == 'nơ': L.append((ell(q(0,hy+.036,-.030), .118*k,.092*k,.092*k), T)); L.append(([ell(q(s*.135,hy+.0,-.02), .040*k,.062*k,.040*k,(0,0,s*18)) for s in (-1,1)], T)); L.append(([ball(q(s*.115,hy+.050,-.01), .020*k) for s in (-1,1)], SAN))
    elif kieu == 'tai': L.append((ell(q(0,hy+.030,-.016), .121*k,.100*k,.104*k), T)); L.append(([ell(q(s*.058,hy+.160,-.012), .027*k,.070*k,.020*k,(0,0,-s*10)) for s in (-1,1)], T)); L.append(([ell(q(s*.058,hy+.160,.004), .015*k,.050*k,.010*k,(0,0,-s*10)) for s in (-1,1)], '#ffd0d4'))
    elif kieu == 'rau': L.append((ell(q(0,hy+.042,-.026), .117*k,.086*k,.094*k), T))
    else: L.append((ell(q(0,hy+.040,-.026), .118*k,.088*k,.096*k), T)); L.append((ell(q(.03,hy+.092,.060), .060*k,.026*k,.036*k,(0,0,-14)), T))
    return L
def cum(name, ds): return nhe(name, [q for d in ds for q in nguoi(*d)], .46)
@P('khachA')
def f(): return cum('khachA', [(-.150,.095,.94,'#5fa8b4','#8a6a58','non','cuoi','bung'), (.140,.110,.86,'#f0907c','#6a4c48','nơ','cuoi','len'), (-.020,-.115,1.16,'#b49ad4','#c8c4d0','bui','cuoi','len'), (.245,-.095,1.02,'#f6c860','#4a88a6','mu','cuoi','len')])
@P('khachB')
def f(): return cum('khachB', [(-.145,.105,.84,'#f6c860','#f8f0f4','tai','to','len'), (.135,.100,.95,'#82b886','#7a5a4c','rau','to','len'), (-.245,-.095,1.08,'#f29eb6','#7c5448','bui','to','len'), (.025,-.115,1.18,'#4a9cb0','#6a5048','ngan','to','len')])
@P('khachC')
def f(): return cum('khachC', [(-.140,.100,.90,'#82c0a8','#e8a060','mu','cuoi','len'), (.150,.105,.82,'#f6b0c0','#5c4a50','nơ','to','len'), (-.030,-.110,1.10,'#f0a878','#f0f0f8','tai','cuoi','len'), (.240,-.100,1.14,'#7ab0dc','#8a6a58','non','cuoi','len')])

def meo1(x, z, k, mau, duoi=1, liem=False):      # mèo ngồi, tai nhọn, đuôi cong
    q = lambda a, b, c: (x+a*k, b*k, z+c*k); C = Y(mix(hexrgb(mau), hexrgb('#ffffff'), .35), mau); hy = .305
    L = [([ell(q(0,.125,-.01), .098*k,.128*k,.092*k), ell(q(0,hy,.01), .118*k,.098*k,.098*k), *[cap(q(s*.042,.11,.070), q(s*.046,.022,.088), .026*k) for s in (-1,1)], *tube([q(duoi*.06,.045,-.06), q(duoi*.150,.06,-.05), q(duoi*.185,.15,-.04), q(duoi*.160,.235,-.04)], .022*k), *[cyl(q(s*.070,hy+.055,.005), q(s*.098,hy+.165,.0), .046*k, .004*k, n=10) for s in (-1,1)]], C)]
    L.append(([ell(q(0,.125,.052), .062*k,.088*k,.050*k), ell(q(0,hy-.030,.085), .052*k,.036*k,.032*k), *[ball(q(s*.047,.020,.098), .028*k) for s in (-1,1)]], '#fff8ee', .3)); L.append(([ell(q(s*.050,hy+.014,.096), .017*k,.024*k,.013*k) for s in (-1,1)], '#3a2f3c', .26)); L.append(([ball(q(s*.050+.006,hy+.024,.108), .006*k) for s in (-1,1)], '#ffffff', .2))
    L.append((ell(q(0,hy-.012,.116), .012*k,.009*k,.008*k), '#f08a90', .22)); L.append(([ell(q(s*.076,hy+.095,.016), .014*k,.034*k,.010*k,(0,0,-s*14)) for s in (-1,1)], '#ffc4c8', .22))
    L.append(((ell(q(.0,hy-.048,.114), .017*k,.024*k,.010*k), '#f27a88', .26)) if liem else (tube([q(.018*t, hy-.043+.009*abs(t), .117) for t in (-1.2,-.6,0,.6,1.2)], .0042*k), '#a8505a', .3))
    return L
@P('meoA')
def f(): return nhe('meoA', [q for d in ((-.140,.100,1.0,'#f0a860',-1,True),(.140,.105,.92,'#9aa6c0',1,False),(-.250,-.100,1.12,'#fff2e0',-1,False),(.030,-.110,1.22,'#c89878',1,True)) for q in meo1(*d)], .40)
@P('meoB')
def f(): return nhe('meoB', [q for d in ((-.145,.100,.94,'#fff2e0',-1,False),(.145,.100,1.04,'#e8946c',1,True),(-.030,-.110,1.18,'#8e9ab8',-1,True),(.250,-.100,1.08,'#f0c078',1,False)) for q in meo1(*d)], .40)

# bánh chín cỡ .43, bốn miếng tách nhau một khe chữ thập (đếm được bốn). ca = mỗi miếng một con cá
def banhnho(y0=0, ca=False, res=.5):
    L, R0 = [], .205
    for p in range(4):
        m = math.radians(45+90*p); cx, cz = .0085*math.sin(m), .0085*math.cos(m); an = np.radians(np.linspace(90*p+1.0, 90*p+89.0, 7)); q = lambda r: [(cx, cz)]+[(cx+r*math.sin(t), cz+r*math.cos(t)) for t in an]
        f_ = lambda pts, y, h: extr([(x, -z) for x, z in pts], h, (0, y0+y+h/2, 0), (-90,0,0)); L += [(f_(q(.196), 0, .016), '#e0a058'), (f_(q(.178), .001, .019), '#e8604c'), (f_(q(.168), .002, .021), '#ffe29c'), (tube([(cx+.192*math.sin(t), y0+.019, cz+.192*math.cos(t)) for t in an], .0145), lambda P, n: mix('#c8803c', '#ffd890', ss(n[:,1], -.3, .9)), .36)]
        if ca: c = (cx+.108*math.sin(m), y0+.030, cz+.108*math.cos(m)); d = math.degrees(m); u = lambda a, b: (c[0]+a*math.cos(m)+b*math.sin(m), c[1], c[2]-a*math.sin(m)+b*math.cos(m)); L += [(ell(c, .044,.010,.022,(0,d,0)), Y('#9cd0ec','#5a9cc8')), (extr([(0,0),(.030,.024),(.030,-.024)], .010, u(.036,0), (-90,d,0)), '#5a9cc8'), (ball(u(-.026,.006)[:1]+(c[1]+.008,)+u(-.026,.006)[2:], .0055), '#2f3a48')]
        else:
            for dg, r, col in ((-24,.120,'#e4523e'),(22,.135,'#e4523e')): a = m+math.radians(dg); L.append((cyl((r*math.sin(a),y0+.021,r*math.cos(a)), (r*math.sin(a),y0+.027,r*math.cos(a)), .0225, n=22), col))
            L.append((ell((.072*math.sin(m),y0+.026,.072*math.cos(m)), .015,.010,.015), '#7cac48', .3))
    return L
@P('bachin')
def f(): return nhe('bachin', banhnho(), .5)
@P('baca')
def f(): return nhe('baca', banhnho(ca=True), .5)

@P('khienA')
def f():      # bốn bạn kiến đội một cái đĩa có bánh, đi về phía +z
    L = [(lathe([(0,.236),(.10,.236),(.150,.246),(.232,.264),(.236,.271),(.150,.257),(0,.250)], n=40), lambda P, n: np.where((np.hypot(P[:,0],P[:,2]) > .205)[:,None], hexrgb('#5aa8b8'), hexrgb('#fffaf0')))]; L += banhnho(.255)
    NAU = Y('#c88468','#8a5044')
    for x, z in ((-.115,.125),(.115,.125),(-.115,-.115),(.115,-.115)):
        L.append(([ell((x,.092,z-.070), .044,.042,.054), ball((x,.098,z-.008), .031), ell((x,.128,z+.052), .050,.047,.046), *[cap((x+s*.020,.10,z-.01), (x+s*.030,.235,z-.005), .0085) for s in (-1,1)], *[cap((x+s*.022,.085,z+dz), (x+s*.052,.008,z+dz*1.7), .0085) for s in (-1,1) for dz in (-.030,.012)]], NAU, .34))
        L.append(([c for s in (-1,1) for c in tube([(x+s*.018,.165,z+.062),(x+s*.034,.200,z+.085),(x+s*.040,.205,z+.104)], .0055)], NAU, .22)); L.append(([ell((x+s*.020,.134,z+.090), .0130,.0165,.009) for s in (-1,1)], '#ffffff', .24)); L.append(([ball((x+s*.019,.133,z+.098), .0070) for s in (-1,1)], '#2f2630', .2))
    return nhe('khienA', L, .42)

@P('dedo')
def f():      # đế bánh sống phết sốt: 'phang' lúc bay, 'mu' lúc úp lên đầu (rủ xuống như cây nấm). Gốc: tâm mặt dưới
    def mau(P, n): r = np.hypot(P[:,0], P[:,2]); do = ss(r+nz3(P,14)*.014, .222, .206)*(n[:,1] > -.1); return mix('#f8dcb0', mix('#e8604c', '#f68a74', ss(n[:,1], .2, 1)), do)
    pr = [(0,0),(.12,0),(.225,.002),(.252,.012),(.262,.028),(.252,.044),(.232,.046),(.214,.036),(.14,.036),(.07,.036),(0,.036)]; r_, y_ = np.array(pr).T; ws = np.linspace(0, 1, len(pr))
    a = grid('a', lambda U, W: np.stack([np.interp(W,ws,r_)*(1+.02*np.cos(U*6*np.pi))*np.sin(U*2*np.pi), np.interp(W,ws,y_), np.interp(W,ws,r_)*(1+.02*np.cos(U*6*np.pi))*np.cos(U*2*np.pi)], 1), 40, list(ws), mau, jitter=.006)
    cham = ((0,0,.044),(60,.120,.032),(135,.135,.038),(205,.115,.030),(275,.140,.036),(340,.130,.034)); b = nhe('b', [([ell((r*math.sin(math.radians(g)), .038, r*math.cos(math.radians(g))), s, .009, s) for g, r, s in cham], '#fffaf0')], .5); O = [fuse('phang', [a, b], pivot=(0,0,0))]
    def vom(r): return .150*math.sqrt(max(0, 1-(r/.262)**2))
    def mau2(P, n): k = (n[:,1] > -.15)*ss(P[:,1]+nz3(P,14)*.010, -.030, -.012); return mix('#f8dcb0', mix('#e8604c', '#f68a74', ss(n[:,1], .2, 1)), k)
    pr = [(0,.150)]+[(.262*math.sin(t), .150*math.cos(t)) for t in np.linspace(.2, 1.5, 9)]+[(.276,-.012),(.280,-.032),(.268,-.048),(.248,-.044),(.236,-.020),(.20,.040),(.12,.090),(0,.105)]; r2, y2 = np.array(pr).T; w2 = np.linspace(0, 1, len(pr))
    def ham(U, W): r = np.interp(W,w2,r2); y = np.interp(W,w2,y2); k = np.clip((r-.17)/.1, 0, 1); a = U*2*np.pi; return np.stack([r*(1+k*.035*np.cos(a*5))*np.sin(a), y-k*.022*np.cos(a*5+.5), r*(1+k*.035*np.cos(a*5))*np.cos(a)], 1)
    a = grid('a', ham, 40, list(w2), mau2, flip=True, jitter=.006); c2 = []
    for g, r, s in ((0,0,.050),(20,.165,.042),(80,.150,.036),(140,.170,.042),(200,.150,.038),(262,.168,.044),(320,.158,.036)): x, z = r*math.sin(math.radians(g)), r*math.cos(math.radians(g)); ti = math.degrees(math.atan2(.150*r/.262**2, max(.2, math.sqrt(max(0,1-(r/.262)**2))))); c2.append(ell((x, vom(r)+.002, z), s, .010, s, (ti*math.cos(math.radians(g)), 0, -ti*math.sin(math.radians(g)))))
    O.append(fuse('mu', [a, nhe('c', [(c2, '#fffaf0')], .5)], pivot=(0,0,0))); return O

@P('muan')
def f():      # mũ đầu bếp bị gặm: 'm1' sứt hai bên, 'm2' còn một mẩu lởm chởm, 'm3' chỉ còn cái vành. Cỡ như lúc Vua đội gọn
    nep = lambda P, n: mix('#d4dcec', '#ffffff', ss(n[:,1]*.4+n[:,2]*.4+np.cos(np.arctan2(P[:,0],P[:,2])*14)*.45, -.7, .6)); O = []
    def vanh(): return nhe('dai', [(lathe([(.146,0),(.156,.004),(.160,.050),(.158,.092),(.146,.096),(.140,.090),(.138,.006)], n=36), KEM), (extr(star(.034,.016), .010, (0,.050,.164)), VANG)], .8)
    def than(name, H, can):      # ống vải, mép trên theo hàm H(góc)
        g = lambda U, W, k: np.stack([(.142+.028*W+.007*np.cos(U*28*np.pi))*k*np.sin(U*2*np.pi), .06+W*(H(U*2*np.pi)-.06), (.142+.028*W+.007*np.cos(U*28*np.pi))*k*np.cos(U*2*np.pi)], 1)
        return [grid(name, lambda U, W: g(U, W, 1), 84, [0,.33,.66,1], nep, jitter=.004), grid(name+'i', lambda U, W: g(U, W, .965), 84, [0,.5,1], '#c4c8da', flip=True, jitter=0)]
    can = lambda a, cs: sum(d*np.maximum(0, np.cos(np.clip((np.angle(np.exp(1j*(a-c))))/w, -1, 1)*np.pi/2))**.55 for c, w, d in cs)      # vết cắn tròn: góc, nửa bề rộng, sâu
    O.append(fuse('m1', [vanh(), *than('t', lambda a: .36-can(a, ((1.25,.42,.17),(.62,.26,.09),(-1.15,.38,.15),(-.55,.24,.06),(3.0,.5,.12))), 0), nhe('ph', [([ell((x,.375,z), .085,.075,.085) for x, z in ((0,.10),(-.04,-.10),(.05,-.04))], '#ffffff')], .6)], pivot=(0,0,0)))
    O.append(fuse('m2', [vanh(), *than('t', lambda a: .235-can(a, ((.95,.34,.11),(.25,.30,.13),(-.45,.32,.09),(-1.2,.36,.13),(2.2,.4,.12),(-2.3,.4,.10))), 0)], pivot=(0,0,0)))
    O.append(fuse('m3', [vanh(), *than('t', lambda a: .104+.016*np.abs(np.cos(a*6.5+.4)), 0)], pivot=(0,0,0))); return O

@P('canlo')
def f():      # cần lò: trụ, mặt số nửa vòng 6 tới 12, 'can' cái cần gạt (gốc = trục, dựng đứng lúc góc 0). Trục cao .62
    H, R1 = .62, .46; a_ = lambda k: math.radians((9-k)*26); L = [(cyl((0,0,-.03), (0,.045,-.03), .20, n=32), '#4a88a6'), (cyl((0,.04,-.05), (0,H,-.05), .045, n=18), '#5c7c94')]
    nua = [(R1*1.10*math.cos(t), R1*1.10*math.sin(t)) for t in np.linspace(math.radians(-6), math.radians(186), 34)]; L += [(extr(nua, .035, (0,H,-.030)), '#5aa8a0'), (extr([(x*.945, y*.945+.004) for x, y in nua], .010, (0,H,-.010)), '#fffaf0'), (tube([(.215*math.sin(t), H+.215*math.cos(t), -.002) for t in np.linspace(a_(12), a_(6), 20)], .010), '#f6c8b0')]
    than = nhe('than', L, .8); so = [chu(f's{k}', str(k), .118, .010, (-R1*.80*math.sin(a_(k)), H+R1*.80*math.cos(a_(k))-.042, -.004), '#4a5a74') for k in range(6, 13)]
    can = nhe('can', [(cyl((0,H,.0), (0,H,.050), .060, n=28), '#ffc84a'), (cap((0,H,.034), (0,H+.185,.034), .019), '#c8d4e0'), (ball((0,H+.215,.040), .052), Y('#ffa08c','#e0584a'))], .9, pivot=(0,H,0)); return [fuse('than', [than, *so], pivot=(0,0,0)), can]
P.run()
