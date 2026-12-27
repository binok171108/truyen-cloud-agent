# đồ vật chương 23
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch23/src/_raw/props')
CV = ('#f0605c', '#f8a04c', '#fbdc5c', '#74cc78', '#56b4e4', '#9a80d8')
REU = lambda P, n: mix('#3f9a4c', '#a4dc58', ss(n[:,1]*.7+nz3(P, 16)*.6, -.3, .9))
DA = lambda P, n: mix('#8498ac', '#d8dcdc', ss(n[:,1]*.7+n[:,2]*.35+nz3(P, 6)*.4, -.5, .9))
def cung(cx, cy, R, w, z, d, a0=0, a1=180, n=20):      # một dải cầu vồng dẹt
    A = [math.radians(a0+(a1-a0)*i/n) for i in range(n+1)]
    return extr([(cx+(R+w/2)*math.cos(a), cy+(R+w/2)*math.sin(a)) for a in A]+[(cx+(R-w/2)*math.cos(a), cy+(R-w/2)*math.sin(a)) for a in A[::-1]], d, (0,0,z))
def dai(name, R0, w, at=(0,0,0)):      # sáu dải cầu vồng phẳng, màu tách rõ
    L = []
    for k, c in enumerate(CV):
        def f_(u, v, R=R0-w*k): a = np.pi*(.985-.97*u); q = R-w*1.02*v; return np.stack([at[0]+q*np.cos(a), at[1]+q*np.sin(a), at[2]+0*a], 1)
        g = grid(f'b{k}', f_, np.linspace(0,1,37), np.linspace(0,1,2), c, jitter=0, wrap=False); m = g.data
        if K(np.array([m.polygons[0].normal[:]]))[0][2] < 0: m.flip_normals(); m.update()
        L.append(g)
    g = fuse(name, L)
    if any(at): set_pivot(g, at)
    return g
def tranh():      # thác ba tầng, cầu vồng trong bụi nước, đá phủ rêu, bé đứng xem sau lan can
    return [(ell((0,.055,-.004), .235,.235,.010), grad('#cdeefa', '#8ccdee', -.16, .28)), (ell((0,-.150,-.002), .238,.100,.010), '#7cc85c'),
        ([ell((-.105,.080,.006), .075,.125,.016), ell((.095,.070,.006), .080,.115,.016), ell((-.150,-.010,.008), .060,.075,.016), ell((.155,-.015,.008), .060,.070,.016)], '#a8b6c6'), ([ell((-.105,.190,.010), .060,.022,.012), ell((.098,.172,.010), .062,.020,.012)], '#5cb050'),
        ([box((-.004,.115,.014), .040,.062,.007,.006), box((-.002,.005,.018), .055,.058,.007,.006)], '#f8feff'), ([box((-.018,.112,.022), .006,.055,.003,.002), box((.016,.004,.026), .007,.052,.003,.002)], '#8fd0ee'), (ell((0,-.075,.010), .120,.030,.014), '#5cb8e0'), ([ell((-.045,-.055,.020), .032,.014,.010), ell((.030,-.055,.020), .036,.014,.010)], '#ffffff'),
        *[(cung(.050, -.075, .130-.024*k, .025, .034, .008), c) for k, c in enumerate(('#ee5c58', '#fbd64c', '#5cc474', '#5c9ce8'))],
        (ell((-.140,-.090,.024), .046,.032,.016), '#98a8b8'), (ell((-.140,-.072,.032), .040,.016,.012), '#58b848'),
        ([box((0,-.150,.034), .190,.0065,.005,.003), box((0,-.182,.034), .175,.0065,.005,.003)]+[box((x,-.160,.032), .007,.032,.005,.003) for x in (-.15,-.05,.05,.15)], '#b07c54')]
trang5(P, 23, tranh)
@P('thac')
def f():      # nước đổ ba tầng: mỗi tầng một trống nước quay sau vách đá, gốc ở chân thác
    out = []
    for k, (y, z, w) in enumerate(((.55, 1.20, 1.02), (1.60, .60, .86), (2.65, 0, .70))):
        R = .66
        def f_(u, v, y=y, z=z, w=w, R=R):
            a = v*2*np.pi; q = R*(1+.022*np.sin(u*31+k)+.014*np.sin(a*5+u*21)); return np.stack([-w+2*w*u, y+q*np.cos(a), z+q*np.sin(a)], 1)
        def c_(P, n, y=y, z=z, k=k):
            a = np.arctan2(P[:,2]-z, P[:,1]-y); x = P[:,0]
            s = np.sin(x*21+k*2+np.sin(a+x*4)*.8)*.75+np.sin(x*47+k)*.25+np.sin(a*3+np.sin(x*17)*3)*.45
            return mix('#7accf2', '#ffffff', ss(s, -1.05, .05))
        g = grid(f't{k+1}', f_, np.linspace(0,1,25), np.linspace(0,1,41), c_, wrap=False); m = g.data; c0 = m.polygons[0]; q = K(np.array([c0.center[:]]))[0]; nn = K(np.array([c0.normal[:]]))[0]
        if nn[1]*(q[1]-y)+nn[2]*(q[2]-z) < 0: m.flip_normals(); m.update()
        set_pivot(g, (0, y, z)); out.append(g)
    return out
@P('bong')
def f():      # đám bọt trắng dưới chân thác, phồng xẹp nhẹ
    r = np.random.default_rng(3)
    return sculpt('bot', [([ell((x+r.uniform(-.05,.05), .05+.05*abs(math.sin(i*2.1)), r.uniform(-.08,.10)), .20,.13,.16) for i, x in enumerate(np.linspace(-1.0,1.0,9))], lambda P, n: mix('#c4e8f6', '#ffffff', ss(n[:,1], -.5, .3)))], .030, tris_max=700)
@P('cauvong')
def f(): return dai('glassy_cv', 1.32, .092)
@P('dareu')
def f():      # hòn đá to cạnh thác, rêu xanh phủ trên đầu và chảy xuống
    da = sculpt('da', [([ell((0,.42,0), .60,.56,.44), ell((-.48,.20,.14), .34,.32,.32), ell((.50,.24,.10), .36,.34,.34)], lambda P, n: mix('#8294ac', '#dfe2e0', ss(n[:,1]*.5+n[:,2]*.5+nz3(P, 5)*.4, -.4, .9)))], .030, tris_max=800, clay_amp=.012)
    r = np.random.default_rng(8); L = [ell((0,.80,.02), .47,.19,.36), ell((-.52,.42,.12), .24,.11,.22), ell((.54,.48,.10), .26,.11,.24)]
    L += [ell((x, y, z), .075,h,.075) for x, y, z, h in ((-.28,.70,.31,.17), (-.08,.66,.41,.13), (.16,.62,.40,.24), (.33,.70,.30,.13), (-.50,.34,.36,.10), (.56,.38,.36,.13))]
    L += [ball((r.uniform(-.36,.36), .965+r.uniform(-.05,.02), r.uniform(-.12,.20)), r.uniform(.04,.065)) for _ in range(12)]
    reu = sculpt('reu', [(L, REU)], .022, tris_max=1400, clay_amp=.010)
    return [da, reu]
def bang_chu(name, text, w):
    t = chu('chu', text, .20, .018, (0, .062, .030), '#c8501c', hi='#f08a24')
    b = sculpt('nen', [(box((0,.115,0), w, .125, .022, .045), '#fffaf0'), ([box((0,.115+s*.118,.004), w-.03, .010, .022, .008) for s in (-1,1)]+[box((s*(w-.008),.115,.004), .010, .095, .022, .008) for s in (-1,1)], '#f2b84c')], .0085, tris_max=2000, clay_amp=0)
    return fuse('bang', [b, t])
@P('chucauvong')
def f(): return bang_chu('cv', 'cầu vồng', .56)
@P('chureu')
def f(): return bang_chu('reu', 'rêu', .29)
@P('gia')
def f():      # giá vẽ thấp có bức tranh thác của Én; 'cv' cầu vồng và 'reu' rêu được vẽ thêm ở trang 4
    go = wood('#d8a870', '#a87850', 40, axis=1); T = lambda o: o
    gia = sculpt('gia', [([cap((s*.30,0,.10), (s*.10,1.02,-.05), .020, .016) for s in (-1,1)]+[cap((0,0,-.30), (0,.98,-.07), .018, .015), box((0,.335,.062), .36,.016,.034,.010)], go), (box((0,.625,.020), .385,.285,.012,.010), '#4a90ac'), (box((0,.625,.032), .355,.255,.008,.004), '#fffdf4')], .0105, tris_max=1100)
    Z, cy = .040, .625
    nen = sculpt('nen', [(box((0,cy,Z), .330,.230,.004,.004), grad('#c8e8a8', '#d4f0fa', cy-.10, cy+.02)), ([ell((-.155,cy+.045,Z+.003), .105,.175,.007), ell((.155,cy+.030,Z+.003), .110,.165,.007), ell((-.245,cy-.055,Z+.003), .070,.095,.007), ell((.250,cy-.060,Z+.003), .068,.090,.007), ell((0,cy+.10,Z+.002), .10,.10,.006)], '#7f90aa'),
        ([box((0,cy+.135,Z+.009), .046,.055,.004,.004), box((0,cy+.030,Z+.011), .060,.056,.004,.004), box((0,cy-.075,Z+.013), .076,.056,.004,.004)], '#ffffff'), ([box((dx,y,Z+d), .0055,.044,.0026,.002) for dx, y, d in ((-.02,cy+.135,.0135), (.018,cy+.130,.0135), (-.032,cy+.030,.0155), (.006,cy+.028,.0155), (.040,cy+.032,.0155), (-.046,cy-.075,.0175), (-.010,cy-.077,.0175), (.030,cy-.074,.0175))], '#6cc0e8'),
        (ell((0,cy-.165,Z+.004), .26,.055,.008), '#5cb8e0'), ([ell((x,cy-.135,Z+.012), .038,.014,.006) for x in (-.06,0,.06)], '#f4fcff'), ([ell((-.262,cy-.165,Z+.010), .046,.034,.008), ell((.258,cy-.160,Z+.010), .050,.038,.008)], '#6c7e9a')], .0060, tris_max=2300, clay_amp=0, ao=.1)
    cv = dai('cv', .160, .0200, (.055, cy-.150, Z+.034))
    reu = sculpt('reu', [([ell((-.262,cy-.143,Z+.018), .042,.017,.006), ell((.258,cy-.136,Z+.018), .046,.018,.006), ell((-.155,cy+.205,Z+.008), .062,.018,.006), ell((.158,cy+.180,Z+.008), .064,.018,.006), cap((.235,cy-.14,Z+.019), (.232,cy-.172,Z+.019), .009, .005), cap((-.275,cy-.14,Z+.019), (-.278,cy-.170,Z+.019), .009, .005)], '#58b448')], .0048, tris_max=500, clay_amp=0, ao=0, pivot=(0, cy, Z))
    return [gia, nen, cv, reu]
P.run()
