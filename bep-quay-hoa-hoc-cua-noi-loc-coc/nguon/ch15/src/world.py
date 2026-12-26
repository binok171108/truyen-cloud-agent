import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
def GR(x, z, y):   # biển phẳng hai bên; đồi suối ở giữa dâng cao dần về phía sau
    k = float(ss(9.6-abs(x), 0, 3.0)); return y*.35*k + k*(.95*float(ss(-z, 2.6, 5.0))+1.15*float(ss(-z, 5.2, 9.5))+1.2*float(ss(-z, 10, 18)))
W = World('/home/user/book/ch15', zones=dict(a=-12.5, b=0, c=12.5), theme='coast', seed=15, path='sand', theme_over=dict(beach=1), ground=GR); W_init(W)
CR, BL, TE, CO, YE, LE, AQ = '#fffaf0', '#3c80a6', '#458a88', '#f0826c', '#f8c84c', '#ffdf5a', '#d0ecf0'
W.zone('all', 0); W.water(-60, -7.2, -86, -5.2, y=-.16, shore=1.5); W.water(8.2, 60, -86, -4.6, y=-.16, shore=1.5)
def duu(x, z, r=.95, y=1.75, h=.34, c0=CO, c1=CR, n=12, tilt=0, y0=0):   # dù sọc cắm trên cát
    W.add([cap((x, y0, z), (x, y+h, z), .026)], CR, res=.3); T = math.radians(tilt)
    def p(a, q, b): px, py, pz = r*q*math.cos(a), y+h*b, r*q*math.sin(a); return (x+px*math.cos(T)+(py-y)*math.sin(T)*0, py-px*math.sin(T), z+pz)
    for k in range(n):
        a, b = 2*math.pi*k/n, 2*math.pi*(k+1)/n; W.mesh([p(a, 1, 0), p(b, 1, 0), p(b, .55, .68), p(a, .55, .68), (x, y+h, z), p(a, 1.01, -.24), p(b, 1.01, -.24)], [(0, 1, 2, 3), (3, 2, 4), (5, 6, 1, 0)], c0 if k % 2 else c1, 'trim', flip_to=(0, 1, .4), bake=False)
        W.mesh([p(a, 1, -.02), p(b, 1, -.02), (x, y+h*.9, z)], [(0, 1, 2)], c0 if k % 2 else c1, 'trim', flip_to=(0, -1, 0), bake=False)
def ghe(x, z, yaw, c):   # ghế nằm bãi biển
    W.add([box((s*.24, .24, .0), .022, .022, .55, .008) for s in (-1, 1)]+[box((s*.24, .12, e*.45), .022, .12, .022, .006) for s in (-1, 1) for e in (-1, 1)], '#e2b480', 'wood', at=(x, 0, z), yaw=yaw, res=.4)
    for k in range(5): W.add([box((0, .285, .46-.16*k), .23, .03, .078, .02)], (c, CR)[k % 2], 'trim', at=(x, 0, z), yaw=yaw, res=.4)
    for k in range(3): W.add([box((0, .33+.11*k, -.36-.075*k), .23, .062, .03, .02, (-34, 0, 0))], (CR, c)[k % 2], 'trim', at=(x, 0, z), yaw=yaw, res=.4)
    W.block(x, z, .42, .42)
def van(x, z, h, c, c2, yaw=0, lean=0): W.add([ell((0, h/2, 0), .17, h/2, .03, (0, 0, lean))], lambda P, n, X=W.x0+x: np.where((np.abs(P[:, 0]-x) < .035)[:, None], hexrgb(c2), hexrgb(c)), 'trim', at=(x, 0, z), yaw=yaw, res=.7); W.block(x, z, .16, .08)
def chanhlat(c, r, d=.06, c0=LE, y3=0):   # lát chanh dựng đứng, mặt về phía bé: vỏ, cùi trắng, chín múi
    x, y, z = c; W.add([cyl((x, y, z-d), (x, y, z), r, n=32)], c0, 'trim', res=1.0); W.add([cyl((x, y, z), (x, y, z+.012), r*.90, n=32)], '#fffbe4', 'trim', res=1.0)
    for k in range(9):
        a = 2*math.pi*(k+.5)/9+y3; q = [(x+r*e*math.cos(a+t), y+r*e*math.sin(a+t), z+.018) for e, t in ((.14, 0), (.70, -.27), (.80, -.19), (.83, 0), (.80, .19), (.70, .27))]; W.mesh(q, [(0, 1, 2, 3, 4, 5)], ('#ffe680', '#ffd94e')[k % 2], 'trim', flip_to=(0, 0, 1), bake=False)
def chanh(x, y, z, n=9, c=(LE, '#ffd040'), r=.06, R=.17):   # đống chanh vàng
    for k in range(n): q = math.sqrt((k+.3)/n); W.add([ell((x+math.cos(k*2.4)*R*q, y+.05+.06*(1-q), z+math.sin(k*2.4)*R*q*.8), r*1.2, r, r, (0, k*50, 14))], c[k % 2], res=.36)
def coc(x, y, z, c, s=1.0): W.add([cyl((x, y, z), (x, y+.17*s, z), .045*s, .06*s)], c, res=.45); W.add([cap((x+.01, y+.05, z), (x+.05*s, y+.27*s, z), .008*s)], CO, res=.25); W.add([cyl((x-.045*s, y+.18*s, z+.02), (x-.045*s, y+.18*s, z+.035), .042*s)], LE, res=.4)
# ── a · quầy nước chanh cô Sủi
W.zone('a')
W.paving(-7.6, 7.0, -4.4, 2.7, 'sand', '#fff0cc', .008)
W.room(-.75, -.55, w=4.1, d=2.2, h=2.05, wall=('clapboard', AQ), floor=('deck', '#ffffff'), roof=('planks', '#ffe08a'), rtype='flat', oh=.12, back_window=[(-1.2, 1.38, .82, .72), (.95, 1.38, .82, .72)], side=.5, posts=CR, beam=YE); ZB = -2.75+.04
W.awning(-.75, 2.2, -.42, 4.3, .62, YE, CR, drop=.24, n=13)
chanhlat((-.75, 2.80, -.62), .46, .10); W.add([box((-.75, 2.33, -.68), .62, .05, .10, .02)], '#4a94b0', 'trim', res=.4); W.sign('Quầy nước chanh cô Sủi', (-.75, 2.42, .16), 2.25, .30, bg='#3f8ca8', edge='#2f6c88')
YC = counter(W, -.2, -2.44, w=1.75, h=.72, col='#5fa8bc', doors=4, d=.44); tilewall(W, -.2, .92, ZB, 1.8, .26, '#ffffff', '#ffe28a')
for x, c, c2 in ((-.82, '#ffe27a', '#f0c45c'), (-.52, '#f8b0a0', '#e87a64')):   # bình pha nước có vòi
    W.add([cyl((x, YC+.05, -2.46), (x, YC+.33, -2.46), .105, .105)], c, res=.7); W.add([cyl((x, YC, -2.46), (x, YC+.05, -2.46), .12), cyl((x, YC+.33, -2.46), (x, YC+.37, -2.46), .115), ball((x, YC+.39, -2.46), .025)], CR, res=.6); W.add([cap((x, YC+.09, -2.36), (x, YC+.09, -2.31), .016)], c2, res=.3)
jars(W, -.28, YC, -2.52, cols=(LE, '#a8d868', '#f8b0a0')); coc(.28, YC, -2.42, '#ffe88a'); coc(.44, YC, -2.42, '#c8ecf4')
fridge(W, 1.0, -2.42, '#f8b4a4', h=1.5, w=.62, d=.5) if False else None
W.shelf(1.02, -2.56, .62, .98, .28, 2, fill='jars', col='#e8c898'); W.shelf(-2.42, -2.56, .62, 1.0, .28, 3, fill='pots', col='#e8c898'); W.curtain(-1.95, 1.38, ZB, .82, .74, CO); W.curtain(.2, 1.38, ZB, .82, .74, CO)
W.picture(-.86, 1.72, ZB, .44, .34, 'fruit'); W.clock(-.36, 1.72, ZB, .13, CO); W.wallshelf(-.6, 1.24, ZB, .72, 'jars'); lifering(W, 1.13, 1.25, -1.85, .18, '#e8604c', 90)
lampL(W, -1.7, 1.72, -1.3, CO, .3); lampL(W, .2, 1.72, -1.3, CO, .3); W.bunting((-2.72, 1.9, -.5), (1.22, 1.9, -.5), 12, .14)
W.table(-.55, -1.28, 2.1, .72, .54, col='#f0cfa0', leg='#4a94b0', id='ban'); rug2(W, -.75, -.74, 2.8, .38, '#f8c84c', '#fff2dc', '#4a94a8')
wbasket(W, -2.42, -.98, .19, .22); chanh(-2.42, .20, -.98, 9); stool(W, .85, -1.78, CO, .34)
# bên phải: Kính Mờ, dù, ghế nằm, ván lướt sóng
W.mark('gia', 2.45, .008, -.78); W.clear(1.9, 3.0, -1.2, -.3)
duu(4.75, -1.75, 1.05, 1.62, .36, '#4a9cc0', CR); ghe(4.15, -1.5, 12, CO); ghe(5.4, -1.5, -12, YE); W.block(4.75, -1.75, .08)
W.add([box((4.77, .17, -1.05), .17, .13, .12, .02)], '#4a94b0', 'trim', res=.5); W.add([box((4.77, .32, -1.05), .18, .025, .13, .015)], CR, 'trim', res=.5); coc(4.72, .345, -1.05, '#ffe88a', .9); W.block(4.77, -1.05, .2, .14)   # thùng đá
for i, (c, c2) in enumerate(((TE, CR), (YE, CO), (CO, CR))): van(6.15+.42*i, -2.2-.08*i, 1.55-.1*(i % 2), c, c2, 0, 0)
W.add([ball((3.42, .17, -1.35), .17)], lambda P, n: np.array([hexrgb(q) for q in ('#e8604c', '#fffaf0', '#4a9cc0', '#fffaf0', '#f8c84c', '#fffaf0')])[(np.floor((np.arctan2(P[:, 1]-.17, P[:, 0]-3.42)/math.pi+1)*3).astype(int)) % 6], res=.9); W.block(3.42, -1.35, .16)
pt(W, 1.72, -.72, .18, .3, '#3f86a4', fl='#f27a90')
# bên trái: chanh trồng chậu, lâu đài cát, thuyền
lemon(W, -3.35, -.95, 1.05, '#4a88a6'); lemon(W, -4.15, -1.9, 1.15, '#e08a64')
SANDC = lambda P, n: mix('#d8b074', '#fff0c4', ss(n[:, 1]*.6+n[:, 2]*.45+nz3(P, 9)*.3, -.3, .9))
W.add([cyl((-5.2+a, 0, -1.25+b), (-5.2+a, h, -1.25+b), r*1.15, r) for a, b, h, r in ((-.32, .1, .34, .12), (.32, .1, .34, .12), (0, -.1, .52, .15))]+[box((0-5.2, .12, -1.18), .32, .13, .10, .02)], SANDC, 'stone', res=.55); [W.add([cyl((-5.2+a, h, -1.25+b), (-5.2+a, h+.2, -1.25+b), r*1.1, .008)], CO, res=.5) for a, b, h, r in ((-.32, .1, .34, .12), (.32, .1, .34, .12), (0, -.1, .52, .15))]; W.block(-5.2, -1.2, .5, .28)
W.add([cyl((-4.42, 0, -.82), (-4.42, .17, -.82), .075, .10)], '#4a94b0', res=.5); W.add([cap((-4.62, .02, -.72), (-4.5, .3, -.95), .014), ell((-4.64, .03, -.70), .05, .02, .06)], CO, res=.4)
duu(-6.4, -1.95, 1.0, 1.6, .36, CO, CR); ghe(-6.35, -1.35, 24, '#5aa8c8'); W.block(-6.4, -1.95, .08)
for x, z, c in ((3.3, -.45, '#f6b0a0'), (3.95, -.6, '#fff0dc'), (-3.9, -.5, '#f8d0b8'), (-6.9, -.6, '#fff0dc')): W.add([ell((x, .02, z), .055, .028, .045)], c, res=.35)
W.add([extr(star(.09, .045, 5), .025, (6.0, .025, -.75), (-90, 0, 0))], '#f2906c', res=.4)
palm(W, 3.55, -3.6, 1.1); palm(W, -3.6, -3.7, 1.1); palm(W, -7.4, -3.0, 1.0); palm(W, 6.9, -3.6, 1.0)
sailship(W, -5.4, -15, -.2, 1.0, '#7a5a58', '#fff6e2', 12); fishboat(W, 4.0, -8.2, -.2, 2.4, '#e07a5c', '#3f86b8', -10); basketboat(W, 5.3, -6.4, -.2, .5); buoy(W, 2.5, -6.2, -.18, .75); fishboat(W, -4.5, -9.5, -.2, 2.3, '#4aa08c', '#f2b43c', 8)
for x, y, c, c2 in ((-4.6, 3.35, CO, YE), (3.9, 3.2, '#4a9cc0', CR), (5.9, 3.0, YE, CO)):   # diều
    W.mesh([(x, y+.42, -6), (x+.30, y+.08, -6), (x, y-.42, -6), (x-.30, y+.08, -6)], [(0, 1, 2), (0, 2, 3)], c, 'trim', flip_to=(0, 0, 1), bake=False); W.mesh([(x, y+.42, -5.98), (x+.30, y+.08, -5.98), (x, y+.08, -5.98)], [(0, 1, 2)], c2, 'trim', flip_to=(0, 0, 1), bake=False); W.mesh([(x, y+.08, -5.98), (x, y-.42, -5.98), (x-.30, y+.08, -5.98)], [(0, 1, 2)], c2, 'trim', flip_to=(0, 0, 1), bake=False)
    [W.mesh([(x+.10*math.sin(k*1.4), y-.56-.16*k, -6), (x+.10*math.sin(k*1.4)+.06, y-.60-.16*k, -6), (x+.10*math.sin(k*1.4)-.06, y-.62-.16*k, -6)], [(0, 1, 2)], (c2, c)[k % 2], 'trim', flip_to=(0, 0, 1), bake=False) for k in range(4)]
# ── b · suối sủi bọt trong đá, thềm khoáng bậc thang trên đồi cỏ
W.zone('b')
TR = lambda P, n: mix(mix('#c89a5c', '#f6e2b8', ss(n[:, 1]*.7+n[:, 2]*.3+nz3(P, 5, 3)*.5, -.4, .7)), '#e0a050', ss(nz3(P*np.array([1, 3, 1]), 4, 9), .15, .5)*.45)   # đá khoáng ngả vàng nâu
WA = lambda P, n: mix('#4cb4cc', '#a8ecec', ss(nz3(P*np.array([1, 0, 1.6]), 3.2, 5), -.4, .6))
def be(x, z, y, r, kz=.62, h=.3, lip=True):   # một bậc thềm: thành đá phồng, miệng gợn, nước xanh bên trong
    n = 30; q = [(1.10, -.04), (1.13, h*.45), (1.04, h*.92), (.97, h+.03), (.90, h+.0), (.87, h-.07)]; wob = lambda a: 1+.055*math.sin(a*3+x*2)+.035*math.sin(a*7+z)
    V_ = [(x+r*k*wob(2*math.pi*i/n)*math.cos(2*math.pi*i/n), y+t, z+r*kz*k*wob(2*math.pi*i/n)*math.sin(2*math.pi*i/n)) for k, t in q for i in range(n)]; F_ = [(j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n, j*n+(i+1) % n) for j in range(len(q)-1) for i in range(n)]
    W.mesh(V_, F_, TR, 'stone', smooth_=True); m = 5; V2 = [(x, y+h-.05, z)]+[(x+r*.9*k/m*wob(2*math.pi*i/n)*math.cos(2*math.pi*i/n), y+h-.05, z+r*.9*kz*k/m*wob(2*math.pi*i/n)*math.sin(2*math.pi*i/n)) for k in range(1, m+1) for i in range(n)]
    W.mesh(V2, [(0, 1+(i+1) % n, 1+i) for i in range(n)]+[(1+j*n+i, 1+j*n+(i+1) % n, 1+(j+1)*n+(i+1) % n, 1+(j+1)*n+i) for j in range(m-1) for i in range(n)], WA, 'trim', flip_to=(0, 1, 0), bake=False, smooth_=True); W.clear(x-r*1.1, x+r*1.1, z-r*kz*1.1, z+r*kz*1.1)
def thac(x, z, y0, y1, w, dz=.12):   # dải nước chảy tràn xuống bậc dưới
    m = 6; V_ = []
    for j in range(m+1): t = j/m; V_ += [(x-w/2*(1+.15*t), y1+(y0-y1)*t, z+dz*math.sqrt(t)), (x+w/2*(1+.15*t), y1+(y0-y1)*t, z+dz*math.sqrt(t))]
    W.mesh(V_, [(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(m)], lambda P, n: mix('#7cccdc', '#f4feff', ss(np.sin(P[:, 0]*42+P[:, 1]*3), -.2, .9)), 'trim', flip_to=(0, .1, 1), bake=False, smooth_=True); dots(W, [(x+w*.5*math.cos(k*1.9), y0+.02, z+dz+.03+.03*math.sin(k)) for k in range(6)], .035, '#ffffff')
be(-2.55, -1.42, .0, .86, .66, .24); be(-3.75, -2.75, .28, .95, .6, .46); be(-1.75, -3.05, .42, 1.0, .58, .50); be(-3.0, -4.25, 1.02, 1.1, .56, .5); be(-.6, -4.6, 1.15, .95, .56, .48); be(-1.9, -5.7, 1.65, 1.15, .52, .5)
thac(-3.55, -2.10, .22, .70, .42, .16); thac(-2.0, -2.42, .22, .88, .5, .3); thac(-3.4, -3.58, .70, 1.48, .42, .2); thac(-2.4, -3.62, .88, 1.48, .42, .1); thac(-.95, -4.0, .9, 1.58, .42, .16); thac(-2.2, -5.05, 1.48, 2.1, .5, .2); thac(-1.25, -5.1, 1.6, 2.1, .4, .1)
W.block(-2.55, -1.42, .95, .62); W.block(-2.7, -3.0, 2.1, .9); W.mark('suoi', -2.55, .2, -1.42)
for x, z, r_, c in ((-3.62, -1.35, .24, '#ecd8b4'), (-1.42, -1.62, .22, '#ecd8b4'), (-3.55, -.98, .13, '#dcd8cc'), (-1.5, -1.12, .13, '#dcd8cc'), (-4.95, -2.6, .42, '#ecd8b4'), (-.35, -3.0, .36, '#ecd8b4'), (-4.6, -4.2, .5, '#dcd8cc'), (.5, -5.0, .45, '#ecd8b4'), (-3.6, -5.7, .5, '#dcd8cc'), (-.4, -6.2, .55, '#ecd8b4')): W.rock(x, z, r_, c)
W.fence(-3.0, -.52, -1.2, -.52, 'rope'); W.sign('Hỏi người trông suối', (-3.75, .80, -.62), 1.25, .28, post=True, bg='#3f8c84', edge='#2f6c66')
W.paving(-4.1, 3.9, -.44, -.06, 'deck', '#ffffff', .02)
W.room(1.75, -.85, w=2.9, d=1.75, h=1.92, wall=('planks', '#e4f2e0'), floor=('deck', '#ffffff'), roof=('shingle', '#5a9cb0'), rtype='gable', rh=2.55, back_window=[(-.55, 1.32, .72, .66)], side=.55, posts='#d8a468', beam='#4a94b0', ridge='#3c7c94'); ZN = -2.6+.04
W.sign('Suối sủi bọt', (1.75, 2.10, -.42), 1.5, .30, bg='#3f8ca8', edge='#2f6c88')
W.table(1.55, -1.12, 1.8, .64, .54, col='#f0cfa0', leg='#4a94b0', id='banthu'); W.sign('Nước thường', (1.10, .43, -.775), .56, .15, bg='#5a9cb4', edge='#3c7c98'); W.sign('Nước có ga', (2.0, .43, -.775), .56, .15, bg=CO, edge='#b85a4c')
W.shelf(2.72, -2.42, .66, 1.25, .28, 3, fill='mix', col='#d8a468'); W.curtain(1.2, 1.32, ZN, .72, .68, YE); W.picture(1.98, 1.5, ZN, .46, .36, 'hill'); potrail(W, .5, .88, 1.72, ZN, 'ls'); W.clock(1.98, 1.12, ZN, .11, TE); lampL(W, 1.75, 1.62, -1.7, CO, .28); cone_hat(W, 2.3, 1.72, ZN+.02, .15)
[W.add([ell((x, .09, -.66), .055, .09, .10), ell((x, .05, -.58), .05, .045, .08), cyl((x, .1, -.68), (x, .3, -.68), .055, .065)], '#f8c84c', res=.45) for x in (3.42, 3.56)]   # ủng
brl(W, 3.75, -1.35, .22, .46, '#5a9cb4'); W.crate(3.72, -2.0, .4, col='#f2b84c'); logs(W, 4.75, -1.65, .9, 3); W.block(4.75, -1.65, .5, .25)
W.lamp(4.05, -.55, 1.55, BL); W.bench(5.6, -1.35, 1.15, '#4a90b0')
for x, z, s, f in ((-5.6, -1.6, .42, '#f29eb6'), (-6.6, -2.4, .5, '#ffd85a'), (6.7, -2.2, .48, '#f29eb6'), (-5.2, -3.6, .45, None), (4.6, -3.2, .5, None), (.3, -3.9, .36, '#ffd85a')): shr(W, x, z, s, fl=f)
for x, z, s, k in ((-6.4, -4.6, 1.1, 'round'), (3.9, -4.6, 1.1, 'round'), (6.0, -4.4, 1.0, 'birch'), (-5.4, -7.6, 1.2, 'pine'), (1.9, -7.4, 1.2, 'pine'), (-.2, -8.9, 1.2, 'pine'), (-3.4, -9.0, 1.25, 'pine'), (4.4, -8.0, 1.2, 'pine')): W.tree(x, z, s, k)
reeds(W, -4.9, -1.35, 7, .5); reeds(W, -.95, -1.95, 6, .42)
# ── c · tiệc nước chanh khổng lồ trên bãi biển
W.zone('c'); W.paving(-7.4, 7.0, -4.0, 2.7, 'sand', '#fff0cc', .008)
for i in range(12):   # khăn trải ô vuông khổng lồ
    for j in range(5): x0, z0 = -3.24+.54*i, -.12-.54*j; W.mesh([(x0, .026, z0), (x0+.54, .026, z0), (x0+.54, .026, z0-.54), (x0, .026, z0-.54)], [(0, 1, 2, 3)], ('#fff8ea', '#8cc8dc')[(i+j) % 2], 'stone', flip_to=(0, 1, 0))
[W.box((s*3.27, .03, -1.47), (.08, .05, 2.8), '#4a94b0', 'trim') for s in (-1, 1)]; [W.box((0, .03, z), (6.6, .05, .08), '#4a94b0', 'trim') for z in (-.10, -2.84)]; W.clear(-3.3, 3.3, -2.9, -.05)
YP = plinth(W, 0, -1.55, 1.12, c0='#fff4e0', c1=YE); W.mark('chai', 0, YP, -1.55); W.block(0, -1.55, 1.1)
chanhlat((0, 1.24, -2.98), 1.13, .14, LE, .0); W.block(0, -2.98, 1.2, .1); W.add([box((0, .10, -3.05), .75, .10, .16, .03)], '#4a94b0', 'trim', res=.5)   # lát chanh khổng lồ làm phông sau chai
for s in (-1, 1):
    chanhlat((s*2.45, .78, -2.62), .66, .13, '#b4dc62' if s < 0 else '#ffa84e', .2*s); W.add([box((s*2.45, .09, -2.69), .42, .07, .14, .03)], '#4a94b0', 'trim', res=.5); W.block(s*2.45, -2.66, .65, .2)
    x = s*3.55; W.add([cyl((x, 0, -3.12), (x, 2.5, -3.12), .075, .075, n=14)], CR, 'trim', res=.8)   # ống hút sọc làm cột cờ
    for k in range(8): W.add([cyl((x, .10+.31*k, -3.12), (x, .24+.31*k, -3.12), .079, .079, n=14)], (CO, TE)[s > 0], 'trim', res=.8)
    W.add([cap((x, 2.5, -3.12), (x-s*.42, 2.72, -3.12), .075)], (CO, TE)[s > 0], 'trim', res=.6); W.block(x, -3.12, .1)
W.bunting((-3.5, 2.42, -3.12), (-.95, 2.62, -3.12), 7, .16); W.bunting((.95, 2.62, -3.12), (3.5, 2.42, -3.12), 7, .16); W.add([cap((-3.5, 2.66, -3.14), (3.5, 2.66, -3.14), .04)], '#4a94b0', 'trim', res=.5); W.sign('Chai nước khổng lồ', (0, 2.62, -3.04), 1.75, .30, bg='#3f8ca8', edge='#2f6c88')
ICE = lambda P, n: mix('#8cc8e4', '#f4fdff', ss(n[:, 1]*.6+n[:, 2]*.5+nz3(P, 4)*.4, -.2, 1.0))
for x, y, z, s, a in ((-4.35, .26, -1.35, .26, 14), (-5.0, .24, -1.65, .24, -20), (-4.62, .74, -1.5, .22, 32), (4.4, .26, -1.4, .26, -12), (5.05, .23, -1.7, .23, 24)): W.add([box((0, 0, 0), s, s, s, .07)], ICE, 'trim', at=(x, y, z), yaw=a, res=.8)   # đá viên khổng lồ
W.block(-4.65, -1.5, .7, .4); W.block(4.7, -1.5, .65, .4)
for x, z, a in ((-3.75, -.62, 25), (3.8, -.62, -25)): W.add([ell((0, .07, 0), .30, .05, .17, (0, 0, 10)), ell((.32, .13, .02), .24, .045, .14, (0, 20, 18))], lambda P, n: mix('#3f9c5c', '#b4e07c', ss(n[:, 1]+nz3(P, 7)*.4, .1, 1.1)), 'prop', at=(x, .01, z), yaw=a, res=.8); W.block(x, z, .3, .2)   # lá bạc hà
duu(-6.0, -1.8, 1.05, 1.66, .36, '#4a9cc0', CR); ghe(-6.0, -1.35, 16, YE); duu(6.25, -1.8, 1.05, 1.66, .36, YE, CR); ghe(6.2, -1.35, -16, CO); W.block(-6, -1.8, .08); W.block(6.25, -1.8, .08)
palm(W, -4.6, -3.4, 1.15); palm(W, 4.7, -3.4, 1.1); palm(W, 7.4, -3.0, 1.0); palm(W, -7.3, -3.3, .95)
fishboat(W, -1.6, -8.0, -.2, 2.4, '#3f86b8', '#e8604c', 8) if False else None; sailship(W, 3.9, -13.5, -.2, 1.0, '#7a5a58', '#fff6e2', -12); fishboat(W, 4.4, -8.6, -.2, 2.4, '#4aa08c', '#f2b43c', -10); basketboat(W, 2.6, -6.6, -.2, .5); buoy(W, .9, -6.4, -.18, .8)
W.zone('all', 0); W.orchard(kinds=('palm',), n=3); forest_dry(W, .5, ('round', 'palm')); W.mountains('soft', amp=1.2)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
