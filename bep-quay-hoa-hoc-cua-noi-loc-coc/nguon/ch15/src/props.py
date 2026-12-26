import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch15/src/_raw/props')
W1 = wood('#e2b07a', '#b07c50'); CR, BL, TE, CO, YE, LE = '#fffaf0', '#3c80a6', '#458a88', '#f0826c', '#f8c84c', '#ffdf5a'
def lat(name, segs, us=26, c=(0, 0, 0), pivot=None):   # mặt tròn xoay sơn nét: [(điểm…), màu]
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*2*math.pi; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=True, jitter=0))
    return fuse(name, out, pivot=pivot)
def nua_sau(pts, col, us=18, inside=True):   # nửa sau của khối nước nhìn từ phía trước: [(r, y)…]
    q = np.array(pts, float); n = len(q)
    def f(u, v): a = -math.pi*u; t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); return np.stack([r*np.cos(a), y, r*np.sin(a)], 1)
    return grid('sau', f, us, n, col, wrap=False, flip=False, jitter=0)
def dia(name, r, y, col, us=28, c=(0, 0), vs=3):
    return grid(name, lambda u, v: np.stack([c[0]+v*r*np.cos(u*2*math.pi), y+0*v, c[1]+v*r*np.sin(u*2*math.pi)], 1), us, vs, col, flip=True, jitter=0)
def bi(c, r, col, us=8, vs=5):
    def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+r*np.sin(t)*np.cos(a), c[1]-r*np.cos(t), c[2]+r*np.sin(t)*np.sin(a)], 1)
    return grid('b', f, us, vs, col, flip=True, jitter=0)
BOT = lambda P_, n: mix(mix('#4fb0dc', '#e8faff', ss(n[:, 2], .12, .72)), '#ffffff', ss(n[:, 1]*.62+n[:, 2]*.55-n[:, 0]*.55, .80, .93))   # bọt khí: viền xanh, đốm sáng
def nho(name, rx, ry, rz, us, vs, c=(0, 0, 0), seed=1, depth=.17):   # nho khô: bầu dục có nhiều nếp nhăn dọc sâu
    q = random.Random(seed); p1, p2, p3 = (q.uniform(0, 6) for _ in range(3))
    def k(a, t): return 1-depth*(np.abs(np.sin(a*3.5+p1+1.1*np.sin(t*2.3+p2)))**.7*-1+1)*np.sin(t)**.6-depth*.45*np.maximum(0, np.sin(a*6+t*5+p3))*np.sin(t)
    def f(u, v): a = u*2*math.pi; t = v*math.pi; r = k(a, t); return np.stack([c[0]-rx*np.cos(t)*(1-.04*np.sin(a*3)), c[1]+ry*np.sin(t)*r*np.cos(a), c[2]+rz*np.sin(t)*r*np.sin(a)], 1)
    def col(P_, n):
        x = np.clip((P_[:, 0]-c[0])/-rx, -1, 1); a = np.arctan2((P_[:, 2]-c[2])/rz, (P_[:, 1]-c[1])/ry); r = k(a, np.arccos(x)); w = mix('#542a46', '#b06682', ss(r, 1-depth*1.05, 1.0)); return mix(w, '#e0a8b0', ss(n[:, 1]*.7+n[:, 2]*.35, .62, 1.05)*.65)
    o = grid(name, f, us, vs, col, flip=False, jitter=0); set_pivot(o, c); return o
# ── đồ thật: hạt nho, đĩa nho, thìa nho, cốc, chai, loa
@P('nhokho')
def f():   # một hạt nho khô (gốc ở giữa) và bọt nhỏ bám quanh
    r = .013; return [nho('nho', .040, .027, .027, 30, 14), *[fuse(f'bot{i+1}', [bi(q, r, BOT, 9, 6) for q in Q]) for i, Q in enumerate((((-.045, .014, .012), (.030, .032, .008), (.046, .002, .012)), ((-.012, .037, .006), (.010, .008, .037), (-.030, -.004, .034))))]]
def dongnho(n, R, y, seed=3, s=.8):
    q = random.Random(seed); out = []
    for k in range(n): d = math.sqrt((k+.4)/n); o = nho('n', .030*s, .021*s, .021*s, 14, 7, (0, 0, 0), k+1); M = rotm((q.uniform(-20, 20), q.uniform(0, 180), q.uniform(-25, 25))); co = K(V(o)) @ M.T + np.array([R*d*math.cos(k*2.4), y+.028*(1-d)+.004*(k % 3), R*d*math.sin(k*2.4)]); setV(o, KB(co)); out.append(o)
    return out
@P('dianho')
def f():   # bát nho khô
    return [lat('bat', [([(.05, 0), (.058, .002), (.062, .012), (.094, .040)], BL), ([(.0945, .040), (.103, .052)], CR), ([(.1035, .052), (.114, .072), (.106, .075), (.094, .055), (0, .046)], BL)], 26), fuse('nho', dongnho(13, .078, .066, s=1.0))]
@P('thianho')
def f():   # thìa gỗ to đựng ba hạt nho; gốc ở lòng thìa
    return [sculpt('thia', [(lathe([(0, -.026), (.040, -.020), (.066, .004), (.058, .008), (0, -.010)]), W1), (cap((.058, .002, 0), (.25, .040, 0), .011, .013), W1)], .0050, tris_max=800), fuse('nho', [nho('n', .034, .023, .023, 18, 9, c, k+1) for k, c in enumerate(((-.026, .016, .022), (.030, .016, .018), (.0, .017, -.026)))])]
RC, HC, WC = .145, .36, .285
def nuoc_coc(R, H, w0=.022, c0='#4aa6dc', c1='#b4e6f8', top='#dcf6fe', name='nuoc'):   # nước trong cốc: lưng nước đặc màu + mặt nước; gốc ở đáy để dâng lên
    return fuse(name, [nua_sau([(R*(.875+.075*t), w0+(H-w0)*t) for t in (0, .25, .5, .75, 1)], lambda P_, n: mix(c0, c1, ss(P_[:, 1], w0, H))), dia('m', R*.955, H, top, 26), dia('d', R*.86, w0, c0, 26)], pivot=(0, w0, 0))
def coc(vien):
    R, H = RC, HC; m = fuse('mieng', [sculpt('x', [(ring((0, H, 0), R, .0085, n=28), '#9cdcec')], .005, tris_max=700), lat('y', [([(0, .002), (R*.86, .001), (R*.92, .005), (R*.93, .020), (R*.88, .021), (0, .0212)], vien)], 26)])
    def tr(u, v): a = u*2*math.pi; r = R*(.90+.10*v); return np.stack([r*np.cos(a), .012+(H-.012)*v, r*np.sin(a)], 1)
    return [m, grid('vo', tr, 28, 2, '#dcf6fc', flip=True, jitter=0)]
def sui(name, cols, y0, y1, d, r):   # dây bọt li ti cách đều, trôi lên d mét là lặp lại
    return fuse(name, [bi((x+.004*math.sin(k*2.1), y0+ph*d+k*d, z), r*(.75+.35*((k*3) % 4)/3), BOT, 7, 5) for x, z, ph in cols for k in range(int((y1-y0)/d))])
@P('coctrang')
def f(): return coc('#5a9cc4')+[nuoc_coc(RC, WC)]
@P('cocga')
def f(): return coc('#f0826c')+[nuoc_coc(RC, WC, c0='#46a8d4', c1='#b8eaf4'), sui('sui', [(-.10, -.055, .1), (-.035, -.10, .55), (.04, -.105, .3), (.105, -.05, .8)], .03, WC-.012, .046, .0072)]
@P('chai')
def f():   # chai thủy tinh miệng nhỏ, nhãn hình bọt, nắp vặn; gốc ở đáy
    pr = [(0, 0), (.070, 0), (.080, .010), (.082, .03), (.082, .215), (.074, .255), (.045, .305), (.032, .335), (.030, .39), (.035, .392), (.035, .405), (.028, .406)]
    vo = fuse('vo', [lat('v', [(pr, lambda P_, m: mix('#3c9c90', '#a4ecd4', ss(m[:, 2]*.55-m[:, 0]*.5+m[:, 1]*.35, -.25, .95)))], 26), grid('s', lambda u, v: np.stack([.0745*np.cos(2.3+(u-.5)*.22*np.sin(np.clip(v*.94+.03, 0, 1)*math.pi)**.4)*1.12, .196+.045*v, .0745*np.sin(2.3+(u-.5)*.22)*1.12], 1), 3, 6, '#f4fffa', wrap=False, flip=True, jitter=0)]); n = lat('nuoc', [([(0, .008), (.070, .010), (.0755, .03), (.0755, .215), (.068, .252), (.040, .300), (.030, .318), (0, .318)], lambda P_, m: mix('#5cb8d4', '#b8ecee', ss(m[:, 2]*.8+m[:, 1]*.2-m[:, 0]*.3, -.2, .9)))], 22, pivot=(0, .01, 0))
    nh = lat('nhan', [([(.0835, .075), (.0835, .085)], CO), ([(.0835, .085), (.0835, .180)], '#fffaf0'), ([(.0835, .180), (.0835, .190)], CO)], 26); hb = [bi((x, y, math.sqrt(.0835**2-x*x)-r*.55), r, c, 8, 5) for x, y, r, c in ((-.026, .118, .016, '#7cc8e4'), (.012, .108, .012, '#a8e0f0'), (.028, .134, .015, '#7cc8e4'), (-.006, .148, .018, '#5ab4dc'))]
    ca = [lat('n', [([(.039, 0), (.040, .003), (.040, .034), (.036, .038), (0, .038)], CO)], 22)]+[cyl_g(.0405, .004, .034, a) for a in np.linspace(0, 2*math.pi, 13)[:-1]]+[bi((0, .036, .016), .0085, '#fffaf0', 6, 4)]
    nap = fuse('nap', ca); co = K(V(nap)); co[:, 1] += .372; setV(nap, KB(co)); set_pivot(nap, (0, .372, 0)); bt = sculpt('trao', [([ell((0, .41, 0), .045, .030, .045), ball((-.035, .40, .02), .024), ball((.036, .395, .02), .022), ball((.0, .432, .012), .024), ball((-.034, .365, .032), .020), ball((.030, .345, .035), .018), ball((-.03, .335, .034), .015)], '#f8feff')], .0052, tris_max=700)
    return [vo, n, fuse('nhan', [nh]+hb), nap, bt]
def cyl_g(R, y0, y1, a, w=.0035, col='#fff4e4'):   # một gân nhỏ trên nắp
    def f(u, v): t = a+(u-.5)*2*w/R; r = R+.0022*np.sin(u*math.pi); return np.stack([r*np.cos(t), y0+(y1-y0)*v, r*np.sin(t)], 1)
    return grid('g', f, 4, 2, col, wrap=False, flip=True, jitter=0)
@P('loa')
def f():   # chiếc loa nhỏ kiểu xưa, một núm vặn
    b = sculpt('than', [(box((0, .125, 0), .19, .105, .062, .035), '#f0826c'), (box((-.055, .125, .058), .108, .078, .012, .02), '#fff2dc'), (cap((-.15, .012, 0), (-.15, .03, 0), .016), '#5c5470'), (cap((.15, .012, 0), (.15, .03, 0), .016), '#5c5470'), (tube([(-.13, .225, 0), (-.11, .275, 0), (.11, .275, 0), (.13, .225, 0)], .011), '#fff2dc'), (cap((.10, .22, -.03), (.185, .43, -.04), .0045), '#c8d0d8'), (ball((.186, .434, -.04), .011), YE), (cyl((.112, .172, .055), (.112, .172, .070), .022), '#4a94b0')], .0066, tris_max=2000)
    l = fuse('luoi', [bi((-.055+.030*i, .125+.030*j, .070), .0085, '#4a6c84', 6, 4) for i in range(-3, 4) for j in range(-2, 3) if (i/3.4)**2+(j/2.5)**2 <= 1.15])
    nm = sculpt('num', [(cyl((.112, .098, .060), (.112, .098, .086), .036), CR), (cap((.112, .106, .088), (.112, .126, .088), .006), '#e8483c')], .0038, tris_max=500, pivot=(.112, .098, .07)); return [b, l, nm]
# ── cảnh 4: đá viên, lát chanh, cốc nước chanh, khay cốc, bát nước của Cún Bơ
ICE = lambda P_, n: mix('#86c8e6', '#f8feff', ss(n[:, 1]*.6+n[:, 2]*.5+nz3(P_, 26)*.35, -.2, 1.0))
@P('davien')
def f(): return sculpt('da', [(box((0, 0, 0), .040, .040, .040, .012), ICE)], .0050, tris_max=420)
def lat_chanh(name, r, d, c=(0, 0, 0)):
    out = [lat('v', [([(0, 0), (r, 0), (r*1.02, d*.5), (r, d)], '#ffd23c'), ([(r, d), (r*.89, d*1.02)], '#ffd23c'), ([(r*.89, d*1.02), (0, d*1.02)], '#fffbe0')], 26)]
    for k in range(8):
        a = 2*math.pi*(k+.5)/8; q = np.array([(r*e*math.cos(a+t), d*1.10, r*e*math.sin(a+t)) for e, t in ((.14, 0), (.68, -.30), (.80, -.20), (.82, .0), (.80, .20), (.68, .30))]); me = bpy.data.meshes.new('m'); me.from_pydata([B(p) for p in q], [], [(5, 4, 3, 2, 1, 0)]); me.update(); ob = link(bpy.data.objects.new('m', me)); paint(ob, '#ffe45c', ao=0, jitter=0); vmat(ob, 'm'); out.append(ob)
    o = fuse(name, out); co = K(V(o))+np.array(c); setV(o, KB(co)); return o
@P('latchanh', elev=50)
def f(): return lat_chanh('lat', .066, .012)
@P('diada')
def f(): return lat('dia', [([(0, 0), (.08, 0), (.10, .006), (.165, .022)], '#4a94b0'), ([(.165, .022), (.168, .028), (.10, .014), (0, .012)], CR)], 28)
@P('coclemon')
def f(): return coc('#f8c84c')+[nuoc_coc(RC, WC, c0='#f4cc4c', c1='#fff4b0', top='#fffbd8'), sui('sui', [(-.10, -.055, .1), (-.035, -.10, .55), (.04, -.105, .3), (.105, -.05, .8)], .03, WC-.012, .046, .0072)]
@P('khaycoc')
def f():   # khay ba cốc nước chanh
    o = [sculpt('khay', [(box((0, .012, 0), .27, .012, .115, .012), W1), ([box((0, .030, s*.112), .275, .020, .008, .006) for s in (-1, 1)]+[box((s*.268, .030, 0), .008, .020, .118, .006) for s in (-1, 1)], '#4a94b0')], .0066, tris_max=900)]
    for x in (-.17, 0, .17): o += [lat('c', [([(0, .026), (.044, .026), (.050, .034), (.060, .175)], lambda P_, n: mix('#f8d058', '#fff6bc', ss(P_[:, 1], .03, .17))), ([(.0605, .175), (.063, .200), (.058, .200), (.056, .178), (0, .178)], '#e4f8fc')], 20, (x, 0, 0)), sculpt('t', [(cap((x-.015, .10, 0), (x+.045, .285, -.01), .007), CO)], .0042, tris_max=120), lat_chanh('l', .036, .008, (x-.008, .180, .008))]
    return fuse('khay', o)
@P('batnuoc')
def f(): return [lat('bat', [([(.115, 0), (.12, .004), (.106, .055)], '#3c80a6'), ([(.1055, .055), (.098, .070), (.090, .070), (.086, .050)], CR), ([(.0865, .056), (0, .056)], '#9adcf0')], 26)]
# ── chai khổng lồ (gốc ở mặt bệ): bụng chai rộng để nhìn rõ viên nho
RB, HB, WB_, ZN = .64, 1.04, .955, .12
@P('chaito', elev=8, azim=-6)
def f():
    pr = [(.0, .0), (.58, .0), (.625, .02), (RB, .06), (RB, HB), (.60, HB+.11), (.44, HB+.23), (.27, HB+.31), (.205, HB+.37), (.20, HB+.49), (.225, HB+.495), (.225, HB+.53), (.19, HB+.535)]
    vo = lat('vo', [(pr[2:], '#8cd8cc')], 40); LU = lambda P_, n: mix('#3fa39e', '#a4e6da', ss(n[:, 0]*-.5+n[:, 1]*.6+n[:, 2]*.3, -.5, .7))
    vet = [grid('v', lambda u, v, a0=a0, w=w, y0=y0, y1=y1, r=r: np.stack([(r+.004)*np.cos(a0+(u-.5)*w*np.sin(np.clip(v*.94+.03, 0, 1)*math.pi)**.4), y0+(y1-y0)*v, (r+.004)*np.sin(a0+(u-.5)*w*np.sin(np.clip(v*.94+.03, 0, 1)*math.pi)**.4)], 1), 4, 9, '#f4fffd', wrap=False, flip=True, jitter=0) for a0, w, y0, y1, r in ((2.48, .10, .16, .98, RB), (2.32, .045, .55, .96, RB), (2.4, .22, HB+.36, HB+.47, .204))]
    de = fuse('de', [lat('d', [([(0, 0), (.585, 0), (.63, .022), (.63, .045), (.60, .050), (0, .050)], '#5cb0b4')], 36), sculpt('mieng', [(ring((0, HB+.515, 0), .21, .018, n=28), '#a8e4dc')], .011, tris_max=600)])
    a = np.linspace(0, 1, 6); nc = nua_sau([(RB*.965, .05+(WB_-.05)*t) for t in a], lambda P_, n: mix('#3f9cd8', '#a4e0f6', ss(P_[:, 1]+.06*np.sin(P_[:, 0]*7), .05, WB_)), 28)
    out = [de, vo, fuse('lung', [nua_sau([(RB*.985, WB_+.004), (RB*.985, HB), (.59, HB+.11), (.43, HB+.23), (.262, HB+.31), (.197, HB+.37), (.192, HB+.49)], LU, 28)]+vet), fuse('nuoc', [nc, dia('m', RB*.965, WB_, '#d4f4fd', 36), dia('s', RB*.965, .052, '#4aa4d4', 36)])]
    # hạt khí trắng đứng rời, mỗi hạt được vài giọt nước xanh vây quanh; tất cả nằm sát lưng chai, sau viên nho
    G = [(-.44, .24, -.27), (-.42, .52, -.30), (-.40, .79, -.31), (-.17, .40, -.44), (-.14, .70, -.45), (.12, .82, -.45), (.15, .52, -.44), (.40, .26, -.30), (.42, .54, -.30), (.38, .80, -.31)]
    XANH = lambda P_, n: mix('#2478c0', '#8cd4f8', ss(n[:, 1]*.6+n[:, 2]*.6, .0, 1.05)); w = []
    for i, c in enumerate(G): w += [bi((c[0]+.088*math.cos(t+i), c[1]+.088*math.sin(t+i), c[2]+.02), .034, XANH, 8, 5) for t in np.linspace(0, 2*math.pi, 6)[:-1]]
    out.append(fuse('giot', w)); out += [fuse(f'k{i+1}', [bi(c, .045, lambda P_, n: mix('#c8d4e4', '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.6, -.2, .7)), 12, 8)], pivot=c) for i, c in enumerate(G)]
    out.append(sui('sui', [(-.52, -.14, .1), (-.29, -.38, .55), (.0, -.50, .3), (.28, -.40, .8), (.53, -.12, .4)], .09, WB_-.03, .125, .016)); return out
@P('napto', elev=24)
def f():   # nắp chai khổng lồ có gân và ngôi sao; gốc ở mép dưới
    R, H = .235, .15; o = [lat('n', [([(R, 0), (R+.006, .01), (R+.006, H-.02), (R-.02, H), (0, H)], CO)], 36)]+[cyl_g(R+.007, .012, H-.03, a, .016, '#fff4e4') for a in np.linspace(0, 2*math.pi, 15)[:-1]]; o.append(sculpt('s', [(extr(star(.12, .056, 5), .014, (0, H+.006, 0), (-90, 0, 0)), LE)], .007, tris_max=200)); return fuse('nap', o)
# bọt lớn trên viên nho: (tên, hướng, bán kính, chỗ bám, tâm)
RX, RY = .200, .140
BIG = dict(b1=((-.285, -.005, .03), .082, (-.200, .0, .02)), b2=((-.180, .172, .03), .080, (-.130, .105, .02)), b3=((.0, .222, .04), .084, (.0, .136, .02)), b4=((.180, .172, .03), .080, (.130, .105, .02)), b5=((.285, -.005, .03), .082, (.200, .0, .02)))
@P('nhoto', elev=8, azim=-8)
def f():   # viên nho khô khổng lồ, gốc ở giữa; mỗi bọt nở ra từ chỗ bám trên nếp nhăn
    return [nho('nho', RX, RY, RY, 84, 34, depth=.20)]+[fuse(k, [bi(c, r, BOT, 18, 12)], pivot=p) for k, (c, r, p) in BIG.items()]
@P('nhotron', elev=8, azim=-8)
def f(): return nho('nho', RX, RY, RY, 60, 26, depth=.20)
P.run()
