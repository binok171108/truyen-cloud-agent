# đồ vật chương 13
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch13/src/_raw/props')
DO = lambda Q, n: mix(mix('#b81c2c', '#e8323a', ss(n[:,1]*.6+n[:,2]*.5, -.4, .5)), '#ffb0a0', np.maximum(ss(np.sin(Q[:,0]*13+Q[:,1]*9+1.1), .90, .985)*(n[:,2] > .5)*.75, ss(n[:,1], .75, 1)*.28))
VG = metal('#f0b83c', '#fff4b8', '#c08430')
MOC = wood('#c0966c', '#8c6650', 46, 0, 5, .75); MOCD = wood('#a87e5c', '#7c5848', 46, 1, 8, .7)
def tranh():      # hai chiếc hộp trên quầy: hộp đỏ mẻ góc bên trái, hộp gỗ tỏa sáng bên phải
    return [(ell((0,0,-.004), .235,.235,.010), grad('#d4eef4', '#8ccce4', -.16, .28)), (ell((0,-.150,-.002), .226,.080,.010), '#f0c088'), (box((0,-.092,.008), .205,.012,.016,.006), '#c88c5c'),
        (box((-.100,-.022,.016), .074,.056,.022,.008), '#e4343a'), (box((-.100,.030,.018), .080,.012,.026,.006), '#f05a50'), (box((-.100,-.022,.034), .010,.056,.008,.003), '#f6c44c'), ([ell((-.116,.058,.022), .018,.012,.010,(0,0,-24)), ell((-.084,.058,.022), .018,.012,.010,(0,0,24))], '#f6c44c'), (ell((-.034,.030,.034), .018,.018,.016), '#f4e4c4'),
        (box((.092,-.022,.016), .078,.056,.024,.006), wood('#b8885c', '#8a6048', 90)), (box((.092,.032,.018), .084,.012,.028,.005), '#a87850'), ([box((.092+s*.060,-.022,.036), .006,.050,.006,.002) for s in (-1,1)], '#8a6048'),
        ([extr(star(.026,.011), .008, (.092,.110,.014)), extr(star(.017,.007), .008, (.150,.080,.014)), extr(star(.017,.007), .008, (.036,.084,.014))], '#ffd45c')]
trang5(P, 13, tranh)
HX, HY, HZ = .185, .115, .135      # nửa cỡ hộp
@P('hopdo')
def f():      # hộp sơn đỏ bóng, nơ vàng; góc trên bên phải phía trước là miếng rời 'goc' (mẻ ra khi gõ)
    c = .060; y1 = .23
    than = sculpt('than', [([box((0,HY,-c/2), HX,HY,HZ-c/2,.010), box((-c/2,HY,HZ-c/2), HX-c/2,HY,c/2+.004,.010), box((HX-c/2,HY-c/2,HZ-c/2), c/2+.004,HY-c/2,c/2+.004,.008)], DO),
        (box((HX-c*.72,y1-c*.72,HZ-c*.72), c*.42,c*.42,c*.42,.004), '#f2dcb4'),
        ([box((0,.012,0), HX+.008,.012,HZ+.008,.006)], VG), ([box((-.035,HY+.003,0), .017,HY+.003,HZ+.005,.004), box((0,.120,0), HX-.004,.010,HZ+.006,.004) if 0 else box((-.035,y1,0), .017,.006,HZ+.004,.004)], VG)], .0056, tris_max=1700, clay_amp=.0002)
    no = sculpt('no', [([ell((-.035+s*.050,.262,.02), .046,.026,.024,(0,0,s*24)) for s in (-1,1)], VG), (ball((-.035,.256,.026), .021), '#ffe48c'), ([cap((-.035+s*.012,.250,.03), (-.035+s*.055,.240,.095), .011, .014) for s in (-1,1)], VG)], .0050, tris_max=800, pivot=(-.035,.236,.02), clay_amp=.0002)
    goc = sculpt('goc', [(box((HX-c/2,y1-c/2,HZ-c/2), c/2+.004,c/2+.002,c/2+.004,.009), DO)], .0046, tris_max=420, pivot=(HX-c/2,y1-c/2,HZ-c/2), clay_amp=.0002)
    nut = sculpt('nut', [(tube([(HX-c+.004,y1-c-.004,HZ+.003), (HX-c-.014,y1-c-.022,HZ+.003), (HX-c-.004,y1-c-.040,HZ+.003), (HX-c-.026,y1-c-.066,HZ+.003)], .0032)+tube([(HX-c-.002,y1-.030,HZ+.003), (HX-c-.026,y1-.040,HZ+.003), (HX-c-.038,y1-.028,HZ+.003)], .0030), '#ffe6c0')], .0026, tris_max=300, clay_amp=0)
    return [than, no, goc, nut]
GO1 = lambda k=0: wood(('#d2a878', '#c99c6c', '#d8b080')[k%3], '#a07450', 22, 0, 5+k, .62)
@P('hopgo')
def f():      # hộp gỗ mộc: ba lớp ván dày, khe ván, mắt gỗ, bốn trụ góc, nắp phẳng có núm tròn
    than = sculpt('than', [([box((0,.0295+.059*k,0), HX-.004,.0285,HZ-.004,.004)], GO1(k)) for k in range(3)]+[([box((0,.059*k,0), HX-.009,.004,HZ-.009,.002) for k in (1,2)], '#7c5844'), ([box((s*(HX-.012),.089,q*(HZ-.012)), .017,.089,.017,.004) for s in (-1,1) for q in (-1,1)], wood('#b88a62', '#8c6650', 22, 1, 3, .5)),
        ([ell((x,y,HZ-.004), .016,.009,.0035) for x, y in ((-.075,.090), (.085,.032), (.040,.148))], '#8a6048'), ([ball((s*(HX-.012),y,HZ+.005), .0065) for s in (-1,1) for y in (.030,.148)], '#7c5844')], .0050, tris_max=2300, clay_amp=0)
    nap = sculpt('nap', [([box((0,.195,q*.0735), HX+.012,.017,.071,.005)], GO1(j)) for j, q in enumerate((-1,1))]+[([box((s*.118,.215,0), .020,.008,HZ-.004,.004) for s in (-1,1)], wood('#b88a62', '#8c6650', 22, 2, 3, .5)), ([cap((0,.210,0), (0,.226,0), .012), ell((0,.238,0), .026,.018,.026)], '#a87850'), ([ball((s*.118,.223,q), .0065) for s in (-1,1) for q in (-.09,.09)], '#7c5844')], .0050, tris_max=1300, pivot=(0,.177,-HZ), clay_amp=0)
    return [than, nap]
def tieng(ten, chu_, c0, c1, mau, w, h, n):      # bong bóng tiếng gõ hiện lên trên hộp
    @P(ten)
    def f():
        pts = [((1 if i % 2 else .76)*w*math.cos(2*math.pi*i/(2*n)), (1 if i % 2 else .76)*h*math.sin(2*math.pi*i/(2*n))) for i in range(2*n)]
        return [sculpt('nen', [(extr([(x*1.10, y*1.12) for x, y in pts], .016, (0,0,-.010)), c1), (extr(pts, .020, (0,0,.004)), c0)], .0052, tris_max=900, clay_amp=0), chu('loi', chu_, .100, .014, (0,-.030,.014), mau, w_max=w*1.42)]
tieng('bup', 'Bụp!', '#fff0d8', '#ee6a54', '#d8403c', .155, .105, 8); tieng('coc', 'Cộc cộc!', '#fff6dc', '#3f94a8', '#2f7088', .205, .110, 10)
@P('butmay')
def f():      # cây bút của Mây: thân xanh, nắp vàng, có ngôi sao nhỏ
    return sculpt('but', [(cap((0,-.090,0), (0,.060,0), .0155, .0165), '#ee5a4c'), (cap((0,-.132,0), (0,-.092,0), .0035, .0140), VG), (cap((0,.062,0), (0,.105,0), .0180, .0150), VG), (box((.018,.070,0), .004,.034,.006,.003), VG), (extr(star(.030,.014), .016, (0,.128,0)), '#ffd45c')], .0042, tris_max=800, clay_amp=.0002)
P.run()
