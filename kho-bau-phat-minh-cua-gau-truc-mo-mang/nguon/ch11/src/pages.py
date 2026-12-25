import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def mua(d):   # one grey cloud, slanting rain, a sun crossed out
    for x, y in ((74,150),(104,200),(66,250),(258,150),(276,210),(250,262),(130,132),(210,128),(92,310),(262,318)): d.line([(x,y),(x-7,y+20)], '#6cb0dc', 4)
    for x, y, r in ((120,86,24),(152,74,32),(190,80,28),(216,92,20)): d.oval(x-r, y-r, x+r, y+r, '#a8b8cc', None)
    d.rect(112, 88, 224, 112, '#a8b8cc', None, r=10)
def nang(d):
    for k in range(12): a = k*math.pi/6; d.line([(92+34*math.cos(a), 96+34*math.sin(a)), (92+48*math.cos(a), 96+48*math.sin(a))], '#f2a83c', 5)
    d.oval(64, 68, 120, 124, '#ffd24a', '#e89a3c')
    for x, y in ((214,72),(240,88),(266,70),(228,112),(282,112),(256,126)): d.line([(x,y),(x-5,y+15)], '#6cb0dc', 4)
make('11', 11, sai=[fn(mua), shot('oxanh', 172, 224, 210, rot=14)], sai_note='Ô chỉ để che mưa rào?',
     dung=[fn(nang), shot('ocla', 112, 232, 220), shot('ogiay', 222, 214, 150, rot=8)], label='Che nắng, rồi che cả mưa',
     notes=['Ai Cập xưa: ô lá cọ', 'che nắng cho nhà vua', 'Trung Quốc: ô giấy quét dầu', 'nước mưa lăn tròn đi mất', 'Mây đen tới? Mang ô nhé!'])
