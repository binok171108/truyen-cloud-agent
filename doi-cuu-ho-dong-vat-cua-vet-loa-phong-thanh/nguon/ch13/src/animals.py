import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
from PIL import Image, ImageDraw, ImageFont
A = Beasts('/home/user/book/ch13')
# Koala ngồi trong chạc cây, mặt hướng +x, tay ôm thân cây đứng ở x = .146. Lông xám, ngực trắng, tai xù, mũi hình thìa.
XA, XA2, SANG, TR, DEN = '#a09ca4', '#84808e', '#d6d1d2', '#fffbf4', '#2b2530'
un = lambda v: np.array(v, float)/np.linalg.norm(v)
EY, ER = np.array([.0895, .2555, .0355]), .0138; EF = un((.90, .10, .42))
def mat(s):   # tâm mắt, hướng nhìn, phải, lên
    c = EY*[1, 1, s]; f = EF*[1, 1, s]; u = un(np.cross([0, 1, 0], f)); return c, f, u, np.cross(f, u)
J = dict(root=(None, (0, 0, 0)), than=('root', (0, .03, 0)), dau=('than', (.010, .190, 0)), ham=('dau', (.070, .212, 0)))
for q, s in (('A', 1), ('B', -1)):
    c, f, u, v = mat(s)
    J['tai'+q] = ('dau', (.026, .283, s*.050)); J['mi'+q] = ('dau', tuple(c+v*ER*.95-f*.003)); J['tay'+q] = ('than', (.016, .152, s*.050)); J['khuyu'+q] = ('tay'+q, (.060, .104, s*.070)); J['dui'+q] = ('than', (-.010, .046, s*.046)); J['cang'+q] = ('dui'+q, (.062, .056, s*.072))
def soi(P, o, f=17, g=70, seed=1):   # sợi lông tỏa ra từ điểm o (nhìn dọc trục x)
    d = P-np.array(o); r = np.sqrt((d**2).sum(1))+1e-6; e = d/r[:, None]; return nz3(np.c_[e*f, r*g], 1, seed)*.6+nz3(np.c_[e*f*2.3, r*g*1.5], 1, seed+3)*.4 if 0 else nz3(e*f+(r*g*.10)[:, None], 1, seed)*.55+nz3(e*f*2.0+(r*g*.16)[:, None], 1, seed+3)*.45
def doc(P, sc=(60, 16, 60), seed=2): return nz3(P*np.array(sc, float)*2.4, 1, seed, 2)   # sợi lông rủ xuống
def long_(P, n, h): return shade(mix(mix(XA, SANG, ss(h, -.15, .75)*.75), XA2, ss(-h, .15, .8)*.55), n, '#6a5f7c', .26)
def chum(b, d, L, r, cong=(0, 0, 0)): b, d, c = np.array(b, float), un(d), np.array(cong, float); return [cap(tuple(b), tuple(b+d*L*.55+c*.3), r, r*.72), cap(tuple(b+d*L*.55+c*.3), tuple(b+d*L+c), r*.74, r*.30)]
@A('koala', J, tall=.36, reach=.17, elev=6, azim=62, q=64)
def f(F):
    r = random.Random(13)
    # ── thân: quả lê bông, ngực trắng, mông lốm đốm
    def than(P, n):
        c = long_(P, n, doc(P)); w = ss(P[:, 0]-.030+.006*doc(P, seed=5), -.002, .014)*ss(P[:, 1], .030, .060)*(1-ss(np.abs(P[:, 2]), .034, .050)); c = over(c, mix(TR, '#e4dce4', ss(doc(P, seed=7), 0, 1)*.6), w); return over(c, '#f4eee8', ss(nz3(P, 70, 9), .22, .5)*ss(-P[:, 0], .012, .04)*ss(-P[:, 1], -.085, -.05)*.75)
    lung = [t for k in range(26) for a, y in ((r.uniform(1.9, 4.4), r.uniform(.025, .155)),) for R in (.058 if y < .12 else .050,) for t in chum((-.012+math.cos(a)*R*.86, y, math.sin(a)*R), (math.cos(a)*.55, -.95, math.sin(a)*.55), .026, .011)]
    F.part('than', field([ell((-.008, .098, 0), .058, .080, .063), ell((-.026, .046, 0), .060, .047, .068), ell((.004, .158, 0), .046, .040, .058)]+[(lung, .008)], k=.03), than, 'than', tris=1500, voxel=.0024, density=.72)
    F.part('nguc', field([t for y, z in ((.150, 0), (.146, .020), (.146, -.020), (.128, .010), (.128, -.011), (.108, 0), (.112, .024), (.112, -.024)) for t in chum((.040, y, z), (.42, -.9, z*4), .032, .011)], k=.006), lambda P, n: mix(TR, '#d8d0dc', ss(doc(P, seed=4), 0, 1)*.5+ss(-n[:, 1], .2, 1)*.4), 'than', tris=420, voxel=.0022, density=.8, cull=False)
    # ── đầu: tròn, má xù, mõm trắng
    def dau(P, n):
        x, y, z = P.T; h = soi(P, (.094, .238, 0)); c = long_(P, n, h); az = np.abs(z)
        c = over(c, '#d9d4da', ss(-np.hypot((az-.034)/.030, (y-.262)/.026), -1.05, -.55)*(x > .05)*.55)     # quầng sáng quanh mắt
        w = ss(-(y-.226+.10*(az-.02)-.003*h), .000, .010)*ss(x, .045, .070); c = over(c, mix(TR, '#e6dde4', ss(h, .1, .9)*.6), w*.96)
        c = over(c, '#f6b6a8', ss(-np.hypot((az-.052)/.016, (y-.226)/.012), -1, -.2)*(x > .04)*.55)          # má hồng
        c = over(c, '#8c6a78', soft(seg2(az, y, [(0, .2085), (.006, .2050), (.014, .2055), (.0225, .2105)], .0011, .0006), .0006)*(x > .085)); c = over(c, '#8c6a78', soft(seg2(az, y, [(0, .216), (0, .2085)], .0010), .0006)*(x > .085)); return c
    ma = [t for s in (1, -1) for a in np.linspace(-1.95, .30, 9) for t in chum((.030, .240+math.sin(a)*.045, s*math.cos(a)*.052) if abs(a) < 1.5 else (.034, .197, s*(.030-.05*(-a-1.5))), (.10, math.sin(a)-.25, s*max(.15, math.cos(a))), .040 if a < -.2 else .030, .0125)]
    dinh = [t for z in (-.022, -.008, .008, .022) for t in chum((.045, .298, z), (.25, .9, z*18), .022, .0085, (.004, 0, 0))]
    F.part('dau', field([ell((.042, .249, 0), .059, .062, .072), ell((.052, .226, .036), .042, .034, .040), ell((.052, .226, -.036), .042, .034, .040), ell((.090, .2185, 0), .023, .0195, .031)]+[(ma, .009), (dinh, .008)], k=.016), dau, 'dau', tris=1950, voxel=.0019, density=1.6)
    F.part('ham', field([ell((.086, .2015, 0), .020, .0105, .021)]+[], k=.006), lambda P, n: mix(mix(TR, '#ded4de', ss(-n[:, 1], 0, 1)*.5), '#c86a78', ss(n[:, 1], .55, .9)*ss(P[:, 0], .07, .085)), 'ham', tris=360, voxel=.0017, density=1.2, cull=False)
    # ── mũi hình thìa: bóng, đen, dưới rộng trên thon
    def mui(P, n): x, y, z = P.T; c = mix(DEN, '#4a4254', ss(n[:, 1]*.6+n[:, 0]*.5, .3, 1)); c = over(c, '#8f88a4', soft(e2(z, y, .0040, .2515, .0042, .0085, -8), .0022)*.85); c = over(c, '#f4f0fa', soft(e2(z, y, .0045, .2550, .0017, .0032, -10), .0009)*.8); return over(c, '#120e16', soft(e2(np.abs(z), y, .0088, .2215, .0042, .0026, 28), .0010))
    F.part('mui', field([ell((.1035, .2430, 0), .0145, .0250, .0138, (0, 0, 9)), ell((.1080, .2265, 0), .0135, .0145, .0178)], k=.012), mui, 'dau', tris=460, voxel=.0013, density=2.0, cull=False)
    # ── mắt nâu tròn long lanh + mí (mí khép là tư thế ngủ; size .001 là mở)
    for q, s in (('A', 1), ('B', -1)):
        c, fv, u, v = mat(s); L = lambda P, c=c, u=u, v=v: (((P-c) @ u)/ER, ((P-c) @ v)/ER)
        F.part('vien', field([ell(tuple(c-fv*ER*.34), ER*1.15, ER*1.12, ER*1.15)]), '#5a4e5c', 'dau', tris=240, voxel=.0015, cull=False, occl=False)
        def con(P, n, L=L):
            a, b = L(P); d = np.hypot(a-.02, b+.02); k = np.tile(hexrgb('#1c141c'), (len(P), 1)); k = over(k, '#8a5630', ss(-d, -.90, -.80)); k = over(k, '#d89850', ss(-d, -.88, -.70)*ss(-b, -.15, .8)*.85); k = over(k, '#120c12', ss(-np.hypot(a/.62, (b+.0)/.76), -1.06, -.94)); k = over(k, '#ffffff', ss(-np.hypot(a+.30, b-.38), -.29, -.22)); return over(k, '#ffffff', ss(-np.hypot(a-.34, b+.40), -.14, -.08)*.9)
        F.part('con', field([ell(tuple(c), ER)]), con, 'dau', tris=360, voxel=.0012, density=2.6, cull=False, occl=False)
        def mi(P, n, L=L): a, b = L(P); k = mix('#b4aeb4', '#cdc7ca', ss(b, -.4, .8)); return over(k, '#3a2f3e', soft(seg2(a, b, [(-.98, .02), (-.55, -.30), (0, -.42), (.55, -.30), (.98, .02)], .085, .06), .05))
        F.part('mi', field([ell(tuple(c+fv*.0002), ER*1.09)]), mi, 'mi'+q, tris=300, voxel=.0014, density=2.0, cull=False, occl=False)
    # ── tai: hai cục bông lớn, viền xù, lòng trắng dài
    for q, s in (('A', 1), ('B', -1)):
        e = np.array([.024, .301, s*.076]); fr = un((.80, .05, s*.35)); a0 = un(np.cross([0, 1, 0], fr))*s; b0 = np.array([0, 1., 0]); at = lambda a, R: e+(a0*math.cos(a)+b0*math.sin(a))*R
        vien = [t for a in np.linspace(-1.55, 2.75, 17) for t in chum(at(a, .029), a0*math.cos(a)+b0*(math.sin(a)-.10)+np.array([r.uniform(-.25, .15), 0, 0]), r.uniform(.019, .026), .0108)]
        def tai(P, n, e=e): h = soi(P, tuple(e), 9, 40, 6); c = long_(P, n, h); return over(c, '#e9e3ea', ss(np.linalg.norm(P-e, axis=1)+.004*h, .040, .052)*.85)
        F.part('tai', field([ell(tuple(e), .0180, .034, .034), ell((.026, .284, s*.056), .018, .020, .018)]+[(vien, .007)], k=.012), tai, 'tai'+q, tris=760, voxel=.0020, density=1.15)
        trong = [t for a, R in [(a, .004) for a in np.linspace(-2.6, 2.6, 8)]+[(a, .015) for a in np.linspace(-1.5, 2.5, 9)] for t in chum(at(a, R)+fr*.0125, a0*(math.cos(a)*.8+.25)+b0*(math.sin(a)*.7-.35)+fr*.30, r.uniform(.018, .024), .0082)]
        F.part('longtai', field([ell(tuple(e+fr*.010), .010, .020, .020)]+[(trong, .006)], k=.008), lambda P, n, e=e: mix(mix(TR, '#e8dfe8', ss(soi(P, tuple(e), 9, 40, 8), 0, .8)*.7), '#f2b8b4', ss(-np.linalg.norm(P-e-fr*.018, axis=1), -.017, -.004)*.55), 'tai'+q, tris=460, voxel=.0019, density=1.05, cull=False)
    # ── tay: hai ngón cái, ba ngón; chân ngắn mập
    def vuot(o, d, L=.0125, r0=.0032): o, d = np.array(o, float), un(d); m = o+d*L*.6; return [cap(tuple(o), tuple(m), r0, r0*.8), cap(tuple(m), tuple(m+un(d+np.array([0, -.6, 0]))*L*.5), r0*.8, .0006)]
    for q, s in (('A', 1), ('B', -1)):
        S, E, H = (.016, .152, s*.050), (.060, .104, s*.070), (.118, .122, s*.047); c = lambda P, n: long_(P, n, doc(P, (40, 24, 60), 3))
        ct = lambda P, n: over(long_(P, n, doc(P, (24, 60, 60), 3)), '#efe9ee', ss(-n[:, 2]*s, .2, .8)*.7)
        F.part('bap', field([cap(S, E, .029, .0235), ell(S, .031, .030, .026)]+[(chum((.036+.010*k, .118-.010*k, s*.076), (-.15, -1, s*.35), .026, .010), .007) for k in (-1, 0, 1)], k=.014), c, 'tay'+q, tris=400, voxel=.0022, density=.85)
        F.part('cang', field([cap(E, H, .0225, .0155)]+[(chum((.070+.016*k, .096+.004*k, s*.070), (.1, -1, s*.2), .024, .009), .007) for k in (-.5, .5, 1.4)], k=.012), ct, 'khuyu'+q, tris=360, voxel=.0021, density=.85)
        ng = [((.134, .137, s*.050), (.158, .143, s*.040)), ((.137, .128, s*.051), (.162, .131, s*.041)), ((.135, .119, s*.050), (.159, .118, s*.040)), ((.126, .110, s*.047), (.146, .102, s*.037)), ((.122, .134, s*.044), (.136, .152, s*.033))]
        F.part('ban', field([ell((.124, .124, s*.048), .0170, .0165, .0120)]+[cap(a, b, .0070, .0056) for a, b in ng], k=.005), lambda P, n: mix(XA2, '#a9a3b2', ss(n[:, 1]+n[:, 2]*s*.5, -.5, .9)), 'khuyu'+q, tris=340, voxel=.0015, density=1.0, cull=False)
        F.part('vuot', field([vuot(b, np.array(b)-np.array(a)+np.array([0, 0, -s*.006])) for a, b in ng]), '#2c2430', 'khuyu'+q, tris=130, voxel=.0009, density=.8, cull=False, occl=False)
        D, G, C = (-.010, .046, s*.046), (.062, .056, s*.072), (.106, .026, s*.053)
        F.part('dui', field([cap(D, G, .038, .027)]+[(chum((.020+.02*k, .040, s*.090), (-.1, -1, s*.2), .024, .011), .008) for k in (0, 1, 2)], k=.014), c, 'dui'+q, tris=420, voxel=.0023, density=.8)
        F.part('ong', field([cap(G, C, .0245, .0165)], k=.01), ct, 'cang'+q, tris=300, voxel=.0022, density=.8)
        nc = [((.120, .036, s*.056), (.142, .042, s*.045)), ((.122, .026, s*.057), (.146, .028, s*.046)), ((.120, .016, s*.056), (.142, .014, s*.045)), ((.112, .038, s*.046), (.124, .056, s*.036))]
        F.part('banchan', field([ell((.110, .026, s*.053), .0190, .0170, .0135)]+[cap(a, b, .0076, .0062) for a, b in nc], k=.006), lambda P, n: mix(XA2, '#a9a3b2', ss(n[:, 1]+n[:, 2]*s*.5, -.5, .9)), 'cang'+q, tris=330, voxel=.0016, density=.9, cull=False)
        F.part('vuotchan', field([vuot(b, np.array(b)-np.array(a)+np.array([0, 0, -s*.006])) for a, b in nc[:3]]), '#2c2430', 'cang'+q, tris=130, voxel=.0009, density=.7, cull=False, occl=False)
    F.part('duoi', field([ell((-.082, .034, 0), .014, .012, .014)]), long_ and (lambda P, n: long_(P, n, doc(P))), 'than', tris=80, voxel=.002)

# ───────── bảng vẽ phẳng: lấy màu từ một bức vẽ PIL (mặt trước +z)
FT = '/home/user/book/tools/blender/fonts/'; FN = [f for f in sorted(os.listdir(FT)) if f.lower().endswith(('.ttf', '.otf'))]; FN = FT+([f for f in FN if 'old' in f]+FN)[0]
class Ve:
    def __init__(self, x0, x1, y0, y1, bg, k=7000): self.b = (x0, x1, y0, y1); self.k = k; self.im = Image.new('RGB', (int((x1-x0)*k), int((y1-y0)*k)), bg); self.d = ImageDraw.Draw(self.im)
    def p(self, x, y): return ((x-self.b[0])*self.k, (self.b[3]-y)*self.k)
    def oval(self, x, y, rx, ry, col): a, b = self.p(x-rx, y+ry), self.p(x+rx, y-ry); self.d.ellipse([*a, *b], fill=col)
    def rect(self, x0, y0, x1, y1, col, r=.003): self.d.rounded_rectangle([*self.p(x0, y1), *self.p(x1, y0)], r*self.k, fill=col)
    def poly(self, pts, col): self.d.polygon([self.p(*q) for q in pts], fill=col)
    def line(self, pts, col, w): self.d.line([self.p(*q) for q in pts], fill=col, width=int(w*self.k), joint='curve'); [self.oval(*q, w/2, w/2, col) for q in pts]
    def text(self, t, x, y, h, col): self.d.text(self.p(x, y), t, font=ImageFont.truetype(FN, int(h*self.k)), fill=col, anchor='mm')
    def trang(self, x, y, r, col, nen): self.oval(x, y, r, r, col); self.oval(x+r*.45, y+r*.25, r*.82, r*.82, nen)
    def matnua(self, x, y, r, col): self.d.pieslice([*self.p(x-r, y+r), *self.p(x+r, y-r)], 0, 180, fill='#ffffff'); self.d.pieslice([*self.p(x-r*.5, y+r*.5), *self.p(x+r*.5, y-r*.5)], 0, 180, fill=col); self.line([(x-r*1.1, y), (x+r*1.1, y)], col, r*.22)
    def la(self, x, y, r, col, gan='#e4ffd0'): q = [(x+r*1.15*math.cos(t)*1.0, y+r*.52*math.sin(t)*(1-.35*math.cos(t))) for t in np.linspace(0, 6.283, 30)]; a = math.radians(38); q = [(x+(u-x)*math.cos(a)-(v-y)*math.sin(a), y+(u-x)*math.sin(a)+(v-y)*math.cos(a)) for u, v in q]; self.poly(q, col); self.line([(x-r*.95, y-r*.74), (x+r*.6, y+r*.47)], gan, r*.12)
    def col(self, lo, zmin=.4):
        a = np.asarray(self.im, float)/255; H, W = a.shape[:2]
        def f(P, n): i = np.clip(((P[:, 0]-self.b[0])*self.k).astype(int), 0, W-1); j = np.clip(((self.b[3]-P[:, 1])*self.k).astype(int), 0, H-1); k = (n[:, 2] > zmin)[:, None]; return np.where(k, a[j, i], np.tile(hexrgb(lo), (len(P), 1)))
        return f
TIM, LAM, LUC, VA = '#7a58c4', '#48a8dc', '#58b04c', '#ffc040'
def go(P, n): return mix(mix('#c48a56', '#9a6844', ss(nz3(P*np.array([8, 60, 60]), 1, 3), 0, .8)*.6), '#e8b880', ss(n[:, 1], .3, 1)*.6)
# ───────── đồng hồ 24 giờ: 0 giờ trên đỉnh, 12 giờ trưa dưới đáy; bên dưới là bảng ba thanh dài đúng theo số giờ
CY, R0, R1 = .285, .054, .097
CUNG = [('an1', 0, 1.2), ('ngu1', 1.2, 4.6), ('an2', 4.6, 6.1), ('nghi1', 6.1, 7.5), ('ngu2', 7.5, 12.9), ('nghi2', 12.9, 13.9), ('ngu3', 13.9, 17), ('nghi3', 17, 18), ('an3', 18, 20), ('nghi4', 20, 21.4), ('ngu4', 21.4, 24)]
GIO = dict(ngu=14.5, nghi=4.8, an=4.7); COL = dict(ngu=TIM, nghi=LAM, an=LUC); HB = dict(ngu=.109, nghi=.0795, an=.050); BX, BU = -.063, .0125
JD = dict(root=(None, (0, 0, 0)), kim=('root', (0, CY, .020)), moc=('root', (0, CY-.076, .018)), leo=('root', (0, CY, .016)))
for k, _, _ in CUNG: JD[k] = ('root', (0, CY, .014))
for k in HB: JD['t_'+k] = ('root', (BX, HB[k], .012))
def cung(a0, a1, r0=R0, r1=R1, z0=.0115, z1=.0165):   # dải cong từ giờ a0 tới giờ a1
    m, h = math.radians(90-(a0+a1)*7.5), math.radians((a1-a0)*7.5)
    def f(P): x, y = P[:, 0], P[:, 1]-CY; r = np.hypot(x, y); t = np.abs((np.arctan2(y, x)-m+math.pi) % (2*math.pi)-math.pi); return np.maximum(np.maximum(np.maximum(r0-r, r-r1), (t-h)*np.maximum(r, .02)+.0007), np.maximum(z0-P[:, 2], P[:, 2]-z1))
    return sdf(f)
def hop(x0, x1, y0, y1, z0, z1, r=.003): return box(((x0+x1)/2, (y0+y1)/2, (z0+z1)/2), (x1-x0)/2, (y1-y0)/2, (z1-z0)/2, r)
@A('dongho', JD, tall=.43, reach=.16, elev=4, azim=0, q=84)
def f(F):
    v = Ve(-.15, .15, .02, .43, '#fff8e6')
    for i in range(240): a, b = math.radians(90-i*1.5), math.radians(90-(i+1.3)*1.5); t = .5-.5*math.cos(math.radians(i*1.5)); c = tuple(int(255*q) for q in mix('#3f4f9c', '#ffd884', np.array([ss(t, .15, .85)]))[0]); v.poly([(0, CY)]+[(.128*math.cos(q), CY+.128*math.sin(q)) for q in (a, b)], c)   # vành: đêm trên, ngày dưới
    v.oval(0, CY, .1015, .1015, '#fffaf0'); v.oval(0, CY, R1, R1, '#efe4d0'); v.oval(0, CY, R0, R0, '#fffaf0')
    for h in range(24): a = math.radians(90-h*15); w = .0016 if h % 6 else .0030; v.line([((R0)*math.cos(a), CY+R0*math.sin(a)), (R1*math.cos(a), CY+R1*math.sin(a))], '#cdbda4', w)
    for t, h, c in (('0', 0, '#fff4c8'), ('6', 6, '#5a4668'), ('12', 12, '#7a4a30'), ('18', 18, '#5a4668')): a = math.radians(90-h*15); v.text(t, .1135*math.cos(a), CY+.1135*math.sin(a)+.001, .021, c)
    v.trang(.034, CY+.108, .0085, '#fff0b8', '#46559e'); [v.oval(x, CY+y, .0014, .0014, '#fff0b8') for x, y in ((-.030, .108), (-.042, .101), (-.052, .100), (.050, .099), (-.022, .1135))]
    v.oval(-.034, CY-.107, .0068, .0068, '#ff9a3c'); [v.line([(-.034+math.cos(a)*.0092, CY-.107+math.sin(a)*.0092), (-.034+math.cos(a)*.0118, CY-.107+math.sin(a)*.0118)], '#ff9a3c', .0016) for a in np.linspace(0, 6.283, 9)[:-1]]
    v.rect(-.14, .030, .14, .134, '#fff8e6')
    for k, t in (('ngu', 'ngủ'), ('nghi', 'nghỉ'), ('an', 'ăn')):
        y = HB[k]; v.text(t, -.0885, y, .0205, COL[k]); v.rect(BX, y-.0105, BX+15*BU+.002, y+.0105, '#ecdfc8'); [v.line([(BX+g*BU, y-.0095), (BX+g*BU, y+.0095)], '#d6c6ac', .0011 if g % 5 else .0022) for g in range(1, 15)]
        x = -.128; v.trang(x, y, .0085, TIM, '#fff8e6') if k == 'ngu' else v.matnua(x, y-.003, .0095, '#2f7fb0') if k == 'nghi' else v.la(x, y, .0095, LUC)
    c = v.col('#e8b45c')
    F.part('mat', field([cyl((0, CY, -.008), (0, CY, .011), .1285)]), c, 'root', tris=900, voxel=.0030, density=2.2, ao=0, cull=False)
    F.part('vanh', field([ring((0, CY, .008), .131, .0075, 'z', 40)]), lambda P, n: mix('#b4743c', '#f4c878', ss(n[:, 1]+n[:, 2]*.5, -.6, 1)), 'root', tris=900, voxel=.0028, density=.7, cull=False)
    F.part('bang', field([hop(-.142, .142, .028, .136, -.008, .010, .006)]), c, 'root', tris=300, voxel=.0030, density=2.2, ao=0, cull=False)
    F.part('khung', field([cap((-.143, .028, .002), (.143, .028, .002), .0065), cap((-.143, .136, .002), (.143, .136, .002), .0065), cap((-.143, .0, .002), (-.143, .139, .002), .0085), cap((.143, .0, .002), (.143, .139, .002), .0085), cap((-.060, .13, -.010), (-.050, .20, -.010), .010), cap((.060, .13, -.010), (.050, .20, -.010), .010), ell((-.143, .004, .002), .014, .008, .020), ell((.143, .004, .002), .014, .008, .020)], k=.004), go, 'root', tris=900, voxel=.0028, density=.6)
    for k, a, b in CUNG: q = k[:-1]; F.part(k, field([cung(a, b)]), (lambda C: lambda P, n: mix(mix_(C, '#2c2450', .28), C, ss(n[:, 2], .2, .8)))(COL[q]), k, tris=int(130+50*(b-a)), voxel=.0021, density=.5, cull=False, occl=False)
    F.part('leo', field([cung(17.9, 18.1, R0-.002, R1+.003, .0115, .0180)]), '#ff8a2c', 'leo', tris=60, voxel=.0012, density=.4, cull=False, occl=False)
    F.part('kim', field([cap((0, CY-.022, .0215), (0, CY+.060, .0215), .0032, .0026), ell((0, CY+.072, .0215), .0088, .0200, .0026), cyl((0, CY, .0165), (0, CY, .026), .0115)], k=.003), lambda P, n: mix('#c83c34', '#ff7a5c', ss(n[:, 2]+n[:, 1]*.5, 0, 1)), 'kim', tris=420, voxel=.0014, density=.7, cull=False, occl=False)
    m = np.array([.004, CY-.076, .0205])   # ghim đầu Vẹt ở đúng giữa trưa
    def dv(P, n): x, y = (P[:, 0]-m[0])/.0125, (P[:, 1]-m[1])/.0125; k = np.tile(hexrgb('#e8443c'), (len(P), 1)); k = over(k, '#ffffff', ss(-np.hypot((np.abs(x)-.42)/.40, (y-.05)/.46), -1.05, -.92)); k = over(k, '#20161c', ss(-np.hypot((np.abs(x)-.36)/.17, (y-.05)/.2), -1.1, -.9)); k = over(k, '#4a4650', ss(-np.hypot(x/.26, (y+.38)/.36), -1.05, -.9)); return over(k, '#3c80a6', ss(y, .60, .68))
    F.part('moc', field([ell(tuple(m), .0140, .0140, .0055), ell(tuple(m+[0, .0125, .0005]), .0090, .0050, .0050)], k=.003), dv, 'moc', tris=260, voxel=.0014, density=1.8, cull=False, occl=False)
    for k in HB: F.part('t_'+k, field([hop(BX, BX+GIO[k]*BU, HB[k]-.0098, HB[k]+.0098, .0110, .0185, .003)]), (lambda C: lambda P, n: mix(C, '#ffffff', ss(n[:, 1]+n[:, 2]*.3, .7, 1.1)*.35))(COL[k]), 't_'+k, tris=120, voxel=.0024, density=.35, cull=False, occl=False)
def mix_(a, b, t): return mix(a, b, np.array([t]))[0]
# ───────── cửa sổ trên bụng koala khổng lồ (cùng không gian với koala, nhìn từ +x): u = -z sang phải màn hình
BY, BA, BB, X0 = .094, .0475, .0645, .060
g3 = lambda u, w, x=X0: (x, BY+w, -u)
RN = [(.012, .023), (-.001, .019), (-.004, .030), (-.006, .042), (-.0135, .046), (-.0145, .032), (-.0145, .019), (-.0215, .017), (-.0235, .028), (-.0265, .036), (-.0325, .028), (-.0325, .014), (-.029, .004), (-.0235, -.003)]
XO = [((.0285-.0215*t**.9)*math.cos(math.radians(142-470*t)), -.022+(.0285-.0215*t**.9)*math.sin(math.radians(142-470*t))) for t in np.linspace(0, 1, 40)]
RR = [.0092-.0030*t for t in np.linspace(0, 1, 40)]
RG = [(-.0235, -.003), (-.036, -.004), (-.0405, -.018), (-.0375, -.033), (-.029, -.046), (-.019, -.0575)]
JB = dict(root=(None, (0, 0, 0)), oval=('root', (.03, BY, 0)), xo=('oval', g3(0, -.022)))
VKP = [(3, 9, 22), (13, 27, 34), (6, 17, 30)]
for i in range(3): p = XO[VKP[i][1]]; JB[f'vk{i+1}'] = ('oval', g3(*p))
@A('bung', JB, tall=.20, reach=.09, elev=2, azim=90, q=80)
def f(F):
    E_ = lambda P, m=0: e2(-P[:, 2], P[:, 1]-BY, 0, 0, BA+m, BB+m)
    F.part('hom', field([ell((.018, BY, 0), .046, BB*1.02, BA*1.02)], clip=lambda P: P[:, 0]-.0535), lambda P, n: mix('#2f5f7c', '#4c93a8', ss(P[:, 1]-BY, -.05, .06)), 'oval', tris=500, voxel=.0024, density=.9, cull=False)
    vv = [(BA*math.cos(a), BB*math.sin(a)) for a in np.linspace(0, 2*math.pi, 37)]
    F.part('vien', field([cap(g3(*p, .0555), g3(*q, .0555), .0056) for p, q in zip(vv[:-1], vv[1:])], k=.003), lambda P, n: mix(mix('#b8743c', '#f6cc7c', ss(n[:, 1]*.6+n[:, 0]*.6, -.4, .9)), '#8a5430', ss(np.sin(np.arctan2(P[:, 1]-BY, P[:, 2])*18), .93, .99)*.5), 'oval', tris=900, voxel=.0021, density=.9, cull=False)
    F.part('daday', field([cap(g3(.001, .058), g3(.007, .047), .0042, .0052), cap(g3(.012, .043), g3(.024, .031), .0092, .0120), cap(g3(.024, .031), g3(.012, .023), .0080, .0042)], k=.008), lambda P, n: mix('#e0648c', '#ffb4c4', ss(n[:, 1]*.5+n[:, 0]*.7, -.2, 1)), 'oval', tris=560, voxel=.0017, density=1.0, cull=False)
    q = curve([g3(*p) for p in RN], 4); F.part('ruotnon', field([cap(a, b, .0036) for a, b in zip(q[:-1], q[1:])], k=.001), lambda P, n: mix('#e88c3c', '#ffd890', ss(n[:, 1]*.5+n[:, 0]*.7, -.1, 1)), 'oval', tris=1000, voxel=.0014, density=.9, cull=False)
    q = curve([g3(*p, X0-.0035) for p in RG], 4); F.part('ruotgia', field([cap(a, b, .0038) for a, b in zip(q[:-1], q[1:])], k=.001), lambda P, n: mix('#b0709c', '#f0c0dc', ss(n[:, 1]*.5+n[:, 0]*.7, -.1, 1)), 'oval', tris=460, voxel=.0015, density=.9, cull=False)
    q = [g3(*p) for p in XO]; F.part('tuiruot', field([cap(a, b, r, r2) for a, b, r, r2 in zip(q[:-1], q[1:], RR[:-1], RR[1:])], k=.0005), lambda P, n: mix(mix('#d86a5c', '#ffb09c', ss(n[:, 1]*.5+n[:, 0]*.7, -.1, 1)), '#fff0dc', ss(n[:, 0], .93, .99)*.45), 'oval', tris=1500, voxel=.0016, density=1.2, cull=False)
    r = random.Random(4)
    def con(i, col):   # vi khuẩn tí hon: hạt thuốc tròn có hai mắt
        for j, k in enumerate(VKP[i]):
            c = np.array(g3(*XO[k], X0+RR[k]+.0012)); a = r.uniform(0, 3.1); d = np.array([0, math.cos(a), math.sin(a)])*.0026
            def cc(P, n, c=c, d=d, col=col): e = un(d); f_ = np.cross([1, 0, 0], e); a_, b_ = (P-c) @ f_, (P-c) @ e; return over(mix(col, '#ffffff', ss(n[:, 1], .5, 1)*.4), '#2c2030', ss(-np.hypot(np.abs(b_)-.0014, a_-.0003), -.00095, -.0006)*(n[:, 0] > .3))
            F.part('vk', field([cap(tuple(c-d), tuple(c+d), .0027)]), cc, f'vk{i+1}', tris=150, voxel=.0008, density=1.5, cull=False, occl=False)
    con(0, '#8ce05c'); con(1, '#ffe05c'); con(2, '#7cd8f0')
    xo = []
    for k in (1, 6, 11, 16, 19, 24, 31, 36): c = np.array(g3(*XO[k], X0+RR[k]+.0008)); [xo.append(cap(tuple(c+[0, r.uniform(-.004, .004), r.uniform(-.004, .004)]), tuple(c+[.0004, r.uniform(-.006, .006), r.uniform(-.006, .006)]), .0012, .0009)) for _ in range(3)]
    F.part('xo', field(xo, k=.0006), lambda P, n: mix('#2f7a44', '#7cc05c', ss(n[:, 0], 0, 1)), 'xo', tris=620, voxel=.0009, density=.6, cull=False, occl=False)
# ───────── sổ canh koala: bốn ô giờ, mỗi ô một dấu tròn
JS = dict(root=(None, (0, 0, 0))); CX = [-.105, -.035, .035, .105]; DY = .236
for i, x in enumerate(CX): JS[f'd{i+1}'] = ('root', (x, DY, .010))
@A('sotay', JS, tall=.35, reach=.17, elev=3, azim=0, q=82)
def f(F):
    v = Ve(-.155, .155, .17, .345, '#fffaf0'); v.rect(-.150, .298, .150, .340, '#3c80a6', .006); v.text('SỔ CANH KOALA', 0, .3185, .026, '#fffaf0')
    for i, (x, t, y) in enumerate(zip(CX, ('sáng', 'trưa', 'chiều', 'chập tối'), (.276, .282, .276, .270))):
        v.oval(x, DY, .0275, .0275, '#e8dcc4'); v.oval(x, DY, .0250, .0250, '#fffaf0'); v.text(t, x, .192, .0185 if i < 3 else .0170, '#5a4668')
        v.oval(x, .279, .0070, .0070, ('#ffc84a', '#ff9a3c', '#ffb04a', '#5a64ac')[i]); i == 3 and v.oval(x+.0035, .281, .0058, .0058, '#fffaf0')
    F.part('trang', field([hop(-.152, .152, .173, .343, 0, .008, .004)]), v.col('#e0c89c'), 'root', tris=300, voxel=.0030, density=2.4, cull=False)
    F.part('khung', field([cap((-.154, .171, .002), (.154, .171, .002), .0060), cap((-.154, .345, .002), (.154, .345, .002), .0060), cap((-.154, 0, .002), (-.154, .350, .002), .0070), cap((.154, 0, .002), (.154, .350, .002), .0070), cap((-.154, .09, .002), (.154, .09, .002), .0045)], k=.003), go, 'root', tris=640, voxel=.0028, density=.6, cull=False)
    w = Ve(-.155, .155, .19, .285, '#7a58c4')
    for x, c in zip(CX, (TIM, TIM, LAM, LUC)): w.rect(x-.033, .19, x+.033, .285, c, 0)
    for x in CX[:2]: w.trang(x-.002, DY-.001, .0155, '#fff0b8', TIM)
    w.matnua(CX[2], DY-.005, .0165, '#28587c'); w.la(CX[3], DY, .0175, '#e8ffc0', '#58b04c')
    for i, x in enumerate(CX): F.part('d', field([cyl((x, DY, .0060), (x, DY, .0125), .0262)]), w.col((TIM, TIM, LAM, LUC)[i]), f'd{i+1}', tris=200, voxel=.0020, density=2.0, cull=False, occl=False)
A.run()
