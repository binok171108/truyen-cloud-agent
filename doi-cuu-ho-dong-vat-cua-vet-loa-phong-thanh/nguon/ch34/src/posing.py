# Giải dáng vòi: mười góc khớp (độ) sao cho đầu vòi tới đúng chỗ, cong đều, không xuyên đầu, chân, đất. python3 posing.py
import numpy as np, json
def least_squares(f, x, bounds):   # Levenberg–Marquardt gọn
    class O: pass
    x = np.array(x, float); r = f(x); c = r @ r; lam = 1.
    for _ in range(160):
        Jm = np.stack([(f(x+np.eye(len(x))[i]*.02)-r)/.02 for i in range(len(x))], 1); A = Jm.T @ Jm; g = Jm.T @ r; ok = False
        for _ in range(9):
            y = np.clip(x-np.linalg.solve(A+lam*np.diag(np.diag(A)+1e-6), g), *bounds); q = f(y); d = q @ q
            if d < c: ok = c-d > 1e-7; x, r, c = y, q, d; lam *= .4; break
            lam *= 3
        if not ok: break
    o = O(); o.x = x; o.cost = c; return o
from voigeo import *
C, S, L, J = duong(1.0); E = np.vstack([J, C[-1]]); V0 = np.diff(E, axis=0)
HEAD = [((.099, .211), .043), ((.092, .250), .027), ((.106, .188), .027), ((.115, .222), .034)]
def fk(a, ph=0, kt=1):   # vị trí khớp + đầu vòi; ph: góc đầu
    rot = lambda t: np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]); N = np.array([.066, .205]); t = np.radians(ph); p = N+rot(t) @ (E[0]-N); o = [p]
    for i in range(NJ): t += np.radians(a[i]); p = p+rot(t) @ V0[i]; o.append(p)
    return np.array(o), t
def day(o): return np.vstack([np.outer(1-t, o[i])+np.outer(t, o[i+1]) for i in range(NJ) for t in (np.array([0, .5]),)]+[o[-1:]])
RR = ban(np.linspace(0, L, 2*NJ+1), L)
def cham(a, ph=0, vat=(), jaw=0):   # khoảng hở nhỏ nhất với đầu, chân, đất, vật
    o, _ = fk(a, ph); D = day(o); rot = np.radians(ph); N = np.array([.066, .205]); m = []
    for c, r in HEAD[:3]: v = np.array(c)-N; c2 = N+np.array([v[0]*np.cos(rot)-v[1]*np.sin(rot), v[0]*np.sin(rot)+v[1]*np.cos(rot)]); m.append(np.linalg.norm(D-c2, axis=1)[5:]-r-RR[5:])
    x = D[:, 0]; q = np.maximum(.046-.0-.0, 0); d = np.hypot(np.maximum(np.abs(x-.046), 0), .034)-.0215-RR; m.append(np.where(D[:, 1] < .15, d, 9)[3:])
    m.append(D[4:, 1]-RR[4:]*.9)
    for c, r in vat: m.append(np.linalg.norm(D-np.array(c), axis=1)-r-RR)
    return np.concatenate(m)
def giai(tip, d, ph=0, vat=(), x0=None, w=.010, tw=1, sm=.02):
    d = np.array(d, float); d /= np.linalg.norm(d)
    def f(a):
        o, t = fk(a, ph); e = o[-1]-o[-2]; e /= np.linalg.norm(e); return np.concatenate([(o[-1]-tip)*400, (e-d)*3*tw, a*w, np.diff(a)*sm, np.minimum(cham(a, ph, vat)-.0015, 0)*300])
    best = None
    for s in ([x0] if x0 is not None else [np.full(NJ, k) for k in (-25, -12, 0, 12, 25)]):
        r = least_squares(f, s, bounds=(-46, 46)); best = r if best is None or r.cost < best.cost else best
    return best.x
P = {}
P['nghi'] = (giai((.186, .030), (-.25, -1)), 0)
P['nhung'] = (giai((.180, .034), (0, -1)), 0)
P['uong'] = (giai((.188, .010), (0, -1), -9), -9)
P['thang'] = (giai((.200, .044), (-.1, -1), 0), 0)
P['nhac'] = (giai((.192, .070), (-1, .05), 4), 4)
P['mieng'] = (giai((.140, .1535), (-.95, .35), 12, w=.02), 12)
P['hot'] = (giai((.176, .010), (-.75, -.6), -4), -4)
P['vung'] = (giai((.245, .285), (-.1, 1), 8), 8)
P['lung'] = (giai((.085, .335), (-.9, -.35), 8), 8)
P['cho'] = (giai((.215, .072), (-.1, -1), 0), 0)
BE = (.240, .058); P['kep'] = (giai((.2375, .0675), (-.04, -1), 0), 0); P['kepcao'] = (giai((.262, .140), (.45, -.8), 0), 0)
CB, RB, PC = np.array([.166, .104]), .0105, -10
def vong(a, n0=6):
    o, t = fk(a, PC); m = (o[n0-1:-1]+o[n0:])/2; q = np.linalg.norm(np.vstack([o[n0:], m[1:]])-CB, axis=1); return np.concatenate([(q-(RB+.0170))*400, a*.004, np.diff(a[:n0])*.02, np.minimum(cham(a, PC, [(CB, RB)])-.0008, 0)*400])
lo_, hi_ = np.r_[np.full(5, -20), np.full(5, -48)], np.r_[np.full(5, 40), np.full(5, -8)]
b = None
for s in (np.r_[np.full(5, 15), np.full(5, -40)], np.r_[np.full(5, 25), np.full(5, -30)], np.r_[np.full(5, 5), np.full(5, -42)]):
    r = least_squares(vong, s, bounds=(lo_, hi_)); b = r if b is None or r.cost < b.cost else b
P['cuon'] = (b.x, PC)
def moc(a): return np.concatenate([(a-b.x*np.r_[np.ones(5), np.full(5, .25)])*.02, np.minimum(cham(a, PC, [(CB, RB+.004)])-.001, 0)*400])
P['mooc'] = (least_squares(moc, b.x*np.r_[np.ones(5), np.full(5, .25)]+np.r_[12, np.zeros(9)], bounds=(-48, 48)).x, PC); a = b.x.copy(); a[0] += 9; a[1] += 9; a[2] += 6; P['nang'] = (a, 6)
for k, (a, ph) in P.items(): o, _ = fk(a, ph); print(k, np.round(a).astype(int).tolist(), 'tip', o[-1].round(3), 'hở', cham(a, ph).min().round(4), 'vat' if k in ('cuon', 'mooc') else '', cham(a, ph, [(CB, RB)])[-21:].min().round(4))
def chuyen(x, y, vat=(), n=12):
    (a, p), (b_, q) = P[x], P[y]; return min(cham(a+(b_-a)*t, p+(q-p)*t, vat).min() for t in np.linspace(0, 1, n)).round(4)
for x, y in (('nghi', 'nhung'), ('nhung', 'nhac'), ('nhac', 'mieng'), ('mieng', 'nghi'), ('hot', 'vung'), ('vung', 'lung'), ('nghi', 'hot'), ('uong', 'nhac'), ('cho', 'nhung'),  ('cho', 'kep'), ('kep', 'kepcao')): print(x, '->', y, chuyen(x, y))
for x, y in (('cho', 'mooc'), ('mooc', 'cuon')): print(x, '->', y, chuyen(x, y, [(CB, RB)]))
json.dump({k: [round(float(v), 1) for v in a]+[ph] for k, (a, ph) in P.items()}, open('/tmp/34_dang.json', 'w'))
from PIL import Image, ImageDraw
im = Image.new('RGB', (5*380, 3*400), 'white'); d = ImageDraw.Draw(im); Z = 1000
for i, (k, (a, ph)) in enumerate(P.items()):
    ox, oy = (i % 5)*380+20, (i//5)*400+385; c = lambda p, r, f=None, o='#444': d.ellipse([ox+(p[0]-r)*Z, oy-(p[1]+r)*Z, ox+(p[0]+r)*Z, oy-(p[1]-r)*Z], f, o); [c(q, r) for q, r in HEAD]; o, _ = fk(a, ph); [c(p, r, '#9ab') for p, r in zip(day(o), RR)]; d.rectangle([ox+24, oy-140, ox+68, oy]); d.text((ox, oy-375), k, 'red'); k in ('cuon', 'mooc', 'nang', 'cho') and c(CB, RB, '#a63')
im.save('/tmp/34_dang.png')
