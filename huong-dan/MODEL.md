# Model: dùng lại, chỉnh, hay làm mới
Cập nhật 28/12/2026. Viết tắt `KBCN` `VET` `BEP` `GAU` `REPO` `CC` giải thích ở đầu `CHUNG.md`.

Ảnh xem nhanh: `MODEL-DUNG-LAI.jpg` cạnh file này (Cốm trong ảnh là mẫu cũ, Cốm mới ở `COM-MOI.jpg`). Xem model bất kỳ mà không cần Blender:
```bash
python3 -I CC/soi-glb.py /tmp/xem.jpg 5 360 300 20 0 REPO/huong-dan/nhan-vat/com-hanbok/com.glb=Cốm REPO/KBCN/nhan-vat/ti.glb=Tí
```
(số cột, cỡ ô cao, cỡ ô rộng, góc xoay theo độ, 0 = phóng mỗi mẫu vừa ô)

## Cốm mới, mặc hanbok (Boss chọn 28/12/2026)
**Mọi truyện, cũ làm lại hay mới, đều dùng Cốm này.** Ảnh: `COM-MOI.jpg` cạnh file này. Truyện agent nào làm thì agent đó tự thay.
- **File:** `REPO/huong-dan/nhan-vat/com-hanbok/com.glb`, đi cùng `tay.js` trong đó. Đây là bản chuẩn: thấy `com.glb` ở nơi khác trong repo khác bản này thì đó là Cốm cũ, đừng lấy.
- **Dáng:** tóc bob nâu có mái, băng đô hoa hồng, áo hồng tay kẻ, váy tím dài, giày vàng. Lời Boss: "Giữ bộ này". Không nặn lại, không vẽ lại mặt, không đổi bộ đồ, không dùng `asset-chung/com-game.glb` cho truyện. Màu đã chỉnh theo Ba, Mẹ, đừng tô lại.
- **Số đo:** 614 KB, 14.125 tam giác, ảnh màu 1536, 19 khớp cùng tên với Ba, Mẹ, chớp mắt và nói được. Nặng hơn mức 150 đến 330 KB của bạn khác, chấp nhận riêng cho Cốm. Đã nén, đừng chạy `quantize.py`.
- **Cao trong truyện 0,95** (tính cả bông hoa), thay cho 0,82 của Cốm cũ.

Thay vào một truyện:
1. Chép `com.glb` vào `shared/models/cast/v2/`, `tay.js` vào `shared/`. Hai file này đi cùng nhau, thiếu `tay.js` mới thì ống tay đâm vào váy. Khung tạo bằng `CC/tao-bo-khung.py`, `CC/tao-truyen-moi.py` đã có sẵn Cốm này, bỏ qua bước 1. Sửa chiều cao Cốm thành 0,95 trong `shared/setup.js`, tăng số `?v=` của model ở cả `shared/setup.js` lẫn `tools/mkindex.mjs` rồi chạy lại `mkindex.mjs`. Truyện chưa có tay khớp: làm theo mục "Tay có khớp" bên dưới trước.
2. Váy dài: xem lại chỗ Cốm ngồi, leo, cúi, cầm đồ trước bụng, để váy và tay áo không xuyên bàn ghế. Bông hoa cao hơn đầu, chừa chỗ ở khung cận.
3. Cảnh cần đồ riêng theo cốt truyện (lặn, tuyết, đồ hóa trang) thì giữ đồ theo truyện, ghi vào danh sách cho Boss xem.
4. Tìm lời có nhắc áo, váy, tóc cũ của Cốm. Truyện khóa lời thì liệt kê, không tự đổi.
5. Chạy `pairs`, `walks`, `runs`, `tay-soat`, `play` cho mọi chương, soi hình từng câu, chụp lại ảnh bìa chương và bìa truyện.

Đã chạy trọn một chương (chương 5 Kho Báu Chữ Nghĩa) trên máy cloud không lỗi. Chưa thử trên iPhone thật (28/12).

## Dùng ngay
| Nhóm | Ở đâu |
|---|---|
| **Cốm** | `REPO/huong-dan/nhan-vat/com-hanbok/com.glb` và `tay.js`, xem mục ngay trên |
| Sao Ước, Bác Cú, Bác Tanaka, Robot Bin | `KBCN/nhan-vat/{sao,baccu,tanaka,bin}.glb` |
| **Ba, Mẹ của Cốm** | `REPO/huong-dan/nhan-vat/ba-me/{ba,me}.glb`, mẫu mới Boss duyệt 29/12, xem mục "Ba, Mẹ mới" ngay dưới bảng này. Từ 28/12 tay của **Cốm, Ba, Mẹ, `covi`** có khuỷu, cổ tay, ngón (19 khớp): bốn mẫu này phải đi cùng `shared/tay.js` và `shared/nguoilon.js`, khung mới đã lấy sẵn. Xem mục "Tay có khớp" bên dưới. `GAU/nguon/ch40/models/cast/bo.glb` là cùng file với `ba.glb` |
| **Gia đình Dẻo**: Dẻo, Dẻo em, Bé Dẻo | mẫu gốc `truyen-cu/nhan-vat/{deo,deo-em,be-deo}.glb`, mặt ở `truyen-cu/nhan-vat/mat-deo/`. Boss dặn 28/12: "Gia đình dẻo ko nặn lại nhé". Cách đưa vào khung ở ngay dưới bảng |
| Bạn thay cho nhân vật hãng khác | `KBCN/nhan-vat/{ti,may,bap,nhim,en,khoai,nep,dau,na,ngo,lichnho}.glb` |
| Vai phụ | `KBCN/nhan-vat/{bacu,khach1,khach2,covi,mot}.glb` |
| Con vật có khớp | `KBCN/nhan-vat/{gacon,khi,nghe,kien}.glb`; các loài khác ở `VET/nguon/ch*/models/props/` (ếch, ong, voi, cá heo, hươu, cú, ngỗng, gấu…) |
| Người lớn | khoảng 130 mẫu ở `{GAU,BEP,VET}/nguon/ch*/models/cast/`. Mượn dáng, đặt tên khác. Không lấy nhà phát minh có thật làm vai khác |
| Cây, hoa, thú nhỏ trang trí | `KBCN/nguon/shared/models/set/{garden,summer,winter}.glb`, đặt bằng `tools/autodress.mjs` |
| Đồ vật | hơn 2.000 món ở `*/nguon/ch*/models/props/`. Xem bằng `soi-glb.py` trước khi nặn món mới |
| Ảnh vân bề mặt | `KBCN/nguon/shared/tex/*.webp` |

Cách dùng: chép GLB vào `shared/models/cast/v2/` (bạn đi nhiều chương) hoặc `chNN/models/cast|props/` (một chương). Mẫu trong repo đã nén, không nén lần nữa.

**Ba, Mẹ mới (Boss duyệt 29/12/2026).** Ảnh: `BA-ME-MOI.jpg` cạnh file này. Mọi truyện có Ba, Mẹ đều dùng hai mẫu này; truyện agent nào làm thì agent đó tự thay.
- **File:** `REPO/huong-dan/nhan-vat/ba-me/ba.glb` (564620 byte) và `me.glb` (516292 byte). Đây là bản chuẩn: thấy `ba.glb`, `me.glb` ở nơi khác trong repo khác hai file này thì đó là mẫu cũ, đừng lấy. `truyen-cu/nhan-vat/{ba,me}.glb` là mẫu của truyện cũ, không dùng cho truyện làm lại.
- **Dáng:** Ba tóc cắt sát, kính tròn gọng mảnh, áo thun vàng in ngôi sao, quần xanh đen. Mẹ tóc nâu buộc sau, áo sơ mi xanh, quần ngắn màu kem. Model Boss gửi: không nặn lại, không vẽ lại mặt, không đổi bộ đồ.
- **Cao trong truyện:** Ba 1,28, Mẹ 1,24, bằng mẫu cũ, nên không phải dời chỗ đứng. 19 khớp cùng tên, đi cùng `tay.js`. Ba 551 KB, Mẹ 504 KB, đã nén, đừng chạy `quantize.py`.
- **Thay vào truyện:** lấy bản mới nhất của nhánh `main` trước, chép đè hai file vào `shared/models/cast/v2/` (hoặc `chNN/models/cast/`; khung dựng trước 29/12 còn mẫu cũ ở đó), tăng số `?v=`, chụp lại ảnh bìa các chương có Ba, Mẹ, chạy `tay-soat`, `play`, soi hình từng câu. Lời nào nhắc tóc dài hay áo đen của Mẹ thì xem lại.
- **Khung:** `CC/tao-bo-khung.py` tự lấy hai mẫu này. `CC/tao-truyen-moi.py` không kèm Ba, Mẹ: truyện nào cần thì chép vào theo dòng trên.
- **Miệng lúc nói:** chỉ có răng trên và khoang tối, không lưỡi. Mảng hồng sát môi dưới từng bị Boss chê là giống lè lưỡi.
- Trên áo Ba không in chữ hay hình của hãng nào.

**Tay có khớp (Cốm, Ba, Mẹ, `covi`).** Kịch bản viết như cũ: `pose`, `walk`, `hold` ở `FRONT`. Mã tự gập khuỷu, xoay cổ tay, đặt đồ vào lòng bàn tay, chuyển dáng mượt.
- Tranh, ảnh, bưu thiếp, thẻ chữ (mỏng, bè ngang): `tay.js` bản 29/12 tự cho Cốm cầm hai mép và ngả tấm ra khỏi váy. Bề ngang vừa tay là khoảng 0,3 đến 0,42 m, to hơn thì tay đỡ ở mép dưới.
- Khăn quàng: ghi `hold: { socket: 'FRONT', offset: [0, 0.066, 0.004], mang: true }`, thiếu `mang` thì Cốm cầm khăn trên tay. Muốn vừa quàng khăn vừa cầm món khác thì lấy `shared/choreo.js` của truyện Vẹt.
- Đặt món đang cầm xuống: cho bạn đó quay về chỗ đặt trước, rồi mới buông, để món đồ không quệt tay hay tóc: `['pose', 'com', 'holdShow', [chỗ đặt]], ['delay', 480, ['drop', 'com']], ['delay', 480, ['put', …]], ['delay', 900, ['pose', 'com', 'reachTouch', …]]` (mẫu: KBCN chương 21, cảnh 4). `tay.js` tự mở tay ra rồi mới hạ.
- Người ngồi bàn: ghi `taban: <độ cao mặt bàn>` cho người đó trong `startActors`, tay nghỉ sẽ đặt lên bàn (mẫu: chương 12, cảnh 4 của KBCN).
- Đồ cầm thì để `hold` ở chỗ mặc định (`FRONT`), đừng dùng `L`, `R` cho Cốm: hai chỗ đó không nằm trong lòng bàn tay mới. Món cao quá 25 cm sẽ che miệng, thu nhỏ lại.
- Đồ đeo trên người (mũ, ba lô) ghi thêm `mang: true` trong `hold`; xe cưỡi ghi `yen: [x, y, z]`, là chỗ tay phải nắm tay lái, đo từ nền dưới chân. Mã để món đồ đúng chỗ kịch bản đặt, tay tự nắm tay lái. Cần dòng gắn cờ trong `shared/choreo.js`. Mẫu: Phát Minh chương 36.
- Kính gắn vào đầu Cốm: đầu nhỏ hơn mẫu cũ khoảng một nửa. Mẫu: Bếp Quậy chương 8.
- Bướm trong `shared/dress.js` của Phát Minh tự nhấc lên khi sắp bay ngang mặt ai; truyện mới lấy bản này.
- Truyện làm trước 28/12 muốn dùng Cốm mới: chép 4 GLB vào `shared/models/cast/v2/`, `tay.js` vào `shared/`; trong `shared/crowd.js` gọi `tay(all, elapsed, h)` ngay sau `step0(elapsed, dt)`; chiều cao Cốm 0,95; nâng số `?v=`. Rồi chạy các phép kiểm dưới đây cho mọi chương. Quên `tay.js` thì tay sẽ thẳng đơ.
- Người lớn mới: `tools/blender/taykhop.py` (`xuong`, `canhtay`), rồi thêm một dòng vào bảng `NGUOI` trong `tay.js`.
- Kiểm: `node tools/qa/tay-soat.mjs NN` (tay xuyên đồ, chạm người khác, che mắt, giật), `node tools/qa/tay.mjs OUT "idle,cheer>clap" 0,45,90` (hình từng tư thế và lúc chuyển), `node tools/qa/tay-anh.mjs NN OUT` (cắt cận từng người ở mọi câu).

**Gia đình Dẻo, giữ nguyên hình dáng, màu, nét mặt.** `CC/tao-bo-khung.py` tự làm khi truyện có vai này (06, 07, 08, 09). Khung khác thì:
```bash
python3 -I CC/nen-deo.py REPO /home/user/book      # ra shared/models/cast/v2/{deo,deoem,bedeo}.glb và mat-deo/*.webp
cp CC/deo.js /home/user/book/shared/deo.js         # rồi gọi giaDinhDeo(all, elapsed, h) ngay sau grownUps(...) trong shared/crowd.js
```
- Đã kiểm: đủ 9 khớp đúng tên, mọi phần lưới gắn đúng khớp thân, đầu, tay, chân nên đi và làm tư thế được. `nen-deo.py` chỉ đổi cách ghi số: 465, 532, 537 KB còn 282, 322, 325 KB; hình trước và sau giống nhau, ảnh mặt giữ từng điểm ảnh.
- **Đừng chạy `quantize.py`** cho ba mẫu này: lệnh đó bỏ ảnh trong file, mất mặt.
- Mặt là một mảnh ảnh trong suốt, khớp `mouth`, `eyes` không kéo được. `shared/deo.js` thay ảnh khi nói, chớp mắt, reo, ngạc nhiên.
- Tay chân giãn dài bằng lệnh kịch bản `['gian', 'deo', { tay: 1.6, chan: 1.4 }]`. Bàn tay cũng dài theo, nên giữ dưới 1,8.
- Cao trong truyện: Dẻo 0,84 m, Bé Dẻo 0,70, Dẻo em 0,50 (Cốm 0,95, tính cả bông hoa).
- `qa/glb-mesh-qa.mjs` báo `PRIM_AREA_EXCEEDED` vì dáng Dẻo tròn đều. Bỏ qua, đó là thiết kế gốc. Cổng kit không chạy lệnh này.
- Chưa thấy trên trình duyệt: chương đầu có Dẻo phải soi mặt, chớp mắt, giãn tay ở `look.sh` và `play.mjs`.

## Dùng được nhưng phải chỉnh
- Đồ của `GAU` ch01, ch02: đẹp nhưng quá nặng, phải giảm tam giác.
- Hàm dựng cảnh trong `ch*/src/world.py`: chép hàm (cây, dù, quầy), không chép cả khu cảnh.
- Đồ có chữ hoặc mặt người: đọc kỹ chữ, xem có hợp truyện không.

## Làm lại cho hợp kiểu mới
- Ông Rùa, Bé Sao, Cô giáo, Kính Lúp. Mẫu ở `truyen-cu/nhan-vat/` chỉ để nhìn dáng.
- Trừ gia đình Dẻo, mọi mẫu khác trong `truyen-cu/nhan-vat/` và `*/nguon/models/cast/` là kiểu cũ. Đừng dùng.
- Nhân vật bay hoặc không có chân (mây, sao, bút): vẫn dùng tên khớp trên, thiếu chân được. Khai thêm `{ hover: true, yHover: 1.2 }`. Mẫu ở `KBCN/nguon/tools/blender/`: `sao` trong `cast_main.py`, `butlong` trong `cast_cn.py`.
- Vai chưa có mẫu nào (Bé Lợi Khuẩn, Sâu Răng, Cô Tiên…): làm mới.

Cách nặn: bạn thú xem `KBCN/nguon/tools/blender/cast_ban.py`, người lớn `people2.py`, con vật `VET/nguon/tools/blender/beast.py`, đồ vật `claylib.py`.
```bash
bpy311 tools/blender/cast_ban.py -- /tmp/ra ti,may      # xuất hai bạn mẫu ra /tmp/ra
```
Đạt khi: đủ 9 khớp `root spine head armA armB legA legB mouth eyes`, 5 đến 9 nghìn tam giác, 150 đến 330 KB, màu là ảnh WebP trong file, thử đủ tư thế không lộ khe, không che mắt.

## Không được dùng, vẽ lại hay sửa
Nhân vật của hãng khác: Doraemon, Nobita, Shizuka, Jaian, Suneo, Peppa, George, Gabby, Pandy, Cakey, Carlita, CatRat, Pillow Cat, Baby Box, DJ Catnip, Kitty Fairy. Lý do và cách thay ở `CHUYEN-TRUYEN-CU.md` mục 6.
- **Doozie, Pixie Pup, Puggie Paws** đang có trong bốn truyện đã xong, nhưng Doozie và Puggie Paws là nhân vật của phim Doozie's Doghouse (DreamWorks). Pixie Pup có thể cũng vậy, chưa xác nhận. Đừng đưa vào truyện mới. Gặp trong truyện cũ thì liệt kê câu và hỏi Boss một lần.
- Tránh thêm: gạch nhựa ở `GAU` ch21 (giống LEGO), thẻ có hình Puggie ở `KBCN` ch24, ch27.
