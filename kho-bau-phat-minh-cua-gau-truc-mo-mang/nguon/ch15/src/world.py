import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
DUNE = [(19.4, -9.5, 4.4, 2.2, 1.5), (6.2, -9.0, 4.6, 2.2, 1.7), (13.0, -11.0, 6.0, 1.6, .35), (24.5, -8.5, 4.5, 2.2, 1.2)]
def ground(x, z, y):   # soft dunes behind the flying field
    for cx, cz, rx, rz, h in DUNE: d = ((x-cx)/rx)**2+((z-cz)/rz)**2; y += h*math.exp(-d*1.6)
    return y
W = World('/home/user/book/ch15', zones=dict(a=-12.5, b=0, c=13), theme='coast', seed=15, path='sand', ground=ground)
def pan(x0, x1, z0, z1, col='#fff6e0', lift=.026):   # sand laid on the same grid as the ground, so it follows the dunes and no grass shows through
    gx = [float(v)-W.x0 for v in np.arange(W.xmin-8, W.xmax+8, .75) if x0 <= v-W.x0 <= x1]; gz = [float(v) for v in np.r_[np.arange(-14, 5, .75), np.arange(5, 15, 2.0)] if z0 <= v <= z1]; n = len(gx); V_ = [(x, W.h(W.x0+x, z)+(lift if 0 < i < n-1 and 0 < j < len(gz)-1 else -.03), z) for j, z in enumerate(gz) for i, x in enumerate(gx)]
    W.mesh(V_, [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(len(gz)-1) for i in range(n-1)], col, 'stone', 'sand', uvs=[(v[0]/2.4, -v[2]/2.4) for v in V_], flip_to=(0,1,0), smooth_=True); W.clear(x0, x1, z0, z1)
def balloon(x, y, z, R, cols, basket=True, prof='trim', s=1.0, n=16, rows=9):
    V_, F_ = [], {k: [] for k in range(len(cols))}; pr = [(math.sin(math.pi*t)**.72 if t < .62 else math.sin(math.pi*.62)**.72*(1-(t-.62)/.38*.74), t) for t in np.linspace(0.0, 1, rows)]
    for r, t in pr:
        for i in range(n): a = 2*math.pi*i/n+.2; V_.append((x+max(.001,r)*R*math.cos(a), y-t*R*2.15, z+max(.001,r)*R*math.sin(a)))
    for j in range(rows-1):
        for i in range(n): F_[(i//2) % len(cols)].append((j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n, j*n+(i+1) % n))
    for k, c in enumerate(cols):
        ob = W.mesh(V_, F_[k], (lambda P, nn, c=c: mix(mix(c, '#6a6aa8', np.array([.28]))[0], c, ss(nn[:,1]*.5+nn[:,2]*.5-nn[:,0]*.3, -.7, .5))), prof, smooth_=True, bake=False); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bm.to_mesh(ob.data); bm.free()
        for f in ob.data.polygons:
            c_ = f.center; 
            if f.normal.x*(c_.x-W.x0-x)+f.normal.y*(c_.y+z) < 0: f.flip()
    if basket:
        yb = y-R*2.15-R*.5; bw = R*.22; W.add([cap((x+a*R*.2,y-R*2.12,z+b*R*.2), (x+a*bw*.9,yb+bw*.8,z+b*bw*.9), .008+R*.006) for a in (-1,1) for b in (-1,1)], '#b08a68', prof if prof == 'distant' else 'prop', res=.2, bake=False); W.box((x,yb,z), (bw*2,bw*1.5,bw*2), '#d8a868' if prof != 'distant' else '#e0b88c', prof if prof == 'distant' else 'prop', bake=False)
def bike(x, y, z, s=1.0, col='#e8604c', yaw=0, tilt=0):   # old safety bicycle, seen from the side
    T = lambda p: (x+(p[0]*math.cos(math.radians(yaw)))*s, y+p[1]*s, z+(-p[0]*math.sin(math.radians(yaw))+(p[2] if len(p) > 2 else 0))*s)
    for cx in (-.36, .36): W.add(tube([T((cx+.25*math.cos(t), .26+.25*math.sin(t))) for t in np.linspace(0, 2*math.pi, 17)], .017*s), '#5a5470', res=.24); W.add([cap(T((cx,.26)), T((cx+.24*math.cos(t), .26+.24*math.sin(t))), .005*s) for t in np.linspace(0, 6.283, 8, endpoint=False)], '#e4ecf2', res=.18); W.add(ball(T((cx,.26)), .026*s), '#f0c45c', res=.3)
    A_, B_, C_, D_, E_ = (-.36,.26), (-.04,.24), (-.16,.6), (.24,.62), (.36,.26); W.add([cap(T(p), T(q), .016*s) for p, q in ((A_,B_), (A_,C_), (B_,C_), (C_,D_), (B_,D_), (D_,E_))]+[cap(T(D_), T((.21,.76)), .013*s), cap(T((.21,.76,-.13)), T((.21,.76,.13)), .012*s), cap(T((.21,.76,.13)), T((.13,.74,.13)), .013*s)], col, res=.3); W.add(ell(T((-.17,.67)), .09*s, .026*s, .05*s), '#8a5a48', res=.35); W.add(tube([T((-.04+.075*math.cos(t), .24+.075*math.sin(t), .02)) for t in np.linspace(0, 6.283, 9)], .008*s), '#f0c45c', res=.2)
# ── a · vườn khinh khí cầu
W.zone('a')
pan(-4.2, 2.2, -3.2, .3)
balloon(-3.6, 4.3, -3.6, 1.22, ('#f27a6a','#fffaf0','#5aa4c8','#fffaf0'))
W.box((-3.6, .28, -3.6), (.72,.56,.72), '#d8a868'); [W.box((-3.6, .1+.14*k, -3.235), (.72,.03,.02), '#a87848') for k in range(4)]; W.box((-3.6, .57, -3.6), (.8,.07,.8), '#8e6656'); W.add([cap((-3.6+a*.33,.58,-3.6+b*.33), (-3.6+a*.26,1.75,-3.6+b*.26), .018) for a in (-1,1) for b in (-1,1)], '#b08a68', res=.3); W.block(-3.6, -3.6, .45); [W.sack(-3.6+dx, -3.02, .22) for dx in (-.55, .55)]
for s in (-1, 1): W.add(tube([(-3.6+s*.4,.5,-3.4), (-3.6+s*.8,.18,-3.05), (-3.6+s*1.05,.0,-2.85)], .014), '#e0cc98', res=.25); W.cyl((-3.6+s*1.05,-.02,-2.85), .035, .16, '#8e6656', res=.4)
W.room(1.55, -.9, w=3.0, d=2.0, h=2.05, wall=('clapboard', '#d4ebf2'), floor=('deck', '#ffffff'), roof=('shingle', '#f0917a'), back_window=[(.5, 1.38, .8, .7)], side=.55, posts='#fffaf0', beam='#4a90a8'); W.table(1.4, -2.2, 1.7, .56, .55, id='banGap', col='#e2bc88', leg='#4a8aa8')
W.curtain(2.05, 1.38, -2.86, .8, .7, '#f8d06a'); W.picture(1.05, 1.5, -2.86, .55, .42, 'sea', '#fffaf0'); W.wallshelf(1.0, 1.12, -2.86, .7, 'books', '#c49464'); W.shelf(2.65, -2.68, .6, 1.2, .26, 3, fill='mix', col='#d8b080')
for k, (dx, c) in enumerate(((-.62,'#f27a6a'), (-.42,'#5aa4c8'), (-.52,'#ffd45c'))): W.box((1.4+dx,.61+.012*k,-2.25+.05*k), (.26,.012,.2), c, rot=(0,(8,-12,20)[k],0))
W.vase(2.05, .6, -2.25, '#f0a45c', '#f28aa4'); W.sign('Vườn khinh khí cầu', (1.55, 2.35, -.43), 1.75, .32, bg='#4a90a8', edge='#33687c'); W.bunting((.15, 2.0, -.82), (2.95, 2.0, -.82), 9, .18)
# windsock and a kite on the fence
W.cyl((-1.05,0,-2.65), .035, 2.6, '#fffaf0', res=.5); W.add([cyl((-1.05+.2*k,2.48-.035*k*k,-2.65), (-.85+.2*k,2.45-.035*(k+1)**2+.035,-2.65), .13-.018*k, .115-.018*k) for k in range(4)], lambda P, n: np.where((np.floor((P[:,0]+1.05)/.2) % 2 < 1)[:,None], hexrgb('#f27a5a'), hexrgb('#fffaf0')), res=.42); W.block(-1.05, -2.65, .1)
W.fence(-7.0, -2.0, -5.4, -2.0); W.fence(3.4, -2.2, 5.2, -2.2); W.add(extr([(0,-.34), (.24,.06), (0,.3), (-.24,.06)], .02, (4.2,.95,-2.12), (0,0,14)), lambda P, n: np.where(((P[:,0]-4.2)*(P[:,1]-.95) > 0)[:,None], hexrgb('#f2b84c'), hexrgb('#4aa0b8')), res=.5); W.add(tube([(4.12,.63,-2.1), (4.02,.45,-2.08), (4.14,.3,-2.07), (4.02,.14,-2.06)], .01), '#e8604c', res=.2)
balloon(4.4, 9.2, -19, 1.9, ('#ffd45c','#fffaf0','#e8789a'), prof='distant'); balloon(-7.5, 10.4, -24, 2.1, ('#6cb88c','#fffaf0'), prof='distant')
W.tree(-6.2, -3.4, 1.05); W.tree(5.6, -3.2, 1.1); shr(W, -5.6, -1.4, .4, fl='#f8c0d0'); pt(W, -.35, -1.15, .2, .32, '#3f86a4', fl='#ffd85a'); pt(W, 3.4, -.95, .2, .32, '#3f86a4', fl='#f29eb6'); W.bench(4.5, -1.2, 1.15); W.rock(-2.1, -2.5, .24)
# ── b · tiệm xe đạp ở Dayton
W.zone('b')
W.room(-.35, -.35, w=5.0, d=2.8, h=2.35, wall=('clapboard', '#fff2d6'), floor=('deck', '#ffffff'), roof=('slate', '#8fb0c8'), rtype='flat', back_window=[(.0, 1.6, 1.0, .75)], side=.6, posts='#fbf6ea', beam='#3f8494')
W.table(.0, -1.5, 1.9, .66, .56, id='banTho', col='#d8a878', leg='#4a86a6')
bike(-2.0, .06, -2.35, 1.05, '#e8604c'); bike(-1.75, 1.42, -2.98, .82, '#3f86b0'); bike(1.35, 1.42, -2.98, .82, '#f2b84c'); [W.cyl((x,2.1,-2.98), .012, .22, '#5a5470', res=.3) for x in (-1.95,-1.5,1.15,1.6)]; W.block(-2.0, -2.35, .6, .15)
W.box((1.45, .95, -3.1), (1.3,.62,.04), '#7cb0c0'); W.box((1.45, .95, -3.11), (1.38,.7,.04), TIMBER)   # tool board
for k in range(6): x = .95+.2*k; W.add([cap((x,1.12,-3.06), (x,.88-.03*(k%3),-3.06), .014)]+([ring((x,.8-.03*(k%3),-3.06), .035,.011, axis='z', n=8, a0=-60, a1=240)] if k % 2 else [box((x,1.13,-3.05), .05,.02,.02,.006)]), ('#e8eef2','#f0c45c','#e8785c')[k % 3], res=.3)
W.table(1.55, -2.72, 1.3, .45, .55, col='#c89460', leg='#8e6656'); [W.add(tube([(1.15+.36*k+.16*math.cos(t), .78, -2.7+.16*math.sin(t)) for t in np.linspace(0,6.283,13)], .018), '#5a5470', res=.24) for k in (0,)]; W.add(tube([(1.15+.13*math.cos(t), .64, -2.7+.13*math.sin(t)) for t in np.linspace(0,6.283,13)], .022), '#e8785c', res=.24); W.crate(1.85, -2.7, .3, y=.61, col='#e2b880'); W.cyl((1.5,.61,-2.62), .05, .14, '#5a9ab4', res=.4)
W.hanglamp(-1.0, 1.86, -1.6, '#e8785c', .3); W.hanglamp(.9, 1.86, -1.6, '#e8785c', .3); W.clock(.0, 2.17, -3.11, .11, '#e8a04c'); W.crate(-2.45, -1.35, .4, col='#e2b880'); rug(W, -.1, -.78, 2.0, .56, '#6aa4b8', '#fff2dc', '#e8a05c'); W.picture(-.92, 1.5, -3.11, .4, .34, 'hill')
W.sign('Tiệm xe đạp anh em Wright', (-.35, 2.66, -.02), 2.75, .34, bg='#3f8494', edge='#2c6270')
W.house(4.4, -3.3, w=3.3, d=2.9, wh=2.7, rh=3.0, axis='x', wall=('brick', '#f0c0a8'), roof=('slate', '#9cb4cc')); W.awning(4.4, 2.0, -3.27, 2.9, .5, '#4a90a8', '#fffaf0', .22, 9); W.door(5.35, -3.3, .8, 1.7, '#3c80a6'); W.window(3.9, 1.1, -3.3, 1.5, 1.0); bike(3.75, .02, -2.72, .95, '#4a9a80', 0); W.block(3.75, -2.72, .55, .12)
W.house(-5.3, -3.7, w=3.0, d=2.8, wh=2.2, rh=3.7, wall=('clapboard', '#ddeef2'), roof=('shingle', '#e89a84')); W.window(-5.85, 1.2, -3.7, .65, .85, shutters='#458a88', flowers=True); W.door(-4.7, -3.7, .75, 1.6, '#3c80a6')
W.lamp(2.7, -.75, 2.05, '#4c6c8c'); W.lamp(-3.55, -.8, 2.05, '#4c6c8c'); pt(W, -3.2, -.35, .19, .3, '#4a88a6', fl='#f27a6a'); pt(W, 3.2, -1.6, .2, .32, '#d98a5c', fl='#fff0dc'); W.tree(6.4, -9.0, 1.1); W.fence(-7.2, -2.0, -4.1, -2.0); brl(W, 2.55, -1.75, .2, .42, '#5a9ab4')
# ── c · bãi cát Kitty Hawk
W.zone('c')
W.water(-16, 19, -62, -15.6, y=-.25, shore=1.6); pan(-8.4, 9.2, -14.1, 13.5)
W.room(-3.7, -2.9, w=2.7, d=2.3, h=2.0, wall=('planks', '#f8e0bc'), floor=('deck', '#fff0d8'), roof=('planks', '#aebccc'), rtype='gable', rh=2.9, side=.9, posts='#d8b48c', beam='#a87c5c', ridge='#7c8ea8')
W.table(-3.9, -4.6, 1.5, .5, .55, col='#c89460'); W.crate(-3.1, -4.6, .42); W.box((-4.3,.75,-4.6), (.34,.24,.26), '#4a86a0'); W.cyl((-3.75,.61,-4.6), .06, .18, '#e8785c', res=.4); W.wallshelf(-3.7, 1.35, -5.16, 1.2, 'jars', '#a87c5c'); W.barrel(-2.75, -3.4, .2, .44, '#5a9ab4')
W.house(-6.4, -4.2, w=2.0, d=2.2, wh=1.7, rh=2.5, wall=('planks', '#f0dcc4'), roof=('planks', '#a4b4c8'), corner='#c8a488', trimcol='#b08a70'); W.door(-6.4, -4.2, .7, 1.4, '#3c80a6'); W.window(-7.05, 1.0, -4.2, .4, .4); W.cyl((-5.8,2.1,-5.0), .06, .7, '#7c90a8', res=.5)
W.cyl((-2.15,0,-2.75), .035, 2.5, '#a87c5c', res=.5); W.mesh([(-2.12,2.45,-2.75), (-1.55,2.4,-2.72), (-1.1,2.46,-2.78), (-1.1,1.98,-2.78), (-1.55,1.9,-2.72), (-2.12,1.95,-2.75)], [(0,1,4,5), (1,2,3,4)], '#e8604c', 'trim', flip_to=(0,0,1), bake=False); W.mesh([(-2.12,2.45,-2.76), (-1.55,2.4,-2.73), (-1.1,2.46,-2.79), (-1.1,1.98,-2.79), (-1.55,1.9,-2.73), (-2.12,1.95,-2.76)], [(5,4,1,0), (4,3,2,1)], '#c84c44', 'trim', flip_to=(0,0,-1), bake=False); W.block(-2.15, -2.75, .1)   # the red cloth that called the life-savers
# launching rail
W.box((-1.0, .06, -1.35), (3.2,.07,.12), '#c89460'); [W.box((-2.5+.5*k, .03, -1.35), (.09,.06,.42), '#a87c5c') for k in range(7)]; W.box((-1.0, .105, -1.35), (3.2,.02,.05), '#b8c8d4'); W.clear(-2.7, .7, -1.7, -1.0)
# old box camera on a tripod
cx, cz = 4.0, -.45; W.add([cap((cx+math.cos(a)*.26,0,cz+math.sin(a)*.22), (cx,.68,cz), .017) for a in (.5,2.6,4.7)], '#a87c5c', res=.35); W.box((cx,.8,cz), (.24,.24,.22), '#7a4c40', r=.02); W.add([box((cx-.15,.8,cz), .03,.085,.085,.01), box((cx-.2,.8,cz), .025,.07,.07,.01)], '#4a5a74', res=.4); W.add(cyl((cx-.22,.8,cz), (cx-.27,.8,cz), .045), BRASS if False else '#f0c45c', res=.5); W.mesh([(cx-.05,.94,cz+.13), (cx+.17,.94,cz+.13), (cx+.2,.55,cz+.16), (cx-.02,.6,cz+.16)], [(0,1,2,3)], '#4a5a8a', 'prop', flip_to=(0,0,1), bake=False); W.block(cx, cz, .25)
for x, z, rx, rz in ((1.9, -2.6, .75, .3), (4.8, -1.7, .6, .24), (-1.2, -3.5, .5, .2)): W.add(ell((x,.0,z), rx, .022, rz), lambda P, n, x=x: mix('#a8d8ec','#f0fbff', ss(nz3(P, 5), -.3, .6)), 'prop', res=.7); W.add(ell((x,-.004,z), rx*1.08, .02, rz*1.14), '#e8d4a8', res=.6)   # frozen puddles
for x, z in ((2.7,-3.6), (4.2,-3.2), (5.6,-2.6), (-5.2,-1.5), (5.9,-.9), (.2,-4.2), (-4.7,-.75), (3.3,-4.6), (6.4,-3.2), (-1.9,-4.4), (5.0,-5.0), (1.2,-4.9), (-.9,-5.2)):   # tufts of beach grass
    y = W.h(W.x0+x, z); V_, F_ = [], []
    for k in range(9): a = R_a = k*.7; q = .07+.05*(k%3); h = .3+.08*((k*5)%4); b = len(V_); V_ += [(x+math.cos(a)*q-.012,y,z+math.sin(a)*q*.6), (x+math.cos(a)*q+.012,y,z+math.sin(a)*q*.6), (x+math.cos(a)*q*2.4+.09,y+h,z+math.sin(a)*q*1.4)]; F_.append((b,b+1,b+2))
    W._two(V_, F_, lambda P, n, y=y: mix('#a8a458','#f0e0a0', ss(P[:,1]-y, 0, .35)))
W.add([cap((-.95,.06,-2.55), (.1,.1,-2.8), .075, .05), cap((-.3,.1,-2.7), (-.12,.26,-2.62), .03, .015)], wood('#d8c0a4','#a88c7c'), res=.45); W.block(-.42, -2.68, .5, .12)   # driftwood
W.add([lathe([(0,0), (.09,0), (.11,.18), (.095,.18), (.08,.03)], (-1.75,.0,-3.05))], '#5a9ab4', res=.45); W.sack(-5.55, -1.35, .34); W.crate(5.7, -1.55, .42); W.crate(5.62, -1.55, .3, y=.42); W.books(-3.3, .56, -4.6, 3, 1.1, lying=True)
for x in (3.2, 3.9, 4.6, 5.3, 6.0): W.add(cap((x,W.h(W.x0+x,-5.4)-.05,-5.4), (x+.03,W.h(W.x0+x,-5.4)+.55,-5.4), .022), '#c8a888', 'wood', res=.35)
W.add(tube([(x,W.h(W.x0+x,-5.4)+(.42 if k % 2 == 0 else .3),-5.4) for k, x in enumerate((3.2,3.55,3.9,4.25,4.6,4.95,5.3,5.65,6.0))], .012), '#e8d8b4', res=.25)
W.fence(4.6, -4.4, 7.0, -4.0, 'rope'); W.crate(-5.15, -2.5, .42); W.sign('Kitty Hawk 1903', (4.85, .95, -2.5), 1.35, .34, bg='#5a94ac', edge='#3f6c80', post=True)
W.zone('all', 0); [W.tree(x, z, k) for x, z, k in ((-17.0, -8.6, 1.15), (-9.2, -10.2, 1.2), (-4.6, -9.6, 1.1), (3.2, -10.5, 1.15))]; 
r = random.Random(5)
for x in np.arange(-34, 5.5, 4.2): W.tree(float(x)+r.uniform(-1,1), -20-r.uniform(0,5), 1.1+r.uniform(0,.35))
W.mountains('low', col=['#8cc4cc','#b0dadc','#dcf0ee'])
W.finish(bake='nobake' not in sys.argv)
