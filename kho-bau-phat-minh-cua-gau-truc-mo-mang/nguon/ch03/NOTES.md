# Chương 3 · Giấy nhớ từ lọ keo chưa ai cần

**Bối cảnh** (một thế giới liền, lối đá, mùa xuân): hiên thủ công nhà Doozie (x −12) → phòng thí nghiệm năm 1968 (x 0) → nhà nguyện nhỏ và bục hợp xướng năm 1974 (x 12) → về hiên.
**Trò chơi:** dán giấy lên bảng thử (kéo) · gỡ ra dán lại (chạm) · quét keo lên mép giấy (vuốt) · dán giấy vàng vào sách hát (kéo) · tẩy hình sai · chọn cách làm khi chưa như ý (chọn) · 2 câu hỏi.

## Bản 2 (làm giàu bối cảnh; lời kể, đạo cụ, nhân vật giữ nguyên)
- Hiên thủ công: rèm, thảm, đèn, kệ lọ, bảng ghim, hạc giấy, ống bút, giá vẽ, dây phơi giấy màu, nhà hàng xóm, luống hoa.
- Phòng thí nghiệm: quầy tủ, bảng phấn vẽ hạt keo, kệ bình thủy tinh, bộ chưng cất, tủ giấy, ghế đẩu, tòa nhà gạch, xe đạp, xe hơi.
- Nhà nguyện: cửa kính màu, vòm hoa, giá nhạc, chồng sách hát, đèn lồng, hàng rào, bàn trà bánh.
- Dàn cảnh: chú Silver đứng sau bàn, quay mặt ra; Cốm và Doozie không còn quay lưng.

## Nguồn
facts/ch03.md.

## Kiểm tra
- Chơi hết chương bằng máy: mọi trò xong, 2 câu hỏi xong, có thẻ kết, không lỗi. Không có vật nào trong suốt nhầm (23 lần nhìn).
- Cổng v9: V9-0, 1, 2, 4 đạt. V9-3 trượt trên máy cloud (WEBGPU_DEVICE_LOST destroyed, chương nào cũng vậy); chạy WebGPU riêng: 0 lỗi. V9-6 chỉ trượt portraitRot (0 chồng lấn, 0 lỗi). V9-5 cần WebKit nên chưa chạy được.
- Bảng màu 4/4 màn đạt. world.glb 1587 KB (trước 1318 KB), nhiều nhất 131 lượt vẽ.
- Chưa thử trên iPhone hay Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
