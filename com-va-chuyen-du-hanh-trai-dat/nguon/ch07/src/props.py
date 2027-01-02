# đồ vật chương 7
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *
import dat as D
P = Props('/home/user/book/ch07/src/_raw/props')
def mau3(a, b, c): return lambda P, n: mix(mix(a, b, ss(n[:,1]+n[:,2]*.35, -.7, .35)), c, ss(n[:,1]*.8+n[:,2]*.5, .55, 1.1))
RED, WOOD, BRASS, DEN = mau3('#c03c38', '#f0685a', '#ffb09c'), lambda P, n: mix(mix('#9a6644', '#dca878', ss(n[:,1]+n[:,2]*.3, -.4, .9)), '#8a5a40', ss(np.sin(P[:,1]*60+nz3(P*np.array([1,6,1]), 9)*2), .5, 1)*.3), mau3('#c88430', '#ffcc60', '#fff2b8'), '#33304a'
def tam(name, V_, F_, col, pivot=None):
    me = bpy.data.meshes.new(name); me.from_pydata([B(p) for p in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=0, light=0); shade_smooth(ob); vmat(ob, name)
    if pivot is not None: set_pivot(ob, pivot)
    return ob
def mat_(x, y, z, r=.030, dx=.055, cuoi=True, lo=False):
    L = [([ell((x+s*dx, y, z), r*.82, r, r*.55) for s in (-1,1)], DEN), ([ell((x+s*dx-.28*r, y+.36*r, z+r*.42), r*.34, r*.34, r*.26) for s in (-1,1)], '#ffffff'), ([ell((x+s*dx*1.62, y-1.0*r, z-r*.25), r*.62, r*.42, r*.34) for s in (-1,1)], '#ff9c9c')]
    if cuoi: L.append((tube([(x+dx*.48*math.cos(t), y-(.85 if not lo else 1.45)*r+.55*r*math.sin(t)*(1 if not lo else -1)*(1 if not lo else -1), z+r*.18) for t in np.radians(np.linspace(200,340,7))], r*.17), DEN))
    return L
# ── khu a
GR = lambda P, n: mix(mix(mix('#128a66', '#36bb84', ss(n[:,1]*.8+nz3(P, 9)*.55, -.6, .5)), '#84e0a8', ss(n[:,1]*.7+n[:,2]*.25+nz3(P, 16, 5)*.5, .45, .95)), '#d8ffc8', ss(nz3(P, 30, 8)+n[:,1]*.3, .48, .7)*.8)
def datham(ten, E, sd):      # hòn đá (da) và tấm thảm vi khuẩn phủ trên (tham); E = các khối đá
    r = np.random.default_rng(sd); L, NG = [], []      # thảm mỏng như nhung: một lớp ôm đá, mép rủ xuống thành tua, mặt gợn nhẹ, đính hạt ôxy li ti
    for (cx, cy, cz), a, b, c in E:
        L.append(ell((cx, cy+.32*b, cz), a*1.02, b*.74, c*1.02))
        for i in range(15):
            t = i*2*math.pi/15+r.uniform(-.12,.12)
            if math.sin(t) < -.55: continue
            ln = r.uniform(.07,.15)*b/.4; y = .16-ln*.5; q = math.sqrt(max(0, 1-(y/1.0)**2)); L.append(ell((cx+a*q*1.0*math.cos(t), cy+y*b/.42, cz+c*q*1.0*math.sin(t)), .085*a/.4, ln*.75, .030, (0, 90-math.degrees(t), 0)))
        for i in range(12): u = (i+.5)/12; ph = math.acos(1-.62*u); t = i*2.4+sd; L.append(ell((cx+math.sin(ph)*math.cos(t)*a, cy+.13*b+math.cos(ph)*b*.91, cz+math.sin(ph)*math.sin(t)*c), .13*a/.4, .010, .11*a/.4))
        for i in range(13): u = (i+.5)/13; ph = math.acos(1-.80*u); t = i*2.4+sd+1; NG.append(ball((cx+math.sin(ph)*math.cos(t)*a*1.02, cy+.16*b+math.cos(ph)*b*.95, cz+math.sin(ph)*math.sin(t)*c*1.03), r.uniform(.010,.019)))
    return [sculpt('da', [([ell(p, a, b, c) for p, a, b, c in E], lambda P, n: mix(mix('#66619c', '#b894b4', ss(n[:,1]+nz3(P, 4)*.6, -.6, .6)), '#f2c8ac', ss(n[:,2]*.6+nz3(P, 6, 2)*.5, .35, .9)*.7))], .034, tris_max=420, clay_amp=.004), sculpt('tham', [(L, GR), (NG, '#f0fffa')], .0150, tris_max=2300, clay_amp=.0035, pivot=(E[0][0][0], .05, E[0][0][2]))]
@P('dt1')
def f(): return datham('dt1', [((0,.26,0), .52,.38,.40), ((.50,.14,.08), .27,.21,.25)], 3)
@P('dt2')
def f(): return datham('dt2', [((0,.20,0), .44,.31,.36), ((-.40,.11,.10), .22,.17,.22)], 11)
@P('bot')
def f():      # bọt ôxy: vỏ trong, viền sáng, đốm sáng
    return [sculpt('glassyVo', [(ball((0,0,0), .070), mau3('#9ce8f4', '#d4fbff', '#ffffff'))], .0100, tris_max=300, clay_amp=0), sculpt('dom', [(tube([(.066*math.cos(t), .066*math.sin(t), .012) for t in np.linspace(0, 2*math.pi, 30)], .0052), '#f4ffff'), (ell((-.024,.028,.056), .017,.012,.008,(0,0,35)), '#ffffff'), (ball((.026,-.022,.056), .006), '#ffffff')], .0048, tris_max=420, clay_amp=0)]
@P('be')
def f():      # mặt cắt của nước vịnh: tấm màu nước rất mỏng
    xs = np.arange(-15, 6.05, .2); m = len(xs); w = lambda x: .018*math.sin(x*2.3)+.013*math.sin(x*5.1+1); vien = tam('vien', [(float(x), D.SURF+w(x)+d*(1+.35*math.sin(x*3.7))*(1-.5*float(D.ss(x,5.2,6))), .012-.75*float(D.ss(x,4.7,5.9))) for d in (-.075, -.030, .026) for x in xs], [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in (0,1) for i in range(m-1)], lambda P, nn: mix(mix('#3fb4cc', '#f4ffff', ss(P[:,1]-D.SURF-.018*np.sin(P[:,0]*2.3)-.013*np.sin(P[:,0]*5.1+1), -.06, -.015)), '#ffffff', .15))      # mép nước trắng, đục
    x0, x1, n = -15, 6.0, 42; V_ = [(x0+(x1-x0)*i/n, y, -.75*float(D.ss(x0+(x1-x0)*i/n,4.7,5.9))) for y in (-.05, .5, 1.0, D.SURF-.06) for i in range(n+1)]; return [vien, tam('glassyBe', V_, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(3) for i in range(n)], lambda P, nn: mix('#38b0d0', '#8ce8ec', ss(P[:,1], .1, 1.4)))]
@P('luoi')
def f():      # lưới nắng lung linh. Nút glassyGon
    r = np.random.default_rng(6); V_, F_ = [], []; sx, sz = .62, .54; J = {}
    def q(i, j):
        if (i,j) not in J: J[i,j] = (i*sx*.5+r.uniform(-.13,.13), j*sz+(.18 if (i+j) % 2 else -.18)*.9+r.uniform(-.10,.10))
        return J[i,j]
    def canh(a, b):
        (x0,z0), (x1,z1) = a, b; L = math.hypot(x1-x0, z1-z0); nx, nz = -(z1-z0)/L, (x1-x0)/L; c = r.uniform(-.06,.06); w = r.uniform(.010,.024); k0 = len(V_)
        for t in np.linspace(0,1,6): m = math.sin(math.pi*t); x, z = x0+(x1-x0)*t+nx*c*m, z0+(z1-z0)*t+nz*c*m; ww = w*(1.5-.95*m); V_.extend([(x+nx*ww,0,z+nz*ww), (x-nx*ww,0,z-nz*ww)])
        for i in range(5): F_.append((k0+2*i, k0+2*i+2, k0+2*i+3, k0+2*i+1))
    for j in range(-3, 4):
        for i in range(-11, 11):
            if (i/11)**2+(j/3.4)**2 > r.uniform(.7,1.05): continue
            canh(q(i,j), q(i+1,j))
            if (i+j) % 2: canh(q(i,j), q(i,j+1))
    for k, f_ in enumerate(F_):
        a, b, c = (np.array(V_[m]) for m in f_[:3])
        if np.cross(b-a, c-a)[1] < 0: F_[k] = f_[::-1]
    return tam('glassyGon', V_, F_, '#fffce4')
R, CY = .96, 1.24      # màn tròn của Lịch Nhỏ: khung gỗ, mép đỏ, vòng lò xo như tờ lịch
@P('man')
def f():
    nen = tam('nen', [(0,CY,0)]+[(R*q*math.cos(a), CY+R*q*math.sin(a), .0) for q in (.4,.75,.92,1.0) for a in np.arange(36)*2*math.pi/36], [(0,1+k,1+(k+1)%36) for k in range(36)]+[(1+36*j+k, 1+36*(j+1)+k, 1+36*(j+1)+(k+1)%36, 1+36*j+(k+1)%36) for j in range(3) for k in range(36)], lambda P, n: mix(mix('#fffef0', '#ffeec4', ss(np.hypot(P[:,0],P[:,1]-CY), .1, .7)), '#f2c894', ss(np.hypot(P[:,0],P[:,1]-CY), .74, .97)))
    vong = [ring((x, CY+R+.07, .02), .075, .018, axis='x', n=18) for x in (-.30,-.10,.10,.30)]
    khung = sculpt('khung', [(ring((0,CY,0), R+.04, .068, axis='z', n=52), WOOD), (ring((0,CY,.050), R-.012, .020, axis='z', n=52), BRASS), (ring((0,CY,-.01), R+.115, .030, axis='z', n=52), RED), ([ell((math.cos(a)*(R+.045), CY+math.sin(a)*(R+.045), .064), .026,.026,.016) for a in np.arange(10)*2*math.pi/10+.31], '#fff0c0'), (vong, mau3('#8c98b4', '#dce6f4', '#ffffff')),
        (extr([(-.52,-.045), (.52,-.045), (.46,.065), (-.46,.065)], .09, (0,CY+R+.045,-.045)), RED), ([cap((s*.50,.40,-.02), (s*.66,.07,.04), .050,.044) for s in (-1,1)], WOOD), ([ell((s*.68,.045,.07), .13,.055,.11) for s in (-1,1)], RED)], .0185, tris_max=3600, clay_amp=0)
    return [nen, khung]
def hat(ten, x, y, sd, mat=False):      # một hạt của chuỗi
    L = [(ell((0,0,0), .104,.112,.095), lambda P, n: mix(mix(mix('#2c9c6a', '#6cd894', ss(n[:,1]+n[:,2]*.3, -.7, .5)), '#d4fcc4', ss(n[:,1]*.8+n[:,2]*.5-n[:,0]*.3, .78, 1.1)), '#14704c', ss(np.abs(P[:,0]), .070, .10)*.45))]
    if mat: L += mat_(.0, .012, .090, .022, .038)
    else: L += [([ell((math.cos(a)*.045,math.sin(a)*.045,.082), .012,.012,.008) for a in (sd, sd+2.1, sd+4.2)], '#8fe49c')]
    ob = sculpt(ten, L, .0078, tris_max=620 if mat else 300, clay_amp=.0004); return ob
def chuoi(pts, mats):
    out = []
    for i, (x, y) in enumerate(pts):
        ob = hat(f'h{i+1}', x, y, i*1.3, i in mats); co = V(ob); k = K(co); k[:,0] += x; k[:,1] += y; setV(ob, KB(k)); set_pivot(ob, (x, y, 0)); out.append(ob)
    return out
CH = {'ch1': [(-.70+.185*i, .30+.085*math.sin(i*.95)) for i in range(8)], 'ch2': [(-.60+.185*i, -.20+.080*math.sin(i*.95+1.9)) for i in range(8)]}
@P('ch1')
def f(): return chuoi(CH['ch1'], (7,3))
@P('ch2')
def f(): return chuoi(CH['ch2'], (0,5))
@P('chp')
def f():      # chuỗi nhỏ nền xa trên màn, nhạt
    L = []
    for x0, y0, a, n in ((-.62,.66,-12,5), (.10,.70,10,5), (-.50,-.62,8,6), (.28,-.66,-14,4), (.62,.06,70,3)):
        q = [(x0+.098*i*math.cos(math.radians(a)), y0+.098*i*math.sin(math.radians(a))+.02*math.sin(i*1.4)) for i in range(n)]; L += [ell((x,y,0), .052,.054,.030) for x, y in q if math.hypot(x,y) < .87]
    return sculpt('chp', [(L, mau3('#6cc49c', '#a8e4b4', '#dcf8cc'))], .0090, tris_max=1300, clay_amp=0)
@P('may')
def f():      # mây xốp
    return sculpt('may', [([ell((0,0,0), .50,.26,.28), ell((.40,-.03,.05), .32,.20,.22), ell((-.42,-.04,.04), .34,.20,.22), ell((.12,.18,.02), .32,.24,.24), ell((-.20,.13,.05), .28,.22,.22)], lambda P, n: mix(mix('#a8c0e4', '#eef4ff', ss(n[:,1]+n[:,2]*.25, -.7, .3)), '#ffffff', ss(n[:,1], .3, .9)))], .030, tris_max=800, clay_amp=.003)
@P('matroi')
def f(): return [sculpt('tron', [(ell((0,0,0), .50,.50,.20), mau3('#ffb43c', '#ffdc60', '#fff8c0'))], .030, tris_max=500, clay_amp=0), sculpt('tia', [([ell((.74*math.cos(a), .74*math.sin(a), -.04), .13,.055,.05,(0,0,math.degrees(a))) for a in np.arange(12)*2*math.pi/12], '#ffd050')], .020, tris_max=900, clay_amp=0)]
@P('nang')
def f():      # vạt nắng rọi từ trên mây xuống màn: ba dải loe; gốc ở đỉnh
    V_, F_ = [], []
    for k, (a, w0, w1) in enumerate(((-15,.05,.20), (0,.08,.30), (15,.05,.20))):
        t = math.radians(a); b = len(V_)
        for s, w in ((0,w0), (.5,(w0+w1)/2), (1,w1)): c = (math.sin(t)*2.15*s*1.5, -2.15*s, -.02*k); V_ += [(c[0]-w, c[1], c[2]), (c[0]+w, c[1], c[2])]
        F_ += [(b, b+2, b+3, b+1), (b+2, b+4, b+5, b+3)]
    return tam('glassyNang', V_, F_, '#fff2a0', pivot=(0,0,0))
# ── khu b
GY, GR_ = 1.10, .60
def dat_(P):      # lục địa cổ: mảng nâu đất, chưa có màu lá
    D_ = P-np.array([0,GY,0]); D_ = D_/np.linalg.norm(D_, axis=1, keepdims=True); return D_, nz3(D_, 1.7, 21)+.35*nz3(D_, 4, 5)
@P('diacau')
def f():      # quả địa cầu lớn để bàn của Lịch Nhỏ. Nút: gia, qua (quay), bang (vỏ băng dày ở hai cực, thu nhỏ thì lặn dần vào quả cầu)
    def mq(P, n): d, l = dat_(P); return mix(mix(mix('#2470bc', '#5cb4ea', ss(nz3(d, 2.4, 9)+n[:,1]*.3, -.5, .6)), mix('#b8744c', '#f0c084', ss(nz3(d, 5, 2)+n[:,1]*.3, -.4, .6)), ss(l, .13, .19)), '#ffe9c0', ss(-np.abs(l-.13), -.035, -.008)*.7)
    qua = sculpt('qua', [(ball((0,GY,0), GR_), mq)], .0200, tris_max=3600, clay_amp=.0015, pivot=(0,GY,0))
    us = np.linspace(0, 2*math.pi, 57)[:-1]; vs = np.linspace(-math.pi/2, math.pi/2, 31); V_ = []; n = len(us)
    for v in vs:
        for u in us: d = np.array([math.cos(v)*math.cos(u), math.sin(v), math.cos(v)*math.sin(u)]); k = 1+.030+.085*abs(math.sin(v))**1.5+.022*nz3(d[None], 3.2, 7)[0]; V_.append(tuple(np.array([0,GY,0])+d*GR_*k))
    bang = tam('bang', V_, [(j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n, j*n+(i+1) % n) for j in range(len(vs)-1) for i in range(n)], lambda P, nn: mix(mix('#a8d0f4', '#f0f8ff', ss(nn[:,1]*.5+nz3(P, 6)*.7+.35, -.1, .6)), '#ffffff', ss(nz3(P, 11, 4)+nn[:,1]*.4, .2, .7)), pivot=(0,GY,0))
    a0 = math.radians(23); tr = np.array([math.sin(a0), math.cos(a0), 0]); c = np.array([0,GY,0]); R1 = GR_*1.20
    cung = [tuple(c+R1*np.array([math.cos(t), math.sin(t), 0])) for t in np.linspace(math.radians(67+6), math.radians(67-186), 34)]
    gia = sculpt('gia', [(tube(cung, .034), BRASS), ([cap(tuple(c+tr*s*GR_*1.10), tuple(c+tr*s*R1*1.05), .024) for s in (-1,1)], BRASS), ([ball(tuple(c+tr*s*R1*1.05), .050) for s in (-1,1)], RED), (lathe(curve([(0,0), (.42,0), (.43,.05), (.36,.09), (.15,.13), (.085,.22), (.10,.32), (.07,.40), (0,.42)], 3), n=36), WOOD), (ring((0,.055,0), .405, .020, n=40), BRASS), ([ell((math.cos(t)*.36,.015,math.sin(t)*.36), .07,.045,.07) for t in np.radians((40,140,220,320))], RED)], .0150, tris_max=3000, clay_amp=0)
    return [gia, qua, bang]
@P('chan')
def f():      # chiếc chăn khí giữ ấm quanh địa cầu: lớp trong vàng ấm, các cụm khí tròn
    r = np.random.default_rng(8); L = []
    for i in range(16): u = (i+.5)/16; y = 1-2*u; t = i*2.4; q = math.sqrt(1-y*y); L.append(([ell((.86*q*math.cos(t), .80*y, .86*q*math.sin(t)), .115,.085,.10), ell((.86*q*math.cos(t)+.09, .80*y-.02, .86*q*math.sin(t)), .075,.06,.07)], mau3('#f09a6c', '#ffc890', '#fff2cc')))
    return [sculpt('glassyChan', [(ball((0,0,0), .80), '#ffcc80')], .045, tris_max=900, clay_amp=0), sculpt('cum', L, .0240, tris_max=2200, clay_amp=.002)]
@P('khi')
def f():      # một cụm khí các-bô-níc ấm
    return sculpt('khi', [([ell((0,0,0), .30,.25,.25), ell((.24,.06,.05), .20,.18,.18), ell((-.23,.03,.06), .21,.18,.19), ell((.04,.18,.02), .20,.17,.18)], mau3('#b88cb4', '#ffc4a0', '#fff0d8'))], .026, tris_max=420, clay_amp=.003)
@P('hopbun')
def f():      # hộp kính nhìn xuống bùn: nước có ôxy ở trên, bùn sâu ở dưới
    bun = lambda P, n: mix(mix('#6a4a5c', '#a87860', ss(P[:,1]+.03*np.sin(P[:,0]*9)+nz3(P,7)*.03, .16, .34)), '#e0b488', ss(P[:,1]+.02*np.sin(P[:,0]*9), .40, .47))
    hang = [ell((x, y, .145), .105,.075,.06) for x, y in ((-.27,.20), (.02,.15), (.29,.21))]
    return [sculpt('khung', [([cap((s*.48,.07,.15), (s*.48,.93,.15), .028) for s in (-1,1)]+[cap((s*.48,.07,-.15), (s*.48,.93,-.15), .028) for s in (-1,1)]+[cap((-.48,y,.15), (.48,y,.15), .028) for y in (.93,)], WOOD), (box((0,.035,0), .54,.035,.21,.02), RED), ([ball((s*.48,.945,.15), .042) for s in (-1,1)], BRASS)], .0140, tris_max=1700, clay_amp=0),
            sculpt('bun', [(box((0,.27,-.01), .455,.20,.125,.02), bun), (hang, '#4c3450'), ([ell((x,.47,.02), .11,.035,.09) for x in (-.33,-.12,.10,.32)], '#f0cca0')], .0150, tris_max=1500, clay_amp=.002),
            tam('nen', [(-.46,.45,-.13), (.46,.45,-.13), (.46,.92,-.13), (-.46,.92,-.13)], [(0,1,2,3)], lambda P, n: mix('#7cd0e4', '#dcfaf8', ss(P[:,1], .45, .9))),
            sculpt('oxy', [([ball((x,y,.0), s) for x, y, s in ((-.36,.83,.030), (-.18,.88,.022), (.02,.80,.032), (.20,.87,.024), (.37,.81,.030), (-.06,.70,.020), (.28,.69,.020), (-.29,.68,.018))], mau3('#9ce0f8', '#e8fcff', '#ffffff'))], .0075, tris_max=900, clay_amp=0)]
@P('vkb')
def f():      # bạn vi khuẩn cổ, tròn, cam đào, có roi bơi
    return [sculpt('than', [(ell((0,0,0), .082,.078,.070), mau3('#d85a78', '#ff9c90', '#ffe0c8'))]+mat_(0, .010, .064, .020, .032), .0056, tris_max=620, clay_amp=.0004), sculpt('duoi', [(tube([(-.07-.11*t, .022*math.sin(t*9), 0) for t in np.linspace(0,1,10)], .009,.005), '#ffc4b4')], .0060, tris_max=160, clay_amp=0, pivot=(-.07,0,0))]
@P('vung')
def f():      # vũng nước băng tan
    n = 30; V_ = [(q*(1+.13*math.sin(3*a+.6)+.07*math.sin(5*a))*math.cos(a), .004+.006*(1-q), q*.60*(1+.12*math.sin(2*a+1))*math.sin(a)) for q in (1.0,.80,.45) for a in -np.arange(n)*2*math.pi/n]+[(0,.012,0)]
    return tam('vung', V_, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in (0,1) for i in range(n)]+[(2*n+i, 2*n+(i+1) % n, 3*n) for i in range(n)], lambda P, nn: mix(mix('#3c9cdc', '#7ccdf0', ss(np.hypot(P[:,0],P[:,2]/.6)+nz3(P, 3)*.25, .2, .95)), '#ffffff', np.maximum(ss(np.hypot(P[:,0],P[:,2]/.6), .93, 1.0)*.9, ss(-np.abs(nz3(P*np.array([1,1,3]), 2.4, 3)), -.05, -.01)*.6)), pivot=(0,0,0))
@P('tang')
def f():      # phiến băng nổi trên vũng, tan nhỏ dần
    return sculpt('tang', [(box((0,.05,0), .24,.055,.16,.03,(0,18,4)), lambda P, n: mix(mix('#7cc0f0', '#c8e8fc', ss(n[:,1]+n[:,2]*.3, -.5, .5)), '#ffffff', ss(n[:,1], .5, .9)))], .016, tris_max=260, clay_amp=.002)
# ── khu c
@P('nuoc')
def f():      # mặt nước trong của bờ biển Úc
    xs, zs = np.linspace(-5.2, 9.5, 24), np.linspace(-1.50, -7.6, 14); n = len(xs); V_ = [(x, .012*math.sin(x*1.9+z*2.3), z) for z in zs for x in xs]; return tam('glassyNuoc', V_, [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(len(zs)-1) for i in range(n-1)], lambda P, nn: mix(mix('#b0f4e8', '#4cc8d4', ss(-P[:,2]+nz3(P, .8)*.5, 1.6, 7.2)), '#ffffff', ss(-np.abs(nz3(P*np.array([.8,1,1.7]), 1.3, 4)), -.06, -.01)*.5))
LOPM = [('#c08c64', '#ecc494', '#fff0cc'), ('#7f9a5c', '#b4c67c', '#e8eeb4'), ('#b87850', '#e8ac7c', '#ffe0b4'), ('#6f9464', '#a4c082', '#e0ecb8'), ('#c89868', '#f4d09c', '#fff4d4')]; LR = (.330, .375, .405, .400, .350)
@P('goc')
def f():      # chân đá nấm: đá dẹt dưới mép nước
    return sculpt('goc', [(ell((0,.04,0), .40,.10,.34), lambda P, n: mix(mix('#9a7a78', '#dcb49c', ss(n[:,1]+nz3(P, 6)*.5, -.5, .7)), '#fff0d4', ss(n[:,1], .75, 1)*.6)), (cyl((0,.05,0), (0,.135,0), .29,.27, n=30), mau3('#a88474', '#e4bc98', '#fff0d0'))], .0170, tris_max=900, clay_amp=.004)
for k in range(5):
    def g(k=k):      # từng lớp mỏng; lớp trên phủ lớp dưới như cái bát úp, rộng dần
        a = LR[k]; r = np.random.default_rng(40+k); c = mau3(*LOPM[k]); pr = [(0,.0), (a*.92,-.022), (a*.99,.012), (a*1.0,.068), (a*.93,.100), (a*.50,.122), (0,.128)]
        return sculpt(f'lop{k+1}', [(lathe(curve(pr, 3), n=34), lambda P, n: mix(c(P, n), LOPM[k][0], ss(np.sin(P[:,1]*190+np.sin(np.arctan2(P[:,2],P[:,0])*3)*1.2), .45, 1)*.45)), ([ell((math.cos(t)*a*.95, .022+.012*math.sin(t*5), math.sin(t)*a*.95), .044,.030,.044) for t in np.arange(13)*2*math.pi/13+k], c)], .0125, tris_max=900, clay_amp=.0022)
    P(f'lop{k+1}')(g)
@P('mu')
def f():      # màng vi khuẩn lam sống phủ trên đỉnh
    a = .37; r = np.random.default_rng(5); L = [ell((a*.80*math.sqrt((i+.5)/30)*math.cos(i*2.4), .020-.075*((i+.5)/30)**1.5, a*.80*math.sqrt((i+.5)/30)*math.sin(i*2.4)), .075,.034,.072) for i in range(30)]
    return [sculpt('mu', [(L, GR)], .0130, tris_max=1300, clay_amp=.002, pivot=(0,-.05,0)), sculpt('mat', mat_(0, -.045, .345, .034, .062), .0080, tris_max=700, clay_amp=0)]
@P('tem')
def f():      # hình dán câu kết: chuỗi hạt xanh thở ra bọt ôxy
    return sculpt('tem', [(cyl((0,0,-.006), (0,0,.006), .058,.058, n=30), '#fffaf0'), (cyl((0,0,.004), (0,0,.014), .049,.049, n=30), lambda P, n: mix('#3c9cd0', '#a4e8f0', ss(P[:,1], -.03, .035))), ([ell((-.030+.0150*i, -.016+.004*math.sin(i*1.5), .017), .0092,.0096,.007) for i in range(5)], mau3('#1f8a5c', '#54c884', '#c8f8b8')), ([ball((x,y,.016), s) for x, y, s in ((-.016,.008,.0068), (.006,.020,.0085), (.022,.006,.0055), (-.006,.034,.0052))], '#ffffff')], .0030, tris_max=1000, clay_amp=0)
P.run()
