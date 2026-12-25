import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def tia(d):   # one single try and it shines
    for k in range(14): a = k*math.pi/7; d.line([(196+78*math.cos(a), 168+78*math.sin(a)), (196+(104 if k % 2 else 96)*math.cos(a), 168+(104 if k % 2 else 96)*math.sin(a))], '#f2a83c', 6)
    d.oval(136, 108, 256, 228, '#fff0b0', None); d.rect(66, 66, 120, 116, '#fff8e4', r=8)
def day(d):
    d.oval(116, 116, 228, 228, '#fff0b0c0', None)
make('14', 14, sai=[fn(tia), shot('bongthu', 196, 192, 178), text('1', 93, 90, 34, '#c85a44'), text('lần!', 96, 134, 20, '#c85a44', -6), shot('edison', 92, 262, 158)], sai_note='Thử một lần là sáng ngay?',
     dung=[fn(day), shot('bongthu', 172, 186, 186), shot('daycau', 92, 122, 56, rot=-10), shot('xodua', 256, 116, 40, rot=14), shot('giay', 94, 214, 44, rot=8), shot('tre', 256, 232, 118, rot=12)], label='Thử nhiều sợi mới sáng lâu',
     notes=['Tháng 10 năm 1879', 'Sợi chỉ bông nung thành than', 'Sáng hơn 13 giờ liền!', 'Cả nhóm cùng thử tiếp', 'Ra khỏi phòng: tắt đèn nhé'])
