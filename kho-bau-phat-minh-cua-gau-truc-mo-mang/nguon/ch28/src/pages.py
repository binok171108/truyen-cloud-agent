import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def chan(d):   # a patchwork blanket thrown over the piano
    d.poly([(84,206),(104,146),(150,120),(214,122),(252,150),(268,214),(258,262),(236,250),(214,268),(190,252),(166,270),(142,254),(118,268),(98,250)], '#b8a0e0', '#6a5a94', 3)
    for x, y, c in ((112,160,'#f2a0b4'),(150,138,'#ffe08a'),(190,140,'#a8d8b8'),(226,160,'#f2a0b4'),(120,204,'#a8d8b8'),(162,184,'#f2a0b4'),(204,186,'#ffe08a'),(236,208,'#a8d8b8'),(166,226,'#ffe08a')): d.rect(x-16,y-14,x+16,y+14,c,'#6a5a94',1.5,4)
def to(d): [d.line([(a,b),(c,e)],'#c85a44',4) for a,b,c,e in ((80,110,62,92),(264,110,282,92),(172,92,172,70))]
def nho(d): d.line([(66,300),(118,300)],'#8a9cc0',2); d.poly([(92,318),(256,318),(256,300)],'#f2a05c','#a8643c',2)
make('28', 28, sai=[shot('danbua', 172, 232, 190), fn(chan), fn(to), text('To như nhau!', 172, 330, 22, '#c85a44', -3)], sai_note='Trùm chăn cho đàn nhỏ tiếng?',
     dung=[shot('danbua', 128, 134, 150), shot('bua', 246, 120, 88), fn(nho), shot('notnhac', 84, 262, 34), shot('notnhac', 138, 252, 58), shot('notnhac', 222, 240, 96)], label='Búa gõ dây: khẽ rồi vang',
     notes=['Khoảng năm 1700, nước Ý', 'Bác Cristofori làm đàn', 'Búa giấy bọc da gõ dây', 'Bấm nhẹ: êm (piano)', 'Bấm mạnh: vang (forte)'])
