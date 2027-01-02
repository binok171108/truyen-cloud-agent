# Chương 6 · Bát mì của Bác Tanaka.  a: phòng gác của Cốm, mùa thu ngoài cửa sổ (x -12) · b: quán ramen mái ngói lam, tô mì khổng lồ trên nóc, rèm chàm, quầy hai nửa; góc rửa tay ngoài hiên (x 0) · c: bếp sau gạch men lam trắng, mái vòm, lò và nồi đồng, cửa sổ tròn giấy (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, '/home/user/book/ch01/src')
from worldlib import *
from worldlib import _sbox
from lite import *
from lite import _rug
import deco
from kitchen import potrail, fridge, jars, bowl, board, vegbasket
from nha_com import phong_com
W = World('/home/user/book/ch06', zones=dict(a=-12, b=0, c=12), theme='autumn', seed=606, path='board', theme_over=dict(leaf=['#8c6c9e', '#dc7a4c', '#f2a44c', '#fbd070'], flowers=dict(butter=1.1, daisy=1.1, lavender=.7, pink=.5)))
track(W); small(W, 1.0)
_k0 = W._keep; NOSH = [False]
TIET = dict(a=.48, b=.56, c=.56, all=.56)
def giam(ob, prof):      # món nặn dày lưới mà đứng nhỏ trong khung: rút bớt tam giác, giữ dáng và màu
    me = ob.data; t = sum(len(q.vertices)-2 for q in me.polygons)
    if prof not in ('prop', 'roof', 'wood', 'foliage') or t < 90 or DAY[0]: return
    bpy.ops.object.select_all(action='DESELECT'); m = ob.modifiers.new('d', 'DECIMATE'); m.ratio = TIET.get(W.zn, .66); m.use_collapse_triangulate = True; dg = bpy.context.evaluated_depsgraph_get(); n = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); ob.modifiers.clear(); ob.data = n
DAY = [False]
def _keep(ob, prof, tex, bake=True, zone=None):
    if not tex: giam(ob, prof)
    return _k0(ob, 'roofo' if NOSH[0] and prof in ('architecture', 'trim', 'roof', 'wood', 'prop') else prof, tex, bake, zone)      # vỏ phòng mở không hắt bóng gắt vào trong
W._keep = _keep
def sang(on): NOSH[0] = bool(on)
KEM, GO, GOD, LAM, CHAM, NGOC, SAN, VANG, HONG = '#fffaf0', '#e2b886', '#a8785c', '#4a88a6', '#3f78a8', '#458a88', '#f0826c', '#ffc84a', '#f29eb6'
def quad(x0, x1, y0, y1, z, col, prof='distant', d=1, **k): W.mesh([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)], [(0,1,2,3)], col, prof, flip_to=(0,0,d), bake=False, **k)
def luoi(x0, x1, y0, y1, z, col, nx=25, ny=10): W.mesh([(x0+(x1-x0)*i/nx, y0+(y1-y0)*j/ny, z) for j in range(ny+1) for i in range(nx+1)], [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)], col, 'distant', flip_to=(0,0,1), bake=False)
def vach(x, s, z0, z1, h, c0, c1): W.mesh([(x,.06,z0),(x,.06,z1),(x,h,z1),(x,h,z0)], [(0,1,2,3)], lambda P, n: mix(c0, c1, ss(P[:,1], 0, h)), 'distant', flip_to=(s,0,0), bake=False)
def rem(x0, x1, y1, y0, z, n, c, c2, hoa=None, lech=.02):      # rèm noren: n tấm vải rủ, xẻ tà, có sóng nhẹ
    w = (x1-x0)/n
    for k in range(n):
        a, b = x0+k*w+.012, x0+(k+1)*w-.012; V_ = [(a+(b-a)*i/6, y1-(y1-y0)*j/4, z+lech*math.sin(i*1.9+k*1.3)*(.3+j*.25)) for j in range(5) for i in range(7)]
        W.mesh(V_, [(j*7+i,(j+1)*7+i,(j+1)*7+i+1,j*7+i+1) for j in range(4) for i in range(6)], lambda P, m: mix(c, c2, ss(-P[:,1], -y0-(y1-y0)*.13, -y0-(y1-y0)*.10)), 'propClean', bake=False, smooth_=True, flip_to=(0,0,1)); 
        if hoa: hoa((a+b)/2, (y1+y0)/2+.01, z+.045, k)
def bathinh(x, y, z, s=1.0, c=KEM):      # hình bát mì bốc khói, mảng phẳng
    W.mesh([(x+s*.11*math.cos(a), y+s*.10*math.sin(a), z) for a in np.linspace(math.pi, 2*math.pi, 11)], [tuple(range(11))], c, 'trim', flip_to=(0,0,1), bake=False)
    for q in (-1, 0, 1): V_ = [(x+s*(q*.055+.012*math.sin(t*6)+e*.008), y+s*(.025+.085*t), z) for t in np.linspace(0,1,6) for e in (-1,1)]; W.mesh(V_, [(2*i,2*i+1,2*i+3,2*i+2) for i in range(5)], c, 'trim', flip_to=(0,0,1), bake=False)
def denl(x, y, z, r=.13, c='#f0705c'):      # đèn lồng giấy có gân
    W.add(lathe(curve([(r*.5,0),(r*.92,r*.45),(r,r*1.15),(r*.92,r*1.85),(r*.5,r*2.3)], 3), (x,y-r*1.15,z), n=18), lambda P, n: mix(c, '#ffc0a0', ss(np.sin(P[:,1]*105), .2, .9)*.45), 'prop', res=.9, bake=False); W.add([cyl((x,y+r*1.12,z),(x,y+r*1.28,z),r*.55,n=14), cyl((x,y-r*1.28,z),(x,y-r*1.12,z),r*.55,n=14)], '#4c4658', res=.8); W.add([cap((x,y+r*1.28,z),(x,y+r*1.28+.10,z),.008)], '#4c4658', res=.3)
def phong_(x, z, h=.9, c='#dc7a4c', n=5):      # cây phong nhỏ cành mảnh
    y = W.h(W.x0+x, z); W.add([cap((x,y,z),(x+.05,y+h*.55,z),.045,.03), cap((x+.05,y+h*.5,z),(x-.22,y+h*.9,z),.026,.014), cap((x+.05,y+h*.52,z),(x+.30,y+h*.95,z),.026,.014)], '#86665c', 'wood', res=.4)
    W.add([ell((x+a*.34,y+h*(.95+.16*b),z+.10*(k%2)), .30,.19,.24) for k, (a, b) in enumerate(((-1,.1),(-.35,.9),(.4,1.1),(1.05,.3),(.1,.1)))], lambda P, m: mix('#c8504c', '#fbb25c', ss(m[:,1]+nz3(P,7)*.7, -.4, .9)), 'foliage', res=.36); W.block(x, z, .14); W.clear(x-.2,x+.2,z-.2,z+.2)
def chau(x, z, r=.16, h=.26, col=LAM, fl=None, plant='#8cc25c', y=None): pt(W, x, z, r, h, col, fl=fl, plant=plant, y=y)
def nha_xa(x, z, c, rc, w=3.0): W.house(x, z, w=w, d=2.4, wh=1.9, rh=3.2, axis='x', wall=('plaster', c), roof=('curvedtile', rc), curve_=.5); W.window(x-.7, 1.1, z, .7, .7, shutters='#458a88'); W.door(x+.65, z, .75, 1.6, '#3c80a6')

# ═════ a · phòng gác của Cốm
F_A = .06
W.zone('a'); phong_com(W, ngoai='thu', ban=('but','den'), bong=None)
for bx, by, bz, H, c in ((2.24,F_A,-2.30,1.22,'#a98ae0'),): W.add(cap((bx,by,bz),(bx,by+H-.18,bz),.004), '#fff6e2', res=.25); W.add([ell((bx,by+H,bz),.135,.165,.135), cap((bx,by+H-.185,bz),(bx,by+H-.15,bz),.022,.008)], lambda P, n, c=c: mix(c, '#ffffff', ss(n[:,1]*.6+n[:,2]*.4-n[:,0]*.3, .55, 1)*.55), res=.5, bake=False)      # một quả bóng bay cạnh giá sách, không che cửa sổ
chau(3.3, -.62, .19, .29, '#4a88a6', fl='#ffd85a'); chau(-3.3, -.62, .19, .29, '#f0a878', fl='#fff0b0'); shr(W, -4.1, -1.3, .5, fl='#ffd88a', c=('#a8a24c','#f0c45c')); shr(W, 4.0, -1.4, .44, fl='#fff0b0', c=('#7c9c4c','#d8d464'))
W.tree(-5.8, -5.6, 1.05); W.tree(4.5, -6.0, .95); W.fence(-6.4, -2.2, -3.3, -2.2)
# ═════ vỉa hè nối a–b: lát đá, cột đèn, biển người đi bộ, thùng thư, cây ngân hạnh
W.zone('all', -7.6)
W.paving(-1.15, 1.25, -1.45, -.22, 'paving', '#f4ead8', y=.03); W.box((.05,.04,-.20), (2.5,.09,.12), '#e6dcc8', 'stone')
W.lamp(-.85, -1.05, 1.9, '#4f7a8c'); W.add([cyl((.0,0,-1.0),(.0,1.28,-1.0),.030,n=10)], '#8aa0b4', res=.8); W.add([box((.0,1.30,-.98), .20,.20,.014,.03)], '#4a88a6', res=.7); W.add([box((.0,1.30,-.962), .175,.175,.004,.02)], KEM, res=.5); W.add([box((.0,1.30,-.955), .165,.165,.004,.02)], '#4a88a6', res=.5)
W.add([ell((.01,1.415,-.945), .030,.030,.006), cap((.0,1.37,-.945),(-.005,1.28,-.945),.022), cap((0,1.28,-.945),(.055,1.19,-.945),.014), cap((0,1.28,-.945),(-.055,1.20,-.945),.014), cap((0,1.36,-.945),(.065,1.30,-.945),.011), cap((0,1.36,-.945),(-.055,1.30,-.945),.011)], KEM, 'trim', res=.4); W.block(.0, -1.0, .06)
W.add([cyl((.95,0,-1.05),(.95,.52,-1.05),.10,n=14)], '#e8705c', res=.8); W.add([box((.95,.68,-1.05), .17,.19,.14,.05)], '#f0826c', res=.7); W.box((.95,.75,-.905), (.20,.022,.01), '#4c4658', 'trim'); W.add([ell((.95,.87,-1.05), .18,.06,.15)], '#e8705c', res=.5); W.block(.95, -1.05, .2)
W.tree(-.1, -4.2, 1.15); shr(W, -1.3, -2.1, .46, fl='#ffd88a', c=('#a8a24c','#f0c45c')); shr(W, .55, -2.2, .5, c=('#b8604c','#f4a45c')); W.fence(-1.6, -2.6, 1.0, -2.6)

# ═════ b · quán ramen
W.zone('b'); FZ, BW, BD, BH = -.20, 7.5, 3.3, 2.34; ZB = FZ-BD; zw = ZB+.03
sang(1); W.room(0, FZ, w=BW, d=BD, h=BH, wall=('plaster', '#fff0d4'), floor=('floortile', '#fbeeda'), roof=('curvedtile', '#6ca4be'), rtype='gable', posts='#c8875c', beam='#c8875c', rh=3.25, oh=.42, side=.70, curve_=.55, ridge='#3f7896', ceiling='#f4dcb4'); sang(0)
# tô mì khổng lồ trên nóc: bát san hô viền kem, nước dùng, sợi mì, trứng, chả cá, hành, đôi đũa gắp mì
TX, TY, TZ = 0, 3.02, -1.25; W.box((TX,TY-.20,TZ+.1), (1.5,.34,1.0), '#c8875c', 'wood')
W.add(lathe(curve([(.30,0),(.34,.07),(.58,.20),(.80,.46),(.90,.74),(.86,.76)], 4), (TX,TY,TZ), n=24), lambda P, n: np.where((np.abs(P[:,1]-TY-.56) < .065)[:,None], mix('#fff6e4', '#3f78a8', ss(np.sin(np.arctan2(P[:,2]-TZ,P[:,0]-TX)*20), .0, .25)), mix('#e0604c', '#f4917c', ss(n[:,1]*.4+n[:,2]*.7, -.3, .9))), 'roof', res=1)
W.add([cyl((TX,TY+.66,TZ),(TX,TY+.685,TZ),.855,n=28)], '#f2b46a', 'roof', res=1)
W.add([ring((TX-.10+.05*math.cos(k*2.1),TY+.70+.035*(k%3),TZ+.18+.10*math.sin(k*1.7)), .16+.055*(k%4), .036, n=13) for k in range(6)], '#ffe49a', 'roof', res=.2)
W.add([ell((TX-.50,TY+.76,TZ+.34), .20,.10,.17,(0,0,10))], KEM, 'roof', res=.6); W.add([ell((TX-.50,TY+.815,TZ+.40), .10,.055,.085,(0,0,10))], '#ffb040', 'roof', res=.5)
W.add([cyl((TX+.50,TY+.72,TZ+.30),(TX+.52,TY+.80,TZ+.36),.20,n=14)], KEM, 'roof', res=1); W.add(tube([(TX+.51+.11*(1-t*.75)*math.cos(t*9),TY+.825+.10*(1-t*.75)*math.sin(t*9)*.35,TZ+.37+.10*(1-t*.75)*math.sin(t*9)*.9) for t in np.linspace(0,1,14)], .016), '#f07a9a', 'roof', res=.3)
W.add([ell((TX-.16+.14*k,TY+.78,TZ+.58-.03*(k%2)), .045,.030,.045) for k in range(4)], '#6cb04c', 'roof', res=.4); W.add([box((TX+.18,TY+1.0,TZ-.55), .22,.34,.02,.02,(14,0,-6))], '#3f6e5c', 'roof', res=.5)
W.add([cap((TX-.28+e*.055,TY+.92,TZ+.02),(TX+.92+e*.09,TY+1.34,TZ-.18),.030,.040) for e in (-1,1)], '#a8503c', 'roof', res=.5); W.add([cap((TX-.22+.03*k,TY+.97+.012*k,TZ+.03),(TX-.24+.035*k,TY+.70,TZ+.10),.019) for k in range(6)], '#ffe9a8', 'roof', res=.35); W.mark('tomi', TX, TY+.9, TZ)
W.sign('Quán Ramen', (0, 2.66, FZ+.56), 2.0, .40, bg='#3f78a8', fg='#fff6e2', edge='#c8875c')
# rèm chàm trước hiên, đèn lồng
rem(-3.45, 3.45, 2.20, 1.80, FZ+.05, 10, '#4a86b4', '#fff2dc', lambda x, y, z, k: bathinh(x, y-.02, z, .95) if k % 2 == 0 else W.mesh([(x+.075*math.cos(a),y+.075*math.sin(a),z) for a in np.linspace(0,2*math.pi,17)[:-1]], [tuple(range(16))], '#ffe0a0', 'trim', flip_to=(0,0,1), bake=False))
W.add([cap((-3.6,2.215,FZ+.05),(3.6,2.215,FZ+.05),.022)], GO, 'wood', res=.4); [denl(x, 1.98, FZ+.30, .145) for x in (-3.98, 3.98)]; [W.box((x,2.24,FZ+.18), (.05,.05,.36), '#c8875c', 'wood') for x in (-3.98,3.98)]
# tường sau: sơn kem ấm, chân ốp gạch ngọc, nẹp gỗ
luoi(-BW/2+.01, BW/2-.01, .06, BH-.02, ZB+.014, lambda P, n: mix(mix('#f6d2a4', '#fde6c4', ss(P[:,1], .5, 1.8)), '#e8bc8c', (ss(np.abs(P[:,0]-W.x0), BW/2-.6, BW/2)*.5+ss(P[:,1], BH-.5, BH)*.35).clip(0,.8)), 27, 9)
W.box((0,.52,zw), (BW-.02,.92,.03), '#8cc6c2', 'trim'); W.box((0,1.0,zw+.02), (BW-.02,.06,.07), '#c8875c', 'wood'); W.box((0,2.02,zw+.02), (BW-.02,.045,.05), '#c8875c', 'wood')
vach(-BW/2+.006, 1, ZB+.01, ZB+BD*.70-.02, BH-.02, '#f0c896', '#fbe0b8'); vach(BW/2-.006, -1, ZB+.01, ZB+BD*.70-.02, BH-.02, '#f4cfa0', '#fbe2bc')
# cửa xuống bếp ở giữa, rèm san hô, trong bếp sáng ấm
quad(-.50, .50, .06, 1.98, zw+.012, lambda P, n: mix('#e8a468', '#ffdca0', ss(P[:,1], .1, 1.6))); [W.box((s*.54,1.0,zw+.05), (.09,2.0,.12), '#c8875c', 'wood') for s in (-1,1)]; W.box((0,2.0,zw+.06), (1.24,.10,.14), '#c8875c', 'wood')
rem(-.48, .48, 1.94, 1.42, zw+.10, 3, '#ee7f68', '#fff2dc', lambda x, y, z, k: bathinh(x, y-.02, z, .85) if k == 1 else None)
# thẻ thực đơn bằng gỗ, tranh, kệ bát, mèo vẫy tay, lịch, quạt
for s in (-1, 1):
    for k in range(6):
        x = s*(.86+.235*k); W.add([box((x,1.76,zw+.03), .088,.205,.012,.012)], ('#fff0cc','#ffe2b0')[k % 2], res=.5); W.ball((x,1.925,zw+.046), .013, '#e8604c', res=.3); W.box((x,1.975,zw+.03), (.008,.05,.008), GOD)
        c = ('#f0826c','#f2b84c','#6cb07c','#4a88a6','#f29eb6','#c8875c')[(k+(s > 0)*2) % 6]; W.add([ell((x,1.80,zw+.045), .050,.034,.006)], c, res=.4); [W.box((x,1.72-.045*q,zw+.046), (.10-.03*(q == 2),.012,.004), '#a8785c', 'trim') for q in range(3)]
W.wallshelf(-2.86, 1.34, zw, 1.10, 'none' if 0 else 'jars'); W.wallshelf(2.86, 1.34, zw, 1.10, 'mix')
for k in range(4): [bowl(W, -1.95+.24*k, 1.20+.045*j, zw+.15, .095, ('#f0826c','#4a88a6','#f2b84c','#6cb07c')[k]) for j in range(1+k % 2)]
W.box((-1.58,1.19,zw+.14), (1.12,.03,.24), GO, 'wood'); W.box((1.55,1.19,zw+.14), (1.06,.03,.24), GO, 'wood')
# mèo vẫy tay (dáng tự nặn), lọ hoa, ấm trà trên kệ phải
mx_, mz_ = 1.20, zw+.15; W.clay([([ell((0,.085,0), .070,.085,.060), ell((0,.205,.004), .072,.062,.060), cap((-.045,.245,0),(-.058,.285,0),.022,.006), cap((.045,.245,0),(.058,.285,0),.022,.006), cap((.060,.12,.02),(.088,.235,.03),.022,.024)], KEM), ([ell((0,.145,.045), .050,.014,.022)], '#e8604c'), ([ell((-.028,.212,.058), .009,.011,.006), ell((.028,.212,.058), .009,.011,.006)], '#4a3a40'), ([ell((0,.085,.062), .030,.034,.008)], '#f2b84c')], (mx_,1.205,mz_), 0, voxel=.009, tris=700)
vaseL(W, 1.58, 1.205, zw+.14, '#5a9cb4', '#ffc04a', 1.0); W.teaset(1.92, 1.205, zw+.14, '#7cc0b8', .9) if 0 else jug(W, 1.90, 1.205, zw+.14, 1.1, '#f2b84c')
clockL(W, 3.30, 1.78, zw, .16, CHAM); deco.fan(W, -3.30, 1.72, zw+.03, .21, '#f27a6a', '#fff4dc')
# quầy hai nửa, mặt gỗ sáng, mặt trước nan ngọc; lối đi ở giữa
QX, QW, QZ, QD, QH = 1.585, 2.35, -1.72, .52, .56; F = .05
for s in (-1, 1):
    x = s*QX; W.box((x,F+QH/2-.02,QZ), (QW,QH-.04,QD), '#4f9a98', 'prop'); W.box((x,F+QH-.0225,QZ), (QW+.10,.045,QD+.12), '#f0cc98', 'wood'); W.box((x,F+.05,QZ+QD/2+.008), (QW+.02,.10,.03), '#c8875c', 'wood'); W.box((x,F+QH-.075,QZ+QD/2+.012), (QW+.02,.05,.03), '#c8875c', 'wood')
    for k in range(9): W.box((x-QW/2+QW*(k+.5)/9,F+.28,QZ+QD/2+.012), (QW/9-.05,.33,.02), ('#7cc0bc','#8ccac4')[k % 2], 'trim')
    W.block(x, QZ, QW/2+.06, QD/2+.05); W.clear(x-QW/2, x+QW/2, QZ-.3, QZ+.3)
W.mark('quay', 0, F+QH, QZ)
for s in (-1, 1): W.box((s*1.66,F+.085,-2.36), (2.34,.17,.60), GO, 'wood'); W.deck(*sorted((s*.49, s*2.83)), -2.66, -2.06, .22)      # bục ngồi sau quầy
# đèn treo trên quầy, dây cờ cá, chậu cây góc nhà
[lampL(W, x, 1.72, -1.55, c, .55) for x, c in ((-1.58,SAN),(1.58,SAN))] if 0 else None
chau(-3.42, -2.95, .17, .30, '#4a88a6', y=F); chau(3.42, -2.95, .17, .30, '#e08a5c', y=F); chau(3.45, -.50, .13, .24, '#4a88a6', fl='#ffd85a', y=F); chau(-3.45, -.50, .13, .24, '#f0a878', fl='#fff0b0', y=F)
# ── góc rửa tay ngoài hiên trái: nền đá, rào tre, đèn đá, tre, phong, khăn treo (bồn nước là đạo cụ 'bon')
W.paving(-5.75, -3.98, -1.75, .02, 'paving', '#eef0ea', y=.02)
W.fence(-6.15, -1.98, -3.95, -1.98, 'bamboo'); W.sign('Rửa tay', (-5.48, 1.10, -1.84), .78, .27, bg='#4a88a6', edge='#c8875c'); [W.box((-5.48+q*.28,.55,-1.87), (.05,1.1,.05), '#c8875c', 'wood') for q in (-1,1)]
W.add([cap((-4.62,1.16,-1.86),(-3.98,1.16,-1.86),.016)], GO, res=.4)
for x, c in ((-4.47,'#f7b4b0'),(-4.14,'#a4d0e0')): W.mesh([(x+(i/5-.5)*.25, 1.17-.40*j/3, -1.835+.012*math.sin(i*2+j)) for j in range(4) for i in range(6)], [(j*6+i,(j+1)*6+i,(j+1)*6+i+1,j*6+i+1) for j in range(3) for i in range(5)], lambda P, n, c=c: mix(c, KEM, ss(-np.abs(P[:,1]-.84), -.03, -.02)), bake=False, smooth_=True, flip_to=(0,0,1))
bam(W, -6.25, -2.6, .95, 4); deco.stonelamp(W, -6.05, -1.25, .85); phong_(-4.7, -2.75, 1.35); W.rock(-5.85, -.72, .15); W.rock(-4.0, -1.55, .11); shr(W, -6.75, -1.35, .42, c=('#7c9c4c','#d8d464'), fl='#fff0b0')
# ── bên phải quán: thùng rau, thùng gỗ, cờ phướn, xe đạp
wbasket(W, 4.45, -1.15, .20, .22, '#d8a868', fill='#f29a4c', n=7); W.crate(4.95, -1.45, .34); W.crate(4.55, -1.85, .42); W.crate(4.55, -1.85, .36, y=.40) if 0 else wbasket(W, 4.55, -1.85, .15, .12, '#c8965c', fill='#fff2e0', y=.40, n=6); W.barrel(5.25, -2.05, .23, .5, '#c8965c')
fx, fz = 4.30, -.62; W.add([cyl((fx,0,fz),(fx,2.02,fz),.024,n=8), cap((fx,1.98,fz),(fx+.50,1.98,fz),.014)], '#c8875c', res=.7); W.mesh([(fx+.03+.45*i/5, 1.95-1.35*j/8, fz+.02*math.sin(i*1.4+j*.8)) for j in range(9) for i in range(6)], [(j*6+i,(j+1)*6+i,(j+1)*6+i+1,j*6+i+1) for j in range(8) for i in range(5)], lambda P, n: np.where(((P[:,1] > 1.84)|(P[:,1] < .74))[:,None], hexrgb('#fff2dc'), hexrgb('#ee7f68')), 'propClean', bake=False, smooth_=True, flip_to=(0,0,1)); bathinh(fx+.255, 1.50, fz+.05, 1.5); [dots(W, [(fx+.255, 1.18-.13*k, fz+.045)], .035, '#fff2dc', 'trim') for k in range(3)]; W.block(fx, fz, .07)
W.lamp(5.85, -1.1, 1.9, '#4f7a8c'); shr(W, 5.9, -2.0, .5, c=('#b8604c','#f4a45c')); shr(W, 6.7, -1.5, .44, c=('#a8a24c','#f0c45c'), fl='#fff0b0'); W.fence(5.3, -2.7, 8.2, -2.7)
W.tree(-5.6, -4.9, 1.15); W.tree(5.6, -4.4, 1.15); W.tree(-2.6, -6.6, 1.25); W.tree(2.9, -6.8, 1.3); W.tree(7.4, -4.6, 1.05); nha_xa(-8.8, -6.8, '#fff2dc', '#e0907c'); nha_xa(7.6, -7.4, '#d8ecea', '#8fb0cc')

# ═════ c · bếp sau, mái vòm
W.zone('c'); CW, CD, CH = 6.3, 3.3, 2.16; CB = FZ-CD; cw = CB+.03
sang(1); W.room(0, FZ, w=CW, d=CD, h=CH, wall=('plaster', '#eaf4f8'), floor=('floortile', '#f2ece0'), roof=('tiles', '#ffffff'), rtype='none', posts=KEM, beam=KEM, side=.74)
# vòm mái xanh ngọc, viền kem, vách hồi
n = 20; RX, RY = CW/2+.28, 1.28; A_ = np.linspace(0, math.pi, n+1); ro = lambda a, d=0: (-(RX-d)*math.cos(a), CH+.06+(RY-d)*math.sin(a)**.92)
W.mesh([(*ro(a), z) for z in (FZ+.38, CB-.2) for a in A_], [(k, k+1, n+2+k, n+1+k) for k in range(n)], '#62b0aa', 'roof', 'shingle', flip_to=(0,1,0), smooth_=True); W.mesh([(*ro(a,.07), z) for z in (FZ+.38, CB-.2) for a in A_], [(k, k+1, n+2+k, n+1+k) for k in range(n)], '#fbe6c4', 'distant', flip_to=(0,-1,0), smooth_=True, bake=False)
W.add(tube([(*ro(a,.03), FZ+.38) for a in A_[::2]], .075), KEM, 'trim', res=.28); W.mesh([(0,CH,CB+.012)]+[(*ro(a,.07), CB+.012) for a in A_], [(0,k+1,k+2) for k in range(n)], '#cfe6ee', 'distant', flip_to=(0,0,1), bake=False); W.mesh([(0,CH,CB-.15)]+[(*ro(a,.07), CB-.15) for a in A_], [(0,k+1,k+2) for k in range(n)], KEM, 'architecture', 'plaster', flip_to=(0,0,-1)); dots(W, [(x, CH-.085, FZ+.065) for x in np.arange(-2.9,2.95,.19)], .066, '#5aa4b8', 'trim')
sang(0)
# tường gạch men trắng, hoa lam: mỗi viên một mặt phẳng trên nền mạch lam nhạt
s_ = .205; nx, ny = int((CW-.06)/s_), 10; xa, ya = -nx*s_/2, .07; quad(-CW/2+.01, CW/2-.01, .06, CH-.03, CB+.010, '#b8d4e0')
def o_gach(i, j): return '#4f94be' if j in (4,) or (j == 9) else ('#a4d0e6' if (i*3+j*5) % 7 == 0 and j > 4 else ('#8cc2dc' if (i+j) % 2 and j < 4 else '#fbfdff'))
G = {}
for i in range(nx):
    for j in range(ny): G.setdefault(o_gach(i, j), []).append((xa+i*s_, ya+j*s_))
for c, L in G.items(): W.mesh([p for a, b in L for p in ((a+.007,b+.007,CB+.016),(a+s_-.007,b+.007,CB+.016),(a+s_-.007,b+s_-.007,CB+.016),(a+.007,b+s_-.007,CB+.016))], [(4*k,4*k+1,4*k+2,4*k+3) for k in range(len(L))], c, 'distant', flip_to=(0,0,1), bake=False)
L = [(xa+i*s_+s_/2, ya+4*s_+s_/2) for i in range(nx)]; W.mesh([(a+.060*math.cos(t)*(1 if k % 2 else .35), b+.060*math.sin(t)*(1 if k % 2 else .35), CB+.019) for a, b in L for k, t in enumerate(np.linspace(0,2*math.pi,9)[:-1])], [tuple(range(8*k,8*k+8)) for k in range(len(L))], '#fffaf0', 'distant', flip_to=(0,0,1), bake=False)      # hoa bốn cánh ở hàng gạch lam
vach(-CW/2+.006, 1, CB+.01, CB+CD*.74-.02, CH-.02, '#bcdcea', '#e4f2f8'); vach(CW/2-.006, -1, CB+.01, CB+CD*.74-.02, CH-.02, '#c8e2ee', '#eaf4fa')
# cửa sổ tròn dán giấy, bóng cành tre
RXc, RYc, R_ = 1.42, 1.58, .47; W.add([cyl((RXc,RYc,cw),(RXc,RYc,cw+.02),R_,n=34)], lambda P, n: mix('#ffe6b0', '#fffaf0', ss(-np.hypot(P[:,0]-RXc-W.x0*0,P[:,1]-RYc), -.45, .0)), 'distant', res=1, bake=False)
W.add([cap((RXc-.34,RYc-.30,cw+.024),(RXc+.18,RYc+.36,cw+.024),.010)]+[ell((RXc+a,RYc+b,cw+.024), .085,.020,.003,(0,0,r)) for a, b, r in ((-.10,.10,30),(-.02,-.06,-20),(.10,.12,-10),(.14,.32,50),(-.22,-.05,60),(.22,.24,-35),(-.30,-.16,-5))], '#b8cc9c', 'distant', res=.4, bake=False)
W.add(ring((RXc,RYc,cw+.03), R_+.02, .045, axis='z', n=26), '#c8875c', 'wood', res=.22); [W.box((RXc+q,RYc,cw+.035), (.022,2*math.sqrt(R_**2-q*q),.022), '#c8875c', 'wood') for q in (-.235,0,.235)]; [W.box((RXc,RYc+q,cw+.035), (2*math.sqrt(R_**2-q*q),.022,.022), '#c8875c', 'wood') for q in (-.235,0,.235)]
# lò gạch men với miệng lửa, chụp hút bằng đồng, ống khói
SX, SZ, SW, SH, SD = -.35, -1.95, 1.34, .36, .96; W.box((SX,F+SH/2,SZ), (SW,SH,SD), '#5a98bc', 'prop'); W.box((SX,F+SH+.02,SZ), (SW+.08,.05,SD+.08), '#f3ece0', 'stone'); W.block(SX, SZ, SW/2+.05, SD/2+.05); W.clear(SX-.7,SX+.7,SZ-.5,SZ+.5)
for i in range(8): [W.box((SX-SW/2+SW*(i+.5)/8,F+.095+.17*j,SZ+SD/2+.006), (SW/8-.018,.150,.012), ('#fbfdff','#8cc2dc')[(i+j) % 2], 'trim') for j in range(2) if not (2 <= i <= 5)]
W.add([box((SX,F+.165,SZ+SD/2+.012), .30,.145,.016,.05)], '#4c5a70', res=.6); W.add([box((SX,F+.145,SZ+SD/2+.026), .245,.105,.006,.04)], lambda P, n: mix('#e8643c', '#ffd070', ss(-np.hypot((P[:,0]-SX)*1.2,(P[:,1]-.16)*2.2), -.26, -.04)), 'trim', res=.8, bake=False); W.add([ell((SX-.15+.10*k,F+.10+.03*(k % 2),SZ+SD/2+.032), .035,.060+.02*(k % 2),.004) for k in range(4)], '#ffe89a', 'trim', res=.4, bake=False); W.add([cap((SX-.27,F+.33,SZ+SD/2+.03),(SX+.27,F+.33,SZ+SD/2+.03),.014)], '#f0c45c', res=.4)
W.mark('lo', SX, F+SH+.045, SZ)
DONG = lambda P, n: mix('#b8683c', '#f8b888', ss(n[:,1]*.4+n[:,2]*.7+n[:,0]*.2, -.4, .95))
W.mesh([(SX-.72,1.98,SZ+.46),(SX+.72,1.98,SZ+.46),(SX+.72,1.98,SZ-.46),(SX-.72,1.98,SZ-.46),(SX-.20,2.62,SZ+.17),(SX+.20,2.62,SZ+.17),(SX+.20,2.62,SZ-.17),(SX-.20,2.62,SZ-.17)], [(0,1,5,4),(1,2,6,5),(3,0,4,7)], DONG, 'prop', bake=False); W.box((SX,1.95,SZ+.47), (1.50,.085,.03), '#f0c45c', 'trim'); [W.box((SX+q*.73,1.95,SZ), (.03,.085,.95), '#f0c45c', 'trim') for q in (-1,1)]
W.add([cyl((SX,2.60,SZ),(SX,3.95,SZ),.155,n=18)], DONG, 'roof', res=1); W.add([cyl((SX,3.95,SZ),(SX,4.02,SZ),.20,n=18), lathe([(.27,.10),(.02,.24),(0,.24)], (SX,3.98,SZ))], DONG, 'roof', res=.8); W.add(ring((SX,3.38,SZ), .175,.03, n=18), KEM, 'roof', res=.5); W.mark('ongkhoi', SX, 4.15, SZ)
# kệ treo nồi chảo, giá mì phơi, bếp phụ bên trái, tủ lạnh, kệ bát bên phải
potrail(W, -2.95, -1.35, 1.98, cw, 'plops'); h = deco.counter(W, -2.15, -3.18, 1.70, .74, '#7cc0bc', KEM, .50, 4, '#f0c050', sink=True)
board(W, -2.70, h, -3.12, .34, .24, 8); W.add([cap((-2.80+.05*k,h+.045,-3.13),(-2.62+.05*k,h+.045,-3.07),.016) for k in range(3)], lambda P, n: mix('#fffaf0', '#6cb04c', ss(P[:,0], -2.72, -2.55)), res=.35); jars(W, -1.60, h, -3.30, ('#f2b84c','#e87a5c','#8cc26c')); W.wallshelf(-.35, 1.30, cw, .01, 'none') if 0 else None
fridge(W, 2.72, -3.12, '#9cd4dc', 1.52, .66, .54); h2 = deco.counter(W, 1.42, -3.18, 1.66, .74, '#f0a08c', KEM, .50, 4, '#f0c050', sink=False)
for k in range(3): [bowl(W, .88+.27*k, h2+.05*j, -3.16, .11, ('#4a88a6','#f2b84c','#f0826c')[k]) for j in range(2)]
bowl(W, 1.86, h2, -3.10, .15, '#fffaf0', '#ffe9b0')
GXm = 2.62; W.add([cyl((GXm+s*.34,F,-2.25),(GXm+s*.34,1.28,-2.25),.022,n=8) for s in (-1,1)]+[cyl((GXm+s*.34,F+.02,-2.25+e*.17),(GXm+s*.34,F+.02,-2.25),.022,n=8) for s in (-1,1) for e in (-1,1)]+[cap((GXm-.38,1.28,-2.25),(GXm+.38,1.28,-2.25),.020)], GO, 'wood', res=.7)
V_, F_ = [], []
for k in range(26): x = GXm-.30+.024*k; L_ = .62+.05*math.sin(k*1.7); o = len(V_); V_ += [(x-.008,1.30,-2.222),(x+.008,1.30,-2.222),(x+.008+.006*math.sin(k),1.30-L_,-2.215),(x-.008+.006*math.sin(k),1.30-L_,-2.215)]; F_.append((o,o+3,o+2,o+1))
W.mesh(V_, F_, lambda P, n: mix('#f2c46c', '#fff0b8', ss(P[:,1], .6, 1.25)), 'propClean', flip_to=(0,0,1), bake=False); W.block(GXm, -2.25, .38, .18)
# vạch vàng an toàn vòng quanh lò, thảm, thùng, bao bột
V_ = [(SX+r*math.cos(a), .058, SZ+.10+r*.86*math.sin(a)) for a in np.linspace(-.28, math.pi+.28, 29) for r in (1.20, 1.29)]; W.mesh(V_, [(2*k,2*k+1,2*k+3,2*k+2) for k in range(28)], lambda P, n: np.where((np.sin(np.arctan2(P[:,2]-SZ-.10, P[:,0]-SX)*22) > 0)[:,None], hexrgb('#ffc84a'), hexrgb('#f0826c')), 'trim', flip_to=(0,1,0), bake=False)
W.sack(-2.72, -2.45, .38); wbasket(W, -2.80, -1.72, .18, .20, '#d8a868', fill='#e8b46c', n=7); chau(2.86, -.50, .13, .24, '#4a88a6', fl='#ffd85a', y=F); chau(-2.86, -.50, .13, .24, '#e08a5c', fl='#fff0b0', y=F); W.add([cap((-3.05,1.30,-2.5),(-3.05,1.30,-1.6),.014)], GO, res=.4)
for z, c in ((-2.28,'#f7b4b0'),(-1.86,'#fbd98a')): W.mesh([(-3.04+.012*math.sin(i*2), 1.30-.46*j/3, z+(i/5-.5)*.30) for j in range(4) for i in range(6)], [(j*6+i,(j+1)*6+i,(j+1)*6+i+1,j*6+i+1) for j in range(3) for i in range(5)], c, bake=False, smooth_=True, flip_to=(1,0,.3))
W.sign('Bếp Bác Tanaka', (0, CH+.62, FZ+.46), 1.9, .34, bg='#f0826c', edge='#c8875c'); [W.add([cap((q*.82,CH+.78,FZ+.44),(q*.82,ro(math.acos(-q*.82/RX))[1]-.04,FZ+.40),.014)], GO, res=.3) for q in (-1,1)]
# quanh bếp: thùng nước men lam, luống bắp cải, hồng chín, ghế, giếng bơm
W.barrel(-4.25, -1.45, .26, .58, '#4a88a6'); W.barrel(-3.72, -1.30, .20, .42, '#5a98bc'); W.crate(-4.72, -1.15, .30); deco.bed(W, 4.0, 5.9, -1.45, 'cai'); deco.pump(W, 6.55, -1.5); W.bench(7.6, -1.35, 1.2, '#5aa4b8')
W.tree(4.9, -3.9, 1.1); dots(W, [(4.9+.95*math.cos(k*1.9)*(.5+.5*((k*7)%5)/4), 2.1+.62*math.sin(k*2.7), -3.15+.10*(k % 3)) for k in range(14)], .070, '#f08a3c'); W.tree(-4.7, -4.3, 1.1); W.tree(1.9, -6.9, 1.3); W.tree(-1.6, -7.2, 1.25); W.tree(7.6, -4.4, 1.15); W.tree(10.4, -3.9, 1.1)
shr(W, -5.2, -1.6, .46, c=('#b8604c','#f4a45c')); shr(W, 3.75, -2.35, .44, c=('#7c9c4c','#d8d464'), fl='#fff0b0'); shr(W, 8.8, -1.7, .5, c=('#a8a24c','#f0c45c')); W.fence(3.9, -2.9, 8.4, -2.9); phong_(9.6, -2.3, 1.3); nha_xa(9.2, -6.6, '#fff2dc', '#e0907c')
W.zone('all', 0); forest_dry(W, 1.0); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
if os.environ.get('LIST'): report()
