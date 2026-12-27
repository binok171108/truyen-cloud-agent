# đồ vật chương 25
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch25/src/_raw/props')
def tranh():      # bò con đứng yên trong chuồng rào kín, trời hoàng hôn, trăng non
    vang = grad('#8fb8e8', '#ffd0a0', .20, -.10)
    return [(ell((0,.055,-.004), .235,.235,.010), vang), (ell((0,-.150,-.002), .238,.100,.010), '#86c468'), (ball((.120,.190,.004), .030), '#fff4c4'),
        ([box((s*.150,.020,.004), .010,.120,.010,.004) for s in (-1,1)]+[box((0,.020,.000), .150,.105,.004,.002)], '#c89a72'), (extr([(-.200,.120),(.200,.120),(.120,.200),(-.120,.200)], .020, (0,0,.008)), '#e8705c'), (box((0,.122,.018), .200,.008,.010,.004), '#fff4e0'),
        (ell((.0,-.015,.018), .092,.075,.030), '#fff6e8'), ([ell((.055,.012,.040), .030,.028,.012), ell((-.060,-.020,.040), .026,.030,.012)], '#8a6a78'), (ell((-.010,.052,.040), .052,.050,.026), '#fff6e8'), (ell((.018,.072,.056), .020,.024,.012), '#8a6a78'), (ell((-.010,.028,.060), .038,.024,.014), '#ffc4b8'),
        ([ell((-.010+s*.062,.070,.036), .024,.012,.010,(0,0,s*-22)) for s in (-1,1)], '#e8b0a0'), ([cap((-.010+s*.026,.098,.040), (-.010+s*.036,.118,.040), .008,.004) for s in (-1,1)], '#f2d08c'), ([ball((-.010+s*.022,.056,.064), .0070) for s in (-1,1)], '#3a3444'),
        ([box((-.180+.045*k,-.105,.052), .019,.056,.007,.004) for k in range(9)], '#ffe6b0'), ([box((0,y,.044), .205,.008,.005,.003) for y in (-.078,-.128)], '#3f8fa0'), ([box((-.090+.090*k+.0,-.105,.054), .019,.058,.008,.004) for k in (1,)], '#f0a24c')]
trang5(P, 25, tranh)
def tam(ten, c0, c1, k):      # tấm ván: gốc ở giữa, mặt ván quay ra trước (+z), cao .80 rộng .33 dày .036
    @P(ten)
    def f():
        h, w = .40, .166; van = lambda P_, n: mix(c1, c0, ss(P_[:,1]+n[:,2]*.25, -.45, .45))
        T = [(-w,-h), (w,-h), (w,h-.09), (0,h), (-w,h-.09)]
        nut = [(-.07,.12), (.06,-.14), (.03,.22)][k]
        return sculpt('van', [(extr(T, .034, (0,0,0)), van), ([tube([(x+.010*math.sin(y*9+k), y, .0168) for y in np.linspace(-.36,q,9)], .0042) for x, q in ((-.110,.24),(-.045,.31),(.030,.33),(.105,.25))], c1), (ell((nut[0],nut[1],.017), .020,.030,.0055), '#c47c40'), ([ell((s*.085,y,.019), .013,.013,.007) for s in (-1,1) for y in (-.16,.20)], metal('#8fa4bc', '#eef6fa', '#6c7e96'))], .0085, tris_max=1300, clay_amp=.0003)
tam('van1', '#ffc468', '#e8983c', 0); tam('van2', '#ffb35c', '#e4883c', 1); tam('van3', '#ffd076', '#eaa444', 2)
@P('den')
def f():      # bóng đèn treo: gốc ở đầu dây trên; 'bong' = bóng thủy tinh (sáng, tắt bằng glow)
    duoi = sculpt('duoi', [(cap((0,0,0), (0,-.13,0), .008), '#4c5a78'), (cap((0,-.125,0), (0,-.175,0), .030, .036), '#3f8fa0'), (ring((0,-.180,0), .036, .008, axis='y'), '#f2b84c')], .0060, tris_max=420, clay_amp=0)
    bong = sculpt('bong', [(ell((0,-.262,0), .078,.088,.078), lambda P_, n: mix('#ffe49a', '#fffbe4', ss(n[:,1]*.5+n[:,2]*.5, -.2, .8)))], .0090, tris_max=420, pivot=(0,-.18,0), clay_amp=0)
    toc = sculpt('toc', [(cap((0,-.36,0), (0,-.364,0), .010), '#ffe49a')], .0040, tris_max=60, clay_amp=0)
    return [duoi, bong, toc]
@P('gangu')
def f():      # gà con nằm ngủ trong ổ rơm: mắt nhắm, đầu gục nhẹ; 'dau' gật được
    V, V1 = '#ffd848', '#f7b234'; long = lambda P_, n: mix(V1, mix('#ffd848', '#fff2a0', ss(n[:,1], .2, 1)), ss(n[:,1], -.8, .2))
    than = sculpt('than', [([ell((0,.082,-.010), .108,.084,.112), cap((0,.105,-.095), (0,.140,-.135), .036, .012)], long), ([ell((s*.098,.082,-.012), .026,.050,.066,(0,0,s*14)) for s in (-1,1)], V1)], .0085, tris_max=620)
    dau = sculpt('dau', [(ell((0,.178,.050), .080,.072,.074), long), ([cap((dx,.240,.046), (dx*2.4,.276,.040+dz), .012, .005) for dx, dz in ((-.010,0),(.004,-.01),(.014,.004))], V1), ([tube([(s*.036+.019*math.cos(a), .180+.012*math.sin(a), .1215-.35*abs(s*.036+.019*math.cos(a))**1.5) for a in np.linspace(math.pi*1.05, math.pi*1.95, 7)], .0040) for s in (-1,1)], '#4a302c'),
            (cap((0,.158,.112), (0,.150,.146), .017, .006), '#ff8c3c'), ([ell((s*.056,.156,.100), .014,.009,.008) for s in (-1,1)], '#ff9c84')], .0062, tris_max=900, pivot=(0,.12,.02), clay_amp=.0004)
    return [than, dau]
P.run()
