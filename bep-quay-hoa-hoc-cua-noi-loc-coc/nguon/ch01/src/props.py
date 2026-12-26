import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch01/src/_raw/props')
SHELL = lambda a='#fff4e4', b='#f2d6b4': speck(a, b, 60)
def egg(c, s=1.0, rot=(0, 0, 0)): return [ell(c, .046*s, .058*s, .046*s, rot), ell((c[0], c[1]-.008*s, c[2]), .048*s, .046*s, .048*s, rot)]
def weave(a='#e0b070', b='#a8743f'): return lambda P_, n: mix(a, b, ss(np.sin(P_[:, 1]*190)*np.sin(np.arctan2(P_[:, 2], P_[:, 0])*22), 0, .5)*.65)
def basket(r=.17, h=.12, col=None): return (lathe([(0, 0), (r*.78, 0), (r, h*.85), (r*1.07, h), (r*.93, h), (r*.82, h*.35), (0, h*.22)]), col or weave())
@P('rotrung')
def f():   # rổ sáu quả trứng giống hệt nhau
    q = [(-.075, .10, .055), (.0, .105, .075), (.075, .10, .05), (-.05, .115, -.045), (.045, .115, -.05), (.0, .165, .01)]
    return [sculpt('ro', [basket(.17, .115), (ring((0, .115, 0), .178, .012), '#c88a4c')], .006, tris_max=1800)] + [sculpt(f'q{k}', [(egg(p, 1.0, (18*(k % 3)-18, 0, 24*(k % 2)-12)), SHELL(*(('#fff4e4', '#f2d6b4') if k % 2 else ('#f6d8b4', '#e0b084'))))], .0042, tris_max=380) for k, p in enumerate(q)]
def banded(dot, axis='y', c=(0, 0, 0), a=.058, b=.0465, lo=.40, hi=.56):   # quả trứng có một vòng sơn rõ nét
    def f(u, v):
        t = v*math.pi; h = -np.cos(t)*a; r = np.sin(t)*b*(1-.16*h/a); x, z = r*np.cos(u*2*math.pi), r*np.sin(u*2*math.pi)
        return np.stack([h, x, z], 1)+np.array(c) if axis == 'x' else np.stack([x, h, z], 1)+np.array(c)
    k = 0 if axis == 'x' else 1; A, Z = [-math.cos(q*math.pi)*a+c[k] for q in (lo, hi)]; sh = SHELL()
    return grid('trung', f, 26, edges(15, (lo, hi)), lambda P_, n: np.where(((P_[:, k] > A) & (P_[:, k] < Z))[:, None], hexrgb(dot), sh(P_, n)), flip=axis == 'y')
@P('trungcam')
def f(): return banded('#f08a3c', 'x', a=.062, b=.049, lo=.58, hi=.72)
@P('trungxanh')
def f(): return banded('#2f9cc8', 'x', a=.062, b=.049, lo=.58, hi=.72)
for nm, dot in (('c1', '#f08a3c'), ('c2', '#f08a3c'), ('x1', '#2f9cc8'), ('x2', '#2f9cc8')):
    @P(nm)
    def f(dot=dot): return banded(dot, 'y', (0, .058, 0))
@P('khay')
def f():   # khay gỗ có thành
    w = wood('#e2b07a', '#b07c50'); return sculpt('khay', [(box((0, .012, 0), .36, .012, .17, .01), w), ([box((0, .032, s*.168), .372, .026, .012, .01) for s in (-1, 1)]+[box((s*.366, .032, 0), .012, .026, .178, .01) for s in (-1, 1)], '#5a9cb4')], .0072, tris_max=1500)
def ro_nhan(dot):   # rổ có nhãn hình quả trứng
    return [sculpt('ro', [basket(.155, .10), (ring((0, .10, 0), .163, .011), dot), (box((0, .062, .158), .052, .036, .007, .008, (-14, 0, 0)), '#fffaf0'), (ell((0, .062, .166), .019, .025, .006, (-14, 0, 0)), dot)], .0056, tris_max=1900)]
@P('rochin')
def f(): return ro_nhan('#f08a3c')
@P('rosong')
def f(): return ro_nhan('#4aa4c8')
# ── mô hình khổng lồ: nửa quả trứng nằm trên mâm, mặt cắt ngửa lên; nghiêng về phía máy quay khi đặt vào cảnh
SH = lambda P_, n: mix('#eec79c', '#fff0dc', ss(n[:, 1]*-.6+n[:, 2]*.8+.3, -.4, .9))
AX, BZ = .62, .50
def nua(rim=.0, th=.05):   # vỏ: ngoài từ đáy lên miệng, qua mép, vào trong
    def f(u, v):
        t = u*2*math.pi; o = np.minimum(v/.6, 1)*math.pi/2; r = np.sin(o); y = -np.cos(o)*.34; w = np.clip((v-.6)/.12, 0, 1); d = np.clip((v-.72)/.28, 0, 1)
        r = r-w*.075-d*.06; y = y-d*.12; return np.stack([r*AX*np.cos(t), y, r*BZ*np.sin(t)], 1)
    return f
def VACH(P_, c, w=.030): return np.where(((np.abs(P_[:, 2]) < w) & (P_[:, 0] > 0))[:, None], hexrgb('#e8483c'), c)
US = sorted(set(np.round(np.linspace(0, 1, 52, endpoint=False), 4)) | {.0072, .9928, .0112, .9888}-{0})
def polar(a, b, h):   # mặt cắt: đĩa bầu dục, h(P)->độ cao
    def f(u, v): t = u*2*math.pi; x, z = v*a*np.cos(t), v*b*np.sin(t); return np.stack([x, h(x, z, v), z], 1)
    return f
def long_do(c, rx, ry, rz, col, w=.026):   # lòng đỏ vồng lên
    def f(u, v): t = u*2*math.pi; o = v*math.pi/2; return np.stack([c[0]+rx*np.sin(o)*np.cos(t), c[1]+ry*np.cos(o), c[2]+rz*np.sin(o)*np.sin(t)], 1)
    return grid('do', f, 40, 9, col)
@P('bigchin', elev=46, azim=-10)
def f():   # chín: đặc kín tới vỏ, một khối, một vạch đỏ xuyên suốt
    wh = lambda P_, n: VACH(P_, mix('#fffefa', '#ece6e2', ss(nz3(P_, 6), .1, 1.)*.6)); ye = lambda P_, n: VACH(P_, mix('#f8a830', '#ffdc70', ss(nz3(P_, 9)*.5+.5*n[:, 1], .1, 1.)))
    vo = grid('vo', nua(), US, 18, lambda P_, n: np.where((P_[:, 1] > -.012)[:, None], VACH(P_, np.tile(hexrgb('#f3d3a6'), (len(P_), 1))), SH(P_, n)), flip=True)
    return fuse('quay', [vo, grid('trang', polar(AX*.93, BZ*.93, lambda x, z, v: .004+.0*x), US, 14, wh), long_do((-.03, .0, 0), .235, .055, .215, ye)])
@P('bigsong', elev=46, azim=-10)
def f():   # sống: vỏ bầu dục riêng, lòng trắng lỏng là một đĩa TRÒN nhỏ hơn cạnh ngắn của vỏ nên quay kiểu gì cũng nằm gọn bên trong
    R = .415; band = lambda P_, n: np.where((P_[:, 1] > -.012)[:, None], VACH(P_, np.tile(hexrgb('#f3d3a6'), (len(P_), 1))), SH(P_, n))
    vo = grid('vo', nua(), US, 24, band, flip=True)
    ria = lambda P_, n: mix('#dff1f4', '#eef9fa', ss(nz3(P_, 7), -.3, .6))   # lòng trắng sát vỏ: phẳng, một màu, đi theo vỏ
    bo = grid('bo', polar(AX*.885, BZ*.885, lambda x, z, v: -.080+0*x), US, 10, ria)
    def h(x, z, v): return -.078+.018*(1-v**6)+.012*np.sin(np.arctan2(z, x)*3+v*9)*np.sin(np.clip(v, 0, 1)*math.pi)*(1-v**6)
    def liq(P_, n):
        a = np.arctan2(P_[:, 2], P_[:, 0]); r = np.hypot(P_[:, 0], P_[:, 2])/R; w = np.sin(a*3+r*9.8); c = mix(mix('#cfeaf0', '#ffffff', ss(w, 0, .9)), '#8fcbdc', ss(-w, .45, 1.)*.8); c = mix(c, '#e6f5f7', ss(r, .82, .99)); return np.where((r < .97)[:, None], VACH(P_, c, .024), c)
    ye = lambda P_, n: mix('#f29a24', '#ffe07c', ss(n[:, 1]*.8+n[:, 0]*-.3+nz3(P_, 9)*.2, 0, 1.))
    return [fuse('vo', [vo, bo]), fuse('long', [grid('nuoc', polar(R, R, h), US, 18, liq), long_do((-.05, -.085, .02), .175, .14, .175, ye)])]
@P('mam')
def f():   # mâm xoay
    return sculpt('mam', [(cyl((0, -.41, 0), (0, -.36, 0), .52, .50), '#5a9cb4'), (ring((0, -.36, 0), .50, .022), '#f0c45c'), (lathe([(0, -.62), (.30, -.62), (.16, -.52), (.13, -.41), (0, -.41)]), '#e8dccc')], .016, tris_max=1200)
@P('diatrung')
def f():   # đĩa trứng luộc cắt đôi xếp hoa
    out = [(lathe([(0, 0), (.09, 0), (.185, .022), (.19, .032), (.10, .016), (0, .014)]), lambda P_, n: mix('#fffdf8', '#7cc0dc', ss(np.hypot(P_[:, 0], P_[:, 2]), .165, .175)))]
    for k in range(6):
        a = k*math.pi/3; c = (math.cos(a)*.088, .036, math.sin(a)*.088); out += [(ell(c, .046, .022, .033, (0, -math.degrees(a), 0)), '#fffefa'), (ell((c[0]*.94, .050, c[2]*.94), .021, .013, .021), '#ffbe3c')]
    return sculpt('dia', out+[([ell((.02*math.cos(k*2.1), .034, .02*math.sin(k*2.1)), .022, .012, .012, (0, k*70, 0)) for k in range(3)], '#6fb85c')], .0042, tris_max=2400)
P.run()
