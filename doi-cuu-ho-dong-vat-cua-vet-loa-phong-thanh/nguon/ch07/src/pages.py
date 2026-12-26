import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # con cá mọc cánh lông, có mỏ, bay giữa mây
    d.mau('#9fd8ff'); [d.line([(70+i*22, 372+(i % 2)*9) for i in range(23)], 6)]
    d.mau('#8fe8b0'); d.oval(210, 216, 388, 292); d.line([(212, 254), (150, 214), (164, 254), (150, 300), (212, 256)], 9); d.mau('#ffffff'); d.dot(354, 244, 8); d.mau('#ffb05c'); d.line([(386, 240), (432, 254), (386, 268)], 8)
    d.mau('#ffe08a'); d.line([(286, 218), (236, 134), (262, 146), (270, 122), (292, 142), (308, 120), (318, 146), (338, 218)], 9); d.mau('#ffffff'); d.text('chíp chíp?', 508, 224, 32); d.text('CHIM MỚI!', 480, 324, 34)
make('07', 'CÁ BIẾN THÀNH CHIM!', [ve], [shot('cachuon', 212, 214, 236), arrow(300, 330, 300, 282, '#4aa8dc', 9), arrow(130, 330, 130, 290, '#4aa8dc', 9), text('gió đỡ', 214, 322, 20, '#3a7ca8')], 'Cá vẫn là cá: lướt, không vỗ cánh', ['Quẫy đuôi lấy đà', 'Ra khỏi nước', 'Xòe vây: lướt', 'Đuôi nhúng nước', 'Lại lướt tiếp'])
