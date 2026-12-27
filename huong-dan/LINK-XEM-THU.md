# Link xem thử, bắt buộc ngay từ chương đầu
Cập nhật 28/12/2026. Lệnh chạy trong `/home/user/book`.

Boss dặn 28/12: "Yêu cầu agent làm xong 1 chương thì tạo link preview truyện luôn nhé". Lời 23/12 vẫn giữ: "1 link cho tất cả nhé, có mục lục chọn. Cái nào chưa xong thi ẩn ko cho chọn". Lời mới thay cho cách cũ của `GAU` (chỉ gửi khi xong cả bộ).

| Lúc nào | Làm gì |
|---|---|
| Chương đầu qua ba cửa | Tạo link mới, mục lục đủ mọi chương, chương chưa xong mờ. Gửi Boss link |
| Mỗi chương xong sau đó | Cập nhật **đúng link ấy**. Không tạo link mới. Không cần nhắn từng chương, trừ khi Boss muốn |
| Nhiều chương làm song song | Người điều phối gom các chương vừa xong, đăng một lần. **Subagent không tự đăng** |

**Bước 1, đóng gói và soát** (ảnh bìa truyện làm một lần, ở chương đầu):
```bash
node tools/qa/poster.mjs NN && bpy311 tools/poster.py NN
node tools/mkbook.mjs 1 2 3                 # MỌI chương đã xong, không chỉ chương mới
node tools/tts.mjs && node tools/mkpub.mjs /tmp/pub
node tools/qa/nang-chuong.mjs /tmp/pub && node tools/qa/sokhop.mjs /tmp/pub .
node tools/qa/booktap.mjs /tmp/pub 1,2,3    # mở mục lục, vào chương, chạm, về mục lục: ALL OK
node tools/xem-thu.mjs /tmp/pub             # soát giới hạn, chia lượt đăng ra /tmp/dang-1.json, dang-2.json…
```
**Bước 2, đăng.** Cần công cụ artifact của Claude (máy chủ `claude-artifacts`). Giới hạn: 512 file một trang; mỗi lượt gọi 256 file, 64 MB; mỗi file 32 MB. `xem-thu.mjs` đã chia sẵn.
- **Link mới:** gọi `publish_files` với `title` là tên truyện, `icon` là `book`, `files` là nội dung `/tmp/dang-1.json`, không kèm `slug`. Nhận về `slug`, `version`, `url`. Còn lượt sau thì gọi tiếp, kèm `slug` và `base_version` là `version` vừa nhận.
- **Link đã có:** gọi `get_artifact` lấy `version` mới nhất, rồi `publish_files` kèm `slug`, `base_version`, file trong `/tmp/dang-*.json`. Dòng `bỏ khỏi link` thì đưa vào `remove`. Báo trùng phiên bản thì đọc lại `version` rồi gọi lại.
- Mọi lượt xong thì `node tools/xem-thu.mjs /tmp/pub xong`, và cất `.published.json` cùng nguồn. Mất file này thì lần sau phải đăng lại toàn bộ, vẫn vào đúng `slug` cũ.

**Bước 3, kiểm sau khi đăng.**
- `get_artifact` phải cho `read` là `owner` và `link_fails_for` là `everyone but the user`: chỉ Boss mở được. Đừng bật chia sẻ. Khác thế thì dừng, báo Boss.
- `list_files` đủ số file mà `xem-thu.mjs` đã in.
- Mở link, vào chương mới, chơi hết một việc, bấm `☰` về mục lục. Trình duyệt của bạn chưa đăng nhập tài khoản Boss thì không mở được link: khi đó `booktap` ở bước 1 là phần kiểm thay, và nói rõ với Boss là bạn chưa tự mở link.

**Bước 4, ghi lại** vào `BAN-GIAO.md`: `url`, `slug`, `version` mới nhất, các chương đang mở, số file. Phiên sau đọc ở đó để cập nhật tiếp. Nói với Boss là "đã cập nhật link", đừng nói "đã đăng công khai".

**Không có công cụ artifact:** chưa có cách khác nào đã thử mà vừa riêng tư vừa chạy được trên iPhone. Đừng dùng GitHub Pages, trang chia sẻ file hay máy chủ tạm, vì ai có địa chỉ cũng mở được. Làm thế này:
1. Nói ngay với Boss ở chương đầu: "Mình không tạo được link ở đây", kèm tấm ghép `/tmp/NN.jpg`.
2. Được phép đẩy thì đẩy nhánh `truyen-<mã>` có `nguon/`. Một phiên Claude có công cụ artifact lấy về, chạy từ `mkpub.mjs` trở đi rồi đăng. `mkpub.mjs`, `xem-thu.mjs` chỉ cần Node, không cần Blender.
