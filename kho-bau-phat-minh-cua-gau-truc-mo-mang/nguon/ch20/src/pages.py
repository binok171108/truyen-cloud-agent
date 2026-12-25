import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u, math
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def dien(d):   # diễn giả đọc cuộn giấy dài thật dài
    d.rect(74, 214, 154, 330, '#b8805a'); d.rect(64, 202, 164, 218, '#d8a878'); d.oval(88, 92, 142, 146, '#f8dcc4'); d.poly([(84, 104), (92, 76), (140, 76), (146, 104), (130, 94), (98, 94)], '#6a5468'); d.poly([(74, 202), (92, 152), (138, 152), (156, 202)], '#5a6c9c'); d.oval(108, 124, 122, 138, '#c8604c'); d.line([(100, 114), (106, 114)], INK, 3); d.line([(124, 114), (130, 114)], INK, 3)
    d.poly([(134, 176), (196, 166), (204, 206), (182, 232), (216, 262), (186, 294), (226, 326), (196, 344), (164, 330), (176, 300), (148, 268), (166, 236), (142, 210)], '#fffaf0'); [d.line([(152+dx, y), (190+dx, y-4)], '#b8a8a0', 2.4) for y, dx in ((186,0),(198,0),(244,8),(258,12),(272,10),(308,20),(320,22))]
def ngu(d): d.oval(232, 268, 284, 320, '#fffdf6'); d.oval(228, 262, 246, 280, '#4a4458'); d.oval(270, 262, 288, 280, '#4a4458'); d.arc(240, 286, 254, 298, 0, 180, INK, 3); d.arc(262, 286, 276, 298, 0, 180, INK, 3)
make('20', 20, sai=[fn(dien), fn(ngu), text('z z z', 262, 236, 26, '#7a8cb8', -8), text('Một, hai... trăm trang!', 206, 68, 18, '#c85a44', 3)], sai_note='Câu đầu tiên: bài diễn văn dài',
     dung=[shot('mayhat', 170, 150, 140), shot('cuu', 112, 282, 118), shot('edison', 238, 262, 176)], label='Câu đồng dao về chú cừu con',
     notes=['Cuối năm 1877, chú Edison', 'nói câu đồng dao về', 'cô bé Mary và cừu con', 'Máy quấn giấy thiếc', 'nói lại đúng câu ấy!'])
