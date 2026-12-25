import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def lua(d):   # wrong idea: a stove fire under the panel
    for x, h in ((110,60),(142,78),(174,66),(206,80),(236,58)): d.poly([(x-20,340),(x-12,340-h*.6),(x-4,340-h*.35),(x+2,340-h),(x+12,340-h*.4),(x+20,340)], '#f2904c', '#b8543c', 2.5); d.poly([(x-10,340),(x-4,340-h*.35),(x+3,340-h*.55),(x+10,340)], '#ffd45c', None)
    for x in (96,250): d.arc(x-10,92,x+10,120,90,270,'#c85a44',3.5); d.arc(x-10,120,x+10,148,270,90,'#c85a44',3.5)
def nang(d):
    d.oval(58,56,122,120,'#ffd45c','#e09a34',3); import math
    [d.line([(90+math.cos(a)*40,88+math.sin(a)*40),(90+math.cos(a)*56,88+math.sin(a)*56)],'#e8a83c',4) for a in [k*.785 for k in range(8)]]
    for k in range(3): x, y = 128+k*20, 104+k*2; d.line([(x,y),(x+34,y+42)],'#f2b43c',4); d.poly([(x+42,y+52),(x+26,y+44),(x+40,y+34)],'#f2b43c',None)
def day(d): d.line([(196,268),(214,300),(236,306)],'#e8705c',4)
make('29', 29, sai=[fn(lua), shot('tampin', 172, 206, 150), shot('ao1', 142, 160, 84, rot=-6), shot('ao3', 206, 162, 80, rot=8)], sai_note='Tấm pin là cái bếp?',
     dung=[fn(nang), shot('tampin', 190, 204, 140), fn(day), shot('duquay', 96, 286, 108), shot('silicon', 250, 318, 34)], label='Ánh sáng vào, điện chạy ra',
     notes=['Năm 1954: pin silicon', 'Chapin, Fuller, Pearson', 'Cần ánh sáng, không cần nóng', 'Trời râm: pin yếu đi', 'Ban đêm: pin nghỉ'])
