import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
make('30', ve=[lambda d: d.oval(190, 130, 410, 330, 13), lambda d: d.line([(196, 158), (404, 158)], 11), lambda d: d.arc(206, 92, 394, 222, 180, 360, 12), lambda d: d.oval(284, 66, 316, 94, 10),
     lambda d: d.dot(258, 206, 9), lambda d: d.dot(342, 206, 9), lambda d: d.line([(236, 188), (274, 194)], 8), lambda d: d.line([(364, 188), (326, 194)], 8), lambda d: d.arc(270, 206, 330, 246, 20, 160, 9),
     lambda d: d.line([(246, 248), (252, 316), (270, 292), (284, 348), (300, 300), (316, 348), (330, 292), (348, 316), (354, 248)], 10),   # râu dài
     lambda d: d.line([(410, 220), (452, 236)], 10), lambda d: d.line([(456, 356), (456, 216)], 11), lambda d: d.arc(424, 190, 458, 236, 180, 360, 10),   # cây gậy
     lambda d: d.line([(190, 220), (152, 250), (166, 276)], 10), lambda d: d.line([(244, 330), (240, 352)], 9), lambda d: d.line([(356, 330), (360, 352)], 9)],
     ve_chu='Tớ già mất rồi?', ro=[shot('g_sang', 118, 150, 76), text('đồng sáng', 118, 204, 19, '#c8602c'), arrow(196, 140, 246, 140, '#d8483c', 8), text('+ ô-xy', 220, 112, 18, '#c83c30'), shot('g_ao', 330, 142, 100), text('thêm áo nâu', 330, 204, 19, '#7c4c40'), shot('diachanh', 118, 276, 80), text('chanh + muối', 118, 328, 18, '#a87c10'), arrow(196, 280, 246, 280, '#e8a800', 8), shot('g_sang', 330, 278, 76), text('lại sáng bóng', 330, 328, 19, '#c8602c')],
     label='Không phải già, chỉ là áo nâu mỏng', notes=['Chỉ lau áo ngoài', 'Tráng thật sạch', 'Lau cho khô', 'Rửa tay kỹ', 'Đừng chà mỗi ngày'])
