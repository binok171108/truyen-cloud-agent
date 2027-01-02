#!/bin/bash
# luu-repo.sh NN … : chép phần chung và các chương đã cho từ /home/user/book sang repo
cd /home/user/book; L=$(ls -A | grep -vE '^ch[0-9]{2}$|^phim$|^huong-dan$|^\.claude$|^book-index\.json$'); for n in "$@"; do L="$L ch$n"; done
tar cf - --exclude=_raw --exclude='*.raw.glb' --exclude='*.blend' --exclude=__pycache__ --exclude=.published.json --exclude=node_modules $L | tar xf - -C /home/user/truyen-cloud-agent/com-va-chuyen-du-hanh-trai-dat/nguon
tar cf - --exclude=__pycache__ huong-dan/kho | tar xf - -C /home/user/truyen-cloud-agent/com-va-chuyen-du-hanh-trai-dat/nguon
