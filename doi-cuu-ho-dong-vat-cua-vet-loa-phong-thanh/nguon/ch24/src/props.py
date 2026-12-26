import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch24/src/_raw/props')
TE, CR, YE, RE = '#2f8f9c', '#fff6e0', '#ffc84a', '#ec6a58'
def tam(name, w, h, z, c0, c1, y0=0.0, k=.0, sc=3.0):   # tấm mỏng thẳng đứng nhìn về camera
    return grid(name, lambda U, V_: np.stack([(U-.5)*w, y0+V_*h, np.full(len(U), z)], 1), 25, 9, lambda Q, n: mix(mix(c0, c1, ss(nz3(Q, sc, 4)+(Q[:, 1]-y0)/h*.5, -.5, .8)), '#ffffff', k*ss(-np.abs(((Q[:, 0]+Q[:, 1]*.7) % .55)-.10), -.05, -.02)), flip=True)
@P('duc', elev=4, azim=0)   # nước đục: hai lớp mờ phủ ô kính (4.74 x .80), gốc ở mép dưới
def f(): return [tam('glassy1', 4.74, .80, 0, '#6a5c38', '#8c8450'), tam('glassy2', 4.74, .80, .03, '#7a6c40', '#a09658', sc=2.0)]
@P('bekinh', elev=10, azim=-12)   # bể kính của trại nuôi: khung gỗ sơn xanh, lưng gạch men sáng, nền cát trắng
def f():
    W_, H_, D_ = 1.42, .56, .46; k = '#2f7f94'
    khung = sculpt('khung', [([box((0, .02, 0), W_/2+.03, .022, D_/2+.03, .012), box((0, H_+.01, D_/2), W_/2+.03, .018, .020, .01), box((0, H_+.01, -D_/2), W_/2+.03, .018, .020, .01)]+[box((s*(W_/2+.005), H_/2, z), .018, H_/2+.02, .018, .008) for s in (-1, 1) for z in (-D_/2, D_/2)], k)], .012, tris_max=700)
    lung = grid('lung', lambda U, V_: np.stack([(U-.5)*W_, .04+V_*(H_-.04), np.full(len(U), -D_/2+.004)], 1), 61, 25, lambda Q, n: mix(mix('#9adcdc', '#d8f6ee', ss(Q[:, 1], .05, .5)), '#6cbcc4', np.maximum(ss(-np.abs((Q[:, 0] % .14)-.07), -.010, -.004), ss(-np.abs((Q[:, 1] % .14)-.07), -.010, -.004))*.55), flip=True)
    cat = sculpt('cat', [([box((0, .048, 0), W_/2-.01, .016, D_/2-.01, .01)], lambda Q, n: mix('#f4e2b4', '#fffaea', ss(nz3(Q, 40), -.4, .6))), ([ell((-.55, .085, -.12), .10, .06, .07), ell((-.42, .07, -.15), .06, .035, .05), ell((.60, .08, -.13), .07, .05, .06)], '#8cb4c0'), ([cap((.52+q*.05, .05, -.15), (.50+q*.075, .30+.06*(q % 2), -.15+.02*q), .010, .006) for q in range(-1, 3)]+[ell((.50+q*.075+s*.035, .13+.07*j, -.14), .040, .009, .015, (0, 0, s*30)) for q in range(-1, 3) for j in range(3) for s in (-1, 1)], lambda Q, n: mix('#2f8a5c', '#a4e070', ss(n[:, 1], -.4, .9)))], .0095, tris_max=1700)
    kinh_ = grid('glass_truoc', lambda U, V_: np.stack([-.40+(U-.5)*.075+V_*.16, .13+V_*.34, np.full(len(U), D_/2)], 1), 4, 5, '#ffffff', flip=True)   # vệt sáng trên mặt kính
    nuoc = grid('mat', lambda U, V_: np.stack([(U-.5)*W_, np.full(len(U), H_-.045), (.5-V_)*(D_-.02)], 1), 13, 5, lambda Q, n: mix('#a8e8f0', '#e4fbff', ss(nz3(Q, 9), -.2, .4)), flip=True)
    return [khung, lung, cat, kinh_, nuoc]
@P('oxy')   # hạt ô-xy xanh nhạt
def f(): return sculpt('oxy', [(ell((0, 0, 0), .05, .05, .05), lambda Q, n: mix('#5cc4f4', '#e0fbff', ss(n[:, 1]*.8+n[:, 2]*.5-n[:, 0]*.3, -.3, 1))), (ell((-.020, .022, .040), .014, .016, .008), '#ffffff')], .0050, tris_max=420)
@P('mau')   # hạt máu đỏ đã ôm ô-xy: bánh tròn dẹt, lõm giữa
def f(): return sculpt('mau', [(ring((0, 0, 0), .032, .018, 'z'), lambda Q, n: mix('#c8202c', '#ff7a6c', ss(n[:, 1]+n[:, 2]*.4, -.4, 1.1))), (ell((0, 0, 0), .034, .034, .009), '#d8303a'), (ball((.026, .024, .020), .013), '#c8f4ff')], .0042, tris_max=480)
@P('tom', elev=14, azim=-10)   # tôm nước ngọt nhỏ, nâu nhạt, râu dài
def f():
    b = lambda Q, n: mix(mix('#a87a54', '#f4d8a8', ss(n[:, 1]+.3*np.sin(Q[:, 0]*420), -.4, 1)), '#7a5038', ss(np.sin(Q[:, 0]*300), .7, 1)*.35)
    return sculpt('tom', [([cap((.06, .045, 0), (.02, .055, 0), .013, .017), cap((.02, .055, 0), (-.03, .050, 0), .017, .013), cap((-.03, .050, 0), (-.065, .028, 0), .012, .007), ell((-.080, .020, 0), .018, .004, .014, (0, 0, 30)), cap((.06, .050, 0), (.092, .060, 0), .005, .0024)], b), ([cap((.05-.022*k, .040, s*.008), (.056-.022*k, .006, s*.018), .0030, .0024) for k in range(4) for s in (-1, 1)]+[cap((.07, .050, s*.006), (.135, .085, s*.030), .0024, .0018) for s in (-1, 1)], '#c88a5c'), ([ball((.066, .057, s*.013), .0052) for s in (-1, 1)], '#241820')], .0030, tris_max=1300)
@P('cabac', elev=6, azim=0)   # ba bạn cá bạc nhỏ
def f():
    def ca(x, y, z, s): b = lambda Q, n: mix(mix('#7c9cb4', '#ffffff', ss(-(Q[:, 1]-y)/s, -.012, .012)), '#4a88a6', ss(-np.abs(Q[:, 1]-y-.003*s), -.0040*s, -.0015*s)*.8); return [([ell((x, y, z), .055*s, .019*s, .011*s), cap((x-.045*s, y, z), (x-.062*s, y, z), .008*s, .005*s), ell((x-.080*s, y+.011*s, z), .020*s, .006*s, .0035*s, (0, 0, -35)), ell((x-.080*s, y-.011*s, z), .020*s, .006*s, .0035*s, (0, 0, 35)), ell((x-.004*s, y+.020*s, z), .016*s, .008*s, .003*s, (0, 0, -18))], b), ([ball((x+.038*s, y+.004*s, z+q*.0085*s), .0048*s) for q in (-1, 1)], '#1c2430')]
    return sculpt('ca', ca(0, 0, 0, 1)+ca(-.13, .055, -.02, .85)+ca(-.10, -.055, .02, .8), .0030, tris_max=1700)
@P('giun')   # giun nước bé xíu
def f(): return sculpt('giun', [([cap((-.045+.018*k, .010*math.sin(k*1.5), 0), (-.027+.018*k, .010*math.sin((k+1)*1.5), 0), .0062, .0062) for k in range(5)], lambda Q, n: mix('#c84a3c', '#ff9a7c', ss(n[:, 1]+.4*np.sin(Q[:, 0]*400), -.5, 1)))], .0024, tris_max=420)
def chu(s, x, y, z, h, r):   # số vẽ bằng ống tròn
    N_ = {'0': [(.5*math.cos(a)*.72, .5*math.sin(a)) for a in np.linspace(0, 2*math.pi, 13)], '1': [(-.22, .28), (.06, .5), (.06, -.5)], '5': [(.30, .5), (-.22, .5), (-.28, .06), (.06, .12), (.32, -.12), (.22, -.42), (-.08, -.5), (-.32, -.36)], '3': [(-.28, .42), (.04, .5), (.28, .28), (.08, .03), (-.06, .02), (.10, 0), (.32, -.24), (.10, -.5), (-.30, -.40)], '4': [(.14, -.5), (.14, .5), (-.32, -.18), (.36, -.18)]}
    w = .86*h; return [tube([(x+(k-(len(s)-1)/2)*w+a*h, y+b*h, z) for a, b in N_[c]], r) for k, c in enumerate(s)]
@P('thuoc', elev=8, azim=0)   # thước ngày bằng gỗ: 0, 15, 30, 45; bạn ốc bò theo ngày
def f():
    XS = (-.84, -.28, .28, .84); go = lambda Q, n: mix(mix('#c08a54', '#f0c890', ss(n[:, 1]*.6+n[:, 2]*.5+nz3(Q*np.array([.4, 6, 1]), 9)*.3, -.3, .9)), '#8a5c3c', 0)
    than = sculpt('than', [([box((0, .11, 0), 1.04, .11, .030, .03)], go), ([box((0, .222, 0), 1.06, .014, .048, .01)], TE)]+[([cyl((x, .105, .020), (x, .105, .042), .092)], CR) for x in XS]+[([ring((x, .105, .040), .092, .010, 'z')], c) for x, c in zip(XS, ('#6cb0cc', '#8ccc70', YE, RE))], .0125, tris_max=2300)
    so = sculpt('so', [(p, '#246f86') for x, s in zip(XS, ('0', '15', '30', '45')) for p in chu(s, x, .105, .046, .085, .0095)], .0052, tris_max=1500)
    oc = sculpt('oc', [([cap((-.90, .250, .0), (-.78, .250, .0), .016, .013), cap((-.785, .252, 0), (-.765, .285, 0), .012, .010)]+[cap((-.768, .288, s*.004), (-.752, .315, s*.012), .0036, .0030) for s in (-1, 1)], '#f4d8a4'), ([ball((-.751, .317, s*.012), .0065) for s in (-1, 1)], '#2a2430'), ([ell((-.850, .292, 0), .044, .040, .030)], lambda Q, n: mix('#d86a3c', '#ffd890', ss(np.sin(np.hypot(Q[:, 0]+.850, Q[:, 1]-.292)*330+np.arctan2(Q[:, 1]-.292, Q[:, 0]+.850)), -.3, .5)))], .0050, tris_max=900)
    return [than, so, oc]
@P('doc', elev=14, azim=0)   # bờ dốc bằng rễ và đất, chỗ bạn họ hàng bò lên (gốc ở giữa chân dốc)
def f():
    d = lambda Q, n: mix(mix('#8a6248', '#d0a47c', ss(nz3(Q*np.array([1, 3, 1]), 5)+n[:, 1]*.4, -.4, .9)), '#8cc468', ss(n[:, 1]+nz3(Q, 7, 3)*.4, .75, 1.1)*.8); return sculpt('doc', [([cap((-.62, .06, .04), (.10, .42, .05), .15, .26), cap((.10, .42, .05), (.62, .60, 0), .26, .34), ell((.45, .22, 0), .52, .34, .34), ell((.0, .10, 0), .5, .18, .30)], d), ([cap((-.5, .14, .22), (.05, .10, .33), .045, .03), cap((.05, .30, .30), (.40, .02, .40), .05, .03), cap((.30, .40, .32), (.72, .04, .40), .05, .03)], lambda Q, n: mix('#7a5444', '#e4b88c', ss(n[:, 1]+n[:, 2]*.4, -.3, 1)))], .020, tris_max=1500)
P.run()
