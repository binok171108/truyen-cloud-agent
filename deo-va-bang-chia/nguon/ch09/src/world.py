# Chương 9 · Chìa Khóa Tí Hon.  a: chân tháp đồng hồ, cửa vòm sập, thang xoắn, kệ đồng hồ con (x -12) · b: hành lang cửa số, ba tủ chổi, lối sâu hun hút, cửa mười tám (x 0) · c: phòng máy đồng hồ, bánh răng, cổng ra sân nắng (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from deco import arch, cushion, baluster, lavrow as _lav
def lavrow(W, a, b, z): _lav(W, a, b, z, step=.2)
W = World('/home/user/book/ch09', zones=dict(a=-12, b=0, c=12), theme='lavender', seed=909, path='cobble')
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, PK, WD = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#e2b886'
DA, DAT, GOL = '#efe6ee', '#d8cce0', '#e8b450'      # đá tường ngả tím nhạt, gờ đá, đồng
def pt(W, x, z, r=.2, h=.3, col='#4a88a6', fl=None, plant='#64b84a', y=None):
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.65,0), (r,h*.85), (r*1.1,h*.86), (r*1.1,h), (0,h*.92)], (x,y,z), n=14), col, res=1)
    W.add([ell((x+math.cos(a)*r*.5, y+h+r*(.55+.25*(k%2)), z+math.sin(a)*r*.5), r*.70) for k, a in enumerate((.5,2.07,3.64,5.21))], lambda P, n: mix('#3f9454', plant, ss(n[:,1], -.3, .8)), 'foliage', res=.2)
    if fl: dots(W, [(x+math.cos(a)*r*.9, y+h+r*(.95+.40*(k%2)), z+math.sin(a)*r*.75+.05) for k, a in enumerate(np.linspace(0,6.28,9)[:-1])], .042, fl)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def shr(W, x, z, s=.4, fl=None):
    y = W.h(W.x0+x, z); W.add([ell((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s) for k in range(3)], lambda P, nn: mix('#3f9454', '#a8dc62', ss(nn[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.24)
    if fl: q = [W.rs.uniform(.45,.95) for _ in range(8)]; dots(W, [(x+math.cos(math.pi*(k+.5)/8)*q[k]*s, y+(.57+.5*math.sin(math.pi*(k+.5)/8)*q[k])*s, z+.50*s-.16*s*q[k]) for k in range(8)], .046, fl)
def quad(p0, p1, y0, y1, col, prof='architecture', tex='stonewall', to=(0,0,1), **k): W.mesh([(p0[0],y0,p0[1]),(p1[0],y0,p1[1]),(p1[0],y1,p1[1]),(p0[0],y1,p0[1])], [(0,1,2,3)], col, prof, tex, flip_to=to, **k)
def gach(pts, r=.10):      # vài viên đá nổi trên tường cho đỡ phẳng: (x,y,z)
    W.add([box((x,y,z), r*(1+.35*(i%3)), r*.62, .022, .02) for i, (x,y,z) in enumerate(pts)], lambda P, n: mix('#cdbfd8', '#f8f2f4', ss(n[:,1]*.6+n[:,2]*.6+nz3(P,5)*.4, -.2, .9)), 'stone', res=.35)
def dentuong(x, y, z, c='#ffd27a'):      # đèn lồng treo tường: tay đồng, chụp kính ấm
    W.add([cap((x,y+.20,z), (x,y+.24,z+.13), .012), cap((x,y+.24,z+.13), (x,y+.17,z+.13), .007), cyl((x,y+.13,z+.13), (x,y+.18,z+.13), .075,.02, n=8), cyl((x,y-.13,z+.13), (x,y-.10,z+.13), .06, n=8)], BL, res=.3); W.add(ell((x,y+.015,z+.13), .066,.115,.066), c, res=.3); W.add(ell((x,y+.015,z+.13), .069,.118,.069), '#ffd890', 'glow', res=.3, bake=False)
def rang(x, y, z, R, c=GOL, n=12):      # bánh răng tĩnh trên tường
    W.add([extr(gear(R, R*.84, n), .045, (x,y,z))], lambda P, nn: mix('#b8843c', '#f8d488', ss(nn[:,1]*.5+nn[:,2]*.6, -.3, .9)), res=.5); W.add([cyl((x,y,z+.02), (x,y,z+.045), R*.52, n=18)], '#8c6c9c', res=.6); W.add([cyl((x,y,z+.03), (x,y,z+.075), R*.17, n=10)]+[box((x,y,z+.05), R*.56, R*.07, .012, .004, (0,0,a)) for a in (0,60,120)], '#f0c468', res=.42)
def dhcon(x, y, z, r, c):      # đồng hồ con để bàn: chân, tai chuông
    W.add([cyl((x,y+r,z-.03), (x,y+r,z+.035), r, n=12)]+[ell((x+s*r*.62,y+r*1.95,z), r*.36,r*.28,r*.3) for s in (-1,1)]+[cap((x+s*r*.5,y+.02,z), (x+s*r*.7,y,z), .010) for s in (-1,1)], c, res=.3); W.add([cyl((x,y+r,z+.03), (x,y+r,z+.042), r*.82, n=12)], CR, res=.5); W.add([box((x,y+r*1.28,z+.045), .006,r*.30,.003,.001), box((x+r*.2,y+r,z+.045), r*.22,.006,.003,.001)], '#4c4658', res=.3)
def cuasang(x, y, z, w, h, sh=None):      # cửa sổ xa, nhẹ: khung kem, kính vàng ấm
    W.box((x,y,z+.03), (w+.14,h+.14,.05), CR, 'trim'); W.box((x,y,z+.055), (w,h,.02), '#ffe2a0', 'trim'); W.box((x,y,z+.068), (w,h,.006), '#ffe6a8', 'glow', bake=False); W.box((x,y,z+.075), (.04,h,.02), CR, 'trim')
    if sh: [W.box((x+s*(w/2+.20),y,z+.05), (.22,h+.06,.04), sh, 'trim') for s in (-1,1)]
def thapxa(x, z, s=1.0, mai='#6a86c0', cao=5.2):      # thân tháp đồng hồ phía sau: tròn, cao, mặt đồng hồ sáng, mái chóp
    W.cyl((x,0,z), 1.35*s, cao, DA, r2=1.12*s, prof='architecture', tex='stonewall', res=.9); W.cyl((x,cao-.12,z), 1.42*s, .22, CR, prof='trim', res=.9); W.cyl((x,cao+.1,z), 1.5*s, 1.75*s, mai, r2=.03, prof='roof', tex='slate', res=.9); W.ball((x,cao+.15+1.75*s,z), .10*s, YE, res=.5)
    fz = z+1.17*s; W.add([cyl((x,cao-1.15,fz-.18), (x,cao-1.15,fz+.02), .74*s, n=28)], BL, 'trim', res=.8); W.add([cyl((x,cao-1.15,fz), (x,cao-1.15,fz+.05), .64*s, n=28)], '#fff4d8', 'trim', res=.8); W.add([cyl((x,cao-1.15,fz+.045), (x,cao-1.15,fz+.056), .635*s, n=28)], '#ffe6a8', 'glow', res=.8, bake=False)
    W.add([box((x+.53*s*math.sin(a),cao-1.15+.53*s*math.cos(a),fz+.07), .022*s,.055*s,.01,.004,(0,0,-math.degrees(a))) for a in np.linspace(0, 6.283, 13)[:-1]]+[box((x,cao-1.15+.20*s,fz+.08), .024*s,.22*s,.01,.004), box((x-.14*s,cao-1.15,fz+.08), .16*s,.026*s,.01,.004)], '#4c5c88', res=.35)
    for yy, xx in ((cao*.45,-.45), (cao*.28,.5)): cuasang(x+xx*s, yy, z+1.20*s-.02, .38, .55)
def nhakho(x, z, w, wh, rh, wall, roof, sh): W.house(x, z, w=w, d=2.2, wh=wh, rh=rh, axis='x', wall=('plaster', wall), roof=('tiles', roof)); cuasang(x-w*.26, wh*.56, z, .6, .7, sh); cuasang(x+w*.26, wh*.56, z, .6, .7, sh)

# ═════ a · chân tháp
W.zone('a')
W.paving(-5.2, 5.2, -3.0, -.05, 'paving', '#f6ecee'); W.add([box((x,.022,-.05), .30,.022,.05,.012) for x in np.arange(-4.9, 5.2, .62)], DAT, 'stone', res=.35)
W.add([box((1.15*math.cos(a),.020,-1.25+.78*math.sin(a)), .17,.008,.05,.004,(0,-math.degrees(math.atan2(.78*math.cos(a),-1.15*math.sin(a))),0)) for a in np.linspace(0, 6.283, 25)[:-1]], '#8cb4c4', 'stone', res=.3); W.add([extr(star(.62,.26,8), .012, (0,.020,-1.25), (-90,0,0))], '#f2c878', 'stone', res=.4); W.add([extr(star(.36,.16,8,112), .012, (0,.028,-1.25), (-90,0,0))], '#f0907c', 'stone', res=.4)
HA = 2.15; quad((-3.3,-2.95), (3.3,-2.95), 0, HA, DA)
for s in (-1,1):
    quad((s*3.3,-2.95), (s*5.25,-1.55), 0, HA, DA, to=(-s*.6,0,.8)); W.block(s*4.0, -2.45, .35, .25); W.block(s*4.7, -1.95, .35, .25)
    a = math.degrees(math.atan2(1.4, 1.95)); W.box((s*4.28,HA+.05,-2.25), (2.5,.16,.30), CR, 'trim', rot=(0,-s*a,0))
    for x, z in ((3.3,-2.92), (5.25,-1.55)): W.cyl((s*x,0,z), .15, HA+.10, CR, r2=.13, prof='trim', res=.6); W.cyl((s*x,0,z), .21, .16, DAT, prof='trim', res=.5); W.ball((s*x,HA+.26,z), .15, '#8cbcc4', res=.55); W.block(s*x, z, .16)
W.box((0,HA+.05,-2.98), (6.7,.16,.30), CR, 'trim'); W.block(0, -2.98, 3.3, .08)
for k, x in enumerate(np.linspace(-2.95, 2.95, 9)): W.box((x,HA+.25,-3.0), (.36,.26,.20), DA, 'stone')      # răng tường thành
gach([(-3.0,1.95,-2.93),(-2.85,.95,-2.93),(.35,2.0,-2.93),(.62,.62,-2.93),(2.9,1.9,-2.93),(3.05,.75,-2.93),(-.25,1.7,-2.93),(1.75,.42,-2.93)])
# cửa vòm lớn đã sập: khung đá, đỉnh vòm có mặt đồng hồ con
GX = -1.45
for s in (-1,1): W.box((GX+s*1.02,1.0,-2.86), (.26,2.0,.22), '#d8cce0', 'stone')
W.add([ell((GX+1.02*math.cos(a), 2.0+.42*math.sin(a), -2.86), .16,.13,.12, (0,0,math.degrees(a)-90)) for a in np.linspace(.12, math.pi-.12, 9)], lambda P, n: mix('#b8a8c8', '#f4ecf2', ss(n[:,1]*.6+n[:,2]*.5, -.3, .9)), 'stone', res=.4)
W.add([cyl((GX,2.0,-2.92), (GX,2.0,-2.90), .96, n=24)], '#6c5c94', res=.6); clockL(W, GX, 2.20, -2.84, .17, '#f0b860'); W.rug(GX, -2.05, 1.7, .7, '#f0a08c', '#fff6e6', '#6cb4c0', y=.016)
# bảng chỉ đường: hai tấm gỗ trên cột, tấm tròn mang số 9 là đồ rời (props: so9)
SX = 1.62; W.cyl((SX,0,-1.98), .045, 1.72, '#8e6656', prof='wood', res=.45); W.ball((SX,1.76,-1.98), .07, YE, res=.4); W.block(SX, -1.98, .09); W.sign('Cửa thật', (SX, 1.50, -1.90), .92, .24, bg='#3f8fa8'); W.sign('số chia hết cho', (SX, 1.19, -1.90), 1.18, .24, bg='#c49464'); W.box((SX+.42,1.13,-1.95), (1.14,.05,.05), '#8e6656', 'wood')
# thang xoắn men tường bên phải
for k in range(9):
    t = k/8; x, z = 2.55+1.95*t, -2.72+.92*max(0, t-.32)/.68; W.box((x,.11+.215*k,z+.02), (.36,.10,.52), WD, 'wood', rot=(0,-34*max(0, t-.25)/.75,0)); W.box((x,(.06+.215*k)/2,z-.10), (.28,.06+.215*k,.24), DAT, 'stone', rot=(0,-34*max(0, t-.25)/.75,0))
    W.cyl((x,.16+.215*k,z+.25), .012, .42, BL, res=.3)
W.add(tube([(2.55+1.95*t, .60+1.72*t, -2.45+.92*max(0,t-.32)/.68) for t in np.linspace(0,1,9)], .024), YE, res=.4); W.block(3.4, -2.6, .95, .30)
# kệ đồng hồ con, bánh răng treo, đồ dưới chân tường bên trái
W.box((.35,1.22,-2.80), (1.15,.05,.26), WD, 'wood'); W.add([box((.35+s*.42,1.13,-2.86), .02,.07,.08,.01) for s in (-1,1)], '#8e6656', 'wood', res=.4)
for i, (x, r, c) in enumerate(((-.05,.115,'#f0826c'),(.26,.085,'#5aa4b8'),(.52,.10,'#f2b84c'),(.80,.075,'#a98ad6'))): dhcon(x, 1.25, -2.76, r, c)
rang(-3.05, 1.50, -2.90, .26); rang(-2.72, 1.86, -2.90, .17, n=9); rang(1.45, 1.98, -2.90, .20, n=10)
dentuong(-2.78, 1.05, -2.93); dentuong(.02, 1.62, -2.93); dentuong(2.25, 1.62, -2.93); dentuong(-4.55, 1.45, -2.02); dentuong(4.62, 1.92, -1.98)
W.add(cyl((-3.75,.012,-2.08), (-3.75,.56,-2.08), .235, n=16), lambda P, n: mix('#b88a5e', '#d8b080', ss(np.sin(np.arctan2(P[:,2]+2.08,P[:,0]+3.75)*12), -.2, .4)), 'wood', res=.8); W.add([ring((-3.75,y,-2.08), .238,.014,'y',14) for y in (.14,.44)], GOL, res=.35); W.block(-3.75, -2.08, .25); W.crate(-3.18, -2.45, .40); W.crate(-3.15, -2.45, .26, y=.40); W.bench(-4.35, -1.35, 1.0, '#5aa4b8'); wbasket(W, -3.35, -1.75, .17, .20, '#d8a868', fill='#f6c05c'); W.block(-3.35, -1.75, .18)
W.table(.35, -2.30, .95, .42, .46, col=WD); W.teaset(.30, .47, -2.30, '#f0826c', .9); W.stack = None; W.books(.62, .47, -2.32, n=3, lying=True)
pt(W, -2.70, -2.42, .17, .28, '#4a88a6', fl='#ffd85a'); pt(W, 2.05, -2.45, .16, .26, '#f0a878', fl='#f29eb6'); pt(W, -5.05, -.70, .19, .30, '#f0a878', fl='#c0a0e4'); pt(W, 5.0, -.75, .19, .30, '#4a88a6', fl='#c0a0e4')
thapxa(1.7, -5.6, 1.15, '#7a90c8', 4.7); nhakho(-4.6, -5.8, 3.4, 2.2, 3.5, '#f6e6da', '#e08a7c', '#458a88'); nhakho(6.6, -5.2, 2.8, 2.0, 3.2, '#e2ecec', '#7ea4c4', '#e0895c')
lavrow(W, -7.4, -5.7, -1.1); lavrow(W, 5.7, 7.2, -1.3); shr(W, -6.3, -2.6, .5, fl='#f8c0d0'); shr(W, 6.4, -2.7, .5, fl='#fff0b0'); W.tree(-7.4, -4.0, 1.1); W.tree(-1.6, -7.4, 1.2); W.lamp(5.9, -.75, 1.9, '#4f7a8c')
# ═════ b · hành lang cửa số
W.zone('b')
ZT, HB = -1.70, 2.20; TU, OP = '#f1e7f0', '#8cb8c6'      # tường, ốp chân tường
CUA = [(-4.10,.80,1.50), (-2.95,.80,1.50), (-1.80,.80,1.50), (-.35,1.24,1.80), (2.85,1.50,1.92)]      # tâm, rộng, cao; cửa thứ tư là lối sâu
W.paving(-6.2, 6.2, -1.70, -.02, 'floortile', '#f4e8ec'); W.add([box((x,.022,-.03), .30,.022,.05,.012) for x in np.arange(-5.9, 6.2, .62)], DAT, 'stone', res=.35)
x0 = -6.2
for cx, w, h in CUA+[(6.2,0,0)]:
    x1 = cx-w/2; xm = (x0+x1)/2; ww = x1-x0
    if ww > .02: quad((x0,ZT), (x1,ZT), 0, HB, TU, tex='plaster'); W.box((xm,.27,ZT+.02), (ww,.54,.04), OP, 'wood', 'clapboard'); W.box((xm,.56,ZT+.03), (ww,.05,.07), CR, 'trim'); W.block(xm, ZT-.02, ww/2, .07)
    if w:
        quad((cx-w/2,ZT), (cx+w/2,ZT), h, HB, TU, tex='plaster')
        for s in (-1,1): W.box((cx+s*(w/2+.035),h/2,ZT+.03), (.09,h,.12), CR, 'trim')
        W.box((cx,h+.05,ZT+.04), (w+.24,.12,.15), CR, 'trim')
    x0 = cx+w/2
W.box((0,HB+.05,ZT-.02), (12.5,.16,.26), CR, 'trim'); W.add([ell((x,HB+.20,ZT-.02), .075,.10,.075) for x in np.arange(-6.0, 6.2, 1.0)], '#8cbcc4', 'trim', res=.4)
for s in (-1,1): W.box((s*6.2,1.1,ZT), (.24,2.3,.26), CR, 'trim'); W.ball((s*6.2,2.42,ZT), .15, YE, res=.5); W.block(s*6.2, ZT, .14)
W.block(-2.95, ZT-.45, 1.6, .5); W.block(-.35, ZT-.3, .62, .2)
# ba cái tủ chổi giống hệt nhau
for cx, w, h in CUA[:3]:
    c0, c1 = '#645a98', '#50487e'; zb = ZT-.95
    quad((cx-w/2-.08,zb), (cx+w/2+.08,zb), 0, 1.62, c0, 'architecture', 'plaster'); quad((cx-w/2-.08,zb), (cx-w/2-.08,ZT-.01), 0, 1.62, c1, 'architecture', 'plaster', to=(1,0,0)); quad((cx+w/2+.08,zb), (cx+w/2+.08,ZT-.01), 0, 1.62, c1, 'architecture', 'plaster', to=(-1,0,0))
    W.mesh([(cx-.5,.012,ZT),(cx+.5,.012,ZT),(cx+.5,.012,zb),(cx-.5,.012,zb)], [(0,1,2,3)], '#8c7cb4', 'wood', 'deck', flip_to=(0,1,0)); W.box((cx,1.62,(zb+ZT)/2), (w+.2,.05,.95), '#50487e', 'prop')
    W.box((cx,1.12,zb+.12), (w+.1,.035,.22), '#a88468', 'wood'); W.add([ell((cx-.18,1.20,zb+.13), .065,.055,.06), cap((cx-.12,1.20,zb+.13), (cx-.06,1.235,zb+.13), .011), ell((cx-.18,1.262,zb+.13), .018)], '#f0a08c', res=.42); W.add([cyl((cx+.04,1.14,zb+.14), (cx+.04,1.19,zb+.14), .026,.036, n=10), cyl((cx+.16,1.14,zb+.14), (cx+.16,1.19,zb+.14), .026,.036, n=10)], '#8cc8d0', res=.42)      # ấm trà của chổi
    W.add([cyl((cx+.24,.012,zb+.30), (cx+.24,.24,zb+.30), .10,.135, n=12)], '#e8806c', res=.6); W.add([cyl((cx+.24,.225,zb+.30), (cx+.24,.245,zb+.30), .118, n=12)], '#8bcfec', res=.6); W.add([cap((cx-.27,.05,zb+.12), (cx-.33,1.0,zb+.06), .016)], '#c49464', 'wood', res=.4); W.add([ell((cx-.27+.03*k,.07,zb+.14), .035,.08,.04) for k in (-1,0,1)], '#e8dcf0', res=.3)
# lối sâu hun hút: hai dãy cửa nhỏ dần, đèn nhỏ dần
AX = -.35; za, zb = ZT, -7.2
def loi(t, s): k = 1-(1-t)**1.6; return (AX+s*(.62-.40*k), za+(zb-za)*k), .012+.30*k, 1.80-.62*k, 1-.62*k
for i in range(6):
    A_, B_ = [loi(j/6, 0) for j in (i, i+1)]; c = '#e6d8ec' if i % 2 else '#f2e8f2'
    for s in (-1,1):
        (p0, y0, h0, _), (p1, y1, h1, _) = loi(i/6, s), loi((i+1)/6, s); W.mesh([(p0[0],y0-.02,p0[1]),(p1[0],y1-.02,p1[1]),(p1[0],h1,p1[1]),(p0[0],h0,p0[1])], [(0,1,2,3)], c, 'architecture', 'plaster', flip_to=(-s,0,0), bake=False)
        g = lambda t, y: (lambda q: (q[0][0]-s*.012, q[1]+(q[2]-q[1])*y, q[0][1]))(loi(t, s)); u0, u1 = (i+.20)/6, (i+.80)/6; W.mesh([g(u0,0), g(u1,0), g(u1,.70), g(u0,.70)], [(0,1,2,3)], ('#f0a08c','#8cc4c8','#f6cc80','#b8a4dc')[(i*2+(s > 0)) % 4], 'trim', flip_to=(-s,0,0), bake=False)
        m = g((i+.5)/6, .86); W.add(ell((m[0]-s*.03,m[1],m[2]), .045*loi(i/6,s)[3]), '#ffd890', 'glow', res=.4, bake=False); W.add(ell((m[0]-s*.028,m[1],m[2]), .043*loi(i/6,s)[3]), '#ffe0a0', res=.4)
    l0, l1, r0, r1 = loi(i/6,-1), loi((i+1)/6,-1), loi(i/6,1), loi((i+1)/6,1); W.mesh([(l0[0][0],l0[1],l0[0][1]),(r0[0][0],r0[1],r0[0][1]),(r1[0][0],r1[1],r1[0][1]),(l1[0][0],l1[1],l1[0][1])], [(0,1,2,3)], '#f4d8c8' if i % 2 else '#f8ecdc', 'stone', flip_to=(0,1,0), bake=False)
    W.mesh([(l0[0][0],l0[2],l0[0][1]),(r0[0][0],r0[2],r0[0][1]),(r1[0][0],r1[2],r1[0][1]),(l1[0][0],l1[2],l1[0][1])], [(0,1,2,3)], '#c8b8dc' if i % 2 else '#d8cce6', 'trim', flip_to=(0,-1,0), bake=False)
e = loi(1, 0); W.box((AX,(e[1]+e[2])/2,e[0][1]-.03), (.5,e[2]-e[1]+.1,.05), '#f6ecf0', 'trim'); W.box((AX,e[1]+.30,e[0][1]+.01), (.24,.60,.03), '#f0826c', 'trim'); W.ball((AX+.07,e[1]+.28,e[0][1]+.04), .018, YE, res=.4)
# hốc sau cửa mười tám: bức vách có cái cửa tí hon, sau nó là hang nhỏ
TX, TZ = 2.85, ZT-.34; tw, th = .40, .44
for x, w in ((TX-(1.6+tw)/4-.0,(1.6-tw)/2), (TX+(1.6+tw)/4,(1.6-tw)/2)): W.box((x,.98,TZ-.04), (w,1.96,.08), '#f8e8d4', 'architecture', 'plaster')
W.box((TX,(th+1.96)/2,TZ-.04), (tw,1.96-th,.08), '#f8e8d4', 'architecture', 'plaster')
for s in (-1,1): quad((TX+s*.79,ZT), (TX+s*.79,TZ), 0, 1.96, '#d8cce0', 'architecture', 'plaster', to=(-s,0,0)); W.box((TX+s*(tw/2+.03),th/2,TZ+.02), (.06,th+.02,.06), '#f0b860', 'trim'); quad((TX+s*tw/2,TZ), (TX+s*tw/2,TZ-.75), 0, th, '#7468a4', 'architecture', 'plaster', to=(-s,0,0))
W.box((TX,th+.04,TZ+.02), (tw+.20,.07,.07), '#f0b860', 'trim'); quad((TX-tw/2,TZ-.75), (TX+tw/2,TZ-.75), 0, th, '#645a98', 'architecture', 'plaster'); W.mesh([(TX-.8,.014,ZT),(TX+.8,.014,ZT),(TX+.8,.014,TZ-.75),(TX-.8,.014,TZ-.75)], [(0,1,2,3)], '#f0d8c0', 'wood', 'deck', flip_to=(0,1,0)); W.block(TX, TZ-.5, .8, .5)
W.add([ell((TX+.29*math.cos(a), th+.12+.17*math.sin(a), TZ+.01), .030) for a in np.linspace(.15, math.pi-.15, 7)], '#ffd27a', res=.42); W.add([extr(star(.075,.034,5), .02, (TX,th+.42,TZ+.015))], YE, res=.42); W.picture(TX-.50, 1.02, TZ+.02, .36, .30, 'star', '#f0a08c'); W.picture(TX+.50, 1.02, TZ+.02, .36, .30, 'boat', '#8cc8c4'); W.add([box((TX-.62+.155*k,.10,TZ+.005), .055,.055,.006,.004) for k in range(9) if abs(-.62+.155*k) > .30], '#f0a08c', res=.35)
# đồ trên tường và dọc hành lang
for x in (-5.05, -3.525, -2.375, .72, 1.62, 4.55): dentuong(x, 1.62, ZT)
W.door(5.35, ZT, .74, 1.45, '#f0a08c'); W.sign('14', (5.35, 1.22, ZT+.13), .26, .19, bg='#fff4dc', fg='#3c5a86'); W.door(-5.62, ZT, .74, 1.45, '#8cc0b4'); W.sign('50', (-5.62, 1.22, ZT+.13), .26, .19, bg='#fff4dc', fg='#3c5a86')
W.picture(1.16, 1.32, ZT+.02, .42, .34, 'hill', '#f2b84c'); clockL(W, 4.05, 1.68, ZT+.02, .15, '#f0826c')
W.box((0,.018,-1.02), (11.6,.012,.74), '#fff2dc', 'prop'); W.box((0,.021,-1.02), (11.6,.012,.62), '#7cb0bc', 'prop'); W.add([extr([(-.10,0),(0,.13),(.10,0),(0,-.13)], .006, (x,.029,-1.02), (-90,0,0)) for x in np.arange(-5.4, 5.6, .54)], '#f6d08c', res=.35)      # thảm dài
W.add(lathe([(.09,0),(.12,.10),(.07,.30),(.10,.34),(0,.33)], (1.18,.012,-1.50), n=14), '#5a9cb4', res=.6); W.add([ell((1.18+.07*math.cos(a),.44+.07*(k%2),-1.50+.05*math.sin(a)), .06) for k, a in enumerate((0,1.3,2.6,3.9,5.2))], '#c0a0e4', res=.24); W.block(1.18, -1.50, .13)
pt(W, 4.05, -1.45, .14, .24, '#f0a878', fl='#f29eb6'); pt(W, -4.86, -1.46, .14, .24, '#4a88a6', fl='#ffd85a'); W.block(5.35, -1.55, .1, .05)
# phía sau hành lang: thân tháp có mặt đồng hồ, mái nhà, cây
thapxa(-3.3, -9.2, 1.35, '#7a90c8', 5.6); nhakho(2.6, -9.0, 3.6, 2.6, 4.2, '#f8e2d8', '#e08a7c', '#458a88'); nhakho(6.6, -6.6, 2.8, 2.2, 3.5, '#e2ecec', '#7ea4c4', '#e0895c'); nhakho(-7.6, -6.2, 2.8, 2.2, 3.4, '#fbeed6', '#c08ab0', '#4a88a6'); W.tree(-5.6, -5.2, 1.2); W.tree(4.4, -5.6, 1.25); W.tree(.9, -9.6, 1.3)
# ═════ c · phòng máy đồng hồ và cổng ra sân
W.zone('c')
ZC, HC = -2.45, 2.14; CX, CW, CH = 2.55, 2.10, 2.02      # cổng: tâm, rộng, cao
W.paving(-5.2, 5.0, -2.45, -.04, 'paving', '#f8ece0'); W.add([box((x,.022,-.04), .30,.022,.05,.012) for x in np.arange(-4.9, 5.0, .62)], '#e4ccc0', 'stone', res=.35)
for a, b in ((-5.2,CX-CW/2), (CX+CW/2,4.95)): quad((a,ZC), (b,ZC), 0, HC, '#f6e8e2'); W.block((a+b)/2, ZC, (b-a)/2, .08); W.box(((a+b)/2,HC+.05,ZC-.02), (b-a+.1,.16,.28), CR, 'trim'); W.box(((a+b)/2,.10,ZC+.04), (b-a,.20,.08), '#d8cce0', 'stone')
for a, b in ((-5.2,CX-CW/2), (CX+CW/2,4.95)): quad((b,ZC-.14), (a,ZC-.14), 0, HC, '#f6e8e2', to=(0,0,-1))
for s in (-1,1): W.box((CX+s*(CW/2+.11),1.10,ZC), (.26,2.2,.34), '#d8cce0', 'stone')
W.add([ell((CX+1.16*math.cos(a), 2.12+.52*math.sin(a), ZC), .19,.14,.17, (0,0,math.degrees(a)-90)) for a in np.linspace(.05, math.pi-.05, 11)], lambda P, n: mix('#b8a8c8', '#f8f0f2', ss(n[:,1]*.6+n[:,2]*.5, -.3, .9)), 'stone', res=.4); W.add([extr(star(.16,.075,5), .05, (CX,2.86,ZC+.05))], YE, res=.42)
quad((-5.2,ZC), (-5.2,-1.2), 0, HC, '#f0e0e0', to=(1,0,0)); W.box((-5.24,HC/2,-1.2), (.18,HC,.14), CR, 'trim'); W.block(-5.2, -1.85, .08, .65); W.cyl((4.95,0,ZC), .15, HC+.10, CR, r2=.13, prof='trim', res=.6); W.ball((4.95,HC+.26,ZC), .15, '#8cbcc4', res=.55)
gach([(-4.7,1.95,ZC+.02),(-2.55,2.02,ZC+.02),(.95,2.02,ZC+.02),(1.10,.62,ZC+.02),(-4.85,.72,ZC+.02),(4.25,1.7,ZC+.02),(4.45,.8,ZC+.02),(-2.35,.55,ZC+.02)])
# bàn thợ đồng hồ, kệ, bánh răng tĩnh (bánh răng quay là props: rang1..rang3)
W.table(-3.85, -1.95, 1.35, .55, .50, col=WD); dhcon(-4.25, .51, -1.98, .10, '#f0826c'); dhcon(-3.55, .51, -2.0, .08, '#5aa4b8'); W.add([cyl((-3.90,.515,-1.85), (-3.90,.535,-1.85), .085, n=12), cyl((-3.72,.515,-1.80), (-3.72,.53,-1.80), .05, n=10)], GOL, res=.5); W.add([cap((-4.08,.53,-1.78), (-3.98,.53,-1.70), .012), ell((-3.42,.545,-1.82), .05,.035,.05), cap((-3.42,.56,-1.82), (-3.33,.62,-1.80), .010)], '#e87c6c', res=.4)
W.box((-3.85,1.22,ZC+.14), (1.30,.05,.24), WD, 'wood')
for i, (x, r, c) in enumerate(((-4.32,.09,'#a98ad6'),(-4.05,.115,'#f2b84c'),(-3.75,.085,'#458a88'),(-3.48,.10,'#f29eb6'))): dhcon(x, 1.245, ZC+.17, r, c)
rang(-4.55, 1.90, ZC+.03, .20, n=10); rang(.98, 1.18, ZC+.03, .20, n=10); rang(-.12, 1.98, ZC+.03, .17, n=9)
for x in (-2.72, .62): dentuong(x, 1.55, ZC)
dentuong(4.18, 1.45, ZC); stool(W, -3.0, -1.72, c='#5aa4b8'); W.crate(4.45, -1.95, .36); W.crate(1.02, -2.12, .32); pt(W, 4.05, -1.35, .17, .28, '#4a88a6', fl='#f29eb6'); pt(W, -4.75, -1.05, .18, .3, '#f0a878', fl='#c0a0e4')
W.rug(-.15, -1.20, 2.3, .95, '#f0a08c', '#fff6e6', '#6cb4c0', y=.016)
# sân ngoài cổng: lối đá, luống oải hương, hàng rào, cây, nhà xa
W.paving(CX-.95, CX+.95, -7.4, ZC-.02, 'cobble', '#fff0d8'); W.clear(CX-1.0, CX+1.0, -7.6, ZC); lavrow(W, CX-2.2, CX-1.1, -4.4); lavrow(W, CX+1.1, CX+2.4, -4.4); lavrow(W, CX-2.6, CX-1.1, -5.6); lavrow(W, CX+1.1, CX+2.6, -5.6); W.fence(CX-3.2, -6.6, CX-1.0, -6.6); W.fence(CX+1.0, -6.6, CX+3.2, -6.6); shr(W, CX-1.35, -3.35, .36, fl='#f8c0d0'); shr(W, CX+1.40, -3.35, .36, fl='#fff0b0'); W.tree(CX+2.0, -7.6, 1.15); W.tree(CX-2.2, -8.0, 1.1)
nhakho(CX+.2, -13.5, 3.4, 2.1, 3.4, '#fff0d6', '#e47e68', '#458a88'); thapxa(-2.6, -6.2, 1.15, '#7a90c8', 4.7); shr(W, 5.9, -2.2, .5, fl='#f8c0d0'); lavrow(W, 5.6, 7.2, -1.2); W.tree(7.2, -3.8, 1.1); W.tree(-6.6, -4.0, 1.15); W.lamp(5.7, -1.0, 1.9, '#4f7a8c'); shr(W, -6.2, -1.9, .48, fl='#fff0b0')
W.zone('all', 0); forest_dry(W, .62, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
