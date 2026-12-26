import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # chiếc máy bay bốn cánh có ăng-ten, bên dưới là hộp điều khiển
    d.mau('#ff9a88'); d.line([(150, 236), (356, 200)], 15); d.oval(344, 166, 408, 226, 9); d.mau('#ffffff'); d.oval(372, 180, 394, 202, 5); d.dot(384, 191, 5)
    d.mau('#ffffff'); [d.line(q, 6) for q in ([(300, 206), (240, 126), (268, 118), (322, 202), (300, 206)], [(262, 212), (188, 142), (214, 130), (284, 208), (262, 212)], [(300, 220), (322, 306), (346, 298), (324, 216), (300, 220)], [(262, 226), (262, 316), (288, 312), (286, 222), (262, 226)])]
    d.mau('#ffe08a'); d.line([(150, 236), (128, 176)], 6); d.dot(126, 170, 9); [d.arc(126-r, 170-r, 126+r, 170+r, 200, 300, 5) for r in (22, 36)]
    d.line([(420, 300), (560, 300), (560, 366), (420, 366), (420, 300)], 7); d.dot(452, 333, 12); d.dot(500, 333, 12); d.dot(534, 333, 8); d.line([(440, 300), (426, 244)], 6); d.dot(425, 240, 8); d.mau('#9fd8ff'); [d.arc(425-r, 240-r, 425+r, 240+r, 200, 330, 5) for r in (20, 34)]; d.mau('#ffe08a'); d.text('bíp bíp', 160, 352, 28)
def cham(d): [d.dot(x, y, 7, c) for x, y, c in ()]
make('23', 'MÁY BAY ĐIỀU KHIỂN!', [ve], [fn(lambda d: d.poly([(52, 126), (396, 126), (396, 330), (52, 330)], '#cfeef0', None)), shot('chuonto', 222, 226, 214), text('cánh nào, cơ ấy', 122, 146, 19, '#2f7ab0'), text('trước lên,', 116, 292, 19, '#c8362c'), text('sau xuống', 116, 316, 19, '#c8362c')], 'Mỗi cánh có cơ riêng, vỗ riêng', ['Bốn cánh trong', 'Lái riêng từng cánh', 'Rẽ: rộng, hẹp', 'Lùi: dựng người', 'Mắt nhìn gần khắp'])
