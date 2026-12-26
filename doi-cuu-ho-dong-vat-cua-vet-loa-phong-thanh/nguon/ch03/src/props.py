import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch03/src/_raw/props')
TE, YE, CO, CR = '#2f8a9c', '#ffc84a', '#f0785c', '#fff4dc'
@P('hu')   # hũ của đội: thân trong, vành, nắp vặn có vạch, bên trong là vỏ ốc óng ánh
def f():
    body = sculpt('glassy_than', [(lathe(curve([(0, .012), (.085, .012), (.112, .035), (.115, .10), (.112, .185), (.090, .222), (.080, .240), (.072, .240), (.080, .218), (.100, .182), (.103, .10), (.10, .04), (0, .026)], 3), n=32), '#d8f4fa')], .0062, tris_max=1500)
    de = sculpt('de', [(ring((0, .020, 0), .094, .013, 'y'), TE), (ring((0, .233, 0), .078, .009, 'y'), '#e8f8fa')], .0055, tris_max=700)
    lid = lambda P_, n: mix(mix('#e8604c', '#ff9478', ss(n[:, 1], .3, 1)), '#fff0c8', (np.abs(P_[:, 0]) < .013)*(P_[:, 2] > -.01)*(n[:, 1] > .5)*1.0)
    nap = sculpt('nap', [([cyl((0, .240, 0), (0, .284, 0), .094)]+[cap((math.cos(a)*.094, .247, math.sin(a)*.094), (math.cos(a)*.094, .277, math.sin(a)*.094), .008) for a in np.linspace(0, 6.283, 17)[:-1]], lid), (cap((0, .288, .02), (0, .288, .075), .009), '#fff0c8')], .0052, tris_max=1200, pivot=(0, .240, 0))
    s = [ell((.03*math.cos(k*.9)*(1-k*.10), .062+k*.012, .03*math.sin(k*.9)*(1-k*.10)), .040-.004*k, .030-.003*k, .040-.004*k) for k in range(8)]
    return [body, de, nap, sculpt('oc', [(s, lambda P_, n: mix(mix('#ffd8ec', '#b8a4f0', ss(np.sin(P_[:, 1]*160), -.3, .6)), '#fffbe8', ss(n[:, 1], .5, 1)))], .0052, tris_max=700)]
@P('so')   # vỏ sò nằm ngửa, gân xòe quạt
def f():
    def g(U, V): a = (U-.5)*2.5; r = .13*V*(1+.05*np.cos(a*22)*V); return np.stack([np.sin(a)*r, .012+.055*np.sin(V*math.pi*.62)+.005*np.cos(a*22)*V, .05-np.cos(a)*r], 1)
    c = lambda P_, n: mix('#f07a6c', '#ffe4c8', ss(np.sin(np.hypot(P_[:, 0], P_[:, 2]-.05)*120), -.4, .7))
    return fuse('so', [grid('t', g, 45, 9, c, wrap=False), grid('d', lambda U, V: g(U, V)-np.array([0, .008, 0]), 45, 9, '#fff0dc', wrap=False, flip=True), sculpt('g', [(box((0, .02, .05), .035, .014, .018, .008), '#f0a084')], .005, tris_max=200)])
@P('oc')   # vỏ ốc xoắn nằm nghiêng
def f():
    s = [ell((-.10+k*.030, .058-k*.0045, 0), .042-.0035*k, .060-.0068*k, .060-.0068*k, (0, 0, 8)) for k in range(8)]; return sculpt('oc', [(s, lambda P_, n: mix('#fff0d4', '#c8845c', ss(np.sin(P_[:, 0]*95+np.arctan2(P_[:, 2], P_[:, 1]-.05)), .1, .8))), (ell((-.115, .050, .036), .032, .038, .024), '#ffb8a4')], .0052, tris_max=1000)
@P('mai')   # mai cua đã rỗng
def f():
    c = lambda P_, n: mix(mix('#e0603c', '#ffa468', ss(n[:, 1], .1, 1)), '#fff0d0', ss(nz3(P_, 46, 3), .34, .46)*.8)
    return sculpt('mai', [([ell((0, .038, 0), .115, .042, .080)]+[cap((s*.085, .040, .03), (s*(.115), .046, .055), .012, .004) for s in (1, -1)]+[cap((x, .046, .066), (x*1.1, .054, .088), .009, .003) for x in (-.05, -.018, .018, .05)], c)], .0056, tris_max=1100)
@P('mauxanh')
def f(): return sculpt('mauxanh', [([ell((x, y, z), .030, .021, .030) for x, y, z in ((0, 0, 0), (-.062, .012, .012), (-.118, -.010, -.008))], lit('#58b4ff', '#e0f6ff', .0, .9))], .0042, tris_max=420)
@P('maunhat')
def f(): return sculpt('maunhat', [([ell((x, y, z), .030, .021, .030) for x, y, z in ((0, 0, 0), (-.062, .012, .012), (-.118, -.010, -.008))], lit('#a8cce8', '#ffffff', .1, .9))], .0042, tris_max=420)
def giot(r, y0): return lathe(curve([(0, y0), (r*.62, y0+r*.18), (r, y0+r*.92), (r*.72, y0+r*1.62), (r*.26, y0+r*2.3), (0, y0+r*2.75)], 5), n=32)
def giotmau(nm, dam, sang):
    base = sculpt('chan', [([cyl((0, 0, 0), (0, .05, 0), .17, .15), cyl((0, .05, 0), (0, .20, 0), .07, .06), lathe([(0, .19), (.10, .19), (.155, .25), (.140, .262), (.09, .215), (0, .215)])], lambda P_, n: mix('#f2a08c', '#ffe0cc', ss(n[:, 1]+nz3(P_, 16)*.3, .1, .9)))], .0085, tris_max=1100)
    return [base, sculpt('glassy_giot', [(giot(.185, .225), '#e8f8ff')], .0085, tris_max=900), sculpt('nhat', [(giot(.150, .250), lit('#cfe4f0', '#ffffff', .2, 1))], .0085, tris_max=700, pivot=(0, .25, 0)), sculpt('mau', [(giot(.156, .246), lit(dam, sang, .1, 1))], .0085, tris_max=800, pivot=(0, .25, 0))]
@P('giotbt')
def f(): return giotmau('bt', '#2a6ed8', '#8cc8ff')
@P('giotng')
def f(): return giotmau('ng', '#d8323c', '#ff8a84')
@P('dong')   # miếng đồng: ba đồng xu màu cam đỏ
def f(): return sculpt('dong', [([cyl((-.045, .0, 0), (-.045, .026, 0), .062), cyl((.050, .0, .02), (.050, .026, .02), .062), cyl((.0, .028, .0), (.0, .054, .0), .062)], metal('#e08244', '#ffd8a8', '#a85430')), (ring((0, .055, 0), .042, .005, 'y'), '#ffc894')], .0052, tris_max=1100)
@P('sat')   # chiếc đinh và đai ốc bằng sắt
def f(): return sculpt('sat', [([cap((-.105, .024, .02), (.075, .024, .02), .015, .013), cyl((-.118, .024, .02), (-.102, .024, .02), .036), cap((.075, .024, .02), (.110, .024, .02), .013, .002)], metal('#8c98ac', '#eef4fc', '#58647c')), (ring((.02, .020, -.055), .036, .017, 'y', n=6), metal('#7c88a0', '#e4ecf8', '#505c74'))], .0050, tris_max=1100)
def vong(nm, prof, marks, c, axis='y', n=30):   # mặt tròn xoay, sọc sắc nét
    Q = np.array(curve(prof, 3), float); L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; T = L_/L_[-1]; vs = sorted(set(np.round(T, 4)) | {round(m+e, 4) for m in marks for e in (-.004, .004)})
    def f(U, V): r, h = np.interp(V, T, Q[:, 0]), np.interp(V, T, Q[:, 1]); a = U*2*math.pi; q = np.stack([r*np.cos(a), h, -r*np.sin(a)], 1); return q if axis == 'y' else np.stack([q[:, 1], q[:, 0]+.052, q[:, 2]], 1)
    return grid(nm, f, n, vs, c)
@P('lon')   # vỏ chai, vỏ lon ai bỏ quên
def f(): return vong('lon', [(0, -.078), (.040, -.078), (.050, -.066), (.050, .066), (.040, .078), (.034, .070), (0, .070)], (), lambda P_, n: np.where((np.abs(P_[:, 0]) > .064)[:, None], hexrgb('#d4e0e8'), np.where((np.abs(P_[:, 0]) < .030)[:, None], hexrgb('#fff4dc'), hexrgb('#3c8cc0'))), 'x') if 0 else fuse('lon', [vong('l', [(0, -.078), (.040, -.078), (.050, -.066), (.050, -.031), (.050, -.029), (.050, .029), (.050, .031), (.050, .066), (.040, .078), (.034, .070), (0, .070)], (), lambda P_, n: np.where((np.abs(P_[:, 0]) > .067)[:, None], hexrgb('#d4e0e8'), np.where((np.abs(P_[:, 0]) < .030)[:, None], hexrgb('#fff4dc'), hexrgb('#3c8cc0'))), 'x')])
@P('gio')   # túi vải đựng rác, quai cam
def f(): return fuse('gio', [vong('g', [(0, 0), (.135, 0), (.148, .03), (.155, .099), (.155, .101), (.160, .154), (.160, .156), (.168, .25), (.175, .27), (.160, .27), (.148, .20), (.135, .05), (0, .03)], (), lambda P_, n: np.where(((P_[:, 1] > .10) & (P_[:, 1] < .155) & (np.hypot(P_[:, 0], P_[:, 2]) > .152))[:, None], hexrgb(CR), hexrgb(TE))), sculpt('q', [([ring((0, .27, s*.158), .070, .011, 'z', a0=0, a1=180) for s in (1, -1)], CO)], .006, tris_max=500)])
@P('kep')   # kẹp gắp và găng tay
def f(): return sculpt('kep', [([cap((-.20, .018, -.02), (.14, .018, -.045), .010), cap((-.20, .018, .02), (.14, .018, .045), .010), cap((-.215, .018, 0), (-.20, .018, 0), .022)], '#e8604c'), ([ell((.17, .018, -.046), .035, .010, .020), ell((.17, .018, .046), .035, .010, .020)], '#ffd45a')], .0052, tris_max=700)
P.run()
