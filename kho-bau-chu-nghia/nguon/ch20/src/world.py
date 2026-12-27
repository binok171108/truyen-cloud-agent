# Chương 20 · Khéo ăn thì no, khéo co thì ấm.  a: phòng Cốm ban ngày nhìn từ phía cửa ra hiên, vali trên bệ nghiêng (x -12) · b: phòng thay đồ có tủ quần áo lớn, bàn gấp áo (x 0) · c: sân ga nhỏ có đồng hồ, tàu chờ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from claylib import extr, ring as ring_, tube as tube_
from sachworld import gia_sach
W = World('/home/user/book/ch20', zones=dict(a=-12, b=0, c=12), theme='autumn', seed=207, path='tiles', theme_over=dict(ground=['#a8c464', '#c8dc84', '#8cac58'], far=['#90b05c', '#c8c868'], grass=['#e0e47c', '#b4cc5c', '#88b050', '#588c4c'], leaf=['#c07a4c', '#eea840', '#fbcc58', '#fff09c'], flowers=dict(butter=1, daisy=1, pink=.6, blue=.5)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#a8785c'
F = .05
def chong(x, y, z, n, w=.34, d=.26, cols=(CO, '#ffe08a', '#5aa2c8', '#fff6e4', '#8cc88c', '#c8a4e4')):      # chồng áo gấp
    for k in range(n): W.box((x+.006*((k*3)%4-1.5), y+.026+.050*k, z+.004*((k*5)%3)), (w-.012*(k%3), .046, d-.01*(k%2)), cols[(k*5+int(abs(x)*10))%len(cols)], 'prop', r=.018)
def nem(x, z, w, col, vien):      # gối tựa hình nêm trải trên sàn, mặt dốc quay ra ngoài
    W.clay([(extr([(-.17,0),(.17,0),(.17,.35),(.10,.36),(-.17,.05)], w, (0,.0,0), (0,90,0)), lambda P, n: mix(col, '#ffffff', ss(np.sin((P[:,0]+P[:,1]*1.3)*30), .80, .95)*.55)), ([cap((-w/2+.02,.055,.165),(w/2-.02,.055,.165), .018), cap((-w/2+.02,.355,-.115),(w/2-.02,.355,-.115), .018)], vien)], (x, F, z), voxel=.019, tris=900); W.block(x, z, w/2, .19); dots(W, [(x+dx*w*.13, F+.050+.31*t+.012, z+.17-.27*t+.010) for t in (.12,.5,.88) for dx in (-3,-1,1,3)]+[(x+dx*w*.13, F+.050+.31*t+.012, z+.17-.27*t+.010) for t in (.31,.69) for dx in (-2,0,2)], .016, CR)
def treo(x, y, z, c, c2, h=.50, w=.15):      # áo treo móc
    W.add([box((x,y-.10-h/2,z), w*.80,h/2,.045,.03), box((x-w*.85,y-.24,z), .05,.13,.035,.02,(0,0,-14)), box((x+w*.85,y-.24,z), .05,.13,.035,.02,(0,0,14))], lambda P, n: mix(c, c2, ss(np.sin(P[:,1]*52), .75, .95)*.8), res=.45); W.add(tube([(x-.10,y-.10,z),(x,y-.05,z),(x+.10,y-.10,z)], .008)+[cap((x,y-.05,z),(x,y+.01,z), .006)], BR, res=.3)
# ═════ a · phòng Cốm, nhìn ra cửa hiên
W.zone('a'); RX, RZ, RW, RD, RH = 0, -.35, 6.3, 2.9, 2.22; ZB = RZ-RD+.04; DX, DW, DH = 1.42, 1.62, 1.96      # ô cửa ra hiên
mesh0 = W.mesh
def holed(verts, faces, col, prof='prop', tex=None, *a, **k):
    xs, ys, zs = [v[0] for v in verts], [v[1] for v in verts], [v[2] for v in verts]
    if prof == 'architecture' and len(verts) == 4 and max(zs)-min(zs) < 1e-6 and max(xs)-min(xs) > RW-.1 and min(ys) == 0:
        x0, x1, h, z = min(xs), max(xs), max(ys), zs[0]
        for p, q, r, s in ((x0, DX-DW/2, 0, h), (DX+DW/2, x1, 0, h), (DX-DW/2, DX+DW/2, DH, h)): mesh0([(p,r,z),(q,r,z),(q,s,z),(p,s,z)], [(0,1,2,3)], col, prof, tex, **k)
        return
    return mesh0(verts, faces, col, prof, tex, *a, **k)
W.mesh = holed
W.room(RX, RZ, w=RW, d=RD, h=RH, wall=('clapboard', '#d8ecf2'), floor=('deck', '#fff2dc'), roof=('tiles', '#e88a78'), rtype='gable', rh=2.98, side=.5, beam=CR)
W.mesh = mesh0
for s in (-1, 1):      # khung cửa và hai cánh cửa kính mở ra
    W.box((DX+s*(DW/2+.05), DH/2+F, ZB-.02), (.11,DH,.18), CR, 'trim'); a = s*-58; ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); hx = DX+s*(DW/2-.01); L = .74
    q = lambda u, y: (hx-s*u*ca, y, ZB-.16+s*u*sa)
    for u in (.04, L-.04): W.box(q(u, F+.97), (.08,1.86,.05), '#3f8fa8', 'trim', rot=(0,a,0))
    for y in (F+.09, F+.62, F+1.22, F+1.86): W.box(q(L/2, y), (L,.09 if y < 1.8 else .08,.045), '#3f8fa8', 'trim', rot=(0,a,0))
    W.box(q(L/2, F+.35), (L-.10,.46,.03), '#5aa6bc', 'trim', rot=(0,a,0)); W.ball(q(L-.05, F+1.02), .028, YE)
W.box((DX, DH+F+.05, ZB-.02), (DW+.32,.11,.20), CR, 'trim'); W.curtain(DX, 1.55, ZB+.05, 1.78, .84, '#f8b478')
# hiên sau nhà: sàn gỗ, lan can, chậu hoa, cây lá vàng
W.box((DX, .02, -4.05), (3.6,.06,1.5), '#f0cc9c', 'wood', 'deck'); W.fence(DX-1.75, -4.72, DX+1.75, -4.72, 'picket', CR); pt(W, DX-.48, -4.42, .17, .26, '#3c80a6', fl='#ffd85a', y=.05); pt(W, DX+.62, -4.42, .17, .26, CO, fl='#c8a4f0', y=.05); W.tree(2.55, -6.6, 1.25); W.tree(.45, -7.6, 1.1); W.lantern(DX+.02, 1.72, -3.62, .10, YE)
# tủ áo hai cánh màu xanh, hộp mũ trên nóc
TX, TZ = -2.30, -2.93; W.box((TX,F+.86,TZ), (1.30,1.62,.50), '#4a94ac', 'wood'); W.box((TX,F+1.70,TZ+.01), (1.42,.08,.58), CR, 'wood'); W.box((TX,F+.05,TZ+.01), (1.38,.10,.55), CR, 'wood')
for s in (-1, 1):
    W.box((TX+s*.315,F+.90,TZ+.262), (.58,1.42,.03), '#5fa8bc', 'wood'); [W.box((TX+s*.315,F+y,TZ+.282), (.42,h_,.02), '#a8dce0', 'wood') for y, h_ in ((1.26,.54),(.54,.56))]; W.ball((TX+s*.075,F+.92,TZ+.30), .028, YE)
    W.add([ell((TX+s*.315+.05*math.cos(a),F+1.26+.05*math.sin(a),TZ+.296), .035,.035,.008) for a in np.arange(0,6.2,1.257)], CR, res=.35); W.ball((TX+s*.315,F+1.26,TZ+.302), .024, YE)
W.block(TX, TZ, .70, .30); W.cyl((TX-.34,F+1.74,TZ), .20, .20, CO); W.cyl((TX-.34,F+1.94,TZ), .215, .05, CR); W.box((TX+.26,F+1.83,TZ), (.52,.18,.34), '#ffd98a', r=.02); W.box((TX+.26,F+1.83,TZ+.005), (.08,.19,.35), CO)
# tủ ngăn kéo giữa phòng, tranh và đồng hồ
KX, KZ = -.62, -3.00; W.box((KX,F+.36,KZ), (1.14,.68,.38), '#f6cf8c', 'wood'); W.box((KX,F+.72,KZ+.01), (1.24,.05,.44), '#c8946a', 'wood')
for j, y in enumerate((.18, .42, .62)):
    for s in (-1, 1): W.box((KX+s*.275,F+y,KZ+.195), (.50,.19 if j < 2 else .13,.03), ('#fff0d0','#ffe0a8','#fff0d0')[j], 'wood'); W.ball((KX+s*.275,F+y,KZ+.222), .020, '#3f8fa8')
W.block(KX, KZ, .60, .24); vz(W, KX-.42, F+.745, KZ, '#5aa6c0', '#f28aa4', 1.0); W.books(KX-.14, F+.745, KZ, 4, .85); W.add([ell((KX+.40,F+.93,KZ), .135,.135,.135)], lambda P, n: mix('#4a9cc8', '#8ccc70', ss(nz3(P, 9), .05, .2)), res=.55); W.cyl((KX+.40,F+.745,KZ), .08, .055, BR)
W.picture(KX-.34, 1.44, ZB+.05, .50, .40, 'hill'); W.picture(KX+.36, 1.30, ZB+.05, .30, .34, 'star'); clockL(W, KX+.38, 1.72, ZB+.05, .14, CO)
# giường của Cốm sát tường phải: chăn ô xanh
BX, BZ = 2.72, -2.20; W.box((BX,F+.18,BZ), (.80,.24,1.36), '#d8a878'); W.box((BX,F+.14,BZ+.70), (.80,.14,.06), '#e8bc84', r=.02); W.box((BX,F+.50,BZ+.70), (.94,.09,.10), '#e8bc84', r=.03); [W.box((BX+s*.42,F+.27,BZ+.70), (.10,.54,.10), '#e8bc84', r=.03) for s in (-1,1)]; [W.ball((BX+s*.42,F+.59,BZ+.70), .062, YE) for s in (-1,1)]; [W.box((BX-.26+.13*k,F+.32,BZ+.70), (.05,.30,.04), '#5aa2b8' if k%2 else CR) for k in range(5)]; W.box((BX,F+.46,BZ-.70), (.94,.90,.07), '#e8bc84', r=.02); W.add([box((BX,F+.35,BZ), .385,.07,.64,.05)], CR, res=.5)
W.add([box((BX,F+.40,BZ+.18), .40,.07,.46,.05)], lambda P, n: np.where((((np.round((P[:,0]+12)*5.6)+np.round(P[:,2]*5.6)) % 2) == 0)[:,None], hexrgb('#5f9fd0'), hexrgb('#a8d4ee')), res=1.0); W.add([ell((BX,F+.47,BZ-.46), .28,.09,.15)], '#ffe6ec', res=.45); W.block(BX, BZ, .43, .74)
# bệ nghiêng đặt vali, hai gối tựa trên thảm
VX, VZ = 0, -1.45; W.clay([(extr([(-.30,0),(.30,0),(.30,.42),(.26,.427),(-.27,.056),(-.30,.05)], .84, (0,0,0), (0,90,0)), lambda P, n: mix('#3f86a4', '#6cb4c8', ss(n[:,1]+nz3(P,8)*.3, -.2, 1))), (cap((-.40,.060,.292),(.40,.060,.292), .022), '#ffd98a')], (VX, F, VZ), voxel=.018, tris=900); W.block(VX, VZ, .47, .33); W.mark('be', VX, F+.245, VZ)
nem(-.91, -1.15, .82, '#8cc8a8', '#5aa684'); nem(.91, -1.15, .82, '#b8a0e0', '#8f74c8')
W.rug(0, -1.12, 4.3, 1.42, '#f2a85c', '#fff2dc', '#4f9ab0', y=F+.012)
W.bunting((-2.95,2.10,-.44), (2.95,2.10,-.44), 15, .15); lampL(W, -1.55, 2.2, -1.7, '#f6b45c', .30); W.books(-2.98, F+.01, -1.95, 5, .9, lying=True)
stool(W, -2.62, -1.72, '#e8805c', .26); W.block(-2.62, -1.72, .18); W.add([ell((-2.62,F+.33,-1.72), .13,.07,.11)], '#ffd98a', res=.4)
# ngoài phòng
pt(W, -3.62, -.30, .21, .32, '#4a88a6', fl='#ffd85a'); pt(W, 3.62, -.30, .21, .32, '#e8a878', fl='#f29eb6'); shr(W, -4.7, -.95, .46, fl='#fff0b0'); shr(W, 4.75, -.95, .46, fl='#f8c0d0'); W.fence(-6.4, -2.2, -3.7, -2.2); W.fence(3.7, -2.2, 6.4, -2.2)
W.tree(-4.8, -3.9, 1.25); W.tree(5.3, -3.9, 1.2); W.house(-5.6, -8.0, w=3.4, d=2.6, wh=2.0, rh=3.4, axis='x', wall=('plaster', '#fff0cc'), roof=('tiles', '#5a9cb8'), ridge='#3f7f92'); W.window(-6.3, 1.1, -8.0, .7, .7, shutters='#e88a64'); W.door(-5.0, -8.0, .8, 1.7, '#3c80a6'); W.lamp(4.35, -2.75, 1.85, '#4f7a8c')
# ═════ b · phòng thay đồ: tủ quần áo lớn mở cửa, bàn gấp áo mặt nghiêng
W.zone('b'); ZB = -3.36
W.room(0, -.42, w=5.9, d=2.98, h=2.18, wall=('plaster', '#ffeec8'), floor=('planks', '#f0d0a8'), roof=('shingle', '#5f9fb4'), rtype='gable', rh=2.90, side=.5, beam='#7cc0c8', posts='#7cc0c8', ridge='#3f7f92', back_window=[(2.05, 1.38, .92, .98)])
W.curtain(2.05, 1.40, ZB+.05, 1.12, 1.06, '#8cc8a8')
UX, UZ, UW, UH, UD = -.55, -3.04, 2.30, 1.78, .52; TU, TR = '#3f8fa4', '#fff2dc'      # tủ lớn, ba khoang
W.box((UX,F+UH/2,UZ-UD/2+.02), (UW,UH,.03), '#8ccad0', 'wood'); W.box((UX,F+UH,UZ), (UW+.12,.08,UD+.08), TR, 'wood'); W.box((UX,F+.05,UZ), (UW+.06,.10,UD+.04), TR, 'wood')
for x in (-UW/2, -.40, .42, UW/2): W.box((UX+x,F+UH/2,UZ), (.05,UH,UD), TU, 'wood')
for x0, x1, ys in ((-UW/2, -.40, (.50,.90,1.32)), (.42, UW/2, (.50,.90,1.32)), (-.40, .42, (.46,))): [W.box((UX+(x0+x1)/2,F+y,UZ), (x1-x0,.035,UD-.03), '#f6d49c', 'wood') for y in ys]
W.add([cap((UX-.38,F+1.62,UZ+.02),(UX+.40,F+1.62,UZ+.02), .018)], YE, res=.35)
for k, (c, c2) in enumerate(((CO,'#ffd0b8'), ('#5aa2c8','#d8eef8'), ('#ffd85a','#fff4c0'), ('#8cc88c','#dcf2d0'))): treo(UX-.27+.19*k, F+1.60, UZ+.03, c, c2, .46+.10*(k%2), .115)
XL, XR = UX-UW/2+.38, UX+UW/2-.37
for (x, y, n) in ((XL,.12,5), (XL,.52,4), (XL,1.34,5), (XR,.12,4), (XR,.52,5), (XL,.92,4)): chong(x-.0, F+y, UZ+.05, n, .56, .34)
W.mark('ngan', XR, F+1.345, UZ+.06); wbasket(W, XR, UZ+.04, .16, .20, '#d8a868', fill='#f29eb6', y=F+.925); W.box((UX-.17,F+.28,UZ+.04), (.40,.30,.34), '#ffd98a', 'wood', r=.02); W.box((UX+.22,F+.24,UZ+.04), (.30,.22,.32), '#c8a4e4', 'wood', r=.02)
for s in (-1, 1):      # hai cánh tủ mở
    a = s*-68; ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); q = lambda u, y, o=0: (UX+s*(UW/2+.01)+s*u*ca+o*s*.03, F+y, UZ+UD/2+abs(sa)*u); W.box(q(.28, .92), (.56,1.64,.04), TU, 'wood', rot=(0,-a if s < 0 else -a,0)) if 0 else W.box(q(.28, .92), (.56,1.64,.04), TU, 'wood', rot=(0,a,0)); [W.box(q(.28, y, -1), (.40,.60,.04), '#8ccad0', 'wood', rot=(0,a,0)) for y in (.52,1.30)]
W.block(UX, UZ+.02, UW/2+.24, .32)
W.box((UX-.62,F+UH+.17,UZ), (.62,.24,.36), CO, r=.02); W.box((UX-.62,F+UH+.17,UZ+.01), (.10,.25,.37), CR); W.cyl((UX+.15,F+UH+.04,UZ), .19, .20, '#8cc8a8'); W.cyl((UX+.15,F+UH+.24,UZ), .205, .045, CR); chong(UX+.78, F+UH+.04, UZ, 3, .60, .36, ('#6cb0cc', '#fff2dc', '#f4a48c'))
# bàn gấp áo
GX_, GZ_ = 1.02, -1.42; W.clay([(extr([(-.24,.30),(.24,.36),(.24,.505),(.20,.51),(-.22,.365),(-.24,.355)], .92, (0,0,0), (0,90,0)), lambda P, n: mix('#e0a878', '#f6d4a4', ss(n[:,1]+nz3(P,10)*.3, -.3, .9)))], (GX_, F, GZ_), voxel=.018, tris=700); W.box((GX_,F+.450,GZ_+.004), (.80,.012,.38), '#7cc4c8', 'prop', rot=(19,0,0))
for sx in (-1, 1): W.add([cap((GX_+sx*.38,F,GZ_+.19),(GX_+sx*.36,F+.32,GZ_+.17), .030), cap((GX_+sx*.38,F,GZ_-.20),(GX_+sx*.36,F+.38,GZ_-.18), .030)], '#a8705c', 'wood', res=.4)
W.box((GX_,F+.10,-1.98), (.72,.22,.40), '#8ccad0', 'wood', r=.02); W.deck(GX_-.36, GX_+.36, -2.20, -1.78, F+.20); W.block(GX_, GZ_, .49, .28); W.mark('bangap', GX_, F+.462, GZ_)
wbasket(W, 2.10, -1.45, .24, .26, '#e0b070'); W.add([ell((2.04,.30,-1.45), .13,.07,.15,(0,0,10)), ell((2.18,.31,-1.40), .11,.07,.12,(0,30,-12))], lambda P, n: mix('#6cb0cc', '#e4f4fa', ss(np.sin(P[:,0]*60+P[:,2]*20), .3, .8)), res=.5); W.block(2.10, -1.45, .25); W.rug(-.05, -1.05, 4.0, 1.15, '#7ab8d0', '#fff2dc', '#f0a08c', y=F+.012)
W.box((-2.40,F+.24,-2.45), (.62,.44,.50), CO, 'wood', r=.03); W.box((-2.40,F+.50,-2.45), (.60,.09,.48), '#ffe6c8', r=.04); W.block(-2.40, -2.45, .33, .28); W.picture(-2.38, 1.45, ZB+.05, .56, .46, 'flower')
W.picture(1.16, 1.50, ZB+.05, .36, .40, 'hill'); W.box((1.98,F+.24,-2.98), (1.10,.46,.44), '#f6cf8c', 'wood'); W.box((1.98,F+.49,-2.98), (1.18,.05,.50), '#c8946a', 'wood'); W.block(1.98, -2.98, .58, .26); vz(W, 2.36, F+.52, -2.98, CO, '#ffd85a', 1.0); chong(1.72, F+.515, -2.95, 4, .42, .30); [W.ball((1.98+s*.26,F+.26,-2.745), .024, BL) for s in (-1,1)]
lampL(W, 1.02, 2.16, -1.75, CO, .28); W.bunting((-2.75,2.05,-.50), (2.75,2.05,-.50), 14, .14, ('#ffd85a','#f27a6a','#fffaf0','#82c086'))
# sân phơi bên ngoài
for x in (3.75, 5.75): W.cyl((x,0,-1.95), .035, 1.45, CR, prof='trim'); W.block(x, -1.95, .08)
W.add(tube([(3.75+2.0*t,1.42-.10*math.sin(math.pi*t),-1.95) for t in np.linspace(0,1,8)], .008), '#8c9cb4', res=.3)
for k, c in enumerate(('#5aa2c8', '#fff6e4', '#f29e84', '#ffd85a')): W.box((4.08+.44*k,1.12-.02*(k%2),-1.95), (.34,.44,.016), c, 'prop', r=.006)
shr(W, 4.3, -.95, .46, fl='#fff0b0'); shr(W, -4.7, -.95, .46, fl='#a8c4f0'); pt(W, -3.40, -.38, .21, .32, CO, fl='#fff4dc'); pt(W, 3.40, -.38, .21, .32, '#3c80a6', fl='#ffd85a'); W.fence(-6.2, -2.3, -3.6, -2.3, 'rail', '#e0b48c'); W.fence(3.5, -3.1, 6.3, -3.1, 'rail', '#e0b48c')
W.tree(-4.5, -3.6, 1.3); W.tree(5.0, -4.4, 1.25); W.house(-5.2, -8.2, w=3.2, d=2.6, wh=2.0, rh=3.5, axis='z', wall=('clapboard', '#cfe6e4'), roof=('tiles', '#e88a70'), corner=CR); W.window(-5.7, 1.1, -8.2, .7, .7, shutters='#3f8f94', glow=True); W.door(-4.6, -8.2, .8, 1.7, '#3c80a6')
# ═════ c · sân ga nhỏ có đồng hồ
W.zone('c'); GX = 1.05; gia_sach(W, GX, -1.55, wood_=('#b87c58', '#845448'), kieu='go')
W.paving(-6.0, 6.6, -3.55, -.12, 'paving', '#fff0dc'); W.box((.3,.055,-3.60), (12.4,.11,.16), '#f6cc5c', 'stone')
RZ_ = -4.75      # đường ray và đoàn tàu
W.clear(-7, 7.5, -5.7, -3.6); W.box((.3,.02,RZ_), (13.4,.05,1.45), '#b8a89c', 'stone')
for k in range(27): W.box((-6.0+.49*k,.06,RZ_), (.16,.06,1.20), '#8a6456', 'wood')
for s in (-1, 1): W.box((.3,.125,RZ_+s*.42), (13.4,.08,.06), '#8c9cb4')
def banh(x, z, r, c): W.add([cyl((x,.165+r,z-.03),(x,.165+r,z+.04), r, n=18)], c, res=.6); W.add([cyl((x,.165+r,z+.04),(x,.165+r,z+.055), r*.62, n=14)], CR, res=.5); W.ball((x,.165+r,z+.06), r*.22, YE)
def toa(x, w, c, c2):      # toa khách
    W.box((x,.95,RZ_), (w,1.10,1.10), c, r=.06); W.box((x,.68,RZ_+.555), (w-.08,.12,.02), c2); W.box((x,1.55,RZ_), (w+.10,.14,1.22), CR, r=.05); W.box((x,1.63,RZ_), (w-.3,.10,.80), c2, r=.04)
    n = int(w/.62)
    for k in range(n): X_ = x-(n-1)*.31+.62*k; W.box((X_,1.12,RZ_+.555), (.44,.46,.02), CR, r=.02); W.box((X_,1.12,RZ_+.568), (.35,.37,.012), '#a8dcec', r=.02); W.add([box((X_,1.12,RZ_+.576), .166,.178,.004,.01)], '#ffe6a0', 'glow', bake=False) if k % 2 else None
    for s in (-1, 1): banh(x+s*(w/2-.42), RZ_+.50, .20, '#4a5a78'); banh(x+s*(w/2-.86), RZ_+.50, .20, '#4a5a78') if w > 2.2 else None
    W.box((x,.36,RZ_), (w+.24,.10,.70), '#5c5068')
toa(-1.95, 2.9, '#3f8fa8', '#ffd98a'); toa(1.25, 2.9, CO, '#fff2dc')
EX = 4.10      # đầu tàu quay sang phải
W.box((EX-.75,1.00,RZ_), (.98,1.24,1.12), '#3f8fa8', r=.05); W.box((EX-.75,1.68,RZ_), (1.16,.12,1.28), CO, r=.05); W.box((EX-.75,1.22,RZ_+.565), (.56,.50,.02), CR, r=.02); W.box((EX-.75,1.22,RZ_+.58), (.46,.40,.012), '#a8dcec', r=.02)
W.add([cyl((EX-.30,.93,RZ_),(EX+1.02,.93,RZ_), .44, n=22)], '#4a9cb4', 'prop', res=.7); [W.add([cyl((EX+x,.93,RZ_),(EX+x+.06,.93,RZ_), .458, n=22)], YE, res=.7) for x in (.02,.50)]; W.add([cyl((EX+1.02,.93,RZ_),(EX+1.10,.93,RZ_), .40,.34, n=22)], CR, res=.6); W.add(ell((EX+1.14,.93,RZ_), .06,.11,.11), YE, res=.5)
W.add(lathe([(.10,0),(.10,.26),(.17,.44),(.19,.46),(.12,.46),(0,.40)], (EX+.76,1.32,RZ_)), CO, res=.6); W.add(ell((EX+.22,1.40,RZ_), .15,.15,.15), YE, res=.5); W.box((EX+.15,.40,RZ_), (2.3,.14,.80), '#5c5068'); W.box((EX+1.32,.34,RZ_), (.12,.24,1.0), CO); [banh(EX+x, RZ_+.50, r_, '#c8584c') for x, r_ in ((-.72,.28),(-.05,.28),(.70,.22))]; W.add([cap((EX-.72,.44,RZ_+.58),(EX-.05,.44,RZ_+.58), .028)], YE, res=.4)
[W.box((x,.36,RZ_), (.40,.08,.16), '#5c5068') for x in (-.35, 2.78)]
# nhà ga bên trái, mái hiên sọc
HX, HZ = -4.05, -2.35; W.house(HX, HZ, w=2.5, d=1.1, wh=1.85, rh=2.70, axis='x', wall=('plaster', '#fff0cc'), roof=('tiles', '#e07a64'), ridge='#b85848', base='#d8d4cc'); W.door(HX-.62, HZ, .72, 1.42, '#3c80a6'); W.window(HX+.42, 1.02, HZ, .86, .66, glow=True, flowers=True); W.sign('Ga Lá Vàng', (HX+.12, 1.78, HZ+.36), 1.46, .32, bg='#3c80a6'); W.block(HX, HZ-.55, 1.28, .58)
# đồng hồ ga trên cột
CX, CZ = -1.72, -2.62; W.cyl((CX,0,CZ), .16, .14, '#3f7f92', prof='trim'); W.cyl((CX,.12,CZ), .055, 1.62, '#3f8fa0', prof='trim'); W.add([cyl((CX,2.02,CZ-.10),(CX,2.02,CZ+.10), .33, n=26)], '#3c80a6', res=.7); W.add([cyl((CX,2.02,CZ+.10),(CX,2.02,CZ+.115), .275, n=26)], '#fffdf4', res=.7); W.add(ring_((CX,2.02,CZ+.105), .30, .026, axis='z'), YE, res=.5); W.ball((CX,2.40,CZ), .06, YE)
W.add([box((CX+.215*math.sin(a),2.02+.215*math.cos(a),CZ+.12), .011,.024,.004,.002,(0,0,-math.degrees(a))) for a in np.arange(0,6.2,math.pi/6)], '#35507c', res=.3); W.add([cap((CX,2.02,CZ+.126),(CX-.075,2.12,CZ+.126), .013), cap((CX,2.02,CZ+.130),(CX,2.20,CZ+.130), .009)], '#c8483c', res=.35); W.ball((CX,2.02,CZ+.130), .022, YE); W.add(tube_([(CX-.02,1.55,CZ+.02),(CX+.20,1.50,CZ+.04),(CX+.30,1.36,CZ+.04)], .016), '#3f8fa0', res=.35); hangpot(W, CX+.30, 1.38, CZ+.04, '#f29eb6', CO, .11, .20); W.block(CX, CZ, .18)
# xe đẩy hành lý, ghế chờ, đèn, chậu hoa
QX, QZ = 4.45, -2.30; W.box((QX,.24,QZ), (1.15,.07,.56), '#c8946a', 'wood'); W.add([cap((QX+.56,.26,QZ+s*.24),(QX+.72,.92,QZ+s*.24), .022) for s in (-1,1)]+[cap((QX+.72,.92,QZ-.24),(QX+.72,.92,QZ+.24), .022)], '#3f7f92', res=.4); [W.add([cyl((QX+s*.38,.11,QZ+.28),(QX+s*.38,.11,QZ+.33), .11, n=16)], '#4a5a78', res=.5) for s in (-1,1)]
for x, y, w, h_, c in ((-.24,.28,.56,.36,'#4a94ac'), (.24,.28,.34,.46,YE), (-.22,.64,.44,.26,'#b87a5c')): W.box((QX+x,y+h_/2,QZ), (w,h_,.36), c, r=.03); [W.box((QX+x+s*w*.28,y+h_/2,QZ+.005), (.045,h_+.012,.37), CR) for s in (-1,1)]; W.add(ring_((QX+x,y+h_,QZ), .05, .012, axis='z'), BR, res=.35)
W.block(QX+.05, QZ, .70, .32); W.lamp(5.65, -2.75, 1.85, '#3f7f92'); W.lamp(3.10, -3.05, 1.85, '#3f7f92'); W.bench(-2.62, -1.95, .0001, '#4a90b0', back=False) if 0 else None
pt(W, -2.45, -2.35, .19, .30, CO, fl='#ffd85a'); pt(W, 5.55, -1.10, .21, .32, '#4a88a6', fl='#f29eb6'); shr(W, -5.4, -.95, .44, fl='#fff0b0'); pt(W, 3.72, -3.15, .17, .26, '#8cc8a8', fl='#c8a4f0')
W.fence(-6.4, -6.35, 7.0, -6.35, 'picket'); W.tree(-5.6, -7.4, 1.25); W.tree(6.6, -7.2, 1.2); W.tree(-6.4, -5.2, 1.1) if 0 else None
W.zone('all', 0); cay_ = W.tree
def thap(x, z, s=1.0, kind='round', y=None):      # sau sân ga hàng cây thấp hơn để thấy trời
    cay_(x, z, s*(.58 if 1 < x < 26 else 1), kind, y)
W.tree = thap; forest_dry(W, 1.0, kinds=('round',)); W.tree = cay_; W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
