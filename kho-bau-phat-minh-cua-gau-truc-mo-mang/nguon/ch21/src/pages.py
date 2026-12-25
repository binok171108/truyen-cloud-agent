import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def keo(d):   # tipped glue pot dripping between two plain blocks
    d.rect(100, 236, 246, 292, '#a9c4f2'); d.rect(112, 158, 234, 208, '#f7b6cc')
    d.poly([(104,208),(242,208),(244,236),(228,232),(222,262),(210,262),(206,234),(170,234),(164,280),(150,280),(146,234),(122,234),(116,250),(106,250)], '#fff6d0', '#d8b868', 2.5)
    d.rect(140, 74, 204, 138, '#ffd45c'); d.rect(148, 60, 196, 78, '#e0794f', r=5); d.poly([(162,60),(182,60),(176,42),(168,42)], '#fff6e0')
def mui(d):
    d.line([(172, 150), (172, 178)], '#5a9a8c', 6); d.poly([(156,172),(188,172),(172,194)], '#5a9a8c', None)
make('21', 21, sai=[fn(keo), text('KEO', 172, 108, 24, '#8a5a3c'), text('z z z', 262, 80, 20, '#8a7aa8')], sai_note='Gạch bám được là nhờ keo?',
     dung=[shot('gachto', 172, 98, 104), shot('gachduoi', 172, 254, 124), fn(mui), text('Tách!', 262, 176, 26, '#c85a44', -10)], label='Núm trên, ống dưới kẹp chặt',
     notes=['Năm 1932: xưởng đồ chơi gỗ', 'Năm 1949: gạch nhựa rỗng', 'Năm 1958: thêm ống tròn', 'Bấm vào là bám chắc,', 'tháo ra xếp hình khác!'])
