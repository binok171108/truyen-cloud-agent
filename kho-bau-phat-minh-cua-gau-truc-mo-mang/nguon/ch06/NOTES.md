# Chương 6 · Bút chì không làm bằng chì!
**Ba khu:** góc vẽ dưới cây phong, hàng rào bút màu (sáng) → đồi cừu Borrowdale nước Anh, khoảng năm 1565 (nhiều mây) → xưởng của Conté ở Paris, năm 1795 (ngày) → về góc vẽ (hoàng hôn).
**Việc bé làm:** gỡ cục than chì khỏi vách đá · vạch dấu lên cừu · đổi tỉ lệ đất sét và than chì xem nét H, HB, B · mời chú Conté nung (người lớn làm, bé bấm nút) · lắp ruột vào hai nửa gỗ · xóa hình sai · gom vỏ bút vào thùng rác · 2 câu đố.
**Đổi so với bảng thiết kế (theo facts/ch06.md):**
- Giải thích ngay "than chì là họ hàng với than, không phải kim loại chì"; thêm mốc 1779.
- Có nhắc Joseph Hardtmuth ở Áo, không nói Conté là người duy nhất. Bỏ chuyện bão làm đổ cây (truyền thuyết).
- Vẫn dặn không ngậm bút, lý do: bẩn và dễ hóc.
**Tự quyết:** nơi gỡ than chì là vách đá lộ vỉa (minh họa); chó chăn cừu và đồ đạc trong xưởng là hợp lý, không có nguồn riêng. Than chì, bút, ruột bút làm to hơn thật để bé dễ nhìn.
**Bảng màu:** giữ chủ đề mùa thu, phần tối của lá và gốc cỏ đổi sang tím và xanh lạnh để qua ngưỡng màu của kit.
**Nguồn:** facts/ch06.md (NPR, British Library, Wikipedia: Conté, Pencil).
**Làm lại cho đẹp (23/12):** góc vẽ có tủ màu, kệ giấy, dây tranh lá, thảm; đồi cừu có cuốc xẻng, giỏ than chì, xe đẩy, kiện rơm, tổ ong rơm, thạch nam; xưởng Conté có tủ thợ, khối đất sét, que ruột phơi, chồng thanh gỗ, rèm, đồng hồ; phố Paris có xe hoa và bàn cà phê. Chú Conté nặn lại (áo ghi-lê, quần chẽn, tạp dề) vì bản cũ trông như mặc váy; hình trong sổ trang sáu vẽ lại theo.
**QA (23/12, máy cloud, vẽ bằng phần mềm):** chơi thử từ đầu đến cuối: mọi hoạt động xong, thẻ kết hiện, không lỗi, chạm bừa không bỏ qua bước. Bảng màu 4/4 cảnh đạt. world.glb 1742 KB; nhiều nhất 114 lượt vẽ. Cổng v9 chạy nguyên bản trên máy này dừng ở V9-3 (WebGPU phần mềm mất thiết bị) rồi hết giờ chụp ảnh; chương 24 chưa sửa cũng dừng y như vậy. Chạy lại trên bản sao với WebGPU tắt thì đạt V9-0, 1, 2, 3, 4; V9-6 chưa đạt chỉ vì mục xoay dọc (portraitRot) hụt thời gian chờ, còn lại 0 đè, 0 lỗi, 0 thiếu tệp. WebGPU thật và WebKit/iPhone chưa kiểm cho bản này.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
