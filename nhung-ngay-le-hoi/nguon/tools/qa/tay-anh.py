import sys,glob; from PIL import Image,ImageDraw
o=sys.argv[1]; f=[x for d in sys.argv[2:] for x in sorted(glob.glob(d+'/*.jpg'))]; c=12; w=160; S=Image.new('RGB',(c*w,w*((len(f)+c-1)//c)))
for i,q in enumerate(f):
    im=Image.open(q).resize((w,w)); ImageDraw.Draw(im).text((2,1),q.split('/')[-2]+' '+q.split('/')[-1][:-4],fill=(255,255,255),stroke_width=1,stroke_fill=(0,0,0)); S.paste(im,((i%c)*w,(i//c)*w))
S.save(o,quality=85); print(len(f),S.size)
