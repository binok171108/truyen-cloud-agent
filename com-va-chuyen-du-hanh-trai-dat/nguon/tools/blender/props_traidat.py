"""đồ chung của truyện Du Hành Trái Đất:  bpy311 props_traidat.py [-- mtg,bong]  -> /tmp/tdraw, rồi nén vào shared/models/props (tools/do-chung.sh)"""
import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/tmp/tdraw')
BLUE = lambda P, n: mix(mix('#2f6f9c', '#5a9cd0', ss(n[:,1]+n[:,2]*.35, -.6, .5)), '#a4d4ee', ss(n[:,1]*.8+n[:,2]*.4, .55, 1.05)*.8)
BRASS = metal('#e8b04a', '#fff0b8', '#a8703c'); CR = '#fffaf0'; RED = lambda P, n: mix('#c8483c', '#f08a72', ss(n[:,1]*.7+n[:,2]*.5, -.4, .9))
@P('mtg')
def f():      # cỗ máy thời gian: đĩa bay xanh lam, hai ghế đỏ, đồng hồ tròn quay ra trước. Đường kính 2,1 m, gốc ở mặt đất. Nút: than, vanh (vành đèn), kim (kim đồng hồ, xoay quanh z), mam (mâm sáng dưới bụng), sao (ăng ten)
    than = sculpt('than', [(lathe(curve([(0,.20), (.42,.22), (.80,.34), (1.03,.50), (1.04,.56), (.92,.64), (.74,.67), (0,.66)], 4), n=44), BLUE),
        (ring((0,.665,0), .74, .030, n=40), BRASS), (cyl((0,.655,0), (0,.690,0), .72, .72), lambda P, n: mix('#e8dcc4', CR, ss(n[:,1], .2, .9))),
        ([box((s*.27,.800,-.02), .185,.050,.165,.045) for s in (-1,1)]+[box((s*.27,1.030,-.185), .180,.205,.048,.046,(-9,0,0)) for s in (-1,1)], RED),
        ([ball((s*.27+t*.115,1.255,-.215), .030) for s in (-1,1) for t in (-1,1)], BRASS),
        ([cap((s*.27+a*.205,.86,.09), (s*.27+a*.205,.86,-.10), .024) for s in (-1,1) for a in (-1,1)], BRASS),
        ([box((0,.80,.40), .215,.115,.075,.040,(-24,0,0))], lambda P, n: mix('#3a6e92', '#7cb8dc', ss(n[:,1]+n[:,2]*.5, -.2, 1))), ([ball((x,.885,.425), .026) for x in (-.13,.13)], '#ffd45c'), (ball((0,.900,.415), .034), '#f0826c'),
        ([cap((math.cos(a)*.55,.30,math.sin(a)*.55), (math.cos(a)*.74,.03,math.sin(a)*.74), .040,.032) for a in (math.radians(35), math.radians(145), math.radians(270))], '#5c7c98'), ([ell((math.cos(a)*.76,.028,math.sin(a)*.76), .105,.030,.105) for a in (math.radians(35), math.radians(145), math.radians(270))], BRASS)], .0150, tris_max=4600, clay_amp=.0006)
    mat = sculpt('mat', [(cyl((0,.475,.955), (0,.505,1.075), .215,.215, n=40), BRASS), (cyl((0,.500,1.055), (0,.508,1.092), .180,.180, n=40), CR), ([ball((math.sin(a)*.140,.506+math.cos(a)*.138,1.092-math.cos(a)*.034), .0125 if k % 3 else .020) for k, a in enumerate(np.arange(12)*math.pi/6)], '#3c5c8c')], .0066, tris_max=1100, clay_amp=0)
    kim = sculpt('kim', [([cap((0,.507,1.104), (0,.606,1.080), .0100,.0045), cap((0,.507,1.104), (0,.470,1.113), .0085,.0085)], '#e8604c'), (ball((0,.507,1.108), .020), BRASS)], .0050, tris_max=300, clay_amp=0, pivot=(0,.507,1.104))
    vanh = sculpt('vanh', [([ell((math.sin(a)*1.035,.530,math.cos(a)*1.035), .050,.036,.050) for a in np.arange(14)*2*math.pi/14+.2244], lambda P, n: mix('#ffd86a', '#fff6cc', ss(n[:,1], -.4, .8)))], .0110, tris_max=900, clay_amp=0)
    mam = sculpt('mam', [(lathe([(0,.150), (.36,.165), (.40,.205), (0,.215)], n=32), '#bff0ff')], .0130, tris_max=320, clay_amp=0)
    sao = sculpt('sao', [(tube(curve([(-.50,.66,-.36), (-.58,.98,-.40), (-.52,1.22,-.40)], 5), .014), BRASS), (extr(star(.085,.040), .030, (-.52,1.27,-.40)), '#ffd84a')], .0085, tris_max=420, clay_amp=0)
    return [than, mat, kim, vanh, mam, sao]
def dome(name, a0, a1, k=1.0):     # nửa vỏ sau, nhìn từ phía trước thấy mặt trong; bán kính 1, tâm ở (0,.92,0)
    def f(u, v): x = np.sin(v)*np.cos(u); y = np.cos(v); z = -np.sin(v)*np.sin(u); return np.stack([x*k, .92+y*k, z*k], 1)
    return grid(name, f, np.linspace(a0, a1, 25), np.linspace(.02, math.pi*.90, 17), '#d8f4ff', flip=True, wrap=False)
@P('bong')
def f():      # bong bóng bảo vệ, bán kính 1 m quanh (0; .92; 0): phủ vỏ mờ ở SAU lưng các bạn, chỉ viền và vệt sáng ở phía trước nên không làm mờ mặt. Đặt cỡ bằng scale hoặc ['size','bong',[rộng, cao, sâu]]
    lung = dome('glassLung', .02, math.pi-.02)
    vien = sculpt('glassyVien', [(ring((0,.92,0), 1.0, .010, axis='z', n=72), '#f4fdff')], .0100, tris_max=1100, clay_amp=0, it=0)
    A = lambda r, a: (r*math.cos(math.radians(a)), .92+r*math.sin(math.radians(a)), .02)
    vet = sculpt('glassyVet', [([cap(A(.93,a), A(.93,a+6), q, q2) for a, q, q2 in [(112+6*k, .008+.017*math.sin(math.pi*k/8), .008+.017*math.sin(math.pi*(k+1)/8)) for k in range(8)]]+[ball(A(.93,170), .020)]+[cap(A(.945,a), A(.945,a+6), q, q2) for a, q, q2 in [(-52+6*k, .005+.010*math.sin(math.pi*k/6), .005+.010*math.sin(math.pi*(k+1)/6)) for k in range(6)]], '#ffffff')], .0090, tris_max=700, clay_amp=0, it=1)
    return [lung, vien, vet]
@P('vo')
def f():      # quyển vở mở của Tí, chữ hiện dần: dong1..3
    bia = sculpt('bia', [(box((0,.010,0), .200,.010,.135,.006), '#5a9e78'), ([box((s*.097,.024,0), .094,.008,.126,.006) for s in (-1,1)], '#fffdf4'), ([box((s*.097,.0325,-.090+.036*k), .078,.0012,.0022,.001) for s in (-1,1) for k in range(6)], '#a8c4e0')], .0045, tris_max=1500, clay_amp=.0002)
    r = np.random.default_rng(4); L = []
    for k in range(3):
        z = -.080+.036*k; pts = [(.030+.0088*i, .0345, z+(-.008 if i % 2 else .006)*r.uniform(.6,1.1)) for i in range(14)]; L.append(sculpt(f'dong{k+1}', [(tube(pts, .0026), '#35507c')], .0032, tris_max=420, clay_amp=0, pivot=(.030,.0345,z)))
    cu = sculpt('cu', [(tube([(-.165+.0105*i, .0345, -.080+.036*j+(-.007 if i % 2 else .006)*r.uniform(.6,1.1)) for i in range(13-2*(j%2))], .0026), '#35507c') for j in range(4)], .0034, tris_max=900, clay_amp=0)
    return [bia, cu]+L
@P('but')
def f(): return sculpt('but', [(cap((0,.030,0), (0,.200,0), .0105, .0105), '#f2a83c'), (cap((0,.004,0), (0,.030,0), .0022, .0100), '#ffe2b8'), (ball((0,.206,0), .0120), '#f08a94')], .0040, tris_max=420)
@P('cong')
def f():      # cánh cổng thời gian: vòng sáng xanh có màng xoáy, tâm ở (0; 1,05; 0), bán kính 1. Nút: vong, glassyMang (xoay quanh z), hat
    C = 1.05; q = lambda r, a, z=0: (r*math.cos(a), C+r*math.sin(a), z)
    vong = sculpt('vong', [(ring((0,C,0), 1.0, .060, axis='z', n=56), lambda P, n: mix('#3f9ed0', '#c8f4ff', ss(n[:,2]*.6+n[:,1]*.6, -.5, .9))), (ring((0,C,.03), .90, .022, axis='z', n=48), '#eafcff')], .0200, tris_max=1500, clay_amp=0)
    mang = sculpt('glassyMang', [([tube([q(.12+.74*t, a0+4.4*t) for t in np.linspace(0,1,13)], .030, .062) for a0 in np.arange(5)*2*math.pi/5], '#8fe0ff'), (ball((0,C,0), .13), '#f4ffff')], .0200, tris_max=1700, clay_amp=0, pivot=(0,C,0))
    hat = sculpt('hat', [([extr(star(.075,.034), .024, q(1.0, a, .055)) for a in np.arange(8)*math.pi/4+.2], '#fff2a8')], .0085, tris_max=700, clay_amp=0)
    return [vong, mang, hat]
HANG, COT, DY = 6, 5, .150      # bản đồ hành trình: 30 ô, 6 hàng 5 cột, đi hình rắn từ trên xuống
def oBD(n): r, c = (n-1)//COT, (n-1) % COT; c = c if r % 2 == 0 else COT-1-c; return (-.52+.26*c, 1.03-DY*r, .030)
MAUO = ['#e8604c', '#f2b84c', '#5aa86c', '#4a88a6', '#a98ad6']
@P('bando')
def f():      # tấm bản đồ da treo thẳng, rộng 1,5 cao 1,1 (y từ 0,1). Nút: giay, h1..h6 (đủ cả hàng), e1..e4 (từng ô lẻ của hàng đầu, dời xuống bằng move)
    r = np.random.default_rng(3); path = [oBD(k) for k in range(1,31)]
    giay = sculpt('giay', [(box((0,.655,0), .745,.500,.012,.010), lambda P, n: mix('#f2dcae', '#fdf2d4', ss(nz3(P,3.2)+n[:,2]*.3, -.3, .7))), ([cap((-.78,y,0), (.78,y,0), .034) for y in (.135,1.175)], wood('#b8845c','#8e6656',30)), ([ball((s*.80,y,0), .046) for s in (-1,1) for y in (.135,1.175)], '#e8604c'),
        ([cap(a, b, .0085) for a, b in zip(path, path[1:])], '#c8a070'), ([cyl((x,y,.010), (x,y,.026), .036,.036, n=16) for x, y, _ in path], '#e2c690')], .0085, tris_max=5200, clay_amp=.0004)
    o = lambda ks: [(cyl((oBD(k)[0],oBD(k)[1],.020), (oBD(k)[0],oBD(k)[1],.040), .040,.034, n=18), MAUO[(k-1)%5]) for k in ks]
    return [giay]+[sculpt(f'h{i+1}', o(range(i*5+1,i*5+6)), .0062, tris_max=520, clay_amp=0) for i in range(6)]+[sculpt(f'e{k}', o([k]), .0055, tris_max=130, clay_amp=0) for k in range(1,5)]
P.run()
