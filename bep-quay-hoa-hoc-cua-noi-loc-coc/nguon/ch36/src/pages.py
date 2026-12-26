import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
tim = lambda x, y, s: (lambda d: (d.arc(x-s, y-s*.5, x, y+s*.5, 180, 360, 9), d.arc(x, y-s*.5, x+s, y+s*.5, 180, 360, 9), d.line([(x-s, y), (x, y+s*1.15), (x+s, y)], 9)))
make('36', ve=[lambda d: d.arc(190, 150, 430, 350, -10, 190), lambda d: d.oval(182, 170, 438, 212), lambda d: d.oval(218, 78, 402, 128), lambda d: d.oval(300, 56, 322, 78, 9), lambda d: d.line([(255, 236), (270, 226), (285, 236)], 9), lambda d: d.line([(337, 236), (352, 226), (367, 236)], 9), lambda d: d.arc(270, 236, 352, 304, 15, 165), lambda d: d.line([(226, 148), (206, 134)], 9), lambda d: d.line([(394, 148), (414, 134)], 9), lambda d: d.line([(311, 160), (311, 142)], 9),
               tim(118, 130, 26), tim(505, 120, 30), tim(500, 250, 20), tim(125, 265, 20)],
     ve_chu='Tại tớ vui quá!', ro=[shot('g_khe', 215, 150, 190), text('hạt tiêu nứt', 152, 158, 21, '#6a4a40'), text('bụi cay', 92, 262, 21, '#8a5a40'), arrow(128, 262, 158, 262), text('mũi nhột', 205, 262, 21, '#d8507c'), arrow(252, 262, 282, 262), text('hắt-xì!', 330, 262, 21, '#2f7ca0'), text('thân mình đẩy bụi ra', 222, 306, 21, INK)],
     label='Bụi cay làm mũi nhột, nên hắt hơi', notes=['Đừng nín lại', 'Quay đi, che kín', 'Bỏ khăn vào thùng', 'Rửa tay xà phòng', 'đủ hai mươi giây'])
