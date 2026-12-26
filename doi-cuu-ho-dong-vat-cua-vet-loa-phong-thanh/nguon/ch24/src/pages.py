import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # bạn axolotl cài sáu cọng lông vũ, đeo nơ, soi gương
    d.mau('#ffb8c4'); d.oval(196, 214, 336, 318, 9); d.arc(236, 262, 300, 300, 20, 160, 6); d.mau('#ffffff'); d.dot(232, 256, 7); d.dot(302, 256, 7)
    for s in (-1, 1):
        for a, b in ((74, -92), (112, -44), (108, 14)): x0, y0 = 266+s*62, 250; x1, y1 = 266+s*(62+a*.72), 250+b; d.mau('#ff8a9c'); d.line([(x0, y0), (x1, y1)], 7); [d.line([(x0+(x1-x0)*t, y0+(y1-y0)*t), (x0+(x1-x0)*t+s*14, y0+(y1-y0)*t+q)], 4) for t in (.45, .7, .95) for q in (-16, 14)]
    d.mau('#ffe08a'); d.line([(266, 326), (232, 346), (232, 312), (266, 326), (300, 346), (300, 312), (266, 326)], 7); d.oval(452, 176, 548, 300, 8); d.line([(500, 300), (500, 366)], 8); d.mau('#9fd8ff'); d.line([(476, 214), (500, 194)], 5); d.line([(482, 238), (520, 206)], 5); d.text('đi dự hội?', 494, 152, 28); d.text('điệu quá!', 150, 372, 28)
def nuoc(d): d.poly([(48, 128), (396, 128), (396, 330), (48, 330)], '#c4eaf0', None); d.line([(48, 128), (396, 128)], '#4aa8dc', 5); [d.oval(x-r, y-r, x+r, y+r, '#ffffff', '#4aa8dc') for x, y, r in ((92, 178, 10), (120, 156, 7), (78, 226, 8), (356, 168, 8))] if 0 else None
make('24', 'ĐEO LÔNG VŨ LÀM ĐIỆU!', [ve], [fn(nuoc), shot('axo', 222, 236, 236), text('sáu nhánh mang', 252, 150, 20, '#c8362c'), text('ô-xy', 92, 190, 19, '#2f7ab0'), arrow(112, 202, 150, 224, '#4aa8dc', 8)], 'Mang ngoài để thở dưới nước', ['Ba nhánh mỗi bên', 'Lấy ô-xy từ nước', 'Có cả phổi', 'Giữ dáng thơ ấu', 'Ngoài kênh: nâu'])
