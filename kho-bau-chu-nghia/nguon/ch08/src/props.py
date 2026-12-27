# đồ vật chương 8: khung toán lớn, hai mảnh ghép, vở của Tí, bút chì, giấy gấp thuyền
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch08/src/_raw/props')
DO, LA, CR, XANH, SAN = '#e8483c', '#58a84c', '#fffaf0', '#3c80a6', '#f07a5c'
def tao(x, y, z, r):      # một quả táo nhìn từ trước: [(khối, màu)…]
    return [([ell((x-r*.32,y,z), r*.72,r*.86,r*.50), ell((x+r*.32,y,z), r*.72,r*.86,r*.50)], grad('#c8303c', '#ff7058', y-r, y+r)), (cap((x,y+r*.70,z), (x+r*.16,y+r*1.22,z), r*.11), '#7a5444'), (ell((x+r*.50,y+r*1.12,z+r*.05), r*.40,r*.19,r*.15,(0,0,24)), LA)]
def tranh():      # hai bạn mèo và sóc chụm đầu bên quyển sách mở
    S, M = '#c8743c', '#7e9cc0'
    return [(ell((0,.055,-.004), .235,.235,.010), grad('#fff0c8', '#a8dcf0', -.16, .28)), (ell((0,-.150,-.002), .238,.100,.010), '#8cc860'),
        ([ell((.170,.010,.004), .045,.095,.016,(0,0,-18)), ell((.165,.100,.004), .040,.040,.016)], '#b8642c'),
        ([ell((-.085,-.060,.010), .058,.075,.022)], '#5a86ba'), ([ell((.085,-.060,.010), .058,.075,.022)], '#4f9a68'),
        ([ball((-.085,.050,.012), .066), cap((-.130,.085,.010), (-.138,.135,.010), .022, .006), cap((-.045,.092,.010), (-.036,.138,.010), .022, .006)], M), ([ball((.085,.050,.012), .066), ball((.045,.112,.010), .020), ball((.125,.112,.010), .020)], S),
        ([ell((-.085,.030,.062), .032,.022,.014), ell((.085,.030,.062), .034,.024,.014)], '#fff4e4'), ([ball((-.108,.062,.070), .0085), ball((-.058,.062,.070), .0085), ball((.060,.062,.070), .0085), ball((.110,.062,.070), .0085), ball((-.085,.040,.076), .006), ball((.085,.040,.076), .006)], '#3a3444'),
        ([box((-.056,-.095,.046), .058,.038,.006,.004,(0,0,6)), box((.056,-.095,.046), .058,.038,.006,.004,(0,0,-6))], CR), ([box((-.056,-.098,.040), .064,.044,.005,.004,(0,0,6)), box((.056,-.098,.040), .064,.044,.005,.004,(0,0,-6))], '#e8604c'),
        ([extr(star(.030,.013), .010, (0,.215,.014))], '#ffcf48'), ([ball((-.050,.185,.010), .010), ball((.050,.185,.010), .010)], '#ffffff')]
trang5(P, 8, tranh)
# ── khung toán lớn treo tường (gốc ở giữa, mặt trước z .045): [ô 1] + [ô 2] = (?)
O1, O2, KQ, OY = -.80, -.10, .72, .075
@P('khung')
def f():
    vien = lambda x, c: [box((x+s*.185,OY,.046), .013,.198,.010,.006) for s in (-1,1)]+[box((x,OY+s*.185,.046), .198,.013,.010,.006) for s in (-1,1)]
    go = lambda P, n: mix('#b8744c', '#eab87c', ss(n[:,1]*.5+n[:,2]*.5+np.sin(P[:,0]*30+P[:,1]*60)*.10, -.2, 1.0))
    ob = sculpt('nen', [(box((0,0,.010), 1.16,.415,.026,.018), '#3f86a8'), ([box((0,s*.415,.030), 1.21,.040,.036,.018) for s in (-1,1)]+[box((s*1.175,0,.030), .040,.45,.036,.018) for s in (-1,1)], go), ([ball((s*1.175,t*.415,.062), .030) for s in (-1,1) for t in (-1,1)], '#ffd060'),
        (box((-.45,-.245,.040), .62,.062,.012,.012), '#2f6e90'), ([box((x,OY,.036), .180,.180,.008,.008) for x in (O1,O2)], '#cfe8f2'), (vien(O1,0), '#ffd878'), (vien(O2,0), '#ffd878')], .0125, tris_max=3000)
    ma = sculpt('ma', [([ell((O1-.04,OY-.01,.044), .072,.085,.004), ell((O1+.04,OY-.01,.044), .072,.085,.004), ell((O1+.055,OY+.115,.044), .042,.020,.004,(0,0,24))], '#b0d4e4')], .008, tris_max=260, clay_amp=0)
    c4 = chu('so', '4', .30, .006, (O2, OY-.095, .043), '#b0d4e4')
    dau = [chu('cong', '+', .30, .022, ((O1+O2)/2, OY-.105, .036), '#fff2c8', hi='#ffffff'), chu('bang', '=', .30, .022, ((O2+KQ)/2-.035, OY-.105, .036), '#fff2c8', hi='#ffffff')]
    sao8 = sculpt('sao', [(extr(star(.285,.215,12), .020, (KQ,OY-.02,.040)), '#f2a83c'), (cyl((KQ,OY-.02,.040), (KQ,OY-.02,.062), .200, .194), '#fff6dc')], .010, tris_max=900)
    N = [fuse('nen', [ob, ma, c4]+dau+[sao8]), chu('hoi', '?', .34, .020, (KQ, OY-.135, .062), '#7cb4cc'), chu('bay', '7', .44, .034, (KQ, OY-.165, .062), '#d8402c', hi='#ff7a48')]
    for o in N[1:]: ghim(o, (KQ, OY-.02, .07))
    for k in range(7): x = -.99+.18*k+(.02 if k > 2 else -.02); N.append(sculpt(f't{k+1}', tao(x, -.252, .072, .046), .0058, tris_max=230, pivot=(x,-.252,.072)))
    return N
def ghim(ob, p):      # đặt gốc xoay của chữ vào giữa ô
    ob.data.transform(Matrix.Translation(-KBv(p))); ob.location = KBv(p); return ob
def KBv(p): return Vector((p[0], -p[2], p[1]))
def manh(vien_, mau): return [(box((0,0,0), .165,.165,.014,.014), vien_), (box((0,0,.010), .143,.143,.009,.008), mau)]
@P('manhtao')
def f():      # mảnh của Mây: ba quả táo vẽ
    return [sculpt('the', manh('#7a68b4', CR), .0075, tris_max=700)]+[sculpt(f'tao{k+1}', tao(x, y, .024, .050), .0056, tris_max=300, pivot=(x,y,.02)) for k, (x, y) in enumerate(((-.066,-.060), (.066,-.060), (0,.050)))]
@P('manhbon')
def f():      # mảnh của Tí: số bốn
    return fuse('the', [sculpt('the', manh('#e07a3c', CR), .0075, tris_max=700), chu('so', '4', .30, .016, (0, -.098, .018), '#2f7aa4', hi='#58a8cc')])
@P('votoan')
def f():      # vở mở dựng nghiêng trên giá: ba táo + bốn táo = ?
    ob = sculpt('vo', [(box((0,0,0), .285,.140,.010,.008), '#e8785c'), ([box((s*.139,0,.012), .134,.128,.008,.006) for s in (-1,1)], CR), ([box((s*.139,-.105,.0205), .115,.0016,.0014,.001) for s in (-1,1)], '#a8c4e0')], .0058, tris_max=1000, clay_amp=.0002)
    T = [t for x, y in ((-.225,.025),(-.165,.025),(-.195,-.040)) for t in tao(x, y, .022, .024)]+[t for x, y in ((.030,.025),(.090,.025),(.030,-.040),(.090,-.040)) for t in tao(x, y, .022, .024)]
    return fuse('vo', [ob, sculpt('tt', T, .0046, tris_max=1300), chu('c', '+', .13, .006, (-.078, -.045, .019), '#35507c'), chu('b', '=', .13, .006, (.158, -.045, .019), '#35507c'), chu('h', '?', .13, .006, (.225, -.045, .019), '#e07a3c')])
@P('butchi')
def f(): return sculpt('but', [(cap((-.085,0,0), (.070,0,0), .0125, .0125), '#f2a83c'), (cap((.072,0,0), (.104,0,0), .0118, .0022), '#ffe2b8'), (ball((-.094,0,0), .0140), '#f08a94')], .0046, tris_max=360)
# ── gấp thuyền: tờ giấy, gấp đôi, cái mũ, chiếc thuyền
def thuyen(c, c2, s=1.0, oy=0):
    q = lambda pts: [(x*s, y*s+oy) for x, y in pts]
    than = [extr(q([(-.175,.092), (-.105,0), (.105,0), (.175,.092)]), .008*s, (0,0,e*.028*s), (e*20,0,0)) for e in (-1,1)]+[ell((0,oy+.014*s,0), .100*s,.014*s,.030*s)]
    return [(than, grad(c2, c, 0, .10*s)), ([extr(q([(-.082,.030), (0,.190), (.082,.030)]), .012*s)], grad(c, '#ffffff', .02, .24*s))]
G1, G2 = '#58b0d8', '#2f7eb0'
@P('gap')
def f():
    A_ = [sculpt('to', [(box((0,.006,0), .165,.005,.165,.003), '#6cc0e4'), ([box((0,.0115,0), .163,.0012,.0024,.001), box((0,.0115,0), .0024,.0012,.163,.001)], G2)], .0058, tris_max=420, clay_amp=.0002),
          sculpt('doi', [(box((0,.008,0), .165,.006,.084,.003), '#6cc0e4'), (box((0,.018,-.004), .163,.0035,.080,.002,(4,0,0)), '#9cdcf0')], .0058, tris_max=420, clay_amp=.0002),
          sculpt('mu', [([extr([(-.135,.036), (0,.185), (.135,.036)], .010, (0,0,e*.014), (e*-9,0,0)) for e in (-1,1)], grad(G2, '#8cd4ee', .02, .19)), ([box((0,.020,e*.034), .150,.018,.004,.003,(e*10,0,0)) for e in (-1,1)], '#a8e2f4')], .0062, tris_max=700),
          sculpt('thuyen', thuyen('#6cc0e4', G2), .0066, tris_max=900)]
    return A_
for n_, c, c2 in (('thuyencom', '#f88aa4', '#d8587c'), ('thuyenvang', '#ffd45c', '#e8a02c'), ('thuyencam', '#ff9a68', '#e0683c')):
    P(n_)(lambda c=c, c2=c2: sculpt('thuyen', thuyen(c, c2), .0066, tris_max=800))
@P('giaynhau')
def f():      # tờ giấy gấp sai của Cốm: xiên xẹo, chưa thành hình
    return sculpt('giay', [(extr([(-.13,-.08), (.10,-.10), (.15,.05), (-.02,.10), (-.12,.06)], .010, (0,0,0), (0,0,0)), '#f88aa4'), (extr([(-.13,-.08), (.03,-.03), (-.02,.10), (-.12,.06)], .012, (0,0,.010), (6,14,0)), '#ffb8c8'), (extr([(.10,-.10), (.15,.05), (.03,.02)], .010, (0,0,.014), (-8,-16,0)), '#e86c8c')], .0062, tris_max=600)
P.run()
