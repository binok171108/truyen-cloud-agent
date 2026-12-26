# Đưa truyện vào game Comworld

## 1. Chép thư mục
Chép cả thư mục `bephoahoc/` lên máy chủ của game, giữ nguyên cấu trúc. Phải mở qua http hoặc https, bấm đúp vào tệp thì không chạy.

- `index.html`: mục lục 36 chương.
- `chNN/index.html`: mở thẳng một chương.
- `book-index.json`: mục lục cho máy đọc (số, tên, chủ đề, bản đồ, trò chơi, phần thưởng).
- `shared/`, `engine/`, `vendor/`: dùng chung cho mọi chương, đừng bỏ. Để riêng với bộ `phatminh`, đừng gộp hai thư mục `shared/` vì bộ này có bản mới hơn.
- Tệp `.bin` là mô hình 3D đã nén. Đặt cache dài cho `.bin`, `.webp`, `.woff2`, và bật gzip hoặc brotli cho `.js`, `.json`, `.html`.

Mở trong iframe: `bephoahoc/index.html#chuong-7` vào thẳng chương 7, `#muc-luc` về mục lục. Iframe cần `allow="autoplay; fullscreen"`.

## 2. Game nghe truyện
```js
window.addEventListener('message', (e) => {
  if (e.origin !== location.origin || e.data?.source !== 'bephoahoc') return;
  // type: chapter-start, line, voice-start, voice-end, chapter-complete
  if (e.data.type === 'chapter-complete') traoThuong(e.data.chapter, e.data.reward, e.data.minigame);
});
```
Nếu truyện nằm ở tên miền khác, đổi phép so `origin` thành tên miền đó.

## 3. Thêm giọng đọc
1. Mở `tts/tts-lines.csv` (Excel đọc được) hoặc `tts/manifest.json`. Có 1070 câu, khoảng 106 nghìn ký tự, 56 vai. Mỗi câu có mã cố định, vai và chữ cần đọc.
2. Lưu mỗi câu thành `tts/audio/chNN/<mã>.mp3`, ví dụ `tts/audio/ch03/bephoahoc-ch03-s1-b1.mp3`.
3. Chạy `node tts/cap-nhat-tieng.mjs`. Câu có tệp thì phát tiếng, câu chưa có thì im lặng.

Trình duyệt chỉ cho phát tiếng sau lần chạm đầu tiên. Mở thẳng một chương mà bé chưa chạm gì thì câu đầu sẽ im. Game muốn tự đọc thì nghe sự kiện `line`: có sẵn `id`, `voice`, `text`. Tắt tiếng bằng `window.bephoahocVoice.setMuted(true)` trong trang chương.

## 4. Đồ họa
Mặc định chạy WebGPU, máy không có thì tự chuyển sang WebGL2. Để thử, thêm `?gpu=webgl` hoặc `?gpu=webgpu` vào địa chỉ chương. Khi WebGPU không vẽ được hình đầu tiên, `shared/gpu-watch.js` lo việc chuyển, đừng tắt.

## 5. Cần kiểm local
- Mọi `id` của bản đồ, trò chơi, phần thưởng trong `book-index.json` đang để trống và ghi "cần kiểm local". Mã thật do game điền. 10 phần thưởng chưa có mô hình 3D.
- 6 chương mới (30 đến 35) chưa có bản đồ và trò chơi trong game.
- Biên lai của Story Kit v9 chưa có. Trên máy cloud, cổng kit còn báo trượt V9-3, V9-5, V9-6 vì máy không có card đồ họa thật và không có WebKit. Chạy lại trên máy bạn với gói nguồn: `node qa/pack-release.mjs`.
- Vài điều chưa có nguồn chắc, nên thử thật trước khi thu tiếng: xem cuối `DA-SUA-SO-VOI-THIET-KE.md`.

## 6. Đã thử và chưa thử
- Trên máy cloud, từng chương: chơi trọn bằng thao tác chạm tới thẻ kết, đo từng bước chạy để nhân vật không xuyên nhà, đồ đạc và không lồng vào nhau (cả lúc bé bấm nhanh), dừng hình các phần xoay, trượt để soi có xuyên nhau không. Mở từ mục lục rồi quay về được.
- Máy cloud dùng bộ vẽ mô phỏng, không phải card thật, nên chưa đo được tốc độ hình.
- Trên iPhone thật: mới có chương 1 do bạn mở xem. Các chương còn lại chưa thử, nhất là chương 36 có nhiều đồ nhất.
- Cầm máy dọc thì hình bị cắt hai bên, truyện hợp nhất khi cầm ngang.
