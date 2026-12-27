# đồ vật chương 6 · Một cây làm chẳng nên non
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch06/src/_raw/props')
KEM, SOT = '#fff4dc', '#e8604c'
def tranh():      # ba cây chụm lại trên quả đồi, năm bạn kiến đẩy chiếc bánh cuộn
    cay_ = lambda x, y, s, c0, c1: [(cap((x,y-.075*s,.006), (x,y,.008), .010*s, .008*s), '#9a6a52'), (ell((x,y+.045*s,.010), .060*s,.066*s,.018), grad(c0, c1, y-.02*s, y+.10*s))]
    kien_ = [([ball((-.152+.036*k,-.118+.006*(k%2),.026), .0125) for k in range(5)]+[ball((-.140+.036*k,-.105+.006*(k%2),.028), .0095) for k in range(5)], '#c9573a')]
    return [(ell((0,.055,-.004), .235,.235,.010), grad('#fff0cc', '#8ecbe8', -.14, .22)), (ell((.0,-.165,-.002), .232,.105,.010), '#9cc45c'), (ell((.01,-.075,.000), .165,.085,.010), '#7cb45c'), (ball((-.145,.165,.006), .026), '#ffd45c')
        ]+cay_(-.075,.045,1.0,'#e08a3c','#ffd45c')+cay_(.085,.040,1.0,'#dc6a48','#ffb85c')+cay_(.005,.080,1.35,'#4f9a6a','#b4dc6c')+kien_+[(cyl((.075,-.110,.012), (.075,-.110,.040), .040), '#f0b45c'), (ring((.075,-.110,.041), .021, .0045, axis='z', n=18), KEM), (ball((.075,-.110,.040), .007), KEM)]
trang5(P, 6, tranh)
# ── chiếc bánh bông lan cuộn: trục dọc z, mặt cắt xoắn kem quay ra trước; gốc = tâm mặt đất dưới bánh khi chưa lăn
R0, L0 = .195, .125
@P('banh')
def f():
    sp = [((.022+.0205*a)*math.cos(a), R0+(.022+.0205*a)*math.sin(a)) for a in np.linspace(.3, 7.2, 40)]
    vo = lambda P, n: mix(mix('#c9803c', '#f0b45c', ss(n[:,1]*.6+n[:,0]*-.4, -.7, .8)), '#ffe6a4', (np.abs(P[:,2]) > L0-.012)*1.0)
    fr = [([tube([(x,y,s*(L0+.001)) for x, y in sp], .0100) for s in (-1,1)], '#fff6e6')]
    fr += [([ell((.02+.115*math.cos(a)*.0+(-.01+.012*k),R0*2-.004-.010*abs(k-1.5),-.075+.05*k), .040,.018,.030) for k in range(4)], '#fffaf0')] if 0 else []
    duong = [([ball((R0*.985*math.sin(a), R0+R0*.985*math.cos(a), z), .010) for a, z in [(i*.9, ((i*37)%19-9)/9*.085) for i in range(14)]], '#fff6e2')]
    return sculpt('cuon', [(cyl((0,R0,-L0), (0,R0,L0), R0, n=44), vo)]+fr+duong, .0068, tris_max=2300, pivot=(0,R0,0))
@P('mu')
def f():      # mũ lá xanh của chú kiến nhỏ, có nụ hoa vàng; gốc = chỗ đội
    return sculpt('mu', [(ell((0,.006,0), .056,.007,.050), lambda P, n: mix('#3f9c5c', '#a4dc5c', ss(n[:,1], -.2, .9))), (ell((0,.020,-.002), .034,.026,.032), '#5cb85c'), (cap((0,.040,0), (.008,.062,-.004), .004), '#3f8f54'), (ball((.009,.068,-.004), .011), '#ffd23c')], .0034, tris_max=520)
@P('co')
def f():      # bụi cỏ để chạm: lá cong, vài bông cúc
    r = np.random.default_rng(3); L = []
    for i in range(20):
        a = r.uniform(0, 6.28); d = r.uniform(.0,.055); h = r.uniform(.15,.26); b = r.uniform(.05,.12); x, z = math.cos(a)*d*1.5, math.sin(a)*d
        L.append(tube([(x,0,z), (x+math.cos(a)*b*.3,h*.55,z+math.sin(a)*b*.3), (x+math.cos(a)*b,h,z+math.sin(a)*b*.8)], .0125, .0035))
    hoa = [(.05,.215,.055), (-.075,.18,.06), (.0,.25,.02)]
    return sculpt('co', [(L, grad('#3c8f4c', '#b8e464', .0, .22)), ([ell((x+math.cos(q)*.019,y+math.sin(q)*.019,z), .0135,.0135,.007) for x, y, z in hoa for q in np.arange(0,6.2,1.257)], '#fffaf0'), ([ball((x,y,z+.006), .0125) for x, y, z in hoa], '#ffc83c'), ([cap((x*.4,.05,z*.6), (x,y,z-.004), .0045) for x, y, z in hoa], '#4f9c4c')], .0062, tris_max=1500)
# ── đồ chơi của Ngô
@P('xe')
def f():      # xe tải gỗ: đầu đỏ, thùng xanh, dài 0.34
    b = [([ell((x,.045,z), .045,.045,.018) for x in (-.105,.095) for z in (-.078,.078)], '#3a4a64'), ([ell((x,.045,s*.094), .019,.019,.008) for x in (-.105,.095) for s in (-1,1)], '#ffe08a')]
    return sculpt('xe', [(box((0,.066,0), .165,.018,.070,.010), '#d8a05c'), (box((-.060,.128,0), .100,.050,.074,.012), '#3f8fc0'), (box((-.060,.176,0), .082,.010,.056,.006), '#ffe2a0'), (box((.105,.128,0), .052,.066,.072,.020), SOT), (box((.140,.150,0), .020,.026,.056,.008), '#cfeef8'), ([box((.105,.152,s*.070), .030,.024,.006,.005) for s in (-1,1)], '#cfeef8'), ([ball((.160,.092,s*.045), .012) for s in (-1,1)], '#fff2a0')]+b, .0062, tris_max=1700)
@P('bong')
def f():      # bóng vải sáu múi
    def mui(P, n): k = np.floor((np.arctan2(P[:,0], P[:,2])+math.pi)/(math.pi/3)).astype(int) % 3; C = [hexrgb('#f0584c'), hexrgb('#fff6e4'), hexrgb('#3c8fc4')]; return np.array(C)[k]
    return sculpt('bong', [(ball((0,.125,0), .125), mui), (ell((0,.246,0), .026,.008,.026), '#ffcf4c')], .0055, tris_max=1500)
@P('tho')
def f():      # thỏ bông may tay, tai dài, nơ xanh
    c = lambda P, n: mix('#e89ab0', '#ffd8e2', ss(n[:,1]+n[:,2]*.5, -.6, .8))
    return sculpt('tho', [([ell((0,.095,0), .078,.085,.068), ell((0,.215,.006), .072,.066,.062)]+[cap((s*.030,.265,0), (s*.052,.375,-.012), .023, .019) for s in (-1,1)]+[cap((s*.065,.120,.02), (s*.115,.075,.045), .023, .024) for s in (-1,1)]+[cap((s*.040,.032,.03), (s*.056,.026,.105), .030, .032) for s in (-1,1)], c), (ell((0,.090,.052), .046,.052,.024), '#fff4ea'), ([ell((s*.034,.285+.05,.010), .010,.034,.006,(0,0,-s*10)) for s in (-1,1)], '#fff0f0'), ([ball((s*.028,.226,.063), .0125) for s in (-1,1)], '#38303c'), (ball((0,.205,.068), .0085), '#e0607c'), ([ell((s*.026,.158,.060), .022,.014,.010,(0,0,s*18)) for s in (-1,1)]+[ball((0,.158,.064), .009)], '#3c90b8')], .0056, tris_max=1900)
@P('trong')
def f():      # trống con: tang đỏ, mặt kem, dây vàng, hai dùi
    z = [(.106*math.sin(a), .030+.105*(i%2), .106*math.cos(a)) for i, a in enumerate(np.linspace(0, 2*math.pi, 17))]
    return sculpt('trong', [(cyl((0,.012,0), (0,.152,0), .102), '#d8483c'), (cyl((0,.150,0), (0,.166,0), .096), '#fff4dc'), ([ring((0,y,0), .102, .011) for y in (.018,.150)], '#3f88b8'), (tube(z, .0052), '#ffd45c'), ([cap((-.07,.178,.05), (.085,.182,-.03), .0075), cap((-.045,.178,-.055), (.090,.186,.035), .0075)], '#e0b07c'), ([ball((.090,.184,-.033), .015), ball((.096,.189,.038), .015)], '#ffd45c')], .0056, tris_max=1900)
@P('maybay')
def f():      # máy bay gỗ cánh xanh ngọc
    return sculpt('maybay', [([cap((-.150,.085,0), (.095,.080,0), .026, .048)], '#ffd05c'), (ball((.132,.080,0), .032), SOT), (box((.020,.092,0), .044,.010,.205,.008), '#3f9a94'), (box((-.150,.095,0), .026,.008,.082,.006), '#3f9a94'), (box((-.158,.128,0), .024,.038,.008,.006), SOT), (ell((.030,.122,0), .034,.024,.026), '#bfe8f4'), (box((.166,.080,0), .006,.075,.013,.005), '#8a5c4c'), ([ell((.045,.030,s*.055), .028,.028,.012) for s in (-1,1)], '#3a4a64'), ([cap((.045,.030,s*.050), (.030,.070,s*.030), .007) for s in (-1,1)], '#8a5c4c')], .0058, tris_max=1700)
@P('khoi')
def f():      # 'vung' = khối gỗ vương vãi trên sàn, 'xep' = lâu đài xếp ngay ngắn
    C = ['#f0584c', '#3c90c4', '#ffc840', '#57b07c', '#f0905c', '#8a78c8']; S = .040
    v = [(box((-.13,.040,.02), S,S,S,.007,(0,24,0)), C[0]), (box((.02,.040,.09), S,S,S,.007,(0,-18,0)), C[1]), (box((.14,.040,-.03), S,S,S,.007,(0,40,0)), C[2]), (box((-.01,.040,-.08), S,S,S,.007,(0,10,0)), C[3]), (cyl((.13,.036,.115), (.215,.036,.09), .036), C[4]), (extr([(-.05,-.035), (.05,-.035), (0,.050)], .07, (-.115,.036,.130), (0,30,0)), C[5])]
    x = [(box((-.085,.040,0), S,S,S,.007), C[0]), (box((0,.040,0), S,S,S,.007), C[1]), (box((.085,.040,0), S,S,S,.007), C[2]), (box((-.043,.121,0), S,S,S,.007), C[3]), (cyl((.044,.081,0), (.044,.160,0), .036), C[4]), (extr([(-.052,-.035), (.052,-.035), (0,.050)], .07, (-.043,.197,0)), C[5])]
    return [sculpt('vung', v, .0058, tris_max=1100), sculpt('xep', x, .0058, tris_max=1100)]
P.run()
