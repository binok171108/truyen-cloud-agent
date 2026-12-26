import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # khẩu pháo dưới biển bắn đùng đùng
    d.mau('#9fd8ff'); [d.line([(70+i*22, 150+(i % 2)*10) for i in range(23)], 6)]
    d.mau('#ffffff'); d.line([(150, 300), (300, 226)], 9); d.line([(176, 346), (326, 268)], 9); d.oval(288, 218, 338, 276, 8); d.arc(136, 292, 190, 352, 90, 270, 9); d.oval(190, 306, 262, 378, 9); d.dot(226, 342, 8)
    d.mau('#ffb05c'); [d.line([(400+30*a, 222+30*b), (400+66*a, 222+66*b)], 9) for a, b in ((1, 0), (.7, -.7), (0, -1), (.7, .7), (0, 1), (-.7, -.7))]; d.mau('#ffe08a'); d.text('ĐÙNG!', 510, 330, 40); d.mau('#8fe8b0'); d.oval(84, 206, 128, 236, 6); d.line([(84, 221), (62, 206), (62, 236), (84, 221)], 6); d.dot(114, 217, 4)
make('05', 'CÓ NGƯỜI BẮN PHÁO!', [ve], [shot('tomtit', 206, 208, 236), text('yên ngựa', 256, 112, 19, '#c8701c'), text('chùy', 372, 300, 20, '#c8362c')], 'Càng nén như lò xo rồi bật ra', ['Cơ ép yên ngựa', 'Chốt khóa lại', 'Nhả chốt: bật!', 'Bong bóng xẹp', 'nên có tiếng tách'])
