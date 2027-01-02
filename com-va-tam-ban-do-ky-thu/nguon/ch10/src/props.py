# Đồ của chương 10: mười khối đá (bốn cỡ), xe kéo gỗ, Thuyền Cầu Vồng, cánh lông của Bác Cú (một bên thiếu một chiếc), kính, bút chì, khay bánh, bảng chia việc, thẻ lệnh, sách mở, chăn, tranh treo, lông chim có ngôi sao
import sys; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, '/home/user/book/ch01/src')
from claylib import *
P = Props('/home/user/book/ch10/src/_raw/props')
KEM, SAN, VANG, LAM, NGOC, HONG = '#fffaf0', '#f0826c', '#ffc84a', '#4a88a6', '#458a88', '#f29eb6'
BONG = lambda a, b: (lambda P_, n: mix(a, b, ss(n[:,1]*.8+n[:,2]*.25, -.2, .95)))
def nhe(name, parts, res=.42, pivot=None, ao=.0, jit=.02):      # khối nặn nhẹ: giữ lưới của từng khối
    import claylib as C
    obs = []
    for prims, col in parts:
        C.RES = res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        C.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=ao, jitter=jit)
        for f in me.polygons: f.use_smooth = True
        me.set_sharp_from_angle(angle=math.radians(42)); vmat(ob, name); obs.append(ob)
    return fuse(name, obs, pivot)
def luoi(name, vs, fs, col, pivot=None, hai=True):      # tấm mỏng hai mặt
    if hai: n = len(vs); vs = vs+vs; fs = fs+[tuple(n+i for i in reversed(f)) for f in fs]
    me = bpy.data.meshes.new(name); me.from_pydata([B(v) for v in vs], [], fs); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=0, light=.04); shade_smooth(ob); vmat(ob, name); return fuse(name, [ob], pivot)
# ───────── khối đá: gốc giữa mặt dưới. Bốn cỡ khớp bảng KD trong chapter-script.js. Mặt trước khắc một hình nhỏ: mặt trời, sóng nước, lá cọ, ngôi sao vàng
DA = {1: (.60,.48,.62,'#dcb478','#fbe4b0'), 2: (.50,.40,.52,'#e0a878','#fcdcb4'), 3: (.40,.33,.42,'#d8bc84','#fdf0c8'), 4: (.27,.27,.27,'#f0b43c','#ffeaa0')}
def khoi(k):
    w, h, d, c0, c1 = DA[k]; z = d/2; cy = h/2; da = lambda P_, n: mix(mix(c0, c1, ss(n[:,1]*.55+n[:,2]*.45+nz3(P_, 9, k)*.35, -.55, .85)), c0, ss(nz3(P_, 26, k+3), .25, .55)*.35)
    ob = sculpt('da', [([box((0,cy,0), w/2-.006, h/2-.003, d/2-.006, .030)], da)], .016, tris_max=760, clay_amp=.0035, pivot=(0,0,0), ao=.1)
    ps = [([box((0,.055,0), w/2+.002, .022, d/2+.002, .006), box((0,h-.055,0), w/2+.002, .022, d/2+.002, .006)], {1:'#3f92b0',2:'#e8705c',3:'#4fa08c',4:'#fff2c8'}[k])]
    if k == 1: ps += [([cyl((0,cy,z-.01),(0,cy,z+.012), .068, n=20)], '#ffc84a'), ([cap((.088*math.cos(a),cy+.088*math.sin(a),z+.002),(.120*math.cos(a),cy+.120*math.sin(a),z+.002), .011) for a in np.linspace(0,2*math.pi,9)[:-1]], '#f2a83c')]
    if k == 2: ps += [(tube([(x, cy+dy+.020*math.sin(x*46), z+.002) for x in np.linspace(-.145,.145,11)], .012), c) for dy, c in ((.045,'#3f92b0'),(0,'#7cc0dc'),(-.045,'#3f92b0'))]
    if k == 3: ps += [([ell((.042*a,cy+.012+.030*(1-abs(a)),z+.002), .015,.052,.010,(0,0,-34*a)) for a in (-1.5,-.75,0,.75,1.5)], '#4fa05c'), ([box((0,cy-.055,z), .010,.030,.008,.003)], '#a8785c')]
    if k == 4: ps += [(extr(star(.062,.028), .022, (0,cy,z)), '#e8705c')]
    return [fuse('da', [ob, nhe('hoa', ps, res=.26)], (0,0,0))]
for _k in (1,2,3,4): P(f'kd{_k}')(lambda k=_k: khoi(k))
# ───────── xe kéo gỗ: thùng phẳng dài 1,36 theo z, rộng 1,30, mặt sàn cao .24, đầu kéo về +z. Bánh b1…b4
@P('xekeo', size=420)
def f():
    than = nhe('than', [([box((-.52+.26*k,.215,0), .124,.022,.68,.008) for k in range(5)], wood('#e8bc84', '#b88458', 26, axis=2)), ([box((0,.170,s*.50), .60,.026,.045,.01) for s in (-1,1)]+[box((s*.655,.262,0), .018,.050,.68,.01) for s in (-1,1)], '#3f92b0'),
        ([cap((0,.17,.66),(0,.20,.86),.022), ring((0,.20,.885), .034,.011,'y',n=12)], '#8aa0b4'), ([cap((s*.50,.13,z),(s*.60,.13,z),.022) for s in (-1,1) for z in (-.42,.42)], '#8aa0b4')], res=.5)
    b = [nhe(f'b{i+1}', [([cyl((x-.032,.13,z),(x+.032,.13,z), .13, n=20)], '#a8603c'), ([cyl((x-.036,.13,z),(x+.036,.13,z), .088, n=16)], '#f2c88c'), ([cyl((x-.044,.13,z),(x+.044,.13,z), .034, n=12)], VANG), ([box((x+s*.037,.13,z), .004,.078,.013,.002,(a,0,0)) for s in (-1,1) for a in (0,90)], '#a8603c')], res=.5, pivot=(x,.13,z)) for i, (x, z) in enumerate(((-.62,.42),(.62,.42),(-.62,-.42),(.62,-.42)))]
    return [than, *b]
# ───────── Thuyền Cầu Vồng: dài 2,7 theo z, mũi về +z, gốc ở mặt nước. Sàn đứng y .30. Nút: than, buom, co
BAY = ['#ee6a58', '#f6964a', '#ffd24e', '#7ac267', '#56b2e2', '#5a7ac6', '#a67cd0']
@P('thuyen', size=460)
def f():
    vs, fs, N, M = [], [], 20, 13
    for i in range(N+1):
        t = i/N; z = -1.25+2.65*t; w = .52*math.sin(math.pi*min(1,(.16+.84*t)))**.55 if t < 1 else .0; w = max(w, .012); top = .46+.26*(2*t-1)**2+(.10 if t > .9 else 0)*(t-.9)*10
        for j in range(M): a = math.pi*(j/(M-1)); x = -math.cos(a)*w; s = math.sin(a); y = top-(top+.24)*s**.62; vs.append((x*(1-.10*s), y, z+(.10*(1-s) if t > .85 else 0)))
    for i in range(N):
        for j in range(M-1): fs.append((i*M+j, i*M+j+1, (i+1)*M+j+1, (i+1)*M+j))
    def vo(P_, n):
        t = (P_[:,2]+1.25)/2.65; top = .46+.26*(2*t-1)**2; k = (top-P_[:,1]); c = np.tile(hexrgb('#fff4e0'), (len(P_),1)); c = np.where((k > .34)[:,None], hexrgb('#3f92b0'), c); c = np.where((k < .07)[:,None], hexrgb('#e8a45c'), c); return c
    dv, df, dc = [], [], []      # bảy dải cầu vồng cong trên mạn
    for q, c in enumerate(BAY):
        for s in (-1, 1):
            o = len(dv)
            for t in np.linspace(.10,.80,9):
                for e in (0, 1): dv.append((s*(.508*math.sin(math.pi*min(1,(.16+.84*t)))**.55+.008-.002*q), .405-.032*(q+e)+.26*(2*t-1)**2, -1.25+2.65*t)); dc.append(c)
            df += [((o+2*i, o+2*i+1, o+2*i+3, o+2*i+2) if s < 0 else (o+2*i, o+2*i+2, o+2*i+3, o+2*i+1)) for i in range(8)]
    C7 = np.array([hexrgb(c) for c in dc]); dai = luoi('dai', dv, df, lambda P_, n: C7, hai=False)
    o = len(vs); vs.append((0, .30, -1.27)); duoi = [(j, o, j+1) for j in range(M-1)]; fs += duoi+[(M-1, o, 0)]; hull = luoi('vo', vs, fs, vo)
    than = nhe('sn', [([box((0,.29,z), .40*math.sin(math.pi*min(1,(.16+.84*((z+1.25)/2.65))))**.55+.03,.016,.095,.006) for z in np.arange(-1.0,1.06,.2)], wood('#ecc890', '#c8965c', 22, axis=0)), ([cap((0,.26,.10),(0,2.72,.10), .045,.030)], '#c8875c'), ([box((0,.46,-.86), .34,.022,.13,.01)], '#c8875c'), ([ball((0,.86,1.44), .060)], VANG), ([cap((-.44,1.02,.13),(.44,1.02,.13),.022), cap((-.60,2.40,.13),(.60,2.40,.13),.024)], '#c8875c')], res=.42)
    vs, fs, cs = [], [], []
    for q in range(7):
        o = len(vs)
        for j in (0,1,2):
            t = (q+j/2)/7; y = 2.38-1.34*t; w = .58-.12*t
            for i in range(9): u = i/4-1; vs.append((u*w, y-.03*math.sin(math.pi*(i/8)), .16+.26*math.sin(math.pi*min(1,t*.9+.05))*(1-.55*u*u))); cs.append(BAY[q])
        fs += [(o+j*9+i, o+(j+1)*9+i, o+(j+1)*9+i+1, o+j*9+i+1) for j in range(2) for i in range(8)]
    C2 = np.array([hexrgb(c) for c in cs]*2); buom = luoi('buom', vs, fs, lambda P_, n: mix(C2, '#ffffff', .10), pivot=(0,2.40,.13))
    co = luoi('co', [(0,2.70,.10),(0,2.54,.10),(-.17,2.63,.08),(-.34,2.60,.12)], [(0,1,2),(0,2,3)], '#fff2dc', pivot=(0,2.62,.10))
    return [fuse('than', [than, hull, dai]), buom, co]
# ───────── lông vũ: vẽ giống chiếc lông chim chung; gốc ở cuống, lông chĩa về -y
def long_(goc, a, L, w, c0='#85705f', c1='#dccdbd', z=0):      # một chiếc lông: cuống ở goc, xoay a độ quanh z
    ra = math.radians(a); d = np.array([math.sin(ra), -math.cos(ra)]); q = np.array([-d[1], d[0]]); vs, fs, tt = [], [], []
    NL, NW = 11, 5
    for j in range(NL):
        t = j/(NL-1); ww = w*(math.sin(math.pi*min(1,.10+.90*t**.8))**.6 if t < .999 else .12); m = d*(L*t)+q*(.020*math.sin(t*2.4))
        for i in range(NW): u = i/2-1; vs.append((goc[0]+float(m[0]+q[0]*u*ww), goc[1]+float(m[1]+q[1]*u*ww)-abs(u)*.012, goc[2]+z+.012*(1-u*u))); tt.append((t,u))
    fs = [(j*NW+i, j*NW+i+1, (j+1)*NW+i+1, (j+1)*NW+i) for j in range(NL-1) for i in range(NW-1)]
    T_ = np.array(tt); return vs, fs, T_
def quat(name, ds, c0='#85705f', c1='#dccdbd'):
    vs, fs, T_ = [], [], []
    for goc, a, L, w, z in ds: v, f, t = long_(goc, a, L, w, z=z); o = len(vs); vs += v; fs += [tuple(o+i for i in q) for q in f]; T_.append(t)
    T_ = np.concatenate(T_+T_); u, t = np.abs(T_[:,1]), T_[:,0]
    C3 = mix(mix('#fbf2e4', c1, ss(u, .05, .35)), c0, ss(u+.28*np.sin(t*26), .55, 1.15)*.85); C3 = mix(C3, c0, ss(np.sin(t*17-u*2.2), .35, .8)*.5); C3 = mix(C3, '#6f5a4c', ss(t, .74, 1.0)*.7)
    return luoi(name, vs, fs, lambda P_, n: C3, pivot=(0,0,0))
# cánh xòe: năm chỗ cắm dọc cánh tay (x ra ngoài), lông rủ xuống xòe quạt. 'du' đủ năm chiếc, 'thieu' trống chiếc thứ ba
CHOLONG = [((-.02,-.02,-.012), -16, .30,.050,.000), ((.055,-.012,-.008), -4, .35,.052,.004), ((.13,-.005,-.004), 9, .375,.052,.008), ((.20,.002,.000), 24, .365,.052,.012), ((.26,.010,.004), 42, .33,.050,.016)]
vai = lambda: nhe('vai', [([ell((.12,-.018,-.004), .175,.034,.022,(0,0,3))], '#96725a')], res=.8)
@P('canhdu')
def f(): return [fuse('canh', [quat('l', CHOLONG), vai()], (0,0,0))]
@P('canhthieu')
def f(): return [fuse('canh', [quat('l', [q for i, q in enumerate(CHOLONG) if i != 2]), vai()], (0,0,0))]
@P('longroi')
def f(): return [quat('long', [((0,0,0), 0, .375, .052, 0)])]      # chiếc thứ ba, cùng cỡ với chỗ trống: gốc ở cuống, rủ về -y
# ───────── kính tròn của Bác Cú: gốc giữa sống kính, nhìn về +z
@P('kinh')
def f():
    return [nhe('gong', [(ring((s*.085,0,0), .078,.0085,axis='z',n=22), metal('#d8a040', '#ffeaa8', '#a8703c')) for s in (-1,1)]+[([cap((-.014,.022,.004),(.014,.022,.004),.0075)]+[cap((s*.160,.012,-.004),(s*.200,.022,-.085),.0070,.006) for s in (-1,1)], '#d8a040')], res=.3)]
# ───────── bút chì to của bác: gốc ở đầu ngòi, thân chĩa lên +y
@P('butchi')
def f(): return [nhe('but', [([cyl((0,.052,0),(0,.30,0), .0195, n=6)], BONG('#f0883c', '#ffbc74')), ([cyl((0,.008,0),(0,.054,0), .0035,.0195, n=12)], '#f4d8ac'), ([cyl((0,0,0),(0,.020,0), .0008,.0082, n=10)], '#4c4658'), ([cyl((0,.30,0),(0,.328,0), .0205, n=14)], '#c8d4dc'), ([cyl((0,.328,0),(0,.362,0), .0195,.017, n=14)], '#f28aa4')], res=.9)]
# ───────── khay bánh dâu kem của Nếp
@P('khaybanh')
def f():
    K = [(x, z) for x in (-.13,0,.13) for z in (-.065,.065)]
    return [nhe('khay', [([box((0,.010,0), .225,.010,.145,.02)], '#7cc0bc'), ([box((s*.235,.026,0), .018,.014,.055,.01) for s in (-1,1)], '#f2c45c'), ([cyl((x,.020,z),(x,.064,z), .036,.046, n=14) for x, z in K], lambda P_, n: mix('#e8a45c', '#f8d090', ss(np.sin(np.arctan2(n[:,2],n[:,0])*9), -.2, .6))), ([ell((x,.074,z), .050,.026,.050) for x, z in K]+[ell((x,.096,z), .034,.020,.034) for x, z in K], BONG('#f8c4d0', '#fffaf4')), ([ell((x,.124,z), .020,.025,.020) for x, z in K], BONG('#dc4c54', '#ff8c84')), ([ell((x+a*.010,.146,z), .012,.004,.006,(0,0,a*24)) for x, z in K for a in (-1,1)], '#5aa85c')], res=.34)]
# ───────── bảng chia việc của Lịch Nhỏ: bốn hàng, mỗi hàng một khối nhỏ dần và số chấm 4, 3, 2, 1
@P('bangviec')
def f():
    ps = [([box((0,0,0), .215,.165,.011,.02)], '#3f92b0'), ([box((0,-.006,.010), .195,.143,.004,.012)], KEM), ([box((0,.160,.014), .050,.018,.012,.008)], VANG)]
    for i, (w, c) in enumerate(((.030,'#e0a85c'),(.025,'#ee8c74'),(.020,'#6cb49c'),(.015,'#ffc23c'))):
        y = -.108+.066*i; ps += [([box((-.138,y,.018), w,w*.80,.006,.004)], c), ([ell((-.062+.056*k,y,.016), .0175,.0175,.005) for k in range(4-i)], c)]
    return [nhe('bang', ps, res=.5)]
# ───────── ba thẻ lệnh của Bin: tiến, rẽ phải, tiến
@P('thelenh')
def f():
    ps = []
    for i, c in enumerate(('#56a8d8','#f2a24c','#6cb87c')):
        x = -.125+.125*i; a = (i-1)*-6; ps += [([box((x,.0-.006*abs(i-1),0), .056,.078,.007,.012,(0,0,a))], c), ([box((x,-.006*abs(i-1),.006), .048,.070,.003,.010,(0,0,a))], KEM)]
        ar = [(-.012,-.036),(.012,-.036),(.012,.006),(.030,.006),(0,.042),(-.030,.006),(-.012,.006)]
        if i == 1: ar = [(q[1], -q[0]) for q in ar]
        ps.append((extr(ar, .006, (x,-.006*abs(i-1),.011)), c))
    return [nhe('the', ps, res=.6)]
# ───────── quyển sách mở nằm trên bàn: 'mo' mở, 'gap' đã khép. Gốc giữa mặt dưới, gáy dọc theo z
@P('sach')
def f():
    vs, fs = [], []; n = 9
    for s in (-1, 1):
        o = len(vs)
        for z in (-.125,.125): vs += [(s*.19*i/(n-1), .016+.034*math.sin(math.pi*min(1,(i/(n-1))*.92+.08))**.7*(1 if i else .6), z) for i in range(n)]
        fs += [(o+i, o+i+1, o+n+i+1, o+n+i) if s < 0 else (o+i, o+n+i, o+n+i+1, o+i+1) for i in range(n-1)]
    tr = luoi('tr', vs, fs, '#fffaf0', hai=True)
    bia = [([box((s*.100,.008,0), .102,.008,.136,.006) for s in (-1,1)], '#e8705c'), ([box((s*.098,.022,0), .092,.012,.122,.006) for s in (-1,1)], '#f4e4c4')]
    cau = [([box((s*.105,.0505-.002*abs(k-1),-.07+.035*k), .062-.010*(k == 3),.0016,.0045,.001) for s in (-1,1) for k in range(4)], '#a8b4cc')]
    mo = fuse('mo', [nhe('m', bia+cau, res=.5), tr], (0,0,0))
    gap = nhe('gap', [([box((0,.010,0), .104,.008,.138,.006), box((0,.068,0), .104,.008,.138,.006), box((-.100,.039,0), .009,.036,.138,.008)], BONG('#d85c50','#f4907c')), ([box((.003,.039,0), .094,.024,.128,.004)], lambda P_, n: mix('#f0e0c0','#fffaf0', ss(np.sin(P_[:,1]*900), -.3, .5))), (extr(star(.040,.018), .006, (0,.077,0), (-90,0,0)), VANG)], res=.5, pivot=(0,0,0))
    return [mo, gap]
# ───────── chăn: Cốm nằm bên trong (như chương 1)
@P('chan')
def f():
    from nha_com import _hoa_chan as H
    return [sculpt('phong', [([ell((-.02,.11,.02), .62,.150,.27,(0,0,-3)), ell((-.36,.13,.03), .26,.165,.27), ell((.34,.075,0), .30,.105,.30), box((.02,.030,.0), .60,.034,.445,.03), box((.02,-.085,.452), .60,.130,.018,.016)], H), (cap((-.555,.105,-.26), (-.555,.105,.30), .036), KEM)], .015, tris_max=1900, clay_amp=.004)]
# ───────── ngôi sao bút chì: một nét vẽ liền
@P('saochi')
def f():
    p = [(.085*math.sin(k*4*math.pi/5), .085*math.cos(k*4*math.pi/5), .004*(k % 2)) for k in range(6)]; return [nhe('sao', [(tube(p, .0095), '#5c6484')], res=.5)]
# ───────── giá đỡ bản đồ để bàn
@P('dobando')
def f(): return [nhe('do', [([box((0,.012,0), .25,.012,.07,.012), box((0,.032,.045), .25,.016,.010,.006)], wood('#e2b886','#b98a62',30,axis=0)), ([cap((s*.17,.02,-.05),(s*.14,.30,-.055),.010) for s in (-1,1)], '#b98a62')], res=.5)]
P.run()
