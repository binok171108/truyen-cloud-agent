import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch22', zones=dict(a=-12, b=0, c=12), theme='city', seed=22, path='brick'); track(W)
def cloth(kind, x, y, z, c, c2='#ffffff', s=1.0):   # washing on the line, hung by two pegs (y = top edge)
    P_ = dict(ao=[(-.13,0),(-.24,-.1),(-.18,-.2),(-.13,-.15),(-.14,-.46),(.14,-.46),(.13,-.15),(.18,-.2),(.24,-.1),(.13,0),(.05,-.03),(-.05,-.03)], quan=[(-.13,0),(-.16,-.52),(-.03,-.52),(0,-.18),(.03,-.52),(.16,-.52),(.13,0)], vay=[(-.09,0),(-.1,-.14),(-.22,-.48),(.22,-.48),(.1,-.14),(.09,0),(.04,-.04),(-.04,-.04)], khan=[(-.2,0),(-.2,-.5),(.2,-.5),(.2,0)], tat=[(-.05,0),(-.05,-.17),(-.02,-.24),(.1,-.24),(.1,-.18),(.04,-.14),(.05,0)])[kind]
    W.add(extr([(a*s,b*s) for a,b in P_], .022, (x,y,z)), c, 'trim', res=.5); a = 1 if kind != 'tat' else .4
    if kind == 'khan': W.box((x,y-.42*s,z+.014), (.4*s,.05,.01), c2, 'trim'); W.box((x,y-.32*s,z+.014), (.4*s,.025,.01), c2, 'trim')
    elif kind == 'ao': dots(W, [(x,y-(.1+.09*k)*s,z+.014) for k in range(4)], .013, c2)
    elif kind == 'vay': W.box((x,y-.44*s,z+.014), (.4*s,.04,.01), c2, 'trim'); W.box((x,y-.15*s,z+.014), (.2*s,.03,.01), c2, 'trim')
    for d in (-.1, .1): W.box((x+d*a*s, y+.01, z+.006), (.022,.07,.03), '#e0a058')
def line(x0, x1, y, z, items):
    for x in (x0, x1): W.cyl((x,0,z), .04, y+.1, '#fcf8f0', prof='trim', res=.35); W.box((x,y+.06,z), (.3,.05,.05), '#fcf8f0', 'trim'); W.block(x, z, .08)
    W.add(tube([(x0+(x1-x0)*t, y-.07*math.sin(math.pi*t)+.03, z) for t in np.linspace(0,1,6)], .01), '#7c8ca4', res=.25)
    n = len(items)
    for k, it in enumerate(items): t = (k+.6)/(n+.2); cloth(it[0], x0+(x1-x0)*t, y-.07*math.sin(math.pi*t)+.02, z, *it[1:])
def shoe(x, y, z, s, c, sole='#5c4650', high=.0, yaw=0):
    W.add([ell((.05,.045,0), .085,.042,.042), ell((-.045,.055,0), .052,.05,.04)]+([cap((-.045,.06,0), (-.045,.06+high,0), .042,.048)] if high else []), c, at=(x,y,z), yaw=yaw, scale=s, res=.24); W.add([box((.02,.01,0), .115,.012,.045,.006)], sole, at=(x,y,z), yaw=yaw, scale=s, res=.3)
def lampost(x, z): W.lamp(x, z, 2.15, '#3f7f94')
# ── a · sân phơi quần áo
W.zone('a')
W.room(1.05, -.45, w=4.0, d=2.4, h=2.15, wall=('clapboard', '#ffe6dc'), floor=('floortile', '#eef4f2'), roof=('tiles', '#6fb0b8'), side=.55, back_window=[(-.9, 1.34, .8, .8)], beam='#fcf8f0', ridge='#4a8c98'); ZB = -2.85+.04
W.sign('Sân phơi đồ', (1.05, 2.36, -.02), 1.5, .32, bg='#e07a64', edge='#b0584c')
W.table(1.75, -1.75, 1.5, .55, .56, col='#fff6e4', leg='#4a8fa8', id='banUi'); W.box((1.75, .635, -1.75), (1.3, .04, .4), '#8cc8d4', 'trim')   # bàn ủi đồ
W.add(extr([(-.1,0), (.12,0), (.06,.09), (-.08,.09)], .12, (1.35,.655,-1.75)), '#f27a6a', res=.4); W.add([cap((1.29,.79,-1.75), (1.42,.79,-1.75), .018), cap((1.3,.74,-1.75), (1.29,.79,-1.75), .014)], '#4c5a78', res=.35)
for k, c in enumerate(('#f7b6cc', '#a9c4f2', '#ffd97a', '#a8dcc8')): W.box((2.15, .68+.045*k, -1.75), (.34-.015*k, .042, .27), c)
W.shelf(2.68, -2.62, .65, 1.65, .28, 4, fill='none', col='#f4e4c8'); [W.box((2.53+.29*q, .1+.4*k+.028+.052*j, -2.6), (.26,.048,.2), ('#f7b6cc','#a9c4f2','#fff2dc','#a8dcc8','#ffd97a','#c8b0ec')[(k*3+q*2+j) % 6]) for k in range(4) for q in range(2) for j in range(3+(k+q)%2)]; W.curtain(.15, 1.34, ZB, .8, .8, '#7cc0c8'); W.wallshelf(1.3, 1.45, ZB, .95, 'jars'); W.picture(1.3, 1.82, ZB, .42, .3, 'flower'); W.clock(2.1, 1.75, ZB, .15, '#e07a64'); W.hanglamp(1.4, 1.68, -1.6, '#f0a84c', .3)
rug(W, .45, -1.0, 1.9, 1.0, '#7cb8c8', '#fff6e4', '#f0a088')
# bồn giặt và bàn chà
W.add(lathe([(.26,0), (.34,.3), (.36,.32), (.31,.32), (.25,.08), (0,.08)], (-.55,.05,-2.3)), '#8fb8cc', 'trim', res=.5); W.add([ball((-.68+.09*k, .39+.03*(k%2), -2.3+.06*((k*2)%3-1)), .07) for k in range(4)], '#ffffff', res=.32); W.box((-.42, .5, -2.38), (.22, .5, .03), '#e0b070', rot=(-14,0,0)); [W.box((-.42, .42+.055*k, -2.36+.012*k*-1), (.17, .018, .03), '#fff4dc', rot=(-14,0,0)) for k in range(5)]; W.block(-.55, -2.3, .36)
# hai dây phơi
line(-4.9, -1.35, 1.62, -1.55, [('ao','#8fb6e8','#fffaf0'), ('vay','#f7a8bc','#fff2dc'), ('khan','#ffe08a','#f0907c'), ('quan','#5a94b8'), ('ao','#a8dcc0','#fffaf0'), ('tat','#f27a6a')])
line(-5.2, -1.6, 1.95, -2.9, [('khan','#fffaf0','#8fc4dc'), ('khan','#cdb4ec','#fffaf0'), ('ao','#ffb48c','#fffaf0'), ('vay','#8ccfd4','#fffaf0'), ('khan','#fffaf0','#f29eb6')])
W.add(lathe([(.17,0), (.23,.2), (.24,.22), (.2,.22), (.15,.03), (0,.03)], (-1.75,0,-.95)), lambda P, n: mix('#e4b878', '#b8824c', ss(np.sin(P[:,1]*90)*np.sin(np.arctan2(P[:,2]+.95,P[:,0]+1.75)*14), 0, .7)*.6), res=.55); W.add([ell((-1.8,.24,-.95), .12,.07,.1), ell((-1.68,.26,-.92), .1,.06,.09)], '#fffaf0', res=.35); W.add([ell((-1.75,.29,-1.0), .08,.05,.08)], '#8fb6e8', res=.35); W.block(-1.75, -.95, .24)
W.house(-3.9, -4.4, w=3.6, d=3, wh=2.5, rh=4.1, wall=('clapboard', '#fff0cc'), roof=('tiles', '#f0907c')); W.window(-4.7, 1.45, -4.4, .7, .9, shutters='#458a88', flowers=True, glow=True); W.door(-3.0, -4.4, .85, 1.75, '#3c80a6', arch=True)
W.house(5.3, -3.7, w=2.7, d=3, wh=2.9, rh=4.0, wall=('plaster', '#cfe6f0'), roof=('slate', '#8c9cc0')); W.window(4.75, 1.4, -3.7, .6, .8, flowers=True, glow=True); W.window(5.85, 1.4, -3.7, .6, .8, flowers=True, glow=True); W.window(5.3, 2.75, -3.7, .5, .6)
W.add([cap((4.05,0,-1.2), (4.05,.78,-1.2), .06), cap((4.05,.7,-1.2), (4.05,.65,-.98), .035), cap((4.05,.8,-1.2), (4.28,1.0,-1.3), .024)], '#3f8aa4', res=.4); W.add(lathe([(.14,0), (.19,.22), (.2,.24), (.17,.24), (.12,.03), (0,.03)], (4.05,0,-.86)), '#c8d8e0', res=.42); W.block(4.05, -1.05, .2, .32)
W.fence(-6.8, -2.4, -5.3, -2.4); pt(W, -1.15, -.5, .2, .32, '#4a88a6', fl='#f29eb6'); pt(W, 3.3, -.5, .2, .32, '#4a88a6', fl='#ffd85a'); shr(W, 6.6, -2.0, .42, fl='#f8c0d0'); W.tree(-6.6, -3.6, 1.05); shr(W, -5.8, -1.5, .38, fl='#ffd85a'); W.bench(5.5, -1.7, 1.3, '#5a94b0')
# ── b · hội chợ Chicago năm 1893
W.zone('b')
W.room(.1, -.4, w=4.6, d=2.6, h=2.25, wall=('clapboard', '#fff0d8'), floor=('deck', '#fff2dc'), roof=('slate', '#8fb0c8'), rtype='flat', side=.6, posts='#fffaf0', beam='#3f8a98'); ZB = -3.0+.04
W.awning(.1, 2.25, -.36, 4.9, .55, '#e8705c', '#fffaf0', .26, 14); W.sign('Hiệu giày Chicago 1893', (.1, 2.68, -.05), 2.3, .34, bg='#3f7f94', edge='#2f6074')
W.table(-.1, -1.45, 2.1, .64, .56, col='#fff2dc', leg='#3f8a98', id='banGiay'); rug(W, .1, -.95, 2.6, 1.0, '#e88a7a', '#fff2dc', '#4a94a8')
W.shelf(-1.6, -2.82, 1.05, 1.75, .3, 4, fill='none', col='#f0d4a4'); W.shelf(1.85, -2.82, 1.05, 1.75, .3, 4, fill='none', col='#f0d4a4'); SC = ('#8a5a4c', '#e87a6a', '#4a94ac', '#f0b84a', '#6a9c74', '#fff2dc')
for s_, xs in enumerate((-1.6, 1.85)):
    for k in range(4):
        y0 = .1+.425*k
        for q in range(3): shoe(xs-.3+.3*q, y0, -2.8, .95, SC[(k*2+q+s_*3) % 6], high=(.13 if (k+q+s_) % 2 else 0), yaw=(25, -20, 30)[q])
W.picture(.12, 1.65, ZB, .62, .5, 'boat', '#3f8a98'); W.curtain(.12, 1.65, ZB, .72, .5, '#f2b46c'); W.hanglamp(-.1, 1.76, -1.7, '#e87a64', .32); W.wallshelf(.12, 1.18, ZB, .9, 'jars')
W.add([ell((.62,.615,-1.6), .11,.035,.045), cap((.55,.62,-1.6), (.55,.72,-1.6), .035)], '#e8c088', res=.35); W.cyl((.85,.56,-1.6), .05, .11, '#4a94ac', res=.42); W.add([cap((.83+.02*k,.63,-1.6), (.8+.035*k,.78,-1.61), .008) for k in range(3)], '#c08c5c', res=.3)
# vòng quay khổng lồ phía xa
fx, fy, fz, R_ = -4.55, 2.35, -3.15, 1.8; W.add(ring((fx,fy,fz), R_, .045, axis='z', n=26)+ring((fx,fy,fz), R_*.8, .025, axis='z', n=20), '#e8705c', 'trim', res=.3)
W.add([cap((fx,fy,fz), (fx+math.cos(a)*R_,fy+math.sin(a)*R_,fz), .017) for a in np.linspace(0,2*math.pi,12,endpoint=False)], '#fffaf0', 'trim', res=.25); W.add([ball((fx,fy,fz), .16)], '#e8705c', res=.4)
for k in range(12): a = 2*math.pi*k/12; W.box((fx+math.cos(a)*(R_+.02), fy+math.sin(a)*(R_+.02)-.13, fz+.06), (.27,.21,.2), ('#e8705c','#4a94c0','#ffd166','#6fbf9c')[k%4], 'trim'); W.box((fx+math.cos(a)*(R_+.02), fy+math.sin(a)*(R_+.02)-.1, fz+.165), (.19,.08,.015), '#eaf6fc', 'trim')
for s in (-1,1): W.add([cap((fx+s*1.0,-.1,fz-.12), (fx,fy,fz-.1), .07,.045), cap((fx+s*1.0,-.1,fz+.26), (fx,fy,fz+.2), .07,.045)], '#4a8ca4', 'trim', res=.35)
W.clear(fx-1.2, fx+1.2, fz-.3, fz+.4); W.block(fx, fz, 1.1, .3)
def tent(x, z, r, h, c0, c1='#fffaf0'):   # lều sọc
    n = 14
    for k in range(n):
        a, b = 2*math.pi*k/n, 2*math.pi*(k+1)/n; p = lambda t, q, y: (x+math.cos(t)*q, y, z+math.sin(t)*q); c = c0 if k % 2 else c1
        W.mesh([p(a,r,0), p(b,r,0), p(b,r,h), p(a,r,h)], [(0,1,2,3)], c, 'trim', flip_to=(math.cos(a),0,math.sin(a))); W.mesh([p(a,r*1.12,h-.05), p(b,r*1.12,h-.05), (x,h+r*.95,z)], [(0,1,2)], c1 if k % 2 else c0, 'trim', flip_to=(math.cos(a),.8,math.sin(a)))
    W.add([cap((x,h+r*.9,z), (x,h+r*.95+.4,z), .02)], '#f0b84a', res=.3); W.mesh([(x,h+r*.95+.4,z), (x,h+r*.95+.18,z), (x+.34,h+r*.95+.29,z)], [(0,1,2)], '#4a94c0', 'trim', flip_to=(0,0,1), bake=False); W.block(x, z, r); W.clear(x-r, x+r, z-r, z+r); W.box((x,h*.42,z+r*.985), (.55,h*.84,.04), '#3f7f94', 'trim')
tent(-6.75, -2.05, .68, 1.0, '#4a94c0'); tent(3.75, -4.4, .85, 1.1, '#e8705c')
# xe bóng bay
W.box((3.45,.42,-1.35), (.62,.32,.42), '#4a94c0', 'trim'); W.box((3.45,.6,-1.35), (.7,.05,.5), '#ffd166', 'trim'); [W.add(ring((3.45+s*.2,.17,-1.1), .15,.022,axis='z',n=12), '#e8705c', res=.3) for s in (-1,1)]; W.block(3.45, -1.35, .36, .28)
for k, (dx, dy, c) in enumerate(((-.22,1.5,'#f27a6a'), (.02,1.68,'#ffd85a'), (.25,1.5,'#7ab4ec'), (-.1,1.3,'#82c086'), (.15,1.28,'#f29eb6'))): W.add([ell((3.45+dx,dy,-1.35+.03*k), .13,.16,.13)], c, res=.42); W.add([cap((3.45+dx,dy-.15,-1.35), (3.5,.62,-1.35), .005)], '#fffaf0', res=.2)
W.bunting((-5.8, 2.5, -1.3), (-2.4, 2.3, -.5), 14, .3); W.bunting((2.6, 2.3, -.5), (7.0, 2.6, -1.9), 14, .3); W.cyl((-5.8,0,-1.3), .045, 2.75, '#fffaf0', prof='trim', res=.3); W.cyl((7.0,0,-1.9), .045, 2.75, '#fffaf0', prof='trim', res=.3)
lampost(-2.75, -.7); W.bench(-4.5, -1.3, 1.3, '#4a94b0'); pt(W, -3.4, -1.5, .2, .32, '#4a88a6', fl='#f27a6a'); pt(W, 2.75, -.65, .2, .32, '#4a88a6', fl='#ffd85a'); shr(W, -5.5, -2.2, .34, fl='#f29eb6'); shr(W, 5.7, -1.5, .36, fl='#ffffff')
# ── c · xưởng khóa kéo năm 1913
W.zone('c')
W.room(.1, -.35, w=5.3, d=2.8, h=2.35, wall=('clapboard', '#dff0e4'), floor=('deck', '#fff2dc'), roof=('slate', '#a4b8cc'), rtype='gable', rh=3.2, side=.6, back_window=[(1.35, 1.42, 1.1, .9)], posts='#fffaf0', beam='#4a8ca4', ridge='#6a8cac'); ZB = -3.15+.04
W.sign('Xưởng khóa kéo 1913', (.1, 2.58, .1), 2.2, .34, bg='#4f8a74', edge='#3a6a5a')
W.table(-.1, -1.4, 2.4, .68, .54, col='#e8c088', leg='#4a8ca4', id='banRang'); rug(W, 0, -.95, 2.9, 1.15, '#f0b86c', '#fff2dc', '#4a94a8')
W.shelf(-2.0, -2.92, 1.0, 1.75, .3, 4, fill='none', col='#f4e4c8')   # những cuộn băng vải
for k in range(4):
    for q in range(3): y0 = .1+.425*k; c = ('#e87a6a','#5aa0c0','#ffd166','#6fbf9c','#c79ee6','#fff2dc')[(k*2+q) % 6]; x = -2.32+.31*q; W.add([cyl((x,y0+.12,-3.0), (x,y0+.12,-2.82), .12)], c, res=.4); W.add([cyl((x,y0+.12,-2.83), (x,y0+.12,-2.8), .045)], '#b08860', res=.35)
W.curtain(1.45, 1.42, ZB, 1.1, .9, '#f7b6a0'); W.hanglamp(-.1, 1.78, -1.7, '#4a94a8', .34); W.clock(.42, 1.86, ZB, .16, '#e07a64')
W.box((-.75, 1.5, ZB), (1.1, .84, .04), '#4a8ca4', 'trim'); W.box((-.75, 1.5, ZB+.015), (1.0, .74, .04), '#fffaf0', 'trim'); Q = ZB+.045   # tranh vẽ chiếc răng phóng to
for s, y in ((-1, 1.36), (1, 1.5), (-1, 1.64), (1, 1.78)): W.add([box((-.75+s*.2,y,Q), .15,.03,.006,.01), ell((-.75+s*.03,y,Q), .055,.045,.008)], '#f0b84a', 'trim', res=.4); W.add([ell((-.75+s*.01,y,Q+.006), .02,.017,.006)], '#a8764a', 'trim', res=.35); W.box((-.75+s*.37, y, Q-.002), (.1,.13,.006), '#6aa8c8', 'trim')
W.box((.42, 1.02, ZB+.13), (.8, .7, .26), '#5a9cb4', 'wood'); [W.box((.24+.36*(k%2), .8+.22*(k//2), ZB+.27), (.32,.18,.02), '#8cc4d4', 'trim') for k in range(6) if k < 6]; dots(W, [(.24+.36*(k%2), .8+.22*(k//2), ZB+.29) for k in range(6)], .022, '#ffd97a'); W.block(.42, -3.0, .42, .16)
# máy dập răng có bánh đà
W.box((2.2,.33,-2.25), (.62,.56,.6), '#4f94a4', 'trim'); W.box((2.2,.63,-2.25), (.7,.06,.68), '#dfe8ec', 'trim'); W.add([box((2.2,.95,-2.42), .14,.32,.1,.03), box((2.2,1.22,-2.25), .13,.09,.26,.03)], '#4f94a4', res=.5); W.add([cyl((2.2,.72,-2.08), (2.2,1.15,-2.08), .045)], '#dfe8ec', res=.4); W.add(ring((2.2,1.22,-1.94), .24,.03,axis='z',n=16)+[cap((2.2,1.22,-1.94), (2.2+math.cos(a)*.23,1.22+math.sin(a)*.23,-1.94), .015) for a in (.3,1.87,3.44,5.01)]+[cyl((2.2,1.22,-2.0), (2.2,1.22,-1.9), .045)], '#e8705c', res=.32); W.block(2.2, -2.25, .36, .36)
W.books(-1.02, .59, -1.62, 3, .8, lying=True); W.cyl((.95,.59,-1.64), .045, .1, '#e87a6a', res=.42); W.add([cap((.93+.02*k,.65,-1.64), (.9+.035*k,.8,-1.65), .008) for k in range(3)], '#8a9cb4', res=.3); W.crate(-2.1, -1.0, .4, col='#8cc0d0'); [W.add([cyl((-2.2+.2*k,.45,-1.05), (-2.2+.2*k,.45,-.9), .09)], c, res=.38) for k, c in enumerate(('#e87a6a', '#ffd166'))]
# nhà máy gạch mái răng cưa
W.box((-5.4, 1.25, -4.5), (4.0, 2.5, 2.6), '#f4c0a4', prof='architecture', tex='brick'); W.clear(-7.5, -3.3, -5.9, -3.1); W.block(-5.4, -4.5, 2.05, 1.35)
for k in range(4): W.add(extr([(-.5,0), (.5,0), (.5,.7)], 2.7, (-6.9+k*1.0, 2.5, -4.5)), '#a4b8cc', 'roof', 'slate'); W.box((-6.4+k*1.0, 2.85, -3.13), (.04, .7, .05), TRIM, 'trim')
for x in (-6.7, -5.5, -4.3): W.window(x, 1.45, -3.2, .7, .9, glow=True)
W.box((-7.0, 2.6, -5.4), (.6, 5.2, .6), '#e8a88c', 'stone', 'brick'); W.box((-7.0, 5.2, -5.4), (.75, .14, .75), '#fff4e4', 'trim')
W.house(5.2, -3.6, w=3.2, d=3, wh=2.5, rh=4.0, wall=('clapboard', '#ffe9b8'), roof=('tiles', '#f0907c')); W.window(5.95, 1.35, -3.6, .65, .85, shutters='#458a88', flowers=True, glow=True); W.door(4.6, -3.6, .85, 1.75, '#3c80a6', arch=True)
def car13(x, z):   # xe hơi mui trần thời xưa, dáng tự vẽ
    W.add([box((x+.1,.42,z), .5,.13,.27,.05), box((x-.55,.45,z), .22,.14,.22,.06), box((x+.45,.62,z), .1,.16,.26,.05)], '#4a9c94', res=.42); W.add([box((x+.16,.58,z), .22,.05,.22,.03)], '#c8745c', res=.35); W.box((x-.28,.72,z), (.03,.34,.48), '#dff4fa', 'trim'); W.add([cap((x-.2,.58,z+.08), (x-.06,.74,z+.08), .014)]+[cyl((x-.055,.76,z+.08), (x-.04,.76,z+.08), .075)], '#5c4650', res=.3)
    for s in (-.5,.42):
        W.add([cyl((x+s,.2,z+.3), (x+s,.2,z+.35), .2)], '#4a5068', res=.5); W.add([cyl((x+s,.2,z+.345), (x+s,.2,z+.36), .155)], '#8fb8c8', res=.5); [W.box((x+s,.2,z+.365), (.3,.022,.014), '#fff2dc', 'trim', rot=(0,0,a)) for a in (0,60,120)]; W.add([cyl((x+s,.2,z+.35), (x+s,.2,z+.385), .035)], '#f0b84a', res=.4)
    W.add([ball((x-.78,.52,z+.14), .06)], '#ffe49a', res=.38); W.block(x-.05, z, .8, .4); W.clear(x-.9, x+.8, z-.4, z+.45)
car13(4.5, -1.35); lampost(3.2, -.65); W.tree(6.9, -2.2, 1.05); W.tree(-6.9, -1.9, 1.0); W.bench(-4.4, -1.4, 1.3, '#5a94b0'); pt(W, -2.95, -.6, .2, .32, '#4a88a6', fl='#f27a6a'); shr(W, -3.4, -2.3, .38, fl='#f29eb6'); pt(W, 3.0, -1.6, .18, .3, '#4a88a6', fl='#ffd85a')
W.zone('all', 0); W.orchard(n=5); W.forest(density=.7); skyline(W, n=26, hmin=3, hmax=8, roofs=('#c8a0ac','#a8b0d4'))
report(); W.finish(bake='nobake' not in sys.argv)
