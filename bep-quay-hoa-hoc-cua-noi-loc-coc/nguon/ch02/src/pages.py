import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
C = (205, 175); canh = [(C[0]+math.cos(a)*62, C[1]+math.sin(a)*62) for a in (-1.57, .52, 2.62)]
make('02', ve=[lambda d: d.oval(110, 80, 300, 270)] + [(lambda d, p=p: d.oval(min(C[0], p[0])-14, min(C[1], p[1])-14, max(C[0], p[0])+14, max(C[1], p[1])+14, 10)) for p in canh] + [lambda d: d.dot(C[0], C[1], 12), lambda d: d.line([(205, 272), (205, 318)]), lambda d: d.line([(150, 322), (260, 322)]),
    lambda d: d.line([(325+k*11, 130+math.sin(k*.9)*9) for k in range(10)], 11), lambda d: d.line([(325+k*9, 180+math.sin(k*.9)*9) for k in range(10)], 11), lambda d: d.line([(325+k*11, 230+math.sin(k*.9)*9) for k in range(10)], 11),
    lambda d: d.oval(455, 75, 555, 175), lambda d: d.arc(438, 130, 572, 200, 0, 180), lambda d: d.line([(445, 180), (505, 325), (565, 180)]), lambda d: d.line([(470, 235), (535, 205)], 9), lambda d: d.line([(488, 278), (548, 232)], 9)],
     ve_chu='Quạt mạnh là ra kem?', ro=[shot('luoida', 135, 190, 200), shot('tuito', 325, 195, 175), arrow(262, 175, 215, 175, '#f08a2c', 12), text('ĐÁ + MUỐI', 135, 66, 23, '#2f7ca0'), text('TÚI SỮA', 325, 66, 23, '#d0603c'), text('hơi ấm', 238, 142, 20, '#d06a1c'), text('đá tan', 135, 314, 21, INK), text('mất hơi ấm: kem!', 322, 314, 21, INK)],
     label='Muối làm đá tan, đá tan hút hơi ấm', notes=['Đeo găng thật dày', 'Rắc muối vào đá', 'Lắc năm, mười phút', 'Lau sạch miệng túi', 'Xong thì rửa tay!'])
