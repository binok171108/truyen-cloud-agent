import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch25', zones=dict(a=-12.5, b=0, c=12.5), theme='city', seed=25, path='tiles'); W_init(W)
CR, BL, TE, CO, YE, PK = '#fffaf0', '#3c80a6', '#458a88', '#ee7a64', '#f2b84c', '#f6a4b4'
COOK = lambda P, n: mix('#d08c44', '#ffdc94', ss(n[:, 1]*.4+n[:, 2]*.5+nz3(P, 16)*.4, -.4, .9))
MI = lambda P, n: mix('#e8c884', '#fff4d0', ss(n[:, 2]*.6+n[:, 1]*.4+nz3(P*np.array([30, 1, 1]), 1)*.5, -.4, .8))
def cua(x, y, z, w, h, sh=None, hop=None):   # cửa sổ phố: khung kem, kính xanh, hộp hoa
    W.box((x, y, z+.02), (w+.12, h+.12, .05), CR, 'trim'); W.box((x, y, z+.035), (w, h, .05), '#9cd0ea', 'trim'); W.box((x, y, z+.055), (.03, h, .03), CR, 'trim'); W.box((x, y+h*.14, z+.055), (w, .03, .03), CR, 'trim')
    if sh: [W.box((x+s*(w*.5+.14), y, z+.045), (.17, h+.08, .05), sh, 'trim') for s in (-1, 1)]
    if hop: W.box((x, y-h/2-.09, z+.12), (w+.1, .12, .16), '#4a88a6', 'trim'); dots(W, [(x-w*.45+w*.9*k/6, y-h/2+.0+.03*(k % 2), z+.15) for k in range(7)], .045, hop)
def nhapho(x, z, w, wh, rh, wall, roof, dr, sh=None, hop=PK, shop=None, d=2.2, cols=2):   # nhà phố hẹp cao, mái chóp quay ra đường
    W.house(x, z, w=w, d=d, wh=wh, rh=rh, wall=('plaster', wall), roof=('tiles', roof), ridge='#c0645a', oh=.16); xs = [0] if cols == 1 else [-w*.24, w*.24]
    [cua(x+dx, wh-.55, z, .36, .62, sh, hop) for dx in xs]; W.box((x, wh+.32, z+.02), (.30, .38, .05), CR, 'trim'); W.box((x, wh+.32, z+.035), (.20, .28, .05), '#9cd0ea', 'trim')
    if shop: W.box((x, .92, z+.03), (w*.8, .9, .06), CR, 'trim'); W.box((x, .92, z+.05), (w*.72, .8, .05), '#a8d8ec', 'trim'); W.awning(x, 1.75, z, w*.9, .42, shop, CR, drop=.2, n=7)
    else: W.door(x, z, .62, 1.45, dr, arch=True)
# ── a · lớp làm bánh quy: phòng hồng nhạt mái bằng, chiếc bánh quy khổng lồ trên nóc
W.zone('a')
W.paving(-7.0, 7.0, -3.7, -.1, 'paving', '#f2ecf2')
XA = -.6; W.room(XA, -.45, w=5.0, d=2.55, h=2.25, wall=('plaster', '#ffe2da'), floor=('floortile', '#dff0f2'), roof=('fabric', '#5aa6b8'), rtype='flat', back_window=[(-.62, 1.5, 1.0, .85)], side=.5, posts=CR, beam='#4a94a8'); ZB = -3.0+.04
W.awning(XA, 2.42, -.40, 5.3, .5, '#4aa0b4', CR, drop=.26, n=15)
# bánh quy khổng lồ trên nóc
W.add([cyl((XA, 3.08, -1.3), (XA, 3.08, -1.14), .56, n=34)], COOK, 'trim', res=.9); [W.add([ell((XA+a, 3.08+b, -1.12), .075, .06, .03)], '#e87a64', res=.4) for a, b in ((-.28, .20), (.10, .32), (.32, .02), (-.04, -.04), (-.34, -.18), (.14, -.33))]; W.box((XA, 2.58, -1.22), (.9, .14, .3), CR, 'trim')
W.sign('Lớp bánh quy', (XA, 2.42, .16), 1.55, .32, bg='#e8705c', edge='#b84c40')
# tường sau
W.box((XA, .42, ZB+.005), (4.96, .84, .03), '#a8d4d8', 'architecture', 'clapboard'); W.box((XA, .86, ZB+.02), (4.96, .06, .06), CR, 'trim')
YC = counter(W, -1.55, -2.72, w=1.7, h=.74, col='#5fa8b8', doors=4, d=.48); W.curtain(XA-.62, 1.5, ZB, 1.0, .85, '#f2b84c')
def maytron(x, y, z):   # máy trộn bột đứng, màu san hô
    W.add([box((0, .02, 0), .10, .02, .13, .02), box((0, .15, -.09), .045, .13, .045, .02), ell((0, .29, .01), .065, .055, .15)], CO, at=(x, y, z), yaw=-55, res=.55); W.add(lathe([(.035, 0), (.065, .03), (.082, .10), (.078, .10), (0, .02)], n=16), STEEL, at=(x+.045, y+.04, z+.03), res=.6); W.add([cap((x+.045, y+.10, z+.03), (x+.045, y+.25, z+.03), .012)], '#c8d4dc', res=.3)
maytron(-2.12, YC, -2.72); jars(W, -1.62, YC, -2.80, ('#fff4dc', '#f0c88c', '#8a5a44', '#f6a4b4')); vz(W, -1.02, YC, -2.76, '#5a9cb4', '#ffd85a', 1.0)
# thanh treo cán bột và khuôn cắt
W.box((-2.35, 1.86, ZB+.03), (.95, .05, .05), '#c8925c', 'trim')
for k, x in enumerate((-2.70, -2.42, -2.14)): W.add([cap((x, 1.38, ZB+.07), (x, 1.68, ZB+.07), .040)], '#e8bc84', res=.5); W.add([cap((x, 1.70, ZB+.07), (x, 1.80, ZB+.07), .016), cap((x, 1.26, ZB+.07), (x, 1.36, ZB+.07), .016)], (CO, TE, YE)[k], res=.35)
def khuon(pts, x, y, z, c): q = [(x+a, y+b, z) for a, b in pts]; W.add([cap(q[i], q[(i+1) % len(q)], .011) for i in range(len(q))], c, res=.28)
HEART = [(.0, -.09), (.08, -.01), (.085, .05), (.04, .08), (0, .045), (-.04, .08), (-.085, .05), (-.08, -.01)]
for k, x in enumerate((.12, .40, .68)): khuon([star(.10, .045), HEART, circle(.08, 10)][k], x, 1.70, ZB+.05, ('#3c80a6', '#e8604c', '#3c8a84')[k])
W.box((.40, 1.86, ZB+.03), (.85, .05, .05), '#c8925c', 'trim')
# bảng xanh vẽ bánh
W.box((.40, 1.22, ZB+.02), (.98, .58, .04), '#d8a468', 'trim'); W.box((.40, 1.22, ZB+.035), (.88, .48, .04), '#3f8478', 'trim'); [khuon([(a*.9, b*.9) for a, b in s_], .13+.27*k, 1.22, ZB+.06, c) for k, (s_, c) in enumerate(((star(.10, .045), '#ffe07a'), (circle(.08, 9), '#ffffff'), (HEART, '#ffb0c0')))]
# lò nướng tường có cửa kính, vạch vàng cho bé
def lo(x, z):
    W.box((x, .82, z), (.98, 1.64, .58), '#4a94a8', 'trim'); W.box((x, 1.66, z), (1.06, .08, .66), CR, 'trim')
    for y, h in ((.52, .56), (1.16, .46)):
        W.box((x, y, z+.30), (.84, h, .04), '#fffaf0', 'trim'); W.box((x, y-.02, z+.315), (.66, h-.16, .04), '#6c4a54', 'trim'); W.box((x, y-.02, z+.322), (.60, h-.22, .04), '#ffb860', 'glow'); W.box((x, y+h/2-.045, z+.35), (.56, .03, .04), STEEL, 'trim')
        [W.add([ell((x+q*.15, y-.08, z+.35), .055, .022, .012)], '#d08c44', res=.35) for q in (-1, 0, 1)]
    dots(W, [(x+q*.13, 1.50, z+.31) for q in (-2, -1, 1, 2)], .032, YE); W.block(x, z, .5, .3)
lo(1.22, -2.62); W.mesh([(.52, .056, -1.98), (1.86, .056, -1.98), (1.86, .056, -1.88), (.52, .056, -1.88)], [(0, 1, 2, 3)], '#ffc83c', 'trim', flip_to=(0, 1, 0), bake=False)
potrail(W, .92, 1.62, 2.0, ZB, 'cs'); lampL(W, -1.35, 1.72, -1.35, CO, .4); lampL(W, .15, 1.72, -1.35, YE, .4)
# bàn học thấp, ghế, thảm, bao bột
W.table(-.62, -1.20, 2.2, .72, .50, col='#f2d4a4', leg='#5a9cb0', id='ban'); rug2(W, -.62, -.66, 3.0, .40, '#5aa0b8', '#fff2dc', '#f2a08c')
stool(W, -2.18, -1.62, CO, .34); stool(W, -2.42, -1.02, YE, .30)
def baobot(x, z, s, c, y=None): W.sack(x, z, s, '#fff2d8', y); yy = W._floor(x, z) if y is None else y; W.add([ell((x, yy+s*.42, z+s*.385), s*.22, s*.17, s*.03)], c, res=.4)
baobot(-2.72, -2.55, .40, CO); baobot(1.62, -1.02, .32, BL) if False else None
W.shelf(-2.72, -2.80, .01, .01, .01, 1, fill='none') if False else None
[W.add([cyl((-.02+dx, .50, -1.44+dz), (-.02+dx, .50+h, -1.44+dz), r_)], c, res=.5) for dx, dz, h, r_, c in ((.16, .0, .15, .055, '#fffaf0'), (.32, .03, .11, .05, '#f6a4b4'))]; W.add([cyl((.14, .65, -1.44), (.14, .68, -1.44), .058), cyl((.30, .61, -1.41), (.30, .635, -1.41), .053)], TE, res=.4)
hangpot(W, -2.9, 1.66, -.12, '#f29eb6') if False else None
pt(W, -3.35, -.42, .20, .30, '#4a88a6', fl=PK); pt(W, 2.16, -1.12, .18, .28, '#e88a68', fl='#ffd85a'); W.mark('gia', 2.98, .02, -.78)
# phố: nhà hẹp nhiều màu, xe bánh, đèn đường
nhapho(-4.35, -2.0, 1.75, 2.55, 3.6, '#cfe6f4', '#ec8a74', CO, shop='#ee7a64'); nhapho(-6.2, -2.4, 1.8, 3.0, 4.05, '#ffe6b0', '#5a94b4', TE, hop='#ffffff')
nhapho(3.05, -2.7, 1.8, 2.75, 3.8, '#d8ecd4', '#e8866c', BL, shop='#f2b84c'); nhapho(4.95, -2.3, 1.75, 2.4, 3.4, '#f8ccd0', '#5a94b4', '#4a94a0', hop='#ffd85a'); W.tree(6.9, -3.2, 1.1)
W.lamp(4.0, -1.05, 2.3, '#3c6d8c'); W.lamp(-5.25, -1.0, 2.3, '#3c6d8c'); W.bench(5.2, -1.05, 1.15, '#4a90b0'); W.tree(.9, -5.0, 1.2); W.tree(-2.6, -4.8, 1.2); W.tree(-7.6, -4.6, 1.1); W.tree(6.0, -5.6, 1.2)
def xebanh(x, z):   # xe đẩy bán bánh quy
    W.box((x, .52, z), (.92, .34, .46), '#f6a4b4', 'trim'); W.box((x, .71, z), (1.0, .05, .54), CR, 'trim'); [W.add([ring((x+s*.28, .22, z+.25), .19, .028, axis='z', n=16)], '#3c80a6', res=.4) for s in (-1, 1)]; [W.add(rods([(x+s*.28-.18, .22, z+.25), (x+s*.28+.18, .22, z+.25)], .012)+rods([(x+s*.28, .04, z+.25), (x+s*.28, .40, z+.25)], .012), '#3c80a6', res=.3) for s in (-1, 1)]
    [W.add([cyl((x-.33+.22*k, .735+.035*j, z+.05), (x-.33+.22*k, .765+.035*j, z+.05), .085)], COOK, res=.4) for k in range(4) for j in range(2+k % 2)]; [W.cyl((x+s*.44, .72, z-.18), .018, .85, CR, prof='trim', res=.3) for s in (-1, 1)]; W.awning(x, 1.66, z-.22, 1.1, .5, '#4aa0b4', CR, drop=.14, n=6); W.block(x, z, .5, .28)
xebanh(-4.35, -1.15)
# ── b · tiệm mì kéo tay: cột san hô, mái ngói xanh cong, đèn lồng, giàn phơi mì
W.zone('b')
W.paving(-6.6, 6.6, -3.6, -.1, 'floortile', '#f6e2c4')
W.room(.2, -.55, w=4.7, d=2.5, h=2.2, wall=('plaster', '#def0e2'), floor=('floortile', '#fbe8cc'), roof=('curvedtile', '#4a98a4'), rtype='gable', rh=3.45, curve_=.55, back_window=[(1.35, 1.45, .85, .8)], side=.5, posts='#e8705c', beam='#f0b85c', ridge='#2f7484', oh=.36); ZN = -3.05+.04
W.box((.2, .40, ZN+.005), (4.66, .80, .03), '#7cbcc0', 'architecture', 'planks'); W.box((.2, .82, ZN+.02), (4.66, .06, .06), '#f0b85c', 'trim')
def denl(x, y, z, r=.13, c='#f2604c', L=.12):   # đèn lồng tròn dẹt nhẹ
    W.add([ell((x, y, z), r, r*.86, r)], lambda P, n: mix(shade(c, .10), '#ffe8a8', ss(np.cos(np.arctan2(P[:, 2]-z, P[:, 0]-x)*8)*.22+n[:, 2]*.45, .25, 1.05)*.7), res=.42); W.add([cyl((x, y+r*.78, z), (x, y+r*1.0, z), r*.45), cyl((x, y-r*1.0, z), (x, y-r*.78, z), r*.45)], '#f0c04c', res=.22); W.add([cap((x, y-r*1.0, z), (x, y-r*1.75, z), .016), cap((x, y+r, z), (x, y+r+L, z), .007)], '#e8a03c', res=.25)
LAN = ['#f2604c', '#ffc040', '#3c9cb0']
[denl(-1.85+.82*k, 1.90, -.42, .135, LAN[k % 3], .10) for k in range(6)]
W.sign('Mì kéo tay', (.2, 2.42, -.10), 1.5, .34, bg='#c8503c', edge='#8e3a30')
def batmi(x, y, z, s):   # tranh bát mì
    W.box((x, y, z), (1.05*s, .78*s, .04), '#e8a83c', 'trim'); W.box((x, y, z+.012), (.95*s, .68*s, .04), '#fff6e4', 'trim'); W.mesh([(x+s*.32*math.cos(a), y-.02*s+s*.30*math.sin(a), z+.036) for a in np.linspace(math.pi, 2*math.pi, 12)], [tuple(range(12))], '#3c80a6', 'trim', flip_to=(0, 0, 1), bake=False)
    W.add([tube([(x+s*(-.24+.12*k+.03*math.sin(t*6+k)), y+s*(.0+.12*t), z+.045) for t in (0, .33, .66, 1)], .014*s) for k in range(5)], '#f0b84c', res=.3); W.add([cap((x+.08*s, y+.02*s, z+.055), (x+.36*s, y+.26*s, z+.055), .012*s), cap((x+.14*s, y+.02*s, z+.055), (x+.40*s, y+.22*s, z+.055), .012*s)], '#c8503c', res=.3)
batmi(-.02, 1.50, ZN+.02, .95)
# bếp nồi nước dùng bốc khói bên trái, giá bát, kệ
W.box((-1.38, .36, -2.52), (1.05, .72, .72), '#f4d8b8', 'stone', 'brick'); W.box((-1.38, .74, -2.52), (1.14, .06, .80), '#c8dce4', 'trim'); W.box((-1.38, .28, -2.15), (.36, .30, .03), '#6c4a54', 'trim'); W.box((-1.38, .25, -2.14), (.26, .18, .03), '#ffa040', 'glow'); W.block(-1.38, -2.52, .55, .38)
W.add([cyl((-1.38, .77, -2.50), (-1.38, 1.16, -2.50), .33, .35, n=26)], STEEL, res=.9); W.add([ring((-1.38, 1.16, -2.50), .35, .022, n=26)], '#e8f0f4', res=.5); W.add([cyl((-1.38, 1.09, -2.50), (-1.38, 1.13, -2.50), .33, n=24)], '#fff0c4', res=.6); W.mark('noinuoc', -1.38, 1.16, -2.50); potrail(W, -1.80, -1.0, 1.95, ZN, 'lsl')
YS = counter(W, 1.42, -2.72, w=1.5, h=.72, col='#4a94a8', doors=3, d=.46, sink=False); W.curtain(.2+1.35, 1.45, ZN, .85, .8, '#f28a70')
for k, (x, c) in enumerate(((.92, '#3c80a6'), (1.20, '#e8705c'), (1.48, '#3c8a84'))): [bowl(W, x, YS+.055*j, -2.70, .115, c) for j in range(3 if k != 1 else 2)]
jug(W, 1.82, YS, -2.68, 1.2, '#f2b84c'); W.add([cyl((2.05, YS, -2.66), (2.05, YS+.13, -2.66), .05)], '#4a98a4', res=.5); W.add([cap((2.05+.012*k, YS+.06, -2.66), (2.05+.035*k, YS+.29, -2.66), .007) for k in (-1, 0, 1)], '#c8503c', res=.25)
def day_mi(x0, x1, y, z, L, n, th=.018):   # rèm sợi mì vắt trên sào: dải mảnh
    V_, F_ = [], []; q = random.Random(int(x0*10)+7)
    for i in range(n):
        x = x0+(x1-x0)*(i+.5)/n; l = L*(1+q.uniform(-.24, .06)); w = (x1-x0)/n*.34; b = len(V_)
        for t in np.linspace(0, 1, 5): dx = .034*math.sin(t*5+i*1.1)*t; dz = .02 if t > 0 else -.0; V_ += [(x-w+dx, y-l*t, z+dz), (x+w+dx, y-l*t, z+dz)]
        F_ += [(b+2*j, b+2*j+1, b+2*j+3, b+2*j+2) for j in range(4)]
    W.mesh(V_, F_, lambda P, n_: mix('#e4bc6c', '#fff2c8', ss(np.sin(P[:, 0]*97)*.5+(P[:, 1]-y+L)/L*.6, -.3, .9)), 'prop', bake=False, smooth_=True, flip_to=(0, 0, 1))
def gianphoi(x0, x1, z, h=1.45, L=.95, n=26):
    for x in (x0, x1): W.cyl((x, 0, z), .035, h+.08, '#d89c5c', prof='trim', res=.4); W.box((x, .03, z), (.10, .06, .46), '#c08048', 'trim'); W.block(x, z, .07)
    W.add([cap((x0-.1, h, z), (x1+.1, h, z), .024)], '#c08048', 'trim', res=.4); day_mi(x0+.06, x1-.06, h+.01, z+.012, L, n); W.block((x0+x1)/2, z, (x1-x0)/2, .08)
gianphoi(-4.55, -3.15, -1.35); gianphoi(-5.0, -3.6, -2.15, 1.7, 1.05, 24); gianphoi(3.35, 4.65, -1.55, 1.5, .95, 24)
W.table(-.02, -1.02, 2.5, .78, .54, col='#dce8ee', leg='#4a94a8', id='bantho'); W.add([box((-.02, .545, -1.02), 1.24, .012, .38, .008)], lambda P, n: mix('#c4d8e2', '#ffffff', ss(nz3(P, 5)+.2, -.3, .5)), 'trim', res=.5)
baobot(2.02, -1.55, .40, CO); baobot(2.05, -2.02, .36, TE)
lampL(W, -.02, 1.75, -1.75, YE, .3)
# hai bên: bàn ăn, chậu hoa, ghế; phố sau
W.table(-5.55, -.98, .85, .7, .48, col='#e8b478', leg='#e8705c', round_=True, id='banan'); bowl(W, -5.55, .48, -.95, .13, '#3c80a6', '#f6d890'); stool(W, -6.2, -1.0, CO, .32); W.block(-5.55, -.98, .4)
W.table(5.6, -1.0, .85, .7, .48, col='#e8b478', leg='#4a94a8', round_=True, id='banan2'); jug(W, 5.78, .48, -1.05, .9, '#7ab8c8'); stool(W, 6.22, -1.1, '#5a86ba', .32); W.block(5.6, -1.0, .4)
pt(W, -2.62, -.55, .19, .30, '#3f86a4', fl='#ffd85a'); pt(W, 3.0, -.50, .19, .30, '#3f86a4', fl='#f28a9c'); washstand(W, 3.0, -2.2, '#4a94a8') if False else None
bam(W, -6.5, -2.9, 1.0); W.fence(-6.4, -3.3, -2.6, -3.3, 'bamboo'); pass
def nhang(x, z, w, wall, c, wh=2.3, rh=3.4): W.house(x, z, w=w, d=2.4, wh=wh, rh=rh, axis='x', wall=('plaster', wall), roof=('curvedtile', '#5a9cac'), curve_=.45, ridge='#2f7484'); [cua(x+s*w*.27, 1.45, z, .5, .6, c) for s in (-1, 1)]; W.door(x, z, .7, 1.5, c)
nhang(-4.3, -4.7, 3.0, '#ffe8c0', '#e8705c'); nhang(5.0, -4.9, 3.0, '#f8d8cc', '#3c80a6'); W.tree(2.7, -5.2, 1.1); W.tree(-1.9, -5.4, 1.15); W.tree(-6.6, -5.2, 1.1)
def dayden(p0, p1, n, k0=0): q = [tuple(p0[i]+(p1[i]-p0[i])*t-(.22*math.sin(math.pi*t) if i == 1 else 0) for i in range(3)) for t in np.linspace(0, 1, n+1)]; W.add(tube(q, .009), '#8e6656', res=.2); [denl(a[0], a[1]-.15, a[2], .10, LAN[(k+k0) % 3], .04) for k, a in enumerate(q[1:-1])]
[W.cyl((x, 0, -.72), .035, 2.3, '#e8705c', prof='trim', res=.35) or W.block(x, -.72, .08) for x in (-6.1, 6.3)]; dayden((-2.3, 2.28, -.5), (-6.1, 2.25, -.72), 5); dayden((2.7, 2.28, -.5), (6.3, 2.25, -.72), 5, 1)
# ── c · sân bạt nhún: cổng cán bột khổng lồ, hai khung lưới xoay
W.zone('c')
W.paving(-3.6, 3.6, -3.0, -.1, 'floortile', '#eadcf0')
MU = lambda P, n: mix('#c8864c', '#ffd49c', ss(n[:, 1]*.3+n[:, 2]*.5-n[:, 0]*.3+nz3(P*np.array([1, .2, 1]), 12)*.4, -.5, .9))
for s in (-1, 1):   # hai chiếc muỗng gỗ dựng đứng làm cột
    W.add([cap((s*2.95, .0, -2.55), (s*2.95, 1.75, -2.55), .11, .09)], MU, 'trim', res=.5); W.add([ell((s*2.95, 2.12, -2.55), .34, .46, .10)], MU, 'trim', res=.7); W.add([ell((s*2.95, 2.12, -2.47), .24, .35, .06)], '#e0a060', 'trim', res=.5); W.block(s*2.95, -2.55, .2); W.box((s*2.95, .08, -2.55), (.5, .16, .5), '#5a9cb4', 'stone')
W.add([cap((-2.15, 2.78, -2.52), (2.15, 2.78, -2.52), .25)], MU, 'trim', res=1.1); [W.add([cap((s*2.32, 2.78, -2.52), (s*3.0, 2.78, -2.52), .10)], '#e8705c', 'trim', res=.7) or W.add([ball((s*3.08, 2.78, -2.52), .15), ], '#e8705c', 'trim', res=.6) or W.add([cyl((s*2.22, 2.78, -2.52), (s*2.36, 2.78, -2.52), .17)], '#f2c04c', 'trim', res=.6) for s in (-1, 1)]
W.sign('Bên trong cục bột', (0, 2.78, -2.20), 2.1, .32, bg='#3c80a6', edge='#285c7c')
def khung(x, z, R, yc, c1):   # bệ và hai trụ đỡ khung xoay
    y = plinth(W, x, z, R+.16, .10, '#fff4e4', c1)
    for s in (-1, 1): W.add([cap((x+s*(R+.10), y, z), (x+s*(R+.10), yc, z), .055, .045)], c1, 'trim', res=.4); W.add([ball((x+s*(R+.10), yc+.02, z), .085)], '#f2c04c', 'trim', res=.4)
    return y
khung(-1.22, -1.28, .86, .98, '#3c80a6'); W.mark('khungmi', -1.22, .98, -1.28); khung(1.42, -1.28, .74, .90, '#e8705c'); W.mark('khungquy', 1.42, .90, -1.28); W.mark('demmi', -1.22, .10, -1.28)
W.sign('Bột mì sợi', (-1.22, .26, -.18), .92, .24, post=True, bg='#3c80a6', edge='#285c7c'); W.sign('Bột bánh quy', (1.42, .26, -.18), 1.05, .24, post=True, bg='#d8604c', edge='#9c3e34')
# thau, túi bột, phới khổng lồ hai bên
def tuibot(x, z, s, c): W.add([box((x, .55*s, z), .36*s, .55*s, .24*s, .05)], '#fff4e0', 'trim', res=.8); W.box((x, .50*s, z+.245*s), (.60*s, .5*s, .02), c, 'trim'); W.add([ell((x, .52*s, z+.262*s), .15*s, .17*s, .02)], '#ffe08a', res=.45); W.box((x, 1.12*s, z), (.66*s, .10*s, .30*s), c, 'trim'); W.block(x, z, .4*s, .28*s)
tuibot(-4.35, -1.75, 1.25, '#5a9cc0'); tuibot(-5.15, -2.05, 1.0, '#f28a74')
W.add(lathe([(.30, 0), (.42, .06), (.72, .40), (.80, .72), (.76, .74), (.66, .42), (0, .30)], (4.55, 0, -1.75), n=30), '#5ab0bc', 'trim', res=1.0); W.add([ell((4.55, .66, -1.75), .70, .22, .70)], '#fff0c8', 'trim', res=.9); W.block(4.55, -1.75, .75)
W.add([cap((4.75, .7, -1.7), (5.35, 1.75, -1.85), .07)], '#e88a5c', 'trim', res=.6)
bulbline(W, (-2.95, 2.45, -2.4), (-6.2, 2.2, -1.2), 6); bulbline(W, (2.95, 2.45, -2.4), (6.2, 2.2, -1.2), 6); [W.cyl((s*6.2, 0, -1.2), .035, 2.25, CR, prof='trim', res=.35) or W.block(s*6.2, -1.2, .08) for s in (-1, 1)]
for s in (-1, 1): pt(W, s*3.55, -.45, .2, .32, ('#4a88a6', '#e88a68')[s > 0], fl=('#ffd85a', PK)[s > 0]); W.bench(s*5.5, -.95, 1.1, '#4a90b0'); W.tree(s*3.9, -4.3, 1.1); W.tree(s*6.9, -3.4, 1.1); W.fence(s*3.4, -3.15, s*6.6, -3.15, 'hedge')
nhapho(-5.9, -4.9, 1.9, 2.9, 4.0, '#ffe0b8', '#5a94b4', CO, hop=None); nhapho(5.6, -4.9, 1.9, 2.9, 4.0, '#cfe6f4', '#ec8a74', TE, hop=None); nhapho(-.95, -6.0, 1.9, 2.6, 3.7, '#f8d0d0', '#5a94b4', BL, hop=None); nhapho(1.05, -6.2, 1.9, 3.0, 4.1, '#d8ecd8', '#ec8a74', CO, hop=None)
W.zone('all', 0); W.orchard(n=5); forest_dry(W, .32, ('round',)); skyline(W, -44, 24); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
