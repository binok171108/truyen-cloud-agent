# Chương 3 · Mơ sợ bóng tối.  c: vườn trăng, liễu và ao đom đóm (x -12) · a: phòng Mơ, tròn như ruột chiếc gối, mái là chiếc gối phồng (x 0) · hành lang trăng (x 3.6..8.6) · b: phòng thủ công của Mít, mái giấy gấp nếp (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
W = World('/home/user/book/ch03', zones=dict(a=0, b=12, c=-12), theme='lavender', seed=303, path='cobble', theme_over=dict(ground=['#6f9ea6','#8cb8b4','#5a8898'], far=['#6c94b8','#94b8d0'], leaf=['#3c5c90','#5680a8','#7ca8b8','#b0d0d0'], grass=['#b4dcc8','#84b8b0','#5c96a0','#446e90'], edge='#94b4b8', mount=['#7c90c8','#a0b0dc','#ccd4f0'], bark=['#54486c','#7c6478','#9c8490']))
_shr, _pt = shr, pt
def shr(W, x, z, s=.4, fl=None, c=('#3a6c84','#84bcac'), n=7): _shr(W, x, z, s, fl, c, n)
def pt(W, x, z, r=.2, h=.3, col='#4a88a6', fl=None, plant='#74b494', y=None, dark='#3a6c84'): _pt(W, x, z, r, h, col, fl, plant, y, dark)
track(W); small(W, 1.0)
CR, LV, PW, NV, YE, CO, PK, TE = '#fffaf0', '#a99ce0', '#c4cef4', '#5a76b8', '#ffd45c', '#f0826c', '#f29eb6', '#5fa8b0'
S2 = math.sqrt(.5)
def panel(p0, p1, y0, y1, col, back=True, th=.13, tex='plaster'):      # một tấm vách đứng, mặt trong quay về giữa phòng (bên trái khi đi từ p0 tới p1 là mặt trong)
    (x0, z0), (x1, z1) = p0, p1; L = math.hypot(x1-x0, z1-z0); nx, nz = -(z1-z0)/L, (x1-x0)/L
    W.mesh([(x0,y0,z0),(x1,y0,z1),(x1,y1,z1),(x0,y1,z0)], [(0,1,2,3)], col, 'architecture', tex, flip_to=(nx,0,nz))
    if back: W.mesh([(x0-nx*th,0,z0-nz*th),(x1-nx*th,0,z1-nz*th),(x1-nx*th,y1,z1-nz*th),(x0-nx*th,y1,z0-nz*th)], [(0,1,2,3)], '#b4bcec', 'architecture', tex, flip_to=(-nx,0,-nz))
    return L, nx, nz
def quilt(p0, p1, y0, y1, c0, c1, step=.34, puff=.055):      # vách chần bông: múi phồng hình quả trám
    (x0, z0), (x1, z1) = p0, p1; L = math.hypot(x1-x0, z1-z0); nx, nz = -(z1-z0)/L, (x1-x0)/L; n = max(2, round(L/step)); m = max(1, round((y1-y0)/step)); q = 5; V_, F_, C_ = [], [], []
    for j in range(m*q+1):
        for i in range(n*q+1):
            u, v = i/q, j/q; a, b = (u+v)/1.0, (u-v)/1.0; h = (abs(math.sin(a*math.pi/2+math.pi/4*0))*abs(math.sin(b*math.pi/2)))**.45 if True else 0; h = min(1, h)
            t = u/n; o = .012 + puff*h; V_.append((x0+(x1-x0)*t+nx*o, y0+(y1-y0)*v/m, z0+(z1-z0)*t+nz*o)); C_.append(h)
    w = n*q+1
    for j in range(m*q):
        for i in range(n*q): F_.append((j*w+i, j*w+i+1, (j+1)*w+i+1, (j+1)*w+i))
    C_ = np.array(C_); W.mesh(V_, F_, lambda P, n_: mix(c0, c1, ss(C_, .15, .95)), 'prop', None, smooth_=True, flip_to=(nx,0,nz), bake=False)
    pts = [(x0+(x1-x0)*t+nx*.04, y1+.02, z0+(z1-z0)*t+nz*.04) for t in np.linspace(0,1,3)]; W.add(tube(pts, .035), CR, 'trim', res=.4, bake=False)
def trangkhuyet(r, d, n=16):      # vành trăng khuyết: dải bốn cạnh giữa hai cung, có bề dày
    O = [(r*math.cos(t), r*math.sin(t)) for t in np.linspace(.62,2*math.pi-.62,n)]; I = [(r*.42+r*.70*math.cos(t), r*.70*math.sin(t)) for t in np.linspace(.98,2*math.pi-.98,n)]
    def mesh(bm):
        F = lambda *p: bm.faces.new([bm.verts.new(B(q)) for q in p])
        for a, b, c, e in zip(O[:-1], O[1:], I[1:], I[:-1]): F((*a,d),(*b,d),(*c,d),(*e,d)); F((*e,0),(*c,0),(*b,0),(*a,0)); F((*a,0),(*b,0),(*b,d),(*a,d)); F((*e,d),(*c,d),(*c,0),(*e,0))
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    return dict(mesh=mesh)
def star2(cx, cy, z, r, c, prof='prop', d=.014): W.add(extr(star(r, r*.48), d, (cx, cy, z)), c, prof, res=.5)
def seg(x0, z0, x1, z1, n, r=.1):      # vật chắn dọc một vách xiên
    for t in np.linspace(0, 1, n): W.block(x0+(x1-x0)*t, z0+(z1-z0)*t, r)
# ═════ a · phòng Mơ
W.zone('a'); FY = .06; HW = 2.62
PL = [(-3.05,-.35), (-3.05,-1.75), (-1.10,-3.70), (1.55,-3.70), (3.15,-2.45), (3.15,-.35)]      # vách: trái, xiên trái (tường sáng để in bóng sao), sau có cửa sổ trăng, xiên phải, phải
W.mesh([(-3.05,FY,-.22),(3.15,FY,-.22),(3.15,FY,-2.45),(1.55,FY,-3.70),(-1.10,FY,-3.70),(-3.05,FY,-1.75)], [(0,1,2,3,4,5)], '#f3e6d8', 'wood', 'deck', flip_to=(0,1,0)); W.deck(-3.1, 3.2, -3.7, -.14, FY); W.clear(-3.4, 3.5, -4.0, -.05)
W.add([cap((-3.2,.05,-.20), (3.3,.05,-.20), .085)], PK, 'trim', res=.5, bake=False)      # gờ thềm như viền gối
panel(PL[0], PL[1], 0, HW, PW); quilt(PL[0], PL[1], FY, .82, '#7f92d8', '#a8b8f0')
panel(PL[1], PL[2], 0, HW, '#fbf3e4', tex='plaster'); quilt(PL[1], PL[2], FY, .42, '#8f86d0', '#c0b4f2')
panel(PL[3], PL[4], 0, HW, PW); quilt(PL[3], PL[4], FY, .82, '#7f92d8', '#a8b8f0')
panel(PL[4], PL[5], 0, HW, PW); quilt(PL[4], PL[5], FY, .82, '#7f92d8', '#a8b8f0')
# vách sau có lỗ tròn: cửa sổ trăng
WX, WY, WR = .28, 1.50, .66; ZB = -3.70; bx0, bx1 = PL[2][0], PL[3][0]
def ringwall(z, d, col):
    N_ = 48; V_, F_ = [], []
    A_ = sorted(set([2*math.pi*k/N_ for k in range(N_)]+[math.atan2(y-WY, x-WX) % (2*math.pi) for x in (bx0,bx1) for y in (0,HW)])); n = len(A_)
    for a in A_:
        c, s = math.cos(a), math.sin(a); t = min((bx1-WX)/c if c > 1e-6 else 1e9, (bx0-WX)/c if c < -1e-6 else 1e9, (HW-WY)/s if s > 1e-6 else 1e9, (0-WY)/s if s < -1e-6 else 1e9)
        V_ += [(WX+WR*c, WY+WR*s, z), (WX+t*c, WY+t*s, z)]
    for k in range(n): a, b = 2*k, 2*((k+1) % n); F_.append((a, b, b+1, a+1))
    W.mesh(V_, F_, col, 'architecture', 'plaster', flip_to=(0,0,d))
ringwall(ZB, 1, PW); ringwall(ZB-.14, -1, '#b4bcec'); quilt((bx0, ZB), (WX-.78, ZB), FY, .82, '#7f92d8', '#a8b8f0'); quilt((WX+.78, ZB), (bx1, ZB), FY, .82, '#7f92d8', '#a8b8f0'); quilt((WX-.78, ZB), (WX+.78, ZB), FY, .72, '#7f92d8', '#a8b8f0')
W.add([ring((WX,WY,ZB+.02), WR+.04, .075, axis='z', n=30)], CR, 'trim', res=.36, bake=False); W.add([ring((WX,WY,ZB+.075), WR+.045, .026, axis='z', n=26)], YE, 'trim', res=.3, bake=False); W.add([cyl((WX,WY,ZB-.14), (WX,WY,ZB-.139), .01)], CR, 'trim', res=.3)
W.box((WX, WY-WR-.10, ZB+.13), (1.15,.06,.26), CR, 'trim'); vz(W, WX+.44, WY-WR-.07, ZB+.13, '#7ab8c8', '#f2b0d0', .8); W.books(WX-.42, WY-WR-.07, ZB+.13, 3, .55, lying=True)
W.add([cap((WX-1.0,2.24,ZB+.13), (WX+1.0,2.24,ZB+.13), .02)], '#d8b070', 'trim', res=.35)
def rem(xc, s):      # rèm vén một bên
    V_, F_ = [], []
    for j in range(8):
        t = j/7; pull = math.sin(min(1, t*1.5)*math.pi/2); w = .40-.20*math.sin(t*math.pi*.9); c = xc + s*.05*pull
        for i in range(11): u = i/10-.5; V_.append((c+u*w, 2.23-1.62*t, ZB+.13+.03*math.sin(i*2.1)))
    for j in range(7):
        for i in range(10): a = j*11+i; F_.append((a, a+11, a+12, a+1))
    W.mesh(V_, F_, lambda P, n: mix(mix('#8f7fd2', '#c4b4f4', ss(np.sin((P[:,0]-xc)*52), -.8, .9)), '#ffe9a8', (np.sin(P[:,1]*23+P[:,0]*9) > .93)*.8), 'prop', bake=False, smooth_=True, flip_to=(0,0,1)); W.add([ell((xc+s*.05, 1.22, ZB+.17), .13,.035,.05)], YE, res=.4)
rem(WX-.90, -1); rem(WX+.90, 1)
# cột bông ôm hai góc trước, trần, mái chiếc gối phồng có viền và tua
for x in (-3.12, 3.22):
    W.add([cap((x,.12,-.32), (x,2.2,-.32), .115)], lambda P, n: mix('#9a8cdc', '#d8ccfa', ss(np.sin(P[:,1]*26), -.5, .8)), 'trim', res=.4, bake=False); W.add([ring((x,.62*k+.25,-.32), .118, .026, n=12) for k in range(4)], CR, 'trim', res=.3, bake=False); W.block(x, -.32, .14)
def pillow(cx, cz, hx, hz, y0, up, dn):
    N_, V_, F_ = 22, [], []; D = {}
    for side in (1, -1):
        for j in range(N_+1):
            for i in range(N_+1):
                u, v = i/N_*2-1, j/N_*2-1; e = max(0, (1-abs(u)**2.6)*(1-abs(v)**2.6))**.42; pin = 1-.075*(1-abs(v)**2)*abs(u)**3; piv = 1-.075*(1-abs(u)**2)*abs(v)**3
                y = y0 + (up*e if side > 0 else -dn*e) + (.10*(abs(u)*abs(v))**4)
                D[side,i,j] = len(V_); V_.append((cx+hx*u*pin, y, cz+hz*v*piv))
        for j in range(N_):
            for i in range(N_): q = (D[side,i,j], D[side,i+1,j], D[side,i+1,j+1], D[side,i,j+1]); F_.append(q if side < 0 else q[::-1])
    ob = W.mesh(V_, F_, lambda P, n: mix(mix('#8878cc', '#cfc2f8', ss(P[:,1], y0-.1, y0+up*.9)), '#fff0c0', (nz3(np.stack([P[:,0]*1, P[:,1]*0, P[:,2]*1],1), .9, 5) > 9)*1.), 'distant', None, bake=False, smooth_=True)
    bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0005); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free()
    def rim(u, v): return (cx+hx*u*(1-.075*(1-abs(v)**2)*abs(u)**3), y0+.10*(abs(u)*abs(v))**4, cz+hz*v*(1-.075*(1-abs(u)**2)*abs(v)**3))
    P_ = [rim(t, 1) for t in np.linspace(-1,1,15)]+[rim(1, t) for t in np.linspace(1,-1,9)]+[rim(t, -1) for t in np.linspace(1,-1,9)]+[rim(-1, t) for t in np.linspace(-1,1,9)]
    W.add(tube(P_, .055), CR, 'distant', bake=False, res=.4)
    for u in (-1, 1):
        for v in (-1, 1): c = rim(u, v); W.add([ell((c[0]+u*.05,c[1]+.02,c[2]+v*.04), .10,.10,.10), cap((c[0]+u*.09,c[1]-.05,c[2]+v*.06), (c[0]+u*.13,c[1]-.42,c[2]+v*.08), .05,.10)], YE, 'distant', bake=False, res=.45)
    for sx, sz, r in ((-.62,.52,.19),(-.30,.74,.13),(-.02,.42,.22),(.34,.70,.14),(.62,.46,.19),(-.45,.12,.15),(.30,.05,.16)):      # sao vàng khâu trên mái
        e = ((1-abs(sx)**2.6)*(1-abs(sz)**2.6))**.42; W.add(extr(star(r, r*.5), .03, (cx+hx*sx, y0+up*e+.012, cz+hz*sz), (-90+math.degrees(math.atan(up*sz*.9/1.0)), 0, 0)), '#ffe28a', 'distant', bake=False, res=.5)
pillow(.05, -1.95, 3.75, 2.15, 2.52, 1.28, .14)
W.add(trangkhuyet(.40, .11, 20), YE, 'distant', at=(.05,4.18,-1.95), bake=False); W.add([cap((.05,3.70,-1.95), (.05,3.86,-1.95), .04)], CR, 'distant', bake=False, res=.4)
# dây sao và trăng treo mép mái
for k, x in enumerate(np.linspace(-2.6, 2.7, 9)):
    y = 2.02-.10*(k % 2); W.add([cap((x,2.42,.0), (x,y+.08,.0), .006)], CR, res=.25); star2(x, y, .0, .085, (YE, PK, '#bfe0f4')[k % 3])
W.sign('Phòng Mơ', (.05, 2.40, .30), 1.05, .32, bg='#7a6ac8'); W.add([cap((.05+q*.4,2.52,.28), (.05+q*.4,2.66,.20), .012) for q in (-1,1)], CR, res=.3)
# giường: khung nôi đáy cong, đầu giường vầng trăng (bên phải), nệm, chân giường thấp
BX, BZ, BY = 1.98, -2.02, .40
W.add([box((BX,.27,BZ), .86,.075,.44,.06)], '#e6c8a0', 'wood', res=.6); W.add([ell((BX,.355,BZ), .84,.085,.43)], '#fff6ea', 'prop', res=.9); W.add([box((BX,.345,BZ), .80,.055,.40,.05)], '#fff6ea', res=.6)
W.add([cap((BX+s*.70,.02,BZ+q*.30), (BX+s*.70,.24,BZ+q*.30), .055,.045) for s in (-1,1) for q in (-1,1)], '#c89c78', 'wood', res=.4)
W.add([cyl((BX+.90,.62,BZ), (BX+.97,.62,BZ), .50, .50, n=30)], lambda P, n: mix('#8a7ad0', '#c0b0f2', ss(P[:,1], .1, 1.1)), 'prop', res=.9); W.add([ring((BX+.90,.62,BZ), .50, .045, axis='x', n=26)], CR, 'trim', res=.5, bake=False)
W.add([cap((BX-.86,.10,BZ-.36), (BX-.86,.10,BZ+.36), .05), cap((BX-.86,.44,BZ-.38), (BX-.86,.44,BZ+.38), .045)]+[cap((BX-.86,.10,BZ+q*.18), (BX-.86,.44,BZ+q*.18), .03) for q in (-2,-1,0,1,2)], '#e6c8a0', 'wood', res=.4)
W.add([ell((BX+.62,.50,BZ-.02), .20,.105,.34)], lambda P, n: mix('#fffdf6', '#dfe6fb', ss(np.sin(P[:,2]*40), .4, .9)*.6), res=.6)      # gối nằm
W.deck(BX-.82, BX+.84, BZ-.42, BZ+.42, BY); W.block(BX, BZ, .92, .46); W.mark('giuong', BX, BY, BZ)
# vành nôi treo sao trăng trên giường
W.add(tube([(BX+.92,1.05,BZ-.30),(BX+.95,1.6,BZ-.30),(BX+.72,1.96,BZ-.22),(BX+.35,2.0,BZ-.12)], .02), '#e6c8a0', 'wood', res=.4); W.add([ring((BX+.35,1.86,BZ-.12), .20, .014, n=18)], CR, res=.4)
for k, (a, c) in enumerate(((0,YE),(1.57,PK),(3.14,'#bfe0f4'),(4.71,YE))): x, z = BX+.35+.20*math.cos(a), BZ-.12+.20*math.sin(a); W.add([cap((x,1.86,z), (x,1.70-.05*(k%2),z), .004)], CR, res=.25); star2(x, 1.63-.05*(k%2), z, .062, c)
# bàn thấp dài đặt chéo, thẳng góc với vách xiên trái: đèn ở đầu bàn, sao trượt trên bàn, bóng rơi lên vách. LX, LZ = tâm đèn
LX, LZ = -.519, -1.169; tx, tz = LX-S2*.45, LZ-S2*.45
W.add([box((0,.428,0), .62,.032,.20,.03)], '#f0d2a6', 'wood', at=(tx,0,tz), yaw=-45, res=.6); W.add([cap((a*.52,FY,b*.13), (a*.50,.41,b*.12), .036,.030) for a in (-1,1) for b in (-1,1)]+[cap((-.50,.18,0), (.50,.18,0), .022)], '#c89c78', 'wood', at=(tx,0,tz), yaw=-45, res=.4); W.add([box((0,.39,b*.17), .56,.022,.012,.008) for b in (-1,1)], '#a99ce0', at=(tx,0,tz), yaw=-45, res=.4)
W.block(tx, tz, .64, .22, -45); W.mark('banden', LX, .461, LZ)
# quanh phòng
for (x, y, r) in ((2.05,1.80,.10),(2.5,1.45,.07),(2.92,1.62,.07),(1.8,1.25,.06)):      # sao dán vách xiên phải
    t = (x-1.55)/1.6; z = -3.70+1.25*t; W.add([dict(p) for p in extr(star(r, r*.5), .016, (0,0,0))] if False else extr(star(r, r*.5), .016, (0,0,0)), '#fff0b8', at=(x-.03,y,z+.04), yaw=-38, res=.4)
def shelfL(x, y, zc, L_, items):      # kệ gỗ gắn vách trái (x là mặt vách), đồ nhỏ xếp dọc z
    W.box((x+.11,y,zc), (.22,.035,L_), '#e2b886', 'wood')
    for k, (kind, c) in enumerate(items):
        z = zc-L_/2+.12+k*(L_-.2)/max(1,len(items)-1)
        if kind == 'b': W.add([box((x+.11,y+.10,z+.035*i), .07,.085+.01*(i%2),.015,.004) for i in range(3)], c, res=.4)
        elif kind == 'g': W.add([ell((x+.12,y+.075,z), .06,.075,.06), ball((x+.13,y+.18,z), .05), ball((x+.12,y+.225,z-.035), .02), ball((x+.12,y+.225,z+.035), .02)], c, res=.35)
        elif kind == 'c': W.add([cyl((x+.12,y+.02,z), (x+.12,y+.11,z), .045,.055)], c, res=.4); W.add([ell((x+.12+.03*math.cos(a),y+.15,z+.03*math.sin(a)), .035,.05,.035) for a in (0,2.1,4.2)], lambda P, n: mix('#4fa060', '#a8d878', ss(n[:,1],-.3,.8)), 'foliage', res=.3)
shelfL(-3.05, 1.18, -1.05, .95, (('g','#f2b8a0'),('b',CO),('c','#f0a860'),('b','#5a9cc0'))); shelfL(-3.05, 1.68, -1.05, .95, (('b',YE),('c','#7ab8c8'),('g','#c0b0f0')))
def crescent(x, y, z, r, c, yaw=0): W.add(trangkhuyet(r, .03), c, at=(x,y,z), yaw=yaw)
W.picture(-.76, 1.62, ZB+.02, .34, .42, 'star') if 0 else None; crescent(2.46, 1.98, -2.88, .17, YE, -38)
rugpts = 30      # thảm tròn hình trăng
W.add([cyl((.55,FY,-1.28), (.55,FY+.016,-1.28), .92, n=40)], '#fff2dc', 'prop', res=1.0); W.add([cyl((.55,FY+.012,-1.28), (.55,FY+.022,-1.28), .80, n=40)], lambda P, n: mix('#8fa4e4', '#b4c4f6', ss(np.hypot(P[:,0]-.55, P[:,2]+1.28), .1, .8)), 'prop', res=1.0); W.add([extr(star(.40,.20), .012, (.55,FY+.027,-1.28), (-90,0,0))], '#ffe9a0', res=.5)
def pouf(x, z, r, h, c0, c1): W.add([ell((x,FY+h/2,z), r,h/2,r)], lambda P, n: mix(c0, c1, ss(np.sin(np.arctan2(P[:,2]-z,P[:,0]-x)*8), -.6, .8)), res=.7); W.add([ell((x,FY+h-.01,z), .04,.02,.04)], YE, res=.35); W.block(x, z, r)
pouf(2.55, -.92, .25, .28, '#f08aa4', '#fbc4d0'); W.mark('ghedau', 2.55, FY+.285, -.92); cushion(W, -2.62, FY, -.78, '#f6c86c', .20); W.block(-2.62, -.78, .2)
# ngoài cửa sổ: cành cây cho hai con mắt, bụi, tán lá
W.add([cyl((-1.15,0,-5.1), (-1.0,2.6,-5.0), .16,.11)]+tube([(-1.05,1.25,-5.0),(-.4,1.28,-4.75),(.35,1.18,-4.62),(1.15,1.28,-4.7)], .055,.03)+[cap((.1,1.22,-4.66), (.3,1.55,-4.8), .02,.012), cap((.62,1.21,-4.64), (.86,1.02,-4.6), .02,.01)], '#8a7690', 'wood', res=.45); W.block(-1.1, -5.05, .2)
for x, y, z, r in ((-.95,1.95,-4.85,.30),(-.62,1.62,-4.9,.22),(1.12,1.42,-4.75,.20),(.98,1.10,-4.7,.15),(-.5,1.02,-4.8,.16)): W.add([ell((x,y,z), r,r*.7,r*.6)], lambda P, n: mix('#4c8074', '#a4c480', ss(n[:,1], -.4, .9)), 'foliage', res=.42)
W.mark('mat', .06, 1.44, -4.60)
W.tree(-2.6, -6.4, 1.15); W.tree(2.7, -6.2, 1.1); W.tree(5.2, -5.6, 1.2); W.tree(-4.7, -4.6, 1.05); shr(W, 0.4, -6.6, .5); shr(W, 1.7, -6.0, .42, fl='#d8c4f8'); shr(W, -4.35, -1.7, .46, fl='#f8c0d0'); shr(W, -3.75, -.05, .24, fl='#fff0b0') if 0 else None
pt(W, -3.55, -.62, .17, .28, '#4a88a6', fl='#c4b0f4'); pt(W, 3.62, -.72, .18, .30, '#3c80a6', fl='#ffe08a')
# ═════ hành lang trăng: hiên có vòm cửa nhìn ra trăng, nối phòng Mơ sang phòng thủ công
hx0, hx1, hz = 3.95, 8.35, -2.15
W.box(((hx0+hx1)/2,.03,-1.45), (hx1-hx0,.06,1.5), '#e6dcc8', 'stone', 'paving'); W.deck(hx0, hx1, -2.2, -.7, .06); W.clear(hx0-.1, hx1+.1, -2.4, -.65)
for k in range(4):
    x = hx0+.12+k*(hx1-hx0-.24)/3; W.cyl((x,.06,hz), .075, 1.72, CR, prof='trim'); W.cyl((x,.06,hz), .12, .12, '#c4cef4', prof='stone'); W.block(x, hz, .12)
for k in range(3):
    a0 = hx0+.12+k*(hx1-hx0-.24)/3; a1 = a0+(hx1-hx0-.24)/3; m = (a0+a1)/2; r = (a1-a0)/2; W.add(tube([(m-r*math.cos(t),1.70+.36*math.sin(t),hz) for t in np.linspace(0,math.pi,11)], .05), CR, 'trim', res=.4, bake=False); W.lantern(m, 1.72, hz, .10, ('#f2b84c','#f29eb6','#7ab4ec')[k]); W.add([cap((m,1.84,hz), (m,2.05,hz), .008)], CR, res=.3)
W.box(((hx0+hx1)/2,.44,hz), (hx1-hx0-.2,.05,.07), CR, 'trim'); [W.box((x,.25,hz), (.035,.36,.035), CR, 'trim') for x in np.arange(hx0+.35, hx1-.2, .22)]
W._roof(hx0-.15, hx1+.15, hz+.42, hz-.42, 2.02, 2.42, 'x', .10, 'tiles', '#8fa4dc', ridge='#6a7ec0'); climb(W, line((hx0+.1,1.95,hz+.32), (hx1-.1,1.95,hz+.32), 11), .11, '#d8c4f8', n=2)
W.bench(6.15, -1.78, 1.2, '#7ab0c8'); pt(W, 4.55, -1.72, .17, .28, '#4a88a6', fl='#f29eb6'); pt(W, 7.72, -1.72, .17, .28, '#e8a878', fl='#fff0b0')
W.tree(6.9, -4.9, 1.1); shr(W, 5.4, -3.2, .42, fl='#d8c4f8'); shr(W, 7.5, -3.3, .45); shr(W, 4.0, -3.8, .55); shr(W, 3.75, -5.4, .7)
# ═════ b · phòng thủ công của Mít
W.zone('b'); rw, rd, rh = 5.3, 3.1, 2.18; x0, x1, zf, zb = -rw/2, rw/2, -.30, -.30-rd
W.room(0, -.30, w=rw, d=rd, h=rh, wall=('plaster', '#fff0d2'), floor=('planks', '#fff6ea'), rtype='none', posts='#e0a878', beam='#5fa8b0')
def folds(xa, xb, z0_, y0_, z1_, y1_, n, c0, c1, amp=.13):      # mái giấy gấp nếp quạt: nếp lồi, nếp lõm xen nhau
    V_, F_, uvc = [], [], []
    for i in range(2*n+1):
        x = xa+(xb-xa)*i/(2*n); d = amp*(1 if i % 2 else -1)*.5; V_ += [(x, y0_+d, z0_), (x, y1_+d*.6, z1_)]
    for i in range(2*n): a = 2*i; W.mesh([V_[a], V_[a+2], V_[a+3], V_[a+1]], [(0,1,2,3)], c0 if i % 2 else c1, 'distant', bake=False, flip_to=(0,1,.4 if z0_ > z1_ else -.4)); W.mesh([V_[a], V_[a+2], V_[a+3], V_[a+1]], [(0,1,2,3)], '#ffe2c4', 'distant', bake=False, flip_to=(0,-1,0))
folds(x0-.45, x1+.45, zf+.50, rh+.10, zf-1.35, 3.30, 11, '#f6a48e', '#ffe0c8'); folds(x0-.45, x1+.45, zb-.35, rh+.10, zf-1.35, 3.30, 11, '#e88c7a', '#f8d0b8')
for s in (-1, 1): W.mesh([(s*rw/2,rh,zf+.0),(s*rw/2,rh,zb),(s*rw/2,3.22,zf-1.35)], [(0,1,2)], '#fff0d2', 'distant', bake=False, flip_to=(s,0,0)); W.mesh([(s*rw/2,rh,zf+.0),(s*rw/2,rh,zb),(s*rw/2,3.22,zf-1.35)], [(0,1,2)], '#fff0d2', 'distant', bake=False, flip_to=(-s,0,0))
# con hạc giấy to trên nóc
def crane(x, y, z, s, c0='#ffffff', c1='#f6d0dc', prof='prop', yaw=0, two=True):
    Q = [((-.10,0,0),(.12,.02,.05),(.12,.02,-.05),(0,-.08,0)), ((.10,.0,0),(.42,.26,0),(.14,.07,0),(.10,.03,0)), ((-.08,0,0),(-.34,.24,0),(-.12,.07,0),(-.08,.04,0)), ((-.40,.27,0),(-.30,.24,0),(-.34,.16,0),(-.44,.20,0)), ((-.08,.03,.02),(.10,.03,.02),(.05,.30,.34),(.0,.10,.12)), ((-.08,.03,-.02),(.10,.03,-.02),(.05,.30,-.34),(.0,.10,-.12))]
    cy, sy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    for k, q in enumerate(Q):
        v = [(x+s*(a*cy+c*sy), y+s*b, z+s*(-a*sy+c*cy)) for a, b, c in q]
        for f in ((0,1,2,3), (3,2,1,0)): W.mesh(v, [f], c0 if k % 2 == 0 else c1, prof, bake=False)
crane(.1, 3.52, zf-1.35, 1.7, '#fffdf6', '#f4c4d2', 'distant', yaw=14); W.add([cap((.1,3.28,zf-1.35), (.1,3.46,zf-1.35), .03)], '#c89c78', 'distant', bake=False, res=.4)
W.sign('Phòng Thủ Công', (0, 1.98, zf+.40), 1.75, .32, bg='#4f98a4')
# vách sau: cửa sổ, bảng vẽ đèn, sao, bóng; bảng treo đồ nghề; kệ giấy cuộn
W.window(-1.72, 1.32, zb, .82, .86); W.curtain(-1.72, 1.32, zb+.04, .92, .95, '#f6b48e', '#fff4e4')
bx, by, bz = .12, 1.40, zb+.03; W.box((bx,by,bz), (1.35,.86,.05), '#c89468', 'wood'); W.box((bx,by,bz+.03), (1.23,.74,.02), '#fffaf0')      # bảng: đèn → sao → bóng to
W.add([cyl((bx-.50,by-.22,bz+.045), (bx-.50,by-.22,bz+.055), .055), ell((bx-.50,by-.10,bz+.05), .075,.085,.012)], '#ffb84a', res=.5); W.add(extr(star(.085,.042), .012, (bx-.12,by-.06,bz+.05)), '#f2c040', res=.5); W.add(extr(star(.235,.115), .012, (bx+.36,by+.02,bz+.05)), '#8a80b8', res=.5)
W.add([rodl for rodl in [cap((bx-.42,by-.05,bz+.05), (bx+.26,by+.25,bz+.05), .006), cap((bx-.42,by-.13,bz+.05), (bx+.24,by-.20,bz+.05), .006)]], '#f0a05c', res=.25)
tx, tz = 1.62, zb+.035; W.box((tx,1.42,tz), (1.08,.86,.04), '#8cc4c0', 'wood')      # bảng đồ nghề: cưa, búa, thước ê ke, kéo cất cao
W.add([box((tx-.36,1.50,tz+.04), .05,.17,.012,.01), box((tx-.36,1.70,tz+.04), .07,.05,.02,.02)], '#c8d2dc', res=.4); W.add([box((tx-.36,1.70,tz+.045), .06,.045,.022,.02)], '#e87a5c', res=.4)
W.add([cap((tx-.10,1.22,tz+.04), (tx-.10,1.62,tz+.04), .020)], '#d8a06c', res=.4); W.add([box((tx-.10,1.65,tz+.045), .10,.045,.03,.015)], '#8c9cb4', res=.4)
W.add([cap((tx+.12,1.26,tz+.04), (tx+.44,1.26,tz+.04), .016), cap((tx+.12,1.26,tz+.04), (tx+.12,1.62,tz+.04), .016), cap((tx+.12,1.62,tz+.04), (tx+.44,1.26,tz+.04), .016)], '#f2b84c', res=.4); W.add([ring((tx+.40,1.68,tz+.04), .055,.014,axis='z',n=14)], CO, res=.4)
def rolls(x, y, z, n, L_, cols, r=.05):      # chồng giấy cuộn
    for k in range(n): row = 0 if k < (n+1)//2+0 else 1; i = k if row == 0 else k-(n+1)//2; W.add([cap((x-L_/2, y+r+row*r*1.75, z+(i-(n/4))*r*2.05+row*r), (x+L_/2, y+r+row*r*1.75, z+(i-(n/4))*r*2.05+row*r), r)], cols[k % len(cols)], res=.4)
kx = 2.28; W.box((kx,.46,-2.1), (.52,.8,1.15), '#e8c49a', 'wood'); W.box((kx,.88,-2.1), (.58,.05,1.22), '#c89468', 'wood'); W.block(kx, -2.1, .30, .62)
for k, c in enumerate(('#f29eb6','#7ab4ec','#ffd45c','#a8d8b8','#f6a48e')): z = -2.52+.21*k; W.add([cyl((kx-.05+.03*(k%2),.905,z), (kx+.02*(k%2-.5),1.30+.07*(k%3),z), .062)], c, res=.45); W.add([cyl((kx-.05+.03*(k%2),1.30+.07*(k%3),z), (kx-.05+.03*(k%2),1.305+.07*(k%3),z), .030)], CR, res=.3)
for j in range(3): W.box((kx-.265,.20+.24*j,-2.1), (.02,.19,1.02), ('#8cc4c0','#f6c88c','#f0a8b0')[j]); W.ball((kx-.285,.20+.24*j,-2.1), .025, CR, res=.3)
lx = -2.28; W.shelf(lx+.02, -2.92, .60, 1.45, .30, 4, '#d8a878', 'boxes'); W.box((lx,.30,-1.62), (.50,.48,.70), '#5fa8b0', 'wood'); W.box((lx,.56,-1.62), (.56,.045,.76), '#fff2dc', 'wood'); W.block(lx, -1.62, .29, .40)
for k, c in enumerate(('#f27a6a','#ffc84a','#7ab4ec','#8cc88c')): W.cyl((lx-.10+.18*(k%2),.583,-1.82+.26*(k//2)+.05*(k%2)), .055, .10, CR, res=.45); W.cyl((lx-.10+.18*(k%2),.68,-1.82+.26*(k//2)+.05*(k%2)), .047, .008, c, res=.45)
W.add([cyl((lx+.10,.583,-1.33), (lx+.10,.74,-1.33), .055)], '#4a88a6', res=.45); W.add([cap((lx+.10+a*.02,.70,-1.33+b*.02), (lx+.10+a*.06,.92,-1.33+b*.05), .008) for a, b in ((-1,0),(1,1),(0,-1),(1,-1))], '#d8a06c', res=.3); dots(W, [(lx+.10+a*.065,.94,-1.33+b*.055) for a, b in ((-1,0),(1,1),(0,-1),(1,-1))], .020, CO)
# bàn gấp giấy ở giữa, bục cho Mít đứng, thảm
TX, TZ, TH = 0, -1.55, .48; W.table(TX, TZ, 1.75, .74, TH, id='bangap', col='#f0cc9c', leg='#a8785c', y=.05); W.rug(TX, TZ+.05, 3.0, 1.5, '#f6b07c', '#fff2dc', '#5fa8b0', y=.05)
W.add([box((TX+.02,.05+TH+.004,TZ+.02), .44,.004,.30,.003)], '#a8d8d4', res=.4)      # tấm lót xanh
W.box((TX-.02,.17,TZ-.74), (1.10,.25,.46), '#c89468', 'wood'); W.deck(TX-.58, TX+.54, TZ-.98, TZ-.50, .30)
stool(W, 2.05, -.80, '#f29eb6', .34)
# sao, hạc giấy treo trần
for k, (x, z, y, c) in enumerate(((-1.55,-1.0,1.80,YE),(-.85,-2.4,1.92,PK),(-.42,-.75,1.88,'#8cc8ec'),(.62,-.80,1.90,YE),(1.02,-2.5,1.90,'#a8d8b8'),(1.75,-.95,1.78,CO))): W.add([cap((x,y+.08,z), (x,2.30,z), .005)], CR, res=.25); star2(x, y, z, .105, c)
crane(-1.15, 1.92, -1.2, .52, '#ffffff', '#bfe0f4', yaw=20); crane(1.28, 1.88, -1.5, .52, '#ffffff', '#ffd8b4', yaw=-30); [W.add([cap((x,1.95,z), (x,2.3,z), .004)], CR, res=.25) for x, z in ((-1.15,-1.2),(1.28,-1.5))]
lampL(W, -1.0, 1.72, -1.62, '#e87a5c', .45); lampL(W, .95, 1.72, -1.62, '#4f98a4', .45)
curls = [(-.62,-.72),(-.40,-.62),(.70,-.70),(.95,-.58),(1.1,-.75)]; [W.add([ring((x,.075,z), .035,.010,axis='z',n=8)], c, res=.22) for (x, z), c in zip(curls, (YE,'#f6c88c',PK,'#8cc8ec','#f6c88c'))]
W.crate(-1.95, -.78, .36); W.add([cyl((-1.95+.09*a,.38,-.78+.07*b), (-1.95+.13*a,.72+.05*a,-.78+.09*b), .045) for a, b in ((-1,0),(1,-1),(0,1))], lambda P, n: mix('#f29eb6', '#ffe08a', ss(P[:,0], -.1+W.x0*0-1.95, -1.85)), res=.4)
# ngoài: đống gỗ, giá cưa, gốc cây, ao nhỏ có đập gỗ
for k in range(6): r = .12; row = 0 if k < 3 else 1 if k < 5 else 2; i = (k, k-3, k-5)[row]; xx = 3.45+(i+row*.5)*.25; W.add([cyl((xx,r+row*.21,-1.9), (xx,r+row*.21,-1.15), r, n=14)], '#a8785c', 'wood', res=.5); W.add([cyl((xx,r+row*.21,-1.15), (xx,r+row*.21,-1.14), r*.92, n=14)], '#f0d0a0', res=.5)
W.block(3.75, -1.5, .45, .42); W.clear(3.2, 4.3, -2.0, -1.0)
W.add([cap((-3.75+s*.12,0,-1.3+q*.28), (-3.75-s*.10,.62,-1.3+q*.28), .035) for s in (-1,1) for q in (-1,1)]+[cap((-3.75,.50,-1.62), (-3.75,.50,-.98), .03)], '#d8a06c', 'wood', res=.4); W.add([cap((-4.15,.60,-1.3), (-3.32,.60,-1.3), .075)], '#a8785c', 'wood', res=.5); W.block(-3.75, -1.3, .3, .36); W.clear(-4.2, -3.3, -1.7, -.9)
pt(W, 2.95, -.62, .18, .30, '#3c80a6', fl='#ffe08a'); pt(W, -3.05, -.60, .17, .28, '#4a88a6', fl='#f29eb6'); W.lamp(4.7, -1.7, 1.8, '#5a76b8')
W.tree(-3.4, -5.0, 1.1); W.tree(1.2, -5.6, 1.15); W.tree(4.4, -4.6, 1.2); W.tree(6.6, -3.0, 1.0); shr(W, 5.6, -1.1, .46, fl='#f8c0d0'); shr(W, 3.1, -3.6, .5); W.fence(5.2, -2.6, 8.4, -2.6, 'picket'); W.house(8.2, -6.0, w=3.6, d=2.6, wh=2.0, rh=3.4, axis='x', wall=('clapboard', '#cfe6e4'), roof=('tiles', '#8fa4dc')); W.window(7.4, 1.15, -6.0, .7, .7, shutters='#3c80a6', glow=True); W.door(8.9, -6.0, .8, 1.7, '#4f98a4')
# ═════ c · vườn trăng: liễu, ao đom đóm, chòi nhỏ
W.zone('c'); W.water(.4, 3.6, -3.9, -2.3, -.10)
def lieu(x, z, s):      # liễu rủ
    W.add([cyl((x,-.1,z), (x+.12*s,1.9*s,z), .19*s,.12*s), cap((x+.1*s,1.7*s,z), (x+.6*s,2.35*s,z), .10*s,.05*s), cap((x+.1*s,1.7*s,z), (x-.5*s,2.4*s,z+.1), .10*s,.05*s)], '#8a7690', 'wood', res=.5); W.block(x, z, .24)
    for k in range(20):
        a = k*2.399; r = (.35+.65*((k*7) % 10)/10)*s; cx, cz = x+.1*s+r*1.25*math.cos(a), z+r*.75*math.sin(a); top = 2.55*s-.25*r; L_ = (.9+.5*((k*3) % 5)/5)*s
        V_ = []; F_ = []; w = .10*s
        for j in range(6): t = j/5; V_ += [(cx-w*(1-t*.75)+.06*math.sin(t*3+k), top-L_*t, cz), (cx+w*(1-t*.75)+.06*math.sin(t*3+k), top-L_*t, cz)]
        for j in range(5): b = j*2; F_.append((b, b+2, b+3, b+1))
        W._two(V_, F_, lambda P, n: mix('#4f8c78', '#b4d48c', ss(P[:,1], top-L_, top)))
    for dx, dy, dz, r in ((0,2.45,0,.55),(.55,2.4,.1,.42),(-.5,2.42,.05,.42),(.1,2.7,.0,.40)): W.add([ell((x+dx*s,dy*s,z+dz*s), r*s,r*.62*s,r*.7*s)], lambda P, n: mix('#5c9880', '#c4dc98', ss(n[:,1], -.4, .9)), 'foliage', res=.5)
lieu(-.2, -2.2, 1.12); lieu(4.7, -3.4, .95)
from deco import gazebo
gazebo(W, -3.4, -2.6, 1.15, 1.85, '#8f7fd2', CR); W.lantern(-3.4, 1.55, -2.6, .13, '#f2b84c'); W.block(-3.4, -2.6, 1.1)
for a in range(9): W.rock(.3+a*.43, -2.12+.10*math.sin(a*2), .10+.03*(a%3))
lotus = [(1.3,-2.9),(2.1,-3.3),(2.8,-2.8)]; [W.add([cyl((x,-.085,z), (x,-.075,z), .16)], '#6cb45c', res=.5) for x, z in lotus]; [W.add([ell((x+.04*math.cos(a),-.03,z+.04*math.sin(a)), .03,.055,.03) for a in (0,1.25,2.5,3.8,5.0)], '#f8b4d0', res=.35) for x, z in lotus]
W.bench(6.0, -1.25, 1.2, '#7ab0c8'); W.lamp(3.2, -1.4, 1.75, '#5a76b8'); W.lamp(-5.2, -1.3, 1.75, '#5a76b8'); shr(W, -1.7, -1.3, .42, fl='#d8c4f8'); shr(W, 6.9, -2.2, .5, fl='#f8c0d0'); shr(W, -4.9, -2.9, .55); W.tree(-6.4, -5.0, 1.15); W.tree(1.6, -6.0, 1.2); W.tree(-1.8, -5.6, 1.1)
for k in range(3): shr(W, -7.6+k*1.3, -1.2-.15*(k%2), .36)
W.zone('all', 0); forest_dry(W, 1.0, kinds=('round',)); W.mountains('soft')
if os.environ.get('LIST'): report()
W.finish(bake='nobake' not in sys.argv)
