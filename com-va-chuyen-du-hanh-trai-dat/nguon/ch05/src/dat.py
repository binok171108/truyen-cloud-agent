# hình đất dùng chung cho world.py và props.py của chương 5
import math, numpy as np
def ss(x, a, b): t = np.clip((np.asarray(x, float)-a)/(b-a), 0, 1); return t*t*(3-2*t)
# ── khu b (tọa độ riêng của khu): sườn bậc thang, máng nước, lòng chảo
CHAO = (-1.95, -2.80, 2.30, 1.38)      # tâm x, z, nửa rộng, nửa sâu
MANG = np.array([(1.5,-10.6), (.1,-9.7), (1.25,-8.5), (-.55,-7.5), (.55,-6.4), (-1.35,-5.5), (-1.05,-4.75), (-1.75,-4.0), (-1.85,-3.2)], float)
def cr(P, n=10):
    P = np.asarray(P, float); O = []
    for i in range(len(P)-1):
        a, b, c, d = P[max(0,i-1)], P[i], P[i+1], P[min(len(P)-1,i+2)]
        for t in np.linspace(0, 1, n, endpoint=False): O.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(O+[P[-1]])
MG = cr(MANG, 12); NB, CB, TR = 5, .68, .98      # số bậc, cao mỗi bậc, sâu mỗi bậc
def bac(x, z):      # cao của sườn bậc, chưa khoét máng
    x = np.asarray(x, float); z = np.asarray(z, float)
    d = (-z-4.35+.50*np.sin(x*.75+.6)+.22*np.sin(x*2.1+z*.6))/TR
    q = np.minimum(np.minimum(d, (6.1-x+.35*np.sin(z*1.3))/.85), (x+8.2+.35*np.sin(z*1.1+2))/.95); q = np.clip(q, -1, NB-.02)
    f = np.floor(q); k = q-f; y = CB*(f+ss(k, .0, .22))+.05*ss(k, .0, .16)*(1-ss(k, .16, .5))      # mép bậc hơi gờ lên
    return np.where(q <= 0, -.06, y)
def gan(x, z):      # khoảng cách tới máng nước
    x = np.asarray(x, float); z = np.asarray(z, float); return np.min(np.hypot(x[...,None]-MG[:,0], z[...,None]-MG[:,1]), -1)
def suon(x, z):
    y = bac(x, z); g = gan(x, z); return y-.20*(1-ss(g, .20, .52))*ss(y, .05, .3)+.05*np.exp(-((g-.60)/.14)**2)*ss(y, .05, .3)
def dong():      # đường nước 3D chạy trên mặt máng, cách đều
    P = cr(MANG, 60); y = suon(P[:,0], P[:,1])+.055; y = np.where(y < .1, np.linspace(0,1,len(y))*0+y, y); Q = np.stack([P[:,0], y, P[:,1]], 1)
    x0, z0, a, b = CHAO; rr = np.hypot((Q[:,0]-x0)/a, (Q[:,2]-z0)/b); Q[:,1] = np.where(Q[:,1] < .12, longchao(rr)+.05, Q[:,1])
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; t = np.linspace(0, s[-1], 141); return np.stack([np.interp(t, s, Q[:,i]) for i in range(3)], 1)
PC = [(0,-.60), (.3,-.56), (.58,-.42), (.82,-.16), (.95,.05), (1.06,.11), (1.18,.06), (1.34,-.03)]
def longchao(r): return np.interp(r, [p[0] for p in PC], [p[1] for p in PC])
# ── khu c: lòng biển (tọa độ thế giới)
def mep(x): return 2.15+.28*np.sin(x*.9+1)+.5*ss(abs(x-12), 3.5, 7)
def longbien(x, z):
    r = math.hypot((x-12.5)/1.3, z+8.6); return float(np.interp(r, [0,2,5,9,14,25,60], [-2.8,-2.6,-1.95,-1.3,-.98,-.78,-.72]))
def dat(x, z, y):
    y = y*(1-float(ss(x, -14, -4)*ss(-z, 10, 14))); e = 5.6-max(0, -z-13)*1.15; M = float(ss(x, e, e+2.6+max(0, -z-11)*.7)*ss(-z, mep(x), mep(x)+1.1)); return y*(1-M)+longbien(x, z)*M
