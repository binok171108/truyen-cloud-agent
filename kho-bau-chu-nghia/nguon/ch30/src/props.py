# đồ vật chương 30: bảng vàng, chín thẻ chữ, Cuốn Sách Cổ đóng (nằm, đứng), sách tranh của Ba, dây ba mươi lá, đèn lồng
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch30/src/_raw/props')
TEAL = lambda P, n: mix('#2f7f92', '#5cb2bc', ss(n[:,1]+n[:,2]*.4+nz3(P,14)*.3, -.3, 1.1))
SON = lambda P, n: mix('#b8322c', '#f06a50', ss(n[:,1]*.6+n[:,2]*.5+nz3(P,9)*.2, -.3, 1.1))
def tranh():      # Cốm lên tới đỉnh đồi, ôm ngôi sao, lối đi có những bậc nhỏ
    x, y, z, r = 0, .035, .014, .060
    return [(ell((0,.055,-.004), .235,.235,.010), grad('#ffe2b0', '#7cb8ea', -.10, .24)), ([ell((0,-.150,-.002), .238,.105,.010), ell((.02,-.095,.002), .150,.085,.012)], lambda P, n: mix('#5fae54', '#b0dc6c', ss(P[:,1], -.22, -.02))),
        ([ell((-.155+.040*k,-.165+.032*k,.012), .030,.0085,.008) for k in range(4)], '#fff0cc'), ([ell((-.13,.20,.004), .046,.018,.008), ell((.155,.10,.004), .040,.016,.008)], '#ffffff'),
        (ell((x,y-r*1.55,z-.004), r*.95,r*.95,.015), '#f79ab8'), (ell((x,y+r*.20,z-.008), r*1.12,r*1.06,.013), '#2c2634'), ([ball((x+k*r*.86,y+r*.92,z), r*.42) for k in (-1,1)], '#2c2634'), (ell((x,y-.08*r,z+.010), r*.92,r*.84,.022), '#fde0c8'), (ell((x-.1*r,y+r*.70,z+.016), r*.86,r*.34,.020,(0,0,-8)), '#2c2634'),
        ([ell((x+k*r*.36,y-.05*r,z+.031), r*.105,r*.15,.006) for k in (-1,1)], '#3a3040'), ([ell((x+k*r*.58,y-r*.34,z+.028), r*.14,r*.085,.004) for k in (-1,1)], '#f7a0a0'), (tube([(x-r*.18,y-r*.34,z+.031), (x,y-r*.43,z+.031), (x+r*.18,y-r*.34,z+.031)], r*.055), '#b8504c'),
        ([cap((x+k*.045,y-.085,z+.006), (x+k*.075,y+.075,z+.006), .013, .011) for k in (-1,1)], '#fde0c8'), (extr(star(.058,.027), .014, (0,.182,.018)), '#ffd23c'), ([extr(star(.020,.009), .008, (a,b,.010)) for a, b in ((-.10,.13),(.11,.18),(.17,.02))], '#fff2a4')]
trang5(P, 30, tranh)
# ── bảng vàng: khung sơn đỏ chạm mây, nền vàng, ba ô chữ; 'vang' là danh hiệu hiện ra khi ghép đủ
BX = (-.52, 0, .52); OW, OH = .235, .125
def may(x, y, s=1.0, k=1): return tube([(x+k*s*u, y+s*v, .036) for u, v in ((-.07,-.02),(-.045,.03),(0,.042),(.040,.018),(.030,-.018),(.0,-.020),(-.006,.004))], .0095*s)
@P('bang')
def f():
    khung = sculpt('khung', [([box((0,s*.275,0), .92,.050,.030,.020) for s in (-1,1)]+[box((s*.885,0,0), .055,.300,.030,.020) for s in (-1,1)], SON), ([box((0,s*.226,.026), .835,.0085,.010,.004) for s in (-1,1)]+[box((s*.832,0,.026), .0085,.226,.010,.004) for s in (-1,1)]+[ball((s*.885,t*.275,.030), .034) for s in (-1,1) for t in (-1,1)]+[may(s*a, t*.275, .82, s) for s in (-1,1) for t in (-1,1) for a in (.30,.60)]+[extr(star(.052,.024), .020, (0,t*.275,.034)) for t in (-1,1)], GOLD)], .0100, tris_max=5200, clay_amp=0)
    day = sculpt('day', [([cap((s*.62,.31,0), (0,.56,-.01), .010) for s in (-1,1)], '#e8503c'), (ball((0,.565,-.005), .026), GOLD)], .0085, tris_max=420, clay_amp=0)
    tua = sculpt('tua', [([ball((s*.885,-.345,.012), .024) for s in (-1,1)], GOLD), ([cap((s*.885,-.365,.012), (s*.885,-.52,.012), .020, .034) for s in (-1,1)], stripes('#e8402c', '#ff8a5c', 190, 0))], .0085, tris_max=620, clay_amp=0)
    nen = sculpt('nen', [(box((0,0,-.004), .845,.235,.016,.006), lambda P, n: mix('#ffc63c', '#ffe898', ss(np.sin(P[:,0]*3.4+P[:,1]*5)+nz3(P,3)*.4, -.9, 1.1)))], .0140, tris_max=700, clay_amp=0)
    out = [khung, day, tua, nen]
    for i, x in enumerate(BX): out.append(sculpt(f'o{i+1}', [([box((x,s*OH,.018), OW,.0095,.010,.006) for s in (-1,1)]+[box((x+s*OW,0,.018), .0095,OH,.010,.006) for s in (-1,1)], '#e0503c'), (box((x,0,.012), OW-.006,OH-.006,.004,.003), '#fffdec')], .0068, tris_max=600, clay_amp=0))
    out.append(chu('vang', 'Trạng Nguyên Nhí', .235, .020, (0,-.062,.012), '#c02c24', hi='#e8503c', w_max=1.52)); return out
def thec(t):      # thẻ chữ lớn, gốc ở chính giữa thẻ
    w, h, sz = .215, .108, .165; sz = min(sz, sz*.348/rong(t, sz))
    ob = sculpt('go', [(box((0,0,0), w,h,.024,.020), wood('#fff0bc', '#f6cc7c', 26, amt=.45)), ([box((0,s*(h-.016),.0235), w-.022,.0052,.004,.003) for s in (-1,1)]+[box((s*(w-.018),0,.0235), .0052,h-.018,.004,.003) for s in (-1,1)], '#d8503c')], .0070, tris_max=900, clay_amp=0); return fuse('the', [ob, chu('chu', t, sz, .012, (0,-sz*.27,.022), '#a82c28')])
for g, ts in enumerate((('Tướng','Trạng','Thầy'), ('Nguyên','Nhà','Quân'), ('Mới','Cũ','Nhí'))):
    for k, t in enumerate(ts): P(f'd{g+1}{k}')(lambda t=t: thec(t))
# ── Cuốn Sách Cổ đóng kín: bìa quay ra trước, gáy bên trái; gốc giữa cạnh dưới. 'rach' = gáy rách, 'lanh' = gáy lành
SW, SH, SD = .305, .39, .062
def la_(x, y, s=1.0, r=0, z=.0): a = math.radians(r); q = lambda u, v: (x+(u*math.cos(a)-v*math.sin(a))*s, y+(u*math.sin(a)+v*math.cos(a))*s, z); return ell(q(0,0), .030*s, .062*s, .007, (0,0,r))
def sach(M=None):
    H = SH; zc = SD
    than = sculpt('than', [([box((.0,H,s*SD), SW,H,.013,.010) for s in (-1,1)], TEAL), (box((-.004,H,0), SW-.022,H-.022,SD-.008,.006), lambda P, n: np.where((np.abs(n[:,2]) > .6)[:,None], hexrgb('#fff6de'), mix('#fff6dc', '#dcc594', ss(np.sin(P[:,2]*330), 0, 1)))),
        ([box((s_*(SW-.030),H+t*(H-.030),zc+.006), .042,.042,.014,.010) for s_ in (1,) for t in (-1,1)]+[ring((.045,H+.06,zc+.016), .165, .0085, axis='z')]+[ball((.045+.165*math.cos(a),H+.06+.165*math.sin(a),zc+.018), .0135) for a in np.linspace(0, 2*math.pi, 30, endpoint=False)]+[box((.045,.105+k*.04,zc+.014), .135-.05*k,.0065,.005,.003) for k in range(2)], GOLD),
        ([cap((.045,H-.055,zc+.016), (.045,H+.075,zc+.016), .010, .007)], '#fff0b0'), ([la_(.005,H+.045,.82,42,zc+.018), la_(.085,H+.045,.82,-42,zc+.018), la_(.045,H+.125,.95,0,zc+.018)], lit('#8cd45c', '#e8f8a0', .1, .9))], .0075, tris_max=4200, clay_amp=0)
    gay = lambda y0, y1, r=0: box((-SW-.004, (y0+y1)/2, 0), .026, (y1-y0)/2, SD+.022, .024)
    band = lambda ys: [box((-SW-.012, y, 0), .024, .011, SD+.027, .012) for y in ys]
    lanh = sculpt('lanh', [(gay(.004, 2*H-.004), TEAL), (band((.085,.26,.52,.695)), GOLD), ([ell((-SW-.030,H+t,0), .010,.036,.024) for t in (-.0,)], GOLD)], .0072, tris_max=1500, clay_amp=0)
    ruot = [cap((-SW+.012, .235+.052*k, -.052 if k%2 else .052), (-SW+.004, .262+.052*k, .052 if k%2 else -.052), .0062) for k in range(6)]
    rach = sculpt('rach', [([gay(.004,.175), gay(.62,2*H-.004)], TEAL), (band((.085,.695)), GOLD), (box((-SW+.016,H,0), .012,.225,SD-.006,.004), '#ffe9a0'), (ruot, '#e8604c'), ([box((-SW-.020,y,z), .008,h,.030,.006,(rx,ry,0)) for y, z, h, rx, ry in ((.255,.062,.085,14,36),(.500,.064,.105,-12,40),(.330,-.062,.075,-10,-34),(.545,-.060,.070,12,-38))], lambda P, n: mix('#2f7f92', '#ecd0a0', ss(-n[:,0], -.2, .5)))], .0062, tris_max=2300, clay_amp=0)
    out = [than, lanh, rach]
    if M is not None:
        for o in out: o.data.transform(M); o.data.update()
    return out
@P('sachdung')
def f(): return sach()
@P('sachnam')
def f():      # nằm ngửa, gáy quay ra người xem; gốc ở mép sau, sát mặt bàn. cỡ .82
    k = .82; M = Matrix.Translation(Vector(B((SH*k, (SD+.013)*k, SW*k)))) @ Matrix.Rotation(math.radians(90), 4, 'Z') @ Matrix.Rotation(math.radians(-90), 4, 'X') @ Matrix.Scale(k, 4)
    # bìa ngửa lên, đầu sách sang trái, gáy ra trước
    return sach(M)
@P('sachmo')
def f():      # sách tranh mở trên bàn thấp, trang phải là trang cho ngày mai
    bia = sculpt('bia', [(box((0,.012,0), .300,.012,.190,.010), '#e8604c'), ([box((s*.146,.030,0), .140,.014,.176,.010) for s in (-1,1)], '#fffdf4'), ([box((-.146,.046,-.110+.040*k), .100-.02*(k%3),.0014,.0036,.001) for k in range(6)], '#8ca4cc'), (ell((-.146,.046,.128), .040,.003,.024), '#8cd06c')], .0062, tris_max=1700, clay_amp=0)
    tr = sculpt('trangmai', [(box((.146,.0465,0), .126,.0030,.162,.004), '#fff2c0'), (box((.146,.0500,-.050), .104,.0022,.080,.004), '#7cc0ec'), (ell((.146,.0525,.008), .098,.0030,.030), '#8ccc5c'), (ell((.180,.0530,-.090), .024,.0036,.024), '#ffd23c'), ([ell((.100,.0530,-.040), .030,.0034,.026), ell((.124,.0530,-.052), .022,.0034,.020)], '#ffffff'), ([box((.146,.0505,.066+.030*k), .092-.03*k,.0016,.0042,.001) for k in range(3)], '#5a78b0')], .0052, tris_max=1300, clay_amp=0)
    return [bia, tr]
@P('dauten')
def f():      # dây đánh dấu trang có ngôi sao và tua, gốc ở giữa, nằm ngang
    return sculpt('dauten', [(box((0,.006,0), .036,.005,.110,.004), '#4f8fd0'), ([box((s*.029,.0115,0), .0035,.002,.104,.001) for s in (-1,1)], '#ffe9a0'), (extr(star(.046,.021), .012, (0,.012,-.060), (-90,0,0)), '#ffd23c'), ([cap((0,.008,.108), (0,.008,.140), .008), cap((-.010,.008,.135), (-.016,.008,.190), .009, .013), cap((.010,.008,.135), (.016,.008,.190), .009, .013)], '#f0586c')], .0048, tris_max=1300, clay_amp=0)
# ── dây ba mươi lá sáng: ba đoạn, mỗi đoạn mười lá
@P('lasang')
def f():
    L, S_ = [], []; xs = [-3.75+7.5*k/3 for k in range(4)]
    for g in range(3):
        a, b = xs[g], xs[g+1]; pt_ = lambda t: (a+(b-a)*t, .30-.34*math.sin(math.pi*t)*1.0, 0); S_.append(tube([pt_(t) for t in np.linspace(0,1,11)], .0080)); pr = []
        for k in range(10):
            x, y, _ = pt_((k+.5)/10); r = (-16, 12, -8, 18)[k % 4]; s = 1.12; q = math.radians(r); c = lambda v: (x+math.sin(q)*v*s, y-math.cos(q)*v*s, .004); pr.append(([ell(c(.125), .062*s,.094*s,.012,(0,0,r)), cap(c(.19), c(.235), .020, .004)], lambda P, n, y0=y: mix('#5cc04c', '#e4ff8c', ss(P[:,1]-y0, -.02, -.24)))); pr.append((cap(c(.0), c(.20), .0068), '#fff6b0'))
        L.append(sculpt(f'la{g+1}', pr, .0125, tris_max=2300, clay_amp=0, ao=0))
    L = [fuse('la1', [L[0], L[2]]), L[1]]; L[1] = fuse('la2', [L[1], sculpt('soi', [(S_, '#e8c070')], .0130, tris_max=700, clay_amp=0)]); return L
@P('long')
def f():      # đèn lồng đỏ có nan vàng, tua rua; treo từ gốc xuống
    nan = lambda P, n: mix(mix('#e03828', '#ff7a50', ss(np.abs(P[:,1]+.33), .17, .0)), '#ffc060', (np.abs(np.sin(np.arctan2(P[:,2], P[:,0])*5)) > .965)*.75)
    than = sculpt('than', [(ell((0,-.33,0), .205,.170,.205), nan)], .0095, tris_max=1300, clay_amp=0, ao=0)
    vo = sculpt('vo', [([cyl((0,-.185,0), (0,-.150,0), .090), cyl((0,-.510,0), (0,-.475,0), .090)], GOLD), (cap((0,-.15,0), (0,0,0), .0075), '#e8c070'), (ball((0,-.545,0), .026), GOLD), (cap((0,-.56,0), (0,-.72,0), .020, .036), stripes('#ff5a3c', '#ffc070', 170, 0))], .0085, tris_max=1100, clay_amp=0)
    return fuse('den', [than, vo])
@P('bangke')
def f():      # bảng theo dõi ba mươi hạt trên tường: 29 hạt vàng, còn một ô trống
    o = [(box((0,0,0), .80,.33,.018,.030), '#4a9cb0'), (box((0,0,.012), .755,.285,.014,.020), '#fffaf0'), ([cap((s*.45,.33,0),(0,.52,-.01), .009) for s in (-1,1)], '#e8c070'), (ball((0,.525,-.005), .022), GOLD)]; xy = [((k%10-4.5)*.146, .180-.180*(k//10)) for k in range(30)]
    o += [([ell((x,y-.008,.030), .034,.044,.016) for x, y in xy[:29]], lambda P, n: mix('#f2a72e', '#ffe680', ss(n[:,1]*.6+n[:,2]*.5, -.3, .9))), ([ell((x+.012,y+.045,.030), .010,.022,.008,(0,0,-24)) for x, y in xy[:29]], '#7cc84c'), (ring((xy[29][0],xy[29][1],.028), .046, .0065, axis='z'), '#f0705c')]
    return sculpt('bangke', o, .0090, tris_max=4200, clay_amp=0)
P.run()
