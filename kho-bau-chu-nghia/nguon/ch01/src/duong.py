# đường leo của ếch dọc thành giếng (toạ độ thế giới; khu giếng ở x 0). Kịch bản dùng đúng dãy này: xem chapter-script.js
import numpy as np
DUONG = [(.50,.205,-1.02), (.12,.50,-1.26), (.38,.80,-1.38), (.88,1.08,-1.28), (1.16,1.37,-1.04), (1.40,1.785,-.80)]
def cr(t):
    P = np.array(DUONG, float); N = len(P)-1; x = min(max(t,0),1)*N; i = min(N-1, int(x)); u = x-i; A, B, C, D = P[max(0,i-1)], P[i], P[i+1], P[min(N,i+2)]
    return .5*(2*B+(C-A)*u+(2*A-5*B+4*C-D)*u*u+(3*B-A-3*C+D)*u**3)
HATS = [tuple(cr((k+.5)/14)+np.array([0,.10,.17])) for k in range(14)]
