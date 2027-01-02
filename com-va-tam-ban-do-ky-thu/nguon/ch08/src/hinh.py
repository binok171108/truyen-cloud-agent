# Dáng hầm kính: độ cao sàn theo x. Chép y ở đầu chapter-script.js, sửa một nơi thì sửa cả hai.
import numpy as np, math
HB = 3.2; MN = 3.05; HC = .70      # bờ biển, mặt nước, sàn khu c (đáy khu b là 0)
def doc(x, a, b, r=.2):
    t = min(1., max(0., (x-a)/(b-a)))
    if t < r: return t*t/(2*r*(1-r))
    if t > 1-r: return 1-(1-t)**2/(2*r*(1-r))
    return (t-r/2)/(1-r)
def H(x): return HB*(1-doc(x, -10.4, -1.6))+HC*doc(x, 4.6, 8.2)
ZC, RZ, RY = -.30, 1.52, 2.12      # tâm hầm theo z, nửa bề ngang, chiều cao
CX, CZ, CR, CH = 14.0, -.75, 3.05, 2.06      # Vòm Ngắm: tâm, bán kính, chiều cao
# chỗ bảy con cá dừng lại cho bé đếm (x, y, z, quay, kiểu): chép ở CA trong chapter-script.js
CA = [(.55,1.30,-2.55), (1.30,1.74,-2.85), (1.95,1.26,-2.50), (2.68,1.80,-2.80), (3.22,1.30,-2.50), (3.92,1.74,-2.80), (4.50,1.28,-2.55)]
