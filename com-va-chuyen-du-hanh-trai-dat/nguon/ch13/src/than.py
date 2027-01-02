# lưới cây thời Than Đá, dùng chung cho world.py và props.py của chương 13. Mỗi hàm thêm đỉnh, mặt, màu vào một giỏ M
import math, numpy as np
from claylib import hexrgb, mix, ss, nz3
class Gio:
    def __init__(s): s.V, s.F, s.C = [], [], []
    def them(s, V, F, C):
        b = len(s.V); s.V += [tuple(float(q) for q in v) for v in V]; s.F += [tuple(i+b for i in f) for f in F]; s.C += [np.asarray(c, float) for c in C]
def c_(h): return np.array(hexrgb(h) if isinstance(h, str) else h, float)
def tr(a, b, t): return c_(a)+(c_(b)-c_(a))*min(1, max(0, t))
def dv(v): v = np.array(v, float); return v/(np.linalg.norm(v) or 1)
def loe(y, R): return R*(1+1.05*math.exp(-max(y, 0)/(.55*R+.05))-.10*min(1, max(0, y)/6))      # bán kính thân theo độ cao: gốc loe
VO = ('#55506c', '#9a8a86', '#dcc4a4')      # khe tối ngả tím, mặt vảy, chóp sáng
def than_vay(M, P, R, n=10, hv=.15, vo=VO, mo=None, nho=.055, sd=1, loe_=True):
    """thân cây thân vảy: lưới hình thoi so le. P(y) -> (tâm, trục y) theo đoạn 0..H; R bán kính; hv nửa chiều cao một vảy; mo = (y0, y1) đoạn vảy còn mờ"""
    H, f = P; m = int(H/hv)+1; K = 2*n; V, C, F = [], [], []; q = np.random.default_rng(sd)
    for j in range(m+1):
        y = min(H, j*hv); o, ex, ez = f(y); r = loe(y, R) if loe_ else R*(1-.28*y/H)
        for k in range(K):
            a = 2*math.pi*k/K; tam = (j+k) % 2 == 0; ng = 1.0; 
            if mo and mo[0] < y < mo[1]: ng = .25
            rr = r*(1+(nho if tam else -nho*.55)*ng); d = ex*math.cos(a)+ez*math.sin(a); V.append(o+d*rr)
            s = .5+.5*(d @ dv((-.45, .25, .85))); base = tr(vo[0], vo[1], .30+.70*s); c = tr(base, vo[2], (.35+.65*s)*ng) if tam else tr(base, vo[0], .78*ng)
            if y < .5 and loe_: c = tr(c, '#6c9a6a', .55*(1-y/.5))      # chân cây ẩm phủ rêu
            C.append(c*q.uniform(.96, 1.03))
    for j in range(m):
        for k in range(K):
            a, b, c, d = j*K+k, j*K+(k+1) % K, (j+1)*K+(k+1) % K, (j+1)*K+k
            F += [(a, d, b), (b, d, c)] if (j+k) % 2 == 0 else [(a, d, c), (a, c, b)]
    M.them(V, F, C)
def thang(x, y0, z, nx=0., nz=0.):      # trục thẳng hơi nghiêng
    return lambda y: (np.array([x+nx*y, y0+y, z+nz*y]), np.array([1., 0, 0]), np.array([0., 0, 1]))
def nam(x0, y0, z0, x1, y1, z1):      # trục nằm từ gốc tới ngọn
    a, b = np.array([x0, y0, z0], float), np.array([x1, y1, z1], float); H = np.linalg.norm(b-a); d = (b-a)/H; ex = dv(np.cross(d, (0, 0, 1.))); ez = np.cross(d, ex); return H, (lambda s: (a+d*s, ex, ez))
def ong(M, pts, rs, col, n=6):      # ống nhiều cạnh qua các điểm
    V, F, C = [], [], []; p = [np.array(q, float) for q in pts]
    for i, o in enumerate(p):
        d = dv(p[min(i+1, len(p)-1)]-p[max(i-1, 0)]); e = dv(np.cross(d, (0, 0, 1.) if abs(d[2]) < .9 else (0, 1., 0))); g = np.cross(d, e)
        for k in range(n): a = 2*math.pi*k/n; v = e*math.cos(a)+g*math.sin(a); V.append(o+v*rs[i]); C.append(col(v, i/(len(p)-1)) if callable(col) else c_(col))
    F = [(i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k) for i in range(len(p)-1) for k in range(n)]; M.them(V, F, C)
def la_kim(M, o, d, L, w, ru, c0, c1, k=3):      # một lá dài mảnh, quay mặt về máy quay
    o, d = np.array(o, float), dv(d); V, C = [], []
    if k == 1:      # lá thoi hai tam giác
        p = o+d*L*.45+np.array([0, -ru*L*.2, 0]); e = o+d*L+np.array([0, -ru*L, 0]); s = dv(np.cross(e-o, (0, .12, 1.)))*w; M.them([o, p+s, e, p-s], [(0, 1, 2, 3)], [c_(c0), tr(c0, c1, .5), c_(c1), tr(c0, c1, .45)]); return
    for i in range(k+1):
        t = i/k; p = o+d*L*t+np.array([0, -ru*L*t*t, 0]); tg = d*L+np.array([0, -2*ru*L*t, 0]); s = dv(np.cross(tg, (0, .12, 1.)))*w*(math.sin(math.pi*min(1, .22+.78*t)) if i < k else .06); V += [p+s, p-s]; c = tr(c0, c1, t); C += [c, c]
    M.them(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(k)], C)
def chum(M, o, truc, L, n, q, c=('#2c7468', '#58a868', '#b4dc7c'), w=.030, xoe=1.0, ru=.35, k=2):      # chùm lá kim xòe ở đầu cành
    e = dv(np.cross(truc, (0, 0, 1.)) if abs(dv(truc)[2]) < .9 else (1., 0, 0)); g = np.cross(dv(truc), e)
    for i in range(n):
        a = i*2.39996+q.uniform(-.2, .2); u = (i+.5)/n; th = xoe*(.25+1.45*u); d = dv(truc)*math.cos(th)+(e*math.cos(a)+g*math.sin(a))*math.sin(th); sg = .5+.5*d[1]+.25*d[2]; la_kim(M, o, d, L*q.uniform(.8, 1.12), w, ru*q.uniform(.6, 1.3), tr(c[0], c[1], sg*.7), tr(c[1], c[2], sg), k)
def nhanh(G, M, o, d, L, r, bac, q, la=.42, nl=13, w=.030, mau=('#2c7468', '#58a868', '#b4dc7c'), vo=VO, k=2):      # cành rẽ đôi, rẽ đôi nữa; đầu cành là chùm lá
    o = np.array(o, float); p = o+dv(d)*L; ong(G, [o, p], [r, r*.72], lambda v, t: tr(vo[0], vo[2], .45+.45*(v @ dv((-.45, .3, .8)))), 6)
    if bac == 0: chum(M, p-dv(d)*.06, d, la, nl, q, w=w, c=mau, k=k); return
    a = q.uniform(0, 3.14); e = dv(np.cross(d, (math.sin(a), 0, math.cos(a)))); nhanh(G, M, p, dv(d)+e*.62, L*.72, r*.72, bac-1, q, la, nl, w, mau, vo, k); nhanh(G, M, p, dv(d)-e*.55, L*.66, r*.70, bac-1, q, la, nl, w, mau, vo, k)
def tau(M, o, az, L, W, len_, ru, m=10, c=('#2a7c64', '#56ae62', '#bce484'), nghieng=.8):      # tàu lá dương xỉ: gân cong, hai hàng lá chét thuôn
    o = np.array(o, float); h = np.array([math.cos(az), 0, math.sin(az)]); P = lambda t: o+h*L*(t-.12*t*t)+np.array([0, L*(len_*t-ru*t*t), 0]); V, F, C = [], [], []
    for i in range(5):
        t = i/4; p = P(t); tg = dv(P(t+.02)-p); s = dv(np.cross(tg, (0, .15, 1.)))*.011*L*(1.15-t); V += [p+s, p-s]; C += [tr('#4c7a4c', '#a4cc70', t)]*2
    F += [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(4)]; M.them(V, F, C); V, F, C = [], [], []
    for i in range(m):
        t = .14+.86*(i+.5)/m; p = P(t); tg = dv(P(t+.02)-p); sh = dv(np.cross(tg, (0, 1., 0))); sv = dv(np.cross(tg, (0, 0, 1.))); k = nghieng*abs(h[0]); s = dv(sh*(1-.55*k)+sv*(k+.05)); w = W*math.sin(math.pi*(.20+.80*t)**.85)*1.02+.02*L; hf = .52*L*.86/m*1.25; sg = min(1, .25+.75*t)
        for u in (1, -1):
            b = len(V); q = p+s*u*w*.5+tg*hf*.35; e = p+s*u*w+tg*hf*1.0-np.array([0, .16*w, 0]); V += [p, q+tg*hf*.62, e, q-tg*hf*.62]; F.append((b, b+1, b+2, b+3)); C += [tr(c[0], c[1], sg*.6), tr(c[1], c[2], sg*.55), tr(c[1], c[2], sg), tr(c[0], c[1], sg)]
    M.them(V, F, C)
def non(M, o, az, s, c0='#5c9a58', c1='#c8e88c'):      # ngọn non cuộn tròn như đầu đàn
    L = [(0, 0), (.03, .22), (.02, .42)]+[(.02+.10+(-.10*math.cos(a))*(1-a/9.5), .46+.11*math.sin(a)*(1-a/9.5)) for a in np.arange(.3, 7.2, .62)]; h = (math.cos(az), math.sin(az)); ong(M, [(o[0]+h[0]*a*s, o[1]+b*s, o[2]+h[1]*a*s) for a, b in L], [.030*s*(1-.55*i/(len(L)-1)) for i in range(len(L))], lambda v, t: tr(c0, c1, .3+.5*t+.3*v[1]), 5)
def moc_tac(M, x, y, z, h, r, q, dot=None, la=8, n=5, nx=0., c=('#3a8478', '#7cba86', '#c4e49a')):      # mộc tặc: thân có đốt, mỗi đốt một vòng lá mảnh xòe lên
    dot = dot or max(5, int(h/.37)); pts, rs, C0 = [], [], []
    for i in range(dot):
        y0, y1 = h*i/dot, h*(i+1)/dot; k = 1-.72*(i/dot)
        for yy, rr in ((y0+.004, 1.30), (y0+.18*(y1-y0), .95)): pts.append((x+nx*yy, y+yy, z)); rs.append(r*k*rr); C0.append(1 if rr > 1.2 else 0)
    pts.append((x+nx*h, y+h, z)); rs.append(r*.2); C0.append(0); m = len(pts)-1
    ong(M, pts, rs, lambda v, t: tr(tr(c[0], c[1], .5+.5*(v @ dv((-.4, .3, .85)))), '#f0e8b4' if 1 else c[2], .62*C0[int(round(t*m))]), n)
    for i in range(1, dot+1):
        k = 1-.70*(i/dot); L = h*(.17+.10*math.sin(math.pi*min(1, i/dot*1.15)))*(.55+.5*k)+.05; yy = h*i/dot
        for j in range(la): a = 2*math.pi*(j+.5*(i % 2))/la; la_kim(M, (x+nx*yy, y+yy, z), (math.cos(a)*.9, .62 if i < dot else 1.3, math.sin(a)*.9), L*q.uniform(.85, 1.1), .010+.012*L, .28, c[1] if i % 2 else tr(c[0], c[1], .5), c[2], 1)
