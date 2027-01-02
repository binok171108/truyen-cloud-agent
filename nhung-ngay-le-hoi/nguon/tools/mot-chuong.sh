#!/bin/bash
# tools/mot-chuong.sh NN — mọi thứ riêng của một chương: dòng kế hoạch (kèm 2 chương kề), lời đã khóa với mã, câu ghép, vai và id nhân vật
N=$1; cd /home/user/book; n=$((10#$N))
echo "== Kế hoạch (Ch | Khu A trang 1-3 | Khu B trang 4 | Việc chính | Lời buộc)"; for k in $((n-1)) $n $((n+1)); do grep -E "^\| $k \|" loi/KE-HOACH.md | sed "s/^| $n |/| >>> $n |/"; done
echo "== Dáng riêng (chủ đề, lối | nét khu A | khu C | ánh sáng 5 trang | giá sách)"; grep -E "^\| $n \|" loi/BOI-CANH.md
echo "== Câu ghép trang 5"; node -e "const c=JSON.parse(require('fs').readFileSync('loi/cau-ghep.json'));for(const k in c)if(k.startsWith('$N'))console.log(k,JSON.stringify(c[k]))"
echo "== Tên trang cũ và nghĩa"; grep -E "^## Trang|^Nguồn kiến thức" loi/cu/lh$N.md | cut -c1-420
echo "== Lời (mã · vai · chữ). l = câu chính, c = khi chạm, v = lời của trò chơi, d = câu đố"; node --input-type=module -e "
import {LOI} from '/home/user/book/ch$N/loi.js'; import {BAN} from '/home/user/book/shared/setup.js'; for(const [k,t] of Object.entries(LOI.chu)) console.log(k,'·',t[1],'·',t[2]);
console.log('đáp án đúng:',JSON.stringify(LOI.dung)); const v=[...new Set(Object.values(LOI.chu).map(t=>t[0]))]; console.log('== vai -> cast:',v.filter(x=>!['ke','be','chung','com','sao','butlong','baccu'].includes(x)).map(x=>x+(BAN[x]?' (cao '+BAN[x][1]+' m)':' (?)')).join(', ')||'chỉ 4 bạn có sẵn');"
