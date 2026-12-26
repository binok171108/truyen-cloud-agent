import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # con cá ngậm dây bóng bay
    d.mau('#8fe8b0'); d.oval(210, 196, 390, 330, 9); d.line([(212, 262), (150, 218), (150, 306), (212, 264)], 9); d.mau('#ffffff'); d.dot(350, 240, 9); d.arc(352, 262, 392, 292, 60, 200, 7)
    d.mau('#ff9a88'); d.oval(258, 222, 334, 312, 8); d.line([(296, 312), (288, 326), (306, 326), (296, 312)], 6); d.mau('#ffe08a'); d.line([(390, 270), (440, 250), (470, 200)], 5); d.oval(436, 122, 520, 206, 8); d.text('bóng bay?', 490, 262, 30)
    d.mau('#9fd8ff'); d.oval(410, 316, 430, 336, 5); d.oval(440, 340, 454, 354, 5); [d.line([(80+i*24, 372+(i % 2)*10) for i in range(20)], 6)]
make('08', 'CÁ NUỐT BÓNG BAY!', [ve], [shot('canoccat', 206, 214, 226), text('dạ dày gấp nếp', 196, 312, 19, '#c8362c'), text('nước vào', 356, 156, 19, '#2f7ab0')], 'Ngậm từng ngụm nước vào dạ dày', ['Dạ dày co giãn', 'Không xương sườn', 'Vẫn thở bằng mang', 'To gấp 3, 4 lần', 'Chỉ ngắm từ xa'])
