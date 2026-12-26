import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # lọ hoa cắm cành san hô
    d.mau('#9fd8ff'); d.line([(262, 262), (244, 300), (238, 350), (262, 388), (360, 388), (384, 350), (378, 300), (360, 262), (262, 262)], 9); d.line([(246, 322), (376, 322)], 6)
    d.mau('#ff9ad0'); d.line([(311, 262), (311, 196)], 11); d.line([(311, 222), (258, 176), (232, 176)], 10); d.line([(258, 176), (262, 140)], 9); d.line([(311, 212), (368, 168), (396, 172)], 10); d.line([(368, 168), (362, 132)], 9); d.line([(311, 196), (308, 134)], 9)
    d.mau('#ffe08a'); [d.dot(x, y, 10) for x, y in ((230, 174), (262, 136), (308, 130), (362, 128), (400, 172))]; d.mau('#ffffff'); d.text('HÁI ĐI!', 500, 226, 42); d.line([(476, 262), (420, 268)], 6); d.mau('#8fe8b0'); d.text('đẹp mê', 128, 260, 32)
make('28', 'HOA ĐÁ CẮM LỌ!', [ve], [shot('polip', 150, 214, 222), shot('canhsan', 322, 206, 168), text('một pô-líp', 150, 116, 20, '#c8562c'), text('cả một cành', 322, 116, 20, '#a83c84')], 'Hỏi người biết rõ rồi hãy kể', ['San hô: con vật', 'Mười hai tua mềm', 'Nhà là cốc đá vôi', 'Đêm giơ tua bắt mồi', 'Đừng bẻ, đừng mua'])
