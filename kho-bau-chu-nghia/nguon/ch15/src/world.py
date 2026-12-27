# Chương 15 · Đứng núi này trông núi nọ.  a: cây cổ thụ công viên, nhà trên cây, cầu trượt, cành táo thấp (x -12) · b: góc đồ chơi trong sân chơi, hố cát, xích đu (x 0) · c: sân khấu ngoài trời nhỏ, dây cờ, Cuốn Sách Cổ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch15', zones=dict(a=-12, b=0, c=12), theme='tropic', seed=151, path='dirt', theme_over=dict(leaf=['#3f9468', '#6cb45c', '#a0cc5c', '#cfe888'], ground=['#8cc474', '#a8d484', '#78b468'], flowers=dict(pink=1.2, butter=1.2, blue=.8, daisy=.8)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#a8785c'
VO = lambda P, n: mix(mix('#7a6470', '#c8a890', ss(n[:,0]*-.4+n[:,2]*.6+n[:,1]*.2, -.5, .8)), '#e4ccb0', ss(np.sin(P[:,0]*26+np.sin(P[:,1]*5)*2.2), .55, .95)*.45)
def tan(x, y, z, s): W.trees.append((W.x0+x, y, z, s))      # một cụm tán lá
def goc(x, z, r, h, id=None):      # gốc cây cưa phẳng để khỉ đứng
    W.add([cyl((x,-.03,z), (x,h-.02,z), r*1.12, r, n=26)]+[cap((x+math.cos(a)*r*.8,.05,z+math.sin(a)*r*.8), (x+math.cos(a)*r*1.42,.0,z+math.sin(a)*r*1.42), .07,.03) for a in (.4,1.7,2.9,4.2,5.4)], VO, 'wood', res=.5)
    W.add([cyl((x,h-.02,z), (x,h,z), r*.97, r*.95, n=26)], lambda P, n: mix('#f4d8a4', '#c8925c', (np.sin(np.hypot(P[:,0]-x-W.x0*(np.abs(P[:,0]).mean() > 8), P[:,2]-z)*150) > .45)*.55), 'wood', res=.5)
    W.block(x, z, r*1.15); W.clear(x-r*1.4, x+r*1.4, z-r*1.4, z+r*1.4); W.mark(id, x, h, z) if id else None
# ═════ a · công viên cây cổ thụ
W.zone('a')
TX, TZ = -2.15, -3.05
W.clay([([cap((TX,-.1,TZ), (TX+.05,1.35,TZ), .47,.36), cap((TX+.05,1.3,TZ), (TX-.10,2.5,TZ), .35,.24)]+[cap((TX+math.cos(a)*.30,.34,TZ+math.sin(a)*.30), (TX+math.cos(a)*L,-.04,TZ+math.sin(a)*L*.9), .17,.06) for a, L in ((.25,1.25), (1.0,1.0), (1.75,.95), (2.6,1.15), (3.4,1.1), (5.5,1.0))]+[cap((TX+.12,1.72,TZ), (TX+1.0,2.12,TZ+.12), .19,.13), cap((TX+1.0,2.12,TZ+.12), (TX+2.15,2.22,TZ+.25), .13,.07), cap((TX+1.0,2.12,TZ+.12), (TX+1.55,2.65,TZ), .09,.05), cap((TX-.05,2.0,TZ), (TX-1.1,2.75,TZ-.1), .17,.08), cap((TX-.1,2.4,TZ), (TX+.3,3.3,TZ), .17,.08)], VO)], (0,0,0), voxel=.045, tris=3000, prof='wood')
W.block(TX, TZ, .62); W.clear(TX-1.1, TX+1.1, TZ-.8, TZ+.8)
for dx, y, dz, s in ((-.95,2.75,-.1,.80), (.25,3.05,-.2,.95), (1.30,2.25,-.05,.52), (-.1,2.55,.35,.62), (-1.75,2.65,-.5,.60)): tan(TX+dx, y+.75-2.0*s, TZ+dz, s)
W.add([ell((TX+.02,1.12,TZ+.355), .115,.14,.05)], '#4e3a44', res=.6)      # hốc cây
climb(W, line((TX+.95,2.02,TZ+.24), (TX+2.1,2.12,TZ+.34), 7), .10, '#f58ab8', n=2)
for k, x in enumerate((TX+1.25, TX+1.62)): W.add(tube([(x+.02*math.sin(q*3),2.14-.2*q,TZ+.28) for q in range(3+k)], .016), '#6cae5c', 'foliage', res=.4)
# nhà trên cây ở cành trái, thang gỗ và cầu trượt vàng
HX, HZ = TX-1.65, TZ+.05
W.box((HX,1.42,HZ), (1.7,.09,1.15), '#d8a878', 'wood', 'deck'); [W.cyl((HX+sx*.72,0,HZ+sz*.46), .055, 1.42, BR, prof='wood') for sx in (-1,1) for sz in (-1,1)]; [W.block(HX+sx*.72, HZ+sz*.46, .09) for sx in (-1,1) for sz in (-1,1)]
W.box((HX+.10,1.86,HZ-.18), (1.10,.80,.72), '#f8e2b4', 'architecture', 'clapboard'); W.window(HX+.36, 1.90, HZ+.18, .34, .38, shutters='#458a88'); W.add([box((HX-.16,1.78,HZ+.19), .15,.30,.02,.01)], '#3c80a6', 'trim'); W.ball((HX-.07,1.78,HZ+.22), .018, YE)
W._roof(HX-.52, HX+.72, HZ+.30, HZ-.66, 2.24, 2.78, 'x', .10, 'shingle', '#e8806c', ridge='#c05c50')
W.add([cap((HX-.80+.32*k,1.46,HZ+.54), (HX-.80+.32*k,1.72,HZ+.54), .018) for k in range(3, 6)]+[cap((HX+.12,1.72,HZ+.54), (HX+.82,1.72,HZ+.54), .022)], CR, 'trim', res=.4)
W.add([cap((HX+.46+s*.17,-.02,HZ+.98), (HX+.46+s*.17,1.62,HZ+.60), .026) for s in (-1,1)]+[cap((HX+.29,.20+.24*k,HZ+.93-.055*k), (HX+.63,.20+.24*k,HZ+.93-.055*k), .020) for k in range(6)], '#c48a5c', 'wood', res=.4); W.block(HX+.46, HZ+.9, .22, .14)
SL = [(HX-.72,1.50,HZ+.24), (HX-1.05,1.40,HZ+.36), (HX-1.75,.72,HZ+.66), (HX-2.10,.36,HZ+.80), (HX-2.45,.24,HZ+.92)]
for s, c, r in ((0,'#ffd04c',.0), (-1,'#f0705c',.03), (1,'#f0705c',.03)):
    if s: W.add(tube([(a+s*.05, b+.07, c_+s*.20) for a, b, c_ in SL], r), c, res=.5)
    else: W.mesh([(a+q*.05, b, c_+q*.20) for a, b, c_ in SL for q in (-1,1)], [(2*i,2*i+1,2*i+3,2*i+2) for i in range(4)], c, 'trim', flip_to=(0,1,0)); W.mesh([(a+q*.05, b-.03, c_+q*.20) for a, b, c_ in SL for q in (-1,1)], [(2*i,2*i+1,2*i+3,2*i+2) for i in range(4)], '#e0a038', 'trim', flip_to=(0,-1,0))
W.add([cap((HX-1.75,0,HZ+.66+s*.16), (HX-1.75,.72,HZ+.66+s*.16), .025) for s in (-1,1)], BL, res=.4); W.block(HX-1.9, HZ+.72, .62, .30); W.clear(HX-2.7, HX-.7, HZ, HZ+1.2)
# khoảng sân cát trước cây
q = [(.35+3.35*math.cos(a)*(1+.05*math.sin(a*3+1)), .012, -1.30+.92*math.sin(a)*(1+.06*math.sin(a*4))) for a in np.linspace(0, 2*math.pi, 49)[:-1]]
W.mesh([(.35,.014,-1.30)]+[(.35+(a-.35)*.93, .014, -1.30+(c+1.30)*.90) for a, b, c in q]+q, [(0,1+i,1+(i+1)%48) for i in range(48)]+[(1+i,49+i,49+(i+1)%48,1+(i+1)%48) for i in range(48)], lambda P, n: mix('#f0dcb4', '#fbecca', ss(nz3(P,2.2), -.4, .6)), 'stone', 'sand', flip_to=(0,1,0)); W.clear(-2.9, 3.6, -2.1, -.45)
# gốc cây khỉ ăn chuối, bảng ba bước, gốc cây dưới cành táo
goc(-.95, -1.50, .38, .34, 'goc'); goc(2.20, -1.76, .26, .34, 'goctao'); W.clear(-1.3, 2.1, -1.8, -.55); W.block(-.12, -1.95, .19); W.clear(-.4, .3, -2.2, -1.6)
BX, BZ = .82, -2.25
W.box((BX,.87,BZ), (1.34,.92,.05), '#3f8f9c', 'trim'); W.box((BX,.87,BZ-.012), (1.46,1.04,.045), '#e8b878', 'wood'); [W.cyl((BX+s*.62,0,BZ-.05), .040, 1.42, BR, prof='wood') for s in (-1,1)]; [W.ball((BX+s*.62,1.45,BZ-.05), .058, YE) for s in (-1,1)]
for k in range(3): W.box((BX-.41+.41*k,1.00,BZ+.030), (.31,.33,.012), '#fff2d4', 'trim'); W.box((BX-.41+.41*k,1.00,BZ+.036), (.275,.295,.012), '#a8d8d8', 'trim')
W.box((BX,.500,BZ+.085), (1.36,.035,.16), '#e8b878', 'wood'); W.box((BX,.525,BZ+.158), (1.36,.05,.018), '#d8965c', 'wood')
for k, c in enumerate(('#e8604c', '#f0a030', '#5aa848')): W.sign(str(k+1), (BX-.41+.41*k, 1.245, BZ+.050), .17, .13, bg=c)
W._roof(BX-.74, BX+.74, BZ+.13, BZ-.19, 1.44, 1.62, 'x', .06, 'shingle', '#e8806c', ridge='#c05c50'); W.block(BX, BZ, .72, .16); W.clear(BX-.8, BX+.8, BZ-.2, BZ+.25)
# cây táo cành thấp
AX, AZ = 3.55, -2.55
W.clay([([cap((AX,-.1,AZ), (AX-.06,1.0,AZ), .19,.14), cap((AX-.06,.98,AZ), (AX+.35,1.9,AZ), .12,.06), cap((AX-.06,.9,AZ), (AX-.62,1.34,AZ+.42), .10,.06), cap((AX-.62,1.34,AZ+.42), (AX-1.12,1.02,AZ+.80), .055,.028), cap((AX-.62,1.34,AZ+.42), (AX-1.0,1.75,AZ+.2), .05,.03), cap((AX,-.0,AZ), (AX+.35,-.06,AZ+.2), .10,.05), cap((AX,-.0,AZ), (AX-.35,-.06,AZ+.15), .10,.05)], VO)], (0,0,0), voxel=.03, tris=1500, prof='wood'); W.block(AX, AZ, .24); W.clear(AX-.4, AX+.4, AZ-.4, AZ+.4)
for dx, y, dz, s in ((.05,2.0,-.15,.68), (-.80,1.75,.0,.50), (.75,1.70,-.05,.54)): tan(AX+dx, y+.45-2.0*s, AZ+dz, s)
for dx, y, dz, a in ((-1.10,1.06,.80,20), (-.94,1.18,.66,-14), (-.76,1.32,.55,16), (-1.02,1.04,.72,-30), (-.62,1.42,.46,0)): W.add([ell((AX+dx,y,AZ+dz), .115,.038,.062,(12,0,a)), ell((AX+dx+.10,y+.03,AZ+dz-.02), .09,.032,.05,(0,20,a+30))], lambda P, n: mix('#3f9c54', '#a8dc62', ss(n[:,1], -.4, .8)), 'foliage', res=.42)
for dx, y, dz in ((-.95,1.72,.62), (-.55,1.95,.60), (-.12,1.78,.72), (.28,2.05,.62), (.62,1.62,.62), (.95,1.92,.55), (-.30,2.40,.62), (-.72,1.20,.56)): W.add([ell((AX+dx,y,AZ+dz), .075,.072,.075)], lambda P, n: mix('#c82c38', '#ff7058', ss(n[:,1]*.5+n[:,2]*.4, -.2, .8)), res=.5)
wbasket(W, 3.05, -1.55, .17, .18, '#d8a868', fill='#e8483c'); W.block(3.05, -1.55, .18)
W.tree(1.9, -4.6, 1.15, 'banana'); W.tree(-6.4, -3.9, 1.2, 'banana'); palm(W, 5.9, -4.4, 1.1); W.tree(6.9, -6.4, 1.2)
W.bench(-.35, -4.0, 1.4, '#4a90b0'); W.lamp(.75, -4.2, 2.0, '#3f6f8c'); W.fence(4.4, -3.4, 6.4, -3.4, 'rail', '#e8c8a0')
W.water(-1.0, 3.6, -8.6, -6.9, -.10, 1.0) if 0 else None
pt(W, -3.05, -1.55, .2, .3, '#4a88a6', fl='#ffd85a'); shr(W, -5.4, -1.0, .45, fl='#f8c0d0'); shr(W, 4.4, -1.05, .46, fl='#fff0b0'); W.rock(-4.6, -.75, .2); W.rock(3.75, -1.35, .14); shr(W, -.1, -3.2, .34, fl='#f29eb6'); shr(W, 1.95, -3.1, .38, fl='#fff0b0')
bulbline(W, (TX+2.1,2.2,TZ+.4), (AX-.9,1.95,AZ+.4), 9, .22)
# ═════ b · góc đồ chơi trong sân chơi
W.zone('b')
W.room(.35, -2.35, w=3.5, d=1.35, h=2.05, wall=('clapboard', '#fff0c8'), floor=('deck', '#f0d0a0'), roof=('shingle', '#58a8b4'), rtype='shed', posts='#f0806c', beam='#fff6e4', back_window=[(-.0,1.30,.8,.6)], side=.5, oh=.25)
W.sign('Góc Đồ Chơi', (.35, 1.84, -2.12), 1.35, .28, bg='#e0604c')
zw = -2.35-1.35+.04
for x, c in ((-.85,'#e8a878'), (1.55,'#e8a878')): W.shelf(x, zw+.17, .92, 1.25, .28, 3, c, fill='none', y=0)
def toy(kind, x, y, z, c):
    if kind == 'gau': W.add([ell((x,y+.085,z), .070,.085,.055), ball((x,y+.205,z+.01), .062), ball((x-.045,y+.255,z), .024), ball((x+.045,y+.255,z), .024), ell((x-.05,y+.02,z+.05), .028,.026,.045), ell((x+.05,y+.02,z+.05), .028,.026,.045)], c, res=.45); W.add([ell((x,y+.192,z+.062), .028,.022,.018)], '#fff0d8', res=.4); dots(W, [(x-.022,y+.218,z+.068), (x+.022,y+.218,z+.068)], .008, '#3a3038')
    if kind == 'thap': [W.add([ell((x,y+.03+.050*k,z), .085-.016*k,.027,.085-.016*k)], ('#e8604c','#f2b84c','#6cbc6c','#4f9ac8')[k], res=.4) for k in range(4)]
    if kind == 'xe': W.box((x,y+.075,z), (.24,.07,.13), c); W.box((x+.02,y+.135,z), (.12,.06,.11), '#d8f0f8'); W.add([cyl((x+dx,y+.038,z-.075), (x+dx,y+.038,z+.075), .038) for dx in (-.075,.075)], '#45607c', res=.4)
    if kind == 'bong': W.add([ell((x,y+.095,z), .095)], lambda P, n: mix(c, '#fff6e4', (np.sin(np.arctan2(n[:,0], n[:,2])*3) > 0)*1.), res=.5)
    if kind == 'nha': [W.box((x+dx,y+dy+.05,z), (.095,.095,.095), q, r=.01) for dx, dy, q in ((-.055,0,c), (.055,0,'#4f9ac8'), (0,.098,'#ffd04c'))]
for a in (('gau',-1.05,1.30,zw+.18,'#c08a68'), ('thap',-.66,1.30,zw+.18,0), ('nha',1.36,1.30,zw+.18,'#f0705c'), ('gau',1.74,1.30,zw+.18,'#f0a8b4')): toy(*a)
W.picture(-.85, 1.72, zw, .46, .28, 'star') if 0 else None
ke = ('gau','xe','thap','bong','nha','gau','bong','xe','nha'); mau = ('#f0a8b4','#e8604c','#6cbc6c','#4f9ac8','#f2b84c','#a8c8f0','#f07a5c','#58a8b4','#b08ad0')
for j, x in enumerate((-.85, 1.55)):
    for q in range(3):
        for i in range(3): m = (i+q*3+j*4) % 9; toy(ke[m], x-.27+.27*i, .06+.40*q, zw+.20, mau[(m+j*2+q) % 9]) if q < 2 or i != 1 else None
W.rug(.35, -2.95, 1.5, .7, '#f0806c', '#fff2dc', '#4f9ab0')
hangpot(W, -1.22, 1.95, -2.12); hangpot(W, 1.92, 1.95, -2.12, '#ffd85a', '#4a88a6')
# thảm ghép màu trước nhà
for i in range(7):
    for k in range(3): W.add([box((-1.62+.56*i,.010,-1.86+.56*k), .272,.012,.272,.008)], ('#f8b8a0', '#a8dcd8', '#ffe08c', '#b8d8f4')[(i+k*2+(i*k) % 2) % 4], 'architecture', res=.4)
W.clear(-1.95, 2.05, -2.2, -.4); W.deck(-1.9, 2.02, -2.14, -.46, .022)
W.block(.62, -1.55, .48, .29); W.mark('hop', .62, .022, -1.55)
# hố cát bên trái, lâu đài cát, xô xẻng
SX, SZ = -3.45, -1.75
W.add([cyl((SX,.0,SZ), (SX,.09,SZ), .86,.84, n=30)], lambda P, n: mix('#f6dca0', '#fff0c8', ss(nz3(P,8), -.3, .6)), 'architecture', res=.6); W.add(tube([(SX+.90*math.cos(a),.08,SZ+.84*math.sin(a)) for a in np.linspace(0,2*math.pi,25)], .072), lambda P, n: mix('#e8604c', '#fff4e0', (np.sin(np.arctan2(P[:,2]-SZ, P[:,0]-SX-W.x0)*8) > 0)*1.), res=.42); W.block(SX, SZ, 1.0); W.clear(SX-1.05, SX+1.05, SZ-1.0, SZ+1.0)
W.clay([([cyl((x,.05,z), (x,.05+h,z), r*1.1,r*.9) for x, z, h, r in ((0,0,.36,.17), (-.26,.10,.24,.11), (.26,.10,.24,.11), (0,.26,.14,.12))]+[cyl((x,.05+h,z), (x,.17+h,z), r*1.1,.01) for x, z, h, r in ((0,0,.36,.17), (-.26,.10,.24,.11), (.26,.10,.24,.11))]+[ell((0,.05,.1), .46,.06,.36)], lambda P, n: mix('#d8a860', '#ffe4a8', ss(n[:,1]*.5+n[:,2]*.4, -.3, .8)))], (SX-.1,.04,SZ-.12), voxel=.02, tris=1300); W.add([cap((SX-.1,.56,SZ-.12), (SX-.1,.78,SZ-.12), .008)], CR, res=.3); W.add([extr([(0,0),(.13,.045),(0,.09)], .01, (SX-.095,.68,SZ-.12))], CO, res=.5)
W.add(lathe([(.075,0), (.10,.16), (.09,.16), (.065,.02)], (SX+.52,.09,SZ+.30)), BL, res=.5); W.add([cap((SX+.30,.11,SZ+.52), (SX+.48,.30,SZ+.45), .012)], YE, res=.4); W.add([ell((SX+.27,.10,SZ+.54), .05,.012,.035)], YE, res=.4)
# xích đu và ngựa lò xo bên phải
QX, QZ = 4.05, -2.55
W.add([cap((QX+s*1.0,0,QZ+q*.42), (QX+s*.92,1.95,QZ), .045) for s in (-1,1) for q in (-1,1)]+[cap((QX-1.0,1.95,QZ), (QX+1.0,1.95,QZ), .05)], '#e8604c', res=.45); [W.block(QX+s*1.0, QZ, .1, .46) for s in (-1,1)]
for s, c in ((-.45,'#4f9ac8'), (.45,'#ffd04c')): W.add([cap((QX+s+q*.17,1.93,QZ), (QX+s+q*.17,.42,QZ+.02), .012) for q in (-1,1)], CR, res=.35); W.box((QX+s,.41,QZ+.02), (.44,.045,.20), c)
W.block(QX, QZ, .8, .2); W.clear(QX-1.2, QX+1.2, QZ-.6, QZ+.6)
NX, NZ = 3.05, -1.25
W.add(tube([(NX+.07*math.cos(t),.04+t*.012,NZ+.07*math.sin(t)) for t in np.linspace(0,18.8,34)], .013), '#8a9cb0', res=.4); W.clay([([ell((0,.40,0), .24,.13,.12), cap((.16,.42,0), (.27,.62,0), .085,.07), ell((.33,.64,0), .11,.062,.062), cap((-.20,.42,0), (-.32,.34,0), .05,.02)], '#6cb8d0'), ([ell((.22,.70,0), .035,.075,.03,(0,0,40)), ell((.16,.60,0), .035,.07,.03,(0,0,30)), ell((-.31,.34,0), .05,.08,.03,(0,0,-30))], '#fff0d0'), (ell((-.02,.50,0), .11,.045,.125), '#f0705c')], (NX,0,NZ), voxel=.018, tris=1200); dots(W, [(NX+.35,.665,NZ+.060)], .016, '#3a3038'); W.block(NX, NZ, .30, .16); W.clear(NX-.35, NX+.35, NZ-.25, NZ+.25)
W.tree(-2.6, -4.3, 1.25); W.tree(3.0, -5.2, 1.15); palm(W, -5.4, -3.6, 1.05); W.tree(5.9, -4.4, 1.0, 'banana'); W.tree(-4.6, -6.4, 1.1)
W.bunting((-1.45,1.92,-2.2), (-3.6,1.75,-3.1), 9, .25); W.fence(-6.2, -3.0, -4.7, -3.0, 'picket'); W.fence(-1.9, -4.6, 2.6, -4.6, 'picket')
pt(W, -2.05, -2.45, .19, .3, '#4a88a6', fl='#f29eb6'); pt(W, 2.45, -2.25, .19, .3, TE, fl='#ffd85a'); shr(W, -5.0, -1.0, .45, fl='#fff0b0'); shr(W, 5.35, -1.1, .46, fl='#f8c0d0')
# ═════ c · sân khấu ngoài trời nhỏ
W.zone('c'); GX = 1.05
gia_sach(W, GX, -1.55, wood_=('#c08a68', '#8a5c50'), kieu='cot')
CX, CZ = .2, -4.3; W.deck(CX-2.2, CX+2.2, CZ-.9, CZ+.9, .30)
W.box((CX,.15,CZ), (4.4,.30,1.8), '#f0c898', 'wood', 'deck'); W.box((CX,.15,CZ+.91), (4.4,.24,.03), '#4f9ab0', 'trim'); dots(W, [(CX-2.0+.4*k,.16,CZ+.94) for k in range(11)], .035, '#ffe08c', 'glow') if 0 else [W.add([ell((CX-2.0+.5*k,.16,CZ+.93), .045,.045,.02)], '#ffe08c', 'glow', res=.4, bake=False) for k in range(9)]; W.block(CX, CZ, 2.2, .92)
W.box((CX,1.32,CZ-.82), (4.2,2.05,.06), '#8fd0e0', 'architecture', 'plaster')      # phông vẽ đồi và mặt trời
W.add([cyl((CX+1.1,1.65,CZ-.785), (CX+1.1,1.65,CZ-.77), .30, n=26)], '#ffd45c', 'architecture', res=.6)
for dx, y, a, b, c in ((-1.2,.42,1.1,.62,'#5fae84'), (.35,.34,1.25,.85,'#7cc47c'), (1.5,.34,.8,.45,'#a0d478')): W.add([ell((CX+dx,y,CZ-.79), a*.8,b,.03)], c, 'architecture', res=.6)
W.add([ell((CX+dx,y,CZ-.76), .20,.075,.02) for dx, y in ((-1.2,1.85), (-1.0,1.90), (.1,2.0), (.28,1.95))], CR, 'architecture', res=.5)
for s in (-1, 1):
    W.cyl((CX+s*2.12,.0,CZ+.62), .085, 2.42, '#fff2dc', prof='trim'); W.ball((CX+s*2.12,2.48,CZ+.62), .11, YE); W.block(CX+s*2.12, CZ+.62, .12)
    W.add([cap((CX+s*(2.0-.13*k),.32,CZ+.52+.03*(k % 2)), (CX+s*(2.0-.17*k),2.18,CZ+.52+.03*(k % 2)), .085,.075) for k in range(5)], lambda P, n: mix('#c03c44', '#f07060', ss(n[:,2]-np.abs(n[:,0])*.5, -.1, .9)), 'architecture', res=.45); W.add([cap((CX+s*2.08,1.05,CZ+.63), (CX+s*1.34,1.12,CZ+.63), .035)], YE, res=.4)
W.box((CX,2.28,CZ+.60), (4.5,.22,.14), '#4f9ab0', 'trim'); drape(W, CX, 2.18, CZ+.68, 4.0, .30, '#d84c4c', '#ffd070', 6); W.sign('Sân Khấu Nhí', (CX, 2.56, CZ+.68), 1.5, .32, bg='#c8504c')
W.steps(CX-1.35, CZ+1.12, .8, 2, '#e8d8c0')
[W.bench(x, z, 1.15, c, back=False) for x, z, c in ((-2.75,-2.15,'#4a90b0'), (-3.1,-1.35,'#e89070'))]
W.lamp(-1.85, -2.75, 2.1, '#3f6f8c'); W.lamp(3.55, -2.6, 2.1, '#3f6f8c'); bulbline(W, (-1.85,2.15,-2.72), (CX-2.1,2.35,CZ+.7), 5, .12); bulbline(W, (CX+2.1,2.35,CZ+.7), (3.55,2.15,-2.58), 6, .15)
W.bunting((-1.85,2.02,-2.72), (-5.0,2.1,-3.2), 11, .28); W.bunting((3.55,2.02,-2.58), (6.0,2.1,-3.2), 9, .25)
W.tree(-5.1, -3.3, 1.2); W.tree(6.1, -3.4, 1.15); W.tree(3.9, -5.6, 1.2); W.tree(-3.7, -5.9, 1.15); palm(W, -6.6, -5.0, 1.1); W.tree(5.0, -4.6, .95, 'banana')
pt(W, 4.05, -.95, .2, .3, '#4a88a6', fl='#ffd85a'); pt(W, -1.95, -3.25, .2, .3, TE, fl='#f29eb6'); shr(W, -4.6, -.95, .44, fl='#f8c0d0'); shr(W, 5.3, -1.0, .45, fl='#fff0b0')
W.zone('all', 0); forest_dry(W, 1.0, kinds=('round',)); W.mountains('soft', amp=1.1)
W.finish(bake='nobake' not in sys.argv)
