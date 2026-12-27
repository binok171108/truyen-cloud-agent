# đồ vật chương 28
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch28/src/_raw/props')
_tube = tube
def tube(pts, r, r1=None): return [cap(pts[i], pts[i+1], r[i], r[i+1]) for i in range(len(pts)-1)] if isinstance(r, list) else _tube(pts, r, r1)
LAT = lambda Q, n: mix('#d8a850', '#fff0b4', ss(n[:,1]*.5+n[:,2]*.5, -.4, .8))
CO_ = lambda y0, h: (lambda Q, n: mix(mix('#2f9a4c', '#58c050', ss(nz3(Q, 40), -.4, .4)), '#c8f070', ss(Q[:,1], y0+h*.35, y0+h)))
def tranh():      # chú nghé bước trên cầu gỗ theo bó cỏ xanh, trái tim nhỏ phía trên
    NG, KE = '#a88c84', '#f4e2d0'
    return [(ell((0,.055,-.004), .235,.235,.010), grad('#fdf0cc', '#94d4ea', -.10, .24)), (ell((0,-.150,-.002), .238,.100,.010), '#8cc860'), (ell((-.02,-.175,.004), .175,.055,.010), '#5cb4d8'),
        ([box((-.02,-.095,.012), .185,.013,.014,.005)]+[box((x,-.140,.010), .010,.040,.010,.004) for x in (-.14,-.02,.10)], '#c8884c'), ([ell((-.055,-.005,.016), .078,.050,.024), cap((-.005,.015,.018), (.032,.040,.022), .030,.028)]+[cap((x,-.03,.016), (x,-.074,.016), .015,.013) for x in (-.110,-.080,-.028,.002)], NG),
        (ell((.045,.058,.026), .040,.036,.026), NG), (ell((.072,.044,.036), .024,.019,.018), KE), ([ell((.010,.070,.024), .024,.010,.008,(0,0,-18)), ell((.068,.096,.020), .010,.020,.008,(0,0,-20))], '#8c7474'), ([ball((.050,.068,.052), .0062)], '#33283a'), (cap((-.128,.010,.014), (-.150,-.045,.014), .006, .009), '#6a5650'),
        ([cap((.128+q*.004,-.080,.022), (.128+q*.016,.000+(-.010 if q % 2 else .006),.020+.004*(q%2)), .009, .003) for q in (-2,-1,0,1,2)], '#4fb04c'), (cap((.112,-.050,.034), (.144,-.050,.034), .0065), '#ffd87c'),
        ([ell((-.078,.150,.010), .021,.018,.009,(0,0,-38)), ell((-.052,.150,.010), .021,.018,.009,(0,0,38)), ell((-.065,.136,.010), .015,.015,.009)], '#f2708c'), ([ell((.10,.17,.004), .040,.016,.007), ell((.13,.182,.004), .028,.016,.007)], '#ffffff')]
trang5(P, 28, tranh)
@P('bo')
def f():      # bó cỏ non, thắt ngang bằng sợi lạt mềm
    r = np.random.default_rng(3); L = []
    for k in range(34):
        a = k*2.4; q = math.sqrt((k+.5)/34); x, z = math.cos(a)*q, math.sin(a)*q; hh = r.uniform(.25,.33); L.append(tube([(x*.070,.004,z*.060), (x*.046,.105,z*.042), (x*.085,.195,z*.070), (x*(.135+.03*r.random()),hh,z*.100+.01)], [.0085,.0085,.0075,.0022]))
    return sculpt('bo', [([ell((0,.10,0), .046,.10,.042), ell((0,.18,0), .062,.07,.052)], '#3fa850'), (L, CO_(0, .32)), ([ring((0,.105,0), .058, .0095, axis='y')], LAT), ([tube([(.006,.105,.060), (.040,.130,.072), (.034,.098,.074), (.004,.105,.064)], .0055), tube([(-.006,.105,.060), (-.040,.128,.070), (-.036,.098,.072), (-.004,.105,.064)], .0055), cap((.004,.103,.064), (.028,.062,.072), .0055, .004), cap((-.004,.103,.064), (-.022,.060,.072), .0055, .004)], LAT)], .0055, tris_max=2300, clay_amp=.0004)
@P('dam')
def f():      # đám cỏ non ngon lành bên bờ kia
    r = np.random.default_rng(8); L = []
    for k in range(46): a = k*2.4; q = math.sqrt((k+.5)/46); x, z = math.cos(a)*q*.26, math.sin(a)*q*.13; hh = r.uniform(.13,.23); L.append(tube([(x,.0,z), (x*1.08,hh*.6,z*1.05), (x*1.22+r.uniform(-.03,.03),hh,z*1.2)], [.011,.009,.0025]))
    B = [(-.17,.17,.08), (.08,.16,.13), (.21,.18,.03)]
    return sculpt('dam', [([ell((0,.015,0), .27,.040,.14)], '#58b850'), (L, CO_(0, .23)), ([ell((x+.017*math.cos(a), y, z+.012*math.sin(a)+.01), .012,.009,.012) for x, y, z in B for a in np.arange(0,6.2,1.26)], '#ffffff'), ([ball((x,y+.006,z+.014), .009) for x, y, z in B], '#f8c040')], .0075, tris_max=2200, clay_amp=.0004)
@P('nhai')
def f():      # mấy cọng cỏ trong miệng Nghé
    return sculpt('nhai', [([tube([(s*.004,0,0), (s*.035,-.004,.014), (s*.075,-.028-.012*(k%2),.018)], [.0045,.0045,.0015]) for k, s in enumerate((-1,-.7,.6,1))], CO_(-.06, .06))], .0035, tris_max=420, clay_amp=0)
XOAN = lambda Q, n: mix('#c08c4c', '#f8dca0', ss(np.sin(Q[:,0]*150+np.arctan2(n[:,2], n[:,1])*2), -.4, .7))
@P('day')
def f():      # dây dắt: 'cang' kéo căng tới tay Bắp · 'chung' buông chùng · 'cuon' cuộn lại
    cang = sculpt('cang', [([cap((0,0,0), (.98,.13,-.04), .0115), ball((0,0,0), .020), ball((.98,.13,-.04), .018)], XOAN)], .0060, tris_max=700, clay_amp=0)
    n = 12; chung = sculpt('chung', [([tube([(.98*t,.13*t-.70*t*(1-t),-.04*t+.05*math.sin(t*5)*t*(1-t)*4) for t in np.linspace(0,1,n)], .0115), ball((0,0,0), .020), ball((.98,.13,-.04), .018)], XOAN)], .0060, tris_max=900, clay_amp=0)
    cuon = sculpt('cuon', [([ring((0,.018+.026*k,0), .105-.006*k, .0135, axis='y') for k in range(3)]+[tube([(.10,.018,.02), (.17,.014,.05), (.22,.014,.02)], [.0125,.0125,.011])], lambda Q, n: mix('#c08c4c', '#f8dca0', ss(np.sin(np.arctan2(Q[:,2], Q[:,0])*26), -.4, .7)))], .0065, tris_max=1100, clay_amp=0)
    return [cang, chung, cuon]
def tron(hx, hy, n=30, p=2.6): return [(hx*math.copysign(abs(math.cos(a))**(2/p), math.cos(a)), hy*math.copysign(abs(math.sin(a))**(2/p), math.sin(a))) for a in np.linspace(0, 2*math.pi, n, endpoint=False)]
def gai(hx, hy, n=13, k=.80): return [((hx if i % 2 == 0 else hx*k)*math.cos(math.pi*i/n+.12), (hy if i % 2 == 0 else hy*k)*math.sin(math.pi*i/n+.12)) for i in range(2*n)]
def bang(name, poly, poly2, vien, nen, duoi, chuA, chuB, muc, hinh, sz=.092, w=.42):      # một khung lời nói treo bằng hai sợi dây; gốc ở giữa khung
    day = [cap((s*.17,.13,-.004), (s*.17,.435,-.004), .0055) for s in (-1,1)]
    khung = sculpt('khung', [([extr(poly, .026, (0,0,0)), extr(duoi, .024, (0,0,0))], vien), ([extr(poly2, .016, (0,0,.012))], nen), (day, '#e8cc90')]+hinh, .0060, tris_max=2000, clay_amp=.0003)
    return [khung, join([chu('a', chuA, sz, .010, (0,.026,.020), muc, w_max=w), chu('b', chuB, sz, .010, (0,-.076,.020), muc, w_max=w)], 'chu')]
def tim(x, y, s, z=.024): return [ell((x-s*.42,y+s*.25,z), s*.62,s*.50,.012,(0,0,-40)), ell((x+s*.42,y+s*.25,z), s*.62,s*.50,.012,(0,0,40)), ell((x,y-s*.18,z), s*.42,s*.42,.012)]
@P('loi1')
def f(): return bang('loi1', tron(.265,.155), tron(.240,.132), '#f28cae', '#fff6ee', [(-.16,-.12), (-.05,-.14), (-.17,-.215)], 'Nghé ơi,', 'qua cầu nhé!', '#a83c64', [(tim(.205,.105,.034)+tim(-.215,.085,.022), '#f0587c')], .084, .41)
@P('loi2')
def f(): return bang('loi2', gai(.285,.185), gai(.252,.158), '#e0503c', '#ffe48c', [(.05,-.12), (.15,-.10), (.17,-.220)], 'Đi mau', 'lên!', '#a02c20', [([extr([(0,.050), (.030,.050), (.012,.012), (.034,.012), (-.012,-.052), (.002,-.006), (-.020,-.006)], .020, (.172,-.045,.024))], '#f0702c')], .096, .32)
@P('loi3')
def f(): return bang('loi3', [(-.255,-.135), (.225,-.150), (.262,.140), (-.228,.152)], [(-.228,-.112), (.203,-.125), (.235,.117), (-.205,.127)], '#4c6cae', '#dce8f8', [(-.02,-.13), (.09,-.13), (.10,-.215)], 'Tớ kéo', 'mạnh!', '#2c4484', [([tube([(-.19+.034*i,-.098+.007*(-1)**i,.024) for i in range(4)], .0085), tube([(.10+.030*i,-.104+.007*(-1)**i,.024) for i in range(4)], .0085)], '#d8a04c')], .096, .36)
@P('guong')
def f():      # bánh guồng nước tre, tâm quay ở gốc
    n = 12; A = [2*math.pi*k/n for k in range(n)]; TRE = lambda Q, m: mix('#b89a48', '#f4e4a0', ss(m[:,1]*.4+m[:,2]*.5+np.sin(np.hypot(Q[:,0],Q[:,1])*40)*.3, -.4, .8))
    return sculpt('banh', [([ring((0,0,s*.13), R, .022, axis='z') for s in (-1,1) for R in (1.12,.72)]+[cap((0,0,s*.10), (1.14*math.cos(a),1.14*math.sin(a),s*.13), .021, .018) for a in A for s in (-1,1)]+[cyl((0,0,-.17), (0,0,.17), .085, .085)], TRE), ([cap((1.10*math.cos(a+.10)+.05*math.sin(a),1.10*math.sin(a+.10)-.05*math.cos(a),-.20), (1.10*math.cos(a+.10),1.10*math.sin(a+.10),.20), .048) for a in A], lambda Q, m: mix('#5c9c54', '#c0dc80', ss(m[:,1]+m[:,2]*.4, -.5, .9)))], .0165, tris_max=4200, clay_amp=0)
P.run()
