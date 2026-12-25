import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from people2 import *
people_run('/home/user/book/ch39/src/_raw/cast', dict(
    hien=(human, dict(age='adult', skin='#f4ccA4'.lower(), hair='bob', hair_col='#3e3040', top='uniform', top_col='#4a9ab0', top_col2='#ffd45c', bottom='pants', bottom_col='#4a6a94', shoes='#7a5a50', extras=('scarf','badge'))),
    kline=(human, dict(age='adult', skin='#f8d4b6', hair='curly', hair_col='#8a5a40', top='sweater', top_col='#e08a4c', top_col2='#fff2d8', bottom='pants', bottom_col='#5a7898', glasses='#4c4460', shoes='#7a5a50', extras=('collar',))),
    duvall=(human, dict(age='adult', skin='#f4ccac', hair='side', hair_col='#4c3c44', beard='moustache', top='shirt', top_col='#a8dcc4', top_col2='#3f8a7c', bottom='pants', bottom_col='#8a7a64', shoes='#5a4a5c', extras=('tie','belt','pocketpen'))),
    binh=(human, dict(age='adult', skin='#ecc094', hair='short', hair_col='#362c3a', top='vest', top_col='#fffaf0', top_col2='#f2a040', bottom='pants', bottom_col='#4f6c98', shoes='#7a5a50', extras=('badge','belt')))))
