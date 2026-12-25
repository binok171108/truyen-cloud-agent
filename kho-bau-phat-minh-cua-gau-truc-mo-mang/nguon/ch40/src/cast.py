import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from people2 import *
people_run('/home/user/book/ch40/src/_raw/cast', dict(
    bo=(human, dict(age='adult', skin='#f0c89c', hair='short', hair_col='#3a2e3a', top='sweater', top_col='#5aa48c', top_col2='#fff2d8', bottom='pants', bottom_col='#7a6c5c', shoes='#5a4a5c', glasses='#4c4460', extras=('collar',))),
    cooper=(human, dict(age='adult', skin='#f8d2b2', hair='curly', hair_col='#8a7470', top='coat', top_col='#a8643c', top_col2='#ffe2a8', bottom='pants', bottom_col='#6a5a50', shoes='#4c4658', extras=('tie','collar'), coat_len=.9)),
    engel=(human, dict(age='adult', skin='#f4ccac', hair='side', hair_col='#5c4038', top='vest', top_col='#fffaf0', top_col2='#4a7ca0', bottom='pants', bottom_col='#5c6484', shoes='#5a4a50', glasses='#5c4450', extras=('bowtie','collar','pocketpen'))),
    co=(human, dict(age='adult', skin='#e0ac84', hair='long', hair_col='#3c2c34', top='dress', top_col='#f2b040', top_col2='#fff2dc', bottom='skirt', bottom_col='#f2b040', shoes='#c85a48', extras=('scarf',)))))
