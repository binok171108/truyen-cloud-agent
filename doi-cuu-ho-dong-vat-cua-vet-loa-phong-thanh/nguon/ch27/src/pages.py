import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # chim to toát mồ hôi, rơi tõm, phao cứu hộ chờ sẵn
    d.mau('#ffffff'); d.oval(250, 170, 360, 232); d.oval(345, 176, 392, 216); d.mau('#ffb4a0'); d.line([(390, 198), (426, 206)], 8); d.mau('#ffffff'); d.line([(300, 176), (250, 128), (170, 150), (112, 210)], 9); d.line([(316, 176), (360, 132), (450, 142), (520, 200)], 9)
    d.mau('#ffffff'); d.line([(362, 188), (374, 200)], 4); d.line([(374, 188), (362, 200)], 4); d.mau('#9fd8ff'); [d.line([(x, y), (x-6, y+18)], 6) for x, y in ((410, 160), (432, 178), (232, 170), (214, 194))]
    d.mau('#ffe08a'); d.line([(305, 246), (305, 306)], 9); d.line([(282, 284), (305, 308), (328, 284)], 9); d.text('mỏi quá!', 480, 268, 30)
    d.mau('#9fd8ff'); d.line([(70, 366), (110, 348), (150, 366), (190, 348), (230, 366), (270, 348), (310, 366), (350, 348), (390, 366), (430, 348), (470, 366), (510, 348), (560, 366)], 8); d.mau('#ff9a88'); d.oval(396, 300, 470, 340); d.text('phao!', 520, 322, 26)
def vong(d):
    import math as m; q = [(214+128*m.cos(t), 206-62*m.cos(t-.55)-10*m.sin(t)) for t in [2*m.pi*i/60 for i in range(61)]]; d.line(q[:20], '#4aa8dc', 6); d.line(q[19:40], '#f0a03c', 6); d.line(q[39:], '#f0a03c', 6); d.line([(40+18*k, 330+7*(k % 2)) for k in range(20)], '#4a94c0', 6)
make('27', 'BAY MÃI SẼ MỎI MÀ RƠI!', [ve], [fn(vong), shot('haiau', 214, 196, 176), arrow(372, 120, 292, 120, '#4aa8dc', 11), arrow(362, 296, 322, 296, '#8cc8e8', 7), text('gió mạnh', 330, 98, 18, '#3a7ca8'), text('gió yếu', 352, 318, 16, '#3a7ca8')], 'Vai có gân giữ, bay thì mượn sức gió', ['Leo ngược gió', 'Ngoặt trên cao', 'Lao xuôi gió', 'Ngoặt sát sóng', 'Vỗ cánh rất ít'])
