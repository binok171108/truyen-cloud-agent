import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from people2 import *
people_run('/home/user/book/ch23/src/_raw/cast', dict(
    erik=(human, dict(age='adult', hair='side', hair_col='#c8945c', top='vest', top_col='#fffaf0', top_col2='#4f8a94', bottom='pants', bottom_col='#7a6a8c', extras=('tie', 'collar', 'pocketpen'))),
    cosua=(human, dict(age='adult', hair='bun', hair_col='#8a5a44', hat='beret', hat_col='#fffaf4', top='labcoat', top_col='#fbfcff', top_col2='#7cc0cc', bottom='pants', bottom_col='#6a94b4', extras=('collar',)))))
