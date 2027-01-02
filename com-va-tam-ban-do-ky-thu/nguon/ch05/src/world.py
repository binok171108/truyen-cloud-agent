# Chương 5 · Chong chóng mắc trên cây.  a: phố Lịch Nhỏ nhà ống nhiều màu, tháp đồng hồ quyển lịch (x -13) · b: cây phượng cao cạnh hàng rào trường (x 0) · c: trường làng hai lớp mái xanh rêu, sân gạch (x 11.5)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from worldlib import _sbox
from lite import *
import deco, kitchen
W = World('/home/user/book/ch05', zones=dict(a=-13, b=0, c=11.5), theme='tropic', seed=57, path='tiles', theme_over=dict(ground=['#86c868', '#a4da78', '#70b85c'], flowers=dict(pink=1.3, butter=1.3, daisy=1.0, blue=.5), density=.9))
track(W); small(W, 1.0)
_k0 = W._keep; NOSH = [False]
def _keep(ob, prof, tex, bake=True, zone=None): return _k0(ob, 'roofo' if NOSH[0] and prof in ('architecture', 'trim', 'roof', 'wood', 'prop') else prof, tex, bake, zone)
W._keep = _keep
CR, SAN, VANG, LAM, NGOC, HONG, GO, GOD = '#fffaf0', '#f0826c', '#ffc84a', '#4a88a6', '#458a88', '#f29eb6', '#e2b886', '#8e6656'
LK = lambda P, n: mix('#3f9454', '#a8dc62', ss(n[:,1]+nz3(P,7)*.5, -.4, .9))
def bong(x0, x1, y, z, c, n=None, r=.06):      # luống hoa nhỏ quay ra máy
    n = n or int(abs(x1-x0)/.13); bloom(W, [(x0+(x1-x0)*(k+.5)/n, y+.05*(k % 3), z+.02*(k % 2)) for k in range(n)], r, c)
def la(x0, x1, y, z, r=.11): n = max(1, round((x1-x0)/(r*2.1))); w = (x1-x0)/n; W.add([ell((x0+w*(k+.5), y, z), w*.66, r*.84, r) for k in range(n)], LK, 'foliage', res=.22)
def song(X, y0, y1, z, c, w=.024, d=.02): W.mesh([p for q in X for p in ((q-w/2, y0, z+d/2), (q+w/2, y0, z+d/2), (q+w/2, y1, z+d/2), (q-w/2, y1, z+d/2))], [(4*k, 4*k+1, 4*k+2, 4*k+3) for k in range(len(X))], c, 'trim', flip_to=(0,0,1), bake=False)      # song lan can: thanh dẹt
def shr(W, x, z, s=.4, fl=None):      # bụi tròn nhẹ, hoa quay ra máy
    y = W.h(W.x0+x, z); W.add([ell((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s) for k in range(3)], lambda P, nn: mix('#3f9454', '#a8dc62', ss(nn[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.28)
    if fl: q = [W.rs.uniform(.45, .95) for _ in range(8)]; bloom(W, [(x+math.cos(math.pi*(k+.5)/8)*q[k]*s, y+(.57+.5*math.sin(math.pi*(k+.5)/8)*q[k])*s, z+.54*s-.16*s*q[k]) for k in range(8)], .062, fl)
def pt(W, x, z, r=.2, h=.3, col='#4a88a6', fl=None, plant='#64b84a', y=None):
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.65,0), (r,h*.85), (r*1.1,h*.86), (r*1.1,h), (0,h*.92)], (x,y,z), n=16), col, res=1)
    W.add([ell((x+math.cos(a)*r*.5, y+h+r*(.55+.25*(k%2)), z+math.sin(a)*r*.5), r*.70) for k, a in enumerate((.5,2.07,3.64,5.21))], lambda P, n: mix('#3f9454', plant, ss(n[:,1], -.3, .8)), 'foliage', res=.2)
    if fl: bloom(W, [(x+math.cos(a)*r*.9, y+h+r*(.95+.40*(k%2)), z+r*.55+.05) for k, a in enumerate(np.linspace(0, math.pi, 7))], .055, fl)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def thung(x, y, z, w, c, hoa): W.box((x, y, z), (w, .14, .18), c, 'trim'); la(x-w/2, x+w/2, y+.10, z); bong(x-w/2+.03, x+w/2-.03, y+.13, z+.10, hoa, r=.052)
def cua2(x, y, z, w, h, c, k=3):      # cánh chớp mở hai bên: một tấm, vài nan
    for s in (-1, 1):
        X = x+s*(w/2+.15); W.box((X, y, z+.05), (.22, h+.06, .045), c, 'trim'); W.mesh([p for q in range(k*2) for p in ((X-.085, y-h/2+.07+q*h/(k*2), z+.078), (X+.085, y-h/2+.07+q*h/(k*2), z+.078), (X+.085, y-h/2+.10+q*h/(k*2), z+.078), (X-.085, y-h/2+.10+q*h/(k*2), z+.078))], [(4*q, 4*q+1, 4*q+2, 4*q+3) for q in range(k*2)], deco.mx(c, '#ffffff', .30), 'trim', flip_to=(0,0,1), bake=False)
def so(x, y, z, w, h, t, bg=CR, fg='#e0584a', dau='#e8705c'):      # tờ lịch treo tường: dải đầu đỏ, số to
    W.sign(t, (x, y, z), w, h, bg=bg, fg=fg, edge='#f4e6cc'); W.box((x, y+h/2+.02, z+.005), (w+.08, .09, .05), dau, 'trim'); [W.box((x+q*w*.28, y+h/2+.065, z+.03), (.016, .05, .03), '#8a97a8', 'trim') for q in (-1, 1)]

# ═════ a · phố Lịch Nhỏ
W.zone('a')
def nha(x, z, w, F, tuong, mai, kieu, cua, c0, hoa, d=2.1, chop=None, ban=True, cuaben=-1, hien=True):      # nhà ống: tầng trệt có hiên, tầng trên có ban công
    H = sum(F); x0, x1, zb = x-w/2, x+w/2, z-d; W._walls(x0, x1, z, zb, H, H, 'q', 'plaster', tuong); W.clear(x0-.1, x1+.1, zb-.1, z+.15); W.block(x, (z+zb)/2, w/2+.05, d/2+.05)
    W.box((x, .11, z+.01), (w+.02, .24, .05), '#e6dcc8', 'stone')
    for s in (-1, 1): W.box((x+s*(w/2-.03), H/2, z+.02), (.09, H, .07), CR, 'trim')
    y = 0
    for k, f in enumerate(F):
        if k == 0:
            X = x+cuaben*w*.20; W.door(X, z, .50, 1.02, cua, arch=kieu in ('vom', 'dau')); Wx = x-cuaben*w*.22; W.window(Wx, .66, z, .52, .50, bars=True); thung(Wx, .28, z+.13, .62, '#c98f6c', hoa)
            if hien: W.awning(x, f+.02, z+.02, w*.94, .44, c0, CR, .17, 2*int(w/.34)//2+1)
        else:
            W.box((x, y, z+.03), (w+.06, .08, .12), CR, 'trim'); cy = y+f*.50; ww = .50; n = 1 if w < 1.75 else 2
            for q in range(n):
                X = x+(0 if n == 1 else (-1, 1)[q]*w*.235); W.window(X, cy, z, ww if n == 1 else .36, .62, arch=kieu == 'dau'); cua2(X, cy, z, ww if n == 1 else .36, .62, chop or cua) if n == 1 else None
            if ban and k == 1:
                W.box((x, y+.03, z+.20), (w*.80, .07, .40), CR, 'trim'); X = np.arange(x-w*.38, x+w*.39, .105); song(X, y+.06, y+.34, z+.38, cua); W.box((x, y+.35, z+.38), (w*.80, .035, .04), cua, 'trim'); la(x-w*.36, x+w*.36, y+.17, z+.43, .085); bong(x-w*.36, x+w*.36, y+.17, z+.52, hoa, r=.050)
            elif k >= 1: thung(x, y+.13, z+.13, .62, '#c98f6c', hoa)
        y += f
    if kieu == 'hoi':      # mái hồi nhọn quay ra phố
        rh = H+w*.42; W._roof(x0, x1, z, zb, H, rh, 'z', .13, 'tiles', mai, thick=.09, ridge=deco.mx(mai, '#7a4a5a', .25)); W.mesh([(x0, H, z), (x1, H, z), (x, rh, z)], [(0,1,2)], tuong, 'architecture', 'plaster', flip_to=(0,0,1)); W.add([cyl((x, H+w*.15, z), (x, H+w*.15, z+.05), .135, n=18)], CR, 'trim', res=.8); W.add([cyl((x, H+w*.15, z+.03), (x, H+w*.15, z+.065), .10, n=18)], '#a8d4ec', 'trim', res=.8)
    if kieu in ('vom', 'bac'):      # đầu hồi che mái: vòm tròn hoặc bậc thang
        a = w/2+.03
        P_ = [(-a, 0), (a, 0), (a, .22)]+([(a*.72*math.cos(t), .22+.44*math.sin(t)) for t in np.linspace(.05, math.pi-.05, 11)] if kieu == 'vom' else [(a*.66, .22), (a*.66, .42), (a*.33, .42), (a*.33, .62), (-a*.33, .62), (-a*.33, .42), (-a*.66, .42), (-a*.66, .22)])+[(-a, .22)]
        W.add(extr(P_, .14, (x, H-.01, z-.05)), tuong, 'trim'); W.box((x, H+.01, z+.03), (w+.10, .07, .16), CR, 'trim'); W.box((x, H+.03, (z+zb)/2), (w, .06, d), mai, 'roof'); W.add([cyl((x, H+.30, z+.0), (x, H+.30, z+.05), .15, n=18)], CR, 'trim', res=.8); W.add(extr(star(.10, .045), .02, (x, H+.30, z+.06)), cua, 'trim')
    if kieu == 'san':      # sân thượng có chậu cây, giàn
        W.box((x, H+.03, (z+zb)/2), (w+.08, .08, d+.08), CR, 'trim'); X = np.arange(x0+.06, x1, .14); song(X, H+.06, H+.35, z-.03, cua, .028); W.box((x, H+.36, z-.03), (w, .04, .05), cua, 'trim'); la(x0+.1, x1-.1, H+.22, z-.20, .15); bong(x0+.1, x1-.1, H+.32, z-.05, hoa, r=.065); W.box((x+.15, H+.48, z-1.2), (w*.55, .85, .8), tuong, 'architecture', 'plaster'); W.box((x+.15, H+.94, z-1.2), (w*.66, .09, 1.0), mai, 'roof', 'tiles')
    if kieu == 'dau':      # mái dốc bốn phía, cửa sổ con
        V_ = [(x0-.10, H, z+.10), (x1+.10, H, z+.10), (x1+.10, H, zb), (x0-.10, H, zb), (x0+.28, H+.72, z-.45), (x1-.28, H+.72, z-.45), (x1-.28, H+.72, zb+.4), (x0+.28, H+.72, zb+.4)]; W.mesh(V_, [(0,1,5,4), (1,2,6,5), (3,0,4,7), (4,5,6,7)], mai, 'roof', 'tiles', flip_to=(0,1,.4)); W.box((x, H-.02, z+.08), (w+.26, .09, .09), CR, 'trim'); W.box((x, H+.35, z-.05), (.42, .48, .34), CR, 'trim'); W.box((x, H+.33, z+.125), (.28, .32, .015), grad('#8cc0e6', '#e8f6fc', H+.18, H+.5), 'trim'); W.add(extr([(-.30, 0), (.30, 0), (0, .22)], .42, (x, H+.58, z-.04)), mai, 'roof')
W.paving(-8.3, 7.6, -2.95, -.10, 'paving', '#f6ecd8')
nha(-7.15, -2.95, 1.85, [1.34, 1.16], '#cfeadb', '#ee9078', 'hoi', '#e8806c', SAN, VANG)
nha(-5.20, -2.95, 1.80, [1.34, 1.12, 1.0], '#fdebb8', '#f0a888', 'san', LAM, LAM, HONG)
nha(-3.38, -2.95, 1.60, [1.34, 1.18], '#fbd3c8', '#e47e68', 'vom', NGOC, '#5aa89c', CR, cuaben=1)
nha(-1.66, -2.95, 1.66, [1.34, 1.20], '#cfe3f4', '#6c9cc4', 'hoi', '#5a86ba', '#ffc86a', HONG)
nha(3.55, -2.95, 1.66, [1.34, 1.14, .96], '#fde0bf', '#e88a70', 'dau', '#458a88', '#f0826c', VANG, cuaben=1)
nha(5.32, -2.95, 1.70, [1.34, 1.16], '#e6dcf4', '#9a8cc8', 'bac', '#8a76bc', '#9ad0d8', HONG)
nha(7.05, -2.95, 1.60, [1.34, 1.10], '#d4eee4', '#ee9a80', 'hoi', '#e08a5c', SAN, CR, cuaben=1)
# nhà của Lịch Nhỏ: hiên treo lịch bóc
for k, (t, c) in enumerate((('5', '#e8705c'), ('6', '#5a9cb4'), ('7', '#f0b040'))): so(-5.72+.52*k, 1.60-.02*(k % 2)+.0, -2.95+.62, .30, .30, t, dau=c, fg=c) if 0 else None
# dãy nhà sau thò mái lên cho phố có chiều sâu
for x, z, w, h, c, m in ((-6.3, -7.2, 2.6, 2.7, '#e4eef4', '#8cb0d0'), (-2.6, -7.6, 2.4, 3.1, '#fdf0dc', '#f0a890'), (4.4, -7.4, 2.6, 3.2, '#fbe6dc', '#b8a4d8')): W.house(x, z, w, 2.2, h, h+1.0, 'z', ('plaster', c), ('tiles', m), corner=None); W.window(x-.5, h-.5, z, .5, .6); W.window(x+.5, h-.5, z, .5, .6)
# tháp đồng hồ hình quyển lịch
TX, TZ = .93, -3.25; W.cyl((TX, 0, TZ-.45), .98, .12, '#f0e4cc', prof='stone'); W.cyl((TX, .12, TZ-.45), .84, .11, '#e6dcc8', prof='stone'); W.block(TX, TZ-.45, .95); W.clear(TX-1, TX+1, TZ-1.5, TZ+.6)
W.box((TX, 1.62, TZ-.45), (1.12, 2.84, .78), '#fff4dc', 'architecture', 'plaster')
for k in range(9): W.box((TX+.006*(k % 2), .46+.30*k, TZ-.45), (1.17, .035, .82), '#ecd9b4', 'trim')      # mép giấy xếp lớp hai bên
W.box((TX, 3.16, TZ-.45), (1.30, .34, .94), SAN, 'trim'); W.box((TX, 3.35, TZ-.45), (1.40, .07, 1.04), CR, 'trim')
W.box((TX, .32, TZ-.45), (1.26, .26, .92), '#e8b48c', 'trim')
W.add([ring((TX+q*.34, 3.28, TZ+.03), .12, .030, 'x', n=9) for q in (-1, 1)], '#8fa4bc', 'trim', res=.30)
W.sign('Phố Lịch Nhỏ', (TX, 2.66, TZ+.01), 1.04, .30, bg='#4a88a6', edge=CR)
W.box((TX, 1.66, TZ-.045), (.98, 1.56, .05), '#fffdf6', 'trim'); W.sign('Thứ Bảy', (TX, 2.26, TZ+.005), .84, .24, bg='#e8705c', edge='#fffdf6'); W.sign('12', (TX, 1.60, TZ+.005), .82, .92, bg='#fffdf6', fg='#e0584a', edge='#fffdf6')
W.mesh([(TX+.20, .89, TZ-.008), (TX+.49, .89, TZ-.008), (TX+.49, 1.16, TZ-.008), (TX+.30, .98, TZ+.06)], [(0,3,2), (0,1,3), (1,2,3)], '#f6e4c0', 'trim', flip_to=(0,0,1), bake=False)      # góc tờ lịch cong lên
W.door(TX, TZ+.0, .36, .58, '#8a5a44', arch=False) if 0 else None
W.add([cyl((TX, 3.38, TZ-.45), (TX, 3.50, TZ-.45), .46, n=24)], '#f0e4cc', 'trim', res=.8); W.add([cyl((TX, 3.84, TZ-.26), (TX, 3.84, TZ-.02), .42, n=30)], '#4a88a6', 'trim', res=1); W.add([cyl((TX, 3.84, TZ-.03), (TX, 3.84, TZ+.005), .345, n=30)], '#fffdf4', 'trim', res=1)
W.add([ell((TX+math.sin(a)*.275, 3.84+math.cos(a)*.275, TZ+.01), .020 if k % 3 else .032, .020 if k % 3 else .032, .008) for k, a in enumerate(np.linspace(0, 2*math.pi, 13)[:-1])], '#5c6d86', 'trim', res=.3); W.add([cap((TX, 3.84, TZ+.018), (TX-.10, 3.98, TZ+.018), .016), cap((TX, 3.84, TZ+.022), (TX+.06, 4.07, TZ+.022), .012), ell((TX, 3.84, TZ+.022), .030, .030, .012)], '#e0584a', 'trim', res=.4)
W.add(lathe([(.50, 0), (.46, .05), (.20, .26), (.05, .40), (0, .42)], (TX, 4.22, TZ-.16), n=24), lambda P, n: mix('#e47e68', '#ffb49c', ss(n[:,1]*.5+n[:,2]*.6, -.3, 1)), 'roof', res=.8); W.mark('noc', TX, 4.60, TZ-.16)
for s in (-1, 1): pt(W, TX+s*.80, TZ+.42, .16, .26, LAM, fl=(VANG, HONG)[s > 0])
# hiên lịch bóc: dây tờ lịch phơi trong gió là đạo cụ; quầy lịch trước nhà vàng
kitchen.stall(W, -5.0, -1.78, 1.5, .55, .55, '#f27a6a', CR); so(-5.38, .84, -1.86, .30, .28, '5'); so(-4.98, .84, -1.88, .30, .28, '6', dau='#5a9cb4', fg='#4a88a6'); so(-4.58, .84, -1.86, .30, .28, '7', dau='#f0b040', fg='#d88a2c')
W.sign('Lịch Mới', (-5.0, 1.62, -1.30), .82, .20, bg='#4a88a6', edge=CR) if 0 else None
for q in (-1, 1): W.cyl((-5.20+q*.82, 3.5, -3.25), .016, .86, CR, prof='trim', res=.3)
W.mark('phoi', -5.20, 4.28, -3.25)
# đồ dọc phố
W.lamp(-2.48, -1.95, 1.95, '#4f7a8c'); W.lamp(4.45, -1.95, 1.95, '#4f7a8c'); W.lamp(-8.5, -1.95, 1.95, '#4f7a8c')
deco.bike(W, 2.50, 0, -2.05, .92, '#e8705c', yaw=8); W.block(2.5, -2.05, .55, .12); W.bench(5.45, -1.95, 1.15, '#5aa4b8'); kitchen.vegbasket(W, -3.85, -2.15, 'lemon', .2, .2); pt(W, -7.9, -2.25, .16, .26, '#5a9cb4', fl=HONG)
for x, c, f in ((-6.6, '#f0a878', HONG), (-2.9, LAM, VANG), (-1.05, '#e08a5c', HONG), (3.1, LAM, CR), (6.15, '#f0a878', VANG)): pt(W, x, -2.25, .15, .25, c, fl=f)
# hòm thư
W.add([cyl((-3.25, 0, -1.9), (-3.25, .08, -1.9), .16, n=18), cyl((-3.25, .05, -1.9), (-3.25, .62, -1.9), .125, n=18), ell((-3.25, .62, -1.9), .135, .09, .135)], '#e8604c', 'trim', res=.6); W.box((-3.25, .50, -1.775), (.13, .025, .02), '#5a3a44', 'trim'); W.box((-3.25, .36, -1.778), (.14, .10, .015), CR, 'trim'); W.block(-3.25, -1.9, .16)
W.bunting((-.82, 2.36, -2.78), (.28, 2.9, -3.05), n=5, sag=.14); W.bunting((1.60, 2.9, -3.05), (2.75, 2.36, -2.78), n=5, sag=.14)
# bồn hoa giữa quảng trường nhỏ (chong chóng con cắm vào đây)
for x in (-.35, 2.2): W.box((x, .11, -2.72), (.62, .22, .30), '#f0d8b4', 'stone'); la(x-.28, x+.28, .27, -2.72, .12); bong(x-.28, x+.28, .32, -2.58, (HONG, VANG)[x > 0], r=.06); W.block(x, -2.72, .33, .17)
shr(W, 8.35, -2.3, .46, '#f8c0d0'); shr(W, -9.0, -2.6, .5, '#fff0b0'); W.tree(8.7, -4.3, 1.15); W.tree(-9.3, -4.6, 1.2); W.tree(2.6, -6.4, 1.1); W.fence(-13.2, -2.6, -9.9, -2.6, 'hedge')

# ═════ b · cây phượng cao nhất, hàng rào trường
W.zone('b'); CX, CZ = .95, -2.75
VO = lambda P, n: mix('#7a6068', mix('#a07c64', '#c8a482', ss(n[:,0]*-.3+n[:,2]*.6, -.1, .9)), ss(nz3(P*np.array([1,.35,1]), 7)*.7+n[:,2]*.4, -.6, .5))
goc = [(CX, -.05, CZ), (CX-.03, .55, CZ), (CX-.10, 1.15, CZ+.02), (CX-.12, 1.75, CZ+.02)]
canh = [([goc[3], (.42, 2.35, -2.52), (-.18, 2.78, -2.25), (-.85, 3.05, -2.05), (-1.50, 3.16, -1.95)], .150, .040), ([goc[3], (1.35, 2.35, -2.70), (2.10, 2.75, -2.65), (2.75, 3.0, -2.6)], .135, .045), ([goc[3], (.95, 2.6, -2.95), (1.15, 3.4, -3.05)], .125, .05), ([goc[2], (1.55, 1.62, -2.45), (2.30, 1.92, -2.30), (3.05, 2.00, -2.25)], .100, .035), ([(-.18, 2.78, -2.25), (-.42, 3.20, -2.5), (-.50, 3.6, -2.7)], .060, .03)]
W.clay([([cap(goc[0], goc[1], .40, .285), cap(goc[1], goc[2], .285, .235), cap(goc[2], goc[3], .235, .215)]+[cap((CX+math.cos(a)*.62, -.04, CZ+math.sin(a)*.55), (CX+math.cos(a)*.14, .52, CZ+math.sin(a)*.12), .075, .13) for a in (.3, 1.35, 2.5, 3.6, 4.7, 5.6)]+[tube(p, r0, r1) for p, r0, r1 in canh], VO)], voxel=.036, tris=2500, prof='wood', clay_amp=.010)
W.block(CX, CZ, .52); W.clear(CX-.9, CX+.9, CZ-.8, CZ+.8)
W.add([cap((-.93, 3.06, -2.03), (-1.04, 3.44, -1.99), .030, .014), cap((-.62, 2.97, -2.11), (-.50, 3.27, -2.02), .024, .012)], VO, 'wood', res=.4)      # chạc cành giữ chong chóng
W.mark('chac', -.93, 3.10, -1.96); W.mark('longc', -.42, 3.02, -2.05)
def tan(x, y, z, s): W.trees.append((W.x0+x, y-2.1*s, z, s)); W.add(ell((x, y, z-.05), .95*s, .62*s, .8*s), lambda P, n: mix(W.T['leaf'][0], W.T['leaf'][1], ss(n[:,1], -.5, .6)), 'foliage', res=.3, bake=False)
TAN = ((1.15, 4.25, -3.35, 1.0), (2.20, 3.90, -3.1, .86), (.10, 4.55, -3.75, .74), (3.0, 3.30, -2.85, .62), (3.2, 2.30, -2.5, .34))
for t in TAN: tan(*t)
rs = W.rs; hoa = []      # hoa phượng: chùm đỏ cam nổi trước tán lá
for (x, y, z, s), n in zip(TAN, (17, 14, 12, 10, 4)):
    for k in range(n): a, r = 2.399*k+x, math.sqrt((k+.6)/n)*.96; hoa.append((x+math.cos(a)*r*1.02*s, y+math.sin(a)*r*.82*s, z+1.16*s*math.sqrt(max(.30, 1-r*r*.75))))
dots(W, [(x, y, z) for x, y, z in hoa], .130, '#ee5b45', 'foliage'); dots(W, [(x+.15, y-.06, z+.02) for x, y, z in hoa], .105, '#ff7a58', 'foliage'); dots(W, [(x-.13, y+.05, z+.03) for x, y, z in hoa], .095, '#ff9878', 'foliage'); dots(W, [(x+.03, y+.09, z+.06) for x, y, z in hoa], .060, '#ffd8a0', 'foliage')
la(-1.62, -1.20, 3.24, -1.98, .11); la(-.62, -.36, 3.66, -2.72, .12)
# xích đu lốp ở cành thấp bên phải, chuồng chim nhỏ trên thân
W.add([cap((2.35, 1.90, -2.30), (2.35, .78, -2.30), .010)], '#e8d8b0', 'trim', res=.3); W.add([ring((2.35, .56, -2.30), .20, .075, 'z', n=14)], '#6a6480', 'trim', res=.42); W.block(2.35, -2.3, .28, .12)
W.box((.90, 1.46, CZ+.34), (.24, .26, .20), '#f6d8a8', 'trim'); W.add(extr([(-.18, 0), (.18, 0), (0, .15)], .28, (.90, 1.59, CZ+.34)), SAN, 'trim'); W.add([cyl((.90, 1.47, CZ+.44), (.90, 1.47, CZ+.447), .050, n=14)], '#7a5060', 'trim', res=.6); W.add([cap((.90, 1.38, CZ+.44), (.90, 1.38, CZ+.50), .010)], GOD, res=.3)
# bồn gạch tròn quanh gốc
W.add(lathe([(.93, -.02), (.94, .15), (.90, .18), (.77, .18), (.74, .10), (0, .10)], (CX, 0, CZ), n=40, kz=.84), lambda P, n: np.where(((np.sin(np.arctan2(P[:,2]-CZ, P[:,0]-CX)*20) > .0) & (np.hypot(P[:,0]-CX, (P[:,2]-CZ)/.84) > .75))[:,None], hexrgb('#f0b89c'), np.where((np.hypot(P[:,0]-CX, (P[:,2]-CZ)/.84) > .75)[:,None], hexrgb('#f8d0b4'), hexrgb('#a8805e'))), 'stone', res=1); la(CX-.66, CX+.66, .14, CZ+.52, .10); bong(CX-.62, CX+.62, .17, CZ+.62, CR, r=.05)
W.paving(-3.6, 7.6, -2.0, -.10, 'paving', '#f6ecd8'); W.clear(-3.8, 3.0, .9, 6.4)      # máy quay thấp ngước lên cây: bớt cỏ cao trước ống kính
# hàng rào trường: bệ kem, trụ có chóp xanh rêu, song xanh
def rao(x0, x1, z):
    W.box(((x0+x1)/2, .17, z), (x1-x0, .34, .16), '#fdecc8', 'stone'); W.box(((x0+x1)/2, .36, z), (x1-x0+.04, .05, .21), CR, 'trim'); n = max(1, round((x1-x0)/1.45))
    song(np.arange(x0+.1, x1, .145), .36, .94, z, '#5f9c88', .034); [W.add(cap((x0, y, z), (x1, y, z), .020), '#5f9c88', 'trim', res=.25) for y in (.50, .86)]
    for k in range(n+1): x = x0+(x1-x0)*k/n; W.box((x, .55, z), (.20, 1.10, .20), '#fff4dc', 'trim'); W.box((x, 1.13, z), (.27, .07, .27), '#7ab096', 'trim'); W.add(ell((x, 1.22, z), .07), VANG, 'trim', res=.4)
    W.block((x0+x1)/2, z, (x1-x0)/2+.1, .12); W.clear(x0, x1, z-.12, z+.12)
rao(-3.9, .2, -3.75); rao(1.75, 6.2, -3.75)
W.sign('Trường Làng', (5.2, 1.48, -3.62), 1.05, .28, bg='#458a88', edge=CR); [W.box((5.2+q*.42, .74, -3.66), (.06, 1.48, .06), GOD, 'wood') for q in (-1, 1)]
W.box((-2.55, .92, -3.60), (.98, .66, .05), GO, 'trim'); W.box((-2.55, .92, -3.57), (.86, .54, .02), '#8cc8a8', 'trim'); W.add(extr([(-.60, 0), (.60, 0), (0, .24)], .24, (-2.55, 1.26, -3.60)), SAN, 'trim')      # bảng tin có tranh
for x, y, c in ((-2.82, 1.02, '#fff4c8'), (-2.54, .96, '#ffd8d0'), (-2.26, 1.03, '#d8ecfa'), (-2.72, .78, '#d8f0d0'), (-2.38, .77, '#fff4c8')): W.box((x, y, -3.555), (.19, .15, .008), c, 'trim'); W.add([ell((x, y, -3.548), .035, .03, .004)], SAN, res=.35)
# góc trái: xe kem, ghế, xe đạp dựng rào
kitchen.stall(W, -4.95, -2.15, 1.35, .6, .60, '#7cc4cc', CR); W.sign('Kem Dừa', (-4.95, .36, -1.825), .74, .22, bg='#f0826c', edge=CR); W.add([cyl((-5.25+.22*k, .62, -2.1), (-5.25+.22*k, .74, -2.1), .075, .09, n=14) for k in range(4)], CR, 'trim', res=.5); [W.add(ell((-5.25+.22*k, .78, -2.1), .085, .075, .085), c, 'trim', res=.4) for k, c in enumerate(('#ffb4c0', '#fff0b8', '#b8e4c8', '#d8a888'))]
deco.bike(W, -3.25, 0, -3.35, .9, '#4a9cb0', yaw=4); W.block(-3.25, -3.35, .5, .1)
W.bench(-2.05, -2.62, 1.20, '#f0a878', back=True); W.mark('ghe', -2.05, .455, -2.60); W.lamp(-3.75, -2.35, 1.95, '#4f7a8c'); W.lamp(7.35, -2.45, 1.95, '#4f7a8c')
for x, s, f in ((-1.0, .36, '#fff0b0'), (-4.3, .42, '#f8c0d0'), (6.55, .46, '#f8c0d0')): shr(W, x, -3.30, s, f)
for x, c, f in ((-3.0, LAM, HONG), (4.75, '#e08a5c', VANG)): pt(W, x, -2.35, .16, .27, c, fl=f)
bong(-3.7, -.1, .16, -3.50, HONG, 15, .068); la(-3.7, -.1, .10, -3.56, .10); bong(1.9, 6.1, .16, -3.50, VANG, 16, .068); la(1.9, 6.1, .10, -3.56, .10)
W.tree(-5.6, -5.2, 1.15); W.tree(-2.4, -6.4, 1.05); W.tree(4.6, -6.6, 1.1); W.tree(6.9, -5.4, 1.0); W.tree(-7.6, -6.8, 1.2); W.tree(-4.2, -9.4, 1.25)

# ═════ c · trường làng
W.zone('c'); SX, SZ, SW, SD, SH = .75, -2.62, 6.1, 2.5, 1.64; SB = SZ-SD; sw = SB+.03; REU, REU2 = '#8ab894', '#6fa088'
NOSH[0] = True; W.room(SX, SZ, SW, SD, SH, wall=('plaster', '#fdf0d0'), floor=('floortile', '#fff4e2'), rtype='none', posts=CR, beam=CR, side=.80); NOSH[0] = False
W.box((SX, SH+.03, SZ-SD/2), (SW+.1, .05, SD), '#f4e6cc', 'roofo')
x0, x1 = SX-SW/2, SX+SW/2
W._rp = 'roofo'; W._roof(x0, x1, SZ+.12, SB-.1, SH+.10, 2.34, 'x', .36, 'curvedtile', REU, curve_=.42, ridge=None, trimcol=CR)
W.box((SX, 2.16, SZ-SD/2), (4.3, .46, 1.10), '#fff2d4', 'roofo'); [W.box((SX+q, 2.20, SZ-SD/2+.56), (.34, .20, .03), '#8cc0dc', 'roofo') or W.box((SX+q, 2.20, SZ-SD/2+.58), (.03, .20, .02), CR, 'roofo') for q in (-1.5, -.75, 0, .75, 1.5)]
W._roof(SX-2.15, SX+2.15, SZ-SD/2+.56, SZ-SD/2-.56, 2.36, 2.72, 'x', .30, 'curvedtile', REU, curve_=.36, ridge=REU2, trimcol=CR); W._rp = 'roof'
for s in (-1, 1): W.add([tube([(SX+s*2.35, 2.76, SZ-SD/2), (SX+s*2.55, 2.84, SZ-SD/2), (SX+s*2.66, 2.98, SZ-SD/2)], .055, .02)], REU2, 'roof', res=.5)
W.add(extr(star(.16, .07), .05, (SX, 2.94, SZ-SD/2+.02)), VANG, 'trim')
for s in (-1, 1): W.mesh([(x0 if s < 0 else x1, SH, SZ), (x0 if s < 0 else x1, SH, SB), (x0 if s < 0 else x1, 2.25, SZ-SD/2)], [(0,1,2)], '#fdf0d0', 'roofo', 'plaster', flip_to=(s,0,0))
W.sign('Trường Làng', (SX, 1.86, SZ+.52), 1.75, .34, bg='#458a88', edge=CR)
# trong lớp
W.box((SX, .32, sw+.01), (SW-.04, .56, .035), '#a8d8cc', 'trim'); W.box((SX, .62, sw+.02), (SW-.04, .05, .06), CR, 'trim')
W.box((SX-.25, 1.14, sw+.02), (1.96, .84, .05), GO, 'trim'); W.sign('a  ă  â  b', (SX-.25, 1.14, sw+.065), 1.74, .64, bg='#4f8474', fg='#fff8e0', edge='#c49464'); W.box((SX-.25, .74, sw+.09), (1.7, .03, .10), GO, 'trim')
W.window(SX-2.25, 1.12, SB, .80, .70); W.window(SX+1.62, 1.12, SB, .70, .70); clockL(W, SX+1.02, 1.42, sw, .13, SAN)
W.shelf(SX+2.55, SB+.24, .78, 1.30, .28, 4, '#d8a878', 'books'); W.table(SX-1.55, SB+.62, .78, .42, .46, id='bancc', col='#d8a878'); vz(W, SX-1.78, .51, SB+.60, LAM, HONG, .9); W.books(SX-1.40, .51, SB+.60, 4, .8)
for i, X in enumerate((SX-1.05, SX+.25, SX+1.55)): W.table(X, SZ-.95, .84, .36, .36, col=('#f0c890', '#f4b8a0', '#a8d0dc')[i]); W.box((X-.16, .425, SZ-.95), (.20, .025, .15), ('#e8705c', '#5a9cb4', '#f0b040')[i]); W.add([cap((X+.12, .42, SZ-.98), (X+.27, .42, SZ-.90), .010)], VANG, res=.3); stool(W, X, SZ-1.34, ('#5a9cb4', '#f0b040', '#e8806c')[i], .24)
for k, (x, c) in enumerate(((-2.95, '#ffd8d0'), (-2.66, '#fff0b8'))): pass
for k in range(5): x = SX+.98+.0*k
lampL(W, SX-1.0, 1.40, SZ-1.1, '#5a9cb4', .22); lampL(W, SX+1.3, 1.40, SZ-1.1, '#f0a04c', .22)
def vach(x, s, c0, c1): W.mesh([(x, .06, SB+.01), (x, .06, SB+SD*.80-.01), (x, SH-.02, SB+SD*.80-.01), (x, SH-.02, SB+.01)], [(0,1,2,3)], lambda P, n: mix(c0, c1, ss(P[:,1], 0, SH)), 'distant', flip_to=(s,0,0), bake=False)
vach(x0+.006, 1, '#f0d8a4', '#faecc8'); vach(x1-.006, -1, '#f4dcae', '#fcf0d0')
for s, X in ((1, x0+.03), (-1, x1-.03)):
    for k, c in enumerate(('#ffd0c4', '#c8e4f4', '#fff0b0')): z = SB+.55+.48*k; W.add([_sbox((X, 1.05+.08*(k % 2), z), .008, .15, .17, (0,0,0))], CR, 'trim'); W.add([_sbox((X+s*.010, 1.05+.08*(k % 2), z), .004, .12, .14, (0,0,0))], c, 'trim'); W.add([ell((X+s*.016, 1.05+.08*(k % 2), z), .004, .055, .055)], (SAN, LAM, '#6fb070')[k], 'trim', res=.4)
# cột hiên sơn hai màu
for X in (SX-1.55, SX+1.55): W.cyl((X, .02, SZ+.02), .060, SH, CR, prof='trim'); W.cyl((X, .02, SZ+.02), .075, .34, '#7ab096', prof='trim'); W.block(X, SZ+.02, .09)
# sân gạch, ô nhảy lò cò
W.paving(-3.9, 5.6, -2.45, -.10, 'floortile', '#fbe4cc')
for k, (i, j) in enumerate(((0,0), (1,-.5), (1,.5), (2,0), (3,-.5), (3,.5), (4,0))): x, z = -3.45+.34*i, -1.62+.34*j; c = (SAN, '#5a9cb4', VANG)[k % 3]; W.mesh([(x-.155, .016, z+.155), (x+.155, .016, z+.155), (x+.155, .016, z-.155), (x-.155, .016, z-.155)], [(0,1,2,3)], CR, 'trim', flip_to=(0,1,0), bake=False); W.mesh([(x-.125, .018, z+.125), (x+.125, .018, z+.125), (x+.125, .018, z-.125), (x-.125, .018, z-.125)], [(0,1,2,3)], c, 'trim', flip_to=(0,1,0), bake=False)
# bồn hoa trước hiên, cột cờ
for a, b, f in ((SX-2.95, SX-1.75, HONG), (SX+1.75, SX+2.95, VANG)): W.box(((a+b)/2, .11, SZ+.36), (b-a, .22, .30), '#f0b89c', 'stone'); W.box(((a+b)/2, .23, SZ+.36), (b-a+.06, .04, .36), CR, 'trim'); la(a, b, .30, SZ+.36, .12); bong(a+.05, b-.05, .35, SZ+.50, f, r=.062); W.block((a+b)/2, SZ+.36, (b-a)/2, .18)
W.block(.4, -1.2, .26)      # chỗ đặt chậu chong chóng giữa vòng nhảy: ai cũng đi vòng qua
FX, FZ = -3.35, -2.35; W.cyl((FX, 0, FZ), .30, .12, '#f0e4cc', prof='stone'); W.cyl((FX, .12, FZ), .20, .12, '#e6dcc8', prof='stone'); W.cyl((FX, .2, FZ), .030, 3.0, CR, prof='trim'); W.ball((FX, 3.24, FZ), .055, '#f0c45c', prof='trim'); W.block(FX, FZ, .32); W.mark('cot', FX+.03, 2.86, FZ)
# cầu trượt, bập bênh, cây
GX, GZ = 6.35, -2.75; W.box((GX-.55, .98, GZ), (.60, .06, .56), '#f0b040', 'trim'); W.add([cap((GX-.82+a*.54, 0, GZ+b*.24), (GX-.82+a*.54, 1.30, GZ+b*.24), .030) for a in (0, 1) for b in (-1, 1)], '#5a9cb4', 'trim', res=.4); W.add([cap((GX-1.10-.05*k*0, .18+.20*k, GZ-.22), (GX-1.10, .18+.20*k, GZ+.22), .018) for k in range(4)]+[cap((GX-1.12, 0, GZ+b*.22), (GX-.84, 1.0, GZ+b*.22), .024) for b in (-1, 1)], SAN, 'trim', res=.3)
q = [(GX-.26+1.35*t, 1.0-.86*(t**.85)+.10*max(0, t-.75)*4*.6, 0) for t in np.linspace(0, 1, 8)]; V_ = [(x, y+(.10 if e in (0, 3) else 0), GZ+(-.24, -.20, .20, .24)[e]) for x, y, _ in q for e in range(4)]; F_ = [(4*k+e, 4*k+e+1, 4*k+e+5, 4*k+e+4) for k in range(7) for e in range(3)]; W.mesh(V_, F_, '#f58a74', 'trim', flip_to=(0,1,0), smooth_=True); W.mesh([(a, b-.02, c) for a, b, c in V_], F_, '#e07460', 'trim', flip_to=(0,-1,0), smooth_=True, bake=False); W.block(GX, GZ, 1.1, .32)
W.add([cyl((GX-.55, 1.72, GZ), (GX-.55, 2.06, GZ), .52, .03, n=8)], lambda P, n: mix('#5a9cb4', CR, (np.sin(np.arctan2(P[:,2]-GZ, P[:,0]-GX+.55)*4) > 0)*.85), 'trim', res=1); W.add([cap((GX-.55, .98, GZ-.2), (GX-.55, 1.74, GZ-.05), .022)], CR, 'trim', res=.3)
W.tree(-3.3, -5.6, 1.1); W.tree(4.9, -6.2, 1.2); W.tree(7.9, -4.6, 1.15); W.tree(.4, -7.6, 1.2); pass
shr(W, 4.45, -2.75, .46, '#f8c0d0'); shr(W, 8.2, -2.3, .46, '#fff0b0'); shr(W, -2.75, -3.1, .40, '#f8c0d0'); W.lamp(5.2, -2.1, 1.95, '#4f7a8c'); W.fence(7.6, -3.3, 11.5, -3.3, 'hedge'); pt(W, 4.35, -2.2, .16, .28, LAM, fl=HONG)
W.zone('all', 0); forest_dry(W, .86); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
if os.environ.get('LIST'): report()
