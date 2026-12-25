import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u, math
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def mua(d): [d.line([(x, y), (x-7, y+20)], '#7fb4dc', 4) for x, y in ((82, 78), (124, 62), (232, 66), (272, 92), (92, 148), (262, 160))]
def tim(d):   # vòng tròn nhìn qua giọt nước
    d.oval(188, 66, 284, 162, '#e4f6fa'); d.line([(172, 200), (206, 154)], INK, 3); d.oval(214, 96, 232, 116, '#4a4458'); d.oval(242, 96, 260, 116, '#4a4458'); d.arc(222, 112, 252, 140, 20, 160, INK, 3)
def nhin(d):
    d.oval(140, 176, 290, 326, '#d8f4e4', '#3f7ea6', 6)
    d.line([(168+i*3.2, 214+13*math.sin(i*.9)) for i in range(20)], '#3f9a5c', 5); d.oval(238, 222, 274, 258, '#a4dc84'); d.oval(158, 256, 212, 290, '#f4f8ff')
    [d.line([(185+28*math.cos(a), 273+17*math.sin(a)), (185+37*math.cos(a), 273+25*math.sin(a))], '#7c94d0', 3) for a in [k*.57 for k in range(11)]]; [d.oval(x, y, x+9, y+9, '#7cb4dc') for x, y in ((226, 282), (214, 196), (248, 272))]
make('08', 8, sai=[fn(mua), shot('chausen', 150, 250, 190), fn(tim), text('Thấy hết!', 118, 152, 24, '#c85a44', 8)], sai_note='Giọt mưa là kính hiển vi',
     dung=[shot('kinhhv', 106, 142, 168), shot('lo', 244, 112, 100), fn(nhin)], label='Kính nhỏ mở ra thế giới tí hon',
     notes=['Năm 1674, ở Delft, Hà Lan', 'Bác Leeuwenhoek bán vải', 'Tự mài thấu kính bé tí', 'Soi giọt nước hồ, thấy', 'những sinh vật tí hon!'])
