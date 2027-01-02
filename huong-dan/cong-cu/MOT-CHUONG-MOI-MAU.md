# Làm một chương của truyện mới, từ đầu tới lúc `ĐẠT`
Truyện "{TEN}", {SO} chương, 3D cho bé 5 đến 8 tuổi, iPhone cầm ngang. Bạn làm trọn MỘT chương NN, tự soi, tự sửa, không hỏi ai.

**Xong nghĩa là `node tools/kiem-chuong.mjs NN soi` in `chNN: ĐẠT`.** Chỉ ghi trong `/home/user/book/chNN/` và `/tmp/NN_*`. Không sửa `shared/ tools/ engine/ qa/`, không cài gói, không đăng, không đẩy. Lệnh kiểm báo oan thì ghi vào báo cáo, đừng dời hay đổi tên file để né.

## 1. Đọc, đúng thứ tự, không đọc thêm
1. `AGENTS.md` mục Cấm; dòng của chương mình trong `loi/BANG-BOI-CANH.json` và `PLAN.md`.
2. Kịch bản mẫu của truyện mới: `REPO/doi-cuu-ho-dong-vat-cua-vet-loa-phong-thanh/nguon/ch02/chapter-script.js` (cách ghi `voice`, `speaker`, `text`, `do`, `focus`, `interactive`). Kịch bản của Kho Báu Chữ Nghĩa có `goc:` là kiểu truyện cũ khóa lời, không dùng ở đây.
3. Dựng cảnh: `REPO/huong-dan/chuong-mau/world.py` và `canh.jpg`; tên cây, đồ: `huong-dan/kho/KHO.md`.
4. Nặn đồ riêng: `src/props.py` cũng của chương 2 truyện Vẹt, và `KHO.md` mục 3.
5. Tra khi cần: `GUIDE.md` (đủ mọi lệnh), `AGENT.md` (bài học từng đợt), `huong-dan/THE-GIOI.md` (chỗ đứng, máy quay), `huong-dan/BANG-MAU.md`. Hai file đầu viết cho truyện Vẹt: bỏ qua Xe Tin, Ống Nhòm, kiểm lâm, `docs/look`.

## 2. Viết
| File | Nhớ |
|---|---|
| `chapter-script.js` | 4 cảnh: đoán sai (a), đi xem tận nơi (b), mô hình lớn cho thấy vì sao (c), sửa lại cho đúng (a, ánh sáng khác). Mỗi câu tối đa 34 chữ. Mỗi câu có người đi, vật động, hoặc cận cảnh đúng thứ đang nói. Người đang nói phải nằm trong khung |
| `src/world.py` | `from kho import *`, `mo(W)`. Mỗi khu có `W.mark(…)` đúng tên trong bảng. Bắt buộc có `W.mark('gia', x, 0, z)`: chỗ đặt bảng đoán sai, mọi chương đều hiện |
| `src/props.py` | món có trong kho thì `cp huong-dan/kho/do-vat/<tên>.glb chNN/models/props/`; chỉ nặn món riêng |
| `src/pages.py` | `from bangtin import *`: vẽ hai ảnh `textures/kinh-mo.webp` (điều đoán sai) và `kinh-ro.webp` (điều đúng). Mẫu: cùng chương 2 truyện Vẹt |
| `src/cast.py`, `src/animals.py` | chỉ khi chương có người hay con vật riêng |

Trò chơi: ít nhất 2 kiểu, mỗi trò dời, mở, xoay, đổ đầy một vật thật. Kiểu có sẵn: `spin hold swipe slider drag tap button pick soi tin erase quiz path`. `tap` cần `targets: [{ id, at, do: […] }]`, chữ gợi ý là `hint`.

## 3. Dựng và kiểm
```bash
tools/build.sh NN world props                  # thêm cast, animals nếu có. Thêm NOBAKE=1 ở đầu khi còn thử bố cục
(cd chNN/src && bpy311 pages.py)               # hai ảnh của bảng đoán sai
node tools/mkindex.mjs NN
node tools/kiem-chuong.mjs NN giay             # vài giây, chạy sau mỗi lần sửa
nohup node tools/kiem-chuong.mjs NN > /tmp/NN_kiem.txt 2>&1 &     # trọn chương, 2 đến 6 phút, tự chụp ảnh bìa và mọi câu
tools/qa/look.sh NN "s2b1,s2b2"                # chụp lại vài câu khi đang sửa: /tmp/shots/chNN/
```
Lần chạy trọn cuối phải dùng bản đã nướng bóng (không `NOBAKE`). Các lệnh lẻ khác trong `GUIDE.md`, `CHUNG.md` chỉ để tìm chỗ hỏng cho nhanh, lệnh trên đã gồm cả.

Máy đạt rồi vẫn còn lỗi máy không thấy: đồ đâm xuyên nhau, người nói bị cắt, món quan trọng nằm sau phụ đề. Mở `/tmp/NN.jpg` và từng ảnh ghi trong `chNN/qa/soi-hinh.json`, sửa, rồi mới trả lời và chạy `node tools/kiem-chuong.mjs NN soi`.

## 4. Báo cáo, tối đa 8 dòng
Dòng cuối của `kiem-chuong.mjs NN soi`, chép nguyên · bối cảnh a, b, c · trò chơi và vật nào đổi · chỗ chưa vừa ý · lỗi phần chung nếu có.
