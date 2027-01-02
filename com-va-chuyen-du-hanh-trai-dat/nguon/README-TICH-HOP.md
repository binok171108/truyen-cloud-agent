# Đưa truyện Cốm và Chuyến Du Hành Trái Đất vào game Comworld

## 1. Chép thư mục
Chép cả thư mục `traidat/` lên máy chủ của game, giữ nguyên cấu trúc. Phải mở qua http hoặc https, bấm đúp vào tệp thì không chạy. Để riêng với các truyện khác, đừng gộp thư mục `shared/`.

- `index.html`: mục lục 30 chương.
- `chNN/index.html`: mở thẳng một chương.
- `book-index.json`: mục lục cho máy đọc. Trường `old` là mã chương của truyện cũ (`td01` đến `td30`).
- `shared/`, `engine/`, `vendor/`: dùng chung cho mọi chương, đừng bỏ.
- Tệp `.bin` là mô hình 3D đã nén. Đặt cache dài cho `.bin`, `.webp`, `.woff2`, và bật gzip hoặc brotli cho `.js`, `.json`, `.html`.
- `shared/pack.bin` là các bạn có mặt gần như mọi chương. Mỗi bạn còn lại nằm trong một gói `shared/ban-<tên>.bin`, chương nào có bạn đó mới tải.

Mở trong iframe: `traidat/index.html#chuong-7` vào thẳng chương 7, `#muc-luc` về mục lục. Iframe cần `allow="autoplay; fullscreen"`.

## 2. Game nghe truyện
```js
window.addEventListener('message', (e) => {
  if (e.origin !== location.origin || e.data?.source !== 'traidat') return;
  // type: chapter-start, line, voice-start, voice-end, chapter-complete
  if (e.data.type === 'chapter-complete') traoThuong(e.data.chapter, e.data.reward, e.data.minigame);
  if (e.data.type === 'line') phatGiongCu(e.data.goc);
});
```
Nếu truyện nằm ở tên miền khác, đổi phép so `origin` thành tên miền đó.

## 3. Nối giọng đã có trong game
Lời, vai và thứ tự câu giữ đúng từng ký tự như truyện cũ, trừ các câu có tên nhân vật đã đổi (xem `DA-SUA-SO-VOI-BAN-CU.md`).

Mỗi câu mang mã gốc `goc` theo vị trí trong truyện cũ: `td03.t1.l2` là chương 3, trang 1, câu 2; `.c1` là lời khi chạm; `.v1.start`, `.wrong`, `.hint`, `.done` là lời của trò chơi; `q1`, `q2`, `ket` là câu hỏi và câu kết. Bảng đủ các câu ở `tts/tts-lines.csv` (cột `goc`, vai, chữ).

- Cách 1: game nghe sự kiện `line` như trên, lấy `goc` rồi tự phát giọng của mình.
- Cách 2: chép giọng vào `tts/audio/chNN/<id>.mp3` rồi chạy `node tts/cap-nhat-tieng.mjs`, truyện tự phát.

Tắt tiếng bằng `window.traidatVoice.setMuted(true)` trong trang chương.

## 4. Đồ họa
Mặc định chạy WebGPU, máy không có thì tự chuyển sang WebGL2. Để thử, thêm `?gpu=webgl` hoặc `?gpu=webgpu` vào địa chỉ chương. Khi WebGPU không vẽ được hình đầu tiên, `shared/gpu-watch.js` lo việc chuyển, đừng tắt.

## 5. Cần kiểm local
- `map`, `minigame`, `reward` trong `book-index.json` để trống vì game đã có sẵn cho truyện này. Mã thật do game điền.
- Biên lai của Story Kit v9 cần WebKit nên chưa có. Chạy trên máy bạn với gói nguồn: `node qa/pack-release.mjs`.

## 6. Đã thử và chưa thử
- Trên máy cloud: cả 30 chương mở từ mục lục, chơi trọn tới thẻ kết, chơi bằng tay ở ba cỡ màn hình (844x390, 844x340, 390x844), vẽ bằng WebGPU không lỗi (bộ vẽ mô phỏng, không phải card thật).
- Chưa thử trên iPhone thật.
- Truyện hợp nhất khi cầm ngang.
