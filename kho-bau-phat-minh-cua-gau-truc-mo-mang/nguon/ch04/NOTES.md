# Chương 4 · Lát khoai mỏng giòn rụm
**Ba khu:** bếp vườn khoai hôm nay (sáng) → bếp nhà hàng bên hồ Saratoga, "chuyện kể năm 1853" (ngày) → hiên bàn ăn ven hồ (hoàng hôn) → về lại vườn khoai (ngày).
**Việc bé làm:** kéo cho lát khoai mỏng dần · mời chú Crum chiên (người lớn làm, bé chỉ bấm nút) · lắc muối · kéo giỏ khoai ra bàn · chạm nghe "rộp rộp" · xóa hình sai · chọn bữa ăn · 2 câu đố.
**Đổi so với bảng thiết kế (theo facts/ch04.md):**
- Chuyện 1853 kể là giai thoại ("người ta hay kể rằng", "không ai chắc là thật"); biển ở khu bếp ghi "Chuyện kể ở Saratoga, năm 1853". Không nói Crum phát minh ra món này, chỉ nói chú giúp món khoai Saratoga nổi tiếng. Có nhắc sách của bác sĩ Kitchiner năm 1817 và chuyện cô Kate Wicks.
- Bỏ "bất ngờ tạo ra". Không nhắc Vanderbilt. Thêm Laura Scudder 1926 (túi giấy sáp).
- Trang sai: xe lu cán khoai (từ ý "máy cán đường").
**Tự quyết:** ông khách mũ quả dưa, mái hiên cờ dây, thuyền buồm là minh họa, không phải hình có nguồn. Nhân vật là hình đất nặn, không mô phỏng chân dung.
**Nguồn:** facts/ch04.md (Smithsonian, JSTOR Daily, History.com, Wikipedia).
**Làm lại cho đẹp (23/12):** bếp nào cũng có tủ dài, rèm, kệ đầy bát đĩa, dây tỏi, rau thơm, đồng hồ, thảm; vườn thêm luống cà chua, cà rốt, đống củi, giếng bơm; hiên hồ thêm giỏ hoa treo, bàn đã bày, tủ bánh, nhà thuyền, lau sậy. Người nói luôn quay mặt về bé.
**QA (23/12, máy cloud, vẽ bằng phần mềm):** chơi thử từ đầu đến cuối: mọi hoạt động xong, thẻ kết hiện, không lỗi, chạm bừa không bỏ qua bước. Bảng màu 4/4 cảnh đạt. world.glb 1749 KB; nhiều nhất 133 lượt vẽ. Cổng v9 chạy nguyên bản trên máy này dừng ở V9-3 (WebGPU phần mềm mất thiết bị) rồi hết giờ chụp ảnh; chương 24 chưa sửa cũng dừng y như vậy. Chạy lại trên bản sao với WebGPU tắt thì đạt đủ V9-0, 1, 2, 3, 4, 6. WebGPU thật và WebKit/iPhone chưa kiểm cho bản này.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
