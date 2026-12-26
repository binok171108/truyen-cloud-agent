import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
def cloud(d): d.arc(110, 95, 230, 205, 100, 285); d.arc(180, 45, 330, 185, 190, 340); d.arc(290, 80, 410, 200, 255, 430); d.line([(160, 203), (355, 203)])
make('22', ve=[cloud, lambda d: d.dot(225, 130, 8), lambda d: d.dot(290, 130, 8), lambda d: d.arc(238, 135, 278, 165, 20, 160, 9), lambda d: d.line([(258, 222), (258, 262)], 11), lambda d: d.line([(240, 246), (258, 266), (276, 246)], 11), lambda d: d.line([(130, 280), (385, 280)]), lambda d: d.arc(140, 195, 375, 345, 5, 175)],
     ve_chu='Bắt mây bỏ vào tô?', ro=[shot('bongto', 322, 186, 200), shot('len', 124, 136, 92), arrow(172, 154, 218, 170), text('sợi đạm cuộn', 128, 78, 18, INK), text('duỗi ra, ôm bọt', 322, 66, 20, '#2f7ca0'), text('cam: thích khí', 130, 226, 17, '#d0702c'), text('xanh: thích nước', 134, 254, 17, '#2f6cb0'), text('không khí', 322, 186, 20, '#2f7ca0')],
     label='Mây trứng là bọt khí mặc áo đạm', notes=['Đánh: đưa khí vào', 'Tô sạch và khô', 'Tránh lòng đỏ', 'Chóp đứng là dừng', 'Không nếm sống'])
