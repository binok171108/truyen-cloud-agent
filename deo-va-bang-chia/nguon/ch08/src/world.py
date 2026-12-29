# Chương 8 · Tiệm Giặt Tám Tay.  a: tiệm giặt mái ngói xanh, máy giặt cửa tròn âm tường, giỏ mây, dây áo (x -12) · b: phòng máy ốp gạch, chỗ dựng giàn ống (x 0) · c: bãi biển, chòi canh, đụn cát, dây phơi (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from worldlib import _sbox
from deco import cushion
from kitchen import tilewall, washstand
from wild import coto, blades
W = World('/home/user/book/ch08', zones=dict(a=-12, b=0, c=12), theme='coast', seed=808, path='tiles', theme_over=dict(waterCol=['#5cb0d0', '#8ccee4', '#4498c0', '#dcf4f6'], density=.62, ground=['#9ccc64','#bcdc7c','#84b858'], leaf=['#3a8f74','#64b074','#94cc6c','#c8e68c'], grass=['#d6ee82','#a4d464','#74b85c','#4c9458']))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, PK, WD, WD2, LI = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#e2b886', '#c49464', '#a98ad6'
def pt(x, z, r=.2, h=.3, col='#4a88a6', fl=None, y=None):
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.65,0), (r,h*.85), (r*1.1,h*.86), (r*1.1,h), (0,h*.92)], (x,y,z), n=14), col, res=1)
    W.add([ell((x+math.cos(a)*r*.5, y+h+r*(.55+.25*(k%2)), z+math.sin(a)*r*.5), r*.70) for k, a in enumerate((.5,2.07,3.64,5.21))], lambda P, n: mix('#3f9454', '#74c052', ss(n[:,1], -.3, .8)), 'foliage', res=.2)
    if fl: dots(W, [(x+math.cos(a)*r*.9, y+h+r*(.95+.40*(k%2)), z+math.sin(a)*r*.75+.05) for k, a in enumerate(np.linspace(0,6.28,9)[:-1])], .042, fl)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def shr_(x, z, s=.4, fl=None):
    y = W.h(W.x0+x, z); W.add([ell((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s) for k in range(3)], lambda P, nn: mix('#3f9454', '#a8dc62', ss(nn[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.24); W.clear(x-s,x+s,z-s*.6,z+s*.6); W.block(x, z, s*.62)
    if fl: q = [W.rs.uniform(.45,.95) for _ in range(8)]; dots(W, [(x+math.cos(math.pi*(k+.5)/8)*q[k]*s, y+(.57+.5*math.sin(math.pi*(k+.5)/8)*q[k])*s, z+.50*s-.16*s*q[k]) for k in range(8)], .046, fl)
def oval(x, y, zw, r, khung=BL, kinh=('#8bcfec','#e4f6fa')):      # ô kính tròn như cửa máy giặt, khung dày có bốn ốc
    W.add([cyl((x,y,zw-.01),(x,y,zw+.02), r, n=28)], lambda P, n: mix(kinh[0], kinh[1], ss((P[:,1]-y)*1.2-(P[:,0]-x)*.8, -r, r)), 'trim', bake=False, res=.7); W.add([ring((x,y,zw+.03), r, .045*r/.36, axis='z', n=18)], khung, res=.6); W.add([ell((x+r*math.cos(a), y+r*math.sin(a), zw+.075), .022,.022,.012) for a in (.785,2.356,3.927,5.498)], CR, res=.35)
    W.mesh([(x-r*.55,y+r*.1,zw+.026),(x-r*.35,y-r*.1,zw+.026),(x+r*.25,y+r*.62,zw+.026),(x+r*.02,y+r*.74,zw+.026)], [(0,1,2,3)], '#ffffff', 'trim', flip_to=(0,0,1), bake=False)
def maygiat(x, z, c, q, w=.80, h=.92):      # máy giặt: thân bo, cửa tròn thấy quần áo xoay, hai nút, ngăn xà phòng
    y = W._floor(x, z); zf = z+.27; W.box((x,y+h/2,z), (w,h,.54), c, 'trim', r=.05); W.box((x,y+h-.10,zf+.004), (w*.88,.12,.012), CR, 'trim'); W.box((x-w*.26,y+h-.10,zf+.014), (w*.26,.07,.014), mx_(c), 'trim'); W.add([cyl((x+w*k,y+h-.10,zf+.01),(x+w*k,y+h-.10,zf+.035), .030, n=12) for k in (.16,.30)], (YE), res=.5)
    r = .25; cy = y+.40; W.add([cyl((x,cy,zf),(x,cy,zf+.012), r, n=26)], '#5a8cac', 'trim', bake=False, res=.7); W.add([ell((x+.12*math.cos(a+q), cy-.05+.09*math.sin(a+q), zf+.02), .10,.075,.022,(0,0,a*40)) for a in (0,1.3,2.6,3.9,5.2)], lambda P, n: np.where((np.sin((P[:,0]-x)*34+(P[:,1]-cy)*26+q) > .2)[:,None], hexrgb((CO,YE,PK,'#8cc45c')[q%4]), hexrgb((CR,'#8cc8d8','#fff2dc',LI)[q%4])), res=.36); W.add([ring((x,cy,zf+.03), r, .036, axis='z', n=18)], CR, res=.55); W.add([ell((x+r+.01,cy,zf+.05), .022,.055,.022)], CO, res=.4)
    W.mesh([(x-.15,cy+.08,zf+.045),(x-.11,cy+.02,zf+.045),(x+.06,cy+.18,zf+.045),(x-.01,cy+.205,zf+.045)], [(0,1,2,3)], '#ffffff', 'trim', flip_to=(0,0,1), bake=False); W.block(x, z, w/2, .30)
def mx_(c): return '#%02x%02x%02x' % tuple(int(255*float(v)) for v in np.clip(np.asarray(mix(c, '#3a4a6a', np.array([.25]))).ravel()[:3], 0, 1))
def aotreo(x, y, z, c, kieu=0, s=1.0):      # áo, quần treo trên dây trong tiệm
    c2 = CR if kieu % 2 else c; soc = lambda P, n: np.where((np.sin(P[:,1]*60) > .2)[:,None], hexrgb(c), hexrgb('#fff6e6')) if kieu % 2 else mix(c, '#ffffff', ss(n[:,1]*.5+n[:,2]*.3, -.2, 1.2)*.35)
    if kieu < 2: W.add([box((x,y-.17*s,z), .11*s,.15*s,.012,.02)]+[box((x+q*.145*s,y-.085*s,z), .060*s,.040*s,.012,.01,(0,0,q*-32)) for q in (-1,1)], soc, res=.5)
    else: W.add([box((x,y-.05*s,z), .10*s,.045*s,.014,.01)]+[box((x+q*.055*s,y-.20*s,z), .045*s,.13*s,.013,.01,(0,0,q*4)) for q in (-1,1)], soc, res=.5)
    W.add([box((x+q*.07*s,y+.005,z+.012), .010,.028,.014,.004) for q in (-1,1)], YE, res=.3)
def gio(x, z, r=.24, h=.26, fill=0, y=None):      # giỏ mây đựng quần áo
    y = W._floor(x, z) if y is None else y; wbasket(W, x, z, r, h, '#d8a868', y=y); cc = (CO,'#8cc8d8',PK,YE,'#8cc45c',LI)
    for k in range(5): a = k*1.256+fill; W.add(ell((x+math.cos(a)*r*.45, y+h+.02+.03*(k%2), z+math.sin(a)*r*.40), r*.46, r*.28, r*.38, (0,a*50,14*(-1)**k)), (lambda c: lambda P, n: mix(c, '#ffffff', ss(n[:,1]+nz3(P,14)*.4, .0, 1.2)*.5))(cc[(k+fill)%6]), res=.27)
    W.block(x, z, r); W.clear(x-r, x+r, z-r, z+r)
def khanxep(x, y, z, cs, w=.28): W.add([box((x,y+.03+.055*i,z), w/2,.024,.10,.018) for i in range(0)] or [ell((x,y+.0,z),.001)], CR, res=.2); [W.box((x,y+.028+.056*i,z), (w,.050,.21), c, r=.02) for i, c in enumerate(cs)]
def hopbot(x, y, z, c, s=1.0): W.box((x,y+.11*s,z), (.15*s,.22*s,.09*s), c, 'trim'); W.add([ell((x+q*.030*s,y+(.12+.02*(k%2))*s,z+.047*s), .024*s,.024*s,.006) for k, q in enumerate((-1,0,1))], CR, res=.35)
# ═════ a · tiệm giặt
W.zone('a'); ZF, F = -.42, .05
W.room(0, ZF, 6.5, 2.55, 2.22, wall=('clapboard', '#fdf0dc'), floor=('floortile', '#fff6e6'), roof=('curvedtile', '#5fa6bc'), rtype='shed', posts='#fffaf0', beam='#4a88a6', side=.50, fy=F, oh=.34, ridge='#3c80a6'); ZB = ZF-2.55
W.box((0,.30,ZB+.03), (6.4,.50,.05), '#bfdfe0', 'wood')
W.sign('Tiệm Giặt', (.15, 2.32, ZF+.42), 1.70, .36, bg='#3f8fa8')
W.add([ell((q*1.12+.15, 2.36+.05*(k%2), ZF+.44), .10-.02*k,.10-.02*k,.03) for q in (-1,1) for k in range(1)], '#e4f6fa', res=.5)
for i, (x, c) in enumerate(((-.62,'#8cc8c4'),(.26,'#f6b8a0'),(1.14,'#8cc4dc'))): maygiat(x, ZB+.36, c, i)
W.box((.26,F+.955,ZB+.36), (2.78,.045,.60), WD, 'wood')
khanxep(-.80, F+.98, ZB+.36, ('#f29eb6','#fff6e6','#8cc8d8')); khanxep(-.42, F+.98, ZB+.36, ('#ffd888','#8cc45c')); [hopbot(.10+.20*k, F+.98, ZB+.36, c) for k, c in enumerate((CO,BL,YE))]; jug(W, .88, F+.98, ZB+.36, 1.2, LI); khanxep(1.28, F+.98, ZB+.36, ('#fff6e6','#f6a278','#fff6e6','#8cc8d8'))
oval(-2.32, 1.42, ZB, .40, CO); oval(2.55, 1.42, ZB, .40, YE); clockL(W, .26, 1.86, ZB+.03, .14, CO)
for x, k, c in ((-1.62,1,CO),(-1.18,0,YE),(-.72,2,'#7ab4ec'),(1.15,1,LI),(1.62,0,PK),(2.05,3,'#8cc45c')): aotreo(x, 2.02, ZB+.62, c, k, .92)
W.add([cap((-3.1,2.04,ZB+.62),(3.1,2.04,ZB+.62), .010)], CR, res=.3)
# quầy nhận đồ bên trái, mặt quầy có chấm bọt
QX, QZ = -2.35, -1.95; W.box((QX,F+.27,QZ), (1.30,.54,.42), '#5aa0b4', 'wood'); W.box((QX,F+.555,QZ), (1.42,.035,.52), CR, 'wood'); W.add([ell((QX+x,F+y,QZ+.213), r,r,.010) for x, y, r in ((-.45,.20,.07),(-.28,.33,.05),(-.05,.18,.055),(.14,.33,.075),(.36,.20,.05),(.48,.36,.045))], '#e4f6fa', res=.45); W.block(QX, QZ, .72, .27)
W.add([lathe([(0,0),(.055,0),(.055,.012),(.02,.03),(0,.03)], (QX+.45,F+.575,QZ+.05), n=14), ell((QX+.45,F+.615,QZ+.05), .045,.035,.045)], YE, res=.7); khanxep(QX-.42, F+.575, QZ, ('#8cc8d8','#fff6e6','#f6a278'), .24); hopbot(QX-.05, F+.575, QZ-.03, PK)
gio(-1.42, -2.18, .22, .26, 0); gio(2.28, -2.32, .25, .28, 2); gio(2.86, -1.98, .20, .24, 4); W.rug(.65, -1.05, 3.0, 1.0, '#8cc4c8', '#fff6e6', '#f0907c', y=F+.010); stool(W, -3.0, -2.55, c=YE)
# ngoài hiên, hai bên
pt(-3.55, -.22, .19, .32, '#4a88a6', YE); pt(3.62, -.30, .19, .32, '#f0a878', PK); W.lamp(-4.35, -1.0, 2.0, '#4f7a8c'); gio(-4.35, -1.62, .24, .26, 1); W.barrel(4.55, -1.7, .24, .5, '#5aa0b4'); W.bench(4.75, -2.5, 1.2, '#f0907c'); washstand(W, -5.15, -2.05, '#5a9cb4')
W.fence(-7.6, -2.6, -5.8, -2.6); shr_(-6.4, -1.5, .44, '#f8c0d0'); shr_(5.75, -1.45, .46, '#fff0b0'); shr_(-4.75, -3.0, .42, '#fff0b0'); shr_(6.2, -2.75, .5, '#f8c0d0')
W.house(-5.6, -5.6, w=3.2, d=2.4, wh=2.1, rh=3.4, axis='x', wall=('plaster', '#fff0d6'), roof=('tiles', '#e88a74')); W.window(-6.4, 1.2, -5.6, .7, .8, shutters='#458a88'); W.door(-5.4, -5.6, .8, 1.7, '#3c80a6'); W.window(-4.5, 1.2, -5.6, .7, .8, shutters='#458a88')
W.house(5.6, -5.9, w=3.0, d=2.4, wh=2.2, rh=3.8, axis='z', wall=('plaster', '#fde0d4'), roof=('tiles', '#5fa4b4')); W.window(5.0, 1.2, -5.9, .6, .8, shutters='#e0895c'); W.window(6.2, 1.2, -5.9, .6, .8, shutters='#e0895c')
W.tree(-7.4, -3.9, 1.05); W.tree(3.9, -4.6, 1.0); W.tree(7.4, -4.0, 1.0); W.tree(-3.6, -4.7, .95)
# ═════ b · phòng máy
W.zone('b'); BW = 7.0
W.room(0, ZF, BW, 2.75, 2.42, wall=('clapboard', '#fdf0dc'), floor=('floortile', '#eaf6f4'), rtype='none', posts='#4a88a6', beam='#fffaf0', side=.42, fy=F); ZC = ZF-2.75
tilewall(W, 0, .62, ZC+.01, BW-.1, 1.14, '#ffffff', '#c4e6e4', .19); W.box((0,1.215,ZC+.04), (BW-.05,.05,.07), CO, 'trim')
W.add([ell((x, 2.55+.05*math.sin(x*3), ZF+.02), .13+.05*abs(math.sin(x*2.3)), .11+.04*abs(math.sin(x*2.3)), .06) for x in np.arange(-3.4, 3.5, .26)], lambda P, n: mix('#b8dcec', '#ffffff', ss(n[:,1]*.7+n[:,2]*.4, -.6, .5)), res=.28, bake=False)      # diềm bọt trên xà

oval(1.55, 1.72, ZC, .32, TE); oval(2.62, 1.72, ZC, .32, CO)
# ống nước chạy trên tường, đồng hồ
W.add([tube([(-3.4,2.22,ZC+.10),(-1.0,2.22,ZC+.10),(.9,2.22,ZC+.10),(3.4,2.22,ZC+.10)], .035), tube([(3.15,2.22,ZC+.10),(3.15,1.5,ZC+.10),(3.15,.9,ZC+.10),(3.0,.75,ZC+.14)], .032)], '#8cc4dc', res=.5); W.add([ring((x,2.22,ZC+.10), .040, .016, axis='x' if 0 else 'z', n=12) for x in (-2.9,-1.9,1.1,2.2)], YE, res=.4)
# kệ xà phòng, thùng, giỏ
W.box((2.10,F+.30,ZC+.24), (1.60,.60,.40), '#8cc8c4', 'wood'); W.box((2.10,F+.615,ZC+.24), (1.70,.035,.46), CR, 'wood'); W.add([ell((1.62+.32*k,F+.30,ZC+.445), .10,.13,.010) for k in range(4)], '#e4f6fa', res=.5); W.block(2.10, ZC+.24, .85, .25)
[hopbot(1.48+.19*k, F+.63, ZC+.24, c) for k, c in enumerate((YE,PK,BL))]; khanxep(2.18, F+.63, ZC+.24, ('#fff6e6','#f0907c','#fff6e6')); jug(W, 2.52, F+.63, ZC+.24, 1.2, YE); W.add([ell((2.74+.06*(k%2),F+.655+.045*(k//2),ZC+.24), .032,.024,.024) for k in range(4)], PK, res=.4)
W.barrel(-3.12, ZC+.35, .22, .50, '#5aa0b4'); gio(3.10, -1.55, .20, .24, 3); W.lamp(4.35, -1.15, 2.0, '#4f7a8c')
W.box((1.05,F+.012,-1.0), (0.01,.004,.01), CR); W.rug(1.75, -1.02, 2.5, .95, '#f6b8a8', '#fff6e6', '#6cb4c0', y=F+.010)
pt(3.95, -.30, .19, .32, '#4a88a6', PK); pt(-3.95, -.30, .19, .32, '#f0a878', YE); W.crate(-4.5, -1.5, .40); W.crate(-4.52, -1.52, .30, y=.40, col='#8cc8d8'); W.barrel(-4.95, -2.2, .24, .5, '#f0a878'); W.bench(5.15, -2.35, 1.2, '#5aa4b8'); shr_(-5.6, -1.6, .46, '#fff0b0'); shr_(5.55, -1.4, .44, '#f8c0d0'); shr_(-4.5, -3.2, .46, '#f8c0d0')
W.house(-2.2, -6.0, w=3.2, d=2.4, wh=2.3, rh=3.9, axis='z', wall=('plaster', '#d8efe4'), roof=('tiles', '#e8a070')); W.house(5.0, -6.0, w=3.0, d=2.4, wh=2.1, rh=3.4, axis='x', wall=('plaster', '#fff0d6'), roof=('tiles', '#5fa4b4')); W.window(4.3, 1.2, -6.0, .6, .7, shutters='#e0895c'); W.window(5.6, 1.2, -6.0, .6, .7, shutters='#e0895c')
W.tree(-5.8, -4.2, 1.05); W.tree(1.6, -4.9, 1.0); W.tree(6.6, -3.9, .85)
# ═════ c · bãi biển
W.zone('c'); W.sea(-4.8, 40); W.water(-3.6, 60, -60, -4.3, y=-.10, shore=1.3)
def dun(x, z, w, h, d, yaw=0):      # đụn cát có vân gió
    W.add(ell((0,-.02,0), w, h, d), lambda P, n: mix(mix('#dcc090', '#fbeecc', ss(n[:,1]*.6+n[:,2]*.2-n[:,0]*.4, -.4, .8)), '#e8cfa0', (np.sin(P[:,1]*46+P[:,0]*4) > .55)*.6), 'terrain' if 0 else 'stone', at=(x, W.h(W.x0+x, z), z), yaw=yaw, res=1.0); W.block(x, z, w*.80, d*.72); W.clear(x-w,x+w,z-d,z+d)
dun(3.75, -1.25, .95, .56, .52, 8); dun(4.75, -2.0, 1.35, .82, .75, -10); dun(-6.0, -3.0, 1.25, .62, .65, 12)
for x, z, s in ((4.35,-1.62,.40),(5.2,-1.6,.42),(3.1,-1.75,.30),(-5.6,-2.35,.42),(-3.4,-3.05,.34),(5.9,-1.0,.36)): coto(W, x, z, s, '#7cb06c', '#dcec9c', 9)
# chòi canh cao, bậc thang, cờ
CX, CZ = -4.35, -3.30; W.add([cap((CX+a*.52,0,CZ+b*.42),(CX+a*.40,1.02,CZ+b*.32), .040) for a in (-1,1) for b in (-1,1)], CR, 'wood', res=.4); W.add([cap((CX-.48,.18,CZ+.42),(CX+.44,.86,CZ+.34), .022), cap((CX+.48,.18,CZ+.42),(CX-.44,.86,CZ+.34), .022)], '#e8d8bc', 'wood', res=.35)
W.box((CX,1.05,CZ), (1.12,.07,.96), WD, 'wood', 'deck'); W.box((CX,1.44,CZ-.36), (.98,.72,.05), '#f0907c', 'architecture', 'clapboard'); [W.box((CX+s*.48,1.44,CZ-.06), (.05,.72,.62), '#f0907c', 'architecture', 'clapboard') for s in (-1,1)]; W.box((CX,1.34,CZ+.40), (1.06,.05,.05), CR, 'trim'); W.box((CX,1.20,CZ+.40), (1.06,.04,.04), CR, 'trim')
W.mesh([(CX-.72,1.80,CZ+.58),(CX+.72,1.80,CZ+.58),(CX+.72,2.20,CZ),(CX-.72,2.20,CZ)], [(0,1,2,3)], '#4f9ab4', 'distant', flip_to=(0,.7,.7), bake=False); W.mesh([(CX-.72,1.80,CZ-.58),(CX+.72,1.80,CZ-.58),(CX+.72,2.20,CZ),(CX-.72,2.20,CZ)], [(0,1,2,3)], '#4f9ab4', 'distant', flip_to=(0,.7,-.7), bake=False); [W.mesh([(CX+s*.66,1.80,CZ+.5),(CX+s*.66,1.80,CZ-.5),(CX+s*.66,2.17,CZ)], [(0,1,2)], CR, 'distant', flip_to=(s,0,0), bake=False) for s in (-1,1)]
lifering(W, CX, 1.55, CZ-.31, .16); W.block(CX, CZ, .60, .50); W.add([cap((CX+.62,1.0,CZ+.42),(CX+.62,2.55,CZ+.42), .018)], CR, res=.4); W.mesh([(CX+.63,2.52,CZ+.42),(CX+.63,2.22,CZ+.42),(CX+1.05,2.37,CZ+.44)], [(0,1,2)], YE, 'distant', flip_to=(0,0,1), bake=False); W.mesh([(CX+.63,2.52,CZ+.415),(CX+.63,2.22,CZ+.415),(CX+1.05,2.37,CZ+.435)], [(0,2,1)], YE, 'distant', flip_to=(0,0,-1), bake=False)
# dù, ghế nằm, khăn tắm
def duu(x, z, y, r, c0, c1, n=10):
    q = lambda t, k, h: (x+r*k*math.sin(t), h, z+r*k*.86*math.cos(t)); W.cyl((x,W._floor(x,z),z), .030, y-.05, CR, prof='trim', res=.35)
    for k in range(n):
        a, b = k*2*math.pi/n, (k+1)*2*math.pi/n; m = (a+b)/2; c = c0 if k % 2 else c1
        W.mesh([(x,y+.10,z), q(a,.55,y-.02), q(b,.55,y-.02), q(a,1,y-.26), q(b,1,y-.26), q(m,1.02,y-.36)], [(0,1,2),(1,3,4,2),(3,5,4)], c, 'distant', flip_to=(0,1,0), bake=False); W.mesh([(x,y+.07,z), q(a,.99,y-.27), q(b,.99,y-.27)], [(0,1,2)], '#fff2dc', 'distant', flip_to=(0,-1,0), bake=False)
    W.ball((x,y+.13,z), .05, YE, res=.4)
duu(6.6, -2.55, 1.85, 1.0, '#f0907c', '#fff6e6'); W.box((6.4,.20,-2.2), (1.2,.05,.46), '#8cc8d8', 'wood'); W.box((5.86,.36,-2.2), (.05,.36,.46), '#8cc8d8', 'wood', rot=(0,0,22)); [W.box((6.4+s*.45,.09,-2.2+q*.18), (.05,.18,.05), CR, 'wood') for s in (-1,1) for q in (-1,1)]; W.block(6.4, -2.2, .62, .26)
duu(-6.3, -2.4, 1.85, 1.0, '#6cb4c8', '#fff6e6'); gio(-5.9, -1.75, .22, .24, 1)
# lâu đài cát, xô xẻng, vỏ ốc, bóng
SX, SZ = -5.1, -1.15; sc = lambda P, n: mix('#d2b07c', '#f8e4b8', ss(n[:,1]*.6+n[:,2]*.3-n[:,0]*.2, -.4, .8)); y0 = 0; W.add([cyl((SX,y0,SZ),(SX,y0+.20,SZ),.26,.23,n=18), cyl((SX-.18,y0,SZ+.08),(SX-.18,y0+.33,SZ+.08),.085,.075,n=14), cyl((SX+.18,y0,SZ+.06),(SX+.18,y0+.33,SZ+.06),.085,.075,n=14), cyl((SX,y0+.2,SZ-.04),(SX,y0+.44,SZ-.04),.10,.085,n=14)], sc, res=.6); W.add([cyl((SX+a,b,SZ+c),(SX+a,b+.12,SZ+c),.10,.0,n=14) for a, b, c in ((-.18,.33,.08),(.18,.33,.06),(0,.44,-.04))], CO, res=.6); W.block(SX, SZ, .30); W.clear(SX-.4,SX+.4,SZ-.4,SZ+.4)
W.add(lathe([(.07,0),(.10,.17),(.085,.17),(0,.03)], (SX+.55,0,SZ+.1), n=14), BL, res=.8); W.add([ell((.35+x,.018,-3.35+z), .06,.03,.05) for x, z in ((0,0),(.9,.2),(1.7,-.2),(-.6,.25))], '#f8d0c8', res=.4)
W.add(ell((5.95,.17,-1.35), .17), lambda P, n: np.array([hexrgb(c) for c in (CO,CR,YE,CR,'#5ab0c8',CR)])[(np.floor((np.arctan2(P[:,2]+1.35, P[:,0]-P[:,0].mean())/6.2832+.5)*6)%6).astype(int)], res=.8)
palm(W, -6.9, -3.4, 1.05); palm(W, 7.9, -3.0, 1.1); palm(W, 5.6, -3.35, .85)
sailship(W, 5.4, -19, -.1, 1.1, '#c87c50', '#fff6e2', 12); fishboat(W, -1.2, -13, -.12, 2.8, '#4a9c94', '#ffc84a', 14); buoy(W, 1.9, -7.4, -.15, .9); buoy(W, 3.4, -9.4, -.15, .8, YE); W.rock(3.0, -5.6, .34); W.rock(-2.2, -5.2, .26)
W.add([ell((x, W.h(W.x0+x, -4.95+.12*math.sin(x*1.7))*0-.075, -4.95+.12*math.sin(x*1.7)), .42,.018,.07) for x in np.arange(-3.0, 9, .72)], '#ffffff', res=.35)      # viền sóng
W.bunting((-6.3,1.7,-2.4) if 0 else (-3.75,1.95,-2.7), (-3.2,1.75,-2.9), 3, .05)
W.zone('all', 0); forest_dry(W, .62, kinds=('round',)); W.mountains('soft')
globals().get('report') and os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
