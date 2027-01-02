# Bàn giao: Cốm và Chuyến Du Hành Trái Đất (`traidat`, 30 chương)
Cập nhật 2027-01-02. Boss duyệt chương mẫu: "Làm tiếp 29 chương" (2026-12-31 22:07). Trước đó: "Bạn sửa luôn đi", "Phải làm cho nó khác mỗi chương", cài gói: "Cài cho cả ba truyện".

## Đang ở đâu
- **Cập nhật 2027-01-02 (mới nhất): DỪNG theo lời Boss "Cái nào đang lở dở cho xong đi rồi dừng".** Chương 1 đến 10 ĐẠT theo lệnh kiểm mới, có biên bản, đã mở trong mục lục. Chương 11 đến 30 chưa dựng, mới có `loi.js`, kế hoạch và bảng bối cảnh đã đạt. Các dòng bên dưới là lịch sử.
- **Làm tiếp ở phiên mới**: chạy `tools/cai-may.sh` (Blender, Chromium), chép `nguon/` về `/home/user/book`, chép `truyen-cu/03-du-hanh-trai-dat/phim/` vào `/home/user/book/phim` (không đẩy phim lên lại), rồi làm từ chương 11 theo `nguon/MOT-CHUONG.md`, mỗi chương một subagent, tối đa 3 chương một lúc.
- `luu-repo.sh NN …` chép chương từ book sang repo; `day.sh "11 12" "1 2 … 12" "lời commit"` chép, mở mục lục, tự kiểm, đẩy `main` rồi xem kết quả GitHub (sửa dòng Claude-Session cho đúng phiên). Hai file này để ở `/home/user`.
- **Chỗ hay hỏng**: khung `focus` của trò chơi đặt gần quá thì phụ đề che nửa người, đã gặp ở chương 1, 5, 7, 9, 10. Lệnh kiểm không bắt được, phải tự nhìn ảnh.
- **Chưa hoàn hảo, biết mà giữ**: ch08 s4b3, s5b6 màn tròn bị cắt mép phải, `world.glb` chỉ còn dư 4 KB; ch09 s4b8 suối bột đá nhạt; ch10 s3b5 Lịch Nhỏ nói ngoài khung, s4b3 sứa cụt đầu.
- **Chưa làm**: thử iPhone thật, Safari; cập nhật link xem thử với chương 6 đến 10; đóng gói cho game.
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
