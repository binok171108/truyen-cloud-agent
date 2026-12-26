import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
def dat(x, z, y):   # tuyết có vệt gió: gợn nhẹ ngoài chỗ đi lại
    k = float(ss(z, 1.35, 2.6))*.05+float(ss(-z, 3.2, 5.5))*.16; return y+k*(math.sin(x*.9+z*1.7)+.6*math.sin(x*2.1-z*.8))
W = World('/home/user/book/ch14', zones=dict(a=-12.5, b=0, c=12.5), theme='arctic', seed=14, path=None, ground=dat, theme_over=dict(density=0, waterCol=['#2f7098', '#4c90b4', '#22587f', '#b4e0f0'])); W_init(W)
CR, BL, TE, RE, YE, OR, NA = '#fffaf0', '#3c80a6', '#458a88', '#d8483c', '#ffc84a', '#f08a3c', '#2f5f8c'
rr = W.rs; SEA = -.16
SNOW = lambda P, n: mix('#a8c6ea', '#ffffff', ss(n[:, 1]+nz3(P, 3)*.12, -.05, .75))
import deco; deco.SNOW = SNOW
_m = W.mesh
def mesh(V_, F_, col, prof='prop', *a, **k):   # mặt tuyết: trắng ấm chỗ nắng, xanh nhạt trong vệt gió, xanh băng gần nước
    if prof == 'terrain':
        def col(P, n):
            X = P*np.array([1, 0, 1]); g = nz3(X*np.array([.55, 1, 2.6])+np.array([0, 0, .5])*P[:, :1], .85, 3, 2); b = nz3(X, .22, 8); c = mix('#f6faff', '#ffffff', ss(b, -.4, .4)); c = mix(c, '#bcd4f0', ss(g, .02, .46)*.62); c = mix(c, '#fff4e2', ss(-g, .1, .6)*.5); lo = ss(-P[:, 1], -.045, .10); c = mix(c, '#9fd0ea', lo); return mix(c, '#3f88b0', ss(-P[:, 1], .10, .4))
    return _m(V_, F_, col, prof, *a, **k)
W.mesh = mesh
# biển băng: nước xanh thẫm phía sau cả ba khu, vào sát bờ ở khu b
W.zone('all', 0); W.water(-60, 62, -60, -7.6, y=SEA, shore=1.2); W.water(-5.4, 5.9, -9.2, -4.1, y=SEA, shore=1.5)
def bang(x, z, w, d, h=.22, n=13, far=True, snow=True):   # tảng băng trôi: chân xanh ngọc dưới nước, thành xanh, mặt tuyết mềm
    R_ = [(math.cos(PI2*k/n)*w/2*rr.uniform(.86, 1.06), math.sin(PI2*k/n)*d/2*rr.uniform(.86, 1.06)) for k in range(n)]; L_ = lambda s, y: [(x+a*s, y, z+b*s) for a, b in R_]; lay = [L_(1.0+.32/max(w, 1.2), SEA+.022), L_(1.05, SEA-.02), L_(1.0, SEA+h*.72), L_(.94, SEA+h), L_(.55, SEA+h+.03)]
    _m(lay[0], [tuple(range(n))], '#6cc4d8', 'stone', flip_to=(0, 1, 0), bake=False)
    V_ = [p for l in lay[1:] for p in l]+[(x, SEA+h+.035, z)]; F_ = [(j*n+k, j*n+(k+1) % n, (j+1)*n+(k+1) % n, (j+1)*n+k) for j in range(3) for k in range(n)]+[(3*n+k, 3*n+(k+1) % n, 4*n) for k in range(n)]
    ob = _m(V_, F_, lambda P, m: mix(mix('#3f96c4', '#a4dcf2', ss(P[:, 1], SEA, SEA+h*.7)), mix('#d2e4f6', '#ffffff', ss(nz3(P*np.array([1, 0, 2]), 1.1, 5), -.4, .3)), ss(P[:, 1], SEA+h*.70, SEA+h*.96)), 'stone', bake=not far, smooth_=False); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); c = sum((f.normal.z*f.calc_area() for f in bm.faces if f.calc_center_median().z > SEA+h*.98)); c < 0 and bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free(); return SEA+h+.03
def go(x, z, L=2.0, h=.5, n=6, y=None, far=True):   # gờ băng: những phiến băng xô chồng lên nhau
    y0 = SEA+.2 if y is None else y
    for k in range(n): u = (k+.5)/n-.5; s = h*(1-1.2*abs(u))*rr.uniform(.75, 1.2); W.add([box((x+u*L, y0+s*.42, z+rr.uniform(-.12, .12)), L/n*.62, s*.55, .16, .02, (rr.uniform(-18, 18), rr.uniform(-40, 40), rr.uniform(-34, 34)))], lambda P, m: mix(mix('#4f9fd0', '#b4def2', ss(m[:, 2]*.6+m[:, 0]*.4, -.6, .7)), '#ffffff', ss(m[:, 1], .15, .6)), 'stone', res=.35, bake=not far)
def ngon(x, z, h, r, y=0, c0='#2f78ac', c1='#8ccae8', yaw=0, bake=True):   # cột băng sáu cạnh, đội mũ tuyết
    V_ = [(x+math.cos(PI2*(k+.5)/6+yaw)*r*q, y+Y, z+math.sin(PI2*(k+.5)/6+yaw)*r*q*.8) for q, Y in ((1.06, -.05), (.98, h*.55), (.90, h)) for k in range(6)]; F_ = [(j*6+k, j*6+(k+1) % 6, j*6+6+(k+1) % 6, j*6+6+k) for j in (0, 1) for k in range(6)]
    ob = _m(V_, F_, lambda P, m: mix(mix(c0, c1, ss(P[:, 1]-y, .05, h*1.05)+.22*m[:, 0]), '#d8f2fc', ss(nz3(P*np.array([2, .35, 2]), 3, 7), .28, .5)*.45), 'stone', bake=bake); bm = bmesh.new(); bm.from_mesh(ob.data); cc = Vector(B((W.x0+x, y+h/2, z))); [f.normal_flip() for f in bm.faces if f.normal.dot(f.calc_center_median()-cc) < 0]; bm.to_mesh(ob.data); bm.free()
    W.add([ell((x, y+h-.02, z), r*1.0, .13+.05*r, r*.82)], SNOW, 'stone', res=.55, bake=bake)
def co_(x, z, h=.62, c=OR):   # cọc cờ cam cắm trong tuyết
    W.cyl((x, 0, z), .016, h, '#7a5a4a', prof='trim', res=.3); W.add([extr([(0, 0), (.24, -.075), (0, -.15)], .012, (x+.012, h-.01, z))], c, 'trim', res=.4); W.add([ell((x, .0, z), .09, .05, .08)], SNOW, 'stone', res=.3); W.block(x, z, .06)
def dau_chan(pts, s=1.0, c='#a4c0e4'):   # dấu chân trên tuyết
    for k, (x, z) in enumerate(pts): W.mesh([(x+math.cos(PI2*i/8)*.075*s, max(.014, W.h(W.x0+x, z)+.012), z+math.sin(PI2*i/8)*.045*s) for i in range(8)], [tuple(range(8))], c, 'stone', flip_to=(0, 1, 0), bake=False)
# ── a · trạm băng đỏ, góc sưởi, cột đo gió
W.zone('a')
xetin(W, -2.75, -1.10, 'truot')
HX = 1.15; W.house(HX, -1.85, w=2.5, d=1.9, wh=1.55, rh=2.75, wall=('clapboard', '#dc5a48'), roof=('shingle', '#5a86a4'), ridge='#3c6a8c', oh=.32, base='#8ca4bc', trimcol=CR); W.door(HX-.62, -1.85, .72, 1.28, BL); W.window(HX+.55, .95, -1.85, .72, .66, frame=CR); W.mark('cuaso', HX+.55, .95, -1.772)
W.sign('Trạm Băng Biển', (HX, 1.78, -1.72), 1.45, .32, bg=NA, edge='#1f4468'); W.add([cyl((HX, 2.24, -1.86), (HX, 2.24, -1.79), .16, n=16)], CR, 'trim', res=.6); W.add([cyl((HX, 2.24, -1.86), (HX, 2.24, -1.775), .115, n=16)], '#8cd0ec', 'trim', res=.6)
W.box((HX-.62, .05, -1.56), (.95, .10, .52), '#c89a6c', 'wood', 'deck'); snowtop(W, HX+.55, .60, -1.80, .8, .14, .05)
for x, z, w, h in ((HX+1.42, -1.9, 1.0, .34), (HX-1.38, -2.5, .9, .30), (HX+.4, -1.62, 1.1, .12)): dun(W, x, z, w, h, .6)
# góc sưởi: lò sắt, ghế phủ chăn
SX = -.72; W.add([cyl((SX, .10, -1.72), (SX, .58, -1.72), .20, .19, n=18)], '#3a5a70', 'trim', res=.6); W.add([cyl((SX, .57, -1.72), (SX, .62, -1.72), .225, n=18), cyl((SX, .60, -1.72), (SX, 1.42, -1.72), .052, n=10), cyl((SX, 1.42, -1.72), (SX, 1.48, -1.72), .10, .04, n=10)]+[cap((SX+q*.13, 0, -1.72+e*.1), (SX+q*.13, .12, -1.72+e*.1), .022) for q in (-1, 1) for e in (-1, 1)], '#2c4458', 'trim', res=.42); W.add([box((SX, .33, -1.53), .10, .085, .012, .02)], '#ff9a3c', 'trim', res=.4); W.add([box((SX, .33, -1.525), .085, .07, .012, .02)], '#ffd45a', 'glow'); W.mark('lo', SX, .36, -1.45); W.mark('khoi', SX, 1.52, -1.72); W.block(SX, -1.72, .24); W.clear(-1.1, -.3, -2.1, -1.4)
W.add([cyl((SX+.02, .62, -1.72), (SX+.02, .74, -1.72), .085, .07, n=14)], YE, 'trim', res=.5); W.add([cap((SX+.09, .67, -1.72), (SX+.17, .74, -1.72), .016)], YE, 'trim', res=.3)
W.add([ell((SX, .015, -1.70), .52, .02, .40)], '#c8b8a0', 'stone', res=.5)
# giá lõi băng, thùng, xe trượt tuyết, cột gió, cờ
W.mark('gia', 3.65, .0, -.62); W.clear(2.9, 4.4, -1.2, -.1)
GX = 5.05; W.add([box((GX+q*.62, .55, -1.75), .035, .55, .035, .01) for q in (-1, 1)]+[box((GX, y, -1.75), .66, .03, .14, .01) for y in (.30, .66, 1.02)], '#c8925c', 'wood', res=.4); [W.add([cap((GX-.5, y+.10, -1.72), (GX+.5, y+.10, -1.72), .062)], lambda P, n: mix(mix('#4a9ccc', '#c8ecfa', ss(np.sin(P[:, 0]*19), -.6, .6)), '#ffffff', ss(n[:, 1], .3, .9)*.6), 'trim', res=.5) for y in (.33, .69, 1.05)]; W.block(GX, -1.75, .7, .18); W.sign('Lõi băng', (GX, 1.38, -1.72), .8, .24, bg=TE, edge='#2f6664')
W.crate(2.85, -2.35, .46, col='#e0b078'); W.crate(3.35, -2.5, .40, col=BL, yaw=14); W.barrel(4.05, -2.45, .22, .54, col=BL); snowtop(W, 4.05, .55, -2.45, .4, .4, .06); snowtop(W, 2.85, .46, -2.35, .44, .44, .06)
MX = 2.95; W.cyl((MX, 0, -3.3), .035, 2.75, '#e4edf4', prof='trim', res=.4); W.add([cap((MX-.3, 2.75, -3.3), (MX+.3, 2.75, -3.3), .018), ball((MX-.32, 2.75, -3.3), .08), ball((MX+.32, 2.75, -3.3), .08), ball((MX, 2.78, -3.02), .08)], RE, 'trim', res=.4); W.add([box((MX, 1.9, -3.28), .15, .18, .08, .02)], CR, 'trim', res=.4); W.bunting((HX+1.3, 1.75, -1.7), (MX, 2.4, -3.25), 6, .18)
# xe máy tuyết màu xanh ngọc
QX = -5.35; W.add([box((QX, .34, -1.25), .52, .13, .22, .08), ell((QX+.36, .46, -1.25), .28, .17, .21)], TE, 'trim', res=.5); W.add([box((QX-.24, .53, -1.25), .32, .07, .15, .05)], '#3a4a60', 'trim', res=.45); W.add([box((QX-.08, .13, -1.25), .56, .11, .17, .08)], '#33465c', 'trim', res=.45); W.add([cap((QX+.30, .60, -1.25), (QX+.18, .82, -1.25), .022), cap((QX+.18, .82, -1.45), (QX+.18, .82, -1.05), .022)], '#33465c', 'trim', res=.3); W.add([cap((QX+.38, .05, -1.25+q*.2), (QX+.98, .05, -1.25+q*.2), .032) for q in (-1, 1)]+[cap((QX+.98, .05, -1.25+q*.2), (QX+1.10, .16, -1.25+q*.2), .030) for q in (-1, 1)]+[cap((QX+.62, .06, -1.25+q*.2), (QX+.45, .34, -1.25+q*.14), .02) for q in (-1, 1)], YE, 'trim', res=.32); W.mesh([(QX+.52, .58, -1.42), (QX+.52, .58, -1.08), (QX+.34, .86, -1.12), (QX+.34, .86, -1.38)], [(0, 1, 2, 3)], '#a8dcf0', 'trim', flip_to=(1, .5, 0)); W.block(QX+.1, -1.25, .85, .32)
for x, z, w, h, d in ((-4.3, -2.6, 2.0, .5, .9), (-6.6, -2.4, 2.4, .7, 1.1), (6.4, -2.7, 2.2, .55, .9), (4.6, -3.6, 2.6, .5, .9), (-1.0, -3.9, 2.4, .35, .8)): dun(W, x, z, w, h, d)
go(-3.3, -4.9, 2.6, .55, 7, 0, False); go(5.9, -5.0, 2.4, .6, 6, 0, False); nuibang(W, -7.0, -6.6, 1.0, y=-.1)
dau_chan([(-1.5+.32*k, .98+.10*(k % 2)) for k in range(16)]); [co_(x, -.95 if x < 0 else -1.0) for x in (-6.7, 6.25)]
nuibang(W, 5.0, -17, 2.0, y=SEA-.2); nuibang(W, -10.5, -19, 2.6, y=SEA-.2); GA = bang(-4.0, -20, 6.4, 3.2, .3); go(-6.2, -21.0, 1.8, .7, 5, GA-.05); W.mark('xaA', -4.0, GA, -20)
[bang(x, z, w, d, .15) for x, z, w, d in ((-8.6, -11, 2.6, 1.0), (1.5, -13, 2.2, .8), (4.8, -10.4, 1.8, .7), (-1.6, -15.5, 1.6, .6), (8, -14, 2.4, .9))]
# ── b · mép băng: hàng cờ, chòi ngắm vàng, mặt biển thẫm
W.zone('b')
W.room(-3.55, -1.75, w=2.1, d=1.35, h=1.75, wall=('clapboard', '#f6bc4c'), floor=('deck', '#ffffff'), roof=('shingle', '#5a86a4'), rtype='shed', back_window=[(0, 1.08, 1.35, .62)], side=.55, posts=CR, beam=CR, oh=.25); W.sign('Chòi Ngắm Xa', (-3.55, 1.62, -1.34), 1.3, .27, bg=TE, edge='#2f6664')
W.shelf(-4.2, -2.85, .5, .8, .24, 2, fill='books', col='#c89a62'); W.add([cap((-3.1+math.cos(a)*.18, .1, -2.35+math.sin(a)*.16), (-3.1, .82, -2.35), .018) for a in (.5, 2.6, 4.7)], '#7a5a4a', 'wood', res=.4); W.add([cyl((-3.32, .84, -2.35), (-2.92, .96, -2.35), .05, .072, n=12)], BL, 'trim', res=.5); W.add([cyl((-2.95, .951, -2.35), (-2.90, .967, -2.35), .08, n=12)], YE, 'trim', res=.5)
for k, x in enumerate((-1.95, -.75, .45, 1.65, 2.85, 4.05)): co_(x, -1.72, .66, (OR, RE)[k % 2])
W.add([tube([(-1.95+1.2*k+.6*q, .40-.07*(q == 1), -1.72) for k in range(5) for q in (0, 1)]+[(4.05, .40, -1.72)], .010)], '#ffd85a', 'trim', res=.3)
W.sign('Đứng sau\nhàng cờ nhé!', (4.75, .78, -1.45), 1.05, .50, bg='#fff4dc', fg='#c8483a', edge='#f08a3c', post=True)
W.table(2.25, -.98, 1.15, .50, .50, id='ban', col='#e0b078', leg=BL); W.box((2.25, .508, -.98), (1.0, .014, .42), '#4a88a6', 'trim')
W.crate(5.7, -2.3, .5, col='#e0b078'); W.crate(5.75, -2.32, .36, y=.46, col=RE, yaw=12); snowtop(W, 5.75, .80, -2.32, .34, .34, .05)
for x, z, w, h, d in ((-5.6, -2.2, 2.2, .6, 1.0), (6.7, -1.9, 2.0, .5, .9), (.6, -2.45, 2.4, .13, .5), (3.6, -2.5, 2.0, .16, .5), (-1.3, -2.5, 1.6, .13, .5)): dun(W, x, z, w, h, d)
go(-1.9, -3.1, 1.6, .34, 5, 0, False); go(4.9, -3.2, 1.8, .42, 5, 0, False); dau_chan([(-.9+.34*k, .95+.09*(k % 2)) for k in range(14)])
[bang(x, z, w, d, h) for x, z, w, d, h in ((-3.4, -5.6, 2.0, .9, .16), (.2, -6.3, 2.4, .9, .16), (3.6, -5.5, 1.7, .7, .14), (6.4, -8.2, 2.6, 1.2, .18), (-6.5, -9.2, 3.0, 1.3, .2), (2.1, -9.8, 1.8, .7, .14), (-1.6, -11.5, 1.5, .6, .14))]
G1 = bang(-3.1, -20.5, 6.6, 3.4, .30, 15); G2 = bang(5.4, -20.5, 5.6, 3.2, .30, 15); G3 = bang(6.7, -16.4, 3.0, 1.5, .22); go(-5.2, -21.6, 2.4, .9, 6, G1-.05); go(7.0, -21.7, 2.2, .8, 5, G2-.05); W.mark('xaB', -3.1, G1, -20.5); W.mark('xaB2', 5.4, G2, -20.5); W.mark('hai', 6.7, G3, -16.4)
W.add([ell((5.9, G3-.012, -16.2), .34, .02, .22)], '#1f5478', 'stone', res=.5, bake=False)   # lỗ băng cạnh hải cẩu
nuibang(W, -9.0, -27, 3.4, y=SEA-.3); nuibang(W, 2.2, -33, 4.4, y=SEA-.3); nuibang(W, 13.5, -29, 3.0, y=SEA-.3)
# ── c · sân khấu băng: vách sông băng xanh thẫm, bục băng, đèn trong khối băng
W.zone('c')
for k, t in enumerate(np.linspace(-1, 1, 15)):
    x = t*4.9; z = -4.35+1.15*t*t; h = 1.55+.36*math.sin(k*2.3)+.40*abs(t); ngon(x, z, h, .47, yaw=.2*k, c0='#1f6290', c1='#5ca8d0')
for k, t in enumerate(np.linspace(-1, 1, 10)): ngon(t*5.4+.2, -5.15+.9*t*t, 2.05+.32*math.sin(k*1.7+1), .62, yaw=.3*k, c0='#2f78a8', c1='#9cd4ec')
W.mesh([(math.cos(t)*2.75, .30, -1.70+math.sin(t)*1.02) for t in np.linspace(0, PI2, 25)[:-1]], [tuple(range(24))], lambda P, n: mix('#dcecfa', '#ffffff', ss(nz3(P*np.array([1, 0, 2]), 2, 4), -.3, .3)), 'stone', flip_to=(0, 1, 0))
for k in range(22): t = PI2*(k+.5)/22; c, s = math.cos(t), math.sin(t); W.add([box((c*2.72, .15, -1.70+s*.99), .36, .15, .15, .035, (0, -math.degrees(math.atan2(s*.99, c*2.72))+90, 0))], lambda P, n: mix(mix('#3f8fc0', '#a8dcf2', ss(P[:, 1]+n[:, 2]*.06, .02, .28)), '#ffffff', ss(n[:, 1], .4, .9)*.75), 'stone', res=.4)
W.block(0, -1.70, 2.72, .95); W.deck(-2.6, 2.6, -2.5, -.9, .30); W.mark('be', 0, .30, -1.70)
for x, z, c in ((-3.25, -1.55, '#ffb84c'), (3.3, -1.6, '#ff8a6c'), (-4.35, -2.35, '#8cf0d8'), (4.4, -2.45, '#ffd45a')):   # đèn trong khối băng
    W.add([box((x, .26, z), .20, .26, .18, .05)], lambda P, n: mix('#5ab0dc', '#dcf6ff', ss(P[:, 1]+n[:, 2]*.12, .05, .5)), 'trim', res=.5); W.add([ell((x, .27, z+.17), .10, .13, .03)], c, 'trim', res=.4); W.add([ell((x, .27, z+.178), .105, .135, .03)], mix(c, '#fff6d0', .4)[0].tolist() if False else '#ffe69a', 'glow'); W.add([ell((x, .52, z), .21, .06, .19)], SNOW, 'stone', res=.4); W.block(x, z, .24)
W.mark('nhom', -2.95, 0, -.42); W.sign('Soi sợi lông gấu', (4.2, .86, -.98), 1.35, .32, bg=RE, edge='#9c2f2c', post=True)
W.add([extr([(-.85, 0), (.85, 0), (.12, 1.05), (-.12, 1.05)], 1.3)], lambda P, n: mix('#f0913c', '#ffd89c', ss(np.abs(n[:, 0])*.2+n[:, 1]*.6, .2, .7)*.6), 'trim', at=(-5.6, 0, -2.0), yaw=28, res=.5); W.add([extr([(-.32, .01), (.32, .01), (0, .82)], .03)], '#6a4a5a', 'trim', at=(-5.6+math.sin(.489)*.66, 0, -2.0+math.cos(.489)*.66), yaw=28, res=.4); W.block(-5.6, -2.0, .8, .7)
W.crate(5.5, -1.55, .46, col='#e0b078'); W.add([cap((5.35, .5, -1.5), (5.95, .5, -1.62), .055), cap((5.35, .5, -1.66), (5.9, .5, -1.78), .055)], '#9cd8f0', 'trim', res=.4); W.barrel(6.2, -1.7, .24, .56, col=BL)
for x, z, w, h, d in ((-4.6, -1.2, 1.2, .22, .5), (6.9, -2.4, 2.4, .7, 1.0), (-6.9, -2.9, 2.2, .7, 1.0), (4.5, -3.0, 1.4, .3, .6), (-3.6, -3.0, 1.5, .3, .6), (2.9, -.72, .8, .10, .3)): dun(W, x, z, w, h, d)
dau_chan([(-1.6+.33*k, .96+.09*(k % 2)) for k in range(12)]); [co_(x, -1.0) for x in (-6.4, 7.2)]
# ── chung: khối tuyết rìa trước, núi băng xa, cực quang
W.zone('all', 0)
for x in np.arange(-24, 25, 3.1): X = float(x)+rr.uniform(-.8, .8); W.add([ell((X, -.10, 2.05+rr.uniform(-.1, .25)), rr.uniform(.8, 1.4), rr.uniform(.18, .27), .42)], SNOW, 'stone', res=.55)
for x in (-6.4, 6.55): go(x, -3.0, 1.8, .6, 5, 0, False)
def dai(y0, y1, x0, x1, z, a, f, c, ph=0, n=110):   # một dải cực quang: chân sáng, ngọn tan dần vào nền trời
    V_, F_, lv = [], [], (0, .04, .16, .38, .66, 1)
    for i in range(n+1):
        u = i/n; x = x0+(x1-x0)*u; b = y0+a*math.sin(u*f+ph)+a*.4*math.sin(u*f*2.3+ph*2); H = (y1-y0)*(.86+.12*math.sin(u*8+ph)+.05*math.sin(u*57+ph)+.05*math.sin(u*131))*min(1, 5*u, 5*(1-u))**.8
        for q in lv: V_.append((x+6*math.sin(u*f*.7+q), b+H*q, z+5*math.sin(u*f+ph)))
    m = len(lv); F_ = [(i*m+j, i*m+m+j, i*m+m+j+1, i*m+j+1) for i in range(n) for j in range(m-1)]; C = [hexrgb(k) for k in c]
    ob = _m(V_, F_, '#ffffff', 'glow', flip_to=(0, 0, 1), bake=False, smooth_=True); at = ob.data.color_attributes; q = np.array([v for _ in range(n+1) for v in range(m)]); L = at[0]; dom = L.domain; vi = np.zeros(len(ob.data.loops), int); ob.data.loops.foreach_get('vertex_index', vi); idx = vi if dom == 'CORNER' else np.arange(len(q)); col = np.ones((len(idx), 4)); col[:, :3] = np.array(C)[q[idx]]; old = np.zeros(len(idx)*4); L.data.foreach_get('color', old); L.data.foreach_set('color', (col**1.0).ravel())
S0, S1, S2 = '#33589c', '#2c4c94', '#26428a'
W.zone('a')
dai(9, 31, -52, 50, -74, 3.0, 7.5, (S0, '#8cf4bc', '#5cdca8', '#3f98a8', '#3a62a4', S2), .4); dai(17, 40, -34, 70, -82, 2.8, 6.2, (S1, '#7cf0c8', '#58c8b8', '#6a78c8', '#4a50a0', S2), 2.0)
W.mountains('alps', col=['#6c9cd0', '#a4c8e8', '#f8fbff'], amp=.30)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
