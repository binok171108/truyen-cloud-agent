#!/bin/bash
# tools/pubcheck.sh "n n n" "n,n"  — index, lines, packs, touch test of the new chapters; prints the changed files
cd /home/user/book; node tools/mkbook.mjs $1 && for i in ${2//,/ }; do node tools/mkindex.mjs $(printf %02d $i); done; node tools/tts.mjs; rm -rf _pub; node tools/mkpub.mjs _pub | grep -v "^ch" | head -4; NODE_PATH=/opt/node-tools/node_modules timeout 170 node tools/qa/booktap.mjs _pub $2 2>&1 | tail -9; node tools/pubdiff.mjs _pub
