# Chương 5 · Đi một ngày đàng, học một sàng khôn.  a: làng đá chân núi đá vôi, xưởng tạc đá, vườn gốm, đường mòn (x -12) · b: hiên nhà nhìn ra biển (x 0) · c: sân đình có gốc si và cờ hội (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch05', zones=dict(a=-12, b=0, c=12), theme='coast', seed=55, path='cobble')
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#a8785c'
DA0, DA1 = '#a4bcd0', '#ffffff'
def nui(x, z, w, h, seed, tris=1500, n=6):      # ngọn núi đá vôi trắng, vách dựng, cây bám trên đỉnh
    r = np.random.default_rng(seed); pr = [ell((0,h*.36,0), w*.46,h*.60,w*.36)]
    for k in range(n): a = r.uniform(-.48,.48); hh = h*(1-abs(a)*.9)*r.uniform(.62,1.0); pr.append(ell((a*w,hh*.42,r.uniform(-.02,.26)*w), w*r.uniform(.13,.21),hh*.60,w*r.uniform(.13,.2)))
    def c(P, nn):
        s = nz3(P*np.array([2.6,.45,2.6]), 1, seed); g = ss(nn[:,1]+nz3(P, 2.2, seed)*.45, .42, .80)
        q = mix(mix(DA0, DA1, ss(s*.9+nn[:,2]*.5+nn[:,0]*-.25, -.35, .65)), '#d8ccb8', ss(nz3(P*np.array([1.4,.3,1.4]), 1, seed+3), .30, .6)*.35)
        return mix(q, mix('#4f9c64', '#a4d870', ss(nn[:,1], .4, .95)), g)
    W.clay([(pr, c)], (x,-.15,z), voxel=.05*w, tris=tris, prof='stone', clay_amp=.035*w)
def tuong(x, y, z, kind, s=1.0, yaw=0):      # tượng đá nhỏ
    st = lambda P, n: mix('#90a4b6', '#f0f2ee', ss(n[:,1]*.6+n[:,2]*.5+nz3(P, 14)*.25, -.5, .8))
    K = dict(tho=[ell((0,.13,0), .12,.13,.11), ball((0,.30,.03), .085), ell((-.035,.43,.01), .026,.085,.022,(0,0,8)), ell((.035,.43,.01), .026,.085,.022,(0,0,-8)), ball((0,.10,-.11), .04), ell((-.05,.03,.09), .035,.03,.05), ell((.05,.03,.09), .035,.03,.05)],
        ca=[ell((0,.22,0), .19,.12,.08), ell((.21,.27,0), .05,.10,.025,(0,0,-25)), ell((.21,.17,0), .05,.08,.025,(0,0,30)), ell((0,.34,0), .09,.05,.02), ell((0,.05,0), .12,.05,.09), ell((0,.12,0), .05,.06,.05)],
        voi=[ell((0,.24,0), .20,.16,.14), ball((-.20,.30,.03), .11), cap((-.29,.27,.05), (-.33,.08,.09), .038,.028), ell((-.16,.31,.12), .07,.09,.02)]+[cap((a*.11,0,b*.07), (a*.11,.18,b*.07), .05) for a in (-1,1) for b in (-1,1)])[kind]
    W.clay([(K, st)], (x,y,z), yaw=yaw, scale=s, voxel=.017, tris=560, prof='stone')
def denda(x, z, s=1.0):      # đèn đá sân đình
    y = W.h(W.x0+x, z); st = lambda P, n: mix('#94a8ba', '#eceee8', ss(n[:,1]*.6+n[:,2]*.5, -.4, .8)); W.add([box((x,y+.05*s,z), .17*s,.05*s,.17*s,.01), cyl((x,y+.08*s,z), (x,y+.52*s,z), .065*s,.055*s, n=10), box((x,y+.55*s,z), .15*s,.035*s,.15*s,.01), box((x,y+.80*s,z), .13*s,.03*s,.13*s,.01), cyl((x,y+.82*s,z), (x,y+.98*s,z), .20*s,.03*s, n=4+4)], st, 'stone', res=.5); W.box((x,y+.68*s,z), (.17*s,.2*s,.17*s), '#ffcf7c', 'glow'); W.block(x, z, .18*s); W.clear(x-.2, x+.2, z-.2, z+.2)
def be(x, z, r=.24, h=.14, col='#e6e8e4'): W.add([cyl((x,0,z), (x,h*.8,z), r, r*.95, n=20), cyl((x,h*.8,z), (x,h,z), r*1.06, r*1.04, n=20)], lambda P, n: mix('#9db0c0', col, ss(n[:,1]+nz3(P, 9)*.3, -.3, .6)), 'stone', res=.6); W.block(x, z, r); W.clear(x-r-.08, x+r+.08, z-r-.08, z+r+.08)
def chum(x, z, s=1.0, c0='#3f78a8', c1='#9cc8dc', y=0, blk=True, vien=CR):      # chum, lọ gốm to
    W.add(lathe(curve([(0,0), (.15*s,0), (.27*s,.20*s), (.25*s,.40*s), (.16*s,.50*s), (.20*s,.55*s), (.15*s,.55*s), (0,.47*s)], 3 if blk else 2), (x,y,z), n=20 if blk else 14), lambda P, n: mix(mix(c0, c1, ss(n[:,0]*-.4+n[:,1]*.5+n[:,2]*.4, -.3, .9)), vien, ((np.abs(P[:,1]-y-.34*s) < .025*s)|(np.abs(P[:,1]-y-.12*s) < .016*s))*.85), 'stone', res=.55); blk and (W.block(x, z, .26*s), W.clear(x-.3*s, x+.3*s, z-.3*s, z+.3*s))
def phong(*a, **k):      # phòng mở, xà ngang trước không đổ vệt bóng lên tường
    k0 = W._keep; W._keep = lambda ob, prof, *b, **q: k0(ob, 'roofo' if prof == 'trim' and max(v.co.x for v in ob.data.vertices)-min(v.co.x for v in ob.data.vertices) > 2.5 else prof, *b, **q)
    W.room(*a, **k); W._keep = k0
# ═════ a · làng đá
W.zone('a')
nui(-6.6, -13.0, 6.4, 7.6, 3, 1700, 7); nui(-.9, -12.6, 5.0, 6.0, 8, 1700, 7); nui(5.4, -13.6, 5.6, 7.0, 14, 1500, 6); nui(10.6, -16.5, 6.0, 5.4, 21, 900, 5); nui(-12.6, -16.5, 6.4, 5.8, 27, 900, 5)
# hang núi và bậc đá lên hang
W.add([ell((-.75,.95,-10.55), .85,1.15,.22)], lambda P, n: mix('#33506c', '#5c84a0', ss(P[:,1], .2, 1.9)), 'stone', res=.6, bake=False)
for k in range(5): W.box((-.75,.07+.12*k,-8.7-.34*k), (1.7-.08*k,.16+.10*k,.42), '#e8e6de', 'stone')
for s in (-1, 1): W.lantern(-.75+s*1.05, 1.15, -9.5, .13); W.add([cap((-.75+s*1.05,0,-9.5), (-.75+s*1.05,1.35,-9.5), .035)], BR, 'wood', res=.4)
# đường mòn nhỏ uốn lên chân núi: những phiến đá trắng
for k in range(13):
    t = k/12; px = .10-.85*t+.34*math.sin(t*6.2); pz = -1.15-7.2*t; W.add([ell((px,.012,pz), .30-.05*(k%2),.030,.19)], lambda P, n: mix('#bcc8cc', '#f6f0e2', ss(n[:,1]+nz3(P, 8)*.4, .2, 1)), 'stone', res=.4); W.clear(px-.34, px+.34, pz-.24, pz+.24)
# xưởng tạc đá mái rơm
XX, XZ = -3.45, -2.75
phong(XX, XZ, w=3.9, d=2.0, h=2.08, wall=('plaster', '#dff0ee'), floor=('paving', '#f0ebe0'), roof=('thatch', '#ffffff'), rtype='shed', posts='#3f8fa8', beam='#c08a64', side=.5, back_window=[(-1.15, 1.25, .8, .75)])
W.sign('Xưởng Đá', (XX, 1.93, XZ+.10), 1.35, .32, bg='#3f8fa8')
W.table(XX+.75, XZ-1.05, 1.5, .6, .52, col='#c89a70'); tuong(XX+.35, .57, XZ-1.0, 'tho', .95, 15); tuong(XX+.85, .57, XZ-1.05, 'ca', .95); W.add([cap((XX+1.18,.60,XZ-.9), (XX+1.36,.62,XZ-.82), .016), box((XX+1.20,.61,XZ-.90), .05,.03,.03)], '#5c7a94', res=.4)
W.wallshelf(XX+.75, 1.42, XZ-1.96, 1.5, 'mix')
W.add([cap((XX-.3+.13*k,1.05,XZ-1.94), (XX-.3+.13*k,1.32-.03*(k%3),XZ-1.94), .014) for k in range(4)], '#c89468', res=.4); W.add([box((XX-.3+.13*k,1.34-.03*(k%3),XZ-1.93), .038 if k%2 else .018,.035,.02) for k in range(4)], '#4f7390', res=.4)
W.clay([([ell((0,.26,0), .34,.30,.27), ell((-.10,.50,.03), .20,.16,.18), ell((.22,.12,.10), .2,.15,.18)], lambda P, n: mix('#8ea2b6', '#f2f2ee', ss(n[:,1]*.7+n[:,2]*.5+nz3(P, 8)*.4, -.4, .8)))], (XX-1.05, .05, XZ-.72), voxel=.03, tris=700, prof='stone', clay_amp=.012); W.block(XX-1.05, XZ-.72, .36); 
W.lantern(XX-1.4, 1.62, XZ+.25, .10, YE); W.lantern(XX+1.4, 1.62, XZ+.25, .10)
# hàng tượng đá trước xưởng
be(XX-.95, -1.95, .26, .20); tuong(XX-.95, .20, -1.95, 'voi', 1.15, 200-180); be(-.72, -2.72, .2, .28); tuong(-.72, .28, -2.72, 'ca', 1.0, 10)
# vườn gốm: lò nung vòm gạch, bàn xoay, giá bình, dãy chum
KX, KZ = 1.35, -4.35
W.add(lathe(curve([(.98,0), (1.0,.45), (.84,.95), (.45,1.28), (.20,1.36), (0,1.36)], 4), (KX,0,KZ), n=30), '#f4a48c', 'stone', 'brick', res=.8)
W.add([cyl((KX,1.25,KZ-.1), (KX,2.35,KZ-.1), .19,.15, n=18), cyl((KX,2.3,KZ-.1), (KX,2.42,KZ-.1), .20,.20, n=18)], '#f4a48c', 'stone', 'brick', res=.6)
W.add([ell((KX,.36,KZ+.90), .33,.40,.12)], '#5a4a60', res=.7); W.add([ell((KX+dx,.14+h*.5,KZ+1.02), .07,h,.05) for dx, h in ((-.13,.12),(0,.19),(.13,.13))], lambda P, n: mix('#ffe07a', '#f0703c', ss(P[:,1], .08, .38)), res=.6); W.add(ring((KX,.36,KZ+.93), .36, .055, axis='z', n=20), CR, 'stone', res=.5); W.block(KX, KZ, 1.0); W.clear(KX-1.1, KX+1.1, KZ-1.1, KZ+1.2)
GX_, GZ_ = 3.75, -3.35; W.shelf(GX_, GZ_, 1.9, 1.42, .36, 3, col='#c89a70', fill='none')
PAL = [('#3f78a8','#a8d0e4'), ('#f0e8d8','#fffdf4'), ('#3f8a88','#a4dcc8'), ('#e08a5c','#f8c89c'), ('#f0e8d8','#ffffff')]
for row, yy in enumerate((.10, .55, 1.0)):
    for k in range(5): c0, c1 = PAL[(k+row*2)%5]; chum(GX_-.72+.36*k, GZ_+.02, .50+.10*((k+row)%2), c0, c1, y=yy, blk=False, vien='#3f78a8' if c0 == '#f0e8d8' else CR)
WX, WZ = 2.42, -2.62; W.add([cyl((WX,0,WZ), (WX,.30,WZ), .09), cyl((WX,.30,WZ), (WX,.35,WZ), .27, n=22), cyl((WX,.05,WZ), (WX,.10,WZ), .22, n=20)], '#c89468', 'wood', res=.55); W.add(lathe(curve([(0,0), (.10,0), (.13,.08), (.09,.17), (.11,.20), (.08,.20), (0,.12)], 3), (WX,.35,WZ), n=20), lambda P, n: mix('#b8745c', '#e8a888', ss(n[:,1]*.5+n[:,2]*.5, -.2, .8)), res=.6); W.block(WX, WZ, .27); W.clear(WX-.3, WX+.3, WZ-.3, WZ+.3); stool(W, WX+.55, WZ-.10, '#4a88a6', .28)
chum(5.0, -2.55, 1.15); chum(5.55, -1.95, .9, '#3f8a88', '#a4dcc8'); chum(4.55, -2.15, .62, '#e08a5c', '#f8c89c')
# năm chỗ để năm vật dọc đường (vật là đồ rời trong props)
be(-2.85, -.75, .36, .13); W.mark('cho_rua', -2.85, .13, -.75)
be(-1.60, -.75, .23, .20); W.mark('cho_binh', -1.60, .20, -.75)
W.box((0,.335,-.68), (1.02,.05,.54), '#d8a878', 'wood'); W.add([cap((sx*.44,0,-.68+sz*.20), (sx*.42,.32,-.68+sz*.20), .026) for sx in (-1,1) for sz in (-1,1)]+[cap((-.44,.14,-.68+sz*.20), (.44,.14,-.68+sz*.20), .016) for sz in (-1,1)], '#b08a5c', 'wood', res=.4); W.block(0, -.68, .52, .28); W.clear(-.6, .6, -1.0, -.35); W.mark('bansang', 0, .36, -.68)
W.box((1.50,.20,-.75), (.62,.05,.44), '#4a90b0', 'wood'); W.add([box((1.50+s*.24,.09,-.75), .03,.09,.17,.006) for s in (-1,1)], '#3f7a98', 'wood', res=.4); W.block(1.50, -.75, .32, .23); W.clear(1.1, 1.9, -1.0, -.45); W.mark('cho_ro', 1.50, .225, -.75)
be(2.62, -.78, .22, .22, '#f0e6d6'); W.block(2.62, -.78, .30, .24); W.mark('cho_quat', 2.62, .22, -.78)
W.block(-.93, -.88, .14); W.clear(-1.15, -.7, -1.1, -.6); LX, LZ = 3.62, -.90; W.add(tube([(LX+.30,0,LZ), (LX+.30,.95,LZ), (LX+.24,1.12,LZ), (LX+.10,1.17,LZ), (LX,1.10,LZ)], .026), '#4f7a8c', res=.4); be(LX+.30, LZ, .13, .07); W.mark('cho_den', LX, 1.10, LZ)
pt(W, -4.35, -.85, .2, .3, '#4a88a6', fl='#ffd85a'); pt(W, 4.65, -.95, .2, .3, '#3f8fa8', fl='#f58ab8'); shr(W, -5.4, -1.1, .46, fl='#fff0b0'); shr(W, 5.9, -.9, .44, fl='#f8c0d0'); pt(W, -1.35, -3.15, .17, .26, '#e8a878', fl='#f29eb6')
palm(W, 5.6, -5.4, 1.2); palm(W, -6.9, -4.2, 1.15); bam(W, -6.0, -2.4, .9, 5); W.tree(7.6, -6.6, 1.0); W.tree(-3.6, -7.2, 1.1); W.rock(.95, -7.6, .42, '#f0f0ea'); W.rock(-2.3, -8.2, .5, '#f0f0ea'); W.rock(.55, -3.0, .16, '#f0f0ea')
W.bunting((XX+1.95, 2.05, XZ+.05), (2.62, 2.06, -3.42), n=11, sag=.40); W.add([cap((2.62,0,-3.42), (2.62,2.12,-3.42), .034)], '#4f7a8c', res=.4); W.block(2.62, -3.42, .1)
# ═════ b · hiên nhà nhìn ra biển
W.zone('b'); W.water(1.2, 8.4, -26, -9.5, y=-.16)
HX, HZ = -.35, -.95
phong(HX, HZ, w=5.3, d=2.35, h=2.16, wall=('plaster', '#fff2cc'), floor=('floortile', '#d8ecec'), roof=('curvedtile', '#ec9478'), rtype='shed', posts='#3f8fa8', beam=CR, side=False, oh=.34, fy=.10)
ZB = HZ-2.35
W.door(HX+.35, ZB, 1.0, 1.85, '#3c80a6', y=.10); W.window(HX-1.62, 1.18, ZB, .95, .95, shutters='#458a88', glow=True); W.window(HX+1.98, 1.18, ZB, .85, .95, shutters='#458a88', glow=True)
W.flowerbox(HX-1.62, .64, ZB+.10, 1.1); W.picture(HX-.45, 1.40, ZB+.04, .36, .30, 'sea'); cone_hat(W, HX+1.03, 1.42, ZB+.02, .17)
W.box((HX,.05,HZ+.26), (1.8,.10,.32), '#ece4d4', 'stone'); W.ramps = [[W.x0+HX-.9, W.x0+HX+.9, [[HZ+.42,0.0], [HZ+.10,.10]]]]
W.rug(HX-.1, -1.85, 2.9, 1.15, '#4f9ab0', '#fff2dc', '#f2b45c', y=.105)
# bàn thấp bày sàng và sổ vẽ
W.table(-1.30, -1.62, 1.18, .52, .42, col='#e0b07c', id='banhien')
# chõng tre có gối, chậu cây, xích đèn, dép ở bậc cửa
CX_, CZ_ = 1.62, -2.72; W.box((CX_,.44,CZ_), (1.05,.05,.52), '#dcc07c', 'wood', 'bamboo'); W.add([cap((CX_+sx*.46,.10,CZ_+sz*.2), (CX_+sx*.46,.42,CZ_+sz*.2), .026) for sx in (-1,1) for sz in (-1,1)]+[cap((CX_-.50,.85,CZ_-.24), (CX_+.50,.85,CZ_-.24), .022)]+[cap((CX_-.46+.23*k,.44,CZ_-.24), (CX_-.46+.23*k,.85,CZ_-.24), .015) for k in range(5)], '#c8a45c', 'wood', res=.4); cushion(W, CX_-.28, .46, CZ_, '#e87a64', .19); cushion(W, CX_+.26, .46, CZ_, '#5a9cb4', .19); W.block(CX_, CZ_, .55, .3)
W.table(-2.45, -2.85, .62, .5, .56, col='#c89a70'); vaseL(W, -2.58, .56, -2.85, '#5fa6b8', '#f28aa4', 1.1); jug(W, -2.30, .56, -2.82, .9, '#fffaf0')
hangpot(W, HX-2.0, 1.55, HZ-.10, '#f58ab8'); W.lantern(HX-.95, 1.78, HZ-.05, .11); W.lantern(HX+.95, 1.78, HZ-.05, .11, YE)
for k in range(2): W.add([ell((HX+1.15+.13*k,.03,HZ+.36), .045,.02,.09)], CO, res=.4)
climb(W, line((HX+2.72,.2,HZ+.06), (HX+2.72,2.2,HZ+.08), 7)+line((HX+2.6,2.28,HZ+.42), (HX+.7,2.32,HZ+.44), 7), .16, '#e8488c', n=4, jit=.09)
chum(-3.45, -1.35, 1.25, '#e08a5c', '#f8c89c'); W.add([cyl((-3.45,.60,-1.35), (-3.45,.61,-1.35), .19)], '#7cc4dc', res=.5); pt(W, 2.95, -.85, .2, .3, '#4a88a6', fl='#ffd85a'); pt(W, -2.95, -.72, .17, .26, '#3f8fa8', fl='#f29eb6')
shr(W, 4.4, -1.2, .5, fl='#f8c0d0'); shr(W, -4.9, -1.2, .48, fl='#fff0b0'); palm(W, 4.4, -4.0, 1.25); palm(W, -5.0, -4.6, 1.2); W.tree(-3.6, -6.2, 1.05); W.fence(3.3, -3.0, 5.6, -3.0, 'bamboo'); W.fence(-6.2, -2.6, -4.0, -2.6, 'bamboo')
fishboat(W, 5.2, -13.5, -.12, 2.6, yaw=12); basketboat(W, 3.3, -8.4, 0, .62, tilt=62, yaw=-10)
# ═════ c · sân đình: đình mái cong, gốc si rễ buông, cờ hội
W.zone('c'); GX = 1.05
gia_sach(W, GX, -1.55, wood_=('#b8845c', '#8a5c4c'), kieu='da')
W.paving(-3.6, 4.4, -4.2, -.75, 'paving', '#f4e8d6')
DX, DZ = -2.0, -4.35
W.box((DX,.12,DZ-1.1), (5.0,.24,2.7), '#e8e2d4', 'stone', 'paving'); W.box((DX,.06,DZ+.40), (1.7,.12,.34), '#ddd8cc', 'stone')
for k in range(5): x = DX-2.1+1.05*k; W.cyl((x,.24,DZ), .085, 1.72, '#d8584c', prof='trim'); W.cyl((x,.24,DZ), .13, .09, '#f0ead8', prof='stone')
W.box((DX,2.0,DZ), (4.6,.18,.14), '#3f8f94', 'trim'); W.mesh([(DX-2.2,.24,DZ-1.3),(DX+2.2,.24,DZ-1.3),(DX+2.2,2.1,DZ-1.3),(DX-2.2,2.1,DZ-1.3)], [(0,1,2,3)], '#ffe6bc', 'architecture', 'plaster', flip_to=(0,0,1))
for x in (-1.45, 0, 1.45):
    W.box((DX+x,1.08,DZ-1.26), (.98,1.66,.06), '#4f94a4', 'trim'); W.add([box((DX+x+q*.24,1.32,DZ-1.22), .19,.42,.012,.004) for q in (-1,1)], '#ffe0a0', 'glow', res=.4); W.add([box((DX+x+q*.24,1.32,DZ-1.205), .010,.42,.008,.002) for q in (-1,1)]+[box((DX+x+q*.24,1.32+.21*v,DZ-1.205), .19,.010,.008,.002) for q in (-1,1) for v in (-1,0,1)], '#3a7888', res=.3)
W._roof(DX-2.6, DX+2.6, DZ+.42, DZ-2.3, 2.12, 3.35, 'x', .34, 'curvedtile', '#e07a62', curve_=.85, ridge='#b8504c')
W.sign('Sân Đình', (DX-1.05, 1.78, DZ+.10), 1.15, .30, bg='#b8504c'); W.block(DX, DZ-1.1, 2.55, 1.4)
for k in range(4): W.lantern((DX-1.95,DX+.15,DX+1.05,DX+1.95)[k], 1.66, DZ+.05, .11, ('#f27a6a','#f2b84c')[k%2])
# cây si: tán rộng, rễ buông
SX, SZ = 4.75, -3.5; y0 = W.h(W.x0+SX, SZ); rt = np.random.default_rng(6)
W.add([cap((SX+a*.26,y0-.1,SZ+b*.2), (SX+a*.10,y0+1.5,SZ+b*.06), .22,.15) for a, b in ((-1,.3),(1,.2),(0,1),(.2,-1))]+[cap((SX,y0+1.4,SZ), (SX+dx,y0+2.25,SZ+dz), .15,.07) for dx, dz in ((-1.2,.1),(1.2,0),(0,-.5),(-.5,.5),(.6,.4))]+[cap((SX+a*.35,y0+.02,SZ+b*.3), (SX+a*.95,y0-.05,SZ+b*.6), .10,.04) for a, b in ((-1,.6),(1,.5),(-.2,1.2),(.6,1.2))], lambda P, n: mix('#7c6a74', '#b8a08c', ss(n[:,0]*-.5+n[:,2]*.5+np.sin(P[:,0]*30)*.2, -.3, .8)), 'wood', res=.5)
W.add([cap((SX+u,y0+2.0+rt.uniform(-.1,.2),SZ+v), (SX+u+rt.uniform(-.06,.06),y0+rt.uniform(.55,1.25),SZ+v), .014,.008) for u, v in [(rt.uniform(-1.4,1.4), rt.uniform(.1,.6)) for _ in range(16)]], '#a08a7c', 'wood', res=.3)
for dx, dy, dz, q in ((-1.35,2.15,.1,1.05), (1.35,2.2,0,1.05), (0,2.6,-.2,1.25), (-.5,2.35,.45,.9), (.75,2.35,.45,.9)): W.trees.append((W.x0+SX+dx, y0+dy-.80*q, SZ+dz, q*.92))
W.block(SX, SZ, .5); W.clear(SX-.6, SX+.6, SZ-.5, SZ+.7)
def co(x, z, h=2.3, s=.44, c=('#e8503c','#ffd45c','#4fa468','#5a9cd0','#f2f0e8'), lean=0):      # cờ hội vuông nhiều màu, tua răng
    y = W.h(W.x0+x, z); W.add([cap((x,y,z), (x,y+h,z), .024)], '#c89468', 'wood', res=.4); W.add(ball((x,y+h+.03,z), .04), YE, res=.4); cy = y+h-.10-s*.5
    for k in range(4): q = s*(1-.24*k); wv = lambda u: .03*math.sin(u*7); cx = x+.03+s*.5; V_ = [(cx-q/2,cy-q/2,z+.012*k),(cx+q/2,cy-q/2,z+.012*k+.03),(cx+q/2,cy+q/2,z+.012*k+.03),(cx-q/2,cy+q/2,z+.012*k)]; W.mesh(V_, [(0,1,2,3)], c[k], 'trim', flip_to=(0,0,1), bake=False)
    T = [((cx-s/2+s*(i+.5)/5, cy-s/2), (0,-1)) for i in range(5)]+[((cx-s/2+s*(i+.5)/5, cy+s/2), (0,1)) for i in range(5)]+[((cx+s/2, cy-s/2+s*(i+.5)/5), (1,0)) for i in range(5)]; V_, F_ = [], []; e = s*.1
    for (a, b), (dx, dy) in T: i = len(V_); V_ += [(a-dy*e,b-dx*e,z+.02), (a+dy*e,b+dx*e,z+.02), (a+dx*e*1.5,b+dy*e*1.5,z+.02)]; F_.append((i,i+1,i+2))
    W.mesh(V_, F_, c[4] if c[4] != '#f2f0e8' else c[1], 'trim', flip_to=(0,0,1), bake=False); W.block(x, z, .08)
co(-4.25, -2.2, 2.35); co(2.75, -3.6, 2.5, .48, ('#3f8fb8','#ffd45c','#e8503c','#fff4dc','#3f8fb8')); co(-.05, -3.35, 2.2, .40, ('#4fa468','#fff4dc','#f0863c','#e8503c','#4fa468')); co(3.55, -4.6, 2.7, .48)
bulbline(W, (0,2.0,-3.35), (2.75,2.2,-3.6), 7, .25)
denda(-3.35, -1.75, 1.0); denda(3.75, -1.95, .95); pt(W, 4.6, -1.0, .2, .3, '#4a88a6', fl='#ffd85a'); pt(W, -2.75, -2.9, .18, .28, '#3f8fa8', fl='#f58ab8'); shr(W, -4.9, -1.0, .44, fl='#f8c0d0'); shr(W, 5.7, -1.1, .46, fl='#fff0b0'); chum(.15, -3.75, .9)
nui(1.8, -17.5, 5.4, 6.2, 33, 900, 5); palm(W, -6.6, -4.6, 1.2); W.tree(1.2, -7.0, 1.1); W.tree(-6.0, -7.4, 1.1); bam(W, 7.4, -4.0, .95, 4)
W.zone('all', 0); forest_dry(W, .7, kinds=('round','round','palm')); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
