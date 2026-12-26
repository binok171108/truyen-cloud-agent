import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # bạn gấu đứng cạnh xô sơn, cây cọ quét ngang lưng
    d.mau('#ffffff'); d.oval(190, 210, 390, 320); d.oval(370, 190, 450, 250); d.oval(384, 172, 402, 192, 6); d.dot(452, 222, 8); d.dot(418, 212, 5); [d.line([(x, 306), (x, 372), (x+18, 372)], 9) for x in (222, 256, 330, 362)]
    d.mau('#ffe08a'); d.line([(250, 128), (290, 196)], 10); d.to([(276, 190), (308, 176), (322, 206), (290, 218)]); d.line([(276, 190), (308, 176), (322, 206), (290, 218), (276, 190)], 6)
    d.mau('#9fd8ff'); d.line([(486, 300), (496, 376), (560, 376), (570, 300), (486, 300)], 8); d.arc(490, 262, 566, 338, 180, 360, 5); d.text('SƠN', 528, 342, 28); [d.line([(x, 326), (x, y)], 6) for x, y in ((300, 352), (286, 344))]; d.mau('#ff9a88'); d.text('trắng tinh!', 140, 170, 30)
make('14', 'GẤU ĐƯỢC SƠN TRẮNG!', [ve], [shot('gau', 150, 212, 178), shot('soi', 316, 168, 96), arrow(196, 178, 252, 164, '#4aa8dc', 6), text('lông rỗng ruột', 316, 228, 19, '#2f6f9c'), fn(lambda d: d.oval(262, 256, 292, 286, '#2a2430', '#ffffff', 2)), text('da đen', 336, 272, 20, '#3a3040')], 'Lông không màu nhìn thành trắng', ['Không có sơn', 'Lông rỗng ruột', 'Da màu đen', 'Lông dày, mỡ dày', 'nên gấu rất ấm'])
