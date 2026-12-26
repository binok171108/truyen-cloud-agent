# Chương 30 · Đốm lửa làm ấm cả hang đá

**Bối cảnh** (một thế giới liền, lối đất, mùa lá đỏ): góc cắm trại cạnh Trạm Kiểm Lâm, chiều tối (x −13) → hang đá ở châu Phi hơn một triệu năm trước, đêm (x 0) → bờ hồ nay thuộc nước Anh, hơn bốn trăm nghìn năm trước, nắng vàng (x 13) → về góc cắm trại.
**Người:** cô kiểm lâm, bà giữ lửa, bé trong hang, chú đẽo đá.
**Trò chơi:** kéo ba tấm đá chắn gió cho bếp (kéo) · chạm từng cành để bà thả củi (chạm) · bấm nút nhờ chú gõ đá (nút) · phủi đất tìm dấu bếp lửa xưa (vuốt) · tẩy hình sai · thấy lửa hay khói thì làm gì (chọn) · 2 câu hỏi.

## Số gọi cứu hỏa
- Số nằm ở **một dòng duy nhất**: hằng `CUU_HOA` đầu tệp `chapter-script.js`, chỉ dùng trong câu 4 của cảnh 4 (câu này đứng riêng). Nhà nước đổi số thì sửa dòng đó, rồi thu lại đúng một câu tiếng.
- Không có con số nào trên biển, trên hình hay trong câu hỏi.

## Sửa so với bảng thiết kế
- "Gõ đá ra tia (vuốt)" → bé không tự gõ, chỉ bấm nút nhờ chú làm. Lời kể không nói là đá gì, không nói bùi nhùi, không nói cách nhóm: tránh thành bài hướng dẫn.
- Thêm trò phủi đất như nhà khảo cổ: đất nung đỏ, rìu đá nứt, hai mẩu quặng óng ánh. Đây là bằng chứng thật ở Barnham, công bố tháng 12 năm 2025.
- Bếp ở góc cắm trại không bao giờ cháy; cạnh bếp luôn có hai xô nước và người lớn.
- Trong hang, bé và các bạn không chạm vào lửa: bà nhận củi và thả.
- Không vẽ tranh hang động: tranh hang xuất hiện sau thời này rất lâu.

## Tự chọn
- Bà, bé trong hang và chú là nhân vật tưởng tượng; áo da thú, tấm da phơi, chòi cành cây chỉ là hợp lý. Gọi là "những người rất xưa", không gọi là tổ tiên.
- Trang sổ sai: ăn ớt cay nên "phát minh ra lửa" (chuyện vui, dễ thấy là sai).
- Voi ngà thẳng và hươu bên hồ: vùng này từng có (facts/ch30.md).
- Đôi mắt sáng nấp trong bụi ở cảnh 2 biến mất khi lửa cháy to.

## Nguồn
facts/ch30.md (Natural History Museum, EurekAlert, Smithsonian, Universiteit Leiden, Báo Hà Tĩnh, lsvn.vn).

## Kiểm tra
- Máy cloud, bản cuối ngày 23/12/2026. Cỡ thế giới 1539 KB, nhiều nhất 106 lượt vẽ trong một khung hình.
- Ảnh từng nhịp: không lỗi. Bảng màu: 4/4 cảnh đạt (độ lạnh 5,7 / 1,2 / 3,0 / −13,3).
- Chơi thử từ đầu tới thẻ kết: mọi hoạt động làm xong, câu đố xong, không lỗi.
- Kiểm vật nhìn xuyên: 23 lượt xem, 0 vật bị mờ; không lỗi.
- WebGPU: 122 mô-đun, 61 đường ống, gpuerr 0, js 0.
- Cổng kit: V9-0, V9-1, V9-2, V9-4 đạt. V9-3 TRƯỢT (WEBGPU_DEVICE_LOST destroyed, máy này chương nào cũng vậy). V9-6 TRƯỢT chỉ ở mục xoay dọc (portraitRot=false), không ai chồng lên đồ vật (overlaps=0). V9-5 chưa chạy được vì máy không có WebKit.
- Màn hình dọc 390×844: đã xem các nhịp có hoạt động (trừ tẩy sổ và câu đố), vật cần chạm đều nằm trong khung.
- Chưa thử trên iPhone hay Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`). Doozie và bà giữ lửa đứng tránh đống củi ở cảnh 2.
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
