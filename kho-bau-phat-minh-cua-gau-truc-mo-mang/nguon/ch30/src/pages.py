import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def phun(d):   # a breath of fire out of a chilli-eater's mouth
    m = lambda P: [(x-26, y-37) for x, y in P]
    d.poly(m([(150,226),(196,196),(214,206),(244,176),(246,200),(288,190),(262,216),(292,232),(256,238),(272,268),(232,250),(212,264),(200,246)]), '#f2703c', '#b8483c', 3)
    d.poly(m([(158,226),(200,210),(216,218),(238,204),(238,218),(256,220),(236,230),(238,242),(214,238),(200,238)]), '#ffd45c', None)
def loe(d): [d.line([(a,b),(c,e)], '#e8a83c', 4) for a,b,c,e in ((226,118,238,102),(254,136,272,126),(200,112,202,94))]
def set_(d):   # lightning over dry grass
    d.oval(62,58,142,98,'#b8c4dc','#7a88a8',3); d.oval(98,50,176,98,'#c8d2e6','#7a88a8',3); d.rect(84,76,160,98,'#c0cbe2',None,0,8)
    d.poly([(118,98),(98,140),(114,140),(102,178),(138,130),(120,130),(134,98)], '#ffd45c', '#d8923c', 2.5)
    for x, h in ((74,26),(92,34),(110,30),(128,24)): d.poly([(x-9,206),(x-4,206-h*.5),(x+2,206-h),(x+9,206)], '#f2904c', '#c85a3c', 2)
def mui(d): d.line([(150,192),(176,214),(188,226)], '#e8705c', 4); d.poly([(196,236),(178,230),(192,218)], '#e8705c', None)
make('30', 30, sai=[shot('chudeo', 112, 226, 210), fn(phun), shot('ot', 238, 312, 74, rot=62), fn(loe)], sai_note='Ăn ớt, phát minh ra lửa?',
     dung=[fn(set_), fn(mui), shot('bep', 216, 304, 74), shot('lua', 216, 262, 78), shot('bagiu', 104, 284, 126)], label='Nhặt lửa về, giữ cho khéo',
     notes=['Lửa có sẵn quanh ta', 'Lúc đầu: học giữ lửa', 'Rất lâu sau: tạo ra lửa', 'Chưa rõ ai làm đầu tiên', 'Lửa cần người lớn trông'])
