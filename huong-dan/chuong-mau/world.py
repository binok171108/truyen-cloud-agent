# Mẫu dựng cảnh bằng kho chung (không thuộc truyện nào). Chép CÁCH VIẾT, đừng chép cảnh: máy so hình dáng với file này luôn.
# Ba khu, ba mặt bằng khác nhau, mỗi khu một vật chủ đạo nhìn bóng cũng nhận ra, đặt bằng hình khối chứ không bằng màu:
#   a · xưởng gốm mở mặt trước, lò nung tròn (x -12) · b · bến nước, cầu ván, thuyền đánh cá (x 0) · c · đồi trống một cối xay gió khổng lồ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kho import *
W = World('/home/user/book/chNN', zones=dict(a=-12, b=0, c=12), theme='meadow', seed=117, path='dirt')      # seed: số riêng cho từng chương
mo(W)                                                                                                       # bắt buộc
GACH, KEM, LAM = '#e0886c', '#fff2dc', '#5a9cb4'

# ═════ a · xưởng gốm: nhà lệch trái, lò nung lệch phải, lối vào giữa
W.zone('a')
W.room(-1.5, -3.6, w=4.4, d=2.6, h=2.5, wall=('plaster', '#ffe6c4'), roof=('curvedtile', GACH))             # phòng mở mặt trước: z là mép trước, tường sau ở z - d
W.table(-2.3, -4.6, w=1.3, d=.6, h=.55); W.shelf(-.4, -5.95, w=1.5, h=1.6, fill='jars'); W.wallshelf(-2.6, 1.45, -6.1, w=1.1); W.hanglamp(-1.5, 2.3, -4.6)
LX, LZ = 2.6, -3.5                                                                                          # vật chủ đạo: lò nung, món riêng của chương nên tự nặn
W.clay([([ell((0, .75, 0), 1.15, 1.15, 1.05), cyl((.25, 1.5, 0), (.25, 2.6, 0), .28, .22)], lambda P, n: mix('#c8745c', '#f4b894', ss(n[:, 1] * .7 + n[:, 2] * .5, -.5, .8)))], (LX, 0, LZ), voxel=.05, tris=2400)
W.add([ell((LX, .5, LZ + .98), .42, .46, .14)], '#5c3c44'); W.add([ell((LX, .42, LZ + 1.06), .28, .26, .08)], '#ffb04c'); W.block(LX, LZ, 1.1)
W.mark('lonung', LX, .5, LZ + 1.1)
W.mark('gia', -4.3, 0, -.9)                                                                                 # truyện mới: chỗ đặt bảng đoán sai (hai ảnh kính do src/pages.py vẽ). Truyện cũ bỏ dòng này
W.sign('Xưởng Gốm', (-1.5, 2.36, -3.5), 1.7, .36, bg=LAM)
dat(W, 'dongcui', 4.3, -2.7); dat(W, 'chumsanh', .95, -2.5, 1.2); dat(W, 'chumsanh', 1.35, -2.1, .8); dat(W, 'ghecon', -2.3, -4.0)
dat(W, 'caytron', -5.0, -4.6, 1.1); dat(W, 'chauhoa', -3.9, -3.2); dat(W, 'khomhoa', 3.6, 1.5, mau='#ffc840'); dat(W, 'bui', 5.0, -1.2, fl='#f29eb6'); W.paving(-3.7, .7, -3.4, -.9, 'paving', '#f4dcc4')

# ═════ b · bến nước: nước chiếm nửa sau, cầu ván đâm ra, không có nhà nào
W.zone('b')
W.water(-4.6, 4.8, -9.5, -2.6, y=-.18); W.pier(-.6, .6, -6.4, -1.7)
dat(W, 'thuyenca', 2.6, -6.0, 1.2)
W.mark('thuyenca', 2.6, .6, -5.6)
for x, z, s in ((-3.6, -3.1, 1.0), (-2.9, -2.9, .8), (3.9, -2.8, 1.1)): dat(W, 'lau', x, z, s)
dat(W, 'sen', -2.2, -4.2, 1.1, y=-.14); dat(W, 'sen', -1.6, -5.0, .8, y=-.14); dat(W, 'lieu', -4.7, -2.4, 1.0); dat(W, 'dongda', 4.6, -1.9); dat(W, 'thungtron', 1.3, -1.9); dat(W, 'thunggo', 1.9, -1.8); dat(W, 'khomhoa', -3.2, 1.4, mau='#f29eb6')

# ═════ c · đồi gió: trống trải, một vật thật cao, hàng rào chéo dẫn mắt
W.zone('c')
dat(W, 'coixaygio', 1.2, -6.4, 1.15); W.mark('coixay', 1.2, 2.4, -5.4)
W.fence(-4.4, -3.6, -1.2, -2.0, 'picket'); dat(W, 'lua', 3.9, -3.0, 1.0, dai=2.2, sau=1.2); dat(W, 'oaihuong', -3.1, -1.6, dai=1.8); dat(W, 'caytao', -4.6, -5.2, 1.0); dat(W, 'giomay', -2.2, -1.2); dat(W, 'ghedai', 3.4, -1.3); dat(W, 'da', 5.0, -1.6); dat(W, 'khomhoa', 2.6, 1.5)

# ═════ nền xa, bắt buộc ở cuối
W.zone('all', 0); rung(W, ('caytron', 'bachduong'), .9); W.mountains('soft'); W.finish(bake='nobake' not in sys.argv)
