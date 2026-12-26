"""Bảng Tin of a chapter: textures/kinh-mo.webp (blackboard with Vẹt's hasty, wrong headline in chalk) and kinh-ro.webp (the checked news page under it). 640x440.
    from bangtin import *
    make('01', tit='CHIM RUỒI ĐU DÂY!', ve=[lambda d: d.oval(...), ...], ro=[shot('chimruoi', 190, 200, 230), ...], label='Cánh vẽ số tám nên đứng yên được', notes=['...', '...'])
tit: the wrong headline in chalk (≤ 24 letters). ve: chalk strokes in page pixels, area x 60..580, y 118..395: d.mau('#ffe08a') changes the chalk; d.line([(x,y),…], w) d.oval(x0,y0,x1,y1) d.arc(x0,y0,x1,y1,a,b) d.dot(x,y,r) d.to([(x,y),…]) (rubbed-in chalk fill) d.text('…',x,y,size)
ro items (picture area x 44..400, y 96..336; notes stand at the right, x 420..600): shot(name, cx, cy, height, rot=0, flip=False) · text(str, cx, cy, size, col, rot) · fn(lambda d: …) with d.line/poly/oval/rect/arc(…) · arrow(x0,y0,x1,y1,col)"""
import os, sys, random, math, importlib.util as _u
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
_s = _u.spec_from_file_location('_pg', '/home/user/book/tools/pages.py'); _p = _u.module_from_spec(_s); _s.loader.exec_module(_p)
shot, text, fn, D, font, paint, _text, INK, S, R = _p.shot, _p.text, _p.fn, _p.D, _p.font, _p.paint, _p._text, _p.INK, _p.S, _p.R
def arrow(x0, y0, x1, y1, col='#e0594f', w=6):
    def f(d):
        a = math.atan2(y1 - y0, x1 - x0); d.line([(x0, y0), (x1 - 8 * math.cos(a), y1 - 8 * math.sin(a))], col, w); d.poly([(x1, y1), (x1 - 20 * math.cos(a - .5), y1 - 20 * math.sin(a - .5)), (x1 - 20 * math.cos(a + .5), y1 - 20 * math.sin(a + .5))], col, None)
    return fn(f)
class Chalk:
    def __init__(s, size): s.size = size; s.L = {}; s.col = '#ffffff'
    def mau(s, c): s.col = c; return s
    @property
    def d(s):
        if s.col not in s.L: im = Image.new('L', s.size, 0); s.L[s.col] = (im, ImageDraw.Draw(im))
        return s.L[s.col][1]
    def dot(s, x, y, r=8): s.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)
    def line(s, p, w=8):
        q = []
        for (a, b), (c, e) in zip(p[:-1], p[1:]):
            n = max(2, int(math.hypot(c - a, e - b) / 2)); q += [(a + (c - a) * i / n + math.sin(i * .7 + a) * .7, b + (e - b) * i / n + math.cos(i * .6 + b) * .7) for i in range(n)]
        for k, (x, y) in enumerate(q + [p[-1]]): s.dot(x, y, w / 2 * (1 + .16 * math.sin(k * .5)))
    def arc(s, x0, y0, x1, y1, a, b, w=8): cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2; n = max(6, int(abs(b - a) / 7)); s.line([(cx + rx * math.cos(math.radians(a + (b - a) * i / n)), cy + ry * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)], w)
    def oval(s, x0, y0, x1, y1, w=8): s.arc(x0, y0, x1, y1, 0, 368, w)
    def to(s, p): s.d.polygon([(x * S, y * S) for x, y in p], fill=150)
    def text(s, t, x, y, size=34):
        while font(size).getlength(t) > 540 * S: size -= 1
        s.d.text((x * S, y * S), t, font=font(size), fill=250, anchor='mm')
def _noise(size, r, seed, amp):
    g = np.random.default_rng(seed).normal(0, 1, (size[1] // 6, size[0] // 6)); im = Image.fromarray(((g - g.min()) / (g.max() - g.min()) * 255).astype('uint8')).resize(size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(r)); a = np.asarray(im, float); a = (a - a.mean()) / max(1e-6, a.std()); return a * amp
def board(n):   # dark green slate with old chalk smears
    W, H = 640 * S, 440 * S; y, x = np.mgrid[0:H, 0:W]; v = 1 - .22 * (((x / W - .5) * 2) ** 4 + ((y / H - .5) * 2) ** 4); smear = np.clip(_noise((W, H), 40, n, 6), 0, 99) + np.clip(np.asarray(Image.fromarray((_noise((W, H), 2, n + 3, 30) + 128).clip(0, 255).astype('uint8')).resize((W, H // 14)).resize((W, H), Image.BICUBIC), float) - 128, 0, 99) * .12
    return np.clip(np.array([82, 146, 128.]) * v[..., None] + smear[..., None] * np.array([1., 1.05, 1.0]) + _noise((W, H), 1, n + 5, 2)[..., None], 0, 255)
def chalk(base, c, seed):
    a = np.asarray(Image.fromarray(base.astype('uint8')), float); g = np.random.default_rng(seed); W, H = c.size; grain = np.asarray(Image.fromarray((g.random((H // 2, W // 2)) * 255).astype('uint8')).resize((W, H), Image.BILINEAR), float) / 255
    for col, (im, _) in c.L.items():
        m = np.asarray(im.filter(ImageFilter.GaussianBlur(1.1)), float) / 255; k = np.clip(m * 1.5 - grain * .75 * (1 - m * .35), 0, 1) * .97; dust = np.asarray(im.filter(ImageFilter.GaussianBlur(9)), float) / 255 * .10; k = np.clip(k + dust, 0, 1)[..., None]; rgb = np.array([int(col[i:i + 2], 16) for i in (1, 3, 5)], float); a = a * (1 - k) + rgb * k
    return Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
def make(ch, tit, ve, ro, label, notes, bg=('#e4f4f4', '#fff6dc'), tit2=None):
    out = f'{R}/ch{ch}/textures'; os.makedirs(out, exist_ok=True); W, H = 640 * S, 440 * S; n = int(ch)
    # ── the checked news: a bright page of the paper
    im = Image.new('RGB', (W, H), '#fdf6e4'); g = _noise((W, H), 2, n, 1.6)[..., None]; im = Image.fromarray(np.clip(np.asarray(im, float) + g, 0, 255).astype('uint8')); d = D(im)
    d.rect(34, 28, 606, 84, '#e8503c', None, 0, 12); _text(im, 'BẢN TIN ĐÃ KIỂM CHỨNG', 268, 57, 30, '#fffaf0', maxw=420); d.oval(508, 33, 554, 79, '#ffd45a', '#fffaf0', 2.5); d.line([(520, 56), (529, 66), (543, 46)], '#2f7a4a', 6); _text(im, f'số {n}', 580, 57, 17, '#ffe9c4')
    t = np.linspace(0, 1, H)[:, None, None]; c0, c1 = (np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float) for c in bg); sky = Image.fromarray((c0 * (1 - t) + c1 * t).repeat(W, 1).astype('uint8')); mk = Image.new('L', im.size, 0); ImageDraw.Draw(mk).rounded_rectangle([40 * S, 94 * S, 406 * S, 340 * S], 14 * S, fill=255); pic = sky.copy(); paint(pic, ro, ch); im.paste(pic, (0, 0), mk)
    d = D(im); d.rect(40, 94, 406, 340, None, '#d8b27a', 3, 14); d.rect(418, 94, 604, 340, '#fffdf4', '#d8b27a', 3, 14); _text(im, 'Vẹt đã thấy', 511, 118, 23, '#c8402e')
    for i, s_ in enumerate(notes): _text(im, s_, 511, 156 + i * (180 / max(4, len(notes))), 18.5, INK, maxw=172)
    d.rect(40, 350, 604, 404, '#ffe7ab', '#f0bd5c', 3, 14); _text(im, label, 322, 378, 27, '#6a3f1c', maxw=540); im.resize((640, 440), Image.LANCZOS).save(f'{out}/kinh-ro.webp', quality=88, method=6)
    # ── the hasty news: chalk on the board
    c = Chalk((W, H)); c.mau('#ff9a88'); c.text('TIN NÓNG!', 128, 56, 30); c.line([(66, 76), (190, 73)], 5); c.mau('#ffffff'); size = 38
    while font(size).getlength(tit) > (370 if not tit2 else 340) * S: size -= 1
    c.text(tit, 400, 56, size); tit2 and c.text(tit2, 320, 100, 32); [g_(c) for g_ in ve]
    chalk(board(n), c, n).resize((640, 440), Image.LANCZOS).save(f'{out}/kinh-mo.webp', quality=86, method=6); print('bảng tin', ch)
if __name__ == '__main__' and sys.argv[1:] == ['trong']: Image.fromarray(board(40).astype('uint8')).resize((640, 440), Image.LANCZOS).save(f'{R}/shared/textures/kinh-trang.webp', quality=84, method=6)
