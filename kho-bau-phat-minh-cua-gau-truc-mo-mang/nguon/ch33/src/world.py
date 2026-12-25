import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
AX, BX, CX = -12.5, 0, 12.5
W = World('/home/user/book/ch33', zones=dict(a=AX, b=BX, c=CX), theme='alpine', seed=33, path='cobble'); track(W)
RED = '#d0604e'; TEAL = '#3f8494'; BEAM = '#8a5c4c'; KEM = '#fff4dc'
BK = ('#e87a6a','#5a9cc0','#f2c04c','#7cb884','#b08ad0','#f0e4cc')
# ── a · hội sách nhỏ
W.zone('a')
W.room(.1, -.6, w=4.0, d=2.1, h=2.15, wall=('clapboard', '#fff0d4'), floor=('deck', '#ffffff'), roof=('tiles', '#4f94a8'), rtype='gable', rh=3.1, side=.55, posts='#fffaf0', beam=RED, ridge='#35748a', back_window=[(0, 1.42, .8, .7)])
zw = -2.66; W.awning(.1, 2.12, -.56, 4.2, .6, RED, '#fffaf0', .24, 12); W.sign('Hội Sách Nhỏ', (.1, 2.52, -.12), 1.8, .38, bg=TEAL, edge='#2f6474')
W.curtain(.1, 1.42, zw, .8, .7, '#f2b84c'); W.shelf(-1.35, -2.48, .95, 1.75, .28, 4, fill='books', col='#e8c898'); W.shelf(1.55, -2.48, .95, 1.75, .28, 4, fill='books', col='#e8c898')
W.table(.05, -1.62, 1.9, .62, .55, id='banTem', col='#eccfa0', leg='#4f88a4'); rug2(W, .1, -1.0, 2.6, .5, '#5a9cb4', '#fff2dc', '#e8806a')
lampL(W, -.85, 1.72, -1.7, '#e8806a', .35); lampL(W, 1.05, 1.72, -1.7, '#e8806a', .35); W.books(.72, .55, -1.72, 4, .95); W.books(-.78, .55, -1.74, 3, 1.0, True); W.vase(.92, .55, -1.5, '#5fb0c8', '#f28aa4', .9)
W.picture(-.62, 1.5, zw, .36, .4, 'star'); W.picture(.84, 1.5, zw, .36, .4, 'boat')
# lều đọc sách
def tepee(x, z, r=.95, h=2.15, c0='#f0a08c', c1='#fff2dc'):
    n = 10
    for k in range(n):
        a, b = math.pi*.5+.42+(2*math.pi-.84)*k/n, math.pi*.5+.42+(2*math.pi-.84)*(k+1)/n; P_ = [(x+math.cos(a)*r, .02, z+math.sin(a)*r*.85), (x+math.cos(b)*r, .02, z+math.sin(b)*r*.85), (x+math.cos(b)*.06, h, z+math.sin(b)*.05), (x+math.cos(a)*.06, h, z+math.sin(a)*.05)]; m = ((a+b)/2); c = c0 if k % 2 else c1
        W.mesh(P_, [(0,1,2,3)], c, 'trim', flip_to=(math.cos(m),.3,math.sin(m)), bake=False); W.mesh(P_, [(0,1,2,3)], mx(c, '#c8a090', .22), 'trim', flip_to=(-math.cos(m),-.3,-math.sin(m)), bake=False)
    for k in range(5): a = k*1.257+.3; W.add(cap((x+math.cos(a)*r*1.02,0,z+math.sin(a)*r*.87), (x-math.cos(a)*.16,h+.32,z-math.sin(a)*.14), .025), '#b8885c', res=.3)
    W.block(x, z, r*.8); W.clear(x-r, x+r, z-r, z+r*1.1)
tepee(-3.55, -1.75); cushion(W, -3.55, .02, -1.25, '#5a9cc0', .26); cushion(W, -3.95, .02, -1.0, '#f2c04c', .2); openbook(W, -3.2, .03, -.75, .95, 14, '#c86a8a'); W.add(extr([(0,0),(.36,.1),(0,.22)], .012, (-3.55,2.3,-1.75)), '#e8604c', res=.4)
# xe sách
def bookcart(x, z):
    W.box((x,.42,z), (1.5,.07,.62), '#c89468', 'wood'); W.box((x,.75,z-.24), (1.46,.62,.05), '#7ab0c0'); [W.box((x+s*.72,.78,z-.02), (.05,.7,.5), '#7ab0c0') for s in (-1,1)]; W.box((x,.79,z-.02), (1.42,.04,.46), '#c89468')
    for y0 in (.46, .81):
        for k in range(10): q = .16+.05*((k*5)%4); W.box((x-.6+.134*k, y0+q/2, z+.02), (.1, q, .2), BK[(k*5+int(y0*10))%6], rot=(0,0,(k%5==3)*8))
    [W.cyl((x+s*.7,1.1,z-.24), .028, .72, '#fffaf0', res=.3) for s in (-1,1)]; [W.cyl((x+s*.7,1.1,z+.22), .028, .72, '#fffaf0', res=.3) for s in (-1,1)]; [W.cyl((x+s*.7,.45,z+.22), .028, .7, '#fffaf0', res=.3) for s in (-1,1)]
    V_ = []; m = 10
    for i in range(m+1): a = math.pi*i/m; V_ += [(x-.85*math.cos(a), 1.78+.3*math.sin(a), z-.4), (x-.85*math.cos(a), 1.78+.3*math.sin(a), z+.4)]
    for i in range(m): c = '#f2b84c' if i % 2 else '#fffaf0'; F_ = [(2*i,2*i+1,2*i+3,2*i+2)]; W.mesh(V_, F_, c, 'trim', flip_to=(0,1,0), bake=False); W.mesh(V_, F_, mx(c,'#b88a70',.25), 'trim', flip_to=(0,-1,0), bake=False)
    for s in (-1, 1): W.add([ring((x+s*.45,.24,z+.36), .2,.026,axis='z',n=12), cyl((x+s*.45,.24,z+.33), (x+s*.45,.24,z+.4), .05)] + [cap((x+s*.45,.24,z+.36), (x+s*.45+.19*math.cos(a),.24+.19*math.sin(a),z+.36), .012) for a in np.linspace(0,5.2,6)], '#8a5c4c', res=.22)
    W.add([cap((x-.76,.44,z+.2), (x-1.12,.6,z+.2), .024), cap((x-.76,.44,z-.2), (x-1.12,.6,z-.2), .024), cap((x-1.12,.6,z-.24), (x-1.12,.6,z+.24), .024)], '#8a5c4c', res=.3); W.block(x, z, .78, .36); W.clear(x-.9, x+.9, z-.45, z+.5)
bookcart(3.75, -1.25); W.sign('Đổi sách', (3.75, 1.45, -1.0), .8, .22, bg='#c8584c', edge='#94403a')
W.house(-5.9, -3.9, w=3.2, d=2.8, wh=1.9, rh=3.3, wall=('clapboard', '#f0cfa4'), roof=('shingle', '#d8806c'), oh=.5, base='#e4dcd0'); [W.window(-5.9+s*.8, 1.02, -3.9, .55, .65, shutters='#3c80a6', flowers=True) for s in (-1,)]; W.window(-5.1, 1.02, -3.9, .55, .65, shutters='#3c80a6'); W.window(-5.9, 2.35, -3.9, .6, .5); W.box((-5.9,1.78,-3.66), (2.9,.06,.46), DARK, 'wood'); W.box((-5.9,2.02,-3.45), (2.9,.05,.05), '#fffaf0', 'trim'); [W.box((-7.25+.225*k,1.9,-3.45), (.04,.24,.03), '#fffaf0', 'trim') for k in range(13)]
W.house(5.35, -5.0, w=3.0, d=2.8, wh=2.0, rh=3.5, wall=('clapboard', '#dcebe4'), roof=('shingle', '#c8785c'), oh=.5); W.window(4.75, 1.15, -5.0, .55, .7, shutters='#c8584c'); W.window(5.95, 1.15, -5.0, .55, .7, shutters='#c8584c'); W.window(5.35, 2.5, -5.0, .5, .5)
[W.cyl((x,0,z), .04, 2.5, '#fffaf0', res=.3) for x, z in ((-5.1,-.9), (5.5,-.9))]; W.bunting((-5.1, 2.45, -.9), (-2.1, 2.3, -.55), 10, .3); W.bunting((2.3, 2.3, -.55), (5.5, 2.45, -.9), 10, .3)
pt(W, -2.2, -.5, .19, .3, '#3f86a4', fl='#f27a90'); pt(W, 2.42, -.5, .19, .3, '#3f86a4', fl='#ffd85a'); W.bench(5.35, -1.6, 1.2, '#4a90b0'); W.crate(-2.25, -1.25, .36, col='#8cbccc'); [W.box((-2.36+.075*k,.4+.0,-1.25), (.05,.2+.03*(k%2),.16), BK[k], rot=(0,0,4)) for k in range(4)]
for x, z, s in ((-4.2,-5.2,1.2),): W.tree(x, z, s)
W.tree(3.1,-5.6,1.2)
W.tree(2.9, -3.6, 1.0); shr(W, -5.2, -2.2, .4, '#8c9ce4'); shr(W, 5.9, -2.3, .42, '#f29eb6'); shr(W, -6.7, -1.6, .4, '#ffd85a'); W.fence(-8.2, -1.2, -5.7, -1.2, 'rail', '#e8d0a8')
# ── b · sân đền Đông Á
W.zone('b')
W.room(.15, -.55, w=4.6, d=2.45, h=2.15, wall=('plaster', '#fff2dc'), floor=('deck', '#fff2dc'), roof=('curvedtile', '#5f94a8'), rtype='gable', rh=3.25, curve_=.7, side=.55, posts='#b85c4c', beam='#3f7f98', ridge='#4a7c94', oh=.5)
zw = -2.96; W.sign('Xưởng khắc chữ', (.15, 2.48, .12), 1.75, .34, bg='#b85c4c', edge='#843c34')
W.table(-.02, -1.42, 1.95, .62, .54, id='banDat', col='#e8c48c', leg='#3f7f98')
def blockshelf(x, z, w, h, rows=4):   # kệ ván khắc
    W.shelf(x, z, w, h, .3, rows, fill='none', col='#d8ac7c')
    for k in range(rows):
        y0 = .1+(h-.05)/rows*k; n = int((w-.16)/.115)
        for q in range(n):
            hh = (h/rows)*.68; c = ('#b87c5c','#c89068','#a86c54')[(q+k)%3]; W.box((x-w/2+.13+.115*q, y0+hh/2, z), (.075, hh, .2), c, bake=False)
            W.box((x-w/2+.13+.115*q, y0+hh*.55, z+.104), (.03, hh*.55, .008), '#4c4458', bake=False)
blockshelf(-1.55, -2.78, .95, 1.75); 
# tủ chữ nhiều ngăn
W.box((1.75, .95, -2.8), (1.15, 1.7, .28), '#c89468'); W.block(1.75, -2.8, .58, .15)
for r in range(7):
    for k in range(6): X, Y = 1.75-.45+.18*k, .28+.225*r; W.box((X, Y, -2.655), (.155,.195,.012), '#8a5c54', bake=False); W.box((X, Y-.015, -2.64), (.105,.115,.02), ('#e8b084','#dca074','#f0c098')[(r*2+k)%3], bake=False); (r+k) % 2 or W.box((X, Y-.015, -2.627), (.05,.014,.006), '#5a4658', bake=False); (r+k) % 2 or W.box((X, Y-.015, -2.627), (.014,.07,.006), '#5a4658', bake=False)
# cuộn giấy treo tường, cuộn kinh trên bàn
W.box((.1, 1.62, zw+.02), (.62,.95,.02), '#5a9cb4'); W.box((.1, 1.62, zw+.035), (.5,.78,.02), '#fff6e2'); [W.box((.1-.17+.085*k, 1.62+(.02 if k%2 else 0), zw+.05), (.026,.62-.05*(k%3),.006), '#4c4a60', bake=False) for k in range(5)]; [W.add(cap((-.27,y,zw+.05), (.47,y,zw+.05), .025), '#b85c4c', res=.35) for y in (2.1, 1.14)]
for k in range(4): scroll(W, -.78+.05*(k%2), .575+.045*(k//2), -1.62+.06*(k%2), .3, .028, 0, ('#c8604c','#4a94a8')[k%2])
W.lantern(-1.95, 1.82, -.3, .13, '#e8604c'); W.lantern(2.25, 1.82, -.3, .13, '#e8604c'); rug2(W, .1, -.86, 2.4, .42, '#c8604c', '#fff2dc', '#3f7f98'); lampL(W, -.55, 1.72, -1.7, '#4a94a8', .3); lampL(W, .85, 1.72, -1.7, '#4a94a8', .3)
# tháp ba tầng
def pagoda(x, z, s=1.0):
    y = 0
    for k, w in enumerate((1.9, 1.5, 1.1)):
        W.box((x,y+.5*s,z), (w*s,1.0*s,w*s), KEM, 'architecture', 'plaster'); [W.box((x+q*w*.46*s,y+.5*s,z+w*.5*s), (.1*s,1.0*s,.08*s), '#b85c4c', 'trim') for q in (-1,1)]; W.box((x,y+.46*s,z+w*.5*s+.01), (.42*s,.72*s,.05), '#3c80a6', 'trim'); W.box((x,y+.9*s,z+w*.5*s), (w*s,.1*s,.1*s), '#b85c4c', 'trim')
        W._roof(x-w*.5*s, x+w*.5*s, z+w*.5*s, z-w*.5*s, y+1.0*s, y+1.42*s, 'x', .42*s, 'curvedtile', '#5f94a8', thick=.09, curve_=.6, ridge='#4a7c94', trimcol='#b85c4c'); y += 1.2*s
    W.add([cyl((x,y+.1*s,z), (x,y+.75*s,z), .05*s,.02*s)] + [ring((x,y+(.25+.12*k)*s,z), (.13-.02*k)*s, .022*s, n=12) for k in range(4)], '#f0c058', res=.35); W.block(x, z, 1.0*s)
pagoda(-3.95, -4.9, .95)
# cổng trăng và tường rào
def moongate(x, z, w=2.6, h=1.75, r=.72, cy=.86):
    n = 18; V_ = []; 
    for i in range(n+1): a = 2*math.pi*i/n-math.pi/2; c, s = math.cos(a), math.sin(a); t = min((w/2)/max(abs(c),1e-6), ((h-cy) if s > 0 else cy)/max(abs(s),1e-6)); V_ += [(x+c*r, max(.0,cy+s*r), z), (x+c*t, cy+s*t, z)]
    F_ = [(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]; W.mesh(V_, F_, KEM, 'architecture', 'plaster', flip_to=(0,0,1)); W.mesh([(a,b,c-.14) for a,b,c in V_], F_, KEM, 'architecture', 'plaster', flip_to=(0,0,-1))
    W.add([ring((x,cy,z), r, .055, axis='z', n=28)], '#7a9cb0', 'stone', res=.3); W._roof(x-w/2, x+w/2, z+.02, z-.16, h, h+.26, 'x', .16, 'curvedtile', '#5f94a8', thick=.06, ridge='#4a7c94', trimcol='#8e6656'); W.block(x-w/2+.27, z, .3, .1); W.block(x+w/2-.27, z, .3, .1)
moongate(4.35, -2.3); W.box((6.0,.72,-2.37), (.8,1.44,.14), KEM, 'architecture', 'plaster'); W._roof(5.65, 6.42, -2.28, -2.46, 1.44, 1.68, 'x', .14, 'curvedtile', '#5f94a8', thick=.06, ridge='#4a7c94', trimcol='#8e6656')
bam(W, 5.35, -3.1, .95); bam(W, -5.6, -2.9, .85)
# giàn phơi giấy
def rack(x, z, w=1.5, h=1.35):
    W.add([cap((x+s*w/2,0,z), (x+s*w/2,h,z), .028) for s in (-1,1)] + [cap((x-w/2-.1,yy,z), (x+w/2+.1,yy,z), .02) for yy in (h-.03, h*.5)], '#b8885c', res=.3); W.block(x, z, w/2, .1); W.clear(x-w/2, x+w/2, z-.15, z+.15)
    for k in range(3): X = x-w*.31+w*.31*k; W.box((X,h-.3,z+.03), (w*.27,.54,.012), '#fff8e6', bake=False); [W.box((X-.12+.06*j,h-.3,z+.039), (.02,.44-.05*((j+k)%3),.004), '#4c4a60', bake=False) for j in range(5)]
rack(-3.55, -1.35)
# lò nung nhỏ và khay chữ đất
W.add(lathe(curve([(.5,0),(.5,.3),(.36,.62),(.14,.78),(.12,.98),(0,.98)],4), (-5.1,0,-1.7)), '#e0a07c', 'stone', res=.55); W.box((-5.1,.2,-1.22), (.3,.3,.08), '#5c4450'); W.box((-5.1,.16,-1.19), (.22,.18,.04), '#ffb45c', 'glow'); W.block(-5.1,-1.7,.5); W.crate(-6.0, -1.35, .36, col='#d8ac7c'); [W.box((-6.1+.1*(k%3),.39,-1.44+.1*(k//3)), (.08,.05,.08), ('#e8b084','#dca074')[k%2]) for k in range(6)]
def slan(x, z, s=1.0): y = W.h(W.x0+x, z); W.add([box((0,.05,0), .2,.05,.2,.02), cyl((0,.08,0), (0,.62,0), .075), box((0,.66,0), .17,.04,.17,.015), box((0,.8,0), .11,.1,.11,.01), lathe([(.27,0),(.24,.04),(.05,.17),(0,.2)], (0,.9,0), n=16)], '#dcdcd8', 'stone', at=(x,y,z), scale=s, res=.4); W.box((x,y+.8*s,z+.112*s), (.12*s,.12*s,.01), '#ffdc90', 'glow'); W.block(x, z, .2*s); W.clear(x-.22, x+.22, z-.22, z+.22)
slan(-2.45, -1.0, 1.0); slan(2.95, -1.1, 1.0); W.add(lathe([(.3,0),(.4,.3),(.36,.44),(.3,.44),(.3,.3),(0,.3)], (3.6,0,-1.05)), '#4a88a6', 'stone', res=.5); W.cyl((3.6,.36,-1.05), .31, .02, '#8cd0e8', res=.5); W.add([ell((3.6+.14*math.cos(a),.39,-1.05+.12*math.sin(a)), .09,.01,.08) for a in (0.4,2.3,4.4)], '#6cb868', 'foliage', res=.35); W.add([ell((3.62,.44,-1.03), .05,.05,.05)], '#f7a8c0', res=.35); W.block(3.6,-1.05,.4)
W.tree(-5.6, -7.4, 1.1); W.tree(6.0, -4.6, 1.1); W.tree(-2.2, -6.8, 1.25); shr(W, -6.8, -1.3, .4, '#f29eb6'); shr(W, 6.1, -1.3, .4, '#fff0f4'); pt(W, -2.25, -.42, .19, .3, '#3f86a4', fl='#f7b6cc'); pt(W, 2.6, -.42, .19, .3, '#3f86a4', fl='#f2a04c')
# ── c · xưởng in ở Mainz
W.zone('c')
W.room(0, -.45, w=5.3, d=2.75, h=2.25, wall=('plaster', '#fff0d2'), floor=('deck', '#ffffff'), roof=('tiles', '#dc7a62'), rtype='gable', rh=3.45, side=.6, posts='#4a7890', beam='#4a7890', ridge='#b0584c', back_window=[(1.55, 1.5, .75, .75)])
zw = -3.16; W.sign('Xưởng in Gutenberg', (0, 2.62, -.02), 2.1, .36, bg=TEAL, edge='#2f6474')
for x in (-2.6, -1.3, .02, 1.0, 2.1): W.box((x, 1.12, zw), (.09,2.2,.05), '#4a7890', 'trim')
W.box((0, 1.0, zw), (5.2,.08,.05), '#4a7890', 'trim'); W.curtain(1.55, 1.5, zw+.02, .75, .75, '#5a9cb4')
W.table(-1.4, -1.72, 1.6, .66, .54, id='banKhuon', col='#e8c48c', leg='#4f88a4')
W.box((-1.62,.70,-1.84), (1.1,.03,.40), '#c89468', rot=(38,0,0)); [W.box((-1.62+s*.5,.63,-1.9), (.05,.2,.2), '#a8785c') for s in (-1,1)]; W.box((-1.62,.575,-1.655), (1.1,.05,.04), '#a8785c')
W.books(-.86, .54, -1.86, 4, .95); [W.box((-.92+.0*k,.553+.022*k,-1.6), (.3-.01*k,.02,.22), '#fff6e2', rot=(0,(k*31)%16-8,0)) for k in range(4)]
# dây phơi tờ in
W.add([cap((-2.5,1.90,-2.4), (2.55,1.90,-2.4), .008)], '#fffaf0', res=.25); 
for k, x in enumerate((-.62, .55, .96)): sheet(W, x, 1.89, -2.4, .32, .42, ini=('#d8604c','#4a90b0','#5a9c6c')[k%3], n=4)
W.mark('mayIn', .75, .05, -1.62); W.block(.75, -1.55, .55, .5)
# tủ chữ nghiêng nhiều ngăn
def typecase(x, z, w=1.0):
    y = .05; W.box((x,y+.36,z), (w,.72,.42), '#5a94ac'); [W.box((x,y+.13+.2*k,z+.215), (w*.9,.16,.02), '#7ab4c4') for k in range(3)]; [W.ball((x,y+.13+.2*k,z+.235), .02, '#f0c65a', res=.3) for k in range(3)]
    W.add([box((0,0,0), w/2,.03,.26,.01)], '#c89468', at=(x,y+.83,z), res=.4); a = math.radians(34)
    for r in range(4):
        for k in range(8): X = x-w/2+.075+(w-.15)*k/7; q = -.2+.13*r; W.box((X, y+.845-q*math.sin(a), z+q*math.cos(a)), ((w-.15)/7*.82,.02,.1), ('#7c8ca4','#6a5868')[(r+k)%2], rot=(34,0,0), bake=False)
    W.block(x, z, w/2, .22)
typecase(2.12, -2.75, .95)
W.shelf(-2.2, -2.98, .72, 1.6, .28, 4, fill='mix', col='#d8ac7c'); lampL(W, -1.35, 1.74, -1.3, '#e8a04c', .35); lampL(W, 1.9, 1.74, -1.3, '#e8a04c', .35); rug2(W, -.35, -.78, 1.5, .42, '#c8604c', '#fff2dc', '#4a90a8')
W.table(2.2, -1.62, .7, .5, .5, col='#e8c48c', leg='#4f88a4'); W.add(lathe([(.09,0),(.13,.03),(.13,.09),(.11,.09),(.1,.03),(0,.03)], (2.12,.55,-1.62)), '#5a94ac', res=.42); W.add([ell((2.12,.61,-1.62), .1,.02,.1)], '#3c3850', res=.4); W.add([ell((2.4,.62,-1.6), .07,.055,.07)], '#7a5648', res=.4); W.cyl((2.4,.66,-1.6), .022, .13, '#c89468', res=.3); 
for k in range(5): W.box((2.44+.01*(k%2), .07+.03*k, -.84), (.36,.026,.26), '#fff6e2', rot=(0,(k*29)%14-7,0))
W.block(2.44, -.84, .16)
# phố nhà khung gỗ, nhà thờ, giàn nho
fach(W, -5.0, -3.4, w=3.1, d=2.8, wh=2.5, rh=4.1, wall='#ffe9cc', roof=('tiles','#c86a58'), sh='#3c80a6'); W.door(-5.0, -3.4, .7, 1.2, '#3c80a6')
fach(W, 5.4, -3.6, w=3.0, d=2.8, wh=2.4, rh=3.9, wall='#e4f0ea', roof=('tiles','#d88468'), sh='#c8584c', fl=False, beam='#4a7890'); W.door(5.4, -3.6, .7, 1.15, '#8a5c4c')
def church(x, z, s=1.0): W.box((x,2.2*s,z), (1.7*s,4.4*s,1.7*s), '#f4dcc4', 'architecture', 'plaster'); W.add(lathe([(1.35*s,0),(.9*s,.5*s),(.12*s,2.6*s),(0,2.7*s)], (x,4.4*s,z), n=8), '#5a94a8', 'roof', res=1.0); [W.box((x,yy*s,z+.86*s), (.4*s,.8*s,.05), '#4a7c9c', 'trim') for yy in (1.5,3.4)]; W.ball((x,7.15*s,z), .12*s, '#f0c058', res=.35); W.box((x,2.6*s,z), (1.86*s,.12*s,1.86*s), '#fffaf0', 'trim')
church(2.6, -9.5, .95); fach(W, -1.4, -9.0, w=3.0, d=2.6, wh=2.4, rh=4.2, wall='#ffe9cc', win=False, roof=('tiles','#c86a58'))
W.add([cap((x,0,z), (x,1.75,z), .04) for x in (3.35,4.7) for z in (-1.5,-.95)] + [cap((3.2,1.75,z), (4.85,1.75,z), .03) for z in (-1.5,-.95)] + [cap((3.3+.35*k,1.79,-1.62), (3.3+.35*k,1.79,-.82), .022) for k in range(5)], '#b8885c', res=.3); [W.block(x, z, .08) for x in (3.35,4.7) for z in (-1.5,-.95)]
climb(W, line((3.3,1.78,-.95), (4.8,1.8,-.95), 7), .16, None, n=3); climb(W, line((3.35,.1,-.95), (3.35,1.7,-.95), 5), .1, None, n=2); climb(W, line((4.7,.1,-.95), (4.7,1.7,-.95), 5), .1, None, n=2)
for x in (3.75, 4.15, 4.5): W.add([ell((x+.045*((k%3)-1)*(1-k/12),1.62-.045*(k//3),-.92+.02*(k%2)), .034,.034,.034) for k in range(8)], '#8a62b0', res=.2)
brl(W, 3.75, -1.25, .22, .46, '#a8744c'); brl(W, 4.28, -1.3, .22, .46, '#4a7c9c'); basket(W, 4.62, -1.2, .16, .2, fill='#9468b8')
brl(W, -3.35, -1.0, .23, .5, '#a8744c'); W.crate(-3.95, -1.15, .4, col='#d8ac74'); W.crate(-3.9, -1.15, .3, y=.42, col='#8cbccc'); W.lamp(-3.05, -.55, 1.95, '#3f7c98')
W.add([lathe([(.5,0),(.5,.42),(.4,.42),(.4,.1),(0,.1)], (-5.3,0,-1.7))], '#e0dcd0', 'stone', res=.6); W.cyl((-5.3,.34,-1.7), .4, .02, '#8cd0e8', res=.5); W.cyl((-5.3,.1,-1.7), .07, .8, '#e0dcd0', prof='stone', res=.4); W.ball((-5.3,.96,-1.7), .11, '#f0c058', res=.4); W.block(-5.3,-1.7,.52)   # giếng phun
pt(W, -2.85, -1.4, .19, .3, '#3f86a4', fl='#f27a90'); pt(W, 2.9, -.45, .19, .3, '#3f86a4', fl='#ffd85a'); shr(W, -6.6, -1.6, .42, '#8c9ce4'); shr(W, 6.4, -1.5, .4, '#f29eb6'); W.tree(7.6, -3.0, 1.1)
W.bunting((-6.2, 2.45, -1.9), (-2.75, 2.3, -.5), 10, .3, ('#d0604e','#fffaf0','#5a9cb4')); W.cyl((-6.2,0,-1.9), .04, 2.5, '#fffaf0', res=.3)
W.zone('all', 0); W.orchard(('round',), n=3); W.forest(density=.6, kinds=('round','round','round','pine')); W.mountains('alps')
slim(W, .85); report(); W.finish(bake='nobake' not in sys.argv)
