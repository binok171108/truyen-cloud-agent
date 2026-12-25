import importlib.util as u, math
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
Y = lambda x: 236+26*math.sin((x-74)/198*math.pi)
def nen(d): d.oval(60,60,112,92,'#ffffff',None); d.oval(90,54,140,90,'#ffffff',None); d.oval(212,74,262,102,'#ffffff',None); d.poly([(50,316),(120,302),(200,312),(296,300),(296,352),(50,352)],'#b4d88c',None)
def day(d):
    d.line([(x,Y(x)) for x in range(74,273,9)],'#a8785c',4); d.rect(50,208,80,262,'#e8705c',r=5); d.rect(266,208,296,262,'#4a9cc0',r=5); [d.line([(51,y),(79,y)],'#fff0dc',2) for y in (222,248)]; [d.line([(267,y),(295,y)],'#fff0dc',2) for y in (222,248)]
def kien(x, c, w):   # chú kiến che ô đi trên dây
    def f(d):
        y = Y(x)-3; k = '#6a4650'
        for q in (-9,0,9): d.line([(x+q,y-12),(x+q-3,y)],k,2.4)
        d.oval(x-20,y-24,x-5,y-8,k,None); d.oval(x-8,y-22,x+4,y-9,k,None); d.oval(x+1,y-34,x+21,y-13,k,None); d.oval(x+11,y-28,x+17,y-21,'#fffaf0',None); d.oval(x+13,y-26,x+16,y-22,'#2a2028',None); d.arc(x+8,y-25,x+18,y-16,10,130,'#f2a0a0',1.6); d.line([(x+6,y-32),(x+3,y-42)],k,2); d.line([(x+13,y-33),(x+15,y-43)],k,2)
        d.line([(x-3,y-18),(x-8,y-66)],'#a8785c',2.6); d.poly([(x-34,y-60)]+[(x-8+26*math.cos(math.radians(a)), y-60-24*math.sin(math.radians(a))) for a in range(180,-1,-15)]+[(x+18,y-60)],c,'#5a4236',2); [d.line([(x-8+o,y-60),(x-8,y-84)],'#ffffffb0',1.6) for o in (-12,0,12)]
    return f
make('37', 37, sai=[fn(nen), fn(day), fn(kien(116,'#f2b84c','A')), fn(kien(176,'#7cc08c','L')), fn(kien(236,'#e88aa8','Ô')), text('A', 108, 136, 22, '#b8604c', -8), text('lô', 168, 122, 22, '#b8604c', 6), text('!', 228, 134, 24, '#b8604c', 8)], sai_note='Kiến mang lời nói đi?',
     dung=[shot('maynuoc', 106, 142, 142), shot('maynghe', 238, 158, 112), fn(lambda d: d.line([(76+k*3, 288+ (20*math.sin(k*.42)*(.5+.5*math.sin(k*.09+.6)))) for k in range(66)], '#c8584c', 4)), text('nói', 106, 232, 18, '#8a5a3c'), text('nghe', 238, 232, 18, '#8a5a3c'), text('sóng rung theo tiếng', 172, 330, 17, '#8a5a3c')], label='Tiếng rung chạy trên dây',
     notes=['Tháng 3 năm 1876', 'Bell nói, Watson nghe', 'Màng rung, kim nhấp nhô', '1878: cắm dây đúng ô', 'Nhiều người cùng nghĩ ra'])
