# Sửa truyện từ bản nguồn

Các lệnh dưới đây ghi sẵn đường dẫn `/home/user/book`. Chép thư mục `nguon/` tới đó rồi mới chạy. Máy cần Node 22 và Python 3.11; `tools/cai-may.sh` cài nốt phần dựng hình và trình duyệt để kiểm (chạy một lần, trên Linux). Chép xong thì mở quyền chạy: `chmod +x tools/*.sh tools/qa/*.sh`.

## Mỗi chương có gì
| Tệp | Việc |
|---|---|
| `chNN/chapter-script.js` | kịch bản: ai đứng đâu, câu nào làm gì, trò chơi |
| `chNN/loi.js` | lời của chương, tự sinh, đừng sửa tay |
| `chNN/src/world.py`, `props.py` | bối cảnh và đồ vật, dựng bằng Blender |
| `chNN/models/`, `textures/`, `world.json` | kết quả dựng |
| `chNN/index.html`, `world-stage.js`, `tts-lines.json` | tự sinh |

Phần chung: `shared/` (nhân vật, máy quay, trò chơi, bảng số), `engine/` và `qa/` (Story Kit v9, đã khóa, đừng sửa), `loi/` (lời, kế hoạch, bối cảnh), `tools/` (công cụ).

## Sửa lời
Lời của truyện này **khóa từng ký tự** để dùng lại giọng đang có trong game. `loi/khoa-loi.json` là lời gốc, `loi/doi-ten.json` là các câu có tên bạn đã đổi.
1. Cần đổi một câu thì ghi vào `loi/doi-ten.json` (mã câu: chữ mới).
2. `node tools/loi.mjs NN` ghi lại `chNN/loi.js`.
3. `node tools/tts.mjs` ghi lại bảng câu của cả truyện.

## Sửa hình và trò chơi
```
tools/build.sh NN world props     # dựng lại bối cảnh, đồ vật
node tools/mkindex.mjs NN         # ghi lại trang của chương
tools/qa/look.sh NN               # chụp mọi câu, ghép vào /tmp/NN.jpg
tools/kiem.sh NN                  # kiểm nhanh
tools/kiem.sh NN du               # kiểm đủ: chơi thử, xuyên, lồng nhau, ba cỡ màn hình, WebGPU
```
Cách viết trò hứng, xoay, gõ nhịp, rọi đèn, nối thẻ: `TRO-CHOI.md`. Danh sách lệnh kịch bản: `kho-bau-chu-nghia/nguon/GUIDE.md` trong cùng repo. Chuẩn màu, trình bày: thư mục `huong-dan/` ở gốc repo.

## Xem thử và xuất bản cho game
```
python3 -m http.server 8080                    # rồi mở http://localhost:8080/
node tools/mkpub.mjs /tmp/com game         # xuất bản cho game
```
Lệnh xuất xóa thư mục đích trước khi ghi, nên hãy chỉ vào thư mục mới. Chỉ chương có `"ready": true` trong `book-index.json` được xuất.

## Riêng truyện này
- `loi/KE-HOACH.md`, `loi/BOI-CANH.md`: khu cảnh, bạn có mặt và trò của từng chương. `chNN/NOTES.md`: số đo, chỗ tự chọn, chỗ chưa ưng.
- `shared/xe.js`: xe, thuyền, giỏ khinh khí cầu chở bạn. Cách gọi ghi ở đầu tệp.
- Phòng của Cốm ở chương 1, 6, 10 dựng chung từ `ch01/src/nha_com.py`.
- Ảnh bìa chương 6 đến 10 không chụp ở khung đầu: lệnh chụp lại nằm trong `NOTES.md` của chương, đừng chạy `tools/qa/poster.mjs` cho các chương này.
