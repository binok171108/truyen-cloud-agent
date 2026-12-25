# Kho Báu Phát Minh Của Gấu Trúc Mơ Màng

Truyện tương tác 41 chương cho game Cốm's world. Mọi tệp ở đây đã giải nén sẵn, mở đọc thẳng được.

| Thư mục | Bên trong | Đọc trước |
|---|---|---|
| `game/phatminh/` | Bản đưa vào game: mục lục, 41 chương, danh sách câu thu giọng đọc | [README-TICH-HOP.md](game/phatminh/README-TICH-HOP.md) |
| `thiet-ke-phan-thuong/` | Thiết kế và ảnh mẫu của 10 phần thưởng | [DOC-TRUOC.md](thiet-ke-phan-thuong/DOC-TRUOC.md) |
| `nguon/` | Bản nguồn để sửa chương và chạy kiểm định Story Kit v9 | [README_AGENT.md](nguon/README_AGENT.md), [GUIDE.md](nguon/GUIDE.md) |

## Bắt đầu từ đâu

1. Đưa truyện vào game: làm theo `game/phatminh/README-TICH-HOP.md`. Chỉ cần chép thư mục `game/phatminh/`.
2. Dựng phần thưởng: đọc `thiet-ke-phan-thuong/DOC-TRUOC.md`, rồi `thiet-ke.md` trong thư mục của từng món.
3. Sửa nội dung một chương: sửa trong `nguon/`, không sửa thẳng trong `game/`.

## Còn thiếu

- 10 phần thưởng mới có thiết kế và ảnh mẫu, chưa có mô hình 3D và chưa có mã trong game.
- Chưa có tệp giọng đọc. Danh sách 1062 câu ở `game/phatminh/tts/`.
- Mã bản đồ, trò chơi và phần thưởng trong `book-index.json` còn trống, game điền.
- Chưa có biên lai kiểm định v9 cho các chương, vì bước này cần WebKit.

## Lưu ý về `nguon/`

- Thư mục `nguon/.claude/` và `nguon/hooks/` là một phần của Story Kit v9. Khi mở Claude Code ngay trong `nguon/`, các hook này chặn sửa `engine/`, `qa/`, `hooks/` và đòi biên lai kiểm định trước khi kết thúc. Mở ở gốc repo thì chúng không tự chạy.
- Ảnh kiểm tra trong `docs/look` đã bỏ bớt cho nhẹ, không ảnh hưởng tới truyện.
