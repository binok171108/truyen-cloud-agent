import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
def thun(cx, cy, rx, ry): return lambda d: d.oval(cx-rx, cy-ry, cx+rx, cy+ry, 9)
make('25', ve=[lambda d: d.oval(170, 96, 470, 316, 14), lambda d: d.oval(214, 150, 300, 200, 10), lambda d: d.oval(262, 176, 352, 226, 10), lambda d: d.oval(318, 146, 408, 200, 10), lambda d: d.oval(232, 214, 318, 268, 10), lambda d: d.oval(330, 212, 420, 262, 10),
     lambda d: d.line([(160, 206), (96, 206)], 12), lambda d: d.line([(118, 182), (92, 206), (118, 230)], 12), lambda d: d.line([(480, 206), (544, 206)], 12), lambda d: d.line([(522, 182), (548, 206), (522, 230)], 12)],
     ve_chu='Dây thun trong bánh?', ro=[shot('g_mi', 128, 178, 150), shot('g_quy', 322, 178, 134), text('MÌ SỢI', 128, 82, 24, '#2f7ca0'), text('BÁNH QUY', 322, 82, 24, '#d0503c'), text('lưới dài, chắc', 128, 272, 20, INK), text('lưới ngắn, ít', 322, 272, 20, INK), text('nhào kỹ: dai', 128, 304, 20, '#2f7ca0'), text('trộn vừa: bở', 322, 304, 20, '#d0503c')],
     label='Nhào kỹ lưới dài, trộn vừa lưới ngắn', notes=['Nước + bột: có lưới', 'Nhào: lưới chắc', 'Bơ: lưới ngắn', 'Không nếm bột sống', 'Nhớ rửa tay!'])
