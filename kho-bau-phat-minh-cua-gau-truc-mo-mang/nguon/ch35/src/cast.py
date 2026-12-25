import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from people2 import *
people_run('/home/user/book/ch35/src/_raw/cast', dict(
    robert=(human, dict(age='adult', skin='#fbdcc2', hair='side', hair_col='#8a5a40', top='coat', top_col='#5a7c5c', top_col2='#f4e2b8', bottom='pants', bottom_col='#8a7a94', extras=('bowtie',), coat_len=.75)),
    george=(human, dict(age='old', skin='#f6d0b4', hair='short', hair_col='#e4dcd8', hat='bowler', hat_col='#4a4458', hat_col2='#c8584c', top='coat', top_col='#4a6c94', top_col2='#fffaf0', bottom='pants', bottom_col='#7a7084', extras=('scarf',))),
    truongtau=(human, dict(age='adult', skin='#f8d2ac', hair='bun', hair_col='#3c343e', hat='police', hat_col='#c8504a', top='uniform', top_col='#3f7ca8', top_col2='#f2c45c', bottom='skirt', bottom_col='#3a5c88', extras=('tie', 'badge')))))
