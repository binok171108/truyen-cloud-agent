import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch13/src/_raw/props')
def la(x, y, z, L=.17, c=.05, w=.019, dz=.02):   # một lá bạch đàn: hẹp, cong lưỡi liềm, treo rủ
    p = [(x, y, z), (x+c*.35, y-L*.30, z+dz*.4), (x+c*.55, y-L*.62, z+dz*.8), (x+c*.35, y-L, z+dz)]; q = curve(p, 3); n = len(q)-1
    return [ell(tuple((np.array(a)+np.array(b))/2), w*math.sin(math.pi*(.16+.76*(i+.5)/n))**.8, np.linalg.norm(np.array(b)-np.array(a))*.80, .0075, (0, 0, math.degrees(math.atan2(a[0]-b[0], a[1]-b[1]))*-1)) for i, (a, b) in enumerate(zip(q[:-1], q[1:]))]
def chum(o, col, th, seed, n=6, L=.17, wilt=1.0):
    r = random.Random(seed); s = [([cap(o, (o[0], o[1]-.10, o[2]+.01), .0085, .0060)], th)]
    for k in range(n): t = k/(n-1); s.append((la(o[0]+(t-.5)*.09, o[1]-.03-.05*(k % 2)-.03*r.random(), o[2]+.016*((k % 3)-1), L*r.uniform(.85, 1.1), (t-.5)*.20*wilt+r.uniform(-.02, .02)), col))
    return s
@P('canhla', elev=4, azim=-8)   # nhánh lá trước mặt koala: chùm khô, chùm già, chùm mọng nước
def f():
    g = [((-.42, -.02, .02), lambda P_, n: mix(mix('#b88450', '#e0b878', ss(n[:, 2], 0, .9)), '#8a5c40', ss(nz3(P_, 60), .2, .5)*.7), '#8a6450', 3, 5, .13, 2.0), ((0, 0, .03), lambda P_, n: mix(mix('#5c7c74', '#98b09c', ss(n[:, 2], -.1, .9)), '#a08c68', ss(nz3(P_, 45), .3, .55)*.8), '#8a7468', 5, 6, .17, 1.0), ((.42, -.02, .02), lambda P_, n: mix('#3ca05c', '#c8f080', ss(n[:, 2]+n[:, 1]*.4, -.2, .95)), '#e0745c', 8, 7, .18, 1.0)]
    c = [([cap((-.52, .015, 0), (-.05, .035, .01), .013, .016), cap((-.05, .035, .01), (.50, .02, 0), .016, .011), cap((-.42, .02, 0), (-.42, -.02, .02), .009), cap((0, .03, 0), (0, 0, .03), .009), cap((.42, .02, 0), (.42, -.02, .02), .009)], wood('#d8b8a0', '#a88478', 40))]
    return [sculpt('nhanh', c, .0062, tris_max=500)]+[sculpt(f'la{i+1}', chum(o, col, th, sd, n, L, w), .0046, tris_max=1500, pivot=o) for i, (o, col, th, sd, n, L, w) in enumerate(g)]
@P('vien', elev=10, azim=-20)   # miếng lá đi qua bụng
def f():
    return sculpt('vien', [(ell((0, 0, 0), .0052, .0052, .0036), lambda P_, n: mix('#2f8a3c', '#a8ec5c', ss(n[:, 1]+n[:, 2]*.6, -.4, 1))), ([cap((-.0034, -.0024, .0026), (.0034, .0022, .0026), .0009)], '#eaffc0')], .0006, tris_max=420)
P.run()
