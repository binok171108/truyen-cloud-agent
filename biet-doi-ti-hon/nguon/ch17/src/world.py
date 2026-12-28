from pathlib import Path
import sys
ch=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ch.parent/'tools/blender'))
from journey import make
make(ch)
