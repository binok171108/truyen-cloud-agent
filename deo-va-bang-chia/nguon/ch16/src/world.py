# Chương 16 · Siêu Đố Chia.  a: trường quay trong nhà kính vòm trên trạm vũ trụ, bên đỏ ngôi sao, bên xanh chiếc lá (x -12) · b: đài ngắm hành tinh vành khuyên (x 0) · c: tiểu hành tinh, hố thiên thạch, cầu vồng sao, bục cúp (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
DAT = dict(ground=['#c8b8e6', '#ddd0f2', '#b0a0d8'], far=['#a898d4', '#c8b8ea'], hill=1.0, density=0, flowers={}, mount=['#8c88cc', '#b0a8e0', '#dccff2'], edge='#e4d8f4', leaf=['#3f8a7a', '#5cb48c', '#94d88c', '#d0f0a0'], grass=['#d8f0a0', '#98d88c', '#5cb48c', '#3f8a7a'])
W = World('/home/user/book/ch16', zones=dict(a=-12, b=0, c=12), theme='lavender', seed=1616, path='paving', theme_over=DAT)
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, PK, DO, XA = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#e8604c', '#4fae7c'
bong = lambda a, b: (lambda P, n: mix(a, b, ss(n[:,1]*.7+n[:,2]*.4, -.6, .95)))
def dia(x, y, z, r, c, h=.02, n=36, prof='stone', c2=None): W.add([cyl((x,y,z), (x,y+h,z), r, n=n)], c, prof, res=1)
def vanh(x, y, z, R, r, c, n=40): W.add(lathe([(R+r*math.cos(a), r*math.sin(a)) for a in np.linspace(0, math.pi, 4)], (x,y,z), n=n), c, 'trim', res=1)
def ho(x, z, r, h=.12, c0='#b4a4dc', c1='#ece2fa', y=None, n=None):      # hố thiên thạch: vành đất nung, lòng tối dịu
    y = W.h(W.x0+x, z) if y is None else y
    W.add(lathe(curve([(r*1.5,-.02),(r*1.22,h*.55),(r*1.02,h),(r*.86,h*.72),(r*.74,.02),(0,.018)],2), (x,y,z), n=n or (20 if z > -3 else 14)), lambda P, n: mix(mix('#6a5c9c', c0, ss(np.hypot(P[:,0]-x-(W.x0 if abs(P[:,0]).mean()>30 else 0), P[:,2]-z), r*.60, r*.86)), c1, ss(n[:,1], .2, .95)*ss(P[:,1]-y, h*.3, h)), res=1); W.clear(x-r*1.4, x+r*1.4, z-r*1.4, z+r*1.4)
def binhcay(x, z, s=1.0, fl='#ffd85a', kieu=0):      # cây trong bình kính của trạm
    y = W.h(W.x0+x, z); W.add(lathe([(.30*s,0),(.34*s,.05*s),(.34*s,.22*s),(.28*s,.26*s),(0,.26*s)], (x,y,z), n=16), bong('#3c80a6','#7cc0d0'), res=1); W.add([ring((x,y+.27*s,z), .29*s, .022*s, 'y', 11), ring((x,y+1.38*s,z), .29*s, .022*s, 'y', 11)]+[cap((x+.29*s*math.cos(a),y+.27*s,z+.29*s*math.sin(a)), (x+.29*s*math.cos(a),y+1.38*s,z+.29*s*math.sin(a)), .010*s) for a in (.6,2.2,3.7,5.3)], CR, 'trim', res=.2); W.add(lathe(curve([(.30*s,0),(.22*s,.13*s),(0,.18*s)],3), (x,y+1.38*s,z), n=12), bong('#7cc0d0','#fffaf0'), res=.8); W.ball((x,y+1.60*s,z), .05*s, YE, res=.35)
    if kieu == 0: W.add(cap((x,y+.26*s,z), (x,y+.66*s,z), .035*s, .025*s), '#96725a', res=.4); W.add([ell((x+a*s,y+b*s,z+c*s), .17*s,.155*s,.16*s) for a, b, c in ((-.07,.78,.04),(.08,.86,-.02),(0,1.02,.02))], lambda P, n: mix('#3f9454', '#a8dc62', ss(n[:,1], -.4, .8)), 'foliage', res=.22)
    else: W.add([ell((x+.07*s*k,y+(.52+.10*(k%2))*s,z), .045*s,.28*s,.03*s,(0,0,-16*k)) for k in (-2,-1,0,1,2)], lambda P, n: mix('#458a6a', '#94d88c', ss(P[:,1]-y, .3*s, .9*s)), 'foliage', res=.22)
    dots(W, [(x+.16*s*math.cos(a), y+(.72+.13*(k%3))*s, z+.15*s*abs(math.sin(a))+.03) for k, a in enumerate((.3,1.2,2.0,2.8,.8,1.6))], .032*s, fl); W.block(x, z, .34*s)
def khach(x, y, z, c, s=1.0, tai=1):      # khán giả thạch vũ trụ tự nghĩ, ngồi yên
    W.add([ell((x,y+.16*s,z), .16*s,.17*s,.14*s)]+([ell((x+q*.07*s,y+.36*s,z), .022*s,.07*s,.02*s,(0,0,-q*18)) for q in (-1,1)] if tai else [ell((x,y+.36*s,z), .02*s,.08*s,.02*s)]), bong(c, '#fff2e4'), res=.3); W.add([ell((x+q*.055*s,y+.21*s,z+.125*s), .040*s,.046*s,.02*s) for q in (-1,1)], '#fffdf6', res=.24); W.add([ell((x+q*.050*s,y+.21*s,z+.143*s), .018*s,.024*s,.01*s) for q in (-1,1)], '#3c3450', res=.22); W.add(ell((x,y+.115*s,z+.136*s), .03*s,.014*s,.01*s), '#c8607c', res=.2)
def saotreo(x, y, z, r, c=YE, day=None): W.add(extr(star(r,r*.48), .03, (x,y,z)), c, 'glow', res=.5); (W.add(cap((x,y+r,z), (x,day,z), .005), CR, res=.2) if day else None)
def tinhcau(x, y, z, r, c0, c1, vk=None): W.add(ell((x,y,z), r, r, r), lambda P, n: mix(c0, c1, ss(np.sin((P[:,1]-y)/r*5+.8*nz3(P/r,1.5)), -.5, .6)*.8+.2*ss(n[:,1], -.3, .9)), 'distant', res=.29, bake=False); (W.add([ring((x,y,z), r*k, r*.05, 'y', 20) for k in (1.45, 1.62)], vk, 'distant', res=.3, bake=False) if vk else None)
def tenlua(x, z, s=1.0, c='#f0826c'):      # tên lửa mập đậu trên đất
    y = W.h(W.x0+x, z); W.add(lathe(curve([(.20*s,.25*s),(.34*s,.60*s),(.33*s,1.05*s),(.17*s,1.50*s)],4), (x,y,z), n=22), bong('#dcd4ee','#fffaf0'), res=1); W.add(lathe(curve([(.19*s,1.46*s),(.10*s,1.70*s),(0,1.86*s)],3), (x,y,z), n=18), c, res=1); W.add([extr([(0,0),(.26*s,-.36*s),(.26*s,-.60*s),(0,-.34*s)], .05*s, (x+.27*s*math.cos(a),y+.70*s,z+.27*s*math.sin(a)), (0,-math.degrees(a),0)) for a in (.35,2.8,4.71,1.57)], c, res=.5); W.add([ring((x,y+1.02*s,z+.33*s), .12*s, .022*s, 'z', 16)], YE, res=.5); W.add(ell((x,y+1.02*s,z+.32*s), .11*s,.11*s,.03*s), '#8ccad8', res=.4); W.block(x, z, .5*s)
def den(x, z, h=1.5, c='#5c6d9c', gl='#ffeaa0'): y = W.h(W.x0+x, z); W.add([cap((x,y,z), (x,y+h,z), .028), cyl((x,y,z), (x,y+.05,z), .11, n=12)], c, res=.4); W.add(extr(star(.15,.075), .06, (x,y+h+.13,z)), gl, 'glow', res=.5); W.block(x, z, .1)

# ═════ a · trường quay
W.zone('a'); ZC, RX, RY, RZ = -1.35, 4.95, 3.55, 2.75
W.paving(-4.9, 4.9, -4.0, -.06, 'floortile', '#efe6fa'); W.add([box((x,.022,-.05), .30,.022,.05,.012) for x in np.arange(-4.6, 4.9, .62)], '#a898d4', 'stone', res=.35)
# thảm hai đội: đỏ có ngôi sao, xanh có chiếc lá
for x, c, c1 in ((-2.15, '#f0826c', '#f8b4a0'), (2.10, '#4fae7c', '#a4dcb4')): dia(x, .014, -.78, 1.22, c1); dia(x, .034, -.78, 1.08, c); vanh(x, .045, -.78, 1.15, .025, CR)
W.add(extr(star(.50,.22), .012, (-2.60,.062,-.95), (-90,0,0)), YE, res=.5); W.add(extr([(.30*math.sin(a)*(1+.30*math.cos(a)), -.56*math.cos(a)) for a in np.linspace(0, 2*math.pi, 21)[:-1]], .012, (2.55,.062,-.98), (-90,0,-34)), '#c4ecb0', res=.5); W.add([cap((2.55-.42*math.sin(math.radians(34))*t0,.078,-.98-.42*math.cos(math.radians(34))*t0), (2.55-.42*math.sin(math.radians(34))*t1,.078,-.98-.42*math.cos(math.radians(34))*t1), .016) for t0, t1 in ((-1.5,.9),)]+[cap((2.55-.02,.078,-.98-.02), (2.55+q*.19-.12,.078,-.98-.24*abs(q)+q*.06), .012) for q in (-1,1)], '#3f9c70', res=.35)
# bục người dẫn
dia(0, 0, -1.78, .62, '#a98ad6', .09, prof='prop'); dia(0, .09, -1.78, .52, '#fff2dc', .05, prof='prop'); W.add([ell((.60*math.cos(a),.05,-1.78+.60*math.sin(a)), .035) for a in np.linspace(.2, 2.94, 9)], YE, 'glow', res=.25); W.deck(-.44, .44, -2.22, -1.36, .14)
# khung vòm kính: sườn trắng, đai ngọc, chân tường có cửa sổ tròn
def S(u, v): return (RX*math.cos(u)*math.cos(v), .55+RY*math.sin(v), ZC-RZ*math.sin(u)*math.cos(v))
U = np.linspace(0, math.pi, 9)
for i, u in enumerate(U): W.add(tube([S(u, v) for v in np.linspace(0, math.pi/2*.93, 7)], .036 if 0 < i < 8 else .055), CR, 'trim', res=.3)
for v, c, r in ((.0,'#fffaf0',.05),(.55,'#8ccad8',.026),(1.02,'#8ccad8',.026)): W.add(tube([S(u, v) for u in np.linspace(0, math.pi, 19)], r), c, 'trim', res=.3)
W.ball(S(math.pi/2, math.pi/2*.97), .13, YE, res=.6)
qs = [S(u, 0) for u in np.linspace(0, math.pi, 25)]
for i in range(24):
    a, b = qs[i], qs[i+1]; W.mesh([(a[0],0,a[2]),(b[0],0,b[2]),(b[0],.55,b[2]),(a[0],.55,a[2])], [(0,1,2,3)], '#e6dcf6' if (i//3) % 2 else '#cfe6ec', 'architecture', 'plaster', flip_to=(-a[0],0,1.5-a[2]))
for i in (4, 7, 10, 13, 16, 19): a, b = qs[i], qs[i+1]; m = [(a[k]+b[k])/2 for k in range(3)]; g = math.degrees(math.atan2(-m[0], ZC+3-m[2])); W.add([extr(circle(.17, 16), .03, (0,0,.03)), ], '#fffaf0', at=(m[0],.29,m[2]), yaw=g, res=.5); W.add([extr(circle(.125, 14), .035, (0,0,.035))], '#7cc0d8', at=(m[0],.29,m[2]), yaw=g, res=.5)
for x in np.arange(-4.6, 4.8, .8): W.block(x, -3.75, .4)
# khán đài hai bên, khách thạch nhiều màu
for s in (-1, 1):
    for k in range(2): W.box((s*3.62,.12+.20*k,-2.10-.42*k), (1.35,.24+.0*k,.42), ('#8c80cc','#a89ce0')[k], 'wood'); 
    for i, (dx, k, c) in enumerate(((-.42,0,'#f6a8bc'),(.05,0,'#8ccad0'),(.48,0,'#ffd070'),(-.20,1,'#a4d88c'),(.30,1,'#c4a4ec'))): khach(s*3.62+dx, .24+.20*k, -2.05-.42*k, c, .92, (i+s) % 2)
    W.block(s*3.62, -2.3, .72, .45); binhcay(s*4.42, -1.15, .92, '#ffd85a' if s < 0 else '#f8c0d0', 0 if s < 0 else 1)
    W.add([cyl((s*2.35,2.62,-1.0+-1.2), (s*2.18,2.42,-2.05), .08,.14, n=14)], '#5c6d9c', res=.5); W.add(ell((s*2.17,2.40,-2.04), .125,.05,.125,(0,0,s*30)), '#ffeaa0', 'glow', res=.4)
W.add([cap((-2.35,2.68,-2.2), (2.35,2.68,-2.2), .025)], '#8c80cc', res=.4)
for x, y, c in ((-1.75,2.36,YE),(-2.95,2.30,PK),(1.75,2.36,YE),(2.95,2.30,'#8ccad0')): saotreo(x, y, -2.2, .12, c, 2.68 if abs(x) < 2.3 else None)
W.sign('Siêu Đố Chia', (0,2.98,-2.18), 2.3, .44, bg='#4a68a8', fg='#fffaf0', edge='#ffc84a')
W.add([cap((s*.8,2.68,-2.2), (s*.8,2.80,-2.2), .02) for s in (-1,1)], CR, res=.3)

# ═════ b · đài ngắm hành tinh vành khuyên (hành tinh là đồ rời, đặt trong props)
W.zone('b')
dia(.0, -.02, -.95, 0.01, CR); W.paving(-4.2, 4.2, -2.0, -.06, 'floortile', '#f2e4f2'); W.add([box((x,.022,-.05), .30,.022,.05,.012) for x in np.arange(-3.9, 4.2, .62)], '#a898d4', 'stone', res=.35)
dia(.1, .014, -.98, 1.02, '#ffe2b0'); dia(.1, .030, -.98, .80, '#fff2dc'); W.add(extr(star(.62,.28), .012, (.1,.055,-.98), (-90,0,0)), '#f6b46c', res=.5)
for s in (-1, 1):      # lan can thấp hai bên, chừa giữa cho hành tinh
    P_ = [(s*(1.9+.45*k), -1.98+.03*k) for k in range(6)]; W.add([cap((x,0,z), (x,.42,z), .022) for x, z in P_]+[cap((P_[0][0],.42,P_[0][1]), (P_[-1][0],.42,P_[-1][1]), .028), cap((P_[0][0],.22,P_[0][1]), (P_[-1][0],.22,P_[-1][1]), .016)], CR, 'trim', res=.35); dots(W, [(x,.47,z) for x, z in P_], .045, YE, 'glow'); W.block(s*3.0, -1.92, 1.2, .07)
W.block(0, -3.4, 1.4)
for x, z, r in ((-3.0,-3.3,.55),(3.2,-3.5,.7),(5.3,-2.6,.5),(-5.4,-2.7,.6),(-1.3,-5.6,.9),(1.9,-6.2,.7),(5.0,-5.4,.8),(-4.6,-6.0,.9)): ho(x, z, r, .12+r*.06)
def kinh(x, z, s=1.0): W.add([cap((x,.80*s,z), (x+a*s,0,z+b*s), .022*s) for a, b in ((-.26,.12),(.26,.12),(0,-.28))], '#8e6656', res=.35); W.add([cyl((x+.20*s,.72*s,z+.10*s), (x-.12*s,.98*s,z-.06*s), .07*s,.09*s, n=14), cyl((x-.12*s,.98*s,z-.06*s), (x-.34*s,1.16*s,z-.17*s), .10*s,.12*s, n=14)], bong(BL, '#8ccad8'), res=.6); W.add([ring((x-.12*s,.98*s,z-.06*s), .10*s, .02*s, 'x', 14)], YE, res=.4); W.block(x, z, .32*s)
kinh(3.75, -1.25); binhcay(-4.05, -1.35, 1.0, '#f8c0d0', 1); binhcay(4.75, -1.5, 1.05, '#ffd85a', 0); den(-4.85, -.75); den(4.55, -.66, 1.35); tenlua(-5.9, -1.9, 1.15, '#f0826c')
for x, z, r in ((-6.4,-3.6,.5),(6.3,-1.4,.36),(5.9,-3.8,.55),(-2.1,-4.4,.4),(3.9,-4.7,.42)): W.rock(x, z, r, '#e4d8f4', .8)
for x, y, z, r in ((-3.7,2.9,-5.4,.30),(3.9,3.0,-5.8,.36),(-5.2,1.7,-5.2,.22),(5.6,1.9,-6.0,.26),(-1.9,3.9,-7,.24),(2.3,4.1,-7.2,.28)): W.add([ell((x,y,z), r, r*.72, r*.85), ell((x+r*.5,y+r*.2,z+.05), r*.55,r*.45,r*.5)], bong('#8c80c0','#dccff2'), res=.4)

# ═════ c · tiểu hành tinh: hố của Bé Dư, cầu vồng sao, bục cúp
W.zone('c')
HX, HZ = 1.35, -1.20; ho(HX, HZ, .40, .17, '#b09cdc', '#f4eafc', 0); W.block(HX, HZ, .56)
W.add([ell((HX+.62*math.cos(a),.03,HZ+.60*math.sin(a)), .06+.02*(k%2),.045,.055) for k, a in enumerate((.3,1.0,2.2,2.9,3.8,5.5))], bong('#a898d4','#ece2fa'), res=.3)
for k, c in enumerate(('#f2938a','#f8bc74','#ffe08a','#a4dca0','#8ccce4','#b4a4e8')):      # cầu vồng sao
    R = 3.55-.17*k; W.add(tube([(-.2+R*math.cos(a), .0+R*.92*math.sin(a), -4.3) for a in np.linspace(0, math.pi, 19)], .088), bong(c, '#fff8ec'), 'distant', res=.3, bake=False)
dots(W, [(-.2+3.75*math.cos(a), 3.75*.92*math.sin(a), -4.2) for a in np.linspace(.25, 2.9, 12)], .07, '#fff2b0', 'glow')
for s in (-1, 1): W.add([ell((-.2+s*3.1+dx,.16+dy,-4.1), r,r*.72,r*.8) for dx, dy, r in ((-.42,0,.36),(0,.14,.46),(.44,0,.36))], bong('#d4c8f0','#fffaf4'), res=.4)
PX, PZ_ = -.50, -1.02; dia(PX, 0, PZ_, .42, '#4a88a6', .12, prof='prop'); dia(PX, .12, PZ_, .34, '#fff2dc', .12, prof='prop'); dia(PX, .24, PZ_, .27, '#ffc84a', .05, prof='prop'); W.add(extr(star(.075,.035), .02, (PX,.18,PZ_+.345)), CO, res=.5); W.block(PX, PZ_, .43); W.mark('buc', PX, .29, PZ_)
for x, z, r in ((-3.2,-2.7,.45),(3.6,-2.6,.6),(-5.0,-2.0,.5),(5.6,-3.4,.7),(-1.4,-2.9,.34),(.9,-3.0,.30),(-5.8,-5.0,.9),(4.0,-6.0,.8),(1.6,-6.8,.9)): ho(x, z, r, .12+r*.07)
for x, z, r in ((-4.2,-3.4,.55),(4.7,-1.9,.38),(6.4,-2.0,.5),(-6.6,-3.2,.6),(2.9,-3.5,.34),(-6.0,-1.2,.32)): W.rock(x, z, r, '#ecdff6', .8)
tenlua(5.3, -2.3, 1.05, '#4a9ab0'); binhcay(-4.65, -1.35, .95, '#ffd85a', 0); binhcay(4.15, -1.35, .9, '#f8c0d0', 1); den(-3.85, -.95+-.6, 1.25); den(3.55, -1.95, 1.4)
for x, z, c in ((-2.2,-2.35,'#f0826c'),(2.55,-2.2,'#4fae7c')): W.add(cap((x,0,z), (x,1.25,z), .020), CR, res=.35); W.add(extr([(0,0),(.50,-.16),(0,-.34)], .012, (x+.02,1.24,z)), c, res=.5); W.add(extr(star(.075,.035) if x < 0 else circle(.06,10,.7,1.2), .012, (x+.15,1.07,z+.014)), YE if x < 0 else '#c4ecb0', res=.5); W.block(x, z, .06)
for x, y, z, r in ((-4.6,2.7,-6,.32),(4.6,3.1,-6.4,.38),(-3.0,3.9,-7.5,.26),(2.9,4.3,-7.8,.3)): W.add([ell((x,y,z), r, r*.72, r*.85), ell((x-r*.5,y+r*.2,z+.05), r*.55,r*.45,r*.5)], bong('#9c8cc8','#f0dff0'), res=.4)

# ═════ xa: các hành tinh nhỏ treo trên trời, hố lớn trên đồi
W.zone('all', 0)
for x, y, z, r, a, b, v in ((-26,13,-46,2.6,'#f2a48c','#ffe0b8','#fff2dc'),(-13.5,16,-52,1.7,'#7cc4cc','#d4f0e4',None),(-6.5,10.5,-48,1.2,'#f6b8cc','#fff0ee',None),(7.5,15.5,-50,2.0,'#8cb4e8','#dcecfc','#ffe2b0'),(18,11,-46,1.5,'#ffcf7c','#fff2cc',None),(27,15,-52,2.8,'#b49ce8','#ecdcfa','#a4dcd8')): tinhcau(x, y, z, r, a, b, v)
for x, z, r in ((-19.5,-4.5,.8),(-18,-8.5,1.2),(-9,-9,1.1),(-14.5,-10.5,1.0),(-4,-10,1.2),(6.5,-9.5,1.2),(12,-10.5,1.3),(18.5,-8,1.0),(20,-4.2,.8)): ho(x, z, r, .2+r*.08)
W.mountains('soft', amp=.62)
W.finish(bake='nobake' not in sys.argv)
