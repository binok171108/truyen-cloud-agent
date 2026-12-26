# Đưa truyện vào game Comworld

Truyện **Đội Cứu Hộ Động Vật Của Vẹt Loa Phóng Thanh**, mã `dongvatla`, 36 chương.

## 1. Chép thư mục
Chép cả thư mục `dongvatla/` lên máy chủ của game, giữ nguyên cấu trúc. Phải mở qua http hoặc https, bấm đúp vào tệp thì không chạy.

- `index.html`: mục lục 36 chương.
- `chNN/index.html`: mở thẳng một chương.
- `book-index.json`: mục lục cho máy đọc (số, tên, chủ đề, bản đồ, trò chơi, phần thưởng).
- `shared/`, `engine/`, `vendor/`: dùng chung cho mọi chương, đừng bỏ. Để riêng với các bộ `phatminh`, `bephoahoc`, đừng gộp thư mục `shared/` vì mỗi bộ có bản riêng.
- Tệp `.bin` là mô hình 3D đã nén. Đặt cache dài cho `.bin`, `.webp`, `.woff2`, và bật gzip hoặc brotli cho `.js`, `.json`, `.html`.

Mở trong iframe: `dongvatla/index.html#chuong-7` vào thẳng chương 7, `#muc-luc` về mục lục. Iframe cần `allow="autoplay; fullscreen"`.

## 2. Game nghe truyện
```js
window.addEventListener('message', (e) => {
  if (e.origin !== location.origin || e.data?.source !== 'dongvatla') return;
  // type: chapter-start, line, chapter-complete
  if (e.data.type === 'chapter-complete') traoThuong(e.data.chapter, e.data.reward, e.data.minigame);
});
```
Nếu truyện nằm ở tên miền khác, đổi phép so `origin` thành tên miền đó.

## 3. Âm thanh
Tiếng loa, tiếng cá heo huýt, tiếng sóng... được tạo ngay trong máy, không có tệp tiếng. Trình duyệt chỉ cho phát sau lần chạm đầu tiên. Tắt tiếng bằng `window.dongvatlaVoice.setMuted(true)` trong trang chương.

## 4. Đồ họa
Mặc định chạy WebGPU, máy không có thì tự chuyển sang WebGL2. Để thử, thêm `?gpu=webgl` hoặc `?gpu=webgpu` vào địa chỉ chương. Khi WebGPU không vẽ được hình đầu tiên, `shared/gpu-watch.js` lo việc chuyển, đừng tắt.

## 5. Phần thưởng
| Chương | Loại | Tên |
|---|---|---|
| 3 | pet | Bạch Tuộc Ba Tim |
| 6 | trang phục | Bộ Cứu Hộ Biển |
| 9 | pet | Vẹt Loa Phóng Thanh mini |
| 12 | thú cưỡi | Hươu Cao Cổ Bảy Vòng |
| 15 | trang phục | Bộ Đàn Ngỗng Trời |
| 18 | trang phục | Đầm Cá Hề |
| 21 | pet | Cá Ngựa Bố |
| 24 | pet | Kỳ Nhông Mỉm Cười |
| 27 | thú cưỡi | Hải Âu Lớn Lướt Gió |
| 36 | trang phục | Bộ Kiểm Lâm Nhí Sơn Trà |

## 6. Cần kiểm local
- Mọi `id` của bản đồ, trò chơi, phần thưởng trong `book-index.json` đang để trống và ghi "cần kiểm local". Mã thật do game điền.
- Tên bản đồ của 6 chương thêm (29 đến 34) là gợi ý, chưa chắc game đã có, nhất là "Phố cổ Hội An" ở chương 33.
- Biên lai của Story Kit v9 chưa có. Trên máy cloud, cổng kit còn báo trượt V9-3, V9-5, V9-6 vì máy không có card đồ họa thật và không có WebKit. Chạy lại trên máy bạn với gói nguồn: `node qa/pack-release.mjs`.

## 7. Đã thử và chưa thử
- Trên máy cloud, cả 36 chương: chơi trọn bằng thao tác chạm tới thẻ kết; đo từng bước chạy ở nhịp thường và nhịp bấm nhanh để nhân vật không xuyên nhà, xuyên đồ đạc, không lồng vào nhau; dừng hình các phần xoay, trượt để soi có xuyên nhau không. Mở từ mục lục rồi quay về được.
- Máy cloud dùng bộ vẽ mô phỏng, không phải card thật, nên chưa đo được tốc độ hình.
- Chưa chương nào được thử trên iPhone thật.
- Cầm máy dọc thì hình bị cắt hai bên, truyện hợp nhất khi cầm ngang.
