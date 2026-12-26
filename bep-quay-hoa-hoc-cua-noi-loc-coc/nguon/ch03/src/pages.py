import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
dia = lambda x, y, s: (lambda d: d.line([(x-s, y), (x-s*.5, y-s*.7), (x+s*.5, y-s*.7), (x+s, y), (x, y+s), (x-s, y), (x+s, y)], 9))
make('03', ve=[lambda d: d.line([(300, 82), (540, 82)], 15), lambda d: d.line([(420, 82), (420, 330)], 9), dia(420, 160, 34), dia(420, 235, 38), dia(420, 306, 30),
    lambda d: d.line([(205, 330), (290, 110)], 10), lambda d: d.line([(255, 345), (335, 130)], 10), *[(lambda d, t=t: d.line([(205+85*t, 330-220*t), (255+80*t, 345-215*t)], 8)) for t in (.12, .34, .56, .78)],
    lambda d: d.oval(190, 95, 250, 155), lambda d: d.dot(212, 122, 5), lambda d: d.dot(232, 122, 5), lambda d: d.arc(208, 118, 236, 142, 20, 160, 7), lambda d: d.line([(192, 100), (220, 66), (250, 98)], 11), lambda d: d.line([(222, 158), (238, 235)], 13), lambda d: d.line([(228, 180), (330, 172)], 11), lambda d: d.line([(238, 235), (218, 285)], 11), lambda d: d.line([(238, 235), (266, 270)], 11), dia(352, 170, 22)],
    ve_chu='Thợ dán đá quý?', ro=[shot('bigmoi', 108, 180, 210), shot('bigfull', 300, 186, 226), arrow(172, 180, 214, 180), text('hạt mồi', 108, 60, 22, '#d0603c'), text('đường bám vào', 300, 60, 22, '#2f7ca0'), text('rồi xếp lớp thành khối', 222, 322, 21, INK)],
    label='Hạt đường nối nhau thành pha lê', notes=['Nước nóng', 'ôm nhiều đường', 'Nguội và bay hơi:', 'đường rời nước', 'Chờ cả tuần!'])
