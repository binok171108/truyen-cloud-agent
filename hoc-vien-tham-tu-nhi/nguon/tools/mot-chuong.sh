#!/bin/bash
# tools/mot-chuong.sh NN — mọi thứ riêng của một chương: dòng kế hoạch (kèm 2 chương kề), lời đã khóa với mã, vai và id nhân vật
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
N=$1; cd "$ROOT"; n=$((10#$N))
echo "== Kế hoạch (Ch | Khu A | Khu B/C | Việc chính | Lời buộc)"
for k in $((n-1)) $n $((n+1)); do grep -E "^\| $k \|" loi/KE-HOACH.md | sed "s/^| $n |/| >>> $n |/" || true; done
echo "== Dáng riêng (chủ đề, lối | nét khu A | khu C | ánh sáng 5 trang)"
grep -E "^\| $n \|" loi/BOI-CANH.md || true
echo "== Tên trang cũ và nguồn kiến thức"
grep -E "^## Trang|^Nguồn kiến thức" "loi/cu/tn$N.md" | cut -c1-420 || true
echo "== Lời (mã · vai · chữ). l = câu chính, c = khi chạm, q = câu hỏi, ket = câu kết"
node --input-type=module -e "
import {LOI} from '$ROOT/ch$N/loi.js'; import {BAN} from '$ROOT/shared/setup.js';
for (const [k,t] of Object.entries(LOI.chu)) console.log(k,'·',t[1],'·',t[2]);
console.log('đáp án đúng:',JSON.stringify(LOI.dung));
const v=[...new Set(Object.values(LOI.chu).map(t=>t[0]))];
console.log('== vai -> cast:',v.filter(x=>!['ke','be','chung','com','sao','kinhlup'].includes(x)).map(x=>x+(BAN[x]?' (cao '+BAN[x][1]+' m)':' (?)')).join(', ')||'chỉ 3 bạn có sẵn');"
