import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def ta(d):   # a heavy lead weight
    d.arc(138,136,206,204,180,360,INK,9); d.poly([(112,186),(232,186),(262,322),(82,322)], '#8c98b4'); d.poly([(122,196),(150,196),(130,312),(98,312)], '#b4c0d6', None); [d.line([(60+k*6,336),(80+k*46,336)], INK, 3) for k in range(1,5)]
make('06', 6, sai=[fn(ta), text('CHÌ', 176, 262, 40, '#fffaf0'), shot('butchi', 172, 104, 66, rot=22), text('Nặng!', 250, 158, 24, '#c85a44', 12)], sai_note='Ruột bút chì là kim loại chì',
     dung=[shot('conte', 112, 168, 214), shot('thanchi', 226, 112, 84), shot('todat', 226, 206, 72), shot('butmoi', 200, 296, 84, rot=6), text('+', 226, 160, 34, '#8a5a3c')], label='Than chì trộn với đất sét',
     notes=['Khoảng 1565: mỏ ở nước Anh', 'Tưởng là chì nên gọi nhầm', 'Năm 1795: chú Conté trộn', 'đất sét vào rồi nung lên', 'Đừng ngậm đầu bút nhé!'])
