import sys, math; sys.path.insert(0, '/home/user/book/tools')
from glass import *
C = lambda x, y, r, c, e='#ffffff': fn(lambda d: d.oval(x-r, y-r, x+r, y+r, c, e, 3))
make('23', ve=[lambda d: d.arc(110, 60, 530, 460, 188, 352), lambda d: d.arc(150, 98, 490, 440, 190, 350), lambda d: d.arc(190, 136, 450, 420, 192, 348),   # cầu vồng ba dải
     lambda d: d.dot(292, 178, 8), lambda d: d.dot(348, 178, 8), lambda d: d.arc(296, 180, 344, 222, 15, 165, 9),   # mặt cười
     lambda d: d.arc(120, 170, 520, 345, 5, 175), lambda d: d.line([(112, 262), (528, 262)]), lambda d: d.line([(180, 334), (170, 352)], 10), lambda d: d.line([(460, 334), (470, 352)], 10),   # chậu tắm
     lambda d: d.oval(196, 226, 232, 262, 8), lambda d: d.oval(238, 214, 280, 256, 8), lambda d: d.oval(388, 220, 426, 258, 8)],
     ve_chu='Cầu vồng đi tắm?', ro=[fn(lambda d: [d.rect(56, 92, 214, 300, '#bfeafb', '#3c80a6', 4, 12), d.rect(236, 92, 394, 300, '#ffe9a0', '#e08a3c', 4, 12)]),
        shot('hacam', 100, 160, 92), shot('habiec', 170, 236, 92), shot('hagac', 268, 158, 88), shot('hanghe', 320, 244, 74), shot('hadua', 366, 162, 84),
        text('NƯỚC', 135, 66, 25, '#2f7ca0'), text('DẦU', 315, 66, 25, '#c86a1c'), text('cẩm, đậu biếc', 135, 322, 20, INK), text('gấc, nghệ, lá dứa', 315, 322, 20, INK)],
     label='Màu thích nước, màu thích dầu', notes=['Giã lá thật nhỏ', 'Gấc bóp với dầu', 'Vụn nghệ lơ lửng', 'bám vào hạt gạo', 'Hoa lạ: hỏi đã!'])
