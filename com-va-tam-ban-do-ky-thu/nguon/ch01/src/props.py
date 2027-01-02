# đồ vật chương 1
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *
from chu3d import chu
from nha_com import gau_prims, chan_prims, CUA_R
P = Props('/home/user/book/ch01/src/_raw/props')
KEM, GO, GOD, VANG = '#fffaf0', '#e2b886', '#b98a62', '#f6c65c'
GIAY = lambda P, n: mix('#f3e6c8', '#fffdf4', ss(n[:,2]+n[:,1]*.4, -.4, .8))
def ngua(ob):      # mặt trước quay lên
    return ob
@P('rem')
def f():      # hai cánh rèm vàng, gốc ở giữa thanh treo; mỗi cánh xoay quanh mép ngoài, kéo ngang là gom lại
    L, H = 1.02, 1.74; out = []
    for s, nm in ((-1,'trai'), (1,'phai')):
        def mat(u, v, s=s): x = s*L*(1-u*1.0); d = .5+.5*v; return np.stack([x, -.03-H*v, .030*np.sin(u*2*np.pi*6.5)*d+.010*np.sin(u*23)], 1)
        def mau(P, n): y = -P[:,1]; g = mix('#f3b944', '#ffe69c', ss(np.sin(np.abs(P[:,0])/L*2*np.pi*6.5+.5), -.7, .9)); return np.where((np.abs(y-(H-.10)) < .035)[:,None], hexrgb('#fffaf0'), g)
        a = grid('t', mat, 66, edges(9, ((H-.10-.035)/H, (H-.10+.035)/H)), mau, wrap=False, flip=s > 0); b = grid('s', lambda u, v: mat(u, v)-np.array([0,0,.006]), 40, 5, '#f0bc58', wrap=False, flip=s < 0); out.append(fuse(nm, [a, b], pivot=(s*L, 0, 0)))
    T = sculpt('thanh', [([cap((-1.12,.02,0), (1.12,.02,0), .020)], GOD), ([ball((q*1.14,.02,0), .042) for q in (-1,1)], VANG)], .010, tris_max=500, clay_amp=0)
    return out+[T]
@P('daivai')
def f(): return [sculpt(nm, [(ell((s*.88,-.92,.03), .105,.026,.055), KEM), (ball((s*.88,-.92,.085), .022), VANG)], .008, tris_max=260, clay_amp=0) for s, nm in ((-1,'trai'),(1,'phai'))]
@P('canhcua')
def f():      # hai cánh cửa sổ nửa vòng tròn, bản lề ở mép ngoài; 'kinh' là kính trong
    out = []; R = CUA_R-.02
    for s, nm in ((-1,'trai'), (1,'phai')):
        v = [cap((s*R*math.cos(a),R*math.sin(a),0), (s*R*math.cos(a+.2618),R*math.sin(a+.2618),0), .024) for a in np.arange(-math.pi/2, math.pi/2-.01, .2618)]+[cap((s*.022,-R,0), (s*.022,R,0), .021), cap((s*.022,0,0), (s*R,0,0), .015)]
        k = sculpt(nm, [(v, KEM), (ball((s*.05,-.06,.035), .020), VANG)], .009, tris_max=1000, clay_amp=0, pivot=(s*R,0,0))
        pts = [(s*R*.97*math.cos(a), R*.97*math.sin(a)) for a in np.linspace(-math.pi/2, math.pi/2, 13)]; g = sculpt('kinh'+nm, [(extr(pts, .008, (0,0,0)), '#d4eefa')], .012, tris_max=160, clay_amp=0, ao=0, jitter=0, pivot=(s*R,0,0)); g.parent = k; g.location = (0,0,0); out.append(k)
    return out
@P('gaubong')
def f(): return sculpt('gaubong', gau_prims(1.12), .0085, tris_max=2300)
@P('chan')
def f():      # 'phong' có người nằm bên trong, 'gon' đã vén xuống cuối giường
    from nha_com import _hoa_chan as H
    ph = sculpt('phong', [([ell((-.02,.11,.02), .62,.150,.27,(0,0,-3)), ell((-.36,.13,.03), .26,.165,.27), ell((.34,.075,0), .30,.105,.30), box((.02,.030,.0), .60,.034,.445,.03), box((.02,-.085,.452), .60,.130,.018,.016)], H), (cap((-.555,.105,-.26), (-.555,.105,.30), .036), KEM)], .015, tris_max=2300, clay_amp=.004)
    go = sculpt('gon', [([ell((.40,.055,-.05), .22,.075,.36,(0,8,0)), ell((.28,.045,.12), .17,.060,.26,(0,-14,0)), ell((.48,.080,.10), .13,.080,.28), box((.40,-.085,.452), .21,.130,.018,.016), ell((.40,.03,.43), .20,.045,.045)], H), (tube([(.10,.040,-.30),(.13,.052,-.05),(.11,.050,.20),(.20,.045,.42)], .034), KEM)], .015, tris_max=1900, clay_amp=.005)
    return [ph, go]
@P('cuon')
def f():      # cuộn giấy: 'to' = tờ giấy trải (co theo x từ mép trái), 'ong' = phần còn cuộn, 'no' = nơ, 'day' = dây buộc. Nằm ngang, gốc giữa mặt dưới
    WT, HT = .62, .44
    def mat(u, v): x = -WT/2+WT*u; return np.stack([x, .004+.022*np.exp(-((u)/.07)**2)+.004*np.sin(u*9+v*3)*u, -HT/2+HT*v], 1)
    to = fuse('to', [grid('a', mat, 22, 8, lambda P, n: mix('#fff6e0', '#fffef8', ss(nz3(P, 9), -.5, .6)), wrap=False, flip=False), grid('b', lambda u, v: mat(u, v)-np.array([0,.004,0]), 12, 4, '#ead9b4', wrap=False, flip=True)], pivot=(-WT/2,0,0))
    def xoan(P, n): r = np.hypot(P[:,1], P[:,0]+WT/2); return np.where((np.abs(n[:,2]) > .75)[:,None], mix('#fffaf0', '#c9ac7c', ss(np.sin(r*300), .1, .8)), mix('#f4e4c0', '#fffdf2', ss(n[:,1]*.7+n[:,0]*-.3, -.5, .8)))
    ong = sculpt('ong', [(cyl((-WT/2,0,-HT/2), (-WT/2,0,HT/2), .050, n=30), xoan)], .0065, tris_max=900, clay_amp=0, pivot=(-WT/2,0,0))
    ong.location = Vector(B((-WT/2,.050,0)))
    R = '#e8604c'; C = (-WT/2, .100, 0)
    day = sculpt('day', [(ring((-WT/2,.050,0), .0525, .0085, axis='z', n=22), R), (ring((-WT/2,.050,.0), .0530, .0085, axis='z', n=22), R)], .0045, tris_max=360, clay_amp=0)
    no = sculpt('no', [([ell((C[0],C[1]+.028,-.052), .020,.030,.046,(22,0,0)), ell((C[0],C[1]+.028,.052), .020,.030,.046,(-22,0,0)), ball((C[0],C[1]+.010,0), .019), ell((C[0]+.030,C[1]-.006,-.040), .036,.009,.020,(0,40,-18)), ell((C[0]+.030,C[1]-.006,.040), .036,.009,.020,(0,-40,-18))], lambda P, n: mix('#d84c40', '#ff9a84', ss(n[:,1]+nz3(P, 40)*.3, -.3, .9)))], .0050, tris_max=1100, pivot=(C[0],C[1],0))
    return [to, ong, day, no]
def bong(nm, c, c2):
    @P(nm)
    def f():
        q = sculpt('qua', [(ell((0,.98,0), .165,.200,.165), lambda P, n: mix(mix(c, c2, ss(n[:,1]*.5+n[:,2]*.4-n[:,0]*.4, -.1, .9)), '#ffffff', ss(n[:,1]*.6+n[:,2]*.6-n[:,0]*.5, .93, 1.0)*.85)), (cyl((0,.765,0), (0,.790,0), .024, .010), c)], .010, tris_max=900, clay_amp=0)
        d = sculpt('day', [(tube([(.012*math.sin(t*7),.77*t,.0) for t in np.linspace(0,1,9)], .0042), KEM)], .0045, tris_max=360, clay_amp=0); return [q, d]
bong('bonghong', '#ee6a9c', '#ffb4cc'); bong('bongtim', '#8e6ed0', '#cdb8f4')
@P('am')
def f():      # ấm nước men lam có nắp
    LA = lambda P, n: mix('#e0604c', '#ff9c84', ss(n[:,1]*.6+n[:,2]*.5, -.4, .9)); th = sculpt('than', [(lathe(curve([(0,0),(.105,0),(.128,.05),(.112,.12),(.062,.155),(0,.158)], 4)), LA), (cap((.10,.07,0), (.185,.140,0), .026, .015), LA), (tube([(-.075,.135,0),(-.085,.215,0),(0,.250,0),(.085,.215,0),(.075,.135,0)], .012), '#6a5668'), (ring((0,.052,0), .129, .005, n=26), KEM)], .0065, tris_max=1700)
    na = sculpt('nap', [(lathe([(0,.155),(.058,.155),(.050,.172),(0,.180)]), LA), (ball((0,.190,0), .015), VANG)], .006, tris_max=300, pivot=(-.05,.157,0)); return [th, na]
@P('dia3')
def f():      # đúng ba quả: táo, cam, lê
    TAO = lambda P, n: mix('#d8443c', '#ff9070', ss(n[:,1]*.6+n[:,2]*.4+nz3(P, 30)*.2, -.4, .9))
    return [sculpt('dia', [(lathe([(0,0),(.09,0),(.165,.026),(.170,.034),(.09,.012),(0,.012)]), lambda P, n: np.where((np.hypot(P[:,0],P[:,2]) > .140)[:,None], hexrgb('#5fa8c0'), hexrgb('#fffaf0')))], .007, tris_max=700, clay_amp=0),
        sculpt('qua', [([ell((-.075,.070,.030), .062,.058,.062)], TAO), (cap((-.075,.120,.030), (-.068,.150,.030), .005), '#7a5648'), (ell((-.050,.142,.032), .022,.006,.012,(0,0,24)), '#6cb450'),
            (ball((.060,.066,.050), .058), lambda P, n: mix('#f09030', '#ffd074', ss(n[:,1]*.6+n[:,2]*.4+nz3(P, 60)*.2, -.4, .9))), (ell((.060,.125,.050), .012,.005,.012), '#5a9c48'),
            ([ell((.012,.062,-.065), .058,.056,.058), ell((.012,.122,-.065), .034,.046,.034)], lambda P, n: mix('#a4c850', '#ecf49c', ss(n[:,1]*.5+n[:,2]*.5, -.4, .9))), (cap((.012,.160,-.065), (.020,.190,-.062), .005), '#7a5648')], .0065, tris_max=2000)]
@P('bang')
def f():      # bảng nghiêng dựng la bàn, gốc ở giữa cạnh dưới, mặt bảng nhìn +z (đặt rot [-25,0,0]); bốn ô chờ quanh la bàn tâm (0,.33)
    v = lambda x, y, hx=.108, hy=.066: [box((x,y+t*hy,.019), hx, .006, .004, .003) for t in (-1,1)]+[box((x+t*hx,y,.019), .006, hy, .004, .003) for t in (-1,1)]
    g = sculpt('go', [(box((0,.355,0), .440,.355,.016,.030), lambda P, n: mix('#fff8e8', '#fdeccc', ss(nz3(P*np.array([1,6,1]), 5), -.3, .8))), ([box((0,.355+t*.340,.010), .428,.015,.014,.008) for t in (-1,1)]+[box((t*.425,.355,.010), .015,.345,.014,.008) for t in (-1,1)], '#4a88a6'), (cyl((0,.33,.012), (0,.33,.022), .192, n=40), '#cfe8ea'),
        (v(0,.635)+v(0,.080)+v(-.310,.33)+v(.310,.33), '#8cc0cc'), ([box((s*.30,.010,.040), .05,.012,.045,.008) for s in (-1,1)], '#b98a62')], .0085, tris_max=3000, clay_amp=0, ao=.12, jitter=.01)
    return g
def the(nm, chu_, c, c2):
    @P(nm)
    def f():      # thẻ gỗ có chữ nổi, gốc ở giữa thẻ
        t = sculpt('go', [(box((0,0,.009), .102,.060,.010,.016), lambda P, n: mix(c, c2, ss(P[:,1], -.06, .06)))], .0055, tris_max=420, clay_amp=0, jitter=.01); return [t, chu('chu', chu_, .098, .007, (0,-.030,.0185), KEM, w_max=.165)]
the('thebac', 'Bắc', '#dc5444', '#f0826c'); the('thenam', 'Nam', '#3f7fa4', '#62a6c4'); the('thedong', 'Đông', '#e09a2c', '#f6bc4c'); the('thetay', 'Tây', '#458a70', '#6cb48c')
@P('xichdu')
def f():      # xích đu gỗ, gốc ở chỗ buộc trên cành
    return sculpt('xichdu', [([cap((s*.21,0,0), (s*.21,-1.62,0), .011) for s in (-1,1)], '#ecd8b0'), (box((0,-1.63,0), .27,.018,.105,.010), '#f0826c')], .010, tris_max=700, clay_amp=0)
@P('muiten')
def f():      # mũi tên vàng chỉ hướng Đông, gốc ở đuôi, chỉ về +x
    return sculpt('muiten', [(extr([(0,-.028),(.17,-.028),(.17,-.072),(.29,0),(.17,.072),(.17,.028),(0,.028)], .030), lambda P, n: mix('#f2a43c', '#ffe08a', ss(n[:,1]*.6+n[:,2]*.6, -.2, .9)))], .0065, tris_max=500, clay_amp=0)
P.run()
