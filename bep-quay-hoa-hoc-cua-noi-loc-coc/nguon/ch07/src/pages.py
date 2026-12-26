import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
def khi(d):   # bong bóng khí: một viên đen giữa hai viên đỏ, bay lên
    for cx, cy, r in ((108, 262, 40), (196, 246, 30)):
        d.oval(cx-r, cy-r, cx+r, cy+r, '#e4f6fd', '#7cc4e0', 4); k = r/40
        for dx, c, q in ((-17, '#e8483c', 11), (17, '#e8483c', 11), (0, '#4a4458', 13)): d.oval(cx+dx*k-q*k, cy-q*k, cx+dx*k+q*k, cy+q*k, c, None)
make('07', ve=[lambda d: d.line([(70, 345), (235, 95)]), lambda d: d.line([(385, 95), (560, 345)]), lambda d: d.line([(235, 95), (275, 118), (310, 98), (350, 120), (385, 95)]), lambda d: d.line([(70, 345), (560, 345)]),
     lambda d: d.oval(170, 220, 300, 315), lambda d: d.arc(205, 250, 240, 280, 0, 180, 9), lambda d: d.dot(184, 258, 5), lambda d: d.line([(178, 288), (205, 296), (228, 288)], 9), lambda d: d.line([(235, 220), (228, 192), (252, 215)], 10), lambda d: d.line([(262, 224), (266, 196), (282, 228)], 10),
     lambda d: d.line([(298, 290), (380, 235), (440, 270), (462, 318), (420, 330), (300, 322)]), lambda d: d.line([(330, 262), (340, 232), (362, 244), (376, 212), (394, 238), (414, 222), (424, 256)], 10), lambda d: d.text('Z', 330, 200, 44), lambda d: d.text('Z', 366, 165, 34), lambda d: d.arc(275, 40, 330, 85, 90, 400, 10), lambda d: d.arc(325, 25, 375, 70, 120, 420, 10)],
     ve_chu='Rồng ngủ?', chu_at=(500, 110), ro=[shot('chua', 104, 100, 92), text('+', 172, 98, 46, '#d0603c'), shot('khoi', 228, 104, 86), text('giấm', 104, 170, 23, '#c07a10'), text('muối nở', 228, 170, 23, '#2f6ca8'), arrow(166, 180, 166, 206), fn(khi), text('khí các-bô-níc', 150, 322, 23, INK), shot('bongto', 342, 214, 132), arrow(234, 238, 284, 226), text('phồng lên!', 340, 304, 22, '#d0603c')],
     label='Chua gặp muối nở thì sủi khí', notes=['Đọc nhãn trước', 'Rót giấm từ từ', 'Có người lớn', 'Hết giấm: hết sủi', 'Đừng nếm bột lạ!'])
