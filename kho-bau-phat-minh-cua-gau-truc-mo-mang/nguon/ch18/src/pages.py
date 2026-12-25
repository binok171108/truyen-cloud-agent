import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u, math
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def troi(d): d.rect(50, 48, 296, 352, '#50629c', None, 0, 12); [d.oval(x, y, x+w, y+w, '#ffe9a0', None) for x, y, w in ((74,74,6),(120,60,4),(262,76,6),(280,150,4),(66,170,4),(240,214,4),(92,120,4),(170,70,4))]
def trangti(d): d.oval(226, 104, 246, 124, '#fff2cc', INK, 2); [d.line([(236+18*math.cos(a), 114+18*math.sin(a)), (236+27*math.cos(a), 114+27*math.sin(a))], '#ffd85a', 2.5) for a in [k*.785 for k in range(8)]]
def moc(d):
    d.oval(214, 262, 250, 298, '#f0c890'); d.line([(217, 274), (247, 274)], '#c88a64', 4); d.line([(217, 286), (247, 286)], '#c88a64', 4); [d.oval(x-4, 276, x+4, 284, '#fff2b8', INK, 1.5) for x in (186, 200, 266, 282)]
make('18', 18, sai=[fn(troi), shot('kinhnay', 142, 236, 210, flip=True), fn(trangti), text('Teo rồi!', 216, 160, 26, '#ffd8c0', 8)], sai_note='Kính làm Mặt Trăng teo nhỏ',
     dung=[fn(troi), shot('galileo', 104, 200, 236), shot('guongtrang', 222, 156, 168), fn(moc), shot('ongkinh', 132, 326, 52)], label='Kính đưa trời lại gần',
     notes=['Năm 1608, ông Lipperhey', 'xin giấy chứng nhận', 'Năm 1610, bác Galileo', 'thấy bốn mặt trăng', 'của Sao Mộc!'])
