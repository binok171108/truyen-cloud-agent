# Chương 16 · Há miệng chờ sung.  a: đồng hoa hướng dương, cây sung sai quả ở thân, chuồng bồ câu (x -12) · b: phòng ngủ của Cốm buổi sáng (x 0) · c: bờ mương có cối nước, Cuốn Sách Cổ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch16', zones=dict(a=-12, b=0, c=12), theme='meadow', seed=161, path='dirt', theme_over=dict(leaf=['#62b08c', '#78ba80', '#a8d088', '#d2eaa8'], ground=['#94bc64', '#acd074', '#84ae5c'], flowers=dict(butter=1.5, pink=.5, daisy=1.0, blue=1.1)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#3f8f94', '#e87a64', '#f2b84c', '#a8785c'
def huongduong(pts, r0=.17, seed=1):      # hoa hướng dương: thân, lá, vành cánh vàng, nhụy nâu, mặt hoa quay ra trước
    r = np.random.default_rng(seed); V1, F1, V2, F2, V3, F3, ST = [], [], [], [], [], [], []
    for x, z, h in pts:
        y0 = W.h(W.x0+x, z); y = y0+h; q = r0*r.uniform(.85,1.2); t = r.uniform(-.35,.35); up = .30; cx, cz = x+.05*t, z+.05; ST.append(cyl((x,y0-.05,z), (x,y,z), .022, .016, n=5))
        ux, uz = math.cos(t), -math.sin(t); n = 11
        def P(a, R, d=0): return (cx+ux*math.cos(a)*R+math.sin(t)*d, y+math.sin(a)*R*(1-up*.12)+up*.1*d, cz+uz*math.cos(a)*R-math.sin(a)*R*up+d)
        for k in range(n):
            a = 2*math.pi*k/n+t; b = len(V1); V1 += [P(a-.24, q*.42), P(a-.20, q*.80, .01), P(a, q*1.08), P(a+.20, q*.80, .01), P(a+.24, q*.42)]; F1.append((b,b+1,b+2,b+3,b+4))
        b = len(V2); V2 += [P(0, 0, .045)]+[P(2*math.pi*k/9, q*.50, .015) for k in range(9)]; F2 += [(b, b+1+k, b+1+(k+1)%9) for k in range(9)]
        for s in (-1, 1): b = len(V3); hh = y0+h*r.uniform(.35,.65); V3 += [(x,hh,z), (x+s*.10,hh+.075,z+.04), (x+s*.21,hh+.01,z+.05), (x+s*.10,hh-.035,z+.05)]; F3.append((b,b+1,b+2,b+3))
    W.mesh(V1, F1, lambda P, n: mix('#fbc656', '#fff0a4', ss(nz3(P, 9), -.4, .6)), 'distant', flip_to=(0,0,1), bake=False); W.mesh(V2, F2, '#9c6650', 'distant', flip_to=(0,0,1), bake=False); W.mesh(V3, F3, lambda P, n: mix('#4a9c50', '#a0d462', ss(nz3(P, 6), -.4, .5)), 'foliage', flip_to=(0,0,1), bake=False); W.add(ST, '#5aa04c', 'foliage', res=.3, bake=False)
def hang(x0, x1, z0, z1, n, h=(.75,1.15), seed=3, avoid=()):      # rải hoa thành luống, chừa chỗ
    r = np.random.default_rng(seed); out = []
    while len(out) < n:
        x, z = r.uniform(x0, x1), r.uniform(z0, z1)
        if any(a <= x <= b and c <= z <= d for a, b, c, d in avoid) or any(abs(x-p[0]) < .27 and abs(z-p[1]) < .3 for p in out): 
            n -= .1; continue
        out.append((x, z, r.uniform(*h)))
    return out
def vitcon(x, y, z, s=1.0, d=1, c='#fffdf6'):      # vịt nhỏ bơi trong mương
    W.add([ell((x,y+.06*s,z), .15*s,.085*s,.10*s), cap((x-d*.11*s,y+.08*s,z), (x-d*.18*s,y+.14*s,z), .045*s, .012*s), ball((x+d*.12*s,y+.20*s,z), .062*s), cap((x+d*.10*s,y+.08*s,z), (x+d*.12*s,y+.18*s,z), .04*s)], c, res=.4); W.add([ell((x+d*.19*s,y+.19*s,z), .04*s,.016*s,.028*s)], '#f29a3c', res=.4); W.add([ball((x+d*.15*s,y+.22*s,z+.05*s), .012*s)], '#3a3444', res=.3)
# ═════ a · đồng hoa hướng dương và cây sung
W.zone('a'); TX, TZ = -.5, -2.0
bark = lambda P, n: mix(mix('#8c6e66', '#d2b094', ss(n[:,0]*-.4+n[:,1]*.3+n[:,2]*.6, -.4, .9)), '#7c6470', ss(np.sin(P[:,1]*9+np.sin(P[:,0]*14)*1.6), .55, 1)*.45)
W.clay([([cap((0,-.05,0), (-.03,.9,0), .33, .27), cap((-.03,.9,0), (.04,1.9,-.05), .27, .23), ell((-.16,.62,.12), .20,.26,.20), ell((.15,1.15,.09), .16,.22,.17), ell((-.12,1.45,.10), .15,.2,.15)]
    +[cap((a*.20,.16,b*.18), (a*.66,-.03,b*.50), .13, .05) for a, b in ((-1,.35),(.95,.75),(-.35,1.25),(.2,1.2),(.7,-.9),(-.8,-.8))]
    +[cap((.02,1.75,-.04), (a,2.55,b), .15, .07) for a, b in ((-1.15,.1),(1.2,-.05),(.15,-.5),(-.45,.35),(.62,.3))]+[cap((-.05,1.32,.06), (-.86,1.92,.16), .11, .06)], bark)], (TX,0,TZ), voxel=.040, tris=2700, prof='wood')
for dx, c, dz, q in ((-1.35,2.78,-.1,.78), (1.4,2.82,-.1,.80), (0,3.15,-.35,1.0), (-.62,2.78,.30,.60), (.70,2.82,.30,.62), (-2.0,2.62,-.2,.52), (2.05,2.66,-.2,.54)): W.trees.append((W.x0+TX+dx, c-2.15*q, TZ+dz, q))      # tán: tâm ở y = c
W.block(TX, TZ, .36); W.clear(TX-.9, TX+.9, TZ-.7, TZ+.8)
r = np.random.default_rng(7); CHIN, UNG, LA, CU = [], [], [], []
def chum(x, y, z, n=8, R=.10, nx=0, nz=1):      # chùm sung mọc ngay ở thân: cuống ngắn, quả đỏ chen quả xanh, đôi lá
    CU.append(cap((x-nx*.10,y+.06,z-nz*.10), (x+nx*.05,y-.01,z+nz*.05), .030, .016))
    for k in range(n):
        a = k*2.4; q = R*math.sqrt((k+.3)/n); p = (x+nx*.07+(math.cos(a)*q if nz else 0)+(0 if nz else nx*r.uniform(0,.03)), y-.05+math.sin(a)*q*1.15, z+nz*(.07+.03*(1-q/R))+(0 if nz else math.cos(a)*q)); (CHIN if k % 4 != 3 else UNG).append(ell(p, .046, .050, .046))
    LA.extend([ell((x+s*.12,y+.10,z+nz*.06), .10,.012,.05,(0,20*s,28*s)) for s in (-1,1)])
for q in ((-.30,1.02,.36,9,.12), (.02,.72,.33,8,.11), (-.05,1.32,.30,10,.13), (.20,1.02,.26,7,.10), (-.30,.55,.36,6,.09), (.16,1.60,.26,8,.11), (-.22,1.70,.28,7,.10), (.12,.46,.36,5,.08)): chum(TX+q[0], q[1], TZ+q[2], *q[3:])
chum(TX+.33, 1.02, TZ+.10, 3, .07); W.mark('chumhai', TX+.37, .95, TZ+.18)
for x, y, z, n in ((TX-.62,1.52,TZ+.16,8), (TX-.90,1.78,TZ+.20,7), (TX+.62,2.02,TZ+.18,7)): chum(x, y, z, n, .10)      # chùm trên cành thấp, ngay trên chỗ Bắp nằm
W.add(CHIN, lambda P, n: mix('#dc4c52', '#ffa680', ss(n[:,1]*.7+n[:,0]*-.4, -.1, .9)), res=.27); W.add(UNG, lambda P, n: mix('#7cb048', '#d4e884', ss(n[:,1], -.3, .9)), res=.27); W.add(CU, '#8c6e5c', 'wood', res=.3); W.add(LA, lambda P, n: mix('#3f9454', '#9cd45c', ss(n[:,1], -.4, .8)), 'foliage', res=.34)
W.clay([(ell((0,.055,0), .24,.085,.17), lambda P, n: mix('#94a9bc', '#dfe4e4', ss(n[:,1]+nz3(P,8)*.4, -.4, .7)))], (TX+.10,0,TZ+.90), voxel=.02, tris=420); W.mark('goc', TX+.10, .137, TZ+.90); W.block(TX+.10, TZ+.90, .22, .15)      # phiến đá hạt rơi xuống
# ổ rơm Bắp nằm
RX, RZ = -1.72, -1.32
W.clay([([ell((0,.03,0), .78,.075,.40), ell((.52,.12,-.04), .28,.17,.34), ell((.62,.22,-.05), .17,.13,.27)], lambda P, n: mix('#d8a84c', '#fbe49a', ss(np.sin(P[:,0]*60+nz3(P,9)*5+P[:,2]*36), -.5, .9)*.7+n[:,1]*.25))], (RX,0,RZ), yaw=0, voxel=.026, tris=1300); W.clear(RX-.9, RX+.95, RZ-.5, RZ+.5)
W.add([cap((RX+r.uniform(-.8,.85),.05+.0*k,RZ+.38+r.uniform(-.04,.10)), (RX+r.uniform(-.8,.85)*.3+(-.5+.11*k),.09,RZ+.42), .008) for k in range(8)], '#f0cc70', res=.2)
# xe rơm, chỗ dựa thang lúc đầu
XX, XZ = 2.75, -2.75
W.box((XX,.50,XZ), (1.5,.08,.86), '#4a90a8', 'wood'); W.box((XX,.66,XZ+.42), (1.5,.24,.05), '#5aa2b8', 'wood'); W.box((XX-.74,.66,XZ), (.05,.24,.86), '#5aa2b8', 'wood')
for s in (-1, 1): W.add([ring((XX+s*.46,.29,XZ+.50), .25, .035, axis='z', n=16)]+[cap((XX+s*.46-math.cos(a)*.24,.29-math.sin(a)*.24,XZ+.50), (XX+s*.46+math.cos(a)*.24,.29+math.sin(a)*.24,XZ+.50), .016) for a in (0,1.05,2.1)], '#b8704c', 'wood', res=.4)
W.clay([([ell((0,.18,0), .70,.30,.38), ell((-.35,.24,.05), .36,.28,.34), ell((.28,.36,0), .38,.26,.32)], lambda P, n: mix('#d8a84c', '#fbe49a', ss(np.sin(P[:,0]*42+nz3(P,7)*6+P[:,1]*30), -.5, .9)*.65+n[:,1]*.3))], (XX,.58,XZ), voxel=.04, tris=900)
W.block(XX, XZ, .78, .52); W.clear(XX-.9, XX+.9, XZ-.6, XZ+.7); W.add([cap((XX+.62,.95,XZ+.30), (XX+.98,1.68,XZ+.34), .016)], BR, 'wood', res=.3); W.add([cap((XX+.98+.05*k,1.66,XZ+.34), (XX+1.04+.06*k,1.92,XZ+.35), .010) for k in (-1,0,1)], '#8c9cb4', res=.3)
# chuồng bồ câu trên cột
CX, CZ = 4.45, -2.9
W.cyl((CX,0,CZ), .075, 1.25, CR, prof='trim'); W.add([cap((CX,.85,CZ), (CX+s*.36,1.22,CZ), .03) for s in (-1,1)], CR, 'trim', res=.4); W.box((CX,1.26,CZ), (1.12,.07,.66), '#e8a078', 'wood'); W.box((CX,1.66,CZ), (.92,.74,.50), '#4a9cae', 'architecture', 'clapboard')
W._roof(CX-.46, CX+.46, CZ+.25, CZ-.25, 2.02, 2.52, 'z', .14, 'shingle', '#ec8468', ridge='#c05c50')
for x, y in ((-.26,1.50), (0,1.50), (.26,1.50), (-.13,1.84), (.13,1.84)): W.add([cyl((CX+x,y,CZ+.245), (CX+x,y,CZ+.262), .078, n=14)], '#35566c', res=.5); W.add([cyl((CX+x,y,CZ+.245), (CX+x,y,CZ+.256), .098, n=14)], CR, res=.4)
W.block(CX, CZ, .12)
def bocau(x, y, z, d=1, s=1.0): W.add([ell((x,y+.075*s,z), .115*s,.072*s,.07*s,(0,0,d*14)), cap((x-d*.09*s,y+.06*s,z), (x-d*.20*s,y+.035*s,z), .034*s,.016*s), ball((x+d*.09*s,y+.155*s,z), .047*s)], lambda P, n: mix('#c4d4e8', '#ffffff', ss(n[:,1]+n[:,2]*.5, -.6, .5)), res=.34); W.add([cap((x+d*.13*s,y+.155*s,z), (x+d*.165*s,y+.145*s,z), .012*s,.004*s)], '#f29a3c', res=.35); W.add([ball((x+d*.105*s,y+.17*s,z+.042*s), .009*s)], '#3a3444', res=.3)
for x, y, z, d in ((CX-.42,1.295,CZ+.27,-1), (CX+.38,1.295,CZ+.27,1), (CX-.06,2.52,CZ+.1,1), (3.72,0,-1.95,-1), (4.15,0,-1.65,1)): bocau(x, y, z, d, 1.15)
# bù nhìn rơm hiền giữa luống hoa
BX, BZ = -3.55, -2.75
W.cyl((BX,0,BZ), .035, 1.3, BR, prof='wood'); W.add([cap((BX-.48,1.0,BZ), (BX+.48,1.0,BZ), .025)], BR, 'wood', res=.4); W.clay([([cap((0,.62,0), (0,.98,0), .19,.14), cap((0,.98,0), (-.38,1.0,0), .10,.085), cap((0,.98,0), (.38,1.0,0), .10,.085)], check('#3f86b0', '#5fa6c8', .11) if 0 else '#3f86b0'), (ball((0,1.24,0), .165), '#f6dcA4'.lower()), ([ell((0,1.36,0), .29,.03,.27), ell((0,1.42,0), .15,.12,.15)], '#e8b04c'), ([ell((s*.41,1.0,0), .07,.045,.05) for s in (-1,1)], '#f6d67c'), (cyl((0,1.355,0),(0,1.395,0),.158), '#e87a64')], (BX,0,BZ), voxel=.022, tris=1500)
W.add([ball((BX+s*.055,1.255,BZ+.155), .017) for s in (-1,1)], '#3a3444', res=.4); W.add(tube([(BX+.06*math.cos(a),1.205+.035*math.sin(a),BZ+.158) for a in np.linspace(math.pi,2*math.pi,6)], .008), '#c0584c', res=.3); W.block(BX, BZ, .2)
# cối xay gió đứng yên ở xa: trời lặng gió
GX_, GZ_ = -4.9, -8.0; W.cyl((GX_,-.1,GZ_), .95, 3.0, '#fff2dc', r2=.62, prof='architecture'); W.add([ell((GX_,2.92,GZ_), .72,.55,.72)], '#4a9cae', 'roof', res=.6); W.door(GX_, GZ_+.93, .6, 1.3, '#3c80a6'); W.window(GX_, 2.05, GZ_+.74, .4, .45)
for k in range(4):
    a = .52+k*math.pi/2; ux, uy = math.cos(a), math.sin(a); W.add([cap((GX_,2.9,GZ_+.9), (GX_+ux*1.75,2.9+uy*1.75,GZ_+.9), .045,.03)], BR, 'wood', res=.35); q = [(GX_+ux*d-uy*w, 2.9+uy*d+ux*w, GZ_+.89) for d, w in ((.45,.03),(1.72,.03),(1.72,.40),(.45,.36))]; W.mesh(q, [(0,1,2,3)], '#fffaf0', 'trim', flip_to=(0,0,1)); W.mesh([(x, y, z-.02) for x, y, z in q], [(0,1,2,3)], '#fffaf0', 'trim', flip_to=(0,0,-1))
W.ball((GX_,2.9,GZ_+.93), .10, CO)
cham_ = ((TX-1.0,TX+1.1,-3.0,-1),(XX-1.0,XX+1.2,-3.5,-1),(CX-.5,CX+.5,-3.4,-1.5),(BX-.45,BX+.45,-3.1,-2.2))
huongduong(hang(-5.6, -2.55, -3.6, -1.75, 34, seed=5, avoid=cham_), .16, 2); huongduong(hang(-5.4, 5.6, -5.6, -3.55, 62, (.85,1.3), seed=8), .19, 3); huongduong(hang(4.95, 6.1, -3.4, -1.3, 9, seed=9), .16, 4)
W.fence(-6.2, -3.72, -1.6, -3.72, 'rail', '#d8b48c'); W.fence(.9, -3.72, 6.0, -3.72, 'rail', '#d8b48c')
for x, z, c in ((-4.75,-1.0,'#4a9cb4'), (-4.05,-1.15,'#f2b84c')):      # thùng ong sơn màu
    W.box((x,.24,z), (.44,.30,.36), c, 'wood'); W.box((x,.46,z), (.44,.13,.36), CR, 'wood'); W.box((x,.555,z), (.52,.05,.44), '#e88a6c', 'wood'); W.box((x,.145,z+.185), (.22,.03,.02), '#4a4458'); [W.box((x+s*.17,.045,z), (.05,.09,.30), BR) for s in (-1,1)]; W.block(x, z, .24, .2)
shr(W, 5.35, -.95, .44, fl='#f8c0d0'); wbasket(W, 3.05, -1.75, .19, .20, '#d8a868', fill='#f2b84c'); W.block(3.05, -1.75, .2); W.rock(1.55, -3.25, .16); W.tree(5.9, -6.2, 1.1)
# ═════ b · phòng ngủ của Cốm
W.zone('b'); ZB = -3.15
W.room(0, -.35, w=5.7, d=2.8, h=2.06, wall=('plaster', '#d6eeea'), floor=('deck', '#fff0dc'), roof=('shingle', '#f0a05c'), rtype='gable', rh=2.68, side=.5, wain='#fffaf0', back_window=[(-1.55, 1.42, 1.15, .85)], ridge='#c87848', beam='#f2ac6c')
W.curtain(-1.55, 1.45, ZB+.05, 1.45, 1.02, '#f8b478'); F = .05
# giường: đầu giường bên trái, chăn trải nửa giường bên phải (đồ riêng)
GI, GJ = -1.45, -2.52; W.box((GI,F+.20,GJ), (1.72,.16,.84), '#5a9cb8', 'wood'); W.box((GI,F+.34,GJ), (1.64,.15,.78), '#fffdf4', r=.06); [W.box((GI+sx*.80,F+.07,GJ+sz*.36), (.09,.14,.09), BR) for sx in (-1,1) for sz in (-1,1)]
W.box((GI-.88,F+.46,GJ), (.08,.92,.88), '#4a8eac', 'wood', r=.03); W.ball((GI-.88,F+.95,GJ+.40), .06, YE); W.ball((GI-.88,F+.95,GJ-.40), .06, YE); W.box((GI+.88,F+.28,GJ), (.07,.56,.88), '#4a8eac', 'wood', r=.03)
W.clay([(ell((0,.07,0), .19,.09,.28), lambda P, n: mix('#ffd87c', '#fff2c8', ss(n[:,1], -.3, .8)))], (GI-.60,F+.41,GJ), voxel=.02, tris=420)
W.block(GI, GJ, .94, .46); W.mark('giuong', GI+.36, F+.415, GJ)
W.clay([([ell((0,.085,0), .075,.085,.06), ball((0,.205,.005), .062), ball((-.045,.262,0), .024), ball((.045,.262,0), .024), cap((-.05,.12,.02),(-.10,.07,.05),.024,.02), cap((.05,.12,.02),(.10,.07,.05),.024,.02)]+[cap((s*.035,.03,.03),(s*.06,.02,.10),.028,.026) for s in (-1,1)], '#c88a5c'), (ell((0,.19,.055), .03,.024,.02), '#fbe4c4'), ([ball((s*.024,.218,.055), .009) for s in (-1,1)], '#3a3444')], (GI-.60,F+.49,GJ+.18), voxel=.010, tris=700)      # gấu bông trên gối
# giá thấp để cặp: hai tầng, ô giữa bên trái để trống
KX, KZ = 1.72, -2.86; WD = '#e8bc84'
for y in (.09, .53, .99): W.box((KX,F+y,KZ), (1.36,.045,.42), WD, 'wood')
for x in (-.66, 0, .66): W.box((KX+x,F+.52,KZ), (.045,.98,.42), WD, 'wood')
W.box((KX,F+.52,KZ-.20), (1.34,.96,.02), '#fff2d8', 'wood'); W.block(KX, KZ, .70, .23); W.mark('gia', KX-.33, F+.555, KZ+.02)
W.books(KX+.20, F+.555, KZ+.02, 5, .85); W.books(KX-.52, F+.115, KZ+.02, 6, .85); W.box((KX+.33,F+.24,KZ+.03), (.44,.25,.32), '#5aa2b8', 'wood'); W.add([ball((KX+.20+.12*k,F+.40,KZ+.06), .065) for k in range(3)], lambda P, n: mix(CO, YE, ss(np.sin(P[:,0]*26), -.2, .2)), res=.4)
vz(W, KX-.40, F+1.012, KZ, '#5aa6c0', '#f28aa4', .95); W.add([ell((KX+.40,F+1.20,KZ), .15,.15,.15)], lambda P, n: mix('#4a9cc8', '#8ccc70', ss(nz3(P, 9), .05, .2)), res=.55); W.cyl((KX+.40,F+1.012,KZ), .09, .035, BR); clockL(W, .62, 1.62, ZB+.05, .17, '#e8805c')
W.picture(1.72, 1.66, ZB+.05, .62, .46, 'boat'); W.picture(.0, 1.48, ZB+.05, .40, .34, 'flower'); W.picture(2.45, 1.62, ZB+.05, .34, .40, 'star')
W.box((.32,F+.27,ZB+.26), (.44,.54,.36), '#f6cf8c', 'wood'); W.box((.32,F+.555,ZB+.26), (.50,.035,.42), WD, 'wood'); W.add([ball((.32,F+y,ZB+.45), .02) for y in (.18,.38)], '#4a88a6', res=.35); W.block(.32, ZB+.26, .25, .22); W.add(lathe([(.07,0),(.05,.03),(.014,.05),(.014,.17),(0,.18)], (.32,F+.573,ZB+.24)), '#4a88a6', res=.4); W.add(lathe([(.115,.15),(.06,.27),(.055,.27),(.105,.15)], (.32,F+.573,ZB+.24)), '#ffd98a', res=.45)
W.rug(-.10, -1.18, 2.7, 1.15, '#f4a88c', '#fff4e0', '#5aa2b8', y=F+.012); stool(W, -1.62, -1.42, '#f2b84c', .24); W.block(-1.62, -1.42, .16); W.mark('ghecap', -1.62, F+.24, -1.42)
W.add([ell((-.62+s*.075,F+.035,-1.86), .055,.035,.10) for s in (-1,1)], '#e87a94', res=.4); W.hanglamp(.35, 2.04, -1.9, '#f6b45c', drop=.26); W.bunting((-2.7,1.96,-.42), (2.7,1.96,-.42), 14, .16)
for k in range(3): W.box((2.42-.02*k,F+.075+.13*k,-1.62), (.15,.13,.15), ('#e87a64','#5aa2b8','#f2c04c')[k], rot=(0,14*k,0))
W.block(2.42, -1.62, .1)
W.tree(-4.6, -3.0, 1.2); W.tree(4.7, -4.4, 1.15); W.house(4.9, -7.2, w=3.8, d=2.8, wh=2.1, rh=3.6, axis='x', wall=('plaster', '#fff0cc'), roof=('tiles', '#5a9cb8'), ridge='#3f7f92'); W.window(4.2, 1.15, -7.2, .75, .75, shutters='#e88a64'); W.door(5.5, -7.2, .85, 1.75, '#3c80a6')
pt(W, -3.35, -.45, .22, .32, '#4a88a6', fl='#ffd85a'); pt(W, 3.38, -.45, .22, .32, '#e8a878', fl='#f29eb6'); shr(W, -4.4, -.85, .46, fl='#fff0b0'); shr(W, 4.55, -.95, .46, fl='#f8c0d0'); W.fence(3.4, -2.6, 6.0, -2.6); W.fence(-6.2, -2.0, -5.2, -2.0)
W.cyl((3.95,0,-1.75), .03, 1.35, CR, prof='trim'); W.cyl((5.5,0,-1.75), .03, 1.35, CR, prof='trim'); W.add(tube([(3.95+1.55*t,1.32-.10*math.sin(math.pi*t),-1.75) for t in np.linspace(0,1,7)], .008), '#8c9cb4', res=.3); W.block(3.95, -1.75, .08); W.block(5.5, -1.75, .08)
for k, c in enumerate(('#5aa2c8', '#fff6e4', '#f29e84')): W.box((4.32+.40*k,1.05,-1.75), (.32,.42,.016), c, 'prop', r=.006)
# ═════ c · bờ mương có cối nước
W.zone('c'); GX = 1.05
W.water(-5.6, 6.0, -5.0, -3.25, y=-.16, shore=.9)
gia_sach(W, GX, -1.55, wood_=('#c0b068', '#8a9a58'), kieu='tre')
HX_, HZ_ = -4.05, -3.55      # nhà cối bên trái, guồng nước quay bên phải nhà (đồ riêng)
W.box((HX_,.12,HZ_), (2.3,.30,1.7), '#dcdcd8', 'stone', 'stonewall'); W.house(HX_, HZ_+.75, w=2.0, d=1.5, wh=1.85, rh=2.95, axis='x', wall=('plaster', '#fff0d0'), roof=('thatch', '#ffffff'), corner='#b88a64', ridge='#d8b070', base='#c8ccd0'); W.door(HX_-.35, HZ_+.77, .72, 1.45, '#3c80a6'); W.window(HX_+.48, 1.15, HZ_+.77, .48, .5, shutters='#e0895c'); W.block(HX_, HZ_, 1.16, .88)
for dz in (-.30, .30): W.box((-1.98,.34,HZ_-.42+dz), (.16,1.12,.12), BR, 'wood'); W.add([cap((-2.28,-.15,HZ_-.42+dz), (-1.98,.62,HZ_-.42+dz), .035), cap((-1.68,-.15,HZ_-.42+dz), (-1.98,.62,HZ_-.42+dz), .035)], BR, 'wood', res=.4)
W.add([cyl((-3.0,.78,HZ_-.42) if 0 else (-1.98,.78,HZ_-.85), (-1.98,.78,HZ_-.0), .045)], '#8a6250', 'wood', res=.4); W.mark('truc', -1.98, .78, HZ_-.42)
W.add([cap((-6.0,1.55,HZ_-1.05) if 0 else (-3.0,1.86,HZ_-.95), (-1.62,1.74,HZ_-.42), .055)], '#a8c060', 'foliage', res=.4)
# cầu gỗ nhỏ qua mương, cọng sậy, vịt, luống lúa bên kia
W.add([box((3.75,.10+.16*math.sin(math.pi*(k+.5)/8),-3.1-.29*k+.1), .48,.028,.125,.008) for k in range(8)], lambda P, n: mix('#d8ac7c', '#f0cc9c', ss(np.sin(P[:,2]*21), -.3, .6)), 'wood', res=.4)
for s in (-1, 1): W.add([cap((3.75+s*.48,.05,z), (3.75+s*.48,.62+(.12 if z == -4.05 else 0),z), .032) for z in (-3.0,-4.05,-5.1)]+tube([(3.75+s*.48,.60,-3.0), (3.75+s*.48,.72,-3.55), (3.75+s*.48,.75,-4.05), (3.75+s*.48,.72,-4.55), (3.75+s*.48,.60,-5.1)], .028), '#d8604c', 'wood', res=.4)
W.block(3.75, -3.4, .55, .5)
for x, n, z in ((-.75,8,-3.35), (2.55,7,-3.30), (5.35,8,-3.30), (.35,6,-4.95)): reeds(W, x, z, n, .62, y=-.12)
vitcon(.55, -.15, -3.85, 1.35, 1); vitcon(1.45, -.15, -4.1, 1.2, 1, '#ffe488'); vitcon(-.35, -.15, -4.15, 1.0, -1, '#ffe488'); vitcon(5.0, -.15, -4.0, 1.2, -1)
r = np.random.default_rng(12)
for k in range(3): z = -5.8-.6*k; W.add([ell((x+r.uniform(-.08,.08),W.h(W.x0+x,z)+.13,z), .25,.22,.13) for x in np.arange(-5.4+.3*(k%2), 5.8, .72)], lambda P, n: mix('#6cb04c', '#dce878', ss(n[:,1]+nz3(P,5)*.4, -.3, .9)), 'foliage', res=.18, bake=False)
W.house(1.5, -9.6, w=3.6, d=2.6, wh=2.0, rh=3.4, axis='x', wall=('clapboard', '#cfe6e4'), roof=('curvedtile', '#e88a70'), corner=CR); W.window(.7, 1.15, -9.6, .7, .7, shutters='#3f8f94', glow=True); W.door(2.2, -9.6, .8, 1.7, '#3c80a6')
W.lamp(3.05, -2.45, 1.75, '#4f7a8c'); W.tree(5.7, -2.5, 1.2); W.tree(-5.9, -6.0, 1.15); bam(W, 4.75, -5.6, 1.0, 6); W.tree(-.6, -7.8, 1.05)
wbasket(W, -2.35, -2.10, .22, .22, '#d8a868', fill='#fff0c4'); W.block(-2.35, -2.10, .23); W.sack(-2.92, -2.18, .40, '#f0dcb0'); W.block(-2.92, -2.18, .22); jug(W, -3.45, 0, -2.05, 1.5, '#4a88a6'); W.block(-3.45, -2.05, .12)
pt(W, 4.05, -.95, .2, .3, '#4a88a6', fl='#ffd85a'); shr(W, -4.7, -.95, .44, fl='#f8c0d0'); shr(W, 5.35, -1.0, .45, fl='#fff0b0'); W.rock(-1.4, -2.85, .2); W.rock(2.15, -2.9, .17); W.rock(-.2, -2.95, .14)
W.zone('all', 0); forest_dry(W, 1.0, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
