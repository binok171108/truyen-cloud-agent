# đồ vật chương 1: vương miện giấy, sổ tay thư kí, khay và bánh, bụng no, kẹp mũi, tàu hoàng gia bảy toa, biển Còn trống, túi bi rách, mười viên bi, vệt sáng, sáu cái đĩa bẩn, xô xẻng, bảng cát, khăn, hang cát có hai con mắt; trang t6: cầu thang tám bậc, hai va li, năm mũ, bốn ô, chín bóng bay
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch01/src/_raw/props')
KEM, SAN, VANG, HONG, LAM, NGOC, GO, GODAM = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886', '#a8785c'
GOLD = metal('#f0b83c', '#fff2b4', '#c08434')
def nhe(name, parts, res=.6, pivot=None, goc=38, jitter=.015):      # khối nhẹ, cạnh sắc, không nặn lại (như W.add)
    obs = []
    for prims, col in parts:
        claylib.RES = res; bm = bmesh.new()
        for p in flat([prims]): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=jitter); obs.append(ob)
    for ob in obs: vmat(ob, name)
    o = fuse(name, obs) if len(obs) > 1 else obs[0]; o.name = name
    for f in o.data.polygons: f.use_smooth = True
    o.data.set_sharp_from_angle(angle=math.radians(goc))
    if pivot is not None: set_pivot(o, pivot)
    return o
def nghieng(ob, deg, at=(0, 0, 0)):      # ngả tấm chữ ra sau
    ob.data.transform(Matrix.Translation(Vector(B(at))) @ Matrix.Rotation(math.radians(deg), 4, 'X')); ob.data.update(); return ob

@P('vuongmien')
def f():      # 'to' tờ giấy vàng, 'gap' dải giấy gấp ziczac, 'mu' vương miện; gốc ở giữa đáy
    cham = lambda P, n: np.where((np.hypot((P[:,0]*11 % 1)-.5, (P[:,1]*11 % 1)-.5) < .2)[:,None], hexrgb('#fff0b8'), hexrgb('#ffcf52'))
    to = nhe('to', [(box((0,.10,0), .135,.095,.0035,.002), cham), (box((0,.10,-.001), .141,.101,.0022,.002), '#f0a83c')], .6)
    Z = [(-.13+.026*i, .022 if i % 2 else 0) for i in range(11)]
    gap = nhe('gap', [([box(((a[0]+b[0])/2, .055, (a[1]+b[1])/2), .0175,.052,.0022,.001,(0, -math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])), 0)) for a, b in zip(Z, Z[1:])], lambda P, n: mix('#f2ac3c', '#ffd868', ss(n[:,0], -.7, .7)))], .5)
    R, N_ = .092, 7
    def ham(r): return lambda U, W: np.stack([r*(1+.10*W)*np.sin(U*2*np.pi), W*(.052+.050*np.abs(((U*N_) % 1)*2-1)), r*(1+.10*W)*np.cos(U*2*np.pi)], 1)
    us = [i/(N_*4) for i in range(N_*4)]
    ng = grid('ng', ham(R), us, [0, .16, .22, .8, 1], lambda P, n: np.where((P[:,1] < .013)[:,None], hexrgb('#f0826c'), mix('#ffc23c', '#ffdc70', ss(P[:,1], .02, .09))), jitter=.01); tr = grid('tr', ham(R-.004), us, [0, 1], '#f6b444', flip=True)
    vien = nhe('v', [([ball((R*1.10*math.sin(2*math.pi*k/N_), .108, R*1.10*math.cos(2*math.pi*k/N_)), .0105) for k in range(N_)], '#fff6dc'), ([ell((R*1.055*math.sin(2*math.pi*(k+.5)/N_), .034, R*1.055*math.cos(2*math.pi*(k+.5)/N_)), .011,.011,.011) for k in range(N_)], lambda P, n: mix('#4a9cb8', '#8cd4dc', ss(n[:,1], -.3, .8)))], .22)
    return [to, gap, fuse('mu', [ng, tr, vien])]

@P('khaylon')
def f():      # khay bưng bánh của Nếp: đáy khay ở y .018
    return nhe('khay', [(box((0,.010,0), .335,.010,.190,.008), NGOC), ([box((0,.026,s*.186), .335,.020,.010,.006) for s in (-1,1)]+[box((s*.331,.026,0), .010,.020,.190,.006) for s in (-1,1)], '#5aa8a0'), ([cap((s*.355,.045,-.06), (s*.355,.045,.06), .011) for s in (-1,1)]+[cap((s*.332,.030,z), (s*.355,.045,z), .010) for s in (-1,1) for z in (-.06,.06)], GOLD), (box((0,.0205,0), .305,.0016,.160,.001), KEM)], .5)
@P('banh')
def f():      # bánh nướng nhỏ: cốc giấy xếp nếp, kem hồng, quả đỏ
    k = 22
    coc = grid('coc', lambda U, W: np.stack([(.044+.016*W)*(1+.035*np.cos(U*2*np.pi*k/2))*np.sin(U*2*np.pi), .062*W, (.044+.016*W)*(1+.035*np.cos(U*2*np.pi*k/2))*np.cos(U*2*np.pi)], 1), k*2, 2, lambda P, n: np.where((np.floor(np.arctan2(P[:,0],P[:,2])/(2*np.pi)*k+.25) % 2 == 0)[:,None], hexrgb('#fff4dc'), hexrgb('#58a8b4')), jitter=0)
    kem = sculpt('kem', [([ell((0,.066,0), .063,.020,.063), ell((0,.088,0), .048,.018,.048), ell((.003,.107,0), .032,.016,.032), ell((0,.122,0), .016,.012,.016)], lambda P, n: mix('#ee8cab', '#ffd6e0', ss(n[:,1]+nz3(P,40)*.3, -.5, .8))), (ell((.002,.137,.002), .0195,.0185,.0195), lambda P, n: mix('#d8443c', '#ff9c88', ss(n[:,1]+n[:,2]*.4, .1, 1.1)))], .0062, tris_max=900, clay_amp=0)
    r = np.random.default_rng(3); hat = nhe('hat', [([ell((.050*math.sin(a), .083-.006*(i % 2), .050*math.cos(a)), .0055,.0040,.0040) for i, a in enumerate(np.linspace(0, 6.2, 13)[:-1])], lambda P, n: np.where((np.floor(np.arctan2(P[:,0],P[:,2])*4) % 2 == 0)[:,None], hexrgb('#ffd45c'), hexrgb('#fffaf0')))], .2)
    return fuse('banh', [coc, kem, hat])


TOA = [('#f0907c','#fff2dc'), ('#5aa4b8','#fff2dc'), ('#f4c05c','#fffaf0'), ('#6cb894','#fff2dc'), ('#f0a0b8','#fffaf0'), ('#7ca8dc','#fff2dc'), ('#b49cdc','#fffaf0')]
def banhxe(x, r=.115, z=.235): return [([cyl((x,r,s*(z-.022)), (x,r,s*(z+.022)), r, n=18) for s in (-1,1)], '#5c6d86'), ([cyl((x,r,s*(z+.018)), (x,r,s*(z+.030)), r*.62, n=14) for s in (-1,1)], '#f6c860'), ([cyl((x,r,s*(z+.028)), (x,r,s*(z+.040)), r*.22, n=8) for s in (-1,1)], KEM)]
BUOC = .90
@P('tau')
def f():      # tàu hoàng gia: 'dau' đầu máy (gốc x 0, mũi về +x), 'toa1'..'toa7' nối về phía -x cách nhau .90 m; đường ray ở y 0
    O = []; Y = lambda c, d: (lambda P, n: mix(d, c, ss(n[:,1]*.7+n[:,2]*.5, -.6, .7)))
    nd = [([box((0,.21,0), .56,.055,.215,.02)], Y('#3f7f9c','#2f6484')), ([cyl((-.05,.42,0), (.48,.42,0), .185, n=26)], Y('#f0826c','#c85c50')), ([cyl((x,.42,0), (x+.022,.42,0), .192, n=26) for x in (.05,.26,.462)], GOLD), ([ell((.485,.42,0), .06,.172,.172)], Y('#fff4dc','#e8d4b0')),
        ([box((-.33,.50,0), .20,.27,.215,.02)], Y('#4a9cb0','#3a7c94')), ([box((-.33,.62,s*.212), .115,.095,.006,.004) for s in (-1,1)]+[box((-.125,.62,0), .006,.090,.125,.004)], lambda P, n: mix('#a8daec','#eefaff', ss(P[:,1], .54, .70))), ([box((-.33,.80,0), .255,.028,.262,.02)], Y('#ffcf5c','#e8a440')), ([ell((-.33,.83,0), .20,.05,.20)], Y('#ffcf5c','#e8a440')),
        ([cyl((.33,.58,0), (.33,.80,0), .052,.062, n=16), cyl((.33,.79,0), (.33,.85,0), .062,.098, n=18)], Y('#3f7f9c','#2f6484')), ([cyl((.33,.845,0), (.33,.862,0), .104, n=18)], GOLD), ([ell((.12,.61,0), .060,.075,.060)], GOLD), ([extr([(-.07,0),(-.085,.10),(-.04,.055),(0,.12),(.04,.055),(.085,.10),(.07,0)], .018, (.548,.40,0), (0,90,0))], '#ffd868'), ([cyl((.50,.60,0), (.56,.60,0), .045, n=14)], GOLD), ([ell((.565,.60,0), .012,.034,.034)], '#fff2b0'),
        ([extr([(-.24,0),(.24,0),(.16,.15),(-.16,.15)], .03, (.60,.05,0), (0,90,0))], Y('#f6c04c','#d89438')), ([cap((-.30,.115,s*.262), (.30,.115,s*.262), .014) for s in (-1,1)], '#e8eef2')]
    for x in (-.34, 0, .34): nd += banhxe(x, .125)
    O.append(nhe('dau', nd, .7, jitter=.01))
    for k, (c, k2) in enumerate(TOA):
        x = -1.06-BUOC*k; L = .385; nd = [([box((x,.175,0), L+.01,.030,.200,.012)], '#6a5a68'), ([box((x,.215,0), L-.02,.015,.20,.006)], '#e2b886'),
            ([box((x,.345,s*.215), L,.135,.020,.012) for s in (-1,1)]+[box((x+s*(L-.018),.345,0), .020,.135,.215,.012) for s in (-1,1)], (lambda c: lambda P, n: mix(np.array(hexrgb(c))*.80, hexrgb(c), ss(n[:,1]*.6+n[:,2]*.6, -.6, .6)))(c)),
            ([box((x,.488,s*.215), L+.012,.014,.030,.008) for s in (-1,1)]+[box((x+s*(L-.018),.488,0), .030,.014,.228,.008) for s in (-1,1)], GOLD), ([ball((x+sx*(L-.012),.520,sz*.215), .030) for sx in (-1,1) for sz in (-1,1)], GOLD),
            ([cyl((x,.350,.232), (x,.350,.243), .096, n=24)], GOLD), ([cyl((x,.350,.240), (x,.350,.248), .082, n=24)], k2), ([cap((x+L,.17,0), (x+L+.14,.17,0), .018)], '#5c6d86')]
        for dx in (-.22, .22): nd += banhxe(x+dx, .100, .225)
        o = nhe('t', nd, .55, jitter=.01); so = chu('so', str(k+1), .150, .012, (x,.302,.246), '#3f5f86'); O.append(fuse(f'toa{k+1}', [o, so], pivot=(x,0,0)))
    return O

BI = [('#3f8fc4','#a8e0f4'), ('#e8604c','#ffc0a8'), ('#f0a828','#fff0a0'), ('#3f9c84','#b4ecc8'), ('#9878cc','#e0ccf8')]
RBI = .055
def vien(name, at, c, seed=0):      # một viên bi thủy tinh: vân xoắn, đốm sáng; nút ở tâm viên bi
    a, b = c
    def col(P, n):
        q = P-np.array(at); t = np.arctan2(q[:,2], q[:,0])+q[:,1]/RBI*1.6+seed; v = ss(np.sin(t*2), .35, .75)[:,None]*.75; k = mix(a, b, ss(n[:,1]*.6-n[:,2]*.2+.1, -.8, 1.0)); k = k*(1-v)+np.array(hexrgb('#fffaf0'))*v; g = ss(n@np.array([-.42,.72,.55]), .93, .975)[:,None]; return k*(1-g)+g
    o = grid(name, lambda U, W: np.stack([RBI*np.sin(W*np.pi)*np.sin(U*2*np.pi), -RBI*np.cos(W*np.pi), RBI*np.sin(W*np.pi)*np.cos(U*2*np.pi)], 1)+np.array(at), 16, 11, col, jitter=0); set_pivot(o, at); return o
@P('tui')
def f():      # túi vải đựng bi: 'tui' túi, 'day' bi đầy miệng túi, 'rach' vết toạc trên bụng túi, 'va' miếng băng dán; gốc giữa đáy
    vai = lambda P, n: mix('#4a88a6', '#8cc4d8', ss(n[:,1]*.5+n[:,2]*.5+np.sin(np.arctan2(P[:,0],P[:,2])*9)*.25, -.6, .9))
    t = sculpt('tui', [([ell((0,.105,0), .130,.108,.114), ell((0,.185,0), .096,.074,.086)], vai), (ring((0,.242,0), .086, .015), KEM), (ring((0,.205,0), .090, .010), SAN)], .0100, tris_max=900, clay_amp=0); bi = [vien(f'v{i}', (.042*math.cos(i*1.257+.3), .250+.004*(i % 2), .042*math.sin(i*1.257+.3)), BI[i], i) for i in range(5)]
    hinh = [(-.062,.038),(-.030,.020),(-.012,.034),(.018,.012),(.034,.024),(.066,-.010),(.034,-.012),(.014,-.032),(-.010,-.014),(-.036,-.030),(-.034,.002)]
    ng = lambda ob: (ob.data.transform(Matrix.Translation(Vector(B((0,.118,.112)))) @ Matrix.Rotation(math.radians(8), 4, 'X')), ob.data.update(), ob)[2]
    rach = ng(nhe('rach', [(extr([(x*1.18,y*1.22) for x, y in hinh], .006), KEM), (extr(hinh, .012, (0,0,.001)), '#3c3a52')], .6)); va = ng(nhe('va', [([box((0,0,.004), .082,.026,.006,.004,(0,0,q)) for q in (28,-28)], '#ffcf8c'), (box((0,0,.009), .026,.022,.005,.003), '#fff2dc')], .6))
    return [t, fuse('day', bi), rach, va]
@P('bi')
def f():      # mười viên bi, mỗi viên một nút b1..b10, tâm ở gốc
    return [vien(f'b{i+1}', (0,0,0), BI[(i*2+i//5) % 5], i*1.7) for i in range(10)]
VET = [(-3.90,-1.72), (-3.26,-.52), (-2.66,-1.66), (-2.04,-.50), (-1.52,-1.50)]      # đường ngoằn ngoèo, giống hệt DUONG trong chapter-script.js
@P('vet')
def f():      # vệt sáng: 22 ngôi sao nhỏ nằm trên sàn, gốc ở giữa khu c
    def cr(a, b, c, d, t): return .5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
    O = []; N_ = len(VET)-1; g = lambda i: VET[max(0, min(N_, i))]
    for k in range(22):
        x = (k+.5)/22*N_; i = min(N_-1, int(x)); t = x-i; q = [cr(g(i-1)[j], g(i)[j], g(i+1)[j], g(i+2)[j], t) for j in (0,1)]; y = .082 if q[1] < -1.0 else .040
        O.append(nhe(f'v{k+1}', [(extr(star(.092,.046), .010, (0,0,0)), '#fff6bc'), (extr(star(.066,.033), .014, (0,0,0)), '#ffc83c')], .5)); O[-1].data.transform(Matrix.Translation(Vector(B((q[0], y, q[1])))) @ Matrix.Rotation(math.radians(-90), 4, 'X') @ Matrix.Rotation(k*.7, 4, 'Y')); O[-1].data.update(); set_pivot(O[-1], (q[0], y, q[1]))
    return O
@P('dia')
def f():      # chồng sáu cái đĩa bẩn: mỗi cái một màu vành, so le, kem dính chảy ra mép; gốc giữa đáy
    VANH = ['#5aa4b8', '#f0826c', '#ffc84a', '#6cb894', '#b49cdc', '#f29eb6']; O = []; r = np.random.default_rng(5)
    for k in range(6):
        y = .004+k*.046; dx, dz = (.016*(-1)**k, .010*math.sin(k*2.1)); q = lambda c: np.array(c)+np.array([dx,y,dz])
        O.append(nhe(f'd{k}', [(lathe([(0,0),(.075,0),(.085,.006),(.158,.026),(.163,.031),(.156,.034),(.082,.014),(0,.012)], (dx,y,dz), n=26), (lambda c: lambda P, n: np.where((np.hypot(P[:,0]-dx, P[:,2]-dz) > .128)[:,None], hexrgb(c), hexrgb('#fffaf0')))(VANH[k]))], 1))
        a = [.35, -.5, .1, .7, -.25, .45][k]; tay = lambda t, h, w: ell(tuple(q((.152*math.sin(t), .026+h, .152*math.cos(t)))), w, w*.62, w*.70)
        O.append(nhe(f'k{k}', [([tay(a,.004,.030), tay(a+.18,-.006,.019), tay(a-.16,-.004,.016)], ('#f29eb6','#fff2c8','#a86c50')[k % 3])], .34))
    y = .004+6*.046-.030; O.append(nhe('kem', [([ell((.03,y,.02), .060,.022,.050), ell((-.03,y+.004,.03), .040,.020,.036)], '#f6a8b8'), (ell((.035,y+.024,.03), .018), '#e8604c')], .4))
    return fuse('dia', O)
@P('xo')
def f():      # xô cát to cho vua nấp và cái xẻng cắm bên cạnh; gốc giữa đáy
    vo = lambda P, n: np.where((np.abs(P[:,1]-.30) < .030)[:,None], hexrgb('#fff2dc'), mix('#3f8fa8', '#7cc4d4', ss(n[:,1]*.3+n[:,2]*.6-n[:,0]*.3, -.6, .8)))
    xo = nhe('xo', [(lathe([(0,0),(.150,0),(.158,.012),(.176,.15),(.180,.27),(.188,.33),(.200,.385),(.212,.392),(.212,.410),(.196,.412),(.186,.385),(.150,.36),(0,.36)], n=34), vo), (ell((0,.372,0), .176,.030,.176), '#f3d8a4'), ([ell((s*.206,.375,0), .020,.026,.026) for s in (-1,1)], VANG), (tube([(-.208,.375,0),(-.200,.30,.090),(-.120,.215,.175),(0,.185,.205),(.120,.215,.175),(.200,.30,.090),(.208,.375,0)], .0085), KEM)], .6); s5 = nhe('s', [(extr(star(.062,.030), .012, (0,.105,.176), (-7,0,0)), '#ffd868')], .6)
    xeng = nhe('x', [(cap((-.315,.10,.02), (-.345,.47,-.01), .017), '#fff2dc'), (tube([(-.290,.47,-.01),(-.292,.535,-.014),(-.352,.552,-.016),(-.408,.535,-.014),(-.402,.47,-.01),(-.290,.47,-.01)], .014), SAN), (ell((-.309,.055,.024), .070,.100,.020,(4,0,5)), SAN), (ell((-.309,.0,.03), .115,.042,.085), '#f3d8a4')], .5)
    return fuse('xo', [xo, s5, xeng])
@P('bien')
def f():      # biển gỗ "Còn trống!" bật lên khỏi toa; gốc ở chân cọc
    b = nhe('b', [(cap((0,0,0), (0,.30,0), .014), GO), (box((0,.385,0), .300,.108,.012,.022), VANG), (box((0,.385,.003), .284,.092,.012,.016), KEM), ([ball((s*.270,.462,.014), .011) for s in (-1,1)], SAN)], .6)
    return fuse('bien', [b, chu('c', 'Còn trống!', .118, .010, (0,.349,.0155), '#d8503c')])
@P('sotay')
def f():      # sổ tay thư kí và cây bút; gốc giữa, bìa quay ra bé
    return nhe('sotay', [(box((0,0,0), .070,.092,.012,.005), '#e8604c'), (box((.004,0,0), .070,.085,.008,.002), KEM), ([ring((-.045+.030*i,.093,0), .010, .0032, axis='x', n=10) for i in range(4)], '#d8e4ec'), (extr(star(.030,.014), .004, (0,.012,.0135)), '#ffd868'), (box((0,-.046,.013), .038,.007,.001,.001), KEM), (cap((.100,-.050,.012), (.125,.075,.012), .0085), '#ffc84a'), (cap((.0965,-.0675,.012), (.100,-.050,.012), .002, .0085), '#8e6656'), (cap((.125,.075,.012), (.128,.090,.012), .0088), '#f29eb6')], .4)
@P('kep')
def f():      # kẹp quần áo kẹp mũi, chĩa ra trước; gốc ở mỏ kẹp
    return nhe('kep', [([box((s*.017,0,.050), .008,.016,.060,.004,(0,s*5,0)) for s in (-1,1)], lambda P, n: mix('#e0883c', '#ffd078', ss(n[:,1]*.6+n[:,2]*.4, -.5, .8))), (ring((0,0,.052), .020, .0045, axis='z', n=14), '#8a9cb4'), ([box((s*.0165,.0,.094), .0088,.0175,.014,.004,(0,s*5,0)) for s in (-1,1)], SAN)], .45)
@P('bung')
def f():      # cái bụng no căng của vua (đen bóng như người), gốc ở tâm
    return grid('bung', lambda U, W: np.stack([.10*np.sin(W*np.pi)*np.sin(U*2*np.pi), -.098*np.cos(W*np.pi), .10*np.sin(W*np.pi)*np.cos(U*2*np.pi)], 1), 26, 18, lambda P, n: mix(mix('#322f39', '#45414d', ss(n[:,1]*.6+n[:,2]*.3, -.2, 1.0)), '#f2f0f4', ss(n@np.array([-.40,.62,.67]), .962, .992)*.55), jitter=0)
@P('khan')
def f():      # khăn quàng xanh tung ra, có nút; gốc ở mép trên
    def ham(U, W): x = (U-.5)*.34*(1-W*.88); return np.stack([x, -W*.20+.014*np.cos(U*9), .016*np.sin(U*11+W*4)], 1)
    cham = lambda P, n: np.where((np.hypot((P[:,0]*15 % 1)-.5, (P[:,1]*15 % 1)-.5) < .2)[:,None], hexrgb('#fffaf0'), mix('#2f9c78', '#5cc89c', ss(n[:,2]+n[:,1]*.5, -.2, 1.1)))
    us, ws = list(np.linspace(0, 1, 19)), list(np.linspace(0, 1, 9)); return fuse('khan', [grid('a', ham, us, ws, cham, wrap=False, jitter=0), grid('b', ham, us, ws, cham, wrap=False, flip=True, jitter=0)])
@P('hang')
def f():      # đụn cát có hốc tối sau lâu đài: 'dun' đụn cát, 'mat' hai con mắt mở, 'nham' hai mắt nhắm; gốc giữa đáy
    dun = sculpt('dun', [([ell((0,.0,-.06), .42,.42,.28), ell((-.36,-.03,-.04), .24,.19,.20), ell((.38,-.04,-.02), .26,.17,.20)], lambda P, n: mix('#d8ac74', '#fbe4b4', ss(n[:,1]*.6+n[:,2]*.3+nz3(P,18)*.15, -.4, .9)))], .016, tris_max=900, clay_amp=0)
    toi = nhe('toi', [(ell((0,.185,.160), .225,.175,.070), lambda P, n: mix('#66546c', '#4c3f5a', ss(n[:,2], .0, .75)))], 1)
    def mat(q): return [([ell((q*.080,.200,.213), .070,.080,.020)], '#fffdf6'), ([ell((q*.076,.196,.231), .044,.051,.008)], '#a8683c'), ([ell((q*.076,.196,.2375), .029,.035,.006)], '#2a2230'), ([ell((q*.076-.014,.214,.2445), .0140,.0155,.0030), ell((q*.076+.013,.180,.2435), .0065,.0070,.0030)], '#ffffff')]
    m = nhe('mat', mat(-1)+mat(1), .45); nh = nhe('nham', [([tube([(q*.080-.052,.206,.222),(q*.080-.028,.186,.228),(q*.080,.179,.230),(q*.080+.028,.186,.228),(q*.080+.052,.206,.222)], .0085) for q in (-1,1)], '#fff2dc')], .5)
    set_pivot(m, (0,.200,.20)); set_pivot(nh, (0,.195,.20)); return [fuse('dun', [dun, toi]), m, nh]

@P('bangcat')
def f():      # mô cát nghiêng về phía bé: 'nen' và mười dòng 'd1'..'d10' viết bằng ngón tay
    G, H, W_ = 48, .88, .98; g = math.radians(G); dai = lambda u, v: (u, .03+v*math.cos(math.radians(90-G)), -v*math.sin(math.radians(90-G)))
    us = np.linspace(-1.28, 1.28, 33); vs = np.linspace(-.22, 1.30, 20)
    def ham(U, V):      # mặt phẳng ở giữa, tròn dần xuống mép và lưng
        k = np.clip((np.abs(U)-W_)/.26, 0, 1); t = np.clip((V-H)/.42, 0, 1); top = .03+np.clip(V, 0, H)*math.sin(g); y = (top+.06)*(1-t**1.8)*(1-k**1.7)-.06; y = np.where(V < 0, y+V*.35, y); zz = -np.minimum(V, H)*math.cos(g)-np.maximum(V-H, 0)*.9; r = nz3(np.stack([U*3, V*3, U*0], 1), 2)*.006; return np.stack([U, y+r*(1-k), zz], 1)
    nen = grid('nen', ham, us, vs, lambda P, n: mix(mix('#e8cb98', '#fbeac4', ss(n[:,2]*.3+n[:,1]*.5+nz3(P,5)*.25, -.1, .9)), '#dcb888', ss(nz3(P, 26), .28, .5)*.4), wrap=False, jitter=.02); O = [nen]
    for k in range(10):
        cot, hang = k//5, k % 5; o = chu(f'd{k+1}', f'{k+1} : 1 = {k+1}', .205, .010, (0,0,0), '#a87648', hi='#8a5c3c'); v = H-.215-hang*.150; ob = nghieng(o, -(90-G)); d = dai(-.50+cot*1.0, v); ob.data.transform(Matrix.Translation(Vector(B((d[0], d[1]+.012, d[2]+.008))))); ob.data.update(); O.append(ob)
    return O

# ── trang t6: cầu thang tám bậc, hai va li, năm cái mũ, bốn cái ô, chín quả bóng bay
Y2 = lambda c, d, a=-.6, b=.7: (lambda P, n: mix(d, c, ss(n[:,1]*.7+n[:,2]*.5, a, b)))
MB8 = ['#f0907c','#f8b870','#ffd86c','#a8d488','#74c4a8','#74bcd4','#8ca8e0','#c0a0dc']
@P('thang')
def f():      # gốc ở mép trái chân thang; mỗi bậc một nút b1..b8 (b8 là chiếu nghỉ) để sáng lên từng bậc; lan can và biển ở phía sau, không che người leo
    O = []; TW, TH, ZH = .22, .09, .33
    for k in range(1, 9):
        x0 = TW*(k-1); w = TW if k < 8 else 1.0; y = .06+TH*k
        O.append(nhe('bac', [(box((x0+w/2,(y-.02-.04)/2,0), w/2,(y-.02+.04)/2,ZH,.003), lambda P, n: mix('#e6d6bc', '#fff4e0', ss(n[:,1]*.4+n[:,2]*.7, -.3, .8))), (box((x0+w/2-.006,y-.013,0), w/2+.008,.013,ZH+.012,.005), Y2(MB8[k-1], MB8[k-1], 0, 1)), (box((x0+.022,y+.0012,0), .010,.0012,ZH-.03,.0005), KEM)], .5))
        so = chu('so', str(k), .085, .006, (x0+w/2, y-.112, ZH+.002), '#4f7598') if k < 8 else fuse('so', [nhe('huy', [(extr(circle(.165, 28), .006, (x0+w/2, .42, ZH+.003)), MB8[7]), (extr(circle(.140, 28), .007, (x0+w/2, .42, ZH+.006)), '#fffaf0')], .5), chu('so8', '8', .200, .008, (x0+w/2, .345, ZH+.012), '#8a6cc0')])      # số bậc ở thành bên, bé đếm theo
        O[-1] = fuse(f'b{k}', [O[-1], so], pivot=(x0+w/2, y, 0))
    top = .06+TH*8; X1 = TW*7+1.0; Z = -ZH+.03; tay = lambda x: .06+TH*min(8, x/TW+1)+.40
    pts = [(.05, tay(.05), Z), (TW*7+.04, top+.40, Z), (X1-.05, top+.40, Z)]
    O.append(nhe('lancan', [([cap((x, tay(x)-.42, Z), (x, tay(x), Z), .013) for x in (.05,.38,.72,1.06,1.40)]+[cap((x, top, Z), (x, top+.40, Z), .013) for x in (1.72,2.12,X1-.05)], '#fffaf0'), ([cap(a, b, .020) for a, b in zip(pts, pts[1:])], '#5aa4b8'), ([ball(p, .032) for p in (pts[0], pts[-1])], VANG),
        ([cap((X1-.50, top, Z-.03), (X1-.50, top+.62, Z-.03), .016)], GO), (box((X1-.50, top+.70, Z-.02), .250,.090,.012,.02), '#3f8fa8'), (box((X1-.50, top+.70, Z-.018), .236,.076,.012,.015), '#4a9cb4')], .5)); O[-1] = fuse('lancan', [O[-1], chu('lr', 'Lối ra', .115, .010, (X1-.50, top+.665, Z-.004), '#fffaf0')])
    return O
def vali_(c, d):      # va li nhỏ vừa tay vua: gốc ở quai xách
    return nhe('vali', [(box((0,-.150,0), .125,.090,.050,.018), Y2(c, d)), ([box((s*.066,-.150,0), .011,.0925,.0525,.003) for s in (-1,1)], '#fff2dc'), ([box((s*.066,-.105,.053), .015,.012,.005,.003) for s in (-1,1)], GOLD), ([cap((-.042,-.012,0), (.042,-.012,0), .011), cap((-.042,-.062,0), (-.042,-.012,0), .009), cap((.042,-.062,0), (.042,-.012,0), .009)], '#8e6656'), (extr(star(.030,.014), .004, (0,-.150,.051)), '#ffd868')], .5)
P('vali1')(lambda: vali_('#f0826c', '#cc6458')); P('vali2')(lambda: vali_('#5aa4b8', '#3f8098'))
def mu_(prof, c, d, dai, rd, yd, them=()):      # mũ tiện tròn: prof từ tâm đáy ra vành rồi lên chóp; dải băng quanh thân ở độ cao yd; gốc giữa đáy
    return nhe('mu', [(lathe(prof, n=30), Y2(c, d)), (lathe([(rd,yd),(rd+.004,yd+.002),(rd+.003,yd+.022),(rd-.002,yd+.024)], n=30), dai), *them], .6)
@P('mu1')
def f(): return mu_([(0,.004),(.100,.002),(.172,.010),(.190,.022),(.186,.028),(.120,.016),(.114,.060),(.104,.098),(.070,.112),(0,.104)], '#f0826c', '#cc6458', KEM, .117, .020)
@P('mu2')
def f(): return mu_([(0,.004),(.100,.002),(.168,.004),(.172,.010),(.168,.015),(.108,.014),(.105,.076),(.098,.082),(0,.082)], '#f8dc98', '#dcb468', '#4a88b8', .108, .020)
@P('mu3')
def f(): return mu_([(0,.004),(.090,.002),(.128,.008),(.146,.026),(.140,.030),(.108,.016),(.106,.050),(.090,.086),(.050,.106),(0,.110)], '#a894d8', '#8470b8', '#ffd86c', .108, .018)
@P('mu4')
def f():      # mũ lưỡi trai: lưỡi trai chìa ra trước
    return nhe('mu', [(lathe([(0,.004),(.104,.004),(.108,.012),(.104,.044),(.086,.076),(.050,.092),(0,.096)], n=30), Y2('#78c49c', '#509c78')), (ell((0,.012,.115), .078,.010,.082), Y2('#fff2dc', '#e4d0ac')), (ell((0,.097,0), .015,.010,.015), '#fff2dc'), (extr(star(.030,.014), .008, (0,.046,.099), (-14,0,0)), '#ffd868')], .6)
@P('mu5')
def f(): return mu_([(0,.004),(.090,.002),(.138,.004),(.148,.016),(.142,.021),(.096,.014),(.092,.080),(.102,.150),(.098,.156),(0,.156)], '#4a9cb4', '#357890', '#ffc84a', .097, .018)
def o_(c, d):      # cái ô cụp, dài .44: trục dọc y, gốc giữa thân, cán cong ở dưới
    k = 8; nep = grid('nep', lambda U, W: np.stack([(.006+.034*np.sin(np.pi*np.clip(W*.86+.10,0,1))**.8)*(1+.16*np.cos(U*2*np.pi*k))*np.sin(U*2*np.pi), -.075+.265*W, (.006+.034*np.sin(np.pi*np.clip(W*.86+.10,0,1))**.8)*(1+.16*np.cos(U*2*np.pi*k))*np.cos(U*2*np.pi)], 1), k*4, 7, lambda P, n: np.where((np.abs(P[:,1]+.055) < .008)[:,None], hexrgb('#fff2dc'), mix(d, c, ss(np.cos(np.arctan2(P[:,0],P[:,2])*k), -.6, .8))), jitter=0)
    can = nhe('can', [(cap((0,-.17,0), (0,.215,0), .006), '#e8d0a8'), (cap((0,.19,0), (0,.222,0), .007, .003), GOLD), (tube([(0,-.150,0),(0,-.190,0),(.010,-.212,0),(.030,-.220,0),(.050,-.210,0),(.056,-.188,0)], .0105), '#a8785c')], .5)
    return fuse('o', [nep, can])
for i_, (c, d) in enumerate((('#ffcf5c','#e0a038'), ('#f29eb6','#d07894'), ('#7cc8e0','#4c9cc0'), ('#8cd09c','#58a470'))): P(f'o{i_+1}')((lambda c, d: lambda: o_(c, d))(c, d))
@P('bong9')
def f():      # chín quả bóng bay chụm dây ở gốc: hàng 2, 3, 4, không quả nào che quả nào
    C = ['#f0826c','#ffcf5c','#74bcd4','#f29eb6','#78c49c','#a894d8','#ffb070','#5aa4b8','#f8dc7c']; R = .112; Q = [(-.125,.50,.04),(.125,.50,-.04),(-.245,.735,-.03),(0,.745,.05),(.245,.735,-.03),(-.37,.965,.03),(-.125,.985,-.05),(.125,.985,.04),(.37,.965,-.03)]; L = []
    for (x, y, z), c in zip(Q, C):
        o = nhe('q', [(ell((x,y,z), R,R*1.13,R), (lambda c: lambda P, n: mix(mix(np.array(hexrgb(c))*.84, hexrgb(c), ss(n[:,1]*.6+n[:,2]*.6, -.6, .5)), '#ffffff', ss(n@np.array([-.45,.62,.64]), .88, .97)*.75))(c)), (ell((x,y-R*1.16,z), .014,.012,.014), c), (tube([(x,y-R*1.17,z), (x*.62,(y-R)*.62,z*.6), (0,0,0)], .0034), '#fffaf0')], .5); L.append(o)
    return fuse('bong9', L)
P.run()
