import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def cay(d):   # a tree with noodles hanging from its crown
    d.poly([(158,330),(190,330),(184,200),(164,200)], '#b08060'); 
    for x, y, r in ((116,150,44),(172,112,56),(230,152,44),(172,168,50)): d.oval(x-r, y-r*.8, x+r, y+r*.8, '#a8d880')
    d.oval(90,112,254,190, '#a8d880', None)
    for k, x in enumerate(range(86, 262, 19)):
        L = 74+18*(k%3); p = [(x+5*math.sin(t*2.2+k), 168+L*t/6) for t in range(7)]; d.line(p, '#b8883c', 7); d.line(p, '#ffe08a', 4)
def nuoc(d):
    for x in (150, 172, 194): d.line([(x,196),(x,214)], '#5aa0c8', 4)
make('24', 24, sai=[fn(cay), text('Hái mì thôi!', 172, 72, 24, '#c85a44', -4), text('z z z', 262, 320, 20, '#8a7aa8')], sai_note='Mì mọc trên cây, hái xuống?',
     dung=[shot('vot', 110, 112, 112), shot('vatmi', 240, 118, 84), shot('batmi', 172, 278, 132), fn(nuoc)], label='Chiên khô rồi gặp nước sôi',
     notes=['Chòi gỗ nhỏ, thử cả năm', 'Chiên: nước bay ra gần hết', 'Năm 1958: gói mì đầu tiên', 'Nước sôi vào: mì mềm lại', 'Nhớ thêm rau và trứng!'])
