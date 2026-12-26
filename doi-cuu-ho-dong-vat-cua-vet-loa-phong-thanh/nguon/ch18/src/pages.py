import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # cá hề giữa đám tua, tia chích tưởng tượng, mặt nhăn
    d.mau('#8fe8b0'); [d.line([(150+i*44, 385), (150+i*44+(-1)**i*12, 320), (150+i*44, 262+abs(i-4)*8)], 9) for i in range(9)]
    d.mau('#ffb05c'); d.oval(220, 176, 404, 282, 8); d.line([(222, 229), (172, 192), (172, 266), (222, 229)], 8); d.mau('#ffffff'); [d.line([(x, 184+k), (x-6, 230), (x, 274-k)], 8) for x, k in ((352, 6), (300, -4), (248, 12))]
    d.line([(368, 206), (384, 218), (368, 226)], 5); d.mau('#ffe08a'); [d.line([(x, y), (x+14, y+16), (x+2, y+20), (x+18, y+40)], 7) for x, y in ((196, 122), (300, 112), (404, 126))]; d.text('ÁI!', 508, 210, 46)
make('18', 'CÁ HỀ BỊ CHÍCH!', [ve], [shot('haiquy', 145, 258, 138), shot('cahe', 286, 192, 112), text('lớp nhầy', 296, 118, 20, '#2f7ec8'), text('tua mềm', 112, 160, 20, '#7a48b8')], 'Chờ xem thêm rồi hãy kể', ['Tua biết chích', 'Cá có lớp nhầy', 'Làm quen từ từ', 'Cá đuổi kẻ gặm', 'Hải quỳ cho ở'])
