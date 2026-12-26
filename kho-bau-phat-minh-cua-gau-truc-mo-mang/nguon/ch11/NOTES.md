# Chương 11 · Chiếc ô che nắng hóa ô che mưa

**Bối cảnh** (một thế giới liền, lối cát): bãi biển (x −12) → cổng đền Ai Cập cổ (x 0) → phố ô giấy dầu trong mưa (x 13) → về bãi biển.
**Trò chơi:** kéo ô lá cọ che cho nhà vua, bóng râm hiện dưới chân (kéo) · quét dầu lên mặt ô (vuốt) · kéo đám mây bông thử giấy thường và giấy dầu (thanh kéo) · bung ô trong mưa (nút bấm) · tẩy hình sai · cất ô nhỏ và áo mưa vào ba lô (chạm) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- Ai Cập: ô lá cọ cán dài (không phải lụa). Dầu quét lên **giấy**, không quét lên lụa.
- Không nói "ô chỉ để che nắng"; chỉ nói chiếc ô cổ nhất còn thấy trong tranh dùng để che nắng.
- Không gắn tên người hay năm cho chiếc ô che mưa đầu tiên; vợ ông Lỗ Ban kể đúng là truyền thuyết.
- Dầu trẩu không ăn được: ông thợ giữ bát dầu và nói rõ trong lời thoại.
- "Hơn bốn nghìn năm trước" = tranh Ai Cập khoảng 2450 trước Công nguyên.
- Bỏ đoạn London (ông Hanway) cho chuyện gọn.

## Tự chọn
- Nhà vua, anh hầu, ông thợ, Tiểu Mai là nhân vật gợi thời đại, không phải người thật cụ thể.
- Chiếc ô bãi biển gập lại ở cảnh 1 và mở ra ở cảnh 4 để thấy Gấu Trúc đã đổi ý.
- Một kim tự tháp ở rất xa, nhìn qua khe cổng đền.

## Nguồn
facts/ch11.md (Wikipedia "Umbrella", "Oil-paper umbrella"; encyclopedia.com; The World of Chinese).

## Làm đẹp lại (v2)
- Thêm đồ đạc và vườn: bãi biển có dãy chòi sọc, hải đăng, bóng, xô cát, quầy có rèm, tranh, giỏ quả; cổng đền có tượng nhân sư, hồ sen, cói giấy, bàn lễ vật, bình nước, lư trầm, cờ; phố ô có ô treo xà nhà, nan tre, cuộn giấy, bút treo, bộ trà, hàng bánh hấp, dây đèn, vũng nước.
- Xếp lại chỗ đứng: người nói quay mặt về máy quay, không ai che ai, khung hình gần hơn. Lời thoại và sự kiện giữ nguyên.
- Ảnh từng câu: docs/look/chuong-11.jpg.

## QA (máy cloud, vẽ bằng phần mềm)
- Chơi thử tự động từ đầu tới cuối: mọi trò chơi xong, hai câu hỏi xong, thẻ kết hiện, không lỗi, không câu nào bị bỏ qua khi chạm.
- Bảng màu 4/4 cảnh đạt; world.glb 1607 KB; nhiều nhất 110 lượt vẽ một cảnh.
- Cổng QA v9: V9-0, 1, 2, 4 đạt. V9-3 trượt: máy này báo WEBGPU_DEVICE_LOST lúc vừa mở truyện; chương 3 và 19 không sửa gì cũng báo y như vậy. V9-6 trượt đúng một mục xoay dọc (portraitRot); 0 đè, 0 lỗi, 0 thiếu tệp. V9-5 cần WebKit, máy không có.
- Chưa kiểm trên iPhone/Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
