"""bpy311 tools/qa/pal.py img… — the kit's palette check on stills (scene first beats matter for the gate). LOW shadowCool = dark pixels too brown: add blue/teal mid-dark accents (door, shutters, pots, chair) in frame, or fewer browns."""
import sys, numpy as np; from PIL import Image
for f in sys.argv[1:]:
    im = Image.open(f).convert('RGB'); a = np.asarray(im.resize((422, max(120, round(im.height/im.width*422)))), float); h = len(a); b = a[int(h*.14):int(h*.82)]; L = b @ [.299,.587,.114]; m = (L >= 40) & (L <= 118); mx, mn = b.max(2), b.min(2); s = a[:int(h*.22)]
    v = dict(luma=L.mean(), muddy=(L < 36).mean()*100, cool=(b[m][:,2]-b[m][:,0]).mean() if m.any() else 0, sky=(s[...,2] > s[...,0]+12).mean()*100, sat=np.where(mx > 0, (mx-mn)/np.maximum(mx,1)*255, 0).mean())
    bad = [k for k, c in dict(luma=125 <= v['luma'] <= 202, muddy=v['muddy'] <= 2, cool=v['cool'] >= -20, sky=v['sky'] >= 12, sat=42 <= v['sat'] <= 114).items() if not c]
    print(f.split('/')[-1], {k: round(float(x),1) for k, x in v.items()}, 'FAIL ' + ','.join(bad) if bad else 'ok')
