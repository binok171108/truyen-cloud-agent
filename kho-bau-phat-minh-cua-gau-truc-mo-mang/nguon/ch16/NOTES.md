# Chương 16 · Vì sao có đèn vàng?

**Bối cảnh** (một thế giới liền, vỉa hè lát đá, lòng đường phía sau): khu phố đồ chơi (x −12,5) → ngã tư Detroit năm 1920 với chòi đèn, xe điện, xe ngựa (x 0) → góc phố năm 1923 có cột hiệu lệnh chữ T và tháp đồng hồ (x 13) → về khu phố đồ chơi.
**Trò chơi:** bấm xanh rồi đỏ, xe phanh két (chạm lần lượt) · bấm lại xanh, vàng, đỏ, xe dừng êm (chạm lần lượt) · quay tay quay cho hai cánh tay giơ lên (vuốt) · tẩy hình sai · đèn vàng bật thì làm gì (chọn) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- Bản thiết kế gộp Morgan và Potts vào đèn ba màu. Đúng ra: đèn vàng, ba màu, bốn hướng là của William Potts (1920); máy của Garrett Morgan (bằng năm 1923) là cột có hai cánh tay mang chữ, không có đèn ba màu, thêm lúc mọi phía cùng dừng. Truyện kể thành hai ý riêng.
- Nói rõ đèn đỏ và xanh đã có ở London từ năm 1868.
- "Sau khi thấy một vụ va xe": kể là "người ta kể", không vẽ cảnh tai nạn.
- Thói quen: đèn vàng là chuẩn bị dừng; đi bộ thì nắm tay người lớn, nhìn đèn dành cho người đi bộ.

## Tự chọn
- Ô tô, xe điện, xe ngựa là kiểu dáng vẽ mới, không theo hãng nào. Cô đi bộ là nhân vật tưởng tượng.
- Hộp ba nút bấm cạnh cột đèn là cách kể để bé tự đổi đèn cùng chú cảnh sát.
- Cách quay cột Morgan được làm gọn: quay tay → hai cánh tay giơ lên → cột xoay.

## Nguồn
facts/ch16.md (Library of Congress, The Henry Ford, Federal Highway Administration, bằng sáng chế US1475024, Franklin Institute).

## QA (máy cloud, vẽ bằng phần mềm)
- Chơi thử tự động từ đầu tới cuối: mọi trò chơi xong, hai câu hỏi xong, thẻ kết hiện, không lỗi, không ai đè lên ai. Đã soi ảnh từng câu thoại màn ngang và bốn câu màn dọc.
- Bảng màu 4/4 cảnh đạt; world.glb 1512 KB (trần của kit: 1800 KB); nhiều nhất 111 lượt vẽ mỗi khung hình.
- Cổng QA v9: V9-0, 1, 2, 3, 4 đạt. V9-6 chạy hai lần, chỉ trượt mục xoay dọc (portraitRot): cổng chỉ chờ 0,4 giây mà máy đang bận nên vẽ không kịp; đo riêng khi không vẽ hình thì màn dọc phủ đủ sau dưới 0,1 giây. Còn lại 0 đè, 0 lỗi, 0 thiếu tệp.
- Chưa kiểm trên iPhone/Safari thật (máy không có WebKit).

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
