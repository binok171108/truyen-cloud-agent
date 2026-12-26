import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch03', zones=dict(a=-12.5, b=0, c=12.5), theme='coast', seed=3, path='cobble'); W_init(W)
CR, BL, TE, RE, YE = '#fffaf0', '#3c80a6', '#458a88', '#e8604c', '#ffc84a'
W.zone('all', 0); W.water(-70, -7.0, -44, -2.55, y=-.12, shore=.8)
W.zone('b'); W.sea(-6.2, 40)
def binhkhi(x, z, c):   # bình dưỡng khí
    y = W._floor(x, z); W.add(lathe([(0, 0), (.085, 0), (.09, .05), (.09, .42), (.06, .50), (.025, .53), (0, .53)], (x, y, z), n=14), lambda P, n, y=y: mix(c, CR, (np.abs(P[:, 1]-y-.33) < .035)*1.0), 'trim', res=.6); W.add([cyl((x, y+.52, z), (x, y+.58, z), .022), cap((x-.05, y+.58, z), (x+.05, y+.58, z), .016)], '#5a6c84', res=.4)
def dagranit(x, z, s, col='#dcd8d4', n=5): dacum(W, x, z, s, col, n)
# ── a · bãi đá, bến gỗ, nhà lặn
W.zone('a')
xetin(W, -4.75, -3.55, 'be', y=-.14, block=False)
W.pier(-.75, .95, -7.4, -2.05, y=.12)
for x in (-.75, .95):
    for z in (-2.1, -3.7, -5.3, -7.3): W.cyl((x, -.6, z), .07, 1.25 if z != -2.1 else 1.45, '#a87c58', prof='wood', res=.4); W.ball((x, .67 if z != -2.1 else .87, z), .09, CR, sy=.7, res=.4)
    W.add(rods([(x, .52-.10*math.sin(math.pi*t*3 % math.pi), -2.1-5.2*t) for t in np.linspace(0, 1, 13)], .018, m=4), '#f0d8a4', res=.3)
lifering(W, -.75, .50, -2.0, .17); W.crate(.55, -3.0, .42, col='#5a9cc0'); W.crate(.52, -3.65, .46, col='#e8f0f4'); W.crate(.55, -3.02, .30, y=.54, col='#f8fbfc'); lantern_ = W.lantern(.95, .95, -2.1, .09, YE)
fishboat(W, 2.2, -11.5, -.12, 3.0, '#3f86b8', '#e8604c', 160); fishboat(W, -6.8, -16, -.12, 3.0, '#4a9c94', '#ffc84a', 12); buoy(W, -1.35, -5.6, -.2, .9); buoy(W, 1.9, -6.0, -.2, .8, YE)
XR = 4.05; W.room(XR, -1.75, w=3.0, d=1.9, h=2.05, wall=('clapboard', '#d4eef0'), floor=('deck', '#ffffff'), roof=('curvedtile', '#4f9ab4'), rtype='gable', back_window=[(0, 1.32, .95, .72)], side=.5, posts='#3c80a6', beam='#3c80a6', rh=3.15, oh=.36, ridge='#2f7690'); ZB = -3.65+.04
W.sign('Nhà Lặn', (XR, 2.10, -1.50), 1.35, .36, bg=TE, edge='#2f6664'); W.wallshelf(XR-.95, 1.55, ZB, .7, 'jars'); W.picture(XR+.98, 1.35, ZB, .46, .40, 'hill'); lifering(W, XR-1.0, 1.12, ZB+.05, .16, BL)
W.table(XR+.1, -2.75, 1.25, .5, .52, id='ban', col='#e0b078', leg=BL); openbook(W, XR-.1, .53, -2.70, .85); vz(W, XR+.5, .53, -2.78, '#5aa8c0', '#f0705c')
for k, c in enumerate((YE, '#4a9cc0', RE)): binhkhi(XR-1.18+k*.24, -2.15, c)
W.add([ell((XR+1.15+q*.10, .38, -2.05), .07, .20, .02, (0, 0, q*-9)) for q in (-1, 1)]+[ell((XR+1.15+q*.09, .16, -2.03), .045, .08, .035) for q in (-1, 1)], '#2f8a9c', res=.5)   # đôi chân nhái
W.bunting((.95, 1.0, -2.1), (XR-1.35, 2.0, -1.5), 9, .22)
W.mark('gia', 2.45, .012, -.68); W.clear(1.8, 3.2, -1.2, -.1)
dagranit(-1.45, -1.95, .62, '#d2ccd4', 4); W.clay([(ell((0, .10, 0), .46, .26, .36), lambda P, n: mix(mix('#8c94b4', '#e4dce0', ss(n[:, 1]+nz3(P, 5)*.4, -.4, .6)), '#8cc49c', ss(nz3(P, 7, 4)+n[:, 1]*.3, .5, .8)*.6))], (-1.72, 0, -1.42), 0, voxel=.035, tris=420, clay_amp=.018, prof='stone'); W.block(-1.72, -1.42, .44, .32); W.mark('da', -1.72, .345, -1.42)
dagranit(-7.0, -2.0, .95); dagranit(1.65, -2.35, .48, '#ccd0dc', 4); dagranit(-4.4, -.95, .42, '#e4dcd4', 3); vach(W, -8.9, -3.9, 2.6, 2.7, 1.5, '#e4d8cc', '#8ccc84', 6); vach(W, 6.0, -4.6, 2.2, 2.9, 1.6, '#e0d6d0', '#8ccc84', 5); vach(W, 6.9, -2.35, .9, 1.25, .8, '#dcd4d4', '#8ccc84', 3)
vach(W, -4.4, -12.5, 2.2, 2.6, 1.6, '#dcd8d8', '#84c48c', 5, block=False); vach(W, 5.0, -15, 3.0, 3.4, 1.8, '#dcd8d8', '#84c48c', 5, block=False)
for x, z, s in ((-9, -33, .85), (-3.6, -37, .62), (3.0, -38, .72), (8.5, -34, .8)): nuidavoi(W, x, z, s, '#d0dce0')
W.tree(-5.7, -1.55, .85, 'palm'); W.tree(-8.6, -2.4, 1.0, 'pine'); W.shrub(-3.6, -1.25, .34, fl='#f07ab8'); W.shrub(5.45, -.95, .34, fl='#ff9a6c'); coto(W, -4.9, -.75, .42, '#6aa85c', '#d8e88c'); coto(W, 1.35, -1.35, .30, '#6aa85c', '#d8e88c', 10)
W.lamp(-.98, -1.72, 1.55, BL); ria(W, vooc, -5, 5, 1.27, 6, s=.10); saobien(W, -2.6, 1.2, .11)
net(W, [(XR+1.0+.55*i/4, 1.95-.75*j/4-.05*math.sin(i*.8), -1.42) for j in range(5) for i in range(5)], 5, 5)
# ── b · hang đá và vườn vỏ sò
W.zone('b'); congbong(W, -6.15)
hang = lambda P, m: mix(mix('#8088b8', '#d8cce0', ss(m[:, 1]*.6+m[:, 2]*.5+nz3(P, 3)*.45, -.5, .7)), '#a4d0b0', ss(nz3(P, 4, 7)+m[:, 1]*.45, .55, .85)*.75)
HX, HZ = -1.55, -2.35
W.clay([([ell((-.98, .42, 0), .58, .60, .55), ell((.96, .36, .02), .54, .52, .52), ell((-.10, 1.02, -.08), 1.02, .40, .56, (0, 0, -5)), ell((-.62, .86, .02), .5, .44, .5), ell((.60, .80, .04), .5, .40, .46), ell((0, .5, -.62), 1.2, .9, .34), ell((-1.55, .22, .10), .42, .34, .40), ell((1.52, .18, .12), .36, .27, .34)], hang)], (HX, 0, HZ), 0, voxel=.045, tris=2300, clay_amp=.03, prof='stone'); W.block(HX, HZ, 1.75, .55); W.add([ell((HX, .30, HZ-.24), .62, .46, .10)], '#46548c', res=.6, bake=False)
W.ball((HX+.95, .80, HZ+.40), .07, '#ff9a6c', res=.35); sung(W, HX-1.25, HZ+.02, .55, '#f0788c', y=.72, n=6); ongbien(W, HX+.35, HZ-.05, .5, '#ffb44c', y=1.32, n=4); quat(W, HX-.45, HZ-.10, .75, '#b07ad8', y=1.30); saobien(W, HX+1.45, HZ+.52, .12, '#ff8a5c', y=.36)
W.mark('hang', HX, .02, HZ+.10)
W.clay([([ell((0, .02, 0), .95, .13, .42), ell((.42, .02, .06), .60, .125, .40)], lambda P, n: mix('#a8a4c8', '#f4e8dc', ss(n[:, 1]+nz3(P, 6)*.2, .1, .8)))], (.95, 0, -1.42), 0, voxel=.034, tris=560, clay_amp=.010, prof='stone'); W.block(.95, -1.42, .95, .40); W.mark('huda', 1.18, .135, -1.38)
# dây phao thấp trên cát: đứng sau vạch này
F_ = [(-3.35+k*.42, .10+.02*math.sin(k*1.7), -.70+.03*math.sin(k)) for k in range(17)]; W.add(rods(F_, .013, m=4), CR, res=.3); [W.add([ell(p, .062, .048, .048)], (RE, CR)[k % 2], res=.35) for k, p in enumerate(F_)]
W.sign('Chỉ nhìn, không chạm', (3.50, .74, -1.20), 1.45, .30, bg=RE, edge='#a83c34', post=True)
for x, z, s, c in ((HX-1.75, -1.35, .10, '#f8c8d0'), (HX+4.9, -.98, .10, '#ffd0a8')): vooc(W, x, z, s, c)
daobien(W, 2.75, -2.75, .85, '#c0b4d4'); banso(W, 3.75, -2.15, .95, '#6cc4b4'); nao(W, 2.05, -2.35, .42, '#8cc46c'); sung(W, 4.75, -1.7, .75, '#ff9a5c', n=5); quat(W, 2.85, -3.0, 1.1, '#e87aa8', y=.45); haiquy(W, 4.05, -1.25, .30, '#ffe0a8', '#8c6ad8', n=16)
daobien(W, -4.55, -1.85, .85, '#b8b0d0'); ongbien(W, -4.4, -1.05, .62, '#4aa8c4'); nao(W, -3.75, -.98, .34, '#ffb06c'); banso(W, -4.9, -3.1, 1.1, '#f08aa0'); cobien(W, -3.9, -1.6, .42, 14); cobien(W, 1.9, -1.75, .36, 10); caugai(W, 4.55, -.85, .15)
jar(W, .35, -.04, -3.3, .27, .58, '#4a94a8', '#f0dcc0'); jar(W, .95, -.02, -3.65, .22, .46, '#c88a5c', '#fff0d0'); jar(W, -.12, -.10, -3.75, .24, .52, '#5a86ba', '#fff0d0')
vomda(W, 3.4, -5.2, 2.8, 2.0, '#a8a0cc'); ria(W, vooc, -4, 4.5, 1.26, 7, s=.09); saobien(W, 2.3, 1.22, .12, '#ff8a5c')
# ── c · sân đá tròn, vỏ điệp khổng lồ
W.zone('c')
W.add([cyl((0, 0, -1.75), (0, .15, -1.75), 1.62, 1.50, n=40)], '#c4bcdc', 'stone', res=.9); W.add([cyl((0, .15, -1.75), (0, .21, -1.75), 1.40, 1.34, n=40)], '#8cd0cc', 'trim', res=.9); W.block(0, -1.75, 1.50, 1.32); W.mark('be', 0, .21, -1.75)
for k, a in enumerate(np.linspace(.15, math.pi-.15, 8)): x, z = math.cos(a)*1.53, -1.75+math.sin(a)*1.50; (vooc if k % 2 else saobien)(W, x, z, .10 if k % 2 else .11, ('#ff8a5c', '#ffe0c0', '#ffd45a', '#f8b8c8')[k % 4], y=.15)
NU, NV = 81, 11; Vv = []
for j in range(NV):
    for i in range(NU): a = (i/(NU-1)-.5)*2.72; v = .12+.88*j/(NV-1); rr_ = 2.62*v*(1+.030*abs(math.cos(a*8.1))*(v > .3)-.10*(abs(a)/1.36)**3); Vv.append((math.sin(a)*rr_*.98, .18+math.cos(a)*rr_*.98, -3.95+.75*v*v+.05*math.cos(a*16.2)*v))
def dpt(P, n): X_ = P[:, 0]-(12.5 if P[:, 0].mean() > 6 else 0); a = np.arctan2(X_, P[:, 1]-.18); r = np.hypot(X_, P[:, 1]-.18); c = mix('#fff6e4', '#f6cdbc', ss(-np.cos(a*16.2), -.2, 1)*.75); c = mix(c, '#f4a898', ss(np.sin(r*7.5+1.0), .72, .95)*.45); return mix(c, '#f08c8c', ss(r, 2.32, 2.55)*.7)
W.mesh(Vv, [(j*NU+i, j*NU+i+1, (j+1)*NU+i+1, (j+1)*NU+i) for j in range(NV-1) for i in range(NU-1)], dpt, 'trim', flip_to=(0, 0, 1), bake=False, smooth_=True)   # vỏ điệp sáng: nền cho bạch tuộc nổi lên
W.clay([([ell((0, .10, 0), .72, .26, .30), ell((-.62, .06, .04), .42, .20, .28), ell((.62, .06, .04), .42, .20, .28)], hang)], (0, 0, -3.62), 0, voxel=.045, tris=520, clay_amp=.02, prof='stone')
[W.block(s*1.55, -.72, .27) for s in (-1, 1)]; [W.sign(t, (s*1.55, .17, -.42), .66, .19, bg=c, edge='#fff4dc') for s, t, c in ((-1, 'Bạch tuộc', BL), (1, 'Tụi mình', '#c8483a'))]; W.mark('nhom', -2.62, .0, -.55); W.sign('Nghe đủ rồi hãy kể', (4.05, 1.22, -1.35), 1.45, .32, bg=TE, edge='#2f6664', post=True)
for s in (-1, 1): daobien(W, s*3.55, -2.75, .95, '#a89cc8'); quat(W, s*2.95, -3.35, 1.35, ('#b07ad8', '#f07aa0')[s > 0]); banso(W, s*4.9, -2.3, 1.05, ('#f0a06c', '#6cc4b4')[s > 0]); ongbien(W, s*4.15, -1.55, .7, ('#ffc84a', '#4aa8c4')[s > 0])
sung(W, -4.9, -1.05, .7, '#f0788c', n=5); sung(W, 5.2, -1.15, .75, '#ffb06c', n=5); nao(W, -3.55, -1.35, .42, '#8cc46c'); nao(W, 2.55, -2.35, .36, '#ff9ab0'); cobien(W, -4.2, -.8, .36, 10); vomda(W, -5.2, -5.6, 2.8, 2.1, '#8c94c4'); caugai(W, 3.0, -.85, .15); saobien(W, -1.9, 1.22, .12, '#ffd45a'); ria(W, vooc, -4.5, 5, 1.27, 7, s=.09)
# ── chung
W.zone('all', 0); nenbien(W, -6.6, 32, -6.4, 12)
W.tree(-20.5, -2.0, .95, 'palm'); forest_dry(W, .55, zmin=-10); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
