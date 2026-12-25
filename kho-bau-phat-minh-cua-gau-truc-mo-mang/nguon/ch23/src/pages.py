import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def tuyet(d):   # cut-open carton with a tiny snowman blowing inside
    d.rect(96, 92, 226, 326, '#fffaf0'); d.rect(108, 122, 214, 314, '#bfe0f2'); d.rect(182, 74, 212, 94, '#e8705c'); d.oval(130,226,192,288, '#ffffff'); d.oval(138,180,184,228, '#ffffff'); d.oval(150,196,156,203, '#3a2a2e', None); d.oval(166,196,172,203, '#3a2a2e', None); d.poly([(161,206),(161,212),(178,210)], '#f0904c', None); d.rect(144,162,178,182, '#4a7f98'); d.line([(138,182),(184,182)], '#4a7f98', 5)
    for y in (206, 220, 234): d.line([(194,y),(208,y-3)], '#5aa0c8', 3)
    for x, y in ((120,140),(200,150),(122,296),(202,290),(160,144)): d.line([(x-5,y),(x+5,y)], '#ffffff', 2.5); d.line([(x,y-5),(x,y+5)], '#ffffff', 2.5)
def mui(d):
    for x in (148, 222): d.line([(x-10,150),(x+6,150)], '#5a9a8c', 5); d.poly([(x+4,141),(x+4,159),(x+15,150)], '#5a9a8c', None)
def nong(d): d.poly([(98,186),(78,152),(88,120),(98,136),(108,100),(126,140),(122,166)], '#f58a5c'); d.poly([(98,184),(90,160),(100,142),(110,162)], '#ffd45c', None)
def lanh(d):
    for a in range(3): t = math.radians(60*a); d.line([(186-26*math.cos(t),150-26*math.sin(t)),(186+26*math.cos(t),150+26*math.sin(t))], '#4a9cd0', 5)
make('23', 23, sai=[fn(tuyet), text('phù phù...', 254, 150, 19, '#5a8aa8', 8), text('z z z', 80, 70, 20, '#8a7aa8')], sai_note='Người tuyết ngồi trong hộp?',
     dung=[fn(nong), fn(lanh), fn(mui), shot('hopsua', 262, 146, 108), shot('lopnhua', 110, 272, 104, rot=6), shot('lopnhom', 172, 276, 104), shot('lopgiay', 236, 272, 104, rot=-6)], label='Nóng vài giây, vỏ nhiều lớp',
     notes=['Năm 1944: hộp giấy bốn góc', 'Sau đó: sữa thật nóng,', 'chỉ vài giây rồi làm nguội', 'Mở nắp rồi: cất tủ lạnh', 'Uống xong: gấp vỏ, tái chế'])
