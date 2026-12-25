import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def dat(d):   # the round world with a dotted ring
    d.oval(92, 124, 252, 284, '#8fd0ee'); 
    for p in ([(110,170),(146,148),(176,160),(168,196),(134,210),(114,194)], [(186,196),(226,184),(244,212),(222,248),(192,236)], [(124,238),(156,232),(170,262),(148,276),(128,262)]): d.poly(p, '#8cc878', '#6aa85c', 2)
    for k in range(30):
        a = k*math.pi/15; x, y = 172+116*math.cos(a), 204+64*math.sin(a)*1.0-34*math.cos(a); 
        if not (0 < math.sin(a) < 2 and False): d.oval(x-3.4, y-3.4, x+3.4, y+3.4, '#e8705c', None)
def cat_(d):   # sand, a short dotted hop and a flag
    d.poly([(48,300),(110,286),(190,296),(298,282),(298,354),(48,354)], '#f2dca8', None)
    for k in range(13): x = 78+k*14; d.oval(x-3, 262-46*math.sin(math.pi*k/12)-3, x+3, 262-46*math.sin(math.pi*k/12)+3, '#5a94b4', None)
make('15', 15, sai=[fn(dat), shot('maybay', 118, 104, 78, rot=16)], sai_note='Bay một vòng quanh thế giới?',
     dung=[fn(cat_), shot('maybay', 166, 142, 118), shot('covach', 262, 272, 74), text('12 giây!', 110, 318, 25, '#b05a44', -4)], label='Mười hai giây đầu tiên',
     notes=['Ngày 17 tháng 12 năm 1903', 'Anh em Wright, tiệm xe đạp', 'Cánh quạt kéo bằng xích', 'Bốn chuyến trong một ngày', 'Bước nhỏ mở đường lớn'])
