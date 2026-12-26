import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # gấu xù to tướng ló đầu khỏi đám rêu
    d.mau('#f0c08a'); d.oval(215, 165, 415, 345); d.oval(208, 138, 268, 198); d.oval(362, 138, 422, 198); d.mau('#ffffff'); d.dot(275, 235, 9); d.dot(355, 235, 9); d.oval(283, 262, 347, 312); d.dot(315, 276, 10); d.arc(292, 272, 338, 306, 20, 160)
    d.mau('#f0c08a'); [d.line([(x, y), (x+a, y+b)], 5) for x, y, a, b in ((212, 220, -18, -6), (210, 260, -20, 4), (418, 220, 18, -6), (420, 260, 20, 4), (300, 160, -4, -18), (330, 160, 4, -18))]
    d.mau('#8fe8a0'); d.line([(80+22*k, 385-(44 if k % 2 else 0)) for k in range(23)], 7); d.line([(90+22*k, 390-(26 if k % 2 else 0)) for k in range(22)], 5)
    d.mau('#ffe08a'); d.text('gừ gừ?', 505, 190, 34); d.line([(462, 205), (430, 222)], 4)
make('30', 'GẤU THẬT TRỐN TRONG RÊU!', [ve], [shot('gaunuoc', 214, 192, 200), arrow(112, 282, 98, 246, '#e8604c', 7), text('chân bám', 116, 292, 20, '#a8483c'), arrow(366, 246, 360, 198, '#4aa8dc', 7), text('miệng', 362, 258, 20, '#3a7ca8')], 'Gấu nước: con vật tí hon tám chân', ['Nhỏ hơn hạt cát', 'Ở trong rêu ẩm', 'Khô: co tròn', 'Có nước: duỗi ra', 'Từ từ, mấy giờ liền'])
