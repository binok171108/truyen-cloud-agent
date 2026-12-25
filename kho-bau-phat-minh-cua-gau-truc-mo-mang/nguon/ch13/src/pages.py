import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def cui(d):   # an oven with a tiny camp fire and a sleepy stoker inside
    d.rect(72, 120, 276, 282, '#a8d0cc', r=14); d.rect(86, 134, 226, 268, '#5a4a54', r=8)
    for a, b in (((112,256),(172,240)), ((112,240),(172,256))): d.line([a, b], '#a8744c', 11)
    d.poly([(142,176),(166,214),(160,240),(122,240),(118,212),(132,206)], '#f2843c'); d.poly([(142,204),(154,226),(148,240),(132,240),(130,224)], '#ffd45c', None)
    d.oval(180, 188, 212, 220, '#fbeee0'); d.rect(182, 218, 210, 256, '#6a90c4', r=8); d.arc(186,198,194,206,20,160,width=2); d.arc(198,198,206,206,20,160,width=2); d.poly([(178,194),(214,194),(196,168)], '#e8604c')
    for k in range(3): d.oval(240, 150+36*k, 262, 172+36*k, '#fff6dc')
    for x, y, r in ((140,104,12),(158,86,16),(182,66,20)): d.oval(x-r, y-r, x+r, y+r, '#c8c4d0', None)
def song(d):
    for k in range(3): d.arc(112+k*14, 176-k*10, 156+k*20, 236+k*10, -60, 60, '#f2a83c', 6)
make('13', 13, sai=[fn(cui), text('z z', 232, 206, 18, '#fff2dc', -10)], sai_note='Có bếp củi tí hon trong lò?',
     dung=[shot('keochay', 108, 112, 104, rot=-8), shot('khay', 224, 128, 92), fn(song), shot('lo', 172, 262, 128)], label='Sóng vi ba làm nóng thức ăn',
     notes=['Năm 1945: kẹo chảy trong túi', 'Chú Spencer thử bắp, trứng', 'Lò đầu tiên cao như cái tủ', 'Năm 1967: lò để bàn', 'Không bỏ kim loại vào lò!'])
