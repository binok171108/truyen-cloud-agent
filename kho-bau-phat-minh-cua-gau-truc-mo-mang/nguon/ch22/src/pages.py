import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def casau(d):   # tiny crocodile whose teeth look like a zipper
    G = '#8fcf7c'; d.poly([(70,176),(190,150),(262,156),(286,172),(196,186),(70,196)], G); d.poly([(70,214),(196,204),(284,216),(258,238),(150,250),(70,240)], G); d.oval(176,122,214,160, G); d.oval(188,132,204,150, '#ffffff'); d.oval(194,138,202,147, '#3a2a2e'); d.oval(262,158,272,166, '#5a8a50', None)
    for k in range(9): x = 96+k*20; d.poly([(x-7,190-k*.6),(x+7,190-k*.6),(x,206-k*.4)], '#fffaf0', '#8a7a6a', 1.5); d.poly([(x+3,212-k*.4),(x+17,212-k*.4),(x+10,197-k*.4)], '#fffaf0', '#8a7a6a', 1.5)
    for k in range(5): d.poly([(80+k*22,176-k*5),(96+k*22,172-k*5),(88+k*22,160-k*5)], '#5fa85c')
def mui(d): d.line([(172,196),(172,222)], '#5a9a8c', 6); d.poly([(156,216),(188,216),(172,236)], '#5a9a8c', None)
make('22', 22, sai=[fn(casau), text('Phập!', 238, 98, 30, '#c85a44', 12), text('z z z', 96, 300, 20, '#8a7aa8')], sai_note='Răng cá sấu tí hon trên áo?',
     dung=[shot('ung1893', 112, 124, 132), shot('ungcaosu', 236, 124, 132), shot('bangrang', 172, 286, 100), fn(mui)], label='Con trượt ép răng cài vào nhau',
     notes=['Năm 1893: dãy móc cài ủng', 'Năm 1913: răng nhỏ, dày', 'Năm 1923: ủng cao su, zíp!', 'Kéo lên thì cài lại,', 'kéo xuống thì mở ra'])
