# Đưa truyện Cốm và Dẻo: Bảng Chia Cười Lăn Lộn vào game Comworld

## 1. Chép thư mục
Chép cả thư mục `cuuchia/` lên máy chủ của game, giữ nguyên cấu trúc. Phải mở qua http hoặc https, bấm đúp vào tệp thì không chạy. Để riêng với các truyện khác, đừng gộp thư mục `shared/`.

- `index.html`: mục lục 17 chương.
- `chNN/index.html`: mở thẳng một chương.
- `book-index.json`: mục lục cho máy đọc. `old` là mã chương của truyện cũ (`cd01` đến `cd17`), dùng để nối với chỗ của truyện này trong game.
- `shared/`, `engine/`, `vendor/`: dùng chung cho mọi chương, đừng bỏ.
- Tệp `.bin` là mô hình 3D đã nén. Đặt cache dài cho `.bin`, `.webp`, `.woff2`, và bật gzip hoặc brotli cho `.js`, `.json`, `.html`.
- `shared/pack.bin` là các bạn có mặt gần như mọi chương. Mỗi bạn còn lại nằm trong một gói `shared/ban-<tên>.bin`, chương nào có bạn đó mới tải.

## 2. Cách gọi
```html
<iframe src="cuuchia/index.html#chuong-7" allow="autoplay; fullscreen"></iframe>
```
- `#chuong-7` vào thẳng chương 7, `#muc-luc` về mục lục. Đổi phần sau dấu `#` lúc đang mở cũng được.
- Mở thẳng `cuuchia/ch07/index.html` thì nút ☰ và nút chương sau vẫn chạy, chuyển trang ngay trong iframe.
- Truyện nhớ hai thứ trong `localStorage`: `cuuchia-read` (chương đã đọc) và `cuuchia-mute` (đang tắt tiếng).

## 3. Game nghe truyện
```js
window.addEventListener('message', (e) => {
  if (e.origin !== location.origin || e.data?.source !== 'cuuchia') return;
  if (e.data.type === 'chapter-complete') xongChuong(e.data.n);
});
```
Nếu truyện nằm ở tên miền khác, đổi phép so `origin` thành tên miền đó. `xongChuong` là hàm của game.

Tin nào cũng có `source: 'cuuchia'`, `type`, `chapter` (chuỗi, vd `'ch07'`). Phần thêm:

| `type` | Khi nào | Phần thêm |
|---|---|---|
| `chapter-start` | mở chương | `n` (số chương) |
| `line` | mỗi câu hiện ra, kể cả câu hỏi, gợi ý, lời khen | `id`, `goc`, `voice`, `speaker`, `text` |
| `voice-start`, `voice-end` | tệp tiếng bắt đầu, kết thúc (chỉ khi có tệp) | `id` |
| `chapter-complete` | hiện thẻ kết | `n`, `reward`, `minigame` (lấy từ `book-index.json`, đang là `null`) |

- `chapter-complete` báo lại mỗi lần bé đọc xong, kể cả đọc lại. Game tự chặn việc thưởng hai lần.
- Trong trang chương cũng nghe được bằng sự kiện `cuuchia:line`, `cuuchia:chapter-complete`…

## 4. Mã câu
`goc` là mã câu, vd `moi03.t1.l2` là chương 3, trang 1, câu 2. `moi03.ket` là câu kết. `moi03.q1.cauHoi`, `.goiY`, `.khen` là câu đố; `.lc1` đến `.lc3` là lựa chọn, `.lc1` luôn đúng, trên màn hình đã đảo thứ tự.

**Lời đã viết lại toàn bộ**, nên mã bắt đầu bằng `moi`, không phải `cd`. Giọng của truyện cũ không khớp câu nào, đừng nối theo vị trí câu. Không có tệp tiếng thì truyện chạy im lặng với phụ đề, không báo lỗi.

Nếu sau này có tệp tiếng: chép vào `tts/audio/chNN/<id>.mp3` rồi chạy `node tts/cap-nhat-tieng.mjs`. Bảng `id` ở `tts/tts-lines.csv`. Tắt tiếng bằng `window.cuuchiaVoice.setMuted(true)` trong trang chương.

## 5. Đồ họa
Mặc định chạy WebGPU, máy không có thì tự chuyển sang WebGL2. Để thử, thêm `?gpu=webgl` hoặc `?gpu=webgpu` vào địa chỉ chương. Khi WebGPU không vẽ được hình đầu tiên, `shared/gpu-watch.js` lo việc chuyển, đừng tắt.

## 6. Cần kiểm local
| Mã | Đang là | Việc của game |
|---|---|---|
| `map` | để trống | cần kiểm local, điền mã bản đồ của từng chương |
| `minigame` | để trống | cần kiểm local, điền mã trò chơi |
| `reward` | để trống | cần kiểm local, dùng phần thưởng game đang có cho truyện này |

- Không có phần thưởng mới, vì game đã có sẵn.
- Biên lai của Story Kit v9 cần WebKit nên chưa có. Chạy ở máy, trong thư mục `nguon/`: `node qa/pack-release.mjs`.

## 7. Đã thử và chưa thử
- Đã thử bằng máy tự chơi, từng chương: chơi trọn tới thẻ kết, chơi bằng tay ở ba cỡ màn hình (844x390, 844x340, 390x844), vẽ bằng WebGPU không lỗi (bộ vẽ mô phỏng, không phải card thật).
- Chưa thử trên iPhone thật.
- Truyện hợp nhất khi cầm ngang.
