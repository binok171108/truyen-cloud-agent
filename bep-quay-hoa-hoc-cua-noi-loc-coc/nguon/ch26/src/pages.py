import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
# Nồi vẽ: chai bụng phệ có mặt cười, một bàn tay lạ nghiêng bình rót thêm nước
make('26', ve=[lambda d: d.line([(165, 130), (165, 108), (225, 108), (225, 130)]), lambda d: d.line([(165, 130), (110, 185), (92, 245), (112, 315), (280, 315), (300, 245), (282, 185), (225, 130)]), lambda d: d.dot(170, 225, 7), lambda d: d.dot(222, 225, 7), lambda d: d.arc(168, 228, 224, 272, 20, 160),
               lambda d: d.line([(300, 78), (372, 52), (404, 128), (332, 154), (300, 78), (268, 72)]), lambda d: d.arc(372, 62, 432, 122, -70, 110), lambda d: d.line([(262, 84), (250, 104)], 8), lambda d: d.line([(240, 78), (226, 98)], 8), lambda d: d.line([(420, 110), (478, 150)], 14)],
     ve_chu='Ai rót thêm?', ro=[shot('long', 130, 172, 178), shot('dong', 322, 166, 196), arrow(196, 172, 238, 172) , text('LỎNG', 130, 66, 24, '#2f7ca0'), text('ĐÁ', 322, 54, 24, '#d0603c'), text('chen sát nhau', 130, 288, 20, INK), text('đứng xa nhau hơn', 322, 288, 20, INK), text('vẫn 24 hạt nước', 226, 318, 22, '#2f7ca0')],
     label='Nước đông thành đá thì nở ra', notes=['Không ai rót thêm', 'Hạt không to ra', 'Nắm tay sáu bạn', 'nên cần rộng chỗ', 'Nhớ chừa chỗ!'])
