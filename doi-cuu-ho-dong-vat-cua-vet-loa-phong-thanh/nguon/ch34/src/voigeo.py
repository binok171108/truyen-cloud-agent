# Số đo chung của voi: đường vòi, khớp vòi (dùng cho animals.py và bộ giải dáng posing.py)
import numpy as np
Q0 = np.array([(.136, .203), (.157, .183), (.170, .158), (.176, .131), (.178, .104), (.177, .077), (.175, .050), (.173, .016)], float)   # tâm vòi khi thả thẳng
def spl(P, n=4):
    P = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(P)-2):
        a, b, c, d = P[i-1:i+3]
        for t in np.arange(n)/n: o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[P[-2]])
NJ = 10
def duong(kt=1.0):   # kt: vòi voi con ngắn hơn
    C = spl((Q0-Q0[0])*np.array([1, 1])*kt+Q0[0]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; L = s[-1]
    J = np.stack([np.interp(np.arange(NJ)/NJ*L, s, C[:, i]) for i in (0, 1)], 1); return C, s, L, J
def ban(s, L, k=1.0): return k*np.interp(s/L, [0, .12, .3, .5, .7, .88, 1], [.0345, .0315, .0265, .0215, .0175, .0145, .0135])
