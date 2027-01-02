# hình đất, màu nước dùng chung cho world.py và props.py của chương 7 (tọa độ thế giới)
import math, numpy as np
SURF, ZT = 1.42, -1.55      # khu a: mặt nước vịnh cao 1,42 m; mặt cắt của nước ở z -1,55 (nhóm bạn đứng trước, bong bóng lấn vào nước)
NUOC_C = -.10      # khu c: mặt nước biển Úc
def ss(x, a, b): t = np.clip((np.asarray(x, float)-a)/(b-a), 0, 1); return t*t*(3-2*t)
def dat(x, z, y):
    n1 = math.sin(x*1.3+z*.9)+.6*math.sin(x*2.7-z*1.7+1); n2 = math.sin(x*.55+z*.38+1.2)
    def ridge(x0, h): w = 1.15+.75*float(ss(-z, 7, 15)); return (h+3.4*float(ss(-z, 7, 15)))*math.exp(-((x-x0-.35*math.sin(z*.7))/w)**2)*float(ss(-z, 1.75, 3.5))*(1+.10*n1)      # sống núi ngăn khu, càng xa càng cao để che khu bên
    if x < -6.4: g = -.30*float(ss(-z, 1.5, 9))-.35*float(ss(-z, 9, 16))+.04*n1*float(ss(-z, 1.5, 4))      # vịnh: cát thoải dần
    elif x < 6.4: g = y*1.15+(.10*n2+.05*n1)*float(ss(-z, 2.2, 5))*1.2      # đồng băng, tuyết gợn
    else:      # bờ biển Úc: biển giữa hai cồn
        bien = -.62*float(ss(-z, 1.55, 2.7))-.9*float(ss(-z, 7, 14)); con = lambda d: (.34+.95*float(ss(-z, 2.2, 6))+.10*n1)*float(ss(-z, 1.5, 2.6))*d
        t = float(ss(9.9-x+.35*math.sin(z*.9), 0, 1.7)); p = float(ss(x-18.3+.4*math.sin(z*.8), 0, 2.0))*(1-float(ss(-z, 9, 16))); t *= 1-float(ss(-z, 9, 16)); g = bien*(1-max(t, p))+con(max(t, p)); k = 1-float(ss(math.hypot(x-8.35, (z+2.5)*1.05), 1.35, 2.1)); g = g*(1-k)+.34*k*float(ss(-z, 1.1, 1.9))      # bãi phẳng cho máy đậu
    return g+ridge(-5.9, 3.5)+ridge(6.1, 3.5)
