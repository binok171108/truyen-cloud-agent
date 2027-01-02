# đồ vật chương 1
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch01/src/_raw/props')
CR = '#fffaf0'; BRASS = metal('#e8b04a', '#fff0b8', '#a8703c')
GO = wood('#d8a464', '#a8744c', 34, 0, 3, .45)
S_ = {'1': [(-.16,.30),(.05,.5),(.05,-.5)], '2': [(-.26,.28),(-.15,.46),(.08,.5),(.27,.34),(.22,.1),(-.27,-.5),(.3,-.5)], '3': [(-.25,.42),(0,.5),(.25,.36),(.2,.1),(-.03,.02),(.24,-.08),(.28,-.32),(.02,-.5),(-.27,-.4)],
      '4': [(.13,-.5),(.13,.5),(-.3,-.15),(.34,-.15)], '6': [(.2,.46),(-.1,.34),(-.27,-.05),(-.25,-.35),(0,-.5),(.25,-.36),(.25,-.12),(0,.04),(-.24,-.12)], '8': [(0,.02),(.21,.16),(.2,.4),(0,.5),(-.2,.4),(-.21,.16),(0,.02),(.25,-.14),(.25,-.38),(0,-.5),(-.25,-.38),(-.25,-.14),(0,.02)]}
def so(t, x, y, z, h, r):      # chữ số nặn bằng thỏi đất
    L = []
    for i, c in enumerate(t):
        cx = x+(i-(len(t)-1)/2)*h*.72; Q = [(cx+a*h, y+b*h, z) for a, b in S_[c]]; L += [cap(p, q, r) for p, q in zip(Q, Q[1:])]
    return L
def cam(x, y, z, R, w=.016):      # vòng đỏ gạch chéo
    return [ring((x,y,z), R, w, axis='z', n=30), cap((x-R*.68,y-R*.68,z), (x+R*.68,y+R*.68,z), w)]
@P('ngan')
def f():      # ngăn kéo bàn học, gốc ở giữa mặt trước của bàn; kéo ra thì trượt +z. Nút: hop, sang
    BL = lambda P, n: mix('#4a8cc0', '#9cd0f0', ss(n[:,1]+n[:,2]*.3, -.3, 1.0))
    return [sculpt('hop', [(box((0,0,.016), .40,.118,.022,.016), BL), ([box((s*.345,-.008,-.27), .016,.085,.265,.006) for s in (-1,1)]+[box((0,-.008,-.525), .345,.085,.014,.006), box((0,-.088,-.27), .345,.010,.262,.005)], '#e8c490'),
        ([box((0,0,.040), .33,.072,.006,.005)], '#c4e6f8'), (ball((0,0,.068), .034), BRASS), (extr(star(.040,.018), .012, (.24,0,.046)), '#ffd84a'), (extr(star(.040,.018), .012, (-.24,0,.046)), '#ffd84a')], .0090, tris_max=1100, clay_amp=.0003),
        sculpt('sang', [(box((0,-.045,-.27), .325,.022,.240,.010), '#a8ecff')], .0160, tris_max=200, clay_amp=0)]
@P('luong')
def f():      # luồng sáng xanh từ ngăn kéo: gốc ở đáy, loe dần lên trên
    pr = [(.17,.0),(.20,.25),(.27,.55),(.37,.85),(.49,1.12)]; non = lathe(curve(pr+[(q-.012,y) for q, y in reversed(pr)],4), n=36, kz=.62); L = []
    for k in range(3):
        a0 = k*2.094; pts = [((.16+.30*t**1.6)*math.cos(a0+5.2*t), .04+1.15*t, (.16+.30*t**1.6)*.62*math.sin(a0+5.2*t)) for t in np.linspace(0,1,30)]; L += [cap(p, q, .030*(1-.75*i/29), .030*(1-.75*(i+1)/29)) for i, (p, q) in enumerate(zip(pts, pts[1:]))]
    return [sculpt('glassTia', [(non, lambda P, n: mix('#8fe4ff', '#e4fbff', ss(P[:,1], .1, 1.1)))], .0200, tris_max=1100, clay_amp=0), sculpt('glassyXoan', [(L, '#c8f6ff')], .0120, tris_max=1900, clay_amp=0), sculpt('hat', [([extr(star(.034+.012*(k%3),.016+.006*(k%3)), .016, ((.20+.03*k)*math.sin(k*2.4), .16+.105*k, (.14+.02*k)*math.cos(k*2.4))) for k in range(9)], '#fff4b0')], .0075, tris_max=900, clay_amp=0)]
@P('diacau')
def f():      # quả địa cầu trên bàn. Nút: de, cau (xoay quanh trục đứng)
    G = lambda P, n: mix(mix('#4a9cd4', '#8cd0f0', ss(n[:,1], -.5, .9)), mix('#5cae60', '#a8dc78', ss(n[:,1], -.4, .9)), ss(nz3(P, 9.5, 21), .03, .10))
    return [sculpt('de', [(lathe(curve([(0,0),(.095,0),(.095,.02),(.03,.045),(.018,.085),(.0,.09)],3), n=26), BRASS), (ring((0,.235,0), .163, .010, axis='z', n=30, a0=-80, a1=100), BRASS)], .0070, tris_max=700, clay_amp=0), sculpt('cau', [(ball((0,.235,0), .142), G)], .0070, tris_max=1100, clay_amp=.0010, pivot=(0,.235,0))]
# ── ba bảng quy tắc: gốc ở giữa bảng, mặt tranh quay +z
def bang(ten, khung, nen, tranh):
    KH = lambda P, n: mix(khung, '#fff8ec', ss(n[:,1]+n[:,2]*.25, .45, 1.2)*.55)
    den = [ball((x,y,.052), .030) for x, y in [(-.50+.25*k, s*.40) for k in range(5) for s in (-1,1)]+[(s*.54, y) for s in (-1,1) for y in (-.20,0,.20)]]
    @P(ten)
    def f(): return [sculpt('khung', [(box((0,0,0), .56,.43,.030,.05), KH), (box((0,0,.022), .475,.345,.016,.02), nen)], .0120, tris_max=900, clay_amp=.0004), sculpt('tranh', tranh, .0078, tris_max=2600, clay_amp=.0004), sculpt('den', [(den, lambda P, n: mix('#ffd86a', '#fff8d8', ss(n[:,1]+n[:,2]*.5, -.3, 1)))], .0110, tris_max=900, clay_amp=0)]
E_ = lambda x, y, z=.088: [ell((x,y,z), .0095,.0125,.006)]
bang('bang1', '#4a94c8', '#cdeefa', [(ell((0,-.27,.036), .40,.06,.014), '#9ad07c'), (ring((0,-.01,.050), .285, .018, axis='z', n=40), lambda P, n: mix('#7cc8ee', '#ffffff', ss(n[:,1], -.2, .9))), (tube([(-.20,.06,.062), (-.165,.14,.062), (-.10,.20,.062)], .010), '#ffffff'),
    (ell((-.145,-.055,.050), .078,.074,.030), '#c07a44'), ([ell((-.195,.018,.050), .026,.034,.018), ell((-.095,.018,.050), .026,.034,.018)], '#a8643a'), (ell((-.145,-.080,.072), .042,.030,.014), '#fbe4c4'), (ell((-.145,-.165,.046), .050,.050,.022), '#6cb85c'),
    (ell((.010,-.030,.044), .086,.088,.026), '#3c2c38'), (ell((.010,-.048,.056), .066,.062,.026), '#fbdcc2'), (ell((.010,-.160,.046), .056,.062,.022), '#f29ab4'), (box((.155,-.055,.050), .064,.072,.020,.012), '#fffaf0'), (box((.155,.022,.052), .066,.018,.022,.008), '#e8604c'), ([cap((.155+s*.03,-.13,.046), (.155+s*.03,-.19,.046), .012) for s in (-1,1)], '#c89a62'),
    (extr(star(.055,.027), .022, (.060,.150,.052)), '#ffd24a'), ([e for x, y in ((-.168,-.048),(-.122,-.048),(-.012,-.045),(.032,-.045),(.134,-.045),(.176,-.045)) for e in E_(x, y, .083)], '#3a2c3c')])
bang('bang2', '#f0b44c', '#fff2d8', [(ell((-.19,.0,.040), .190,.118,.024), '#ffffff'), (tube([(-.385,.0,.048), (-.29,.105,.052), (-.19,.135,.054), (-.09,.105,.052), (.005,.0,.048)], .013), '#4a3444'), (ell((-.19,-.004,.056), .082,.084,.022), lambda P, n: mix('#4a8cc4', '#8cd0ee', ss(-P[:,1], -.06, .07))), (ell((-.19,-.004,.070), .042,.044,.016), '#2c2438'), (ell((-.165,.026,.084), .019,.021,.008), '#ffffff'),
    ([cap((-.19+a,.13-abs(a)*.25,.05), (-.19+a*1.35,.205-abs(a)*.30,.05), .010) for a in (-.14,-.05,.05,.14)], '#4a3444'),
    ([ell((.235,-.055,.044), .072,.080,.024)]+[cap((.235+a*.55,.0,.044), (.235+a,.135-abs(a)*.35,.044), .020,.018) for a in (-.066,-.022,.022,.066)]+[cap((.18,-.07,.044), (.118,-.005,.044), .022,.018)], lambda P, n: mix('#f4b898', '#ffdcc4', ss(n[:,1]+n[:,2]*.3, -.3, .9))), (cam(.235,.01,.080,.175,.017), '#e8503f')])
bang('bang3', '#7cbc74', '#e4f6e0', [(box((-.21,-.035,.050), .120,.140,.034,.045), lambda P, n: mix('#4a8cc4', '#8cc8ea', ss(n[:,1]+n[:,2]*.2, -.3, 1))), (box((-.21,-.085,.088), .080,.062,.014,.02), '#ffd25c'), (box((-.21,.065,.084), .112,.032,.016,.014), '#3c78ac'), (ring((-.21,.125,.050), .040, .013, axis='z', n=18), '#3c78ac'), ([ball((-.21,.050,.104), .014)], BRASS),
    ([ell((.20,-.03,.046), .098,.070,.032), ell((.235,.0,.052), .05,.045,.03)], lambda P, n: mix(mix('#8a90b0', '#c4c8dc', ss(n[:,1]+nz3(P,22)*.4, -.5, .8)), '#ffffff', ss(n[:,1]+n[:,2]*.3, 1.0, 1.3))), ([extr(star(.028,.010,4), .012, (.285,.075,.060)), extr(star(.020,.007,4), .012, (.12,.065,.060))], '#ffd84a'), (cam(.20,-.005,.092,.170,.017), '#e8503f')])
# ── đồng hồ hoa 24 giờ: gốc ở tâm mặt, quay +z. Nút: mat, hoa, so, kim (xoay quanh z), cham
g_ = lambda h, r, z=0: (r*math.sin(h*math.pi/12), r*math.cos(h*math.pi/12), z)
def mauGio(h):      # màu hoa theo giờ: đêm lam tím, sáng hồng, trưa vàng, chiều cam
    return {0:'#6c6cc8',1:'#6c6cc8',2:'#7c74cc',3:'#8c7cd0',4:'#b88ad4',5:'#f0a0c4',6:'#f8a8b8',7:'#ffb8a8',8:'#ffd48c',9:'#ffe07a',10:'#ffe468',11:'#ffe45c',12:'#fff07c',13:'#ffe45c',14:'#ffdc5c',15:'#ffcc58',16:'#ffb858',17:'#ff9c58',18:'#f98a64',19:'#f07c84',20:'#d47cb0',21:'#a47ccc',22:'#8474cc',23:'#7070c8'}[h % 24]
@P('dongho')
def f():
    def nen(P, n): a = (np.degrees(np.arctan2(P[:,0], P[:,1])) % 360)/15; r = np.hypot(P[:,0], P[:,1]); d = np.minimum(a, 24-a); q = mix(mix('#4c8c6c', '#a4d870', ss(d+nz3(P,9)*.9, 2.0, 7.5)), '#6cae64', ss(nz3(P, 26, 5), .1, .4)*.45); return q
    L = []; cs = {}
    for h in range(24):
        x, y, _ = g_(h, 1.16); R = .062; cs.setdefault(mauGio(h), []).extend([ell((x+R*math.cos(a+h), y+R*math.sin(a+h), .075), .050,.050,.026) for a in np.arange(5)*2*math.pi/5])
    giua = [ell(g_(h,1.16,.098), .036,.036,.018) for h in range(24)]
    hoa = [(v, k) for k, v in cs.items()]+[(giua, '#fff6d4')]
    return [sculpt('mat', [(cyl((0,0,-.10), (0,0,.045), 1.22,1.22, n=56), nen), (ring((0,0,-.01), 1.30, .078, axis='z', n=56), lambda P, n: mix(mix('#b8b4c8', '#f4ecdc', ss(n[:,1]+n[:,2]*.4, -.6, .8)), '#d8ccc4', ss(np.sin(np.arctan2(P[:,1],P[:,0])*28), .88, 1)*.8)), (ring((0,0,.045), 1.00, .016, axis='z', n=56), CR), ([ell(g_(h,1.0,.055), .018,.018,.012) for h in range(24)], CR),
            ([ell((.13*math.cos(a), .13*math.sin(a), .055), .062,.062,.024) for a in np.arange(8)*math.pi/4], '#fff6ee'), (ball((0,0,.045), .070), '#ffc84a')], .0230, tris_max=3600, clay_amp=.0015),
        sculpt('hoa', hoa, .0165, tris_max=5200, clay_amp=.0006),
        sculpt('so', [(so('24', *g_(0,.79)[:2], .07, .25, .027)+so('6', *g_(6,.80)[:2], .07, .25, .027)+so('12', *g_(12,.79)[:2], .07, .25, .027)+so('18', *g_(18,.78)[:2], .07, .25, .027), '#ffffff'), ([cap((-.26+.075*math.cos(a),.50+.075*math.sin(a),.062), (-.26+.075*math.cos(a+.42),.50+.075*math.sin(a+.42),.062), .008+.020*math.sin((k+.0)/8*math.pi), .008+.020*math.sin((k+1)/8*math.pi)) for k, a in enumerate(np.arange(8)*.42+1.35)], '#fff0b0'), (ell((0,-.48,.062), .058,.058,.020), '#ffc63c'), ([cap((.085*math.cos(a),-.48+.085*math.sin(a),.060), (.118*math.cos(a),-.48+.118*math.sin(a),.060), .011) for a in np.arange(8)*math.pi/4], '#ffc63c')], .0095, tris_max=2600, clay_amp=0),
        sculpt('kim', [([cap((0,-.16,.125), (0,.47,.125), .036,.028)], lambda P, n: mix('#d84c3c', '#ff8a70', ss(n[:,0]*-.5+n[:,1]*.5+n[:,2]*.3, -.3, .9))), (extr([(-.105,.42),(0,.64),(.105,.42),(0,.47)], .050, (0,0,.125)), '#f0604c'), (ball((0,-.18,.125), .052), '#f0604c'), (ball((0,0,.130), .066), BRASS)], .0110, tris_max=800, clay_amp=0, pivot=(0,0,.125)),
        sculpt('cham', [(ell((-.024,.995,.085), .040,.040,.030), lambda P, n: mix('#f0281e', '#ff7a68', ss(n[:,1]+n[:,2]*.4, .5, 1.2)))], .0060, tris_max=300, clay_amp=0, pivot=(-.024,.995,.085))]
@P('tdcon')
def f():      # Trái Đất bé xíu mới sinh, còn đỏ rực
    return sculpt('tdcon', [(ball((0,0,0), .15), lambda P, n: mix(mix('#e0603c', '#ffb04c', ss(n[:,1]+nz3(P,10)*.6, -.5, .7)), '#fff0a0', ss(.10-np.abs(nz3(P, 9, 4)), 0, .08)))], .0085, tris_max=900, clay_amp=.0016)
# ── khủng long gỗ
MAT = lambda x, y, z, r=.030: [(ell((x,y,z), r, r*1.12, r*.7), '#3a2c3c'), (ell((x-r*.25,y+r*.38,z+r*.55), r*.34, r*.36, r*.3), '#ffffff')]
@P('klong1')
def f():      # cổ dài, quay đầu về bên trái (-x). Nút: than, co (cổ và đầu), duoi. Gốc ở chân
    M = wood('#8cc48c', '#5c9c78', 22, 0, 4, .4); B_ = wood('#f4dca8', '#d8b078', 22, 0, 5, .4)
    return [sculpt('than', [(ell((.05,.72,0), .46,.31,.27), M), (ell((.03,.60,.03), .38,.22,.24), B_), ([cap((x,.58,z), (x*1.05,.07,z), .098,.088) for x in (-.24,.32) for z in (-.14,.14)], M), ([ell((x*1.05,.045,z+.01), .105,.045,.105) for x in (-.24,.32) for z in (-.14,.14)], B_), ([ell((x,y,z), .052,.052,.02) for x, y, z in ((.10,.90,.20),(.30,.82,.20),(-.12,.86,.21))], '#f6c25c'), ([ball((-.30,.86,.0), .075)], BRASS)], .0200, tris_max=2000, clay_amp=.0014),
        sculpt('co', [(tube(curve([(-.30,.86,0),(-.50,1.16,0),(-.60,1.50,.0),(-.66,1.78,.0)],5), .150,.092), M), (tube(curve([(-.37,.88,.03),(-.575,1.16,.03),(-.665,1.48,.02)],5), .10,.060), B_), (ell((-.74,1.86,.0), .165,.115,.120), M), (ell((-.855,1.825,.0), .085,.072,.085), B_), ([ell((-.455-.055*k,1.12+.19*k,.118-.012*k), .034,.034,.02) for k in range(3)], '#f6c25c'), (tube([(-.90,1.79,.060),(-.84,1.765,.088),(-.77,1.785,.098)], .008), '#5c4450'), (ell((-.735,1.825,.108), .026,.018,.010), '#f8a0a0')], .0150, tris_max=1900, clay_amp=.0010, pivot=(-.30,.86,0)),
        sculpt('mat', MAT(-.765,1.895,.104,.036), .0050, tris_max=420, clay_amp=0, pivot=(-.30,.86,0)),
        sculpt('duoi', [(tube(curve([(.40,.74,0),(.72,.66,0),(.98,.72,0),(1.18,.88,0)],5), .165,.028), M), ([ell((.66,.79,.06), .036,.036,.02), ell((.86,.755,.05), .028,.028,.02)], '#f6c25c')], .0170, tris_max=700, clay_amp=.0010, pivot=(.42,.74,0))]
@P('klong2')
def f():      # khủng long hai chân bé xinh. Nút: than, dau, duoi
    M = wood('#f4a468', '#d87c4c', 26, 0, 6, .4); B_ = wood('#fff0cc', '#e4c48c', 26, 0, 7, .35)
    return [sculpt('than', [(ell((0,.40,0), .185,.215,.160), M), (ell((-.045,.37,.040), .140,.170,.130), B_), ([cap((x,.28,z), (x-.02,.07,z), .070,.055) for x, z in ((.03,-.095),(.03,.095))], M), ([ell((-.03,.035,z), .095,.036,.062) for z in (-.095,.095)], B_), ([cap((-.14,.44,z), (-.235,.40,z*1.1), .030,.024) for z in (-.10,.12)], M), ([ell((.07,.55,.11), .030,.030,.016), ell((.13,.45,.13), .026,.026,.016)], '#5cb0a8')], .0130, tris_max=1300, clay_amp=.0010),
        sculpt('dau', [(ell((-.045,.72,0), .175,.150,.150), M), (ell((-.185,.675,0), .115,.085,.115), B_), ([ell((-.02+.06*k,.865-.018*k,0), .030,.040,.022) for k in range(3)], '#5cb0a8'), (tube([(-.275,.655,.055),(-.20,.625,.108),(-.11,.645,.128)], .009), '#5c4450'), (ell((-.075,.685,.132), .030,.020,.012), '#f8a0a0')], .0115, tris_max=1300, clay_amp=.0008, pivot=(0,.56,0)),
        sculpt('mat', MAT(-.115,.765,.120,.038), .0050, tris_max=420, clay_amp=0, pivot=(0,.56,0)),
        sculpt('duoi', [(tube(curve([(.12,.34,0),(.30,.26,0),(.46,.30,0),(.56,.40,0)],5), .105,.022), M)], .0130, tris_max=420, clay_amp=.0008, pivot=(.14,.34,0))]
@P('banh')
def f(): return sculpt('banh', [(ball((0,0,0), .105), lambda P, n: mix(mix('#f27a6a', '#fffaf0', ss(np.sin(np.arctan2(P[:,2],P[:,0])*3), -.1, .1)), '#ffd24a', ss(np.abs(P[:,1]), .082, .088)))], .0075, tris_max=600, clay_amp=0)
# ── bãi cất cánh
@P('bangnut')
def f():      # bàn ba nút: 3 (hồng), 2 (vàng), 1 (xanh). Nút nhấn theo hướng (0,-s,-c)
    a = math.radians(38); N_ = (0, math.sin(a), math.cos(a)); T = lambda x, u, w: (x, .66+u*math.cos(a)+w*N_[1], -u*math.sin(a)+w*N_[2])
    BL = lambda P, n: mix(mix('#3f7cae', '#6cb0e0', ss(n[:,1]+n[:,2]*.3, -.5, .6)), '#b4e0f4', ss(n[:,1]*.8+n[:,2]*.4, .6, 1.05)*.7)
    out = [sculpt('than', [(box((0,.66,0), .47,.175,.05,.045,(-38,0,0)), BL), (lathe(curve([(0,0),(.27,0),(.27,.05),(.12,.12),(.10,.50),(.20,.62),(0,.64)],3), n=28), BL), (ring((0,.04,0), .265, .020, n=30), BRASS), ([cyl(T(x,0,.045), T(x,0,.062), .132,.132, n=28) for x in (-.29,0,.29)], CR), (ball((0,.875,-.14), .035), '#ffd24a')], .0120, tris_max=1700, clay_amp=.0004)]
    for t, x, c0, c1 in (('3',-.29,'#e8604c','#ffa08c'), ('2',0,'#f0b02c','#ffe48c'), ('1',.29,'#4cac6c','#a4e4a0')):
        c = T(x,0,.060); d = T(x,0,.105); S = []
        for p, q in zip(S_[t], S_[t][1:]): S.append(cap(T(x+p[0]*.115,p[1]*.115,.116), T(x+q[0]*.115,q[1]*.115,.116), .0120))
        out.append(sculpt('n'+t, [(cyl(c, d, .108,.100, n=30), lambda P, n, c0=c0, c1=c1: mix(c0, c1, ss(n[:,1]+n[:,2]*.3, .1, 1.1))), (S, '#ffffff')], .0070, tris_max=800, clay_amp=0, pivot=c))
    return out
@P('dencong')
def f():      # đèn trên vòm cổng: ba nhóm sáng dần d3 (dưới) → d2 → d1 (đỉnh). Gốc ở mặt đất giữa cổng
    q = lambda a, r=1.30: (r*math.cos(a), 1.12+r*math.sin(a), .17); BN = lambda P, n: mix('#ffce5c', '#fff6cc', ss(n[:,1]+n[:,2]*.5, -.3, 1)); out = []
    G = {'d3': [(s*1.30, y, .17) for s in (-1,1) for y in (.35,.75)], 'd2': [q(x) for x in (.10,.50,math.pi-.50,math.pi-.10)], 'd1': [q(x) for x in (.95,1.57,math.pi-.95)]}
    for k, L in G.items(): out.append(sculpt(k, [([ell(p, .068,.078,.060) for p in L], BN), ([ell((p[0],p[1]+.078,p[2]), .030,.018,.028) for p in L], '#c8803c')], .0120, tris_max=560, clay_amp=0))
    return out
@P('nensao')
def f():      # bầu trời sao bên kia cổng. Gốc ở tâm
    r = np.random.default_rng(9); pts = [(r.uniform(.1,1)**.5*1.22, r.uniform(0,6.28), r.uniform(.010,.026)) for _ in range(34)]
    def M(P, n): d = np.hypot(P[:,0], P[:,1]); a = np.arctan2(P[:,1], P[:,0]); return mix(mix('#4a66c0', '#8c7cdc', ss(nz3(P, 1.6, 3)+np.sin(a*2+d*5)*.35, -.3, .7)), '#9ce4ff', ss(d, .95, 1.38)*.8)
    return [sculpt('nen', [(cyl((0,0,-.02), (0,0,.02), 1.38,1.38, n=56), M)], .0300, tris_max=1500, clay_amp=0), sculpt('sao', [([ell((d*math.cos(a), d*math.sin(a), .026), s,s,.010) for d, a, s in pts], '#fffbe0')], .0090, tris_max=1100, clay_amp=0)]
@P('tem')
def f():      # hình dán câu kết: chiếc máy thời gian
    return sculpt('tem', [(cyl((0,0,-.006), (0,0,.006), .058,.058, n=30), '#fffaf0'), (cyl((0,0,.004), (0,0,.012), .049,.049, n=30), '#cdeefa'), (ell((0,-.008,.015), .040,.013,.007), '#4a8cc4'), (ell((0,-.003,.018), .024,.006,.006), '#fffaf0'), ([box((s*.010,.011,.016), .0075,.0105,.004,.003) for s in (-1,1)], '#e8604c'), (ell((0,-.011,.0215), .0070,.0070,.003), '#ffd45c'), ([cap((s*.020,-.018,.014), (s*.027,-.030,.014), .0026) for s in (-1,1)], '#5c7c98'), (extr(star(.009,.004), .006, (.026,.028,.014)), '#ffd24a')], .0026, tris_max=1100, clay_amp=0)
P.run()
