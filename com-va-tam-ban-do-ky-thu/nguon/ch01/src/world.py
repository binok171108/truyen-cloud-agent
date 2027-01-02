# Chương 1 · Tấm bản đồ trắng.  a: phòng gác của Cốm (x -12), viết trong nha_com.py · b: bếp nhà Cốm, ốp gạch men xanh ngọc (x 0) · c: mặt tiền nhà Cốm, cổng vòm hoa giấy, cây to (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from worldlib import *
from lite import *
from kitchen import potrail, fridge, hood, tilewall, jars, bowl, board, vegbasket
from deco import stove, counter, bike as xedap
from nha_com import phong_com
W = World('/home/user/book/ch01', zones=dict(a=-12, b=0, c=12), theme='meadow', seed=101, path='stones', theme_over=dict(flowers=dict(pink=1.3, daisy=1.3, butter=1.0, blue=.7, lavender=.4)))
track(W); small(W, 1.0)
KEM, GO, GOD, LAM, NGOC, SAN_, VANG = '#fffaf0', '#e2b886', '#b98a62', '#4a88a6', '#458a88', '#f0826c', '#f6c65c'
# ═════ a · phòng gác của Cốm. Rèm, cánh cửa sổ, gấu, chăn, bóng bay là đồ động (src/props.py)
W.zone('a'); phong_com(W, rem=False, canh=False, gau=False, chan=False, bong=None)
pt(W, -3.25, -.62, .2, .3, '#4a88a6', fl='#f29eb6'); pt(W, 3.25, -.62, .2, .3, '#f0a878', fl='#fff0b0'); shr(W, -4.0, -1.2, .5, fl='#f8c0d0'); shr(W, 3.95, -1.35, .46, fl='#fff0b0')
W.tree(-5.6, -6.2, .95); W.tree(4.6, -6.4, .85); W.fence(-6.3, -2.2, -3.2, -2.2)
# ═════ khoảng nối a–b: dây phơi, luống hoa, bụi cây
W.zone('all', -6.0)
W.add([cyl((s*1.15,0,-2.0),(s*1.15,1.55,-2.0),.045,n=10) for s in (-1,1)]+[cyl((s*1.15-.24,1.50,-2.0),(s*1.15+.24,1.50,-2.0),.03,n=8) for s in (-1,1)], GO, 'wood', res=1); W.add(tube([(-1.15+2.3*t,1.50-.10*math.sin(math.pi*t),-2.0) for t in np.linspace(0,1,7)], .008), KEM, res=.3); [W.block(s*1.15, -2.0, .08) for s in (-1,1)]
for k, (x, w, h, c) in enumerate(((-.78,.40,.50,'#f7b4b0'),(-.28,.34,.62,'#fffaf0'),(.20,.40,.46,'#a4d0e0'),(.72,.42,.56,'#fbd98a'))):
    y = 1.50-.10*math.sin(math.pi*(x+1.15)/2.3); V_ = [(x-w/2+w*i/6, y-h*j/2, -2.0+.03*math.sin(i*1.4+k)*j) for j in range(3) for i in range(7)]; F_ = [(j*7+i, (j+1)*7+i, (j+1)*7+i+1, j*7+i+1) for j in range(2) for i in range(6)]; W.mesh(V_, F_, c, bake=False, smooth_=True, flip_to=(0,0,1)); W.mesh(V_, F_, c, bake=False, smooth_=True, flip_to=(0,0,-1))
wbasket(W, .55, -1.45, .20, .20, '#d8a868', fill='#fffaf0'); shr(W, -2.0, -1.3, .42, fl='#f29eb6'); W.tree(-.4, -6.0, 1.0); shr(W, 1.95, -1.25, .40, fl='#ffe08a')
# ═════ b · bếp
W.zone('b'); FZ, D = -.35, 2.75; ZB = FZ-D; F = .05
W.room(0, FZ, w=5.0, d=D, h=2.12, wall=('plaster', '#d6ecdf'), floor=('floortile', '#fff0dc'), roof=('tiles', '#ee8a62'), rtype='gable', rh=3.02, posts=KEM, beam=KEM, side=.62, oh=.34)
W.box((-1.75,3.0,-2.35), (.44,1.2,.44), '#eec0a8', 'stone', 'brick'); W.box((-1.75,3.62,-2.35), (.56,.10,.56), '#f3ece0', 'stone')
tilewall(W, -.55, 1.12, ZB, 3.7, .62, '#fffaf0', '#a8d8d4', .155)
stove(W, -1.75, -2.72, col='#4a88a6', top='#6c7c92', pipe=.86, w=.92); hood(W, -1.75, 1.62, ZB, 1.0, KEM, SAN_)
counter(W, -.45, -2.80, 1.55, .78, '#8cc4c0', KEM, .52, 3, VANG); counter(W, .98, -2.80, 1.15, .78, '#8cc4c0', KEM, .52, 2, VANG, sink=False)
W.window(-.40, 1.68, ZB, 1.05, .62, frame=KEM); W.flowerbox(-.40, 1.38, ZB+.16, 1.0); 
for s in (-1, 1):      # rèm lửng ca rô hai bên cửa sổ bếp
    V_ = [(-.40+s*(.66-.24*i/8), 2.06-.66*j/4, ZB+.09+.018*math.sin(i*2.6)) for j in range(5) for i in range(9)]; W.mesh(V_, [(j*9+i, (j+1)*9+i, (j+1)*9+i+1, j*9+i+1) for j in range(4) for i in range(8)], lambda P, n: mix('#f58c7c', '#fff4e4', ((np.floor(P[:,0]*18)+np.floor(P[:,1]*12)) % 2)*.75), bake=False, smooth_=True, flip_to=(0,0,1))
fridge(W, 2.03, -2.74, '#8fd0d4', 1.60, .74, .60)
W.wallshelf(1.0, 1.52, ZB, 1.05, 'jars', GO); W.wallshelf(1.0, 1.86, ZB, .95, 'plants', GO); potrail(W, -1.12, -1.1, 0, 0, '') if 0 else None
jars(W, 1.22, F+.78, -2.90); board(W, .72, F+.78, -2.78, .34, .22, 12); bowl(W, .30, F+.78, -2.86, .12, '#f2b84c', '#e8604c'); jug(W, -1.02, F+.78, -2.86, 1.2, '#f29eb6')
W.clock(1.72, 1.98, ZB, .15, '#f0826c'); W.picture(-2.12, 1.06, ZB, .01, .01, 'fruit') if 0 else None
# bàn ăn giữa bếp, hai khay nghiêng dựng thẻ hướng, khăn bàn
TX, TZ, TH = 0, -1.22, .54; W.table(TX, TZ, 1.86, .78, TH, id='banbep', col='#e8c090', leg=KEM); TY = F+TH
W.box((TX,TY+.004,TZ+.02), (1.12,.008,.80), '#fff2dc', 'prop', bake=False); W.box((TX,TY-.09,TZ+.415), (1.12,.20,.012), '#fff2dc', 'prop', bake=False); [W.box((TX,TY-.09-.055*k,TZ+.424), (1.12,.020,.006), '#f58c7c', 'trim', bake=False) for k in (-1,0,1)]
for s in (-1, 1):
    W.add(box((0,.17,0), .135, .17, .012, .010), '#c89a6c', at=(TX+s*.70,TY,TZ-.02), yaw=0, res=.5) if 0 else W.box((TX+s*.70,TY+.155,TZ-.09), (.27,.33,.022), '#cfa070', 'prop', rot=(-25,0,0)); [W.box((TX+s*.70,TY+v*.906+.02*.42,TZ-.02-v*.423+.02*.906), (.27,.020,.045), GOD, 'prop', rot=(-25,0,0)) for v in (.015,.170)]
stool(W, -2.0, -.92, '#f0826c', .34, KEM)
_ = W.rug(0, -.98, 3.0, 1.0, '#8cc4c0', '#fff6e4', '#f6c65c')
hangpot(W, -2.02, 1.72, -.62, '#f29eb6'); hangpot(W, 2.02, 1.72, -.62, '#ffd85a')
for x in (-.75, .75): lampL(W, x, 1.72, -1.35, '#f0826c' if x < 0 else '#5fa8c0', .42)
vegbasket(W, 2.08, -1.55, 'mix', .20, .22, y=F); W.sack(-2.12, -1.55, .30); W.add([ell((-2.12,F+.32,-1.53), .10,.05,.09)], '#f4d8a0', res=.4)
pt(W, -2.98, -.60, .2, .3, '#f0a878', fl='#fff0b0'); pt(W, 2.98, -.60, .2, .3, '#4a88a6', fl='#f29eb6'); shr(W, -3.6, -1.6, .42, fl='#fff0b0')
W.house(1.7, -6.8, w=3.4, d=2.6, wh=2.1, rh=3.6, axis='x', wall=('plaster', '#fff2dc'), roof=('tiles', '#6fa8bc'), ridge='#4a7f98'); W.window(.9, 1.2, -6.8, .7, .75, shutters='#e8907a'); W.window(2.5, 1.2, -6.8, .7, .75, shutters='#e8907a'); W.tree(-4.2, -6.0, .95)
# ═════ khoảng nối b–c: vườn rau nhỏ, xe đạp, cây
W.zone('all', 6.0)
for k, (z, a, b) in enumerate(((-2.45,'#4fa04c','#b8e070'), (-1.70,'#5fa85c','#d0ec90'))):
    W.box((-.7,.07,z), (1.9,.14,.46), GOD, 'wood'); W.box((-.7,.13,z), (1.78,.06,.36), '#93705c'); W.block(-.7, z, .97, .25); W.clear(-1.75, .35, z-.3, z+.3)
    for i in range(5): W.add([ell((-1.42+.36*i+dx*.060,.22+.02*(i%2),z+dz*.05), .088,.080,.062) for dx, dz in (((-1,0),(1,0),(0,1)) if k else ((-1,0),(1,.6)))], lambda P, n, a=a, b=b: mix(a, b, ss(n[:,1], -.3, .9)), 'foliage', res=.24); (k and W.add([ball((-1.42+.36*i,.24,z+.115), .045) for i in range(5)], '#ee6a50', res=.2))
xedap(W, 1.35, 0, -1.55, .92, '#5fa8c0', yaw=8); W.block(1.35, -1.55, .55, .16); W.tree(1.7, -4.4, 1.2); W.tree(-1.5, -5.0, 1.1); shr(W, 2.3, -1.9, .42, fl='#f8c0d0')
# ═════ c · mặt tiền nhà Cốm
W.zone('c'); HX, HZ, HW, HD, WH, RH = -.70, -3.35, 4.7, 3.0, 2.12, 4.05; DXc = .20
W.house(HX, HZ, w=HW, d=HD, wh=WH, rh=RH, axis='z', wall=('plaster', '#fff4e0'), roof=('tiles', '#ee8a62'), front=False, chimney=(-1.35, -.4), oh=.42); W.obs.pop()
x0, x1 = HX-HW/2, HX+HW/2; a, b, top = DXc-.46, DXc+.46, 1.78; wal = ('plaster', '#fff4e0')
for P_ in ([(x0,0,HZ),(a,0,HZ),(a,top,HZ),(x0,top,HZ)], [(b,0,HZ),(x1,0,HZ),(x1,top,HZ),(b,top,HZ)], [(x0,top,HZ),(x1,top,HZ),(x1,WH,HZ),(HX,RH,HZ),(x0,WH,HZ)]): W.mesh(P_, [tuple(range(len(P_)))], '#fff0d8', 'propClean', wal[0], flip_to=(0,0,1))
W.block((x0+a)/2, HZ-HD/2, (a-x0)/2, HD/2+.05); W.block((x1+b)/2, HZ-HD/2, (x1-b)/2, HD/2+.05); W.block(HX, HZ-2.2, HW/2, .6)
# trong khung cửa: hành lang ấm, thảm, tranh; cánh cửa xanh mở ra
W.mesh([(a-.3,.02,HZ-1.5),(b+.3,.02,HZ-1.5),(b+.3,top+.2,HZ-1.5),(a-.3,top+.2,HZ-1.5)], [(0,1,2,3)], '#ffe6bc', 'propClean', flip_to=(0,0,1), bake=False); W.mesh([(a-.3,.29,HZ),(b+.3,.29,HZ),(b+.3,.29,HZ-1.5),(a-.3,.29,HZ-1.5)], [(0,1,2,3)], '#e2b886', 'propClean', flip_to=(0,1,0), bake=False)
for s, xx in ((1,a-.02), (-1,b+.02)): W.mesh([(xx,.02,HZ),(xx,.02,HZ-1.5),(xx,top,HZ-1.5),(xx,top,HZ)], [(0,1,2,3)], '#f8dcae', 'propClean', flip_to=(s,0,0), bake=False)
W.picture(DXc+.05, 1.25, HZ-1.48, .36, .30, 'hill', frame=KEM)
for c_, s_ in (((a-.05,top/2+.05,HZ+.03), (.10,top+.1,.10)), ((b+.05,top/2+.05,HZ+.03), (.10,top+.1,.10)), ((DXc,top+.05,HZ+.03), (1.14,.12,.12))): W.box(c_, s_, KEM, 'trim')
W.box((a-.02,.29+.74,HZ+.44), (.05,1.46,.84), '#4a94ac', 'trim'); [W.box((a+.010,.29+.74+q*.36,HZ+.44), (.012,.52,.60), '#8cc4d4', 'trim') for q in (-1,1)]; W.ball((a+.03,1.0,HZ+.78), .035, VANG, res=.3)
W.deck(a-.05, b+.05, HZ-1.5, HZ+.02, .29); W.box((DXc,.10,HZ+.44), (1.50,.20,.52), '#efe6d6', 'stone'); W.box((DXc,.24,HZ+.20), (1.30,.10,.42), '#f6eee0', 'stone'); W.deck(DXc-.60, DXc+.60, HZ+.0, HZ+.70, .24)
W.ramps = [[W.x0+DXc-.72, W.x0+DXc+.72, [[HZ+1.10,0.0], [HZ+.62,.20], [HZ+.30,.29]]]]
W.awning(DXc, 2.12, HZ+.02, 1.5, .62, '#f0826c', KEM, .20, 7)
W.window(-2.05, 1.22, HZ, 1.0, .90, shutters='#5fa8b4', flowers=True); W.window(-2.05, 9, HZ, .1, .1) if 0 else None
W.add(ring((HX,2.92,HZ+.03), .42, .055, axis='z', n=26), KEM, 'trim', res=.4); W.add(cyl((HX,2.92,HZ+.005), (HX,2.92,HZ+.03), .41, n=26), lambda P, n: mix('#9cd0ec', '#e8f6fc', ss(P[:,1], 2.6, 3.2)), 'trim', res=1); W.box((HX,2.92,HZ+.035), (.03,.82,.03), KEM, 'trim'); W.box((HX,2.92,HZ+.035), (.82,.03,.03), KEM, 'trim')
for s in (-1, 1): W.mesh([(HX+s*.40,3.10,HZ+.034),(HX+s*.10,3.32,HZ+.034),(HX+s*.24,2.95,HZ+.034),(HX+s*.40,2.72,HZ+.034)], [(0,1,2,3)], '#ffd97c', 'trim', flip_to=(0,0,1), bake=False)
W.flowerbox(HX, 2.36, HZ+.16, .96)
climb(W, line((x1-.05,.2,HZ+.10), (x1-.02,2.0,HZ+.10), 8)+line((x1-.10,2.05,HZ+.12), (x1-.75,2.30,HZ+.12), 4), .15, '#ffd85a', n=3)
shr(W, -2.75, HZ+.50, .42, fl='#f29eb6'); shr(W, -1.35, HZ+.50, .36, fl='#fff0b0'); shr(W, 1.20, HZ+.45, .34, fl='#f8c0d0')
# lối đá từ cửa ra cổng
for k in range(5): W.add(ell((DXc+.06*math.sin(k*2.1),.012,-2.02+.27*k), .27,.028,.115), '#f3ece0', 'stone', res=.42); 
W.clear(DXc-.42, DXc+.42, -2.7, -.3)
# hàng rào trắng, cổng vòm hoa giấy, thùng thư
FZc, G0, G1 = -.66, DXc-.70, DXc+.70; W.fence(-4.5, FZc, G0-.06, FZc); W.fence(G1+.06, FZc, 4.7, FZc)
W.add([cyl((q,0,FZc+dz), (q,1.72,FZc+dz), .045, n=10) for q in (G0,G1) for dz in (-.13,.13)], KEM, 'trim', res=1); [W.box((q,.32+.28*k,FZc), (.03,.03,.26), KEM, 'trim') for q in (G0,G1) for k in range(5)]
for dz in (-.13, .13): W.add(tube([(DXc+.70*math.cos(t),1.72+.60*math.sin(t),FZc+dz) for t in np.linspace(0,math.pi,11)], .040), KEM, 'trim', res=.35)
for t in np.linspace(.25, math.pi-.25, 7): W.box((DXc+.70*math.cos(t),1.72+.60*math.sin(t),FZc), (.03,.03,.26), KEM, 'trim')
climb(W, [(DXc+.72*math.cos(t),1.76+.64*math.sin(t),FZc+.08) for t in np.linspace(0,math.pi,12)], .155, '#ee5f9c', n=3); climb(W, line((G0-.02,1.65,FZc+.10), (G0-.05,.25,FZc+.10), 7), .115, '#f58ab8', n=3); climb(W, line((G1+.02,1.65,FZc+.10), (G1+.06,.55,FZc+.10), 6), .115, '#f58ab8', n=3)
for q in (G0, G1): W.block(q, FZc, .10, .20)
W.sign('Nhà Cốm', (DXc, 2.62, FZc+.20), .96, .28, bg='#4a88a6'); W.add([cap((DXc+s*.36,2.20,FZc+.12), (DXc+s*.36,2.62,FZc+.14), .018) for s in (-1,1)], KEM, res=.3)
MX = G0-.42; W.cyl((MX,0,FZc+.26), .035, .66, GO, prof='wood', res=.35); W.add([box((MX,.76,FZc+.26), .10,.085,.15,.02), cyl((MX,.83,FZc+.11), (MX,.83,FZc+.41), .10, n=16)], '#f0826c', res=.8); W.box((MX+.112,.88,FZc+.22), (.012,.15,.03), VANG); W.box((MX,.80,FZc+.415), (.13,.03,.012), KEM, 'trim'); W.block(MX, FZc+.26, .10)
# cây to bên phải, xích đu (bàn đu là prop), ghế, luống hoa
CX, CZ = 3.35, -2.35; y = 0; W.tree(CX, CZ, 1.62); W.trees.append((W.x0+CX-1.0, .55, CZ+.2, 1.0)); W.trees.append((W.x0+CX+1.05, .45, CZ+.1, 1.05)); W.add([cyl((CX-.05,1.95,CZ+.12), (CX-1.35,2.18,CZ+.45), .095,.05, n=9)], '#b08c74', 'wood', res=1)
pt(W, -1.35, -.95, .17, .26, '#4a88a6', fl='#ffd85a'); pt(W, 1.75, -.98, .18, .28, '#f0a878', fl='#f29eb6'); shr(W, 2.55, -1.15, .34, fl='#f0688c') ; shr(W, -4.0, -1.35, .46, fl='#f8c0d0'); shr(W, 5.3, -1.4, .5, fl='#fff0b0')
W.house(6.6, -7.2, w=3.2, d=2.8, wh=2.1, rh=3.6, axis='x', wall=('plaster', '#d6ecdf'), roof=('tiles', '#6fa8bc'), ridge='#4a7f98'); W.window(6.6, 1.2, -7.2, .8, .8, shutters='#e8907a'); W.tree(-4.6, -5.0, 1.25); W.tree(8.2, -4.2, 1.2); W.lamp(5.0, -1.9, 1.9, '#4f7a8c')
W.zone('all', 0); forest_dry(W, 1.0, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
