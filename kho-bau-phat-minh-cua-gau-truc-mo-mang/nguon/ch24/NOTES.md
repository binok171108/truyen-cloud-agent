# Chương 24 · Sợi mì chờ nước sôi

**Bối cảnh** (một thế giới liền, lối đá lát, hoa anh đào): quầy mì đèn lồng lúc chiều tà (x −12) → sân sau nhà ông Ando, chòi gỗ, chuồng gà, luống rau (x 0) → cửa hàng mì ở Osaka cuối năm 1958 (x 12) → về quầy mì.
**Trò chơi:** quay máy cán mì (vuốt) · nhờ ông Ando nhúng mì vào dầu (chạm vào ông, người lớn làm) · chờ hai phút cho mì mềm (thanh kéo) · tẩy hình sai · thêm rau, trứng, cà rốt (kéo) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- Gói mì đầu tiên chờ **hai phút** (năm 1958), không phải ba phút; còn lại nói "vài phút".
- "Rút hết nước" thành "bay ra gần hết".
- Chuyện bà Masako chiên rau kể bằng "Ông kể rằng…".
- Không nói ông Ando là người đầu tiên trên đời chiên mì; nhấn mạnh cả năm thử rồi hỏng.

## Tự chọn
- Dầu nóng và nước sôi chỉ do ông Ando, bà Masako, bác chủ quán làm; một câu hỏi cuối chương nhắc lại điều này.
- Máy cán mì quay tay và cách mì hỏng ("dính bết", "cứng queo") là chi tiết hợp lý, không có nguồn riêng.
- Tên gói mì, tên hãng không nêu; bao bì vẽ mẫu riêng.

## Nguồn
facts/ch24.md (trang người sáng lập của hãng, nippon.com, Taipei Times, Wikipedia).

## QA (máy cloud, vẽ bằng phần mềm)
- Chơi thử tự động từ đầu tới cuối: mọi trò chơi xong, hai câu hỏi xong, thẻ kết hiện, không lỗi, không ai đè lên ai. Đã soi ảnh từng câu thoại màn ngang và ba câu màn dọc.
- Bảng màu 4/4 cảnh đạt; world.glb 1577 KB (trần của kit: 1800 KB); nhiều nhất 117 lượt vẽ.
- Cổng QA v9: V9-0, 1, 2, 3, 4 đạt. V9-6 chưa đạt trên máy này, chỉ vì mục xoay dọc (portraitRot) hụt thời gian chờ khi máy bận; còn lại 0 đè, 0 lỗi, 0 thiếu tệp. Cần chạy lại trên máy thật.
- Chưa kiểm trên iPhone/Safari thật (máy không có WebKit).

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
