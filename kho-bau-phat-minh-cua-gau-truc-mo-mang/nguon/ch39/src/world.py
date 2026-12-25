import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch39', zones=dict(a=-12.5, b=0, c=12.5), theme='tropic', seed=39, path='board'); track(W); small(W, 1.0); W.clock = lambda *a: clockL(W, *a)
hang = lambda *a: lampL(W, *a); vase = lambda *a: vaseL(W, *a)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#a8785c'
def envelope(x, y, z, s=1.0, c='#fffaf0', st='#e87a64', rot=0): W.box((x,y,z), (.2*s,.13*s,.014), c, 'trim', rot=(0,0,rot)); a = math.radians(rot); W.box((x+.066*s*math.cos(a)-.034*s*math.sin(a), y+.034*s*math.cos(a)+.066*s*math.sin(a), z+.009), (.045*s,.045*s,.006), st, 'trim', rot=(0,0,rot))
def holes(x, z, w, h, nx, ny, y=.05, d=.26, col='#d8a872', back='#8e6656'):   # tủ chia thư nhiều ô
    W.box((x,y+h/2,z-d/2+.01), (w,h,.02), back); r = W.rs
    for k in range(nx+1): W.box((x-w/2+w*k/nx, y+h/2, z), (.03,h,d), col)
    for k in range(ny+1): W.box((x, y+h*k/ny, z), (w+.03,.03,d), col)
    for i in range(nx):
        for j in range(ny):
            cx, cy = x-w/2+w*(i+.5)/nx, y+h*j/ny+.02
            for q in range(r.randint(1,3)): hh = h/ny*r.uniform(.5,.72); W.box((cx-.07+.06*q, cy+hh/2, z+.02), (.03, hh, d*.7), r.choice(('#fffaf0','#f6d9a4','#a9d4ea','#f7b8a8','#c4e0b0')), rot=(0,0,r.uniform(-7,3)))
def crt(x, y, z, s=1.0, col='#efe6d2', scr='#5fa8c4', yaw=0, face=None):   # máy tính để bàn màn hình dày, dáng riêng
    W.add([box((0,.05,-.02), .2,.05,.17,.02), box((0,.13,-.02), .08,.03,.07,.01), box((0,.33,.03), .22,.18,.09,.035), box((0,.33,-.12), .15,.13,.1,.04)], col, at=(x,y,z), yaw=yaw, scale=s, res=.42)
    W.add([box((0,.345,.122), .172,.128,.004,.004)], scr, at=(x,y,z), yaw=yaw, scale=s, res=.3); W.add([box((0,.345,.126), .172,.128,.003,.003)], scr, 'glow', at=(x,y,z), yaw=yaw, scale=s, res=.3)
    W.add([box((0,.345+.05-.035*k,.129), .11-.025*(k%3),.009,.003,.003) for k in range(4)], '#e8fbf6', at=(x,y,z), yaw=yaw, scale=s, res=.3); W.add([box((0,.012,.27), .19,.012,.07,.006)], col, at=(x,y,z), yaw=yaw, scale=s, res=.3); W.add([box((0,.028,.235+.04*j), .165,.006,.014,.003) for j in range(3)], '#8fa8b8', at=(x,y,z), yaw=yaw, scale=s, res=.25)
def rack(x, z, w, h, d=.5, col='#5f94ac', kind='den', y=.05):   # tủ máy tính thời xưa
    W.box((x,y+h/2,z), (w,h,d), col, 'trim'); f = z+d/2; W.box((x,y+h-.05,f+.006), (w*.94,.07,.02), CR, 'trim'); W.box((x,y+.07,f+.006), (w*.94,.1,.02), '#48586e', 'trim')
    if kind == 'bang':   # hai cuộn băng từ
        W.box((x,y+h*.62,f+.008), (w*.84,h*.42,.02), '#dfeaf0', 'trim')
        for s in (-1,1): W.add([cyl((x+s*w*.2,y+h*.68,f+.02), (x+s*w*.2,y+h*.68,f+.04), w*.17)], '#c8704e', res=.5); W.add([cyl((x+s*w*.2,y+h*.68,f+.04), (x+s*w*.2,y+h*.68,f+.05), w*.07)], CR, res=.4)
        W.box((x,y+h*.49,f+.02), (w*.3,.05,.03), '#48586e', 'trim')
    else:
        W.box((x,y+h*.66,f+.008), (w*.84,h*.36,.02), '#3a4a66', 'trim'); r = W.rs; n = int(w*.78/.075)
        for cs, pf in (((('#ff9c7c','#ffe08a','#8fe8c0'), 'glow'),) if 1 else ()):
            for i in range(n):
                for j in range(3): c = r.choice(cs); p = [(x-w*.39+.04+i*.075, y+h*.55+j*h*.095, f+.024)]; dots(W, p, .017, c); (i+j)%3 == 0 and dots(W, p, .022, c, pf)
    for k in range(3): W.box((x,y+h*(.2+.07*k),f+.008), (w*.7,.018,.02), CR, 'trim')
    W.block(x, z, w/2, d/2)
def petal(W, pts, r, col):   # bông hoa giấy: ba cánh tròn, nhụy trắng nhỏ
    V_, F_ = [], []; a0 = 0
    for x, y, z in pts:
        a0 += 1.7
        for k in range(3):
            a = a0+k*2.094; b = len(V_); c, d = math.cos(a), math.sin(a); V_ += [(x,y,z+.02), (x+(c*.62-d*.5)*r,y+(d*.62+c*.5)*r,z+.004), (x+c*1.15*r,y+d*1.15*r,z-.01), (x+(c*.62+d*.5)*r,y+(d*.62-c*.5)*r,z+.004)]; F_.append((b,b+1,b+2,b+3))
    W.mesh(V_, F_, lambda P, n: mix(col, '#ffffff', ss(n[:,1]*.5+nz3(P,14)*.5, .2, 1.0)*.25), 'foliage', bake=False, flip_to=(0,0,1)); dots(W, [(x,y,z+.02) for x, y, z in pts[::2]], .011, '#fff6d8')
def bougain(pts, r=.17, fl='#f2589c', n=6):   # giàn hoa giấy: lá ít, hoa nhiều và to
    climb(W, pts, r, None, jit=.07); q = W.rs; P_ = [tuple(a[i]+(b[i]-a[i])*t for i in range(3)) for a, b in zip(pts[:-1], pts[1:]) for t in (0, .5)]+[pts[-1]]
    for c, m in ((fl, max(1, n//2)), ('#ff86bc', max(1, n//2)), ('#c83f98', max(1, n//3))): petal(W, [(x+q.uniform(-1,1)*r*1.15, y+q.uniform(-1,.8)*r*1.05, z+r*q.uniform(.6,.9)) for x, y, z in P_ for _ in range(m)], .07, c)
def lampdesk(x, y, z, c='#e87a64'): W.add([cyl((x,y,z), (x,y+.02,z), .07), cap((x,y+.02,z), (x-.03,y+.2,z), .009), cap((x-.03,y+.2,z), (x+.06,y+.3,z), .009)], '#5c6d86', res=.32); W.add(lathe([(.085,0), (.05,.06), (.02,.085), (0,.085)], (x+.08,y+.23,z), n=14), c, two=True, res=.4); W.add(ell((x+.08,y+.235,z), .045,.03,.045), '#ffe9a8', 'glow', res=.3)
def karst(x, z, s=1.0, sy=1.0):   # hòn đảo đá, đỉnh phủ cây xanh
    r = random.Random(int(abs(x*31))+3); T = [(0,0,.64,1.9), (.62,.12,.48,1.2), (-.58,.1,.46,1.35)]
    for dx, dz, w, h in T:
        h *= sy*r.uniform(.9,1.12); W.add(lathe([(w*1.05,-.4), (w*1.0,.12), (w*.90,h*.55), (w*.72,h*.85), (0,h)], (0,0,0), n=11), lambda P, n: np.where(((P[:,1]-dz*0 > h*.66+.10*np.sin(P[:,0]*9+dx*7)))[:,None], np.asarray(mix('#3f9a5c','#a4dc70', ss(n[:,1]+n[:,0]*.4, -.1, .9))), np.asarray(mix('#8fa6bc','#e6e2d6', ss(n[:,0]*.7+n[:,2]*.4+np.sin(P[:,0]*11+P[:,1]*1.5)*.35, -.6, .8)))), 'stone', at=(x+dx*s,-.16,z+dz*s), scale=s, res=1.0, bake=False)
        W.add([ell((q*w*.5,h*(.86-.1*abs(q)),w*.35), w*.44,w*.32,w*.38) for q in (-.8,.8)], lambda P, n: mix('#3c9458','#a8de74', ss(n[:,1]+nz3(P,5)*.4, -.3, .9)), 'foliage', at=(x+dx*s,-.16,z+dz*s), scale=s, res=.24)
# ── a · bưu cục nhỏ dưới giàn hoa giấy
W.zone('a')
W.room(.75, -.55, w=4.3, d=2.45, h=2.2, wall=('clapboard', '#dff0e6'), floor=('deck', '#fff4e0'), roof=('tiles', '#ea8a70'), rtype='gable', rh=3.15, side=.55, posts=CR, beam='#3f8a98', ridge='#b85c50', back_window=[(-1.25, 1.38, .85, .8)]); ZB = -3.0+.04
W.sign('Bưu cục Giàn Hoa', (.75, 2.42, .05), 1.8, .34, bg='#3f7f98', edge='#2f6074')
W.table(.75, -1.5, 2.2, .66, .54, col='#f0d0a0', leg=BL, id='quay'); W.box((.75,.29,-1.19), (2.1,.42,.03), '#4a8ca4', 'trim'); [envelope(-.05+.53*k, .3, -1.17, 1.9, ('#fffaf0','#ffe9c0')[k%2], (CO,YE,'#6fb48c',CO)[k]) for k in range(4)]
holes(2.15, -2.78, 1.2, 1.55, 5, 5); W.curtain(-.5, 1.38, ZB, .85, .8, '#f2a88c')
W.box((.82, 1.5, ZB), (1.2,.78,.04), BR, 'trim'); W.box((.82, 1.5, ZB+.015), (1.1,.68,.04), '#bfe4f2', 'trim'); Q = ZB+.042   # bản đồ thế giới vẽ tròn trịa
CONT = ([(-.47,.22),(-.30,.25),(-.17,.19),(-.24,.10),(-.29,.02),(-.33,-.01),(-.38,.09),(-.47,.15)], [(-.29,-.02),(-.18,-.06),(-.20,-.16),(-.26,-.28),(-.29,-.18),(-.31,-.08)], [(-.05,.05),(.07,.06),(.14,-.02),(.08,-.20),(.03,-.22),(-.01,-.08),(-.07,-.01)], [(-.06,.10),(-.02,.20),(.10,.25),(.30,.26),(.46,.20),(.40,.11),(.33,.04),(.28,-.03),(.23,.03),(.18,-.01),(.13,.06),(.04,.09)], [(.30,-.12),(.40,-.10),(.43,-.18),(.34,-.22),(.29,-.18)])
[W.add(extr([(a,b) for a, b in q], .014, (.82,1.5,Q)), c, 'trim', res=.4) for q, c in zip(CONT, ('#8cc878','#f2b45c','#f29c7c','#7cbf8c','#e8a4c4'))]
dots(W, [(.52,1.63,Q+.02), (1.06,1.52,Q+.02), (1.18,1.35,Q+.02), (.84,1.66,Q+.02)], .02, CO)
for a_, b_ in (((.52,1.63),(.84,1.66)), ((.84,1.66),(1.06,1.52)), ((1.06,1.52),(1.18,1.35))): W.add(cap((*a_,Q+.018), (*b_,Q+.018), .006), '#d8503c', res=.2)
W.wallshelf(.8, .98, ZB, .95, 'jars'); W.clock(1.62, 1.88, ZB, .13, CO); rug2 = W.rug(.75, -.98, 2.3, .56, '#5a9cb4', '#fff2dc', '#f2a05c'); hang(.1, 1.72, -1.6, CO, .34); hang(1.5, 1.72, -1.6, CO, .34)
W.box((-1.05,.32,-2.55), (.66,.54,.5), '#7cb8c0', 'trim'); [W.box((-1.05,.2+.2*k,-2.29), (.56,.17,.02), '#a8d4d4', 'trim') for k in range(2)]; dots(W, [(-1.05,.2,-2.27), (-1.05,.4,-2.27)], .022, YE); vase(-1.22, .59, -2.5, '#5a9cb4', '#f28aa4', 1.1); W.books(-.92, .59, -2.55, 4, .9); W.block(-1.05, -2.55, .33, .25)
# cân thư, con dấu, chồng thư trên quầy
W.box((1.6,.57,-1.62), (.26,.06,.2), CO); W.cyl((1.6,.6,-1.62), .012, .1, '#7486a0', res=.3); W.cyl((1.6,.7,-1.62), .11, .015, '#dfeaf0', res=.4); envelope(1.6, .73, -1.62, .8); [W.box((.02+.008*(k%2),.552+.022*k,-1.6), (.24,.018,.16), ('#fffaf0','#f6d9a4','#a9d4ea')[k%3], rot=(0,k*13%20-10,0)) for k in range(5)]
for x, z, s, c in ((-1.0,-1.0,.36,'#e0b078'), (-.93,-1.02,.25,'#f0cc94')): y0 = .05 if s > .3 else .41; W.box((x,y0+s*.42,z), (s,s*.84,s*.9), c); W.box((x,y0+s*.42,z), (.05,s*.85,s*.91), CO, 'trim'); W.block(x, z, .2)
# thùng thư, xe đạp bưu tá, hàng rào, giàn hoa giấy
W.cyl((-1.98,0,-.75), .06, .55, '#5c6d86', res=.35); W.box((-1.98,.78,-.75), (.42,.5,.3), '#4a94b4', 'trim'); W.add(cyl((-1.98,1.03,-.9), (-1.98,1.03,-.6), .21), '#4a94b4', 'trim', res=.5); W.box((-1.98,.95,-.59), (.27,.035,.02), '#2f5470', 'trim'); envelope(-1.98, .74, -.59, 1.15); W.block(-1.98, -.75, .24); W.clear(-2.25, -1.7, -1.0, -.5)
for x in (-4.75, -2.5): [W.box((x,1.05,z), (.12,2.1,.12), CR, 'trim') for z in (-2.7, -.95)]; W.block(x, -.95, .1)
for z in (-2.7, -.95): W.box((-3.62,2.12,z), (2.7,.1,.1), CR, 'trim')
for k in range(8): W.box((-4.72+.32*k,2.21,-1.82), (.06,.07,2.2), CR, 'trim')
bougain(line((-4.85,2.27,-.84), (-2.35,2.3,-.84), 8), .17); bougain(line((-4.6,2.4,-1.8), (-2.5,2.4,-1.7), 4), .24, n=4); bougain([(-4.8,.3,-.84), (-4.84,.85,-.82), (-4.74,1.4,-.83), (-4.8,1.95,-.82)], .13, n=4); bougain([(-2.46,2.1,-.82), (-2.52,1.75,-.82), (-2.48,1.45,-.82)], .11, n=4)
bougain([(-1.5,2.2,-.42), (-1.44,1.85,-.46), (-1.48,1.5,-.46)], .11, n=4); bougain(line((-1.55,2.36,-.2), (-.35,2.4,-.2), 4), .14); bougain([(2.96,2.2,-.42), (2.94,1.85,-.46), (2.98,1.5,-.46)], .11, n=4); bougain(line((1.9,2.4,-.2), (3.05,2.36,-.2), 4), .14)
bike(W, -3.45, 0, -1.25, 1.12, '#3f8a98', 0); W.box((-4.02,.62,-1.25), (.36,.3,.34), YE, 'trim'); envelope(-4.02, .63, -1.07, 1.1); W.block(-3.5, -1.25, .62, .2); W.clear(-4.2, -2.9, -1.45, -1.05); W.bench(-3.85, -2.2, 1.4, '#4a90b0')
W.house(5.1, -3.3, w=3.3, d=3, wh=2.2, rh=3.7, axis='x', wall=('plaster', '#ffdf9c'), roof=('curvedtile', '#d88468'), curve_=.3, ridge='#a85c50', corner=CR); W.window(4.3, 1.25, -3.3, .75, .85, shutters=TE, flowers=True); W.door(5.75, -3.3, .85, 1.65, BL, arch=True); W.lantern(5.05, 1.88, -2.95, .12, CO)
W.house(-4.4, -5.6, w=3.4, d=2.8, wh=2.1, rh=3.6, axis='x', wall=('plaster', '#cfe8ea'), roof=('tiles', '#e8967c'), corner=CR); W.window(-5.2, 1.25, -5.6, .7, .8, shutters='#e0895c')
palm(W, 3.95, -2.7, 1.15); palm(W, -6.2, -2.4, 1.2); W.tree(6.6, -1.75, .8, 'banana'); W.tree(3.55, -4.9, 1.1); pt(W, 3.35, -.5, .2, .32, '#3f86a4', fl='#ffd85a'); pt(W, -1.62, -.38, .18, .28, '#3f86a4', fl='#f27a90'); shr(W, 5.0, -1.9, .4, fl='#f29eb6'); W.fence(4.2, -1.3, 6.2, -1.3, 'picket'); shr(W, -5.6, -1.25, .4, fl='#ffffff')
# ── b · hai phòng máy, hai thành phố, đêm tháng mười năm 1969
W.zone('b')
W.room(-2.45, -.45, w=3.5, d=2.35, h=2.2, wall=('clapboard', '#d4ecea'), floor=('floortile', '#e4f0f0'), roof=('slate', '#8fb4cc'), rtype='flat', side=.6, posts=CR, beam='#4a8ca4', back_window=[(.55, 1.42, .85, .75)]); ZB = -2.8+.04
W.sign('Los Angeles 1969', (-2.45, 2.6, .0), 1.75, .32, bg='#3f7f98', edge='#2f6074')
rack(-3.72, -2.35, .72, 1.75, .56, '#5f94ac', 'bang'); rack(-2.92, -2.4, .7, 1.6, .5, '#e0a868', 'den'); W.table(-2.2, -1.3, 1.6, .62, .54, col='#f0dcb8', leg='#4a8ca4', id='banKline')
W.box((-1.9,1.42,ZB), (.84,.74,.03), '#34467c', 'trim'); W.add(ell((-1.72,1.56,ZB+.02), .1,.1,.01), '#fff0b8', 'glow', res=.5); W.add(ell((-1.72,1.56,ZB+.012), .1,.1,.01), '#fff0b8', res=.5); dots(W, [(-2.12,1.6,ZB+.02), (-2.2,1.35,ZB+.02), (-1.95,1.25,ZB+.02), (-1.62,1.3,ZB+.02)], .014, '#fff6d8'); [W.box((-1.9+s*.215,1.42,ZB+.04), (.03,.75,.03), CR, 'trim') for s in (0,)]
W.curtain(-1.9, 1.42, ZB, .85, .75, '#f2b46c'); hang(-2.3, 1.72, -1.4, CO, .38); W.clock(-1.06, 1.62, ZB, .15, CO); lampdesk(-1.55, .54, -1.42, YE); W.rug(-2.2, -.86, 1.9, .5, '#e88a7a', '#fff2dc', '#4a94a8'); W.wallshelf(-1.22, 1.02, ZB, .5, 'books'); W.chair(-1.15, -1.95, -30, '#5a86ba'); [W.box((-2.88+.006*k,.55+.02*k,-1.42), (.26,.018,.19), (CR,'#cfe4ec')[k%2], rot=(0,k*9%14-7,0)) for k in range(4)]; W.cyl((-2.62,.54,-1.5), .04, .08, '#e87a64', res=.4)
W.room(2.75, -.45, w=3.4, d=2.35, h=2.2, wall=('clapboard', '#ffeccb'), floor=('floortile', '#f4ead6'), roof=('shingle', '#c89478'), rtype='gable', rh=3.05, side=.6, posts=CR, beam='#d07a5c', ridge='#a85c50', back_window=[(-.75, 1.42, .8, .75)])
W.sign('Phòng máy của Bill', (2.75, 2.42, .15), 1.85, .32, bg='#c8684c', edge='#8e4638')
rack(3.55, -2.4, .8, 1.7, .5, '#6fae9c', 'den'); rack(4.1, -1.65, .36, 1.3, .6, '#e0a868', 'none') if 0 else None; W.table(2.6, -1.3, 1.6, .62, .54, col='#f0d0a0', leg='#c8684c', id='banBill')
W.box((2.0,1.42,ZB), (.79,.74,.03), '#34467c', 'trim'); dots(W, [(1.8,1.6,ZB+.02), (2.2,1.55,ZB+.02), (2.12,1.28,ZB+.02), (1.75,1.3,ZB+.02), (1.95,1.68,ZB+.02)], .014, '#fff6d8'); W.box((2.0,1.42,ZB+.04), (.03,.75,.03), CR, 'trim'); W.curtain(2.0, 1.42, ZB, .8, .75, '#7cc0c8')
hang(2.6, 1.72, -1.4, '#3f8a98', .38); W.picture(2.72, 1.55, ZB, .4, .32, 'hill'); W.wallshelf(2.72, 1.12, ZB, .55, 'jars'); W.rug(2.6, -.86, 1.9, .5, '#5a9cb4', '#fff2dc', '#f2a05c'); W.shelf(1.42, -2.62, .56, .95, .26, 3, fill='boxes', col='#e8c898', y=.05); lampdesk(3.22, .54, -1.42, CO); W.chair(4.1, -1.95, -40, '#5a86ba')
# sợi dây dài giữa hai thành phố
for x, h in ((-.05, 2.0), (.45, 2.0)): W.cyl((x,0,-1.35), .05, h, '#b8906c', prof='wood', res=.35); W.box((x,h-.1,-1.35), (.34,.05,.06), '#b8906c', 'wood'); dots(W, [(x-.13,h-.03,-1.35), (x+.13,h-.03,-1.35)], .03, '#8fd0e0'); W.block(x, -1.35, .1)
DAY = [(-1.9,.6,-1.45), (-1.35,.35,-1.5), (-.9,.5,-1.3), (-.7,1.3,-1.25), (-.05,1.98,-1.33), (.2,1.86,-1.33), (.45,1.98,-1.33), (1.05,1.3,-1.25), (1.2,.5,-1.3), (1.6,.4,-1.5), (2.2,.6,-1.5)]
W.add(tube(curve(DAY, 2), .02), '#f2b84c', res=.14); W.add(tube(curve(DAY, 2), .026), '#ffd98c', 'glow', res=.14)
W.sign('Rất xa', (.2, .62, -.72), .72, .26, bg='#8a78c8', edge='#64549c', post=True)
W.box((-6.3, 1.45, -4.6), (3.4, 2.9, 2.2), '#eeb49c', prof='architecture', tex='brick'); W.box((-6.3,2.95,-4.6), (3.6,.12,2.4), CR, 'trim'); W.clear(-8.1, -4.5, -5.8, -3.4); W.block(-6.3, -4.6, 1.75, 1.15); [W.window(x, y, -3.5, .5, .62, glow=(i*2+j)%3 > 0) for i, x in enumerate((-7.2,-6.3,-5.4)) for j, y in enumerate((.95, 2.1))]
W.house(6.2, -4.0, w=3.0, d=2.8, wh=2.2, rh=3.6, axis='x', wall=('clapboard', '#f8d8c0'), roof=('shingle', '#7f9cb8'), ridge='#5c7c9c'); W.window(5.5, 1.25, -4.0, .7, .8, glow=True, shutters=TE); W.door(6.8, -4.0, .8, 1.6, BL, glow=True)
def car(x, z, c='#5aa4ac', yaw=0, top='#fff6e6'):   # xe hơi tròn trịa, dáng tự vẽ
    A = dict(at=(x,0,z), yaw=yaw); W.add([box((0,.34,0), .72,.13,.3,.1), box((.52,.4,0), .2,.08,.28,.07)], c, res=.45, **A); W.add([box((-.08,.56,0), .38,.13,.26,.09)], top, res=.45, **A); W.add([box((-.08+q,.57,0), .14,.085,.268,.02) for q in (-.17,.17)], '#8fc8dc', res=.35, **A); W.add([cyl((q,.17,.24), (q,.17,.32), .165) for q in (-.42,.42)]+[cyl((q,.17,-.32), (q,.17,-.24), .165) for q in (-.42,.42)], '#47506a', res=.42, **A); W.add([cyl((q,.17,.32), (q,.17,.33), .08) for q in (-.42,.42)], '#e8eef2', res=.4, **A); W.add([ell((.73,.38,q*.18), .03,.05,.05) for q in (-1,1)], '#ffe9a8', res=.3, **A); W.add([ell((.735,.38,q*.18), .035,.055,.055) for q in (-1,1)], '#ffe9a8', 'glow', res=.3, **A); W.block(x, z, .75, .33); W.clear(x-.8, x+.8, z-.4, z+.4)
car(-5.45, -1.5, '#5aa4ac'); W.lamp(-4.62, -.75, 2.1, '#4f7c94'); W.lamp(4.95, -.75, 2.1, '#4f7c94'); palm(W, -6.7, -1.9, 1.25); palm(W, .2, -3.4, 1.3); shr(W, 5.6, -1.9, .4, fl='#f29eb6'); pt(W, .98, -.42, .17, .28, '#c8684c', fl='#fff0f4') if 0 else None
# ── c · trạm Internet ven biển năm 1997, biển cắt đôi
W.zone('c')
W.water(-5.6, 9, -14, -3.2, y=-.16, shore=1.0)
W.room(-3.55, -.5, w=2.7, d=2.2, h=2.15, wall=('clapboard', '#ffeed0'), floor=('floortile', '#dcecec'), roof=('tiles', '#4f9cb0'), rtype='gable', rh=2.95, side=.6, posts=CR, beam='#3f8a98', ridge='#35748a', back_window=[(.55, 1.4, .8, .75)]); ZB = -2.7+.04
W.sign('Trạm Internet 1997', (-3.55, 2.36, .02), 1.75, .32, bg='#4f9470', edge='#38704f')
W.table(-3.6, -1.45, 1.7, .6, .54, col='#f0dcb8', leg='#3f8a98', id='banTram'); crt(-3.95, .54, -1.5, 1.05); crt(-3.2, .54, -1.5, .95, '#dfe8e8', '#6cbfa4', -12)
rack(-4.45, -2.32, .6, 1.5, .46, '#5f94ac', 'den'); W.curtain(-3.0, 1.4, ZB, .8, .75, '#f2a88c'); W.clock(-3.85, 1.72, ZB, .14, CO); W.box((-3.86,1.24,ZB), (.6,.44,.03), CR, 'trim'); W.box((-3.86,1.24,ZB+.012), (.54,.38,.03), '#bfe4f2', 'trim'); W.add(tube([(-3.86+.04*math.sin(t*4)-.02*t, 1.38-.28*t, ZB+.035) for t in np.linspace(0,1,8)], .022), '#8cc878', res=.35); dots(W, [(-3.88,1.36,ZB+.06), (-3.86,1.14,ZB+.06)], .02, CO); hang(-3.55, 1.7, -1.4, CO, .32); W.rug(-3.55, -.94, 1.8, .46, '#f2a05c', '#fff2dc', '#4a94a8'); W.shelf(-2.62, -2.5, .5, .85, .24, 2, fill='books', col='#e8c898', y=.05); W.chair(-2.75, -1.95, -30, '#5a86ba')
W.box((-3.56,.575,-1.66), (.2,.07,.16), '#5c6d86'); dots(W, [(-3.62+.04*k,.585,-1.57) for k in range(4)], .012, '#8cf0a8')
# ăng ten trên cột
W.add([cap((-5.5+s*.28,0,-2.2+q*.2), (-5.5,3.4,-2.2), .03) for s in (-1,1) for q in (-1,1)]+[cap((-5.5-.28*(1-t),3.4*t,-2.0-.2*t), (-5.5+.28*(1-t),3.4*t,-2.0-.2*t), .018) for t in (.2,.4,.6,.8)], '#e8705c', 'trim', res=.28); W.add([ell((-5.38,2.6,-2.02), .26,.26,.07,(0,20,0))], CR, res=.45); W.ball((-5.5,3.46,-2.2), .07, '#ffd85a', res=.35); W.block(-5.5, -2.2, .34)
# giá vẽ
W.add([cap((-1.98+s*.22,0,-.98), (-1.98+s*.08,1.28,-1.12), .022) for s in (-1,1)]+[cap((-1.98,0,-1.42), (-1.98,1.2,-1.13), .02)], '#c8945c', res=.35); W.box((-1.98,.60,-1.02), (.62,.035,.1), '#c8945c'); W.box((-1.98,.83,-1.075), (.58,.46,.02), '#fff4dc', rot=(-7,0,0)); W.mark('gia', -1.98, .83, -1.045); W.block(-1.98, -1.1, .3, .2); W.clear(-2.3, -1.65, -1.45, -.9)
# biển cắt đôi: khối đất, đáy cát, nước, hai bờ và hòn đảo giữa
X0, X1, ZF, ZK = -1.42, 2.62, -1.22, -1.86; xm = (X0+X1)/2; Lx = X1-X0
W.box((xm,.17,(ZF+ZK)/2), (Lx,.34,ZF-ZK), '#c8986c', 'wood'); [W.box((X0+.27+.39*k,.17,ZF+.012), (.3,.17,.02), '#e8c08c', 'trim') for k in range(10)]; W.box((xm,.33,ZF+.02), (Lx+.1,.07,.05), BL, 'trim'); W.box((xm,.03,ZF+.02), (Lx+.1,.06,.05), BL, 'trim'); [W.box((x,.62,ZF+.02), (.06,1.24,.06), BL, 'trim') for x in (X0-.03, X1+.03)]
W.box((xm,.74,ZK+.02), (Lx,.80,.04), lambda P, n: mix('#2c78b4', '#8fdcec', ss(P[:,1], .36, 1.08)), 'trim'); [W.mesh([(X0,y0,ZK+.05),(X1,y0,ZK+.05),(X1,y1,ZK+.05),(X0,y1,ZK+.05)], [(0,1,2,3)], c, 'trim', flip_to=(0,0,1), bake=False) for y0, y1, c in ((.36,.54,'#3380ba'), (.54,.72,'#4796ca'), (.72,.9,'#62b2d8'), (.9,1.06,'#86d0e6'))]
sand = lambda P, n: mix('#e0bc84', '#fff0c4', ss(n[:,1]+nz3(P,5)*.3, -.2, .9))
W.add([box((xm,.375,-1.54), Lx/2,.03,.31,.02)]+[ell((X0+.35*k+.2,.40,-1.56+.12*((k*5)%3-1)), .24,.05,.12) for k in range(11)], sand, res=.28)
def isle(cx, w, top, c=None):   # vách đất thoai thoải lên tới mặt nước
    V_ = [(cx-w*.95,.38), (cx-w*.62,.62), (cx-w*.5,.9), (cx-w*.42,top), (cx+w*.42,top), (cx+w*.5,.9), (cx+w*.62,.62), (cx+w*.95,.38)]; V_ = [(max(X0,min(X1,a)),b) for a, b in V_]
    W.add(extr(V_, .44, (0,0,-1.62)), lambda P, n: np.where((P[:,1] > top-.02)[:,None], hexrgb('#8cd06c'), np.asarray(mix('#c89a70','#f0d09c', ss(P[:,1]+nz3(P,4)*.12, .45, 1.05)))), res=.4)
isle(X0+.2, .8, 1.13); isle(X1-.2, .8, 1.13); isle(.62, .62, 1.11)
for cx, w in ((X0+.2,.45), (X1-.2,.45), (.62,.34)):   # lớp đất đá trên vách cắt
    q = W.rs; W.add([ell((max(X0+.05,min(X1-.05,cx+q.uniform(-1,1)*w*(1-.45*t))), .48+.5*t, -1.395), q.uniform(.035,.075), q.uniform(.02,.04), .012, (0,0,q.uniform(-20,20))) for t in np.linspace(0,1,9)], lambda P, n: mix('#a87858', '#fbe6b8', ss(np.sin(P[:,0]*37+P[:,1]*21), -.2, .3)), res=.2)
    W.add([ell((max(X0+.04,min(X1-.04,cx+w*k*.16)), 1.105, -1.385), .055,.035+.02*(k%2),.02) for k in range(-4,5)], '#7cc45c', 'foliage', res=.18)
W.add([box((X0+.2+.22*0,1.24,-1.6), .11,.11,.09,.01)], CR, res=.35); W.add(extr([(-.15,0),(.15,0),(0,.11)], .22, (X0+.2,1.35,-1.6)), CO, res=.35); W.add([cap((X0+.4,1.13,-1.55), (X0+.4,1.5,-1.55), .012)], '#5c6d86', res=.3); W.ball((X0+.4,1.52,-1.55), .025, YE, res=.3)
W.add([box((X1-.22,1.24,-1.6), .11,.11,.09,.01)], '#ffe6b0', res=.35); W.add(extr([(-.15,0),(.15,0),(0,.11)], .22, (X1-.22,1.35,-1.6)), TE, res=.35); W.add([box((.62,1.2,-1.6), .06,.09,.05,.01)], CR, res=.35); W.add(lathe([(.09,0),(0,.1)], (.62,1.29,-1.6), n=10), CO, res=.4)
def minipalm(x, y, z, s): W.add([cap((x,y,z), (x+.04*s,y+.3*s,z), .02*s,.014*s)], '#b8906c', res=.3); W.add([ell((x+.04*s+math.cos(a)*.09*s,y+.3*s-.01,z+math.sin(a)*.07*s), .1*s,.016*s,.035*s,(0,-math.degrees(a),-18*math.cos(a))) for a in np.arange(0,6.2,1.26)], '#58b060', 'foliage', res=.2)
minipalm(X1-.45, 1.13, -1.55, 1.1); minipalm(X0+.02+.1, 1.13, -1.5, 1.0); minipalm(.78, 1.11, -1.55, .8)
for x0, x1 in ((X0+.62,.62-.3), (.62+.3,X1-.62)):   # mặt nước gợn sóng
    n = 11; V_ = [(x0+(x1-x0)*i/n, 1.075+.016*math.sin(i*1.6), z) for i in range(n+1) for z in (ZF-.06, ZK)]; W.mesh(V_, [(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)], '#a8e4f0', 'trim', flip_to=(0,1,0), bake=False, smooth_=True); W.add(tube([(x0+(x1-x0)*i/n, 1.08+.016*math.sin(i*1.6), ZF-.06) for i in range(n+1)], .014), '#f4fdff', res=.13)
for x, z, c, s in ((-.62,-1.7,'#f27a90',1), (-.2,-1.72,'#f2a04c',.8), (1.15,-1.7,'#c08ad8',.9), (1.5,-1.72,'#f27a6a',1.1)): W.add([cap((x+.05*q*s,.38,z), (x+.09*q*s,.38+(.2-.03*abs(q))*s,z), .02*s,.012*s) for q in (-1,0,1)], c, res=.24)
for x, z, h in ((-.42,-1.74,.3), (.05,-1.75,.24), (1.32,-1.74,.32), (1.72,-1.74,.22)): W.add([tube([(x+.03*q+.025*math.sin(t*5+q),.38+h*t,z) for t in np.linspace(0,1,4)], .013) for q in (-1,1)], '#4fae84', res=.16)
for x, y, c, d in ((-.35,.86,'#ffd85a',1), (-.05,.7,'#ff9c7c',-1), (1.2,.84,'#ffd85a',-1), (1.55,.68,'#f4a8c4',1), (.98,.98,'#ff9c7c',1)): W.add([ell((x,y,-1.72), .055,.036,.02), extr([(0,0), (-.05*d,.035), (-.05*d,-.035)], .012, (x-.045*d,y,-1.72))], c, res=.34); dots(W, [(x+.03*d,y+.008,-1.698)], .008, '#3a3048')
W.mark('bien', xm, .40, -1.42); W.block(xm, -1.54, Lx/2+.05, .36); W.clear(X0-.1, X1+.1, -1.95, -1.1); W.sign('Biển cắt đôi', (.6, 1.72, -1.98), 1.15, .3, bg='#3f7f98', edge='#2f6074'); [W.cyl((.6+s*.5,0,-2.03), .035, 1.7, '#b8906c', prof='wood', res=.3) for s in (-1,1)]
# bàn ghép thư
W.table(3.6, -1.0, 1.25, .62, .46, col='#f0d0a0', leg='#3f8a98', id='banGhep')
# biển thật, đảo đá, thuyền, làng chài
for x, z, s, sy in ((-2.6,-9.5,1.5,1.0), (1.4,-12.0,1.9,1.15), (5.6,-10.5,1.6,.95), (8.6,-12.8,1.7,1.2)): karst(x, z, s, sy)
fishboat(W, 3.7, -5.2, -.12, 2.0, yaw=-14); pt(W, 5.1, -1.5, .19, .3, '#3f86a4', fl='#ffd85a')
W.house(6.4, -2.5, w=2.4, d=2.2, wh=1.9, rh=3.2, axis='x', wall=('plaster', '#d4eae0'), roof=('tiles', '#ea8a70'), corner=CR); W.window(5.95, 1.1, -2.5, .6, .7, shutters='#3f86a4'); W.door(6.95, -2.5, .7, 1.45, '#e0895c'); palm(W, 4.75, -2.9, 1.2); palm(W, -6.6, -1.7, 1.15); pt(W, -2.05, -.42, .18, .28, '#3f86a4', fl='#f27a90'); lifering(W, -2.19+.06, 1.5, -.5, .17) if 0 else None
W.zone('all', 0); W.orchard(('round',), n=3); forest_dry(W, .6, ('round',)); [palm(W, x, z, s) for x, z, s in ((-20.5,-8.5,1.5),)]; W.mountains('soft', amp=.8)
report(); W.finish(bake='nobake' not in sys.argv)
