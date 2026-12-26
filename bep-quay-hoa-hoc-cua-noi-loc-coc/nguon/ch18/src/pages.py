import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
def hat_(cs, r, c='#fff6e0', e='#d8b888'):
    return fn(lambda d: [d.oval(x-r, y-r, x+r, y+r, c, e, 3) for x, y in cs])
import math
L = [(x, 262-28*j) for j in range(3) for x in (72+14*(j % 2), 72+30+14*(j % 2))]
make('18', ve=[lambda d: d.arc(130, 180, 370, 350, 0, 180), lambda d: d.line([(122, 262), (378, 262)]), lambda d: d.line([(210, 258), (228, 222), (262, 214), (290, 232), (300, 258)], 10),   # chậu có cục đá
     lambda d: d.line([(180, 170), (250, 62), (320, 170)], 12), lambda d: d.line([(150, 172), (350, 172)], 12), lambda d: d.line([(238, 116), (250, 128), (264, 112)], 8),   # mũ phù thủy
     lambda d: d.line([(400, 210), (470, 120)], 12)]+[(lambda d, a=a: d.line([(478+14*math.cos(a), 108+14*math.sin(a)), (478+36*math.cos(a), 108+36*math.sin(a))], 9)) for a in [k*math.pi/3 for k in range(6)]],
     ve_chu='Phép biến hình?', ro=[fn(lambda d: [d.rect(56, 176, 212, 312, '#a8def0', '#4a94a8', 4, 12), d.rect(238, 176, 394, 312, '#a8def0', '#4a94a8', 4, 12)]),
        hat_([(134+30*i+(5 if j % 2 else -5), 294-28*j) for j in range(4) for i in (-1, 0, 1)], 14, '#ffe08a', '#e0a040'), hat_([(71, 294), (71, 246), (198, 290), (198, 244), (198, 208)], 12),
        hat_([(x, 294-32*j) for j in range(4) for x in (257+3*(j % 2), 284, 348, 375-3*(j % 2))], 12),
        shot('thiato', 134, 122, 112), shot('thiato', 316, 214, 150), arrow(92, 110, 92, 160, '#d8604c', 7), arrow(270, 130, 270, 160, '#3c80a6', 4),
        text('GÕ NHANH', 134, 56, 23, '#d0603c'), text('ẤN CHẬM', 316, 56, 23, '#2f7ca0'), text('kẹt cứng', 134, 326, 20, INK), text('nhường đường', 316, 326, 20, INK)],
     label='Nhanh thì cứng, chậm thì mềm', notes=['Hai cốc bột bắp', 'Một cốc nước', 'Chơi, không nếm', 'Gói, bỏ thùng rác', 'Rửa tay thật sạch'])
