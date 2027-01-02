# số đo chung của chương 11 (tọa độ thế giới cho đất, tọa độ trong khu cho đá)
import math, numpy as np
X1, X2 = -9.4, 8.9      # hai dải đá ngăn: biển | bờ đá | vịnh lạnh
MAT_B, MAT_C = -.14, -.12      # mực nước lúc đầu
def ss(x, a, b): t = np.clip((np.asarray(x, float)-a)/(b-a), 0, 1); return t*t*(3-2*t)
DAY_Z = (-20, -11.5, -10.5, -6.2, -4.6, -3.8, -2.6, -1.75, 0); DAY_Y = (0, .1, -1.25, -1.05, -.66, -.38, -.35, 0, 0)      # đáy vịnh khu c, thoải dần ra sâu
def dat(x, z, y):
    n1 = math.sin(x*1.3+z*.9)+.6*math.sin(x*2.7-z*1.7+1); f = lambda a, b: float(ss(-z, a, b))
    v1 = (1.3+4.4*f(3.6, 10))*math.exp(-((x-X1-.35*math.sin(z*.7))/(1.5+1.2*f(6, 16)))**2)*f(1.9, 3.5)*(1+.07*n1)
    v2 = (1.2+3.2*f(5, 12))*math.exp(-((x-X2-.25*math.sin(z*.9))/(1.3+1.0*f(7, 16)))**2)*f(2.6, 4.4)*(1+.08*n1)
    if x < X1: g = y*.5+.06*n1*f(2, 5)+.5*f(6, 12)*(1+.5*math.sin(x*.9))
    elif x < X2: g = y*.8+.03*n1*f(1.6, 4)+(1.5*f(3.4, 6.6)+1.6*f(7, 12))*float(ss(-x, 2.6, 5.4))
    else: g = y*.9+.04*n1*f(1.8, 4)+float(np.interp(z, DAY_Z, DAY_Y))*float(ss(x, 11.9, 13.2)*ss(-x, -20.9, -19.6))
    return g+v1+v2
# ───── khu b: cụm đá tròn sát mép nước, nơi rêu bám (tâm x, y, z, nửa rộng, nửa cao, nửa sâu)
DAB = [(2.05,.38,-2.95,1.15,.88,.80), (.72,.20,-2.55,.74,.54,.58), (3.42,.20,-2.65,.78,.60,.60), (2.72,.05,-1.98,.60,.34,.42), (1.50,.03,-1.90,.56,.27,.38)]
def mat_da(e, a, c, k=1.0):      # điểm trên mặt hòn đá: a = xoay quanh trục đứng (0 là nhìn về máy quay), c = độ cao (90 là đỉnh)
    a, c = math.radians(a), math.radians(c); d = np.array([math.sin(a)*math.cos(c), math.sin(c), math.cos(a)*math.cos(c)]); q = d/np.array(e[3:]); return np.array(e[:3])+d/np.linalg.norm(q)*k
def phap(e, p): g = (np.array(p)-np.array(e[:3]))/np.array(e[3:])**2; return g/np.linalg.norm(g)
# mảng rêu: (hòn, a, c, bán kính)
REU = [(4,-5,50,.24), (3,-15,52,.26), (1,25,42,.30), (0,-8,38,.34), (4,-65,42,.20), (3,55,42,.22), (0,-38,62,.34), (1,-35,55,.27), (2,-22,42,.32), (0,30,60,.36), (2,30,62,.28)]
# dải lá dẹt (cây giống rêu): (hòn, a, c, cỡ)
DEP = [(4,48,34,.9), (3,15,24,.9), (1,-12,18,1.0), (0,18,22,1.1)]
VUNG = [(-2.85,-1.62,.44,.33), (-1.78,-1.70,.46,.34), (-.72,-1.62,.44,.33)]      # ba vũng nước
# ───── khu c: đồi đá trơ bên phải, băng phủ dần lên
NUI = [(4.2,.2,-5.0,1.8,1.55,1.3), (6.4,.1,-4.4,1.5,1.05,1.1), (2.9,.0,-7.0,1.5,1.9,1.2), (6.0,.3,-7.2,2.0,2.3,1.4)]
