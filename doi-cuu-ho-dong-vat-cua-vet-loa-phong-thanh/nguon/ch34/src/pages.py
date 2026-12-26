import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # voi cắm vòi như ống hút sọc vào ly nước, nước chạy lên đầu thành bong bóng
    d.mau('#c8d4f0'); d.oval(120, 170, 290, 300, 8); d.oval(250, 140, 350, 240, 8); d.oval(236, 165, 290, 235, 6); [d.line([(x, 290), (x, 345)], 9) for x in (150, 180, 236, 264)]; d.line([(120, 220), (100, 270)], 6); d.mau('#ffffff'); d.dot(318, 182, 8)
    d.mau('#ff9a88'); d.line([(346, 196), (392, 210), (420, 250), (430, 330)], 13); d.mau('#ffffff'); [d.line([(x-8, y+4), (x+10, y-4)], 5) for x, y in ((374, 204), (404, 228), (422, 262), (427, 296))]
    d.mau('#9fd8ff'); d.line([(386, 278), (398, 372), (468, 372), (480, 278)], 8); d.line([(392, 306), (474, 306)], 6); [d.oval(x-r, y-r, x+r, y+r, 5) for x, y, r in ((300, 118, 12), (330, 130, 8), (276, 128, 7))]
    d.mau('#ffe08a'); d.text('ỰC!', 500, 176, 50); d.text('lên đầu luôn', 176, 136, 27)
def giot(d):
    for x, y in ((214, 214), (206, 226), (222, 228)): d.oval(x-5, y-6, x+5, y+7, '#4aa8dc')
make('34', 'VOI CÓ ỐNG HÚT KHỔNG LỒ!', [ve], [shot('voi', 150, 246, 200), shot('khoanh', 330, 236, 128), text('khoanh vòi', 330, 322, 18, '#a8482c')], 'Hút vào vòi rồi phun vào miệng', ['Vòi: mũi và môi', 'Không có xương', 'Cơ dọc, cơ nan hoa', 'Một ngón ở đầu vòi', 'Voi con uống bằng miệng'])
