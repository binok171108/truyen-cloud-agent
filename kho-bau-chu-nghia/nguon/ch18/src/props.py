# đồ vật chương 18: chum gạo có ô cửa nhìn vào, hạt gạo, lịch năm ngày, thẻ từ, bảng ba mươi sao
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch18/src/_raw/props')
GAO = lambda P, n: mix('#fff9e8', '#ecd6a0', ss(nz3(P, 40, 3), .05, .5)*.8)
def hatgao(c, s=1.0, rot=(0,0,0)): return ell(c, .062*s, .028*s, .024*s, rot)
def tranh():      # chú kiến tha hạt gạo về chum
    r = np.random.default_rng(5)
    return [(ell((0,.055,-.004), .235,.235,.010), grad('#fff0cc', '#94d4ea', -.10, .22)), (ell((0,-.150,-.002), .238,.100,.010), '#f0d494'), ([ell((.13,.215,.004), .050,.018,.008), ell((-.13,.195,.004), .040,.016,.008)], '#ffffff'),
        ([ell((.105,-.02,.012), .080,.098,.026), ell((.105,.070,.014), .052,.022,.022)], grad('#a85c40', '#e8a078', -.12, .10)), (ell((.105,.088,.020), .046,.026,.020), '#fff6dc'), (box((.105,.030,.036), .070,.010,.005,.004), '#3f8a94'),
        ([ell((-.145,-.075,.016), .034,.028,.018), ball((-.105,-.066,.018), .020), ball((-.072,-.050,.020), .026)], '#c9573a'), ([cap((-.145+.03*k,-.085,.018), (-.155+.036*k,-.128,.020), .005) for k in range(3)]+[cap((-.066,-.030,.022), (-.050,.004,.024), .0035), cap((-.080,-.030,.022), (-.088,.006,.024), .0035)], '#8f3328'),
        (ell((-.105,-.014,.026), .046,.021,.016,(0,0,8)), '#fffaf0'), (ball((-.062,-.046,.044), .0055), '#33283c'), ([ell((-.02+.045*k,-.160+.012*(k%2),.012), .015,.007,.006,(0,0,30*k)) for k in range(4)], '#fffaf0')]
trang5(P, 18, tranh)
@P('chumgao')
def f():      # chum sành cao .60; cửa sổ ở mặt trước cho thấy gạo; gốc ở đáy
    prof = curve([(0,0), (.165,0), (.225,.05), (.262,.14), (.268,.27), (.255,.40), (.205,.50), (.185,.54), (.212,.575), (.205,.60), (.170,.595), (.158,.54), (.205,.44), (.215,.30), (.12,.20), (0,.19)], 3)
    def c(P, n): q = mix(mix('#a85c40', '#e4a27c', ss(n[:,0]*-.4+n[:,1]*.45+n[:,2]*.5, -.3, .9)), '#7c4636', ss(np.hypot(P[:,0], P[:,2]), .20, .16)*ss(P[:,1], .30, .5)*.6); y = P[:,1]; q = np.where((np.abs(y-.470) < .020)[:,None], hexrgb('#3f8a94'), q); return np.where(((np.abs(y-.045) < .014) | (np.abs(y-.585) < .016))[:,None], hexrgb('#c8805c'), q)
    vo = sculpt('vo', [(lathe(prof, n=48), c)], .0100, tris_max=2300, clay_amp=.0012)
    Z = .262; rr = [(.085*sx, .27+.145*sy) for sx, sy in ((-1,-1),(1,-1),(1,1),(-1,1))]
    L = []
    for (cx, cy, a) in ((.060,.390,0), (-.060,.390,90), (-.060,.150,180), (.060,.150,270)): L += [(cx+.030*math.cos(math.radians(a+t)), cy+.030*math.sin(math.radians(a+t)), Z+.018) for t in (0,30,60,90)]
    cua = sculpt('cua', [(box((0,.27,Z-.004), .086,.146,.016,.012), grad('#6a4238', '#3c2830', .16, .40)), (tube(L+[L[0]], .0125), metal('#e0b050', '#fff0b4', '#b07c34'))], .0062, tris_max=1100, clay_amp=0)
    r = np.random.default_rng(2); hs = [ell((r.uniform(-.064,.064), .134+.0105*k, Z+.018), .0155,.0072,.0060, (0,0,r.uniform(-60,60))) for k in range(26)]
    gao = sculpt('gao', [(box((0,.27,Z+.011), .074,.140,.007,.006), '#f4e4b8'), (hs, '#fffaf0')], .0052, tris_max=1100, pivot=(0,.128,Z), clay_amp=0)
    top = [ell((r.uniform(-.12,.12), .625+r.uniform(-.004,.03), r.uniform(-.02,.13)), .022,.010,.009, (r.uniform(-20,20),r.uniform(0,180),r.uniform(-25,25))) for _ in range(26)]
    ng = sculpt('ngon', [(ell((0,.575,0), .172,.105,.172), GAO), (top, '#fffdf4')], .0088, tris_max=1100, pivot=(0,.55,0), clay_amp=.0008)
    sang = sculpt('sang', [(ell((0,.185,Z+.024), .064,.052,.006), '#ffe680')], .0050, tris_max=260, pivot=(0,.185,Z+.024), clay_amp=0)
    return [vo, cua, gao, ng, sang]
@P('gaot')
def f(): return sculpt('gaot', [([hatgao((0,0,0)), ell((.044,.002,0), .024,.017,.015)], lambda P, n: mix(mix('#fffdf2', '#f2e2b4', ss(n[:,1], .4, -.7)), '#e8c886', ss(P[:,0], .048, .064)*.8))], .0045, tris_max=420, clay_amp=0)
@P('dongao')
def f():      # nhúm gạo nhỏ trên lá
    r = np.random.default_rng(8); return sculpt('dongao', [([ell((r.uniform(-.075,.075), .010+.012*(k%3), r.uniform(-.035,.035)), .022,.010,.009, (0,r.uniform(0,180),r.uniform(-15,15))) for k in range(17)], '#fff6dc')], .0048, tris_max=800, clay_amp=0)
@P('kho')
def f():      # nhúm gạo bên cửa tổ
    r = np.random.default_rng(3); return [sculpt(f'k{q+1}', [([ell((dx+r.uniform(-.02,.02), .018+.022*(j == 2), r.uniform(-.018,.018)), .040,.018,.016, (0,r.uniform(-60,60),r.uniform(-8,8))) for j, dx in enumerate((-.035,.035,0))], '#fff6dc')], .0050, tris_max=420, clay_amp=0) for q in range(1)]
@P('lich')
def f():      # thanh gỗ năm ngày: năm đĩa vỏ sò, năm mặt trời có 1 đến 5 chấm
    S = .245; X = [(k-2)*S for k in range(5)]; parts = [(box((0,.011,0), .625,.011,.090,.008), wood('#dca878', '#a87452', 40))]
    parts.append(([ell((x,.026,.030), .092,.010,.050) for x in X], '#4f9ab0')); parts.append(([ring((x,.030,.030), .078, .006) for x in []] or [box((0,.024,-.080), .62,.006,.006,.003)], '#3f8a94'))
    parts.append(([cap((x,.02,-.060), (x,.10,-.060), .007) for x in X], '#a87452')); C = ['#ffd45c', '#ffb84c', '#ff9c5c', '#ffd45c', '#ffb84c']
    for k, x in enumerate(X): parts.append((extr(star(.062,.047,12), .016, (x,.150,-.060)), '#ffae34')); parts.append((cyl((x,.150,-.058), (x,.150,-.046), .045), '#fff0b0'))
    D = {1: [(0,0)], 2: [(-1,0),(1,0)], 3: [(-1,-.7),(1,-.7),(0,.9)], 4: [(-1,-1),(1,-1),(-1,1),(1,1)], 5: [(-1,-1),(1,-1),(-1,1),(1,1),(0,0)]}
    parts.append(([ball((x+a*.0175,.150+b*.0175,-.044),   .0078) for k, x in enumerate(X) for a, b in D[k+1]], '#35507c'))
    return sculpt('lich', parts, .0058, tris_max=3000, clay_amp=.0003)
HINH = dict(tua=('#5a9cd0', lambda: [(extr(star(.036,.016), .008, (0,.0,.007)), '#ffd45c')]), tub=('#e87a64', lambda: [([ell((-.006,0,.008), .034,.020,.006), extr([(.022,0),(.046,.020),(.046,-.020)], .008, (0,0,.008))], '#fff2dc'), (ball((-.022,.005,.013), .004), '#35507c')]), tuc=('#58a868', lambda: [(ell((0,.012,.008), .034,.024,.006), '#d8f090'), (cap((0,-.040,.008), (0,-.004,.008), .005), '#fff2dc')]), tud=('#f2b04c', lambda: [(box((0,-.012,.008), .024,.020,.004,.003), '#fff6e0'), (extr([(-.036,.006),(.036,.006),(0,.040)], .009, (0,0,.008)), '#d8584c')]), tue=('#9a7cc4', lambda: [([ell((-.014,.008,.008), .018,.018,.006), ell((.014,.008,.008), .018,.018,.006), extr([(-.029,.0),(.029,.0),(0,-.036)], .010, (0,0,.008))], '#ffb8c8')]))
for ten, (mau, ve) in HINH.items():
    @P(ten)
    def f(ten=ten, mau=mau, ve=ve): return sculpt(ten, [(box((0,0,0), .062,.080,.006,.005), '#fffdf4'), (box((0,0,.003), .053,.071,.004,.004), mau)]+ve(), .0042, tris_max=520, clay_amp=0)
@P('chongthe')
def f():      # chồng thẻ từ cao ngất, hơi nghiêng
    r = np.random.default_rng(6); C = ['#5a9cd0', '#e87a64', '#58a868', '#f2b04c', '#9a7cc4', '#3f8a94']; n = 17
    return sculpt('chong', [([box((.030*math.sin(k*.42)+r.uniform(-.006,.006), .009+.0175*k, r.uniform(-.005,.005)), .078,.0060,.060,.003,(0,r.uniform(-9,9),0)) for k in range(j, n, 6)], c) for j, c in enumerate(C)]+[([box((.030*math.sin(k*.42), .0180+.0175*k, 0), .070,.0032,.054,.001) for k in range(n-1)], '#fffdf4')], .0052, tris_max=2000, clay_amp=0)
@P('votu')
def f():      # quyển vở mở, chữ rối
    r = np.random.default_rng(4); return [sculpt('bia', [(box((0,.010,0), .160,.010,.110,.006), '#e87a64'), ([box((s*.077,.022,0), .074,.007,.102,.005) for s in (-1,1)], '#fffdf4')], .0045, tris_max=700, clay_amp=0), sculpt('roi', [(tube([(sx*.077+.052*math.sin(k*1.9+s_)*(.5+.5*r.random()), .031, -.005+.070*math.cos(k*1.3+s_)*(.4+.6*r.random())) for k in range(24)], .0026), c) for sx, s_, c in ((-1,0,'#5a78a8'),(1,2,'#8a94a8'))], .0036, tris_max=1100, clay_amp=0)]
@P('thekt')
def f():      # thẻ từ của ngày hôm nay
    k = sculpt('the', [(box((0,0,0), .185,.082,.008,.008), '#f2963c'), (box((0,0,.005), .172,.069,.007,.006), '#fffdf4')], .0055, tris_max=420, clay_amp=0); return [k, chu('chu', 'kiên trì', .098, .010, (0,-.030,.013), '#35507c', w_max=.31)]
@P('bang')
def f():      # bảng gỗ chân đứng: ô 'hôm nay' phía trên, 30 chỗ dán sao (5 hàng 6)
    W_, Y0 = .52, .40; X = [(i-2.5)*.150 for i in range(6)]; Y = [.86-.103*j for j in range(5)]
    nen = sculpt('nen', [([cap((s*.42,0,.05), (s*.38,1.25,-.03), .022) for s in (-1,1)]+[cap((0,0,-.13), (0,1.1,-.045), .018)], '#a87452'), (box((0,.79,0), .53,.42,.018,.014), wood('#d8a470', '#a87452', 40)), (box((0,.79,.008), .495,.385,.016,.008), '#8cc8cc'), (box((0,1.065,.018), .205,.096,.012,.010), '#fff2d0'), (box((0,1.065,.024), .188,.079,.010,.008), '#ffd9b0'), ([box((s*.235,1.065,.020), .010,.05,.012,.004) for s in (-1,1)], '#f2b84c')], .0085, tris_max=3000, clay_amp=.0004)
    st = lambda x, y: extr(star(.047,.022), .014, (x,y,.036)); g = metal('#ffc83c', '#fff2a0', '#f09a2c')
    cho = sculpt('cho', [([cyl((x,y,.018), (x,y,.031), .037, n=16) for x in X for y in Y], '#fff6e0')], .0060, tris_max=1500, clay_amp=0)
    return [nen, cho, sculpt('sao1', [(st(X[0], Y[0]), g)], .0052, tris_max=160, pivot=(X[0],Y[0],.036), clay_amp=0)]+[sculpt(f'r{j+1}', [([st(x, Y[j]) for x in X[1 if j == 0 else 0:]], g)], .0052, tris_max=640, pivot=(0,Y[j],.036), clay_amp=0) for j in range(5)]
P.run()
