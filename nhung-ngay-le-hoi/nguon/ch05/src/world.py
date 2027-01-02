# Chương 5 · Rằm tháng Giêng.  a: sân nhà, gian thờ mở cửa (x -12) · b: phố cổ Hội An, quầy đèn lồng (x 0) · giữa b và c: Chùa Cầu · c: bến sông Hoài (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from deco import lotusf, folk
W = World('/home/user/book/ch05', zones=dict(a=-12, b=0, c=12), theme='tropic', seed=505, path='paving', theme_over=dict(hill=.9, waterCol=['#4a90cc', '#78b4e0', '#3676b6', '#d4ecf8'], flowers=dict(butter=1.5, pink=.9, daisy=.6)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, WD, DK = '#fffaf0', '#3c80a6', '#458a88', '#e8604c', '#ffc84a', '#a86e50', '#7a5048'
NGOI, NOC = '#d8876c', '#a8604e'
def cuc(W, x, z, s=1.0, fl='#ffc43c', col='#4a88a6'):      # chậu cúc vàng tròn đầy
    y = W._floor(x, z); W.add(lathe([(.13*s,0), (.19*s,.20*s), (.21*s,.24*s), (.17*s,.24*s), (0,.22*s)], (x,y,z)), col, res=.45)
    W.add(ell((x,y+.38*s,z), .25*s,.19*s,.23*s), lambda P, n: mix('#3f9454', '#94d054', ss(n[:,1], -.4, .8)), 'foliage', res=.5)
    r = np.random.default_rng(int(abs(x*31+z*17))+3); q = []
    for k in range(14): a, e = k*2.4, .15+.85*((k+.5)/14); q.append((x+math.cos(a)*.25*s*math.sqrt(1-(e*.95)**2)+r.uniform(-.01,.01), y+.38*s+.20*s*e, z+abs(math.sin(a))*.23*s*math.sqrt(max(0,1-(e*.95)**2))+.02))
    bloom(W, q, .058*s, fl); W.block(x, z, .2*s); W.clear(x-.25*s, x+.25*s, z-.22*s, z+.22*s)
def binhcuc(W, x, y, z):
    W.add(lathe(curve([(0,0), (.055,0), (.075,.08), (.045,.16), (.060,.20), (0,.19)], 2), (x,y,z)), lambda P, n: mix('#fffaf0', '#4a88a6', ss(np.sin((P[:,1]-y)*52), .3, .7)*.8), res=.42); r = np.random.default_rng(int(abs(x)*50)); q = [(x+math.cos(k*2.4)*.028*math.sqrt(k+.3), y+.33+.075*math.sin(k*1.7), z+.03+.03*math.sin(k*2.4)) for k in range(13)]
    W.add([ell((x+dx, y+.27, z-.01), .075,.07,.05) for dx in (-.05,.05)], '#5aa854', 'foliage', res=.4); bloom(W, q, .046, '#ffc43c'); bloom(W, q[2::3], .038, '#ffe28c')
def denl(W, x, y, z, r=.11, col=CO, kieu=0, day=.18):      # đèn lồng treo: dây, chóp gỗ, thân lụa, tua
    pr = [[(.02,-1.0),(.62,-.80),(1.0,-.1),(.92,.45),(.40,.92),(.02,1.0)], [(.02,-1.05),(.35,-.95),(1.0,-.45),(.96,-.1),(.42,.55),(.22,1.0),(.02,1.02)], [(.02,-1.15),(.95,0),(.02,1.15)], [(.02,-1.0),(.66,-.95),(.74,0),(.66,.95),(.02,1.0)]][kieu]
    f = lambda k: lathe(curve([(a*r*k, b*r*1.05*k) for a, b in pr], 1) if kieu != 2 else [(a*r*k, b*r*1.05*k) for a, b in pr], (x,y,z), n=10)
    W.add(f(1), lambda P, n: mix(col, '#fff0c8', ss(np.cos(np.arctan2(P[:,2]-z, P[:,0]-x)*8), .78, .98)*.30), res=.4); W.add([cyl((x,y+r*1.0,z), (x,y+r*1.22,z), r*.30), cyl((x,y-r*1.25,z), (x,y-r*1.0,z), r*.30)], '#8a5a3c', res=.28); W.add([cap((x,y+r*1.2,z), (x,y+r*1.2+day,z), .006), cap((x,y-r*1.25,z), (x,y-r*2.3,z), .013, .020)], '#d8483c', res=.2); W.add(f(1.02), mx_(col), 'glow', res=.4)
def mx_(c): return '#%02x%02x%02x' % tuple(int(round(float(v)*255)) for v in np.clip(np.asarray(mix(c, '#ffc060', np.array([.42]))).ravel()[:3], 0, 1))
def nhavang(W, x, z, w, wh, rh, col='#f8cf74', d=2.8, cua=(0,), so=(), mai=NGOI):      # nhà ống phố cổ: tường vàng, ngói âm dương, cửa bức bàn, cửa sổ xanh
    W.house(x, z, w=w, d=d, wh=wh, rh=rh, axis='x', wall=('plaster', col), roof=('curvedtile', mai), curve_=.35, corner='#f0dcae', ridge=NOC, base='#d8d4c8', trimcol=WD)
    for q in cua:
        W.box((x+q,.98,z+.03), (1.16,1.80,.07), WD, 'trim'); W.box((x+q,.96,z+.055), (1.02,1.68,.05), '#8e5c48', 'wood'); [W.box((x+q+k*.255-.38,.96,z+.085), (.215,1.62,.03), '#b07a58', 'trim') for k in range(4)]; [W.box((x+q+k*.255-.38,1.40,z+.105), (.15,.52,.02), '#8e5c48', 'trim') for k in range(4)]
    for q, y in so: W.window(x+q, y, z, .72, .82, shutters=TE)
def nguoi(W, x, y, z, ao, toc='#4a3a40', non=False, s=1.0, dai=True, yaw=0, da='#f8d6bc', den=None, q_=.78):      # người đi hội, đứng ngắm (tĩnh)
    k = dict(at=(x,y,z), scale=s, yaw=yaw, bake=False); kq = '#fffaf0' if dai else '#5a80b0'
    W.add([cap((q*.055,.02,0), (q*.05,.50,0), .038, .048) for q in (-1,1)], kq, res=.32*q_, **k); W.add([ell((q*.055,.02,.03), .038,.026,.062) for q in (-1,1)], '#7a5048', res=.25*q_, **k)
    W.add(lathe(curve([(.02,.22 if dai else .46), (.150,.24 if dai else .47), (.115,.62), (.128,.86), (.06,.93), (0,.94)], 2), (0,0,0), n=14), ao, res=.45*q_, **k)
    W.add([cap((q*.125,.85,0), (q*.165,.64,.05), .036, .030) for q in (-1,1)]+[cap((q*.165,.64,.05), (q*.085,.60,.15), .030, .024) for q in (-1,1)], ao, res=.3*q_, **k); W.add([ball((q*.075,.605,.165), .026) for q in (-1,1)]+[ell((0,1.05,0), .100,.110,.100), cap((0,.90,0), (0,.98,0), .035)], da, res=.34*q_, **k)
    W.add([ell((0,1.075,-.022), .112,.115,.102), ell((0,1.03,-.07), .075,.12 if dai else .07,.05)], toc, res=.36*q_, **k); W.add([ell((q*.036,1.045,.096), .0105,.015,.006) for q in (-1,1)], '#3a2c38', res=.2*q_, **k); W.add([ell((q*.058,1.015,.088), .018,.011,.006) for q in (-1,1)], '#f29ab4', res=.2*q_, **k)
    if non: W.add([cyl((0,1.10,0), (0,1.27,0), .205, .006, n=22)], lambda P, n: mix('#f6e2b0', '#dcb878', (np.sin(P[:,1]*190) > .3)*.5), res=.42*q_, **k)
    if den: W.add([cap((.0,.60,.17), (.02,.52,.22), .006)], '#8a5a3c', res=.2*q_, **k); W.add(ell((.02,.44,.22), .07,.08,.07), den, res=.35*q_, **k); W.add(ell((.02,.44,.22), .073,.083,.073), mx_(den), 'glow', at=(x,y,z), scale=s, yaw=yaw, res=.35*q_)
def thuyen(W, x, z, y, L=1.5, yaw=0):      # thuyền gỗ sông Hoài: mũi cong, mắt tròn, mui tre
    X = np.linspace(-1, 1, 17); V_, F_ = [], []
    for t in X:
        a = abs(t); w = .46*(1-a**2.6)+.012; g = .30+.46*a**2.8; k = -.12+.40*a**3.2; V_ += [(t*L, g, w), (t*L, (g+k)/2-.03, w*.80), (t*L, k, 0), (t*L, (g+k)/2-.03, -w*.80), (t*L, g, -w)]
    for i in range(16):
        b = i*5
        for j in range(4): F_.append((b+j, b+5+j, b+6+j, b+1+j))
    ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); T = lambda q: (x+q[0]*ca+q[2]*sa, y+q[1], z-q[0]*sa+q[2]*ca)
    col = lambda P, n: mix(mix('#a8694a', '#c98c60', ss(np.sin((P[:,1]-y)*46), -.2, .8)), '#7a4a40', ss(-(P[:,1]-y), -.02, .12))
    W.mesh([T(q) for q in V_], F_, col, 'prop', smooth_=True, bake=False); W.mesh([T(q) for q in V_], [tuple(reversed(f)) for f in F_], '#b8805c', 'prop', smooth_=True, bake=False)
    W.mesh([T((t*L, .24, s_*(.44*(1-abs(t)**2.6)+.01))) for t in X[1:-1] for s_ in (1,-1)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(14)], '#d8a878', 'prop', flip_to=(0,1,0), bake=False)
    for s_ in (1, -1):
        W.add([tube([T((t*L, .31+.46*abs(t)**2.8, s_*(.46*(1-abs(t)**2.6)+.012))) for t in X[::2]], .024)], '#e8604c', res=.24, bake=False); e = lambda dx, r, h, c: W.add([ell(T((.76*L+dx, .33, s_*(.46*(1-.76**2.6)-.028+h))), r, r, .03, (0,yaw-s_*0,0))], c, res=.24, bake=False); e(0, .125, 0, '#e8604c'); e(0, .100, .016, '#fffaf0'); e(.012, .052, .036, '#3a2c38')
    M = [(-.34+.62*i/4, a_) for i in range(5) for a_ in np.linspace(0, math.pi, 9)]; V2 = [T((u*L, .30+.62*math.sin(a_), .44*math.cos(a_))) for u, a_ in M]; F2 = [(i*9+j, i*9+9+j, i*9+10+j, i*9+1+j) for i in range(4) for j in range(8)]
    tre = lambda P, n: mix('#e6c48c', '#c89a64', (np.sin(P[:,0]*70) > .35)*.55); W.mesh(V2, F2, tre, 'prop', smooth_=True, bake=False); W.mesh(V2, [tuple(reversed(f)) for f in F2], '#c89a64', 'prop', smooth_=True, bake=False)
    for u in (-.34, .28): W.add([tube([T((u*L, .30+.63*math.sin(a_), .45*math.cos(a_))) for a_ in np.linspace(0, math.pi, 10)], .022)], '#a86e50', res=.22, bake=False)
def bongden(W, x, z, col, w=.17, n=5, y=0, k0=.30):      # vệt đèn soi trên nước: vài gạch ngang nhỏ dần
    for i in range(n):
        cx, cz, a, b = x+.05*math.sin(i*2.1+x*3), z+i*k0*(1+.12*i), w*(1-.13*i), .036; W.mesh([(cx-a,y+.03,cz), (cx-a*.55,y+.03,cz+b), (cx+a*.55,y+.03,cz+b), (cx+a,y+.03,cz), (cx+a*.55,y+.03,cz-b), (cx-a*.55,y+.03,cz-b)], [(0,1,2,3), (0,3,4,5)], col, 'glow', flip_to=(0,1,0), bake=False)
# ═════ a · sân nhà và gian thờ
W.zone('a')
W.room(0, -1.55, w=4.7, d=2.35, h=2.25, wall=('plaster', '#fde9c0'), floor=('floortile', '#f2c4a4'), roof=('curvedtile', NGOI), rtype='gable', rh=3.35, posts='#3f7f96', beam='#3f7f96', curve_=.35, ridge=NOC, side=.62, oh=.42)
ZB = -3.9
W.box((0,.40,ZB+.32), (2.15,.76,.50), '#9a5a48', 'wood'); W.box((0,.80,ZB+.33), (2.32,.06,.60), '#7a4540', 'trim'); [W.box((k*.68,.42,ZB+.585), (.56,.50,.03), '#b87458', 'trim') for k in (-1,0,1)]; [W.add([ring((k*.68,.42,ZB+.61), .13, .012, axis='z', n=16)], YE, res=.3) for k in (-1,0,1)]; W.block(0, ZB+.33, 1.18, .32); W.mark('banthotop', 0, .888, ZB+.42)
W.add(lathe(curve([(0,0), (.10,.0), (.13,.08), (.11,.15), (.13,.17), (0,.15)], 2), (0,.83,ZB+.17)), lambda P, n: mix('#3c80a6', '#fffaf0', ss(np.sin(P[:,1]*70), .2, .6)*.8), res=.42); W.add([cap((k*.03,.97,ZB+.17), (k*.05,1.22,ZB+.17), .006) for k in (-1,0,1)], '#c8584c', res=.2); W.add([ball((k*.05,1.22,ZB+.17), .011) for k in (-1,0,1)], '#ffb04c', 'glow', res=.2)
for s in (-1, 1):
    binhcuc(W, s*.92, .83, ZB+.26); W.add(lathe([(.06,0), (.02,.03), (.018,.20), (.045,.22), (0,.22)], (s*.52,.83,ZB+.22)), '#e0a84c', res=.35); W.add([cyl((s*.52,1.05,ZB+.22), (s*.52,1.17,ZB+.22), .022)], '#e8604c', res=.25); W.add(ell((s*.52,1.21,ZB+.22), .017,.035,.017), '#ffd870', 'glow', res=.2)
W.sign('Nhớ ơn tổ tiên', (0, 1.86, ZB+.10), 1.65, .30, bg='#b8443c', fg='#ffe49a', edge='#d8a44c')
for s in (-1, 1): W.box((s*1.42,1.42,ZB+.05), (.24,1.05,.04), '#b8443c', 'trim'); W.box((s*1.42,1.42,ZB+.07), (.17,.95,.03), '#d85c4c', 'trim'); W.add([extr(star(.05,.024), .012, (s*1.42,1.14+.28*k,ZB+.10)) for k in range(3)], '#ffd870', res=.3)
W.picture(-1.98, 1.42, ZB+.05, .52, .62, 'flower'); W.picture(1.98, 1.42, ZB+.05, .52, .62, 'hill')
for x_ in (-.64, -.31, .31, .64): W.add(lathe([(0,0), (.05,0), (.035,.03), (.13,.045), (.15,.075), (.13,.07), (0,.055)], (x_,.83,ZB+.42), n=26), '#d8a44c', res=.5)
W.rug(-.1, -2.55, 2.4, 1.15, '#d8685a', '#fff2dc', '#4a88a6')
W.table(1.28, -2.42, 1.08, .52, .50, id='banqua', col='#d8a878'); W.table(-1.80, -2.95, .55, .5, .52, id='bantra', col='#c49464'); jug(W, -1.88, .57, -2.98, .95, '#5fa6b8'); W.add([cyl((-1.68+.0*k,.57,-2.86-.12*k), (-1.68,.62,-2.86-.12*k), .035,.045) for k in range(2)], CR, res=.35)
denl(W, -1.75, 1.92, -1.36, .15, CO, 0, .16); denl(W, 1.75, 1.92, -1.36, .15, CO, 0, .16)
W.paving(-3.6, 3.6, -1.48, -.12, 'paving', '#f4dcc4')
for x, z, s in ((-2.95,-1.05,1.05), (-3.55,-1.55,1.2), (2.95,-1.05,1.05), (3.55,-1.5,1.2), (-4.15,-.95,.9), (4.2,-.95,.9)): cuc(W, x, z, s, '#ffc43c' if x*z > 0 or s > 1.1 else '#ffdc6c', '#3c80a6')
palm(W, -4.6, -3.2, 1.05); palm(W, 7.6, -5.2, 1.0); W.tree(-5.6, -5.4, 1.2)
W.add(lathe(curve([(0,0), (.20,0), (.34,.26), (.30,.52), (.22,.62), (.26,.66), (.21,.66), (0,.60)], 2), (4.05,0,-2.5)), lambda P, n: mix('#a8684c', '#d8966c', ss(n[:,0]*-.4+n[:,1]*.5+n[:,2]*.4, -.2, .9)), 'stone', res=.55); W.add([cyl((4.05,.61,-2.5), (4.05,.618,-2.5), .21)], '#7cc4dc', res=.45); W.block(4.05, -2.5, .36); W.clear(3.6, 4.5, -2.95, -2.05)
nhavang(W, -7.2, -7.6, 3.4, 2.2, 3.4, '#fbe4a8', cua=(), so=((.9,1.2),), mai='#7ba6b8'); W.fence(-6.4, -2.6, -4.7, -2.6, 'bamboo'); W.fence(4.9, -2.9, 6.6, -2.9, 'bamboo'); shr(W, -5.4, -1.3, .45, fl='#f8c0d0'); shr(W, 5.4, -1.3, .45, fl='#fff0b0'); wbasket(W, 2.02, -1.95, .15, .17, '#d8a868', fill='#f6a23c', y=.05)
W.lamp(-5.9, -1.6, 1.8, '#4f7a8c') if 0 else None
# đoạn nối a sang b: hàng tre, xe đạp, giếng nhỏ
bam(W, 6.9, -4.4, 1.0, 4); bike(W, 6.75, 0, -1.55, 1.0, '#3c80a6', 8); W.block(6.75, -1.55, .6, .16); W.clear(6.0, 7.5, -1.8, -1.3)
# ═════ b · phố cổ
W.zone('b')
W.paving(-5.9, 5.42, -2.75, -.12, 'paving', '#f0dcc4')
nhavang(W, -4.15, -2.85, 3.1, 2.3, 3.35, '#f9d078', cua=(-.62,), so=((.72,1.28),)); nhavang(W, -.95, -3.05, 2.95, 2.55, 3.65, '#f6bf5a', cua=(.0,), so=((-.98,1.35),(.98,1.35)), mai='#cc7c62'); nhavang(W, -2.5, -8.2, 4.4, 2.9, 4.4, '#fbe0a0', cua=()); nhavang(W, 2.8, -8.6, 3.8, 2.7, 4.2, '#f8cf74', cua=(), mai='#7ba6b8')
W.box((-4.15,2.02,-2.62), (2.7,.06,.55), '#3f7f96', 'trim'); W.awning(-.95, 2.05, -3.0, 2.3, .62, '#3f8fa8', '#fff4dc')
climb(W, line((-5.6,2.35,-2.72), (-2.75,2.45,-2.72), 10)+line((-5.55,2.3,-2.70), (-5.6,.5,-2.70), 5), .20, '#f0609c', n=2)
W.sign('Phố cổ Hội An', (-4.15, 1.62, -2.30), 1.45, .28, bg='#2f7a8c')
for x, z, s in ((-5.05,-2.35,.95), (-3.05,-2.45,.85), (.75,-2.65,.9)): cuc(W, x, z, s, '#ffc43c', '#e08a5c' if s < .92 else '#4a88a6')
W.bench(-2.0, -2.55, 1.0, '#4a88a6', back=False)
# quầy đèn lồng
SX = 2.95; W.room(SX, -1.95, w=3.5, d=1.75, h=2.2, wall=('plaster', '#fbe2a0'), floor=('deck', '#e8c8a4'), roof=('curvedtile', NGOI), rtype='shed', posts='#3f7f96', beam='#3f7f96', side=.6, oh=.35)
W.sign('Đèn lồng Hội An', (SX, 1.98, -1.86), 1.70, .26, bg='#3c80a6')
MAU = [CO, YE, '#f29eb6', '#4a9cc0', '#6cb884', '#b48ad8', '#f6a04c']
for k in range(6): denl(W, SX-1.45+.58*k, 1.42+.10*(k%2), -3.05, .17, MAU[k%7], k%4, .30)
for k in (0,2,4): denl(W, SX-1.2+.60*k, .92+.06*(k%2), -3.32, .15, MAU[(k+3)%7], (k+1)%4, .45)
W.box((SX,.30,-3.35), (3.1,.56,.36), '#b8805c', 'wood'); W.block(SX, -3.35, 1.55, .2); [W.box((SX-1.2+.34*k,.63,-3.33), (.26,.10,.22), MAU[(k*2)%7], 'prop') for k in range(8)]
W.box((SX,.27,-1.20), (2.15,.50,.50), '#c08a64', 'wood'); W.box((SX,.545,-1.19), (2.34,.05,.60), '#e0b484', 'wood'); drape(W, SX, .52, -.905, 2.1, .26, '#3c80a6', '#ffd46c', 5); W.block(SX, -1.20, 1.18, .32); W.mark('quay', SX, .572, -1.14); W.clear(SX-1.3, SX+1.3, -1.6, -.8)
[W.box((SX+s*1.10,1.12,-1.36), (.055,1.10,.055), WD, 'trim') for s in (-1,1)]; W.box((SX,1.66,-1.36), (2.32,.055,.055), WD, 'trim'); W.mark('giatreo', SX, 1.63, -1.36)
denl(W, SX-.78, 1.33, -1.36, .155, '#f6a04c', 1, .13); denl(W, SX+.78, 1.33, -1.36, .155, '#6cb884', 0, .13)
nguoi(W, .12, 0, -2.45, '#4a9cc0', non=True, yaw=20, den=CO); nguoi(W, .58, 0, -2.35, '#f29eb6', yaw=-25, s=.96); nguoi(W, -5.62, 0, -1.9, '#f0a860', dai=False, yaw=35, s=1.05); W.block(.35, -2.40, .36, .15); W.block(-5.62, -1.9, .16)
palm(W, 5.0, -3.4, .95) if 0 else None; shr(W, -6.3, -1.2, .45, fl='#f8c0d0')
# ═════ c · bến sông Hoài
W.zone('c')
YW = -.34; W.water(-6.75, 16.0, -11.2, -2.05, y=YW, shore=.35)
for x0, x1 in ((-6.9,-1.85), (-.75,6.0), (6.0,14.0)): W.box(((x0+x1)/2,-.24,-1.86), (x1-x0,.60,.34), '#ecdcc0', 'stone', 'stonewall'); W.box(((x0+x1)/2,.055,-1.84), (x1-x0,.07,.44), '#f6ead0', 'stone')
W.block(-4.35, -1.85, 2.5, .2); W.block(6.6, -1.85, 7.35, .2); W.paving(-6.6, 7.2, -1.62, -.12, 'paving', '#f0dcc4')
W.pier(-1.85, -.75, -3.55, -1.62, y=.05, col='#f0cfa8')
# Chùa Cầu: cầu đá vòm, lan can gỗ, mái ngói ba nhịp
BX, BZ = -4.55, -4.55; DO, GO = '#b8604e', '#8e5548'
for s in (-1, 1): W.box((BX+s*1.72,-.12,BZ), (.52,1.0,1.42), '#e8c8a8', 'stone', 'stonewall')
for s in (-1, 1): W.box((BX+s*.62,-.18,BZ), (.30,.86,1.42), '#e8c8a8', 'stone', 'stonewall')
cong = lambda x: .42+.16*(1-((x)/2.1)**2)
def dai(x0, x1, y0, h, z0, z1, col, n=10):
    xs = np.linspace(x0, x1, n); V_, F_ = [], []
    for x in xs: V_ += [(BX+x, cong(x)+y0, z1), (BX+x, cong(x)+y0+h, z1), (BX+x, cong(x)+y0+h, z0), (BX+x, cong(x)+y0, z0)]
    for i in range(n-1): b = i*4; F_ += [(b,b+4,b+5,b+1), (b+1,b+5,b+6,b+2)]
    W.mesh(V_, F_, col, 'wood', flip_to=(0,.6,1))
dai(-2.1, 2.1, -.20, .20, BZ-.72, BZ+.72, '#d8a888')
for x0, x1 in ((-1.42,-.80), (-.42,.42), (.80,1.42)):      # lòng vòm
    xm, r = (x0+x1)/2, (x1-x0)/2; W.add([ring((BX+xm,-.02,BZ+.70), r+.05, .05, axis='z', n=10, a0=0, a1=180)], '#f2dcc0', 'stone', res=.4)
for k in range(9): x = -1.96+.49*k; y = cong(x); W.box((BX+x,y+.62,BZ+.62), (.085,1.24,.085), DO, 'trim')
dai(-2.0, 2.0, .16, .07, BZ+.58, BZ+.67, GO); dai(-2.0, 2.0, .38, .07, BZ+.58, BZ+.67, GO); [W.box((BX-1.9+.19*k, cong(-1.9+.19*k)+.28, BZ+.62), (.035,.20,.03), '#d88468', 'trim') for k in range(21)]
W.mesh([(BX-2.0,.45,BZ-.66),(BX+2.0,.45,BZ-.66),(BX+2.0,1.82,BZ-.66),(BX-2.0,1.82,BZ-.66)], [(0,1,2,3)], '#e8a080', 'architecture', 'plaster', flip_to=(0,0,1)); [W.box((BX+q,1.15,BZ-.62), (.42,.50,.04), '#ffe6a4', 'glow') for q in (-1.5,-.5,.5,1.5)]; [W.box((BX+q,1.15,BZ-.63), (.50,.58,.03), GO, 'trim') for q in (-1.5,-.5,.5,1.5)]
W._roof(BX-2.12, BX-1.02, BZ+.72, BZ-.72, 1.62, 2.30, 'x', .20, 'curvedtile', '#cc7c62', curve_=.45, ridge=NOC, trimcol=DO); W._roof(BX+1.02, BX+2.12, BZ+.72, BZ-.72, 1.62, 2.30, 'x', .20, 'curvedtile', '#cc7c62', curve_=.45, ridge=NOC, trimcol=DO); W._roof(BX-1.10, BX+1.10, BZ+.78, BZ-.78, 1.88, 2.72, 'x', .22, 'curvedtile', '#dc8c70', curve_=.5, ridge=NOC, trimcol=DO)
W.box((BX,2.80,BZ), (2.2,.10,.12), NOC, 'trim'); [W.add([cap((BX+s*1.12,2.80,BZ), (BX+s*1.36,2.98,BZ), .05,.02)], NOC, res=.35) for s in (-1,1)]; W.sign('Chùa Cầu', (BX, 1.80, BZ+.84), .92, .20, bg='#8e4c44', fg='#ffe49a')
for k in range(5): denl(W, BX-1.72+.86*k, 1.36+(.14 if k in (1,2,3) else 0), BZ+.80, .115, [CO,YE,CO,YE,CO][k], [0,1,0,1,0][k], .16)
W.box((BX+2.65,-.22,BZ-.1), (1.15,.78,2.1), '#ecdcc0', 'stone', 'stonewall'); W.box((BX+2.65,.19,BZ-.1), (1.22,.07,2.16), '#f6ead0', 'stone'); cuc(W, BX+2.9, BZ+.65, .01) if 0 else None; Q_ = [(-.30,.42,.10,.24), (.02,.55,.0,.30), (.32,.40,.08,.24), (.10,.36,.34,.22), (-.18,.32,.36,.18)]; W.add([ell((BX+2.7+dx,.22+dy,BZ-.35+dz), r,r*.9,r) for dx, dy, dz, r in Q_], lambda P, n: mix('#3f9454', '#a8dc62', ss(n[:,1], -.4, .9)), 'foliage', res=.4); bloom(W, [(BX+2.7+dx+r*.75*math.cos(a), .22+dy+r*.6*math.sin(a), BZ-.35+dz+r*.75) for dx, dy, dz, r in Q_ for a in (.4,1.8,3.4,5.0)], .06, '#f0609c'); binhda = W.add(lathe([(0,0),(.12,0),(.10,.06),(.05,.10),(.05,.34),(.13,.38),(.13,.42),(0,.42)], (BX+2.35,.22,BZ+.72)), '#e6dcc8', 'stone', res=.42); W.add(cyl((BX+2.35,.64,BZ+.72), (BX+2.35,.84,BZ+.72), .085, n=10), '#fff0c4', res=.3); W.add(cyl((BX+2.35,.64,BZ+.72), (BX+2.35,.84,BZ+.72), .088, n=10), '#ffd88c', 'glow', res=.3); W.add(cyl((BX+2.35,.84,BZ+.72), (BX+2.35,.98,BZ+.72), .16, .01, n=10), NOC, res=.3)
W.box((-6.9,.02,BZ), (.6,.5,2.0), '#ecdcc0', 'stone', 'stonewall')
# bờ bên kia: dãy nhà vàng sáng đèn, cây, người đứng ngắm
for x, w, h, c in ((-6.6,3.6,2.0,'#f8cf74'), (-2.4,3.2,2.35,'#f6bf5a'), (1.7,3.4,1.9,'#fbe0a0'), (5.7,3.3,2.3,'#f8cf74'), (10.0,3.8,2.0,'#f6bf5a')):
    W.house(x, -12.6, w=w, d=2.6, wh=h, rh=h+.95, axis='x', wall=('plaster', c), roof=('curvedtile', '#cc7c62'), curve_=.35, corner=None, ridge=NOC)
    for q in (-.9, .1, 1.0): W.box((x+q,h*.52,-12.56), (.55,.75,.05), '#8e5c48', 'trim'); W.box((x+q,h*.52,-12.53), (.42,.62,.03), '#ffe6a4', 'glow')
    for q in (-1.3,-.4,.5,1.4): W.add(ell((x+q,h-.32,-12.2), .15,.18,.15), MAU[int(abs(x*3+q*5))%7], res=.3); W.add(ell((x+q,h-.32,-12.2), .155,.185,.155), mx_(MAU[int(abs(x*3+q*5))%7]), 'glow', res=.3)
W.box((3.5,-.1,-11.35), (24,.7,.3), '#ecdcc0', 'stone', 'stonewall')
for x, c, n_, d_, y_, dn in ((-4.6,'#4a9cc0',True,True,10,None), (-.5,'#f29eb6',False,True,-12,YE), (.15,'#f6bc4c',False,False,14,None), (3.6,'#6cb884',True,True,-10,CO), (4.2,'#fffaf0',False,True,8,None), (7.8,CO,False,False,-16,None)): nguoi(W, x, .22, -11.35, c, non=n_, dai=d_, yaw=y_, s=1.12, den=dn, q_=.52)
thuyen(W, 4.35, -3.75, YW, 1.45, 196); denl(W, 3.95, 1.02, -3.62, .10, YE, 0, .04)
W.zone('c')
for x, c in ((-6.8,CO),(-5.7,YE),(-3.4,'#f29eb6'),(-2.2,'#ffb45c'),(-1.2,YE),(.6,'#ff9a5c'),(1.7,YE),(2.9,'#f29eb6'),(4.7,YE),(5.8,'#ff9a5c'),(7.0,YE),(9.2,'#f29eb6'),(10.4,YE)): bongden(W, x, -10.75, mx_(c), .20, 5, YW)
for k in range(5): bongden(W, BX-1.72+.86*k, BZ+1.05, '#ffc878', .15, 3, YW, .22)
# trên bến: đèn đá, chậu cúc, ghế, bàn vẽ
W.table(-3.05, -.84, .92, .56, .40, id='bansong', col='#d8a878')
for x, z, s in ((4.9,-1.2,1.0), (5.7,-1.25,.9)): cuc(W, x, z, s, '#ffc43c', '#4a88a6' if s > .95 else '#e08a5c')
shr(W, 6.4, -1.2, .4, fl='#f0609c')
for x, z, c in ((2.2,-2.45,'#f29ec0'), (5.4,-2.5,'#f8c0d8'), (2.75,-2.7,'#fff0f4')): lotusf(W, x, YW+.02, z, c, .10)
palm(W, 7.4, -1.6, 1.1) if 0 else None; shr(W, 7.6, -1.0, .45, fl='#f8c0d0')
W.zone('all', 0); W.tree(-20.5, -4.2, 1.2); forest_dry(W, .8, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
