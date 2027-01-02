"""python3 tools/qa/bang.py OUT.jpg COLS WIDTH x0,y0,x1,y1(fractions) files… — contact sheet with names"""
import sys; from PIL import Image, ImageDraw
o, c, w, b, *f = sys.argv[1:]; c, w = int(c), int(w); b = [float(x) for x in b.split(',')]; I = []
for q in f:
    im = Image.open(q); W, H = im.size; im = im.crop((int(b[0]*W), int(b[1]*H), int(b[2]*W), int(b[3]*H))); im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS); ImageDraw.Draw(im).text((4, 3), q.split('/')[-1][:-4], fill=(20, 40, 90)); I.append(im)
h = I[0].height; S = Image.new('RGB', (c * w, h * ((len(I) + c - 1) // c)), 'white'); [S.paste(im, ((i % c) * w, (i // c) * h)) for i, im in enumerate(I)]; S.save(o, quality=88); print(S.size)
