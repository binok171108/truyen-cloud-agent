# Chương 19 · Tay làm hàm nhai.  a: vườn rau nhà Én, luống đất trống, giàn bầu, bù nhìn rơm, chòi dụng cụ (x -12) · b: bếp nhà Cốm, bàn nhặt rau (x 0) · c: nhà kính nhỏ ươm cây con (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch19', zones=dict(a=-12, b=0, c=12), theme='spring', seed=191, path='dirt')
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#a8785c'
DAT = lambda P, n: mix('#7e5a4a', '#ac8260', ss(nz3(P, 9)+n[:,1]*.4-.2, -.3, .7))
G1 = lambda P, n: mix('#4fa04c', '#b8e070', ss(n[:,1], -.3, .9)); G2 = lambda P, n: mix('#2f8a5c', '#8cd078', ss(n[:,1], -.3, .9))
def khay(x, y, z, w=.56, d=.26, n=4, c='#4a88a6', la=G1, m=2, s=1.0):      # khay cây con
    W.box((x,y+.030,z), (w,.06,d), c, 'prop'); W.box((x,y+.058,z), (w-.05,.012,d-.05), '#8a6250')
    pts = [(x-w/2+w*(i+.5)/n, z-d/2+d*(j+.5)/m) for i in range(n) for j in range(m)]
    W.add([ell((a+q*.028*s,y+(.105+.012*(k%2))*s,b), .034*s,.016,.020*s,(0,0,q*24)) for k, (a, b) in enumerate(pts) for q in (-1,1)], la, 'foliage', res=.17)
def cai(x, y, z, s=1.0, c=G1): W.add([ell((x+.055*s*math.cos(a),y+.075*s,z+.055*s*math.sin(a)), .042*s,.068*s,.034*s,(0,0,-18*math.cos(a))) for a in np.arange(.4,6.4,1.26)], c, 'foliage', res=.20)
def cuoc(x, z, dx, kind, c='#e0a868', h=1.25, zt=-.18):      # cán dựa: cuốc, cào, xẻng
    W.add([cap((x,.03,z), (x+dx,h,z+zt), .017)], c, 'wood', res=.35)
    if kind == 'cao': W.add([cap((x-.13,.07,z+.01), (x+.13,.07,z+.01), .014)]+[cap((x-.13+.052*k,.07,z+.01), (x-.13+.052*k,.01,z+.05), .008) for k in range(6)], '#6a88a0', res=.3)
    elif kind == 'xeng': W.add([ell((x,.11,z+.01), .085,.12,.022)], '#7a94ac', res=.4)
    else: W.add([box((x,.06,z+.05), .075,.014,.075,.006)], '#7a94ac', res=.4)
# ═════ a · vườn rau
W.zone('a')
W.house(1.1, -6.0, w=5.2, d=3.0, wh=2.3, rh=3.75, axis='x', wall=('clapboard', '#ffeccc'), roof=('tiles', '#5fa4bc'), ridge='#3f7f9a', corner=CR, chimney=(1.6,-.4))
for x in (-.6, 2.7): W.window(x, 1.32, -6.0, .85, .95, shutters='#e8806c'); W.flowerbox(x, .80, -5.88, 1.1)
W.door(1.05, -6.0, .95, 1.95, '#3c80a6'); W.steps(1.05, -5.7, 1.3, 2)
# luống đất trống, khung gỗ
LX, LZ, HX, HZ = -.35, -1.25, 1.18, .43
for s in (-1, 1): W.box((LX,.10,LZ+s*HZ), (2*HX+.08,.20,.06), '#d8a468', 'wood'); W.box((LX+s*HX,.10,LZ), (.06,.20,2*HZ), '#d8a468', 'wood')
for sx in (-1, 1):
    for sz in (-1, 1): W.box((LX+sx*HX,.12,LZ+sz*HZ), (.10,.25,.10), '#b87c50', 'wood')
W.clay([([box((0,.07,0), HX-.03,.075,HZ-.03,.02)]+[ell((0,.135,z), HX-.10,.040,.080) for z in (-.17,.19)], DAT)], (LX,0,LZ), voxel=.024, tris=1500, prof='stone')
W.block(LX, LZ, HX+.06, HZ+.06); W.clear(LX-HX-.3, LX+HX+.3, LZ-HZ-.3, LZ+HZ+.25); W.mark('luong', LX, .165, LZ)
W.paving(-2.5, 2.6, -2.55, -1.74, 'paving', '#f8ead0')
# ghế gỗ của Na sau luống (chân lún sau thành luống)
NX, NZ = -1.12, -1.98; stool(W, NX, NZ, '#e87a64', .24); W.obs.pop(); W.deck(NX-.34, NX+.33, NZ-.26, NZ+.30, -.09)
# thùng gỗ để bình tưới và bát hạt rau
KX, KZ = -2.12, -1.42; W.box((KX,.20,KZ), (.74,.40,.44), '#e0b07c', 'wood'); [W.box((KX,.11+.13*k,KZ+.222), (.70,.10,.012), '#f0c890', 'wood') for k in range(3)]; W.block(KX, KZ, .39, .24); W.clear(KX-.5, KX+.5, KZ-.4, KZ+.4); W.mark('thung', KX, .40, KZ)
W.add(lathe(curve([(0,0),(.05,0),(.105,.065),(.098,.068),(.06,.035),(0,.035)], 3), (KX+.22,.40,KZ+.08)), '#fff4d8', res=.5); W.add([ell((KX+.22,.442,KZ+.08), .080,.020,.080)], '#8a5c44', res=.4); dots(W, [(KX+.22+.058*math.cos(a)*q,.462,KZ+.08+.058*math.sin(a)*q) for a in np.arange(0,6.2,.7) for q in (.45,1.0)], .0105, '#c08a58')
W.box((KX+.02,.50,KZ-.13), (.17,.20,.05), '#f28a5c'); W.box((KX+.02,.50,KZ-.103), (.12,.11,.006), CR); W.add([ell((KX-.005,.50,KZ-.098), .016,.034,.004,(0,0,24)), ell((KX+.045,.50,KZ-.098), .016,.034,.004,(0,0,-24))], '#4fae4c', res=.3)
# bảng việc vườn: năm ô, gờ gỗ để thẻ
BX, BZ, PIT, YO = .75, -2.66, .285, 1.02
for s in (-1, 1): W.box((BX+s*.80,.72,BZ-.02), (.08,1.46,.08), '#b87c50', 'wood'); W.add(ell((BX+s*.80,1.46,BZ-.02), .055,.055,.055), YE, res=.4)
W.box((BX,YO+.055,BZ), (1.56,.52,.05), '#4f9ab4', 'wood'); W.box((BX,YO+.325,BZ+.005), (1.64,.045,.09), '#f0c480', 'wood'); W.box((BX,YO-.215,BZ+.005), (1.64,.045,.09), '#f0c480', 'wood')
for k in range(5):
    x = BX+(k-2)*PIT; W.box((x,YO-.01,BZ+.026), (.262,.285,.014), '#fff4d8'); W.box((x,YO-.01,BZ+.034), (.236,.258,.010), '#dce8dc'); W.add([cyl((x,YO+.212,BZ+.02), (x,YO+.212,BZ+.045), .062, n=20)], '#ffd86c', res=.5)
W.box((BX,.50,BZ+.13), (1.60,.045,.17), '#e8b878', 'wood'); W.box((BX,.535,BZ+.208), (1.60,.035,.016), '#c48a58', 'wood'); [W.box((BX+s*.74,.25,BZ+.13), (.05,.50,.10), '#b87c50', 'wood') for s in (-1,1)]
W.block(BX, BZ+.05, .86, .19); W.clear(BX-1, BX+1, BZ-.2, BZ+.4); W.mark('bang', BX, YO-.01, BZ+.055); W.mark('go', BX, .5225, BZ+.135)
# bàn nhỏ để nồi canh
TX, TZ = 1.46, -1.28; W.table(TX, TZ, .86, .56, .44, id='bansan', col='#e8bc88'); W.box((TX,.447,TZ), (.62,.010,.60), '#66b0c8'); [W.box((TX+d,.453,TZ), (.05,.004,.60), CR) for d in (-.2,0,.2)]
for x, z, c in ((.31,-.12,'#ff9c7c'), (.33,.13,'#f2c04c')): W.add(lathe(curve([(0,0),(.038,0),(.072,.060),(.066,.062),(.045,.022),(0,.020)], 3), (TX+x,.445,TZ+z)), c, res=.45)
# giàn bầu bên phải
DX, DZ = 3.42, -2.35
W.add([cap((DX+sx*1.0,0,DZ+sz), (DX+sx*1.0,1.95,DZ+sz), .045) for sx in (-1,1) for sz in (-.6,.5)]+[cap((DX-1.2,1.96,DZ+sz), (DX+1.2,1.96,DZ+sz), .036) for sz in (-.6,.5)]+[cap((DX-1.1+.44*k,2.02,DZ-.8), (DX-1.1+.44*k,2.02,DZ+.7), .024) for k in range(6)], '#c89c78', 'wood', res=.4)
for sx in (-1, 1): W.block(DX+sx*1.0, DZ+.5, .07); W.block(DX+sx*1.0, DZ-.6, .07)
climb(W, line((DX-1.2,2.12,DZ+.52), (DX+1.2,2.12,DZ+.52), 8)+line((DX-1.1,2.14,DZ-.2), (DX+1.1,2.14,DZ-.2), 4), .20, '#fff6e2', n=1); climb(W, line((DX+1.02,2.0,DZ+.52), (DX+1.04,.5,DZ+.54), 5)+line((DX-1.02,2.0,DZ-.6), (DX-1.04,.9,DZ-.6), 4), .11, '#fff6e2', n=1)
for x, y, z, s in ((-.72,1.60,.50,1.0), (-.18,1.70,.30,.8), (.36,1.56,.52,1.12), (.80,1.72,.1,.8), (.05,1.62,-.4,.9)): W.add([ell((DX+x,y,DZ+z), .082*s,.095*s,.082*s), ell((DX+x,y+.115*s,DZ+z), .048*s,.080*s,.048*s), cap((DX+x,y+.17*s,DZ+z), (DX+x,2.0,DZ+z), .010)], lambda P, n: mix('#7cc070', '#d8f0a0', ss(n[:,1]*.5+n[:,2]*.6, -.3, .9)), 'foliage', res=.33)
wbasket(W, DX-.35, DZ+.25, .20, .20, '#d8a868', n=6); W.block(DX-.35, DZ+.25, .22); W.bench(DX+.45, DZ-.05, .95, '#4a90b0', back=False)
# chòi dụng cụ bên trái, đồ nghề dựa vách
SX, SZ = -3.65, -3.0
W.house(SX, SZ, w=1.95, d=1.5, wh=1.75, rh=2.75, axis='z', wall=('clapboard', '#bfe2dc'), roof=('thatch', '#ffffff'), corner=CR, ridge='#d8b070'); W.door(SX+.12, SZ, .78, 1.5, '#e8806c'); W.window(SX, 2.08, SZ, .36, .32)
cuoc(SX+.78, SZ+.24, .02, 'cao'); cuoc(SX+1.06, SZ+.22, -.10, 'xeng', '#f0bc7c', 1.15); cuoc(SX-.62, SZ+.24, .05, 'cuoc'); W.block(SX+.4, SZ+.2, .9, .2)
W.lantern(SX+.68, 1.55, SZ+.14, .09); W.sack(SX-.70, SZ+.62, .34); W.pot(SX+1.45, SZ+.35, .19, .28, '#4a88a6', fl='#ffd85a')
# xe cút kít chở phân ủ
WX, WZ = -3.75, -1.30; W.clay([(lathe(curve([(0,.0),(.20,.0),(.34,.24),(.31,.24),(.19,.05),(0,.05)], 3), n=30), CO), (ell((0,.20,0), .29,.10,.29), DAT)], (WX,.24,WZ), voxel=.018, tris=800); W.add([cap((WX-.32,.36,WZ+s*.17), (WX+.74,.52,WZ+s*.23), .020) for s in (-1,1)]+[cap((WX+.24,.34,WZ+s*.18), (WX+.30,.02,WZ+s*.20), .017) for s in (-1,1)], '#c89468', 'wood', res=.4); W.add([ring((WX-.46,.17,WZ), .135,.036, axis='z', n=22), cap((WX-.46,.17,WZ-.05), (WX-.46,.17,WZ+.05), .035), cap((WX-.46,.17,WZ+.06), (WX-.26,.36,WZ+.15), .014)], '#4f7488', res=.45); W.block(WX, WZ, .66, .34); W.clear(WX-.8, WX+.9, WZ-.45, WZ+.4)
# bù nhìn rơm
NHX, NHZ = -1.75, -3.35; STR = lambda P, n: mix('#f6d480', '#dca850', (np.sin(np.arctan2(P[:,2]-NHZ, P[:,0]-NHX-W.x0)*22) > .1)*.5)
W.add([cap((NHX,0,NHZ), (NHX,1.62,NHZ), .035), cap((NHX-.62,1.10,NHZ), (NHX+.62,1.10,NHZ), .028)], '#b8845c', 'wood', res=.4)
W.clay([([cap((0,.72,0), (0,1.10,0), .20,.17), cap((-.46,1.10,0), (.46,1.10,0), .085)], check('#4a90b8', '#8cc4dc', 9)), ([ell((0,1.42,0), .185,.18,.17)], '#fbe0a8'), ([ell((s*.075,1.44,.158), .020,.026,.014) for s in (-1,1)], '#4a3a40'), ([tube([(-.07,1.365,.158),(-.03,1.345,.168),(.03,1.345,.168),(.07,1.365,.158)], .010)], '#d8604c'), ([ell((s*.12,1.385,.125), .034,.024,.018) for s in (-1,1)], '#f6a890'), ([cap((s*.50,1.10,0), (s*.62,1.10+d,.02), .022,.010) for s in (-1,1) for d in (-.09,0,.08)]+[cap((d,.70,0), (d*1.5,.50,.02), .030,.014) for d in (-.13,-.045,.045,.13)], '#f2cc70'), ([ell((0,1.57,0), .30,.030,.28), cap((0,1.58,0), (.02,1.74,0), .16,.09)], '#ecbc64'), (ring((0,1.605,0), .160,.018, n=20), CO)], (NHX,0,NHZ), voxel=.018, tris=1800); W.block(NHX, NHZ, .16)
# bồn hoa phía sau, hàng rào, cây
for k in range(7): shr(W, -.9+.66*k, -4.05-.12*(k%2), .27, fl=('#ffd85a','#f29eb6','#fff6e6')[k%3], n=4)
W.fence(-.95, -3.55, 2.2, -3.55, 'picket', CR); W.fence(4.7, -3.4, 6.3, -3.4, 'picket', CR); W.fence(-6.3, -2.4, -4.85, -2.4, 'picket', CR)
pt(W, 2.45, -1.95, .17, .27, '#4a88a6', fl='#f29eb6') if 0 else None
W.tree(-5.6, -3.7, 1.2); W.tree(5.7, -4.4, 1.2); shr(W, -5.0, -1.2, .45, fl='#f8c0d0'); shr(W, 5.6, -1.0, .46, fl='#fff0b0'); pt(W, 2.32, -.72, .17, .26, '#4a88a6', fl='#ffd85a'); W.rock(-2.85, -.62, .15)
# ═════ b · bếp nhà Cốm
W.zone('b'); RX, RZ, RW, RD = .1, -.45, 4.7, 2.75; ZB = RZ-RD+.04
W.room(RX, RZ, w=RW, d=RD, h=2.06, wall=('plaster', '#fff0c8'), floor=('floortile', '#fff6e6'), roof=('tiles', '#f0a274'), rtype='gable', rh=2.44, side=.30, beam=CR, wain='#8cc4bc', back_window=[(-.12, 1.52, 1.25, .86)], ridge='#d0785c')
W.curtain(RX-.12, 1.62, ZB+.06, 1.6, .90, '#f7b0a4')
# tủ bếp dài dưới cửa sổ
kx = RX-.02; W.box((kx,.40,ZB+.26), (3.0,.70,.44), '#4a90a4', 'wood'); W.box((kx,.775,ZB+.27), (3.08,.06,.50), '#fff4e0', 'stone'); [W.box((kx-1.24+.495*k,.40,ZB+.487), (.44,.56,.02), '#6cb2be', 'wood') for k in range(6)]; W.add([ell((kx-1.24+.495*k+(.15 if k%2 == 0 else -.15),.52,ZB+.51), .018,.018,.012) for k in range(6)], YE, res=.3); W.block(kx, ZB+.26, 1.56, .28)
W.box((kx+.98,.825,ZB+.27), (.56,.05,.36), '#6a7488'); W.add(cyl((kx+.98,.85,ZB+.27), (kx+.98,1.03,ZB+.27), .15,.155, n=20), '#e8604c', res=.6); W.add([ell((kx+.98,1.035,ZB+.27), .155,.035,.155), ell((kx+.98,1.08,ZB+.27), .026,.022,.026), cap((kx+.79,.98,ZB+.27), (kx+.84,.98,ZB+.27), .02), cap((kx+1.12,.98,ZB+.27), (kx+1.17,.98,ZB+.27), .02)], '#fff0d8', res=.4); W.mark('noibep', kx+.98, 1.07, ZB+.29)
W.box((kx-.12,.812,ZB+.28), (.60,.02,.36), '#c8dce4'); W.box((kx-.12,.816,ZB+.28), (.50,.02,.27), '#8cb8cc'); W.add(tube([(kx-.12,.80,ZB+.07),(kx-.12,1.02,ZB+.07),(kx-.12,1.06,ZB+.13),(kx-.12,1.00,ZB+.18)], .017), '#b8ccd8', res=.4)
jug(W, kx-.62, .805, ZB+.26, 1.1, '#f2b84c'); vaseL(W, kx+.45, .805, ZB+.20, '#7ab8c8', '#f28aa4', .95); W.add([ell((kx-.92+dx,.845,ZB+.30+dz), .05,.045,.05) for dx, dz in ((0,0),(.10,.02),(.05,.07))], '#f0603c', res=.4); khay(kx-1.24, .805, ZB+.27, .40, .22, 3, '#e8a45c', G1)
W.wallshelf(RX+1.52, 1.50, ZB, 1.0, 'jars'); W.wallshelf(RX-1.62, 1.50, ZB, 1.0, 'books'); W.picture(RX+1.62, 1.98, ZB, .42, .30, 'flower') if 0 else clockL(W, RX+1.02, 1.93, ZB+.02, .13, '#3f8fa8')
# dây tỏi, ớt, ngô treo dưới xà
for x, c, n in ((-1.95,'#fff2dc',6), (-1.62,'#f0503c',7), (1.98,'#f6c84c',5)): W.add([cap((RX+x,1.98,RZ-.10), (RX+x,1.98-.085*n,RZ-.10), .008)], '#b8845c', res=.3); W.add([ell((RX+x+(.035 if k%2 else -.035),1.90-.082*k,RZ-.09), .040,.048,.038) for k in range(n)], c, res=.32)
# bàn nhặt rau
TBX, TBZ = -.05, -1.52; W.rug(TBX, TBZ+.12, 2.7, 1.35, '#5aa8b8', '#fff2dc', '#f0a24c', y=.056); W.table(TBX, TBZ, 1.56, .64, .47, id='banrau', col='#e8bc88', y=.05); ty = .52
W.box((TBX+.42,.12,TBZ-.60), (.70,.16,.44), '#4a88a6', 'wood'); W.deck(TBX+.08, TBX+.76, TBZ-.84, TBZ-.36, .20)
ro = lambda P, n: mix('#f0c884', '#c89058', (np.sin(P[:,1]*170)*np.sin(np.arctan2(P[:,2]-TBZ-.02, P[:,0]-W.x0-TBX+.20)*22) > .1)*.6)
W.add(lathe([(0,0),(.17,0),(.27,.10),(.255,.105),(.16,.03),(0,.03)], (TBX-.20,ty,TBZ+.02)), ro, res=.45); W.add(ring((TBX-.20,ty+.104,TBZ+.02), .264,.013, n=22), '#b87848', res=.3); W.clay([([ell((.105*math.cos(a)*q,.065+.03*(k%2),.105*math.sin(a)*q), .085,.045,.050,(0,-math.degrees(a),14)) for k, (a, q) in enumerate([(a, q) for a in np.arange(.2,6.3,.78) for q in (.6,1.5)])], G1), ([cap((.05*math.cos(a),.10,.05*math.sin(a)), (.15*math.cos(a+.5),.135,.15*math.sin(a+.5)), .017,.012) for a in np.arange(0,6.2,1.05)], '#eef6cc')], (TBX-.20,ty,TBZ+.02), voxel=.013, tris=1100); W.mark('ro', TBX-.20, ty+.125, TBZ+.02)
W.add(lathe(curve([(0,0),(.07,0),(.155,.075),(.146,.078),(.09,.030),(0,.030)], 3), (TBX+.42,ty,TBZ+.06)), '#4f9ac0', res=.55); W.add(ring((TBX+.42,ty+.077,TBZ+.06), .150,.007, n=22), CR, res=.4); W.mark('batua', TBX+.42, ty+.045, TBZ+.06)
W.add([ell((TBX-.62+dx,ty+.022,TBZ+.10+dz), .085,.018,.034,(0,r,0)) for dx, dz, r in ((0,0,20),(.03,.05,-10),(-.03,-.06,35))], G2, 'foliage', res=.32); W.add([cap((TBX-.70,ty+.02,TBZ+.06), (TBX-.58,ty+.025,TBZ+.10), .014)], '#eef6cc', res=.3)
lampL(W, TBX-.2, 1.98, TBZ-.1, '#e8a04c', .30)
# bục nhỏ cho Bác Cú, giỏ củ, chổi
W.box((RX+1.42,.15,RZ-.95), (.56,.20,.50), '#e87a64', 'wood'); W.box((RX+1.42,.262,RZ-.95), (.60,.03,.54), '#f6c884', 'wood'); W.deck(RX+1.16, RX+1.68, RZ-1.18, RZ-.72, .28)
wbasket(W, RX-1.85, RZ-.55, .19, .20, '#d8a868', n=6, fill='#f0903c', y=.05); W.block(RX-1.85, RZ-.55, .2); W.sack(RX+1.98, RZ-1.75, .32, y=.05); W.add([cap((RX-2.12,.10,RZ-1.55), (RX-2.16,1.15,RZ-1.62), .014)], '#e0a868', res=.3); W.add([cap((RX-2.12,.40,RZ-1.55), (RX-2.10,.08,RZ-1.53), .03,.10)], '#f0c870', res=.4)
# sân bếp
W.fence(-5.2, -2.3, -2.6, -2.3, 'picket', CR); W.tree(-4.7, -4.4, 1.15); W.tree(5.3, -4.9, 1.2); W.house(5.3, -7.0, w=3.2, d=2.6, wh=2.0, rh=3.3, axis='x', wall=('plaster', '#d8ecec'), roof=('tiles', '#e08c74')); W.window(4.7, 1.1, -7.0, .7, .7, shutters='#458a88'); pt(W, -2.78, -.75, .2, .3, '#4a88a6', fl='#ffd85a'); pt(W, 2.95, -.80, .19, .28, '#3f8fa8', fl='#f29eb6')
W.box((-3.75,.14,-1.55), (1.3,.28,.55), '#d8a468', 'wood'); W.box((-3.75,.27,-1.55), (1.2,.04,.45), '#8a6250'); W.block(-3.75, -1.55, .68, .3); [cai(-4.2+.30*i, .28, -1.55, 1.15, (G1, G2)[i%2]) for i in range(4)]; shr(W, 3.9, -1.4, .44, fl='#f8c0d0'); W.lamp(3.4, -2.7, 1.75, '#4f7a8c')
# ═════ c · nhà kính nhỏ ươm cây con
W.zone('c'); GX = 1.05
gia_sach(W, GX, -1.55, wood_=('#c8986c', '#946a54'), kieu='tre')
HX_, ZF, GW, GD, H1, H2 = -1.55, -2.35, 3.5, 1.9, 1.75, 2.75; x0, x1 = HX_-GW/2, HX_+GW/2; KINH = grad('#a4dcea', '#e4f7f8', .4, 2.6)
W.box((HX_,.10,ZF-GD), (GW,.34,.10), '#e89878', 'stone', 'brick'); W.box((HX_,(H1+.27)/2,ZF-GD), (GW-.04,H1-.27,.02), KINH, 'trim')
W.mesh([(x0,H1,ZF-GD),(x1,H1,ZF-GD),(HX_,H2,ZF-GD)], [(0,1,2)], '#d4f0f6', 'trim', flip_to=(0,0,1))
bar = [cap((x0+GW*k/6,.2,ZF-GD+.03), (x0+GW*k/6,H1+(H2-H1)*(1-abs(k-3)/3),ZF-GD+.03), .022) for k in range(7)]+[cap((x0,y,ZF-GD+.03), (x1,y,ZF-GD+.03), .020) for y in (1.0,H1)]
for z in (ZF, ZF-GD/2, ZF-GD): bar += [cap((x0,H1,z), (HX_,H2,z), .030), cap((x1,H1,z), (HX_,H2,z), .030)]
for s, x in ((-1,x0), (1,x1)): bar += [cap((x,0,z), (x,H1,z), .034) for z in (ZF, ZF-GD/2)]+[cap((x,y,ZF), (x,y,ZF-GD), .024) for y in (.45,H1)]+[cap((x+(HX_-x)*t,H1+(H2-H1)*t,ZF), (x+(HX_-x)*t,H1+(H2-H1)*t,ZF-GD), .020) for t in (.33,.66)]
W.add(bar+[cap((HX_,H2,ZF+.06), (HX_,H2,ZF-GD), .036)], CR, 'trim', res=.42); W.add(ell((HX_,H2+.06,ZF), .06,.06,.06), YE, res=.4)
for a, b in ((x0, HX_), (x1, HX_)): W.mesh([(a+(b-a)*.02,H1+.03,ZF-GD/2),(b,H2-.0,ZF-GD/2),(b,H2-.0,ZF-GD),(a+(b-a)*.02,H1+.03,ZF-GD)], [(0,1,2,3)], '#bfe8f2', 'trim', flip_to=(0,-1,0), bake=False); W.mesh([(a+(b-a)*.02,H1+.05,ZF-GD/2),(b,H2+.02,ZF-GD/2),(b,H2+.02,ZF-GD),(a+(b-a)*.02,H1+.05,ZF-GD)], [(0,1,2,3)], '#bfe8f2', 'trim', flip_to=(0,1,0), bake=False)
for x in (x0, x1): W.block(x, ZF-GD/2, .08, GD/2)
W.block(HX_, ZF-GD, GW/2, .1); W.paving(x0+.05, x1-.05, ZF-GD+.05, ZF+.2, 'paving', '#f6e8d0'); W.bunting((x0,H1+.02,ZF+.03), (x1,H1+.02,ZF+.03), 11, .22)
# kệ cây con hai tầng, bàn ươm
for y, zz, d in ((.52,ZF-1.30,.50), (.98,ZF-1.62,.34)): W.box((HX_,y,zz), (3.0,.05,d), '#e0b07c', 'wood')
W.add([cap((HX_+s*1.42,0,ZF-1.30), (HX_+s*1.42,.98,ZF-1.62), .03) for s in (-1,1)]+[cap((HX_+s*1.42,0,ZF-1.10), (HX_+s*1.42,.52,ZF-1.10), .028) for s in (-1,0,1)], BR, 'wood', res=.4); W.block(HX_, ZF-1.35, 1.52, .32)
for k, c in enumerate(('#4a88a6','#e8806c','#f2b84c','#4a88a6','#6cae8c')): khay(HX_-1.18+.59*k, .545, ZF-1.30, .50, .34, 3, c, (G1,G2)[k%2], 2, 1.5)
for k, c in enumerate(('#e08a5c','#3f8fa8','#f0b0a0','#e08a5c','#4a88a6','#f2c46c','#e08a5c')): W.add(cyl((HX_-1.26+.42*k,1.005,ZF-1.62), (HX_-1.26+.42*k,1.13,ZF-1.62), .058,.076), c, res=.4); cai(HX_-1.26+.42*k, 1.12, ZF-1.62, 1.0+.25*(k%2), (G2,G1)[k%2])
hangpot(W, HX_-1.0, 2.05, ZF-.1, '#f29eb6'); hangpot(W, HX_+1.0, 2.05, ZF-.1, '#ffd85a')
# ngoài nhà kính: luống ươm, thùng nước, xe chậu, ống tưới
for k, x in enumerate((3.05, 4.55)):
    W.box((x,.12,-3.15), (1.25,.24,.62), '#d8a468', 'wood'); W.box((x,.235,-3.15), (1.15,.03,.52), '#8a6250'); W.block(x, -3.15, .66, .34); W.clear(x-.7, x+.7, -3.55, -2.75)
    for i in range(3): cai(x-.38+.38*i, .245, -3.02, 1.45, (G1,G2)[(i+k)%2])
    for i in range(2): cai(x-.19+.38*i, .245, -3.28, 1.5, (G2,G1)[(i+k)%2])
brl(W, 1.12, -3.05, .27, .62, '#4a88a6'); W.add([cyl((1.12,.60,-3.05), (1.12,.625,-3.05), .23)], '#8cd0e4', res=.5)
W.box((-3.85,.30,-1.45), (.95,.07,.50), '#e0b07c', 'wood'); [W.add([ring((-3.85+s*.30,.14,-1.45+t*.27), .115,.028, axis='z', n=18)], '#4f7488', res=.42) for s in (-1,1) for t in (-1,1)]; W.add([cap((-4.32,.32,-1.45), (-4.62,.95,-1.45), .018), cap((-4.62,.95,-1.62), (-4.62,.95,-1.28), .018)], BR, res=.35); W.block(-3.95, -1.45, .62, .32); W.clear(-4.7, -3.2, -1.9, -1.0)
for x, z, c, f_ in ((-4.12,-1.52,'#e08a5c','#f29eb6'), (-3.62,-1.42,'#3f8fa8','#ffd85a')): pt(W, x, z, .15, .22, c, fl=f_, y=.335); W.obs.pop()
W.add([ring((-.52,.05,-2.02), .17,.026, n=22), ring((-.52,.095,-2.02), .15,.026, n=22)], '#58b088', res=.42) if 0 else None
W.house(3.7, -7.0, w=3.6, d=2.8, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#fbe2d0'), roof=('tiles', '#5fa4bc'), ridge='#3f7f9a'); W.window(3.0, 1.2, -7.0, .75, .75, shutters='#e8806c', glow=True); W.door(4.4, -7.0, .85, 1.75, '#3f8fa8')
W.fence(5.4, -3.2, 6.9, -3.2, 'picket', CR); W.tree(6.2, -4.4, 1.15); W.tree(-4.9, -4.3, 1.15); W.tree(1.1, -6.2, 1.1); shr(W, -5.6, -1.2, .42, fl='#f8c0d0'); shr(W, 5.3, -1.0, .45, fl='#fff0b0'); pt(W, 4.15, -1.0, .2, .3, '#4a88a6', fl='#ffd85a'); W.lamp(5.1, -2.35, 1.7, '#4f7a8c')
W.zone('all', 0); forest_dry(W, .85, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
if os.environ.get('LIST'): report()
