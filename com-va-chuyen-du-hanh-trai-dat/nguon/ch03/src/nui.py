# hình núi lửa dùng chung cho world.py và props.py (gốc: tâm chân núi, y 0)
import math, numpy as np
PF = [(5.3,-.05), (4.3,.42), (3.35,1.10), (2.45,2.05), (1.72,3.10), (1.22,4.05), (1.02,4.42), (.98,4.52)]      # bán kính, cao: sườn cong lõm
def R(y):      # bán kính sườn ở độ cao y
    ys = [p[1] for p in PF]; rs = [p[0] for p in PF]; return float(np.interp(y, ys, rs))
def tren(a, y, ra=.0):      # điểm trên sườn: góc a (độ, 0 = thẳng ra trước), độ cao y, nhô ra `ra`
    r = R(y)+ra; t = math.radians(a); return (r*math.sin(t), y, r*math.cos(t))
DONG = {'d1': [(-6,4.50),(-10,3.6),(-4,2.8),(-12,2.0),(-7,1.2),(-10,.55),(-8,.05)], 'd2': [(24,4.48),(30,3.5),(25,2.6),(34,1.8),(30,1.0),(33,.35),(32,.03)], 'd3': [(-40,4.48),(-46,3.4),(-39,2.5),(-46,1.6),(-42,.8),(-44,.05)]}
