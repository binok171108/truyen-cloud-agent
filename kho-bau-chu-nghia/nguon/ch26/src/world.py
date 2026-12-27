# Chương 26 · Ngựa quen đường cũ.  a: Vườn Cún, cổng gỗ tròn, nhà cún mái cong, vòi nước, sân chơi (x -12) · b: hiên nhà Doozie dưới giàn tử đằng, kệ giỏ dép cao (x 0) · c: bãi cỏ có bảng vẽ chân cún, Cuốn Sách Cổ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch26', zones=dict(a=-12, b=0, c=12), theme='lavender', seed=426, path='stones', theme_over=dict(flowers=dict(lavender=3.2, daisy=1.0, pink=.5, butter=.4)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, LI = '#fffaf0', '#3c80a6', '#458a88', '#f0785c', '#f6bc4c', '#a894dc'
GOI = lambda P, n: mix('#c08a5c', '#ecc08a', ss(np.sin(P[:,1]*34+P[:,0]*22)+n[:,1]*.6, -.8, 1.2))
def chan(x, y, z, s, nam=False):      # dấu chân cún: đứng (nhìn ra máy) hoặc nằm trên đất
    q = [(0,-.18,.62,.50), (-.62,.30,.25,.32), (-.22,.62,.25,.34), (.22,.62,.25,.34), (.62,.30,.25,.32)]
    return [ell((x+a*s,y,z-b*s), rx*s,.010,ry*s) if nam else ell((x+a*s,y+b*s,z), rx*s,ry*s,.012) for a, b, rx, ry in q]
def nhacun(x, z, w=1.7, d=1.4, wh=1.05, rh=1.95, wall='#bfe4e0', roof='#f08c6c', ridge='#c05c50', cua='#54506c', ten=None):
    W.house(x, z, w=w, d=d, wh=wh, rh=rh, axis='z', wall=('clapboard', wall), roof=('shingle', roof), curve_=.8, oh=.22, corner=CR, ridge=ridge, base='#e8e0d0')
    r = w*.21; y = .28+r; W.add([cyl((x,y,z-.02), (x,y,z+.035), r, n=18), box((x,.28+r*.5,z+.007), r,r*.5,.028,.004)], cua, res=.4)
    W.add(tube([(x+(r+.03)*math.cos(a), y+(r+.03)*math.sin(a), z+.045) for a in np.linspace(0,math.pi,9)], .036)+[cap((x+s*(r+.03),y,z+.045), (x+s*(r+.03),.28,z+.045), .036) for s in (-1,1)], CR, 'trim', res=.3)
    W.add([ell((x+s*r*.80,y-r*.12,z+.050), r*.24,r*.80,.030) for s in (-1,1)]+[ell((x+r*.36*k,y+r*(.86-.10*abs(k)),z+.055), r*.22,r*.20,.030) for k in (-2,-1,0,1,2)], roof, res=.28); W.add(ell((x,.33,z+.06), r*.72,.075,.07), '#ffd9a0', res=.3)
    W.add(chan(x, wh+(rh-wh)*.34, z+.05, w*.075), '#fff4dc', res=.22); W.box((x,.10,z+.24), (w*.62,.20,.40), '#d8a878', 'wood')
def tudang(pts, s=1.0, seed=1):      # chùm hoa tử đằng rủ
    r = np.random.default_rng(seed)
    for k, c in enumerate(('#b49af0', '#cbb4ff', '#9680e0')): W.add([ell((x+r.uniform(-.03,.03),y-.07*j*s,z+r.uniform(-.02,.03)), (.070-.011*j)*s,.052*s,(.060-.009*j)*s) for i, (x, y, z) in enumerate(pts) if i % 3 == k for j in range(4)], c, 'foliage', res=.24)
# ═════ a · Vườn Cún
W.zone('a')
GX, GZ = -2.15, -2.55; GY = .97      # cổng gỗ tròn
W.add(tube([(GX+1.02*math.cos(a), GY+1.02*math.sin(a), GZ) for a in np.linspace(-1.21,math.pi+1.21,28)], .105), GOI, 'wood', res=.5)
W.add(tube([(GX+.90*math.cos(a), GY+.90*math.sin(a), GZ+.075) for a in np.linspace(-1.21,math.pi+1.21,24)], .032), CR, 'trim', res=.3)
for s in (-1, 1): W.box((GX+s*1.20,.72,GZ), (.20,1.44,.20), '#4f94b0', 'wood'); W.add(ball((GX+s*1.20,1.54,GZ), .12), YE, res=.4); W.block(GX+s*1.12, GZ, .24, .16); W.add(chan(GX+s*1.20, 1.10, GZ+.105, .062), CR, res=.22)
W.sign('Vườn Cún', (GX, 2.18, GZ+.10), 1.30, .36, bg='#3f86a6'); climb(W, [(GX+1.10*math.cos(a), GY+1.10*math.sin(a), GZ+.04) for a in np.linspace(.15,.95,6)]+[(GX+1.10*math.cos(a), GY+1.10*math.sin(a), GZ+.04) for a in np.linspace(2.2,3.3,8)], .13, '#c8a8ff', n=3)
W.paving(GX-.62, GX+.62, -4.2, -1.75, 'paving', '#f4e6d4')
W.fence(GX-1.35, GZ, -6.4, GZ, 'picket', '#fff6ea'); W.fence(GX+1.40, GZ-.55, 1.55, GZ-.55, 'picket', '#fff6ea')
nhacun(3.05, -2.75, 1.95, 1.5, 1.12, 2.15); nhacun(5.15, -3.5, 1.5, 1.3, .95, 1.75, wall='#ffe6a8', roof='#6f9cd0', ridge='#4a78b0'); nhacun(.55, -5.4, 1.7, 1.4, 1.05, 1.95, wall='#e4d4fa', roof='#58a8a4', ridge='#3f8480')
# ghế dài thấp để giỏ dép, hạt nằm dưới gầm
HX, HZ = -.02, -1.28
W.box((HX,.265,HZ), (1.62,.05,.44), '#d8a26c', 'wood'); [W.box((HX+s*.70,.12,HZ), (.09,.24,.36), '#4a8cac', 'wood') for s in (-1,1)]; W.box((HX,.20,HZ-.14), (1.34,.05,.04), '#4a8cac', 'wood')
W.block(HX, HZ, .81, .22); W.clear(HX-.95, HX+.95, HZ-.45, HZ+.55); W.mark('ghegio', HX-.50, .29, HZ); W.mark('ghedep', HX+.05, .29, HZ+.05); W.mark('ghexuong', HX+.52, .29, HZ+.05); W.mark('gam', HX-.12, .045, HZ+.12)
# ổ nằm tròn của Pixie
OX, OZ = 1.34, -1.22
W.add([ring((OX,.050,OZ), .315, .062, n=24)], lambda P, n: mix('#4a94b8', '#8cc8dc', ss(np.sin(np.arctan2(P[:,2]-OZ, P[:,0]-OX)*12), .3, .7)*.6), res=.45); W.add([cyl((OX,.0,OZ), (OX,.040,OZ), .30, n=18)], CR, res=.4); W.deck(OX-.16, OX+.16, OZ-.16, OZ+.16, -.085); W.clear(OX-.5, OX+.5, OZ-.5, OZ+.5)
W.rug(OX+.02, OZ+.0, 1.5, 1.02, '#f0a07c', '#fff2dc', '#7a9cd8')
# vòi nước, chậu nước và bát ăn
VX, VZ = -3.75, -1.75
W.box((VX,.42,VZ), (.16,.84,.16), '#4f94b0', 'wood'); W.add([cap((VX,.70,VZ+.06), (VX,.70,VZ+.24), .028), cap((VX,.70,VZ+.24), (VX,.62,VZ+.27), .026), cap((VX-.07,.78,VZ+.12), (VX+.07,.78,VZ+.12), .018), cap((VX,.70,VZ+.12), (VX,.78,VZ+.12), .015)], '#f0b850', res=.5); W.add(ball((VX,.88,VZ), .10), CO, res=.5)
W.add(lathe([(0,0), (.30,0), (.36,.18), (.33,.18), (.28,.05), (0,.05)], (VX,0,VZ+.36)), '#f0785c', res=.6); W.add([cyl((VX,.13,VZ+.36), (VX,.138,VZ+.36), .315, n=24)], '#7ccbe4', res=.6); W.add([cyl((VX,.14,VZ+.29), (VX,.60,VZ+.27), .013)], '#bfeaf6', res=.4); W.block(VX, VZ+.2, .38, .36); W.clear(VX-.5, VX+.5, VZ-.2, VZ+.8)
for x, z, c, f in ((2.42,-1.95,'#5a9cd0','#c08058'), (2.90,-1.90,'#f29eb6','#8fd4e8')): W.add(lathe([(0,0), (.17,0), (.135,.10), (.115,.10), (.10,.04), (0,.04)], (x,0,z)), c, res=.35); W.add(ell((x,.075,z), .11,.035,.11), f, res=.35); W.add(chan(x, .052, z+.158, .032), CR, res=.22); W.block(x, z, .17); W.clear(x-.45, x+.45, z-.45, z+.45)
# đồ chơi vận động: vòng nhảy, ống chui, cọc lượn, cầu dốc
JX, JZ = .55, -3.95
W.add([cap((JX+s*.62,0,JZ), (JX+s*.62,1.25,JZ), .045) for s in (-1,1)], '#4f94b0', 'wood', res=.4); W.add([ring((JX,.86,JZ), .42, .055, 'z', n=22)], lambda P, n: mix('#f0785c', '#fff6e4', np.sin(np.arctan2(P[:,1]-.86, P[:,0]-JX)*8) > 0), res=.4)
W.add([cap((JX+s*.62,.86,JZ), (JX+s*.47,.86,JZ), .025) for s in (-1,1)], CR, res=.4)
for k in range(6): W.add([cap((-5.6+.42*k,0,-3.4-.12*(k%2)), (-5.6+.42*k,.95,-3.4-.12*(k%2)), .035)], (CO, YE, '#5a9cd0')[k % 3], res=.4)
for k in range(6): W.add([cyl((4.10+.25*k,.40,-1.75), (4.35+.25*k,.40,-1.75), .415-.03*(k%2), n=18)], ('#5aa4d0', '#ffd468')[k % 2], res=.5)
W.add([cyl((4.075,.40,-1.75), (4.098,.40,-1.75), .31, n=18)], '#4a4a78', res=.5); W.add([ring((4.09,.40,-1.75), .36, .055, 'x', n=16)], CO, res=.25)
W.block(4.83, -1.75, .80, .42); W.clear(4.0, 5.7, -2.2, -1.3)
for x, z, r, c, c1 in ((-3.30,-.75,.13,CO,CR), (2.05,-.72,.12,'#5a9cd0',YE), (-2.95,-1.15,.15,YE,'#f0785c'), (3.62,-1.15,.14,'#8f7cd0',CR)): W.add(ball((x,r,z), r), lambda P, n, c=c, c1=c1, r=r: mix(c, c1, np.abs(P[:,1]-r+.3*(P[:,0]-P[:,0].mean())) < r*.24), res=.45); W.block(x, z, r)
for k, (x, z) in enumerate(((-1.45,-.62), (-1.05,-.78), (-.62,-.60), (.30,-.62), (.72,-.72))): W.add(chan(x, .014, z, .085, True), '#d8c49c', res=.22)
W.bunting((GX+1.2,1.62,GZ), (2.15,1.62,-2.75), 13, .34, ('#f0785c','#ffd85a','#6fb0e4','#a894dc','#82c086'))
pt(W, -3.10, -2.10, .2, .3, '#4a88a6', fl='#ffd85a'); W.clear(1.4, 4.2, -2.8, -1.3); pt(W, 4.25, -2.55, .2, .3, '#f0a070', fl='#c8a8ff'); shr(W, -5.0, -1.45, .5, fl='#c8a8ff'); shr(W, -.55, -2.62, .36, fl='#d8c0ff')
W.tree(-4.7, -4.3, 1.15); W.tree(2.0, -6.6, 1.25); W.tree(4.4, -5.8, 1.0); W.lamp(1.95, -3.35, 1.8, '#4f7a9c'); W.rock(-4.4, -.55, .18)
W.house(-1.9, -7.6, w=3.6, d=2.6, wh=2.0, rh=3.4, axis='x', wall=('plaster', '#fff0cc'), roof=('tiles', '#8f9cd8'), ridge='#6a78b8'); W.window(-2.7, 1.15, -7.6, .75, .75, shutters='#458a88'); W.window(-1.2, 1.15, -7.6, .75, .75, shutters='#458a88')
# ═════ b · hiên nhà Doozie dưới giàn tử đằng
W.zone('b')
FX, FZ = .25, -3.05; HY = .16; ZF = -1.02
W.house(FX, FZ, w=4.5, d=2.4, wh=2.22, rh=3.25, axis='x', wall=('clapboard', '#e2f2f0'), roof=('slate', '#8c9ce0'), ridge='#6674b4', corner=CR, chimney=(1.6,-.2))
W.deck(FX-2.45, FX+2.45, FZ, ZF, HY); W.box((FX,HY/2,(FZ+ZF)/2), (4.9,HY,FZ*-1+ZF), '#f0d4ac', 'wood', 'deck'); W.box((FX+.15,.045,ZF+.17), (2.5,.09,.32), '#e8dccc', 'stone')
W.ramps = [[W.x0+FX-1.05, W.x0+FX+1.35, [[ZF+.42,0.0], [ZF-.02,HY]]]]
W.door(FX+.33, FZ, .92, 1.95, '#3c80a6'); W.window(FX-1.35, 1.45, FZ, 1.05, .85, shutters='#f0987c', glow=True); W.window(FX+1.55, 1.40, FZ, .72, .88, shutters='#f0987c', glow=True); W.flowerbox(FX+1.55, .88, FZ+.12, .85)
for x in (-2.3, -.78 if 0 else -2.3, 2.3): W.cyl((FX+x,HY,ZF-.12), .075, 1.92, CR, prof='trim'); W.block(FX+x, ZF-.12, .11)
W.box((FX,2.12,ZF-.12), (4.95,.13,.12), CR, 'trim'); [W.box((FX-2.2+.55*k,2.21,(FZ+ZF)/2+.05), (.07,.07,2.05), '#f0dcc0', 'trim') for k in range(9)]
climb(W, line((FX-2.4,2.28,ZF-.08), (FX+2.4,2.28,ZF-.08), 13), .15, '#cbb4ff', n=2); climb(W, line((FX+2.32,2.1,ZF-.05), (FX+2.34,.7,ZF-.03), 7), .11, '#cbb4ff', n=2)
tudang([(FX-2.15+.31*k, 2.05-.05*(k%2), ZF-.02+.03*(k%3)) for k in range(15) if k not in (6,7,8)], 1.0, 4)
W.fence(FX-2.2, ZF-.12, FX-1.62, ZF-.12, 'rail', CR)
W.clear(FX-2.7, FX+2.7, FZ-.2, ZF+.75)
# kệ cao cất giỏ dép
KX, KZ = -1.02, -2.28
W.add([cap((KX+sx*.24,HY,KZ+sz*.16), (KX+sx*.20,HY+.68,KZ+sz*.13), .032) for sx in (-1,1) for sz in (-1,1)], '#3f86a6', 'wood', res=.5); W.box((KX,HY+.70,KZ), (.60,.05,.44), '#4f98b8', 'wood'); W.box((KX,HY+.26,KZ), (.48,.04,.32), '#4f98b8', 'wood')
W.books(KX-.16, HY+.28, KZ, 3, .8, lying=True); W.add(ell((KX+.10,HY+.36,KZ+.02), .10,.08,.09), '#ffd468', res=.5); W.block(KX, KZ, .30, .22); W.mark('kecao', KX, HY+.725, KZ)
W.rug(FX-.05, -1.62, 2.7, .98, '#a894dc', '#fff4e4', '#f0a07c', y=HY+.012)
stool(W, 1.52, -2.30, '#f0987c', .34); W.mark('dondo', 1.52, HY+.34, -2.30)
pt(W, FX-1.98, -2.66, .16, .26, '#f0987c', fl='#fff0b0')
W.add([cap((2.32,HY+.95,FZ+.06), (2.32,HY+.95,FZ+.12), .02)], BL) if 0 else None
hangpot(W, FX-1.35, 1.92, ZF-.25, '#f29eb6', '#4a88a6', .13, .22); hangpot(W, FX+1.62, 1.92, ZF-.25, '#ffd468', '#f0987c', .13, .22)
pt(W, 2.34, -2.72, .16, .26, '#4a88a6', fl='#ffd468'); W.block(2.34, -2.72, .18)
nhacun(4.55, -2.75, 1.55, 1.3, .98, 1.80, wall='#ffe6a8', roof='#f08c6c'); W.tree(-3.75, -3.5, 1.2); W.tree(4.0, -5.6, 1.15); W.tree(-5.2, -5.2, 1.0)
W.fence(-5.8, -2.35, -2.85, -2.35, 'picket', '#fff6ea'); W.fence(5.4, -3.1, 6.6, -3.1, 'picket', '#fff6ea')
pt(W, -2.62, -.85, .2, .3, '#4a88a6', fl='#ffd85a'); pt(W, 3.10, -.88, .2, .3, '#8a78c8', fl='#f8c0d0'); shr(W, -3.9, -1.0, .48, fl='#d8c0ff'); W.lamp(-3.05, -1.75, 1.8, '#4f7a9c')
W.add(ball((3.72,.14,-1.15), .14), lambda P, n: mix('#5a9cd0', CR, np.abs(P[:,1]-.14) < .03), res=.45); W.block(3.72, -1.15, .14)
# ═════ c · bãi cỏ có bảng vẽ chân cún
W.zone('c'); GX = 1.05
W.clear(2.2, 3.8, -1.5, -.2); W.clear(-2.0, .6, -2.3, -.4)
gia_sach(W, GX, -1.55, wood_=('#c8986c', '#946a54'), kieu='go')
BX, BZ = -2.15, -2.75      # bảng vẽ lớn, dấu chân cún nhiều màu
W.add([cap((BX+s*.62,0,BZ+.10), (BX+s*.46,2.0,BZ-.10), .040) for s in (-1,1)]+[cap((BX,0,BZ-.60), (BX,1.9,BZ-.12), .036)], '#4a8cac', 'wood', res=.5); W.box((BX,.52,BZ+.10), (1.75,.06,.16), '#4a8cac', 'wood')
W.box((BX,1.12,BZ+.04), (1.72,1.14,.06), '#d8a26c', 'wood'); W.box((BX,1.12,BZ+.065), (1.58,1.00,.04), '#fffdf2')
for x, y, s, c in ((-.52,.26,.155,'#f0785c'), (-.06,.20,.120,'#5a9cd0'), (.44,.28,.150,'#a07ce0'), (-.30,-.20,.130,'#58b08c'), (.16,-.22,.155,'#f6b43c'), (.58,-.18,.115,'#f07aa8'), (-.62,-.26,.085,'#5a9cd0')): W.add(chan(BX+x, 1.12+y, BZ+.090, s), c, res=.26)
for k, c in enumerate(('#f0785c', '#5a9cd0', '#f6b43c', '#a07ce0')): x = BX-.54+.36*k; W.add([cyl((x,.55,BZ+.115), (x,.66,BZ+.115), .058)], CR, res=.4); W.add([cyl((x,.655,BZ+.115), (x,.668,BZ+.115), .050)], c, res=.4)
W.block(BX, BZ, .90, .40); W.clear(BX-1.0, BX+1.0, BZ-.5, BZ+.5)
for k, (x, z) in enumerate(((-3.05,-1.95), (-2.70,-1.62), (-2.28,-1.80), (-1.10,-2.35), (-.70,-2.05))): W.add(chan(x, .014, z, .10, True), ('#f0785c', '#5a9cd0', '#f6b43c', '#a07ce0', '#58b08c')[k], res=.22)
nhacun(4.25, -2.95, 1.6, 1.3, .98, 1.82, wall='#cfeae4', roof='#8c9ce0', ridge='#6674b4'); nhacun(-4.55, -3.5, 1.5, 1.3, .95, 1.75, wall='#ffe0cc', roof='#58a8a4', ridge='#3f8480')
AX, AZ = .55, -4.05      # cầu dốc hai mái cho cún chạy
W.add([box((AX+s*.48,.42,AZ), .60,.035,.38,.01,(0,0,-s*38)) for s in (-1,1)], lambda P, n: mix('#5aa4d0', '#ffd468', np.abs(P[:,1]) < .26), 'wood', res=.6); W.add([cap((AX+s*(.18+.22*k),.72-.172*k+.045,AZ-.34), (AX+s*(.18+.22*k),.72-.172*k+.045,AZ+.34), .018) for s in (-1,1) for k in range(4)], CR, res=.4); W.block(AX, AZ, 1.0, .42)
W.house(-.9, -7.4, w=3.8, d=2.8, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#fff0cc'), roof=('tiles', '#e88c84'), ridge='#c0645a'); W.window(-1.8, 1.2, -7.4, .75, .75, shutters='#458a88', glow=True); W.door(-.1, -7.4, .85, 1.75, '#3f8fa8')
W.fence(-3.7, -3.75, -1.0, -3.75, 'picket', '#fff6ea'); W.fence(1.9, -3.55, 3.3, -3.55, 'picket', '#fff6ea')
W.lamp(-3.55, -2.35, 2.05, '#4f7a9c'); W.lamp(3.25, -2.70, 2.05, '#4f7a9c'); bulbline(W, (-3.55,2.10,-2.35), (3.25,2.10,-2.70), 12, .30)
for k in range(5): W.add([cap((5.2+.36*k,0,-2.3-.12*(k%2)), (5.2+.36*k,.95,-2.3-.12*(k%2)), .034)], (CO, YE, '#5a9cd0')[k % 3], res=.4)
W.tree(2.7, -5.6, 1.2); W.tree(-5.6, -5.2, 1.15); W.tree(6.3, -4.6, 1.1); pt(W, 3.75, -1.0, .2, .3, '#4a88a6', fl='#ffd85a'); shr(W, -4.4, -1.2, .46, fl='#d8c0ff'); shr(W, 5.2, -1.1, .46, fl='#fff0b0'); shr(W, -.55, -3.1, .36, fl='#c8a8ff')
W.add(ball((-3.55,.15,-1.05), .15), lambda P, n: mix('#f0785c', CR, np.abs(P[:,1]-.15) < .032), res=.45); W.block(-3.55, -1.05, .15)
W.zone('all', 0); forest_dry(W, .8, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
