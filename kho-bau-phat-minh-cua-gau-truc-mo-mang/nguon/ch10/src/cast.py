import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from people2 import *
import people2 as people
_b = people.Figure.build
def build(F, *a, **k):   # Dominican friars: white habit, dark cloak over the shoulders and back, hood folded behind the neck
    if F.name in ('tusi', 'thaysandro'):
        C = lambda P, n: mix('#3f4c6c', '#5a6a8e', ss(n[:, 1]*.6+n[:, 2]*.3, -.4, .8)); w = 1.1 if F.name == 'tusi' else 1.0
        F.part('spine', [ell((0, .306, -.006), .083*w, .024, .058), ell((0, .21, -.044), .083*w, .12, .03), ell((0, .125, -.05), .088*w, .09, .03)], C); F.part('spine', [ell((0, .33, -.058), .058, .026, .036), cap((-.05, .318, .02), (.05, .318, .02), .014)], C)
    return _b(F, *a, **k)
people.Figure.build = build
people_run('/home/user/book/ch10/src/_raw/cast', dict(
    thokinh=(human, dict(age='adult', skin='#f0c8a4', hair='curly', hair_col='#6e4a42', beard='moustache', hat='beret', hat_col='#3f86a4', top='tunic', top_col='#5f98bc', top_col2='#f6d08a', bottom='pants', bottom_col='#7a6a94', extras=('apron',), stout=1.12)),
    tusi=(human, dict(age='old', skin='#f6d4b8', hair='bald', hair_col='#e8e2da', beard='white-full', top='tunic', top_col='#fdf8ec', top_col2='#e8dcc8', bottom='robe', bottom_col='#fbf7ec', extras=('belt',), stout=1.1)),
    thaysandro=(human, dict(age='adult', skin='#f2caa6', hair='bald', hair_col='#8a5e48', top='tunic', top_col='#fdf8ec', top_col2='#e8dcc8', bottom='robe', bottom_col='#fbf7ec', extras=('belt',)))))
