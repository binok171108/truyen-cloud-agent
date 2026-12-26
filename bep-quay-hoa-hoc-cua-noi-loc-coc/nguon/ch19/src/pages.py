import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
import glass, math, inspect
def sao(d, x, y, r=16):
    for a in (0, 60, 120): c, s = r*math.cos(math.radians(a)), r*math.sin(math.radians(a)); d.line([(x-c, y-s), (x+c, y+s)], 7)
make('19', ve=[lambda d: d.line([(110, 180), (110, 300), (230, 300), (230, 180)]), lambda d: d.line([(98, 178), (242, 178)]), lambda d: d.oval(128, 146, 212, 176),   # hũ sữa
     lambda d: d.line([(88, 232), (116, 246), (144, 232), (172, 246), (200, 232), (228, 246), (254, 232)], 10), lambda d: d.arc(134, 190, 162, 212, 0, 180), lambda d: d.arc(178, 190, 206, 212, 0, 180),   # chăn, mắt nhắm
     lambda d: d.oval(366, 82, 426, 142), lambda d: d.line([(396, 142), (346, 262), (446, 262), (396, 142)]), lambda d: d.line([(372, 88), (396, 36), (420, 88)], 10), lambda d: d.dot(386, 110, 4), lambda d: d.dot(406, 110, 4),   # bà tiên
     lambda d: d.oval(430, 150, 486, 216), lambda d: d.line([(376, 184), (300, 150)], 10), lambda d: sao(d, 286, 142, 22), lambda d: sao(d, 262, 96, 11), lambda d: sao(d, 232, 124, 9), lambda d: sao(d, 306, 206, 9)],
     ve_chu='Bà tiên bỏ bùa?', ro=[shot('duong', 84, 122, 62), arrow(118, 122, 146, 122, '#3c80a6', 5), shot('vkchuoi', 205, 128, 100), shot('vkque', 322, 130, 92), arrow(172, 178, 128, 214, '#3c80a6', 5), shot('giotchua', 100, 250, 64), arrow(134, 252, 172, 252, '#3c80a6', 5), shot('luoi', 246, 254, 138),
        text('đường sữa', 100, 64, 20, INK), text('VI KHUẨN LÀNH', 272, 64, 23, '#d0603c'), text('chất chua', 100, 308, 21, '#b8860c'), text('LƯỚI ĐẠM', 352, 236, 21, '#2f7ca0'), text('giữ nước', 352, 266, 20, INK)],
     label='Men lành, đủ ấm, đủ giờ', notes=['Sữa đun, để ấm', 'Một thìa men cái', 'Đừng lắc hũ', 'Xong: tủ lạnh', 'Sữa quên: bỏ!'])
