import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch26/src/_raw/props')
RE, BL, YE, CR, TE = '#e8604c', '#3c80a6', '#ffc84a', '#fff6e2', '#458a88'
shine = lambda a, b, c: (lambda P_, n: mix(mix(a, b, ss(n[:, 1]*.7+n[:, 2]*.4, -.6, .5)), c, ss(n[:, 1]*.6+n[:, 2]*.6-n[:, 0]*.4, .75, 1.15)))
@P('khicam')   # hạt khí cũ: cam
def f(): return sculpt('khicam', [(ball((0, 0, 0), .10), shine('#f07a1c', '#ffa63c', '#fff2c0'))], .012, tris_max=260, clay_amp=0)
@P('khixanh')   # hạt khí mới: xanh
def f(): return sculpt('khixanh', [(ball((0, 0, 0), .10), shine('#2a9ce0', '#6cd4ff', '#ffffff'))], .012, tris_max=260, clay_amp=0)
@P('vien')   # viên đất ướt tí hon
def f(): return sculpt('vien', [([ell((0, 0, 0), .060, .050, .054), ball((.026, .018, .010), .034), ball((-.028, -.010, .014), .034)], lambda P_, n: mix(mix('#8c3e30', '#cc6a44', ss(n[:, 1]*.6+n[:, 2]*.6, -.4, .8)), '#ffcf9c', ss(nz3(P_, 60, 3), .45, .6)*.5))], .006, tris_max=420)
@P('nhietke')   # nhiệt kế gỗ, vạch màu dài ra nhờ nút cot
def f():
    go = wood('#fff0d0', '#ecd0a0'); out = [sculpt('bang', [([box((0, .27, 0), .085, .25, .012, .03)], go), ([ball((0, .09, .020), .040)], RE), ([box((0, .30, .013), .020, .175, .004, .012)], '#dff2f6')], .0065, tris_max=1500, clay_amp=.0006)]
    out.append(sculpt('vach', [([box((s*.052, .155+.055*k, .014), .014, .0036, .003, .002)], '#7a5a5a') for s in (-1, 1) for k in range(6)], .0036, tris_max=700, clay_amp=0))
    out.append(sculpt('cot', [([box((0, .19, .020), .0125, .08, .005, .004)], RE)], .0045, tris_max=200, clay_amp=0, pivot=(0, .11, .020))); return out
@P('chong')   # chong chóng giấy trên cọc: bánh quay quanh trục z
def f():
    cs = ((RE, '#ffb09c'), (YE, '#fff0b0'), (BL, '#a8dcf0'), (CR, '#ffe0c0')); V, out = [], []
    for k in range(4):
        a = k*math.pi/2; ca, sa = math.cos(a), math.sin(a); R = lambda x, y: (x*ca-y*sa, x*sa+y*ca)
        def g(U, V_, R=R): x = .02+U*.30; y = V_*.17*np.sin(np.pi*np.clip(U*.86+.14, 0, 1)); z = .02+.06*V_**1.5*U; q = [R(a_, b_) for a_, b_ in zip(x, y)]; return np.array([[p[0], p[1], z_] for p, z_ in zip(q, z)])
        for fl, dz in ((False, 0), (True, -.004)): out.append(grid('c', lambda U, V_, g=g, dz=dz: g(U, V_)+np.array([0, 0, dz]), 7, 5, (lambda P_, n, c=cs[k]: mix(c[0], c[1], ss(np.hypot(P_[:, 0], P_[:, 1]), .05, .34))), flip=fl, wrap=False))
    hub = sculpt('h', [(ball((0, 0, .055), .035), YE)], .008, tris_max=200); return fuse('banh', out+[hub], pivot=(0, 0, 0))
@P('mieng_va')   # từng cục đất lấp kín lỗ
def f():
    return [sculpt(f'v{k+1}', [([ell((x, y, -.026), rx, ry, .040)], lambda P_, n: mix(mix('#b4664c', '#d8855c', ss(n[:, 2]*.6+n[:, 1]*.5, -.2, .9)), '#ffcf9c', ss(nz3(P_, 60, 3), .4, .6)*.5))], .010, tris_max=420, pivot=(x, y, -.03)) for k, (x, y, rx, ry) in enumerate(((.088, -.048, .128, .112), (.236, -.044, .126, .114), (.090, .088, .126, .112), (.234, .086, .128, .114)))]
S = 4.4
YW, WW = [.155, .23, .31, .38, .43, .458], [.122, .098, .074, .050, .028, .010]
w_ = lambda y: np.interp(y, YW, WW)
c_ = lambda y: .022*np.clip((np.asarray(y, float)-.155)/.3, 0, 1.1)**2
def dai(name, c0, c1):   # viền sát vỏ: ấm (cam) hay mát (xanh), ôm mép ngoài mặt cắt
    m = []
    for sg in (-1, 1):
        q = [(float(c_(y)+sg*(w_(y)+.004)), float(y), 0) for y in np.linspace(.172, .400, 22)]; m += [cap(a, b, .0042) for a, b in zip(q[:-1], q[1:])]
    return sculpt(name, [(m, lambda P_, n: mix(c0, c1, ss(n[:, 2], .0, .9)))], .0024, tris_max=900, clay_amp=0)
@P('am')
def f(): return dai('am', '#ff9a2c', '#ffd878')
@P('mat')
def f(): return dai('mat', '#4a9cf0', '#a8dcff')
@P('lo')   # bốn cụm lỗ li ti sáng lên: vòng sáng ôm miệng lỗ
def f():
    out = []; k = 0
    for sg in (-1, 1):
        for y0 in (.196, .286):
            k += 1; m = []; x = float(c_(y0)+sg*(w_(y0)+.004))
            for dy in (-.010, .010): m += [ring((x+sg*.002, y0+dy+.003, .002), .0096, .0020, 'z')]
            out.append(sculpt(f'lo{k}', [(m, lambda P_, n: mix('#ffd23c', '#fffbd0', ss(n[:, 2], .1, .9)))], .0012, tris_max=700, clay_amp=0, pivot=(x, y0+.003, .002)))
    return out
@P('troi')   # mặt trời và mặt trăng trên một vành quay: nửa vòng là hết một ngày
def f():
    R = 1.62; mt = [([cyl((0, R, -.03), (0, R, .03), .20)], shine('#ffb02c', '#ffc93c', '#fff0a0')), ([cap((math.cos(a)*.245, R+math.sin(a)*.245, 0), (math.cos(a)*.315, R+math.sin(a)*.315, 0), .026, .016) for a in np.linspace(0, 2*math.pi, 13)[:-1]], '#ffb83c')]
    mo = [([extr([(.20*math.cos(a), -R+.20*math.sin(a)) for a in np.linspace(math.radians(50), math.radians(310), 20)]+[(-.02+.155*math.cos(a), -R+.155*math.sin(a)) for a in np.linspace(math.radians(292), math.radians(68), 16)], .06)], shine('#d8e4ff', '#f4f8ff', '#ffffff')), ([ell((x, -R+y, 0), .030, .030, .02) for x, y in ((.20, .12), (.27, -.10), (-.34, .10))], '#fff4c0')]
    return sculpt('vong', mt+mo, .013, tris_max=2600, clay_amp=0, pivot=(0, 0, 0))
P.run()
