import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
# hình đoán sai: quả ớt có đốm lửa bên trong, khói bốc ở cuống
OT = [(196, 118), (250, 96), (330, 104), (404, 146), (452, 214), (478, 292), (420, 262), (350, 250), (270, 252), (208, 222), (180, 168), (196, 118)]
def muot(p, k=6):   # đường cong trơn đi qua các điểm
    q = []; n = len(p)-1
    for i in range(n):
        a, b, c, d = p[(i-1) % n], p[i], p[i+1], p[(i+2) % n]
        for j in range(k): t = j/k; q.append(tuple(.5*(2*b[m]+(c[m]-a[m])*t+(2*a[m]-5*b[m]+4*c[m]-d[m])*t*t+(3*b[m]-a[m]-3*c[m]+d[m])*t**3) for m in (0, 1)))
    return q+[p[-1]]
FL = [(300, 232), (262, 214), (262, 176), (284, 160), (290, 180), (304, 128), (334, 168), (342, 206), (326, 230), (300, 232)]
make('35', ve=[lambda d: d.line(muot(OT), 13), lambda d: d.line(muot(FL), 11), lambda d: d.line([(188, 150), (150, 120), (128, 124)], 13), lambda d: d.dot(292, 200, 5), lambda d: d.dot(314, 200, 5), lambda d: d.line([(292, 214), (303, 220), (314, 214)], 7),
     lambda d: d.line(muot([(96, 96), (84, 78), (102, 62), (92, 42), (96, 96)][:4]), 9), lambda d: d.line(muot([(134, 92), (122, 74), (140, 58), (130, 38), (134, 92)][:4]), 9)],
     ve_chu='Ớt có lửa thật?', ro=[shot('lua', 88, 130, 84), shot('chuongdon', 216, 134, 104), shot('hatcay', 340, 132, 52), arrow(118, 162, 148, 162), arrow(316, 162, 284, 162, '#e8503c'),
     text('NÓNG THẬT', 108, 68, 20, '#d0503c'), text('CHẤT CAY', 338, 68, 20, '#d0503c'), text('reo đúng', 96, 204, 19, INK), text('reo nhầm', 340, 204, 19, INK), shot('giotsua', 128, 282, 100), text('sữa gỡ hạt cay', 296, 268, 21, '#2f7ca0'), text('chuông im dần', 296, 298, 19, INK)],
     label='Chất cay bấm nhầm chuông báo nóng', notes=['Cay không phải vị', 'Miệng không bỏng', 'nhưng rát thật', 'Nhấp sữa, nước', 'Không thi ăn cay!'])
