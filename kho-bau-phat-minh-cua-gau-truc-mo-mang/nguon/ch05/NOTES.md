# Chương 5 · Tờ giấy tốt của Thái Luân
**Ba khu:** chòi giấy bên bụi tre và ao sen (sáng) → kho sách trong cung nhà Hán, năm 105 (ngày) → xưởng giấy bên suối (hoàng hôn) → về chòi (sáng).
**Việc bé làm:** nhấc thử bó thẻ tre · gom vỏ cây, giẻ, lưới, sợi gai vào giỏ · giã bột · nâng khung khỏi bể nước · đặt giấy lên giàn phơi · xóa hình sai · chọn vẽ tiếp mặt sau · 2 câu đố.
**Đổi so với bảng thiết kế (theo facts/ch05.md):**
- Không gọi là "tờ giấy đầu tiên": Thái Luân "cùng những người thợ làm giấy tốt hơn"; Doozie nói rõ trước đó đã có vài mảnh giấy thô.
- "Khắp thế giới" đổi thành "đi xa dần, khoảng thế kỷ thứ ba thì tới nước ta".
- Bỏ chuyện tổ ong (truyền thuyết). Không có ép trục vít hay nỉ lót kiểu châu Âu. Nồi nước sôi do chú thợ (người lớn) trông.
**Tự quyết:** kho sách, tháp canh, xưởng bên suối, quần áo là minh họa hợp lý, không có nguồn tả đúng nơi này. Bó thẻ tre và khung làm to hơn thật để bé dễ nhìn.
**Nguồn:** facts/ch05.md (Oxford Cabinet, Wikipedia: Cai Lun, History of paper; Georgia Tech Paper Museum).
**Làm lại cho đẹp (23/12):** chòi giấy có tủ màu vẽ, quạt giấy, hạc giấy, nón lá, đèn lồng, giàn bầu, chum nước; kho sách có màn lụa, tranh lụa, bình phong, chồng lụa, đèn đồng, thảm; xưởng có kệ chum, cọn nước trên suối, lưới cá cũ, bó sợi, nhà kho. Cọn nước và đồ bày trong kho là minh họa hợp lý, không có nguồn tả đúng nơi này. Tờ giấy vẽ nay nằm ở đầu trái bàn, cạnh chỗ Cốm đứng.
**QA (23/12, máy cloud, vẽ bằng phần mềm):** chơi thử từ đầu đến cuối: mọi hoạt động xong, thẻ kết hiện, không lỗi, chạm bừa không bỏ qua bước. Bảng màu 4/4 cảnh đạt. world.glb 1749 KB; nhiều nhất 115 lượt vẽ. Cổng v9 chạy nguyên bản trên máy này dừng ở V9-3 (WebGPU phần mềm mất thiết bị) rồi hết giờ chụp ảnh; chương 24 chưa sửa cũng dừng y như vậy. Chạy lại trên bản sao với WebGPU tắt thì đạt V9-0, 1, 2, 3, 4; V9-6 chưa đạt chỉ vì mục xoay dọc (portraitRot) hụt thời gian chờ, còn lại 0 đè, 0 lỗi, 0 thiếu tệp. WebGPU thật và WebKit/iPhone chưa kiểm cho bản này.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
