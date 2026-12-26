import sys, math as m; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # chú bọ bé xíu sút bóng vào khung thành dưới trời sao
    d.mau('#ffe08a'); d.oval(262, 268, 352, 358); d.line([(290, 285), (306, 308), (330, 300)], 5); d.line([(306, 308), (300, 338)], 5)
    d.mau('#9fd8ff'); d.oval(118, 232, 214, 300); d.oval(196, 236, 238, 280); d.line([(140, 298), (126, 352)], 8); d.line([(168, 300), (172, 354)], 8); d.line([(202, 290), (250, 326)], 9); d.line([(228, 238), (244, 214)], 5); d.mau('#ffffff'); d.dot(224, 252, 5)
    d.mau('#ffffff'); d.line([(452, 360), (452, 216), (570, 216), (570, 360)], 8); [d.line([(452+q*24, 220), (452+q*24, 356)], 3) for q in (1, 2, 3, 4)]; [d.line([(456, 216+q*30), (566, 216+q*30)], 3) for q in (1, 2, 3, 4)]; d.mau('#ff9a88'); d.line([(366, 304), (432, 288)], 8); d.line([(412, 274), (434, 288), (418, 306)], 8)
    d.mau('#ffe08a'); [d.dot(x, y, 4) for x, y in ((120, 150), (200, 176), (290, 140), (380, 180), (420, 146), (520, 172))]; d.text('vào!', 330, 206, 32)
def troi(d):
    d.poly([(52, 104), (392, 104), (392, 208), (52, 208)], '#2c4c94', None); q = [(52+34*i, 188-6.2*i+5*m.sin(i)) for i in range(11)]; d.line(q, '#9fb8f0', 34); d.line(q, '#dfe8ff', 18); d.line([(p[0], p[1]+3) for p in q[3:8]], '#fff4dc', 9)
    for x, y, r in ((80, 126, 3), (130, 140, 2), (190, 118, 3), (250, 130, 2), (330, 186, 3), (372, 190, 2), (280, 192, 2), (96, 200, 2)): d.oval(x-r, y-r, x+r, y+r, '#ffffff', None)
    d.line([(390, 322), (214, 322)], '#c89a6c', 9); d.line([(60, 322), (90, 322)], '#ffffff', 0) if 0 else None
make('32', 'CẦU THỦ TÍ HON ĐÁ BÓNG!', [ve], [fn(troi), shot('boday', 232, 262, 120), arrow(130, 268, 72, 268, '#e0594f', 7), text('đi lùi', 98, 244, 19, '#a8484a')], 'Nhìn Dải Ngân Hà để lăn đường thẳng', ['Viên phân tròn', 'Chân sau đẩy', 'Nhớ bên trời sáng', 'Chôn xuống ăn', 'Đất tốt, cỏ xanh'])
