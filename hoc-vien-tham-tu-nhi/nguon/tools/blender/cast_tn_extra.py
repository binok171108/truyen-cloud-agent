"""8 new cast models for Học Viện Thám Tử Nhí (Phương án 1):
- 4 new puppy friends replacing Doozie's Doghouse roles:
  bong (Bông, 0.84m), mit (Mít, 0.74m), xu (Xù, 0.80m), kem (Kem, 0.78m)
- 4 supporting human adults:
  nhanvien (Cô thu ngân, 1.22m), loa (Chú trực, 1.26m),
  cogiao (Cô giáo, 1.24m), nguoila (Chú lạ áo khoác xám, 1.26m)

Run:
  /tmp/bpyenv/venv311/bin/python tools/blender/cast_tn_extra.py -- OUTDIR [name1,name2]
"""
import os, sys, time, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import people2
from people2 import puppy, human, reset, snapshot, tris

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = os.path.abspath(args[0]) if args else '/tmp/tn_cast_extra'
ONLY = args[1].split(',') if len(args) > 1 and args[1] else None
SHOTS = os.path.join('/tmp', 'tn_cast_extra_shots')
os.makedirs(OUT, exist_ok=True)
os.makedirs(SHOTS, exist_ok=True)

SPECS = {
    # 4 original puppy friends (distinct silhouettes, ears, furs & accessories)
    'bong': (puppy, dict(
        fur='#fff6ea', dark='#c88a58', cream='#ffffff',
        ears='floppy', spots=False, collar='#e8a83e', extra='cap', eye='#462c22',
    )),
    'mit': (puppy, dict(
        fur='#f0be6e', dark='#c6863c', cream='#fff6e6',
        ears='up', spots=False, collar='#54b4a8', extra='bow', eye='#3a241c',
    )),
    'xu': (puppy, dict(
        fur='#c68452', dark='#8c5636', cream='#fbeed6',
        ears='round', spots=False, collar='#5492d2', extra='scarf', eye='#2f1e1a',
    )),
    'kem': (puppy, dict(
        fur='#fae4cc', dark='#d49a74', cream='#fffaf0',
        ears='floppy', spots=True, collar='#ec7fa0', extra='beret', eye='#422820',
    )),
    # 4 supporting adults
    'nhanvien': (human, dict(
        age='adult', skin='#f6d4bc', hair='ponytail', hair_col='#3a2b2e',
        top='uniform', top_col='#6cbcb4', top_col2='#fffaf0',
        bottom='pants', bottom_col='#4a5c72', shoes='#6e544c',
        extras=('badge', 'collar'), eye='#2f2224', blush='#f2a2a0',
    )),
    'loa': (human, dict(
        age='adult', skin='#f0cab0', hair='short', hair_col='#3c3438',
        hat='police', hat_col='#4f76a8', hat_col2='#f0c65a',
        top='uniform', top_col='#7aa8d8', top_col2='#fffaf0',
        bottom='pants', bottom_col='#3e4e68', shoes='#4c4444',
        extras=('badge',), eye='#2f2224', blush='#eca09a',
    )),
    'cogiao': (human, dict(
        age='adult', skin='#f7d6be', hair='bun', hair_col='#3e2d30',
        top='shirt', top_col='#b8a4dc', top_col2='#fffaf0',
        bottom='skirt', bottom_col='#6d5a8a', shoes='#7c5c58',
        glasses='#9e7a56', extras=('pen', 'collar'), eye='#322226', blush='#f4a4a6',
    )),
    'nguoila': (human, dict(
        age='adult', skin='#eecfba', hair='side', hair_col='#4e484a',
        top='coat', top_col='#8c929c', top_col2='#c6cad2',
        bottom='pants', bottom_col='#565e6a', shoes='#5a4c48',
        extras=('collar',), eye='#3a2e30', blush='#e4a29c', smile=False,
    )),
}

people2.OUTP = OUT
for name, (fn, kw) in SPECS.items():
    if ONLY and name not in ONLY:
        continue
    t0 = time.time()
    reset()
    arm = fn(name, **kw)
    glb = os.path.join(OUT, f'{name}.glb')
    kb = os.path.getsize(glb) // 1024 if os.path.exists(glb) else -1
    ntris = sum(tris(c) for c in arm.children_recursive if c.type == 'MESH')
    print(f'CHAR {name} tris {ntris} KB {kb} {time.time() - t0:.1f}s', flush=True)
    snapshot(os.path.join(SHOTS, f'{name}.png'), [arm], size=380, elev=6, azim=-18)
