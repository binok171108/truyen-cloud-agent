import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # chú chim cắm ngược đôi cánh như lắp nhầm, có mũi tên giật lùi
    d.mau('#8fe8b0'); d.oval(250, 210, 360, 300); d.oval(345, 185, 405, 240); d.mau('#ffffff'); d.dot(385, 206, 6); d.mau('#ff9a88'); d.line([(404, 212), (478, 218)], 7); d.mau('#8fe8b0'); d.line([(256, 270), (205, 320)], 9); d.line([(252, 280), (225, 335)], 9)
    d.mau('#ffe08a'); d.line([(300, 215), (330, 130), (372, 140), (318, 212)], 9); d.line([(312, 292), (350, 372), (388, 356), (332, 288)], 9); d.mau('#ffffff'); d.dot(306, 218, 9); d.dot(318, 290, 9); d.text('ốc vít?', 452, 330, 28); d.line([(410, 326), (334, 294)], 4)
    d.mau('#9fd8ff'); d.line([(190, 200), (100, 200)], 9); d.line([(126, 178), (98, 200), (126, 222)], 9); d.text('bay lùi', 138, 250, 28)
def so8(d):
    import math as m; q = [(222+92*m.sin(t), 128+16*m.sin(2*t)) for t in [2*m.pi*i/60 for i in range(61)]]; d.line(q, '#ffb01c', 6)
make('01', 'CÁNH CHIM GẮN NGƯỢC!', [ve], [fn(so8), shot('chimruoi', 214, 214, 214), arrow(120, 262, 120, 318, '#4aa8dc', 9), arrow(320, 262, 320, 318, '#4aa8dc', 9), text('gió', 86, 292, 20, '#3a7ca8')], 'Cánh vẽ số tám, quạt lượt nào cũng đỡ', ['Vai xoay', 'Cổ cánh vặn', 'Quạt tới: đỡ', 'Quạt về: cũng đỡ', 'Nên lùi rất giỏi'])
