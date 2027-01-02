# đồ vật chương 3
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *
from nui import *
P = Props('/home/user/book/ch03/src/_raw/props')
LUA = lambda P, n: mix(mix('#f2603c', '#ff9a3c', ss(nz3(P, 5)+n[:,1]*.3, -.4, .5)), '#ffe88a', ss(nz3(P, 9, 3)+n[:,1]*.35, .25, .8))
DA = lambda P, n: mix(mix('#6c5f80', '#a08aa0', ss(n[:,1]+nz3(P, 6)*.5, -.6, .7)), '#e0c0b8', ss(n[:,1], .55, 1.1)*.6)
@P('bot')
def f():      # bọt đá nóng nổi trên hồ: chỏm tròn, vành loang
    return [sculpt('phong', [(ell((0,0,0), .30,.26,.30), lambda P, n: mix(mix('#ff7a3c', '#ffb24c', ss(n[:,1], -.1, .6)), '#fff4b0', ss(n[:,1]*.7+n[:,2]*.4-n[:,0]*.3, .55, 1.0)))], .0120, tris_max=700, clay_amp=.0006), sculpt('vanh', [(ring((0,.0,0), .36, .035, axis='y', n=30), '#ffd070')], .0140, tris_max=360, clay_amp=0)]
@P('mach')
def f():      # khe sáng dọc thân núi: đá nóng dâng lên trong lòng núi; gốc ở chân khe
    pts = [tren(a, y, .015) for a, y in ((9,.35),(4,.9),(11,1.5),(5,2.1),(10,2.7),(5,3.3),(9,3.8),(6,4.3))]
    b = pts[0]; ob = sculpt('mach', [([cap(p, q, .15-.012*k, .15-.012*(k+1)) for k, (p, q) in enumerate(zip(pts, pts[1:]))]+[cap(pts[2], tren(20,1.95,.0), .07,.02), cap(pts[4], tren(-4,3.05,.0), .06,.02), cap(pts[1], tren(-6,1.3,.0), .07,.02)], LUA)], .034, tris_max=900, clay_amp=.002, pivot=b); return ob
@P('dong')
def f():      # ba dòng dung nham, mỗi dòng nhiều khúc: d1s1, d1s2… khúc nào mọc từ đầu trên của nó
    out = []
    for ten, L in DONG.items():
        w0 = .15 if ten != 'd1' else .19
        for k, (p, q) in enumerate(zip(L, L[1:])):
            u = [tren(p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t, .02) for t in (0,.33,.67,1)]; a, b = w0+.045*k, w0+.045*(k+1)
            out.append(sculpt(f'{ten}s{k+1}', [([cap(u[i], u[i+1], a+(b-a)*i/3, a+(b-a)*(i+1)/3) for i in range(3)]+([ell((u[3][0],.03,u[3][2]+.10), b*1.7,.10,b*1.2)] if k == len(L)-2 else []), LUA)], .036, tris_max=420, clay_amp=.003, pivot=u[0]))
    return out
@P('cot')
def f():      # cột lửa phun ở miệng núi, gốc ở miệng
    r = np.random.default_rng(7); L = [([ell((0,.12,0), .62,.22,.62)], '#ffb04a')]
    L += [([cap((dx*.25,.1,dz*.2), (dx*.8,h*.62,dz*.5), .24,.17), cap((dx*.8,h*.62,dz*.5), (dx*1.5,h,dz*.8), .17,.05)], lambda P, n: mix('#ff6a3a', '#ffe07a', ss(P[:,1]*-.55+n[:,2]*.4+nz3(P,3)*.4, -1.2, .4))) for dx, dz, h in ((0,.1,2.1), (-.42,.2,1.65), (.45,.15,1.75), (-.75,0,1.05), (.8,.1,1.15))]
    L += [([ball((x,y,z), s) for x, y, z, s in ((-.5,2.0,.2,.12), (.4,2.3,.2,.10), (1.15,1.55,.2,.11), (-1.15,1.35,.2,.10), (.05,2.55,.2,.08))], '#ffd05c')]
    return sculpt('cot', L, .040, tris_max=1500, clay_amp=.004)
@P('bom')
def f():      # hòn đá nóng văng ra
    return sculpt('bom', [([ell((0,0,0), .115,.10,.11), ell((.05,.03,.04), .065,.06,.06)], lambda P, n: mix(DA(P,n), '#ff9a4a', ss(nz3(P, 13), -.05, .35)))], .0085, tris_max=520)
@P('tb')
def f():      # mảnh đá vũ trụ lao xuống: đá ở gốc, đuôi lửa hướng lên trên (0,1,0)
    return [sculpt('da', [([ell((0,0,0), .14,.13,.13), ell((.05,-.05,.05), .08,.07,.07)], lambda P, n: mix(DA(P,n), '#ffb060', ss(-n[:,1]+nz3(P,9)*.5, .1, .9)))], .0110, tris_max=420),
            sculpt('duoi', [(cap((0,.04,0), (0,.75,0), .125,.055), lambda P, n: mix('#fff0a0', '#ff8a48', ss(P[:,1], .05, .8))), (cap((0,.7,0), (0,1.75,0), .055,.008), '#ff9a6a'), ([cap((s*.09,.10,0), (s*.13,.85,0), .040,.006) for s in (-1,1)], '#ffc060')], .0160, tris_max=620, clay_amp=0)]
@P('ho')
def f():      # hố tròn mới, vành đất đội lên, lòng còn đỏ
    return [sculpt('vanh', [(ring((0,.03,0), .62, .125, axis='y', n=34), DA), ([ell((math.cos(a)*.86,.0,math.sin(a)*.80), .10+.03*(k%3),.07,.10) for k, a in enumerate(np.arange(9)*2*math.pi/9+.3)], DA)], .0220, tris_max=1100, clay_amp=.004), sculpt('long', [(ell((0,.012,0), .54,.045,.52), lambda P, n: mix('#ffb04a', '#8a5a70', ss(np.hypot(P[:,0],P[:,2])+nz3(P,8)*.10, .16, .46)))], .0200, tris_max=320, clay_amp=.001)]
@P('cau')
def f():      # mô hình Trái Đất mới sinh trên giá của Lịch Nhỏ. Nút de, qua (lớn dần, gốc ở tâm quả cầu)
    r = np.random.default_rng(5); G = lambda P, n: (lambda v: mix(mix('#7c5a78', '#b07a88', ss(n[:,1]+nz3(P,7)*.4, -.6, .8)), '#ffb04c', ss(.13-np.abs(v), 0, .075)))(nz3(P, 6.5, 11))
    return [sculpt('de', [(lathe(curve([(0,0), (.20,0), (.20,.03), (.06,.07), (.045,.13), (.10,.17), (0,.165)], 3), n=30), lambda P, n: mix('#3c80a6', '#a4d4ee', ss(n[:,1], -.2, 1.0))), (ring((0,.035,0), .19, .012, n=30), '#ffc84a')], .0085, tris_max=800, clay_amp=0),
            sculpt('qua', [(ball((0,.40,0), .235), G)], .0085, tris_max=1500, clay_amp=.0024, pivot=(0,.40,0))]
@P('da1')
def f(): return sculpt('da1', [([ell((0,0,0), .085,.075,.08), ell((.035,.02,.03), .05,.05,.045)], lambda P, n: mix(DA(P,n), '#ffb060', ss(nz3(P, 16), .1, .5)*.8))], .0070, tris_max=420)
@P('tem')
def f():      # hình dán câu kết: Trái Đất lửa
    return sculpt('tem', [(cyl((0,0,-.006), (0,0,.006), .058,.058, n=30), '#fffaf0'), (cyl((0,0,.004), (0,0,.014), .049,.049, n=30), lambda P, n: mix('#9a5a78', '#f0826c', ss(P[:,1]*14+nz3(P,40)*.6, -.6, .8))), ([cap((-.032,.012,.015), (-.008,-.002,.015), .0045), cap((-.008,-.002,.015), (.006,.022,.015), .004), cap((-.008,-.002,.015), (.010,-.028,.015), .0045), cap((.010,-.028,.015), (.036,-.012,.015), .004)], '#ffd45c')], .0030, tris_max=900, clay_amp=0)
@P('khoi')
def f():      # một cụm khói tròn mềm, bụng ửng cam
    return sculpt('khoi', [([ell((0,0,0), .50,.42,.42), ell((.38,.10,.08), .34,.30,.30), ell((-.36,.06,.10), .36,.31,.32), ell((.08,.30,.02), .34,.28,.30), ell((-.10,-.12,.26), .28,.24,.22)], lambda P, n: mix(mix('#a898c4', '#f0d8dc', ss(n[:,1]+n[:,2]*.2, -.5, .8)), '#ffa878', ss(-n[:,1], .25, .95)*.7))], .038, tris_max=460, clay_amp=.004)
P.run()
