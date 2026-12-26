# Đội Cứu Hộ Động Vật Của Vẹt Loa Phóng Thanh

Truyện tương tác 36 chương cho game Cốm's world, mã `dongvatla`. Mọi tệp ở đây đã giải nén sẵn, mở đọc thẳng được.

| Thư mục | Bên trong | Đọc trước |
|---|---|---|
| `game/dongvatla/` | Bản đưa vào game: mục lục và 36 chương | [README-TICH-HOP.md](game/dongvatla/README-TICH-HOP.md) |
| `thiet-ke-phan-thuong/` | Thiết kế và ảnh nhiều góc của 10 phần thưởng | [DANH-SACH-PHAN-THUONG.md](thiet-ke-phan-thuong/DANH-SACH-PHAN-THUONG.md) |
| `nguon/` | Bản nguồn để sửa chương và chạy kiểm định Story Kit v9 | [README_AGENT.md](nguon/README_AGENT.md), [GUIDE.md](nguon/GUIDE.md) |

## Bắt đầu từ đâu

1. Đưa truyện vào game: làm theo `game/dongvatla/README-TICH-HOP.md`. Chỉ cần chép thư mục `game/dongvatla/`. Để riêng với hai truyện kia, đừng gộp thư mục `shared/`.
2. Dựng phần thưởng: đọc `thiet-ke-phan-thuong/DANH-SACH-PHAN-THUONG.md`, rồi `thiet-ke.md` trong thư mục của từng món.
3. Sửa nội dung một chương: sửa trong `nguon/`, không sửa thẳng trong `game/`. Dựng lại bản game bằng `node tools/mkpub.mjs THƯ_MỤC_RA game`.
4. Xem đã đổi gì so với bản thiết kế: `nguon/DA-SUA-SO-VOI-THIET-KE.md`. Nguồn tra cứu từng con vật ở `nguon/facts/`.

## Còn thiếu

- 10 phần thưởng mới có thiết kế và ảnh, chưa có mô hình 3D và chưa có mã trong game.
- Mã bản đồ, trò chơi và phần thưởng trong `book-index.json` còn trống, game điền.
- Chưa có biên lai kiểm định v9 cho các chương, vì bước này cần WebKit và card đồ họa thật.
- Chưa chương nào thử trên iPhone thật.

## Lưu ý về `nguon/`

- Thư mục `nguon/.claude/` và `nguon/hooks/` là một phần của Story Kit v9. Khi mở Claude Code ngay trong `nguon/`, các hook này chặn sửa `engine/`, `qa/`, `hooks/` và đòi biên lai kiểm định trước khi kết thúc. Mở ở gốc repo thì chúng không tự chạy.
- Ảnh kiểm tra và tệp trung gian khi dựng mô hình đã bỏ bớt cho nhẹ, không ảnh hưởng tới truyện.
