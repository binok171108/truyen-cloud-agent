"""Vẽ lại ảnh thành tranh bút chì màu.  python3 ch10/src/tranh.py          → textures/tranh.webp (sáu bức vẽ sáu nơi đã đi, lấy từ ảnh bìa chương 2,3,4,6,7,8)
                                       python3 ch10/src/tranh.py nhom     → textures/nhom1.webp, nhom2.webp (cả nhóm, và cả nhóm có Bác Cú) từ /tmp/10_nhom1.png, /tmp/10_nhom2.png (chụp bằng src/chup-nhom.mjs)"""
import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageChops
T = '/home/user/book/ch10/textures/'
def chi(im, net=1.0, nen=None, S=1, giay=(255,250,236)):      # nét chì + màu tô nhạt có vân xước nghiêng
    im = im.convert('RGB'); a = np.asarray(im.filter(ImageFilter.MedianFilter(3)), float)/255; g = a @ np.array([.3,.59,.11])
    b1 = np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(.9*S)), float)/255; b2 = np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(2.6*S)), float)/255
    e = np.clip((b2-b1)*9*net, 0, 1)**.8; gy, gx = np.gradient(b1); e = np.clip(e+np.clip(np.hypot(gx, gy)*7*net-.25, 0, 1)*.8, 0, 1)
    h, w = g.shape; r = np.random.default_rng(7); q = Image.fromarray((r.random((h*2, w*2))*255).astype(np.uint8)).rotate(0); q = np.asarray(q, float)/255
    yy, xx = np.mgrid[0:h, 0:w]; soc = .5+.5*np.sin((xx*.9+yy*1.15)*1.15/S+2.2*np.sin(yy*.05/S)+1.6*np.sin(xx*.021/S)); hat = np.asarray(Image.fromarray((r.random((h, w))*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6*S)), float)/255
    m = a.mean(-1, keepdims=True); c = m+(a-m)*1.18; c = np.clip(c*.80+.25, 0, 1); G = np.array(giay)/255; k = (.80-.30*soc*(hat+.35))[..., None]; o = G*(1-k)+c*k*1.0
    ink = np.array([92,70,80])/255; o = o*(1-e[..., None]*.78)+ink*e[..., None]*.78
    if nen is not None: o = G*(1-nen[..., None])+o*nen[..., None]
    return Image.fromarray((np.clip(o, 0, 1)*255).astype(np.uint8)), e
def sao(d, x, y, r, c=(92,70,80), w=2):      # ngôi sao bút chì: vẽ một nét
    p = [(x+r*np.sin(k*4*np.pi/5), y-r*np.cos(k*4*np.pi/5)) for k in range(6)]; d.line(p, fill=c, width=w, joint='curve')
if len(sys.argv) > 1:
    for k in (1, 2):
        im = Image.open(f'/tmp/10_nhom{k}.png').convert('RGBA'); W_, H_ = 1024, 496; im = im.resize((W_, H_), Image.LANCZOS); al = np.asarray(im.split()[3], float)/255; bg = Image.new('RGB', (W_, H_), (255,250,236)); bg.paste(im, (0,0), im)
        out, _ = chi(bg, 1.15, None, 1.0); d = ImageDraw.Draw(out); sao(d, W_-46, 52, 24, w=4)
        # nền giấy trong suốt ở rìa ngoài hình người
        m = Image.fromarray((al*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(2)); dm = ImageDraw.Draw(m); sao(dm, W_-46, 52, 24, c=255, w=6); out.putalpha(m); out.save(T+f'nhom{k}.webp', quality=84, method=6); print(k, out.size)
else:
    O = Image.new('RGB', (768, 352), (255,250,236))
    for i, n in enumerate((2,3,4,6,7,8)):
        p = Image.open(f'/home/user/book/ch{n:02d}/textures/poster.webp').convert('RGB'); w, h = p.size; r = 256/176; cw = min(w, int(h*r*.86)); ch = int(cw/r); x = (w-cw)//2; y = (h-ch)//2; q = p.crop((x, y, x+cw, y+ch)).resize((512, 352), Image.LANCZOS)
        o, _ = chi(q, 1.0, None, 1.5); o = o.resize((256, 176), Image.LANCZOS); d = ImageDraw.Draw(o); d.rectangle((0,0,255,175), outline=(255,250,236), width=7); d.ellipse((216,136,250,170), fill=(255,250,236)); sao(d, 233, 153, 13, w=3); O.paste(o, ((i % 3)*256, (i//3)*176))
    O.save(T+'tranh.webp', quality=82, method=6)
