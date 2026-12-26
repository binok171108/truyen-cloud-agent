# Chương 27 · Mũi tàu học chim bói cá

**Bối cảnh** (một thế giới liền, lối đá, mùa lá đỏ): Ga Tàu Tí Hon (x −12,5) → bờ suối có chim bói cá và chòi thử nghiệm ở Nhật Bản (x 0) → cửa hầm trong núi, đường ray, hiên nhà bà cụ (x 12,5) → về ga.
**Trò chơi:** chim bói cá lao xuống nước bắt cá (nút bấm) · thả ba mẫu mũi xuống bể, so độ bắn nước (chạm) · chọn mẫu êm nhất (chọn) · kéo tàu 500 ra khỏi hầm (thanh kéo) · tẩy hình sai · gắn mũi mỏ chim cho tàu đồ chơi (kéo) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- "Kỹ sư Nakatsu thiết kế lại mũi tàu" → "chú Nakatsu và cả nhóm"; thêm câu "đâu chỉ nhờ cái mũi, cả con tàu được làm lại".
- "Tiếng nổ lớn" → tiếng "bùm" ở cửa hầm do không khí bị ép. Không gọi là nổ.
- Nói rõ đó là "tàu 500, chạy từ năm 1997", không nói mọi tàu cao tốc Nhật.
- Không đọc con số phần trăm điện tiết kiệm (mỗi bài ghi một số), chỉ nói "tốn ít điện hơn".
- Thêm cú mèo: mép lông có răng cưa giúp cần lấy điện bớt ồn.

## Tự chọn
- Bà cụ là nhân vật tưởng tượng. Cảnh chú Nakatsu ngồi ngắm chim bên suối chỉ là hợp lý.
- Màu tàu là màu riêng của truyện (kem, xanh ngọc, san hô), không có chữ hay dấu hiệu của hãng.
- Đoàn tàu dài 6 mét (đơn vị của truyện), chỉ ba toa.

## Nguồn
facts/ch27.md (trellis.net, japanfs.org, Wikipedia "500 Series Shinkansen", nippon.com).

## Kiểm tra
- Chơi hết chương bằng máy: mọi trò xong, 2 câu hỏi xong, có thẻ kết, không lỗi.
- Cổng v9: V9-0, 1, 2, 3, 4 đạt. V9-6: chạy bản gốc chỉ trượt portraitRot (xoay máy, chờ có 0,4 giây); chờ 4 giây thì đạt.
- Bảng màu 4/4 màn đạt. world.glb 1660 KB, nhiều nhất 93 lượt vẽ một khung hình.
- Đã xem ảnh từng câu ở màn hình ngang và các trò chơi ở màn hình dọc (390x844).
- tools/qa/play.mjs có thể in SKIPPED_BY_TAP/NO_BUTTON ở s2b3: máy chạm tiếp khi chim còn đang bay về (nút bấm giữ cổng 2,3 giây). Bản máy chơi có chờ cổng mở thì sạch. Không phải lỗi của chương.
- Chưa thử trên iPhone hay Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
