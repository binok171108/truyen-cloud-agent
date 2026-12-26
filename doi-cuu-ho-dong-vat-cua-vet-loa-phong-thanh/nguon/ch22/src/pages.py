import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
def ve(d):   # hai bạn rái cá đeo băng đô, ngả người kéo co
    for s, x in ((1, 170), (-1, 470)):
        d.mau('#f0c890'); d.oval(x-34, 196, x+34, 258); d.oval(x-30-s*14, 254, x+30-s*14, 344); d.line([(x-s*24, 340), (x-s*44, 370), (x-s*14, 372)], 8); d.line([(x+s*2, 342), (x+s*22, 372), (x+s*44, 366)], 8); d.line([(x+s*10, 282), (x+s*56, 292)], 10); d.line([(x-s*40, 330), (x-s*78, 352)], 9)
        d.mau('#ffffff'); d.dot(x-10, 222, 5); d.dot(x+12, 222, 5); d.dot(x+s*2, 236, 7); d.line([(x+s*20, 238), (x+s*52, 232)], 3); d.line([(x+s*20, 244), (x+s*50, 250)], 3); d.mau('#ff9a88'); d.line([(x-33, 208), (x+33, 208)], 7)
    d.mau('#ffe08a'); d.line([(214, 294), (270, 288), (320, 292), (370, 288), (426, 294)], 8); d.mau('#ff9a88'); d.line([(320, 276), (320, 330), (344, 318), (320, 306)], 6); d.mau('#9fd8ff'); d.text('một, hai, ba...', 320, 170, 30); d.line([(76+i*17, 384+(6 if i % 2 else -5)) for i in range(30)], 5)
def nuoc(d): d.poly([(52, 214), (396, 214), (396, 330), (52, 330)], '#bfe6f2', None); d.line([(52, 214), (396, 214)], '#4aa8dc', 5)
make('22', 'RÁI CÁ THI KÉO CO!', [ve], [fn(nuoc), shot('raica', 222, 206, 230), text('tảo bẹ giữ', 118, 300, 19, '#7a6414'), arrow(150, 284, 190, 246, '#a08420', 7), text('ngủ ngon', 330, 122, 19, '#2f7ab0')], 'Quấn tảo bẹ là khỏi trôi', ['Nằm ngửa ngủ', 'Hay quấn tảo bẹ', 'Đôi khi nắm tay', 'Lông rất dày', 'Giữ khí cho ấm'])
