# hình đất chương 10 (tọa độ thế giới): đáy biển cát phẳng có sống cát, vách ngăn ở x 6, bờ đất liền trống
import math, numpy as np
MAT_C = -.12      # khu c: mặt nước
XV = 5.9
def ss(x, a, b): t = np.clip((np.asarray(x, float)-a)/(b-a), 0, 1); return t*t*(3-2*t)
def dat(x, z, y):
    n1 = math.sin(x*1.3+z*.9)+.6*math.sin(x*2.7-z*1.7+1)
    v = (3.0+4.2*float(ss(-z, 3.2, 9)))*math.exp(-((x-XV-.30*math.sin(z*.8))/(1.0+.9*float(ss(-z, 6, 16))))**4)*float(ss(-z, 1.55, 3.1))*(1+.06*n1)      # vách ngăn: bên trái là rạn dưới nước, bên phải là vách đá cát trên bờ
    if x < XV: g = y*.55+.07*n1*float(ss(-z, 2, 5))+.55*float(ss(-z, 6, 12))*(1+.5*math.sin(x*.8))
    else: g = y*1.0+.05*n1*float(ss(-z, 2, 5))
    return g+v
