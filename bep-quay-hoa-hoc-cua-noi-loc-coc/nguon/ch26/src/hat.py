# vị trí 24 hạt nước: lúc lỏng (chen chúc, trượt qua nhau) → lúc đông (tổ ong 7 ô). Đường đi thẳng, không hạt nào đâm vào hạt nào. Ghi hat.json
import numpy as np, json, math
D, R = .215, .066; S3 = math.sqrt(3); V = {}
for q in range(-1, 2):
    for r in range(-1, 2):
        if abs(q+r) > 1: continue
        cx, cy = S3*D*(q+r/2), 1.5*D*r
        for k in range(6):
            a = math.radians(30+60*k); pt = (cx+D*math.cos(a), cy+D*math.sin(a)); any(math.hypot(pt[0]-v[0], pt[1]-v[1]) < .02 for v in V) or V.setdefault(pt, 1)
L = np.array(sorted(V)); assert len(L) == 24
HX, H0, H1 = .455, 0.0, .70
def relax(p, tgt, it, box=True):
    for _ in range(it):
        d = p[:, None]-p[None]; n = np.hypot(d[..., 0], d[..., 1])+np.eye(24)*9; o = np.clip(tgt-n, 0, None)/n; p = p+.5*(d*o[..., None]).sum(1)*.6
        p[:, 0] = np.clip(p[:, 0], -HX, HX); p[:, 1] = np.clip(p[:, 1], H0, H1)
    return p
def mind(a, b):
    m = 9
    for t in np.linspace(0, 1, 21):
        p = a+(b-a)*t; d = p[:, None]-p[None]; m = min(m, (np.hypot(d[..., 0], d[..., 1])+np.eye(24)*9).min())
    return m
rs = np.random.RandomState(3); best = None; CY = 2.5*D   # khối tổ ong, đáy ở 0
for _ in range(400):
    p = L*rs.uniform(.70, .84)+np.array([0, H1/2])+rs.normal(0, .02, (24, 2)); p = relax(p, .172, 400); m = mind(p, L+np.array([0, CY]))
    if best is None or m > best[0]: best = (m, p)
m, A = best; print('A->bang', m)
# khuấy: các điểm dừng trước A (lỏng trượt qua nhau), đi ngược từ A
W = [A]; p = A.copy()
for s in range(4):
    for tryk in range(60):
        q = p.copy(); w = rs.uniform(.10, .30)*(1 if s % 2 == 0 else 1); c = np.array([0, .35])
        d = q-c; q = c+np.stack([d[:, 0]*math.cos(w)-d[:, 1]*math.sin(w), d[:, 0]*math.sin(w)+d[:, 1]*math.cos(w)], 1)+rs.normal(0, .012, q.shape); q = relax(q, .165, 300)
        if mind(p, q) > .134: break
    print('khuay', s, mind(p, q), np.hypot(*(q-p).T).mean()); p = q; W.append(p)
E_ = [(i, j) for i in range(24) for j in range(i) if np.hypot(*(L[i]-L[j])) < D*1.05]; assert len(E_) == 30
json.dump(dict(long=A.round(3).tolist(), khuay=[w.round(3).tolist() for w in W[1:][::-1]], bang=(L+np.array([0, CY])).round(3).tolist(), noi=E_), open('hat.json', 'w'))
