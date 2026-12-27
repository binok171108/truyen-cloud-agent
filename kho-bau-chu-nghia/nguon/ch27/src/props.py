# đồ vật chương 27
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch27/src/_raw/props')
HO, HO1, HO2 = '#f0709c', '#ffa8c4', '#d8507e'
KEM = lambda P, n: mix('#f9a8c0', '#ffe4ec', ss(n[:,1]+n[:,2]*.3, -.2, 1.0))
TIM = [(math.sin(t)**3*1.0, (13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/16) for t in np.linspace(0, 2*math.pi, 26, endpoint=False)]
tim = lambda s, x, y, z, d=.010: extr([(a*s, b*s) for a, b in TIM], d, (x,y,z))
def no(x, y, z, s=1.0, dep=.03):      # nơ nhìn thẳng
    return [([ell((x+k*.080*s,y+.010*s,z), .078*s,.050*s,dep*s,(0,0,k*18)) for k in (-1,1)], lambda P, n: mix(HO, HO1, ss(n[:,1]+n[:,2]*.4, -.2, 1.0))), ([ell((x+k*.082*s,y+.010*s,z+dep*s*.75), .036*s,.018*s,dep*s*.4,(0,0,k*18)) for k in (-1,1)], HO2), (ell((x,y,z+dep*.3*s), .034*s,.034*s,dep*1.05*s), HO)]
def huou(x, y, s):      # chú hươu nhỏ đang chạy
    return [([ell((x,y,.012), .064*s,.036*s,.018), cap((x+.045*s,y+.012*s,.012), (x+.078*s,y+.070*s,.012), .019*s, .014*s)], '#e09a58'), (ell((x+.092*s,y+.080*s,.014), .028*s,.019*s,.016,(0,0,-14)), '#eeb070'), ([cap((x+a*s,y-.020*s,.012), (x+b*s,y-.082*s,.012), .0100*s, .0065*s) for a, b in ((.044,.092), (.030,.052), (-.040,-.022), (-.050,-.094))], '#c87c44'), ([cap((x+.074*s,y+.092*s,.012), (x+.058*s,y+.142*s,.012), .0050*s), cap((x+.066*s,y+.116*s,.012), (x+.044*s,y+.122*s,.012), .0042*s), cap((x+.088*s,y+.094*s,.012), (x+.096*s,y+.142*s,.012), .0050*s), cap((x+.092*s,y+.118*s,.012), (x+.112*s,y+.128*s,.012), .0042*s)], '#9a6648'),
        ([ell((x+a*s,y+b*s,.029), .0085*s,.0070*s,.004) for a, b in ((-.030,.012), (-.006,.018), (.018,.010), (-.016,-.006))], '#fff2d4'), (ball((x+.098*s,y+.084*s,.030), .0055*s), '#3a3040'), (ell((x-.066*s,y+.014*s,.012), .014*s,.010*s,.010,(0,0,30)), '#fff2d4')]
def tranh():      # hươu chạy theo con đường vừa vẽ, cây bút lông đang vẽ tiếp
    duong = tube([(-.175,-.165,.010), (-.090,-.128,.010), (-.020,-.120,.010), (.050,-.100,.010), (.085,-.055,.010), (.125,-.018,.010)], .021)
    return [(ell((0,.055,-.004), .235,.235,.010), grad('#fff0c8', '#94d4ec', -.16, .28)), (ell((-.10,-.020,-.004), .150,.075,.010), '#a4d880'), (ell((.12,-.010,-.005), .115,.060,.010), '#8ccc90'), (ell((0,-.140,-.002), .238,.112,.010), '#8cc860'), (duong, '#ffe8b0')]+huou(-.055, -.012, 1.12)+[(cap((.128,-.012,.024), (.152,.040,.026), .003, .017), '#34507c'), (cap((.152,.040,.026), (.182,.105,.028), .014, .012), '#f0b05c'), (ell((-.105,.205,.004), .052,.020,.008), '#ffffff'), (ell((-.065,.220,.004), .036,.018,.008), '#ffffff')]
trang5(P, 27, tranh)
W2, D2, H2, Y0 = .29, .205, .125, .075      # nửa rộng, nửa sâu, nửa cao của hộp; chân kệ cao Y0
GIAY = lambda P, n: mix(mix('#fff6e4', '#ffe4c4', ss(P[:,1], .30, .08)), '#ffc4d4', ((np.abs(((P[:,0]+5)/.066) % 1-.5) < .16) & (np.abs(P[:,2]) > .1)*1 > 0)*.55)
@P('hop')
def f():      # hộp giấy cửa kính trước, đứng trên kệ gỗ nhỏ; nap mở ra sau, no = nơ và dây buộc
    ke = [(box((0,Y0-.012,0), W2+.020,.012,D2+.018,.008), '#e8b47c'), ([box((s*(W2-.03),.031,t*(D2-.035)), .022,.031,.022,.008) for s in (-1,1) for t in (-1,1)], '#c88c5c')]
    than = sculpt('than', ke+[([box((0,Y0+.008,0), W2,.008,D2,.004), box((0,Y0+H2,-D2+.007), W2,H2,.007,.004)], '#fff0dc'), ([box((s*(W2-.007),Y0+H2,0), .007,H2,D2,.004) for s in (-1,1)], '#ffd4e0'), ([box((0,Y0+.024,D2-.007), W2,.024,.007,.004), box((0,Y0+2*H2-.014,D2-.007), W2,.014,.007,.004)]+[box((s*(W2-.024),Y0+H2,D2-.007), .024,H2,.007,.004) for s in (-1,1)], '#ffa8c4')], .0070, tris_max=2300, clay_amp=0)
    kinh = sculpt('kinh', [(box((0,Y0+H2+.01,D2-.012), W2-.045,H2-.036,.002,.001), '#e4f6fc')], .0060, tris_max=60, clay_amp=0)
    yn = Y0+2*H2; nap = sculpt('nap', [(box((0,yn+.012,0), W2+.012,.012,D2+.012,.007), '#ff9cbc'), (box((0,yn-.012,0), W2+.012,.020,D2+.012,.007), '#ff9cbc') if 0 else ([box((0,yn-.006,s*(D2+.008)), W2+.012,.016,.006,.004) for s in (-1,1)]+[box((s*(W2+.008),yn-.006,0), .006,.016,D2+.012,.004) for s in (-1,1)], '#ff9cbc'), (box((0,yn-.002,0), W2-.004,.004,D2-.004,.003), '#fff4e4'), ([ball((-.21+.105*i+(.05 if j % 2 else 0),yn+.0235,-.13+.13*j), .011) for i in range(5) for j in range(3)], '#fff4ec')], .0066, tris_max=1500, clay_amp=0, pivot=(0,yn,-D2-.010))
    day = [([box((0,yn+.027,0), .022,.005,D2+.018,.003), box((0,Y0+H2+.018,D2+.017), .022,H2+.010,.005,.003), box((0,Y0+H2+.018,-D2-.017), .022,H2+.010,.005,.003)], HO), ([box((0,yn+.028,0), W2+.018,.005,.022,.003)]+[box((s*(W2+.017),Y0+H2+.018,0), .005,H2+.010,.022,.003) for s in (-1,1)], HO)]
    n_ = sculpt('no', day+no(0, yn+.062, .012, 1.50, .036)+[([cap((k*.03,yn+.045,.045), (k*.115,yn+.036,.135), .018, .024) for k in (-1,1)], HO)], .0070, tris_max=2200, clay_amp=0, pivot=(0,yn+.03,0))
    return [than, kinh, nap, n_]
@P('ruybang')
def f():      # dây nơ đã tháo, nằm cuộn trên quầy
    t = np.linspace(0, 1, 22); return sculpt('ruybang', [([box((-.15+.30*a,.010+.008*math.sin(a*9)**2,.035*math.sin(a*8.5)), .011,.004,.016,.003,(0,-50*math.cos(a*8.5),0)) for a in t], HO), (ring((.165,.014,.0), .028,.011, axis='y', n=14), HO1)], .0052, tris_max=900, clay_amp=0)
RB, HB = .150, .105      # bánh kem tròn sáu miếng
def mieng(a0, y=0, cx=0, cz=0, g=2.0):      # một miếng bánh góc 60 độ, bắt đầu ở góc a0
    q = [(0,0)]+[(RB*math.cos(math.radians(a)), RB*math.sin(math.radians(a))) for a in np.linspace(a0+g, a0+60-g, 9)]; am = math.radians(a0+30); o = (.006*math.cos(am), .006*math.sin(am))
    f_ = lambda y0, y1, c, k=1.0: (extr([(a*k+o[0], b*k+o[1]) for a, b in q], (y1-y0)/2, (cx,y+(y0+y1)/2,cz), (-90,0,0)), c)
    X = lambda r: (cx+r*math.cos(am), cz-r*math.sin(am))
    return [f_(0, .040, '#f8d490'), f_(.036, .052, '#f07890'), f_(.050, .088, '#f8d490'), f_(.084, HB, KEM, 1.03), (ell((X(.105)[0],y+HB+.020,X(.105)[1]), .024,.027,.024), lambda P, n: mix('#d83440', '#ff7464', ss(n[:,1]+n[:,2]*.4, -.2, 1.0))), (ell((X(.105)[0],y+HB+.045,X(.105)[1]), .017,.005,.017), '#58b058'), (ball((X(.055)[0],y+HB+.006,X(.055)[1]), .013), '#fffaf0')]
@P('khay')
def f():      # khay bánh thơm: khay xanh, bánh kem dâu cắt sáu miếng; truoc = ba miếng phía trước
    dia = sculpt('dia', [(cyl((0,0,0), (0,.012,0), .170, .188), '#4f9ac4'), (ring((0,.014,0), .186,.0065, axis='y', n=40), '#e4f4fc'), (cyl((0,.010,0), (0,.015,0), .160), '#e4f4fc')], .0066, tris_max=900, clay_amp=0)
    sau = sculpt('sau', [p for a in (0, 60, 120) for p in mieng(a, .015)], .0062, tris_max=2300, clay_amp=0)
    truoc = sculpt('truoc', [p for a in (180, 240, 300) for p in mieng(a, .015)], .0062, tris_max=2300, clay_amp=0)
    return [dia, sau, truoc]
for k, a in enumerate((180, 240, 300)):
    P(f'mieng{k+1}')(lambda a=a: sculpt('mieng', mieng(a, 0, -.085*math.cos(math.radians(a+30)), .085*math.sin(math.radians(a+30))), .0056, tris_max=1100, clay_amp=0))
def the(name, dong, vien, hinh):      # tấm bảng gỗ có tranh và chữ, đứng trên kệ
    hx, hy = .245, .295; than = sculpt('go', [(box((0,hy,0), hx,hy,.016,.022), vien), (box((0,hy,.008), hx-.022,hy-.022,.014,.014), '#fffaf0'), (box((0,.390,.016), hx-.042,.158,.010,.012), grad('#fff0cc', '#c4e8f4', .24, .54))]+hinh, .0068, tris_max=3000, clay_amp=0)
    sz = min(.098, .098*.43/max(rong(d, .098) for d in dong)); n = len(dong)
    return fuse(name, [than]+[chu(f'c{i}', d, sz, .010, (0, .134+((n-1)/2-i)*sz*1.04-sz*.30, .021), INK) for i, d in enumerate(dong)])
def banh(x, y, z, s=1.0): return [(box((x,y+.030*s,z), .075*s,.030*s,.022,.010), '#f8d490'), (box((x,y+.030*s,z+.003), .076*s,.007*s,.022,.004), '#f07890'), (box((x,y+.066*s,z+.002), .080*s,.014*s,.025,.010), KEM), ([ball((x+k*.045*s,y+.092*s,z+.004), .016*s) for k in (-1,0,1)], '#e8404c')]
@P('cach1')
def f():      # giấu bánh: bánh thò ra khỏi thùng gỗ
    g = [([box((-.105+.042*k,.318,.046), .0205,.075,.016,.006) for k in range(6)], wood('#c88c5c', '#9a6448', 40)), ([box((0,.350,.054), .132,.010,.014,.005), box((0,.282,.054), .132,.010,.014,.005)], '#5a7c98'), (cyl((0,.255,.02), (0,.256,.02), .01), '#c88c5c')]
    return the('cach1', ('Giấu bánh',), '#4f9ac4', banh(0, .380, .030, 1.15)+g)
@P('cach2')
def f():      # đưa hết cho Puggie: bạn cún ôm bánh
    c = [(ell((0,.462,.024), .066,.056,.020), '#f4d4a4'), ([ell((s*.062,.478,.026), .020,.036,.014,(0,0,s*24)) for s in (-1,1)], '#6a4a48'), (ell((0,.444,.040), .036,.026,.012), '#6a4a48'), (ell((0,.458,.051), .011,.008,.006), '#2c2434'), ([ball((s*.030,.474,.044), .0095) for s in (-1,1)], '#2c2434'), ([ball((s*.032,.477,.0525), .003) for s in (-1,1)], '#ffffff'), ([ell((s*.110,.330,.044), .026,.018,.014,(0,0,-s*30)) for s in (-1,1)], '#f4d4a4')]
    return the('cach2', ('Đưa hết', 'cho Puggie'), '#f2a03c', c+banh(0, .275, .036, 1.25))
@P('cach3')
def f():      # cất hộp kín: hộp hồng thắt nơ, trái tim
    h = [(box((0,.340,.034), .112,.062,.018,.008), '#fff0dc'), (box((0,.405,.036), .122,.015,.022,.006), '#ff9cbc'), (box((0,.345,.050), .013,.066,.006,.003), HO)]+no(0, .440, .050, .78, .020)
    return the('cach3', ('Cất', 'hộp kín'), '#4fae84', h+[(tim(.022, .140, .480, .024), '#f0586c'), (tim(.016, -.145, .455, .024), '#f0586c')])
P.run()
