import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
import math
def ve(d):   # cá heo ngậm còi, giơ vây làm trọng tài
    d.mau('#9fd8ff'); d.line([(120, 268), (170, 226), (240, 204), (310, 204), (362, 222), (386, 246), (440, 258), (440, 270), (380, 280), (320, 306), (240, 312), (172, 296), (120, 268)], 9)
    d.line([(120, 268), (76, 232), (92, 268), (72, 304), (120, 268)], 8); d.line([(232, 204), (240, 150), (290, 202)], 9); d.line([(300, 308), (276, 356), (330, 304)], 8); d.mau('#ffffff'); d.dot(356, 246, 8)
    d.mau('#ffe08a'); d.oval(452, 246, 500, 294, 8); 0; d.dot(476, 270, 7); [d.line([(500+q*.3, 236-abs(q)*.2), (530+q*.8, 212+q)], 6) for q in (-14, 8, 34)]; d.mau('#ff9a88'); d.text('TOE!', 540, 330, 40)
def h(k, t): return math.sin(math.pi*t) if k == 1 else .5-.5*math.cos(6*math.pi*t)
def net(d): d.line([(92+110*i/40, 142-34*h(1, i/40)) for i in range(41)], '#f0a81c', 7); d.line([(256+120*i/60, 142-34*h(2, i/60)) for i in range(61)], '#e8583c', 7)
make('06', 'CÁ HEO THỔI CÒI!', [ve], [shot('caheo', 222, 226, 186), fn(net), text('mỗi bạn một tiếng', 226, 322, 19, '#2f6fae')], 'Tiếng huýt riêng, giống như tên gọi', ['Tiếng từ trong đầu', 'ngay dưới lỗ thở', 'Đi ra từ trán tròn', 'Hàm dưới đón tiếng', 'Bạn nghe, bạn đáp'])
