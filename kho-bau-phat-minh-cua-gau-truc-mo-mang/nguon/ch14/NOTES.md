# Chương 14 · Dây tóc bóng đèn sáng suốt đêm

**Bối cảnh** (một thế giới liền, lối ván gỗ, mùa thu): hiên nhà Doozie trong đêm (x −12,5) → xưởng Menlo Park tháng 10 năm 1879 (x 0) → con phố nhỏ tối cuối năm 1879 (x 12,5) → về hiên nhà Doozie.
**Ánh sáng:** có đèn (ấm) → mất điện → đêm trong xưởng → bóng đèn sáng, cả phòng ấm lên → rạng sáng → chạng vạng ngoài phố → có điện lại → bé tắt đèn.
**Trò chơi:** thử ba sợi dây câu, xơ dừa, giấy (kéo lần lượt) · quay bơm hút khí (vuốt) · hô "Sáng lên!" (nút bấm) · thắp bốn ngọn đèn phố (chạm) · tẩy hình sai · kéo dây tắt đèn (chạm) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- Không nói Edison làm ra bóng đèn đầu tiên: nhóm của ông làm bóng đèn sáng lâu, dùng được trong nhà; nói rõ trước đó nhiều người đã thử.
- "Hàng nghìn vật liệu trước năm 1879" → tháng 10 thử một số sợi; thử rất nhiều loại cây (rồi chọn tre) là việc làm sau đó.
- Thời gian: "hơn mười ba giờ, lâu hơn cả một đêm"; tre "hơn một nghìn hai trăm giờ".
- Kể tên cả nhóm: Batchelor, Boehm, Kruesi.

## Tự chọn
- Bà khách là nhân vật tưởng tượng. Con phố có tiệm bánh, nhà khách, tiệm sách là phố vẽ thêm cho vui mắt.
- Việc nung sợi và nối dây vào pin do người lớn làm, lời thoại nói rõ.
- Đèn phố vẽ to hơn thật một chút để bé dễ chạm.

## Nguồn
facts/ch14.md (ETHW, Edison Papers của Đại học Rutgers, National Park Service, Franklin Institute).

## QA (máy cloud, vẽ bằng phần mềm)
- Chơi thử tự động từ đầu tới cuối: mọi trò chơi xong, hai câu hỏi xong, thẻ kết hiện, không lỗi, không ai đè lên ai. Đã soi ảnh từng câu thoại màn ngang và bốn câu màn dọc.
- Bảng màu 4/4 cảnh đạt; world.glb 1488 KB (trần của kit: 1800 KB); nhiều nhất 106 lượt vẽ mỗi khung hình.
- Cổng QA v9: V9-0, 1, 2, 3, 4 đạt. V9-6 chạy hai lần, chỉ trượt mục xoay dọc (portraitRot): cổng chỉ chờ 0,4 giây mà máy đang bận nên vẽ không kịp; đo riêng khi không vẽ hình thì màn dọc phủ đủ sau dưới 0,1 giây. Còn lại 0 đè, 0 lỗi, 0 thiếu tệp.
- Chưa kiểm trên iPhone/Safari thật (máy không có WebKit).

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
