"""The fogged glass board of a chapter: textures/kinh-mo.webp (steam with Nồi's finger-drawn wrong guess) and kinh-ro.webp (the true picture under it). 640x440.
    from glass import *
    make('01', ve=[lambda d: d.oval(...), ...], ve_chu='Có gà con?', ro=[shot('trungcat', 190, 210, 230), ...], label='Đặc thì xoay đều, lỏng thì lắc lư', notes=['...', '...'])
ve: finger strokes in page pixels, drawn as clear wet lines: d.line([(x,y),…]) d.oval(x0,y0,x1,y1) d.arc(x0,y0,x1,y1,a,b) d.dot(x,y,r) d.text('…',x,y,size); keep to x 60..580, y 60..370
ro items (picture area x 44..400, y 44..336; the notes stand at the right, x 420..600): shot(name, cx, cy, height, rot=0, flip=False) · text(str, cx, cy, size, col, rot) · fn(lambda d: …) with d.line/poly/oval/rect/arc(…) in page pixels · arrow(x0,y0,x1,y1,col)"""
import os, sys, random, math, importlib.util as _u
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
_s = _u.spec_from_file_location('_pg', '/home/user/book/tools/pages.py'); _p = _u.module_from_spec(_s); _s.loader.exec_module(_p)
shot, text, fn, D, font, paint, _text, INK, S, R = _p.shot, _p.text, _p.fn, _p.D, _p.font, _p.paint, _p._text, _p.INK, _p.S, _p.R
def arrow(x0, y0, x1, y1, col='#e0794f', w=6):
    def f(d):
        a = math.atan2(y1 - y0, x1 - x0); d.line([(x0, y0), (x1 - 8 * math.cos(a), y1 - 8 * math.sin(a))], col, w); d.poly([(x1, y1), (x1 - 20 * math.cos(a - .5), y1 - 20 * math.sin(a - .5)), (x1 - 20 * math.cos(a + .5), y1 - 20 * math.sin(a + .5))], col, None)
    return fn(f)
class Finger:
    def __init__(s, im): s.d = ImageDraw.Draw(im)
    def dot(s, x, y, r=8): s.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)
    def line(s, p, w=13):
        q = []
        for (a, b), (c, e) in zip(p[:-1], p[1:]):
            n = max(2, int(math.hypot(c - a, e - b) / 3)); q += [(a + (c - a) * i / n + math.sin(i * .7 + a) * .8, b + (e - b) * i / n + math.cos(i * .6 + b) * .8) for i in range(n)]
        for k, (x, y) in enumerate(q + [p[-1]]): s.dot(x, y, w / 2 * (1 + .12 * math.sin(k * .5)))
    def oval(s, x0, y0, x1, y1, w=13): s.arc(x0, y0, x1, y1, 0, 372, w)
    def arc(s, x0, y0, x1, y1, a, b, w=13): cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2; n = max(6, int(abs(b - a) / 9)); s.line([(cx + rx * math.cos(math.radians(a + (b - a) * i / n)), cy + ry * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)], w)
    def text(s, t, x, y, size=40): s.d.text((x * S, y * S), t, font=font(size), fill=255, anchor='mm', stroke_width=int(size * .035 * S), stroke_fill=255)
def _noise(size, r, seed, amp):
    g = np.random.default_rng(seed).normal(0, 1, (size[1] // 8, size[0] // 8)); im = Image.fromarray(((g - g.min()) / (g.max() - g.min()) * 255).astype('uint8')).resize(size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(r)); a = np.asarray(im, float); a = (a - a.mean()) / max(1e-6, a.std()); return a * amp
def make(ch, ve, ro, label, notes, ve_chu=None, bg=('#eaf6fb', '#fff7e6'), chu_at=(320, 372)):
    out = f'{R}/ch{ch}/textures'; os.makedirs(out, exist_ok=True); W, H = 640 * S, 440 * S; n = int(ch)
    # the clear glass: a bright recipe card seen through it
    t = np.linspace(0, 1, H)[:, None, None]; c0, c1 = (np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float) for c in bg); im = Image.fromarray((c0 * (1 - t) + c1 * t).repeat(W, 1).astype('uint8')); d = D(im)
    d.rect(40, 34, 406, 344, '#ffffff', '#b8dcea', 3, 18); d.rect(418, 34, 604, 344, '#fffdf4', '#f2d49c', 3, 18)
    pic = im.copy(); paint(pic, ro, ch); mk = Image.new('L', im.size, 0); ImageDraw.Draw(mk).rounded_rectangle([43 * S, 37 * S, 403 * S, 341 * S], 16 * S, fill=255); im.paste(pic, (0, 0), mk)
    D(im).rect(40, 354, 604, 400, '#ffe7ab', '#f0bd5c', 3, 14); _text(im, label, 322, 378, 25, '#6a3f1c', maxw=540)
    _text(im, 'Bí kíp', 511, 62, 24, '#d0603c')
    for i, s_ in enumerate(notes): _text(im, s_, 511, 104 + i * (222 / max(4, len(notes))), 19, INK, maxw=170)
    im.resize((640, 440), Image.LANCZOS).save(f'{out}/kinh-ro.webp', quality=88, method=6)
    # steam: a blurred ghost of the card, white fog, tiny beads and a few runs; the finger lines are clear and dark
    m = Image.new('L', (W, H), 0); f = Finger(m); [g(f) for g in ve]
    if ve_chu: f.text(ve_chu, *chu_at, 34)
    m = m.filter(ImageFilter.GaussianBlur(1.6)); gh = np.asarray(im.filter(ImageFilter.GaussianBlur(26)), float); fog = np.array([214, 230, 238.]) + _noise((W, H), 30, n, 7)[..., None] + _noise((W, H), 3, n + 9, 3)[..., None]; y = np.linspace(0, 1, H)[:, None, None]
    F = gh * .16 + fog * .84 + (1 - y) * 8; im2 = Image.fromarray(np.clip(F, 0, 255).astype('uint8')); d2 = ImageDraw.Draw(im2, 'RGBA'); r = random.Random(n * 7 + 1)
    for _ in range(900): x, yy, q = r.uniform(0, W), r.uniform(0, H), r.uniform(1.2, 4.2); d2.ellipse([x - q, yy - q, x + q, yy + q], fill=(255, 255, 255, r.randint(50, 130))); d2.ellipse([x - q * .5, yy, x + q * .6, yy + q], fill=(150, 184, 202, 70))
    deep = np.asarray(im.filter(ImageFilter.GaussianBlur(9)), float) * np.array([.60, .72, .80]); a = np.asarray(m, float)[..., None] / 255; A = np.asarray(im2, float) * (1 - a * .82) + deep * a * .82
    ed = np.asarray(ImageChops.subtract(m.filter(ImageFilter.MaxFilter(7)), m).filter(ImageFilter.GaussianBlur(1)), float)[..., None] / 255; A = A * (1 - ed * .5) + 255 * ed * .5; im3 = Image.fromarray(np.clip(A, 0, 255).astype('uint8')); d3 = ImageDraw.Draw(im3, 'RGBA')
    ys, xs = np.nonzero(np.asarray(m)[::S * 6, ::S * 6] > 200)
    for k in range(min(9, len(xs))):   # drops that ran down from the finger lines
        i = r.randrange(len(xs)); x, yy, L = xs[i] * S * 6, ys[i] * S * 6, r.uniform(26, 74) * S; d3.line([(x, yy), (x, yy + L)], fill=(120, 158, 180, 150), width=int(2.6 * S)); d3.ellipse([x - 4 * S, yy + L - 5 * S, x + 4 * S, yy + L + 5 * S], fill=(122, 162, 186, 210)); d3.ellipse([x - 2 * S, yy + L - 3 * S, x, yy + L], fill=(255, 255, 255, 220))
    im3.resize((640, 440), Image.LANCZOS).save(f'{out}/kinh-mo.webp', quality=86, method=6)
