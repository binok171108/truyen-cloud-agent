# Cốm và Những Ngày Lễ Hội (bản làm lại, ĐANG DỞ)

Truyện 3D tương tác 24 chương cho game Cốm's world, mã `lehoi`. Làm lại từ `truyen-cu/02-le-hoi-viet-nam` theo kiểu hình mới, truyện cũ giữ nguyên.

**Mới xong 1 trên 24 chương: chương 5, Rằm tháng Giêng.** 23 chương còn lại (1 đến 4, 6 đến 24) chưa dựng, trong thư mục chỉ có lời đã khóa (`loi.js`). Việc đang dừng từ 02/01/2027. Chưa đưa vào game được.

| Đường dẫn | Bên trong |
|---|---|
| [BAN-GIAO.md](BAN-GIAO.md) | Trạng thái và cách làm tiếp, đọc trước |
| `nguon/ch05/` | Chương mẫu. Số đo và bài học ở `NOTES.md` |
| `nguon/loi/KE-HOACH.md`, `nguon/loi/BOI-CANH.md` | Kế hoạch cảnh, trò, ánh sáng của cả 24 chương, không lặp |
| `nguon/loi/khoa-loi.csv`, `khoa-loi.json` | Toàn bộ lời đã khóa, 1.888 chuỗi |
| `nguon/loi/doi-ten.json` | 38 chuỗi đổi tên vì bản cũ dùng nhân vật của hãng khác |

Mở thử chương 5 (phải qua http):
```
cd nguon
python3 -m http.server 8080
```
rồi vào `http://localhost:8080/ch05/index.html`.
