# Chương 17 · Rước Đèn Chia Vương Miện.  a: phòng khách Trung thu, bộ cửa bức bàn mở ra sân, mâm cỗ, đèn kéo quân, giá sào đèn (x -12) · b: cây đa già bên đường, chiếu hoa, đôn sứ, lối ra bến (x 0) · c: bến nước cầu gỗ thấp, thuyền kết đèn, sông trăng (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from deco import rug2, lotusf, archbridge, mx
W = World('/home/user/book/ch17', zones=dict(a=-12, b=0, c=12), theme='coast', seed=1717, path='board', theme_over=dict(waterCol=['#5a8cc8', '#86b4e0', '#4a78b8', '#c0dcf0'], density=.62))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, PK, WD, WDD, TI, MI = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#e2b886', '#8e6656', '#a98ad6', '#cfe6e4'
sin, cos, PI = math.sin, math.cos, math.pi
def bui(x, z, s=.4, fl=None, c=('#3f9454','#a8dc62'), n=3): shr(W, x, z, s, fl=fl, c=c, n=n)
def den(x, y, z, r=.11, c=CO, day=.10):      # lồng đèn vải tròn: vỏ màu, đai vàng, sáng khi tối trời
    W.add(ell((x,y,z), r, r*.88, r), c, res=.42); W.add(ell((x,y,z), r*1.02, r*.90, r*1.02), mx(c, '#ffe6a4', .62), 'glow', res=.42, bake=False)
    W.add([cyl((x,y+s*r*.80,z), (x,y+s*r*.98,z), r*.46, n=12) for s in (-1,1)]+[cap((x,y-r*.95,z), (x,y-r*1.7,z), .010,.016)], YE, res=.42)
    if day: W.add(cap((x,y+r*.9,z), (x,y+r*.9+day,z), .006), WDD, res=.3)
def daydenl(p0, p1, n, sag, cols, r=.10):
    T = [tuple(p0[i]+(p1[i]-p0[i])*k/14-(sag*sin(PI*k/14) if i == 1 else 0) for i in range(3)) for k in range(15)]; W.add(tube(T, .009), WDD, res=.3)
    for i in range(n): t = (i+.5)/n; den(*[p0[j]+(p1[j]-p0[j])*t-(sag*sin(PI*t)+r*1.0 if j == 1 else 0) for j in range(3)], r=r, c=cols[i % len(cols)], day=0)
def denong(x, y, z, r, c0=CO, c1='#ffd05c', que=True):      # đèn ông sao năm cánh trong vòng tròn
    W.add(extr(star(r, r*.40, 5), .05, (x,y,z)), c0, res=.6); W.add(extr(star(r*.96, r*.38, 5), .056, (x,y,z)), mx(c0, '#ffd890', .5), 'glow', res=.6, bake=False); W.add(ring((x,y,z), r*1.02, .016, 'z', 28), c1, 'trim', res=.5); W.add([ell((x,y,z+.034), r*.17,r*.17,.014)], '#fff2b8', res=.5)
    if que: W.add(cap((x,y-r*1.0,z), (x,y-r*2.6,z), .013), WD, res=.4)
def nha(x, z, w, wh, rh, wall, roof, axis='x', sh=TE):
    W.house(x, z, w=w, d=2.1, wh=wh, rh=rh, axis=axis, wall=('plaster', wall), roof=('tiles', roof), curve_=.5)
    for k in (-.26,.26): W.box((x+w*k,wh*.55,z+.03), (.62,.68,.05), CR, 'trim'); W.box((x+w*k,wh*.55,z+.055), (.50,.56,.02), '#f0d498', 'trim'); W.box((x+w*k,wh*.55,z+.068), (.50,.56,.006), '#ffe6a8', 'glow', bake=False); W.box((x+w*k,wh*.55,z+.075), (.04,.56,.02), CR, 'trim'); [W.box((x+w*k+s*.40,wh*.55,z+.05), (.15,.70,.04), sh, 'trim') for s in (-1,1)]
def ngoi(x0, x1, y, z0, z1, y1, c='#f0907c', c2='#fbb8a0', n=None):      # dải mái hiên ngói cong mỏng: không phủ bóng xuống phòng
    n = n or int((x1-x0)/.20); W.mesh([(x0,y1,z0),(x1,y1,z0),(x1,y,z1),(x0,y,z1)], [(0,1,2,3)], c, 'distant', flip_to=(0,1,.4), bake=False); W.mesh([(x0,y1-.03,z0),(x1,y1-.03,z0),(x1,y-.03,z1),(x0,y-.03,z1)], [(0,1,2,3)], '#e8c8a4', 'distant', flip_to=(0,-1,0), bake=False)
    for i in range(n+1): a = x0+(x1-x0)*i/n; W.add([cap((a,y1+.01,z0), (a,y+.01,z1+.02), .034), ell((a,y+.0,z1+.035), .045,.045,.018)], c2 if i % 2 else c, 'distant', res=.36, bake=False)

# ═════ a · phòng khách Trung thu
W.zone('a')
ZW, X0, X1, H = -2.75, -4.35, 1.05, 2.02; D0, D1 = -1.55, .15
W.mesh([(X0-.1,.05,ZW),(X1+.1,.05,ZW),(X1+.1,.05,-.10),(X0-.1,.05,-.10)], [(0,1,2,3)], '#f2d4a8', 'wood', 'deck', flip_to=(0,1,0)); W.box(((X0+X1)/2,.022,-.08), (X1-X0+.2,.055,.07), WD, 'wood'); W.box((X1+.09,.022,-1.4), (.07,.055,2.7), WD, 'wood'); W.clear(X0-.2, X1+.3, ZW-.1, .02); W.deck(X0-.1, X1+.1, ZW, -.08, .05)
for a, b in ((X0,D0), (D1,X1)):
    W.mesh([(a,.05,ZW),(b,.05,ZW),(b,H,ZW),(a,H,ZW)], [(0,1,2,3)], '#fdf0da', 'architecture', 'plaster', flip_to=(0,0,1)); W.box(((a+b)/2,.36,ZW+.02), (b-a,.62,.04), '#a4d0cc', 'wood', 'clapboard'); W.box(((a+b)/2,.69,ZW+.03), (b-a,.05,.07), CR, 'trim'); W.block((a+b)/2, ZW, (b-a)/2, .08)
for x in (X0, D0, D1, X1): W.cyl((x,.05,ZW+.06), .062, H-.02, '#c8846a', prof='trim', res=.6); W.add(cyl((x,.05,ZW+.06), (x,.13,ZW+.06), .095,.085, n=14), CR, 'trim', res=.6)
W.box(((X0+X1)/2,H+.05,ZW+.05), (X1-X0+.30,.13,.16), '#c8846a', 'trim'); W.box(((D0+D1)/2,1.72,ZW+.05), (D1-D0,.10,.10), '#c8846a', 'trim')
for i in range(9): x = D0+.10+(D1-D0-.2)*i/8; W.box((x,1.87,ZW+.05), (.030,.24,.04), YE if i % 2 else CR, 'trim')      # ô chấn song trên cửa
# bốn cánh cửa bức bàn gấp về hai bên
for s, x in ((-1,D0+.02),(1,D1-.02)):
    for k in range(2):
        cx, cz, yw = x-s*(.03+.10*k), ZW+.30+.02*k, s*(66-8*k); a = math.radians(yw); d = (cos(a), -sin(a))
        W.box((cx,.88,cz), (.44,1.60,.035), '#4f9a98', 'trim', rot=(0,yw,0)); W.box((cx+sin(a)*.022,1.22,cz+cos(a)*.022), (.32,.66,.012), '#ffe9b8', 'trim', rot=(0,yw,0)); W.box((cx+sin(a)*.030,.44,cz+cos(a)*.030), (.32,.44,.012), '#7cc0b8', 'trim', rot=(0,yw,0)); [W.box((cx+sin(a)*.032+d[0]*q,1.22,cz+cos(a)*.032+d[1]*q), (.018,.66,.012), '#4f9a98', 'trim', rot=(0,yw,0)) for q in (-.08,0,.08)]
    W.block(x-s*.10, ZW+.22, .10, .22)
# mái hiên ngói cong và rèm đèn
ngoi(X0-.35, X1+.35, H+.16, ZW-.55, ZW+.58, H+.62); W.add(tube([(X0-.62,H+.80,ZW-.52),(X0-.30,H+.70,ZW-.55),((X0+X1)/2,H+.67,ZW-.55),(X1+.30,H+.70,ZW-.55),(X1+.62,H+.80,ZW-.52)], .075), '#e07a6c', 'distant', res=.6, bake=False)
daydenl((X0+.1,H+.06,ZW+.64), (X1+.6,H+.06,ZW+.64), 8, .16, (CO, YE, TI, '#6cc0b8'), .115)
# hai vách hông thấp, chậu quất
for s, x in ((-1,X0),(1,X1)):
    W.box((x,.46,ZW+.48), (.07,.82,.86), '#a4d0cc', 'wood', 'clapboard'); W.box((x,.89,ZW+.48), (.13,.06,.92), CR, 'trim'); W.block(x, ZW+.48, .07, .46)
# đèn ông sao, tranh, kệ
denong(-3.62, 1.36, ZW+.09, .30); W.picture(-2.35, 1.42, ZW+.02, .54, .42, 'boat', '#f0a08c'); W.picture(.62, 1.36, ZW+.02, .40, .44, 'flower', '#f2b84c'); vaseL(W, .60, .73, ZW+.20, BL, PK, 1.1); W.box((.60,.70,ZW+.20), (.62,.05,.30), WD, 'wood'); W.box((.60,.38,ZW+.20), (.50,.62,.24), '#f0a890', 'trim'); W.box((.60,.38,ZW+.325), (.40,.44,.012), '#fbd0bc', 'trim'); W.ball((.60,.38,ZW+.335), .022, YE, res=.4); W.block(.60, ZW+.20, .30, .18)
W.wallshelf(-2.35, .92, ZW+.03, .74, 'books')
# đèn kéo quân: đèn giấy sáu cạnh trên giá, bóng ngựa chạy quanh
KX, KZ = -3.72, -1.86
W.add([cap((KX+.20*cos(a),.05,KZ+.20*sin(a)), (KX+.13*cos(a),.46,KZ+.13*sin(a)), .020) for a in (.5,2.6,4.7)], '#c8846a', res=.5); W.add(cyl((KX,.45,KZ), (KX,.50,KZ), .27, n=6), '#c8846a', 'trim', res=1); W.add(cyl((KX,.50,KZ), (KX,1.02,KZ), .225, n=6), '#fff0cc', 'trim', res=1); W.add(cyl((KX,.502,KZ), (KX,1.018,KZ), .228, n=6), '#ffe4a0', 'glow', res=1, bake=False); W.add([cap((KX+.232*cos(a),.50,KZ+.232*sin(a)), (KX+.232*cos(a),1.02,KZ+.232*sin(a)), .013) for a in np.linspace(0, 2*PI, 7)[:-1]], CO, res=.3); W.add(cyl((KX,1.02,KZ), (KX,1.07,KZ), .27, n=6), CO, 'trim', res=1); W.add(cyl((KX,1.07,KZ), (KX,1.24,KZ), .24,.03, n=6), YE, 'trim', res=1); W.ball((KX,1.28,KZ), .035, CO, res=.4); W.block(KX, KZ, .28)
for k, a in enumerate((PI/3, 2*PI/3, PI/2+.0)):
    c = (KX+.212*cos(a), .74, KZ+.212*sin(a)); yw = 90-math.degrees(a)
    if k < 3: W.add([ell((0,0,0), .052,.028,.006), ell((.050,.036,0), .024,.016,.006,(0,0,30))]+[cap((q,-.01,0), (q*1.35,-.060,0), .007) for q in (-.036,.0,.036)], '#c8705c', at=c, yaw=yw, res=.4) if k == 2 else None
# mâm cỗ Trung thu
MX, MZ = -2.36, -1.72
W.table(MX, MZ, 1.42, .74, .42, '#c8846a'); W.add(box((MX,.435,MZ), .74,.010,.40,.01), '#f6b49c', res=.6); W.add([ell((MX-.70+.14*k,.415,MZ+.40), .070,.045,.012) for k in range(11)], lambda P, n: mix(CR, '#f6b49c', ss(np.sin(P[:,0]*22), -.1, .1)), res=.42); y = .475
for x, z, r in ((-.42,.02,.115),(-.24,-.10,.10),(-.36,-.20,.09)): W.add(ell((MX+x,y+r*.9,MZ+z), r), lambda P, n: mix('#c8d860', '#f0ee9c', ss(n[:,1], -.4, .8)), res=.5)
W.add([ell((MX-.42+.07*a,y+.225+.05*(a == 0),MZ+.02), .060,.020,.034,(0,0,-30*a)) for a in (-1,0,1)], '#64b04c', res=.4)
W.add(ell((MX+.38,y+.12,MZ-.12), .17,.135,.135), lambda P, n: mix('#4c9a58', '#a4d470', ss(np.sin(np.arctan2(P[:,1]-y-.12,P[:,2]-MZ+.12)*8), -.3, .3)), res=.6)      # dưa hấu
W.add([ell((MX+.02+.075*cos(a),y+.05+.075*k,MZ-.10+.075*sin(a)), .052) for k, L_ in enumerate((5,3,1)) for a in (np.linspace(0, 2*PI, L_+1)[:-1] if L_ > 1 else (0,))], lambda P, n: mix('#f0885c', '#ffc07c', ss(n[:,1], -.4, .8)), res=.36)      # hồng xếp tháp
W.add([cyl((MX+x,y,MZ+z), (MX+x,y+.05,MZ+z), .062,.056, n=12) for x, z in ((.10,.18),(.26,.20),(.18,.07))], lambda P, n: mix('#d89450', '#f6c880', ss(n[:,1], .2, .8)), res=.7); W.teaset(MX-.10, y, MZ+.20, '#7ab8c8'); dots(W, [(MX+.55+.05*cos(a),y+.03,MZ+.17+.05*sin(a)) for a in (0,1.3,2.6,3.9,5.2)], .034, '#c884c8')
# thảm và gối tròn của Vua, gối ngồi
rug2(W, -1.15, -.92, 3.3, 1.30, '#f0a08c', '#fff4dc', '#6cb8b8', y=.056)
W.add([ell((-1.02,.105,-.92), .27,.058,.25)], lambda P, n: mix('#f6c45c', '#fff0c0', ss(np.sin(np.arctan2(P[:,2]+.92,P[:,0]+1.02)*12), -.2, .3)*.7), res=.7); W.add([ell((-1.02+.255*cos(a),.09,-.92+.235*sin(a)), .024) for a in np.linspace(0, 2*PI, 13)[:-1]], CO, res=.36); W.deck(-1.28, -.76, -1.16, -.68, .155)
cushion_ = [(-3.05,-.74,'#8cc4d0'),(-3.45,-1.12,'#f29eb6')]
for x, z, c in cushion_: W.add([ell((x,.10,z), .19,.055,.18)], lambda P, n, c=c: mix(c, '#fff4e4', ss(np.sin(P[:,0]*36), .4, .7)*.6), res=.55); W.block(x, z, .2)
# sân bên phải: giá cắm năm cây sào, ghế băng xếp đèn
for x in (1.52, 4.62): W.cyl((x,0,-1.92), .042, .52, '#c8846a', prof='trim', res=.5); W.ball((x,.55,-1.92), .056, YE, res=.42)
W.box((3.07,.40,-1.92), (3.16,.07,.075), '#c8846a', 'wood'); W.box((3.07,.12,-1.92), (3.16,.06,.075), '#c8846a', 'wood'); W.block(3.07, -1.92, 1.62, .08); W.add([ring((1.87+.60*i,.445,-1.92), .034, .010, 'y', 10) for i in range(5)], YE, res=.4)
W.box((3.06,.285,-1.26), (3.56,.055,.32), '#8cc4c8', 'wood'); [W.box((3.06+s*1.55,.13,-1.26+t*.09), (.07,.27,.06), '#5aa0a4', 'wood') for s in (-1,1) for t in (-1,1)]; W.box((3.06,.17,-1.26), (3.0,.045,.05), '#5aa0a4', 'wood'); W.block(3.06, -1.26, 1.80, .18)
W.paving(1.25, 5.3, -2.5, -.12, 'paving', '#f4e6da')
bui(1.55, -2.75, .5, '#f8c0d0'); bui(2.55, -2.95, .46, '#fff0b0'); bui(3.65, -2.85, .52, '#f0a890'); bui(4.75, -2.7, .46, '#f8c0d0'); W.fence(1.2, -3.4, 5.6, -3.4, 'picket'); W.tree(5.9, -5.0, .95); W.tree(-6.6, -4.3, 1.25); W.tree(-3.4, -5.6, 1.2); nha(1.9, -7.6, 3.2, 2.1, 3.5, '#fff0d6', '#ec9484'); pt(W, 5.42, -1.05, .17, .30, '#f0a878', fl='#c0a0e4'); pt(W, -4.72, -.62, .19, .32, BL, fl=PK); lemon_ = None
bui(-1.2, -3.9, .5, '#f8c0d0'); bui(-.3, -3.7, .44, '#fff0b0'); den(-1.02, 1.30, -3.6, .12, TI, .3); den(-.42, 1.44, -3.7, .12, YE, .3); W.tree(-5.4, -2.7, .72); W.lamp(5.65, -1.75, 1.75, '#4f7a8c'); bui(-5.6, -1.4, .5, '#fff0b0'); W.tree(6.2, -3.4, 1.0)

# ═════ b · cây đa già bên đường
W.zone('b')
DXA, DZA = -3.55, -3.05
W.clay([([cap((0,-.1,0), (.05,1.5,0), .40,.27), cap((-.34,-.1,.10), (-.12,1.1,.02), .17,.13), cap((.36,-.1,.12), (.10,1.0,.02), .16,.12), cap((.05,1.4,0), (-.85,2.35,.05), .20,.13), cap((.05,1.4,0), (.95,2.30,.10), .19,.12), cap((.05,1.3,0), (.10,2.5,-.1), .20,.15), cap((-.60,0,.22), (-.42,.12,.12), .10,.12), cap((.66,0,.24), (.44,.14,.12), .10,.12)], lambda P, n: mix('#a47c64', '#d0a888', ss(np.sin(np.arctan2(P[:,2],P[:,0])*9+P[:,1]*2), -.4, .7)))], (DXA,W.h(DXA,DZA),DZA), voxel=.045, tris=1900, prof='wood'); W.block(DXA, DZA, .72, .42)
W.add([cap((DXA+x,2.2-.1*abs(x),DZA+z), (DXA+x*1.03,h,DZA+z+.03), .020,.028) for x, z, h in ((-1.30,.25,.0),(-1.02,.42,.7),(1.05,.45,.0),(1.32,.22,.9),(.72,.52,1.15))], '#b89478', res=.4)
for x, y, z, s in ((-3.6,4.05,-3.3,1.25),(-4.9,3.55,-2.95,.95),(-2.3,3.6,-3.0,1.0),(-3.4,3.7,-4.3,1.2),(-5.4,3.4,-4.2,1.0)): W.trees.append((x, y-2.15*s, z, s))
for x, y, z, c in ((-4.55,1.72,-2.42,CO),(-2.62,1.80,-2.36,YE),(-1.78,2.02,-2.62,TI),(-5.25,1.95,-2.5,'#6cc0b8')): den(x, y, z, .135, c, .42)
denong(-3.42, 1.32, -2.52, .24, '#f0826c', que=False); W.add(cap((-3.42,1.56,-2.52), (-3.42,2.1,-2.62), .006), WDD, res=.3)
# bàn thấp bày tám đĩa bánh dẻo
W.table(-2.92, -1.58, 1.86, .80, .36, '#e2b886', id='bban'); W.add(box((-2.92,.372,-1.58), .965,.008,.425,.008), '#8cc8c8', res=.6); W.add([extr([(-.07,0),(.07,0),(0,-.10)], .010, (-3.78+.156*k,.368,-1.152)) for k in range(12)], '#fff4dc', res=.4)
# chiếu hoa, đôn sứ đặt vương miện
rug2(W, -.30, -.80, 4.1, 1.40, '#f29eb6', '#fff6e2', '#6cbcb0', y=.016); W.clear(-2.6, 3.6, -1.75, .0)
W.add(lathe(curve([(.12,0),(.165,.05),(.195,.15),(.165,.25),(.150,.285),(0,.295)], 4), (-.35,.016,-.50), n=26), lambda P, n: mix('#fffaf2', '#5a9cc4', ((np.abs(P[:,1]-.05) < .014) | (np.abs(P[:,1]-.27) < .014) | ((np.sin(np.arctan2(P[:,2]+.50,P[:,0]+.35)*6) > .55) & (np.abs(P[:,1]-.16) < .055)))*.9), res=1); W.block(-.35, -.50, .20)
# bờ rào hoa, bụi quanh chỗ nấp, tre, biển
W.fence(-1.2, -2.75, 2.1, -2.75, 'picket'); bui(-.95, -2.45, .46, '#f8c0d0'); bui(.05, -2.52, .42, '#fff0b0'); bui(1.0, -2.45, .48, '#f0a890'); bui(1.85, -2.5, .42, '#c0a0e4'); bui(2.35, -2.35, .44, '#fff0b0'); bui(3.75, -2.05, .52, '#f8c0d0')
W.lamp(2.05, -2.05, 1.72, '#4f7a8c'); W.sign('Bến Sông', (4.55, 1.18, -1.52), 1.05, .30, bg='#4a88a6', post=True); daydenl((-1.35,2.30,-2.7), (2.05,2.02,-2.2), 5, .26, (YE, CO, '#6cc0b8', PK), .12)
bam(W, 5.4, -2.9, 1.0, 6); bam(W, 3.2, -3.5, .95, 5); W.tree(.6, -4.8, .85); W.tree(6.3, -4.2, 1.1); W.tree(-6.7, -2.4, .95); nha(-.9, -8.2, 3.2, 2.1, 3.5, '#e8f0ec', '#8cb0cc', sh=CO); W.rock(4.1, -.95, .22); W.rock(-4.85, -1.15, .24); pt(W, -4.55, -1.45, .16, .26, '#f0a878', fl='#f29eb6'); pt(W, 5.35, -1.15, .16, .26, BL, fl='#ffd85a')
# ═════ c · bến nước thả đèn
W.zone('c')
W.water(-5.4, 11.5, -13.5, -1.78, -.10, 1.2)
W.paving(-3.6, 4.6, -1.42, -.10, 'paving', '#f2e6da'); W.add([box((x,.0,-1.50), .27,.060,.085,.02) for x in np.arange(-3.4, 4.7, .56)], lambda P, n: mix('#d8d4c8', '#f3ece0', ss(n[:,1], 0, 1)), 'stone', res=.4); W.block(.6, -1.55, 4.1, .07)
# cầu gỗ thấp bên trái
W.pier(-4.35, -3.20, -4.6, -1.45, .08); W.block(-3.78, -3.1, .62, 1.6)
for x, z in ((-4.36,-2.4),(-3.18,-2.4),(-4.36,-4.5),(-3.18,-4.5)): W.cyl((x,-.35,z), .055, 1.35, '#b08468', prof='wood', res=.5); den(x, 1.16, z, .11, CO if x < -4 else YE, .0); W.add(cap((x,1.0,z), (x,1.08,z), .012), WDD, res=.3)
W.add([cap((x,.62,-2.4), (x,.62,-4.5), .014) for x in (-4.36,-3.18)], '#e8cc98', res=.3)
# ván thấp xếp hoa đăng
W.box((-.75,.150,-.66), (3.95,.050,.40), WD, 'wood'); [W.box((-.75+s*1.7,.065,-.66), (.10,.13,.32), WDD, 'wood') for s in (-1,0,1)]; W.block(-.75, -.66, 2.0, .20)
# thuyền kết đèn
def thuyen(x, z, L, c, c2, yaw=0):
    W.clay([([ell((0,.05,0), L*.5,.20,.36), cap((-L*.38,.12,0), (-L*.53,.30,0), .13,.05), cap((L*.38,.12,0), (L*.53,.30,0), .13,.05)], lambda P, n: mix(c, c2, ss(P[:,1], .06, .16)))], (x,-.12,z), yaw=yaw, voxel=.035, tris=700); W.add(box((x,.01,z), L*.36,.03,.22,.01), '#f2d4a8', 'wood', res=.5)
    for s in (-1,1): W.add(cap((x+s*L*.30,.0,z), (x+s*L*.30,.95,z), .018), WD, res=.4)
    W.add([ell((x,.98,z), L*.38,.10,.34)], '#fff0d0', res=.6); daydenl((x-L*.36,.92,z+.30), (x+L*.36,.92,z+.30), 4, .05, (CO, YE, PK), .075)
thuyen(4.3, -3.5, 2.1, '#d8604c', '#f6a88c'); thuyen(-2.3, -7.4, 1.9, '#3c80a6', '#a4d4e0')
# lá sen, sen bờ, lau
for x, z, r in ((-2.5,-2.05,.17),(2.75,-2.15,.18),(5.6,-2.4,.20),(-1.55,-2.0,.13),(6.3,-3.4,.2)): W.add(cyl((x,-.095,z), (x,-.080,z), r, n=16), '#7cc490', res=.7)
lotusf(W, 2.95, -.08, -2.1, '#f29ec0', .09); lotusf(W, -2.4, -.08, -2.2, '#ffd0dc', .08); lotusf(W, 5.8, -.08, -2.6, '#f29ec0', .09)
reeds(W, 5.4, -1.9, 7, .6); reeds(W, -5.0, -2.1, 6, .6)
# bờ bên kia: nhà sáng cửa, cầu đá cong
for x in np.arange(-9, 15, 3.1): W.tree(x+.5*sin(x*3), -15.4-1.0*abs(sin(x)), .82+.14*sin(x*2)) if not 1.5 < x < 5 else None
nha(-2.6, -14.6, 3.0, 1.9, 3.1, '#fff0d6', '#ec9484'); nha(8.6, -14.8, 3.0, 1.9, 3.1, '#e8f0ec', '#8cb0cc', sh=CO); archbridge(W, 1.2, 6.2, -12.6, w=.9, rise=1.0, col='#ece2d8', y=-.1)
W.lamp(4.85, -1.15, 1.72, '#4f7a8c'); bui(5.7, -1.2, .5, '#f8c0d0'); W.tree(7.2, -.9, 1.05); bui(-5.2, -1.2, .46, '#fff0b0'); W.bench(6.4, -.75, 1.2, '#8cc4c8') if 0 else None; pt(W, 5.35, -.7, .16, .26, '#f0a878', fl='#ffd85a'); palm(W, 6.4, -2.0, 1.0) if 0 else None
W.zone('all', 0); forest_dry(W, .58, kinds=('round',), s=.80); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
