import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # đàn chim cầm phấn viết chữ V, có mũi tên chỉ vào Vẹt
    P = [(150, 150), (190, 200), (230, 252), (270, 308), (310, 252), (350, 200), (390, 150)]
    for k, (x, y) in enumerate(P):
        d.mau(('#ffe08a', '#ffffff')[k % 2]); d.line([(x-26, y-14), (x-10, y-22), (x, y), (x+10, y-22), (x+26, y-14)], 8)
    d.mau('#ff9a88'); d.text('= Vẹt!', 480, 220, 46); d.mau('#8fe8b0'); d.oval(452, 278, 520, 346); d.mau('#ffffff'); d.dot(476, 302, 6); d.dot(500, 302, 6); d.mau('#ffd45a'); d.line([(482, 316), (490, 330), (498, 316)], 7)
    d.mau('#9fd8ff'); d.text('ký tên đây!', 200, 366, 28)
P5 = [(222, 278), (150, 220), (294, 220), (92, 156), (352, 156)]
make('15', 'CHIM VIẾT TÊN VẸT!', [ve], [*[shot('ngong', x, y, 54) for x, y in P5[::-1]], arrow(222, 190, 222, 236, '#5a86c0', 9), arrow(146, 312, 146, 268, '#f08a2c', 9), arrow(298, 312, 298, 268, '#f08a2c', 9), text('gió nâng', 92, 304, 20, '#c8641c'), text('gió nâng', 352, 304, 20, '#c8641c'), text('gió đè', 222, 168, 20, '#4a6c9c')], 'Bay lệch sang bên để nhờ gió nâng', ['Sau lưng: gió đè', 'Cạnh cánh: nâng', 'Vỗ đỡ mệt hơn', 'Đổi bạn bay đầu', 'Thay phiên nhau'])
