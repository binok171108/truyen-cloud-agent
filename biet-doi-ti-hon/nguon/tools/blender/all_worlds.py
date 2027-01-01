from pathlib import Path
import sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from places import make
chapters=map(int,sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else range(2,31)
for n in chapters:
    make(root.parent.parent/f'ch{n:02d}')
