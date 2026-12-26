import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
def be(x, man):   # bể nước nhìn thẳng: bi nước xanh, bi muối hồng cam, bàn tay nước, quả trứng
    def f(d):
        d.rect(x-66, 112, x+66, 286, '#8fd2f0', None, 0, 4)
        for j in range(4):
            for i in range(4): cx, cy = x-49+33*i, 134+43*j; d.oval(cx-12, cy-12, cx+12, cy+12, '#4aa4dc', None)
        if man:
            for j in range(5):
                for i in range(5): cx, cy = x-60+30*i, 118+38*j; d.oval(cx-6, cy-6, cx+6, cy+6, ('#ff7aa0', '#ff9a3c')[(i+j) % 2], None)
        d.line([(x-68, 92), (x-68, 288), (x+68, 288), (x+68, 92)], '#3f8ca8', 6)
        ey = 118 if man else 262
        if man: d.oval(x-27, ey-36, x+27, ey+30, '#ffe0b4', '#b98a5c', 3)
        else: d.oval(x-36, ey-24, x+36, ey+24, '#ffe0b4', '#b98a5c', 3)
    return fn(f)
make('05', ve=[lambda d: d.oval(170, 90, 400, 290), lambda d: d.dot(338, 160, 9), lambda d: d.arc(318, 170, 372, 220, 20, 150, 9), lambda d: d.line([(170, 190), (118, 190)]), lambda d: d.oval(84, 112, 122, 186), lambda d: d.oval(84, 194, 122, 268), lambda d: d.arc(38, 110, 88, 180, 120, 240, 8), lambda d: d.arc(38, 200, 88, 270, 120, 240, 8), lambda d: d.oval(228, 160, 282, 214, 9), lambda d: d.line([(228, 187), (170, 189)], 9), lambda d: d.line([(100, 318), (140, 304), (180, 318), (220, 304), (260, 318), (300, 304), (340, 318), (380, 304), (420, 318), (460, 304)], 11), lambda d: d.oval(440, 120, 472, 152, 8), lambda d: d.oval(476, 78, 500, 102, 8)],
     ve_chu='Trứng có chân vịt?', chu_at=(320, 358), ro=[be(132, False), be(314, True), arrow(84, 284, 84, 256, '#2f86c8', 5), arrow(180, 284, 180, 256, '#2f86c8', 5), arrow(314, 232, 314, 160, '#2f86c8', 13), text('NƯỚC NGỌT', 132, 66, 21, '#2f7ca0'), text('NƯỚC MẶN', 314, 66, 21, '#d0603c'), text('đẩy yếu: chìm', 132, 318, 17, INK), text('đẩy khỏe: nổi', 314, 318, 17, INK)],
     label='Nước mặn nặng hơn nên đẩy trứng nổi', notes=['Thêm từng thìa', 'Khuấy cho tan', 'Trứng vẫn nặng', 'như cũ', 'Nếm rồi mới nêm!'])
