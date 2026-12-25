import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from people2 import *
people_run('/home/user/book/ch15/src/_raw/cast', dict(
    wilbur=(human, dict(age='adult', skin='#f6d0b4', hair='short', hair_col='#8a6a58', hat='flatcap', hat_col='#7a8cae', top='coat', top_col='#5c7096', top_col2='#e8a04c', bottom='pants', bottom_col='#5c7096', coat_len=.9, extras=('tie', 'collar'))),
    orville=(human, dict(age='adult', skin='#f6d2b6', hair='side', hair_col='#6a4c44', beard='moustache', hat='flatcap', hat_col='#5a6f98', top='coat', top_col='#8a6a78', top_col2='#4a9aa8', bottom='pants', bottom_col='#6c6480', coat_len=.9, extras=('tie', 'collar'))),
    johnny=(human, dict(age='kid', skin='#f8d6bc', hair='curly', hair_col='#c8844c', top='sweater', top_col='#58a08c', top_col2='#f6e2b0', bottom='knickers', bottom_col='#8c7a6c', extras=('scarf',)))))
