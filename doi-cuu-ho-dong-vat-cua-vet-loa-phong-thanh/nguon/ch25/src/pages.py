import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # chim bói cá thành tên lửa: thân chim, cánh đuôi tên lửa, lửa khói phía sau, sông ở dưới
    d.mau('#9fd8ff'); d.line([(210, 180), (250, 232), (318, 296)], 9); d.line([(246, 146), (302, 196), (336, 282)], 9); d.line([(318, 296), (372, 344), (336, 282)], 8); d.mau('#ffffff'); d.dot(302, 252, 8)
    d.mau('#8fe8b0'); d.line([(222, 196), (178, 232), (240, 226)], 7); d.line([(262, 160), (292, 120), (290, 184)], 7)
    d.mau('#ffb07a'); d.line([(210, 180), (166, 168), (196, 156), (150, 128), (206, 140), (190, 100), (246, 146)], 8); d.mau('#ffffff'); [d.oval(x-r, y-r, x+r, y+r, 5) for x, y, r in ((120, 130, 22), (92, 170, 16), (150, 90, 17))]
    d.mau('#9fd8ff'); [d.line([(x, 372+6*((x//40) % 2)), (x+34, 372+6*(((x//40)+1) % 2))], 7) for x in range(90, 560, 44)]
    d.mau('#ffe08a'); d.text('VÚT!!!', 452, 190, 44); d.text('3... 2... 1...', 456, 246, 28); d.line([(410, 300), (384, 326)], 6)
def nuoc(d):
    d.rect(48, 214, 398, 332, '#a8dcd8', None, 0, 8); d.line([(48, 214), (398, 214)], '#3c80a6', 4); d.line([(190, 158), (262, 214)], '#f0a020', 4); d.line([(262, 214), (306, 300)], '#f0a020', 4); [d.line([(262+k*13, 214+k*10), (269+k*13, 219.5+k*10)], '#ffffff', 4) for k in range(4)]
make('25', 'TÊN LỬA LAO XUỐNG SÔNG!', [ve], [fn(nuoc), shot('boicatin', 146, 158, 172), shot('caao', 322, 254, 62), shot('ca', 322, 306, 62), text('mắt thấy', 362, 226, 16, '#3a7ca8'), text('cá thật', 238, 312, 16, '#a8482c')], 'Cá thật nằm sâu hơn chỗ mắt thấy', ['Canh thật kỹ', 'Mỏ nhọn rẽ nước', 'Vài giọt bắn lên', 'Có lúc cũng trượt', 'Tổ trong bờ đất'])
