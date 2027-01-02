# đồ vật chương 5: hoa quả, đèn điện, giàn đèn lồng, đèn gập, hoa đăng, trăng, sổ
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch05/src/_raw/props')
GO, NAU, DO, VA, HO, KEM = '#b88a5e', '#8a5a3c', '#e8604c', '#ffc84a', '#f29eb6', '#fffaf0'
def lat(prof, at=(0,0,0), k=1.0, n=2): return lathe(curve([(a*k, b*k) for a, b in prof], n), at)
def mui(c0, c1, n=8, a=.74, b=.98, amt=.5): return lambda P, n_: mix(c0, c1, ss(np.cos(np.arctan2(P[:,2], P[:,0])*n), a, b)*amt)
# ── mâm quả
@P('buoi')
def f(): return sculpt('q', [(ell((0,.082,0), .088,.082,.088), lambda P, n: mix('#a8c84c', '#e6e87c', ss(n[:,1]+nz3(P,22)*.4, -.5, .9))), (cap((0,.155,0), (.004,.185,0), .007), '#7a8c44'), ([ell((.035,.178,.01), .036,.006,.018, (0,20,14))], '#4f9f4c')], .006, tris_max=900)
@P('chuoi')
def f():      # nải chuối cong cùng một chiều, cuống chụm ở trên bên trái
    T = [([tube([(-.105+.012*abs(k-2), .125-.010*abs(k-2), -.004*k), (-.075, .062, .018*(k-2)), (-.010, .034+.004*(k%2), .036*(k-2)), (.060, .046, .040*(k-2)), (.105, .088, .036*(k-2))], .0215, .012)], lambda P, n: mix('#eeb436', '#ffe67c', ss(n[:,1], -.4, .9))) for k in range(5)]
    return sculpt('q', T+[([cap((-.105,.110,-.006), (-.135,.158,-.008), .022, .013)], '#a8a04c'), ([ball((.107,.091,.036*(k-2)), .009) for k in range(5)], '#7a5c3c')], .0060, tris_max=1700)
@P('thanhlong')
def f():
    L = [ell((math.cos(a)*.052, .062+.02*j, math.sin(a)*.052+.0), .012,.034,.012, (math.sin(a)*32,0,-math.cos(a)*32)) for j in range(2) for a in np.arange(j*.5, 6.2, 1.05)]
    return sculpt('q', [(ell((0,.065,0), .056,.070,.056), lambda P, n: mix('#e04c80', '#ff94b0', ss(n[:,1], -.3, .9))), (L, '#a8cc5c'), ([ell((k*.012,.142,0), .008,.022,.008, (0,0,-k*22)) for k in (-1,0,1)], '#9cc454')], .0056, tris_max=1500)
@P('quyt')
def f(): return sculpt('q', [([ell((x,.040+y,z), .046,.040,.046) for x, y, z in ((-.045,0,.020), (.047,0,.024), (.002,0,-.050), (.002,.062,.002))], lambda P, n: mix('#f08a30', '#ffc060', ss(n[:,1], -.4, .9))), ([ell((.020,.146,.002), .028,.005,.013, (0,15,16)), cap((.002,.138,.002), (.002,.150,.002), .005)], '#4f9f4c')], .0058, tris_max=1300)
# ── đèn điện ngoài phố
@P('dien')
def f():
    cot = sculpt('cot', [([cyl((0,0,0), (0,.10,0), .085, .070), cap((0,.08,0), (0,2.02,0), .026, .022)]+tube([(0,2.0,0), (.03,2.14,0), (.14,2.19,0), (.24,2.14,0)], .017), '#5a7088'), ([lathe([(.012,2.165),(.05,2.155),(.125,2.075),(.118,2.068),(.04,2.12),(.012,2.12)], (.25,0,0))], '#3c80a6')], .010, tris_max=1100)
    bong = sculpt('bong', [([ell((.25,2.055,0), .062,.066,.062)], '#fff2c8')], .008, tris_max=260, clay_amp=0); return [cot, bong]
# ── giàn đèn lồng ngang phố
def motden(x, y, z, r, col, kieu):
    pr = [[(.02,-1.0),(.62,-.80),(1.0,-.1),(.92,.45),(.40,.92),(.02,1.0)], [(.02,-1.05),(.35,-.95),(1.0,-.45),(.96,-.1),(.42,.55),(.22,1.0),(.02,1.02)], [(.02,-1.15),(.55,-.55),(1.0,0),(.55,.55),(.02,1.15)], [(.02,-1.0),(.66,-.95),(.74,0),(.66,.95),(.02,1.0)]][kieu]
    body = lathe(curve([(a*r, b*r*1.05) for a, b in pr], 2) if kieu != 2 else [(a*r, b*r*1.05) for a, b in pr], (x,y,z), n=16)
    col_ = lambda P, n, c=col, x=x, z=z: mix(c, '#fff0c8', ss(np.cos(np.arctan2(P[:,2]-z, P[:,0]-x)*8), .72, .98)*.42)
    return body, col_, [cyl((x,y+r*.98,z), (x,y+r*1.22,z), r*.30), cyl((x,y-r*1.25,z), (x,y-r*.98,z), r*.30)], [cap((x,y-r*1.25,z), (x,y-r*2.35,z), .014, .022)]
def gian(ma, seed):
    r = np.random.default_rng(seed); L = 1.72; X = np.linspace(-L*.82, L*.82, 6); sag = lambda x: -.24*(1-(x/L)**2)
    day = [tube([(x, sag(x), 0) for x in np.linspace(-L, L, 13)], .008)]; go, tua, th = [], [], []
    for k, x in enumerate(X):
        R = .135+.022*((k*seed) % 3); d = .13+.09*(k % 2); y = sag(x)-d-R*1.2; b, c, g, t = motden(x, y, .0, R, ma[k % len(ma)], (k+seed) % 4); th.append((b, c)); go += g; tua += t; day.append(cap((x,sag(x),0), (x,y+R*1.2,0), .006))
    a = sculpt('khung', [(day, '#8e6656'), (go, NAU), (tua, '#d8483c')], .0085, tris_max=1500, clay_amp=0); b = sculpt('den', [(q, c) for q, c in th], .0095, tris_max=2500, clay_amp=.0002); return [a, b]
@P('gian1')
def f(): return gian([DO, VA, HO, '#5aa8c8'], 1)
@P('gian2')
def f(): return gian([VA, '#6cb884', DO, '#b48ad8', HO], 2)
@P('gian3')
def f(): return gian(['#5aa8c8', DO, '#f6a04c', HO, VA], 5)
# ── đèn lồng gập lại được như chiếc dù: gốc ở móc treo
@P('dengap')
def f():
    R, H = .200, .205; pr = [(.030,-1.0), (.62,-.80), (1.0,-.12), (.93,.42), (.42,.90), (.030,1.0)]; body = lathe(curve([(max(.03,a)*R, b*H) for a, b in pr], 3), (0,-.33,0), n=32)
    than = sculpt('than', [(body, lambda P, n: mix(mix('#e8604c', '#f6947c', ss(n[:,1], -.3, .9)), '#fff0c8', ss(np.cos(np.arctan2(P[:,2], P[:,0])*8), .90, .985)*.75))], .0068, tris_max=1900, clay_amp=.0002, pivot=(0,-.33,0))
    treo = sculpt('treo', [(cap((0,0,0), (0,-.10,0), .006), '#8e6656'), (cyl((0,-.13,0), (0,-.095,0), .052, .040), NAU), (ring((0,.004,0), .016, .005, axis='z', n=12), '#e0a84c')], .006, tris_max=420, clay_amp=0)
    duoi = sculpt('duoi', [(cyl((0,-.565,0), (0,-.530,0), .040, .052), NAU), (cap((0,-.570,0), (0,-.70,0), .012, .024), VA), (ball((0,-.585,0), .022), '#d8483c')], .006, tris_max=480, clay_amp=0); return [treo, than, duoi]
# ── ba chiếc hoa đăng: cánh khép lúc đầu, nở ra khi chạm
def canh(n, R, w, h, up, a0, col):
    Q = []
    for k in range(n): a = a0+2*math.pi*k/n; t = math.radians(up); Q.append(ell((math.cos(a)*R, h*.55*math.sin(t)+.020, math.sin(a)*R), w, .0065, h*.62, (-up, 90-math.degrees(a), 0)))
    return Q
def hoadang(c0, c1, c2):
    col = lambda P, n: mix(mix(c0, c1, ss(np.hypot(P[:,0], P[:,2]), .03, .125)), c2, ss(P[:,1], .055, .11)*.7)
    de = sculpt('de', [(cyl((0,0,0), (0,.018,0), .098, .104), '#7cba5c'), ([ell((math.cos(a)*.108, .010, math.sin(a)*.108), .044,.006,.034, (0,-math.degrees(a),0)) for a in np.arange(0, 6.2, 1.047)], '#94d054')], .0055, tris_max=700, clay_amp=.0002)
    ngoai = sculpt('ngoai', [(canh(8, .098, .036, .098, 30, 0, 0), col)], .0048, tris_max=1200, clay_amp=.0002, pivot=(0,.016,0)); trong = sculpt('trong', [(canh(7, .058, .030, .086, 58, .3, 0), lambda P, n: mix(c1, c2, ss(P[:,1], .03, .10)))], .0046, tris_max=1000, clay_amp=.0002, pivot=(0,.016,0))
    nen = sculpt('nen', [(cyl((0,.016,0), (0,.082,0), .021, .019), '#fffaf0'), (cap((0,.082,0), (0,.092,0), .003), '#6a4c44')], .0045, tris_max=240, clay_amp=0); lua = sculpt('lua', [([ell((0,.112,0), .0115,.022,.0115), cap((0,.122,0), (0,.142,0), .007, .001)], grad('#ff9a3c', '#fff0a8', .092, .135))], .0038, tris_max=240, clay_amp=0, pivot=(0,.092,0)); return [de, ngoai, trong, nen, lua]
@P('dangvang')
def f(): return hoadang('#ffdc6c', '#ffb83c', '#fff2b0')
@P('danglam')
def f(): return hoadang('#8cc8ec', '#5a9cd0', '#dcf2fc')
@P('danghong')
def f(): return hoadang('#fbd0dc', '#f6a4bc', '#ffeef2')
# ── đèn trôi trên sông (nhẹ, gộp một mảng)
def doan(seed, n, W_, D_):
    r = np.random.default_rng(seed); S, L, Q = [], [], []; cs = [('#f8b0c8','#ffe4ec'), ('#ffc84a','#fff0b8'), ('#f29a5c','#ffe0b0'), ('#fff0dc','#fffdf4')]
    while len(Q) < n:
        x, z = r.uniform(-W_, W_), r.uniform(-D_, D_)
        if all(math.hypot(x-a, (z-b)*1.4) > .46 for a, b in Q): Q.append((x, z))
    for k, (x, z) in enumerate(Q):
        c = cs[k % 4]; S.append(([ell((x+math.cos(a)*.078, .045, z+math.sin(a)*.078), .036,.058,.036, (math.sin(a)*34, 0, -math.cos(a)*34)) for a in np.arange(0, 6.2, 1.047)]+[cyl((x,0,z), (x,.02,z), .085)], grad(c[0], c[1], .0, .095))); L.append(ell((x,.098,z), .017,.034,.017))
    a = sculpt('sen', S, .013, tris_max=2500, clay_amp=0); b = sculpt('lua', [(L, '#ffe69a')], .008, tris_max=700, clay_amp=0); return [a, b]
@P('doan1')
def f(): return doan(3, 9, 2.4, 1.0)
@P('doan2')
def f(): return doan(8, 9, 2.6, 1.1)
# ── trăng rằm và bóng trăng
@P('trang')
def f(): return sculpt('trang', [(ell((0,0,0), 1.0,1.0,.12), lambda P, n: mix('#fff0b8', '#f0d488', ss(nz3(P, 1.7, 5, 2), .12, .5)*.75))], .035, tris_max=900, clay_amp=0)
@P('bongtrang')
def f():
    r = np.random.default_rng(2); return sculpt('bong', [([ell((r.uniform(-.10,.10)*(1+k*.2), 0, -1.2+k*.30), .56-.030*k+r.uniform(-.08,.08), .006, .050) for k in range(10)], '#fff0b8')], .016, tris_max=900, clay_amp=0)
# ── Sổ Ngày Vui mở, trang phải có hình hoa đăng hiện dần
@P('so')
def f():
    bia = sculpt('bia', [(box((0,.010,0), .232,.010,.158,.008), DO), ([box((s*.112,.026,0), .108,.009,.148,.007) for s in (-1,1)], '#fffdf4'), ([ring((0,.030,-.115+.046*k), .012, .0032, axis='z', n=12) for k in range(6)], '#e0a84c'), ([extr(star(.022,.010), .003, (-.112,.0365,-.095), (-90,0,0))], VA)], .0052, tris_max=1900, clay_amp=.0002)
    trai = sculpt('trai', [([cap((-.112-.062,.0362,z), (-.112+.062,.0362,z), .0016) for z in (-.040,-.012,.016,.044,.072)], '#b8c8dc')], .0030, tris_max=420, clay_amp=0)
    X = .112; petal_ = lambda cx, cz, L, w, a: ell((cx+math.sin(a)*L*.5, .0368, cz-math.cos(a)*L*.5), w, .0022, L*.52, (0,-math.degrees(a),0))
    song = sculpt('song', [([tube([(X-.085+.017*i, .0368, .078+.020*j+(.006 if (i+j) % 2 else -.006)) for i in range(11)], .0030) for j in range(3)], '#5a9cd0')], .0032, tris_max=800, clay_amp=0, pivot=(X,.036,.09))
    hoa = sculpt('hoa', [([petal_(X, .060, .100, .020, a) for a in (-1.25, 1.25)], '#f29ab4'), ([petal_(X, .060, .112, .021, a) for a in (-.75, .75)], '#f8b4c8'), ([petal_(X, .060, .118, .022, a) for a in (-.28, .28)], '#fbd0dc'), (ell((X,.0368,.064), .070,.0025,.013), '#6cb884')], .0034, tris_max=1100, clay_amp=0, pivot=(X,.036,.062))
    lua = sculpt('lua', [([ell((X,.0385,-.078), .012,.0024,.022), cap((X,.0385,-.092), (X,.0385,-.112), .007, .001)], '#ffb03c'), ([cap((X+math.sin(a)*.030,.0385,-.080-math.cos(a)*.030), (X+math.sin(a)*.044,.0385,-.080-math.cos(a)*.044), .0030) for a in (-1.6,-.9,0,.9,1.6)], VA)], .0030, tris_max=520, clay_amp=0, pivot=(X,.036,-.08)); return [bia, trai, song, hoa, lua]
@P('but')
def f(): return sculpt('but', [(cap((0,.030,0), (0,.180,0), .0105, .0105), '#f29ab4'), (cap((0,.004,0), (0,.030,0), .0022, .0100), '#ffe2b8'), (ball((0,.186,0), .0118), VA)], .0040, tris_max=420)
P.run()
