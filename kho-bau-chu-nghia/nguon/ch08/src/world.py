# Chương 8 · Học thầy không tày học bạn.  a: nhà sách nhỏ một gian mở, mái hiên sọc vàng, ô cửa kính cong, khung toán lớn (x -12) · b: góc quảng trường có hồ tròn thả thuyền, bàn gấp giấy, quầy giấy màu (x 0) · c: sân sau nhà sách, giàn nho, thùng gỗ, Cuốn Sách Cổ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch08', zones=dict(a=-12, b=0, c=12), theme='city', seed=83, path='tiles', theme_over=dict(leaf=['#3a8a78', '#62b070', '#98cc68', '#cce684'], flowers=dict(butter=1.3, blue=1.0, pink=.6, daisy=1.0)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f6bc3c', '#a8785c'
MAU = ('#e8604c', '#5a9cc0', '#f2c04c', '#6cb884', '#a88ad0', '#f29eb6')
def longsach(x, y, z, n, s=1.0, k0=0):      # hàng sách đứng, bìa màu có nhãn
    u = x
    for k in range(n): h = (.20+.03*((k*5+k0)%4))*s; w = (.046+.012*((k+k0)%3))*s; c = MAU[(k*5+k0)%6]; W.box((u+w/2, y+h/2, z), (w*.94, h, .15*s), c); W.box((u+w/2, y+h*.68, z+.076*s), (w*.60, h*.14, .004), CR); u += w
    return u
def nhapho(x, z, w, wh, c, mai, cua, cot=2, bien=None):      # nhà phố hai tầng phía xa, mái bằng có gờ hoặc mái ngói
    W.house(x, z, w=w, d=2.4, wh=wh, rh=wh+(1.0 if mai else .12), axis='x', wall=('plaster', c), roof=('tiles', mai or '#e8dcc8'), ridge='#c0645a')
    for j in range(2):
        for i in range(cot): W.window(x-w/2+w*(i+.5)/cot, .95+1.35*j, z, .62, .72, shutters=cua if w/cot > 1.45 else None, glow=(i+j) % 2 == 0, bars=False)
def thung(x, z, r, h, c):      # thùng gỗ nhẹ: thân cong có nan, hai đai
    W.add(lathe([(r*.80,0), (r*.97,h*.30), (r*.97,h*.70), (r*.80,h), (0,h)], (x,0,z)), lambda P, n: mix(c, '#7c5444', ss(np.sin(np.arctan2(P[:,2]-z, P[:,0]-x)*14), .5, .9)*.4), 'wood', res=.5)
    for t in (.18, .82): W.add([cyl((x,h*t-.025,z), (x,h*t+.025,z), r*.945)], '#7486a0', res=.5)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
# ═════ a · nhà sách nhỏ
W.zone('a')
RX, RW, ZF, ZB = -.15, 4.7, -.15, -2.75
W.room(RX, ZF, RW, 2.6, 2.18, wall=('plaster', '#ffeccc'), floor=('deck', '#fff0da'), roof=('paving', '#f4e6cc'), rtype='flat', posts=BL, beam=BL, wain='#7fb4c4', oh=.12, side=.60)
# gờ mái cong và biển hiệu
W.add([extr([(-1.35,0)]+[(1.35*math.cos(a)*-1, .10+.42*math.sin(a)) for a in np.linspace(0,math.pi,13)]+[(1.35,0)], .10, (RX,2.40,-.10))], '#ffe2a0', 'trim', res=.8)
W.add([extr([(-1.45,.0)]+[(1.45*math.cos(a)*-1, .10+.50*math.sin(a)) for a in np.linspace(0,math.pi,13)]+[(1.45,0)], .08, (RX,2.38,-.17))], BL, 'trim', res=.8)
W.sign('Nhà Sách Nhỏ', (RX, 2.60, -.02), 1.75, .32, bg='#e8604c')
W.awning(RX, 2.15, -.02, RW+.30, .62, c0=YE, c1='#fffaf0', drop=.30, n=15)
# tường sau: hai kệ cao, kệ thấp dưới khung toán
for x, n in ((-1.92, 0), (1.62, 3)): W.shelf(x, ZB+.20, 1.02, 1.95, .28, 5, col='#ffcf98', fill='books'); W.box((x,1.0,ZB+.082), (.96,1.9,.006), '#7cc0c8')
W.shelf(-.15, ZB+.18, 2.36, .78, .26, 2, col='#ffcf98', fill='books'); W.box((-.15,.42,ZB+.072), (2.28,.72,.006), '#7cc0c8'); W.mark('khung', -.15, 1.50, ZB+.07)
W.box((-.15, .85, ZB+.20), (2.44, .03, .32), '#f2cc98'); W.books(-1.05, .865, ZB+.20, 4, .9, lying=True); W.books(.80, .865, ZB+.20, 5, .72, lying=True)
W.add([ball((-.62,1.0,ZB+.22), .095)], lambda P, n: mix('#4fa0cc', '#8ccc74', ss(nz3(P, 13), .0, .25)), res=.5); W.cyl((-.62,.865,ZB+.22), .06, .04, '#c89a62', res=.4)      # quả địa cầu nhỏ
pt(W, .30, ZB+.22, .07, .09, '#e08a5c', y=.865)
W.box((-1.98+.02,2.06,ZB+.20), (.30,.16,.22), '#e2b886'); W.box((1.75,2.05,ZB+.20), (.34,.14,.22), '#9cc0d8')
# thang nhỏ dựa kệ trái, giỏ sách, chồng sách dưới sàn, đèn, thảm
W.add([cap((1.72+s*.15,.05,ZB+.68), (1.72+s*.12,1.45,ZB+.40), .022) for s in (-1,1)]+[cap((1.72-.14,.05+.24*k,ZB+.68-.048*k), (1.72+.14,.05+.24*k,ZB+.68-.048*k), .016) for k in range(1,6)], '#c4884c', 'wood', res=.42); W.block(1.72, ZB+.55, .20, .17)
W.rug(-.05, -1.15, 2.5, 1.35, '#e8806c', '#fff2dc', '#4f9ab0')
for x in (-1.55, 1.25): W.hanglamp(x, 1.92, -1.25, '#f0944c' if x < 0 else '#4f9ab0', drop=.25)
W.bunting((RX-2.2,2.10,ZB+.08), (RX+2.2,2.10,ZB+.08), 16, sag=.10)
# bàn đọc: giá sách nghiêng, chồng sách, lọ bút
TX, TZ, TH = -.05, -1.32, .52
W.table(TX, TZ, 1.62, .60, .47, id='bandoc', col='#e6b880', leg='#a8684c')
W.add([extr([(.16,0), (-.13,0), (-.13,.225), (.16,.025)], 1.16, (TX,TH,TZ), (0,-90,0))], '#5a9cb4', res=.6); W.box((TX,TH+.022,TZ+.172), (1.18,.044,.024), '#3c80a6'); W.mark('gia', TX, TH+.125, TZ+.015)
W.add(lathe([(.042,0), (.050,.10), (.040,.10), (.036,.02)], (TX-.72,TH,TZ-.14)), CO, res=.4); W.add([cap((TX-.72+a*.018,TH+.03,TZ-.14), (TX-.72+a*.045,TH+.19,TZ-.14+b*.02), .009) for a, b in ((-1,0),(1,1),(0,-1))], YE, res=.3)
# trước hiên trái: xe đẩy sách ngoài trời
KX, KZ = -3.28, -1.55
W.box((KX,.52,KZ), (1.0,.06,.52), '#5a9cb4', 'wood'); W.box((KX,.34,KZ), (.94,.05,.46), '#4a88a6', 'wood'); W.box((KX,.63,KZ+.25), (1.0,.16,.03), '#6cb0c4', 'wood'); W.box((KX,.92,KZ-.24), (1.0,.80,.03), '#6cb0c4', 'wood')
for s in (-1, 1): W.box((KX+s*.49,.78,KZ), (.03,.50,.50), '#5a9cb4', 'wood'); W.add([ring((KX+s*.34,.17,KZ+.24), .135, .022, axis='z', n=16)], '#e8604c', res=.4); W.add([cap((KX+s*.34+.12*math.cos(a),.17+.12*math.sin(a),KZ+.24), (KX+s*.34-.12*math.cos(a),.17-.12*math.sin(a),KZ+.24), .010) for a in (0,1.05,2.1)], CR, res=.3)
u = longsach(KX-.44, .56, KZ+.10, 9, 1.15, 1); longsach(u+.10, .56, KZ+.10, 3, 1.15, 4); W.box((KX,.98,KZ-.12), (.96,.03,.20), '#4a88a6', 'wood'); longsach(KX-.42, 1.0, KZ-.12, 7, .95, 3); W.books(KX+.24, 1.0, KZ-.10, 4, .95, lying=True); W.block(KX, KZ, .54, .30); W.clear(KX-.6, KX+.6, KZ-.4, KZ+.4)
W.paving(-4.3, 5.0, -3.0, -.02, 'paving', '#f8e8d4')
# ô cửa kính cong bên phải
BX, BZ, BRa = 3.42, -.98, .82
W.box((BX,1.24,-1.90), (2.10,2.48,1.70), '#ffd99a', 'architecture', 'plaster'); W.block(BX, -1.85, 1.05, .9); W.box((BX,2.52,-1.90), (2.26,.12,1.86), BL, 'trim'); W.box((BX,2.40,-1.02), (2.2,.10,.06), CR, 'trim')
nua = lambda r, n=17: [(r*math.cos(a), r*math.sin(a)) for a in np.linspace(math.pi, 2*math.pi, n)]      # nửa hình tròn, bụng quay ra trước (y địa phương = -z)
half = lambda y, h, r, c, prof='trim', tex=None: W.add([extr(nua(r), h, (BX,y+h/2,BZ-.06), (-90,0,0))], c, prof, res=.8)
half(.05, .42, BRa, '#7fb4c4', 'architecture'); half(.47, .06, BRa+.06, CR); half(1.86, .10, BRa+.06, CR); half(1.96, .10, BRa+.02, YE); half(2.06, .08, BRa-.12, BL); half(2.14, .07, BRa-.34, YE)
W.box((BX,1.18,BZ-.035), (1.50,1.38,.03), grad('#a8d4ec', '#eefaff', .5, 1.9), 'trim')
for a in np.linspace(math.pi, 2*math.pi, 7): W.box((BX+BRa*.97*math.cos(a), 1.20, BZ-.06-BRa*.97*math.sin(a)), (.045,1.36,.045), CR, 'trim')
W.add(tube([(BX+BRa*.97*math.cos(a), 1.46, BZ-.06-BRa*.97*math.sin(a)) for a in np.linspace(math.pi, 2*math.pi, 13)], .018), CR, 'trim', res=.4)
W.block(BX, BZ+.28, .80, .52)
half(.53, .10, BRa-.20, '#e2b07c'); half(.63, .13, BRa-.42, '#d89c68')      # bục trưng sách bậc thang
for x, y, dz, c, c2 in ((-.42,.63,.24,'#e8604c','#ffd45c'), (.0,.63,.50,'#5a9cc0','#fffaf0'), (.42,.63,.24,'#6cb884','#fff2dc'), (-.17,.76,.20,'#f2c04c','#e8604c'), (.19,.76,.20,'#a88ad0','#ffe28a')):
    h = .36 if y < .7 else .42; W.box((BX+x,y+h/2+.01,BZ+dz), (.27,h,.045), c, rot=(-8,x*-30,0)); W.add([ell((BX+x,y+h*.60,BZ+dz+.032), .075,.075,.012)], c2, res=.35); W.box((BX+x,y+h*.24,BZ+dz+.035), (.17,.03,.012), CR, rot=(-8,x*-30,0))
for x in (BX-.62, BX+.62): pt(W, x, -.02, .15, .24, '#3f86a8' if x < BX else '#e8a04c', fl='#ffd85a' if x < BX else '#f29eb6')
# phố quanh nhà sách
nhapho(-4.9, -5.2, 2.6, 2.9, '#f8b8a0', '#5a8cae', '#458a88'); nhapho(-1.2, -6.6, 3.0, 3.1, '#f4e2b8', None, '#3c80a6'); nhapho(5.2, -5.6, 2.8, 2.9, '#b8dcd8', '#e07a64', '#e8a04c')
W.lamp(-4.35, -.75, 2.0, '#3f7088')
W.tree(-6.0, -3.0, 1.15); W.tree(6.0, -2.6, 1.2); bike(W, 5.15, 0, -1.35, 1.0, '#3c80a6'); shr(W, 6.0, -.95, .42, fl='#ffe28a'); shr(W, -5.6, -1.2, .44, fl='#f8c0d0')
pt(W, -2.66, .02, .16, .30, '#4a88a6', fl='#f29eb6')
# ═════ b · góc quảng trường, hồ tròn thả thuyền
W.zone('b')
W.paving(-4.4, 5.0, -3.6, -.05, 'paving', '#f4e8dc')
HX, HZ, HR = 2.55, -2.05, .98
for k in range(18):
    t = 2*math.pi*(k+.5)/18; q = 2*math.pi*(HR+.03)/18; W.add([box((0,.115,0), q*.50,.115,.085,.02)], ('#dfe3e6', '#ecebe2', '#d2dae0')[k%3], 'stone', at=(HX+(HR+.02)*math.sin(t),0,HZ+(HR+.02)*math.cos(t)), yaw=math.degrees(t), res=.5); W.add([box((0,.245,0), q*.53,.022,.110,.012)], '#fff6e4', 'stone', at=(HX+(HR+.02)*math.sin(t),0,HZ+(HR+.02)*math.cos(t)), yaw=math.degrees(t), res=.5)
W.add([cyl((HX,.02,HZ), (HX,.165,HZ), HR-.02, n=30)], lambda P, n: mix('#4fa8cc', '#a4e0ee', ss(np.hypot(P[:,0]-HX-W.x0*(abs(P[:,0]).mean() > 8), P[:,2]-HZ)*.9+nz3(P,7)*.25, .1, 1.0)), res=.7)
W.add(lathe(curve([(.16,.16), (.10,.26), (.07,.50), (.10,.60), (.30,.70), (.32,.74), (.26,.73), (0,.70)], 3), (HX,0,HZ-.22)), '#f2ecdc', 'stone', res=.6); W.add([cyl((HX,.705,HZ-.22), (HX,.715,HZ-.22), .25)], '#8cd4ec', res=.5); W.add(lathe(curve([(0,.98), (.07,.965), (.17,.88), (.235,.72), (.205,.72), (.14,.86), (.05,.93), (0,.93)], 3), (HX,0,HZ-.22)), lambda P, n: mix('#a4dcf0', '#ffffff', ss(np.sin(np.arctan2(P[:,2]-HZ+.22, P[:,0]-HX)*12), .1, .8)), res=.6)
W.block(HX, HZ, HR+.12); W.clear(HX-1.1, HX+1.1, HZ-1.1, HZ+1.1); W.mark('ho', HX, .165, HZ)
for a, c in ((2.5, '#f6c8d4'), (.3, '#fff0c0'), (5.6, '#f6c8d4')): W.add([ell((HX+.74*math.cos(a),.172,HZ+.74*math.sin(a)), .11,.008,.10)], '#5cb06c', res=.35); W.add([ell((HX+.74*math.cos(a)+.02,.20,HZ+.74*math.sin(a)), .035,.026,.035)], c, res=.32)
# bàn gấp giấy dưới dù sọc
BX2, BZ2 = -.55, -1.35
W.table(BX2, BZ2, 1.22, .62, .47, id='bangap', col='#f0c890', leg='#4a88a6'); W.box((BX2,.483,BZ2), (.92,.012,.50), '#e4f4f6')
for k, c in enumerate(('#f2c04c', '#6cb884', '#e8604c', '#a88ad0')): W.box((BX2+.46+.006*(k%2), .477+.012*k, BZ2-.17), (.20,.011,.20), c, rot=(0, 7*k-9, 0))
W.add(lathe([(.040,0), (.046,.09), (.037,.09), (.034,.02)], (BX2-.50,.47,BZ2-.20)), CO, res=.4); W.add([cap((BX2-.50+a*.016,.50,BZ2-.20), (BX2-.50+a*.04,.64,BZ2-.20+b*.02), .009) for a, b in ((-1,0),(1,1),(0,-1))], '#5a9cc0', res=.3)
PX, PZ = BX2, -2.45
W.cyl((PX,0,PZ), .05, 2.15, CR, prof='trim'); W.cyl((PX,0,PZ), .24, .08, '#5a7c98', prof='stone'); W.block(PX, PZ, .2); n8 = 16
for k in range(n8):
    a, b = 2*math.pi*k/n8, 2*math.pi*(k+1)/n8; p, q = [(PX+1.12*math.cos(t), 1.86, PZ+1.12*math.sin(t)) for t in (a, b)]; c = BL if k % 2 else '#fff6e4'; m = (math.cos((a+b)/2), 0, math.sin((a+b)/2))
    W.mesh([(PX,2.32,PZ), p, q], [(0,1,2)], c, 'trim', flip_to=(m[0]*.4,1,m[2]*.4), bake=False); W.mesh([(PX,2.31,PZ), p, q], [(0,1,2)], c, 'trim', flip_to=(0,-1,0), bake=False)
    W.mesh([p, q, (q[0],1.74,q[2]), (p[0],1.74,p[2])], [(0,1,2,3)], c, 'trim', flip_to=m, bake=False); W.mesh([p, q, (q[0],1.74,q[2]), (p[0],1.74,p[2])], [(0,1,2,3)], c, 'trim', flip_to=(-m[0],0,-m[2]), bake=False)
W.ball((PX,2.36,PZ), .07, YE)
# quầy giấy màu bên trái
QX, QZ = -3.15, -2.35
W.box((QX,.42,QZ+.28), (1.70,.84,.10), '#5fa6b4', 'wood'); W.box((QX,.86,QZ+.22), (1.86,.06,.40), '#f2cc98', 'wood'); W.box((QX,1.0,QZ-.45), (1.70,2.0,.08), '#fbe4c0', 'architecture', 'plaster')
for s in (-1, 1): W.box((QX+s*.86,1.05,QZ+.26), (.09,2.1,.09), CR, 'trim'); W.box((QX+s*.86,.42,QZ-.1), (.06,.84,.70), '#5fa6b4', 'wood')
W.awning(QX, 2.18, QZ-.42, 2.0, 1.05, c0=CO, c1='#fffaf0', drop=.26, n=9); W.sign('Giấy Màu', (QX, 1.60, QZ+.36), 1.0, .24, bg='#3c80a6'); W.block(QX, QZ-.08, .96, .46); W.clear(QX-1.0, QX+1.0, QZ-.6, QZ+.5)
for k in range(6): W.add([cap((QX-.62+.25*k,.90,QZ+.16), (QX-.62+.25*k,1.26+.05*(k%2),QZ+.10), .055)], MAU[k], res=.45); W.add([cyl((QX-.62+.25*k,1.26+.05*(k%2)+.045,QZ+.10), (QX-.62+.25*k,1.27+.05*(k%2)+.047,QZ+.10), .040)], CR, res=.35)
for k in range(5): W.box((QX-.60+.30*k,.52,QZ+.34), (.20,.26,.02), MAU[(k*2+1)%6]); W.add([ell((QX-.60+.30*k,.53,QZ+.352), .05,.05,.006)], CR, res=.3)
# dây treo thuyền giấy từ quầy sang cột đèn
D0, D1 = (-2.2, 2.02, -2.15), (4.55, 2.10, -2.95); W.lamp(4.55, -2.95, 1.95, '#3f7088')
W.add(tube([(D0[0]+(D1[0]-D0[0])*t, D0[1]+(D1[1]-D0[1])*t-.22*math.sin(math.pi*t), D0[2]+(D1[2]-D0[2])*t) for t in np.linspace(0,1,14)], .008), CR, res=.15)
for k in range(9):
    t = (k+.6)/9.4
    if abs(D0[0]+(D1[0]-D0[0])*t-PX) < 1.2: continue
    x, y, z = [D0[i]+(D1[i]-D0[i])*t for i in range(3)]; y -= .22*math.sin(math.pi*t)+.26; W.add([extr([(-.13,.07), (-.08,0), (.08,0), (.13,.07)], .03, (x,y,z)), extr([(-.06,.03), (0,.15), (.06,.03)], .02, (x,y,z)), cap((x,y+.14,z), (x,y+.26,z), .004)], MAU[k%6], res=.4)
nhapho(-4.6, -6.0, 2.7, 3.0, '#a8d0e0', '#e07a64', '#f2c04c'); nhapho(-1.5, -6.6, 2.9, 3.2, '#ffd8a0', None, '#3c80a6'); nhapho(1.7, -6.2, 2.7, 2.8, '#f8b4a4', '#4f86a8', '#458a88'); nhapho(4.8, -6.8, 2.9, 3.2, '#cfe4b8', '#e8946c', '#3c80a6')
W.fence(-1.9, -3.9, 1.2, -3.9, 'hedge'); W.bench(.72, -3.1, 1.2, '#4a90b0'); W.tree(-5.6, -3.4, 1.1); W.tree(5.9, -3.9, 1.2)
pt(W, -1.95, -1.15, .17, .28, '#4a88a6', fl='#ffd85a'); pt(W, 4.35, -1.05, .19, .30, '#e8a04c', fl='#f29eb6'); shr(W, -4.9, -1.1, .46, fl='#fff0b0'); shr(W, 5.6, -1.4, .46, fl='#b8d4f8')
# ═════ c · sân sau nhà sách: giàn nho, thùng gỗ
W.zone('c'); GX = 1.05
gia_sach(W, GX, -1.55, wood_=('#b8845c', '#8a5c4c'), kieu='go')
W.house(-.7, -4.7, w=4.8, d=2.4, wh=2.35, rh=3.35, axis='x', wall=('plaster', '#cfe8ec'), roof=('tiles', '#f0a45c'), ridge='#c8744c'); W.door(-.9, -4.7, .95, 1.9, '#e07a54', arch=True)
for x in (-2.35, .72): W.window(x, 1.25, -4.7, .85, .95, shutters='#3c80a6', glow=True, flowers=True)
W.steps(-.9, -4.40, 1.2, 1); W.awning(-.9, 2.32, -4.68, 1.5, .55, c0=YE, c1=CR, drop=.18, n=7)
W.paving(-4.4, 4.8, -4.1, -.05, 'paving', '#ecdcd0')
# giàn nho
NX, NZ = -2.35, -2.75
W.add([cap((NX+sx*1.25,0,NZ+sz*.62), (NX+sx*1.25,1.92,NZ+sz*.62), .05) for sx in (-1,1) for sz in (-1,1)]+[cap((NX-1.45,1.95,NZ+sz*.62), (NX+1.45,1.95,NZ+sz*.62), .042) for sz in (-1,1)]+[cap((NX-1.25+.5*k,2.02,NZ-.85), (NX-1.25+.5*k,2.02,NZ+.85), .028) for k in range(6)], '#b8845c', 'wood', res=.42)
for sx in (-1, 1): W.block(NX+sx*1.25, NZ+.62, .08); W.block(NX+sx*1.25, NZ-.62, .08)
climb(W, line((NX-1.4,2.10,NZ+.60), (NX+1.4,2.10,NZ+.60), 10)+line((NX-1.2,2.14,NZ), (NX+1.2,2.14,NZ), 7), .17, '#8a5cb0', c=('#3c8c58', '#a4d468'), n=1); climb(W, line((NX-1.27,1.8,NZ+.64), (NX-1.27,.3,NZ+.64), 7), .11, '#8a5cb0', n=1)
def chumnho(x, y, z, c0, c1, s=1.0):
    W.add([ball((x+dx*.052*s, y-dy*.058*s, z+dz*.04*s), .036*s) for dx, dy, dz in ((-1,0,0),(0,0,1),(1,0,0),(-.5,.9,.6),(.5,.9,.6),(0,1.8,.4),(0,.2,-.8),(0,2.6,.2))], lambda P, n: mix(c0, c1, ss(n[:,1]*.6+n[:,2]*.5, -.3, .9)), res=.17); W.add([cap((x,y+.02,z), (x,y+.12,z), .008)], '#7a9c4c', res=.25)
for k, x in enumerate((-1.12, -.68, -.22, .30, .74, 1.14)): chumnho(NX+x, 1.80-.05*(k%2), NZ+.68, *(('#6a3c98','#c08ce0') if k % 3 != 1 else ('#6aa43c','#d8ee8c')), 1.15)
# thùng gỗ dưới giàn, thùng sách, giỏ nho
for x, z in ((NX-.62, NZ-.15), (NX+.02, NZ-.28)): thung(x, z, .27, .64, '#c08c5c')
thung(NX+.62, NZ-.18, .25, .56, '#a87850')
W.books(NX-.62, .645, NZ-.12, 5, 1.1, lying=True); pt(W, NX+.02, NZ-.28, .13, .16, '#4a88a6', fl='#ffd85a', y=.645); wbasket(W, NX+.62, NZ-.18, .18, .16, '#d8a868', fill='#8a5cb0', y=.56)
W.crate(3.75, -2.35, .46, col='#e0b07c'); W.crate(4.28, -2.25, .44, col='#6cacc0'); W.crate(3.98, -2.30, .40, y=.45, col='#d8a470'); longsach(3.84, .82, -2.28, 5, .9, 2)
thung(4.85, -2.75, .28, .68, '#b8845c')
W.lamp(3.15, -3.1, 1.85, '#3f7088'); bulbline(W, (-1.1,2.05,-2.13), (3.15,2.12,-3.02), 8, .24); W.fence(3.2, -4.4, 6.2, -4.0, 'hedge'); W.tree(3.6, -5.6, 1.15); W.tree(-5.4, -4.4, 1.2); W.tree(6.6, -3.2, 1.1); nhapho(6.2, -7.0, 2.7, 3.0, '#f8c0a8', '#5a8cae', '#458a88')
pt(W, 4.75, -1.10, .2, .3, '#4a88a6', fl='#ffd85a'); shr(W, -4.55, -1.25, .44, fl='#b8d4f8'); shr(W, 5.7, -1.3, .45, fl='#f8c0d0');
W.zone('all', 0); forest_dry(W, .8, kinds=('round',)); skyline(W, roofs=('#e8a890', '#9cb4d4')); W.mountains('low')
W.finish(bake='nobake' not in sys.argv)
