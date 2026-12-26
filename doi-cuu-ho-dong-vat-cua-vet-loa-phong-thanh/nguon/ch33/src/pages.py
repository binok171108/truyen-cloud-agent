import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # thạch sùng lộn ngược trên trần, chân nhỏ giọt keo, bên cạnh là lọ keo
    d.mau('#ffffff'); d.line([(80, 150), (560, 150)], 8); [d.line([(90+k*46, 150), (108+k*46, 130)], 4) for k in range(10)]
    d.mau('#a8e08c'); d.oval(214, 176, 370, 226, 8); d.oval(366, 176, 430, 222, 8); d.dot(404, 206, 6); d.line([(216, 200), (170, 194), (130, 214), (96, 200)], 9); [d.line([(x, 182), (x-12, 156)], 8) for x in (246, 278, 324, 352)]
    d.mau('#ffe08a'); [d.oval(x-24, 146, x+6, 164, 6) for x in (246, 278, 324, 352)]; [d.line([(x, 226), (x, 252)], 6) for x in (262, 336)]; [d.dot(x, 262, 8) for x in (262, 336)]
    d.mau('#ff9a88'); d.line([(420, 300), (420, 380), (500, 380), (500, 300)], 7); d.line([(434, 300), (434, 278), (486, 278), (486, 300)], 7); d.line([(412, 300), (508, 300)], 7); d.text('KEO', 460, 342, 34)
    d.mau('#9fd8ff'); d.text('dính cứng luôn!', 210, 330, 30)
make('33', 'THẠCH SÙNG BÔI KEO!', [ve], [shot('thachsung', 146, 186, 118), text('bạn thạch sùng', 146, 268, 19, '#2f6ca0'), shot('soi', 334, 206, 176), arrow(226, 206, 268, 206), text('đầu lông chẻ', 334, 314, 19, '#2f6ca0')], 'Áp thật sát thì hút nhau', ['Không có keo', 'Lông nhiều vô kể', 'Kính khô mới chắc', 'Cuộn ngón là bong', 'Ăn bớt muỗi'])
