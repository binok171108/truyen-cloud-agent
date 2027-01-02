# vách đá nhiều lớp như bánh kem: hình dùng chung cho world.py và props.py (toạ độ trong khu c)
import math, numpy as np
LOP = [(.30,'#b4789c',.06), (.52,'#ffe2b0',.16), (.26,'#ec806a',.06), (.56,'#fff0c8',.18), (.24,'#8c7cd4',.05), (.46,'#ffc070',.15), (.26,'#6cc4cc',.06), (.34,'#fff4dc',.15)]      # dày, màu, phồng
def song(x): return .055*math.sin(x*1.15+.6)+.03*math.sin(x*2.6+1.1)      # lớp đá gợn lên xuống
def lop(y, k=0, LOP=LOP):
    a = 0
    for i, (h, c, b) in enumerate(LOP):
        if y < a+h or i == len(LOP)-1: return i, min(1, max(0, (y-a)/h))
        a += h
def phinh(y, x, L=LOP, seed=0):      # lớp nhô ra bao nhiêu ở độ cao y (đã trừ gợn), vị trí x
    i, t = lop(y, L) if False else lop(y, 0, L); b = L[i][2]
    return b*(1-abs(2*t-1)**3.2)+.07*math.sin(i*2.1+seed)+.035*math.sin(x*2.2+i*1.7+seed)
ZF = -2.62
def mat(x, y): return ZF+.10*math.sin(x*.9+.4)+phinh(y-song(x), x)      # z của mặt vách chính
CAO = sum(l[0] for l in LOP)
