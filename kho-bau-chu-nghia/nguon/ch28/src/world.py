# Chương 28 · Lạt mềm buộc chặt.  a: cầu gỗ bắc qua kênh, giàn treo ba lời nói, chõng cỏ, thuyền ba lá, lũy tre (x -12) · b: bờ cỏ bên kia, guồng nước tre, chiếu cói, chõng nước chè (x 0) · c: bờ ruộng, ao và lán vịt, cây rơm, bù nhìn (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch28', zones=dict(a=-12, b=0, c=12), theme='tropic', seed=281, path='dirt', theme_over=dict(beach=0, ground=['#8ccc60', '#acdc74', '#74b850'], leaf=['#2f9470', '#5cb45c', '#96cc58', '#cce884'], flowers=dict(pink=1.0, butter=1.4, blue=.9, daisy=1.1)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR, TR = '#fffaf0', '#3c80a6', '#3f8f8c', '#e87a64', '#f2b84c', '#a8785c', '#d8b468'
K0, K1 = .75, 2.65                      # hai mép nước của con kênh (khu a)
_insea = W.insea; W.insea = lambda wx, m=0: (m == .3 and -12+K0-.42 < wx < -12+K1+.42) or _insea(wx, m)      # lối đất dừng ở hai đầu cầu
H = lambda x, z: W.h(W.x0+x, z)
tre = lambda P, n: mix('#c8b060', '#f0e09c', ss(n[:,1]*.6+n[:,0]*-.3+np.sin((P[:,1]+P[:,0]+P[:,2])*34)*.25, -.4, .8))
def lua(x0, x1, z0, z1, sx=.36, sz=.46, h=.36, chin=.0, seed=1):      # ruộng lúa: khóm lá nhọn, bông vàng, bờ đất quanh thửa
    r = np.random.default_rng(seed); V_, F_ = [], []; xs = np.arange(x0+.2, x1-.1, sx); zs = np.arange(z0+.2, z1-.1, sz)
    for j, z in enumerate(zs):
        for x in xs:
            a, b = x+r.uniform(-.06,.06)+(sx/2 if j % 2 else 0), z+r.uniform(-.06,.06); y = H(a, b)
            for k in range(4): q = (k-1.5)*.085+r.uniform(-.02,.02); hh = h*r.uniform(.8,1.15); c = len(V_); V_ += [(a+q*.35-.026, y-.02, b), (a+q*.35+.026, y-.02, b), (a+q*1.5, y+hh, b+r.uniform(-.05,.08))]; F_ += [(c, c+1, c+2)]
    W.mesh(V_, F_, lambda P, m: mix('#4fae4c', mix('#c8e86c', '#f4d860', chin), ss(P[:,1], .02, h*.95)), 'foliage', flip_to=(0,0,1), bake=False, smooth_=True)
    for z in (z0, z1): W.add([box(((x0+x1)/2, H((x0+x1)/2, z)+.03, z), (x1-x0)/2, .05, .09, .04)], lambda P, n: mix('#b08c60', '#94cc60', ss(n[:,1], .2, .8)), 'stone', res=.4)
    W.clear(x0, x1, z0, z1)
def nha(x, z, w, wall, sh, rf='#ffffff'):      # nhà tranh nhỏ ở xa
    W.house(x, z, w=w, d=2.6, wh=1.75, rh=2.85, axis='x', wall=('plaster', wall), roof=('thatch', rf), ridge='#c89c58', base='#e0d8c8'); W.door(x+.05, z, .78, 1.45, sh)
    for s in ((-1, 1) if z > -8 else ()): W.window(x+s*w*.33, 1.0, z, .66, .62, shutters=sh)
def chuoi(x, z, s=1.0, n=7, seed=1):      # bụi chuối: lá to
    r = np.random.default_rng(seed); y = H(x, z); W.add([cap((x,y-.05,z), (x+.04*s,y+1.1*s,z), .11*s, .075*s)], lambda P, n: mix('#8cb468', '#d0dc98', ss(n[:,0]*-.6+n[:,1]*.3, -.4, .7)), 'wood', res=.3); V_, F_ = [], []
    for k in range(n):
        a = 2*math.pi*k/n+r.uniform(-.3,.3); L = r.uniform(.95,1.25)*s; dx, dz = math.cos(a), math.sin(a)*.8; o = len(V_)
        for i in range(6): t = i/5; q = L*t; yy = y+1.05*s+.62*s*math.sin(t*2.3)-.18*s*t; w_ = .20*s*math.sin(math.pi*min(1,.14+t*.84))**.6; V_ += [(x+dx*q-dz*w_, yy-.04*s, z+dz*q+dx*w_), (x+dx*q, yy+.03*s, z+dz*q), (x+dx*q+dz*w_, yy-.04*s, z+dz*q-dx*w_)]
        for i in range(5): c = o+i*3; F_ += [(c, c+1, c+4, c+3), (c+1, c+2, c+5, c+4)]
    W._two(V_, F_, lambda P, n: mix('#3fa050', '#b4e468', ss(nz3(P, 3)*.4+P[:,1]*.5, .4, 1.3))); W.block(x, z, .2); W.clear(x-.3, x+.3, z-.3, z+.3)
def vit(x, y, z, s=1.0, yaw=0, c0='#fff6dc', c1='#ffffff', dau=None):      # vịt con
    W.add([ell((0,.10,0), .085,.070,.125), ell((0,.135,-.105), .035,.03,.05,(-30,0,0)), ell((.062,.115,-.01), .022,.045,.085), ell((-.062,.115,-.01), .022,.045,.085), cap((0,.13,.085), (0,.215,.105), .040, .036)], lambda P, n: mix(c0, c1, ss(n[:,1], -.3, .7)), at=(x,y,z), yaw=yaw, scale=s, res=.34); W.add([ball((0,.245,.112), .054)], dau or c1, at=(x,y,z), yaw=yaw, scale=s, res=.42)
    W.add([ell((0,.232,.172), .026,.011,.034)], '#f29a3c', at=(x,y,z), yaw=yaw, scale=s, res=.35); W.add([ball((t*.038,.258,.150), .0095) for t in (-1,1)], '#38304a', at=(x,y,z), yaw=yaw, scale=s, res=.3)
def chong(x, z, w, d, h, id):      # chõng tre
    W.add([cap((x+sx*(w/2-.05),0,z+sz*(d/2-.04)), (x+sx*(w/2-.05),h,z+sz*(d/2-.04)), .026) for sx in (-1,1) for sz in (-1,1)]+[cap((x-w/2,h-.03,z+sz*(d/2-.02)), (x+w/2,h-.03,z+sz*(d/2-.02)), .026) for sz in (-1,1)], tre, 'wood', res=.4)
    n = int(d/.055); W.add([cap((x-w/2+.01,h,z-d/2+.03+(d-.06)*k/(n-1)), (x+w/2-.01,h,z-d/2+.03+(d-.06)*k/(n-1)), .019) for k in range(n)], tre, 'wood', res=.3); W.block(x, z, w/2, d/2); W.clear(x-w/2-.05, x+w/2+.05, z-d/2-.05, z+d/2+.05); W.mark(id, x, h+.019, z)
def suoi(x, z0, z1, s):      # bờ kè gỗ: ván dọc và cọc, mặt cỏ bên trên
    W.add([box((x, -.12, (z0+z1)/2), .035, .16, (z1-z0)/2, .012)], lambda P, n: mix('#a07858', '#d8ac7c', ss(np.sin(P[:,1]*70)*.4+n[:,1], -.2, .8)), 'wood', res=.4)
    W.add([cyl((x-s*.05, -.45, z), (x-s*.05, .07+.03*math.sin(z*9), z), .042, .042, n=8) for z in np.arange(max(z0, -6.0)+.1, min(z1, 5.6), .5)], lambda P, n: mix('#a47c5c', '#e8c494', ss(n[:,1]+n[:,0]*-.3, -.2, .9)), 'wood', res=.42)
    W.mesh([(x,.022,z1),(x+s*1.0,.012,z1),(x+s*1.0,.012,z0),(x,.022,z0)], [(0,1,2,3)], '#94cc60', 'stone', flip_to=(0,1,0), bake=False)
# ═════ a · cầu gỗ qua kênh
W.zone('a'); W.water(K0, K1, -15, 7.5, y=-.16, shore=.7)
for a, b in ((-9.0, -.16), (1.18, 6.4)): suoi(K0-.06, a, b, -1); suoi(K1+.06, a, b, 1)
W.clear(-.3, K0, -9, 5); W.clear(K1, K1+1.0, -9, 5)
W.block((K0+K1)/2, -2.2, (K1-K0)/2+.18, 2.02); W.block((K0+K1)/2, 2.2, (K1-K0)/2+.18, 1.02)
BX0, BX1, BZ0, BZ1, BY = .36, 3.04, -.16, 1.12, .14; BC = (BX0+BX1)/2
for k in range(15):      # ván cầu từng tấm
    x = BX0+.09+k*(BX1-BX0-.18)/14; W.box((x, BY-.025, (BZ0+BZ1)/2), (.172, .05, BZ1-BZ0+.05*(k % 3 == 0)), ('#e0aa72','#ecbc84','#d49c68')[k % 3], 'wood')
for z in (BZ0+.05, BZ1-.05): W.add([cap((BX0-.05,.03,z), (BC,.09,z), .055), cap((BC,.09,z), (BX1+.05,.03,z), .055)], '#a8704c', 'wood', res=.42)
for x in (K0+.28, BC, K1-.28): W.add([cyl((x,-.9,z), (x,.08,z), .055, .05, n=10) for z in (BZ0+.06, BZ1-.06)]+[cap((x,-.02,BZ0), (x,-.02,BZ1), .035)], '#94644c', 'wood', res=.42)
for s, xe in ((-1, BX0), (1, BX1)): W.box((xe+s*.15, .062, (BZ0+BZ1)/2), (.34, .045, BZ1-BZ0-.06), '#d8a470', 'wood', rot=(0,0,-s*19)); W.deck(*sorted((xe, xe+s*.14)), BZ0, BZ1, .09); W.deck(*sorted((xe+s*.14, xe+s*.28)), BZ0, BZ1, .04)
W.deck(BX0, BX1, BZ0, BZ1, BY)
PX = [BX0+.06, BX0+.92, BX1-.92, BX1-.06]
W.add([cap((x,BY-.05,BZ0+.03), (x,BY+.56,BZ0+.03), .034) for x in PX]+[cap((x,BY-.05,BZ1-.03), (x,BY+.24,BZ1-.03), .030) for x in PX], '#b87850', 'wood', res=.42); W.add([ball((x,BY+.60,BZ0+.03), .048) for x in PX]+[ball((x,BY+.27,BZ1-.03), .040) for x in PX], '#3f8fb0', res=.4)
W.add([cap((PX[0]-.08,BY+h,BZ0+.03), (PX[3]+.08,BY+h,BZ0+.03), .024) for h in (.28,.50)]+[cap((PX[0]-.06,BY+.19,BZ1-.03), (PX[3]+.06,BY+.19,BZ1-.03), .020)], tre, 'wood', res=.42)
W.block(BC, BZ0-.02, (BX1-BX0)/2, .05); W.block(BC, BZ1+.02, (BX1-BX0)/2, .05)
# cột đá đầu cầu: chỗ hạt chữ rơi xuống
CX, CZ = .06, -.34; W.box((CX,.30,CZ), (.17,.60,.17), '#dfe4e4', 'stone', 'stonewall'); W.box((CX,.02,CZ), (.26,.08,.26), '#c8d0d4', 'stone'); W.box((CX,.625,CZ), (.25,.055,.25), '#f2efe4', 'stone'); W.block(CX, CZ, .13); W.mark('cotda', CX, .653, CZ); W.clear(CX-.2, CX+.2, CZ-.2, CZ+.2)
W.add([ell((CX-.12+.05*k,.04+.02*(k%2),CZ+.12), .05,.035,.035) for k in range(5)], '#78bc58', 'foliage', res=.32)
chong(-.62, -.72, .86, .36, .17, 'chongco')
# giàn tre treo ba lời nói
GX, GZ = -2.35, -1.62
W.add([cap((GX+s*1.12,0,GZ), (GX+s*1.12,1.42,GZ), .040, .034) for s in (-1,1)]+[cap((GX-1.28,1.30,GZ), (GX+1.28,1.30,GZ), .030)]+[cap((GX+s*1.12,1.0,GZ), (GX+s*.90,1.29,GZ), .018) for s in (-1,1)]+[cap((GX+s*1.12,.34,GZ-.30), (GX+s*1.12,.0,GZ-.0), .02) for s in ()], tre, 'wood', res=.45)
W.add([ring((GX+k*.68+t*.20,1.30,GZ), .036, .008, axis='x') for k in (-1,0,1) for t in (-1,1)], '#f6ecd0', res=.25); [W.block(GX+s*1.12, GZ, .08) for s in (-1,1)]; W.mark('gian', GX, 1.30, GZ); W.clear(GX-1.2, GX+1.2, GZ-.35, GZ+.2)
climb(W, line((GX-1.22,1.38,GZ), (GX-.80,1.38,GZ), 2)+line((GX-1.14,1.2,GZ+.02), (GX-1.12,.2,GZ+.02), 5), .10, '#f5b83c', n=2); climb(W, line((GX+1.14,1.38,GZ), (GX+1.13,.7,GZ+.02), 4), .10, '#f08ab0', n=2)
# thuyền ba lá neo sau cầu, hoa súng
def thuyen(x, z, yaw, s=1.0, c=('#3c86ac', '#e8c088')):
    pr = [(-1,.00,.34), (-.72,.20,.17), (-.3,.29,.10), (.3,.29,.10), (.72,.20,.17), (1,.00,.34)]; V_, F_ = [], []
    for t, w, y in pr: V_ += [(t*.95,y+.13,-w-.02), (t*.92,y-.10,-w*.55), (t*.92,y-.10,w*.55), (t*.95,y+.13,w+.02), (t*.90,y+.10,w*.9), (t*.86,y-.05,w*.45), (t*.86,y-.05,-w*.45), (t*.90,y+.10,-w*.9)]
    for i in range(5):
        for k in range(8): a, b = i*8+k, i*8+(k+1) % 8; F_.append((a, b, b+8, a+8))
    F_ += [tuple(range(8)), tuple(range(47, 39, -1))]
    a = math.radians(yaw); Q = [(x+s*(p[0]*math.cos(a)+p[2]*math.sin(a)), -.16+s*(p[1]-.02), z+s*(-p[0]*math.sin(a)+p[2]*math.cos(a))) for p in V_]
    col = lambda P, n: np.where((P[:,1] > -.16+s*.26)[:,None], hexrgb('#f0d8a8'), hexrgb(c[0])); W.mesh(Q, F_, col, 'wood'); W.mesh(Q, [f[::-1] for f in F_], c[1], 'wood')
    W.add([box((q,.16,0), .05,.014,.26,.01) for q in (-.35,.35)], '#d8a060', 'wood', at=(x,-.16,z), yaw=yaw, scale=s, res=.4); W.add([cap((-.7,.26,.10), (.75,.42,-.16), .016), box((.86,.44,-.18), .13,.012,.045,.01,(0,20,8))], '#c08850', 'wood', at=(x,-.16,z), yaw=yaw, scale=s, res=.4)
thuyen(1.62, -2.35, 62, .98); cone_hat(W, 1.60, .05, -2.30, .19)
def sung(x, z, s=1.0, hoa=None):
    W.add([cyl((x,-.158,z), (x,-.148,z), .15*s, .16*s, n=14)], lambda P, n: mix('#3f9c64', '#8cd07c', ss(nz3(P, 9), -.4, .5)), 'foliage', res=.6)
    if hoa: W.add([ell((x+.045*s*math.cos(a),-.10,z+.045*s*math.sin(a)), .024*s,.055*s,.024*s,(math.degrees(math.sin(a))*.5,0,-math.degrees(math.cos(a))*.5)) for a in np.arange(0,6.2,1.25)], hoa, res=.25); W.add([ball((x,-.09,z), .024*s)], YE, res=.3)
for x, z, s, h in ((1.0,-1.15,1.0,'#f58ab8'), (2.3,-1.35,1.1,None), (2.05,-3.7,1.2,'#ffffff'), (1.1,-3.5,1.0,None), (1.05,1.75,1.1,'#f58ab8'), (2.25,1.65,1.0,None), (1.5,-4.9,1.3,'#f58ab8'), (2.35,2.3,1.1,'#ffffff')): sung(x, z, s, h)
for x, z in ((.48,-1.5), (2.92,-1.7), (.45,-3.3), (3.0,-3.4)) : reeds(W, x, z, 7, .62, y=.0)
W.add([cap((K0-.5,.42,-6.2), (BC,.62,-6.2), .05), cap((BC,.62,-6.2), (K1+.5,.42,-6.2), .05)]+[cap((x,-.5,-6.2+s*.22), (x,.95,-6.2-s*.12), .03) for x in (1.05,2.35) for s in (-1,1)]+[cap((K0-.5,.98,-6.3), (K1+.5,.98,-6.3), .022)], tre, 'wood', res=.4)      # cầu khỉ phía xa
# trâu mẹ nằm nhai cỏ bên bờ kia
TM = lambda P, n: mix('#7c6664', '#c4aca4', ss(n[:,1]*.7+n[:,2]*.4+nz3(P, 9)*.2, -.5, .9))
W.clay([([ell((0,.34,0), .62,.34,.36), ell((.42,.42,.02), .32,.27,.28), ell((-.42,.33,0), .30,.29,.33), cap((.60,.50,.06), (.84,.62,.14), .17,.14), ell((.95,.66,.19), .19,.165,.165), ell((1.06,.57,.27), .125,.095,.115), cap((.30,.10,.30), (.62,.07,.36), .085,.07), cap((-.38,.10,.30), (-.10,.07,.40), .10,.07)], TM), ([ell((1.10,.55,.32), .092,.068,.075)], '#f0dccc'), ([ell((.76,.70,.26), .13,.045,.05,(0,30,20)), ell((1.06,.74,.02), .11,.045,.05,(0,-30,-20))], TM)], (4.55, 0, -2.15), yaw=-28, voxel=.028, tris=1900) if 0 else None
def trau(x, z, yaw, s=1.0):
    A = dict(at=(x,0,z), yaw=yaw, scale=s)
    W.add([ell((0,.36,0), .60,.33,.34), ell((.40,.42,.04), .33,.29,.29), ell((-.42,.35,0), .31,.29,.32), cap((.55,.50,.08), (.74,.62,.22), .19,.155), ell((.78,.66,.30), .165,.155,.150), cap((.30,.08,.30), (.66,.06,.40), .080,.060), cap((-.42,.09,.28), (-.06,.06,.42), .10,.062), ell((.55,.665,.27), .115,.050,.030,(0,0,-10)), ell((1.01,.665,.27), .115,.050,.030,(0,0,10))], TM, 'prop', res=.6, **A)
    W.add([ell((.78,.555,.415), .118,.082,.075)], '#f0dccc', res=.55, **A); W.add([ell((.78+t*.040,.575,.484), .013,.010,.008) for t in (-1,1)], '#7a5250', res=.32, **A)
    W.add([ell((.78+t*.074,.690,.434), .024,.030,.014) for t in (-1,1)], '#33283a', res=.42, **A); W.add([ball((.78+t*.074+.008,.702,.448), .008) for t in (-1,1)], '#ffffff', res=.3, **A)
    for t in (-1, 1): W.add([q for q in tube([(.78+t*.075,.775,.27), (.78+t*.20,.825,.24), (.78+t*.32,.90,.20), (.78+t*.37,1.01,.16), (.78+t*.33,1.10,.12)], .042, .014)], lambda P, n: mix('#6a5656', '#f0dcb8', ss(P[:,1], .84*s, 1.08*s)), res=.45, **A)
    W.add([ring((.66,.555,.17), .165, .020, axis='z')], '#e8604c', res=.42, **A) if 0 else None
    W.add(tube([(-.70,.42,.05), (-.82,.30,.14), (-.80,.10,.22)], .022, .014)+[ell((-.79,.07,.23), .035,.05,.03)], TM, res=.35, **A)
    W.block(x, z, .85*s, .45*s, yaw=yaw); W.clear(x-.8, x+.9, z-.5, z+.5)
trau(5.0, -1.95, 0, .98); W.block(3.98, -.15, .38); W.block(-.8, .66, .43)
W.add([ell((6.02+.06*k,.05,-1.62+.05*(k%2)), .07,.05,.05) for k in range(4)], '#8cd058', 'foliage', res=.32)
lua(3.75, 8.0, -7.2, -3.2, seed=4); lua(-5.4, -.2, -4.4, -2.7, sx=.40, seed=5)
nha(-3.7, -7.0, 3.4, '#fff0d0', '#3c80a6'); nha(5.6, -10.0, 3.0, '#d8ece8', '#e08a5c', '#fff4dc')
bam(W, -6.0, -3.4, 1.05, 6); bam(W, -7.2, -4.2, 1.15, 6); bam(W, -.8, -5.6, 1.0, 5); palm(W, 3.55, -5.0, 1.15); palm(W, 7.6, -3.9, 1.05); chuoi(-5.55, -4.9, 1.1, 7, 3); chuoi(-1.55, -5.5, .95, 7, 5)
W.tree(3.2, -9.2, 1.2); W.tree(-7.9, -6.5, 1.2)
jug(W, -4.55, 0, -1.75, 1.7, '#5fa6b8'); wbasket(W, -4.75, -1.15, .22, .22, '#d8a868', fill='#f2b84c'); W.block(-4.75, -1.15, .22); W.block(-4.55, -1.75, .14); pt(W, -.72, -1.75, .19, .28, '#4a88a6', fl='#ffd85a'); shr(W, -5.0, -1.15, .46, fl='#fff0b0'); shr(W, 6.6, -1.1, .44, fl='#f8c0d0'); W.rock(3.55, -1.15, .20); W.rock(3.85, -1.05, .13)
# ═════ b · bờ cỏ bên kia: guồng nước, chiếu cói, chõng nước chè dưới tán cây
W.zone('b'); W.water(-3.4, 4.6, -4.6, -3.35, y=-.12, shore=.7)
for a in np.arange(-3.6, 4.8, .62): W.add([ell((a,-.0,-3.12+.05*math.sin(a*7)), .20,.10,.12)], lambda P, n: mix('#94a4b0', '#e4e8e4', ss(n[:,1], -.2, .9)), 'stone', res=.36)
QX, QZ = 1.55, -3.85      # giá đỡ guồng nước
W.add([cap((QX+s*.55,-.4,QZ+t*.34), (QX,1.34,QZ+t*.34), .045) for s in (-1,1) for t in (-1,1)]+[cap((QX,1.34,QZ-.42), (QX,1.34,QZ+.42), .055)], tre, 'wood', res=.45); W.mark('guongnuoc', QX, 1.34, QZ)
W.add([cap((QX+1.0,2.12,QZ+.0), (QX+3.0,1.75,QZ+.25), .055)]+[cap((QX+1.55,.0,QZ+.06), (QX+1.55,2.0,QZ+.06), .032), cap((QX+2.75,.0,QZ+.2), (QX+2.75,1.78,QZ+.2), .032)], tre, 'wood', res=.4)
CHX, CHZ = -.35, -1.35; W.box((CHX,.012,CHZ), (3.0,.022,1.35), lambda P, n: mix('#f0dca0', '#e8785c', (np.abs(np.abs(P[:,0]-CHX)-1.32) < .07)*.8+(np.sin((P[:,2])*46) > .5)*.12), 'prop'); W.clear(CHX-1.55, CHX+1.55, CHZ-.72, CHZ+.72)
chong(2.75, -1.75, 1.15, .52, .34, 'chongche'); jug(W, 2.45, .36, -1.82, 1.25, '#5fa6b8'); W.add([cyl((2.68+.14*k,.36,-1.68), (2.68+.14*k,.42,-1.68), .036, .044) for k in range(3)], CR, res=.4)
W.add([ell((3.08,.47,-1.84), .15,.115,.115)], lambda P, n: mix('#2f8a54', '#9cd46c', (np.sin(np.arctan2(P[:,1]-.47, P[:,2]+1.84)*7+nz3(P, 9)) > .2)*.8), res=.6)
tree_x, tree_z = -3.55, -2.75
W.tree(tree_x, tree_z, 1.35); W.tree(4.75, -2.7, 1.25); chuoi(3.75, -4.95, 1.15, 7, 8); palm(W, -5.0, -5.6, 1.15); bam(W, -5.6, -4.2, 1.1, 6); palm(W, 5.9, -5.0, 1.1)
W.add([cap((tree_x+.55,1.55,tree_z+.42), (tree_x+.55,1.0,tree_z+.42), .010), cap((tree_x+1.0,1.55,tree_z+.42), (tree_x+1.0,1.0,tree_z+.42), .010)], CR, res=.3) if 0 else None
lua(-3.4, 3.0, -8.4, -5.5, sx=.42, seed=7, chin=.8); nha(-1.9, -10.4, 3.6, '#fbe4c8', '#458a88')
W.fence(-6.2, -2.0, -4.4, -2.0, 'bamboo'); pt(W, 1.95, -1.05, .17, .26, '#3f8fa8', fl='#f29eb6') if 0 else None; shr(W, -4.75, -1.0, .46, fl='#f8c0d0'); shr(W, 4.35, -1.05, .46, fl='#fff0b0'); wbasket(W, 1.75, -2.35, .20, .22, '#d8a868', fill='#8cd058'); W.block(1.75, -2.35, .2); cone_hat(W, 1.45, .0, -1.95, .22) if 0 else None
for x, z in ((-2.9,-3.1), (3.4,-3.15), (-.6,-3.1)): reeds(W, x, z, 7, .6, y=0)
W.block(-1.99, -.68, .36)
W.rock(-2.75, -2.3, .17)
# ═════ c · bờ ruộng: ao vịt, lán vịt, cây rơm, bù nhìn
W.zone('c'); gia_sach(W, 1.05, -1.55, wood_=('#c8a060', '#94703c'), kieu='tre')
W.water(-4.7, -2.05, -3.15, -2.0, y=-.12, shore=.6); W.block(-3.35, -2.55, 1.5, .75)
for k in range(15): a = 2*math.pi*k/15; W.add([ell((-3.38+1.62*math.cos(a), .02, -2.58+.86*math.sin(a)), .17,.09,.12)], lambda P, n: mix('#a4b0b8', '#ece8dc', ss(n[:,1], -.2, .9)), 'stone', res=.36)
vit(-3.95, -.17, -2.35, 1.25, 60, '#f8c850', '#ffe890'); vit(-3.3, -.17, -2.6, 1.35, -35); vit(-2.6, -.17, -2.75, 1.15, -60, '#f8c850', '#ffe890'); vit(-2.05, .0, -1.55, 1.3, 40, '#f8c850', '#ffe890') if 0 else None
LX, LZ = -3.45, -4.35      # lán vịt lợp rạ
W.box((LX,.42,LZ), (2.5,.07,1.15), '#d8a870', 'wood'); W.add([cap((LX+sx*1.15,0,LZ+sz*.5), (LX+sx*1.15,1.32 if sz > 0 else 1.15,LZ+sz*.5), .042) for sx in (-1,0,1) for sz in (-1,1)], tre, 'wood', res=.42)
W.add([cap((LX-1.16+.29*k,.44,LZ-.52), (LX-1.16+.29*k,.86,LZ-.52), .022) for k in range(9)]+[cap((LX-1.2,.86,LZ-.52), (LX+1.2,.86,LZ-.52), .024)], tre, 'wood', res=.35); W.add([cap((LX-1.2,.62,LZ+.56), (LX+1.2,.62,LZ+.56), .022)], tre, 'wood', res=.4); W._roof(LX-1.55, LX+1.55, LZ+.95, LZ-.9, 1.34, 2.15, 'x', .2, 'thatch', '#ffffff', ridge='#d0a458'); W.block(LX, LZ, 1.3, .65)
W.add([ell((LX-.62,.50,LZ+.12), .24,.07,.18), ell((LX+.52,.50,LZ+.1), .26,.07,.18)], '#f0cc6c', res=.42); W.add([ell((LX+.52+.09*k,.575,LZ+.12+.03*(k%2)), .042,.055,.042) for k in (-1,0,1)], '#fffaf0', res=.4); vit(LX-.62, .53, LZ+.12, 1.2, 25); W.box((LX+1.62,.17,LZ+.72), (.5,.04,1.0), '#d8a870', 'wood', rot=(22,0,0))
RX, RZ = 4.05, -3.05      # cây rơm
W.add(lathe(curve([(0,0), (.80,0), (.96,.30), (.90,.78), (.64,1.28), (.30,1.70), (.07,1.90), (0,1.92)], 3), (RX,0,RZ)), lambda P, n: mix('#f0c468', '#fff0b8', ss(n[:,1]*.5+n[:,0]*-.4+n[:,2]*.4, -.5, .9)), 'wood', 'thatch', res=.8); W.add([cap((RX,1.8,RZ), (RX,2.32,RZ), .040, .03)], '#b88858', 'wood', res=.42); W.add([ell((RX,1.97,RZ), .15,.06,.15)], '#e8bc5c', 'wood', res=.4); W.block(RX, RZ, .98); W.clear(RX-1.1, RX+1.1, RZ-1, RZ+1.1)
W.add([ell((RX-.85+.32*k,.05,RZ+.98+.06*(k%2)), .22,.05,.12) for k in range(6)], '#f4d47c', res=.36); W.add([cap((RX-1.05,.02,RZ+.98), (RX-.62,1.25,RZ+.86), .020), cap((RX-.62,1.25,RZ+.86), (RX-.55,1.45,RZ+.84), .012)], '#a8744c', 'wood', res=.4)
BNX, BNZ = 5.75, -3.5      # bù nhìn đội nón
W.add([cap((BNX,0,BNZ), (BNX,1.5,BNZ), .035), cap((BNX-.55,1.12,BNZ), (BNX+.55,1.18,BNZ), .028)], '#b88858', 'wood', res=.42); W.add([box((BNX,.95,BNZ+.02), .24,.30,.10,.06), cap((BNX-.18,1.14,BNZ+.02), (BNX-.48,1.10,BNZ+.02), .09), cap((BNX+.18,1.15,BNZ+.02), (BNX+.48,1.17,BNZ+.02), .09)], lambda P, n: mix('#3f86b8', '#f0e8d0', (np.sin(P[:,1]*40) > .55)*.7), res=.55); W.add([ball((BNX,1.42,BNZ+.02), .155)], '#f8dca0', res=.5); cone_hat(W, BNX, 1.50, BNZ, .32); W.add([ball((BNX+s*.055,1.43,BNZ+.17), .017) for s in (-1,1)], '#4a3848', res=.35)
lua(.1, 7.6, -7.4, -3.75, sx=.40, seed=9, chin=.9); lua(-7.0, .0, -8.6, -5.9, sx=.44, seed=10, chin=.5)
nha(-1.2, -10.0, 3.6, '#fff0d0', '#3c80a6'); bam(W, 7.6, -2.8, 1.05, 6); palm(W, -5.9, -4.4, 1.15); palm(W, 7.2, -5.6, 1.1); chuoi(5.5, -4.4, 1.05, 7, 12); W.tree(-6.6, -3.0, 1.15)
wbasket(W, -1.62, -2.35, .20, .18, '#d8a868', fill='#fffaf0'); W.block(-1.62, -2.35, .2); W.fence(-6.4, -1.9, -5.0, -1.9, 'bamboo'); shr(W, -4.9, -1.0, .42, fl='#fff0b0'); shr(W, 5.55, -1.0, .44, fl='#f8c0d0'); pt(W, 3.1, -2.35, .19, .28, '#4a88a6', fl='#f58ab8')
W.zone('all', 0); forest_dry(W, .9, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
