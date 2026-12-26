import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
make('28', ve=[lambda d: d.line([(150, 120), (154, 300), (178, 336), (462, 336), (486, 300), (490, 120)], 14), lambda d: d.line([(128, 120), (512, 120)], 12), lambda d: d.line([(150, 170), (112, 170), (112, 212), (152, 212)], 11), lambda d: d.line([(490, 170), (528, 170), (528, 212), (488, 212)], 11),
     lambda d: d.oval(214, 236, 352, 316, 13), lambda d: d.line([(350, 276), (398, 238), (394, 314), (350, 276)], 12), lambda d: d.dot(246, 266, 8), lambda d: d.arc(222, 268, 262, 300, 10, 120, 8), lambda d: d.arc(286, 250, 326, 302, -70, 70, 8),
     lambda d: d.oval(192, 212, 212, 232, 8), lambda d: d.oval(200, 176, 228, 204, 8), lambda d: d.oval(214, 136, 246, 168, 8), lambda d: d.oval(262, 180, 282, 200, 8)],
     ve_chu='Cá thổi bong bóng?', ro=[shot('g_noi', 222, 206, 196), text('đáy nồi nóng nhất', 222, 322, 20, '#d0603c'), shot('g_bac', 92, 84, 34), text('nhỏ: không khí', 176, 84, 18, '#3c6c94'), shot('g_hoi', 262, 84, 40), text('to: hơi nước', 336, 84, 18, '#d0603c')],
     label='Bọt nhỏ: không khí. Bọt to: hơi nước', notes=['Đáy sát lửa', 'Nước hóa hơi', 'Vỡ: lục bục!', 'Núi cao sủi sớm', 'Bé đứng xa bếp'])
