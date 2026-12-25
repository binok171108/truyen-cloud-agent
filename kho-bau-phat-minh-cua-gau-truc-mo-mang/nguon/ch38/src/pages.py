import importlib.util as u, math
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
I = '#6a4a40'
def may(d):   # chiếc máy tính, nhìn xuyên vào trong
    d.rect(62,66,284,286,'#f4e4c0',I,3,18); d.rect(80,82,266,262,'#bfe4e8','#4a8a98',3,10); d.rect(138,286,208,304,'#e8c894',I,2.5,4); d.rect(76,304,270,336,'#f4e4c0',I,3,8); [d.rect(88+17*k,311,101+17*k,320,'#ffffff','#c8a478',1.4,3) for k in range(10)]; d.rect(120,323,226,331,'#e8705c','#c8a478',1.4,3); d.oval(262,268,274,280,'#7cd08a',I,1.5)
def ga(d):   # chú gà trống đeo kính gảy bàn tính
    d.poly([(126,214),(98,196),(90,166),(104,170),(100,144),(116,156),(120,130),(136,160)],'#4a9cb4',I,2.5); d.oval(112,150,196,226,'#fff6e4',I); d.poly([(168,176),(166,128),(186,112),(206,124),(206,168)],'#fff6e4',None); d.oval(160,100,210,146,'#fff6e4',I); d.line([(163,134),(158,168)],I,2.5); d.line([(208,134),(200,172)],I,2.5)
    d.poly([(168,106),(164,84),(178,96),(184,78),(192,96),(204,86),(202,108)],'#e8604c',I,2); d.poly([(208,122),(228,130),(208,136)],'#f2a83c',I,2); d.oval(202,136,212,154,'#e8604c',I,1.8); d.oval(172,112,190,130,'#ffffff','#3a5a78',3); d.oval(192,112,208,130,'#ffffff','#3a5a78',3); d.oval(180,118,186,125,'#2a2028',None); d.oval(197,118,203,125,'#2a2028',None); d.poly([(132,178),(168,184),(196,214),(150,212)],'#f2d8a8',I,2.2)
    d.rect(150,206,252,256,'#c8906c',I,2.5,4); [d.line([(156,216+k*13),(246,216+k*13)],'#7a5a4c',1.6) for k in range(3)]; [d.oval(160+15*q+(6 if q>2 else 0),210+k*13,171+15*q+(6 if q>2 else 0),222+k*13,('#e8604c','#f2c04c','#4a9cb4')[(q+k)%3],None) for q in range(5) for k in range(3)]
    d.line([(136,224),(132,246),(122,252)],'#f2a83c',4); d.line([(132,246),(142,252)],'#f2a83c',4)
make('38', 38, sai=[fn(may), fn(ga), text('cục tác!', 104, 104, 18, '#b8604c', -10)], sai_note='Gà trống làm toán?',
     dung=[shot('tuto', 104, 142, 164), shot('mau1', 206, 112, 92), shot('mau2', 262, 128, 58), shot('mau3', 232, 186, 40), shot('maytinh', 204, 272, 98), shot('sobuom', 92, 288, 74), fn(lambda d: (d.line([(150,196),(172,220)],'#c8584c',4), d.poly([(178,227),(163,221),(173,211)],'#c8584c',None))), text('bướm đêm', 92, 336, 16, '#8a5a3c')], label='Máy nhỏ dần, nhỏ dần',
     notes=['1946: máy ENIAC', 'Sáu cô lập trình', 'Gần 18.000 bóng đèn', '1947: con bọ có thật!', 'Nghỉ mắt: nhìn ra xa'])
