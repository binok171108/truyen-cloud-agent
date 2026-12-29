# Chương 11 · Quái Vật Ăn Kẹo.  a: phòng ngủ áp mái đầu hồi nhọn, giường tầng, giường Vua, bàn có gầm (x -12) · b: thềm nhà, hàng rào cây, vườn đêm nhiệt đới, mái nhà mèo (x 0) · c: quầy kẹo của Ớt, kẹo mút khổng lồ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from deco import rug2, cushion
from wild import lato, chuoihoa, duongxi
W = World('/home/user/book/ch11', zones=dict(a=-12, b=0, c=12), theme='tropic', seed=1111, path='stones')
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, PK, WD, TI = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#e2b886', '#a98ad6'
def quad(p0, p1, y0, y1, col, prof='architecture', tex='plaster', to=(0,0,1), **k): W.mesh([(p0[0],y0,p0[1]),(p1[0],y0,p1[1]),(p1[0],y1,p1[1]),(p0[0],y1,p0[1])], [(0,1,2,3)], col, prof, tex, flip_to=to, **k)
def bui(x, z, s=.4, fl=None, c=('#3f9454','#a0d868'), n=3): shr(W, x, z, s, fl=fl, c=c, n=n)
def chum(x, y, z, r, col, glow=True):      # đèn tròn: vỏ màu, ruột sáng khi có điện
    W.add(ell((x,y,z), r, r*.92, r), col, res=.42)
    if glow: W.add(ell((x,y,z), r*1.03, r*.95, r*1.03), '#ffe6a4', 'glow', res=.42, bake=False)
def keomut(x, z, h, r, c0, c1, y=0, que=CR, yaw=0):      # kẹo mút khổng lồ: đĩa tròn vân xoáy, que kem
    W.cyl((x,y,z), .042, h, que, prof='trim', res=.4)
    W.add(cyl((x,y+h,z-.05), (x,y+h,z+.05), r, n=22), c0, 'trim', res=.7)
    T = [(t*12.2, r*(.92-.84*t), r*.075*(1.1-.7*t)) for t in np.linspace(0, 1, 40)]; W.mesh([(x+(k+q*w)*math.cos(a), y+h+(k+q*w)*math.sin(a), z+.054) for a, k, w in T for q in (-1,1)], [(2*i,2*i+1,2*i+3,2*i+2) for i in range(39)], c1, 'trim', flip_to=(0,0,1), bake=False)
    W.add([ell((x+s*.10,y+h-r-.04,z+.05), .085,.055,.03,(0,0,s*22)) for s in (-1,1)]+[ell((x,y+h-r-.04,z+.06), .032)], c0, res=.42); W.block(x, z, .10)
def mx(c): return c
def nha(x, z, w, wh, rh, wall, roof, axis='x', win=2, sh=TE):
    W.house(x, z, w=w, d=2.1, wh=wh, rh=rh, axis=axis, wall=('plaster', wall), roof=('tiles', roof))
    for k in ((-.26,.26) if win == 2 else (0,)): W.box((x+w*k,wh*.55,z+.03), (.62,.68,.05), CR, 'trim'); W.box((x+w*k,wh*.55,z+.055), (.50,.56,.02), '#8cb8d0', 'trim'); W.box((x+w*k,wh*.55,z+.068), (.50,.56,.006), '#ffe6a8', 'glow', bake=False); W.box((x+w*k,wh*.55,z+.075), (.04,.56,.02), CR, 'trim'); [W.box((x+w*k+s*.40,wh*.55,z+.05), (.15,.70,.04), sh, 'trim') for s in (-1,1)]

# ═════ a · phòng ngủ áp mái
W.zone('a')
ZW, X0, X1, HS, HP = -3.0, -4.35, 3.75, 1.62, 3.15; XM = (X0+X1)/2
W.deck(X0-.1, X1+.1, ZW, -.08, .02) if 0 else None
W.paving(X0-.1, X1+.1, ZW, -.06, 'floortile', '#f2dcc0') if 0 else W.mesh([(X0-.1,.014,ZW),(X1+.1,.014,ZW),(X1+.1,.014,-.06),(X0-.1,.014,-.06)], [(0,1,2,3)], '#f0d4ac', 'wood', 'deck', flip_to=(0,1,0)); W.clear(X0-.2, X1+.2, ZW, 0)
W.add([box((x,.020,-.05), .30,.020,.05,.012) for x in np.arange(X0+.2, X1+.1, .62)], WD, 'wood', res=.35)
DX, DW, DH_ = 2.98, .92, 1.52      # cửa ra vườn
# tường sau hình đầu hồi, chừa ô cửa bên phải và ô cửa sổ tròn
def tuong(x0, x1, y0):      # một dải tường, mép trên theo mái dốc
    f = lambda x: HS+(HP-HS)*(1-abs(x-XM)/((X1-X0)/2)); xs = [x0]+([XM] if x0 < XM < x1 else [])+[x1]
    for a, b in zip(xs, xs[1:]): W.mesh([(a,y0,ZW),(b,y0,ZW),(b,f(b),ZW),(a,f(a),ZW)], [(0,1,2,3)], '#d8e8e4', 'architecture', 'plaster', flip_to=(0,0,1))
tuong(X0, DX-DW/2, 0); tuong(DX-DW/2, DX+DW/2, DH_); tuong(DX+DW/2, X1, 0)
for a, b in ((X0,DX-DW/2), (DX+DW/2,X1)): W.box(((a+b)/2,.27,ZW+.02), (b-a,.54,.04), '#a0c8c8', 'wood', 'clapboard'); W.box(((a+b)/2,.56,ZW+.03), (b-a,.05,.07), CR, 'trim'); W.block((a+b)/2, ZW, (b-a)/2, .08)
L_ = math.hypot((X1-X0)/2, HP-HS); ag = math.degrees(math.atan2(HP-HS, (X1-X0)/2))
for s in (-1,1):
    W.box((XM+s*(X1-X0)/4, (HP+HS)/2+.07, ZW+.10), (L_+.30,.15,.42), '#f0a08c', 'trim', rot=(0,0,-s*ag)); W.box((XM+s*(X1-X0)/4, (HP+HS)/2-.03, ZW+.16), (L_+.05,.07,.30), CR, 'trim', rot=(0,0,-s*ag))
W.ball((XM,HP+.22,ZW+.10), .13, YE, res=.5)
W.add([extr(star(.055,.024,5), .012, (x,y,ZW+.012)) for x, y in ((-3.9,1.50),(-3.1,1.72),(-2.2,2.15),(-1.55,1.42),(-.95,2.52),(.62,2.45),(1.15,1.80),(1.85,2.0),(2.2,1.62),(-.2,2.75))], '#fff2b8', res=.3)
# hai cánh tường hông ngả ra
for s, x in ((-1,X0),(1,X1)):
    x1 = x+s*.45; quad((x,ZW), (x1,-1.75), 0, HS-.02, '#c8dedc', to=(-s,0,.35)); W.box((x1,HS/2,-1.75), (.13,HS+.06,.13), CR, 'trim'); W.ball((x1,HS+.10,-1.75), .10, '#8cbcc4', res=.5); W.block((x+x1)/2, -2.4, .26, .62)
# cửa sổ tròn có trăng
WX, WY, WR = -.30, 1.66, .46
W.add(cyl((WX,WY,ZW-.01), (WX,WY,ZW+.02), WR, n=28), lambda P, n: mix('#3c5698', '#7c94d8', ss(P[:,1], WY-WR, WY+WR)), 'trim', res=.8); W.add(ell((WX+.13,WY+.12,ZW+.03), .135,.135,.014), '#fff0b8', res=.5); W.add(ell((WX+.13,WY+.12,ZW+.04), .138,.138,.012), '#fff4cc', 'glow', res=.5, bake=False)
W.add([ell((WX+a,WY+b,ZW+.03), .016,.016,.008) for a, b in ((-.25,.18),(-.14,-.05),(-.28,-.12),(.24,-.18),(-.05,.28))], '#fff8dc', res=.3); W.add(ring((WX,WY,ZW+.04), WR, .045, 'z', 28), CR, 'trim', res=.55); W.box((WX,WY,ZW+.045), (.03,WR*2,.03), CR, 'trim'); W.box((WX,WY,ZW+.045), (WR*2,.03,.03), CR, 'trim')
for s in (-1,1): W.add([ell((WX+s*(WR+.16)+.05*k,WY-.05,ZW+.09), .05,.60,.05) for k in (-1,0,1)], '#f0a08c', res=.45)
W.add(cap((WX-WR-.32,WY+.56,ZW+.10), (WX+WR+.32,WY+.56,ZW+.10), .022), WD, res=.4)
# cửa ra vườn: khung vòm, cánh cửa mở ngả ra ngoài
for s in (-1,1): W.box((DX+s*(DW/2+.03),DH_/2,ZW+.04), (.10,DH_,.14), CR, 'trim')
W.box((DX,DH_+.05,ZW+.04), (DW+.26,.12,.17), CR, 'trim'); W.box((DX+DW/2-.03,DH_/2,ZW-.42), (.05,DH_-.04,.82), '#5a9cb4', 'trim'); W.sign('Vườn', (DX, DH_+.28, ZW+.07), .52, .20, bg='#c49464')
# giường tầng
bx, bz, bw, bd = -3.28, -2.42, 1.72, .84
for s in (-1,1):
    for t in (-1,1): W.box((bx+s*bw/2,.86,bz+t*bd/2), (.09,1.72,.09), WD, 'wood'); W.ball((bx+s*bw/2,1.77,bz+t*bd/2), .062, CO, res=.45)
for y, c0, c1 in ((.30,'#8cc4c8','#fff6e6'),(1.04,'#f6b49c','#fff6e6')):
    W.box((bx,y-.07,bz), (bw,.12,bd), WD, 'wood'); W.box((bx,y+.03,bz), (bw-.12,.12,bd-.10), CR, 'prop'); W.add(box((bx+.14,y+.075,bz+.01), bw/2-.24,.058,bd/2-.02,.04), c0, res=.6); W.add([box((bx-.20+.26*k,y+.076,bz+.01), .04,.061,bd/2-.017,.03) for k in range(4)], c1, res=.4); W.add(ell((bx-bw/2+.24,y+.13,bz), .17,.075,.26), CR, res=.42)
W.box((bx,1.26,bz+bd/2), (bw,.05,.05), WD, 'wood'); W.box((bx+.12,1.16,bz+bd/2), (bw-.24,.04,.04), WD, 'wood')
for k in range(5): W.box((bx+bw/2+.10,.22+.24*k,bz+bd/2+.05), (.36,.05,.06), '#f2b84c', 'wood')
for s in (-1,1): W.box((bx+bw/2+.10+s*.17,.66,bz+bd/2+.05), (.05,1.34,.06), '#f2b84c', 'wood')
W.block(bx+.05, bz, bw/2+.10, bd/2+.06); W.deck(bx-bw/2, bx+bw/2, bz-.36, bz+.44, 1.18)
# giường của Vua: đầu giường hình vương miện
vx, vz_, vw, vd = -.78, -2.20, 1.62, .92
W.box((vx,.15,vz_), (vw,.17,vd), WD, 'wood'); W.box((vx,.25,vz_), (vw-.06,.10,vd-.05), CR, 'prop'); W.add(box((vx+.28,.275,vz_+.015), vw/2-.30,.050,vd/2+.012,.035), '#6cacc0', res=.6); W.add([box((vx-.10+.22*k,.276,vz_+.015), .045,.053,vd/2+.015,.030) for k in range(4)], '#fff2d0', res=.45); W.add(box((vx-.24,.284,vz_+.015), .055,.054,vd/2+.018,.030), CR, res=.5)
W.add([box((vx+s*(vw/2-.03),.06,vz_+t*(vd/2-.05)), .035,.06,.035,.01) for s in (-1,1) for t in (-1,1)], '#8e6656', res=.4)
W.add(extr([(-.44,0),(-.44,.50),(-.22,.36),(0,.62),(.22,.36),(.44,.50),(.44,0)], .06, (vx-vw/2-.02,.18,vz_), (0,90,0)), '#ffdc8c', 'trim', res=.6); W.add([ell((vx-vw/2+.0,.18+y,vz_+z), .048) for z, y in ((-.44,.54),(0,.66),(.44,.54))], CO, res=.42)
W.block(vx, vz_, vw/2+.02, vd/2); W.deck(vx-vw/2, vx+vw/2, vz_-vd/2+.05, vz_+vd/2-.02, .325)
# bàn học: gầm trống cho hai con mắt
tx, tz = 1.42, -2.05
W.box((tx,.58,tz), (1.24,.07,.70), WD, 'wood'); W.add([box((tx+s*.56,.275,tz+t*.29), .035,.275,.035,.01) for s in (-1,1) for t in (-1,1)], '#8e6656', 'wood', res=.4); W.box((tx,.50,tz-.30), (1.10,.12,.04), WD, 'wood'); W.block(tx, tz, .66, .36)
W.books(tx-.36, .616, tz-.05, n=4); W.add([cyl((tx+.34,.62,tz+.02), (tx+.34,.74,tz+.02), .055,.062, n=12)], '#8cc8d0', res=.5); W.add([cap((tx+.34+a*.02,.70,tz+.02), (tx+.34+a*.05,.86+.02*k,tz), .010) for k, a in enumerate((-1,0,1))], CO, res=.4); W.add([box((tx+.02,.622,tz+.12), .14,.006,.10,.003,(0,14,0))], CR, res=.4)
stool(W, tx+.95, tz+.42, c=PK)
# đèn ngủ hình mây trên tường, ổ điện, kệ đồ chơi
W.add([ell((1.42+a,1.42+b,ZW+.10), r,r*.92,.07) for a, b, r in ((-.17,0,.12),(0,.06,.16),(.17,0,.12),(-.07,-.05,.12),(.08,-.05,.12))], '#eef4fa', res=.5); W.add([ell((1.42+a,1.42+b,ZW+.115), r*1.02,r*.95,.07) for a, b, r in ((-.17,0,.12),(0,.06,.16),(.17,0,.12),(-.07,-.05,.12),(.08,-.05,.12))], '#ffeebc', 'glow', res=.5, bake=False)
W.wallshelf(.40, .98, ZW+.03, .62, 'books'); W.picture(-1.75, 1.18, ZW+.02, .40, .34, 'boat', '#f0a08c'); W.picture(2.12, 1.22, ZW+.02, .34, .30, 'star', '#f2b84c')
W.shelf(-4.10, -2.1, .01, .01, .01, 0) if 0 else None
rug2(W, -.45, -.86, 2.9, 1.05, '#f0a08c', '#fff6e6', '#6cb4c0', y=.018)
wbasket(W, -2.12, -2.60, .20, .30, '#d8a868', fill='#f0826c'); W.block(-2.12, -2.60, .22); W.add([ell((2.02,.10,-2.62), .10), ell((.42,.09,-2.70), .09)], lambda P, n: mix(CO, YE, (np.sin(P[:,1]*40) > 0)*1.0), res=.5)
W.add([box((-2.18+.09*k,.05,-1.62+.02*(k%2)), .042,.042,.042,.008,(0,20*k,0)) for k in range(3)]+[box((-2.10,.134,-1.61), .042,.042,.042,.008,(0,33,0))], lambda P, n: mix('#8cc4c8', '#f6cc80', ss(np.sin(P[:,0]*36), -.2, .2)), res=.5); W.block(-2.10, -1.62, .16)
pt(W, 2.22, -2.60, .15, .26, BL, fl='#ffd85a'); pt(W, -4.25, -1.25, .17, .28, '#f0a878', fl='#c0a0e4')
# ngoài cửa, sau nhà
palm(W, -6.0, -3.2, 1.05); W.tree(-7.4, -4.8, 1.2); bui(-5.7, -1.9, .48, '#f8c0d0'); lato(W, -5.1, -3.0, .7); nha(-3.6, -8.0, 3.2, 2.2, 3.6, '#f6e6da', '#c08ab0'); nha(4.0, -7.6, 2.8, 2.0, 3.3, '#fbeed6', '#7ea4c4', sh=CO); duongxi(W, 2.6, -3.9, .5); lato(W, 3.3, -4.3, .6)
# ═════ b · thềm nhà, vườn đêm
W.zone('b')
W.box((-7.35,.03,-1.3), (2.0,.08,2.1), WD, 'wood', 'deck'); W.deck(-8.35, -6.35, -2.35, -.25, .07); W.box((-6.22,.012,-1.0), (.30,.05,1.3), '#d8d4c8', 'stone')
for x in (-8.2,-6.5): W.cyl((x,.07,-2.25), .055, 1.62, CR, prof='trim', res=.5); W.block(x, -2.25, .08)
W.box((-7.35,1.74,-2.25), (2.0,.10,.12), CR, 'trim'); chum(-7.35, 1.46, -2.22, .13, '#f6d8a0'); W.add(cap((-7.35,1.58,-2.22), (-7.35,1.70,-2.22), .012), BL, res=.4); W.fence(-8.3, -2.35, -6.5, -2.35)
pt(W, -8.12, -1.9, .15, .26, '#f0a878', fl='#f29eb6'); pt(W, -6.62, -1.95, .14, .24, BL, fl='#ffd85a')
# hàng rào cây thấp: đôi mắt chạy sau lưng nó
W.add([ell((x,.20+.03*(k%2),-1.42), .23,.22,.17) for k, x in enumerate(np.arange(-5.75, -3.35, .30))], lambda P, n: mix('#3a8c58', '#9cd468', ss(n[:,1]+nz3(P,6)*.6, -.4, .9)), 'foliage', res=.32); W.block(-4.55, -1.42, 1.32, .14); dots(W, [(x,.30+.06*(k%3),-1.27) for k, x in enumerate(np.arange(-5.7, -3.3, .36))], .034, '#f8c0d0')
# sân đá nhạt trước bụi cây: thấy rõ vết chân, bóng người
W.paving(-4.05, 6.95, -1.24, -.05, 'paving', '#e8e0f2'); W.add([box((x,.020,-1.25), .30,.020,.05,.012) for x in np.arange(-3.85, 6.9, .66)], '#cfc4e0', 'stone', res=.35); W.clear(-3.3, 2.2, -2.45, -1.2); W.clear(2.2, 6.9, -1.75, -1.2)
# bốn bụi quái vật (đèn lồng nằm trong bụi)
for k, (x, z, c) in enumerate(((-2.45,-1.55,('#2f7f70','#8cd0a4')),(-1.20,-1.98,('#3a8c62','#b4dc84')),(.10,-1.98,('#2f7a7c','#8cc8bc')),(1.32,-1.55,('#3f8c6a','#b0dc90')))):
    y = W.h(x, z); W.add([ell((x+a*.30,y+b,z+d), .27,.23,.21) for a, b, d in ((-1,.20,0),(1,.20,0),(0,.24,-.06),(-.45,.16,.12),(.5,.16,.12))], lambda P, n, c=c: mix(c[0], c[1], ss(n[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.30); W.block(x, z, .52, .28)
lato(W, -3.25, -2.6, .85); lato(W, .72, -2.95, .9); chuoihoa(W, -1.85, -2.85, .8); chuoihoa(W, 2.45, -3.05, .8, '#f0826c'); duongxi(W, -.55, -2.95, .5); palm(W, -3.1, -3.9, 1.15); palm(W, 1.5, -4.2, 1.2); W.tree(-.9, -5.0, 1.25); W.tree(-5.6, -4.0, 1.15); lato(W, -5.1, -2.5, .7); bui(-4.2, -2.8, .5, '#c0a0e4')
W.cyl((-3.85,.0,-.62), .012, .01, CR, res=.3)
for x, c in ((-3.0,CO),(1.95,TI)): W.lamp(x, -.55, 1.5, '#4f7a8c') if 0 else None
# bàn gốc cây đặt hũ kẹo
W.add(cyl((2.72,.0,-1.30), (2.72,.36,-1.30), .25,.23, n=16), lambda P, n: mix('#a47858', '#c49468', ss(np.sin(np.arctan2(P[:,2]+1.30,P[:,0]-2.72)*11), -.2, .4)), 'wood', res=.7); W.add(cyl((2.72,.355,-1.30), (2.72,.375,-1.30), .225, n=20), '#f0d4a8', res=.7); W.add(ring((2.72,.378,-1.30), .13, .006, 'y', 20), '#c49464', res=.4); W.block(2.72, -1.30, .24)
# mái nhà mèo: nhà gỗ thấp, sống mái nằm ngang
MX, MZ = 4.45, -2.15
W.house(MX, MZ, w=2.5, d=1.1, wh=.92, rh=1.42, axis='x', wall=('clapboard','#8cc0c4'), roof=('tiles','#f0a08c')); W.box((MX,1.45,MZ-.55), (2.75,.10,.22), CO, 'trim'); W.box((MX+.55,.36,MZ+.03), (.46,.72,.06), '#3c80a6', 'trim'); W.ball((MX+.40,.36,MZ+.08), .025, YE, res=.4)
W.box((MX-.50,.52,MZ+.03), (.56,.42,.05), CR, 'trim'); W.box((MX-.50,.52,MZ+.055), (.46,.32,.02), '#7ca8c8', 'trim'); W.box((MX-.50,.52,MZ+.068), (.46,.32,.006), '#ffe6a8', 'glow', bake=False); W.box((MX-.50,.52,MZ+.075), (.03,.32,.02), CR, 'trim'); W.flowerbox(MX-.50, .24, MZ+.10, .6) if 0 else dots(W, [(MX-.72+.11*k,.29,MZ+.10) for k in range(5)], .045, PK)
W.fence(5.9, -1.9, 7.3, -1.9); palm(W, 6.6, -3.4, 1.1); lato(W, 6.1, -2.7, .8); bui(3.0, -2.75, .42, '#fff0b0'); W.tree(4.6, -4.8, 1.2); bui(7.5, -2.3, .5, '#f8c0d0'); nha(7.6, -6.6, 2.8, 2.0, 3.3, '#fff0d6', '#e08a7c'); nha(-2.6, -8.6, 3.2, 2.2, 3.6, '#e2ecec', '#7ea4c4'); W.tree(8.0, -4.4, 1.05)
pt(W, 5.95, -1.45, .15, .24, '#f0a878', fl='#c0a0e4')
# ═════ c · quầy kẹo của Ớt
W.zone('c')
W.paving(-3.7, 3.4, -2.6, -.05, 'paving', '#f6e4e4'); W.add([box((x,.022,-.04), .30,.022,.05,.012) for x in np.arange(-3.4, 3.4, .62)], '#e8ccd0', 'stone', res=.35)
QX, QZ = -1.75, -2.05
W.box((QX,.33,QZ), (2.1,.62,.52), '#8cc8c4', 'wood', 'clapboard'); W.box((QX,.67,QZ+.02), (2.24,.07,.64), CR, 'trim'); W.box((QX,.06,QZ+.01), (2.14,.12,.55), TE, 'trim'); W.block(QX, QZ, 1.12, .32)
W.box((QX,1.0,QZ-.62), (2.2,2.0,.06), '#fbe4dc', 'architecture', 'plaster'); W.block(QX, QZ-.62, 1.1, .06)
for y in (1.02,1.40): W.box((QX,y,QZ-.50), (2.0,.045,.20), WD, 'wood')
JC = ['#f0826c','#ffd05c','#8cd0c0','#c0a0e4','#f29eb6','#8cc4e8']
for i, x in enumerate(np.linspace(-.82, .82, 6)):
    for j, y in enumerate((1.045,1.425)):
        c = JC[(i+j*3) % 6]; r = .098; W.add(cyl((QX+x,y,QZ-.50), (QX+x,y+.19,QZ-.50), r, n=12), lambda P, n, c=c: mix(c, '#fffaf0', (np.sin(P[:,1]*70+P[:,0]*60)*np.sin(P[:,0]*75-P[:,1]*30) > .35)*.8), res=.36); W.add(cyl((QX+x,y+.19,QZ-.50), (QX+x,y+.235,QZ-.50), r*.92, n=12), CR if j else YE, res=.5)
for s in (-1,1): W.cyl((QX+s*1.14,0,QZ+.30), .045, 1.86, CR, r2=.045, prof='trim', res=.45); W.block(QX+s*1.14, QZ+.30, .07); W.add([cyl((QX+s*1.14,.30+.22*k,QZ+.30), (QX+s*1.14,.33+.22*k,QZ+.30), .056, n=8) for k in range(7)], CO, res=.4)
# mái hiên sọc vỏ sò: không phủ bóng đen vào quầy
NS = 10
for k in range(NS):
    a, b = QX-1.30+2.6*k/NS, QX-1.30+2.6*(k+1)/NS; c = CR if k % 2 else '#f4a0a8'; W.mesh([(a,2.16,QZ-.62),(b,2.16,QZ-.62),(b,1.84,QZ+.62),(a,1.84,QZ+.62)], [(0,1,2,3)], c, 'distant', flip_to=(0,1,.3), bake=False); W.mesh([(a,2.15,QZ-.62),(b,2.15,QZ-.62),(b,1.83,QZ+.61),(a,1.83,QZ+.61)], [(0,1,2,3)], c, 'distant', flip_to=(0,-1,0), bake=False); W.add(cyl(((a+b)/2,1.80,QZ+.60), ((a+b)/2,1.80,QZ+.63), .13, n=14), c, 'distant', res=.5, bake=False)
W.sign('Kẹo của Ớt', (QX, 2.36, QZ+.45), 1.30, .32, bg='#c84f6c'); W.box((QX,.30,QZ+.275), (1.5,.05,.02), '#fff2dc', 'trim')
W.add([ell((QX-.72+.30*k,.44,QZ+.28), .085,.085,.02) for k in range(6)], lambda P, n: mix(PK, '#fff6ee', ss(np.sin(P[:,0]*42), -.1, .1)), res=.5)
# cân và khay kẹo trên quầy
W.add([cyl((QX+.72,.705,QZ), (QX+.72,.75,QZ), .15,.12, n=14), cyl((QX+.72,.88,QZ), (QX+.72,.90,QZ), .17, n=16), cap((QX+.72,.75,QZ), (QX+.72,.89,QZ), .02)], BL, res=.5); W.add([ell((QX+.72+.07*math.cos(a),.93,QZ+.07*math.sin(a)), .045) for a in (0,1.6,3.1,4.7)], PK, res=.42)
W.add([box((QX-.62,.725,QZ+.05), .28,.018,.17,.01)], WD, res=.5); W.add([ell((QX-.80+.12*k,.77,QZ+.02+.10*(k%2)), .05,.035,.035) for k in range(4)], YE, res=.42)
# kẹo mút khổng lồ, vách gỗ kẹo, đèn lồng giấy
keomut(-3.55, -1.75, 1.42, .44, '#f6b0c0', '#fffaf0'); keomut(.10, -2.75, 1.72, .50, '#8cd0c8', '#fffaf0'); keomut(3.62, -2.0, 1.36, .42, '#c4a8ea', '#fffaf0'); keomut(-4.4, -2.7, .95, .32, '#ffd884', '#fffaf0'); keomut(4.45, -2.75, 1.0, .34, '#f6a890', '#fffaf0')
W.box((1.95,.62,-2.60), (2.70,1.24,.08), '#f4e2f0', 'architecture', 'clapboard'); W.box((1.95,1.27,-2.60), (2.82,.08,.16), CR, 'trim'); W.block(1.95, -2.60, 1.38, .08); W.add([ell((.72+.35*k,1.37,-2.58), .075,.075,.06) for k in range(8)], lambda P, n: mix(CO, CR, ss(np.sin(P[:,0]*36), -.1, .1)), res=.5)
W.add([ell((x,y,-2.55), .10,.10,.012) for x, y in ((.95,.85),(1.55,.42),(2.35,.92),(2.95,.50))], lambda P, n: mix('#f8c0cc', CR, ss(np.sin(P[:,0]*40+P[:,1]*20), -.1, .1)), res=.5)
P0, P1 = (-3.55,2.05,-1.55), (3.75,2.02,-1.75); W.cyl((3.75,0,-1.75), .04, 2.05, CR, prof='trim', res=.45); W.block(3.75, -1.75, .06); W.cyl((-3.10,0,-1.55), .04, 2.05, CR, prof='trim', res=.45) if 0 else None
T_ = [tuple(P0[i]+(P1[i]-P0[i])*t for i in range(3)) for t in np.linspace(0, 1, 15)]; T_ = [(x, y-.34*math.sin(math.pi*k/14)*1.0+.42, z) for k, (x, y, z) in enumerate(T_)]
W.add(tube(T_, .010), '#8e6656', res=.35)
for k in (1, 7, 9, 11, 13):
    x, y, z = T_[k]; c = ['#f6a890','#ffd884','#a8d8cc','#c4a8ea','#f6b0c0'][k % 5]; chum(x, y-.20, z, .135, c); W.add([cyl((x,y-.09,z), (x,y-.06,z), .055, n=10), cyl((x,y-.345,z), (x,y-.315,z), .055, n=10)], BL, res=.42); W.add(cap((x,y-.06,z), (x,y,z), .008), '#8e6656', res=.3)
# bụi cho Dư trốn, đất mùn, cây
y = W.h(12+2.95, -1.35); W.add([ell((2.95+a*.34,.20+b,-1.42+d), .29,.26,.20) for a, b, d in ((-1,0,0),(1,0,0),(0,.10,-.05),(-.5,-.02,.10),(.55,-.02,.10))], lambda P, n: mix('#3a8c58', '#a8d868', ss(n[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.30); W.block(2.95, -1.42, .55, .26); dots(W, [(2.95+.42*math.cos(a),.34+.14*math.sin(a),-1.22) for a in (.2,.9,1.6,2.3,2.95)], .038, '#fff0b0')
stool(W, -3.05, -1.05, c=PK); W.crate(-2.95, -1.95, .34) if 0 else None; pt(W, -4.2, -1.3, .17, .28, BL, fl='#f29eb6'); pt(W, 3.35, -.75, .14, .24, '#f0a878', fl='#c0a0e4') if 0 else None
palm(W, 5.4, -3.2, 1.15); palm(W, -5.3, -3.4, 1.1); W.tree(1.2, -4.6, 1.25); W.tree(-2.2, -5.2, 1.3); lato(W, 4.9, -2.0, .75); lato(W, -5.0, -2.2, .7); bui(5.8, -1.7, .5, '#f8c0d0'); chuoihoa(W, 5.2, -1.4, .7); nha(4.0, -7.6, 3.2, 2.2, 3.6, '#fbeed6', '#c08ab0'); nha(-3.4, -8.4, 3.0, 2.1, 3.4, '#e2ecec', '#e08a7c'); W.tree(7.3, -4.2, 1.15)
W.zone('all', 0); forest_dry(W, .70, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
