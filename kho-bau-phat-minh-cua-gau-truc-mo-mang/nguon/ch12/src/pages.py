import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def luoi(d):   # sleepy clouds and a big cross over the brush
    for x, y, r in ((90, 94, 16), (112, 84, 22), (138, 94, 17)): d.oval(x-r, y-r, x+r, y+r, '#e4dcec', None)
    d.line([(198, 92), (276, 170)], '#d86a58', 8); d.line([(276, 92), (198, 170)], '#d86a58', 8)
def mui(d):   # two little arrows: stick -> bristles -> nylon
    for y in (150, 246): d.line([(172, y), (172, y+22)], '#5a9a8c', 5); d.poly([(160, y+18), (184, y+18), (172, y+33)], '#5a9a8c', None)
make('12', 12, sai=[shot('hamrang', 168, 240, 190), shot('bcxanh', 237, 130, 116, rot=24), fn(luoi), text('z z z', 114, 90, 20, '#8a7aa8')], sai_note='Người xưa không đánh răng?',
     dung=[shot('que', 172, 110, 78, rot=-6), shot('banlong', 172, 206, 92), shot('bcxanh', 172, 306, 78, rot=-74), fn(mui)], label='Cành cây, lông lợn, ni lông',
     notes=['5000 năm trước: cành cây', '500 năm trước: lông lợn', 'Năm 1938: sợi ni lông', 'Chải răng ngày hai lần,', 'sáng và tối nhé!'])
