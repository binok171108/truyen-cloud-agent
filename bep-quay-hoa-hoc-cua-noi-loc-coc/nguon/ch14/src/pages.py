import sys; sys.path.insert(0, '/home/user/book/tools')
from glass import *
C = (300, 190)
def ray(a, r0, r1): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return [(C[0]+r0*c, C[1]+r0*s*.86), (C[0]+r1*c, C[1]+r1*s*.86)]
def mang(r): return [(C[0]+r*(1 if k % 2 == 0 else .86)*math.cos(math.radians(k*22.5)), C[1]+r*(1 if k % 2 == 0 else .86)*math.sin(math.radians(k*22.5))*.86) for k in range(17)]
make('14', ve=[(lambda d, a=a: d.line(ray(a, 52, 172), 7)) for a in range(0, 360, 45)]+[(lambda d, r=r: d.line(mang(r), 7)) for r in (92, 130, 168)]
     +[lambda d: d.oval(262, 158, 338, 226, 11), lambda d: d.dot(286, 184, 6), lambda d: d.dot(314, 184, 6), lambda d: d.arc(284, 188, 316, 212, 20, 160, 7), lambda d: d.oval(278, 128, 322, 158, 9)]
     +[(lambda d, s=s, y=y: d.line([(300+s*36, y), (300+s*62, y-16), (300+s*74, y+14)], 9)) for s in (-1, 1) for y in (176, 194, 212)]
     +[lambda d: d.line([(438, 262), (520, 262), (520, 206), (438, 262)], 10), lambda d: d.dot(500, 244, 7), lambda d: d.dot(482, 254, 5)],
     ve_chu='Nhện dệt tơ?', ro=[shot('daydam', 222, 178, 176), text('nóng vừa: sợi mềm, trượt dài', 222, 296, 20, '#d0603c'), arrow(98, 268, 60, 268, '#e0794f', 8), arrow(346, 268, 384, 268, '#e0794f', 8), text('SỢI ĐẠM', 222, 66, 23, '#2f7ca0'), text('lạnh thì cứng, giật là gãy', 222, 322, 17, INK)],
     label='Nóng vừa thì sợi đạm trượt dài ra', notes=['Lạnh: cứng, gãy', 'Nóng vừa: kéo sợi', 'Nóng quá: nhão', 'Chờ nguội bớt', 'Ngồi ngay khi ăn'])
