# Chương 23 · Trăm nghe không bằng một thấy.  a: đường đi có lan can gỗ cạnh thác ba tầng, trạm kiểm lâm nhỏ, cầu treo xa (x -13) · b: chòi nghỉ mái nón giữa vườn cẩm tú cầu, cáp treo xa (x 0) · c: đỉnh dốc có tháp chuông nhỏ (x 13)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch23', zones=dict(a=-13, b=0, c=13), theme='alpine', seed=231, path='stones', theme_over=dict(hill=.85, ground=['#84c454', '#a4d868', '#6cb054'], leaf=['#2c7f74', '#4aa470', '#80c468', '#b8e07c'], flowers=dict(blue=1.6, lavender=1.3, daisy=1.3, pink=.7)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#3f8f94', '#e87a64', '#f2b84c', '#b08058'
def DA(P, n):      # đá xám ấm có vân ngang, kẽ đá xanh rêu
    c = mix('#8a9fb8', '#e8e6de', ss(n[:,1]*.6+n[:,2]*.35+nz3(P, 1.6)*.45, -.55, .9)); c = mix(c, '#b49c90', ss(np.sin(P[:,1]*9+nz3(P,1.1)*2.6), .55, .95)*.45)
    return mix(c, '#74b868', ss(nz3(P, 1.9, 5)+n[:,1]*.45, .28, .6)*.5)
CO_ = lambda P, n: mix('#4f9c50', '#a8dc60', ss(n[:,1]+nz3(P, 3)*.4, -.3, 1))
def xi(x, z, s=.5, n=9, y=None, seed=1):      # bụi dương xỉ: lá cong hình lược
    y = W.h(W.x0+x, z) if y is None else y; r = np.random.default_rng(seed); V_, F_ = [], []
    for k in range(n):
        a = 2*math.pi*k/n+r.uniform(-.2,.2); L = s*r.uniform(.85,1.15); up = r.uniform(.75,1.1); dx, dz = math.cos(a), math.sin(a)*.8; px, pz = -dz, dx
        for i in range(6):
            t = i/5; q = L*t; yy = y+.03+up*L*(1.5*t-1.05*t*t); wd = .17*L*(math.sin(math.pi*min(1,t*.86+.12)))*(1 if i % 2 else .62)
            for e, dy in ((-1,-.03), (0,.03), (1,-.03)): V_.append((x+dx*q+px*wd*e, yy+dy*L, z+dz*q+pz*wd*e))
            if i:
                b = len(V_)-6
                for c in (0, 1): F_.append((b+c, b+c+1, b+c+4, b+c+3))
    W.mesh(V_, F_, lambda P, nn: mix('#2f8f5c', '#a8e06c', ss((P[:,1]-y)/s, .05, .75)), 'foliage', flip_to=(0,1,.6), smooth_=True, bake=False); W.clear(x-s*.5, x+s*.5, z-s*.4, z+s*.4)
def ctc(x, z, s=.5, c=('#7a8ce8', '#c4ccff'), n=6, seed=1, y=None):      # cẩm tú cầu: bụi lá tròn và những quả bông hoa to
    y = W.h(W.x0+x, z) if y is None else y; r = np.random.default_rng(seed)
    W.add([ell((x+dx*s*.5,y+s*.36,z+dz*s*.4), s*.46,s*.40,s*.42) for dx, dz in ((-1,0),(1,0),(0,.6),(0,-.5))], lambda P, n: mix('#2f8a5c', '#8ccc5c', ss(n[:,1]+nz3(P,9)*.5, -.4, 1)), 'foliage', res=.34)
    pts = [(x+s*.86*math.cos(a)*q, y+s*(.62+.26*(1-q)), z+s*(.42*math.sin(a)*q+.22)) for a, q in [(2*math.pi*k/(n-1)+.4, .85) for k in range(n-1)]+[(0,0)]]
    W.add([ell(p, s*.21,s*.17,s*.20) for p in pts], lambda P, n: mix(c[0], c[1], ss(n[:,1]*.7+np.sin(P[:,0]*88)*np.sin(P[:,1]*88)*.6, -.4, .8)), 'foliage', res=.33); W.clear(x-s*.7, x+s*.7, z-s*.6, z+s*.7)
def da_cuoi(L):      # đá cuội tròn rải rác
    W.add([ell((x, W.h(W.x0+x, z)+r*.3, z), r, r*.62, r*.8, (0, x*77 % 90, 0)) for x, z, r in L], DA, 'stone', res=.42)
def bang(x, z, text, w, h, y, col, yaw=0): W.sign(text, (x, y, z), w, h, bg=col, post=True, yaw=yaw)
# ═════ a · đường đi cạnh thác
W.zone('a'); TX, TZ = 3.0, -6.75
W.water(.7, 5.5, -5.1, -3.75, y=-.12, shore=.8)
# vách đá hai bên và sau thác (ba trống nước quay ở giữa: y .55 / 1.60 / 2.65)
W.clay([([ell((-1.75,.70,.95), 1.10,1.10,.95), ell((1.85,.70,.95), 1.12,1.10,.95), ell((-1.62,1.75,.35), 1.05,1.05,.95), ell((1.66,1.70,.35), 1.10,1.00,.95), ell((-1.45,2.75,-.15), .98,.85,.95), ell((1.42,2.62,-.15), .98,.82,.95), ell((-2.9,.50,.55), 1.0,.95,.95), ell((3.05,.45,.55), 1.0,.90,.95), ell((-2.8,1.45,-.35), 1.0,1.0,.9), ell((2.85,1.35,-.35), 1.0,.95,.9), ell((0,1.7,-1.15), 1.9,2.1,.75)], DA),
        ([ell((-1.50,3.52,-.20), .92,.17,.75), ell((1.48,3.36,-.20), .92,.17,.75), ell((-2.85,2.38,-.35), .85,.16,.70), ell((2.95,2.22,-.35), .85,.16,.70), ell((-3.0,1.40,.55), .80,.15,.70), ell((3.2,1.30,.55), .80,.15,.70), ell((-1.95,1.80,1.0), .50,.13,.45), ell((2.0,1.78,1.0), .50,.13,.45)], CO_)], (TX,0,TZ), voxel=.075, tris=3800, prof='stone')
W.add([ell((TX+x*w,y,TZ+z+.04*math.sin(x*9)), .17,.075,.12) for y, z, w in ((1.12,1.02,.78), (2.17,.42,.62)) for x in (-1,-.5,0,.5,1)], '#ffffff', res=.4, bake=False)
for x, z, r in ((.75,-4.35,.34), (1.25,-3.75,.20), (5.75,-3.85,.26), (4.15,-3.55,.17), (.35,-3.55,.24), (6.7,-4.9,.45), (-.1,-4.8,.42)): W.rock(x, z, r)
xi(TX-1.75, TZ+1.30, .5, 8, y=1.86, seed=51); xi(TX+1.85, TZ+1.30, .5, 8, y=1.84, seed=52); xi(TX-1.25, TZ+.15, .55, 8, y=3.62, seed=53); xi(TX+1.35, TZ+.10, .5, 8, y=3.46, seed=54); xi(TX+3.2, TZ+.9, .55, 8, y=1.38, seed=55)
ctc(TX-2.75, TZ+.15, .42, ('#e07ab0','#ffd4e8'), seed=56, y=2.45); ctc(TX+2.75, TZ+.1, .42, ('#6c84e4','#c4d0ff'), seed=57, y=2.28); shr(W, 6.3, -3.9, .4, fl='#fff0b0')
W.mark('chandat', TX, 0, TZ); W.mark('dareu', 5.05, .02, -4.3); W.mark('cvong', 3.25, .05, -4.62)
for x, z, s, k in ((-.35,-5.7,1.45,1), (8.3,-6.8,1.5,2), (9.2,-4.6,1.2,3), (-1.6,-6.9,1.7,4), (7.3,-8.0,1.5,9), (1.0,-8.9,1.7,5), (6.2,-10.0,1.8,6), (-7.6,-4.2,1.35,7), (-3.4,-7.4,1.5,8)): W.tree(x, z, s, 'pine')
W.tree(-1.15, -3.75, 1.15); W.tree(-8.4, -2.4, 1.2); W.tree(8.3, -2.4, .9)
# lan can gỗ to: trụ tròn, ba thanh ngang, dây thừng
RZ, R0, R1 = -2.35, -1.2, 5.7; n = 6
W.add([cap((R0+(R1-R0)*k/n,0,RZ), (R0+(R1-R0)*k/n,.86,RZ), .072, .064) for k in range(n+1)], wood('#c89468', '#8e6656', axis=1), 'wood', res=.42); W.add([ell((R0+(R1-R0)*k/n,.885,RZ), .078,.045,.078) for k in range(n+1)], TE, res=.4)
W.add([cyl((R0,y,RZ+.01), (R1,y,RZ+.01), r) for y, r in ((.74,.045), (.48,.034), (.24,.034))], wood('#e0b07c', '#b08058', axis=1), 'wood', res=.35); W.block((R0+R1)/2, RZ, (R1-R0)/2+.05, .08)
W.paving(-1.5, 4.9, -2.2, -.16, 'paving', '#f4ead8')
# trụ đá thấp để hạt rơi xuống, thùng hoa
W.box((2.75,.22,-1.88), (.40,.44,.34), '#d8dce0', 'stone', 'stonewall'); W.box((2.75,.455,-1.88), (.48,.05,.42), '#f0ece0', 'stone'); W.block(2.75, -1.88, .24, .21); W.mark('truda', 2.75, .48, -1.86)
ctc(4.35, -1.7, .46, ('#6c84e4', '#c0ccff'), seed=4); W.block(4.35, -1.7, .35); xi(3.55, -1.95, .34, 8, seed=6); xi(5.2, -1.45, .46, seed=7); W.barrel(-1.05, -1.95, .17, .36) if 0 else None
# trạm kiểm lâm mái xanh, biển, ghế, đèn
W.house(-5.9, -5.0, w=3.3, d=2.4, wh=1.95, rh=3.2, axis='x', wall=('clapboard', '#ffeccc'), roof=('shingle', '#4f9cae'), corner=CR, ridge='#357a90', chimney=(-1.0,-.4)); W.window(-6.75, 1.12, -5.0, .7, .72, shutters='#e07a5c', flowers=True); W.door(-5.35, -5.0, .78, 1.6, BL); W.flowerbox(-6.75, .70, -4.88, .9); W.lantern(-4.72, 1.55, -4.80, .10)
bang(-2.15, -2.3, 'Thác Nhỏ', .92, .28, 1.02, '#3f8fa8'); W.block(-2.15, -2.3, .12)
W.add([extr([(0,-.10),(.34,-.10),(.48,0),(.34,.10),(0,.10)], .035, (-2.3,.62,-2.27))], YE, 'trim'); W.add([cap((-6.35,.42,-1.82+s*.1), (-5.15,.42,-1.82+s*.1), .085) for s in (-1,1)]+[cap((x,0,-1.82), (x,.36,-1.82), .10) for x in (-6.1,-5.4)], wood('#d8a470', '#a07858'), 'wood', res=.42); W.block(-5.75, -1.82, .62, .22)
W.lamp(-3.55, -2.75, 1.85, '#3f7f9c'); W.block(-3.55, -2.75, .12)
# bảng hình con vật rừng
W.add([cap((x,0,-2.75), (x,1.15,-2.75), .035) for x in (-4.98,-4.12)], BR, 'wood', res=.4); W.box((-4.55,.82,-2.73), (.98,.62,.05), TE, 'trim'); W.box((-4.55,.82,-2.70), (.88,.52,.03), '#fff6e0'); W.add([extr([(-.60,0),(.60,0),(0,.24)], .30, (-4.55,1.16,-2.73))], CO, 'trim'); W.block(-4.55, -2.75, .5, .14)
W.add([ell((-4.78,.86,-2.685), .10,.085,.012), ell((-4.78,.97,-2.682), .062,.055,.012)], '#c88a58', res=.5); W.add([ell((-4.50,.76,-2.685), .075,.10,.012), ell((-4.44,.89,-2.682), .045,.04,.012)], '#4f9ab8', res=.5); W.add([ell((-4.25,.88,-2.685), .05,.10,.012,(0,0,30)), ell((-4.18,.80,-2.685), .05,.09,.012,(0,0,-30))], '#5cb050', res=.5); dots(W, [(-4.82,.985,-2.665), (-4.745,.985,-2.665), (-4.425,.90,-2.665)], .010, '#3a3444')
W.fence(-8.6, -2.5, -6.7, -2.5, 'log', '#c89468'); ctc(-3.05, -3.35, .5, ('#e07ab0', '#ffd0e4'), seed=2); xi(-2.75, -2.75, .5, seed=2); xi(-3.95, -3.3, .46, seed=3); xi(-1.55, -3.05, .42, seed=5); xi(-6.5, -3.2, .5, seed=9); xi(.15, -2.95, .40, seed=11); shr(W, -8.0, -1.0, .45, fl='#fff0b0')
da_cuoi([(-2.3,-1.75,.10), (-3.3,-1.95,.13), (-6.9,-2.0,.14), (.9,-3.1,.12), (2.1,-3.15,.10), (3.3,-3.2,.13), (4.9,-3.2,.11), (5.9,-2.9,.14), (-1.5,-2.5,.10)])
# cầu treo xa giữa hai mỏm đá, phía sau bên trái
HX0, HX1, HZ, HY = -9.4, -2.6, -13.5, 4.3
W.clay([([ell((0,1.6,0), 1.5,3.0,1.2), ell((.7,.8,.4), 1.2,2.2,1.0)], DA), (ell((0,4.42,0), 1.3,.35,1.0), CO_)], (HX0-1.1,0,HZ), voxel=.22, tris=420, prof='stone'); W.clay([([ell((0,1.6,0), 1.5,3.0,1.2), ell((-.7,.8,.4), 1.2,2.2,1.0)], DA), (ell((0,4.42,0), 1.3,.35,1.0), CO_)], (HX1+1.1,0,HZ), voxel=.22, tris=420, prof='stone')
sg = lambda t, d: 4*d*t*(1-t)
W.mesh([(HX0+(HX1-HX0)*i/14, HY-sg(i/14,.55), HZ+s*.35) for i in range(15) for s in (-1,1)], [(2*i,2*i+1,2*i+3,2*i+2) for i in range(14)], lambda P, n: mix('#c08c60', '#e8c090', (np.sin(P[:,0]*20) > 0)*1.0), 'wood', flip_to=(0,1,0)); W.box(((HX0+HX1)/2,HY-.62,HZ), (.1,.02,.1), BR) if 0 else None
W.add([p for d, y in ((.55,0), (.50,.62)) for p in tube([(HX0+(HX1-HX0)*t, HY+y-sg(t,d), HZ+.36) for t in np.linspace(0,1,10)], .045)]+[cap((HX0+(HX1-HX0)*t, HY-sg(t,.55), HZ+.36), (HX0+(HX1-HX0)*t, HY+.62-sg(t,.50), HZ+.36), .03) for t in np.linspace(.08,.92,9)]+[cap((x,HY-.4,HZ+.36), (x,HY+.95,HZ+.36), .08) for x in (HX0,HX1)], '#a87048', 'wood', res=.3)
# ═════ b · chòi nghỉ mái nón
W.zone('b'); FX, FZ, FR = .1, -2.05, 1.95
W.add([cyl((FX,0,FZ), (FX,.18,FZ), FR+.05, n=40)], wood('#d8a878', '#b08058', 7), 'wood', res=1.0); W.add([cyl((FX,.165,FZ), (FX,.185,FZ), FR-.08, n=40)], lambda P, n: mix('#ecc898', '#c89868', (np.sin((P[:,0])*21) > .88)*1.0), 'wood', res=1.0)
W.box((FX,.05,FZ+FR+.10), (1.7,.10,.42), '#e8e4dc', 'stone'); W.ramps = [[W.x0+FX-.85, W.x0+FX+.85, [[FZ+FR+.35,0.0], [FZ+FR-.1,.18]]]]
W.deck(FX-1.70, FX+1.70, FZ-1.0, FZ+1.0, .18); W.deck(FX-.95, FX+.95, FZ+.9, FZ+FR, .18); W.clear(FX-2.1, FX+2.1, FZ-2.0, FZ+2.2)
PO = [(FX+1.78*math.cos(math.radians(a)), FZ-1.78*math.sin(math.radians(a))) for a in (-26, 32, 90, 148, 206)]
for x, z in PO: W.cyl((x,.18,z), .075, 1.88, '#e8b484', prof='wood'); W.cyl((x,.18,z), .12, .10, TE, prof='trim'); W.block(x, z, .13)
W.add([ring((FX,2.06,FZ), 1.80, .06, n=30)], '#c08858', 'wood', res=.6)
W.add([lathe(curve([(2.35,2.02), (1.75,2.36), (.95,2.95), (.30,3.62), (.10,3.86)], 4), (FX,0,FZ), n=44)], lambda P, n: mix(mix('#357f98', '#62b8c4', ss(np.sin(np.arctan2(P[:,2]-FZ, P[:,0]-W.x0-FX)*22+np.floor(P[:,1]*6)*1.6), -.5, .7)), '#2c6c88', (np.sin(P[:,1]*37.7) > .72)*.6), 'roofo', res=1.0, two=True); W.ball((FX,3.94,FZ), .13, YE)
W.add([cyl((FX,2.00,FZ), (FX,2.03,FZ), 2.2, n=36)], '#f0d0a0', 'roofo', res=1.0) if 0 else None
# lan can sau, ghế vòng có nệm, đèn, bảng tên
for (xa, za), (xb, zb) in ((PO[1], PO[2]), (PO[2], PO[3])):
    W.add([cyl((xa,.18+y,za), (xb,.18+y,zb), .03) for y in (.62,.34)]+[cap((xa+(xb-xa)*t,.18,za+(zb-za)*t), (xa+(xb-xa)*t,.80,za+(zb-za)*t), .018) for t in (.2,.35,.5,.65,.8)], CR, 'trim', res=.35); W.block((xa+xb)/2, (za+zb)/2, .75, .10, yaw=-math.degrees(math.atan2(zb-za, xb-xa)))
for s in (-1, 1): W.box((FX+s*.72,.47,FZ-1.02), (.86,.06,.34), '#d8a470', 'wood', rot=(0,s*-14,0)); W.box((FX+s*.72,.32,FZ-1.02), (.70,.26,.24), '#b88858', 'wood', rot=(0,s*-14,0)); cushion(W, FX+s*.55, .50, FZ-.98, (CO, '#4f9ab8')[s > 0], .17); cushion(W, FX+s*.95, .50, FZ-1.0, (YE, '#e88ab0')[s > 0], .16); W.block(FX+s*.72, FZ-1.02, .45, .2)
W.lantern(FX-.95, 1.74, FZ+.75, .10, CO); W.lantern(FX+.95, 1.74, FZ+.75, .10, YE); bang(3.75, -1.1, 'Chòi Nghỉ', .96, .28, .92, '#c8584c'); W.block(3.75, -1.1, .12); hangpot(W, FX-1.62, 1.55, FZ+.95, '#f28ab4', '#4a88a6', .13, .3); hangpot(W, FX+1.62, 1.55, FZ+.95, '#ffd85a', '#e08a5c', .13, .3)
W.mark('giave', FX+.18, .185, FZ-.28); W.block(FX+.18, FZ-.33, .33, .18)
# vườn cẩm tú cầu bậc thấp, kính ngắm cảnh, biển mũi tên
for x, z, s, c, k in ((-3.0,-1.75,.60,('#6c84e4','#c4d0ff'),1), (-3.95,-2.35,.62,('#c078d8','#f0ccff'),2), (3.25,-2.45,.60,('#e07ab0','#ffd4e8'),3), (4.25,-1.95,.62,('#6c84e4','#c4d0ff'),5), (-2.85,-3.3,.55,('#e07ab0','#ffd4e8'),6), (-5.0,-1.5,.52,('#e07ab0','#ffd4e8'),8), (2.75,-3.9,.6,('#6c84e4','#c4d0ff'),9)): ctc(x, z, s, c, seed=k); W.block(x, z, s*.7)
W.cyl((2.95,0,-1.25), .13, .07, '#8a9cb0', prof='stone'); W.cyl((2.95,.06,-1.25), .045, .72, TE, prof='trim'); W.add([cap((2.72,.86,-1.22), (3.12,.96,-1.28), .10, .075)], '#4a90b8', res=.6); W.add([cap((3.12,.96,-1.28), (3.16,.97,-1.286), .088)], YE, res=.5); W.block(2.95, -1.25, .22)
W.house(-5.4, -7.2, w=3.2, d=2.6, wh=2.0, rh=3.5, axis='z', wall=('stonewall', '#ece8e0'), roof=('shingle', '#e08468'), ridge='#b85c50'); W.window(-6.1, 1.15, -7.2, .65, .75, shutters=TE, glow=True); W.door(-4.9, -7.2, .8, 1.65, BL); W.window(-5.4, 2.45, -7.2, .5, .5)
for x, z, s in ((-2.7,-6.2,1.35), (2.4,-6.4,1.5), (4.7,-5.4,1.45), (6.2,-3.6,1.25), (-6.2,-10.2,1.6), (.4,-8.2,1.6), (6.9,-6.6,1.7)): W.tree(x, z, s, 'pine')
W.tree(3.9, -8.0, 1.4); W.lamp(-2.35, -2.75, 1.85, '#3f7f9c'); W.fence(3.2, -4.4, 5.6, -4.4, 'log', '#c89468'); xi(-2.35, -1.2, .40, seed=21); xi(2.35, -3.0, .44, seed=22); xi(-4.4, -.95, .42, seed=23); xi(5.2, -1.2, .44, seed=24); da_cuoi([(-1.9,-.35,.11), (2.35,-.45,.12), (-3.6,-1.15,.13), (4.6,-1.05,.12)])
W.bench(-3.75, -3.55, 1.1, '#4a90b0') if 0 else None
# ═════ c · đỉnh dốc có tháp chuông nhỏ
W.zone('c'); GX = 1.05
gia_sach(W, GX, -1.55, wood_=('#c08c64', '#8a6054'), kieu='da')
BX, BZ = -2.35, -4.7
W.box((BX,.16,BZ), (2.1,.32,2.0), '#dcdcd8', 'stone', 'paving'); W.box((BX,1.05,BZ), (1.45,1.50,1.35), '#f4e8d4', 'architecture', 'stonewall'); W.box((BX,1.84,BZ), (1.62,.12,1.52), '#ece4d4', 'stone')
W.add([cap((BX+sx*.60,1.88,BZ+sz*.55), (BX+sx*.60,2.86,BZ+sz*.55), .085) for sx in (-1,1) for sz in (-1,1)], '#fff4e0', 'trim', res=.5); W.box((BX,2.92,BZ), (1.62,.13,1.52), '#ece4d4', 'stone')
W.add([lathe([(1.22,2.95), (.98,3.15), (.42,3.75), (.05,4.25)], (BX,0,BZ), n=4, rot=(0,45,0))], lambda P, n: mix('#357f98', '#58b0c0', ss(np.sin(P[:,1]*34), -.2, .6)), 'roofo', res=1.0); W.ball((BX,4.30,BZ), .10, YE)
W.add(lathe(curve([(.02,.46), (.15,.42), (.20,.22), (.27,.06), (.33,0), (.29,0), (.0,.10)], 3), (BX,2.10,BZ+.10)), metal('#e8b440', '#fff0b0', '#b8782c'), res=.6); W.add([ball((BX,2.08,BZ+.10), .06), cap((BX,2.52,BZ+.10), (BX,2.88,BZ+.10), .03)], '#a87048', res=.5)
W.door(BX, BZ+.675, .66, 1.25, BL, arch=True, y=.32) ; W.box((BX,.08,BZ+1.18), (1.1,.16,.36), '#ece8e0', 'stone'); W.block(BX, BZ, 1.05, 1.25); W.lantern(BX-.52, 1.45, BZ+.80, .09, CO); W.lantern(BX+.52, 1.45, BZ+.80, .09, YE)
bang(-3.75, -2.45, 'Tháp Chuông', 1.06, .28, .98, '#3f8fa8'); W.block(-3.75, -2.45, .12)
W.fence(3.3, -3.35, 6.4, -3.35, 'stone'); W.fence(-6.6, -3.1, -4.6, -3.1, 'stone')
for x, z, s, c, k in ((-.75,-3.35,.52,('#6c84e4','#c4d0ff'),31), (4.35,-2.35,.55,('#e07ab0','#ffd4e8'),32), (-3.55,-3.55,.55,('#c078d8','#f0ccff'),33), (5.35,-1.6,.52,('#6c84e4','#c4d0ff'),34), (-5.1,-1.7,.55,('#e07ab0','#ffd4e8'),35)): ctc(x, z, s, c, seed=k); W.block(x, z, s*.7)
W.house(4.9, -7.0, w=3.6, d=2.6, wh=2.0, rh=3.4, axis='x', wall=('plaster', '#fff0d4'), roof=('shingle', '#e0846c'), ridge='#b85c50'); W.window(4.1, 1.15, -7.0, .7, .75, shutters=TE, glow=True); W.window(5.9, 1.15, -7.0, .7, .75, shutters=TE, glow=True); W.door(5.0, -7.0, .8, 1.65, BL)
for x, z, s in ((-5.4,-5.0,1.4), (1.2,-6.4,1.45), (7.2,-4.6,1.4), (-7.2,-3.8,1.35), (-.6,-8.4,1.6), (2.4,-8.8,1.55)): W.tree(x, z, s, 'pine')
W.tree(-4.3, -7.6, 1.4); W.lamp(3.65, -2.75, 1.8, '#3f7f9c'); xi(-1.7, -2.95, .42, seed=41); xi(4.0, -1.25, .40, seed=42); xi(-4.55, -1.05, .42, seed=43); da_cuoi([(-3.1,-1.35,.12), (3.35,-1.15,.11), (5.9,-1.15,.14), (-1.3,-3.6,.12)])
bulbline(W, (BX+.75,2.80,BZ+.7), (3.65,1.98,-2.75), 14, .5)
# ═════ cáp treo xa trên trời, núi, rừng
W.zone('all', 0)
CA = lambda x: 8.8+.10*(x+30)-1.0*math.sin((x % 22)/22*math.pi)
W.add([p for x in np.arange(-34, 34, 5.5) for p in [cyl((float(x), CA(x), -30), (float(x+5.5), CA(x+5.499), -30), .035)]], '#7a90b0', 'distant', res=.2, bake=False)
for k, x in enumerate((-25, -15.5, -4.5, 6, 16.5, 27)):
    y = CA(x); c = (CO, YE, '#4a98c0')[k % 3]; W.add([cap((x,y,-30), (x,y-.55,-30), .04)], '#7a90b0', 'distant', res=.3, bake=False); W.add([box((x,y-1.05,-30), .62,.48,.45,.16)], c, 'distant', res=.5, bake=False); W.add([box((x+q*.28,y-.95,-29.55), .22,.20,.03,.04) for q in (-1,1)], '#e4f6ff', 'distant', res=.4, bake=False)
for x in (-12, 10): W.add([cap((x,-1,-30.2), (x,CA(x)+.4,-30.2), .22, .14)], '#a8b8cc', 'distant', res=.4, bake=False)
forest_dry(W, 1.0, kinds=('pine', 'round')); W.mountains('alps')
W.finish(bake='nobake' not in sys.argv)
