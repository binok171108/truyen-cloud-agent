# đồ vật chương 5: tượng rùa, bình gốm, rổ nan tre, quạt giấy, đèn lồng, cái sàng, hạt khôn, sổ vẽ
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch05/src/_raw/props')
XANH, SU, NAN, NAN2 = '#3a74b0', '#fdf8ec', '#e6c07c', '#b98548'
def nan_(f0=70, f1=22):      # vân đan nan tre: ô so le
    return lambda P, n: mix(NAN, NAN2, ((np.sin(P[:,1]*f0*2) * np.sin(np.arctan2(P[:,2], P[:,0])*f1)) > .05)*.62)
def o_vuong(f=95): return lambda P, n: mix('#f2d08c', '#c89650', ((np.sin(P[:,0]*f)*np.sin(P[:,2]*f)) > 0)*.55)
def tranh():      # đường mòn uốn lên núi đá trắng, cái sàng đầy hạt sáng ở đầu đường
    return [(ell((0,.055,-.004), .235,.235,.010), grad('#fdeccc', '#8ccbe8', -.10, .26)), ([ell((-.115,.055,-.001), .070,.135,.010), ell((-.030,.015,.001), .055,.095,.010), ell((.125,.045,-.001), .070,.125,.010)], lambda P, n: mix('#a8bccf', '#ffffff', ss(nz3(P*np.array([3,.6,3]), 14), -.3, .3))), ([ell((-.115,.175,.006), .034,.018,.006), ell((-.030,.098,.008), .026,.015,.006), ell((.125,.158,.006), .034,.017,.006)], '#6cb45c'), (ell((0,-.140,.000), .236,.120,.010), '#8cc860'),
        ([ell((.045,-.040,.010), .020,.012,.005), ell((.075,-.058,.011), .028,.015,.005), ell((.050,-.080,.012), .036,.018,.005), ell((-.010,-.100,.012), .044,.021,.005)], '#fbe8c0'), (ell((-.030,-.165,.014), .135,.052,.012), '#a86c3c'), (ell((-.030,-.156,.022), .120,.042,.012), '#ffd05c'), ([ell((-.030+dx,-.150+dy,.034), .016,.011,.006,(0,0,q)) for dx, dy, q in ((-.08,0,20),(-.045,.018,-30),(-.03,-.014,10),(.005,.012,40),(.04,-.012,-20),(.055,.014,25),(.085,-.002,-15))], '#fff4b0'),
        ([extr(star(.030,.012), .008, (-.120,-.060,.018)), extr(star(.022,.009), .008, (.135,-.085,.018)), extr(star(.017,.007), .008, (-.070,-.095,.018))], '#ffb43c'), (ball((.040,.205,.002), .034), '#ffd86c')]
trang5(P, 5, tranh)
DA = lambda P, n: mix(mix('#7f9cb4', '#e4eeee', ss(n[:,1]*.6+n[:,2]*.45+nz3(P, 16)*.25, -.5, .8)), '#ffffff', ss(np.abs(nz3(P*np.array([1,1.6,1]), 9)), .0, .035)*-.35+.35)
MAI = lambda P, n: mix('#7fa8a4', '#d4ece0', ss(n[:,1]*.6+n[:,2]*.4+nz3(P, 22)*.2, -.3, .8))
@P('rua')
def f():      # rùa đá, mai ghép ô, đầu ngẩng quay về bên phải
    def o(a, b, r): u, v = math.radians(a), math.radians(b); q = (math.cos(v)*math.sin(u), math.sin(v), math.cos(v)*math.cos(u)); return ell((q[0]*.212,.150+q[1]*.150,q[2]*.172), r,r*.72,r)
    th = sculpt('than', [(ell((0,.155,0), .230,.150,.185), '#4f7688'), ([o(0,90,.066)]+[o(a,48,.064) for a in range(0,360,60)]+[o(a+30,14,.054) for a in range(0,360,45)], MAI), (ell((0,.075,0), .250,.045,.210), DA), ([ell((s*.17,.045,z), .070,.045,.075) for s in (-1,1) for z in (-.12,.14)]+[cap((-.20,.07,-.02), (-.30,.05,-.03), .035,.012)], DA)], .0085, tris_max=2300)
    d = sculpt('dau', [([cap((.17,.12,.09), (.28,.25,.14), .055,.052), ell((.305,.285,.15), .085,.070,.075), ell((.36,.265,.17), .040,.035,.045)], DA), ([ball((.340,.310,.215), .0145), ball((.375,.312,.125), .0145)], '#2f3a4c'), (tube([(.335,.250,.222), (.385,.247,.195), (.398,.252,.155)], .0050), '#5f7f98')], .0070, tris_max=900, pivot=(.18,.13,.09))
    return [th, d]
@P('binh')
def f():      # bình gốm trắng vẽ sóng nước xanh
    K = [(0,0), (.105,0), (.110,.015), (.175,.13), (.190,.23), (.150,.34), (.075,.41), (.068,.455), (.105,.500), (.088,.500), (.050,.450), (0,.430)]; pr = curve(K, 4); q = [(a, b) for a, b in pr if .02 < b < .40 and a > .1]; R = lambda y: float(np.interp(y, [b for _, b in q], [a for a, _ in q]))
    def lan(y0, h, k, ph, r):      # một vòng sóng: đỉnh nhọn, bụng tròn
        pts = []
        for i in range(k*8+1): a = 2*math.pi*i/(k*8); y = y0+h*(1-2*abs(math.sin(a*k/2+ph)))*-.5; pts.append((math.sin(a)*(R(y)+.0015), y, math.cos(a)*(R(y)+.0015)))
        return tube(pts, r)
    vien = [ring((0,y,0), R(y)+.001, .006, n=40) for y in (.075, .335)]
    return sculpt('binh', [(lathe(pr, n=48), lambda P, n: mix(mix('#dfe6ea', SU, ss(n[:,1]*.4+n[:,2]*.5, -.6, .4)), XANH, ((P[:,1] > .490)|(P[:,1] < .018)|((P[:,1] > .385)&(P[:,1] < .410)))*1.0)), ([lan(.125,.040,9,0,.0075), lan(.255,.040,9,0,.0075)]+vien, XANH), ([lan(.190,.040,9,math.pi/2,.0075)], '#6ab0dc'), ([ball((math.sin(a)*(R(.300)+.002), .300, math.cos(a)*(R(.300)+.002)), .0095) for a in np.arange(0, 6.2, .698)], '#6ab0dc')], .0060, tris_max=3600, clay_amp=0, jitter=0)
@P('ro')
def f():      # rổ đan nan tre, trong có mấy quả quýt
    th = lathe([(0,0), (.13,0), (.215,.17), (.225,.205), (.198,.205), (.188,.165), (.115,.028), (0,.028)], n=44)
    return sculpt('ro', [(th, nan_(62, 18)), (ring((0,.208,0), .213, .017, n=36), '#a8743c'), (ring((0,.012,0), .130, .013, n=30), '#a8743c'), ([ball((-.07,.130,.05), .068), ball((.075,.128,.045), .070), ball((.0,.125,-.075), .070), ball((.0,.185,.01), .066)], lambda P, n: mix('#f0843c', '#ffb85c', ss(n[:,1], -.3, .9))), ([ell((.02,.252,.01), .034,.006,.016,(0,25,12)), ell((.09,.200,.05), .030,.006,.015,(0,-30,-14))], '#4f9c54')], .0070, tris_max=2600, clay_amp=.0006, jitter=.01)
@P('quat')
def f():      # quạt giấy trên giá gỗ; 'xoe' co ngang = quạt khép hờ
    N = 15; A0, A1 = 18, 162; R0, R1 = .13, .36
    gia = sculpt('gia', [(box((0,.022,0), .13,.022,.075,.010), '#8a5c4c'), ([cap((s*.045,.03,.0), (s*.012,.105,.0), .011) for s in (-1,1)], '#8a5c4c')], .0060, tris_max=500)
    V, sec = [], []
    for i in range(N-1):
        a0, a1 = (math.radians(A0+(A1-A0)*q/(N-1)) for q in (i, i+1)); z0, z1 = (.010, -.010) if i % 2 else (-.010, .010)
        sec.append(extr([(math.cos(a)*r, math.sin(a)*r) for r, a in ((R0,a0), (R1,a0), (R1,a1), (R0,a1))], .009, (0,.10,.004*(1 if i % 2 else -1))))
    def giay(P, n):
        r = np.hypot(P[:,0], P[:,1]-.10); a = np.degrees(np.arctan2(P[:,1]-.10, P[:,0])); k = np.floor((a-A0)/(A1-A0)*(N-1)); c = mix('#fff4e0', '#f6dcc0', (k % 2)*.7); c = mix(c, '#e8604c', ((r > .335)|(r < .150))*1.0)
        for (cx, cy, rr) in ((-.09,.33,.034), (-.02,.375,.040), (.06,.345,.032)): c = mix(c, '#f0709c', (np.hypot(P[:,0]-cx, P[:,1]-cy) < rr)*1.0); c = mix(c, '#ffd45c', (np.hypot(P[:,0]-cx, P[:,1]-cy) < rr*.34)*1.0)
        return mix(c, '#4f9c64', (np.abs(P[:,1]-.27-.22*P[:,0]) < .006)*(np.abs(P[:,0]) < .13)*1.0)
    x = sculpt('xoe', [(sec, giay), ([cap((0,.10,-.014), (math.cos(math.radians(a))*.345, .10+math.sin(math.radians(a))*.345, -.014), .0065,.0055) for a in np.linspace(A0, A1, 9)]+[cap((0,.10,.012), (math.cos(math.radians(a))*.15, .10+math.sin(math.radians(a))*.15, .010), .0065) for a in np.linspace(A0, A1, 9)]+[cap((0,.10,.006), (math.cos(math.radians(a))*R1, .10+math.sin(math.radians(a))*R1, .006), .010) for a in (A0, A1)], '#b07848'), (ball((0,.10,.018), .015), '#ffd45c')], .0060, tris_max=2600, clay_amp=0, jitter=0, pivot=(0,.10,0))
    return [gia, x]
@P('denlong')
def f():      # đèn lồng lụa treo; gốc ở móc treo
    than = curve([(.055,-.52), (.135,-.47), (.185,-.36), (.150,-.24), (.060,-.17)], 4)
    lua = lambda P, n: mix(mix('#d83c34', '#ff7a54', ss(n[:,2]*.6+n[:,1]*.3, -.3, .9)), '#ffd070', (np.abs(np.sin(np.arctan2(P[:,2], P[:,0])*6)) < .10)*.8)
    return sculpt('den', [(cap((0,0,0), (0,-.15,0), .006), '#8a5c4c'), (ring((0,-.004,0), .016, .006, axis='z', n=12), '#c08a4c'), (lathe([(0,-.52)]+than+[(0,-.17)], n=36), lua), ([cyl((0,-.175,0), (0,-.140,0), .066, .050), cyl((0,-.545,0), (0,-.510,0), .050, .064)], '#c8883c'), (cap((0,-.54,0), (0,-.62,0), .010), '#ffd45c'), ([cap((math.cos(a)*.012,-.62,math.sin(a)*.012), (math.cos(a)*.022,-.74,math.sin(a)*.022), .007,.005) for a in np.arange(0, 6.2, 1.05)], '#f0a83c')], .0070, tris_max=1900, pivot=(0,0,0))
def hot(c, s, a): return cap((c[0]-math.cos(a)*.6*s, c[1], c[2]-math.sin(a)*.6*s), (c[0]+math.cos(a)*.6*s, c[1]+.004, c[2]+math.sin(a)*.6*s), .50*s, .42*s)
@P('sang')
def f():      # sàng tre tròn; 'day' = lớp hạt khôn đầy ắp, lớn dần
    s = sculpt('vanh', [(cyl((0,.012,0), (0,.026,0), .315, .325, n=44), o_vuong(88)), (ring((0,.040,0), .325, .022, n=44), lambda P, n: mix('#c08a48', '#e8bc78', ss(np.sin(np.arctan2(P[:,2], P[:,0])*28), -.2, .4))), (ring((0,.066,0), .322, .010, n=44), '#a8743c')], .0075, tris_max=2300, clay_amp=.0004, jitter=.01)
    r = np.random.default_rng(3); H = []
    for i in range(74): d = .285*math.sqrt((i+.4)/74); a = i*2.4; H.append(hot((math.cos(a)*d, .048+.055*(1-(d/.29)**2)+r.uniform(-.004,.006), math.sin(a)*d), .036, r.uniform(0, 3.1)))
    day = sculpt('day', [(ell((0,.030,0), .285,.062,.285), '#f0a83c'), (H[::2], lambda P, n: mix('#f6b83c', '#fff0a0', ss(n[:,1], -.1, .9))), (H[1::2], lambda P, n: mix('#ffcc50', '#fffac8', ss(n[:,1], -.1, .9)))], .0085, tris_max=3000, clay_amp=0, pivot=(0,.028,0))
    return [s, day]
def hatkhon(col0, col1):      # hạt khôn: hạt vàng to có mầm sao nhỏ
    return sculpt('hk', [(ell((0,.055,0), .040,.055,.036), lambda P, n: mix(col0, col1, ss(n[:,1]*.5+n[:,2]*.5, -.3, .8))), (extr(star(.024,.011), .012, (0,.060,.036)), '#fffbe0'), (cap((0,.105,0), (.008,.128,0), .006,.004), '#6fb85c')], .0050, tris_max=520, clay_amp=0)
@P('hk')
def f(): return hatkhon('#f0a42c', '#ffe07a')
def ve(k):      # năm hình vẽ trên hai trang sổ (mặt giấy quay ra +z)
    V = {1: (-.115,.070), 2: (-.115,-.060), 3: (.070,.085), 4: (.160,-.010), 5: (.075,-.080)}[k]; x, y = V; z = .021; T = .0034
    if k == 1: L = [([ell((x,y-.008,z), .030,.034,.004), box((x,y+.036,z), .012,.012,.003,.002), box((x,y+.048,z), .019,.004,.003,.002)], '#7fb0dc'), (tube([(x-.024+.008*i, y-.008+(.006 if i % 2 else -.004), z+.005) for i in range(7)], .0026), '#2f5f9c')]
    elif k == 2: L = [(ell((x,y,z), .046,.030,.004), '#8cb8a4'), ([ball((x+.052,y+.014,z), .014)]+[ell((x+s*.030,y-.027,z), .013,.010,.004) for s in (-1,1)], '#6a9c88'), (tube([(x-.03,y+.004,z+.005), (x,y+.020,z+.005), (x+.03,y+.004,z+.005)], T), '#4a7868')]
    elif k == 3: L = [(extr([(x-.040,y+.024), (x+.040,y+.024), (x+.026,y-.028), (x-.026,y-.028)], .006, (0,0,z)), '#e8b468'), ([tube([(x-.034,y+.010-.014*i,z+.005), (x+.034,y+.010-.014*i,z+.005)], .0024) for i in range(3)]+[tube([(x-.024+.016*i,y+.022,z+.005), (x-.018+.012*i,y-.026,z+.005)], .0024) for i in range(4)], '#a06c30')]
    elif k == 4: L = [(extr([(x+math.cos(math.radians(a))*.046, y-.022+math.sin(math.radians(a))*.052) for a in range(10, 171, 16)]+[(x-.012,y-.012), (x+.012,y-.012)], .006, (0,0,z)), '#f49ab4'), ([cap((x,y-.028,z+.004), (x+math.cos(math.radians(a))*.044, y-.022+math.sin(math.radians(a))*.050, z+.004), .0022) for a in (15, 52, 90, 128, 165)], '#b05070')]
    else: L = [(ell((x,y,z), .032,.030,.004), '#ec6450'), ([box((x,y+.032,z), .013,.004,.003,.002), box((x,y-.032,z), .013,.004,.003,.002), cap((x,y-.036,z), (x,y-.052,z), .003)], '#e0a03c'), ([tube([(x+s*.012,y+.027,z+.005), (x+s*.017,y,z+.005), (x+s*.012,y-.027,z+.005)], .0022) for s in (-1,1)], '#ffd880')]
    return sculpt(f've{k}', L, .0038, tris_max=420, clay_amp=0, jitter=0, pivot=(x,y,z))
@P('sove')
def f():      # sổ nhỏ của Mây, mở đứng, trang giấy quay ra trước, bút chì ở gáy
    b = sculpt('bia', [(box((0,0,0), .235,.150,.008,.006), '#3f8fa8'), ([box((s*.114,0,.012), .108,.138,.006,.005) for s in (-1,1)], '#fffcf0'), ([ring((0,-.11+.044*i,.014), .012, .0032, axis='y', n=12) for i in range(6)], '#8a94a8')], .0055, tris_max=1200, clay_amp=.0002)
    but = sculpt('but', [(cap((.245,-.10,.012), (.245,.09,.012), .0095), '#f2a83c'), (cap((.245,-.10,.012), (.245,-.130,.012), .0095,.0018), '#ffe2b8'), (ball((.245,.096,.012), .0105), '#f08a94')], .0045, tris_max=300)
    return [b, but]+[ve(k) for k in range(1, 6)]
@P('dathuong')
def f(): return sculpt('da', [([ell((0,.07,0), .13,.085,.10), ell((.06,.05,.04), .08,.06,.07)], lambda P, n: mix('#8f9cac', '#d4d8d8', ss(n[:,1]+nz3(P, 18)*.4, -.4, .8)))], .0075, tris_max=420, clay_amp=.003)
P.run()
