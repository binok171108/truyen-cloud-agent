import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
CL = ((205, 130, 50), (268, 92, 54), (345, 88, 56), (412, 124, 46), (190, 210, 50), (228, 284, 46), (305, 300, 44), (380, 290, 46))
def khoi(d):   # khối bọt bông xù có miệng to, sắp nuốt giọt dầu
    for i, (x, y, q) in enumerate(CL):
        for k in range(90):
            a = k*math.pi/45; X, Y = x+q*math.cos(a), y+q*math.sin(a)
            if any(math.hypot(X-u, Y-v) < w-2 for j, (u, v, w) in enumerate(CL) if j != i) or ((X-300)/112)**2+((Y-195)/100)**2 < 1 or (X > 372 and 150 < Y < 262): continue
            d.dot(X, Y, 6)
    d.line([(424, 166), (322, 206), (418, 252)], 14); d.line([(424, 166), (430, 158)], 10); [d.line([(x, y), (x+7, y+17), (x+17, y-6)], 7) for x, y in ((352, 196), (384, 184))]
G = (150, 188); R0 = 54
def ve(d):
    d.rect(58, 300, 388, 322, '#ffffff', '#3c86c4', 3, 10); d.line([(80, 326), (366, 326)], '#3c86c4', 3)
    for k in range(14):
        a = 2*math.pi*k/14; c, s = math.cos(a), math.sin(a); P_ = [(G[0]+c*(R0+30-t*52)+s*-5*math.sin(t*9.4), G[1]+s*(R0+30-t*52)+c*5*math.sin(t*9.4)) for t in np.linspace(0, 1, 14)]; ve.L.append((P_, (G[0]+c*(R0+32), G[1]+s*(R0+32))))
    d.oval(G[0]-R0, G[1]-R0, G[0]+R0, G[1]+R0, '#ffd45c', '#c8841c', 3)
    for p, h in ve.L: d.line(p, '#d88a10', 5)
    for p, h in ve.L: d.oval(h[0]-13, h[1]-13, h[0]+13, h[1]+13, '#3c86e0', '#1c4c98', 2.5)
    d.line([(248, 188), (282, 180), (316, 190), (350, 180)], '#4aa8d4', 4)
    for x, y in ((282, 180), (316, 190), (350, 180)): d.oval(x-13, y-13, x+13, y+13, '#bfeaff', '#4aa8d4', 2.5)
ve.L = []
make('27', ve=[khoi, lambda d: d.dot(292, 150, 13), lambda d: d.dot(350, 140, 13), lambda d: d.line([(474, 172), (452, 206), (458, 232), (486, 236), (500, 214), (494, 198), (474, 172)], 11), lambda d: d.line([(552, 196), (524, 198)], 8), lambda d: d.line([(560, 218), (528, 218)], 8)],
     ve_chu='Bọt nuốt dầu?', ro=[fn(ve), text('đầu bám nước', 318, 146, 20, '#1c5cb0'), text('đuôi ôm dầu', 150, 68, 20, '#b8700c'), text('nước cuốn đi', 318, 228, 20, '#2f7ca0'), arrow(276, 252, 366, 280, '#4aa8d4')],
     label='Xà phòng gói dầu, nước tráng mang đi', notes=['Nước lã bó tay', 'Đầu thích nước', 'Đuôi thích dầu', 'Chà rồi tráng kỹ', 'Đổ xa con suối'])
