# Cốm và Tấm Bản Đồ Kỳ Thú (bản làm lại)

Truyện 3D tương tác 10 chương cho game Cốm's world, mã `com`. Làm lại từ `truyen-cu/01-tam-ban-do-ky-thu` theo kiểu hình mới. **Đủ 10 chương, chương nào cũng chơi được từ đầu tới cuối.** Truyện cũ giữ nguyên. Mọi tệp ở đây đã giải nén sẵn.

Cốm nhận một tấm bản đồ trắng. Mỗi lần Cốm giúp một người bạn, bản đồ tự vẽ thêm một nơi mới, kèm một ngôi sao bút chì bé xíu. Ai vẽ thì tới chương 10 mới biết.

| Đường dẫn | Bên trong | Đọc trước |
|---|---|---|
| `game/com/` | Bản đưa vào game: mục lục, 10 chương, bảng câu | [README-TICH-HOP.md](README-TICH-HOP.md) |
| `nhan-vat/` | Mô hình 3D của 26 bạn (GLB) | [NHAN-VAT.md](NHAN-VAT.md) |
| `nguon/` | Bản nguồn để sửa chương | [HUONG-DAN-SUA.md](nguon/HUONG-DAN-SUA.md) |
| `loi-thoai.csv` | Toàn bộ lời để đọc và soát, mở bằng Excel | mục "Lời" bên dưới |
| `DA-SUA-SO-VOI-BAN-CU.md` | Từng chương khác gì bản cũ, bảng câu đổi tên bạn | |
| `BAN-GIAO.md` | Việc đã làm, kết quả kiểm, chỗ chưa chắc | |

## Mở thử
Phải mở qua http, bấm đúp vào tệp thì không chạy.

```
cd game/com
python3 -m http.server 8080
```

- Mục lục: `http://localhost:8080/`
- Vào thẳng chương 7: `http://localhost:8080/#chuong-7`
- Mở riêng một chương: `http://localhost:8080/ch07/index.html`

## Đưa vào game
1. Chép thư mục `game/com/`, chỉ cần thư mục này.
2. Làm theo `README-TICH-HOP.md`.
3. Sửa nội dung thì sửa trong `nguon/` rồi xuất lại, không sửa thẳng trong `game/`.

## Lời
- 775 chuỗi, giữ đúng từng ký tự như truyện cũ để dùng lại giọng đang có, trừ 87 chuỗi có tên nhân vật của hãng khác. Trong đó 73 chuỗi đã có giọng trong game, giọng cũ vẫn đọc tên cũ.
- Bảng trước, sau của 87 chuỗi: `DA-SUA-SO-VOI-BAN-CU.md`.

## Còn phải làm ở máy
- Điền mã bản đồ, trò chơi, phần thưởng trong `book-index.json`. Đang để trống, **cần kiểm local**.
- Thử trên iPhone thật.
- Chạy biên lai kiểm định của Story Kit v9, vì bước này cần WebKit và card đồ họa thật.

## Lưu ý về `nguon/`
- `nguon/hooks/` và `nguon/.claude/` là phần khóa của Story Kit v9, có trong bảng mã kiểm `qa/engine-hashes.json`. Đừng xóa hay sửa, thiếu là bước kiểm định báo lỗi.
- Tệp trung gian khi dựng mô hình đã bỏ cho nhẹ, không ảnh hưởng tới truyện.
