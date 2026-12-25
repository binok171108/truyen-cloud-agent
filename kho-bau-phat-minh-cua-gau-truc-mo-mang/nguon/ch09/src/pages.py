import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def mat(d):   # mặt nhắm mắt + bàn tay
    d.oval(112, 74, 232, 184, '#fffdf6'); d.oval(98, 62, 136, 98, '#4a4458'); d.oval(208, 62, 246, 98, '#4a4458'); d.oval(128, 112, 160, 146, '#6a6478', None); d.oval(184, 112, 216, 146, '#6a6478', None); d.arc(132, 116, 156, 138, 10, 170, '#ffffff', 4); d.arc(188, 116, 212, 138, 10, 170, '#ffffff', 4); d.oval(162, 140, 182, 154, '#4a4458')
def hoi(d): [d.line([(150+k*22, 222), (150+k*22, 244)], '#c85a44', 3) for k in range(3)]
make('09', 9, sai=[fn(mat), fn(hoi), shot('sachphang', 172, 288, 96), text('?', 264, 110, 56, '#c85a44', 12), text('?', 78, 150, 40, '#c85a44', -12)], sai_note='Sờ giấy phẳng là đọc được',
     dung=[shot('bangchu', 174, 138, 150), shot('louis', 100, 274, 132), shot('bangviet', 216, 296, 84)], label='Sáu chấm nổi, đọc bằng tay',
     notes=['Năm 1824, ở Paris', 'Louis Braille, mười lăm tuổi', 'Rút mười hai chấm còn sáu', 'Chấm nổi vừa đầu ngón tay,', 'sờ là đọc được ngay!'])
