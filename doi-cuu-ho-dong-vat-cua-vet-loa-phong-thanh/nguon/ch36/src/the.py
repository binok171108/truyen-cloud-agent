"""Tấm ảnh chung (atlas) và các tấm phẳng có hình: 35 Thẻ Siêu Lạ (the.glb, năm nhóm, một ảnh webp), thẻ gương số 36 (guong.glb), năm lời hứa (hua.glb), bản nháp của Vẹt (nhap.glb).
Hình con vật lấy từ ảnh chụp mô hình của chính các chương 1 đến 35 (chNN/src/_raw/props/_shots/*.png). Chạy: cd ch36/src && bpy311 the.py"""
import io, json, math, struct, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = '/home/user/book'; sys.path.insert(0, R+'/tools'); from bangtin import _p
FT = _p.F; Q = 3
def font(px): return ImageFont.truetype(FT, int(px*Q))
def txt(d, t, x, y, px, col, maxw=None, stroke=0, sc='#fffaf0'):
    f = font(px)
    while maxw and f.getlength(t) > maxw*Q: px -= .5; f = font(px)
    d.text((x*Q, y*Q), t, font=f, fill=col, anchor='mm', stroke_width=int(stroke*Q), stroke_fill=sc)
def hx(h): return np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], float)
def grad(w, h, c0, c1): t = np.linspace(0, 1, h*Q)[:, None, None]; return Image.fromarray((hx(c0)*(1-t)+hx(c1)*t).repeat(w*Q, 1).astype('uint8'))
def rr(d, x0, y0, x1, y1, r, fill, out=None, w=0): d.rounded_rectangle([x0*Q, y0*Q, x1*Q, y1*Q], r*Q, fill=fill, outline=out, width=int(w*Q))
def poly(d, p, fill): d.polygon([(x*Q, y*Q) for x, y in p], fill=fill)
def oval(d, x, y, rx, ry, fill, out=None, w=0): d.ellipse([(x-rx)*Q, (y-ry)*Q, (x+rx)*Q, (y+ry)*Q], fill=fill, outline=out, width=int(w*Q))
def line(d, p, col, w): d.line([(x*Q, y*Q) for x, y in p], fill=col, width=int(w*Q), joint='curve'); [oval(d, x, y, w/2, w/2, col) for x, y in p]
def glb(out, nodes, img, q=84, sang=True):
    """nodes: [(tên, (x,y,z) gốc, V, N, UV, I)] -> một glb, một ảnh webp; ảnh cũng là ảnh phát sáng (emissive), lúc đầu tắt"""
    b = bytearray(); views, acc = [], []
    def raw(data, target=None, stride=None):
        while len(b) % 4: b.append(0)
        v = dict(buffer=0, byteOffset=len(b), byteLength=len(data)); b.extend(data)
        if target: v['target'] = target
        if stride: v['byteStride'] = stride
        views.append(v); return len(views)-1
    def add(a, ct, ty, norm=False, target=34962, mm=False):
        c = dict(bufferView=raw(a.tobytes(), target, a.nbytes//len(a) if target == 34962 else None), componentType=ct, count=len(a), type=ty)
        if norm: c['normalized'] = True
        if mm: c['min'] = a.min(0).tolist(); c['max'] = a.max(0).tolist()
        acc.append(c); return len(acc)-1
    ms, ns = [], []
    for name, o, V, N, U, I in nodes:
        V, N, U, I = np.array(V, 'f4'), np.array(N, float), np.array(U, float), np.array(I)
        at = dict(POSITION=add(V, 5126, 'VEC3', mm=True), NORMAL=add(np.c_[np.round(N*127), np.zeros(len(N))].astype('i1'), 5120, 'VEC4', True), TEXCOORD_0=add(np.round(np.clip(U, 0, 1)*65535).astype('<u2'), 5123, 'VEC2', True))
        ms.append(dict(name=name, primitives=[dict(attributes=at, indices=add(I.astype('<u2'), 5123, 'SCALAR', target=34963), material=0)])); ns.append(dict(name=name, mesh=len(ms)-1, translation=list(map(float, o))))
    f = io.BytesIO(); img.save(f, 'WEBP', quality=q, method=6); iv = raw(f.getvalue())
    mat = dict(name='the', pbrMetallicRoughness=dict(baseColorTexture=dict(index=0), metallicFactor=0, roughnessFactor=.8))
    if sang: mat['emissiveTexture'] = dict(index=0); mat['emissiveFactor'] = [0, 0, 0]
    while len(b) % 4: b.append(0)
    ex = ['KHR_mesh_quantization', 'EXT_texture_webp']
    j = dict(asset=dict(version='2.0'), scene=0, scenes=[dict(nodes=list(range(len(ns))))], nodes=ns, meshes=ms, materials=[mat], textures=[dict(sampler=0, extensions=dict(EXT_texture_webp=dict(source=0)))], images=[dict(bufferView=iv, mimeType='image/webp')], samplers=[dict(magFilter=9729, minFilter=9987, wrapS=33071, wrapT=33071)], accessors=acc, bufferViews=views, buffers=[dict(byteLength=len(b))], extensionsUsed=ex, extensionsRequired=ex)
    js = json.dumps(j, separators=(',', ':')).encode(); js += b' '*(-len(js) % 4)
    open(out, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28+len(js)+len(b))+struct.pack('<II', len(js), 0x4E4F534A)+js+struct.pack('<II', len(b), 0x004E4942)+bytes(b)); print(out.split('/')[-1], 'ảnh', len(f.getvalue())//1024, 'KB, cả tệp', (28+len(js)+len(b))//1024, 'KB')
class Tam:   # gom nhiều tấm dày, bo góc vào một node
    def __init__(s): s.V, s.N, s.U, s.I = [], [], [], []
    def tam(s, x, y, z, w, h, uv, edge, d=.018, r=.03, back=None):   # uv = (u0, v0, u1, v1) theo ảnh, v từ trên xuống
        P = []
        for cx, cy, a0 in ((w/2-r, h/2-r, 0), (-w/2+r, h/2-r, 90), (-w/2+r, -h/2+r, 180), (w/2-r, -h/2+r, 270)): P += [(cx+r*math.cos(math.radians(a0+k*30)), cy+r*math.sin(math.radians(a0+k*30))) for k in range(4)]
        n = len(P)
        for sg, q in ((1, uv), (-1, back or None)):
            i0 = len(s.V)
            for a, b in P: s.V.append((x+a, y+b, z+sg*d/2)); s.N.append((0, 0, sg)); t = (a/w+.5) if sg > 0 else (.5-a/w); s.U.append((q[0]+(q[2]-q[0])*t, q[1]+(q[3]-q[1])*(.5-b/h)) if q else edge)
            s.I += [v for k in range(1, n-1) for v in ((i0, i0+k, i0+k+1) if sg > 0 else (i0, i0+k+1, i0+k))]
        for k in range(n):
            a, b = P[k], P[(k+1) % n]; e = np.array([b[1]-a[1], a[0]-b[0], 0]); e = e/np.linalg.norm(e); i0 = len(s.V)
            for p, zz in ((a, d/2), (b, d/2), (b, -d/2), (a, -d/2)): s.V.append((x+p[0], y+p[1], z+zz)); s.N.append(tuple(e)); s.U.append(edge)
            s.I += [i0, i0+3, i0+2, i0, i0+2, i0+1]
    def day(s, p, q, r, edge, z=0):   # dây treo dẹt
        p, q = np.array(p, float), np.array(q, float); e = q-p; e = np.array([-e[1], e[0]])/np.linalg.norm(e)*r; i0 = len(s.V)
        for a in (p-e, q-e, q+e, p+e): s.V.append((a[0], a[1], z)); s.N.append((0, 0, 1)); s.U.append(edge)
        s.I += [i0, i0+1, i0+2, i0, i0+2, i0+3]
    def node(s, name, o=(0, 0, 0)): return (name, o, s.V, s.N, s.U, s.I)
# ── 35 thẻ
BIEN, RUNG, CO, BANG, DEM, HOA = ('#bfe9f4', '#5fb6da'), ('#e4f6cf', '#8fcf9a'), ('#fdf0c4', '#f2cf86'), ('#cfe4f8', '#7fb0dc'), ('#8fa4dc', '#4c62ac'), ('#ffe9ee', '#f6b8c4')
TH = [('chimruoi', 'Chim ruồi', HOA), ('tacke', 'Tắc kè hoa', CO), ('bachtuoc', 'Bạch tuộc', BIEN), ('ong', 'Ong mật', RUNG), ('tomtit', 'Tôm tít', BIEN), ('caheo', 'Cá heo', ('#e2f6fa', '#8ad0e6')), ('cachuon', 'Cá chuồn', ('#fdf3da', '#bfe4ee')), ('canoc', 'Cá nóc', BIEN), ('saoxanh', 'Sao biển', ('#fdf0d4', '#f4d59c')), ('baogepa', 'Báo gê-pa', RUNG),
 ('cavoi', 'Cá voi xanh', ('#7fb4e4', '#3a6cb4')), ('huou', 'Hươu cao cổ', ('#cfeef8', '#a4d89c')), ('koala', 'Koala', RUNG), ('gau', 'Gấu Bắc Cực', BANG), ('ngongdung', 'Ngỗng trời', ('#d4f0fa', '#9ccfea')), ('cu', 'Chim cú', DEM), ('luoi', 'Lười ba ngón', ('#d4f4ea', '#7cc8b4')), ('cahe', 'Cá hề', BIEN), ('kang', 'Kangaroo', ('#fde6c4', '#f0a878')), ('mv', 'Thú mỏ vịt', ('#d4f0ec', '#86ccc8')),
 ('cbo', 'Cá ngựa', BIEN), ('raica', 'Rái cá biển', ('#c4ecf4', '#6cc0d8')), ('chuon', 'Chuồn chuồn', RUNG), ('axo', 'Axolotl', ('#cdeef0', '#78c4cc')), ('boica', 'Bói cá', ('#fdf3d4', '#f4d898')), ('moitho', 'Mối', ('#f4c49c', '#c47c5c')), ('haiau', 'Hải âu lớn', ('#8cc4ec', '#4a8cc8')), ('canhsan', 'San hô', ('#aee4f0', '#4aa4cc')), ('ech', 'Ếch gỗ', BANG), ('gaunuoc', 'Gấu nước', ('#a8d8a0', '#5c9c74')),
 ('honghac', 'Hồng hạc', ('#d8f4f4', '#94d4dc')), ('boday', 'Bọ hung', ('#fdeac0', '#ecc07c')), ('thachsung', 'Thạch sùng', ('#ffe08c', '#f4b44c')), ('voi', 'Voi', RUNG), ('tete', 'Tê tê', ('#dcecc4', '#7cb48c'))]
W, H, SZ = 128, 164, 1024; SW = [(16, 1000, '#fff6e0'), (48, 1000, '#b07c50'), (80, 1000, '#e8503c')]
def con(n, ten, w, h):
    im = Image.open(f'{R}/ch{n:02d}/src/_raw/props/_shots/{ten}.png').convert('RGBA'); im = im.crop(im.getchannel('A').getbbox())
    if ten == 'tete': im = im.crop((0, 0, int(im.width*.84), im.height)); im = im.crop(im.getchannel('A').getbbox())
    k = min(w*Q/im.width, h*Q/im.height); im = im.resize((int(im.width*k), int(im.height*k)), Image.LANCZOS); p = 4*Q; c = Image.new('RGBA', (im.width+2*p, im.height+2*p)); c.paste(im, (p, p)); a = c.getchannel('A').filter(ImageFilter.MaxFilter(2*int(1.6*Q)+1)).filter(ImageFilter.GaussianBlur(1.2)); o = Image.new('RGBA', c.size, '#fffdf4'); o.putalpha(a); o.alpha_composite(c); return o
def ve_the():
    im = Image.new('RGB', (SZ*Q, SZ*Q), '#fff6e0'); d = ImageDraw.Draw(im)
    for x, y, c in SW: rr(d, x-15, y-15, x+15, y+15, 0, c)
    for i, (ten, nhan, (c0, c1)) in enumerate(TH):
        x, y = i % 8*W, i//8*H; rr(d, x, y, x+W, y+H, 0, '#fff6e0'); bx, by, bw, bh = x+6, y+6, W-12, 122
        m = Image.new('L', (bw*Q, bh*Q), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, bw*Q, bh*Q], 9*Q, fill=255); im.paste(grad(bw, bh, c0, c1), (bx*Q, by*Q), m)
        o = con(i+1, ten, bw-10, bh-16); im.paste(o, (int((bx+bw/2)*Q-o.width/2), int((by+bh/2+2)*Q-o.height/2)), o)
        oval(d, x+19, y+19, 13, 13, '#e8503c', '#fffaf0', 2); txt(d, str(i+1), x+19, y+18.5, 16, '#ffffff'); txt(d, nhan, x+W/2, y+145, 21, '#5a3a24', W-14)
    return im.resize((SZ, SZ), Image.LANCZOS)
DX, DY, CW, CH = .345, .44, .318, .412
def cong(x): return .16*(1-(x/1.9)**2)   # các hàng cong nhẹ thành vòm
def o_the():   # ô nào nằm ở đâu: 11 cột, 4 hàng, chừa cửa 3x3 ở giữa phía dưới
    L = []
    for r in range(4):
        for c in range(11):
            if r > 0 and 4 <= c <= 6: continue
            x = (c-5)*DX; L.append((x, (3-r)*DY+DY/2+cong(x), 0 if c < 2 else 1 if c < 4 else 2 if c < 7 else 3 if c < 9 else 4))
    return L
def lam_the():
    im = ve_the(); im.save('/tmp/36_atlas.png'); g = [Tam() for _ in range(5)]; e = lambda k: (SW[k][0]/SZ, SW[k][1]/SZ)
    for i, (x, y, k) in enumerate(o_the()):
        a, b = i % 8*W, i//8*H; g[k].tam(x, y, 0, CW, CH, ((a+1)/SZ, (b+1)/SZ, (a+W-1)/SZ, (b+H-1)/SZ), e(0), .022, .028)
    glb(R+'/ch36/models/props/the.glb', [t.node(f'n{k+1}') for k, t in enumerate(g)], im, 80)
# ── thẻ gương số 36
def lam_guong():
    w, h = 460, 620; im = Image.new('RGB', (1024*Q, 640*Q), '#c8925c'); d = ImageDraw.Draw(im)
    for ox in (0, 480): rr(d, ox, 0, ox+w, h, 0, '#fff6e0'); rr(d, ox+12, 12, ox+w-12, h-12, 26, None, '#f0b83c', 7)
    # mặt trước: gương sáng, bóng một em bé, sao và dấu hỏi
    bw, bh = w-56, 470; g = grad(bw, bh, '#e8f8ff', '#8cc8ea').convert('RGBA'); s = Image.new('RGBA', g.size); e = ImageDraw.Draw(s)
    e.rounded_rectangle([(bw/2-124)*Q, 312*Q, (bw/2+124)*Q, 660*Q], 96*Q, fill=(255, 214, 150, 255)); oval(e, bw/2, 226, 96, 98, (122, 88, 80, 235)); oval(e, bw/2, 240, 84, 84, (255, 232, 206, 255))
    s = s.filter(ImageFilter.GaussianBlur(5*Q)); g.alpha_composite(s); e = ImageDraw.Draw(g)
    for sx in (-1, 1): oval(e, bw/2+sx*32, 232, 9, 12, '#5a4250'); oval(e, bw/2+sx*54, 262, 15, 9, (250, 170, 170, 150))
    e.arc([(bw/2-30)*Q, 242*Q, (bw/2+30)*Q, 288*Q], 20, 160, fill='#a8504c', width=6*Q)
    sh = Image.new('RGBA', g.size); f = ImageDraw.Draw(sh); [poly(f, [(a, 0), (a+c, 0), (a+c-190, bh), (a-190, bh)], (255, 255, 255, 80)) for a, c in ((120, 46), (190, 16), (470, 60))]; g.alpha_composite(sh.filter(ImageFilter.GaussianBlur(2*Q))); e = ImageDraw.Draw(g)
    def sao(x, y, r, c): poly(e, [(x+(r if k % 2 == 0 else r*.45)*math.sin(k*math.pi/5), y-(r if k % 2 == 0 else r*.45)*math.cos(k*math.pi/5)) for k in range(10)], c)
    for x, y, r in ((58, 120, 22), (346, 96, 26), (360, 330, 18), (46, 350, 16)): sao(x, y, r, '#ffd45a')
    txt(e, '?', 86, 214, 78, '#e8503c', stroke=4); line(e, [(306, 206), (326, 228), (362, 180)], '#fffaf0', 24); line(e, [(306, 206), (326, 228), (362, 180)], '#3c9c64', 14)
    m = Image.new('L', g.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, g.width, g.height], 24*Q, fill=255); im.paste(g.convert('RGB'), (28*Q, 28*Q), m)
    oval(d, 62, 62, 40, 40, '#e8503c', '#fffaf0', 5); txt(d, '36', 62, 61, 46, '#ffffff'); txt(d, 'Chính là bé!', w/2, 552, 66, '#c8402e', w-60)
    # mặt sau: lưng thẻ xanh, dấu hỏi lớn
    x0 = 480; im.paste(grad(w-56, h-56, '#4aa4b8', '#2f6c94'), ((x0+28)*Q, 28*Q)); [txt(d, '✦' if 0 else '?', x0+90+(k % 3)*140, 110+(k//3)*140, 40, '#5cb0c4') for k in range(12) if k not in (4, 7, 10)]
    oval(d, x0+w/2, 300, 128, 128, '#fff6e0', '#f0b83c', 8); txt(d, '?', x0+w/2, 296, 210, '#e8503c'); txt(d, 'Số 36', x0+w/2, 510, 74, '#fffaf0', stroke=0)
    im = im.resize((1024, 640), Image.LANCZOS); im.save('/tmp/36_guong.png'); t = Tam(); t.tam(0, 0, 0, .90, 1.213, (0, 0, w/1024, h/640), (1000/1024, 600/640), .036, .07, back=(x0/1024, 0, (x0+w)/1024, h/640)); glb(R+'/ch36/models/props/guong.glb', [t.node('la')], im, 82)
# ── năm lời hứa
def lam_hua():
    w, h = 200, 240; im = Image.new('RGB', (1024*Q, 256*Q), '#fff6e0'); d = ImageDraw.Draw(im); rr(d, 1000, 0, 1024, 256, 0, '#a87850')
    C = ['#458a88', '#e8604c', '#3c80a6', '#e89a2c', '#8c6cc0']; CH_ = [('Rác của mình', 'mình mang về'), ('Không bẻ, hái', 'không bắt'), ('Ngắm từ xa', 'không cho ăn'), ('Nhìn kỹ', 'và hỏi thêm'), ('Kể điều đúng', 'giữ rừng, biển')]
    for i, (a, b) in enumerate(CH_):
        x = i*w; c = C[i]; rr(d, x+3, 3, x+w-3, h-3, 22, c); rr(d, x+11, 11, x+w-11, h-11, 16, '#fffaf0'); cx, cy = x+w/2, 82; oval(d, cx, cy, 58, 58, tuple(int(v) for v in hx(c)*.30+255*.70)); txt(d, a, cx, 166, 29, '#4a3024', w-30); txt(d, b, cx, 201, 29, '#4a3024', w-30); oval(d, x+32, 32, 17, 17, c); txt(d, str(i+1), x+32, 31, 25, '#ffffff')
        if i == 0:   # chai và vỏ hộp nằm trong giỏ
            poly(d, [(cx-40, cy-2), (cx+40, cy-2), (cx+30, cy+42), (cx-30, cy+42)], '#d89c54'); [line(d, [(cx-36, cy+8+k*12), (cx+36, cy+8+k*12)], '#a86c38', 3) for k in range(3)]; rr(d, cx-24, cy-42, cx-4, cy-2, 6, '#7cc4e0'); rr(d, cx-19, cy-52, cx-9, cy-40, 2, '#e8604c'); rr(d, cx+6, cy-34, cx+30, cy-2, 3, '#ffd45a'); line(d, [(cx+18, cy-34), (cx+24, cy-52)], '#e8604c', 4); line(d, [(cx-42, cy-2), (cx+42, cy-2)], '#a86c38', 8)
        if i == 1:   # cành san hô và bông hoa còn nguyên
            for p in ([(cx-18, cy+44), (cx-18, cy-6), (cx-40, cy-30)], [(cx-18, cy+6), (cx-4, cy-20), (cx-4, cy-40)], [(cx-18, cy-6), (cx-22, cy-44)]): line(d, p, '#f0608c', 11)
            line(d, [(cx+26, cy+44), (cx+26, cy-2)], '#3c9c64', 6); [oval(d, cx+26+15*math.cos(k*1.257), cy-14+15*math.sin(k*1.257), 11, 11, '#ffb83c') for k in range(5)]; oval(d, cx+26, cy-14, 9, 9, '#e8604c'); oval(d, cx+38, cy+24, 13, 6, '#5cb87c')
        if i == 2:   # ống nhòm
            for s in (-1, 1): poly(d, [(cx+s*8, cy-34), (cx+s*28, cy-34), (cx+s*46, cy+28), (cx+s*4, cy+28)], '#b87844'); oval(d, cx+s*25, cy+30, 23, 15, '#7c4c2c'); oval(d, cx+s*25, cy+30, 16, 10, '#a8e0f4'); rr(d, cx+s*18-13, cy-44, cx+s*18+13, cy-30, 5, '#7c4c2c')
            rr(d, cx-10, cy-16, cx+10, cy+4, 4, '#f0b83c')
        if i == 3:   # kính lúp và dấu hỏi
            line(d, [(cx+20, cy+16), (cx+46, cy+42)], '#a86c38', 13); oval(d, cx-6, cy-8, 38, 38, '#d4f0fa', '#a86c38', 8); txt(d, '?', cx-6, cy-10, 58, '#e8503c')
        if i == 4:   # loa, dấu đúng, lá và sóng
            poly(d, [(cx-40, cy-6), (cx-18, cy-14), (cx+24, cy-42), (cx+24, cy+24), (cx-18, cy-2), (cx-40, cy+4)], '#f08a3c'); oval(d, cx+24, cy-9, 9, 33, '#fff0c8', '#c8602c', 3); line(d, [(cx+38, cy-26), (cx+46, cy-32)], '#e8503c', 5); line(d, [(cx+40, cy-8), (cx+51, cy-8)], '#e8503c', 5); line(d, [(cx+38, cy+8), (cx+46, cy+14)], '#e8503c', 5); line(d, [(cx-30, cy+28), (cx-20, cy+38), (cx-2, cy+16)], '#3c9c64', 9)
    im = im.resize((1024, 256), Image.LANCZOS); im.save('/tmp/36_hua.png'); L = []
    for i in range(5): t = Tam(); t.tam(0, 0, 0, .30, .36, (i*w/1024, 0, (i*w+w)/1024, h/256), (1012/1024, .5), .024, .034); [t.day((s*.09, .165), (0, .30), .006, (1012/1024, .5), -.004) for s in (-1, 1)]; L.append(t.node(f'h{i+1}'))
    glb(R+'/ch36/models/props/hua.glb', L, im, 84)
# ── bản nháp của Vẹt: phấn màu trên bìa, có dấu hỏi to
def lam_nhap():
    w, h = 300, 360; im = Image.new('RGB', (512*Q, 384*Q), '#a87850'); d = ImageDraw.Draw(im); rr(d, 0, 0, w, h, 0, '#c89058'); rr(d, 14, 26, w-14, h-14, 6, '#fffaf0'); rr(d, w/2-46, 4, w/2+46, 38, 8, '#8c9cb0'); oval(d, w/2, 20, 8, 8, '#fffaf0'); txt(d, 'NHÁP', 62, 58, 25, '#8c9cb0')
    line(d, [(24, 236), (150, 226), (276, 240)], '#8a6040', 12); [oval(d, x, y, 17, 9, '#6cb870') for x, y in ((36, 218), (262, 222), (240, 252))]
    line(d, [(126, 214), (112, 262), (124, 304)], '#c8c8d0', 7); oval(d, 146, 168, 34, 46, '#a4acb8'); line(d, [(122, 150), (102, 186), (120, 212)], '#a4acb8', 11); line(d, [(172, 150), (190, 186), (176, 212)], '#a4acb8', 11)
    poly(d, [(118, 192), (178, 192), (196, 226), (190, 278), (164, 278), (156, 232), (142, 232), (134, 278), (106, 278), (102, 226)], '#e8402c'); line(d, [(118, 194), (178, 194)], '#8a2018', 6); oval(d, 120, 286, 15, 8, '#4a3c48'); oval(d, 178, 286, 15, 8, '#4a3c48')
    oval(d, 148, 108, 31, 29, '#a4acb8'); oval(d, 148, 113, 23, 21, '#f8d8a4'); [oval(d, 148+s*9, 108, 4, 5, '#3a2c34') for s in (-1, 1)]; d.arc([138*Q, 112*Q, 158*Q, 128*Q], 20, 160, fill='#3a2c34', width=3*Q); [line(d, [(148+s*16, 122), (148+s*34, 134)], '#ffffff', 5) for s in (-1, 1)]
    txt(d, '?', 238, 140, 96, '#3c80a6'); d.arc([90*Q, 180*Q, 208*Q, 300*Q], -60, 300, fill='#3c80a6', width=4*Q); txt(d, 'quần? hay lông?', w/2, 326, 27, '#3c80a6')
    im = im.resize((512, 384), Image.LANCZOS); im.save('/tmp/36_nhap.png'); t = Tam(); t.tam(0, 0, 0, .34, .408, (0, 0, w/512, h/384), (450/512, .5), .02, .02); glb(R+'/ch36/models/props/nhap.glb', [t.node('bia')], im, 84)
a = sys.argv[1:] if len(sys.argv) > 1 else ['the', 'guong', 'hua', 'nhap']; [globals()['lam_'+k]() for k in a if 'lam_'+k in globals()]
