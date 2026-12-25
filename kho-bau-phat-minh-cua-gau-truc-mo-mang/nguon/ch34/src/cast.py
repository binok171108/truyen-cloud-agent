import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from people2 import *
people_run('/home/user/book/ch34/src/_raw/cast', dict(
    yta=(human, dict(age='adult', skin='#fbdcbc', hair='bun', hair_col='#40363e', top='labcoat', top_col='#fdfdf8', top_col2='#7cc4cc', bottom='pants', bottom_col='#7cc4cc', extras=('badge',))),
    jenner=(human, dict(age='adult', skin='#f8d6bc', hair='wig', hair_col='#d8d0cc', top='coat', top_col='#3f6f94', top_col2='#f4e2b8', bottom='knickers', bottom_col='#e4d2ac', shoes='#5a4650', extras=('scarf',))),
    sarah=(human, dict(age='adult', skin='#fbd8c0', hair='braids', hair_col='#c8803c', hat='bandana', hat_col='#fffaf0', hat_col2='#fdf6e8', top='dress', top_col='#5f9cc0', top_col2='#fffaf0', bottom='skirt', bottom_col='#5f9cc0', extras=('apron',))),
    james=(human, dict(age='kid', skin='#fbdcc6', hair='curly', hair_col='#e0b060', top='vest', top_col='#c8785c', top_col2='#fffaf0', bottom='knickers', bottom_col='#8a7a64', shoes='#6e5648')),
    canbo=(human, dict(age='adult', skin='#9c6648', hair='curly', hair_col='#3a2c34', hat='band', hat_col='#f2b84c', top='vest', top_col='#3f94b0', top_col2='#fffaf0', bottom='pants', bottom_col='#d8b888', extras=('badge', 'belt')))))
