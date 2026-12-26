import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # bạn tắc kè hoa há miệng nuốt hộp màu, bụng loang lổ
    d.mau('#8fe8b0'); d.oval(190, 205, 370, 300); d.oval(345, 175, 430, 245); d.line([(425, 200), (462, 186)], 8); d.line([(425, 226), (462, 246)], 8); d.line([(235, 292), (222, 345)], 8); d.line([(325, 292), (336, 345)], 8)
    d.arc(98, 205, 200, 305, -20, -330, 8); d.arc(124, 230, 176, 280, 20, -250, 7); d.mau('#ffffff'); d.oval(372, 188, 406, 222, 6); d.dot(392, 204, 6); d.line([(80, 350), (440, 350)], 6)
    d.mau('#ffe08a'); d.dot(235, 245, 14); d.line([(490, 190), (580, 190), (580, 246), (490, 246), (490, 190)], 7); d.mau('#ff9a88'); d.dot(278, 266, 14); d.dot(512, 218, 9); d.mau('#9fd8ff'); d.dot(318, 240, 14); d.dot(536, 218, 9); d.mau('#ffe08a'); d.dot(560, 218, 9); d.mau('#ffffff'); d.text('ực! ực!', 480, 150, 34); d.text('hộp màu', 536, 276, 26)
def o(c, gap, x0, y0):
    def f(d):
        for r in range(2):
            for k in range(4): x, y = x0+(k-1.5)*gap, y0+(r-.5)*gap; d.rect(x-9, y-8, x+9, y+8, c, '#ffffff', 2, 5)
    return fn(f)
make('02', 'NUỐT NHẦM HỘP MÀU!', [ve], [shot('tacke', 134, 162, 118), shot('tackeV', 312, 162, 118), o('#3c9ce0', 23, 134, 276), o('#ff9a2c', 32, 312, 276), text('bình tĩnh', 134, 322, 20, '#2f7a5a'), text('hăng hái', 312, 322, 20, '#c8602c'), arrow(206, 276, 240, 276, '#8a6a4a', 6)], 'Tinh thể xích gần: xanh, giãn ra: vàng', ['Hộp màu còn đủ', 'Màu ở dưới da', 'Hăng: vàng rực', 'Chịu thua: sẫm', 'Lạnh: sẫm bắt nắng'])
