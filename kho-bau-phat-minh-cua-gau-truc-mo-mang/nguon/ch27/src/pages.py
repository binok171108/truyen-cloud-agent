import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def ham(d):   # tunnel mouth with a drum in it
    d.poly([(52,352),(52,150),(110,92),(180,78),(246,96),(296,150),(296,352)], '#8cb86c', None); d.oval(92,140,254,330,'#d8d4c8','#8a8494',3); d.rect(92,232,254,352,'#d8d4c8',None,0,2); d.oval(108,156,238,320,'#4a5684',None); d.rect(108,232,238,352,'#4a5684',None,0,2)
def trong(d):
    d.rect(140,240,206,300,'#e8604c','#8a3c34',3,6); d.oval(140,226,206,254,'#fff4dc','#8a3c34',3); [d.line([(140+k*13,252),(147+k*13,298)],'#ffd45c',2.5) for k in range(5)]
    d.line([(118,196),(158,236)],'#c89468',6); d.line([(230,196),(188,236)],'#c89468',6); d.oval(150,228,164,242,'#fff4dc','#8a6650',2); d.oval(182,228,196,242,'#fff4dc','#8a6650',2)
    [d.line([(a,b),(c,e)],'#c85a44',4) for a,b,c,e in ((92,120,76,100),(252,120,270,100),(172,96,172,74))]
def nuoc(d): d.poly([(52,190)]+[(52+k*12.2, 190+(3 if k%2 else -3)) for k in range(1,20)]+[(296,190),(296,214),(52,214)], '#8fd0ee', None)
make('27', 27, sai=[fn(ham), fn(trong), text('Bùm! Bùm!', 172, 62, 24, '#c85a44', -4)], sai_note='Ai đánh trống trong hầm?',
     dung=[fn(nuoc), shot('chim', 118, 124, 104, rot=-34, flip=False), shot('longcu', 246, 124, 96, rot=16), shot('tau500', 172, 282, 104)], label='Mũi tàu giống mỏ bói cá',
     notes=['Chú Nakatsu mê ngắm chim', 'Bói cá lao xuống thật êm', 'Năm 1997: tàu 500 chạy', 'Mũi dài chừng 15 mét', 'Qua hầm chỉ còn vù!'])
