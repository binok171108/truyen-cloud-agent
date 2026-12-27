#!/bin/bash
# tools/build.sh NN [world|props|cast ...]  — Blender sources in chNN/src -> small GLBs in chNN/models
N=$1; shift; D=/home/user/book/ch$N; cd $D/src; mkdir -p _raw/props _raw/cast ../models/props ../models/cast ../textures; W=${@:-world props cast}
for t in $W; do [ -f $t.py ] && { a=""; [ "$t" = world ] && [ -n "$NOBAKE" ] && a=nobake; /home/user/book/tools/slot.sh bpy311 $t.py $a > _raw/$t.log 2>&1 & } ; done; wait
[ -f ../world.json ] && [[ " $W " == *" world "* ]] && python3 ../../tools/qa/solidmap.py -- fix $N   # boxes for the way-finder
[ -f ../world.json ] && [[ " $W " == *" world "* ]] && bpy311 ../../tools/qa/comat.py fix $N   # no grass through paving and floors
grep -hE "^WORLD|Error|Traceback|NameError" _raw/*.log
python3 - $D <<'P'
import sys,os,glob; sys.path.insert(0,'/home/user/book/tools/blender'); import quantize; D=sys.argv[1]
for s in ('props','cast'):
    for f in sorted(glob.glob(f'{D}/src/_raw/{s}/*.glb')):
        o=f'{D}/models/{s}/'+os.path.basename(f)
        if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(f): quantize.run(f,o); print(s,os.path.basename(f),os.path.getsize(o)//1024,'KB')
P
