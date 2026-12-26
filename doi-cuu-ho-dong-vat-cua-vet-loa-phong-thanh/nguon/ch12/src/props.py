import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch12/src/_raw/props')
M = .60   # một mét ở khu tháp gỗ
@P('cot', elev=8, azim=-20)   # cột đo: mỗi khúc màu là một mét, v1..v4 là vòng vàng ở vạch
def f():
    c = ('#e8604c', '#fff6e2'); s = [([cyl((0, k*M, 0), (0, (k+1)*M, 0), .042)], c[k % 2]) for k in range(5)]+[([cyl((0, k*M/2-.008, 0), (0, k*M/2+.008, 0), .0445)], '#5a4a5c') for k in range(1, 10)]+[(ell((0, 5*M+.03, 0), .065, .065, .065), '#ffc83c'), ([cyl((0, 0, 0), (0, .05, 0), .12, .10)], '#c8b8a4')]
    out = [sculpt('cot', s, .010, tris_max=1500)]
    for k in range(1, 5):   # tấm vạch có chấm đếm
        n = k; b = [(box((.13, k*M, 0), .085, .050, .012, .012), '#ffc83c')]+[(ell((.13+(i-(n-1)/2)*.036, k*M, .013), .0135, .0135, .006), '#8a3c2c') for i in range(n)]+[(ring((0, k*M, 0), .050, .014, 'y'), '#ffc83c')]
        out.append(sculpt(f'v{k}', b, .0046, tris_max=700, pivot=(0, k*M, 0)))
    return out
def canh(P_, n): return mix('#7c5a48', '#c8a078', ss(n[:, 1], -.2, .9))
@P('nhanh', elev=5, azim=-10)   # nhánh keo: gai trắng dài, từng cụm lá li ti; la1..la3 sẽ bị cuốn mất
def f():
    th = lambda p, d: cap(p, (p[0]+d[0], p[1]+d[1], p[2]+d[2]), .0058, .0016)
    s = [([cap((.60, .10, 0), (.30, .06, 0), .026, .018), cap((.30, .06, 0), (0, 0, 0), .018, .009), cap((.34, .065, 0), (.20, -.09, .04), .012, .007), cap((.42, .08, 0), (.26, .20, -.03), .012, .007)], canh), ([th(p, d) for p, d in (((.05, .01, 0), (.03, .10, .02)), ((.10, .02, 0), (.02, -.10, .03)), ((.18, .035, 0), (.02, .11, .01)), ((.24, .05, 0), (.0, -.10, -.02)), ((.23, -.05, .03), (.06, -.08, .02)), ((.31, .17, -.02), (.05, .09, .02)), ((.40, .075, 0), (.03, -.10, .02)))], '#fffaf0')]
    la = lambda x, y, z, r=1: [ell((x+a*.030*r, y+b*.026*r, z+.012*math.cos(a*9)), .030*r, .0095, .015, (0, a*20, b*28)) for a in (-1.4, -.5, .5, 1.4) for b in (-1, 1)]; g = lambda P_, n: mix('#3c8a50', '#b8e068', ss(n[:, 1]*.7+n[:, 2]*.6, -.3, 1))
    s += [([la(.48, .17, .02, 1.3), la(.55, .06, .05, 1.3)], g)]
    return [sculpt('nhanh', s, .0052, tris_max=2400)]+[sculpt(nm, [(la(*p, 1.25), g)], .0046, tris_max=700, pivot=p) for nm, p in (('la1', (.005, .012, .015)), ('la2', (.19, -.09, .05)), ('la3', (.25, .205, -.02)))]
@P('so7', elev=0, azim=0)   # biển tròn: luôn là bảy đốt
def f():
    b = [([cyl((0, 0, -.022), (0, 0, .022), .20)], '#3c80a6'), ([cyl((0, 0, .010), (0, 0, .032), .165)], '#fff6e2'), ([box((0, .075, .036), .070, .020, .012, .008), cap((.056, .070, .036), (-.012, -.088, .036), .0195, .0205)], '#e0604c'), (ring((0, 0, 0), .195, .020, 'z'), '#ffc83c')]
    return sculpt('so7', b, .0066, tris_max=1700)
@P('thuoc', elev=6, azim=-10)   # cây thước ba mươi xăng-ti-mét, đúng tỉ lệ với cổ hươu khổng lồ (dài .2)
def f():
    s = [(box((0, .10, 0), .026, .10, .006, .004), '#ffc83c')]+[(box((-.026+w/2, .20*k/30, .0062), w/2, .0010, .0012, .0005), '#6a3c2c') for k in range(1, 30) for w in ((.022 if k % 10 == 0 else .016 if k % 5 == 0 else .010),)]
    return sculpt('thuoc', s, .0022, tris_max=1500)
P.run()
