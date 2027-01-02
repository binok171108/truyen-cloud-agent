# Bàn giao: Cốm và Chuyến Du Hành Trái Đất (`traidat`, 30 chương)
Cập nhật 2027-01-01. Boss duyệt chương mẫu: "Làm tiếp 29 chương" (2026-12-31 22:07). Trước đó: "Bạn sửa luôn đi", "Phải làm cho nó khác mỗi chương", cài gói: "Cài cho cả ba truyện".

## Đang ở đâu
- **Cập nhật 2027-01-02 (mới nhất)**: đã lắp bộ khung mới (`quy-trinh.json`, `loi/BANG-BOI-CANH.json` đủ 30 chương, `tools/kiem-chuong.mjs`). **Chương 2, 3, 4, 5, 6 ĐẠT theo lệnh kiểm mới, có biên bản.** Chương 1 đạt phần máy, vừa sửa khung s3b9 nên đang kiểm lại, tạm tắt trong mục lục. Chương 7 đến 10 đang hoàn thiện, bản trong repo vẫn là bản cũ. Chương 11 đến 30 chưa dựng. Các dòng bên dưới là lịch sử.
- Lệnh thêm: `loi/tu-lam.py NN ten "lý do"` khai món tự nặn vào bảng; `loi/ghep.sh NN` ghép ảnh để soi; `node loi/tra-loi.mjs NN tra-loi.json` điền câu soi hình.
- **DỪNG từ 2027-01-02 15:13** theo lời Boss: "Commit và gộp tất cả liên quan truyện đang làm lên repo xong dừng tất cả task". Chỉ làm tiếp khi Boss bảo.
- **Chương 7 gần xong, chưa xong**: đủ world (đã nướng, 1120 KB), props, kịch bản. Lời, đường đi, play, runs, pairs, poke, nho, câu chạm, webgpu đều 0 lỗi lúc 11:59, nhưng sau đó còn sửa và chụp lại lúc 12:02 nên phải chạy lại. Còn: bài làm tay ở 3 cỡ màn hình (tay, tay2, doc) dừng giữa chừng, xem lại vì sao; quay, che, tay-soat; bảng màu; ảnh bìa `textures/poster.webp` chưa có.
- **Chương 8 là bản nháp đầu**: có props, world, kịch bản và đã chụp một lượt đủ câu, chưa soi, chưa sửa, chưa kiểm, chưa có ảnh bìa.
- Xong bảng kế hoạch 30 chương (`KE-HOACH.md`, `BOI-CANH.md`) và **chương mẫu 3** (Trái Đất nóng như lửa). Boss đã duyệt, đang làm 29 chương, mỗi chương một subagent. CHƯƠNG ĐÃ XONG: 1, 2, 3, 4, 5, 6.
- Link xem thử riêng của truyện này (chương 1 đến 5, có phim chương 4) không ghi ở đây vì repo công khai.
- Đã lên GitHub dạng dở dang, thư mục `com-va-chuyen-du-hanh-trai-dat/`. Khi làm tiếp: chép `nguon/` về `/home/user/book`, thư mục `huong-dan/` lấy ở gốc repo. Theo `AGENTS.md` mới thì sáu chương đã xong vẫn thiếu `quy-trinh.json`, `loi/BANG-BOI-CANH.json` và biên bản `chNN/qa/`.

## Thư mục
- `nguon/`: nguồn mới (chép về `/home/user/book` để chạy, công cụ ghi cứng đường dẫn đó). `loi/DO-CHUNG.md`: đồ và động tác chung, đọc trước khi viết chương.
- Bản Gemini cũ không đẩy lên đây, chỉ để so. Truyện gốc và 22 phim: `truyen-cu/03-du-hanh-trai-dat/`.
- `anh/chuong-3-truoc-va-sau.jpg`.

## Số đo chương 3
Lời 60 câu khớp từng ký tự · walks 0 · runs, play, pairs calm và fast 0 xuyên 0 lồng · poke 0 · nho 0 · 12/12 câu chạm · quay nhảy 0 · bảng màu 4 cảnh ok · 74 lệnh vẽ cao nhất · world 1014 KB · tải 2,2 MB · mở được bằng WebGPU trên máy cloud · chưa thử iPhone thật.

## Việc còn lại
1. (xong) Boss duyệt chương mẫu.
2. Phần phát phim ĐÃ XONG (`shared/phim.js`, tự gắn theo trang; phim đặt ở `../phim/`). Khi đăng link: thử đưa 22 phim lên cùng trang.
3. 29 chương, mỗi chương một subagent mới: `MOT-CHUONG.md` + dòng kế hoạch + `DO-CHUNG.md`, mẫu là `nguon/ch03`. Sau mỗi chương chép về `nguon/`.
4. Kiểm cả bộ (`CHUNG.md` mục 1, 7), cập nhật đúng link cũ, đẩy GitHub.

## Quy trình mỗi chương
Một subagent mới với lời giao ngắn (chương NN, đọc MOT-CHUONG.md, giới hạn ghi trong chNN) → xem /tmp/NN.jpg → `luu.sh NN` → sửa dòng CHƯƠNG ĐÃ XONG. Khoảng 5 đến 8 chương thì `goi.sh pub-N "1 2 …"` rồi đăng đúng slug, `xem-thu.mjs … xong`, `luu.sh`. Hai file .sh này để ở /home/user.

## Bẫy riêng
- Đăng file phải nằm dưới `/home/user` (`cp -r /tmp/pub /home/user/pub-td`), không đăng được từ `/tmp`.
- Đường ghi `LD_LIBRARY_PATH=/tmp` làm hỏng `bpy311`: để riêng cho bước chụp hình.
