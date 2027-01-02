# bpy311 tools/qa/pixdiff.py A B [sheet.jpg] — dot-by-dot difference of two picture folders made by pixels.mjs
import sys, os, numpy as np
from PIL import Image
A, B = sys.argv[1:3]; rows = []
for f in sorted(os.listdir(A)):
    if not f.endswith('.png') or not os.path.exists(f'{B}/{f}'): continue
    a = np.asarray(Image.open(f'{A}/{f}').convert('RGB')).astype(int); b = np.asarray(Image.open(f'{B}/{f}').convert('RGB')).astype(int); d = np.abs(a - b).max(2)
    rows.append((f, (d > 0).mean() * 100, (d > 2).sum(), (d > 16).sum(), d.max()))
    if (d > 16).sum() > 40:
        y, x = np.where(d > 16); print('   ', f, 'vung lech lon: x', x.min(), x.max(), 'y', y.min(), y.max())
for r in rows: print('%-14s khac %.3f%%  >2: %6d  >16: %5d  lon nhat %3d' % r)
print('TONG', len(rows), 'anh, >2 trung binh %.1f diem, >16 nhieu nhat %d, tren %d diem anh' % (np.mean([r[2] for r in rows]), max(r[3] for r in rows), d.size))
