"""contact sheet: python sheet.py out.jpg cols size img1 img2 ..."""
import sys, os
from PIL import Image, ImageDraw
out, cols, size = sys.argv[1], int(sys.argv[2]), sys.argv[3]; fs = sys.argv[4:]
w, h = (map(int, size.split('x')) if 'x' in size else (int(size), int(size)))
s = Image.new('RGB', (w * cols, h * ((len(fs) + cols - 1) // cols)), '#222'); d = ImageDraw.Draw(s)
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGBA'); im = Image.alpha_composite(Image.new('RGBA', im.size, '#f6f2ea'), im).convert('RGB'); im.thumbnail((w, h)); x, y = (i % cols) * w, (i // cols) * h; s.paste(im, (x, y)); d.text((x + 4, y + 4), os.path.basename(f)[:-4], fill='#c03')
s.save(out, quality=88)
