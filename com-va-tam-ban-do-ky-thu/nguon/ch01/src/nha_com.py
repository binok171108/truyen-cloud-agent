"""PHÒNG GÁC CỦA CỐM: một căn phòng áp mái, mở mặt trước, dùng ở chương 1, 6 và 10.
Cách gọi (trong src/world.py của chương):
    import sys; sys.path.insert(0, '/home/user/book/ch01/src')
    from nha_com import phong_com, gau_prims, chan_prims
    W.zone('a'); phong_com(W)                                   # đủ đồ, rèm mở sẵn, ban ngày
    W.zone('c'); phong_com(W, ngoai='dem', den=True, bong=None) # ban đêm (chương 10): trăng ngoài cửa sổ, đèn đêm sáng
Tham số
    x      0.0     dời cả phòng sang ngang (mét, tính từ tâm khu). Mặt trước luôn ở z = -0.35, vách sau z = -3.15, sàn cao 0.05
    rem    True    True = rèm vàng đã vén (tĩnh) · False = không vẽ rèm (chương tự làm rèm bằng prop như chương 1, mẫu 'rem' trong ch01/src/props.py)
    canh   True    True = có nan cửa sổ (tĩnh) · False = lỗ cửa trống (chương 1 dùng prop 'canhcua')
    ban    ('sach','but','den')   đồ trên bàn học, chọn trong: sach but den ly bapcai(không có) · () = bàn trống, mark 'ban_com' ở giữa mặt bàn
    gau    True    gấu bông ngồi trên giường · False nếu chương làm gấu bằng prop (mẫu: gau_prims())
    chan   True    chăn đắp phẳng trên giường · False nếu chương làm chăn bằng prop (mẫu: chan_prims())
    bong   ('#f58ab8','#a98ae0')  hai quả bóng bay buộc đầu giường và cạnh giá sách, None = không có
    den    False   True = chụp đèn ngủ hình nấm sáng ấm (chỉ thấy rõ khi light là dusk, night)
    ngoai  'ngay'  cảnh ngoài cửa sổ tròn: 'ngay' trời xanh, tán cây · 'thu' tán cây vàng cam · 'dem' trời đêm, trăng, sao
Toạ độ quan trọng (x tính từ tâm phòng, mét)
    cửa sổ tròn  tâm (CUA_X, CUA_Y) = (-0.15, 1.56), bán kính 0.64, mặt vách z = -3.15; khoảng trống phía ngoài tới z = -4.2 (Sao Ước, Bác Cú bay ở z -3.45 tới -3.95)
    giường       x -2.52…-1.02, z -2.90…-2.05, mặt đệm y 0.47, gối ở x -2.24, đầu giường bên trái
    bệ cửa sổ    x -0.92…0.70, z -3.13…-2.72, mặt y 0.50 (ngồi được)
    bàn học      tâm (1.30, -1.78), rộng 1.24, sâu 0.60, mặt y 0.57; người đứng sau bàn ở z -2.36
    giá sách     tâm (1.72, -2.98), cao 0.98; trần dốc: vách hông cao 1.2, nóc 3.35 ở giữa
Mark (toạ độ thế giới trong world.json, dùng thẳng trong kịch bản): giuong (mặt đệm, giữa giường) · goi · becua (mặt bệ) · cuaso (tâm cửa sổ) · ban_com · giasach (mặt nóc giá) · den_com · bongA, bongB (chỗ buộc bóng bay)
Khoảng trống cho người đứng: z -0.55…-1.95 khắp phòng (trừ bàn), trước giường z ≥ -1.75, sau bàn z ≈ -2.36.
"""
import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import dots, bloom, line, cushion, vaseL, clockL

CUA_X, CUA_Y, CUA_R, ZS, ZT, SAN = -.15, 1.56, .64, -3.15, -.35, .05
RONG, VACH, NOC = 5.4, 1.20, 3.35
KEM, GO, GOD, LAM, VANG = '#fffaf0', '#e2b886', '#b98a62', '#4a88a6', '#f6c65c'

def gau_prims(s=1.0):
    """gấu bông ngồi, gốc ở mông, cao khoảng 0.34 m: [(khối, màu)] cho sculpt() hoặc W.clay()"""
    e = lambda c, r, rot=(0,0,0): ell(tuple(v*s for v in c), *(v*s for v in r), rot)
    long_ = lambda P, n: mix('#b97f52', '#eec492', ss(n[:,1]*.7+n[:,2]*.5+nz3(P, 42/s)*.35, -.6, .9)); bung = '#fbe6c4'
    return [([e((0,.088,0), (.084,.092,.074)), e((0,.232,.006), (.086,.078,.076)), e((-.070,.296,0), (.031,.031,.018)), e((.070,.296,0), (.031,.031,.018)), e((-.098,.118,.034), (.030,.058,.030), (0,0,-34)), e((.098,.118,.034), (.030,.058,.030), (0,0,34)), e((-.066,.036,.080), (.036,.034,.062), (0,-16,0)), e((.066,.036,.080), (.036,.034,.062), (0,16,0))], long_),
        ([e((0,.086,.040), (.056,.064,.042)), e((0,.212,.066), (.040,.030,.028)), e((-.070,.297,.013), (.018,.018,.010)), e((.070,.297,.013), (.018,.018,.010)), e((-.074,.036,.136), (.022,.022,.010)), e((.074,.036,.136), (.022,.022,.010))], bung),
        ([e((-.034,.246,.076), (.0095,.0105,.008)), e((.034,.246,.076), (.0095,.0105,.008)), e((0,.224,.092), (.013,.009,.008))], '#4a3a40'),
        ([e((-.036,.158,.066), (.030,.022,.014), (0,0,-16)), e((.036,.158,.066), (.030,.022,.014), (0,0,16)), e((0,.158,.072), (.013,.013,.012))], '#e8604c')]

def _hoa_chan(P, n, x0=0, z0=0):      # chăn chắp ô vuông màu dịu
    u, v = np.floor((P[:,0]-x0)/.17+50).astype(int), np.floor((P[:,2]-z0)/.17+50+(np.abs(P[:,1])*0)).astype(int); C = np.array([hexrgb(c) for c in ('#f6b8c4', '#fff2dc', '#a8d4e6', '#fbd98a', '#c4e2b4')]); c = C[(u*2+v*3) % 5]
    du, dv = np.abs(((P[:,0]-x0)/.17+50) % 1-.5), np.abs(((P[:,2]-z0)/.17+50) % 1-.5); return np.where((np.maximum(du, dv) > .455)[:,None], hexrgb('#fffaf0'), c)
def chan_prims(cx=.0, w=1.10, d=.90):
    """chăn trải phẳng, gốc ở giữa mặt đệm, rủ mép trước"""
    return [([box((cx,.028,.0), w/2, .034, d/2, .03), box((cx,-.085,d/2+.004), w/2, .130, .020, .018)], _hoa_chan)]

def _tuong_tron(W, x, z, x0, x1, col, tex, d=1):      # vách hồi hình ngũ giác, khoét lỗ tròn
    P = [(x0,SAN*0), (x1,0), (x1,VACH), (x,NOC), (x0,VACH)]; c = (x+CUA_X, CUA_Y); A = sorted(set([round(2*math.pi*k/36, 5) for k in range(36)]+[round(math.atan2(q[1]-c[1], q[0]-c[0]) % (2*math.pi), 5) for q in P]))
    def ra(a):
        dx, dy = math.cos(a), math.sin(a); best = 1e9
        for i in range(5):
            (ax, ay), (bx, by) = P[i], P[(i+1) % 5]; ex, ey = bx-ax, by-ay; D = dx*ey-dy*ex
            if abs(D) < 1e-9: continue
            t = ((ax-c[0])*ey-(ay-c[1])*ex)/D; s = ((ax-c[0])*dy-(ay-c[1])*dx)/D
            if t > 0 and -1e-6 <= s <= 1+1e-6: best = min(best, t)
        return (c[0]+dx*best, c[1]+dy*best)
    n = len(A); V_ = [(c[0]+CUA_R*math.cos(a), c[1]+CUA_R*math.sin(a), z) for a in A]+[(*ra(a), z) for a in A]
    W.mesh(V_, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], col, 'propClean' if d > 0 else 'architecture', tex, flip_to=(0,0,d))

def _ngoai(W, x, kieu):      # một mảng trời vẽ sẵn sau cửa sổ: nhìn ra là ngọn cây và trời, đúng cảm giác ở trên gác
    cx = x+CUA_X; Z = -4.42; T = dict(ngay=('#fff6dc','#bfe6f2','#7cc4ea'), thu=('#fff0d0','#cfe6ee','#86c2e4'), dem=('#8094d2','#4a66b4','#2f4894'))[kieu]
    V_ = [(cx-1.12+2.24*i/6, .55+2.1*j/8, Z) for j in range(9) for i in range(7)]; W.mesh(V_, [(j*7+i, j*7+i+1, (j+1)*7+i+1, (j+1)*7+i) for j in range(8) for i in range(6)], lambda P, n: np.where((P[:,1] < 1.6)[:,None], mix(T[0], T[1], ss(P[:,1], .9, 1.6)), mix(T[1], T[2], ss(P[:,1], 1.6, 2.4))), 'distant', flip_to=(0,0,1), bake=False, smooth_=True)
    if kieu == 'dem':
        W.add(ell((cx+.30,1.92,Z+.05), .15,.15,.03), '#fff2c0', 'glow', res=.6); dots(W, [(cx+a, b, Z+.03) for a, b in ((-.5,1.95),(-.3,1.7),(-.1,2.05),(.05,1.75),(.55,1.6),(-.62,1.6),(.15,1.5),(-.42,2.2))], .016, '#fff6d8', 'glow')
    else:
        for a, b, r in ((-.42,1.92,.13), (-.27,1.95,.17), (-.10,1.91,.12), (.42,1.68,.10), (.55,1.70,.13), (.68,1.67,.09)): W.add(ell((cx+a,b,Z+.04), r, r*.62, .03), lambda P, n: mix('#d4e6f2', '#ffffff', ss(n[:,1], -.4, .5)), 'distant', res=.42, bake=False)
    la = dict(ngay=('#3f9454','#a8dc62'), thu=('#d8743c','#fbd070'), dem=('#2a5a70','#5a8c98'))[kieu]; r = random.Random(4)
    for k in range(13): a = -1.0+2.0*k/12; W.add(ell((cx+a, .98+.13*math.sin(k*1.9)+r.uniform(-.03,.03), Z+.12+.10*(k % 2)), .20, .24, .10), lambda P, n: mix(*la, ss(n[:,1]+nz3(P, 9)*.5, -.4, .9)), 'foliage', res=.42)

def phong_com(W, x=0.0, rem=True, canh=True, ban=('sach','but','den'), gau=True, chan=True, bong=('#f58ab8','#a98ae0'), den=False, ngoai='ngay'):
    x0, x1 = x-RONG/2, x+RONG/2; doc = (NOC-VACH)/(RONG/2); tran = lambda q: VACH+(RONG/2-abs(q))*doc; F = SAN; GIAY = '#cde4f4'
    # vỏ nhà: sàn gỗ, vách hồi có lỗ tròn, hai vách thấp, hai mái dốc lát ván kem, kèo gỗ
    _ngoai(W, x, ngoai); _tuong_tron(W, x, ZS, x0, x1, GIAY, 'plaster'); _tuong_tron(W, x, ZS-.12, x0, x1, '#fdf4e4', 'clapboard', -1)
    W.mesh([(x0-.08,F,ZT+.08),(x1+.08,F,ZT+.08),(x1+.08,F,ZS),(x0-.08,F,ZS)], [(0,1,2,3)], '#ffffff', 'wood', 'deck', flip_to=(0,1,0)); W.box((x,F/2-.01,ZT+.10), (RONG+.24,.10,.08), GOD, 'wood')
    for s, xx in ((1,x0), (-1,x1)):
        W.mesh([(xx,0,ZS),(xx,0,ZT),(xx,VACH,ZT),(xx,VACH,ZS)], [(0,1,2,3)], GIAY, 'propClean', 'plaster', flip_to=(s,0,0)); W.mesh([(xx-s*.12,0,ZS-.1),(xx-s*.12,0,ZT),(xx-s*.12,VACH,ZT),(xx-s*.12,VACH,ZS-.1)], [(0,1,2,3)], '#fdf4e4', 'architecture', 'clapboard', flip_to=(-s,0,0))
        W.box((xx-s*.06,VACH/2,ZT), (.18,VACH+.04,.14), KEM, 'trim'); W.block(xx-s*.06, (ZS+ZT)/2, .08, (ZT-ZS)/2)
        W.box((xx+s*.018,.30,(ZS+ZT)/2), (.035,.52,ZT-ZS-.1), KEM, 'trim'); W.box((xx+s*.03,.57,(ZS+ZT)/2), (.06,.05,ZT-ZS-.1), GO, 'wood')
        W.mesh([(xx,VACH-.01,ZT+.02),(xx,VACH-.01,ZS),(x,NOC-.01,ZS),(x,NOC-.01,ZT+.02)], [(0,1,2,3)], '#ffe9c4', 'propClean', 'clapboard', flip_to=(s,-1,0), bake=False)      # propClean: trần quay xuống vẫn sáng ấm, không ngả xám lam
        for z in (-1.25, -2.2): W.add(cyl((xx+s*.02,VACH-.02,z), (x,NOC-.06,z), .050, n=8), GO, 'wood', res=1)
    W._rp = 'roofo'; W._roof(x0-.12, x1+.12, ZT, ZS-.12, VACH-.02, NOC+.04, 'z', .30, 'tiles', '#ee8a62', thick=.12, ridge='#c0645a'); W._rp = 'roof'
    W.add(cyl((x,NOC-.12,ZT-.05), (x,NOC-.12,ZS), .055, n=8), GO, 'wood', res=1); W.box((x,2.52,-2.2), (2*(NOC-2.52)/doc,.09,.09), GO, 'wood')
    W.add([cyl((x+math.cos(a)*.17,2.98+math.sin(a)*.17,ZT+.34), (x+math.cos(a+.79)*.17,2.98+math.sin(a+.79)*.17,ZT+.34), .001) for a in (0,)], KEM, res=.3) if 0 else None
    # chân tường ván kem, giấy dán tường chấm sao
    W.box((x,.30,ZS+.02), (RONG-.04,.52,.035), KEM, 'trim'); W.box((x,.575,ZS+.035), (RONG-.04,.05,.07), GO, 'wood')
    for k in range(17): W.box((x-RONG/2+.3+.3*k,.30,ZS+.042), (.012,.46,.008), '#e4d8c4', 'trim') if abs(-RONG/2+.3+.3*k) < RONG/2-.1 else None
    V_, F_ = [], []; r = random.Random(11)
    for i in range(19):
        for j in range(12):
            a, b = -2.62+.29*i+(.145 if j % 2 else 0), .72+.205*j
            if b > tran(a)-.10 or math.hypot(a-CUA_X, b-CUA_Y) < CUA_R+.13: continue
            q = .030 if (i+j) % 3 else .044; o = len(V_); V_ += [(x+a+(q if k % 2 == 0 else q*.36)*math.sin(k*math.pi/4), b+(q if k % 2 == 0 else q*.36)*math.cos(k*math.pi/4), ZS+.008) for k in range(8)]; F_.append(tuple(range(o, o+8)))
    W.mesh(V_, F_, '#fff6d4', 'trim', flip_to=(0,0,1), bake=False)
    # khung cửa sổ tròn, bệ cửa sổ có ngăn kéo và gối
    cx = x+CUA_X; W.add(ring((cx,CUA_Y,ZS+.02), CUA_R+.035, .055, axis='z', n=26), KEM, 'trim', res=.36); W.add(ring((cx,CUA_Y,ZS-.10), CUA_R+.02, .05, axis='z', n=20), KEM, 'trim', res=.3)
    if canh: W.box((cx,CUA_Y,ZS-.05), (.035,CUA_R*2,.03), KEM, 'trim'); W.box((cx,CUA_Y,ZS-.05), (CUA_R*2,.035,.03), KEM, 'trim')
    bx = x-.11; W.box((bx,F+.215,-2.925), (1.62,.43,.40), KEM, 'prop'); W.box((bx,F+.440,-2.915), (1.70,.04,.45), GO, 'wood')
    for s in (-1, 1): W.box((bx+s*.39,F+.21,-2.722), (.70,.30,.02), '#a9d3e2', 'trim'); W.ball((bx+s*.39,F+.21,-2.70), .024, VANG, res=.3)
    W.mark('becua', bx, F+.46, -2.90); W.mark('cuaso', cx, CUA_Y, ZS); W.block(bx, -2.925, .84, .22); cushion(W, bx-.60, F+.46, -2.87, '#f29eb6', .16); cushion(W, bx+.61, F+.46, -2.87, '#5fa8c0', .16)
    if rem:
        W.add(cyl((cx-1.02,2.32,ZS+.10), (cx+1.02,2.32,ZS+.10), .020, n=8), GOD, res=1)
        for s in (-1, 1):
            V_, F_ = [], []
            for j in range(9):
                t = j/8; ww = .40-.17*math.sin(min(1,t*1.25)*math.pi)
                for i in range(13): u = i/12; V_.append((cx+s*(1.0-ww*u), 2.30-1.72*t, ZS+.10+.028*math.sin(u*22)))
            F_ = [(j*13+i, (j+1)*13+i, (j+1)*13+i+1, j*13+i+1) for j in range(8) for i in range(12)]; W.mesh(V_, F_, lambda P, n: mix('#f2b94c', '#ffe6a0', ss(n[:,0]*.5+n[:,2]*.6, .2, .9)), bake=False, smooth_=True, flip_to=(0,0,1)); W.add(ell((cx+s*.90,1.36,ZS+.11), .13,.026,.05), '#fff6dc', res=.4)
    # giường gỗ, đệm, gối, chăn
    gx, gz, gy = x-1.77, -2.475, F+.42; W.box((x-2.56,F+.44,gz), (.07,.88,.92), GO, 'wood'); W.box((x-2.56,F+.90,gz), (.10,.06,.98), GOD, 'wood'); W.box((x-.985,F+.27,gz), (.07,.54,.92), GO, 'wood'); W.box((x-.985,F+.55,gz), (.10,.06,.98), GOD, 'wood')
    W.add([ell((x-2.52,F+.66,gz), .012,.10,.10)], '#f6c65c', res=.4); W.box((gx,F+.20,gz), (1.52,.16,.88), GO, 'wood'); W.box((gx,F+.345,gz), (1.48,.15,.86), KEM, 'prop')
    for zz in (gz-.40, gz+.40): [W.ball((xx,F+h_,zz), .045, VANG, res=.35) for xx, h_ in ((x-2.56,.96), (x-.985,.61))]
    W.clay([(ell((0,.075,0), .17,.085,.33), lambda P, n: mix('#dce8f4', '#ffffff', ss(n[:,1], -.4, .6)))], (x-2.27,gy-.02,gz), voxel=.018, tris=420); W.mark('goi', x-2.27, gy+.11, gz); W.mark('giuong', gx, gy, gz); W.block(gx, gz, .83, .47); W.clear(x-2.6, x-.9, -3.0, -1.95)
    if chan: W.add(chan_prims(-.0)[0][0], lambda P, n: _hoa_chan(P, n), at=(gx+.18,gy,gz), res=.6, bake=False); W.add(box((gx-.36,gy+.045,gz), .07, .032, .455, .025), KEM, res=.6)
    if gau: W.clay(gau_prims(), (x-1.42,gy+(.055 if chan else 0),gz-.14), 18, voxel=.012, tris=1300)
    for s in (0, 1): W.box((gx-.36+.72*s,F+.10,gz+.435), (.66,.13,.03), '#a9d3e2', 'trim'); W.ball((gx-.36+.72*s,F+.10,gz+.458), .020, VANG, res=.3)
    # bàn học bên phải và ghế, đèn ngủ hình nấm
    dx, dz = x+1.30, -1.78; top = W.table(dx, dz, 1.24, .60, .52, col=GO, leg=GOD); W.mark('ban_com', dx, top, dz)
    W.box((dx+.42,F+.36,dz+.05), (.34,.16,.42), '#a9d3e2', 'trim'); W.ball((dx+.42,F+.36,dz+.27), .020, VANG, res=.3)
    if 'sach' in ban: W.books(dx+.47, top, dz-.17, 3, .85, lying=True); W.books(dx+.47, top+.09, dz-.17, 1, .8, lying=True)
    if 'but' in ban:
        W.add(lathe([(.036,0),(.042,.10),(.034,.10),(.030,.02)], (dx-.52,top,dz-.18)), '#e8604c', res=.4); W.add([cap((dx-.52+a*.012,top+.03,dz-.18+b*.012), (dx-.52+a*.036,top+.19,dz-.18+b*.02), .007) for a, b in ((-1,0),(1,1),(0,-1))], VANG, res=.3)
    if 'ly' in ban: W.add(lathe([(.036,0),(.042,.08),(.035,.08),(.03,.015)], (dx+.25,top,dz+.16)), KEM, res=.4)
    if 'den' in ban:
        hx, hz = dx+.50, dz+.16; W.add([cyl((hx,top,hz), (hx,top+.10,hz), .040, .030, n=12)], KEM, res=1); W.add(lathe(curve([(.02,.085),(.105,.095),(.098,.15),(.055,.195),(0,.205)], 3), (hx,top,hz)), '#f07a5c', res=.5); dots(W, [(hx+.075*math.cos(a), top+.155, hz+.075*math.sin(a)) for a in (.5,1.5,2.6)], .014, '#fff6e2'); W.mark('den_com', hx, top+.12, hz)
        if den: W.add(lathe(curve([(.02,.083),(.108,.093),(.101,.15),(.057,.198),(0,.208)], 3), (hx,top,hz)), '#ffcf7c', 'glow', res=.5); W.add(cyl((hx,top+.02,hz), (hx,top+.09,hz), .043, n=12), '#fff0c0', 'glow', res=1)
    # giá sách thấp dưới mái dốc, đồ chơi trên nóc
    W.shelf(x+1.72, -2.98, 1.30, .98, .28, 3, '#f4e4c8', 'books'); sy = F+.98; W.mark('giasach', x+1.72, sy, -2.98)
    W.add([ball((x+1.36,sy+.155,-2.98), .095)], lambda P, n: mix('#5fb0d4', '#a8d87c', ss(nz3(P, 9, 3), .0, .25)), res=.6); W.add(ring((x+1.36,sy+.155,-2.98), .112, .007, axis='z', n=16, a0=-60, a1=120)+[cyl((x+1.36,sy,-2.98),(x+1.36,sy+.03,-2.98),.06,.03,n=12), cap((x+1.36,sy+.02,-2.98),(x+1.36,sy+.07,-2.98),.012)], VANG, res=.35)
    W.add([box((x+1.86,sy+.045,-2.96), .15,.035,.045,.02)], '#e8604c', res=.5); W.add(cap((x+1.86,sy+.06,-2.96),(x+1.86,sy+.32,-2.96),.007), GOD, res=.3); W.add(extr([(0,0),(0,.20),(-.13,0)], .01, (x+1.85,sy+.10,-2.96)), KEM, res=.4); W.add(extr([(0,0),(0,.16),(.10,0)], .01, (x+1.87,sy+.10,-2.96)), '#a9d3e2', res=.4)
    W.picture(x+1.33, 1.66, ZS, .44, .34, 'boat', frame=KEM); W.picture(x-1.62, 1.48, ZS, .46, .36, 'flower', frame=KEM) ; W.picture(x+1.86, 1.50, ZS, .30, .24, 'star', frame=VANG)
    # dây cờ và ngôi sao treo dưới mái, thảm tròn, thùng đồ chơi, dép, chậu cây, diều
    W.bunting((x-1.62,2.02,ZS+.16), (x-.98,2.42,ZS+.16), 4, .06, ('#f7a8b8','#ffe08a','#9ccbe4','#b4dca0')); W.bunting((x+.68,2.42,ZS+.16), (x+1.62,1.98,ZS+.16), 5, .08, ('#ffe08a','#9ccbe4','#f7a8b8','#b4dca0'))
    for a, b, z, c in ((-1.15,2.16,-1.25,'#ffd66c'), (-.62,2.42,-1.25,'#fff0b8'), (.62,2.40,-1.25,'#a9d3e2'), (1.12,2.12,-1.25,'#ffd66c')): W.add(extr(star(.085,.040), .03, (x+a,b,z), (0,0,8*(1 if a > 0 else -1))), c, 'prop', res=.5); W.add(cap((x+a,b+.07,z), (x+a,tran(a)-.03,z), .004), '#d8c4a4', res=.25)
    y = F+.006; W.add([cyl((x-.18,y,-1.32),(x-.18,y+.012,-1.32),R_,n=34) for R_ in (.92,)], '#fff4e0', res=1, bake=False); 
    for R_, c, h in ((.84,'#f7b4b0',.016),(.66,'#fff4e0',.019),(.54,'#a4d0e0',.022),(.34,'#fff4e0',.025),(.22,'#fbd98a',.028)): W.add(cyl((x-.18,y,-1.32),(x-.18,y+h,-1.32),R_,n=30), c, res=1, bake=False)
    tx, tz = x-2.36, -1.42; W.box((tx,F+.17,tz), (.44,.34,.62), '#f4a88c', 'prop'); W.box((tx,F+.35,tz), (.48,.03,.66), KEM); W.add([ball((tx-.02,F+.45,tz-.14), .095)], stripes('#e8604c', KEM, 9, 0), res=.6); W.box((tx+.02,F+.43,tz+.13), (.13,.13,.13), VANG); W.box((tx,F+.545,tz+.12), (.10,.10,.10), '#7cb884', rot=(0,24,0)); W.block(tx, tz, .25, .34)
    W.add([ell((x-1.30+q,F+.028,-1.88), .040,.026,.075) for q in (0,.115)], '#f29eb6', res=.42); W.add([ell((x-1.30+q,F+.052,-1.865), .034,.020,.034) for q in (0,.115)], KEM, res=.35)
    W.pot(x+2.38, -2.55, .15, .24, LAM, y=F); W.add([cap((x+2.38,F+.22,-2.55), (x+2.38+a*.20,F+.58+.10*(k % 2),-2.55+b*.14), .012) for k, (a, b) in enumerate(((-1,.3),(-.3,1),(.5,.6),(-.6,-.5)))], '#4f9a58', 'foliage', res=.3); W.add([ell((x+2.38+a*.22,F+.62+.10*(k % 2),-2.55+b*.16), .10,.05,.07,(0,0,-24*a)) for k, (a, b) in enumerate(((-1,.3),(-.3,1),(.5,.6),(-.6,-.5)))], lambda P, n: mix('#3f9454','#a0d468',ss(n[:,1],-.3,.8)), 'foliage', res=.42)
    kx, ky = x+2.02, 1.62; K_ = [(kx,ky+.24),(kx+.16,ky),(kx,ky-.26),(kx-.16,ky)]; [W.mesh([(K_[i][0],K_[i][1],ZT-.62+0*i),(K_[(i+1)%4][0],K_[(i+1)%4][1],ZT-.62),(kx,ky,ZT-.60)], [(0,1,2)], c, 'trim', flip_to=(0,0,1), bake=False) for i, c in enumerate(('#f0826c','#ffd66c','#9ccbe4','#b4dca0'))] if 0 else None
    W.mark('bongA', x-.985, F+.62, gz+.40); W.mark('bongB', x+2.24, F+.02, -2.30)
    if bong:
        for (bx_, by_, bz_, H), c in zip(((x-.985,F+.62,gz+.40,.95), (x+2.24,F+.02,-2.30,1.30)), bong): W.add(cap((bx_,by_,bz_), (bx_,by_+H-.18,bz_), .004), '#fff6e2', res=.25); W.add([ell((bx_,by_+H,bz_), .15,.18,.15), cap((bx_,by_+H-.20,bz_),(bx_,by_+H-.17,bz_),.022,.008)], lambda P, n, c=c: mix(c, '#fff0f4', ss(n[:,1]*.6+n[:,2]*.5-n[:,0]*.3, .55, 1.0)*.8), res=.6)
    W.clear(x0-.2, x1+.2, ZS-.3, ZT+.2); W.deck(x0-.08, x1+.08, ZS, ZT+.08, F); W.block(x, ZS-.06, RONG/2, .10)
