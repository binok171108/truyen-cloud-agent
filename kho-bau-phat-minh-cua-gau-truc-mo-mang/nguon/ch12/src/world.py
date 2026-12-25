import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch12', zones=dict(a=-12, b=0, c=12), theme='spring', seed=12, path='tiles', theme_over=dict(leaf=['#4c9276', '#84bc7c', '#b8da88', '#ecf2ac'])); track(W)
def tilewall(x, z, w, y0, h, c1='#bfe4e4', c2='#e8f6f4', s=.205):   # little two-tone wall tiles
    nx, ny = int(w/s), int(h/s); V_, F1, F2 = [], [], []
    for i in range(nx):
        for j in range(ny):
            b = len(V_); a, y = x-w/2+i*s+.008, y0+j*s+.008; V_ += [(a,y,z), (a+s-.016,y,z), (a+s-.016,y+s-.016,z), (a,y+s-.016,z)]; (F1 if (i+j) % 2 else F2).append((b,b+1,b+2,b+3))
    W.mesh(V_, F1, c1, 'trim', flip_to=(0,0,1)); W.mesh(V_, F2, c2, 'trim', flip_to=(0,0,1))
# ── a · sân rửa mặt trong vườn
W.zone('a')
W.room(.55, -.45, w=4.2, d=2.3, h=2.15, wall=('clapboard', '#fff2d4'), floor=('floortile', '#dff0ee'), roof=('tiles', '#f0988a'), side=.55, beam='#fcf8f0'); W.box((.55, 1.13, -2.72), (4.1, .05, .05), '#5aa0b0', 'trim'); tilewall(.55, -2.735, 4.08, .1, 1.02)
W.table(.75, -2.05, 2.5, .62, .56, col='#fffaf0', leg='#5a9cb4', id='bonRua'); W.box((.75, .3, -1.78), (2.36, .44, .03), '#8cc8d0', 'trim'); [W.ball((.75+q, .34, -1.755), .024, '#f0c050', res=.3) for q in (-.62, -.12, .12, .62)]
for x in (.1, 1.42):   # two basins with taps and round mirrors
    W.add(lathe([(.1,0), (.2,.06), (.235,.1), (.215,.1), (.17,.05), (0,.03)], (x, .56, -2.05), kz=.85), '#ffffff', 'trim', res=.5); W.add([cap((x, .57, -2.27), (x, .8, -2.27), .018), cap((x, .8, -2.27), (x, .77, -2.14), .016), cap((x-.07, .66, -2.27), (x+.07, .66, -2.27), .014)], '#8cb0c8', res=.4)
    W.add(cyl((x, 1.52, -2.73), (x, 1.52, -2.69), .33), '#5aa0b0', 'trim', res=.8); W.add(cyl((x, 1.52, -2.7), (x, 1.52, -2.675), .28), lambda P, n: mix('#7cc0e0', '#e8f8fe', ss(P[:,0]*.7+P[:,1]+.12*np.sin((P[:,0]-P[:,1])*9), 1.3+x*.7, 1.72+x*.7)), 'trim', res=.8)
W.shelf(2.32, -2.55, .62, 1.7, .28, 3, fill='cloth', col='#f4e4c8'); W.sign('Sân rửa mặt', (.55, 2.36, .0), 1.5, .32, bg='#5aa0b0', edge='#3f7c90')
bx, bz = -1.02, -2.2   # bồn tắm nhỏ đầy bọt, vịt cao su
W.add(lathe(curve([(.0,.1), (.26,.1), (.36,.2), (.4,.44), (.43,.47), (.4,.49), (.36,.46), (0,.42)], 2), (0,0,0), kz=.72), lambda P, n: mix('#f4fafc', '#ffffff', ss(n[:,1], -.4, .5)), 'trim', at=(bx,.05,bz), res=.6); W.add([ball((bx+a*.24,.1,bz+b*.15), .055) for a in (-1,1) for b in (-1,1)], '#f0c050', res=.35)
W.add([ell((bx+a, .5+c, bz+b), r, r*.75, r) for a, b, c, r in ((-.2,.05,0,.12), (-.05,-.08,.02,.13), (.12,.06,0,.12), (.24,-.03,0,.1), (.0,.12,-.01,.1))], '#fbfeff', res=.34); W.add([ell((bx+.02,.63,bz+.05), .1,.075,.085), ball((bx+.07,.74,bz+.07), .06)], '#ffe27a', res=.42); W.add([ell((bx+.1,.73,bz+.125), .032,.016,.03)], '#f08a4c', res=.35); [W.ball((bx+.05+q*.032,.755,bz+.122), .009, '#4a3c48', res=.25) for q in (-1,1)]; W.block(bx, bz, .42, .32)
W.window(-1.0, 1.55, -2.75, .7, .72); W.curtain(-1.0, 1.55, -2.71, .7, .72, '#f4a0b0'); W.picture(.76, 1.6, -2.71, .4, .44, 'boat', '#5aa0b0')
W.hanglamp(.1, 1.72, -1.7, '#5aa0b0', .34); W.hanglamp(1.42, 1.72, -1.7, '#5aa0b0', .34); rug2(W, .6, -.98, 2.2, .72, '#f4a0b0', '#fff6ec', '#5ab0c0')
pt(W, 1.86, -2.2, .075, .1, '#e08a5c', y=.56); W.add([cyl((-.36,.56,-2.16), (-.36,.68,-2.16), .038), cyl((-.24,.56,-2.2), (-.24,.65,-2.2), .034)], '#f2b84c', res=.42); W.add([cyl((-.36,.68,-2.16), (-.36,.72,-2.16), .016), cyl((-.24,.65,-2.2), (-.24,.69,-2.2), .015)], '#fffaf0', res=.3)   # lọ xà phòng, chậu cây nhỏ
basket(W, 2.3, -1.75, .19, .3, '#e0b878'); [W.add(cap((2.22+.08*k,.36+.02*(k%2),-1.82), (2.22+.08*k,.38,-1.66), .055), c, res=.36) for k, c in enumerate(('#7ab8d8','#fff2dc','#8cc8a4'))]
pt(W, 2.18, -2.55, .09, .12, '#4a88a6', y=1.76); W.add([ell((2.45,1.83,-2.55), .07,.07,.06)], '#f2b84c', res=.4)
W.bunting((-1.35, 2.06, -.33), (2.45, 2.06, -.33), 11, .16)
climb(W, line((2.86, .5, -.36), (2.86, 2.05, -.36), 6)+line((2.8, 2.3, -.24), (2.0, 2.32, -.14), 4), .13, '#f29ec0')
# laundry line with towels
for x in (-4.5, -2.35): W.cyl((x, 0, -1.55), .045, 1.75, '#fcf8f0', prof='trim'); W.block(x, -1.55, .08)
W.add(tube([(-4.5,1.68,-1.55), (-3.4,1.6,-1.55), (-2.35,1.68,-1.55)], .01), '#8a9cac', res=.3)
for k, c in enumerate(('#7ab8d8', '#fff2dc', '#f4a0b0', '#8cc8a4')): W.box((-4.18+.5*k, 1.3, -1.55), (.38, .62, .02), c, 'trim', rot=(3, 0, (-1, 1, -.5, 1)[k])); W.box((-4.18+.5*k, 1.08, -1.535), (.38, .05, .02), '#ffffff', 'trim'); W.box((-4.18+.5*k, 1.63, -1.54), (.03, .07, .03), '#e0794f')
W.house(4.6, -3.7, w=3.3, d=3.1, wh=2.3, rh=3.9, wall=('clapboard', '#ffe6c8'), roof=('tiles', '#f0988a')); W.window(5.35, 1.25, -3.7, .65, .8, shutters='#458a88', flowers=True, glow=True); W.door(4.0, -3.7, .85, 1.7, '#3c80a6', arch=True)
W.house(-4.4, -4.6, w=3.0, d=2.6, wh=2.0, rh=3.2, axis='x', wall=('plaster', '#dff0e4'), roof=('shingle', '#8cb0c4')); W.window(-5.1, 1.15, -4.6, .6, .7, glow=True); W.door(-3.9, -4.6, .75, 1.5, '#e88a78')
W.fence(-6.4, -2.2, -5.2, -2.2); pt(W, -1.85, -.45, .22, .34, '#4a88a6', fl='#f29eb6'); shr(W, 3.6, -1.5, .42, fl='#f8c0d0'); shr(W, -5.7, -1.4, .4, fl='#ffd85a'); W.tree(-5.9, -3.2, 1.05); dots(W, [(-5.9+math.cos(k*2.4)*(.25+.55*((k*7)%10)/10), 2.05+.5*math.sin(k*1.7)+.1*(k%3), -3.2+.98*(1-.3*abs(math.cos(k*2.4)))) for k in range(14)], .075, '#e8604c')
lavrow(W, 3.75, 5.6, -1.75, .3, '#f29ec0'); herbbed(W, 4.75, -1.0, 1.4, .55, cols=('#ffd85a','#f29eb6','#fff6e8')); herbbed(W, -5.3, -.95, 1.2, .5, cols=('#f29eb6','#ffd85a','#fff6e8'))
basket(W, -3.15, -1.2, .2, .22, '#e0b878'); [W.add(cap((-3.24+.09*k,.24+.02*(k%2),-1.28), (-3.24+.09*k,.26,-1.12), .055), c, res=.36) for k, c in enumerate(('#f4a0b0','#fff2dc','#7ab8d8'))]

W.add([cap((3.4,.0,-.95), (3.4,.72,-.95), .055), cap((3.4,.66,-.95), (3.4,.62,-.74), .035), cap((3.4,.74,-.95), (3.6,.92,-1.05), .024)], '#4a90b0', res=.45); W.add(lathe([(.14,0), (.19,.22), (.2,.24), (.17,.24), (.12,.03), (0,.03)], (3.4,0,-.58)), '#c8d8e0', res=.45); W.block(3.4, -.75, .2, .3)
# ── b · bờ sông xứ Lưỡng Hà cổ
W.zone('b')
W.water(-7.2, 5.6, -13, -4.6, y=-.14, shore=1.3)
# reed guest house: a big bent-reed vault, open to the front
for k in range(5):
    z0 = -1.55-.42*k; W.add([cap((2.75+1.35*math.cos(t0), 1.95*math.sin(t0)**.85 if math.sin(t0) > 0 else 0, z0), (2.75+1.35*math.cos(t1), 1.95*max(0, math.sin(t1))**.85, z0), .075) for t0, t1 in zip(np.linspace(0, math.pi, 9)[:-1], np.linspace(0, math.pi, 9)[1:])], '#d8b468', 'wood', res=.4)
V_, F_, U_ = [], [], []; T_ = np.linspace(0, math.pi, 15)
for zz in (-1.5, -3.4):
    for t in T_: V_.append((2.75+1.32*math.cos(t), 1.92*max(0, math.sin(t))**.85, zz)); U_.append((t*1.9, zz*.7))
F_ = [(i, i+1, 15+i+1, 15+i) for i in range(14)]; W.mesh(V_, F_, '#f6e0a4', 'roofo', 'thatch', U_, smooth_=True, flip_to=(0,1,0)); W.mesh([(2.75+(v[0]-2.75)*.97, v[1]*.97, v[2]) for v in V_], F_, '#e8cc90', 'roofo', 'thatch', U_, smooth_=True, flip_to=(0,-1,0)); W.mesh([(2.75+1.3*math.cos(t), 1.9*max(0, math.sin(t))**.85, -3.38) for t in T_], [tuple(range(15))], '#f8e6b4', 'architecture', 'plaster', flip_to=(0,0,1))
W.block(2.75, -2.6, 1.4, .8); W.clear(1.3, 4.2, -3.5, -1.3); W.paving(1.45, 4.05, -3.4, -1.45, 'sand', '#ffeabc', .02); W.add([box((2.75,.05,-2.3), .8,.02,.5,.01)], '#58a4b0', 'prop'); W.add([box((2.75,.065,-2.3), .66,.02,.38,.01)], '#f2c468', 'prop'); W.add([cap((2.2,.16,-2.85), (2.65,.16,-2.85), .1), cap((2.85,.16,-2.85), (3.3,.16,-2.85), .1)], '#e07a68', res=.5); W.add([cyl((2.75,1.25,-3.36), (2.75,1.25,-3.33), .24)], '#58a4b0', 'trim', res=.7); W.add([cyl((2.75,1.25,-3.34), (2.75,1.25,-3.31), .15)], '#f6cf6a', 'trim', res=.6)
# lúa mạch, lò đất, dệt thảm, phơi cá, cừu
wheat(W, 4.6, 7.0, -3.4, -2.3, 4, .2, .7)
W.add(lathe(curve([(.34,0), (.36,.2), (.28,.46), (.17,.58), (.15,.6), (.12,.56), (.12,.3), (0,.3)], 2), (4.75, 0, -1.35)), lambda P, n: mix('#c88458', '#f0bc88', ss(n[:,1]*.5+n[:,2]*.5+nz3(P, 7)*.3, -.4, .8)), 'stone', res=.55); W.add(ell((4.75,.2,-1.03), .1,.12,.05), '#5a4450', res=.42); W.add(ell((4.75,.17,-.995), .06,.06,.03), '#ff9c48', res=.4); W.block(4.75, -1.35, .36)
W.box((5.5, .24, -1.0), (.7, .06, .4), '#c89060', 'wood'); [W.box((5.5+q*.28, .11, -1.0), (.06, .22, .34), '#a87448', 'wood') for q in (-1,1)]; [W.add(ell((5.3+.2*k,.31+.0*k,-1.0+.05*(k%2)), .11,.045,.1), '#ecbc78', res=.42) for k in range(3)]; W.block(5.5, -1.0, .36, .2)
W.add([cap((-5.9,0,-1.0), (-5.9,1.25,-1.0), .03), cap((-4.9,0,-1.0), (-4.9,1.25,-1.0), .03), cap((-6.0,1.2,-1.0), (-4.8,1.2,-1.0), .03), cap((-5.95,.2,-1.0), (-4.85,.2,-1.0), .022)], '#a87850', 'wood', res=.35); m_ = 8; V2 = [(-5.8+.8*i/m_, 1.16-.9*j/9, -.985) for j in range(10) for i in range(m_+1)]
def det(P, n): v = np.floor((P[:,1]-.26)/.1+.5); u = np.abs(P[:,0]-W.x0+5.4)/.4; return np.where((np.abs(np.sin(v*1.0+u*3.2)) > .72)[:,None], hexrgb('#f2c468'), np.where((v % 3 == 0)[:,None], hexrgb('#58a4b0'), np.where((v % 3 == 1)[:,None], hexrgb('#e07a58'), hexrgb('#fff0d4'))))
W.mesh(V2, [(j*(m_+1)+i, j*(m_+1)+i+1, (j+1)*(m_+1)+i+1, (j+1)*(m_+1)+i) for j in range(9) for i in range(m_)], det, 'trim', flip_to=(0,0,1), bake=False); W.block(-5.4, -1.0, .55, .08)
cuu(W, -2.55, -1.0, .95, 20); cuu(W, 4.35, -.72, .8, 200)
W.add([cap((1.0,0,-3.7), (1.0,1.15,-3.7), .025), cap((-.35,0,-3.7), (-.35,1.15,-3.7), .025), cap((-.45,1.1,-3.7), (1.1,1.1,-3.7), .02)], '#a87850', 'wood', res=.3); [W.add([ell((-.15+.22*k,.88,-3.69), .04,.13,.018), ell((-.15+.22*k,.73,-3.69), .05,.03,.012)], ('#8cb4cc','#a8c8d4')[k%2], res=.36) for k in range(5)]
[lotusf(W, *q) for q in ((-1.6,-.1,-5.3,'#f29ec0'), (-2.2,-.1,-5.9,'#fff0f4'), (.9,-.1,-5.6,'#f29ec0'))]
W.add([ell((2.9+.0,.02,-7.6), 1.1,.2,.3)], '#d8a868', 'wood', res=.5); W.cyl((2.7,.1,-7.6), .03, 1.7, '#8e6656', res=.25); W.mesh([(2.05,.45,-7.57), (3.4,.6,-7.57), (2.78,1.8,-7.57)], [(0,1,2)], '#fff2d8', 'trim', flip_to=(0,0,1), bake=False)
basket(W, 1.75, -1.25, .17, .16, fill=('#b8604c','#8c4c54','#d08050'), fr=.045); basket(W, 3.85, -1.2, .16, .15, fill=('#8cc054','#f0b84a')); W.box((-3.55,1.62,-1.95), (1.25,.03,.62), '#e8a878', 'trim', rot=(-16,0,0)); [W.box((-4.05+.25*k,1.625,-1.945), (.11,.034,.625), '#fff2dc', 'trim', rot=(-16,0,0)) for k in range(5)]; W.add([cap((-3.55+q*.58,0,-1.68), (-3.55+q*.58,1.55,-1.68), .025) for q in (-1,1)], '#a87850', 'wood', res=.3); W.block(-4.13,-1.68,.05); W.block(-2.97,-1.68,.05)
for x, w, c in ((-4.75,.5,'#58a4b0'), (-4.35,.3,'#e07a58')): W.box((x,1.72,-2.2), (w*.7,.5,.03), c, 'trim'); W.box((x,1.55,-2.18), (w*.7,.06,.03), '#fff0d4', 'trim')
# mudbrick house, painted, blue door
W.box((-4.0, .95, -3.2), (2.7, 1.9, 1.9), '#ffeac4', prof='architecture', tex='mudbrick'); W.box((-4.0, 1.95, -3.2), (2.86, .16, 2.06), '#fff4dc', 'trim'); W.box((-4.7, 2.35, -3.4), (1.2, .8, 1.3), '#ffeac4', prof='architecture', tex='mudbrick'); W.box((-4.7, 2.8, -3.4), (1.34, .12, 1.44), '#fff4dc', 'trim'); W.door(-3.5, -2.25, .7, 1.4, '#3c80a6', frame='#fff4dc'); W.window(-4.65, 1.1, -2.25, .5, .5, frame='#4a9aa8', bars=False); W.block(-4.0, -3.2, 1.4, 1.0); W.clear(-5.4, -2.6, -4.2, -2.2)
for k in range(9): W.box((-5.2+.3*k, 1.7, -2.235), (.18, .18, .02), ('#e07a54', '#4a9aa8', '#f2b84c')[k % 3], 'trim', rot=(0, 0, 45))
W.add([cap((-2.95+.13*k, 0, -2.0), (-2.9+.13*k, 1.9, -2.24), .02) for k in (0, 3)] + [cap((-2.95, .3+.3*k, -2.05-.035*k), (-2.5, .3+.3*k, -2.05-.035*k), .016) for k in range(5)], '#b88a5c', 'wood', res=.35)
# the toothbrush tree: small leafy tree with thin twigs at a child's height
for (p0, p1, r0, r1) in (((-1.05,0,-1.7), (-1.0,.75,-1.7), .1, .075), ((-1.0,.72,-1.7), (-1.4,1.35,-1.65), .06, .035), ((-1.0,.72,-1.7), (-.65,1.4,-1.75), .06, .035), ((-1.0,.75,-1.7), (-1.02,1.5,-1.8), .055, .035), ((-1.2,1.05,-1.66), (-1.62,1.05,-1.4), .028, .014), ((-.8,1.1,-1.72), (-.4,1.02,-1.45), .028, .014)): W.add([cap(p0, p1, r0, r1)], lambda P, n: mix('#9c7864', '#d0a884', ss(n[:,0]*.5+n[:,1]*.5, -.5, .6)), 'wood', res=.45)
W.add([ell((-1.45,1.55,-1.7), .42,.3,.36), ell((-.62,1.6,-1.75), .42,.3,.36), ell((-1.02,1.85,-1.85), .5,.34,.4)], lambda P, n: mix('#4a9a70', '#b8dc80', ss(n[:,1]+nz3(P, 6)*.7, -.4, .9)), 'foliage', res=.55); W.add([ell((x,y,z), .1,.03,.055,(20,a,14)) for x, y, z, a in ((-1.62,1.09,-1.4,20), (-1.52,1.12,-1.46,80), (-.42,1.06,-1.45,-20), (-.5,1.12,-1.5,-70))], '#8cc868', 'foliage', res=.35); W.block(-1.05, -1.7, .18); W.clear(-1.3, -.8, -1.9, -1.5)
W.box((-.05, .2, -1.05), (1.25, .4, .56), '#f0e4d0', 'stone', 'stonewall'); W.box((-.05, .42, -1.05), (1.36, .07, .66), '#fff6e4', 'stone'); W.mark('banDa', -.05, .457, -1.05); W.block(-.05, -1.05, .7, .34); W.clear(-.75, .65, -1.4, -.7)
for x, z, r, h, c in ((1.05, -1.55, .17, .46, '#d98a5c'), (1.3, -1.25, .13, .32, '#4a88a6'), (-2.15, -1.55, .18, .5, '#e6a878'), (-2.45, -1.25, .12, .3, '#4a9a90')): W.add(lathe([(0,0), (r*.5,0), (r,h*.45), (r*.95,h*.62), (r*.45,h*.82), (r*.6,h), (r*.4,h), (0,h*.8)], (x,0,z)), lambda P, n, c=c, h=h: np.where((np.abs(P[:,1]-h*.5) < h*.06)[:,None], hexrgb('#fff0cc'), hexrgb(c)), res=.42); W.block(x, z, r)
W.add(lathe([(.3,0), (.52,.12), (.56,.3), (.5,.3), (.44,.14), (0,.08)], (-.2, -.1, -5.4)), '#c89a5c', 'prop', res=.5); W.add([cap((-.5,.1,-5.3), (.4,.75,-5.2), .02)], '#a87850', res=.4)
W.tree(-6.1, -1.9, 1.0); palm(W, 5.0, -2.5, 1.1); palm(W, 5.9, -3.6, .95)
for x, z in ((-2.6, -4.3), (1.0, -4.2), (5.2, -4.0)):   # reeds
    W.add([cap((x+.11*k, -.1, z+.05*(k % 2)), (x+.11*k+.05*(k-2), .75+.12*(k % 3), z), .012, .008) for k in range(5)], '#7cb45c', 'foliage', res=.25); W.add([cap((x+.11*k+.05*(k-2), .75+.12*(k % 3), z), (x+.11*k+.055*(k-2), .92+.12*(k % 3), z), .024) for k in (0, 2, 4)], '#b07c58', 'foliage', res=.3)
for k, (w, y, h) in enumerate(((4.6, 0, 1.6), (3.3, 1.6, 1.3), (2.0, 2.9, 1.1), (1.0, 4.0, .7))): W.box((1.3, y+h/2, -18), (w, h, w*.8), '#f4d49c', prof='architecture', tex='mudbrick'); W.box((1.3, y+h, -18), (w+.14, .12, w*.8+.14), '#fff0cc', 'trim')
W.box((1.3, 1.5, -15.7), (.8, 3.0, .7), '#ffe8bc', 'architecture', 'mudbrick'); W.clear(-1.1, 3.7, -20, -15.5)
shr(W, 4.6, -1.3, .36, fl='#ffd85a'); shr(W, -6.6, -1.3, .34, fl='#f29eb6')
# ── c · hiệu bàn chải năm 1938
W.zone('c')
W.room(0, -.35, w=5.0, d=2.7, h=2.3, wall=('clapboard', '#e4f2ea'), floor=('floortile', '#f8e8d4'), roof=('slate', '#8fb0c8'), rtype='flat', side=.65, posts='#fffaf0', beam='#4a94a0', wain=None)
W.awning(0, 2.3, -.3, 5.2, .55, '#4fa09a', '#fffaf0', .26, 16); W.sign('Hiệu bàn chải 1938', (.5, 2.72, .0), 2.3, .36, bg='#3f7f94', edge='#2f6074')
W.table(-.15, -1.45, 2.6, .64, .56, col='#fff6e4', leg='#5a94ac', id='quay'); W.box((-.15, .3, -1.15), (2.5, .42, .03), '#7cc0c4', 'trim'); [W.box((-1.0+.57*k, .3, -1.13), (.44, .3, .02), '#e4f4f0', 'trim') for k in range(4)]
W.shelf(-1.75, -2.88, 1.2, 1.75, .3, 4, fill='boxes', col='#f4e6cc'); W.shelf(1.75, -2.88, 1.2, 1.75, .3, 4, fill='jars', col='#f4e6cc')
W.box((0, 1.5, -3.03), (1.5, .95, .04), '#4a94a0', 'trim'); W.box((0, 1.5, -3.01), (1.38, .83, .04), '#fff8e6', 'trim')   # poster: one big brush and a smile
W.add([cap((-.5,1.62,-2.98), (.2,1.62,-2.98), .035)], '#f27a6a', 'trim', res=.5); W.box((.36, 1.66, -2.98), (.3, .1, .03), '#f27a6a', 'trim'); [W.box((.25+.055*k, 1.76, -2.975), (.04, .12, .03), '#9adbe4', 'trim') for k in range(5)]; W.add(tube([(.42*math.cos(t), 1.42+.22*math.sin(t), -2.98) for t in np.linspace(math.pi*1.12, math.pi*1.88, 8)], .028), '#e86a78', 'trim', res=.4); W.add([ball((s*.46, 1.36, -2.98), .035) for s in (-1, 1)], '#f8a4b0', 'trim', res=.4)
W.box((1.42, .62, -1.5), (.34, .12, .3), '#e88a78'); W.box((1.42, .74, -1.56), (.3, .14, .16), '#e88a78'); W.box((1.42, .85, -1.56), (.22, .1, .05), '#fffaf0'); W.add([ball((1.33+.06*k, .7, -1.36), .02) for k in range(4)], '#fffaf0', res=.3); W.block(1.42, -1.5, .2)
W.box((1.42, .28, -1.5), (.44, .56, .5), '#5a94ac', 'wood')
W.hanglamp(-.95, 1.72, -1.5, '#4a94a0', .5); W.hanglamp(.95, 1.72, -1.5, '#4a94a0', .5); rug2(W, 0, -.72, 2.6, .55, '#4fa09a', '#fff6e4', '#f0b84a')
W.box((0, .93, -3.0), (1.5, .05, .1), '#d8ac7c', 'trim'); [(W.add([cap((-.62+.155*k, .62, -2.97), (-.62+.155*k, .9, -2.97), .013)], c, res=.32), W.box((-.62+.155*k, .66, -2.952), (.034, .09, .03), '#fffaf0', 'trim')) for k, c in enumerate(('#e8705c','#4a9ac0','#f2b84c','#7cbf8c','#b08ad0','#e8705c','#4a9ac0','#f2b84c','#7cbf8c'))]   # hàng bàn chải treo dưới tranh
W.clock(-1.75, 2.05, -3.03, .15, '#e8705c'); W.picture(1.75, 2.04, -3.03, .5, .32, 'flower')
W.add(lathe([(0,0), (.07,0), (.075,.12), (.065,.14), (0,.14)], (-1.28, .56, -1.62)), '#cfe8f0', res=.42); [W.add([cap((-1.28+.02*(k-1.5), .68, -1.62), (-1.28+.045*(k-1.5), .84+.02*(k%2), -1.63), .01)], c, res=.28) for k, c in enumerate(('#e8705c','#f2b84c','#4a9ac0','#7cbf8c'))]
pt(W, 2.2, -2.45, .15, .24, '#e08a5c'); W.add([cyl((2.1,.05,-1.75), (2.1,.4,-1.75), .03)], '#8aa0b4', res=.3); W.add([cyl((2.1,.4,-1.75), (2.1,.46,-1.75), .16)], '#e8705c', res=.5); W.add([cyl((2.1,.05,-1.75), (2.1,.08,-1.75), .13)], '#8aa0b4', res=.42); W.block(2.1, -1.75, .16)
[W.box((-2.2+.0*k, .18+.24*k, -1.75+.02*k), (.36-.04*k, .23, .32), ('#e2b886','#9cc0d8','#f0d8a8')[k], rot=(0, 8*k, 0)) for k in range(3)]; W.block(-2.2, -1.75, .2)
# sạp hoa, xe đạp, thùng thư, vòi nước đầu phố
for j in range(2):
    W.box((-5.35+.0*j, .2+.24*j, -.98-.28*j), (1.2, .06, .3), '#d8ac7c', 'wood')
    for k in range(4): x, y, z = -5.8+.3*k, .23+.24*j, -.98-.28*j; W.add(cyl((x,y,z), (x,y+.13,z), .07,.09), ('#5a9cb4','#e8e0d0')[(k+j)%2], res=.36); leafy(W, [(x,y+.2,z)], .1, res=.28); bloom(W, [(x+.06*math.cos(a*1.26), y+.26+.03*(a%2), z+.05*math.sin(a*1.26)+.02) for a in range(5)], .034, ('#f27a8a','#ffd85a','#c08ad8','#fff6ec')[(k+j)%4])
[W.box((-5.35+q*.56, .22, -1.12), (.06, .44, .56), '#a87448', 'wood') for q in (-1,1)]; W.block(-5.35, -1.12, .62, .3)
bike(W, 3.45, 0, -.78, .92, '#e8604c', 8); W.block(3.45, -.78, .5, .12)
W.add([cyl((-2.75,0,-.42), (-2.75,.05,-.42), .1), cyl((-2.75,.05,-.42), (-2.75,.36,-.42), .075), ell((-2.75,.38,-.42), .085,.075,.085), cyl((-2.86,.24,-.42), (-2.64,.24,-.42), .04)], '#e8705c', res=.45); W.block(-2.75, -.42, .11)
W.house(4.9, -3.4, w=3.2, d=3, wh=2.9, rh=3.3, axis='x', wall=('brick', '#f4c0a8'), roof=('slate', '#a4b8cc')); W.window(5.6, 1.4, -3.4, .8, .95, glow=True, flowers=True); W.door(4.3, -3.4, .85, 1.8, '#3c80a6'); W.awning(4.9, 2.35, -3.36, 3.0, .5, '#f0b84a', '#fffaf0', .22, 10)
W.house(-5.0, -3.6, w=3.2, d=3, wh=2.7, rh=4.1, wall=('clapboard', '#ffe0c4'), roof=('slate', '#7c9cc0')); W.window(-5.7, 1.35, -3.6, .7, .85, shutters='#458a88', glow=True); W.door(-4.35, -3.6, .85, 1.75, '#c86a5c', arch=True)
W.lamp(-3.15, -.6, 2.1, '#4f7c94'); W.bench(-3.9, -1.55, 1.0, '#5a94b0'); pt(W, -2.85, -1.2, .18, .3, '#4a88a6', fl='#f27a6a'); pt(W, 2.78, -1.3, .18, .3, '#4a88a6', fl='#ffd85a')
def car(x, z):   # small round 1930s car, own design
    B_ = '#5aa8b8'; W.add([box((x,.42,z), .72,.17,.32,.13), box((x+.12,.74,z), .36,.2,.28,.14), ell((x-.5,.44,z), .3,.17,.3)], B_, res=.5); W.add([ell((x+s*.5,.38,z+.27), .27,.17,.12) for s in (-1,1)], '#3f8094', res=.45); W.box((x+.12,.79,z+.285), (.5,.2,.02), '#dff4fa', 'trim'); W.box((x+.12,.79,z+.297), (.04,.2,.02), B_, 'trim')
    for s in (-1, 1): W.add([cyl((x+s*.5,.18,z+.28), (x+s*.5,.18,z+.38), .18)], '#4a5068', res=.5); W.add([cyl((x+s*.5,.18,z+.37), (x+s*.5,.18,z+.395), .09)], '#fff6e4', res=.45)
    W.add([ball((x-.76,.5,z+.16), .055)], '#ffe49a', res=.4); W.box((x,.24,z+.33), (.62,.05,.1), '#dfe8ee', 'trim'); W.block(x, z, .85, .42); W.clear(x-.9, x+.9, z-.45, z+.45)
car(5.1, -1.45); W.tree(6.3, -2.2, 1.1); W.tree(-6.4, -2.2, 1.05); W.fence(-6.3, -2.0, -5.0, -2.0)
_t = W.tree; W.tree = lambda x, z, s=1.0, kind='round', y=None: None if abs(W.x0+x-1.3) < 5 and -31 < z < -5 else _t(x, z, s, kind, y)   # chừa trống phía sau để thấy đền tháp bên kia sông
W.zone('all', 0); W.orchard(n=4); W.forest(); W.mountains('soft')
slim(W, 1.0); os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
