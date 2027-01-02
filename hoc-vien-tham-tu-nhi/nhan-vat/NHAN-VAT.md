# Nhân vật — Cốm và Học Viện Thám Tử Nhí

Thư mục này chứa **26 file GLB** kiểu mới (v2) không vướng nhân vật hãng khác: **9 mẫu mới nặn riêng** (`kinhlup`, `bong`, `mit`, `xu`, `kem`, `nhanvien`, `loa`, `cogiao`, `nguoila`) và **17 mẫu chuẩn/dùng lại** (`com`, `ba`, `me` theo bản chuẩn mới nhất từ `huong-dan/MODEL.md`, cùng dàn bạn từ `kho-bau-chu-nghia/nhan-vat/`).

| File | Nhân vật | Nguồn | Cao (m) | Cỡ (B) |
|---|---|---|---:|---:|
| `com.glb` | Cốm (hanbok, 19 khớp tay) | Bản chuẩn `huong-dan` (`origin/main` `499dc0b`) | 0,95 | 628.860 |
| `ba.glb` | Ba (bản chuẩn 29/12, 19 khớp tay) | Bản chuẩn `huong-dan/nhan-vat/ba-me/` | 1,28 | 564.620 |
| `me.glb` | Mẹ (bản chuẩn 29/12, 19 khớp tay) | Bản chuẩn `huong-dan/nhan-vat/ba-me/` | 1,24 | 516.292 |
| `sao.glb` | Sao Ước (bay) | Dùng lại (`kho-bau-chu-nghia`) | 0,42 | 88.112 |
| `kinhlup.glb` | Đội trưởng Kính Lúp (bay, 9 khớp) | Mới nặn (`nguon/tools/blender/cast_tn.py`) | 0,62 | 207.968 |
| `bong.glb` | Bông (thay Doozie — Phương án 1) | Mới nặn (`nguon/tools/blender/cast_tn_extra.py`) | 0,84 | 316.124 |
| `mit.glb` | Mít (thay Pixie Pup — Phương án 1) | Mới nặn (`nguon/tools/blender/cast_tn_extra.py`) | 0,74 | 267.452 |
| `xu.glb` | Xù (thay Puggie Paws — Phương án 1) | Mới nặn (`nguon/tools/blender/cast_tn_extra.py`) | 0,80 | 293.956 |
| `kem.glb` | Kem (thay Cream Pup — Phương án 1) | Mới nặn (`nguon/tools/blender/cast_tn_extra.py`) | 0,78 | 314.524 |
| `nhanvien.glb` | Cô thu ngân (ch04) | Mới nặn (`nguon/tools/blender/cast_tn_extra.py`) | 1,22 | 345.808 |
| `loa.glb` | Chú trực (ch15) | Mới nặn (`nguon/tools/blender/cast_tn_extra.py`) | 1,26 | 379.468 |
| `cogiao.glb` | Cô giáo (ch28) | Mới nặn (`nguon/tools/blender/cast_tn_extra.py`) | 1,24 | 341.032 |
| `nguoila.glb` | Chú lạ áo khoác xám (ch28) | Mới nặn (`nguon/tools/blender/cast_tn_extra.py`) | 1,26 | 311.964 |
| `tanaka.glb` | Bác Tanaka | Dùng lại (`kho-bau-chu-nghia`) | 1,20 | 337.904 |
| `bin.glb` | Robot Bin | Dùng lại (`kho-bau-chu-nghia`) | 0,86 | 239.384 |
| `ti.glb` | Tí (thay Nobita) | Dùng lại (`kho-bau-chu-nghia`) | 0,88 | 281.196 |
| `may.glb` | Mây (thay Shizuka) | Dùng lại (`kho-bau-chu-nghia`) | 0,86 | 242.556 |
| `bap.glb` | Bắp (thay Jaian) | Dùng lại (`kho-bau-chu-nghia`) | 0,98 | 229.924 |
| `nhim.glb` | Nhím (thay Suneo) | Dùng lại (`kho-bau-chu-nghia`) | 0,80 | 299.860 |
| `lichnho.glb` | Lịch Nhỏ (thay Doraemon) | Dùng lại (`kho-bau-chu-nghia`) | 0,78 | 171.784 |
| `en.glb` | Én (thay Gabby) | Dùng lại (`kho-bau-chu-nghia`) | 0,86 | 225.956 |
| `khoai.glb` | Khoai (thay Pandy) | Dùng lại (`kho-bau-chu-nghia`) | 0,86 | 285.764 |
| `nep.glb` | Nếp (thay Cakey) | Dùng lại (`kho-bau-chu-nghia`) | 0,98 | 235.416 |
| `dau.glb` | Đậu (thay Carlita) | Dùng lại (`kho-bau-chu-nghia`) | 0,82 | 248.800 |
| `na.glb` | Na (thay Peppa) | Dùng lại (`kho-bau-chu-nghia`) | 0,87 | 250.144 |
| `ngo.glb` | Ngô (thay George) | Dùng lại (`kho-bau-chu-nghia`) | 0,66 | 199.772 |

## Gia đình Dẻo (mẫu gốc, giữ nguyên)
Theo quy định trong `huong-dan/MODEL.md`, **Dẻo** (`deo.glb`, cao 0,84 m) và **Dẻo em** (`deoem.glb`, cao 0,50 m) dùng **mẫu gốc không nặn lại**, đặt trong `nguon/shared/models/cast/v2/` kèm 10 ảnh nét mặt WebP trong `mat-deo/` và file điều khiển `nguon/shared/deo.js` (không chạy `quantize.py`).

## Lưu ý
- Ba mẫu `com.glb`, `ba.glb`, `me.glb` đã nén và đi kèm `nguon/shared/tay.js`, `nguon/shared/nguoilon.js` — không chạy `quantize.py` lên chúng.
- Cả 8 mẫu nặn mới (`bong`, `mit`, `xu`, `kem`, `nhanvien`, `loa`, `cogiao`, `nguoila`) đều đủ 9 khớp chuẩn, đã kiểm WebGPU sạch. Các vai `mit`, `xu`, `kem`, `cogiao`, `nguoila` đã sẵn sàng nhưng chưa xuất hiện trong gói `ch01–ch21` (thuộc `ch23–ch28`).
