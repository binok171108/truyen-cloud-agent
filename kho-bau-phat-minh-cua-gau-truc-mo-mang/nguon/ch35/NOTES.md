# Chương 35 · Đoàn tàu phun khói xình xịch

**Bối cảnh** (một thế giới liền, lối đá, đồi cỏ): Ga Nhỏ và đầu máy hơi nước nằm nghỉ trong bảo tàng ngoài trời (x −13) → cuộc thi Rainhill năm 1829: tàu Rocket vàng, khán đài, xe ngựa bước ở trên (x 0) → nhà ga xưa và nay, ba tầng đường ray (x 13) → về Ga Nhỏ.
**Trò chơi:** bỏ than vào thùng (kéo) · hơi nước đẩy pít-tông, quay bánh xe trên mô hình cắt đôi (thanh kéo) · kéo còi chào ông tàu già (nút bấm) · chạm biển gọi tàu dầu, tàu điện (chạm) · gọi tàu cao tốc, tàu đệm từ (chạm) · tẩy hình sai · chờ tàu đứng ở đâu (chọn) · 2 câu hỏi.

## Ý của người đặt truyện
- Nói rõ ngay câu đầu ở nhà ga: tàu hơi nước bây giờ gần như đã nghỉ hưu, chỉ còn gặp ở bảo tàng, nhà ga cũ, tàu du lịch. Ở Việt Nam ngừng hẳn từ năm 2003.
- Sau đó là năm loại tàu mới, mỗi loại một mô hình riêng: tàu dầu, tàu điện, metro (nhắc Hà Nội và Thành phố Hồ Chí Minh), tàu cao tốc (nối với trang hai mươi bảy), tàu đệm từ.

## Sửa so với bảng thiết kế
- Trò "xếp các loại tàu theo thời gian" đổi thành "gọi tàu vào ga": tàu điện (1879) và metro (1863, 1890) có trước tàu dầu (1912), nên xếp hàng "hơi nước, dầu, điện, metro" là sai năm. Lời thoại không nói tàu nào có trước tàu nào, chỉ nói đều có sau tàu hơi nước đầu tiên.
- Trevithick (năm 1804) được nhắc trước, Rocket do Robert đóng, ông George là người cha kể chuyện. Không gọi ai là "người phát minh ra tàu hỏa".
- Không kể tai nạn ngày mở đường năm 1830.
- Không kéo còi ở Rainhill (chưa chắc Rocket có còi hơi); còi chuyển sang đầu máy già ở nhà ga.

## Tự chọn
- Cô trưởng tàu là nhân vật tưởng tượng. Màu và dáng các đoàn tàu là của riêng truyện, không theo mẫu thật, không chữ, không dấu hiệu của hãng.
- Lửa lò do chú Robert trông; bé chỉ bỏ than vào thùng gỗ.
- Khán giả, lều, khán đài, nhà phía sau: hợp lý theo thời ấy, không có nguồn riêng.

## Nguồn
facts/ch35.md (Museum Wales, Science Museum Group, Wikipedia, London Transport Museum, IEEE Spectrum, VietnamPlus, Nhân Dân, SGGP).

## Kiểm tra (máy cloud, vẽ bằng phần mềm)
- Chơi hết chương bằng máy: mọi trò xong, 2 câu hỏi xong, có thẻ kết, không lỗi.
- play.mjs in một dòng NO_HELP ở s3b3: máy chạm giữa màn hình trúng đúng hai tấm biển nên trò tự xong trước khi bấm "Giúp bé". Không phải lỗi; không có SKIPPED_BY_TAP.
- Bảng màu 4/4 màn đạt. world.glb 1566 KB, nhiều nhất 140 lượt vẽ một khung hình. Solid: chỉ báo đám hơi nước trong mô hình ở s2b4 (cố ý: hơi chưa hiện khi bé chưa kéo).
- WebGPU: 0 lỗi GPU, 0 lỗi JS.
- Cổng v9: V9-0, 1, 2, 4 đạt, 0 đè nhau. V9-3 trượt vì máy này mất thiết bị WebGPU (chương nào cũng vậy); V9-5 cần WebKit; V9-6 chỉ trượt portraitRot.
- Đã xem ảnh từng câu ở màn hình ngang và các trò chơi ở màn hình dọc (390x844). Chưa thử trên iPhone hay Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
