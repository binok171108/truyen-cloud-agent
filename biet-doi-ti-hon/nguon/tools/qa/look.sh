#!/bin/bash
BOOK=$(cd "$(dirname "$0")/../.." && pwd)
export PATH="$BOOK/tools/bin:$PATH"
# tools/qa/look.sh NN [beats]  — stills of all beats (4 browsers side by side), one contact sheet /tmp/NN.jpg, palette of the four first beats
N=$1; export LD_LIBRARY_PATH=/tmp; export NODE_PATH=${NODE_PATH:-/opt/node-tools/node_modules}; cd $BOOK; O=/tmp/shots/ch$N; mkdir -p $O
if [ -n "$2" ]; then L="$2"; else rm -f $O/*.jpg; L=$(node -e "import('$BOOK/ch$N/chapter-script.js').then(m=>console.log(m.CHAPTER_SCRIPT.scenes.map((s,i)=>s.beats.map((b,j)=>'s'+(i+1)+'b'+(j+1)).join(',')).join(' ')))"); fi
for g in $L; do tools/slot.sh timeout 100 node tools/qa/shots.mjs $N $O $g > /tmp/look_${N}_${g:0:4}.log 2>&1 & done; wait
for g in $L; do grep -hE "^s.b|ERR|!" /tmp/look_${N}_${g:0:4}.log; done
bpy311 tools/sheet.py /tmp/$N.jpg 4 400x185 $O/*.jpg; bpy311 tools/qa/pal.py $O/s?b1.jpg
[ -z "$2" ] && bpy311 tools/qa/mau.py $N   # màu đậm quá, tối quá, bạc quá
