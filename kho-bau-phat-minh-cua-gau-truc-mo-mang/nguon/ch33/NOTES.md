# Chương 33 · Những con chữ biết xếp hàng

**Bối cảnh** (một thế giới liền, lối đá cuội, phố núi): Hội Sách Nhỏ có lều đọc sách, xe đổi sách (x −12,5) → sân đền Đông Á: kệ ván khắc, tủ chữ nhiều ngăn, tháp ba tầng, cổng trăng (x 0) → xưởng in của ông Gutenberg ở Mainz, phố nhà khung gỗ, giàn nho (x 12,5) → về hội sách.
**Trò chơi:** xếp ba chữ đất nung vào khay sắt (kéo) · áp giấy xuống (nút bấm) · vuốt mực phủ khay chữ (vuốt) · kéo tay đòn máy ép (thanh kéo) · treo ba tờ in lên dây (chạm) · tẩy hình sai · ấn ba con dấu khoai tây thành chữ ĐỌC (kéo) · 2 câu hỏi.

## Điều cần nói khéo
- Đông Á đứng trước: ván gỗ khắc (cuộn giấy in năm 868), chữ đất nung của bác Tất Thăng, chữ kim loại Cao Ly (sách in năm 1377), rồi mới tới Mainz.
- Ông Gutenberg "không phải người đầu tiên biết in", ông ghép ba mẹo: khuôn đúc cầm tay, mực pha dầu, máy ép trục vít.
- Ván gỗ vẫn được dùng nhiều vì quá nhiều chữ (Cốm nói ở cuối màn 2).
- Sách in chỉ gọi là "cuốn sách rất dày", "cuộn giấy", không giảng tôn giáo. Chuyện nợ tiền bỏ qua.
- Kim loại nóng: lời thoại nói rõ chỉ thợ lớn được rót.

## Tự chọn
- Con dấu khoai tây khắc chữ ĐỌC (thay cho tên Cốm): chữ Đ và C soi gương thì thấy ngược rất rõ, còn chữ Ố và M gần như đối xứng nên bé không nhận ra.
- Ba chữ đất nung là hình núi, cây, mặt trời, ba chữ gần như đối xứng nên in ra không lo sai chiều.
- Khung giấy gập lên gập xuống trên bàn máy in là chi tiết hợp lý. Tấm chữ được đặt cho bé dễ đọc ngược trái phải; ở máy thật, nhìn từ phía này chữ còn quay đầu xuống.
- Sư thầy Cao Ly và anh thợ in là nhân vật tưởng tượng. Quả bông mực, dây phơi, tạp dề: hợp lý, không có nguồn riêng.

## Nguồn
facts/ch33.md (Bodleian, Wikipedia, History of Information, BnF, IEEE REACH, gutenberg.de, The Morgan).

## Kiểm tra (máy cloud, vẽ bằng phần mềm)
- Chơi hết chương bằng máy: mọi trò xong, 2 câu hỏi xong, có thẻ kết, không lỗi.
- Bảng màu 4/4 màn đạt. world.glb 1745 KB, nhiều nhất 116 lượt vẽ một khung hình. Solid: không có gì trong suốt nhầm.
- WebGPU: 0 lỗi GPU, 0 lỗi JS.
- Cổng v9: V9-0, 1, 2, 4 đạt, 0 đè nhau. V9-3 trượt vì máy này mất thiết bị WebGPU (chương nào cũng vậy); V9-5 cần WebKit; V9-6 chỉ trượt portraitRot.
- Đã xem ảnh từng câu ở màn hình ngang và các trò chơi ở màn hình dọc (390x844). Chưa thử trên iPhone hay Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
