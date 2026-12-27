# đồ vật chương 19
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch19/src/_raw/props')
DAT = lambda P, n: mix('#7a5648', '#a87c5c', ss(nz3(P, 22), -.3, .6))
LA = lambda P, n: mix('#4fae4c', '#b4e468', ss(n[:,1]*.6+n[:,2]*.6, -.3, .9))
LADAM = lambda P, n: mix('#2f9458', '#86cc58', ss(n[:,1]*.6+n[:,2]*.6, -.3, .9))
CUONG = '#eef6cc'
XANH = lambda P, n: mix('#2f7fae', '#74c0dc', ss(n[:,1]*.7+n[:,2]*.4, -.3, .9))
def la2(x, y, z, L, w, a, rz=0):      # một chiếc lá đứng nghiêng ra ngoài: tâm gốc (x,y,z), hướng a độ quanh trục đứng
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); q = .42
    return ell((x+c*L*q, y+L*.62, z+s*L*q), w, L*.56, w*.34, (0, -a+90, 0)) if 0 else cap((x+c*L*.12, y+L*.18, z+s*L*.12), (x+c*L*.62, y+L*.82, z+s*L*.62), w*.42, w)
def tranh():      # luống rau xanh, nồi canh bốc khói, mặt trời nhỏ
    return [(ell((0,.055,-.004), .235,.235,.010), grad('#d6f0f6', '#8ccdea', -.16, .28)), (ell((0,-.150,-.002), .238,.100,.010), '#8cc860'), (ball((-.135,.185,.006), .034), '#ffd45c'),
        (ell((-.095,-.120,.012), .105,.038,.018), '#8a6250'), ([ell((-.165+.070*k+dx*.018, -.075+.012*(k%2)+abs(dx)*-.006+.014, .024), .017,.034,.010,(0,0,-dx*32)) for k in range(3) for dx in (-1,0,1)], LA),
        (cap((.090,-.090,.022), (.090,-.020,.022), .062, .074), '#3c8cb4'), ([ring((.090,-.012,.026), .070,.0085, n=20), cap((.004,-.040,.026), (.022,-.040,.026), .010), cap((.158,-.040,.026), (.176,-.040,.026), .010)], '#fff4dc'), (ell((.090,-.008,.028), .062,.012,.026), '#d8ec8c'),
        ([tube([(.055+.036*k+.012*math.sin(i*1.35+k), .020+.020*i, .018) for i in range(7)], .0068) for k in range(3)], '#ffffff')]
trang5(P, 19, tranh)
def the_viec(hinh, nen, vien):      # thẻ tranh 24 x 26 cm, gốc ở giữa thẻ
    return fuse('t', [sculpt('go', [(box((0,0,0), .120,.130,.013,.016), wood('#f6d8a0', '#dcae70', 34, amt=.35)), (box((0,0,.009), .108,.118,.007,.012), vien), (box((0,0,.013), .098,.108,.006,.010), nen)], .0062, tris_max=620), sculpt('hinh', hinh, .0048, tris_max=1900, clay_amp=.0003, ao=.15)])
luong = lambda: (ell((0,-.082,.018), .090,.026,.016), DAT)
@P('viec1')
def f():      # gieo hạt: gói hạt nghiêng, hạt rơi xuống đất
    return the_viec([luong(), (box((.030,.052,.026), .036,.046,.010,.008,(0,0,52)), '#f28a5c'), (box((.034,.056,.036), .022,.024,.004,.004,(0,0,52)), '#fff4d8'), ([ell((.034,.058,.041), .008,.014,.004,(0,0,-30)), ell((.026,.050,.041), .008,.014,.004,(0,0,60))], '#4fae4c'),
        ([ell(c, .0095,.0125,.008) for c in ((-.030,.020,.026),(-.046,-.004,.026),(-.024,-.022,.026),(-.050,-.040,.026),(-.030,-.056,.030),(.020,-.066,.032))], '#6a4438')], '#d6f0fa', '#5aa8c8')
@P('viec2')
def f():      # tưới nước: bình tưới xanh, giọt nước, mầm hai lá
    return the_viec([luong(), ([cap((.044,.030,.026), (.044,.066,.026), .036,.031), cap((.014,.036,.026), (-.034,.076,.026), .010,.007), ell((-.040,.081,.026), .012,.017,.011,(0,0,48))], XANH), (ring((.080,.052,.026), .026,.0062, axis='z', n=18), '#2f6f94'), (ring((.044,.072,.026), .026,.005, n=16), '#fff4d8'),
        ([ell(c, .0070,.0115,.006) for c in ((-.054,.050,.024),(-.040,.036,.024),(-.064,.022,.024),(-.046,.006,.024),(-.030,.014,.024))], '#4aa8e0'), ([cap((-.046,-.070,.026), (-.046,-.036,.026), .0055), ell((-.062,-.026,.028), .017,.009,.007,(0,0,-24)), ell((-.030,-.026,.028), .017,.009,.007,(0,0,24))], '#58b84c')], '#fdf0c4', '#f2b84c')
@P('viec3')
def f():      # nhổ cỏ, xới đất: cây rau vừa lớn, cái cào nhỏ
    return the_viec([luong(), ([cap((-.040+dx*.006,-.066,.028), (-.040+dx*.034,-.066+.052-abs(dx)*.012,.028), .009,.017) for dx in (-1,0,1)], LA), (cap((.080,.090,.030), (.040,-.018,.030), .0085), '#e8a45c'), ([cap((.012,-.014,.030), (.064,-.034,.030), .0075)]+[cap((.012+.017*k,-.015-.0065*k,.030), (.004+.017*k,-.050-.0065*k,.032), .0045,.003) for k in range(4)], '#7088a0'),
        ([cap((.072+dx*.004,-.066,.026), (.072+dx*.017,-.036+abs(dx)*-.006,.026), .0040,.0022) for dx in (-1,0,1)], '#8ab84c'), (ball((-.062,.072,.018), .022), '#ffcf4c')], '#e2f4c8', '#6cb85c')
@P('viec4')
def f():      # hái rau: rổ đầy rau
    r = [(-.052,0),(-.026,.018),(0,.026),(.026,.018),(.052,0)]
    return the_viec([([cap((x*.7,-.010,.026), (x*1.25,.044+y,.028), .013,.021) for x, y in r], LA), ([cap((x*.7+.012,-.010,.036), (x*1.1+.012,.022+y*.8,.040), .011,.017) for x, y in r[:4]], LADAM), (cap((0,-.076,.022), (0,-.022,.022), .056,.076), lambda P, n: mix('#f0c47c', '#c48a50', (np.sin(P[:,1]*260)*np.sin(np.arctan2(P[:,2], P[:,0])*18) > .1)*.6)), (ring((0,-.018,.022), .076,.0085, n=22), '#b87848')], '#fbdcd0', '#ec8a6c')
@P('viec5')
def f():      # nấu canh: nồi xanh bốc khói
    return the_viec([(cap((0,-.078,.020), (0,-.014,.020), .060,.068), XANH), ([ring((0,-.008,.020), .068,.0085, n=22), cap((-.090,-.030,.022), (-.070,-.030,.022), .011), cap((.070,-.030,.022), (.090,-.030,.022), .011)], '#fff4d8'), (ell((0,-.004,.022), .060,.012,.050), '#dcec90'), ([ell((-.020,.004,.046), .015,.008,.010), ell((.022,.005,.042), .015,.008,.010)], '#4fae4c'),
        ([tube([(-.032+.032*k+.010*math.sin(i*1.4+k), .024+.0125*i, .020) for i in range(6)], .0064) for k in range(3)], '#ffffff')], '#b8dcf0', '#3f7fae')
@P('binh')
def f():      # bình tưới, vòi về phía +x
    return sculpt('binh', [([cap((0,.055,0), (0,.150,0), .082,.070), cap((.060,.060,0), (.170,.185,0), .020,.013), cap((.166,.182,0), (.190,.206,0), .016,.034)], XANH), ([ring((0,.162,0), .062,.009, n=20), ring((0,.040,0), .083,.008, n=20)], '#fff4d8'), (tube([(-.066,.060,0),(-.120,.085,0),(-.130,.140,0),(-.095,.190,0),(-.030,.215,0),(.030,.200,0),(.055,.165,0)], .0115), '#e8a45c'), (cap((.190,.206,0), (.196,.212,0), .031), '#f6dc8c')], .0068, tris_max=1500)
CHO = [(-.92+.46*i, z, i) for i in range(5) for z in (-.17, .19)]      # 10 hốc trồng
@P('mam')
def f():
    pr = []
    for x, z, i in CHO:
        h = .055+.012*((i*3+(z > 0)) % 3); pr += [cap((x,-.01,z), (x,h,z), .0075), ell((x-.026,h+.012,z), .028,.013,.017,(0,0,-22)), ell((x+.026,h+.012,z), .028,.013,.017,(0,0,22))]
    return sculpt('mam', [(pr, lambda P, n: mix('#5cb848', '#c4ec78', ss(n[:,1], -.3, .9)))], .0075, tris_max=1500, clay_amp=.0002)
@P('rau')
def f():      # cải xanh lớn: năm cụm, mỗi cụm hai cây
    out = []
    for i in range(5):
        cu, l1, l2 = [], [], []
        for x, z, k in CHO:
            if k != i: continue
            for a in range(7):
                t = math.radians(a*51.4+i*23); c, s = math.cos(t), math.sin(t); r = .115+.02*(a % 2); h = .19+.035*((a+i) % 3)
                cu.append(cap((x+c*.018,.0,z+s*.018), (x+c*r*.50,h*.55,z+s*r*.50), .017,.013)); l1.append(ell((x+c*r*.86,h*.86,z+s*r*.86), .056,.076,.026,(-24*s if abs(s) > .5 else 0, -math.degrees(t)+90, -24*c*1.0)))
            for a in range(4):
                t = math.radians(a*90+35); c, s = math.cos(t), math.sin(t); l2.append(ell((x+c*.036,.215,z+s*.036), .042,.066,.026,(0, -math.degrees(t)+90, -14*c)))
        out.append(sculpt(f'r{i+1}', [(cu, CUONG), (l1, LADAM), (l2, LA)], .0105, tris_max=1050, clay_amp=.0006, pivot=(-.92+.46*i, 0, 0)))
    return out
def canh(R, y): return [(ell((0,y,0), R,.010,R), '#e4ee9c'), ([ell((R*.52*math.cos(a), y+.010, R*.52*math.sin(a)), R*.27,.012,R*.20,(0,a*50,0)) for a in np.arange(.3,6.3,1.25)], LADAM), ([ell((R*.30*math.cos(a), y+.012, R*.62*math.sin(a)), R*.12,.010,R*.12) for a in (1.0,3.0,5.1)], '#f08a4c')]
@P('noi')
def f():      # nồi canh rau men xanh
    return sculpt('noi', [(lathe(curve([(0,0),(.120,0),(.150,.030),(.156,.150),(.166,.156),(.166,.166),(.146,.164),(.142,.110),(0,.110)], 3)), XANH), ([ring((0,.163,0), .158,.010, n=26), ring((-.182,.115,0), .030,.010, axis='y', n=14), ring((.182,.115,0), .030,.010, axis='y', n=14)], '#fff4d8')]+canh(.142, .128), .0085, tris_max=2100)
@P('bat')
def f(): return sculpt('bat', [(lathe(curve([(0,0),(.040,0),(.045,.012),(.078,.066),(.074,.070),(.056,.040),(0,.036)], 3)), '#ff9c7c'), (ring((0,.069,0), .076,.0045, n=22), '#fff4d8')]+canh(.066, .050), .0058, tris_max=1200)
def la_ua(seed):
    r = np.random.default_rng(seed)
    return sculpt('t', [([ell((.012,0,0), .084,.012,.052)], lambda P, n: mix('#ffc62c', '#c8742c', ss(nz3(P, 26, seed), .12, .5)*.8)), (cap((-.115,.002,0), (.070,.010,0), .0075,.0045), '#f8e8a8'), ([cap((-.010+.030*k,.009,0), (.004+.030*k,.007,s*.030), .0032) for k in range(2) for s in (-1,1)], '#f8e8a8')], .0062, tris_max=520, clay_amp=.0010)
for k in (1, 2, 3): P(f'ua{k}')(lambda k=k: la_ua(k))
@P('sothe')
def f(): return join([chu(f's{k}', str(k+1), .125, .012, ((k-2)*.285, .222-.040, -.009), '#c8501c') for k in range(5)], 'so')
P.run()
