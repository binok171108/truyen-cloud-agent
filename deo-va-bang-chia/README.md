# Cốm và Dẻo: Bảng Chia Cười Lăn Lộn (bản làm lại)

Truyện 3D tương tác 17 chương về bảng chia 1 đến 10 cho game Cốm's world, mã `cuuchia`. Làm lại từ `truyen-cu/07-deo-va-bang-chia` theo kiểu hình mới. Truyện cũ giữ nguyên. Mọi tệp ở đây đã giải nén sẵn.

Dẻo em làm Vua Tí Hon, mỗi chương ra một luật có lợi cho mình, rồi luật quay lại làm khổ Vua; muốn thoát thì phải chia cho đúng. Hễ thừa ra một món là món ấy biến mất: đó là bí mật của Bé Dư, nối từ chương 1 tới chương 17.

| Đường dẫn | Bên trong | Đọc trước |
|---|---|---|
| `game/cuuchia/` | Bản đưa vào game: mục lục, 17 chương, bảng câu | [README-TICH-HOP.md](README-TICH-HOP.md) |
| `nhan-vat/` | Mô hình 3D của các bạn và các con vật (GLB) | [NHAN-VAT.md](NHAN-VAT.md) |
| `nguon/` | Bản nguồn để sửa chương | [HUONG-DAN-SUA.md](nguon/HUONG-DAN-SUA.md) |
| `loi-thoai.csv` | Toàn bộ lời để đọc và soát, mở bằng Excel | mục "Lời" bên dưới |
| `DA-SUA-SO-VOI-BAN-CU.md` | Từng chương khác gì bản cũ, bảng đổi tên bạn | |

## Mở thử
Phải mở qua http, bấm đúp vào tệp thì không chạy.

```
cd game/cuuchia
python3 -m http.server 8080
```

- Mục lục: `http://localhost:8080/`
- Vào thẳng chương 7: `http://localhost:8080/#chuong-7`
- Mở riêng một chương: `http://localhost:8080/ch07/index.html`

## Đưa vào game
1. Chép thư mục `game/cuuchia/`, chỉ cần thư mục này.
2. Làm theo `README-TICH-HOP.md`.
3. Sửa nội dung thì sửa trong `nguon/` rồi xuất lại, không sửa thẳng trong `game/`.

## Khác bản cũ ở đâu
- **Lời viết lại toàn bộ**: 1.395 chuỗi thay cho 2.676. Trong đó 987 câu truyện (cũ 1.649) và 68 câu đố (cũ 174).
- Tên 17 chương, thứ tự chương và bảng chia của mỗi chương giữ như cũ.
- Chương 1 đến 10: mỗi chương có đủ mười phép của bảng mình, từng phép gắn với một việc xảy ra trong chuyện. Chương 16 ôn 41 phép của cả mười bảng.
- Mỗi chương một câu chuyện và một kiểu chơi khác nhau, không còn xếp sẵn đồ ra rồi chia.
- Mười bạn có tên mới và dáng mới, thêm một bạn mới là Bé Dư.
- Bản cũ vẫn nguyên ở `truyen-cu/07-deo-va-bang-chia`.

## Lời
- `loi-thoai.csv`: mỗi chuỗi một dòng, kèm phép tính hiện trên màn hình và loại chuỗi (câu truyện, câu hỏi, đáp án đúng, đáp án sai, gợi ý, lời khen). Dùng để đọc và soát.
- `game/cuuchia/tts/tts-lines.csv`: cùng những chuỗi ấy, kèm mã `id` và tên tệp tiếng. Dùng cho máy.

## Còn phải làm ở máy
- Điền mã bản đồ, trò chơi, phần thưởng trong `book-index.json`. Đang để trống, **cần kiểm local**.
- Thử trên iPhone thật.
- Chạy biên lai kiểm định của Story Kit v9, vì bước này cần WebKit và card đồ họa thật.

## Lưu ý về `nguon/`
- `nguon/hooks/` và `nguon/.claude/` là phần khóa của Story Kit v9, có trong bảng mã kiểm `qa/engine-hashes.json`. Đừng xóa hay sửa, thiếu là bước kiểm định báo lỗi.
- Tệp trung gian khi dựng mô hình đã bỏ cho nhẹ, không ảnh hưởng tới truyện.
