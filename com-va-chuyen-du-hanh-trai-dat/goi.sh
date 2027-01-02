#!/bin/bash
# goi.sh THƯ-MỤC-MỚI "1 2 3 …" — đóng bản xem thử (kèm phim của các chương đã xong), soát, in các lượt đăng
O=/home/user/$1; L="$2"; [ -e "$O" ] && { echo "đã có $O"; exit 1; }; cd /home/user/book; export LD_LIBRARY_PATH=/tmp NODE_PATH=/opt/node-tools/node_modules
for n in $L; do node tools/mkindex.mjs $(printf %02d $n); done >/dev/null; node tools/mktrang.mjs; node tools/mkbook.mjs $L; node tools/tts.mjs | tail -1; node tools/mkpub.mjs $O | tail -2
node tools/qa/nang-chuong.mjs $O | tail -12; node tools/qa/sokhop.mjs $O . | tail -1
mkdir -p $O/phim; for f in $(node --input-type=module -e "import fs from 'node:fs'; const s=fs.readFileSync('shared/phim.js','utf8'); const P=eval('({'+s.split('const P = {')[1].split('\n};')[0].replace(/^.*\n/,'')+'})'); const L=new Set('$L'.split(' ').map(Number)); for(const [n,t] of Object.entries(P)) if(L.has(+n)) for(const v of Object.values(t)) console.log(v[0])"); do cp /home/user/truyen-cloud-agent/truyen-cu/03-du-hanh-trai-dat/phim/$f.mp4 $O/phim/; done; ls $O/phim
node tools/xem-thu.mjs $O
