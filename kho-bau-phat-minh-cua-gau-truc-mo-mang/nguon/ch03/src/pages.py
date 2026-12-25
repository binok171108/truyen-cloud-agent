import sys; sys.path.insert(0, '/home/user/book/tools'); from importlib import import_module; import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def sot(d):   # wastebasket
    d.poly([(110,238),(236,238),(220,338),(126,338)], '#c8d4dc'); [d.line([(110+k*21,238),(126+k*15.6,338)], '#8a9cac', 2) for k in range(1,6)]; d.oval(106,226,240,250, '#e4ecf0')
make('03', 3, sai=[shot('lokeo', 172, 196, 150, rot=24), fn(sot), text('Bỏ đi?', 236, 92, 26, '#c85a44', 12)], sai_note='Keo dính nhẹ là đồ bỏ đi',
     dung=[shot('truyen', 172, 282, 150), shot('giayvang', 196, 208, 96, rot=-8), shot('lokeo', 94, 130, 120), shot('tapgiay', 236, 118, 76)], label='Keo dính nhẹ làm nên giấy nhớ',
     notes=['Năm 1968: ra lọ keo dính nhẹ', 'Năm 1974: đánh dấu sách hát', 'Năm 1980: bán khắp nước Mỹ', 'Dán được, gỡ được,', 'sách không bị rách!'])
