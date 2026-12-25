import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def den(cols, cx=172, y0=84, r=34):
    def f(d):
        d.rect(cx-52, y0-14, cx+52, y0+3*(2*r+8)+4, '#5a7ca0', r=16); d.rect(cx-9, y0+3*(2*r+8)+4, cx+9, 338, '#5a7ca0', r=4)
        for k, c in enumerate(cols): y = y0+k*(2*r+8); d.oval(cx-r, y-4, cx+r, y+2*r-4, c); d.oval(cx-r*.5, y+6, cx-r*.05, y+6+r*.38, '#ffffffa0', None)
    return f
def sao_(d):
    for x, y, c in ((78,98,'#b898e8'), (264,110,'#ffb4d0'), (86,236,'#ffb4d0'), (262,250,'#b898e8'), (74,168,'#ffd878'), (270,180,'#ffd878')):
        import math; d.poly([(x+(15 if i % 2 == 0 else 6)*math.sin(i*math.pi/5), y-(15 if i % 2 == 0 else 6)*math.cos(i*math.pi/5)) for i in range(10)], c, None)
make('16', 16, sai=[fn(sao_), fn(den(('#8a68c8','#e87aa8','#b898e8')))], sai_note='Đèn tím hồng cho đẹp?',
     dung=[fn(den(('#e8483c','#ffb528','#3cb878'), 116)), shot('cotmorgan', 238, 214, 226)], label='Một nhịp chờ cho an toàn',
     notes=['Năm 1920: chú Potts', 'thêm chiếc đèn vàng', 'Năm 1923: chú Morgan,', 'cánh tay giơ, mọi phía dừng', 'Vàng: chuẩn bị dừng nhé!'])
