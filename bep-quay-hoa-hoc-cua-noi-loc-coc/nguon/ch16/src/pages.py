import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
make('16', ve=[lambda d: d.arc(150, 110, 410, 330, 0, 372), lambda d: d.line([(150, 226), (112, 196), (104, 160), (138, 148), (160, 158), (176, 118), (214, 96), (240, 112), (268, 78), (306, 76), (324, 108), (362, 96), (394, 124), (398, 158), (436, 152), (456, 188), (440, 216), (408, 232)], 12),
     lambda d: d.arc(206, 196, 254, 232, 10, 170, 10), lambda d: d.arc(306, 196, 354, 232, 10, 170, 10), lambda d: d.oval(266, 256, 294, 286, 9),
     lambda d: d.line([(452, 120), (490, 120), (452, 158), (490, 158)], 10), lambda d: d.line([(506, 76), (534, 76), (506, 104), (534, 104)], 8), lambda d: d.line([(546, 46), (566, 46), (546, 66), (566, 66)], 7), lambda d: d.arc(70, 60, 130, 124, 60, 300, 9)],
     ve_chu='Rau buồn ngủ?', ro=[text('HÉO', 130, 66, 24, '#d0603c'), text('TƯƠI', 320, 66, 24, '#2f8a4a'), shot('h_la0', 122, 122, 74), shot('h_la4', 320, 138, 128), shot('h_xep', 130, 236, 82), shot('h_cang', 320, 250, 82), arrow(198, 196, 252, 196, '#3c9ccc', 9), text('uống nước', 224, 172, 17, '#2f7ca0'), text('túi nước xẹp', 130, 312, 18, INK), text('túi nước căng', 320, 312, 18, INK)],
     label='Túi nước đầy thì lá đứng thẳng', notes=['Rửa dưới vòi', 'Ngâm nước mát', 'chừng một khắc', 'Nước muối: rũ', 'Nhớt, thối: bỏ'])
