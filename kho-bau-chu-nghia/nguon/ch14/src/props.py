# đồ vật chương 14
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch14/src/_raw/props')
def tranh():      # hai quầy bánh nhỏ hồng và xanh, ở giữa là bóng lời nói có trái tim
    def quay(x, c, c2): return [(box((x,-.085,.014), .060,.034,.016,.006), c), (box((x,-.046,.016), .068,.007,.020,.004), '#f6cc8c'), ([cap((x+s*.056,-.05,.008), (x+s*.056,.052,.008), .0055) for s in (-1,1)], '#fffaf0'), ([ell((x+(k-1.5)*.036,.052,.016), .020,.018,.016) for k in (0,2)], c), ([ell((x+(k-1.5)*.036,.052,.016), .020,.018,.016) for k in (1,3)], '#fffaf0'), (box((x,.070,.010), .074,.013,.018,.006), c), (ball((x,-.012,.012), .024), '#f6d2b4'), (ell((x,.002,.009), .027,.021,.022), c2), ([ell((x+(k-1)*.034,-.030,.026), .013,.010,.012) for k in range(3)], '#ffd45c')]
    tim = [(math.sin(t)**3*.040, (13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))*.0025) for t in np.linspace(0, 2*math.pi, 26, endpoint=False)]
    return [(ell((0,.055,-.004), .235,.235,.010), grad('#d8f0f6', '#94d4ec', -.16, .28)), (ell((0,-.150,-.002), .238,.100,.010), '#f6e2b8'), (ell((0,-.056,-.003), .222,.024,.010), '#6cc0dc')]+quay(-.118, '#f48aa8', '#7a4a3c')+quay(.118, '#58b89c', '#fff2d8')+[(ell((0,.158,.006), .088,.058,.012), '#ffffff'), (cap((-.02,.115,.006), (-.045,.080,.006), .016, .003), '#ffffff'), (extr(tim, .012, (0,.158,.018)), '#ee5a72')]
trang5(P, 14, tranh)
def the_cau(name, dong, vien):      # thẻ câu hình bóng lời nói, đứng trên chân gỗ nhỏ, chữ đọc rõ từ xa
    hx, hy, cy = .335, .165, .235; sz = .118
    than = sculpt('go', [(box((0,cy,0), hx+.016, hy+.016, .013, .012), vien), (cap((.0,cy-hy+.01,0), (.0,.030,0), .030, .014), vien), (box((0,cy,.006), hx, hy, .013, .012), '#fffaf0'), (box((0,.014,0), .120,.014,.048,.008), '#d8a064')], .0085, tris_max=900, clay_amp=0)
    n = len(dong); w = max(rong(d, sz) for d in dong); k = min(1, .55/w); s = sz*k; L = [chu(f'c{i}', d, s, .010, (0, cy+((n-1)/2-i)*s*1.18-s*.30, .018), INK) for i, d in enumerate(dong)]
    return fuse(name, [than]+L)
for ten, dong, vien in (('cau1a', ('Bạn muốn', 'mua gì ạ?'), '#4f9ac4'), ('cau1b', ('Mua gì?', 'Nhanh lên!'), '#f2a03c'), ('cau2a', ('Bạn trả tiền', 'giúp mình nhé!'), '#f2a03c'), ('cau2b', ('Trả tiền', 'đi!'), '#4f9ac4'), ('cau3a', ('Xin lỗi, bạn', 'đợi xíu nhé!'), '#4f9ac4'), ('cau3b', ('Đợi', 'đi!'), '#f2a03c')):
    P(ten)(lambda ten=ten, dong=dong, vien=vien: the_cau('the', dong, vien))
@P('goi')
def f():      # túi giấy đựng bánh, bánh thò lên miệng túi
    return sculpt('goi', [(box((0,.085,0), .075,.085,.048,.010), lambda P, n: mix('#e8b880', '#f8dcb0', ss(P[:,1], .0, .17))), (ell((0,.075,.046), .040,.040,.007), '#f48aa8'), ([ring((-.028,.185,.0), .034,.018,axis='z')], '#f49ab4'), (ell((.034,.180,0), .032,.040,.030), '#d8924c')], .0056, tris_max=1100)
@P('hopbanh')
def f():      # hộp bánh giấy đậy kín, nơ xanh
    return sculpt('hop', [(box((0,.080,0), .150,.080,.115,.012), '#ffd8a0'), (box((0,.152,0), .160,.024,.125,.010), '#f48aa8'), ([box((0,.088,0), .020,.0905,.128,.006), box((0,.088,0), .1625,.0905,.020,.006)], '#2f8fa8'), ([ell((s*.050,.196,0), .048,.026,.026,(0,0,s*22)) for s in (-1,1)], '#3fa4bc'), (ball((0,.190,0), .022), '#2f8fa8')], .0062, tris_max=1500)
@P('dia')
def f():      # đĩa đựng tiền trên quầy
    return sculpt('dia', [(cyl((0,0,0), (0,.012,0), .070, .078), '#4f9ac4'), (cyl((0,.010,0), (0,.015,0), .062), '#d4eef4')], .0050, tris_max=420)
@P('xu')
def f(): return sculpt('xu', [(cyl((0,0,0), (0,.012,0), .032), '#f2b83c'), (cyl((0,.010,0), (0,.015,0), .022), '#ffe08c')], .0040, tris_max=420)
@P('chuong')
def f():      # chuông gió treo ở mép mái quầy Đậu, gốc xoay ở móc treo
    return sculpt('chuong', [(cap((0,0,0), (0,-.10,0), .004), '#fffaf0'), (cyl((0,-.12,0), (0,-.10,0), .070), '#3f9490'), ([cap((.048*math.cos(a),-.13,.048*math.sin(a)), (.048*math.cos(a),-.27-.03*k,.048*math.sin(a)), .010) for k, a in enumerate(np.linspace(0, 5.1, 5))], '#c4dcec'), (cap((0,-.12,0), (0,-.40,0), .004), '#fffaf0'), (ell((0,-.42,0), .030,.036,.010), '#f6bc3c')], .0060, tris_max=1100, pivot=(0,0,0))
P.run()
