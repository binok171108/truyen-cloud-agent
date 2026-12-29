# Chương 7 · Nhật ký Trại Sinh Tồn.  a: trại lều cũ dưới chân núi, đài quan sát gỗ, cờ trại, hang bác gấu (x -12) · b: bãi phơi bên suối, dây phơi, giá lịch gỗ, cây sồi (x 0) · c: đồi cỏ cao, thung lũng bên dưới, đá tròn, ống nhòm (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from deco import archbridge, logs, stonelamp
from wild import coto, khuc
def dat(x, z, y):      # khu c: sau lưng lều là sườn đồi đổ xuống thung lũng
    k = float(ss(x, 4.8, 8.2)*(1-ss(x, 18.5, 23))); return y-k*(float(ss(-z, 3.9, 8.5))*3.1+float(ss(-z, 8.5, 20))*1.6)
W = World('/home/user/book/ch07', zones=dict(a=-12, b=0, c=12), theme='alpine', seed=707, path='dirt', ground=dat, theme_over=dict(ground=['#92c85c','#b4da74','#78b050'], leaf=['#2f8270','#56a474','#8cc46c','#bcdc8c'], grass=['#d0ea78','#9cd460','#6cb858','#46985a'], flowers=dict(daisy=1.4, butter=1.2, blue=1.0, pink=.8)))
track(W); small(W, 1.0)
KEM, SAN, VANG, HONG, LAM, NGOC, GO, GODAM = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886', '#a8785c'
da = lambda P, n: mix('#a4b0bc', '#f3ece0', ss(n[:,1]*.7+n[:,2]*.35+nz3(P, 5)*.3, -.5, .8))
def tang(x, z, r, sy=.62, c=None, yaw=0):      # tảng đá tròn nhẹ
    y = W.h(W.x0+x, z); W.add([ell((0,r*sy*.62,0), r,r*sy,r*.82,(0,0,6)), ell((r*.55,r*.26,r*.25), r*.42,r*.32,r*.36)], c or da, 'stone', at=(x,y,z), yaw=yaw, res=.55); W.block(x, z, r*.95); W.clear(x-r, x+r, z-r*.8, z+r*.8)
def khucgo(x, z, L=.9, r=.13, yaw=0, col='#c49464'):      # khúc gỗ nằm làm ghế
    y = W.h(W.x0+x, z); a = math.radians(yaw); W.add([cyl((-L/2,r,0),(L/2,r,0), r, n=14)], lambda P, n: mix('#8e6656', col, ss(n[:,1]+nz3(P*np.array([1,6,6]),4)*.3, -.5, .6)), 'wood', at=(x,y,z), yaw=yaw, res=.7); W.add([cyl((s*(L/2),r,0),(s*(L/2+.012),r,0), r*.86, n=14) for s in (-1,1)], '#f0d4a4', 'wood', at=(x,y,z), yaw=yaw, res=.7); W.block(x, z, L/2, r+.02, yaw=yaw); W.clear(x-L/2, x+L/2, z-.2, z+.2)
def cotco(x, z, h, cols):      # cột cờ trại
    W.cyl((x,W._floor(x,z),z), .035, h, KEM, prof='trim', res=.4); W.ball((x,h+.05,z), .06, VANG, res=.4); y = h-.08
    for i, c in enumerate(cols): W.mesh([(x+.03,y-.30*i,z),(x+.03,y-.26-.30*i,z),(x+.62,y-.13-.30*i,z+.05)], [(0,1,2),(2,1,0)], c, 'distant', bake=False)
    W.block(x, z, .08)
def hoada(pts, r, c): dots(W, [(x, W.h(W.x0+x, z)+.10, z) for x, z in pts], r, c)
# ═════ a · trại lều cũ
W.zone('a')
W.add(cyl((.35,.0,-1.5),(.35,.022,-1.5), 1.62, n=36), '#efdcb8', 'stone', 'dirt', res=1); W.clear(-1.6, 2.3, -3.1, .0); W.clear(-3.0, -1.4, -1.55, .0); W.clear(2.2, 4.4, -1.6, .0)      # nền đất nện dưới lều
W.block(-1.42, -1.75, .16); W.block(2.12, -1.75, .16); W.block(.35, -2.42, 1.0, .26); W.block(-1.02, -1.16, .10)      # mép vải lều (đồ vật leu)
# thảm và gối trong lều
W.rug(.35, -1.60, 1.7, .95, '#8cc4c0', '#fff6e2', '#f0a08c', y=.026)
# đài quan sát gỗ
TX, TZ = -4.35, -3.9
for sx in (-1,1):
    for sz in (-1,1): W.add([cap((TX+sx*.78,0,TZ+sz*.62), (TX+sx*.56,2.15,TZ+sz*.46), .055, .048)], GODAM, 'wood', res=.5)
for sz in (1,): W.add([cap((TX-.74,.35,TZ+sz*.60),(TX+.60,1.85,TZ+sz*.50), .032), cap((TX+.74,.35,TZ+sz*.60),(TX-.60,1.85,TZ+sz*.50), .032)], '#c49464', 'wood', res=.4)
W.box((TX,2.18,TZ), (1.55,.09,1.30), GO, 'wood', 'deck'); W.fence_ = None
W.add([box((TX+x,2.46,TZ+.60), .022,.26,.022,.005) for x in np.linspace(-.70,.70,8)]+[box((TX,2.72,TZ+.60), .76,.028,.032,.008), box((TX-.72,2.72,TZ), .03,.028,.60,.008), box((TX+.72,2.72,TZ), .03,.028,.60,.008)], '#c49464', 'wood', res=.4)
for s in (-1,1): W.cyl((TX+s*.68,2.2,TZ+.52), .036, 1.05, GODAM, prof='wood', res=.4); W.cyl((TX+s*.68,2.2,TZ-.52), .036, 1.05, GODAM, prof='wood', res=.4)
W.mesh([(TX-.98,3.22,TZ+.82),(TX+.98,3.22,TZ+.82),(TX+.98,3.22,TZ-.82),(TX-.98,3.22,TZ-.82),(TX,3.92,TZ)], [(0,1,4),(1,2,4),(2,3,4),(3,0,4)], '#e88a74', 'roof', 'shingle', flip_to=(0,1,0)); W.ball((TX,3.98,TZ), .07, VANG, res=.4)
W.add([box((TX+.98,y,TZ+.72+(1.95-y)*.10), .20,.020,.028,.006) for y in np.linspace(.22,2.0,8)]+[cap((TX+.98+s*.19,0,TZ+.92),(TX+.98+s*.19,2.35,TZ+.68), .024) for s in (-1,1)], '#e2b886', 'wood', res=.4); W.block(TX, TZ, .95, .75); W.block(TX+.98, TZ+.8, .28, .16); W.clear(TX-1.1, TX+1.4, TZ-.8, TZ+1.0)
W.sign('Trại Sinh Tồn', (-2.62,1.22,-2.55), 1.30, .30, bg=LAM, post=True); W.block(-2.62, -2.55, .62, .08)
cotco(-1.75, -3.35, 2.75, (SAN, VANG, '#8cc4c0'))
W.bunting((-3.5,2.35,-3.4), (-1.78,2.45,-3.35), 9, .22); W.bunting((-1.72,2.45,-3.35), (3.1,2.35,-3.9), 17, .34)
# hang bác gấu: gò đá tròn phủ cỏ, cửa vòm ấm, thảm chùi chân, đèn
GX, GZ = 4.75, -3.25
W.add([ell((GX,.45,GZ-.55), 1.75,1.42,1.15), ell((GX-1.25,.25,GZ-.35), .75,.72,.72), ell((GX+1.35,.25,GZ-.45), .85,.85,.75)], lambda P, n: mix(da(P, n), mix('#6cb05c','#b0dc70', ss(n[:,1], .3, .95)), ss(n[:,1]+nz3(P, 3)*.35, .42, .66)), 'stone', res=.8)
W.add([extr([(math.cos(a)*.62, max(0,math.sin(a))*1.02) for a in np.linspace(0, math.pi, 17)], .05, (GX,.0,GZ+.62))], '#6e5a78', 'prop', res=.6); W.add([extr([(math.cos(a)*.50, max(0,math.sin(a))*.86) for a in np.linspace(0, math.pi, 17)], .05, (GX,.0,GZ+.645))], '#f6c884', 'glow', res=.6, bake=False)
W.add([ell((GX+.66*math.cos(a),.02+1.08*math.sin(a),GZ+.62), .13,.11,.12,(0,0,math.degrees(a))) for a in np.linspace(.08, math.pi-.08, 11)], da, 'stone', res=.36)
W.box((GX,.016,GZ+1.02), (.92,.022,.42), '#f0a08c', 'prop'); W.cyl((GX+1.02,.0,GZ+.98), .030, .62, GODAM, prof='wood', res=.4); W.box((GX+1.02,.70,GZ+.98), (.30,.20,.20), LAM, 'wood'); W.add(ell((GX+1.02,.80,GZ+.98), .15,.06,.10), LAM, res=.4); W.block(GX, GZ-.35, 1.9, .95); W.block(GX+1.02, GZ+.98, .16); W.clear(GX-2.0, GX+2.2, GZ-1.4, GZ+1.3)
# đồ trại: ba lô, thùng, bếp xếp chưa nhóm, ghế khúc gỗ, thuyền mộc
khucgo(-3.35, -1.20, .95, .13, 8); W.crate(-2.75, -1.95, .36); W.crate(-3.05, -1.98, .30); W.sack(2.95, -2.35, .24, '#f2dcae'); W.barrel(3.72, -2.30, .20, .48, '#c49b6c')
W.add([ell((3.30+.0,.27,-2.02), .19,.26,.14), ell((3.30,.20,-1.87), .13,.12,.06)], lambda P, n: mix('#e06c58', '#f8a088', ss(n[:,1]*.5+n[:,2]*.6, -.4, .8)), res=.5); W.add([cap((3.14,.52,-2.02),(3.46,.52,-2.02), .055)], '#8cc4c0', res=.42); W.block(3.30, -1.98, .2)
W.lamp(-3.55, -2.45, 1.9, '#4f7a8c'); tang(2.35, -3.05, .34); tang(-5.75, -1.55, .36); coto(W, -2.05, -2.55, .42); coto(W, 2.62, -2.75, .40); hoada([(-4.6,-1.7),(-4.4,-1.9),(-4.75,-2.0),(-2.2,-1.9),(-2.35,-2.05)], .055, '#fff6ec'); hoada([(3.9,-1.55),(4.05,-1.7),(-3.95,-1.75),(-1.95,-2.2)], .055, HONG)
W.tree(-6.4, -3.4, 1.25, 'pine'); W.tree(-7.2, -5.0, 1.5, 'pine'); W.tree(-2.9, -6.0, 1.45, 'pine'); W.tree(-.6, -5.2, 1.2, 'round'); W.tree(1.6, -6.3, 1.55, 'pine'); W.tree(2.9, -5.4, 1.2, 'pine'); W.tree(7.4, -3.6, 1.3, 'pine'); shr(W, -5.5, -2.6, .44, fl='#fff0b0'); shr(W, 2.0, -4.2, .48, fl='#f8c0d0'); shr(W, -.9, -3.9, .44, fl='#fff0b0')
# ═════ b · bãi phơi bên suối
W.zone('b')
W.clear(-3.2, 3.4, -1.75, -.05)
for x in (-1.98, .46): W.add([cap((x,0,-1.60),(x,1.66,-1.60), .042), cap((x-.18,1.58,-1.60),(x+.18,1.58,-1.60), .028)], '#c49464', 'wood', res=.45); W.block(x, -1.60, .09); W.ball((x,1.70,-1.60), .055, SAN, res=.4)
W.add(tube([(x, 1.585-.030*math.sin(math.pi*(x+1.98)/2.44), -1.585) for x in np.linspace(-1.98,.46,11)], .0085), '#fff2dc', res=.4)
W.add(tube([(-1.98,1.585,-1.60),(-3.0,1.50,-1.85),(-4.1,1.62,-2.15)], .0085), '#fff2dc', res=.4)
W.add([cap((-4.1,0,-2.15),(-4.1,1.70,-2.15), .042)], '#c49464', 'wood', res=.45); W.block(-4.1, -2.15, .09)
def tat(x, y, z, c, c2):      # tất phơi
    W.add([extr([(-.07,0),(.07,0),(.07,-.20),(.17,-.26),(.17,-.33),(.02,-.34),(-.07,-.26)], .02, (x,y,z))], c, 'prop', res=.5); W.box((x,y-.03,z+.004), (.15,.06,.022), c2); W.box((x,y+.02,z+.012), (.024,.07,.024), '#f6c05c')
for i, (c, c2) in enumerate(((SAN,KEM),('#8cc4c0',VANG),(VANG,SAN),('#b49cdc',KEM))): tat(-2.42-.42*i, 1.545-.018*(i%2)+.010*i, -1.70-.105*i, c, c2)
# giá lịch gỗ ba chân
LX, LZ = 1.12, -1.55
W.add([cap((LX-.40,0,LZ+.10),(LX-.13,1.62,LZ-.06), .030), cap((LX+.40,0,LZ+.10),(LX+.13,1.62,LZ-.06), .030), cap((LX,0,LZ-.55),(LX,1.55,LZ-.08), .030)], GODAM, 'wood', res=.5)
W.box((LX,1.02,LZ+.020), (.66,.80,.040), '#8cc4c0', 'wood'); W.box((LX,1.46,LZ+.040), (.74,.085,.080), GO, 'wood'); W.box((LX,.595,LZ+.050), (.72,.05,.10), GO, 'wood'); W.add([ell((LX+s*.20,1.46,LZ+.088), .022,.022,.010) for s in (-1,1)], VANG, res=.4); W.block(LX, LZ-.18, .40, .34)
# suối, cầu, đá
W.water(-6.4, 5.8, -5.4, -4.1, -.14, shore=.9); archbridge(W, 1.9, 4.1, -4.75, w=.8, rise=.55, col='#efe2cc', y=.04); reeds(W, -3.6, -3.55, n=8, h=.55); reeds(W, .4, -3.65, n=7, h=.5); tang(-1.2, -3.35, .30); tang(5.2, -3.1, .38)
# cây sồi to: lá rụng theo tiếng ngáy
OX, OZ = -3.35, -2.95; y0 = W.h(OX, OZ); bk = lambda P, n: mix('#7c6470', '#c09878', ss(n[:,1]*.4+n[:,2]*.6+nz3(P*np.array([1,.25,1]), 8)*.5, -.6, .7))
W.add([cyl((OX,y0-.05,OZ),(OX+.05,y0+1.0,OZ), .25,.19, n=14), cyl((OX+.05,y0+1.0,OZ),(OX+.02,y0+2.1,OZ), .19,.12, n=12), cap((OX,y0+1.5,OZ),(OX+.95,y0+2.25,OZ+.15), .085,.045), cap((OX,y0+1.6,OZ),(OX-.90,y0+2.35,OZ+.10), .085,.045)]+[ell((OX+.29*math.cos(a),y0+.03,OZ+.26*math.sin(a)), .16,.10,.10,(0,-math.degrees(a),0)) for a in (.4,1.6,2.8,4.4)], bk, 'wood', res=.6); W.block(OX, OZ, .28)
W.add([ell((OX+a,y0+b,OZ+c), r,r*.72,r*.86) for a, b, c, r in ((0,2.95,0,.86),(.95,2.55,.18,.66),(-.92,2.62,.12,.68),(.42,3.35,-.1,.62),(-.45,3.32,-.05,.60),(.30,2.45,.45,.50))], lambda P, n: mix('#3f9470', '#c0dc78', ss(n[:,1]+nz3(P, 4)*.6, -.6, .95)), 'foliage', res=.55)
# ghế gỗ, bàn nhỏ, giỏ đồ, chỗ ngồi
khucgo(3.35, -1.95, 1.0, .14, -8); wbasket(W, -2.72, -2.25, .20, .24, '#d8a868', fill='#8cc4c0'); W.block(-2.72, -2.25, .22); khucgo(-4.75, -1.45, .8, .13, 6); W.lamp(2.25, -2.75, 1.95, '#4f7a8c'); W.fence(3.9, -2.9, 6.3, -2.6, 'log'); coto(W, 1.9, -2.55, .42); coto(W, -1.0, -2.75, .36); hoada([(-.6,-2.6),(-.4,-2.75),(1.6,-2.9),(1.75,-3.0),(2.8,-2.4),(-5.3,-1.9)], .055, '#fff6ec'); hoada([(.1,-2.75),(.3,-2.6),(3.0,-2.75),(4.4,-1.7),(4.6,-1.85)], .055, '#f29eb6'); hoada([(-4.2,-1.2),(4.9,-1.5),(2.6,-2.9)], .055, '#ffd85a')
shr(W, 4.9, -2.1, .44, fl='#f8c0d0'); shr(W, -5.8, -2.2, .48, fl='#fff0b0'); W.tree(-6.2, -6.4, 1.4, 'pine'); W.tree(-1.6, -7.0, 1.5, 'pine'); W.tree(.4, -6.4, 1.2, 'round'); W.tree(5.2, -6.6, 1.5, 'pine'); W.tree(6.9, -3.9, 1.2, 'pine'); W.tree(-7.4, -4.2, 1.2, 'round')
# lều bạt nhỏ và thuyền mộc xa bên kia suối
for x, z, c in ((-5.4,-7.4,'#f2b0a0'),(2.9,-7.9,'#8cc4c0')): y = W.h(x, z); W.mesh([(x-.8,y,z+.6),(x+.8,y,z+.6),(x+.8,y,z-.6),(x-.8,y,z-.6),(x,y+1.05,z+.5),(x,y+1.05,z-.5)], [(0,4,5,3),(1,2,5,4),(0,1,4)], c, 'distant', bake=False); W.mesh([(x-.28,y+.02,z+.62),(x+.28,y+.02,z+.62),(x,y+.78,z+.56)], [(0,1,2)], '#7a6480', 'distant', bake=False, flip_to=(0,0,1))
# ═════ c · đồi cỏ cao
W.zone('c')
W.add(cyl((.15,.0,-1.25),(.15,.018,-1.25), 2.35, n=36), '#efdcb8', 'stone', 'dirt', res=1); W.clear(-2.4, 2.6, -2.7, .0)
W.rug(.25, -.98, 3.75, 1.45, '#f0a08c', '#fff6e2', '#8cc4c0', y=.024)
W.block(0, -2.25, 1.7, .12)      # mép vải sau của lều thấp
tang(-3.25, -2.15, .52, .72); tang(3.30, -2.55, .60, .70); tang(4.35, -1.55, .30); tang(-4.7, -1.35, .30)
# ống nhòm trên giá, cột đèn lồng
W.add([cap((-2.60+a*.30,0,-1.62+b*.22),(-2.60,.78,-1.62), .022) for a, b in ((-1,.6),(1,.6),(0,-1))], GODAM, 'wood', res=.4); W.add([cyl((-2.86,.80,-1.56),(-2.32,1.05,-1.70), .065,.085, n=14)], LAM, res=.6); W.add([cyl((-2.35,1.035,-1.692),(-2.29,1.063,-1.707), .100, n=14), cyl((-2.92,.772,-1.544),(-2.85,.805,-1.562), .072, n=12)], VANG, res=.5); W.block(-2.60, -1.62, .30)
cotco(-3.85, -2.75, 2.35, (SAN, VANG))
W.lamp(2.55, -2.10, 1.75, '#4f7a8c')
for x, z, c in ((-1.82,-.02,SAN),(2.46,-.02,VANG),(-.62,-1.72,VANG),(.66,-1.72,SAN)):      # đèn lồng nhỏ đặt đất, soi ấm lều
    W.add([cyl((x,.0,z),(x,.03,z), .075, n=14), cyl((x,.20,z),(x,.225,z), .070, n=14), ring((x,.25,z), .045,.007, axis='z', n=12)], c, res=.5); W.add(cyl((x,.03,z),(x,.20,z), .060, n=14), '#ffdc8c', 'glow', res=.5, bake=False); W.block(x, z, .08)
if 0: pass; W.bunting((-3.8,2.05,-2.75), (2.55,1.95,-2.85), 20, .40)
khucgo(4.75, -2.35, .9, .13, 12); khucgo(-4.45, -2.25, .8, .13, -14); W.fence(-6.8, -3.0, -5.0, -3.4, 'log'); W.fence(4.9, -3.5, 7.0, -3.0, 'log'); coto(W, -2.2, -3.0, .40); coto(W, 1.6, -3.1, .42); coto(W, 5.4, -1.9, .40); hoada([(-1.5,-3.0),(-1.3,-3.15),(.6,-3.1),(.8,-3.0),(-4.0,-1.6),(3.8,-1.9),(5.1,-1.3)], .055, '#fff6ec'); hoada([(-.4,-3.1),(1.2,-3.0),(-3.9,-1.8),(4.9,-1.45),(-5.3,-1.8)], .055, '#f29eb6')
shr(W, -5.9, -2.2, .46, fl='#fff0b0'); shr(W, 6.0, -2.0, .46, fl='#f8c0d0'); W.tree(6.9, -3.9, 1.35, 'pine'); W.tree(-6.9, -4.4, 1.35, 'pine')
# thung lũng xa: nhà nhỏ sáng cửa sổ, sông, cây con con
def nhaxa(x, z, s, c, m):
    y = W.h(W.x0+x, z); W.box((x,y+.45*s,z), (1.5*s,.9*s,1.1*s), c, 'distant', bake=False); W.mesh([(x-.9*s,y+.88*s,z+.7*s),(x+.9*s,y+.88*s,z+.7*s),(x+.9*s,y+1.55*s,z),(x-.9*s,y+1.55*s,z)], [(0,1,2,3)], m, 'distant', flip_to=(0,.7,.7), bake=False); W.add([box((x+a*s,y+.48*s,z+.56*s), .14*s,.16*s,.02,.01) for a in (-.4,.4)], '#ffe29a', 'glow', bake=False, res=.35)
for x, z, s, c, m in ((-4.2,-12.5,1.0,'#fff0d6','#e88a74'),(-1.2,-14.0,1.1,'#fde0d4','#6aa4b4'),(1.9,-12.8,.95,'#e4f0e4','#e8a070'),(4.6,-14.5,1.1,'#fff0d6','#e88a74'),(-6.8,-15,1.1,'#e4f0e4','#6aa4b4'),(.6,-17,1.2,'#fff0d6','#e8a070')): nhaxa(x, z, s, c, m)
for x, z in ((-5.6,-13.2),(-2.8,-13.4),(.4,-13.6),(3.3,-13.8),(6.3,-13.5),(-.2,-15.8),(2.8,-16)): W.add([ell((x,W.h(W.x0+x,z)+.55,z), .5,.6,.45)], lambda P, n: mix('#4c9878', '#a8d080', ss(n[:,1], -.4, .8)), 'distant', bake=False, res=.4)
W.zone('all', 0); forest_dry(W, .62, kinds=('pine','round')); W.mountains('alps')
W.finish(bake='nobake' not in sys.argv)
