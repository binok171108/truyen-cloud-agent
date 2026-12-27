# đồ vật chương 2
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch02/src/_raw/props')
THEP = metal('#9fb0c2', '#f4faff', '#6c7e96')
def tranh():      # bà cụ mài sắt bên tảng đá, cây kim sáng phía trên
    return [(ell((0,.055,-.004), .235,.235,.010), grad('#d8eef4', '#94d0ea', -.16, .28)), (ell((0,-.150,-.002), .238,.100,.010), '#8cc860'), ([ell((-.12,.20,.004), .050,.020,.008), ell((-.08,.215,.004), .036,.020,.008)], '#ffffff'),
        (ell((-.02,-.115,.010), .130,.052,.018), '#b8c4d0'), ([ell((-.05,.005,.014), .070,.085,.020), ell((.025,-.045,.022), .055,.020,.014,(0,0,-28))], '#a8674c'), (ball((-.045,.105,.016), .050), '#f6d2b4'), ([ell((-.050,.128,.012), .056,.036,.040), ball((-.092,.150,.010), .024)], '#d8dce6'), ([ball((-.062,.102,.062), .0065), ball((-.024,.102,.062), .0065)], '#3a3444'),
        (cap((-.09,-.060,.036), (.105,-.085,.036), .010, .004), '#7c90a8'), (cap((.075,.075,.012), (.165,.175,.012), .0085, .0025), '#ffffff'), ([extr(star(.024,.010), .008, (.175,.105,.016)), extr(star(.017,.007), .008, (.100,.185,.016))], '#ffd45c')]
trang5(P, 2, tranh)
@P('sat')
def f():      # thanh sắt nằm ngang: 'to' = thanh thô, 'nhon' = thân mài nhọn, 'kim' = cây kim sáng
    to = sculpt('to', [(cap((-.23,0,0), (.21,0,0), .046, .042), lambda P, n: mix(THEP(P, n), '#c08868', ss(nz3(P, 16), .1, .7)*.75))], .0070, tris_max=700)
    nh = sculpt('nhon', [([cap((-.23,0,0), (.02,0,0), .034, .030), cap((.02,0,0), (.27,0,0), .030, .004)], THEP)], .0060, tris_max=700)
    kim = sculpt('kim', [([cap((-.20,0,0), (.05,0,0), .0130, .0110), cap((.05,0,0), (.30,0,0), .0110, .0016)]+ring((-.215,0,0), .026, .0075, axis='z', n=18) if 0 else [cap((-.20,0,0), (.05,0,0), .0130, .0110), cap((.05,0,0), (.30,0,0), .0110, .0016), ring((-.222,0,0), .024, .0075, axis='z')], metal('#c4d2e0', '#ffffff', '#8c9cb4'))], .0040, tris_max=900)
    return [to, nh, kim]
@P('vo')
def f():      # quyển vở mở, có dòng chữ hiện dần
    bia = sculpt('bia', [(box((0,.010,0), .200,.010,.135,.006), '#4f9ab0'), ([box((s*.097,.024,0), .094,.008,.126,.006) for s in (-1,1)], '#fffdf4'), ([box((s*.097,.0325,-.090+.036*k), .078,.0012,.0022,.001) for s in (-1,1) for k in range(6)], '#a8c4e0')], .0045, tris_max=1500, clay_amp=.0002)
    r = np.random.default_rng(4); L = []
    for k in range(3):
        z = -.080+.036*k; pts = [(.030+.0088*i, .0345, z+(-.008 if i % 2 else .006)*r.uniform(.6,1.1)) for i in range(14)]; L.append(sculpt(f'dong{k+1}', [(tube(pts, .0026), '#35507c')], .0032, tris_max=420, clay_amp=0))
    xau = sculpt('xau', [(tube([(-.165+.0105*i, .0345, -.060+r.uniform(-.026,.030)) for i in range(13)], .0030), '#8a94a8'), (tube([(-.160+.012*i, .0345, .020+r.uniform(-.024,.028)) for i in range(11)], .0030), '#8a94a8')], .0036, tris_max=700, clay_amp=0)
    return [bia, xau]+L
@P('but')
def f(): return sculpt('but', [(cap((0,.030,0), (0,.200,0), .0105, .0105), '#f2a83c'), (cap((0,.004,0), (0,.030,0), .0022, .0100), '#ffe2b8'), (ball((0,.206,0), .0120), '#f08a94')], .0040, tris_max=420)
P.run()
