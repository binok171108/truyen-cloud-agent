# Phần chung cho mọi truyện 3D của Cốm's world
Cập nhật 28/12/2026. Dùng cho cả hai việc: chuyển truyện cũ (`CHUYEN-TRUYEN-CU.md`) và làm truyện mới (`LAM-TRUYEN-MOI.md`).

**Chưa đọc [AGENTS.md](../AGENTS.md) ở gốc repo thì đọc trước.** Thứ tự bảy bước, bảng bối cảnh, lệnh kiểm `node tools/kiem-chuong.mjs` và những điều cấm nằm ở đó. File này chỉ nói thêm nội dung phải làm; chỗ nào khác nhau về thứ tự hay cách kiểm thì theo `AGENTS.md`.

**Thứ tự đọc:** file việc của bạn → file này → `BANG-MAU.md` (màu) → `THE-GIOI.md` (ba khu nằm ngang, chạy qua lại) → `TRINH-BAY.md` (mục lục, phụ đề, nút, khung hình) → `MODEL.md` (nhân vật, đồ vật có sẵn) → `LINK-XEM-THU.md` (khi chương đầu xong) → `MOT-CHUONG.md` trong bộ khung. Chỗ nào khác nhau thì lời mới nhất của Boss thắng, rồi tới file việc, rồi tới file này.

Mọi đường dẫn tính từ gốc repo `binok171108/truyen-cloud-agent`, trừ khi bắt đầu bằng `/`. Viết tắt:
- `KBCN` = `kho-bau-chu-nghia` · `VET` = `doi-cuu-ho-dong-vat-cua-vet-loa-phong-thanh` · `BEP` = `bep-quay-hoa-hoc-cua-noi-loc-coc` · `GAU` = `kho-bau-phat-minh-cua-gau-truc-mo-mang`
- `REPO` = nơi bạn clone repo, vd `/home/user/truyen-cloud-agent`
- `CC` = thư mục `cong-cu/` nằm cạnh file này
- `NN` = số chương hai chữ số

## 1. Ba cửa bắt buộc của từng chương
**`node tools/kiem-chuong.mjs NN` chạy cả ba cửa này và mọi lệnh kiểm khác, rồi ghi biên bản.** Các lệnh lẻ dưới đây để tìm chỗ hỏng cho nhanh. Chưa qua đủ ba cửa thì chưa được báo xong. Chạy lại cả ba sau lần sửa cuối.

| Cửa | Lệnh (trong `/home/user/book`) | Phải thấy |
|---|---|---|
| 1. Chương chỉ tải model có mặt trong chương | `node tools/mkpub.mjs /tmp/pub` rồi `node tools/qa/nang-chuong.mjs /tmp/pub` | `0 lỗi`. Bản xem thử 2,2 đến 4,5 MB mỗi chương. Trên 4,5 MB thì tìm món nặng |
| 2. Không ai đi xuyên tường, nhà, bàn, cột | `node tools/qa/walks.mjs NN` rồi `node tools/qa/runs.mjs NN` | `0 touch something`, rồi `0 spots, 0 through` |
| 3. Nhân vật không chồng lên nhau, lúc đứng và lúc chạy | `node tools/qa/pairs.mjs NN calm` và `node tools/qa/pairs.mjs NN fast`; `node tools/qa/poke.mjs NN` | `0 inside`, `0 jumps`; `0 spots` |

**Kèm ba cửa:** `python3 tools/qa/mau.py NN` ra `ok` (màu không đậm quá, không bạc quá) và `node tools/qa/trinh-bay.mjs NN` ra `0 lỗi` (không lệch kiểu trình bày).

**Chương đầu tiên qua cửa thì tạo ngay link xem thử** cho Boss, các chương sau cập nhật đúng link đó: `LINK-XEM-THU.md`.

Khi mới có dưới 5 chương, bỏ qua dòng `gói lõi shared/pack chở model…`. Dòng `có model không chương nào dùng`: xóa các GLB đó khỏi `shared/models/cast/v2` trước khi đóng gói lần cuối.

## 2. Lỗi đã gặp và cách tránh
Cột cuối là file đã sửa. Khung ở mục 3 đã lấy sẵn các bản này. Đừng chép lại bản cũ từ truyện khác.

### Nặng, xuyên, chồng
| Triệu chứng | Vì sao | Cách tránh khi dựng | File đã sửa |
|---|---|---|---|
| Chương nào cũng nặng 7 đến 9 MB | Gói chung chở đủ mọi nhân vật của cả truyện | `cast`, `props` chỉ ghi thứ có mặt trong chương. Bạn ít gặp nằm trong gói riêng `shared/ban-<tên>` | `KBCN/nguon/tools/mkpub.mjs`, `KBCN/nguon/shared/pack.js` |
| Đạo cụ nặng 170 đến 575 KB một món | 13 đến 40 nghìn tam giác (`GAU` ch01, ch02) | Đạo cụ 600 đến 2.600 tam giác | `tools/blender/claylib.py` |
| Chạy xuyên nhà, bàn (33 trong 41 chương `GAU`) | Đường chạy là đường thẳng, vật chưa khai là vật chắn | Tường tự dựng thì gọi `W.block(...)`. Không tắt bước `solidmap` trong `build.sh`. Chỗ đứng cách cột, chậu, tường từ 0,3 m. Lối sau bàn từ 0,6 m | `KBCN/nguon/shared/nav.js`, `nav-walk.js`, `tools/qa/solidmap.py` |
| Hai người lồng vào nhau (170 chỗ ở `GAU`, 363 chỗ ở `BEP`) | Không ai né ai, hai người cùng một đích | Hai người đứng cách nhau từ 0,65 m. Đừng `enter` trong 0,6 m quanh người còn đứng đó, dùng `delay` | `shared/crowd.js`, `tools/qa/pairs.mjs` |
| Hai bạn bay cắt nhau lúc đổi cảnh | Đổi thứ tự trái phải giữa hai cảnh | Giữ thứ tự, hoặc lệch z từ 0,45 | không có, tự xếp |
| Người giẫm qua đồ nhỏ | Vật thấp dưới 32 cm không phải vật chắn | Đặt đồ nhỏ ngoài lối chạy. Kiểm `node tools/qa/nho.mjs NN` ra `0 near passes` | `KBCN/nguon/tools/qa/nho.mjs` |
| Đồ vật đâm vào người khi mở, xoay | Tâm xoay sai, thiếu chỗ trống | Chừa chỗ trên cả quãng đường | `tools/qa/poke.mjs` |
| Phần xoay xuyên vỏ (lòng trứng, nắp nồi) | Phần trong to hơn chỗ hẹp nhất của vỏ | Phần xoay phải tròn và nhỏ hơn chỗ hẹp nhất. Chạy `node tools/qa/drive.mjs NN` rồi mở hình ở `/tmp/drive` ra xem | `tools/qa/drive.mjs` |

### Hình và nhân vật
| Triệu chứng | Vì sao | Cách tránh | File đã sửa |
|---|---|---|---|
| Khung cận cảnh lệch lên trên | Gọi `postupdate`, sự kiện này không bao giờ chạy | Dùng `prerender` | `KBCN/nguon/shared/chapter-kit.js` |
| Hai khu ngoài trọc cỏ, chỉ còn hoa | Gán `meshInstances` cho cỏ thì mất hộp bao vừa đặt, cỏ chỉ hiện khi giữa thế giới nằm trong khung hình | Đặt lại hộp bao sau khi gán. `node tools/qa/co.mjs NN` rồi mở hình ở `/tmp/co` xem đủ ba khu | `shared/stage.js` (`plantMeadow`) |
| Cỏ mọc xuyên gạch, bậc, sàn, dưới nước | Ô cỏ chưa trừ nền cứng | `python3 tools/qa/comat.py NN`, thêm `fix` trước số chương để dọn; `build.sh NN world` đã tự dọn. Cỏ nằm trong đá, tường: `python3 tools/qa/covat.py NN` | `tools/qa/comat.py`, `covat.py` |
| Cả chương không có cỏ | Mặt hồ đặt cao, từ -0,08 trở lên, làm xoá cỏ cả bãi phẳng | `worldlib.py` trong khung hiện nay chỉ xoá cỏ quanh hồ. Khung lấy từ trước 2026-12-28 thì chép lại file này rồi dựng lại `world` | `tools/blender/worldlib.py` |
| Máy quay nhảy giữa hai câu cận cảnh liền nhau, hoặc khi đổi cảnh ngay tại chỗ | `focus()` đổi đích ngay khi đang ở cận cảnh; `travelTo` chỉ lướt khi sang khu khác | Phải lướt. `node tools/qa/quay.mjs NN` ra `nhay 0` và `khung nhay 0`. Lướt có xuyên tường, cây không: xem `xuyen.py` ở mục 6 | `shared/chapter-kit.js`, `shared/choreo.js` |
| Mặt phẳng, tròn như cái đĩa | Mắt mũi vẽ lên mặt phẳng | Nặn khối trán, má, mũi, cằm. Xem cả góc nghiêng 45 độ, không chỉ chính diện | mẫu tốt: `REPO/huong-dan/nhan-vat/com-hanbok/com.glb` |
| Tay người như que cứng, đồ cầm dính vào mẩu tay | Cả cánh tay một khớp vai, ngắn, không khuỷu | Dùng mẫu có khớp tay và `shared/tay.js`; mục "Tay có khớp" trong `MODEL.md` | `shared/tay.js`, `tools/blender/taykhop.py` |
| Tay che mắt khi reo | Tay quá dài so với đầu | Thử tư thế `cheer`, `wave` ngay khi nặn xong | `tools/blender/cast_ban.py` |
| Người biến mất hoặc mờ sau khi qua cửa | Độ mờ không trả về 1 | Chờ hết đoạn mờ rồi mới soi | `shared/chapter-kit.js` |
| Phụ đề che chân, biển hiệu bị cắt nửa | Khung hình cố định | Người nói quay ba phần tư ra máy, không ai che. Biển hiệu thấy trọn hoặc không thấy | `engine/book-fixes.js` |
| Cả cảnh xám tím | `W.clay` thiếu tên `voxel=`, thành một khối đá khổng lồ | Luôn ghi `voxel=`, `tris=` | xem `KBCN/nguon/MOT-CHUONG.md` mục 6 |
| Đồ đục mờ dần thì xám đi | `fade` nửa chừng trên vật đục | Dùng `size` để hiện, ẩn | như trên |
| Màu đậm quá, chói | Tô mảng lớn bằng màu nhấn, dùng màu gốc | Lấy mã trong `BANG-MAU.md`, chạy `mau.py` | `CC/mau.py` |
| Cảnh xám, phẳng | Sợ đậm nên tô nhạt hết | Giữ một, hai điểm tươi, bóng rõ. `mau.py` báo `bạc màu` | như trên |
| Mỗi truyện một kiểu mục lục, ảnh bìa | Tự viết lại CSS, HTML | Chỉ đổi `trinh-bay.json` | `CC/trinh-bay/` |
| Phòng trống, vườn trống | Dựng đủ nhà rồi dừng | Mỗi phòng từ 8 món, mỗi khu từ 25 món, đủ bốn lớp xa gần | `GUIDE.md` trong bản nguồn |

### Trò chơi
| Triệu chứng | Vì sao | Cách tránh | File đã sửa |
|---|---|---|---|
| Chạm lướt là mất bước | Kit sang câu mới sau mọi cú chạm | Giữ cổng chờ. `play.mjs` không được in `SKIPPED_BY_TAP` | `engine/*-steps.js` |
| Chạm giữa màn hình không ăn | `.action-zone` phủ kín màn hình | Giữ bản vá | `engine/*-fixes.js` |
| Kéo xong vẫn báo sai | Ô sát nhau, `snap` quá rộng | `snap` khoảng 28, đặt thẻ gần ô của nó | `KBCN/nguon/shared/interact.js` |
| Nhảy tới câu sau thì cảnh sai | Trạng thái cuối chỉ đạt được khi chơi | Đặt lại trạng thái cuối ở `do` của câu sau | tự viết |

### Máy thật
| Triệu chứng | Vì sao | Cách tránh | File đã sửa |
|---|---|---|---|
| iPhone màn đen | Thuộc tính đỉnh 3 thành phần kiểu 8 hoặc 16 bit, WebGPU không có | Luôn ghi 4 thành phần. Chỉ nén bằng `quantize.py` của repo | `tools/blender/quantize.py` |
| Báo hỏng WebGPU khi mạng chậm | Đếm giờ từ lúc bắt đầu tải | Đếm sau khi app chạy | `shared/gpu-watch.js` |
| Sửa rồi mà máy vẫn chạy bản cũ | Bộ nhớ đệm | Tăng số `?v=` khi đổi file `shared/`, tăng `v` của chương khi đổi model | |
| Mẫu nén to gấp 7 lần hoặc trắng bệch | Tỉ lệ nằm ở nút gốc, màu 8 bit hiểu thành số thực | Không tự viết bước nén | `tools/blender/quantize.py` |

**Lỗi quy trình:** đừng chạy `build.sh` trong `timeout`. Chép nguồn xong thì `chmod +x tools/*.sh tools/qa/*.sh`. Trang xem thử tối đa 512 file. Ảnh webp trong repo đã nén lại, nên sửa trên bản nguồn của repo rồi đẩy, đừng trộn hai nơi.

## 3. Chuẩn bị máy và khung
Cần Linux, Node 22, Python 3.11, git. Công cụ ghi cứng thư mục `/home/user/book`.
```bash
git clone https://github.com/binok171108/truyen-cloud-agent REPO
python3 -m pip install numpy pillow          # chỉ cần khi dùng soi-glb.py và solidmap.py
```
Tạo khung ở `/home/user/book` bằng lệnh trong file việc của bạn, rồi:
```bash
cd /home/user/book && chmod +x tools/*.sh tools/qa/*.sh
tools/cai-may.sh        # cài bpy (Blender chạy lệnh), Playwright, Chromium từ gói npm @sparticuz/chromium
```
- `cai-may.sh` tải phần mềm từ PyPI và npm. Chỉ chạy khi môi trường của bạn cho phép. Bị chặn thì dừng và báo chủ việc, đừng tìm đường tải khác.
- Xong khi dòng cuối in số phiên bản bpy và Chromium.
- Không có Blender thì không dựng được cảnh. Không có Chromium thì không chụp, không chạy được cửa 2 (phần `runs`) và cửa 3. Khi đó không được báo chương nào là xong.
- Không sửa file bị khóa mã, danh sách ở `qa/engine-hashes.json`. Bản vá đặt ở file mới.
- Mở phiên làm việc ở `/home/user` hoặc gốc repo, không mở ngay trong `nguon/` hay `/home/user/book`: hook của kit ở đó đòi biên lai mà máy cloud không ký được.

## 4. Model: dùng lại, chỉnh, hay làm mới
Đọc `MODEL.md`, ảnh xem nhanh `MODEL-DUNG-LAI.jpg`. Ba ý chính:
- Tìm trong kho trước khi nặn: hơn 30 nhân vật, 130 người lớn, 2.000 đồ vật đã hợp kiểu mới.
- Gia đình Dẻo dùng mẫu gốc, không nặn lại. Chỉ Ông Rùa, Bé Sao, Cô giáo, Kính Lúp cần nặn mới.
- Không dựng, vẽ lại, sửa nhân vật của hãng khác.

## 5. Chuẩn hình và ngân sách
Bản đủ: `GUIDE.md` (chuẩn hình, lệnh kịch bản), `LOOK.md` (nhân vật), `README_AGENT.md` (luật kit v9) trong bản nguồn. Tóm tắt:
- Một thế giới 3D liền, ba khu cách nhau 11 đến 13 m. Máy quay lướt, nhân vật chạy sang khu mới. Không cắt cảnh, không dịch chuyển tức thì. Số đo, sơ đồ, cách viết: `THE-GIOI.md`.
- Mọi thứ di chuyển hay chạm được là model Blender thật, đúng chỗ, đúng cỡ, có thứ đỡ bên dưới.
- Truyện chờ tới khi bé làm xong. Luôn có nút "Giúp bé". Tẩy là vuốt thật.
- Lửa, dao, điện, thuốc, nước sâu do người lớn làm hoặc đứng cạnh.

| Mục | Mức |
|---|---|
| `world.glb` | tối đa 1.780 KB, đã nướng bóng |
| Lệnh vẽ mỗi cảnh | tối đa 150 |
| Câu mới viết | tối đa 34 chữ. Câu cũ đã khóa thì giữ nguyên dù dài hơn |
| Nút, vùng chạm | từ 44 px |
| Màn hình phải thử | 844×390, 844×340, 390×844 |

## 6. Kiểm một chương
Lệnh chốt là `node tools/kiem-chuong.mjs NN`, xem `AGENTS.md` bước 5 và 6. Các lệnh lẻ:
```bash
NOBAKE=1 tools/build.sh NN world props cast   # dựng nhanh, thử bố cục
node tools/mkindex.mjs NN
tools/qa/look.sh NN                           # mọi câu vào một tấm /tmp/NN.jpg, kèm lệnh vẽ, bảng màu, dòng MÀU
tools/build.sh NN world                       # bản nướng bóng, bắt buộc
tools/kiem.sh NN                              # nhanh: lời, trình bày, đường đi, chơi thử, chồng nhau
nohup tools/kiem.sh NN du > /tmp/NN_du.txt 2>&1 &   # đủ, đọc file khi xong
mkdir -p /tmp/duong; DUONG=/tmp/duong node tools/qa/quay.mjs NN   # máy quay: phải ra nhay 0, khung nhay 0
python3 tools/qa/xuyen.py NN                  # chạy sau quay.mjs: lướt không xuyên nhà, cây, phải ra xuyen 0
node tools/qa/co.mjs NN                       # cỏ đủ ba khu, không xuyên đồ, hình ở /tmp/co
node tools/qa/drive.mjs NN                    # hình lúc phần xoay, trượt dừng giữa chừng, ở /tmp/drive
tools/qa/gate.sh NN                           # cổng kit v9
```
`build.sh NN world` tự chạy `solidmap` để khai vật chắn và `comat.py fix` để dọn cỏ. Sửa `world.json` bằng tay thì chạy lại `python3 tools/qa/solidmap.py -- fix NN`. Chạy riêng một lệnh `node tools/qa/…` thì cần:
```bash
export LD_LIBRARY_PATH=/tmp NODE_PATH=/opt/node-tools/node_modules
```
Đạt khi: ba cửa qua; `quay.mjs` ra `nhay 0`, `khung nhay 0`; `xuyen.py` ra `xuyen 0`; cỏ hiện đủ ba khu; không `NOT_DONE`, `PAD_OUT`, `SKIPPED_BY_TAP`, `STUCK`, `ERR`; bảng màu mọi cảnh `ok`; dòng `MÀU cả chương` là `ok`; trình bày `0 lỗi`; world và lệnh vẽ trong mức; và bạn đã nhìn tấm ghép, không thấy gì lơ lửng, cắt cụt, xám, trống, bị che.

Báo lỗi được bỏ qua: V9-3, V9-5, V9-7 trên máy cloud (mục 10), và V9-6 ở màn dọc khi máy chậm, miễn là `thu.mjs NN 390x844 tro` qua.

## 7. Đóng gói cả truyện
```bash
bash -c 'export NODE_PATH=/opt/node-tools/node_modules LD_LIBRARY_PATH=/tmp; for n in 01 02 03; do timeout 60 node tools/qa/poster.mjs $n && bpy311 tools/poster.py $n; done'   # ảnh bìa từng chương
node tools/qa/poster.mjs 01 1600 640 && python3 -c "from PIL import Image; Image.open('/tmp/poster-01.jpg').convert('RGB').save('shared/cover.webp', quality=80)"   # ảnh bìa mục lục
node tools/mkbook.mjs 1 2 3        # số các chương đã xong, chương khác hiện mờ
node tools/tts.mjs                 # bảng lời
node tools/mkpub.mjs /tmp/pub      # bản xem thử
node tools/mkpub.mjs /tmp/game game        # bản đưa vào game
node tools/qa/nang-chuong.mjs /tmp/pub     # cửa 1
node tools/qa/sokhop.mjs /tmp/pub . && node tools/qa/sokhop.mjs /tmp/game .      # model trong gói khớp nguồn
node tools/qa/booktap.mjs /tmp/pub 1,2     # mở mục lục, vào ra chương
```
Viết xong `README-TICH-HOP.md` và `DA-SUA-…md` trong `/home/user/book` **trước** khi chạy `mkpub … game`, vì lệnh này chép chúng vào gói. Cả hai khung đều chưa có ảnh bìa `shared/cover.webp`, thiếu thì mục lục hiện ảnh vỡ.

Đạt khi: `nang-chuong` và `sokhop` in `0 lỗi`, `booktap` in `ALL OK`, bản xem thử không quá 512 file (`find /tmp/pub -type f | wc -l`).

**Link xem thử là bước bắt buộc ngay từ chương đầu**, không đợi xong cả bộ: làm theo `LINK-XEM-THU.md`. Lần sau cập nhật đúng link đó.

## 8. Đưa lên GitHub
Boss dặn 26/12: "Lần sau cứ làm xong truyện nào cứ push lên github. Mỗi truyện 1 thư mục". Mẫu cấu trúc: `KBCN/`.
```
<ten-truyen-khong-dau>/
  README.md            # trong có gì, bắt đầu từ đâu, còn thiếu gì
  game/<mã truyện>/    # nguyên /tmp/game
  nguon/               # /home/user/book, bỏ file tạm
  nhan-vat/            # GLB nhân vật mới + NHAN-VAT.md (truyện cũ làm lại)
  thiet-ke-phan-thuong/  # chỉ truyện mới
```
```bash
cd REPO && git fetch origin main && git switch -c truyen-<mã> origin/main      # Boss cũng tự đẩy lên repo này
mkdir -p <ten>/game && cp -r /tmp/game <ten>/game/<mã>
rsync -a --exclude _raw --exclude '*.raw.glb' --exclude '*.blend' --exclude __pycache__ --exclude .published.json --exclude node_modules /home/user/book/ <ten>/nguon/
git add <ten> && git status --short | grep -v " <ten>/"     # phải không in gì: chỉ đụng thư mục truyện mình
du -sh <ten>; find <ten> -size +50M                          # không có file trên 50 MB
git commit -m "<Tên truyện>: <số> chương, bản game và nguồn" && git push -u origin truyen-<mã>
```
- Không sửa `truyen-cu/` hay thư mục truyện khác.
- Bốn truyện đã xong đều nằm trên `main`. Được phép vào `main` hay chỉ nhánh riêng là do người giao việc nói; chưa nói thì đẩy nhánh `truyen-<mã>` và hỏi. Đẩy xong thì `git fetch` và so `git rev-parse HEAD` với bản trên GitHub.
- Repo công khai. Không đưa lên: ảnh người thật của gia đình, email, khóa, mật khẩu, file tạm.
- Ngày 27/12 bản `nguon` của `KBCN` nặng 138 MB. Nặng hơn nhiều thì xem lại file tạm.

## 9. Chia việc cho đỡ tốn token
Boss dặn 26/12: "Mỗi phiên 1 chương đc ko vì các chương nó ko liên quan với nhau lắm".
- **Một phiên điều phối** giữ `shared/ tools/ engine/ loi/`, bảng kế hoạch, đóng gói, đẩy GitHub. Không đọc mã từng chương.
- **Mỗi chương một subagent mới**, chỉ ghi trong `chNN/` và `/tmp/NN_*`. Máy 4 nhân thì tối đa 4 chương cùng lúc.
- Làm xong **một chương mẫu** rồi mới nhân ra. Sửa phần chung xong hẳn rồi mới giao chương.
- Subagent báo tối đa 8 dòng. Điều phối chỉ mở tấm ghép `/tmp/NN.jpg`.

Mẫu giao một chương (đổi chỗ trong ngoặc nhọn):
```
Làm trọn chương <NN> của truyện "<tên>". Nguồn ở /home/user/book, repo ở <REPO>.
Đọc /home/user/book/MOT-CHUONG.md, làm đúng thứ tự trong đó. Đọc thêm mục 1 và 2 của <đường dẫn CHUNG.md>.
Chỉ ghi trong /home/user/book/ch<NN>/ và /tmp/<NN>_*. Không sửa phần chung, không cài gói, không đăng, không đẩy, không gọi công cụ mcp__.
Bối cảnh đã chia cho chương này: <dòng kế hoạch>. Hai chương kề dùng: <…>, <…>.
Xong khi `node tools/kiem-chuong.mjs <NN> soi` in ĐẠT và có ch<NN>/qa/bien-ban.json. Dán nguyên dòng đó vào báo cáo. Báo tối đa 8 dòng: đạt hay chưa, bối cảnh, trò chơi, số đo ba cửa, chỗ chưa ưng, lỗi phần chung.
```
Mẫu bàn giao `BAN-GIAO.md` ở gốc `/home/user/book`, cập nhật sau mỗi đợt:
```
# Bàn giao <truyện>, <ngày giờ>
Xong: ch… (đã qua ba cửa) · Đang làm: ch…, dừng ở bước … · Chưa: ch…
Phần chung đã sửa: file, lý do, ?v= mới
Đã quyết: … (lời Boss, ngày) · Đang chờ Boss: …
Bước kế tiếp: … · Nhánh GitHub: …
Link xem thử (một link duy nhất, cập nhật đúng link này): url … · slug … · version … · đang mở ch… · … file
```

## 10. Điều máy cloud không kiểm được
Ghi rõ trong báo cáo, đừng nói là đã đạt:
- iPhone thật: tốc độ khung hình, cảm giác chạm, nóng máy.
- V9-5: Safari (WebKit). V9-7: biên lai kiểm định, chỉ ký khi mọi mục qua. Cả hai phải chạy trên máy Boss.
- V9-3: WebGPU ở máy cloud chạy bằng phần mềm. `webgpu.mjs` chỉ cho biết mở được và không lỗi.
- Mã bản đồ, trò chơi, phần thưởng trong game: để trống, ghi "cần kiểm local", không đoán.

Boss dặn 23/12: "Tôi muốn fix chạy đc trên webgpu của safari ko phải chuyển qua hết webgl". Đừng né lỗi bằng cách đổi mặc định sang WebGL.

## 11. Cách làm việc với Boss
- Tiếng Việt, ngắn, kết quả trước. Báo khi xong cả bộ hoặc khi kẹt thật.
- 26/12: "Có lỗi gì fix luôn ko phải làm xong rồi mới báo có lỗi cần fix hỏi có cần fix ko là ko đc nhé".
- 26/12: "Làm gì thì làm riêng theo truyện, ko làm chung hai truyện".
- 26/12: "Truyện làm trên này ko làm tts nên đừng quan tâm giọng nữa". Không tạo giọng, không tính thu giọng là việc còn lại.
- 25/12: Boss chê file zip lớn. Gửi bản nhẹ, dưới 30 MB, hoặc đưa lên repo.

## 12. Lệnh nào đã chạy thử
- Chạy lại ngày 27/12/2026 khi viết file này: `CC/*` (gồm `mau.py`, `trinh-bay.mjs`, `mktrang.mjs`, `xem-thu.mjs`, `nen-deo.py`), `loi.mjs`, `tts.mjs`, `kiem-loi.mjs`, `mkindex.mjs`, `mkbook.mjs`, `mkpub.mjs`, `walks.mjs`, `solidmap.py`, `sokhop.mjs`, `nang-chuong.mjs`.
- Chỉ chạy khi làm `KBCN` ngày 26 đến 27/12/2026, **chưa chạy lại** vì máy viết không có Blender và Chromium: `cai-may.sh`, `build.sh`, `look.sh`, `kiem.sh`, `runs`, `pairs`, `poke`, `drive`, `play`, `thu`, `nho`, `webgpu`, `booktap`, `poster`, `gate.sh`.
- Công cụ ghi cứng `/home/user/book`: `build.sh`, `kiem.sh`, `look.sh`, `playall.sh`, `mot-chuong.sh`, `cai-may.sh`, `solidmap.py`, `pages.py`, `beast.py`. Đặt khung chỗ khác thì phải sửa hết.
- 02/01/2027: hai lệnh tạo khung, `build.sh`, `look.sh`, `kiem.sh NN du`, `kiem-chuong.mjs` chạy lại trọn trên máy có Blender và Chromium. Gặp lỗi khung thì sửa ở `huong-dan/cong-cu/` trên repo, chạy `cap-nhat.py`, ghi vào `BAN-GIAO.md`.
