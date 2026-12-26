import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
make('06', ve=[lambda d: d.arc(70, 60, 510, 460, 180, 360, 15), lambda d: d.line([(70, 260), (92, 316), (488, 316), (510, 260)], 15),   # cục bột
    lambda d: d.oval(205, 170, 335, 290), lambda d: d.oval(188, 120, 244, 176, 11), lambda d: d.oval(296, 120, 352, 176, 11), lambda d: d.dot(248, 218, 8), lambda d: d.dot(292, 218, 8), lambda d: d.dot(270, 240, 7), lambda d: d.oval(259, 252, 281, 272, 8),
    lambda d: d.line([(200, 236), (160, 226)], 7), lambda d: d.line([(200, 250), (160, 256)], 7), lambda d: d.line([(340, 236), (380, 226)], 7), lambda d: d.line([(340, 250), (380, 256)], 7), lambda d: d.arc(330, 250, 440, 330, 200, 330, 9),
    lambda d: d.arc(400, 150, 440, 190, 90, 330, 9), lambda d: d.arc(420, 200, 470, 250, 120, 360, 9), lambda d: d.arc(110, 170, 150, 210, 200, 440, 9)],
     ve_chu='Chuột thổi phù phù?', chu_at=(320, 356),
     ro=[shot('bigbot', 223, 146, 196), shot('vienduong', 88, 284, 46), text('ăn đường', 88, 322, 19, '#2f7ca0'), arrow(126, 284, 176, 284, '#e0794f', 6), fn(lambda d: [d.oval(203, 264, 243, 304, '#8fd2f0', '#4aa4dc', 3), d.oval(212, 271, 222, 281, '#ffffff', None)]), text('nhả khí', 223, 322, 19, '#2f7ca0'), arrow(268, 284, 318, 284, '#e0794f', 6), shot('banhcat', 350, 284, 52), text('bột phồng', 350, 322, 18, '#d0603c')],
     label='Nấm men ăn đường, nhả khí, bột phồng', notes=['Nấm men còn sống', 'Ấm vừa thì thích', 'Lạnh thì ngủ khò', 'Nhớ chờ đủ giờ', 'Không nếm bột sống'])
