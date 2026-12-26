import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # koala nằm ườn trên cành giữa trưa nắng
    d.mau('#ffe08a'); d.oval(110, 140, 160, 190); [d.line([(135+38*__import__('math').cos(a*.785), 165+38*__import__('math').sin(a*.785)), (135+54*__import__('math').cos(a*.785), 165+54*__import__('math').sin(a*.785))], 6) for a in range(8)]
    d.mau('#d8a884'); d.line([(150, 340), (330, 326), (520, 338)], 12); d.line([(330, 326), (400, 385)], 9)
    d.mau('#e8e4f0'); d.oval(330, 240, 470, 322); d.oval(255, 205, 355, 300); d.oval(238, 180, 285, 228); d.oval(326, 178, 374, 226); d.line([(440, 310), (452, 365)], 10); d.line([(300, 300), (292, 356)], 10); d.mau('#ffffff'); d.oval(294, 244, 316, 282); d.line([(270, 246), (280, 252), (290, 246)], 5); d.line([(320, 246), (330, 252), (340, 246)], 5)
    d.mau('#9fd8ff'); d.text('khò', 400, 196, 34); d.text('khò', 462, 160, 42)
make('13', 'GẤU KOALA LƯỜI NHẤT!', [ve], [shot('koala', 128, 218, 236), shot('dongho', 312, 218, 238)], 'Lá ít sức: ngủ và nghỉ để dành sức', ['Lá dai, ít chất', 'Bụng làm thật lâu', 'Ngủ và nghỉ nhiều', 'Tối mới đi ăn', 'Là thú có túi'])
