import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # chú cú có cái cổ xoắn như khăn vắt, mắt chóng mặt
    d.mau('#ffe08a'); d.oval(240, 262, 360, 386); d.line([(268, 300), (252, 350)], 6); d.line([(332, 300), (348, 350)], 6)
    d.mau('#ff9a88'); d.line([(272, 262), (330, 248), (272, 232), (330, 218)], 9); d.line([(328, 262), (272, 248), (330, 232), (274, 218)], 7)
    d.mau('#ffffff'); d.oval(236, 122, 366, 214); [d.oval(x-17, 146, x+17, 180, 6) for x in (274, 328)]; d.dot(274, 163, 5); d.dot(328, 163, 5); d.line([(296, 178), (301, 194), (307, 178)], 6)
    d.mau('#9fd8ff'); d.arc(190, 104, 412, 232, 20, -200, 8); d.line([(182, 196), (196, 180), (214, 194)], 8); d.text('vặn như vắt khăn!', 478, 300, 28); d.line([(428, 284), (352, 242)], 4); d.text('hỏng mất rồi?', 140, 330, 28)
def cung(d): d.arc(282, 100, 350, 128, 10, 280, "#f0603c", 7)
make('16', 'CÚ VẶN NGƯỢC ĐẦU!', [ve], [shot('cuto', 150, 218, 226), shot('dongho', 316, 224, 150), text('ba phần tư', 316, 318, 20, '#2f6ca0')], 'Mắt không đảo nên phải xoay đầu', ['Mười bốn đốt cổ', 'Ba phần tư vòng', 'Rồi quay ngược về', 'Máu vẫn chảy đều', 'Bạn của nhà nông'])
