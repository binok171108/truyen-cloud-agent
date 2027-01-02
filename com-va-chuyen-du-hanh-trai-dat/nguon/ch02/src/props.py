# đồ vật chương 2. Đồ ở rất xa (may, mattroi, dia, hetinh, tdat) nặn đúng cỡ mét thật, đặt ở tâm SUN cách cầu 62 m.
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *
P = Props('/home/user/book/ch02/src/_raw/props')
TAU = 2*math.pi
def mau_r(rr):      # màu đám mây theo bán kính: lõi kem → hồng → tím → lam
    c = mix('#fff0cc', '#ffc4b4', ss(rr, 2, 7)); c = mix(c, '#f0a8d0', ss(rr, 6, 12)); c = mix(c, '#b49cec', ss(rr, 11, 18)); return mix(c, '#8cc0f2', ss(rr, 17, 25))
def maycol(P, n):
    c = mau_r(np.hypot(P[:,0], P[:,2])+nz3(P, .25)*2.2); return mix(mix(c*.80, c, ss(n[:,1]+nz3(P,.5)*.25, -.35, .5)), '#ffffff', ss(n[:,1]+nz3(P,.6)*.2, .72, 1.1)*.45)
def tay(r0, r1, seed, arms=3):      # khúc tay xoắn trong khoảng bán kính r0..r1
    q = np.random.default_rng(seed); L = []; rr = r0+.35
    while rr < r1:
        for a in range(arms):
            th = a*TAU/arms+2.35*math.log(rr/4); s = 1.15+rr*.072
            L.append(ell((rr*math.cos(th), q.uniform(-.2,.3), rr*math.sin(th)), s*q.uniform(.95,1.25), s*.62, s*q.uniform(.95,1.25)))
            for _ in range(2): d = q.uniform(.9,1.7)*s*q.choice([-1,1]); t2 = th+q.uniform(-.12,.12); L.append(ell(((rr+d)*math.cos(t2), q.uniform(-.4,.2), (rr+d)*math.sin(t2)), s*.55, s*.40, s*.55))
        rr += s*.70
    return L
@P('may')
def f():      # đám mây khí và bụi xoáy. Nút: dk (núm điều khiển ẩn), loi, v1..v6 (sáu vòng, vòng trong cuộn nhiều hơn vòng ngoài), hat (bụi sáng)
    q = np.random.default_rng(4); out = [sculpt('dk', [(ball((0,0,0), .3), '#fff0cc')], .1, tris_max=40, clay_amp=0)]
    out.append(sculpt('loi', [([ell((0,0,0), 3.6,2.3,3.6), ell((1.6,.4,1.2), 2.0,1.5,2.0), ell((-1.5,.3,-1.3), 2.1,1.5,2.0), ell((-.6,.9,.9), 1.8,1.5,1.8)], lambda P, n: mix(mix('#ffd0b4', '#fff0cc', ss(n[:,1]+nz3(P,.5)*.4, -.5, .4)), '#fffdf0', ss(n[:,1], .5, 1)))], .38, tris_max=900))
    for k, (a, b, t) in enumerate(((3.0,6.6,900), (6.6,10.2,1300), (10.2,14,1600), (14,18,1900), (18,22,2100), (22,26,2300))): out.append(sculpt(f'v{k+1}', [(tay(a, b, 10+k), maycol)], .46, tris_max=t, pivot=(0,0,0)))
    L = [ball((rr*math.cos(t), q.uniform(-.6,1.6), rr*math.sin(t)), q.uniform(.12,.26)) for rr, t in ((q.uniform(5,26), q.uniform(0,TAU)) for _ in range(54))]; bm = [sculpt('h', [([x], '#fff8dc')], .1, tris_max=20, clay_amp=0) for x in L]; out.append(fuse('hat', bm, pivot=(0,0,0))); return out
@P('mattroi')
def f():      # Mặt Trời mới sinh, bán kính 8,5 m. Nút: cau, lua (vành lửa). Quầng sáng mềm vẽ trong calls.vutru
    SUN = lambda P, n: (lambda v: mix(mix(mix('#ffb03c', '#ffcf58', ss(v, -.45, .1)), '#fff0a0', ss(v, .1, .5)), '#fff8d0', ss(n[:,2]+n[:,1]*.3, .55, 1.15)*.6))(nz3(P, .42)+.5*nz3(P, .95, 3))
    def luoi(R0, h, n, sd):
        q = np.random.default_rng(sd); L = []
        for i in range(n): a = i*TAU/n+q.uniform(-.08,.08); d = q.uniform(.16,.34)*(1 if i % 2 else -1); H = h*q.uniform(.7,1.25); p = lambda r_, a_: (r_*math.cos(a_), r_*math.sin(a_), -.4); L += [cap(p(R0-1,a), p(R0+H*.5,a+d*.35), 1.25,.8), cap(p(R0+H*.5,a+d*.35), p(R0+H,a+d), .8,.2)]
        return L
    return [sculpt('cau', [(ball((0,0,0), 8.5), SUN)], .42, tris_max=2400, clay_amp=.12), sculpt('lua', [(luoi(8.3, 2.3, 26, 2), lambda P, n: mix('#ffcf58', '#ff9a54', ss(np.hypot(P[:,0],P[:,1]), 8.6, 11.4)))], .30, tris_max=2200, clay_amp=.05)]
@P('song')
def f():      # vành sáng loang ra lúc Mặt Trời bùng lên, bán kính 1
    return sculpt('glassySong', [(ring((0,0,0), 1.0, .016, axis='y', n=70), '#fff6d0')], .008, tris_max=1100, clay_amp=0)
def damda(rr, n, sd, s0, s1, pal):
    q = np.random.default_rng(sd); O = []
    for _ in range(n):
        R, t = q.uniform(*rr), q.uniform(0, TAU); s = q.uniform(s0, s1); c = pal[int(q.integers(len(pal)))]; O.append(sculpt('x', [(ell((R*math.cos(t), q.uniform(-.5,.7), R*math.sin(t)), s, s*.72, s*.88, (q.uniform(0,90), q.uniform(0,90), 0)), lambda P, n, c=c: mix(mix(c, '#7c6a9c', .35*(n[:,1] < 0)), '#fff0d8', ss(n[:,1], .4, 1)*.6))], s*.3, tris_max=34, clay_amp=0))
    return O
PAL = ['#dca890', '#c89cb4', '#f0c8a0', '#a8a0d0', '#e8b4b4']
@P('dia')
def f():      # vành bụi đá quanh Mặt Trời: glassBan (màn bụi có vân tròn), r1..r3 (đá và bụi, ba vòng quay khác nhau)
    def ban(U, V_): rr = 9.2+V_*37.5; return np.stack([rr*np.cos(U*TAU), -.5+0*U, rr*np.sin(U*TAU)], 1)
    def bcol(P, n): rr = np.hypot(P[:,0], P[:,2]); return mix(mix(mix('#ffd498', '#f4b0a8', ss(rr, 13, 26)), '#c4a0dc', ss(rr, 25, 42)), '#fff6e0', ss(np.sin(rr*1.15+.6*nz3(P,.1)), .25, .95)*.6)
    return [grid('glassBan', ban, 80, 26, bcol, jitter=0, flip=True)]+[fuse(f'r{k+1}', damda(R, n, 31+k, a, b, PAL), pivot=(0,0,0)) for k, (R, n, a, b) in enumerate((((12.5,20), 62, .22, .62), ((20,31), 78, .28, .85), ((31,45), 84, .35, 1.1)))]
R8 = [12.8, 16.6, 21.0, 25.4, 31.8, 39.0, 45.2, 50.4]; S8 = [1.5, 2.0, 2.3, 1.8, 4.0, 3.3, 2.7, 2.7]
def vancau(c0, c1, c2=None, soc=0): return (lambda P, n: mix(mix(c0, c1, ss(np.sin(n[:,1]*soc+nz3(P,.9)*.6), -.5, .6)), c2 or c1, ss(n[:,1]+n[:,2]*.3, .5, 1.2)*.6)) if soc else (lambda P, n: mix(mix(c0, c1, ss(nz3(n, 2.2)+n[:,1]*.25, -.35, .45)), c2 or c1, ss(nz3(n, 3.4, 5)+n[:,1]*.3, .25, .7)*.8))
TD = vancau('#98587c', '#d07c74', '#f8c090')
@P('hetinh')
def f():      # tám hành tinh mới, tâm nút ở tâm quả cầu: p1..p8; quy: các vòng quỹ đạo sáng
    C8 = [vancau('#a89098','#d8c0b8'), vancau('#e0a868','#ffe0a4'), TD, vancau('#d87858','#f8b488'), vancau('#d89c74','#fff0d0',soc=9), vancau('#e4c07c','#fff4cc',soc=8), vancau('#84ccdc','#dcfaf8'), vancau('#5c84dc','#acd0fc')]; O = []
    for k in range(8):
        m = [(ball((0,0,0), S8[k]), C8[k])]
        if k == 5: m.append((ring((0,0,0), 5.2, .5, axis='y', n=40), '#f8dca4'))
        O.append(sculpt(f'p{k+1}', m, .13 if S8[k] < 2 else .2, tris_max=520 if k != 5 else 900, clay_amp=.01))
    O.append(fuse('quy', [grid('q', (lambda R: lambda U, V_: np.stack([(R-.07+.14*V_)*np.cos(U*TAU), -.1+0*U, (R-.07+.14*V_)*np.sin(U*TAU)], 1))(R), 96, 2, '#fff4cc', jitter=0, flip=True) for R in R8])); return O
@P('tdat')
def f(): return sculpt('tdat', [(ball((0,0,0), 2.3), TD)], .12, tris_max=900, clay_amp=.02)
@P('vet')
def f():      # mười hai hạt sáng trên đường Trái Đất đi, h1..h12, đi ngược chiều kim đồng hồ từ chỗ gần cầu nhất
    return [sculpt(f'h{i+1}', [(ball((21.0*math.cos(a), 0, -21.0*math.sin(a)), .42), '#c8f6ff')], .12, tris_max=60, clay_amp=0, pivot=(21.0*math.cos(a), 0, -21.0*math.sin(a))) for i, a in enumerate((-90+(i+.5)*30)*math.pi/180 for i in range(12))]
DAM = lambda P, n: mix(mix('#a898cc', '#dcc0d0', ss(n[:,1]+nz3(P, 12)*.5, -.6, .6)), '#fbe0c8', ss(n[:,1]+nz3(P,16,2)*.3, .5, 1.05)*.75)
@P('bui')
def f():      # nhúm bụi: nhiều hạt tí xíu rời nhau quanh một cụm mềm
    q = np.random.default_rng(8); L = [ell((q.normal(0,.045), q.normal(0,.035), q.normal(0,.04)), .034,.030,.034) for _ in range(9)]; H = []
    for i in range(16): v = q.normal(0,1,3); v = v/np.linalg.norm(v)*q.uniform(.10,.16); H.append(ball(tuple(v), q.uniform(.009,.017)))
    return sculpt('bui', [(L, lambda P, n: mix('#e8b0c8', '#ffe8dc', ss(n[:,1]+nz3(P,20)*.4, -.5, .7))), (H[:8], '#ffe6a8'), (H[8:], '#c8e8ff')], .0062, tris_max=1100, clay_amp=.0006)
def hon(ten, s, sd, tr=420, c=DAM):
    q = np.random.default_rng(sd); L = [ell((0,0,0), s, s*.82, s*.9, (q.uniform(0,40),q.uniform(0,90),0))]
    for _ in range(4): v = q.normal(0,1,3); v = v/np.linalg.norm(v)*s*.55; L.append(ell(tuple(v), s*.55, s*.48, s*.5))
    return sculpt(ten, [(L, c)], s*.10, tris_max=tr)
@P('soi')
def f(): return hon('soi', .115, 3)
@P('soi2')
def f(): return hon('soi2', .10, 6, c=lambda P, n: mix(mix('#c498ac', '#f4c8b8', ss(n[:,1]+nz3(P,12)*.5, -.6, .6)), '#fff0d0', ss(n[:,1], .5, 1)*.7))
@P('tang')
def f():      # tảng đá to do nhiều hòn dính lại
    q = np.random.default_rng(12); D2 = lambda P, n: mix(mix('#c498ac', '#f4c8b8', ss(n[:,1]+nz3(P,9)*.5, -.6, .6)), '#fff0d0', ss(n[:,1], .5, 1)*.7); L = []
    for i in range(11): v = q.normal(0,1,3); v = v/np.linalg.norm(v)*.17; L.append((ell(tuple(v), *(q.uniform(.10,.15) for _ in range(3))), DAM if i % 2 else D2))
    return sculpt('tang', [(ball((0,0,0), .2), DAM)]+L, .017, tris_max=1100)
@P('qua')
def f():      # quả cầu đá đang vón: hat (viên sỏi đầu tiên), g1..g3 (bụi dính vào), d1..d3 (sỏi dính vào), tron (quả cầu tròn sau cùng, sau này là Trái Đất)
    q = np.random.default_rng(3); DD = [(-.75,.45,.5), (.8,.35,.5), (.05,-.75,.65)]; O = [hon('hat', .105, 21, 300)]
    for i, d in enumerate(DD): v = np.array(d)/np.linalg.norm(d); O.append(sculpt(f'g{i+1}', [([ell(tuple(v*.085+q.normal(0,.03,3)), .05,.045,.05) for _ in range(7)], [lambda P, n: mix('#e8b0c8', '#ffe8dc', ss(n[:,1]+nz3(P,20)*.4, -.5, .7)), '#ffe6b4', '#c8dcf8'][i])], .010, tris_max=420, pivot=tuple(v*.05)))
    for i, d in enumerate([(-.7,.35,.62), (.72,.5,.48), (.1,-.72,.68)]): v = np.array(d)/np.linalg.norm(d); O.append(sculpt(f'd{i+1}', [([ell(tuple(v*.125), .145,.13,.135), ell(tuple(v*.15+np.array([.07,.05,.03])), .085,.075,.08), ell(tuple(v*.13-np.array([.08,.04,-.03])), .095,.08,.09), ell(tuple(v*.19+np.array([-.02,.06,-.02])), .06,.055,.06)], [DAM, lambda P, n: mix(mix('#c498ac', '#f4c8b8', ss(n[:,1]+nz3(P,12)*.5, -.6, .6)), '#fff0d0', ss(n[:,1], .5, 1)*.7), lambda P, n: mix(mix('#7c88b8', '#b0c0e0', ss(n[:,1]+nz3(P,12)*.5, -.6, .6)), '#f4f4f4', ss(n[:,1], .5, 1)*.7)][i])], .012, tris_max=520, pivot=tuple(v*.1)))
    HC = [(-.55,.5,.65,.24), (.5,.1,.85,.20), (-.1,-.45,.88,.26), (.75,.6,.2,.2), (-.85,-.15,.45,.17), (.35,.75,.55,.14)]
    def cau(P, n):
        k = mix(mix('#b88ca8', '#ecb8ac', ss(nz3(P, 6)+n[:,1]*.3, -.4, .4)), '#ffe4c4', ss(nz3(P, 9, 4)+n[:,1]*.35, .2, .7)*.85); u = P/np.linalg.norm(P, axis=1, keepdims=True)
        for a, b, c, w in HC: v = np.array([a,b,c])/np.linalg.norm([a,b,c]); d = np.arccos(np.clip(u@v, -1, 1)); k = mix(k, '#a8789c', ss(w-d, -.03, .05)*.6); k = mix(k, '#ffe4c8', np.exp(-((d-w*1.12)/.035)**2)*.6)
        return k
    O.append(sculpt('tron', [(ball((0,0,0), .27), cau)], .012, tris_max=1900, clay_amp=.004)); return O
@P('tem')
def f():      # hình dán câu kết: đám mây xoáy
    L = []
    for a in range(3):
        for i in range(7): t = i/6; R = .008+.034*t; th = a*TAU/3+2.6*t; L.append((ball((R*math.cos(th), R*math.sin(th), .015), .0072-.0028*t), ['#ffd0c0', '#f4b0d8', '#c0b0f4', '#a8dcfa'][min(3, int(t*3.9))]))
    return sculpt('tem', [(cyl((0,0,-.006), (0,0,.006), .058,.058, n=30), '#fffaf0'), (cyl((0,0,.004), (0,0,.012), .050,.050, n=30), lambda P, n: mix('#4c5cac', '#7c8cdc', ss(P[:,1]*14+nz3(P,40)*.5, -.6, .8))), (ball((0,0,.014), .012), '#fff2b8')]+L, .0026, tris_max=1200, clay_amp=0)
P.run()
