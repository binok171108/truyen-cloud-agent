#!/bin/bash
# tools/qa/playall.sh NN  — the whole chapter played by touch, two halves side by side (scenes 1-2, 3-4)
N=$1; export NODE_PATH=/opt/node-tools/node_modules; cd /home/user/book; rm -rf /tmp/play/ch$N
for r in 1-2 3-3 4-4; do tools/slot.sh timeout 420 node tools/qa/play.mjs $N /tmp/play/ch$N 844x390 $r > /tmp/play_$N.$r 2>&1 & done; wait; cat /tmp/play_$N.?-? | cut -c1-240
bpy311 tools/sheet.py /tmp/play_$N.jpg 4 640x296 /tmp/play/ch$N/*.jpg
