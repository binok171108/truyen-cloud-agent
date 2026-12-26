# vị trí 13 bóng đạm trong giọt sữa: lưới ba ô sáu cạnh; tìm chỗ trôi ban đầu sao cho trên đường đi không bóng nào chạm nhau (in ra JSON cho chapter-script.js)
import numpy as np, math, json
S, YC, RB = .29, 1.06, .085; H = S*math.sqrt(3)/2
CE = [(0, YC+S), (-H, YC-S/2), (H, YC-S/2)]
L = []
for cx, cy in CE:
    for k in range(6):
        a = math.radians(30+60*k); p = (round(cx+S*math.cos(a), 4), round(cy+S*math.sin(a), 4))
        if not any(math.hypot(p[0]-q[0], p[1]-q[1]) < .01 for q in L): L.append(p)
E = [(i, j) for i in range(len(L)) for j in range(i+1, len(L)) if abs(math.hypot(L[i][0]-L[j][0], L[i][1]-L[j][1])-S) < .01]
ACID = [(-.62, 1.27), (.62, 1.27), (-.42, 1.44), (.42, 1.44)]
def half(y):   # nửa bề rộng giọt sữa ở độ cao y
    R, Y0, T = .84, .86, 2.06
    if y > 1.44: return .605*(T-y)/(T-1.443)
    return math.sqrt(max(0, R*R-(y-Y0)**2))
if __name__ == '__main__':
    r = np.random.default_rng(5); A = np.array(L); best = None
    for tr in range(1500):
        D = np.zeros_like(A); ok = True
        for i in r.permutation(len(A)):
            c = None
            for _ in range(120):
                a, m = r.uniform(0, 2*math.pi), r.uniform(.17, .30); d = np.array([math.cos(a), math.sin(a)])*m; p = A[i]+d
                if p[1] < .70 or abs(p[0]) > half(p[1])-.16: continue
                T = np.linspace(0, 1, 15)[:, None]; good = True; Pi = A[i]+d*(1-T)
                for q in ACID:
                    if np.min(np.hypot(*(Pi-np.array(q)).T)) < .145: good = False
                for j in range(len(A)):
                    if j != i and good and np.min(np.hypot(*(Pi-(A[j]+D[j]*(1-T))).T)) < .186: good = False
                if good: c = d; break
            if c is None: ok = False; break
            D[i] = c
        if ok: best = D; break
    print(tr, ok, len(L), len(E)); json.dump(best.round(3).tolist(), open('/tmp/19_net.json', 'w')); print(json.dumps(best.round(3).tolist()))
