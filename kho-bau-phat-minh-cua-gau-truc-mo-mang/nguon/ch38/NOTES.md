# Chương 38 · Cỗ máy to bằng cả căn phòng

**Bối cảnh** (một thế giới liền, lối lát gạch men): góc học tập dưới mái che bên chiếc xe buýt cũ làm tủ sách (x −13) → phòng máy ENIAC năm 1946, mười sáu tấm tủ xếp hình chữ U, sân trường gạch đỏ (x 0) → gara của cô Nora những năm 1970 lúc chạng vạng, sân bóng rổ, ô tô nhỏ (x 13) → về góc học tập.
**Trò chơi:** cắm hai sợi dây theo màu để máy cộng hai với ba, năm đèn sáng (kéo thả) · tìm bóng đèn tắt rồi thay bóng mới (chạm theo thứ tự) · kéo cho chiếc tủ to nhỏ dần thành máy để bàn (thanh kéo) · tẩy hình sai · mắt mỏi thì làm gì (chọn) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- Chuyện con bướm đêm do cô Kathleen kể, nói rõ là "ở một cỗ máy khác", năm 1947, và chữ "con bọ" chỉ lỗi máy đã có từ trước. Không nhắc Grace Hopper.
- ENIAC là "một trong những máy tính điện tử đầu tiên"; có câu nói ở Đức, ở Anh cũng có người làm máy tính; bà Ada Lovelace: "nhiều người gọi bà là người lập trình đầu tiên".
- Máy làm cho quân đội: không kể, chỉ nói "bài toán".
- Trước khi thay bóng, cô Jean nói đã ngắt điện.

## Tự chọn
- Ba cô có mặt là Kathleen, Betty, Jean; Marlyn, Frances, Ruth được gọi tên. Cô Nora là nhân vật tưởng tượng.
- Máy tính, tủ máy, ô tô, xe buýt: dáng và màu riêng của truyện, không có tên hay dấu hiệu của hãng. Bóng đèn, bóng bán dẫn, con chip phóng to cho bé dễ nhìn.
- Hình sai trong sổ: chú gà trống đeo kính gảy bàn tính trong máy tính.

## Nguồn
facts/ch38.md (Computer History Museum, Đại học Pennsylvania, Smithsonian, DPMA, UNICEF Việt Nam).

## Kiểm tra
- Chơi hết chương bằng máy: kéo hai dây theo màu, tìm và thay bóng, thanh kéo thu nhỏ máy, tẩy sổ, chọn cách nghỉ mắt, 2 câu hỏi, thẻ kết đều xong, không lỗi, không phải chạm bỏ qua trò nào.
- WebGPU trên máy cloud: 0 lỗi GPU, 0 lỗi JS. Không có vật nhìn xuyên (22 góc nhìn).
- Bảng màu 4/4 màn đạt. world.glb 1515 KB, nhiều nhất 124 lượt vẽ một khung hình.
- Cổng v9: V9-0, 1, 2, 4 đạt. V9-3 trượt vì máy này mất thiết bị WebGPU (WEBGPU_DEVICE_LOST). V9-6 chỉ trượt portraitRot (xoay máy). V9-5 không chạy được vì máy không có WebKit.
- Đã xem ảnh từng câu ở màn hình ngang và ảnh các trò chơi ở màn hình dọc (390x844).
- Chưa thử trên iPhone hay Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`). Chỗ đứng của cô Kathleen ở cảnh 2 lùi khỏi món đồ sát bên; chiếc tủ máy thu nhỏ thì nhấc lên cao rồi mới đáp xuống bàn, không chui qua mặt bàn.
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
