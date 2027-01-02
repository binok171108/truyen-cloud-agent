# Cốm và Chuyến Du Hành Trái Đất (mã `traidat`): đang dở

Bản làm lại kiểu 3D mới của `truyen-cu/03-du-hanh-trai-dat/`, lời giữ đúng từng ký tự. Dừng ngày 02/01/2027, **mới có 8 trên 30 chương đạt lệnh kiểm mới, chưa đưa vào game được**.

| Chương | Tình trạng | Còn thiếu |
|---|---|---|
| 1 đến 7, 10 | Xong, `ĐẠT` theo lệnh kiểm mới, có biên bản | Chạy thử trên iPhone thật |
| 8 | Bản nháp đầu | Soi hình, sửa, kiểm toàn bộ, ảnh bìa |
| 9 đến 30 | Chưa dựng | Mới có file lời `loi.js` và dòng kế hoạch |

Cả truyện chưa có bản đóng gói cho game. Mục lục `nguon/book-index.json` đang mở các chương đã có biên bản.

## Thư mục
- `BAN-GIAO.md`: đọc trước khi làm tiếp.
- `nguon/`: nguồn. Chép về `/home/user/book` rồi chép thêm `huong-dan/` ở gốc repo vào đó.
- `nguon/loi/`: lời khóa, `KE-HOACH.md` và `BOI-CANH.md` (30 chương), `DO-CHUNG.md` (đồ dùng chung, bẫy đã gặp).
- `nguon/MOT-CHUONG.md`: cách làm một chương. `luu.sh`, `goi.sh`: lệnh lưu và đóng bản xem thử.
- `anh/`: chương 3 trước và sau.

22 phim không chép lại: lấy ở `truyen-cu/03-du-hanh-trai-dat/phim/`, đặt vào `phim/` cạnh các chương.

Bộ khung mới đã lắp: mỗi chương phải có `nguon/chNN/qa/bien-ban.json` mới được bật trong mục lục.
