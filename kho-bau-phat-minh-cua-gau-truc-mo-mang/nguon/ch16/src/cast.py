import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from people2 import *
people_run('/home/user/book/ch16/src/_raw/cast', dict(
    potts=(human, dict(age='adult', skin='#f6d0b2', hair='short', hair_col='#7a5648', hat='police', hat_col='#4c679c', top='uniform', top_col='#5474ac', top_col2='#f0c65a', bottom='pants', bottom_col='#4c679c', coat_len=.86, extras=('belt', 'badge'))),
    morgan=(human, dict(age='adult', skin='#a06c4c', hair='curly', hair_col='#3e3038', beard='moustache', top='vest', top_col='#fdf6e6', top_col2='#4a9088', bottom='pants', bottom_col='#8a7464', extras=('tie',))),
    codibo=(human, dict(age='adult', skin='#f8d8c0', hair='bun', hair_col='#8c5440', top='dress', top_col='#e87a84', top_col2='#fff2dc', bottom='skirt', bottom_col='#e87a84', extras=('sash',)))))
