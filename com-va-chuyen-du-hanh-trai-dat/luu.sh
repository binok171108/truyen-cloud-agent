#!/bin/bash
# luu.sh [NN …] — chép nguồn về thư mục chung (phần dùng chung + các chương đã cho)
D=/mnt/project-files/du-hanh-trai-dat/nguon; cd /home/user/book; L=$(ls -A | grep -vE '^ch[0-9]{2}$|^phim$'); for n in "$@"; do L="$L ch$n"; done
tar cf - --exclude=_raw --exclude='*.raw.glb' --exclude=__pycache__ $L | (cd $D && tar xf -); echo "đã lưu: $*"
