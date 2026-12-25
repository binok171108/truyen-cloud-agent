import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from people2 import *
people_run('/home/user/book/ch38/src/_raw/cast', dict(
    kay=(human, dict(age='adult', skin='#f8d6be', hair='bob', hair_col='#5a4048', top='dress', top_col='#3f8f9c', top_col2='#fff6e4', bottom='skirt', bottom_col='#3f8f9c', shoes='#5a4458', extras=('whitecollar', 'belt'))),
    jean=(human, dict(age='adult', skin='#f8d2b6', hair='long', hair_col='#c08a54', top='shirt', top_col='#fff6e4', top_col2='#e8705c', bottom='skirt', bottom_col='#d8685c', shoes='#6a4a50', extras=('bowtie', 'collar'))),
    betty=(human, dict(age='adult', skin='#f4ccb0', hair='bun', hair_col='#9a5a40', top='dress', top_col='#8a78c0', top_col2='#ffe6a8', bottom='skirt', bottom_col='#8a78c0', shoes='#5a4458', glasses='#5a4a6c', extras=('scarf', 'belt'))),
    nora=(human, dict(age='adult', skin='#cf9a74', hair='braids', hair_col='#4a3a40', top='sweater', top_col=stripes('#f0a84c', '#fff0d0', 34, 1), top_col2='#fff0d0', bottom='pants', bottom_col='#4a72a4', shoes='#c8584c'))))
