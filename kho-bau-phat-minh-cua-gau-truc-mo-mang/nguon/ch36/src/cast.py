import sys, inspect; sys.path.insert(0, '/home/user/book/tools/blender')
import people2
from people2 import *
# mũ chóp cao năm 1817: thêm một kiểu mũ vào người mẫu dùng chung (chỉ trong chương này)
TOP = """    elif hat == 'top':
        F.part('head', [ell((0, hy + .068*f, -.004*f), .144*f, .010*f, .138*f), cyl((0, hy + .066*f, -.004*f), (0, hy + .186*f, -.004*f), .096*f, .102*f), ell((0, hy + .186*f, -.004*f), .102*f, .008*f, .102*f)], hat_col); F.part('head', [cyl((0, hy + .074*f, -.004*f), (0, hy + .100*f, -.004*f), .1005*f, .1015*f)], hat_col2)
    elif hat == 'skull':"""
src = inspect.getsource(people2.human).replace("    elif hat == 'skull':", TOP).replace("under = hat in ('chef',", "under = hat in ('top', 'chef',"); assert TOP in src
exec(src, people2.__dict__); human = people2.human
people_run('/home/user/book/ch36/src/_raw/cast', dict(
    drais=(human, dict(age='adult', skin='#f8d4b8', hair='side', hair_col='#8a6048', hat='top', hat_col='#4c5c8c', hat_col2='#f2c45c', top='coat', coat_len=.8, top_col='#4f9080', top_col2='#fff4dc', bottom='pants', bottom_col='#f0e2c4', shoes='#5a4a58', extras=('bowtie', 'whitecollar'))),
    starley=(human, dict(age='adult', skin='#f4ccae', hair='side', hair_col='#6e5248', beard='moustache', top='vest', top_col='#fff6e6', top_col2='#4a7cae', hat_col2='#c89468', bottom='pants', bottom_col='#6a7898', shoes='#5a4650', extras=('apron',))),
    rose=(human, dict(age='adult', skin='#f8d2b8', hair='bun', hair_col='#b86a42', hat='straw', hat_col='#4a94a8', top='dress', top_col='#9a80cc', top_col2='#fff2dc', bottom='skirt', bottom_col='#9a80cc', shoes='#6a4a50', extras=('whitecollar', 'belt')))))
