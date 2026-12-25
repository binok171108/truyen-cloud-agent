import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from people2 import *
people_run('/home/user/book/ch37/src/_raw/cast', dict(
    bell=(human, dict(age='adult', skin='#f6ceb0', hair='side', hair_col='#4c3f48', beard='full', top='coat', coat_len=.8, top_col='#5a6a9c', top_col2='#fff6e4', bottom='pants', bottom_col='#6a6480', shoes='#4a4050', extras=('bowtie', 'whitecollar'))),
    watson=(human, dict(age='adult', skin='#f8d6bc', hair='short', hair_col='#a8703c', top='vest', top_col='#fff8ea', top_col2='#4f9484', hat_col2='#c89468', bottom='pants', bottom_col='#8a7460', shoes='#5a4650', extras=('tie',))),
    emma=(human, dict(age='adult', skin='#f8d4ba', hair='bun', hair_col='#6a4538', top='dress', top_col=stripes('#4a94b4', '#8cc4d8', 60, 0), top_col2='#fff6e4', bottom='skirt', bottom_col='#4a94b4', shoes='#5a4458', extras=('whitecollar', 'sash')))))
