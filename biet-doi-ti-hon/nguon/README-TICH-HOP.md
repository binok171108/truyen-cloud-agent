# Đưa truyện Cốm và Biệt Đội Tí Hon vào game Comworld

## 1. Chép thư mục
Chép cả thư mục `cothe/` lên máy chủ của game, giữ nguyên cấu trúc. Phải mở qua http hoặc https, bấm đúp vào tệp thì không chạy. Để riêng với các truyện khác, đừng gộp thư mục `shared/`.

- `index.html`: mục lục 30 chương.
- `chNN/index.html`: mở thẳng một chương.
- `book-index.json`: mục lục cho máy đọc. Trường `old` là mã chương của truyện cũ (`ct01` đến `ct30`).
- `shared/`, `engine/`, `vendor/`: dùng chung cho mọi chương, đừng bỏ.
- Tệp `.bin` là mô hình 3D đã nén. Đặt cache dài cho `.bin`, `.webp`, `.woff2`, và bật gzip hoặc brotli cho `.js`, `.json`, `.html`.
- `shared/pack.bin` là các bạn có mặt gần như mọi chương. Mỗi bạn còn lại nằm trong một gói `shared/ban-<tên>.bin`, chương nào có bạn đó mới tải.

Mở trong iframe: `cothe/index.html#chuong-1` vào thẳng chương 1, `#muc-luc` về mục lục. Iframe cần `allow="autoplay; fullscreen"`.

## 2. Game nghe truyện
```js
window.addEventListener('message', (e) => {
  if (e.origin !== location.origin || e.data?.source !== 'cothe') return;
  // type: chapter-start, line, voice-start, voice-end, chapter-complete
  if (e.data.type === 'chapter-complete') traoThuong(e.data.chapter, e.data.reward, e.data.minigame);
  if (e.data.type === 'line') phatGiongCu(e.data.goc);
});
```
Nếu truyện nằm ở tên miền khác, đổi phép so `origin` thành tên miền đó.

## 3. Nối giọng đã có trong game
Giữ mã câu và vai để đối chiếu. Bản này viết lại lời kể, cần khớp cả văn bản trước khi dùng bản thu cũ. Xem `tts/tts-lines.csv` và `DA-SUA-SO-VOI-BAN-CU.md`.

Mỗi câu mang mã gốc `goc` theo vị trí trong truyện cũ: `ct03.t1.l2` là chương 3, trang 1, câu 2; `.c1` là lời khi chạm; `.v1.start`, `.wrong`, `.hint`, `.done` là lời của trò chơi; `q1`, `q2`, `ket` là câu hỏi và câu kết. Bảng đủ các câu ở `tts/tts-lines.csv` (cột `goc`, vai, chữ).

- Cách 1: game nghe sự kiện `line` như trên, lấy `goc` rồi tự phát giọng của mình.
- Cách 2: chép giọng vào `tts/audio/chNN/<id>.mp3` rồi chạy `node tts/cap-nhat-tieng.mjs`, truyện tự phát.

Tắt tiếng bằng `window.cotheVoice.setMuted(true)` trong trang chương.

## 4. Đồ họa
Mặc định chạy WebGPU, máy không có thì tự chuyển sang WebGL2. Để thử, thêm `?gpu=webgl` hoặc `?gpu=webgpu` vào địa chỉ chương. Khi WebGPU không vẽ được hình đầu tiên, `shared/gpu-watch.js` lo việc chuyển, đừng tắt.

## 5. Cần kiểm local
- `map`, `minigame`, `reward` trong `book-index.json` để trống vì game đã có sẵn cho truyện này. Mã thật do game điền.
- Biên lai của Story Kit v9 cần WebKit nên chưa có. Chạy trên máy bạn với gói nguồn: `node qa/pack-release.mjs`.

## 6. Phạm vi chương mẫu
Bản này mở chương 1, “Lệnh Thu Nhỏ”. Mục lục giữ tên cả 30 chương. Các chương 2 đến 30 chưa mở.
Bản mẫu có chữ và tương tác. Kho nguồn không kèm ghi âm. Chưa kiểm trên iPhone thật.
