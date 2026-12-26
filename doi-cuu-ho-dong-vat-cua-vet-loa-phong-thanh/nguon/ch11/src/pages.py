import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # hòn đảo tròn có cây dừa, đang phun nước
    d.mau('#9fd8ff'); d.line([(66+i*25, 318+(i % 2)*12) for i in range(21)], 7); d.line([(96+i*25, 356+(i % 2)*10) for i in range(18)], 5)
    d.mau('#ffffff'); d.arc(150, 216, 470, 420, 182, 358, 9); d.mau('#ffe08a'); d.line([(250, 226), (262, 176), (284, 140)], 9)
    d.mau('#8fe8b0'); [d.line([(284, 140), (284+a*36, 128+b*14), (284+a*66, 146+b*26)], 7) for a, b in ((-1, 0), (1, 0), (-.8, -1.2), (.8, -1.2))]
    d.mau('#9fd8ff'); [d.line([(382, 214), (382+a*22, 172), (382+a*50, 150+abs(a)*16)], 6) for a in (-1, 0, 1)]; d.mau('#ff9a88'); d.text('?', 520, 210, 70)
make('11', 'ĐẢO MỚI MỌC GIỮA BIỂN!', [ve], [shot('cavoi', 214, 196, 300), text('vây lưng bé tẹo', 128, 118, 18, '#c8701c'), text('tấm sừng lọc', 318, 290, 19, '#c8362c')], 'Cá voi xanh, loài vật lớn nhất', ['Dài bằng hai xe buýt', 'Ăn tép biển tí hon', 'Lọc bằng tấm sừng', 'Tim đập rất chậm'], bg=('#d4ecf8', '#e8f8f4'))
