# đồ vật chương 10: chữ số 0 có mắt, thùng 80 100 50 mất số, hộp mười viên, nút đỏ to, bồn cầu xoáy, công tắc trọng lực, má dài, hộp phồng, kẹo, vợt bàn tay, đồng hồ 90 phút, chân dài, vết chân, túi hạt đa
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch10/src/_raw/props')
KEM, SAN, VANG, HONG, LAM, NGOC, GO, CHI, DEN = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886', '#35507e', '#2a2630'
KEO = ('#f0705c', '#ffc84a', '#5fc0a8', '#f29eb6', '#6cb4e8', '#b094e4')
def nhe(name, parts, res=.6, pivot=None, goc=38, jitter=.012):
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
def ve(name, obs, pivot=None):
    o = fuse(name, obs); o.name = name
    if pivot is not None: set_pivot(o, pivot)
    return o
Y = lambda a, b: (lambda Q, n: mix(a, b, ss(n[:,1]*.6+n[:,2]*.5, -.5, .9)))
# ── chữ số tự nặn cao h, tâm (x,y)
SH = .30
def o0(x, y, h, r, z=0, n=26): return [tube([(x+(h*.30)*math.cos(a), y+(h/2-r)*math.sin(a), z) for a in np.linspace(0, 2*math.pi, n+1)], r)]
def s1(x, y, h, r, z=0): return [cap((x,y-h/2+r,z), (x,y+h/2-r,z), r), cap((x,y+h/2-r,z), (x-h*.17,y+h*.27,z), r*.9)]
def s8(x, y, h, r, z=0): return [ring((x,y+h*.215,z), h*.185, r*.95, 'z', 20), ring((x,y-h*.20,z), h*.215, r, 'z', 20)]
def s9(x, y, h, r, z=0): R = h*.215; return [ring((x,y+h*.19,z), R, r, 'z', 20), tube([(x+R,y+h*.19,z),(x+R*.98,y,z),(x+R*.72,y-h*.22,z),(x+R*.1,y-h*.38,z),(x-R*.5,y-h*.42,z)], r)]
def s5(x, y, h, r, z=0): return [tube([(x+h*.20,y+h/2-r,z),(x-h*.14,y+h/2-r,z),(x-h*.17,y+h*.06,z)], r), tube([(x-h*.17,y+h*.06,z),(x+h*.02,y+h*.12,z),(x+h*.18,y+h*.03,z),(x+h*.21,y-h*.14,z),(x+h*.12,y-h*.33,z),(x-h*.04,y-h*.40,z),(x-h*.20,y-h*.34,z)], r)]
def bongma(xs, y, z, h=SH): return [(o0(x, y, h, .012, z), '#c9b8d8') for x in xs]+[([ell((x,y,z-.012), h*.33,h*.46,.006)], '#efe4ee') for x in xs]      # chỗ số 0 vừa tróc: vết mờ
ORO = .038

@P('so0')
def f():      # chữ số 0 mập, sáng, có mắt nhìn. nút: than, mat, hoang. Gốc ở tâm
    H, r = SH, ORO; than = nhe('than', [(o0(0, 0, H, r), lambda Q, n: mix(mix('#e0584a', '#f4806a', ss(n[:,1]*.5+n[:,2]*.6, -.6, .4)), '#ffd8c4', ss(n[:,1]*.75+n[:,2]*.55, .86, 1.12)))], .8)
    y = H/2-r-.004
    mat = nhe('mat', [([ell((s*.030,y,r*.72), .023,.027,.016) for s in (-1,1)], '#fffdf6'), ([ell((s*.029,y-.002,r*.72+.012), .012,.015,.007) for s in (-1,1)], '#2f2836'), ([ell((s*.029+.005,y+.006,r*.72+.018), .0042) for s in (-1,1)], '#ffffff'), ([tube([(-.020,-y+.004,r*.95),(0,-y-.006,r*1.02),(.020,-y+.004,r*.95)], .0055)], '#8c3040')], .6)
    hoang = nhe('hoang', [([ell((s*.036,y+.008,r*.78), .034,.040,.020) for s in (-1,1)], '#fffdf6'), ([ell((s*.034,y+.010,r*.78+.016), .010,.012,.007) for s in (-1,1)], '#2f2836'), ([ell((0,-y,r*.86), .020,.024,.012)], '#8c3040'), ([cap((s*.060,y+.056,.02), (s*.026,y+.066,.026), .007) for s in (-1,1)], '#8c3040')], .6)
    return than, mat, hoang

def thung(w, h, d, c, c2, so, ma, k=5):      # thùng hàng nan gỗ sơn, nẹp góc, nhãn kem to. Gốc giữa đáy
    nan = [box((0,h*(j+.5)/k,s*(d/2-.012)), w/2-.02,h/k/2-.006,.014,.008) for j in range(k) for s in (-1,1)]+[box((s*(w/2-.012),h*(j+.5)/k,0), .014,h/k/2-.006,d/2-.02,.008) for j in range(k) for s in (-1,1)]
    vien = [box((a*(w/2-.02),h/2,b*(d/2-.02)), .034,h/2+.006,.034,.010) for a in (-1,1) for b in (-1,1)]+[box((0,y,b*(d/2-.010)), w/2,.030,.026,.008) for y in (.02,h-.02) for b in (-1,1)]+[box((a*(w/2-.01),y,0), .026,.030,d/2,.008) for y in (.02,h-.02) for a in (-1,1)]
    lw = (.66 if len(so)+len(ma) > 2 else .50); z = d/2+.018
    return [(nan, Y(c, c2)), (vien, KEM), ([box((0,h+.006,0), w/2-.03,.018,d/2-.03,.01)], Y(c2, KEM)), ([box((0,h/2,z), lw/2,.205,.014,.03)], '#c49464'), ([box((0,h/2,z+.010), lw/2-.018,.187,.012,.03)], '#fff8ea'), *so, *ma, ([ell((a*(lw/2-.04),h/2+b*.165,z+.022), .010) for a in (-1,1) for b in (-1,1)], VANG)]
def zt(d): return d/2+.018+.022+ORO*.72
@P('thung80')
def f(): d = .44; z = zt(d); return nhe('thung', thung(.74, .58, d, '#e8806c', '#f6a890', [(s8(-.115, .29, SH, .034, z), CHI)], bongma([.115], .29, d/2+.044)), .55)
@P('thung100')
def f(): d = .52; z = zt(d); return nhe('thung', thung(.98, .74, d, '#4f94a8', '#8cc4cc', [(s1(-.20, .37, SH, .036, z), CHI)], bongma([.0,.21], .37, d/2+.044)), .55)
@P('thung50')
def f(): d = .40; z = zt(d); return nhe('thung', thung(.68, .54, d, '#e8ac44', '#fad88c', [(s5(-.115, .27, SH, .034, z), CHI), (o0(.115, .27, SH, ORO, z), '#f0705c')], []), .55)

def keo1(x, y, z, r, i):      # một viên kẹo: tròn, gói giấy hai tai, hoặc que sọc
    c = KEO[i % 6]
    if i % 3 == 1: return [([ell((x,y,z), r*1.0,r*.82,r*.82)], c), ([ell((x+s*r*1.45,y,z), r*.50,r*.62,r*.22) for s in (-1,1)], '#fff2e0')]
    if i % 3 == 2: return [([ell((x,y,z), r)], c), ([ring((x,y,z), r*.99, r*.17, 'x', 14)], '#fff6ea')]
    return [([ell((x,y,z), r)], c), ([ell((x-r*.3,y+r*.4,z+r*.72), r*.22,r*.16,r*.1)], '#ffffff')]
def gom_(L):
    D = {}
    for l in L:
        for pr, c in l: D.setdefault(c, []).extend(pr)
    return [(v, k) for k, v in D.items()]
@P('hop')
def f():      # hộp mười viên: khay mở mặt trước, thấy rõ 2 hàng 5 viên. nút: than, keo. Gốc ở tâm
    w, h, d = .47, .225, .14; th = .012
    than = nhe('than', [([box((0,0,-d/2+th), w/2,h/2,th,.01)], '#cdeae2'), ([box((0,s*(h/2-th/2),0), w/2,th,d/2,.008) for s in (-1,1)]+[box((s*(w/2-th/2),0,0), th,h/2,d/2,.008) for s in (-1,1)], '#58aca4'), ([box((0,0,d/2-.02), w/2-.02,.007,.02,.004)], '#8cccc4'), ([box((-w*.36,h/2+.012,0), .020,.006,d/2,.004), ell((-w*.36-.028,h/2+.030,0), .030,.018,.020,(0,0,20)), ell((-w*.36+.028,h/2+.030,0), .030,.018,.020,(0,0,-20)), ell((-w*.36,h/2+.026,0), .013)], SAN)], .5)
    keo = nhe('keo', gom_([keo1(-.172+.086*i, .050-.100*j, .012, .036, (i*2+j*3)*3 % 18 + (0 if (i+j) % 2 else 2)) for i in range(5) for j in range(2)]), .42)
    return than, keo
@P('hopque')
def f():      # hộp mười cái bánh quế cuộn. Gốc ở tâm
    QUE = lambda Q, n: mix('#c8843c', '#f6cc84', ss(np.sin(Q[:,1]*95+Q[:,0]*60), -.4, .4))
    return nhe('hopque', [([box((0,-.045,0), .185,.070,.075,.016)], Y('#e890a8','#f8c0cc')), ([box((0,.022,0), .192,.010,.082,.006)], KEM), ([cyl((-.144+.072*i,-.02,-.030+.060*j), (-.150+.075*i,.120+.012*((i+j)%2),-.032+.064*j), .026, n=9) for i in range(5) for j in range(2)], QUE), ([ell((0,-.045,.076), .045,.040,.010)], '#fff2dc')], .5)
@P('hopno')
def f():      # cái hộp duy nhất phải nuốt trăm viên. nút: vuong (hộp còn vuông), phinh (căng tròn), nap, xac (nổ toang). Gốc giữa đáy
    vuong = nhe('vuong', [([box((0,.17,0), .24,.17,.18,.02)], Y('#58aca4','#8cd0c4')), ([box((0,.17,.182), .24,.030,.006,.004), box((0,.17,.182), .030,.17,.007,.004)], SAN)], .5)
    ph = nhe('phinh', [([ell((0,.215,0), .335,.235,.270)], Y('#4ca49c','#98dccc')), ([ring((0,.215,0), .336,.017,'y',30)], SAN), ([tube([(0,.215+.240*math.cos(a),.275*math.sin(a)) for a in np.linspace(.45, 2.7, 12)], .017)], SAN), ([cap((x,y,z), (x+.035,y+.028*s,z), .0055) for x, y, z, s in ((-.17,.30,.222,1),(-.135,.328,.21,-1),(.13,.29,.24,-1),(.165,.262,.228,1),(.10,.12,.236,1))], '#2f6c74'), ([ell((s*.095,.235,.256), .016,.022,.008) for s in (-1,1)], '#2f4a5c'), ([ell((0,.185,.268), .022,.018,.008)], '#c0504c'), ([ell((s*.165,.195,.232), .030,.020,.012) for s in (-1,1)], '#f4a8a0')], .8)
    nap = nhe('nap', [([box((0,.02,0), .26,.022,.20,.016)], Y('#e8705c','#f8a890')), ([ell((0,.055,0), .030)], VANG)], .5)
    xac = nhe('xac', [([box((s*.34,.012,.02*s), .16,.010,.17,.01,(0,s*14,0)) for s in (-1,1)]+[box((0,.012,s*.30), .22,.010,.13,.01,(0,s*9,0)) for s in (-1,1)]+[box((0,.012,0), .20,.012,.15,.01)], Y('#58aca4','#a8dcd0'))], .45)
    return vuong, ph, nap, xac
@P('keo')
def f():      # 24 viên kẹo rời, mỗi viên một nút k1..k24, gốc ngay ở viên
    return [nhe(f'k{i+1}', keo1(0, 0, 0, .046 if i % 4 else .056, i), .40) for i in range(24)]
@P('dinhthan')
def f():      # kẹo dính quanh người Vua thành hình cây thông: vòng xoắn kẹo từ hông lên cổ. Gốc ở khớp spine
    L = []; n = 22
    for i in range(n): t = i/(n-1); a = 6.283*3.1*t+.5; R = .150-.072*t; L.append(keo1(R*math.cos(a), -.045+.165*t, R*.92*math.sin(a), .0245, i))
    day = [tube([((.140-.070*t)*math.cos(a), -.040+.160*t, (.130-.064*t)*math.sin(a)) for t in np.linspace(0,1,40) for a in [6.283*3.1*t+.35]], .0062)]
    return nhe('dinh', gom_(L)+[(day, '#7ccf86')], .32)
@P('dinhdau')
def f():      # kẹo dính trên đầu, chừa mặt; ngôi sao to trên chóp. Gốc ở khớp head
    L = []; q = 0
    for k in range(46):
        y = 1-2*(k+.5)/46; a = k*2.39996; r = math.sqrt(1-y*y); x, z = r*math.cos(a), r*math.sin(a)
        if (z > .30 and abs(x) < .80) or y < -.62: continue
        L.append(keo1(.122*x, .108+.118*y, .116*z, .0235, q)); q += 1
    return nhe('dinh', gom_(L)+[([extr(star(.075,.034,5), .024, (0,.455,.03))], '#ffd24a'), ([ell((0,.455,.042), .030,.030,.014)], '#fff0a8')], .32)

@P('bangnut')
def f():      # cái nút đỏ to nhất tàu trên bệ tròn; nhãn ghi XẢ NƯỚC ở mặt trước. nút: be, nut. Gốc giữa đáy
    be = ve('be', [nhe('b0', [([lathe(curve([(.30,0),(.30,.05),(.235,.09),(.225,.22),(.27,.25),(.27,.275),(0,.275)],3), n=34)], Y('#4a88a6','#a8d4dc')), ([ring((0,.268,0), .238,.026,'y',30)], VANG), ([box((0,.155,.262), .215,.062,.012,.014,(-8,0,0))], '#c49464'), ([box((0,.156,.271), .203,.051,.010,.012,(-8,0,0))], '#fff8ea'), ([cyl((-.152,.148,.283), (-.152,.170,.283), .019,.024, n=10), box((-.152,.178,.280), .017,.012,.006,.003)], '#8cc4e8')], .7), chu('b1', 'Xả nước', .083, .008, (.030,.134,.281), CHI)])
    nut = nhe('nut', [([lathe(curve([(.205,.255),(.205,.300),(.185,.345),(.120,.380),(0,.392)],4), n=34)], lambda Q, n: mix(mix('#c83c3c', '#ec5a4c', ss(n[:,1], -.2, .6)), '#ffb8a4', ss(n[:,1]*.8+n[:,2]*.45-n[:,0]*.25, .93, 1.08)))], .9, pivot=(0,.255,0))
    return be, nut
@P('bonxi')
def f():      # bồn cầu tròn trĩnh. nút: su, nuoc (đĩa nước xoáy), voi (vòi rồng nước dựng lên). Gốc giữa đáy
    su = nhe('su', [([lathe(curve([(.13,0),(.11,.10),(.17,.26),(.20,.30),(.155,.30),(.10,.20),(0,.17)],3), (0,0,.04), n=26, kz=1.15)], Y('#dfeaf0','#ffffff')), ([ring((0,.312,.04), .180,.022,'y',26)], '#5aa4b8'), ([box((0,.40,-.19), .20,.16,.075,.03)], Y('#dfeaf0','#ffffff')), ([box((0,.57,-.19), .215,.020,.088,.014)], '#5aa4b8'), ([ell((.12,.60,-.19), .030,.018,.030)], VANG)], .7)
    xo = lambda r0, k, y0=0, dy=0: [tube([((r0*(1-t*.92))*math.cos(6.283*(1.6*t)+k), y0+dy*t, (r0*(1-t*.92))*math.sin(6.283*(1.6*t)+k)) for t in np.linspace(0,1,16)], .012) for k in (k, k+2.09, k+4.19)]
    nuoc = nhe('nuoc', [([cyl((0,.285,.04), (0,.296,.04), .155, n=24)], '#6cc0e8'), ([dict(p) for p in []] or [tube([(x,.298,z+.04) for x, _, z in [((.145*(1-t*.9))*math.cos(6.283*1.5*t+k),0,(.145*(1-t*.9))*math.sin(6.283*1.5*t+k)) for t in np.linspace(0,1,16)]], .011) for k in (0,2.09,4.19)], '#e8f8ff')], .5, pivot=(0,.29,.04))
    vo = [tube([((.075+.24*t**1.25)*math.cos(6.283*2.1*t+k), .30+.62*t, .04+(.075+.24*t**1.25)*math.sin(6.283*2.1*t+k)) for t in np.linspace(0,1,34)], .030, .020) for k in (0,2.09,4.19)]
    voi = nhe('voi', [(vo[0]+[] if isinstance(vo[0], list) else [vo[0]], '#5cb4e4'), ([vo[1]], '#a4dcf4'), ([vo[2]], '#f0fbff'), ([ell((.33*math.cos(a),.95+.05*(k%2),.04+.33*math.sin(a)), .034) for k, a in enumerate(np.linspace(0,6.283,8)[:-1])], '#cdeefa')], .5, pivot=(0,.29,.04))
    return su, nuoc, voi
@P('khan')
def f():      # cái khăn mặt sọc, đang xoắn. Gốc giữa
    a = grid('k', lambda U, V: np.stack([(U-.5)*.30, .035*np.sin(U*9)+(V-.5)*.17, .03*np.cos(U*7+V*3)], 1), 16, [0,.25,.5,.75,1], lambda Q, n: mix('#f6a48c', '#fff4e4', (np.sin(Q[:,0]*70) > .1)*1.0), wrap=False); b = grid('k2', lambda U, V: np.stack([(U-.5)*.30, .035*np.sin(U*9)+(V-.5)*.17, .03*np.cos(U*7+V*3)-.006], 1), 16, [0,.25,.5,.75,1], '#f6a48c', wrap=False, flip=True)
    return ve('khan', [a, b])
@P('cuaws')
def f():      # cánh cửa phòng rửa tay, bản lề mép phải; ô kính tròn, bảng WC. Gốc ở bản lề, đáy
    w, h = 1.22, 1.58; return ve('canh', [nhe('c0', [([box((-w/2,h/2,0), w/2,h/2,.028,.03)], Y('#e88c74','#f8b8a0')), ([box((-w/2,h*.30,.030), w/2-.12,.28,.008,.03)], '#f8ccb8'), ([ring((-w/2,1.18,.032), .185,.026,'z',26)], KEM), ([cyl((-w/2,1.18,.022), (-w/2,1.18,.036), .175, n=24)], '#a8e0ea'), ([ell((-w+.10,.80,.062), .036), ell((-w+.10,.80,-.055), .034)], VANG), ([box((-w/2,.86,.036), .150,.070,.008,.02)], '#fff8ea')], .55), chu('c1', 'WC', .105, .010, (-w/2,.826,.046), CHI)])
@P('congtac')
def f():      # công tắc trọng lực treo tường. nút: hop, can (cần gạt), xanh, do. Gốc ở tâm
    hop_ = ve('hop', [nhe('h0', [([box((0,0,0), .19,.25,.035,.03)], Y('#4a88a6','#9ccad4')), ([box((0,.165,.036), .170,.052,.008,.02)], '#fff8ea'), ([box((0,-.055,.036), .030,.135,.010,.014)], '#35507e'), ([ell((s*.165,k*.225,.034), .012) for s in (-1,1) for k in (-1,1)], VANG)], .55), chu('h1', 'Trọng lực', .064, .008, (0,.148,.046), CHI)])
    can = nhe('can', [([cap((0,-.055,.04), (0,.035,.135), .017)], '#e8eef4'), ([ell((0,.050,.150), .044)], '#ec5a4c')], .6, pivot=(0,-.055,.04))
    d = lambda n, x, c: nhe(n, [([ell((x,-.02,.044), .024,.024,.014)], c)], .6)
    return hop_, can, d('xanh', .105, '#7ce08c'), d('do', -.105, '#f8a45c')
@P('ma')
def f():      # hai cái má Dẻo kéo dài tới tận đuôi tàu, gốc ở mặt, chạy về +x. nút: ma1 ma2
    L = 14.4
    def m(n, y0, z0, k):
        pts = [(L*t, y0+(.030 if t > .01 else 0)*math.sin(t*32+k)*min(1,t*6)-.05*t, z0+.03*math.sin(t*25+k)*min(1,t*6)) for t in np.linspace(0,1,72)]
        rad = lambda t: .070 if t < .012 else .030+.036*math.exp(-t*30)+.008*math.sin(t*60)
        body = [cap(pts[i], pts[i+1], rad(i/71), rad((i+1)/71)) for i in range(71)]; e = pts[-1]
        return nhe(n, [(body+[ell((e[0]+.06,e[1],e[2]), .150,.115,.095)], '#2c2832'), ([ell((e[0]+.10,e[1]+.01,e[2]+.072), .060,.046,.030)], '#f29ab4'), ([ell((e[0]+.03,e[1]+.060,e[2]+.070), .020,.012,.010)], '#8c8698')], .34)
    return m('ma1', .02, .02, 0), m('ma2', -.045, -.10, 2.2)
@P('troisom')
def f():      # nền trời rạng đông ngoài cửa sổ buồng lái, tụt xuống khi tàu bay lên. Gốc giữa đáy; cao 1.95
    a = nhe('nen', [([box((0,.975,0), 5.6,.975,.01,.002)], lambda Q, n: mix(mix('#ffe0b8', '#f8c0c4', ss(Q[:,1], .4, 1.1)), '#a8c4ec', ss(Q[:,1], 1.0, 1.9)))], .6)
    may = nhe('may', [([ell((x+dx*s,y+dy*s,.04), .26*s*r,.15*s*r,.03) for x, y, s in ((-3.6,.95,1.0),(-2.2,1.45,.8),(-1.5,1.05,1.0),(-.3,1.30,1.0),(.6,.95,.9),(2.2,1.4,.9),(-2.7,1.02,.7)) for dx, dy, r in ((-.24,0,.8),(0,.07,1.05),(.25,0,.85),(.05,-.05,1.1))], Y('#f6d4d0','#fffaf2'))], .5)
    return a, may
@P('daycai')
def f():      # dây an toàn của Én: hai dải đai và cái khóa chưa chịu vào nhau. Gốc giữa hai tay
    return nhe('day', [([tube([(s*.030,0,0),(s*.12,-.020,.01),(s*.21,.010,-.03),(s*.27,.10,-.10)], .017) for s in (-1,1)], '#f6b84c'), ([box((-.034,0,.004), .034,.030,.013,.008)], '#6c86a4'), ([box((.040,.004,.004), .026,.020,.010,.006,(0,0,10))], '#e8eef4'), ([ell((-.034,0,.020), .011)], '#f0705c')], .55)
@P('coctra')
def f(): return nhe('coc', [([lathe(curve([(.045,0),(.062,.03),(.066,.11),(.056,.11),(.050,.03),(0,.02)],3), n=20)], Y('#4a9cb0','#a8dce0')), ([ring((.082,.06,0), .030,.009,'z',14)], '#5aa4b8'), ([ell((.02,.20,.0), .052,.046,.050), ell((-.05,.27,.02), .026), ell((.08,.29,-.01), .017)], '#d89458')], .6)
@P('banhbay')
def f(): return nhe('banh', [([ring((0,0,0), .068,.036,'z',24)], '#e8b070'), ([ring((0,0,.012), .068,.032,'z',24)], '#f49ab4'), ([ell((.068*math.cos(a),.068*math.sin(a),.044), .010,.006,.005,(0,0,k*50)) for k, a in enumerate(np.linspace(0,6.283,10)[:-1])], '#fff6d8')], .6)
@P('sachbay')
def f(): return ve('sach', [nhe('s0', [([box((s*.085,0,0), .086,.112,.010,.006,(0,-s*20,0)) for s in (-1,1)], '#4a88a6'), ([box((s*.082,0,.012), .078,.103,.008,.005,(0,-s*20,0)) for s in (-1,1)], '#fffaf0'), ([box((s*.082,.05-.033*k,.024), .050,.0045,.004,.002,(0,-s*20,0)) for s in (-1,1) for k in range(4)], '#a8b4cc')], .5)])
@P('giot')
def f(): return nhe('giot', [([ell((x,y,z), r) for x, y, z, r in ((0,0,0,.055),(.17,.12,.05,.030),(-.15,.16,-.03,.038),(.08,-.17,.02,.026),(-.20,-.10,.04,.024),(.25,-.05,-.04,.034),(-.05,.27,.02,.022))], lambda Q, n: mix('#6cc4ec', '#eefaff', ss(n[:,1]*.6+n[:,2]*.6, .1, 1)))], .6)
@P('vot')
def f():      # bàn tay Dẻo xòe thành cái vợt: vành găng trắng, năm ngón mập, lưới giữa. Gốc ở cổ tay, xòe lên +y
    R = .20; c = (0,.25,0); nx = [cap((x,c[1]-math.sqrt(R*R-x*x),0), (x,c[1]+math.sqrt(R*R-x*x),0), .0055) for x in np.linspace(-.15,.15,6)]+[cap((-math.sqrt(R*R-y*y),c[1]+y,0), (math.sqrt(R*R-y*y),c[1]+y,0), .0055) for y in np.linspace(-.15,.15,6)]
    return nhe('vot', [([ring(c, R, .034, 'z', 30)], Y('#dcdce8','#ffffff')), ([cap((R*math.cos(a),c[1]+R*math.sin(a),0), ((R+.12)*math.cos(a),c[1]+(R+.12)*math.sin(a),0), .040) for a in np.radians((2,48,90,132,178))], Y('#dcdce8','#ffffff')), (nx, '#8cc4d4'), ([cap((0,-.01,0), (0,.06,0), .038)], Y('#dcdce8','#ffffff')), ([ring((0,.0,0), .036,.014,'y',14)], DEN)], .6)
@P('dep')
def f(): return nhe('dep', [([ell((0,.016,0), .062,.018,.112)], Y('#3c9484','#8cd8c0')), ([ell((0,.032,.0), .052,.007,.098)], '#fff0c8'), ([tube([(-.058,.02,.02),(-.040,.066,.035),(0,.080,.040),(.040,.066,.035),(.058,.02,.02)], .017)], '#5cc0a8'), ([extr([(-.028,0),(-.034,.032),(-.014,.018),(0,.040),(.014,.018),(.034,.032),(.028,0)], .012, (0,.090,.045))], VANG)], .6)
@P('dongho')
def f():      # đồng hồ đếm giờ bay: hai chân, màn hình to, số 9 dán sẵn, chỗ số 0 trống. Gốc giữa đáy; tâm số ở y .80
    than = ve('than', [nhe('t0', [([cap((s*.20,.0,.03), (s*.15,.60,0), .026) for s in (-1,1)]+[cap((-.17,.28,.01), (.17,.28,.01), .018)], '#5c7c98'), ([box((0,.82,0), .37,.275,.075,.06)], Y('#f0705c','#f8a890')), ([box((0,.805,.070), .315,.205,.014,.03)], '#c49464'), ([box((0,.805,.080), .300,.190,.012,.03)], '#fff8ea'), ([ell((s*.24,1.14,0), .10,.085,.085,(0,0,-s*25)) for s in (-1,1)]+[cap((0,1.09,0), (0,1.17,0), .020), ell((0,1.19,0), .034)], VANG), (s9(-.115, .83, SH, .034, .092+.022+.027-.02), CHI), *bongma([.115], .83, .106), ([ell((s*.20,.01,.04), .055,.022,.075) for s in (-1,1)], '#4a88a6')], .6), chu('t1', 'phút', .075, .008, (0,.632,.092), '#d8604c')])
    return than
@P('chansau')
def f():      # cái chân sau dài ngoằng. ong: ống đơn vị chạy từ gốc về -x dài 1; giay: chiếc giày cam
    ong = nhe('ong', [([cap((-i/12,0,0), (-(i+1)/12,0,0), .030) for i in range(12)], '#2c2832')], .6); giay = nhe('giay', [([ell((0,.035,.035), .062,.045,.098)], Y('#e86420','#ff9c4c')), ([ell((0,.010,.035), .066,.014,.102)], '#fff2dc'), ([ell((0,.060,-.005), .038,.036,.040)], '#2c2832')], .7)
    return ong, giay
NAM = ['#f29eb6','#f6b84c','#8cb0e8','#58b89c','#f0825c','#b094e4']      # Cốm, Đậu, Én, Vua, Dẻo, Bé Dẻo
def vet1(kieu, x, z, a, k=1.0):      # một dấu chân lún, mũi về +x; a = độ xoay
    ca, sa = math.cos(a), math.sin(a); T = lambda u, v: (x+(u*ca-v*sa)*k, .012, z+(u*sa+v*ca)*k); e = lambda u, v, ru, rv: ell(T(u,v), ru*k, .007, rv*k, (0,-math.degrees(a),0))
    if kieu == 0: return [e(.03,0,.060,.036), e(-.055,0,.036,.030)]
    if kieu == 1: return [e(0,0,.085,.042)]
    if kieu == 2: return [e(-.01,0,.050,.026)]+[e(.055,.030*(j-1),.034,.012) for j in range(3)]
    if kieu == 3: return [e(0,0,.045,.028)]
    if kieu == 4: return [e(.01,0,.090,.034), e(-.075,0,.030,.030)]
    if kieu == 5: return [e(0,0,.062,.030)]
    return [e(-.01,0,.044,.044)]+[e(.050,.036*(j-1)*1.05,.019,.017) for j in range(3)]      # Bé Dư: đệm tròn, ba ngón
@P('vet')
def f():      # bảy hàng vết chân song song trên bụi trăng, mỗi hàng 6 bước, chạy về +x. nút h1..h7; h7 lạ nhất. Gốc giữa
    out = []
    for r in range(7):
        c = NAM[r] if r < 6 else '#5a6cb0'; k = 1.40 if r != 6 else 1.5; pr = []
        for i in range(7 if r in (0,1,2,5) else 9 if r in (3,6) else 5): n = (7 if r in (0,1,2,5) else 9 if r in (3,6) else 5); x = -1.35+2.7*i/(n-1); pr += vet1(r, x, -.60+.20*r+(.042 if i % 2 else -.042), .06*math.sin(i*2.1+r), k)
        out.append(nhe(f'h{r+1}', [([p for p in pr], lambda Q, n, c=c: mix('#6474b4', c, .86 if c != '#5a6cb0' else 1.0))], .42, pivot=(0,0,-.60+.20*r)))
    return out
@P('vetchay')
def f():      # một cặp vết của hàng thứ bảy: dùng nhiều bản. Gốc giữa, mũi về +x
    return nhe('v', [(vet1(6, -.10, -.055, -.05, 1.5)+vet1(6, .12, .055, .08, 1.5), '#5a6cb0')], .45)
@P('tui')
def f():      # túi vải mở miệng, mười hạt đa bày trên miệng túi. nút: than, hat. Gốc giữa đáy
    than = ve('than', [nhe('t0', [([lathe(curve([(.09,0),(.155,.05),(.165,.15),(.120,.235),(.150,.275),(.135,.28),(.105,.24),(0,.215)],3), n=26)], Y('#c8905c','#f0d0a0')), ([ring((0,.232,0), .126,.013,'y',24)], SAN), ([ell((0,.13,.150), .070,.062,.020)], '#fff8ea')], .7), chu('t1', '10', .100, .010, (0,.097,.166), CHI)])
    hat = nhe('hat', [([ell((-.092+.046*i,.275+.034*j+.010*((i+j)%2),.045-.075*j), .025,.030,.025) for i in range(5) for j in range(2)], Y('#6c4438','#c88c64')), ([ell((-.092+.046*i,.300+.034*j+.010*((i+j)%2),.047-.075*j), .011,.007,.011) for i in range(5) for j in range(2)], '#f0d8a8')], .6)
    return than, hat
@P('bang2')
def f():      # bảng nút ở cửa tàu: hai nút to có dán giấy cấm, một nút bé tí xanh. nút: bang, be. Gốc giữa đáy
    b = nhe('bang', [([cap((0,0,0), (0,.30,0), .030), cyl((0,0,0), (0,.03,0), .13, n=18)], '#5c7c98'), ([box((0,.40,.0), .24,.13,.040,.03)], Y('#4a88a6','#9ccad4')), ([ell((x,.415,.045), .058,.058,.034) for x in (-.155,-.015)], '#ec5a4c'), ([box((x,.415,.084), .078,.013,.004,.003,(0,0,s)) for x in (-.155,-.015) for s in (45,-45)], '#fff2dc'), ([ring((.145,.385,.040), .032,.008,'z',16)], VANG)], .6)
    return b, nhe('be', [([ell((.145,.385,.044), .023,.023,.020)], '#7ce0b0')], .7, pivot=(.145,.385,.034))
@P('zzz')
def f():      # ba chữ Z ngáy bay lên. nút z1 z2 z3
    return [chu(f'z{i+1}', 'Z', q, .022, (x,y,0), '#8c7ad4', hi='#c8b8f4', lung=True) for i, (x,y,q) in enumerate(((0,0,.13),(.10,.13,.17),(.23,.30,.22)))]
# ── trang t6: thi nhảy mười mét
@P('moc')
def f():      # tám cọc mốc trên bụi trăng: Xuất phát, 10 m … 70 m, cách nhau 1,15 m; mỗi cọc kèm vạch phấn chạy ra trước. nút m0..m7, gốc ở chân cọc
    CO_ = ['#3f8fa8','#e8806c','#e0a03c','#4f9c94','#d87c9c','#5c86c4','#58a47c','#9078c8']; out = []
    for i in range(8):
        x = 1.15*i; c = CO_[i]; w = .285 if i else .40; y = 1.14
        pr = [([cap((x,0,0), (x,.98,0), .022), ell((x,.012,0), .085,.022,.070)], '#fffaf0'), ([ring((x,.30+.34*k,0), .026,.012,'y',10) for k in range(2)], c), ([box((x,y,0), w,.165,.026,.05)], Y(c, mix(c, '#ffffff', .25))), ([box((x,y,.020), w-.030,.135,.014,.04)], '#fff8ea'), ([ell((x+s*(w-.055),y+.10,.036), .010) for s in (-1,1)], '#ffc84a')]
        pr += [([box((x,.010,.22+.15*k), .026,.006,.050,.004) for k in range(6)], '#fffdf6')]
        t = chu(f'c{i}', f'{i}0 m' if i else 'Xuất phát', .235 if i else .155, .012, (x, y-(.080 if i else .048), .034), CHI, res=1, w_max=(w-.05)*2)
        o = ve(f'm{i}', [nhe('p', pr, .28), t], pivot=(x,0,0)); out.append(o)
    return out
@P('cung')
def f():      # một cú nhảy vẽ bằng bụi sao: vòng cung mười một chấm, dài 1,15 m, cao 0,92. Gốc ở chỗ nhún, chạy về +x
    return nhe('cung', [([ell((1.15*t, .10+.92*math.sin(math.pi*t)**.85, 0), .028+.014*math.sin(math.pi*t)) for t in np.linspace(.035,.965,12)], '#ffe08a'), ([extr(star(.080,.036,5), .020, (1.15*.5, 1.02, .012))], '#ffc84a')], .3)
@P('hothien')
def f():      # hố thiên thạch: vành đất nhô, lòng tối. Gốc giữa, mặt đất
    vanh_ = lathe(curve([(.255,.02),(.275,.13),(.325,.185),(.385,.125),(.455,.030),(.50,-.01)],3), n=34)
    return nhe('ho', [([vanh_], lambda Q, n: mix(mix('#8896c4','#d8dff0', ss(n[:,1]+nz3(Q,6)*.25, -.1, .95)), '#7480b4', ss(.30-np.hypot(Q[:,0],Q[:,2]), .0, .05))), ([cyl((0,.004,0), (0,.030,0), .275, n=26)], '#3c3f6e'), ([ell((.44*math.cos(a),.035+.01*(k%2),.44*math.sin(a)), .026+.012*(k%3),.030+.012*(k%2),.034) for k, a in enumerate(np.linspace(.3,6.0,9))], '#b4bedc')], .55)
@P('datrang')
def f():      # hòn đá Mặt Trăng đội trên đầu Đậu. Gốc ở đáy
    H_ = ((-.05,.13,.135,.034),(.075,.085,.125,.024),(.02,.19,.085,.022),(-.115,.07,.09,.020))
    return nhe('da', [([ell((0,.105,0), .165,.115,.145), ell((.075,.13,-.02), .10,.095,.10), ell((-.08,.10,.03), .095,.085,.09)], lambda Q, n: mix('#8c98c0','#e4e9f6', ss(n[:,1]*.7+n[:,2]*.35+nz3(Q,12)*.25, -.4, .9))), ([ell((x,y,z), r,r,.010) for x, y, z, r in H_], '#7c88b4')], .55)
@P('vayphong')
def f():      # váy Bé Dẻo phồng như cái dù: chuông hồng tám múi, viền kem. Gốc ở eo, phủ xuống
    n = 48; R = lambda V: .055+.27*np.sin(np.minimum(1,V*1.02)*1.5)**.8; Yv = lambda V: .030-.205*V**1.9
    g = lambda U, V: np.stack([R(V)*(1+.035*V*np.cos(U*8*6.2832))*np.cos(U*6.2832), Yv(V)+.012*V*np.cos(U*8*6.2832), R(V)*(1+.035*V*np.cos(U*8*6.2832))*np.sin(U*6.2832)], 1)
    c = lambda Q, nn: mix(mix('#f0688c','#f8a0b8', ss(np.cos(np.arctan2(Q[:,2],Q[:,0])*8), -.5, .8)), '#fff4e8', ss(np.hypot(Q[:,0],Q[:,2]), .300, .312))
    a = grid('v1', g, n, [0,.12,.28,.45,.62,.78,.90,1.0], c, wrap=True); b = grid('v2', lambda U, V: g(U,V)-np.array([0,.006,0]), n, [0,.45,.78,1.0], '#e05c80', wrap=True, flip=True)
    return ve('vay', [a, b])
@P('cup')
def f():      # cúp vàng ngôi sao, giải nhảy xa. Gốc giữa đáy
    return nhe('cup', [([lathe(curve([(.075,0),(.075,.030),(.030,.050),(.022,.085),(.060,.115),(.098,.170),(.108,.235),(.094,.235),(.080,.170),(0,.130)],3), n=26)], Y('#e8a02c','#ffe08c')), ([ring((s*.112,.175,0), .040,.011,'z',16) for s in (-1,1)], '#f0b440'), ([box((0,.014,0), .085,.020,.085,.010)], '#8c5a48'), ([extr(star(.046,.020,5), .012, (0,.178,.100))], '#fffaf0')], .5)
P.run()
