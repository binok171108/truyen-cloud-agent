# Chương 15 · Mười hai giây bay đầu tiên

**Bối cảnh** (một thế giới liền, lối cát): vườn khinh khí cầu (x −12,5) → tiệm xe đạp anh em Wright ở Dayton (x 0) → bãi cát Kitty Hawk tháng 12 năm 1903 với nhà kho gỗ, đường ray, vũng nước đóng băng (x 13) → về vườn khinh khí cầu.
**Trò chơi:** lắp hai cánh quạt (kéo) · quay dây xích (vuốt) · uốn hai cánh mô hình (thanh kéo) · tung đồng xu (chạm) · đếm chuyến bay dài đúng mười hai giây (nút bấm) · tẩy hình sai · phóng máy bay giấy ba lần, mỗi lần xa hơn (chạm lần lượt) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- "Chuyến bay đầu tiên" nói đủ chữ: có động cơ, có người lái, điều khiển được; nhắc khinh khí cầu và tàu lượn có từ trước.
- "Thợ sửa xe đạp" → "chủ tiệm xe đạp".
- Thêm lần tung đồng xu và chúi xuống cát trước đó ba ngày, bốn chuyến trong ngày 17 tháng 12, chuyến cuối năm mươi chín giây, gió lật máy bay.

## Tự chọn
- Chuyến bay trong truyện dài đúng 12 giây thật, nút bấm đếm từng giây.
- Máy bay thu nhỏ còn khoảng 2,6 m sải cánh (thật 12,3 m so với người) để vừa màn hình; vẫn đủ hai tầng cánh, cánh quạt phía sau, xích, bánh lái, người lái nằm sấp, không ghế, không bánh xe.
- Người lái nằm sấp trên máy bay là hình nặn chung cho cả hai chú (mũ lưỡi trai, áo xanh).
- Cậu bé Johnny Moore là người có thật trong số năm người xem; những người xem khác không vẽ.
- Khung thử có động cơ và dây xích đặt trong tiệm là cách kể cho bé dễ hiểu.

## Nguồn
facts/ch15.md (National Park Service, National Museum of the US Air Force, NASA, wright-brothers.org).

## QA (máy cloud, vẽ bằng phần mềm)
- Chơi thử tự động từ đầu tới cuối: mọi trò chơi xong, hai câu hỏi xong, thẻ kết hiện, không lỗi, không ai đè lên ai. Đã soi ảnh từng câu thoại màn ngang và bốn câu màn dọc.
- Bảng màu 4/4 cảnh đạt; world.glb 1741 KB (trần của kit: 1800 KB); nhiều nhất 117 lượt vẽ mỗi khung hình.
- Cổng QA v9: V9-0, 1, 2, 3, 4 đạt. V9-6 chạy hai lần, chỉ trượt mục xoay dọc (portraitRot): cổng chỉ chờ 0,4 giây mà máy đang bận nên vẽ không kịp; đo riêng khi không vẽ hình thì màn dọc phủ đủ sau dưới 0,1 giây. Còn lại 0 đè, 0 lỗi, 0 thiếu tệp.
- Chưa kiểm trên iPhone/Safari thật (máy không có WebKit).

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`). Bấm nút lùi về câu quay dây xích thì hai cánh quạt vẫn nằm trên khung, không rơi xuống gầm bàn.
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`). Cảnh 3: hai chú Wright đứng thưa ra và bước ra lần lượt khi đổi người lái.
