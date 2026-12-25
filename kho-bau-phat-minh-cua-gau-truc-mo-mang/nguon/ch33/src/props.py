import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
P = Props('/home/user/book/ch33/src/_raw/props')
INK = '#3e3a54'; GO = wood('#c89468', '#94644c'); GO2 = wood('#b07c5c', '#7c5248', axis=1); SAT = metal('#7c8ea8', '#c8d6e6', '#4c5a74'); BAC = metal('#aab8c8', '#f4faff', '#74869c')
# ── a · bảng nghiêng và ba con dấu khoai tây (chữ ĐỌC)
S50 = (-40, 0, 0)
def onb(x, y, t=0): return (x, .085+.766*y+.643*t, -.643*y+.766*t)    # trên mặt bảng: x, y dọc bảng, t ra ngoài
@P('bangin')
def f():
    b = [lo('bang', [(box(onb(0,.19,-.02), .40,.20,.016,.008,S50), '#5a9cb4'), (box(onb(0,.19,-.003), .37,.17,.006,.004,S50), '#fff8ea'), (box(onb(0,.0,.02), .40,.014,.03,.006,S50), '#c89468'), ([box((s*.30,.17,-.25), .02,.175,.018,.006,(-14,0,0)) for s in (-1,1)] + [box((s*.34,.04,.01), .02,.045,.02,.006) for s in (-1,1)], '#c89468'), ([box(onb(0,y,.004), .33,.004,.003,.001,S50) for y in (.06,.32)] + [box(onb(s*.33,.19,.004), .004,.134,.003,.001,S50) for s in (-1,1)], '#e8806a')], .5)]
    for n, t, k in (('inD','Đ',-1), ('inO','Ọ',0), ('inC','C',1)): b.append(lo(n, [], extra=[word(t, .29, .006, onb(k*.2,.19 if t != 'Ọ' else .175,.006), S50, '#c8506a')]))
    b.append(lo('nguoc', [], extra=[word(t, .29, .006, onb(k*.2,.19 if t != 'Ọ' else .175,.006), S50, '#c8506a', mirror=True) for t, k in (('Đ',-1), ('Ọ',0), ('C',1))])); return b
def dau(t, c):   # nửa củ khoai: mặt cắt quay ra +z, chữ nổi
    def g(mir): return word(t, .15, .018, (0,0,.006), col='#d86a7c', mirror=mir)
    body = sculpt('khoai', [([ell((0,0,-.074), .086,.080,.066), cyl((0,0,-.074), (0,0,-.001), .084,.080)], lambda P, n: np.where((P[:,2] > -.006)[:,None], hexrgb('#fff0c4'), mix('#c8945c', '#e8bc80', ss(nz3(P, 40)+n[:,1]*.5, -.4, .7))))], .0062, tris_max=700)
    return [body, lo('xuoi', [], extra=[g(False)]), lo('nguoc', [], extra=[g(True)])]
P('dauD')(lambda: dau('Đ', 0)); P('dauO')(lambda: dau('Ọ', 0)); P('dauC')(lambda: dau('C', 0))
# ── b · khay sắt, ba chữ đất nung, tờ giấy, khay chữ kim loại
def glyph(k, s=1.0, z=.03, t=.009, x=0):   # nét chữ: son (núi) · mộc (cây) · nhật (mặt trời)
    q = lambda cx, cy, hx, hy, r=0: box((x+cx*s, cy*s, z), hx*s, hy*s, t*(1+.05*((cx*97+cy*53+r) % 1)+(.06 if hx > hy else 0)), .002, (0,0,r))
    if k == 'son': return [q(0,.008,.008,.052), q(-.042,-.012,.008,.032), q(.042,-.012,.008,.032), q(0,-.044,.05,.008)]
    if k == 'moc': return [q(0,0,.008,.056), q(0,.022,.052,.008), q(-.026,-.012,.007,.034,-38), q(.026,-.012,.007,.034,38)]
    return [q(-.034,0,.008,.052), q(.034,0,.008,.052), q(0,.045,.036,.008), q(0,-.045,.036,.008), q(0,0,.03,.007)]
for nm, k in (('chuson','son'), ('chumoc','moc'), ('chunhat','nhat')):
    P(nm)(lambda k=k: skin('vien', [(box((0,0,0), .075,.078,.028,.012), speck('#e8aa7c', '#d08c64', 40, .3))], .0055, 420, extra=[lo('g', [(glyph(k, 1.0, .031), '#a85a44')], .4)]))
L52 = (-52, 0, 0); nk = lambda x, y, t: (x, .15+.616*y+.788*t, -.788*y+.616*t)
@P('khaychu')
def f(): return lo('khay', [(box(nk(0,0,-.012), .345,.125,.012,.006,L52), SAT), ([box(nk(0,s*.118,.012), .345,.011,.026,.005,L52) for s in (-1,1)] + [box(nk(s*.335,0,.012), .011,.125,.026,.005,L52) for s in (-1,1)], SAT), (box(nk(0,0,.004), .32,.105,.006,.003,L52), '#f0c878'), ([box((s*.27,.04,.06), .02,.05,.02,.005) for s in (-1,1)] + [box((s*.27,.11,-.09), .02,.12,.02,.005) for s in (-1,1)] + [box((0,.02,-.01), .30,.012,.10,.005)], '#a8785c')], .5)
@P('giayin')
def f(): return [lo('giay', [(box((0,0,0), .33,.13,.005,.002), '#fff8e4')], .5), lo('chu', [(glyph('son', 1.25, .007, .003, -.2)+glyph('moc', 1.25, .007, .003)+glyph('nhat', 1.25, .007, .003, .2), INK)], .5)]
@P('khaydong')
def f(): return lo('khay', [(box((0,0,0), .19,.012,.13,.006), '#8a5c4c'), ([box((0,.02,s*.124), .19,.022,.008,.004) for s in (-1,1)] + [box((s*.184,.02,0), .008,.022,.13,.004) for s in (-1,1)], '#a8705c'), ([box((-.126+.084*k,.032,-.07+.075*r), .033,.022,.030,.006) for k in range(4) for r in range(3)], metal('#e0a648', '#fff0b8', '#a06c38')), ([box((-.126+.084*k+dx,.056,-.07+.075*r+dz), hx,.004,hz,.001) for k in range(4) for r in range(3) for dx,dz,hx,hz in (((0,0,.004,.02),(0,-.006,.02,.004),(0,.012,.014,.004)) if (k+r)%2 else ((-.012,0,.004,.018),(.012,0,.004,.018),(0,-.015,.014,.004)))], '#8a5a34')], .5)
# ── c · máy in, bông mực, khuôn đúc, tờ in
def page(put, mir=False, ink=INK, ini='#d8604c', t=.004):   # một trang: chữ SÁCH, chữ hoa màu, hai cột; put(x, y) -> (điểm, góc nghiêng)
    s = -1 if mir else 1; rot = put(0,0)[1]; B = lambda x, y, hx, hy: box(put(s*x, y)[0], hx, hy, t, .001, rot)
    txt = [B(-.075+cx-.066*(1-w)*0, y, .064*w, .0062) for cx in (0,.15) for k, (y, w) in enumerate([(-.005-.026*k, 1 if k % 4 != 3 else .7) for k in range(7)]) if not (cx == 0 and k < 3)] + [B(-.035, -.005-.026*k, .026, .0062) for k in range(3)]
    return [word('SÁCH', .15, t*2, put(0,.105)[0], rot, ink, mirror=mir), lo('d', [(txt, ink), ([B(-.108,-.031,.028,.034)], ini or ink)], .3)]
up = lambda y0, z: (lambda x, y: ((x, y0+y, z), (0,0,0)))
flatp = lambda yy, z0: (lambda x, y: ((x, yy, z0-y), (-90,0,0)))
@P('mayin', elev=10, azim=-20)
def f():
    W1 = wood('#c08a64', '#8e604c', axis=1); W2 = wood('#c08a64', '#8e604c'); D_ = '#8a5848'
    khung = lo('khung', [([box((s*.46,.86,0), .055,.86,.075,.012) for s in (-1,1)], W1), ([box((0,1.68,0), .57,.07,.10,.014), box((0,1.40,0), .42,.09,.095,.012), box((0,.50,0), .42,.05,.08,.01)] + [box((s*.46,.035,.02), .085,.035,.22,.012) for s in (-1,1)], W2), ([box((s*.46,1.755,0), .075,.02,.095,.008) for s in (-1,1)] + [box((0,1.40,.098), .13,.075,.012,.006)], '#4a90a8'), ([ell((s*.46,1.40,.078), .022,.022,.012) for s in (-1,1)] + [ell((s*.46,.50,.078), .022,.022,.012) for s in (-1,1)] + [ell((s*.1,1.40,.112), .014,.014,.008) for s in (-1,1)], '#f0c65a'),
        ([box((s*.17,.585,.30), .028,.026,.62,.008) for s in (-1,1)], GO), ([box((s*.17,.29,.86), .032,.28,.032,.008) for s in (-1,1)] + [box((0,.20,.86), .17,.025,.022,.006)], D_), ([box((s*.17,.29,-.24), .032,.28,.032,.008) for s in (-1,1)], D_)], .6)
    don = lo('don', [(cyl((0,.97,0), (0,1.60,0), .038), SAT), ([cyl((0,.99+.05*k,0), (0,1.012+.05*k,0), .052) for k in range(12)], BAC), (ell((0,1.17,0), .082,.066,.082), GO), (cap((0,1.17,0), (.30,1.17,.55), .026,.020), W2), (ell((.305,1.17,.56), .036,.036,.036), '#e8705c')], .55, pivot=(0,1.17,0))
    ep = lo('ep', [(box((0,.905,0), .235,.036,.225,.010), W2), (box((0,.868,0), .225,.008,.215,.004), BAC), (box((0,.955,0), .075,.022,.075,.008), D_), ([cap((s*.20,.94,s2*.19), (s*.06,.975,s2*.06), .008) for s in (-1,1) for s2 in (-1,1)], '#c8b48c')], .5, pivot=(0,.9,0))
    F0 = flatp(.700, 0)
    ban = lo('ban', [(box((0,.635,0), .235,.024,.285,.008), GO), (box((0,.672,0), .185,.018,.235,.004), SAT), ([box((s*.205,.674,0), .018,.022,.255,.004) for s in (-1,1)] + [box((0,.674,s*.245), .205,.022,.016,.004) for s in (-1,1)], '#c89468'), ([ell((s*.22,.66,.292), .014,.014,.01) for s in (-1,1)], '#f0c65a')], .5, pivot=(0,.635,0), extra=page(F0, True, '#dfe8f2', None, .007))
    muc = lo('muc', [], extra=page(flatp(.7025, 0), True, INK, None, .008), pivot=(0,.7,0))
    H = (0,.705,-.262); U = up(H[1]+.26, H[2]+.012)
    tam = lo('tam', [(box((0,H[1]+.26,H[2]), .185,.245,.006,.002), '#fff6e0'), ([box((s*.196,H[1]+.26,H[2]), .012,.262,.011,.004) for s in (-1,1)] + [box((0,H[1]+q,H[2]), .205,.012,.011,.004) for q in (.006,.515)], '#a8705c')], .4, pivot=H)
    inn = lo('in', [], extra=page(U), pivot=H); return [khung, don, ep, ban, muc, tam, inn]
@P('to')
def f(): return lo('to', [(box((0,0,0), .17,.225,.005,.002), '#fff6e0'), ([box((s*.12,.222,.002), .012,.032,.014,.004) for s in (-1,1)], '#c89468')], .4, extra=page(up(0, .008)))
@P('quabong')
def f(): return sculpt('bong', [(ell((0,0,0), .095,.062,.095), lambda P, n: mix(mix('#8a5c4c', '#c08a6c', ss(n[:,1], -.2, .8)), INK, ss(-P[:,1], .012, .024))), (ring((0,.052,0), .038,.012), '#e8c48c'), (cap((0,.05,0), (0,.15,0), .022,.018), GO), (ell((0,.168,0), .030,.026,.030), '#e8705c')], .0062, tris_max=1300)
@P('khuon')
def f():
    half = lambda s: lo('trai' if s < 0 else 'phai', [(box((s*.058,.085,0), .054,.075,.065,.010), GO), (box((s*.018,.085,.004), .016,.080,.066,.004), BAC), ([box((s*.075,.085,.066), .024,.05,.005,.003)], '#4a90a8'), (ell((s*.112,.085,0), .022,.026,.026), '#e8705c'), (box((s*.058,.006,0), .056,.007,.07,.003), '#8a5848')], .5, pivot=(s*.05,.08,0))
    con = lo('con', [(box((0,.095,.0), .040,.052,.058,.006), metal('#b8c6d6', '#ffffff', '#7c8ea6')), (box((0,.05,-.0), .036,.008,.05,.003), '#7c8ea6')], .5, pivot=(0,.09,0), extra=[word('G', .085, .02, (0,.098,.060), col='#6a7c98', mirror=True)]); return [half(-1), half(1), con]
P.run()
