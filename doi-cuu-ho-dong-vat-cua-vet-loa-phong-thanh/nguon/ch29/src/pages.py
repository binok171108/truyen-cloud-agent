import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # hòn đá có hai chân nhảy qua đống tuyết
    d.mau('#ffffff'); d.line([(80, 372), (150, 340), (230, 356), (320, 336), (420, 358), (560, 340)], 9); d.arc(120, 170, 330, 340, 200, 340, 5); d.arc(330, 190, 470, 340, 200, 335, 5)
    d.mau('#ffe08a'); d.to([(400, 150), (468, 132), (520, 168), (516, 222), (440, 240), (392, 206)]); d.line([(400, 150), (468, 132), (520, 168), (516, 222), (440, 240), (392, 206), (400, 150)], 8); d.line([(424, 236), (404, 276), (430, 282)], 8); d.line([(486, 234), (500, 274), (528, 270)], 8); d.mau('#ffffff'); d.dot(436, 180, 8); d.dot(478, 176, 8); d.arc(438, 188, 482, 218, 10, 170, 5)
    d.mau('#9fd8ff'); d.text('boing!', 176, 160, 34); d.text('đá thần kỳ?', 210, 268, 30)
make('29', 'HÒN ĐÁ BIẾT NHẢY!', [ve], [shot('echanh', 150, 196, 158), shot('tebao', 336, 176, 126), text('đường ở trong', 336, 256, 19, '#b8641c'), text('băng ở ngoài', 336, 280, 19, '#2f6f9c'), arrow(226, 206, 262, 186, '#f0a03c', 6)], 'Đông cứng mà vẫn sống, xuân thì tan', ['Không phải đá', 'Ngủ dưới lá mục', 'Tim đập trước', 'Rồi thở, rồi chân', 'Mai mới nhảy khỏe'])
