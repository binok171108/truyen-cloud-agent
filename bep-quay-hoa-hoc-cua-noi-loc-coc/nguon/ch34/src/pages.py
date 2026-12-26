import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
P_ = [(196, 326), (196, 176), (176, 140), (206, 100), (252, 92), (300, 88), (348, 92), (394, 100), (424, 140), (404, 176), (404, 326), (196, 326)]
make('34', ve=[lambda d: d.line(P_, 13), lambda d: d.dot(262, 176, 9), lambda d: d.dot(338, 176, 9), lambda d: d.line([(240, 152), (280, 160)], 9), lambda d: d.line([(360, 152), (320, 160)], 9), lambda d: d.oval(242, 156, 284, 198, 7), lambda d: d.oval(316, 156, 358, 198, 7), lambda d: d.line([(284, 176), (316, 176)], 7),
     lambda d: d.line([(244, 226), (232, 290), (252, 270), (262, 330), (280, 286), (300, 350), (320, 286), (338, 330), (348, 270), (368, 290), (356, 226)], 10), lambda d: d.arc(262, 206, 338, 246, 200, 340, 9),
     lambda d: d.line([(404, 230), (452, 250)], 10), lambda d: d.line([(456, 354), (456, 226)], 11), lambda d: d.arc(424, 200, 458, 246, 180, 360, 10), lambda d: d.line([(196, 230), (156, 262), (170, 286)], 10)],
     ve_chu='Ông cụ Bánh Mì?', ro=[shot('baotu', 108, 146, 84), text('hạt bụi nấm', 108, 206, 18, INK), arrow(158, 150, 196, 150, '#3c94c8', 8), text('+ ẩm', 177, 122, 19, '#2f7ca0'), shot('rung', 306, 146, 96), text('mọc thành rừng', 306, 218, 19, '#1f7a68'), shot('g_hop', 108, 288, 78), text('một đốm nhỏ thôi', 262, 262, 19, INK), text('cũng bỏ cả ổ', 262, 292, 24, '#d0483c'), text('không ngửi, không ăn', 270, 322, 18, INK)],
     label='Râu bánh mì là nấm mốc ưa chỗ ẩm', notes=['Nhìn bằng mắt', 'Để yên hộp kín', 'Gọi người lớn', 'Bỏ cả ổ', 'Lau sạch, để khô'])
