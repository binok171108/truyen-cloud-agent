import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch05/src/_raw/props')
WICK = lambda P, n: mix('#dcae68', '#9c6a40', ss(np.sin(P[:,1]*170)*np.sin(np.arctan2(P[:,2],P[:,0])*18), -.1, .6))
PULP = lambda P, n: mix('#f6eccc', '#e0cc98', ss(nz3(P,60,2), .1, .7))
def ink(pts, r=.0045): return [cap(a, b, r) for a, b in zip(pts[:-1], pts[1:])]
@P('giayve')
def f():   # Cốm's half finished drawing
    return sculpt('to', [(box((0,.008,0), .15,.007,.11,.005,(0,4,0)), grad('#f8f4e6','#fffdf6',-.1,.1,2)), (ell((-.05,.015,.02), .04,.004,.03), '#8fce5c'), (cap((.04,.015,.05),(.04,.015,-.01),.008,.007), '#a8744c'), ([ell((.04+.028*math.cos(a),.0155,-.035+.026*math.sin(a)), .02,.004,.02) for a in np.linspace(0,6.28,5,endpoint=False)], '#f29eb6'), (ell((.105,.015,-.07), .02,.004,.02), '#ffd040'), (ink([(-.12,.015,.075),(-.02,.016,.06),(.06,.0155,.085),(.125,.015,.04)], .005), '#5a86ba')], .0042, tris_max=1500)
@P('tapgiay')
def f():   # neat stack of clean paper and two crayons
    return sculpt('tap', [([box((.004*(k%2),.008+.0125*k,0), .13,.0062,.1,.005,(0,k*3-3,0)) for k in range(5)], lambda P, n: mix('#d8e4ea','#fffdf8', ss(n[:,1], -.2,.6))), (cap((-.05,.075,.03),(.07,.075,.05),.01), '#e0574c'), (cap((-.04,.075,-.02),(.08,.075,-.035),.01), '#3f8ac0')], .005, tris_max=1100)
@P('giayvo')
def f(): 
    r = random.Random(3); return sculpt('vo', [([ell((r.uniform(-.018,.018),.055+r.uniform(-.018,.018),r.uniform(-.018,.018)), r.uniform(.03,.055),r.uniform(.026,.045),r.uniform(.028,.05),(r.uniform(0,180),r.uniform(0,180),0)) for k in range(7)], lambda P, n: mix('#d0dce4','#fffdf6', ss(n[:,1]+nz3(P,50)*.5, -.7,.5)))], .0045, tris_max=700, strokes=lambda o: [crease(o, [(r.uniform(-.06,.06),r.uniform(0,.11),r.uniform(-.06,.06)) for _ in range(3)], .014, .009) for k in range(7)], ao=.7)
@P('lachuoi')
def f():   # banana leaf with "homework" on it
    L = [(-.2+.4*t, .085*math.sin(math.pi*min(1,.06+t*.94))**.6) for t in np.linspace(0,1,14)]; poly = L+[(x,-y) for x, y in reversed(L)]
    return sculpt('la', [(extr(poly, .014, (0,0,0)), lambda P, n: mix('#3f9a50','#9cd860', ss(np.sin((P[:,0]+np.abs(P[:,1])*.7)*120), -.4,.9))), (cap((-.27,0,.004),(.19,0,.004),.009,.004), '#d8e88c'), ([box((-.09+.085*k,.032-.0,.009), .03,.0045,.004,.002) for k in range(3)]+[box((-.09+.085*k,-.032,.009), .026,.0045,.004,.002) for k in range(3)], '#fffbe8')], .0045, tris_max=1500)
def slips(x0, n, y, r=0):
    out, marks = [], []
    for k in range(n): x = x0+k*.034; out.append(box((x,y,0), .0135,.0075,.14,.005)); marks += [box((x,y+.008,-.09+.032*j), .005,.0025,.009,.002) for j in range(6) if (k*7+j*3)%5 != 0]
    return out, marks
@P('thetre')
def f():   # heavy book of bamboo slips, half rolled up
    s, m = slips(-.24, 10, .012); roll = [box((.115+math.cos(a)*rr,.075+math.sin(a)*rr,0), .008,.0165,.14,.005,(0,0,math.degrees(a))) for rr, q in ((.06,11),(.034,6)) for a in np.linspace(0,6.28,q,endpoint=False)]
    return sculpt('bo', [(s, lambda P, n: mix('#e4c47c','#b88c4c', ss(nz3(P*np.array([30,1,3]),1), .0,.8))), (m, '#4a3a40'), (roll, lambda P, n: mix('#dcb870','#a87c40', ss(np.sin(np.arctan2(P[:,1]-.075,P[:,0]-.115)*11), .1,.9))), ([tube([(-.25,.022,z),(.06,.022,z)], .005) for z in (-.07,.07)], '#c8524c'), ([ring((.115,.075,z), .07,.007,'z',20) for z in (-.07,.07)], '#c8524c')], .0052, tris_max=3000)
@P('lua')
def f():   # a roll of silk with an open end
    W_ = lambda P, n: mix('#f27a94','#ffd0dc', ss(np.sin(P[:,0]*60)+n[:,1]*.6, -.6,1.1))
    return sculpt('lua', [(cyl((-.13,.055,0),(.13,.055,0),.055), W_), ([cap((-.165,.055,0),(-.12,.055,0),.018), cap((.12,.055,0),(.165,.055,0),.018)], DARKWOOD), (box((0,.01,.1), .125,.0075,.075,.006,(-4,0,0)), W_), ([ell((-.08+.055*k,.02,.11+.012*(k%2)), .014,.004,.014) for k in range(4)], '#ffe08a')], .005, tris_max=1500)
@P('gio')
def f():   # open bamboo basket
    return sculpt('gio', [(lathe([(.14,0),(.2,.13),(.215,.135),(.215,.155),(.19,.155),(.14,.03),(0,.03)]), WICK), ([ring((0,.14,0), .205,.012)], '#b07c48'), ([tube([(s*.2,.15,-.05),(s*.225,.2,-.03),(s*.225,.2,.03),(s*.2,.15,.05)], .011) for s in (-1,1)], '#b07c48')], .006, tris_max=1900)
@P('vocay')
def f():   # strips of bark
    return sculpt('vo', [([ell((x,.03+.018*k,z), .115,.012,.028,(0,a,b)) for k, (x, z, a, b) in enumerate(((0,.03,12,3),(.01,-.03,-10,-4),(-.01,.0,30,5),(0,.01,-28,-3)))], lambda P, n: mix('#8e6656', '#e8c890', ss(n[:,1]*.4+nz3(P*np.array([1,1,5]),20), -.2,.7))), (cap((-.02,.04,-.06),(.02,.07,.06),.009), '#d8b46c')], .005, tris_max=1300)
@P('gie')
def f():   # folded worn rags
    return sculpt('gie', [(ell((-.02,.03,0), .1,.03,.07,(0,10,4)), check('#7ab4ec','#dceefa',70,0,2)), (ell((.03,.055,.01), .075,.028,.055,(0,-20,-8)), '#e8877a'), (ell((-.04,.065,-.01), .05,.022,.045,(0,30,8)), '#f6e4b8')], .005, tris_max=1200, strokes=lambda o: [crease(o, [(-.1,.05+.02*k,-.04+.03*k),(0,.07,-.02+.03*k),(.1,.06,.0+.02*k)], .012,.006) for k in range(3)])
@P('luoi')
def f():   # heap of old fishing net with cork floats
    g = []
    for k in range(-3,4): g += tube([(-.11+.0*k,.02+.0*k,k*.028),(-.03,.05-abs(k)*.006,k*.03),(.05,.045-abs(k)*.006,k*.028),(.11,.018,k*.03)], .0052) + tube([(k*.032,.018,-.095),(k*.034,.05-abs(k)*.006,-.03),(k*.032,.05-abs(k)*.006,.03),(k*.034,.018,.095)], .0052)
    return sculpt('luoi', [(g, '#4f9c98'), (ell((0,.022,0), .085,.022,.07), '#2f6c78'), ([ell((x,.035,z), .02,.016,.016) for x, z in ((-.1,.08),(.1,.07),(.105,-.07),(-.095,-.085))], '#f0a04c')], .0048, tris_max=2600)
@P('sogai')
def f():   # hank of hemp fibre tied in the middle
    r = random.Random(2); return sculpt('gai', [([cap((-.11,.03+r.uniform(-.016,.02),z*1.7+r.uniform(-.006,.006)),(0,.035+r.uniform(-.008,.01),z*.55),.0095) for z in np.linspace(-.03,.03,7)]+[cap((.11,.03+r.uniform(-.016,.02),z*1.7),(0,.035,z*.55),.0095) for z in np.linspace(-.03,.03,7)], lambda P, n: mix('#f4e2ac','#c8a45c', ss(np.sin(P[:,2]*420), .0,.9))), (ring((0,.034,0), .026,.009,'x',14), '#c8524c')], .0045, tris_max=1700)
@P('coi')
def f():   # stone mortar: shredded rags, then smooth pulp
    r = random.Random(5); ch = [ell((math.cos(k*2.4)*.1*math.sqrt(k/9),.2+r.uniform(0,.02),math.sin(k*2.4)*.1*math.sqrt(k/9)), .038,.016,.022,(r.uniform(-25,25),k*50,0)) for k in range(10)]; cs = ['#a8744c','#f0e0b8','#7ab4ec','#e8877a','#d8b46c']
    return [sculpt('coi', [(lathe(curve([(0,0),(.13,0),(.14,.04),(.2,.16),(.215,.23),(.205,.25),(.165,.25),(.15,.17),(0,.13)],3)), speck('#c4ccd4','#94a4b4',50))], .007, tris_max=1500), sculpt('xo', [([c], cs[k%5]) for k, c in enumerate(ch)], .005, tris_max=1100), sculpt('bot', [([ell((0,.19,0), .15,.03,.15), ell((.04,.212,.02), .06,.018,.05), ell((-.05,.208,-.03), .055,.018,.05)], PULP)], .006, tris_max=700)]
@P('chay')
def f(): return sculpt('chay', [(cap((0,.03,0),(0,.13,0),.048,.042), wood('#c49464','#8e6656',60,1)), (cap((0,.13,0),(0,.62,0),.024,.022), wood('#d8ac74','#a87850',60,1)), (cap((0,.6,0),(0,.68,0),.032,.03), '#c49464')], .0065, tris_max=1100)
@P('khung')
def f():   # bamboo mould with a cloth screen; `lop` = the wet layer of fibres on it
    B_ = lambda P, n: mix('#c8bc62','#8aa850', ss(np.sin(P[:,0]*46+P[:,2]*46), .5,1)); e = [cap((-.36,.02,s*.22),(.36,.02,s*.22),.018) for s in (-1,1)]+[cap((s*.31,.02,-.26),(s*.31,.02,.26),.018) for s in (-1,1)]
    return [sculpt('khung', [(e, B_), (box((0,.016,0), .3,.0085,.21,.004), lambda P, n: mix('#f4e8c4','#b89c68', np.maximum(ss(np.sin(P[:,0]*150),.6,1), ss(np.sin(P[:,2]*150),.6,1))*.7))], .0075, tris_max=2100), sculpt('lop', [(box((0,.034,0), .275,.0095,.19,.008), PULP)], .007, tris_max=700, clay_amp=.003)]
def sheet(name, col): return sculpt(name, [(box((0,0,0), .27,.19,.009,.007), col)], .0068, tris_max=700, clay_amp=.0010, ao=0, jitter=.01)
@P('touot')
def f(): return sheet('to', lambda P, n: mix('#ecd9a0','#dcc484', ss(nz3(P,9,3), -.3,.8)))
@P('tokho')
def f(): return sheet('to', lambda P, n: mix('#fff4d2','#f8e6b4', ss(nz3(P,9,3), -.2,.8)))
@P('giaychu')
def f():   # finished sheet: a brush drawing of a bamboo, a red seal
    return sculpt('to', [(box((0,.18,0), .2,.17,.008,.008), lambda P, n: mix('#fff4d4','#f0dca4', ss(nz3(P,24,3), .2,.9))), (ink([(-.05,.06,.01),(-.04,.16,.011),(-.045,.22,.011),(-.03,.3,.01)], .0065)+[ell((-.0+.045*k,.17+.045*k,.01), .042,.009,.004,(0,0,24-9*k)) for k in range(3)]+[ell((-.09,.2+.05*k,.01), .034,.008,.004,(0,0,-28)) for k in range(2)], '#3a4458'), (box((.12,.08,.01), .025,.025,.004,.004), '#d8483c')], .005, tris_max=1700)
@P('butlong')
def f(): return sculpt('but', [(cap((0,.07,0),(0,.24,0),.0095), '#c8a05c'), (cap((0,.235,0),(0,.25,0),.013), '#c8524c'), (ell((0,.045,0), .014,.034,.014), grad('#3a3440','#f0e4c8',.03,.07))], .0032, tris_max=700)
P.run()
