# Cốm và Chuyến Du Hành Trái Đất (mã `traidat`): đang dở, tạm dừng

Bản làm lại kiểu 3D mới của `truyen-cu/03-du-hanh-trai-dat/`, lời giữ đúng từng ký tự. Dừng ngày 02/01/2027, **mới xong 6 trên 30 chương, chưa đưa vào game được**.

| Chương | Tình trạng | Còn thiếu |
|---|---|---|
| 1, 2, 3, 4, 5, 6 | Xong, đã qua các bước kiểm cũ | Biên bản theo lệnh kiểm mới, chạy thử trên iPhone thật |
| 7 | Dở, gần xong | Chạy lại các bước kiểm sau lần sửa cuối; phần chơi bằng tay dừng giữa chừng chưa rõ vì sao; kiểm máy quay, che khuất và tay; màu cảnh 4 còn trượt; ảnh bìa |
| 8 | Bản nháp đầu | Soi hình, sửa, kiểm toàn bộ, ảnh bìa |
| 9 đến 30 | Chưa dựng | Mới có file lời `loi.js` và dòng kế hoạch |

Cả truyện chưa có bản đóng gói cho game. Mục lục `nguon/book-index.json` đang mở chương 1 đến 5, chương 6 chưa bật.

## Thư mục
- `BAN-GIAO.md`: đọc trước khi làm tiếp.
- `nguon/`: nguồn. Chép về `/home/user/book` rồi chép thêm `huong-dan/` ở gốc repo vào đó.
- `nguon/loi/`: lời khóa, `KE-HOACH.md` và `BOI-CANH.md` (30 chương), `DO-CHUNG.md` (đồ dùng chung, bẫy đã gặp).
- `nguon/MOT-CHUONG.md`: cách làm một chương. `luu.sh`, `goi.sh`: lệnh lưu và đóng bản xem thử.
- `anh/`: chương 3 trước và sau.

22 phim không chép lại: lấy ở `truyen-cu/03-du-hanh-trai-dat/phim/`, đặt vào `phim/` cạnh các chương.

Bản này chưa chạy lệnh kiểm mới trong `AGENTS.md` (`tools/kiem-chuong.mjs`), nên chưa có `quy-trinh.json`, bảng bối cảnh và biên bản.
