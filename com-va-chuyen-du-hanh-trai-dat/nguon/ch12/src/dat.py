# hình đất chương 12 (tọa độ thế giới): a đồi cát lượn, b đáy thung lũng giữa hai dãy bậc đá, c bùn thoai thoải dốc lên tới mặt nước
import math, numpy as np
TRAN, TRAN_C = 6.4, 3.05      # trần nước khu a, b và khu c
def ss(x, a, b): t = np.clip((np.asarray(x, float)-a)/(b-a), 0, 1); return t*t*(3-2*t)
def dat(x, z, y):
    ka = 1-float(ss(x, -7.6, -5.2)); kc = float(ss(x, 6.6, 8.8)); kb = 1-ka-kc; s = -z
    a = float(ss(s, 3.0, 6.5))*(.34+.30*math.sin(x*.62+s*.35)+.16*math.sin(x*1.1-s*.5))+float(ss(s, 8, 20))*(1.5+1.0*math.sin(x*.30+s*.42))
    b = float(ss(s, 2.6, 5))*.07*math.sin(x*1.9+z*1.3)+float(ss(s, 9, 22))*1.3
    X = x-12; c = 2.9*float(ss(s+.34*X+.35*math.sin(X*.9), 4.6, 11.5))+.10*float(ss(s, 2.3, 4))*(math.sin(x*1.7+z*1.1)+.5*math.sin(x*3.1-z*2)); c += .55*float(ss(X, 4.5, 8))*float(ss(s, 1.6, 4))
    return .25*y+ka*a+kb*b+kc*c
