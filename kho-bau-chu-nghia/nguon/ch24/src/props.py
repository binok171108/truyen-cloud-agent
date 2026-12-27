# đồ vật chương 24
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch24/src/_raw/props')
NAU, NAU1, NAU2 = '#a8623c', '#c98452', '#7c4430'
TIM = [(math.sin(t)**3*1.0, (13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/16) for t in np.linspace(0, 2*math.pi, 26, endpoint=False)]
tim = lambda s, x, y, z, d=.010: extr([(a*s, b*s) for a, b in TIM], d, (x,y,z))
def vi_nho(x, y, z, s=1.0, r=0):      # chiếc ví nâu nhỏ nhìn thẳng, dùng trong tranh
    return [(box((x,y,z), .046*s,.033*s,.010,.008,(0,0,r)), NAU), (box((x,y+.012*s,z+.006), .047*s,.018*s,.010,.007,(0,0,r)), NAU1), (ball((x,y-.004*s,z+.017), .0085*s), '#f4c64c')]
def mat_nguoi(x, y, z, r, toc, ao, bui=False, s=1.0, dai=False):      # đầu và thân nhỏ trong tranh
    L = [(ell((x,y-r*1.75,z-.004), r*1.05,r*1.0,.014), ao), (ell((x,y+r*.20,z-.008), r*1.12,r*1.06,.013), toc), (ell((x,y-.08*r,z+.010), r*.92,r*.84,.022), '#fde0c8'), (ell((x-.1*r*s,y+r*.70,z+.016), r*.86,r*.34,.020,(0,0,-8*s)), toc), ([ell((x+k*r*.36,y-.05*r,z+.031), r*.105,r*.15,.006) for k in (-1,1)], '#3a3040'), ([ell((x+k*r*.58,y-r*.34,z+.028), r*.14,r*.085,.004) for k in (-1,1)], '#f7a0a0'), (tube([(x-r*.18,y-r*.34,z+.031), (x,y-r*.43,z+.031), (x+r*.18,y-r*.34,z+.031)], r*.055), '#b8504c')]
    if dai: L += [([cap((x+k*r*.92,y+r*.10,z-.004), (x+k*r*1.02,y-r*1.75,z+.004), r*.30, r*.20) for k in (-1,1)], toc)]      # tóc dài qua vai
    return L+([([ball((x+k*r*.82,y+r*.98,z), r*.40) for k in (-1,1)], toc)] if bui else [])
def tranh():      # Cốm và Mẹ đưa ví nâu, trái tim sáng bên trên
    return [(ell((0,.055,-.004), .235,.235,.010), grad('#fff0c8', '#a4d8ec', -.16, .28)), (ell((0,-.150,-.002), .238,.100,.010), '#e8c890')]+mat_nguoi(-.095, .045, .010, .062, '#5c3f36', '#4a4655', dai=True)+mat_nguoi(.095, -.005, .010, .054, '#2c2634', '#f79ab8', True)+vi_nho(0, -.098, .030, 1.05)+[(tim(.040, 0, .155, .010), '#f0586c')]
trang5(P, 24, tranh)
@P('vi')
def f():      # chiếc ví nâu đóng kín, nằm ngửa trên đất: nắp, đường chỉ, khuy vàng
    return sculpt('vi', [(box((0,.022,0), .140,.022,.098,.018), lambda P, n: mix(NAU2, NAU, ss(P[:,1], .0, .03))), (box((0,.043,-.022), .143,.010,.080,.010), lambda P, n: mix(NAU, NAU1, ss(n[:,1], .3, 1.))), (box((0,.050,.052), .034,.009,.036,.009), NAU2), ([tube([(-.128,.054,.042), (-.128,.054,-.088), (.128,.054,-.088), (.128,.054,.042)], .0030)], '#ffe0a8'), ([ell((0,.060,.064), .017,.010,.017)], '#ffd458')], .0056, tris_max=1500)
def the(name, dong, vien, hinh):      # tấm bảng gỗ có tranh và chữ, đứng trên mặt ghế đá
    hx, hy = .235, .285; than = sculpt('go', [(box((0,hy,0), hx,hy,.016,.022), vien), (box((0,hy,.008), hx-.022,hy-.022,.014,.014), '#fffaf0'), (box((0,.375,.016), hx-.042,.158,.010,.012), grad('#fff0cc', '#bfe4f0', .22, .52))]+hinh, .0068, tris_max=3000, clay_amp=0)
    sz = min(.092, .092*.40/max(rong(d, .092) for d in dong)); n = len(dong)
    return fuse(name, [than]+[chu(f'c{i}', d, sz, .010, (0, .130+((n-1)/2-i)*sz*1.02-sz*.30, .021), INK) for i, d in enumerate(dong)])
@P('cach1')
def f():      # giữ lấy: ví thò trong túi quần xanh
    vz = [(box((.0,.405,.030), .078,.056,.012,.012,(0,0,8)), NAU), (box((-.003,.428,.036), .080,.026,.012,.010,(0,0,8)), NAU1), (ball((-.0,.412,.050), .011), '#f4c64c')]
    tui = [(extr([(-.115,.12), (.115,.12), (.105,-.05), (0,-.105), (-.105,-.05)], .026, (0,.335-.03,.046)), '#4a8cb8'), (tube([(-.100,.398,.066), (.100,.398,.066)], .006), '#ffe0a8'), (tube([(-.095,.395,.064), (-.088,.268,.064), (0,.222,.064), (.088,.268,.064), (.095,.395,.064)], .0040), '#d4ecf6')]
    return the('cach1', ('Giữ lấy',), '#4f9ac4', vz+tui)
@P('cach2')
def f():      # để lại chỗ cũ: ví nằm dưới chân ghế đá
    h = [(box((0,.255,.022), .185,.030,.008,.010), '#c8b084'), (box((0,.405,.034), .135,.017,.020,.010), '#b8c8d8'), ([box((s*.088,.335,.030), .022,.055,.016,.008) for s in (-1,1)], '#94a8bc')]+vi_nho(.0, .298, .040, 1.25)+[([ell((-.14,.285,.034), .020,.010,.006,(0,0,30)), ell((.150,.282,.034), .018,.010,.006,(0,0,-20))], '#e87a48')]
    return the('cach2', ('Để lại', 'chỗ cũ'), '#f2a03c', h)
@P('cach3')
def f():      # đưa Mẹ cùng trả: Mẹ và Cốm cầm ví, trái tim
    return the('cach3', ('Đưa Mẹ', 'cùng trả'), '#4fae84', mat_nguoi(-.088, .432, .026, .054, '#5c3f36', '#4a4655', dai=True)+mat_nguoi(.092, .395, .026, .046, '#2c2634', '#f79ab8', True)+vi_nho(.004, .282, .050, 1.05)+[(tim(.030, .010, .490, .024), '#f0586c')])
@P('nghi')
def f():      # bóng nghĩ hình mây, bên trong là ổ bánh thơm
    may = sculpt('may', [([ell((0,.30,0), .200,.135,.030), ball((-.135,.33,-.004), .075), ball((.135,.335,-.004), .078), ball((-.055,.405,-.004), .080), ball((.065,.400,-.004), .076), ball((-.10,.225,-.004), .062), ball((.10,.225,-.004), .066), ball((0,.205,-.004), .062)], lambda P, n: mix('#dcecf8', '#ffffff', ss(n[:,1]+n[:,2], -.4, .6))), (ell((-.045,.105,0), .036,.030,.022), '#ffffff'), (ell((-.075,.045,0), .022,.019,.016), '#ffffff'),
        (ell((0,.300,.050), .125,.062,.042,(0,0,8)), lambda P, n: mix('#b8662c', '#f6bc70', ss(n[:,1]+n[:,2]*.5, -.3, 1.0))), ([cap((x-.018,.340+x*.12,.080), (x+.022,.290+x*.12,.092), .0080, .0060) for x in (-.060,0,.060)], '#ffe8b8'), ([tube([(x,.385,.05), (x+.012,.405,.05), (x-.006,.425,.05)], .0055) for x in (-.05,.03)], '#f2c8a0')], .0082, tris_max=2300, clay_amp=0)
    return may
P.run()
