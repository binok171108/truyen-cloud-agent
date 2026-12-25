import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u, math
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def dong(d):   # đồng hồ một tiếng
    d.oval(64, 70, 142, 148, '#fffaf0', '#c89a62', 6); d.line([(103, 109), (103, 82)], INK, 4); d.line([(103, 109), (122, 109)], INK, 4)
    [d.oval(103+30*math.cos(a)-2.5, 109+30*math.sin(a)-2.5, 103+30*math.cos(a)+2.5, 109+30*math.sin(a)+2.5, INK, None) for a in [k*math.pi/2 for k in range(4)]]
def ngoi(d):   # người ngồi cứng đơ, mạng nhện
    d.oval(180, 168, 236, 224, '#f8dcc4'); d.poly([(174, 192), (182, 160), (236, 160), (242, 192), (226, 178), (190, 178)], '#8a5a4c'); d.line([(195, 200), (203, 200)], INK, 3); d.line([(213, 200), (221, 200)], INK, 3); d.line([(200, 213), (216, 213)], INK, 3)
    d.rect(176, 226, 240, 292, '#8cc0d8'); d.rect(166, 292, 250, 306, '#c8a078'); d.line([(176, 306), (176, 344)], INK, 5); d.line([(240, 306), (240, 344)], INK, 5); d.line([(190, 292), (190, 336)], '#5a6c94', 9); d.line([(226, 292), (226, 336)], '#5a6c94', 9)
    c = (268, 160); [d.line([c, (c[0]+28*math.cos(a), c[1]+28*math.sin(a))], '#b8a8a0', 1.6) for a in [k*.785 for k in range(8)]]; [d.oval(c[0]-r, c[1]-r, c[0]+r, c[1]+r, None, '#b8a8a0', 1.6) for r in (9, 18, 26)]
make('19', 19, sai=[fn(ngoi), fn(dong), text('Đủ một tiếng!', 210, 76, 24, '#c85a44', 6)], sai_note='Chụp ảnh: ngồi im một tiếng',
     dung=[shot('hoptoi', 120, 116, 92), shot('tamthiec', 236, 122, 92), shot('mayco', 110, 260, 170), shot('mayanh', 232, 226, 74), shot('anhnay', 232, 306, 74, rot=-5)], label='Từ mấy ngày tới một tích tắc',
     notes=['Khoảng 200 năm trước,', 'ông Niépce đợi rất lâu', 'mới có một tấm ảnh', 'Ngày nay: tách một cái!', 'Nhớ xin phép trước nhé'])
