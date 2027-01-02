# Đường đua của chương 4: một công thức cho cả world.py, props.py và chapter-script.js (sửa ở đây thì sửa cả bên kịch bản)
import math
def muot(x, a, b): t = max(0, min(1, (x-a)/(b-a))); return t*t*(3-2*t)
CAO = 1.8; LEN = (5.2, 9.2); XUONG = (10.4, 16.2)
def cao(x): return CAO*muot(x, *LEN)*(1-muot(x, *XUONG))
def tam(x): return -1.4 - 1.6*muot(x, 4.6, 9.3)*(1-muot(x, 10.4, 16.0))
RONG = .86      # nửa bề rộng mặt nhựa, thêm viền .11
MAT = .03       # mặt nhựa cao hơn đất
