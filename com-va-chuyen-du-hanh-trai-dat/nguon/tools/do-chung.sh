#!/bin/bash
# tools/do-chung.sh [ten1,ten2]  — dựng đồ chung (tools/blender/props_traidat.py) và nén vào shared/models/props
cd /home/user/book; bpy311 tools/blender/props_traidat.py ${1:+-- $1} 2>&1 | grep -E "PROP|Error|Trace"
python3 - <<'P'
import sys,glob,os; sys.path.insert(0,'/home/user/book/tools/blender'); import quantize
for f in glob.glob('/tmp/tdraw/*.glb'):
    o='shared/models/props/'+os.path.basename(f)
    if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(f): quantize.run(f,o); print(os.path.basename(f),os.path.getsize(o)//1024,'KB')
P
