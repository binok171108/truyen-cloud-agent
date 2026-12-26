import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch30/src/_raw/props')
TE, BL, BR, CR, RE, YE = '#2f8f9c', '#3c80a6', '#e0a84a', '#fff4de', '#ec6a58', '#ffc84a'
def dia(name, R, z, col, nr=9, na=49, dome=0.0, r0=0.0):   # đĩa tròn quay mặt về camera
    return grid(name, lambda U, V_: np.stack([(r0+(R-r0)*V_)*np.cos(U*2*math.pi), (r0+(R-r0)*V_)*np.sin(U*2*math.pi), z+dome*(1-V_*V_)], 1), na, nr, col, flip=False)
@P('man', elev=6, azim=-14)   # tấm màn tròn: hình chiếu từ kính hiển vi (lùm rêu mờ quanh mép), bốn lớp mờ để chỉnh nét
def f():
    def nen(Q, n):
        r = np.hypot(Q[:, 0], Q[:, 1])/.5; c = mix('#d6f4ee', '#7cc8cc', ss(r, .15, 1.0)); a = np.arctan2(Q[:, 1], Q[:, 0]); e = r+.10*np.sin(a*5+1)+.07*np.sin(a*9)+.10*nz3(Q, 9, 3); c = mix(c, '#4ea27c', ss(e, .80, .90)*(Q[:, 1] < .12)*.9); c = mix(c, '#2f7f74', ss(e, .96, 1.04)*(Q[:, 1] < .05)*.8); return mix(c, '#f4fffa', ss(nz3(Q, 14, 5), .55, .8)*.5)
    out = [dia('nen', .50, 0, nen, 21, 73), sculpt('khung', [([ring((0, 0, .0), .525, .035, 'z')], lambda Q, n: mix('#9a6c48', '#e8b878', ss(n[:, 1]*.6+n[:, 2]*.5, -.6, .9))), ([ring((0, 0, .022), .505, .012, 'z')], BR), ([box((s*.30, .60, 0), .010, .13, .010, .004) for s in (-1, 1)], '#7a5a4a')], .0125, tris_max=1100)]
    for k in range(4): out.append(dia(f'glassymo{k+1}', .465, .185+.006*k, lambda Q, n, k=k: mix('#a8dccc', '#eefcf4', ss(nz3(Q, 5, k), -.4, .5)), 7, 49))
    return out
@P('cat', elev=12, azim=-20)   # một hạt cát thạch anh phóng to
def f(): return sculpt('cat', [([box((0, .15, 0), .15, .12, .10, .05, (0, 10, 14)), box((.05, .14, .02), .12, .13, .09, .05, (12, -30, -20)), box((-.07, .10, .0), .10, .08, .10, .04, (0, 40, 5))], lambda Q, n: mix(mix('#d08a48', '#ffe2a4', ss(n[:, 1]+n[:, 2]*.4+nz3(Q, 12)*.25, -.6, .9)), '#ffffff', ss(n[:, 1]*.7-n[:, 0]*.5+n[:, 2]*.3, .82, .98)*.8))], .0090, tris_max=700)
@P('hienvi', elev=12, azim=-28)   # kính hiển vi: đế, tay cong, ống kính nghiêng, mâm kính, ốc chỉnh nét
def f():
    than = sculpt('than', [([box((0, .025, 0), .15, .025, .105, .02), box((-.09, .075, 0), .045, .045, .05, .02)], TE), (tube(curve([(-.095, .06, 0), (-.155, .20, 0), (-.135, .36, 0), (-.045, .43, 0)], 4), .032), TE),
        ([cap((-.02, .47, 0), (.03, .33, 0), .042, .042)], CR), ([cap((-.02, .47, 0), (-.075, .625, 0), .030, .030)], BR), ([cap((-.075, .625, 0), (-.090, .665, 0), .040, .036)], '#2f4a68'), ([cap((.035, .325, 0), (.050, .275, 0), .026, .018), cap((.030, .325, .018), (.005, .275, .035), .018, .013)], BR),
        ([box((.03, .205, 0), .105, .012, .085, .008)], '#2f4a68'), ([cyl((.03, .07, 0), (.03, .10, 0), .040, .034)], BR)], .0085, tris_max=2600)
    oc = sculpt('oc', [([cyl((-.142, .24, .030), (-.142, .24, .085), .046, .046)]+[ell((-.142+math.cos(a)*.046, .24+math.sin(a)*.046, .060), .010, .010, .022) for a in np.linspace(0, 2*math.pi, 11)[:-1]], BR), (cyl((-.142, .24, .082), (-.142, .24, .094), .026, .022), RE), (ell((-.142, .270, .090), .008, .010, .006), CR)], .0055, tris_max=900, pivot=(-.142, .24, .06))
    return [than, oc, sculpt('lam', [([box((.05, .222, .0), .085, .004, .030, .003)], '#c8f0f8'), (ell((.05, .228, 0), .022, .008, .020), '#5cb8dc')], .0040, tris_max=400)]
TUOI = lambda Q, n: mix(mix('#1f7a4c', '#5cc054', ss(Q[:, 1]+nz3(Q, 40)*.02, .03, .12)), '#d4f47c', ss(n[:, 1]+nz3(Q, 60)*.3, .35, 1)*.8)
KHO = lambda Q, n: mix(mix('#6a5a3c', '#a8945c', ss(Q[:, 1]+nz3(Q, 40)*.02, .02, .09)), '#dcc88c', ss(n[:, 1]+nz3(Q, 60)*.3, .35, 1)*.7)
def cum(name, x, tuoi, seed, col, R=.120, n=25):   # một cụm rêu: tươi thì lá xòe như sao, khô thì quăn cụp
    r = random.Random(seed); pr = [ell((x, .012, 0), R, .034 if tuoi else .026, R*.82)]
    for k in range(n):
        a = k*2.4; q = math.sqrt((k+.3)/n)*R*.86; bx, bz = x+math.cos(a)*q, math.sin(a)*q*.85; h = r.uniform(.050, .082)*(1 if tuoi else .78); t = (bx+math.cos(a)*q*.18, h, bz+math.sin(a)*q*.18); pr.append(cap((bx, .01, bz), t, .0062, .0052))
        for j in range(5 if tuoi else 3):
            b = 2*math.pi*j/(5 if tuoi else 3)+a
            if tuoi: pr.append(cap(t, (t[0]+math.cos(b)*.026, t[1]+.010, t[2]+math.sin(b)*.026), .0072, .0030))
            else: pr.append(cap(t, (t[0]+math.cos(b)*.013, t[1]+.013, t[2]+math.sin(b)*.013), .0056, .0030))
    return sculpt(name, [(pr, col)], .0040 if tuoi else .0040, tris_max=1900 if tuoi else 1300, pivot=(x, 0, 0))
@P('reutuoi', elev=22, azim=-8)
def f(): return [cum(f'm{k+1}', x, True, 5+k, TUOI) for k, x in enumerate((-.21, 0, .21))]
@P('reukho', elev=22, azim=-8)
def f(): return [cum(f'm{k+1}', x, False, 5+k, KHO) for k, x in enumerate((-.21, 0, .21))]
@P('nhum', elev=22)
def f(): return cum('nhum', 0, True, 11, TUOI, .070, 12)
@P('diakinh', elev=28)   # đĩa thủy tinh đựng nước mưa
def f(): return sculpt('diakinh', [([cyl((0, 0, 0), (0, .014, 0), .125, .130)], '#a8dcec'), ([ring((0, .042, 0), .132, .0075, 'y'), ring((0, .012, 0), .130, .010, 'y')], '#e4fafe'), (cyl((0, .014, 0), (0, .030, 0), .124, .126), lambda Q, n: mix('#4fa8d0', '#b8ecf8', ss(nz3(Q, 24)+n[:, 1]*.3, -.2, .9)))], .0060, tris_max=1100)
@P('ongnho', elev=8, azim=-12)   # ống nhỏ giọt, đầu nhọn ở gốc tọa độ
def f(): return sculpt('ongnho', [([cap((0, .004, 0), (0, .05, 0), .0045, .011), cap((0, .05, 0), (0, .15, 0), .012, .012)], lambda Q, n: mix('#4fb0dc', '#e4faff', ss(Q[:, 1], .085, .10))), (cyl((0, .148, 0), (0, .160, 0), .017), BR), ([cap((0, .165, 0), (0, .205, 0), .017, .020)], RE)], .0042, tris_max=800)
@P('giot', elev=8)   # giọt nước lớn
def f(): return sculpt('giot', [([ell((0, .10, 0), .10, .10, .10), cap((0, .15, 0), (0, .25, 0), .07, .006)], lambda Q, n: mix(mix('#2f8fc4', '#9ce0f4', ss(n[:, 2]*.8+n[:, 1]*.3, -.2, .9)), '#ffffff', ss(-np.hypot(n[:, 0]+.42, n[:, 1]-.45), -.30, -.18)))], .0100, tris_max=500)
@P('vung', elev=26, azim=0)   # màng nước trên lá
def f():
    c = lambda Q, n: mix(mix('#5cbcdc', '#a4e4f0', ss(nz3(Q*np.array([1, 1, 2]), 3.2, 4), -.3, .5)), '#f0feff', ss((Q[:, 0]/1.32)**2+(Q[:, 2]/.56)**2, .80, .97)*.85)
    m = grid('nuoc', lambda U, V_: np.stack([1.32*V_*np.cos(U*2*math.pi)*(1+.05*np.sin(U*6*math.pi)), .035*(1-V_**6), .56*V_*np.sin(U*2*math.pi)*(1+.06*np.sin(U*8*math.pi+1))], 1), 61, 13, c, flip=True); return m
def chu(s, x, y, z, h, r):
    N_ = {'2': [(-.30, .28), (-.10, .48), (.16, .46), (.28, .22), (.10, -.08), (-.32, -.5), (.34, -.5)], '4': [(.14, -.5), (.14, .5), (-.32, -.18), (.36, -.18)], '6': [(.22, .46), (-.06, .38), (-.28, .06), (-.30, -.22), (-.10, -.48), (.16, -.46), (.30, -.20), (.12, .04), (-.14, .02), (-.28, -.16)], '8': [(.0, .02), (-.24, .24), (0, .5), (.24, .24), (0, .02), (-.30, -.24), (0, -.5), (.30, -.24), (0, .02)]}
    return tube(curve([(x+a*h, y+b*h, z) for a, b in N_[s]], 3), r)
@P('so', elev=2, azim=0)   # thẻ số 2 4 6 8 hiện lên khi đếm chân
def f(): return [sculpt(f'n{s}', [(cyl((x, 0, -.02), (x, 0, .012), .125), c), (ring((x, 0, .012), .122, .013, 'z'), CR), (chu(s, x, 0, .024, .135, .0145), CR)], .0072, tris_max=900, pivot=(x, 0, 0)) for s, x, c in (('2', .54, RE), ('4', .15, '#f0913c'), ('6', -.26, TE), ('8', -.92, '#7a5cc0'))]
@P('dongho', elev=4, azim=-8)   # đồng hồ gỗ trên cọc
def f():
    y = .50; than = sculpt('than', [(cyl((0, 0, 0), (0, .36, 0), .026, .022), '#9a6c48'), (cyl((0, 0, 0), (0, .03, 0), .10, .085), '#9a6c48'), (cyl((0, y, -.03), (0, y, .020), .165), '#e8b878'), (ring((0, y, .020), .160, .018, 'z'), TE), (cyl((0, y, .018), (0, y, .026), .143), CR)]+[([ell((math.sin(a)*.118, y+math.cos(a)*.118, .028), .011 if k % 3 == 0 else .006, .011 if k % 3 == 0 else .006, .006)], RE if k % 3 == 0 else '#5a6a7c') for k, a in enumerate(np.linspace(0, 2*math.pi, 13)[:-1])], .0085, tris_max=1700)
    return [than, sculpt('kim', [(cap((0, y-.015, .040), (0, y+.095, .040), .0075, .0045), '#2f4a68'), (ball((0, y, .042), .013), BR)], .0040, tris_max=300, pivot=(0, y, .04)), sculpt('kimgio', [(cap((0, y, .034), (0, y+.062, .034), .010, .007), RE)], .0042, tris_max=200, pivot=(0, y, .034))]
P.run()
