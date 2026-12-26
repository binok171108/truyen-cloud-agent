import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
make('12', ve=[lambda d: d.line([(210, 310), (196, 230), (190, 190), (196, 158), (226, 142), (262, 150), (298, 150), (334, 142), (364, 158), (370, 190), (364, 230), (350, 310), (210, 310)]),   # lát bánh
     lambda d: d.oval(216, 186, 272, 226), lambda d: d.oval(288, 186, 344, 226), lambda d: d.line([(272, 200), (288, 200)], 9), lambda d: d.line([(228, 200), (258, 214)], 9), lambda d: d.line([(300, 200), (330, 214)], 9), lambda d: d.arc(250, 236, 310, 276, 15, 165, 10),   # kính râm, miệng cười
     lambda d: d.oval(462, 72, 526, 136), *[(lambda a: lambda d: d.line([(494+46*math.cos(a), 104+46*math.sin(a)), (494+70*math.cos(a), 104+70*math.sin(a))], 10))(k*math.pi/4) for k in range(8)],
     lambda d: d.line([(436, 170), (410, 196)], 9), lambda d: d.line([(470, 190), (450, 224)], 9)],
     ve_chu='Bánh rám nắng?', ro=[text('ĐƯỜNG', 100, 64, 21, '#d8588c'), text('ĐẠM', 212, 64, 21, '#2f7ca0'), shot('duong', 102, 138, 106), text('+', 156, 138, 40, INK), shot('dam', 210, 138, 106), arrow(156, 206, 156, 244, '#e0604c', 9), text('nóng và khô', 156, 270, 22, '#d0503c'), text('nước bay đi trước', 156, 300, 17, INK), arrow(230, 254, 262, 230, '#e0604c', 9), shot('latnau', 330, 190, 138), text('nâu và thơm', 332, 306, 21, '#a85c24')],
     label='Khô và nóng: Đường gặp Đạm thành nâu', notes=['Để ngoài: trắng', 'Hấp: vẫn trắng', 'Vàng nâu: dừng!', 'Đen: bỏ đi', 'Chờ nguội nhé'])
