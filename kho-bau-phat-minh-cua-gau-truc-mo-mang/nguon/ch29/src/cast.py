import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from people2 import *
people_run('/home/user/book/ch29/src/_raw/cast', dict(
    chapin=(human, dict(age='adult', skin='#f8d6bc', hair='side', hair_col='#8a6650', top='labcoat', top_col='#fbfcff', top_col2='#e8806a', bottom='pants', bottom_col='#6c80a8', glasses='#5c5470', extras=('tie',))),
    fuller=(human, dict(age='adult', skin='#f6ceb0', hair='short', hair_col='#54444c', beard='moustache', top='vest', top_col='#fffaf0', top_col2='#4f8aa0', bottom='pants', bottom_col='#8a7a6c', extras=('tie',))),
    pearson=(human, dict(age='adult', skin='#fadcc4', hair='curly', hair_col='#c89458', top='labcoat', top_col='#f4f8fb', top_col2='#4f9a78', bottom='pants', bottom_col='#5a7088', extras=('bowtie',))),
    codien=(human, dict(age='adult', skin='#f0c49c', hair='ponytail', hair_col='#3a3040', hat='flatcap', hat_col='#4f9a78', top='shirt', top_col='#ffe4a8', top_col2='#e8806a', bottom='pants', bottom_col='#4a78a0', extras=('braces','badge')))))
