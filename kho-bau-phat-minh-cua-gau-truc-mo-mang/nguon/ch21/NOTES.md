# Chương 21 · Viên gạch nhựa bám nhau thật chắc

**Bối cảnh** (một thế giới liền, lối gạch lát): sân xếp hình bên đồng lúa mì (x −12) → xưởng mộc đồ chơi Đan Mạch năm 1932 (x 0) → phòng thử gạch năm 1958 (x 12) → về sân xếp hình buổi sáng.
**Trò chơi:** lắp bánh xe cho vịt gỗ (kéo) · kéo dây cho vịt chạy (thanh kéo) · xếp tháp gạch rỗng rồi thấy nó đổ (chạm lần lượt) · lắp hai ống tròn vào bụng gạch (kéo) · lắc tháp gạch có ống (vuốt) · tẩy hình sai · cất gạch vào hộp (chạm) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- Người đứng sau thiết kế ống là chú Godtfred (con trai) cùng chú Axel Thomsen, không phải ông Ole Kirk.
- "Khớp như phép màu" đổi thành: núm tròn bị kẹp giữa ống và thành gạch; không keo, không nam châm.
- Nói thẳng là xưởng học theo một viên gạch nhựa của nước Anh rồi làm ra gạch của mình.
- Không nêu nhãn hiệu, không logo. Gạch trong chương là mẫu tự vẽ: góc tròn, núm vòm thấp, 3 × 2 núm (hai ống), sáu màu pastel.

## Tự chọn
- Họ viết "Kristiansen"; chỉ nhắc họ một lần, còn lại gọi ông Ole, chú Godtfred.
- Đồng hồ trong phòng năm 1958 chỉ 13 giờ 58 phút, đúng giờ nộp đơn (chi tiết ẩn, không đọc lên).
- Máy ép nhựa: lời kể nói rõ chỉ người lớn đứng máy.
- Viên gạch trong suốt là mô hình minh hoạ để bé thấy ống kẹp núm.

## Nguồn
facts/ch21.md (trang lịch sử của hãng, TIME, Wikipedia).

## QA (máy cloud, vẽ bằng phần mềm)
- Chơi thử tự động từ đầu tới cuối: mọi trò chơi xong, hai câu hỏi xong, thẻ kết hiện, không lỗi, không ai đè lên ai. Đã soi ảnh từng câu thoại màn ngang và ba câu màn dọc.
- Bảng màu 4/4 cảnh đạt; world.glb 1659 KB (trần của kit: 1800 KB); nhiều nhất 123 lượt vẽ.
- Cổng QA v9: V9-0, 1, 2, 3, 4 đạt. V9-6 đạt (lần chạy được nới thời gian chờ ảnh, không đổi phép kiểm nào).
- Chưa kiểm trên iPhone/Safari thật (máy không có WebKit).

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
