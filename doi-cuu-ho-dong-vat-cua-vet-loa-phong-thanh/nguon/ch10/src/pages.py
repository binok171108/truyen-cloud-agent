import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # báo tí hon vướng trong chiếc đuôi dài ngoằng thắt nút
    d.mau('#ffd890'); d.oval(150, 232, 290, 296); d.oval(270, 190, 330, 246); d.line([(282, 196), (276, 172), (294, 188)], 7); d.line([(312, 188), (324, 170), (328, 198)], 7)
    for x in (172, 200, 240, 268): d.line([(x, 290), (x-6, 336)], 8)
    d.mau('#ffffff'); d.dot(314, 212, 5); d.line([(300, 232), (312, 226), (322, 233)], 4)
    for x, y in ((180, 256), (210, 270), (236, 252), (262, 268)): d.dot(x, y, 6)
    d.mau('#ff9a88'); d.line([(150, 262), (104, 300), (96, 356), (180, 372), (300, 360), (400, 372), (440, 320), (398, 280), (376, 326), (430, 366), (510, 340), (536, 262)], 9); d.mau('#9fd8ff'); d.text('vướng ghê!', 466, 196, 30); d.line([(452, 218), (430, 268)], 5); d.line([(420, 250), (430, 270), (446, 256)], 5)
def cua(d): d.line([(70, 312), (170, 306), (262, 280), (330, 220), (362, 130)], '#d8a868', 13)
make('10', 'ĐUÔI DÀI VƯỚNG VÍU!', [ve], [fn(cua), shot('baogepa', 214, 206, 176), arrow(338, 236, 366, 170, '#2f7cc0', 8), text('thân', 384, 214, 19, '#2f6ca0'), arrow(86, 208, 78, 142, '#f0603c', 8), text('đuôi', 78, 122, 19, '#c8482c')], 'Đuôi quất một bên, thân rẽ bên kia', ['Vuốt bám đất', 'Lưng như lò xo', 'Đuôi quất để rẽ', 'Chạy quãng ngắn', 'Rồi nghỉ lấy hơi'])
