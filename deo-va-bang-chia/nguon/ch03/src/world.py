# Chương 3 · Vua Tí Hon đi biển.  a: bến tàu, kho lưới, hải đăng sọc (x -12) · b: eo biển, đáy cát lộ ra khi nước rút (x 0) · c: đảo Ba Cây Dừa, xác tàu cũ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from worldlib import _sbox
W = World('/home/user/book/ch03', zones=dict(a=-12, b=0, c=12), theme='coast', seed=303, path='board', theme_over=dict(waterCol=['#5cb0d0', '#8ccee4', '#4498c0', '#dcf4f6'], density=.62))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, WD, WD2 = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#e2b886', '#c49464'
def s1(x, a, b): t = min(1, max(0, (x-a)/(b-a))); return t*t*(3-2*t)
# ── mặt đất: hai bờ, giữa là eo biển sâu nửa mét, sau lưng là biển. chapter-script.js chép lại đúng hàm này (day)
def zb(x): return -2.0-1.2*(1-s1(x,-14.4,-13.4))-3.0*(1-s1(x,-19,-16.5))-1.7*s1(x,6.5,8.5)-2.6*s1(x,16.5,19)
def dat(x, z):
    side = max(1-s1(x,-4.9,-3.4), s1(x,3.4,4.9)); back = s1(z, zb(x)-1.5, zb(x)); land = side*back; bed = -.50-.70*s1(-z,2.6,7.5); return bed*(1-land)
_h0 = W.h
def h(x, z):
    w_, W.waters = W.waters, []; y = _h0(x, z); W.waters = w_; d = dat(x, z); k = 1+d/max(.5,.50+.70*s1(-z,2.6,7.5)); return d+y*max(0, k)
W.h = h; W.insea = lambda wx, m=0: -4.55 < wx < 60
W._sea0 = (-44, 44, -70, 6.0, -.10, .1)
_t0 = W._terrain
def terr():
    _t0(); ob = W.terr; P = K(V(ob)); ca = ob.data.color_attributes['Col']; c = np.zeros(len(P)*4, np.float32); ca.data.foreach_get('color_srgb', c); c = c.reshape(-1,4)[:,:3]
    dd = np.array([dat(float(p[0]), float(p[2])) for p in P]); q = nz3(P*np.array([1,0,1]), .5, 7); x, z = P[:,0], P[:,2]
    near = np.array([dat(float(p[0]), float(p[2])-1.1) for p in P]); k = np.clip(ss(-dd, -.02, .06)+ss(-near, .05, .35)+ss(x+.5*q, 2.6, 3.4)+ss(x+.4*q, -6.0, -5.0), 0, 1)
    sand = mix('#e9d2a4', '#f6e4bc', ss(q, -.5, .6)); rp = np.sin(z*5.2+x*.8+1.6*q)*.5+.5; wet = mix(mix('#c9bca6', '#d9cdb4', ss(q, -.4, .6)), '#9fb0ae', rp**4*.75); sand = mix(sand, wet, ss(-dd, .10, .34)); sand = mix(sand, '#8fb4ac', ss(-dd, .62, 1.1)); W._col(ob, mix(c, sand, k))
W._terrain = terr
# lá, bụi nhẹ
def shr(x, z, s=.4, fl=None, c=('#3f9454', '#a8dc62')):
    y = W.h(W.x0+x, z); W.add([ell((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s) for k in range(3)], lambda P, nn: mix(c[0], c[1], ss(nn[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.24); W.clear(x-s, x+s, z-s*.6, z+s*.6); W.block(x, z, s*.62)
    if fl: q = [W.rs.uniform(.45,.95) for _ in range(8)]; dots(W, [(x+math.cos(math.pi*(k+.5)/8)*q[k]*s, y+(.57+.5*math.sin(math.pi*(k+.5)/8)*q[k])*s, z+.50*s-.16*s*q[k]) for k in range(8)], .046, fl)
def dua(x, z, s, lean, zl=0.0, qua=3):      # cây dừa nghiêng: thân cong có vòng, tán lá rủ, chùm dừa
    y0 = W.h(W.x0+x, z); p = [(x+lean*t*t, y0-.08+2.55*s*t, z+zl*t*t) for t in np.linspace(0, 1, 8)]
    W.add([cyl(p[i], p[i+1], (.150-.009*i)*s, (.122-.009*i)*s, n=12) for i in range(7)], lambda P, n: mix('#a47c60', '#e0bc90', ss(n[:,0]*.5+n[:,2]*.4+np.sin(P[:,1]*20/s)*.4, -.5, .8)), 'wood', res=.5); T0 = p[-1]; V_, F_ = [], []
    for k in range(9):
        a = 2*math.pi*k/9+.3; L = (1.25+.22*(k % 3))*s; dx, dz = math.cos(a), math.sin(a); o = len(V_)
        for i in range(7): t = i/6; q = L*t; yy = T0[1]+.40*s*math.sin(t*2.2)-.80*s*t*t; w = .23*s*math.sin(math.pi*min(1, .12+t*.88))**.7; V_ += [(T0[0]+dx*q-dz*w, yy-.09*s, T0[2]+dz*q+dx*w), (T0[0]+dx*q, yy+.05*s, T0[2]+dz*q), (T0[0]+dx*q+dz*w, yy-.09*s, T0[2]+dz*q-dx*w)]
        for i in range(6): c = o+i*3; F_ += [(c, c+1, c+4, c+3), (c+1, c+2, c+5, c+4)]
    W._two(V_, F_, lambda P, n: mix('#3f9c5c', '#b0e070', ss(np.hypot(P[:,0]-T0[0]-W.x0, P[:,2]-T0[2])/(1.35*s)+nz3(P, 4)*.2, 0, 1)))
    for k in range(qua): W.ball((T0[0]+math.cos(k*2.1+.7)*.16*s, T0[1]-.13*s, T0[2]+math.sin(k*2.1+.7)*.16*s), .115*s, '#c08a58', bake=False, res=.4)
    W.clear(x-.25, x+.25, z-.25, z+.25); W.block(x, z, .17*s)
def day(p, r=.016, c='#e8cc98'): W.add(tube(p, r), c, res=.3)
def coc(x, z, h=.62, r=.085, y=None):      # cọc buộc thuyền
    y = W.h(W.x0+x, z) if y is None else y; W.add([cyl((x,y-.25,z), (x,y+h,z), r, r*.94, n=14)], '#c49464', 'wood', res=.7); W.add([cyl((x,y+h-.03,z), (x,y+h+.035,z), r*1.16, r*1.0, n=14)], CR, res=.7); W.add([ring((x,y+h*.62+.035*k,z), r*1.10, .016, n=12) for k in range(2)], '#e8cc98', res=.5); W.block(x, z, r+.03)
def da(x, z, r, y=None, c='#d8d4c8'): W.clay([([ell((0,r*.32,0), r, r*.62, r*.85), ell((r*.62,r*.12,r*.2), r*.55,r*.42,r*.5), ell((-r*.6,r*.10,r*.15), r*.5,r*.36,r*.5)], lambda P, n: mix('#94a9bc', c, ss(n[:,1]+nz3(P,3/r)*.5, -.6, .6)))], (x, W.h(W.x0+x,z) if y is None else y, z), voxel=r*.10, tris=420)
def saobien(x, z, s, c): y = W.h(W.x0+x, z); W.add(extr(star(.15*s,.068*s), .040*s, (0,0,0), (-90,0,0)), lambda P, n: mix(c, '#fff2dc', ss(n[:,1], .2, 1)*.25), at=(x,y+.022,z), yaw=x*70, res=.5); dots(W, [(x+.07*s*math.sin(a),y+.052*s,z+.07*s*math.cos(a)) for a in np.linspace(0,6.28,6)[:-1]], .016*s, CR)
def oc(x, z, s, c): y = W.h(W.x0+x, z); W.add([ell((x,y+.03*s,z), .085*s,.050*s,.070*s), cyl((x+.03*s,y+.05*s,z), (x+.17*s,y+.075*s,z), .050*s, .006, n=10)], c, res=.45)
def rong(x, z, s, c=('#3f9474','#8cd08c')):
    y = W.h(W.x0+x, z)
    for k in range(5): a = (k-2)*.32; W.add(tube([(x+math.sin(a)*.42*s*t+.05*math.sin(t*6+k)*s, y+(.02+.05*math.sin(t*3))*s, z+math.cos(a)*.46*s*t) for t in np.linspace(0,1,6)], .024*s, .010*s), c[k % 2], res=.3)
def phaonho(x, y, z, r, c): W.add(ell((x,y,z), r), lambda P, n: np.where((np.abs(P[:,1]-y) < r*.22)[:,None], hexrgb(CR), hexrgb(c)), res=.45)
def thung(x, z, s, c, yaw=0, y=0): W.add(box((0,s*.45,0), s/2,s*.45,s*.42,.02), c, 'wood', at=(x,y,z), yaw=yaw, res=.6); W.add([box((0,s*k,s*.425), s/2+.008,s*.055,.014,.005) for k in (.12,.45,.78)], mix(c, '#fffaf0', np.array([.45]))[0] if 0 else '#fff2dc', at=(x,y,z), yaw=yaw, res=.4)
# ═════ a · bến tàu
W.zone('a'); W.clear(-1.75, 5.4, -2.4, -.02)
W.room(-3.35, -.80, 2.9, 1.95, 2.05, wall=('clapboard', '#cfe6e4'), floor=('deck', '#f6dcb8'), rtype='gable', roof=('tiles', '#e88a74'), rh=3.10, posts='#fffaf0', beam='#fffaf0', side=.55, fy=.06, oh=.34); W.sign('Kho Lưới', (-3.35, 2.10, -.58), 1.24, .30, bg='#3f8fa8'); X, F, ZB = -3.35, .06, -2.75
W.shelf(X-.90, -2.55, .86, 1.45, .32, 3, '#ecc79c', 'boxes'); W.shelf(X+.96, -2.55, .74, 1.45, .32, 3, '#ecc79c', 'cloth')
for i in range(9): day([(X-.44+.11*i, 1.72, ZB+.10), (X-.44+.11*i+.02, 1.2, ZB+.14), (X-.44+.11*i, .72+.10*math.sin(i*1.1), ZB+.16)], .007, '#f6e0b4')
for j in range(8): day([(X-.44+.11*i, 1.66-.12*j-.04*math.sin(i*.8), ZB+.13) for i in range(9)], .007, '#f6e0b4')
for i, c in enumerate((CO, YE, '#6cb4d8', CO, YE)): phaonho(X-.42+.21*i, .78+.06*(i % 2), ZB+.20, .062, c)
lifering(W, X-.92, 1.76, ZB+.10, .16); lifering(W, X+.96, 1.76, ZB+.10, .16, '#4a88a6'); W.barrel(X-1.02, -1.35, .20, .46, '#6cb0c0'); wbasket(W, X+.98, -1.40, .20, .24, '#d8a868', fill='#f0a08c'); W.block(X+.98, -1.40, .22); W.lantern(X+.0, 1.66, -1.25, .10, '#f0826c'); W.rug(X, -1.45, 1.5, .8, '#8cc8d0', '#fff6e6', '#f6b46c', y=.062)
for k in range(3): day([(X-1.30, .10+.03*k, -1.95), (X-1.12,.10+.03*k,-1.85), (X-1.0,.10+.03*k,-1.98), (X-1.15,.10+.03*k,-2.10), (X-1.30,.10+.03*k,-1.95)], .018)
# hải đăng sọc xanh trắng trên mỏm đá
LX, LZ = -.62, -5.4; da(LX, LZ+.05, 1.15, -.62); da(LX+1.05, LZ+.55, .55, -.55); da(LX-1.1, LZ+.5, .5, -.55)
soc = lambda P, n: np.where((((P[:,1]-.2)/.52 % 2) < 1)[:,None], hexrgb('#fffaf0'), hexrgb('#4f9cba'))
W.add([cyl((LX,.02+.26*k,LZ), (LX,.02+.26*(k+1),LZ), .62-.028*k, .62-.028*(k+1), n=22) for k in range(10)], soc, 'architecture', res=1); W.add(cyl((LX,2.60,LZ), (LX,2.70,LZ), .50, n=22), CR, res=1); W.add([cap((LX+.46*math.cos(a),2.70,LZ+.46*math.sin(a)), (LX+.46*math.cos(a),2.92,LZ+.46*math.sin(a)), .014) for a in np.linspace(0,6.28,13)[:-1]]+[ring((LX,2.92,LZ), .46, .016, n=22)], '#e8604c', res=.35); W.add(cyl((LX,2.70,LZ), (LX,3.12,LZ), .27, n=16), '#ffe9a0', 'glow', res=1); W.add([cap((LX+.28*math.cos(a),2.70,LZ+.28*math.sin(a)), (LX+.28*math.cos(a),3.12,LZ+.28*math.sin(a)), .016) for a in np.linspace(0,6.28,9)[:-1]], CR, res=.3); W.add(cyl((LX,3.12,LZ), (LX,3.56,LZ), .42, .03, n=20), '#e8705c', 'roof', res=1); W.ball((LX,3.60,LZ), .065, YE)
W.add(box((LX,.40,LZ+.60), .17,.32,.05,.05), '#3c80a6', res=.6); W.add([box((LX,1.30,LZ+.555), .09,.13,.03,.03), box((LX,2.05,LZ+.47), .08,.11,.03,.03)], '#8cc8e0', res=.5)
# cầu tàu gỗ
W.pier(1.10, 2.26, -4.9, -1.55, .10); W.block(1.68, -3.4, .62, 1.75); coc(.92, -2.2); coc(2.44, -2.2); coc(2.44, -4.7, .62, .085, -.1); coc(.92, -4.7, .62, .085, -.1)
W.add([cap((.92,.46,-2.2), (.92,.46,-4.7), .012)], '#e8cc98', res=.3); W.cyl((1.0,.10,-4.55), .030, 1.5, CR, prof='trim'); W.mesh([(1.02,1.56,-4.55),(1.02,1.24,-4.55),(1.48,1.42,-4.52)], [(0,1,2)], CO, 'trim', flip_to=(0,0,1), bake=False)
W.sign('Bến Dừa', (4.35, 1.42, -1.55), 1.10, .32, bg='#e87a64', post=True)
# đồ trên bến: thùng gỗ vua đứng lên, thùng phuy, cuộn thừng, giỏ, neo
thung(3.05, -1.00, .46, '#d8a878', 8); W.block(3.05, -1.00, .27); W.deck(2.82, 3.28, -1.21, -.79, .43); W.barrel(5.35, -1.35, .24, .56, '#6cb0c0'); 
for k in range(4): W.add(ring((-1.12,.045+.05*k,-1.62), .20-.012*k, .032, n=16), '#e8cc98', res=.5)
W.block(-1.12, -1.62, .25); W.add([cap((.18,.02,-1.80), (.18,.56,-1.88), .030), cap((.02,.47,-1.86), (.34,.47,-1.86), .024), tube([(-.12,.20,-1.76),(-.04,.06,-1.75),(.18,.02,-1.76),(.40,.06,-1.75),(.48,.20,-1.76)], .032), ring((.18,.62,-1.88), .060, .018, axis='z', n=12)], '#5a88a4', res=.6); W.block(.18, -1.82, .30, .1)

for x in (-1.72, 4.62): W.lamp(x, -1.62, 1.75, '#4f7a8c')
W.bunting((-1.72,1.70,-1.55), (4.62,1.70,-1.55), 16, .30)
shr(-5.35, -1.15, .46, '#f8c0d0'); shr(-6.4, -1.5, .50, '#fff0b0'); da(-.35, -2.15, .22); W.fence(-8.6, -1.9, -5.9, -1.9, 'rope'); dua(-6.7, -2.6, 1.0, -.5); dua(5.75, -2.10, .92, .55); W.tree(-9.2, -3.9, 1.05); W.tree(-7.6, -4.6, 1.2); W.tree(-11.2, -5.0, 1.2)
W.house(-8.3, -2.7, w=2.3, d=2.0, wh=1.7, rh=2.7, axis='x', wall=('plaster', '#fff2dc'), roof=('tiles', '#5fb4ac')); W.window(-8.8, 1.0, -2.7, .55, .6, shutters='#e0895c'); W.door(-7.9, -2.7, .62, 1.4, '#3c80a6')
# ═════ b · eo biển: bờ trái là bến, bờ phải là mép đảo, đáy có sao biển, ốc, rong chờ nước rút
W.zone('b')
coc(-4.40, -2.15, .60); thung(-6.95, -1.62, .44, '#e8c490', 12); W.block(-6.95, -1.62, .3); da(-4.05, -2.2, .30, -.35); da(4.1, -2.35, .34, -.4); da(-3.9, 1.85, .26, -.22); da(4.25, 1.75, .30, -.18); da(3.75, 2.1, .18, -.30)
dua(6.75, -1.55, 1.02, -.62, .1); shr(7.7, -1.9, .40, '#f8c0d0', ('#3f9c74','#b4e07c')); W.sign('Đảo Ba Cây Dừa', (5.45, .98, -1.90), 1.46, .30, bg='#3f8fa8', post=True)
for x, z, s, c in ((-1.5,.75,1.0,'#f0907c'), (.9,1.15,.85,'#f6b85c'), (2.5,.55,1.0,'#f29eb6'), (-2.7,-2.5,.9,'#f6b85c'), (1.3,-2.7,1.0,'#f0907c'), (-.35,-2.9,.7,'#b49cdc'), (3.2,-1.6,.8,'#f0907c')): saobien(x, z, s, c)
for x, z, s, c in ((-.6,1.3,1.1,'#fbe2c4'), (1.75,.35,1.0,'#f6c4b4'), (-2.35,.45,1.0,'#fbe2c4'), (.35,-2.35,1.1,'#e8d0f0'), (2.9,-2.4,1.0,'#fbe2c4'), (-1.4,-2.0,.9,'#f6c4b4'), (.1,.62,.8,'#fff2dc')): oc(x, z, s, c)
rong(-3.0, -1.1, .8); rong(2.1, 1.35, .9); rong(-.9, -3.3, 1.0); rong(3.0, .9, .7); rong(1.9, -3.5, 1.1)
for x, z, w, d in ((-1.1,1.75,.70,.22), (1.5,-1.75,.80,.24), (.2,1.95,.40,.14)):      # vũng nước còn lại trên cát
    n = 18; W.mesh([(x,-.478,z)]+[(x+w*math.cos(a)*(1+.10*math.sin(3*a+x)),-.480,z+d*math.sin(a)*(1+.12*math.cos(2*a))) for a in np.linspace(0,2*math.pi,n+1)[:-1]], [(0,1+k,1+(k+1)%n) for k in range(n)], lambda P, m: mix('#a4dcea', '#74c4dc', ss(np.hypot(P[:,0]-W.x0-x,(P[:,2]-z)*2.6), 0, w)), 'distant', flip_to=(0,1,0), bake=False)
# ═════ c · đảo Ba Cây Dừa
W.zone('c')
dua(-2.75, -1.75, 1.08, -.55, .15); dua(2.30, -1.10, 1.0, .62, -.1, 2); dua(.62, -2.95, 1.18, .42, .0)
# xác tàu cũ: khung sườn, ván thủng, cột gãy có buồm rách
def tau(x, z, yaw):
    A_ = [(-1.15,.46), (-.75,.66), (-.30,.74), (.18,.72), (.62,.60), (1.02,.40)]
    W.add([tube([(dx,.02+.02*k,-w), (dx,.30,-w*1.02) if 0 else (dx,.06,-w*.9), (dx,.55,-w*1.04), (dx,1.08+.10*(k % 2),-w*.86)], .050) for k, (dx, w) in enumerate(A_)], '#a87c5c', 'wood', at=(x,-.04,z), yaw=yaw, res=.5)
    W.add([tube([(dx,.0,w*.55), (dx,.34+.06*(k % 2),w*.92)], .048) for k, (dx, w) in enumerate(A_[:5])], '#a87c5c', 'wood', at=(x,-.04,z), yaw=yaw, res=.5)
    for r, (y, i0, i1) in enumerate(((.18,0,5), (.42,0,5), (.66,1,5), (.90,0,3))):
        for i in range(i0, i1):
            (x0, w0), (x1, w1) = A_[i], A_[i+1]
            if (r, i) in ((1,2), (2,3)): continue
            W.add(_sbox(((x0+x1)/2, y, -(w0+w1)/2*1.03), math.hypot(x1-x0, w1-w0)/2+.03, .098, .022, (0, math.degrees(math.atan2(w1-w0, x1-x0)), 0)), '#dcae7c' if (r+i) % 2 else '#cf9c6c', 'wood', at=(x,-.04,z), yaw=yaw, res=.5)
    W.add([tube([(1.02,.0,-.30), (1.42,.35,-.10), (1.62,.95,0), (1.78,1.32,0)], .066), cap((-.1,.0,-.1), (-.34,2.25,-.2), .058, .045), cap((-.95,1.72,-.24), (.42,1.92,-.14), .030)], '#a87c5c', 'wood', at=(x,-.04,z), yaw=yaw, res=.5)
    V_ = [(-.90+1.26*i/6, 1.70+.034*i-(1.05-.32*(i % 2)-.10*(i % 3))*j/4, -.19+.12*math.sin(j*.8)*math.sin(i*.9+.4)) for j in range(5) for i in range(7)]; F_ = [(j*7+i, j*7+i+1, (j+1)*7+i+1, (j+1)*7+i) for j in range(4) for i in range(6)]
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); V2 = [(x+a*c+b*s, y-.04, z-a*s+b*c) for a, y, b in V_]; W._two(V2, F_, lambda P, n: np.where((((P[:,1]) / .26 % 2) < 1)[:,None], hexrgb('#fff6e2'), hexrgb('#f2a894')))
    W.clear(x-1.4, x+1.7, z-.9, z+.9); W.block(x, z-.1, 1.35, .62, yaw)
tau(4.05, -2.55, -14); W.barrel(5.35, -1.30, .23, .52, '#6cb0c0'); thung(-4.35, -1.55, .42, '#e8c490', 16); W.block(-4.35, -1.55, .28); wbasket(W, -4.80, -1.05, .17, .18, '#d8a868', fill='#f0a08c'); W.block(-4.8, -1.05, .19)
da(-1.35, -3.15, .34); da(1.75, -3.05, .26); da(5.9, -2.0, .32); da(-3.7, -2.75, .28)
shr(-1.95, -2.55, .42, '#f8c0d0', ('#3f9c74','#b4e07c')); shr(1.45, -2.55, .38, '#fff0b0', ('#3f9c74','#b4e07c')); shr(5.95, -1.25, .40, '#f8c0d0', ('#3f9c74','#b4e07c')); shr(-5.6, -2.0, .44, '#fff0b0', ('#3f9c74','#b4e07c')); dua(7.4, -2.8, 1.0, .5)
for x, z, s, c in ((-1.55,.02,.8,'#f0907c'), (3.25,-.28,.75,'#f6b85c'), (-3.4,-.35,.7,'#b49cdc')): saobien(x, z, s, c)
for x, z, s, c in ((1.95,-.15,1.0,'#fbe2c4'), (-2.5,-.10,.9,'#f6c4b4'), (4.35,-.55,1.0,'#fbe2c4')): oc(x, z, s, c)
W.block(-.66, -.86, .26); W.block(-1.79, -1.12, .22); lifering(W, 5.36, .60, -1.06, .15); W.add([cap((-3.18,.02,-1.02), (-3.02,.62,-1.12), .018)], '#c49464', res=.4) if 0 else None
# ═════ xa: đảo nhỏ có cây, núi
W.zone('all', 0)
for x, z, r, c in ((-19.5,-19,4.2,('#7cc47c','#c4e484')), (-3.5,-27,5.0,('#8cc8a0','#c8e89c')), (9.5,-21,3.6,('#84c884','#c8e88c')), (24,-24,5.5,('#8cc8a0','#c8e89c'))):
    W.add([ell((x,-.5,z), r, r*.34, r*.6), ell((x+r*.5,-.5,z+.4), r*.6, r*.24, r*.42)], lambda P, n: mix(mix(c[0], c[1], ss(n[:,1]+nz3(P,.8)*.5, -.2, .9)), '#f3dfb4', ss(-P[:,1], -.28, .02)), 'distant', res=.6, bake=False)
    for k in range(3): W.tree(x+(k-1)*r*.42, z+.3*(k % 2), .95+.12*k, y=r*.24)
W.mountains('soft'); W.waters.append(W._sea0); W.decks[:0] = [[-25,25,-2.05,1.95,0], [6.5,25,-3.5,-2.05,0], [-25,-13.6,-3.2,-2.05,0], [1.9,4.2,-3.0,-2.05,0]]; W.foot.append((3.0, 30, -30, 14)); W.foot.append((-5.2, 5, -30, 14))
W.finish(bake='nobake' not in sys.argv)
