import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch11/src/_raw/props')
BAM = lambda P, n: mix('#dcc078', '#a8904c', ss(np.sin(P[:,1]*52), .82, .97))
def pang(P): return (np.arctan2(P[:,2], P[:,0])/(2*math.pi)) % 1
def canopy(R, h, y0, n, cols, rim=None, thick=.02, flower=None, curve=.5, oil=False):
    """umbrella top: thin shell with n panels, peak at y0+h, rim at y0. returns parts for sculpt"""
    k = [(0, y0+h), (R*.12, y0+h*.985), (R*.45, y0+h*(1-.45*curve)), (R*.8, y0+h*.28), (R, y0)]; prof = [(r, y) for r, y in k] + [(max(0, r-thick*.35), y-thick) for r, y in reversed(k)]
    def col(P, nn):
        a = pang(P)*n; c = np.stack([hexrgb(cols[int(i) % len(cols)]) for i in np.floor(a)]) if len(cols) > 1 else np.tile(hexrgb(cols[0]), (len(P), 1)); r = np.hypot(P[:,0], P[:,2])/R
        e = np.minimum(a % 1, 1-a % 1)*r; c = mix(c, c*np.array([.78,.74,.8]), ss(.05-e, 0, .03)*.7)
        if rim: c = mix(c, rim, ss(r, .9, .93))
        if flower: 
            for i in range(n):
                t = 2*math.pi*(i+.5)/n; q = np.stack([P[:,0]/R-.62*math.cos(t), P[:,2]/R-.62*math.sin(t)], 1); d = np.hypot(q[:,0], q[:,1]); w = np.arctan2(q[:,1], q[:,0]); pet = .105*(.72+.28*np.cos(w*5+i)); f = flower[i % len(flower)]; c = mix(c, f, ss(pet-d, -.006, .01)*(nn[:,1] > -.1)); c = mix(c, '#ffe27a', ss(.03-d, -.005, .008)*(nn[:,1] > -.1))
        return c*np.where(nn[:,1] < -.2, .82, 1)[:,None]
    return (lathe(prof, n=48), col)
def ribs(R, h, y0, n, col='#c8a058', r=.006, off=.028): return ([tube([(math.cos(t)*R*.04, y0+h-off-.01, math.sin(t)*R*.04), (math.cos(t)*R*.5, y0+h*.7-off, math.sin(t)*R*.5), (math.cos(t)*R*.97, y0-off*.5+.005, math.sin(t)*R*.97)], r) for t in [2*math.pi*i/n for i in range(n)]], col)
# ── khu a · bãi biển
@P('laudai')
def f():   # sandcastle with shells and a paper flag
    S = lambda P, n: mix('#e8bc7c', '#ffe6ac', ss(n[:,1]*.6+n[:,2]*.4+nz3(P, 70)*.35, -.5, .9))
    bat = lambda x, z, r, y, m=6: [box((x+math.cos(a)*r, y, z+math.sin(a)*r), .016, .02, .016, .005, (0, -math.degrees(a), 0)) for a in np.linspace(0, 6.283, m, endpoint=False)]
    return sculpt('laudai', [([lathe(curve([(0,0), (.34,0), (.3,.05), (0,.07)], 3)), box((0,.12,0), .15,.09,.12,.012), cyl((0,.18,0), (0,.4,0), .085,.075), cyl((-.19,.02,.07), (-.19,.29,.07), .072,.064), cyl((.19,.02,.07), (.19,.27,.07), .072,.064)] + bat(0,0,.066,.41) + bat(-.19,.07,.056,.3) + bat(.19,.07,.056,.28), S), (extr([(-.035,0), (.035,0), (.035,.05), (0,.085), (-.035,.05)], .02, (0,.05,.125)), '#a8784c'), ([ell((x,y,z), .02,.018,.01) for x, y, z in ((-.19,.18,.142), (.19,.17,.142), (0,.31,.086))], '#f4909c'), (cap((0,.4,0), (0,.62,0), .007), '#fffaf0'), (extr([(0,-.045), (.12,0), (0,.045)], .012, (.065,.57,0)), '#4a9ac8')], .0085, tris_max=2600)
def shut(name, c, hook='#8a5a48'):   # closed umbrella, point down
    return sculpt(name, [(lathe(curve([(0,0), (.012,.0), (.016,.05), (.05,.16), (.055,.3), (.026,.44), (0,.45)], 3)), lambda P, n: mix(c, mix(c, '#ffffff', .35), ss(np.sin(pang(P)*2*math.pi*7+P[:,1]*6), -.2, .8))), (ring((0,.3,0), .057,.008), '#ffe08a'), (cap((0,-.05,0), (0,.02,0), .007), '#c8d0dc'), (tube([(0,.44,0), (0,.6,0), (.02,.645,0), (.055,.645,0), (.07,.61,0)], .013), hook)], .005, tris_max=1700)
P('oxanh')(lambda: shut('oxanh', '#3f86b8'))
P('omini')(lambda: sculpt('omini', [(lathe(curve([(0,0), (.034,.0), (.044,.03), (.044,.17), (.03,.2), (0,.2)], 3)), lambda P, n: mix('#f27a6a', '#ffb0a0', ss(np.sin(pang(P)*2*math.pi*6+P[:,1]*14), -.1, .8))), (ring((0,.12,0), .046,.007), '#ffe08a'), (cyl((0,.2,0), (0,.245,0), .026,.022), '#4a6a94'), (ring((.0,.255,0), .018,.005, axis='z', n=12), '#4a6a94')], .0044, tris_max=1200))
@P('aomua')
def f():   # little yellow raincoat, standing folded with its hood
    Y = lambda P, n: mix('#f0b02c', '#ffe26a', ss(n[:,1]*.5+n[:,2]*.6, -.4, .9))
    return sculpt('aomua', [([extr([(-.1,0), (.1,0), (.085,.2), (.05,.24), (-.05,.24), (-.085,.2)], .06), ell((0,.27,-.004), .062,.05,.045), cap((-.085,.19,.0), (-.13,.06,.012), .03,.027), cap((.085,.19,.0), (.13,.06,.012), .03,.027)], Y), (ell((0,.262,.03), .043,.034,.02), '#c8801c'), ([ell((.0,.05+.055*k,.034), .009,.009,.006) for k in range(3)], '#4a86b0'), ([box((s*.052,.07,.031), .026,.022,.007,.006) for s in (-1,1)], '#ffd24a')], .0062, tris_max=1900)
@P('balo')
def f():   # open backpack
    c = '#4a92b0'; return sculpt('balo', [(lathe([(0,0), (.13,0), (.155,.04), (.15,.26), (.125,.3), (.11,.29), (.125,.22), (.12,.06), (0,.05)], kz=.72), lambda P, n: mix(c, '#7cc0d8', ss(n[:,1]+n[:,2]*.4, -.4, 1))), (box((0,.1,.108), .085,.062,.028,.02), '#f2b84c'), (box((0,.152,.117), .09,.014,.028,.01), '#e0794f'), (ell((0,.102,.139), .011,.011,.006), '#fffaf0'), (ell((0,.35,-.085), .12,.07,.028,(-24,0,0)), '#3f7f9c'), ([tube([(s*.075,.27,-.1), (s*.09,.18,-.16), (s*.08,.06,-.12)], .015) for s in (-1,1)], '#e0794f'), (ell((0,.24,0), .115,.012,.08), '#2f6078')], .0068, tris_max=2300)
# ── khu b · ô lá cọ
@P('ocla')
def f():   # palm-leaf sunshade on a long pole
    lf = lambda P, n: mix(mix('#3f9458', '#a4d468', ss(np.sin(np.arctan2(P[:,2],P[:,0])*44), -.3, .7)*.8), '#ecd87c', ss(np.hypot(P[:,0],P[:,2]), .5, .66)); leaves = []
    for k in range(13):
        t = 2*math.pi*k/13; q = [(.05,1.74,.05), (.26,1.735,.1), (.47,1.64,.085), (.66,1.47,.02)]
        for (r0,y0,w0,), (r1,y1,w1) in zip(q[:-1], q[1:]): leaves.append(ell(((r0+r1)/2*math.cos(t), (y0+y1)/2, (r0+r1)/2*math.sin(t)), (r1-r0)*.72, .017, (w0+w1)*.72, (0, -math.degrees(t), -math.degrees(math.atan2(y0-y1, r1-r0)))))
    pole = lambda P, n: np.where((np.abs((P[:,1]*3.2) % 1-.5) < .09)[:,None], hexrgb('#3f86a8'), hexrgb('#e8b85c'))
    return sculpt('ocla', [(leaves, lf), (cap((0,.012,0), (0,1.72,0), .019), pole), (ell((0,1.77,0), .06,.04,.06), '#f2b84c'), (ball((0,1.82,0), .026), '#e0705c')], .0105, tris_max=3000, ao=.3)
@P('bongram')
def f(): return sculpt('glassy_bong', [(ell((0,.012,0), .62,.011,.46), '#4c6a9c')], .012, tris_max=300, clay_amp=0, ao=0, jitter=0)
# ── khu c · ô giấy dầu
@P('omai')
def f():   # umbrella lying open on the workbench stand: bare paper, then the same paper with shiny oil
    R, h = .4, .15; T_ = (62, 0, 0)
    base = sculpt('giay', [canopy(R, h, 0, 8, ['#f8ecd0','#fdf6e4'], flower=['#f0849a','#e8a0b8'], thick=.016)], .0082, tris_max=4600, clay_amp=.0008); oil = sculpt('dau', [canopy(R*1.006, h+.007, .001, 8, ['#e8a04a','#f4b85c'], rim='#c8564c', flower=['#d8485c','#e87088'], thick=.016)], .0082, tris_max=4600, clay_amp=.0004)
    fr = sculpt('khung', [ribs(R, h, 0, 8), (cap((0,h+.02,0), (0,-.36,0), .012), BAM), (ball((0,h+.02,0), .022), '#c8564c')], .0062, tris_max=1500)
    for o in (base, oil, fr): o.rotation_euler = (math.radians(T_[0]), 0, 0); o.location = B((0,.36,.0))
    st = sculpt('gia', [([cap((s*.26,.0,.09), (s*.2,.2,-.05), .014) for s in (-1,1)] + [cap((-.2,.2,-.05), (.2,.2,-.05), .014), cap((-.27,.012,.09), (.27,.012,.09), .014), cap((0,.2,-.05), (0,0,-.22), .013)], '#4a86a6')], .0068, tris_max=700)
    return [base, oil, fr, st]
@P('choidau')
def f(): return sculpt('choi', [(cap((0,.06,0), (0,.27,0), .011,.014), BAM), (cyl((0,.03,0), (0,.075,0), .03,.024), '#a8443c'), (extr([(-.034,.04), (.034,.04), (.03,-.03), (0,-.042), (-.03,-.03)], .026), grad('#e8a04a','#fff0d0', -.03, .03))], .0042, tris_max=1200)
@P('batdau')
def f(): return sculpt('bat', [(lathe([(0,.0), (.05,0), (.055,.015), (.105,.075), (.1,.08), (.088,.07), (.0,.05)]), lambda P, n: np.where((np.abs(P[:,1]-.058) < .007)[:,None], hexrgb('#3f7fb0'), hexrgb('#f4f8fa'))), (ell((0,.062,0), .083,.008,.083), '#eaa23c')], .0046, tris_max=900)
@P('giaythu')
def f():   # rain test: plain paper on the left, oiled paper on the right, a cotton cloud on a rail above
    a = (-26, 0, 0); X = .25
    L = lambda x, y, z=0: (x, .2+y*math.cos(math.radians(26))+z*math.sin(math.radians(26)), -.03-y*math.sin(math.radians(26))+z*math.cos(math.radians(26)))
    fr = [box((s*X,.2,-.03), .2,.17,.01,.008,a) for s in (-1,1)] + [box((0,.02,.07), .47,.02,.05,.01)] + [cap((s*.47,.02,-.1), (s*.47,.66,-.1), .013) for s in (-1,1)] + [cap((-.47,.66,-.1), (.47,.66,-.1), .012)]
    rnd = random.Random(4); wet = [ell(L(-X+rnd.uniform(-.12,.12), rnd.uniform(-.1,.12), .0165), rnd.uniform(.035,.06), rnd.uniform(.03,.05), .003, a) for _ in range(9)]
    bead = [ell(L(X+x, y, .024), .017,.019,.015, a) for x, y in ((-.12,.1), (-.05,.05), (.03,.12), (.1,.06), (-.09,-.02), (.06,-.03), (.12,-.07), (-.02,-.07))]
    return [sculpt('gia', [(fr, wood('#5a94ac','#3f7088'))], .0082, tris_max=1700), sculpt('giaykho', [(box(L(-X,0,.009), .178,.148,.006,.006,a), grad('#f4ead4','#fffcf2',.05,.35))], .0062, tris_max=500), sculpt('giaydau', [(box(L(X,0,.009), .178,.148,.006,.006,a), grad('#e09a40','#ffce78',.05,.35)), ([cap(L(X-.15+.075*k,-.14,.0145), L(X-.15+.075*k,.14,.0145), .0035) for k in range(5)], '#c88434')], .0058, tris_max=900),
            sculpt('uot', [(wet, '#a89c94')], .0048, tris_max=900, clay_amp=0), sculpt('hat', [(bead, lambda P, n: mix('#4cb0dc','#eafaff', ss(n[:,1]*.6+n[:,2]*.4-n[:,0]*.3, -.2, .8)))], .0055, tris_max=1300, clay_amp=0),
            sculpt('may', [([ell((x,.66+y,-.08+z), r,r*.8,r*.8) for x, y, z, r in ((-.13,0,0,.075), (-.04,.045,.01,.095), (.07,.035,-.01,.085), (.15,-.005,0,.065), (.0,-.02,.03,.085))], lambda P, n: mix('#8fa8c8','#f4f8ff', ss(n[:,1], -.7, .5)))], .0115, tris_max=1300, pivot=(0,.66,-.08))]
@P('ogiay')
def f():   # the finished oil-paper umbrella, open; origin in the hand
    R, h, y0 = .5, .2, .4
    return [sculpt('tan', [canopy(R, h, y0, 8, ['#e8705c','#f28a74'], rim='#f6cf6a', flower=['#fff2dc','#ffd8dc'], thick=.018), ribs(R, h, y0, 8)], .0092, tris_max=5200, clay_amp=.0006, pivot=(0,y0+h,0)), sculpt('can', [(cap((0,-.14,0), (0,y0+h+.03,0), .0125), BAM), (ball((0,y0+h+.035,0), .024), '#f0c050'), (cyl((0,y0+.02,0), (0,y0+.06,0), .024), '#a8443c')], .006, tris_max=800)]
@P('khungo')
def f():   # umbrella skeleton: split bamboo ribs around the runner
    R, h = .3, .13; return sculpt('khung', [ribs(R, h, .3, 12, '#d8bc70', .0062, 0), ([cap((0,.33,0), (math.cos(t)*R*.55,.38,math.sin(t)*R*.55), .005) for t in np.linspace(0, 6.283, 12, endpoint=False)], '#b89a50'), (ring((0,.305,0), R*.97,.004, n=28), '#e0645a'), (cap((0,.03,0), (0,.46,0), .011), BAM), (cyl((0,.31,0), (0,.35,0), .02), '#8a5a48'), (lathe([(0,0), (.09,0), (.08,.025), (.02,.04), (0,.04)]), '#a85a50')], .006, tris_max=2600)
@P('olon')
def f():   # big beach parasol; the top opens and closes
    R, h, y0 = .98, .36, 1.42
    return [sculpt('tan', [canopy(R, h, y0, 10, ['#f27a6a','#fffaf0'], rim=None, thick=.032), ribs(R, h, y0, 10, '#f4ead8', .012, .05)], .0195, tris_max=3200, clay_amp=.001, pivot=(0,y0+h,0)), sculpt('can', [(cap((0,0,0), (0,y0+h+.05,0), .024), '#fffaf0'), (ball((0,y0+h+.06,0), .042), '#f0c050'), (cyl((0,.55,0), (0,.63,0), .036), '#4a90b8'), (lathe(curve([(0,0), (.2,0), (.12,.05), (0,.07)], 3)), '#f6d49a')], .011, tris_max=1200)]
P.run()
