# Chuẩn trình bày: mọi truyện giống nhau
Cập nhật 28/12/2026. Boss dặn 28/12: "Cả cách bố trí mục lục sub… nói chung pipeline phải chi tiết tránh mỗi truyện lại trình bày 1 kiểu".

Ảnh mẫu: `TRINH-BAY.jpg`. Đơn vị px là px trên màn hình iPhone cầm ngang 844×390, trừ khi ghi khác.

## 1. Cách giữ cho giống
Khung tạo bằng `CC/tao-bo-khung.py` hoặc `CC/tao-truyen-moi.py` đã cài sẵn chuẩn. **Bạn không tự viết CSS hay HTML nào.**

| Được khác giữa các truyện | Đổi ở đâu |
|---|---|
| Tên truyện, mô tả, chữ thay ảnh bìa, chỗ canh ảnh bìa | `trinh-bay.json`, rồi `node tools/mktrang.mjs` |
| Năm màu của trang mục lục: `nen` `the` `chu` `nhan` `vien` | `trinh-bay.json`. Nền phải sáng, chữ phải đủ rõ, lệnh tự kiểm |
| Ảnh bìa truyện, ảnh bìa chương | `shared/cover.webp`, `chNN/textures/poster.webp` |
| Tên chương, chủ đề từng chương | truyện mới: `tools/meta.mjs`; truyện cũ: lấy nguyên từ mục lục cũ |
| Biểu tượng ở màn chờ, câu bài học cuối chương | `icon`, `lesson` trong `chapter-script.js` |
| Nhân vật, cảnh, trò chơi | tùy truyện |

**Không sửa** (bản chuẩn để so nằm ở `tools/trinh-bay/chuan/`): `index.html`, `shared/chapter.css`, `shared/book.js`, `shared/fonts/`, `engine/story-ui.css`, `engine/story-shell-v9.js`, `engine/book-fixes.js`, `engine/boot-progress.js`, `tools/mkindex.mjs`, `tools/mktrang.mjs`, `tools/trinh-bay/`. Không viết `<style>`, file `.css`, hay đổi màu chữ, phông trong `chNN/`. Trò chơi mới cần kiểu nút mới thì người điều phối thêm vào `shared/chapter.css` và chép sang `tools/trinh-bay/chuan/shared/`, ghi lý do vào `BAN-GIAO.md`.

**Kiểm** (`tools/kiem.sh NN` cũng tự chạy):
```bash
node tools/qa/trinh-bay.mjs NN      # một chương; bỏ NN là cả truyện
node tools/qa/trinh-bay.mjs --so REPO/<truyện>/nguon     # so một truyện khác với chuẩn, chỉ xem
```
Phải thấy `0 lỗi`. Lệnh in rõ file nào lệch, dòng chuẩn và dòng đang có. `nhắc` là chỗ ngoài mức thường gặp: có lý do thì giữ và ghi vào `NOTES.md`.

## 2. Trang mục lục
File `index.html`, sinh từ khuôn `tools/trinh-bay/muc-luc.html`.

| Phần | Chuẩn |
|---|---|
| Ảnh bìa | trên cùng, hết bề ngang, cao 58% màn hình, từ 200 tới 480 px. File 1600×640 webp, dưới 120 KB |
| Tên truyện | **nằm dưới ảnh bìa, không đè lên hình**. Cỡ 28 tới 48 px, phông Baloo 2 đậm |
| Dòng trạng thái | ngay dưới tên, 17 px: `Đã xong 5 trên 30 chương. Chương mờ đang được dựng, chưa mở được`, hoặc `Đủ 30 chương, chạm vào một chương để mở` |
| Lưới thẻ | rộng tối đa 1240, thẻ từ 250 px trở lên, cách nhau 14. iPhone ngang 3 cột, dọc 1 cột |
| Thẻ chương | bo góc 18, viền 2 px, bóng dưới 5 px. Ảnh 16:9 ở trên, chữ ở dưới |
| Số chương | viên tròn 40 px góc trên trái ảnh, màu nhấn, chữ trắng |
| Tên chương | 19 px, tối đa 40 ký tự (dài thì xuống hai dòng) |
| Dòng nhỏ | 15 px: chủ đề chương, tối đa 32 ký tự. Truyện không có chủ đề thì `Chạm để mở`. Cả truyện phải cùng một kiểu |
| Chương chưa xong | thẻ mờ, ổ khóa thay ảnh, `Đang dựng, chưa mở được`, bấm không ăn |
| Đã đọc | nhãn xanh `Đã đọc` góc trên phải ảnh, máy tự nhớ |
| Mở chương | trong cùng trang, địa chỉ `#chuong-5`. Đóng lại thì về đúng chỗ đang cuộn |
| Nút đọc tiếp | **chưa truyện nào có**. Đừng tự thêm |

**Ảnh bìa truyện:** cầm dọc chỉ thấy khoảng một phần ba ở giữa ảnh, nên đặt nhân vật chính vào giữa. Bìa `KBCN` bị cắt mất Cốm khi cầm dọc, đừng lặp lại. Không viết chữ lên ảnh bìa.

## 3. Trong một chương
| Phần | Chuẩn | File, lớp |
|---|---|---|
| Màn chờ | nền trời xanh xuống cỏ, ảnh bìa chương, biểu tượng, thanh tải, `Đang mở chương 5: <tên>` | `engine/boot-progress.js`, `#loader` |
| Nút về mục lục `☰` | 44×44, cách trái 10, trên 8 | `shared/chapter.css`, `.kb-home` |
| Nhãn chương | `Chương 5 · <tên>`, 12 px, cạnh nút `☰`. Tự ẩn khi bé đang làm việc | `#mode-badge` |
| Khung phụ đề | sát đáy, chừa vạch vuốt của iPhone, rộng tối đa 840, nền nâu đậm trong 80%, bo 14 | `engine/story-ui.css`, `.subtitle-dock` |
| Chữ phụ đề | 13,5 px (12,5 khi hẹp hơn 900 px), đậm, màu kem `#fffaf0`. **Tối đa 34 chữ, hai dòng** | `.sub-line` |
| Nhãn người nói | trước câu, 11 px, tối đa 20 ký tự. Lời dẫn ghi `Dẫn truyện` | `.speaker-badge` |
| Nút câu trước `‹` | 44×44, bên trái khung | `.nav-btn` |
| Câu sau | chạm vào đâu cũng được. Dấu `▸` xanh bên phải | `.tap-hint` |
| Bộ đếm | `2/4·1/6`: cảnh 2 trên 4, câu 1 trên 6 | `.beat-counter` |
| Bảng việc của bé | sát mép trên, rộng tối đa 760, cao từ 48: người nói, lời dặn, thanh tiến độ | `.action-zone`, `.kb-panel` |
| Nút Giúp bé | `✨ Giúp bé`, 44 px, bên phải bảng việc. Việc nào cũng phải có | `.kb-help` |
| Câu đố | bảng trên cùng, rộng tối đa 780, `Câu 1/2: …`, 3 lựa chọn một hàng, cầm dọc thì xếp dọc. Nút từ 44 px. Câu hỏi tối đa 14 chữ, lựa chọn tối đa 40 ký tự | `.quiz-overlay` |
| Hết chương | thẻ giữa màn hình: `Hết chương 5`, câu bài học (tối đa 32 chữ), quà nếu có, ba nút `↺ Đọc lại` `☰ Mục lục` `Chương 6 ›` | `shared/book.js`, `.kb-end-box` |

Câu cũ đã khóa dài hơn 34 chữ thì giữ y. Truyện cũ không có câu bài học thì thẻ cuối tự ghi `Bé đã đọc 5 trên 24 chương.`

## 4. Khung hình và nhịp
Số đo từ bốn truyện: thấp nhất, thường gặp, cao nhất.

| Khung | Cách máy | Cốm cao bằng | Dùng khi |
|---|---|---|---|
| Rộng (`camera`) | 5 · **6** · 7 m, nghiêng xuống 4 tới 8° | khoảng một phần năm khung hình | mở cảnh, cho thấy nơi chốn |
| Vừa (`close`) | 3 · **4,4** · 5 m | một phần tư tới một phần ba | mọi người nói chuyện |
| Cận (`focus`) | 2 · **3** · 5 m | hai phần năm trở lên | mặt người nói, món đồ, chỗ bé phải chạm |

- Góc mở của máy 41° cho mọi khung. Cầm dọc thì máy tự lùi.
- Mỗi câu nên có khung riêng, gần hơn khung mở cảnh. Đừng để cả cảnh đứng yên ở khung rộng.
- **Chừa 60 px đáy** cho phụ đề: chân nhân vật và đồ bé phải chạm nằm trên vạch đó. Chừa 60 px trên cùng khi có bảng việc.
- Nhịp: truyện mới 4 cảnh, mỗi cảnh 5 tới 6 câu. Truyện cũ mỗi trang một cảnh. Chuyển cảnh lướt 2,5 tới 5,5 giây, nhân vật chạy theo, không cắt.

## 5. Chữ trong cảnh, ảnh bìa, tên file
| Phần | Chuẩn |
|---|---|
| Biển hiệu | làm bằng `W.sign`: chữ kem trên nền gỗ, lam hoặc san hô, có khung. Hai đến bốn chữ, đúng chính tả. Thấy trọn hoặc không thấy, không bị cắt nửa, không nằm dưới nhãn chương (góc trên trái 300×34 px) |
| Ảnh bìa chương | 960×520 webp, dưới 70 KB, chụp cảnh 1 không có nút, không chữ. Có Cốm hoặc nhân vật chính |
| Thư mục chương | `ch01`, `ch02`… hai chữ số |
| Tên file | chữ thường, không dấu, gạch nối. Nhân vật, đồ vật theo id: `ti.glb`, `kinhhv.glb` |
| Thư mục truyện trên repo | tên truyện không dấu, gạch nối. Bên trong: `README.md`, `game/<mã>/`, `nguon/`, thêm `nhan-vat/` (truyện cũ) hoặc `thiet-ke-phan-thuong/` (truyện mới) |
| `README.md` | bốn mục theo thứ tự: bảng thư mục, `Bắt đầu từ đâu`, `Còn thiếu`, ``Lưu ý về `nguon/` ``. Chép mẫu `KBCN/README.md` |

## 6. Bốn truyện đã xong khác nhau ở đâu
Không sửa bốn truyện đó. Bảng này để biết vì sao chọn chuẩn như trên.

| Chỗ khác | `GAU` | `BEP` | `VET` | `KBCN` (mới nhất) | Chuẩn lấy |
|---|---|---|---|---|---|
| Tên truyện ở mục lục | đè lên ảnh bìa | đè lên | đè lên | dưới ảnh bìa | `KBCN`: tên không che nhân vật, đọc rõ |
| Nền mục lục | lam đậm | nâu đỏ đậm | xanh ngọc đậm | kem sáng | `KBCN`: hợp bảng màu nhẹ nhàng |
| Số chương | vàng, chữ nâu | vàng | vàng | đỏ san hô, chữ trắng | `KBCN` |
| Dòng nhỏ trên thẻ | chủ đề | chủ đề | chủ đề | `Chạm để mở` | có chủ đề thì ghi chủ đề |
| Ảnh bìa truyện | 1600×760 | 1300×680 | 1300×680 | 1600×640 | 1600×640 |
| Ảnh bìa chương | 960×520, 2 chương 1200×560 | nửa 960×520, nửa 720×390 | 720×390 | 960×520 | 960×520 |
| Khung vừa | 4,6 m | 4,4 m | 4,4 m | 3,3 m | 3 tới 5 m, nghiêng về gần |
| Câu dự phòng ở màn cuối | "Trang sổ đã đúng rồi!" | "Trang sổ đã đúng rồi!" | "Bản tin đã đúng rồi!" | "Cây Thành Ngữ đã có…" | một câu chung |
| `chapter.css` | gốc | thêm nút giữ, xoay | thêm kính soi, chữ gạch | thêm nhãn người nói, chấm chạm | gộp đủ cả bốn |

Phụ đề, màn chờ, phông chữ, nút, câu đố: bốn truyện giống hệt nhau, giữ nguyên.

**Boss chưa nói thích mục lục kiểu nào.** Chuẩn đang theo `KBCN` vì mới nhất, và Boss đã xem link chương 1 của truyện đó rồi nhắn làm tiếp 29 chương. Boss chọn khác thì sửa một file khuôn `CC/trinh-bay/muc-luc.html` là đổi cho mọi truyện sau.

Trang mục lục theo khuôn mới chưa được chụp bằng trình duyệt trên máy viết file này. Chương mẫu đầu tiên phải chạy `booktap.mjs` và nhìn `/tmp/toc-land.jpg`.
