# Phần thưởng truyện Vẹt Loa Phóng Thanh (dongvatla)

Chốt tên 2026-12-26 theo bản thiết kế 30 chương. Truyện chốt 36 chương, đại hội kiểm lâm nhí thành chương 36. 10 món: 4 trang phục trọn bộ, 4 pet, 2 thú cưỡi. Chưa dựng 3D, chưa có id trong game (cần kiểm local).
Ảnh đã xong đủ 10 món. Ngày 27/12/2026 bốn bộ trang phục đổi sang ảnh có sẵn trong kho trang phục Nexxi Boss gửi, pet và thú cưỡi giữ nguyên. Nếu chương nào đổi số hay đổi loài vật thì món thưởng đi theo loài vật chứ không theo số chương.

| Chương | Loại | Tên | Gắn với bài | Hiệu ứng (pet) hoặc nét riêng |
|---|---|---|---|---|
| 3 | pet | Bạch Tuộc Ba Tim | bạch tuộc có ba trái tim, máu xanh | "Tung ba trái tim": ba trái tim xanh bay ra, bạch tuộc tung hứng |
| 6 | trang phục | Bộ Cứu Hộ Biển (Nexxi 030) | cá heo có tiếng huýt sáo riêng | áo thể thao trắng số 33, váy bí đỏ đô, mũ nửa đầu, tất hai sọc |
| 9 | pet | Vẹt Loa Phóng Thanh mini | nhân vật chính của truyện | "Loa loa loa": hô tin, soi ống nhòm kiểm lại, giơ dấu đúng |
| 12 | thú cưỡi | Hươu Cao Cổ Bảy Vòng | cổ hươu chỉ có bảy đốt | bảy vòng màu quanh cổ, mỗi vòng một đốt |
| 15 | trang phục | Bộ Đàn Ngỗng Trời (Nexxi 151) | ngỗng trời bay hình chữ V | áo yếm jean có ba nơ caro xếp thành chữ V, váy jean lai caro |
| 18 | trang phục | Đầm Cá Hề (Nexxi 009) | cá hề và hải quỳ cùng nhà | đầm sọc đỏ trắng như vằn cá hề, cổ sen, tùng bí kem |
| 21 | pet | Cá Ngựa Bố | cá ngựa bố ấp trứng | "Đàn con ra đời": cá ngựa con chui ra từ túi bụng rồi bám đuôi nhau |
| 24 | pet | Kỳ Nhông Mỉm Cười | axolotl có sáu mang ngoài như lông vũ | "Xoè sáu mang": từng mang xoè to và sáng lên |
| 27 | thú cưỡi | Hải Âu Lớn Lướt Gió | sải cánh rộng nhất loài chim | bay được, dang cánh lướt, hiếm khi vỗ |
| 36 | trang phục | Bộ Kiểm Lâm Nhí Sơn Trà (Nexxi 114) | đại hội kiểm lâm nhí | yếm jean hoa cúc bốn lớp bèo, áo trắng cổ ren, mũ rộng vành |

## Khác bảng trong bản thiết kế gốc và vì sao
- Mũ, áo ghi-lê, quần, ba lô, khăn lẻ: trang phục trong game là trọn bộ, nên thay bằng bốn bộ trọn lấy từ kho Nexxi. Chỉ may một lớp, phần bị che thì bỏ.
- Bể san hô và ống nhòm trưng bày: game không có phòng để trang trí. Cá hề thành đầm sọc đỏ trắng chương 18, ống nhòm gỗ đeo trên cổ Vẹt.
- Rùa Biển Xanh: game đã có Rùa Chậm Mà Chắc đi được trên cạn và dưới nước, nên thay bằng Hải Âu Lớn (chương 27) và Hươu Cao Cổ (chương 12).
- Pet Vẹt khác Vẹt Con Thuộc Bài đang có (vẹt xanh lá, nhỏ, không đồ).
- Pet Vẹt làm khớp mô hình nhân vật trong truyện: mũ xanh da trời vành đỏ thẻ "TIN", ba lông vũ sau mũ, bụng dưới vàng rồi xanh lá, loa sọc cam.

## Ảnh trong từng thư mục
| Thư mục hoặc file | Có ở | Dùng để |
|---|---|---|
| `anh/<món>/front.jpg`, `side.jpg`, `back.jpg` | trang phục | ảnh chính làm mẫu may rập: trước, bên, sau của từng món, nền trắng |
| `ban-cu` | trang phục | bản dựng Blender ngày 26/12, chỉ để lưu, đừng dùng |
| `du-10-goc` (10 góc) | pet, thú cưỡi | ảnh chính đưa vào AI tạo model |
| `hieu-ung-1` đến `4`, `hieu-ung` | pet | bốn bước của nút hiệu ứng, không đưa vào AI tạo model |
| `co-theo-com-game` | pet, thú cưỡi | cỡ so với Cốm trong game |
| `tong-hop` hoặc `tong-hop-10-goc` | tất cả | bảng xem nhanh |

- Chỉ pet và thú cưỡi đưa vào AI tạo model 3D. Trang phục có quy trình may rập riêng (Boss dặn 26/12).
- Ảnh pet và thú cưỡi chụp thẳng, không méo phối cảnh. Công cụ AI chỉ nhận 4 góc thì dùng 01, 03, 05, 07.
- Ảnh pet và thú cưỡi gốc là PNG 1024 nền trong suốt. Ảnh trang phục là JPG 768 nền trắng, y nguyên trong kho.
- Mẫu trong kho không kèm giày. Bộ chương 15 và 18 cũng không có đồ đội đầu.
- Ở đây ảnh pet và thú cưỡi đã đổi sang JPG nền xám nhạt cho nhẹ.
- Xem nhanh cả 10 món: `vet-loa-tong-10-phan-thuong.png`.
- Chưa thử đưa ảnh vào công cụ AI tạo model nào, chưa đưa vào game.
