# Chương 4 · Đẽo cày giữa đường.  a: sân quán mì mái lá dừa, khúc gỗ và cái cày (x -12) · b: vườn chuối cạnh quán, bàn tre (x 0) · c: sân phơi lúa, cây rơm, cối xay, Cuốn Sách Cổ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch04', zones=dict(a=-12, b=0, c=12), theme='olive', seed=41, path='dirt', theme_over=dict(leaf=['#3f8068', '#6aa460', '#a8c468', '#dce49a'], flowers=dict(butter=1.4, lavender=.8, daisy=.8, pink=.5)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR, TRE = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#a8785c', '#d2b468'
tre = lambda P, n: mix('#a8944c', '#ecd48c', ss(n[:,0]*-.4+n[:,1]*.5+n[:,2]*.6, -.2, .9))
def chuoi(x, z, s=1.0): W.tree(x, z, s, 'banana'); W.block(x, z, .2*s)
def to(W, x, y, z, c=CR, mi='#ffd98a', r=.085):      # tô mì
    W.add(lathe([(0,0), (r*.5,0), (r,r*.75), (r*.92,r*.75), (r*.6,r*.35), (0,r*.35)], (x,y,z)), c, res=.4)
    if mi: W.add([cyl((x,y+r*.60,z), (x,y+r*.70,z), r*.86)], mi, res=.35); W.add([ell((x+.028,y+r*.76,z+.01), .024,.012,.02), ell((x-.026,y+r*.76,z-.014), .022,.012,.02)], '#74b454', res=.3); W.add([ell((x-.01,y+r*.78,z+.030), .020,.012,.016)], CO, res=.3)
def noi(W, x, y, z, r=.24, h=.30, c='#5c8cac'):      # nồi nước mì to có quai
    W.add(lathe(curve([(r*.8,0), (r,h*.2), (r,h*.92), (r*1.08,h), (r*.92,h), (r*.90,h*.86), (0,h*.86)], 3), (x,y,z)), lambda P, n: mix(mix('#3c6484', c, ss(n[:,0]*-.4+n[:,2]*.6+n[:,1]*.4, -.3, .7)), '#dcecf4', ss(n[:,1], .7, 1)), res=.38)
    W.add([cyl((x,y+h*.86,z), (x,y+h*.90,z), r*.90)], '#ffe2a0', res=.45)
    W.add(ring((x-r*1.08,y+h*.7,z), .045, .013, axis='z', n=8)+ring((x+r*1.08,y+h*.7,z), .045, .013, axis='z', n=8) if isinstance(ring((0,0,0),.1,.01), list) else [ring((x-r*1.08,y+h*.7,z), .045, .013, axis='z', n=8), ring((x+r*1.08,y+h*.7,z), .045, .013, axis='z', n=8)], '#d8a868', res=.3)
def go(W, p0, p1, r, c='#a8744e', lat='#f0cc94'):      # khúc củi: vỏ nâu, hai mặt cắt sáng
    W.add([cyl(p0, p1, r, n=12)], lambda P, n: mix('#7c5444', c, ss(n[:,1]+nz3(P,12)*.5, -.5, .7)), 'wood', res=.4); d = np.array(p1)-np.array(p0); d = d/np.linalg.norm(d)*.004
    for p, s in ((p0,-1), (p1,1)): W.add([cyl(tuple(np.array(p)), tuple(np.array(p)+d*s), r*.84, n=12)], lat, res=.35)
def dongcui(W, x, z, n=5, rows=4, r=.075, L=.5):      # đống củi, mặt cắt quay ra trước
    for j in range(rows):
        for i in range(n-(j%2)): go(W, (x+(i-(n-1)/2+.5*(j%2))*r*2.05,r+j*r*1.78,z-L/2), (x+(i-(n-1)/2+.5*(j%2))*r*2.05,r+j*r*1.78,z+L/2), r*(.92+.1*((i*7+j*3)%3)/2), ('#a8744e','#b8845c','#946450')[(i+j)%3], ('#f4d29c','#ecc488','#f8dcae')[(i*2+j)%3])
    w = n*r*1.03; [W.box((x+s*(w+.05),rows*r*.95,z), (.05,rows*r*1.95,.07), '#8a5c4c', 'wood') for s in (-1,1)]; W.block(x, z, w+.08, L/2+.04); W.clear(x-w-.1, x+w+.1, z-L/2-.1, z+L/2+.1)
def bantre(W, x, z, w, d, h, id):      # bàn tre: mặt nan, bốn chân
    W.add([cap((x-w/2,h-.018,z-d/2+d/9*(k+.5)), (x+w/2,h-.018,z-d/2+d/9*(k+.5)), d/18) for k in range(9)], tre, 'wood', res=.42); W.add([cap((x+a*(w/2-.07),0,z+b*(d/2-.05)), (x+a*(w/2-.09),h-.04,z+b*(d/2-.06)), .026) for a in (-1,1) for b in (-1,1)]+[cap((x-w/2+.08,h*.42,z+b*(d/2-.06)), (x+w/2-.08,h*.42,z+b*(d/2-.06)), .018) for b in (-1,1)], '#b08c48', 'wood', res=.42)
    W.block(x, z, w/2, d/2); W.mark(id, x, h, z); W.clear(x-w/2-.1, x+w/2+.1, z-d/2-.1, z+d/2+.1)
def nia(W, x, y, z, r=.26, fill='#f6cc5c', rx=0):      # cái nia đan tre đựng thóc
    W.add([cyl((x,y,z), (x,y+.03,z), r, n=20)], lambda P, n: mix('#e0bc74', '#c0944c', (np.sin(P[:,0]*120)*np.sin(P[:,2]*120) > 0)*.6), res=.5); W.add([ring((x,y+.035,z), r, .020, n=16)], '#b8884c', res=.28); W.add([ell((x,y+.035,z), r*.78,.045,r*.74)], lambda P, n: mix('#e0a838', fill, ss(nz3(P,26), -.3, .5)), res=.42)
# ═════ a · sân quán mì
W.zone('a')
QX, QZ = 1.55, -2.75
W.room(QX, QZ, w=4.3, d=2.1, h=2.15, wall=('plaster', '#fff0d0'), floor=('deck', '#f0d8a8'), roof=('thatch', '#f4dca0'), rtype='gable', posts='#c8a058', beam='#c8a058', back_window=[(QX-1.15,1.25,.8,.8), (QX+1.25,1.25,.8,.8)], side=.55, ridge='#c8a058', oh=.45, rh=3.0)
ZB = QZ-2.1+.04
W.sign('Quán Mì', (QX-.55, 1.70, QZ+.50), 1.12, .32, bg='#3c80a6'); W.add([cap((QX-.55+s*.42,1.84,QZ+.50), (QX-.55+s*.42,2.04,QZ+.46), .010) for s in (-1,1)], BR, res=.3)
for k in (0, 1, 4, 5): W.box((QX-1.75+.70*k,1.78,QZ+.07), (.60,.42,.02), ('#3f8fa8','#4a9cb4')[k%2], 'trim'); W.add([cyl((QX-1.75+.70*k,1.77,QZ+.082), (QX-1.75+.70*k,1.77,QZ+.090), .10, n=16)], CR, res=.35)      # màn vải trước quán
# quầy bếp trong quán: lò đất, hai nồi nước mì, kệ tô
W.box((QX-.95,.36,QZ-.55), (1.65,.62,.55), '#e8a078', 'stone', 'brick'); W.box((QX-.95,.69,QZ-.55), (1.75,.06,.62), '#f4e4c8', 'stone'); W.block(QX-.95, QZ-.55, .88, .32)
for s in (-1, 1): W.add([ell((QX-.95+s*.56,.20,QZ-.275), .125,.12,.02)], '#6a4448', res=.4); W.add([ell((QX-.95+s*.56,.17,QZ-.262), .085,.075,.015)], '#ffb04c', 'glow', res=.4)
noi(W, QX-1.35, .72, QZ-.55); noi(W, QX-.62, .72, QZ-.55, .21, .26, '#6a9c9c'); W.mark('noi', QX-1.35, 1.0, QZ-.55); W.mark('noi2', QX-.62, .98, QZ-.55)
W.table(QX+1.05, QZ-.55, 1.25, .55, .60, col='#d8a868'); [to(W, QX+.68+.24*k, .60, QZ-.45, ('#5a9cc0',CR,'#e88a70')[k%3]) for k in range(4)]; jug(W, QX+1.52, .60, QZ-.68, 1.1, '#3f7fa4')
W.add([cyl((QX+.62,.60,QZ-.70), (QX+.62,.74,QZ-.70), .05)], '#4a88a6', res=.35); W.add([cap((QX+.62+a*.02,.66,QZ-.70+b*.02), (QX+.62+a*.05,.90,QZ-.70+b*.04), .007) for a, b in ((-1,0),(1,.5),(0,-1),(.3,1))], '#b8543c', res=.3)
W.wallshelf(QX+.08, 1.42, ZB, 1.2, 'jars'); W.wallshelf(QX+.08, 1.00, ZB, 1.2, 'mix'); W.picture(QX-1.92, 1.35, ZB, .36, .46, 'boat'); lampL(W, QX-.95, 1.95, QZ-.30); lampL(W, QX+1.05, 1.95, QZ-.30, '#f27a6a')
for k in range(3): W.add([ell((QX-1.95,.98+.13*k,QZ-.02), .05,.055,.05)], '#fff0dc', res=.35)      # xâu tỏi ở cột
# sào phơi sợi mì
RX, RZ = 4.55, -2.05
W.add([cap((RX+s*.62,0,RZ+b*.22), (RX+s*.62,1.32,RZ), .026) for s in (-1,1) for b in (-1,1)]+[cap((RX-.75,1.30,RZ), (RX+.75,1.30,RZ), .024)], tre, 'wood', res=.42); W.block(RX, RZ, .68, .24); W.clear(RX-.75, RX+.75, RZ-.3, RZ+.3)
for k in range(9): W.box((RX-.56+.14*k,.98,RZ), (.105,.64+.05*(k%2),.045), ('#ffe6a0','#fff2c4','#fbd884')[k%3], 'prop')
# bàn thấp, ghế thấp cho khách
TX, TZ = 2.95, -1.25; W.table(TX, TZ, .95, .55, .42, col='#c8905c', id='bankhach'); to(W, TX-.22, .42, TZ+.05, '#5a9cc0', r=.10); to(W, TX+.20, .42, TZ-.04, CR, r=.10); W.add([cap((TX+.02,.43,TZ-.12), (TX+.05,.43,TZ+.14), .008), cap((TX-.02,.43,TZ-.12), (TX+.00,.43,TZ+.14), .008)], '#b8543c', res=.3)
stool(W, TX-.78, TZ+.05, '#3c80a6', .27); stool(W, TX+.80, TZ+.02, '#e87a64', .27); stool(W, TX-.15, TZ-.62, '#458a88', .27)
# khúc gỗ nằm (nơi đẽo cày), hốc gỗ mặt trước
LX, LZ = -1.05, -.95
W.add([cyl((LX-.80,.18,LZ), (LX+.80,.18,LZ), .185, n=26)], lambda P, n: mix(mix('#6a5054', '#a07a68', ss(n[:,1]*.7+n[:,2]*.5+nz3(P,9)*.5, -.5, .9)), '#74585a', ss(np.sin(np.arctan2(P[:,1]-.18, P[:,2]-LZ)*11+nz3(P,3)*3), .5, .95)*.5), 'wood', res=.5)
for s in (-1, 1): W.add([cyl((LX+s*.80,.18,LZ), (LX+s*.806,.18,LZ), .165, n=22)], '#f2cc94', res=.4); W.add([ring((LX+s*.806,.18,LZ), r, .007, axis='x', n=12) for r in (.06,.12)], '#c8925c', res=.25)
W.box((LX,.352,LZ), (1.34,.032,.24), '#c8946c', 'wood'); W.mark('khucgo', LX, .368, LZ)
W.add([ring((LX+.42,.185,LZ+.180), .082, .024, axis='z')], '#8a5c48', res=.35); W.add([ell((LX+.42,.185,LZ+.176), .078,.078,.014)], '#3c2c34', res=.5); W.mark('hoc', LX+.42, .15, LZ+.16)
W.block(LX, LZ, .82, .22); W.clear(LX-1.1, LX+1.1, LZ-.5, LZ+.5)
for s in (-1, 1): W.add([cap((LX+s*.62,.04,LZ+.21), (LX+s*.52,.04,LZ+.24), .045)], '#94a4b0', 'stone', res=.35)
r = np.random.default_rng(6)
for k in range(24): a, d = r.uniform(0,6.28), r.uniform(.30,.60); x, z = LX+math.cos(a)*d*1.9, LZ+math.sin(a)*d; W.box((x,.018,z), (r.uniform(.05,.10),.012,.03), ('#f6d8a4','#ecc084','#fff0cc')[k%3], 'prop', rot=(0,r.uniform(0,180),r.uniform(-12,12)))
# gốc cây để rìu, đống củi, chum nước xanh
SX, SZ = .12, -2.02; go(W, (SX,0,SZ), (SX,.40,SZ), .19); W.block(SX, SZ, .2); W.mark('goc', SX, .404, SZ); W.clear(SX-.25, SX+.25, SZ-.25, SZ+.25)
dongcui(W, -3.55, -2.35, 7, 6, .082, .55); dongcui(W, -2.25, -3.15, 5, 3, .075, .5)
W.add([cap((-4.25,0,-2.35), (-4.25,1.45,-2.35), .035), cap((-2.85,0,-2.35), (-2.85,1.45,-2.35), .035)], tre, 'wood', res=.4); W._roof(-4.45, -2.65, -1.95, -2.80, 1.38, 1.75, 'x', .1, 'thatch', '#f4dca0', ridge='#c8a058')
brl(W, -1.25, -3.35, .30, .62, '#4a88a6'); W.add([cyl((-1.25,.63,-3.35), (-1.25,.655,-3.35), .31)], '#c89058', 'wood', res=.5); pt(W, -.45, -3.25, .19, .28, '#e8a070', fl='#ffd85a'); pt(W, 4.1, -.85, .2, .3, '#4a88a6', fl='#f29eb6')
# lối sau: ruộng lúa bậc, nhà bên, dừa, chuối
for k, (z, c) in enumerate(((-6.0,'#e8d468'), (-7.2,'#c4d060'), (-8.4,'#f0dc7c'))): W.box((-3.6,.10+.12*k,z), (6.2-.5*k,.24+.2*k,1.1), c, 'foliage'); W.box((-3.6,.16+.12*k,z+.57), (6.2-.5*k,.20+.2*k,.10), '#a08858', 'stone')
W.house(-6.3, -5.0, w=2.6, d=2.4, wh=1.9, rh=3.1, axis='x', wall=('plaster', '#e4eee8'), roof=('thatch', '#f4dca0'), corner='#c8a058', ridge='#c8a058'); W.window(-6.8, 1.05, -5.0, .6, .65, shutters='#3c80a6'); W.door(-5.7, -5.0, .7, 1.5, '#458a88')
palm(W, -1.5, -5.0, 1.15); palm(W, 4.9, -5.4, 1.25); chuoi(-5.2, -2.6, 1.0); chuoi(5.55, -3.2, 1.05); shr(W, -4.7, -1.1, .42, fl='#fff0b0'); shr(W, 5.3, -1.2, .44, fl='#f8c0d0'); W.fence(-6.4, -1.9, -5.4, -1.9, 'bamboo'); W.tree(6.4, -4.4, 1.1)
# ═════ b · vườn chuối cạnh quán, bàn tre
W.zone('b')
BX, BZ = .1, -1.55; bantre(W, BX, BZ, 1.35, .62, .46, 'bantre'); W.rug(BX, BZ+.05, 2.7, 1.35, '#e8c878', '#fff2d4', '#4f9ab0')
W.teaset(BX-.05, .46, BZ-.05, '#5a9cc0', .9); W.add([cyl((BX-.45,.46,BZ+.06), (BX-.45,.475,BZ+.06), .13, n=20)], '#fff4e0', res=.4); W.add([ell((BX-.49+.045*k,.50,BZ+.05+.03*(k%2)), .034,.028,.034) for k in range(3)], YE, res=.35); W.add([cap((BX+.36,.485,BZ-.10), (BX+.52,.485,BZ+.02), .026, .020), cap((BX+.36,.485,BZ-.05), (BX+.50,.485,BZ+.07), .026, .020)], '#ffd84c', res=.35)
stool(W, BX-1.05, BZ+.35, '#3c80a6', .28); stool(W, BX+1.15, BZ+.42, '#458a88', .28)
# hông quán mì: tường vàng, cửa sổ xanh, mái lá, giàn bầu
W.house(1.5, -4.1, w=4.4, d=2.4, wh=2.05, rh=3.3, axis='x', wall=('plaster', '#ffe9bc'), roof=('thatch', '#f4dca0'), corner='#c8a058', ridge='#c8a058', oh=.45); W.window(.35, 1.15, -4.1, .8, .8, shutters='#3c80a6'); W.window(2.75, 1.15, -4.1, .8, .8, shutters='#3c80a6'); W.door(1.55, -4.1, .85, 1.7, '#458a88'); W.sign('Quán Mì', (1.55, 2.0, -3.80), 1.1, .30, bg='#c8584c'); W.flowerbox(.35, .62, -3.98, .95); W.flowerbox(2.75, .62, -3.98, .95)
GX0, GX1, GZ = -3.35, -1.35, -3.0      # giàn bầu bên trái
W.add([cap((x,0,z), (x,1.85,z), .032) for x in (GX0,GX1) for z in (GZ-.45,GZ+.45)]+[cap((GX0-.15,1.86,GZ+s*.45), (GX1+.15,1.86,GZ+s*.45), .028) for s in (-1,1)]+[cap((GX0+.4*k,1.90,GZ-.6), (GX0+.4*k,1.90,GZ+.6), .02) for k in range(6)], tre, 'wood', res=.4); [W.block(x, z, .08) for x in (GX0,GX1) for z in (GZ-.45,GZ+.45)]
climb(W, line((GX0-.1,1.96,GZ+.45), (GX1+.1,1.96,GZ+.45), 8)+line((GX0,1.98,GZ-.1), (GX1,1.98,GZ-.1), 6), .19, '#fff6e0', n=2)
for k, x in enumerate((-3.0,-2.55,-2.05,-1.65)): y = 1.45-.08*(k%2); W.add([ell((x,y,GZ+.42), .085,.13,.085), ell((x,y+.13,GZ+.42), .045,.09,.045), cap((x,y+.18,GZ+.42), (x,1.88,GZ+.42), .008)], lambda P, n: mix('#6aa850', '#cfe88c', ss(n[:,0]*-.4+n[:,1]*.4+n[:,2]*.5, -.2, .9)), 'foliage', res=.45)
W.fence(-4.9, -2.15, -3.6, -2.15, 'bamboo'); W.fence(-1.15, -2.62, -.55, -2.62, 'bamboo') if 0 else None
# ao nhỏ có sen, hàng rào tre trước ao; lu nước, chuồng gà
W.water(3.9, 6.6, -4.4, -2.7, -.10, 1.0)
for k, (x, z) in enumerate(((4.5,-3.2), (5.2,-3.7), (5.8,-3.1), (4.9,-4.0), (6.0,-3.9))): W.add([cyl((x,-.085,z), (x,-.075,z), .20, n=16)], ('#4fa06a','#6ab870')[k%2], res=.4); (W.add([ell((x+.05*math.cos(a),.02,z+.05*math.sin(a)), .035,.07,.035) for a in np.arange(0,6.2,1.26)], '#f8a4c0', res=.35) if k%2 == 0 else None)
W.fence(3.7, -2.35, 6.2, -2.35, 'bamboo'); reeds(W, 6.9, -3.2)
brl(W, 3.25, -3.35, .28, .58, '#4a88a6'); wbasket(W, 2.75, -2.55, .24, .22, '#d8a868', fill='#f29a4c'); W.block(2.75, -2.55, .25); wbasket(W, 2.25, -2.85, .20, .20, '#c89458', fill='#7cbc58'); W.block(2.25, -2.85, .21); dongcui(W, -.55, -3.55, 4, 3, .075, .4)
chuoi(-4.3, -3.3, 1.15); chuoi(-3.9, -4.4, 1.25); chuoi(-.95, -4.9, 1.2); chuoi(4.35, -5.3, 1.15); palm(W, 5.9, -5.8, 1.2); pt(W, -3.25, -1.2, .2, .3, '#4a88a6', fl='#ffd85a'); pt(W, 3.35, -1.15, .2, .3, '#e8a070', fl='#f29eb6'); shr(W, -4.7, -1.05, .44, fl='#f8c0d0'); shr(W, 4.9, -1.15, .44, fl='#fff0b0'); W.rock(2.35, -.75, .15)
W.tree(-6.0, -4.0, 1.1)
# ═════ c · sân phơi lúa
W.zone('c'); GX = 1.05
gia_sach(W, GX, -1.55, wood_=('#b07c58', '#7c5448'), kieu='go')
W.paving(-4.4, 5.2, -4.3, -.75, 'floortile', '#f4c8a4')
for k, (x, z, a, b) in enumerate(((-2.35,-2.75,1.45,.62), (3.3,-3.45,1.15,.42))):      # thóc trải vàng, có luống cào
    W.add([ell((x,.012,z), a,.055,b)], lambda P, n: mix('#e0a83c', '#ffdf74', ss(np.sin(P[:,0]*16+np.sin(P[:,2]*4)), -.5, .8)), res=.8); W.add([cap((x-a*.72+a*.29*i,.055,z-b*.62), (x-a*.72+a*.29*i,.055,z+b*.62), .028) for i in range(6)], '#ffe48c', res=.42); W.block(x, z, a*.95, b*.95)
W.add([cap((-3.35,.10,-2.25), (-2.45,.12,-2.85), .018), cap((-2.58,.09,-3.02), (-2.32,.09,-2.66), .022)]+[cap((-2.58+.065*k,.09,-3.02+.09*k), (-2.55+.065*k,.03,-3.03+.09*k), .010) for k in range(5)], '#a8744e', 'wood', res=.4)      # cái cào
HX, HZ = -3.7, -5.3      # cây rơm: từng lớp rơm phủ như mái
rom = lambda P, n: mix(mix('#c8943c', '#ffd868', ss(n[:,0]*-.45+n[:,1]*.4+n[:,2]*.45, -.4, .9)), '#fff2b0', ss(np.sin(np.arctan2(P[:,2]-HZ, P[:,0]-(P[:,0].max()+P[:,0].min())/2)*30+np.sin(P[:,1]*9)*1.5), .2, .95)*.5)
for y0, r0, y1, r1 in ((0,.98,.62,.90), (.50,1.02,1.12,.80), (.98,.94,1.55,.56), (1.40,.72,2.15,.06)): W.add([cyl((HX,y0,HZ), (HX,y1,HZ), r0, r1, n=30)], rom, 'foliage', 'thatch', res=.6)
W.cyl((HX,2.05,HZ), .04, .42, '#a8744e', prof='wood'); W.add([ell((HX,2.14,HZ), .13,.08,.13)], '#e0a848', res=.4); W.block(HX, HZ, 1.1); W.clear(HX-1.2, HX+1.2, HZ-1.2, HZ+1.2)
W.clay([([ell((0,.13,0), .40,.17,.28), ell((.22,.10,.10), .22,.13,.20)], lambda P, n: mix('#d8a448', '#ffe08a', ss(np.sin(P[:,0]*40+P[:,1]*60+nz3(P,8)*3), -.4, .8)))], (-1.45,0,-4.15), voxel=.022, tris=700); W.block(-1.45, -4.15, .4)
MX, MZ = 4.25, -2.15      # cối xay lúa bằng đá, có cần gỗ
W.add([cyl((MX,0,MZ), (MX,.34,MZ), .44, .40, n=26)], lambda P, n: mix('#8098a8', '#d4dcdc', ss(n[:,1]*.6+n[:,2]*.5-n[:,0]*.3+nz3(P,9)*.3, -.3, .9)), 'stone', res=.6); W.add([cyl((MX,.36,MZ), (MX,.58,MZ), .33, .31, n=26)], lambda P, n: mix('#94a8b4', '#e4e8e4', ss(n[:,1]*.6+n[:,2]*.5-n[:,0]*.3+nz3(P,9)*.3, -.3, .9)), 'stone', res=.6); W.add([ring((MX,.345,MZ), .38, .035)], '#6c8494', 'stone', res=.5); W.add([cyl((MX,.575,MZ), (MX,.585,MZ), .10, n=16)], '#f6cc5c', res=.4)
W.add([cap((MX+.22,.52,MZ+.10), (MX+.95,.62,MZ+.42), .030, .024), cap((MX+.93,.52,MZ+.42), (MX+.95,.80,MZ+.42), .024)], '#a8744e', 'wood', res=.42); W.block(MX, MZ, .46); W.clear(MX-.6, MX+1.05, MZ-.6, MZ+.6); W.add([ell((MX-.12,.015,MZ+.62), .30,.045,.13)], '#fff2c8', res=.42)
nia(W, -3.45, .02, -1.55); W.block(-3.45, -1.55, .26); nia(W, 3.85, .02, -1.02, .24, '#ffe08a'); W.block(3.85, -1.02, .25); W.sack(-4.05, -2.05, .52); W.block(-4.05, -2.05, .28); W.sack(-4.15, -3.35, .46, '#f0dcb0'); W.block(-4.15, -3.35, .26); W.sack(5.05, -3.05, .5); W.block(5.05, -3.05, .28)
# nhà kho lúa mái ngói, bắp treo dưới hiên
W.house(3.9, -6.6, w=4.0, d=2.6, wh=1.95, rh=3.05, axis='x', wall=('plaster', '#dceef0'), roof=('curvedtile', '#e08a68'), corner=CR, ridge='#b8604c'); W.window(2.75, 1.1, -6.6, .75, .75, shutters='#e0895c', glow=True); W.window(5.1, 1.1, -6.6, .75, .75, shutters='#e0895c', glow=True); W.door(3.9, -6.6, .95, 1.65, '#3c80a6')
for k in range(7): W.add([ell((2.25+.55*k,1.70,-6.22), .045,.12,.045)], YE, res=.4); W.add([ell((2.25+.55*k,1.82,-6.22), .035,.05,.035)], '#8ab858', res=.35)
W.cyl((2.02,0,-6.15), .05, 1.9, CR, prof='trim'); W.cyl((5.78,0,-6.15), .05, 1.9, CR, prof='trim')
W.fence(-5.9, -3.9, -4.5, -3.9, 'bamboo'); palm(W, -5.2, -5.3, 1.15); chuoi(6.6, -5.0, 1.0); bam(W, 6.4, -3.4, 1.0, 5); W.tree(-6.3, -3.1, 1.05); brl(W, -.75, -3.35, .26, .54, '#4a88a6'); pt(W, 5.15, -1.05, .2, .3, '#4a88a6', fl='#f29eb6'); shr(W, -4.75, -1.0, .42, fl='#fff0b0'); shr(W, 6.1, -1.5, .45, fl='#f8c0d0'); W.lamp(3.35, -2.62, 1.7, '#4f7a8c'); W.box((.95,.30,-3.75), (.9,.60,.55), '#5a9cb4', 'wood'); W.box((.95,.62,-3.75), (.98,.05,.62), CR); W.block(.95, -3.75, .5, .3); W.sack(.75, -3.75, .34, y=.645) ; nia(W, 1.18, .645, -3.72, .18)
W.zone('all', 0); forest_dry(W, 1.0, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
