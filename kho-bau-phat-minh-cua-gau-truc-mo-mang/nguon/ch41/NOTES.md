# Chương 41 · Triển lãm sáng chế nhí của Cốm (chương cuối)

**Bối cảnh** (một thế giới liền, lối gạch ô, mùa xuân hoa hồng, khinh khí cầu ở xa): cổng Bảo Tàng Đồ Vật ngày khai mạc (x −12,5) → hai gian mái vòm kính Quan Sát và Thử Nghiệm (x 0) → gian Ích Lợi, bảng bí kíp tròn, lều sọc "Bàn sáng chế của Cốm" (x 12,5) → về cổng bảo tàng lúc lên đèn, đêm pháo hoa.
**Khách mời:** Louis Braille (chương 9), ông Ando (24), bà giữ lửa (30), cô Betty (38); dùng lại mô hình cũ, chép vào models/cast.
**Trò chơi:** cắt băng khánh thành (vuốt) · ghép manh mối với món đồ (kéo: hạt ké và miếng dán giày, chim bói cá và tàu 500, kẹo chảy và lò vi sóng) · chạm đèn, máy bay, tháp gạch để thấy đống giấy nháp (chạm) · lắp máy leng keng (kéo) rồi sửa độ dốc (thanh kéo) · tẩy hình sai · chọn cách nuôi ý tưởng (chọn) · 2 câu hỏi.

## Hiện vật mượn từ các chương (đường dẫn ../chNN/models/props/…)
Kem que 01, miếng dán giày và hạt ké 02, kính hiển vi 08, sách chữ nổi 09, cặp kính 10, ô giấy 11, kẹo chảy và lò vi sóng 13, bóng đèn 14, máy bay 15, đèn giao thông 16, hộp băng 17, kính thiên văn 18, tháp gạch 21, hộp sữa 23, gói mì 24, tàu 500 và chim bói cá 27, tấm pin 29, la bàn 32, thỏ bông (vắc xin) 34, xe đạp chạy bằng chân 36, điện thoại bàn 37, máy tính 38. **Đổi tên hay xóa các tệp này thì chương 41 mất hiện vật; gói riêng chương 41 phải kèm các tệp đó.**

## Sửa so với bảng thiết kế
- Bốn mươi trang sổ (không còn ba mươi). Gấu Trúc đã sửa đúng cả bốn mươi trang, chỉ trang cuối viết lúc buồn ngủ là sai: "một người giỏi, một đêm".
- Bí kíp ba bước gọi rõ là của riêng Cốm, có mũi tên đỏ quay lại từ "thử và sửa" về "quan sát".
- Sáng chế của Cốm: khách kéo dây, viên bi lăn qua máng và ống giấy, chạm chuông, Gấu Trúc ngủ gật cũng nghe. Lần đầu ống dốc 5 độ, bi dừng giữa chừng; đẩy hộp sữa vào gần thì ống dốc 12 độ, chuông kêu. Mỗi lần chỉ đổi một thứ.
- Không kết bằng gợi ý chương sau; câu cuối mời bé nhìn quanh mình và về mục lục.

## Tự chọn
- Bảo tàng là hư cấu. Các nhân vật ở nhiều thời gặp nhau là nhờ phép của Sao Ước.
- Đống giấy nháp chỉ là hình ảnh cho "nhiều lần thử", không phải con số thật.
- Biển tên chỉ ghi năm khi chương trước đã ghi; món mang dáng ngày nay thì chỉ ghi tên.
- Chuyện sáu người lập trình, ông Lipperhey và ông Galileo lấy đúng từ facts/ch38.md, facts/ch18.md; không nói ai là người đầu tiên.
- Thế giới và mô hình đều vẽ bằng mã; pháo hoa là đồ rời (phao1–3) kèm hạt sao.

## Nguồn
facts/ch41.md và facts của các chương có hiện vật.

## Kiểm tra
- Chơi hết chương bằng máy: mọi trò xong, 2 câu hỏi xong, có thẻ kết, không lỗi, không bị nhảy bước. Đã kéo thử bằng tay cả hai trò kéo: đạt. "Đọc lại" dọn sạch pháo hoa và sổ khép. Không có vật nào trong suốt nhầm (23 lần nhìn).
- Cổng v9: V9-0, 1, 2, 4 đạt. V9-3 trượt trên máy cloud (WEBGPU_DEVICE_LOST destroyed, chương nào cũng vậy); chạy WebGPU riêng: 0 lỗi. V9-6 chỉ trượt portraitRot (0 chồng lấn, 0 lỗi). V9-5 cần WebKit nên chưa chạy được.
- Bảng màu 4/4 màn đạt. world.glb 1636 KB, nhiều nhất 149–150 lượt vẽ (cảnh mở đầu màn hai).
- Đã xem ở màn hình dọc (390x844); cảnh pháo hoa có góc máy riêng cho màn hình dọc.
- Chưa thử trên iPhone hay Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`). Cốm đứng trước cột thay vì sau cột ở cảnh 3; khách sau bàn trưng bày đi vòng đầu bàn rộng.
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`). Sang cảnh 3, cô Betty ra khỏi sau bàn trước để ông Ando có lối đi.
