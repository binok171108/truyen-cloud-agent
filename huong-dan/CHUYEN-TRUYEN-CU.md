# Chuyển một truyện cũ sang kiểu 3D mới
Cập nhật 28/12/2026. Người đọc: agent chưa biết gì về dự án, có repo `binok171108/truyen-cloud-agent` (công khai, ai cũng xem được).

**Chưa đọc [AGENTS.md](../AGENTS.md) ở gốc repo thì đọc trước.** Thứ tự bảy bước, bảng bối cảnh, lệnh kiểm `node tools/kiem-chuong.mjs` và những điều cấm nằm ở đó. File này chỉ nói thêm nội dung phải làm; chỗ nào khác nhau về thứ tự hay cách kiểm thì theo `AGENTS.md`.

**Đọc theo thứ tự:** file này → `CHUNG.md` (cùng thư mục: ba cửa bắt buộc, bảng lỗi, máy, đóng gói, GitHub, chia việc) → `BANG-MAU.md` → `THE-GIOI.md` (ba khu nằm ngang, chạy qua lại) → `TRINH-BAY.md` → `MODEL.md` → `LINK-XEM-THU.md` → `MOT-CHUONG.md` trong khung vừa tạo. `REPO` = nơi clone repo, `CC` = thư mục `cong-cu/` cạnh file này, `NN` = số chương. `KBCN`, `VET`, `BEP`, `GAU` = bốn truyện đã xong, giải thích ở đầu `CHUNG.md`. Thư mục `tham-khao/` chỉ cần khi làm truyện mới.

**Mẫu đã làm xong để nhìn theo:** truyện 10, `kho-bau-chu-nghia/` (README, `game/`, `nguon/`, `nhan-vat/`).

**Màu và cách trình bày phải giống các truyện đã xong.** Màu tươi mà dịu, không đậm quá: `BANG-MAU.md`. Mục lục, phụ đề, nút, câu đố, ảnh bìa: `TRINH-BAY.md`; khung đã cài sẵn, chỉ đổi tên, ảnh bìa, năm màu trong `trinh-bay.json`.

## 1. Ba điều dễ làm hỏng nhất
1. **Lời giữ y từng ký tự.** Game đã có tiếng đọc cho từng câu. Sửa một dấu phẩy là câu đó lệch tiếng.
2. **Ba cửa bắt buộc cho từng chương** (`CHUNG.md` mục 1): chỉ tải model có trong chương · không đi xuyên tường, nhà, bàn · nhân vật không chồng lên nhau. Bảng lỗi đã gặp ở `CHUNG.md` mục 2, đọc trước khi dựng.
3. **Không dựng, vẽ lại, sửa nhân vật của hãng khác** (mục 6). Tám trong chín truyện còn lại có những nhân vật này.

## 2. Làm ra cái gì
| | Truyện cũ (`truyen-cu/<NN-tên>/`) | Truyện làm lại |
|---|---|---|
| Hình | Không kèm tranh, cảnh hay đồ vật, chỉ có chữ | Thế giới 3D liền mạch, đồ và nhân vật nặn bằng Blender |
| Trang | 4 đến 7 trang mỗi chương | Mỗi trang cũ thành một cảnh, cùng thứ tự |
| Lời | `doc/` để đọc, `du-lieu/*.json`, `muc-luc.json` | Khóa trong `loi/khoa-loi.json`; kịch bản chỉ gọi mã `goc`, vd `t1.l1` |
| Máy chạy | Bộ cũ trong game | Story Kit v9, PlayCanvas, WebGPU trước, WebGL2 dự phòng |
| Phần thưởng | Đã có trong game | Không làm |

**Xong cả truyện khi:** đủ chương, mỗi chương qua ba cửa; `kiem-loi` in `0 lỗi`; bản game và bản xem thử mở được mọi chương; thư mục riêng trên GitHub đã so khớp; `README.md`, `DA-SUA-SO-VOI-BAN-CU.md`, `NHAN-VAT.md` đã viết.

## 3. Lời Boss dặn (chép nguyên)
- 26/12 19:57: "Tôi muốn làm lại truyện cũ theo phong cách mới của các truyện như phát minh. Nhưng vẫn giữ y lời dẫn truyện và thoại để ko cần làm lại tts trong game. Chỉ đổi phong cách truyện theo kiểu mới thôi."
- 26/12 19:59: "Các nhân vật trong truyện cũ làm đẹp lại luôn nhé. Ví dụ Cốm thì dùng model hay doozie.. dùng model mới đã làm lại trong phát minh"
- 26/12 20:00: "Làm xong thì update lại file model nhân vật trên repo luôn"
- 26/12 20:01: "Truyện cũ làm xong cũng tạo thư mục riêng như phát minh nhé, ko đè lại trong thư mục truyen-cu"
- 26/12 20:22: "Các truyện cũ làm lại ko cần phần thưởng nhé vì có trong game rồi. Chỉ truyện mới mới sinh ảnh phần thưởng nhé"
- 22/12 (ý): chuyển cảnh lướt nhẹ, nhân vật chạy sang khu mới, không cắt cảnh.

`truyen-cu/README.md` viết trước các lời này. **Chỗ khác nhau thì theo lời Boss ở trên:** README cho gộp, cắt câu và dùng model cũ, nay không còn đúng. Phần README còn đúng: các luật riêng ở mục 4 dưới đây, không làm lại phim, để trống mã game, không sửa `truyen-cu/`.

Boss đã duyệt thế nào ở truyện 10: xem chương 1 mẫu trước, rồi mới nhắn "Làm tiếp 29 chương". Với truyện sau, hãy hỏi một lần ở bước 4 (danh sách tên phải đổi), làm chương mẫu, gửi xem, rồi làm tiếp khi Boss gật.

## 4. Còn những truyện nào
Đếm bằng `khoa-loi.py` ngày 27/12/2026. "Câu hãng khác" là số chuỗi có tên nhân vật hãng khác, trong ngoặc là số câu đã có tiếng.

| Thư mục trong `truyen-cu/` | Mã | Chương | Chuỗi lời | Câu hãng khác | Cần biết trước |
|---|---|---|---|---|---|
| `02-le-hoi-viet-nam` | lehoi | 24 | 1.888 | 38 (24) | **Dễ nhất, nên làm trước.** Chủ yếu là Cốm, Ba, Mẹ, Sao Ước. Cô giáo 30 câu (nặn mới). Khoảng 20 nơi có thật. Sổ Ngày Vui có mặt cả 24 chương |
| `01-tam-ban-do-ky-thu` | com | 10 | 775 | 87 (73) | Ngắn. Phần lớn ở nhà Gabby, cả bối cảnh cũng của hãng khác |
| `04-kinh-thanh-cua-me` | kinhthanh | 30 | 2.442 | 0 | Khoảng 77 vai. Giữ nguyên lời Kinh Thánh và nguồn. Thiên Chúa không có hình người. Cốm, Sao Ước, Ba, Mẹ không bước vào cảnh Kinh Thánh |
| `05-vi-sao-quanh-em` | visao | 30 | 1.968 | 201 (194) | 30 phim ở `phim/` |
| `09-tham-tu-nhi` | thamtu | 30 | 1.913 | 311 (280) | Kính Lúp là vai chính, phải nặn lại có khớp. Doozie 73 câu ở 11 chương |
| `06-deo-va-bang-cuu-chuong` | cuuchuong | 21 | 2.439 | 100 (100) | 300 phép tính phải hiện trên màn hình. Không có lời chạm, câu kết. 3 đến 11 câu hỏi mỗi chương. Dẻo là vai chính: **dùng mẫu gốc, không nặn lại** (Boss, 28/12), khung đã cài sẵn cả nét mặt và lệnh giãn tay chân |
| `07-deo-va-bang-chia` | cuuchia | 17 | 2.676 | 150 (150) | Như trên, 409 phép tính. Dẻo em, Bé Dẻo, Dẻo là ba vai chính, **mẫu gốc, không nặn lại**, khung đã cài sẵn |
| `03-du-hanh-trai-dat` | traidat | 30 | 2.378 | 377 (357) | Doraemon nói nhiều nhất (693 câu), Nobita 264. 22 phim. Cỗ máy thời gian, túi thần kỳ cũng của hãng khác |
| `08-biet-doi-ti-hon` | cothe | 30 | 1.761 | 397 (381) | Doraemon 251 câu, Nobita 181. Cơ thể đúng vị trí thật, không máu me, không có chuyện tiêm vắc-xin. Màu từng bộ phận: `BANG-MAU-CO-THE.md` |
| `10-kho-bau-chu-nghia` | chunghia | 30 | 1.927 | 81 (63) | **Đã xong**, ở `kho-bau-chu-nghia/` |

Bảng này đếm ngày 27/12/2026. Từ đó đã có bản làm lại của `07` (`deo-va-bang-chia/`) và `08` (`biet-doi-ti-hon/`); `01`, `02`, `03` đang có người làm. Trước khi nhận một truyện, `git fetch`, xem gốc repo đã có thư mục làm lại của nó chưa, và hỏi người giao việc. Mỗi lần chỉ làm một truyện.

## 5. Các bước
Ví dụ dùng truyện `02-le-hoi-viet-nam`. Bước nào cũng có lệnh, thứ cần có, thứ làm ra, và cách biết đã đạt.

### Bước 1. Máy và khung
```bash
python3 -I CC/tao-bo-khung.py REPO 02-le-hoi-viet-nam /home/user/book
cd /home/user/book && chmod +x tools/*.sh tools/qa/*.sh && tools/cai-may.sh
```
- Làm ra: `/home/user/book` có bộ dựng, `loi/` đã khóa lời, `chNN/loi.js` cho mọi chương, `MOT-CHUONG.md` đúng tên truyện, `KE-HOACH.md` và `BOI-CANH.md` trống.
- Đạt khi: in đúng mã truyện và số chương, và `còn sót mã cũ: không`.
- Khung không có `shared/cover.webp` (ảnh bìa truyện 10 đã bỏ). Làm ảnh bìa sau khi xong chương mẫu, lệnh ở `CHUNG.md` mục 7.
- `/home/user/book` phải chưa có hoặc trống.

### Bước 2. Đọc truyện cũ một lần
Đọc `truyen-cu/<truyện>/MUC-LUC.md`, `doc/`, và `loi/vai.csv` (vai nào, mấy câu, chương nào). Xem `loi/bo-sung.json`: phép tính, phim, nguồn, hình của câu hỏi mà lời không nói ra.

### Bước 3. Khóa lời
Khung đã khóa sẵn. Không sửa `loi/khoa-loi.json`, không gõ lại câu nào vào kịch bản. Kiểm bất cứ lúc nào:
```bash
node tools/khung-chuong.mjs NN       # bộ xương kịch bản: mỗi trang một cảnh, mỗi câu một nhịp
node tools/tts.mjs
node tools/kiem-loi.mjs loi/khoa-loi.json . loi/doi-ten.json      # so từng ký tự
```
Đạt khi: `0 lỗi` **và số câu đã so đúng bằng số chuỗi** của các chương đang có kịch bản (vd chương lh01: `82 câu đã so`; cả truyện 02: 1.888). `0 câu đã so, 0 lỗi` là chưa kiểm gì: chương chưa có `chapter-script.js` không được tính.

### Bước 4. Nhân vật hãng khác
Làm mục 6. **Dừng ở đây hỏi Boss một lần** nếu truyện có câu trong `loi/cau-ten-hang.csv`. Trong lúc chờ vẫn làm được bước 5 và các vai không liên quan.

### Bước 5. Kế hoạch bối cảnh
**Điền `loi/BANG-BOI-CANH.json` cho cả truyện, chạy `node tools/kiem-chuong.mjs bang` tới khi in `đạt`, rồi mới được dựng hình.** Ghi chú thêm về lời buộc cảnh thì để ở `loi/KE-HOACH.md` và `loi/BOI-CANH.md`. Mẫu: bảng ở mục 6 của `KBCN/nguon/loi/KE-HOACH.md` và cả file `KBCN/nguon/loi/BOI-CANH.md`.
- Bối cảnh không lặp giữa các chương. Tô màu lại một khung cảnh cũ vẫn là lặp: máy so hình dáng, bỏ qua màu. Tra những gì đã dùng: `KBCN/nguon/loi/BOI-CANH.md`, `GAU/nguon/PLAN.md`, `BEP/nguon/PLAN.md`, `VET/nguon/PLAN.md`.
- Mỗi chương cũ có 4 đến 7 trang, còn thế giới 3D thường có ba khu a, b, c. Hai trang liền nhau dùng chung một khu thì đổi ánh sáng và góc máy. Khung tự chia khu theo thứ tự; cứ sửa lại theo lời: được quay về khu cũ (a, b, c, b, a), được thêm khu d. Cách chia và số đo: `THE-GIOI.md`.
- **Trò chơi:** trừ truyện 10, dữ liệu cũ không ghi việc bé làm. Tự thêm 2 đến 3 trò mỗi chương, trò nào cũng làm đổi một vật thật, gắn vào câu `l` có sẵn mà việc đó khớp với lời. Chữ gợi ý trên bảng trò (`hint`, `doneText`) được viết mới vì không ai đọc thành tiếng. Truyện 06, 07 có 3 đến 11 câu hỏi mỗi chương nên một trò là đủ.
- Tên trang có tên hãng khác (vd "Phố Doraemon đêm cuối năm") cũng phải đổi. Truyện 10 dùng "phố Đảo Đồng Hồ" cho nhà Doraemon. Đổi ở `title` của cảnh trong `chapter-script.js`.
- Nơi chốn của hãng khác (nhà Gabby, phòng Nobita) thay bằng nơi mới của bạn mới. Lời nhắc tên nơi đó cũng vào danh sách câu phải đổi.

### Bước 6. Nhân vật
Lấy theo bảng ở `MODEL.md`. Ai chưa có mẫu mới thì nặn trước khi giao chương. Gia đình Dẻo (truyện 06, 07, 08, 09) dùng mẫu gốc, khung đã chép và khai tên sẵn: đừng nặn, đừng tô lại. Chép vào `shared/models/cast/v2/<id>.glb`, khai tên và chiều cao trong `BAN` hoặc `FRIENDS` ở `shared/setup.js`.
- Bạn có mặt gần như mọi chương để trong `FRIENDS`, vd `['ba', 'Ba', 1.28]`. Chương vắng mặt bạn ấy thì ghi `away: ['ba']` trong kịch bản, nếu không là tải thừa (cửa 1). `khung-chuong.mjs` tự ghi dòng này cho bạn không có lời.
- Người còn lại để trong `BAN`, vd `co: ['Cô giáo', 1.24]`. Chiều cao là mét trong truyện, Cốm mới 0,95 (`MODEL.md`, mục Cốm mới).
- Đồ có mặt cả truyện (sổ, bản đồ, cây lớn dần) nặn một lần, để ở `shared/models/props/`, ghi tên vào `CHUNG` ở `shared/setup.js`.
- Đồ đội, đeo: ghi `mang: true` trong `hold` và đặt `offset` lên đầu (mẫu: mũ bảo hiểm, Phát Minh chương 36). Đội suốt cả chương thì nặn mẫu nhân vật đã đội sẵn vẫn gọn hơn.
- Cùng mã nhưng khác người: `co` là Cô giáo ở các truyện khác, nhưng ở truyện 10 bị đổi thành Bà cụ. `cu` và `baccu`, `rua` và `ongrua`, `bin` và `robotbin` cũng dễ lẫn. Luôn đối chiếu `loi/vai.csv`.
- Đạt khi: chụp cạnh Cốm thấy cùng một bộ, mặt có chiều sâu ở góc nghiêng, thử hết tư thế không lộ khe.

### Bước 7. Phần chung riêng của truyện này
Làm xong trước khi giao chương, vì subagent không được sửa phần chung:
- **Phim (03, 05):** khung chưa có trình phát phim, và `tools/mkpub.mjs` chưa chép `.mp4`. Phải thêm cả hai. Bé bấm mới phát, xong thì về lại đúng câu. Phim nặng 378 MB và 824 MB, nên để ngoài gói truyện và ghi địa chỉ trong một hằng số. Bảng phim ở `phim/PHIM.md`.
- **Phép tính (06, 07):** cần một bảng số chung hiện `phepTinh` cùng lúc với câu. 17 câu hỏi ở truyện 07 có `hinh`.
- **Kinh Thánh (04):** hiện `nguon` của từng trang.
- **Lễ hội (02):** cần pháo hoa (thêm vào `shared/emitters.js`), Sổ Ngày Vui, cây thông lớn dần. Đám đông thì dựng 4 đến 6 người đứng yên gộp vào `world.glb`, đừng thêm vào `cast`.

### Bước 8. Một chương mẫu
Chọn chương có đủ vai chính. Giao một subagent theo `MOT-CHUONG.md` và mẫu giao việc ở `CHUNG.md` mục 9. Đạt khi qua ba cửa và chính bạn đã xem tấm ghép. **Tạo link xem thử ngay** theo `LINK-XEM-THU.md`, gửi Boss link. Trước đó đổi `trinh-bay.json` (chữ thay ảnh bìa, năm màu) rồi `node tools/mktrang.mjs`, làm ảnh bìa truyện. 

### Bước 9. Các chương còn lại
Mỗi chương một subagent mới, tối đa 4 chương cùng lúc. Sau mỗi đợt: `walks.mjs` cho các chương vừa xong, xem tấm ghép, **cập nhật đúng link xem thử** (điều phối đăng, subagent không đăng), cập nhật `BAN-GIAO.md`.

### Bước 10. Đóng gói nhẹ và kiểm cả bộ
`CHUNG.md` mục 7. Số đo để so: truyện 10 có bản xem thử 2,2 đến 3,8 MB mỗi chương, trước khi tách gói nhân vật là 7,1 đến 8,9 MB.

Viết xong hai file này **trước** khi đóng gói:
- `DA-SUA-SO-VOI-BAN-CU.md`: chương nào đổi câu nào, chữ cũ, chữ mới, vì sao.
- `README-TICH-HOP.md`: đọc lại bản có sẵn, khung đã đổi mã và số chương nhưng ví dụ còn theo truyện 10.

### Bước 11. Đưa lên GitHub
`CHUNG.md` mục 8. Tên thư mục là tên truyện không dấu, vd `nhung-ngay-le-hoi/`. Kèm `nhan-vat/`: GLB mọi nhân vật mới và `NHAN-VAT.md` (mẫu ở `KBCN/nhan-vat/`).

## 6. Nhân vật của hãng khác
**Luật:** không dựng, không vẽ lại, không sửa model của họ, kể cả khi game chỉ dùng riêng. Thay bằng bạn mới do mình nghĩ ra. Bạn mới khác hẳn về loài, dáng và màu, không phải bản nhái.

Đã có người thay (dùng tiếp cho mọi truyện, để bé gặp lại bạn quen):

| Cũ | Mới | Cũ | Mới |
|---|---|---|---|
| Nobita | Tí (`ti`), sóc | Pandy | Khoai (`khoai`), chuột đồng |
| Shizuka | Mây (`may`), rái cá | Cakey | Nếp (`nep`), thỏ làm bánh |
| Jaian | Bắp (`bap`), gấu mật ong | Carlita | Đậu (`dau`), rùa con |
| Suneo | Nhím (`nhim`) | Peppa | Na (`na`), vịt con |
| Doraemon | Lịch Nhỏ (`lichnho`), quyển lịch biết nói | George | Ngô (`ngo`), em của Na |
| Gabby | Én (`en`), chim én khéo tay | | |

Cô giáo (`co`), Bác Cú, Bác Tanaka, Robot Bin là nhân vật của mình, giữ nguyên.

**Chưa có người thay, phải nghĩ bạn mới và hỏi Boss tên:** CatRat, Pillow Cat, Baby Box, DJ Catnip, Kitty Fairy, các bạn cún của nhà Doozie.
**Chờ Boss quyết:** Doozie. Boss từng bảo dùng model Doozie mới (26/12 19:59), nhưng sau đó mới thấy đây là nhân vật của phim Doozie's Doghouse. Xem `MODEL.md`.

Truyện 03 và 08 có Doraemon là người dẫn chính cả truyện. Lịch Nhỏ khi đó thành vai chính, và các món bảo bối phải thay bằng đồ mới. Nói rõ điều này khi hỏi Boss.

**Đổi tên thì câu có tên phải đọc lại.** Ở truyện 10 Boss chọn "Thu lại 63 câu" (26/12 20:17). Truyện khác vẫn phải hỏi, vì số câu khác. Cách lập danh sách:
1. Mở `loi/cau-ten-hang.csv`: mỗi dòng có mã câu, vai, chữ gốc, và cột "có giọng, phải thu lại". Các dòng `tentrang`, `tenchuong` ở cuối chỉ là chữ hiện trên màn hình. File này chỉ tìm tên trong chữ, nên đọc thêm `loi/vai.csv`: vai hãng khác mà lời không nêu tên thì không có trong đây (vd DJ Catnip ở lh22).
2. Điền cột `chuDeXuat`: chỉ thay tên và chỗ nào buộc phải thay theo (cách gọi, đồ vật của hãng). Giữ nguyên phần còn lại.
3. Đọc thêm một lượt lời của các vai đó: có câu không nêu tên nhưng nói về món của hãng (túi thần kỳ, chong chóng tre). Thêm vào danh sách.
4. Gửi Boss một tin: bao nhiêu câu, ở mấy chương, ai thay ai, 3 ví dụ. Kèm file CSV.
5. Boss gật thì ghi `loi/doi-vai.json` và `loi/doi-ten.json`, chạy `node tools/loi.mjs`.
```json
// loi/doi-vai.json: vai cũ -> [id mới, tên mới]
{ "nobita": ["ti", "Tí"] }
// loi/doi-ten.json: mã câu đầy đủ -> chữ mới
{ "lh03.t1.l2": "Tí ơi, ba ngày nữa cậu thi đó!" }
```
Hai file thật không được có dòng `//`. Mẫu: `KBCN/nguon/loi/doi-vai.json`, `doi-ten.json`, `cau-can-doc-lai.csv`.

Vai cũ đổi sang bạn mới mà câu không nêu tên thì chữ giữ y, tiếng cũ vẫn khớp chữ. Giọng có hợp bạn mới hay không là việc Boss nghe trong game.

## 7. Chỗ nhạy cảm, hỏi Boss cùng lúc với tên
- Truyện 02: Bác Hồ và Lăng Chủ tịch (lh10, lh19), hang đá Chúa Giêsu (lh24), Quốc kỳ. Mặc định đề xuất: không nặn chân dung người có thật, cho Ba, Mẹ kể trước khung cảnh thật.
- Truyện 04: các luật ở mục 4. Truyện 08: hình cơ thể; và **đi vào cơ thể ai**. Lời cũ cho cả nhóm vào người Nobita, là nhân vật của hãng khác. Bạn thay vào phải là một em bé người, không phải con vật, thì tim gan mới đúng hình.

## 8. Danh sách kiểm cuối
- [ ] Đủ số chương ở mục 4, tên chương y như `muc-luc.json`.
- [ ] `kiem-loi`: 0 lỗi. Số câu đổi đúng bằng số dòng trong `doi-ten.json`, và Boss đã gật.
- [ ] `node tools/kiem-chuong.mjs xet` in `NHẬN` đủ số chương.
- [ ] Màu: `mau.py` ra `ok` ở mọi chương. Trình bày: `node tools/qa/trinh-bay.mjs` ra `0 lỗi` cho cả truyện.
- [ ] Link xem thử là một link duy nhất, mở đủ chương, chỉ Boss mở được, đã ghi trong `BAN-GIAO.md`.
- [ ] `nang-chuong`, `sokhop`: 0 lỗi. `booktap`: ALL OK. Bản xem thử không quá 512 file.
- [ ] Không còn tên, model, đồ vật của hãng khác: `grep -nE "Nobita|Shizuka|Jaian|Suneo|Doraemon|Peppa|George|Gabby|Pandy|Cakey|Carlita|Cat[Rr]at|Pillow|Baby Box|Catnip|Fairy" ch*/loi.js ch*/chapter-script.js index.html` không ra gì.
- [ ] Phim, phép tính, nguồn Kinh Thánh hiện đúng trang (nếu truyện có).
- [ ] Mã game để trống, ghi "cần kiểm local". Không có phần thưởng.
- [ ] Thư mục riêng trên GitHub, `truyen-cu/` không đổi, đã so khớp với bản trên máy.
- [ ] Báo cáo nói rõ những gì chưa kiểm được (`CHUNG.md` mục 10).

Thiếu thư mục `cong-cu/` thì xin người giao việc. Đừng chép tay `kho-bau-chu-nghia/nguon` rồi sửa: mã của truyện 10 nằm rải ở hơn 20 file.
