import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u, math
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def lab(d):   # phòng thí nghiệm bí mật: bình, đèn, ổ khóa
    d.rect(66, 262, 280, 280, '#c8a078'); d.line([(84, 280), (84, 334)], INK, 5); d.line([(262, 280), (262, 334)], INK, 5)
    d.poly([(88, 262), (108, 206), (108, 180), (124, 180), (124, 206), (144, 262)], '#e6f4f8'); d.poly([(94, 246), (103, 222), (129, 222), (138, 246), (143, 260), (89, 260)], '#a4dca0', None); [d.oval(110+dx, y, 120+dx, y+10, '#d8f4d0') for dx, y in ((0, 160), (8, 142), (-6, 126))]
    d.rect(218, 214, 270, 262, '#8cc0d8'); d.oval(230, 224, 258, 252, '#fff2c0')
def bs(d):   # bác sĩ mổ: mũ, khẩu trang
    d.oval(146, 92, 226, 176, '#f8dcc4'); d.poly([(144, 122), (150, 84), (222, 84), (228, 122)], '#7cc4b8'); d.poly([(150, 138), (222, 138), (210, 172), (162, 172)], '#bfe6de'); d.oval(166, 122, 176, 132, '#4a4458'); d.oval(196, 122, 206, 132, '#4a4458'); d.poly([(136, 262), (150, 186), (222, 186), (236, 262)], '#7cc4b8')
make('17', 17, sai=[fn(bs), fn(lab), text('Bí mật!', 238, 74, 25, '#c85a44', 10)], sai_note='Do bác sĩ phẫu thuật chế ra',
     dung=[shot('josephine', 120, 190, 210), shot('dickson', 226, 184, 214), shot('hopcuon', 100, 312, 76), shot('gac', 172, 324, 34), shot('keo', 244, 320, 46, rot=-10)], label='Dải băng làm vì thương nhau',
     notes=['Năm 1920, chú Dickson', 'mua bông cho một hãng', 'Dán gạc sẵn lên dải băng', 'để cô Josephine tự dán', 'chỉ bằng một tay!'])
