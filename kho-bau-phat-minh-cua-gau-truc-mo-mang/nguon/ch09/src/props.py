import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch09/src/_raw/props')
PAPER = lambda a, b: grad('#f0e4c8', '#fffaf0', a, b)
CELL = {'A': (1,), 'B': (1, 2), 'C': (1, 4)}   # Braille: 1-2-3 xuống cột trái, 4-5-6 xuống cột phải
def dot(n, dx, dy): return ((-1 if n < 4 else 1)*dx, (1-(n-1) % 3)*dy)
@P('sachphang')
def f():   # open book with flat printed pages
    pg = [box((s*.13, .028, 0), .122, .018, .095, .012, (0, 0, -s*6)) for s in (-1, 1)]
    return sculpt('sach', [(box((0,.008,0), .265,.008,.108,.007), '#7a6cc0'), (pg, PAPER(0,.05)), ([box((s*.13, .048+.0, -.06+.024*k), .085-.02*((k+(s > 0)) % 3 == 0),.0022,.004,.002,(0,0,-s*6)) for s in (-1,1) for k in range(6)], '#9a8c9c')], .0052, tris_max=2000)
@P('sachnoi')
def f():   # present-day Braille book: rows of real little domes (letters a b c d e)
    let = {'a': (1,), 'b': (1,2), 'c': (1,4), 'd': (1,4,5), 'e': (1,5)}; ds = []
    for s in (-1, 1):
        for j in range(2):
            for i, ch in enumerate(('abcd', 'cade')[j]):
                for n in let[ch]: dx, dy = dot(n, .0115, .021); x = s*.13+(i-1.5)*.052+dx; ds.append(ball((x, .0455-.105*(abs(x)-.13), -.04+j*.076-dy), .0095))
    pg = [box((s*.13, .028, 0), .122, .018, .095, .012, (0, 0, -s*6)) for s in (-1, 1)]
    return sculpt('sach', [(box((0,.008,0), .265,.008,.108,.007), '#e0794f'), (pg, PAPER(0,.05)), (ds, '#4a7cc0')], .0034, tris_max=5200, clay_amp=.0004)
@P('banchu')
def f():   # upholstery nails on a leather-edged board: capital L that fingers can follow
    return [sculpt('van', [(box((0,.0,0), .2,.24,.016,.014), wood('#e0b482', '#b88a60', 30, 1)), ([cap((q*.12,.04,-.015), (q*.12,-.23,-.13), .014) for q in (-1,1)], '#a07a5c'), ([box((s*.195,0,.004), .014,.236,.02,.008) for s in (-1,1)] + [box((0,s*.232,.004), .2,.014,.02,.008) for s in (-1,1)], '#4a88a6')], .006, tris_max=1100)] + \
        [sculpt(f'd{k+1}', [(ell((x,y,.02), .026,.026,.018), metal('#e8b84a', '#fff4c0', '#b07c3c'))], .0032, tris_max=260, pivot=(x,y,.02), clay_amp=.0003) for k, (x, y) in enumerate(((-.075,.15), (-.075,.075), (-.075,.0), (-.075,-.075), (-.075,-.15), (.0,-.15), (.075,-.15)))]
@P('bua')
def f(): return sculpt('bua', [(cap((0,-.11,0), (0,.1,0), .013, .011), wood('#d8a878', '#a87a58', 60, 1)), (cap((-.045,.11,0), (.045,.11,0), .021), IRON), (cyl((-.066,.11,0), (-.044,.11,0), .026), IRON)], .004, tris_max=900)
@P('damui')
def f():   # rolled leather and awl-free tools: spool, wax, strap
    return sculpt('da', [(cap((-.11,.05,0), (.11,.05,0), .05), '#b8705a'), (ring((.112,.05,0), .03,.008,axis='x'), '#8a4f48'), (box((.0,.008,.08), .11,.008,.05,.006), '#c88468'), (cyl((.2,0,.03), (.2,.09,.03), .032), '#f0d8a4'), ([cyl((.2,y,.03), (.2,y+.014,.03), .042) for y in (0,.084)], '#c49464')], .0056, tris_max=1500)
GL = {'M': [((-.05,-.06),(-.05,.06)), ((-.05,.06),(0,-.01)), ((0,-.01),(.05,.06)), ((.05,.06),(.05,-.06))], 'E': [((-.035,-.06),(-.035,.06)), ((-.035,.06),(.04,.06)), ((-.035,0),(.025,0)), ((-.035,-.06),(.04,-.06))], 'A': [((-.05,-.06),(0,.06)), ((0,.06),(.05,-.06)), ((-.025,-.015),(.025,-.015))], 'B': [((-.04,-.06),(-.04,.06)), ((-.04,.06),(.02,.055)), ((.02,.055),(.032,.03)), ((.032,.03),(.015,.003)), ((-.04,.003),(.02,.0)), ((.02,0),(.04,-.03)), ((.04,-.03),(.02,-.06)), ((.02,-.06),(-.04,-.06))], 'C': [((.04,.042),(.01,.06)), ((.01,.06),(-.03,.045)), ((-.03,.045),(-.045,0)), ((-.045,0),(-.03,-.045)), ((-.03,-.045),(.01,-.06)), ((.01,-.06),(.04,-.042))]}
def glyph(ch, x, y, z, s=1.0, r=.01): return [cap((x+a[0]*s, y+a[1]*s, z), (x+b[0]*s, y+b[1]*s, z), r) for a, b in GL[ch]]
@P('sachto')
def f():   # heavy old book, one huge embossed ordinary letter per page, standing half open on a rest
    a = (-18, 0, 0); R = rotm(a)
    def tr(pr): return pr
    return sculpt('sach', [(box((0,.03,-.06), .3,.03,.12,.012), wood('#b8865e', '#7a5a50', 40)), (box((0,.27,-.05), .33,.215,.02,.012,a), '#5f7cae'), ([box((s*.158,.275,-.018), .148,.195,.02,.012,(-18,s*5,0)) for s in (-1,1)], PAPER(.1,.4)), ([dict(p) for p in sum([[cap(tuple(np.array((0,.275,-.018))+R@np.array((x+a_[0]*2.0, a_[1]*2.0, .03))), tuple(np.array((0,.275,-.018))+R@np.array((x+b_[0]*2.0, b_[1]*2.0, .03))), .014) for a_, b_ in GL[ch]] for ch, x in (('A', -.16), ('B', .155))], [])], '#d8b888')], .0065, tris_max=3600)
@P('bang12')
def f():   # 12-dot cell card, too tall for one fingertip
    return sculpt('bang', [(box((0,.17,0), .095,.17,.01,.01), PAPER(0,.34)), (box((0,.012,0), .11,.012,.05,.008), '#8a78b8'), ([ell((x,.045+.05*k,.011), .0135,.0135,.01) for x in (-.034,.034) for k in range(6)], '#c8705c')], .0045, tris_max=1900)
CX = (-.3, 0., .3)
@P('bangchu')
def f():   # big classroom board, three cells: A B C. Holes stay visible, raised pegs are separate nodes
    H = .37; parts = [(box((0,H,0), .47,.24,.016,.014), lambda P, n: mix('#4f94a4', '#7cc0c4', ss(P[:,1], .15, .6))), ([box((s*.465,H,.004), .02,.245,.024,.01) for s in (-1,1)] + [box((0,H+s*.24,.004), .48,.02,.024,.01) for s in (-1,1)], wood('#d8a878', '#a87a58', 30)), ([box((x,H-.045,.017), .095,.145,.006,.02) for x in CX], '#fff6e0'), ([ell((x+dot(n,.043,.086)[0], H-.045+dot(n,.043,.086)[1], .0225), .019,.019,.004) for x in CX for n in range(1,7)], '#c8c0b4'),
        ([cap((s*.32,.15,-.01), (s*.4,.0,.06), .018) for s in (-1,1)] + [cap((0,.2,-.02), (0,0,-.17), .018)], '#a07a5c'), (sum([glyph(c, x, H+.16, .022, .72, .0095) for c, x in zip('ABC', CX)], []), '#fff6e0')]
    out = [sculpt('bang', parts, .0058, tris_max=4600)]
    for c, x in zip('ABC', CX):
        for n in CELL[c]: dx, dy = dot(n, .043, .086); out.append(sculpt(f'{c}{n}', [(ell((x+dx, H-.045+dy, .026), .029,.029,.022), lambda P, nn: mix('#d8604c', '#ffb49c', ss(nn[:,1]*.6+nn[:,2]*.4, -.1, .95)))], .0034, tris_max=300, pivot=(x+dx, H-.045+dy, .026), clay_amp=.0003))
    return out
@P('bangviet')
def f():   # writing slate, two halves wide: the sheet starts on the right (dents seen from the back, written right to left) and turns over the middle: raised dots, read left to right
    cells = [(i, j, CELL[c]) for j, row in enumerate(('ABCA', 'CBAC')) for i, c in enumerate(row)]; y = .05
    pos = [(-(-.3+i*.075+dot(n, .0165, 0)[0]), -.045+j*.105-dot(n, 0, .029)[1]) for i, j, L in cells for n in L]   # x is mirrored here, right after the turn
    return [sculpt('de', [(box((0,.012,0), .385,.012,.155,.01), wood('#c89468', '#93694f', 24)), ([box((s*.19,.03,q*.138), .18,.008,.01,.004) for s in (-1,1) for q in (-1,1)], BRASS), (cap((0,.03,-.13), (0,.03,.13), .009), BRASS)], .0066, tris_max=1500),
            sculpt('giay', [(box((.187,y,0), .172,.0058,.122,.005), '#fffaf0'), ([ball((x, y-.0045, z), .0125) for x, z in pos], '#4a7cc0'), ([lathe([(0,.0), (.0085,.0), (.0085,.0022), (0,.0022)], (x, y+.0052, z)) for x, z in pos], '#b8a898')], .0034, tris_max=5200, pivot=(0,y,0), clay_amp=.0003)]
@P('dui')
def f(): return sculpt('dui', [(lathe(curve([(0,0), (.02,.0), (.026,.02), (.02,.045), (.01,.055), (0,.055)], 3), (0,.02,0)), wood('#c8705c', '#93504a', 70, 1)), (cap((0,.022,0), (0,-.03,0), .0055,.0048), STEEL)], .0028, tris_max=800)
@P('gaytrang')
def f(): return sculpt('gay', [(cap((0,.03,0), (0,.62,0), .0105), lambda P, n: mix('#fbfbf8', '#e4574c', ss(.09-P[:,1], 0, .01))), (cap((0,.6,0), (0,.71,0), .016), '#4a4a68'), (ball((0,.018,0), .017), '#f4f4f0')], .0044, tris_max=800)
P.run()
