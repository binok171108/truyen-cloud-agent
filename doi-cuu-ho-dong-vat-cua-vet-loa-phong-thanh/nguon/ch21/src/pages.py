import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # cá ngựa đeo nơ, bụng tròn vo có trái tim
    d.mau('#ffe08a'); d.line([(232, 172), (262, 150), (300, 156), (322, 182), (392, 196), (392, 214), (318, 212), (300, 232)], 9); d.dot(292, 182, 8)
    d.arc(228, 176, 330, 330, 110, 262, 9); d.line([(262, 322), (256, 352), (276, 380), (310, 380), (318, 358), (300, 350)], 9); d.oval(262, 236, 352, 326, 9)
    d.mau('#ff9ab8'); d.line([(232, 150), (206, 132), (206, 168), (232, 150), (258, 132), (258, 168), (232, 150)], 7); d.line([(308, 306), (286, 282), (296, 266), (308, 276), (320, 266), (330, 282), (308, 306)], 7)
    d.mau('#ffffff'); d.text('MẸ!', 470, 250, 54); d.mau('#9fd8ff'); d.line([(90+k*14, 386-(k % 2)*10) for k in range(9)], 5); d.line([(440+k*14, 386-(k % 2)*10) for k in range(9)], 5); d.oval(420, 150, 436, 166, 5); d.oval(446, 122, 470, 146, 5)
    d.mau('#8fe8b0'); [d.line([(x, 390), (x+6, 330), (x+16, 280)], 7) for x in (96, 126, 156)]
make('21', 'CÁ NGỰA MẸ MANG BẦU!', [ve], [shot('cbo', 196, 212, 262), text('chiếc túi', 332, 254, 20, '#c8701c'), text('của bố', 332, 278, 20, '#c8362c')], 'Bụng tròn thì thấy, ai thì hỏi kỹ', ['Mẹ làm ra trứng', 'Bố mang trong túi', 'Nuôi nhiều ngày', 'Bố sinh từng tốp', 'Bé tự trôi đi'])
