import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch33/src/_raw/props')
@P('muoi', elev=24, azim=-30)   # con muỗi phóng to: chân dài, vòi nhỏ, nhìn về +x
def f():
    b = [(ell((0, .050, 0), .016, .013, .012), '#6c5a7c'), (ball((.020, .054, 0), .0095), '#5a4868'), (cap((-.010, .048, 0), (-.052, .030, 0), .0085, .0045), lambda Q, n: mix('#5a4868', '#e8dcf0', ss(np.sin(Q[:, 0]*420), .2, .6))), (cap((.026, .050, 0), (.050, .034, 0), .0024, .0014), '#4a3850')]
    for s in (1, -1): b += [(tube([(x, .046, s*.006), (x*1.6, .058, s*.030), (x*2.6, .004, s*.046)], .0021), '#4a3850') for x in (.012, .001, -.010)]
    c = [(ell((-.022, .064, s*.016), .030, .0022, .010, (s*14, s*-14, -8)), '#cfe6f4') for s in (1, -1)]
    return [sculpt('than', b, .0022, tris_max=1100), sculpt('glassycanh', c, .0022, tris_max=260, pivot=(-.002, .058, 0))]
W2, H2 = 1.02, .76
@P('tamkinh', elev=0, azim=0)   # tấm kính khô, sạch: gần như trong suốt, vài vệt bóng chéo
def f():
    a = grid('glassk', lambda U, V_: np.stack([(U*2-1)*W2, (V_*2-1)*H2, 0*U], 1), 2, 2, '#bfe8f4', wrap=False)
    def vet(x0, w): return grid('glassv', lambda U, V_: np.stack([x0+(V_-.5)*.62+(U-.5)*w, (V_*2-1)*H2, 0*U+.006], 1), 2, 6, '#ffffff', wrap=False)
    return [a, fuse('glassvet', [vet(-.72, .10), vet(-.56, .035), vet(.80, .06)], (0, 0, 0))]
@P('suong', elev=0, azim=0)   # sương đọng: giọt nước ở mặt trước tấm kính
def f():
    r = random.Random(3); d = []
    for i in range(400):
        p = (r.uniform(-.92, .92), r.uniform(-.66, .66), r.choice((.026, .034, .046, .056)))
        if all(math.hypot(p[0]-q[0], p[1]-q[1]) > p[2]+q[2]+.03 for q in d): d.append(p)
    pr = [ell((x, y-.006, .004), s, s*1.18, s*.34) for x, y, s in d[:44]]
    m = grid('glassmo', lambda U, V_: np.stack([(U*2-1)*W2, (V_*2-1)*H2, 0*U+.003], 1), 2, 2, '#f4fbff', wrap=False)
    return [m, sculpt('glassygiot', [(pr, lambda Q, n: mix('#4aa0cc', '#ffffff', ss(n[:, 1]*.7-n[:, 0]*.5+n[:, 2]*.3, .1, .9)))], .012, tris_max=3000)]
@P('mattuong', elev=4, azim=0)   # mảng tường phóng thật to nằm ở phía trên vòng đèn: sần sùi mấp mô nhỏ
def f():
    R = .67; xs = np.linspace(-.60, .60, 41); low = [(float(x), .335+.012*math.sin(x*21)+.008*math.sin(x*47+1)) for x in xs]; top = [(R*math.cos(a), R*math.sin(a)) for a in np.linspace(math.acos(.605/R), math.pi-math.acos(.605/R), 24)]
    return [sculpt('tuong', [(extr(low+top, .16, (0, 0, 0)), lambda Q, n: mix(mix('#f0a83c', '#ffe08c', ss(nz3(Q, 9, 3, 2), -.4, .5)), '#fff4c4', ss(-Q[:, 1], -.37, -.33)*.6))], .017, tris_max=1500)]
@P('soi', elev=4, azim=0)   # một sợi lông có đầu chẻ hình xẻng; gốc tọa độ ở mép trên các đầu xẻng. `sang` = chỗ chạm sát
def f():
    c = curve([(-.050, -.400, 0), (-.052, -.310, 0), (-.036, -.230, 0), (-.012, -.165, 0)], 3); st = [cap(c[i], c[i+1], .030-.012*i/len(c), .030-.012*(i+1)/len(c)) for i in range(len(c)-1)]; xs = (-.105, -.052, .0, .052, .105); br, xe, sg = [], [], []
    for k, x in enumerate(xs): z = .012*(k % 2); br += [cap((-.012, -.168, 0), (x*.62, -.085, z), .014, .0095), cap((x*.62, -.085, z), (x, -.014, z), .0095, .0065)]; xe.append(box((x, -.008, z), .0215, .0075, .018, .006)); sg.append(ell((x, .006, z+.012), .031, .013, .024))
    return [sculpt('long', [(st+br, lambda Q, n: mix(mix('#d88c70', '#ffd8b0', ss(n[:, 0]*-.4+n[:, 1]*.3+n[:, 2]*.6, -.3, .8)), '#fff0d8', ss(Q[:, 1], -.12, -.02)*.6)), (xe, '#fff8dc')], .0062, tris_max=1500), sculpt('sang', [(sg, '#fff04c')], .0060, tris_max=420, pivot=(0, 0, 0))]
@P('nap', elev=24, azim=-20)   # nắp chum bằng gỗ, đan vành
def f(): return [sculpt('nap', [(lathe([(0, 0), (.262, 0), (.268, .012), (.262, .030), (.235, .038), (0, .042)]), lambda Q, n: mix(wood('#d89a5c', '#a86c48', 30, 0)(Q, n), '#7c4c3c', ss(np.sin(Q[:, 0]*52), .93, 1)*.8)), (lathe([(0, .036), (.030, .040), (.026, .062), (.046, .080), (.036, .100), (0, .106)]), '#c8503c')], .0095, tris_max=1100)]
P.run()
