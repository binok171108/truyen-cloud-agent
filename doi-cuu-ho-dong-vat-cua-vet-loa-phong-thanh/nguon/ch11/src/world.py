import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
# biển sâu ngoài khơi: không đáy, không cây cỏ. Ở khu b và c, "đất" tụt xuống sáu mươi mét dưới sàn treo, nên không thấy đáy
def san_bien(x, z, y): return -60.0
W = World('/home/user/book/ch11', zones=dict(a=-12.5, b=0, c=12.5), theme='reef', seed=11, path='board', ground=san_bien, theme_over=dict(density=0, flowers={}, hill=0, ground=['#235a94', '#2f6ca6', '#1c4a80'], far=['#235a94', '#2f6ca6'], beach=1, waterCol=['#2f86bc', '#4aa4d0', '#22699f', '#a4dcee'])); W_init(W)
CR, BL, TE, RE, YE, OR, TR = '#fffaf0', '#3c80a6', '#458a88', '#e8604c', '#ffc84a', '#f08a4c', '#fdfcf6'
WY = -.62
# mặt biển: một tấm cho cả thế giới
W.zone('all', 0); W.water(-85, 62, -49, 13, y=WY, shore=.1)
WT, W.waters = W.waters, []; J0 = W._json   # nền đáy vẫn sâu sáu mươi mét và giữ màu xanh; mặt nước chỉ ghi vào world.json, chapter-script.js hạ nó xuống khi máy quay lặn sang khu b
def ghi(lm): W.waters = WT; J0(lm)
W._json = ghi
def noi(x, y, z, r=.10, c=YE): W.add([ell((x, y, z), r, r*.86, r)], c, 'trim', res=.4)
def lancan(x0, x1, z, y=.03, h=.62):   # lan can tàu trắng, hai thanh ngang
    n = max(2, int(round((x1-x0)/.72))+1); [W.add([cyl((x, y, z), (x, y+h, z), .022, n=6)], TR, 'trim', res=.35) for x in np.linspace(x0, x1, n)]; [W.add([cyl((x0-.03, y+q*h, z), (x1+.03, y+q*h, z), .020 if q < 1 else .030, n=6)], TR if q < 1 else '#c8925c', 'trim', res=.4) for q in (.5, 1)]
# ── a · boong tàu nghiên cứu giữa biển
W.zone('a'); DY = .03
W.mesh([(-6.9, DY, 1.42), (6.15, DY, 1.42), (6.15, DY, -3.15), (-6.9, DY, -3.15), (-9.6, DY, -.9)], [(0, 1, 2, 3, 4)], '#c6dcea', 'wood', 'deck', uvs=[(x/1.8, z/1.8) for x, z in ((-6.9, -1.42), (6.15, -1.42), (6.15, 3.15), (-6.9, 3.15), (-9.6, .9))], flip_to=(0, 1, 0)); W.deck(-9.6, 6.15, -3.15, 1.42, DY)
W.box((-.37, -.20, 1.45), (13.1, .44, .08), TR, 'trim'); W.box((-.37, -.02, 1.48), (13.1, .09, .06), BL, 'trim'); W.box((-.37, -.02, -3.18), (13.1, .12, .08), BL, 'trim')
lancan(-6.7, .10, -3.06)
xetin(W, -4.45, -1.55, y=DY)
XR = 1.95; W.room(XR, -1.55, w=3.0, d=1.55, h=1.98, wall=('clapboard', '#e4f2f6'), floor=('deck', '#c6dcea'), roof=('planks', '#8cc4d8'), rtype='flat', back_window=[(-.55, 1.32, 1.0, .62), (.72, 1.32, .8, .62)], side=.5, posts=TR, beam=BL, fy=.06); ZB = -3.10+.04
W.sign('Tàu Sóng Xanh', (XR-.30, 3.24, -1.90), 1.80, .38, bg=BL, edge='#28597a')
# buồng lái trên nóc, ra-đa, ống khói
W.box((XR-.30, 2.52, -2.42), (1.55, .80, .95), TR, 'trim'); W.box((XR-.30, 2.60, -1.935), (1.36, .38, .03), '#8cd0ec', 'trim'); [W.box((XR-.30+q*.34, 2.60, -1.92), (.045, .38, .03), TR, 'trim') for q in (-1, 0, 1)]; W.box((XR-.30, 2.97, -2.40), (1.80, .10, 1.15), BL, 'trim')
W.cyl((XR-.55, 3.0, -2.5), .035, .80, TR, prof='trim', res=.35); W.box((XR-.55, 3.80, -2.44), (.62, .08, .07), CR, 'trim'); W.ball((XR-.10, 3.18, -2.35), .17, CR, prof='trim', res=.5)
W.cyl((XR+1.02, 2.05, -2.5), .27, .85, RE, prof='trim', res=.7); W.cyl((XR+1.02, 2.55, -2.5), .278, .16, CR, prof='trim', res=.7); W.cyl((XR+1.02, 2.90, -2.5), .285, .08, '#4a5a7c', prof='trim', res=.7)
W.table(XR-.45, -2.55, 1.35, .52, .55, id='ban', col='#8cc0d0', leg=BL, y=.07); openbook(W, XR-.70, .63, -2.50, .9)
W.add([box((XR-.05, .80, -2.62), .19, .14, .02, .02), box((XR-.05, .645, -2.56), .10, .015, .06, .01)], '#4a5a7c', 'trim', res=.45); W.add([box((XR-.05, .80, -2.597), .165, .115, .006, .01)], '#8ce0e8', 'trim', res=.4); W.add(rods([(XR-.20+.03*k, .80+(.07 if k in (3, 7) else -.04 if k in (4, 8) else 0), -2.587) for k in range(11)], .006, m=3), '#e8604c', res=.3)
W.wallshelf(XR+.72, .92, ZB, .8, 'jars'); W.picture(XR+.10, 1.38, ZB, .30, .36, 'hill') if 0 else None; W.hanglamp(XR, 1.92, -2.3, '#ffc84a'); W.chair(XR+.55, -2.45, -25, col='#5a9cb4')
lifering(W, XR-1.62, 1.22, -1.45, .21); lifering(W, -2.55, .40, -3.0, .17, BL); W.crate(XR+1.15, -2.5, .36, col='#d8ac74', y=.07); W.barrel(XR+1.95, -2.5, .22, .55, col='#5a9cc0', y=DY)
W.mark('gia', 4.45, DY+.012, -.62); W.clear(3.8, 5.0, -1.2, -.1)
# máy nghe biển treo trên cần cẩu nhỏ, phao cờ đỏ vàng
W.cyl((5.70, DY, -1.95), .07, 1.95, OR, prof='trim', res=.5); W.add([cap((5.70, 1.95, -1.95), (4.70, 2.42, -2.9), .05), cap((5.70, 1.2, -1.95), (5.18, 2.17, -2.42), .025)], OR, 'trim', res=.45); W.add([rod((4.70, 2.40, -2.9), (4.70, 1.35, -2.9), .010)], '#4a5a7c', res=.3); W.add([cap((4.70, 1.32, -2.9), (4.70, 1.00, -2.9), .075)], YE, 'trim', res=.55); W.block(5.70, -1.95, .14)
def phaoco(x, z, c, s=1.0, y=WY): W.add([cyl((x, y-.05, z), (x, y+.24*s, z), .22*s, .16*s, n=14)], c, 'trim', res=.6); W.cyl((x, y+.2*s, z), .018*s, 1.05*s, TR, prof='trim', res=.3); W.add([extr([(0, 0), (.36*s, -.10*s), (0, -.21*s)], .014, (x+.02, y+1.24*s, z))], c, res=.4)
W.zn = 'xa'; phaoco(-5.7, -7.2, RE); phaoco(1.4, -6.2, YE, .85); phaoco(3.2, -15.5, OR, 1.2); W.zn = 'a'
for x, z, c in ((-6.1, -2.55, '#5a9cc0'), (-5.75, -2.72, YE), (-6.35, -2.8, OR)): W.barrel(x, z, .17, .42, col=c, y=DY)
W.add(rods([(-2.72+.17*math.cos(a)*(1-.012*a), DY+.03+.006*a, -2.62+.15*math.sin(a)*(1-.012*a)) for a in np.arange(0, 21, .6)], .022, m=4), '#e0b46c', res=.3)      # cuộn dây thừng
W.box((-1.45, .24, -2.62), (1.75, .42, .44), '#3c80a6', 'trim'); W.box((-1.45, .47, -2.62), (1.82, .05, .48), '#4a88a6', 'trim'); W.block(-1.45, -2.62, .91, .24); W.block(-2.75, -2.62, .22)
W.bunting((XR+1.5, 2.05, -1.5), (5.70, 1.95, -1.95), 7, .16); W.sign('Tắt máy,\nđứng xa', (-6.35, .82, -.72), .82, .46, bg='#fff4dc', fg='#c8483a', edge='#e0a45c', post=True)
W.zn = 'xa'; fishboat(W, -8.2, -30, -.6, 4.0, '#f4f0e4', '#3c80a6', 12); fishboat(W, 9.5, -38, -.6, 4.4, '#e8a04c', '#e8604c', 168); W.zn = 'a'
W.box((3.5, .10, 1.30), (.5, .16, .12), OR, 'trim') if 0 else None; W.add([ell((x, DY+.03, 1.22), .09, .035, .05) for x in (-3.9, 1.1, 4.9)], '#7a8cac', 'trim', res=.4)
# ── b + c · sàn ngắm treo giữa làn nước xanh thẫm
W.zone('b'); W.sea(-6.2, 44, sand=('#235a94', '#2f6ca6', '#1c4a80')); W.zone('b')
def san(x0, x1, z0, z1): W.mesh([(x0, DY, z1), (x1, DY, z1), (x1, DY, z0), (x0, DY, z0)], [(0, 1, 2, 3)], '#eef0ea', 'wood', 'deck', flip_to=(0, 1, 0)); W.deck(x0, x1, z0, z1, DY)
san(-6.35, 19.6, -.95, 1.40)
for z in (-.98, 1.44):
    L = [x for x in np.arange(-6.3, 19.6, .74) if not (z < 0 and 10.7 < x < 14.3)]; [W.add([cap((x+.05, -.04, z), (x+.69, -.04, z), .095)], (OR, CR)[k % 2], 'trim', res=.4) for k, x in enumerate(L)]     # ống phao viền sàn
for x in np.arange(-5.6, 19, 2.8): W.box((x, -.12, .22), (.10, .14, 2.3), BL, 'trim')
congbong(W, -5.35)
def daytreo(x, z, c=YE, top=7.0, y0=DY, n=6):   # dây treo sàn lên phao trên mặt nước
    W.add([rod((x, y0, z), (x+.15, top, z-.3), .016, m=4)], '#f4ead0', res=.35); [noi(x+.15*k/n, y0+(top-y0)*(k+.5)/n, z-.3*(k+.5)/n, .10, (c, CR)[k % 2]) for k in range(n)]
for x in (-3.55, 3.95): daytreo(x, -.93, YE)
for x in np.arange(-3.3, 3.9, 1.2): W.add([cyl((x, DY, -.93), (x, .50, -.93), .026, n=6)], TR, 'trim', res=.35); noi(x, .52, -.93, .05, YE)
W.add(rods([(x, .47-.07*abs(math.sin((x+3.3)/1.2*math.pi)), -.93) for x in np.arange(-3.3, 3.95, .2)], .014, m=4), RE, res=.3)
W.sign('Đứng xa ngắm nhé', (4.75, .98, -.80), 1.30, .32, bg=TE, edge='#2f6664', post=True)
# bụng tàu Sóng Xanh trên cao, chân vịt đứng yên
hx, hy, hz = 3.2, 4.75, -4.2
W.clay([([ell((0, 0, 0), 3.1, .62, .72), box((-2.55, -.25, 0), .30, .32, .05, .04)], lambda P, n: mix('#b8443c', '#f0705c', ss(n[:, 1]+nz3(P, 2)*.3, -1, .4)))], (hx, hy, hz), voxel=.09, tris=700, clay_amp=.0, prof='trim'); W.box((hx, hy+.45, hz), (6.3, .5, 1.4), TR, 'trim')
W.add([ell((hx+3.05, hy-.36+.17*math.sin(a), hz+.17*math.cos(a)), .03, .15, .055, (math.degrees(-a)+90, 0, 0)) for a in (.3, .3+PI2/3, .3+2*PI2/3)]+[ball((hx+3.05, hy-.36, hz), .06)], YE, 'trim', res=.4)
# máy móc đi biển treo quanh sàn: chùm ống lấy nước, đèn, máy quay bơi, thước dây đo sâu
def chumong(x, z, y): W.add(ring((x, y, z), .34, .030, 'y', 20), BL, 'trim', res=.4); W.add(ring((x, y+.62, z), .34, .030, 'y', 20), BL, 'trim', res=.4); [W.add([cyl((x+.27*math.cos(a), y, z+.27*math.sin(a)), (x+.27*math.cos(a), y+.60, z+.27*math.sin(a)), .062, n=9)], (YE, CR, OR)[k % 3], 'trim', res=.5) for k, a in enumerate(np.linspace(0, PI2, 10)[:-1])]; W.add([rod((x, y+.6, z), (x, 7, z), .014, m=4)], '#f4ead0', res=.35)
chumong(-4.75, -1.75, .42)
rx, ry, rz = 5.75, 1.75, -2.3; W.add([box((rx, ry, rz), .30, .13, .20, .06)], YE, 'trim', res=.5); W.add([box((rx, ry-.16, rz), .24, .05, .17, .03)], '#4a5a7c', 'trim', res=.45); W.add([cyl((rx-.29, ry-.02, rz+.05), (rx-.34, ry-.02, rz+.06), .085, n=14)], '#a4e4f4', 'trim', res=.5); W.add([cyl((rx-.31, ry+.09, rz+q), (rx-.35, ry+.09, rz+q), .035, n=10) for q in (-.14, .16)], CR, 'trim', res=.5); W.add(rods([(rx+.2, ry+.12, rz), (rx+.6, ry+.7, rz-.2), (rx+.4, ry+1.6, rz-.5), (rx+.9, 7, rz-.8)], .018, m=4), OR, res=.35)
for k in range(12): noi(6.7, -5+.95*k, -2.5, .09, (RE, CR)[k % 2])
W.add([rod((6.7, -7, -2.5), (6.7, 7, -2.5), .014, m=4)], '#f4ead0', res=.35)
W.lamp(-4.35, -.72, 1.35, BL) if 0 else None; [W.lantern(x, .66, -.93, .085, '#ffe08a') for x in (-2.1, 2.7)]
W.crate(4.55, .95, .30, y=DY, col='#5a9cc0') if 0 else None
# ── c · ô cửa tròn khổng lồ của tàu lặn
W.zone('c'); ZC = -1.95
W.add([cyl((0, -.14, ZC), (0, .10, ZC), 1.98, 1.92, n=44)], '#dcecf2', 'trim', res=.9); W.add([cyl((0, .10, ZC), (0, .14, ZC), 1.70, n=44)], '#5aa8b8', 'trim', res=.9); W.add(ring((0, .10, ZC), 1.86, .055, 'y', 44), YE, 'trim', res=.45); W.block(0, ZC, 1.86, 1.02); W.mark('be', 0, .14, ZC); W.deck(-1.9, 1.9, -3.9, -.95, .10)
CY, R0, ZW = 1.62, 1.98, -3.85
W.add(ring((0, CY, ZW), R0, .155, 'z', 52), lambda P, n: mix('#b8783c', '#ffd890', ss(n[:, 1]*.5+n[:, 2]*.7, -.5, 1)), 'trim', res=.8); W.add(ring((0, CY, ZW+.03), R0-.20, .05, 'z', 48), BL, 'trim', res=.5)
[W.ball((R0*math.cos(a), CY+R0*math.sin(a), ZW+.15), .062, '#fff0c4', prof='trim', res=.4) for a in np.linspace(0, PI2, 21)[:-1]]
W.mesh([(1.86*math.cos(t), CY+1.86*math.sin(t), ZW-.02) for t in np.linspace(0, PI2, 49)[:-1]]+[(0, CY, ZW-.02)], [(k, (k+1) % 48, 48) for k in range(48)], lambda P, n: mix('#bfe8f4', '#f4fdff', ss(P[:, 1]+(P[:, 0]-12.5)*.25, .3, 3.0)), 'trim', flip_to=(0, 0, 1), bake=False)
[W.add([cap((s*1.55, .05, ZW), (s*1.75, .62, ZW), .12)], BL, 'trim', res=.5) for s in (-1, 1)]
# bảng độ sâu: trên sáng, dưới thẫm
GX, GZ = 3.55, -2.35; W.mesh([(GX+a*.62, .32+2.25*j/8, GZ) for j in range(9) for a in (-1, 1)], [(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(8)], lambda P, n: mix('#1f4f8c', '#a4ecf4', ss(P[:, 1], .4, 2.6)), 'trim', flip_to=(0, 0, 1), bake=False); [W.box((GX+q*.65, 1.44, GZ), (.07, 2.36, .10), CR, 'trim') for q in (-1, 1)]; [W.box((GX, y, GZ), (1.37, .07, .10), CR, 'trim') for y in (.29, 2.60)]
[W.box((GX-.52, .55+.32*k, GZ+.03), (.16 if k % 2 else .10, .025, .02), CR, 'trim') for k in range(7)]; W.sign('Nổi lên', (GX, 2.80, GZ+.06), .90, .26, bg=OR, edge='#b85c34'); W.sign('Lặn sâu', (GX, .14, GZ+.10), .90, .26, bg='#28597a', edge='#1c4260'); W.mark('sau', GX+.02, .62, GZ+.24); W.mark('noi', GX+.02, 2.22, GZ+.24); [W.cyl((GX+q*.5, -.6, GZ-.05), .05, .95, CR, prof='trim', res=.4) for q in (-1, 1)]; W.block(GX, GZ, .75, .12); W.box((GX, -.05, GZ+.1), (1.7, .12, .9), BL, 'trim')
W.mark('nhom', -2.85, DY, -.50); W.sign('Hỏi ai biết rõ?', (-3.95, 1.46, -.80), 1.25, .32, bg=RE, edge='#a83c34', post=True)
for x in (-5.2, 5.35): daytreo(x, -.93, OR)
chumong(-5.6, -2.0, .55)
for k in range(12): noi(5.9, -5+.95*k, -3.4, .09, (YE, CR)[k % 2])
W.add([rod((5.9, -7, -3.4), (5.9, 7, -3.4), .014, m=4)], '#f4ead0', res=.35)
for x in (-1.6, 1.6): W.add([ell((x*1.25, .16, ZC+.62), .13, .13, .13)], '#ffe9a8', 'trim', res=.5)
# ── chung
W.zone('all', 0)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
