# BẢN THỬ, CHƯA ĐƯA VÀO TRUYỆN

Dừng ngày 2027-01-02. Thư mục này chỉ để lưu, bản game ở `../game/` và mã nguồn ở `../nguon/` không dùng gì ở đây.

- **Bản mát máy** (`mat-may/mat-may.js` + `mat-may/shared.diff`): hạ nhịp vẽ, hạ độ nét, thưa cỏ, mới thử ở chương 24. Còn chờ so độ nóng trên iPhone thật rồi mới quyết.
- **Gộp lệnh vẽ** (`gop.js` + `stage.js.diff`): ít lợi, nên để nguyên.
- **Hai file diff** tính từ mã nguồn ở commit 7054959. `../nguon/` đã đổi sau đó (cỏ, máy quay, khung ảnh), nên phải nối tay, đừng áp thẳng.
- **Công cụ** `cpu.mjs`, `pixels.mjs`, `pixdiff.py`, `wgsl.mjs`, `mat-may/*.mjs`: chép vào `nguon/tools/qa/` rồi mới chạy, vì chúng dùng `lib.mjs` ở đó.
- **Phần sửa cỏ mất và máy quay nhảy** kể ở cuối trang đã nằm trong `../nguon/shared/` và `../game/`. `draws.mjs`, `co.mjs`, `comat.py`, `quay.mjs` ở `../nguon/tools/qa/`, nên không chép lại đây. Đường dẫn `bephoahoc/book` bên dưới nghĩa là `../nguon`.

---

# Giảm lệnh vẽ (thử trên chương 24 Bếp Quậy, 2026-12-28)

**Kết luận:** gộp được nhiều mà hình không đổi, nhưng thời gian script mỗi khung hình trên máy cloud chỉ giảm khoảng 0,04 ms (0,55 xuống 0,51 ms, cả khung có 16,7 ms). Chưa đo trên iPhone. Mặc định: để nguyên các truyện đã giao; chỉ gắn `gop.js` khi iPhone thật cho thấy bản gộp mượt hơn.

## Con số của kit nghĩa là gì
- `draws` trong `shots.mjs`, NOTES.md và trần 150/165 **có tính cả lượt bóng**, vì ảnh chụp ngay sau khi nhảy cảnh. Chương 24: 143 = 102 lệnh vẽ hình + 41 lệnh vẽ bóng.
- Bóng chỉ vẽ lại khi vào cảnh và cứ 8 khung một lần lúc lướt cảnh. Khung thường không có 41 lệnh đó.

| Chương 24 | Trước | Sau |
|---|---|---|
| Khung nặng nhất kiểu kit đếm (s2b1) | 143 | 47 |
| Khung thường, cảnh nặng nhất (s2b1) | 102 | 45 |
| Khung thường, cả 23 câu | 50 đến 102 | 29 đến 45 |
| Cao nhất lúc lướt cảnh | 125 | 46 |
| Lượt bóng | 41 | 2 |
| Tam giác s2b1 | 369 nghìn | 382 nghìn (câu khác tăng 3 đến 28%, vì gộp to thì bớt loại phần ngoài khung) |

Chạy thử không sửa gì thêm trên ch03 (123 xuống 47) và ch18 (câu nặng nhất trong 4 câu đo: 116 xuống 34), hình cũng khớp.

## Thứ thật sự nặng
Cảnh 2 chương 24: cỏ và hoa chiếm 227 nghìn trong 369 nghìn tam giác, dù chỉ khoảng 9 lệnh vẽ. Nếu máy thật giật, giảm cỏ hoa ở cảnh rộng hoặc độ phân giải trước, rồi mới tới lệnh vẽ. Chưa thử việc này.

## Cách gộp (`gop.js`, thêm vào `shared/`, nối theo `stage.js.diff`)
1. **Bối cảnh:** các mảnh không hoa văn của một khu thành một mesh; mảnh có hoa văn gom theo hoa văn cho mọi khu. Kiểu tô (gỗ, đá, lá...) ghi vào kênh alpha còn trống của màu đỉnh, một shader chứa đủ các kiểu và chọn theo đỉnh. Giữ lightmap, gió của lá. Đồi xa và đèn phát sáng để riêng.
2. **Bóng:** hai mesh chỉ đổ bóng, thêm bằng `layer.addShadowCasters`, không vẽ lên màn hình.
3. **Đồ vật, chậu cây, bướm, bóng chân:** mỗi khu một mesh, vị trí từng món đọc từ entity của nó mỗi khung. Ẩn hiện thì viết lại danh sách tam giác. Món đang phát sáng, mờ dần hoặc đổi vật liệu tự tách ra vẽ riêng, xong lại nhập vào. Kính, nước, nhân vật không gộp.

Bẫy đã gặp:
- Batching của engine tính sai pháp tuyến khi món bị bóp không đều, nên thay chunk `normalVS`.
- Món lật gương (cánh bướm) phải đảo chiều tam giác, và chiều lật chỉ biết sau khung đầu.
- Thuộc tính đỉnh luôn 4 byte, không có kiểu 3 thành phần 8/16 bit.
- Gộp chạy lúc tải trang: thêm khoảng 110 đến 150 ms trên máy cloud. Muốn bớt thì gộp sẵn lúc xuất GLB.

## Kiểm
- `draws.mjs NN`: lệnh vẽ, tam giác từng câu, tách loại và lượt bóng.
- `pixels.mjs NN OUT '&gop=ab'` rồi `pixdiff.py OUT/truoc OUT/sau`: chụp cùng một khoảnh khắc hai cách rồi so từng điểm. `TRAVEL=1` chụp lúc lướt cảnh. Chương 24: 23 câu × 2 lúc, thêm màn dọc và lướt cảnh; lệch rõ (trên 16/255) nhiều nhất 9 điểm ảnh, đều ở mép.
- `cpu.mjs NN`: thời gian script. `wgsl.mjs`: biên dịch shader và pipeline WebGPU (0 lỗi). Máy cloud không vẽ được trọn trang bằng WebGPU, nên hình WebGPU chưa xem được.
- Đã qua: chơi chạm hết chương, walks, runs, pairs (calm, fast), poke, drive.
- `?gop=0` tắt gộp; `?debug` hiện số lệnh vẽ và FPS.

## Công áp dụng
Một file mới và 6 dòng trong `stage.js`, không dựng lại model. Công chính là chạy lại bài kiểm từng chương rồi cập nhật link, zip, GitHub. phatminh, dongvatla, kho-bau-chu-nghia chưa thử.

Bản làm: chỉ trên bản sao, `bephoahoc/book` không đổi.

---

# Bản mát máy (2026-12-28)

Trang thử `trang-thu.html` (hai nút: bản mát máy `?gop=0&mat=1&nhan=1`, bản hiện tại `?gop=0&nhan=1`; `&chay=1` tự chạy). Mã ở `mat-may/` (mat-may.js + shared.diff so với bephoahoc/book). CHƯA áp dụng vào truyện nào.

| Hướng | Trước | Sau | Ghi chú |
|---|---|---|---|
| Nhịp vẽ, tự chạy 7 giây một câu (`nhip=30`) | 60 hình/giây | khoảng 41 hình/giây; lúc yên 30 (63% thời gian) | đồng hồ giả, tools nhip.mjs; đọc lâu hơn thì gần 30 hơn |
| Độ nét (`net=1.5`) | 1688x780 | 1266x585, bớt 44% điểm ảnh | chữ phụ đề, nút là HTML nên vẫn nét; chữ trên biển hơi mềm |
| Cỏ (`va=1` + `co=0.5`), cảnh 2 | 369 nghìn tam giác | 216 nghìn | riêng va=1 đã còn 263 nghìn |
| Cỏ, cảnh 1, 3, 4 | 142 đến 160 nghìn, MẤT CỎ | 196 đến 206 nghìn, đủ cỏ | tăng vì cỏ hiện lại |

Thời gian vẽ một hình bằng phần mềm trên máy cloud (không phải GPU iPhone, chỉ để so tương đối): s1b1 1253 → 987 ms, s2b1 1333 → 819 ms.

**Lỗi có sẵn, thấy khi làm:** trong `plantMeadow` (stage.js), gán `grass.render.meshInstances = mis` xoá hộp bao vừa đặt, nên cỏ chỉ hiện khi giữa thế giới (x = 0) nằm trong khung hình. Khu giữa vẽ cả 62 m cỏ, hai khu ngoài trọc cỏ, chỉ còn cọng hoa. Sửa: đặt lại hộp bao SAU khi gán (xem shared.diff). Cùng dòng đó có trong stage.js của phatminh, dongvatla, kho-bau-chu-nghia (mới đọc mã, chưa chụp hình ba truyện đó).

**Bẫy:** `gpu-watch.js` đọc hình ở `frameend`, kể cả nhịp không vẽ. Trên WebGPU, `getCurrentTexture()` lúc đó cho khung trống → nháy đen và tưởng hỏng, chuyển sang WebGL. Phải bỏ qua khi `app.__noDraw` (đã có trong diff).

**Lỗi khác của bản hiện tại, chưa sửa:** hai câu cận cảnh liền nhau thì máy quay nhảy thẳng (câu 4 sang 5 cảnh 1: 2,7 m trong một hình), vì `focus()` đổi `focus.last` khi k đang bằng 1. Bản mát máy giữ y như vậy.

Đã kiểm (WebGL, máy cloud): chơi chạm trọn chương 0 lỗi, 48 lượt đi 0 chạm, pairs lượt thường 0, poke 23 câu 0, 3 trò kéo ok, 23 câu + 3 lượt lướt đã soi hình, đổi nhịp không giật thêm (so với cùng bản chạy 60). Chưa kiểm: iPhone thật, độ nóng, pin, WebKit, hình WebGPU.

---

# Sửa cỏ mất và máy quay nhảy (Bếp Quậy, 2026-12-28) — cách làm để dùng lại cho truyện khác

1. **Cỏ mất ở khu ngoài** (`shared/stage.js`, `plantMeadow`): thay dòng `grass.render.meshInstances = mis;` bằng
   `const boxes = mis.map((mi) => mi._customAabb); grass.render.meshInstances = mis; mis.forEach((mi, i) => mi.setCustomAabb(boxes[i]));`
2. **Máy quay nhảy giữa hai câu cận cảnh** (`shared/chapter-kit.js`, `createCamera`): thêm `from`, `b` vào `focus`, hàm `framing()`, sửa `focus()`, `update()` và chỗ `up` ở `prerender`. Kèm `shared/choreo.js`: biến `onward` để lệnh `focus` không nhảy khi truyện sang câu kế. Xem commit 95909a4.
3. **Cỏ hiện lại thì phải rà nền cứng:** `bpy311 tools/qa/comat.py NN` tìm ô cỏ nằm dưới gạch, bậc, sàn; thêm `fix` để dọn trong `world.json`. Bếp Quậy có chương 11 cỏ mọc kín nền gạch cảnh 3, 28 chương có vài ô lẻ.
4. **Chương trọc hẳn:** hồ đặt cao (y từ -0,08 trở lên) làm `worldlib.py` xoá cỏ cả thế giới phẳng. Gặp ở chương 28; đã sửa công thức trong `worldlib.py` và trồng lại.
5. Đổi số `?v=` của stage, chapter-kit, choreo và `world.json` (`.2` thành `.3`), cả trong `tools/mkindex.mjs`.
6. Kiểm: `quay.mjs NN` phải ra `nhay 0`; `co.mjs NN` chụp mọi câu, đếm tam giác trước và sau; `play.mjs` chơi chạm. Cả ba ở `bephoahoc/book/tools/qa/`.

Số đo Bếp Quậy: 802 lần đổi giữa hai cận cảnh trước đây nhảy thẳng, nay 0. Cảnh nặng nhất cả bộ từ 450 còn 341 nghìn tam giác (chương 9). 34 chương nhẹ hơn trước; chương 28 từ 222 lên khoảng 251, chương 36 từ 283 lên 300 nghìn.

Đã giao 2026-12-28 04:58: link Bếp Quậy bản 1798408434-4bdd, 7 gói zip, GitHub main 95909a4, đều so khớp. Bản mát máy (nhip, net, co) vẫn chỉ ở trang thử.

## Bổ sung từ Kho Báu Chữ Nghĩa (2026-12-28)
- Hai chỗ nhảy nữa mà bản sửa Bếp Quậy chưa có (chưa đo ở ba truyện kia): đổi cảnh NGAY TẠI CHỖ (cùng khu) máy quay nhảy từ cận ra rộng; khung ảnh trượt lên xuống một hình lúc bắt đầu lướt cảnh. Sửa trong `chapter-kit.js`: `travelTo` lưu `o0`, `update` luôn lướt khi có `travel.p0`, `prerender` pha dần khi đang `travel`. Mẫu: `kho-bau-chu-nghia/book/shared/chapter-kit.js`; `tools/qa/quay.mjs` ở đó đo thêm "khung nhay".
- `tools/qa/covat.py NN`: dọn cỏ nằm trong lòng vật đặc. `build.sh` tự chạy `comat.py fix` sau khi dựng cảnh.
- Kiểm hàng loạt: đặt `DPR=.5`, tối đa 4 bài một lúc, giới hạn 420 giây (240 giây bị hết giờ oan).

## Hình nhích ở đầu cảnh mới (Bếp Quậy, sửa 2026-12-28 09:10)
76 lần nhích 9 đến 47 điểm ảnh ở 34/36 chương, nay 0. Cách sửa trong shared/chapter-kit.js: travelTo nhớ o0 (projectionOffset lúc rời cảnh), prerender lướt từ o0 trong lúc máy quay đi. Đo bằng quay.mjs, mục "khung nhay". Đường máy quay không cắt qua nhà nào (xuyen.py, 36 chương). Bản mới: link 1798423580-990e, GitHub main 0dec11f, 7 zip.
