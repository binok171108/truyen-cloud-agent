# Chương 40 · Chiếc điện thoại rời khỏi sợi dây

**Bối cảnh** (một thế giới liền, lối lát đá, đồng cỏ mùa hè, phố xa): bữa cơm ngoài vườn bên Bếp Vườn (x −12,5) → vỉa hè New York ngày 3 tháng 4 năm 1973, văn phòng của Joel (x 0) → đồi cột sóng, những ô sáu cạnh, chòi "Máy to, máy nhỏ" (x 12,5) → về bữa cơm lúc chập tối.
**Trò chơi:** lắp cục pin vào lưng máy (kéo) · bấm ba phím sáng màu (chạm) · kéo xe buýt chạy qua ba ô, cột sóng chuyền cuộc gọi (thanh kéo) · xếp bốn chiếc máy từ xưa tới nay (kéo theo thứ tự) · tẩy hình sai · cất điện thoại khi ăn cơm (chọn) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- Thêm trò lắp pin (máy đầu tiên có pin gắn sau lưng, nói chừng ba mươi lăm phút).
- Nói rõ trước năm 1973 đã có điện thoại trên xe hơi; cái mới là CẦM TAY.
- Chú Cooper gọi cho anh Joel Engel ở đội bên kia, không gọi cho vợ hay mẹ. Ý "ô sóng" do đội của chú Engel vẽ, nên chú ấy tự kể ở màn ba: hai đội thi nhau, cả hai đều góp phần.
- Không nêu tên hãng. "Khoảng mười năm sau máy mới được bán ra", không nói năm 1983.
- Không nói điện thoại bay lên vệ tinh: sóng tới cột gần nhất, rồi chạy trong cáp dưới đất.

## Tự chọn
- Bố của Cốm, cô qua đường là nhân vật tưởng tượng. Vẻ mặt của anh Joel khi nghe máy là hư cấu, truyện không cho anh nói câu nào.
- Bốn chiếc máy, xe hơi, xe buýt là dáng và màu riêng của truyện, không giống máy của hãng nào, không chữ.
- Ô sóng vẽ sáu cạnh đều cho dễ hiểu; ô thật méo mó. Cột sóng thấp hơn thật.

## Nguồn
facts/ch40.md (Smithsonian, AARP, ETHW, Yale, WSU, Science Museum, UNICEF Việt Nam).

## Kiểm tra
- Chơi hết chương bằng máy: mọi trò xong, 2 câu hỏi xong, có thẻ kết, không lỗi. Không có vật nào trong suốt nhầm (23 lần nhìn).
- Cổng v9: V9-0, 1, 2, 4 đạt. V9-3 trượt trên máy cloud (WEBGPU_DEVICE_LOST destroyed, chương nào cũng vậy); chạy WebGPU riêng: 0 lỗi. V9-6 chỉ trượt portraitRot (0 chồng lấn, 0 lỗi); một lần chạy khác portraitRot đạt. V9-5 cần WebKit nên chưa chạy được.
- Bảng màu 4/4 màn đạt. world.glb 1688 KB, nhiều nhất 122 lượt vẽ.
- Đã xem các trò chơi ở màn hình dọc (390x844).
- Chưa thử trên iPhone hay Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).

## Sửa 28/12/2026: Bố của Cốm dùng mẫu mới
- `models/cast/bo.glb` là mẫu Ba đã duyệt 28/12 (cùng file với `kho-bau-chu-nghia/nhan-vat/ba.glb`), cao 1,28 như truyện Kho Báu Chữ Nghĩa. Bố chỉ có mặt ở chương này, cảnh 1 và 4. Mã vai vẫn là `bo`, lời thoại không đổi.
- Lần hai cùng ngày: tay có khuỷu, cổ tay, ngón (mẫu 19 khớp, `kho-bau-chu-nghia/book/shared/models/cast/v2/ba.glb`) đi cùng `shared/tay.js` (cùng file với Kho Báu Chữ Nghĩa, thêm vai `bo`). Điện thoại nằm trong hai lòng bàn tay, vẫy một tay thì tay kia vẫn giữ máy. Chương tự bật bằng lệnh `['call', 'tayBo']`; file đó bỏ qua mọi bạn không có khớp khuỷu, và không chương nào khác nạp nó. Hàm tạm `tayNguoiLon` đã bỏ.
- Cốm giữ mẫu cũ, chờ mặt mới. Khi đổi Cốm: gọi `tay` trong `shared/crowd.js` ngay sau `step0(...)` cho mọi chương và bỏ `tayBo` ở đây (gọi hai nơi là thừa).
- Ảnh chờ `textures/poster.webp`: chụp lại từ truyện (`tools/qa/poster.mjs`), đúng cỏ và tay mới.
- Cảnh 1 câu 2: máy quay lệch Bố 2 cm, vì thẳng hàng tuyệt đối thì hiện một vạch mảnh giữa người.
- Cảnh 4 câu 3: Cốm đứng cạnh Bố sau bàn, không còn bị phụ đề che nửa mặt.
- Kiểm trên Chromium (WebGL phần mềm): chơi chạm trọn chương, không lỗi, thẻ kết hiện; `pairs` nhanh và thường 0 lồng nhau, 0 xuyên; `walks` 58 lối đi không chạm gì; `quay` 0 nhảy; `tay-soat` không xuyên đồ, không chạm ai, không che mắt, không giật; màn ngang và dọc đã soi. Chưa thử WebGPU của Safari hay iPhone thật.
- Khung cảnh 4 câu 3 (Bố nói): lại gần Bố hơn, không còn nửa người Gấu Trúc ở mép trái. Khung cảnh 1 câu 2: Doozie không bị cắt ở mép.

## Sửa 29/12/2026: Bố của Cốm dùng mẫu mới lần nữa
- `models/cast/bo.glb` là cùng file với `huong-dan/nhan-vat/ba-me/ba.glb` (model chủ truyện gửi, tô lại màu, nét), cao 1,28 như cũ. Áo in ngôi sao; lúc nói chỉ thấy răng trên, không lưỡi. Chỗ đứng, động tác, lời thoại không đổi. Ảnh chờ chụp lại.
- Kiểm trên Chromium: hình từng câu, chơi trọn chương, `tay-soat`, `pairs` thường: không lỗi. Chưa thử iPhone thật.
