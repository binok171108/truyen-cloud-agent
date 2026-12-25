import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def dua(d):   # đường đua và vạch đích
    d.poly([(52,300),(294,270),(294,346),(52,346)], '#b8c0d0', None); [d.line([(70+k*50,320-k*5),(96+k*50,317-k*5)], '#ffffff', 5) for k in range(5)]
    d.line([(262,96),(262,276)], INK, 4)
    for i in range(4):
        for j in range(3): d.rect(196+i*16, 98+j*16, 212+i*16, 114+j*16, '#4a4458' if (i+j) % 2 else '#fffaf0', None, 1, 0)
def gio(d): [d.line([(58, y), (58+w, y)], '#8fb0c8', 4) for y, w in ((196, 46), (216, 30), (236, 52))]
make('07', 7, sai=[fn(dua), fn(gio), shot('xedua', 184, 226, 104, rot=6), text('Vèo vèo!', 122, 120, 28, '#c85a44', 10)], sai_note='Bánh xe sinh ra để đua xe',
     dung=[shot('banxoay', 128, 172, 96), shot('batdep', 128, 104, 62), shot('banh1', 246, 118, 84), shot('xe', 180, 280, 128)], label='Vòng nặn gốm, vòng chở đồ',
     notes=['Hơn năm nghìn năm trước', 'Vòng nằm ngang: nặn gốm', 'Vòng dựng đứng: chở đồ', 'Ai có trước? Chưa biết,', 'người ta vẫn đang tìm!'])
