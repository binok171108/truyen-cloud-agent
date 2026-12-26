import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # con vịt đeo đuôi hải ly buộc dây, đội tóc giả
    d.mau('#ffe08a'); d.oval(190, 215, 380, 320); d.oval(345, 150, 430, 235); d.mau('#ffffff'); d.dot(395, 182, 7); d.mau('#ffb06a'); d.line([(426, 188), (492, 182), (494, 206), (426, 212)], 8); d.mau('#e0a878'); d.oval(92, 235, 180, 300); d.line([(110, 250), (165, 288)], 4); d.line([(165, 250), (110, 288)], 4)
    d.mau('#ffffff'); d.line([(180, 268), (196, 268)], 7); d.dot(188, 268, 8); d.mau('#e0a878'); d.line([(350, 160), (358, 128), (378, 150), (388, 120), (404, 148), (420, 128), (424, 160)], 7); d.text('tóc giả', 500, 140, 28); d.text('đuôi buộc', 130, 340, 28)
    d.mau('#ffb06a'); d.line([(255, 318), (250, 356), (276, 360)], 7); d.line([(315, 318), (312, 356), (338, 360)], 7); d.mau('#9fd8ff'); d.line([(70, 382), (150, 374), (230, 384), (310, 374), (390, 384), (470, 374), (550, 382)], 6)
make('20', 'VỊT GIẢ LÀM HẢI LY!', [ve], [shot('mvto', 214, 222, 215), text('mỏ mềm', 318, 142, 20, '#3a5a8c'), text('đuôi bẹt', 104, 142, 20, '#8a5030'), text('chân màng', 214, 318, 20, '#2f7c6c')], 'Thú đẻ trứng, nuôi con bằng sữa', ['Có lông: là thú', 'Đẻ trứng vỏ mềm', 'Cho con bú sữa', 'Mỏ bắt điện yếu', 'Lặn là nhắm mắt'])
