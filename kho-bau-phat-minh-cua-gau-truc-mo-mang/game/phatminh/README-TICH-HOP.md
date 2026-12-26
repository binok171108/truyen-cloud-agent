# Đưa truyện vào game Comworld

## 1. Chép thư mục
Chép cả thư mục `phatminh/` lên máy chủ của game, giữ nguyên cấu trúc. Phải mở qua http hoặc https, bấm đúp vào tệp thì không chạy.

- `index.html`: mục lục 41 chương.
- `chNN/index.html`: mở thẳng một chương.
- `book-index.json`: mục lục cho máy đọc (số, tên, chủ đề, bản đồ, trò chơi, phần thưởng).
- `shared/`, `engine/`, `vendor/`: dùng chung cho mọi chương, đừng bỏ.
- Tệp `.bin` là mô hình 3D đã nén. Đặt cache dài cho `.bin`, `.webp`, `.woff2`, và bật gzip hoặc brotli cho `.js`, `.json`, `.html`.

Mở trong iframe: `phatminh/index.html#chuong-7` vào thẳng chương 7, `#muc-luc` về mục lục. Iframe cần `allow="autoplay; fullscreen"`.

## 2. Game nghe truyện
```js
window.addEventListener('message', (e) => {
  if (e.origin !== location.origin || e.data?.source !== 'phatminh') return;
  // type: chapter-start, line, voice-start, voice-end, chapter-complete
  if (e.data.type === 'chapter-complete') traoThuong(e.data.chapter, e.data.reward, e.data.minigame);
});
```
Nếu truyện nằm ở tên miền khác, đổi phép so `origin` thành tên miền đó.

## 3. Thêm giọng đọc
1. Mở `tts/tts-lines.csv` (Excel đọc được) hoặc `tts/manifest.json`. Có 1062 câu, khoảng 104 nghìn ký tự, 108 vai. Mỗi câu có mã cố định, vai và chữ cần đọc.
2. Lưu mỗi câu thành `tts/audio/chNN/<mã>.mp3`, ví dụ `tts/audio/ch03/phatminh-ch03-s1-b1.mp3`.
3. Chạy `node tts/cap-nhat-tieng.mjs`. Câu có tệp thì phát tiếng, câu chưa có thì im lặng, nên thu tới đâu nghe được tới đó.

Trình duyệt chỉ cho phát tiếng sau lần chạm đầu tiên. Mở chương thẳng bằng địa chỉ mà bé chưa chạm gì thì câu đầu sẽ im.

Game muốn tự đọc thì bỏ qua bước trên và nghe sự kiện `line`: có sẵn `id`, `voice`, `text`. Tắt tiếng bằng `window.phatminhVoice.setMuted(true)` trong trang chương.

Nghe thử trước các chữ tiếng Anh: STOP, GO, ENIAC, Popsicle, Velcro, và tên người nước ngoài. Chương 30 và 37 đọc số khẩn cấp, hãy kiểm lại số trước khi thu (xem `DA-SUA-SO-VOI-THIET-KE.md`).

## 4. Đồ họa
Mặc định chạy WebGPU, máy không có thì tự chuyển sang WebGL2. Để thử, thêm `?gpu=webgl` hoặc `?gpu=webgpu` vào địa chỉ chương. Khi WebGPU không vẽ được hình đầu tiên, `shared/gpu-watch.js` lo việc chuyển, đừng tắt.

## 5. Cần kiểm local
- Mọi `id` của bản đồ, trò chơi, phần thưởng trong `book-index.json` đang để trống và ghi "cần kiểm local". Tên bản đồ và trò chơi lấy từ bản thiết kế. Phần thưởng theo danh sách mới ngày 24/12, có thêm trường `type` (trang phục, pet, vật cưỡi), và chưa có mô hình 3D. Mã thật do game điền.
- 11 chương mới (30 đến 40) chưa có bản đồ và trò chơi. Phần thưởng có ở chương 32, 35, 38.
- Biên lai của Story Kit v9 cần WebKit nên chưa có. Chạy trên máy bạn với gói nguồn: `node qa/pack-release.mjs`.

## 6. Đã thử và chưa thử
- Trên máy cloud: cả 41 chương chơi trọn tới thẻ kết, mở và quay về mục lục bằng thao tác chạm, vẽ bằng WebGPU không lỗi (bộ vẽ mô phỏng, không phải card thật).
- Ngày 26/12 soát riêng lỗi nhân vật chạy xuyên nhà ở cả 41 chương và đã sửa. Cùng ngày sửa tiếp để các bạn không lồng vào nhau. Cách sửa nằm trong `shared/nav.js`, `shared/nav-walk.js` và `shared/crowd.js`, nhớ chép đủ ba tệp này.
- Trên iPhone thật của bạn: chương 1 đến 3 chạy WebGPU không lỗi, chương 2 và 3 đạt 60 hình một giây. Chương 4 đến 41 chưa thử trên iPhone thật, và chương 3 đã được dựng lại đẹp hơn sau lần đo đó.
- Cầm máy dọc thì hình bị cắt hai bên, truyện hợp nhất khi cầm ngang.
