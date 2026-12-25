import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def trai(d):   # đồng cỏ, đường
    d.poly([(50,300),(110,286),(180,296),(250,284),(296,292),(296,352),(50,352)], '#b4d88c', None); d.oval(238,62,278,102,'#ffd76a',None)
def ngua(d):   # chú ngựa cười toe ngồi đạp xe, người ngồi sau ngủ khì
    I = '#6a4a40'; c = '#c8906c'
    for x in (112, 232): d.oval(x-44,238,x+44,326,'#fffaf0','#5a5470',6); [d.line([(x,282),(x+38*__import__('math').cos(a),282+38*__import__('math').sin(a))],'#9aa8b8',1.6) for a in [k*.785 for k in range(8)]]; d.oval(x-6,276,x+6,288,'#f2c45c',I,1.5)
    d.line([(112,282),(150,226),(214,226),(232,282)],'#e8705c',7); d.line([(150,226),(176,286),(214,226)],'#e8705c',7); d.line([(214,226),(222,196),(240,192)],'#e8705c',6); d.oval(164,274,188,298,'#f2c45c',I,2); d.line([(176,286),(196,300)],'#5a5470',4)
    d.oval(136,148,196,230,c,I); d.line([(170,220),(186,262),(196,298)],c,13); d.line([(178,176),(206,196),(234,194)],c,10); d.oval(170,96,214,142,c,I); d.oval(196,112,240,142,'#e0b08c',I); d.poly([(174,100),(170,78),(186,96)],c,I,2); d.poly([(190,97),(192,76),(203,97)],c,I,2); d.line([(172,104),(158,124),(150,158)],'#6a4a50',9); d.oval(199,108,206,117,'#3a2a30',None); d.oval(226,120,231,125,'#7a5448',None); d.arc(204,118,232,138,20,130,'#7a4438',2.5)
    d.oval(86,170,124,226,'#5a9cb4',I); d.oval(82,132,122,172,'#f8d4b8',I); d.poly([(82,150),(84,132),(102,124),(122,136),(121,146),(100,142)],'#7a5a48',I,2); d.arc(90,150,100,158,0,180,I,2); d.arc(106,150,116,158,0,180,I,2); d.line([(92,222),(104,236),(126,238)],'#7484a0',9)
make('36', 36, sai=[fn(trai), fn(ngua), text('z z z', 74, 112, 22, '#7a8ab0', -12)], sai_note='Ngựa đạp, người ngủ!',
     dung=[fn(lambda d: (d.line([(60,196),(286,196)],'#c8a478',2), d.line([(172,60),(172,340)],'#c8a478',2))), shot('xechay', 112, 126, 78), shot('xelac', 232, 126, 84), shot('rover', 112, 272, 88), shot('banhhoi', 232, 268, 84), text('1817', 112, 184, 17, '#8a5a3c'), text('bàn đạp', 232, 184, 17, '#8a5a3c'), text('xích · 1885', 112, 332, 17, '#8a5a3c'), text('lốp hơi', 232, 332, 17, '#8a5a3c')], label='Mỗi người góp một phần',
     notes=['Drais: lấy chân đẩy đất', 'Bàn đạp ở bánh trước', 'Starley: xích, hai bánh đều', 'Dunlop: bánh bơm hơi', 'Đội mũ rồi mới đi!'])
