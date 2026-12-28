#!/bin/bash
BOOK=$(cd "$(dirname "$0")/.." && pwd)
export PATH="$BOOK/tools/bin:$PATH"
# tools/kiem.sh NN [nhanh|du]  — chạy các bài kiểm của một chương, chỉ in kết quả gọn. nhanh ≈ 1,5 phút: lời, đường đi, chơi thử, lồng nhau. du ≈ 4 phút: thêm chạy cả chương, đồ đâm người, đồ nhỏ dưới chân, làm tay, ba cỡ màn hình, WebGPU
N=$1; M=${2:-nhanh}; export LD_LIBRARY_PATH=/tmp NODE_PATH=${NODE_PATH:-/opt/node-tools/node_modules}; cd $BOOK; L=/tmp/kiem$N; mkdir -p $L; rm -f $L/*.log
run() { local name=$1; shift; (tools/slot.sh timeout 170 "$@" > $L/$name.log 2>&1; echo "exit $?" >> $L/$name.log) & }
node tools/tts.mjs $N > /dev/null 2>&1; CH=$N node tools/kiem-loi.mjs loi/khoa-loi.json . loi/doi-ten.json > $L/loi.txt 2>&1; echo "LỜI: $(head -1 $L/loi.txt)"; grep -A2 "ct$N\|ch$N" $L/loi.txt | head -8
node tools/qa/trinh-bay.mjs $N 2>&1 | tail -8
echo "ĐƯỜNG ĐI: $(node tools/qa/walks.mjs $N 2>&1 | tail -1 | cut -c1-200)"
run choi node tools/qa/play.mjs $N; run long-cham node tools/qa/pairs.mjs $N calm; run long-nhanh node tools/qa/pairs.mjs $N fast
if [ $M = du ]; then run dam node tools/qa/poke.mjs $N; run chay node tools/qa/runs.mjs $N; run nho node tools/qa/nho.mjs $N; run tay node tools/qa/thu.mjs $N 844x390 tro; run cham node tools/qa/thu.mjs $N 844x390 cham; run tay2 node tools/qa/thu.mjs $N 844x340 tro; run doc node tools/qa/thu.mjs $N 390x844 tro; run webgpu node tools/qa/webgpu.mjs $N; fi; wait
for f in $L/*.log; do b=$(basename $f .log); echo "$b: $(grep -E "INSIDE|STUCK|spot |THROUGH|NOT_DONE|PAD_OUT|NO_PAD|SKIPPED|! |ERR|MISSING|near passes|spots|inside|heard|no errors|errors so far" $f | sort -u | tail -7 | cut -c1-230 | paste -sd'~' | sed 's/~/\n   /g')"; grep -q "exit 0" $f || echo "   >> $b dừng giữa chừng: $(tail -2 $f | cut -c1-160 | paste -sd' ')"; done
ls -l ch$N/models/world.glb | awk '{printf "WORLD %d KB (trần 1780)\n",$5/1024}'; grep -h "^WORLD" ch$N/src/_raw/world.log | grep -q "lm None" && echo "   >> world CHƯA nướng bóng: chạy tools/build.sh $N world"
