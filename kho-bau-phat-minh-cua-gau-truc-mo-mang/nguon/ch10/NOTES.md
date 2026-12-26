# Chương 10 · Chiếc kính giúp đọc sách rõ hơn

**Bối cảnh** (một thế giới liền, đi trên lối lát đá): góc đọc sách dưới cây ô liu (x −12) → xưởng kính nước Ý (x 0) → hành lang tu viện (x 12) → về góc đọc sách.
**Trò chơi:** xoa miếng kính trên đĩa cát (vuốt) · đặt hai mắt kính rồi cắm đinh (kéo) · đưa kính tới trang sách cho chữ rõ dần (thanh kéo) · tẩy hình sai · mở hai cánh cửa sổ cho đủ sáng (chạm) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- "Nghệ nhân thổi thuỷ tinh" → "một người thợ" không rõ tên; kể đúng là điều bí ẩn. Thầy Alessandro della Spina ở Pisa làm lại được và chỉ cho mọi người.
- "Hội tụ đúng võng mạc" → "bẻ ánh sáng để hình chữ rơi đúng chỗ trong mắt"; nói rõ kính đầu tiên giúp người lớn tuổi nhìn gần.
- Kính cổ không có gọng tai: hai mắt tròn, hai cán ngắn, một đinh tán, kẹp lên mũi.
- Không nói "đọc chỗ tối làm hỏng mắt", chỉ nói đủ sáng cho mắt đỡ mỏi.
- Mẫu Chuột Chũi có sẵn kính liền mặt, nên bạn ấy "đeo chồng thêm chiếc kính đỏ, lại còn lộn ngược"; cuối truyện cất kính đỏ đi.

## Kỹ thuật
- `shared/models/cast/chuotchui.glb` bị mất ảnh màu (hiện trắng). Chương dùng bản riêng `models/cast/chuotchui.glb`, làm bằng `src/mole_colour.py`.
- Lệnh riêng `deo` trong chapter-script.js: gắn kính vào khớp đầu để kính đi theo mặt.
- Tháp chuông trắng ở xa chỉ gợi nước Ý, không khẳng định là tháp Pisa. Áo dòng Đa Minh (trắng, choàng sẫm) theo kiến thức chung trong facts.

## Nguồn
facts/ch10.md (encyclopedia.com, Wikipedia "Alessandro della Spina", Ransom Center Magazine, NLM).

## Làm đẹp lại (v2)
- Thêm đồ đạc và vườn: gác sách có ghế nệm, thảm, đèn, quả địa cầu, hoa leo, tủ sách ngoài vườn, chậu chanh, oải hương; xưởng kính có bàn sát tường đầy bình màu, đĩa kính treo cửa sổ, kìm kéo treo tường, đống củi, xe đẩy chở bình; tu viện có tranh tường đồi ô liu, giá nến, ghế dài, cuộn giấy, thảm, luống thuốc, hoa hồng leo.
- Xếp lại chỗ đứng: người nói quay mặt về máy quay, không ai che ai, khung hình gần hơn. Lời thoại và sự kiện giữ nguyên.
- Ảnh từng câu: docs/look/chuong-10.jpg.

## QA (máy cloud, vẽ bằng phần mềm)
- Chơi thử tự động từ đầu tới cuối: mọi trò chơi xong, hai câu hỏi xong, thẻ kết hiện, không lỗi, không câu nào bị bỏ qua khi chạm.
- Bảng màu 4/4 cảnh đạt; world.glb 1748 KB; nhiều nhất 123 lượt vẽ một cảnh.
- Cổng QA v9: V9-0, 1, 2, 4 đạt. V9-3 trượt: máy này báo WEBGPU_DEVICE_LOST lúc vừa mở truyện; chương 3 và 19 không sửa gì cũng báo y như vậy. V9-6 trượt đúng một mục xoay dọc (portraitRot); 0 đè, 0 lỗi, 0 thiếu tệp. V9-5 cần WebKit, máy không có.
- Chưa kiểm trên iPhone/Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
