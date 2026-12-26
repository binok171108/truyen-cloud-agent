import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def tim(d, x, y, r): d.line([(x, y+r), (x-r, y), (x-r*.9, y-r*.6), (x-r*.45, y-r*.8), (x, y-r*.3), (x+r*.45, y-r*.8), (x+r*.9, y-r*.6), (x+r, y), (x, y+r)], 7)
def ve(d):   # bạch tuộc bụng tròn vo, bên trong ba trái tim, cạnh chồng bát trống
    d.mau('#ffb08c'); d.oval(170, 128, 400, 318); d.mau('#ffffff'); d.dot(232, 300, 9); d.dot(338, 300, 9)
    d.mau('#ffb08c'); [d.line([(200+k*34, 316), (182+k*38-(4-k)*6, 352), (196+k*36, 384)], 8) for k in range(6)]
    d.mau('#ff8aa4'); tim(d, 232, 212, 24); tim(d, 338, 212, 24); tim(d, 285, 236, 30)
    d.mau('#ffe08a'); [d.arc(450, 330-k*24, 550, 372-k*24, 0, 180, 7) for k in range(4)]; [d.line([(450, 351-k*24), (550, 351-k*24)], 6) for k in range(4)]; d.text('no quá!', 500, 212, 30)
    d.mau('#9fd8ff'); d.line([(440, 262), (412, 246)], 6); d.line([(425, 240), (410, 245), (416, 260)], 6)
make('03', 'ĂN NO MỌC THÊM TIM!', [ve], [shot('btto', 218, 212, 236), text('mang', 78, 150, 20, '#2f6fae'), arrow(104, 158, 184, 172, '#2f6fae', 5), text('tim nhỏ', 356, 132, 20, '#c8405c'), text('tim lớn', 362, 168, 20, '#c8405c'), arrow(322, 168, 246, 168, '#e0594f', 5)], 'Ba tim cùng đưa máu đi khắp người', ['Hai tim nhỏ:', 'đưa máu qua mang', 'Một tim lớn: đưa', 'máu khắp người', 'Có đồng nên xanh'])
