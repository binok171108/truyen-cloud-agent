import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
def coc(cx, c0, c1, y0=112, h=122):   # cốc thủy tinh đựng nước màu
    def f(d):
        w1, w0 = 40, 29; y1 = y0+h; yl = y0+h*.30; wl = w1-(w1-w0)*.30
        d.poly([(cx-w1, y0), (cx+w1, y0), (cx+w0, y1), (cx-w0, y1)], '#eef9fe', '#8fc4dc', 4); d.poly([(cx-wl+3, yl), (cx+wl-3, yl), (cx+w0-3, y1-5), (cx-w0+3, y1-5)], c0, None); d.oval(cx-wl+3, yl-6, cx+wl-3, yl+6, c1, None); d.line([(cx-wl+13, yl+16), (cx-w0+10, y1-18)], '#ffffff', 5); d.oval(cx-w1, y0-7, cx+w1, y0+7, None, '#8fc4dc', 4)
    return fn(f)
make('08', ve=[lambda d: d.arc(70, 90, 420, 440, 184, 316), lambda d: d.arc(100, 120, 390, 410, 186, 318), lambda d: d.arc(130, 150, 360, 380, 188, 322), lambda d: d.line([(262, 268), (274, 330), (398, 330), (410, 268)]), lambda d: d.oval(262, 250, 410, 286), lambda d: d.line([(300, 236), (292, 214)], 9), lambda d: d.line([(372, 236), (384, 212)], 9), lambda d: d.line([(336, 230), (337, 204)], 9), lambda d: d.dot(452, 160, 7), lambda d: d.dot(488, 160, 7), lambda d: d.arc(440, 168, 500, 214, 20, 160, 9), lambda d: d.oval(420, 118, 520, 224)],
     ve_chu='Cầu vồng rơi tõm?', chu_at=(330, 366), ro=[coc(105, '#f0508c', '#ff9cc0'), coc(222, '#8450b8', '#b890e0'), coc(339, '#2c90c8', '#6cd0d8'), text('chua', 105, 82, 26, '#d83c74'), text('nước lọc', 222, 82, 24, '#7a4cb0'), text('muối nở', 339, 82, 24, '#2478ac'), text('hồng', 105, 268, 25, '#d83c74'), text('tím', 222, 268, 25, '#7a4cb0'), text('xanh', 339, 268, 25, '#2478ac'), text('vẫn là màu bắp cải', 222, 312, 22, INK)],
     label='Bắp cải báo: chua hay kiềm', notes=['Vò lá lấy màu', 'Gặp chua: hồng', 'Gặp kiềm: xanh', 'Đồ thử: không nếm', 'Rửa tay sau khi thử'])
