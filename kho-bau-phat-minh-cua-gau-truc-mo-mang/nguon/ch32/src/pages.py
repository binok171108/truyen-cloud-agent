import importlib.util as u, math
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def hop(d):   # a round box cut open: the ant lives inside
    d.oval(62,150,232,320,'#5ab0b8','#2f6c7c',4); d.oval(76,164,218,306,'#fffaf0','#2f6c7c',3)
def kimd(d): d.poly([(150,196),(214,176),(158,212)], '#e0483c', '#8a3430', 2.5); d.poly([(150,196),(96,226),(158,212)], '#5a86b8', '#34506c', 2.5); d.oval(146,196,162,212,'#f2c45c','#8a6238',2)
def mui(d): [d.line([(250+k*14,136),(244+k*14,122),(250+k*14,108),(244+k*14,94)], '#e8b08a', 3.5) for k in range(3)]
def huong(d):
    d.line([(172,300),(172,342)], '#e0483c', 5); d.poly([(160,334),(184,334),(172,350)], '#e0483c', None)
make('32', 32, sai=[fn(hop), shot('kien', 142, 262, 66), fn(kimd), fn(mui), shot('banhbao', 256, 176, 56)], sai_note='Kim ngửi mùi bánh bao?',
     dung=[shot('gia', 118, 164, 170), shot('dala', 238, 116, 78), shot('batkim', 214, 272, 92), text('Nam', 88, 318, 24, '#d8483c'), text('Bắc', 88, 288, 24, '#3f6ca0')], label='Một đầu nam, một đầu bắc',
     notes=['Năm 1088: ông Thẩm Quát', 'chép: cọ kim vào đá lạ', 'Treo kim bằng một sợi tơ', 'Sau đó: kim theo tàu ra biển', 'Ai làm đầu tiên? Chưa rõ!'])
