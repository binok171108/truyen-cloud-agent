import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
AX, BX, CX = -13.4, 0, 13.6
W = World('/home/user/book/ch32', zones=dict(a=AX, b=BX, c=CX), theme='coast', seed=32, path='board')
small(W)
def _gray(orig=W._path):   # weathered grey-blue boards for the whole walk
    m = W.mesh; W.mesh = lambda V, F, c, *a, **k: m(V, F, '#c8d6f2' if isinstance(c, str) and c == '#ffffff' else c, *a, **k); orig(); W.mesh = m
W._path = _gray
BLUE = '#3c7ea8'; TEAL = '#3a8a96'; RED = '#c8504a'; CREAM = '#fff6e6'
def pierposts(x0, x1, z=1.0, step=1.35):
    W.box(((x0+x1)/2,-.05,z+.0), (x1-x0,.13,.08), '#9a7458', 'wood')
    for x in np.arange(x0+.3, x1, step): W.cyl((float(x),-.8,z+.05), .075, .98, '#b08a68', prof='wood', res=.35); W.cyl((float(x),.15,z+.05), .08, .04, '#fffaf0', res=.35)
def crate2(x, z, s, y=None, c='#e0b880', yaw=0): y = W._floor(x, z) if y is None else y; W.add(box((0,s/2,0), s/2,s/2,s/2,.02), c, at=(x,y,z), yaw=yaw, res=.3); W.add([box((0,s*q,s/2+.004), s/2,s*.07,.008,.003) for q in (.12,.88)]+[box((s*q,s/2,s/2+.003), s*.06,s*.4,.007,.003) for q in (-.42,.42)], '#93a0c0', at=(x,y,z), yaw=yaw, res=.2); y < .3 and W.block(x, z, s/2)
def coil(x, z, r=.17, y=None, c='#e8cc94'): y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.45,0), (r,.0), (r*1.05,.03), (r*.96,.055), (r*1.0,.085), (r*.92,.11), (r*.94,.14), (r*.8,.155), (r*.45,.15), (r*.4,.03)], (x,y,z), n=16), c, res=.6)
# ════ a · Bến Sương
W.zone('a')
W.water(-6.4, 5.6, -13, -.25, y=-.16, shore=1.2); W.water(-6.4, 5.6, 1.12, 4.8, y=-.16, shore=1.2)
pierposts(-6.9, 6.2)
W.pier(-3.3, 3.9, -3.0, -.1, y=.03, col='#c8d6f2', posts=False); [W.cyl((x,-.8,-3.02), .075, .98, '#b08a68', prof='wood', res=.3) for x in np.arange(-3.1, 4, 1.2)]
# keeper's hut with an open porch, round window, fog bell in its own frame
W.room(1.95, -.95, w=2.9, d=1.75, h=2.05, wall=('clapboard', '#e4f2f0'), floor=('deck', '#ffffff'), roof=('shingle', '#e07a62'), rtype='gable', rh=2.95, side=.6, posts='#fffaf0', beam=BLUE, ridge='#b8584a', oh=.34, fy=.06, wain='#3f7ca6')
zw = -2.66; W.sign('Bến Sương', (1.95, 2.18, -.56), 1.45, .32, bg=BLUE, edge='#2c5f80'); W.add(cyl((1.25,1.35,zw), (1.25,1.35,zw+.06), .34), '#fffaf0', 'trim', res=.7); W.add(cyl((1.25,1.35,zw+.02), (1.25,1.35,zw+.075), .27), '#a8d8ec', 'trim', res=.7); W.box((1.25,1.35,zw+.08), (.54,.035,.02), '#fffaf0'); W.box((1.25,1.35,zw+.08), (.035,.54,.02), '#fffaf0')
W.shelf(2.85, -2.48, .8, 1.3, .24, 3, fill='mix', col='#e8c08c'); W.picture(2.05, 1.55, zw, .5, .4, 'boat'); lifering(W, 2.1, 1.02, zw+.07, .17); W.table(1.55, -2.0, 1.15, .45, .52, col='#e8c08c', leg='#fffaf0'); W.teaset(1.35, .58, -2.0, '#7ab8c8'); W.books(1.9, .58, -2.02, 3, .9, True); rug2(W, 1.95, -1.35, 1.9, .5, '#5aa0b8', '#fff2dc', '#ef8a6c'); W.hanglamp(2.4, 1.62, -1.6, '#f2b84c', .3)
[W.add([cap((x,1.72,-.72), (x,1.62,-.72), .008), ell((x,1.5,-.72), .10,.12,.10)], '#7cc4b4', res=.4) for x in (.72,3.18)]; [W.add(ell((x,1.5,-.72), .103,.05,.103), '#fff0b0', 'glow', res=.4) for x in (.72,3.18)]
bx, bz = -.55, -2.2; W.add([cap((bx+s*.42,.03,bz), (bx+s*.30,1.75,bz), .045) for s in (-1,1)]+[cap((bx-.42,1.72,bz), (bx+.42,1.72,bz), .045), cap((bx-.37,.85,bz),(bx+.37,.85,bz), .03)], '#eaf2f4', 'wood', res=.4); W.add(lathe([(.0,.33), (.08,.31), (.13,.2), (.16,.06), (.20,0), (.17,.0), (0,.04)], (bx,1.26,bz)), metal('#e8b444','#fff2b8','#a8743c'), res=.6); W.ball((bx,1.24,bz), .045, '#8a6248', res=.35); W.add(cap((bx,1.22,bz), (bx,.98,bz+.02), .012), '#f4e4c0', res=.3); W._roof(bx-.5, bx+.5, bz+.28, bz-.28, 1.78, 2.12, 'x', .1, 'shingle', '#4a96b0', ridge=BLUE); W.block(bx, bz, .45, .12)
# rowing boats, nets, baskets, lamps, buoys
def rowboat(x, z, L=1.9, c='#e0604c', c2='#fff4e0', yaw=0, y=-.12, s=1.0):
    n, m = 12, 6; V_, F_ = [], []
    for i in range(n+1):
        u = i/n*2-1; w = .36*(1-abs(u)**2.6)+.02; top = .30+.13*u*u
        for j in range(m+1): a = math.pi*j/m; V_.append((u*L/2, .02+top-math.sin(a)*(top-.0+.02), math.cos(a)*w))
    F_ = [(i*(m+1)+j, i*(m+1)+j+1, (i+1)*(m+1)+j+1, (i+1)*(m+1)+j) for i in range(n) for j in range(m)]; cy, sy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); T = lambda p, k=1.0: (x+s*(p[0]*cy+p[2]*sy)*k+(1-k)*0, y+s*p[1], z+s*(-p[0]*sy+p[2]*cy))
    band = lambda P, nn: np.where((P[:,1]-y > .27*s)[:,None], hexrgb(c2), hexrgb(c)); ob = W.mesh([T(p) for p in V_], F_, band, 'prop', smooth_=True, bake=False); W.mesh([T(p) for p in V_], [tuple(reversed(f)) for f in F_], lambda P, nn: mix('#d8a878', '#f4d8a8', ss(P[:,1]-y, .0, .35)), 'prop', smooth_=True, bake=False)
    W.add([box((q*L*.22,.23,0), .07,.018,.30,.008) for q in (-1,.6)], '#c89468', at=(x,y,z), yaw=yaw, scale=s, res=.3); W.add([cap((-.1,.34,.1*q), (.75,.36,.16*q), .016) for q in (-1,1)]+[box((.84,.36,.17*q), .10,.012,.05,.008) for q in (-1,1)], '#f0d4a0', at=(x,y,z), yaw=yaw, scale=s, res=.3)
rowboat(-1.75, -3.65, 2.1, '#e0604c', yaw=8); rowboat(-4.35, -1.35, 1.9, '#3f98a8', yaw=-18); rowboat(4.9, -4.6, 1.8, '#f2b84c', yaw=14)
W.lamp(-2.95, -.35, 1.75, '#3f7c98'); W.lamp(3.75, -.4, 1.75, '#3f7c98'); crate2(-2.75, -2.55, .46, yaw=8, c='#4a86b0'); crate2(-2.3, -2.66, .36, c='#8cc0d0', yaw=-12); crate2(-2.66, -2.55, .3, y=.49, c='#f2c890', yaw=20); coil(-1.65, -2.6); coil(3.55, -2.75, .15)
for x, z, c in ((-3.05,-1.35,'#e0604c'), (-2.95,-1.72,'#f2b84c'), (3.65,-1.35,'#e0604c')): buoy(W, x, z, .03, .9, c)
W.add([cap((-2.0,.03,-2.9), (-1.92,1.3,-2.92), .03), cap((-.98,.03,-2.9), (-1.05,1.3,-2.92), .03), cap((-2.0,1.25,-2.92), (-.98,1.25,-2.92), .02)], '#b08a68', 'wood', res=.35); W.add([cap((-1.95+.1*k,1.24,-2.9), (-1.9+.1*k+(.1 if k<9 else 0),.55+.12*math.sin(k*1.1),-2.88), .006) for k in range(10)]+[cap((-1.93,1.1-.17*k,-2.89), (-1.03,1.1-.17*k-.02,-2.89), .006) for k in range(4)], '#5ab0b4', res=.15); [W.ball((-1.85+.22*k,.56+.1*math.sin(k*2),-2.86), .05, ('#f2b84c','#e0604c')[k%2], res=.28) for k in range(4)]
buoy(W, -3.4, -6.2, -.12, 1.8, '#e0604c'); buoy(W, 3.2, -7.4, -.12, 1.7, '#f2b84c'); buoy(W, .6, -5.2, -.12, 1.5, '#3f98a8')
# lighthouse on its own rock
lx, lz = -3.3, -8.2; W.clay([([ell((0,.1,0), 1.35,.55,.95), ell((-.9,.05,.3), .6,.4,.5), ell((.95,.0,.25), .55,.35,.5)], lambda P, n: mix('#7e90b4','#e8e0d8', ss(n[:,1]+nz3(P,3)*.4, -.5, .8)))], (lx,-.2,lz), 0, voxel=.1, tris=420, prof='stone', clay_amp=.04)
def lhc(P, n): t = P[:,1]; return np.where(((t > 1.05) & (t < 1.65) | (t > 2.25) & (t < 2.75))[:,None], hexrgb('#4a96b8'), hexrgb('#fffaf2'))
prof = [(.56,0)]+[(.54-.018*k,.2+.2*k) for k in range(15)]; W.add(lathe([(0,0)]+prof+[(0,3.05)], (lx,.25,lz), n=18), lhc, 'architecture', res=.7); W.cyl((lx,3.05,lz), .40, .08, '#3f6c8c', res=.5); W.cyl((lx,3.12,lz), .22, .42, '#ffe9a8', res=.5); W.add(cyl((lx,3.14,lz), (lx,3.52,lz), .225), '#fff0b0', 'glow', res=.5); W.add(lathe([(.34,0), (.30,.05), (0,.36)], (lx,3.54,lz)), '#e0604c', 'trim', res=.5); W.box((lx,.75,lz+.54), (.3,.55,.06), BLUE, 'trim'); W.box((lx,1.95,lz+.42), (.18,.26,.05), '#8cc0dc', 'trim'); W.mark('haidang', lx, 3.3, lz+.3)
for x, z, r in ((5.3,-6.6,.7), (-5.9,-4.6,.5), (.9,-9.6,.8)): W.clay([([ell((0,.1,0), r,r*.5,r*.7), ell((r*.7,.0,.1), r*.5,r*.35,r*.5)], lambda P, n: mix('#7e90b4','#e4dcd8', ss(n[:,1]+nz3(P,3)*.4, -.5, .8)))], (x,-.2,z), 30, voxel=.09, tris=260, prof='stone', clay_amp=.04)
W.house(-7.5, -2.4, w=2.5, d=2.3, wh=1.8, rh=3.1, wall=('clapboard','#ffeccc'), roof=('shingle','#4a96b0'), ridge=BLUE); W.door(-7.1, -2.4, .62, 1.35, BLUE); W.window(-8.0, 1.05, -2.4, .5, .55, shutters='#ef8468', glow=True); pt(W, -6.65, -2.0, .18, .28, '#3f86a4', fl='#f27a90')
# ════ b · nhà vườn của ông Thẩm Quát
W.zone('b')
W.paving(-2.3, 3.2, -.62, -.12, 'paving', '#e8ecee')
W.room(.35, -.62, w=4.5, d=2.35, h=2.1, wall=('plaster','#fdf6e8'), floor=('deck','#ffffff'), roof=('curvedtile','#5a84a0'), rtype='gable', rh=3.1, curve_=.6, side=.55, posts='#b8584a', beam='#b8584a', ridge='#3f6884', oh=.42)
zw = -2.93; W.sign('Mộng Khê', (.35, 2.2, -.16), 1.3, .33, bg='#3f6c84', edge='#2c4e64', fg='#ffe6a8')
# round window with bamboo behind, scrolls, shelves of books, long desk
wx = -.72; W.add(cyl((wx,1.3,zw), (wx,1.3,zw+.05), .50), '#b8845c', 'trim', res=.9); W.add(cyl((wx,1.3,zw+.02), (wx,1.3,zw+.065), .43), grad('#a8dce8','#eafaf4', .9, 1.75), 'trim', res=.9); W.add([cap((wx-.2+.17*k,.92,zw+.07), (wx-.24+.2*k,1.68,zw+.07), .016) for k in range(3)], '#6fae5c', res=.3); W.add([ell((wx-.22+.14*k,1.18+.13*(k%4),zw+.075), .085,.016,.006,(0,0,(-1)**k*28)) for k in range(5)], '#4f9a54', res=.25)
def hangscroll(x, y, z, w=.42, h=.95, kind='nui'):
    W.box((x,y,z+.012), (w,h,.016), '#6a94a8'); W.box((x,y,z+.022), (w*.82,h*.80,.012), '#fffaf0'); W.add([cyl((x-w*.56,y+s*h/2,z+.02), (x+w*.56,y+s*h/2,z+.02), .02) for s in (-1,1)], '#a8644c', res=.35)
    if kind == 'nui': W.add([extr([(-.15,0), (-.05,.26), (.02,.12), (.08,.2), (.16,0)], .006, (x,y-.22,z+.03)), extr([(-.16,0), (-.09,.12), (.0,.03), (.1,.1), (.16,0)], .006, (x,y-.33,z+.034))], '#8cb0b8', res=.4); W.add(ell((x+.08,y+.22,z+.03), .035,.035,.006), '#e0604c', res=.35)
    else: W.add([cap((x-.02+.05*c,y+.28-.085*k,z+.03), (x+.012+.05*c,y+.25-.085*k,z+.03), .009) for c in (-2,0,2) for k in range(7)], '#4a4a6c', res=.2)
hangscroll(.28, 1.32, zw); hangscroll(.80, 1.32, zw, kind='chu'); W.shelf(1.72, -2.74, 1.0, 1.65, .27, 4, fill='books', col='#c8946c'); W.table(.1, -1.75, 2.35, .66, .56, id='banHoc', col='#c88c64', leg='#3f7488'); ty = .61
W.add([cyl((1.03,ty,-1.88), (1.03,ty+.14,-1.88), .05)], '#5a9cb4', res=.5); W.add([cap((1.03+.012*k,ty+.12,-1.88), (1.03+.035*k,ty+.33,-1.89), .008) for k in (-1,0,1)], '#b8845c', res=.3); W.add([cyl((-.93,ty+.03+.05*(k//2),-1.98+.06*(k%2)), (-.63,ty+.03+.05*(k//2),-1.98+.06*(k%2)), .026) for k in range(3)], '#fff4dc', res=.4)
rug2(W, .35, -1.05, 2.8, .55, '#c86a5c', '#fff2dc', '#4a90a8'); [W.lantern(x, 1.78, -.38, .11, '#ef7a62') for x in (-1.6, 2.3)]; vz(W, 1.72, 1.72, -2.72, '#5a9cb4', '#f29eb6', 1.0)
W.add(lathe(curve([(.0,.0), (.16,.0), (.24,.2), (.2,.42), (.13,.5), (.16,.54), (0,.52)], 3), (-1.62,.05,-2.45)), lambda P, n: np.where((np.abs(P[:,1]-.3) < .05)[:,None], hexrgb('#4a86b8'), hexrgb('#f8fbff')), res=.6); W.add([cap((-1.62,.55,-2.45), (-1.62+.16*math.cos(k*1.3),1.2+.07*(k%3),-2.45+.1*math.sin(k*1.3)), .01) for k in range(5)], '#8a6650', res=.25); W.add([ell((-1.62+.16*math.cos(k*1.3)*t,.55+(.65+.07*(k%3))*t,-2.45+.1*math.sin(k*1.3)*t+.02), .04) for k in range(5) for t in (.62,.82,1.0)], '#f8a4bc', res=.22)
# white garden wall with a moon gate, scholar rock, bamboo
mx, mz, R = -3.95, -1.75, .78; hw, H = 1.45, 1.95; cyy = .92; V_, F_ = [], []; n = 32
for k in range(n):
    a = 2*math.pi*k/n; c, s = math.cos(a), math.sin(a); t = min((hw/abs(c)) if abs(c) > 1e-6 else 9, ((H-cyy) if s > 0 else cyy)/abs(s) if abs(s) > 1e-6 else 9); V_ += [(mx+c*R, cyy+s*R, mz), (mx+c*t, cyy+s*t, mz)]
CR = [(mx+q*hw, yy, mz) for q, yy in ((1,H), (-1,H), (-1,0), (1,0))]; F_ = [(2*k, 2*k+1, 2*((k+1)%n)+1, 2*((k+1)%n)) for k in range(n)]
W.mesh(V_, F_, '#fffaf0', 'architecture', 'plaster', flip_to=(0,0,1)); [W.mesh([c0, V_[2*i+1], V_[2*j+1]], [(0,1,2)], '#fffaf0', 'architecture', 'plaster', flip_to=(0,0,1)) for c0 in CR for i in range(n) for j in ((i+1)%n,) if (abs(V_[2*i+1][0]-c0[0]) < 1e-4 and abs(V_[2*j+1][1]-c0[1]) < 1e-4) or (abs(V_[2*j+1][0]-c0[0]) < 1e-4 and abs(V_[2*i+1][1]-c0[1]) < 1e-4)]
W.add(ring((mx,cyy,mz+.02), R, .055, axis='z', n=28), '#8ca4b4', 'stone', res=.4); W._roof(mx-hw-.05, mx+hw+.05, mz+.16, mz-.22, H, H+.26, 'x', .1, 'curvedtile', '#5a84a0', ridge='#3f6884', trimcol='#3f6884'); W.block(mx-1.12, mz, .34, .1); W.block(mx+1.12, mz, .34, .1); W.clear(mx-hw, mx+hw, mz-.3, mz+.2); W.paving(mx-.5, mx+.5, mz-2.2, -.1, 'paving', '#e8ecee')
def scholar(x, z, s=1.0, sd=3):
    q = random.Random(sd); W.clay([([ell((q.uniform(-.16,.16), .18+.22*k, q.uniform(-.08,.08)), .30-.03*k, .2, .22, (0,0,q.uniform(-30,30))) for k in range(6)]+[ell((.22,.75,.02), .14,.2,.12), ell((-.24,.45,.02), .14,.16,.12)], lambda P, n: mix('#7488b0','#f0eae6', ss(n[:,1]*.5+n[:,2]*.4+nz3(P,5)*.5, -.5, .8)))], (x,0,z), 0, s, voxel=.035, tris=560, prof='stone', clay_amp=.03, seed=sd, strokes=lambda o: [crease(o, [(.02,.3,.3), (.05,.6,.3), (-.05,.95,.3)], .06, .04)]); W.block(x, z, .32*s)
scholar(-2.45, -1.55, .92); scholar(5.35, -1.25, .8, 8); bam(W, -5.75, -2.2, .8); bam(W, -2.75, -3.3, .85); bam(W, -4.6, -4.2, .8)
# lotus pond, stone bridge, willow, small tower
W.water(3.55, 7.0, -6.2, -1.75, y=-.12, shore=.7)
for x, z, s in ((4.2,-2.3,1), (4.75,-2.9,1.1), (5.6,-2.5,.9), (6.1,-3.4,1), (4.4,-3.6,1)):
    W.add([ell((x+.18*k*s,-.08,z+.12*((k*2)%3-1)), .17*s,.012,.15*s) for k in range(2)], '#4fae74', res=.4)
for x, z in ((4.35,-2.42), (5.45,-2.75), (4.7,-3.4)): W.add([ell((x+math.cos(a)*.06,.06,z+math.sin(a)*.06), .045,.085,.03,(0,-math.degrees(a),-28)) for a in np.arange(0,6.28,1.05)], '#f8a4c0', res=.28); W.ball((x,.06,z), .035, '#ffd870', res=.25); W.cyl((x,-.12,z), .012, .16, '#4f9a58', res=.2)
def stonebridge(x0, x1, z, w=.8, rise=.5):
    n = 10; X = np.linspace(x0, x1, n); Y = lambda x: .0+rise*math.sin(math.pi*(x-x0)/(x1-x0))
    for a, b in zip(X[:-1], X[1:]): W.box(((a+b)/2, (Y(a)+Y(b))/2, z), ((b-a)*1.06,.09,w), '#e8e8ec', 'stone', rot=(0,0,math.degrees(math.atan2(Y(b)-Y(a), b-a))))
    for s in (-1,1): W.add([cyl((a,Y(a)+.30,z+s*w/2), (b,Y(b)+.30,z+s*w/2), .035) for a, b in zip(X[:-1], X[1:])], '#d0d8e0', 'stone', res=.25); [W.cyl((x,Y(x),z+s*w/2), .035, .36, '#f4f4f4', prof='stone', res=.3) for x in X[::3]]
stonebridge(3.4, 6.8, -4.4)
def willow(x, z, s=1.0):
    y = W.h(W.x0+x, z); r = W.rs; W.add([cyl((x,y-.1,z), (x-.12*s,y+1.0*s,z), .15*s,.11*s), cyl((x-.12*s,y+1.0*s,z), (x+.15*s,y+2.0*s,z), .11*s,.07*s)], '#8a6e60', 'wood', res=.35); T_ = (x+.1*s, y+2.1*s, z); V_, F_ = [], []
    for k in range(26):
        a = k*2.4; d = (.25+.75*((k*7)%10)/10)*1.05*s; L = r.uniform(.9,1.6)*s; tx, tz = T_[0]+math.cos(a)*d, T_[2]+math.sin(a)*d*.6; ty = T_[1]+.32*s-(d/s)**2*.28*s; w = .085*s; b = len(V_)
        for j in range(4): t = j/3; V_ += [(tx-w*(1-t*.75),ty-L*t,tz+.05*math.sin(t*3)), (tx+w*(1-t*.75),ty-L*t,tz+.05*math.sin(t*3))]
        F_ += [(b+2*j,b+2*j+1,b+2*j+3,b+2*j+2) for j in range(3)]
    W._two(V_, F_, lambda P, n: mix('#4c9a5c','#c4e87c', ss(P[:,1]-y+nz3(P,5)*.3, .8*s, 2.3*s))); W.add(ell((T_[0],T_[1]+.12*s,z), .95*s,.36*s,.6*s), lambda P, n: mix('#5cac60','#d0ec84', ss(n[:,1]+nz3(P,4)*.4, -.4, .9)), 'foliage', res=.5, bake=False); W.block(x, z, .2)
willow(3.35, -3.3, 1.05); willow(6.9, -2.1, .85)
tx, tz = 1.6, -8.8; ty0 = W.h(tx, tz)-.1
for k in range(3): s = 1-.2*k; W.box((tx,ty0+.55+1.0*k,tz), (1.9*s,.95,1.5*s), CREAM, 'architecture'); [W.box((tx+q*.45*s,ty0+.55+1.0*k,tz+.76*s), (.34*s,.5,.03), '#b8584a', 'trim') for q in (-1,1)]; W._roof(tx-1.0*s, tx+1.0*s, tz+.8*s, tz-.8*s, ty0+1.02+1.0*k, ty0+1.45+1.0*k, 'x', .28, 'curvedtile', '#5a84a0', curve_=.35, ridge='#3f6884', trimcol='#b8584a')
W.clear(tx-1.4, tx+1.4, tz-1.2, tz+1); pt(W, -2.15, -.4, .19, .3, '#3f86a4', fl='#f8a4c0'); pt(W, 2.95, -.42, .19, .3, '#3f86a4', fl='#ffd85a'); W.bench(4.0, -.95, .9, '#c8946c', back=False); W.rock(3.35, -1.75, .2); W.rock(4.9, -1.55, .24); W.rock(6.4, -1.6, .26); shr(W, -5.0, -1.2, .36, fl='#f29eb6'); shr(W, 6.15, -.85, .34, fl='#f8c0d0')
# ════ c · thuyền buồm thời Tống giữa biển đêm
W.zone('c')
W.water(-7.0, 9.5, -14, -.2, y=-.16, shore=1.1); W.water(-7.0, 9.5, 1.12, 4.8, y=-.16, shore=1.1); pierposts(-7.4, 9.0)
DY = .28; Yt = lambda x: .44+1.05*max(0,(-x-2.9)/2.1)**1.8+1.15*max(0,(x-3.2)/1.9)**1.8; Yb = lambda x: -.35+.8*max(0,(-x-3.3)/1.7)**1.5+.55*max(0,(x-3.8)/1.3)**1.5; ZC = -1.72; HB = lambda x: 1.44*(1-max(0,(-x-2.6)/2.4)**2*.92)*(1-max(0,(x-3.6)/1.5)**2*.45)
XS = np.linspace(-5.0, 5.1, 30)
def hullc(P, n):
    x = P[:,0]-CX; t = np.array([(yy-Yb(a))/(Yt(a)-Yb(a)) for a, yy in zip(x, P[:,1])]); c = mix('#8a5648','#c8845c', ss(np.sin(t*24), -.6, .8)); c = np.where((t > .80)[:,None], hexrgb('#d8604c'), c); c = np.where(((t > .62) & (t <= .80))[:,None], hexrgb('#fff0d0'), c); return np.where((t > .965)[:,None], hexrgb('#3f7488'), c)
for sd in (1, -1):
    V_ = [(x, Yb(x)+(Yt(x)-Yb(x))*j/9, ZC+sd*HB(x)*(.86+.14*(j/9)**.6)) for x in XS for j in range(10)]; F_ = [(i*10+j, i*10+j+1, i*10+j+11, i*10+j+10) for i in range(len(XS)-1) for j in range(9)]
    W.mesh(V_, F_, hullc, 'prop', smooth_=True, flip_to=(0,0,sd), bake=False); W.mesh([(a,b,c-sd*.05) for a,b,c in V_], F_, lambda P, n: mix('#a8705a','#dca47c', ss(P[:,1], .1, 1.2)), 'prop', smooth_=True, flip_to=(0,0,-sd), bake=False)
    W.add([cyl((a,Yt(a)+.02,ZC+sd*HB(a)), (b,Yt(b)+.02,ZC+sd*HB(b)), .045) for a, b in zip(XS[:-1], XS[1:])], '#e8b480', 'prop', res=.22, bake=False)
W.mesh([(x, DY, ZC+q*(HB(x)-.05)) for x in XS[4:-1] for q in (1,-1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(XS)-6)], '#ffffff', 'wood', 'deck', flip_to=(0,1,0)); W.deck(-3.6, 4.5, ZC-1.35, ZC+1.34, DY); W.clear(-5, 5.2, -3.4, -.1)
W.add([ell((-4.05,.62,ZC+HB(-4.05)*.97+.05), .20,.17,.03,(0,-26,0)) ], '#fffaf0', res=.6); W.add(ell((-4.02,.62,ZC+HB(-4.05)*.97+.085), .085,.09,.02,(0,-26,0)), '#3a3654', res=.5)
W.block(0, -.32, 3.4, .06) if 0 else None
def batsail(x, z, y0, h, w, c0='#f0c894', c1='#d8805c', lean=.12, rk=1):   # battened sail like a folding fan
    n = 7; V_, F_ = [], []; P_ = lambda i, u: (x+(u-.32)*w*(1-.30*(i/n)**1.5)+lean*(i/n)*h*.3, y0+h*(i/n)+(u-.32)*.42*(i/n)*rk, z+.10+.13*math.sin(u*math.pi)*math.sin((i/n)*2.6+.3))
    for i in range(n+1):
        for j in range(6): V_.append(P_(i, j/5))
    F_ = [(i*6+j, i*6+j+1, i*6+j+7, i*6+j+6) for i in range(n) for j in range(5)]
    Cc = lambda P, m: mix(mix(c0, c1, ss(np.sin(P[:,0]*9+np.sin(P[:,1]*3)*.6), .3, 1)*.32), '#fff6e0', ss(P[:,1], y0+h*.1, y0+h)*.45)
    W.mesh(V_, F_, Cc, 'roofo', smooth_=True, flip_to=(0,0,1), bake=False); W.mesh([(a,b,c-.012) for a,b,c in V_], F_, c1, 'roofo', smooth_=True, flip_to=(0,0,-1), bake=False)
    for i in range(n+1): W.add([cyl((lambda p: (p[0],p[1],p[2]+.03))(P_(i,a)), (lambda p: (p[0],p[1],p[2]+.03))(P_(i,b)), .024) for a, b in ((-.03,.33), (.33,.67), (.67,1.03))], c1, 'prop', res=.2, bake=False)
def mast(x, z, h, r=.08): W.add(cyl((x,DY,z), (x+.06*h*.3,DY+h,z), r, r*.55), '#b07c58', 'prop', res=.4, bake=False); W.block(x, z, r*1.6)
mast(-1.25, -2.45, 3.75); batsail(-1.05, -2.5, 1.35, 2.55, 2.35, '#f6dcaa', '#b8685c'); mast(-3.0, -2.0, 2.7, .065); batsail(-2.9, -2.05, 1.15, 1.75, 1.45, '#f6dcaa', '#b8685c')
W.add(extr([(0,0), (.5,.1), (.36,.2), (.5,.3), (0,.26)], .014, (-.98,3.95,-2.45)), '#e0584c', res=.4)
W.add([cyl((-1.03,3.9,-2.45), (-4.7,1.35,-1.75), .010), cyl((-1.03,3.9,-2.45), (2.0,2.6,-2.6), .010)], '#f0dcb0', res=.2)
# stern house with curved roof, lanterns, stores on deck, compass stand
x0, x1, zf, zb = 2.15, 4.35, -1.35, -2.85
for x in (x0, x1): [W.cyl((x,DY,z), .055, 1.62, '#c8504a', prof='prop', res=.35, bake=False) for z in (zf, zb)]; [W.block(x, z, .1) for z in (zf, zb)]
W.mesh([(x0,DY,zb+.02), (x1,DY,zb+.02), (x1,DY+1.6,zb+.02), (x0,DY+1.6,zb+.02)], [(0,1,2,3)], '#fbe8c4', 'architecture', 'plaster', flip_to=(0,0,1), bake=False); W._rp = 'roofo'; W._roof(x0-.05, x1+.05, zf+.05, zb-.05, DY+1.62, DY+2.3, 'x', .32, 'curvedtile', '#4a8ca0', curve_=.5, ridge='#2f6478', trimcol='#c8504a'); W._rp = 'roof'
for k in range(3): cxx = x0+.4+.72*k; W.box((cxx,DY+1.02,zb+.05), (.54,.62,.03), '#c8504a'); W.box((cxx,DY+1.02,zb+.07), (.46,.54,.02), '#ffe6b0'); W.box((cxx,DY+1.02,zb+.083), (.46,.54,.01), '#ffe0a0', 'glow'); [W.box((cxx+q*.12,DY+1.02,zb+.095), (.018,.54,.01), '#c8504a') for q in (-1,0,1)]; [W.box((cxx,DY+1.02+q*.14,zb+.095), (.46,.018,.01), '#c8504a') for q in (-1,1)]
W.block(3.25, zb, 1.1, .08); rug2(W, 3.2, -2.05, 1.5, .8, '#3f7c98', '#fff0d0', '#e8a45c', y=DY); 
for x, y, z, c in ((x0-.05,1.52,-1.12,'#ef6a54'), (x1+.05,1.52,-1.12,'#ef6a54'), (-3.55,1.45,-1.15,'#f2b84c'), (-.05,1.78,-2.5,'#f2b84c')): W.lantern(x, y, z, .125, c); W.add(cap((x,y+.15,z), (x,y+.34,z), .008), '#e8d0a0', res=.2)
W.add([cap((-3.55,DY,-1.15), (-3.55,1.86,-1.15), .03), cap((-3.55,1.8,-1.15), (-3.35,1.8,-1.15), .02)], '#b07c58', 'prop', res=.3)
W.box((.35,DY+.24,-1.55), (.62,.48,.5), '#b8705a', 'prop', bake=False); W.box((.35,DY+.5,-1.55), (.74,.05,.6), '#e0a878', 'prop', bake=False); W.box((.35,DY+.25,-1.295), (.44,.3,.02), '#3f7c98', 'prop', bake=False); W.mark('banKim', .35, DY+.525, -1.55); W.block(.35, -1.55, .38, .3)
def bale2(x, z, s, c): W.add(box((x,DY+s*.36,z), s*.6,s*.36,s*.42,.06), c, res=.45); W.add([box((x+q*s*.32,DY+s*.36,z), .018,s*.37,s*.43,.012) for q in (-1,1)], '#fff0d0', res=.3); W.block(x, z, s*.6, s*.42)
bale2(-2.35, -2.75, .55, '#5a9cb4'); crate2(-2.9, -2.65, .4, y=DY, c='#e8b880'); crate2(3.95, -2.45, .42, y=DY, c='#e8b880', yaw=12); [W.add(lathe(curve([(0,0), (.11,0), (.17,.16), (.12,.33), (.08,.36), (0,.35)], 3), (x,DY,z)), c, res=.42) for x, z, c in ((1.55,-2.8,'#5a9cb4'), (1.85,-2.7,'#e8a45c'), (-.35,-2.85,'#3f98a0'))]; coil(-2.0, -2.3, .2, y=DY); W.block(1.7, -2.75, .3)
W.add([box((-.25+.0*k,DY-.06-.13*k,-.24+.10*k), .42,.05,.06,.01) for k in range(2)], '#c8946c', 'prop', res=.3)
sailship(W, -4.6, -11.5, -.2, .85, '#7c5470', '#f0d8b8', 6); W.bunting((x1+.05,2.62,-1.2), (4.95,1.7,-1.5), 4, .1) if 0 else None
W.zone('all', 0); W.foot.append((6, 24, -20, 5)); W.foot.append((-20.5, -7, -20, 5)); W.orchard(('round','round','pine'), n=5); W.foot.pop(); W.foot.pop(); forest_dry(W, .75, ('round','pine','round')); W.mountains('soft', amp=.85)
slim(W); W.ramps = [[12.95, 13.75, [[0.06, 0.02], [-0.08, 0.14], [-0.19, 0.27], [-0.27, 0.5], [-0.36, 0.49], [-0.52, 0.28]]]]   # chỗ lên thuyền: hai bậc rồi bước qua mạn; bạn bè chỉ lên xuống ở đây
W.finish(bake='nobake' not in sys.argv)
