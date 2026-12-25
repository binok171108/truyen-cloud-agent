import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def nuoc(d):   # sea with a sandy bottom
    d.poly([(52,132)]+[(52+k*12.2, 132+(5 if k%2 else -5)) for k in range(1,20)]+[(296,132),(296,352),(52,352)], '#a8dcf0', None); d.poly([(52,330),(110,322),(180,332),(240,322),(296,330),(296,352),(52,352)], '#f2dcaa', None)
    for x, y in ((80,170),(240,190),(110,300),(262,280)): d.arc(x-14,y-6,x+14,y+8,200,340,'#7cbcdc',2.5)
def dap(d):   # wrong idea: kicking down with the screw, sweat and arrows
    d.arc(196,96,262,160,150,330,'#c85a44',4); d.poly([(256,150),(268,136),(250,132)], '#c85a44', None)
    for x, y in ((96,96),(116,84),(136,96)): d.oval(x-5,y-8,x+5,y+8,'#7cc0e8','#4a90b8',1.5)
    d.line([(210,270),(232,304)],'#c85a44',5); d.poly([(236,312),(220,302),(238,292)],'#c85a44',None)
def bong(d):
    for x, y, r in ((214,196,8),(228,176,6),(206,164,5),(236,204,5)): d.oval(x-r,y-r,x+r,y+r,'#eafaff','#5aa8d0',2)
def mt(d):
    d.line([(76,250),(76,206)],'#2f86a8',6); d.poly([(76,268),(62,246),(90,246)],'#2f86a8',None); d.line([(270,216),(270,262)],'#e8604c',6); d.poly([(270,200),(256,222),(284,222)],'#e8604c',None)
make('25', 25, sai=[fn(nuoc), shot('tauthiec', 168, 214, 104, rot=-38), fn(dap), text('Đạp mạnh lên!', 172, 76, 24, '#c85a44', -4)], sai_note='Quay chân vịt để chìm',
     dung=[fn(nuoc), shot('conrua', 118, 118, 116), shot('tauc', 172, 252, 100), fn(bong), fn(mt)], label='Nước vào thì chìm, ra thì nổi',
     notes=['Năm 1775: tàu Con Rùa', 'Nước vào bể dằn: tàu chìm', 'Khí đẩy nước ra: tàu nổi', 'Chân vịt giúp tàu chạy tới', 'Cá có bong bóng khí'])
