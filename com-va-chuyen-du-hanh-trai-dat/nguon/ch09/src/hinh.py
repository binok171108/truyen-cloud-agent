# hình đất và số đo dùng chung cho world.py và props.py của chương 9 (tọa độ thế giới)
import math, numpy as np
A, B_, D_, C, E_ = -12, 0, 12, 25, 33.5
BIEN_A, VINH_Y = -.16, -.12      # mặt biển bờ đá; mặt nước vịnh đồng băng
def ss(x, a, b): t = np.clip((np.asarray(x, float)-a)/(b-a), 0, 1); return t*t*(3-2*t)
def dat(x, z, y):
    n1 = math.sin(x*1.3+z*.9)+.6*math.sin(x*2.7-z*1.7+1); n2 = math.sin(x*.55+z*.38+1.2); f = lambda a, b: float(ss(-z, a, b)); go = lambda x0, h, w: (h+2.6*f(7, 15))*math.exp(-((x-x0-.35*math.sin(z*.7))/(w+.8*f(7, 15)))**2)*f(1.9, 3.6)*(1+.10*n1)
    if x < -6: g = .05*n1*f(1.6, 3)
    elif x < 6: g = .03*n1*f(1.5, 3)+1.4*f(8, 12)+.9*f(2, 4)*float(ss(abs(x), 4.6, 6))      # lòng khe băng
    elif x < 18.5: g = y*1.3+(.10*n2+.05*n1)*f(2.2, 5)
    else:      # đáy biển: sâu bên trái, bãi cát nông bên phải là bậc thềm cao dần
        g = y*.7+.06*n2*f(1.8, 4); k = float(ss(x, 29.2, 31.4)); g += k*(.55*f(1.9, 3.6)+.45*f(4.2, 5.8)+.5*f(6.5, 9))*(1+.08*n1)
    return g+go(-6.1, 1.7, 1.0)+go(6.2, 1.6, 1.0)+go(18.6, 2.6, 1.2)
# vây đá đen ở bờ biển (x trong khu, z, dài, cao, dày, xoay, ngả, hạt)
VAY = [(-5.9,-4.4,2.6,2.9,.42,14,20,1), (-5.0,-5.3,2.2,2.2,.38,12,22,2), (-4.9,-3.75,1.5,1.25,.30,16,24,3), (4.75,-4.3,2.5,3.3,.46,-16,-18,4), (5.45,-3.3,1.9,2.2,.36,-14,-20,5), (3.75,-5.3,2.0,2.3,.36,-18,-16,6),
       (.35,-7.6,2.6,2.5,.44,8,26,7), (1.35,-8.5,2.2,3.5,.44,10,24,8), (-.75,-8.2,1.8,1.5,.36,8,28,9), (-3.3,-10.5,3.0,3.6,.5,-10,-22,10), (-7.6,-9.0,3.2,4.0,.55,12,18,11), (5.2,-9.6,3.0,3.9,.5,-12,-24,12), (-1.9,-15,3.6,4.2,.6,10,24,13), (3.2,-16,3.6,3.6,.6,-10,-22,14)]
def vien_vay(L, h, sd, m=9):      # đường viền một phiến đá nghiêng: chân rộng, sống lưng lởm chởm vuốt về một phía
    q = np.random.default_rng(sd); xs = np.linspace(-.5, .5, m); top = [(x*L*(.96-.10*abs(x)), h*(.34+.66*math.exp(-((x-.10)/.27)**2))*q.uniform(.90,1.06)) for x in xs]
    return [(-L*.56, -.35)]+top+[(L*.56, -.35)]
def goc_vay(v, P, g):      # điểm (x dọc phiến, y cao, t bề dày) -> tọa độ khu
    x, z, L, h, t, yaw, ng, sd = v; out = []; cy, sy, a = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)), math.radians(ng)
    for px, py, pt in P: lx = px+math.tan(a)*py*.75; out.append((x+lx*cy+pt*sy, g+py, z-lx*sy+pt*cy))
    return out
# vịnh ở đồng băng (x trong khu)
VINH = (-4.6, 5.0, -6.2, -2.55)
def manh_bang():      # mười hai tấm băng nhiều cạnh lát kín mặt vịnh: [(tâm x, tâm z, [viền])]
    q = np.random.default_rng(12); out = []; W_ = 2.02; J = {}
    def nut(i, j): 
        if (i,j) not in J: J[i,j] = (-5.35+W_*i+(W_*.42 if j % 2 else 0)+q.uniform(-.24,.24), -6.75+1.52*j+q.uniform(-.16,.16)*(0 < j < 3))
        return J[i,j]
    for j in range(3):
        for i in range(5):
            P = [nut(i,j), nut(i+1,j), nut(i+1,j+1), nut(i,j+1)]; c = np.mean(P, 0); V = []
            for k in range(4):
                a, b = np.array(P[k]), np.array(P[(k+1) % 4]); V += [a*.90+b*.10, a*.5+b*.5+(c-(a+b)/2)*q.uniform(-.05,.05), a*.10+b*.90]
            out.append((float(c[0]), float(c[1]), [tuple(c+(np.array(p)-c)*.965) for p in V]))
    return out
