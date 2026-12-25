import importlib.util as u, math
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def ong(d):   # con ong khổng lồ tưởng tượng (vẽ hiền, hơi ngốc)
    for a, b in ((150,92), (206,92)): d.oval(a-34,b-40,a+34,b+30, '#e4f2fc', '#8aa8bc', 2.5)
    d.oval(98,112,256,224, '#f6c440', '#7a5230', 3)
    for x in (150,182,214): d.poly([(x,114 if x != 214 else 120),(x+16,115 if x != 214 else 126),(x+16,221 if x != 214 else 211),(x,222 if x != 214 else 217)], '#6a4a44', None)
    d.poly([(254,158),(286,170),(254,182)], '#8a94a8', '#5a4a50', 2); d.oval(66,120,142,202, '#f6c440', '#7a5230', 3); d.oval(80,140,104,168, '#fffaf0', '#7a5230', 2); d.oval(108,140,132,168, '#fffaf0', '#7a5230', 2); d.oval(88,148,99,162, '#4a3438', None); d.oval(114,148,125,162, '#4a3438', None)
    d.line([(78,134),(100,140)], '#7a5230', 3.5); d.line([(134,134),(112,140)], '#7a5230', 3.5); d.arc(92,172,118,192, 200, 340, '#7a5230', 3); d.line([(90,122),(78,92)], '#7a5230', 3); d.line([(116,120),(122,90)], '#7a5230', 3); d.oval(70,84,84,98, '#7a5230', None); d.oval(116,82,130,96, '#7a5230', None)
    d.line([(60,250),(92,240),(126,254),(160,242),(196,256),(232,244),(280,254)], '#c8a8a0', 2.5)
    d.oval(142,286,198,336, '#ffffff', '#6a5860', 2.5); d.oval(138,276,158,296, '#4a4450', None); d.oval(182,276,202,296, '#4a4450', None); d.oval(152,302,166,318, '#4a4450', None); d.oval(174,302,188,318, '#4a4450', None); d.oval(166,318,174,324, '#4a4450', None)
def khung(d): d.rect(58,236,286,244,'#c89468','#8a5c4c',2,3)
make('34', 34, sai=[fn(ong), text('Vù vù!', 246, 78, 22, '#c85a44', 10)], sai_note='Ong phạt bạn hư?',
     dung=[fn(khung), shot('bo', 126, 128, 128), shot('hinh', 250, 124, 84, rot=6), shot('linh', 100, 292, 98), shot('linh', 172, 292, 98), shot('linh', 244, 292, 98)], label='Vắc xin: tập nhận mặt trước',
     notes=['Bác sĩ Jenner, năm 1796', 'Vacca nghĩa là con bò', 'Lính nhớ mặt mầm bệnh', '1980: hết bệnh đậu mùa!', 'Sợ thì nói, rồi thở chậm'])
