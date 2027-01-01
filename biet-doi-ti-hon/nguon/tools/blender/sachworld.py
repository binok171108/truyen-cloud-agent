"""the stand of the Old Book, the low bench for the word tiles and the marks giasach / kechu / chau (scene 5 of every chapter)"""
from worldlib import *
def gia_sach(W, GX, GZ=-1.55, wood_=('#b8845c', '#8a5c4c'), top='#c89468', bench='#d8ac7c', guong=False, kieu='go'):
    """kieu: go = wooden easel · da = two stone blocks · tre = bamboo legs · cot = one carved post.   guong=True: the tree stands left instead of right"""
    wd = lambda P, n: mix(wood_[0], wood_[1], ss(np.sin(P[:,1]*60+np.sin(P[:,0]*9)*2), -.3, .9)*.5)
    if kieu == 'da':
        for s in (-1, 1): W.box((GX+s*.48,.20,GZ), (.30,.40,.34), '#d4d8dc', 'stone', 'stonewall'); W.box((GX+s*.48,.41,GZ), (.36,.05,.40), '#e4e4dc', 'stone')
        W.add([cap((GX+s*.46,.42,GZ+.10), (GX+s*.42,1.16,GZ-.16), .034) for s in (-1,1)], wd, 'wood', res=.42)
    elif kieu == 'cot': W.cyl((GX,0,GZ-.02), .30, .07, top, prof='wood'); W.cyl((GX,.05,GZ-.02), .10, .40, wood_[0], prof='wood', r2=.075); W.add([cap((GX+s*.10,.38,GZ), (GX+s*.52,.43,GZ+.06), .04, .03) for s in (-1,1)]+[cap((GX,.40,GZ-.06), (GX,1.12,GZ-.20), .04)], wd, 'wood', res=.42)
    else:
        r = .030 if kieu == 'tre' else .035; W.add([cap((GX+s*.50,0,GZ+.16), (GX+s*.42,1.16,GZ-.16), r) for s in (-1,1)]+[cap((GX,0,GZ-.52), (GX,1.10,GZ-.18), r-.003), cap((GX-.48,.26,GZ+.10), (GX+.48,.26,GZ+.10), r-.011)], (lambda P, n: mix('#c8c06c', '#8fae5c', ss(np.sin(P[:,1]*26), .7, 1))) if kieu == 'tre' else wd, 'wood', res=.42)
    W.box((GX,.425,GZ+.115), (1.44,.05,.17), top); W.box((GX,.455,GZ+.195), (1.44,.06,.03), wood_[0]); W.box((GX,.84,GZ-.055), (1.46,.80,.04), top, 'wood', rot=(-18,0,0))
    W.block(GX, GZ-.10, .72, .30); W.clear(GX-.8, GX+.8, GZ-.6, GZ+.3); W.mark('giasach', GX, .855, GZ+.0)
    W.box((GX-.02,.19,GZ+.78), (1.34,.10,.30), bench); [W.box((GX+s*.52-.02,.07,GZ+.78), (.10,.14,.24), wood_[1]) for s in (-1,1)]; W.block(GX-.02, GZ+.78, .67, .15); W.clear(GX-.74,GX+.74,GZ+.6,GZ+.98); W.mark('kechu', GX-.02, .242, GZ+.78)
    k = -1 if guong else 1; x = GX+k*1.40; W.mark('chau', x, .02, GZ-.20); W.block(x, GZ-.20, .30); W.clear(x-.35, x+.35, GZ-.55, GZ+.15)
