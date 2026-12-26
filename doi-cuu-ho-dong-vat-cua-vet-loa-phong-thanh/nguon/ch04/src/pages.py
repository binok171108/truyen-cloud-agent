import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ong(d, x, y, r, m=1):
    d.mau('#ffd45a'); d.oval(x-r, y-r*.7, x+r, y+r*.7); [d.line([(x+q*r, y-r*.62), (x+q*r, y+r*.62)], 7) for q in (-.35, .05, .45)]; d.oval(x+m*r*1.0-r*.42, y-r*.95, x+m*r*1.0+r*.42, y-r*.1); d.mau('#ffffff'); d.dot(x+m*r*1.1, y-r*.6, 5); d.oval(x-r*.6, y-r*1.75, x+r*.05, y-r*.7); d.line([(x-r*.4, y+r*.65), (x-r*.7, y+r*1.35)], 6); d.line([(x+r*.4, y+r*.65), (x+r*.75, y+r*1.3)], 6)
def ve(d):   # mấy bạn ong lắc lư dưới quả cầu đèn, nốt nhạc bay
    d.mau('#9fd8ff'); d.line([(320, 118), (320, 146)], 5); d.oval(286, 146, 354, 214); d.line([(286, 180), (354, 180)], 4); d.line([(320, 146), (320, 214)], 4); d.mau('#ffe08a'); [d.line([(320+a*44, 184+b*30), (320+a*78, 190+b*62)], 5) for a, b in ((-1, .4), (1, .4), (-1, 1.2), (1, 1.2))]
    ong(d, 178, 292, 46, 1); ong(d, 446, 296, 46, -1); d.mau('#ff9a88')
    for x, y in ((92, 214), (536, 200), (318, 300)): d.dot(x, y, 9); d.line([(x+8, y), (x+8, y-38), (x+26, y-28)], 6)
    d.mau('#ffffff'); d.line([(80, 376), (560, 376)], 6)
def duong(d):
    import math as m
    q = [(128+58*m.sin(t)**5*1.0, 226-58*m.sin(2*t)) for t in [2*m.pi*i/90 for i in range(91)]]; d.line(q, '#f0b44c', 6)
make('04', 'TỔ ONG MỞ SÀN NHẢY!', [ve], [fn(duong), shot('onglung', 128, 224, 118), shot('bando', 304, 218, 204), arrow(304, 227, 354, 199, '#e8503c', 8)], 'Lắc hướng nào, bao lâu: hoa ở đó', ['Phía trên tấm sáp:', 'phía Mặt Trời', 'Lắc nghiêng: bay', 'lệch bấy nhiêu', 'Lắc lâu: hoa xa'])
