import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch07/src/_raw/props')
W1, W2, CR = wood('#e2b07a', '#b07c50'), wood('#c8925c', '#94643f', axis=1), '#fffaf0'
C1, C2, C3, C4 = '#3f8cc8', '#f08a3c', '#4fa860', '#e86a94'   # xanh muối nở · cam bột nở · lục muối ăn · hồng đường
GIAM = '#f0c45c'
def bi(c, r, col, us=12, vs=8, sy=1.0):
    def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+r*np.sin(t)*np.cos(a), c[1]-r*sy*np.cos(t), c[2]+r*np.sin(t)*np.sin(a)], 1)
    return grid('b', f, us, vs, col, flip=True, jitter=0)
def dia(name, r, y, col, us=30, c=(0, 0)):
    def f(u, v): a = u*2*math.pi; return np.stack([c[0]+v*r*np.cos(a), y+0*v, c[1]+v*r*np.sin(a)], 1)
    return grid(name, f, us, 3, col, flip=True, jitter=0)
def lat(name, segs, us=26, c=(0, 0, 0), pivot=None):   # mặt tròn xoay sơn nét
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*2*math.pi; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=True, jitter=0))
    return fuse(name, out, pivot)
FT = '/home/user/book/tools/blender/fonts/Baloo2-Bold.ttf'
def chu(t, w, h, c=(0, 0, 0), col='#5a3a2c'):   # chữ thật, mặt quay về phía trước (+z), vừa khung w x h, tâm tại c
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = t; cu.font = bpy.data.fonts.load(FT, check_existing=True); cu.size = 1; cu.resolution_u = 1; o = bpy.data.objects.new('t', cu); link(o); bpy.context.view_layer.update()
    m0 = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v = np.array([x.co[:2] for x in m0.vertices]); F = [tuple(p.vertices) for p in m0.polygons]; bpy.data.objects.remove(o)
    lo, hi = v.min(0), v.max(0); k = min(w/(hi[0]-lo[0]), h/(hi[1]-lo[1])); v = (v-(lo+hi)/2)*k; me = bpy.data.meshes.new('chu'); me.from_pydata([B((c[0]+x, c[1]+y, c[2])) for x, y in v], [], F); me.update(); ob = link(bpy.data.objects.new('chu', me))
    bm = bmesh.new(); bm.from_mesh(me); [f.normal_flip() for f in bm.faces if f.normal.y > 0]; bm.to_mesh(me); bm.free(); paint(ob, col, ao=0, jitter=0); shade_smooth(ob); vmat(ob, 'chu'); return ob
def the(t, w, h, col, c=(0, 0, 0), kh=.78):   # tấm nhãn: viền màu, nền kem, chữ
    return [sculpt('n', [(box(c, w/2, h/2, .005, .012), col)], .006, tris_max=120, clay_amp=0, ao=0, jitter=0), grid('m', lambda u, v: np.stack([c[0]+(u-.5)*(w-.026), c[1]+(v-.5)*(h-.026), 0*u+c[2]+.0072], 1), 2, 2, CR, wrap=False, jitter=0), chu(t, w-.044, (h-.03)*kh, (c[0], c[1], c[2]+.0095))]
# ── bốn lọ bột trắng giống hệt nhau và bốn chiếc nhãn
BOT = lambda P_, n: mix('#c4d4ea', '#ffffff', ss(n[:, 2]*.6-n[:, 0]*.4+nz3(P_, 40)*.12, -.5, .45))
for k, (t, col) in enumerate((('Muối nở', C1), ('Bột nở', C2), ('Muối ăn', C3), ('Đường', C4)), 1):
    @P(f'lo{k}')
    def f(col=col):
        return [lat('lo', [([(0, 0), (.088, .001), (.100, .012), (.102, .02)], '#a8dcec'), ([(.102, .02), (.103, .10), (.102, .195)], BOT), ([(.102, .195), (.098, .215), (.084, .232), (.082, .245)], '#bfe8f2'), ([(.082, .243), (.092, .244), (.094, .275), (.086, .285), (0, .287)], lambda P_, n: mix('#a8704a', '#e8bc84', ss(n[:, 1]+n[:, 2]*.4, -.3, .9)))], 22),
                sculpt('day', [(ring((0, .226, 0), .092, .011, n=18), col), ([ell((s*.030, .226, .108), .028, .017, .010, (0, 0, s*18)) for s in (-1, 1)]+[ball((0, .226, .112), .011)]+[cap((0, .222, .110), (s*.022, .180, .112), .007, .009) for s in (-1, 1)], col)], .0052, tris_max=520, ao=0)]
    @P(f'nhan{k}')
    def f(t=t, col=col): return fuse('nhan', the(t, .205, .118, col))
# ── bát giấm, chai giấm, thìa, đĩa rau, bát dưa góp
def bot(pts, col0='#e8c08c', col1='#fffcf2'): return [(ell(p[:3], p[3], p[3]*.86, p[3]) , lambda P_, n: mix(col0, col1, ss(n[:, 1]*.6+n[:, 2]*.4, -.4, .5))) for p in pts]
def chum(n, R, r0, r1, y0, y1, seed=1):   # đám bọt vun tròn
    r = random.Random(seed); out = []
    for i in range(n): a = i*2.4; d = R*math.sqrt((i+.4)/n); out.append((math.cos(a)*d, y0+(y1-y0)*(1-(d/R)**2)+r.uniform(-.006, .006), math.sin(a)*d, r.uniform(r0, r1)))
    return out
@P('bat')
def f():
    B_ = '#4a9cc0'
    r = random.Random(5); tr = [(math.cos(a)*q, y+r.uniform(-.004, .004), math.sin(a)*q, r.uniform(.026, .040)) for a, q, y in [(k*.52, .205, .135) for k in range(12)]+[(k*.52+.25, .222, .085) for k in range(12) if k % 3]+[(k*.7, .235, .03) for k in range(9)]]
    return [lat('bat', [([(.08, 0), (.095, .002), (.10, .02)], B_), ([(.10, .02), (.165, .06), (.195, .11)], CR), ([(.195, .11), (.202, .13)], '#f0846c'), ([(.202, .13), (.206, .148), (.200, .154), (.190, .148), (.180, .11)], CR)], 30), dia('giam', .184, .118, lambda P_, n: mix('#e8b03c', '#ffe08c', ss(nz3(P_, 14), -.4, .6))),
            sculpt('bot', bot(chum(26, .17, .030, .050, .10, .19)), .0074, tris_max=1100, pivot=(0, .10, 0), ao=.2), sculpt('tran', bot(tr), .0072, tris_max=1300, pivot=(0, .06, 0), ao=.2)]
@P('chaigiam')
def f():
    return fuse('chai', [lat('c', [([(0, 0), (.062, .001), (.072, .014)], '#dff0dc'), ([(.072, .014), (.073, .10), (.070, .20), (.040, .262), (.028, .285)], lambda P_, n: mix('#e0a838', '#ffe89c', ss(n[:, 2]*.6-n[:, 0]*.5, -.3, .7))), ([(.028, .285), (.027, .33), (.034, .335), (.034, .345)], '#dff0dc'), ([(.026, .345), (.027, .375), (0, .378)], '#a8704a')], 20)]+the('Giấm', .118, .085, '#e08a3c', (0, .11, .076)))
@P('thia', elev=30)
def f():   # thìa: gốc ở giữa lòng thìa, cán về bên phải
    return [sculpt('thia', [(ell((0, 0, 0), .046, .017, .036), '#c8904c'), (ell((0, .010, 0), .038, .012, .028), '#e8bc84'), (cap((.04, .004, 0), (.25, .055, 0), .010, .012), W1), (ball((.255, .056, 0), .015), '#4a94b0')], .0046, tris_max=560, ao=.1), sculpt('bot', [(ell((0, .020, 0), .036, .020, .027), BOT)], .0044, tris_max=220, ao=0)]
def que(r, n, R, y, L=.055):   # cà rốt, dưa chuột thái que
    out = []
    for i in range(n): a = i*2.4; d = R*math.sqrt((i+.3)/n); c = (math.cos(a)*d, y+.020*(1-d/R)+.006*(i % 3), math.sin(a)*d); out.append((box(c, L, .009, .010, .004, (r.uniform(-14, 14), r.uniform(0, 180), r.uniform(-10, 10))), ('#f08a3c', '#fff6dc', '#f08a3c', '#8cc86c')[i % 4]))
    return out
@P('rau', elev=40)
def f(): return sculpt('rau', [(lathe([(0, 0), (.10, 0), (.185, .022), (.19, .032), (.10, .016), (0, .014)]), lambda P_, n: mix(CR, '#5fa8c4', ss(np.hypot(P_[:, 0], P_[:, 2]), .165, .175)))]+que(random.Random(2), 22, .115, .034), .0050, tris_max=2300, ao=.25)
@P('duagop', elev=40)
def f():
    v = lat('bat', [([(.08, 0), (.095, .002), (.10, .02)], '#4a9cc0'), ([(.10, .02), (.165, .06), (.195, .11)], CR), ([(.195, .11), (.202, .13)], '#f2b84c'), ([(.202, .13), (.206, .148), (.200, .154), (.190, .148), (.180, .11)], CR)], 30)
    return fuse('dua', [v, dia('n', .186, .115, '#ffe8a8'), sculpt('r', que(random.Random(4), 28, .130, .146, .050)+[(ell((.07*math.cos(k*2.1), .190, .07*math.sin(k*2.1)), .020, .010, .012, (0, k*60, 0)), ('#e8483c', '#5cb050')[k % 2]) for k in range(6)], .0050, tris_max=2100, ao=.25)])
@P('banhcun', elev=36)
def f(): return sculpt('dia', [(lathe([(0, 0), (.07, 0), (.105, .035), (.095, .038), (.06, .012), (0, .012)]), '#5aa8c8'), ([cap((-.045, .034, .01), (.045, .034, -.005), .014)]+[ball((s*.05, .034+.0*s, .01+q*.016), .017) for s in (-1, 1) for q in (-1, 1)], '#e8b46c')], .0042, tris_max=700)
@P('buc')
def f(): return sculpt('buc', [(box((0, .05, 0), 1.02, .05, .13, .012), W1), ([box((0, .012, .128), 1.03, .012, .008, .004), box((0, .092, .128), 1.03, .010, .008, .004)], '#4a94b0')], .012, tris_max=600, ao=.1)
# ── núi lửa cát trên khay
SAND = lambda P_, n: mix(mix('#d09c58', '#f8dca0', ss(n[:, 1]*.6+n[:, 2]*.5+nz3(P_, 16)*.35, -.2, .8)), '#fff2c8', ss(P_[:, 1]+nz3(P_, 9)*.05, .30, .42)*.5)
HN = .42
@P('nui')
def f():
    def co(u, v):   # sườn núi có khe
        a = u*2*math.pi; r = .345*(1-v)**1.15+.078; r = r*(1+.05*np.sin(a*5+v*3)*(1-v)+.03*np.sin(a*9+1)*(1-v)); return np.stack([r*np.cos(a), .02+(HN-.02)*v, r*np.sin(a)], 1)
    n1 = grid('nui', co, 40, 12, SAND, flip=True); mg = lat('mg', [([(.078, HN), (.074, HN+.012), (.058, HN+.012), (.050, HN-.05), (0, HN-.05)], '#c89050')], 20)
    kh = lat('kh', [([(0, 0), (.43, 0), (.455, .035), (.445, .037), (.425, .016), (0, .016)], lambda P_, n: mix('#3c80a6', '#7cc4dc', ss(n[:, 1]+n[:, 2]*.3, -.2, .9)))], 40)
    chai = lat('chai', [([(.040, HN-.05), (.040, HN+.050), (.047, HN+.052), (.047, HN+.064), (.038, HN+.066), (.034, HN+.03), (0, HN+.03)], '#a4dcee')], 18)
    H = '#ff8270'
    def suon(a, v): r = .345*(1-v)**1.15+.078; return (r*math.cos(a), .02+(HN-.02)*v, r*math.sin(a))
    def dongbot(k, a0, v1, s):   # một dòng bọt chảy theo sườn núi
        r = random.Random(s); pts = []
        for i in range(13):
            t = i/12; v = 1-(1-v1)*t; a = a0+.16*math.sin(t*5+s); p = suon(a, v); w = .034+.018*t+(.020 if i == 12 else 0)+r.uniform(-.003, .003); pts.append((p[0], p[1]+.010, p[2], w))
            if i > 2: b = a+(.10 if i % 2 else -.10)*(1.1-.3*t); q = suon(b, v-.02); pts.append((q[0], q[1]+.004, q[2], w*.72))
        return sculpt(k, bot(pts, H, '#ffd4c8'), .0098, tris_max=1000, pivot=(0, HN+.05, 0), ao=.2)
    return [fuse('nui', [n1, mg, kh, chai]), sculpt('bot', bot([(x, y+HN+.03, z, q) for x, y, z, q in chum(20, .105, .028, .044, 0, .085, 3)], H, '#ffd4c8'), .0074, tris_max=900, pivot=(0, HN+.02, 0), ao=.2),
            dongbot('c1', math.radians(96), .06, 1), dongbot('c2', math.radians(40), .16, 2), dongbot('c3', math.radians(150), .12, 3), dongbot('c4', math.radians(68), .34, 4)]
def binhrot(t, col, nuoc):   # ca rót: gốc ở đáy, vòi về bên phải
    return fuse('ca', [lat('c', [([(0, 0), (.080, .001), (.092, .014)], CR), ([(.092, .014), (.098, .08), (.094, .15), (.074, .215), (.070, .235)], nuoc), ([(.070, .235), (.078, .262), (.072, .264), (.062, .235), (0, .232)], CR)], 22), sculpt('q', [(tube([(-.066, .24, 0), (-.13, .235, 0), (-.150, .17, 0), (-.128, .10, 0), (-.088, .085, 0)], .012), col), (ell((.082, .256, 0), .026, .012, .024, (0, 0, 24)), CR)], .0055, tris_max=420, ao=0)]+the(t, .125, .080, col, (0, .10, .102)))
@P('canuoc')
def f(): return binhrot('Nước', '#2f7cb0', lambda P_, n: mix('#5ab0e0', '#c8ecfa', ss(n[:, 2]*.6-n[:, 0]*.5, -.3, .8)))
@P('cagiam')
def f(): return binhrot('Giấm', '#d8782c', lambda P_, n: mix('#e0a838', '#ffe89c', ss(n[:, 2]*.6-n[:, 0]*.5, -.3, .8)))
for nm, c0, c1 in (('dongnuoc', '#5ab0e0', '#d0f0fc'), ('donggiam', '#e8ac38', '#fff0b0')):
    @P(nm)
    def f(c0=c0, c1=c1): return grid('dong', lambda u, v: np.stack([(.015-.004*v)*np.cos(u*2*math.pi), -.17*(1-v), (.015-.004*v)*np.sin(u*2*math.pi)], 1), 10, 4, lambda P_, n: mix(c0, c1, ss(n[:, 0]*-.6+n[:, 2]*.4, -.2, .6)), flip=True, jitter=0)
# ── mô hình khổng lồ: bình tròn, hạt giấm vàng, khối muối nở xanh, bong bóng khí
RX, RY, YC = .92, .66, .70; HM = 1.50; LV = .94
def bau(k=1.0, y0=.045, y1=1.30): return [(RX*k*math.sqrt(max(0, 1-((y-YC)/RY)**2)), y) for y in np.linspace(y0, y1, 16)]
def vong(name, pts, col, us=44, a0=0, a1=360, flip=True):
    q = np.array(pts, float); n = len(q)
    def f(u, v): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = math.radians(a0)+u*math.radians(a1-a0); return np.stack([r*np.cos(a), y, r*np.sin(a)], 1)
    return grid(name, f, us, n, col, flip=flip, wrap=a1-a0 >= 360, jitter=0)
@P('binh', elev=6, azim=0)
def f():
    vo = vong('glass_vo', bau()+[(.225, 1.335), (.215, HM)], '#d4f2fa'); r_ = lambda y: RX*.965*math.sqrt(max(0, 1-((y-YC)/RY)**2))
    sau = vong('sau', [(r_(y), y) for y in np.linspace(.07, LV, 9)], lambda P_, n: mix('#ffdf8c', '#fff6d4', ss(P_[:, 1], .1, LV)), 22, 180, 360, flip=False)
    sau2 = vong('sau2', [(r_(y)*1.02, y) for y in np.linspace(LV, 1.30, 5)], lambda P_, n: mix('#c4e8f2', '#eefaff', ss(P_[:, 1], LV, 1.3)), 22, 180, 360, flip=False)
    mat = dia('mat', r_(LV), LV, lambda P_, n: mix('#ffe9a4', '#fffbe4', ss(nz3(P_, 5), -.4, .6)), 40); 
    vien = sculpt('v', [(ring((0, HM, 0), .222, .026, n=30), '#8cd4e4'), (ring((0, 1.325, 0), .235, .018, n=30), '#a8e0ec'), (lathe([(0, .0), (.50, 0), (.55, .03), (.50, .075), (.38, .055), (0, .05)]), '#4a94b0')], .0125, tris_max=1300, ao=.1)
    def sang(a, y0, y1, w): return grid('sg', lambda u, v: (lambda y: np.stack([RX*1.004*np.sqrt(1-((y-YC)/RY)**2)*np.cos(np.radians(a+(u-.5)*w*np.sin(np.pi*(.08+.84*v)))), y, RX*1.004*np.sqrt(1-((y-YC)/RY)**2)*np.sin(np.radians(a+(u-.5)*w*np.sin(np.pi*(.08+.84*v))))], 1))(y0+(y1-y0)*v), 3, 9, '#ffffff', wrap=False, flip=True, jitter=0)
    return [fuse('khung', [sau, sau2, mat, vien]), vo, fuse('sang', [sang(140, .72, 1.14, 9), sang(127, .92, 1.16, 5)])]
def el(c, a, b_, d, col, us=12, vs=8):
    def f(u, v): t = v*math.pi; q = u*2*math.pi; return np.stack([c[0]+a*np.sin(t)*np.cos(q), c[1]-b_*np.cos(t), c[2]+d*np.sin(t)*np.sin(q)], 1)
    return grid('e', f, us, vs, col, flip=True, jitter=0)
def mat_(c, r, zf):   # mắt to, miệng cười, má hồng; zf = mặt trước
    x, y, z = c; o = []
    for q in (-1, 1): o += [el((x+q*.36*r, y+.10*r, zf), .15*r, .20*r, .06*r, '#3c2c3c'), el((x+q*.36*r-.05*r, y+.18*r, zf+.055*r), .055*r, .06*r, .03*r, '#ffffff', 8, 6), el((x+q*.66*r, y-.14*r, zf-.05*r), .13*r, .085*r, .06*r, '#ff8c80', 10, 6)]
    return o+[sculpt('mieng', [(tube([(x-.17*r, y-.14*r, zf+.02*r), (x-.08*r, y-.23*r, zf+.04*r), (x+.08*r, y-.23*r, zf+.04*r), (x+.17*r, y-.14*r, zf+.02*r)], .04*r), '#7a3040')], .0022, tris_max=140, ao=0, clay_amp=0)]
@P('chua', elev=8, azim=0)
def f():   # hạt giấm (chất chua): cục vàng, tay cầm viên bi trắng
    r = .128; Y = lambda P_, n: mix('#f0a020', '#ffe468', ss(n[:, 1]*.6+n[:, 2]*.5-n[:, 0]*.2, -.3, .9))
    return [fuse('than', [sculpt('t', [([ell((0, 0, 0), r, r*.94, r*.90), ell((-.075, .060, 0), .055, .050, .05), ell((.050, .092, 0), .048, .044, .05), ell((-.03, -.085, 0), .07, .05, .06)]+[cap((-.105, -.01, .03), (-.155, -.055, .05), .022, .026), cap((.105, -.02, .03), (.150, -.055, .06), .022, .026)], Y)], .0062, tris_max=800, ao=.15)]+mat_((0, 0, 0), r, r*.90)), fuse('bi', [bi((.165, -.085, .085), .046, lambda P_, n: mix('#b8c8dc', '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.4, -.6, .4)), 16, 10)], pivot=(.165, -.085, .085))]
@P('khoi', elev=8, azim=0)
def f():   # khối muối nở: khối xanh, ôm quả bóng khí còn xẹp
    r = .115; X = lambda P_, n: mix('#2f78b8', '#8cd0f4', ss(n[:, 1]*.6+n[:, 2]*.5-n[:, 0]*.2, -.3, .9))
    return [fuse('than', [sculpt('t', [(box((0, 0, 0), r, r, r*.86, .034), X), ([cap((-.105, -.02, .05), (-.085, -.075, .125), .021, .024), cap((.105, -.02, .05), (.085, -.075, .125), .021, .024)], X)], .0062, tris_max=800, ao=.15)]+mat_((0, .035, 0), r, r*.88)), sculpt('xep', [(ell((0, -.075, .135), .072, .034, .036), lambda P_, n: mix('#f07a94', '#ffd4dc', ss(n[:, 1]*.7+n[:, 2]*.3, -.2, .8))), (cap((.062, -.072, .135), (.095, -.060, .135), .012, .016), '#f07a94')], .0052, tris_max=300, ao=0)]
@P('sp', elev=8, azim=0)
def f():   # sau khi gặp nhau: giọt nước và mảnh muối tan
    return [sculpt('nuoc', [([ell((-.08, -.03, .03), .070, .066, .06), cap((-.08, .00, .03), (-.08, .085, .03), .050, .008)], lambda P_, n: mix('#3c9cdc', '#c4ecff', ss(n[:, 1]*.5+n[:, 2]*.5-n[:, 0]*.3, -.2, 1.0))), (ell((-.105, .00, .088), .012, .020, .006, (0, 0, -18)), '#ffffff')], .0052, tris_max=480, pivot=(-.08, 0, .03), ao=0),
            sculpt('muoi', [([box((.085, -.05, .04), .046, .040, .030, .008, (18, 24, 12)), box((.125, -.075, .06), .026, .022, .020, .006, (-10, 40, 20))], lambda P_, n: mix('#a8c4a0', '#fdfff0', ss(n[:, 1]*.5+n[:, 2]*.5, -.3, .6)))], .0050, tris_max=360, pivot=(.095, -.06, .04), ao=0)]
@P('khi', elev=6, azim=0)
def f():   # bong bóng khí các-bô-níc: một viên đen ở giữa, hai viên đỏ hai bên
    R = '#e8483c'; g = lambda c: (lambda P_, n: mix(c, '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.5-n[:, 0]*.4, .8, 1.25)*.9))
    return [fuse('phan', [bi((0, 0, 0), .052, g('#4a4458'), 14, 9), bi((-.076, 0, 0), .046, g(R), 14, 9), bi((.076, 0, 0), .046, g(R), 14, 9)]), fuse('glass_cau', [bi((0, 0, 0), .150, '#e4f8ff', 24, 14)]), sculpt('vien', [(ell((-.070, .092, .092), .036, .014, .010, (30, -20, 38)), '#ffffff'), (ring((0, 0, 0), .150, .0062, axis='z', n=30), '#c4ecfa')], .0056, tris_max=520, ao=0)]
@P('bongto', elev=4, azim=0)
def f():   # quả bóng lớn úp trên miệng bình, gốc ở miệng bình
    prof = curve([(.226, -.045), (.232, -.02), (.20, .03), (.16, .09), (.26, .22), (.385, .44), (.36, .66), (.20, .83), (.05, .885), (0, .89)], 3)
    c = lambda P_, n: mix(mix('#d84458', '#ff8c80', ss(n[:, 1]*.5+n[:, 2]*.5-n[:, 0]*.35, -.5, .7)), '#fff0ec', ss(n[:, 1]*.55+n[:, 2]*.55-n[:, 0]*.60, .88, 1.0)*.85)
    return [lat('bong', [(prof, c)], 32, pivot=(0, -.01, 0)), lat('co', [([(.226, -.05), (.250, -.04), (.250, -.012), (.235, 0)], '#f2b84c'), ([(.235, 0), (.20, .035), (.12, .055), (0, .06)], '#ee6a66')], 32)]
@P('dam', elev=6, azim=0)
def f():   # đám hạt nhỏ còn lại trong bình
    r = random.Random(11); out = []; Y = lambda P_, n: mix('#f0a020', '#ffe468', ss(n[:, 1]*.6+n[:, 2]*.5, -.3, .9)); X = lambda P_, n: mix('#2f78b8', '#8cd0f4', ss(n[:, 1]*.6+n[:, 2]*.5, -.3, .9)); T = '#ffffff'
    for g in range(4):
        q = []
        for i in range(4):
            a = (g*4+i)*2.4; d = .62*math.sqrt((g*4+i+1)/17); x, z = d*math.cos(a), .16+d*math.sin(a)*.42; y = .30+.42*((g*4+i)*7 % 16)/16
            q += [bi((x, y, z), .050, Y, 10, 7), bi((x+.044, y-.018, z+.034), .017, T, 7, 5)]; x2, y2 = x+r.uniform(-.13, .13), y-.13
            q += [sculpt('k', [(box((x2, y2, z), .040, .040, .036, .012, (0, r.uniform(-30, 30), r.uniform(-15, 15))), X)], .009, tris_max=70, ao=0, clay_amp=0)]
        out.append(fuse(f'd{g+1}', q))
    return out
P.run()
