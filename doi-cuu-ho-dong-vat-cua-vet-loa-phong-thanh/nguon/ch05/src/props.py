import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch05/src/_raw/props')
def oc(P_, n):   # vỏ ốc kem hồng vằn cam
    t = P_[:, 0]; c = mix('#ffe6c4', '#f0a07c', ss(np.sin(t*150+np.arctan2(P_[:, 2], P_[:, 1]-.06)*1.0), .2, .75)); c = mix(c, '#fffaf0', ss(n[:, 1], .5, 1)*.6); return mix(c, '#c86a5c', ss(-n[:, 1], .3, .9)*.6)
XO = [(.000, .060, .060), (.052, .064, .047), (.092, .067, .035), (.123, .070, .025), (.146, .072, .016), (.162, .074, .008)]
H = np.array([-.044, .082, .040])                       # chỗ bị đấm: phía -x, hơi quay ra trước
@P('voc', elev=14, azim=-40)
def f():   # vỏ ốc RỖNG: một miếng vỡ có thể bật ra, dưới là lỗ tối
    def than(P_, n): c = oc(P_, n); d = np.linalg.norm(P_-H, axis=1)+.004*np.sin(P_[:, 1]*260); return mix(mix(c, '#fff6e6', ss(-d, -.041, -.036)), '#5a3040', ss(-d, -.033, -.028))
    body = sculpt('than', [([ell((x, y, 0), r*.92, r, r) for x, y, r in XO], than), (ell((-.012, .034, .040), .034, .022, .026), lambda P_, n: mix('#ffb8a0', '#fff0e0', ss(n[:, 2], 0, .9)))], .0044, tris_max=1700)
    u = H-np.array([0, .06, 0]); u = u/np.linalg.norm(u); q = np.array([0, .06, 0])+u*.0585
    chip = sculpt('manh', [([ell(tuple(q+np.array(o)), .024, .024, .012, (-24, -46, 0)) for o in ((0, 0, 0), (.012, .012, .009), (-.006, -.012, .006))], oc)], .0034, tris_max=500, pivot=tuple(q))
    return [body, chip]
@P('bong')   # bong bóng khổng lồ sinh ra trước chùy: quả cầu trong, vành xanh, hai vệt sáng
def f():
    vien = [(ring((0, 0, .10), .97, .055, 'z', 40), lambda P_, n: mix('#3c9cdc', '#d8f6ff', ss(P_[:, 1]-P_[:, 0]*.4, -.6, .9)))] + [([ell((-.42, .50, .74), .24, .11, .06, (-28, -28, 40)), ell((-.66, .20, .70), .07, .07, .05), ell((.52, -.54, .64), .15, .06, .05, (20, 30, 42))], '#ffffff')]
    return [sculpt('glassycau', [(ell((0, 0, 0), .97, .97, .97), lambda P_, n: mix('#58b8ec', '#c0f0ff', ss(n[:, 1]-n[:, 0]*.4, -.6, 1)))], .05, tris_max=1100), sculpt('vien', vien, .022, tris_max=1500)]
MAU = ['#e8384c', '#f4643c', '#ff9a34', '#ffd03c', '#c8e04c', '#5ccc5c', '#34c0a0', '#3cb8e4', '#3c80e8', '#6a5ce0', '#a854dc', '#f060b0']
@P('mau12')   # mười hai hạt màu quanh con mắt, bốn cụm ba hạt
def f():
    out = []
    for g in range(4):
        s = [(ell((math.cos(a), math.sin(a), 0), .125, .125, .10), lambda P_, n, c=MAU[k]: mix(c, '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.5-n[:, 0]*.3, .55, 1.0)*.75)) for k in range(g*3, g*3+3) for a in (math.pi/2-2*math.pi*k/12,)]; out.append(sculpt(f'm{g+1}', s, .022, tris_max=520, pivot=(math.cos(math.pi/2-2*math.pi*(g*3+1)/12), math.sin(math.pi/2-2*math.pi*(g*3+1)/12), 0)))
    return out
@P('dauvay')   # dấu ký tên trên bưu thiếp: quả bóng tròn đầy vảy
def f():
    def c(P_, n):
        x, y = P_[:, 0]/.045, P_[:, 1]/.045; r = np.hypot(x, y); s = y*4.2+9; row = np.floor(s); u = (x*3.4+.5*(row % 2)) % 1-.5; v = s % 1; e = v-(1-3.2*u*u)*.9; k = np.tile(hexrgb('#c8874c'), (len(x), 1)); k[e > -.02] = hexrgb('#8a5230'); k[(e < -.45)] = hexrgb('#e8b070'); k[r > .90] = hexrgb('#6a3c28'); return k
    g = grid('dauvay', lambda U, V_: np.stack([np.cos(U*2*math.pi)*V_*.045, np.sin(U*2*math.pi)*V_*.045, .003+0*U], 1), 52, 22, c, flip=False); b = grid('b', lambda U, V_: np.stack([np.cos(U*2*math.pi)*V_*.045, np.sin(U*2*math.pi)*V_*.045, .0028+0*U], 1), 20, 3, solid('#6a3c28'), flip=True)
    return fuse('dauvay', [g, b])
P.run()
