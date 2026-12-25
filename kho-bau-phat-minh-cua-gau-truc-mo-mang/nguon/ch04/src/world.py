import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch04', zones=dict(a=-12, b=0, c=12), theme='meadow', seed=4, path='dirt'); track(W); small(W)
def khoai_row(z, x0, x1, n, fl='#ffffff'):   # a ridge of earth with leafy potato plants
    W.add([ell(((x0+x1)/2, .0, z), (x1-x0)/2+.15, .13, .24)], lambda P, k: mix('#a8744c', '#d0a070', ss(k[:,1]+nz3(P,7)*.5, -.2, 1)), 'stone', res=.5, smooth_=False); W.clear(x0-.1, x1+.1, z-.16, z+.16)
    for i in range(n):
        x = x0+(x1-x0)*(i+.5)/n+W.rs.uniform(-.06,.06); s = W.rs.uniform(.85,1.15)
        W.add([ell((x+a*.13*s, .2+.05*b, z+.05*b), .15*s, .13*s, .13*s, (0,0,-a*24)) for a, b in ((-1,0),(1,0),(0,1.3))[:3 if z > -2.5 else 2]], lambda P, k: mix('#2f8a58', '#9cd860', ss(k[:,1]+nz3(P,9)*.6, -.5, .9)), 'foliage', res=.25 if z > -2.5 else .2, smooth_=False)
        dots(W, [(x+W.rs.uniform(-.12,.12), .39+W.rs.uniform(0,.05), z+W.rs.uniform(.02,.12)) for q in range(3 if z > -2.5 else 1)], .034, W.rs.choice((fl,'#e0c4f4')))
# ── a · quầy bếp ngoài vườn khoai tây
W.zone('a')
W.room(1.15, -.45, w=3.9, d=2.4, h=2.15, wall=('clapboard', '#cfeae6'), floor=('floortile', '#fff4e0'), roof=('shingle', '#5fa0b4'), back_window=[(-1.1, 1.3, .8, .75)], side=.5, beam='#fcf8f0')
W.awning(1.15, 2.2, -.36, 4.2, .62, '#f0a04c', '#fffaf0', .24, 11); W.sign('Bếp vườn khoai', (1.15, 2.62, -.3), 1.7, .34, bg='#458a88', edge='#2f6670')
W.table(.8, -1.2, 1.7, .62, .52, id='banVuon'); W.shelf(2.62, -2.62, .85, 1.55, .28, 4, fill='none', col='#e0bc88'); W.box((1.35, 1.72, -2.79), (1.3, .05, .16), '#d8b080')
for k, c in enumerate(('#e0794f', '#4a88a6', '#f0b84a', '#82c086')): W.cyl((.9+k*.3, 1.745, -2.76), .085, .16, c, r2=.1, res=.25)
for k, c in enumerate(('#7f98ac', '#d98a5c', '#7f98ac')): W.add([cyl((.95+k*.4, 1.42, -2.8), (.95+k*.4, 1.42, -2.74), .13), box((.95+k*.4, 1.6, -2.77), .018, .09, .012)], metal(c, '#ffffff', '#5c6d86'), res=.5)
for k, z in enumerate((-1.15, -1.95, -2.75)): khoai_row(z, -6.0, -1.55, 9 if k < 2 else 7)
W.house(-3.6, -5.6, w=3.4, d=2.6, wh=1.9, rh=3.4, wall=('clapboard', '#ffe9c4'), roof=('tiles', '#ec8a74')); W.window(-4.4, 1.05, -5.6, .6, .7, shutters='#458a88'); W.door(-3.0, -5.6, .8, 1.5, '#3c80a6', arch=True)
# scarecrow, wheelbarrow, sacks and crates of potatoes
W.cyl((-5.0, 0, -2.35), .035, 1.35); W.box((-5.0, .98, -2.35), (1.0, .05, .05)); W.clay([([ell((-5.0,.86,-2.33), .2,.28,.13), cap((-5.0,.98,-2.33),(-5.42,.96,-2.33),.07), cap((-5.0,.98,-2.33),(-4.58,.96,-2.33),.07)], '#4a88b8'), (ball((-5.0,1.27,-2.33), .15), speck('#f0d89c','#d8b468',16)), ([ell((-5.0,1.36,-2.33), .27,.025,.25), ell((-5.0,1.43,-2.33), .14,.09,.13)], '#e8b85c'), (ring((-5.0,1.385,-2.33), .14, .02), '#e0574c')], voxel=.022, tris=760)
def khoai_dong(x, y, z, r, n, s=.075):
    for k in range(n): a = k*2.4; q = r*math.sqrt(k/n); W.add(ell((x+math.cos(a)*q, y+s*.6+(1-(q/r)**2)*r*.42, z+math.sin(a)*q*.7), s*1.25, s, s, (0, k*50, k*30)), speck('#e6bc74', '#c08c50', 26), res=.22, bake=False, smooth_=False)
W.crate(-.95, -.95, .42); khoai_dong(-.95, .36, -.95, .16, 8); W.crate(3.5, -.75, .44); khoai_dong(3.5, .38, -.75, .17, 8); W.sack(3.45, -1.35, .36); 
W.add([box((0,.36,0), .3,.03,.24,.01), box((0,.47,-.24), .32,.11,.02,.01), box((0,.47,.24), .32,.11,.02,.01), box((-.3,.47,0), .02,.11,.24,.01), box((.3,.47,0), .02,.11,.24,.01), cap((.28,.36,-.2),(.95,.44,-.2),.022), cap((.28,.36,.2),(.95,.44,.2),.022), cap((.3,.35,-.17),(.36,.02,-.17),.022), cap((.3,.35,.17),(.36,.02,.17),.022)], '#4f94b0', at=(-3.35,0,-.42), yaw=12); W.add(cyl((-3.68,.16,-.40),(-3.68,.16,-.33),.16), '#5a5f7c', res=.6); khoai_dong(-3.35, .43, -.42, .24, 13); W.block(-3.3, -.42, .45, .25); W.clear(-3.8,-2.6,-.7,-.15)
W.fence(-6.4, -4.2, -1.4, -4.2, 'picket'); W.tree(5.1, -2.5, 1.15); shr(W, 4.7, -1.55, .42, fl='#f8c0d0'); W.bush(-6.6, -4.8, .5)
# trong bếp: quầy bếp có bồn rửa dưới cửa sổ, tủ lạnh nhỏ, kệ đầy lọ và rau củ, dây tỏi, chùm rau thơm, đồng hồ, tranh, thảm
ZA = -2.85+.04; yc = counter(W, .33, -2.58, 1.9, .42, .74, '#fff2dc', '#4a88a6', '#8cc0cc', 4); W.curtain(.05, 1.3, ZA, .8, .75, '#f2a87c')
W.box((.05, yc-.005, -2.56), (.46,.03,.28), '#c4d4de', 'trim'); W.box((.05, yc+.012, -2.56), (.38,.01,.2), '#8ca4b8', 'trim'); W.add(tube([(.05,yc,-2.73), (.05,yc+.17,-2.73), (.05,yc+.19,-2.66), (.05,yc+.13,-2.62)], .013), '#a8bccc', res=.35)
basket(W, .62, yc, -2.55, .13, ('#e8604c','#f2b43c','#e8604c')); W.box((-.42,yc+.14,-2.68), (.24,.3,.025), '#d8a868', rot=(-10,0,0)); jug(W, -.2, yc, -2.6, 1.0, '#f0b84a'); [W.cyl((.92+.11*k,yc,-2.62), .042, .1+.02*k, ('#7ab8c8','#e88a7a','#a8cc84')[k], res=.4) for k in range(3)]
W.box((1.66,.66,-2.58), (.58,1.2,.46), '#a8dcd8', r=.05); W.box((1.66,.98,-2.345), (.52,.5,.015), '#c4ece8', 'trim'); W.box((1.66,.38,-2.345), (.52,.58,.015), '#c4ece8', 'trim'); [W.box((1.46,y,-2.325), (.025,h_,.03), '#6a8ca4', 'trim') for y, h_ in ((.86,.16),(.56,.2))]; W.block(1.66, -2.58, .3, .24); [W.box((1.62+.11*k,1.06-.13*k,-2.332), (.075,.065,.01), c, 'trim', rot=(0,0,8-16*k)) for k, c in enumerate(('#ffe08a','#f4a0b0'))]; W.vase(1.72, 1.26, -2.6, '#fffaf0', '#f28aa4', .8)
for k in range(4):
    y0 = .1+.375*k
    for q in range(3):
        x = 2.34+.27*q; m = (k*2+q) % 5
        if m == 0: basket(W, x, y0, -2.6, .1, ('#e6bc74','#d8a860'), n=5)
        elif m == 1: W.cyl((x,y0,-2.62), .07, .17, '#f6d08a', res=.4); W.cyl((x,y0+.17,-2.62), .055, .03, '#c86a5c', res=.36)
        elif m == 2: [plate(W, x, y0+.018*j, -2.6, .1, '#fffaf0', ('#5a9cb4','#f0a04c')[j%2]) for j in range(3)]
        elif m == 3: W.cyl((x,y0,-2.62), .065, .14, '#a8d8b8', res=.4); W.cyl((x,y0+.14,-2.62), .05, .03, '#4a88a6', res=.36)
        else: W.add([ell((x,y0+.075,-2.6), .085,.08,.08)], '#f0a04c' if k else '#e8944c', res=.4); W.cyl((x,y0+.14,-2.6), .014, .04, '#5a8a4c', res=.3)
W.clock(-.55, 1.62, ZA, .13, '#f0a04c'); garlic(W, 2.14, 1.98, ZA+.04, 6, L=.55); herbs(W, .62, 2.06, ZA+.05, '#6fae62', 1.1); rug(W, .75, -.72, 1.9, .5, '#7cc0c4', '#fff6e2', '#f0a04c'); W.hanglamp(.2, 1.72, -1.5, '#f0a04c', .3); W.hanglamp(1.4, 1.72, -1.5, '#f0a04c', .3); stool(W, 2.1, -1.35, '#f0a04c')
basket(W, 1.45, .57, -1.35, .12, ('#7cbf60','#a8dc6c','#e8604c')) if 0 else None
# vườn: luống rau, bình tưới, cọc tên luống, xẻng cắm đất, tổ ong gỗ
bed(W, 4.0, 5.9, -.62, 'cachua'); bed(W, 5.2, 6.9, -1.35, 'carot')
for x, c in ((-1.45,'#fffaf0'), (-6.15,'#fffaf0')): W.box((x,.2,-1.0), (.03,.4,.03), '#a8744c'); W.box((x,.42,-.98), (.3,.2,.025), c, 'trim'); W.add([ell((x,.42,-.963), .075,.052,.008, (0,0,20))], '#e0b068', res=.4)
W.add([cap((-1.75,.12,-2.35), (-1.62,.95,-2.4), .022)], '#b88458', res=.35); W.add([ell((-1.77,.1,-2.35), .1,.16,.02, (0,0,-9))], '#8ca4b8', res=.4)

# ── b · bếp nhà hàng ven hồ Saratoga
W.zone('b')
W.water(-7.0, 21.5, -17.0, -4.9, -.16, 1.5)
W.room(.1, -.3, w=5.3, d=2.9, h=2.3, wall=('clapboard', '#fff1d6'), floor=('floortile', '#e4eef0'), roof=('slate', '#7fa4bc'), rtype='shed', back_window=[(-1.0, 1.45, .95, .85), (.35, 1.45, .95, .85)], side=.6, beam='#4f8f9c', posts='#f8f4ea', ridge=None)
W.table(-.55, -1.1, 2.0, .62, .52, col='#e8d4b0', leg='#5a88a4', id='banBep'); W.shelf(-2.05, -2.95, .95, 1.7, .3, 4, fill='none', col='#e0c8a0')
# gang: bếp lò gang đốt củi
W.box((1.75, .33, -1.75), (1.15, .62, .68), '#4a5f80', r=.03); W.box((1.75, .665, -1.75), (1.25, .05, .78), '#38496a'); W.box((1.75, .36, -1.4), (.5, .34, .03), '#5c7698'); W.box((1.75, .36, -1.378), (.36, .16, .02), '#ff9c4c'); [W.box((1.62+k*.13, .36, -1.366), (.03, .2, .02), '#38496a') for k in range(3)]; [W.ball((1.3+k*.9, .5, -1.4), .035, '#e8c060', res=.35) for k in range(2)]
W.cyl((2.12, .69, -1.98), .085, 1.7, '#54698c'); W.cyl((2.12, .69, -1.98), .11, .06, '#38496a'); W.cyl((1.38, .69, -1.98), .13, .17, '#d98a5c', r2=.15, res=.6); W.block(1.75, -1.75, .62, .4); W.clear(1.1, 2.4, -2.2, -1.3); W.mark('bepLo', 1.72, .69, -1.62)
W.box((1.75, 1.85, -3.12), (1.3, .06, .1), '#8e6656'); 
for k, (c, r) in enumerate((('#d98a5c', .14), ('#8fa8bc', .17), ('#d98a5c', .12))): W.add([cyl((1.32+k*.42, 1.5, -3.13), (1.32+k*.42, 1.5, -3.05), r), box((1.32+k*.42, 1.5+r+.08, -3.09), .02, .1, .014)], metal(c, '#fff4e4', '#7486a0' if k == 1 else '#a8603e'), res=.55)
W.crate(-2.2, -.95, .44, col='#e0b880'); W.barrel(2.45, -.75, .22, .46, '#6c98a8')
for k in range(8): a = k*2.4; q = .15*math.sqrt(k/8); W.add(ell((-2.2+math.cos(a)*q, .44, -.95+math.sin(a)*q), .09, .07, .07, (0,k*50,k*30)), speck('#e6bc74', '#c08c50', 26), res=.22, bake=False, smooth_=False)
W.sign('Chuyện kể ở Saratoga, năm 1853', (.1, 2.62, .12), 2.9, .34, bg='#4f8f9c', edge='#35697c'); W.lamp(-3.2, -.5, 2.0); W.tree(-7.0, -2.2, 1.15)
# trong bếp năm xưa: tủ dài dưới cửa sổ, rèm, giá gỗ đầy bát đĩa, dây tỏi, rau thơm phơi khô, rổ trứng, bánh mì, đồng hồ, thảm sợi
ZB = -3.2+.04; yb = counter(W, -.25, -2.92, 2.3, .44, .78, '#f4dcae', '#5a90a4', '#a8ccd0', 4); [W.curtain(x, 1.45, ZB, .95, .85, '#8cc4c4') for x in (-.9, .45)]
W.add([ell((-1.12,yb+.06,-2.88), .15,.075,.085, (0,14,0)), ell((-.86,yb+.055,-2.82), .13,.065,.075, (0,-20,0))], speck('#e0a05c','#c07c40',18), res=.42); jug(W, -.52, yb, -2.9, 1.15, '#5a9cb4'); basket(W, -.18, yb, -2.86, .14, ('#fff4e4','#f4dcc0')); W.add([cyl((.2,yb,-2.88), (.2,yb+.1,-2.88), .13)], '#f6cc68', res=.5); W.box((.26,yb+.05,-2.76), (.09,.1,.04), '#fff0b8', 'trim'); [W.add([ell((.55+.17*k,yb+.085,-2.88), .095,.085,.095)], lambda P, n: mix('#5fae68','#d8f0a0', ss(n[:,1],-.3,.9)), res=.36, smooth_=False) for k in range(2)]
for k in range(4):
    y0 = .1+.413*k
    for q in range(3):
        x = -2.36+.3*q; m = (k+q*2) % 5
        if m == 0: [plate(W, x, y0+.02*j, -2.93, .115, '#fffaf0', '#5a88a4') for j in range(3)]
        elif m == 1: W.add(lathe([(.06,0),(.1,.09),(.055,.19),(.068,.22),(0,.2)], (x,y0,-2.93)), '#d98a5c', res=.4)
        elif m == 2: plate(W, x, y0, -2.99, .125, '#fffaf0', '#e8a04c', up=True)
        elif m == 3: basket(W, x, y0, -2.92, .11, ('#e6bc74','#d8a860'), n=5)
        else: W.cyl((x,y0,-2.93), .08, .15, '#a8c8d0', res=.4); W.cyl((x,y0+.15,-2.93), .085, .025, '#fff4e0', res=.36)
garlic(W, -.225, 2.02, ZB+.05, 7, L=.72); [herbs(W, x, 2.22, ZB+.05, c, 1.25, f) for x, c, f in ((-1.55,'#7cae6c',None), (1.06,'#8ab070','#b490dc'), (1.24,'#6fae62',None))]; W.add([cap((-1.62,2.2,ZB+.04), (1.3,2.2,ZB+.04), .012)], '#a8744c', res=.3)
W.wallshelf(-1.7+.02, 1.92, ZB, .01, 'jars') if 0 else None; rug(W, -.55, -.56, 2.1, .46, '#e8946c', '#fff2dc', '#4a88a0'); W.hanglamp(-.55, 1.78, -1.4, '#4f8f9c', .4); logs(W, 2.25, -2.62, .55, 3, .06, .36); W.clock(2.42, 1.62, ZB, .13, '#4f8f9c')
# sân sau: kho củi, giếng bơm, luống rau thơm, hàng rào, ghế nghỉ
W.house(-4.95, -2.45, w=2.7, d=2.3, wh=1.9, rh=3.2, axis='z', wall=('clapboard', '#cfe4dc'), roof=('shingle', '#e09478'), ridge='#c87860'); W.door(-4.45, -2.45, .8, 1.5, '#3c80a6'); W.window(-5.5, 1.15, -2.45, .5, .6, flowers=True); logs(W, -5.7, -2.05, .9, 3, .08, .4); pump(W, -3.45, -1.55)
W.bench(-4.7, -1.1, 1.3, '#7fb0c0'); shr(W, -6.55, -1.5, .45, fl='#fff6ec'); bed(W, 3.35, 4.95, -1.35, 'cai'); bed(W, 3.35, 4.95, -2.05, 'carot'); reeds(W, [(-3.6+.5*k, -4.35-.12*(k%3)) for k in range(4)]+[(3.4+.45*k, -4.3-.15*(k%2)) for k in range(5)])
# ── c · hiên bàn ăn ven hồ
W.zone('c')
W.house(-4.35, -2.7, w=3.3, d=3.2, wh=2.7, rh=4.2, wall=('clapboard', '#fffaf0'), roof=('slate', '#8c9cc0'), ridge='#7484a8', chimney=(.8, -.4)); W.window(-5.2, 1.3, -2.7, .65, .95, shutters='#458a88', flowers=True); W.door(-3.75, -2.7, .9, 1.7, '#3c80a6', arch=True); W.window(-4.35, 2.95, -2.7, .6, .6, arch=True); W.steps(-3.75, -2.4, 1.2, 2); pt(W, -2.85, -2.2, .2, .3, '#e8a878', fl='#f29eb6')
def gazebo(x0, x1, zf, zb, wh, rh):
    W.pier(x0, x1, zb, zf, .12, posts=False); W.box(((x0+x1)/2, .05, zf+.03), (x1-x0+.1, .14, .08), '#e8dcc4', 'wood')
    for x in (x0+.08, x1-.08):
        for z in (zf-.08, zb+.08): W.box((x, wh/2+.06, z), (.12, wh, .12), TRIM, 'trim'); W.block(x, z, .1)
    W.box(((x0+x1)/2, wh+.06, zf-.08), (x1-x0+.1, .16, .12), TRIM, 'trim'); W.box(((x0+x1)/2, wh+.06, zb+.08), (x1-x0+.1, .16, .12), TRIM, 'trim')
    W._rp = 'roofo'; W._roof(x0, x1, zf, zb, wh+.12, rh, 'x', .32, 'shingle', '#ee9478', ridge='#d87860'); W._rp = 'roof'
    for x in (x0, x1): W.mesh([(x,wh+.1,zf),(x,wh+.1,zb),(x,rh,(zf+zb)/2)], [(0,1,2)], '#fff1d6', 'architecture', 'clapboard'); W.mesh([(x,wh+.1,zf),(x,wh+.1,zb),(x,rh,(zf+zb)/2)], [(2,1,0)], '#fff1d6', 'architecture', 'clapboard')
gazebo(-1.75, 3.35, -.12, -3.0, 2.08, 2.8)
for q in (.5, .86): W.box((.8, q, -2.9), (4.9, .06, .06), TRIM, 'trim'); W.box((3.27, q, -1.55), (.06, .06, 2.7), TRIM, 'trim')
[W.box((-1.55+k*.235, .49, -2.9), (.045, .7, .04), TRIM, 'trim') for k in range(21)]; [W.box((3.27, .49, -2.8+k*.235), (.04, .7, .045), TRIM, 'trim') for k in range(12)]
W.block(.8, -2.92, 2.5, .08); W.block(3.3, -1.55, .06, 1.4)
def ban_an(x, z, id=None, r=.46, cloth='#fffdf6'):
    W.add([lathe(curve([(r*1.02, .2), (r*.98, .36), (r, .5), (r*.97, .525), (0, .525)], 3), (x, .12, z))], lambda P, n: mix(cloth, '#a8c8e0', ss(np.sin(np.arctan2(P[:,2]-z, P[:,0]-x)*9), .1, 1)*.35*ss(-P[:,1], -.6, -.5)), res=.6 if r > .4 else .4); W.cyl((x, .12, z), .2, .05, '#5a88a4'); W.block(x, z, r); W.clear(x-r, x+r, z-r, z+r)
    if id: W.mark(id, x, .645, z)
ban_an(.75, -1.05, 'banKhach', .5); ban_an(-1.0, -2.3, None, .36, '#d8ecf4'); ban_an(2.65, -2.25, None, .36, '#d8ecf4')
for x, z, y, c in ((-1.0, -2.3, .645, '#e8f4fa'), (2.65, -2.25, .645, '#e8f4fa')): W.add(lathe([(0,0),(.05,0),(.065,.08),(.03,.14),(.04,.17),(0,.17)], (x, y, z)), '#4a88b0', res=.5); [W.ball((x+math.cos(k*1.3)*.06, y+.24+.03*(k%2), z+math.sin(k*1.3)*.05), .045, ('#f29eb6','#ffd85a','#fff6ec')[k%3], res=.3) for k in range(5)]
for x, z, a in ((-1.6, -2.35, 80), (-.42, -2.3, -80), (2.08, -2.3, 80), (.75, -2.38, 0)): W.chair(x, z, a, '#5a86ba')
W.table(2.75, -.75, .72, .46, .52, col='#e8d4b0', leg='#5a88a4', id='banPhu')
W.pier(4.1, 5.0, -9.5, -2.2, .05); W.bench(4.9, -1.35, 1.2, '#7fb0c0'); W.lamp(4.0, -.55, 2.1); W.lamp(-2.35, -.5, 2.1); W.bunting((-1.7, 2.06, -.02), (3.3, 2.06, -.02), 14, .2, ('#f27a6a','#fffaf0','#7ab4ec','#fffaf0'))
W.sign('Hồ Saratoga', (5.95, .95, -.9), 1.3, .34, post=True)
# bày bàn: đĩa, ly nước, khăn; tủ bánh ngọt; giỏ hoa treo; bồn hoa bên lan can; thảm; đèn lồng giấy
for x, z in ((-1.0,-2.3), (2.65,-2.25)): plate(W, x-.2, .645, z+.12, .085); plate(W, x+.2, .645, z+.12, .085, c2='#f0a04c'); [W.cyl((x+s*.1,.645,z+.22), .022, .07, '#cfeaf4', r2=.03, res=.36) for s in (-1,1)]
W.cyl((.4,.645,-1.18), .024, .08, '#cfeaf4', r2=.034, res=.4); W.cyl((1.1,.645,-1.2), .03, .1, '#f6d08a', res=.4); W.cyl((1.1,.745,-1.2), .022, .02, '#fff4e4', res=.36); plate(W, 1.08, .645, -.92, .095); W.box((.4,.652,-.86), (.13,.012,.17), '#f29a86', 'trim', rot=(0,18,0))
yt = counter(W, 1.72, -2.68, .86, .36, .6, '#fff2dc', '#5a88a4', '#9cc4d0', 2); W.cyl((1.52,yt,-2.68), .03, .1, '#fffaf0', res=.36); plate(W, 1.52, yt+.09, -2.68, .15, '#fffaf0', '#fffaf0'); W.cyl((1.52,yt+.11,-2.68), .115, .1, '#f6c8b4', res=.5); W.cyl((1.52,yt+.205,-2.68), .12, .025, '#fffaf0', res=.5); dots(W, [(1.52+.08*math.cos(k*1.05),yt+.245,-2.68+.08*math.sin(k*1.05)) for k in range(6)], .022, '#e8506a'); jug(W, 1.95, yt, -2.66, 1.2, '#7ab8c8')
[hangpot(W, x, 1.72, -.24, f, c, .15, .38) for x, f, c in ((-1.05,'#f29eb6','#4a88a6'), (.8,'#ffd85a','#e08a5c'), (2.65,'#f27a6a','#4a88a6'))]; [W.flowerbox(x, .82, -3.05, 1.0) for x in (-.05, 3.0-.75)]; rug(W, .75, -.95, 2.2, 1.35, '#8cc4d0', '#fff6e4', '#e88a7a')
[W.lantern(x, 1.78, -2.86, .1, c) for x, c in ((-1.0,'#f6b86c'), (2.2,'#f6b86c'))]; W.add([cap((-1.7,1.98,-2.86), (3.3,1.98,-2.86), .008)], '#8e6656', res=.22); [W.add([cap((x,1.9,-2.86), (x,1.98,-2.86), .006)], '#8e6656', res=.2) for x in (-1.0,2.2)]
# nhà thuyền nhỏ, mái chèo dựng vách, phao, lau sậy
W.house(7.25, -2.6, w=2.5, d=2.0, wh=1.9, rh=3.1, axis='z', wall=('clapboard', '#f4c4b0'), roof=('shingle', '#6f9cb0'), ridge='#527c94'); W.door(7.25, -2.6, 1.1, 1.5, '#3c80a6'); W.add(ring((8.1,1.2,-2.52), .17, .045, axis='z', n=16), lambda P, n: np.where((np.sin(np.arctan2(P[:,1]-1.2, P[:,0]-W.x0-8.1)*4) > 0)[:,None], hexrgb('#f27a6a'), hexrgb('#fffaf0')), res=.42)
for k in range(2): W.add([cap((6.2+.13*k,.05,-2.36), (6.28+.13*k,1.5,-2.52), .02), ell((6.29+.13*k,1.6,-2.53), .06,.2,.015)], ('#f0c078','#e8a86c')[k], res=.34)
reeds(W, [(3.75+.4*k, -4.35-.12*(k%2)) for k in range(2)]+[(5.4+.42*k, -4.75) for k in range(4)]+[(-2.6+.35*k, -4.4) for k in range(3)]); shr(W, 8.7, -1.5, .42, fl='#f8c0d0')
def thuyen(x, z, s=1.0, c='#e0574c', yaw=0, sail=True):
    W.clay([(ell((0,.1,0), .8,.2,.3), lambda P, n: mix(c, '#fffaf0', ss(P[:,1], .12, .17))), (ell((0,.24,0), .66,.1,.21), '#b0845c')] + ([(cap((.05,.2,0),(.05,1.75,0),.03), '#a07c60')] if sail else [([box((-.25,.22,0),.05,.02,.24,.01), box((.25,.22,0),.05,.02,.24,.01)], '#e8c890')]), (x,-.2,z), yaw, s, voxel=.03, tris=420)
    if sail: V_ = [(x+.1*s,.1*s,z),(x+.1*s,1.5*s,z),(x+.85*s,.16*s,z+.1),(x-.0*s,.1*s,z),(x-.0*s,1.35*s,z),(x-.55*s,.14*s,z+.1)]; W.mesh(V_, [(0,2,1),(3,4,5)], '#fffdf6', 'trim', flip_to=(0,0,1), bake=False); W.mesh([(a,b,c_-.02) for a,b,c_ in V_], [(0,1,2),(3,5,4)], '#fffdf6', 'trim', flip_to=(0,0,-1), bake=False)
thuyen(-1.2, -9.5, 1.15, '#e0574c'); thuyen(2.2, -13.0, 1.2, '#4a88b8'); thuyen(5.6, -5.6, .9, '#4f9e8a', 24, False); W.zone('b'); thuyen(-4.6, -8.6, 1.1, '#f0a04c'); W.zone('c')
W.tree(-6.6, -1.9, 1.15, 'birch'); W.tree(9.6, -2.6, 1.2)
W.zone('all', 0); W.orchard(n=7); W.forest(density=.8); W.mountains('soft'); W.bush(18.6, -1.6, .5)
report(); W.finish(bake='nobake' not in sys.argv)
