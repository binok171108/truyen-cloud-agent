# Chương 36 · Hai bánh xe và đôi bàn đạp

**Bối cảnh** (một thế giới liền, lối lát đá, rặng cây dài): công viên tập xe có cầu trượt, xích đu, vòng ngựa gỗ, Trạm Xe Nhỏ (x −13) → Mannheim năm 1817: trạm xe ngựa khung gỗ, xưởng gỗ của ông Drais, xe ngựa trạm màu vàng, lâu đài vàng ở xa (x 0) → phố thợ Coventry năm 1885: xưởng xe Starley, nhà gạch đỏ, sân lát đá (x 13) → về công viên.
**Trò chơi:** chạm chân trái, chân phải cho máy chạy lăn (chạm theo nhịp) · lắp bàn đạp rồi sợi xích (kéo thả) · kéo tay lái cho thẳng khi cô Rose chạy thử (thanh kéo) · bơm hơi rồi cho hai bánh lăn đua (vuốt) · tẩy hình sai · đội mũ thế nào cho đúng (chọn) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- Thêm bánh lốp hơi của ông Dunlop. Chuyện xảy ra ở Belfast nên chương không đưa ông vào phố Coventry: Doozie đọc trong sách rồi cả nhóm làm lại phép thử lăn bánh.
- "Giữ thăng bằng" là kéo tay lái cho thẳng, xe hết loạng choạng.
- Bàn đạp ở bánh trước chỉ nói "có người gắn", không nói ai nghĩ ra (Michaux hay Lallement chưa rõ). Chiếc xe đời ấy đứng trong xưởng Starley.
- Chuyện mất mùa, thiếu yến mạch kể là "có người đoán rằng", "chưa ai chứng minh được".
- Không nói bánh răng, tỉ số. Đội mũ là thói quen tốt, không nói luật.

## Tự chọn
- Cô Rose là nhân vật tưởng tượng. Mũ chóp cao, áo xanh của ông Drais, tạp dề của chú Starley: hợp lý, không theo ảnh chân dung.
- Mũ của Cốm có hai vòm vàng che hai búi tóc. Xe không bàn đạp của Cốm giống máy của ông Drais, để bé tự nối hai chuyện.
- Hình sai trong sổ: chú ngựa ngồi đạp xe.

## Nguồn
facts/ch36.md (DPMA, Smithsonian, Science Museum Group, National Museums Scotland, Cleveland Clinic).

## Kiểm tra
- Chơi hết chương bằng máy: chạm bàn chân, kéo bàn đạp và xích, thanh kéo tay lái, vuốt bơm lốp, tẩy sổ, chọn cách đội mũ, 2 câu hỏi, thẻ kết đều xong, không lỗi, không phải chạm bỏ qua trò nào.
- WebGPU trên máy cloud: 0 lỗi GPU, 0 lỗi JS. Không có vật nhìn xuyên (23 góc nhìn).
- Bảng màu 4/4 màn đạt. world.glb 1688 KB, nhiều nhất 134 lượt vẽ một khung hình.
- Cổng v9: V9-0, 1, 2, 4 đạt. V9-3 trượt vì máy này mất thiết bị WebGPU (WEBGPU_DEVICE_LOST). V9-6 chỉ trượt portraitRot (xoay máy). V9-5 không chạy được vì máy không có WebKit.
- Đã xem ảnh từng câu ở màn hình ngang và ảnh các trò chơi ở màn hình dọc (390x844).
- Chưa thử trên iPhone hay Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`). Chỗ đứng của chú Starley ở cảnh 3 lùi khỏi món đồ sát bên.
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
