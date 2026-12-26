# Chương 22 · Hàng răng nhỏ thay hàng cúc dài

**Bối cảnh** (một thế giới liền, lối gạch đỏ): sân phơi quần áo (x −12) → hiệu giày ở Chicago mùa hội chợ 1893, vòng quay lớn (x 0) → xưởng khóa kéo năm 1913 (x 12) → về sân phơi.
**Trò chơi:** cài bốn nẹp áo, tám chiếc cúc cuối (chạm lần lượt) · móc bảy chiếc móc trên ủng (thanh kéo) · gắn ba chiếc răng so le (kéo) · kéo con trượt chữ Y đóng tám cặp răng (thanh kéo) · kéo khóa ủng cao su (vuốt) · tẩy hình sai · chọn cách kéo khóa an toàn · 2 câu hỏi.

## Sửa so với bảng thiết kế
- Thêm người và năm: Judson 1893 (dãy móc), Sundback 1913 (răng nhỏ, dày), ủng cao su 1923.
- Kể đúng thứ tự: khóa kéo sinh ra để cài giày ủng, mãi sau mới lên quần áo.
- Nói rõ răng không tự dính, con trượt ép từng răng cài vào nhau.
- "Nhiều người nối tiếp nhau", không gán cho một người duy nhất.

## Tự chọn
- Hội chợ chỉ là khung cảnh năm 1893 của Chicago; lời kể không khẳng định chú Judson bày hàng ở đó.
- Tên hãng ủng năm 1923 không nêu ra, chỉ nói "một hãng".
- Trang sai: "miệng cá sấu tí hon" để bé cười mà không sợ khóa kéo.
- Mô hình khóa kéo to trên bảng là đồ minh hoạ, phóng lớn để bé thấy rãnh chữ Y.

## Nguồn
facts/ch22.md (Lemelson-MIT, Smithsonian, National Inventors Hall of Fame, Wikipedia).

## QA (máy cloud, vẽ bằng phần mềm)
- Chơi thử tự động từ đầu tới cuối: mọi trò chơi xong, hai câu hỏi xong, thẻ kết hiện, không lỗi, không ai đè lên ai. Đã soi ảnh từng câu thoại màn ngang và ba câu màn dọc.
- Bảng màu 4/4 cảnh đạt; world.glb 1631 KB (trần của kit: 1800 KB); nhiều nhất 123 lượt vẽ.
- Cổng QA v9: V9-0, 1, 2, 3, 4 đạt. V9-6 chưa đạt trên máy này, chỉ vì mục xoay dọc (portraitRot) hụt thời gian chờ khi máy bận; còn lại 0 đè, 0 lỗi, 0 thiếu tệp. Cần chạy lại trên máy thật.
- Chưa kiểm trên iPhone/Safari thật (máy không có WebKit).

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
