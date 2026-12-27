# Chương 30 · Có chí thì nên.  a: Phòng Cốm đêm cuối, góc thứ ba: lều vải, tủ thấp dưới chỗ treo bảng vàng, ô cửa vòm trăng, đèn sao (x -12)
#   b: hiên đọc sách với Ba, ghế dài, hai kệ sách, giàn tử đằng đèn hạt (x 0) · c: Hội Thơ ở sân đình, đèn lồng đỏ, cờ hội, thơ treo (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from claylib import extr, star
from sachworld import gia_sach
W = World('/home/user/book/ch30', zones=dict(a=-12, b=0, c=12), theme='meadow', seed=309, path='stones', theme_over=dict(leaf=['#2f8a7c', '#55ac74', '#8ccc68', '#c4e888'], flowers=dict(butter=1.2, pink=1.1, daisy=1.2, lavender=.8, blue=.7)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#a8785c'
DO, VG = '#d8402f', '#f4bc48'
def den(x, y, z, r=.15, c=('#ffb45c', '#e8341f'), day=.22, tua=True, bet=.86):      # đèn lồng sáng
    x0, y0 = x, y; W.add(ell((x,y,z), r, r*bet, r), lambda P, n: mix(mix(c[0], c[1], ss(np.abs(P[:,1]-y0), r*.10, r*.80)), '#ffe0a0', (np.abs(np.sin(np.arctan2(n[:,2], n[:,0])*4)) > .975)*.6), 'glow', bake=False, res=.5)
    W.add([cyl((x,y+r*bet*.88,z),(x,y+r*bet*1.10,z), r*.45, n=10), cyl((x,y-r*bet*1.10,z),(x,y-r*bet*.88,z), r*.45, n=10)], VG, res=.34)
    if day: W.add(cap((x,y+r*bet,z),(x,y+r*bet+day,z), .006), '#e8c070', res=.16)
    if tua: W.add(cap((x,y-r*bet*1.1,z),(x,y-r*bet*1.1-r*.95,z), r*.09, r*.17), '#ff7a50', res=.26)
def dayden(p0, p1, n=5, sag=.3, r=.14, cols=None):      # dây treo đèn lồng
    pts = [(p0[0]+(p1[0]-p0[0])*t, p0[1]+(p1[1]-p0[1])*t-sag*math.sin(math.pi*t), p0[2]+(p1[2]-p0[2])*t) for t in np.linspace(0,1,2*n+1)]; W.add(tube(pts, .009), '#f0dcb0', res=.2)
    for k in range(n): q = pts[2*k+1]; den(q[0], q[1]-.08-r, q[2], r*(1 if k%2 else .86), (cols[k%len(cols)] if cols else ('#ffb45c', '#e8341f')), .08)
def sao_treo(x, y, z, r, top, c0='#fff2a0', c1='#ffc03c'): W.add(extr(star(r, r*.5), r*.34, (x,y,z)), lambda P, n: mix(c0, c1, ss(np.hypot(P[:,0]-x-W.x0*(abs(P[:,0]).mean() > 6), P[:,1]-y), 0, r)), 'glow', bake=False, res=.5); W.add(cap((x,y+r*.9,z),(x,top,z), .004), '#e8c890', res=.14)
def vong(x, z, R, cs, y):      # thảm tròn nhiều vòng màu
    for k, c in enumerate(cs): W.add([cyl((x,y-.004,z),(x,y+.004+.0035*k,z), R*(1-k/len(cs)), n=30)], c, 'prop', res=.7)
def goi(x, y, z, c, r=.17, rz=0): W.add([box((x,y,z), r,r*.80,r*.42,r*.36,(0,0,rz))], lambda P, n: mix(c, '#ffffff', ss(np.sin(P[:,0]*34)*np.sin(P[:,1]*34), .5, .9)*.45), res=.5)
# ═════ a · phòng Cốm, góc thứ ba
W.zone('a'); RX, RZ, RW, RD, RH = 0, -.35, 6.5, 2.95, 2.36; ZB = RZ-RD+.04; F = .05
W.room(RX, RZ, w=RW, d=RD, h=RH, wall=('clapboard', '#d8ecf2'), floor=('deck', '#fff2dc'), roof=('tiles', '#e88a78'), rtype='gable', rh=2.98, side=.5, beam=CR)
W.box((0,.13,ZB+.02), (RW-.1,.16,.05), CR, 'trim')
# tủ thấp xanh ngọc, mặt gỗ sáng: chỗ đặt ba thẻ chữ, bên trên là chỗ treo bảng vàng
BX, KZ, KH = -.50, -2.98, .58; W.box((BX,F+KH/2-.01,KZ), (1.86,KH-.05,.38), '#2f7aa0', 'wood'); W.box((BX,F+KH-.02,KZ+.01), (1.98,.05,.46), '#f0c488', 'wood'); W.box((BX,F+.03,KZ+.01), (1.90,.07,.41), CR, 'wood')
for s in (-1, 0, 1): W.box((BX+s*.61,F+.30,KZ+.195), (.55,.40,.03), ('#4f9cc0','#ffe0a0','#4f9cc0')[s+1], 'wood'); W.ball((BX+s*.61+(.20 if s < 1 else -.20),F+.32,KZ+.222), .024, YE); W.add([extr(star(.075,.035), .012, (BX+s*.61,F+.31,KZ+.218))], CR, res=.4)
W.block(BX, KZ, .98, .24); W.mark('kebang', BX, F+KH+.005, KZ+.04)
W.mark('chotreo', BX, 1.32, ZB+.10); [sao_treo(BX+q_, 1.86, ZB+.05, .06, 1.9) for q_ in (-1.02,-.62,.62,1.02)]
# lều vải sọc bên trái, trong có gối và đèn
TX, TZ, TW, TH = -2.38, -2.42, .74, 1.78
A0 = [(TX-TW,F,TZ+.62), (TX+TW,F,TZ+.62), (TX+TW,F,TZ-.62), (TX-TW,F,TZ-.62)]; TOP = (TX, TH, TZ-.05)
def vai(P, n): return np.where((np.sin((P[:,0]*1.0+P[:,2]*.6)*21) > .1)[:,None], hexrgb('#fff4e0'), hexrgb('#f28a78'))
for (p, q, nn) in ((A0[3],A0[0],(-1,.4,0)), (A0[1],A0[2],(1,.4,0)), (A0[2],A0[3],(0,.4,-1))):
    m = 7; vs = [tuple(p[i]+(q[i]-p[i])*k/m for i in range(3)) for k in range(m+1)]+[TOP]
    for k in range(m): W.mesh([vs[k],vs[k+1],TOP], [(0,1,2)], ('#fff4e0','#f28a78')[k%2], 'trim', flip_to=nn, bake=False); W.mesh([tuple(v*(.985 if i != 1 else 1)+(TX*.015 if i == 0 else TZ*.015 if i == 2 else 0) for i, v in enumerate(p_)) for p_ in (vs[k],vs[k+1],TOP)], [(0,1,2)], ('#ffe8c0','#ffc0a0')[k%2], 'trim', flip_to=tuple(-v for v in nn), bake=False)
for s in (-1, 1):      # hai vạt trước vén sang bên
    b0 = (TX+s*TW,F,TZ+.62); b1 = (TX+s*TW*.42,F+.02,TZ+.68); mid = (TX+s*TW*.40,.74,TZ+.42)
    for fl in ((0,.2,1), (0,-.2,-1)): W.mesh([b0,b1,mid], [(0,1,2)], '#f28a78', 'trim', flip_to=fl, bake=False); W.mesh([b0,mid,TOP], [(0,1,2)], '#fff4e0', 'trim', flip_to=fl, bake=False)
W.add([cap((TX+a*TW,F,TZ+b*.62), (TX-a*.10,TH+.16,TZ-.05-b*.08), .024) for a in (-1,1) for b in (-1,1)], '#d8a878', 'wood', res=.35); W.ball((TX,TH+.02,TZ-.05), .055, YE)
W.add([box((TX,F+.05,TZ+.05), .60,.06,.50,.05)], '#7cc4d8', res=.5); goi(TX-.26,F+.27,TZ-.22,'#ffd062',.20,8); goi(TX+.24,F+.27,TZ-.24,'#8cc8a8',.19,-10); goi(TX+.02,F+.22,TZ-.05,'#f4a0b8',.15,4); sao_treo(TX, 1.12, TZ-.02, .10, TH-.05); W.block(TX, TZ, TW+.04, .66)
# ô cửa vòm nhìn trăng, bệ ngồi
MX, MY = 1.62, 1.42
W.add(cyl((MX,MY+.24,ZB-.03),(MX,MY+.24,ZB+.05), .62, n=32), CR, 'trim', res=.6); W.box((MX,MY-.08,ZB+.01), (1.24,.66,.08), CR, 'trim')
W.add(cyl((MX,MY+.24,ZB),(MX,MY+.24,ZB+.062), .53, n=32), grad('#3f66b4', '#28438c', MY-.1, MY+.8), 'trim', res=.6); W.box((MX,MY-.02,ZB+.026), (1.06,.54,.072), grad('#7c9cd8', '#3f66b4', MY-.3, MY+.26), 'trim')
W.add([cyl((MX+.20,MY+.42,ZB+.06),(MX+.20,MY+.42,ZB+.070), .135, n=20)], '#fff2b8', 'glow', bake=False, res=.5); dots(W, [(MX+a,MY+b,ZB+.072) for a, b in ((-.30,.42),(-.12,.58),(-.38,.16),(-.05,.24),(.38,.14),(.06,.02))], .014, '#fff6c8')
W.add([ell((MX+a,MY-.24,ZB+.064), b,.10,.010) for a, b in ((-.28,.24),(.10,.30),(.38,.14))], '#2f6f86', 'trim', res=.4)
W.box((MX,MY+.16,ZB+.075), (.035,1.02,.03), CR, 'trim'); W.box((MX,MY+.12,ZB+.075), (1.06,.035,.03), CR, 'trim'); W.box((MX,MY-.40,ZB+.09), (1.42,.07,.20), CR, 'trim')
for s in (-1, 1): W.add([box((MX+s*.76,MY-.02,ZB+.10), .13,.62,.035,.03)], lambda P, n: mix('#f4a068', '#ffd8a8', ss(np.sin(P[:,0]*60), -.4, .8)), res=.6)
W.add([cap((MX-.95,MY+.66,ZB+.10),(MX+.95,MY+.66,ZB+.10), .022)], YE, res=.35)
W.box((MX,F+.19,ZB+.24), (1.30,.38,.42), '#f6d49c', 'wood'); W.add([box((MX,F+.42,ZB+.24), .64,.05,.21,.04)], '#5a9cc8', res=.5); goi(MX-.42,F+.60,ZB+.16,'#ffd062',.15,10); goi(MX+.44,F+.60,ZB+.16,'#f28a78',.15,-8); W.block(MX, ZB+.24, .67, .24); [W.box((MX+s*.32,F+.18,ZB+.457), (.54,.26,.02), '#fff0d0', 'wood') for s in (-1,1)]
W.shelf(2.86, ZB+.20, .62, 1.72, .30, 4, fill='books', col='#e8bc84'); vz(W, 2.80, 1.77, ZB+.20, '#5aa6c0', '#f28aa4', .9)
# bàn thấp đặt Cuốn Sách Cổ, Bé Mọt Giấy đứng trên bàn
QX, QZ, QH = 1.42, -1.42, .40; W.table(QX, QZ, 1.50, .78, QH, id='ban', col='#e0b07c', y=F); W.obs.pop(); W.block(QX-.36, QZ, .39, .39); W.block(QX+.40, QZ+.37, .37, .03); W.block(QX+.40, QZ-.37, .37, .03); W.block(QX+.74, QZ, .03, .39); W.deck(QX-.75, QX+.75, QZ-.39, QZ+.39, QH+F); W.box((QX,QH+F+.005,QZ), (1.30,.010,.62), '#5a9cb4', 'trim'); W.box((QX,QH+F+.009,QZ), (1.22,.010,.55), '#c4e8ea', 'trim')
vong(-.35, -1.35, 1.10, ('#3c80b0', '#fff2dc', '#f2a05c', '#fff2dc', '#f4a0b8'), F+.012)
for x, y, r in ((-2.75,2.02,.095), (-1.95,2.14,.075), (-1.62,1.94,.06), (.62,2.10,.085), (1.18,1.98,.065), (2.35,2.10,.095), (2.85,1.92,.07)): sao_treo(x, y, -.95, r, 2.36)
for k, (x, c) in enumerate(((-1.72,'#f28a78'),(.68,'#ffd062'))): W.picture(x, 1.80 if k else 1.72, ZB, .36, .40, 'flower' if k else 'star') if k else None
W.box((2.62,F+.17,-1.02), (.46,.34,.34), '#6cb4c8', 'wood'); W.box((2.62,F+.36,-1.02), (.50,.05,.38), CR, 'wood'); W.add([ell((2.62,F+.50,-1.02), .11,.11,.11)], lambda P, n: np.where((np.sin(np.arctan2(n[:,2],n[:,0])*3) > 0)[:,None], hexrgb('#ef6f5c'), hexrgb('#fff4dc')), res=.6); W.block(2.62, -1.02, .25, .19)
W.books(-1.30, F+KH+.005, KZ+.02, 2, .62, lying=True) if 0 else None
W.bunting((-3.1,2.24,-.42), (3.1,2.24,-.42), 17, .12, cols=('#f27a6a','#ffd85a','#5fb0d8','#82c086','#c8a4e4'))
pt(W, -3.75, -.30, .21, .32, '#4a88a6', fl='#ffd85a'); pt(W, 3.75, -.30, .21, .32, '#e8a878', fl='#f29eb6'); shr(W, -4.7, -.95, .46, fl='#fff0b0'); shr(W, 4.7, -1.0, .46, fl='#f8c0d0'); W.fence(-6.4, -2.0, -3.9, -2.0); W.fence(3.9, -2.0, 6.0, -2.0); W.lamp(-4.35, -1.35, 1.75, '#4f7a8c')
W.tree(-5.2, -3.8, 1.2); W.tree(5.1, -4.0, 1.15); W.house(-6.0, -7.4, w=3.2, d=2.6, wh=2.0, rh=3.5, wall=('plaster', '#f6ead2'), roof=('tiles', '#6fa4b8'), ridge='#5a88a0'); W.window(-6.0, 1.15, -7.4, .8, .8, shutters='#e0895c', glow=True)
# ═════ b · hiên đọc sách với Ba
W.zone('b'); HZ = -.55; HB = HZ-2.75+.04
W.room(0, HZ, w=5.7, d=2.75, h=2.34, wall=('plaster', '#d4eee4'), floor=('planks', '#f6dcb4'), roof=('shingle', '#7a9cd0'), rtype='shed', side=.42, posts='#fff6e6', beam='#fff6e6')
W.window(0, 1.52, HB, 1.25, .92, glow=True); W.curtain(0, 1.60, HB+.06, 1.72, 1.10, '#f6a884')
for s in (-1, 1): W.shelf(s*1.82, HB+.17, 1.42, 2.06, .30, 5, fill='books' if s < 0 else 'mix', col='#e8b880'); W.box((s*1.82,2.13,HB+.17), (1.54,.07,.38), '#c8906c', 'wood')
vz(W, -2.20, 2.16, HB+.17, '#5aa6c0', '#f28aa4', .9); W.add([ell((1.62,2.30,HB+.17), .125,.125,.125)], lambda P, n: mix('#4a9cc8', '#8ccc70', ss(nz3(P, 9), .05, .2)), res=.5); W.cyl((1.62,2.16,HB+.17), .07, .03, BR)
# ghế dài có lưng, nhiều gối
GZ_ = -2.78; W.add([box((0,F+.22,GZ_), .98,.17,.26,.06)], '#4f94c0', res=.6); W.add([box((0,F+.60,GZ_-.20), .98,.34,.09,.08)], lambda P, n: mix('#4f94c0', '#8cc4e4', ss(n[:,1]+n[:,2]*.3, -.2, 1)), res=.6); [W.add([box((s*1.02,F+.34,GZ_+.02), .10,.30,.27,.08)], '#6cb0d8', res=.6) for s in (-1,1)]; goi(-.72,F+.58,GZ_-.04,'#ffd062',.19,9); goi(.76,F+.58,GZ_-.04,'#f28a78',.19,-9); goi(.05,F+.56,GZ_-.06,'#f4c4d8',.17,0); W.block(0, GZ_, 1.12, .28)
# bàn thấp trước ghế
W.table(0, -1.30, 1.56, .58, .40, id='banb', col='#e0b07c', y=F); vong(0, -1.45, 1.55, ('#f2a05c', '#fff2dc', '#6cb4c8', '#fff2dc', '#f2a05c', '#ffe0a0'), F+.010)
W.teaset(.52, F+.40, -1.34, '#7ab8c8', .8); W.books(-.66, F+.40, -1.34, 3, .72, lying=True)
W.deck(.16, .92, -2.36, -1.72, -.10); W.obs and None
# chậu cây, chỗ Bác Cú đứng: gốc cây cưa phẳng
W.cyl((-2.12,F,-2.05), .27, .20, '#c89870', prof='wood'); W.cyl((-2.12,F+.20,-2.05), .24, .012, '#f4d8a4'); W.deck(-2.40, -1.84, -2.33, -1.77, F+.212)
lampL(W, -1.05, 2.3, -1.9, '#f6b45c', .32); lampL(W, 1.05, 2.3, -1.9, '#6cb4c8', .32)
for x, y, r in ((-2.35,2.02,.09), (-1.55,1.92,.065), (1.50,1.94,.07), (2.35,2.04,.09)): sao_treo(x, y, HZ+.10, r, 2.34)
climb(W, line((-2.95,2.46,HZ+.34), (2.95,2.46,HZ+.34), 17), .15, '#b48ae8', n=3); climb(W, line((-2.90,2.3,HZ+.10), (-2.92,.6,HZ+.12), 6), .12, '#c8a4f0', n=2); climb(W, line((2.90,2.3,HZ+.10), (2.92,.9,HZ+.12), 5), .12, '#c8a4f0', n=2)
for k in range(12): x = -2.7+.49*k; W.add([ell((x,2.26-.055*j,HZ+.40), .050-.010*j,.040,.050-.010*j) for j in range(3)], lambda P, n: mix('#9468d8', '#dcc0fa', ss(n[:,1], -.4, .9)), 'foliage', res=.3)
W.box((2.35,F+.22,-1.35), (.50,.40,.36), CO, 'wood'); W.box((2.35,F+.44,-1.35), (.54,.05,.40), CR, 'wood'); W.books(2.35, F+.465, -1.35, 5, .85); W.block(2.35, -1.35, .28, .21); pt(W, 2.45, -2.45, .20, .34, TE, fl='#ffd85a', y=F); pt(W, -2.48, -.95, .17, .28, '#4a88b4', fl='#f58ab0', y=F)
W.fence(-6.2, -1.9, -3.4, -1.9); W.fence(3.4, -1.9, 6.0, -1.9); shr(W, -3.7, -.85, .46, fl='#c8a4f0'); shr(W, 3.8, -.85, .46, fl='#fff0b0'); W.tree(-4.6, -3.7, 1.2); W.tree(4.7, -3.8, 1.25); W.lamp(3.55, -1.35, 1.8, '#4f7a8c'); den(-3.62, 1.55, -1.45, .15); W.add(cap((-3.62,0,-1.62),(-3.62,1.86,-1.62), .035), BR, 'wood', res=.35); W.add(cap((-3.62,1.84,-1.62),(-3.62,1.90,-1.40), .022), BR, 'wood', res=.35); W.block(-3.62, -1.62, .1)
W.house(4.9, -7.6, w=3.2, d=2.6, wh=2.0, rh=3.5, wall=('clapboard', '#ffe6bc'), roof=('shingle', '#e88468')); W.window(4.9, 1.2, -7.6, .8, .8, shutters=TE, glow=True)
# ═════ c · Hội Thơ ở sân đình
W.zone('c'); GX = 1.05
gia_sach(W, GX, -1.55, wood_=('#c86a4c', '#94443c'), top='#d89a68', kieu='go')
W.paving(-4.6, 6.4, -4.2, -.90, 'paving', '#ffe6c8')
W.cyl((GX+.95,0,-1.12), .185, .24, '#4a94ac'); W.cyl((GX+.95,.24,-1.12), .205, .035, YE); W.deck(GX+.72, GX+1.18, -1.34, -.90, .275)      # đôn sứ của Bé Mọt Giấy
# đình: nền cao, bốn cột son, mái cong, vách sáng đèn
DX_, DZ_, DW_, DD = .55, -4.55, 6.6, 2.1
W.box((DX_,.16,DZ_-DD/2+.10), (DW_+.5,.32,DD+.5), '#e8e0d0', 'stone', 'stonewall'); W.box((DX_,.33,DZ_-DD/2+.12), (DW_+.6,.05,DD+.6), '#fff4e0', 'stone'); W.box((DX_,.08,DZ_+.62), (2.2,.16,.34), '#f0e8d8', 'stone'); W.block(DX_, DZ_-DD/2+.1, DW_/2+.3, DD/2+.35); W.clear(DX_-3.7, DX_+3.7, DZ_-DD-.3, DZ_+.9)
ZW = DZ_-DD+.05; W.mesh([(DX_-DW_/2,.35,ZW),(DX_+DW_/2,.35,ZW),(DX_+DW_/2,2.3,ZW),(DX_-DW_/2,2.3,ZW)], [(0,1,2,3)], '#ffe8c0', 'architecture', 'plaster', flip_to=(0,0,1))
for s in (-1, 1):
    W.mesh([(DX_+s*DW_/2,.35,ZW),(DX_+s*DW_/2,.35,DZ_-.4),(DX_+s*DW_/2,2.3,DZ_-.4),(DX_+s*DW_/2,2.3,ZW)], [(0,1,2,3)], '#ffe8c0', 'architecture', 'plaster', flip_to=(-s,0,0))
    for px in (.34, 1.0): W.cyl((DX_+s*DW_/2*px,.35,DZ_), .115, 1.98, DO, prof='trim'); W.cyl((DX_+s*DW_/2*px,.35,DZ_), .17, .12, '#fff0d8', prof='stone'); W.cyl((DX_+s*DW_/2*px,1.98,DZ_), .13, .07, VG); W.cyl((DX_+s*DW_/2*px,.56,DZ_), .128, .05, VG)
W.box((DX_,2.36,DZ_), (DW_+.35,.20,.20), '#e85a40', 'trim'); W.box((DX_,2.20,DZ_+.02), (DW_+.2,.05,.14), VG, 'trim')
W._roof(DX_-DW_/2-.15, DX_+DW_/2+.15, DZ_+.35, DZ_-DD-.35, 2.46, 3.72, 'x', .42, 'curvedtile', '#e0694e', curve_=.85, ridge='#3f8fa8', trimcol='#3f9cb0')
for s in (-1, 1): W.add(tube([(DX_+s*(DW_/2+.35),3.80,DZ_-DD/2),(DX_+s*(DW_/2+.62),3.98,DZ_-DD/2),(DX_+s*(DW_/2+.72),4.18,DZ_-DD/2),(DX_+s*(DW_/2+.56),4.28,DZ_-DD/2)], .07), '#3f9cb0', 'roof', res=.4)
W.add([ell((DX_,4.02,DZ_-DD/2), .20,.20,.07)], '#ffd23c', 'glow', bake=False, res=.5); W.add([cap((DX_+.20*math.cos(a),4.02+.20*math.sin(a),DZ_-DD/2),(DX_+.34*math.cos(a+.25),4.02+.34*math.sin(a+.25),DZ_-DD/2), .035,.010) for a in np.linspace(0,math.pi,6)], '#f0a03c', res=.35)
W.sign('Hội Thơ', (DX_+.45, 2.34, DZ_+.80), 1.9, .48, bg='#c8302a', fg='#ffe08a', edge='#f0b848')
for x, sh in ((-2.15,'#3f9cb0'), (2.15,'#3f9cb0')): W.window(DX_+x, 1.32, ZW, 1.0, 1.05, shutters=sh, glow=True)
W.add(cyl((DX_,1.42,ZW),(DX_,1.42,ZW+.05), .66, n=30), DO, 'trim', res=.6); W.add(cyl((DX_,1.42,ZW+.01),(DX_,1.42,ZW+.07), .58, n=30), '#ffe6a0', 'glow', bake=False, res=.6)
for k in range(4): den(DX_-DW_/2+.55+(DW_-1.1)*k/3, 1.86, DZ_+.06, .19, day=.24)
W.fence(DX_-DW_/2, DZ_-.02, DX_-DW_/2*.40, DZ_-.02, 'rail', '#e86a50') if 0 else None
# cây mơ hoa treo thơ lụa đỏ, bên trái
def hoa(x, z, s, seed):
    r = np.random.default_rng(seed); W.add([cap((x,-.1,z),(x+.06*s,1.25*s,z), .19*s,.13*s)]+[cap((x+.06*s,1.2*s,z),(x+a*s,b*s,z+c*s), .09*s,.04*s) for a, b, c in ((-1.0,2.0,.15),(1.0,2.05,.1),(-.25,2.35,-.2),(.45,2.3,.3))], lambda P, n: mix('#7c6068', '#c4a094', ss(n[:,0]*-.4+n[:,2]*.6, -.3, .9)), 'wood', res=.5)
    for a, b, c, q in ((-1.05,2.15,.0,.42),(1.0,2.2,.0,.42),(0,2.62,-.1,.52),(-.45,2.35,.3,.36),(.55,2.45,.3,.36)): W.add([ell((x+a*s,b*s,z+c*s), q*s*1.15,q*s*.80,q*s)], lambda P, n: mix('#e87a9c', '#ffd4e0', ss(n[:,1]*.7+n[:,2]*.3+nz3(P,5)*.5, -.6, .8)), 'distant', bake=False, res=.75)
    bloom(W, [(x+r.uniform(-1.4,1.4)*s,(2.25+r.uniform(-.25,.6))*s,z+r.uniform(.42,.62)*s) for _ in range(26)], .062*s, '#fff0f4', 'distant'); W.block(x, z, .22*s)
hoa(-3.35, -2.95, 1.05, 4); hoa(6.35, -3.15, 1.0, 7)
def tho(x, y, z, t, c='#d8382c', w=.30): W.sign(t, (x,y,z), w, w, bg=c, fg='#ffe08a', edge='#f0b848'); W.add(cap((x,y+w/2+.03,z-.02),(x,y+w/2+.32,z-.02), .006), '#f0dcb0', res=.14); W.add([cap((x+s*.08,y-w/2-.03,z-.02),(x+s*.08,y-w/2-.19,z-.02), .014,.026) for s in (-1,1)], '#ff7a50', res=.24)
tho(-4.05, 1.52, -2.50, 'Thơ'); tho(-3.02, 1.42, -2.42, 'Chí', '#2f86a0'); tho(5.72, 1.52, -2.70, 'Vui', '#2f86a0'); tho(6.75, 1.45, -2.70, 'Nên')
# cột đèn, dây đèn lồng ngang sân
def cotden(x, z, h=2.72): W.add([cap((x,0,z),(x,h,z), .045,.036)], DO, 'trim', res=.4); W.ball((x,h+.05,z), .07, VG); W.cyl((x,0,z), .13, .10, '#fff0d8', prof='stone'); W.block(x, z, .13)
PL, PR, PZ_ = GX-3.75, GX+3.75, -2.62
for x in (PL, PR): cotden(x, PZ_, 3.28)
W.mark('daylA', GX, 2.88, PZ_+.02); W.mark('dayden', GX, 2.10, -2.42)
dayden((PL,2.95,PZ_), (DX_-DW_/2-.1,2.95,DZ_+.5), 3, .22, .13); dayden((PR,2.95,PZ_), (DX_+DW_/2+.1,2.95,DZ_+.5), 3, .22, .13)
dayden((PL,2.90,PZ_), (-6.6,2.5,-2.9), 4, .30, .14, (('#ffb45c','#e8341f'),('#fff0a0','#f0a02c'))); dayden((PR,2.90,PZ_), (8.6,2.5,-3.2), 4, .30, .14, (('#ffb45c','#e8341f'),('#fff0a0','#f0a02c')))
# xà treo ba chiếc đèn lồng lớn cho bé thắp
W.add([cap((GX-1.55,0,-2.42),(GX-1.55,2.12,-2.42), .038), cap((GX+1.55+.55,0,-2.42),(GX+1.55+.55,2.12,-2.42), .038), cap((GX-1.70,2.10,-2.42),(GX+2.25,2.10,-2.42), .036)], '#c8503c', 'wood', res=.4); W.block(GX-1.55, -2.42, .09); W.block(GX+2.10, -2.42, .09); [W.ball((GX+q,2.10,-2.42), .055, VG) for q in (-1.70,2.25)]
# trống hội trên giá, bên trái
TX, TZ = -2.05, -3.15; W.add([cap((TX+s*.42,0,TZ),(TX+s*.30,1.02,TZ), .035) for s in (-1,1)]+[cap((TX-.42,.30,TZ),(TX+.42,.30,TZ), .025)], '#a8543c', 'wood', res=.4); W.add([cyl((TX,.70,TZ-.24),(TX,.70,TZ+.24), .33, n=22)], '#d8402f', res=.6); W.add([cyl((TX,.70,TZ+.235),(TX,.70,TZ+.25), .30, n=22)], '#fff2d4', res=.6); W.add([extr(star(.12,.055), .012, (TX,.70,TZ+.256))], VG, res=.4); dots(W, [(TX+.30*math.cos(a),.70+.30*math.sin(a),TZ+.255) for a in np.arange(0,6.2,.42)], .016, YE); W.block(TX, TZ, .46, .3)
# quầy đèn: kệ bậc bày đèn nhiều màu, bên phải
QX, QZ = 4.45, -3.05
for k, (y, z, w) in enumerate(((.26,QZ+.22,1.5), (.58,QZ,1.5))): W.box((QX,y/2,z), (w,y,.30), ('#3f9cb0','#e8b880')[k], 'wood'); W.box((QX,y+.015,z), (w+.08,.03,.34), CR, 'wood'); [den(QX-.55+.37*j, y+.17, z, .115, (('#fff0a0','#f0a02c'),('#ffc4dc','#f0609c'),('#c4f0ff','#3f9cd8'),('#e4ffb0','#5cb84c'))[(j+k)%4], 0, False) for j in range(4)]
W.block(QX, QZ+.1, .80, .36)
W.add([cap((QX+s*.82,0,QZ-.10),(QX+s*.82,1.62,QZ-.10), .034) for s in (-1,1)], BR, 'wood', res=.35); W.mesh([(QX-1.0,1.88,QZ-.35),(QX+1.0,1.88,QZ-.35),(QX+1.0,1.52,QZ+.40),(QX-1.0,1.52,QZ+.40)], [(0,1,2,3)], lambda P, n: np.where((np.sin((P[:,0]-W.x0*0)*15.7) > 0)[:,None], hexrgb('#fff4e0'), hexrgb('#5ab0d0')), 'roofo', flip_to=(0,1,1)); W.awning(QX, 1.54, QZ+.02, 2.0, .42, '#5ab0d0', '#fff4e0', .20, 8)
# cờ hội năm màu
def co(x, z, h=2.5, s=1):
    W.add(cap((x,0,z),(x,h,z), .028,.020), '#d8a878', 'wood', res=.35); W.ball((x,h+.03,z), .045, VG); W.block(x, z, .08)
    for k, (c, q) in enumerate((('#3f8fd0',.40),('#ffd23c',.31),('#e8402f',.22),('#5cb85c',.13))): cx, cy = x+s*.44, h-.44; W.mesh([(cx-q,cy-q,z+.003*k),(cx+q,cy-q,z+.003*k+.02),(cx+q,cy+q,z+.003*k+.02),(cx-q,cy+q,z+.003*k)], [(0,1,2,3)], c, 'trim', flip_to=(0,0,1), bake=False)
    V_, F_ = [], []; cx, cy, q = x+s*.44, h-.44, .40      # diềm răng cưa
    for j in range(7):
        t0, t1 = -q+2*q*j/7, -q+2*q*(j+1)/7; tm = (t0+t1)/2
        for tri in (((cx+t0,cy+q),(cx+t1,cy+q),(cx+tm,cy+q+.10)), ((cx+t0,cy-q),(cx+t1,cy-q),(cx+tm,cy-q-.10)), ((cx+s*q,cy+t0),(cx+s*q,cy+t1),(cx+s*(q+.10),cy+tm))): F_.append(tuple(range(len(V_), len(V_)+3))); V_ += [(u,v,z+.004) for u, v in tri]
    W.mesh(V_, F_, '#ff6a50', 'trim', flip_to=(0,0,1), bake=False)
co(-5.25, -2.35, 2.35, 1); co(7.7, -2.6, 2.4, -1); co(DX_-4.35, -5.2, 3.2, -1); co(DX_+4.35, -5.2, 3.2, 1)
# chậu hoa, đèn đá, cây xa
pt(W, -1.05, -2.92, .17, .28, '#3f8fa8', fl='#ffd85a'); pt(W, 3.55, -2.20, .17, .28, '#3f8fa8', fl='#ffd85a'); pt(W, DX_-1.35, DZ_+.72, .2, .3, '#4a88b4', fl='#f58ab0'); pt(W, DX_+1.35, DZ_+.72, .2, .3, '#4a88b4', fl='#f58ab0')
shr(W, -5.6, -1.15, .45, fl='#f8c0d0'); shr(W, 6.95, -1.15, .45, fl='#fff0b0'); W.tree(-5.6, -5.4, 1.25); W.tree(7.0, -5.8, 1.3); W.tree(-3.9, -7.6, 1.2); W.tree(5.4, -8.2, 1.2); bam(W, -6.6, -3.5, 1.0, 5)
W.zone('all', 0); forest_dry(W, .85, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
