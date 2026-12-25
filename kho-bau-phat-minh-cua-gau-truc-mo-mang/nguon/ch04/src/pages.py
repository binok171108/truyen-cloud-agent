import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def xelu(d):   # a road roller about to flatten potatoes
    d.poly([(52,300),(296,300),(296,350),(52,350)], '#b8bcc8'); [d.line([(70+k*50,325),(94+k*50,325)], '#fffaf0', 4) for k in range(5)]
    d.rect(150,196,250,262, '#f6b83c'); d.rect(178,120,244,200, '#bfe4f4'); d.rect(168,108,254,124, '#e0794f'); d.line([(212,122),(212,198)], INK, 3); d.rect(118,214,156,246, '#e8983c')
    d.oval(74,216,160,302, '#8fa8bc'); d.oval(100,242,134,276, '#d8e4ec'); d.oval(196,236,262,302, '#5c6d86'); d.oval(217,257,241,281, '#f6d08a'); d.line([(138,214),(138,176)], INK, 6); d.oval(124,150,150,174, '#e8e8f0', '#b8b8c8'); d.oval(108,128,130,148, '#e8e8f0', '#b8b8c8')
    [d.oval(x,y,x+w,y+h, '#e8bc70') for x,y,w,h in ((54,288,20,13),(166,293,30,7),(268,293,26,7))]
make('04', 4, sai=[fn(xelu), text('Bẹp!', 88, 98, 28, '#c85a44', -12)], sai_note='Xe lu cán khoai mỏng dính',
     dung=[shot('crum', 116, 176, 222), shot('giokhoai', 226, 262, 104), shot('tuisap', 246, 128, 112), shot('thot', 150, 322, 58)], label='Cắt thật mỏng nên giòn rụm',
     notes=['Năm 1817: sách dạy chiên', 'Năm 1853: chuyện chú Crum,', 'người ta kể, chưa chắc thật', 'Năm 1926: gói trong túi sáp', 'Đồ chiên: ăn vừa phải thôi!'])
