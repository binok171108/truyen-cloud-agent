# Cốm và Kho Báu Chữ Nghĩa (bản làm lại)

Truyện tương tác 30 chương về thành ngữ cho game Cốm's world, làm lại từ `truyen-cu/10-kho-bau-chu-nghia` theo kiểu hình mới. Truyện cũ giữ nguyên. Mọi tệp ở đây đã giải nén sẵn.

| Thư mục | Bên trong | Đọc trước |
|---|---|---|
| `game/chunghia/` | Bản đưa vào game: mục lục, 30 chương, bảng câu kèm mã gốc | [README-TICH-HOP.md](game/chunghia/README-TICH-HOP.md) |
| `nhan-vat/` | 27 nhân vật và 5 con vật mẫu mới (GLB) | [NHAN-VAT.md](nhan-vat/NHAN-VAT.md) |
| `nguon/` | Bản nguồn để sửa chương | [MOT-CHUONG.md](nguon/MOT-CHUONG.md) |

## Bắt đầu từ đâu
1. Đưa truyện vào game: làm theo `game/chunghia/README-TICH-HOP.md`. Chỉ cần chép thư mục `game/chunghia/`.
2. Khác gì truyện cũ: xem `game/chunghia/DA-SUA-SO-VOI-BAN-CU.md`. Lời giữ đúng từng ký tự, trừ 81 chuỗi có tên nhân vật đã đổi.
3. Sửa nội dung một chương: sửa trong `nguon/`, không sửa thẳng trong `game/`.

## Còn thiếu
- Mã bản đồ, trò chơi và phần thưởng trong `book-index.json` để trống, game điền theo mã đang có.
- Chưa có biên lai kiểm định v9 cho các chương, vì bước này cần WebKit và card đồ họa thật.
- Chưa thử trên iPhone thật.

## Lưu ý về `nguon/`
- `nguon/.claude/` và `nguon/hooks/` là một phần của Story Kit v9. Khi mở Claude Code ngay trong `nguon/`, các hook này chặn sửa `engine/`, `qa/`, `hooks/` và đòi biên lai kiểm định trước khi kết thúc. Mở ở gốc repo thì chúng không tự chạy.
- Ảnh kiểm tra và tệp trung gian khi dựng mô hình đã bỏ bớt cho nhẹ, không ảnh hưởng tới truyện.
