# Bàn giao Cốm và Học Viện Thám Tử Nhí, 2027-01-02
Xong: ch01–ch21 (21/30 — đã nâng lên **Cốm hanbok `0.95 m`**, **Ba/Mẹ mới**, `tay.js`, sửa cỏ `customAabb`/`comat`/`covat`/`worldlib`, camera lướt mượt `quay`/`xuyen`, bướm né đầu `dress.js`, poster & `cover.webp` mới) · Tạm dừng theo yêu cầu sau `ch20–ch21` · Chưa dựng hình: `ch22–ch30` (đã khóa lời và có bộ khung `chapter-script.js`)
Nhánh GitHub: `truyen-thamtu` (tách từ `origin/main`) · Không đẩy lên `main`, không đẩy `nhan-vat/com-antigravity.glb` (chỉ giữ cục bộ tham khảo).

Phần chung đã cập nhật theo `origin/main` (`499dc0b`):
- `shared/models/cast/v2/{com,ba,me}.glb` (và `../nhan-vat/`): chép đúng bản chuẩn (`628,860 B`, `564,620 B`, `516,292 B`)
- `shared/{tay,nguoilon,crowd,nav-walk,setup,chapter-kit,choreo,stage,dress}.js`: bật tay khớp 19 khớp (`com` cao `0.95 m`), giữ `gian` & `giaDinhDeo`, `thamtu-gpu` & `afterPaint`, khôi phục `customAabb` cỏ, bướm né đầu, nâng `?v=`
- `tools/blender/worldlib.py`, `tools/mkindex.mjs`, `tools/build.sh` (tự chạy `comat.py fix` + `covat.py`), `tools/qa/{bia.mjs,comat.py,covat.py,xuyen.py,quay.mjs,co.mjs,tay-soat.mjs,tay.mjs,tay-anh.mjs,tay-anh.py,bang.py,giua.mjs}`
- `tools/gen-loi.py`, `loi/doi-vai.json`, `loi/doi-ten.json`, `ch01..ch30/loi.js`: **Phương án 1** (`Bông, Mít, Xù, Kem`, `Phòng Gối Ôm`), `311` chuỗi đổi, `1913` câu `0` lỗi, không sót tên hãng khác
- `tools/blender/cast_tn_extra.py`: 8 mẫu mới (`bong, mit, xu, kem, nhanvien, loa, cogiao, nguoila`), 9 khớp chuẩn, WebGPU sạch

Đã quyết (Boss 28/12–02/01): dùng model chuẩn mới nhất (`com.glb` hanbok, `ba.glb`, `me.glb`); Phương án 1 (`Bông, Mít, Xù, Kem`); không làm lại TTS, không làm phần thưởng; hoàn tất hai chương lở dở (`ch20–ch21`) rồi đẩy lên repo và dừng (không làm tiếp `ch22–ch30`).
Lưu ý lời khóa cần Boss duyệt sau (không tự sửa): `ch03` có 2 câu nhắc áo cam cũ của Cốm: `tn03.t1.l1`, `tn03.t1.c3`.

Số đo đã đóng gói (`ch01–ch21`, `pub` **`312` tệp `18.8 MB`**, `game` **`343` tệp `18.7 MB`**, `nang-chuong`: `2.9–4.2 MB`, TB `3.5 MB`, `0 lỗi`, `sokhop` `219` model / `911` địa chỉ `0 lỗi` cả `pub` và `game`):
- `ch01` 4.2 MB (world `980 KB`) · `ch02` 3.4 MB (world `1219 KB`) · `ch03` 4.0 MB (world `1302 KB`)
- `ch04` 3.6 MB (world `1046 KB`) · `ch05` 3.7 MB (world `1142 KB`) · `ch06` 3.7 MB (world `1041 KB`)
- `ch07` 3.5 MB (world `1191 KB`) · `ch08` 3.4 MB (world `1268 KB`) · `ch09` 3.4 MB (world `1350 KB`)
- `ch10` 4.1 MB (world `1244 KB`) · `ch11` 2.9 MB (`deoem`, world `1206 KB`) · `ch12` 3.2 MB (world `1127 KB`)
- `ch13` 3.4 MB (world `1169 KB`, lm `36`) · `ch14` 3.2 MB (world `1130 KB`, lm `41`) · `ch15` 3.4 MB (world `939 KB`, lm `51`)
- `ch16` 3.2 MB (world `1047 KB`, lm `37`) · `ch17` 3.6 MB (world `1338 KB`, lm `31`) · `ch18` 3.2 MB (world `1399 KB`, lm `28`)
- `ch19` 3.0 MB (world `1047 KB`, lm `31`) · `ch20` 3.2 MB (`deo, deoem`, world `1074 KB`, lm `45`) · `ch21` 3.2 MB (world `1191 KB`, lm `19`)
- Cả 21/21 chương: `tay-soat` 0 lỗi · `quay` `nhay 0, khung nhay 0, qua gan: khong` · `xuyen 0` · `play/walks/pairs calm & fast` 0 lỗi · `pal` 5/5 `ok` · `mau` ok · `cham` 15/15 · `trinh-bay` 21 chương `0 lỗi, 9 nhắc` · `kiem-loi` `1913 câu đã so, 0 lỗi` · không sót tên hãng khác.
- Ảnh bìa `shared/cover.webp`: đã chụp lại với Cốm, Mẹ, Sao Ước, Kính Lúp quay mặt rõ, không chạm bóng đèn.
- **Lưu ý ngân sách `ch30` khi làm tiếp (12 vai):** `pack` (`890`) + `ba` (`477`) + `me` (`474`) + `bap` (`199`) + `bong` (`259`) + `en` (`201`) + `khoai` (`239`) + `lichnho` (`150`) + `may` (`209`) + `ti` (`236`) = **`3,334 KB`**. Bắt buộc **`dress: []`, `butterflies: []`** ở `ch30` (tránh tải thêm `1,447 KB` của `late-set-*`), giữ `world.glb <= 800 KB` và `props <= 200 KB` để ở dưới trần `4.5 MB`.
- **Ghi chú CI:** Truyện bắt đầu ngày 27/12/2026 trên bộ khung trước 02/01/2027 (chưa có `quy-trinh.json`, không nằm trong `huong-dan/cong-cu/loi-cu.json` — không tự giả lập hay sửa công cụ chung).

Chưa kiểm trên máy cloud (`huong-dan/CHUNG.md` §10): iPhone thật, Safari/WebKit (V9-5), biên lai kiểm định (V9-7), WebGPU phần cứng thật (V9-3), mã `map`/`minigame`/`reward` trong game.
