import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch13', zones=dict(a=-12.5, b=0, c=12.5), theme='meadow', seed=13, path='paving')
def dial(x, y, z, r=.09, col='#3f7c98', a=.6):   # round meter with a needle
    W.add(cyl((x,y,z), (x,y,z+.025), r), col, res=.55); W.add(cyl((x,y,z+.024), (x,y,z+.032), r*.8), '#fffaf0', res=.55); W.add([cap((x,y-r*.3,z+.036), (x+r*.6*math.sin(a),y-r*.3+r*.85*math.cos(a),z+.036), .005)], '#d8584c', res=.3); W.add([ell((x+r*.62*math.sin(k),y-r*.25+r*.8*math.cos(k),z+.034), .006,.006,.003) for k in (-.8,-.27,.27,.8)], '#4c465c', res=.3)
def knobs(x, y, z, n, dx=.1, cols=('#e8604c','#f2c04c','#5ab08c')):
    for k in range(n): W.add(cyl((x+k*dx,y,z), (x+k*dx,y,z+.03), .022), cols[k % len(cols)], res=.4)
def cable(pts, col, r=.016): W.add(tube([tuple(p) for p in curve(pts, 2)], r), col, res=.25)
# ── a · bếp dã ngoại ngoài vườn
W.zone('a')
W.house(-3.7, -3.2, w=3.2, d=3.0, wh=2.2, rh=3.8, wall=('clapboard', '#fff0d0'), roof=('tiles', '#f0917a')); W.window(-4.4, 1.2, -3.2, .65, .8, shutters='#458a88', flowers=True); W.door(-3.1, -3.2, .8, 1.65, '#3c80a6', arch=True)
W.room(.75, -.7, w=4.1, d=2.2, h=2.12, wall=('clapboard', '#d6eeea'), floor=('floortile', '#f4e8d8'), roof=('tiles', '#58a0a0'), back_window=[(-.1, 1.42, .95, .7)], side=.5, posts='#fffaf0', beam='#f0a45c')
W.table(.55, -2.2, 3.0, .62, .6, id='quayBep', col='#f0dcb4', leg='#4a8aa8')
W.box((.55, .3, -1.92), (2.96, .48, .04), '#4a8aa8'); [W.box((-.62+.78*k, .3, -1.89), (.7, .4, .03), '#6cb0c0') for k in range(4)]; [W.ball((-.35+.78*k, .33, -1.865), .022, '#f2c45c', res=.3) for k in range(4)]
W.curtain(.65, 1.42, -2.86, .95, .7, '#f6b8a0'); W.wallshelf(-.78, 1.52, -2.86, .85, 'jars', '#c49464'); W.wallshelf(2.15, 1.62, -2.86, .85, 'plants', '#c49464'); W.picture(-.78, 1.2, -2.86, .4, .3, 'fruit'); W.clock(2.2, 1.28, -2.86, .15, '#e8785c')
W.teaset(1.62, .65, -2.3, '#7ab8c8', 1.05); W.vase(-.75, .65, -2.35, '#f0a45c', '#f28aa4'); W.hanglamp(.65, 1.72, -1.6, '#f0a45c', .25)
W.sign('Bếp dã ngoại', (.75, 2.42, -.23), 1.6, .32, bg='#458a88', edge='#2f6a6c'); W.bunting((-1.35, 2.02, -.62), (2.85, 2.02, -.62), 12, .2)
W.add([ell((2.35,.74,-2.3), .09,.075,.08), cap((2.35,.8,-2.3), (2.35,.86,-2.3), .012)], '#e8604c', res=.42); W.add(ell((2.2,.72,-2.18), .07,.065,.07), '#f2b43c', res=.4)
# picnic table with a checked cloth
W.box((-2.05, .47, -1.25), (1.45, .05, .72), '#fffaf0'); W.add(box((-2.05,.5,-1.25), .74,.008,.38,.006), '#e8705c', res=.5)
CK = [(-2.05-.74+1.48*i/12, .512, -1.25-.38+.76*j/6) for j in range(7) for i in range(13)]; W.mesh(CK, [(j*13+i, j*13+i+1, (j+1)*13+i+1, (j+1)*13+i) for j in range(6) for i in range(12) if (i+j) % 2], '#fff4e4', flip_to=(0,1,0)); W.mesh([(-2.79,.51,-.87), (-1.31,.51,-.87), (-1.31,.38,-.865), (-2.79,.38,-.865)], [(0,1,2,3)], '#e8705c', flip_to=(0,0,1))
for s in (-1, 1): W.add([cap((-2.05+s*.55,.0,-1.5), (-2.05+s*.55,.46,-1.05), .03), cap((-2.05+s*.55,.0,-1.0), (-2.05+s*.55,.46,-1.45), .03)], '#c49464', 'wood', res=.4)
W.block(-2.05, -1.25, .74, .38, id='banDaNgoai'); W.clear(-2.85, -1.25, -1.7, -.8); W.mark('banDaNgoai', -2.05, .515, -1.25)
W.add([lathe([(.0,0), (.11,0), (.13,.1), (.12,.1), (.1,.02)], (-2.5,.51,-1.35))], lambda P, n: mix('#d8a868', '#a87848', ss(np.sin(P[:,1]*160)*np.sin(np.arctan2(P[:,2]+1.35,P[:,0]+2.5)*14), -.2, .6)*.7), res=.5); W.add([ell((-2.55,.62,-1.33), .05), ell((-2.45,.62,-1.37), .05)], '#e8604c', res=.4); W.add(ell((-2.5,.63,-1.42), .05), '#8cc054', res=.4)
W.add([lathe([(0,0), (.1,.004), (.11,.014), (0,.014)], (-1.62,.51,-1.35))], '#7ab8c8', res=.45); W.add([extr([(-.07,0), (.07,0), (0,.09)], .05, (-1.62,.53,-1.35), (0,20,0)), extr([(-.07,0), (.07,0), (0,.09)], .05, (-1.56,.53,-1.28), (0,-15,0))], '#f6dca4', res=.4)
W.fence(-6.6, -2.1, -5.5, -2.1); W.tree(4.75, -2.7, 1.12); shr(W, -5.5, -2.7, .42, fl='#f8c0d0'); pt(W, 3.2, -.85, .2, .32, '#4a88a6', fl='#ffd85a'); pt(W, -1.6, -2.75, .2, .32, '#d98a5c', fl='#f29eb6'); W.bench(4.2, -1.05, 1.1); brl(W, 3.35, -1.75, .2, .42, '#5a9ab4')
# ── b · phòng thử ra-đa năm 1945
W.zone('b')
W.room(-.1, -.3, w=5.5, d=2.9, h=2.35, wall=('clapboard', '#fff0d0'), floor=('floortile', '#f6e8d0'), roof=('slate', '#84a8c4'), rtype='flat', back_window=[(-.55, 1.58, 1.1, .75)], side=.6, posts='#fbf6ea', beam='#4a86a0')
W.table(.05, -1.34, 2.3, .66, .56, id='banThu', col='#eef2ee', leg='#5a88a0')
# consoles on both sides: a radar scope, dials, knobs
for x, c in ((-2.15, '#5b93a8'), (2.05, '#6a9ab8')):
    W.box((x, .5, -2.72), (1.05, .96, .62), c); W.box((x, 1.32, -2.86), (1.05, .72, .4), c); W.box((x, 1.0, -2.5), (1.09, .05, .3), '#e8eef0'); W.block(x, -2.72, .53, .33); W.box((x, 1.7, -2.86), (1.11, .05, .44), '#e8eef0'); W.box((x, .08, -2.72), (1.09, .1, .66), '#3f6a80')
W.add(cyl((-2.15,1.36,-2.67), (-2.15,1.36,-2.64), .23), '#e8eef0', res=.7); W.add(cyl((-2.15,1.36,-2.645), (-2.15,1.36,-2.625), .195), '#2f7a68', res=.7); W.add([ring((-2.15,1.36,-2.62), r, .004, axis='z', n=22) for r in (.07,.13)], '#8ee0b0', res=.3); W.add([cap((-2.15,1.36,-2.618), (-2.02,1.49,-2.618), .007)], '#c8ffd8', res=.3); W.add([ell((-2.22,1.45,-2.618), .014,.014,.004), ell((-2.08,1.28,-2.618), .011,.011,.004)], '#fffbc8', res=.3)
knobs(-2.52, 1.12, -2.67, 3, .09); knobs(-1.96, 1.12, -2.67, 3, .09, ('#f2c04c','#5ab08c','#e8604c'))
dial(1.8, 1.47, -2.67, .11, a=.5); dial(2.08, 1.47, -2.67, .11, a=-.4); dial(2.36, 1.47, -2.67, .11, a=.1); knobs(1.76, 1.2, -2.67, 7, .1); [W.box((x+dx, .48, -2.395), (.42,.6,.03), '#7cb0c4') for x in (-2.15, 2.05) for dx in (-.24, .24)]; knobs(-2.4, .72, -2.38, 2, .48, ('#e8eef0',)); knobs(1.8, .72, -2.38, 2, .48, ('#e8eef0',))
W.box((1.0, 1.55, -3.13), (.85, .85, .05), '#4f8f7c'); W.box((1.0, 1.55, -3.14), (.95, .95, .05), TIMBER)   # blackboard with waves
for k in range(3): W.add(tube([(.68+.64*i/8, 1.78-.2*k+.05*math.sin(i*1.57+k), -3.095) for i in range(9)], .009), ('#fff6d8','#ffd87a','#bfe8f4')[k], res=.2)
W.clock(-1.45, 1.95, -3.16, .15, '#e8a04c'); W.wallshelf(-1.42, 1.38, -3.16, .55, 'books', '#b8804c')
W.hanglamp(-.95, 1.86, -1.7, '#4a90a8', .3); W.hanglamp(.95, 1.86, -1.7, '#4a90a8', .3)
cable([(-1.65,1.0,-2.5), (-1.3,.7,-2.3), (-1.05,.61,-1.65), (-.8,.61,-1.42)], '#e0705c'); cable([(1.55,1.0,-2.6), (1.35,.62,-2.4), (1.25,.3,-2.1), (1.5,.05,-1.9), (1.9,.05,-1.75)], '#4a6a94'); cable([(-1.6,.06,-2.4), (-1.35,.07,-1.2), (-1.7,.07,-.75), (-2.3,.07,-.9)], '#4a6a94')
W.chair(2.35, -1.75, -120, '#e8a04c'); W.crate(-2.45, -1.55, .4, col='#e2b880'); W.box((-2.45, .53, -1.55), (.3,.24,.26), '#8fb4c4'); knobs(-2.52, .55, -1.42, 2, .12)
rug(W, -.1, -.66, 2.2, .56, '#e8907c', '#fff2dc', '#5a9cb4')
W.sign('Phòng thử ra-đa 1945', (-.1, 2.66, .02), 2.4, .34, bg='#4a86a0', edge='#316478')
W.sign('Chỉ kỹ sư được bật máy', (3.55, .85, -.55), 1.25, .3, bg='#f2b83c', fg='#5a3c30', edge='#b87a34', post=True)
# the big dish outside, on a turning stand
bx, bz = -4.45, -1.9
W.cyl((bx,0,bz), .55, .14, '#e4e8e6', prof='stone', res=.6); W.cyl((bx,.14,bz), .26, .5, '#5b8fa8', res=.6); W.add([cap((bx,.6,bz), (bx,1.55,bz-.1), .085)] + [cap((bx+s*.34,.16,bz+.2), (bx,1.2,bz-.02), .035) for s in (-1,1)] + [cap((bx,.16,bz-.42), (bx,1.2,bz-.06), .035)], '#6f9cb4', res=.45)
tilt = math.radians(28); cxd, cyd, czd = bx+.05, 1.98, bz+.1; V_, F_ = [], []; Rn, Sn = 5, 22; ax = np.array([.42, math.sin(tilt), .84]); ax /= np.linalg.norm(ax); _, u_, w_ = claylib._frame(ax)
for i in range(Rn+1):
    r = .92*i/Rn
    for j in range(Sn): t = 2*math.pi*j/Sn; p = np.array([cxd,cyd,czd])+(u_*math.cos(t)+w_*math.sin(t))*r+ax*(.34*(r/.92)**2-.05); V_.append(tuple(p))
F_ = [(i*Sn+j, i*Sn+(j+1) % Sn, (i+1)*Sn+(j+1) % Sn, (i+1)*Sn+j) for i in range(Rn) for j in range(Sn)]
DC = lambda P, n: np.where((np.sin(np.linalg.norm(P-np.array([cxd,cyd,czd]), axis=1)*34) > .82)[:,None], hexrgb('#bcd4de'), hexrgb('#f6faf8')); W.mesh(V_, F_, DC, 'trim', smooth_=True, flip_to=tuple(ax)); W.mesh([tuple(np.array(v)-ax*.02) for v in V_], [f[::-1] for f in F_], '#9cbccc', 'trim', smooth_=True, flip_to=tuple(-ax))
rim = [np.array([cxd,cyd,czd])+(u_*math.cos(t)+w_*math.sin(t))*.92+ax*.29 for t in np.linspace(0, 2*math.pi, 23)]; W.add(tube([tuple(p) for p in rim], .028), '#e8785c', res=.3); tip = np.array([cxd,cyd,czd])+ax*.72; W.add([cap(tuple(rim[k]), tuple(tip), .014) for k in (2, 9, 16)], '#6f9cb4', res=.3); W.add(ell(tuple(tip), .075), '#f2b83c', res=.5); W.block(bx, bz, .55); W.clear(bx-.7, bx+.7, bz-.7, bz+.6)
W.house(6.2, -4.2, w=3.6, d=3, wh=2.5, rh=2.95, axis='x', wall=('brick', '#eebca4'), roof=('slate', '#9cb4cc')); [W.window(6.2+dx, 1.4, -4.2, .65, .85) for dx in (-1.1, 0, 1.1)]; W.lamp(3.35, -1.35, 2.05); W.tree(-6.6, -3.2, 1.0); pt(W, 2.95, -.42, .19, .3, '#4a88a6', fl='#fff0dc'); pt(W, -3.15, -.45, .19, .3, '#d98a5c', fl='#ffd85a'); W.fence(4.6, -1.9, 6.6, -1.9, 'rail'); shr(W, 5.2, -2.6, .4)
# ── c · bếp thử nghiệm với chiếc lò to
W.zone('c')
W.room(.15, -.4, w=5.2, d=2.7, h=2.3, wall=('clapboard', '#fff2d4'), floor=('floortile', '#cfe6ea'), roof=('tiles', '#e88a74'), rtype='gable', rh=3.5, back_window=[(-1.75, 1.5, .85, .8), (1.85, 1.5, .85, .8)], side=.6, posts='#fffaf0', beam='#4a90a0', ridge='#c8644c')
W.box((.15, .42, -3.06), (5.16, .8, .03), '#8cc4cc'); W.box((.15, .84, -3.04), (5.16, .05, .06), '#fffaf0'); [W.box((-2.3+.35*k, .42, -3.04), (.02, .78, .02), '#fffaf0') for k in range(15)]
W.curtain(-1.6, 1.5, -3.06, .85, .8, '#f4b070'); W.curtain(2.0, 1.5, -3.06, .85, .8, '#f4b070')
W.table(-1.15, -1.72, 1.55, .6, .56, id='banNghiem', col='#f0dcb4', leg='#4a8aa8'); W.table(1.75, -1.72, 1.35, .6, .56, id='banMon', col='#f0dcb4', leg='#4a8aa8')
W.shelf(2.35, -2.88, .72, 1.05, .28, 3, fill='pots', col='#e2bc88'); W.box((-2.08, .42, -2.72), (.72,.76,.55), '#f6faf8'); W.box((-2.08, .82, -2.72), (.76,.05,.6), '#5a9ab0'); W.box((-2.08, .4, -2.435), (.56,.46,.03), '#dce8ec'); W.add([ring((-2.08+s*.16,.855,-2.7), .1,.014, n=16) for s in (-1,1)], '#4c5a70', res=.35); knobs(-2.3, .72, -2.44, 4, .13); W.block(-2.08, -2.72, .38, .3)
W.add([lathe([(0,0), (.11,0), (.12,.02), (.12,.12), (.1,.12), (.1,.03)], (-2.24,.86,-2.7)), cap((-2.12,.95,-2.7), (-1.92,.98,-2.62), .012)], '#e8705c', res=.45)
W.add([lathe(curve([(0,0), (.09,0), (.105,.05), (.08,.12), (0,.14)], 3), (-1.92,.86,-2.76)), cap((-1.84,.93,-2.72), (-1.77,1.0,-2.68), .016,.01)] + ring((-1.92,1.02,-2.76), .055,.008, axis='z', n=10, a0=0, a1=180), '#5a9ab0', res=.42)
W.picture(-.75, 1.66, -3.06, .5, .4, 'fruit'); W.clock(.95, 1.95, -3.06, .16, '#e8785c'); W.wallshelf(-.72, 1.22, -3.06, .7, 'jars', '#c49464'); W.wallshelf(1.0, 1.5, -3.06, .7, 'mix', '#c49464')
W.hanglamp(-1.15, 1.82, -1.75, '#e8785c', .3); W.hanglamp(1.75, 1.82, -1.75, '#e8785c', .3); W.teaset(2.12, .61, -1.8, '#f0a45c', 1.05); rug(W, .15, -.85, 2.4, .6, '#e8907c', '#fff2dc', '#5a9cb4')
W.block(.35, -1.55, .33, .27); W.sign('Bếp thử nghiệm', (.15, 2.48, .02), 1.9, .34, bg='#4a90a0', edge='#2f6a7a')
W.house(-4.4, -3.7, w=2.9, d=2.7, wh=2.1, rh=3.5, wall=('clapboard', '#d8e8f4'), roof=('slate', '#8c9cc0'), chimney=(.8, 0)); W.window(-5.05, 1.2, -3.7, .6, .75, shutters='#e8886c'); W.door(-3.85, -3.7, .75, 1.6, '#3c80a6')
# water tower behind the right side
wx, wz = 5.2, -4.6; W.add([cap((wx+a*.75,0,wz+b*.55), (wx+a*.55,2.3,wz+b*.4), .06) for a in (-1,1) for b in (-1,1)] + [cap((wx-.68,1.1,wz+.5), (wx+.68,1.1,wz+.5), .035)], '#6f9cb4', res=.4); W.cyl((wx,2.3,wz), .85, 1.0, '#f4f0e4', res=.6); W.add(ring((wx,2.75,wz), .86,.03), '#e8785c', res=.4); W.add(lathe([(.95,0), (0,.5)], (wx,3.3,wz)), '#e8785c', 'trim', res=.6); W.block(wx, wz, .8)
W.lamp(-3.0, -.75, 2.05, '#5c7ca0'); W.tree(-6.1, -2.3, 1.05); pt(W, -2.75, -.35, .19, .3, '#4a88a6', fl='#f27a6a'); pt(W, 3.05, -.45, .2, .32, '#4a88a6', fl='#fff0dc'); W.bench(4.35, -1.15, 1.2); shr(W, 6.1, -2.0, .42, fl='#f29eb6'); W.sack(3.45, -1.55, .34)
W.zone('all', 0); W.orchard(n=6); W.forest(); W.mountains('soft'); W.bush(-18.6, -1.6, .5); W.bush(19.0, -1.7, .5)
W.finish(bake='nobake' not in sys.argv)
