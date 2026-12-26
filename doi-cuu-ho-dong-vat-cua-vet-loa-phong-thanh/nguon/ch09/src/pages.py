import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
import math as m
def sao(d, cx, cy, R, w=9, cut=None):
    q = []
    for k in range(10): a = -m.pi/2+m.pi*k/5; r = R if k % 2 == 0 else R*.42; r = r*(.50 if cut == k else 1); q.append((cx+r*m.cos(a), cy+r*m.sin(a)))
    d.line(q+[q[0]], w); return q
def ve(d):   # ngôi sao mẻ cánh nằm khóc bên lọ keo dán
    d.mau('#8fd0ff'); sao(d, 210, 262, 112, 9, cut=2); d.mau('#ffe08a'); d.line([(290, 196), (318, 178)], 6); d.line([(300, 222), (334, 218)], 6); d.line([(276, 178), (290, 150)], 6)
    d.mau('#ffffff'); d.line([(420, 240), (420, 350), (510, 350), (510, 240), (420, 240)], 9); d.line([(440, 240), (450, 196), (480, 196), (490, 240)], 9); d.text('KEO', 465, 296, 34); d.mau('#ff9a88'); d.line([(465, 196), (465, 160)], 11); d.mau('#8fe8b0'); d.text('dán gấp!', 465, 380, 28); d.mau('#ffb05c'); d.line([(400, 270), (350, 240)], 6); d.line([(352, 258), (348, 238), (370, 236)], 6)
make('09', 'SAO BIỂN HỎNG RỒI!', [ve], [shot('saoxanh', 206, 226, 196), arrow(322, 142, 300, 168, '#ff8a3c', 8), text('cánh mới', 322, 120, 20, '#c8701c')], 'Mất cánh thì mọc lại từ từ', ['Khép tròn', 'Nhú mầm', 'Cánh tí hon', 'Nhiều tháng...', 'có khi hơn một năm'])
