# Chương 13 · Thanh kẹo tan chảy trong túi áo

**Bối cảnh** (một thế giới liền, lối lát đá): bếp dã ngoại ngoài vườn (x −12,5) → phòng thử ra-đa năm 1945 có ăng ten chảo (x 0) → bếp thử nghiệm với chiếc lò to và tháp nước (x 12,5) → về bếp dã ngoại.
**Trò chơi:** chạm túi áo chú Spencer (chạm) · đưa túi ngô tới khay (kéo) · đếm ba, hai, một cho bắp nổ (nút bấm) · bật sóng cho phân tử nước xoay (thanh kéo) · tẩy hình sai · chọn món không được bỏ vào lò (chọn) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- "Sóng vô tuyến làm rung phân tử nước" → "sóng vi ba làm phân tử nước xoay lắc rồi nóng lên"; không nói kẹo chảy vì nước.
- "Từ đó lò vi sóng ra đời" → thêm các bước thử tiếp: bắp nổ, quả trứng, hộp kim loại kín, lò đầu tiên cao gần bằng người lớn, lò để bàn năm 1967.
- Kẹo: nói rõ có người kể là sô-cô-la, có người kể là kẹo đậu phộng.
- Thói quen: thêm "nhờ người lớn bật" và "không cho lò chạy rỗng".

## Tự chọn
- Chú đồng nghiệp là nhân vật vui, không nêu tên thật. Chú chỉ bị trứng bắn lên trán, lời kể nói rõ không ai đau.
- Phòng máy có biển "Chỉ kỹ sư được bật máy"; cả nhóm đứng lùi ra xa khi chú bật máy.
- Lò 1945–1947 và lò năm 1967 là hình vẽ mới, không theo kiểu dáng hay nhãn hiệu nào.

## Nguồn
facts/ch13.md (American Physical Society, Library of Congress, IEEE Spectrum, McGill University).

## QA (máy cloud, vẽ bằng phần mềm)
- Chơi thử tự động từ đầu tới cuối: mọi trò chơi xong, hai câu hỏi xong, thẻ kết hiện, không lỗi, không ai đè lên ai. Đã soi ảnh từng câu thoại màn ngang và bốn câu màn dọc.
- Bảng màu 4/4 cảnh đạt; world.glb 1724 KB (trần của kit: 1800 KB); nhiều nhất 110 lượt vẽ mỗi khung hình.
- Cổng QA v9: V9-0, 1, 2, 3, 4 đạt. V9-6 chạy hai lần, chỉ trượt mục xoay dọc (portraitRot): cổng chỉ chờ 0,4 giây mà máy đang bận nên vẽ không kịp; đo riêng khi không vẽ hình thì màn dọc phủ đủ sau dưới 0,1 giây. Còn lại 0 đè, 0 lỗi, 0 thiếu tệp.
- Chưa kiểm trên iPhone/Safari thật (máy không có WebKit).

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
