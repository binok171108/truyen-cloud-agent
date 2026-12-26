"""Notebook spread for a chapter: textures/so-sai.webp (wrong picture) and so-dung.webp (right picture). 640x440, left page = picture, right page = handwritten notes.
    from pages import *
    make('03', 3, sai=[shot('lokeo', 165, 250, 150), ...], sai_note='...', dung=[...], label='...', notes=['...', '...'])
Items: shot(name, cx, cy, height, rot=0, flip=False)  (transparent render of a prop / person of this chapter, or an absolute png path)
       fn(lambda d: ...) free ImageDraw drawing in the same 640x440 coordinates (2x supersampled for you), text(str, cx, cy, size, col, rot)
Left page picture area: x 50..296, y 48..352. A caption strip sits at y 352..396."""
import os, random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
R = '/home/user/book'; F = R + '/tools/blender/fonts/Baloo2-Bold.ttf'; S = 2; INK = '#5a4236'
def shot(n, cx, cy, h, rot=0, flip=False): return ('shot', n, cx, cy, h, rot, flip)
def text(t, cx, cy, size=20, col=INK, rot=0): return ('text', t, cx, cy, size, col, rot)
def fn(f): return ('fn', f)
class D:   # scaled drawing helper: same calls as ImageDraw but in page pixels
    def __init__(s, im): s.im = im; s.d = ImageDraw.Draw(im, 'RGBA')
    def _q(s, p): return [tuple(v * S for v in q) if isinstance(q, (tuple, list)) else q * S for q in p]
    def line(s, p, fill=INK, width=3): s.d.line(s._q(p), fill=fill, width=int(width * S), joint='curve')
    def poly(s, p, fill, outline=INK, width=2.5): p = s._q(p); s.d.polygon(p, fill=fill); outline and s.d.line(p + [p[0]], fill=outline, width=int(width * S), joint='curve')
    def oval(s, x0, y0, x1, y1, fill, outline=INK, width=2.5): s.d.ellipse([v * S for v in (x0, y0, x1, y1)], fill=fill, outline=outline, width=int(width * S))
    def rect(s, x0, y0, x1, y1, fill, outline=INK, width=2.5, r=6): s.d.rounded_rectangle([v * S for v in (x0, y0, x1, y1)], r * S, fill=fill, outline=outline, width=int(width * S))
    def arc(s, x0, y0, x1, y1, a, b, fill=INK, width=3): s.d.arc([v * S for v in (x0, y0, x1, y1)], a, b, fill=fill, width=int(width * S))
def font(sz): return ImageFont.truetype(F, int(sz * S))
def base(n):
    im = Image.new('RGB', (640 * S, 440 * S), '#fbf0d6'); d = D(im); r = random.Random(n)
    sh = Image.new('L', im.size, 0); q = ImageDraw.Draw(sh)
    for k in range(46): q.rectangle(((320 - 46 + k) * S, 0, (320 - 45 + k) * S, 440 * S), fill=int((k / 46) ** 2 * 62)); q.rectangle(((320 + 46 - k) * S, 0, (321 + 46 - k) * S, 440 * S), fill=int((k / 46) ** 2 * 50))
    im.paste('#b48c60', (0, 0), sh); g = Image.effect_noise(im.size, 26).filter(ImageFilter.GaussianBlur(5)).point(lambda v: max(0, min(40, (v - 118) * 4))); im.paste('#ead2a4', (0, 0), g)
    for y in range(112, 392, 30): D(im).line([(350, y), (596, y)], '#a8c4d8b0', 1.3)
    D(im).line([(362, 60), (362, 400)], '#e8a8a0b0', 1.4)
    d.d.text((592 * S, 408 * S), str(n), font=font(15), fill='#a08868', anchor='mm'); return im
def outline(im, w=5, col=(255, 252, 240, 255)):   # sticker-like cream edge
    a = im.split()[3].filter(ImageFilter.MaxFilter(w * 2 + 1)); e = Image.new('RGBA', im.size, col); e.putalpha(a); e.alpha_composite(im); return e
def paint(im, items, ch):
    for it in items:
        if it[0] == 'fn': it[1](D(im))
        elif it[0] == 'text': _, t, cx, cy, sz, col, rot = it; _text(im, t, cx, cy, sz, col, rot)
        else:
            _, n, cx, cy, h, rot, flip = it; fs = [n] if os.path.isabs(n) else [f'{R}/ch{ch}/src/_raw/props/_shots/{n}.png', f'{R}/ch{ch}/src/_raw/cast/_shots/{n}.png', f'{R}/shared/shots/{n}.png']; f = next(x for x in fs if os.path.exists(x)); s = Image.open(f).convert('RGBA'); s = s.crop(s.getbbox())
            k = min(h * S / s.height, h * 1.5 * S / s.width); s = s.resize((max(1, int(s.width * k)), max(1, int(s.height * k))), Image.LANCZOS); s = s.transpose(Image.FLIP_LEFT_RIGHT) if flip else s
            p = Image.new('RGBA', (s.width + 40, s.height + 40)); p.paste(s, (20, 20)); p = outline(p.rotate(rot, expand=True, resample=Image.BICUBIC)); sh = Image.new('RGBA', p.size, '#7a583c'); sh.putalpha(p.split()[3].filter(ImageFilter.GaussianBlur(6)).point(lambda v: v * .35)); x, y = int(cx * S - p.width / 2), int(cy * S - p.height / 2); im.paste(sh, (x + 5, y + 7), sh); im.paste(p, (x, y), p)
def _text(im, t, cx, cy, sz, col, rot=0, maxw=None):
    while maxw and font(sz).getlength(t) > maxw * S: sz -= .5
    w = int(font(sz).getlength(t)) + 20; p = Image.new('RGBA', (w, int(sz * S * 1.7))); ImageDraw.Draw(p).text((p.width / 2, p.height / 2), t, font=font(sz), fill=col, anchor='mm'); p = p.rotate(rot, expand=True, resample=Image.BICUBIC); im.paste(p, (int(cx * S - p.width / 2), int(cy * S - p.height / 2)), p)
def frame(im, col): d = D(im); d.rect(46, 44, 300, 356, col + 'c0', '#c8a478', 3, 14)
def make(ch, n, sai, dung, label, notes, sai_note='?', bg_sai='#f6dcd0', bg_dung='#dcecd8'):
    out = f'{R}/ch{ch}/textures'; os.makedirs(out, exist_ok=True)
    for k, items, bg, cap, cc in (('sai', sai, bg_sai, sai_note, '#b05a44'), ('dung', dung, bg_dung, label, '#3f6e3a')):
        im = base(n); frame(im, bg); pic = im.copy(); paint(pic, items, ch); mk = Image.new('L', im.size, 0); ImageDraw.Draw(mk).rounded_rectangle([49 * S, 47 * S, 297 * S, 353 * S], 12 * S, fill=255); im.paste(pic, (0, 0), mk); _text(im, cap, 172, 378, 20, cc, maxw=246)
        _text(im, f'Trang {n}', 478, 78, 24, '#8a5a3c')
        if k == 'sai': [_text(im, t, 480, 132 + i * 30, 19, '#a8907a', rot=a) for i, (t, a) in enumerate((('Hình như là...', -2), ('Oáp...', 3), ('z z z', -4)))]; im.resize((640, 440), Image.LANCZOS).save(f'{out}/so-{k}.webp', quality=86, method=6); continue
        for i, t in enumerate(notes): _text(im, t, 480, 102 + i * 30, 18, INK, maxw=226)
        im.resize((640, 440), Image.LANCZOS).save(f'{out}/so-{k}.webp', quality=86, method=6)
