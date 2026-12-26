import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
import math as m
def ve(d):   # quả thông tròn vo lăn xuống dốc, có vệt gió và mấy chiếc lá hoảng hồn
    d.mau('#8fe8b0'); d.line([(70, 250), (200, 300), (400, 362), (570, 384)], 8)
    d.mau('#ffc88a'); d.oval(255, 180, 405, 325, 8); cx, cy = 330, 252
    for r in range(3):
        y = cy-44+r*42
        for k in range(4-(r % 2)): x = cx-52+k*36+(18 if r % 2 else 0); d.arc(x-18, y-20, x+18, y+18, 20, 160, 6)
    d.line([(330, 180), (338, 152)], 9); d.mau('#9fd8ff'); [d.line([(110+q*18, 160+q*34), (222+q*8, 178+q*34)], 7) for q in range(3)]
    d.mau('#ffe08a'); d.arc(400, 130, 520, 250, 250, 40, 8); d.line([(520, 175), (512, 208), (482, 196)], 8); d.text('lăn lông lốc!', 190, 352, 28)
make('35', 'QUẢ THÔNG BIẾT LĂN!', [ve], [shot('tete', 170, 140, 150), shot('tetecuon', 270, 272, 150), arrow(140, 212, 176, 262, '#e8743c', 9), text('sợ thì', 92, 238, 20, '#a85a34'), text('nằm im', 158, 322, 20, '#3a7ca8')], 'Tê tê cuộn tròn tại chỗ khi sợ', ['Vảy bằng sừng', 'Như mái ngói', 'Giấu mặt, bụng', 'Yên lặng thì mở', 'Không hề lăn'])
