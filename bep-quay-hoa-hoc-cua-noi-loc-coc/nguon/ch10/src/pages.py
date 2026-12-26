import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
AO, BO = ('#ff7f9c', '#a184ec', '#ff9a4c'), '#ffce48'
def giot(d, x, y, r, ao=None):
    if ao: d.oval(x-r-5, y-r-5, x+r+5, y+r+5, ao, None)
    d.oval(x-r, y-r, x+r, y+r, BO, '#d89020', 2)
def o1(d):
    d.oval(56, 88, 164, 238, '#cdeefa', '#6cbcd8', 3)
    for x, y, c in ((92, 126, 0), (130, 142, 1), (88, 178, 2), (128, 194, 0)): giot(d, x, y, 14, AO[c])
def o2(d):
    d.oval(170, 88, 278, 238, '#cdeefa', '#6cbcd8', 3); d.oval(203, 142, 245, 184, '#ffffff', '#8cc8e0', 3)
    for k in range(6): a = k*math.pi/3; giot(d, 224+36*math.cos(a), 163+36*math.sin(a), 13, AO[k % 3])
make('10', ve=[lambda d: d.line([(196, 118), (188, 330), (412, 330), (404, 118)]), lambda d: d.line([(186, 82), (414, 82), (414, 116), (186, 116), (186, 82)]), lambda d: d.oval(238, 168, 362, 286), lambda d: d.oval(258, 232, 342, 286, 10), lambda d: d.dot(276, 205, 8), lambda d: d.dot(324, 205, 8), lambda d: d.dot(284, 260, 6), lambda d: d.dot(316, 260, 6), lambda d: d.arc(238, 128, 272, 182, 90, 250, 10), lambda d: d.arc(328, 128, 362, 182, -70, 90, 10), lambda d: d.oval(206, 186, 240, 212, 9), lambda d: d.oval(360, 186, 394, 212, 9), lambda d: d.line([(300, 290), (300, 304)], 9), lambda d: d.oval(288, 302, 312, 322, 8), lambda d: d.arc(120, 150, 180, 290, 110, 250), lambda d: d.arc(420, 150, 480, 290, -70, 70)],
     ve_chu='Bò tí hon?', ro=[fn(o1), fn(o2), shot('cucbo', 342, 164, 92), arrow(158, 262, 182, 262), arrow(272, 262, 296, 262), text('KEM TƯƠI', 110, 66, 19, '#2f7ca0'), text('KEM BÔNG', 224, 66, 19, '#2f7ca0'), text('BƠ', 338, 66, 24, '#d0603c'), text('mặc áo mỏng', 102, 290, 17, INK), text('bám bóng khí', 224, 290, 17, INK), text('rách áo, dính!', 342, 290, 17, INK)],
     label='Lắc mạnh, giọt béo dính nhau thành bơ', notes=['Kem tươi, mát vừa', 'Vặn nắp thật kín', 'Lắc tới khi bộp!', 'Gạn nước sữa bơ', 'Cất vào tủ lạnh'])
