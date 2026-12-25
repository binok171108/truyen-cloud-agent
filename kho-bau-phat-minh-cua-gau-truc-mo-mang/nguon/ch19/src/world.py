import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch19', zones=dict(a=-12.5, b=0, c=13), theme='alpine', seed=19, path='stones', theme_over=dict(beach=0, leaf=['#3a7c6c', '#58a06c', '#8cc472', '#bcdc90']))
TEAL, BLUE = '#458a88', '#3c80a6'
# ── a · sân ngắm cảnh trên núi: chòi tròn, suối, cầu đá, thác
W.zone('a')
gazebo(W, -2.35, -2.05, 1.3); rug2(W, -2.35, -2.05, 1.2, .8, '#e88a7a', '#fff2dc', '#5a9cb4', y=.12); W.cyl((-2.35,.12,-2.3), .035, .36, DARK); W.cyl((-2.35,.46,-2.3), .3, .045, '#e6c094', res=.6); W.teaset(-2.35, .505, -2.3, '#7ab8c8', .8); W.lantern(-2.35, 1.72, -2.0, .12, '#f0a860'); W.block(-2.35, -2.3, .32)
W.water(2.5, 4.1, -13, -1.45, -.2, .55)
archbridge(W, 2.0, 4.6, -2.35, .85, .5)
for k, (x, z, r) in enumerate(((2.15,-1.35,.2), (2.7,-1.15,.16), (3.9,-1.15,.2), (4.55,-1.5,.22), (2.05,-3.4,.26), (4.65,-3.6,.3), (3.3,-1.1,.12))): W.rock(x, z, r, '#e4e0d8')
# vách đá và thác nước phía sau
def cliff(x, z, w, h, d, sd):   # vách đá nhiều bậc, đỉnh phủ cỏ
    q = random.Random(sd); B_ = [box((q.uniform(-.2,.2)*w, h*(.18+.2*k), q.uniform(-.15,.15)*d), w*(.52-.075*k)*q.uniform(.9,1.1), h*.17, d*(.52-.07*k), .12, (q.uniform(-5,5), q.uniform(-30,30), q.uniform(-7,7))) for k in range(5)] + [box((q.uniform(-.55,.55)*w, h*.13, d*.35), w*.2, h*.2, d*.25, .1, (0, q.uniform(0,60), q.uniform(-12,12))) for _ in range(3)]
    W.clay([(B_, lambda P, n: mix(mix(mix('#9cacc8', '#f0e6dc', ss(n[:,2]*.5-n[:,0]*.35+n[:,1]*.4, -.4, .7)), '#c4b8bc', ss(np.sin(P[:,1]*7+nz3(P, 1.2)*2.2), .3, .8)*.45), '#8ccc64', ss(n[:,1], .7, .9)))], (x,-.35,z), voxel=.15, tris=900, clay_amp=.05, prof='stone', seed=sd)
for k, a in enumerate(((1.5,-10.9,2.5,3.1,1.7), (5.1,-11.0,2.6,3.6,1.8), (3.3,-11.7,2.0,2.7,1.3), (7.4,-12.0,2.2,2.2,1.6), (-.3,-11.6,1.8,1.7,1.4))): cliff(*a, k+3)
for x, z, sc in ((-.9,-10.6,.75), (.2,-12.6,.95), (6.6,-10.4,.8), (8.6,-11.4,1.0)): W.zn = 'a'; W.tree(x, z, sc, 'pine')
V_ = [(3.3+(i/4-.5)*(.95+.2*(j/6)), 2.55-2.65*(j/6), -10.55+.75*(j/6)**2+.05*math.sin(i*2+j)) for j in range(7) for i in range(5)]; W.mesh(V_, [(j*5+i, j*5+i+1, (j+1)*5+i+1, (j+1)*5+i) for j in range(6) for i in range(4)], lambda P, n: mix('#8cd0ec', '#ffffff', ss(np.sin((P[:,0]-W.x0)*22), -.2, .8)), 'trim', flip_to=(0,.3,1), smooth_=True, bake=False); [W.ball((3.0+.22*k, .05, -9.7), .2, '#ffffff', sy=.6, res=.3, bake=False) for k in range(4)]
# lan can ngắm núi
W.fence(-.75, -2.75, 1.85, -2.75, 'rail', '#e8c898'); W.bench(.55, -2.25, 1.3, '#5a94b0')
W.cyl((1.55,0,-2.05), .05, .85, '#5a7c94', res=.5); W.add([ell((1.55,1.0,-2.05), .13,.11,.18), cyl((1.49,1.0,-2.2), (1.49,1.0,-2.3), .05), cyl((1.61,1.0,-2.2), (1.61,1.0,-2.3), .05)], '#e8a04c', res=.5); W.block(1.55,-2.05,.14)
W.sign('Sân ngắm núi', (-.55, .95, -1.5), 1.1, .32, bg='#458a88', edge='#2f6a70', post=True)
def chalet(x, z, w=3.2, d=2.8, wh=1.7, rh=3.1, col='#e8c49c'):
    W.house(x, z, w=w, d=d, wh=wh, rh=rh, wall=('clapboard', col), roof=('shingle', '#d8806c'), oh=.5, base='#e4dcd0'); W.window(x-.75, .98, z, .55, .6, shutters='#3c80a6', flowers=True); W.window(x+.75, .98, z, .55, .6, shutters='#3c80a6', flowers=True); W.window(x, 2.05, z, .6, .55); W.box((x,1.62,z+.24), (w*.9,.06,.46), DARK, 'wood'); W.box((x,1.86,z+.45), (w*.9,.05,.05), '#fffaf0', 'trim'); [W.box((x-w*.42+k*w*.84/12,1.74,z+.45), (.04,.24,.03), '#fffaf0', 'trim') for k in range(13)]
chalet(-5.9, -3.7)
for x, z, s in ((-4.4,-4.9,1.15), (-7.9,-3.2,1.2), (5.7,-3.3,1.0), (-9.2,-5.0,1.3)): W.tree(x, z, s, 'pine')
shr(W, -4.15, -1.2, .38, '#8c9ce4'); shr(W, 5.35, -1.3, .4, '#f29eb6'); pt(W, -1.0, -.75, .17, .26, '#4a88a6', '#ffd85a'); pt(W, -3.75, -.75, .17, .26, '#4a88a6', '#f27a8a')
# ── b · nhà ông Niépce ở Le Gras: phòng gác có cửa sổ mở ra sân
W.zone('b')
fy = .22
W.room(-.9, -.45, w=4.4, d=2.6, h=2.4, wall=('plaster', '#fff0d2'), floor=('deck', '#ffffff'), roof=('tiles', '#e08a74'), rtype='shed', side=0, posts='#fff4e0', beam=TEAL, fy=fy)
W.mesh([(-3.1,0,-3.05), (-3.1,0,-1.3), (-3.1,2.4,-1.3), (-3.1,2.4,-3.05)], [(0,1,2,3)], '#fff0d2', 'architecture', 'plaster', flip_to=(1,0,0)); W.mesh([(-3.22,0,-3.05), (-3.22,0,-1.3), (-3.22,2.4,-1.3), (-3.22,2.4,-3.05)], [(0,1,2,3)], '#fff0d2', 'architecture', 'plaster', flip_to=(-1,0,0)); W.box((-3.16,1.2,-1.3), (.16,2.4,.1), '#fff4e0', 'trim'); W.block(-3.16,-2.2,.08,.9)
# tường phải có cửa sổ mở toang (nhìn nghiêng thấy bậu cửa, hai cánh cửa xanh)
W.box((1.3,.5,-1.75), (.14,.9,2.5), '#fff0d2', 'architecture', 'plaster'); W.box((1.3,.97,-1.75), (.26,.07,2.5), '#fffaf0', 'trim'); W.box((1.3,1.7,-2.85), (.14,1.45,.4), '#fff0d2', 'architecture', 'plaster'); W.box((1.36,2.3,-1.75), (.2,.22,2.5), '#fffaf0', 'trim'); W.block(1.3,-1.75,.1,1.25)
W.box((1.72,1.62,-2.62), (.78,1.22,.06), BLUE, 'trim', rot=(0,-12,0)); [W.box((1.72,1.25+.18*k,-2.575), (.66,.05,.03), '#7cb4cc', 'trim', rot=(0,-12,0)) for k in range(5)]
zw = -3.01; W.box((-.9,.52,zw+.01), (4.3,.6,.03), '#a4cccc', 'trim'); W.box((-.9,.84,zw+.03), (4.3,.06,.07), '#fffaf0', 'trim')
W.shelf(-2.55, -2.82, .85, 1.75, .32, 4, fill='books', col='#c89868'); W.window(-1.35, 1.6, -3.05, .8, .8); W.curtain(-1.35, 1.6, zw, .8, .8, '#7cb0d0'); W.wallshelf(-.2, 1.72, zw, .95, 'jars', '#c08e64'); W.picture(-.25, 1.25, zw, .5, .4, 'hill'); W.picture(.45, 1.35, zw, .36, .44, 'flower'); W.clock(.78, 1.98, zw, .15, '#e0705c')
W.table(-.35, -1.6, 2.3, .72, .56, col='#e6c094', leg='#5a8c94', id='banNiep'); rug2(W, -.9, -.85, 2.8, .55, '#c8607a', '#fff2dc', '#5a7cb4'); W.chair(-2.35, -1.75, 60, '#5a86ba'); W.hanglamp(-1.7, 1.85, -1.6, '#e8a04c', .35)
[W.add([cap((-2.1+.1*k,2.3,-2.9), (-2.12+.12*k,2.02,-2.88), .012)], '#7cae6c', 'foliage', res=.2) for k in range(4)]; [W.add([ell((-2.12+.12*k,1.95,-2.87), .035,.09,.03)], '#9c84d8', res=.3) for k in range(4)]   # bó oải hương treo khô
W.box((-.9,.06,-.2), (1.6,.12,.32), '#e8dece', 'stone'); W.sign('Nhà ông Niépce', (-.9, 2.66, .02), 1.9, .34, bg=TEAL, edge='#2f6a70')
pt(W, -3.4, -.45, .2, .32, '#4a88a6', '#b49ae0'); pt(W, 1.6, -.4, .19, .3, '#4a88a6', '#f27a8a')
# sân trong: tháp bồ câu, nhà kho mái dốc, cây lê
W.add(lathe([(.95,0),(.92,2.2),(1.02,2.22),(1.02,2.32),(0,2.32)], (5.3,0,-4.6), n=20), '#fbe6c8', 'architecture', 'plaster', res=.7); W.add(lathe([(1.2,0),(.6,.7),(.05,1.5),(0,1.5)], (5.3,2.3,-4.6), n=20), '#e08a74', 'roof', res=.7); W.ball((5.3,3.85,-4.6), .09, '#f0c050', res=.35); arch(W, 5.3, -3.72, .5, (.05,1.15), BLUE); [W.box((4.95+.35*k,1.6+.28*(k%2),-3.72), (.16,.2,.05), '#6a5c70', 'trim') for k in range(3)]; W.block(5.3,-4.6,1.0)
W.house(3.0, -8.4, w=3.6, d=2.6, wh=1.3, rh=2.5, axis='x', wall=('stonewall', '#fff0dc'), roof=('tiles', '#e4947c')); W.door(2.5, -8.4, .9, 1.05, '#7a9c6c'); W.window(3.9, .8, -8.4, .45, .45)
W.fence(4.7, -2.5, 6.6, -2.5, 'stone'); W.barrel(4.6, -2.0, .2, .42); hen(W, 3.0, -1.6, 20); hen(W, 3.75, -1.25, 200, '#e8a878'); hen(W, 4.45, -1.35, -20, '#fff6ea', .85); W.sack(5.3, -1.7, .32); W.add(lathe([(.4,0),(.44,.5),(.36,.5),(.32,.1),(0,.1)], (2.55,0,-2.6)), '#e0d8cc', 'stone', res=.55); W.cyl((2.55,.42,-2.6), .35, .02, '#8cd0e8', res=.5); W.block(2.55,-2.6,.42)
W.house(-5.6, -3.8, w=3.2, d=3, wh=2.2, rh=3.9, wall=('plaster', '#ffe4cc'), roof=('tiles', '#c8705c')); W.window(-6.3, 1.25, -3.8, .6, .8, shutters=BLUE, flowers=True); W.window(-4.9, 1.25, -3.8, .6, .8, shutters=BLUE, flowers=True); W.window(-5.6, 2.75, -3.8, .5, .5)
shr(W, -4.6, -1.3, .4, '#b49ae0', ('#5a9070', '#b4cc98')); shr(W, -5.7, -1.7, .4, '#b49ae0', ('#5a9070', '#b4cc98')); W.tree(-7.7, -2.6, 1.05); W.fence(-7.0, -2.4, -4.2, -2.4, 'rail', '#e8d0a8')
# ── c · hiệu chụp chân dung có mái kính
W.zone('c')
W.room(-.1, -.4, w=5.2, d=2.8, h=2.3, wall=('clapboard', '#fff0d6'), floor=('floortile', '#f0ece4'), roof=('slate', '#8fb0c8'), rtype='none', side=.6, posts='#fff4e0', beam='#4f86a4')
zw = -3.16
for k in range(6):   # mái kính nghiêng
    a, b = -2.85+k*5.5/6, -2.85+(k+1)*5.5/6; W.mesh([(a+.03,2.5,-.05), (b-.03,2.5,-.05), (b-.03,3.15,-3.25), (a+.03,3.15,-3.25)], [(0,1,2,3)], lambda P, n: mix('#a4d8ee', '#e8f8fc', ss(P[:,2], -3.2, -.2)), 'roofo', flip_to=(0,1,.2), bake=False); W.mesh([(a+.03,2.49,-.05), (b-.03,2.49,-.05), (b-.03,3.14,-3.25), (a+.03,3.14,-3.25)], [(0,1,2,3)], '#cdeaf4', 'roofo', flip_to=(0,-1,-.2), bake=False)
for k in range(7): x = -2.85+k*5.5/6; W.add(cyl((x,2.5,-.05), (x,3.17,-3.25), .035), '#4f86a4', 'trim', res=.18)
W.box((-.1,2.5,-.03), (5.7,.09,.09), '#4f86a4', 'trim'); W.box((-.1,2.84,-1.65), (5.6,.05,.06), '#4f86a4', 'trim'); W.mesh([(-2.7,2.3,-3.2), (2.5,2.3,-3.2), (2.5,3.12,-3.2), (-2.7,3.12,-3.2)], [(0,1,2,3)], '#fff0d6', 'architecture', 'clapboard', flip_to=(0,0,1))
# phông vải vẽ trời mây, lan can
V_ = []; m = 24
for j in range(9):
    for i in range(m+1): V_.append((-1.45+2.3*i/m, 2.15-2.0*j/8, -2.85+.02*math.sin(i*1.4)+(.0 if j < 8 else .25)))
def bd(P, n):
    x, y = P[:,0]-W.x0+.3, P[:,1]; k = mix('#f4f8ee', '#a4dcf2', ss(y, .9, 2.1)); k = mix(k, '#fffaf0', ss(nz3(np.stack([x*1.4, y*3, x*0], 1), 1.6, 3), .15, .5)*.8); k = mix(k, '#b4dc8c', ss(.98+.1*np.sin(x*4)-y, 0, .06)); return mix(k, '#ecd0a8', ss(.55-y, 0, .04))
W.mesh(V_, [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(8) for i in range(m)], bd, flip_to=(0,0,1), smooth_=True, bake=False); W.add(cap((-1.6,2.18,-2.86), (1.0,2.18,-2.86), .035), '#b0805a', res=.35)
[W.add(lathe([(.05,0),(.06,.03),(.035,.08),(.06,.22),(.035,.38),(.05,.44),(0,.44)], (-1.3+.24*k,.1,-2.62)), '#fff4e6', res=.3) for k in range(3)]; W.box((-1.05,.57,-2.62), (.8,.06,.14), '#fff4e6')
W.box((-1.72,1.15,-2.75), (.28,2.1,.12), '#f29484', 'trim'); W.box((1.12,1.15,-2.75), (.28,2.1,.12), '#f29484', 'trim'); [W.add(ell((x,1.0,-2.68), .15,.04,.05), '#f0c050', res=.35) for x in (-1.72, 1.12)]
frameset(W, 1.6, 1.75, zw, .36, .44); frameset(W, 2.1, 1.75, zw, .36, .44, 'tower'); frameset(W, 1.6, 1.22, zw, .36, .44, 'hill', '#5a7c94'); frameset(W, 2.1, 1.22, zw, .36, .44, 'portrait', '#5a7c94'); frameset(W, -2.25, 1.7, zw, .42, .5, 'portrait', '#e0a84c'); frameset(W, -2.25, 1.12, zw, .42, .38, 'hill', '#e0a84c')
W.table(1.8, -1.6, 1.05, .6, .54, col='#d8a878', leg='#5a7c98', id='banAnh'); rug2(W, -.35, -1.35, 2.2, 1.0, '#7c8cc8', '#fff2dc', '#e0a050'); W.shelf(-2.3, -2.95, .6, .85, .28, 2, fill='jars', col='#c89868', block=True)
W.sign('Hiệu chụp chân dung', (-.1, 2.86, .06), 2.3, .34, bg='#4f86a4', edge='#366480'); W.mark('ghe', -.35, .05, -1.75)
pt(W, 2.75, -.45, .2, .32, '#4a88a6', '#f27a8a'); pt(W, -2.95, -.45, .2, .32, '#4a88a6', '#ffd85a')
def paris(x, z, w, h, col, dc=BLUE, rows=2, awn=None, n=3):   # nhà phố mái dốc xanh xám có cửa sổ áp mái
    d = 2.6; W._walls(x-w/2, x+w/2, z, z-d, h, h, 'n', 'plaster', col); V_ = [(x-w/2-.08,h,z+.08), (x+w/2+.08,h,z+.08), (x+w/2-.18,h+.85,z-.42), (x-w/2+.18,h+.85,z-.42)]; W.mesh(V_, [(0,1,2,3)], '#7f9cc0', 'roof', 'slate', [(p[0]/1.7, p[1]/1.7) for p in V_], flip_to=(0,.4,1)); W.mesh([(x+s*(w/2+.08),h,z+.08) if q == 0 else (x+s*(w/2+.08),h,z-d) if q == 1 else (x+s*(w/2-.18),h+.85,z-d) if q == 2 else (x+s*(w/2-.18),h+.85,z-.42) for s in (1,) for q in range(4)], [(0,1,2,3)], '#7490b4', 'roof', flip_to=(1,.4,0)); W.mesh([(x-(w/2+.08),h,z+.08), (x-(w/2+.08),h,z-d), (x-(w/2-.18),h+.85,z-d), (x-(w/2-.18),h+.85,z-.42)], [(0,1,2,3)], '#7490b4', 'roof', flip_to=(-1,.4,0)); W.box((x,h+.88,z-d/2-.2), (w-.3,.07,d-.4), '#6c86aa', 'roof'); W.box((x,h,z+.06), (w+.2,.1,.14), '#fffaf0', 'trim'); W.box((x,.12,z-d/2), (w+.08,.26,d+.08), '#e4dcd0', 'stone')
    for k in range(n):
        cx = x+(k-(n-1)/2)*w/n*.9
        if k == n//2: W.door(cx, z, .7, 1.4, dc, y=.05)
        else: W.window(cx, 1.0, z, .42, .75)
        W.window(cx, 1.0+1.3, z, .42, .75); W.box((cx,1.86,z+.12), (.62,.05,.2), '#5a7494', 'trim'); [W.box((cx+q*.09-.27,1.98,z+.2), (.018,.22,.018), '#5a7494', 'trim') for q in range(7)]; W.box((cx,h+.42,z+.0), (.36,.5,.4), '#fffaf0', 'trim'); W.box((cx,h+.4,z+.21), (.24,.36,.02), '#7fb0d4', 'trim')
    if awn: W.awning(x, 1.62, z+.06, w*.96, .5, awn, '#fffaf0', .2, 8)
    W.clear(x-w/2-.1, x+w/2+.1, z-d-.1, z+.15); W.block(x, z-d/2, w/2+.06, d/2+.06)
paris(5.2, -3.3, 2.9, 2.9, '#ffe8cc', '#7a5c9c'); paris(8.2, -3.6, 2.7, 2.8, '#f4dcd0', '#3f7a5c', awn='#e8745c'); paris(-5.2, -3.5, 3.0, 2.9, '#fbe0c8', BLUE, awn='#4f94ac')
W.lamp(3.45, -.75, 2.0, '#4f7494'); W.lamp(-3.75, -.8, 2.0, '#4f7494'); W.bench(-4.95, -1.35, 1.2, '#5a94b0')
for x, c in ((4.7,'#e8745c'), (6.0,'#4f94ac')): W.cyl((x,0,-1.45), .03, .5, '#5a6c84'); W.cyl((x,.5,-1.45), .28, .035, '#fffaf0', res=.6); W.cyl((x,.535,-1.45), .05, .09, c, res=.4); W.block(x,-1.45,.28)
W.chair(5.35, -1.5, 80, '#5a86ba', .85); W.chair(4.15, -1.5, 90, '#5a86ba', .85); W.tree(7.2, -1.9, .95); W.tree(-6.7, -1.9, .95); W.box((-5.9,.12,-1.25), (.3,.24,.24), '#c08e64', 'wood'); W.box((-5.9,.27,-1.25), (.12,.08,.2), DARK)
_t = W.tree; W.tree = lambda x, z, s=1.0, kind='round', y=None: None if abs(W.x0+x+12.5) < 8 and z < -4.5 or 1 < W.x0+x < 6 and z < -5 else _t(x, z, s, kind, y)   # chừa trời và núi thoáng phía sau hai khu
W.zone('all', 0); W.orchard(kinds=('round','round','pine'), n=6, zr=(-13, -8.5)); W.forest(.75, kinds=('round','pine')); W.mountains('alps', amp=1.0)
slim(W, .7); W.finish(bake='nobake' not in sys.argv)
