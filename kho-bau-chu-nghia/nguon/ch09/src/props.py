# đồ vật chương 9
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch09/src/_raw/props')
VANG = metal('#f2b430', '#fff4a8', '#c47a28')
LUA = lambda P, n: mix('#ffcf38', mix('#ff9420', '#ee4c18', ss(P[:,1], .12, .30)), ss(P[:,1]+np.abs(P[:,0])*.3, .03, .15))
def thoi(k=1.0, c=(0,0,0)):      # thỏi vàng hình thang, đáy ở y 0
    w, h, d = .150*k, .098*k, .078*k; return extr([(-w,0), (w,0), (w*.80,h), (-w*.80,h)], d, (c[0], c[1], c[2]))
def tranh():      # lò gạch có cửa kính, thỏi vàng sáng bên cạnh
    return [(ell((0,.055,-.004), .235,.235,.010), grad('#d8eef4', '#94d0ea', -.16, .28)), ([extr([(-.20,-.09), (-.13,.10), (-.08,.02), (-.02,-.09)], .006, (0,0,.004)), extr([(0,-.09), (.10,.13), (.20,-.09)], .006, (0,0,.004))], '#9cb8d8'), ([extr([(-.155,.030), (-.13,.10), (-.103,.055)], .008, (0,0,.005)), extr([(.068,.060), (.10,.13), (.132,.060)], .008, (0,0,.005))], '#ffffff'), (ell((0,-.150,-.002), .238,.100,.010), '#8cc860'),
        ([ell((-.055,-.035,.008), .085,.085,.020), ell((-.055,.045,.008), .050,.050,.016), box((-.055,.105,.010), .021,.055,.012,.008)], '#e8a070'), (box((-.055,.160,.012), .030,.010,.016,.006), '#eceae2'), (box((-.055,-.112,.012), .100,.014,.022,.008), '#c0ccd6'),
        (ell((-.055,-.035,.022), .050,.050,.010), '#6a3c40'), (ring((-.055,-.035,.028), .050, .010, axis='z'), '#3f7f9c'), ([ell((-.055,-.045,.030), .024,.030,.008), ell((-.050,-.018,.030), .010,.020,.006)], '#ffa63c'),
        (extr([(-.056,0), (.056,0), (.044,.042), (-.044,.042)], .022, (.120,-.135,.018)), '#f8bc34'), ([extr(star(.024,.010), .008, (.120,-.050,.016)), extr(star(.016,.007), .008, (.175,-.080,.016)), extr(star(.014,.006), .008, (.070,-.075,.034))], '#fff0a0')]
trang5(P, 9, tranh)
def tao():
    v = sculpt('vang', [(thoi(), VANG), (extr(star(.030,.013), .004, (0,.049,.0785)), '#fff2b0')], .0055, tris_max=700, clay_amp=.0004)
    d = sculpt('den', [(thoi(), lambda P, n: mix(mix('#4c4658', '#7c7488', ss(n[:,1]*.7+n[:,2]*.4, -.2, .9)), '#a87850', ss(nz3(P, 22), .25, .6)*.7)), (extr(star(.030,.013), .004, (0,.049,.0785)), '#6c6070')], .0055, tris_max=700, clay_amp=.0012); return [v, d]
for k in (1, 2, 3): P(f'thoi{k}')(tao)
@P('kinh')
def f():      # tấm kính tròn trên cửa lò
    k = sculpt('mat', [(cyl((0,0,-.006), (0,0,.006), .318), '#ffe2b8')], .010, tris_max=260, clay_amp=0); vmat(k, 'glassy')
    return [k, sculpt('net', [([cap((-.17,.10,.012), (-.05,.22,.012), .008), cap((-.12,.06,.012), (-.07,.11,.012), .006)], '#ffffff')], .006, tris_max=160, clay_amp=0)]
@P('lua')
def f():      # ba ngọn lửa trong lò, gốc ở y 0
    def ngon(n, x, s, z): return sculpt(n, [([ell((x,.085*s,z), .075*s,.095*s,.020), cap((x,.13*s,z), (x+.022*s,.285*s,z), .045*s,.006)], LUA)], .0075, tris_max=360, clay_amp=0, ao=0, pivot=(x,0,z))
    than = sculpt('than', [([ell((-.15+.075*k,.018,.012), .046,.030,.030) for k in range(5)], lambda P, n: mix('#5c3c40', '#ff7a3c', ss(nz3(P, 26), -.1, .5)))], .009, tris_max=360, clay_amp=0, ao=0)
    return [ngon('f1', -.125, .80, 0), ngon('f2', 0, 1.25, -.022), ngon('f3', .13, .88, .004), than]
@P('bang')
def f():      # bảng con dựng trên bàn: 5 + 3 = 7 (sai) rồi thành 8 (đúng)
    kh = sculpt('khung', [(box((0,.215,-.010), .345,.205,.012,.008), '#2f6c66'), ([box((0,.215+s*.205,0), .365,.020,.022,.010) for s in (-1,1)]+[box((s*.350,.215,0), .020,.215,.022,.010) for s in (-1,1)], wood('#e0ac74', '#b07c54', 40)), ([cap((s*.20,.38,-.03), (s*.20,.012,-.17), .013) for s in (-1,1)], '#b07c54')], .0075, tris_max=1200)
    bt = chu('baitoan', '5 + 3 =', .17, .008, (-.090, .165, .002), '#fffdf4'); s7 = chu('so7', '7', .17, .008, (.215, .165, .002), '#fffdf4'); s8 = chu('so8', '8', .17, .010, (.215, .165, .002), '#ffe07a')
    x = sculpt('gach', [([cap((.222,.058,.014), (.288,.118,.014), .0105), cap((.288,.058,.014), (.222,.118,.014), .0105)], '#ff6a54')], .006, tris_max=260, clay_amp=0); t = sculpt('tich', [([cap((.215,.082,.014), (.240,.056,.014), .010), cap((.240,.056,.014), (.300,.118,.014), .010)], '#8cec6c')], .006, tris_max=260, clay_amp=0)
    for o in (bt, s7, s8, x, t): pass
    return [kh, bt, s7, s8, x, t]
@P('phan')
def f(): return sculpt('phan', [(cap((-.035,.012,0), (.035,.012,0), .012), '#fffdf4')], .004, tris_max=160)
P.run()
