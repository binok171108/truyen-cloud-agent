import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
import math
def nia(x, y, s=1.0, a=0, c='#f6c860', e='#c88a34'):   # bạn nĩa ba răng
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); q = lambda u, v: (x+(u*ca-v*sa)*s, y+(u*sa+v*ca)*s)
    def f(d):
        for w, col in ((7.5*s, e), (4.5*s, c)):
            for v in (-10, 0, 10): d.line([q(-6, v), q(22, v)], col, w); X, Y = q(22, v); d.oval(X-w/2, Y-w/2, X+w/2, Y+w/2, col, None)
            r = 9*s+w/2; X, Y = q(-11, 0); d.oval(X-r, Y-r-3*s, X+r, Y+r+3*s, col, None)
        for v in (-4, 4): X, Y = q(-11, v); d.oval(X-1.6*s, Y-1.6*s, X+1.6*s, Y+1.6*s, '#5a3a44', None)
    return fn(f)
T = [nia(88+44*(k % 3)+(6 if (k//3) % 2 else 0), 212+31*(k//3), 1.0) for k in range(9)]
C = [nia(x, y, .92, a) for x, y, a in ((268, 214, 18), (322, 224, -24), (366, 212, 40), (262, 262, -30), (318, 270, 12), (366, 262, -12), (288, 300, 8), (344, 302, -16))]
S = [lambda d: d.oval(150, 90, 350, 300, 14), lambda d: d.dot(212, 172, 9), lambda d: d.dot(288, 172, 9), lambda d: d.arc(222, 185, 278, 232, 20, 160, 10),   # thanh sô-cô-la mặt cười thẹn
     *[(lambda d, x=x, k=k: d.line([(x+k*12, 200), (x+6+k*12, 218)], 7)) for x in (176, 300) for k in range(3)]]
S[0] = lambda d: d.line([(160, 80), (340, 80), (346, 280), (154, 284), (160, 80)], 13)
S += [lambda d: d.line([(186, 288), (186, 324)], 13), lambda d: d.line([(250, 288), (250, 338)], 13), lambda d: d.line([(312, 288), (312, 318)], 13),
      lambda d: d.line([(400, 150), (430, 110), (470, 120), (474, 160), (430, 208), (392, 166), (400, 150)], 9) if False else None,
      lambda d: d.line([(160, 180), (120, 216), (146, 236)], 11), lambda d: d.line([(340, 180), (384, 216), (356, 236)], 11), lambda d: [d.line([(420, 110), (440, 90), (460, 110), (440, 140), (420, 110)], 8), d.line([(486, 190), (506, 170), (526, 190), (506, 220), (486, 190)], 8)]]
make('21', ve=S, ve_chu='Mắc cỡ nên chảy?', ro=[
    fn(lambda d: [d.rect(56, 184, 214, 318, '#d8eefa', '#7cb8dc', 3, 12), d.rect(232, 184, 392, 318, '#ffe6bc', '#f0a850', 3, 12)]), *T, *C,
    shot('thanh', 128, 118, 96), shot('thanhchay', 312, 122, 100), text('MÁT', 78, 60, 25, '#2f7ca0'), text('ẤM', 256, 60, 25, '#d0603c'), arrow(182, 118, 238, 118, '#e0794f', 6),
    text('xếp khít', 134, 332, 19, INK), text('trượt qua nhau', 312, 332, 19, INK)],
    label='Bơ ca cao gặp ấm thì chảy', notes=['Mát: cứng, giòn', 'Ấm gần bằng tay:', 'mềm rồi chảy', 'Cất nơi mát, khô', 'Chó không được ăn!'])
