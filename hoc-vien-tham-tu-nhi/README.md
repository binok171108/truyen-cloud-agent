# Cốm và Học Viện Thám Tử Nhí (bản làm lại — hoàn thiện chương 1–21)

Truyện tương tác 30 chương về kỹ năng sống, an toàn và cảm xúc cho game Cốm's world, làm lại từ `truyen-cu/09-tham-tu-nhi` theo kiểu hình 3D Story Kit v9 và bộ chuẩn `huong-dan/`. Truyện cũ giữ nguyên, không sửa.

Hiện đã hoàn tất **21/30 chương (`ch01–ch21`)** bằng **model chuẩn mới nhất** (`com.glb` hanbok `0,95 m`, `ba.glb` `1,28 m`, `me.glb` `1,24 m`, `tay.js`, sửa cỏ, camera mượt `quay`/`xuyen`), **đã chốt Phương án 1** (`Bông`, `Mít`, `Xù`, `Kem`, `Phòng Gối Ôm`; 311 chuỗi đổi, 1.913 câu đã khóa `0 lỗi`, không sót tên hãng khác), và **đã nặn xong cả 9 mẫu nhân vật mới** (`kinhlup` + 8 mẫu `bong, mit, xu, kem, nhanvien, loa, cogiao, nguoila`). Dừng lại sau `ch21` theo yêu cầu ngày 02/01/2027; các chương `ch22–ch30` đã khóa lời và có bộ khung `chapter-script.js` sẵn.

| Thư mục | Bên trong | Đọc trước |
|---|---|---|
| `game/thamtu/` | Bản đưa vào game: mục lục 30 chương (**chương 1–21 hoàn chỉnh**, chương 22–30 hiện mờ; `343` tệp, `18.7 MB`, mỗi chương `2.9–4.2 MB`, TB `3.5 MB`), bảng câu kèm mã gốc | [README-TICH-HOP.md](game/thamtu/README-TICH-HOP.md) |
| `nhan-vat/` | 26 nhân vật mẫu mới không vướng hãng khác (GLB): `com/ba/me` bản chuẩn mới nhất + 9 mẫu nặn riêng + 14 mẫu dùng lại | [NHAN-VAT.md](nhan-vat/NHAN-VAT.md) |
| `nguon/` | Bản nguồn đầy đủ (`ch01–ch21` đã dựng 3D + `ch22–ch30` bộ khung & lời khóa), kèm `BAN-GIAO.md` và `DA-SUA-SO-VOI-BAN-CU.md` | [BAN-GIAO.md](nguon/BAN-GIAO.md) |

## Bắt đầu từ đâu
1. Đưa bản 21 chương vào game: làm theo `game/thamtu/README-TICH-HOP.md`. Chỉ cần chép thư mục `game/thamtu/`.
2. Khác gì truyện cũ: xem `nguon/DA-SUA-SO-VOI-BAN-CU.md`. Toàn bộ 30 chương khớp bảng khóa (`1913 câu đã so, 0 lỗi`).
3. Làm tiếp `ch22–ch30` hoặc sửa chương: sửa trong `nguon/`, không sửa thẳng trong `game/`. Đọc `nguon/BAN-GIAO.md` trước (đặc biệt lưu ý ngân sách `4.5 MB` của `ch30`).

## Còn thiếu / lưu ý
- **Chương 22–30 chưa dựng hình** (dừng theo yêu cầu sau khi hoàn tất `ch20–ch21`).
- **2 câu lời khóa ở `ch03`** cần Boss duyệt sau (không tự sửa): `tn03.t1.l1` và `tn03.t1.c3` vẫn nhắc "áo cam" cũ của Cốm trong khi `com.glb` mới mặc hanbok.
- Mã bản đồ, trò chơi và phần thưởng trong `book-index.json` để trống, cần kiểm local theo mã đang có trong game.
- Chưa làm TTS/giọng đọc và phần thưởng theo quyết định của Boss.
- Chưa kiểm trên máy cloud: iPhone thật, Safari/WebKit (V9-5), biên lai kiểm định Story Kit v9 (V9-7), WebGPU phần cứng thật (V9-3).
- Truyện bắt đầu làm từ 27/12/2026 trên khung trước 02/01/2027 nên chưa có `quy-trinh.json` / `bien-ban.json` (không tự giả lập).
