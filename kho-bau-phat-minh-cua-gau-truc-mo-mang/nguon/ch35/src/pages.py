import importlib.util as u, math
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def voi(d):   # đầu máy cắt đôi, chú voi đang tắm
    d.rect(64,150,234,286,'#7cae9c','#3f6458',3.5,30); d.rect(234,96,290,286,'#d8705c','#8a3c34',3.5,8); d.rect(246,112,278,156,'#ffe8b0','#8a3c34',2.5,4); d.rect(80,166,226,276,'#e4f4fa','#3f6458',2.5,22)
    d.poly([(82,226)]+[(82+k*9, 226+(4 if k%2 else -4)) for k in range(1,16)]+[(224,226),(224,264),(212,275),(94,275),(82,264)], '#7cc4e8', None)
    G, L = '#b4b8d0', '#5c5c7c'; d.oval(112,196,196,262, G, L, 3); d.oval(98,170,160,226, G, L, 3); d.oval(140,170,184,222, '#c8ccdf', L, 3); d.line([(108,206),(98,186),(100,150),(96,122)], L, 17); d.line([(108,206),(98,186),(100,152),(96,122)], G, 11)
    d.oval(114,188,122,198, '#3a344c', None); d.arc(110,200,132,216, 20, 150, L, 2.5); d.poly([(82,226)]+[(82+k*9, 240+(4 if k%2 else -4)) for k in range(1,16)]+[(224,240),(224,264),(212,275),(94,275),(82,264)], '#7cc4e8', None)
    d.rect(82,118,112,152,'#4a5068','#33384c',3,3); [d.oval(x-r,y-r,x+r,y+r,'#ffffff','#a8b4c8',2) for x, y, r in ((96,98,14),(114,78,19),(142,66,15),(84,72,12))]
    for x in (102,154,206,262): d.oval(x-20,278,x+20,318,'#f2c45c','#7a5230',3); d.oval(x-6,292,x+6,304,'#7a5230',None)
    d.line([(56,322),(292,322)],'#7a6a6c',4); [d.oval(x-r,y-r,x+r,y+r,'#f4fbff','#a8c4d8',1.5) for x, y, r in ((190,214,7),(204,206,5),(176,208,4))]
def ray(d): d.line([(58,196),(288,196)],'#8a7a7c',4); d.line([(58,268),(288,268)],'#8a7a7c',4); d.line([(58,340),(288,340)],'#8a7a7c',4)
make('35', 35, sai=[fn(voi)], sai_note='Voi tắm nước nóng?',
     dung=[fn(ray), shot('mohinh', 172, 90, 74), shot('rocket', 116, 156, 88), shot('dauhoi', 230, 160, 72), shot('taudau', 112, 242, 62), shot('taudien', 230, 238, 72), shot('caotoc', 112, 314, 44), shot('demtu', 232, 314, 42)], label='Hơi nước rồi tới tàu mới',
     notes=['Trevithick chạy tàu, 1804', 'Rocket thắng cuộc, 1829', 'Hơi đẩy pít-tông, bánh quay', 'Nay tàu hơi nước nghỉ hưu', 'Dầu, điện, metro, đệm từ...'])
