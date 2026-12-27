# Chương 1 · Ếch ngồi đáy giếng.  a: phòng Cốm ban đêm (x -12) · b: giếng làng cũ, cắt dọc như tranh sách (x 0) · c: gốc đa, cổng làng (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
T, CX, R, ZF = 1.5, .5, .82, -.70          # đỉnh gò, tâm giếng, bán kính lòng giếng, mặt cắt phía trước
W = World('/home/user/book/ch01', zones=dict(a=-12, b=0, c=12), theme='meadow', seed=11, path='stones', theme_over=dict(leaf=['#3f8a6c', '#66ac6a', '#96c868', '#c6e482'], flowers=dict(pink=1, daisy=1.3, butter=1, blue=.6, lavender=.5)))
track(W); small(W, 1.0); hang = lambda *a: lampL(W, *a); vase = lambda *a: vaseL(W, *a)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#a8785c'
# ═════ a · phòng Cốm
W.zone('a'); RX, RZ, RW, RD, RH = .2, -.35, 5.8, 2.7, 2.35; ZB = RZ-RD+.04; HX, HY, HW, HH = 1.15, 1.48, 1.15, 1.0      # ô cửa sổ mở
mesh0 = W.mesh
def holed(verts, faces, col, prof='prop', tex=None, *a, **k):      # tường sau có ô cửa sổ trống
    xs, ys, zs = [v[0] for v in verts], [v[1] for v in verts], [v[2] for v in verts]
    if prof == 'architecture' and len(verts) == 4 and max(zs)-min(zs) < 1e-6 and max(xs)-min(xs) > RW-.1 and min(ys) == 0:
        x0, x1, h, z = min(xs), max(xs), max(ys), zs[0]; a0, b, c, d = RX+HX-.2-HW/2, RX+HX-.2+HW/2, HY-HH/2, HY+HH/2
        for p, q, r, s in ((x0, a0, 0, h), (b, x1, 0, h), (a0, b, 0, c), (a0, b, d, h)): mesh0([(p,r,z),(q,r,z),(q,s,z),(p,s,z)], [(0,1,2,3)], col, prof, tex, **k)
        return
    return mesh0(verts, faces, col, prof, tex, *a, **k)
W.mesh = holed
W.room(RX, RZ, w=RW, d=RD, h=RH, wall=('clapboard', '#d8ecf2'), floor=('deck', '#ffffff'), roof=('tiles', '#e88a78'), rtype='gable', rh=3.75, side=.5, beam=CR)
W.mesh = mesh0
wx = HX
W.box((wx, HY+HH/2+.05, ZB-.02), (HW+.26,.10,.16), CR, 'trim'); W.box((wx, HY-HH/2-.05, ZB+.02), (HW+.34,.10,.26), CR, 'trim')
for s in (-1, 1):
    W.box((wx+s*(HW/2+.05), HY, ZB-.02), (.10,HH+.1,.16), CR, 'trim'); W.box((wx+s*(HW/2+.30), HY, ZB+.10), (.50,HH,.05), '#5fa6b8', 'trim', rot=(0,-s*26,0))      # hai cánh cửa mở
    for k in range(4): W.box((wx+s*(HW/2+.30), HY-.36+.24*k, ZB+.135), (.40,.16,.02), '#8cc8d2', 'trim', rot=(0,-s*26,0))
W.curtain(wx, HY+.10, ZB+.10, 1.75, 1.12, '#f7b0a4') if 0 else None
# giá sách lớn: hàng thứ ba để trống cho hàng sách phát sáng (đồ vật kesang)
SX, SZ, SW = -1.62, -2.86, 1.75
W.shelf(SX, SZ, SW, 2.02, .32, 5, fill='books', col='#d8b080'); W.box((SX, 2.09, SZ), (SW+.14,.08,.40), '#c89868')
W.mark('hangsach', SX, .05+2*(1.97/5), SZ)
# bàn thấp giữa phòng, đặt Cuốn Sách Cổ và chỗ Bé Mọt Giấy đứng
TX, TZ, TH = .15, -1.42, .50
W.table(TX, TZ, 1.5, .66, TH, id='ban', col='#d6a878'); W.deck(TX-.75, TX+.75, TZ-.33, TZ+.33, TH)
W.box((TX, TH+.006, TZ), (1.02,.012,.44), '#5a9cb4', 'trim'); W.box((TX, TH+.010, TZ), (.94,.012,.37), '#a8dce0', 'trim')
W.rug(.1, -.98, 3.3, 1.25, '#f29c8c', '#fff2dc', '#4f9ab0')
# giường nhỏ của Cốm bên phải
BX = 2.42; W.box((BX, .20, -2.25), (1.02,.26,1.50), '#d8a878'); W.box((BX, .62, -2.99), (1.10,.98,.09), '#c8946a'); W.add([ell((BX,1.10,-2.99), .55,.20,.045)], '#c8946a', res=.5)
W.add([box((BX,.39,-2.22), .48,.09,.72,.06)], '#fffaf2', res=.5); W.add([box((BX,.455,-2.02), .50,.075,.52,.06)], lambda P, n: np.where((((np.round((P[:,0]+12)*5.2)+np.round(P[:,2]*5.2)) % 2) == 0)[:,None], hexrgb('#5f9fd0'), hexrgb('#a8d4ee')), res=1.0); W.add([ell((BX,.53,-2.72), .33,.10,.16)], '#ffe6ec', res=.45); W.add([box((BX,.475,-2.50), .505,.07,.07,.05)], '#fff6ea', res=.4)
W.clear(BX-.6, BX+.6, -3.1, -1.4); W.block(BX, -2.25, .52, .78)
# gấu bông thỏ trên giường, đèn ngủ, tủ nhỏ, tranh, dây sao
W.add([ell((BX+.18,.60,-2.36), .085,.10,.075), ell((BX+.18,.75,-2.34), .082,.075,.075), ell((BX+.14,.87,-2.35), .024,.08,.02,(0,0,8)), ell((BX+.23,.86,-2.35), .024,.08,.02,(0,0,-14)), ell((BX+.10,.55,-2.26), .035,.03,.06), ell((BX+.26,.55,-2.26), .035,.03,.06)], '#fbe0c8', res=.4); dots(W, [(BX+.15,.765,-2.265), (BX+.21,.765,-2.265)], .010, '#4c4050')
W.box((-.42,.30,-2.86), (.56,.60,.38), '#6fb4bc', 'trim'); [W.box((-.42,.17+.27*k,-2.665), (.46,.22,.02), '#a4d6d8', 'trim') for k in range(2)]; dots(W, [(-.42,.17,-2.648), (-.42,.44,-2.648)], .02, YE)
W.add(lathe([(.09,0), (.05,.03), (.02,.06), (.02,.16)], (-.42,.60,-2.88)), '#f2b84c', res=.5); W.add(lathe([(.15,0), (.09,.17), (0,.17)], (-.42,.74,-2.88)), CO, res=.6); W.add(ell((-.42,.76,-2.88), .11,.05,.11), '#ffe6a4', 'glow', res=.4); W.books(-.26,.60,-2.80,3,.8,lying=True)
W.picture(-.42, 1.55, ZB, .52, .42, 'star'); W.picture(2.45, 1.72, ZB, .54, .42, 'boat'); W.picture(2.0, 1.62, ZB, .26, .34, 'flower')
W.wallshelf(-.30, 1.16, ZB, .62, 'plants'); W.clock(.22, 1.95, ZB, .13, TE)
for k, (x, y, c) in enumerate(((-1.1,2.06,'#ffd85a'), (-.55,1.94,'#f8b4c4'), (0.0,2.08,'#a8d8f0'), (1.9,2.02,'#ffd85a'), (2.35,1.90,'#b8e0a8'))):      # sao giấy treo
    W.add(cap((x,y+.05,-.95), (x,2.33,-.95), .004), '#8e6656', res=.16); W.add(extr(star(.085,.042), .022, (x,y,-.95)), c, res=.5)
hang(.55, 1.86, -1.75, YE, .34)
W.add([ell((-2.30,.17,-.95), .17,.16,.17)], lambda P, n: np.where((np.sin(np.arctan2(P[:,2]+.95,P[:,0]+2.30)*3) > 0)[:,None], hexrgb('#ef6f5c'), hexrgb('#fff4dc')), res=.7); W.block(-2.30, -.95, .16)      # quả bóng
W.box((-2.38,.20,-1.55), (.46,.36,.36), '#f2c060'); W.box((-2.38,.40,-1.55), (.50,.06,.40), '#e0954a'); W.add(extr(star(.08,.04), .02, (-2.38,.21,-1.365)), CR, res=.5); W.block(-2.38, -1.55, .24, .19)     # hòm đồ chơi
W.window(-1.55, 2.85, RZ+.02, .5, .5) if 0 else None
# ngoài sân: chậu hoa, hàng rào, cây, nhà hàng xóm xa
pt(W, -3.05, -.35, .2, .30, '#4a88a6', fl='#ffd85a'); pt(W, 3.45, -.35, .2, .30, '#e8a878', fl='#f29eb6'); shr(W, -3.6, -1.3, .5, fl='#fff0b0'); shr(W, 3.95, -1.2, .46, fl='#f8c0d0')
W.fence(-6.6, -1.55, -4.2, -1.55); W.fence(4.5, -1.55, 5.3, -1.55); W.tree(-4.6, -3.2, 1.05); W.tree(4.4, -3.6, 1.0); W.house(-6.2, -5.6, w=3.0, d=2.6, wh=2.0, rh=3.5, wall=('plaster', '#f6ead2'), roof=('tiles', '#6fa4b8'), ridge='#5a88a0'); W.window(-6.2, 1.15, -5.6, .75, .75, shutters='#e0895c', glow=True)
W.lamp(-3.9, -.75, 1.75, '#4f7a8c')
# ═════ b · giếng làng cũ: gò đất cắt đứng phía trước, thấy lòng giếng từ đáy lên miệng
W.zone('b'); SL, SR, SB = -2.70, -1.60, -2.02        # khe bậc thang trong gò
def mound(x, z):
    sx = float(ss(5.0-abs(x-.35), 0, 1.35)); sz = 1.0 if z > -3.5 else float(ss(z+5.0, 0, 1.5)); return T*sx*sz*(1+.018*math.sin(x*3.1)*(abs(x-.35) > 3.2))
xs = sorted(set([round(float(v),3) for v in np.linspace(-4.65, 5.35, 41)]+[SL, SR])); zs = [ZF, -1.0, -1.35, -1.7, SB, -2.5, -3.0, -3.5, -4.0, -4.5, -5.0]
def inwell(x, z): return math.hypot(x-CX, z-ZF) < R+.10
V_, F_, ix = [], [], {}
def vid(x, z):
    k = (x, z)
    if k not in ix: ix[k] = len(V_); V_.append((x, mound(x, z), z))
    return ix[k]
for i in range(len(xs)-1):
    for j in range(len(zs)-1):
        x0, x1, z0, z1 = xs[i], xs[i+1], zs[j], zs[j+1]
        if x0 >= SL-1e-6 and x1 <= SR+1e-6 and z1 >= SB-1e-6: continue
        if inwell((x0+x1)/2, (z0+z1)/2) or any(inwell(a, b) for a in (x0, x1) for b in (z0, z1)): continue
        F_.append((vid(x0,z0), vid(x1,z0), vid(x1,z1), vid(x0,z1)))
turf = lambda P, n: mix(mix('#86bc4a', '#a4d45c', ss(nz3(P*np.array([1,0,1]), .9, 7), -.3, .5)), '#6fa844', ss(-n[:,1], -.8, -.3))
W.mesh(V_, F_, turf, 'terrain' if 0 else 'foliage', flip_to=(0,1,0), smooth_=True, bake=False)
# vành cỏ quanh miệng giếng: nối lưới gò với thành giếng
rim = [(CX+math.sin(a)*q, T, ZF-math.cos(a)*q) for a in np.linspace(-math.pi/2, math.pi/2, 25) for q in (R+.02, 1.42)]; W.mesh(rim, [(2*k, 2*k+2, 2*k+3, 2*k+1) for k in range(24)], '#e4dcc8', 'stone', 'cobble', flip_to=(0,1,0))
# mặt đất cắt đứng: lớp cỏ, đất, sỏi, đất sét xanh
def soil(P, n):
    x, y = P[:,0], P[:,1]; w = .05*np.sin(x*2.3)+.03*np.sin(x*5.1+1); c = mix('#e8bc90', '#f4d2a6', ss(nz3(P, 2.2, 3), -.3, .6)); c = mix(c, '#d49c78', ss(np.sin((y+w)*13+nz3(P, 1.2, 5)*2), .55, .95)*.45); c = mix(c, '#a8b8c4', ss(-(y+w), -.52, -.42)*.85); c = mix(c, '#7f9fb4', ss(-(y+w), -.22, -.12)*.8); return mix(c, '#8cc054', ss(y+w*.8+.05*np.sin(x*17), 1.36, 1.42)*(np.abs(x-.35) < 3.7))
def front(xa, xb, n=14, m=9):
    X = np.linspace(xa, xb, n); vs = [(float(x), mound(float(x), ZF)*k/m, ZF+(.025*math.sin(x*7+k*2) if 0 < k < m else 0)) for k in range(m+1) for x in X]; W.mesh(vs, [(k*n+i, k*n+i+1, (k+1)*n+i+1, (k+1)*n+i) for k in range(m) for i in range(n-1)], soil, 'stone', flip_to=(0,0,1), smooth_=True)
front(-4.65, SL, 9); front(SR, CX-R, 12); front(CX+R, 5.35, 20)
# lòng giếng: nửa vòng trong, gạch đá rêu, tối dần xuống đáy
na, ny = 25, 11; A_ = np.linspace(-math.pi/2, math.pi/2, na)
def inner(P, n):
    y = P[:,1]; a = np.arctan2(P[:,0]-CX, ZF-P[:,2]); row = np.floor(y/.17); u = a/.30+.5*(row % 2); e = np.minimum(np.abs((u % 1)-.5)*2, 1); j = np.maximum(ss(np.abs((u % 1)-.5), .43, .5), ss(np.abs((y/.17 % 1)-.5), .40, .5))
    k = np.sin(np.floor(u)*12.9+row*7.7)*.5+.5; c = mix(mix('#b8c8cc', '#dcdccc', k), '#a4b4d0', (np.sin(np.floor(u)*5.1+row*3.3) > .4)*.6); c = mix(c, '#6d8794', j*.75); c = mix(c, '#7cb860', ss(nz3(P*np.array([1,1.4,1]), 2.6, 8)+.35*(1-y/T), .12, .55)*.8); return mix(c, '#33587c', ss(-y, -1.15, -.05)*.62)
nb = 61; mb = 37; A2 = np.linspace(-math.pi/2, math.pi/2, nb); W.mesh([(CX+math.sin(a)*R, T*k/(mb-1), ZF-math.cos(a)*R) for k in range(mb) for a in A2], [(k*nb+i, k*nb+i+1, (k+1)*nb+i+1, (k+1)*nb+i) for k in range(mb-1) for i in range(nb-1)], inner, 'stone', flip_to=(0,0,1), smooth_=True, bake=False)
# đáy giếng: nước, đá, bậc đá rêu bám thành giếng (đường ếch leo)
W.mesh([(CX, .10, ZF)]+[(CX+math.sin(a)*R, .10, ZF-math.cos(a)*R) for a in A_], [(0, k+1, k+2) for k in range(na-1)], lambda P, n: mix('#5fb4cc', '#bfeaf0', ss(np.sin(np.hypot(P[:,0]-CX, P[:,2]-ZF+.28)*22), .55, .95)*.7), 'stone', flip_to=(0,1,0), bake=False)
stone = lambda c='#c4ccd4': (lambda P, n: mix(mix('#7f92a8', c, ss(n[:,1]*.8+n[:,2]*.4, -.6, .8)), '#7cb85c', ss(n[:,1]+nz3(P, 7)*.6, .55, 1.0)*.8))
W.add([ell((CX,.11,-1.02), .30,.10,.20)], stone(), 'stone', res=.6, bake=False); W.mark('dagieng', CX, .205, -1.02)
STEP = [(.10,.50,-1.33), (.38,.80,-1.47), (.88,1.08,-1.36), (1.17,1.36,-1.10)]
for x, y, z in STEP: W.add([ell((x,y-.03,z-.02), .15,.055,.12,(0,25*(CX-x),0))], stone('#d0d4cc'), 'stone', res=.42, bake=False)
W.add([ell((CX-.55,.10,-.78), .17,.12,.13), ell((CX+.50,.09,-.76), .19,.11,.13), ell((CX-.12,.05,-.70), .20,.08,.10), ell((CX+.24,.05,-.70), .16,.07,.09)], stone(), 'stone', res=.42, bake=False)
for k, (a, y, l) in enumerate(((-62,1.42,.40), (-30,1.45,.52), (8,1.46,.34), (38,1.44,.48), (70,1.42,.30))):      # rêu, dương xỉ rủ
    q = math.radians(a); x, z = CX+math.sin(q)*(R-.03), ZF-math.cos(q)*(R-.03); W.add([cap((x,y,z), (x+.03*math.sin(k*2),y-l,z+.02), .035, .010), cap((x+.06,y,z), (x+.08,y-l*.62,z+.02), .028, .008)], lambda P, n: mix('#4f9a4c', '#a4d864', ss(P[:,1], y-l, y)), 'foliage', res=.3)
# vành giếng bằng đá đẽo
for k in range(11):
    a = math.radians(-90+18*k); x, z = CX+math.sin(a)*(R+.11), ZF-math.cos(a)*(R+.11); W.add(box((0,0,0), .150,.145,.115,.035), ['#ece6d8','#dfe4e6','#f6f0e2','#d6dcdc'][k%4], 'stone', at=(x, T+.14, z), yaw=-math.degrees(a), res=.5)
W.mark('miengieng', CX+R+.11, T+.285, ZF-.05); W.block(CX, ZF-.05, R+.30)
# bậc thang đá lên gò, tường hai bên
NS = 7; D_ = (SB+.26)/-1/NS*-1; z0 = -.26; dz = (SB-z0)/NS
for k in range(NS): h = T*(k+1)/NS; W.box(((SL+SR)/2, h/2, z0+dz*(k+.5)), (SR-SL-.02, h, abs(dz)+.01), ['#e8e0d0','#dcdcd4','#f2ebdc'][k%3], 'stone')
for x in (SL-.03, SR+.03):
    W.mesh([(x,0,ZF),(x,0,SB),(x,T,SB),(x,T,ZF)], [(0,1,2,3)], soil, 'stone', flip_to=(1 if x < -2 else -1,0,0))
    for k in range(4): W.add(ell((x, .16+.30*k, -.34-.36*k), .13,.15,.17,(0,20*k,0)), stone('#dcd8cc'), 'stone', res=.36)
W.ramps = [[round(SL+.10,3), round(SR-.10,3), [[z0, 0.02], [SB, T]]]]; W.deck(-4.0, 4.4, -3.5, ZF-.02, T)
W.block((SL-4.65)/2, ZF, (SL+4.65)/2, .10); W.block((SR+5.35)/2, ZF, (5.35-SR)/2, .10)
for x in (SL-.02, SR+.02): W.block(x, (SB-.16)/2, .07, (abs(SB)-.10)/2)
W.block(-4.1, -2.2, .12, 1.5); W.block(4.5, -2.2, .12, 1.5); W.clear(-5.2, 5.8, -5.2, -.35)
# trên gò: đá, bụi, hoa, cần vọt (gầu múc nước), hàng rào tre, nhà tranh và rơm phía sau
def tufts(l, c=('#5fa648','#c4e868')):
    for x, y, z, s in l: W.add([cap((x+dx*s,y-.02,z), (x+dx*2.3*s,y+h*s,z+.02), .022*s, .004) for dx, h in ((-.05,.15), (0,.21), (.05,.16), (.09,.11))], lambda P, n: mix(c[0], c[1], ss(P[:,1], y, y+.2*s)), 'foliage', res=.18)
r = random.Random(4); tufts([(x, mound(x, ZF), ZF-.02, r.uniform(.9,1.5)) for x in [-4.3,-3.9,-3.5,-3.15,-2.85,-1.42,-1.15,-.85,-.6,1.65,1.95,2.3,2.6,2.95,3.3,3.6,3.95,4.3,4.7]]+[(x, T, z, 1.2) for x, z in ((-3.4,-1.4),(-3.1,-2.7),(-.7,-3.0),(1.9,-2.9),(3.3,-1.6),(3.8,-2.6),(2.5,-1.2))])
petal(W, [(x, mound(x, ZF)+.15, ZF+.0) for x in (-3.7,-3.0,-1.3,1.8,2.45,3.1,3.75)], .055, '#ffd85a'); petal(W, [(x, mound(x, ZF)+.12, ZF+.01) for x in (-4.1,-3.35,-1.0,2.1,2.8,3.45,4.1)], .05, '#f8a8c0')
W.add([cap((3.35,T-.05,-1.85), (3.35,T+1.25,-1.85), .075, .06), cap((3.35,T+1.15,-1.85), (3.20,T+1.42,-1.85), .045), cap((3.35,T+1.15,-1.85), (3.52,T+1.42,-1.85), .045)], '#b08862', 'wood', res=.4); W.add([cap((4.35,T+.72,-1.85), (2.20,T+1.92,-1.85), .045, .030)], '#d8bc7c', 'wood', res=.4)
W.add([ell((4.27,T+.68,-1.85), .20,.17,.17)], stone('#d8d4c8'), 'stone', res=.4); W.add([cap((2.20,T+1.92,-1.85), (2.20,T+.62,-1.85), .012)], '#e0cc98', res=.25); W.add(lathe([(.11,0), (.16,.24), (.135,.24), (.09,.03)], (2.20,T+.30,-1.85)), lambda P, n: mix('#c49464', '#8e6656', (np.abs(P[:,1]-T-.42) < .02)*1.), res=.5); W.add(ring((2.20,T+.54,-1.85), .145,.010,axis='x',n=14,a0=0,a1=180), '#8e6656', res=.4); W.block(3.35, -1.85, .12); W.block(2.20, -1.85, .16)
bam(W, -4.4, -3.3, 1.0, 6) if 0 else None
zs_ = W.zn; W.house(-3.2, -6.3, w=3.6, d=2.8, wh=2.5, rh=4.4, axis='x', wall=('mudbrick', '#fff0d4'), roof=('thatch', '#ffffff'), corner=None, ridge='#d8b070', base='#d8ccb4'); W.window(-4.0, 1.75, -6.3, .7, .7, shutters='#4f94a4'); W.door(-2.7, -6.3, .8, 1.9, '#4a8aa0')
W.add([ell((3.0,1.5,-6.4), 1.05,1.55,1.0), cap((3.0,2.6,-6.4), (3.0,3.7,-6.4), .05)], lambda P, n: mix('#e8b858', '#fbe08c', ss(nz3(P*np.array([3,.6,3]), 3, 2)+n[:,1]*.4, -.4, .7)), 'foliage', res=.7)      # cây rơm
W.tree(-5.6, -3.4, 1.15); W.tree(6.7, -3.6, 1.05); palm(W, .9, -7.0, 1.25); palm(W, 4.7, -7.4, 1.1)
shr(W, -5.2, -.9, .45, fl='#fff0b0'); shr(W, 5.75, -.95, .5, fl='#f8c0d0'); W.rock(-4.95, -.35, .24); W.rock(5.5, -.3, .28); W.rock(2.2, -.42, .16); W.rock(-1.15, -.45, .14)
W.add([ell((x,.05+.02*(k%2),ZF+.10), .10,.07,.08) for k, x in enumerate((-1.4,-.95,-.5,1.5,1.95,2.6,3.2,3.9))], stone('#d8dcdc'), 'stone', res=.3)
for x, y, s in ((-1.05,.95,.10), (1.75,.82,.12), (2.6,1.08,.09), (3.35,.62,.13), (-3.6,.7,.12), (2.2,.38,.10), (-.62,.42,.10), (4.1,.42,.10)): W.add(ell((x,y,ZF+.01), s*1.3,s,.05), '#e6e0d4', 'stone', res=.34)      # đá trong đất
for x, y, d in ((1.62,1.30,1), (-1.2,1.32,-1), (2.95,1.32,1)): W.add([cap((x,y,ZF+.015), (x+d*.12,y-.22,ZF+.03), .016,.012), cap((x+d*.12,y-.22,ZF+.03), (x+d*.05,y-.42,ZF+.02), .012,.004), cap((x+d*.12,y-.22,ZF+.03), (x+d*.28,y-.34,ZF+.02), .010,.004)], '#a87858', res=.25)
W.sign('Giếng Làng', (-3.35, .98, -.25), .98, .32, bg='#4f94a4', post=True)
# ═════ c · gốc đa, cổng làng
W.zone('c'); bark = lambda P, n: mix(mix('#8a6c70', '#b89478', ss(np.sin(np.arctan2(P[:,2]+3.4, P[:,0])*11+P[:,1]*1.6), -.5, .8)), '#d8b894', ss(n[:,0]*-.5+n[:,2]*.5, .3, .9)*.6)
def goc_da():      # một khối liền: rễ xòe theo múi ở gốc, thân có gân dọc, thon dần
    na, ys, v, f = 60, [-.12,.02,.10,.20,.32,.46,.64,.86,1.12,1.4,1.7,2.0,2.35,2.7,3.05], [], []
    for y in ys:
        base = .43+.10*math.exp(-max(y,0)*1.5)-.012*y; k = math.exp(-max(y,0)*3.1)
        for q in range(na):
            a = q/na*2*math.pi; r = base*(1+.045*math.sin(a*8+y*.7)+.03*math.sin(a*13-y*.9+1))+k*.62*max(0.0, math.cos(a*3.5+.5*math.sin(a*2)+.4))**1.5+k*.10; v.append((12*0+.05*y/3+math.cos(a)*r, y, -3.4+math.sin(a)*r*.92))
    for h in range(len(ys)-1):
        for q in range(na): a, b = h*na+q, h*na+(q+1) % na; f.append((a, a+na, b+na, b))
    return v, f
gv, gf = goc_da()
def vo_cay(P, n):
    a = np.arctan2(P[:,2]+3.4, P[:,0]-12*(np.abs(P[:,0]).mean() > 6)); g = ss(np.sin(a*8+P[:,1]*.7), -.55, .75); c = mix('#7c6068', '#b48e74', g); c = mix(c, '#dcbc98', ss(n[:,0]*-.5+n[:,2]*.5, .35, .95)*.5*g); return mix(c, '#8fae62', ss(nz3(P, 3.2), .15, .8)*ss(-P[:,1], -.95, -.1)*.5)
W.mesh(gv, gf, vo_cay, "wood", smooth_=True)
W.add([cap((0,2.5,-3.4), (-1.5,3.6,-3.3), .28,.14), cap((0,2.6,-3.4), (1.6,3.5,-3.35), .27,.13), cap((.05,2.8,-3.45), (.3,4.2,-3.6), .26,.14)], bark, 'wood', res=.62)
W.add([cap((x,3.3,z), (x+.05,b,z), .035,.018) for x, z, b in ((-1.25,-3.1,.02), (-.95,-3.0,1.5), (1.15,-3.05,1.7), (1.50,-3.2,.02))], '#b08c74', 'wood', res=.24)
for x, y, z, s in ((-1.9,1.55,-3.6,1.15), (1.9,1.5,-3.6,1.15), (0,2.1,-4.1,1.35), (-.95,2.0,-3.2,1.0), (1.0,1.95,-3.25,1.0), (-2.8,1.15,-3.9,.95), (2.8,1.1,-3.9,.95)): W.trees.append((12+x, y, z, s))
W.clear(-1.3, 1.3, -4.4, -2.5); W.block(0, -3.4, .95)
# bàn cờ đá
QX, QZ = -1.75, -1.25; W.cyl((QX,0,QZ), .13, .42, '#cfd4d8', prof='stone'); W.cyl((QX,0,QZ), .26, .06, '#c0c8d0', prof='stone'); W.box((QX,.455,QZ), (.86,.07,.62), '#e8e4da', 'stone'); W.block(QX, QZ, .44, .32); W.clear(QX-.5, QX+.5, QZ-.4, QZ+.4); W.mark('banco', QX, .492, QZ)
W.box((QX,.493,QZ), (.66,.006,.50), '#f6dca4', 'trim')
W.mesh([(QX-.30+a*.0,.4972,QZ) for a in ()], [], '#000000') if 0 else None
for k in range(8): W.box((QX-.294+.084*k,.498,QZ), (.007,.004,.46), '#a8644c', 'trim', bake=False)
for k in range(6): W.box((QX,.498,QZ-.23+.092*k), (.595,.004,.007), '#a8644c', 'trim', bake=False)
for i, k, c in ((0,0,1),(2,0,1),(4,0,1),(6,1,1),(3,1,1),(1,4,0),(3,5,0),(5,4,0),(7,5,0),(4,3,0)): x, z = QX-.294+.084*i, QZ-.23+.092*k; W.cyl((x,.500,z), .034, .022, '#fff6e0', prof='trim', res=.4); W.cyl((x,.522,z), .023, .003, '#d8483c' if c else '#3c6a94', prof='trim', res=.4)
for x, z in ((-2.62,-1.15), (-1.72,-2.05)): W.cyl((x,0,z), .19, .32, '#d4d8d8', r2=.21, prof='stone', res=.5); W.block(x, z, .2); W.clear(x-.2,x+.2,z-.2,z+.2)
# giá gỗ đặt Cuốn Sách Cổ mở và chậu cây thành ngữ
GX, GZ = 1.05, -1.55
W.add([cap((GX+s*.50,0,GZ+.16), (GX+s*.42,1.16,GZ-.16), .035) for s in (-1,1)]+[cap((GX,0,GZ-.52), (GX,1.10,GZ-.18), .032), cap((GX-.48,.26,GZ+.10), (GX+.48,.26,GZ+.10), .024)], wood('#b8845c','#8a5c4c'), 'wood', res=.42); W.box((GX,.425,GZ+.115), (1.44,.05,.17), '#c89468'); W.box((GX,.455,GZ+.195), (1.44,.06,.03), '#b07c54')
W.box((GX,.84,GZ-.055), (1.46,.80,.04), '#c89468', 'wood', rot=(-18,0,0)); W.block(GX, GZ-.10, .72, .30); W.clear(GX-.8, GX+.8, GZ-.6, GZ+.3); W.mark('giasach', GX, .855, GZ+.0)
W.box((GX-.02,.19,GZ+.78), (1.26,.10,.30), '#d8ac7c'); [W.box((GX+s*.50-.02,.07,GZ+.78), (.10,.14,.24), DARK) for s in (-1,1)]; W.block(GX-.02, GZ+.78, .63, .15); W.clear(GX-.7,GX+.7,GZ+.6,GZ+.98); W.mark('kechu', GX-.02, .242, GZ+.78)      # ghế thấp bày thẻ chữ
W.mark('chau', 2.45, .02, -1.75); W.block(2.45, -1.75, .30); W.clear(2.1, 2.8, -2.1, -1.4)
# cổng làng
KX, KZ = 4.25, -3.4
for s in (-1, 1): W.box((KX+s*.95,1.1,KZ), (.42,2.2,.42), '#ffffff', 'architecture', 'brick'); W.box((KX+s*.95,2.24,KZ), (.56,.12,.56), '#f2e8d4', 'stone'); W.box((KX+s*.95,.12,KZ), (.54,.24,.54), '#dcd8cc', 'stone'); W.block(KX+s*.95, KZ, .28)
W.box((KX,2.46,KZ), (2.5,.36,.36), '#fbeed2', 'architecture', 'plaster'); W.sign('Làng Chữ', (KX,2.46,KZ+.215), 1.2, .28, bg='#c8584c'); W._roof(KX-1.3, KX+1.3, KZ+.42, KZ-.42, 2.66, 3.12, 'x', .22, 'curvedtile', '#e8907c', curve_=.55, ridge='#b85c50'); W.clear(KX-1.4, KX+1.4, KZ-.5, KZ+.4)
W.lantern(KX-.62, 2.08, KZ+.30); W.lantern(KX+.62, 2.08, KZ+.30)
# ao sen, đồng lúa, nhà xa, tre
W.water(-6.0, -3.6, -4.1, -2.2, y=-.10, shore=.9); W.add([ell((x,-.085,z), .24,.015,.20,(0,k*40,0)) for k, (x, z) in enumerate(((-5.4,-2.6),(-4.8,-3.1),(-4.2,-2.7),(-5.1,-3.6),(-4.4,-3.6)))], '#5cac58', 'foliage', res=.4)
for x, z in ((-5.05,-2.75), (-4.35,-3.15), (-5.5,-3.25)): W.add([cap((x,-.1,z), (x,.20,z), .012)], '#5c9c50', res=.2); W.add([ell((x+.055*math.cos(a),.25,z+.055*math.sin(a)), .042,.075,.030,(math.sin(a)*22,0,-math.cos(a)*22)) for a in np.arange(0,6.2,1.05)]+[ell((x,.26,z), .036,.07,.036)], '#f8a0bc', res=.28)
W.fence(-3.3, -1.95, -2.9, -1.95, 'bamboo') if 0 else None; bam(W, 5.9, -2.6, 1.0, 5); W.tree(-6.9, -4.3, 1.15); palm(W, 6.6, -4.6, 1.15); W.house(-3.0, -7.4, w=3.4, d=2.8, wh=2.1, rh=3.6, axis='x', wall=('plaster', '#fdf0d0'), roof=('curvedtile', '#e08c74'), corner=None, ridge='#b86454'); W.window(-3.8, 1.2, -7.4, .7, .7, shutters='#4a8aa0'); W.door(-2.4, -7.4, .8, 1.7, '#4a8aa0')
pt(W, 4.05, -.95, .2, .3, '#4a88a6', fl='#ffd85a'); shr(W, -3.35, -1.05, .42, fl='#f8c0d0'); W.rock(-3.05, -.55, .18); shr(W, 5.4, -1.0, .45, fl='#fff0b0'); W.bench(4.35, -1.55, 1.2, '#4a90b0', back=False); W.lamp(3.15, -2.75, 1.7, '#4f7a8c')
W.zone('all', 0); forest_dry(W, 1.0, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
