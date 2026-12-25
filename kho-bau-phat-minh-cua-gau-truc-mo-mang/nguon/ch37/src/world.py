import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
AX, BX, CX = -13, 0, 13
W = World('/home/user/book/ch37', zones=dict(a=AX, b=BX, c=CX), theme='city', seed=37, path='brick', theme_over=dict(ground=['#94c45c', '#b0da74', '#80b250'], flowers=dict(pink=1.1, butter=1, daisy=1, blue=.7))); track(W)
TEAL, BLUE, BRICKC = '#458a88', '#3c80a6', '#f0b49c'
BARK = lambda P, n: mix('#7a5a58', '#b48e70', ss(n[:,0]*.5+n[:,2]*.4+np.sin(P[:,1]*9+nz3(P, 3)*2)*.35, -.5, .8))
def can(x, y, z, yaw=0, c='#e8705c', s=1.0): W.add(cyl((0,-.05*s,0), (0,.05*s,0), .042*s), c, at=(x,y,z), yaw=yaw, res=.5); W.add([hoop((0,q*.047*s,0), .043*s, .004*s, 'y', 14, 4) for q in (-1,1)], '#dfe8f0', at=(x,y,z), yaw=yaw)
# ── a · hai ngôi nhà cây
W.zone('a')
def treehouse(x, z, wall, roof_, flip=1, H=1.12):   # sàn gỗ quanh thân cây lớn, chòi nhỏ, thang, lan can
    W.clay([([cap((0,-.1,0), (.04*flip,1.5,0), .30,.22), cap((.04*flip,1.5,0), (-.05*flip,2.9,-.1), .22,.16), cap((0,1.6,0), (.75*flip,2.35,-.25), .13,.08), cap((0,1.7,0), (-.8*flip,2.5,-.3), .13,.08)]+[cap((0,.18,0), (math.cos(a)*.52,-.06,math.sin(a)*.46), .13,.05) for a in (.4,1.6,2.7,3.9,5.2)], BARK)], (x, 0, z-.2), voxel=.045, tris=1000, prof='wood'); W.block(x, z-.2, .42); W.clear(x-.5, x+.5, z-.7, z+.3)
    for q in (-.75, .35, 1.0): W.trees.append((W.x0+x+q*flip, .75, z-.7-.2*abs(q), 1.05))
    W.box((x,H-.05,z+.1), (2.3,.1,1.5), '#d8a878', 'wood', 'deck'); W.box((x,H-.08,z+.86), (2.36,.16,.07), '#a8785c')
    [W.add(rod((x+a*1.02,0,z+.1+b*.62), (x+a*1.02,H-.05,z+.1+b*.62), .05, m=6), '#a8785c') for a in (-1,1) for b in (-1,1)]; [W.add(rod((x+a*1.02,H*.55,z+.72), (x+a*.5,H-.06,z+.72), .035, m=5), '#a8785c') for a in (-1,1)]; [W.block(x+a*1.02, z+.72, .09) for a in (-1,1)]
    hx = x-.35*flip; W.box((hx,H+.5,z-.12), (1.25,1.0,.95), wall, 'architecture', 'clapboard'); V_ = [(hx-.8,H+.93,z+.5), (hx,H+1.6,z+.5), (hx+.8,H+.93,z+.5), (hx-.8,H+.93,z-.7), (hx,H+1.6,z-.7), (hx+.8,H+.93,z-.7)]
    W.mesh([V_[0],V_[1],V_[4],V_[3]], [(0,1,2,3)], roof_, 'roof', 'shingle', flip_to=(-.6,.7,0)); W.mesh([V_[1],V_[2],V_[5],V_[4]], [(0,1,2,3)], roof_, 'roof', 'shingle', flip_to=(.6,.7,0)); W.mesh([(hx-.62,H+.99,z+.36), (hx+.62,H+.99,z+.36), (hx,H+1.52,z+.36)], [(0,1,2)], wall, 'architecture', 'clapboard', flip_to=(0,0,1)); [W.add(rod((hx,H+1.6,z+.51), (hx+s*.8,H+.93,z+.51), .035, m=5), '#fffaf0') for s in (-1,1)]
    W.door(hx-.28*flip, z+.355, .4, .72, BLUE, y=H); W.window(hx+.3*flip, H+.55, z+.355, .3, .32, flowers=True); W.add(cyl((hx,H+1.2,z+.36), (hx,H+1.2,z+.39), .1), '#ffd76a', res=.5); W.lantern(x+.72*flip, H+.95, z+.45, .085, '#f2a04c'); W.add(rod((x+.72*flip,H+1.05,z+.45), (x+.72*flip,H+1.4,z+.2), .008), '#5a4a58')
    for u in np.linspace(-1.1, 1.1, 9): W.add(rod((x+u,H,z+.82), (x+u,H+.36,z+.82), .018, m=5), '#fffaf0')
    W.add(rod((x-1.12,H+.37,z+.82), (x+1.12,H+.37,z+.82), .028, m=6), '#fffaf0')
    lx = x+.62*flip   # thang leo
    [W.add(rod((lx+q*.17,0,z+1.18), (lx+q*.17,H+.05,z+.88), .026, m=5), '#e0b888') for q in (-1,1)]; [W.add(rod((lx-.17,.18+.19*k,z+1.13-.05*k), (lx+.17,.18+.19*k,z+1.13-.05*k), .02, m=5), '#c89468') for k in range(5)]; W.block(lx, z+1.05, .24, .2)
treehouse(-3.35, -2.35, '#fff0d0', '#4f94a8', 1); treehouse(3.35, -2.35, '#dcf0ec', '#e08068', -1)
# cầu dây treo nối hai nhà
bx = np.linspace(-2.2, 2.2, 15); by = [1.1-.34*math.cos(b/2.2*math.pi/2) for b in bx]
for k in range(14): m = ((bx[k]+bx[k+1])/2, (by[k]+by[k+1])/2); W.box((m[0],m[1],-2.35), (.25,.035,.6), ('#e0b888','#d0a070')[k%2], rot=(0,0,math.degrees(math.atan2(by[k+1]-by[k],.314))))
for e in (-1, 1): W.add(rods([(b,y+.42,-2.35+e*.3) for b, y in zip(bx, by)], .016, 5), '#e8d4a8'); W.add([rod((b,y,-2.35+e*.3), (b,y+.42,-2.35+e*.3), .008, m=3) for b, y in zip(bx, by)], '#e8d4a8')
W.clear(-2.3, 2.3, -2.7, -2.0)
# hai trụ gác lon, đồ chơi dưới gốc cây
for s in (-1, 1): W.add(rod((s*1.3,0,-.5), (s*1.3,.44,-.5), .035, m=7), '#a8785c'); W.add([rod((s*1.3,.43,-.5), (s*1.3-.07,.55,-.5), .018, m=5), rod((s*1.3,.43,-.5), (s*1.3+.07,.55,-.5), .018, m=5)], '#c89468'); W.block(s*1.3, -.5, .09)
W.mark('truA', -1.3, .57, -.5); W.mark('truB', 1.3, .57, -.5)
W.add(rods([(.0,.44,-2.3), (.0,.62,-2.2)], .01), '#e8d4a8') if 0 else None
W.add([hoop((-1.35,.40,-1.75), .19, .062, 'z', 18, 8)], '#4c5a78'); W.add(rod((-1.35,.62,-1.75), (-1.35,1.0,-2.1), .012, m=4), '#e8d4a8')   # xích đu lốp xe
W.bench(.45, -1.55, 1.2, '#4a90b0'); W.crate(-4.95, -.95, .42); can(-5.05, .48, -.95, 20, '#4a9cc0'); can(-4.88, .48, -.9, -10, '#f2b84c'); can(-4.97, .59, -.93, 0, '#e8705c'); W.crate(5.0, -.95, .4, col='#8cc0d0'); W.books(5.0, .4, -.95, 3, .9, True)
W.add([cyl((2.05,0,-1.15), (2.05,.62,-1.15), .03)], '#a8785c', res=.4); W.add([box((2.05,.72,-1.15), .17,.11,.11,.02), cyl((2.05,.80,-1.04), (2.05,.80,-1.26), .115)], '#4a94b0', res=.5); W.box((2.05,.72,-1.035), (.2,.03,.01), '#26384c'); W.box((2.25,.84,-1.15), (.02,.16,.05), '#e8604c'); W.block(2.05, -1.15, .18); W.sign('Nhà cây thì thầm', (-2.6, .74, -.72), 1.15, .3, bg='#458a88', edge='#2f6a70', post=True)
W.bunting((-2.25, 2.05, -1.5), (2.25, 2.05, -1.5), 15, .3); [W.add(rod((s*2.27,1.1,-1.52), (s*2.27,2.1,-1.5), .025, m=5), '#fffaf0') for s in (-1,1)]
W.house(0, -6.6, w=3.6, d=2.8, wh=2.1, rh=3.5, axis='x', wall=('clapboard', '#ffe6c8'), roof=('tiles', '#e08a78'), chimney=(1.0,0)); W.door(.0, -6.6, .8, 1.6, TEAL); [W.window(q*1.15, 1.15, -6.6, .6, .75, shutters='#5a94b8', flowers=True) for q in (-1,1)]
W.fence(-6.8, -3.9, -1.9, -3.9, 'picket'); W.fence(1.9, -3.9, 6.8, -3.9, 'picket'); shr(W, -5.7, -1.9, .42, fl='#f29eb6'); shr(W, 5.8, -1.9, .42, fl='#ffd85a'); shr(W, -1.3, -3.4, .4, fl='#fff0f4'); shr(W, 1.4, -3.4, .4, fl='#c0a0e0'); pt(W, -.75, -1.0, .17, .27, '#3f86a4', fl='#f27a90')
# ── b · căn gác xưởng của ông Bell và anh Watson ở Boston, năm 1876: hai phòng cạnh nhau
W.zone('b')
W.room(0, -.45, w=6.5, d=2.5, h=2.2, wall=('clapboard', '#fbecca'), floor=('deck', '#fff0dc'), roof=('slate', '#7c98b8'), rtype='gable', rh=3.05, side=.55, posts='#4a7c94', beam='#4a7c94', ridge='#5a7898', back_window=[(-2.35, 1.4, .7, .75), (2.45, 1.4, .7, .75)]); zw = -2.91
W.sign('Xưởng của ông Bell 1876', (0, 2.4, -.02), 2.5, .34, bg='#c8584c', edge='#8e3c36')
for q in (-2.0, 2.0):   # cửa sổ mái
    W.box((q,2.72,-1.05), (.8,.62,.7), '#fbecca', 'architecture', 'clapboard'); W.add(extr([(-.52,0),(.52,0),(0,.36)], .82, (q,3.02,-1.03)), '#7c98b8', 'roof'); W.window(q, 2.72, -.69, .42, .4)
W.box((.4,1.12,-2.2), (.12,2.15,1.42), '#a8d0d0', 'architecture', 'plaster'); W.box((.4,1.1,-1.47), (.16,2.2,.1), '#4a7c94', 'trim'); W.block(.4, -2.2, .1, .75)   # vách ngăn hai phòng
W.curtain(-2.35, 1.4, zw, .7, .75, '#e8806a'); W.curtain(2.45, 1.4, zw, .7, .75, '#4a94a8')
W.table(-1.05, -1.65, 1.75, .6, .5, id='banBell', col='#dcae7c', leg='#4a7c94'); W.table(1.75, -1.65, 1.6, .6, .5, id='banWatson', col='#e4c090', leg='#8a5e50')
W.box((-.95,1.45,zw+.02), (1.35,.8,.05), '#a8785c'); W.box((-.95,1.45,zw+.04), (1.24,.69,.05), '#3f6c70'); W.mark('bang', -.95, 1.42, zw+.075); W.add([rod((-1.5,1.42,zw+.07), (-.4,1.42,zw+.07), .004, m=3)], '#8cb4b4'); W.box((-.95,1.03,zw+.06), (.7,.03,.08), '#c89468')
W.shelf(-3.0, -2.72, .5, 1.05, .26, 3, fill='books', col='#c89468'); W.shelf(3.0, -2.72, .5, 1.05, .26, 3, fill='jars', col='#c89468'); rug2(W, -1.2, -1.02, 2.4, .62, '#c86a5c', '#fff2dc', '#4a90a8'); rug2(W, 1.85, -1.02, 1.9, .62, '#5a94b0', '#fff2dc', '#e0a050')
W.hanglamp(-1.05, 1.78, -1.55, '#4a94a8', .3); W.hanglamp(1.75, 1.78, -1.55, '#e8a04c', .3)
W.picture(1.05, 1.62, zw, .42, .34, 'boat', '#8a5e50')
# hình cái tai và cái miệng ông Bell vẽ để nghiên cứu tiếng nói
W.box((1.55,1.42,zw+.02), (.4,.52,.03), '#fff6e4'); W.add([hoop((1.55,1.46,zw+.04), .10, .014, 'z', 16, 5), hoop((1.56,1.45,zw+.04), .055, .010, 'z', 12, 4)], '#c8705c'); W.add(ell((1.56,1.33,zw+.04), .04,.05,.012), '#e8a088', res=.4)
W.wallshelf(1.78, 1.1, zw, .8, 'mix', '#a8785c') if 0 else None
[W.add([cyl((-1.72+.14*k,.55,-1.78), (-1.72+.14*k,.71,-1.78), .055)], '#bfe0ee', res=.42) for k in range(3)]; [W.add([cyl((-1.72+.14*k,.71,-1.78), (-1.72+.14*k,.745,-1.78), .03)], '#5a6480', res=.4) for k in range(3)]; W.add(rods([(-1.72,.74,-1.78), (-1.65,.80,-1.78), (-1.58,.74,-1.78), (-1.51,.80,-1.78), (-1.44,.74,-1.78)], .006), '#e8705c')   # hàng bình pin
W.add([box((2.32,.60,-1.75), .13,.05,.09,.01), cyl((2.25,.60,-1.66), (2.25,.60,-1.60), .035)], '#5a6a94', res=.4); W.add([rod((1.05,.56,-1.8), (1.05,.80,-1.8), .012, m=5), rod((1.01,.80,-1.8), (1.01,.95,-1.8), .010, m=5), rod((1.09,.80,-1.8), (1.09,.95,-1.8), .010, m=5), rod((1.0,.80,-1.8), (1.10,.80,-1.8), .010, m=5)], '#dfe8f0')   # âm thoa
W.add(cyl((2.3,.56,-1.5), (2.3,.565,-1.5), .001), '#ffffff') if 0 else None; [W.add([hoop((2.12,.58+.016*k,-1.85), .055, .009, 'y', 14, 5) for k in range(3)], '#e08a4c')]   # cuộn dây đồng
W.chair(-2.55, -1.45, 35, '#5a86ba'); W.barrel(3.0, -1.35, .18, .42, y=.05); [W.add(cap((2.93+.07*k,.4,-1.35), (2.88+.12*k,.86,-1.4), .02), c, res=.3) for k, c in enumerate(('#fff6e4','#e8d4a8','#fff6e4'))]
W.stoveB = None; W.add([box((-3.0,.36,-1.55), .2,.24,.18,.03)], '#5a6a84', res=.5); W.box((-3.0,.36,-1.36), (.22,.2,.02), '#f2a45c', 'glow'); W.box((-3.0,.36,-1.365), (.22,.2,.02), '#e8904c'); [W.box((-3.0+a*.15,.09,-1.55+b*.12), (.05,.09,.05), '#4a5670') for a in (-1,1) for b in (-1,1)]; W.cyl((-3.0,.6,-1.6), .06, 1.6, '#5a6a84', res=.4); W.block(-3.0, -1.55, .22, .2)
# phố gạch đỏ Boston hai bên và phía sau, tháp chuông, đèn khí
def rowhouse(x, z, w, h, col=BRICKC, dc='#3f7c74', roof_='#8ca4c0', fl=2):
    W.box((x,h/2,z-1.3), (w,h,2.6), col, 'architecture', 'brick'); V_ = [(x-w/2-.06,h,z+.08), (x+w/2+.06,h,z+.08), (x+w/2-.12,h+.7,z-.5), (x-w/2+.12,h+.7,z-.5)]; W.mesh(V_, [(0,1,2,3)], roof_, 'roof', 'slate', [(p[0]/1.7, p[1]/1.7) for p in V_], flip_to=(0,.5,1)); W.box((x,h,z+.06), (w+.2,.12,.2), '#fffaf0', 'trim')
    W.door(x-w/2+.5, z, .62, 1.35, dc, arch=True); W.box((x-w/2+.5,.08,z+.2), (.85,.16,.4), '#e8e0d0', 'stone'); n = max(1, int((w-1.0)/.75))
    for j in range(fl): [W.window(x-w/2+(1.25 if j == 0 else .55)+k*.78, .95+1.12*j, z, .42, .62) for k in range(n if j == 0 else n+1) if x-w/2+(1.25 if j == 0 else .55)+k*.78 < x+w/2-.25]
    W.block(x, z-1.3, w/2+.05, 1.3); W.clear(x-w/2-.1, x+w/2+.1, z-2.7, z+.3)
rowhouse(-5.35, -2.7, 2.7, 2.65); rowhouse(5.35, -2.7, 2.7, 2.65, '#f4c4a4', '#c8584c'); rowhouse(-8.0, -3.4, 2.4, 2.9, '#e8b094', BLUE)
W.lamp(-3.9, -.75, 2.05, '#3f6c84'); W.lamp(3.9, -.75, 2.05, '#3f6c84'); W.box((0,1.1,-14.2), (2.2,2.2,2.0), '#fff4e4', 'architecture', 'clapboard'); W.box((0,3.2,-14.2), (1.1,2.4,1.1), '#fffaf0', 'architecture', 'clapboard'); W.add(cyl((0,4.4,-14.2), (0,7.4,-14.2), .75,.02,n=8), '#7c98b8', 'roof', res=1.0); W.add(cyl((0,3.8,-13.64), (0,3.8,-13.58), .32), '#ffe9b4', res=.6)
for x, w, h, c in ((-5.5,3.4,3.6,'#dca694'), (-9,3.0,3.0,'#e8bca4'), (4.6,3.2,3.3,'#e8bca4'), (8.4,3.4,3.9,'#dca694'), (-2.6,2.2,2.7,'#f0ccb0'), (2.4,2.0,2.9,'#f0ccb0')):
    W.box((x,h/2,-12.6), (w,h,1.4), c, 'architecture', 'brick'); W.box((x,h+.05,-12.55), (w+.2,.14,1.5), '#8ca4c0', 'trim'); W.box((x+w*.3,h+.4,-12.6), (.35,.8,.35), '#c88a78', 'trim'); [W.box((x-w/2+.5+k*.7,yy,-11.88), (.34,.5,.03), '#ffe2a4' if (k+j)%3 else '#8cb4d8', 'trim') for k in range(int((w-.5)/.7)) for j, yy in enumerate((h-.7, h-1.7))]
W.clear(-10.6, 10.2, -13.5, -11.7); pt(W, -3.55, -.35, .18, .28, '#3f86a4', fl='#f27a90'); pt(W, 3.55, -.35, .18, .28, '#3f86a4', fl='#ffd85a'); brl(W, 5.0, -1.4, .2, .44, '#8a9cb0'); W.crate(4.55, -1.5, .4); W.bench(-5.3, -1.35, 1.2, '#4a88a4')
# ── c · tổng đài năm 1878: phòng bảng cắm dây, cột điện thoại đầy dây, phố có tiệm bánh
W.zone('c')
W.room(-.75, -.45, w=4.5, d=2.4, h=2.25, wall=('clapboard', '#e4f0e6'), floor=('floortile', '#fbeed8'), roof=('tiles', '#d87860'), rtype='shed', side=.58, posts='#fffaf0', beam='#4a8494', back_window=[]); zw = -2.81
W.sign('Tổng đài điện thoại 1878', (-.75, 2.5, .02), 2.5, .34, bg='#458a88', edge='#2f6a70')
W.box((-.75,.42,-2.45), (2.0,.72,.5), '#b8805a'); [W.box((-.75+q*.64,.42,-2.19), (.52,.5,.02), '#cf9a70') for q in (-1,0,1)]; W.box((-.75,.80,-2.32), (2.1,.05,.74), '#d8a878'); W.mark('bangDien', -.75, .825, -2.55); W.block(-.75, -2.4, 1.05, .4)   # bàn trực
W.window(-2.45, 1.45, -2.85, .62, .78); W.curtain(-2.45, 1.45, zw, .62, .78, '#f2b84c'); W.window(.98, 1.45, -2.85, .62, .78); W.curtain(.98, 1.45, zw, .62, .78, '#f2b84c'); W.clock(.42, 1.98, zw, .15, '#c8584c')
W.shelf(-2.6, -2.62, .62, .82, .26, 2, fill='boxes', col='#d8a878'); W.shelf(1.15, -2.62, .62, .82, .26, 2, fill='books', col='#d8a878'); rug2(W, -.75, -1.15, 2.9, .75, '#4a94a8', '#fff2dc', '#e8806a'); W.hanglamp(-1.65, 1.8, -1.5, '#e8806a', .32); W.hanglamp(.15, 1.8, -1.5, '#e8806a', .32)
for q in (-1.35, -.15): y = .05; W.cyl((q,y,-1.65), .035, .36, '#5a6480', res=.4); W.cyl((q,y+.36,-1.65), .17, .05, '#c8584c', res=.5); W.cyl((q,y,-1.65), .15, .03, '#5a6480', res=.45)   # ghế xoay
vz(W, 1.15, .87, -2.6, '#5a9cb4', '#f27a90', 1.1); W.books(-2.6, .87, -2.6, 3, .9, True)
def wallphone(x, y, z, yaw=0):   # máy điện thoại gỗ treo tường, kiểu riêng của truyện
    W.add([box((0,0,.05), .13,.22,.05,.015)], '#b8805a', at=(x,y,z), yaw=yaw, res=.5); W.add([box((0,-.23,.10), .15,.018,.09,.006)], '#8a5e50', at=(x,y,z), yaw=yaw); W.add([ell((q*.055,.145,.105), .036,.036,.022) for q in (-1,1)], '#f2c45c', at=(x,y,z), yaw=yaw, res=.45); W.add([cyl((0,.0,.09), (0,.03,.20), .022,.052)], '#3f5070', at=(x,y,z), yaw=yaw, res=.5); W.add([cyl((-.17,-.02,.06), (-.17,.12,.06), .036,.026), cyl((-.17,-.06,.06), (-.17,-.02,.06), .02)], '#3f5070', at=(x,y,z), yaw=yaw, res=.45); W.add(rods([(-.17,-.06,.06), (-.19,-.26,.08), (-.08,-.30,.08), (-.03,-.21,.06)], .008), '#3f5070', at=(x,y,z), yaw=yaw); W.add(rods([(.13,.02,.05), (.19,.02,.05), (.19,-.05,.05)], .012), '#5a6480', at=(x,y,z), yaw=yaw)
# tiệm bánh ở phố bên, có máy điện thoại ngoài hiên
rowhouse(4.2, -2.75, 2.9, 2.6, '#f4c0a4', TEAL, fl=2); W.awning(4.6, 1.72, -2.7, 1.9, .5, '#e8705c', '#fffaf0', .2, 8); W.box((4.75,.92,-2.68), (1.35,.95,.06), '#9cd0ec', 'trim'); W.box((4.75,.62,-2.6), (1.3,.04,.16), '#c89468'); [W.add([ell((4.25+.25*k,.70,-2.58), .10,.055,.06)], ('#e8b070','#d8925c','#f2c88c')[k%3], res=.42) for k in range(5)]; W.sign('Tiệm bánh', (4.6, 1.98, -2.62), 1.15, .28, bg='#c8584c', edge='#8e3c36')
W.box((2.45,.75,-1.5), (.5,1.5,.1), '#c89468', 'wood'); W.box((2.45,1.56,-1.42), (.66,.06,.42), '#4a8494'); wallphone(2.45, 1.0, -1.45); W.block(2.45, -1.5, .3, .12)
rowhouse(-5.4, -2.9, 2.8, 2.75, '#e8b094', '#c8584c'); rowhouse(7.4, -3.2, 2.6, 2.9, '#e8b8a0', BLUE)
# cột điện thoại nhiều xà ngang, chùm dây, chim đậu
P_ = [(-7.6,-1.75), (-3.55,-1.75), (6.1,-1.6), (1.95,-6.4)]
def pole(x, z, h=3.7): W.add(rod((x,0,z), (x,h,z), .07, .05, m=7), '#a07860'); [W.box((x,h-.22-.3*k,z), (1.0-.12*k,.07,.07), '#b88c6c') for k in range(3)]; W.add([ell((x+q*(.44-.06*k),h-.15-.3*k,z), .03,.04,.03) for k in range(3) for q in (-1,-.5,.5,1)], '#8cd0d8', res=.25); W.block(x, z, .1); W.clear(x-.12, x+.12, z-.12, z+.12)
def wires(a, b, h=3.7):
    for k in range(3):
        for q in (-1, -.5, .5, 1): u = q*(.44-.06*k); p, r = (a[0]+u,h-.11-.3*k,a[1]), (b[0]+u,h-.11-.3*k,b[1]); W.add(rods([(p[0]+(r[0]-p[0])*t, p[1]-.28*math.sin(math.pi*t), p[2]+(r[2]-p[2])*t) for t in np.linspace(0,1,7)], .006, 3), '#5a6480', bake=False)
[pole(x, z) for x, z in P_]; wires(P_[1], P_[3]); wires(P_[3], P_[2]); wires(P_[0], P_[1])
for x, y, z in ((-5.9,3.30,-1.75), (-5.6,3.29,-1.75), (3.1,3.3,-5.3), (4.7,3.33,-3.0)): W.add([ell((x,y+.06,z), .07,.055,.05), ball((x+.06,y+.115,z), .038)], '#5a94c0', res=.4); W.add(rod((x-.05,y+.05,z), (x-.15,y+.03,z), .018, .012, m=5), '#4a7ca8'); W.add(rod((x+.09,y+.115,z), (x+.13,y+.11,z), .010, .002, m=4), '#f2a04c')
W.box((1.6,1.9,-13.6), (1.8,3.8,1.8), '#e8bca4', 'architecture', 'brick'); W.box((1.6,4.3,-13.6), (1.3,1.1,1.3), '#fffaf0', 'architecture', 'plaster'); W.add(cyl((1.6,4.85,-13.6), (1.6,6.6,-13.6), 1.05,.02,n=4), '#5a8c94', 'roof', res=1.0); W.add(cyl((1.6,4.3,-12.94), (1.6,4.3,-12.88), .42), '#fff2c8', res=.6); W.add([rod((1.6,4.3,-12.86), (1.6,4.6,-12.86), .025), rod((1.6,4.3,-12.86), (1.8,4.22,-12.86), .025)], '#4c465c'); W.clear(.6, 2.6, -14.6, -12.6)
W.lamp(3.32, -.8, 2.05, '#3f6c84'); W.bench(-5.2, -1.6, 1.25, '#4a88a4'); pt(W, 1.75, -.35, .19, .3, '#3f86a4', fl='#f27a90'); pt(W, -3.25, -.35, .19, .3, '#3f86a4', fl='#ffd85a'); W.barrel(5.75, -2.0, .2, .46); basket(W, 3.35, -2.0, .2, .22, fill='#e8b070'); shr(W, -6.7, -1.2, .4, fl='#f29eb6'); shr(W, 6.6, -1.3, .4, fl='#fff0f4'); W.tree(9.0, -3.0, 1.1)
_t = W.tree; W.tree = lambda x, z, s=1.0, kind='round', y=None: None if (-10 < W.x0+x < 10 and -13.5 < z < -4) or 13.4 < W.x0+x < 16.4 and z > -14 else _t(x, z, s, kind, y)
W.zone('all', 0); W.orchard(n=5); W.forest(density=.7); W.mountains('low', amp=1.3); skyline(W, z=-58, n=18, hmin=3, hmax=6, roofs=('#dca694','#b4c0dc'))
slim(W, 1.1); os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
