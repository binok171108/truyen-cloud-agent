from pathlib import Path
import sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from journey import make
for n in range(2,31):
    make(root.parent.parent/f'ch{n:02d}')
