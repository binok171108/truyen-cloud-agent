import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from people2 import *
people_run('/home/user/book/ch03/src/_raw/cast', dict(
    silver=(human, dict(age='adult', hair='side', hair_col='#8a6a58', top='labcoat', top_col='#fbfcff', top_col2='#7ab4ec', bottom='pants', bottom_col='#7484a8', glasses='#5c5470', extras=('tie',))),
    fry=(human, dict(age='adult', hair='short', hair_col='#5c4a50', top='robe', top_col='#8a4c70', top_col2='#fff4dc', bottom='robe', bottom_col='#8a4c70', glasses=None, extras=('collar',)))))
