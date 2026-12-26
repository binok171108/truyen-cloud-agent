import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch32'); PI2 = 2*math.pi
# Bọ hung Scarabaeus: đầu hướng +x, đen bóng ánh xanh. Ba dáng: day = chống hai tay trước, bốn chân sau đặt lên viên phân · dung = đứng trên viên phân · di = đi trên cát
R = .165   # viên phân
DAY = dict(c=(.098, .120), th=-35, B=(-.200, R, 0)); DUNG = dict(c=(0, .409), th=3, B=(0, R, 0)); DI = dict(c=(0, .086), th=0, B=None)
def khung(D):
    a = math.radians(D['th']); c, s = math.cos(a), math.sin(a); cx, cy = D['c']
    T = lambda p: (cx+p[0]*c-p[1]*s, cy+p[0]*s+p[1]*c, p[2])
    def inv(P): x, y = P[:, 0]-cx, P[:, 1]-cy; return np.stack([x*c+y*s, -x*s+y*c, P[:, 2]], 1)
    return T, inv
u_ = lambda D, v: tuple(np.array(D['B'])+np.array(v, float)/np.linalg.norm(v)*(R+.004))
def chan(D):   # hông (tọa độ thân), gối, bàn chân (tọa độ ngoài) cho phía +z
    if D is DAY: return dict(t=((.070, -.024, .058), (.128, .092, .124), (.112, .006, .152)), g=((.018, -.034, .062), (.030, .112, .138), u_(D, (.82, -.02, .56))), s=((-.040, -.030, .050), (-.018, .232, .122), u_(D, (.60, .72, .36))))
    if D is DUNG: return dict(t=((.070, -.024, .058), (.128, .372, .108), u_(D, (.60, .72, .40))), g=((.018, -.034, .062), (.020, .392, .142), u_(D, (.06, .80, .62))), s=((-.040, -.030, .050), (-.112, .392, .108), u_(D, (-.62, .70, .38))))
    return dict(t=((.070, -.024, .058), (.112, .066, .112), (.142, .006, .122)), g=((.018, -.034, .062), (.024, .086, .136), (.034, .005, .170)), s=((-.040, -.030, .050), (-.092, .088, .118), (-.146, .005, .138)))
def khop(D):
    T, _ = khung(D); J = dict(root=(None, (0, 0, 0)))
    if D['B']: J['bong'] = ('root', D['B'])
    J['xoay'] = ('root', (0, 0, 0)); J['than'] = ('xoay', T((0, 0, 0))); J['dau'] = ('than', T((.094, -.004, 0)))
    for n, (h, k, f) in chan(D).items():
        for S, s in (('A', 1), ('B', -1)): hh = T(h); J[n+S] = ('than', (hh[0], hh[1], s*hh[2])); J[n+S+'2'] = (n+S, (k[0], k[1], s*k[2]))
    J['rauA'] = ('dau', T((.126, .000, .044))); J['rauB'] = ('dau', T((.126, .000, -.044))); return J
DEN, NAVY, SANG, VIEN, NAU = '#242236', '#3c4470', '#93a8e4', '#d4e0ff', '#8a5648'
def lung(inv, soc):
    def f(P, n):
        Q = inv(P); up = n[:, 1]; c = mix(DEN, NAVY, ss(up, -.5, .5)); c = mix(c, SANG, ss(up+n[:, 2]*.45+nz3(Q, 60, 3)*.10, .50, 1.15)*.72)
        if soc:
            z = Q[:, 2]; c = mix(c, DEN, ss(-np.abs(z), -.0022, -.0008)*.95*(up > 0)); g = np.abs(((np.abs(z)/.0135) % 1)-.5); c = mix(c, DEN, ss(g, .38, .49)*.60*(np.abs(z) > .006)*ss(up, .0, .3))
            c = mix(c, VIEN, ss(-np.abs(np.abs(z)-.030), -.0060, 0)*ss(-np.abs(Q[:, 0]+.030), -.050, -.005)*.55*(up > .3))   # vệt trời sao phản chiếu
        else: c = mix(c, DEN, ss(nz3(Q, 300, 7), .45, .8)*.35); c = mix(c, VIEN, ss(-np.hypot((Q[:, 0]-.066)*1.0, (np.abs(Q[:, 2])-.034)*1.3), -.018, -.004)*.5*(up > .3))
        return mix(c, NAU, ss(-up, .35, .8)*.65)
    return f
def bo(D):
    T, inv = khung(D); th = D['th']; E = lambda c, a, b, d, r=0: ell(T(c), a, b, d, (0, 0, th+r))
    def f(F):
        if D['B']:
            b = np.array(D['B'])
            def phan(P, n):
                Q = P-b; c = mix('#6e4830', '#a87848', ss(nz3(Q, 22, 2, 3), -.55, .6)); c = mix(c, '#c89a5c', ss(nz3(Q, 60, 5, 2), .25, .8)*.6)
                for k, (e, q) in enumerate((((1, .4, .2), 90), ((-.3, 1, .5), 80), ((.2, -.4, 1), 95), ((.8, .7, -.6), 85))): v = np.array(e)/np.linalg.norm(e); w = np.cross(v, [.3, .5, .8]); c = mix(c, '#f0d080', ss(-np.abs(((Q@v)*q/4+k*.3) % 1-.5), -.045, -.012)*ss(nz3(Q, 24, 11+k), .30, .55)*.95)   # cọng cỏ khô
                c = mix(c, '#fbe6bc', ss(nz3(Q, 190, 9), .62, .80)*.8); return mix(c, '#4a2f2c', ss(-n[:, 1], .2, 1)*.35)
            F.part('bong', field([ell(tuple(b), R, R, R)], disp=lambda P: .0032*(nz3(P-b, 30, 4, 2)-1)), phan, 'bong', tris=1500, voxel=.0050, density=.8, cull=False, occl=False)
        hoc = lambda P: (lambda Q: -.0010*ss(np.abs(((np.abs(Q[:, 2])/.0135) % 1)-.5), .36, .5)*(np.abs(Q[:, 2]) > .006)-.0022*ss(-np.abs(Q[:, 2]), -.0022, -.0006))(inv(P))*0+0
        F.part('canhcung', field([E((-.032, .002, 0), .092, .052, .083), E((-.064, -.004, 0), .062, .044, .072)], k=.016), lung(inv, True), 'than', tris=1500, voxel=.0030, density=1.3)
        F.part('nguc', field([E((.060, .002, 0), .044, .047, .086), E((.052, -.010, 0), .040, .040, .078)], k=.014), lung(inv, False), 'than', tris=1000, voxel=.0028, density=1.2)
        rang = [cap(T((.128+.026*math.cos(a), -.017, .050*math.sin(a))), T((.128+.047*math.cos(a), -.019, .068*math.sin(a))), .0100, .0042) for a in np.radians([-72, -43, -15, 15, 43, 72])]
        F.part('dau', field([E((.114, -.006, 0), .036, .024, .056), E((.130, -.013, 0), .032, .014, .054)]+rang, k=.008), lambda P, n: mix(mix(mix(DEN, NAVY, ss(n[:, 1], -.4, .5)), SANG, ss(n[:, 1], .55, 1.1)*.6), VIEN, ss(inv(P)[:, 0], .148, .172)*.45), 'dau', tris=1100, voxel=.0024, density=1.3)
        for s, S in ((1, 'A'), (-1, 'B')):
            eye3(F, T((.106, .0125, s*.0475)), .0175, 'dau', iris='#c8763c', side=s, ring=lambda P, n: mix('#4a4f74', '#9fb2e4', ss(n[:, 1], -.2, .9)), look=(.30, .22), tris=420)   # mắt trên: nhìn trời
            eye3(F, T((.112, -.0170, s*.0500)), .0082, 'dau', iris='#8a5a3c', side=s, ring=None, look=(.2, -.2), tris=160)   # mắt dưới: nhìn đất
            r0, r1, r2 = T((.126, .000, s*.044)), T((.146, .020, s*.062)), T((.156, .030, s*.066)); F.part('rau', field([cap(r0, r1, .0032, .0028)]), DEN, 'rau'+S, tris=90, voxel=.0014, cull=False, occl=False); F.part('chum', field([ell(r2, .0125, .0062, .0085, (0, 0, th+30)), ell(T((.152, .033, s*.070)), .0100, .0045, .0070, (0, 0, th+48))], k=.003), lambda P, n: mix('#c8703c', '#ffc070', ss(n[:, 1], -.4, .8)), 'rau'+S, tris=170, voxel=.0014, cull=False, occl=False)
            for nm, (h, k, q) in chan(D).items():
                h = T(h); h, k, q = [np.array((p[0], p[1], s*abs(p[2]))) for p in (h, k, q)]; cl = lambda P, n: mix(mix(DEN, NAVY, ss(n[:, 1], -.3, .6)), SANG, ss(n[:, 1]+n[:, 2]*s*.4, .55, 1.2)*.65)
                m = (h+k)/2+np.array([0, .004, s*.004]); F.part('dui', field([cap(tuple(h), tuple(m), .0125, .0150), cap(tuple(m), tuple(k), .0150, .0095)], k=.006), cl, nm+S, tris=210, voxel=.0024, density=.9, cull=False)
                if nm == 't':   # chân trước to, bốn răng để đào
                    v = q-k; o = np.array([.75, .1, s*.65]); o = o/np.linalg.norm(o); F.part('ong', field([cap(tuple(k), tuple(k+v*.55), .0095, .0130), cap(tuple(k+v*.55), tuple(q), .0130, .0070)]+[cap(tuple(k+v*t), tuple(k+v*t+o*.026+np.array([0, -.006, 0])), .0080, .0030) for t in (.22, .44, .66, .88)], k=.004), cl, nm+S+'2', tris=460, voxel=.0020, density=.9, cull=False)
                else:
                    v = q-k; F.part('ong', field([cap(tuple(k), tuple(q), .0090, .0055)]+[cap(tuple(k+v*t), tuple(k+v*(t+.10)+np.array([0, .004, s*.012])), .0040, .0016) for t in (.35, .60, .82)], k=.003), cl, nm+S+'2', tris=260, voxel=.0019, density=.9, cull=False)
    return f
A('boday', khop(DAY), tall=.34, reach=.38, elev=8, azim=-22)(bo(DAY)); A('bodung', khop(DUNG), tall=.50, reach=.26, elev=12, azim=-30)(bo(DUNG)); A('bodi', khop(DI), tall=.20, reach=.26, tex=512, elev=30, azim=-35)(bo(DI))
A.run()
