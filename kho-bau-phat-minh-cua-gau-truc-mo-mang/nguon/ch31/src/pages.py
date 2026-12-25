import importlib.util as u, math
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def chan(d):   # chicken tracks walking over a sheet
    d.rect(66,196,280,340,'#fffaf0','#b89878',3,8)
    for x, y, a in ((94,312,-20),(126,286,-6),(158,314,-14),(190,284,0),(222,308,-10),(252,276,6),(110,246,-12),(146,232,0),(226,234,8)):
        c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a)); q = lambda u, v: (x+u*c-v*s_, y+u*s_+v*c)
        for t in (-34, 0, 34): b = math.radians(t); d.line([q(0,8), q(math.sin(b)*16, 8-math.cos(b)*18)], '#8a5a48', 3.4)
        d.line([q(0,8), q(0,14)], '#8a5a48', 3.4)
def hoi(d): d.arc(232,72,262,102,150,400,'#d8604c',4); d.line([(247,102),(247,112)],'#d8604c',4); d.oval(244,118,250,124,'#d8604c',None)
def mui(d): d.line([(172,150),(172,186)], '#e8705c', 5); d.poly([(160,182),(184,182),(172,200)], '#e8705c', None)
make('31', 31, sai=[fn(chan), shot('ga', 160, 142, 134), fn(hoi)], sai_note='Gà đi qua, thế là có chữ?',
     dung=[shot('vien', 92, 92, 50), shot('vien', 134, 92, 50), shot('trung', 178, 96, 42), shot('caudat', 246, 96, 78), fn(mui), shot('tamdat', 172, 288, 132)], label='Ấn đất sét để ghi sổ kho',
     notes=['Trước tiên: viên đất đếm', 'Uruk: ghi sổ thóc, sổ dầu', 'Ấn nét nêm vào đất ướt', 'Ít nhất 4 nơi nghĩ ra chữ', 'Đầu bò hóa thành chữ A'])
