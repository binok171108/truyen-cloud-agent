# số đo chung của world.py và props.py
import math, numpy as np
HX, HZ, HR, NG = 1.9, -13.2, 5.5, 11.0      # hố: tâm (so với khu a), bán kính vành, độ nghiêng của sườn đất
def doc(x, z): return .195*min(13.5, max(0, -z-6.3))      # sườn đất thoai thoải phía sau khu a, hố nằm trên đó
PH = [(0,.95), (.35,.90), (.75,.55), (1.15,.16), (1.55,.05), (2.05,.06), (2.35,.20), (2.62,.42), (2.85,.40), (3.1,.16), (3.5,.12), (3.8,.30), (4.05,.55), (4.3,.52), (4.5,.34), (4.8,.50), (5.15,1.00), (5.4,1.08), (5.7,.80), (6.2,.28), (6.9,-.12)]      # mặt cắt hố: gò giữa, ba vành
# bốn mảnh đất + mảnh giữa: khớp khít nhau. (x, z) so với tâm bàn
def ngoai(a): return .60*(1+.11*math.sin(2*a+.6)+.07*math.sin(5*a+1.3)+.035*math.sin(9*a))
def trong(a): return .225*(1+.16*math.sin(3*a+1)+.10*math.sin(7*a))
NAN = [math.radians(v) for v in (28, 122, 208, 306)]
def nan_(k, t):      # đường nứt từ mảnh giữa ra mép
    a = NAN[k % 4]; r0, r1 = trong(a), ngoai(a); r = r0+(r1-r0)*t; w = .07*math.sin(math.pi*t)*math.sin(t*9+k*2); a2 = a+w/max(r,.2); return (r*math.cos(a2), r*math.sin(a2))
def manh(k):      # k 0 = giữa, 1..4 = quanh
    if k == 0: return [(trong(a)*math.cos(a), trong(a)*math.sin(a)) for a in np.arange(32)*2*math.pi/32]
    i = k-1; a0 = NAN[i]; a1 = NAN[(i+1) % 4]+(2*math.pi if i == 3 else 0); L = [nan_(i, t) for t in np.linspace(0,1,9)]
    L += [(ngoai(a)*math.cos(a), ngoai(a)*math.sin(a)) for a in np.linspace(a0, a1, 20)[1:-1]]; L += [nan_(i+1, t) for t in np.linspace(1,0,9)]; L += [(trong(a)*math.cos(a), trong(a)*math.sin(a)) for a in np.linspace(a1, a0, 10)[1:-1]]; return L
def tam_(k): p = np.array(manh(k)); return (0, 0) if k == 0 else (float((p[:,0].min()+p[:,0].max())/2), float((p[:,1].min()+p[:,1].max())/2))
if __name__ == '__main__': print([tuple(round(v,3) for v in tam_(k)) for k in range(5)])
