import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch01', zones=dict(a=-12.5, b=0, c=12.5), theme='rainforest', seed=1, path='stones'); W_init(W)
CR, BL, TE, RE, YE = '#fffaf0', '#3c80a6', '#458a88', '#e8604c', '#ffc84a'
W.zone('all', 0); W.water(-3.6, 60, -6.6, -4.9, y=-.10, shore=.8)
def binh(x, y, z, L=.4):   # bình nước đường treo cho chim: nước trong, đế hoa đỏ
    W.add([rod((x, y+L, z), (x, y+.17, z), .007, m=4)], '#7a6a5a', res=.3); W.add([cyl((x, y+.02, z), (x, y+.15, z), .055, .050, n=12)], '#d4f0f8', 'trim', res=.6); W.add([cyl((x, y+.15, z), (x, y+.18, z), .058, n=12)], BL, 'trim', res=.5); W.add([cyl((x, y-.01, z), (x, y+.025, z), .085, n=14)], RE, 'trim', res=.6)
    [W.add([ell((x+math.cos(a)*.088, y+.005, z+math.sin(a)*.088), .026, .012, .026)], YE, res=.3) for a in np.linspace(.4, 6.7, 6)[:-1]]
def bui(x, z, s=1.0, n=16, col=('#f0503c', '#ff9a4c')):   # bụi hoa ống đỏ cam
    y = W.h(W.x0+x, z); r = W.rs; leafy(W, [(x+a*s, y+b*s, z+c*s) for a, b, c in ((-.55, .35, 0), (.5, .38, .05), (0, .45, .12), (-.3, .80, -.05), (.32, .85, -.05), (0, 1.12, -.05))], .42*s, ('#2a7c58', '#8cd460'), res=.4)
    for k in range(n):
        a, q = r.uniform(.15, 2.99), r.uniform(.45, 1.0); X, Y, Z = x+math.cos(a)*q*.92*s, y+(.25+1.15*math.sin(a)*q)*s, z+(.40+.14*r.random())*s
        for d in (-1, 0, 1): o = (X, Y, Z); e = (X+d*.055*s, Y+(.03-.02*abs(d))*s+.05*s, Z+.07*s); W.add([cap(o, e, .012*s, .020*s)], lambda P, m, Y=Y: mix(col[0], col[1], ss(P[:, 1]-Y, .02*s, .075*s)), res=.14)
    W.clear(x-.8*s, x+.8*s, z-.4*s, z+.5*s); W.block(x, z, .82*s, .42*s)
# ── a · hiên trạm ngắm chim
W.zone('a')
xetin(W, -2.55, -1.05)
W.room(1.15, -1.55, w=4.4, d=2.3, h=2.15, wall=('clapboard', '#dff2ec'), floor=('deck', '#ffffff'), roof=('thatch', '#ffffff'), rtype='gable', back_window=[(-1.25, 1.35, .9, .8), (1.2, 1.35, .9, .8)], side=.5, posts='#4a94a0', beam='#4a94a0', rh=3.5, oh=.45, ridge='#c89a5c'); ZB = -3.85+.04; XR = 1.15
W.sign('Trạm Ngắm Chim', (XR, 2.20, -1.30), 1.9, .36, bg=TE, edge='#2f6664'); W.wallshelf(XR, 1.62, ZB, 1.0, 'jars'); W.picture(XR-.35, 1.16, ZB, .42, .36, 'flower'); W.picture(XR+.35, 1.16, ZB, .42, .36, 'hill'); W.hanglamp(XR, 2.1, -2.7, '#ffc84a')
W.table(XR-.35, -2.75, 1.5, .55, .55, id='ban', col='#e0b078', leg=BL); openbook(W, XR-.55, .56, -2.70, .9); vz(W, XR+.12, .56, -2.80, '#5aa8c0', '#f0705c'); W.crate(XR+1.65, -2.9, .42, col='#d8ac74'); W.shelf(XR-1.85, -3.45, .8, 1.25, .3, 3, col='#c89a62', fill='books'); W.chair(XR+.95, -2.6, -30, col='#5a9cb4')
for x in (XR-1.9, XR-.6, XR+.7, XR+2.0): binh(x, 1.52, -1.32, .55)
for x, c in ((XR-1.25, '#f07a9c'), (XR+1.35, '#ffd85a')): W.add([cyl((x, 1.78, -1.32), (x, 1.90, -1.32), .10, .12, n=12)], '#d98a5c', res=.5); leafy(W, [(x-.07, 1.94, -1.32), (x+.07, 1.95, -1.32), (x, 1.84, -1.22)], .11); [W.ball((x+q*.07, 1.93-.05*abs(q), -1.20), .03, c, res=.3) for q in (-1, 0, 1)]; W.add([rod((x, 1.95, -1.32), (x, 2.15, -1.32), .006, m=3)], '#7a6a5a', res=.3)
W.mark('gia', 3.55, .012, -.62); W.clear(2.8, 4.3, -1.2, -.1)
bui(5.6, -1.5, .95, 10); chuoihoa(W, 4.75, -2.3, 1.05); caygo(W, -5.4, -2.7, 1.1); caygo(W, 6.2, -3.6, 1.15); lato(W, -4.35, -1.9, .95); duongxi(W, 4.45, -1.05, .5); duongxi(W, -4.5, -.55, .55); lato(W, -.95, -4.4, 1.1); W.tree(-3.3, -4.2, .9, 'banana'); palm(W, 4.1, -4.4, 1.1)
W.lamp(-.95, -1.05, 1.7, BL); W.sign('Đứng yên\nnói khẽ', (-6.2, .78, -.75), .85, .5, bg='#fff4dc', fg='#c8483a', edge='#e0a45c', post=True)
dayleo(W, -6.0, -4.8, 2.8, -2.2, 4, 1.1, hoa='#f07ab8')
# ── b · khóm hoa ống, bệ ngắm, suối nhỏ
W.zone('b')
bui(1.35, -1.85, 1.25, 22); bui(2.95, -2.25, 1.0, 9, ('#f0785c', '#ffc06a')); W.mark('hoa', .62, 1.02, -1.10); W.mark('tochim', -.95, 1.12, -1.10)
W.box((-2.9, .11, -2.35), (2.2, .10, 1.5), '#ffffff', 'wood', 'deck'); W.deck(-4.0, -1.8, -3.1, -1.6, .16); [W.cyl((-2.9+a*1.02, 0, -2.35+b*.68), .05, .95 if b < 0 else .16, '#9a6c48', prof='wood', res=.4) for a in (-1, 1) for b in (-1, 1)]; W.box((-2.9, .90, -3.03), (2.1, .06, .06), '#c8925c', 'wood'); [W.box((-2.9+q*.5, .55, -3.03), (.045, .66, .035), '#5a9cb4', 'trim') for q in (-2, -1, 0, 1, 2)]
W.box((-3.55, .52, -2.75), (.55, .05, .38), '#e0b078', 'wood'); [W.cyl((-3.55+a*.2, .16, -2.75), .03, .36, '#9a6c48', prof='wood', res=.3) for a in (-1, 1)]; W.add([cap((-3.62, .60, -2.75), (-3.42, .66, -2.68), .045, .06)], BL, res=.5)
W.fence(-1.55, -.62, 3.9, -.62, 'rope'); W.sign('Đứng sau dây nhé!', (-2.15, .72, -.80), 1.15, .30, bg=RE, edge='#a83c34', post=True)
dacum(W, 4.4, -1.35, .5); dacum(W, -1.1, -3.9, .55); duongxi(W, .15, -2.45, .55); duongxi(W, 4.05, -.95, .42); lato(W, -4.75, -1.5, .95); chuoihoa(W, 4.75, -2.7, 1.1); caygo(W, 5.9, -3.7, 1.2); caygo(W, -5.7, -3.2, 1.15); W.tree(-4.4, -4.0, .9, 'banana')
[W.add([ell((q, -.03, -5.7+.25*(k % 2)), .32, .09, .24)], '#d4d0c8', 'stone', res=.5) for k, q in enumerate((-1.9, -1.2, -.5, .2))]; reeds(W, 1.6, -4.7, 9, .8); reeds(W, 3.6, -4.65, 9, .7)
khuc(W, -4.3, -.55, 1.1, .13, 6); dayleo(W, 5.2, 6.5, 2.9, -3.1, 4, 1.2, hoa='#ffb03c')
for x, c in ((.0, '#f07ab8'), (.35, '#fff0c8')): phonglan(W, -5.55+x, 1.15+x*.8, -2.75, c, 1.2)
thac(W, -.95, -7.6, 1.5, 3.0, '#e4e0d0'); vach(W, -4.2, -8.2, 3.2, 2.3, 1.0, '#e0dccc', '#8ccc70', 6, block=False); vach(W, 2.6, -8.3, 3.0, 2.5, 1.0, '#e0dccc', '#8ccc70', 6, block=False)   # thác và vách đá sáng: nền cho chim xanh nổi lên
# ── c · bệ hoa khổng lồ dưới tán rừng
W.zone('c')
W.add([cyl((0, 0, -1.65), (0, .16, -1.65), 1.55, 1.45, n=36)], '#e8e2d2', 'stone', res=.9); W.add([cyl((0, .16, -1.65), (0, .20, -1.65), 1.30, n=36)], '#8cc8b4', 'trim', res=.9); W.add([ell((math.cos(a)*1.46, .13, -1.65+math.sin(a)*1.40), .24, .05, .15, (0, -math.degrees(a), 0)) for a in np.linspace(0, PI2, 19)[:-1]], lambda P, n: mix('#e8604c', '#ffb08c', ss(n[:, 1], .2, 1)), 'trim', res=.42); W.block(0, -1.65, 1.42, 1.30); W.mark('be', 0, .20, -1.65)
bui(-3.55, -2.7, 1.0, 10, ('#f07a9c', '#ffd0dc')); bui(3.75, -2.75, 1.05, 11)
for s in (-1, 1): caygo(W, s*5.3, -3.2, 1.2); chuoihoa(W, s*2.75, -3.5, 1.15); lato(W, s*4.6, -1.7, .95)
# vòm dây leo sau bệ
A_ = [(2.05*math.cos(t), .15+2.55*math.sin(t), -3.55) for t in np.linspace(.12, math.pi-.12, 13)]; W.add(rods(A_, .055, m=6), '#8a6a50', 'wood', res=.4, bake=False); leafy(W, A_[::1], .20, ('#2a7c58', '#8cd460'), res=.3); [W.ball((p[0]*.98, p[1]-.10, p[2]+.17), .075, ('#f07ab8', '#ffd45a', '#fff4e4')[k % 3], res=.3) for k, p in enumerate(A_)]
W.mesh([(2.0*math.cos(t), .15+2.5*math.sin(t), -3.62) for t in np.linspace(.02, math.pi-.02, 25)]+[(0, .15, -3.62)], [(k, k+1, 25) for k in range(24)], lambda P, n: mix('#ffeec8', '#fff9ea', ss(P[:, 1], .2, 2.4)), 'trim', flip_to=(0, 0, 1), bake=False)   # phông vải sáng sau chim khổng lồ
W.sign('Soi kỹ rồi hãy kể', (3.35, .92, -1.0), 1.35, .34, bg=TE, edge='#2f6664', post=True); W.mark('nhom', -2.25, .0, -.55); duongxi(W, -4.35, -.7, .5); dacum(W, 4.75, -.8, .42); khuc(W, -5.1, -1.5, 1.0, .13, -8); reeds(W, 5.7, -4.6, 9, .8); W.tree(0, -4.5, .8, 'banana') if 0 else None
# ── chung
W.zone('all', 0)
for x in (-19.5, -7.0, 6.6, 19.6): palm(W, x, -4.35 if x < 0 else -4.0, 1.15)
for x in (-6.6, 6.3): duongxi(W, x, -.5, .55); lato(W, x+.5, -1.9, .9)
W.orchard(n=6); forest_dry(W, .8); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
