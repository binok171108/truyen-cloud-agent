import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch10/src/_raw/props')
INKC = '#4a4468'; RIM = wood('#b87848', '#7a5040', 70)
def T(p, ang, piv=(0, 0, 0)):   # tilt a point of a flat page by ang about x through piv
    a = math.radians(ang); y, z = p[1]-piv[1], p[2]-piv[2]; return (p[0], piv[1]+y*math.cos(a)-z*math.sin(a), piv[2]+y*math.sin(a)+z*math.cos(a))
GL = dict(A=[[(-.32,0), (0,1)], [(0,1), (.32,0)], [(-.18,.36), (.18,.36)]], B=[[(-.24,0), (-.24,1)], [(-.24,1), (.1,.96), (.2,.76), (.08,.55), (-.24,.52)], [(-.24,.52), (.14,.48), (.26,.26), (.12,.03), (-.24,0)]],
          C=[[(.28,.84), (.08,1), (-.16,.92), (-.28,.5), (-.16,.08), (.08,0), (.28,.16)]], M=[[(-.36,0), (-.3,1), (0,.35), (.3,1), (.36,0)]], O=[[(math.cos(t)*.3, .5+math.sin(t)*.5) for t in np.linspace(0, 6.283, 11)]], E=[[(.22,1), (-.22,1), (-.22,0), (.22,0)], [(-.22,.52), (.14,.52)]], S=[[(.24,.86), (.02,1), (-.2,.86), (-.16,.62), (.12,.44), (.22,.2), (0,0), (-.24,.14)]])
def glyph(ch, cx, cy, h, z, r, ang=0, piv=(0, 0, 0)):
    out = []
    for st in GL[ch]:
        q = [T((cx+x*h, cy+y*h, z), ang, piv) for x, y in st]; out += [cap(a, b, r) for a, b in zip(q[:-1], q[1:])]
    return out
def rim(cx, cy, z, R, r, n=26): return ring((cx, cy, z), R, r, axis='z', n=n)
def disc(cx, cy, z, R, t): return ell((cx, cy, z), R, R, t)
# ── khu a
@P('sachchuot')
def f():   # picture book held in both arms, letters look at the camera
    return [sculpt('bia', [(box((0,.0,-.012), .175,.115,.008,.006), '#4a94b8'), ([box((s*.084,.004,.002), .08,.105,.011,.01,(0,s*8,0)) for s in (-1,1)], grad('#fbeccb','#fffdf4',-.1,.1))], .0052, tris_max=1300),
            sculpt('chu', [(glyph('A',-.1,.012,.07,.0155,.0062), '#e0644c'), (glyph('B',-.055,-.072,.05,.0165,.006), '#4a88b8'), ([box((.085,.06-.03*k,.0145), .055-.01*(k%2),.005,.003,.002,(0,8,0)) for k in range(5)], INKC)], .0034, tris_max=1200, clay_amp=.0005)]
@P('kinhtim')
def f():   # Mole's own round glasses (today's kind, with ear pieces)
    s = [rim(x,0,0,.052,.0085) for x in (-.062,.062)] + [tube([(-.014,.012,0), (0,.02,.004), (.014,.012,0)], .007)] + [tube([(x*1.0,.006,-.002), (x*1.14,.006,-.07), (x*1.12,-.012,-.12)], .006) for x in (-.115,.115)]
    return [sculpt('gong', [(s, '#e86a5c')], .0038, tris_max=1700), sculpt('glass', [([disc(x,0,0,.05,.004) for x in (-.062,.062)], '#bfe8fa')], .0035, tris_max=500, clay_amp=0)]
@P('canhcua')
def f():   # two shutters over the reading room window
    def sh(s, n):
        x0 = s*.235; return sculpt(n, [(box((x0,0,0), .222,.42,.016,.01), grad('#4a92a4','#5aa8b4',-.4,.4)), ([box((x0,.31-.103*k,.02), .165,.036,.008,.006,(24,0,0)) for k in range(7)], '#86c8cc'), (ball((s*.05,0,.03), .018), '#f0c050')], .0085, tris_max=1300, pivot=(s*.46,0,0))
    return [sh(-1,'trai'), sh(1,'phai')]
# ── khu b
@P('diamai')
def f():   # round metal dish with fine wet sand, leaning toward the camera on a wooden wedge; the glass disc is rubbed round on it
    a = 34; R = (a, 0, 0); c = (0,.12,0)
    n = lambda r, y: (r, y)
    return [sculpt('dia', [(box((0,.035,0), .19,.035,.14,.012), wood('#b88a68','#7e5c5c')), (cap((0,.05,-.03), (0,.1,-.01), .05), wood('#b88a68','#7e5c5c')), (lathe([(0,-.03), (.15,-.012), (.215,.028), (.222,.04), (.206,.04), (.15,.012), (0,.006)], c, R), metal('#8fb4c8','#e8f6ff','#5c7c98')), (lathe([(0,.0), (.17,.004), (.178,.018), (0,.016)], c, R), speck('#f0dcae','#d4b888',90))], .0062, tris_max=2300),
            sculpt('tho', [(lathe([(0,.0), (.084,.002), (.09,.012), (.06,.024), (0,.03)], (0,.145,.012), R), grad('#eef4f6','#ffffff',.1,.2))], .0046, tris_max=700, clay_amp=.0012, pivot=(0,.145,.012)),
            sculpt('trong', [(lathe([(0,.0), (.084,.002), (.09,.012), (.06,.024), (0,.03)], (0,.145,.012), R), lambda P, n_: mix('#5fc4e0', '#e4faff', ss(n_[:,0]*.5+n_[:,1]*.4, -.2, .8)))], .0046, tris_max=700, clay_amp=0, pivot=(0,.145,.012))]
@P('bangchu')
def f():   # parchment with letters on a small easel + a curved glass that slides in front of it
    return [sculpt('bang', [(box((0,.3,-.01), .3,.17,.012,.012), RIM), (box((0,.3,.004), .272,.144,.006,.01), grad('#fbecc6','#fffaea',.15,.45)), ([cap((s*.2,.14,-.02), (s*.24,0,.05), .014) for s in (-1,1)] + [cap((0,.2,-.03), (0,.0,-.15), .014)], '#8a6a68')], .0062, tris_max=1700),
            sculpt('nho', [(glyph('A',-.17,.265,.075,.014,.0066), '#d85c48'), (glyph('C',.17,.265,.075,.014,.0066), '#3f8f78')], .0036, tris_max=700, clay_amp=.0005),
            sculpt('chuB', [(glyph('B',0,.265,.075,.014,.0066), '#3a6cb0')], .0034, tris_max=700, clay_amp=.0005, pivot=(0,.3,.014)),
            sculpt('vong', [(rim(.52,.3,.05,.105,.013,30), RIM), (cap((.52,.185,.05), (.52,.06,.05), .014,.018), RIM)], .0055, tris_max=1200, pivot=(.52,.3,.05)),
            sculpt('glass', [(disc(.52,.3,.05,.1,.012), '#a8e2f8')], .0055, tris_max=400, clay_amp=0, pivot=(.52,.3,.05))]
def lens(s, name):   # one round lens in a rim with a short flat handle that leads to the rivet (centre of the lens = origin)
    hx, hy = -s*.088, .15
    return [sculpt(name, [(rim(0,0,0,.082,.0125,30), RIM), (cap((hx*.52,hy*.52,0), (hx,hy,0), .0135,.013), RIM), (cyl((hx,hy,-.012), (hx,hy,.012), .021), RIM)], .0048, tris_max=1300), sculpt('glass', [(disc(0,0,0,.08,.009), '#a8e2f8')], .0048, tris_max=360, clay_amp=0)]
P('mattrai')(lambda: lens(-1, 'vien')); P('matphai')(lambda: lens(1, 'vien'))
@P('dinh')
def f(): return sculpt('dinh', [(ell((0,0,.012), .024,.024,.014), metal('#e8b44c','#fff2c0','#b07c40')), (cap((0,0,.005), (0,0,-.03), .009), metal('#e8b44c','#fff2c0','#b07c40'))], .0036, tris_max=500)
@P('giakhay')
def f():   # slanted board with a soft cloth where the spectacles are put together
    a = (-24,0,0); return sculpt('gia', [(box((0,.17,-.05), .27,.17,.012,.012,a), wood('#c89a70','#8a6a60')), (box((0,.172,-.036), .245,.15,.006,.012,a), '#4a90a8'), (box((0,.018,.03), .27,.018,.035,.01), wood('#c89a70','#8a6a60')), ([cap((s*.2,.26,-.1), (s*.2,.01,-.2), .013) for s in (-1,1)], '#8a6a68')], .0068, tris_max=1500)
def specs(k=1):
    g = [rim(s*.088,0,0,.082,.0125,30) for s in (-1,1)] + [cap((s*.088*.48,.15*.52,.004*s), (0,.15,.004*s), .0135,.013) for s in (-1,1)]
    return [sculpt('gong', [(g, RIM), (ell((0,.15,.012), .022,.022,.016), metal('#e8b44c','#fff2c0','#b07c40'))], .0048, tris_max=2000), sculpt('glass', [([disc(s*.088,0,0,.08,.009) for s in (-1,1)], '#a8e2f8')], .0048, tris_max=600, clay_amp=0)]
P('kinhco')(lambda: specs())
# ── khu c
@P('trangsach')
def f():   # manuscript on a standing lectern, page toward the camera
    a = -20; pv = (0,.62,.0); L = lambda x, y, z=.0: T((x,y,z), a, pv)
    text = [([box(L(.115+dx,.76-.045*k,.024), w,.007,.003,.003,(a,0,0)) for k in range(5) for dx, w in ((-.045,.028), (.035,.04))] + [box(L(-.115,.70-.045*k,.024), .075-.012*(k%2),.007,.003,.003,(a,0,0)) for k in range(2)], INKC)]
    return [sculpt('gia', [(cap((0,.03,-.05), (0,.6,-.05), .026,.022), wood('#b07c58','#76544e',60,1)), (lathe([(0,0), (.17,0), (.16,.03), (.05,.055), (0,.06)], (0,0,-.05)), wood('#b07c58','#76544e')), (box(L(0,.72,-.02), .29,.2,.012,.012,(a,0,0)), wood('#b07c58','#76544e')), (box(L(0,.525,.012), .29,.012,.036,.008,(a,0,0)), wood('#b07c58','#76544e'))], .0072, tris_max=1700),
            sculpt('trang', [(box(L(0,.72,-.004), .262,.178,.008,.008,(a,0,0)), '#a8503e'), ([box(L(s*.126,.722,.008), .12,.166,.012,.012,(a,s*6,0)) for s in (-1,1)], grad('#faebc4','#fffcee',.55,.9)), ([box(L(-.115,.835,.022), .085,.008,.003,.003,(a,0,0)), box(L(-.2,.76,.021), .007,.08,.003,.003,(a,0,0))], '#5fa89c'), ([ball(L(-.2+.03*k,.835,.024), .0085) for k in range(1,6,2)], '#f0b84a')], .0058, tris_max=2400),
            sculpt('mo', [([ell(L(.115,.76-.045*k,.0215), .088,.017,.004,(a,0,0)) for k in range(5)] + [ell(L(-.115,.70-.045*k,.0215), .082,.017,.004,(a,0,0)) for k in range(2)] + [ell(L(-.12,.77,.0215), .05,.04,.004,(a,0,0))], lambda P, n: mix('#cbbfd0', '#e6dccf', ss(nz3(P,38), -.4, .6)))], .0046, tris_max=1300, clay_amp=.001),
            sculpt('ro', text + [(glyph('A',-.13,.732,.075,.026,.0076,a,pv), '#d0483c'), (glyph('M',.0-.06,.732,.05,.026,.0058,a,pv), '#3a6cb0')], .0038, tris_max=2200, clay_amp=.0004)]
@P('sodo')
def f():   # relief board: a letter, the light, the curved glass, the eye
    y = .82; ex = .24
    gold = '#f2a93c'
    return [sculpt('bang', [(box((0,y,-.02), .52,.24,.014,.02), '#3f7f98'), (box((0,y,-.004), .49,.21,.008,.016), grad('#fff3d4','#fffdf2',.6,1.02)), ([cap((s*.4,.6,-.03), (s*.44,.0,.05), .02) for s in (-1,1)] + [cap((0,.62,-.04), (0,0,-.2), .02)], '#7a6a80'), (box((0,.56,.0), .5,.014,.03,.008), '#3f7f98')], .0088, tris_max=2000),
            sculpt('chu', [(glyph('A',-.4,y-.075,.15,.014,.0105), '#d0483c')], .0055, tris_max=600, clay_amp=.0005),
            sculpt('mat', [(ell((ex,y,.008), .15,.15,.03), grad('#ffffff','#f0f4fc',.7,.95)), (ell((ex-.128,y,.02), .03,.075,.024), '#4a94c8'), (ell((ex-.146,y,.03), .014,.034,.018), '#2e2a44'), (tube([(ex+.142*math.cos(t),y+.142*math.sin(t),.026) for t in np.linspace(-1.1,1.1,9)], .013), '#f2889a')], .006, tris_max=1700),
            sculpt('tiasai', [([cap((-.31,y+s*.06,.03), (ex-.13,y+s*.055,.034), .0062) for s in (-1,1)] + [cap((ex-.13,y+s*.055,.034), (ex+.13,y+s*.045,.044), .0062) for s in (-1,1)], '#9c94b8')], .0042, tris_max=600, clay_amp=0),
            sculpt('kinh', [(ell((-.08,y,.03), .026,.12,.03), lambda P, n: mix('#58c0e4','#e8fbff', ss(n[:,1]*.5-n[:,0]*.4, -.3, .8))), (cap((-.08,y-.125,.03), (-.08,y-.17,.03), .012), RIM), (ell((-.08,y-.122,.03), .03,.01,.03), RIM)], .0052, tris_max=900, pivot=(-.08,y,.03)),
            sculpt('tiadung', [([cap((-.31,y+s*.06,.036), (-.08,y+s*.085,.05), .0072) for s in (-1,1)] + [cap((-.08,y+s*.085,.05), (ex-.13,y+s*.045,.052), .0072) for s in (-1,1)] + [cap((ex-.13,y+s*.045,.05), (ex+.138,y,.046), .0072) for s in (-1,1)], gold), (ball((ex+.138,y,.046), .02), '#ff7a4a')], .0045, tris_max=900, clay_amp=0)]
@P('khaykinh')
def f():   # tray of finished spectacles to share
    out = [(box((0,-.03,0), .17,.012,.1,.01), wood('#c89a70','#8a6a60')), ([box((0,-.012,s*.095), .17,.016,.01,.006) for s in (-1,1)] + [box((s*.165,-.012,0), .01,.016,.1,.006) for s in (-1,1)], wood('#c89a70','#8a6a60')), (box((0,-.018,0), .155,.006,.085,.006), '#4a90a8')]
    for k, x in enumerate((-.1,0,.1)): out.append((flat([ring((x+s*.022,.028,.02-.05*(k%2)), .02,.0052,axis='z',n=14) for s in (-1,1)] + [cap((x+s*.012,.046,.02-.05*(k%2)), (x,.068,.02-.05*(k%2)), .005) for s in (-1,1)]), ('#b87848','#8a5a8c','#5c7ca8')[k]))
    return sculpt('khay', out, .0042, tris_max=2400)
P.run()
