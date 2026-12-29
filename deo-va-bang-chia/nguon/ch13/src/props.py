# đồ vật chương 13: tàu Tích Tắc có bốn cái cần và thang nấc đếm được, tã, ti giả, bút chì, ống tay dài, yếm, răng, râu bạc quấn tàu, bàn tay sáu ngón của Bé Dư, tấm ảnh, gương soi, mây và đồng hồ trôi
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch13/src/_raw/props')
KEM, SAN, VANG, HONG, LAM, NGOC, GO, GODAM, CHI = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886', '#a8785c', '#4c4658'
def nhe(name, parts, res=.6, pivot=None, goc=38, jitter=.012):
    obs = []
    for prims, col, *rr in parts:
        claylib.RES = rr[0] if rr else res; bm = bmesh.new()
        for p in flat([prims]): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=jitter); obs.append(ob)
    for ob in obs: vmat(ob, name)
    o = fuse(name, obs) if len(obs) > 1 else obs[0]; o.name = name
    for f in o.data.polygons: f.use_smooth = True
    o.data.set_sharp_from_angle(angle=math.radians(goc))
    if pivot is not None: set_pivot(o, pivot)
    return o
bong = lambda a, b: (lambda Q, n: mix(a, b, ss(n[:,1]*.6+n[:,2]*.5, -.5, .9)))
# ═════ tàu Tích Tắc: gốc giữa tàu, sát đất; mũi tàu về -x. Sàn y .30, x -1.02…1.98, z ±.46
FX, FY, FR = -.55, 1.10, .36          # quạt nấc của cần xanh: nấc i ở góc 160 - 20 i
VX, VY, VD = -.10, 1.52, .215           # thanh trượt của cần vàng: nấc i ở x VX + VD i
TX, TY, TD = 1.80, .80, .105          # thang của cần tím: nấc i ở y TY + TD i
ZB = -.44
def den(name, p, c, r=.030): return nhe(name, [(ell(p, r, r, r*.75), bong(c, '#ffffff')), (ring(p, r*1.25, .006, axis='z', n=10), '#fff6d0', .2)], .28)
@P('tau')
def f():
    L = []; A = L.append
    # gầm, sàn, viền sọc
    A((box((.48,.20,0), 1.50,.055,.43,.03), bong('#3c7f94', '#6cb4c0'))); A((box((.48,.275,0), 1.53,.026,.47,.016), bong('#d8a878', '#f4d4a4'))); A(([box((x,.303,0), .006,.003,.45,.001) for x in np.linspace(-.84,1.8,12)], '#c89868', .3))
    A(([ell((x,.205,.440), .030,.030,.012) for x in np.linspace(-.80,1.80,12)], VANG, .35))
    # nồi hơi, ống khói, vòm
    A((cyl((-2.02,.66,0),(-1.10,.66,0), .33, n=30), bong('#3f8ba0', '#86ccd2'))); A(([cyl((x,.66,0),(x+.05,.66,0), .345, n=30) for x in (-1.98,-1.16)], bong('#d8963c', '#ffdc84'))); A((ell((-2.03,.66,0), .10,.30,.30), bong('#e0705c', '#f8a08c')))
    A((box((-1.55,.22,0), .50,.10,.36,.05), bong('#3c7f94', '#6cb4c0'))); A((lathe([(.10,0),(.085,.20),(.095,.30),(.155,.40),(.165,.44),(.12,.45),(0,.40)], (-1.80,.93,0), n=18), bong('#e0705c', '#f8a08c'))); A((lathe([(.13,0),(.13,.07),(.10,.14),(.04,.18),(0,.185)], (-1.38,.95,0), n=18), bong('#d8963c', '#ffdc84')))
    A(([cap((-2.10,.10,z),(-2.36,.05,z*.45), .030) for z in (-.30,-.15,0,.15,.30)], bong('#e0705c', '#f8a08c'), .4)); A((box((-2.36,.05,0), .03,.03,.17,.02), KEM))
    # mặt đồng hồ có mắt, miệng ở sườn nồi hơi
    A((cyl((-1.55,.66,.26),(-1.55,.66,.375), .315, n=34), bong('#d8963c', '#ffdc84'))); A((cyl((-1.55,.66,.30),(-1.55,.66,.388), .272, n=34), bong('#f4e8d4', '#fffdf6')))
    A(([box((-1.55+.235*math.sin(a),.66+.235*math.cos(a),.392), .008 if k%3 else .012,.018 if k%3 else .026,.004,.003,(0,0,-math.degrees(a))) for k, a in enumerate(np.linspace(0,2*math.pi,13)[:-1])], '#3c80a6', .35))
    A(([ell((-1.55+s*.095,.735,.392), .036,.046,.012) for s in (-1,1)], '#3c3038', .5)); A(([ell((-1.55+s*.095-.011,.752,.402), .012,.014,.005) for s in (-1,1)], '#ffffff', .3)); A((tube([(-1.55+.115*math.sin(a),.625-.075*math.cos(a),.394) for a in np.linspace(-1.05,1.05,9)], .010), '#8c4c58', .35)); A(([ell((-1.55+s*.175,.655,.391), .034,.022,.007) for s in (-1,1)], '#f8a8b4', .35))
    # lan can sau, chân giá bảng cần
    A(([cap((x,.30,ZB),(x,.66,ZB), .017) for x in (-.98,-.55,-.08,.40,.90,1.40,1.94)], KEM, .4)); A((cap((-1.0,.67,ZB),(1.96,.67,ZB), .024), bong('#e0705c', '#f8a08c'), .4))
    # quạt nấc cần xanh
    A((cap((FX,.64,ZB),(FX,FY,ZB), .034), bong('#8e6656', '#c49464'), .5)); arc = [(.41*math.cos(math.radians(a)), .41*math.sin(math.radians(a))) for a in np.linspace(172,8,24)]; A((extr(arc+[(.08,-.07),(-.08,-.07)], .035, (FX,FY,ZB-.005)), bong('#bcd8e8', '#f4fbff')))
    A((tube([(FX+x,FY+y,ZB+.016) for x, y in arc], .016), bong('#3c80a6', '#7cbcdc'), .5))
    A(([cyl((FX+FR*math.cos(math.radians(160-20*i)),FY+FR*math.sin(math.radians(160-20*i)),ZB+.01),(FX+FR*math.cos(math.radians(160-20*i)),FY+FR*math.sin(math.radians(160-20*i)),ZB+.026), .030 if i else .018, n=14) for i in range(8)], '#8cb4cc', .5))
    # thanh trượt cần vàng
    A(([cap((x,.64,ZB),(x,VY-.05,ZB), .024) for x in (VX-.07,VX+8*VD+.07)], bong('#8e6656', '#c49464'), .5)); A((box((VX+4*VD,VY,ZB-.005), 4*VD+.15,.080,.018,.03), bong('#f4dca0', '#fff8e4'))); A((box((VX+4*VD,VY-.035,ZB+.014), 4*VD+.05,.010,.006,.004), '#d8a850'))
    A(([cyl((VX+VD*i,VY+.035,ZB+.01),(VX+VD*i,VY+.035,ZB+.022), .026, n=14) for i in range(1,9)], '#d8b878', .5)); A(([box((VX+VD*i,VY-.035,ZB+.018), .005,.024,.005,.002) for i in range(0,9)], '#b8843c', .3))
    # thang cần tím
    A((box((TX,1.20,ZB-.005), .062,.62,.018,.03), bong('#d8c8f0', '#fbf6ff'))); A(([box((TX,TY+TD*i-.052,ZB+.014), .050,.004,.004,.002) for i in range(1,11)], '#a98ad6', .3)); A(([cyl((TX,TY+TD*i,ZB+.01),(TX,TY+TD*i,ZB+.022), .026, n=14) for i in range(1,10)], '#b8a0dc', .5)); A((ell((TX,1.86,ZB), .055), bong('#a98ad6', '#e0ccfa'))); A((box((TX,.56,ZB+.09), .085,.10,.08,.03), bong('#a98ad6', '#dcc8f8')))
    A((box((-.90,.33,.20), .075,.035,.09,.02), bong('#5c6d86', '#94a4bc')))
    # bánh phía sau (đứng yên) và trục
    A(([cyl((x,.145,-.40),(x,.145,-.34), .142, n=18) for x in (-1.80,-1.30,-.30,.55,1.45)], '#5c6d86', .6))
    O = [nhe('than', [(p, c, *(r or [.5])) if not r else (p, c, r[0]*.72) for p, c, *r in L], .5)]
    for k, x in enumerate((-1.80,-1.30,-.30,.55,1.45)):
        O.append(nhe(f'banh{k+1}', [(ring((x,.145,.40), .117,.025,axis='z',n=22), bong('#5c6d86', '#94a4bc')), (cyl((x,.145,.385),(x,.145,.405), .104, n=20), bong('#e0705c', '#f8a08c')), ([cap((x,.145,.412),(x+.09*math.cos(a),.145+.09*math.sin(a),.412), .012) for a in np.linspace(0,2*math.pi,6)[:-1]], VANG, .35), (ell((x,.145,.415), .030,.030,.016), KEM, .3)], .40, (x,.145,.40)))
    def tay(name, p, dr, c0, c1, dai, r=.052): return nhe(name, [(cap(p, (p[0]+dr[0]*dai,p[1]+dr[1]*dai,p[2]), .017), bong('#7c8ca4', '#c4d0dc'), .45), (ell((p[0]+dr[0]*dai,p[1]+dr[1]*dai,p[2]), r), bong(c0, c1), .8), (ell(p, .036,.036,.024), bong(c0, c1), .5)], .6, p)
    g = math.radians(160)
    O.append(tay('do', (-.90,.36,.20), (0,1), '#e0503c', '#fc8c74', .30, .056)); O.append(tay('xanh', (FX,FY,ZB+.055), (math.cos(g),math.sin(g)), '#2f7cb4', '#7cc4ec', .46))
    O.append(nhe('vang', [(cap((VX,VY-.035,ZB+.04),(VX,VY-.035,ZB+.10), .016), '#c4d0dc', .45), (cap((VX,VY-.12,ZB+.10),(VX,VY-.02,ZB+.10), .030), bong('#e8a030', '#ffe07c'), .7), (ell((VX,VY-.135,ZB+.10), .046), bong('#e8a030', '#ffe07c'), .8)], .6, (VX,VY-.035,ZB+.04)))
    O.append(nhe('tim', [(cap((TX,.60,ZB+.19),(TX+.34,.68,ZB+.19), .018), bong('#7c8ca4', '#c4d0dc'), .45), (cap((TX+.31,.673,ZB+.12),(TX+.31,.673,ZB+.27), .030), bong('#8c62c8', '#d0b0f8'), .7), (ell((TX,.60,ZB+.19), .040,.040,.026), bong('#8c62c8', '#d0b0f8'), .5)], .6, (TX,.60,ZB+.19)))
    O.append(nhe('kimdai', [(cap((-1.55,.66,.402),(-1.55,.855,.402), .009,.006), '#e0604c'), (ell((-1.55,.66,.406), .022,.022,.010), '#e0604c')], .4, (-1.55,.66,.402))); O.append(nhe('kimngan', [(cap((-1.55,.66,.398),(-1.435,.725,.398), .011,.008), '#3c80a6')], .4, (-1.55,.66,.398)))
    for i in range(1, 8): O.append(den(f'x{i}', (FX+FR*math.cos(math.radians(160-20*i)),FY+FR*math.sin(math.radians(160-20*i)),ZB+.034), '#ffd23c', .034))
    for i in range(1, 9): O.append(den(f'v{i}', (VX+VD*i,VY+.035,ZB+.030), '#ff9c3c', .031))
    for i in range(1, 10): O.append(den(f't{i}', (TX,TY+TD*i,ZB+.030), '#ffd23c', .031))
    return O
# ── cờ số trên thang tím, chốt chặn
def co(n, s, c0, c1):
    return fuse('co', [nhe('c', [(cap((0,0,0),(s*.12,0,0), .008), '#c49464', .35), (extr([(s*.10,-.068),(s*.30,-.068),(s*.30,.068),(s*.10,.068)], .016, (0,0,0)), bong(c0, c1)), (ell((0,0,.004), .020), VANG, .4)], .6), chu('s', str(n), .135, .010, (s*.20,.0,.012), '#fffaf0')])
@P('co7')
def f(): return co(7, -1, '#e47860', '#f8a08c')
@P('co8')
def f(): return co(8, 1, '#3c8c98', '#74bcc4')
@P('co9')
def f(): return co(9, -1, '#d88c30', '#f8c060')
# ── đồ em bé
@P('ta')
def f():      # tã phồng: gốc giữa hông
    w = lambda Q, n: mix(mix('#d4dcec', '#ffffff', ss(n[:,1]*.6+n[:,2]*.5, -.6, .7)), '#a8d4ec', ss(np.sin(Q[:,0]*92)*np.sin(Q[:,1]*92+1), .80, .90)*.9)
    return nhe('ta', [([ell((0,-.004,0), .098,.060,.086), ell((-.046,-.026,.0), .056,.046,.066), ell((.046,-.026,.0), .056,.046,.066), ell((0,.0,-.045), .080,.058,.052)], w, 1), (lathe([(.076,.028),(.086,.044),(.080,.058),(.066,.050)], n=26, kz=.90), bong('#e4e8f4', '#ffffff')), (extr([(0,.030),(.058,-.028),(-.058,-.028)], .020, (0,.030,.078), (12,0,0)), bong('#e8eef8', '#ffffff')), (cap((-.030,.036,.094),(.030,.036,.094), .0070), '#f2b83c', .5), (ell((.034,.036,.095), .013), '#f0826c', .5)], .8)
@P('tigia')
def f(): return nhe('tigia', [(ell((0,0,0), .046,.034,.012), bong('#58a4cc', '#a8dcf4')), (ring((0,-.004,.020), .026,.0062, axis='z', n=20), bong('#e8a030', '#ffe07c'), .5), (ell((0,0,.010), .018,.018,.010), KEM, .5)], .7)
@P('butchi')
def f(): return nhe('butchi', [(cyl((0,-.06,0),(0,.13,0), .017, n=6), bong('#e8a030', '#ffdc74')), (cyl((0,.13,0),(0,.148,0), .0175, n=12), '#c4d0dc'), (cyl((0,.148,0),(0,.172,0), .016, n=12), bong('#e87c90', '#fcb4c0')), (cyl((0,-.10,0),(0,-.06,0), .004,.017, n=6), '#f4d8a8'), (ell((0,-.098,0), .006,.010,.006), '#4c4658', .4)], .6)
@P('ongtay')
def f():      # ống tay thừa: tròng ngoài cổ tay, rủ xuống -y
    st = lambda Q, n: mix(mix('#e88ca4', '#fcc4d0', ss(n[:,2]*.6+n[:,1]*.3, -.5, .9)), '#a8d8dc', ss(-Q[:,1], .115, .122)*(1-ss(-Q[:,1], .150, .157)))
    return nhe('ongtay', [(lathe([(.030,.030),(.042,-.02),(.050,-.09),(.058,-.17),(.062,-.215),(.050,-.212),(.030,-.10)], n=22, kz=.72), st), (ring((0,-.212,0), .058,.007, n=20), '#fff2f4', .4)], .8)
@P('yem')
def f(): return nhe('yem', [(extr([(.078*math.sin(a)*(1 if abs(a) < 2.2 else .8),-.010-.088*math.cos(a)) for a in np.linspace(-2.6,2.6,22)], .010, (0,0,0), (-6,0,0)), bong('#e8ecf6', '#ffffff')), (extr([(x*.028,y*.028) for x, y in star(1,.46)], .010, (0,-.040,.008), (-6,0,0)), bong('#f0b03c', '#ffe08c'), .6), (tube([(.080*math.sin(a),-.010-.092*math.cos(a),.004) for a in np.linspace(-2.5,2.5,18)], .005), HONG, .4)], .6)
@P('rang')
def f(): return nhe('rang', [(box((0,0,0), .017,.021,.007,.006), bong('#ece8f4', '#ffffff'))], .9)
@P('mong')
def f(): return nhe('mong', [([ell((s*.052,0,-.020), .062,.066,.058) for s in (-1,1)], lambda Q, n: mix(mix('#2a2730', '#5c5a6c', ss(n[:,1]*.6-n[:,2]*.45, -.2, 1.0)), '#d8d6ea', ss(n@np.array([-.35,.55,-.75]), .962, .985)))], 1)
# ── râu bạc
toc = lambda Q, n: mix(mix('#b8b4d0', '#ffffff', ss(n[:,1]*.6+n[:,2]*.5, -.6, .7)), '#d0cce4', ss(np.sin((Q[:,1]+Q[:,2])*150+Q[:,0]*9), .2, .9)*.35)
@P('raucam')
def f():      # gắn vào khớp đầu Vua: ria cong, lông mày, chùm râu cằm. miệng ở (0,.075,.12)
    ria = [tube([(s*.006,.066,.134),(s*.036,.074,.136),(s*.070,.062,.126),(s*.098,.070,.108),(s*.112,.092,.100)], .017,.006) for s in (-1,1)]
    rau = [tube([(x,.030,.118),(x*1.15,-.020,.130),(x*.9,-.075,.140),(x*.45,-.125,.150)], .030,.012) for x in (-.050,-.018,.018,.050)]
    return nhe('raucam', [(ria, toc, .6), (rau, toc, .6), ([tube([(s*.022,.172,.112),(s*.048,.186,.106),(s*.078,.176,.092)], .011,.005) for s in (-1,1)], toc, .45)], .6)
CXR, HXR, HZR = -.12, 2.30, .64
def vongtau(t):      # t: số vòng (0…3), bắt đầu ở giữa mặt trước, đi về bên trái rồi vòng ra sau
    u = (t % 1)*2*math.pi; c, s = math.cos(u), math.sin(u); e = .42; x = -HXR*math.copysign(abs(s)**e, s); z = HZR*math.copysign(abs(c)**.9, c); return (CXR+x, .345-.095*t+.012*math.sin(t*40), z+.012*math.sin(t*57))
@P('rauquan')
def f():      # gắn theo tàu. d1 d2 d3: từ cằm Vua (đứng ở x -.30, z .16) xuống mép sàn; k1…k8: ba vòng quanh tàu
    O = [nhe('d1', [([tube([(-.30+x,.44,.30),(-.30+x*1.1,.385,.335),(-.28+x,.345,.355),(-.24+x*.6,.335,.36)], .034,.036) for x in (-.03,.0,.03)], toc)], .6, (-.30,.44,.30)), nhe('d2', [([tube([(-.24,.335+dy,.36+dz),(-.13,.36+dy,.30+dz),(-.02,.345+dy,.36+dz),(.08,.335+dy,.42+dz)], .036) for dy, dz in ((0,-.02),(.022,.012),(0,.035))], toc)], .6, (-.24,.335,.36)), nhe('d3', [([tube([(.08,.335,.42+dz),(.03,.350,.50),(-.05,.350,.58+dz*.4),(CXR,.345,HZR+.012)], .040) for dz in (-.02,.02)], toc)], .6, (.08,.335,.42))]
    T0 = np.linspace(0, 2.94, 9)
    for k in range(8):
        ts = np.linspace(T0[k], T0[k+1]+(.006 if k < 7 else 0), 25 if k < 7 else 23); q = [vongtau(t) for t in ts]
        pr = [tube(q, .044, .044 if k < 7 else .012), tube([(x,y+.026*math.sin(i*1.4),z+.026*math.cos(i*1.4)) for i, (x,y,z) in enumerate(q)], .026, .026 if k < 7 else .006)]
        O.append(nhe(f'k{k+1}', [(pr, toc)], .30, q[0]))
    return O
@P('soirau')
def f(): return nhe('soirau', [(tube([(0,.032,.128),(.004,.004,.142),(.014,-.026,.150),(.032,-.050,.152),(.050,-.056,.148),(.056,-.042,.146)], .0085,.0055), bong('#c8cce4', '#ffffff'))], .7)
# ── bàn tay Bé Dư: a năm ngón xòe, b giơ một ngón; gốc ở cổ tay
tim = lambda Q, n: mix('#a682d8', '#e6d0fa', ss(n[:,1]*.5+n[:,2]*.5-n[:,0]*.3, -.4, .9))
def bantay(name, x, ng, nam=()):
    p = lambda a, r, z=0: (x+r*math.sin(math.radians(a)), .012+r*math.cos(math.radians(a)), z)
    L = [([ell((x,.022,0), .068,.066,.036), cap((x,-.05,0),(x,-.26,-.01), .038,.044)], tim, .8), ([cap(p(a,.045),p(a,d), .021,.019) for a, d in ng], tim, .55), ([ell(p(a,d-.004,.012), .014,.018,.011) for a, d in ng], '#fbd3e2', .5), (ell((x,.014,.030), .034,.030,.010), '#fbd3e2', .6)]
    if nam: L.append(([ell((x+dx,.058,.026), .018,.024,.020) for dx in nam], tim, .5))
    return nhe(name, L, .7, (x,-.24,0))
@P('taydu')
def f(): return [bantay('a', -.17, [(-62,.118),(-29,.150),(-3,.162),(23,.152),(49,.132)]), bantay('b', .17, [(-6,.165)], (-.038,.010,.040))]
# ── tấm ảnh cả chuyến đi: tay là bàn tay vẫy ở góc
@P('anh')
def f():
    H = []; A = H.append; z = .012
    A((box((0,0,0), .360,.262,.012,.016), bong('#f4e8d8', '#fffdf8'))); A((box((0,.018,.010), .322,.208,.005,.006), lambda Q, n: mix('#fbe4c8', '#a4d4ee', ss(Q[:,1], -.06, .18)))); A(([ell((x,-.105,z+.004), .13,.060,.006) for x in (-.22,0,.22)], bong('#84c06c', '#b4dc84')))
    A((box((.03,-.098,z+.012), .200,.024,.006,.008), '#4a9aa8')); A((ell((-.225,-.062,z+.012), .050,.042,.008), '#4a9aa8')); A((box((-.245,-.012,z+.012), .012,.026,.006,.004), '#f0826c')); A(([ell((x,-.128,z+.018), .020,.020,.006) for x in (-.235,-.12,.0,.12,.20)], '#e8705c')); A((ell((-.225,-.062,z+.020), .028,.028,.004), KEM))
    A((extr([(-.030,0),(.030,0),(.013,.062),(-.013,.062)], .008, (.080,-.074,z+.014)), '#c4a4e4')); A((box((.080,.0,z+.014), .018,.018,.006,.006), '#f29eb6')); A((ell((.080,.036,z+.012), .032,.032,.008), '#72585c')); A((ell((.080,.030,z+.018), .023,.022,.006), '#fbdcc4'))
    for x, y, r, h in ((-.005,.030,.026,.09), (.155,.012,.022,.075), (-.095,-.008,.022,.05)):
        A((cap((x,-.074,z+.014),(x,y-.01,z+.014), .008), '#3c3644')); A((ell((x,y,z+.014), r,r,.008), '#3c3644')); A(([ell((x+s*r*.38,y+.004,z+.022), r*.24,r*.32,.003) for s in (-1,1)], '#ffffff', .4)); A(([cap((x,y-r-.012,z+.014),(x+s*.040,y-.002+r*.3,z+.014), .0055) for s in (-1,1)], '#3c3644', .4)); A((ell((x,y-r-.006,z+.020), .012,.007,.004), '#f0905c' if x > -.05 else '#4a9478', .4))
    A((extr([(-.020,0),(-.022,.024),(-.010,.012),(0,.028),(.010,.012),(.022,.024),(.020,0)], .008, (-.095,.012,z+.014)), VANG)); A(([ell((x,y,z), .040,.018,.004) for x, y in ((-.13,.165),(-.09,.172),(.10,.15))], '#ffffff', .5))
    A((cap((-.02,-.238,.012),(.02,-.238,.012), .004), '#c4b0a0', .4))
    k = nhe('khung', H, .42); b = bantay('tay', 0, [(-62,.118),(-29,.150),(-3,.162),(23,.152),(49,.132)]); q = K(V(b)); s = .42; setV(b, KB(np.stack([.262+q[:,0]*s, .118+q[:,1]*s, .030+q[:,2]*s*.5], 1))); set_pivot(b, (.262,.03,.03)); return [k, b]
# ── gương soi: khung bầu dục rỗng (nhìn từ phía trong gương), gốc ở chân
@P('guong')
def f():
    R = lambda rx, ry, r, z=0: tube([(rx*math.cos(a), .44+ry*math.sin(a), z) for a in np.linspace(0, 2*math.pi, 33)], r)
    return nhe('guong', [(R(.27,.33,.030), bong('#e0a038', '#ffe49c'), .7), (R(.243,.303,.010,.02), KEM, .5), ([ell((.27*math.cos(a),.44+.33*math.sin(a),.022), .026,.026,.018) for a in np.linspace(0,2*math.pi,13)[:-1]], bong('#e87c90', '#fcb4c0'), .5), ([cap((s*.18,.18,-.01),(s*.24,.015,.06), .022) for s in (-1,1)], bong('#d8963c', '#ffdc84'), .5), (extr([(x*.055,y*.055) for x, y in star(1,.48)], .024, (0,.80,.012)), bong('#f0b03c', '#ffe89c')), ([cap((-.170,.60,.006),(-.105,.68,.006), .0055), cap((-.185,.53,.006),(-.155,.575,.006), .0045)], '#ffffff', .3)], .40)
# ── mây, đồng hồ trôi ngược trong đường hầm thời gian
@P('maybay')
def f(): return nhe('maybay', [([ell(c, r, r*.80, r*.8) for c, r in (((0,.05,0),.22),((-.24,0,.02),.16),((.24,.0,.02),.17),((-.09,.13,-.02),.16),((.13,.12,0),.15),((.42,-.04,0),.10),((-.41,-.04,0),.10))], lambda Q, n: mix('#c0b8e4', '#ffffff', ss(n[:,1]*.7+n[:,2]*.35, -.7, .55)), .55)], .6)
@P('dhbay')
def f(): return nhe('dhbay', [(ring((0,0,0), .16,.026, axis='z', n=20), bong('#d8963c', '#ffdc84'), .4), (cyl((0,0,-.015),(0,0,.010), .155, n=26), bong('#f0e4f8', '#fffdf8')), ([box((.125*math.sin(a),.125*math.cos(a),.013), .007,.014,.003,.002,(0,0,-math.degrees(a))) for a in np.linspace(0,2*math.pi,13)[:-1]], '#8c62c8', .3), (cap((0,0,.018),(-.05,.075,.018), .008), '#e0604c', .4), (cap((0,0,.018),(.055,.02,.018), .010), '#3c80a6', .4)], .7)
@P('giay')
def f():      # tờ giấy chữ như gà bới
    g = [[(-.085,.045),(-.07,.075),(-.055,.03),(-.035,.08),(-.02,.04),(.0,.07)],[(.02,.035),(.045,.085),(.05,.03),(.075,.06),(.09,.035)],[(-.09,-.02),(-.06,.012),(-.065,-.035),(-.03,-.005),(-.02,-.04)],[(.005,-.03),(.03,.01),(.055,-.035),(.03,-.03),(.085,.0)],[(-.07,-.075),(-.02,-.06),(.03,-.085),(.08,-.062)]]
    return nhe('giay', [(box((0,0,0), .118,.105,.005,.006), bong('#f0e8dc', '#fffdf8')), ([tube([(x,y,.008) for x, y in q], .0055) for q in g], '#3c80a6', .3), ([ell((.092+dx,-.088+dy,.007), .012,.009,.004) for dx, dy in ((0,0),(-.017,.007))], '#f0826c', .3)], .6)
P.run()
