import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch21/src/_raw/props')
X = -.115; PC = (X+.0265, .104, -.0045)
O = [(-.0070, .0205), (.0075, .0200), (-.0135, .0065), (.0008, .0062), (.0145, .0055), (-.0080, -.0085), (.0070, -.0092), (-.0002, -.0225)]
CAM = lambda P_, n: mix(mix('#f0702c', '#ffb050', ss(n[:, 1]+n[:, 2]*.4, -.5, .7)), '#fff0c0', ss(n[:, 1]*.7+n[:, 2]*.6-n[:, 0]*.3, .88, 1.0)*.9)
def be(c, s, yaw=0, rz=0, col='#f8c04c', c2='#c87a30'):   # một bé cá ngựa tí hon, đuôi cong: cao s, tâm c
    R = rotm((0, yaw, rz)); at = lambda x, y, z=0: tuple(np.array(c)+R @ (np.array([x, y-.5, z])*s)); D = lambda pts: [cap(at(*p[:2]), at(*q[:2]), p[2]*s, q[2]*s) for p, q in zip(pts[:-1], pts[1:])]
    sp = [(.02-.115*math.sin(t)*(1-t/9), .175+.115*math.cos(t)*(1-t/9)-.02, .050-.0045*t) for t in np.linspace(math.pi*.0, math.pi*1.75, 9)]; sp = [(.02+(x-.02)*-1, y, r) for x, y, r in sp]
    b = D([(.02, .84, .085), (-.03, .72, .075), (.00, .60, .125), (.00, .48, .115), (-.03, .36, .075), (-.02, .27, .058)]+[(x-.0, y, r) for x, y, r in sp])
    return [(b, lambda P_, n: mix(mix(c2, col, ss(n[:, 1]+n[:, 2]*.6, -.7, .4)), '#fff0c0', ss(nz3(P_, 30/s, 3), .3, .7)*.5)), ([ell(at(.07, .87), .15*s, .125*s, .11*s, (0, yaw, 0)), *D([(.16, .85, .060), (.36, .80, .046)]), cap(at(.0, .96), at(-.05, 1.03), .045*s, .035*s)], lambda P_, n: mix(c2, mix(col, '#fff0c0', .3), ss(n[:, 1]+n[:, 2]*.6, -.9, .2))), ([ell(at(-.15, .50), .075*s, .10*s, .022*s, (0, yaw, 0))], '#fff0c0'), ([ell(at(.115, .895, q*.095), .052*s, .056*s, .035*s, (0, yaw, 0)) for q in (1, -1)], '#2c1c24')]
@P('trung', elev=5, azim=0)
def f():   # tám trứng cam nằm đúng tám ô
    return [sculpt(f't{i+1}', [([ell((PC[0]+a, PC[1]+b, PC[2]), .0050, .0056, .0050, (0, 0, 20*(i % 3)))], CAM)], .0007, tris_max=260, pivot=(PC[0]+a, PC[1]+b, PC[2])) for i, (a, b) in enumerate(O)]
@P('phoi', elev=5, azim=0)
def f():   # tám bé lớn dần trong túi
    return [sculpt(f'b{i+1}', be((PC[0]+a, PC[1]+b, PC[2]+.001), .0150, (0, 180)[i % 2], (8, -10, 4)[i % 3]), .00032, tris_max=620, pivot=(PC[0]+a, PC[1]+b, PC[2])) for i, (a, b) in enumerate(O)]
@P('chum')
def f():   # một chùm trứng mẹ chuyển sang
    return [sculpt('chum', [([ell((a, b, c), .030, .034, .030) for a, b, c in ((-.030, 0, .008), (.030, .010, 0), (.002, .046, .004), (.004, -.040, .010))], CAM)], .0042, tris_max=900)]
@P('top', elev=8, azim=-10)
def f():   # một tốp năm bé mới sinh
    s = []
    for k, (c, y, z) in enumerate((((-.17, .04, .02), 10, 6), ((.02, .13, -.03), -14, -8), ((.19, .01, .03), 172, 5), ((-.05, -.13, .04), 196, -6), ((.12, -.17, -.02), 8, 10))): s += be(c, .130, y, z, *(('#f8c04c', '#c87a30'), ('#f49a50', '#b85a30'), ('#ffd468', '#c88a38'))[k % 3])
    return [sculpt('top', s, .0031, tris_max=3300)]
P.run()
