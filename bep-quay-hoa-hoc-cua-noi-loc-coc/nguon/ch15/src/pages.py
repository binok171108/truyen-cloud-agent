import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
make('15', ve=[lambda d: d.oval(170, 130, 400, 300), lambda d: d.line([(205, 165), (230, 178)], 8), lambda d: d.line([(330, 150), (356, 164)], 8), lambda d: d.dot(255, 205, 9), lambda d: d.dot(322, 205, 9), lambda d: d.arc(258, 205, 320, 258, 20, 160, 10),
     lambda d: d.arc(150, 88, 420, 300, 190, 350, 12), lambda d: d.oval(132, 180, 178, 248, 14), lambda d: d.oval(392, 180, 438, 248, 14), lambda d: d.line([(245, 300), (215, 345), (190, 340)]), lambda d: d.line([(325, 300), (350, 340), (378, 325)]),
     lambda d: d.dot(480, 150, 14), lambda d: d.line([(492, 150), (492, 85), (525, 100)], 9), lambda d: d.dot(80, 130, 13), lambda d: d.line([(91, 130), (91, 70), (120, 84)], 9)],
     ve_chu='Nho nghe nhạc?', ro=[shot('nhoto', 132, 195, 92), arrow(222, 262, 222, 130, '#2f7ca0', 8), shot('nhotron', 304, 198, 74), arrow(378, 130, 378, 262, '#d0603c', 8),
     text('BỌT BÁM', 138, 92, 24, '#2f7ca0'), text('BỌT VỠ', 310, 92, 24, '#d0603c'), text('nho nổi lên', 138, 292, 21, INK), text('nho chìm xuống', 310, 292, 21, INK)],
     label='Bọt là phao: bám thì lên, vỡ thì xuống', notes=['Vỏ nhăn dễ bám', 'Nho nặng hơn nước', 'Lên mặt: bọt vỡ', 'Chìm rồi lại nhảy', 'Chó không ăn nho!'])
