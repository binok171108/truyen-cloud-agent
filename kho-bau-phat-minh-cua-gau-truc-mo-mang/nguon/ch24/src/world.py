import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch24', zones=dict(a=-12, b=0, c=12), theme='spring', seed=24, path='paving'); track(W)
def bowl(x, y, z, r=.075, c='#fffaf0', c2='#d8604c'): W.add(lathe([(r*.45,0), (r*.5,r*.18), (r,r*.8), (r*1.02,r*.86), (r*.9,r*.86), (0,r*.3)], (x,y,z)), lambda P, n: np.where(((P[:,1]-y > r*.5) & (P[:,1]-y < r*.68))[:,None], hexrgb(c2), hexrgb(c)), 'trim', res=.36)
def noren(x, y, z, w, h, c='#3f7f98', n=5, mark='#fff6e4'):   # split door curtain
    W.add([cap((x-w/2-.06,y,z), (x+w/2+.06,y,z), .018)], '#b08458', res=.3); s = w/n
    for k in range(n): cx = x-w/2+s*(k+.5); W.box((cx, y-h/2, z), (s*.93, h, .018), c, 'trim', rot=(0,0,(k%2-.5)*1.5)); W.add([ell((cx,y-h*.55,z+.012), s*.22,s*.22,.005)], mark, 'trim', res=.42)
def pack(x, y, z, s=1.0, c='#f0b84a', yaw=0): W.box((x,y+.05*s,z), (.15*s,.1*s,.045*s), '#f8e8b8', 'trim', rot=(0,yaw,0)); W.box((x,y+.05*s,z), (.154*s,.045*s,.049*s), c, 'trim', rot=(0,yaw,0))
def hen(x, z, yaw=0, c='#fffaf2', s=1.0, peck=False, y=None):   # round hen, own design
    y = W._floor(x, z) if y is None else y; h = (.17,.12) if peck else (.12,.31)
    W.add([ell((0,.16,0), .13,.105,.095), cap((.06,.19,0), (h[0]-.01,h[1],0), .055,.042), ell((-.12,.23,0), .055,.075,.03,(0,0,34))], c, at=(x,y,z), yaw=yaw, scale=s, res=.38); W.add([ell((h[0],h[1]+.05,0), .034,.03,.011), ell((h[0]+.03,h[1]-.04,0), .014,.022,.01)], '#e4523f', at=(x,y,z), yaw=yaw, scale=s, res=.3)
    W.add([cap((h[0]+.03,h[1]-(.02 if peck else 0),0), (h[0]+.062,h[1]-(.05 if peck else .008),0), .013,.004)], '#f0a83c', at=(x,y,z), yaw=yaw, scale=s, res=.3); W.add([ball((h[0]+.018,h[1]+.012,q*.034), .0085) for q in (-1,1)], '#3a2c38', at=(x,y,z), yaw=yaw, scale=s, res=.25); W.add([cap((0,.07,q*.035), (.01,0,q*.035), .009) for q in (-1,1)], '#f0a83c', at=(x,y,z), yaw=yaw, scale=s, res=.25); W.add([ell((-.02,.17,q*.088), .075,.055,.018) for q in (-1,1)], lambda P, n: np.clip(np.tile(hexrgb(c)*.9, (len(P),1)), 0, 1), at=(x,y,z), yaw=yaw, scale=s, res=.3); W.block(x, z, .14*s) if z > -3 else None
def stool(x, z, c='#c8604c'): y = W._floor(x, z); W.add([cyl((x,y+.32,z), (x,y+.38,z), .15)], c, res=.42); W.add([cap((x+a*.09,y+.33,z+b*.09), (x+a*.12,y,z+b*.12), .018) for a in (-1,1) for b in (-1,1)], '#8e6656', res=.28); W.block(x, z, .15)
def stonelamp(x, z, s=1.0): y = W.h(W.x0+x, z); W.add([box((x,y+.05*s,z), .2*s,.05*s,.2*s,.02), box((x,y+.75*s,z), .17*s,.035*s,.17*s,.015), box((x,y+1.0*s,z), .09*s,.02*s,.09*s,.01)], '#dcd8d0', 'stone', res=.4); W.cyl((x,y+.08*s,z), .08*s, .65*s, '#dcd8d0', prof='stone', res=.35); W.box((x,y+.89*s,z), (.22*s,.2*s,.22*s), '#e8e4dc', 'stone'); W.box((x,y+.89*s,z+.112*s), (.12*s,.12*s,.01), '#ffdc90', 'glow'); W.add(lathe([(.26*s,0), (.24*s,.04*s), (.05*s,.16*s), (0,.2*s)], (x,y+1.0*s,z), n=14), '#c8ccd0', 'stone', res=.5); W.block(x, z, .2*s)
# ── a · quầy mì đèn lồng
W.zone('a')
W.room(.6, -.4, w=4.5, d=2.5, h=2.2, wall=('clapboard', '#dcf0ee'), floor=('deck', '#fff2dc'), roof=('curvedtile', '#6f98ac'), rtype='gable', rh=3.05, curve_=.5, side=.55, posts='#3f7f98', beam='#3f7f98', ridge='#5a8498'); ZB = -2.9+.04
W.sign('Quầy mì', (.6, 2.42, .16), 1.3, .34, bg='#c8604c', edge='#8e4038')
W.table(.55, -1.35, 2.3, .62, .54, col='#f0d0a0', leg='#3f7f98', id='banMi'); W.box((.55, .3, -1.06), (2.2,.42,.03), '#4a8ca4', 'trim'); [W.box((-.25+.53*k, .3, -1.04), (.42,.3,.02), '#fff0d4', 'trim') for k in range(4)]
noren(.6, 2.12, -.42, 3.9, .34, '#3f7f98', 9)
W.shelf(-1.1, -2.72, .8, 1.7, .28, 4, fill='none', col='#f0d4a4'); W.shelf(2.3, -2.72, .85, 1.7, .28, 4, fill='none', col='#f0d4a4')
for k in range(4):
    y0 = .1+.413*k
    for q in range(3): (bowl(-1.36+.26*q, y0, -2.7, .1, '#fffaf0', ('#d8604c','#3f7f98','#e8a83c')[(k+q)%3]) if (k+q) % 2 else pack(-1.36+.26*q, y0, -2.68, 1.45, ('#e8705c','#5aa0c0','#7cbf8c')[(k+q)%3]))
    for q in range(3): (pack(2.02+.28*q, y0, -2.68, 1.5, ('#7cbf8c','#e8705c','#f0b84a')[(k+q)%3]) if (k+q) % 2 else W.add([cyl((2.02+.28*q,y0,-2.7), (2.02+.28*q,y0+.19,-2.7), .08)], ('#c8745c','#4a94a8','#f2d08a')[(k*2+q)%3], res=.4))
W.box((.6, 1.55, ZB), (1.5,.8,.04), '#c8604c', 'trim'); W.box((.6, 1.55, ZB+.015), (1.38,.69,.04), '#fff6e4', 'trim'); Q = ZB+.045   # tranh bát mì
W.add(extr([(.27*math.cos(a),.24*math.sin(a)) for a in np.linspace(math.pi,2*math.pi,14)], .012, (.6,1.56,Q)), '#d8604c', 'trim', res=.5); W.add([ell((.6,1.57,Q), .27,.055,.007)], '#ffe2a0', 'trim', res=.5); W.add([ell((.52,1.59,Q+.006), .055,.03,.005)], '#fffaf0', 'trim', res=.4); W.add([ell((.52,1.592,Q+.011), .025,.014,.004)], '#f5a83c', 'trim', res=.4); W.add([ell((.7,1.59,Q+.006), .06,.022,.005)], '#7cc060', 'trim', res=.4)
for k in range(3): W.add(tube([(.46+.14*k+.022*math.sin(t*5), 1.67+t*.17, Q) for t in np.linspace(0,1,6)], .008), '#8cb4c4', 'trim', res=.3)
W.add(lathe([(.17,0), (.19,.03), (.19,.24), (.21,.26), (.16,.26), (.15,.05), (0,.05)], (1.47,.59,-1.45)), '#8ca8bc', 'trim', res=.5); W.add([cap((1.47+s*.19,.79,-1.45), (1.47+s*.25,.79,-1.45), .016) for s in (-1,1)], '#5c4650', res=.3)
W.add([cyl((-.35,.59,-1.5), (-.35,.71,-1.5), .05)], '#e8a83c', res=.42); W.add([cap((-.37+.015*k,.65,-1.5), (-.4+.035*k,.86,-1.51), .007) for k in range(4)], '#a8605c', res=.28)
for x, c in ((-1.45,'#e8604c'), (-.45,'#f0a84c'), (1.65,'#e8604c'), (2.65,'#f0a84c')): W.lantern(x, 1.9, -.12, .13, c); W.add([cap((x,2.03,-.12), (x,2.22,-.12), .007)], '#5c4650', res=.25)
stool(-.1, -.72); stool(1.1, -.72, '#3f7f98'); 
W.house(-4.2, -3.2, w=3.6, d=3, wh=2.2, rh=3.7, axis='x', wall=('plaster', '#fff4e0'), roof=('curvedtile', '#7a9cb4'), curve_=.6, ridge='#5a7c94', corner='#8e6656', trimcol='#8e6656'); W.box((-4.9,1.15,-3.17), (1.1,1.2,.05), '#8e6656', 'trim'); W.box((-4.9,1.15,-3.15), (1.0,1.1,.05), '#ffe9b4', 'glow'); [W.box((-4.9+q*.25,1.15,-3.115), (.03,1.1,.02), '#8e6656', 'trim') for q in (-1,0,1)]; W.box((-4.9,1.15,-3.115), (1.0,.03,.02), '#8e6656', 'trim'); W.box((-3.4,.95,-3.17), (1.0,1.8,.05), '#3f7f98', 'trim'); [W.box((-3.4+q*.24,.95,-3.14), (.03,1.7,.02), '#fff0d4', 'trim') for q in (-1,0,1)]
W.house(5.4, -3.6, w=3.2, d=3, wh=2.3, rh=3.9, axis='x', wall=('clapboard', '#f6dcc4'), roof=('curvedtile', '#c88a80'), curve_=.6, ridge='#a86a64', corner='#8e6656', trimcol='#8e6656'); W.window(4.7, 1.3, -3.6, .8, .8, glow=True, frame='#8e6656'); W.door(6.1, -3.6, .85, 1.7, '#3c80a6'); noren(6.1, 1.95, -3.45, .95, .4, '#c8604c', 3)
stonelamp(-2.55, -1.2, 1.0); W.fence(-6.8, -2.0, -5.0, -2.0, 'bamboo'); W.tree(-3.05, -2.3, .95); W.tree(3.9, -2.1, 1.1); W.bench(-4.6, -1.2, 1.3, '#4a88a4', back=False); pt(W, 3.2, -.6, .2, .32, '#4a88a6', fl='#f29eb6'); shr(W, 5.2, -1.6, .4, fl='#fff0f4'); shr(W, -5.8, -1.3, .36, fl='#f7b6cc'); W.lamp(3.15, -1.3, 2.0, '#4f7c94') if 0 else None
# ── b · chòi gỗ sau nhà ông Ando
W.zone('b')
W.room(.75, -.4, w=4.1, d=2.6, h=2.15, wall=('clapboard', '#f6e2bc'), floor=('deck', '#f8ead0'), roof=('shingle', '#8fa8b4'), side=.6, posts='#a87858', beam='#a87858', back_window=[(-.95, 1.38, .8, .8)], ridge='#6a8ca0'); ZB = -3.0+.04
W.sign('Chòi của ông Ando', (.75, 2.36, .02), 1.9, .32, bg='#a87858', edge='#7a5444')
W.table(.3, -1.4, 1.9, .66, .54, col='#e8c890', leg='#4a88a0', id='banChoi')
W.shelf(2.25, -2.82, .8, 1.65, .28, 4, fill='none', col='#e8c890')
for k in range(4):
    for q in range(3):
        y0, x = .1+.4*k, 1.98+.27*q; m = (k*3+q) % 4
        if m == 0: bowl(x, y0, -2.8, .1, '#fffaf0', '#3f7f98')
        elif m == 1: W.add([cyl((x,y0,-2.8), (x,y0+.17,-2.8), .075)], '#c8745c', res=.38); W.add([cyl((x,y0+.17,-2.8), (x,y0+.2,-2.8), .08)], '#fff0d4', res=.35)
        elif m == 2: W.add([ell((x,y0+.08,-2.8), .09,.08,.08)], '#e8dcc4', res=.38)
        else: W.box((x,y0+.09,-2.8), (.18,.18,.18), '#7cb0c0')
W.curtain(-.2, 1.38, ZB, .8, .8, '#8cc0c4'); W.wallshelf(.95, 1.62, ZB, .9, 'jars'); W.hanglamp(.3, 1.66, -1.7, '#4a94a8', .33); W.clock(.95, 1.98, ZB, .11, '#c8604c') if 0 else None
# giàn treo mì thử nghiệm
W.add([cap((.5,1.42,-2.6), (1.55,1.42,-2.6), .018)]+[cap((x,.05,-2.6), (x,1.44,-2.6), .022) for x in (.5,1.55)], '#b88a5c', 'wood', res=.35)
for k in range(5): c = ('#ffe9a8','#f4d890','#d8c890','#ffe9a8','#e8d4a0')[k]; W.add([tube([(.62+.2*k+.03*(j-2),1.43,-2.585), (.615+.2*k+.032*(j-2),1.15,-2.57), (.62+.2*k+.034*(j-2),.9+.03*((j+k)%3),-2.575)], .0085) for j in range(5)], c, res=.22)
for k in range(2): y = W._floor(-.75, -2.4); W.add([ell((-.8+.42*k,y+.22,-2.55+.06*k), .22,.23,.18), ell((-.8+.42*k,y+.46,-2.55+.06*k), .1,.07,.09)], ('#f4ecd8','#ecdcb8')[k], res=.45); W.add([ell((-.8+.42*k,y+.24,-2.38+.06*k), .1,.07,.02)], '#5a9cb4', res=.4); W.block(-.8+.42*k, -2.5, .2)
W.add(lathe([(.18,0), (.2,.03), (.2,.26), (.22,.28), (.17,.28), (.16,.05), (0,.05)], (2.3,.05,-1.2)), '#7c9cb4', 'trim', res=.5); W.block(2.3, -1.2, .22); W.add([ell((2.3,.3,-1.2), .155,.03,.155)], '#f6d890', res=.4)
W.books(-.42, .59, -1.6, 3, .85, lying=True)
# nhà chính có hiên gỗ
W.house(-4.5, -2.9, w=3.9, d=3.2, wh=2.25, rh=3.9, axis='x', wall=('plaster', '#fffaf0'), roof=('curvedtile', '#6f94ac'), curve_=.6, ridge='#547890', corner='#8e6656', trimcol='#8e6656'); W.box((-4.5,.22,-2.55), (3.9,.1,.75), '#e0b888', 'wood', 'deck'); [W.box((x,.1,-2.25), (.1,.2,.1), '#8e6656') for x in (-6.2,-4.5,-2.8)]; W.block(-4.5, -2.5, 1.95, .4); W.clear(-6.5, -2.5, -2.95, -2.1)
for x, c in ((-5.55,'#fff6e0'), (-4.5,'#fff6e0'), (-3.45,'#3f7f98')): W.box((x,1.2,-2.87), (.98,1.75,.04), '#8e6656', 'trim'); W.box((x,1.2,-2.855), (.88,1.65,.04), c, 'trim'); [W.box((x+q*.22,1.2,-2.83), (.025,1.65,.02), '#a87858', 'trim') for q in (-1,0,1)]; [W.box((x,.7+.33*j,-2.83), (.88,.025,.02), '#a87858', 'trim') for j in range(4)]
W.add([ell((-5.7,.34,-2.4), .2,.06,.17)], '#e07a68', res=.42); W.lantern(-2.75, 1.85, -2.5, .12, '#f0a84c')
hen(-2.0, -1.0, 30, '#fffaf2', 1.15); hen(-2.75, -.85, -150, '#e8b070', 1.05, peck=True); hen(-3.5, -1.35, 60, '#fffaf2', 1.0, peck=True); hen(3.6, -.95, 200, '#d8905c', 1.05); W.add([ell((3.35+.13*k,.06,-.75-.07*(k%2)), .05,.045,.04) for k in range(3)], '#ffe27a', res=.35)
# chuồng gà và luống rau
W.box((4.75,.5,-2.4), (1.2,.62,.8), '#e8c08c', 'wood'); W.box((4.75,.5,-1.985), (.95,.42,.03), '#5c4650', 'trim'); [W.box((4.35+.13*k,.5,-1.965), (.025,.42,.02), '#fff0d4', 'trim') for k in range(7)]; W.add(extr([(-.75,0), (.75,0), (0,.42)], .95, (4.75,.8,-2.4)), '#c8745c', 'roof', 'shingle'); [W.box((4.75+a*.5,.1,-2.4+b*.32), (.08,.24,.08), '#8e6656') for a in (-1,1) for b in (-1,1)]; W.block(4.75, -2.4, .65, .45); W.clear(4.1, 5.4, -2.9, -1.9)
for r in range(2):
    W.box((5.95,.06,-1.1-.5*r), (1.7,.12,.32), '#a8785c', 'terrain' if 0 else 'prop')
    for k in range(6): W.add([ell((5.25+.28*k,.2,-1.1-.5*r), .11,.1,.1)], lambda P, n: mix('#3f9454', '#b4e070', ss(n[:,1], -.4, .8)), 'foliage', res=.3)
W.block(5.95, -1.35, .9, .45); W.clear(5.0, 6.9, -1.9, -.85); W.fence(3.6, -3.4, 7.6, -3.4, 'bamboo'); W.tree(3.55, -4.4, 1.05); W.tree(-6.95, -1.7, .95); pt(W, -1.55, -.5, .19, .3, '#4a88a6', fl='#f7b6cc'); stonelamp(-1.75, -1.9, .85); shr(W, -5.6, -1.4, .34, fl='#ffffff')
# ── c · cửa hàng ở Osaka cuối năm 1958
W.zone('c')
W.room(0, -.4, w=5.0, d=2.6, h=2.3, wall=('clapboard', '#e8f2e8'), floor=('floortile', '#f8ead4'), roof=('slate', '#8fb0c8'), rtype='flat', side=.6, posts='#fffaf0', beam='#4a8ca4'); ZB = -3.0+.04
W.awning(0, 2.3, -.36, 5.2, .55, '#e8a83c', '#fffaf0', .25, 14); W.sign('Cửa hàng mì 1958', (0, 2.72, -.05), 2.2, .34, bg='#c8604c', edge='#8e4038')
W.table(0, -1.4, 2.3, .66, .54, col='#fff2dc', leg='#4a8ca4', id='quay'); W.box((0,.3,-1.09), (2.2,.42,.03), '#5aa0b4', 'trim'); [W.box((-.8+.53*k,.3,-1.07), (.42,.3,.02), '#f6e8c8', 'trim') for k in range(4)]
W.shelf(-1.75, -2.82, 1.15, 1.75, .3, 4, fill='none', col='#f4e4c8'); W.shelf(1.75, -2.82, 1.15, 1.75, .3, 4, fill='none', col='#f4e4c8')
for s_, xs in enumerate((-1.75, 1.75)):
    for k in range(4):
        for q in range(4): pack(xs-.4+.265*q, .1+.425*k, -2.78, 1.5, ('#f0b84a','#e8705c','#5aa0c0','#7cbf8c')[(k+(q//2)+s_) % 4]); (q % 2 == k % 2) and pack(xs-.4+.265*q, .1+.425*k+.15, -2.8, 1.4, ('#f0b84a','#e8705c','#5aa0c0','#7cbf8c')[(k+1+(q//2)+s_) % 4])
W.box((0, 1.52, ZB), (1.5,.95,.04), '#4a8ca4', 'trim'); W.box((0, 1.52, ZB+.015), (1.38,.84,.04), '#fff6e4', 'trim'); Q = ZB+.045   # áp phích: ấm nước, bát mì, đồng hồ
W.add([ell((-.38,1.58,Q), .14,.12,.007), cap((-.26,1.6,Q), (-.17,1.68,Q), .018)]+ring((-.38,1.7,Q), .08,.012,axis='z',n=10,a0=0,a1=180), '#5a9cb4', 'trim', res=.42); W.add(extr([(.19*math.cos(a),.17*math.sin(a)) for a in np.linspace(math.pi,2*math.pi,12)], .012, (.05,1.48,Q)), '#d8604c', 'trim', res=.5); W.add([ell((.05,1.485,Q+.002), .19,.04,.007)], '#ffe2a0', 'trim', res=.5); W.add([cyl((.46,1.56,Q-.004), (.46,1.56,Q+.004), .13)], '#f0b84a', 'trim', res=.6); W.add([cyl((.46,1.56,Q), (.46,1.56,Q+.008), .105)], '#fffaf0', 'trim', res=.6); W.add([cap((.46,1.56,Q+.012), (.46,1.64,Q+.012), .008), cap((.46,1.56,Q+.012), (.51,1.6,Q+.012), .008)], '#4c465c', 'trim', res=.3)
for k in range(3): W.add(tube([(-.03+.08*k+.015*math.sin(t*5), 1.55+t*.13, Q) for t in np.linspace(0,1,5)], .007), '#8cb4c4', 'trim', res=.3)
W.hanglamp(-.9, 1.78, -1.7, '#e8705c', .32); W.hanglamp(.9, 1.78, -1.7, '#e8705c', .32)
for k in range(3):   # tháp gói mì trước quầy
    for q in range(3-k): pack(-2.05+.24*q+.12*k, .05+.15*k, -.95, 1.5, ('#f0b84a','#e8705c','#5aa0c0')[(k+q)%3])
W.block(-1.82, -.95, .38, .1); W.crate(2.05, -1.0, .4, col='#8cc0d0'); [pack(1.95+.18*k, .42, -1.0, 1.3, ('#e8705c','#7cbf8c')[k], yaw=20*k) for k in range(2)]
W.house(-5.0, -3.3, w=3.4, d=3, wh=2.9, rh=4.0, axis='x', wall=('clapboard', '#ffe4cc'), roof=('curvedtile', '#7a9cb4'), curve_=.5, ridge='#5a7c94', corner='#8e6656', trimcol='#8e6656'); W.window(-5.8, 2.2, -3.3, .7, .7, glow=True, frame='#8e6656'); W.window(-4.3, 2.2, -3.3, .7, .7, glow=True, frame='#8e6656'); W.awning(-5.0, 1.72, -3.26, 3.2, .5, '#4a94a8', '#fffaf0', .2, 10); W.door(-4.4, -3.3, .85, 1.45, '#3c80a6'); W.box((-5.7,.75,-3.26), (1.1,1.0,.05), '#9cd0ec', 'trim'); noren(-5.7, 1.4, -3.2, 1.0, .3, '#c8604c', 4)
W.house(5.3, -3.5, w=3.4, d=3, wh=2.7, rh=3.8, axis='x', wall=('plaster', '#dcecf0'), roof=('curvedtile', '#c88a80'), curve_=.5, ridge='#a86a64', corner='#8e6656', trimcol='#8e6656'); W.window(4.5, 2.05, -3.5, .7, .7, glow=True, frame='#8e6656'); W.window(6.1, 2.05, -3.5, .7, .7, glow=True, frame='#8e6656'); W.awning(5.3, 1.65, -3.46, 3.2, .5, '#7cbf8c', '#fffaf0', .2, 10); W.door(6.0, -3.5, .8, 1.4, '#c86a5c'); W.box((4.7,.75,-3.46), (1.1,1.0,.05), '#9cd0ec', 'trim')
# xe đạp chở hàng, cột đèn, dây cờ
bx, bz = 4.2, -1.35
for s in (-.36, .36): W.add(ring((bx+s,.24,bz), .21,.02,axis='z',n=16), '#4a5068', res=.3); W.add([cap((bx+s,.24,bz), (bx+s+math.cos(a)*.2,.24+math.sin(a)*.2,bz), .005) for a in (0,1.05,2.1,3.14,4.2,5.2)], '#c8d4de', res=.2)
W.add([cap((bx-.36,.24,bz), (bx-.05,.27,bz), .016), cap((bx-.05,.27,bz), (bx-.16,.58,bz), .016), cap((bx-.36,.24,bz), (bx-.16,.55,bz), .013), cap((bx-.05,.27,bz), (bx+.24,.58,bz), .018), cap((bx+.36,.24,bz), (bx+.23,.68,bz), .016)], '#3f8a98', res=.32); W.add([ell((bx-.17,.62,bz), .09,.03,.05)], '#8e5a4c', res=.35); W.add([cap((bx+.22,.7,bz-.13), (bx+.22,.7,bz+.13), .013)], '#5c4650', res=.3); W.box((bx-.42,.62,bz), (.34,.26,.32), '#f0b84a', 'trim'); W.box((bx-.42,.62,bz+.165), (.24,.12,.01), '#fff6e4', 'trim'); W.block(bx, bz, .62, .2); W.clear(bx-.7, bx+.65, bz-.2, bz+.2)
W.lamp(-3.0, -.7, 2.1, '#4f7c94'); W.tree(6.8, -1.9, 1.05); W.tree(-6.8, -1.9, 1.0); W.bench(-4.5, -1.3, 1.3, '#4a88a4'); pt(W, 2.9, -.55, .2, .32, '#4a88a6', fl='#f29eb6'); pt(W, -3.4, -1.6, .19, .3, '#4a88a6', fl='#ffd85a'); W.bunting((-6.6, 2.5, -1.6), (-2.6, 2.35, -.5), 12, .3, ('#e8604c','#fffaf0','#f0b84a')); W.bunting((2.6, 2.35, -.5), (6.6, 2.5, -1.6), 12, .3, ('#e8604c','#fffaf0','#f0b84a')); [W.cyl((x,0,-1.6), .045, 2.7, '#fffaf0', prof='trim', res=.3) for x in (-6.6, 6.6)]
W.zone('all', 0); W.orchard(n=6); W.forest(density=.7); W.mountains('soft'); skyline(W, z=-58, n=20, hmin=3, hmax=6)
report(); W.finish(bake='nobake' not in sys.argv)
