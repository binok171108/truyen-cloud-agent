import importlib.util as u, math
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def muc(d):   # bác bạch tuộc ngồi chép sách
    C, L = '#c890c8', '#8a5a94'
    for k, (x1, y1, bx, by) in enumerate(((66,250,60,190), (84,300,70,280), (128,318,112,300), (216,318,232,300), (262,300,274,280), (280,250,286,190))):
        p = [(172+(x1-172)*t+(bx-172-(x1-172)/2)*2*t*(1-t)*.8, 206+(y1-206)*t+(by-206-(y1-206)/2)*2*t*(1-t)*.8) for t in [i/14 for i in range(15)]]; d.line(p, L, 21); d.line(p, C, 15)
    d.oval(112,84,232,226, C, L, 3); d.oval(134,136,166,172, '#fffaf0', L, 2.5); d.oval(178,136,210,172, '#fffaf0', L, 2.5); d.oval(146,146,160,164, '#4a3c54', None); d.oval(186,146,200,164, '#4a3c54', None); d.arc(156,170,188,196, 20, 160, L, 3); d.oval(120,170,136,182, '#f2a8bc', None); d.oval(208,170,224,182, '#f2a8bc', None)
    d.poly([(128,98),(172,62),(216,98)], '#5a9cc0', '#3c6c8c'); d.rect(140,96,204,106,'#5a9cc0','#3c6c8c',2.5,3)
    for x, y in ((66,252), (88,304), (258,304), (280,252)): d.poly([(x-20,y+4),(x+18,y+4),(x+22,y+30),(x-24,y+30)], '#fffaf0', '#8a6a5c', 2); [d.line([(x-14,y+11+7*q),(x+12,y+11+7*q)], '#6a6484', 2) for q in range(3)]; d.line([(x+6,y+8),(x+20,y-20)], '#f2b84c', 5)
def nuoc(d): d.rect(60,206,284,214,'#c89468','#8a5c4c',2,3)
make('33', 33, sai=[fn(muc)], sai_note='Bạch tuộc chép sách?',
     dung=[shot('chumoc', 86, 96, 74, rot=-6), shot('khuon', 172, 108, 78), shot('quabong', 256, 104, 92, rot=8), shot('mayin', 124, 262, 164), shot('to', 246, 272, 118, rot=5)], label='Chữ ngược, in ra xuôi!',
     notes=['Đông Á: ván gỗ khắc, năm 868', 'Bác Tất Thăng: chữ đất nung', 'Cao Ly: chữ kim loại, 1377', 'Ông Gutenberg, khoảng 1450:', 'khuôn đúc + mực dầu + máy ép'])
