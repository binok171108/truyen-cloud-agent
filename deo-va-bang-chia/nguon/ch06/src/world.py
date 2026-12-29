# Chương 6 · Cứu trứng ngày bão.  a: sân nông trại, chuồng gà đỏ gạch nhạt mái dốc có gà gió, nhà của Ba, đống rơm, cối xay gió (x -12) · b: xưởng gỗ, bàn dài, lồng ấp có đèn, bàn nhỏ (x 0) · c: rừng chuối sau bão, vũng nước, nấm, tổ kiến (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from kitchen import straw
from deco import bale, cushion, curls
W = World('/home/user/book/ch06', zones=dict(a=-12, b=0, c=12), theme='autumn', seed=606, path='dirt', theme_over=dict(ground=['#a4b850', '#c4c860', '#8aa84a'], grass=['#d8dc74', '#b4c45c', '#8cac4c', '#5f8c4c'], leaf=['#c0625c', '#e8885a', '#f4b45c', '#fbdc84'], flowers=dict(butter=1.2, daisy=1.2, lavender=.6)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, PK, WD, DK = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#e2b886', '#a87c5c'
def pt(W, x, z, r=.2, h=.3, col='#4a88a6', fl=None, plant='#64b84a', y=None):
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.65,0), (r,h*.85), (r*1.1,h*.86), (r*1.1,h), (0,h*.92)], (x,y,z), n=14), col, res=1)
    W.add([ell((x+math.cos(a)*r*.5, y+h+r*(.55+.25*(k%2)), z+math.sin(a)*r*.5), r*.70) for k, a in enumerate((.5,2.07,3.64,5.21))], lambda P, n: mix('#3f9454', plant, ss(n[:,1], -.3, .8)), 'foliage', res=.2)
    if fl: dots(W, [(x+math.cos(a)*r*.9, y+h+r*(.95+.40*(k%2)), z+math.sin(a)*r*.75+.05) for k, a in enumerate(np.linspace(0,6.28,9)[:-1])], .042, fl)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def shr(W, x, z, s=.4, fl=None, c=('#3f9454', '#a8dc62')):
    y = W.h(W.x0+x, z); W.add([ell((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s) for k in range(3)], lambda P, nn: mix(c[0], c[1], ss(nn[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.24)
    if fl: q = [W.rs.uniform(.45,.95) for _ in range(8)]; dots(W, [(x+math.cos(math.pi*(k+.5)/8)*q[k]*s, y+(.57+.5*math.sin(math.pi*(k+.5)/8)*q[k])*s, z+.50*s-.16*s*q[k]) for k in range(8)], .046, fl)
def nam(x, z, s=1.0, c='#f0826c', y=None):      # cây nấm mũ tròn chấm trắng
    y = W.h(W.x0+x, z) if y is None else y; W.add(cap((x,y-.02,z), (x,y+.13*s,z), .038*s,.030*s), CR, res=.4); W.add(lathe([(0,.10*s),(.10*s,.11*s),(.115*s,.135*s),(.085*s,.195*s),(.035*s,.22*s),(0,.222*s)], (x,y,z), n=16), c, res=.8); dots(W, [(x+.062*s*math.sin(a),y+.190*s-.018*s*abs(math.sin(a)),z+.052*s) for a in (-1.2,0,1.2)], .017*s, CR)
def vung(cx, cz, a, b, seed=0):      # vũng nước mưa: bùn ướt quanh mép, mặt nước xanh nhạt có vệt sáng
    q = [(math.cos(t)*(1+.10*math.sin(3*t+seed)), math.sin(t)*(1+.12*math.sin(2*t+seed*2))) for t in np.linspace(0,6.2832,29)[:-1]]
    for k, (s, y, c) in enumerate(((1.22,.012,'#a8886c'), (1.0,.020,'#9cd0e4'))): W.mesh([(cx,y,cz)]+[(cx+x*a*s,y,cz+z*b*s) for x, z in q], [(0,1+i,1+(i+1) % 28) for i in range(28)], c if k == 0 else (lambda P, n: mix('#7cbcd8', '#d4f0f4', ss(nz3(P,2.4)+(P[:,2]-cz)*-.8, -.5, .7))), 'stone', flip_to=(0,1,0), bake=(k == 0))
    W.add([ell((cx-a*.30,.022,cz-b*.25), a*.30,.002,b*.07), ell((cx+a*.22,.022,cz+b*.30), a*.18,.002,b*.05)], '#ffffff', res=.3); W.clear(cx-a*1.2, cx+a*1.2, cz-b*1.2, cz+b*1.2)
# ═════ a · sân nông trại
W.zone('a'); CZ = -1.75
W.house(0, CZ, w=3.7, d=1.7, wh=1.60, rh=2.55, axis='x', wall=('clapboard', '#f0a08c'), roof=('shingle', '#7fb0c4'), ridge='#4a88a6')      # chuồng gà đỏ gạch nhạt, mái dốc xanh khói về phía trước
W.box((0,2.17,-2.10), (.86,.05,.56), WD, 'wood'); W.add([cap((s*.36,1.80,-1.86), (s*.36,2.15,-1.86), .024) for s in (-1,1)], DK, 'wood', res=.4)      # bệ gỗ kê ổ trứng trên mái
W.box((-1.10,.86,CZ+.03), (.56,.62,.05), CR, 'trim'); W.box((-1.10,.84,CZ+.045), (.44,.52,.05), '#5c4458', 'trim'); W.add(cyl((-1.10,1.10,CZ+.02), (-1.10,1.10,CZ+.055), .22, n=20), '#5c4458', 'trim', res=.8)
W.mesh([(-1.32,.55,CZ+.06),(-.88,.55,CZ+.06),(-.88,.02,CZ+.92),(-1.32,.02,CZ+.92)], [(0,1,2,3)], '#d8a468', 'wood', flip_to=(0,1,0)); [W.box((-1.10,.50-.088*k,CZ+.15+.142*k), (.42,.025,.03), '#a8704a', rot=(32,0,0)) for k in range(6)]; W.block(-1.10, CZ+.48, .24, .42)
for x in (.35, 1.25): W.window(x, .98, CZ, .52, .52, shutters='#458a88'); W.box((x,.66,CZ+.07), (.62,.10,.12), '#c49464', 'wood'); dots(W, [(x-.24+.08*k,.74+.02*(k % 2),CZ+.10) for k in range(7)], .042, YE)
W.sign('Nhà Gà', (.80, 1.42, CZ+.05), .84, .24, bg='#3f8fa8'); W.block(0, -2.6, 1.9, .86)
W.clear(-3.3, 3.5, -1.5, .1); W.mesh([(0,.008,-.72)]+[(3.35*math.cos(t)*(1+.05*math.sin(5*t)),.008,-.72+.80*math.sin(t)*(1+.06*math.sin(4*t+1))) for t in np.linspace(0,6.2832,41)[:-1]], [(0,1+k,1+(k+1) % 40) for k in range(40)], lambda P, n: mix('#dcc094', '#f2e0b8', ss(nz3(P,2.2)+nz3(P,9)*.3, -.5, .6)), 'stone', flip_to=(0,1,0))      # sân đất nhạt trước chuồng
# nhà của Ba, cửa sổ to
W.house(-4.75, -3.05, w=3.0, d=2.2, wh=2.05, rh=3.35, axis='x', wall=('plaster', '#fff2dc'), roof=('tiles', '#e58a74')); W.window(-4.35, 1.18, -3.05, 1.05, .82, shutters='#4a88a6'); W.box((-4.35,.70,-2.96), (1.25,.13,.18), '#c49464', 'wood'); W.add([ell((-4.85+.14*k,.80,-2.95), .09,.065,.08) for k in range(8)], lambda P, n: mix('#3f9454', '#94d054', ss(n[:,1], -.3, .8)), 'foliage', res=.2); dots(W, [(-4.88+.115*k,.875+.02*(k % 2),-2.90) for k in range(10)], .044, '#f29eb6'); W.door(-5.65, -3.05, .72, 1.6, '#458a88')
# đống rơm, xe cút kít, cối xay gió, hàng rào, bí ngô
W.add([ell((3.05,.05,-2.35), .92,.70,.72), ell((3.05,.62,-2.35), .58,.62,.50), ell((3.05,1.08,-2.35), .26,.42,.24)], lambda P, n: mix('#cf9a40', '#ffe69c', ss(nz3(P*np.array([1,.3,1]), 16, 3)+n[:,1]*.5+n[:,2]*.2, -.6, .9)), res=.7); W.add(cap((3.62,.55,-1.98), (3.42,1.62,-2.10), .018), '#a87c5c', 'wood', res=.4); W.add([cap((3.42+d,1.62,-2.10), (3.41+d*1.1,1.86,-2.12), .010) for d in (-.07,0,.07)]+[cap((3.34,1.63,-2.10), (3.50,1.63,-2.10), .011)], '#7c8ca4', res=.4); W.block(3.05, -2.35, .92, .66); W.clear(2.1, 4.0, -3.1, -1.6)
bale(W, 2.25, -1.62, s=.52, col='#f0c866', strap='#b8743c', yaw=10); bale(W, 4.35, -1.75, s=.50, col='#f0c866', strap='#b8743c', yaw=-14)
MX, MZ = 5.35, -5.2; W.add([cyl((MX,-.1,MZ), (MX,2.7,MZ), .92,.62, n=24)], '#fff4e2', 'architecture', res=.8); W.add([cyl((MX,2.68,MZ), (MX,2.78,MZ), .70, n=24), cyl((MX,2.78,MZ), (MX,3.35,MZ), .66,.10, n=24)], '#4f94ac', 'roof', res=.8); W.window(MX, 1.85, MZ+.74, .36, .44, shutters=None); W.door(MX, MZ+.93, .56, 1.2, '#e08a64'); W.cyl((MX,.0,MZ), .98, .16, '#d8d4c8', prof='stone'); W.add(cap((MX,2.55,MZ+.60), (MX,2.55,MZ+.86), .05), DK, 'wood', res=.4); W.block(MX, MZ, .9)
W.fence(-3.05, -2.75, -2.15, -2.75); W.fence(1.95, -3.4, 4.3, -3.4); W.fence(5.0, -2.9, 6.6, -2.9); W.fence(-7.2, -2.7, -6.4, -2.7)
for x, z, r in ((-2.55,-1.62,.20), (-2.16,-1.40,.15), (4.85,-1.05,.17)): W.add([ell((x+r*.42*math.sin(a),r*.72,z+r*.42*math.cos(a)), r*.66,r*.76,r*.66) for a in np.linspace(0,6.283,7)[:-1]], lambda P, n: mix('#e08038', '#ffc060', ss(n[:,1]*.6+n[:,2]*.5, -.6, .9)), res=.22); W.add(cap((x,r*1.35,z), (x+.03,r*1.8,z), .020), '#7c9c4c', res=.3); W.block(x, z, r)
wbasket(W, 1.72, -1.46, .15, .17, '#d8a868', fill='#f0c040'); W.barrel(-2.95, -1.95, .24, .55, col='#5a9cb4'); W.add(cyl((-2.95,.52,-1.95), (-2.95,.555,-1.95), .20, n=18), '#bfe6f4', res=.6)
straw(W, .05, -1.32, .30, .05); straw(W, 1.15, -1.28, .24, .045)
shr(W, -6.4, -1.4, .46, fl='#fff0b0'); shr(W, -3.55, -2.35, .40, fl='#f8c0d0'); shr(W, 5.6, -1.7, .46, fl='#fff0b0', c=('#c0625c','#f4b45c')); pt(W, -5.05, -1.55, .18, .30, '#4a88a6', fl='#ffd85a'); pt(W, -3.65, -1.25, .15, .25, '#458a88', fl='#f29eb6')
W.tree(-7.3, -4.4, 1.15); W.tree(-2.35, -5.4, 1.1); W.tree(1.2, -5.9, 1.1); W.tree(7.4, -4.9, 1.0); W.lamp(6.35, -2.1, 1.85, '#4f7a8c'); W.rock(-6.0, -.85, .16); W.rock(5.4, -.95, .14)
# ═════ b · xưởng gỗ
W.zone('b'); ZF, D_, H = -.30, 3.05, 2.32; ZW = ZF-D_+.04
W.room(0, ZF, 6.5, D_, H, wall=('plaster', '#e6f1ea'), floor=('deck', '#f6dcb8'), roof=('tiles', '#e58a74'), rtype='shed', posts='#fffaf0', beam='#5aa4b8', side=.52, fy=.06, wain='#7fc0c2', back_window=[(1.72,1.42,.86,.76)], ceiling='#fbeedc')
FY = .06
# bàn dài giữa xưởng
W.table(-.55, -1.70, 2.24, .58, .42, id='ban', col=WD, y=FY); W.box((-.55,.483,-1.70), (2.10,.010,.52), '#a4d6d8'); W.deck(-1.67, .57, -1.99, -1.41, .488)
# lồng ấp: thùng gỗ xanh, khay rơm, hai cọc và chụp đèn ấm
IX, IZ = -.52, -2.96; W.box((IX,FY+.27,IZ), (1.86,.54,.60), '#5aa4b8', 'wood'); W.box((IX,FY+.555,IZ), (1.96,.035,.66), CR, 'wood'); W.add([ell((IX+x,FY+.575,IZ), .36,.030,.27) for x in (-.55,0,.55)], lambda P, n: mix('#d8a848', '#ffe89a', ss(nz3(P*np.array([1,.3,1]), 40, 3)+n[:,1]*.4, -.5, .9)), res=.4)
W.box((IX,FY+.29,IZ+.305), (.90,.26,.02), '#fff0dc', 'wood'); W.sign('Lồng Ấp', (IX, FY+.29, IZ+.33), .80, .21, bg='#e87a64')
for s in (-1, 1): W.add([cap((IX+s*.96,FY+.55,IZ-.12), (IX+s*.96,1.62,IZ-.12), .026)], DK, 'wood', res=.4)
W.add(cap((IX-.98,1.62,IZ-.12), (IX+.98,1.62,IZ-.12), .026), DK, 'wood', res=.4)
for x in (-.50, .50): W.add([cap((IX+x,1.62,IZ-.06), (IX+x,1.42,IZ-.06), .008)], '#5a4a5c', res=.3); W.add(lathe([(.03,.16),(.05,.14),(.19,.0),(.175,.0),(.04,.12),(0,.13)], (IX+x,1.27,IZ-.06), n=20), CO, res=.9); W.ball((IX+x,1.275,IZ-.06), .062, '#ffeaa0', prof='glow', bake=False)
W.block(IX, IZ, .98, .34)
# bàn nhỏ bên phải: chỗ hai quả trứng thừa
W.box((2.32,FY+.36,-1.42), (1.02,.045,.60), '#f0b87c', 'wood'); W.add([box((2.32+sx*.44,FY+.17,-1.42+sz*.23), .030,.17,.030,.008) for sx in (-1,1) for sz in (-1,1)], DK, 'wood', res=.5); W.box((2.32,FY+.385,-1.42), (.90,.008,.50), '#fff2dc'); W.block(2.32, -1.42, .53, .32); W.deck(1.83, 2.81, -1.70, -1.13, FY+.39)
W.block(1.14, -3.05, .34, .16); W.block(-2.80, -2.66, .38, .26)      # chân máy chọn hộp
# tường treo đồ nghề, kệ, tranh, đèn, thùng gỗ, dăm bào
def cua(x, y, z): W.add(extr([(-.26,-.07),(.22,-.05),(.22,.03),(-.26,.07)], .012, (x,y,z), (0,0,-12)), '#a8bccc', res=.6); W.add(ring((x+.29,y-.07,z), .062, .020, axis='z', n=12), CO, res=.4)
def bua(x, y, z): W.add(cap((x,y-.20,z), (x,y+.10,z), .016), WD, res=.4); W.box((x,y+.12,z), (.17,.065,.055), '#6a7c98')
W.box((-2.38,1.50,ZW+.02), (1.12,.72,.04), '#f6d4a4', 'wood'); cua(-2.52, 1.66, ZW+.06); bua(-2.12, 1.52, ZW+.06); W.add([cap((-2.70+.13*k,1.36,ZW+.06), (-2.70+.13*k,1.20-.03*k,ZW+.06), .013+.003*k) for k in range(3)], '#5a9cb4', res=.4); W.add([cap((-2.70+.13*k,1.42,ZW+.06), (-2.70+.13*k,1.36,ZW+.06), .022) for k in range(3)], YE, res=.4)
W.wallshelf(1.72, .98, ZW, .92, fill='mix', col='#c49464') if 0 else None
W.box((2.72,1.52,ZW+.12), (.70,.04,.24), WD, 'wood'); W.add([cyl((2.50+.15*k,1.54,ZW+.12), (2.50+.15*k,1.66+.03*(k % 2),ZW+.12), .052, n=12) for k in range(4)], '#8cc8c4', res=.7); W.add([cyl((2.50+.15*k,1.66+.03*(k % 2),ZW+.12), (2.50+.15*k,1.685+.03*(k % 2),ZW+.12), .057, n=12) for k in range(4)], CO, res=.7); W.picture(.62, 1.62, ZW, .46, .38, 'hill')
W.add([box((-2.72+.11*k,FY+.50+.05*(k % 3),ZW+.12), .04,.50+.05*(k % 3),.018,.004,(-6,0,0)) for k in range(5)], lambda P, n: mix('#d8a468', '#f4d8a8', ss(nz3(P*np.array([6,.4,6]), 4), -.5, .6)), 'wood', res=.4); W.block(-2.5, ZW+.14, .36, .16)
W.crate(2.86, -2.78, .40, y=FY); W.barrel(2.30, -2.86, .20, .44, col='#5a9cb4', y=FY); logs_ = [(2.36,.05),(2.24,.05),(2.30,.16)]
W.add([ring((-2.55,FY+.02,-.86), .20, .03, n=14)]*0 or [ell((-2.6+.09*k,FY+.012,-1.0+.10*math.sin(k*2.3)), .035,.014,.022,(0,k*47,0)) for k in range(7)], '#f4d8a4', res=.25)
rug_ = W.rug(.30, -.72, 2.2, .72, '#5aa4b8', '#fff2dc', '#f0a07c', y=FY+.006); lampL(W, 1.30, 1.98, -1.35, '#f0826c', drop=.36); lampL(W, -2.35, 1.98, -1.35, '#5a9cb4', drop=.36)
# vách trái: cuộn dây, tranh, tạp dề
XL = -3.225; W.add([ring((XL,1.42,-2.05), .15-.028*k, .020, axis='x', n=16) for k in range(3)], '#d8b078', res=.3); W.add([cap((XL-.02,1.60,-2.05), (XL+.06,1.60,-2.05), .016), cap((XL-.02,1.66,-2.98), (XL+.07,1.66,-2.98), .016)], DK, 'wood', res=.3)
W.box((XL,1.52,-2.52), (.03,.44,.40), '#c49464', 'wood'); W.box((XL+.016,1.52,-2.52), (.012,.36,.32), '#cfeaf4'); W.add([ell((XL+.022,1.40,-2.52), .004,.07,.15), ell((XL+.024,1.60,-2.45), .004,.035,.035)], '#ffd45c', res=.4); W.add(ell((XL+.026,1.385,-2.60), .004,.06,.10), '#7cc452', res=.4)
W.add([ell((XL+.045,1.34,-2.98), .022,.24,.13), cap((XL+.045,1.64,-2.98), (XL+.045,1.50,-2.98), .030,.075)], '#f0826c', res=.5); W.add(ell((XL+.066,1.26,-2.98), .008,.07,.075), '#fff2dc', res=.5)
W.add([cap((XL+.02,.06,-1.92), (XL+.10,1.12,-1.92), .017), box((XL+.03,.10,-1.92), .045,.055,.14,.012)], '#e2b886', 'wood', res=.4)
# hiên bên phải: bậc gỗ, chậu hoa, biển
W.box((3.98,.055,-1.02), (1.18,.11,1.0), '#ecc896', 'wood', 'deck'); W.deck(3.42, 4.56, -1.50, -.54, .11); W.clear(3.35, 4.65, -1.6, -.45); W.add([cap((4.50,0,-1.44), (4.50,.95,-1.44), .035), cap((3.60,0,-1.44), (3.60,.95,-1.44), .035), cap((3.56,.92,-1.44), (4.54,.92,-1.44), .030), cap((3.56,.55,-1.44), (4.54,.55,-1.44), .022)], '#fffaf0', 'trim', res=.4); W.block(4.05, -1.44, .5, .06)
W.sign('Xưởng Gỗ', (-3.98, 1.18, -.92), 1.16, .32, bg='#e87a64', post=True); W.block(-3.98, -.92, .5, .06)
pt(W, 4.85, -1.10, .17, .28, '#4a88a6', fl='#ffd85a'); pt(W, -3.62, -1.75, .17, .28, '#458a88', fl='#f29eb6'); shr(W, -4.95, -1.8, .46, fl='#fff0b0'); shr(W, 5.5, -1.75, .46, fl='#f8c0d0'); shr(W, 5.9, -3.3, .5, c=('#c0625c','#f4b45c')); W.lamp(-5.35, -1.15, 1.85, '#4f7a8c'); W.fence(4.9, -2.6, 6.8, -2.6); W.fence(-6.9, -2.5, -4.4, -2.5)
bale(W, -4.55, -3.1, s=.52, col='#f0c866', strap='#b8743c', yaw=8); W.add([cyl((5.15+.19*k-.095*j,.10+.165*j,-2.02), (5.15+.19*k-.095*j,.10+.165*j,-1.55), .092, n=12) for j in range(3) for k in range(3-j)], lambda P, n: mix('#a8785c', '#f0d0a0', ss(n[:,2], .5, .9)), 'wood', res=.7); W.block(5.34, -1.78, .36, .28)
W.tree(-5.4, -4.6, 1.15); W.tree(4.7, -5.2, 1.15); W.tree(7.2, -4.4, 1.0); W.tree(-7.6, -4.9, 1.05)
# ═════ c · rừng chuối sau bão
W.zone('c')
for x, z, s in ((-3.35,-2.55,1.25), (-1.75,-3.75,1.42), (1.75,-3.55,1.38), (3.35,-2.75,1.22), (-4.9,-3.6,1.35), (4.95,-3.9,1.4), (.05,-5.2,1.5), (-3.1,-5.3,1.5), (3.2,-5.4,1.5)): W.tree(x, z, s, 'banana')
W.block(0, -1.75, .20); W.clear(-3.6, 3.6, -2.4, -.15)
W.mesh([(0,.008,-1.15)]+[(3.45*math.cos(t)*(1+.05*math.sin(5*t)),.008,-1.15+.98*math.sin(t)*(1+.06*math.sin(4*t+1))) for t in np.linspace(0,6.2832,41)[:-1]], [(0,1+k,1+(k+1) % 40) for k in range(40)], lambda P, n: mix('#c8a47c', '#e0c49c', ss(nz3(P,2.2)+nz3(P,9)*.3, -.5, .6)), 'stone', flip_to=(0,1,0))
vung(1.72, -1.95, .58, .20, 1); vung(-1.55, -1.95, .52, .18, 3); vung(-3.95, -.72, .50, .22, 5); vung(3.95, -1.55, .46, .20, 2)
# tàu lá chuối rụng gác lên hai cành: mái che của đàn kiến
KX, KZ = -2.62, -1.02
def tau(V0, L, w0, cong, yaw, col=('#4a9c4c','#a8dc5c')):      # một tàu lá to nằm cong
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); V_, F_ = [], []
    for k, t in enumerate(np.linspace(0,1,13)):
        x, y = L*(t-.5), cong*math.sin(math.pi*min(1,t*1.05)); w = w0*math.sin(math.pi*min(1,.09+t*.91))**.6*(.74 if k % 4 == 3 else 1)
        for q, h in ((-1,-.30),(-.5,.03),(0,.0),(.5,.03),(1,-.30)): V_.append((V0[0]+x*c+q*w*s, V0[1]+y+h*w, V0[2]-x*s+q*w*c))
    for k in range(12):
        for j in range(4): a = k*5+j; F_.append((a,a+1,a+6,a+5))
    W._two(V_, F_, lambda P, n: mix(col[0], col[1], ss(nz3(P,5)+n[:,1]*.4, -.5, .8))); W.add(tube([(V0[0]+L*(t-.5)*c,V0[1]+cong*math.sin(math.pi*min(1,t*1.05))+.008,V0[2]-L*(t-.5)*s) for t in np.linspace(-.08,1,9)], .020,.006), '#d8ec94', res=.3)
tau((KX,.42,KZ-.34), 2.15, .46, .30, 4); W.add([cap((KX+s*.92,0,KZ-.40), (KX+s*.90,.52,KZ-.40), .028,.020) for s in (-1,1)], '#a8785c', 'wood', res=.4); [W.block(KX+s*.92, KZ-.40, .06) for s in (-1,1)]
tau((2.95,.05,-2.15), 1.5, .28, .10, -18, ('#8cac4c','#e0d070')); tau((-.95,.05,-2.45), 1.3, .24, .10, 14)
# tổ kiến có cửa tròn
TX, TZ = 3.62, -.98; W.add([ell((TX,.0,TZ), .40,.44,.30), ell((TX+.06,.30,TZ-.03), .22,.30,.20)], lambda P, n: mix('#b0805c', '#e8c49c', ss(n[:,1]*.5+n[:,2]*.5+nz3(P,12)*.4, -.6, .9)), res=.7); W.add([cyl((TX-.05,.115,TZ+.20), (TX-.05,.115,TZ+.310), .115, n=18)], '#5c4458', res=.8); W.add(ring((TX-.05,.115,TZ+.305), .118, .020, axis='z', n=18), CR, res=.4); W.add([cyl((TX+.20,.30,TZ+.12), (TX+.20,.30,TZ+.225), .048, n=12)], '#ffe08a', res=.7); W.add(cap((TX+.06,.55,TZ-.03), (TX+.06,.82,TZ-.03), .010), CR, res=.3); W.mesh([(TX+.07,.81,TZ-.03),(TX+.30,.75,TZ-.03),(TX+.07,.68,TZ-.03)], [(0,1,2)], CO, 'trim', flip_to=(0,0,1), bake=False); W.block(TX, TZ-.05, .36, .26)
for x, z, s, c in ((-3.72,-1.35,1.15,CO), (-3.50,-1.42,.8,'#f6b04c'), (.52,-2.35,1.1,'#5aa4b8'), (.75,-2.30,.8,CO), (2.55,-2.40,1.2,CO), (4.55,-.95,1.0,'#f6b04c'), (-1.95,-2.45,.9,'#5aa4b8'), (4.75,-1.02,.75,CO)): nam(x, z, s, c)
W.sign('Rừng Chuối', (-4.75, 1.05, -1.55), 1.16, .32, bg='#3f8fa8', post=True); W.block(-4.75, -1.55, .5, .06)
shr(W, -5.75, -1.8, .46, fl='#fff0b0'); shr(W, 5.45, -1.6, .46, fl='#f8c0d0'); shr(W, 1.1, -2.95, .42); shr(W, -.75, -3.1, .42, fl='#fff0b0'); W.rock(5.0, -2.2, .18); W.rock(-4.3, -1.9, .15); W.fence(5.9, -3.0, 7.4, -3.0); W.tree(7.4, -4.8, 1.1); W.tree(-7.0, -4.8, 1.05); W.tree(8.8, -3.6, 1.0)
W.zone('all', 0); forest_dry(W, .62, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
