import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch02', zones=dict(a=-12.5, b=0, c=12.5), theme='desert', seed=2, path='dirt',
          theme_over=dict(ground=['#dca874', '#ecc494', '#c88c5c'], far=['#b8c878', '#dce0a0'], hill=.7, leaf=['#2f7c64', '#5ca45c', '#98c85c', '#d0e07c'], grass=['#e4ec80', '#b4cc5c', '#80ac50', '#5a8c4c'], density=.34, flowers=dict(pink=.8, butter=.8), mount=['#a8bcd8', '#c8d6e8', '#f0f2f4'], edge='#dcae7c', bark=['#64628c', '#8c7c94', '#c4a8a4'])); W_init(W)
CR, BL, TE, RE, YE, DA = '#fffaf0', '#3c80a6', '#458a88', '#e8604c', '#ffc84a', '#fbf6ec'
def bao(x, z, s=1.0, H=2.9, lean=0, nhanh=7):   # cây bao báp: thân phình, vỏ nhẵn xám hồng, cành ngắn như rễ mọc ngược, tán lưa thưa
    y = W.h(W.x0+x, z)-.05; r = W.rs; ph = r.uniform(0, 1)
    vo = lambda P, n: mix(mix('#8e84aa', '#f0ccb4', ss(n[:, 0]*.45+n[:, 2]*.55+np.sin(P[:, 1]*7+ph*6)*.10, -.6, .75)), '#c8947c', ss(nz3(P*np.array([1, .35, 1]), 3.2, 4), .15, .6)*.45)
    W.add([lathe(curve([(.80*s, 0), (.62*s, .10*H), (.66*s, .38*H), (.56*s, .66*H), (.36*s, .88*H), (.12*s, H)], 3), (x+lean*0, y, z), n=16)] + [ell((x+math.cos(a)*.62*s, y+.06*s, z+math.sin(a)*.62*s), .24*s, .22*s, .16*s, (0, -math.degrees(a), 0)) for a in np.linspace(.3, 5.9, 7)], vo, 'wood', res=.36)
    for k, a in enumerate(np.linspace(.15, PI2-.75, nhanh)):
        e = (x+math.cos(a)*(1.15+.25*(k % 2))*s, y+H+(.55+.20*(k % 3))*s, z+math.sin(a)*.62*s); W.add([cyl((x+math.cos(a)*.16*s, y+H*.90, z+math.sin(a)*.12*s), e, .13*s, .045*s, n=9)], vo, 'wood', res=.25, bake=False)
        c = W.T['leaf']; W.add([ell((e[0], e[1]+.06*s, e[2]), .46*s, .20*s, .34*s), ell((e[0]+.2*s*math.cos(a), e[1]+.20*s, e[2]), .28*s, .15*s, .24*s)], lambda P, n: mix(c[0], c[2], ss(n[:, 1]+nz3(P, 5)*.5, -.5, .9)), 'foliage', res=.24, bake=False)
    W.clear(x-.9*s, x+.9*s, z-.9*s, z+.9*s); W.block(x, z, .78*s, .74*s)
def pachy(x, z, s=1.0, hoa='#fffaf0'):   # cây chai (Pachypodium): thân phồng có gai, chùm hoa trên đầu cành
    y = W.h(W.x0+x, z)-.03; r = W.rs; vo = lambda P, n: mix('#8a9484', '#d4d8c4', ss(n[:, 0]*.4+n[:, 2]*.6, -.6, .8)); tip = []
    P_ = [ell((x, y+.26*s, z), .20*s, .32*s, .19*s)]
    for k, a in enumerate((-.8, .05, .9)): e = (x+math.sin(a)*.42*s, y+(.92-.12*abs(a))*s, z+.06*(k % 2)*s); P_.append(cap((x+math.sin(a)*.08*s, y+.48*s, z), e, .062*s, .038*s)); tip.append(e)
    W.add(P_, vo, 'wood', res=.32)
    for e in tip:
        V_, F_ = [], []
        for d in np.linspace(0, PI2, 7)[:-1]: leaf(V_, F_, e, d, .22*s, .042*s, .5, .4, 3)
        W.mesh(V_, F_, lambda P, n, e=e: mix('#3c9460', '#a4dc6c', ss(np.hypot(P[:, 0]-e[0], P[:, 2]-e[2]), 0, .16*s)), 'foliage', bake=False, smooth_=True); W.mesh(V_, [tuple(reversed(f)) for f in F_], '#4ca060', 'foliage', bake=False, smooth_=True)
        [W.ball((e[0]+math.cos(q)*.05*s, e[1]+.07*s, e[2]+.03*s+math.sin(q)*.04*s), .032*s, hoa, res=.2) for q in (0, 2.1, 4.2)]
    W.clear(x-.35*s, x+.35*s, z-.3*s, z+.3*s); W.block(x, z, .24*s)
def phuong(x, z, s=1.0):   # phượng vĩ: tán xòe đỏ cam
    y = W.h(W.x0+x, z)-.05; b0, _, b2 = W.T['bark']; bk = lambda P, n: mix(b0, b2, ss(n[:, 0]*.6+n[:, 2]*.4, -.6, .7))
    W.add([cyl((x, y, z), (x+.1*s, y+1.35*s, z), .13*s, .09*s, n=10)] + [cyl((x+.1*s, y+1.3*s, z), (x+a*s, y+b*s, z+c*s), .07*s, .035*s, n=7) for a, b, c in ((-.8, 2.15, .1), (-.15, 2.3, -.2), (.5, 2.3, .2), (1.1, 2.1, 0))], bk, 'wood', res=.3, bake=False)
    W.add([ell((x+a*s, y+b*s, z+c*s), r*s, .24*s, r*.66*s) for a, b, c, r in ((-.85, 2.2, .1, .62), (-.1, 2.42, -.2, .72), (.62, 2.40, .15, .70), (1.2, 2.16, 0, .52))], lambda P, n: mix(mix('#2f7c5c', '#74b45c', ss(n[:, 1], -.9, .0)), mix('#e8482c', '#ff9a4c', ss(nz3(P, 7), -.3, .5)), ss(n[:, 1]+nz3(P, 6, 3)*.7, -.05, .4)), 'foliage', res=.42, bake=False); W.clear(x-.3, x+.3, z-.3, z+.3); W.block(x, z, .18*s)
def buicay(x, z, s=1.0, h=.95, c=('#2f7c5c', '#98cc5c')):   # bụi thấp lá tròn
    y = W.h(W.x0+x, z); leafy(W, [(x+a*s, y+b*h, z+d*s) for a, b, d in ((-.50, .30, .02), (.46, .32, .05), (0, .42, .14), (-.30, .72, -.05), (.30, .74, -.02), (0, .98, -.06))], .36*s, c, res=.42); W.clear(x-.75*s, x+.75*s, z-.4*s, z+.5*s); W.block(x, z, .74*s, .40*s)
def canh(pts, r, col=('#74648a', '#d8ac90'), R1=None, m=12):   # cành cây tròn đều: chân tắc kè hoa kẹp vừa khít
    n = len(pts)-1; W.add([cap(pts[i], pts[i+1], r+(R1-r)*i/n if R1 else r, r+(R1-r)*(i+1)/n if R1 else r) for i in range(n)], lambda P, k: mix(mix(col[0], col[1], ss(k[:, 1]*.6+k[:, 2]*.5, -.6, .8)), col[0], ss(nz3(P*np.array([.5, 3, 3]), 9), .15, .5)*.35), 'wood', res=.4)
def chumla(x, y, z, s=.16, n=3): leafy(W, [(x+W.rs.uniform(-.8, .8)*s, y+W.rs.uniform(-.3, .7)*s, z+W.rs.uniform(-.4, .4)*s) for _ in range(n)], s, ('#3c8c5c', '#a4d864'), res=.34)
def vuoncao(x, y, z, s=1.0):   # vượn cáo ở xa: lông nâu, mũ cam, đuôi dài thõng xuống
    W.add([ell((x, y+.13*s, z), .075*s, .13*s, .07*s), ell((x, y+.31*s, z+.02*s), .072*s, .065*s, .065*s), ell((x, y+.29*s, z+.08*s), .034*s, .030*s, .04*s)] + [cap((x+a*.06*s, y+.10*s, z+.05*s), (x+a*.07*s, y+.0, z+.10*s), .026*s) for a in (-1, 1)] + [cap(p, q, .030*s) for p, q in zip([(x-.05*s, y+.03*s, z-.04*s), (x-.12*s, y-.12*s, z-.02*s), (x-.12*s, y-.36*s, z)], [(x-.12*s, y-.12*s, z-.02*s), (x-.12*s, y-.36*s, z), (x-.05*s, y-.50*s, z)])], lambda P, n: mix('#8a7468', '#c4aa94', ss(n[:, 1]+n[:, 2]*.4, -.4, 1)), res=.32, bake=False)
    W.add([ell((x, y+.355*s, z+.01*s), .066*s, .035*s, .055*s)] + [ell((x+a*.062*s, y+.36*s, z), .026*s, .030*s, .016*s) for a in (-1, 1)], '#e88c4c', res=.3, bake=False); [W.ball((x+a*.028*s, y+.32*s, z+.079*s), .013*s, '#2c2030', res=.3) for a in (-1, 1)]
def vachda(x, z, w, h, d, n, kem='#fff2dc'):   # vách đá vôi sáng, từng khối đứng có vân ngang, bóng tím nhạt
    r = W.rs; y = W.h(W.x0+x, z); ks = [1-.13*(k % 2)-.10*((k*7) % 3 == 1) for k in range(n)]
    W.clay([([box((-w/2+w*(k+.5)/n, h*.5*ks[k], r.uniform(-.16, .16)*d), w/n*.60, h*.5*ks[k], d*.5, .10, (0, r.uniform(-12, 12), 0)) for k in range(n)], lambda P, m: mix(mix(mix('#b8b4dc', kem, ss(m[:, 0]*.35+m[:, 2]*.6+nz3(P*np.array([1, 3, 1]), 2)*.45, -.35, .6)), '#e8c4a8', ss(np.sin(P[:, 1]*8.5+nz3(P, 1.5)*2.2), .45, .95)*.40), '#fffdf4', ss(m[:, 1], .5, .85)))], (x, y, z), 0, voxel=max(.05, w*.022), tris=620, clay_amp=.05, prof='stone'); W.clear(x-w/2, x+w/2, z-d/2, z+d/2)
def giay(x, y, z, w, h, k):   # bức phác họa kẹp trên dây
    W.box((x, y-h/2, z), (w, h, .008), '#fffdf4', 'trim'); W.box((x, y+.01, z+.008), (.025, .05, .02), RE, 'trim', res=.3); q = z+.0065
    c = ('#48b45c', '#ff9a2c', '#5a86ba', '#c87a5c')[k % 4]; W.add([ell((x-.01*w, y-h*.52, q), w*.24, h*.15, .003), ell((x+w*.24, y-h*.42, q), w*.10, h*.10, .003)] + ([ring((x-w*.29, y-h*.56, q), w*.07, .006, 'z', 12)] if k % 2 == 0 else [cap((x-w*.22, y-h*.5, q), (x-w*.34, y-h*.25, q), .006)]) + [cap((x+a*w*.12, y-h*.6, q), (x+a*w*.15, y-h*.78, q), .006) for a in (-1, 1)], c, 'trim', res=.3)
# ── a · trạm vẽ dưới gốc bao báp: Bảng Tin bên trái, mái vải, cành cây, Xe Tin bên phải
W.zone('a')
xetin(W, 3.75, -1.10, flip=-1)
bao(-.35, -3.75, 1.38, 3.05); W.mark('goc', -.35, 1.0, -2.6)
# mái vải căng từ thân cây ra hai cột
X0, X1, ZF, ZK = -3.0, -.15, -1.30, -3.35; us = np.linspace(0, 1, 13); vs = np.linspace(0, 1, 5)
def mai(o=0): return [(X0+(X1-X0)*u, 1.98+.42*v-.10*math.sin(math.pi*u)*(1-v*.5)-.07*math.sin(math.pi*v)+o, ZF+(ZK-ZF)*v) for v in vs for u in us]
FF = [(j*13+i, j*13+i+1, j*13+i+14, j*13+i+13) for j in range(4) for i in range(12)]; soc = lambda P, n: np.where(((np.floor((P[:, 0]-X0-W.x0*(np.abs(P[:, 0]).max() > 6))/(X1-X0)*6-.0001) % 2) == 0)[:, None], hexrgb('#2f6c9c'), hexrgb('#fff4dc'))
W.mesh(mai(), FF, soc, 'trim', flip_to=(0, 1, 0), smooth_=True); W.mesh(mai(-.012), FF, '#b8d8e4', 'trim', flip_to=(0, -1, 0), smooth_=True)
for x in (X0+.05, X1-.05): W.cyl((x, 0, ZF), .045, 2.0, '#2f7088', prof='wood', res=.42); W.block(x, ZF, .08); W.add([rod((x, 2.0, ZF), (x+(-.5 if x < -1 else .3), .02, ZF+.45 if 0 else ZF+.02), .008)], '#8a6a50', res=.3)
W.sign('Trạm Vẽ Bao Báp', ((X0+X1)/2, 1.74, ZF+.02), 1.75, .32, bg=TE, edge='#2f6664')
W.paving(X0+.05, X1-.05, ZK+.1, ZF+.15, 'deck', '#f0d0a4')
W.table(-1.05, -2.0, 1.25, .58, .55, id='ban', col='#e0b078', leg=BL); W.mark('hop', -.95, .555, -1.93); openbook(W, -1.42, .56, -1.95, .8); vz(W, -.56, .56, -2.10, '#5aa8c0', '#f0705c'); rolls(W, -1.62, .56, -2.14, 4, .026, .30); W.chair(-1.95, -2.15, 40, col='#5a9cb4'); W.shelf(-2.55, -3.05, .75, 1.15, .3, 3, col='#c89a62', fill='pots')
W.add(rods([(X0+.05, 1.50, -3.05), (-1.9, 1.42, -3.05), (-.95, 1.50, -3.02)], .007), '#8a6a50', res=.3); [giay(x, 1.42 if abs(x+1.75) < .5 else 1.46, -3.03, .30, .36, k) for k, x in enumerate((-2.05, -1.62, -1.20))]
W.mark('gia', -3.75, .012, -.70); W.clear(-4.4, -3.1, -1.3, -.2)
# cây bụi có cành ngang, vách đá vôi sáng phía sau
YA = 1.38; W.mark('canha', .98, YA, -1.40)
canh([(1.98, -.02, -1.55), (1.92, .55, -1.52), (1.80, 1.02, -1.48), (1.62, 1.28, -1.42), (1.40, YA, -1.40), (.55, YA, -1.40)], .075, R1=.021); canh([(1.80, 1.02, -1.48), (2.02, 1.45, -1.55), (2.05, 1.85, -1.55)], .05, R1=.02); canh([(.55, YA, -1.40), (.36, YA+.10, -1.40)], .021, R1=.012); chumla(2.08, 1.98, -1.55, .26, 5); chumla(1.72, 1.90, -1.62, .20, 3); chumla(.30, YA+.14, -1.40, .10, 3); W.block(1.95, -1.52, .16); W.clear(1.5, 2.4, -1.9, -1.2)
vachda(1.7, -5.3, 4.4, 2.2, 1.1, 8); pachy(2.55, -2.75, .95); buicay(-4.75, -2.35, 1.0, .9); buicay(4.9, -2.9, 1.05, 1.0); phuong(-5.0, -4.6, 1.05); dacum(W, .75, -2.75, .36, '#e4d8c8'); dacum(W, -5.6, -1.2, .5, '#e4d8c8'); pachy(5.6, -1.2, .9, '#ffe27a'); coto(W, -4.55, -1.15, .42); coto(W, 2.95, -1.95, .42); coto(W, 5.0, -.75, .38)
jar(W, .22, 0, -2.35, .25, .56, '#35689c'); jar(W, 2.42, 0, -2.0, .22, .46, '#3a7c94'); W.barrel(.62, -2.10, .20, .42, col='#4a78a8'); W.block(.25, -2.3, .4, .3); W.block(2.42, -2.0, .25)
for x, c in ((-2.75, '#3c74a0'), (-.45, '#458a88')): W.pot(x, -1.02 if x < -1 else -1.0, .15, .26, col=c, plant='#5cb45c', fl='#f27a6a')
# ── b · hai bụi cây có cành ngang, đứng sau dây mà nhìn
W.zone('b'); YB = 1.36; W.mark('canh1', -.95, YB, -1.45); W.mark('canh2', 1.85, YB+.02, -1.50)
canh([(-2.05, -.02, -1.70), (-2.02, .60, -1.62), (-1.90, 1.08, -1.52), (-1.68, YB-.03, -1.46), (-1.45, YB, -1.45), (-.30, YB, -1.45)], .085, R1=.021); canh([(-1.90, 1.08, -1.52), (-2.15, 1.50, -1.6), (-2.22, 1.80, -1.62)], .05, R1=.02); canh([(-.30, YB, -1.45), (-.12, YB+.12, -1.45)], .021, R1=.012); chumla(-2.25, 1.92, -1.64, .26, 5); chumla(-1.72, 1.80, -1.70, .20, 3); chumla(-.05, YB+.17, -1.45, .10, 3)
canh([(3.10, -.02, -1.75), (3.05, .62, -1.68), (2.92, 1.10, -1.58), (2.72, YB, -1.52), (2.45, YB+.02, -1.50), (.92, YB+.02, -1.50)], .085, R1=.021); canh([(2.92, 1.10, -1.58), (3.20, 1.55, -1.66), (3.24, 1.82, -1.66)], .05, R1=.02); canh([(.92, YB+.02, -1.50), (.74, YB+.12, -1.50)], .021, R1=.012); chumla(3.30, 1.95, -1.68, .27, 5); chumla(2.75, 1.86, -1.74, .20, 3); chumla(.68, YB+.17, -1.50, .10, 3)
[W.block(x, -1.65, .18) for x in (-2.0, 3.05)]; buicay(-2.75, -2.15, .85, .75); buicay(3.95, -2.05, .9, .8); buicay(-.55, -2.45, .62, .46, ('#3c8c64', '#b8dc70')); buicay(1.35, -2.55, .62, .44, ('#3c8c64', '#b8dc70'))
W.fence(-2.45, -.66, 3.55, -.66, 'rope'); W.sign('Đứng sau dây nhé!', (-3.35, .74, -.72), 1.15, .30, bg=BL, edge='#2c5c7c', post=True)
vachda(-2.2, -5.4, 4.2, 2.1, 1.1, 8); vachda(2.0, -5.7, 4.0, 2.45, 1.1, 7)
dayleo(W, -3.9, -.5, 2.0, -4.78, 5, .9, hoa='#f07ab8'); dayleo(W, .6, 3.6, 2.30, -5.08, 5, 1.0, hoa='#ffb03c'); [pachy(x, -4.35, .8, c) for x, c in ((-.35, '#ffe27a'),)]; bao(-5.35, -3.6, 1.15, 2.9); bao(5.6, -4.2, 1.2, 3.1); phuong(-3.6, -4.1, .95) if 0 else None; pachy(-4.35, -1.45, 1.0); pachy(4.9, -1.35, 1.1, '#ffe27a'); dacum(W, -3.75, -2.9, .42, '#e4d8c8'); dacum(W, .35, -2.0, .22, '#e4d8c8'); [coto(W, x, z, .40) for x, z in ((-1.35, -2.0), (2.2, -1.95), (4.35, -.85), (-4.9, -.75))]
W.add([cap((5.6-.5, 2.55, -3.6), (3.95, 2.62, -3.45), .075, .045)], lambda P, n: mix('#b08a88', '#ecccb8', ss(n[:, 1]+n[:, 2]*.4, -.6, .8)), 'wood', res=.4); vuoncao(4.35, 2.66, -3.42, 1.35); gomoi(W, -6.0, -1.7, .62, '#cc7c50')
# ── c · khán đài soi da: vải trời xanh căng giữa hai cây bao báp, cành lớn, chỗ treo mảnh da
W.zone('c'); YC = 1.12; W.mark('canhto', -.62, YC, -1.62); W.mark('manh', 1.30, .56, -1.62); W.mark('hinh', -.62, .60, -1.12)
bao(-3.75, -3.35, 1.18, 3.0); bao(3.85, -3.55, 1.22, 3.1)
VX, VY = np.linspace(-2.75, 2.85, 15), np.linspace(0, 1, 6); PV = [(x*(1+.02*math.sin(v*3)), .30+2.10*v-.16*math.sin(math.pi*(x+2.75)/5.6)*v, -3.35+.05*math.sin(x*4.2)*(1-.5*v)) for v in VY for x in VX]
W.mesh(PV, [(j*15+i, j*15+i+1, j*15+i+16, j*15+i+15) for j in range(5) for i in range(14)], lambda P, n: mix('#e8f7fb', '#a8dcf0', ss(P[:, 1], .5, 2.3)), 'trim', flip_to=(0, 0, 1), smooth_=True, bake=False)
W.add(rods([(-3.3, 2.52, -3.36)] + [(x, 2.42-.16*math.sin(math.pi*(x+2.75)/5.6), -3.35) for x in np.linspace(-2.75, 2.85, 9)] + [(3.4, 2.52, -3.36)], .014, m=5), '#b8864c', res=.35, bake=False)
for k, x in enumerate(np.linspace(-2.5, 2.6, 9)): W.box((x, 2.40-.16*math.sin(math.pi*(x+2.75)/5.6), -3.32), (.045, .10, .03), (RE, YE, BL)[k % 3], 'trim', res=.3, bake=False)
# cành lớn gác trên hai chạc cây
canh([(-2.05, YC-.02, -1.62), (-1.6, YC, -1.62), (.36, YC, -1.62)], .0506, m=14)
for x, l in ((-1.88, -1), (.26, 1)): canh([(x, -.02, -1.62), (x, .66, -1.62), (x, YC-.10, -1.62)], .075, ('#74648a', '#cc9c84'), R1=.055); canh([(x, .74, -1.62), (x, YC+.0, -1.50)], .034, ('#74648a', '#cc9c84'), R1=.026); canh([(x, .74, -1.62), (x, YC+.0, -1.74)], .034, ('#74648a', '#cc9c84'), R1=.026); W.add([ell((x, .02, -1.62), .22, .07, .18)], '#e4d8c8', 'stone', res=.42)
chumla(-2.16, YC+.10, -1.60, .15, 4); canh([(.36, YC, -1.62), (.55, YC+.10, -1.62)], .035, R1=.018); chumla(.58, YC+.13, -1.62, .10, 3); W.block(-.80, -1.62, 1.25, .26)
# bệ đá treo mảnh da
W.add([box((1.30, .10, -1.66), .78, .10, .34, .05)], '#e8e2d8', 'stone', res=.6); W.add([box((1.30, .225, -1.66), .66, .035, .26, .03)], '#8cc4c8', 'trim', res=.6); [W.cyl((1.30+a*.50, .24, -1.72), .035, .46, '#c08a4c', prof='wood', res=.4) for a in (-1, 1)]; W.block(1.30, -1.66, .80, .36)
# giá ba tấm hình
W.box((-.62, .55, -1.12), (1.56, .045, .12), '#c8925c', 'wood'); [W.cyl((-.62+a*.62, 0, -1.12), .032, .53, '#8a6a7c', prof='wood', res=.4) for a in (-1, 1)]; W.block(-.62, -1.12, .82, .12)
for t, a, c in (('Bình tĩnh', -1, BL), ('Hăng hái', 0, '#d85838'), ('Chịu thua', 1, '#6c6484')): W.sign(t, (-.62+a*.46, .50, -1.045), .43, .14, bg=c, edge='#fff4dc')
W.mark('nhom', -2.55, .0, -.62); W.sign('Soi kỹ rồi hãy kể', (3.95, .92, -1.05), 1.35, .34, bg=TE, edge='#2f6664', post=True)
pachy(-3.45, -1.75, 1.05); pachy(5.05, -1.9, 1.0, '#ffe27a'); buicay(-5.3, -2.3, 1.0, .9); buicay(5.55, -2.4, 1.0, .9); dacum(W, 2.75, -2.45, .38, '#e4d8c8'); dacum(W, -4.6, -1.0, .42, '#e4d8c8'); [coto(W, x, z, .40) for x, z in ((-3.0, -2.5), (3.1, -2.3), (5.6, -.8))]
# ── chung
W.zone('all', 0)
for x, z, s, H in ((-18.8, -5.6, 1.0, 3.0), (-7.4, -8.5, 1.25, 4.0), (7.2, -8.0, 1.2, 3.8), (19.2, -5.4, 1.0, 3.0)): bao(x, z, s, H, nhanh=5)
for x in (-6.4, 6.4): buicay(x, -1.9, .95, .85); coto(W, x+.7, -.75, .4)
gomoi(W, -6.1, -3.0, .8, '#cc7c50'); W.orchard(n=6); forest_dry(W, .55); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
