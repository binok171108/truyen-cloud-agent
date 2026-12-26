# Chương 12 · Bàn chải thời xưa là một cành cây

**Bối cảnh** (một thế giới liền, lối gạch lát): sân rửa mặt trong vườn (x −12) → bờ sông xứ Lưỡng Hà cổ (x 0) → hiệu bàn chải năm 1938 (x 12) → về sân rửa mặt lúc chạng vạng.
**Trò chơi:** vuốt cho đầu cành tưa ra (vuốt) · cắm ba túm lông lợn vào cán tre (kéo) · cho thời gian trôi xem bàn chải nào khô trước (thanh kéo) · tẩy hình sai · chải bốn góc của hàm răng mẫu (chạm lần lượt) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- Thêm chặng bàn chải **lông lợn**: Trung Quốc "hơn 500 năm trước", rồi William Addis ở Anh. Bỏ chuyện ông nghĩ ra trong tù.
- Không nói ni lông "sạch răng hơn hẳn": chỉ nói dai, mau khô; sợi thật mềm phổ biến nhiều năm sau.
- Ghi đủ ngày 24/2/1938 là ngày bàn chải sợi ni lông đầu tiên được bán ở Mỹ; không nêu nhãn hiệu.
- Không chê que cây; nhắc bé không tự nhai cành lạ, phải hỏi người lớn.

## Tự chọn
- Cô Nin, bé Bô, cô bán hàng là nhân vật tưởng tượng.
- Bé "vuốt" đầu cành thay cho nhai; lời thoại nói rõ ngày xưa người lớn nhai cho tưa.
- Quầy đồ xưa trong hiệu 1938 là cách kể để không phải thêm khu thứ tư.

## Nguồn
facts/ch12.md (Library of Congress, Wikipedia "Toothbrush" và "Teeth-cleaning twig", Smithsonian, Dugoni Dental Museum).

## Làm đẹp lại (v2)
- Thêm đồ đạc và vườn: sân rửa mặt có bồn tắm đầy bọt, cửa sổ có rèm, tranh, đèn, thảm, giỏ khăn, luống hoa, cây táo; bờ sông có đền tháp nhìn rõ, lò đất, khung dệt, giàn phơi cá, cừu, vịt, ruộng lúa mạch, thuyền; hiệu bàn chải có hàng bàn chải treo, đồng hồ, đèn, ghế quay, sạp hoa, xe đạp.
- Xếp lại chỗ đứng: người nói quay mặt về máy quay, không ai che ai, khung hình gần hơn. Lời thoại và sự kiện giữ nguyên.
- Ảnh từng câu: docs/look/chuong-12.jpg.

## QA (máy cloud, vẽ bằng phần mềm)
- Chơi thử tự động từ đầu tới cuối: mọi trò chơi xong, hai câu hỏi xong, thẻ kết hiện, không lỗi, không câu nào bị bỏ qua khi chạm.
- Bảng màu 4/4 cảnh đạt; world.glb 1621 KB; nhiều nhất 120 lượt vẽ một cảnh.
- Cổng QA v9: V9-0, 1, 2, 4 đạt. V9-3 trượt: máy này báo WEBGPU_DEVICE_LOST lúc vừa mở truyện; chương 3 và 19 không sửa gì cũng báo y như vậy. V9-6 trượt đúng một mục xoay dọc (portraitRot); 0 đè, 0 lỗi, 0 thiếu tệp. V9-5 cần WebKit, máy không có.
- Chưa kiểm trên iPhone/Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
