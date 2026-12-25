import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from people2 import *
def fur(c0, c1): return lambda P, n: mix(c0, c1, ss(nz3(P*np.array([1,.5,1]), 60, 4, 2), -.3, .45))
people_run('/home/user/book/ch30/src/_raw/cast', dict(
    kiemlam=(human, dict(age='adult', skin='#f4c8a0', hair='bun', hair_col='#4c3a44', hat='police', hat_col='#5a8c68', top='uniform', top_col='#7ca878', top_col2='#fff0d0', bottom='pants', bottom_col='#5c7c8c', extras=('belt',))),
    bagiu=(human, dict(age='old', skin='#c08a62', hair='long', hair_col='#d4ccd0', top='tunic', top_col=fur('#a86a48','#e8b482'), bottom='pants', bottom_col='#c08a62', shoes='#a06c4c', extras=('sash',), top_col2='#f4dcb0')),
    bexua=(human, dict(age='kid', skin='#b87e58', hair='curly', hair_col='#5a4248', top='tunic', top_col=fur('#8c6e80','#d8bcb4'), bottom='pants', bottom_col='#b87e58', shoes='#9a684c')),
    chudeo=(human, dict(age='adult', skin='#e4b48c', hair='long', hair_col='#a86848', beard='full', top='tunic', top_col=fur('#9a6248','#dca070'), bottom='pants', bottom_col='#e4b48c', shoes='#8c6048', extras=('sash',), top_col2='#5a94a4'))))
