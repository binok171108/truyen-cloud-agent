import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch07', zones=dict(a=-12, b=0, c=12.5), theme='desert', seed=7, path='sand', theme_over=dict(ground=['#e9d696', '#f6e6b0', '#cfd07c'], far=['#b8c878', '#ecdc9c'], density=.62, grass=['#d4e47c', '#a4c45c', '#7aa850', '#568a4a'], flowers=dict(butter=.6, pink=.6, daisy=.4)))
if os.environ.get('LIST'): track(W)
_terr0 = W._terrain
def terrain():   # sân hôm nay cỏ xanh, đất ven sông xanh dần về phía nước; giữa xóm vẫn là đất nắng
    _terr0(); me = W.terr.data; ca = me.color_attributes['Col']; c = np.empty(len(ca.data)*4, np.float32); ca.data.foreach_get('color_srgb', c); c = c.reshape(-1, 4); P = K(V(W.terr)); nz = nz3(P*np.array([1,0,1]), .55, 9)
    g = mix('#8cc258', '#b4dc78', ss(nz, -.4, .5)); a = ss(-P[:,0]+nz*.9, 5.2, 7.0)*.95; b = ss(-P[:,2]+nz*.8, 2.4, 4.4)*(P[:,0] > -7)*.62*(1-ss(-P[:,2], 15, 30)*.6); k = np.maximum(a, b)[:,None]; c[:,:3] = c[:,:3]*(1-k)+g*k; ca.data.foreach_set('color_srgb', c.ravel().astype(np.float32))
W._terrain = terrain
def wheat(x0, x1, z0, z1, rows=6, step=.17, h=.62, c0='#c8963c', c1='#ffe08a'):   # ruộng lúa mạch
    r = W.rs; V_, F_ = [], []
    for j in range(rows):
        z = z0+(z1-z0)*j/(rows-1); x = x0+r.uniform(0, step)
        while x < x1:
            y = W.h(W.x0+x, z); H = h*r.uniform(.85, 1.15); l = r.uniform(-.08, .08); b = len(V_); w = step*.62
            V_ += [(x-w, y+H*.62, z), (x-w*.25, y-.03, z), (x+w*.25, y-.03, z), (x+w, y+H*.62, z), (x+w*.5+l, y+H*1.02, z), (x+l, y+H*.72, z), (x-w*.5+l, y+H, z)]; F_ += [(b, b+1, b+5, b+6), (b+1, b+2, b+5), (b+2, b+3, b+4, b+5)]; x += step*r.uniform(.8, 1.2)
    W.mesh(V_, F_, lambda P, n: mix(c0, c1, ss(P[:,1]+nz3(P, 3)*.12, .1, h*.95)), 'foliage', bake=False, flip_to=(0,0,1)); W.clear(x0, x1, min(z0,z1)-.1, max(z0,z1)+.1)
def goat(x, z, yaw=0, s=1.0, c='#f4e4cc', c2='#b8805c'):   # dê nhà
    W.clay([([ell((0,.42,0), .27,.17,.15), cap((.2,.5,0), (.31,.68,0), .085,.07), ell((.37,.72,0), .115,.075,.075,(0,0,-14))], lambda P, n: mix(c, c2, ss(nz3(P, 5, 3), .12, .3))), ([cap((a,.36,q*.085), (a,.03,q*.09), .042,.032) for a in (-.17,.17) for q in (-1,1)], c), ([ell((.33,.745,q*.095), .035,.025,.06,(q*-24,0,0)) for q in (-1,1)]+[cap((-.27,.5,0), (-.33,.58,0), .035,.02)], c2), ([tube([(.32,.79,q*.035), (.29,.87,q*.05), (.22,.92,q*.06)], .017) for q in (-1,1)], '#8a7466'), ([ball((.405,.745,q*.064), .017) for q in (-1,1)], '#3a2a30'), ([cap((.38,.65,0), (.385,.58,0), .025,.01)], '#fffaf0')], (x, W._floor(x, z), z), yaw, s, voxel=.016, tris=900); W.block(x, z, .3*s, .16*s, yaw=yaw)
def mat(x, z, w, d, c0='#e0b070', c1='#f8e4b4', c2='#b8604c', y=None): rug2(W, x, z, w, d, c0, c1, c2, y)   # chiếu cói
def garland(x0, x1, y, z, n=8, col=('#e8d8b0', '#c8704c')):   # chùm hành, chà là treo dây
    W.add(cap((x0, y, z), (x1, y, z), .012), '#a87c58', 'wood', res=.2)
    for k in range(n): x = x0+(k+.5)*(x1-x0)/n; dots(W, [(x+.028*(j % 2-.5), y-.05-.055*j, z+.012*(j % 3)) for j in range(4+k % 2)], .038, col[k % len(col)])
CREAM, BLUE, TEAL = '#fbe8c4', '#3c80a6', '#458a88'
def mud(x, z, w, d, h, col='#f6dcb0', door=None, win=(), dc=BLUE, ladder=None, tex='plaster'):
    """flat-roofed mud-plaster house of the old river country: parapet, roof beams, cloth door"""
    W._walls(x-w/2, x+w/2, z, z-d, h, h, 'x', tex, col); W.box((x, h-.02, z-d/2), (w-.1, .06, d-.1), '#e8cc98', 'roof')
    for a, b, c, e in ((x, z, w+.12, .16), (x, z-d, w+.12, .16)): W.box((a, h+.06, b), (c, .34, e), col, 'architecture')
    for s in (-1, 1): W.box((x+s*w/2, h+.06, z-d/2), (.16, .34, d+.1), col, 'architecture')
    for k in range(int(w/.55)): W.add(cyl((x-w/2+.35+k*.55, h-.24, z-.05), (x-w/2+.35+k*.55, h-.24, z+.2), .055), DARK, 'wood', res=.3)
    W.box((x, .12, z-d/2), (w+.14, .26, d+.14), '#dcc49c', 'stone')
    if door is not None:
        W.box((x+door, .8, z+.01), (.86, 1.6, .06), '#c49464', 'trim'); W.box((x+door, .76, z+.045), (.7, 1.46, .04), dc, 'trim'); W.box((x+door, 1.0, z+.07), (.7, .08, .02), '#f4d06a', 'trim'); W.box((x+door, .4, z+.07), (.7, .08, .02), '#f4d06a', 'trim'); W.box((x+door, 1.66, z+.05), (1.06, .13, .12), DARK, 'wood')
    for cx, cy in win: W.box((x+cx, cy, z+.02), (.4, .46, .05), '#5c86a0', 'trim'); W.box((x+cx, cy+.28, z+.05), (.56, .09, .1), DARK, 'wood'); [W.box((x+cx-.12+.12*k, cy, z+.05), (.035, .46, .03), '#c49464', 'trim') for k in range(3)]
    if ladder is not None:
        for s in (-.17, .17): W.add(cap((x+ladder+s, .02, z+.5), (x+ladder+s*.9, h+.5, z+.08), .03), '#a87c58', 'wood', res=.2)
        for k in range(6): t = (k+.6)/6.6; W.add(cap((x+ladder-.17, .02+t*(h+.48), z+.5-.42*t), (x+ladder+.17, .02+t*(h+.48), z+.5-.42*t), .022), '#c49a70', 'wood', res=.16)
    W.clear(x-w/2-.1, x+w/2+.1, z-d-.1, z+.1); W.block(x, z-d/2, w/2+.08, d/2+.08)
def jar(x, z, s=.3, c='#d98a5c', y=None, band='#4a88a6', lite=False):
    y = W._floor(x, z) if y is None else y
    if lite: W.add(lathe([(.2*s,0), (.5*s,.5*s), (.44*s,.9*s), (.2*s,1.16*s), (.27*s,1.36*s), (0,1.3*s)], (x, y, z)), lambda P, n: mix(c, band, ss(P[:,1]-y-.84*s, 0, .02)*ss(y+1.0*s-P[:,1], 0, .02)), res=.2); return
    W.add(lathe(curve([(.18*s,0), (.46*s,.4*s), (.5*s,.75*s), (.3*s,1.12*s), (.2*s,1.24*s), (.28*s,1.38*s), (.2*s,1.38*s), (.12*s,1.2*s), (0,1.2*s)], 1), (x, y, z)), lambda P, n: mix(c, band, ss(.08*s-np.abs(P[:,1]-y-.76*s), 0, .02)), res=.26)
    if y < .3: W.clear(x-.4*s, x+.4*s, z-.4*s, z+.4*s); W.block(x, z, .5*s)
def kiln(x, z, r=.62, c='#e8b48c'):
    W.add(lathe(curve([(r,0), (r*1.02,.35), (r*.86,.8), (r*.5,1.12), (r*.24,1.22), (r*.26,1.42), (r*.14,1.42), (0,1.3)], 3), (x, 0, z)), lambda P, n: mix(c, '#cf9474', ss(np.sin(P[:,1]*26), .75, .98)*.55), 'stone', res=.36)
    W.add(extr([(-.24,0), (.24,0), (.24,.26), (.14,.42), (-.14,.42), (-.24,.26)], .2, (x, .05, z+r*.93)), '#5a5a78', 'stone'); W.add(ring((x, .3, z+r*1.04), .27, .055, axis='z', a0=0, a1=180, n=6), '#f4d4b0', 'stone', res=.4); W.box((x, .12, z+r*1.1), (.4, .06, .12), '#f08a4a', 'glow')
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def palm(x, z, s=1.0):   # cọ nhẹ
    r = W.rs; y = W.h(W.x0+x, z); b = r.choice((-1, 1))*r.uniform(.2, .45); T = (x+b*s, y+2.7*s, z); zs, W.zn = W.zn, 'all'
    pts = [(x+b*t*t*s, y-.05+t*2.75*s, z) for t in np.linspace(0, 1, 6)]; W.add([cyl(pts[i], pts[i+1], (.15-.012*i)*s, (.12-.012*i)*s) for i in range(5)], lambda P, n: mix('#a47c60', '#d4a884', ss(np.sin(P[:,1]*20/s), -.2, .6)), 'wood', res=.2, bake=False)
    for k in range(11):
        a = k*2*math.pi/11+r.uniform(-.2, .2); up = .55 if k % 2 else .2; L = (1.35 if k % 2 else 1.5)*s; V_, F_ = [], []; ca, sa = math.cos(a), math.sin(a)
        for i in range(6):
            t = i/5; d = L*t; h = up*s*math.sin(t*2.2)*.9-1.0*s*t*t*(.75 if k % 2 else 1.05); w = .24*s*math.sin(math.pi*min(1, t*.9+.1))**.7
            for q, dy in ((-1, -.10*s), (0, 0), (1, -.10*s)): V_.append((T[0]+ca*d-sa*q*w, T[1]+h+dy*(1 if t < 1 else 0), T[2]+sa*d+ca*q*w))
        for i in range(5):
            for j in (0, 1): F_.append((3*i+j, 3*i+j+1, 3*i+j+4, 3*i+j+3))
        c = lambda P, n, T=T: mix('#2f8468', '#b4dc6c', ss(np.hypot(P[:,0]-T[0]-W.x0, P[:,2]-T[2])/s*.55+(P[:,1]-T[1])*.5/s, .05, .75))
        W.mesh(V_, F_, c, 'foliage', flip_to=(0, 1, 0), bake=False); W.mesh([(a_, b_-.012, c_) for a_, b_, c_ in V_], F_, c, 'foliage', flip_to=(0, -1, 0), bake=False)
    for k in range(4): W.ball((T[0]+.13*s*math.cos(k*1.6), T[1]-.1*s, T[2]+.13*s*math.sin(k*1.6)), .09*s, '#c87a44', res=.2)
    W.clear(x-.2*s, x+.2*s, z-.2*s, z+.2*s); W.block(x, z, .2*s) if z > -3 else 0; W.zn = zs
def shelfpots(x, z, w, h, d, rows, col):
    W.shelf(x, z, w, h, d, rows, fill='none', col=col); r = W.rs; y0 = W._floor(x, z)
    for k in range(rows):
        xx = x-w/2+.14; yy = y0+.05+k*(h-.05)/rows
        while xx < x+w/2-.1: jar(xx, z+.02, r.uniform(.8, 1.0)*min(.24, (h/rows-.1)/1.45), r.choice(('#d98a5c', '#e8b088', '#7fb0b8', '#f0cc94', '#c8785a')), y=yy, band=r.choice(('#4a88a6', '#f6e0b0', '#8e6656')), lite=True); xx += .31
# ── a · sân nặn gốm của nhóm
W.zone('a')
W.house(-3.85, -2.75, w=3.3, d=3.0, wh=2.2, rh=3.8, wall=('plaster', '#fff0d0'), roof=('tiles', '#e8886e')); W.window(-4.7, 1.2, -2.75, .7, .85, shutters=TEAL, flowers=True); W.door(-3.15, -2.75, .84, 1.7, BLUE, arch=True); W.box((-3.15, .06, -2.5), (1.1, .12, .42), '#f0e2c8', 'stone')
W.paving(-5.5, -.98, -2.7, -.22, 'floortile', '#f8d8b4'); W.paving(3.1, 5.0, -2.2, -.22, 'floortile', '#f8d8b4')
W.room(1.05, -.55, w=4.0, d=2.4, h=2.15, wall=('clapboard', '#d2ebe4'), floor=('deck', '#fff0dc'), roof=('tiles', '#e8886e'), back_window=[(-.55, 1.35, .8, .75)], side=.55)
zw = -2.91; shelfpots(2.42, -2.7, 1.1, 1.62, .34, 4, '#e0b888'); W.shelf(-.5, -2.7, .78, 1.6, .32, 4, fill='mix', col='#8fb8b0'); W.curtain(.5, 1.35, zw, .8, .75, '#f2a892')
W.table(1.35, -2.5, .92, .46, .56, col='#e0b888', leg='#5a94a8'); jar(1.06, -2.5, .2, '#7ab4c8', y=.61); jar(1.32, -2.54, .15, '#f0c890', y=.61); W.vase(1.64, .61, -2.48, '#e88a6a', '#f2a0b4', .95)
W.wallshelf(1.35, 1.12, zw, .8, 'mix', '#c89868'); W.picture(1.2, 1.58, zw, .4, .34, 'flower'); W.clock(1.66, 1.6, zw, .14)
for k, c in enumerate(('#5a9cb4', '#e88a6a')): W.box((2.96, 1.2, -1.75-.42*k), (.04, .62, .3), c, 'trim', 'fabric'); W.ball((2.93, 1.56, -1.75-.42*k), .03, DARK, res=.25)   # tạp dề treo vách
W.hanglamp(.35, 1.72, -1.7, '#e8a04c', .4); rug2(W, .38, -.82, 2.1, .78, '#f0b06a', '#fff4e0', '#5a9cb4')
W.sign('Sân nặn gốm', (1.05, 2.4, -.12), 1.6, .32, bg=TEAL, edge='#2f6a70'); W.bunting((-.85, 2.05, -.45), (2.95, 2.05, -.45), 11, .2)
W.table(.35, -.85, 1.35, .6, .46, id='banNan', col='#e0b088', leg='#5a94a8'); W.chair(2.35, -1.75, -40, '#5a86ba', .9)
basket(W, 2.72, -.98, .19, .2, fill=('#d89070', '#e0a080', '#c87c5c')); basket(W, -.62, -1.75, .17, .24, col='#c8985c', fill='#e8c8a0')
kiln(-1.62, -1.72, .5, '#f0c8a4')
for r_ in range(3):   # củi xếp cạnh lò
    for k in range(4-r_): W.add(cyl((-2.62+.13*k+.065*r_, .075+.115*r_, -2.5), (-2.62+.13*k+.065*r_, .075+.115*r_, -2.05), .062), lambda P, n: mix('#a87c58', '#f0d0a0', (n[:,2] > .7)*1.0), 'wood', res=.3)
W.block(-2.45, -2.3, .3, .25)
W.table(-4.35, -1.55, 1.35, .42, .5, col='#e0b888', leg='#5a94a8'); [jar(-4.86+.26*k, -1.55, .2-.02*(k % 2), ('#e8b088', '#7ab4c8', '#f0cc94', '#d98a5c', '#8fbcc0')[k], y=.5, band=('#4a88a6', '#fff0d0', '#c8604c', '#f6e0b0', '#8e6656')[k], lite=True) for k in range(5)]   # bàn phơi gốm
herbbed(W, -5.05, -2.42, .9, .4, cols=('#f2788c', '#fff0c8', '#f2b84c')); climb(W, line((-2.2, .2, -2.62), (-2.2, 1.9, -2.62), 7)+line((-2.4, 2.02, -2.6), (-4.4, 2.06, -2.6), 8), .14, '#f0689c')
climb(W, line((3.14, .3, -.5), (3.14, 1.95, -.5), 7), .12, '#ffb45c')
lemon(W, 3.75, -1.55, 1.15, fr='#ffa64a'); W.sack(3.55, -2.35, .36, '#dcd4c4'); W.bench(4.75, -1.65, 1.2, '#5a94b0'); jar(5.75, -1.35, .42, '#e0946c'); jar(6.15, -1.2, .28, '#7fb0b8', band='#f6e0b0', lite=True)
W.fence(3.2, -2.55, 5.2, -2.55, 'picket'); W.fence(-6.9, -2.2, -5.75, -2.2, 'picket'); shr(W, -6.1, -1.7, .42, '#f8a8c0'); shr(W, 5.5, -2.1, .4, '#ffd85a'); shr(W, -6.9, -2.9, .55, '#f8b8c8')
palm(-6.6, -3.6, 1.05); palm(5.0, -3.4, 1.2)
# ── b · xóm gốm Lưỡng Hà
W.zone('b')
W.room(-.35, -.45, w=4.7, d=2.5, h=2.2, wall=('plaster', '#ffeccb'), floor=('dirt', '#ffffff'), roof=('planks', '#f0d4a4'), rtype='flat', side=.6, posts='#c89c70', beam='#a87c58', sill=0)
W.box((-.35, .32, -2.91), (4.66, .56, .05), '#6fa8b0', 'trim'); [W.add(extr([(-.13,-.13), (.13,-.13), (0,.13)], .03, (-2.45+.42*k, .78, -2.9)), ('#4f8fa8', '#e8946c')[k % 2], 'trim') for k in range(11)]
shelfpots(1.35, -2.7, 1.05, 1.5, .34, 3, '#dcb888'); shelfpots(-2.05, -2.7, .95, 1.5, .34, 3, '#dcb888')
W.box((-.4, 1.62, -2.88), (.8, .62, .05), '#7cc0e4', 'trim'); W.box((-.4, 1.98, -2.85), (1.0, .1, .1), DARK, 'wood'); [W.box((-.64+.16*k, 1.62, -2.85), (.04, .62, .04), '#c49464', 'trim') for k in range(4)]
mat(-1.2, -.84, 2.3, .84); mat(1.45, -1.5, .9, .62, '#d88a64', '#fbe8c0', '#4a8ca0')
garland(-1.5, -.95, 2.02, -2.4, 5); garland(.15, .75, 2.02, -2.4, 5, ('#c8704c', '#b8a05c')); basket(W, .32, -2.05, .2, .22, fill=('#d89070', '#c87c5c', '#e0a080')); basket(W, -.62, -2.6, .18, .26, col='#c8985c', fill='#e8d8b0')
for k in range(3): W.box((.62, .84+.16*k, -2.86), (.34, .025, .13), '#c49464'); [W.add(lathe([(0,0),(.035,0),(.06,.05),(.05,.055),(0,.02)], (.62+q*.1, .855+.16*k, -2.85)), ('#e0946c', '#7fb0b8', '#f0cc94')[(k+q) % 3], res=.25) for q in (-1, 0, 1)]   # giá bát nhỏ
W.table(-1.2, -.95, 1.62, .58, .44, id='banGom', col='#e0b482', leg='#a07a5c'); jar(.35, -2.6, .3, '#e8a878'); jar(.75, -2.55, .22, '#7fb0b8', band='#f6e0b0'); jar(-1.2, -2.6, .34, '#d98a5c')
W.box((.72, .1, -.95), (.72, .12, .66), '#c8d0cc', prof='stone'); W.block(.72, -.95, .36, .33); W.mark('beXoay', .72, .16, -.95)
mud(3.75, -2.6, 2.7, 2.6, 2.0, '#fbe4ba', door=-.5, win=[(.6, 1.25)], ladder=.95); mud(-4.45, -3.0, 2.5, 2.4, 2.3, '#f4d8ac', door=.35, win=[(-.6, 1.4)], dc='#c8705c'); mud(-5.6, -6.2, 3.4, 2.4, 3.1, '#f8e2bc', win=[(-.8, 2.2), (.4, 2.2)]); mud(4.7, -6.6, 3.0, 2.4, 3.4, '#f2d4a4', win=[(-.6, 2.5), (.5, 2.5)])
kiln(2.75, -1.3, .52, '#eab890'); [jar(3.75+.42*k, -1.75-.1*(k % 2), .32-.03*k, ('#d98a5c', '#e8b088', '#7fb0b8')[k], band=('#4a88a6', '#8e6656', '#f6e0b0')[k]) for k in range(3)]
W.table(-3.55, -1.35, 1.2, .5, .3, col='#e0bc8c'); [jar(-3.95+.27*k, -1.35, .2, ('#e8b088', '#d98a5c', '#8fbcc0', '#e8b088')[k], y=.3) for k in range(4)]
goat(5.15, -1.05, 205, 1.05)
# mái hiên lau trước nhà trái, khung dệt, vườn rau tưới nước
for q in (-1, 1): W.cyl((-4.45+q*1.05, 0, -1.95), .045, 1.72, '#a87c58', prof='wood', res=.3); W.block(-4.45+q*1.05, -1.95, .06)
W.mesh([(-5.7, 1.72, -1.8), (-3.2, 1.72, -1.8), (-3.2, 1.98, -3.05), (-5.7, 1.98, -3.05)], [(0,1,2,3)], '#fff0c8', 'architecture', 'bamboo', flip_to=(0,1,.3)); W.mesh([(-5.7, 1.69, -1.8), (-3.2, 1.69, -1.8), (-3.2, 1.95, -3.05), (-5.7, 1.95, -3.05)], [(0,1,2,3)], '#d8b888', 'architecture', 'bamboo', flip_to=(0,-1,0)); W.add(cap((-5.75, 1.72, -1.8), (-3.15, 1.72, -1.8), .05), '#a87c58', 'wood', res=.25)
garland(-5.35, -3.55, 1.66, -1.82, 9, ('#e8d8b0', '#c8704c', '#a8b05c'))
[W.add(cap((-5.62+q*.62, .02, -2.42), (-5.62+q*.62, 1.35, -2.5), .035), '#a07a5c', 'wood', res=.25) for q in (0, 1)]; W.add(cap((-5.7, 1.3, -2.48), (-4.92, 1.3, -2.48), .03), '#c49a70', 'wood', res=.25); W.mesh([(-5.55, .35, -2.44), (-5.07, .35, -2.44), (-5.07, 1.28, -2.47), (-5.55, 1.28, -2.47)], [(0,1,2,3)], lambda P, n: np.where((np.floor(P[:,1]*9) % 3 == 0)[:,None], hexrgb('#c8604c'), hexrgb('#f8e8c8')), 'trim', 'fabric', flip_to=(0,0,1)); [W.box((-5.31, .5+.26*k, -2.43), (.48, .07, .012), ('#4a8ca0', '#e8a04c', '#c8604c')[k], 'trim') for k in range(3)]
for k in range(1): herbbed(W, -5.6, -1.1, .85, .5, cols=('#d8f08c', '#f4f0c8'), wall='#e0c090')
basket(W, 4.45, -1.35, .2, .2, fill=('#a8604c', '#c87c54'))
palm(-3.1, -4.9, 1.2); palm(6.0, -3.0, 1.1);  W.shrub(-5.7, -1.8, .45); 
# đền trên bệ cao ở xa
W.zn = 'all'
for k, (w, h, y) in enumerate(((13, 2.2, .6), (9.4, 1.9, 2.8), (6, 1.8, 4.7))): W.box((1.4, y+h/2, -27), (w, h, 7-k*1.6), grad(('#c8b494', '#d8c4a0', '#f2ecdc')[k], ('#ecd8b0', '#f4e4c0', '#fffaf0')[k], y, y+h), 'distant', bake=False); [W.box((1.4-w/2+.5+j*(w-1)/8, y+h/2, -27+(7-k*1.6)/2), (.3, h*.86, .2), ('#b8a488', '#c8b494', '#8cb4c8')[k], 'distant', bake=False) for j in range(9)]
W.add(extr([(-1.1,0), (1.1,0), (.75,4.2), (-.75,4.2)], .5, (1.4, .6, -22.6), (-24, 0, 0)), '#e8d4ac', 'distant', bake=False)
W.zone('b')
# ── c · bến sông
W.zone('c')
W.water(-8.5, 9, -9.5, -3.3, -.2, 1.5); W.pier(1.6, 3.0, -5.6, -2.3, .07)
def reed(x, z, w, d, h):   # nhà sậy vòm
    n = 9; pr = [(math.cos(math.pi*k/n)*w/2, math.sin(math.pi*k/n)**.8*h) for k in range(n+1)]
    V_ = [(x+px, py, zz) for zz in (z, z-d) for px, py in pr]; m = n+1; F_ = [(k, k+1, m+k+1, m+k) for k in range(n)]
    ob = W.mesh(V_, F_, '#fff0c4', 'architecture', 'thatch'); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.reverse_faces(bm, faces=[f for f in bm.faces if f.calc_center_median().z > h*.5 and f.normal.z < 0]); bm.to_mesh(ob.data); bm.free()
    W.mesh([(x+px, py, z-.03) for px, py in pr], [tuple(range(m))], '#f4dca4', 'architecture', 'bamboo', flip_to=(0,0,1))
    for t in (0, .5, 1): W.add(tube([(x+px*1.03, py*1.03, z-d*t+(.02 if t == 0 else 0)) for px, py in pr], .07), '#d8b070', 'wood', res=.35)
    W.box((x, .68, z+.0), (.7, 1.36, .06), BLUE, 'trim'); W.box((x, 1.0, z+.04), (.7, .07, .02), '#f4d06a', 'trim'); W.box((x, 1.42, z+.02), (.95, .12, .1), DARK, 'wood'); W.clear(x-w/2, x+w/2, z-d, z+.1); W.block(x, z-d/2, w/2, d/2)
reed(-3.2, -2.0, 2.5, 1.9, 2.0)
def boat(x, z, s=1.0, y=-.16, c='#e8c47c', yaw=0):   # thuyền sậy
    pts = [(-1.05,.62,0), (-.85,.24,0), (-.45,.06,0), (0,.02,0), (.45,.06,0), (.85,.24,0), (1.05,.62,0)]; W.add([cyl(*[(a, b, q*(.24-.16*abs(a)**2)) for a, b, _ in pts[i:i+2]], .15, .15) for i in range(6) for q in (-1, 1)], lambda P, n: mix(c, '#b88c54', ss(np.sin(P[:,0]*16), .6, .95)), at=(x, y+.1, z), yaw=yaw, scale=s, res=.22)
[W.add(cap((x, .0, -.95), (x, .5, -1.0), .035), '#a07a5c', 'wood', res=.3) for x in (.75, 1.35, 1.95)]; W.add(cap((.65, .44, -.97), (2.05, .44, -.97), .03), '#c49a70', 'wood', res=.3); W.block(1.35, -.97, .72, .08); W.clear(.6, 2.1, -1.05, -.6)   # giá tựa bánh xe
boat(4.2, -4.4, 1.1, yaw=8); boat(-.6, -5.6, 1.15, yaw=-12); W.box((-.6, .7, -5.6), (.05, 1.5, .05), DARK, 'wood'); W.mesh([(-.55, 1.45, -5.58), (-.55, .5, -5.58), (.35, .55, -5.5)], [(0, 1, 2)], '#fff4dc', 'trim', flip_to=(0, 0, 1)); W.mesh([(-.55, 1.45, -5.6), (-.55, .5, -5.6), (.35, .55, -5.52)], [(0, 2, 1)], '#fff4dc', 'trim', flip_to=(0, 0, -1))
# chòi chứa lúa có mái che + bao lúa
W.room(4.7, -1.25, w=2.3, d=1.4, h=1.75, wall=('plaster', '#ffe9c0'), floor=('dirt', '#ffffff'), roof=('thatch', '#ffffff'), rtype='shed', side=0, posts='#b08860', beam='#a87c58'); [W.sack(x, z, .38, c) for x, z, c in ((4.0, -2.2, '#f0dcb0'), (4.55, -2.25, '#e8d0a0'), (5.5, -1.75, '#e4d4b4'))]; W.wallshelf(4.95, 1.02, -2.61, 1.0, 'jars', '#b08860'); W.wallshelf(3.98, 1.3, -2.61, .55, 'jars', '#b08860'); garland(3.7, 5.7, 1.68, -1.35, 12, ('#e8d8b0', '#c8704c', '#a8b05c')); mat(4.75, -1.75, 1.3, .6, '#d88a64', '#fbe8c0', '#4a8ca0'); basket(W, 4.95, -1.75, .19, .22, fill=('#f0d890', '#e8c878')); jar(3.85, -1.5, .28, '#7fb0b8', band='#f6e0b0')
for k in range(3):   # đống lúa bó
    x, z = -5.6+.75*k, -1.55-.25*(k % 2); W.add(lathe([(.13,0),(.16,.12),(.09,.36),(.14,.52),(.2,.72),(.1,.8),(0,.76)], (x, .02, z)), lambda P, n: mix('#d8a850', '#ffe28a', ss(P[:,1]*.9+np.sin(np.arctan2(P[:,2]-z, P[:,0]-x)*9)*.15, .1, .75)), res=.45); W.cyl((x, .33, z), .125, .06, '#a87c58', res=.3); W.clear(x-.25, x+.25, z-.25, z+.25); W.block(x, z, .24)
jar(-1.55, -2.3, .4, '#e0946c'); jar(-1.1, -2.15, .28, '#7fb0b8', band='#f6e0b0'); jar(1.15, -2.45, .32, '#e8b088')
for x, z, s in ((.4, -2.95, .4), (.9, -3.1, .5), (-1.9, -3.3, .5), (3.5, -2.9, .45), (6.7, -3.0, .5), (-5.6, -3.2, .5)):   # lau sậy
    for j, a in enumerate(np.linspace(0, 6, 9)):
        bx, bz, tx, tz, hh = x+math.cos(a)*.16, z+math.sin(a)*.1, x+math.cos(a)*.4, z+math.sin(a)*.25, (1.0+.3*(j % 3))*s*2-.1; q = lambda P, n: mix('#3f8460', '#c4dc7c', ss(P[:,1], 0, 1.0))
        for f in (1, -1): W.mesh([(bx-.035, -.2, bz), (bx+.035, -.2, bz), ((bx+tx)/2+.03, hh*.6, (bz+tz)/2), (tx, hh, tz), ((bx+tx)/2-.03, hh*.6, (bz+tz)/2)], [(0, 1, 2, 3, 4)], q, 'foliage', flip_to=(0, 0, f), bake=False)
        if j % 3 == 0: W.add(cyl((tx, hh-.12, tz), (tx, hh+.1, tz), .03, .02), '#a8704c', 'foliage', res=.17)
palm(-6.4, -2.7, 1.2); W.rock(1.1, -3.0, .3, '#ecdcb8'); W.rock(6.2, -1.0, .26, '#f0dcb8')
# ruộng lúa mạch, dê, thuyền kéo lên bờ, giá phơi cá, giỏ và hoa ven sông
wheat(-7.4, -5.0, -2.9, -1.95, 5, .2); goat(-4.55, -1.2, -25, 1.0); goat(-5.2, -.95, 200, .82, '#d8a884', '#fff0dc')
garland(-.7, .55, .98, -2.35, 7, ('#a8c4cc', '#8fb0c0')); [W.add([cap((x-.12, 0, -2.35), (x, 1.02, -2.35), .025), cap((x+.12, 0, -2.35), (x, 1.02, -2.35), .025)], '#a07a5c', 'wood', res=.2) for x in (-.72, .57)]; W.block(-.08, -2.35, .75, .1)
basket(W, -2.05, -1.55, .2, .22, fill=('#a8604c', '#c87c54')); basket(W, 3.35, -1.6, .22, .2, col='#c8985c', fill=('#f0d890', '#e8c878')); basket(W, 2.95, -1.75, .17, .24)
W.add([ring((2.55, .05+.05*k, -1.95), .16-.015*k, .028, n=12) for k in range(3)], '#e0cc98', res=.3)   # cuộn dây thừng
for x, z, s_ in ((-1.35, -2.75, .34), (3.0, -2.55, .36), (6.0, -1.9, .45), (-4.2, -2.75, .4)): shr(W, x, z, s_, '#f2a0b8', ('#5a9468', '#b8d088'))
W.mesh([(-4.35, .16, -1.93), (-3.75, .16, -1.93), (-3.75, .96, -1.95), (-4.35, .96, -1.95)], [(0,1,2,3)], '#e8c47c', 'trim', 'fabric', flip_to=(0,0,1)); W.cyl((-1.98, 0, -2.0), .03, 1.5, '#a07a5c', prof='wood', res=.22); W.add(extr([(0,0), (.1,.0), (.13,.3), (.05,.42), (-.03,.3)], .03, (-2.03, 1.35, -2.0)), '#c49464', 'wood', res=.3)
mud(-5.2, -12.2, 3.0, 2.2, 2.3, '#f8e2bc', win=[(-.6, 1.5), (.5, 1.5)]); mud(5.2, -13.2, 3.4, 2.2, 2.7, '#f2d4a4', win=[(-.8, 1.8), (.4, 1.8)])
for zc_, xs_ in (('b', (-4.4, -3.1, 3.0, 4.3)), ('c', (-4.5, -3.2, 2.6, 4.1))):
    W.zone(zc_)
    for x in xs_:
        z = 1.2+W.rs.uniform(-.05, .1); shr(W, x, z, .13, None, ('#5a9468', '#c0d888')); dots(W, [(x+W.rs.uniform(-.17, .17), .1+W.rs.uniform(.02, .12), z+.05+W.rs.uniform(0, .06)) for _ in range(9)], .03, W.rs.choice(('#f27a6a', '#ffd45c', '#f8a8c0')))
W.zone('all', 0); W.orchard(n=5, zr=(-14, -10)); W.forest(.65); W.mountains('mesa'); W.bush(-17.8, -1.8, .5)
slim(W, .85); os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
