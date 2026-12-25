import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch05', zones=dict(a=-12, b=0, c=12), theme='tropic', seed=5, path='dirt'); track(W); small(W)
RED, TEAL, ROOF = '#cf6250', '#3f8a96', '#6f93a8'
def tre(x, z, s=1.0, n=4, leaves=10):   # light bamboo clump (the shared one costs 2000 triangles)
    r, y0 = W.rs, W.h(W.x0+x, z); V_, F_ = [], []
    for k in range(n):
        ax, az = x+r.uniform(-.45,.45)*s, z+r.uniform(-.3,.3)*s; H = r.uniform(2.6,3.8)*s; ln = r.uniform(-.2,.2)*s; at = lambda t: (ax+ln*t*t*2, y0-.05+H*t, az)
        W.add([cyl(at(a), at(b), .05*s, .04*s) for a, b in ((0,.45),(.45,1))], lambda P, n_: mix('#8cc04e', '#4a9450', ss(np.sin(P[:,1]*9/s+k), .3, .95)*.6), 'foliage', res=.17)
        for q in range(leaves):
            t = r.uniform(.42,1); bx, by, _ = at(t); a = r.uniform(0,6.28); L = r.uniform(.38,.68)*s; dx, dz = math.cos(a), math.sin(a)*.6; b = len(V_)
            V_ += [(bx,by,az),(bx+dx*L*.5-dz*.07*s,by-.02*s-.05*s,az+dz*L*.5+dx*.07*s),(bx+dx*L,by-.24*s,az+dz*L),(bx+dx*L*.5+dz*.07*s,by+.05*s,az+dz*L*.5-dx*.07*s)]; F_.append((b,b+1,b+2,b+3))
    W._two(V_, F_, lambda P, n_: mix('#4a9c50', '#b4de6c', ss(nz3(P,4), -.5, .6))); z > -3 and W.block(x, z, .3*s); W.clear(x-.3*s, x+.3*s, z-.25*s, z+.25*s)
def lan(x0, x1, z, h=1.25, col='#f4c8ac'):   # garden wall with a tiled cap
    W.box(((x0+x1)/2, h/2, z), (x1-x0, h, .2), col, 'architecture', 'plaster'); W.box(((x0+x1)/2, .1, z), (x1-x0+.02, .22, .28), '#d8d4c8', 'stone')
    for s in (-1, 1): W.box(((x0+x1)/2, h+.05, z+s*.12), (x1-x0+.1, .05, .3), ROOF, 'roof', 'curvedtile', rot=(s*28, 0, 0))
    W.box(((x0+x1)/2, h+.13, z), (x1-x0+.14, .09, .1), '#557a92', 'trim'); W.clear(x0-.1, x1+.1, z-.2, z+.2); W.block((x0+x1)/2, z, (x1-x0)/2, .15)
# ── a · chòi thủ công bên bụi tre
W.zone('a')
W.water(-6.6, -2.6, -5.2, -2.5, -.16, 1.0)
W.room(.95, -.4, w=4.0, d=2.5, h=2.15, wall=('plaster', '#d8efe4'), floor=('deck', '#ffffff'), roof=('thatch', '#fff0c8'), back_window=[(-1.15, 1.3, .8, .75)], side=.5, posts='#6aa8b0', beam='#4a9a9c')
W.table(.65, -1.2, 1.7, .62, .5, id='banGiay'); W.shelf(2.4, -2.68, .95, 1.55, .28, 4, fill='none', col='#e0bc88')
W.add(tube([(.1,1.95,-2.78),(.7,1.86,-2.76),(1.3,1.86,-2.76),(1.85,1.95,-2.78)], .008), '#a07c60', res=.4)
for k, (c, d) in enumerate((('#f8b4c4','#e0574c'), ('#a8d8f0','#3f7ea0'), ('#ffe08a','#e88a3c'), ('#b8e0a8','#3f8a58'))): W.box((.28+k*.44, 1.68, -2.755), (.3, .34, .012), '#fffdf4', rot=(0,0,(-4,3,-2,5)[k])); W.box((.28+k*.44, 1.7, -2.745), (.22, .2, .012), c, rot=(0,0,(-4,3,-2,5)[k])); W.ball((.28+k*.44, 1.7, -2.735), .055, d, res=.4)
W.sign('Chòi giấy bên bụi tre', (.95, 2.6, -.0), 2.1, .34, bg='#458a88', edge='#2f6670'); [W.lantern(x, 1.82, -.2, .12, c) for x, c in ((-.6,'#f27a6a'), (.3,'#ffd85a'), (1.6,'#7cc0a0'), (2.5,'#f29eb6'))]; W.add([cap((x,1.95,-.2), (x,2.12,-.2), .006) for x in (-.6,.3,1.6,2.5)], '#8e6656', res=.2)
W.add([lathe([(.12,0),(.19,.34),(.2,.35),(.2,.38),(.17,.38),(.1,.05),(0,.05)], (-.95,.05,-.62))], lambda P, n: mix('#d8a45c', '#9c6a40', ss(np.sin(P[:,1]*90)*np.sin(np.arctan2(P[:,2]+.62,P[:,0]+.95)*14), -.1, .6)), res=.6); W.mark('sotGiay', -.95, .05, -.62); W.block(-.95, -.62, .2)
# trong chòi: tủ thấp để lọ màu và bút lông, kệ đầy giấy màu, đèn lồng, quạt giấy, nón lá, đèn ông sao, hạc giấy, chiếu cói
ZA = -2.9+.04; yc = counter(W, .75, -2.66, 1.7, .36, .62, '#f6dcae', '#4a94a0', '#8cc8c4', 4); W.curtain(-.2, 1.3, ZA, .8, .75, '#f4b46c')
W.cyl((.12,yc,-2.66), .055, .11, '#fffaf0', res=.4); [W.add([cap((.12+.02*(k-1.5),yc+.08,-2.66), (.12+.045*(k-1.5),yc+.3,-2.67), .007), ell((.12+.047*(k-1.5),yc+.32,-2.67), .012,.028,.012)], ('#c8604c','#a07c60','#4a94a8','#e8a04c')[k], res=.26) for k in range(4)]
for k, c in enumerate(('#e8604c','#f2c04c','#5aa0d0','#7cbf60')): W.cyl((.36+.12*k,yc,-2.6), .042, .07, '#fffaf0', res=.38); W.cyl((.36+.12*k,yc+.066,-2.6), .036, .012, c, res=.36)
[W.box((1.0,yc+.012+.022*k,-2.66), (.3-.02*(k%2),.02,.22), c, rot=(0,(-6,4,-3,7)[k],0)) for k, c in enumerate(('#fffaf0','#f8b4c4','#a8d8f0','#ffe08a'))]; jar(W, 1.38, yc, -2.66, .1, .22, '#e08a5c'); rolls(W, 1.38, yc+.16, -2.66, 5, .024, .3)
for k in range(4):
    y0 = .1+.375*k
    for q in range(3):
        x = 2.12+.28*q; m = (k*2+q) % 5
        if m == 0: [W.add([cap((x-.06+.06*j,y0+.035,-2.8), (x-.06+.06*j,y0+.035,-2.56), .03)], ('#f8b4c4','#a8d8f0','#ffe08a')[j], res=.3) for j in range(3)]; W.add([cap((x-.03,y0+.09,-2.8), (x-.03,y0+.09,-2.56), .03)], '#fffaf0', res=.3)
        elif m == 1: [W.box((x,y0+.012+.024*j,-2.66), (.21,.021,.2), ('#fffaf0','#f4b46c','#8cc8c4','#f29eb6')[(j+k)%4]) for j in range(4)]
        elif m == 2: jar(W, x, y0, -2.66, .08, .19, '#4a94a8', lid='#c8604c')
        elif m == 3: W.books(x, y0, -2.66, 4, 1.0)
        else: basket(W, x, y0, -2.64, .1, ('#e8604c','#f2c04c','#5aa0d0'), n=5)
fan(W, 1.62, 1.18, ZA, .2, '#f27a6a'); fan(W, 1.08, 1.12, ZA, .17, '#5aa0b8'); cone_hat(W, -.86, 1.62, ZA, .15); star5(W, 2.0, 2.0, -1.5, .17); W.add([cap((2.0,2.18,-1.5), (2.0,2.5,-1.5), .005)], '#8e6656', res=.2)
[crane(W, x, y, z, c, 1.0, a) for x, y, z, c, a in ((-.35,1.75,-1.7,'#ffffff',20), (.15,1.9,-1.9,'#f8b4c4',-30), (.6,1.78,-1.5,'#a8d8f0',40), (1.1,1.92,-1.8,'#ffe08a',10))]; rug(W, .65, -.62, 1.9, .44, '#e8c078', '#fff4dc', '#5aa4a8'); stool(W, 1.85, -1.75, '#f0a04c'); stool(W, -.55, -2.15, '#4a94a8')
# ngoài sân: chum nước, chậu quất, giàn bầu, luống cải, cối đá
y = 0; jar(W, -1.5, 0, -1.25, .24, .5, '#c8785a', '#f4d8b0'); W.block(-1.5, -1.25, .24); W.cyl((-1.5,.49,-1.25), .2, .025, '#d8b080', res=.4); W.clear(-1.8,-1.2,-1.55,-.95); jar(W, -2.0, 0, -.98, .17, .36, '#4a94a8'); W.block(-2.0, -.98, .17); W.clear(-2.2,-1.8,-1.2,-.8)
for x, z in ((3.35,-.62), (3.5,-1.45)): pt(W, x, z, .2, .3, '#4a88a6'); W.add([ell((x,.72,z), .2,.26,.2)], lambda P, n: mix('#2f8a50', '#8cd064', ss(n[:,1]+nz3(P,7)*.6, -.5, .9)), 'foliage', res=.42, smooth_=False); dots(W, [(x+.19*math.cos(a),.6+.055*k,z+.17*abs(math.sin(a))+.02) for k, a in enumerate((.3,1.2,2.0,2.8,.8,1.7))], .042, '#f79a3c')
bed(W, 4.4, 5.7, -.72, 'cai'); shr(W, -6.9, -.9, .4, fl='#f8a8c4')
for x in (-5.9,-4.7,-3.5): W.add([cap((x,0,-.62), (x,1.25,-.62), .028)], '#b8985c', res=.3)
W.add([cap((-6.0,1.22,-.62), (-3.4,1.22,-.62), .024), cap((-6.0,.7,-.62), (-3.4,.7,-.62), .02)], '#c8a868', res=.3); W.block(-4.7, -.62, 1.3, .1); W.clear(-6.1,-3.3,-.85,-.4)
for k in range(9): W.add([ell((-5.85+.29*k,1.22-.1*(k%3),-.6), .17,.13,.09)], lambda P, n: mix('#3f9454', '#b0e070', ss(n[:,1]+nz3(P,6)*.6, -.4, .9)), 'foliage', res=.3, smooth_=False)
for k in range(4): W.add([ell((-5.55+.6*k,.86,-.56), .055,.1,.055), ball((-5.55+.6*k,.97,-.56), .035)], '#b8dc7c', res=.34, smooth_=False); 
dots(W, [(-5.7+.4*k,1.12-.1*(k%2),-.5) for k in range(6)], .035, '#fff8e8')
for x, z, s in ((-3.6,-6.6,1.0), (-5.2,-6.8,1.1), (4.2,-3.6,1.05), (5.0,-2.6,.95), (-7.0,-3.8,1.0)): tre(x, z, s)
W.tree(-2.05, -2.05, .8, 'banana'); W.tree(3.95, -2.5, .8, 'banana'); W.fence(-6.2, -1.55, -2.5, -1.55, 'bamboo')
for x, z in ((-4.9,-3.4), (-3.9,-4.1), (-5.6,-4.2), (-3.4,-3.2), (-4.4,-4.6)): W.cyl((x, -.15, z), .3, .02, '#3f9a68', res=.5); W.cyl((x+.05, -.15, z+.04), .22, .03, '#62bc74', res=.5)
for x, z in ((-4.4,-3.6), (-5.3,-3.7), (-3.6,-3.75)): W.cyl((x,-.2,z), .018, .42, '#4f9e4c', res=.3); [W.add(ell((x+math.cos(a)*.07, .27, z+math.sin(a)*.07), .045,.09,.03,(0,-math.degrees(a),-28)), '#f8a8c4', res=.22, smooth_=False) for a in np.linspace(0,6.28,6,endpoint=False)]; W.ball((x,.26,z), .045, '#ffe08a')
W.bush(-7.4, -2.0, .5); W.rock(-2.4, -2.55, .22); W.rock(-6.1, -2.2, .28)
# ── b · sân kho cung nhà Hán năm 105
W.zone('b')
W.paving(-3.4, 3.6, -4.2, -.12, 'paving', '#f4ecdc')
W.room(.1, -.35, w=5.0, d=2.7, h=2.25, wall=('plaster', '#fff0d8'), floor=('floortile', '#dfe8ec'), roof=('curvedtile', ROOF), rtype='gable', rh=3.25, curve_=.55, back_window=[], side=.55, posts=RED, beam=TEAL, ridge='#4f7890')
BO = []
def bo_the(x, y, z): BO.append((x, y, z+.12, .064, W.rs.choice(('#e8c88c','#dcb874','#f0d8a0'))))   # cuộn thẻ tre, nhìn từ đầu cuộn
for sx in (-1.55, 0.05, 1.65):
    W.shelf(sx, -2.88, 1.35, 1.75, .3, 4, fill='none', col='#a86a50'); r_ = random.Random(int(sx*10)+40)
    for k in range(4):
        y = .1+k*.425; n = 0
        while n < 7:
            if r_.random() < .8: bo_the(sx-.55+n*.18, y+.07, -2.84); (r_.random() < .45 and n < 6) and bo_the(sx-.46+n*.18, y+.18, -2.84)
            n += 1
slips(W, BO)
W.table(-.35, -1.15, 1.95, .62, .46, col='#b06a50', leg='#7c4a48', id='banKho')
W.sign('Kho sách trong cung, năm 105', (.1, 2.36, .16), 2.6, .32, bg='#3f8a96', edge='#2c6474'); [W.lantern(x, 1.78, -.3, .13, c) for x, c in ((-1.95,'#f0b84a'), (2.15,'#f0b84a'))]
# trong kho: màn lụa dưới xà, tranh lụa hai vách, bình phong, đỉnh trầm, đèn đồng, chiếu hoa, chồng lụa, bàn mực
ZK = -3.05+.04; drape(W, .1, 2.12, -.42, 4.7, .34, '#d8604c', '#f6c86c', 6); [scroll(W, x, 1.55, ZK, .3, .92, k) for x, k in ((-.75,'nui'), (.85,'hoa'))]; rug(W, -.35, -.56, 2.5, .5, '#c85a4c', '#f8dca0', '#3f8a96')
for q in range(3):   # bình phong ba tấm
    x = 1.72+.24*q; W.box((x,.62,-1.45-.5*0+(-.05 if q%2 else .05)), (.24,1.1,.035), '#3f8a96', 'trim', rot=(0,(24,-24,24)[q],0)); W.box((x,.68,-1.42+(-.05 if q%2 else .05)), (.18,.86,.03), '#fff0d0', 'trim', rot=(0,(24,-24,24)[q],0)); W.add([ell((x,.5+.12*q,-1.395+(-.05 if q%2 else .05)), .065,.1,.008)], ('#7cb8a0','#f29a8c','#7cb8c8')[q], 'trim', res=.38)
W.block(1.96, -1.45, .4, .12)
jar(W, -1.95, .05, -1.35, .2, .52, '#7cb8a0', '#e8f4e4'); W.add([cap((-1.95,.5,-1.35), (-1.95+a,1.15+b,-1.32), .01) for a, b in ((-.12,.02),(.02,.1),(.15,-.05))], '#8e6656', res=.24); dots(W, [(-1.95+a*t,.5+(.65+b)*t+.02*(j%2),-1.31) for a, b in ((-.12,.02),(.02,.1),(.15,-.05)) for j, t in enumerate((.45,.65,.85,1.0))], .035, '#f29eb0'); W.block(-1.95, -1.35, .2)
yk = W.table(-1.75, -2.35, .74, .4, .42, col='#b06a50', leg='#7c4a48'); [W.add([cap((-2.0+.16*k,yk+.045,-2.5), (-2.0+.16*k,yk+.045,-2.2), .045)], c, res=.36) for k, c in enumerate(('#f29eb6','#ffe08a','#a8d8e8'))]; [W.add([cap((-1.92+.16*k,yk+.12,-2.5), (-1.92+.16*k,yk+.12,-2.2), .045)], c, res=.36) for k, c in enumerate(('#c8a0dc','#fffaf0'))]
W.add([lathe([(.07,0),(.09,.02),(.02,.05),(.02,.1),(.08,.14),(.085,.19),(0,.19)], (-1.42+.0,yk,-2.35))], '#4f9c98', res=.4); W.add([ell((-1.42,yk+.21,-2.35), .075,.075,.075)], '#e8b84c', res=.36)
for x, z in ((-2.15,-.75), (2.32,-.85)):   # cây đèn đồng
    W.cyl((x,.05,z), .1, .04, '#c89a4c', res=.38); W.cyl((x,.08,z), .02, .72, '#c89a4c', res=.35); W.cyl((x,.8,z), .04, .035, '#c89a4c', r2=.1, res=.4); W.add([ell((x,.89,z), .028,.055,.028)], '#ffd070', 'glow', res=.36); W.block(x, z, .1)
W.box((.52,.475,-1.36), (.16,.03,.11), '#5c6478'); W.box((.52,.492,-1.36), (.1,.01,.07), '#38445c'); W.add([cap((.3,.475,-1.4), (.4,.485,-1.3), .009)], '#c8604c', res=.25)
W.house(5.7, -5.4, w=4.4, d=2.6, wh=2.5, rh=3.9, axis='x', wall=('plaster', '#fff0d8'), roof=('curvedtile', ROOF), curve_=.6, ridge='#4f7890', corner=RED, trimcol=TEAL, base='#e0dccc'); W.window(4.6, 1.75, -5.4, .7, .7, frame=RED); W.window(6.8, 1.75, -5.4, .7, .7, frame=RED); W.door(5.7, -5.4, .9, 1.9, '#3c80a6', frame=RED)
stonelamp(W, -3.35, -1.1, 1.05); stonelamp(W, 3.75, -1.55, 1.05)
for x, z in ((-4.55,-.95), (5.0,-1.0)):   # thông cảnh trong chậu
    W.box((x,.15,z), (.52,.24,.34), '#4a94a8', r=.03); W.box((x,.28,z), (.56,.05,.38), '#6cb0c0', 'trim'); W.add(tube([(x,.28,z), (x+.08,.46,z), (x-.05,.62,z), (x+.06,.8,z)], .032), '#8e6656', 'wood', res=.34); W.block(x, z, .28, .2); W.clear(x-.3,x+.3,z-.22,z+.22)
    for a, b, q in ((.2,.62,.17), (-.2,.76,.18), (.08,.95,.2)): W.add([ell((x+a,b,z), q,q*.45,q*.75)], lambda P, n: mix('#2f7a5c', '#8cc86c', ss(n[:,1]+nz3(P,8)*.5, -.4, .9)), 'foliage', res=.34, smooth_=False)
W.tree(-6.2, -2.4, 1.0); W.bench(-6.0, -1.25, 1.2, '#4f94a8', back=False); shr(W, 6.6, -1.5, .45, fl='#fff0f4')
# lọ đồng lớn, tháp canh hai tầng, tường cung
W.add([lathe(curve([(.12,.3),(.24,.36),(.27,.52),(.22,.66),(.26,.7),(.26,.74),(.2,.74),(.2,.62),(0,.6)],3), (2.95,0,-1.1))]+[cap((2.95+math.cos(a)*.17,.34,-1.1+math.sin(a)*.17),(2.95+math.cos(a)*.2,.02,-1.1+math.sin(a)*.2),.035) for a in (.5,2.6,4.7)]+[ring((2.95+s*.24,.8,-1.1),.07,.02,'z',10) for s in (-1,1)], metal('#4f9c98','#b8e8d8','#2f6c74'), res=.5); W.block(2.95,-1.1,.28); W.clear(2.6,3.3,-1.4,-.8)
def thap(x, z, s=1.0):
    W.box((x, 1.15*s, z), (1.7*s, 2.3*s, 1.5*s), '#f4dcc0', 'architecture', 'plaster'); W.box((x, .2, z), (1.9*s, .5, 1.7*s), '#d8d4c8', 'stone')
    for q in (-1, 1): W.box((x+q*.8*s, 1.2*s, z+.76*s), (.12, 2.3*s, .08), RED, 'trim')
    W.box((x, 1.3*s, z+.76*s), (.55*s, .7*s, .04), '#3c80a6', 'trim'); [W.box((x-.2*s+.2*s*k, 1.3*s, z+.79*s), (.04, .7*s, .03), RED, 'trim') for k in range(3)]
    W._roof(x-.85*s, x+.85*s, z+.75*s, z-.75*s, 2.3*s, 2.95*s, 'x', .35, 'curvedtile', ROOF, curve_=.45, ridge='#4f7890', trimcol=TEAL)
    W.box((x, 3.15*s, z), (1.05*s, .95*s, .95*s), '#f4dcc0', 'architecture', 'plaster'); [W.box((x+q*.5*s, 3.15*s, z+.49*s), (.1, .95*s, .06), RED, 'trim') for q in (-1,1)]; W.box((x, 3.2*s, z+.485*s), (.4*s, .4*s, .04), '#3c80a6', 'trim')
    W._roof(x-.52*s, x+.52*s, z+.48*s, z-.48*s, 3.6*s, 4.15*s, 'x', .32, 'curvedtile', ROOF, curve_=.4, ridge='#4f7890', trimcol=TEAL); W.clear(x-s, x+s, z-s, z+s)
thap(-4.7, -5.4, .95); lan(-7.0, -3.0, -3.7); lan(3.2, 7.2, -3.7)
tre(-3.6, -1.9, .95); tre(-7.4, -4.8, 1.0)
shr(W, 5.6, -2.0, .5, fl='#f8a8c4'); shr(W, -5.0, -2.4, .5, fl='#fff6ec'); W.rock(6.4, -2.3, .34)
for x in (-3.75, 4.2):   # palace banners
    W.add([cyl((x,0,-.55),(x,2.3,-.55),.03)], '#8e6656', res=.4); F = [(x+.03,2.25,-.55),(x+.5,2.2,-.53),(x+.42,1.75,-.52),(x+.5,1.3,-.53),(x+.03,1.35,-.55)]
    W.mesh(F, [(0,1,2,3,4)], '#e8a83c', 'trim', flip_to=(0,0,1), bake=False); W.mesh([(p,q,t-.012) for p,q,t in F], [(4,3,2,1,0)], '#e8a83c', 'trim', flip_to=(0,0,-1), bake=False); W.ball((x,2.33,-.55), .05, '#f0c65a')
# ── c · xưởng giấy: nồi nấu, cối giã, bể nước, giàn phơi
W.zone('c')
W.water(-7.0, 12.5, -12.5, -5.0, -.2, 1.4)
def mai(x0, x1, zf, zb, wh, rh):   # open workshop: posts and a swept roof, the stream shows behind
    W.mesh([(x0,.05,zf),(x1,.05,zf),(x1,.05,zb),(x0,.05,zb)], [(0,1,2,3)], '#f0e8dc', 'stone', 'paving', flip_to=(0,1,0)); W.box(((x0+x1)/2,.02,zf+.03), (x1-x0+.08,.1,.08), STONE, 'stone'); W.deck(x0,x1,zb,zf,.05); W.clear(x0-.1,x1+.1,zb-.1,zf+.1)
    for x in (x0+.1, x1-.1):
        for z in (zf-.1, zb+.1): W.cyl((x,.05,z), .075, wh, RED, res=.4); W.cyl((x,.05,z), .13, .1, '#d8d4c8', res=.4); W.block(x, z, .1)
    for z in (zf-.1, zb+.1): W.box(((x0+x1)/2, wh+.05, z), (x1-x0+.1,.16,.12), TEAL, 'trim')
    W._rp = 'roofo'; W._roof(x0, x1, zf, zb, wh+.12, rh, 'x', .36, 'curvedtile', ROOF, curve_=.5, ridge='#4f7890', trimcol=TEAL); W._rp = 'roof'
    for x in (x0, x1): W.mesh([(x,wh+.1,zf),(x,wh+.1,zb),(x,rh,(zf+zb)/2)], [(0,1,2)], '#fff0d8', 'architecture', 'plaster'); W.mesh([(x+.01,wh+.1,zf),(x+.01,wh+.1,zb),(x+.01,rh,(zf+zb)/2)], [(2,1,0)], '#fff0d8', 'architecture', 'plaster')
mai(-2.35, 2.45, -.15, -3.0, 2.1, 3.05); W.sign('Xưởng giấy', (.05, 2.22, .27), 1.4, .32, bg='#3f8a96', edge='#2c6474')
# bể nước bằng gỗ
bx, bz = .85, -1.15
for c, s in (((bx,.27,bz+.42),(1.6,.44,.07)), ((bx,.27,bz-.42),(1.6,.44,.07)), ((bx-.78,.27,bz),(.07,.44,.9)), ((bx+.78,.27,bz),(.07,.44,.9))): W.box(c, s, '#c08a5c', 'wood', 'planks')
for c, s in (((bx,.5,bz+.42),(1.72,.05,.13)), ((bx,.5,bz-.42),(1.72,.05,.13)), ((bx-.78,.5,bz),(.13,.05,.9)), ((bx+.78,.5,bz),(.13,.05,.9))): W.box(c, s, '#4f94a8', 'trim')
W.mesh([(bx-.76,.43,bz+.4),(bx+.76,.43,bz+.4),(bx+.76,.43,bz-.4),(bx-.76,.43,bz-.4)], [(0,1,2,3)], '#a4dcec', 'prop', flip_to=(0,1,0)); [W.ball((bx+W.rs.uniform(-.7,.7), .43, bz+W.rs.uniform(-.34,.34)), W.rs.uniform(.02,.045), '#f4f8ec', sy=.2, res=.24) for k in range(22)]
W.block(bx, bz, .84, .48); W.mark('beNuoc', bx, .43, bz)
W.cyl((-1.25,.05,-1.05), .27, .2, '#c8ccd0', r2=.25, prof='stone', res=.6); W.mark('beCoi', -1.25, .25, -1.05); W.block(-1.25, -1.05, .28)
W.shelf(-1.35, -2.75, 1.2, 1.35, .3, 3, fill='none', col='#b87a5c')
for k in range(3):
    y0 = .1+.433*k
    for q in range(4):
        x = -1.78+.28*q; m = (k*3+q) % 5
        if m == 0: jar(W, x, y0, -2.72, .1, .26, '#4a94a8', lid='#e8c48c')
        elif m == 1: W.add([cyl((x,y0+.055*j,-2.72), (x,y0+.055*j+.045,-2.72), .1-.008*j) for j in range(3)], '#e8cc94', res=.34)
        elif m == 2: basket(W, x, y0, -2.7, .11, ('#e8dcc0','#c89468','#a8744c'), n=5)
        elif m == 3: jar(W, x, y0, -2.72, .09, .22, '#d98a5c')
        else: [W.add([cap((x-.05+.05*j,y0+.05+.07*(j%2),-2.84), (x-.05+.05*j,y0+.05+.07*(j%2),-2.58), .045)], ('#f29eb6','#7ab4dc','#fff4dc')[j], res=.34) for j in range(3)]
basket(W, -2.0, .05, -.5, .2, ('#b8845c','#d8a878','#94684c'), n=9, sy=.6); W.block(-2.0, -.5, .2); basket(W, -.42, .05, -1.95, .19, ('#7ab4dc','#f29a8c','#fff4dc','#c8a0dc'), n=9); W.block(-.42, -1.95, .19)
W.add(lathe([(.14,0), (.18,.26), (.165,.26), (.14,.06), (0,.06)], (2.2,.05,-1.75)), '#c89468', res=.42); W.cyl((2.2,.25,-1.75), .16, .012, '#a4dcec', res=.4); W.add(tube([(2.04,.3,-1.75), (2.2,.52,-1.75), (2.36,.3,-1.75)], .012), '#8e6656', res=.28); W.block(2.2, -1.75, .18)
[W.lantern(x, 1.72, -.25, .12, c) for x, c in ((-1.6,'#f0b84a'), (1.7,'#f0b84a'))]; [herbs(W, x, 1.98, -2.9, '#d8c890', 1.5) for x in (1.75,1.95,2.12)]
V_ = [(2.62+.62*i/5, 1.5-.95*j/5+.05*math.sin(i*1.4)*(j>0), -2.3-.02*j) for j in range(6) for i in range(6)]   # lưới cá cũ vắt trên sào
W.add([cap((2.6,0,-2.3), (2.6,1.62,-2.3), .028), cap((3.3,0,-2.3), (3.3,1.62,-2.3), .028), cap((2.5,1.52,-2.3), (3.4,1.52,-2.3), .022)], '#a87454', res=.32); net(W, V_, 6, 6); W.block(2.95, -2.3, .4, .1)
# cọn nước trên suối, nhà kho, đống vỏ dâu, lau sậy
wheel(W, -4.7, .55, -5.5, .85, .34); [W.add([cap((-4.7+s*.32,-.3,-5.2), (-4.7,.6,-5.2), .05)], '#8e6656', res=.32) for s in (-1,1)]
W.house(7.9, -3.4, w=2.9, d=2.4, wh=2.0, rh=3.2, axis='x', wall=('plaster', '#fbe4c8'), roof=('curvedtile', ROOF), curve_=.5, ridge='#4f7890', corner=RED, trimcol=TEAL); W.door(7.4, -3.4, .8, 1.6, '#3c80a6', frame=RED); W.window(8.6, 1.2, -3.4, .6, .6, frame=RED)
reeds(W, [(-3.4+.45*k, -4.55-.12*(k%3)) for k in range(3)]+[(2.9+.5*k, -4.5-.15*(k%2)) for k in range(4)], .85); logs(W, -5.4, -1.35, .9, 3, .08, .4); stonelamp(W, 6.4, -.95, 1.0); shr(W, 7.4, -1.5, .45, fl='#f8a8c4'); jar(W, -2.75, 0, -2.75, .24, .5, '#4a94a8'); W.block(-2.75, -2.75, .24); W.table(1.4, -2.65, 1.5, .4, .5, col='#b06a50', leg='#7c4a48')
[W.box((1.4+.1*(k%2)-.05, .575+k*.018, -2.65), (.6, .014, .32), ('#f4e6b8','#fff4d0')[k%2]) for k in range(6)]
# bếp nấu vỏ cây (người lớn trông)
W.add(cyl((-3.45,0,-1.75),(-3.45,.5,-1.75),.5,.44), '#e8b498', 'stone', 'brick', res=.7); W.box((-3.45,.2,-1.29), (.32,.28,.08), '#5a4a58'); W.box((-3.45,.15,-1.245), (.24,.14,.03), '#ff9c4c'); W.add(lathe(curve([(.3,.5),(.44,.62),(.46,.82),(.5,.86),(.5,.9),(.42,.9),(.4,.78),(0,.78)],3),(-3.45,0,-1.75)), '#54698c', res=.7); W.cyl((-3.45,.77,-1.75), .41, .04, '#d8c088', res=.7); [W.add(cap((-3.45+math.cos(k*2.1)*.2-.09,.82,-1.75+math.sin(k*2.1)*.18),(-3.45+math.cos(k*2.1)*.2+.1,.82,-1.75+math.sin(k*2.1)*.18+.05),.025), ('#a8744c','#f0e4c8','#7aa8c0')[k%3], res=.35) for k in range(6)]; W.block(-3.45,-1.75,.5); W.mark('noiNau', -3.45, .84, -1.75); W.clear(-4,-2.9,-2.3,-1.2)
[W.add(cap((-4.35+.05*k,.06+.11*(k//4),-1.3+.13*(k%4)),(-3.95+.05*k,.06+.11*(k//4),-1.3+.13*(k%4)),.06), '#a8744c', res=.35) for k in range(7)]
# giàn phơi: những tấm ván nghiêng, vài tờ đã phơi sẵn
W.table(2.95, -.62, .72, .5, .46, col='#b06a50', leg='#7c4a48', id='banUot')
for k in range(3):
    x = 3.75+k*.92; W.box((x,.78,-1.45-.1*k), (.8,1.15,.05), '#ffeccc', 'wood', 'planks', rot=(-14,0,0)); W.box((x,1.35,-1.59-.1*k), (.86,.07,.09), '#4f94a8', 'trim', rot=(-14,0,0)); [W.box((x+s*.32,.42,-1.72-.1*k), (.05,.95,.05), '#8e6656', rot=(16,0,0)) for s in (-1,1)]; [W.box((x+s*.36,.3,-1.32-.1*k), (.05,.62,.05), '#8e6656', rot=(-14,0,0)) for s in (-1,1)]; W.mark(f'gian{k}', x, .86, -1.43-.1*k)
    if k == 2: W.box((x,.86,-1.60), (.62,.44,.012), '#fff2cc', rot=(-14,0,0))
W.block(4.6,-1.6,1.4,.25); W.clear(3.2,6.1,-2.0,-1.2)
W.add(tube([(-2.2,1.7,-2.95),(-.9,1.6,-2.95),(.4,1.6,-2.95),(2.3,1.7,-2.95)], .012), '#a07c60', res=.4); [W.box((-1.7+k*.62,1.42,-2.94), (.4,.4,.012), ('#fff2cc','#f4e6b8')[k%2], rot=(0,0,(-3,2,-2,4,-3,2)[k])) for k in range(6)]
shr(W, -6.2, -2.0, .5, fl='#f8a8c4')
for x, z, s in ((-5.9,-3.6,1.0), (6.0,-3.5,1.0), (9.8,-2.6,.95)): tre(x, z, s)
W.tree(-7.0, -2.2, .85, 'banana'); W.pier(-3.4, -2.6, -7.4, -4.2, .04); W.rock(5.6, -3.9, .35); W.rock(-1.0, -4.2, .3)
W.zone('all', 0); W.orchard(n=6); W.forest(density=.75); [tre(q-.0, -13.5-(k%3)*1.5, 1.4, 3, 8) for k, q in enumerate(range(-22, 24, 15))]; W.mountains('soft', amp=1.05); W.bush(18.9, -1.2, .5)
report(); W.finish(bake='nobake' not in sys.argv)
