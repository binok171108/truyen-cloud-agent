# Phần thưởng truyện Bếp Quậy Hóa Học (bephoahoc)

Chốt 2026-12-25 theo DANH-SACH-CHUONG.md (36 chương). 10 món: 4 trang phục trọn bộ, 3 pet, 3 thú và vật cưỡi. Chưa dựng 3D, chưa có id trong game (cần kiểm local). Thiết kế từng món ở thư mục chNN-.../thiet-ke.md.

4 trang phục (chương 3, 16, 22, 36) làm lại ngày 26/12/2026 theo sát bộ mẫu Nexxi, một lớp, không lớp trong. Mã và link mẫu ở đầu thiet-ke.md của từng bộ, các bản trước để trong ban-cu.

| Chương | Loại | Tên | Gắn với bài | Hiệu ứng (pet) hoặc nét riêng | Đã so với đồ gần giống |
|---|---|---|---|---|---|
| 3 | trang phục | Bộ Váy Kẹo Pha Lê (Nexxi 026) | que kẹo kết tinh lớn dần | đầm cổ yếm hồng, tùng bí tơ, nơ dây nhỏ giữ kẹo pha lê, bờm nơ | Đầm tím ba tầng, Đầm san hô chấm bi |
| 7 | pet | Nồi Lốc Cốc mini | khí sủi trào ra; hắt hơi nhớ quay đi và che lại | "Hắt-xì-cốc!": che mũi, nắp bật tung, năm món ăn tí hon bay quanh rồi chui lại vào nồi | Bình Bong Bóng (thổi bong bóng), Mũ Ảo Thuật |
| 10 | thú cưỡi | Bò Sữa Lắc Bơ | lắc kem tươi thành bơ | sau yên có thùng gỗ, bò chạy một quãng thì trong thùng ra cục bơ vàng | 9 thú cưỡi đang có, chưa có bò |
| 14 | vật cưỡi | Xe Phô Mai Kéo Sợi | phô mai gặp nóng thì kéo sợi | miếng phô mai có ghế, bánh xe bằng bánh quy giòn, chạy kéo sợi phía sau | Xe đạp, Xe đạp bong bóng, Ván Trượt Thám Tử, Đầu Tàu Hơi Nước (phatminh) |
| 16 | trang phục | Bộ Xà Lách Caro (Nexxi 113) | rau héo hút nước thì căng lại | áo thun trắng tay cánh tiên viền xanh, quần bí caro xanh, bờm lá xoăn | Váy Tulle Xanh Lấp Lánh, Nông dân nhí |
| 20 | pet | Tôm Phồng | bánh phồng tôm nở gấp ba | "Phồng gấp ba": giơ miếng bánh bé xíu, bánh nở to thành dù bay, đáp xuống bẻ rắc | 22 pet đang có, 4 pet phatminh, chưa có tôm |
| 22 | trang phục | Bộ Mây Đánh Trứng (Nexxi 057) | lòng trắng trứng ôm bọt khí | áo bí và váy bí màu kem, cổ sen to viền bèo, cúc vàng, bờm nơ | Váy kim tuyến, Váy Giáng sinh, Ca sĩ K-pop trắng vàng |
| 26 | pet | Bé Đá Viên | nước đóng băng thì nở ra và nổi | "Bồng bềnh": nhảy vào vũng nước, nổi lên, cá bơi bên dưới, rồi vũng nước đóng băng thành sân trượt | Bé Giọt Mực, Mây Mưa |
| 33 | vật cưỡi | Thìa Gỗ Bay | khuấy nhẹ tay cho đậu kết thành tảng mịn | ngồi trong lòng thìa, bay là đà, có nệm trắng mềm như đậu phụ | Diều bay, Chong chóng tre, Máy Bay Gỗ (phatminh) |
| 36 | trang phục | Bộ Nồi Lốc Cốc (Nexxi 089) | đại tiệc cuối truyện | áo caro nâu vạt vén bằng nơ to, quần bí nâu, mũ vung nồi đồng | Bếp trưởng, Áo Khoác Kem Váy Xếp Ly |

## Ảnh trong mỗi thư mục, dùng để tạo model 3D bằng AI
- Trang phục: `chi-quan-ao` (10 góc, hình nộm đã ẩn, chỉ còn bộ đồ) là bộ ảnh chính để đưa vào AI. `mu` và `giay` tạo model riêng. `hinh-nom` là trọn bộ mặc trên hình nộm trơn, để xem phom.
- Pet và vật cưỡi: `du-10-goc`. Pet có thêm ảnh các bước của nút hiệu ứng.
- 10 góc là trước, trước trái, trái, sau trái, sau, sau phải, phải, trước phải, trên, dưới. Công cụ nhận 4 góc thì dùng 01, 03, 05, 07.
- Chụp thẳng, không méo phối cảnh. Trong thư mục gốc ảnh nền trong suốt (PNG), trong gói nhẹ là JPG nền xám nhạt.
- Trái và phải là bên của bé hoặc của con vật.

## Khác bảng trong bản thiết kế gốc và vì sao
- Bỏ đồ lẻ (tạp dề, mũ, găng, váy, áo khoác) vì trang phục trong game là trọn bộ. Bỏ kệ gia vị và khăn trải bàn vì game không có phòng để trang trí.
- Bỏ Bộ Siêu Đầu Bếp Nhí vì gần giống bộ Bếp trưởng đang có.
- Giữ hai ý của bản gốc: pet Nồi Lốc Cốc mini (thêm nút hiệu ứng) và Thìa Gỗ Bay (đổi cỡ cho vừa Cốm trong game).
- Nồi mini trong phần thưởng nên giống Nồi trong truyện: xem ảnh ở thư mục ch07-pet-noi-loc-coc-mini.
