import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
rc = lambda x, y, r=13: (lambda d: d.oval(x-r, y-r, x+r, y+r, 10))
make('29', ve=[lambda d: d.line([(190, 110), (450, 110), (462, 130), (452, 150), (462, 172), (452, 194), (462, 216), (452, 238), (450, 262), (190, 262), (178, 240), (188, 218), (178, 196), (188, 174), (178, 152), (188, 130), (190, 110)], 13),
     lambda d: d.arc(238, 146, 292, 190, 190, 350, 12), lambda d: d.arc(348, 146, 402, 190, 190, 350, 12), lambda d: d.arc(290, 200, 350, 250, 190, 350, 13), lambda d: d.dot(222, 130, 6), lambda d: d.dot(320, 130, 6), lambda d: d.dot(418, 130, 6),
     *[(lambda d, x=x, y=y: d.line([(x, y-20), (x-11, y+4), (x, y+15), (x+11, y+4), (x, y-20)], 10)) for x, y in ((250, 215), (244, 292), (392, 215), (398, 292), (150, 300), (490, 300))], lambda d: d.arc(110, 312, 530, 350, 10, 170, 10)],
     ve_chu='Bánh khóc nhè?', ro=[shot('g_hop', 136, 236, 130), shot('g_mem', 318, 252, 96), text('ĐỂ HỞ', 318, 66, 24, '#2f7ca0'), text('ĐẬY KÍN', 136, 66, 24, '#c85a3c'), shot('g_bong', 318, 122, 62), arrow(318, 164, 318, 204, '#2f8cc8', 9), text('mềm xìu', 318, 318, 21, '#2f7ca0'), text('giòn rụm', 136, 318, 21, '#c85a3c'), shot('g_bong', 136, 112, 44), arrow(136, 140, 74, 158, '#8cb4c8', 7), arrow(136, 140, 198, 158, '#8cb4c8', 7)],
     label='Bánh hút hơi ẩm thì mềm, đậy kín thì giòn', notes=['Lấy xong đậy ngay', 'Nắp kín kêu "tách"', 'Tay khô, kẹp sạch', 'Mềm? Nhờ người', 'lớn sấy lại'])
