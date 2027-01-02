# Đưa truyện Cốm và Học Viện Thám Tử Nhí vào game Comworld

## 1. Chép thư mục
Chép cả thư mục `thamtu/` lên máy chủ của game, giữ nguyên cấu trúc. Phải mở qua http hoặc https, bấm đúp vào tệp thì không chạy. Để riêng với các truyện khác, đừng gộp thư mục `shared/`.

- `index.html`: mục lục 30 chương (hiện hoàn tất **21/30 chương: `ch01–ch21`**, các chương `ch22–ch30` hiện mờ chưa dựng hình).
- `ch01/index.html` … `ch21/index.html`: mở thẳng từng chương đã hoàn chỉnh.
- `book-index.json`: mục lục cho máy đọc. Trường `old` là mã chương của truyện cũ (`tn01` đến `tn30`).
- `shared/`, `engine/`, `vendor/`: dùng chung cho mọi chương, đừng bỏ.
- Tệp `.bin` là mô hình 3D đã nén. Đặt cache dài cho `.bin`, `.webp`, `.woff2`, và bật gzip hoặc brotli cho `.js`, `.json`, `.html`.

Mở trong iframe: `thamtu/index.html#chuong-1` vào thẳng chương 1, `#muc-luc` về mục lục. Iframe cần `allow="autoplay; fullscreen"`.

## 2. Game nghe truyện
```js
window.addEventListener('message', (e) => {
  if (e.origin !== location.origin || e.data?.source !== 'thamtu') return;
  // type: chapter-start, line, voice-start, voice-end, chapter-complete
  if (e.data.type === 'chapter-complete') traoThuong(e.data.chapter, e.data.reward, e.data.minigame);
  if (e.data.type === 'line') phatGiongCu(e.data.goc);
});
```
Nếu truyện nằm ở tên miền khác, đổi phép so `origin` thành tên miền đó.

## 3. Nối giọng đã có trong game
Lời, vai và thứ tự câu giữ đúng từng ký tự như truyện cũ, trừ các câu có tên nhân vật đã đổi (xem `DA-SUA-SO-VOI-BAN-CU.md`).

Mỗi câu mang mã gốc `goc` theo vị trí trong truyện cũ: `tn01.t1.l1` là chương 1, trang 1, câu 1; `.c1` là lời khi chạm; `q1`, `q2`, `ket` là câu hỏi và câu kết. Bảng đủ các câu ở `tts/tts-lines.csv` (cột `goc`, vai, chữ).

- Cách 1: game nghe sự kiện `line` như trên, lấy `goc` rồi tự phát giọng của mình.
- Cách 2: chép giọng vào `tts/audio/chNN/<id>.mp3` rồi chạy `node tts/cap-nhat-tieng.mjs`, truyện tự phát.

Tắt tiếng bằng `window.thamtuVoice.setMuted(true)` trong trang chương.

## 4. Đồ họa
Mặc định chạy WebGPU, máy không có thì tự chuyển sang WebGL2. Để thử, thêm `?gpu=webgl` hoặc `?gpu=webgpu` vào địa chỉ chương. Khi WebGPU không vẽ được hình đầu tiên, `shared/gpu-watch.js` lo việc chuyển, đừng tắt.

## 5. Cần kiểm local
- `map`, `minigame`, `reward` trong `book-index.json` để trống vì game đã có sẵn cho truyện này. Mã thật do game điền.
- Biên lai kiểm định của Story Kit v9 cần WebKit và card đồ họa thật nên chưa có.
- Chưa thử trên iPhone thật. Truyện hợp nhất khi cầm ngang.
