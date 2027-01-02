# Bảng màu chung: tươi mà dịu
Cập nhật 28/12/2026. Boss dặn 28/12: "Ghi chú bảng màu sao cho hài hoà nhẹ nhàng như các truyện đã làm. Để agent khác nó ko làm màu đậm quá".

Xem `BANG-MAU.jpg` trước: ô màu, cảnh thật theo giờ, và một cảnh so bốn bản (đúng, đậm quá, tối quá, bạc màu). Số đo lấy từ 2.606 ảnh của 143 chương đã xong.

## 1. Năm luật
1. **Lấy màu trong bảng mục 2 trước.** Cần màu khác thì chọn màu cùng độ sáng, cùng độ đậm với màu trong nhóm.
2. **Mảng lớn thì nhạt, đồ nhỏ mới được đậm.** Trời, cỏ, tường, lối đi, mặt bàn dùng màu nhạt. Màu đậm chỉ cho biển hiệu, khăn, mái hiên sọc, hoa, đồ bé phải chạm.
3. **Mỗi khung hình tối đa ba màu nhấn.** Thường là một: san hô, vàng nắng hoặc xanh lam. Không để hai món cùng tranh mắt nhìn.
4. **Không đen tuyền, không trắng tinh trên mảng lớn, không màu gốc** (`#ff0000`, `#00ff00`, `#0000ff`, `#ffff00`). Đen thì dùng nâu tím `#3c3038`, lam đậm `#4c4658`. Trắng thì dùng `#fffaf0`. Trắng tinh chỉ cho đốm sáng nhỏ.
5. **Đừng sợ đậm quá mà làm bạc màu.** Boss từng chê cảnh xám, phẳng. Cảnh nào cũng phải có vài điểm tươi và bóng đổ rõ.

## 2. Mã màu theo chỗ dùng
Bộ gốc nằm trong `engine/palette-lock.json` (khóa mã, không sửa). `worldlib.py` đã tự dùng cho trời, cỏ, cây, đất theo `theme`. Bảng này dành cho phần bạn tự tô: nhà, đồ vật, người.

| Chỗ dùng | Mã, từ đậm tới nhạt |
|---|---|
| Trời | `#45a3dc` `#70bee8` `#8bcfec` `#cdeaea` `#eef7ec` · nắng `#fff4dc` · bóng mây `#bad5e9` |
| Cỏ | `#2e7b5c` (chỉ ở kẽ, bóng) `#84b844` `#9cd04e` `#c6e664` |
| Tán cây | `#2a755c` (bóng) `#3f9454` `#64b84a` `#94d054` `#c2e46c` |
| Đồi, núi xa | `#66b064` `#94cc62` `#94b4d8` `#b4cae8` `#e8f2fc`, càng xa càng nhạt và ngả lam |
| Lối đi, cát | `#cbb594` `#e4d4b8` `#f2e8d4` |
| Đất | `#755846` `#937159` `#b08d72` |
| Đá | `#94a9bc` (mạch vữa) `#d8d4c8` `#e6dcc8` `#f3ece0` |
| Nước | `#3c80a6` `#5a9cb4` `#8bcfec` `#d2ecdf` |
| Tường nhà | `#f7f1e6` `#fdfaf2` `#fff2dc`, hoặc bạc hà nhạt `#d2ecdf` `#cfe6e4`. Không gạch đỏ, không gỗ tối cả bức |
| Mái nhà | `#94526c` (mép, bóng) `#e47e68` `#f6a48e`, hoặc lam `#3c80a6` |
| Gỗ, thân cây | `#6a5668` (khe) `#8e6656` `#96725a` `#c49464` `#e2b886` |
| Mây tre, thúng | `#98704e` `#c49b6c` `#e0be8e` |
| Đồ vật, điểm nhấn | san hô `#e8604c` `#f0826c` · vàng `#ffc84a` `#f2b84c` · hồng `#f29eb6` · lam `#3c80a6` `#4a88a6` · ngọc `#458a88` |
| Đồ vật, màu nền | `#fffaf0` `#fbf6ec` `#fff4dc` · sắt `#5c6d86` · đèn, cửa sổ sáng `#ffeaa0` |
| Da | `#fbdcc4` `#f8d6bc` (hay dùng nhất) `#f4c8a0` `#e8b48c` `#d8a078` `#c98a60` |
| Tóc | `#3c3038` `#4a3a40` `#72585c` (Cốm) `#8a5a44` `#cd7e54` · bạc `#d4ccd0` |
| Áo | `#fffaf0` `#f6a278` `#f29eb6` `#f6bc4c` `#4a9478` `#a98ad6` `#4a7c9c` |
| Quần, váy | `#7ab4ec` `#5a80b0` `#4a88a6` `#6a7898` |
| Mũ, giày, khăn | `#3c80a6` `#e8604c` `#f2b84c` · giày `#8e6656` `#4c4658` |
| Mắt, má, bóng dưới cằm | mắt `#2f2836` · má `#f29ab4` · bóng `#c89a9a` (ấm, ngả tím, không xám) |

Người đứng trước tường nhạt thì mặc màu nhấn; đứng trước cảnh nhiều màu thì mặc kem, lam nhạt. Hai người cạnh nhau không mặc cùng màu.

**Ngoại lệ:** gia đình Dẻo thân đen, giày cam, khăn cam là thiết kế gốc Boss giữ nguyên. Không tô lại. Cho họ đứng trước nền sáng để nổi dáng.

**Bên trong cơ thể người** (truyện 08) có bảng riêng: `BANG-MAU-CO-THE.md`.

## 3. Màu theo giờ
Đổi giờ bằng `light:` của từng cảnh, không tô lại đồ vật. Bộ sáng nằm ở `shared/sky.js`.

| `light` | Nắng | Trời, từ đỉnh xuống chân trời | Dùng khi |
|---|---|---|---|
| `day` | `#fff4dc` | `#3f9edb` → `#eef7ec` | mặc định |
| `morning` | `#ffeccb` | `#4aa4de` → `#fff2d2` | mở chuyện |
| `golden` | `#ffeac4` | `#4498da` → `#ffdca8` | chiều, ấm lòng |
| `dusk` | `#ffd8c0` | `#5a7cc8` → `#ffc9a4` | hoàng hôn, trời tím hồng |
| `night` | `#c8d4ff` | `#2c4690` → `#a4b0de` | đêm lam, vẫn nhìn rõ mặt mọi người |
| `dawn` | `#ffdcc4` | `#5c9cd8` → `#ffe0bc` | rạng sáng |
| `cloudy` | `#f2f4f6` | `#5aa4d4` → `#e6eef0` | mưa, tuyết |

- **Đêm không phải là đen.** Độ sáng trung bình của cảnh đêm là 61, ban ngày 68. Thắp đèn, cửa sổ `#ffeaa0` để có điểm ấm.
- **Bóng ngả lam tím, không xám, không đen.** Đêm và dưới nước ngả lam nhiều hơn.
- Bốn cảnh của một chương nên có hai đến ba bộ sáng khác nhau.

## 4. Mức số, và lệnh kiểm
`tools/qa/look.sh NN` chụp xong sẽ tự chạy lệnh này. Chạy riêng:
```bash
python3 tools/qa/mau.py NN                  # mọi ảnh của chương ở /tmp/shots/chNN
python3 tools/qa/mau.py anh.jpg --toi       # ảnh lẻ; --toi cho cảnh đêm, dưới nước
```
Đo phần giữa khung hình, bỏ bảng nút và phụ đề. Sáng: 0 đen, 100 trắng. Đậm: 0 xám, trên 60 là gắt.

| Đo | Nên nhắm (cả chương) | Ngoài mức này là TRƯỢT | Một ảnh ban ngày | Một ảnh đêm, dưới nước |
|---|---|---|---|---|
| Độ sáng trung bình | 60 đến 75 | 57 đến 76 | 55 đến 79 | 50 đến 76 |
| Độ đậm trung bình | 15,5 đến 31 | 14,8 đến 33 | 12,5 đến 37 | 12,5 đến 33 |
| Độ đậm của 5% đậm nhất | 34 đến 59 | 32 đến 62 | 24 đến 68 | 24 đến 62 |
| Diện tích màu gắt | tới 6% | tới 7,5% | tới 14% | tới 6% |
| Diện tích tối | tới 8% | tới 9% | tới 10% | tới 21% |
| Diện tích gần đen | | | tới 2,2% | tới 2,6% |
| Diện tích gần xám | | | tới 45% | tới 40% |

- **Phải thấy:** dòng cuối `MÀU cả chương: … ok`. Có `TRƯỢT` thì sửa màu rồi dựng lại. `nhắc` thì nhìn lại bằng mắt.
- **Cả chương `đậm quá` hoặc `màu gắt` mà đồ vật nhìn vẫn dịu thì thủ phạm là cỏ và đất.** `mo(W)` của kho chung đã làm dịu cỏ mặc định. Vẫn trượt thì ghi thẳng trong `World(…)`: `theme_over=dict(ground=['#a6c47c','#c0d898','#94b06c'], grass=['#dce8a6','#b8d28c','#92b878','#6c9c6c'])`.
- Vài ảnh `xem lại` là thường, vd cận cảnh một quả cà chua. Hơn một phần tư số ảnh thì cả chương trượt.
- Bảng màu của kit (`pal.py`, in `ok` hay `FAIL`) vẫn phải qua. Lệnh đó không bắt được màu quá đậm, nên cần thêm `mau.py`.

**Đã thử lệnh trên chương đã xong:** 109 chương của `GAU`, `BEP`, `VET` không chương nào trượt, 8 chương được nhắc. Ảnh bìa 30 chương `KBCN` cũng qua. Cũng những ảnh đó, làm đậm gấp rưỡi thì 100 trên 109 chương trượt, làm tối đi một phần tư thì trượt cả 109, làm bạc đi gần một nửa thì trượt 101. Đậm nhẹ hơn (thêm một phần tư) lệnh chỉ bắt được 44 chương và nhắc 18, nên vẫn phải nhìn bằng mắt.

## 5. Sửa thế nào khi trượt
| Lệnh báo | Làm |
|---|---|
| đậm quá, điểm nhấn quá gắt | Đổi mảng lớn sang màu nền ở mục 2. Giữ một món đậm nhất, các món khác nhạt đi một nấc |
| tối quá, nhiều mảng tối | Làm sáng tường, gỗ, lòng nhà. Đừng tăng đèn: tăng đèn làm trời cháy trắng |
| gần đen | Đổi sang `#4c4658`, `#5a4a5c`. Lòng cửa, gầm bàn tô nâu tím |
| vừa tối vừa đậm | Pha sáng thêm, nhất là xanh lá, đỏ sẫm |
| bạc màu, không có điểm nhấn | Thêm hoa, cờ, mái hiên sọc, biển hiệu; đặt một món san hô hoặc vàng gần người nói |
| gần xám nhiều | Tường, đá pha ấm (`#f3ece0`) hoặc ngả lam, không để xám trơn |
| phẳng | Thêm lớp gần và lớp xa, kiểm bản nướng bóng |

Đặt tấm ghép `/tmp/NN.jpg` cạnh `BANG-MAU.jpg`. Nhìn thấy khác hẳn thì sửa, dù số đo đã qua.
