import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from people2 import *
people_run('/home/user/book/ch09/src/_raw/cast', dict(
    louisbe=(human, dict(age='kid', skin='#fbdcc4', hair='curly', hair_col='#b8885c', top='vest', top_col='#fffaf0', top_col2='#6f9fbc', bottom='shorts', bottom_col='#8a6f78', eye='#8d95a8')),
    louis=(human, dict(age='kid', skin='#fbdcc4', hair='curly', hair_col='#b8885c', top='uniform', top_col='#4a6ea4', top_col2='#fff4dc', bottom='pants', bottom_col='#5a6284', eye='#8d95a8', extras=('collar',))),
    bolouis=(human, dict(age='adult', skin='#f4cba8', hair='short', hair_col='#8a6048', beard='moustache', top='shirt', top_col='#fff4dc', hat='flatcap', hat_col='#7a8cb0', hat_col2='#b8785c', bottom='pants', bottom_col='#5f7894', extras=('apron',), stout=.94)),
    pignier=(human, dict(age='adult', skin='#f8d6bc', hair='side', hair_col='#6a5a60', top='coat', top_col='#6a5a92', top_col2='#fff4dc', bottom='pants', bottom_col='#8a90a8', glasses='#c89a48', extras=('bowtie',))),
    may=(human, dict(age='kid', skin='#fbdcc4', hair='bob', hair_col='#4a3c44', top='dress', top_col='#ffd267', top_col2='#ffffff', bottom='skirt', bottom_col='#ffd267', eye='#8d95a8', extras=('necklace',)))))
