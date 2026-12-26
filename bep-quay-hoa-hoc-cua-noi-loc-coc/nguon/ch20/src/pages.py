import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
import math
def lat(x, y, w, h, no):   # lát bánh cắt dọc: đặc có giọt nước, hoặc phồng nhiều buồng
    def f(d):
        d.rect(x-w/2, y-h/2, x+w/2, y+h/2, '#ffc48c', '#e08a4c', 4, 14)
        for i in (-1, 0, 1):
            cx = x+i*w*.31
            if no:
                for j in (-1, 1): d.oval(cx-w*.135, y+j*h*.24-h*.2, cx+w*.135, y+j*h*.24+h*.2, '#fff6ea', '#f0a470', 3)
            else: d.oval(cx-8, y-9, cx+8, y+9, '#3f9cdc', None)
    return fn(f)
make('20', ve=[lambda d: d.arc(125, 200, 375, 330, 0, 180), lambda d: d.line([(100, 265), (400, 265)]), lambda d: d.line([(400, 265), (478, 249)]),   # chảo
     lambda d: d.oval(275, 70, 385, 180), lambda d: d.dot(312, 112, 7), lambda d: d.dot(350, 112, 7), lambda d: d.oval(280, 138, 298, 154, 8), lambda d: d.arc(330, 128, 372, 160, 20, 160, 7), lambda d: d.line([(310, 72), (300, 42), (330, 58), (345, 34), (356, 70)], 9),   # bạn gió
     lambda d: d.line([(262, 146), (206, 146)], 8), lambda d: d.line([(264, 162), (212, 176)], 8), lambda d: d.line([(262, 130), (208, 116)], 8), lambda d: d.oval(90, 96, 196, 196)],
     ve_chu='Bạn gió thổi phồng?', ro=[lat(122, 150, 138, 52, False), lat(316, 150, 152, 122, True), arrow(200, 150, 224, 150, '#d8604c', 8), text('BÁNH KHÔ', 122, 62, 23, '#d0603c'), text('BÁNH NỞ', 316, 62, 23, '#2f7ca0'), text('còn chút nước', 122, 205, 19, INK), text('hơi thổi phồng', 316, 234, 19, INK),
        shot('banhkho', 122, 280, 62), shot('banhto', 316, 292, 96), text('nóng!', 213, 178, 16, '#d8604c')],
     label='Nước hóa hơi, thổi phồng bột dẻo', notes=['Phơi vừa đủ khô', 'Người lớn chiên', 'Bé sau vạch vàng', 'Nguội mới giòn', 'Dị ứng: hỏi trước!'])
