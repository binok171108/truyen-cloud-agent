import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def may(d):   # a fat cloud dropping letters on an island
    d.oval(66,96,166,176,'#e8f0f8','#8a9cc0',3); d.oval(120,66,226,168,'#e8f0f8','#8a9cc0',3); d.oval(188,96,284,176,'#e8f0f8','#8a9cc0',3); d.rect(96,120,254,172,'#e8f0f8',None,0,20)
    for x, y, a in ((92,196,-1), (150,214,1), (212,190,1), (258,222,-1), (120,256,1), (196,258,-1)):
        q = [(x-20,y-13+a*4),(x+20,y-13-a*4),(x+20,y+13-a*4),(x-20,y+13+a*4)]; d.poly(q, '#fffaf0', '#b0705c', 2.5); d.line([q[0],(x,y+2),q[1]], '#e87a64', 2.5)
    d.oval(74,306,276,372,'#8cc870','#5a8a50',3); d.rect(180,276,216,316,'#fff0d0','#8a6650',3,2); d.poly([(172,278),(198,254),(224,278)],'#e87a64','#8a3c34',3)
    [d.line([(x,y),(x-3,y+12)],'#8a9cc0',3) for x, y in ((110,184),(176,190),(238,186),(140,238),(228,244))]
def bien(d):
    for x in (90, 254):
        d.rect(x-36,112,x+36,166,'#4a94a8','#2f5a70',3,8); d.rect(x-29,119,x+29,159,'#d4f2f4',None,0,4); d.rect(x-6,166,x+6,180,'#d8a468','#8a6650',2,2); d.rect(x-22,178,x+22,186,'#d8a468','#8a6650',2,3)
        d.rect(x-17,127,x+17,151,'#fffaf0','#b0705c',2,2); d.line([(x-17,128),(x,142),(x+17,128)],'#e87a64',2.5)
    d.poly([(50,214)]+[(50+k*12.3, 214+(3 if k%2 else -3)) for k in range(1,20)]+[(296,214),(296,352),(50,352)], '#7cc4e4', None); d.poly([(50,214),(92,204),(112,330),(50,340)],'#e8c48c','#b08a5c',2.5); d.poly([(296,214),(252,204),(232,330),(296,340)],'#e8c48c','#b08a5c',2.5); d.poly([(50,336),(296,336),(296,352),(50,352)],'#f4dca4',None)
    d.line([(80,204),(100,250),(118,326),(170,334),(226,326),(244,250),(264,204)],'#f2843c',6)
    for k, (x, y) in enumerate(((122,304),(152,312),(184,314),(214,304))): d.rect(x-13,y-13,x+13,y+13,'#fffaf0',('#e8604c','#3f86c0','#4fa064','#8a62c4')[k],3,4)
    d.oval(140,244,166,260,'#ffd85a','#b08a3c',2); d.poly([(142,252),(130,244),(130,260)],'#ffd85a','#b08a3c',2)
make('39', 39, sai=[fn(may)], sai_note='Thư nằm trên mây à?', dung=[fn(bien), shot('tautha', 172, 186, 62), text('1', 122, 304, 18, '#4a3a58'), text('2', 152, 312, 18, '#4a3a58'), text('3', 184, 314, 18, '#4a3a58'), text('4', 214, 304, 18, '#4a3a58')], label='Gói nhỏ chạy trong dây cáp',
     notes=['Đêm 29 tháng 10 năm 1969', 'Chữ đầu tiên: L và O', 'Thư cắt thành gói có số', 'Cáp nằm dưới đáy biển', 'Tới nơi thì ghép lại'])
