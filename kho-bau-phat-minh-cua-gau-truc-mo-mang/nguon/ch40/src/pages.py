import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def chan(d):   # a table telephone that grew two running legs
    d.oval(74,316,276,350,'#8cc870','#5a8a50',3)
    d.poly([(108,222),(122,166),(222,166),(236,222)],'#e87a64','#8a3c34',3); d.oval(140,168,204,218,'#fff6e2','#8a3c34',3)
    import math
    for k in range(8): a = k*math.pi/4; d.oval(172+20*math.cos(a)-5,193+16*math.sin(a)-4,172+20*math.cos(a)+5,193+16*math.sin(a)+4,'#e87a64',None)
    d.line([(112,158),(120,138),(224,138),(232,158)],'#c85a44',15); d.oval(94,146,128,172,'#c85a44','#8a3c34',2.5); d.oval(216,146,250,172,'#c85a44','#8a3c34',2.5)
    d.line([(142,222),(126,262),(148,298)],'#f2c49a',11); d.line([(204,222),(232,250),(214,286)],'#f2c49a',11); d.oval(136,290,176,310,'#4a94b0','#2f5a70',2.5); d.oval(204,276,244,296,'#4a94b0','#2f5a70',2.5)
    [d.line([(a,b),(a-26,b)],'#b0a08c',3) for a, b in ((90,200),(82,226),(94,252))]
def song(d):
    def cot(x):
        d.poly([(x-15,262),(x,150),(x+15,262)],None if 0 else '#f6e0c8','#c8503c',3); [d.line([(x-15+a,262-28*k),(x+15-a,262-28*k-14)],'#c8503c',2.5) for k, a in ((0,1),(1,5),(2,8))]; d.oval(x-6,140,x+6,152,'#ffd45c','#8a6650',2)
        for r in (18,30,42): d.arc(x-r,146-r,x+r,146+r,205,335,'#3f86c0',3)
    d.poly([(52,264),(296,264),(296,352),(52,352)],'#a8d880',None); cot(112); cot(236); d.line([(112,268),(124,292),(224,292),(236,268)],'#f2843c',6); [d.oval(140+26*k,287,150+26*k,297,'#ffe45c','#b08a3c',2) for k in range(4)]
    for k in range(3): d.oval(84+k*9,214-k*10,90+k*9,220-k*10,'#3f86c0',None); d.oval(262-k*8,214-k*10,268-k*8,220-k*10,'#3f86c0',None)
make('40', 40, sai=[fn(chan)], sai_note='Điện thoại mọc chân à?', dung=[fn(song), shot('maygach', 78, 262, 100), shot('maymong', 270, 268, 78)], label='Nhờ cột sóng và dây cáp',
     notes=['Ngày 3 tháng 4 năm 1973', 'Máy cầm tay nặng hơn 1 ký', 'Mỗi ô có một cột sóng', 'Cột chuyền cho cột', 'Tới bữa cơm: cất máy!'])
