# Chương 2 · Có công mài sắt.  a: sân trường làng, góc bà cụ mài sắt và bàn học dưới giàn hoa giấy (x -12) · b: bậc thềm nhà mát dưới cây phượng (x 0) · c: vườn trường, luống rau và chum nước, Cuốn Sách Cổ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch02', zones=dict(a=-12, b=0, c=12), theme='meadow', seed=22, path='brick', theme_over=dict(leaf=['#3f9468', '#6cb45c', '#a0cc5c', '#cfe888'], flowers=dict(butter=1.2, pink=.8, daisy=1.2, blue=.5)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#a8785c'
def phuong(x, z, s=1.0, n=26, seed=3):      # cây phượng vĩ: tán xòe, hoa đỏ
    y = W.h(W.x0+x, z); r = np.random.default_rng(seed)
    W.add([cyl((x,y-.1,z), (x+.05*s,y+1.25*s,z), .20*s,.14*s, n=14)]+[cap((x+.05*s,y+1.2*s,z), (x+dx*s,y+2.0*s,z+dz*s), .11*s,.05*s) for dx, dz in ((-1.0,.1),(1.0,.0),(.1,-.5),(-.4,.4),(.6,.35))], lambda P, n: mix('#8a7068', '#c0a088', ss(n[:,0]*-.5+n[:,2]*.5, -.3, .8)), 'wood', res=.5)
    for dx, dy, dz, q in ((-1.15,2.05,0,1.0), (1.15,2.1,0,1.0), (0,2.35,-.2,1.15), (-.5,2.2,.35,.85), (.6,2.25,.35,.85)): W.trees.append((W.x0+x+dx*s, y+(dy-.80*q)*s, z+dz*s, q*s*.92))
    pts = [(x+r.uniform(-1.9,1.9)*s, y+(2.15+r.uniform(-.15,.55))*s, z+r.uniform(.55,.95)*s) for _ in range(n)]
    for k in range(3): bloom(W, pts[k::3], (.085+.015*k)*s, ('#f0503c', '#ff7a4c', '#e83c48')[k], 'foliage')
    W.block(x, z, .24*s); W.clear(x-.3, x+.3, z-.3, z+.3)
# ═════ a · sân trường
W.zone('a')
W.house(.2, -5.4, w=6.6, d=3.0, wh=2.35, rh=3.75, axis='x', wall=('plaster', '#fff0cc'), roof=('curvedtile', '#e88a70'), ridge='#c05c50', base='#dcd4c4')
for x in (-2.4, -1.1, 1.5, 2.8): W.window(x, 1.35, -5.4, .8, .95, shutters='#3f8fa8')
W.door(.2, -5.4, .95, 1.95, '#3c80a6'); W.sign('Trường Làng', (.2, 2.32, -5.10), 1.7, .34, bg='#3f8fa8')
W.paving(-3.4, 3.8, -4.6, -2.7, 'paving', '#f6e2cc')
W.flowerbox(-1.75, .84, -5.28, 2.2); W.flowerbox(2.15, .84, -5.28, 2.2)
# cột cờ hoa và trống trường trên giá
TX, TZ = -3.35, -2.95; W.add([cap((TX+s*.42,0,TZ), (TX+s*.30,.98,TZ), .035) for s in (-1,1)]+[cap((TX-.42,.30,TZ), (TX+.42,.30,TZ), .025), cap((TX-.32,1.0,TZ), (TX+.32,1.0,TZ), .03)], '#a8745a', 'wood', res=.4)
W.add([cyl((TX,.66,TZ-.24), (TX,.66,TZ+.24), .29, n=22)], lambda P, n: mix('#d8483c', '#f07a5c', ss(np.sin(np.arctan2(P[:,1]-.66, P[:,0]-TX-W.x0*(np.abs(P[:,0]).mean()>8))*12), -.4, .8)), res=.6); W.add([cyl((TX,.66,TZ+.235), (TX,.66,TZ+.25), .27, n=22)], '#fff2d4', res=.6); dots(W, [(TX+.265*math.cos(a), .66+.265*math.sin(a), TZ+.255) for a in np.arange(0,6.2,.42)], .014, YE); W.block(TX, TZ, .45, .3); W.clear(TX-.5, TX+.5, TZ-.4, TZ+.4)
phuong(3.95, -3.3, 1.05, 26, 5)
# góc bà cụ: tảng đá mài mặt nghiêng, ghế đẩu, thúng đồ khâu, khay nước, nón lá
SX, SZ = -1.15, -1.05
W.clay([([ell((0,.12,0), .47,.22,.27), ell((-.27,.08,.05), .24,.15,.20), ell((.29,.07,.03), .22,.14,.20)], lambda P, n: mix(mix('#8fa0b4', '#d8dee0', ss(n[:,1]*.8+n[:,2]*.4, -.5, .8)), '#a8b8c4', ss(nz3(P, 7), .1, .8)*.5)), (box((0,.315,.02), .38,.030,.155,.026,(5,0,0)), lambda P, n: mix('#b8c4cc', '#eef2ee', ss(np.sin(P[:,0]*70+nz3(P,9)*2), -.6, .9)*.5+.35))], (SX, 0, SZ), voxel=.018, tris=1500); W.block(SX, SZ, .48, .27); W.clear(SX-.8, SX+.8, SZ-.6, SZ+.5); W.mark('damai', SX, .347, SZ+.03)
stool(W, SX-.05, SZ-.62, '#b8845c', .24); W.obs.pop(); W.deck(SX-.42, SX+.36, SZ-.92, SZ-.36, -.17)      # chỗ bà cụ ngồi sau tảng đá
wbasket(W, SX-.98, SZ-.42, .20, .19, '#d8a868', fill='#f29eb6'); W.block(SX-.98, SZ-.42, .2)
W.add([cyl((SX-.98,.20,SZ-.42), (SX-.98,.21,SZ-.42), .19)], '#fff0d8', res=.4); W.add([cyl((SX-1.06+.10*k,.21,SZ-.40+.03*k), (SX-1.06+.10*k,.29,SZ-.40+.03*k), .038) for k in range(3)], CO, res=.3)
W.box((SX+1.02,.17,SZ-.55), (.40,.34,.34), '#c89468', 'wood'); jug(W, SX+.95, .34, SZ-.58, 1.0, '#5fa6b8'); W.add([cyl((SX+1.10,.34,SZ-.50), (SX+1.10,.40,SZ-.50), .038, .045)], CR, res=.35); W.block(SX+1.02, SZ-.55, .22, .2)
W.add([cyl((SX-1.5,.012,SZ+.02), (SX-1.5,.15,SZ+.02), .25, .006, n=22)], lambda P, n: mix('#f6dfa4', '#d8b070', (np.sin(P[:,1]*190) > .2)*.55), res=.5)
# giàn hoa giấy che bàn học của Tí
DX, DZ = 2.05, -1.55
W.add([cap((DX+sx*1.0,0,DZ+sz), (DX+sx*1.0,1.92,DZ+sz), .042) for sx in (-1,1) for sz in (-.62,.42)]+[cap((DX-1.2,1.94,DZ+sz), (DX+1.2,1.94,DZ+sz), .036) for sz in (-.62,.42)]+[cap((DX-1.1+.44*k,2.0,DZ-.85), (DX-1.1+.44*k,2.0,DZ+.62), .024) for k in range(6)], '#c89c78', 'wood', res=.4)
for sx in (-1, 1): W.block(DX+sx*1.0, DZ+.42, .07); W.block(DX+sx*1.0, DZ-.62, .07)
climb(W, line((DX-1.2,2.08,DZ+.45), (DX+1.2,2.08,DZ+.45), 9)+line((DX-1.1,2.12,DZ-.3), (DX+1.1,2.12,DZ-.3), 7), .17, '#f0609c', n=3); climb(W, line((DX+1.02,2.0,DZ+.45), (DX+1.04,.9,DZ+.47), 5), .10, '#f58ab8', n=2)
W.table(DX, DZ, 1.15, .56, .56, id='banti', col='#e0b07c'); W.box((DX+.28,.62,DZ-.05), (.34,.10,.24), '#5a9cb4'); W.box((DX+.28,.68,DZ-.05), (.30,.02,.21), CR); W.books(DX+.42, .675, DZ-.05, 3, .72, lying=True)
W.add(lathe([(.045,0), (.055,.12), (.045,.12), (.04,.02)], (DX-.44,.56,DZ-.14)), CO, res=.4); W.add([cap((DX-.44+a*.02,.60,DZ-.14), (DX-.44+a*.05,.78,DZ-.14+b*.02), .009) for a, b in ((-1,0),(1,1),(0,-1))], YE, res=.3)
stool(W, DX, DZ+.62, '#4a88a6', .32) if 0 else None
W.box((DX-.03,.09,DZ-.58), (.62,.18,.42), '#4a88a6', 'wood'); W.deck(DX-.34, DX+.28, DZ-.80, DZ-.36, .18)
W.rug(DX, DZ+.15, 2.0, 1.1, '#f2b45c', '#fff2dc', '#4f9ab0')
W.lantern(DX-.55, 1.72, DZ+.42, .10); W.lantern(DX+.55, 1.72, DZ+.42, .10, '#f2b84c')
pt(W, -3.0, -.75, .2, .3, '#4a88a6', fl='#ffd85a'); pt(W, .45, -2.55, .2, .3, '#3f8fa8', fl='#f29eb6'); shr(W, -4.4, -1.2, .46, fl='#fff0b0'); shr(W, 4.1, -1.0, .44, fl='#f8c0d0'); W.fence(-6.2, -2.1, -4.3, -2.1); W.tree(-5.0, -3.6, 1.1)
W.bench(-.05, -2.75, 1.2, '#4a90b0', back=False) if 0 else None
# ═════ b · nhà mát tám cột nhỏ, bậc thềm dưới tán cây
W.zone('b')
FX, FZ = .1, -2.05; W.deck(FX-1.75, FX+1.75, FZ-1.0, FZ+.55, .20)
W.box((FX,.10,FZ-.22), (3.5,.20,1.55), '#ece4d4', 'stone', 'paving'); W.box((FX,.05,FZ+.72), (2.4,.10,.34), '#e0dccc', 'stone')
W.ramps = [[W.x0+FX-1.15, W.x0+FX+1.15, [[FZ+.95,0.0], [FZ+.55,.20]]]]
for sx in (-1, 1):
    for sz in (-.92, .48): W.cyl((FX+sx*1.55,.2,FZ+sz-.05), .085, 1.85, '#d8604c', prof='trim'); W.cyl((FX+sx*1.55,.2,FZ+sz-.05), .13, .10, '#f0ead8', prof='stone'); W.block(FX+sx*1.55, FZ+sz-.05, .12)
W.box((FX,2.08,FZ+.43), (3.4,.16,.14), CR, 'trim'); W.box((FX,2.08,FZ-.97), (3.4,.16,.14), CR, 'trim')
W._roof(FX-1.95, FX+1.95, FZ+.85, FZ-1.4, 2.16, 3.05, 'x', .3, 'curvedtile', '#5fa0b0', curve_=.7, ridge='#3f7f92')
W.fence(FX-1.5, FZ-.97, FX+1.5, FZ-.97, 'rail', '#e8a078'); W.sign('Nhà Mát', (FX, 1.86, FZ+.50), .86, .24, bg='#c8584c')
W.box((FX-.95,.42,FZ-.55), (.86,.05,.42), '#d8a878', 'wood'); [W.box((FX-.95+s*.34,.31,FZ-.55), (.06,.20,.34), BR) for s in (-1,1)]; W.block(FX-.95, FZ-.55, .44, .22); W.mark('banhien', FX-.95, .446, FZ-.55); jug(W, FX-1.22, .446, FZ-.62, .9, '#5fa6b8')
W.add([ell((FX+1.12,.27,FZ-.62), .16,.075,.16)], CO, res=.4); W.add([ell((FX+.72,.27,FZ-.68), .16,.075,.16)], '#5a9cb4', res=.4)
W.lantern(FX-.9, 1.80, FZ+.43, .10); W.lantern(FX+.9, 1.80, FZ+.43, .10)
phuong(-3.4, -2.6, 1.15, 28, 8); W.tree(3.9, -3.3, 1.2); W.tree(2.9, -5.2, 1.0); W.house(-1.2, -7.4, w=3.4, d=2.6, wh=2.0, rh=3.4, axis='x', wall=('plaster', '#f8e4c8'), roof=('tiles', '#e08c74')); W.window(-2.0, 1.1, -7.4, .7, .7, shutters='#458a88'); W.door(-.6, -7.4, .8, 1.7, '#4a8aa0')
W.bench(3.35, -1.35, 1.2, '#4a90b0'); pt(W, 2.25, -.95, .2, .3, '#4a88a6', fl='#ffd85a'); pt(W, -1.75, -.80, .18, .28, '#e8a878', fl='#f29eb6'); shr(W, -4.9, -1.0, .45, fl='#f8c0d0'); shr(W, 4.9, -1.2, .48, fl='#fff0b0'); W.rock(-2.6, -.5, .18); W.lamp(2.4, -3.0, 1.8, '#4f7a8c')
# ═════ c · vườn trường: luống rau, chum nước, vòm hoa, nhà kho nhỏ
W.zone('c'); GX = 1.05
gia_sach(W, GX, -1.55, wood_=('#c8986c', '#946a54'), kieu='tre')
for k, (x0, z) in enumerate(((-3.0,-2.55), (-3.0,-1.75))):
    W.box((x0,.07,z), (1.9,.14,.46), '#b08468', 'wood'); W.box((x0,.13,z), (1.78,.06,.36), '#8a6a5c'); W.block(x0, z, .97, .25); W.clear(x0-1.0, x0+1.0, z-.3, z+.3)
    for i in range(6): W.add([ell((x0-.75+.30*i+dx*.055,.22+.02*(i%2),z+dz*.05), .075,.075,.055) for dx, dz in ((-1,0),(1,0),(0,1))], (lambda P, n: mix('#4fa04c', '#b8e070', ss(n[:,1], -.3, .9))) if k else (lambda P, n: mix('#7a5aa8', '#d0a0e0', ss(n[:,1], -.3, .9))), 'foliage', res=.32)
W.add(lathe(curve([(0,0), (.17,0), (.29,.22), (.27,.46), (.19,.56), (.23,.60), (.19,.60), (0,.54)], 3), (-1.42,0,-2.75)), lambda P, n: mix('#8a5c4c', '#d09070', ss(n[:,0]*-.4+n[:,1]*.5+n[:,2]*.4, -.2, .9)), 'stone', res=.6); W.add([cyl((-1.42,.555,-2.75), (-1.42,.562,-2.75), .19)], '#7cc4dc', res=.5); W.block(-1.42, -2.75, .3); W.clear(-1.8, -1.05, -3.1, -2.4)
AX, AZ = 4.35, -2.7      # vòm cổng hoa
W.add([cap((AX+s*.62,0,AZ), (AX+s*.62,1.7,AZ), .04) for s in (-1,1)]+tube([(AX+.62*math.cos(a),1.7+.55*math.sin(a),AZ) for a in np.linspace(0,math.pi,8)], .035), CR, 'trim', res=.4); climb(W, [(AX+.64*math.cos(a),1.72+.58*math.sin(a),AZ+.03) for a in np.linspace(0,math.pi,11)]+line((AX-.63,1.6,AZ), (AX-.63,.3,AZ), 5)+line((AX+.63,1.6,AZ), (AX+.63,.6,AZ), 4), .13, '#f58ab8', n=3); [W.block(AX+s*.62, AZ, .1) for s in (-1,1)]
W.house(-1.6, -6.4, w=3.8, d=2.8, wh=2.1, rh=3.5, axis='x', wall=('clapboard', '#cfe6e4'), roof=('thatch', '#ffffff'), corner=CR, ridge='#d8b070'); W.window(-2.5, 1.2, -6.4, .75, .75, shutters='#e0895c', glow=True); W.door(-.8, -6.4, .85, 1.75, '#3f8fa8')
W.fence(2.2, -3.6, 3.4, -3.6, 'bamboo'); bam(W, 5.9, -3.2, 1.0, 5); W.tree(2.2, -5.4, 1.15); W.tree(-5.4, -3.6, 1.1); palm(W, 6.4, -5.2, 1.15)
pt(W, 4.05, -.95, .2, .3, '#4a88a6', fl='#ffd85a'); shr(W, -4.6, -.95, .42, fl='#f8c0d0'); shr(W, 5.3, -1.0, .45, fl='#fff0b0'); W.lamp(3.3, -2.55, 1.7, '#4f7a8c')
W.zone('all', 0); forest_dry(W, 1.0, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
