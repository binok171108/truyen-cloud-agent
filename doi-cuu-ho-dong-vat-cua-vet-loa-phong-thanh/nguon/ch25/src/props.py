import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch25/src/_raw/props')
TE, CR, YE, RE, BL = '#2f8f9c', '#fff6e0', '#ffc84a', '#ec6a58', '#3c80a6'
TRE = lambda P_, n: mix(mix('#c89a50', '#f0d488', ss(n[:, 1]+n[:, 2]*.4, -.6, .8)), '#9a7038', ss(np.sin(P_[:, 0]*46+P_[:, 1]*46), .90, .99)*.6)
def ca_(c0, c1, c2):   # con cá nhỏ thân dẹt, đầu quay về -x, dài khoảng .40
    return [([ell((0, 0, 0), .135, .062, .034), ell((-.075, -.004, 0), .070, .046, .030)], lambda P_, n: mix(mix(c0, c1, ss(P_[:, 1], -.05, .015)), c2, ss(P_[:, 1], .018, .05)*.9)), ([extr([(0, 0), (.085, .068), (.066, 0), (.085, -.068)], .014, (.112, 0, 0))], c2), ([extr([(-.05, 0), (.02, .052), (.06, 0)], .012, (0, .048, 0)), extr([(-.02, 0), (.035, -.038), (.04, 0)], .012, (.01, -.046, 0))], c2)]
@P('ca', elev=8, azim=0)   # cá thật
def f(): return sculpt('ca', ca_('#ffffff', '#c8dcec', '#e0683c')+[([ball((-.092, .010, s*.026), .0135) for s in (1, -1)], '#fffdf0'), ([ball((-.096, .011, s*.034), .0085) for s in (1, -1)], '#1c1824'), ([ell((-.045, -.008, s*.034), .022, .014, .005, (0, 0, -20)) for s in (1, -1)], '#e8885c')], .0052, tris_max=1500)
@P('caao', elev=8, azim=0)   # cá "thấy": chỉ là viền nét đứt và thân mờ
def f():
    q = [(-.150, -.004), (-.110, .036), (-.05, .056), (.02, .058), (.080, .036), (.118, .012), (.195, .070), (.178, 0), (.195, -.070), (.118, -.012), (.080, -.036), (.02, -.058), (-.05, -.056), (-.110, -.040), (-.150, -.004)]; q = curve([(x, y, 0) for x, y in q], 4); v = []
    L = 0; seg = []
    for a, b in zip(q[:-1], q[1:]):
        L += math.dist(a, b); (int(L/.030) % 2 == 0) and seg.append(cap(tuple(a), tuple(b), .0070))
    return [sculpt('vien', [(seg, '#ffffff'), (ball((-.096, .010, 0), .0115), '#ffffff')], .0042, tris_max=1300), sculpt('glassyca', [([ell((0, 0, 0), .130, .054, .010), ell((-.075, -.002, 0), .066, .040, .010), extr([(0, 0), (.080, .062), (.062, 0), (.080, -.062)], .010, (.112, 0, 0))], '#e4f8ff')], .0066, tris_max=500)]
@P('vong', elev=6, azim=0)   # vòng ngắm
def f(): return sculpt('vong', [([ring((0, 0, 0), .185, .015, 'z')], RE), ([ring((0, 0, 0), .185, .008, 'z')], RE), ([cap((s*.185, 0, 0), (s*.240, 0, 0), .013) for s in (1, -1)]+[cap((0, s*.185, 0), (0, s*.240, 0), .013) for s in (1, -1)], CR)], .0072, tris_max=1200)
# đường nhìn: mắt chim (-1,34; 2,03) -> mặt nước (-0,458; 1,12) -> cá thật (0,02; 0,34); kéo thẳng ra thì tới cá mờ (0,02; 0,627). Góc tới 44,1 độ, góc khúc xạ 31,5 độ
E, S_, T, G = (-1.24, 1.927), (-.458, 1.12), (.02, .34), (.02, .627)
def vach_(a, b, r, col, step, dut, tail=0): L = math.dist(a, b); n = int((L-tail)/step); d = ((b[0]-a[0])/L, (b[1]-a[1])/L); return ([cap((a[0]+d[0]*(k*step), a[1]+d[1]*(k*step), 0), (a[0]+d[0]*(k*step+step*dut), a[1]+d[1]*(k*step+step*dut), 0), r) for k in range(n)], col)
@P('tia', elev=0, azim=0)
def f():
    return [sculpt('tren', [vach_(E, S_, .016, '#ffd23c', .075, .72), (ball((*S_, 0), .040), '#ff8a3c')], .0070, tris_max=1400), sculpt('that', [vach_(S_, T, .016, '#ffd23c', .075, .72, .20)], .0070, tris_max=1000, pivot=(*S_, 0)), sculpt('thay', [vach_(S_, G, .012, '#ffffff', .065, .34, .18)], .0062, tris_max=800)]
# ── thả hai cái mỏ gỗ
Y0 = 2.42; XA, XB = -.30, .30
@P('tha', elev=4, azim=0)
def f():
    khung = sculpt('khung', [([cyl((-.72, Y0, -.10), (.72, Y0, -.10), .030, .030)]+[cyl((s*.66, .2, -.12), (s*.66, Y0+.06, -.12), .032, .030) for s in (-1, 1)]+[cap((x, Y0, -.10), (x, Y0, .02), .016) for x in (XA, XB)], TRE), ([ring((x, Y0-.01, .02), .040, .012, 'z') for x in (XA, XB)], TE)], .0135, tris_max=1700)
    day = [grid('day'+k, lambda U, V_, x=x: np.stack([x+np.cos(U*2*math.pi)*.009, Y0-.03-V_*1.0, .02+np.sin(U*2*math.pi)*.009], 1), 7, 3, lambda P_, n: mix('#e8c890', '#fff4d8', ss(n[:, 0], -1, 1)), flip=True) for k, x in (('A', XA), ('B', XB))]; [set_pivot(o, (x, Y0-.03, .02)) for o, x in zip(day, (XA, XB))]
    tip = 1.30; dau = lambda x, y, c: ([ball((x, y, .02), .085)], lambda P_, n: mix(mix('#b87c48', '#f0c088', ss(n[:, 1]+n[:, 2]*.5, -.7, .9)), c, ss(-np.abs(P_[:, 1]-y), -.022, -.014)))
    a = sculpt('moA', [([cap((XA, tip+.012, .02), (XA, tip+.30, .02), .008, .046), cap((XA, tip+.30, .02), (XA, tip+.46, .02), .046, .066)], lambda P_, n: mix(mix('#34384c', '#7c86a4', ss(n[:, 2]+n[:, 0]*.5, -.2, 1)), '#f0703c', ss(P_[:, 0]-XA, .004, .012)*ss(P_[:, 1]-tip, .02, .06))), dau(XA, tip+.52, RE)], .0085, tris_max=1300)
    b = sculpt('moB', [([cap((XB, tip+.062, .02), (XB, tip+.20, .02), .062, .092), cap((XB, tip+.20, .02), (XB, tip+.46, .02), .092, .074)], lambda P_, n: mix('#f0a83c', '#ffe08a', ss(n[:, 2]+n[:, 0]*.5, -.2, 1))), dau(XB, tip+.52, BL)], .0095, tris_max=1300)
    vach = sculpt('vach', [([box((0, 1.70, .0), .60, .010, .008, .003)], '#48c06c'), ([ball((s*.60, 1.70, 0), .030) for s in (-1, 1)], '#48c06c')], .0085, tris_max=300)
    tay = sculpt('tay', [([cyl((.66, 1.86, -.08), (.66, 1.86, .03), .085, .085)], BL), ([ring((.66, 1.86, .03), .085, .014, 'z')], YE), ([cap((.66, 1.86, .05), (.80, 1.86, .05), .018), cap((.80, 1.86, .05), (.80, 1.86, .12), .024)], RE)], .0085, tris_max=900, pivot=(.66, 1.86, 0))
    return [khung, *day, a, b, vach, tay]
# ── đất lấp đường hầm, đào tới đâu biến mất tới đó (tọa độ theo khu c)
E0, E1, ZF = np.array([.75, 1.52]), np.array([1.92, 1.66]), -1.25
@P('dat', elev=2, azim=0)
def f():
    out = []; ang = math.degrees(math.atan2(*(E1-E0)[::-1])); L = np.linalg.norm(E1-E0); c = lambda P_, n: mix(mix('#b87848', '#d89c64', ss(nz3(P_, 18), -.4, .5)), '#8a5434', ss(nz3(P_, 34, 5), .45, .7)*.8)
    for k in range(6): m = E0+(E1-E0)*(k+.5)/6; out.append(sculpt(f'd{k+1}', [([box((m[0], m[1], ZF-.052), L/12+.014, .120, .056, .022, (0, 0, ang))], c)], .0085, tris_max=420, pivot=(m[0], m[1], ZF-.03)))
    out.append(sculpt('d7', [([ell((2.09, 1.70, ZF-.04), .245, .212, .056)], c)], .0110, tris_max=500, pivot=(2.09, 1.70, ZF-.03))); return out
@P('trung', elev=14, azim=0)   # sáu quả trứng tròn nằm sát nhau
def f(): return sculpt('trung', [([ell((x, .040+y, z), .043, .038, .037, (0, 0, r)) for x, y, z, r in ((-.095, 0, 0, 8), (-.012, -.004, .012, -6), (.074, 0, 0, 10), (-.055, .052, -.030, 0), (.032, .054, -.030, 14), (.120, .042, -.034, -10))], lambda P_, n: mix('#f4e4cc', '#fffcf2', ss(n[:, 1], -.5, .7)))], .0058, tris_max=1400)
# ── chậu nước và chiếc que
@P('chau', elev=30)
def f():
    ch = sculpt('chau', [(lathe([(0, 0), (.120, 0), (.150, .012), (.215, .125), (.238, .130), (.240, .142), (.208, .142), (.140, .022), (0, .020)]), lambda P_, n: mix(mix('#fffdf4', '#ffffff', ss(n[:, 1], 0, 1)), '#2f6fb0', ((P_[:, 1] > .126) & (np.hypot(P_[:, 0], P_[:, 2]) > .203))*1.0+0*n[:, 0]))], .0080, tris_max=1600)
    def cn(P_, n):
        r = np.hypot(P_[:, 0], P_[:, 2]); c = mix('#e4f8f4', '#8cd0d8', ss(r, .06, .19)); a = np.arctan2(P_[:, 2], P_[:, 0]); c = mix(c, '#ffffff', ss(np.sin(r*150+np.sin(a*3)*1.2), .80, .98)*.55)
        for x, z, q, k in ((.055, -.02, .032, '#c87a5c'), (.105, .035, .026, '#6c7c94'), (.085, -.075, .022, '#e0b070')): c = mix(c, k, ss(-np.hypot(P_[:, 0]-x, (P_[:, 2]-z)*1.2), -q, -q+.006)*.85)
        return c
    return [ch, grid('nuoc', lambda U, V_: np.stack([np.cos(U*2*math.pi)*.200*V_, np.full(len(U), .116), np.sin(U*2*math.pi)*.200*V_], 1), 40, 22, cn, flip=True)]
que = lambda P_, n: mix(mix('#3f9c54', '#a8e07c', ss(n[:, 0]+n[:, 1]*.5, -.6, .8)), '#fff0b0', ss(np.sin(P_[:, 1]*52), .86, .97)*.8)
@P('que', elev=10)
def f(): return sculpt('que', [([cap((-.075, -.18, 0), (.095, .23, 0), .0135, .0115)], que)], .0052, tris_max=500)
@P('quegay', elev=30)   # que cắm trong nước: phần chìm trông như bị bẻ ngang
def f(): return [sculpt('nua', [([cap((-.01, .119, .0), (.145, .490, 0), .0135, .0115)], que)], .0052, tris_max=400), sculpt('chim', [([cap((-.012, .121, .004), (-.120, .121, .052), .0115, .0100)], '#6cc0a0')], .0045, tris_max=240)]
P.run()
