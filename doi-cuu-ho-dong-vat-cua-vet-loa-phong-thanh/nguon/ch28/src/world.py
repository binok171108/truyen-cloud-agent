import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch28', zones=dict(a=-12.5, b=0, c=12.5), theme='reef', seed=28, path=None, theme_over=dict(ground=['#f6e8c8', '#fff8e6', '#e8d2a8'], density=0, flowers={}, hill=.3)); W_init(W)
CR, BL, TE, RE, YE, OR, PK = '#fffaf0', '#3c80a6', '#458a88', '#e8604c', '#ffc84a', '#f08a4c', '#f0509c'
HG = ('#e81c7c', '#ff4ca0')                                   # hoa giấy
# ── a · bến đảo Cù Lao Chàm: nhà vàng mái ngói âm dương, giàn hoa giấy, vại sành, biển ngọc với thuyền gỗ
W.zone('a'); W.water(-40, 5.3, -46, -3.3, y=-.14, shore=.5)
W.paving(-6.2, 5.2, -2.95, 1.15, col='#cfe0ea')
W.box((-.3, .03, -3.0), (11.4, .16, .22), '#d8c4a8', 'stone')   # bờ kè đá
for k in range(14): W.box((-5.7+k*.83, -.02, -3.06), (.72, .22, .24), ('#c8b8a8', '#d8c8b4', '#b8aca4')[k % 3], 'stone')
xetin(W, -4.45, -1.45)
XH = -1.72; ZH = -1.95
W.house(XH, ZH, w=2.7, d=1.0, wh=1.84, rh=2.36, axis='x', wall=('plaster', '#ffcf68'), roof=('curvedtile', '#cc7c68'), curve_=.55, ridge='#3f7ca6', oh=.26, corner='#fff2d4', trimcol='#fff2d4')
W.door(XH-.62, ZH, .62, 1.18, col=BL, frame='#fff2d4', y=.22); W.window(XH+.62, .98, ZH, .72, .72, shutters=TE, frame='#fff2d4'); W.box((XH-.62, .14, ZH+.16), (.9, .12, .32), '#d8c4a8', 'stone')
W.sign('Bến Vườn San Hô', (XH, 1.74, ZH+.36), 1.75, .32, bg='#2f6f9c', edge='#fff2d4')
for q in (-1.25, 1.25): W.add([cap((XH+q, 1.52, ZH+.14), (XH+q, 1.30, ZH+.14), .055), cap((XH+q, 1.30, ZH+.14), (XH+q, 1.24, ZH+.14), .03)], ('#e8503c', '#ffb03c')[q > 0], 'trim', res=.4)
# giàn hoa giấy
XG, ZG, HGi = 1.35, -1.75, 1.98
for x in (XG-1.30, XG+1.30):
    for z in (ZG-.62, ZG+.42): W.cyl((x, 0, z), .062, HGi, '#fff2d4', prof='trim', res=.5); W.box((x, .09, z), (.22, .18, .22), '#d8c4a8', 'stone'); W.block(x, z, .13)
for z in (ZG-.62, ZG+.42): W.box((XG, HGi, z), (3.05, .09, .09), '#8ec0cc', 'trim')
for k in range(7): W.box((XG-1.35+k*.45, HGi+.08, ZG-.10), (.06, .07, 1.35), '#8ec0cc', 'trim')
def giay(pts, r=.17, n=5, c=0): climb(W, pts, r, None, ('#2f8a5c', '#8cd068'), jit=.07); q = W.rs; bloom(W, [(x+q.uniform(-1, 1)*r*1.05, y+q.uniform(-.9, .9)*r, z+r*q.uniform(.62, .9)) for x, y, z in pts for _ in range(int(n*1.3))], .052, HG[c])
giay(line((XG-1.45, HGi+.14, ZG+.40), (XG+1.45, HGi+.16, ZG+.40), 13), .18, 6); giay(line((XG-1.3, HGi+.24, ZG-.1), (XG+1.3, HGi+.26, ZG-.1), 8), .20, 4, 1)
giay([(XG-1.32, HGi-.10, ZG+.46), (XG-1.38, HGi-.38, ZG+.46), (XG-1.30, HGi-.66, ZG+.46)], .12, 6); giay([(XG+1.32, HGi-.10, ZG+.46), (XG+1.36, HGi-.34, ZG+.46)], .12, 6, 1); giay([(XG+1.30, .55, ZG+.38), (XG+1.34, 1.0, ZG+.40), (XG+1.28, 1.4, ZG+.42)], .10, 4)
# bể dưỡng tròn: chân khảm xanh, vách sau xanh nước, vành trắng, mở mặt trước để nhìn
XB, ZB, RB = 1.35, -1.52, .60; Y0, Y1 = .62, 1.36
W.add([cyl((XB, 0, ZB), (XB, Y0, ZB), RB+.03, RB+.03, n=32)], '#2f86a4', 'trim', res=.7); W.add([cyl((XB, Y0-.06, ZB), (XB, Y0, ZB), RB+.08, RB+.08, n=32), cyl((XB, 0, ZB), (XB, .08, ZB), RB+.08, RB+.08, n=32)], CR, 'trim', res=.7)
for k in range(15):
    a = math.radians(6+k*12)
    for j in range(3): W.box((XB+math.cos(a)*(RB+.035), .17+j*.16, ZB+math.sin(a)*(RB+.035)), (.10, .12, .02), ('#7cd0dc', '#fff2d4', '#4aa4c0', '#a8e4e4', '#ff9a7c')[(k*2+j*3) % 5], 'trim', rot=(0, 90-math.degrees(a), 0))
n = 26; A_ = np.radians(np.linspace(178, 362, n)); V_ = [(XB+math.cos(a)*RB, y, ZB+math.sin(a)*RB) for y in (Y0, Y1) for a in A_]
W.mesh(V_, [(i, i+1, n+i+1, n+i) for i in range(n-1)], lambda P, m: mix('#3a9cc0', '#a4ecec', ss(P[:, 1], Y0, Y1)), 'glow', flip_to=(0, 0, 1), bake=False, smooth_=True)
W.mesh([(XB+math.cos(a)*(RB+.035), y, ZB+math.sin(a)*(RB+.035)) for y in (Y0, Y1) for a in A_], [(i, i+1, n+i+1, n+i) for i in range(n-1)], '#2f86a4', 'trim', flip_to=(0, 0, -1))
W.add(ring((XB, Y1, ZB), RB+.02, .042, 'y', 26), CR, 'trim', res=.4); W.add([cyl((XB, Y0, ZB), (XB, Y0+.03, ZB), RB-.01, RB-.01, n=28)], '#ffeec4', 'stone', res=.7)
for a in (12, 168): W.cyl((XB+math.cos(math.radians(a))*(RB+.02), Y0, ZB+math.sin(math.radians(a))*(RB+.02)), .028, Y1-Y0, CR, prof='trim', res=.4)
for x, z, r in ((-.36, .02, .07), (.34, -.12, .09), (.22, .22, .045), (-.20, .30, .04)): W.ball((XB+x, Y0+.05, ZB+z), r, ('#c8b8c8', '#a8b4c8')[r > .06], sy=.7, prof='stone', res=.4)
W.block(XB, ZB, RB+.12); W.mark('be_a', XB, Y0+.03, ZB-.04)
# vại sành lớn trồng hoa giấy
def vai(x, z, s=1.0, c='#a85c44', k=0):
    W.add(lathe([(.15*s, 0), (.25*s, .22*s), (.23*s, .42*s), (.17*s, .50*s), (.20*s, .54*s), (.15*s, .53*s), (0, .48*s)], (x, 0, z), n=16), lambda P, m: mix(mix(c, '#e8a07c', ss(m[:, 0]*-.5+m[:, 1], -.2, 1)), '#f0c8a0', ss(-np.abs(P[:, 1]-.36*s), -.045, -.035)*.8), 'stone', res=.5); W.add([rod((x, .5*s, z), (x+.05*s, .95*s, z), .03*s, .02*s)], '#8a6450', res=.4); giay([(x-.16*s, .78*s, z), (x+.02, .98*s, z+.02), (x+.18*s, .84*s, z), (x+.03, 1.14*s, z)], .15*s, 6, k); W.block(x, z, .27*s)
vai(-3.12, -1.42, .92, '#3a78a4'); vai(-.05, -2.35, 1.0, '#3f8a98', 1); vai(4.72, -1.55, 1.05, '#3a78a4');
W.mark('gia', 3.55, .03, -.62); W.clear(2.8, 4.3, -1.2, -.1)
basketboat(W, 3.72, -2.55, .02, .46, tilt=64, yaw=-8, lift=.39); W.block(3.72, -2.5, .5, .22); basketboat(W, 3.0, -4.6, -.10, .5)
fishboat(W, 2.0, -6.0, y=-.16, L=2.4, hull='#3f8ab8', band='#ffb03c', yaw=8); fishboat(W, -.7, -9.2, y=-.16, L=2.6, hull='#3aa088', band='#e8604c', yaw=-10)
for x, z in ((2.55, -2.98), (-.75, -2.98)): W.cyl((x, .1, z), .075, .24, '#5a7c94', prof='trim', res=.5); W.ball((x, .36, z), .095, '#5a7c94', sy=.6, prof='trim', res=.45)
W.barrel(-3.35, -2.35, col='#3c80a6'); W.crate(-.42, -1.45, .34, col='#4a88a6'); wbasket(W, .30, -1.25, .17, .22, fill=None) if 0 else None
# giỏ nhặt rác bằng tre
basket(W, .28, -.92, .23, .34); W.mark('gio', .28, .30, -.92); W.block(.28, -.92, .25)
def doi(x, z, w, h, d, c=('#3a8c84', '#a0d484')): W.add([ell((x, -.3, z), w, h, d), ell((x+w*.55, -.3, z+.4), w*.6, h*.68, d*.8), ell((x-w*.62, -.3, z+.2), w*.55, h*.55, d*.8)], lambda P, m: mix(c[0], c[1], ss(m[:, 1]+nz3(P, 1.2)*.6, -.2, .95)), 'distant', res=.55, bake=False, smooth_=180)
doi(2.6, -27, 7.0, 4.7, 3.0); doi(-9.5, -24, 6.4, 4.0, 3.0, ('#4ca484', '#b4e08c'))
for k in range(16): a = -3.2+k*.8; W.ball((a, .1+.02*(k % 2), -26.0+2.0+.2*math.sin(k)), .45, ('#e8dcc4', '#c8c0b8')[k % 2], sy=.5, prof='distant', res=.2, bake=False)
palm(W, -6.9, -2.2, 1.1); palm(W, 6.6, -1.9, 1.12); lato(W, -5.9, -2.3, .7); duongxi(W, 5.6, -1.05, .45); lato(W, 6.0, -2.1, .8)
for f, x, z in ((saobien, -2.6, 1.28), (vooc, 3.3, 1.30), (vooc, -4.6, 1.3)): f(W, x, z)
# ── b · vườn ươm dưới biển: ba hàng dây căng ngang treo mẩu san hô, thảm cỏ biển, cát trắng cho hải sâm
def nao(W, x, z, s=.4, col='#8cc46c'): W.add([ell((x, .28*s, z), .62*s, .52*s, .52*s)], lambda P, m: mix(mix_hex(col, '#3c5c7c', .4), mix_hex(col, '#fffae0', .35), ss(np.sin(P[:, 0]*20/s+np.sin(P[:, 1]*12/s)*2.2+np.sin(P[:, 2]*10/s)*1.6), -.5, .6)), res=.62); W.block(x, z, .5*s)
W.zone('b'); W.sea(-6.2, 44, sand=('#fdeee0', '#fffaf6', '#ecd8c8')); W.zone('b'); congbong(W, -5.0, col='#4aa8c4')
SH = [('#b8783c', '#ffdc84'), ('#b85c9c', '#ffd0ec'), ('#4c94a8', '#c4f8ec'), ('#8464c0', '#e8d4ff'), ('#e07858', '#ffe4bc')]
def mau(x, y, z, s, k):   # mẩu san hô buộc trên dây: vài ngón nhánh, đầu sáng
    c = SH[k % 5]; q = W.rs; g = q.uniform(-.55, .55); ro = lambda a, b: (x+(a*math.cos(g)-b*math.sin(g))*s, y+(a*math.sin(g)+b*math.cos(g))*s, z+a*.3*s*q.choice((-1, 1))); A1, A2 = ro(-.075, .09), ro(.085, .10); W.add([rod(ro(0, -.10), ro(0, .06), .040*s, .034*s, m=5), rod(ro(0, .03), A1, .033*s, .028*s, m=5), rod(ro(0, .03), A2, .033*s, .028*s, m=5)]+[rod(o_, ro(*e_), .029*s, .018*s, m=5) for o_, e_ in ((A1, (-.145, .17)), (A1, (-.05, .20)), (A2, (.055, .21)), (A2, (.155, .16)))], lambda P, m: mix(c[0], c[1], ss(np.hypot(P[:, 0]-W.x0-x, P[:, 1]-y)/s, .06, .22)), res=.24, smooth_=180)
def giandai(x0, x1, z, hs, n=6, s=1.0, k0=0):   # hai cọc, dây căng ngang, phao tròn trên đầu cọc
    for x in (x0, x1): W.cyl((x, 0, z), .035, hs[-1]+.10, '#e8f4f4', prof='trim', res=.5); W.ball((x, hs[-1]+.22, z), .13, (YE, OR)[x > x0], res=.45); W.ball((x, .05, z), .16, '#a8b0c0', sy=.6, prof='stone', res=.45); W.block(x, z, .17)
    for j, y in enumerate(hs):
        p = [(x0+(x1-x0)*t, y-.05*math.sin(math.pi*t), z) for t in np.linspace(0, 1, 7)]; W.add(rods(p, .013, m=4), '#3c80a6', res=.3)
        for i in range(n): t = (i+.6)/(n+.2); mau(x0+(x1-x0)*t, y-.05*math.sin(math.pi*t), z, s*W.rs.uniform(.95, 1.25), k0+i*2+j)
    W.block((x0+x1)/2, z, abs(x1-x0)/2, .10)
giandai(-3.3, .1, -2.65, (.72, 1.18, 1.64), 7, 1.05); giandai(.75, 3.9, -3.35, (.85, 1.32, 1.78), 5, 1.15, 1); giandai(-4.6, -1.2, -4.6, (1.45, 2.2), 6, 1.35, 2); giandai(4.6, 7.0, -2.5, (.80, 1.30), 4, 1.05, 3)
# giàn tập thấp ở phía trước, bàn đá để mẩu đất nặn
for x in (-1.28, .34): W.cyl((x, 0, -1.30), .040, 1.46, '#ffb84c', prof='trim', res=.5); W.ball((x, 1.50, -1.30), .075, '#fff6e4', res=.45); W.ball((x, .04, -1.30), .13, '#a8b0c0', sy=.6, prof='stone', res=.45); W.block(x, -1.30, .14)
W.add(rods([(-1.28, .92, -1.30), (-.88, .885, -1.30), (-.47, .875, -1.30), (-.06, .885, -1.30), (.34, .92, -1.30)], .015, m=5), '#2f6f9c', res=.35)
W.box((-.47, 1.42, -1.30), (1.66, .06, .06), '#ffb84c', 'trim'); W.sign('Giàn tập', (-.47, 1.26, -1.29), .72, .22, bg='#2f6f9c', edge='#1f4f74')
W.clay([([ell((0, .10, 0), .66, .14, .22), box((0, .16, 0), .58, .06, .17, .05)], lambda P, m: mix('#8ca4bc', '#eaf0f0', ss(m[:, 1]+nz3(P, 8)*.3, -.2, .8)))], (-.47, 0, -.88), voxel=.03, tris=520, clay_amp=.012, prof='stone'); W.block(-.47, -.88, .68, .24); W.mark('khay', -.47, .235, -.86)
# bãi cát của hải sâm
W.mark('cat', 2.45, .012, -1.35)
for x, z, s in ((1.32, -2.05, .22), (3.45, -2.1, .30), (3.5, -.80, .13)): dacum(W, x, z, s, '#d8d0d8', 2)
for x in np.arange(-3.0, 4.2, .30): W.add([ell((float(x), .02, -.36+.04*math.sin(x*3)), .062, .038, .046, (0, 40*math.sin(x*9), 0))], ('#ffd0b0', '#fff2dc', '#ff9a7c', '#8cc8d8')[int(round((x+3)/.30)) % 4], res=.2)   # vạch vỏ ốc: đứng sau vạch này
W.sign('Mắt ngắm, tay không chạm', (-4.35, 1.42, -1.7), 1.62, .30, bg=BL, edge='#285a7c', post=True)
for x, z, h, n in ((-5.4, -2.2, .60, 26), (-6.4, -1.2, .55, 24), (-4.7, -3.3, .7, 26), (-2.2, -3.7, .62, 22), (.4, -4.0, .65, 24), (-5.8, .9, .36, 16), (5.8, .9, .36, 16), (-.4, -5.4, .7, 24), (3.0, -4.6, .65, 24), (6.6, -4.2, .7, 26), (4.6, -4.6, .65, 22)): cobien(W, x, z, h, n, c=('#2f8a74', '#a4e07c'), spread=.6)
nao(W, 4.7, -2.15, .62, '#c8a45c'); nao(W, 5.9, -2.0, .85, '#7cb48c'); banso(W, 6.5, -1.2, 1.0, '#a88ac8'); sung(W, 6.1, -.6, .55, '#c8904c'); sung(W, 7.0, -2.9, .9, '#5a9cc4')
daobien(W, -7.4, -3.6, 1.3, '#7ca4c4', 3)
for f, x, z in ((saobien, -2.4, 1.0), (vooc, 1.5, 1.28), (saobien, 3.6, 1.1), (caugai, 4.7, .2)): f(W, x, z)
# ── c · sườn rạn: tập đoàn san hô phóng to, mỗi ổ là một chiếc cốc đá vôi; hai bên là rừng nhánh san hô khổng lồ
W.zone('c'); ZC = -1.75
def da(P, n): return mix(mix('#c89aa8', '#fff0de', ss(n[:, 1]+nz3(P, 5)*.35, -.35, .75)), '#f4c0a8', ss(nz3(P, 6, 3), .2, .7)*.5)
W.clay([([ell((0, .02, 0), 1.35, .44, .88), ell((-1.25, .0, .02), .95, .36, .74), ell((1.25, .0, .0), .95, .34, .74), ell((-.55, .0, .42), .72, .26, .50), ell((.6, .0, .44), .74, .24, .50), ell((-2.05, .0, -.12), .55, .24, .5), ell((2.05, .0, -.12), .55, .24, .5)], da)], (0, 0, ZC), voxel=.045, tris=1900, clay_amp=.014, prof='stone')
W.block(0, ZC+.05, 2.2, .95); W.block(-2.2, ZC-.1, .5); W.block(2.2, ZC-.1, .5); W.mark('be', 0, .43, ZC)
for k, (x, y, z) in enumerate(((-1.22, .335, .16), (1.22, .315, .18), (-.86, .30, .52), (.90, .28, .54), (-1.92, .20, .12), (1.92, .20, .10))): W.mark(f'o{k+1}', x, y-.02, ZC+z)
# vách tập đoàn phía sau: gò tròn kín những chiếc cốc
def go(x, z, w, h, d, c, sd=1):
    q = random.Random(sd); W.add([ell((x, h*.22, z), w, h*.80, d)], lambda P, n: mix(mix_hex(c, '#3c3c7c', .45), mix_hex(c, '#fff4e4', .25), ss(n[:, 1]+nz3(P, 3)*.3, -.4, .8)), 'stone', res=1.0)
    out = []
    for i in range(400):
        a, b = q.uniform(0, math.pi), q.uniform(.05, .92); e = np.array([math.cos(a)*math.sqrt(1-b*b), b, math.sin(a)*math.sqrt(1-b*b)]); p = np.array([x+e[0]*w, h*.22+e[1]*h*.80, z+e[2]*d])
        if p[1] < .12 or any(np.linalg.norm(p-o[0]) < .275 for o in out): continue
        nn = e/np.array([w, h*.8, d]); out.append((p, nn/np.linalg.norm(nn)))
    V_, F_, C_ = [], [], []; pr = []
    for p, nn in out:
        u = np.cross(nn, [0, 1., .2]); u /= np.linalg.norm(u); v = np.cross(nn, u); b = len(V_)
        for R, l in ((.098, -.01), (.088, .035), (.062, .030), (.052, .004)): V_ += [tuple(p+(u*math.cos(t)+v*math.sin(t))*R+nn*l) for t in np.arange(7)*PI2/7]
        V_.append(tuple(p+nn*.004)); F_ += [(b+j*7+i, b+j*7+(i+1) % 7, b+j*7+7+(i+1) % 7, b+j*7+7+i) for j in range(3) for i in range(7)]+[(b+21+i, b+21+(i+1) % 7, b+28) for i in range(7)]; pr.append(p)
    hi, lo = mix_hex(c, '#fffaf0', .72), mix_hex(c, '#4a3a7c', .5); PP = np.array([p for p, _ in out]); 
    def cc(P, n): dd = np.min(np.linalg.norm((P-np.array([W.x0, 0, 0]))[:, None]-PP[None], axis=2), 1); return mix(lo, hi, ss(dd, .056, .070))
    W.mesh(V_, F_, cc, 'stone', bake=False, smooth_=True); return out
OC = go(-3.35, -3.0, 1.45, 1.75, .95, '#c87cb0', 4)+go(3.35, -3.0, 1.45, 1.65, .95, '#5c9cc8', 6)
import json as _j; _j.dump([[[round(float(v), 4) for v in p], [round(float(v), 4) for v in n]] for p, n in OC], open('/home/user/book/ch28/src/_raw/oc.json', 'w'))
def rung(x, z, s, c, sd):   # san hô nhánh khổng lồ, bóng xanh phía sau
    q = random.Random(sd); pr = []
    def br(p, a, L, R, k):
        e = (p[0]+math.cos(a)*L, p[1]+math.sin(a)*L, p[2]+q.uniform(-.1, .1)*L); pr.append(cap(p, e, R, R*.78))
        if k: [br(e, a+d*q.uniform(.7, 1.2), L*q.uniform(.68, .8), R*.76, k-1) for d in (-.42, .42)]
    br((x, -.05, z), math.pi/2, .72*s, .13*s, 3); br((x-.15*s, -.05, z), math.pi*.70, .6*s, .10*s, 2); br((x+.15*s, -.05, z), math.pi*.30, .6*s, .10*s, 2); W.add(pr, lambda P, n: mix(mix_hex(c, '#2c4c94', .35), mix_hex(c, '#f0fbff', .55), ss(P[:, 1]+n[:, 1]*.2, .1, 2.6*s)), 'stone', res=.24, bake=False, smooth_=180)
rung(-5.4, -3.9, 1.05, '#8c7cd0', 2); rung(5.5, -3.9, 1.05, '#4c9cc0', 5); rung(-1.75, -5.0, .95, '#4c84c0', 7); rung(1.9, -5.0, .92, '#7078c8', 9)
W.mark('nhom', -2.95, .0, -.45); banso(W, -4.7, -1.35, 1.0, '#4aa4b4'); banso(W, 5.0, -1.45, 1.1, '#e89a5c'); quat(W, -5.9, -1.7, 1.2, '#f07ab0', yaw=10); quat(W, 6.2, -1.8, 1.25, '#ffb44c', yaw=-10); nao(W, 4.0, -1.15, .42, '#c8a45c'); ongbien(W, -3.9, -1.55, .7, '#ffb44c')
for f, x, z in ((saobien, -2.4, 1.15), (vooc, -.6, 1.28), (saobien, 2.7, 1.2), (vooc, 4.0, 1.05), (caugai, -3.8, .6)): f(W, x, z)
# ── chung
W.zone('all', 0); nenbien(W, -5.6, 26, z=-6.6, n=8, cols=('#5aa8c8', '#6cb4cc', '#5c98c4', '#74c0c8'))
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
