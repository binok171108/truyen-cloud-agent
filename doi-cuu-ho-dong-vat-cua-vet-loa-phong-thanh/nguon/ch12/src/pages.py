import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # chú hươu cổ khúc khuỷu như đoàn tàu một trăm toa
    import math as m; d.mau('#ffe08a'); q = []
    for i in range(23): t = i/22; q.append((150+300*t, 330-150*t+34*m.sin(t*13)))
    for i, (x, y) in enumerate(q): d.oval(x-10, y-13, x+10, y+13, 5)
    d.oval(70, 312, 160, 372, 8); [d.line([(x, 368), (x, 394)], 8) for x in (84, 104, 130, 150)]; d.oval(446, 142, 500, 182, 8); d.line([(462, 142), (458, 122)], 6); d.line([(478, 142), (480, 122)], 6); d.mau('#ffffff'); d.dot(478, 158, 5)
    d.mau('#9fd8ff'); d.text('1, 2, 3...', 210, 170, 30); d.text('...100!', 470, 236, 34); d.mau('#ff9a88'); d.text('???', 330, 340, 36)
make('12', 'CỔ CÓ MỘT TRĂM ĐỐT!', [ve], [shot('cocao', 150, 214, 236), shot('nguoi', 322, 246, 150), text('7', 246, 150, 44, '#e0594f'), text('=', 280, 150, 34), text('7', 314, 150, 44, '#e0594f')], 'Cổ dài vì mỗi đốt xương rất dài', ['Hươu: bảy đốt', 'Người: bảy đốt', 'Đốt hươu dài', 'cỡ cây thước', 'Đếm kỹ rồi nhé!'])
