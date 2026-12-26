import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
def tui(x, y, w, h):   # túi giấy vẽ tay, thấy bên trong
    def f(d):
        d.rect(x-w/2, y-h/2, x+w/2, y+h/2, '#f0cc96', '#b8824c', 4, 10); z = [(x-w/2+w*i/12, y-h/2-(10 if i % 2 else 0)) for i in range(13)]; d.poly(z+[(x+w/2, y-h/2+14), (x-w/2, y-h/2+14)], '#dfae70', '#b8824c'); d.rect(x-w*.42, y-h*.32, x+w*.42, y+h*.42, '#a8744a', '#fff0cc', 3, 14)
    return fn(f)
dom = lambda P: fn(lambda d: [(d.oval(x-15, y-6, x-4, y+3, '#ffffff', None), d.oval(x+4, y-6, x+15, y+3, '#ffffff', None), d.oval(x-7, y-7, x+7, y+7, '#ffd83c', '#f0a820', 2)) for x, y in P])
make('31', ve=[lambda d: d.arc(120, -110, 480, 250, 33, 147, 13), lambda d: d.arc(150, -40, 450, 190, 40, 140, 12), lambda d: d.line([(185, 149), (149, 168)], 12), lambda d: d.line([(415, 149), (451, 168), (474, 136)], 12),   # trái chuối
     lambda d: d.line([(300, 330), (300, 196)], 8), lambda d: d.line([(340, 330), (340, 196)], 8), *[(lambda d, y=y: d.line([(300, y), (340, y)], 7)) for y in (222, 250, 278, 306)],   # thang
     lambda d: d.oval(296, 62, 344, 110, 10), lambda d: d.arc(286, 46, 354, 96, 180, 360, 10), lambda d: d.line([(278, 70), (362, 70)], 9), lambda d: d.dot(312, 88, 4), lambda d: d.dot(328, 88, 4),   # chú thợ đội mũ
     lambda d: d.line([(320, 110), (320, 158)], 10), lambda d: d.line([(320, 158), (308, 192)], 9), lambda d: d.line([(320, 158), (334, 192)], 9), lambda d: d.line([(320, 126), (384, 140)], 9), lambda d: d.line([(384, 118), (384, 166)], 8), lambda d: d.oval(374, 164, 396, 188, 12), lambda d: d.line([(320, 126), (284, 148)], 9)],
     ve_chu='Có chú thợ sơn?', ro=[tui(220, 150, 330, 188), shot('g_xanh', 146, 168, 88), shot('chinto', 312, 162, 112), dom([(272, 118), (246, 142), (222, 112), (262, 182), (206, 150)]), arrow(286, 206, 198, 206, '#ffe45c', 7),
        text('khí ê-ti-len: “chín đi thôi!”', 220, 262, 20, '#c0602c'), shot('g_xanh', 96, 304, 58), arrow(142, 304, 178, 304, '#d8604c', 7), shot('nai', 224, 304, 58), text('vàng, mềm, ngọt', 332, 304, 17, INK)],
     label='Trái chín nhắn bạn cùng chín', notes=['Túi giấy, gấp miệng', 'Thêm một trái chín', 'Để chỗ mát', 'Rửa tay, rửa trái', 'Túi: đừng trùm đầu!'])
